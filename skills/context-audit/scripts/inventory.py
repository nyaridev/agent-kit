#!/usr/bin/env python3
"""Inventory a repo's agent-facing text: every file, its size, when it loads, and one row per claim. Stdlib only.

  python inventory.py scan [REPO] --out DIR [--include GLOB ...] [--exclude GLOB ...]
      Prints the file table and writes DIR/claims.tsv in a new scratch folder outside the repo.
      Globs match repo-relative paths, and * crosses folders.
  python inventory.py summarize CLAIMS_TSV CLASSES_TXT
      Reports classified claim bytes by class, file and inferred load.
      CLASSES_TXT has one line per claim or range: "<ids> <class> [note]", ids like 12, 12-30 or 4,7,10-12.
"""
from __future__ import annotations

import argparse
import fnmatch
import posixpath
import re
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath

CLASSES = ("restates", "stale", "enforce", "guardrail", "crutch", "judgment", "out")
LOAD_ORDER = ("always", "folder", "path", "skill", "on-call", "on-demand", "record")
ROOT_NAMES = {"AGENTS.md", "AGENT.md", "CONVENTIONS.md"}
DOC_NAMES = {"ARCHITECTURE.md", "CONTRIBUTING.md", "DESIGN.md", "SPEC.md", "STYLE.md", "STYLEGUIDE.md"}
SKIP_DIRS = {".git", "node_modules", "vendor", "third_party", "external", "_dump", "evals", "fixtures", "__fixtures__",
             "testdata", "dist", "build"}
RECORD_DIRS = {"adr", "adrs", "decisions"}


def frontmatter(text: str) -> dict:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    keys, last = {}, None
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            keys["_end"] = i
            return keys
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            last = m.group(1)
            keys[last] = m.group(2).strip().strip("\"'")
            if keys[last] in ("|", ">", "|-", ">-"):
                keys[last] = ""
        elif last and line.startswith((" ", "\t")):
            keys[last] = (keys[last] + " " + line.strip()).strip()  # a block or list value
    return {}


def load_class(path: str, text: str) -> str | None:
    """When a file reaches an agent's context, or None when it isn't agent-facing text."""
    p = PurePosixPath(path)
    name, parts, fm = p.name, p.parts, frontmatter(text)
    if name in ROOT_NAMES:
        return "always" if len(parts) == 1 else "folder"
    if ".agents" in parts and name.endswith(".md"):
        topic = parts[parts.index(".agents") + 1]
        if topic in ("rules", "knowledge"):
            return "path" if "paths" in fm else "on-demand"
    if name == "SKILL.md":
        return "skill"
    if "skills" in parts and name.endswith(".md"):
        return "on-demand"
    if path.startswith((".agents/agents/", ".agents/commands/")) and name.endswith(".md"):
        return "on-call"
    if name.endswith(".md") and (name.upper() in DOC_NAMES or parts[0] == "docs"):
        return "record" if RECORD_DIRS & {x.lower() for x in parts[:-1]} else "on-demand"
    return None


def claims(text: str, load: str):
    """Split Markdown into claim units: list items, table rows, paragraphs and code blocks. Yields (line, load,
    section, text, bytes). A skill's or agent's description is always loaded, so it gets its own unit."""
    lines = text.splitlines()
    fm = frontmatter(text)
    start = fm.get("_end", -1) + 1
    if fm.get("description"):
        row = next(i for i, l in enumerate(lines) if l.startswith("description:"))
        yield row + 1, "always" if load in ("skill", "on-call") else load, "frontmatter", fm["description"], \
            len(fm["description"].encode())
    section, unit, first, fence = "", [], 0, None

    def flush():
        nonlocal unit
        if unit:
            body = "\n".join(unit)
            yield first, load, section, body, len(body.encode()) + 1
        unit = []

    in_table = False
    for i in range(start, len(lines)):
        line, n = lines[i], i + 1
        if fence is not None:
            unit.append(line)
            if line.strip().startswith(fence):
                fence = None
                yield from flush()
            continue
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            yield from flush()
            fence, first, unit = stripped[:3], n, [line]
            continue
        if not stripped:
            yield from flush()
            in_table = False
            continue
        if re.match(r"^#{1,6}\s", stripped):
            yield from flush()
            section = stripped.lstrip("#").strip()
            continue
        if stripped.startswith("|"):
            yield from flush()
            if not in_table or re.match(r"^\|[\s:|-]+\|?$", stripped):
                in_table = True  # the header row and the separator are not claims
                continue
            first, unit = n, [line]
            yield from flush()
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s+", line):
            yield from flush()
            first, unit = n, [line]
            continue
        if not unit:
            first = n
        unit.append(line)
    yield from flush()


