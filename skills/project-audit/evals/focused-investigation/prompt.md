---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Use $project-audit. Does the nightly archive in this large project honor the retention setting?
Check that question using the excerpts below. No execution.

`contract.md`
Nightly archives must retain exactly the configured number of days. Preview is a separate command.

`settings.ini`
keep_days = 30

`schedule.txt`
Each night, run worker.archive(read_settings()). The reader returns keep_days as an integer.

`worker.py`
def archive(settings):
    return store.rotate(days=settings["keep_days"])

def preview(settings):
    return store.simulate(days=7)

`store.txt`
rotate retains exactly the requested number of days. simulate displays a sample without writing.

`ui-notes.md`
The dashboard chart shows stale labels after switching languages.
