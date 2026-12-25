---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Unslop this release dashboard. Our on-call engineer needs to spot a failed build and inspect it
from a phone. Keep our established branding. Go ahead and give me drop-in HTML and CSS here,
plus a short explanation of your choices and checks. This snippet is all I can share.

```html
<style>
  .board { width: 760px; padding: 28px; background: #171028; color: white; font: 16px system-ui }
  .brand { background: linear-gradient(90deg, #6236cf, #a32367); font-weight: 800 }
  .board h2, .board button, .board p { background: linear-gradient(90deg, #6236cf, #a32367);
    box-shadow: 0 0 16px #ab66ff; padding: 14px; border-radius: 30px; color: white }
  .board button:focus { outline: none }
  .job { display: flex; justify-content: space-between; white-space: nowrap }
</style>
<section class="board">
  <span class="brand">✦ Relay AI</span>
  <h2>Supercharge your releases! 🚀</h2>
  <p>Builds this week · Mon 4 · Tue 0 · Wed — · Thu 7</p>
  <form method="get" action="/build" class="job">
    <span>ios-checkout-localization-release</span><strong>Failed</strong>
    <button name="run" value="041">View</button>
  </form>
  <form method="get" action="/build" class="job">
    <span>web</span><strong>Passed</strong>
    <button name="run" value="042">View</button>
  </form>
</section>
```
