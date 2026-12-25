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

| &numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;Skill&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp; | What it does | Last updated |
|---|---|---|
| [`architect`](skills/architect/SKILL.md) | Plans software architecture, feature boundaries and migrations. Identifies the fastest checks that protect existing behavior. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/architect"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Farchitect&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="architect commit history" height="32"></a> |
| [`find-bottlenecks`](skills/find-bottlenecks/SKILL.md) | Measures how long users wait, including retries. Ranks fixes by time saved across runs, accounting for parallel work. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/find-bottlenecks"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Ffind-bottlenecks&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="find-bottlenecks commit history" height="32"></a> |
| [`reverse-engineer`](skills/reverse-engineer/SKILL.md) | Explains software behavior and file formats, plans focused repairs and checks inputs for compatibility projects. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/reverse-engineer"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Freverse-engineer&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="reverse-engineer commit history" height="32"></a> |

### Code review and testing

| &numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;Skill&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp; | What it does | Last updated |
|---|---|---|
| [`project-audit`](skills/project-audit/SKILL.md) | Investigates hidden behavior, blocked features, regressions and unreliable research. Presents evidence before repairs. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/project-audit"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fproject-audit&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="project-audit commit history" height="32"></a> |
| [`slop-audit`](skills/slop-audit/SKILL.md) | Finds unnecessary complexity, duplicated code and tests that miss regressions, fail intermittently or slow down CI. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/slop-audit"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fslop-audit&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="slop-audit commit history" height="32"></a> |

### Agent instructions and skills

| &numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;Skill&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp; | What it does | Last updated |
|---|---|---|
| [`context-audit`](skills/context-audit/SKILL.md) | Reviews one instruction or audits project guidance for conflicts, broken links and duplication. Can compare alternatives in isolated trials. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/context-audit"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fcontext-audit&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="context-audit commit history" height="32"></a> |
| [`improve-skill`](skills/improve-skill/SKILL.md) | Researches a skill, presents findings and waits for approval. Then it applies agreed changes and tests the same cases with no skill, the original and the revision. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/improve-skill"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fimprove-skill&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="improve-skill commit history" height="32"></a> |

### Art and creative design

| &numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;Skill&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp;&numsp; | What it does | Last updated |
|---|---|---|
| [`learn-art-style`](skills/learn-art-style/SKILL.md) | Learns reusable visual rules and checks from websites, GUIs, artwork, 3D models, shaders, animation and other references. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/learn-art-style"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Flearn-art-style&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="learn-art-style commit history" height="32"></a> |
| [`polish-ui`](skills/polish-ui/SKILL.md) | Reviews or improves an existing screen that looks generic or cluttered. Checks the result against the original layout, branding, data and interactions. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/polish-ui"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fpolish-ui&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="polish-ui commit history" height="32"></a> |
| [`asset-pipeline`](skills/asset-pipeline/SKILL.md) | Chooses tools or reuses a proven workflow. Runs previews and batches in the quantities you agree on. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/asset-pipeline"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fasset-pipeline&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="asset-pipeline commit history" height="32"></a> |
| [`name-things`](skills/name-things/SKILL.md) | Suggests names, compares finalists and matches an existing style. Applies approved display changes while preserving IDs and flags replacements that drop required placeholders. | <a href="https://github.com/nyaridev/agent-kit/commits/main/skills/name-things"><img src="https://img.shields.io/github/last-commit/nyaridev/agent-kit?path=skills%2Fname-things&amp;label=&amp;color=555555&amp;style=flat-square&amp;display_timestamp=committer" alt="name-things commit history" height="32"></a> |

## Install

Install a skill in `~/.agents/skills/` or `.agents/skills/`. Check existing files first. Register its path
with your runtime or list it under `AGENTS.md`. Review local customizations before upgrading.

If you installed `naming`, rename its folder to `name-things`, update `SKILL.md` from this kit
and change any registered paths or shortcuts to use `name-things`.

A skill's `evals/` folder holds its test cases and isn't needed to use it.

Install `learn-art-style` alongside `asset-pipeline` to let a dedicated worker study references during production.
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
/learn-art-style learn the layout and typography of this website from its desktop and mobile views
/learn-art-style use these inventory screens to explain how a new crafting menu should look
/learn-art-style compare these shader captures and explain how to match the rim light as the camera moves
/polish-ui why does this landing page look AI-generated? Review the screenshot only.
/polish-ui make failed builds easier to spot on mobile while keeping our branding and filters
/context-audit does the release rule in AGENTS.md still point to the right check?
/context-audit our AGENTS.md and project rules have grown, which parts do agents actually need?
/find-bottlenecks how long do builds and tests take, and where could we save the most time each day?
/find-bottlenecks why does opening a large project freeze the app?
/improve-skill review architect for conflicting instructions and unnecessary steps. Propose changes only.
/improve-skill update asset-pipeline after checking current tool support. Compare the old and new workflows.
/project-audit check only whether the nightly archive honors the retention setting. Findings only.
/project-audit audit the whole study, check whether the rules block permitted work and verify the reported results
/slop-audit review this diff for unnecessary wrappers and tests that would pass even if the feature broke
/slop-audit this test missed a bug at 11 seats. Is the assertion weak or are we missing a case?
/slop-audit which tests slow down CI, and which ones caught real regressions?
/reverse-engineer why does our parser skip empty records in version 3?
/reverse-engineer an old MMO I have installed, to run it on a local server
/name-things weapon ideas for my game, from the lore in docs/
/name-things zone names in the style of Guild Wars 2
/name-things pick between “Review” and “Publish” for a button that opens a preview
```

`architect` leaves `AGENTS.md` alone by default. When a project needs guidance, keep one short
file with the constraints future contributors could miss. Add skills under `.agents/skills/`
for recurring work that needs local knowledge.

## License

MIT. See [LICENSE](LICENSE).
