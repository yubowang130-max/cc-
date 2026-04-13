# PR review checklist

Used by the monitor when reviewing a Codex PR.

## Correctness

- [ ] The implementation matches the task spec
- [ ] Done criteria from the dispatch are met
- [ ] No logic errors visible in the diff

## Coverage

- [ ] Tests cover the new/changed logic
- [ ] Edge cases handled (null, empty, boundary values)
- [ ] No dead code introduced

## Standards

- [ ] Commit messages follow format (`docs/agents/pr-guide.md`)
- [ ] PR description complete (what, why, files, checklist)
- [ ] No forbidden zones modified
- [ ] Dependency direction not violated

## CI

- [ ] All checks green
- [ ] No new lint warnings

## If REJECT

Output:
```
REJECT: <specific reason(s)>
NEW_SPEC:
  TASK: <revised task description>
  SCOPE: <updated scope>
  FORBIDDEN: <updated forbidden list>
  DONE WHEN: <updated verifiable criteria>
  AUTONOMY LEVEL: L<n>
  CONTEXT: <what went wrong and what to do differently>
```
