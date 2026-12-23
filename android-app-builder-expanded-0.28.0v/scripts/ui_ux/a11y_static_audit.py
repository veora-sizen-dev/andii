#!/usr/bin/env python3
"""Static accessibility / RTL / localization audit for native Android (Kotlin + Compose) projects.

This is the cheap, fast gate that runs before Robolectric, Roborazzi and the Accessibility
Test Framework: it catches the mistakes that are obvious in source (left/right padding,
unlabelled icon buttons, non-positional format strings, missing translations, hard-coded
colors) without needing a device or a build.

It is deliberately heuristic: every finding names the file and line so a human (or an agent)
can confirm it. Errors fail the run; warnings and infos are reported but do not.

Usage:
    python3 a11y_static_audit.py --root path/to/app [--format markdown|json]
        [--fail-on error|warning|never] [--out report.md]

Exit codes: 0 = no findings at or above the threshold, 1 = findings, 2 = usage error.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path

ANDROID_NS = "{http://schemas.android.com/apk/res/android}"

SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}


@dataclass
class Finding:
    rule: str
    severity: str
    file: str
    line: int
    message: str


# --- line-level rules -------------------------------------------------------------------

def _iter_source_files(root: Path):
    for pattern in ("**/*.kt", "**/*.kts"):
        for path in root.glob(pattern):
            parts = set(path.parts)
            if parts & {"build", ".gradle", "generated"}:
                continue
            yield path


def _padding_direction_findings(path: Path, text: str, findings: list[Finding]) -> None:
    patterns = [
        re.compile(r"\.padding\([^)\n]*\b(left|right)\s*="),
        re.compile(r"\.absolutePadding\("),
        re.compile(r"\boffset\(\s*(left|x)\s*="),
        re.compile(r"TextAlign\.(Left|Right)\b"),
        re.compile(r"\bAlignment\.(CenterLeft|CenterRight|TopLeft|TopRight|BottomLeft|BottomRight)\b"),
    ]
    for number, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("//") or line.strip().startswith("*"):
            continue
        for pattern in patterns:
            if pattern.search(line):
                findings.append(
                    Finding(
                        "RTL001",
                        "error",
                        str(path),
                        number,
                        "Directional API in a mirrorable layout; use start/end (padding(start=), "
                        "TextAlign.Start, Alignment.CenterStart) or absolute* only for intentionally "
                        "physical placement.",
                    )
                )
                break


def _icon_button_findings(path: Path, text: str, findings: list[Finding]) -> None:
    """Flag IconButtons whose Icon has no contentDescription (unlabelled button)."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if "IconButton(" not in line:
            continue
        depth = 0
        opened = False
        block: list[tuple[int, str]] = []
        for offset in range(index, min(index + 25, len(lines))):
            current = lines[offset]
            depth += current.count("{") - current.count("}")
            block.append((offset + 1, current))
            if "{" in current:
                opened = True
            if opened and depth <= 0:
                break
        block_text = "\n".join(item[1] for item in block)
        if "Icon(" not in block_text:
            continue
        if re.search(r"contentDescription\s*=\s*null", block_text):
            findings.append(
                Finding(
                    "A11Y001",
                    "error",
                    str(path),
                    index + 1,
                    "IconButton contains an Icon with contentDescription = null; TalkBack will "
                    "announce an unlabelled button. Use stringResource(R.string.…) or "
                    "Modifier.decorative() only if the button is merged into a labelled row.",
                )
            )


def _empty_description_findings(path: Path, text: str, findings: list[Finding]) -> None:
    for number, line in enumerate(text.splitlines(), start=1):
        if re.search(r'contentDescription\s*=\s*""', line):
            findings.append(
                Finding("A11Y002", "error", str(path), number,
                        "Empty contentDescription is announced as an empty label; use null for "
                        "decorative content or a real string.")
            )


def _clickable_size_findings(path: Path, text: str, findings: list[Finding]) -> None:
    if ".clickable" not in text:
        return
    has_guard = "minimumInteractiveComponentSize" in text or "sizeIn(min" in text
    for number, line in enumerate(text.splitlines(), start=1):
        if ".clickable" in line and not has_guard:
            findings.append(
                Finding("A11Y003", "warning", str(path), number,
                        "clickable() without minimumInteractiveComponentSize()/sizeIn(); verify the "
                        "touch target is at least 48x48dp (Material components already do this).")
            )
            break


def _theme_escape_findings(path: Path, text: str, findings: list[Finding]) -> None:
    in_theme = "/theme/" in path.as_posix()
    for number, line in enumerate(text.splitlines(), start=1):
        if re.search(r"Color\(0x[0-9A-Fa-f]{8}\)", line) and not in_theme:
            findings.append(
                Finding("THM001", "warning", str(path), number,
                        "Hard-coded color outside the theme package; add it to the generated "
                        "Color.kt or a semantic token instead.")
            )
        if re.search(r"fontSize\s*=\s*\d+(\.\d+)?\.sp", line) and not in_theme:
            findings.append(
                Finding("THM002", "warning", str(path), number,
                        "Hard-coded font size outside the theme package; use "
                        "MaterialTheme.typography.")
            )


# --- project-level rules ----------------------------------------------------------------

def _manifest_findings(root: Path, findings: list[Finding]) -> None:
    manifests = [p for p in root.glob("**/src/main/AndroidManifest.xml")]
    if not manifests:
        return
    for manifest in manifests:
        try:
            tree = ET.parse(manifest)
        except ET.ParseError as error:  # pragma: no cover - malformed fixture
            findings.append(Finding("RTL002", "error", str(manifest), 0, f"Unparseable manifest: {error}"))
            continue
        application = tree.getroot().find("application")
        if application is None:
            continue
        if application.get(f"{ANDROID_NS}supportsRtl") != "true":
            findings.append(
                Finding("RTL002", "error", str(manifest), 0,
                        'android:supportsRtl is not "true"; RTL locales will keep an LTR layout.')
            )


def _format_string_findings(root: Path, findings: list[Finding]) -> None:
    for strings in root.glob("**/src/main/res/values*/strings.xml"):
        try:
            tree = ET.parse(strings)
        except ET.ParseError:
            continue
        for element in tree.getroot().iter("string"):
            text = element.text or ""
            if re.search(r"%(?!\d+\$)[sd]", text):
                findings.append(
                    Finding("L10N001", "warning", str(strings), 0,
                            f'String "{element.get("name")}" uses a non-positional format '
                            "specifier; translators can reorder arguments. Use %1$s / %2$d.")
                )


def _missing_translations_findings(root: Path, findings: list[Finding]) -> None:
    for res in root.glob("**/src/main/res"):
        default = res / "values" / "strings.xml"
        if not default.exists():
            continue
        base = {e.get("name") for e in ET.parse(default).getroot().iter("string")}
        for locale in sorted(res.glob("values-*")):
            candidate = locale / "strings.xml"
            if not candidate.exists():
                continue
            translated = {e.get("name") for e in ET.parse(candidate).getroot().iter("string")}
            for missing in sorted(base - translated):
                findings.append(
                    Finding("L10N002", "warning", str(candidate), 0,
                            f'Missing translation for "{missing}" (falls back to the default '
                            "locale at runtime).")
                )


def audit(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for path in _iter_source_files(root):
        text = path.read_text(encoding="utf-8", errors="ignore")
        _padding_direction_findings(path, text, findings)
        _icon_button_findings(path, text, findings)
        _empty_description_findings(path, text, findings)
        _clickable_size_findings(path, text, findings)
        _theme_escape_findings(path, text, findings)
    _manifest_findings(root, findings)
    _format_string_findings(root, findings)
    _missing_translations_findings(root, findings)
    findings.sort(key=lambda f: (SEVERITY_ORDER.get(f.severity, 9), f.rule, f.file, f.line))
    return findings


def render_markdown(findings: list[Finding], root: Path) -> str:
    counts = {level: sum(1 for f in findings if f.severity == level) for level in SEVERITY_ORDER}
    lines = [
        "# UI/UX static audit",
        "",
        f"Root: `{root}`",
        "",
        f"Errors: {counts['error']} · Warnings: {counts['warning']} · Infos: {counts['info']}",
        "",
    ]
    if not findings:
        lines.append("No findings.")
        return "\n".join(lines) + "\n"
    lines += ["| Severity | Rule | Location | Message |", "|---|---|---|---|"]
    for finding in findings:
        location = f"{finding.file}:{finding.line}" if finding.line else finding.file
        message = finding.message.replace("|", "\\|")
        lines.append(f"| {finding.severity} | {finding.rule} | `{location}` | {message} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True, type=Path, help="Android project or module root")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--fail-on", choices=["error", "warning", "never"], default="error")
    parser.add_argument("--out", type=Path, help="Write the report to this file as well as stdout")
    args = parser.parse_args(argv)

    if not args.root.is_dir():
        parser.error(f"--root is not a directory: {args.root}")

    findings = audit(args.root)
    if args.format == "json":
        report = json.dumps(
            {"root": str(args.root), "findings": [asdict(f) for f in findings]}, indent=2
        ) + "\n"
    else:
        report = render_markdown(findings, args.root)

    sys.stdout.write(report)
    if args.out:
        args.out.write_text(report, encoding="utf-8")

    if args.fail_on == "never":
        return 0
    threshold = 0 if args.fail_on == "error" else 1
    worst = min((SEVERITY_ORDER[f.severity] for f in findings), default=99)
    return 1 if worst <= threshold else 0


if __name__ == "__main__":
    raise SystemExit(main())
