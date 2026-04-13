# Skill: $code-change-verification

Run this skill before marking any task complete when `src/` was changed.

## Checklist

- [ ] `npm test` exits 0 (or `python -m pytest` exits 0)
- [ ] `npm run lint` exits 0
- [ ] `npm run typecheck` exits 0 (if applicable)
- [ ] No new `console.log` / `print` debug statements left in src files
- [ ] Every changed function has an updated or new test covering the change
- [ ] No file in a forbidden zone (see `docs/agents/invariants.md`) was modified

## On failure

Fix the failure before opening the PR. Do not open a PR with a failing
verification. If the failure is outside the task scope (pre-existing), note it
explicitly in the PR description under a `## Pre-existing issues` section.
