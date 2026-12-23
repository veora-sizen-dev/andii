from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/agent_intelligence/agent_workflow.py"


def run(*args: str):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT, capture_output=True, text=True, timeout=30)


def write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_minimal_rag_selection_and_bundle_generation(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": ["document_ingestion", "retrieval", "rag"]}))
    selected = run("select", "--requirements", str(req))
    assert selected.returncode == 0, selected.stderr
    data = json.loads(selected.stdout)
    assert [item["id"] for item in data["selected_providers"]] == ["llama_index"]
    target = tmp_path / "bundle"
    generated = run("generate", "--name", "Demo", "--requirements", str(req), "--target", str(target))
    assert generated.returncode == 0, generated.stderr
    manifest = json.loads((target / "agent-stack.json").read_text())
    assert [item["id"] for item in manifest["providers"]] == ["llama_index"]
    assert (target / "examples/llama_index/main.py").is_file()
    assert (target / "runtime/safety.py").is_file()
    assert "replace-me" in (target / ".env.example").read_text()
    assert "sk-" not in (target / ".env.example").read_text()
    checked = run("validate", "--bundle", str(target))
    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert json.loads(checked.stdout)["status"] == "valid"


def test_router_capabilities_do_not_install_other_frameworks(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": ["model_routing", "fallbacks", "budgets", "usage_controls"]}))
    target = tmp_path / "router"
    result = run("generate", "--name", "Router", "--requirements", str(req), "--target", str(target))
    assert result.returncode == 0, result.stderr
    pyproject = (target / "pyproject.toml").read_text().lower()
    assert "litellm==" in pyproject
    for package in ("langgraph==", "agno==", "langfuse==", "openai-agents=="):
        assert package not in pyproject


def test_multiple_orchestrators_are_separate_and_warned(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": ["stateful_graphs", "agent_teams", "handoffs"]}))
    result = run("select", "--requirements", str(req))
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert {item["id"] for item in data["selected_providers"]} == {"langgraph", "agno", "openai_agents"}
    assert any("Multiple orchestration frameworks" in warning for warning in data["warnings"])


def test_six_provider_bundle_keeps_sdk_apis_isolated_and_examples_runnable_offline(tmp_path):
    capabilities = ["stateful_graphs", "agent_teams", "rag", "model_routing", "tracing", "handoffs"]
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": capabilities}))
    target = tmp_path / "full-selection"
    generated = run("generate", "--name", "SixProviders", "--requirements", str(req), "--target", str(target))
    assert generated.returncode == 0, generated.stderr
    bundle = json.loads((target / "agent-stack.json").read_text())
    assert {provider["id"] for provider in bundle["providers"]} == {
        "langgraph", "agno", "llama_index", "litellm", "langfuse", "openai_agents"
    }
    assert all((target / provider["report"]).is_file() for provider in bundle["providers"])
    checked = run("validate", "--bundle", str(target))
    assert checked.returncode == 0, checked.stdout + checked.stderr

    docs = write(tmp_path / "docs/sample.txt", "Synthetic Android service documentation.").parent
    example_args = {
        "langgraph": ["--dry-run"],
        "agno": ["--dry-run", "--db", str(tmp_path / "agno.db")],
        "llama_index": [str(docs), "--dry-run"],
        "litellm": ["--dry-run"],
        "langfuse": ["--dry-run"],
        "openai_agents": ["--dry-run", "--session-db", str(tmp_path / "openai.db")],
    }
    for provider, args in example_args.items():
        command = [sys.executable, str(target / "examples" / provider / "main.py"), *args]
        executed = subprocess.run(command, cwd=target, capture_output=True, text=True, timeout=15)
        assert executed.returncode == 0, f"{provider}: {executed.stdout}\n{executed.stderr}"
        assert "dry-run" in executed.stdout


def test_unknown_or_empty_capabilities_fail(tmp_path):
    for capabilities in ([], ["teleportation"]):
        req = write(tmp_path / "requirements.json", json.dumps({"capabilities": capabilities}))
        result = run("select", "--requirements", str(req))
        assert result.returncode != 0


def test_invalid_provider_preferences_fail_closed(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": ["tracing"], "preferred_providers": ["made_up"]}))
    assert run("select", "--requirements", str(req)).returncode != 0


def test_generation_refuses_overwrite_and_detects_provider(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"capabilities": ["tracing"]}))
    target = tmp_path / "bundle"
    assert run("generate", "--name", "Demo", "--requirements", str(req), "--target", str(target)).returncode == 0
    original = (target / "agent-stack.json").read_text()
    blocked = run("generate", "--name", "Demo", "--requirements", str(req), "--target", str(target))
    assert blocked.returncode != 0
    assert (target / "agent-stack.json").read_text() == original
    found = run("detect", "--root", str(target))
    assert found.returncode == 0, found.stderr
    assert "langfuse" in json.loads(found.stdout)["detected_providers"]
