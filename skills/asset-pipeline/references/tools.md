# Tool selection

Identify the exact executable, wrapper or plugin, its version and available exporters. When an
uncertain capability affects the route, check local help and the upstream documentation for that
version. Several packages use the name `blender-cli`. Verify which one the user means before using
package-specific commands. The Blender examples below use the native background CLI. If research or
execution is unavailable, state what remains unverified. Do not silently substitute tools.

## Choose by the hardest required output

First rule out routes that cannot deliver the requested source, appearance or runtime behavior.
Among viable routes, weigh iteration time, transfer work and memory at the expected batch size.
For mixed sets, group similar assets under one recommendation and call out exceptions.

| What the user needs | Recommend first | When to change course |
|---|---|---|
| Repeated hard-surface props, modular scenery or stylized solids with flat colors | Sculta through final export | Add Blender if art direction needs precise texture placement, custom topology or lighting beyond the native preview. |
| Mechanical assemblies with painted details, a shared atlas, moving joints or polished renders | Sculta for construction, then Blender for finishing | Build entirely in Blender if repeated transfers, mesh cleanup or rebinding cost more than the geometry savings. |
| Organic sculpting, deforming characters or creatures | Blender from the start for sculpting, retopology and weight control | This is a capability-based recommendation. Organic sculpting speed was never benchmarked here. Verify which steps actually work headlessly. |
| Cuboid models with pixel textures | Blockbench for modeling and UVs, Aseprite for painted sprites or sheets when needed | Check the target format before choosing a rig or exporter. Use Aseprite alone for standalone pixel art. |

For example, for a fleet of painted robots, propose generating interchangeable shells in Sculta and
finishing the atlas and skeleton in Blender. For one character with an existing Blender rig, prefer
staying in Blender to preserve the rig and avoid repeated transfers.

## Check the selected tools

