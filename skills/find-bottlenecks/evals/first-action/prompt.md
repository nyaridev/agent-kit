---
tags: [skill-creator]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Skill]
---

Use $find-bottlenecks. Did deferring the index improve startup for people who open the
editor and type immediately? Review only the two cold launch traces below. Don't run anything.
Times are milliseconds since launch, same machine and document, one run per version.

| Event | Original | Deferred |
|---|---:|---:|
| Window visible, key pressed | 900 | 350 |
| Index ready | 850 | 1100 |
| First typed character visible | 950 | 1150 |

The editor queues keystrokes until the index is ready.
