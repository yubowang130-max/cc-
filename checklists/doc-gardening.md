# Doc-gardening checklist

Run weekly or after any large refactor. Can be executed by the doc-gardening agent
(see `prompts/doc-gardener.md`).

## File reference freshness

- [ ] Every file path mentioned in `docs/agents/` exists on disk
- [ ] Every command in `docs/agents/environment.md` exits 0 when run
- [ ] Every skill in `docs/agents/skills/` reflects current project conventions

## Symbol freshness

- [ ] No exported symbol referenced in docs has been renamed or removed
- [ ] No module path in import examples has moved

## Harness file freshness

- [ ] `docs/agents/invariants.md` reflects current forbidden zones
- [ ] `docs/agents/autonomy-levels.md` L2/L3 trigger lists are still accurate
- [ ] `AGENTS.md` skill table matches files that actually exist under
      `docs/agents/skills/`

## On finding staleness

Open a PR with type `chore(docs):` that updates the stale references.
Do not leave stale docs; they degrade agent performance.
