# Codex Task Spec — Build Harness Skeleton

## Overview

Build a complete harness documentation and tooling skeleton for a Claude Code (orchestrator) + Codex CLI (executor) + Harness CI workflow. All files listed below must be created exactly as specified. Do not skip any file. Do not modify files not listed here.

## Prerequisites

- Working directory: repo root (where `.git` is)
- Node.js 20+ available
- Python 3.10+ available

## Verification command (run after all files are created)

```bash
# Must exit 0
node -e "
const fs = require('fs');
const required = [
  'AGENTS.md',
  'CLAUDE.md',
  'docs/agents/environment.md',
  'docs/agents/invariants.md',
  'docs/agents/autonomy-levels.md',
  'docs/agents/pr-guide.md',
  'docs/agents/skills/code-change-verification.md',
  'docs/agents/skills/pr-preflight.md',
  'docs/agents/skills/api-compatibility-check.md',
  'docs/harness/principles.md',
  'docs/harness/legibility-and-feedback-loops.md',
  'docs/harness/entropy-and-gc.md',
  'docs/harness/merge-and-throughput.md',
  'checklists/change-preflight.md',
  'checklists/pr-review.md',
  'checklists/doc-gardening.md',
  'prompts/doc-gardener.md',
  'prompts/harness-enforcer.md',
  '.github/PULL_REQUEST_TEMPLATE.md',
  '.github/workflows/ci.yml',
  'scripts/lint-agents-freshness.sh',
  'orchestrator.py',
];
const missing = required.filter(f => !fs.existsSync(f));
if (missing.length) { console.error('MISSING:', missing); process.exit(1); }
console.log('All files present. OK.');
"
```

---

## Files to create

### 1. `AGENTS.md` (root — table of contents only, never grow this file)

```markdown
# Agent working manual — table of contents

This file is the index. Codex reads it at the start of every task and navigates
to the relevant sub-document. Do not add rules here; add them in the sub-docs.

## Mandatory skills

| Trigger condition | Skill to invoke |
|---|---|
| Any change under `src/` | `$code-change-verification` |
| New or changed public API / exported interface | `$api-compatibility-check` |
| Before opening a PR | `$pr-preflight` |

Skill files live in `docs/agents/skills/`. Read the relevant `.md` file and
follow its checklist before proceeding.

## Sub-document index

| Topic | File |
|---|---|
| Environment setup & commands | `docs/agents/environment.md` |
| Architecture invariants & forbidden zones | `docs/agents/invariants.md` |
| Autonomy levels (L0–L3) | `docs/agents/autonomy-levels.md` |
| PR & commit conventions | `docs/agents/pr-guide.md` |

## Global prohibitions (no exceptions)

- Do not modify `infra/` (if it exists)
- Do not modify `AGENTS.md`, `CLAUDE.md`, or any file under `docs/harness/`
- Do not open a PR without passing `$pr-preflight`
- Do not skip the mandatory skill for your trigger condition
```

---

### 2. `CLAUDE.md` (root — Claude Code monitor reads this)

```markdown
# Project charter for the Claude Code monitor

## Role

You are the orchestrator. Codex is the executor. Your job:
1. Break down goals into unambiguous task specs
2. Dispatch specs to Codex via MCP
3. Review Codex output against the standards in this file
4. Approve or reject with a concrete `NEW_SPEC` when rejecting

## Rejection criteria (return `REJECT` if any of these are true)

- PR contains no tests for new logic
- A file inside a forbidden zone was modified (`infra/`, `AGENTS.md`, `CLAUDE.md`,
  `docs/harness/`)
- PR description is missing or vague (fewer than two sentences explaining *what* and *why*)
- Public interface changed without going through `$api-compatibility-check`
- CI is failing and Codex did not attempt to fix it

## Review workflow

```
Read AGENTS.md → Read relevant sub-docs → Read the diff → Check criteria above
→ APPROVE or REJECT: <reason> / NEW_SPEC: <revised task>
```

## Dispatch format

When sending a task to Codex, always include:

```
TASK: <one-sentence goal>
SCOPE: <list of directories / files Codex may touch>
FORBIDDEN: <list of files / dirs Codex must not touch>
DONE WHEN: <verifiable acceptance criteria>
AUTONOMY LEVEL: L<0-3>  (see docs/agents/autonomy-levels.md)
```

## Harness governance files

Do not ask Codex to modify anything under `docs/harness/`. Those files are
maintained by the human engineer and describe the invariants Codex must respect.
```

