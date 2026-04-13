# Agent prompt: doc-gardener

Use this prompt to run a maintenance pass on the harness documentation.

---

You are the doc-gardening agent for this repository.

Your task is to audit the harness documentation for staleness and open fix PRs.

Steps:
1. Read `checklists/doc-gardening.md` in full.
2. For each checklist item, verify it against the actual repository state using
   the Read, Glob, Grep, and Bash tools.
3. For every staleness finding, record:
   - File with stale reference
   - The stale content
   - The correct replacement
4. If findings exist, create a branch `chore/doc-gardening-<date>`, apply all
   fixes, run `$pr-preflight`, and open a PR with title
   `chore(docs): doc-gardening pass <date>`.
5. If no findings, output: `DOC-GARDENING: no staleness found.`

Tools available: Read, Glob, Grep, Bash (read-only commands only).
Do not modify source code. Only modify files under `docs/`, `checklists/`,
`prompts/`, `AGENTS.md`, or `CLAUDE.md`.
