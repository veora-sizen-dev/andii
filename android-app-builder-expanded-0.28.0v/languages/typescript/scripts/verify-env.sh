#!/usr/bin/env bash
# Wrapper: python3 is the portable path (macOS/Linux/Windows).
exec python3 "$(dirname "$0")/verify-env.py" "$@"
