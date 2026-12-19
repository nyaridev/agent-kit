---
name: context-audit
description: Audit a repo's agent-facing text (AGENTS.md, rules, skills, agent docs). Flags what restates the code or is written for older models, turns every rule a machine can check into a lint, test or permission, then optionally measures with a blinded evaluation which remaining text helps agents. Use when the user wants agent instructions or skills pruned, trimmed, cleaned up or measured, asks whether agents need them or which are worth their tokens, or wants rules turned into lints or tests, even if they don't say "audit".
argument-hint: "[repo or folder to audit]"
---

# Context audit

Every line of agent-facing text costs tokens in every session that loads it, and a rule that can drift from the code
will one day mislead. This skill keeps only the text that earns its place: what a machine can check becomes a check,
what the code already says goes, and the rest stays only if a blinded eval shows agents do better with it.

## Principles

- **A check beats a sentence.** A rule a linter, type, test or permission can enforce becomes that check, proved to
  fail on a planted violation, and its prose goes. Agents skim prose; they can't skim past a failing build.
- **Text earns its place with evidence.** After the checks, the remaining text stays only if it beats less text in a
  blinded ablation. The prune rule is written and approved before the first run, and results never change it.
- **Only the text differs.** Conditions are copies of one commit that differ only in the text under test, each run
  fresh and apart from the repo, with the same model, tools and prompt.
- **Guardrails are exempt.** A rule against a rare, irreversible action (force-pushing, committing secrets, deleting
  data) can't show its value in a few runs. Enforce it with a permission or hook where the agent supports one, and keep
  its line in every condition.
- **Instructions, not product.** Text the repo ships (a skill library, prompt templates), test fixtures, vendored files
  and human records (ADRs, changelogs) aren't instructions for agents working here. Leave them out unless the user
  asks.
- **Scripts count, the agent judges.** `scripts/` does the sizing, snapshots, blinding and scoring the same way every
  time. The agent classifies, writes checks and picks tasks.

## Requirements

- A git repo with a clean working tree, so every change can be reverted and the eval runs on a commit.
- Python 3.10 or later for `scripts/` (standard library only). `python scripts/selftest.py` checks them in seconds.
- For phase 4, an agent CLI that runs a prompt headless in a folder and writes a tool-call transcript. Supply an approved isolated adapter. Subagents of the current session don't
  qualify: they inherit its context and return only a summary. Without a transcript the leak audit can't run, and the
  report says so.

## Phases

| Phase | Writes | Ends with |
|---|---|---|
| 1. Inventory | nothing in the repo | **Gate 1:** the user approves the classification |
| 2. Enforce and prune | checks first, then the prose they replace | the check command passes; the user commits |
| 3. Pre-register | a run folder outside the repo | **Gate 2:** the user approves tasks, rule, run count and cost |
| 4. Ablate | the run folder only | scorecard and verdict |
| 5. Apply | the deletions and new checks | **Gate 3:** the user approves them first |

Change no file in the repo before gate 1. Reading, searching and running the scripts are fine. `<skill>` below is this
skill's folder.

## 1. Inventory

1. Check the tree is clean (`git status`). If it isn't, ask the user to commit or stash first.
2. Run `python <skill>/scripts/inventory.py scan <repo> --out <scratch folder>`. It prints every agent-facing file with
   its bytes, rough tokens and load class, and writes `claims.tsv` with one row per claim (list item, table row,
   paragraph, code block). Load classes: `references/classify.md`.
3. Settle the scope. Leave out product text, fixtures and vendored files with `--exclude`, add agent docs the scan
   missed with `--include`, and scan again. Text from outside the repo that loads in every session (the user's own
   rules, a parent folder's `AGENTS.md`) isn't in scope: name it in the report as constant context.
4. Classify every claim (`references/classify.md`): `restates`, `stale`, `enforce`, `guardrail`, `crutch`, `judgment`
   or `out`.
   Open the file, config or command a claim talks about before you call it. Write `classes.txt` beside `claims.tsv`,
   one line per claim or range (`12-18 restates package.json scripts`), and run
   `inventory.py summarize claims.tsv classes.txt` until it reports no gaps.
5. Present gate 1 on one screen (`references/classify.md` → Gate 1 report) and ask for approval.

## 2. Enforce and prune

Approval covers this phase. Follow `references/enforce.md`:

1. **Checks first.** Use what the project already runs (its linter, type checker, test runner, CI, agent permissions)
   before anything new, and add no dependency for a few lines. Every check joins the project's one check command;
   create that command if there's none.
2. **Prove each check bites.** Plant a violation, see the check fail with a message that says what to do, then revert
   the plant.
3. **Then delete the prose** the checks replace, every copy of it (the same rule often sits in `AGENTS.md`,
   `.agents/rules/style.md` and a skill). Delete restated and stale claims; fix a stale one only when its judgment still holds.
   Rewrite each crutch as its goal and a completion criterion, or delete it.
4. **Shrink the root.** The always-loaded file keeps the check command, the guardrails, judgment that applies to every
   task, and pointers. Domain judgment moves to a path-scoped rule or the skill that needs it.
5. Run the check command; it must pass. Follow the project's own rule for removed files (some keep them in a dump
   folder); otherwise git history keeps them. Suggest a commit message and ask the user to commit: phase 3 snapshots a
   commit.

