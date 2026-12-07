# Changelog

## Unreleased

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
  `sources.md`; git-ignored `_sdk/`, `_data/`, `_external/`; `.claude/rules` and root launchers), M1 recon ending with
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
  and replaced. Projects get `.claude/rules/methods.md`, a table of the fastest known way to do each recurring job;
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
