"""Shared by the scripts that build Access Intermediate (scripts/make_access_igcse_section2.py to section9.py): step helpers, checks, the database of
Harbour Lane Instrument Hire, the diagrams, and write(), which makes section-N.json, notes-N.json and the source files.
Each section script has T (key word cards), REM (Remember sentences), lessons() and N (the notes)."""
import csv
import io
import json
from pathlib import Path

from make_html_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, RED, arrow, box, svg, text

ROOT = Path(__file__).resolve().parent.parent
PC = ROOT / "content" / "access-igcse"
FILES = ROOT / "files" / "access-igcse"
IMG = ROOT / "images" / "access-igcse"
AC, PALE = "#a4373a", "#f6dfe0"


# ---------- steps ----------
class Words:
    """The key word cards of one section: learn() puts them in a step and in the cheat sheet."""

    def __init__(self, terms, rem):
        self.t, self.rem = terms, rem

    def learn(self, title, html, words=(), rem=None, **kw):
        step = {"type": "learn", "title": title, "html": html}
        if words:
            step["terms"] = [{"word": w, "say": self.t[w]} for w in words]
            step["cheat"] = [{"code": w, "say": self.t[w].rstrip(".")} for w in words]
        if rem is not None:
            step["remember"] = [self.rem[rem - 1]] if isinstance(self.rem[rem - 1], str) else self.rem[rem - 1]
        step.update({k: v for k, v in kw.items() if v is not None})
        return step


def quiz(ask, options, explain, pos, **kw):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": pos, **kw}


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def code(title, html, b, hint, checks, solution, **kw):
    return {"type": "code", "title": title, "html": html, "base": b, "hint": hint, "checks": checks, "solution": solution, **kw}


def lesson(i, title, summary, *steps, **kw):
    return {"id": i, "title": title, "summary": summary, **kw, "steps": list(steps)}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}


