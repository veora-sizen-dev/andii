---
name: release
description: Prepare a verified plugin and portable skill release. Use only after quality, security and preservation gates pass.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# release

Run `engines/packager.py`, inspect the manifest and archive, and report exact evidence. Do not claim APK/AAB, deployment or marketplace success without direct target evidence.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
