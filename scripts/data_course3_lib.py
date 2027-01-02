"""Shared helpers for Data Analysis Advanced (content/data-course-3/). Each scripts/make_data_course3_section<N>.py holds the words and tasks of one section and its notes.
Texts are written as in scripts/data_course2_lib.py (rich, card, learn, quiz, tf, gaps). Code: a line "# Cell 2" starts the next cell, and lines stay at 30 characters or fewer (phone width).
finish() runs every example, task and practice task with the pandas of this computer before it writes anything. scripts/test_data_course3_browser.py runs them again in the page's own Python."""
import ast
import contextlib
import gzip
import io
import json
import os
import pickle
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import data_course2_lib as two   # noqa: E402
from data_course2_lib import card, gaps, inline, plain, quiz, rich, tf   # noqa: E402,F401
from make_data_course3_pics import ALT as ALT1   # noqa: E402
from make_data_course3_pics2 import ALT as ALT2   # noqa: E402
from make_data_course3_pics3 import ALT as ALT3   # noqa: E402
from make_data_course3_pics4 import ALT as ALT4   # noqa: E402
from make_data_course3_pics5 import ALT as ALT5   # noqa: E402
from make_data_course3_pics6 import ALT as ALT6   # noqa: E402
from make_data_course3_pics7 import ALT as ALT7   # noqa: E402
from make_data_course3_pics8 import ALT as ALT8   # noqa: E402
from make_data_course3_pics9 import ALT as ALT9   # noqa: E402
from make_data_course3_pics10 import ALT as ALT10   # noqa: E402

os.environ["MPLBACKEND"] = "Agg"   # Section 6: charts as pictures, no windows

ROOT = Path(__file__).resolve().parent.parent
ALT = ALT1 | ALT2 | ALT3 | ALT4 | ALT5 | ALT6 | ALT7 | ALT8 | ALT9 | ALT10
DC3, DATA, MAX = ROOT / "content" / "data-course-3", ROOT / "files" / "data-course-3", 30
LONG = {"import matplotlib.pyplot as plt"}   # 31 characters, and it fits at 390 pixels (approved by Mark, 1 Jan 2027)


def img(name):
    return {"src": f"data-course-3/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def learn(title, text, cards=(), code=None, after=(), cheat=(), remember=(), image=None, stops=None):
    """stops: the example ends with this kind of error on purpose, such as "NameError" """
    s = two.learn(title, text, cards, code, after, cheat, remember)
    if image:
        s["image"] = img(image)
    return s | ({"_stops": stops} if stops else {})


def lines(code):
    return code.strip("\n").split("\n")


def py(label, test, fail):
    """A check: test is a Python expression that is true after every cell has run (_out: printed text, _last: the value on the last line, _charts: the Matplotlib figures, in order)"""
    return {"type": "py", "label": plain(label), "test": test, "fail": inline(fail)}


def has(label, pattern, fail):
    return {"type": "code_has", "label": plain(label), "pattern": pattern, "fail": inline(fail)}


RUNS = {"type": "runs", "label": "Every cell runs without an error", "fail": "Read the yellow box under the cell. It says what went wrong."}


def task(title, text, start, answer, hint, *checks, project=False, wrong=()):
    """wrong: answers that must NOT pass (likely mistakes), tested by finish()"""
    s = {"type": "code", "title": plain(title), "html": rich(text), "starter": lines(start), "hint": plain(hint), "checks": [*checks, RUNS], "solution": lines(answer), "_wrong": list(wrong)}
    return s | ({"project": True} if project else {})


def lesson(slug, title, summary, *steps, db=None):
    return {"id": slug, "title": title, "summary": summary, "steps": list(steps)} | ({"db": db} if db else {})


def concept(slug, les, title, intro, cards, steps, pictures, example, mistakes, remember, *practice, db=None):
    """One part of the notes page. example: (title, intro, code, [explain]), mistakes: (wrong, why, right), practice: (level, title, text, starter, answer, [explain])"""
    return {"id": slug, "lesson": les, "title": title, "intro": rich(intro), "terms": [{"term": t["word"], "say": t["say"]} for t in cards], "steps": [inline(s) for s in steps],
            "images": [{"src": f"data-course-3/{n}.svg", "alt": ALT[n]} for n in pictures],
            "example": {"title": example[0], "intro": rich(example[1]), "code": lines(example[2]), "explain": [inline(e) for e in example[3]]},
            "mistakes": [{"wrong": w, "why": inline(y), "right": r} for w, y, r in mistakes], "remember": [inline(r) for r in remember],
            "practice": [{"level": p[0], "title": p[1], "task": rich(p[2]), "starter": lines(p[3]), "solution": lines(p[4]), "explain": "<ul>" + "".join(f"<li>{inline(e)}</li>" for e in p[5]) + "</ul>"} for p in practice]} | ({"db": db} if db else {})


# ---------- Running the code, as js/data-worker.js does ----------

def cells(code):   # the same as split() in js/data-cells.js
    out, now = [], None
    for line in code:
        if re.fullmatch(r"# Cell \d+\s*", line):
            now = []
            out.append(now)
        else:
            if now is None:
                now = []
                out.append(now)
            now.append(line)
    return ["\n".join(c).strip("\n") for c in out]


def collect(charts):
    """Takes the open figures, as draw() in js/data-worker.js. A copy: what a later cell does to a finished chart does not count"""
    plt = sys.modules.get("matplotlib.pyplot")
    figs = [f for f in map(plt.figure, plt.get_fignums()) if f.axes] if plt else []
    if plt:
        plt.close("all")
        plt.show = lambda *a, **k: collect(charts)
    charts += [pickle.loads(pickle.dumps(f)) for f in figs]


def fresh(db):
    """The learner's folder (the current folder) as js/data-worker.js makes it: only the files of db, with their folders. Code can save files, so every run starts with a new copy"""
    for f in Path(".").iterdir():
        shutil.rmtree(f) if f.is_dir() else f.unlink()
    for name in db.split() if db else [f.name for f in DATA.iterdir() if f.is_file()]:
        out = Path(name.removesuffix(".gz"))
        out.parent.mkdir(exist_ok=True)
        if name not in FILES:
            b = (DATA / name).read_bytes()
            FILES[name] = gzip.decompress(b) if name.endswith(".gz") else b
        out.write_bytes(FILES[name])


FILES, FOLDER = {}, [None]   # the files, unzipped, and the db of the lesson that is tested now


def run(code):
    """(variables with _out, _last and _charts, None) or (None, the kind of error)"""
    fresh(FOLDER[0])
    ns, last, out, charts = {"__name__": "__main__"}, None, io.StringIO(), []
    if any("matplotlib" in line for line in code):
        import matplotlib.pyplot   # noqa: F401
        collect([])
        collect(charts)
    with contextlib.redirect_stdout(out):
        for cell in cells(code):
            try:
                tree = ast.parse(cell)
                tail = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) and not cell.rstrip().endswith(";") else None
                exec(compile(tree, "cell", "exec"), ns)
                last = eval(compile(ast.Expression(tail.value), "cell", "eval"), ns) if tail else None
                collect(charts)
            except Exception as e:
                return None, next(c.__name__ for c in type(e).__mro__ if c.__module__ == "builtins")
    return ns | {"_out": out.getvalue(), "_last": last, "_charts": charts}, None


