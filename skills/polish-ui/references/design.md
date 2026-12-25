# Design decisions

Use the sections that explain the problem. Examples are starting points when the project has
no established pattern. A visible difference is useful when it communicates a difference in role.

## What should lead?

| Screen | Look for | Try this and check the result |
|---|---|---|
| Work queue | A large welcome panel pushes urgent items out of view | Put emphasis on the exception and its next action. Can someone find the affected item without scanning every row? |
| Dashboard | Equal tiles make a total look as urgent as an alert | Group the total with its period and comparison. Give the plot or table that explains the change enough space to read. |
| Form | Every section is boxed, but an error floats far from its field | Group by decision. Keep units, help and errors with the input. Check the user can correct a value without losing other entries. |
| Landing page | A broad promise, abstract art and several equally loud calls to action | Show a concrete outcome beside the action that leads to it. Can someone describe the product without reading the navigation? |
| Empty state | An oversized illustration displaces the recovery action | Distinguish no results, no records and no access. Show the applicable action, such as clearing a filter, only if available. |

## Grouping and rhythm

Trace the starting edges of headings, content, icons and controls across several rows. Compare
the gap inside a group with the one before the next group. A heading closer to the previous
paragraph than to its own content appears to label the wrong thing.

If there is no scale, try 4–8 px between an icon and label, 12–16 px within a compact block
and 24–32 px between blocks. Adjust with the type and density. Let rows grow for wrapped text.
Use optical alignment for a triangular play icon or a round mark that looks off-center in its box.

Test a busy region with the card backgrounds mentally removed. If spacing and headings already
show the groups, reduce redundant borders and shadows. Keep a boundary when it distinguishes
an editable field, movable object, selection or layer. For concentric rounded edges, try an inner
radius equal to the outer radius less the inset, down to zero.

## Words and type

- Write the action in terms of its actual result. A control that opens a proof can say
  “Preview proof”. Reserve “Send to printer” for the step that submits it.
- Put the distinguishing words early. Test the longest real label before shrinking type or
  truncating it. Preserve qualifiers, plural forms, interpolation tokens and accessible names.
- Assign styles by reading role. If metadata competes with the title, first reduce its weight
  or prominence. If users need it for a decision, retain readable size and contrast.
- Compare figures at the same precision where the data permits it. Use tabular numerals for
  changing values and align the numeric column. Keep signs, dates, currency and units attached.

## Color, icons and feedback

Map the strongest treatments to what they mean. When a badge, decoration, selected tab and
primary button all use the same bright fill, remove it from the least important role first.
Check again before changing the palette. Keep distinct series, warnings and brand colors where
they carry information. On a dark surface, try a change in lightness before adding a shadow.

Use the existing icon family and compare visual weight at actual size. Give related icons the
same box so text aligns. Distinguish decoration from user content, reactions and status. Retain
an accessible name on icon controls and hide redundant decoration from assistive technology.

Check focus, hover, pressed, selected and disabled treatments side by side. A selected item can
also have focus. If a loading shimmer or live pulse stops, progress or status should remain clear.
Keep transitions local to the changed property. Try a short opacity change for a menu and an
immediate update under reduced motion. Avoid moving the target under the pointer.

## Data displays

Identify the question and the encoded facts before touching a chart. Bars help compare discrete
amounts, lines show change over ordered samples and a table supports exact lookup. Keep useful
small multiples comparable. Preserve series mappings, time intervals, baseline, filters, gaps and
tooltips. Smoothing can create a peak no sample reached. A mirrored comparison can imply losses.
Cross-check a high, a low and a missing value against the source after the change.

For narrow views, keep the identifiers and actions together. Wrap labels, stack related fields
or confine horizontal scrolling to the part that needs two dimensions. Verify that every value
still has a clear header and that less prominent actions remain discoverable.
