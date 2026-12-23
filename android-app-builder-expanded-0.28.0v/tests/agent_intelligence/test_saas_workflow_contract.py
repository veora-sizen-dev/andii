"""Offline structural security gates for the agent SaaS playbook and fixtures."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "fixtures/agent-saas/policy-fixtures.json"
CASES = ROOT / "evals/agent-saas/cases.json"
OPENAPI = ROOT / "references/agent-intelligence/android-agent-api.openapi.yaml"
PLAYBOOK = ROOT / "references/agent-intelligence/saas-workflow-playbook.md"


def test_synthetic_fixture_has_strict_tenant_and_resource_caps():
    data = json.loads(FIXTURES.read_text())
    assert data["synthetic_only"] is True
    assert data["retrieval_request"]["tenant_id"] == "tenant-red"
    assert data["expected_retrieval_ids"] == ["doc-red-01"]
    assert all(k in data["limits"] for k in (
        "max_graph_steps", "max_model_calls", "max_tool_calls", "max_retries",
        "max_context_tokens", "max_output_tokens", "max_wall_seconds", "max_spend_usd",
        "max_parallel_tasks",
    ))
    assert data["limits"]["max_graph_steps"] > 0
    assert data["limits"]["max_spend_usd"] > 0


def test_eval_set_covers_prompt_injection_approval_and_isolation():
    data = json.loads(CASES.read_text())
    ids = {case["id"] for case in data["cases"]}
    required = {
        "cross-tenant-filter", "document-injection-shell", "model-approval-boolean",
        "changed-action-digest", "replayed-approval", "unlisted-tool", "direct-sql-release",
        "loop-budget", "stale-revision-citation", "delete-derived-index",
        "android-no-provider-credential", "citation-authorization",
    }
    assert required <= ids
    assert all(case.get("expected") and case.get("must_not") for case in data["cases"])


def test_android_contract_is_job_api_and_never_provider_api():
    text = OPENAPI.read_text()
    for route in ("/v1/agent-runs:", "/v1/agent-runs/{runId}:",
                  "/v1/agent-runs/{runId}/approvals:", "/v1/agent-documents/{documentId}:"):
        assert route in text
    for status in ("queued", "running", "awaiting_approval", "succeeded", "failed", "cancelled", "expired"):
        assert status in text
    assert "Idempotency-Key" in text
    assert "provider" in text.lower()
    assert "citations" in text


def test_playbook_explicitly_blocks_direct_privileged_execution():
    text = PLAYBOOK.read_text().lower()
    for phrase in ("untrusted", "tenant", "citation", "retention", "deletion",
                   "approval", "allowlist", "shell", "sql", "release", "budget"):
        assert phrase in text
    assert "model-generated text alone" in text
