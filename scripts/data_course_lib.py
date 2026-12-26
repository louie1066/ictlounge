"""Shared helpers for Data Analysis Basic (content/data-course/). Each scripts/make_data_course_section<N>.py holds the words, tasks and checks of one section;
this file turns them into section-N.json and notes-N.json. Never edit the JSON by hand.

Short text marks used in the scripts: **bold**, lines that start with "- " (bullets) or "1. " (numbers), {T} for the next key word card.
Test the tasks with: node scripts/test_excel_tasks.js data-course"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DC = ROOT / "content" / "data-course"
_pos = [0]
ORDER = (1, 3, 0, 2, 1, 0, 3, 2, 0, 1, 2, 3)   # where the right answer goes, in turn, so that the letters stay balanced


def H(text):
    """Text with the short marks -> HTML."""
    out, kind = [], ""
    for line in text.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        m = re.match(r"(- |\d+\. )(.*)", line)
        k = "" if not m else "ul" if m.group(1) == "- " else "ol"
        if k != kind:
            out += [f"</{kind}>"] if kind else []
            out += [f"<{k}>"] if k else []
            kind = k
        out.append(f"<li>{m.group(2)}</li>" if k else line if line.startswith("{T}") else f"<p>{line}</p>")
    out += [f"</{kind}>"] if kind else []
    return bold("".join(out)).replace("{T}", "<!--term-->")


def bold(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)


class Section:
    def __init__(self, number, title, summary, terms, remember):
        self.n, self.title, self.summary, self.T, self.REM = number, title, summary, terms, remember
        self.lessons, self.notes, self.used = [], [], []
        _pos[0] = number * 5

    def term(self, word):
        say, eg, *mark = self.T[word]
        self.used.append(word)
        return {"word": word, "say": say, "eg": eg} | ({"mark": mark[0]} if mark else {})

    def lesson(self, id_, title, summary, *steps):
        for st in steps:
            if "terms" in st:
                assert st["html"].count("<!--term-->") == len(st["terms"]), (id_, st["title"], "one {T} for each card")
                st["terms"] = [self.term(w) for w in st["terms"]]
            if st.get("image") is None:
                st.pop("image", None)
            if isinstance(st.get("remember"), int):
                st["remember"] = self.REM[st["remember"]]
        self.lessons.append({"id": id_, "title": title, "summary": summary, "steps": list(steps)})

    def concept(self, lesson, title, intro, steps, example, mistakes, practice, excel=None):
        les = next(x for x in self.lessons if x["id"] == lesson)
        words = [t for st in les["steps"] for t in st.get("terms", [])]
        rem = [r for st in les["steps"] for r in st.get("remember", [])]
        self.notes.append({
            "id": lesson, "lesson": lesson, "title": title, "intro": H(intro),
            "terms": [{"term": t["word"]} | {k: v for k, v in t.items() if k != "word"} for t in words], "steps": [bold(s) for s in steps],
            "images": [st["image"] for st in les["steps"] if "image" in st], "excel": excel or next((st["excel"] for st in les["steps"] if "excel" in st), None),
            "example": {"title": example[0], "intro": H(example[1]), "sheet": example[2], "explain": [bold(x) for x in example[3]]},
            "mistakes": [{"wrong": a, "why": b, "right": c} for a, b, c in mistakes],
            "practice": [{"level": p[0], "title": p[1], "task": H(p[2]), "starter": p[3], "solution": solved(p[3], p[4]), "explain": H(p[5])} for p in practice],
            "remember": rem})

    def write(self, notes_summary):
        assert sorted(self.used) == sorted(self.T), ("cards not used once", set(self.T) ^ set(self.used), [w for w in self.used if self.used.count(w) > 1])
        DC.mkdir(parents=True, exist_ok=True)
        dump(DC / f"section-{self.n}.json", {"lessons": self.lessons})
        for c in self.notes:
            if c["excel"] is None:
                del c["excel"]
        dump(DC / f"notes-{self.n}.json", {"title": f"Section {self.n} Notes: {self.title}", "summary": notes_summary, "concepts": self.notes})
        print("section", self.n, len(self.lessons), "lessons,", sum(len(x["steps"]) for x in self.lessons), "steps,", sum(s["type"] == "code" for x in self.lessons for s in x["steps"]), "tasks,", len(self.T), "cards")


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- steps ----------
def learn(title, text, terms=None, sheet=None, img=None, excel=None, remember=None, cheat=None, after=None, practice=False):
    s = {"type": "learn", "title": title, "html": H(text)}
    if terms:
        s["terms"] = terms
    if img:
        s["image"] = pic(*img)
    if sheet:
        s["sheet"] = sheet
    if after:
        s["after"] = H(after)
    if excel:
        s["excel"] = excel
    if remember:
        s["remember"] = remember
    if cheat:
        s["cheat"] = [{"code": a, "say": b} for a, b in cheat]
    if practice:
        s["practice"] = True
    return s


def pic(name, alt, w=640, h=480):
    return {"src": f"data-course/{name}.svg", "alt": alt, "width": w, "height": h}


def quiz(ask, options, explain, sheet=None, title=None, remember=None):
    s = {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain}
    if sorted(options) != ["False", "True"]:
        s["pos"] = ORDER[_pos[0] % len(ORDER)]
        _pos[0] += 1
    if sheet:
        s["sheet"] = sheet
    if title:
        s["title"] = title
    if remember:
        s["remember"] = remember
    return s


def predict(ask, options, explain, sheet):
    return quiz(ask, options, explain, sheet, "Predict the result")


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def task(title, text, sheet, checks, solution, hint, project=False):
    s = {"type": "code", "title": title, "html": H(text), "sheet": sheet, "hint": hint, "checks": checks, "solution": solution}
    if project:
        s["project"] = True
    return s


# ---------- sheets ----------
def table(head, rows, at=1):
    out = {}
    for r, line in enumerate([head] + rows, at):
        for c, v in enumerate(line):
            if v not in ("", None):
                out[f"{chr(65 + c)}{r}"] = str(v)
    return out


def sheet(cells, cols, rows, head=1, widths=None, **kw):
    """head: the row with the bold headings (0: none). adv: [...] for the parts in js/excel-advanced.js."""
    s = {"cells": {k: str(v) for k, v in cells.items()}, "cols": cols, "rows": rows}
    b = [k for k in s["cells"] if head and re.fullmatch(rf"[A-Z]{head}", k)] + kw.pop("bold", [])
    if b:
        if kw.get("adv") is None:
            s["fmt"] = {k: {"b": True} for k in b}
        else:
            s["bold"] = b
    if "fmt" in kw:
        s["fmt"] = {**s.get("fmt", {}), **kw.pop("fmt")}
    if widths:
        s["widths"] = dict(zip("ABCDEFGHIJ", widths)) if isinstance(widths, (list, tuple)) else widths
    s.update({k: v for k, v in kw.items() if v is not None})
    return s


# ---------- checks ----------
def chk(kind, cell, label, fail, /, **kw):
    kw = {("is" if k == "is_" else k): v for k, v in kw.items()}
    return {"type": kind, "cell": cell, "label": label, "fail": fail, **kw}


def val(cell, n, label=None, formula=True, tol=None):
    return chk("value", cell, label or f"{cell} shows {n}", f"{cell} should show {n}. It shows {{got}}." + (" Use a formula." if formula else ""), is_=n, **({"formula": True} if formula else {}), **({"tol": tol} if tol else {}))


def fn(cell, name):
    return chk("uses_function", cell, f"{cell} uses {name}", f"Use the {name} function in {cell}.", name=name)


def refs(cell, allow=None):
    return chk("uses_refs", cell, f"{cell} uses cells, not typed numbers", f"Use cell references in {cell}, not typed numbers.", **({"allow": allow} if allow else {}))


def txt(cell, word, label=None):
    if word == "":
        return chk("text", cell, label or f"{cell} is empty", f"{cell} should be empty. It has {{got}}.", is_=word)
    return chk("text", cell, label or f"{cell} says {word}", f"{cell} should say {word}. It has {{got}}.", is_=word)


def sorted_(cell, by, order, label):
    return chk("sorted", cell, label, "The rows are not in the right order yet. Now {got}.", by=by, order=order)


def filtered(cell, label, where=None):
    return chk("filtered", cell, label, "The filter is not right yet. Now {got}.", **({"where": where} if where is not None else {}))


def values(cell, rows, label, formula=False, exact=False):
    return chk("values", cell, label, "{got}.", is_=rows, **({"formula": True} if formula else {}), **({"exact": True} if exact else {}))


def pfields(rows=None, cols=None, flt=None, label=None, table_=None):
    is_ = {k: v for k, v in (("rows", rows), ("cols", cols), ("flt", flt)) if v is not None}
    return chk("pivot_fields", "A1", label, "{got}.", is_=is_, **({"table": table_} if table_ else {}))


def pvals(names, label, table_=None):
    return chk("pivot_values", "A1", label, "{got}.", is_=names, **({"table": table_} if table_ else {}))


def pcell(at, val_, n, label, table_=None):
    return chk("pivot_cell", "A1", label, "{got}.", at=at, val=val_, is_=n, **({"table": table_} if table_ else {}))


def expert(label, **kw):
    return chk("expert_chart", "A1", label, "{got}.", **kw)


def chart(label, **kw):
    return chk("chart", "A1", label, "The chart is not right yet: {got}.", **kw)


# ---------- the page engine works out the notes' solutions ----------
_SOLVE = """
const path = require("path"), R = process.argv[1] + "/js/";
globalThis.ExcelPivotPlus = require(R + "excel-pivot-plus.js"); globalThis.ExcelPivotDash = require(R + "excel-pivot-dash.js");
globalThis.ExcelExpertCharts = require(R + "excel-expert-charts.js"); globalThis.ExcelDataFns = require(R + "data-sheet.js");
globalThis.ExcelAdvanced = require(R + "excel-advanced.js"); const X = require(R + "excel-course.js");
const [sheet, lines] = JSON.parse(require("fs").readFileSync(0, "utf8")), n = X.normSheet(sheet);
const s = { cells: Object.assign({}, n.cells), fmts: X.startFmts(sheet), flt: X.startFilter(sheet), chart: X.startChart(sheet), cf: n.cf, dv: n.dv, names: n.named, pg: X.startPage(sheet) };
for (const line of lines) {
  const d = X.parseDataOps(line), f = X.parseFormatOps(line), m = /^\\s*([A-Z]{1,3}\\d+)\\s*:\\s?(.*)$/.exec(line);
  if (d.length) { if (d.some((x) => !x)) { throw new Error("not read: " + line); } X.applyDataOps(s, d); }
  else if (f.length) { X.applyFormatOps(s.fmts, f); }
  else if (m) { if (m[2] === "") { delete s.cells[m[1]]; } else { s.cells[m[1]] = m[2]; } } else { throw new Error("not read: " + line); }
}
console.log(JSON.stringify({ cells: s.cells, fmt: s.fmts, filter: s.flt, chart: s.chart, cf: s.cf }));
"""


def solved(start, lines):
    """The finished sheet of a notes task, worked out by the page engine. A sheet with "adv" keeps its lines as text under a locked copy ("state" "then")."""
    if start.get("adv"):
        adv = [x for x in lines if not re.match(r"[A-Z]{1,2}\d+:", x)]
        out = {**start, "cells": {**start["cells"], **{x.split(":", 1)[0]: x.split(":", 1)[1].strip() for x in lines if x not in adv}}}
        if any(re.match(r"(Histogram|Scatter|Bins|Trendline|The )", x) for x in adv):
            out["state"] = {"expchart": adv}
        elif adv:
            r = subprocess.run(["node", "-e", _PIVOT, str(ROOT)], input=json.dumps([start, adv]), capture_output=True, text=True)
            assert r.returncode == 0, r.stderr[-900:]
            got = json.loads(r.stdout)
            out["cells"] = got["cells"]
            if got["pv"]:
                old = (start.get("state") or {}).get("pivot", {})
                pv = got["pv"] | {"then": old.get("then", []) + [x for x in got["pv"]["then"] if not x.startswith("Pivot source")]}
                if old.get("values") and not any(x.startswith("Pivot values") for x in adv):
                    pv["values"] = old["values"]
                out["state"] = {"pivot": pv}
        return out
    r = subprocess.run(["node", "-e", _SOLVE, str(ROOT)], input=json.dumps([start, lines]), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-900:]
    got = json.loads(r.stdout)
    out = {k: v for k, v in start.items() if k not in ("cells", "fmt", "filter", "chart", "cf", "target")} | {"cells": got["cells"]}
    for k in ("fmt", "filter", "chart", "cf"):
        if got[k]:
            out[k] = got[k]
    return out


_PIVOT = """
const R = process.argv[1] + "/js/";
globalThis.ExcelPivotPlus = require(R + "excel-pivot-plus.js"); globalThis.ExcelPivotDash = require(R + "excel-pivot-dash.js");
globalThis.ExcelExpertCharts = require(R + "excel-expert-charts.js"); globalThis.ExcelDataFns = require(R + "data-sheet.js");
const A = globalThis.ExcelAdvanced = require(R + "excel-advanced.js"); require(R + "excel-course.js");
const [sheet, lines] = JSON.parse(require("fs").readFileSync(0, "utf8")), d = A.solve(sheet, lines), s = d.sheets[0], P = s.pv;
console.log(JSON.stringify({ cells: s.cells, pv: P && { from: P.src, rows: P.rows, cols: P.cols, filters: P.flt, then: lines.filter((x) => !/^Pivot (table from|rows|columns|filters):?/.test(x) && !/^[A-Z]+\\d+:/.test(x)) } }));
"""
