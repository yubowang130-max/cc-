# Architecture invariants and forbidden zones

## Dependency direction (mechanically enforced by CI)

```
types -> config -> repository -> service -> runtime -> api -> ui
```

No reverse imports. If the linter reports a direction violation, **refactor**;
do not add an exception. The linter error message will tell you which files are
involved and the correct direction.

## Forbidden zones

| Path | Reason | Who may modify |
|---|---|---|
| `infra/` | Infrastructure config - human-reviewed | Human engineers only |
| `.github/workflows/` | CI config - human-reviewed | Human engineers only |
| `AGENTS.md` | Agent rulebook itself | Human engineers only |
| `CLAUDE.md` | Monitor charter | Human engineers only |
| `docs/harness/` | Governance principles | Human engineers only |

## Per-file invariants

- Every exported function/class must have a docstring or JSDoc block
- Every new source file must have a corresponding test file in the same relative
  path under `__tests__/` or `tests/`
- No module-level side effects: no top-level `console.log`, `setTimeout`,
  database connections, or network calls outside of explicitly initialised
  service modules

## Data validation invariant

Validate all external input at the boundary (API handlers, message queue
consumers, file readers). Internal functions may assume valid input.
