"""Self-test for check.py: a project built from this skill's templates passes, and each check fails on its plant.

Run `python scripts/selftest.py` from anywhere. It needs git. Prints each failure, then one summary line.
"""

# ── Imports ──────────────────────────────────
import hashlib
import importlib.util
import re
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

# ── Constants ────────────────────────────────
sys.dont_write_bytecode = True  # leaves no __pycache__ in the skill folder
SKILL = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^(`{3,})[^\n]*\n(.*?)^\1[ \t]*$", re.S | re.M)

# ── Private helpers ──────────────────────────
def _load_check():
    spec = importlib.util.spec_from_file_location("check", SKILL / "scripts" / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _block(ref, heading):
    """The first fenced block after a heading in one of this skill's references."""
    text = (SKILL / "references" / ref).read_text(encoding="utf-8")
    return FENCE.search(text, text.index("\n" + heading + "\n")).group(2)


def _write(root, path, text, crlf=False):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8").replace(b"\r\n", b"\n")
    target.write_bytes(data.replace(b"\n", b"\r\n") if crlf else data)


def _git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def _scaffold(root, use_git=True):
    """A project as M0 leaves it, from the templates in references/."""
    if use_git:
        _git(root, "init", "-q")
    _write(root, ".gitignore", _block("layout.md", "## .gitignore"))
    _write(root, "AGENTS.md", _block("layout.md", "## AGENTS.md"))
    _write(root, ".agents/rules/boundaries.md", _block("boundaries.md", "## Rule text"))
    _write(root, ".agents/rules/research.md", _block("records.md", "## The project's research rule"))
    _write(root, ".agents/rules/methods.md", _block("methods.md", "## The project's methods rule"))
    _write(root, ".agents/rules/code-organization.md", _block("code-organization.md", "## The project's rule"))
    for doc in ("docs/README.md", "docs/adr/README.md", "docs/adr/0001-scope-and-layout.md",
                "docs/journal/2026-01-01-scaffold.md", "docs/findings/.gitkeep"):
        _write(root, doc, "# Doc\n")
    _write(root, "setup.bat", _block("layout.md", "## Setup: the same project on any machine"), crlf=True)
    _write(root, "check.bat", _block("checks.md", "## Setting it up (M0)"), crlf=True)
    (root / "tools" / "scripts").mkdir(parents=True)
    shutil.copy(SKILL / "scripts" / "check.py", root / "tools" / "scripts" / "check.py")
    _write(root, "_sdk/target/1.0/Game.exe", "not ours")
    _write(root, "docs/sources.md", _block("records.md", "## Sources")
           .replace("_sdk/target/<version>/<main executable>", "_sdk/target/1.0/Game.exe")
           .replace("<sha256>", hashlib.sha256(b"not ours").hexdigest()))


def _set(check, **config):
    return lambda root: [setattr(check, key, value) for key, value in config.items()]


def _second_target(root, digest):
    _write(root, "_sdk/target/1.0/data.bin", "data")
    with (root / "docs/sources.md").open("a", encoding="utf-8") as sources:
        sources.write(f"\n| `_sdk/target/1.0/data.bin` | {digest} |\n")


def _cases(check):
    """(name, the check that must fail or None for none, plant) for every case."""
    py = '"""A module."""\n'
    return [
        ("clean scaffold", None, lambda root: None),
        ("size", "size", lambda root: _write(root, "tools/big/big.py", py + "x = 1\n" * 1300)),
        ("allowlisted size", None, lambda root: (
            _write(root, "tools/big/big.py", py + "# \u2500\u2500 Constants \u2500\u2500\u2500\n" + "x = 1\n" * 1300
                   + "# \u2500\u2500 Public API \u2500\u2500\u2500\nx = 2\n"),
            _set(check, ALLOWLIST={"size:tools/big/big.py": "1302 lines, split in M5"})(root))),
        ("stale allowlist", "allowlist", _set(check, ALLOWLIST={"size:tools/gone.py": "split in M4"})),
        ("no dividers", "layout", lambda root: _write(root, "tools/flat/flat.py", py + "x = 1\n" * 50)),
        ("no header", "layout", lambda root: _write(root, "tools/bare/bare.py", "x = 1\n")),
        ("dividers out of order", "layout", lambda root: _write(
            root, "tools/order/order.py", py + "# \u2500\u2500 Public API \u2500\u2500\n" + "x = 1\n" * 25
            + "# \u2500\u2500 Imports \u2500\u2500\n" + "import os\n" * 25)),
        ("boundary", "boundaries", lambda root: (
            _write(root, "tools/net/net.py", py + "import world\n"),
            _set(check, BOUNDARIES=(("tools/net/**", r"^import world", "net/ never uses world/."),))(root))),
        ("missing path", "agent-text", lambda root: _write(
            root, ".agents/rules/extra.md", "---\npaths:\n  - \"tools/**\"\n---\n\nSee `docs/missing.md`.\n")),
        ("dead glob", "agent-text", lambda root: _write(
            root, ".agents/rules/extra.md", "---\npaths:\n  - \"game/server-emu/**\"\n---\n\n# Extra\n")),
        ("over budget", "budget", _set(check, ALWAYS_LOADED_BUDGET=10)),
        ("tracked target", "outside-git", lambda root: _git(root, "add", "-f", "_sdk/target/1.0/Game.exe")),
        ("repo without setup line", "outside-git", lambda root: _write(root, "_external/someone/server/README", "x")),
        ("LF launcher", "launchers", lambda root: _write(root, "run_x.bat", "@echo off\nrem Runs x.\n")),
        ("launcher without row", "launchers", lambda root: _write(root, "run_x.bat", "@echo off\r\n", crlf=True)),
        ("machine path", "machine-paths", lambda root: _write(root, "tools/p/p.py", py + 'ROOT = "D:/Games/x"\n')),
        ("home path", "machine-paths", lambda root: _write(root, "tools/p/p.py", py + 'ROOT = "/home/someone/x"\n')),
        ("strings that look like paths", None, lambda root: _write(
            root, "tools/fmt/fmt.py", py + 'print("%s:\\n" % x)\nA = "a:\\n"\nURL = "https://example.com/home/page"\n')),
        ("comment headers", None, lambda root: (
            _write(root, "tools/hash/hash.py", "#!/usr/bin/env python3\n# Hashes the target.\nx = 1\n"),
            _write(root, "tools/dump/dump.c", "/* Dumps the save. */\n#include <stdio.h>\n"),
            _write(root, "tools/ps/sync.ps1", "<# Syncs the patched files. #>\n$x = 1\n"))),
        ("include as header", "layout", lambda root: _write(root, "tools/dump/dump.c", "#include <stdio.h>\n")),
        ("attribute as header", "layout", lambda root: _write(root, "tools/r/r.rs", "#[derive(Debug)]\nstruct R;\n")),
        ("data module is code", None, lambda root: _write(
            root, "game/server-emu/src/data/mod.rs", "//! Loads the item tables.\npub mod items;\n")),
        ("data module without dividers", "layout", lambda root: _write(
            root, "game/server-emu/src/data/mod.rs", "//! Loads the item tables.\n" + "pub mod items;\n" * 50)),
        ("unsafe source row", "target", lambda root: _write(root, "docs/sources.md",
            "| `_sdk/target/1.0/../Game.exe` | `" + "0" * 64 + "` |\n")),
        ("second valid target", None, lambda root: _second_target(root, hashlib.sha256(b"data").hexdigest().upper())),
        ("truncated second hash", "target", lambda root: _second_target(root, "0" * 63)),
        ("missing opening pipe", "target", lambda root: _write(root, "docs/sources.md",
            "| `_sdk/target/1.0/Game.exe` | " + hashlib.sha256(b"not ours").hexdigest()
            + " |\n`_sdk/target/1.0/data.bin` | " + "0" * 64 + " |\n")),
        ("malformed table path", "target", lambda root: _write(root, "docs/sources.md",
            "| File | SHA-256 |\n|---|---|\n| `_sdk/target/1.0/Game.exe` | " + hashlib.sha256(b"not ours").hexdigest()
            + " |\n| `_sdk/targte/1.0/data.bin` | " + "0" * 64 + " |\n")),
        ("changed source with old cache present", "target", lambda root: (
            _write(root, "_sdk/.target-hashes.json", "{}"), _write(root, "_sdk/target/1.0/Game.exe", "changed!"))),
        ("changed target", "target", lambda root: _write(root, "_sdk/target/1.0/Game.exe", "patched")),
        ("target without hashes", "target", lambda root: _write(root, "_sdk/target/2.0/Game.exe", "newer")),
        ("target not copied", "warn:target", lambda root: (root / "_sdk" / "target" / "1.0").rename(root / "_sdk" / "held")),
        *[(f"decompiler name {name}", "decompiled", lambda root, name=name: _write(
            root, "game/server-emu/src/login.rs", f"//! Login.\nlet x = {name};\n"))
          for name in ("FUN_00401000", "sub_401000", "param_1", "local_1c", "undefined4")],
        ("names that only look decompiled", None, lambda root: (
            _write(root, "app/totals.ts", "// Totals.\nlet local_face = undefined;\nconst sub_total = 2;\n"),
            _write(root, "tools/ghidra/names.py", py + 'NAMES = {"FUN_00401000": "login"}\n'))),
        ("data without source", "data-sources", lambda root: _write(root, "tools/conv/data/items.json", "[]\n")),
        ("app part data without source", "data-sources", lambda root: _write(
            root, "app/server-emu/data/items.json", "[]\n")),
        ("capture with its source", None, lambda root: _write(
            root, "game/server-emu/tests/captures/login.hex", "# source: https://example.com/log (2026-03-14)\n0f 03\n")),
        ("capture without source", "data-sources", lambda root: _write(
            root, "game/server-emu/tests/captures/login.hex", "0f 03\n")),
        ("binary capture", "data-sources", lambda root: _write(
            root, "game/server-emu/tests/captures/login.bin", "source \0\x0f")),
    ]

# ── Entry point ──────────────────────────────
def main():
    check = _load_check()
    defaults = {key: getattr(check, key) for key in ("ALLOWLIST", "BOUNDARIES", "ALWAYS_LOADED_BUDGET", "REQUIRE_GIT")}
    problems, cases = [], _cases(check)
    for name, expected, plant in cases:
        for key, value in defaults.items():
            setattr(check, key, value)
        root = Path(tempfile.mkdtemp(prefix="check-fixture-"))
        _scaffold(root)
        plant(root)
        fails, warns = check.run(root)
        failed, warned = ({line.split(":")[0] for line in lines} for lines in (fails, warns))
        if expected is None and (fails or warns):
            problems.append(f"{name}: expected a pass, got " + " | ".join(fails + warns))
        elif expected and expected.startswith("warn:"):
            if fails or expected[5:] not in warned:
                problems.append(f"{name}: expected only a '{expected[5:]}' warning, got "
                                + (" | ".join(fails + warns) or "a pass"))
        elif expected and expected not in failed:
            problems.append(f"{name}: expected '{expected}' to fail, got " + (" | ".join(fails) or "a pass"))
    root = Path(tempfile.mkdtemp(prefix="non-git-fixture-"))
    _scaffold(root, use_git=False)
    with patch.object(check, "REQUIRE_GIT", False):
        fails, warns = check.run(root)
    if fails or not any("Git tracking check skipped" in line for line in warns):
        problems.append(f"non-Git project: expected a skip warning, got {fails} {warns}")
    extra = 1
    root = Path(tempfile.mkdtemp(prefix="inventory-fixture-"))
    _scaffold(root)
    original_run = subprocess.run
    for flag in ("--cached", "--"):
        def fail_inventory(cmd, **kwargs):
            if cmd[1] == "ls-files" and flag in cmd:
                return subprocess.CompletedProcess(cmd, 1, stdout="")
            return original_run(cmd, **kwargs)

        with patch.object(subprocess, "run", fail_inventory):
            fails, _ = check.run(root)
        if not any("git ls-files failed" in line for line in fails):
            problems.append(f"Git inventory {flag}: expected a failure, got {fails}")
        extra += 1
    _second_target(root, "0" * 63)
    fails, _ = check.run(root, require_target=True)
    if not any("docs/sources.md:" in line and "data.bin" in line for line in fails):
        problems.append(f"required target: expected the bad row and file, got {fails}")
    extra += 1
    if os.name == "nt":
        root = Path(tempfile.mkdtemp(prefix="setup-fixture-"))
        _scaffold(root)
        setup = _block("layout.md", "## Setup: the same project on any machine")
        setup = setup.replace("<version>", "1.0").replace("<main file>", "Game.exe")
        _write(root, "setup.bat", setup, crlf=True)
        for label, good in (("clean", True), ("repeat", True), ("mismatch", False), ("missing", False)):
            if label == "mismatch":
                _write(root, "_sdk/target/1.0/Game.exe", "modified")
            if label == "missing":
                (root / "_sdk/target/1.0").rename(root / "_sdk/held")
            result = subprocess.run(["cmd", "/d", "/c", r".\setup.bat"], cwd=root, stdin=subprocess.DEVNULL,
                                    capture_output=True, timeout=30)
            if (result.returncode == 0) != good:
                problems.append(f"FAIL setup {label}: {result.stdout!r} {result.stderr!r}")
            extra += 1
    for line in problems:
        print("FAIL", line)
    print(f"selftest: {len(cases) + extra} cases, {len(problems)} failed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
