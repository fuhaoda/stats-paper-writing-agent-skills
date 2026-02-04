#!/usr/bin/env python3
"""
check_bib.py — LaTeX citations ↔ BibTeX database consistency checker.

Features
- Extracts citation keys from LaTeX source (natbib-style commands: \cite, \citep, \citet, \citeauthor, \citeyear, etc.)
- Follows \input{} and \include{} recursively (best-effort) to scan multi-file projects.
- Extracts BibTeX entry keys from a .bib file.
- Reports:
  1) cited-but-missing keys (present in .tex but not in .bib)
  2) unused bib entries (present in .bib but not cited)
  3) basic BibTeX hygiene warnings:
     - page ranges should use double dashes (110--118)
     - @article entries missing volume or pages
     - @book entries missing publisher/address (common in many bst styles)

Usage
  python check_bib.py --tex main.tex --bib refs.bib

Exit codes
  0: no missing citations
  2: missing citations detected (still prints full report)
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple


CITE_CMD_RE = re.compile(
    r"""\\cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*){0,2}\{([^}]*)\}""",
    re.MULTILINE,
)

INPUT_RE = re.compile(r"""\\(input|include)\{([^}]+)\}""")
COMMENT_RE = re.compile(r"""(?<!\\)%.*$""", re.MULTILINE)


@dataclass
class BibEntry:
    key: str
    entry_type: str
    fields: Dict[str, str]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def strip_comments(tex: str) -> str:
    return re.sub(COMMENT_RE, "", tex)


def resolve_tex_path(root: Path, name: str) -> Path:
    """
    Resolve a LaTeX \\input/\\include target to a file path.
    Tries:
      - name as given
      - name + .tex
      - root/name
      - root/name.tex
    """
    candidates = []
    p = Path(name)
    if p.is_absolute():
        candidates.append(p)
        if p.suffix == "":
            candidates.append(p.with_suffix(".tex"))
    else:
        candidates.append(root / p)
        if p.suffix == "":
            candidates.append((root / p).with_suffix(".tex"))
    for c in candidates:
        if c.exists() and c.is_file():
            return c
    # If not found, return the most plausible path (root/name.tex)
    return (root / p).with_suffix(".tex") if p.suffix == "" else (root / p)


def collect_tex_files(main_tex: Path, max_files: int = 200) -> List[Path]:
    """
    Best-effort recursive scan of \\input/\\include.
    Prevents infinite loops by tracking visited files.
    """
    visited: Set[Path] = set()
    stack: List[Path] = [main_tex]
    out: List[Path] = []

    while stack:
        path = stack.pop()
        if path in visited:
            continue
        visited.add(path)
        out.append(path)

        if len(out) >= max_files:
            break

        try:
            content = strip_comments(read_text(path))
        except Exception:
            continue

        root = path.parent
        for m in INPUT_RE.finditer(content):
            child = resolve_tex_path(root, m.group(2).strip())
            if child.exists() and child.is_file() and child not in visited:
                stack.append(child)

    return out


def extract_cite_keys(tex: str) -> Set[str]:
    keys: Set[str] = set()
    for m in CITE_CMD_RE.finditer(tex):
        inside = m.group(1)
        # keys can be comma-separated, with whitespace
        for k in inside.split(","):
            k = k.strip()
            if k:
                keys.add(k)
    return keys


def parse_bib_entries(bib_text: str) -> Dict[str, BibEntry]:
    """
    Very lightweight BibTeX parser.
    Extracts entry type, key, and simple fields.
    """
    entries: Dict[str, BibEntry] = {}

    # Remove comments starting with %
    bib_text = re.sub(r"(?m)^\s*%.*$", "", bib_text)

    # Split on '@' while keeping it
    chunks = re.split(r"(?=@)", bib_text)
    for chunk in chunks:
        chunk = chunk.strip()
        if not chunk.startswith("@"):
            continue

        # Match entry header: @type{key,
        m = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", chunk, re.IGNORECASE)
        if not m:
            continue
        entry_type = m.group(1).lower()
        key = m.group(2).strip()

        # Skip @string, @preamble, @comment
        if entry_type in {"string", "preamble", "comment"}:
            continue

        # Fields: name = {value} or "value"
        fields: Dict[str, str] = {}
        for fm in re.finditer(r"(\w+)\s*=\s*(\{[^{}]*\}|\"[^\"]*\")\s*,?", chunk, re.IGNORECASE):
            fname = fm.group(1).lower().strip()
            raw = fm.group(2).strip()
            # strip braces/quotes
            if raw.startswith("{") and raw.endswith("}"):
                raw = raw[1:-1]
            elif raw.startswith('"') and raw.endswith('"'):
                raw = raw[1:-1]
            fields[fname] = raw.strip()

        entries[key] = BibEntry(key=key, entry_type=entry_type, fields=fields)

    return entries


def bib_hygiene_warnings(entries: Dict[str, BibEntry]) -> List[str]:
    warnings: List[str] = []
    for key, e in entries.items():
        f = e.fields
        if "pages" in f and "-" in f["pages"] and "--" not in f["pages"]:
            warnings.append(f"[{key}] pages looks like it uses single dash: pages = {{{f['pages']}}} (prefer 110--118).")
        if e.entry_type == "article":
            if "volume" not in f or not f.get("volume"):
                warnings.append(f"[{key}] @article missing volume.")
            if "pages" not in f or not f.get("pages"):
                warnings.append(f"[{key}] @article missing pages.")
        if e.entry_type == "book":
            if "publisher" not in f or not f.get("publisher"):
                warnings.append(f"[{key}] @book missing publisher.")
            if "address" not in f or not f.get("address"):
                warnings.append(f"[{key}] @book missing address.")
    return warnings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex", required=True, help="Path to main .tex file")
    ap.add_argument("--bib", required=True, help="Path to .bib file")
    args = ap.parse_args()

    main_tex = Path(args.tex).expanduser().resolve()
    bib_path = Path(args.bib).expanduser().resolve()

    if not main_tex.exists():
        print(f"ERROR: tex file not found: {main_tex}", file=sys.stderr)
        return 1
    if not bib_path.exists():
        print(f"ERROR: bib file not found: {bib_path}", file=sys.stderr)
        return 1

    tex_files = collect_tex_files(main_tex)
    all_tex = ""
    for p in tex_files:
        try:
            all_tex += "\n" + strip_comments(read_text(p))
        except Exception:
            continue

    cited = extract_cite_keys(all_tex)

    bib_text = read_text(bib_path)
    bib_entries = parse_bib_entries(bib_text)
    bib_keys = set(bib_entries.keys())

    missing = sorted(cited - bib_keys)
    unused = sorted(bib_keys - cited)
    hygiene = bib_hygiene_warnings(bib_entries)

    print(f"check_bib report")
    print(f"  tex: {main_tex}")
    print(f"  bib: {bib_path}")
    print(f"  scanned tex files: {len(tex_files)}")
    print()

    print("CITED BUT MISSING FROM .bib")
    if missing:
        for k in missing:
            print(f"  - {k}")
    else:
        print("  ✓ none")
    print()

    print("BIB ENTRIES NOT CITED")
    if unused:
        for k in unused[:200]:
            print(f"  - {k}")
        if len(unused) > 200:
            print(f"  ... ({len(unused)-200} more)")
    else:
        print("  ✓ none")
    print()

    print("BIB HYGIENE WARNINGS (heuristics)")
    if hygiene:
        for w in hygiene:
            print(f"  - {w}")
    else:
        print("  ✓ none detected")
    print()

    return 2 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
