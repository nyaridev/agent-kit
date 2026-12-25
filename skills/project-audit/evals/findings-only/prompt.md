---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Use $project-audit. Review this snapshot for missing rows. Findings only.

`contract.md`
Every valid row must appear in the export, including the final row. An empty input is valid.

`export.py`
def export(rows):
    return rows[:-1]

`cli.txt`
The command passes the complete list of valid rows to export and writes its return value unchanged.
