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
