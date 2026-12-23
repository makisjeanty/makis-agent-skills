#!/usr/bin/env bash
# Propagate shared knowledge files from makis-digital-dev-rules to all other Makis Digital skills,
# and keep agent-central's internal catalog/workflows mirrors in sync with dev-rules.
# Third-party skills and skills with a .no-sync marker file are skipped.
# Usage: bash scripts/sync-knowledge.sh

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
SKILLS_ROOT="$REPO_ROOT/skills"
DEV_RULES_REFS="$SKILLS_ROOT/makis-digital-dev-rules/references"
SOURCE_KNOWLEDGE="$DEV_RULES_REFS/knowledge"

if [ ! -d "$SOURCE_KNOWLEDGE" ]; then
  echo "Error: Knowledge source not found: $SOURCE_KNOWLEDGE" >&2
  exit 1
fi

synced=0
skipped=0

for skill_dir in "$SKILLS_ROOT"/makis-digital-*/; do
  [ -d "$skill_dir" ] || continue
  skill_name="$(basename "$skill_dir")"

  # Never sync back to the source skill
  if [ "$skill_name" = "makis-digital-dev-rules" ]; then
    continue
  fi

  if [ -f "$skill_dir/.no-sync" ]; then
    echo "Skipped $skill_name (.no-sync)"
    skipped=$((skipped + 1))
    continue
  fi

  dest_knowledge="$skill_dir/references/knowledge"
  if [ ! -d "$dest_knowledge" ]; then
    mkdir -p "$dest_knowledge"
  fi

  cp "$SOURCE_KNOWLEDGE"/*.md "$dest_knowledge/"

  # Keep agent-central's routing catalog and workflows synced with dev-rules
  if [ "$skill_name" = "makis-digital-agent-central" ]; then
    for ref_file in skill-catalog.md workflows.md; do
      if [ -f "$DEV_RULES_REFS/$ref_file" ]; then
        cp "$DEV_RULES_REFS/$ref_file" "$dest_knowledge/$ref_file"
      fi
    done
  fi

  echo "Synced knowledge -> $skill_name"
  synced=$((synced + 1))
done

echo ""
echo "Done. $synced skill(s) updated, $skipped skipped."
