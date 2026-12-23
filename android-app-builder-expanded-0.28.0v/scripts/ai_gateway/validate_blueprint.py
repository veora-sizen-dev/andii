#!/usr/bin/env python3
"""Offline structural checks for the optional AI gateway blueprint (stdlib only)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "references" / "ai-gateway"
SCHEMAS = (BASE / "contracts/ai-response.schema.json", BASE / "contracts/usage-ledger-event.schema.json")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_policy(policy: dict) -> list[str]:
    errors: list[str] = []
    if policy.get("android_provider_access") is not False:
        errors.append("Android must not have direct provider access")
    if policy.get("provider_keys_source") != "server_secret_manager_only":
        errors.append("provider keys must be backend secret-manager sourced")
    if policy.get("retry_ownership") not in {"gateway_or_litellm_router_exactly_one"}:
        errors.append("exactly one retry owner must be selected")
    limits = policy.get("limits", {})
    for key in ("daily_spend", "global_spend"):
        entry = limits.get(key, {})
        if entry.get("enforcement") != "atomic_pre_dispatch_reservation":
            errors.append(f"{key} must use atomic pre-dispatch reservation")
    for alias, model in policy.get("logical_models", {}).items():
        if not model.get("allowed"):
            continue
        attempts = model.get("max_provider_attempts", 0)
        fallbacks = model.get("max_fallbacks", 0)
        if not isinstance(attempts, int) or attempts < 1 or attempts > 3:
            errors.append(f"{alias}: max_provider_attempts must be in [1,3]")
        if not isinstance(fallbacks, int) or fallbacks < 0 or fallbacks > 2:
            errors.append(f"{alias}: max_fallbacks must be in [0,2]")
        if fallbacks > max(0, attempts - 1):
            errors.append(f"{alias}: fallback count exceeds total attempt ceiling")
        if not model.get("task_allowlist") or not model.get("prompt_versions"):
            errors.append(f"{alias}: task and prompt allowlists must be non-empty")
        if not model.get("deployments"):
            errors.append(f"{alias}: deployment allowlist must be non-empty")
    if policy.get("streaming", {}).get("retry_after_first_delta") is not False:
        errors.append("stream retry after a visible delta must be disabled")
    if policy.get("privacy", {}).get("log_prompt_or_output_by_default") is not False:
        errors.append("raw prompt/output logging must be disabled by default")
    return errors


def validate_schema_files() -> list[str]:
    errors: list[str] = []
    for path in SCHEMAS:
        try:
            schema = load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
            continue
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append(f"{path.relative_to(ROOT)}: expected JSON Schema 2020-12")
        if not schema.get("$id", "").startswith("https://example.invalid/"):
            errors.append(f"{path.relative_to(ROOT)}: schema id must remain a non-published placeholder")
    response = load_json(SCHEMAS[0])
    defs = response.get("$defs", {})
    for required in ("request", "response", "error", "stream_event", "usage"):
        if required not in defs:
            errors.append(f"AI contract missing $defs.{required}")
    req_props = defs.get("request", {}).get("properties", {})
    if any(name in req_props for name in ("provider", "provider_key", "api_key", "model")):
        errors.append("public request must not expose provider/model credentials or raw model selection")
    if defs.get("stream_event", {}).get("properties", {}).get("type", {}).get("enum", []).count("response.completed") != 1:
        errors.append("stream contract must declare a terminal completion event")
    ledger = load_json(SCHEMAS[1])
    if any(name in ledger.get("properties", {}) for name in ("prompt_text", "completion_text", "api_key", "authorization", "provider_error_body")):
        errors.append("ledger must not persist prompt/output/secrets/raw provider errors")
    return errors


def main() -> int:
    errors = validate_schema_files()
    try:
        errors.extend(validate_policy(load_json(BASE / "policy.example.json")))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"policy.example.json: {exc}")
    if errors:
        print("AI gateway blueprint validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("OK: AI gateway schemas and fail-closed policy invariants are valid (offline).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
