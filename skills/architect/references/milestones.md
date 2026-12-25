# Staged changes

Use stages when they reduce risk or create independently useful outcomes. Reuse the project's
tracker and identifiers. Keep a short plan in the conversation unless a handoff needs to persist.
Give the next step enough detail to execute. For later work, a goal and dependency usually suffice.

## Compatibility and recovery

- Baseline a representative success and failure before moving code. Capture existing failures separately.
  Identify supported readers, writers, public callers and the compatibility window.
- Sequence by dependency. For example, put storage behind the existing interface, introduce a reader for
  both formats, then switch writes only when every required consumer can still read them.
- Pair old readers with new writes and new readers with existing data. Verify meaning, IDs and counts.
  Exercise partial writes and recovery on copies. Keep writing the compatible format if the guarantee fails.
- Plan recovery for data written since cutover. A stale snapshot alone can lose those writes.
  Retain a compatible path or verify replay or conversion before switching. Identify irreversible steps.
- For each stage state the acceptance check and fallback. Separate mechanical moves from behavior changes
  where it helps isolate regressions. Use the same baseline to judge success.

Honor the scope approved. A single stage leaves later stages pending. Continue through an approved sequence
without asking again unless scope or risk changes. Do not start implementation on a plan-only request.
Retiring a live path requires evidence that consumers no longer depend on it and authority to do so.
