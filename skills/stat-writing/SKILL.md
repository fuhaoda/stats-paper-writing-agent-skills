---
name: stat-writing
description: End-to-end statistical paper writing assistant for LaTeX—draft abstract/keywords, expand outlines into sections, audit manuscripts (structure/figures/notation/references), and write point-by-point responses to reviewers using bundled reference guides and scripts.
license: CC0-1.0
metadata:
  author: stat-writing-one-skill
  version: "2.0"
compatibility: Codex (CLI + IDE). Optional scripts require Python 3.
---

# Statistical Writing (One Skill)

This is a **single “workbench” skill** for statistical research papers written in **LaTeX**.

The detailed guidance lives in `references/` (loaded on demand). The deterministic checks live in `scripts/`.

## When to use this skill

Use this skill when the user wants to:

1. **Generate compliant front matter** from a finished draft
   - abstract, keywords, (optionally) title suggestions.
2. **Expand an outline** (bullets) into a complete section written in LaTeX.
3. **Audit a manuscript** for common statistical-writing problems
   - weak introduction, unclear methods, poor simulation reporting, missing figure/table references, inconsistent notation, English pitfalls, reference/BibTeX issues.
4. **Write a response to reviewers**
   - point-by-point, polite, self-contained, with quoted revisions.

## Inputs to ask for (minimal)

Prefer file paths (best) over pasted text.

- For any manuscript-based task: the root TeX file (e.g., `main.tex`).
- For reference checks: the BibTeX file(s) (e.g., `refs.bib`).
- For response letters: full reviewer/editor text (verbatim) + (optional) revised manuscript.
- For outline expansion: the outline + 3–10 sentences describing what *must* be true (no invented results).

If information is missing, **do not block**: proceed with placeholders like `\todo{...}` and ask only 1–3 critical questions.

## Output conventions

Unless the user requests otherwise:

- Output **LaTeX-ready text** (ready to paste into the manuscript).
- For audits: output a **ranked list** (HIGH/MED/LOW) with **actionable edits**.
- For rewrites: include **(a) revised text** and **(b) a short change log**.
- Never invent citations/results. Use `\todo{add citation}` or `\todo{verify result}`.

## How to use the built-in reference library (important)

This skill stays lightweight by routing to focused reference files. When needed, open exactly the reference file(s) below.

### Task → reference routing map

- Title: `references/10-title.md`
- Abstract: `references/11-abstract.md`
- Keywords: `references/12-keywords.md`
- Outline → section drafting: `references/60-outline-to-section.md`
- Introduction: `references/20-introduction.md`
- Data section: `references/21-data.md`
- Methods section: `references/22-methods.md`
- Simulation section (ADEMP): `references/23-simulation.md`
- Application/Results: `references/24-application.md`
- Discussion/Conclusion: `references/25-discussion.md`
- Appendix/Acknowledgements/Supplement: `references/30-other-sections.md`
- General style & story line: `references/31-general-style.md`
- English usage pitfalls: `references/32-english.md`
- BibTeX + natbib + compilation: `references/40-bibtex-natbib.md`
- Labels & cross-references: `references/41-cross-referencing.md`
- Referee report: `references/50-review-report.md`
- Response to reviewers: `references/51-response-to-reviewers.md`
- Research proposal / project cycle: `references/70-project-proposal.md`
- Tooling (latexmk, Makefile, reproducibility): `references/80-tooling.md`

## Optional scripts (deterministic checks)

Run scripts when terminal access is allowed. Otherwise, follow the same checklists manually.

- Manuscript heuristics: `scripts/check_tex.py path/to/main.tex`
- Citations vs BibTeX: `scripts/check_bib.py --tex path/to/main.tex --bib path/to/refs.bib`
- One-shot combined audit: `scripts/audit_paper.py --tex path/to/main.tex --bib path/to/refs.bib`

Interpret script output, then propose concrete LaTeX edits.

## Workflows

### Workflow A — Finished paper → write abstract + keywords

1. Read the paper (at least: intro, methods, results, discussion).
2. Use `references/11-abstract.md` and `references/12-keywords.md`.
3. Draft:
   - Abstract: default 6–8 sentences, **no citations**, **no math notation**.
   - Keywords: 6–10 items, alphabetical, not repeating title terms.
4. Return:
   - `\begin{abstract} ... \end{abstract}`
   - `\keywords{...}` (or venue command)
   - a short compliance checklist.

### Workflow B — Paper audit (structure + compliance)

1. Run `scripts/check_tex.py` (and `check_bib.py` if `.bib` exists).
2. Use `references/31-general-style.md`, `references/40-bibtex-natbib.md`, and the relevant section guides.
3. Produce:
   - Top 10 issues ranked by severity (what would annoy reviewers first).
   - For each issue: where, why it matters, and a concrete rewrite.

### Workflow C — Reviews arrived → response letter point-by-point

1. Use `references/51-response-to-reviewers.md`.
2. Produce a response that:
   - starts with an overview,
   - quotes each comment,
   - responds politely,
   - quotes revised manuscript text,
   - answers **every** point.

### Workflow D — Outline → full section drafting

1. Identify which section type it is (intro/methods/simulation/...).
2. Use `references/60-outline-to-section.md` plus the relevant section guide.
3. Expand bullets into paragraphs with transitions.
4. Insert `\todo{...}` placeholders instead of inventing facts/citations.

## Copy/paste prompt patterns

### Abstract + keywords
“Use `stat-writing`. Read `main.tex` and draft a compliant abstract (6–8 sentences, no math/cites) and 6–10 alphabetical keywords. Output LaTeX blocks.”

### Full audit
“Use `stat-writing`. Audit `main.tex` (+ `refs.bib`). Run the scripts if allowed. Return top issues + LaTeX patch suggestions.”

### Response to reviewers
“Use `stat-writing`. Here are reviewer comments. Write a point-by-point response letter with quoted changes.”

### Outline expansion
“Use `stat-writing`. Expand this Methods outline into a complete LaTeX section; do not invent results; add \todo placeholders.”
