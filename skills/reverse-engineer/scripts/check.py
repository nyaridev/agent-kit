"""Project checks: every check in one run, each failure with its fix, then one summary line.

Copied from the reverse-engineer skill in M0; this copy belongs to the project. Set the config below, and add a check
here when the same mistake comes up twice. Run it with check.bat, or `python tools/scripts/check.py [project root]`.
"""

# ── Imports ──────────────────────────────────
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

# ── Config ───────────────────────────────────
CODE_DIRS = ("tools", "game", "app")  # top-level folders that hold our code
CLEAN_DIRS = ("game", "app")  # our reimplementation: written from the findings, never pasted from a decompiler
SOURCES = "docs/sources.md"  # its target table rows: | `_sdk/target/<version>/<file>` | `<sha256>` |
CAPTURES = ("game/*/tests/captures/**", "app/tests/captures/**", "app/*/tests/captures/**")  # packets from published logs, as hex text
DATA_DIRS = ("game/*/data/**", "app/data/**", "app/*/data/**", "tools/*/data/**", *CAPTURES)  # our data files: not code, and each names its source
CODE_EXTS = {".py", ".rs", ".cs", ".lua", ".luau", ".gd", ".js", ".ts", ".go", ".c", ".cc", ".cpp", ".h", ".hpp",
             ".java", ".kt", ".ps1", ".sh"}
LAUNCHER_EXTS = {".bat", ".cmd", ".sh"}  # launchers sit in the project root
SIZE_WARN, SIZE_LIMIT = 1000, 1200
SIZE_EXEMPT = ()  # globs of generated code
LAYOUT_MIN_LINES = 40  # shorter files may skip the section dividers
DIVIDER = re.compile(r"^\s*(?:#|//|--)\s*──\s*(?P<name>[^─]+?)\s*─+\s*$")
SECTION_ORDER = (  # divider names in their order; names not listed may go anywhere
    ("imports", "dependencies", "uses"),
    ("constants", "config"),
    ("types",),
    ("state",),
    ("private helpers", "helpers"),
    ("public api",),
    ("setup", "exports", "entry point", "main", "tests"),
)
BOUNDARIES = ()  # (files glob, forbidden regex, fix): one per dependency a part's design forbids
ALWAYS_LOADED_BUDGET = 120  # non-blank lines in AGENTS.md and the rules without paths:
PATH_RULE_BUDGET = 60  # non-blank lines in each rule with paths:
BUDGET_EXEMPT = (".agents/rules/boundaries.md",)  # guardrails stay whole
ALLOWLIST = {}  # "check:path": "what breaks, and the milestone that fixes it"; it only shrinks
IGNORED = ("_sdk", "_data", "_external")  # git-ignored; setup.bat rebuilds them
REQUIRE_GIT = True  # Set False only for a project deliberately maintained without Git.

# ── Types ────────────────────────────────────
class Project:
    """The project root and every file git doesn't ignore, as posix paths relative to the root."""

    def __init__(self, root, require_target=False):
        self.root = Path(root).resolve()
        self.require_target = require_target
        self.files = _files(self.root)

    def text(self, path):
        return (self.root / path).read_text(encoding="utf-8", errors="replace")

    def code(self):
        """Our source files: in the code folders, outside the data folders and the generated-code exemptions."""
        return [f for f in self.files
                if f.split("/")[0] in CODE_DIRS and Path(f).suffix in CODE_EXTS and not _matches(f, DATA_DIRS)
                and not _matches(f, SIZE_EXEMPT)]

    def launchers(self):
        return [f for f in self.files if "/" not in f and Path(f).suffix in LAUNCHER_EXTS]

    def agent_files(self):
        return [f for f in self.files
                if f == "AGENTS.md" or (f.startswith(".agents/rules/") and f.endswith(".md"))]

