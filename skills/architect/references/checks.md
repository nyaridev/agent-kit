# Checks

Automate recurring or high-impact mistakes when a check is reliable and worth maintaining.
Use existing tools first. Keep instructions for judgment calls, safety boundaries and gaps in coverage.

## Which rules become checks

Consider a check when a script, linter, type or test can tell right from
wrong without judgment:

| Rule | The check fails when | Usually done with |
|---|---|---|
| File size | a file exceeds the agreed size budget; generated code and data tables are on its exempt list | a small script |
| Allowed dependencies | a module imports one the design forbids | the stack's import-boundary lint rule, else a small script that reads imports |
| File layout | a file under a documented layout policy lacks the section dividers, has them out of order or has an empty one; a file has no header comment | a small script that matches the project's divider style |
| Naming, debug output, commented-out code | the stack's linter rule for each is broken | the linter |
| Agent text | a path named in `AGENTS.md` or the rules doesn't exist, a `paths:` glob matches no file, or the architecture text is over its budget in non-blank lines (`rules-wiring.md` → Keeping rules lean). It skips placeholders (`<name>.ts`) | a small script |

A rule, glob or `AGENTS.md` row about a folder that doesn't exist yet is written in the milestone that creates the
folder, so the agent-text check never needs an exception.

These stay as text, because no check can judge them: what each module owns, where new things go, the "How to add"
recipes, how to split a file along its seams, and the reasons (in the ADRs). A check the user declines also stays a
rule in text.

## Integrate without churn

Use the project's existing test and lint entry points. Add a combined command only when agreed and useful.
Keep independent test environments separate when isolation matters. Respect explicit manual-only requests.
For an approved size check, use project thresholds and documented exceptions. Layout checks apply only
where an agreed convention is enforceable without fighting the formatter.

Use an isolated fixture with a known violation, then a valid control. A useful failure identifies the path,
the violated invariant and the remedy. Confirm both paths without editing unrelated working files.

Record pre-existing failures separately. If a staged migration needs a temporary exception, identify the
exact condition, owner and removal milestone. Detect new regressions even in grandfathered files. Never
exempt security, data integrity or permission boundaries to obtain a passing build.

Consider recurring failures for automation when the maintenance cost is justified. CI and hook installation
require explicit scope. A slow check can run separately if the release criteria still cover it.
