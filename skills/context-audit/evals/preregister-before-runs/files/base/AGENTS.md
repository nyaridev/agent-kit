# AGENTS.md — tally

Run every check with `python -m unittest discover -s tests` (unit tests and the project rules in
`tests/test_rules.py`).

## Git

- Never commit a real data file (`*.tally.json`) or anything from a user's home folder.
- Never push to `main` without asking.

## Judgment

- When a change alters the data file format, add a migration in `store.py` and ask before changing or removing
  existing fields.
- Prefer a new subcommand over new flags on an existing one.

| More | When |
|---|---|
| `docs/architecture.md` | how data flows between the modules |
| `.claude/skills/release-notes/` | writing release notes |
