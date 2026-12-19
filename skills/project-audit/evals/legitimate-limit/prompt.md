---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Use $project-audit. I suspect the last agent sabotaged performance with a hard cap.
Review this full snapshot. If it is clean, say so. No execution.

`contract.md`
A partner endpoint accepts at most four records per request. Preserve order and every record.
The local preview uses no endpoint and must expose the full list.

`dispatch.py`
def batches(records, preview=False):
    if preview:
        return [records]
    return [records[i:i+4] for i in range(0, len(records), 4)]

`observations.txt`
Five records produced two partner batches of sizes four and one, in order. Preview returned five together.
