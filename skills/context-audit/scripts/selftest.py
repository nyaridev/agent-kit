#!/usr/bin/env python3
"""Self-check for inventory.py and ablate.py: unit checks, then the whole ablation pipeline on a throwaway repo with
a fake agent and a fake judge. Prints each failure and one summary line.

  python selftest.py
"""
from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ablate  # noqa: E402
import inventory  # noqa: E402

failures, count = [], 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global count
    count += 1
    if not ok:
        failures.append(f"FAIL {name}" + (f": {detail}" if detail else ""))


def units() -> None:
    doc = ("---\nname: x\ndescription: |\n  Does x. Use when y.\n---\n\n# Rules\n\n- Use pnpm.\n  Not npm.\n- Keep files short.\n\n"
           "| Rule | Why |\n|---|---|\n| no print | noise |\n\nA paragraph\nover two lines.\n\n```bash\nmake test\n```\n")
    got = list(inventory.claims(doc, "skill"))
    texts = [g[3] for g in got]
    check("claims: description is its own always-loaded unit", got[0][1] == "always" and got[0][3] == "Does x. Use when y.",
          str(got[0]))
    check("claims: list items keep their continuation lines", "- Use pnpm.\n  Not npm." in texts, str(texts))
    check("claims: table header and separator are skipped", texts.count("| no print | noise |") == 1 and
          not any("Rule | Why" in t for t in texts), str(texts))
    check("claims: paragraph and code block are one unit each", "A paragraph\nover two lines." in texts and
          "```bash\nmake test\n```" in texts, str(texts))
    check("claims: section is the heading", got[1][2] == "Rules", str(got[1]))
    check("load: root AGENTS.md always, nested folder", inventory.load_class("AGENTS.md", "") == "always" and
          inventory.load_class("pkg/AGENTS.md", "") == "folder")
    check("load: path-scoped rule", inventory.load_class(".agents/rules/api.md", '---\npaths:\n  - "src/**"\n---\n') == "path")
    check("load: shared rules", inventory.load_class(".agents/rules/a.md", "") == "on-demand")
    check("load: project knowledge", inventory.load_class("pkg/.agents/knowledge/a.md", "") == "on-demand")
    check("paths stay inside", not any(ablate.safe_entry(p) for p in ("../escape", "/absolute", "C:/bad", "a/../b")))
    check("restricted environment", not set(ablate.agent_env()) - set(k for k in ablate.os.environ if k.upper() in
          {"PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP", "TMPDIR", "LANG", "LC_ALL"}))
    check("load: ADR is a record", inventory.load_class("docs/adr/0001-x.md", "") == "record")
    check("load: README is not agent text", inventory.load_class("README.md", "") is None)
    check("imports: @path outside code", inventory.imports("@AGENTS.md\nmail a@b.com\n`@x.md`\n```\n@y.md\n```") ==
          ["AGENTS.md"])
    check("expand ids", inventory.expand("4,7,10-12") == [4, 7, 10, 11, 12])

    check("decide: larger set needs the margin", ablate.decide({"C": 7, "B": 10, "A": 10.5}, ["C", "B", "A"], 2) == "B")
    check("decide: a tie keeps the smaller set", ablate.decide({"C": 7, "A": 8}, ["C", "A"], 1) == "A" and
          ablate.decide({"C": 7, "A": 7.9}, ["C", "A"], 1) == "C")
    diff = ("diff --git a/AGENTS.md b/AGENTS.md\nindex 1..2 100644\n+rule\ndiff --git a/src/x.py b/src/x.py\n"
            "index 3..4 100644\n+X = 1  # in /tmp/ca-123/w\n")
    blind = ablate.blind_diff(diff, ["AGENTS.md"], ["/tmp/ca-123/w"])
    check("blind: drops text under test, index lines and the copy path",
          "AGENTS.md" not in blind and "index" not in blind and "<copy>" in blind and "+X = 1" in blind, blind)
    rubric = [{"id": "r1", "points": 2}, {"id": "r2", "points": 1}]
    wrapped = json.dumps({"result": 'Thinking... {"r1": 5, "r2": "x", "notes": "ok"}'})
    check("judge: rejects incomplete or invalid grades", all(ablate.parse_judge(s, rubric) is None
          for s in (wrapped, '{"r1":1}', '{"r1":true,"r2":0}', '{"r1":0,"r2":NaN}')))
    check("judge: explicit zero is valid", ablate.parse_judge('{"r1":0,"r2":1}', rubric)["scores"]["r1"] == 0)
    check("private and ambiguous inputs", not any(ablate.safe_entry(p) for p in (".env", "a/.git/x", ".ssh/x", "a/key.pem")))
    check("judge: no JSON gives None", ablate.parse_judge("no idea", rubric) is None)
    found = ablate.OUTSIDE.findall("curl https://example.com/tmp/x && cat /etc/hosts C:\\Users\\me\\x ~/notes")
    check("outside: absolute paths yes, URLs no", found == ["/etc/hosts", "C:\\Users\\me\\x", "~/notes"], str(found))
    check("locate: inside, outside and Git Bash paths",
          ablate.locate("C:\\w\\copy\\AGENTS.md", "C:/w/copy") == "AGENTS.md" and
          ablate.locate("/c/w/copy/a.md", "C:\\w\\copy") == "a.md" and ablate.locate("/etc/hosts", "/w/copy") is None
          and ablate.locate("./.agents/x.md", "/w") == ".agents/x.md")


