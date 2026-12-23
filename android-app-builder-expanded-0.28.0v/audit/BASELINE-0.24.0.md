# 1. Baseline Audit — 0.23.0v → 0.24.0v (Phase 0, performed before changes)

## 1.1 Existing capabilities (verified present)
- 49 skills (A–H, E1–E14, B-06 consolidated) under `skills/`; each with `scripts/run.py` (49/49).
- Root `SKILL.md` router (192 lines at 0.23 baseline); assets, templates, evals, fixtures intact.
- Baseline hash manifest: 4,296 files (`/home/ubuntu/work/build024/baseline-023-hashes.json`, session-local).

## 1.2 Gaps per framework/language
- Frameworks: no Flutter, React Native, MAUI, Capacitor modules; iOS UIKit/Obj-C legacy and
  Android Views legacy undocumented as modules; KMP/CMP only implicit.
- Integration: no decision matrix, interop contracts, shared-code rules, compatibility matrix,
  or machine-readable dependency map.
- Languages: no `languages/` directory; no pinned manifests, lint configs, verify-env scripts, or probes.

## 1.3 Overlaps
- 0.23 skills index/test references clean; no duplicate skills found. B-04 consolidation already applied in 0.23.

## 1.4 Broken references (3, root SKILL.md only)
1. Bare `convention-plugins/` → fixed to `assets/ui-ux/templates/convention-plugins/` (exists).
2. Bare `evidence/runtime-assessment-2026-12-12.md` → fixed to
   `references/android-hybrid-inference/evidence/runtime-assessment-2026-12-12.md` (exists).
3. Bare `scripts/run.py` wording → clarified as per-skill `skills/<category>/<name>/scripts/run.py` (49 exist).
All other bare filenames in SKILL.md resolve inside their owning skill folders (verified by name lookup).
