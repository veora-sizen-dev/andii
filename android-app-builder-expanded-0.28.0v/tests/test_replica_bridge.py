"""Offline tests for the isolated Replica-to-Compose metadata bridge."""
from __future__ import annotations

import json
import sys
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts/replica_bridge"))
import extract_design_contract as bridge  # noqa: E402


FIXTURE = SKILL / "references/integration-assessment/replica-bridge/fixtures/replica-prototype-contract.json"
CONTRACT = SKILL / "references/integration-assessment/replica-bridge/replica-to-compose-contract.json"


def _inputs() -> tuple[dict, dict]:
    return json.loads(FIXTURE.read_text()), json.loads(CONTRACT.read_text())


def test_prototype_contract_extraction_covers_requested_outputs() -> None:
    prototype, contract = _inputs()
    result = bridge.extract(prototype, contract)
    assert result["status"] == "enabled"
    assert result["source"]["pinned_commit"] == "4ad02d08c816e849adcab04ab3957c9c36fb9af0"
    assert result["tokens"]["color"]["primary"]["compose"] == "MaterialTheme.colorScheme.primary"
    assert result["tokens"]["color"]["unknownBrandAccent"]["status"] == "review-required"
    assert result["components"][0]["wrapper"] == "ReplicaButtonAdapter"
    assert result["navigation"][0]["route"] == "/inbox"
    assert result["screens"][0]["responsive"]["expanded"] == "rail-list-detail"
    assert result["screens"][0]["accessibility"]["minimumTouchTarget"] == 48
    assert result["screenshot_references"][0]["referenceOnly"] is True


def test_token_mapping_preserves_existing_compose_authority() -> None:
    _, contract = _inputs()
    assert contract["compose_authority"]["existing_tokens_are_preserved"] is True
    assert contract["compose_authority"]["existing_components_are_preserved"] is True
    assert contract["compose_authority"]["conflict_policy"].startswith("existing Jetpack Compose")
    assert contract["source_boundary"]["source_code_translation"] is False


def test_unknown_components_and_tokens_require_review() -> None:
    prototype, contract = _inputs()
    result = bridge.extract(prototype, contract)
    unknown = next(item for item in result["components"] if item["name"] == "PrototypeBadge")
    assert unknown["status"] == "review-required"
    assert result["promotion_gate"]["unmapped_components"] == 1
    assert result["promotion_gate"]["unmapped_tokens"] == 1
    assert result["promotion_gate"]["requires_human_review"] is True


def test_disable_switch_is_side_effect_free() -> None:
    prototype, contract = _inputs()
    result = bridge.extract(prototype, contract, enabled=False)
    assert result == {
        "schema_version": "1.0",
        "bridge_id": "github-replica-to-compose",
        "status": "disabled",
        "source_code_generated": False,
        "compose_files_changed": False,
        "reason": "Replica bridge disabled by explicit configuration",
    }


def test_lifecycle_is_independent_and_migration_safe() -> None:
    _, contract = _inputs()
    lifecycle = contract["lifecycle"]
    assert lifecycle["installable"].startswith("separate metadata/script")
    assert lifecycle["updateable"].startswith("pin")
    assert lifecycle["disableable"].startswith("status=disabled")
    assert lifecycle["rollback"].startswith("remove or disable")


def test_accessibility_and_responsive_contract_has_required_gates() -> None:
    _, contract = _inputs()
    required = set(contract["accessibility_mapping"]["required"])
    assert "minimum 48.dp touch target" in required
    assert "visible label or content description" in required
    assert "state description for selected/expanded/loading/error" in required
    assert contract["responsive_mapping"]["rule"].startswith("Replica breakpoints are advisory")
