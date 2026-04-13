# Skill: $write-task-memory

Run this skill at the end of every completed task (before closing the PR).

## Steps

1. Collect the following information:
   - Today's date (YYYY-MM-DD)
   - Task slug (short identifier from the branch name)
   - One-sentence task description (from the original dispatch)
   - Outcome: APPROVED / REJECTED n times then APPROVED / ABANDONED
   - Files changed (from `git diff --name-only main`)
   - Key decisions made during implementation (or "none")
   - Gotchas: anything unexpected that slowed progress (or "none")

2. Format as:

```
### YYYY-MM-DD - <slug>
**Task:** <description>
**Outcome:** <outcome>
**Files changed:** <list>
**Key decisions:** <text>
**Gotchas:** <text>
```

3. Prepend the entry to `docs/brain/memory/task-log.md`
   (insert after the `---` separator line, before any existing entries).

4. If a significant architectural choice was made, also run `$write-decision`.

## Done when

The new entry appears at the top of `task-log.md` with all fields filled.