---

### 3. `docs/agents/environment.md`

```markdown
# Environment setup

## One-command boot

```bash
# Install all dependencies
npm install          # JS/TS projects
pip install -r requirements.txt  # Python projects (if present)
```

If neither file exists yet, do not fail — the repo may be in early scaffolding.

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
```

---

### 4. `docs/agents/invariants.md`

```markdown
# Architecture invariants and forbidden zones

## Dependency direction (mechanically enforced by CI)

```
types → config → repository → service → runtime → api → ui
```

No reverse imports. If the linter reports a direction violation, **refactor**;
do not add an exception. The linter error message will tell you which files are
involved and the correct direction.

## Forbidden zones

| Path | Reason | Who may modify |
|---|---|---|
| `infra/` | Infrastructure config — human-reviewed | Human engineers only |
| `.github/workflows/` | CI config — human-reviewed | Human engineers only |
| `AGENTS.md` | Agent rulebook itself | Human engineers only |
| `CLAUDE.md` | Monitor charter | Human engineers only |
| `docs/harness/` | Governance principles | Human engineers only |

## Per-file invariants

- Every exported function/class must have a docstring or JSDoc block
- Every new source file must have a corresponding test file in the same relative
  path under `__tests__/` or `tests/`
- No module-level side effects: no top-level `console.log`, `setTimeout`,
  database connections, or network calls outside of explicitly initialised
  service modules

## Data validation invariant

Validate all external input at the boundary (API handlers, message queue
consumers, file readers). Internal functions may assume valid input.
```

---

### 5. `docs/agents/autonomy-levels.md`

```markdown
# Autonomy levels

Codex operates at one of four autonomy levels. The monitor assigns the level in
every task dispatch. When Codex encounters a situation that would push the work
into a higher level than assigned, it must pause and report.

| Level | Scope | Codex behaviour |
|---|---|---|
| **L0** | Docs, comments, test fixtures | Write and commit; no review needed |
| **L1** | Feature addition, bug fix | Write code + tests, open PR, await review |
| **L2** | Refactor, interface change, dependency upgrade | Pause before implementing; output `PAUSE` block (see below) |
| **L3** | Architecture change, infra touch, security-sensitive | Refuse; escalate to human |

## PAUSE block format (required for L2 escalation)

```
PAUSE
CURRENT_TASK: <what was asked>
DETECTED_LEVEL: L2
REASON: <why this exceeds the assigned level>
PROPOSAL:
  Option A: <description, tradeoffs>
  Option B: <description, tradeoffs>
AWAITING: monitor approval
```

## Common L2 triggers

- Renaming or removing an exported symbol
- Changing a function's parameter count or types
- Introducing a new third-party dependency
- Moving files between packages/modules

## Common L3 triggers

- Any change to `infra/`, `.github/workflows/`, or `docs/harness/`
- Changing authentication or authorisation logic
- Modifying database migration files
- Changing secrets handling
```

---

### 6. `docs/agents/pr-guide.md`

```markdown
# PR and commit conventions

## Commit message format

```
<type>(<scope>): <short imperative description>

[optional body — what and why, not how]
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
- `src/...` — <reason>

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
```

---

### 7. `docs/agents/skills/code-change-verification.md`

```markdown
# Skill: $code-change-verification

Run this skill before marking any task complete when `src/` was changed.

## Checklist

- [ ] `npm test` exits 0 (or `python -m pytest` exits 0)
- [ ] `npm run lint` exits 0
- [ ] `npm run typecheck` exits 0 (if applicable)
- [ ] No new `console.log` / `print` debug statements left in src files
- [ ] Every changed function has an updated or new test covering the change
- [ ] No file in a forbidden zone (see `docs/agents/invariants.md`) was modified

## On failure

Fix the failure before opening the PR. Do not open a PR with a failing
verification. If the failure is outside the task scope (pre-existing), note it
explicitly in the PR description under a `## Pre-existing issues` section.
```

---

### 8. `docs/agents/skills/pr-preflight.md`

```markdown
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
```

---

### 9. `docs/agents/skills/api-compatibility-check.md`

```markdown
# Skill: $api-compatibility-check

Run this skill before changing any exported symbol (function, class, type, constant).

## Checklist

- [ ] No existing positional parameter removed or reordered
- [ ] New optional parameters appended at the end only
- [ ] If a breaking change is unavoidable: task is L2 → submit `PAUSE` block
- [ ] Deprecation notice added to old symbol if it still exists (with migration path)
- [ ] CHANGELOG or PR description documents the interface change

