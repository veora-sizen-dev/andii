# Dual-platform implementation playbook — 0.19.0v

1. Inspect the project with `hybrid_project_tool.py inspect`.
2. Freeze versioned shared contracts and fixtures.
3. Implement shared logic only where platform semantics are equivalent.
4. Implement Android and iOS adapters behind the same contract.
5. Run common tests, Android checks, and iOS checks as separate evidence streams.
6. Produce separate signed artifacts and release metadata.
7. Use Maestro flows for cross-platform UI intent, but record each platform run independently.
8. Use fastlane or an equivalent lane runner only with external credentials and review gates.

The planner is intentionally advisory and read-only.
