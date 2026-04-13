# Skill: $api-compatibility-check

Run this skill before changing any exported symbol (function, class, type, constant).

## Checklist

- [ ] No existing positional parameter removed or reordered
- [ ] New optional parameters appended at the end only
- [ ] If a breaking change is unavoidable: task is L2 -> submit `PAUSE` block
- [ ] Deprecation notice added to old symbol if it still exists (with migration path)
- [ ] CHANGELOG or PR description documents the interface change

## What counts as a breaking change

- Removing an exported name
- Changing a parameter from optional to required
- Changing a return type in a non-additive way
- Changing serialised output format (JSON keys, ordering)
