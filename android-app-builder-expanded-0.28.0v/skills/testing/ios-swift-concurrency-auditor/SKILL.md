---
name: ios-swift-concurrency-auditor
description: Use when auditing Swift Concurrency usage (actors, Sendable, @MainActor, strict checking). Skill ID X-05 (Testing). Integrates with: iOS arm of D-06/D-08 quality gates; complements B-03 SwiftUI scaffolder output.
---

# X-05 · ios-swift-concurrency-auditor

## Purpose

Audit Swift concurrency declarations for data-race risks: non-Sendable captures, missing @MainActor isolation, unstructured Task leaks.

## Inputs / Outputs

**Inputs**
- `units[{name,kind(actor|class|struct),sendable,main_actor,tasks[{unstructured,captured_non_sendable}]}]`

**Outputs**
- `concurrency-audit.json`

## Prerequisites

- Source inventory or module manifests; references/ios/README.md read. Live swiftc check needs macOS/Xcode.

## Steps

1. Validate units inventoried
2. Flag unstructured tasks capturing non-Sendable state
3. Flag mutable classes shared across actors without Sendable
4. Verdict from findings

Run it (from the package root):

```bash
python3 skills/testing/ios-swift-concurrency-auditor/scripts/run.py --help
python3 skills/testing/ios-swift-concurrency-auditor/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with zero race-risk findings.

## Failure modes

No units -> BLOCKED. Findings -> NEEDS_WORK naming each unit.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

iOS arm of D-06/D-08 quality gates; complements B-03 SwiftUI scaffolder output. Language/framework packs: languages/swift. Overlap check: No concurrency auditor existed; D-06 lint fixtures do not model isolation.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

JobsViewModel @MainActor with structured tasks -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_ios_swift_concurrency_auditor.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/ios/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
