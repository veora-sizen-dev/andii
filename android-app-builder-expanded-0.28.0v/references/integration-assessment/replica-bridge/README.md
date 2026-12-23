# GitHub Replica design/prototype bridge

This is an isolated, metadata-only bridge for GitHub Replica. It consumes a neutral prototype/design-contract JSON export and produces review metadata that maps Replica design concepts to the existing Jetpack Compose design system. It does **not** consume Replica source code, execute web prototype code, generate Kotlin, copy web assets, install npm packages, connect to Hub, or modify Android files.

## Upstream identity and pin

- Repository: <https://github.com/github/replica>
- Reviewed stable reference: `hub-v2.0.0` at `4ad02d08c816e849adcab04ab3957c9c36fb9af0`
- Observed branch head used for current documentation review: `5b13e88f1a620ad033befc28eedf104a35334544`
- License: MIT for Replica code; bundled Mona Sans, Mona Sans Mono, and Hubot Sans fonts are SIL Open Font License 1.1. Preserve `LICENSE`, `NOTICE.md`, copyright notices, and reserved font-name obligations if any upstream asset is ever redistributed. This package does not vendor those assets.

## Host compatibility and fallbacks

Local Replica prototyping is documented for the GitHub Copilot app with Git, Node.js/npm, Bash, curl, tar, and `lsof` on macOS/Linux or native Windows equivalents. The canvas runs on macOS, Linux, and Windows with Windows startup/policy limitations. Hub is optional and requires operator-managed PostgreSQL, authentication, artifact storage, a GitHub App, and a container deployment.

The bridge does not require any of those runtimes. Its native integration is intentionally unavailable by default. The fallback is to supply a neutral JSON export, a reviewed design-contract note, or a user-provided screenshot/reference manifest. Descriptive upstream commands may be shown to a human operator but are never executed by this bridge:

```sh
curl -fLSs https://raw.githubusercontent.com/github/replica/main/scripts/install-starter.sh -o install-starter.sh
less install-starter.sh
bash install-starter.sh --list
bash install-starter.sh --starter minimal my-prototype
npm ci
```

Do not turn the above into an automatic installer. Replica's README states that local prototypes can run without Hub, while publishing Builds and saved reviews require a configured Hub. The optional GitHub build action produces prototype artifacts/screenshots for Hub import; it is not an Android build action.

## Bridge workflow

1. Obtain or author a neutral `replica-prototype-contract.json` from a reviewed prototype/design review. Keep external URLs as references and use synthetic data.
2. Read `replica-to-compose-contract.json` before mapping. Existing Compose tokens, components, navigation contracts, accessibility rules, and screenshot baselines have precedence.
3. Run the dependency-free extractor only on the JSON contract:

   ```sh
   python3 scripts/replica_bridge/extract_design_contract.py \
     --input references/integration-assessment/replica-bridge/fixtures/replica-prototype-contract.json \
     --output /tmp/replica-compose-review.json
   ```

4. Review mapped colors, typography, spacing, sizing, component variants, navigation, interaction states, responsive hints, accessibility annotations, and screenshot references.
5. Treat `review-required` items as blockers for implementation promotion. The bridge emits metadata only and does not write Kotlin, Gradle, resources, or Compose assets.
6. Disable the bridge with `--disabled` or by excluding the bridge directory; existing Android App Builder behavior remains complete.

## Translation principles

- Replica color roles map to existing Material 3 semantic roles, not hard-coded hex values.
- Replica typography maps to `MaterialTheme.typography`; no feature-level `sp` values are invented.
- Replica spacing/sizing maps to `ThreadlineTheme.spacing` and documented 48dp touch-target rules.
- Known components map to existing Material/Threadline components behind named review wrappers. Wrappers are contracts, not generated implementations.
- Unknown components, tokens, breakpoints, and state semantics remain review items.
- Replica navigation and responsive behavior are advisory inputs to the existing Navigation 3 and WindowSizeClass/adaptive contracts.
- Accessibility annotations are required before promotion; screenshots remain references and are not copied automatically.

## Independence and maintenance

The bridge is separately identifiable, updateable, and disableable. Update the pinned upstream commit and contract version only through manual review of source tree, release state, license/NOTICE, host requirements, security posture, and mapping regressions. The bridge has no Gradle dependency, no MCP registration, no cloud endpoint, and no implicit Copilot/Hub integration.
