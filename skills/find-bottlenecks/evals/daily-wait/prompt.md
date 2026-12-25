---
tags: [skill-creator]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Skill]
---

Use $find-bottlenecks. Which experiment should we pursue first to reduce my daily wait?
Use only this timing summary. Both experiments cost the same to implement. No edits.

I wait for 40 local rebuilds and 3 CI runs each day, at separate times. Each duration
was the same across five runs on identical inputs. Both experiments passed the same checks.

- A local rebuild after changing a label takes 12 s. Reusing the unchanged icon bundle
  brings it to 8 s.
- CI builds for 60 s, then runs tests and packaging in parallel. Both must finish.
  Tests take 200 s and packaging takes 185 s. Rebalancing test shards brings tests to
  120 s. All other timings stay the same.
