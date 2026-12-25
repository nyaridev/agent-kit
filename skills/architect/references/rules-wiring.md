# Project instructions

Before writing, identify the specific mistake a future contributor could make with the current
guidance. Skip speculative advice, temporary workarounds and facts clear from nearby code or checks.
Routine features, progress updates and one-off fixes need no new instructions.

For approved setup, use one short root `AGENTS.md` only when there is essential guidance to share.
For an existing file, correct a misleading instruction in place or add the smallest missing constraint
within scope. Preserve unrelated content. If editing instructions is outside scope, flag the gap once.

## Example for a project with an installed architect skill

```markdown
# Map editor

Only the document model edits layers. Tools submit changes through the undo stack.
For changes to ownership, public APIs or save formats, use `architect` to plan compatibility and checks.
For local tools, follow the brush example and run `./check tools`. Run `./check all` before release.
```

Adapt this to the real boundary and commands. Verify the named skill is available. If absent, state
the planning action directly so the route works without installation. A routing rule never authorizes edits.

## When a project needs more

- Add a curated `.agents/skills/<name>/SKILL.md` only for an authorized, recurring local workflow
  that needs expertise beyond the existing tools. Name the task and when to use it. Reuse an installed
  skill where possible. Avoid copying this skill or creating a second planner for ordinary features.
- Keep rare, substantial structural guidance in `.agents/rules/<topic>.md` only when requested.
  Link it from the relevant task in `AGENTS.md`. Keep one authoritative copy and verify each path.
- Create tool-specific files or directories only on explicit request. Respect existing ones.
- Recheck changed routes against a routine feature and a contract change. Remove obsolete directions
  from active guidance once the replacement works. Preserve local exceptions and decision history.