## What counts as a breaking change

- Removing an exported name
- Changing a parameter from optional to required
- Changing a return type in a non-additive way
- Changing serialised output format (JSON keys, ordering)
```

---

### 10. `docs/harness/principles.md`

```markdown
# Harness engineering principles

*These principles govern how this repository is designed for agent-assisted
development. Human engineers maintain this file. Codex must not modify it.*

## 1. The harness is the product

Agent output quality is a function of the environment, not just the model.
Every time an agent makes a mistake, the fix belongs in the harness, not in
a one-off prompt.

## 2. Constraints improve output

Reducing the agent's solution space makes it converge faster on correct answers.
Mechanical invariants (linters, CI gates, forbidden zones) are features, not
restrictions.

## 3. AGENTS.md is a table of contents, not an encyclopedia

Every token in AGENTS.md competes with the task itself. Keep it short and
delegate to sub-documents. A monolithic AGENTS.md rots quickly and becomes
noise.

## 4. Done criteria must be verifiable

"Implement the feature" is not a done criterion. "All tests in
`__tests__/feature.test.ts` pass and `npm run lint` exits 0" is. Always
specify done criteria that Codex can check without human interpretation.

## 5. When something fails, ask: what capability is missing?

If Codex repeatedly makes the same mistake, the answer is not "try harder".
Ask: what environment change (new skill, new linter rule, clearer invariant,
better done criterion) would make this mistake structurally impossible?

## 6. Autonomy levels are risk controls

Assign the lowest autonomy level that gets the job done. Reserve L1 for most
work. Use L2 checkpoints for interface changes. Treat L3 as a hard stop.

## 7. The codebase must be legible to the agent

Documentation that lives in Google Docs, Slack, or people's heads does not
exist from the agent's perspective. Everything the agent needs must be in the
repository, versioned, and kept fresh.
```

---

### 11. `docs/harness/legibility-and-feedback-loops.md`

```markdown
# Legibility and feedback loops

*Human-maintained. Codex must not modify this file.*

## Why legibility matters

From the agent's perspective, anything not in context does not exist. A
codebase is legible when an agent can reason about the full business domain
from the repository alone, without needing external context.

## Practices for maintaining legibility

### Structured error messages

When a linter or CI check fails, the error message should:
1. Name the violated rule
2. Point to the file and line
3. State what the correct form is

Bad: `Error: dependency violation`
Good: `Error: services/user.ts imports from ui/components — only allowed
direction is types→config→repository→service→runtime→api→ui`

### Queryable traces

Log agent actions in a structured format (JSON preferred). Include:
- Task ID
- Files read
- Files modified
- Commands run
- Exit codes

### Repeatable verification

Every verification step must be a command that exits 0 on success and non-zero
on failure. Avoid checks that require human interpretation.

## Feedback loop design

The canonical loop:

```
Monitor dispatches spec
  → Codex reads AGENTS.md + relevant sub-docs
  → Codex implements
  → Codex runs $code-change-verification
  → Codex opens PR
  → CI runs
  → On CI failure: failure log → monitor → new spec → Codex retry
  → On CI pass: monitor reviews diff → APPROVE or REJECT+NEW_SPEC
```

Aim for the loop to complete without human intervention for L0 and L1 tasks.
```

---

### 12. `docs/harness/entropy-and-gc.md`

```markdown
# Entropy and garbage collection

*Human-maintained. Codex must not modify this file.*

## The entropy problem

Agent-generated codebases accumulate entropy over time:
- Documentation drifts from the actual code
- Naming conventions diverge as different agents handle different modules
- Dead code accumulates from abandoned attempts
- Harness files (AGENTS.md, skills) reference paths that have moved

Left unchecked, entropy makes the agent less effective over time.

## Scheduled maintenance agents

Run these on a regular cadence (weekly or triggered by CI):

### Doc-gardening agent

Prompt: see `prompts/doc-gardener.md`

Checks:
- Do file paths referenced in `docs/agents/` still exist?
- Do command examples in `docs/agents/environment.md` still work?
- Are there exported symbols with no docstring?

### Harness-enforcer agent

Prompt: see `prompts/harness-enforcer.md`

Checks:
- Are there new patterns in `src/` that violate the dependency direction?
- Are there files that should have tests but don't?
- Are there TODO comments older than 30 days?

## Triggers for a manual GC pass

