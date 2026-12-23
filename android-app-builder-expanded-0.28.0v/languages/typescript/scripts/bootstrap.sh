#!/usr/bin/env bash
# Bootstrap hints for TypeScript / JavaScript — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: TypeScript / JavaScript (TypeScript 5.x (Node 20+))"
echo "Package manager: npm/pnpm (pin one per repo)"
echo "Lint: ESLint (flat config) | Format: Prettier"
echo "OS note: All OSes for web/RN-JS; native iOS builds (RN/Capacitor) require macOS + Xcode."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
