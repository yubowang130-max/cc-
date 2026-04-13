# Skill: $pr-preflight

Run this skill before opening any PR.

## Checklist

- [ ] Branch name follows convention (see `docs/agents/pr-guide.md`)
- [ ] Commit messages follow format
- [ ] PR description filled out completely (what, why, files, checklist)
- [ ] `$code-change-verification` already passed (if src/ was touched)
- [ ] No merge conflicts with `main`
- [ ] PR touches only files within the `SCOPE` specified in the task dispatch
- [ ] If scope was exceeded, `PAUSE` block was submitted and approved

## How to open the PR

```bash
git push origin <branch-name>
gh pr create --title "<type>(<scope>): <description>" --body "$(cat .pr-body.md)"
```

Write the PR body to `.pr-body.md` first (gitignored), then pass it to `gh`.