| Route | Strong uses | Verify before committing to it |
|---|---|---|
| [Sculta](https://github.com/wrong-nebula/sculta) | Scripted solids, repeated parts, boolean cuts, bevels, sweeps, fast shape iterations, manifold checks and diagnostic views | Check units, groups, pivots, UV seams, material channels and how the target imports them. Strict solids can be a poor fit for deliberately open surfaces. |
| [Blender background mode](https://docs.blender.org/manual/en/latest/advanced/command_line/index.html) with Python | Mesh editing, modifiers, Geometry Nodes, organic forms, UV editing, shader graphs, [texture baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html), rigging and camera-controlled renders | Check enabled add-ons, context-sensitive operators, render device and [exported material support](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html). Bake unsupported procedural effects when needed. |
| [Blockbench](https://www.blockbench.net/) | Cuboid and low-poly models, pixel textures, UV layouts, pivots and keyframed parts | Confirm project format, allowed rotations, rig and export restrictions. Verify any plugin or automation path before promising unattended work. |
| [Aseprite](https://www.aseprite.org/docs/cli/) | Pixel art, palettes, layers, frame tags and batch sprite sheets with metadata | Check batch mode, script support, trim, padding, anchor offsets and frame order. Inspect the exported sheet at native scale. |
| Another requested tool | Prefer the user's existing pipeline when it meets the brief | Verify the actual authoring, review and delivery steps, including any manual steps. |

## Probe only relevant routes

Use fresh scratch outputs and a representative feature, such as a pierced part with a painted edge.
Inspect the exported file in its consumer. Verify properties used by the task, including missing parts,
axes, normals, texture references and transparency. Distinguish features listed in help from tested results.

- **Sculta 0.4.7.** Check `sculta --version`, `sculta eval --help` and `sculta spec --topic uv`.
  The latter describes LSCM unwrapping, atlas packing, tangents and vertex colors. The engine also
  supports material parameters such as metallic and roughness. Test image maps separately.
  Use `sculta eval --strict --scene --out sample.glb --render check.png --view quad sample.sculta`
  for a named assembly. Without `--scene`, only the last modified part may export. Inspect
  `sculta spec --topic scene` for grouping, instancing and pivots. Use `--critique --json`
  for geometry feedback. A studio PNG is useful for shape checks. Verify final shading in the target.
- **Blender.** Check `blender --version` and `blender --help`. A typical isolated probe runs
  `blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P probe.py`.
  Supply a trusted script that builds, exports and checks the sample. Factory startup may omit
  required extensions. Load only what the workflow needs. Arguments execute in order, so put render
  actions after output settings. Try Workbench for silhouette checks, EEVEE for real-time shading
  and Cycles for baking or final lighting where appropriate.

## What survived the Sculta 0.4.7 tests

These observations apply to the native CLI and GLB path tested. Check again on other versions.

| Feature | What worked | What needs another step |
|---|---|---|
| UVs | Automatic unwrap and tangents on all 169 parts. All UVs were in bounds with no zero-area triangles. | Parts reused the same UV space. The unwrap operation accepted angle and margin only. Use Blender for hand-placed seams, island edits or a shared non-overlapping atlas. |
| Surface detail | Material colors, metallic and roughness values, vertex colors and decal anchors exported. | Anchors describe placement. The material command rejected direct image assignment. Apply new image maps in a finishing tool. |
| Imported textures | A textured GLB badge kept its embedded image byte-for-byte and its UV values through import and export. | Sculta's preview showed a blank badge. Render the exported GLB in the target before diagnosing a missing texture. |
| Rigging | Named groups and pivots can organize rigid parts. | No bone or skin authoring was exposed. A rigged part passed strict geometry checks but lost joints, weights and animation on re-export. Keep the rigged master in Blender. |

## Sculta to Blender handoff

1. Keep the editable Sculta source. Give parts stable names, units, groups and pivots. Export a strict
   GLB assembly with `--scene`. Check part count and bounds on import before adding detail.
2. In Blender, check axes, normals and material slots. Keep instances linked where appropriate. Before
   assigning different bone weights or UV edits to repeated pieces, give them independent mesh data.
   Shared data caused one robot hand to follow both arms in the test.
3. Keep per-part UVs where reuse is intentional. For a shared painted map, repack across parts and check
   overlaps, padding and texel density. Place and inspect a recognizable asymmetric detail at target size.
   Apply maps, bake as needed and rig in Blender. Retain the editable Blender file for later revisions.
4. Reimport the final export in a clean scene or target viewer. Check material bindings and visible
   textures. For animation, verify joint assignments, move an extremity through a test pose and check
   its return to rest. Compare the opposite side to catch accidental shared weights.
5. For batches, reuse one Blender process where safe and isolate each asset's state. Time the entire
   handoff, including corrections and final review, against Blender alone before claiming a speedup.

## Speed and memory

Start with native Sculta for repeated solid geometry when it can deliver the required result.
The [upstream comparison](https://github.com/wrong-nebula/sculta#sculta) also favors Sculta for
fresh-process GLB export. Measure again for the actual subject, device and quality target.

One Windows test used a box with four 32-sided cylindrical cuts, GLB export and an optional 512×512
isometric preview. Each row gives medians of five fresh processes after one warm-up, including startup
and file writes. Memory is peak process working set. Dimensions and both previews were checked.

| Route | GLB only | GLB with preview | Peak MiB, GLB only / with preview |
|---|---:|---:|---:|
| Native [Sculta 0.4.7](https://github.com/wrong-nebula/sculta/releases/tag/v0.4.7), built-in preview | 23 ms | 28 ms | 6 / 8 |
| Blender 5.3.0, Python and Workbench | 1,898 ms | 2,753 ms | 238 / 534 |
| Same Blender route, nine builds in one process, per item | 376 ms | 461 ms | 276 / 603 for the process |

Sculta cut all holes in a pattern. Blender applied four Boolean modifiers. The tools used different
triangulations and preview shaders. These numbers compare two workflows for this simple part.
They cannot predict textured render quality, baking time, GPU memory or which route wins on complex art.

### Detailed mechanical model

Both tools built a 169-part robot with 11 materials from the same dimensions. Each run included startup,
geometry, UVs, tangents, GLB export and a 700×700 native preview. Results are medians of five fresh
processes after one warm-up. Triangle counts include repeated instances.

| Route | Triangles | Time | Peak working set |
|---|---:|---:|---:|
| Sculta 0.4.7 | 39,836 | 368 ms | 42 MiB |
| Blender 5.3.0 with Workbench | 45,116 | 2,633 ms | 638 MiB |

Sculta finished this stage about 7.2 times faster. The tools used different bevel geometry, UV layouts
and preview renderers. Image placement, rigging, animation and final lighting were outside the timing.
Both the Blender-only and hybrid exports were separately checked with a textured badge, ten bones and
a two-second rigid animation. End-to-end hybrid speed and soft deformation remain untested.
