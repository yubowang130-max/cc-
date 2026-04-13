# Legibility and feedback loops

*Human-maintained. Codex must not modify this file.*

## Why legibility matters

From the agent's perspective, anything not in context does not exist. A
codebase is legible when an agent can reason about the full business domain
from the repository alone, without needing external context.

## Practices for maintaining legibility

### Structured error messages

When a linter or CI check fails, the error message should:
1. Name the violated rule
2. Point to the file and line
3. State what the correct form is

Bad: `Error: dependency violation`
Good: `Error: services/user.ts imports from ui/components - only allowed
direction is types->config->repository->service->runtime->api->ui`

### Queryable traces

Log agent actions in a structured format (JSON preferred). Include:
- Task ID
- Files read
- Files modified
- Commands run
- Exit codes

### Repeatable verification

Every verification step must be a command that exits 0 on success and non-zero
on failure. Avoid checks that require human interpretation.

## Feedback loop design

The canonical loop:

```
Monitor dispatches spec
  -> Codex reads AGENTS.md + relevant sub-docs
  -> Codex implements
  -> Codex runs $code-change-verification
  -> Codex opens PR
  -> CI runs
  -> On CI failure: failure log -> monitor -> new spec -> Codex retry
  -> On CI pass: monitor reviews diff -> APPROVE or REJECT+NEW_SPEC
```

Aim for the loop to complete without human intervention for L0 and L1 tasks.
