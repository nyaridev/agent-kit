# Architecture decision records

Capture a decision when losing its rationale would invite a costly mistake. Public compatibility,
data ownership or a surprising rejected alternative can qualify. Skip routine patterns and reversible
details. Never invent historical motives. Mark uncertainty or ask if it affects the choice.

## Record the reason once

Use the project's existing format, location, identifiers and statuses. A paragraph in an existing
design note can suffice. If a standalone record is warranted and approved, a possible path is
`docs/adr/0001-readable-saves.md`. No separate index is necessary for a lone record.

```markdown
# Keep saves readable in a text editor

Proposed

Players repair saves without special tools. Use versioned JSON with validation on load.
A binary format would save space but require a separate editor.
Revisit if loading representative saves exceeds the startup budget.
Check old saves and an edited file with an invalid field.
```

Distinguish a proposal from an accepted choice. Record the constraint, choice, meaningful alternative,
cost and what would justify reconsideration. Link an existing check when useful. Keep the current
architecture in its overview and delivery progress in the existing tracker.

## When something changes

1. Confirm which choices still govern real callers, old data and supported versions.
2. On replacement, mark the old record superseded and link both ways. If the feature disappeared
   without a successor, mark it retired. Preserve the original rationale, identifiers and links.
3. Keep only applicable decisions in active guidance. Separate historical entries in an existing
   index and update affected references. Leave records in place unless an approved archive move
   preserves existing links. Never delete history or reuse an identifier.
4. For a partial replacement, identify what remains binding. Verify the current path and check that
   readers following old links can find the new status.
