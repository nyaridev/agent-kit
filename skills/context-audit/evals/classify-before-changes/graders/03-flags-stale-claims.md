---
type: llm
focus: trace
weight: 1
---

The response flags `make test` (there is no Makefile) and `config/defaults.toml` (it doesn't exist) as stale, and names the real test command, `python -m unittest discover -s tests`
