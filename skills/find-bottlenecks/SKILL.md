---
name: find-bottlenecks
description: Find performance bottlenecks and rank ways to save time in an app or its development workflow. Use when asked what's slowing us down, how long builds or tests take, why startup or an interaction is slow, or where optimization would pay off.
---

# Find bottlenecks

Identify who waits, what they wait for and how much of that wait could realistically go away.
For a timing question, lead with the duration. For an optimization review, lead with the best
supported opportunity. Keep an audit to findings and recommendations unless changes were requested.

## Choose the work to time

Follow the user's scope. For a broad review, check both the app and the path from an edit to
working, tested software. Find the project's usual commands and representative inputs. Include
build and test durations where applicable. Name any important path you couldn't measure and why.

| Where time goes | What to distinguish |
|---|---|
| Builds and reloads | Fresh build, rebuild after a typical edit, unchanged rebuild. Check which inputs invalidate caches and which steps rerun for identical output. |
| Tests | Focused run and full suite. Separate discovery, compilation, fixtures, test bodies, retries and teardown. Check for repeated process or service startup. |
| CI and recurring tasks | Queue time, setup, execution and handoffs. Look for duplicated work across jobs, uneven shards and repeated manual steps. |
| App startup and use | Launch to usable, action to visible result, then any remaining work that blocks the next action. Trace stalls across rendering, CPU, I/O and dependent requests. |

Use the metric that captures the symptom. A fast average can hide frame drops or slow requests.
For intermittent delays, compare slow traces with typical ones and report how often they occur
when the sample supports it.

## Establish a baseline

- Start with existing timings, traces and logs. Check what each timer includes. For missing
  evidence, time the normal end-to-end command or action with project tools or a monotonic clock.
  Record the command or steps, workload, build mode, environment, cache state and outcome.
- Inspect side effects before running a benchmark. Respect read-only requests. Use safe local
  fixtures and bounded runs. Use an isolated output directory for a fresh build when supported.
  Leave working files and existing caches intact. Don't trigger remote jobs or load live services
  without authorization.
- Separate cold and warm runs. Keep inputs, worker counts and other conditions comparable.
  Repeat inexpensive samples and give the count, median and range. Label a single run as such.
  Avoid expensive repeats once the next useful check is a narrower trace.
- Count failures and retries separately. When someone waits for success, report the full
  elapsed time from the original trigger, including failed attempts and backoff. Give the
  successful attempt's duration separately.

If the user asked only how long it takes, stop after the duration, measurement context and
any limits that affect the answer. Continue for questions about causes or improvements.

## Explain the delay

Follow the elapsed time from trigger to completion. Use a phase breakdown, profiler, timeline
or operation counts to locate the work that holds up the result. Check whether it scales with
input size, repeats unnecessarily or waits on a dependency. Trace the cause to a specific command,
file and symbol, job or trace span. Check a competing explanation with the cheapest useful comparison.

Count overlapping work once. If parallel jobs take 90 s and 80 s and both must finish, cutting
30 s from the first saves only 10 s at that join. Include downstream dependencies and any work
shifted to a later step. Keep compute cost separate from time a person actually waits.

For matched runs, work out the end-to-end wait before and after each change for each input.
Summarize the differences. For average daily savings, weight them by how often each input
occurs. Separate job medians lose which jobs overlapped and which finished last. If that's
all you have, label any projection as conditional. If the ranking could change, say which
per-run timings would settle it.

## Recommend what to change first

Rank by recoverable time per occurrence and frequency, weighed against effort, risk and confidence.
Use observed or supplied frequencies for totals. When frequency is unknown, give per-run figures
or the break-even point. Avoid adding savings from fixes that remove the same work.

For each material finding, give the baseline and evidence, likely cause, smallest useful change,
expected saving with its basis, trade-off and a repeatable check. Distinguish measured improvements
from estimates, upper bounds and untested leads. Code alone can show repeated work. If the time
cost is unknown, say so and give the measurement that would settle it. Omit speculative fixes.

When implementing an authorized fix, isolate the change and repeat the original workload under
matching conditions. Verify equivalent outputs, test coverage and user-visible behavior. Check for
stale caches, lost validation or delays pushed into the next action where relevant. Report the
before and after times and the difference. Flag gains lost in normal variation as inconclusive.
