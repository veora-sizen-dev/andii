#!/usr/bin/env bash
# Bootstrap hints for C# (.NET MAUI, optional/deferred) — prints install guidance; pass --install to attempt user-local installs (never system-wide silent installs).
set -u
echo "Language pack: C# (.NET MAUI, optional/deferred) (C# 12 / .NET 8)"
echo "Package manager: NuGet / dotnet CLI"
echo "Lint: dotnet format + StyleCop/analyzers (Directory.Build.props) | Format: dotnet format"
echo "OS note: Android builds on macOS/Linux/Windows; iOS MAUI builds require macOS + Xcode."
if [ "${1:-}" = "--install" ]; then
  echo "Refusing silent SDK installs in this pack. Follow official install docs for your OS, then run verify-env."
  echo "iOS note: macOS + Xcode required for Apple targets."
else
  echo "Dry-run only. Re-run with --install after reading official docs (this script never bundles compilers/SDKs/IDEs)."
fi
