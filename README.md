# Statistical Writing Workbench (One Codex Skill)

This repo packages a **single Agent Skill**—`stat-writing`—that helps you write and revise **statistical research papers in LaTeX**.

The skill supports common real workflows:

1. **Finished paper → write compliant Abstract + Keywords**
2. **Paper audit** (intro/methods/simulation/results/discussion, figures/tables, notation, English, BibTeX)
3. **Reviews arrived → write a point-by-point Response to Reviewers**
4. **Outline → expand into a complete section** (LaTeX-ready)

Instead of dozens of skills, this design uses:

- **One skill**: `skills/stat-writing/SKILL.md` (router + workflows)
- A **reference library**: `skills/stat-writing/references/` (section-by-section guidance)
- Optional **scripts**: `skills/stat-writing/scripts/` (deterministic checks)

---

## Install (recommended: install once, use everywhere)

### For OpenAI Codex (CLI + IDE extension)
Codex reads skills from `$CODEX_HOME/skills` (often `~/.codex/skills`). Some installs still use
`~/.agents/skills`. The installer auto-detects the destination and prefers `~/.codex/skills`
if it already exists. You can always override with `--dest`.

This repo ships an `install.sh` helper.

**Symlink install (recommended):**
```bash
./install.sh link --codex
```

**Copy install:**
```bash
./install.sh copy --codex
```

**Override destination or source:**
```bash
./install.sh link --codex --dest ~/.codex/skills
./install.sh link --codex --source /path/to/skills
```

**Repo-local install (per-repo skills):**
```bash
./install.sh link --codex --dest <repo>/.agents/skills
```

Note: The installer **replaces** any existing skill folder with the same name at the destination
(it removes the old target before linking or copying).

After installing, restart Codex (CLI or VS Code extension) so it reloads skills.

---

## Quickstart (prompts you can copy/paste)

> Tip: You can explicitly invoke the skill by typing `$stat-writing` (or using the `/skills` picker if available). Otherwise, just ask normally and Codex can pick it implicitly.

### 1) Finished paper → Abstract + Keywords
```text
Use stat-writing. Read main.tex and draft:
(1) a submission-ready abstract (6–8 sentences, no citations, no math notation),
(2) 6–10 keywords (alphabetical, not repeating title terms).
Output LaTeX blocks for \begin{abstract}...\end{abstract} and \keywords{...}.
Then provide a short compliance checklist.
```

### 2) Audit my paper for what’s “not up to standard”
```text
Use stat-writing. Audit main.tex (+ refs.bib if available).
Run scripts/check_tex.py and scripts/check_bib.py if you can.
Return: top 10 issues ranked HIGH/MED/LOW, each with location + why it matters + concrete LaTeX edits.
```

### 3) Response to reviewers (point-by-point)
```text
Use stat-writing. Here are the reviewer comments (verbatim). Draft a point-by-point response letter.
Constraints: overview first; quote each comment; polite; accept blame for unclear writing; self-contained (quote revised text); respond to every point.
```

### 4) Outline → complete section drafting
```text
Use stat-writing. Expand the following outline into a complete LaTeX Methods section.
Do not invent results or citations; add \todo{...} placeholders where information is missing.
Outline:
- ...
```

---

## Scripts (optional, Python 3)

From the skill folder:

```bash
python skills/stat-writing/scripts/check_tex.py path/to/main.tex
python skills/stat-writing/scripts/check_bib.py --tex path/to/main.tex --bib path/to/refs.bib
python skills/stat-writing/scripts/audit_paper.py --tex path/to/main.tex --bib path/to/refs.bib
```

These scripts do **not** compile LaTeX and do **not** use the network.

---

## Repository layout

```
skills/
  stat-writing/
    SKILL.md
    references/
    scripts/
    assets/
docs/
  USAGE.md
install.sh
LICENSE
```

---

## License

CC0-1.0 (public domain dedication).

---

## Attribution

The checklists and section guidance are adapted from the open textbook/website **“Statistical Writing”** (statds).
