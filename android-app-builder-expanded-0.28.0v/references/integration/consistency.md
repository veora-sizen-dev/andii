# Cross-Stack Consistency

Single sources of truth — every stack consumes, none redefines:
- **Design tokens:** generated from the ui-ux token pipeline (E1 `generate_theme.py` outputs);
  Flutter/RN/MAUI/Capacitor consume exported JSON tokens, verified by D-05 snapshots.
- **API schema/versioning:** B-01 OpenAPI is authoritative; C-03 generates per-stack clients;
  breaking changes bump major + dual-publish window (E3 ch.11).
- **Error model:** RFC 9457 `application/problem+json` everywhere (E3); mobile decoders map to one shared error enum per stack.
- **Analytics events:** G-01 taxonomy JSON is authoritative; PII blocklist enforced before release.
- **Feature flags:** G-02 registry (keys/types/defaults); kill switches default OFF on every platform.
- **Localization:** one string catalogue per locale family with platform adapters (Android resources,
  iOS xcstrings, Flutter ARB, RN i18n JSON, MAUI .resx) generated/checked in CI; RTL verified (E1 a11y/RTL audit).
