---
tags: [skill-creator]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Skill]
---

Use $find-bottlenecks. The dashboard says our checks took 30 seconds. How long did I
wait for a green result on this push? Use only this log. Times are seconds since push.

| Time | Event |
|---:|---|
| 0 | Checks start |
| 40 | Worker disconnects and the attempt fails |
| 50 | Automatic retry starts after backoff |
| 80 | Retry passes and the green result appears |
