"""Agno Team/Workflow: bounded delegation, a local tool and persisted SQLite run records."""
from __future__ import annotations

import argparse
import os
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="List three privacy checks for an Android document-search endpoint.")
    parser.add_argument("--db", type=Path, default=Path(".local/agno-workflow.db"), help="local demo DB; production should use shared managed storage")
    parser.add_argument("--dry-run", action="store_true", help="validate configuration without contacting a model")
    args = parser.parse_args()
    if args.dry_run:
        print("dry-run: bounded Agno Team/Workflow with SQLite persistence; no model call made")
        return 0
    if not os.getenv("OPENAI_API_KEY"):
        parser.error("set OPENAI_API_KEY in the backend secret manager")
    try:
        from agno.agent import Agent
        from agno.db.sqlite import SqliteDb
        from agno.models.openai import OpenAIChat
        from agno.team import Team, TeamMode
        from agno.tools import tool
        from agno.workflow import Workflow
    except ImportError as exc:
        parser.error(f"install agno[openai,sqlite]==3.3.1 in the selected server environment: {exc}")

    @tool(show_result=True, stop_after_tool_call=True)
    def android_policy_check() -> str:
        """Return a fixed local policy checklist; this demo has no external tool side effects."""
        return "Authorize each document before retrieval; filter by tenant in storage; keep provider keys server-side."

    model = OpenAIChat(id="gpt-4o-mini", max_tokens=400)
    reviewer = Agent(name="privacy-reviewer", model=model, role="Review privacy and tenant isolation.", tools=[android_policy_check], max_iterations=2)
    architect = Agent(name="api-architect", model=model, role="Review authenticated Android backend API design.", max_iterations=2)
    team = Team(name="android-backend-review", members=[reviewer, architect], mode=TeamMode.tasks,
                instructions="Delegate at most two bounded review tasks, then summarize. Do not deploy or modify systems.", max_iterations=2)
    args.db.parent.mkdir(parents=True, exist_ok=True)
    workflow = Workflow(name="bounded-android-review", db=SqliteDb(db_file=str(args.db)), steps=[team], store_events=True)
    try:
        result = workflow.run(input=args.task)
    except Exception as exc:
        print(f"workflow failed; no retry was attempted: {type(exc).__name__}: {exc}")
        return 2
    print(getattr(result, "content", result))
    print(f"workflow run persisted to {args.db}; use managed shared storage for multi-worker production")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
