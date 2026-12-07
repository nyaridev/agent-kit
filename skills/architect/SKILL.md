---
name: architect
description: Plan a project's architecture, record it as ADRs in docs/adr/, turn every rule a machine can check into an automated check (file size, module boundaries, file layout, rule paths), keep the agent rules short, then build or migrate it one approved milestone at a time. Use when starting a new project, when asked to design, plan, restructure, clean up or improve the architecture or structure of an existing project, when writing or updating ADRs, when setting up architecture checks or lints, when architecture rules have grown long or drifted from the code, or when a codebase has grown messy and needs a clear direction.
argument-hint: "[what to build, or what to restructure]"
---

# Architect

Turns a project idea or an existing codebase into a clear architecture: a few ADRs, checks that enforce every rule a
machine can, a short set of rules for the rest, and a milestone plan that is built one approved milestone at a time.

## Principles

- **Clear over clever.** One direction, stated in one sentence, that a newcomer can follow without asking.
- **As small as the project.** The smallest architecture that holds the project's real scope. No layers, patterns or
  extension points for needs nobody has named.
- **One system at a time.** Design, build and migrate one system per milestone, and split a large system into
  several. Never leave two half-done, and never build the whole project in one go.
- **The cheapest check that proves it.** Design each part so it can be checked without starting the whole program.
  Before any job that repeats, count what it will cost and pay the startup once: one process walks every case, never
  one launch per case. When a method turns out slow, stop, find a faster one and record it
  (`references/methods.md`).
- **A check beats a sentence.** Whatever a linter, type, test or script can enforce becomes that check, proved to fail
  on a planted mistake, with a failure message that names the fix (`references/checks.md`). Agents skim prose; they
  can't skim past a failing check.
- **Every line earns its place.** Each fact lives once: reasons in the ADRs, limits in the checks, the rest in the
  rules. A line that restates the code, a config or another file goes, and so does one that wouldn't change what an
  agent writes.
- **The project's other rules stay.** This skill owns architecture and code-organization rules only. Commands, git,
  testing and style rules are left as they are; flag a restated or stale line there in one line, and change nothing.

## Phases

| Phase | Files | Ends with |
|---|---|---|
| 1. Understand | read only | the scope and size are known |
| 2. Design, in three passes | read only | a draft in your head |
| 3. Present | read only | the user approves the plan |
| 4. Record | checks, docs and rules | checks proved to fail, then ADRs, overview and rules on disk |
| 5. Build | code | each milestone done and approved before the next |

**Create or edit no file before the user approves in phase 3.** Reading, searching and counting lines are fine.

## 1. Understand

- **New project:** from the request, settle what it does, its platform and stack, who uses it, and its rough size.
- **Existing project:** read the README, `AGENTS.md`/`CLAUDE.md`, every rules folder (`.claude/rules/`,
  `.cursor/rules/`, `.cursorrules`, `.github/copilot-instructions.md`), `docs/`, any existing ADRs, the folder tree,
  the package manifests, and the line counts of the largest source files. Note what the code does well and what hurts,
  and how it is built and tested and how long that takes: a slow loop is a design problem to fix. Read the tree,
  manifests and counts first, then only the files a decision depends on.
- **Existing agent text:** list each agent-facing file with its size and how it loads (always, by path, on demand).
  Sort every architecture, structure and code-organization line in it as restates, stale, check or judgment
  (`references/rules-wiring.md` → Replacing old rules).
- **Size the project.** It decides how much you write:

  | Size | Looks like | ADRs | Rule files |
  |---|---|---|---|
  | Small | a script or single-purpose tool, a handful of files | 1 | 1–2 |
  | Medium | an app or game with a few systems | 1–3 | 2–4 |
  | Large | many systems, several contributors or packages | one per real decision | one per topic |

  When the request and the code don't make the size clear, ask the user one question about scope (with options:
  what it must do now, what is planned next) instead of guessing big.

## 2. Design in three passes

Do all three passes before showing anything.

1. **First pass: the design.** The modules or layers and what each owns; which may depend on which; where state
   lives; how data flows; the folder layout and naming; how files are organized inside
   (`references/code-organization.md`). Use the stack's own conventions and whatever the project already does well
   before inventing anything.
2. **Second pass: the critique.** For each part, name what it gains, what it costs, and what would break it. Cut
   anything that serves no current or clearly planned need. Check that every new file has one obvious home, that the
   layers fit the project's size, that a newcomer could follow it, and that each part can be checked without
   starting the whole program (`references/methods.md` → Design for a fast check). Give each rule its form: a check
   when a machine can tell right from wrong, text only when it can't (`references/checks.md`).
