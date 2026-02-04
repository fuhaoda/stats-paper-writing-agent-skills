#!/usr/bin/env bash
set -euo pipefail

# install.sh — install Agent Skills for OpenAI Codex (CLI + IDE extension)
#
# Usage:
#   ./install.sh link --codex              # symlink skills into Codex skills dir
#   ./install.sh copy --codex              # copy skills into Codex skills dir
#   ./install.sh link --codex --dest PATH  # override destination
#   ./install.sh link --codex --source PATH
#
# Expected repo layout:
#   ./skills/<skill-name>/SKILL.md
#
# Notes:
# - Docs mention $HOME/.agents/skills, but many Codex installs also use
#   $CODEX_HOME/skills (often $HOME/.codex/skills). This script detects and uses
#   whichever exists (preferring ~/.codex/skills if present), unless --dest is given.

MODE="${1:-}"
shift || true

if [[ "$MODE" != "link" && "$MODE" != "copy" ]]; then
  echo "Usage: $0 <link|copy> --codex [--dest PATH] [--source PATH]"
  exit 2
fi

USE_CODEX=false
DEST=""
SOURCE="$(pwd)/skills"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --codex)
      USE_CODEX=true
      shift
      ;;
    --dest)
      DEST="${2:-}"
      shift 2
      ;;
    --source)
      SOURCE="${2:-}"
      shift 2
      ;;
    -h|--help)
      echo "Usage: $0 <link|copy> --codex [--dest PATH] [--source PATH]"
      exit 0
      ;;
    *)
      echo "Unknown argument: $1"
      exit 2
      ;;
  esac
done

if ! $USE_CODEX; then
  echo "Error: please pass --codex"
  exit 2
fi

if [[ ! -d "$SOURCE" ]]; then
  echo "Error: source skills directory not found: $SOURCE"
  exit 1
fi

detect_codex_skills_dir() {
  if [[ -n "${CODEX_HOME:-}" ]]; then
    echo "${CODEX_HOME%/}/skills"
    return
  fi

  if [[ -d "$HOME/.codex/skills" ]]; then
    echo "$HOME/.codex/skills"
    return
  fi

  if [[ -d "$HOME/.agents/skills" ]]; then
    echo "$HOME/.agents/skills"
    return
  fi

  echo "$HOME/.codex/skills"
}

if [[ -z "$DEST" ]]; then
  DEST="$(detect_codex_skills_dir)"
fi

mkdir -p "$DEST"

echo "Installing skills from: $SOURCE"
echo "Into: $DEST"
echo "Mode: $MODE"

shopt -s nullglob
found_any=false
for d in "$SOURCE"/*; do
  [[ -d "$d" ]] || continue
  if [[ -f "$d/SKILL.md" ]]; then
    found_any=true
    name="$(basename "$d")"
    target="$DEST/$name"

    if [[ -e "$target" || -L "$target" ]]; then
      rm -rf "$target"
    fi

    if [[ "$MODE" == "link" ]]; then
      ln -s "$d" "$target"
      echo "LINKED: $name"
    else
      cp -R "$d" "$target"
      echo "COPIED: $name"
    fi
  fi
done

if ! $found_any; then
  echo "Warning: No skills found in $SOURCE (expected subdirs containing SKILL.md)"
fi

cat <<EOF

Done.

Verification tips:
  1) Restart Codex completely (CLI and/or IDE extension).
  2) In Codex, run: /skills
  3) If skills still do not appear, check:
       - you're running the OpenAI Codex binary (which codex; codex --version)
       - ~/.codex/config.toml has not disabled the skill via [[skills.config]] entries

EOF
