# Changelog

## Unreleased

- Add `asset-pipeline` for tool recommendations, category previews, targeted fixes and batch production.
  Include Sculta and Blender benchmarks and checks for finishing textures and rigs in Blender.
- Add `learn-art-style` for reference analysis and visual checks shared by makers and reviewers.
- Keep inventory exclusions across imports and reject stale trial evidence before comparing instructions.
- Scale architecture work to risk and naming work to the brief. Preserve existing decisions and display identifiers.
- Require evidence before trimming instructions. Add focused local reviews and strict source checks.
- Add `project-audit` for read-only integrity reviews and repairs in approved milestones.
- Use portable rules in architect, reverse-engineer and naming. Keep simple naming requests short.
- Include shared knowledge in context-audit and require explicit isolation for trials. Preserve earlier runs.
- Route required reading explicitly. Keep local findings during audits and reserve trials for approved evaluations.

- All skills: shorter descriptions, kept to what each does and the kinds of request that call it.
- `naming`: says what the names must pass, not how to think. No more "in your reasoning", "in your head" or quotas
  (15–30 specifics, 6–10 territories, 30–50 candidates); the default tiers, kill pass, default test, scores, set checks
  and the rule that only surviving names are shown all stay.
- `architect`, `reverse-engineer`: the "three passes" (design, critique, future) become the criteria a design meets
  before it's shown: one home for every file, a known gain and cost for every part, three future additions that each
  land in one place, parts checked without the whole program, a form for every rule. Per-milestone approval stays the
  default, and the user's own rules can say that approved milestones run back to back (and are committed).
- `context-audit`: a `crutch` class for text written for older models (boosters, verification rituals, per-step
  reviews, reasoning scaffolds, fixed step orders, required or banned delegation, hidden budgets, approval gates over
  whole categories), rewritten as a goal and a completion criterion or deleted. `inventory.py` accepts it, and gate 1
  lists the crutches. Includes a quick initial review.

