# Code organization

Use the project's language conventions, generated-file policy, existing formatter and framework layout.
The examples below apply only when adopting that style deliberately. Skip section labels, headers or
dividers where the surrounding code does not use them. Prefer a small cohesive file over empty sections.

## File size

Use an existing project limit when present. Otherwise, evaluate independent reasons to change, coupling,
testability and navigation. Split only where separate responsibilities have clear interfaces. Keep a
cohesive file intact if moving fragments would add indirection. Show the new boundary and proof first.

## One job per file

- Each file does one thing, and its name says what. Group files in folders by feature or module.
- Entry points (`main`, `index`, `init`) wire things together and hold no logic of their own.

## Section order

Order a file from what it needs, through what it holds, to what it does:

1. **Header:** 1–3 lines on what the file is for.
2. **Imports and dependencies.**
3. **Constants and config:** named values, never magic numbers in function bodies.
4. **Types:** classes, structs, enums, type aliases.
5. **State:** module-level variables, grouped and commented by purpose.
6. **Private helpers.**
7. **Public API:** what other files use.
8. **Setup and exports:** initialization, the entry point, the export or return.

Leave out the sections a file doesn't need, and never leave a divider with nothing under it: an empty section is noise
for every reader. A placeholder module is just its header comment until code arrives. Where the language has its own idiomatic order, follow it and keep the
spirit (a Luau module returns its table last; Rust puts `#[cfg(test)] mod tests` at the bottom; Python ends with
`if __name__ == "__main__":`).

## Section dividers

- Mark each section with a short divider comment in one style for the whole project:

  ```
  -- ── Constants ─────────────────────────────
  # ── State ─────────────────────────────────
  // ── Public API ────────────────────────────
  ```

- Use dividers only if they fit local conventions and make navigation easier.
- Inside a long section, group related functions under a smaller sub-heading comment.

## Comments and naming

- Comment why, not what, in one short line. Give each public function a one-line doc comment.
- No commented-out code, no stray debug output.
- Variables live in the narrowest scope that works. Module state lives only in the State section.
- Names follow the language's conventions, and the same thing has the same name everywhere.

## Skeleton

If a skeleton helps and the project adopted this convention, adapt the example to its language.

```lua
-- Inventory: holds a player's items and enforces stack limits.

-- ── Dependencies ──────────────────────────
local Signal = require(script.Parent.Signal)

-- ── Constants ─────────────────────────────
local MAX_STACK = 99

-- ── State ─────────────────────────────────
local Inventory = {}
local itemsByPlayer = {}

-- ── Private helpers ───────────────────────
local function clampStack(count)
	return math.clamp(count, 0, MAX_STACK)
end

-- ── Public API ────────────────────────────
--- Adds `count` of `itemId` to the player's inventory.
function Inventory.add(player, itemId, count)
	-- ...
end

return Inventory
```
