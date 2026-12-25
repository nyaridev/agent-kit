# Compare behavior

Choose the least expensive comparison that resolves the question. A reported bug may need just
one reproducer and a nearby case that already works. For an overhaul, compare three conditions.

| Condition | Question |
|---|---|
| A · No target skill | What can the agent already do with the same project guidance and tools? |
| B · Original skill | Which decisions or failures does the existing skill introduce? |
| C · Revised skill | Does the proposed change fix the failure while preserving what worked? |

## Before the trial

Choose the prompts and success criteria before looking at candidate outputs. Include a realistic
failure, a common success and a boundary where the skill should stay out or do less. Include a rare
high-cost failure if the change affects a safeguard. Keep at least one fresh case for a substantial
rewrite. Use observable outcomes such as compatible output, skipped side effects or detection of
a known fault. Challenge graders that require the old procedure without a user-facing reason.

Separate discovery from execution. Test discovery with natural requests and the same surrounding
skill list. For execution, explicitly select the intended version in B and C. Check that A cannot
read either version through a second installation, inherited context or a project instruction.

## Run and interpret

Use authorized, isolated runs with equivalent inputs, tools, settings and budgets. Give each run
only the request and its permitted material. Keep answers, graders and earlier outputs out of view.
For changing external evidence, give execution trials the same source material and check live
research separately. Use safe stand-ins for side effects.

Compare results per task against the same criteria. Record important regressions first. Compare
time, tool calls or cost only when measured under comparable conditions. Repeat uncertain cases
when the result could change the decision and the budget allows. A small trial can expose a failure
without proving a general advantage.

If C regresses, narrow the change and recheck the affected cases. If A does as well, identify
what remaining expertise justifies the skill before adding more instructions. Preserve untested
safeguards. If isolated runs are unavailable, label the review static and describe the next
decisive test. Never present predicted behavior as a completed comparison.
