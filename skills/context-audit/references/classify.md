# Inventory and classification

## Scope the inventory

1. Check Git status for local changes. Keep them intact. For a plain directory or a strict
   no-write request, inspect the scoped text directly and report in chat. Note gaps in coverage.
2. In Git, use Python 3.10+ and a fresh scratch folder outside the repo.
   Run `python <skill>/scripts/inventory.py scan <repo> --out <new-folder>`. The scanner lists
   Markdown files and writes `claims.tsv` with a row per list item, paragraph, table row or code
   block. Check the original file for context and truncated claims.
3. Exclude shipped skills, prompt templates, fixtures, vendor and framework content unless
   specifically requested. Keep human records such as ADRs and changelogs outside the cuts.
   Check active references to them. Name relevant parent or user guidance as external context.
4. Review the file list. Use `--exclude <glob>` for exceptions and `--include <glob>` for missed
   agent docs. Exclusions also apply to imports. Rescan into a fresh folder if scope changes.

## Estimate exposure

These are conventions inferred from paths and frontmatter. Check the actual project's routing
before claiming an agent sees a rule. The scanner follows local `@imports` within scope.
A missing link or unavailable skill can make a short direction more urgent than a long file.

| Load | Likely use |
|---|---|
| `always` | Root instructions and discovered descriptions at startup |
| `folder` | Nested instructions when working in that folder |
| `path` | Rules scoped by `paths:` |
| `skill` | Skill body when selected |
| `on-call` | Command or subagent body when invoked |
| `on-demand` | References, project knowledge and other docs opened as needed |
| `record` | Decision history, excluded from claim classification |

## Classify claims

Read the cited source. Execute a command only when safe and authorized. Check scope, supported
versions and exceptions before declaring a conflict. For a mixed claim, classify once by the
most consequential part and note what else to keep or change. Account for each duplicate.

| Class | Decision |
|---|---|
| `guardrail` | Keep safety and approval boundaries explicit. Preserve them in every trial. |
| `stale` | Cite the contradiction and the verified correction. Retire obsolete active directions while preserving history. |
| `restates` | Show where the same fact is obvious at the point of use. Check what would be lost before cutting it. |
| `enforce` | Name a reliable check for a recurring risk and what it misses. See [checks](enforce.md). |
| `judgment` | Preserve decisions, exceptions, recovery steps and task routes that change what an agent should do. Note uncertainty. |
| `crutch` | Replace a redundant ritual or vague booster with the actual outcome when known. Preserve meaningful ordering, budgets and approvals. |
| `out` | Non-instructional text such as headings or human notes. An essential route is an instruction. |

For example, “be extra careful with migrations” may hide a specific requirement to read old
files. Verify the requirement before rewriting it. A direction to read a recovery guide before
changing exports can be the only way an agent finds the exception for offline files.

## Check coverage

Write `classes.txt` beside `claims.tsv` with one line per claim or range and evidence for
stale or redundant claims. For example,

```text
1 out introductory note
2-6 restates layout table matches the tree
7 stale says `npm test`; package.json has only `vitest`
8,13 enforce no console.log: eslint no-console (same rule in AGENTS.md and .agents/rules/style.md)
9 guardrail never push to main
10-12 judgment export recovery and offline exception
```

Run `python <skill>/scripts/inventory.py summarize <claims.tsv> <classes.txt>` until every
claim is classified exactly once. File sizes include Markdown syntax. Estimated startup bytes
include full files classified as always loaded plus descriptions of other skills and commands.
Claim bytes cover extracted text and can differ from file sizes. A class alone predicts no savings.

## Report

Lead with the most consequential mistakes, evidence and proposed changes. Group duplicate
rules and name the authoritative location. Show which safeguards and local decisions remain.
For proposed checks, give the mechanism, existing entry point and any limits.

Include scoped files and sizes, startup estimate, exclusions and uncertainties. Keep long tables
in the approved scratch output. After authorized edits, compare like-for-like scans with the
same scope and options. Distinguish the file size change from estimated startup exposure.
Only a behavioral study can measure effects on task results.
