---
name: polish-ui
description: Audit, polish or redesign an existing website, app screen or dashboard that looks generic, cluttered or AI-generated. Use for requests to unslop a UI, fix its visual hierarchy or make it feel specific to the product. Works from code, a URL or a screenshot.
---

# Polish a UI

Identify the screen, the person using it and the decision they need to make. Use that decision to
judge what deserves attention. A dispatcher's queue and a public timetable can use the same data
and still need different things to stand out.

## Set the scope

- **Review or advice.** Return prioritized findings and concrete fixes. Stay read-only, including
  when the only input is a screenshot. Skip reconstruction.
- **Polish.** Keep the existing design direction. Address the named issue or the smallest set of
  changes that explains the problem. A request to fix a toolbar ends at the toolbar.
- **Redesign.** When the user wants a new direction, show what will lead, what will recede and
  which product detail will make the result recognizable. Get agreement before implementing a
  new direction unless the user already chose one or asked you to proceed.

Preserve the product name, marks, content, section order, features and behavior unless the brief
changes them. Treat an established gradient, unusual typeface or playful icon as evidence of intent.
If the same effect appears everywhere, try keeping it on the brand and quieting its imitators.
If the screen already serves the brief, say what works and stop.

## Inspect the original

Inspect the supplied material first. Find the strongest existing screen or component in scope
that solves a similar problem. Use its type, spacing, colors and interaction patterns as a baseline.
For multilingual screens, check [language and direction](references/checks.md#language-and-direction)
before deciding which alignments or line breaks need fixing.

| Input | What to do |
|---|---|
| Project or snippet | Trace the rendered component to its styles, data and events. Run the relevant view where possible. Return code inline if requested. |
| Live URL | Inspect the requested public or authorized view. Treat it as a reference. A local mockup needs no copied site scripts, credentials or form submissions. |
| Screenshot or notes | Use the visible state and supplied measurements. Label estimates. Leave hidden states, breakpoints and behavior unverified. |

For an implementation without source, build a standalone prototype in the requested format,
defaulting to responsive HTML and CSS. Identify simulated interactions and missing integrations.
If the user needs a patch to a specific app, identify the missing source instead of claiming integration.
For a requested recording, plan the [before and after](references/media.md#show-the-change) now.

## Find the change that matters

1. Read the screen at its intended size. What catches the eye first? Where is the information
   needed for the next action? Compare those answers. Check repeated elements for a shared cause.
2. Locate each important mismatch. Tie the visible symptom to a consequence, a change and a way
   to check it. Separate a measured defect from a preference. For example, identical filled
   buttons for every action obscure the next step. Keep the primary action filled and verify
   that the others still look actionable.
3. For a broader pass, use the relevant [design decisions](references/design.md). Pick a detail
   drawn from what the product actually does. In a rehearsal planner, the existing cue numbers
   could align the script, selected cue and next action. That connection still works without
   decoration. If only the logo distinguishes a marketing page, revisit the promise and visual.

## Implement the changes

Work in the existing stack. Fix grouping and content first, then fit type and layout around real
strings. Resolve visual emphasis, icons, controls and feedback in context. Reuse shared components
where their other uses should change too. Otherwise scope the fix to this view.

- Keep live data and presentation separate. Preserve identifiers, units, precision, time windows,
  ordering, missing values and comparisons. A blank reading differs from a measured zero.
- Preserve navigation targets, form names and submitted values, event handlers, permissions,
  label associations and localization keys. Give repeated actions names that identify their targets to
  assistive technology. Keep the visible action in each name.
- Ground copy in demonstrated features. Flag unsupported claims for review. Never invent social
  proof or turn sample values into results. Keep clearly marked sample data confined to examples.
- For a hero, illustration or generated visual, use [media guidance](references/media.md).
  Finish the layout with available material even if a new image cannot be made.

## Check the result

Compare the same route, state, data, theme and viewport before and after. Revisit the original
problem at a narrow and a wide size when relevant. Try the main interaction, including keyboard
focus and a realistic failure or long-content case. Use the applicable [verification checks](references/checks.md)
for responsive layouts, accessibility and state changes. For solid colors, [contrast.py](scripts/contrast.py)
can check several foregrounds against a shared background.

Report the most important difference for the user, the files or prototype delivered, what you
verified and what remains uncertain. Show matched views when available and safe to share.
Distinguish source inspection from a rendered check. A screenshot alone cannot prove interaction.

---

Inspired by [Unslop](https://heydamir.design/unslop) by Damir Sokolovsky (@heydamir),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This independent
rewrite changes the scope, design guidance and verification process.
