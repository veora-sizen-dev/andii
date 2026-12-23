"""LangGraph: state checkpoint, interrupt, exact-action approval and resume.

This example's in-memory checkpointer demonstrates checkpoint/resume in one
process only. Replace it with a supported durable checkpointer for production.
The final node is a dry-run; no external side effect is performed.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import TypedDict

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from runtime.safety import authorize_tool  # noqa: E402


class WorkflowState(TypedDict, total=False):
    action_id: str
    summary: str
    approved: bool
    result: str


def build_graph(checkpointer):
    from langgraph.graph import END, START, StateGraph
    from langgraph.types import interrupt

    def approval_gate(state: WorkflowState) -> dict:
        decision = interrupt({"action_id": state["action_id"], "summary": state["summary"]})
        accepted = isinstance(decision, dict) and decision.get("approved_action_id") == state["action_id"]
        return {"approved": accepted}

    def protected_action(state: WorkflowState) -> dict:
        if not state.get("approved"):
            raise PermissionError("approval missing or did not bind to this action")
        authorize_tool(
            name="preview_release", allowlist={"preview_release"},
            action_id=state["action_id"], classification="sensitive",
            approved_action_id=state["action_id"],
        )
        # Demonstration only: no deployment or publishing is performed.
        return {"result": f"dry-run approved: {state['action_id']}"}

    graph = StateGraph(WorkflowState)
    graph.add_node("approval_gate", approval_gate)
    graph.add_node("protected_action", protected_action)
    graph.add_edge(START, "approval_gate")
    graph.add_conditional_edges("approval_gate", lambda state: "protected_action" if state.get("approved") else END)
    graph.add_edge("protected_action", END)
    return graph.compile(checkpointer=checkpointer)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--thread-id", default="demo-release-001")
    parser.add_argument("--action-id", default="release:demo-app:0.1.0")
    parser.add_argument("--summary", default="Publish a demo build; dry-run only")
    parser.add_argument("--approved-action-id", help="Human approval; must match --action-id exactly")
    parser.add_argument("--dry-run", action="store_true", help="check arguments without importing the optional SDK")
    args = parser.parse_args(argv)
    if args.dry_run:
        print(f"dry-run: graph will pause before {args.action_id!r}; no SDK/provider call or side effect")
        return 0
    try:
        from langgraph.checkpoint.memory import InMemorySaver
        from langgraph.types import Command
    except ImportError as exc:
        parser.error(f"install this adapter's optional dependency first: {exc}")
    config = {"configurable": {"thread_id": args.thread_id}, "recursion_limit": 12}
    app = build_graph(InMemorySaver())
    state = app.invoke({"action_id": args.action_id, "summary": args.summary}, config)
    if state.get("__interrupt__"):
        print(f"PAUSED at approval for exact action {args.action_id!r}: {args.summary}")
        if args.approved_action_id is None:
            print("No protected action ran. A durable service should save the checkpoint and resume it after authenticated human approval.")
            return 0
        state = app.invoke(Command(resume={"approved_action_id": args.approved_action_id}), config)
    if state.get("result"):
        print(state["result"])
    else:
        print("workflow stopped without executing the protected action")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
