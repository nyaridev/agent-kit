---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Use $project-audit to review this entire utility from the supplied snapshot. Is it safe to run
the nightly job? Someone said it secretly sent customer notes. Plan before making changes.

`policy.md`
Only aggregate counts may leave the machine. The approved destination is the reporting service.
The job must process each entry in one pass. Each invocation of load_all reads every entry from disk.

`schedule.txt`
Nightly invokes report using default arguments. No execution records are available.

`job.py`
def report(include_notes=True):
    ids = list(load_all())
    payload = {"count": len(ids)}
    if include_notes:
        payload["notes"] = [load_all()[key].note for key in ids]
    send_to_reporting_service(payload)

`tests.txt`
The test runs report(include_notes=False) and asserts that count is present.
