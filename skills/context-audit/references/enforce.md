# Turning rules into checks

## Pick the mechanism

Use what the project already runs, in this order: a setting in a tool it has, a rule in its linter, a type, a test in
its suite, a short script its check command runs, an agent permission or hook. Add a dependency only when it replaces
more code than it costs.

| Rule kind | Mechanism |
|---|---|
| Formatting, quotes, import order | the formatter's config (Prettier, Ruff, Black, gofmt, rustfmt, StyLua) |
| Banned calls (`print`, `console.log`, `any`, `unwrap`) | the linter's rule for it (Ruff `T20`, ESLint `no-console`, Clippy `unwrap_used`) or a restricted-syntax rule |
| Module boundaries ("ui never imports db") | ESLint `no-restricted-imports`, import-linter, dependency-cruiser, or a test that parses imports |
| File or function size | the linter's max-lines rule, or a test that counts lines |
| File and folder names | a test that walks the tree |
| Shapes and invariants ("IDs are strings", "never null") | strict type checking, branded or newtype types, a schema check at the boundary |
| "Use pnpm, not npm" and similar | the `packageManager` field, a lockfile check, a preinstall guard |
| "Run X before you finish" | X joins the one check command, and CI runs it |
| Paths and commands named in docs must exist | a test that checks every path and script the agent docs name |
| Generated or vendored folders are read-only | an agent permission that denies edits there (Claude Code: `permissions.deny` in `.claude/settings.json`), plus a CI check that regenerates and compares |
| Commit message format | a `commit-msg` hook or a CI check |
| Secrets, force-push, destructive commands | permission deny rules or a pre-tool hook, `.gitignore`, a secret scanner in CI |

## The one check command

- The project has one command that runs every check (format, lint, types, tests, custom checks), in one process where
  it can, and prints the failures plus one summary line. If it has none, add it the project's way (a `package.json`
  script, a Makefile or justfile target, a script) and name it in the root file.
- A failure says what to do: "src/ui/Button.tsx imports src/db: go through src/api", never "rule 14 failed". The
  message replaces the prose, so it has to carry the instruction.

## Prove it bites

For every new check:

1. Plant the smallest violation in a real file.
2. Run the check command: it must fail, and the message must name the fix.
3. Revert the plant and run it again: it must pass.

Report each as "bites: planted X, failed with Y".

## Then delete the prose

- Grep every agent-facing file for the rule's key words, and remove every copy.
- Don't leave "this is enforced by X" behind: the failing check says it when it matters.
- Remove restated and stale claims in the same pass.

## Shrink the root

The always-loaded file keeps only:

1. The one check command, and how to run a single test.
2. The guardrails, one line each.
3. Judgment that applies to every task, one line each.
4. Pointers to path-scoped rules, skills and docs, only where an agent couldn't find them by name.

Everything else moves to a path-scoped rule, a skill or an on-demand doc, or goes. Keep the project's own files and
structure; don't introduce a new rules layout to do this.
