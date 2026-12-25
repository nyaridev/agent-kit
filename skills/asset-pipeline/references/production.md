# Making and checking

## Give each role a concrete brief

Translate the user's quality target into a short job description. Specify category, IDs and revision,
recipe version, visual anchors and exceptions, intended size, delivery format, tool versions, allowed
paths, pass counts, completion tests and a time or resource budget appropriate to the task. Mark estimates
as targets. A missed budget calls for a smaller experiment or a decision, never a hidden quality cut.

- **Coordinator.** Own the queue, shared recipe, output names and approval record. Give makers disjoint
  work areas. Include applicable project and command restrictions in each worker brief. Keep shared
  palettes, generators and camera presets read-only during a batch. Split by
  category or independent IDs and reserve capacity for review. Avoid parallel renders that exceed RAM or
  VRAM. Pass workers the latest brief and stop them at the current review boundary.
- **Maker.** Build a complete first version. Use the requested number of detail passes to refine the
  highest-impact differences. Prioritize silhouette and scale, then material and focal detail. Group
  concerns into the chosen count. Keep deliberate variation in the brief, avoid near-duplicates and
  preserve approved traits. Return editable source, export, matched views, settings or seed, measured
  limits and evidence of each pass. Do not self-approve.
- **QA.** Inspect the actual exported artifact independently against the references, rules and an
  approved neighboring asset when available. Run the requested review passes. With one pass, combine
  technical and visual review. With more, divide them by risk, such as import integrity, style fidelity
  and set consistency. Report ID, view or location, rule, expected versus observed, severity and the
  smallest correction. Leave edits to the maker. A failed requirement blocks delivery of that ID.

A detail pass changes or deliberately retains the work after inspection. A check pass tests the resulting
revision. Zero optional passes still requires a readable export and an honest account of verification.
After a repair, rerun affected checks and verify preserved traits. If the agreed attempts run out, report
the unresolved issue and offer a concrete choice. Never spin on an unchanged failure.

## Pick checks that can reveal a defect

| Output | Maker constraints to specify | QA evidence |
|---|---|---|
| Mesh | Real size, up axis, pivot, allowed triangle count, joins, bevels and silhouette at target distance | Reimport and measure bounds, triangle count and pivot. Check normals, intersections, unintended gaps and missing parts from multiple views. Test deformation when rigged. |
| Textured mesh | UV density, allowed overlaps, padding, map sizes, material slots and channel conventions | Compare the export lit and unlit. Check seams, flipped normals, missing maps, color space and mip bleed at game distance. |
| Tile or material | Repeat size, palette, value range, grain scale, channels and intended surface | Tile 2×2, inspect boundaries and repetition, then apply at intended scale under neutral and target lighting. |
| Sprite or pixel art | Canvas, occupied area, palette, outline, cluster size, frame anchors and transparency | Inspect 1× and integer zoom on light and dark. Check stray pixels, antialiasing, clipping, jitter and sheet metadata. |

For a tiny icon, a native-size comparison and palette check may cover most risks. For a hero prop, spend
effort on the back, close-up material response and true export round trip. Use comparable framing and
lighting across revisions. Preserve relative scale where it matters. Assemble grids from real outputs,
with stable labels outside the artwork. Inspect the finished grid for swapped labels, clipping and blur.

## Improve time to a passing result

Use this comparison when choosing between viable routes or tuning a bottleneck. For a proven
workflow that still meets the brief and budget, go straight to making and checking the output.

1. Pick one representative item from the current round. Keep subject, target size, required passes,
   acceptance tests and presentation constant. Compare viable routes in scratch using the same input.
   When the tool is fixed, vary the method within it.
2. Measure startup, build, detail, export, preview, review and rework. Compare intact outputs and count
   failures. Separate one-time setup from per-item cost. For repeated runs use a short sample and
   compare median wall time per passing asset, including failed attempts. Track peak memory if it limits
   concurrency. Choose the fastest route that passes all required checks.
3. Change one bottleneck at a time. Try one process per batch, shared lighting and materials, cached
   intermediates keyed by inputs, or cheap shape checks before expensive bakes. In a reused process
   reset per-item state and verify that no geometry, palette or output path leaked from the previous ID.
4. Check the winner on another scheduled subject if available. Keep the simpler route when the gain
   is noise. Record the settings, evidence, limitations and the reason to retest. Revisit when the next preview
   exposes a failure, quality changes or throughput drops. Stop tuning when the budget is met or gains
   disappear. Keep experiments isolated while a correction awaits user approval.

For example, if rims disappear at game distance, compare the export at the agreed camera distance.
If the bevel collapses under simplification, change that feature's minimum width or simplify elsewhere.
Add the same distance check to QA. A request to dent one particular rim stays with that asset.
