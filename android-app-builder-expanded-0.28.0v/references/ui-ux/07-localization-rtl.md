# 07 · Localization, plurals and RTL

## Strings

- One default file per module (`feature/<name>/src/main/res/values/strings.xml`), feature-owned.
  Only `app_name` lives in the app module.
- Use `stringResource`/`pluralStringResource`; never concatenate translated fragments.
- Positional format specifiers only: `%1$s`, `%2$d` — translators reorder arguments. The static
  audit flags `%s`/`%d` (L10N001).
- Escape apostrophes (`\'`) and use `<xliff:g>` for values that must not be translated
  (`<xliff:g id="count">%1$d</xliff:g> messages`).

## Plurals

English has two forms; Arabic has six (`zero`, `one`, `two`, `few`, `many`, `other`). Threadline
ships all six:

```xml
<plurals name="inbox_unread_count">
    <item quantity="zero">لا رسائل غير مقروءة</item>
    <item quantity="one">رسالة واحدة غير مقروءة</item>
    <item quantity="two">رسالتان غير مقروءتين</item>
    <item quantity="few">%d رسائل غير مقروءة</item>
    <item quantity="many">%d رسالة غير مقروءة</item>
    <item quantity="other">%d رسالة غير مقروءة</item>
</plurals>
```

Use `pluralStringResource(R.plurals.x, count, count)`. Never `"$count unread"`.

## RTL

### Layout

- `android:supportsRtl="true"` in the manifest — without it the system keeps LTR even for Arabic.
- Use `start`/`end`: `padding(start = 16.dp)`, `Alignment.CenterStart`, `Arrangement.Start`,
  `TextAlign.Start`. The static audit fails on `left`/`right` (RTL001).
- Mirror automatically: Compose's `Row` follows `LocalLayoutDirection`.
- Directional icons: use `Icons.AutoMirrored.Filled.ArrowBack`, `Send`, `List`, etc. Threadline's
  back arrow is auto-mirrored.
- Do not mirror: clocks, media playback controls, brand logos, charts with time axes.

### Bidi text

An English sentence inside an Arabic (RTL) paragraph is reordered by the Unicode bidi algorithm:
the trailing "?" moves to the left edge (`?review the breakpoints`). That is correct bidi, but it
looks like a bug to users. For user-generated content, let each string pick its own direction:

```kotlin
// core/designsystem/components/ContentText.kt
BasicText(
    text = text,
    style = style.copy(textDirection = TextDirection.Content),
    maxLines = maxLines,
    overflow = overflow,
)
```

Material `Text` has no `textDirection` parameter; `ContentText` wraps `BasicText`. Use `Text` for
localized UI labels and `ContentText` for names, subjects, messages, comments.

Numbers inside Arabic text ("قبل ٢٦ دقيقة") are formatted by `DateUtils` with the locale's digits;
do not hard-code Western digits.

### Testing RTL

```kotlin
@Test @Config(qualifiers = "ar-rSA-ldrtl-w411dp-h891dp-xxhdpi")
fun arabicRtl() { capture("inbox_arabic_rtl", layoutDirection = LayoutDirection.Rtl, …) }
```

Two caveats learned in this cycle:

1. The Robolectric test host activity does not declare `supportsRtl`, so the locale qualifier
   alone does not flip Compose's layout direction. Wrap the content in
   `DeviceConfigurationOverride.Companion.LayoutDirection(LayoutDirection.Rtl)` — with the
   import alias `LayoutDirection as LayoutDirectionOverride`.
2. Assert mirroring by geometry, not by eye: in LTR the row's star button centre is in the right
   half of the root, in RTL in the left half (`InboxScreenTest` does exactly this).

### Pseudo-locales

Enable `pseudoLocalesEnabled = true` in the debug build type to catch truncation and hard-coded
strings. Run the screenshot suite with `en-XA`/`ar-XB` qualifiers for a cheap expansion test.

## Text expansion

German/Arabic strings are 30–100% longer than English. Layouts must wrap or ellipsize, not clip:

- `maxLines` + `TextOverflow.Ellipsis` on rows.
- No fixed widths around text; `Modifier.weight(1f)`.
- Buttons can grow vertically; avoid `height = 40.dp` on anything containing text.

## Locale-aware formatting

- Dates/times: `DateUtils.getRelativeTimeSpanString` (Threadline) or `java.time` with
  `DateTimeFormatter.ofLocalized…` (API 26+ / desugaring).
- Numbers/currency: `NumberFormat.getInstance(locale)`.
- Sorting: `Collator.getInstance(locale)` for names.

## Checklist

- [ ] `supportsRtl="true"`.
- [ ] No `left`/`right` in layouts (static audit).
- [ ] Auto-mirrored icons for directional actions.
- [ ] `ContentText` for user content.
- [ ] All six Arabic plural forms where counts appear.
- [ ] `values-ar` has every key of `values` (static audit L10N002).
- [ ] RTL screenshot recorded; star/back geometry assertions pass.
- [ ] 200% font scale + longest locale does not clip.
