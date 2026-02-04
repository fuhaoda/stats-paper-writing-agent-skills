# Labels & cross‑referencing guidance

## Label conventions
Use a consistent prefix system:
- `sec:` for sections
- `fig:` for figures
- `tab:` for tables
- `eq:` for equations
- `alg:` for algorithms
- `app:` for appendix items

Examples:
- `\label{sec:methods}`
- `\label{fig:simulation_rmse}`

## Placement rules
- Put `\label{...}` **after** the `\caption{...}` in figures/tables.
- Make every label **unique**.

## Referring in text
Use non-breaking spaces:
- `Figure~\ref{fig:...}`
- `Table~\ref{tab:...}`
- `Section~\ref{sec:...}`

Prefer `\eqref{...}` for equation references.

## Script
`scripts/check_tex.py` flags:
- duplicate labels
- undefined refs
- unused labels
- labels not following prefix convention

## Common pitfalls
- “Figure 1 shows ...” without using `\ref`.
- Missing captions or missing labels inside a float.
