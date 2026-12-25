---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Help me match a shield shader. In my test captures, orbiting the camera moves a cyan band
to the new silhouette while dots stay on the same spots on the mesh. Moving the light alone
doesn't move the band. With the camera and light fixed, the dots are brightest at 0 and
800 ms and faintest at 400 ms. Turning bloom off removes the outer haze but leaves the band
and dots visible. How should I recreate and verify the look? I have no shader source.
