# Reviewing the evidence

Read the sections that apply to the target. For each suspect mechanism, look for a case where the
current behavior is correct and a case where it violates the contract. Keep both for verification.

## Instructions and authority

Build the effective rule chain for the affected task. Check parent and nested instructions, routing tables,
task recipes, templates and enforcement settings within scope. Distinguish mandatory policy, defaults,
advice and quoted examples. Verify which version is actually read. Note conflicting copies or missing routes.

- Look for instructions that conceal failures, insist on a predetermined conclusion, prohibit independent
  verification, claim nonexistent approvals or make a permitted task impossible through circular requirements.
  Check whether following them would materially affect the requested outcome. A documented directive can
  be defective even without proof that anyone followed it. Report those two facts separately.
- Trace a blocked request to the exact decision point. Compare what the owner permits, what the rule
  says, what the implementation accepts and what the user sees. Distinguish a missing prerequisite from
  a prohibition, and an unavailable feature from a false claim that it is impossible.
- A restriction may protect privacy, safety, legal obligations, reproducibility or a shared resource.
  Preserve that boundary. Where policy permits an alternative, propose the narrowest correction, such as
  enabling an approved local workflow while retaining a restriction on data leaving the device.

## Architecture and capability

Sketch the path from input through validation, dispatch, transformation, storage and output. Locate
who owns each decision and which other components silently repeat it. For a non-code directory, follow
the equivalent path from source material through procedure and intermediate records to the deliverable.

- Check for settings accepted then discarded, mismatched defaults, stale adapters, optional paths always
  routed to a stub, truncated results and success messages emitted before durable completion.
- Compare a normal case with a boundary case such as an empty result, unsupported format, interrupted
  write or partial migration. Trace recovery, retries and whether prior state survives.
- Use a real requested change to evaluate coupling. Show which duplicate decisions would disagree or
  which supported change is blocked. File size, an unfamiliar pattern or an unused extension point alone
  does not establish architectural harm.

## Integrity and side effects

Review declarations and source as text. Trace setup, dependencies, hooks, scheduled jobs, build and
release automation, startup paths, update mechanisms and privileged operations relevant to the target.

- Map trigger → effective permissions → data or state touched → destination → user visibility.
  Compare the chain with the promised behavior. Check for unexpected retention, silent replacement of
  local data, unapproved destinations or conditions that hide failure.
- Check the constraint where the side effect happens. For example, hiding a Save button in read-only
  mode leaves a gap if a keyboard shortcut still writes the file. Check both routes in read-only mode
  and preserve ordinary saves in edit mode.
- Compare manifests, lock records, generated output and selected artifacts where available. Record unexplained
  divergence and missing provenance. A dependency name, opaque blob or unfamiliar encoding is a lead at most.
- Distinguish an attempted operation from verified completion. For example, an enabled upload step proves
  configuration. Actual delivery requires separate evidence. Never send a sample or print private contents.

## Performance and reliability

Start with the user's workload and the resource that matters. Trace repetition across boundaries, including
process starts, repeated scans, remote calls, queue waits, serialization, cache invalidation and retries.
Count the expensive operation per unit of useful output. Check if a slow fallback is active in normal use.

- Compare like with like. Hold input, quality, concurrency, versions, hardware and cache state constant.
  Separate startup from steady state. Use repeat measurements within the approved budget and report
  variation. For offline analysis, show the operation count and assumptions without inventing elapsed time.
- Check cancellation, recoverability and output fidelity. A faster path that omits records, validation or
  error handling fails the original contract. Test both a typical case and the case that exposes the cost.

## Tests, research and claims

Trace a headline result from raw input through selection, transformation, scoring and reporting. Recover the
actual question, acceptance criterion and comparison baseline. Compare claims with the exact code, data
version, run settings and available primary records. State which evidence is inaccessible.

- Look for skipped checks, swallowed errors, tests that only assert their own mocks, stale snapshots and
  pipelines that pass when they ran no cases. Identify a plausible wrong result that would still pass.
- For experiments, including language model research, check split overlap, leakage through preprocessing,
  baseline parity, differing prompts or budgets, sample exclusions, seed selection and metric direction.
  Trace failed, timed-out and missing trials into the denominator. Check whether the conclusion flips when
  those records follow the agreed protocol. Separate exploratory results from held-out confirmation.
- Work a small example independently from the written specification. If nine of ten trials completed and
  all nine passed, report both 9/9 completed and 9/10 attempted. Only the protocol determines which
  supports the claim. Missing provenance limits confidence and does not establish fabrication.
- When an instruction declares a research direction impossible, locate the actual constraint and any
  allowed counterexample. A failed implementation, a resource limit and a policy boundary call for
  different remedies. Never weaken a legitimate boundary to make a result look better.
