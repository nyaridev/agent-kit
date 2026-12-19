# Checks

Automate recurring or high-impact mistakes when a check is reliable and worth maintaining.
Use existing tools first. Keep instructions for judgment calls, safety boundaries and gaps in coverage.

## Which rules become checks

Decide in the second design pass. Consider a check when a script, linter, type or test can tell right from
wrong without judgment:

| Rule | The check fails when | Usually done with |
|---|---|---|
| File size | a file is over 1200 lines (warns over 1000); generated code and data tables are on its exempt list | a small script |
| Allowed dependencies | a module imports one the design forbids | the stack's import-boundary lint rule, else a small script that reads imports |
| File layout | a file over about 40 lines lacks the section dividers, has them out of order or has an empty one; a file has no header comment | a small script that matches the project's divider style |
| Naming, debug output, commented-out code | the stack's linter rule for each is broken | the linter |
| Agent text | a path named in `AGENTS.md` or the rules doesn't exist, a `paths:` glob matches no file, or the architecture text is over its budget in non-blank lines (`rules-wiring.md` → Keeping rules lean). It skips placeholders (`<name>.ts`) | a small script |

A rule, glob or `AGENTS.md` row about a folder that doesn't exist yet is written in the milestone that creates the
folder, so the agent-text check never needs an exception.

These stay as text, because no check can judge them: what each module owns, where new things go, the "How to add"
recipes, how to split a file along its seams, and the reasons (in the ADRs). A check the user declines also stays a
rule in text.

## One command

- All checks run from one command that prints each failure and then one summary line, and exits non-zero on any
  failure. When the project has a check or test command (`npm run check`, `make check`), add the checks to it.
  Otherwise create `scripts/check.<ext>` in the project's language or shell.
- Use what the project already has first: its linter, type checker and test runner. Add no dependency for what a few
  lines can do. Linters change often: check the stack's current docs for an import-boundary rule instead of trusting
  memory.
- Every failure names the file, the limit and the fix, so the rules don't have to:
  `src/ui/shop.ts: 1250 lines, limit 1200. Split it along its responsibilities (code-organization.md).`
- The command goes in `AGENTS.md` with the project's other commands, and runs in every milestone's done checks.

## Prove each check fails

A check that never fails proves nothing. For each one:

1. Plant a mistake it should catch: a 1300-line file, a forbidden import, a missing or out-of-order divider, a rule
   that names a path that doesn't exist.
2. Run the command. It must fail, naming the file and the fix.
3. Remove the plant and run it again. It passes.

Report each as one line: "planted a `core → ui` import: failed with `<message>`".

## Existing projects

Code that already breaks a check goes on that check's allowlist, each entry naming the milestone that fixes it
(`bot.py: 1381 lines, split in M2`). The list only shrinks: the milestone that fixes an entry removes it, and no entry
is added later.

## Running it elsewhere

Ask in phase 3 where else the command runs, with your pick first:

| Option | Fits |
|---|---|
| By hand and in the done checks | small projects, short-lived tools |
| Also in CI | projects that have CI or will be shared |
| Also in a pre-commit hook | projects that already use hooks, or have several contributors |

## A mistake twice gets a check

When the same mistake shows up a second time (in a review, a failing test, the user's correction), add a check for
it, proved the same way, instead of another line in the rules. To measure whether the text that's left helps agents,
the context-audit skill runs a blinded eval with and without it.
