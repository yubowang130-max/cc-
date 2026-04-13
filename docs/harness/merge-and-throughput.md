# Merge cadence and throughput

*Human-maintained. Codex must not modify this file.*

## PR size target

Keep PRs small and focused. Target: one logical change per PR, ideally under
400 lines changed. Large PRs are harder for the monitor to review and harder
for the agent to keep coherent.

If a task naturally produces a large PR, break it into a sequence:
1. Scaffolding PR (types, interfaces, empty implementations)
2. Implementation PR
3. Test PR (if tests are substantial)

## Merge requirements

- All CI checks pass
- Monitor has reviewed and approved
- No merge conflicts
- PR description complete

## Throughput anti-patterns

- **Batching unrelated changes**: one PR per concern, always
- **Skipping tests to ship faster**: CI enforces this; shortcuts compound debt
- **Merging with failing lint**: lint failures predict deeper issues

## When throughput drops

If the agent is producing more REJECTs than APPROVEs, investigate:
1. Is the task spec ambiguous? Improve the done criteria.
2. Is a skill missing? Add it to `docs/agents/skills/`.
3. Is an invariant not enforced mechanically? Add a linter rule.
4. Is AGENTS.md stale? Run the doc-gardening agent.
