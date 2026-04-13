#!/usr/bin/env bash
# Checks that every skill referenced in AGENTS.md exists on disk.
# Exits non-zero if any skill file is missing.

set -euo pipefail

AGENTS_FILE="AGENTS.md"
SKILLS_DIR="docs/agents/skills"
ERRORS=0

# Extract skill names from the mandatory skills table (lines with $skill-name)
while IFS= read -r line; do
  if [[ "$line" =~ \$([a-z-]+) ]]; then
    skill="${BASH_REMATCH[1]}"
    skill_file="${SKILLS_DIR}/${skill}.md"
    if [[ ! -f "$skill_file" ]]; then
      echo "ERROR: AGENTS.md references \$$skill but $skill_file does not exist"
      ERRORS=$((ERRORS + 1))
    fi
  fi
done < "$AGENTS_FILE"

if [[ $ERRORS -gt 0 ]]; then
  echo "Harness freshness check failed: $ERRORS missing skill file(s)"
  exit 1
fi

echo "Harness freshness check passed."
