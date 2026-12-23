# Migration from v2.1

1. Keep the v2.1 package root and use its root `SKILL.md` as the canonical workflow.
2. Add the new files from this package; do not move or replace original files.
3. Run the original validator, then `scripts/validate_expansion.py`.
4. Review registry policies and keep MCP empty until a connector is explicitly selected and approved.
5. Start with portable engines and manual fallbacks. Configure live OAuth/provider integrations only in a separate application backend with direct tests.
6. Re-run preservation, routing, security and delivery evaluations before enabling a plugin.
