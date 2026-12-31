#!/usr/bin/env bash
# Copies every skill, agent, and guide in this repository into Claude Code, Gemini/Antigravity, Cursor, or Codex.
# Usage:
#   ./install.sh
#   ./install.sh --target gemini
#   ./install.sh --target all
#   ./install.sh --target claude --skip-global-rules
set -euo pipefail

TARGET="claude"
SKIP_GLOBAL_RULES=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target|-t)
      TARGET="${2:-}"
      shift 2
      ;;
    --skip-global-rules)
      SKIP_GLOBAL_RULES=1
      shift
      ;;
    -h|--help)
      echo "Usage: ./install.sh [--target claude|gemini|cursor|codex|all] [--skip-global-rules]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

case "$TARGET" in
  claude|gemini|cursor|codex|all) ;;
  *)
    echo "Invalid target: $TARGET (expected claude, gemini, cursor, codex, or all)" >&2
    exit 1
    ;;
esac

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MARK=".installed-by-noaman"

if [[ "$TARGET" == "all" ]]; then
  TARGETS=(claude gemini cursor codex)
else
  TARGETS=("$TARGET")
fi

for t in "${TARGETS[@]}"; do
  SKILLS=""
  AGENTS=""
  RULES=""

  case "$t" in
    claude)
      BASE="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
      SKILLS="$BASE/skills"
      AGENTS="$BASE/agents"
      RULES="$BASE/rules"
      ;;
    gemini)
      SKILLS="$HOME/.gemini/config/skills"
      ;;
    cursor)
      SKILLS="$HOME/.cursor/skills"
      ;;
    codex)
      BASE="${CODEX_HOME:-$HOME/.codex}"
      SKILLS="$BASE/skills"
      ;;
  esac

  mkdir -p "$SKILLS"
  [[ -n "$AGENTS" ]] && mkdir -p "$AGENTS"
  [[ -n "$RULES" && "$SKIP_GLOBAL_RULES" -eq 0 ]] && mkdir -p "$RULES"

  DONE=()
  SKIPPED=()

  while IFS= read -r -d '' skill_file; do
    from_dir="$(dirname "$skill_file")"
    name="$(basename "$from_dir")"
    to_dir="$SKILLS/$name"
    if [[ -e "$to_dir" ]]; then
      if [[ ! -f "$to_dir/$MARK" ]]; then
        SKIPPED+=("$name")
        continue
      fi
      rm -rf "$to_dir"
    fi
    cp -R "$from_dir" "$to_dir"
    : > "$to_dir/$MARK"
    DONE+=("$name")
  done < <(find "$SCRIPT_DIR" -name "SKILL.md" -print0)

  # Only write shared guides/agents inside noaman-research-writing if this installer owns it.
  OWNED_ROOT=0
  for item in "${DONE[@]}"; do
    [[ "$item" == "noaman-research-writing" ]] && OWNED_ROOT=1
  done

  if [[ "$OWNED_ROOT" -eq 1 ]]; then
    SHARED="$SKILLS/noaman-research-writing/references"
    mkdir -p "$SHARED"
    while IFS= read -r -d '' md_file; do
      cp -f "$md_file" "$SHARED/"
    done < <(find "$SCRIPT_DIR" -mindepth 2 -maxdepth 2 -type f -name "*.md" -print0)

    SHARED_AGENTS="$SKILLS/noaman-research-writing/agents"
    mkdir -p "$SHARED_AGENTS"
    if [[ -d "$SCRIPT_DIR/7 Multi Agents/agents" ]]; then
      cp -f "$SCRIPT_DIR/7 Multi Agents/agents"/noaman-*.md "$SHARED_AGENTS/" 2>/dev/null || true
    fi
  fi

  if [[ -n "$AGENTS" ]]; then
    if [[ -d "$SCRIPT_DIR/7 Multi Agents/agents" ]]; then
      cp -f "$SCRIPT_DIR/7 Multi Agents/agents"/noaman-*.md "$AGENTS/" 2>/dev/null || true
    fi
    if [[ -d "$SCRIPT_DIR/4 Review/sr-screener/agents" ]]; then
      cp -f "$SCRIPT_DIR/4 Review/sr-screener/agents"/*.md "$AGENTS/" 2>/dev/null || true
    fi
  fi

  if [[ -n "$RULES" && "$SKIP_GLOBAL_RULES" -eq 0 && -f "$SCRIPT_DIR/6 AI & Plag/WIKIPEDIA-AI-RULES.md" ]]; then
    cp -f "$SCRIPT_DIR/6 AI & Plag/WIKIPEDIA-AI-RULES.md" "$RULES/"
  fi

  echo "[$t] Installed ${#DONE[@]} skills in $SKILLS:"
  if [[ ${#DONE[@]} -gt 0 ]]; then
    printf '  /%s\n' "${DONE[@]}" | sort
  fi
  if [[ ${#SKIPPED[@]} -gt 0 ]]; then
    echo "[$t] Left alone (not installed by this script): ${SKIPPED[*]}"
  fi
done

echo "Done. Open a new chat in your agent and start with /noaman-research-writing."
