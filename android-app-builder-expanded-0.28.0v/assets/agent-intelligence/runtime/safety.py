"""Small, provider-neutral safety primitives for optional server-side agent code.

These are local process guards, not a replacement for provider-side budgets,
service IAM, sandboxing, or durable audit storage.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


class BudgetExceeded(RuntimeError):
    """Raised before a model request would cross a configured limit."""


class ToolDenied(PermissionError):
    """Raised when a tool is not allowlisted or its approval is insufficient."""


@dataclass
class RunBudget:
    max_model_calls: int = 8
    max_input_tokens: int = 100_000
    max_output_tokens: int = 20_000
    max_cost_usd: Decimal = Decimal("1.00")
    model_calls: int = 0
    reserved_input_tokens: int = 0
    reserved_output_tokens: int = 0
    reserved_cost_usd: Decimal = field(default_factory=lambda: Decimal("0"))

    def __post_init__(self) -> None:
        self.max_cost_usd = Decimal(str(self.max_cost_usd))
        if min(self.max_model_calls, self.max_input_tokens, self.max_output_tokens) < 0 or self.max_cost_usd < 0:
            raise ValueError("budget limits must be non-negative")

    def reserve(self, *, input_tokens: int, output_tokens: int, estimated_cost_usd: str | Decimal) -> None:
        """Reserve a single model call before dispatch; negative estimates are invalid."""
        cost = Decimal(str(estimated_cost_usd))
        if min(input_tokens, output_tokens) < 0 or cost < 0:
            raise ValueError("usage estimates must be non-negative")
        if self.model_calls + 1 > self.max_model_calls:
            raise BudgetExceeded("model-call limit reached")
        if self.reserved_input_tokens + input_tokens > self.max_input_tokens:
            raise BudgetExceeded("input-token limit would be exceeded")
        if self.reserved_output_tokens + output_tokens > self.max_output_tokens:
            raise BudgetExceeded("output-token limit would be exceeded")
        if self.reserved_cost_usd + cost > self.max_cost_usd:
            raise BudgetExceeded("cost limit would be exceeded")
        self.model_calls += 1
        self.reserved_input_tokens += input_tokens
        self.reserved_output_tokens += output_tokens
        self.reserved_cost_usd += cost


def authorize_tool(
    *,
    name: str,
    allowlist: set[str],
    action_id: str,
    classification: str = "read_only",
    approved_action_id: str | None = None,
) -> None:
    """Require an allowlisted tool and exact-action approval for sensitive effects."""
    if name not in allowlist:
        raise ToolDenied(f"tool is not allowlisted: {name}")
    if classification not in {"read_only", "sensitive", "destructive"}:
        raise ValueError(f"unknown action classification: {classification}")
    if not action_id:
        raise ValueError("action_id is required")
    if classification in {"sensitive", "destructive"} and approved_action_id != action_id:
        raise ToolDenied(f"explicit approval required for exact action: {action_id}")
