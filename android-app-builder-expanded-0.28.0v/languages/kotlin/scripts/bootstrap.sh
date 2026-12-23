#!/usr/bin/env bash
# Bootstrap hints for Kotlin — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: Kotlin (Kotlin 2.0 (JDK 17+))"
echo "Package manager: Gradle (Kotlin DSL) / Maven"
echo "Lint: detekt (detekt.yml) | Format: ktlint (.editorconfig)"
echo "OS note: Android/KMP-JVM builds run on macOS/Linux/Windows with JDK 17+; iOS KMP targets need macOS."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
