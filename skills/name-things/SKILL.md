---
name: name-things
description: Suggest or compare names for products, stories and game content, write UI labels, or rename display text while preserving IDs. Skip mechanical file, path and symbol renames with a supplied mapping.
---

# Name things

Start from the user’s brief and the language their audience uses. Honor the requested count, format,
language, tone, exclusions and research limits. Do not invent lore or a research result to justify a name.

Read only the relevant project terms, screens, lore, localization strings or manifests within scope.
Ask a short question only when the missing audience, object or constraint would materially change the answer.
Use built-in choices when available, otherwise ask in chat.

## What should the user get?

- **A pick or a label.** Give one answer. For a simple request, skip research and scoring.
- **A comparison.** Show which constraint decides the choice. Stay within the supplied options
  unless the user invites new ones. If none fit, explain why.
- **A shortlist.** Offer a few distinct options. Give a short reason for each and mark the strongest pick.
- **A set.** Give one name per entry by default. If the user also wants ideas, pair each name with
  a distinctive function that fits the project. Offer alternatives only when useful or requested.
- **A rename.** For changes to existing display text, also follow the scope and approval steps below.

See `references/picking.md` when you need more directions or a way to break a tie.

## Match the use

| Kind | How to select | Read when useful |
|---|---|---|
| Controls, menu items and errors | Use familiar terms, explicit consequences and consistent wording. Test in context. | `references/labels.md` |
| Products, repositories and titles | Check spelling, pronunciation, audience, platform constraints and likely confusion. | `references/public-names.md` |
| Characters, locations and objects | Use a particular material, event, trade, speaker or function. Keep related terms consistent. | `references/worlds.md` |
| Specific source style | Study patterns from relevant examples. Create original names. | `references/style-research.md` |

Treat “as bleak as this game” as tone guidance. For “match how this game names towns,” use supplied
town names first. If examples are missing, consult reliable sources when permitted or flag the match
as approximate. Keep confidential names and unreleased project details out of external queries without
permission.

## Select and present

- Try the name where it will appear. Check for confusion with existing entries, truncation, duplicate
  shortcuts, homophones and ambiguity in the intended language. Keep meaningful accents and script.
  Verify unfamiliar meanings or flag uncertainty. Do not claim a native speaker reviewed it unless one did.
- For a set, keep what marks the family and vary what distinguishes each member. Try swapping two
  names. If both fit just as well, look for a more specific detail in the brief. Check that the part
  that differs is visible where the names appear together.
- Consult `references/overused.md` only when drafts feel generic or repetitive. Keep familiar
  words that fit the brief, improve accessibility or match project terminology.
- Follow an output-only request exactly. Distinguish searches performed from unchecked availability.
  If constraints conflict, explain the conflict and offer the smallest adjustment.

## Rename safely

Identify the requested records, languages and consumers. Distinguish visible values from IDs, keys,
filenames, serialized values, analytics and protocol fields. Preserve stable identifiers by default.
Changing persisted identifiers requires a separate migration.

- **Proposal only.** Show the requested scope, including the full list if asked. Pair each old value
  with its replacement and include the key or screen when labels repeat. Stop before editing.
- **Choosing new wording before an edit.** Show the mapping for approval first. For a large open-ended
  rename, sample across groups such as item types and tiers, state how many remain and ask about the direction.
  Approval of a sample covers only those entries unless the user authorizes the rest.
- **Approved mapping and permission to edit.** Before editing, check each current value against
  any supplied original and each replacement against the placeholders, markup and plural forms
  the string requires. Skip and explain stale or incompatible entries. Apply independent valid
  changes without asking again.

Edit by key and context. Preserve encoding, translations and unrelated text. Avoid global
replacements when the same text serves different records. Verify changed screens or
data through available checks. Compare key sets, placeholders, references, duplicates and remaining
occurrences. Report intentionally unchanged strings and unverified locales.
