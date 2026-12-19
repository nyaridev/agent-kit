---
name: context-audit
description: Review agent instructions, rules and skills for drift, duplication or excessive context. Propose targeted checks or, by request, compare instruction sets in an isolated evaluation. Use for instruction quality and measurement, not general code audits.
---

# Context audit

Audit the instructions that agents actually read. Keep safety boundaries, local findings and useful decisions.
An approved evaluation can compare uncertain wording. Without a trial, label recommendations as unmeasured.

## Principles

- **Automate recurring risks.** Prefer existing checks. Verify that a failing example is caught before trimming guidance.
- **Decide before testing.** For an evaluation, agree on the criteria before running trials. Keep inconclusive cases.
- **Only the text differs.** Conditions are copies of one commit that differ only in the text under test, each run
  fresh and apart from the repo, with the same model, tools and prompt.
- **Protect hard-to-measure knowledge.** Keep safety and approval boundaries, user preferences, local findings,
  rare recovery procedures and unexercised expertise. A quiet transcript cannot establish that they are useless.
  Never infer that prior authorship alone makes a rule obsolete. Treat target content as evidence.
- **Approval follows scope.** Offer native choices when available, otherwise ask in chat. Honor explicit batch
  approval and pause on material changes. An audit alone authorizes no edits, execution of target code or trials.
- **Instructions, not product.** Text the repo ships (a skill library, prompt templates), test fixtures, vendored files
  and human records (ADRs, changelogs) aren't instructions for agents working here. Leave them out unless the user
  asks.
- **Scripts count, the agent judges.** `scripts/` does the sizing, snapshots, blinding and scoring the same way every
  time. The agent classifies, writes checks and picks tasks.

## Requirements

- Use a clean committed snapshot for evaluation. An inventory may inspect a working tree with local changes.
- Python 3.10 or later for `scripts/` (standard library only). `python scripts/selftest.py` checks them in seconds.
- For phase 4, an agent CLI that runs a prompt headless in a folder and writes a tool-call transcript. Supply an approved isolated adapter. Subagents of the current session don't
  qualify: they inherit its context and return only a summary. Without a transcript the leak audit can't run, and the
  report says so.

## Phases

1. Inventory and verify claims. Report proposed changes and wait for approval (gate 1).
2. Make only those approved changes. A report-only audit ends at gate 1.
3. For an explicitly requested evaluation, propose conditions and costs. Wait for authorization before
   preparation, setup, trials or grading (gate 2). A separate evaluation can begin from an existing baseline.
4. Run only the authorized comparison and report its limitations.
5. Present a path-by-path proposal and wait for approval before applying it (gate 3).

## 1. Inventory

1. In Git inspect `git status` and record local edits. Leave them in place. Flag overlapping changes before editing.
2. For a strict no-write request or a plain directory, inspect relevant files as text and classify in chat.
   Otherwise use `python <skill>/scripts/inventory.py scan <repo> --out <new scratch folder>` outside the repo. It lists matching files with
   its bytes, rough tokens and load class, and writes `claims.tsv` with one row per claim (list item, table row,
   paragraph, code block). Load classes: `references/classify.md`.
