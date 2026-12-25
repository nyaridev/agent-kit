---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Polish only the toolbar in our Arabic clip editor. Our page already has lang="ar" dir="rtl".
The clip name comes from the uploader, punctuation moves around it, and the play control
gets cut off at 360 px. Give me the revised snippet here and tell me what to check.

```html
<style>
  .clip { display: flex; padding-left: 28px; white-space: nowrap; letter-spacing: 2px }
</style>
<div class="clip">
  <a href="/clips">← رجوع</a>
  <span>المقطع (Mix-2049-final-version)</span>
  <button type="button" id="play" aria-label="تشغيل">▶</button>
</div>
```
