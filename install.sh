#!/usr/bin/env bash
# Links skills (folders with a SKILL.md) and agents (*.md under an agents/ folder) from a
# skills repo into a Claude Code config dir. Never overwrites a real file or directory;
# an existing symlink to somewhere else is only replaced with --force.
#
#   ./install.sh                                  # everything in this repo -> ~/.claude
#   ./install.sh --only review,sec-audit --src ~/Projects/Institucional/claude-skills
#   ./install.sh --dest ./my-repo/.claude --dry-run
#
# The legacy-migration agents are linked per project: pass --src <repo>/legacy-migration.
set -euo pipefail

src="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/.claude"
only=""
force=0
dry=0

while [ $# -gt 0 ]; do
  case "$1" in
    --src) src="$(cd "$2" && pwd)"; shift 2 ;;
    --dest) dest="$2"; shift 2 ;;
    --only) only=",$2,"; shift 2 ;;
    --force) force=1; shift ;;
    --dry-run) dry=1; shift ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

wanted() { [ -z "$only" ] || [[ "$only" == *",$1,"* ]]; }

link() {
  local target="$1" path="$2"
  if [ -L "$path" ]; then
    [ "$(readlink "$path")" = "$target" ] && { echo "ok      $path"; return; }
    if [ "$force" -eq 0 ]; then echo "skip    $path -> $(readlink "$path") (use --force)"; return; fi
  elif [ -e "$path" ]; then
    echo "skip    $path exists and is not a symlink"; return
  fi
  echo "link    $path -> $target"
  [ "$dry" -eq 1 ] || { mkdir -p "$(dirname "$path")"; ln -sfn "$target" "$path"; }
}

found=0
while IFS= read -r skill_md; do
  dir="$(dirname "$skill_md")"; name="$(basename "$dir")"
  wanted "$name" || continue
  found=1; link "$dir" "$dest/skills/$name"
done < <(find "$src" -name SKILL.md -not -path '*/.git/*' -not -path '*/.vscode/*' -not -path '*/node_modules/*' | sort)

while IFS= read -r agent_md; do
  name="$(basename "$agent_md" .md)"
  wanted "$name" || continue
  found=1; link "$agent_md" "$dest/agents/$name.md"
done < <(find "$src" -path '*/agents/*.md' -not -path "$src/legacy-migration/*" -not -path '*/.git/*' -not -path '*/.vscode/*' -not -path '*/.claude/*' | sort)

[ "$found" -eq 1 ] || { echo "Nothing matched in $src" >&2; exit 1; }
