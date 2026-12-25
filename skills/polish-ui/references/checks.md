# Verify a UI change

Choose checks that could disprove the fix. Record the viewport, state and actual result for
each material risk. A comparison is only meaningful with the same content and loaded fonts.

## Layout and interaction

- Start with the reported failure. Compare the narrow and wide layouts, then resize through
  the point where navigation, columns or controls change shape. On the web, try 320 CSS px
  for ordinary vertically scrolling content. Check that the host page uses a mobile viewport.
  Look for document overflow, clipped text, hidden
  controls and sticky elements covering focus. Also try enlarged text.
- Exercise the affected path with the supported inputs. Tab through it, activate the action,
  dismiss any overlay and check focus returns sensibly. Compare the resulting route or request
  with the original using a safe fixture. Avoid submitting live transactions for a visual check.
- Try a realistic stress case such as a long name, empty list, failed save or slow image.
  If a shared component changed, inspect another use. Run relevant project checks.
- Compare the changed themes and states with motion reduced. Verify the end state and feedback
  remain understandable. Check labels, reading order and control names in the accessibility tree
  when changing markup.

## Contrast

For web work targeting WCAG 2.2 AA, check normal text at 4.5:1 and large text at 3:1
(18 pt regular or 14 pt bold and above). Check required visual cues for controls, states and
meaningful graphics at 3:1 against adjacent colors. Decorative dividers need no such emphasis.
Measure the rendered colors after opacity and overlays. For a photograph or gradient, test the
weakest area behind the text in each crop. Add a stable backing or move the text if needed.
Verify that errors and selections remain recognizable without hue. These spot checks cannot
establish conformance for the whole page.

For opaque sRGB colors, run [contrast.py](../scripts/contrast.py) with the background first
and one or more foregrounds. From the skill folder, `python scripts/contrast.py fff 777 767676`
checks two grays on white. The script compares unrounded values. Use a rendered sample for
transparency, images and gradients. A source color pair alone cannot verify the rendered view.

## Language and direction

Use actual localized strings and the project's formatters. Keep the document or region language
accurate and inspect the rendered font, punctuation, wrapping and line height after fonts load.

- **Right-to-left layouts.** Set base direction on the appropriate container. Use logical
  start/end alignment and spacing. Mirror navigation arrows when their meaning reverses.
  Keep marks, media controls and literal objects intact. Isolate inserted names with `<bdi>`
  and known left-to-right IDs with `<bdi dir="ltr">` in HTML. Try a signed value next to
  punctuation and an item with both scripts. Check Arabic joining and diacritics without
  added tracking. Preserve the locale's number formatting.
- **Chinese, Japanese and Korean.** Check locale-appropriate glyphs and real font weights.
  Inspect line starts and ends for stranded punctuation. Test Korean word wrapping and a
  long unbroken identifier together. Avoid applying Latin capitalization or tracking rules
  to these strings. Keep the locale's punctuation and line-breaking conventions.
