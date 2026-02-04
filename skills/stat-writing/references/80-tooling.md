# Tooling for writing statistical papers (LaTeX workflows)

## Build/compile workflow
Recommended: use `latexmk` so you don’t have to remember the BibTeX pass order.

### latexmk
Typical command:
```bash
latexmk -pdf main.tex
```

### Makefile (optional)
A small `Makefile` makes builds repeatable:
```make
paper:
	latexmk -pdf main.tex
clean:
	latexmk -C
```

## Version control
- Use git from day one.
- Commit often with meaningful messages.
- Keep figure generation scripts in the repo.

## Reproducibility
- If the paper includes simulations/analysis, aim for one command that rebuilds results/figures.
- Record random seeds.
- Keep data access instructions clear (or provide synthetic alternatives if data are private).

## Where scripts fit
This skill ships scripts in `skills/stat-writing/scripts/`:
- `check_tex.py`: heuristics for LaTeX writing issues
- `check_bib.py`: citation ↔ bib consistency
- `audit_paper.py`: runs both

These scripts are safe: no network, no compilation required.
