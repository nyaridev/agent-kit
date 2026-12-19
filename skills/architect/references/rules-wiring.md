# Rules and how they connect

The ADRs explain the architecture, the checks enforce what a machine can (`checks.md`), and the rules tell agents
the rest while they work. Write them in phase 4, after the checks.

## Where the rules go

Use the project's existing portable rules directory or `.agents/rules/architecture/`. List each topic in
`AGENTS.md` with its scope. Keep one copy. Keep runtime configuration separate.

## Optional topics

Use a short existing section for a small project. Split architecture guidance into an overview, module
recipes or code conventions only when distinct tasks need them. Name actual locations and when to read
them. The overview can summarize ownership and route readers to the current decision index.

### "How to add" recipes

They come from the third design pass. Each one is a few numbered steps that name the folders and files:

```markdown
## How to add a system

1. Create `src/systems/<name>/` with `<name>.ts` (the system) and `index.ts` (exports only).
2. Register it in `src/systems/registry.ts`.
3. Talk to other systems only through events in `src/core/events.ts`, never by importing them.
```

### Scoped rules

Describe scope in the task map. Optional `paths` globs can document file scope when supported. Verify
that each matches the intended files. Never rely on unspecified automatic loading. Keep the map short
enough to scan. Use a word or line budget only when the project adopts one.

## Replacing old rules

Inventory guidance affected by the design. Compare each relevant claim with code, configuration, tests
and accepted decisions. Flag contradictions and explain the proposed replacement. Retain the reason for
exceptions, user decisions, safety boundaries, local observations and unrelated rules. Preserve records
and follow the project's retention rules. Mark superseded guidance only after the new path works.
Update routes and check that all affected readers can reach the new instructions.
