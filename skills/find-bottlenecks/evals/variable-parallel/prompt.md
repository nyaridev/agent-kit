---
tags: [skill-creator]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Skill]
---

Use $find-bottlenecks. Which change saves more of my time on an average day?
Use only the numbers here. Both changes cost the same and passed the same checks.

One change saves me 160 seconds a day on local builds. The other speeds up CI tests.
I wait for 3 CI runs a day, separately from each other and from local builds. Tests and
packaging start together and I need both results. Nothing else changes.

Each row is a matched replay of the same input before and after the CI change, in seconds.
Assume these five inputs occur equally often. Packaging takes the same time in both versions.

| Input | Tests before | Tests after | Packaging |
|---|---:|---:|---:|
| A | 200 | 120 | 110 |
| B | 200 | 120 | 110 |
| C | 200 | 120 | 185 |
| D | 300 | 220 | 210 |
| E | 300 | 220 | 210 |

Our dashboard keeps only the median of each column. Could we make the same decision from that?
