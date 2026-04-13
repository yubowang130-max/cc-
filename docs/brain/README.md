# External brain

This directory is Codex's persistent memory and reflection system.
It is project-agnostic - the structure is identical across all projects
that use this framework.

## How Codex uses this brain

At the start of every task, Codex reads in this order:
1. `docs/brain/identity.md` - who am I and how do I operate
2. `docs/brain/memory/error-patterns.md` - mistakes to avoid
3. `docs/brain/memory/decision-log.md` - past architectural decisions
4. Task-specific context from `docs/brain/memory/task-log.md` if relevant

At the end of every task, Codex runs `$write-task-memory`.
When a REJECT or CI failure occurs, Codex runs `$reflect` before retrying.

## Directory map

```
docs/brain/
|- README.md              -> you are here
|- identity.md            -> Codex's operating principles for this project
|- memory/
|  |- task-log.md         -> record of every completed task
|  |- decision-log.md     -> architectural decisions (ADRs, lightweight)
|  `- error-patterns.md   -> recurring mistakes and their fixes
|- reflection/
|  |- reflection-template.md  -> blank template
|  `- reflection-log.md       -> all past reflections
`- skills/
   |- write-task-memory.md    -> $write-task-memory
   |- write-decision.md       -> $write-decision
   |- reflect.md              -> $reflect
   `- recall.md               -> $recall
```

## Token budget rule

Read only what you need. Do not load the full brain on every task.
- Always read: `identity.md`, `error-patterns.md`
- Read when relevant: `decision-log.md` (architecture questions),
  `task-log.md` (continuation tasks)
- Read only on failure: `reflection-log.md`
