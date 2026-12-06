---
name: naming
description: Create distinctive names that fit a project's style, lore and audience, and avoid the generic names AI tools reach for first. Covers apps, products, repos, packages, tools, studios and game titles; features and UI labels; and everything inside a game or story world, such as items, weapons, armor, regions, towns, characters, champions, factions, abilities, creatures, quests, currencies and ranks. Also invents the things themselves (weapon, region or character ideas, each with a few names), renames a project's existing names in small approved batches, and matches a named style ("like Guild Wars 2", "dark fantasy") by researching real examples first. Use whenever the user asks to name, rename, title or brainstorm names or labels for anything, asks for game content ideas that need names, or says a name feels generic or AI-made, even if they don't say "naming".
argument-hint: "[what needs a name, and any style or count]"
---

# Naming

Finds names that could only belong to this project. Generic names come from a category's mood words ("shadow",
"nexus", "ember"). Good ones come from specifics: a material, a trade, a place, a person, an event, the way a culture
talks. This skill reads the project for those specifics, builds names from them, and throws out the names every model
reaches for first.

## Principles

- **The project is the brief.** Read what's there (lore, README, existing names, data, UI strings) before asking
  anything. Ask only for what changes the names and can't be found.
- **Specific beats pretty.** Every name is built from something concrete about the thing or its world. A name that
  would fit just as well in another project of the same genre is generic: cut it (the swap test).
- **First instincts are everyone's instincts.** The names that arrive first are the ones every other model and project
  produced too. Note them, then treat them as the list to avoid.
- **The register sets the rules.** A button needs the plainest word, a product needs a distinct one, and a sword needs
  to sound like the people who forged it.
- **Research a named style, don't recall it.** When the user names a game, author or genre, study real examples first,
  then build new names on their pattern without reusing them.
- **Show a few, ask early.** Short output, one pick marked, and batches small enough that a wrong direction costs
  little.
- **Show before writing.** Names and labels go to the user first. Project files change only after the user approves
  them, even when the request says "rename" or "name everything".

## 1. Classify what's being named

| Register | Examples | What wins | Read |
|---|---|---|---|
| Label | buttons, menu items, tabs, settings, fields, error titles | clarity: the word users already have in mind, the same term everywhere | `references/labels.md` |
| Public name | app, product, repo, package, CLI, studio, game title, a named feature, plan tiers, release codenames | distinct in its space, easy to say and spell, a one-line story | `references/public-names.md` |
| In-world name | items, weapons, armor, places, characters, factions, abilities, creatures, quests, currencies, ranks, events | belongs to the world: who named it, in what language, why; fits the rest of the set | `references/worlds.md` |

A game's UI mixes them: "Inventory" and "Equip" are labels, while the shop the player keeps visiting can carry an
in-world name. When unsure, ask whether the user must understand it at a glance to act. If so, it's a label.

## 2. Pick the mode and the count

| The user asks | Do | Default count |
|---|---|---|
| Name a thing ("name my app") | names for it | 5–10 names |
| Ideas with names ("weapon ideas for my game") | invent the things to fit the world, then name each | 5 ideas, 3 names each |
| Rename what exists ("these item names are bland") | the rename flow (section 5) | batches of 5–10 entries, 3 options each |
| Names in a style ("like Guild Wars 2", "dark fantasy") | research first (3.2), then one of the modes above | as above |
| Labels for a screen or flow | one label per element (`references/labels.md`) | one pick, plus an alternative when there's a real choice |

A number the user gives always wins. "A name" still gets several options for the user to choose from.

## 3. Work through it

### 3.1 Read the context

- **In a project:** the README, `AGENTS.md` or `CLAUDE.md`, design and lore docs, wikis, data files that hold names
  (items, quests, localization strings), UI strings and manifests. Grep for proper nouns. Read what the request
  depends on, not the whole repo.
- **Existing names are the house style.** Match their length, structure, language, capitalization and how plain or
  ornate they are. Never rename what wasn't asked for.
- **Settle the brief in your head:** what it is, who sees the name and where (store page, hotbar, tooltip, command
  line), the tone in three words, the cultures or sources behind it, and the limits (length, characters, language,
  platform).
- **A bare request with no project** ("name my game"): ask one short question with examples (what it is, the tone).
  Otherwise state your reading in one line and go.

### 3.2 Research a named style

