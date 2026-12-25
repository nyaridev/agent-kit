# Enforce a boundary

Use the project's existing tools. Automate when a repeatable, high-impact mistake can be
detected reliably. Keep ownership rationale and exceptions that need judgment in the relevant guidance.

| Risk | Useful check |
|---|---|
| A domain module reaches into the UI | Package visibility, dependency declaration or import-boundary lint |
| Callers bypass the only writer | Restrict access to the adapter and exercise the public write path |
| A reader can no longer open supported files | Read versioned fixtures and compare decoded values |
| A moved component disappears from discovery | Compare an independent inventory with registered entries |

Prefer a focused check in the existing runner. For a new guard, exercise a violating fixture and a
valid control in isolation. The failure should identify the location, constraint and remedy.
Distinguish pre-existing failures from regressions. Scope temporary exceptions to the specific
violation and state when they expire. Keep data integrity, security and permission checks intact.

Respect manual-only workflows. Change CI and hooks only when authorized. See
[fast iteration](methods.md) when a check introduces repeated startup or rebuild costs.
