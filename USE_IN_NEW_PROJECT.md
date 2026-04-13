# How to use this framework in a new project

This repository is a reusable agent harness template. Follow these steps to
apply it to any new project.

## Step 1 - Copy the brain and harness into your new repo

```powershell
# In your new project directory
git clone https://github.com/YOUR_USERNAME/YOUR_FRAMEWORK_REPO.git _harness_tmp

# Copy the framework files
Copy-Item _harness_tmp\docs -Destination . -Recurse -Force
Copy-Item _harness_tmp\checklists -Destination . -Recurse -Force
Copy-Item _harness_tmp\prompts -Destination . -Recurse -Force
Copy-Item _harness_tmp\AGENTS.md -Destination . -Force
Copy-Item _harness_tmp\CLAUDE.md -Destination . -Force
Copy-Item _harness_tmp\orchestrator.py -Destination . -Force
Copy-Item _harness_tmp\.github -Destination . -Recurse -Force
Copy-Item _harness_tmp\scripts -Destination . -Recurse -Force

# Clean up
Remove-Item _harness_tmp -Recurse -Force
```

## Step 2 - Customise for the new project

Edit these four files only. Everything else stays as-is.

| File | What to change |
|---|---|
| `CLAUDE.md` | Update project description in the Role section |
| `docs/agents/environment.md` | Update commands for this project's stack |
| `docs/agents/invariants.md` | Update dependency direction and forbidden zones |
| `docs/brain/identity.md` | Update project-specific context in "Who I am" |

## Step 3 - Reset the memory (clean slate for the new project)

```powershell
# Clear task log entries (keep the header and format comment)
$header = Get-Content docs\brain\memory\task-log.md | Select-Object -First 20
$header | Set-Content docs\brain\memory\task-log.md

# Clear decision log entries
$header = Get-Content docs\brain\memory\decision-log.md | Select-Object -First 20
$header | Set-Content docs\brain\memory\decision-log.md

# Clear error patterns
$header = Get-Content docs\brain\memory\error-patterns.md | Select-Object -First 10
$header | Set-Content docs\brain\memory\error-patterns.md

# Clear reflection log
$header = Get-Content docs\brain\reflection\reflection-log.md | Select-Object -First 5
$header | Set-Content docs\brain\reflection\reflection-log.md
```

## Step 4 - Update AGENTS.md skill table

Add these brain skills to the mandatory skills table in `AGENTS.md`:

| Trigger condition | Skill to invoke |
|---|---|
| Start of every task | `$recall` |
| End of every completed task | `$write-task-memory` |
| REJECT or CI failure received | `$reflect` (before retrying) |
| Architectural decision made | `$write-decision` |

## Step 5 - First task

Send Codex this exact prompt to verify the brain is wired up:

```
Read docs/brain/identity.md, then docs/brain/memory/error-patterns.md,
then run $recall for the task "verify brain setup".
Output your RECALL SUMMARY, then output: BRAIN ONLINE.
```

Expected output ends with `BRAIN ONLINE.`

## What stays the same across all projects

- All files under `docs/brain/` (structure and skills)
- All files under `docs/harness/` (principles)
- All files under `checklists/` and `prompts/`
- `AGENTS.md` structure (only the skill table rows change)
- `orchestrator.py` (only the example task at the bottom changes)

## What changes per project

- `docs/agents/environment.md` - stack-specific commands
- `docs/agents/invariants.md` - project-specific forbidden zones
- `docs/brain/identity.md` - project context paragraph
- `CLAUDE.md` - Role section description
- Memory files - always start empty in a new project
