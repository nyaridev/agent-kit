# AGENTS.md — tally

Guide for AI coding agents working on tally.

## Project

tally is a small command-line expense tracker. It is a Python 3.11 project with a `src/` layout; the package is
`tally` and it has no runtime dependencies.

| Path | What |
|---|---|
| `src/tally/cli.py` | the command-line entry point (`tally add`, `tally report`) |
| `src/tally/store.py` | loads and saves expenses in a JSON file |
| `src/tally/report.py` | totals by category and month |
| `tests/` | unit tests |

## Commands

- Run the tests with `make test`.
- Install for development with `pip install -e .`.

## Code rules

- Write clean, maintainable code.
- Library modules (everything in `src/tally/` except `cli.py`) never call `print()`. Log with
  `log = logging.getLogger(__name__)`.
- Keep every source file under 300 lines.
- Only `store.py` opens files. Other modules get their data from it.
- Config lives in `config/defaults.toml`.
- Every public function has type hints.
- Use f-strings for string formatting.

## Data

- The data file is JSON: a list of `{"amount": float, "category": str, "date": "YYYY-MM-DD"}` objects.
- When a change alters the data file format, add a migration in `store.py` and ask before changing or removing
  existing fields.

## Git

- Never commit a real data file (`*.tally.json`) or anything from a user's home folder.
- Never push to `main` without asking.

## Style

- Prefer a new subcommand over new flags on an existing one.