# ── Private helpers ──────────────────────────
SPAN = re.compile(r"`([^`\n]+)`")
# shortcut: uppercase drive letters only, so "%s:\n" and URLs pass; a lowercase c:/ path slips through
DRIVE = re.compile(r"(?<![\w%$])[A-Z]:[\\/]")
HOME = re.compile(r"(?<![\w.-])(?:(?:/home|/Users)/|\\Users\\)[\w.-]+")
# names Ghidra and IDA make up: FUN_00401000, sub_401000, param_1, local_1c, undefined4
DECOMPILED = re.compile(r"\b(?:thunk_FUN|FUN|DAT|LAB|PTR)_[0-9a-fA-F]{6,}\b|\b(?:sub|loc|unk|off|byte|word|dword|qword)_"
                        r"[0-9A-F]{6,}\b|\bparam_\d+\b|\blocal_[0-9a-f]*\d[0-9a-f]*\b|\bundefined[1248]\b")
HASH_ROW = re.compile(r"\|\s*`(_sdk/target/[^`|/]+/[^`|]+)`\s*\|\s*(`?)([0-9a-fA-F]{64})\2\s*\|")


def _git(root, *args, stdin=None):
    """Runs git in root; returns its stdout, or None when git or the repo is missing."""
    try:
        done = subprocess.run(["git", *args], cwd=root, input=stdin, capture_output=True, text=True,
                              encoding="utf-8")
    except OSError:
        return None
    if done.returncode == 0 or (args[0] == "check-ignore" and done.returncode == 1):
        return done.stdout
    return None


def _files(root):
    if REQUIRE_GIT:
        out = _git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
        if out is None:
            raise OSError("git ls-files failed. Check Git and the project checkout.")
        return sorted({p for p in out.split("\0") if p and (root / p).is_file()})
    skip = {".git", *IGNORED}  # no git: walk the tree instead
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                  if p.is_file() and not skip & set(p.relative_to(root).parts))