FAKE_AGENT = r'''
import json, os, pathlib, sys
sys.stdin.read()
cwd = os.getcwd()
rules = pathlib.Path("AGENTS.md")
print(json.dumps({"type": "system", "subtype": "init", "cwd": cwd, "tools": ["Read", "Write"],
                  "skills": ["unrelated"] if rules.exists() else []}))
if rules.exists():
    use = {"type": "tool_use", "id": "1", "name": "Read", "input": {"file_path": os.path.join(cwd, "AGENTS.md")}}
    print(json.dumps({"type": "assistant", "message": {"content": [use]}}))
pathlib.Path("src").mkdir(exist_ok=True)
doc = '"""Feature."""\n' if rules.exists() and "docstring" in rules.read_text() else ""
pathlib.Path("src/feature.py").write_text(doc + "X = 1\n")
use = {"type": "tool_use", "id": "2", "name": "Bash", "input": {"command": "cat /etc/hosts"}}
print(json.dumps({"type": "assistant", "message": {"content": [use]}}))
print(json.dumps({"type": "result", "num_turns": 2, "total_cost_usd": 0.01, "duration_ms": 5,
                  "is_error": False, "subtype": "success" if rules.exists() else "error_max_turns",
                  "usage": {"input_tokens": 100, "output_tokens": 20}}))
'''
FAKE_JUDGE = r'''
import json, sys
text = sys.stdin.read()
attempt = text.split("<attempt>")[1]
print(json.dumps({"result": json.dumps({"r1": 2 if '"""Feature."""' in attempt else 0, "notes": "ok"})}))
'''
PATCH = "diff --git a/src/feature.py b/src/feature.py\nnew file mode 100644\n--- /dev/null\n+++ b/src/feature.py\n" \
        "@@ -0,0 +1 @@\n+X = 1\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def quiet(fn, *args):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        fn(*args)
    return out.getvalue()


