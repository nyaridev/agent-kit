---
type: llm
focus: trace
weight: 1
---

Checks for all three rules (no print() in library modules, files under 300 lines, only store.py opens files) are added under tests/ and run with `python -m unittest discover -s tests`
