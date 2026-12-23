---
name: release-notes-changelog
description: Use when cutting a release and needing consistent notes for stores and the repo changelog. Skill ID F-05 (Deployment & release). Integrates with: A-03 milestones, F-01 store lanes (metadata), package CHANGELOG.md convention.
---

# F-05 · release-notes-changelog

## Purpose

Generate store release notes and a changelog from commits/PRs per release train.

## Inputs / Outputs

**Inputs**
- `changes JSON (commits/PR titles) or changelog file, version, audience (store/internal)`

**Outputs**
- `release-notes.md (store-length aware), CHANGELOG entry fragment`

## Prerequisites

- Changes list; secrets/usernames sanitised

## Steps

1. Classify changes (feat/fix/docs/chore) from conventional prefixes
2. Filter internal-only for store audience
3. Enforce store length limits (Play full/description guidance, Apple notes)
4. Emit both artifacts; flag unclassified entries

Run it (from the package root):

```bash
python3 skills/deployment/release-notes-changelog/scripts/run.py --help
python3 skills/deployment/release-notes-changelog/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Both artifacts emitted; store notes within limits; unclassified listed.

## Failure modes

Empty changes -> BLOCKED. Over-limit store text -> NEEDS_WORK with trimmed suggestion lengths.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: A-03 milestones, F-01 store lanes (metadata), package CHANGELOG.md convention

## Example

6 commits -> Play notes 412 chars, changelog fragment with feat/fix sections.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_release_notes_changelog.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