def passes(checks, code):
    ns, err = run(code)
    if err:
        return False
    bare = re.sub(r'("[^"\n]*")|#[^\n]*', lambda m: m[1] or "", "\n".join(code))
    for c in checks:
        try:
            if c["type"] == "py" and not bool(eval(c["test"], ns)) or c["type"] == "code_has" and not re.search(c["pattern"], bare, re.M):
                return False
        except Exception:
            return False
    return True


def finish(n, lessons, notes):
    """Tests everything, then writes section-N.json and notes-N.json. --show prints what each piece of code gives"""
    bad, show = 0, "--show" in sys.argv
    here = tempfile.TemporaryDirectory()
    os.chdir(here.name)

    def say(*a):
        nonlocal bad
        bad += 1
        print("BAD", *a)

    def look(where, code, stops=None, fill=False):   # [[ ]] marks a gap in a fill step. In other code it chooses columns
        code = [x.replace("[[", "").replace("]]", "") for x in code] if fill else code
        for line in code:
            if len(line) > MAX and line not in LONG:
                say("long line", len(line), where, repr(line))
        ns, err = run(code)
        if err != stops:
            say("gives", err, "not", stops, where)
        if show:
            print(where, "|", " / ".join(code), "\n    ->", err or repr(ns["_last"])[:300], "| OUT", ns and ns["_out"], "| CHARTS", ns and len(ns["_charts"]))
    for les in lessons:
        FOLDER[0] = les.get("db")
        for st in les["steps"]:
            where, stops, wrong = (les["id"], st.get("title") or st.get("ask")), st.pop("_stops", None), st.pop("_wrong", [])
            if st.get("html", "").count("<!--term-->") != len(st.get("terms", [])):
                say("term markers", where)
            if st["type"] == "code":
                look(where, st["solution"])
                if not passes(st["checks"], st["solution"]):
                    say("solution fails", where)
                for w in [st["starter"], *map(lines, wrong)]:
                    if passes(st["checks"], w):
                        say("wrong answer passes", where, w)
                for line in st["starter"]:
                    if len(line) > MAX and line not in LONG:
                        say("long line", where, repr(line))
            elif st.get("code"):
                look(where, st["code"], stops, st["type"] == "fill")
            for c in st.get("cheat", []):
                if len(c["code"]) > MAX:
                    say("long cheat", where, c["code"])
    for c in notes["concepts"]:
        FOLDER[0] = c.get("db")
        look(("notes", c["id"]), c["example"]["code"])
        for t in c["practice"]:
            look(("notes", c["id"], t["title"]), t["solution"])
        for m in c["mistakes"]:
            if any(len(x) > MAX for x in (m["wrong"] + "\n" + m["right"]).split("\n")):
                say("long mistake line", c["id"], m["wrong"])
    if bad:
        sys.exit(f"{bad} problems: nothing written")
    for name, data in ((f"section-{n}.json", {"lessons": lessons}), (f"notes-{n}.json", notes)):
        (DC3 / name).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("lessons", len(lessons), "steps", [len(x["steps"]) for x in lessons], "cards", sum(len(s.get("terms", [])) for x in lessons for s in x["steps"]), "notes tasks", sum(len(c["practice"]) for c in notes["concepts"]))
