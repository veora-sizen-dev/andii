---
name: ios-swiftui-module-scaffolder
description: Use when creating iOS feature code (SwiftUI, SPM modules, MV boundaries) as the counterpart to Android scaffolders. Skill ID B-03 (Architecture & contracts). Integrates with: E8 hybrid-mobile (native adapter layer); counterpart to E1 scaffold_screen.py; feeds D-02, H-01.
---

# B-03 · ios-swiftui-module-scaffolder

## Purpose

Scaffold SwiftUI feature modules as Swift Package Manager packages with previews and tests.

## Inputs / Outputs

**Inputs**
- `module spec JSON: module name, features, dependencies`

**Outputs**
- `SPM Package.swift, Sources/<Module>/... SwiftUI views + view models, Tests/, README`

## Prerequisites

- Target dir empty or --force; Xcode NOT required for scaffold generation

## Steps

1. Validate spec names (Swift-valid identifiers)
2. Emit Package.swift with platform iOS 17+, library target + test target
3. Generate AppFeature view + ViewModel + Preview + XCTest skeleton per feature
4. Emit module manifest for B-05/H-01

Run it (from the package root):

```bash
python3 skills/architecture/ios-swiftui-module-scaffolder/scripts/run.py --help
python3 skills/architecture/ios-swiftui-module-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Package.swift parses as text with both targets; every feature has view+model+preview+test stub.

## Failure modes

Invalid Swift identifier -> BLOCKED naming it. Non-empty target without --force -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E8 hybrid-mobile (native adapter layer); counterpart to E1 scaffold_screen.py; feeds D-02, H-01

## Example

Spec: module 'Orders', features [List, Detail]. Output: Package.swift + 8 Swift files.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_ios_swiftui_module_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
