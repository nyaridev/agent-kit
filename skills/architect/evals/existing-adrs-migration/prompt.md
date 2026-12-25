---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Earlier in this chat you looked at my todo CLI and proposed this, and I've read it:

---
Direction: split todo.py into a CLI layer over a storage module, keeping the JSON file format.

Folder tree:
  todo/
    cli.py      argparse and printing only
    store.py    load, save, add, done on todos.json
  tests/

ADRs:
  - Keep 0001 and 0002 in docs/decisions/ and extend that index.
  - 0003 CLI over a store module: supersedes 0002 (everything in todo.py). Trade-off: two files instead of one.

Rules (.agents/rules/architecture/):
  overview.md (always): direction, module table, where new things go, how to add a command
  code-organization.md (todo/**, tests/**): responsibility boundaries, section order, divider style

Replacements:
  - .agents/rules/structure.md (architecture: "everything in todo.py") is marked superseded in place.
  - .agents/rules/testing.md (how to run tests) stays as it is.
  - CONVENTIONS.md keeps its content; a new AGENTS.md gets the Architecture section.

Milestones:
  M0 Baseline: tests pass before anything moves, record docs and rules, no behavior change
  M1 Store module: move load/save/add/done into todo/store.py
  M2 CLI module: move argparse into todo/cli.py, keep `python todo.py` working
---

Approved for M0 only, including the two rules. Run existing tests but add no automated checks.

Input files: todo.py, tests/test_todo.py, CONVENTIONS.md, .agents/rules/structure.md, .agents/rules/testing.md, docs/decisions/0001-json-file-storage.md, docs/decisions/0002-single-file.md