Only when the user names a style, franchise, author or genre, or when the world borrows from a real culture or trade
you don't know well. Follow `references/style-research.md`: collect real examples from the source, turn them into a
short style sheet, and put the real names on the avoid list. Without web tools, say so and work from memory, marked
as such.

### 3.3 Gather material

Before any names, list 15–30 specifics to build from, in your reasoning:

- **From the project:** its proper nouns, materials, trades, foods, beliefs, laws, places, history, factions and
  mechanics (what the item does, the stat it changes), its art style, and its audience's own words.
- **From one or two real source domains that fit:** a trade's jargon (salt-making, glassblowing, whaling,
  bookbinding), a region's place-name elements, an era's vocabulary, local plants, rocks and weather. Specialist words
  make names feel lived in.
- **For names and ideas (not labels):** the territories from `references/picking.md` step 1.

### 3.4 Purge the defaults, two tiers deep

Before generating, write down what any assistant would answer, in two tiers:

1. **The generic tier:** the first ten names that come to mind (for a notes app: Notely, NoteFlow, MindVault).
2. **The clever tier:** the ten you'd offer if asked to avoid the generic ones: apt real words from the obvious
   territory, the ones that feel quietly smart (for a notes app: Marginalia, Commonplace, Scrapbook). These are what
   other models produce when they try to be original, so they're defaults too.

Neither tier goes in the shown set, however good it looks. Add their main words to this run's avoid list, together
with `references/overused.md`. Don't swap an avoided word for its synonym ("shadow" → "shade" → "umbra"), and don't
rebuild it from the material. Then name the territories both tiers came from (for a notes app: the notebook, the
library, the brain) and strike them for this run.

### 3.5 Generate and pick (names and ideas)

Follow `references/picking.md`, in your reasoning: map territories, generate 30–50 candidates (6–10 per entry when
naming several things), run the kill pass and the default test, search clashes for public names, score the survivors
and show only those that clear the bar. When too few survive, go back to the territories rather than lowering the bar.

### 3.6 Check the set

Before showing, check the set as a whole:

- every name follows the register's rules (no cute word on a button, no plain description as a product name);
- no two names share a first word, an ending or a structure; none are easy to confuse at a glance;
- no more than half come from one territory or one method;
- for public names, say which names you searched and which you didn't.

### 3.7 Present

Short, with no scoring tables or essays:

- **One line on the basis:** the brief as you read it, or the style sheet's gist with 3–5 real examples it came from.
- **Each name with a one-line reason:** where it comes from and why it fits. An idea gets one line on what the thing
  is and its hook in the world, then its names.
- **Mark one pick per set with ★.**
- **End with one question:** which to keep, or which direction to push.

## 4. Output shapes

Names for one thing:

```text
Based on: <what it is, for whom, the tone>.

1. ★ **<Name>**: <where it comes from, why it fits>
2. **<Name>**: <...>
...

<one question>
```

Ideas with names:

```text
**1. <the idea in a few words>**: <what it is or does, and its hook in the world>
- ★ **<Name>**: <note>
- **<Name>**: <note>
- **<Name>**: <note>
```

A rename batch:

| Current | Options (★ pick) |
|---|---|
| <current name> (<type, tier>) | ★ **<A>**: <note> · **<B>**: <note> · **<C>**: <note> |

## 5. Rename existing names

1. **Inventory.** Find every name of the kind asked for (data files, localization, code strings, docs) and count them.
   Note where each appears, and which strings are display names and which are IDs.
2. **First batch.** Up to 10 entries: do them all at once. More than 10: show 5–10, chosen to cover the range (types,
   tiers, cultures), 3 options each. Say how many are left and ask whether the direction is right before going on.
3. **The rest.** Continue in batches of about 15, guided by what the user picked and rejected. Each batch ends with
   the same question.
4. **Keep the tiers.** Common things keep plain, descriptive names made specific to the world (a local material, a
   maker, a trade word). Proper names are for rare and unique things.
5. **Change files only after the user approves the names.** Show the final mapping, then change every place the
   display name appears. Leave IDs, keys, file names and save data alone unless the user asks. Grep for the old names
   afterwards and report any that are left.

## References

| File | Read when |
|---|---|
| `references/picking.md` | every run except labels: territories, candidates, kills, scores |
| `references/overused.md` | every run, at the kill pass |
| `references/worlds.md` | names and ideas inside a game or story world |
| `references/public-names.md` | apps, products, repos, packages, game titles, named features |
| `references/labels.md` | text on controls and screens |
| `references/style-research.md` | the user names a style, franchise, author or genre |