def imports(text: str) -> list:
    """Explicit @imports outside code blocks."""
    out, fence = [], False
    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            fence = not fence
        elif not fence:
            out += re.findall(r"(?:^|\s)@([\w./~-]+\.\w+)", re.sub(r"`[^`]*`", "", line))
    return out


def automatic_routes(root: Path, files) -> dict:
    """Map each reachable file to its entry points and path filters, within the caller's vetted file list."""
    allowed = set(files)
    routes, pending, links = {}, [], {}
    for name in sorted(allowed):
        load = load_class(name, "")
        if load in ("always", "folder"):
            pending.append((name, (name, load, "")))
        elif load == "on-demand" and ".agents" in PurePosixPath(name).parts:
            text = (root / name).read_text(encoding="utf-8", errors="replace")
            if load_class(name, text) == "path":
                pending.append((name, (name, "path", frontmatter(text)["paths"])))
    while pending:
        name, route = pending.pop()
        if route in routes.setdefault(name, set()):
            continue
        routes[name].add(route)
        if name not in links:
            text = (root / name).read_text(encoding="utf-8", errors="replace")
            links[name] = [posixpath.normpath(posixpath.join(posixpath.dirname(name), imp))
                           for imp in imports(text)]
        pending.extend((target, route) for target in links[name] if target in allowed)
    return routes


def repo_files(repo: Path) -> list:
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=repo,
                         capture_output=True)
    if out.returncode:
        sys.exit(f"scan: {repo} is not a git repo")
    return sorted(set(p for p in out.stdout.decode("utf-8", errors="replace").split("\0") if p))


def scan(repo: Path, out_dir: Path, include: list, exclude: list) -> None:
    repo = repo.resolve(strict=True)
    out_dir = out_dir.absolute()
    if out_dir.resolve().is_relative_to(repo) or out_dir.exists():
        raise ValueError("choose a new scratch folder outside the repository")
    for parent in (out_dir, *out_dir.parents):
        if parent.is_symlink() or (parent.exists() and getattr(parent.lstat(), "st_file_attributes", 0) & 1024):
            raise ValueError("refusing a linked output path")

    def eligible(name):
        parts = PurePosixPath(name).parts
        if any(fnmatch.fnmatch(name, g) for g in exclude):
            return False
        if SKIP_DIRS.intersection(parts[:-1]) and not any(fnmatch.fnmatch(name, g) for g in include):
            return False
        if (PurePosixPath(name).suffix.lower() not in {".md", ".mdc"} or re.search(r"[\t\r\n]", name)
                or any(part.lower() in {".ssh", ".aws", ".git", ".."} or part.lower().startswith(".env")
                       for part in parts)):
            return False
        path = repo
        for part in parts:
            path = path / part
            try:
                info = path.lstat()
            except FileNotFoundError:
                return False
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
                return False
        return stat.S_ISREG(info.st_mode)

    files = {f for f in repo_files(repo) if eligible(f)}
    routes = automatic_routes(repo, files)
    rank = {k: i for i, k in enumerate(LOAD_ORDER)}
    rows, table = [], []
    for f in sorted(files):
        if f not in routes and not load_class(f, "") and not any(fnmatch.fnmatch(f, g) for g in include):
            continue
        text = (repo / f).read_text(encoding="utf-8", errors="replace")
        kind = load_class(f, text) or "on-demand"
        load = min((entry[1] for entry in routes.get(f, ())), key=rank.get, default=kind)
        units = [] if kind == "record" else list(claims(text, load))
        rows += [(f, *u) for u in units]
        size = (repo / f).stat().st_size
        startup = size if load == "always" else sum(u[4] for u in units if u[1] == "always")
        table.append((rank[load], -size, f, load, size, startup, len(units)))
    table.sort()
    out_dir.mkdir(parents=True, exist_ok=False)
    with open(out_dir / "claims.tsv", "x", encoding="utf-8", newline="\n") as tsv:
        tsv.write("id\tfile\tline\tload\tbytes\tsection\ttext\n")
        for i, (f, line, load, section, body, size) in enumerate(rows, 1):
            flat = re.sub(r"\s+", " ", body).strip()
            flat = flat if len(flat) <= 240 else flat[:239] + "…"
            heading = re.sub(r"[\t\n]", " ", section)
            tsv.write(f"{i}\t{f}\t{line}\t{load}\t{size}\t{heading}\t{flat}\n")
    print("| Body load | File bytes | ~Startup bytes | ~File tokens | Claims | File |\n|---|---:|---:|---:|---:|---|")
    for _, _, f, load, size, startup, n in table:
        print(f"| {load} | {size:,} | {startup:,} | {size // 4:,} | {n} | `{f}` |")
    total = sum(row[4] for row in table)
    always = sum(row[5] for row in table)
    print(f"scan: {len(table)} files ({total:,} bytes), {len(rows)} claims in {out_dir / 'claims.tsv'}; "
          f"estimated startup including descriptions: {always:,} bytes (~{always // 4:,} tokens)")


