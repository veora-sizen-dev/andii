"""LiteLLM Router demo with one fallback and a local pre-dispatch budget guard."""
from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from runtime.safety import BudgetExceeded, RunBudget  # noqa: E402


async def run(prompt: str, dry_run: bool) -> int:
    if dry_run:
        print("dry-run: one Router request, one fallback maximum, max_tokens=256; no provider call")
        return 0
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("ANTHROPIC_API_KEY"):
        print("set OPENAI_API_KEY and ANTHROPIC_API_KEY in the backend secret manager", file=sys.stderr)
        return 2
    try:
        from litellm import Router
    except ImportError as exc:
        print(f"install the selected optional dependency litellm==1.113.2: {exc}", file=sys.stderr)
        return 2
    budget = RunBudget(max_model_calls=2, max_input_tokens=4_000, max_output_tokens=512, max_cost_usd="0.02")
    # Reserve for both the primary and its one fallback before dispatch. This estimate is not a billing guarantee.
    try:
        estimated_input = min(len(prompt) // 3 + 1, 2_000)
        for _ in range(2):
            budget.reserve(input_tokens=estimated_input, output_tokens=256, estimated_cost_usd="0.01")
    except BudgetExceeded as exc:
        print(f"blocked before dispatch: {exc}", file=sys.stderr)
        return 2
    router = Router(
        model_list=[
            {"model_name": "primary", "litellm_params": {"model": "openai/gpt-4o-mini", "api_key": os.environ["OPENAI_API_KEY"], "timeout": 20}},
            {"model_name": "backup", "litellm_params": {"model": "anthropic/claude-3-5-haiku-latest", "api_key": os.environ["ANTHROPIC_API_KEY"], "timeout": 20}},
        ],
        fallbacks=[{"primary": ["backup"]}],
        num_retries=0,
    )
    try:
        result = await router.acompletion(model="primary", messages=[{"role": "user", "content": prompt}], max_tokens=256, timeout=20)
    except Exception as exc:
        print(f"primary/fallback request failed; no further retry: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(result.choices[0].message.content)
    print(f"usage: {result.usage}; local reservation: {budget.reserved_cost_usd} USD (estimate only)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", nargs="?", default="Give one privacy check for an Android API.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    return asyncio.run(run(args.prompt, args.dry_run))


if __name__ == "__main__":
    raise SystemExit(main())