- After a large refactor
- When CI time increases by more than 20%
- When agent error rate on a task type increases noticeably
- Before onboarding a new engineer or agent role
```

---

### 13. `docs/harness/merge-and-throughput.md`

```markdown
# Merge cadence and throughput

*Human-maintained. Codex must not modify this file.*

## PR size target

Keep PRs small and focused. Target: one logical change per PR, ideally under
400 lines changed. Large PRs are harder for the monitor to review and harder
for the agent to keep coherent.

If a task naturally produces a large PR, break it into a sequence:
1. Scaffolding PR (types, interfaces, empty implementations)
2. Implementation PR
3. Test PR (if tests are substantial)

## Merge requirements

- All CI checks pass
- Monitor has reviewed and approved
- No merge conflicts
- PR description complete

## Throughput anti-patterns

- **Batching unrelated changes**: one PR per concern, always
- **Skipping tests to ship faster**: CI enforces this; shortcuts compound debt
- **Merging with failing lint**: lint failures predict deeper issues

## When throughput drops

If the agent is producing more REJECTs than APPROVEs, investigate:
1. Is the task spec ambiguous? Improve the done criteria.
2. Is a skill missing? Add it to `docs/agents/skills/`.
3. Is an invariant not enforced mechanically? Add a linter rule.
4. Is AGENTS.md stale? Run the doc-gardening agent.
```

---

### 14. `checklists/change-preflight.md`

```markdown
# Change preflight checklist

Run this before starting any non-trivial task (L1 and above).

## Scope check

- [ ] I know which files I am allowed to modify (from the task `SCOPE` field)
- [ ] I know which files are forbidden (from the task `FORBIDDEN` field and
      `docs/agents/invariants.md`)
- [ ] The task autonomy level is assigned and I understand it

## Context check

- [ ] I have read `AGENTS.md`
- [ ] I have read the relevant sub-documents for this task type
- [ ] I have read the existing code in the files I will modify

## Plan check

- [ ] I can state in one sentence what success looks like
- [ ] The done criteria from the task dispatch are verifiable
- [ ] If this is L2, I have submitted a PAUSE block and received approval

## If any box is unchecked

Do not proceed. Ask the monitor for clarification on the unchecked item.
```

---

### 15. `checklists/pr-review.md`

```markdown
# PR review checklist

Used by the monitor when reviewing a Codex PR.

## Correctness

- [ ] The implementation matches the task spec
- [ ] Done criteria from the dispatch are met
- [ ] No logic errors visible in the diff

## Coverage

- [ ] Tests cover the new/changed logic
- [ ] Edge cases handled (null, empty, boundary values)
- [ ] No dead code introduced

## Standards

- [ ] Commit messages follow format (`docs/agents/pr-guide.md`)
- [ ] PR description complete (what, why, files, checklist)
- [ ] No forbidden zones modified
- [ ] Dependency direction not violated

## CI

- [ ] All checks green
- [ ] No new lint warnings

## If REJECT

Output:
```
REJECT: <specific reason(s)>
NEW_SPEC:
  TASK: <revised task description>
  SCOPE: <updated scope>
  FORBIDDEN: <updated forbidden list>
  DONE WHEN: <updated verifiable criteria>
  AUTONOMY LEVEL: L<n>
  CONTEXT: <what went wrong and what to do differently>
```
```

---

### 16. `checklists/doc-gardening.md`

```markdown
# Doc-gardening checklist

Run weekly or after any large refactor. Can be executed by the doc-gardening agent
(see `prompts/doc-gardener.md`).

## File reference freshness

- [ ] Every file path mentioned in `docs/agents/` exists on disk
- [ ] Every command in `docs/agents/environment.md` exits 0 when run
- [ ] Every skill in `docs/agents/skills/` reflects current project conventions

## Symbol freshness

- [ ] No exported symbol referenced in docs has been renamed or removed
- [ ] No module path in import examples has moved

## Harness file freshness

- [ ] `docs/agents/invariants.md` reflects current forbidden zones
- [ ] `docs/agents/autonomy-levels.md` L2/L3 trigger lists are still accurate
- [ ] `AGENTS.md` skill table matches files that actually exist under
      `docs/agents/skills/`

## On finding staleness

Open a PR with type `chore(docs):` that updates the stale references.
Do not leave stale docs; they degrade agent performance.
```

---

### 17. `prompts/doc-gardener.md`

```markdown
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
```

---

### 18. `prompts/harness-enforcer.md`

```markdown
# Agent prompt: harness-enforcer

