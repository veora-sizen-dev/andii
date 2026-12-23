#!/usr/bin/env bash
# Bootstrap hints for Objective-C (maintenance) — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: Objective-C (maintenance) (Obj-C (ARC) via Xcode 16 clang)"
echo "Package manager: SPM binary / CocoaPods (pinned, legacy only)"
echo "Lint: clang-format (.clang-format) | Format: clang-format"
echo "OS note: macOS + Xcode only. On Linux/Windows this pack verifies as unavailable (honest FAIL with reason)."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
