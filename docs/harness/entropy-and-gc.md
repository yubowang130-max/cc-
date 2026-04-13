# Entropy and garbage collection

*Human-maintained. Codex must not modify this file.*

## The entropy problem

Agent-generated codebases accumulate entropy over time:
- Documentation drifts from the actual code
- Naming conventions diverge as different agents handle different modules
- Dead code accumulates from abandoned attempts
- Harness files (AGENTS.md, skills) reference paths that have moved

Left unchecked, entropy makes the agent less effective over time.

## Scheduled maintenance agents

Run these on a regular cadence (weekly or triggered by CI):

### Doc-gardening agent

Prompt: see `prompts/doc-gardener.md`

Checks:
- Do file paths referenced in `docs/agents/` still exist?
- Do command examples in `docs/agents/environment.md` still work?
- Are there exported symbols with no docstring?

### Harness-enforcer agent

Prompt: see `prompts/harness-enforcer.md`

Checks:
- Are there new patterns in `src/` that violate the dependency direction?
- Are there files that should have tests but don't?
- Are there TODO comments older than 30 days?

## Triggers for a manual GC pass

- After a large refactor
- When CI time increases by more than 20%
- When agent error rate on a task type increases noticeably
- Before onboarding a new engineer or agent role
