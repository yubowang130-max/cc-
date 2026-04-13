"""
Orchestrator - Claude Code monitor dispatching tasks to Codex via MCP.

Usage:
    python orchestrator.py

Set environment variables before running:
    ANTHROPIC_API_KEY   - your Anthropic key
    OPENAI_API_KEY      - your OpenAI key (for Codex)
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
# Entry point - replace with your first real task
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
