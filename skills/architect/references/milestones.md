# Milestones

A milestone delivers a reviewable outcome with a named check. Use the existing tracker and identifiers.
A small change can be one step. For a staged project, present each goal, paths, dependencies, risk, success
criterion and recovery action. Show the next authorized steps in enough detail to review.

## M0 when a baseline matters

- For a migration, capture representative input/output, failure behavior, data format and test status before
  moving anything. Record existing failures separately. Do not silently exempt new failures.
- For a new product, establish the first usable path and its check. Include a larger scaffold only when
  approved. For an existing approved baseline, reuse it after checking the relevant assumptions.

## Sequence by dependencies

For example, move a persistence layer behind the existing public interface before changing its format.

| Goal | Acceptance | Recovery |
|---|---|---|
| Introduce a storage adapter | Both paths return the same records for the fixture | Keep the prior reader available |
| Change the representation | Round trip an old sample, handle partial writes, verify counts and IDs | Retain verified originals and a compatible reader |
| Switch callers | Compare outputs and error handling through the public entry point | Restore the previous selection without losing intervening writes |

Only retire an old path after its consumers and retention requirements have been checked and the owner
authorizes it. Separate a destructive step from ordinary implementation.

## Finish

Run the smallest reliable check during development and the relevant integration checks at the boundary.
Review the diff, record the result and list remaining work. Advance only through approved milestones.
Commit only when the user requests it or their project rules authorize it.
