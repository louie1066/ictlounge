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


def run(sql, name="bikes"):
    """(columns, rows) of the last result, or an error text"""
    db = open_db(name)
    try:
        last = None
        for part in re.sub(r"--[^\n]*", "", sql).split(";"):
            if part.strip():
                cur = db.execute(part)
                if cur.description:   # INSERT and CREATE give no result table
                    last = ([d[0] for d in cur.description], cur.fetchall())
        return last, None
    except sqlite3.Error as e:
        return None, str(e)


def passes(checks, sql, solution, name="bikes"):
    """Marked like js/sql-run.js: True if every check passes"""
    (mine, err), (goal, _) = run(sql, name), run(solution, name)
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
    bad, show = 0, "--show" in sys.argv   # --show prints what every query gives

    def say(*a):
        nonlocal bad
        bad += 1
        print("BAD", *a)

    def short(where, lines):
        for line in lines or []:
            if len(line.replace("[[", "").replace("]]", "")) > MAX:
                say("long line", where, repr(line))
    for les in lessons:
        name = les.get("db", "bikes")
        for st in les["steps"]:
            where = (les["id"], st.get("title") or st.get("ask"))
            for key in ("code", "starter", "solution"):
                short(where, st.get(key))
            if st.get("html", "").count("<!--term-->") != len(st.get("terms", [])):
                say("term markers", where)
            if st["type"] == "code":
                sol = "\n".join(st["solution"])
                if not passes(st["checks"], sol, sol, name):
                    say("solution fails", where, run(sol, name)[1])
                if passes(st["checks"], "\n".join(st["starter"]), sol, name):
                    say("starter passes", where)
            elif st.get("code") and not st.get("broken"):
                got, err = run("\n".join(st["code"]).replace("[[", "").replace("]]", ""), name)
                if err:
                    say("example stops", where, err)
                elif show:
                    print("  ", les["id"], "|", " ".join(st["code"]), "->", got and len(got[1]), got and got[1][:5])
            st.pop("broken", None)
    for c in notes["concepts"]:
        name = c.get("db", "bikes")
        for t in c["practice"]:
            short((c["id"], t["title"]), t["starter"] + t["solution"])
            got, err = run("\n".join(t["solution"]), name)
            if err:
                say("notes solution stops", c["id"], t["title"], err)
            elif show:
                print("   notes", c["id"], "|", t["title"], "->", got and len(got[1]), got and got[1][:5])
            if t.pop("_broken") and not run("\n".join(t["starter"]), name)[1]:
                say("broken starter runs", c["id"], t["title"])
        short(c["id"], c["example"]["code"] + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"] if "SELECT" in m["wrong"]).split("\n"))
        if run("\n".join(c["example"]["code"]), name)[1]:
            say("notes example stops", c["id"])
    if bad:
        sys.exit(f"{bad} problems: nothing written")
    for name, data in ((f"section-{n}.json", {"lessons": lessons}), (f"notes-{n}.json", notes)):
        (DC2 / name).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("lessons", len(lessons), "steps", sum(len(x["steps"]) for x in lessons), "cards", sum(len(s.get("terms", [])) for x in lessons for s in x["steps"]), "notes tasks", sum(len(c["practice"]) for c in notes["concepts"]))


# ---------- Short ways to write a lesson (Sections 2 to 10) ----------
# rich(text): one paragraph for each line, "- " starts a list item, "1. " a numbered one, a line "@" is the place of the next key word card. `code`, **bold**, *stress*, [words](link).
# {{SELECT ...}} or {{SELECT ...|1}} puts a real number from the section's database into any text (1 = decimal places).
FILES = {"bikes": ROOT / "files" / "data-course-2" / "bikes.db.gz", "bikes-messy": ROOT / "files" / "sql-course" / "bikes-messy.db", "bikes-etl": ROOT / "files" / "sql-course" / "bikes-etl.db",
         "bikes-survey": ROOT / "files" / "sql-course" / "bikes-survey.db"}
SECTION = {"db": "bikes"}   # the database of the lesson that is being written (set with use_db)


def open_db(name):
    """The bikes database is read only, so one copy is enough. The small ones are opened fresh each time, as Submit does on the page"""
    if name == "bikes":
        return DB
    db = sqlite3.connect(":memory:")
    db.deserialize(FILES[name].read_bytes())
    return db


def use_db(name):
    SECTION["db"] = name


def fill_in(s):
    def value(m):
        q, _, places = m.group(1).partition("|")
        v = open_db(SECTION["db"]).execute(q).fetchone()[0]
        return v if isinstance(v, str) else f"{v:,.{int(places)}f}" if places else f"{v:,}"
    return re.sub(r"\{\{(.+?)\}\}", value, s, flags=re.S)


def inline(s):
    s = fill_in(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*(/])\*(?=\S)([^*<]+?)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)


