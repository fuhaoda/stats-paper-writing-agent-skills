# Using the `stat-writing` skill

This file contains practical prompt recipes for Codex CLI or Codex IDE.

The skill is LaTeX-first. Prefer file paths (for example `main.tex`, `refs.bib`) over pasted text.

## Working rules for high-fidelity output

1. Use file paths whenever possible.
2. State hard constraints explicitly (for example: "do not invent citations").
3. Ask for LaTeX-ready output.
4. Request a short compliance checklist for critical sections.

## Recipe A - Abstract and keywords

### A1. Draft abstract + keywords from a full paper

```text
Use stat-writing. Read main.tex and draft:
- Abstract: default 6-8 sentences (acceptable 4-10), no citations, no math notation.
- Keywords: 6-10 items in alphabetical order.
Return LaTeX blocks and a compliance checklist.
```

### A2. Rewrite an existing abstract

```text
Use stat-writing. Rewrite this abstract to be publication-ready.
Constraints: 4-10 sentences (target 6-8), no citations, no math notation,
and explicit importance -> gap -> contribution -> method -> evidence -> results -> impact flow.
```

## Recipe B - Title and keyword cleanup

### B1. Propose title options

```text
Use stat-writing. Read main.tex and propose 5 title options.
Keep each specific, searchable, and free of hype words.
```

### B2. Keyword hygiene

```text
Use stat-writing. Clean these keywords.
Check alphabetical order, duplicates, redundancy, and overlap with title terms.
Return one cleaned \keywords{...} line.
```

## Recipe C - Manuscript audit

### C1. Full audit before submission

```text
Use stat-writing. Audit main.tex (+ refs.bib).
Run scripts/check_tex.py and scripts/check_bib.py if available.
Return top HIGH/MED/LOW findings with concrete fixes.
```

### C2. JDS-aligned audit emphasis

```text
Use stat-writing with JDS profile.
In addition to normal audit checks, explicitly assess:
- review-draft line numbers,
- vector vs raster figure usage,
- cross-reference discipline,
- BibTeX cleanliness,
- reproducibility/supplement readiness.
```

## Recipe D - Section rewrites

### D1. Introduction rewrite

```text
Use stat-writing. Rewrite the Introduction in main.tex.
Must clearly answer: why important, what is known, what is new.
Include explicit contributions paragraph and section roadmap.
```

### D2. Methods rewrite

```text
Use stat-writing. Rewrite Methods for clarity.
Keep intuition before notation and make estimand, assumptions, and inference explicit.
```

### D3. Simulation rewrite (ADEMP)

```text
Use stat-writing. Reorganize the Simulation section with ADEMP:
Aim, DGM, Estimand, Methods compared, Performance measures.
```

## Recipe E - Reviewer report drafting

### E1. Structured referee report

```text
Use stat-writing. Draft a referee report with:
- Summary,
- Overall assessment,
- Numbered major comments (issue + why + fix),
- Numbered minor comments,
- Optional confidential note to editor.
```

Template options:
- Markdown: `skills/stat-writing/assets/reviewer-report-template.md`
- LaTeX: `skills/stat-writing/assets/reviewer-report-template.tex`

## Recipe F - Response to reviewers

### F1. Full point-by-point response

```text
Use stat-writing. Draft a response letter with sections for Editor, Associate Editor, and Reviewers.
For each comment: quote verbatim, respond politely, quote revised manuscript text, and provide location.
Start with an overview of major changes.
```

Template:
- `skills/stat-writing/assets/response-letter-template.tex`

## Recipe G - Outline to complete section

### G1. Methods from bullets

```text
Use stat-writing. Expand this Methods outline into complete LaTeX prose.
Do not invent results or references. Insert \todo{...} where details are missing.
```

### G2. Discussion from bullets

```text
Use stat-writing. Expand this Discussion outline.
Must include contributions recap, limitations, and realistic future work.
```

## Recipe H - Book manuscript scaffolding

### H1. Start a book manuscript structure

```text
Use stat-writing. Build a book manuscript starter from this chapter list.
Use frontmatter/mainmatter/backmatter and chapter placeholders.
Keep notation generic unless I ask for custom macros.
```

Starter template:
- `skills/stat-writing/assets/book-manuscript-template.tex`

## Recipe I - One-command audit in terminal

```bash
python skills/stat-writing/scripts/audit_paper.py --tex main.tex --bib refs.bib
```

Feed output back for fixes:

```text
Use stat-writing. Here is audit output. Fix HIGH findings first,
then MED/LOW issues with patch-ready LaTeX edits.
```
