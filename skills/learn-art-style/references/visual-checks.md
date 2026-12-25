# Visual checks by medium

Choose the comparisons that could change the result. If a view or state is missing, describe the check
as a proposal and limit conclusions to the evidence available.

## Websites, apps and game GUIs

- **Layout.** Compare the same content at known viewport or window sizes when available. Locate shared
  edges, column widths, gutters, spacing within and between groups, density and scroll boundaries.
  Record what wraps, stacks, resizes, disappears or stays pinned. Two widths show two layouts and leave
  the exact breakpoint open. Keep image pixels distinct from CSS or device-independent units.
- **Components.** Compare repeated controls by role. Separate the common structure (container, label,
  icon, padding, border, radius, elevation) from emphasis and variants. Check a new instance with different
  content, such as a longer label. Preserve readability and visible focus.
- **States.** If the supplied site or app can be inspected, compare relevant visible states through
  reversible previews. Track what changes on focus, hover, press, selection, loading, error or disablement.
  Distinguish simultaneous states by following the same control across views. A still can't establish
  transitions, click behavior or unseen states.
- **HUDs and menus.** Check screen anchors, panel framing, layering, scale and contrast over representative
  backgrounds. Compare what stays visible during play with what appears only when a panel opens.
  Keep the underlying scene separate from the overlay.

## Typography, layouts, brands and information graphics

- Compare letter shapes, apparent size, weight, tracking, line spacing, measure, alignment and wrapping by
  text role. Compare visible letter heights at like scales. Report exact font names, weights and point
  sizes only when supported by source information.
- For posters, print, pages and slides, trace the reading order, grid, margins, image crops, empty areas and
  repeated positions across the series. Overlay guides to verify shared edges and spacing, then check
  at reading or projection distance. For a brand, distinguish
  recurring shapes, type and color roles from a particular logo, message or campaign image.
- For charts, diagrams and maps, separate data encodings from decoration. Check that hierarchy, labels,
  legends and category distinctions survive a different dataset without changing what the marks mean.

## Illustration, photography and presentation

- Compare silhouettes, shape simplification, contour weight, line breaks, hatching, brush direction,
  texture scale, hard and soft edges and where detail concentrates. Check the composition at thumbnail
  size and the finish up close.
- Separate subject treatment from projection, viewpoint, apparent size, crop, backdrop, focus, light
  direction, shadow softness and color treatment. Compare similar subjects under different conditions
  when possible. A finished image alone rarely identifies camera settings or the editing process.

## 3D models and environments

- Measure available geometry. Compare front, side and three-quarter views for silhouette, negative space,
  proportions, taper, bevel width relative to the form, faceting, repeated shapes and part joins.
  Check which details survive at game distance. A screenshot alone can't establish topology or physical scale.
- For scenes, compare landmarks, scale cues, repetition, empty space, foreground and background separation,
  sightlines, lighting and atmosphere. Check another viewpoint to distinguish staging from geometry.

## Materials and textures

Compare value groups, hue shifts, roughness response, edge treatment and grain size and direction.
Compare unlit and lit views to separate painted shading from lighting. Check texel density at the
intended scale, seams across joins and adjacent repeats for tiles. Flag a visible highlight as
ambiguous when a single view can't distinguish paint, light and reflection.

## Shaders, rendering and post-processing

- Describe the visible response first. Track where an effect starts and stops, its width relative to
  the form or screen, falloff, thresholds, bands, blending, distortion and occlusion where visible.
- Compare one change at a time when evidence permits. Move the view relative to the object to check
  silhouettes and reflections. Compare object motion against stationary surroundings to see whether
  detail follows the surface, world or screen. Vary light separately from view and compare matched
  times to isolate animation. Keep a fixed landmark in each comparison.
- Compare before and after a render pass if available. For example, a halo that disappears with bloom
  disabled can be specified separately from the bright core that remains. Check the effect against
  light and dark backgrounds and at the target resolution.
- Give an implementation idea only as a hypothesis unless the source confirms it. For example, a rim
  that follows the silhouette suggests testing a view-angle mask. Describe what would disprove the
  match. A similar frame can come from different shader graphs, textures or passes.

## Pixel art and tiles

At 1×, check that distinctive details such as an outline and its intentional gaps read like the reference.
Use integer nearest-neighbor zoom to verify how those details were built on the native grid. Compare occupied
area, contour thickness, clusters, stair steps, ramp lengths, shared colors, selective outlines, dithering
and transparency.
Flag grid and color estimates from resampled images. Check adjacent tile repeats and seams. For animated
sprites, compare frame anchors, key poses and pixels meant to stay stable.

## Animation, transitions and visual effects

Compare key poses, timing, spacing, holds, paths, anticipation, overshoot, settling and loops against
fixed anchors. Use timestamps or a known frame rate. Samples constrain positions at those instants,
leaving intervening motion and exact easing uncertain. For effects, track onset, spread, density,
layering, trails and fade relative to the subject. Compare both matched frames and normal-speed playback
when available.
