---
name: naming
description: Suggest names for products, stories, game content and interface labels, or plan a coordinated display-name change. Use when choosing words is the task. Skip mechanical file, path and symbol renames with a supplied mapping.
---

# Naming

Start from the user’s brief and the language their audience uses. Honor the requested count, format,
language, tone, exclusions and research limits. Do not invent lore or a research result to justify a name.

## Choose a workflow

- **Quick.** For one name, a label or a short brainstorm, use the supplied context and give the requested
  answer directly. If no count is specified, give one strong answer for a single pick or a short selection
  for an open brainstorm. Skip scoring, mandatory research and follow-up questions.
- **Exploration.** For a public launch, an interconnected set or a specific style, compare distinct
  directions and test the strongest names in use. See `references/picking.md` for techniques.
- **Rename.** For existing display names, follow the mapping and approval steps below.
- **Ideas with names.** Describe each idea’s function and distinctive detail first. Give it a fitting name.
  Offer alternatives only when useful or requested. Match the brief rather than inventing unrelated systems.

Read only the relevant project terms, screens, lore, localization strings or manifests within scope.
Ask a short question only when the missing audience, object or constraint would materially change the answer.
Prefer native choices when supported, otherwise ask in chat.

## Match the use

| Kind | How to select | Read when useful |
|---|---|---|
| Controls, menu items and errors | Use familiar terms, explicit consequences and consistent wording. Test in context. | `references/labels.md` |
| Products, repositories and titles | Check spelling, pronunciation, audience, platform constraints and likely confusion. | `references/public-names.md` |
| Characters, locations and objects | Use a particular material, event, trade, speaker or function. Keep related terms consistent. | `references/worlds.md` |
| Specific source style | Study patterns from relevant examples. Create original names. | `references/style-research.md` |

For a generic mood, use the brief. When matching a specific work, prefer supplied examples or reliable
references where permitted. If sources are unavailable, distinguish an approximation from verified research.
Keep confidential names and unreleased project details out of external queries without permission.

## Select and present

- Try the name where it will appear. Check for confusion with existing entries, truncation, duplicate
  shortcuts, homophones and ambiguity in the intended language. Keep meaningful accents and script.
  Verify unfamiliar meanings or flag uncertainty. Do not claim a native speaker reviewed it unless one did.
- For a set, vary names where variety aids distinction and reuse patterns where they express a family.
  `references/overused.md` offers warning signs for generic drafts. Intentional terminology, accessibility
  and project vocabulary take precedence. No word is disqualified just for appearing on a list.
- Present only the useful options, with a recommendation and short rationale when helpful. Follow an
  output-only request exactly. Distinguish searches performed from unchecked availability. If constraints
  conflict, explain the conflict and offer the smallest adjustment. Avoid repeated generation without progress.

## Rename safely

1. Identify the requested records, languages and consumers. Distinguish visible values from IDs, keys,
   filenames, serialized values, analytics and protocol fields. Preserve stable identifiers by default.
2. Show the proposed mapping. For a large set, start with a representative batch and state how many remain.
   Apply only approved names. An explicit mapping with authorization to edit needs no repeat approval.
   A separate migration is required if a user asks to change persisted identifiers.
3. Edit by key and context. Retain placeholders, markup, plural forms, encoding, translations and unrelated
   text. Avoid global replacements when the same text serves different records.
4. Verify changed screens or data through available checks. Compare key sets, placeholders, references,
   duplicates and remaining occurrences. Report intentionally unchanged strings and unverified locales.
