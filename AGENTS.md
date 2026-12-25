# AGENTS.md — Agent Kit

Shared procedures for agents. Follow the parent category rules and the contribution guidance below.

## What this is

Portable agent skills and templates that anyone can copy into their own setup. Nothing here is installed: it's the
source that gets copied out (`README.md` → Install).

## Layout

| Path | What |
|---|---|
| `skills/<name>/SKILL.md` | One skill: frontmatter (`name`, `description`) and its workflow |
| `skills/<name>/references/` | Details the skill reads when a step needs them |
| `skills/<name>/scripts/` | Code the skill runs, when a step must work the same way every time |
| `skills/<name>/evals/` | Requests and checks for the skill's behavior |
| `assets/brand/` | The README's banners, dark and light |

## Rules

- **Universal.** Skills are shared with other people, so they name no machine, user, drive, workspace folder or
  personal project. Paths are relative to the project the skill works in (`docs/adr/`, `.agents/rules/`).
- **Self-contained.** A skill folder works when copied alone: it links only to files inside itself.
- **Portable scripts.** A skill's scripts use the Python standard library only, and `scripts/selftest.py` checks them
  in one run that prints the failures and one summary line.
- **Short `SKILL.md`.** Keep the workflow in `SKILL.md` (under about 200 lines) and move details into `references/`.
- **Make skills easy to select.** Choose a recognizable task name. Some agents see only the name at first.
  Describe when to use the skill in the user's words.
- Update `README.md` for user-visible changes. Use Git history for changes to this kit.