3. **Third pass: the future.** Walk three realistic future additions through the design (a new feature, a new system
   or screen, a new data source or platform). Each must land in one obvious place without touching unrelated modules.
   When one doesn't, fix the design. Add an extension point only where a named need requires it. These walkthroughs
   become the "How to add" recipes in the rules.

Settle on one recommended design. Don't hand the user a menu: other options go in each ADR's "Options considered".

## 3. Present and get approval

The user has to read and judge this plan, so keep it to one screen: about 40 lines for a small project, 80 for a large
one. A long plan hides the decisions that matter. The reasoning from the three passes goes into the ADRs in phase 4,
not into this message, and every list below is one short line per item. Show in chat:

1. **Direction:** one sentence, then up to 3 lines of summary.
2. **Folder tree:** the top two levels, with a short comment on each.
3. **Decisions:** one line per ADR: title, the decision, and its main trade-off.
4. **Checks:** the one command, then one line per check: what it fails on and what runs it (`references/checks.md`).
   For an existing project, one more line: what goes on the allowlist and which milestones clear it.
5. **Rules:** one line per rule file, by its full path (`.claude/rules/architecture/overview.md`…): what it covers and
   which files it applies to. Always include `overview.md` and `code-organization.md` (`references/rules-wiring.md`).
   Rules hold only what the checks can't catch.
6. **Replacements** (existing projects): the old architecture lines by class: dropped as restated or stale, turned
   into checks, or carried into the new rules or an ADR (`references/rules-wiring.md` → Replacing old rules). A short
   table works well.
7. **Milestones:** M0 with its numbered steps, since approval covers it. Later milestones get one line each with their
   goal and how it will be checked; their steps are shown before each one starts (`references/milestones.md`).
8. **Future needs the user named** (sync, multiplayer…): one line each on where they will land. Leave the other
   walkthroughs for the ADRs.
9. **Where the checks run:** ask whether the command also runs in CI or a pre-commit hook
   (`references/checks.md` → Running it elsewhere), with your pick first.

Add assumptions only when they change the design, at most three lines. Ask for approval. Revise and show the plan again until the user approves it. Approval covers phase 4 and M0. Every
later milestone needs its own yes.

## 4. Record

1. **Checks first:** `references/checks.md`. Prove each one fails on a planted mistake with a message that names the
   fix, then remove the plant.
2. **ADRs and the overview:** `references/adr.md`. Each decision is its own `docs/adr/NNNN-<title>.md`, and
   `docs/adr/README.md` is the one general file (summary, ADR index, milestone tracker).
3. **Rules** and how they connect to `AGENTS.md`: `references/rules-wiring.md`. Write only what the checks don't
   enforce, within the budget, then run the check command: its agent-text check confirms every path and glob.
4. **Replace old architecture rules** as shown in phase 3. Never delete an ADR: mark the old one superseded.

## 5. Build, one milestone at a time

Follow `references/milestones.md`:

1. Before each milestone after M0, show its steps and wait for a yes. Say how it will be checked: the cheapest check
   that proves it, and for a check over many cases, the count, the time for one and the single run that covers them
   all (`references/methods.md`).
2. Do the steps in order. Touch only the system this milestone is about.
3. Watch the cost as you go. When a step is mostly startup, or you wait on it a third time, or the user says it's
   slow, stop and find a faster method before continuing, then record it in `AGENTS.md` → Working methods.
4. Finish with the done checks: it builds or runs, tests pass, the check command passes with its allowlist no longer
   than before, and the tracker is updated.
5. Report what changed, what was slow and what replaced it, and suggest a commit message. A mistake that came up
   twice gets a check, not a new rule line (`references/checks.md`). A lesson that would help on any project goes in
   as one line for the skill (`references/methods.md` → Improving this skill). In the same message, show the next
   milestone's numbered steps and ask for a yes, so the user can approve it in one reply.

When the work turns up something the plan didn't cover, stop. Propose an ADR change (a new ADR, or a superseding one)
and get a yes before coding around it. When the user changes direction, update the ADRs, checks and rules first, then
the code.

## Code organization

Every file written in phase 5 follows `references/code-organization.md`: the size limit (aim for 1000 lines or fewer,
never more than 1200), one responsibility per file, and a fixed section order with short divider comments. Phase 4
turns the size limit and the layout into checks and writes the skeleton and how to split into the rules.
