"""Shared helpers for Data Analysis Intermediate (content/data-course-2/). Each scripts/make_data_course2_section<N>.py holds the words and tasks of one
section and its notes. Code lines stay at 30 characters or fewer (phone width). F(query) puts a number from the real database into a text, so the texts are always true."""
import gzip
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import MAX, L, same, uses, rows, RUNS   # noqa: E402,F401
from make_sql_section2 import cols   # noqa: E402,F401

ROOT = Path(__file__).resolve().parent.parent
DC2 = ROOT / "content" / "data-course-2"
DB = sqlite3.connect(":memory:")
DB.deserialize(gzip.decompress((ROOT / "files" / "data-course-2" / "bikes.db.gz").read_bytes()))


def F(query, places=None):
    """The first value a query gives, written for a text: 21,842 or, with places, 29.8"""
    v = DB.execute(query).fetchone()[0]
    return v if isinstance(v, str) else f"{v:,.{places}f}" if places is not None else f"{v:,}"


def img(name, alt):
    return {"src": f"data-course-2/{name}.svg", "alt": alt, "width": 640, "height": 480}


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    """A practice task on the notes page. broken: the starter must stop with an error"""
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": ul(*explain), "_broken": broken}


def run(sql):
    """(columns, rows) of the last result, or an error text"""
    try:
        last = None
        for part in re.sub(r"--[^\n]*", "", sql).split(";"):
            if part.strip():
                cur = DB.execute(part)
                last = ([d[0] for d in cur.description], cur.fetchall())
        return last, None
    except sqlite3.Error as e:
        return None, str(e)


def passes(checks, sql, solution):
    """Marked like js/sql-run.js: True if every check passes"""
    (mine, err), (goal, _) = run(sql), run(solution)
    if err or not mine:
        return False
    plain = re.sub(r"'[^']*'", "''", re.sub(r"--[^\n]*", "", sql))
    for c in checks:
        if c["type"] == "uses" and not any(len(re.findall(r"(?<!\w)" + r"\s+".join(map(re.escape, w.split())) + r"(?!\w)", plain, re.I)) >= c.get("min", 1) for w in c.get("any", [c.get("word")])):
            return False
        if c["type"] == "columns_are" and [x.lower() for x in mine[0]] != [x.lower() for x in c["columns"]]:
            return False
        if c["type"] == "row_count" and len(mine[1]) != c["is"]:
            return False
        if c["type"] == "result_equals":
            key = (lambda x: x) if c.get("order") else (lambda x: sorted(x, key=repr))
            if key(mine[1]) != key(goal[1]):
                return False
    return True


def finish(n, lessons, notes):
    """Tests every example, task and practice task on the real database, then writes section-N.json and notes-N.json"""
    bad = 0

    def say(*a):
        nonlocal bad
        bad += 1
        print("BAD", *a)

    def short(where, lines):
        for line in lines or []:
            if len(line.replace("[[", "").replace("]]", "")) > MAX:
                say("long line", where, repr(line))
    for les in lessons:
        for st in les["steps"]:
            where = (les["id"], st.get("title") or st.get("ask"))
            for key in ("code", "starter", "solution"):
                short(where, st.get(key))
            if st.get("html", "").count("<!--term-->") != len(st.get("terms", [])):
                say("term markers", where)
            if st["type"] == "code":
                sol = "\n".join(st["solution"])
                if not passes(st["checks"], sol, sol):
                    say("solution fails", where, run(sol)[1])
                if passes(st["checks"], "\n".join(st["starter"]), sol):
                    say("starter passes", where)
            elif st.get("code") and not st.get("broken"):
                got, err = run("\n".join(st["code"]).replace("[[", "").replace("]]", ""))
                if err:
                    say("example stops", where, err)
                else:
                    print("  ", les["id"], "|", " ".join(st["code"]), "->", len(got[1]), got[1][:3])
            st.pop("broken", None)
    for c in notes["concepts"]:
        for t in c["practice"]:
            short((c["id"], t["title"]), t["starter"] + t["solution"])
            got, err = run("\n".join(t["solution"]))
            if err:
                say("notes solution stops", c["id"], t["title"], err)
            else:
                print("   notes", c["id"], "|", t["title"], "->", len(got[1]), got[1][:3])
            if t.pop("_broken") and not run("\n".join(t["starter"]))[1]:
                say("broken starter runs", c["id"], t["title"])
        short(c["id"], c["example"]["code"] + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"] if "SELECT" in m["wrong"]).split("\n"))
        if run("\n".join(c["example"]["code"]))[1]:
            say("notes example stops", c["id"])
    if bad:
        sys.exit(f"{bad} problems: nothing written")
    for name, data in ((f"section-{n}.json", {"lessons": lessons}), (f"notes-{n}.json", notes)):
        (DC2 / name).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("lessons", len(lessons), "steps", sum(len(x["steps"]) for x in lessons), "cards", sum(len(s.get("terms", [])) for x in lessons for s in x["steps"]), "notes tasks", sum(len(c["practice"]) for c in notes["concepts"]))
