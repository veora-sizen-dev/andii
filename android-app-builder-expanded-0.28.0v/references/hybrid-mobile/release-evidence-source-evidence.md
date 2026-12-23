# Release-evidence source evidence — 0.20.0v

## Official sources reviewed

1. **Android Developers — Build and test your Android App Bundle**
   URL: https://developer.android.com/guide/app-bundle/test
   Retrieved: 2026-12-22
   Use: distinguishes local App Bundle/APK-set/device testing, CI build evidence, and Play Console testing. The gate therefore treats Gradle/build/test/artifact/store evidence as separate categories and does not infer store acceptance from a local build.

2. **Apple Developer — Distributing your app for beta testing and releases**
   URL: https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases
   Retrieved: 2026-12-22
   Use: distinguishes Xcode archive creation, validation, upload, TestFlight distribution, App Review, and App Store publication. The gate retains iOS archive/build/test/provenance evidence as separate records.

3. **GitHub Docs — Artifact attestations**
   URL: https://docs.github.com/en/actions/concepts/security/artifact-attestations
   Retrieved: 2026-12-22
   Use: records that attestations bind artifacts to repository/workflow/commit/environment provenance and may associate SBOMs, while explicitly warning that attestations do not guarantee artifact security. The gate records provenance separately and never upgrades it into a security or store-approval claim.

## GitHub repository and donor evidence

- Target repository: https://github.com/veora-sizen-dev/andii.git
  Verified main commit: `c085fa9ee6e363c6c9571d960b04a948d1d8339a`
  Verified 0.19 payload SHA-256: `03a825677874e36e8381133352143681ec156036c12c0290358c4cbbee7023ef`
  Use: authoritative input baseline and continuity history.

- Existing 0.19 hybrid source evidence: `references/hybrid-mobile/source-evidence.md`
  Use: preserves KMP/Compose Multiplatform, native adapter, Maestro, and fastlane boundaries without adding a second runtime.

- Existing 0.19 hybrid inspector: `scripts/hybrid_mobile/hybrid_project_tool.py`
  Use: receiving interface; the new gate consumes its ordered evidence plan but does not alter its read-only project inspection behavior.

- Existing CI template: `templates/hybrid-mobile/ci-evidence.yml`
  Use: receiving surface; the new `release-evidence-gate.yml` adds an explicit final report job after independent shared, Android, and iOS jobs.

## Donor decision register

| Component | Source | Decision | Reason |
|---|---|---|---|
| Separate platform evidence | 0.19 hybrid architecture and official Android/Apple docs | Keep and formalize | Existing invariant; now machine-checked |
| Artifact SHA-256 records | GitHub artifact-attestation guidance | Inject | Adds deterministic identity without claiming security |
| Attestation link fields | GitHub artifact-attestation guidance | Inject as optional evidence | Provenance is useful but must remain distinct from quality/security |
| Build/store workflow semantics | Android and Apple official docs | Keep as categories only | No SDK, signing, store, or provider dependency is introduced |
| New third-party runtime | Workspace donors | Discard | No demonstrated need; would increase compatibility and license risk |
