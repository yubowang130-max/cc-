# Environment setup

## One-command boot

```bash
# Install all dependencies
npm install          # JS/TS projects
pip install -r requirements.txt  # Python projects (if present)
```

If neither file exists yet, do not fail - the repo may be in early scaffolding.

## Key commands

| Command | Purpose |
|---|---|
| `npm test` | Run full test suite |
| `npm run lint` | Lint and format check |
| `npm run build` | Compile TypeScript |
| `python -m pytest` | Run Python tests (if applicable) |
| `npm run typecheck` | Type checking |

## Per-task isolation

Each Codex task should work on its own Git branch:

```bash
git checkout -b feat/<short-slug>
```

Never commit directly to `main`.

## Environment variables

Copy `.env.example` to `.env` before running anything that requires secrets.
Never commit `.env`.
