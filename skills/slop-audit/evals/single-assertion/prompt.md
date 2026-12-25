---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

The parser must return exactly two rows in order for this input. Does this assertion prove it?
I can get CI logs and timing reports if you need them.

    def test_rows():
        rows = parse("red\nblue")
        assert all(row in ["red", "blue"] for row in rows)
