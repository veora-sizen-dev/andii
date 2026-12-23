#!/usr/bin/env bash
# Bootstrap hints for Dart — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: Dart (Dart 3.5 (Flutter 3.24+))"
echo "Package manager: pub"
echo "Lint: dart analyze (analysis_options.yaml) | Format: dart format"
echo "OS note: Android builds on macOS/Linux/Windows; iOS builds require macOS + Xcode."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
