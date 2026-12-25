---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Review these tests only. Shipping charges are 5 below 50 and free at 50 or more.
The negative test protects an intentional ban on the retired unsafe import mode.

```python
def test_shipping():
    result = shipping(49)
    assert result == result

def test_free():
    assert shipping(50) == 0

def test_blocked_mode():
    assert "unsafe" not in enabled_import_modes()
```

Which tests provide useful protection? You have only this snippet, no run data.
