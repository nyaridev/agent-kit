# Turning rules into checks

Choose a check when a recurring mistake matters and the project can detect it reliably.
Keep the rule when a person must judge the result. A dimension check cannot tell whether
a printed color matches a signed sample.

## Use what the project runs

Inspect existing coverage first. Prefer a setting, type, lint rule or focused test in the
current workflow. Avoid dependencies for a few lines. Respect manual checks. Agree on any
new runner, CI change, hook or permission change before introducing it.

| Risk | Possible check |
|---|---|
| Formatting or import order drifts | Existing formatter or linter configuration |
| A library prints directly or imports the UI | Restricted calls or imports, with the intended exceptions |
| Only one module can open data files | Check file access outside the owner and exercise the public API |
| A supported file no longer opens | Decode a versioned fixture and compare values |
| A project requires a size limit or naming convention | Existing lint rule or a scoped test over owned files |
| A documented entry point disappears | Verify task links and registered command names |
| Protected files or operations | Existing permission controls alongside explicit guidance |

## Verify before trimming

1. Establish the baseline. Reproduce the violation in an isolated fixture and use a valid
   control, including any exception. Keep real source files intact. The failure should
   identify the location, constraint and remedy.
2. Run the focused check through the project's normal entry point where possible. If it
   misses a violation or rejects a valid case, keep the corresponding guidance.
3. Review copies within the approved scope. Trim only what the check covers. Preserve the
   reason, exceptions, permissions and recovery steps that still matter. Flag other owners'
   copies and distinguish existing failures from regressions.
