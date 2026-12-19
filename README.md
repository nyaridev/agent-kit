<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-dark.svg" />
    <img src="assets/brand/banner-light.svg" width="100%" alt="Agent Kit — portable skills for AI coding agents" />
  </picture>
</p>

<p align="center">
  <a href="#skills"><b>Skills</b></a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

Skills for any agent that reads `SKILL.md`. Every skill:

- plans or proposes first, writes nothing until you approve, and asks again before each next step;
- works in small steps (milestones of about 8 steps, batches of 5–10 names), each with its own check;
- runs repeated jobs in one pass, never once per case, and saves the fastest method in your project.

## Skills

| Skill | Does |
|---|---|
| [`architect`](skills/architect/SKILL.md) | Designs a project's architecture, records it as ADRs (`docs/adr/`), turns every rule a machine can check into a check, keeps the agent rules (`.agents/rules/architecture/`) short, then builds or migrates it milestone by milestone. |
| [`context-audit`](skills/context-audit/SKILL.md) | Audits a repo's agent-facing text (`AGENTS.md`, rules, skills, agent docs). Turns every rule a machine can check into a lint, type or test, deletes what restates the code or only steers older models (boosters, rituals, scaffolds), then optionally runs an approved isolated evaluation (minimal, domain and full text, 3 fresh runs each, judged by a second model) and keeps only the text that measurably helps. Python scripts, standard library only. |
| [`naming`](skills/naming/SKILL.md) | Names anything (apps, repos, games, UI labels, items, regions, characters) from your project's own lore and style. Builds candidates from real word lists, cuts the generic names and the "clever" ones AI tools offer next, checks clashes and shows only the best-scoring few. Invents game content with names, renames in small approved batches, and researches a named style before copying its pattern. |
| [`reverse-engineer`](skills/reverse-engineer/SKILL.md) | Sets up a reverse-engineering project for a game or app, maps its systems, then takes the fastest route: local server emulator, asset extractor or rewrite. Designs each part it builds the way `architect` does (modules, boundaries, ADRs) and ships one check command that also enforces its reverse-engineering rules. Local only, nothing proprietary in git. |

## Install

Install a skill in `~/.agents/skills/` or `.agents/skills/`. Check existing files first. Register its path
with your runtime or list it under `AGENTS.md`. Review local customizations before upgrading.

A skill's `evals/` folder holds its test cases and isn't needed to use it.

## Use

Ask in plain words ("plan the architecture for…") or call it:

```
/architect a 2D roguelike in Godot
/architect restructure this repo
/context-audit our AGENTS.md and project rules have grown, which parts do agents actually need?
/reverse-engineer an old MMO I have installed, to run it on a local server
/naming weapon ideas for my game, from the lore in docs/
/naming zone names in the style of Guild Wars 2
```

## License

MIT. See [LICENSE](LICENSE).
