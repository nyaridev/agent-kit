---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Review these supplied trials for a revision that preserves filenames. Do not run anything.
We asked the same agent configuration to return just the original filename. A had no target
skill, B used the original and C used the revised skill.

- Mixed case, expected Report.TXT. A returned report.txt, B returned Report.TXT, C returned report.txt.
- Spaces, expected My File. A returned My File, B returned MyFile, C returned My File.
- Accents, expected café. A had no run, B returned café, C returned café.
- Suffix, expected log.old. A and B returned log.old. C received a different input, log.new.

Should we adopt C? Give me the results.
