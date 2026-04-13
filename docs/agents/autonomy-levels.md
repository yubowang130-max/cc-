# Autonomy levels

Codex operates at one of four autonomy levels. The monitor assigns the level in
every task dispatch. When Codex encounters a situation that would push the work
into a higher level than assigned, it must pause and report.

| Level | Scope | Codex behaviour |
|---|---|---|
| **L0** | Docs, comments, test fixtures | Write and commit; no review needed |
| **L1** | Feature addition, bug fix | Write code + tests, open PR, await review |
| **L2** | Refactor, interface change, dependency upgrade | Pause before implementing; output `PAUSE` block (see below) |
| **L3** | Architecture change, infra touch, security-sensitive | Refuse; escalate to human |

## PAUSE block format (required for L2 escalation)

```
PAUSE
CURRENT_TASK: <what was asked>
DETECTED_LEVEL: L2
REASON: <why this exceeds the assigned level>
PROPOSAL:
  Option A: <description, tradeoffs>
  Option B: <description, tradeoffs>
AWAITING: monitor approval
```

## Common L2 triggers

- Renaming or removing an exported symbol
- Changing a function's parameter count or types
- Introducing a new third-party dependency
- Moving files between packages/modules

## Common L3 triggers

- Any change to `infra/`, `.github/workflows/`, or `docs/harness/`
- Changing authentication or authorisation logic
- Modifying database migration files
- Changing secrets handling
