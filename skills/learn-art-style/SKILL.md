---
name: learn-art-style
description: Study supplied images, meshes, textures or pixel art and extract reusable style rules, examples and visual checks for artists and reviewers. Use for reference analysis or matching an asset set to a look.
---

# Learn an art style

Analyze the references in $ARGUMENTS and return a short guide a maker and a reviewer can use independently.
When working for a coordinator, return notes to it. Leave production files, accepted rules and approval decisions
with the caller. Learning here means deriving a recipe from visible evidence.

## Read the evidence

1. Open each supplied reference and read every caption and annotation. Give each a short ID. Identify what the
   user wants from it, such as the proportions from A and the painted finish from B. Respect exclusions.
   Report missing or unreadable sources and what remains uncertain. Never imply you inspected a file you couldn't open.
2. Compare like views and sizes. Inspect at the intended display size for readability and zoom in for technique.
   For a mesh, measure the geometry and examine front, side and three-quarter views when possible. Compare
   unlit and lit views to separate painted shading from lights. A screenshot alone can't establish topology,
   exact physical dimensions or the original palette under a color transform.
3. Compare several subjects. Look for what stays fixed across categories, what varies within one, and what
   belongs to only one object. Mark a single example as limited evidence. If references conflict, use the
   user's stated priorities, separate distinct families or ask which feature should win. Avoid averaging
   incompatible styles. A new picture with unclear feedback warrants a focused question.
4. Describe observable relationships. Measure ratios against a named dimension and sample colors only from
   trustworthy pixels. Label estimates, specify the view and distinguish a measured range from a suggested
   tolerance. Only call something required when the brief or approved examples support it.

## Inspect what matters for this medium

| Medium | Evidence that changes how to make the next asset |
|---|---|
| 3D | Outer silhouette and negative space, proportions, taper, bevel width relative to the form, faceting, repeated shapes, part joins, changes of scale, detail visible at game distance |
| Materials and textures | Value groups, hue shifts, roughness response, edge treatment, grain size and direction, painted versus lit shadows, texel density, repeats and seam behavior |
| Pixel art | Native grid, occupied area, contour thickness, clusters and stair steps, ramp lengths, shared colors, selective outlines, dithering, transparency and frame anchors |
| Presentation | Projection, view angle, light direction, crop, backdrop and apparent size. Keep preview setup separate from the asset itself |

For pixel art, check at 1× and integer nearest-neighbor zoom. If the source has been resampled, state which
grid or color conclusions are tentative. For a tile, check adjacent repeats. For animation, compare key poses
and stable pixels across frames. Skip properties the evidence cannot establish.

## Return a usable guide

Lead with the few traits that would make the next asset look wrong if missed. Use the same rule IDs for
production and review. For each important observation give a construction choice and a way to catch a miss.

| ID and scope | Evidence and certainty | Maker instruction | Review test |
|---|---|---|---|
| P1, small icons | A and C, native 32 px, measured | Keep a one-pixel dark outer edge except along the lit top | At 1× compare the bottom contour with A. At 8× check for doubled pixels along straight edges |

The row illustrates the format. Derive the actual values from the user's material. Include allowed variation,
one likely failure, the views needed for a side-by-side check and unresolved choices that could affect the result.
Separate direct requests, observed patterns and provisional interpretations. Keep distinctive subject details
out of shared rules. Build original assets without reusing reference files as deliverables.

Test the guide mentally on a different requested subject. If references permit, reserve one as a cross-check,
then report any exceptions it reveals. When reviewing revisions, return the smallest proposed change with its
evidence, affected categories and a regression check. Preserve everything the user already approved.
