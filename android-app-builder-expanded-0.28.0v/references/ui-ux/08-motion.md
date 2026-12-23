# 08 · Motion

## Token set

`core/designsystem/theme/Motion.kt` mirrors the Material 3 duration/easing tokens:

| Token | ms | Typical use |
|---|---|---|
| `short1..4` | 50 / 100 / 150 / 200 | ripples, small fades, selection |
| `medium1..4` | 250 / 300 / 350 / 400 | expand/collapse, bottom sheets |
| `long1..4` | 450 / 500 / 550 / 600 | full-screen transitions |

Easings: `standard` (0.2, 0, 0, 1), `emphasized` (0.2, 0, 0, 1), `emphasizedDecelerate`
(0.05, 0.7, 0.1, 1), `emphasizedAccelerate` (0.3, 0, 0.8, 0.15).

```kotlin
val ThreadlineTheme.motion: MotionTokens
Modifier.animateContentSize(animationSpec = tween(ThreadlineTheme.motion.medium2, easing = ThreadlineTheme.motion.emphasized))
```

## Reduced motion

Respect the system setting ("Remove animations", animator duration scale 0):

```kotlin
@Composable
fun rememberReducedMotion(): Boolean = remember(context) {
    Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f
}
```

`MotionTokens.duration(ms)` returns 0 when reduced, so callers can pass it straight into `tween`.
Rules:

- Never animate something the user must wait for; animations decorate, they do not gate content.
- No infinite animations (spinners excepted) — they burn battery and fail idle detection in tests.
- Parallax/scale effects are decorative and must be off under reduced motion.

## Transitions

| Change | API |
|---|---|
| Content swap inside a screen | `Crossfade` / `AnimatedContent` with `medium2` |
| Show/hide a section | `AnimatedVisibility` (fade + expandVertically) |
| List item add/remove | `Modifier.animateItem()` on `LazyItemScope` |
| Size change | `Modifier.animateContentSize()` |
| Screen-to-screen | `NavDisplay` transitions (Navigation 3) |
| Shared element | `SharedTransitionLayout` + `Modifier.sharedElement` (Compose 1.7+) |

Navigation 3 defaults are fade/slide; override per app for brand motion but keep durations ≤ 400ms
and keep predictive back working (do not intercept back with custom animations).

## Predictive back

- `enableOnBackInvokedCallback="true"` in the manifest (Threadline sets it).
- Use `BackHandler` for in-screen back (compact detail) — it participates in predictive back.
- Do not override `onBackPressed()`; use `OnBackPressedDispatcher`.
- Test with the system "Predictive back animations" developer option on API 33+.

## Animating state, not events

Drive animations from state (`AnimatedVisibility(visible = state.showPanel)`), not from one-shot
events. A configuration change re-renders the state and the animation settles correctly; an event
animation can replay or get lost.

## Performance guardrails

- Animate `alpha`/`translation`/`scale`; layout-changing animations (`animateContentSize`) are
  fine for small regions, expensive inside `LazyColumn` items.
- Avoid animating `Color` on large surfaces every frame; crossfade between two layers instead.
- Keep `graphicsLayer` for transforms so the animation stays on the render thread.

## Testing motion

- Robolectric + Compose test: `composeRule.mainClock.autoAdvance = false`, advance frames with
  `mainClock.advanceTimeBy(...)`, assert intermediate states. Use sparingly — most tests should
  assert the settled state.
- Screenshot tests: animations must be finished before capture; `waitForIdle()` plus
  `mainClock.advanceTimeBy(duration)` or disable animations in the test theme.
- ATF checks require the settled tree; capturing mid-animation produces flaky findings.

## Checklist

- [ ] Durations/easings from `MotionTokens`, not magic numbers.
- [ ] Reduced motion honoured for every non-essential animation.
- [ ] No animation blocks content or input.
- [ ] Transitions ≤ 400ms; navigation transitions consistent across the app.
- [ ] Predictive back enabled and tested on API 33+.
