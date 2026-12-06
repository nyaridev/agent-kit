# Picking names: territories, candidates, kills, scores

How every name in this skill is found and chosen, whatever the register. The method is adapted from
[glacierphonk/naming](https://github.com/glacierphonk/naming) (MIT), extended to in-world names and to the names a
model produces by default.

Steps 1–6 are internal. The user sees only the names that survive step 6, never the raw list, the kills or the scores.

## 1. Map territories before any names

Write the thing's core job in one plain sentence, without features: "watches a folder and puts each new file where it
belongs", "a hook for pulling eels out of silt", "a nun who owes a river god". Then ask what else does that job:

1. **In the physical world:** who or what does this job, and where?
2. **In nature:** an animal, plant or process that does it.
3. **A tool or machine** that does something like it.
4. **A trade or role:** who did this job before (a clerk, a ferryman, a sexton)?
5. **The dramatic version:** the extreme, high-stakes form of the job.
6. **The quiet version:** the unnoticed, background form of it.

For in-world names, also ask: **who touches this thing every day, and what do they call it?** (the maker, the user,
the victim, the tax collector).

Each answer opens a territory. Write 6–10 territories, each with 8–15 concrete nouns from it: objects, actions, places,
people, sounds, jargon.

**Strike the spent territories:**

- the ones both default tiers came from (`SKILL.md` → Purge the defaults);
- the thing's own category words (for a file app: file, folder, sort, tidy, organize; for a sword: blade, edge, steel);
- the one every product of this kind uses (navigation for guides, light for clarity, forges for builders, cleaning
  for organizers, shadow and blood for dark fantasy).

Keep the 2–3 richest of what's left, and try crossing two of them: the most distinct names often join two
territories that don't usually meet.

**Bring in words from outside.** Words you recall come out the same every time; words you read don't. When web tools
are available, fetch one term list for each kept territory (a trade's glossary, a field guide, a dialect or
regional word list, a period source) and take candidates from what's on the page, including its less-known entries.
Fetch before you have names: a page opened to back up a name you already had is a clash check, not material. In a
project, its own docs and data play this part. Without web tools, say the names come from memory.

**Use the brief's own details too.** The user's examples, their audience and their quirks ("pdfs from my bank",
"a bit messy") are specific to this request, so territories that grow from them are ones no other run shares.

## 2. Generate 30–50 candidates

Generate at least 30 candidates for a single name, or 6–10 per entry when naming several things. Keep imperfect ones,
because they show where the good ones are. Fewer than 30 for a single name means you haven't left the obvious
territories yet.

Methods (spread them; no more than half from one):

- **A real word** from a territory, used as it is: a noun, a trade term, a dialect word.
- **A compound** where both halves carry meaning.
- **A modified word:** shortened or blended, with its root still visible.
- **A borrowed word that does work:** a foreign, old or specialist word whose meaning maps to the job.
- **Sound first:** syllables that feel right, then check what they mean, anchored on a root people can see.
- **In a world, also:** an owner's or maker's name, what the locals call it, an eroded compound, an epithet, a word
  coined from the culture's palette, an outsider's label (`worlds.md` → Methods).

## 3. Kill pass

**Hard kills.** One is enough:

- it's in either default tier (`SKILL.md` → Purge the defaults), or built on the same main word;
- it's on the avoid list or has one of its shapes (`overused.md`), unless the word comes from the project's material;
- it copies or nearly copies a known name: a product in the same space, a famous fiction name, a name from the
  researched source, another name in this project;
- **the default test:** it's the most apt real word from the most obvious territory, the name any assistant given
  the same brief would likely offer, plainly or when trying to be clever. Treat every name that came easily and felt
  right at once as a default. A name survives this test when it needed a step the brief doesn't hand you: a crossed
  territory, a trade term, a fact from the project, a borrowed word with a reason.

**Red flags.** Two "yes" answers kill the candidate:

- Would someone hear it and say "oh, like…" and name other things?
- Is there no story you could tell in 15 seconds about why it's called that?
- Would people need it spelled out after hearing it once?
- Does it work only written, or only spoken?
- Is it a cool-sounding word with no link to the thing?
- Would it fit a different product, or a different game of the same genre, just as well (the swap test)?
- Remove stylization (capitals, odd spelling, apostrophes): does it become generic?
- Is its main virtue that it's free (domain, handle, unused in the lore)?
- Does any common meaning of the word work against the thing (a "Drift" that's meant to be precise)?
- Would the reaction to its story be "so what?" or "I don't get it"?

**Compound test:** cover each half in turn. If either half could be swapped for a synonym and the name stays just as
good, the compound has no specificity: kill it.

## 4. Check clashes (public names)

Before scoring, search the 8 or so strongest survivors when web tools are available: "<name> <category>", "<name>
app", "<name> game", and the store or registry the name ships to (Steam, app stores, npm, GitHub, Roblox). A direct
competitor or a known product in the same space kills the name; a use in a nearby space is noted as a risk. A common
dictionary word will have its exact domain taken: say so rather than searching it.

In-world names skip the web check unless the user names a style to match. They still get the famous-name and
project-name checks from step 3.

## 5. Score the survivors

Rate each 1–5 and weight it:

| Criterion | Weight | What a 5 looks like |
|---|---|---|
| Image | ×3 | plants a concrete picture you could draw |
| Not a default | ×3 | a model given the same brief would be unlikely to offer it |
| Story | ×2 | a one-breath reason that gets "that's clever", not "so what?" |
| Distinct | ×2 | nothing else in its space or genre sounds like it |
| Say and spell | ×2 | heard once, written correctly, remembered tomorrow |
| Fit | ×2 | public: suits the audience and tone; in-world: sounds like its culture and the existing names |
| Sound | ×1 | its sounds match the thing's character (section 6) |
| Length | ×1 | fits where it appears: a tray tooltip, a hotbar, a store thumbnail, a map label |
| Lasting | ×1 | won't date (no "AI", no current slang) |

The maximum is 85. Show only names scoring 60 or more. Between close scores, prefer the stronger image, then the
cleaner say-and-spell, then the better story.

**Sentence test** for the finalists: say each in the sentences it will live in. Public: "have you tried X?", "X moved
it to Finance", "X is down". In-world: an NPC line ("take the X to the ferryman"), a tooltip, a map label, a kill
feed. Drop any that feel awkward aloud.

## 6. Sound

Sounds carry character, at least for English-speaking audiences. Check the effect holds in the audience's language.

- **Hard stops** (k, t, p, b, d, g): solid, decisive, strong. Hard endings feel final.
- **Hissing and flowing** (s, f, v, z, sh): fast, smooth, sharp.
- **Humming** (m, n): warm, soft, ongoing.
- **l** is light and clear; **r** is rough and energetic; **gr-, dr-, br-** are heavy.
- **Front vowels** (ee, i, e) feel small, quick and precise; **back vowels** (oo, o, aw) feel big, heavy and slow.
- **Stress on the first syllable** feels decisive; one syllable hits hardest.
- **Clusters** carry meaning: gl- light and shine, cr- breaking, gr- grip and grit, sl- slipping, sn- quick and
  sharp, str- tension, fl- movement.

Match the thing (heavy and slow for a maul, quick and light for a reminder app), but a strong image beats a perfect
sound.

## 7. Cultural and foreign sources

- **The reference must map to the job,** in one sentence. "It was powerful" is an adjective, not a mapping.
- **The name works without knowing the reference;** the story is a bonus.
- **Skip the first pick** in any domain (the headline gods, scientists and heroes). Take the second or third thing
  you'd think of, or go to a domain few names come from: trades, maritime terms, architecture, music, geology, local
  folklore.
- **A foreign word must do work:** its meaning maps to the thing. A word picked because the language sounds exotic is
  decoration. Check what it means (and in neighbouring languages), how the audience will say it, and its plain-ASCII
  spelling.

## 8. Loop back instead of lowering the bar

- **Everything dies in the kill pass:** the territories are spent. Go back to step 1 and map new ones.
- **Fewer survive than you need to show:** generate more in the territories that produced survivors, or open new
  ones. Show the full count (5–10 by default); never show fewer because the clash search killed some.
- **Nothing scores 60:** the territories are weak. Go back to step 1.
- **The user rejects every name:** revisit the brief: the tone, the audience or what the thing is.

## What the shown set looks like

The top scorers, spread across at least two territories and two methods, with no more than one name built on any
single word. Each one carries its one-line story, which is the reason it survived.