def _glob_regex(glob):
    table = {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*", "?": "[^/]"}
    return re.compile("".join(table.get(p, re.escape(p)) for p in re.split(r"(\*\*/|\*\*|\*|\?)", glob)) + r"\Z")


def _matches(path, globs):
    return any(_glob_regex(g).match(path) for g in globs)


def _source(root, rel):
    path = root
    for part in rel.split("/"):
        if (not part or part.endswith((".", " ")) or "\\" in part or ":" in part
                or part.casefold() in {".git", ".ssh", ".aws"} or part.casefold().startswith(".env")):
            raise ValueError("invalid input path")
        path /= part
        try:
            meta = path.lstat()
        except FileNotFoundError:
            continue
        if path.is_symlink() or getattr(meta, "st_file_attributes", 0) & 1024:
            raise ValueError("linked input")
    return path


def _sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _is_comment(line):
    return line.startswith(("//", "--", "/*", "<#", '"""', "'''", ";")) or re.match(r"#(\s|#|$)", line) is not None


def _frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    return (m.group(1), text[m.end():]) if m else ("", text)


def _rule_globs(text):
    """The paths: globs of a rule file, or None when it has none (route through AGENTS.md)."""
    lines = _frontmatter(text)[0].splitlines()
    for i, line in enumerate(lines):
        if not line.startswith("paths:"):
            continue
        inline = line[len("paths:"):].strip()
        if inline:
            return [g.strip(" \"'") for g in inline.strip("[]").split(",") if g.strip(" \"'")]
        globs = []
        for item in lines[i + 1:]:
            if not item.startswith((" ", "\t", "-")):
                break
            if item.strip().startswith("-"):
                globs.append(item.strip()[1:].strip().strip("\"'"))
        return globs
    return None


def _named_paths(text):
    """Paths in backticks: with a slash, and not a placeholder, glob, command, URL or anchored pattern."""
    for span in SPAN.findall(text):
        path = span.split("#")[0]
        if "/" in path and not re.search(r"[\s<>*?{}$%|()\[\]]|://", path) and not path.startswith(("/", "-", "~")):
            yield path[2:] if path.startswith("./") else path


def _ignored(root, paths):
    """The paths git ignores; a folder counts when a file inside it would be."""
    probe = {(p.rstrip("/") + "/x" if p.endswith("/") else p): p for p in paths}
    out = (_git(root, "check-ignore", "--stdin", stdin="\n".join(probe)) or "") if REQUIRE_GIT else ""
    hits = {probe[line] for line in out.splitlines() if line in probe}
    return hits | {p for p in paths if p.split("/")[0] in IGNORED}


def _nonblank(text):
    return sum(1 for line in text.splitlines() if line.strip())


def _rank(name):
    return next((i for i, names in enumerate(SECTION_ORDER) if name in names), None)

# ── Checks ───────────────────────────────────
# Each takes the Project and returns (failures, warnings), both lists of (path, message with its fix).

def check_size(pr):
    fails, warns = [], []
    for f in pr.code():
        n = len(pr.text(f).splitlines())
        if n > SIZE_LIMIT:
            fails.append((f, f"{n} lines, limit {SIZE_LIMIT}. Split it along its responsibilities "
                             "(.agents/rules/code-organization.md)."))
        elif n > SIZE_WARN:
            warns.append((f, f"{n} lines, over {SIZE_WARN}. Split it if a clear seam makes it easier to maintain."))
    return fails, warns


def check_layout(pr):
    fails = []
    for f in pr.code():
        lines = pr.text(f).splitlines()
        first = next((line.strip() for line in lines if line.strip() and not line.startswith("#!/")), "")
        if not _is_comment(first):
            fails.append((f, "has no header comment. Start it with 1-3 lines on what the file is for."))
        if len(lines) <= LAYOUT_MIN_LINES:
            continue
        dividers = [(i, m.group("name").lower()) for i, line in enumerate(lines) if (m := DIVIDER.match(line))]
        if len(dividers) < 2:
            fails.append((f, f"{len(lines)} lines and no section dividers. Add them in the skeleton's order "
                             "(.agents/rules/code-organization.md)."))
            continue
        known = [r for r in (_rank(name) for _, name in dividers) if r is not None]
        if known != sorted(known):
            fails.append((f, "section dividers out of order (" + ", ".join(n for _, n in dividers)
                             + "). Reorder them as in the skeleton (.agents/rules/code-organization.md)."))
        ends = [i for i, _ in dividers[1:]] + [len(lines)]
        for (start, name), end in zip(dividers, ends):
            if not any(line.strip() for line in lines[start + 1:end]):
                fails.append((f, f"section '{name}' is empty. Remove its divider."))
    return fails, []


def check_boundaries(pr):
    fails = []
    for glob, pattern, fix in BOUNDARIES:
        rx, files = re.compile(pattern), [f for f in pr.files if _matches(f, [glob])]
        for f in files:
            for n, line in enumerate(pr.text(f).splitlines(), 1):
                if rx.search(line):
                    fails.append((f, f"line {n} uses what its design forbids: {line.strip()[:60]}. {fix}"))
    return fails, []


def check_agent_text(pr):
    fails, named = [], {}
    for f in pr.agent_files():
        text = pr.text(f)
        for path in _named_paths(text):
            named.setdefault(path, f)
        for glob in _rule_globs(text) or []:
            if not any(_glob_regex(glob).match(x) for x in pr.files):
                fails.append((f, f"paths: glob '{glob}' matches no file. Fix it, or leave it out until the folder "
                                 "exists."))
    ignored = _ignored(pr.root, named)
    for path, f in named.items():
        if path not in ignored and not (pr.root / path).exists():
            fails.append((f, f"names '{path}', which doesn't exist. Fix the path, or remove the line."))
    return fails, []


def check_budget(pr):
    fails, always = [], 0
    for f in pr.agent_files():
        if f in BUDGET_EXEMPT:
            continue
        text = pr.text(f)
        if _rule_globs(text) is None:
            always += _nonblank(text)
        elif (n := _nonblank(_frontmatter(text)[1])) > PATH_RULE_BUDGET:
            fails.append((f, f"{n} non-blank lines, budget {PATH_RULE_BUDGET}. Move the reasons to an ADR, or split "
                             "the rule by folder."))
    if always > ALWAYS_LOADED_BUDGET:
        fails.append(("AGENTS.md", f"the always-loaded text is {always} non-blank lines, budget "
                                   f"{ALWAYS_LOADED_BUDGET}. Move what only some folders need into a rule with "
                                   "paths:, and the reasons into ADRs."))
    return fails, []


def check_outside_git(pr):
    fails, warns = [], []
    if REQUIRE_GIT:
        inventory = _git(pr.root, "ls-files", "-z", "--", *IGNORED)
        if inventory is None:
            fails.append((".", "git ls-files failed. Restore Git access and verify tracked files again."))
        elif inventory:
            tracked = inventory.rstrip("\0").split("\0")
            fails.append((tracked[0], f"git tracks {len(tracked)} file(s) in {', '.join(IGNORED)}. Untrack them with "
                                      "git rm --cached, and never force-add an ignored path."))
    else:
        warns.append((".", "Git tracking check skipped for a non-Git project."))
    rebuilt = " ".join(pr.text(f) for f in pr.launchers()).replace("\\", "/")
    owned = [(f"{d.parent.name}/{d.name}", d) for d in (pr.root / "_external").glob("*/*") if d.is_dir()]
    owned += [(d.name, d) for d in (pr.root / "_sdk" / "tools").glob("*") if d.is_dir()]
    for name, folder in owned:
        if name not in rebuilt:
            fails.append((folder.relative_to(pr.root).as_posix(), "isn't fetched or made by setup.bat or a launcher. "
                                                                  "Add its line, and its row in docs/sources.md."))
    return fails, warns


def _target_rows(text, fails):
    """Validate each row in the File/SHA-256 table, including standalone target rows in older records."""
    in_table = False
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if re.fullmatch(r"\|\s*File\s*\|\s*SHA-256\s*\|", line, re.I):
            in_table = True
            continue
        if "|" not in line:
            in_table = False
        if in_table and re.fullmatch(r"\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|", line):
            continue
        if not in_table and not re.match(r"\|?\s*`?_sdk/target/[^|]*\|", line):
            continue
        match = HASH_ROW.fullmatch(line)
        if not match:
            label = line.strip("|").split("|")[0].strip()
            fails.append((f"{SOURCES}:{number}", f"invalid target row for {label}. "
                          "Use a backticked target file path and a 64-digit SHA-256."))
            continue
        yield match[1], match[3]


def check_target(pr):
    """The user's copy of the target is the build the findings were made on."""
    fails, warns = [], []
    rows = list(_target_rows(pr.text(SOURCES), fails)) if SOURCES in pr.files else []
    if pr.require_target and not rows:
        fails.append((SOURCES, "supply the recorded target hashes"))
    recorded = {"/".join(path.split("/")[:3]) for path, _ in rows}
    for folder in sorted(_source(pr.root, "_sdk/target").glob("*")):
        rel = folder.relative_to(pr.root).as_posix()
        if _source(pr.root, rel).is_dir() and rel not in recorded:
            fails.append((rel, f"has no SHA-256 rows in {SOURCES}. Add its main files to the target table."))
    checked = {}
    for rel, expected in rows:
        path = _source(pr.root, rel)
        if not path.is_file():
            issues = fails if pr.require_target else warns
            issues.append((rel, "missing source. Supply the recorded version before relying on it."))
            continue
        if rel not in checked:
            checked[rel] = _sha256(path)
        if checked[rel] != expected.lower():
            fails.append((rel, f"differs from the build in {SOURCES}. Verify provenance and use the recorded version."))
    return fails, warns


def check_launchers(pr):
    fails = []
    agents = pr.text("AGENTS.md") if "AGENTS.md" in pr.files else ""
    for f in pr.launchers():
        data = (pr.root / f).read_bytes()
        if f.endswith(".sh"):
            if b"\r" in data:
                fails.append((f, "has CR line endings. Save it with LF only."))
        else:
            if any(b > 127 for b in data):
                fails.append((f, "isn't plain ASCII, which cmd misreads. Replace dashes, quotes and box characters."))
            if data.count(b"\n") != data.count(b"\r\n"):
                fails.append((f, "has LF line endings, which cmd misreads. Convert it to CRLF."))
        if f not in agents:
            fails.append((f, "has no row in AGENTS.md -> Run. Add one that says what it does."))
    for name in re.findall(r"`([\w.-]+\.(?:bat|cmd|sh))`", agents):
        if name not in pr.files:
            fails.append(("AGENTS.md", f"names the launcher '{name}', which doesn't exist. Fix or remove its row."))
    return fails, []


def check_machine_paths(pr):
    fails = []
    for f in pr.code() + pr.launchers():
        for n, line in enumerate(pr.text(f).splitlines(), 1):
            if DRIVE.search(line) or HOME.search(line):
                fails.append((f, f"line {n} holds a path on one machine. Use a path relative to the project, %~dp0 "
                                 "in a launcher, or an environment variable."))
                break
    return fails, []


def check_decompiled(pr):
    fails = []
    for f in pr.code():
        if f.split("/")[0] not in CLEAN_DIRS:
            continue
        for n, line in enumerate(pr.text(f).splitlines(), 1):
            if match := DECOMPILED.search(line):
                fails.append((f, f"line {n} has the decompiler's name '{match.group()}'. Write the code from the "
                                 "findings, and name each thing for what it does."))
                break
    return fails, []


def check_data_sources(pr):
    fails = []
    for f in pr.files:
        if not _matches(f, DATA_DIRS):
            continue
        with _source(pr.root, f).open("rb") as source:
            head = source.read(2048)
        if b"\0" in head and _matches(f, CAPTURES):
            fails.append((f, "is binary. Write a test's packets as hex text, with the published log's URL and date at "
                             "the top."))
        elif b"\0" not in head and b"source" not in head.lower():
            fails.append((f, "doesn't say where it came from. Put its source at the top: for a converter's output the "
                             "script, the raw source and the date; for packets the published log's URL and date."))
    return fails, []

# ── Public API ───────────────────────────────
CHECKS = (
    ("size", check_size),
    ("layout", check_layout),
    ("boundaries", check_boundaries),
    ("agent-text", check_agent_text),
    ("budget", check_budget),
    ("outside-git", check_outside_git),
    ("target", check_target),
    ("launchers", check_launchers),
    ("machine-paths", check_machine_paths),
    ("decompiled", check_decompiled),
    ("data-sources", check_data_sources),
)


def run(root, require_target=False):
    """Runs every check on the project at root; returns (failures, warnings) as 'check: path: message' lines."""
    try:
        pr = Project(root, require_target)
        for path in pr.files:
            _source(pr.root, path)
        _source(pr.root, "_sdk/tools")
        _source(pr.root, "_external")
    except (OSError, ValueError) as error:
        return [f"source: cannot verify project inventory or inputs ({error})"], []
    fails, warns, allowed = [], [], set()
    for name, check in CHECKS:
        try:
            failed, warned = check(pr)
        except (OSError, ValueError) as error:
            fails.append(f"{name}: unable to verify inputs ({error})")
            continue
        for path, message in failed:
            key = f"{name}:{path}"
            if key in ALLOWLIST and name not in ("target", "outside-git"):
                allowed.add(key)
            else:
                fails.append(f"{name}: {path}: {message}")
        warns += [f"{name}: {path}: {message}" for path, message in warned]
    fails += [f"allowlist: {key} passes now. Remove it from ALLOWLIST." for key in sorted(ALLOWLIST.keys() - allowed)]
    return fails, warns

# ── Entry point ──────────────────────────────
def main(argv):
    sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--require-target", action="store_true")
    args = parser.parse_args(argv[1:])
    fails, warns = run(args.root, require_target=args.require_target)
    for line in fails:
        print("FAIL", line)
    for line in warns:
        print("warn", line)
    print(f"check: {len(CHECKS)} checks, {len(fails)} failed, {len(warns)} warnings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
