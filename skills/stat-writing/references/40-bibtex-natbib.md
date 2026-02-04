# BibTeX + natbib + compilation workflow

## Citation commands (natbib)
- `\citep{KEY}`: parenthetical
- `\citet{KEY}`: textual
- `\citep[see][p.~26]{KEY}`: with optional notes

Avoid manual author-year formatting; use citation commands consistently.

## Compilation
Common sequences:
- `pdflatex` → `bibtex` → `pdflatex` → `pdflatex`
- Or: `latexmk -pdf` (recommended)

## BibTeX hygiene checklist
- **Key convention**: choose a stable key naming style and stick to it.
- **Protect capitalisation**: wrap proper nouns/acronyms in braces: `{B}ayesian`, `{M}CMC`.
- **Page ranges**: use double dashes: `pages = {110--118}`.
- **Entry type**: use appropriate entry types (`@article`, `@book`, `@incollection`, `@inproceedings`).
- **Missing fields**: check volume/pages for articles; publisher/address for books (venue dependent).
- **Duplicate keys**: never.

## Script
Run:
```bash
python scripts/check_bib.py --tex main.tex --bib refs.bib
```
It reports:
- cited-but-missing keys
- bib entries not cited
- basic hygiene warnings

## Guardrail
Never invent citations. If a citation is needed but unknown, insert `\todo{add citation}`.