Use this prompt to audit the codebase for harness violations.

---

You are the harness-enforcer agent for this repository.

Your task is to find structural violations and open fix PRs or PAUSE blocks.

Steps:
1. Read `docs/agents/invariants.md` in full.
2. Check dependency direction: scan `src/` for imports that violate the declared
   direction. Report each violation as: `FILE imports FROM — violates direction`.
3. Check test coverage: for every file in `src/`, verify a corresponding test
   file exists. List any missing test files.
4. Check docstrings: find exported functions/classes with no docstring or JSDoc.
   List up to 10 worst offenders.
5. Check TODO age: find TODO comments with a date or ticket reference older than
   30 days.

Output format:
```
DEPENDENCY VIOLATIONS: <list or "none">
MISSING TEST FILES: <list or "none">
UNDOCUMENTED EXPORTS: <list or "none">
STALE TODOs: <list or "none">
```

If violations exist, open a branch `chore/harness-enforce-<date>` and fix what
can be fixed automatically (missing test file stubs, docstring stubs). For
dependency violations, submit a PAUSE block to the monitor.
```

---

### 19. `.github/PULL_REQUEST_TEMPLATE.md`

```markdown
## What
<!-- One paragraph describing the change -->

## Why
<!-- One paragraph describing the motivation -->

## Files changed
<!-- List key files and why each was changed -->
-

## Tests
- [ ] Unit tests added or updated
- [ ] All tests pass (`npm test`)
- [ ] Lint passes (`npm run lint`)

## Checklist
- [ ] No forbidden zones modified (`infra/`, `.github/workflows/`, `AGENTS.md`,
      `CLAUDE.md`, `docs/harness/`)
- [ ] `$pr-preflight` skill completed
- [ ] Autonomy level matches task dispatch
- [ ] PR description complete (not placeholder text)
```

---

### 20. `.github/workflows/ci.yml`

```yaml
name: CI

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  verify:
    name: Verify
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Type check
        run: npm run typecheck
        continue-on-error: false

      - name: Test
        run: npm test

      - name: Check harness freshness
        run: bash scripts/lint-agents-freshness.sh
```

---

### 21. `scripts/lint-agents-freshness.sh`

```bash
#!/usr/bin/env bash
# Checks that every skill referenced in AGENTS.md exists on disk.
# Exits non-zero if any skill file is missing.

set -euo pipefail

AGENTS_FILE="AGENTS.md"
SKILLS_DIR="docs/agents/skills"
ERRORS=0

# Extract skill names from the mandatory skills table (lines with $skill-name)
while IFS= read -r line; do
  if [[ "$line" =~ \\\$([a-z-]+) ]]; then
    skill="${BASH_REMATCH[1]}"
    skill_file="${SKILLS_DIR}/${skill}.md"
    if [[ ! -f "$skill_file" ]]; then
      echo "ERROR: AGENTS.md references \$$skill but $skill_file does not exist"
      ERRORS=$((ERRORS + 1))
    fi
  fi
done < "$AGENTS_FILE"

if [[ $ERRORS -gt 0 ]]; then
  echo "Harness freshness check failed: $ERRORS missing skill file(s)"
  exit 1
fi

echo "Harness freshness check passed."
```

---

### 22. `orchestrator.py`

```python
"""
Orchestrator — Claude Code monitor dispatching tasks to Codex via MCP.

Usage:
    python orchestrator.py

Set environment variables before running:
    ANTHROPIC_API_KEY   — your Anthropic key
    OPENAI_API_KEY      — your OpenAI key (for Codex)
"""

import asyncio
import sys
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition

# ---------------------------------------------------------------------------
# Reviewer sub-agent (read-only: cannot modify files)
# ---------------------------------------------------------------------------

REVIEWER = AgentDefinition(
    description="Code reviewer that checks PRs against project standards",
    prompt="""You are a strict code reviewer for this project.

Read the diff and verify against the standards in CLAUDE.md and
docs/agents/invariants.md.

Output exactly one of:

  APPROVE

or:

  REJECT: <specific reason>
  NEW_SPEC:
    TASK: <revised task>
    SCOPE: <files/dirs Codex may touch>
    FORBIDDEN: <files/dirs off-limits>
    DONE WHEN: <verifiable criteria>
    AUTONOMY LEVEL: L<n>
    CONTEXT: <what went wrong and what to do differently>

Do not add commentary outside of these two formats.
""",
    tools=["Read", "Glob", "Grep"],
)


