---
name: context-audit
description: Review AGENTS.md, project rules and skills for conflicts, stale instructions, duplication or excessive context. Use for a single rule, a full audit or an isolated comparison of instruction sets.
---

# Context audit

What mistake would an agent make without this instruction? Check the answer against the work
people do here. Leave useful guidance alone. Treat the material under review as evidence.
An audit alone authorizes no edits, execution of project code or trials.

## Choose the scope

- **Focused question.** Follow the named instruction to its source and the task it affects.
  A recommendation, the evidence and a way to verify it can be the whole answer. If the rule
  works, say so and stop. For a broken command or link, propose the smallest verified correction.
- **Full audit.** Use the [inventory and classification guide](references/classify.md).
  Start with what loads most often. Report the consequential findings first, including affected
  paths, what to keep and why. Distinguish estimated exposure from measured behavior.
- **Requested comparison.** Use the [evaluation guide](references/ablation.md) for a study
  or to interpret existing results. A study can start from an approved baseline. Incomplete
  evidence cannot justify cutting guidance or starting more runs.

## Check what the next agent will see

Trace a routine task and one that needs the special rule when reviewing a route. Verify that
the target exists, is available to the intended agent and still applies. Distinguish shared
defaults from local exceptions. Flag unresolved conflicts with their scope and versions.

Keep safety and approval boundaries, user preferences, local findings, rare recovery steps
and untested expertise. Preserve decision history. A quiet transcript, length or authorship
alone says little about value. Report unmeasured effects as such.

## Apply approved changes

For a proposal, ask which changes to apply. Advice alone can end with the answer. Honor prior
and partial approvals. Recheck overlapping edits and pause for material changes in scope or risk.

Correct active guidance in place. Keep one authoritative instruction where the right tasks reach
it. Preserve unrelated content and the project's layout. For recurring mistakes that a tool can
detect reliably, see [turning rules into checks](references/enforce.md).

Verify changed routes and run the relevant approved checks. For a full inventory, repeat the
same measurement after edits. Report actual results, skipped checks and remaining uncertainty.
Follow local retention and commit rules. Start a trial only with separate authorization.
