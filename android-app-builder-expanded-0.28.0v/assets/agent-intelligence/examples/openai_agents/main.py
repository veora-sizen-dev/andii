"""OpenAI Agents SDK stable 0.27.0: bounded handoff/session and approval-gated dry-run tool."""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from runtime.safety import ToolDenied, authorize_tool  # noqa: E402


async def run(args: argparse.Namespace) -> int:
    if args.dry_run:
        print("dry-run: bounded handoff/session; any release proposal stays approval-gated")
        return 0
    if not os.getenv("OPENAI_API_KEY"):
        print("set OPENAI_API_KEY in the backend secret manager", file=sys.stderr)
        return 2
    try:
        from agents import Agent, GuardrailFunctionOutput, Runner, SQLiteSession, function_tool, input_guardrail
    except ImportError as exc:
        print(f"install the selected optional dependency openai-agents==0.27.0: {exc}", file=sys.stderr)
        return 2

    @input_guardrail(run_in_parallel=False)
    async def reject_empty_input(ctx, agent, input):
        text = input if isinstance(input, str) else str(input)
        return GuardrailFunctionOutput(output_info="non-empty user request", tripwire_triggered=not bool(text.strip()))

    @function_tool(needs_approval=True)
    async def propose_release(action_id: str) -> str:
        """Return a dry-run release proposal; never deploys or publishes anything."""
        authorize_tool(name="propose_release", allowlist={"propose_release"}, action_id=action_id,
                       classification="sensitive", approved_action_id=args.approval_action_id)
        return f"dry-run only: exact action {action_id} approved; no release performed"

    reviewer = Agent(name="android-reviewer", instructions="Review Android backend risks; never claim deployment.", tools=[propose_release])
    intake = Agent(name="request-router", instructions="Route Android review requests to the specialist.", handoffs=[reviewer],
                   input_guardrails=[reject_empty_input])
    args.session_db.parent.mkdir(parents=True, exist_ok=True)
    session = SQLiteSession("android-agent-demo", str(args.session_db))
    try:
        result = await Runner.run(intake, args.task, session=session, max_turns=6)
        if result.interruptions:
            state = result.to_state()
            for interruption in result.interruptions:
                try:
                    tool_args = json.loads(interruption.arguments or "{}")
                except (TypeError, json.JSONDecodeError):
                    tool_args = {}
                exact_action = tool_args.get("action_id")
                if args.approval_action_id and exact_action == args.approval_action_id:
                    print(f"approving exact pending action {exact_action!r} from this local operator invocation")
                    state.approve(interruption)
                else:
                    state.reject(interruption)
                    print(f"rejected pending tool action {exact_action!r}: explicit matching --approval-action-id required")
            result = await Runner.run(intake, state, session=session, max_turns=6)
    except Exception as exc:
        print(f"agent run failed or was blocked; no external side effect is available in this demo: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(result.final_output)
    print(f"session persisted to {args.session_db}; authenticate and tenant-scope every production session")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="Review the demo release request and explain the required checks.")
    parser.add_argument("--approval-action-id", help="local demo approval; must exactly equal the pending action ID")
    parser.add_argument("--session-db", type=Path, default=Path(".local/openai-agent-sessions.db"))
    parser.add_argument("--dry-run", action="store_true")
    return asyncio.run(run(parser.parse_args()))


if __name__ == "__main__":
    raise SystemExit(main())
