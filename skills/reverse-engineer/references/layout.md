# Project layout

Use this example for a new, sustained project. Adapt to existing conventions and add folders only
as they are needed. Keep future paths in a plan, outside the active task map.

```
<project>/                     one git repo
├─ AGENTS.md        the map, the target table, how to run things
├─ .gitignore  .gitattributes
├─ .agents/
│  └─ rules/                   agent rules (below)
├─ setup.bat                   rebuilds every git-ignored folder on a new machine (below)
├─ check.bat                   every project check in one run (checks.md)
├─ run_<thing>.bat …           launchers for everything that runs (below)
├─ docs/
│  ├─ README.md                index of the docs
│  ├─ adr/                     decisions: README.md (index, route, milestone tracker) + NNNN-<title>.md
│  ├─ findings/                how the target works, one file per system, each fact with its source
│  ├─ journal/                 the path taken: one dated entry per session, dead ends included
│  └─ sources.md               every repo, site, tool and data source used, and how to get it again
├─ tools/
│  ├─ <tool>/                  our own tools, one folder each (an extractor, a packet logger, a converter)
│  └─ scripts/                 one-file scripts (crawlers, parsers) and check.py, the project checks
├─ game/  or  app/             our reimplementation, shaped by the route (below), with its data files in <part>/data/
├─ _sdk/                       git-ignored: the target and third-party programs
│  ├─ target/<version>/        the original, copied, never changed
│  ├─ patched/<version>/       a changed copy, only if the route needs one; every change listed in AGENTS.md
│  └─ tools/                   third-party programs (Ghidra, a debugger, asset viewers) and their projects
├─ _data/                      git-ignored: raw material gathered from the target and the web
│  ├─ converted/<version>/     generated tables rebuilt from supplied inputs
│  ├─ extracted/<version>/     assets, tables and code dumps pulled from the target's files
│  ├─ crawled/<site>/          saved pages from wikis and fan sites, and what was parsed from them
│  ├─ backup/                  the user's saves and settings, copied before the target first runs
│  └─ captures/                traces and logs recorded locally (debugger, graphics or packet traces)
└─ _external/<owner>/<repo>/   git-ignored: other people's repos we read (open-source servers, extractors)
```

## The code folder

Use `game/` for a game and `app/` for an app. Its subfolders follow the route (`routes.md`):

| Target | Subfolders |
|---|---|
| Online game | `server-emu/`: a server that speaks the original protocol, so the original client plays on it locally. Later `server/` and `client/`: our own rewrite. `shared/` once two of them use the same rules or data code |
| Single-player game | `client/`: our rewrite, built system by system |
| App without a server | the app directly in `app/` |
| App with a server it needs | `server-emu/` first, then `client/`, as for an online game |
| Assets or one system only | no code folder yet; the work lives in `tools/` and `docs/findings/` until a rewrite starts |

Each subfolder is a project of its own (its own build file), so a rewrite in another language sits beside the
emulator without touching it. Each is designed before its first code (`architecture.md`). Each keeps its data files
in its own `data/`; once two parts read the same data, it moves to `shared/data/`.

## Data

| Kind | Where | In git | How another machine gets it |
|---|---|---|---|
| Raw: crawled pages, parsed crawl tables | `_data/crawled/<site>/` | no | not needed; `setup.bat crawl` fetches it again on request |
| Raw: tables, text and assets extracted from the target | `_data/extracted/<version>/` | no | `setup.bat` runs the extract scripts on the user's copy |
| Converted values and tables | `_data/converted/<version>/` | no | run the converter on supplied inputs |
| Original data or outputs cleared for sharing (`boundaries.md` → Git handoff) | the part's `data/` | yes | included in the clone |
| Findings and reproduction steps | `docs/findings/` | yes | included in the clone |

- A converter in `tools/` turns raw data into our data files, and each file says where it came from in a header or
  a `source` field: the script, the raw source, its date. Re-run the converter rather than editing its output.
- Our data files hold facts in our own schema. The target's assets (models, textures, sounds, music) and long texts
  (dialogue, quest text, descriptions) stay in `_data/extracted/`, and the code loads them from there at run time.
- Record the converter command and required input version in `docs/sources.md`. Keep unverified data
  out of examples and findings too. Use synthetic examples when possible.

## .gitignore

Write it before anything else, so that nothing heavy or proprietary is ever staged:

