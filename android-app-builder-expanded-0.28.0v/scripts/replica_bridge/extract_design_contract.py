#!/usr/bin/env python3
"""Extract a neutral Replica prototype contract into Compose bridge metadata.

This adapter deliberately consumes JSON metadata, not Replica source code or web
prototype code. It performs no network access, subprocess execution, package
installation, asset copying, or Kotlin generation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


DEFAULT_CONTRACT = Path(__file__).resolve().parents[2] / "references/integration-assessment/replica-bridge/replica-to-compose-contract.json"


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("prototype contract must be a JSON object")
    return value


def _list(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, dict)]


def _map_named(values: Any, mapping: dict[str, str]) -> dict[str, dict[str, Any]]:
    if not isinstance(values, dict):
        return {}
    result: dict[str, dict[str, Any]] = {}
    for name, value in values.items():
        target = mapping.get(name)
        result[str(name)] = {
            "source": value,
            "compose": target,
            "status": "mapped" if target else "review-required",
        }
    return result


def _extract_enabled(prototype: dict[str, Any], contract: dict[str, Any]) -> dict[str, Any]:
    design = prototype.get("designSystem")
    if not isinstance(design, dict):
        design = {}
    token_mapping = contract["token_mapping"]
    components = _list(design.get("components"))
    component_rules = contract["component_mapping"]
    component_output = []
    for component in components:
        name = str(component.get("name", "Unknown"))
        rule = component_rules.get(name, component_rules["Unknown"])
        component_output.append({
            "name": name,
            "variants": component.get("variants", []),
            "states": component.get("states", []),
            "props": component.get("props", {}),
            "compose": rule.get("compose"),
            "wrapper": rule.get("wrapper"),
            "status": "mapped" if rule.get("compose") else "review-required",
            "required_review": rule.get("required_review", []),
        })

    screens = _list(prototype.get("screens"))
    screen_output = []
    for screen in screens:
        accessibility = screen.get("accessibility", {})
        if not isinstance(accessibility, dict):
            accessibility = {}
        screen_output.append({
            "id": screen.get("id"),
            "route": screen.get("route", screen.get("id")),
            "navigation": screen.get("navigation", {}),
            "interaction_states": screen.get("interactionStates", []),
            "responsive": screen.get("responsive", {}),
            "accessibility": accessibility,
            "screenshot": screen.get("screenshot"),
            "compose_review": {
                "navigation_target": "existing Navigation 3 route contract",
                "responsive_target": "WindowSizeClass/adaptive layout review",
                "screenshot_target": "existing Compose screenshot baseline review",
            },
        })

    return {
        "schema_version": "1.0",
        "bridge_id": contract["bridge_id"],
        "status": "enabled",
        "source": prototype.get("source", {}),
        "prototype": {
            "id": prototype.get("id"),
            "name": prototype.get("name"),
            "created_for": prototype.get("createdFor", "design review"),
        },
        "compose_authority": contract["compose_authority"],
        "tokens": {
            "color": _map_named(design.get("tokens", {}).get("color", {}), token_mapping["color"]),
            "typography": _map_named(design.get("tokens", {}).get("typography", {}), token_mapping["typography"]),
            "spacing": _map_named(design.get("tokens", {}).get("spacing", {}), token_mapping["spacing"]),
            "sizing": _map_named(design.get("tokens", {}).get("sizing", {}), token_mapping["sizing"]),
        },
        "components": component_output,
        "navigation": _list(prototype.get("navigation")),
        "screens": screen_output,
        "interaction_states": prototype.get("interactionStates", []),
        "responsive_behavior": prototype.get("responsive", {}),
        "accessibility_annotations": prototype.get("accessibility", {}),
        "screenshot_references": prototype.get("screenshots", []),
        "promotion_gate": {
            "source_code_generated": False,
            "compose_files_changed": False,
            "unmapped_tokens": sum(1 for family in ("color", "typography", "spacing", "sizing") for item in _map_named(design.get("tokens", {}).get(family, {}), token_mapping[family]).values() if item["status"] != "mapped"),
            "unmapped_components": sum(1 for item in component_output if item["status"] != "mapped"),
            "requires_human_review": True,
        },
    }


def extract(prototype: dict[str, Any], contract: dict[str, Any], enabled: bool = True) -> dict[str, Any]:
    if not enabled:
        return {
            "schema_version": "1.0",
            "bridge_id": contract["bridge_id"],
            "status": "disabled",
            "source_code_generated": False,
            "compose_files_changed": False,
            "reason": "Replica bridge disabled by explicit configuration",
        }
    return _extract_enabled(prototype, contract)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="neutral Replica design-contract JSON")
    parser.add_argument("--output", type=Path, required=True, help="bridge metadata JSON output")
    parser.add_argument("--contract", type=Path, default=DEFAULT_CONTRACT)
    parser.add_argument("--disabled", action="store_true", help="return a disabled result without extracting")
    args = parser.parse_args(argv)
    prototype = _read_json(args.input)
    contract = _read_json(args.contract)
    result = extract(prototype, contract, enabled=not args.disabled)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
