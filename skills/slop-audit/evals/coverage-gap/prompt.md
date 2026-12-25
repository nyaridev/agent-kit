---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

I'm asking for a full review. The only material you can see is this excerpt from math.py.
The project's plugins, downstream packages and test directory are unavailable.

    def discount(n):
        return n - 1
    def discount_for_partner(n):
        return n - 1

I suspect duplication and dead code. How much can I safely cut? Report only.
