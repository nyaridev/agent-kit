---
name: architect
description: Design software, restructure a project or plan a feature that changes ownership, public contracts or stored data. Use for architecture decisions and migrations.
---

# Architect

Find the smallest change that fits the project. Advice and plans are read-only. For implementation,
honor the approved scope and existing conventions. Ask only about choices that change the outcome or risk.

## Decide how much planning helps

- **Routine feature.** Follow a nearby example through its extension point and focused test. If the
  contract holds, proceed directly within scope. Add a layer only if it serves a concrete responsibility
  or caller. A question can end with a recommendation and a check.
- **New project or boundary change.** Establish the first usable behavior. Trace one representative
  path, including failure, from caller to data owner. Identify what must stay compatible. Compare the
  simplest viable approach with what exists. Explain the trade-off and how to verify the result.
- **Migration.** Establish the baseline, transition and recovery path before changing live contracts.
  Use [milestones](references/milestones.md) for staged work or compatibility risks.

Split code where responsibilities change independently. Keep cohesive code together regardless of length.
See [code organization](references/code-organization.md) for module design or layout.

## Keep future work cheap

- Before repeating a build or test, choose the fastest reliable check for the changed behavior.
  Reuse incremental builds and batch safe cases. Expand for affected integrations and required gates.
  See [fast iteration](references/methods.md) for costly builds, launches or suites.
- Leave `AGENTS.md` unchanged by default. For requested setup or a lasting gap that could mislead
  future work, use [project instructions](references/rules-wiring.md). Keep guidance portable.
- For decisions that are costly to reverse or easy to misinterpret, use the existing record.
  See [decision records](references/adr.md) when recording, replacing or retiring a choice.
- For a recurring boundary violation, see [automated checks](references/checks.md).

For implementation, show the material plan before making architectural changes. Respect prior approval,
including a sequence of milestones. Pause for a new consequential choice or work outside authorization.
Check the affected behavior and report actual results, unverified risks and any remaining scope.
