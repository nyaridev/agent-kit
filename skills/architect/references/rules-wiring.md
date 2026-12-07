# Rules and how they connect

The ADRs explain the architecture, the checks enforce what a machine can (`checks.md`), and the rules tell agents
the rest while they work. Write them in phase 4, after the checks.

## Where the rules go

| The project uses | Rules folder | How they load |
|---|---|---|
| Claude Code (it has `.claude/` or a `CLAUDE.md`, or the user works in Claude Code) | `.claude/rules/architecture/` | Claude Code loads every `.md` in `.claude/rules/`, subfolders included. `paths:` frontmatter limits a file to matching files. |
| Other agents only | `docs/rules/architecture/` | `AGENTS.md` lists each file and when to read it. |

Use one folder only. Never keep a copy of the same rule in two places.

## The rule files

Pick by the project's size (`SKILL.md` → Understand). Each file covers one topic and stays within the budget (Keeping
rules lean, below). Use imperative sentences, with no explanations: the reasons are in the ADRs.

| File | Always? | What it holds |
|---|---|---|
| `overview.md` | yes, no `paths:` | The direction in 2–3 lines; the module table (what each owns); a "where new things go" table; which file has each "How to add" recipe; "architecture changes need a new ADR in `docs/adr/`, and an update to `docs/adr/README.md`, these rules and the checks" |
| `code-organization.md` | yes, `paths:` = the source files | A tiny skeleton file showing the section order and divider style, and how to split a file along its seams (`code-organization.md` in this skill). The size limit and the layout are in the checks, so it doesn't repeat them |
| `<module>.md` | medium and large projects | One module or layer: what it owns, its naming, and a **How to add** recipe. Its allowed dependencies are in the boundary check |

### "How to add" recipes

They come from the third design pass. Each one is a few numbered steps that name the folders and files:

```markdown
## How to add a system

1. Create `src/systems/<name>/` with `<name>.ts` (the system) and `index.ts` (exports only).
2. Register it in `src/systems/registry.ts`.
3. Talk to other systems only through events in `src/core/events.ts`, never by importing them.
```

### Path-scoped rules (Claude Code)

A rule file that applies only to some files starts with `paths:` frontmatter, so it loads only while the agent works
on matching files:

```markdown
---
paths:
  - "src/systems/**"
---

# Systems
```

- `overview.md` has no `paths:`, so it always loads and can point to the other files.
- Use globs that match the real folders. The agent-text check fails on a glob that matches no file.

## Keeping rules lean

Every always-loaded line costs tokens in every session, and every copied fact can drift from its source.

- **Each fact lives once:** reasons in the ADRs, limits and allowed dependencies in the checks, the rest in the rules.
  A rule points to the other places; it never copies them.
- **No line restates** the code, a config, a check's own failure message or another rule. If a line wouldn't change
  what an agent writes, drop it.
- **Budget,** in non-blank lines: the always-loaded architecture text (`AGENTS.md` → Architecture plus `overview.md`)
  stays under about 40 for a small project, 60 for a medium one and 80 for a large one; each path-scoped file under
  about 60. The plan sets the numbers and the agent-text check fails above them.
- **The one exception** is `docs/adr/README.md`, which is for people: it opens with the direction. Nothing else is
  copied there.
- **Scope it:** what applies to some files only goes in a path-scoped file, so it loads only when it's needed.

## Connecting the rules

1. **`AGENTS.md`** gets an `## Architecture` section (create `AGENTS.md` if it's missing):

   ```markdown
   ## Architecture

   | Rules | Applies to |
   |---|---|
   | `.claude/rules/architecture/overview.md` | everything |
   | `.claude/rules/architecture/code-organization.md` | `src/**` |

   Decisions, their reasons and the milestone plan: `docs/adr/README.md`.
   ```

   It points to the files and repeats nothing they say, not even the direction. The check command goes with the
   project's other commands.
2. **`CLAUDE.md`** (Claude Code projects): it must contain `@AGENTS.md`. Create it with that line, or add the line at
   the top of an existing one.
3. Run the check command: the agent-text check confirms every path in `AGENTS.md`, the overview and the rules exists.

## Replacing old rules

For an existing project that already has architecture, design, structure or code-style rules:

1. **Find them** in phase 1: rules folders, `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.cursor/rules/`,
   `.github/copilot-instructions.md`, `CONTRIBUTING.md`, and architecture docs in `docs/`. Note each file's size and
   how it loads.
2. **Sort every architecture line.** Open the code or config a line talks about before you call it:

   | Class | The line… | What happens |
   |---|---|---|
   | restates | says what the code, a config or a check already says | dropped |
   | stale | is no longer true, or stops being true with this plan | dropped |
   | check | is one a machine can tell right from wrong on | becomes a check (`checks.md`), then the line goes |
   | judgment | is true, needed before writing, and no check can catch it | carried into the new rules or an ADR, in as few words as hold it |

3. **List them in phase 3:** each file or section, whether it's removed or replaced, and the lines by class.
4. **In phase 4,** write the checks and the new rules first. Then remove the old architecture files, sections and
   lines, which git history keeps (or the project's own place for removed files, when it has one).
5. **Leave alone** whatever isn't architecture: commands, git, testing, deployment, style and tone rules stay where
   they are. A file that mixes both keeps its other lines. Flag a restated or stale line there in the plan, one line
   each, and change nothing. The one addition is `AGENTS.md` → Working methods, a table of the fastest known way to
   do each recurring job (`methods.md`); it adds rows and rewrites nothing else.
6. **Old ADRs are never removed.** Mark them superseded (`adr.md`).