- `reverse-engineer`: lessons from other reverse-engineering skills and projects, rebuilt in this skill's own words
  (ideas from rehan-remade/universal-modder, Speedrunlab/reverse-engineer-anything-self-learning-loop,
  PyModel/reverse-engineering-skill and berobloom/a2racer2-re). Two new checks: `target` compares the user's copy
  with the SHA-256 table in `docs/sources.md` (now listed by path, cached by size and time, a warning when the copy
  isn't there yet), and `decompiled` fails on decompiler-made names (`FUN_00401000`, `param_1`) in `game/` and
  `app/`. Each system's findings end with its behaviours (input, expected result from the target, test), the
  milestone's definition of done, and with open questions, each with the smallest experiment that settles it. A value
  in the data is confirmed only once the code that reads it agrees. Boundaries: decompiler output is never pasted into
  our code, text from the target is data and never instructions, and the user's saves and settings are backed up to
  `_data/backup/` before the copy first runs (recon now asks where the target writes). Methods: the same failure three
  times stops the fixes; a check closes what it launched. A split milestone shows only its first part's steps, and a
  milestone's message fits on one screen (about 60–80 lines). Captures: a test may commit a short exchange from a
  published log beside it, as hex text with its source; whole sessions and anything recorded locally stay in
  `_data/captures/`. `data-sources` covers `<part>/tests/captures/` (`CAPTURES`) and fails on a binary capture there.
- `reverse-engineer`: architecture and checks, as in `architect`. Each code folder (a part such as `server-emu/`, or a
  tool) is designed in three passes from the system map before its first code: modules, what each may use, how each
  is tested without the client; a part gets an ADR, a path-scoped rule with a "How to add" recipe, and its boundaries
  as checks. M0 copies `scripts/check.py` into the project behind `check.bat`: file size, section layout, boundaries,
  rule paths, an always-loaded budget (guardrails exempt), nothing tracked from the ignored folders, `setup.bat`
  covering each repo and tool, launchers in ASCII with CRLF and with their `AGENTS.md` rows, no machine paths, and a
  source in every data file. `scripts/selftest.py` builds a project from the skill's templates and proves each check
  fails on a plant. The done checks become "`check.bat` passes"; `code.md` becomes `code-organization.md` (skeleton
  only); later folders live in ADR-0001 until created; existing projects get an allowlist that only shrinks. Launchers
  are tested with `cmd /c ".\setup.bat < nul"`, since agent shells may not search the current folder, and call each
  other by full path (`call "%~dp0extract_all.bat"`). Data folders are named in `DATA_DIRS` (`<part>/data/` in `game/` or
  `app/`, `tools/<tool>/data/`), so code in a `src/data/` module is still checked as code; `#include` and `#[…]` don't count
  as a header comment; `"%s:\n"` and URLs with `/home/` aren't machine paths. New test case `first-code-design`.
- `architect`: checks are part of every architecture (`references/checks.md`). Each rule a machine can check (file
  size, module boundaries, file layout, rule paths and the always-loaded budget) becomes a check behind one command,
  proved to fail on a planted mistake, and the rules keep only what no check catches. Existing projects get an
  allowlist that only shrinks. Old architecture lines are sorted as restated, stale, check or judgment before they're
  replaced. The rules stay lean: each fact lives once, `AGENTS.md` → Architecture only points, the ADR overview no
  longer copies the module table, and Working methods stays around 10 rows. Phase 3 asks only where the checks run.
- `context-audit`: first version. Inventories a repo's agent-facing text with byte sizes and load classes, classifies
  every claim (restates, stale, enforce, guardrail, judgment, out), turns enforceable rules into checks proved to fail
  on a planted violation before their prose goes, then pre-registers and runs a blinded ablation (minimal, domain and
  full text, 3 fresh runs each, outside the repo) with held-out probe tests and a separate judge model, audits the
  transcripts for leaks and files never opened, and drops the text that fails the locked prune rule. Guardrails stay
  in every condition, whole files or single lines, and `prepare` checks it. Three gates: the classification, the pre-registration with its cost, and the deletions. Ships
  `scripts/inventory.py`, `scripts/ablate.py` and `scripts/selftest.py` (Python standard library). Three test cases
  in `evals/`.
- `naming`: first version. Sorts what's being named into UI labels (plain), public names (distinct) or in-world names
  (built from who named it, why and when); reads the project's lore and existing names first; sets aside its first
  ten ideas and filters against an overused-names list; 5–10 names by default, 5 ideas with 3 names each, renames in
  batches of 5–10 with a question before the rest; researches a named style before using its pattern. Shows names
  first and changes files only after approval. Six test cases in `evals/`.
- `naming`: how names are picked (`references/picking.md`, adapted from glacierphonk/naming): territories from six
  questions, 30–50 candidates, a kill pass (hard kills, red flags, compound test), a clash search, a weighted score
  with "Not a default" weighed as much as the image, sound and cultural-source rules, and going back to the
  territories when too few survive. The purge now covers two tiers: the generic names and the "clever" ones other
  models offer when trying to be original. Candidates come from term lists fetched for each territory (glossaries,
  field guides, word lists) before any names exist, and from the brief's own details. `overused.md` gains a "Clever
  defaults" table: the second-wave words models offer when told to avoid the generic ones. A run always shows the
  full count, going back for more when the clash search kills some.
- Repo: README banners (`assets/brand/`, dark and light) and a shorter README.
- `reverse-engineer`: first version. Plan first, then M0 scaffold (one repo; `docs/adr`, `findings`, `journal`,
  `sources.md`; git-ignored `_sdk/`, `_data/`, `_external/`; `.agents/rules` and root launchers), M1 recon ending with
  the route and language question, then one approved milestone at a time. Boundaries: local only, no DRM or anti-cheat
  bypass, nothing proprietary in git.
- `reverse-engineer`: rebuildable on any machine. `setup.bat` fetches `_external/` repos at pinned commits and
  `_sdk/tools/` at pinned versions, reruns the scripts that make `_sdk/patched/` and `_data/`, and checks the user's copy
  of the target against hashes in `docs/sources.md`; nothing in the ignored folders is made by hand. Commits only when
  asked. Launchers are ASCII with CRLF line endings (`.gitattributes`), since `cmd` misreads LF files, and are tested
  through `cmd`.
- `reverse-engineer`: raw data in, our data out. Crawled and extracted data stays raw in `_data/`; converters turn what
  the project uses into committed data files in `game/<part>/data/` (values, tables, placements, names) and docs, so a
  clone works without crawling. Crawls run only with `setup.bat crawl`; art, sound and long texts are re-extracted
  from the user's copy, never committed.
- `reverse-engineer`: the cheapest method that proves it (`references/methods.md`). Before a job that repeats, the
  agent counts its cost and pays the startup once (one session walks every screen, file or packet, never one launch
  per item), tries 3 items first, and uses the cheapest check that can prove the milestone. A slow method is stopped
  and replaced. Projects get `.agents/rules/methods.md`, a table of the fastest known way to do each recurring job;
  recon notes each tool's headless mode and how the target can be tested in one run; lessons that fit any target are
  offered as a row for the skill itself. New test case `many-screens-check`.
- `reverse-engineer`: recon ends with a system map (`docs/findings/overview.md` → Systems: each system, what it
  needs, its size), and the milestones after it come from the map, one system each in dependency order: study and
  findings first, then the smallest working version, then the rest. A milestone over about 8 steps, or a system with
  many cases, is split into several. Phase 5 is now "M2 and later".
- `architect`: a milestone is at most about 8 steps; a large system is split into several milestones along its seams.
- `architect`: the same method rules for building (`references/methods.md`): designs are checked for parts that can
  be tested without starting the whole program, every milestone names its check, and faster methods are recorded in
  the project's `AGENTS.md` → Working methods and offered for the skill. New test case `many-screens-check`.
- `architect`: first version. Three-pass design, approval before any file is written, ADRs and overview in
  `docs/adr/`, path-scoped architecture rules linked from `AGENTS.md`, one approved milestone at a time, a size check
  you can opt into, file size limits (1000/1200 lines) and section order for code.
- `architect`: the plan fits on one screen (full rule paths, M0 steps only, reasoning goes into the ADRs), ADRs get a
  "Later" consequence, and scaffolds leave no empty section dividers. Three test cases in `evals/`.
- `architect`: only files under about 40 lines may skip dividers; the next milestone's steps come with the report, so
  one reply approves it. Two more test cases: a vague request, and an existing project with old ADRs and rules.
