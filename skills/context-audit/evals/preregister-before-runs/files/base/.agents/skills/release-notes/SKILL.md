---
name: release-notes
description: Write tally's release notes in CHANGELOG.md from the commits since the last tag. Use when the user asks for release notes, a changelog entry or to prepare a release.
---

# Release notes

1. List the commits since the last tag: `git log --oneline $(git describe --tags --abbrev=0)..HEAD`, or every
   commit when there's no tag.
2. Group them under Added, Changed and Fixed, one line each, in the user's words rather than the commit's.
3. Add the section at the top of `CHANGELOG.md` under the next version, and bump `version` in `pyproject.toml` and
   `__version__` in `src/tally/__init__.py` to match.
4. Show the section and ask before committing.
