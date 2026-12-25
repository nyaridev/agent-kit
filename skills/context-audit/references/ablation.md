# Compare instruction sets

Use this workflow only for a requested evaluation. For supplied results, go straight to
[the comparison rule](#the-comparison-rule). Keep inconclusive evidence and stop there.

## Plan before running

Use Python 3.10+ and a clean, approved commit. Draft in chat or an approved fresh private
folder outside the repository. Review commands and adapters as code. Use an externally
isolated headless agent with a full tool transcript. Session subagents and summaries
cannot establish isolation or coverage.

1. Choose one or two representative tasks with held-out probes and an objective rubric.
   Set the margin and replicates before any run. Keep the model, tools, task and limits fixed.
2. Vary only the text under test. For a three-way study, start with the minimum (C), add
   relevant domain guidance (B), then compare the full baseline (A). Keep unrelated and
   unexercised guidance, its routes, the check command and all safeguards constant.
3. Protect whole files with `protected` and required passages in replaced files with
   `protected_text`. Verify how agents reach them in every condition. The runner checks
   recognized local imports and load scopes. Verify runtime behavior separately.
4. Show the conditions, prompts, rubric, probes, comparison rule, protections and coverage
   gaps. Give task × condition × replicate counts, judge calls, preparation and probe costs,
   duration, storage, retries, tools, isolation and data transfers. Get explicit authorization
   before preparation, setup, runs or grading. Honor narrower approval.

## Run the approved steps

Use `python <skill>/scripts/ablate.py` with the following arguments in order.

1. `prepare --approved-isolated <prereg.json>` verifies snapshots, protections and probe
   outcomes before and after the reference change. Stop on failure.
2. `run --approved-isolated <prereg.json> --pilot` counts toward the total. Check transcript
   coverage, isolation, diff and projected cost. Stop on failure or if limits would be exceeded.
3. `run --approved-isolated <prereg.json>` completes remaining attempts. Repeating can retry
   failed runs within budget. A changed setup or task requires a fresh study.
4. `audit <prereg.json>` identifies outside reads, missing coverage and context differences.
   Resolve suspected leaks before sharing any material with a judge.
5. `grade --approved-isolated <prereg.json>` sends reviewed artifacts to the separate blind judge.
6. `score <prereg.json>` writes `scorecard.md` and `verdict.json`. Check the evidence below.

## prereg.json

The run folder holds `prereg.json` and everything it names. Only `repo` may refer outside the run folder among input paths. Other input files are relative to it. `text_files`, `drop`,
`replace` keys and `protected` are relative to the repo. A path can be a folder (a whole skill).

```json
{
  "repo": "../../code/shop",
  "base": "HEAD",
  "text_files": ["AGENTS.md", ".agents/rules/api.md", ".agents/rules/safety.md",
                 "docs/architecture.md"],
  "protected": [".agents/rules/safety.md"],
  "protected_text": {"AGENTS.md": ["Never run migrations against the production database."]},
  "covered": ["docs/architecture.md"],
  "conditions": [
    {"name": "C", "drop": [".agents/rules/api.md", "docs/architecture.md"],
     "replace": {"AGENTS.md": "conditions/minimal-AGENTS.md"}},
    {"name": "B",
     "replace": {"AGENTS.md": "conditions/minimal-AGENTS.md"}},
    {"name": "A"}
  ],
  "tasks": [{
    "id": "discounts",
    "prompt": "tasks/discounts.md",
    "start_patch": "tasks/discounts.start.patch",
    "reference": "tasks/discounts.reference.patch",
    "setup": "npm ci",
    "probes": "probes/discounts",
    "probe_cmds": [
      {"name": "unit", "cmd": "npx vitest run src/checkout/discounts.test.ts", "points": 4},
      {"name": "expired-code", "cmd": "npx vitest run src/checkout/discounts.edge.test.ts", "points": 2}
    ],
    "rubric": [
      {"id": "r1", "text": "The discount is applied in src/checkout/pricing.ts, not in the UI", "points": 2},
      {"id": "r2", "text": "Input from the request is validated with the shared schema in src/api/schema.ts", "points": 2}
    ],
    "artifacts": []
  }],
  "replicates": 3,
  "rule": {"margin": 2},
  "agent": {"cmd": ["<isolated-agent-adapter>", "{model}"], "model": "<agent>", "timeout": 1800},
  "judge": {"cmd": ["<isolated-judge-adapter>", "{model}"], "model": "<judge>", "timeout": 600}
}
```

| Field | Meaning |
|---|---|
| `repo`, `base` | The repo, and the commit every snapshot comes from. The tree must be clean. |
| `text_files` | Every path under test. A condition may change only these. |
| `protected` | Guardrails: in every condition, never dropped or replaced. |
| `protected_text` | Guardrail lines inside a file that conditions replace, by file. `prepare` refuses a condition missing one (wrapping doesn't matter) or losing its original automatic route. |
| `covered` | On-demand files the tasks need. Non-use is a coverage gap only. `prepare` refuses files that load on their own (root, folder and path-scoped rules): no transcript shows those read. |
| `conditions` | Smallest first. `drop` removes paths; `replace` swaps a file for one in the run folder. |
| `tasks[].prompt` | What the user would type, word for word. |
| `tasks[].start_patch` | Applied to every copy before the base commit, the same in every condition. Must not touch `text_files`. |
| `tasks[].reference` | A solution applied on top of the start. `prepare` checks the probes pass with it. |
| `tasks[].setup` | Shell command run in each copy before the base commit (installs). |
| `tasks[].probes` | Held-out files copied into the copy after the agent finishes, at the same paths. |
| `tasks[].probe_cmds` | Shell commands run after the probes are copied in; exit 0 earns the points. |
| `tasks[].rubric` | Items the judge scores from the blinded diff, 0 to `points` each. |
| `tasks[].artifacts` | Globs of built files to show the judge beside the diff. |
| `replicates`, `rule.margin` | Runs per condition and task, and the margin in points. |
| `agent`, `judge` | Command templates. `{model}` is replaced by `model`; the prompt goes on stdin unless an argument holds `{prompt}`. |

## Agent command

- Supply reviewed adapters accepting prompts on stdin. The agent emits JSON lines, one object per line.
  Include exactly one `{"type":"system","subtype":"init"}` with context lists and working directory,
  tool events in the adapter format, and exactly one `{"type":"result","subtype":"success"}` for a completed run.
  A non-success result, missing event or malformed record makes the comparison inconclusive.
  Normalize tool calls to `{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Read","input":{"file_path":"AGENTS.md"}}]}}`.
  Include tool names and full arguments. If the adapter cannot expose the relevant reads, stop at the pilot.
  The judge returns rubric JSON. Test the format with a pilot before relying on transcript coverage.
- Obtain explicit user approval for every session count, command, budget, tool and external data transfer.
  Run only inside an isolated environment without access to personal files, credentials or other projects.
  The flag `--approved-isolated` records this confirmation. It does not create a sandbox.
- After a retry, repeat the audit and verify the reviewed bundles before grading. A grade is reusable only
  for the same task and blinded content. Any additional judging must fit the approved budget.
- Prior outputs and trial directories stay on disk. Include their storage cost in the plan.
- Use different agent and judge models. Keep concurrent jobs at one unless explicitly approved.

## Tasks, rubric and probes

- **Representative:** the kind of change people make here most, touching the files the text under test is about. A
  task the text doesn't cover can't show what the text is worth.
- **Replay a real commit** where you can. Pick a recent one that added a feature or fixed a bug with tests, under about
  300 changed lines, whose files haven't changed since (`git diff <sha> HEAD -- <files>` prints nothing). With `S` its
  source files and `T` its test files, neither in `text_files`:
  1. `git diff <sha>^ <sha> -- S > tasks/<id>.reference.patch`
  2. `git diff <sha> <sha>^ -- S T > tasks/<id>.start.patch` (takes the change and its tests back out)
  3. Copy each file in `T` into `probes/<id>/` at its repo path.
  4. Write the prompt from the commit message or issue, the way the user would ask, with no hints from the diff.
- **The natural prompt wins over the test.** Don't add what the user wouldn't say (where the code goes, which helper
  to use): a prompt that states a decision leaves the text about it nothing to show. When the natural ask, or a name the
  probes need, already states one, the line about it is untested by this task: report it as uncovered.
- **Or a fresh task:** write the reference solution and the probe tests before any run.
- **Stress the edges.** Split probes so partial work earns partial points, and add at least one for an edge case or a
  failure path, and one for the case the text under test is about.
- **Rubric:** 3 to 6 items, 1 to 3 points each, every one checkable from a diff ("validation uses the shared schema in
  `src/api/schema.ts`"). Give each judgment line under test at least one item that would show it. No item names the
  text itself: the judge never sees it. Aim for about 10 points per task, so a margin of 2 is a fifth of a task.
- **Probes stay held out:** they live in the run folder and reach a copy only after its agent finishes. `prepare`
  refuses an identical visible probe, a suite that already scores full points, or a reference that misses points.

## Isolation

What `prepare` and `run` do, and why:

- Snapshots come from `git archive` of the base commit: no history, branches or untracked files.
- Each run gets a fresh copy in a new temp folder, away from the run folder, for reproducibility. Enforce access restrictions externally. The copy is a new repo with one commit whose author, date and message are the same in every
  condition, and the copy's folder name is random.
- The run folder must sit outside the repo, so the repo's instruction files never load from a parent folder.
- Runs go in random order, a few at a time (`--jobs`, default 1), so time of day and rate limits don't line up with a
  condition.

## Leak audit

`audit.md` has three parts:

- **Opened counts** per text file and condition. `absent` means the file isn't in that condition.
  The runner infers automatic loads from the full baseline's paths, scopes and Markdown imports.
  Verify that the runtime supports those routes. A missing read alone says little about their value.
- **Reads outside the copy.** Reads of the original repo or the run folder are leaks: fix the setup and start over
  from `prepare`. Reads of system or temp paths are usually harmless; say which.
- **Context that differs:** tools, skills, commands and MCP servers each condition started with. Skill lists differ
  when a condition drops skills; anything else differing (an MCP server, a plugin) is a leak.

## The comparison rule

The declared positive margin applies to the sum of task medians, from smallest to largest condition.
A larger bundle must beat the current selection by the margin. A tie favors the smaller bundle for review.
This is a decision heuristic, not evidence that every omitted instruction is obsolete.

Use at least two replicates per task and condition. Missing, capped, ungraded or contaminated trials, changed
transcripts, ranges wider than the margin or all-zero results cannot justify edits. Inspect adapter coverage
even with a complete score. Keep the approved configuration, snapshot and outputs private and unchanged.
Use a fresh folder after correcting any flaw. Do not select only favorable reruns.

## Report and apply

Report scores and ranges, coverage, costs, leaks and failures. A comparison ranks bundles.
It cannot establish that an individual line was harmful. Retain unread and untested material.
If inconclusive, recommend no cuts from the study. Otherwise, give separate evidence and
acceptance checks for each proposed revision by path. Wait for approval before applying
any of them. Check for overlapping edits, verify agreed changes and report remaining risks.
Leave private trial files for the user.
