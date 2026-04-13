# Skill: $reflect

Run this skill immediately when a REJECT or CI failure occurs.
Do NOT retry the task before completing this skill.

## Steps

1. Read the full REJECT message or CI failure log.

2. Identify:
   - What went wrong (observable symptom)
   - Why it went wrong (root cause - be specific)
   - What to do differently on the next attempt

3. Check `docs/brain/memory/error-patterns.md`:
   - Is this a pattern already listed?
     - YES -> note that the same mistake was repeated; escalate severity in the
       reflection entry
     - NO -> add a new entry to `error-patterns.md` using the format in that file

4. Write a reflection entry using the template in
   `docs/brain/reflection/reflection-template.md`.

5. Prepend the entry to `docs/brain/reflection/reflection-log.md`.

6. Output a one-sentence summary of the correction:
   `REFLECTION COMPLETE: <what I will do differently>`

7. Only after outputting that line: proceed with the retry.

## Done when

- Reflection entry exists in `reflection-log.md`
- If new pattern: entry exists in `error-patterns.md`
- `REFLECTION COMPLETE: ...` has been output
