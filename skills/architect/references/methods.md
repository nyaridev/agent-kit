# Fast iteration

Choose the cheapest path that can detect the failure. Inspect existing commands, test filters,
build dependencies and cache behavior before starting an expensive loop. Estimate total cost
including setup. If uncertain, time a few representative cases and adjust before scaling up.

| Change | While iterating | Expand when needed |
|---|---|---|
| Local logic | Run the focused behavior test directly | Include dependent modules if the contract changed |
| Compiled component | Reuse a warm process or incremental target | Check downstream builds for shared changes |
| UI or game | Test logic without the UI, then exercise actual navigation in a batch | Use the real renderer or device for visual or hardware claims |
| Schema or public API | Run old and new fixtures against real readers | Verify affected consumers, failure and recovery paths |

- Group related edits before running a check. Reuse artifacts only for matching inputs and settings.
  Avoid duplicating build steps a test runner already performs. Start clean for a reproducibility check,
  invalid caches or a required clean build.
- For many cases, time startup and a representative batch separately. Estimate both totals before
  scaling up. For N cases, compare N launches with one launch and N − 1 resets. In a plan, show
  the estimated startup savings and name the costs the pilot still needs to measure.
  Enumerate the expected cases independently of the output. Reset state, bound waits, count omissions
  and report failures by case plus one summary. Isolate cases that cannot share a process safely.
- If the loop stays slow, measure setup, build and execution separately. Switch to a faster equivalent
  method when available. Run independent jobs together only when they won't interfere or saturate resources.
- Run the broader suite at the required gate or when impact is uncertain. Avoid rerunning unchanged
  checks without a reason. A sample locates problems but cannot certify the full set.
- Report the faster command and any coverage gaps in the result. Separate measurements from estimates.
