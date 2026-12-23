#!/usr/bin/env python3
"""Validate separate Android/iOS release evidence without executing project code."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

PLATFORMS = ("shared", "android", "ios")
REQUIRED = {
    "shared": {"contract-tests"},
    "android": {"gradle-compile", "android-unit-ui", "artifact-provenance"},
    "ios": {"xcode-build", "ios-unit-ui", "artifact-provenance"},
}
PLATFORM_CATEGORIES = {
    "shared": {"contract-tests", "common-tests"},
    "android": {"gradle-compile", "android-unit-ui", "signed-artifact", "artifact-provenance"},
    "ios": {"xcode-build", "ios-unit-ui", "signed-archive", "artifact-provenance"},
}
HEX64 = re.compile(r"^[0-9a-fA-F]{64}$")
VALID_STATUS = {"passed", "failed", "unverified", "not_applicable"}
VALID_KINDS = {"aab", "apk", "ipa", "xcarchive", "other"}


def _issue(code: str, message: str, **context: Any) -> dict[str, Any]:
    return {"code": code, "message": message, **context}


def evaluate(bundle: dict[str, Any]) -> dict[str, Any]:
    blocking: list[dict[str, Any]] = []
    needs_work: list[dict[str, Any]] = []
    if not isinstance(bundle, dict):
        return {"decision": "BLOCKED", "blocking": [_issue("top-level", "bundle must be a JSON object")], "needs_work": []}
    if bundle.get("schema") != "hybrid-mobile-release-evidence/1":
        blocking.append(_issue("schema", "unsupported or missing evidence schema"))
    for field in ("project_id", "source_revision", "generated_at"):
        if not isinstance(bundle.get(field), str) or not bundle[field].strip():
            blocking.append(_issue("metadata", f"missing non-empty {field}"))
    evidence = bundle.get("evidence")
    artifacts = bundle.get("artifacts")
    if not isinstance(evidence, list) or not isinstance(artifacts, list):
        blocking.append(_issue("shape", "evidence and artifacts must be arrays"))
        return {"decision": "BLOCKED", "blocking": blocking, "needs_work": needs_work}

    by_category: dict[tuple[str, str], list[dict[str, Any]]] = {}
    ids: set[str] = set()
    for item in evidence:
        if not isinstance(item, dict):
            blocking.append(_issue("evidence-shape", "evidence entry must be an object"))
            continue
        eid, platform, category, status = (item.get(k) for k in ("id", "platform", "category", "status"))
        if not all(isinstance(v, str) and v.strip() for v in (eid, platform, category)):
            blocking.append(_issue("evidence-fields", "evidence requires id, platform, and category"))
            continue
        if eid in ids:
            blocking.append(_issue("duplicate-id", f"duplicate evidence id: {eid}"))
        ids.add(eid)
        if platform not in PLATFORMS:
            blocking.append(_issue("platform", f"unsupported evidence platform: {platform}", id=eid))
            continue
        if status not in VALID_STATUS:
            blocking.append(_issue("status", f"unsupported evidence status: {status}", id=eid))
        if not isinstance(item.get("command"), str) or not item["command"].strip():
            blocking.append(_issue("command", "evidence command is required", id=eid))
        if not isinstance(item.get("environment"), str) or not item["environment"].strip():
            blocking.append(_issue("environment", "evidence environment is required", id=eid))
        if category not in PLATFORM_CATEGORIES[platform]:
            blocking.append(_issue("platform-category", f"category {category!r} is not valid for {platform}", id=eid))
        by_category.setdefault((platform, category), []).append(item)

    for platform, categories in REQUIRED.items():
        for category in sorted(categories):
            entries = by_category.get((platform, category), [])
            if not entries:
                needs_work.append(_issue("missing-required", f"missing required {platform}/{category}", platform=platform, category=category))
                continue
            statuses = {entry.get("status") for entry in entries}
            if "failed" in statuses:
                blocking.append(_issue("failed-required", f"failed required {platform}/{category}", platform=platform, category=category))
            elif statuses != {"passed"}:
                needs_work.append(_issue("incomplete-required", f"required {platform}/{category} is not fully passed", platform=platform, category=category, statuses=sorted(statuses)))

    artifact_ids: set[str] = set()
    for artifact in artifacts:
        if not isinstance(artifact, dict):
            blocking.append(_issue("artifact-shape", "artifact entry must be an object"))
            continue
        aid, platform, kind, path, digest = (artifact.get(k) for k in ("id", "platform", "kind", "path", "sha256"))
        if not all(isinstance(v, str) and v.strip() for v in (aid, platform, kind, path, digest)):
            blocking.append(_issue("artifact-fields", "artifact requires id, platform, kind, path, and sha256"))
            continue
        if aid in artifact_ids:
            blocking.append(_issue("duplicate-artifact-id", f"duplicate artifact id: {aid}"))
        artifact_ids.add(aid)
        if platform not in ("android", "ios"):
            blocking.append(_issue("artifact-platform", f"unsupported artifact platform: {platform}", id=aid))
        if kind not in VALID_KINDS:
            blocking.append(_issue("artifact-kind", f"unsupported artifact kind: {kind}", id=aid))
        if not HEX64.fullmatch(digest):
            blocking.append(_issue("artifact-digest", f"artifact {aid} must contain a 64-character hexadecimal SHA-256", id=aid))
        provenance_id = artifact.get("attestation_evidence_id")
        if not isinstance(provenance_id, str) or provenance_id not in ids:
            needs_work.append(_issue("missing-provenance-link", f"artifact {aid} has no linked provenance evidence", id=aid))
        else:
            provenance = next((entry for entry in evidence if entry.get("id") == provenance_id), None)
            if provenance and (provenance.get("platform") != platform or provenance.get("category") != "artifact-provenance"):
                blocking.append(_issue("provenance-mismatch", f"artifact {aid} links to incompatible provenance evidence", id=aid))
            elif provenance and provenance.get("status") != "passed":
                needs_work.append(_issue("provenance-unverified", f"artifact {aid} provenance is not passed", id=aid))

    if not artifacts:
        needs_work.append(_issue("missing-artifacts", "no release artifacts were recorded"))
    observed = {platform: sorted(category for (p, category) in by_category if p == platform) for platform in PLATFORMS}
    decision = "BLOCKED" if blocking else ("NEEDS_WORK" if needs_work else "READY")
    return {
        "decision": decision,
        "project_id": bundle.get("project_id"),
        "source_revision": bundle.get("source_revision"),
        "blocking": blocking,
        "needs_work": needs_work,
        "required": {platform: sorted(categories) for platform, categories in REQUIRED.items()},
        "observed": observed,
        "platforms": {platform: {"evidence_separate": True} for platform in PLATFORMS},
        "limitations": [
            "A digest records artifact identity but does not prove artifact security.",
            "An attestation links provenance but does not prove security, store approval, or production readiness.",
            "This gate does not execute builds, tests, signing, uploads, or store workflows.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check")
    check.add_argument("bundle", type=Path)
    check.add_argument("--output", type=Path)
    args = parser.parse_args()
    bundle = json.loads(args.bundle.read_text(encoding="utf-8"))
    report = evaluate(bundle)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if report["decision"] != "BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