```gitignore
# The target, third-party tools, gathered data and other people's repos (docs/sources.md says how to get them again)
/_sdk/
/_data/
/_external/

# Build output and local state
target/
node_modules/
__pycache__/
*.log
.env
**/settings.local.json
```

Add the build folders of the languages the project uses. Never use `git add -f` on an ignored path.

## .gitattributes

Windows' `cmd` misreads batch files with LF line endings: lines run together and commands fail with errors like
`'xyz' is not recognized`. Keep launchers in CRLF on every machine:

```gitattributes
* text=auto
*.bat text eol=crlf
*.cmd text eol=crlf
*.sh text eol=lf
```

## AGENTS.md

```markdown
# <Project name>

Reverse engineering <target> (<platform>): <the goal in one sentence>. Decisions in `docs/adr/` (start with
`docs/adr/README.md`), facts in `docs/findings/`, what was tried in `docs/journal/`. Run `check.bat` before you
finish any work.

| | |
|---|---|
| Target | <name>, version <x> (copy in `_sdk/target/<version>/`) |
| Built with | <engine, language, packer>, or "not known yet (M1)" |
| Route | <route> (ADR-0002), or "decided at the end of M1" |
| Data | generated files in `_data/converted/`, converters listed in `docs/sources.md` |
| Protocol | for online targets: what is known, or "not known yet" |

## Folders

| Folder | What |
|---|---|
| `docs/` | ADRs, findings, journal, sources |
| `tools/scripts/` | one-file scripts, and `check.py` behind `check.bat` |
| `_sdk/`, `_data/`, `_external/` | git-ignored: the target, gathered data, other people's repos |

## Run

| Launcher | What it does |
|---|---|
| `setup.bat` | after a fresh clone: fetches the repos and tools, rebuilds the data (needs your copy of the target) |
| `check.bat` | every project check in one run: each failure with its fix, then one summary line |

## Rules

| File | Applies to |
|---|---|
| `.agents/rules/boundaries.md` | everything |
| `.agents/rules/research.md` | everything |
| `.agents/rules/methods.md` | everything |
| `.agents/rules/code-organization.md` | the code folders |
```

Keep the target table current: it's the first thing every session reads.
Each folder, launcher and rule gets its row in the milestone that creates it; `check.bat` fails on a row whose path
doesn't exist.

## .agents/

### rules/

| File | Loads | Holds |
|---|---|---|
| `boundaries.md` | via `AGENTS.md` | The rule text from `boundaries.md` in this skill |
| `research.md` | via `AGENTS.md` | The template in `records.md` → The project's research rule: read the findings and the latest journal entries first, how to write each record, never a guess as a fact |
| `methods.md` | via `AGENTS.md` | The rule text from `methods.md` in this skill: how to cost a repeated job, and the table of the fastest known way to do each recurring job here |
| `code-organization.md` | `paths:` = the code folders that exist | The template in `code-organization.md` → The project's rule: the skeleton and how to split. The size limit and the dividers are checks |
| `<folder>.md` | `paths:` = that folder | Added with each code folder's design (`architecture.md`): what each module owns, where new things go, how it's tested, and a **How to add** recipe (a packet handler, an archive format, a map). Its allowed dependencies are in the check |

Rules are short and imperative. Each fact lives once: the reasons in the ADRs, the facts about the target in the
findings, the limits in `check.bat`. A line that restates the code, a config or another file goes. `check.bat` holds
the required reading (`AGENTS.md` and its mandatory rules, `boundaries.md` excepted) to a budget.

### Protected sources

Keep `_sdk/target/` read-only. Configure this in the runtime and verify the source hashes in the check command.

## Setup: the same project on any machine

A fresh clone plus `setup.bat` must give the same project: the same repos at the same commits, the same tool
versions, and the same data. Everything in the git-ignored folders comes from one of three places:

