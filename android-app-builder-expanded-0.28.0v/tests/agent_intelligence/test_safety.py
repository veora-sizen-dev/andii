from __future__ import annotations

import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "assets/agent-intelligence/runtime"))
import safety  # noqa: E402


def test_budget_refuses_call_before_overrun():
    budget = safety.RunBudget(max_model_calls=1, max_cost_usd=Decimal("0.50"))
    budget.reserve(input_tokens=20, output_tokens=10, estimated_cost_usd="0.25")
    try:
        budget.reserve(input_tokens=1, output_tokens=1, estimated_cost_usd="0.01")
    except safety.BudgetExceeded:
        pass
    else:
        raise AssertionError("second call should be refused before dispatch")
    assert budget.model_calls == 1


def test_budget_rejects_negative_configuration_and_usage_estimates():
    try:
        safety.RunBudget(max_model_calls=-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative budget cap must be rejected")
    budget = safety.RunBudget()
    try:
        budget.reserve(input_tokens=-1, output_tokens=0, estimated_cost_usd="0")
    except ValueError:
        pass
    else:
        raise AssertionError("negative token estimates must be rejected")


def test_tool_authorization_requires_allowlist_and_exact_sensitive_approval():
    allowlist = {"lookup_ticket", "delete_account"}
    safety.authorize_tool(name="lookup_ticket", allowlist=allowlist, action_id="ticket:123")
    for kwargs in (
        dict(name="shell", allowlist=allowlist, action_id="shell:rm"),
        dict(name="delete_account", allowlist=allowlist, action_id="account:42", classification="destructive"),
        dict(name="delete_account", allowlist=allowlist, action_id="account:42", classification="destructive", approved_action_id="account:43"),
    ):
        try:
            safety.authorize_tool(**kwargs)
        except safety.ToolDenied:
            continue
        raise AssertionError(f"unsafe tool action was allowed: {kwargs}")
    safety.authorize_tool(name="delete_account", allowlist=allowlist, action_id="account:42", classification="destructive", approved_action_id="account:42")
