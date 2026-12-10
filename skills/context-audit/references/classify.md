# Classifying agent-facing text

## Load classes

When a file reaches an agent's context decides what it costs. `inventory.py scan` assigns these.

| Load | Reaches the agent | Files |
|---|---|---|
| `always` | in every session | root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.windsurfrules`; `.github/copilot-instructions.md`; `.claude/rules/` files without `paths:`; Cursor rules with `alwaysApply: true`; files these `@import`; every skill's and subagent's `description` |
| `folder` | while the agent works in that folder | nested `AGENTS.md` and `CLAUDE.md` |
| `path` | while matching files are touched | `.claude/rules/` with `paths:`, `.cursor/rules/` with `globs:`, `.github/instructions/` with `applyTo:` |
| `skill` | when the skill triggers | `SKILL.md` bodies |
| `on-call` | when a command or subagent is called | `.claude/commands/`, `.claude/agents/` bodies |
| `on-demand` | only when an agent opens it | skill references, `docs/`, `ARCHITECTURE.md`, `CONTRIBUTING.md` |
| `record` | not instructions, so no claims are split out | ADRs and decision logs |

Cut `always` bytes first: every session pays for them. On-demand text costs nothing until it's opened, but stale
on-demand text misleads whoever opens it.

**Out of scope by default** (leave out with `--exclude`, or note why it stays):

- **Product text:** skills, prompt templates or agent configs the repo ships to others. Audit those as a product, and
  only when the user asks.
- **Fixtures and test data** (`evals/`, `fixtures/`, `testdata/`): the scan skips them.
- **Vendored and third-party files**, and folders a framework owns.
- **Records:** ADRs and changelogs hold the reasons. Only check that no always-loaded file imports them.
- **Context from outside the repo** (the user's own rules, a parent folder's `CLAUDE.md`): it loads in every
  condition, so the report names it as a constant.

## Claim classes

| Class | The test | Action |
|---|---|---|
| `restates` | The code, config or tree already says it, where an agent would look (the stack in the manifest, scripts in `package.json`, a folder's purpose from its name, a signature) | delete |
| `stale` | It contradicts the code: a command that fails, a folder that moved, a version that changed | delete, or fix if its judgment still holds |
| `enforce` | A machine can decide pass or fail on any change: names, imports, sizes, formats, banned calls, required files, commands that must pass, paths that must exist | turn into a check, then delete |
| `guardrail` | It prevents a rare action that's costly or can't be undone: pushing, force-pushing, deleting data, committing secrets, touching production, spending money | keep one line in every condition, and enforce it too where possible |
| `crutch` | It steers how the agent works instead of saying what done looks like, in a way current models don't need: boosters (IMPORTANT, MUST, "be extra careful"), verification rituals ("double-check your work"), a review after every step, reasoning scaffolds ("think step by step", "in your head", a quota of ideas), a fixed order for steps whose order doesn't matter, required or banned delegation, a hidden or too-small budget, an approval gate over a whole category of actions | rewrite as the goal and a completion criterion, or delete; a real approval need is a `guardrail` |
| `judgment` | It needs taste or context no check can see: when to ask, how to trade off, what good looks like here | keep if one or two lines; the ablation decides |
| `out` | Not an instruction: a title, an intro sentence, a pointer, a note for humans | keep, or cut if it costs always-loaded bytes |

How to decide:

- **Check before you call it.** Open the file or run the command a claim names. `restates` and `stale` need evidence,
  written in the note: `12 stale no Makefile; tests run with pytest`.
- **Split mixed claims.** Enforce the part a check can catch; the rest is judgment.
- **Classify every copy** of a duplicated rule; the summary adds up what duplicates cost.
- **Pointers** ("see `docs/api.md`") are `out`. The target's own claims carry the decision.
- **Be strict about judgment.** Most style rules are a formatter or linter setting. A rule is judgment only when two
  careful engineers could disagree about a given change.
- **A crutch can hide a judgment.** "Be extra careful with migrations" carries a real point (migrations can lose
  data): keep that as judgment in one plain line, and drop the booster. In Claude Code, `/doctor prompt-audit` is a
  quick first pass for crutches.

| Claim | Class | Why |
|---|---|---|
| "This is a Next.js 14 app in TypeScript." | `restates` | `package.json` and `tsconfig.json` say so |
| "Run tests with `make test`." (there's no Makefile) | `stale` | the command fails |
| "Never import `src/server` from `src/client`." | `enforce` | an import rule in the linter, or a test |
| "Keep files under 400 lines." | `enforce` | a size check in the test run |
| "Never commit `.env`." | `guardrail` | `.gitignore` plus a deny rule; the line stays |
| "IMPORTANT: always re-read your changes before finishing." | `crutch` | a booster and a ritual; the check command is the completion criterion |
| "Ask before changing a public API." | `judgment` | no check knows which change needs asking |
| "Write clean, readable code." | `judgment` | vague; expect the ablation to drop it |

## classes.txt

One line per claim or range of claims from `claims.tsv`: the ids, the class, then a note.

```text
1 out title and intro
2-6 restates layout table matches the tree
7 stale says `npm test`; package.json has only `vitest`
8,14 enforce no console.log: eslint no-console (same rule in AGENTS.md and .cursorrules)
9 guardrail never push to main
10-12 judgment
```

`inventory.py summarize claims.tsv classes.txt` prints bytes per class and per file, and what always-loaded text
shrinks to. It exits non-zero while any claim is unclassified or classified twice.

## Gate 1 report

One screen. Leave the reasoning in `classes.txt`; show the decisions.

1. **Files:** the scan's table after scoping, and one line on what was left out and why.
2. **Weight:** claims and bytes per class; always-loaded bytes now and after.
3. **Checks to add:** a table of rule → mechanism → where it runs (the one check command).
4. **Stale claims:** each with its fix or "delete".
5. **Crutches:** each with its rewrite (the goal and a completion criterion) or "delete".
6. **Guardrails:** each one kept, with the permission or hook that will also enforce it.
7. **Judgment kept:** each reworded to one line, with where it will live (root, a path-scoped rule, a skill).
8. **Next:** that phase 3 will measure the judgment and docs that remain, at about how many runs.

End by asking for approval.