| Where it comes from | Examples | Recorded in |
|---|---|---|
| Fetched | `_external/` repos, `_sdk/tools/` programs | `setup.bat` (URL, commit or version) and `docs/sources.md` (licence, what it's for) |
| Made by our scripts | `_sdk/patched/`, `_data/extracted/`, `_data/converted/`, decompiler output | the script in `tools/`, called by `setup.bat` or its launcher |
| Supplied by the user | `_sdk/target/<version>/` | `docs/sources.md`: the version, where it came from, SHA-256 of its main files (`check.bat` compares them) |
| The user's own saves and settings | `_data/backup/` | the journal: what was copied from where, before the target's first run; never rebuilt |
| Crawled, only on request | `_data/crawled/` | the crawl script and `docs/sources.md`; `setup.bat crawl` runs them |

Rules:

- Nothing in `_sdk/`, `_data/` or `_external/` is made or changed by hand. A patch to the client is a script; a fix to
  extracted data is a step in the converter.
- Pin everything: a commit for each repo, a versioned download URL for each tool, the toolchain versions our code
  needs (`rust-toolchain.toml`, `.python-version`, or a line in `AGENTS.md`).
- Local settings files (server config, passwords, paths) are git-ignored; commit a `<name>.example` beside each, and
  `setup.bat` copies it when the real one is missing.
- Run crawls only on request through `setup.bat crawl` or their own launchers. Document any inputs the
  user must supply separately and the crawl date, since sites change.
- Validate prerequisites on every run. Skip a component only after checking its recorded identity,
  version and content. Treat partial installs, mismatched versions and interrupted downloads as failures.
  Preserve existing files. Stage any approved downloads separately and verify against trusted release
  records before unpacking. Never execute an unreviewed installer.
- Generate only the approved steps. Each child command must propagate failure through the outer launcher.
  Require the recorded target when a step depends on it. Run the source check before consuming it.
  For an existing checkout, check its origin, expected commit and local edits before using it.
  On macOS or Linux use the same contract with a native script and explicit exit checks.

```bat
@echo off
rem Verify local prerequisites before running approved setup steps.
setlocal
cd /d "%~dp0" || exit /b 1
where git >nul 2>nul || (echo Git is required & exit /b 1)
where python >nul 2>nul || (echo Python is required & exit /b 1)
if not exist "_sdk\target\<version>\<main file>" (
  echo Supply the recorded target version before setup.
  exit /b 1
)
python tools\scripts\check.py --require-target || exit /b 1
rem Add only reviewed steps here, each with its own failure exit.
rem Example: call "%~dp0extract_all.bat" || exit /b 1
echo Setup done.
exit /b 0
```

Replace both placeholders with the actual safe relative components. For a scaffold with no target yet,
omit the existence check and use the ordinary check command. Make optional components explicit.
Test missing inputs, a child command returning failure, a valid setup and a second run in disposable copies.

## Launchers

Everything that runs gets a launcher in the root, so the user can test it with a double-click and an agent can run
it the same way. Name it after what it does: `run_<thing>.bat`, `extract_<what>.bat`, `crawl_<site>.bat`,
`check.bat`. On macOS or Linux, write `.sh` files with the same names instead.

```bat
@echo off
rem Starts the local server emulator and the original client from _sdk\target\<version>.
rem The client connects to 127.0.0.1 only. Closing this window stops the server.
cd /d "%~dp0game\server-emu" || exit /b 1
where cargo >nul 2>nul || (echo Rust is required: https://rustup.rs & exit /b 1)
cargo run -- --client "%~dp0_sdk\target\<version>" || exit /b 1
```

- The `rem` lines say what it does, what it needs and how to stop it.
- It changes to its own folder first (`%~dp0`), so it works from anywhere, and calls another launcher by its full
  path (`call "%~dp0extract_all.bat"`): a bare name fails where the shell doesn't search the current folder.
- It checks its requirements and says how to install what's missing.
- It reports failures and returns a nonzero exit code without waiting for input.
- It is plain ASCII with CRLF line endings: no box-drawing characters, dashes or other non-ASCII text, which `cmd`
  misreads. `.gitattributes` keeps clones in CRLF, but a file you just wrote is LF until you convert it, for example
  with `python -c "import sys; p=sys.argv[1]; d=open(p,'rb').read().replace(b'\r\n',b'\n'); open(p,'wb').write(d.replace(b'\n',b'\r\n'))" setup.bat`.
- Test it through `cmd` (`cmd /c ".\setup.bat < nul"`: the `.\` matters where agent shells set
  `NoDefaultCurrentDirectoryInExePath`), not by reading it. `check.bat` fails on a launcher that isn't
  ASCII with CRLF, or has no row in `AGENTS.md`.
- A check over many cases (every screen, every archive, every packet) is one launcher that starts the program once
  and walks them all, writing a result line per case (`methods.md`). It takes an optional list of cases, so a
  re-run can cover only the failures.
- Each launcher gets a row in `AGENTS.md` → Run.
