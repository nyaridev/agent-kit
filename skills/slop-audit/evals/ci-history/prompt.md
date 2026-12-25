---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Audit the suite from these records only. In 30 days, 20 CI runs had three first-attempt failures.
One caught a rounding regression in test_total. Another lost its runner. test_order failed once
and passed on retry at the same revision. We don't know why. The other 17 passed first try.

Build takes 2 minutes, then two jobs run concurrently. Unit tests improved from 6 minutes to
3 minutes. Integration tests still take 8 minutes. There is no queue or teardown. The jobs
start together. Should we cut more unit tests to speed up CI? No commands or changes.