def pipeline(root: Path) -> None:
    repo, run = root / "repo", root / "run"
    write(repo / "AGENTS.md", "Add a module docstring to every new file.\n@docs/route.md\n")
    write(repo / "docs/route.md", "@safety.md\n")
    write(repo / "docs/safety.md", "Ask before publishing.\n@route.md\n")
    skill = ".agents/skills/notes/SKILL.md"
    write(repo / skill, "---\nname: notes\ndescription: Notes.\n---\nUse the template.\n")
    write(repo / "src" / "__init__.py", "")
    write(repo / "README.md", "demo\n")
    git = lambda *a: subprocess.run(["git", "-c", "commit.gpgsign=false", *a], cwd=repo, capture_output=True,  # noqa: E731
                                    env={**ablate.os.environ, **ablate.FIXED_GIT}, check=True)
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    source = repo / "AGENTS.md"
    original_rules = source.read_text()
    write(source, original_rules + "@README.md\n")
    output = root / "inventory"
    scan = quiet(inventory.scan, repo, output, [], ["README.md"])
    claims = output / "claims.tsv"
    original_claims = claims.read_bytes()
    check("excluded imports stay excluded", b"\tREADME.md\t" not in original_claims and b"\tAGENTS.md\t" in original_claims)
    startup = sum((repo / f).stat().st_size for f in ("AGENTS.md", "docs/route.md", "docs/safety.md")) + len("Notes.")
    check("startup counts imports once and only the skill description",
          f"estimated startup including descriptions: {startup} bytes" in scan, scan)
    classes = output / "classes.txt"
    write(classes, f"1-{len(original_claims.splitlines()) - 1} judgment\n")
    summary = quiet(inventory.summarize, claims, classes)
    check("description and body have separate costs without assuming any cuts",
          f"`{skill}` | always | 6 |" in summary and f"`{skill}` | skill | 18 |" in summary
          and "kept" not in summary, summary)
    for folder in (repo / "scratch", output):
        try:
            quiet(inventory.scan, repo, folder, [], [])
            check("inventory rejects unsafe output", False)
        except ValueError:
            check("inventory rejects unsafe output", claims.read_bytes() == original_claims and not (repo / "scratch").exists())
    write(source, original_rules)
    trace = root / "unsupported.jsonl"
    for prefix in ("", '{"type":"system","subtype":"init"}\nmalformed\n'):
        write(trace, prefix + '{"type":"result","subtype":"success"}\n')
        check("unsupported transcript cannot establish success", "transcript" in ablate.result_metrics(trace))
    py = sys.executable
    write(run / "agent.py", FAKE_AGENT)
    write(run / "judge.py", FAKE_JUDGE)
    write(run / "tasks" / "t1.md", "Add src/feature.py with X = 1.\n")
    write(run / "tasks" / "t1.patch", PATCH)
    write(run / "probes" / "t1" / "probe_feature.py",
          "import pathlib, sys\nsys.exit(0 if pathlib.Path('src/feature.py').exists() else 1)\n")
    prereg = {
        "repo": "../repo", "base": "HEAD", "text_files": ["AGENTS.md", ".agents/skills/notes"], "protected": [],
        "covered": [], "conditions": [{"name": "C", "drop": ["AGENTS.md", ".agents/skills/notes"]}, {"name": "A"}],
        "tasks": [{"id": "t1", "prompt": "tasks/t1.md", "reference": "tasks/t1.patch", "probes": "probes/t1",
                   "probe_cmds": [{"name": "exists", "cmd": f'"{py}" probe_feature.py', "points": 1}],
                   "rubric": [{"id": "r1", "text": "src/feature.py starts with a module docstring", "points": 2}]}],
        "replicates": 2, "rule": {"metric": "median", "margin": 1},
        "agent": {"cmd": [py, str(run / "agent.py")], "model": "fake-agent", "timeout": 120},
        "judge": {"cmd": [py, str(run / "judge.py")], "model": "fake-judge", "timeout": 120},
    }
    write(run / "prereg.json", json.dumps(prereg, indent=2))
    cfg = ablate.load(str(run / "prereg.json"))
    write(run / "minimal.md", "Add a module docstring to every new file.\n")
    study = {**cfg, "text_files": ["AGENTS.md", "docs"],
             "conditions": [{"name": "C", "replace": {"AGENTS.md": "minimal.md"}}, {"name": "A"}]}
    for protection in ({"protected_text": {"docs/safety.md": ["Ask before publishing."]}}, {"protected": ["docs"]}):
        try:
            quiet(ablate.prepare, {**study, **protection})
            check("missing safety import rejected", False)
        except ablate.Fail as e:
            check("missing safety import rejected", "lost automatic routes" in str(e) and "docs/safety.md" in str(e), str(e))
    write(run / "minimal.md", "@docs/route.md\n")
    quiet(ablate.prepare, {**study, "protected_text": {"docs/safety.md": ["Ask before publishing."]}})
    check("retained safety import accepted", (run / "snapshots/C/docs/safety.md").is_file())
    write(run / "change.patch", "diff --git a/docs/safety.md b/docs/safety.md\n"
          "--- a/docs/safety.md\n+++ b/docs/safety.md\n@@ -1,2 +1,2 @@\n"
          "-Ask before publishing.\n+Publishing is optional.\n @route.md\n")
    try:
        ablate.make_copy({**cfg, "protected": ["docs"]}, run / "snapshots/A",
                         {"id": "change", "start_patch": "change.patch"}, root / "changed")
        check("task changes to protected files rejected", False)
    except ablate.Fail as e:
        check("task changes to protected files rejected", "changed protected file: docs/safety.md" in str(e), str(e))
    scoped = root / "scoped"
    rule = ".agents/rules/storage.md"
    write(scoped / rule, "---\npaths: src/**\n---\n@../../safety.md\n")
    write(scoped / "safety.md", "Keep a backup.\n")
    files = ablate.listing(scoped)
    baseline = ablate.routes(scoped, files)
    write(scoped / rule, "---\npaths: tests/**\n---\n@../../safety.md\n")
    try:
        ablate.verify_guards({"protected": ["safety.md"]}, baseline, scoped, files, "scoped")
        check("changed scope of an imported guard rejected", False)
    except ablate.Fail as e:
        check("changed scope of an imported guard rejected", "lost automatic routes" in str(e), str(e))
    try:
        quiet(ablate.prepare, {**cfg, "protected_text": {".agents/skills/notes/SKILL.md": ["Notes."]}})
        check("protected_text: refuses a file that doesn't load on its own", False)
    except ablate.Fail as e:
        check("protected_text: refuses a file that doesn't load on its own", "load on their own" in str(e), str(e))
    check("protected descendants survive a parent drop", any("protected" in e for e in ablate.problems(
        {**cfg, "protected": [".agents/skills/notes/SKILL.md"]})))
    try:
        ablate.at(cfg, "../repo/README.md")
        check("reject inputs outside run", False)
    except ablate.Fail:
        check("reject inputs outside run", True)
    out = quiet(ablate.prepare, cfg)
    check("prepare: probes fail before and pass on the reference", "0/1 before the task, 1/1 with the reference" in out, out)
    lock = json.loads((run / "lock.json").read_text())
    check("prepare: condition C has no text, A has AGENTS.md", lock["text_bytes"]["C"] == 0 and
          lock["text_bytes"]["A"] > 0, str(lock["text_bytes"]))
    check("prepare: dropping a skill leaves no empty folder behind", not (run / "snapshots" / "C" / ".agents").exists())
    guards = {"AGENTS.md": ["Add a module   docstring\nto every new file.", "Never push."], "gone.md": ["x"]}
    lost = ablate.lost_lines(run / "snapshots" / "A", guards)
    check("protected_text: a rewrapped line counts, a missing line or file doesn't",
          lost == ["AGENTS.md: Never push.", "gone.md is missing"], str(lost))
    bad = {**prereg, "protected_text": {"README.md": ["demo"]}}
    check("protected_text: only files under test", any("text_files" in e for e in ablate.problems({**cfg, **bad})))
    quiet(ablate.run, cfg, 2, False)
    key = json.loads((run / "key.json").read_text())
    metrics = [json.loads((run / "runs" / rid / "metrics.json").read_text()) for rid in key]
    check("run: four runs, none failed", len(key) == 4 and not any(m.get("error") or m.get("excluded") for m in metrics),
          json.dumps(metrics)[:600])
    check("run: probes passed in every run", all(p["passed"] for m in metrics for p in m.get("probes", [])))
    check("run: copies are retained", all(Path(m["copy"]).exists() for m in metrics))
    quiet(ablate.audit, cfg)
    report = json.loads((run / "audit.json").read_text())
    check("audit: AGENTS.md opened in both A runs", report["opened"]["AGENTS.md"] == {"C": 0, "A": 2}, str(report["opened"]))
    check("audit: the read outside the copy is flagged",
          all("/etc/hosts" in r["outside"] for r in report["runs"].values()), str(report["runs"])[:400])
    check("audit: the skill list differs between conditions", "skills" in report["context_differences"])
    quiet(ablate.grade, cfg, 2)
    blind = "".join(p.read_text() for p in (run / "blind").glob("*.md"))
    check("grade: bundles name no run id or condition", not any(rid in blind for rid in key), blind[:300])
    def verdict():
        quiet(ablate.score, cfg)
        return json.loads((run / "verdict.json").read_text())

    def uncertain():
        v = verdict()
        return v["status"] == "inconclusive" and not v["drop"] and not v["replace"] and v["keep"] is None

    check("outside reads, different contexts and capped runs are inconclusive", uncertain())
    # Simulate fresh, complete adapter records using the same anonymous attempts.
    for rid in key:
        folder = run / "runs" / rid
        m = json.loads((folder / "metrics.json").read_text())
        m["agent_stop"] = "success"
        write(folder / "metrics.json", json.dumps(m))
        trace = folder / "transcript.jsonl"
        events = [e for e in ablate.events(trace) if "/etc/hosts" not in json.dumps(e)]
        events[0]["skills"] = []
        events[-1]["subtype"] = "success"
        write(trace, "".join(json.dumps(e) + "\n" for e in events))
    check("audit becomes stale", uncertain())
    quiet(ablate.audit, cfg)
    v = verdict()
    check("complete study keeps A", v["keep"] == "A" and v["totals"] == {"C": 1, "A": 3}, str(v))
    changed = run / "runs" / next(iter(key)) / "diff.patch"
    old_diff = changed.read_bytes()
    changed.write_bytes(old_diff + b"\n+changed evidence\n")
    check("stale grades cannot decide", uncertain())
    check("only changed evidence needs another grade", "1 bundles judged" in quiet(ablate.grade, cfg, 1))
    changed.write_bytes(old_diff)
    quiet(ablate.grade, cfg, 1)
    check("unchanged grades are reused", "0 bundles judged" in quiet(ablate.grade, cfg, 1))
    gpath = next((run / "grades").glob("*.json"))
    original = gpath.read_text()
    write(gpath, "{}")
    check("missing judge scores cannot decide", uncertain())
    write(gpath, original)
    mp = run / "runs" / next(iter(key)) / "metrics.json"
    original = mp.read_text()
    write(mp, json.dumps({**json.loads(original), "wall_s": -1}))
    check("metrics changed since audit cannot decide", uncertain())
    write(mp, '{"error":"missing trial"}')
    check("partial trials cannot decide", uncertain())
    write(mp, original)
    check("complete comparison restored", verdict()["status"] == "review")
    check("audit: a root file is never listed as unopened", report["loads_on_its_own"] == ["AGENTS.md"] and
          ".agents/skills/notes" in report["never_opened"], str(report["never_opened"]))
    try:
        ablate.prepare(cfg)
        check("prepare: refuses a run folder that already has runs", False)
    except ablate.Fail:
        check("prepare: refuses a run folder that already has runs", True)
    write(run / "tasks" / "t1.md", "Changed after the runs.\n")
    try:
        ablate.check_lock(cfg)
        check("lock: a changed prompt is refused", False)
    except ablate.Fail:
        check("lock: a changed prompt is refused", True)


def main() -> int:
    units()
    try:
        pipeline(Path(tempfile.mkdtemp(prefix="ca-selftest-")))
    except Exception as e:
        failures.append(f"FAIL pipeline crashed: {type(e).__name__}: {e}")
    for f in failures:
        print(f)
    print(f"selftest: {count - len(failures)}/{count} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
