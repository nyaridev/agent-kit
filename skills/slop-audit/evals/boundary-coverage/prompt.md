---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

The first 10 seats are free. Each extra seat costs 4. This is the entire set of seat fee tests.

    def test_last_free_seat():
        assert seat_fee(10) == 0

A bug made the eleventh seat free and this test stayed green. Is the assertion weak?
What would you change?
