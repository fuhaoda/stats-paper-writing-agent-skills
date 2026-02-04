#!/usr/bin/env python3
"""
check_tex.py — Heuristic LaTeX manuscript checker for statistical writing norms.

This script is intentionally lightweight: it uses regex + simple heuristics to flag
common issues in statistical manuscripts. It does not require LaTeX compilation.

Checks (heuristics)
- Abstract: sentence count (target 4–10), citations in abstract, math notation in abstract
- Keywords: alphabetical, overlap with title terms (rough)
- Cross-referencing: duplicate labels, undefined refs, unused labels, label prefix convention
- Figures/tables: missing caption/label inside figure/table environments (best-effort)
- English flags: "data is/was/has", "significant" without "statistically"

Usage
  python check_tex.py path/to/main.tex

Exit codes
  0: no high-severity findings
  1: file error
  2: high-severity findings detected
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Set, Tuple


# --- regex helpers ---
COMMENT_RE = re.compile(r"(?<!\\)%.*$", re.MULTILINE)
INPUT_RE = re.compile(r"\\(input|include)\{([^}]+)\}")
TITLE_RE = re.compile(r"\\title\{([\s\S]*?)\}", re.MULTILINE)
ABSTRACT_ENV_RE = re.compile(r"\\begin\{abstract\}([\s\S]*?)\\end\{abstract\}", re.MULTILINE)
ABSTRACT_CMD_RE = re.compile(r"\\abstract\{([\s\S]*?)\}", re.MULTILINE)
KEYWORDS_RE = re.compile(r"\\keywords\{([\s\S]*?)\}", re.MULTILINE)

CITE_INNER_RE = re.compile(r"\\cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*){0,2}\{([^}]*)\}", re.MULTILINE)

LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(ref|eqref|autoref)\{([^}]+)\}")

FIG_ENV_RE = re.compile(r"\\begin\{figure\}([\s\S]*?)\\end\{figure\}", re.MULTILINE)
TAB_ENV_RE = re.compile(r"\\begin\{table\}([\s\S]*?)\\end\{table\}", re.MULTILINE)

ALLOWED_PREFIXES = ("sec:", "fig:", "tab:", "eq:", "alg:", "app:")


def strip_comments(tex: str) -> str:
    return re.sub(COMMENT_RE, "", tex)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def resolve_tex_path(root: Path, name: str) -> Path:
    p = Path(name)
    if p.is_absolute():
        if p.suffix == "":
            return p.with_suffix(".tex")
        return p
    if p.suffix == "":
        return (root / p).with_suffix(".tex")
    return root / p


def collect_tex_files(main_tex: Path, max_files: int = 300) -> List[Path]:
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
        for m in INPUT_RE.finditer(content):
            child = resolve_tex_path(path.parent, m.group(2).strip())
            if child.exists() and child.is_file() and child not in visited:
                stack.append(child)
    return out


def extract_title(tex: str) -> str:
    m = TITLE_RE.search(tex)
    return m.group(1).strip() if m else ""


def extract_abstract(tex: str) -> str:
    m = ABSTRACT_ENV_RE.search(tex)
    if m:
        return m.group(1).strip()
    m = ABSTRACT_CMD_RE.search(tex)
    if m:
        return m.group(1).strip()
    return ""


def extract_keywords(tex: str) -> str:
    m = KEYWORDS_RE.search(tex)
    return m.group(1).strip() if m else ""


def split_sentences(text: str) -> List[str]:
    # simple heuristic sentence splitter
    text = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


def analyze_abstract(abstract: str) -> List[str]:
    warnings: List[str] = []
    if not abstract:
        warnings.append("HIGH: No abstract found.")
        return warnings
    sents = split_sentences(abstract)
    n = len(sents)
    if n < 4:
        warnings.append(f"HIGH: Abstract too short ({n} sentences). Target 4–10.")
    elif n > 10:
        warnings.append(f"HIGH: Abstract too long ({n} sentences). Target 4–10.")
    if CITE_INNER_RE.search(abstract):
        warnings.append("HIGH: Abstract contains citation commands (remove citations from abstract).")
    if re.search(r"\$|\\\(|\\\)|\\\[|\\\]|\\begin\{equation\}", abstract):
        warnings.append("HIGH: Abstract appears to contain math notation (replace with words).")
    return warnings


def analyze_keywords(keywords: str, title: str) -> List[str]:
    warnings: List[str] = []
    if not keywords:
        warnings.append("MED: No \\keywords{...} found.")
        return warnings
    parts = [kw.strip() for kw in re.split(r"[;,]", keywords) if kw.strip()]
    if len(parts) < 3:
        warnings.append("MED: Very few keywords detected (<3).")
    sorted_parts = sorted(parts, key=lambda s: s.lower())
    if parts != sorted_parts:
        warnings.append("MED: Keywords are not in alphabetical order.")
    # overlap with title words
    title_words = set(re.sub(r"[^A-Za-z\\s]", " ", title).lower().split())
    overlaps = []
    for kw in parts:
        for w in re.sub(r"[^A-Za-z\\s]", " ", kw).lower().split():
            if w in title_words and w not in {"of", "and", "the", "a", "an", "for", "with", "in"}:
                overlaps.append(kw)
                break
    if overlaps:
        warnings.append("LOW: Some keywords overlap title terms (consider replacing): " + ", ".join(overlaps))
    return warnings


def analyze_language(tex: str) -> List[str]:
    warnings: List[str] = []
    if re.search(r"\bdata\s+(is|was|has)\b", tex, re.IGNORECASE):
        warnings.append("LOW: 'data' appears used as singular (prefer 'data are').")
    # significant without statistically nearby
    for m in re.finditer(r"\bsignificant\b", tex, re.IGNORECASE):
        ctx = tex[max(0, m.start()-30):m.start()].lower()
        if "statistically" not in ctx:
            warnings.append("LOW: 'significant' used without 'statistically' nearby (ensure it means statistical significance).")
            break
    return warnings


def analyze_refs(tex: str) -> List[str]:
    warnings: List[str] = []
    labels = [m.group(1).strip() for m in LABEL_RE.finditer(tex)]
    refs = [m.group(2).strip() for m in REF_RE.finditer(tex)]

    # duplicates
    counts: Dict[str, int] = {}
    for l in labels:
        counts[l] = counts.get(l, 0) + 1
    dups = [k for k, v in counts.items() if v > 1]
    if dups:
        warnings.append("HIGH: Duplicate labels detected: " + ", ".join(dups[:50]) + (" ..." if len(dups) > 50 else ""))

    label_set = set(labels)
    ref_set = set(refs)

    undefined = sorted(ref_set - label_set)
    if undefined:
        warnings.append("HIGH: References to undefined labels: " + ", ".join(undefined[:50]) + (" ..." if len(undefined) > 50 else ""))

    unused = sorted(label_set - ref_set)
    if unused:
        warnings.append("MED: Labels defined but never referenced: " + ", ".join(unused[:50]) + (" ..." if len(unused) > 50 else ""))

    # prefix convention
    bad_prefix = [l for l in label_set if not l.startswith(ALLOWED_PREFIXES)]
    if bad_prefix:
        warnings.append("LOW: Labels not following prefix convention (sec:/fig:/tab:/eq:/alg:/app:): " +
                        ", ".join(sorted(bad_prefix)[:50]) + (" ..." if len(bad_prefix) > 50 else ""))

    return warnings


def analyze_float_blocks(tex: str) -> List[str]:
    warnings: List[str] = []
    # figure blocks
    figs = FIG_ENV_RE.findall(tex)
    for i, body in enumerate(figs, start=1):
        if "\\caption" not in body:
            warnings.append(f"MED: Figure {i} block appears missing \\caption{{...}}.")
        if "\\label" not in body:
            warnings.append(f"MED: Figure {i} block appears missing \\label{{...}}.")
    tabs = TAB_ENV_RE.findall(tex)
    for i, body in enumerate(tabs, start=1):
        if "\\caption" not in body:
            warnings.append(f"MED: Table {i} block appears missing \\caption{{...}}.")
        if "\\label" not in body:
            warnings.append(f"MED: Table {i} block appears missing \\label{{...}}.")
    return warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python check_tex.py path/to/main.tex")
        return 1

    path = Path(sys.argv[1]).expanduser().resolve()
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    tex_files = collect_tex_files(path)
    combined = ""
    for p in tex_files:
        try:
            combined += "\n" + strip_comments(read_text(p))
        except Exception:
            continue

    title = extract_title(combined)
    abstract = extract_abstract(combined)
    keywords = extract_keywords(combined)

    findings: List[str] = []
    findings += analyze_abstract(abstract)
    findings += analyze_keywords(keywords, title)
    findings += analyze_refs(combined)
    findings += analyze_float_blocks(combined)
    findings += analyze_language(combined)

    print(f"check_tex report")
    print(f"  main: {path}")
    print(f"  scanned tex files: {len(tex_files)}")
    if title:
        print(f"  title: {title}")
    print()

    if not findings:
        print("✓ No issues detected by these heuristics.")
        return 0

    # print grouped by severity keyword prefix
    def sev_rank(s: str) -> int:
        if s.startswith("HIGH:"):
            return 0
        if s.startswith("MED:"):
            return 1
        if s.startswith("LOW:"):
            return 2
        return 3

    findings_sorted = sorted(findings, key=sev_rank)
    print("Findings:")
    for f in findings_sorted:
        print(f"  - {f}")
    print()

    high = any(f.startswith("HIGH:") for f in findings)
    return 2 if high else 0


if __name__ == "__main__":
    raise SystemExit(main())
