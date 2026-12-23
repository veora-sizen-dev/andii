# UI/UX evaluation suite

`cases.json` defines ten behavioral cases that exercise the Frontend & UI/UX domain end to end.
They are written so an agent (or a human) can be scored on artifacts and commands, not on prose.

## How to run

1. Give the agent one `prompt` at a time, with the skill installed and a scratch project.
2. Collect the `artifacts`; missing artifact = case failed.
3. Run each `checks` item; record pass/fail with the command output.
4. Score = passed checks / total checks. Target ≥ 0.9 per case and 10/10 cases for a release.

## Reproducing the reference cases locally

| Case | Command |
|---|---|
| UX-001, UX-010 | `python3 -m pytest tests/test_material_color.py -q` |
| UX-002 | `python3 scripts/ui_ux/scaffold_screen.py --help`, then generate into a project copy and build |
| UX-003, UX-005, UX-007, UX-008 | `gradle :feature:inbox:testDebugUnitTest :app:testDebugUnitTest -Probolectric.dependency.dir=<jars>` |
| UX-004, UX-006 | `gradle :feature:inbox:verifyRoborazziDebug -Probolectric.dependency.dir=<jars>` |
| UX-009 | `python3 scripts/ui_ux/a11y_static_audit.py --root assets/ui-ux/reference-app --fail-on error` |

The `reference` field points at the shipped artifact that satisfies the case, so a reviewer can
diff an agent's output against a known-good implementation.
