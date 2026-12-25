# Code organization

Follow the language, framework, formatter and project conventions. Find a nearby feature that
uses the same extension point. Reuse its registration, testing and error paths where they fit.

## Find a useful boundary

- Group code by feature or responsibility. Give each invariant a clear owner. Keep writes behind
  that owner's API so callers cannot bypass validation. Keep dependencies flowing toward the logic.
- Keep entry points focused on wiring. Separate independently testable decisions from UI, storage,
  clocks and network calls where that removes expensive setup or makes failures reproducible.
- Consider a split when unrelated changes collide, dependencies cross layers or a behavior cannot
  be tested in isolation. Name the smaller interface and the check that proves callers still work.
  Keep a cohesive file intact if splitting would only scatter related code.
- Before adding a fallback or copying a rule, identify the supported case or independent policy
  that requires it. Preserve existing compatibility and validation at trust boundaries.
- File length alone is never a reason to split. Do not introduce line budgets, warnings or size checks.
  For generated output, evaluate the source or generator. Preserve existing project requirements.

## Inside a file

Use consistent domain names and the narrowest useful scope. Group related functions together.
Explain surprising constraints near the code. Follow local section and public API conventions.

Where the project wants explicit sections, one possible order is purpose, imports, constants, types,
state, private helpers, public API, then setup and exports. Adapt it to the language. Keep dividers
only where useful and omit empty sections.

For example, a project that uses section comments might keep inventory state private and expose
a query without exposing the table.

```lua
-- State
local counts = {}

-- Queries
local function count(itemId)
    return counts[itemId] or 0
end

return { count = count }
```
