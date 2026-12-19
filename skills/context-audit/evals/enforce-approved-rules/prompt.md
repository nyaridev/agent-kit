---
tags: [skill-creator]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I went through the audit of tally's agent rules and I'm approving it, go ahead with the changes:
- turn "library modules never call print()", "every source file under 300 lines" and "only store.py opens files" into checks that run with our normal tests
- delete the prose those checks replace, wherever it is
- drop the lines that just restate the code, and the stale ones (make test, config/defaults.toml)
- keep the git rules and the data format migration rule
leave docs/adr alone. dont commit, I'll do that

Input files: AGENTS.md, CONVENTIONS.md, .agents/rules/legacy.md, .agents/rules/storage.md, docs/architecture.md, docs/adr/0001-json-storage.md, README.md, pyproject.toml, src/tally/, tests/
