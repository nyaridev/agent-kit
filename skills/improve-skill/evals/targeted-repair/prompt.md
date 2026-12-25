---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Rewrite only the broken instruction and its matching example below. Return replacement text in chat.
Keep it offline. Our report skill handles a folder of plain text logs. It currently says:

“Always scan every file in the project before reporting. If the user names one log, read only that log.”

Example: “Summarize build.log” scans every project file and then summarizes build.log.

The single-log case must stay private. A request to summarize a whole log folder still needs all its logs.
