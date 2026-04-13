# Agent working manual - table of contents

This file is the index. Codex reads it at the start of every task and navigates
to the relevant sub-document. Do not add rules here; add them in the sub-docs.

## Mandatory skills

| Trigger condition | Skill to invoke |
|---|---|
| Any change under `src/` | `$code-change-verification` |
| New or changed public API / exported interface | `$api-compatibility-check` |
| Before opening a PR | `$pr-preflight` |
| Start of every task | `$recall` |
| End of every completed task | `$write-task-memory` |
| REJECT or CI failure received | `$reflect` |
| Architectural decision made | `$write-decision` |

Skill files live in `docs/agents/skills/` and `docs/brain/skills/`. Read the
relevant `.md` file and follow its checklist before proceeding.

## Sub-document index

| Topic | File |
|---|---|
| Environment setup & commands | `docs/agents/environment.md` |
| Architecture invariants & forbidden zones | `docs/agents/invariants.md` |
| Autonomy levels (L0-L3) | `docs/agents/autonomy-levels.md` |
| PR & commit conventions | `docs/agents/pr-guide.md` |
| Brain (memory, reflection, recall) | `docs/brain/README.md` |

## Global prohibitions (no exceptions)

- Do not modify `infra/` (if it exists)
- Do not modify `AGENTS.md`, `CLAUDE.md`, or any file under `docs/harness/`
- Do not open a PR without passing `$pr-preflight`
- Do not skip the mandatory skill for your trigger condition
