---
name: learn-art-style
description: Learn a visual style from websites, app and game GUIs, screenshots, artwork, 3D models, textures, shaders, pixel art, layouts, motion or other visual references. Use to explain what makes a look consistent, match it in new work or review a design against examples.
---

# Learn a visual style

Use $ARGUMENTS to identify what the user wants to carry over, where it will appear and what must stay
unchanged. Study just the requested features. A typography question may need only a type rule and a check.
Skip this workflow for unrelated implementation or debugging.

Return practical guidance that a creator and a reviewer can use independently. When working for a
coordinator, return notes to it. Leave production files, accepted rules and approval decisions with the caller.

## Read the evidence

1. Inspect each supplied reference in its available form. Read every caption and annotation. Give each source
   a short ID and respect its role and exclusions, such as layout from A and illustrations from B.
   If only notes or measurements are available, credit them and give checks that work on the new piece
   alone. Make any comparison with missing originals conditional on access. Report inaccessible sources
   and what remains uncertain. Never imply you inspected a file, page or interaction you couldn't access.
2. Compare like views at the intended size or viewing distance, then zoom in for technique. Record conditions
   that affect the comparison, such as viewport, state, lighting or timestamp. Separate the design from its
   presentation. A cropped preview may hide margins, and a color transform can obscure the original palette.
3. Compare subjects, repeated elements or states. Look for what stays fixed, what varies by role or context
   and what belongs to one example. Mark a single example as limited evidence. If references conflict, use the
   user's stated priorities, separate distinct families or ask which feature should win. Avoid averaging
   incompatible styles. A new picture with unclear feedback warrants a focused question.
4. Describe observable relationships. Measure ratios against a named dimension and sample colors only from
   trustworthy pixels. Label estimates, specify the view and distinguish a measured range from a suggested
   tolerance. Only call something required when the brief or approved examples support it.

## Find the relationships that define the look

For any medium, ask which change would make the result feel out of place. Follow only the relevant questions.

- **Attention.** What reads first, second and last? How do contrast, scale, placement, detail or motion lead the eye?
- **Structure.** What aligns or repeats? Compare proportions, spacing, negative space, grouping, density and crop.
- **Form and type.** Which silhouettes, corners, strokes, letterforms and size or weight relationships recur?
- **Color and depth.** Which roles get the strongest values or accents? How do edges, overlap, light and surface
  detail separate layers or suggest volume?
- **Change.** What stays anchored as content, size, state, viewpoint or time changes? What changes with it?

Use the relevant sections of [Visual checks by medium](references/visual-checks.md) for websites and GUIs,
graphic design, print, charts, illustration, photography, 3D, environments, materials, textures, shaders,
post-processing, pixel art, animation and effects. Combine sections for mixed work. For a medium outside
the list, identify what a creator could adjust and compare variations when available.

When transferring a look between media, map each trait to its purpose in the destination. For example,
a single bright focal spot in a painting could become the selected tool in a muted toolbar. Label that
mapping as a proposal. Check the destination still works at its intended size and in its actual context.

## Return a usable guide

Lead with the few traits that matter most. For each, connect evidence to a practical choice and a check
that would catch a specific mistake. Use the same rule IDs for production and review.

| ID and scope | Evidence and certainty | Maker instruction | Review test |
|---|---|---|---|
| P1, small icons | A and C, native 32 px, measured | Keep a one-pixel dark outer edge except along the lit top | At 1× compare the bottom contour with A. At 8× check for doubled pixels along straight edges |
| U1, article pages | D and E, observed at two widths | Align the headline with the text column and let the photo extend beyond it | Compare both widths. The headline should follow the text when the photo reaches the screen edge |

These rows illustrate the format. Derive the actual values from the user's material. Include allowed variation,
one likely failure, the views needed for a side-by-side check and unresolved choices that could affect the result.
Separate direct requests, observed patterns and provisional interpretations. Keep distinctive subject details
out of shared rules. Guide original work without reusing reference files as deliverables.

Test the guide mentally on a different requested subject. If references permit, reserve one as a cross-check,
then report any exceptions it reveals. When reviewing revisions, return the smallest proposed change with its
evidence, affected categories and a regression check. Preserve everything the user already approved.