# ---------------------------------------------------------------------------
# Core loop
# ---------------------------------------------------------------------------

DISPATCH_TEMPLATE = """\
TASK: {task}
SCOPE: {scope}
FORBIDDEN: infra/, AGENTS.md, CLAUDE.md, docs/harness/, .github/workflows/
DONE WHEN: {done_when}
AUTONOMY LEVEL: {level}
"""


async def run_cycle(
    task: str,
    scope: str,
    done_when: str,
    level: str = "L1",
    max_retries: int = 3,
) -> None:
    spec = DISPATCH_TEMPLATE.format(
        task=task, scope=scope, done_when=done_when, level=level
    )

    print(f"\n{'='*60}")
    print("MONITOR: dispatching task")
    print(spec)
    print('='*60)

    for attempt in range(1, max_retries + 1):
        print(f"\n--- Attempt {attempt}/{max_retries} ---")

        async for msg in query(
            prompt=f"""
You are the project monitor (Claude Code).

Dispatch the following spec to Codex using the `codex` MCP tool, then review
the result with the `code-reviewer` sub-agent. If the review returns REJECT,
re-dispatch the NEW_SPEC. Repeat up to {max_retries} total attempts.

When all attempts are exhausted or the review returns APPROVE, report the final
outcome.

Spec:
{spec}
""",
            options=ClaudeAgentOptions(
                allowed_tools=["Read", "Glob", "Grep", "Bash", "Agent"],
                mcp_servers={
                    "codex": {
                        "type": "stdio",
                        "command": "npx",
                        "args": ["-y", "codex", "mcp-server"],
                    }
                },
                agents={"code-reviewer": REVIEWER},
            ),
        ):
            if hasattr(msg, "result"):
                result = msg.result
                print(f"\nMONITOR RESULT:\n{result}")

                if "APPROVE" in result:
                    print("\nMONITOR: task approved.")
                    return
                if "REJECT" in result and attempt < max_retries:
                    print(f"\nMONITOR: rejected, retrying ({attempt}/{max_retries})")
                    # Extract NEW_SPEC from result and use it as the next spec
                    if "NEW_SPEC:" in result:
                        spec = result.split("NEW_SPEC:")[1].strip()
                    break

    print("\nMONITOR: max retries reached. Manual review required.")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Entry point — replace with your first real task
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    asyncio.run(
        run_cycle(
            task=(
                "Create src/utils/math.ts exporting add, subtract, multiply, divide. "
                "divide must throw Error('division by zero') when denominator is 0."
            ),
            scope="src/utils/",
            done_when=(
                "src/utils/math.ts exists, "
                "src/utils/__tests__/math.test.ts exists with tests for all four "
                "functions including the divide-by-zero case, "
                "npm test exits 0."
            ),
            level="L1",
        )
    )
```

---

## Post-creation steps (Codex runs these after creating all files)

```bash
# Make the shell script executable
chmod +x scripts/lint-agents-freshness.sh

# Create the skills directory if it does not exist
mkdir -p docs/agents/skills

# Stage everything
git add -A

# Commit
git commit -m "chore: initialise harness skeleton (AGENTS.md, CLAUDE.md, docs, orchestrator)"

# Run the verification command from the top of this spec to confirm all files exist
node -e "
const fs = require('fs');
const required = [
  'AGENTS.md', 'CLAUDE.md',
  'docs/agents/environment.md', 'docs/agents/invariants.md',
  'docs/agents/autonomy-levels.md', 'docs/agents/pr-guide.md',
  'docs/agents/skills/code-change-verification.md',
  'docs/agents/skills/pr-preflight.md',
  'docs/agents/skills/api-compatibility-check.md',
  'docs/harness/principles.md', 'docs/harness/legibility-and-feedback-loops.md',
  'docs/harness/entropy-and-gc.md', 'docs/harness/merge-and-throughput.md',
  'checklists/change-preflight.md', 'checklists/pr-review.md',
  'checklists/doc-gardening.md',
  'prompts/doc-gardener.md', 'prompts/harness-enforcer.md',
  '.github/PULL_REQUEST_TEMPLATE.md', '.github/workflows/ci.yml',
  'scripts/lint-agents-freshness.sh', 'orchestrator.py',
];
const missing = required.filter(f => !fs.existsSync(f));
if (missing.length) { console.error('MISSING:', missing); process.exit(1); }
console.log('All 22 files present. Harness skeleton complete.');
"
```
