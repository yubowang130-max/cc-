# PR and commit conventions

## Commit message format

```
<type>(<scope>): <short imperative description>

[optional body - what and why, not how]
```

Types: `feat` `fix` `chore` `docs` `test` `refactor` `perf`

Examples:
```
feat(auth): add refresh token rotation
fix(api): handle null user in profile endpoint
chore(deps): upgrade typescript to 5.4
```

## PR description template

```
## What
<one paragraph describing the change>

## Why
<one paragraph describing the motivation>

## Files changed
- `src/...` - <reason>

## Tests
- [ ] Unit tests added/updated
- [ ] All existing tests pass (`npm test`)
- [ ] Linter passes (`npm run lint`)

## Checklist
- [ ] No forbidden zones modified
- [ ] `$pr-preflight` skill completed
- [ ] Autonomy level matches task dispatch
```

## Branch naming

```
feat/<slug>
fix/<slug>
chore/<slug>
```

Never use `main`, `master`, `dev`, or `staging` as a working branch name.
