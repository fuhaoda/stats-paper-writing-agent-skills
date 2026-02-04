# Using the `stat-writing` skill

This document contains practical “recipes” you can copy/paste into **Codex CLI** or the **Codex VS Code extension**.

The skill is designed for LaTeX projects. Whenever possible, give Codex the path to your root TeX file (e.g., `main.tex`) and (for reference tasks) your BibTeX file (e.g., `refs.bib`).

---

## Best practices (so the output is faithful)

1. **Prefer files over pasted text**
   - If Codex can read your workspace, point it at `main.tex`.

2. **Tell Codex what it may NOT do**
   - “Do not invent results.”
   - “Do not invent citations.”
   - “If info is missing, insert `\todo{...}` placeholders.”

3. **Ask for LaTeX-ready output**
   - “Return the final text in LaTeX, ready to paste.”

4. **Ask for a checklist**
   - “Include a short checklist confirming the abstract rules / keywords rules / etc.”

---

## Recipe A — Abstract + keywords from a finished paper

### A1. Generate a fresh abstract
```text
Use stat-writing. Read main.tex.
Draft a submission-ready abstract in 6–8 sentences.
Constraints: self-contained, no citations, no math notation.
Cover: importance → gap → contribution → method → evidence → headline results → impact.
Output LaTeX \begin{abstract}...\end{abstract}.
Then propose 6–10 alphabetical keywords as \keywords{...}.
```

### A2. Rewrite an existing abstract to be compliant
```text
Use stat-writing. Here is my current abstract (paste).
Rewrite it to 6–8 sentences, remove citations and math, and make sure it states the gap and contributions clearly.
Return LaTeX abstract + a checklist.
```

### A3. Produce 2 variants (tight vs expanded)
```text
Use stat-writing. From main.tex, write two abstracts:
(1) tight: 5–6 sentences,
(2) expanded: 8–10 sentences.
Both must have no citations and no math.
```

---

## Recipe B — Title & keywords refinement

### B1. Propose multiple title candidates
```text
Use stat-writing. Read main.tex and propose 5 title options.
Constraints: short, specific, contains key search terms, no hype words ("novel", "powerful").
Explain in 1 line what each title emphasizes.
```

### B2. Keyword hygiene only
```text
Use stat-writing. Here are my keywords: (paste).
Check alphabetical order, overlap with title terms, and suggest replacements.
Return a cleaned \keywords{...} line.
```

---

## Recipe C — Full manuscript audit (pre-submission)

### C1. “What would annoy reviewers first?” audit
```text
Use stat-writing. Audit main.tex (+ refs.bib).
Run scripts/check_tex.py and scripts/check_bib.py if possible.
Return the top 10 issues ranked HIGH/MED/LOW.
For the top 3 HIGH issues, provide concrete rewrite patches in LaTeX.
```

### C2. Audit only structure/storyline
```text
Use stat-writing. Read main.tex and tell me if the paper has a coherent story.
Specifically check: intro sets a need; methods address it; discussion answers it.
Return a proposed revised outline (section/subsection headings) if structure is weak.
```

### C3. Audit only English pitfalls
```text
Use stat-writing. Scan main.tex for English issues: tense consistency, "data is", misuse of "significant".
Give me a list of flagged sentences with suggested rewrites.
```

---

## Recipe D — Targeted section rewrites

### D1. Fix a weak Introduction
```text
Use stat-writing. Improve the Introduction in main.tex.
Make sure it answers: why important? what's been done? what's new?
Add an explicit contributions paragraph and end with a roadmap.
Do not add new citations; use \todo{add citation} if needed.
Return revised LaTeX for the Introduction only.
```

### D2. Methods clarity pass
```text
Use stat-writing. Rewrite the Methods section for clarity.
Constraints: intuition before notation; define estimand and assumptions; explain uncertainty/inference.
Return LaTeX for Methods + a short list of assumptions you inferred (mark them clearly as inferred).
```

### D3. Simulation ADEMP restructuring
```text
Use stat-writing. Restructure my Simulation section using ADEMP.
Keep existing results but reorganize into Aim / DGM / Estimand / Methods / Performance.
Return LaTeX.
```

### D4. Results/Application narrative
```text
Use stat-writing. Improve the Results section so every figure/table is referenced and interpreted.
For each figure/table, add 1–3 sentences of narrative interpretation.
Return revised LaTeX for Results only.
```

### D5. Discussion/Conclusion rewrite
```text
Use stat-writing. Rewrite Discussion/Conclusion to:
- summarize contributions,
- answer the motivating question,
- acknowledge limitations,
- propose future work.
Do not introduce new results.
Return LaTeX.
```

---

## Recipe E — References / BibTeX cleanup

### E1. Find missing / unused citations
```text
Use stat-writing. Check citation ↔ bib consistency for main.tex and refs.bib.
Run scripts/check_bib.py and report missing keys and unused entries.
Then propose fixes (add missing bib entries or replace citation keys).
```

### E2. BibTeX hygiene improvements
```text
Use stat-writing. Clean up refs.bib:
- protect capitalization with braces,
- fix page ranges to use --,
- ensure @article has volume/pages,
- ensure @book has publisher/address when appropriate.
Return a patch-style diff (or a cleaned refs.bib).
```

### E3. Cross-reference/label audit
```text
Use stat-writing. Audit labels/refs in main.tex.
Ensure prefixes sec:/fig:/tab:/eq: and report undefined or unused labels.
Suggest renames if convention is inconsistent.
```

---

## Recipe F — Response to reviewers

### F1. Full point-by-point response
```text
Use stat-writing. Draft a point-by-point response letter.
Start with an overview. Then for each reviewer comment: quote it, respond politely, and quote revised manuscript text.
If revised text isn't provided, propose the exact new sentences and mark them as "Proposed revision".
Comments:
(paste)
```

### F2. Respond + produce a revision plan
```text
Use stat-writing. Based on the reviewer comments below, produce:
(1) a response letter draft,
(2) a revision checklist with tasks grouped by section.
Comments:
(paste)
```

---

## Recipe G — Outline → full section drafting

### G1. Turn bullets into a complete Methods section
```text
Use stat-writing. Expand this outline into a complete Methods section in LaTeX.
Do not invent results; insert \todo{...} for missing details.
Outline:
- Overview: ...
- Model: ...
- Estimation: ...
- Inference: ...
```

### G2. Turn bullets into a complete Introduction
```text
Use stat-writing. Expand this outline into an Introduction.
Must include: importance, gap, contributions, roadmap.
Outline:
- Context: ...
- Related work: ...
- Gap: ...
- Contributions: ...
```

---

## Recipe H — “One command” audit in terminal

If you want a fast pre-submission check:

```bash
python skills/stat-writing/scripts/audit_paper.py --tex main.tex --bib refs.bib
```

Then feed the output back to Codex:

```text
Use stat-writing. Here is the audit output (paste). Fix the HIGH items first and propose LaTeX patches.
```
