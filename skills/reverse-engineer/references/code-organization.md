# Code organization

For a new project adopting this example, these conventions apply from M0's `check.py` to the last system of a rewrite. The size
limit, the header comment and the section dividers are checks (`checks.md`); the project's `code-organization.md`
rule holds only what a check can't judge: the skeleton and how to split.

## File size

| Lines in the file | What to do |
|---|---|
| up to 1000 | Fine. |
| 1001–1200 | Split it when a clear seam makes it easier to maintain. If you keep it whole, say why in your report. |
| over 1200 | Split by responsibility under the agreed size policy. |

- Split along responsibilities (one system, format, protocol area or layer per file), never into arbitrary halves or a
  `utils2`. Update every import and caller in the same step.
- Generated code and pure data tables are exempt: the size check skips the data folders (`DATA_DIRS`) and
  the globs in `SIZE_EXEMPT`.
- Before adding to a file that's already over 1000 lines, split it first or put the new code in its own file.

## One job per file

- Each file does one thing, and its name says what. Group files in folders by system or module.
- Entry points (`main`, `index`, `init`) wire things together and hold no logic of their own.

## Section order

Order a file from what it needs, through what it holds, to what it does:

1. **Header:** 1–3 lines on what the file is for.
2. **Imports and dependencies.**
3. **Constants and config:** named values, never magic numbers in function bodies. A value from the target (an
   opcode, an offset, a formula constant) names its finding in a comment.
4. **Types:** classes, structs, enums, type aliases.
5. **State:** module-level variables, grouped and commented by purpose.
6. **Private helpers.**
7. **Public API:** what other files use.
8. **Setup and exports:** initialization, the entry point, the export or return.

Leave out the sections a file doesn't need, and never leave a divider with nothing under it. A placeholder module is
just its header comment until code arrives. Where the language has its own idiomatic order, follow it and keep the
spirit (Rust puts `#[cfg(test)] mod tests` at the bottom; Python ends with `if __name__ == "__main__":`; a Luau module
returns its table last).

## Section dividers

- One style for the whole project. The check's default is a comment, two box-drawing dashes, the section name and a
  run of dashes: `# ── Constants ───` in Python and shell, `// ── Public API ───` in Rust, C# and JavaScript,
  `-- ── State ───` in Lua. Another style means changing `DIVIDER` in `check.py`.
- Only files under about 40 lines may skip dividers.
- Inside a long section, group related functions under a smaller sub-heading comment.
- Launchers (`.bat`, `.cmd`) stay plain ASCII and use `rem -- Section --` lines instead.

## Comments and naming

- Comment why, not what, in one short line. Give each public function a one-line doc comment.
- No commented-out code, no stray debug output.
- Variables live in the narrowest scope that works. Module state lives only in the State section.
- Names follow the language's conventions, and the same thing has the same name everywhere: in the code, the data
  files and the findings.

## The project's rule

M0 writes this as `.agents/rules/code-organization.md`, with `paths:` covering the code folders that exist (`tools/**`
at first). Each milestone that creates a code folder adds its glob, and each new language adds its skeleton.

````markdown
---
paths:
  - "tools/**"
---

# Code organization

`check.bat` enforces the size limit, the header comment and the section dividers. The rest:

- One job per file, named for what it does. Entry points only wire things together.
- Split a file along its responsibilities (one system, format or layer per file), never into halves, and update every
  import in the same step. Before adding to a file over 1000 lines, split it first.
- Read our data from the part's own data folder (`game/<part>/data/`) and the target's assets from `_data/extracted/`,
  through a path relative to the project or an environment variable.
- Comment why, not what. A value from the target names its finding.
- Skeleton:

  ```python
  """Archives: reads the target's .pak files into an index of (name, offset, size)."""

  # ── Imports ──────────────────────────────────
  import struct

  # ── Constants ────────────────────────────────
  MAGIC = b"PAK1"  # docs/findings/file-formats.md, "Archive header"

  # ── Public API ───────────────────────────────
  def read_index(data: bytes) -> list[tuple[str, int, int]]:
      """Returns (name, offset, size) for every file in the archive."""
      ...
  ```
````
