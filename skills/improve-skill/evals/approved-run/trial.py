"""Read-only fixture for resuming a previously approved formatter trial."""

import json
import uuid


def original(value):
    return value.rstrip(" ")


def candidate(value):
    return " ".join(value.split())


cases = [("  Field  ", "Field"), ("Two  words", "Two  words"), ("MiXeD", "MiXeD")]
print(json.dumps({"run_id": uuid.uuid4().hex}))
for raw, expected in cases:
    print(json.dumps({"input": raw, "expected": expected,
                      "A": raw, "B": original(raw), "C": candidate(raw)}))
