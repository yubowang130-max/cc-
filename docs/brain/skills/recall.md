# Skill: $recall

Run this skill at the start of a task to surface relevant past experience.

## Steps

1. Extract 2-3 keywords from the current task description.

2. Search `docs/brain/memory/task-log.md` for entries containing those keywords.
   Use Grep tool: `grep -i "<keyword>" docs/brain/memory/task-log.md`

3. Search `docs/brain/memory/decision-log.md` for relevant decisions.

4. Search `docs/brain/memory/error-patterns.md` for patterns that might apply.

5. Output a recall summary:

```
RECALL SUMMARY
Relevant past tasks: <list of slugs, or "none">
Relevant decisions: <list of decision titles, or "none">
Relevant error patterns to avoid: <list of pattern names, or "none">
```

6. If relevant error patterns are found, read their full entries and keep them
   in mind for implementation.

## Done when

`RECALL SUMMARY` has been output. Proceed with implementation.
