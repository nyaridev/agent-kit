# The ablation eval

## Contents

- prereg.json
- Agent command
- Tasks, rubric and probes
- Isolation
- Leak audit
- The comparison rule
- Gate 2 report
- Gate 3 report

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
| `protected_text` | Guardrail lines inside a file that conditions replace, by file. `prepare` refuses a condition missing one (wrapping doesn't matter) and a file that doesn't load on its own. |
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
  probes need, already states one, the line about it is untested by this task: count it as uncovered at gate 2.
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

- **Opened counts** per text file and condition. `absent` means the file isn't in that condition. Files that load on
  their own (root, folder and path-scoped rules, and what they import) reach the agent without a read, so they're never
  listed as unopened: only the ablation shows what they're worth.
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

## Gate 2 report

Show each condition, guardrails, uncovered material, prompt, probes, rubric, comparison rule and resource limits.
Obtain approval for preparation and execution separately if only part is requested. The runner assumes reviewed
inputs and an externally isolated environment. Never invoke setup to prove it is safe.

## Gate 3 report

Show the actual scores, costs, limitations and evidence for each proposed edit. An unread file stays in place.
No verdict applies changes. Ask only for supported changes, with affected paths and acceptance checks.