def ul(*items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def look(head, *rows):
    """A small table in the text of a lesson."""
    return ('<div class="acc-staticbox"><table class="acc-static"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def text_of(head, rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([head] + rows)
    return out.getvalue().rstrip("\n")


# ---------- the database of Harbour Lane Instrument Hire ----------
IF = [["InstrumentID", "text"], ["InstrumentName", "text"], ["Family", "text"], ["Weight_kg", "number", {"size": "Double"}], ["Daily_Price", "money"], ["Bought", "date"], ["Available", "yesno"]]
I = [["HL101", "Violin", "Strings", 0.5, 4.5, "2024-03-14", True], ["HL102", "Cello", "Strings", 3.2, 9, "2023-11-02", False], ["HL103", "Flute", "Woodwind", 0.4, 5.25, "2025-06-25", True], ["HL104", "Clarinet", "Woodwind", 0.8, 5, "2024-01-18", True],
     ["HL105", "Trumpet", "Brass", 1.3, 6, "2022-08-30", False], ["HL106", "Trombone", "Brass", 2.1, 6.5, "2025-05-07", True], ["HL107", "Snare drum", "Percussion", 4.6, 7.75, "2023-09-21", True], ["HL108", "Keyboard", "Keyboards", 5.4, 8.5, "2025-12-12", False],
     ["HL109", "Double bass", "Strings", 10.4, 12, "2023-02-03", True], ["HL110", "Saxophone", "Woodwind", 2.6, 7.25, "2024-10-09", True], ["HL111", "Tambourine", "Percussion", 0.6, 2.5, "2025-01-15", True], ["HL112", "Bass drum", "Percussion", 8.2, 9.5, "2022-05-19", False]]
CF = [["CustomerID", "text"], ["First_Name", "text"], ["Last_Name", "text"], ["Street", "text"], ["Town", "text"], ["Postcode", "text"], ["Member", "yesno"], ["Discount", "number", {"size": "Double"}]]
C = [["C01", "Asha", "Bell", "12 Quay Street", "Port Ellery", "ZE1 4AB", True, 0.1], ["C02", "Tom", "Reyes", "3 Mill Lane", "Saltmarsh", "ZS2 7QD", False, 0], ["C03", "Mei", "Lin", "45 Harbour Road", "Port Ellery", "ZE1 9TF", True, 0.15], ["C04", "Omar", "Said", "8 Church Walk", "Kittiwake Bay", "ZK5 2LP", False, 0],
     ["C05", "Ruth", "Cole", "27 Beacon Hill", "Saltmarsh", "ZS2 1WN", True, 0.1], ["C06", "Jan", "Novak", "6 Station Road", "Port Ellery", "ZE3 5HC", False, 0], ["C07", "Lena", "Ortiz", "19 Orchard Close", "Kittiwake Bay", "ZK5 8RU", True, 0.05], ["C08", "Sam", "Hart", "2 Lantern Court", "Saltmarsh", None, False, 0]]
HF = [["HireID", "text"], ["CustomerID", "text"], ["InstrumentID", "text"], ["Hire_Date", "date"], ["Collect_Time", "date"], ["Days", "number"], ["Returned", "yesno"]]
H = [["H301", "C03", "HL101", "2027-01-08", "09:30:00", 7, True], ["H302", "C01", "HL105", "2027-01-11", "10:15:00", 3, True], ["H303", "C06", "HL108", "2027-01-15", "14:00:00", 14, True], ["H304", "C02", "HL103", "2027-01-19", "11:45:00", 5, True],
     ["H305", "C05", "HL102", "2027-01-22", "16:20:00", 21, False], ["H306", "C03", "HL109", "2027-01-25", "09:00:00", 2, True], ["H307", "C04", "HL107", "2027-01-29", "13:10:00", 10, True], ["H308", "C01", "HL104", "2027-02-02", "15:30:00", 7, True],
     ["H309", "C07", "HL110", "2027-02-05", "10:40:00", 4, True], ["H310", "C05", "HL105", "2027-02-09", "12:00:00", 30, False], ["H311", "C08", "HL111", "2027-02-12", "09:50:00", 1, True], ["H312", "C03", "HL102", "2027-02-16", "14:45:00", 6, False], ["H313", "C06", "HL112", "2027-02-19", "11:20:00", 3, False], ["H314", "C02", "HL108", "2027-02-23", "16:00:00", 9, False]]
LINKS = [["Customers", "CustomerID", "Hires", "CustomerID", True], ["Instruments", "InstrumentID", "Hires", "InstrumentID", True]]


def table(name, fields, rows, change=None, **kw):
    """change: {field: settings} for the third part of a field."""
    f = [[x[0], x[1], {**(x[2] if len(x) > 2 else {}), **(change or {}).get(x[0], {})}] if len(x) > 2 or x[0] in (change or {}) else x for x in fields]
    return {"name": name, "fields": f, **({"key": fields[0][0]} if "key" not in kw else {}), **kw, "rows": rows}


def instruments(**kw):
    return table("Instruments", IF, I, **kw)


def customers(**kw):
    return table("Customers", CF, C, **kw)


def hires(**kw):
    return table("Hires", HF, H, **kw)


def base(*tables, **kw):
    return {"file": "harbour-lane", "tables": list(tables), **kw}


# ---------- diagrams ----------
def rect(x, y, w, h, fill="#ffffff", col=LINE, sw=2, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def grid(x, y, widths, rows, rh=34, size=18, fills=None, right=(), head="#e2e8f0"):
    out, fills = [], fills or {}
    for r, row in enumerate(rows):
        cx = x
        for c, w in enumerate(widths):
            out.append(rect(cx, y + r * rh, w, rh, fills.get((r, c), fills.get(r, head if r == 0 else "#ffffff")), "#64748b", 2))
            if c < len(row) and row[c]:
                side = c in right
                out.append(text(cx + w - 9 if side else cx + 9, y + r * rh + rh / 2 + size * 0.36, row[c], size=size, anchor="end" if side else "start", bold=r == 0))
            cx += w
    return out


ALT = {}


def picture(name, alt, parts, w=640, h=480):
    IMG.mkdir(parents=True, exist_ok=True)
    (IMG / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")
    ALT[name] = alt
    return {"src": f"access-igcse/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- files ----------
def write(n, title, summary, words, lessons, notes, sources=None, **more):
    """notes: (lesson id, title, intro, key words, steps, [(wrong, why, right)], picture or None) for each concept. sources: {file name: text}."""
    PC.mkdir(parents=True, exist_ok=True)
    FILES.mkdir(parents=True, exist_ok=True)
    (PC / f"section-{n}.json").write_text(json.dumps({"lessons": lessons, **more}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    used = [t["word"] for les in lessons for s in les["steps"] for t in s.get("terms", [])]
    assert sorted(used) == sorted(words.t), set(used) ^ set(words.t)
    for les in lessons:
        for s in les["steps"]:
            assert s.get("html", "").count("<!--term-->") in (0, len(s.get("terms", []))), s.get("title")
    concepts = []
    for k, (i, name, intro, terms, steps, wrong, pic) in enumerate(notes):
        assert i in [les["id"] for les in lessons], i
        concepts.append({"id": i, "lesson": i, "title": name, "intro": f"<p>{intro}</p>", "terms": [{"term": w, "say": words.t[w]} for w in terms], "steps": steps, "images": [pic] if pic else [],
                         "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in wrong], "practice": [], "remember": [words.rem[k]] if isinstance(words.rem[k], str) else words.rem[k]})
    (PC / f"notes-{n}.json").write_text(json.dumps({"title": f"Section {n} Notes: {title}", "summary": summary, "concepts": concepts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, body in (sources or {}).items():
        (FILES / name).write_text(body + "\n", encoding="utf-8")
    print(f"wrote section-{n}.json: {len(lessons)} lessons, {len(words.t)} key words")
