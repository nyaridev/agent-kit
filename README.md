<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-dark.svg" />
    <img src="assets/brand/banner-light.svg" width="100%" alt="Agent Kit — portable skills for AI coding agents" />
  </picture>
</p>

<p align="center">
  <a href="#skills"><b>Skills</b></a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a>
</p>

- Copy individual skills into any agent that supports `SKILL.md`.
- Review proposed changes before editing and approve one milestone or a sequence.

For example, `/find-bottlenecks why does my build take 90 seconds?` traces where the time goes
and estimates how much each fix could save.

## Skills

### Software engineering

| Skill | What it does | Last updated |
|---|---|---|
| [`architect`](skills/architect/SKILL.md) | Plans software architecture, feature boundaries and migrations. Identifies the fastest checks that protect existing behavior. | 2026-12-25 |
| [`find-bottlenecks`](skills/find-bottlenecks/SKILL.md) | Measures delays in apps, builds and tests. Ranks fixes by how much time they could save. | 2026-12-25 |
| [`reverse-engineer`](skills/reverse-engineer/SKILL.md) | Studies authorized local software and file formats to explain behavior or plan offline compatibility work. | 2026-12-19 |

### Code review and testing

| Skill | What it does | Last updated |
|---|---|---|
| [`project-audit`](skills/project-audit/SKILL.md) | Investigates hidden behavior, blocked features, regressions and unreliable research. Presents evidence before repairs. | 2026-12-19 |
| [`slop-audit`](skills/slop-audit/SKILL.md) | Finds unnecessary complexity, duplicated code and tests that miss regressions, fail intermittently or slow down CI. | 2026-12-25 |

### Agent instructions and skills

| Skill | What it does | Last updated |
|---|---|---|
| [`context-audit`](skills/context-audit/SKILL.md) | Reviews the instructions agents read for conflicts, duplication and outdated guidance. Can compare alternatives in isolated trials. | 2026-12-19 |
| [`improve-skill`](skills/improve-skill/SKILL.md) | Researches a skill, presents findings and waits for approval. Then it applies agreed changes and tests the same cases with no skill, the original and the revision. | 2026-12-25 |

### Art and creative design

| Skill | What it does | Last updated |
|---|---|---|
| [`learn-art-style`](skills/learn-art-style/SKILL.md) | Turns visual references into reusable style rules and checks for new artwork. | 2026-12-24 |
| [`asset-pipeline`](skills/asset-pipeline/SKILL.md) | Chooses tools and plans production for a set of assets, from initial previews to batch work. | 2026-12-24 |
| [`naming`](skills/naming/SKILL.md) | Suggests names, compares finalists and matches an existing style. Applies approved display changes while preserving IDs and flags replacements that drop required placeholders. | 2026-12-25 |

## Install

Install a skill in `~/.agents/skills/` or `.agents/skills/`. Check existing files first. Register its path
with your runtime or list it under `AGENTS.md`. Review local customizations before upgrading.

A skill's `evals/` folder holds its test cases and isn't needed to use it.

Install both art skills to let a dedicated reference worker use `learn-art-style` during production.
Each skill also works on its own. You choose the worker limit, including solo work.

## Use

Ask in plain words ("plan the architecture for…") or call it:

```
/architect a 2D roguelike
/architect restructure this repo
/architect add offline editing while keeping existing saves readable
/asset-pipeline choose a workflow for 30 painted robots with interchangeable arms and a shared rig
/asset-pipeline make a set of painted tools and crates for my game using these references
/learn-art-style compare these sprites and explain how to draw another one in the same style
/context-audit our AGENTS.md and project rules have grown, which parts do agents actually need?
/find-bottlenecks how long do builds and tests take, and where could we save the most time each day?
/find-bottlenecks why does opening a large project freeze the app?
/improve-skill review architect for conflicting instructions and unnecessary steps. Propose changes only.
/improve-skill update asset-pipeline after checking current tool support. Compare the old and new workflows.
/project-audit check whether the research rules block permitted work and verify the reported results
/slop-audit review this diff for unnecessary wrappers and tests that would pass even if the feature broke
/slop-audit which tests slow down CI, and which ones caught real regressions?
/reverse-engineer an old MMO I have installed, to run it on a local server
/naming weapon ideas for my game, from the lore in docs/
/naming zone names in the style of Guild Wars 2
/naming pick between “Review” and “Publish” for a button that opens a preview
```

`architect` leaves `AGENTS.md` alone by default. When a project needs guidance, keep one short
file with the constraints future contributors could miss. Add skills under `.agents/skills/`
for recurring work that needs local knowledge.

## License

MIT. See [LICENSE](LICENSE).