Before any trial or setup command, obtain approval for the tools, count, cost and isolation. Use a fresh run directory.

## 3. Pre-register

Write the plan before any run, in a run folder outside the repo (under the system temp folder works).
`references/ablation.md` has the `prereg.json` format and the how-to for each step.

1. **Conditions,** smallest first, differing only in text under test:
   - **C, minimal:** the root file cut to the check command and guardrails; no skills, rules or docs.
   - **B, domain:** C plus the text whose scope covers the tasks' files (path-scoped rules, the area's skills and docs,
     and root lines about that area).
   - **A, full:** everything left after phase 2.

   Guardrail files go in `protected`, so all three keep them. Guardrail lines inside a file a condition replaces go in
   `protected_text`, and `prepare` refuses a condition that lost one.
2. **One or two tasks** that exercise the text under test, each with an objective rubric and held-out probe tests.
   Prefer replaying a real recent commit: its source change is the reference, its tests the probes, and its revert the
   starting point. Word each prompt the way the user would ask it, with nothing taken from the reference.
3. **The prune rule.** Default: keep the smallest set unless a larger one beats it by at least 2 points on the sum of
   per-task medians. List in `covered` the on-demand files the tasks need: one never opened in any full run goes too.
   Text no task exercises can't win, so the rule drops it: name it at gate 2.
4. **Count the cost:** tasks × 3 conditions × 3 replicates agent runs, plus one judge call per run.
5. Run `python <skill>/scripts/ablate.py prepare --approved-isolated <run>/prereg.json`. It snapshots each condition from the commit,
   checks they differ only in the text under test, checks each task's probes fail before the task and pass on the
   reference, and locks every input by hash.
6. Present gate 2 (`references/ablation.md` → Gate 2 report) and ask for approval. It covers a pilot run and, if the
   pilot's cost fits the estimate, the full run.

## 4. Ablate

1. `ablate.py run --approved-isolated <prereg> --pilot` runs the full condition once. Check its transcript, diff and probes look sane, then
   scale its cost and time to the full run. If the total would beat the estimate by more than half, stop and ask.
2. `ablate.py run --approved-isolated <prereg>` runs the rest in random order, each in a fresh copy outside the run folder. Running it
   again resumes and retries failed runs.
3. `ablate.py audit <prereg>` writes `audit.md`: which text files each run opened, reads outside its copy, and any
   difference in starting context (tools, skills, MCP servers) besides the text under test. A leak that could sway the
   result goes in the report; a bad one means fixing the setup and starting over from `prepare`.
4. `ablate.py grade --approved-isolated <prereg>` strips each diff of hashes, run names and changes to the text under test, shuffles them,
   and has the judge model (never the agent's model) score each one alone against the rubric.
5. `ablate.py score <prereg>` refuses if anything locked changed, then unblinds, applies the rule, and writes
   `scorecard.md` and `verdict.json`.

The verdict is mechanical. Don't rerun, regrade or reword a rubric because a result surprised you: that's the bias
pre-registration exists to stop. A setup bug (broken probes, a leak) is the one reason to start over, and the report
says so.

## 5. Report and apply

Show the scorecard (`references/ablation.md` → Gate 3 report): each condition's scores with ranges, tokens and time;
the verdict; where extra text helped or hurt, item by item; files never opened; leaks; recurring failures. Then list
exactly what will change:

- the text the verdict drops or replaces, and `covered` files never opened;
- one check for each recurring failure (a probe or rubric item missed in two or more runs), proved to bite as in
  phase 2. A failure gets a check, never new prose.

On approval, make the changes, run the check command, and suggest a commit message that carries the verdict line. Say
where the run folder is, and leave it for the user to remove.
