# Test review

For a question about an assertion, start with the behavior it checks. Stop when the available
evidence answers the question. Use the baseline below for suite health, timing and reliability
reviews, or when the decision depends on run history.

## Establish the baseline

Start with available reports for the same revision and configuration. Separate elapsed suite time,
summed test durations, CI wall time and retries. Identify what gates completion, including queueing,
setup, builds, parallel jobs and teardown. A faster job off the critical path may save compute alone.

Use authorized run history, regression fixes and review evidence over the requested period. Report
the window, sample size, failed runs, known unrelated failures and unknowns. Keep first failures
visible when retries pass. Distinguish infrastructure failures from product defects and test faults.
Missing history means unknown value. A quiet test may protect a rare, costly failure.

Use existing evidence before requesting execution. When authorized, reproduce a suspect test in
isolation and in its original group. Control revision, environment, seed and order, then vary one
factor. Record failures per attempt. Bound reruns by cost and stop when the next run cannot inform
the decision. Reserve repeated full suites for suite-wide interactions or an explicit request.
A passing retry alone cannot locate the fault or establish stability.

## Find the behavior each test protects

Map unit, integration and end-to-end coverage to the behavior each layer can observe.
Check discovery, skips, filters, retries and required jobs before trusting a green result. Trace
the input through setup and mocks to the production path, then to the assertion. Name a plausible
regression the test would catch and what would still pass. If a bug needs a different input,
check whether another test covers it. Keep a sound assertion and report any missing case separately.

Distinguish a static counterexample from an observed failure. If authorized, replay a known bug
or inject one isolated fault in a copy and compare the old and proposed checks on both correct
and broken behavior.

| Suspicion | Check before recommending a change |
|---|---|
| Empty assertion, self-comparison or mocked result | Would wrong output pass? Does the test separately check startup, wiring, side effects or errors? |
| Duplicated cases | Compare inputs, boundary values, platforms, failure modes, diagnostic value and independence of the expected result. |
| Type or framework guarantee | Check runtime inputs, serialization, configuration and the project's integration with the framework. |
| Removed feature | Verify that absence is no longer a contract. Preserve checks against a return of unsafe or forbidden behavior. |
| Flaky or slow test | Look for shared state, clock, order, contention, repeated setup and real races. Preserve the signal while fixing the cause. |

## Decide and verify

Classify covered tests or equivalent groups. Give paths and evidence. Highlight tests linked to
real regressions and explain what they caught. Avoid a target percentage for cuts.

- **Keep** unique behavior, important risks and useful integration coverage.
- **Improve** weak assertions, unreliable setup or expensive checks with meaningful coverage.
- **Consolidate** only when a named remaining check catches the same failures on the required paths.
- **Consider retiring** a test only with evidence that it protects no remaining contract or useful signal.
- **Unresolved** identifies the missing consumer, historical evidence or reproduction.

Recommendations grant no authority to remove tests, change CI or publish results. After authorized
changes, compare matching runs with the same cache and concurrency settings. Recheck known regressions,
test discovery and required integration coverage. Report elapsed time and reliability separately.
If CI time stays flat, trace the longest dependency chain before proposing further cuts.
