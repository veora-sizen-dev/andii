"""Langfuse Python SDK v5 span/generation trace with no model provider call."""
from __future__ import annotations

import argparse
import os
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    required = ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY", "LANGFUSE_BASE_URL")
    if args.dry_run:
        print("dry-run: a redacted span and generation would be sent; no network call")
        return 0
    if not all(os.getenv(name) for name in required):
        parser.error("configure Langfuse public/secret keys and base URL in backend secrets")
    try:
        from langfuse import get_client
    except ImportError as exc:
        parser.error(f"install the selected optional dependency langfuse==5.3.0: {exc}")
    client = get_client()
    try:
        with client.start_as_current_observation(as_type="span", name="android-request-diagnostics") as span:
            # Example payloads are synthetic; production traces must redact PII/secrets.
            result = {"status": "validated", "request_id": "demo-001"}
            span.update(input={"operation": "contract-validation"}, output=result)
            with client.start_as_current_observation(as_type="generation", name="policy-check") as generation:
                generation.update(model="rule-based-demo", input="synthetic request", output="allow", metadata={"provider_call": False})
        print("trace submitted; inspect configured Langfuse project")
    except Exception as exc:
        print(f"trace operation failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    finally:
        try:
            client.flush()
        except Exception as exc:
            print(f"warning: trace flush failed: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