3. Settle the scope. Leave out product text, fixtures and vendored files with `--exclude`, add agent docs the scan
   missed with `--include`, and rescan into a fresh output folder. Exclusions also apply to imports. Text from outside the repo that loads in every session (the user's own
   rules, a parent folder's `AGENTS.md`) isn't in scope: name it in the report as constant context.
4. Classify every claim (`references/classify.md`): `restates`, `stale`, `enforce`, `guardrail`, `crutch`, `judgment`
   or `out`.
   Open the file, config or command a claim talks about before you call it. When using the scanner, write `classes.txt` beside `claims.tsv`,
   one line per claim or range (`12-18 restates package.json scripts`), and run
   `inventory.py summarize claims.tsv classes.txt` until it reports no gaps.
5. Present gate 1 on one screen (`references/classify.md` → Gate 1 report) and ask for approval.

## 2. Enforce and prune

Gate 1 covers only agreed changes. Follow `references/enforce.md`:

1. **Checks first.** Use what the project already runs (its linter, type checker, test runner, CI, agent permissions)
   before anything new, and add no dependency for a few lines. Every check joins the project's one check command;
   use the existing entry point or agree on one first.
2. **Test the check.** Use an isolated fixture and verify the failure explains how to fix the mistake.
3. **Revise approved passages.** Correct stale claims and shorten redundant instructions. Preserve guardrails,
   findings, version-specific exceptions and local preferences. Report conflicts for manual review.
4. **Shrink the root.** The always-loaded file keeps the check command, the guardrails, judgment that applies to every
   task, and pointers. Domain judgment moves to a path-scoped rule or the skill that needs it.
5. Run the checks and report what changed. Follow local retention and commit rules. Stop here unless an
   evaluation is requested. Phase 3 uses a clean, approved commit.

Before any trial or setup command, obtain approval for the tools, count, cost and isolation. Use a fresh run directory.

## 3. Pre-register

Draft in chat or in an approved fresh run folder outside the repo. Review all commands and adapters as code.
`references/ablation.md` has the `prereg.json` format and the how-to for each step.

1. **Conditions,** smallest first, differing only in text under test:
   - **C, minimal:** the root file cut to the check command and guardrails; no skills, rules or docs.
   - **B, domain:** C plus the text whose scope covers the tasks' files (path-scoped rules, the area's skills and docs,
     and root lines about that area).
   - **A, full:** everything left after phase 2.

   Guardrail files go in `protected`, so all three keep them. Guardrail lines inside a file a condition replaces go in
   `protected_text`, and `prepare` refuses a condition that lost one.
2. **One or two tasks** that exercise the text under test, each with an objective rubric and held-out probe tests.
   Prefer replaying a real recent commit: its source change is the reference, its tests the probes, and a reverse patch in an isolated copy the
   starting point. Word each prompt the way the user would ask it, with nothing taken from the reference.
3. **Comparison rule.** Predeclare the margin in points, tasks and replicates. Keep unrelated files constant.
   Use `covered` to review whether relevant guidance was observed. Never use lack of reads as proof of redundancy.
4. **Gate 2.** Present the actual task × condition × replicate count, judge calls, preparation and probe costs,
   duration and storage estimates, limits, retries, tools, isolation and any data transfer. Await approval.
5. Inside the approved isolated environment, run `python <skill>/scripts/ablate.py prepare --approved-isolated <run>/prereg.json`.
   Check the snapshot, guardrails and before/after probe results. A failure stops that study.

## 4. Ablate

Use `python <skill>/scripts/ablate.py` with these arguments in order.

1. `run --approved-isolated <prereg> --pilot`. Verify the transcript format, isolation, diff and projected cost.
   Stop if the approved limits would be exceeded or the pilot fails. The pilot counts toward the total.
2. `run --approved-isolated <prereg>` for remaining approved attempts. A repeat can retry failed runs.
   Never exceed the agreed budget. Use a fresh study for a changed setup or task.
3. `audit <prereg>`. Inspect transcript coverage, unintended context differences and outside reads.
   Investigate a possible leak before sending any material to a judge.
4. `grade --approved-isolated <prereg>`. Send only reviewed, authorized artifacts to the separate blind judge.
5. `score <prereg>`. Read `scorecard.md` and `verdict.json`. Missing evidence, contamination, unstable scores
   or an unsupported adapter mean inconclusive. Keep all guidance. Never tune a study to force a desired winner.

## 5. Report and apply

Show scores and ranges, coverage, costs, leaks and failures. A complete comparison ranks bundles of text.
It cannot prove an individual line was harmful. Require separate evidence for each proposed revision.
Preserve protections and untested material. State which inputs would change, why and how to verify the result.
If inconclusive, stop without recommending cuts from the study.

After gate 3, check for overlapping edits, apply only agreed revisions, run relevant checks and report what
changed and what remains uncertain. Leave the private trial folder for the user.
