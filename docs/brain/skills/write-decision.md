# Skill: $write-decision

Run this skill when a significant architectural decision is made.

## Trigger conditions

- A new dependency is added
- A module boundary is established or changed
- A project-wide pattern is adopted
- A previous decision is reversed

## Steps

1. Collect:
   - Today's date
   - Decision title (short noun phrase)
   - Context: why was this decision needed?
   - Decision: what was chosen?
   - Alternatives considered: what else was evaluated?
   - Consequences: what does this enable or constrain?

2. Format as:

```
### YYYY-MM-DD - <title>
**Context:** <text>
**Decision:** <text>
**Alternatives considered:** <text>
**Consequences:** <text>
**Status:** ACTIVE
```

3. Prepend the entry to `docs/brain/memory/decision-log.md`.

## Done when

The new entry appears at the top of `decision-log.md`.
