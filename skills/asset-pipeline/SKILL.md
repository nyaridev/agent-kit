---
name: asset-pipeline
description: Choose tools and design, tune or run a repeatable workflow for consistent 3D models, textured props, materials or pixel art. Use for asset pipeline recommendations, reference-driven sets, category previews and batch production.
---

# Asset pipeline

Use $ARGUMENTS as the brief. For advice alone, recommend a route and explain the tradeoff. For a
workflow design, include the recipe and review plan. Skip production and its intake in both cases.
For production, coordinate the work in the main chat. Keep one current recipe per set, with category
differences clearly marked. On resume, read the last decisions and continue from the first unresolved step.

## Inspect and ask

Open the supplied references, captions and relevant project examples first. Check target import settings,
existing generators and export conventions. Reuse a verified workflow while its tools, settings and
requirements still match. When choosing a route or resolving a capability gap, read
[Tool selection](references/tools.md). Research only questions that could change the decision.
For production, probe critical uncertainties that remain. Honor requests to skip tests and label
unverified assumptions. Respect a named tool. If it can't do a required step, explain the gap and
propose the smallest workable addition.

**Choose a default for each distinct need.** Tell the user which tool handles each stage and why it
fits their brief. When there is a real tradeoff, show the recommended route first alongside the best
alternative and what would change the choice. Distinguish measured results from judgment. If the user
delegated tool selection, proceed with the recommendation once the other choices are settled.

Then show a **question table in the main chat**. Fill in known answers, give specific recommendations
where possible and make the unanswered choices easy to reply to together. Adapt these rows to the job.

| Decision | Question | Example answer |
|---|---|---|
| Deliverable | What are we making, where will it be seen, and which source files and exports should go where? | Game props with painted textures, editable sources and GLB |
| Tools | Does the recommended route fit your existing tools or export requirements? | Sculta for repeated parts, Blender for a shared texture atlas and rig |
| Subjects | Which categories, examples, exclusions and counts? How should batches mix them? | 60 tools and 40 containers, mixed proportionally |
| Look | Which references or descriptions guide each feature? What must stay fixed or vary? | Shape from A, palette from B, no lettering |
| Quality | What size, complexity and technical limits matter at the intended viewing distance? | 2,000 triangles, one 256 px map, base pivot |
| Workers | May I split reference study, making and independent QA among workers? How many may run at once across all roles? | Two at once, or zero for solo |
| Detail | How many maker refinement passes per asset after the first build? | Two, form then finish |
| Checks | How many model or art review passes per asset? | Two, technical then visual |
| Previews | How many rounds and items per category? Do they count toward the order? | Two rounds, eight per review across two categories, included |
| Delivery | How many per production grid? | Nine in a 3×3 grid |

Use the agreed preview plan. By default, propose two rounds of up to four per category, included
in the order. Show counts per round and in total. Get agreement before exceeding a local sample limit.
Suggest pass counts appropriate to complexity. Resolve material gaps before making assets.
Never infer delegation permission from the example. With consent, use a separate reference worker first,
then split creation and review across the approved workers. Count every active role against the lower
of the user's cap and runtime capacity. Reuse workers within their authorization. With one slot, serialize
roles. If delegation is declined or unavailable, explain this and keep the roles separate in a solo review.

## Establish the recipe

Give the reference worker the supplied material, captions, target size, categories and priorities. Have it
invoke **`learn-art-style`** when available and return notes before making begins. If the companion skill
is absent, have the worker inspect each source and return evidence by source ID, shared traits, category
exceptions, uncertainties, construction rules and matching visual tests. Use the same handoff when solo.
Without references, derive provisional checks from the brief and calibrate them on the previews.

Summarize the chosen route and style for the user. Resolve conflicting directions before building.
Use [Making and checking](references/production.md) to assign work and check the actual exports.
Benchmark alternatives only when choosing between viable routes or tuning performance.
Keep reusable settings, commands, style rules and regression checks in the project's agreed workflow
location, or return them in chat if no writing is requested. Keep experiments and pending changes
separate from accepted rules.

## Calibrate across categories

1. **Build the current round.** Follow the agreed count for each category. Cap it at the category's
   remaining quantity and skip completed categories. Never make extras to fill a grid. Choose distinct
   subjects covering typical and difficult cases. Finish all requested maps, sources, exports and checks.
2. **Review together.** Wait for every category in this round to finish. Show labeled grids in the
   main chat (2×2 for four), with comparable reference views and links to the outputs. Ask which categories
   are approved and which IDs need changes. Stop here. Silence, QA success and partial approval leave
   the remaining categories pending.
3. **Handle tweaks.** Freeze all unaffected work. Clarify an ambiguous mark or conflicting instruction
   before changing the scope. Run only the maker and checks needed for the flagged category and IDs.
   Keep the same ID and preserve earlier files and views. Keep personal touches local to that ID.
   Diagnose defects. If one could recur, try a candidate recipe change and a check that catches it.
   Verify the repair and preserved traits. Show before and after, explain the scope and wait for
   approval of the revision before adopting any reusable fix for the affected category.
4. **Advance together.** Wait for every category in this round to be approved. If another round is
   agreed and subjects remain, test the recipe on new subjects and repeat the joint review.
   Count each included preview ID once toward its category total, even after repairs.

## Continue in batches

After all preview approvals, report how many unique assets remain per category and in total.
If work remains or the run is open-ended, ask whether to stop, produce a fixed quantity or keep going
until stopped. Confirm the batch size, category mix and whether to pause after each grid or continue
automatically. Offer a mix proportional to remaining counts if none was specified. An explicit choice
with the final approvals is sufficient.

- Dispatch only the current batch. Show the actual results inline in the main chat after each batch,
  normally nine labeled items in a 3×3 grid. Include file links, counts and any failures. Use a smaller
  final grid for a remainder. A revision keeps its ID and never consumes another place in the total.
- For both a fixed order and continuous work, pause new dispatch on feedback or a failed check. Isolate
  affected IDs, preserve the originals and repair against a **candidate** change. Show the corrected
  assets and ask for approval. Keep the standing recipe, generator defaults and QA rules unchanged until
  the user approves the corrected versions. Then apply only the proven, reusable part and rerun its test.
  Keep a one-off preference local. Never regenerate unrelated approved assets without a request.
- Check for stop or change requests before every dispatch. Stop at the agreed count, a requested pause,
  an unresolved defect, exhausted resources or the session limit. Continuous work runs in finite batches
  while the session supports it. Leave a resumable checkpoint before yielding.
- Track the round or batch, category, stable ID, revision, recipe version, outputs, pass results, approval,
  pending corrections, counts and next action. Reconcile this record with actual files on resume.
  A stale approval cannot cover a newer revision.
