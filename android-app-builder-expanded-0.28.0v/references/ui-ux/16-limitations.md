# 16 · Limitations and known gaps

Honest boundaries of this pack and the reference app, so nobody mistakes documented guidance for
runtime-verified behavior.

## Environment

| Limitation | Consequence | Mitigation |
|---|---|---|
| No KVM/emulator in the build sandbox | No instrumented tests, no Macrobenchmark, no folding-posture simulation | Robolectric + Roborazzi + ATF cover semantics, layout and pixels; instrumented guidance is documented but not executed here |
| Robolectric offline jar is API 36 | Tests run on SDK 36 while the app targets 37 | `testOptions.targetSdk = 36` in library modules; re-check when Robolectric ships API 37 |
| Robolectric host activity lacks `supportsRtl` | Locale alone does not flip layout direction in tests | Explicit `DeviceConfigurationOverride.Companion.LayoutDirection(Rtl)` (doc 07) |
| Robolectric NATIVE graphics | Text metrics differ slightly from a device | Baselines are recorded on the same runtime; device screenshots remain a manual/nightly check |

## Libraries

| Limitation | Consequence |
|---|---|
| Navigation 3 is experimental | API may change between 1.x minors; the pack pins 1.2.2 and documents migration |
| Material 3 dynamic color has no contrast parameter | Contrast levels apply only to the brand schemes |
| Compose `Text` has no `textDirection` | `ContentText` wraps `BasicText`; minor duplication |
| Material Color Utilities ColorSpec 2025 adds roles | The generator emits the 2021 role set + 2025 surface containers; new roles need engine work |

## Tooling

| Limitation | Consequence |
|---|---|
| `a11y_static_audit.py` is heuristic | False positives/negatives possible; it complements, never replaces, ATF and TalkBack |
| Scaffolder emits a `List<String>` placeholder | Domain modelling is deliberately manual |
| Theme generator targets sRGB | No Display P3 output |
| No Gradle plugin packaging | Tools are CLI scripts invoked by agents/CI, not a plugin |

## Coverage

- **Not covered:** camera, media playback, maps, WebView interop, widgets, Wear OS/TV/XR surfaces,
  Compose Multiplatform, KMP UI sharing, motion design tools, brand illustration.
- **Lightly covered:** folding postures (documented, not executed), predictive back (enabled and
  documented, not visually verified), baseline profiles (guidance only).
- **Out of date risk:** version numbers move fast; every doc states the version it was verified
  against. Re-run the reference app against the latest BOM before trusting a number.

## What would close the gaps

1. A machine with KVM (or a device farm) → instrumented tests, Macrobenchmark, folding.
2. A CI runner with network → Robolectric jar download, dependency updates, nightly matrix.
3. A product to apply the pack to → real domain models instead of the inbox sample.
