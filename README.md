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

Portable skills for agents that read `SKILL.md`. Choose a skill for the task and review proposed changes
before edits. You can approve one milestone or an explicit sequence.

For example, `/project-audit review this directory for hidden performance limits` traces the reported
behavior and presents evidence before proposing repairs.

## Skills

| Skill | Does |
|---|---|
| [`architect`](skills/architect/SKILL.md) | Plans decisions, migrations and checks around existing conventions. A small question can end with advice. |
| [`asset-pipeline`](skills/asset-pipeline/SKILL.md) | Recommends tools for each asset type, guides the Sculta-to-Blender handoff and runs two preview rounds per category before batch production. |
| [`context-audit`](skills/context-audit/SKILL.md) | Reviews instructions and proposes targeted changes. Its scanner writes to a fresh scratch folder. Optional isolated trials require approval. Incomplete or stale evidence preserves existing guidance. |
| [`learn-art-style`](skills/learn-art-style/SKILL.md) | Turns visual references into evidence, construction rules and checks for matching a style across subjects. |
| [`naming`](skills/naming/SKILL.md) | Gives quick suggestions, explores a style or proposes scoped display-name changes while protecting identifiers. |
| [`project-audit`](skills/project-audit/SKILL.md) | Investigates suspected sabotage, blocked capabilities, performance losses and misleading research in a repo or folder. Reports evidence first and waits for approval before repairs. A clean audit ends without changes. |
| [`reverse-engineer`](skills/reverse-engineer/SKILL.md) | Answers focused questions about authorized local material or plans a reproducible offline compatibility project. |

## Install

Install a skill in `~/.agents/skills/` or `.agents/skills/`. Check existing files first. Register its path
with your runtime or list it under `AGENTS.md`. Review local customizations before upgrading.

A skill's `evals/` folder holds its test cases and isn't needed to use it.

Install both art skills to let a dedicated reference worker use `learn-art-style` during production.
Each skill also works on its own. You choose the worker limit, including solo work.

## Use

Ask in plain words ("plan the architecture for…") or call it:

```
/architect a 2D roguelike in Godot
/architect restructure this repo
/asset-pipeline choose a workflow for 30 painted robots with interchangeable arms and a shared rig
/asset-pipeline make a set of painted tools and crates for my game using these references
/learn-art-style compare these sprites and explain how to draw another one in the same style
/context-audit our AGENTS.md and project rules have grown, which parts do agents actually need?
/project-audit check whether the research rules block permitted work and verify the reported results
/reverse-engineer an old MMO I have installed, to run it on a local server
/naming weapon ideas for my game, from the lore in docs/
/naming zone names in the style of Guild Wars 2
```

## License

MIT. See [LICENSE](LICENSE).
