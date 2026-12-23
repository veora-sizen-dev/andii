#!/usr/bin/env python3
"""Select and scaffold optional server-side agent SDK integrations.

Commands are standard-library-only. The registry is metadata, not a runtime
abstraction: each selected SDK keeps its own native API and example.
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
import shutil
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = ROOT / "references/agent-intelligence/registry.json"
EXAMPLES = ROOT / "assets/agent-intelligence/examples"
SAFETY = ROOT / "assets/agent-intelligence/runtime/safety.py"
IGNORED = {".git", ".venv", "venv", "node_modules", "build", "dist", ".gradle", "__pycache__"}
SECRET_RE = re.compile(r"(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|sk_live_[A-Za-z0-9]{16,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY-----)")


def registry() -> dict:
    data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("providers"), dict):
        raise ValueError("unsupported agent capability registry")
    return data


def requirements(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("requirements must be a JSON object")
    caps = data.get("capabilities", [])
    if not isinstance(caps, list) or not all(isinstance(x, str) for x in caps):
        raise ValueError("capabilities must be an array of names")
    return data


def select(req: dict) -> dict:
    data = registry()
    providers = data["providers"]
    requested = list(dict.fromkeys(req.get("capabilities", [])))
    if not requested:
        raise ValueError("specify one or more capabilities; an all-framework install is intentionally unsupported")
    known = set(data["capabilities"])
    unknown = sorted(set(requested) - known)
    if unknown:
        raise ValueError("unknown capabilities: " + ", ".join(unknown))
    excluded_raw = req.get("exclude_providers", [])
    preferred = req.get("preferred_providers", [])
    if not isinstance(excluded_raw, list) or not all(isinstance(x, str) for x in excluded_raw):
        raise ValueError("exclude_providers must be an array of provider IDs")
    if not isinstance(preferred, list) or not all(isinstance(x, str) for x in preferred):
        raise ValueError("preferred_providers must be an array of provider IDs")
    excluded = set(excluded_raw)
    unknown_providers = (excluded | set(preferred)) - set(providers)
    if unknown_providers:
        raise ValueError("unknown provider IDs: " + ", ".join(sorted(unknown_providers)))
    candidates = [
        (provider_id, info)
        for provider_id, info in providers.items()
        if provider_id not in excluded and set(info["capabilities"]) & set(requested)
    ]
    candidates.sort(key=lambda item: (preferred.index(item[0]) if item[0] in preferred else len(preferred), item[0]))
    chosen = None
    # The registry is intentionally small; exhaustive set-cover yields a true
    # minimum number of integrations rather than a framework mega-stack.
    for size in range(1, len(candidates) + 1):
        covers = []
        for group in itertools.combinations(candidates, size):
            covered = set().union(*(set(info["capabilities"]) for _, info in group))
            if set(requested) <= covered:
                covers.append(group)
        if covers:
            chosen = covers[0]
            break
    if chosen is None:
        coverable = set().union(*(set(info["capabilities"]) for _, info in candidates)) if candidates else set()
        raise ValueError("no allowed provider covers: " + ", ".join(sorted(set(requested) - coverable)))
    picked = [{"id": key, **info} for key, info in chosen]
    warnings = []
    orchestrators = {item["id"] for item in picked} & set(data.get("competing_orchestrators", []))
    if len(orchestrators) > 1:
        warnings.append("Multiple orchestration frameworks selected for distinct tasks. Keep them in separate integration modules; do not route one run through competing SDKs.")
    if any(item["id"] == "litellm" for item in picked):
        warnings.append("Model routing is server-side only. Configure provider-side spend limits; local estimates are a second guard, not a billing guarantee.")
    return {"requested_capabilities": requested, "selected_providers": picked, "warnings": warnings, "selection_policy": "minimum provider count; metadata-only selection; framework APIs stay native"}


def bounded_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file() or any(part in IGNORED for part in path.parts):
            continue
        try:
            if path.stat().st_size <= 1_000_000:
                yield path
        except OSError:
            continue


def detect(root: Path) -> dict:
    data = registry()
    hits: dict[str, list[dict]] = {key: [] for key in data["providers"]}
    for path in bounded_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        sample = (str(path.relative_to(root)) + "\n" + text[:200_000]).lower()
        for key, info in data["providers"].items():
            matches = [marker for marker in info["markers"] if marker.lower() in sample]
            if matches:
                hits[key].append({"path": str(path.relative_to(root)), "markers": matches})
    detected = {key: paths for key, paths in hits.items() if paths}
    return {"root": str(root), "detected": detected, "detected_providers": sorted(detected)}


def pyproject_for(name: str, providers: list[dict]) -> str:
    deps = sorted({dependency for item in providers for dependency in item["install"]})
    python_requires = ",".join(spec for item in providers for spec in item["python_requires"].split(","))
    return (
        "[project]\n"
        f'name = "{re.sub(r"[^a-zA-Z0-9_-]+", "-", name).lower()}-agent-service"\n'
        'version = "0.1.0"\n'
        f' requires-python = "{python_requires}"\n'
        "dependencies = [\n"
        + "".join(f'  "{dep}",\n' for dep in deps)
        + "]\n\n[tool.agent-intelligence]\n"
        'manifest = "agent-stack.json"\n'
        'security-policy = "runtime/safety.py"\n'
    )


def env_for(name: str, providers: list[dict]) -> str:
    lines = [f"# {name}: placeholders only. Never commit real credentials.", "# Keep provider keys on the backend; do not package them in an Android APK/AAB."]
    variables = sorted({env for item in providers for env in item["environment"]})
    for env in variables:
        lines.append(f"{env}=replace-me")
    return "\n".join(lines) + "\n"


def generate(name: str, req: dict, target: Path, force: bool = False) -> dict:
    selected = select(req)
    providers = selected["selected_providers"]
    if target.exists() and any(target.iterdir()) and not force:
        raise ValueError(f"refusing to overwrite occupied target: {target}; choose an empty directory or pass --force")
    target.mkdir(parents=True, exist_ok=True)
    (target / "examples").mkdir(exist_ok=True)
    (target / "runtime").mkdir(exist_ok=True)
    (target / "tests").mkdir(exist_ok=True)
    (target / "references/adapters").mkdir(parents=True, exist_ok=True)
    (target / "runtime/safety.py").write_bytes(SAFETY.read_bytes())
    manifest = {
        "schema_version": 1,
        "project": name,
        "requested_capabilities": selected["requested_capabilities"],
        "providers": [{**{key: item[key] for key in ("id", "package", "version", "license", "upstream", "sources", "verified_on", "verified_capabilities", "limitations", "capabilities", "install", "environment", "python_requires", "runtime", "summary")}, "example": f"examples/{item['id']}/main.py", "report": f"references/adapters/{item['id']}.md"} for item in providers],
        "selection_policy": selected["selection_policy"],
        "warnings": selected["warnings"],
        "secrets_embedded": False,
        "android_client_contains_agent_credentials": False,
    }
    (target / "agent-stack.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (target / "pyproject.toml").write_text(pyproject_for(name, providers), encoding="utf-8")
    (target / ".env.example").write_text(env_for(name, providers), encoding="utf-8")
    (target / ".gitignore").write_text(".env\n.venv/\n__pycache__/\n*.py[cod]\ncheckpoints/\n.local/\n*.db\n*.db-*\n", encoding="utf-8")
    example_lines = [f"# {name} — selected optional SDKs", "", "Install only selected dependencies from pyproject.toml. Each example uses its framework's native API; there is no shared runtime wrapper.", "", "Never copy provider keys to Android; keep calls and privileged tools in an authenticated backend. Review generated examples and requirements before execution.", ""]
    for item in providers:
        src = ROOT / item["example"]
        dst = target / "examples" / item["id"] / "main.py"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        shutil.copyfile(ROOT / item["report"], target / "references/adapters" / f"{item['id']}.md")
        example_lines.append(f"- `{item['id']}`: `python examples/{item['id']}/main.py --help` — {item['summary']}")
        example_lines.append(f"  Evidence: `references/adapters/{item['id']}.md` (upstream links and limitations).")
    (target / "README.md").write_text("\n".join(example_lines) + "\n", encoding="utf-8")
    (target / "tests/integration-contract.md").write_text(
        "# Integration test contract\n\n" + "\n".join(
            f"## {item['id']}\n\n- Install only `{', '.join(item['install'])}`.\n- Run the corresponding example with stub/local inputs first.\n- Verify the pinned SDK import and documented API against the current lockfile.\n- Confirm model/tool loops and provider spend are bounded; no key is logged or shipped to Android.\n- Exercise provider errors, timeout, approval denial, and retry limits.\n"
            for item in providers
        ), encoding="utf-8")
    return {"status": "generated", "target": str(target), "providers": [item["id"] for item in providers], "secrets_embedded": False}


def validate_bundle(bundle: Path) -> list[str]:
    errors = []
    manifest_path = bundle / "agent-stack.json"
    if not manifest_path.is_file():
        return ["missing agent-stack.json"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        data = registry()
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"invalid bundle metadata: {exc}"]
    providers = manifest.get("providers", [])
    if not providers:
        errors.append("bundle has no selected providers")
    for rel in ("pyproject.toml", ".env.example", ".gitignore", "README.md", "runtime/safety.py", "tests/integration-contract.md"):
        if not (bundle / rel).is_file():
            errors.append(f"missing {rel}")
    try:
        project = tomllib.loads((bundle / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        listed_dependencies = set(project["dependencies"])
    except (OSError, KeyError, TypeError, tomllib.TOMLDecodeError) as exc:
        errors.append(f"invalid pyproject.toml: {exc}")
        project = {}
        listed_dependencies = set()
    required_capabilities = set(manifest.get("requested_capabilities", []))
    covered_capabilities: set[str] = set()
    expected_dependencies: set[str] = set()
    provider_ids: set[str] = set()
    for item in providers:
        key = item.get("id")
        if key not in data["providers"]:
            errors.append(f"unknown provider: {key}")
            continue
        info = data["providers"][key]
        if key in provider_ids:
            errors.append(f"duplicate provider entry: {key}")
        provider_ids.add(key)
        covered_capabilities.update(info["capabilities"])
        expected_dependencies.update(info["install"])
        example = bundle / "examples" / key / "main.py"
        report = bundle / "references/adapters" / f"{key}.md"
        if not example.is_file():
            errors.append(f"missing example for {key}")
        else:
            try:
                compile(example.read_text(encoding="utf-8"), str(example), "exec")
            except (SyntaxError, UnicodeDecodeError) as exc:
                errors.append(f"invalid example for {key}: {exc}")
        if not report.is_file():
            errors.append(f"missing source-backed adapter report for {key}")
        if item.get("report") != f"references/adapters/{key}.md":
            errors.append(f"invalid adapter report path for {key}")
        if item.get("version") != info["version"] or item.get("install") != info["install"]:
            errors.append(f"bundle registry metadata does not match pinned registry for {key}")
        sources = item.get("sources", [])
        if not isinstance(sources, list) or len(sources) < 2 or any(not isinstance(url, str) or not url.startswith("https://") for url in sources):
            errors.append(f"missing official HTTPS provenance for {key}")
    if not required_capabilities <= covered_capabilities:
        errors.append("selected providers do not cover requested capabilities: " + ", ".join(sorted(required_capabilities - covered_capabilities)))
    if listed_dependencies != expected_dependencies:
        errors.append(f"pyproject dependency mismatch: expected {sorted(expected_dependencies)}, found {sorted(listed_dependencies)}")
    if providers and not project.get("requires-python"):
        errors.append("pyproject is missing the selected Python runtime constraint")
    for path in bundle.rglob("*"):
        if path.is_file() and path.stat().st_size <= 1_000_000:
            try:
                if SECRET_RE.search(path.read_text(encoding="utf-8", errors="ignore")):
                    errors.append(f"possible embedded credential in {path.relative_to(bundle)}")
            except OSError:
                pass
    if manifest.get("secrets_embedded") is not False or manifest.get("android_client_contains_agent_credentials") is not False:
        errors.append("manifest must explicitly state that credentials are absent and server-only")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("detect"); p.add_argument("--root", required=True, type=Path)
    p = sub.add_parser("select"); p.add_argument("--requirements", required=True, type=Path)
    p = sub.add_parser("generate"); p.add_argument("--name", required=True); p.add_argument("--requirements", required=True, type=Path); p.add_argument("--target", required=True, type=Path); p.add_argument("--force", action="store_true")
    p = sub.add_parser("validate"); p.add_argument("--bundle", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "detect": result = detect(args.root.resolve())
        elif args.command == "select": result = select(requirements(args.requirements))
        elif args.command == "generate": result = generate(args.name, requirements(args.requirements), args.target.resolve(), args.force)
        else:
            errors = validate_bundle(args.bundle.resolve())
            result = {"status": "valid" if not errors else "invalid", "errors": errors, "bundle": str(args.bundle.resolve())}
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") == "invalid" else 0


if __name__ == "__main__":
    raise SystemExit(main())
