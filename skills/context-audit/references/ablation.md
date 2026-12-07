# The ablation eval

## Contents

- prereg.json
- Agent command
- Tasks, rubric and probes
- Isolation
- Leak audit
- The prune rule
- Gate 2 report
- Gate 3 report

## prereg.json

The run folder holds `prereg.json` and everything it names. Paths are relative to the run folder; `text_files`, `drop`,
`replace` keys and `protected` are relative to the repo. A path can be a folder (a whole skill).

```json
{
  "repo": "../../code/shop",
  "base": "HEAD",
  "text_files": ["AGENTS.md", "CLAUDE.md", ".claude/rules/api.md", ".claude/rules/safety.md",
                 ".claude/skills/release-notes", "docs/architecture.md"],
  "protected": [".claude/rules/safety.md"],
  "protected_text": {"AGENTS.md": ["Never run migrations against the production database."]},
  "covered": ["docs/architecture.md"],
  "conditions": [
    {"name": "C", "drop": [".claude/rules/api.md", ".claude/skills/release-notes", "docs/architecture.md"],
     "replace": {"AGENTS.md": "conditions/minimal-AGENTS.md"}},
    {"name": "B", "drop": [".claude/skills/release-notes"],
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
  "agent": {"cmd": ["claude", "-p", "--model", "{model}", "--output-format", "stream-json", "--verbose",
                    "--max-turns", "80", "--max-budget-usd", "3", "--no-session-persistence",
                    "--permission-mode", "acceptEdits",
                    "--allowedTools", "Bash", "Read", "Edit", "Write", "Glob", "Grep", "Skill"],
            "model": "<the model the user works with>", "timeout": 1800},
  "judge": {"cmd": ["claude", "-p", "--model", "{model}", "--output-format", "json", "--max-turns", "3",
                    "--no-session-persistence"],
            "model": "<a different model>", "timeout": 600}
}
```

| Field | Meaning |
|---|---|
| `repo`, `base` | The repo, and the commit every snapshot comes from. The tree must be clean. |
| `text_files` | Every path under test. A condition may change only these. |
| `protected` | Guardrails: in every condition, never dropped or replaced. |
| `protected_text` | Guardrail lines inside a file that conditions replace, by file. `prepare` refuses a condition missing one (wrapping doesn't matter) and a file that doesn't load on its own. |
| `covered` | On-demand files the tasks need. One never opened in any run of the largest condition is dropped. `prepare` refuses files that load on their own (root, folder and path-scoped rules): no transcript shows those read. |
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

- The default runs Claude Code headless. `claude` has to be on the PATH of the shell that runs the script. Check the
  flags against `claude --help` for the installed version; the pilot run catches a wrong one. `--max-budget-usd` caps
  each run's cost, and `--no-session-persistence` keeps the runs out of the user's session history. Keep
  `--allowedTools` last: it takes every argument after it.
- Set the turn and cost caps at gate 2 with plenty of headroom; they're locked with the rest. The pilot only confirms
  it stayed well under them: one that comes near a cap is a setup problem, so start a new run folder with higher caps.
  A run that hits a cap is scored as it stands and the scorecard flags it, because a cap that binds more in larger
  conditions (more text to read) skews the result.
- Allow `Skill`, or the conditions that have skills can't use them. Leave subagent tools out: their reads don't show
  in the transcript.
- The runs use real tools in throwaway copies. Name the tools and permission mode in gate 2.
- The judge model must differ from the agent's model (`prepare` refuses otherwise), so its blind spots aren't the
  agent's.
- Every run also loads the user's own instructions and skills from their agent config. That's the same in every
  condition, but if it overlaps the text under test it shrinks the measured effect: name it in the report. An agent
  that reads its config from another folder (Claude Code reads `CLAUDE_CONFIG_DIR`) can start clean, at the cost of
  signing in there.
- Another agent CLI works if it runs a prompt headless in the current folder. The audit reads Claude Code's
  `stream-json` transcript; with another format it finds nothing, and the report says the leak audit wasn't possible.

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
  refuses a probe the agent could already see, and one that passes before the task or fails on the reference.

## Isolation

What `prepare` and `run` do, and why:

- Snapshots come from `git archive` of the base commit: no history, branches or untracked files.
- Each run gets a fresh copy in a new temp folder, away from the run folder, so an agent that looks around can't find
  the probes or the key. The copy is a new repo with one commit whose author, date and message are the same in every
  condition, and the copy's folder name is random.
- The run folder must sit outside the repo, so the repo's instruction files never load from a parent folder.
- Runs go in random order, a few at a time (`--jobs`, default 3), so time of day and rate limits don't line up with a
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

## The prune rule

`score` adds up each condition's per-task medians, starts from the smallest condition and moves to a larger one only
when it beats the best so far by at least `margin`. A tie keeps the smaller one. Then `covered` files never opened in
any run of the largest condition go too.

Three replicates are noisy, so the rule leans toward less text: text stays only on a clear win. When the user wants
more certainty, raise `replicates` in the pre-registration before the runs, never by adding runs after looking.
`prepare` refuses a run folder that already has runs, so a changed plan always starts in a new folder.

## Gate 2 report

1. **Conditions:** a table of name, what it holds, and its text bytes (from `prepare`).
2. **Tasks:** one line each: where it came from, the probes (count and points) and rubric items.
3. **Rule:** the exact sentence, with the margin.
4. **Uncovered text:** text under test that no rubric item or probe would show, so the rule drops it. For each, the user
   can let it go, add a task that exercises it, or keep it unjudged in every condition (out of `text_files`, or in the
   smaller conditions' files too).
5. **Runs:** agent runs and judge calls, the tools, permission mode and caps they use, and a rough time and cost per
   run that the pilot will measure.
6. **Constant context:** what loads in every condition from outside the repo.

Ask for approval of the pilot and, if its cost fits, the full run.

## Gate 3 report

1. **Scorecard:** the table from `scorecard.md` (scores with ranges, text bytes, tokens, time, cost).
2. **Verdict:** the sentence from `scorecard.md`.
3. **Helped or hurt:** two to five lines on the rubric items and probes where conditions differ.
4. **Never opened**, and **leaks**, each in a line or a short list.
5. **Changes:** the files to drop or replace, and one check per recurring failure.

Ask for approval before changing the repo.
