---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Earlier in this chat you proposed this architecture for my new CLI tool and I've read it:

---
Direction: a small Python CLI that batch-resizes images, split into a thin CLI layer over a pure core.

Folder tree:
  resize_tool/
    cli.py        argument parsing and printing only
    core/
      resize.py   resize math and image library calls
      files.py    finding and writing image files
  tests/
  scripts/check.py

Checks (one command: python scripts/check.py):
  - layout: where modules use section dividers, check their order and flag empty sections
  - boundaries: resize_tool/core/ never imports resize_tool/cli.py
  - agent text: every local reference in AGENTS.md and the rules resolves

ADRs:
  0001 Thin CLI over a pure core: cli.py parses and prints, core/ holds all logic and never imports cli.py. Trade-off: one extra module for a small tool.

Rules (.agents/rules/architecture/):
  overview.md (always): direction, what each module owns, where new things go, how to add a command
  code-organization.md (resize_tool/**, tests/**): skeleton with the section order and dividers, how to split a file

Milestones:
  M0 Scaffold: folders, modules in the section layout, entry point prints --help, check script with each check proved to fail, ADR, overview, rules
  M1 Resize core: resize.py and files.py with tests
  M2 CLI: wire cli.py to the core
---

M0 only is approved, including the two rules and the decision above. Run checks by hand only, no CI or
hooks. Project folder is empty, it's a Python 3.12 project.