def expand(spec: str) -> list:
    ids = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        ids += list(range(int(a), int(b or a) + 1))
    return ids


def summarize(claims_path: Path, classes_path: Path) -> int:
    rows = {}
    for line in claims_path.read_text(encoding="utf-8").splitlines()[1:]:
        cols = line.split("\t")
        rows[int(cols[0])] = {"file": cols[1], "load": cols[3], "bytes": int(cols[4])}
    assigned, errors = {}, []
    for n, line in enumerate(classes_path.read_text(encoding="utf-8").splitlines(), 1):
        parts = line.split(None, 2)
        if not parts:
            continue
        if len(parts) < 2 or parts[1].lower() not in CLASSES or not re.match(r"^[\d,-]+$", parts[0]):
            errors.append(f"line {n}: expected '<ids> <class> [note]' with a class from {', '.join(CLASSES)}")
            continue
        for i in expand(parts[0]):
            if i not in rows:
                errors.append(f"line {n}: no claim {i}")
            elif i in assigned:
                errors.append(f"line {n}: claim {i} is classified twice")
            else:
                assigned[i] = parts[1].lower()
    missing = [i for i in rows if i not in assigned]
    by_class = {c: [0, 0] for c in CLASSES}
    files = {}
    for i, cls in assigned.items():
        r = rows[i]
        by_class[cls][0] += 1
        by_class[cls][1] += r["bytes"]
        key = (r["file"], r["load"])
        files[key] = files.get(key, 0) + r["bytes"]
    print("| Class | Claims | Bytes |\n|---|---:|---:|")
    for c in CLASSES:
        print(f"| {c} | {by_class[c][0]} | {by_class[c][1]:,} |")
    print("\n| File | Load | Classified claim bytes |\n|---|---|---:|")
    for (f, load), size in sorted(files.items()):
        print(f"| `{f}` | {load} | {size:,} |")
    for e in errors:
        print(e, file=sys.stderr)
    if missing:
        print(f"unclassified: {','.join(map(str, missing[:40]))}{' ...' if len(missing) > 40 else ''}", file=sys.stderr)
    print(f"summarize: {len(assigned)}/{len(rows)} claims classified; {len(errors)} errors")
    return 1 if errors or missing else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    s = sub.add_parser("scan")
    s.add_argument("repo", nargs="?", default=".")
    s.add_argument("--out", required=True, help="new scratch directory outside the repository")
    s.add_argument("--include", action="append", default=[], help="also list matching files (agent docs elsewhere)")
    s.add_argument("--exclude", action="append", default=[], help="leave matching files out (product text, fixtures)")
    m = sub.add_parser("summarize")
    m.add_argument("claims")
    m.add_argument("classes")
    args = ap.parse_args(argv)
    if args.command == "scan":
        try:
            scan(Path(args.repo).resolve(), Path(args.out), args.include, args.exclude)
        except (ValueError, OSError) as exc:
            ap.error(str(exc))
        return 0
    return summarize(Path(args.claims), Path(args.classes))


if __name__ == "__main__":
    sys.exit(main())
