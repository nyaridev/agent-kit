# Compare behavior

Use the agreed cases. A narrow repair may need just one reproducer and a nearby case that already
works. Execute the same cases in each approved condition.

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
research separately. Use safe stand-ins for side effects. Keep the actual output or trace for each
case and condition until scored. Compare resulting artifacts when the case calls for edits.

Compare results per task against the same criteria. Record important regressions first. Compare
time, tool calls or cost only when measured under comparable conditions. Repeat uncertain cases
when the result could change the decision and the budget allows. A small trial can expose a failure
without proving a general advantage.

If C regresses, narrow the change within approval and recheck the affected cases. If A does as well, identify
what remaining expertise justifies the skill before adding more instructions. Preserve untested
safeguards. If isolated runs are unavailable, identify the blocked conditions and the minimum
needed to resume. Never present predicted behavior as a completed comparison.

## Results after testing

Use these headings in order. Replace placeholders with observations. State whether the evidence
comes from your runs, supplied results or static inspection.

1. **Changes** — List applied IDs, affected files and any deferred findings. For a comparison
   without edits, identify the versions tested.
2. **A/B/C results** — Give one row per case, including skipped cases. Keep this column order.

   | Case and finding | A · No skill | B · Original | C · Revised | Evidence |
   |---|---|---|---|---|
   | Case ID and expected behavior | Status | Status | Status | Observed difference or blocker |

   Use **Pass** or **Fail** only for observed outcomes against the agreed criterion. Use **Not run**
   for missing trials and **Inconclusive** for ambiguous or incomparable evidence. Keep discovery
   separate from execution. Identify results from earlier revisions if a fix has not been retested.

3. **Comparison** — Give passes out of scored cases per condition. Exclude unrun and inconclusive
   cells and name those gaps. With no scored cases, say so. Compare only matched cases. Flag any
   B-to-C regression even if the total improved. Explain what C adds over A. Include cost or timing
   only if measured comparably.
4. **Recommendation** — Recommend adopting, revising or withholding the update. Name the strongest
   evidence, remaining risk and smallest check that could change the decision.

Keep metadata and link validation separate from behavioral scores. Never count them as case passes.
