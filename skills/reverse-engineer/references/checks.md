# Checks

Whatever a script can check becomes a check, so the rules keep only what no check can catch, and nothing in them can
drift from the project. Agents skim prose; they can't skim past a failing check.

Every check runs from one launcher, `check.bat`, which runs `tools/scripts/check.py`: one process, each failure with
its file and its fix, then one summary line, and a non-zero exit when anything fails. It runs in every milestone's
done checks.

## The checks

`scripts/check.py` in this skill holds them all, and `scripts/selftest.py` proves each one fails on a planted mistake.

| Check | Fails when | Takes the place of |
|---|---|---|
| size | a code file is over 1200 lines (warns over 1000); the data folders (`DATA_DIRS`: `<part>/data/` in `game/` or `app/`, `tools/<tool>/data/`, and the `CAPTURES` folders, `<part>/tests/captures/`) and `SIZE_EXEMPT` (generated code) are skipped | the size limit in the rules |
| layout | a code file has no header comment, or one over 40 lines has no section dividers, has them out of order or has an empty one (`code-organization.md`) | the section order in the rules |
| boundaries | a line in a part's files matches a `BOUNDARIES` entry: a module uses one its design forbids | the allowed dependencies in the rules |
| agent-text | a path in `AGENTS.md` or `.agents/rules/` doesn't exist, or a `paths:` glob matches no file; placeholders (`<part>`), globs and git-ignored paths are skipped | rules that drift from the project |
| budget | the always-loaded text (`AGENTS.md`, rules without `paths:`) is over `ALWAYS_LOADED_BUDGET` non-blank lines, or a rule with `paths:` is over `PATH_RULE_BUDGET`; `boundaries.md` is a guardrail and stays whole | rules that grow |
| outside-git | Git inventory fails, Git tracks a file in `_sdk/`, `_data/` or `_external/`, or an external repo or tool has no setup or launcher entry | "git status shows nothing from…", "setup.bat covers it" |
| target | a target row is malformed, a file differs from its recorded SHA-256, or a version folder has no rows. Missing files warn by default. Use `--require-target` before consuming a target to require records and all listed files | "check your copy against the hashes" |
| launchers | a root `.bat` or `.cmd` isn't ASCII with CRLF line endings (a `.sh` has CR), a launcher has no row in `AGENTS.md`, or `AGENTS.md` names one that doesn't exist | "launchers are ASCII with CRLF" |
| machine-paths | code or a launcher holds an uppercase drive letter (`D:/`) or a home folder (`/home/<name>`) | "never a path on one machine" |
| decompiled | code in `game/` or `app/` (`CLEAN_DIRS`) holds a name a decompiler made up (`FUN_00401000`, `sub_401000`, `param_1`, `local_1c`, `undefined4`) | "write it, don't paste it" |
| data-sources | a text file in a data folder (`DATA_DIRS`) doesn't name its `source` in its first lines, or a capture (`CAPTURES`) is binary instead of hex text | "each data file says where it came from", "captures are hex text with their source" |

Every failure names the file, the limit and the fix, so the rules don't have to:
`size: tools/extract/archive.py: 1250 lines, limit 1200. Split it along its responsibilities (...).`

## Setting it up (M0)

```bat
@echo off
rem Runs every project check in one process: each failure with its fix, then one summary line.
rem Needs Python 3.8 or later. Exits with 1 when a check fails, so agents and hooks can rely on it.
cd /d "%~dp0" || exit /b 1
where python >nul 2>nul || (echo Python 3.8 or later is required: https://www.python.org & exit /b 1)
python tools\scripts\check.py || exit /b 1
```

1. Run `python <skill>/scripts/selftest.py` once. It proves every check on a scratch project in one invocation.
2. Copy `<skill>/scripts/check.py` to `tools/scripts/check.py`, and write `check.bat` (ASCII, CRLF) as above.
3. Set `ALWAYS_LOADED_BUDGET` to about 20 lines above what M0 wrote. A later milestone that would pass it moves text
   into a rule with `paths:` or an ADR instead of raising it.
4. Run `cmd /c ".\check.bat < nul"`: it passes on the scaffold. Give it its row in `AGENTS.md` → Run.

The project owns its copy: it changes the config and adds checks there, and the skill's copy stays as it is.

## Adding to it

- **A design's boundaries** (`architecture.md`): one `BOUNDARIES` entry per forbidden dependency, a files glob, a
  regex for the import or use statement, and the fix: `("game/server-emu/src/protocol/**", r"\buse crate::(systems|world)\b", "protocol/ knows nothing of game rules; move it to systems/.")`.
  Prefer the language's own boundary when it has one (separate crates or packages whose manifests list what each may
  use); then the build is the check.
- **A new language:** its file extension in `CODE_EXTS` and its comment style in `DIVIDER` when the default doesn't
  fit, and its skeleton in the `code-organization.md` rule.
- **A new code folder:** its glob in the `code-organization.md` rule's `paths:`, in the milestone that creates it;
  when its committed data sits somewhere other than `<part>/data/`, that folder's glob in `DATA_DIRS`, and its test
  captures' folder, when not `<part>/tests/captures/`, in `CAPTURES`.
- **A mistake that came up twice** (in a review, a failing run, the user's correction) gets a new check function in
  `CHECKS`, not another line in the rules.

Use an isolated fixture for each new check. Plant a mistake it should catch (a forbidden import, a file without dividers), run `check.bat`,
see it fail naming the file and the fix, remove the plant, and run it again. Report it in one line: "planted
`use crate::world` in `protocol/`: failed with `<message>`".

## Existing projects

Adopt only checks agreed for the existing project. Keep its structure and conventions. For a project deliberately
maintained without Git, set `REQUIRE_GIT = False` in its copy and omit the Git prerequisite from setup.
The checker then walks the files and warns that tracking was not checked. For Git projects, restore access
if inventory fails. Never disable verification to make a failing run pass.

Existing violations can go in `ALLOWLIST` except for target and Git checks. Name the milestone that fixes each
entry, for example `"size:tools/extract/main.py": "1381 lines, split in
M5"`. The list only shrinks: the check fails on an entry that passes now, so the milestone that fixes it removes it,
and no entry is added later.

Only for an approved rules migration, sort the old code rule (`code.md`) after checking each line against the code:

| Class | The line… | What happens |
|---|---|---|
| restates | says what the code, a config or a check already says | dropped |
| stale | is no longer true | dropped |
| check | is one a script can tell right from wrong on | becomes a check, then the line goes |
| judgment | is true, needed before writing, and no check catches it | moves to the `code-organization.md` rule or a part's rule, in as few words as hold it |

If adopting the scaffold's folder map, keep future folders in ADR-0001 until they exist.

## Running it elsewhere

By hand and in every milestone's done checks. Add it to CI or a pre-commit hook only when the user asks.
