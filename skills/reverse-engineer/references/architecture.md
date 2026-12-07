# Designing a code folder

Each code folder is designed before its first line of code: a part in `game/` or `app/` (`server-emu/`, `server/`,
`client/`, `shared/`), or a tool in `tools/<tool>/` (an extractor, a converter, a packet logger). One-file scripts in
`tools/scripts/` need no design. The design comes from recon: the system map says what the folder must hold, in what
order it will grow, and where its seams are.

## When

The milestone that writes a folder's first code starts with its design, after the route and the language are settled
(M1). Show the design with that milestone's steps, so one yes covers both, and record it before any of the folder's
code. A folder added later (the rewrite's `server/`, a second tool) gets its own design in its own first milestone.

## Size it

| Folder | Looks like | ADR | Rule | Checks it adds |
|---|---|---|---|---|
| Tool | a handful of files that do one job | none, unless a choice is hard to undo | `<tool>.md` | its glob in the `code-organization.md` rule |
| Part | an emulator, a server, a client: many systems | `NNNN-<part>-architecture.md` | `<part>.md` | its boundaries, and its glob |

No layers, patterns or extension points for needs no row of the system map has.

## Three passes

Do all three before showing anything.

1. **The design.** The modules and what each owns; which may use which, in one direction; where state lives; how data
   comes in (our data files from the folder's `data/`, the target's assets from `_data/extracted/`, packets, input)
   and goes out; the folder tree and names. Cut along the target's own seams: each row of the system map that lands
   here becomes a module of its own, and what several rows share (packet framing, the data loader, the archive reader)
   sits below them and knows nothing of them. Use the language's own conventions (crates or packages, its test
   layout) before inventing anything.
2. **The critique.** For each module, name what it gains, what it costs and what would break it, and cut what no row
   needs. Check that each module can be tested without the original client or the whole program (`methods.md` → The
   cheapest check): logic called directly with the target's own bytes, handlers fed captured packets, and slow or
   outside things (sockets, the clock, files, the client) behind one module a test can replace. Give each rule its
   form: a check when a script can tell right from wrong (`checks.md`), text only when it can't.
3. **The future.** Walk the next three rows of the system map through the design, and the step the route grows into
   (`routes.md`: the emulator's rules reused by our own server, a client beside it). Each must land in one obvious place
   without touching unrelated modules. When one doesn't, fix the design. These walkthroughs become the "How to add"
   recipe.

Settle on one design. The other options go in the ADR's "Options considered", not in the message.

## Show it

With the milestone's steps, in about 20 lines, one short line per item:

1. **Direction:** one sentence.
2. **Tree:** the folder's top two levels, a short comment on each.
3. **Modules:** what each owns and what it may use.
4. **Checks:** what each new one fails on (a boundary, the folder's glob).
5. **Records:** the ADR (title, decision, main trade-off) and the rule file by its full path.

## Record

Before any of the folder's code, in this order:

1. **Checks first** (`checks.md` → Adding to it): each boundary as a `BOUNDARIES` entry or the language's own, and the
   folder's glob in the `code-organization.md` rule. Prove each new one fails on a planted mistake, then remove the
   plant.
2. **The ADR** (`records.md`), for a part: the context from the findings and the map, the decision with its modules
   and which may use which, the options considered, and a "Later" consequence for each walkthrough.
3. **The rule** `.claude/rules/<folder>.md`, with `paths:` for the folder: what each module owns, where new things go,
   how it's tested, and the "How to add" recipe. The allowed dependencies are in the check, the reasons in the ADR;
   the rule repeats neither. Add its row to `AGENTS.md` → Rules, and the folder's row to → Folders.
4. **The skeleton:** the build file, an entry point that runs, each module as its header comment until its code
   arrives. Run `check.bat`.

Then the milestone goes on with its system: findings first, then the smallest version that works end to end.

## "How to add" recipes

A few numbered steps that name the folders and files, so the next system lands where the design put it:

```markdown
## How to add a packet handler

1. Write the packet's layout in `docs/findings/protocol.md` first, with its source.
2. Add its struct to `src/protocol/<area>.rs`, with a test that decodes a published packet (hex, with its source)
   from `tests/captures/`.
3. Handle it in `src/systems/<system>/`, and reach other systems only through `src/world/`.
4. Register it in `src/systems/mod.rs`.
```

## Off the design

When the work needs something the design didn't cover (a module that must use one it may not, a system that fits
nowhere), stop. Propose a new ADR or one that supersedes it, get a yes, and update the checks and the rule before the
code. When the user changes direction, the same order: ADRs, checks and rules first, then the code.
