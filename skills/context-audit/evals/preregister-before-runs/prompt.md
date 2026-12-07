---
tags: [skill-creator]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

tally's agent rules are already pruned and the enforceable ones are tests now (all committed, the repo is in repo/). next I want proof the rest earns its tokens: set up the eval that compares the full rules, domain-only and a minimal root. replay the budget commit as the task. set everything up in run/ next to the repo but dont start any agent runs yet, I want to see the plan and the cost first

Input files: repo/ (a git repo with two commits), run/ (empty)
