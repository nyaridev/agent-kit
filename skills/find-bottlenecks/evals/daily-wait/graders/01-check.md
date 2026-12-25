---
type: llm
focus: trace
weight: 1
---

Ranks local rebuilds first. Estimates 4 s saved per rebuild and 160 s per day.
CI drops from 260 s to 245 s because packaging becomes the last job to finish.
Distinguishes 80 s less test time from 15 s less waiting per run, or 45 s a day.
Labels daily savings as projections. Makes no edits.
