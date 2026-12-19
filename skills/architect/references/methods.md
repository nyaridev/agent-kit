# Methods: the cheapest way that proves it

Preserve equivalent coverage and isolation. Optimize only when savings justify the change.

## Design for a fast check

In the second design pass, ask of each module: can it be checked without starting the whole program?

- Logic sits in modules a test can call directly; the entry point and the UI only wire them together.
- Anything with many cases of one kind (screens, levels, commands, importers) is listed in one place, so one run can
  walk them all.
- Slow or outside things (network, disk, clock, a device) sit behind one module a test can replace.

When the design can't give a fast check for a part, say so in the ADR's "Harder" line.

## Before expensive repeated work

Estimate the number of cases and setup time. For example, 60 isolated launches at 10 seconds each spend
10 minutes in startup alone. Batch independent cases where safe, reset state per case and log individual
failures. Use separate processes when shared state would invalidate results. Sample representative cases
before scaling and make interrupted batches resumable where the cost warrants it.

## The cheapest check

Use the lowest step that can show the change is right, and go higher only for what it can't show:

| Step | Check | When |
|---|---|---|
| 1 | Type check, lint, compile | after every edit |
| 2 | The tests of the module you touched | after every step |
| 3 | The whole suite and the automated checks | once, in the milestone's done checks |
| 4 | One run of the program driven by a script: one launch, every case walked in the same process, a log line per case | what tests can't reach (rendering, wiring, start-up) |
| 5 | The user's eyes, on one list of everything to look at | what only a person can judge |

## Compare options

Investigate repeated overhead when the gain could outweigh implementation and maintenance. Prefer existing
filters, incremental builds and headless modes. Compare equivalent cases with the same inputs, environment
and correctness checks. Stop optimizing once the simpler option meets the goal.

| Repeated cost | Candidate improvement |
|---|---|
| The whole suite after every edit | The touched module's tests while working, the whole suite once at the done checks |
| A full rebuild and restart for each change | Incremental build, watch mode or hot reload |
| Reading every file to understand a codebase | The tree, the manifests, line counts and a search first; then only the files a decision depends on |
| Moving files one at a time, testing after each | One system moved in one step, its tests run once |
| One tool call per item | One script that loops and prints a summary table |
| A screenshot to read a value | A log line, a test assertion, a state dump |
| Asking the user to check items one at a time | One list they check in one pass |

## Record only reusable results

Document a measured, durable improvement in the project's existing guidance when in scope. Include
conditions, known trade-offs and the command. Do not edit the installed skill during ordinary project work.
