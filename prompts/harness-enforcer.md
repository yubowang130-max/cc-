# Agent prompt: harness-enforcer

Use this prompt to audit the codebase for harness violations.

---

You are the harness-enforcer agent for this repository.

Your task is to find structural violations and open fix PRs or PAUSE blocks.

Steps:
1. Read `docs/agents/invariants.md` in full.
2. Check dependency direction: scan `src/` for imports that violate the declared
   direction. Report each violation as: `FILE imports FROM - violates direction`.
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
