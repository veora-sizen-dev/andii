# 1. SaaS Axis — 0.27.0v

Global SaaS backend guidance: multi-tenancy with tenant isolation keys and RBAC token claims (X-10), Stripe billing domain with webhook-driven entitlement projection (X-11), API versioning with >=90-day deprecation windows and i18n/RTL error catalogs (X-12), GDPR + Algeria Law 18-07 readiness (X-13), and backup/observability with PITR + restore drills (X-14). Supabase (CLI v3.8.0, Dec 2026) and Firebase (BoM 35.3.0) are recorded in SOURCES.md as evaluated backend options; neither is bundled.

Skills on this axis: A-01 product-brief-to-prd, B-01 api-contract-first-designer, B-07 auth-session-bridge, E-03 privacy-manifest-generator, F-04 backend-deploy-promoter, P-24-11 backend-for-frontend-composer, X-10..X-14.

Rules: tenant isolation is enforced server-side on every query (tid claim); billing truth lives in Stripe and is projected idempotently; secrets live only in server/CI custody — never in the skill package or mobile clients; legal readiness checks are engineering gates, not legal advice.