def plain(s):
    return fill_in(s).replace("`", "")


def rich(s, cards=0):
    out, items, tag = [], [], ""

    def close():
        if items:
            out.append(f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>")
            items.clear()
    for line in fill_in(s).strip().split("\n"):
        line = line.strip()
        kind = "ul" if line.startswith("- ") else "ol" if re.match(r"\d\. ", line) else ""
        if kind != tag:
            close()
        tag = kind
        if kind:
            items.append(inline(line[2 if kind == "ul" else 3:]))
        elif line == "@":
            out.append("<!--term-->")
        elif line:
            out.append(f"<p>{inline(line)}</p>")
    close()
    html = "".join(out)
    return html + "<!--term-->" * (cards - html.count("<!--term-->"))


def sql(s):
    return s.strip("\n").split("\n")


def card(word, say, eg, mark=None):
    if (mark or eg) not in eg:
        sys.exit(f"card {word}: {mark} is not in {eg}")
    return {"word": word, "say": inline(say), "eg": eg, "mark": mark or eg}


def learn(title, text, cards=(), code=None, after=(), cheat=(), remember=(), image=None, demo=None):
    s = {"type": "learn", "title": title, "html": rich(text, len(cards))}
    if cards:
        s["terms"] = list(cards)
    if image:
        s["image"] = img(*image)
    if code:
        s["code"] = sql(code)
    if after:
        s["after"] = ul(*map(inline, after))
    if cheat:
        s["cheat"] = [{"code": c, "say": plain(t)} for c, t in cheat]
    if demo:
        s["demo"] = demo
    if remember:
        s["remember"] = [inline(r) for r in remember]
    return s


def quiz(ask, right, *wrong, why, code=None, project=False):
    s = {"type": "quiz", "ask": plain(ask), "options": [plain(o) for o in (right, *wrong)], "answer": 0, "explain": plain(why)}
    if code:
        s |= {"predict": True, "code": sql(code)}
    return s | ({"project": True} if project else {})


def tf(ask, true, why):
    return quiz("True or false? " + ask, *(("True", "False") if true else ("False", "True")), why=why) | ({} if true else {"options": ["True", "False"], "answer": 1})


def gaps(ask, code, extra, why):
    return {"type": "fill", "ask": plain(ask), "code": sql(code), "extra": list(extra), "explain": plain(why)}


def query(title, text, start, answer, hint, shows, tip, order=False, columns=None, needs=(), project=False, more=()):
    """A task. shows: what Submit looks for, tip: what to do if it is not there, needs: words the query must use, columns: the exact column names"""
    checks = [cols(columns)] if columns else []
    checks += [same(plain(shows), inline(tip), order=order), *more]
    checks += [uses(w, f"Uses {w}", f"Use <code>{w}</code> in your query.") for w in needs]
    s = {"type": "code", "title": plain(title), "html": rich(text), "starter": sql(start), "hint": plain(hint), "checks": checks + [RUNS], "solution": sql(answer)}
    return s | ({"project": True} if project else {})


def lesson(slug, title, summary, *steps):
    d = {"id": slug, "title": title, "summary": summary, "steps": list(steps)}
    return d | ({"db": SECTION["db"]} if SECTION["db"] != "bikes" else {})


def view_has(name, columns):
    return {"type": "view_has", "view": name, "columns": columns, "label": f"{name} is a view with the right columns", "fail": f"Make the view <code>{name}</code> with these columns: <code>{', '.join(columns)}</code>."}


def table_state(q, label, fail):
    return {"type": "table_state", "query": q, "label": label, "fail": inline(fail)}


def concept(slug, les, title, intro, cards, steps, pictures, example, mistakes, remember, *practice):
    """One part of the notes page. example: (title, intro, code, [explain]), mistakes: (wrong, why, right), practice: (level, title, text, starter, answer, [explain], broken)"""
    c = {"id": slug, "lesson": les, "title": title, "intro": rich(intro), "terms": [{"term": t["word"], "say": t["say"]} for t in cards], "steps": [inline(s) for s in steps],
         "images": [{"src": f"data-course-2/{n}.svg", "alt": a} for n, a in pictures],
         "example": {"title": example[0], "intro": rich(example[1]), "code": sql(example[2]), "explain": [inline(e) for e in example[3]]},
         "mistakes": [{"wrong": w.strip("\n"), "why": inline(y), "right": r.strip("\n")} for w, y, r in mistakes], "remember": [inline(r) for r in remember],
         "practice": [task(p[0], p[1], rich(p[2]), sql(p[3]), sql(p[4]), [inline(e) for e in p[5]], broken=len(p) > 6) for p in practice]}
    return c | ({"db": SECTION["db"]} if SECTION["db"] != "bikes" else {})
