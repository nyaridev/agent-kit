---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Review this diff for needless layers. The package manifest adds a command that loads
"maps.cli:main". No code imports main. It forwards to run() with the current argument list.
The public map_reader.open_v1 delegates to read_legacy. Our manual links to open_v1 and promises
old files will open through the next two releases. A private helper added in the same diff reads:

    def _via_helper(x):
        return _via_other(x)
    def _via_other(x):
        return normalize(x)

Only one local caller uses _via_helper. Neither helper is registered or exported and the module
has no dynamic lookup. What could be simplified? Review only.
