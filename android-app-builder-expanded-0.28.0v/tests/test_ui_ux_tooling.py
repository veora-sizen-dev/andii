"""Tests for the UI/UX tooling: static audit, screen scaffolder and pack validator."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts/ui_ux"))

import a11y_static_audit as audit  # noqa: E402
import scaffold_screen  # noqa: E402


# --- a11y_static_audit ------------------------------------------------------------------

BAD_KT = '''
package com.example

import androidx.compose.foundation.clickable
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Text
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

fun Bad() {
    IconButton(onClick = {}) {
        Icon(imageVector = TODO(), contentDescription = null)
    }
    Icon(imageVector = TODO(), contentDescription = "")
    Text("hello", modifier = Modifier.padding(left = 8.dp).clickable {})
    val brand = Color(0xFF112233)
    Text("hard", fontSize = 12.sp)
}
'''


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _rules(findings: list[audit.Finding]) -> set[str]:
    return {finding.rule for finding in findings}


def test_audit_flags_all_rule_families(tmp_path: Path) -> None:
    _write(tmp_path / "app/src/main/kotlin/Bad.kt", BAD_KT)
    _write(
        tmp_path / "app/src/main/AndroidManifest.xml",
        '<manifest xmlns:android="http://schemas.android.com/apk/res/android">'
        "<application android:label=\"x\"><activity android:name=\".Main\"/></application></manifest>",
    )
    _write(
        tmp_path / "app/src/main/res/values/strings.xml",
        '<resources><string name="items">%s items</string><string name="kept">Kept</string></resources>',
    )
    _write(
        tmp_path / "app/src/main/res/values-ar/strings.xml",
        '<resources><string name="items">عناصر</string></resources>',
    )

    findings = audit.audit(tmp_path)
    rules = _rules(findings)

    assert {"RTL001", "A11Y001", "A11Y002", "A11Y003", "THM001", "THM002", "RTL002", "L10N001", "L10N002"} <= rules
    assert all(f.severity in {"error", "warning", "info"} for f in findings)


def test_audit_is_clean_on_a_good_project(tmp_path: Path) -> None:
    _write(
        tmp_path / "app/src/main/kotlin/Good.kt",
        """
        package com.example
        fun Good(label: String) {
            IconButton(onClick = {}) { Icon(imageVector = TODO(), contentDescription = label) }
            Text("hello", modifier = Modifier.padding(start = 8.dp))
        }
        """,
    )
    _write(
        tmp_path / "app/src/main/AndroidManifest.xml",
        '<manifest xmlns:android="http://schemas.android.com/apk/res/android">'
        '<application android:supportsRtl="true" android:label="x"><activity android:name=".Main"/></application></manifest>',
    )
    _write(
        tmp_path / "app/src/main/res/values/strings.xml",
        '<resources><string name="items">%1$s items</string></resources>',
    )
    _write(
        tmp_path / "app/src/main/res/values-ar/strings.xml",
        '<resources><string name="items">%1$s عناصر</string></resources>',
    )
    assert audit.audit(tmp_path) == []


def test_audit_cli_exit_codes(tmp_path: Path) -> None:
    _write(tmp_path / "app/src/main/kotlin/Bad.kt", BAD_KT)
    root = str(tmp_path)
    assert audit.main(["--root", root, "--fail-on", "error", "--format", "json"]) == 1
    assert audit.main(["--root", root, "--fail-on", "never"]) == 0

    clean = tmp_path / "clean"
    clean.mkdir()
    assert audit.main(["--root", str(clean), "--fail-on", "warning"]) == 0


def test_audit_on_reference_app_is_clean() -> None:
    reference = SKILL / "assets/ui-ux/reference-app"
    findings = audit.audit(reference)
    errors = [f for f in findings if f.severity == "error"]
    assert errors == [], errors


# --- scaffold_screen --------------------------------------------------------------------

def _project(tmp_path: Path) -> Path:
    project = tmp_path / "threadline"
    project.mkdir()
    (project / "settings.gradle.kts").write_text('rootProject.name = "threadline"\n', encoding="utf-8")
    return project


def test_scaffold_renders_all_templates_without_placeholders(tmp_path: Path) -> None:
    project = _project(tmp_path)
    files = scaffold_screen.plan(
        project,
        scaffold_screen.DEFAULT_TEMPLATES,
        "profile",
        "com.example.feature.profile",
    )
    assert len(files) >= 10
    for path, content in files:
        assert "__" not in path.as_posix(), path
        assert "__" not in content, path
        if path.suffix in {".kt", ".kts"}:
            assert "com.example.feature.profile" in content, path


def test_scaffold_refuses_to_overwrite_and_force_wins(tmp_path: Path, capsys) -> None:
    project = _project(tmp_path)
    args = ["--name", "profile", "--package", "com.example.feature.profile", "--project", str(project)]

    assert scaffold_screen.main(args) == 0
    assert scaffold_screen.main(args) == 1
    assert "refusing to overwrite" in capsys.readouterr().err

    assert scaffold_screen.main([*args, "--force"]) == 0
    settings = (project / "settings.gradle.kts").read_text(encoding="utf-8")
    assert settings.count('include(":feature:profile")') == 1


def test_scaffold_rejects_bad_names(tmp_path: Path) -> None:
    project = _project(tmp_path)
    with pytest.raises(SystemExit) as error:
        scaffold_screen.main(["--name", "Profile", "--package", "com.example", "--project", str(project)])
    assert error.value.code == 2


# --- validate_pack ----------------------------------------------------------------------

@pytest.mark.skipif(
    not (SKILL / "references/ui-ux/01-architecture.md").exists(),
    reason="docs are written after the tooling; validated in the final packaging step",
)
def test_validate_pack_passes_on_the_real_skill() -> None:
    result = subprocess.run(
        [sys.executable, str(SKILL / "scripts/ui_ux/validate_pack.py"), "--skill", str(SKILL), "--strict"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_generate_theme_outputs_are_consistent(tmp_path: Path) -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(SKILL / "scripts/ui_ux/generate_theme.py"),
            "--seed",
            "#00696D",
            "--name",
            "Test",
            "--package",
            "com.example.theme",
            "--out",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    for name in ("Color.kt", "ColorScheme.kt", "color-tokens.json", "contrast-report.md", "preview.html"):
        assert (tmp_path / name).exists(), name
    tokens = json.loads((tmp_path / "color-tokens.json").read_text())
    assert len(tokens["schemes"]) == 6
    assert "96/96 pass" in result.stdout
