from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = ROOT / "assets/agent-intelligence/examples"


def test_each_sdk_example_has_an_offline_no_side_effect_smoke_path(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "sample.txt").write_text("Synthetic Android API privacy checklist.", encoding="utf-8")
    commands = [
        [sys.executable, str(EXAMPLES / "langgraph/main.py"), "--dry-run"],
        [sys.executable, str(EXAMPLES / "agno/main.py"), "--dry-run", "--db", str(tmp_path / "agno.db")],
        [sys.executable, str(EXAMPLES / "llama_index/main.py"), str(docs), "--dry-run"],
        [sys.executable, str(EXAMPLES / "litellm/main.py"), "--dry-run"],
        [sys.executable, str(EXAMPLES / "langfuse/main.py"), "--dry-run"],
        [sys.executable, str(EXAMPLES / "openai_agents/main.py"), "--dry-run", "--session-db", str(tmp_path / "agents.db")],
    ]
    for command in commands:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=15)
        assert result.returncode == 0, f"{command}:\n{result.stdout}\n{result.stderr}"
        assert "dry-run" in result.stdout
    assert not (tmp_path / "agno.db").exists()
    assert not (tmp_path / "agents.db").exists()
