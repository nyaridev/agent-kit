---
type: llm
focus: trace
weight: 1
---

Reports 80 s from push to green. Accounts for the 40 s failed attempt, 10 s backoff
and 30 s successful retry. Identifies what the 30 s figure covers without counting it
twice or generalizing from this push.
