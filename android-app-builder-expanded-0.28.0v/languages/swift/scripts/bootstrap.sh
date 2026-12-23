#!/usr/bin/env bash
# Bootstrap hints for Swift — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: Swift (Swift 6.0 (Xcode 16))"
echo "Package manager: SPM (Swift Package Manager)"
echo "Lint: SwiftLint (.swiftlint.yml) | Format: SwiftFormat (.swiftformat)"
echo "OS note: iOS builds require macOS + Xcode. Linux can run pure-Swift SPM probes only."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
