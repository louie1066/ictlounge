"""Makes the practice files and model answers of Word for A-Level IT in files/word-advanced/. Run: python3 scripts/make_word_advanced_practice.py 1
Give the section numbers, so files of older sections are not written again. Needs python-docx, openpyxl and node.
A model answer is made from the finished page of the exam task, with real Word fields (nested ones too). The finished letters are the result of the same merge as on the page.
A letter is not linked to its list: Word keeps the full path of a list, and that is different on every computer."""
import datetime
import json
import re
import subprocess
import sys
from urllib.parse import unquote

import make_word_igcse_practice as P
from make_word_igcse_practice import Cm, Pt, RGBColor, element, font, qn, words   # noqa: F401
import word_advanced_docx as X
from openpyxl import Workbook
from openpyxl.styles import Font

ROOT = P.ROOT
OUT = P.OUT = ROOT / "files" / "word-advanced"
OUT.mkdir(parents=True, exist_ok=True)
CONTENT = ROOT / "content" / "word-advanced"
JS = 'const M=require("./js/word-igcse.js");require("./js/word-advanced.js");const W=require("./js/word-course.js"),d=JSON.parse(require("fs").readFileSync(0));'


def node(script, data):
    return json.loads(subprocess.run(["node", "-e", JS + script], input=json.dumps(data), text=True, capture_output=True, check=True, cwd=ROOT).stdout)


def read(page):
    return node('const p=W.startParas(d);console.log(JSON.stringify({paras:p,styles:p.styles||{},secs:WordMore.sections(p).map(s=>({to:s.to,end:s.end,set:s.set}))}))', page)


P.read = read


def merged(finish):
    """The finished letters of a task: [[paragraphs]], as on the page."""
    return node('const f=WordMore.finished(d);const m=WordMore.merge(f.paras,f.jobs);console.log(JSON.stringify(m.docs.map(x=>x.paras)))', finish)


def pieces(code):
    """A field code -> [text or a list for a field inside]."""
    out, i = [], 0

    def go():
        nonlocal i
        l, t = [], ""
        while i < len(code):
            c = code[i]
            i += 1
            if c == "{":
                l.append(t)
                t = ""
                l.append(go())
            elif c == "}":
                break
            else:
                t += c
        l.append(t)
        return l
    out = go()
    return out


def real_field(p, code, result, own=""):
    """A Word field, with real fields inside it."""
    def char(kind):
        r = p.add_run()
        element("w:fldChar", r._r, fldCharType=kind)
        font(r.font, own)

    def codes(l, top):
        for x in l:
            if isinstance(x, list):
                char("begin")
                codes(x, False)
                char("separate")
                name = "".join(y for y in x if isinstance(y, str)).split()
                r = p.add_run("\u00ab" + (name[1] if len(name) > 1 else name[0]).strip('"') + "\u00bb")
                font(r.font, own)
                char("end")
            elif x:
                r = p.add_run()
                e = element("w:instrText", r._r)
                e.set(qn("xml:space"), "preserve")
                e.text = x
                font(r.font, own)
    char("begin")
    codes(pieces(" " + code + " "), True)
    char("separate")
    r = p.add_run(result)
    font(r.font, own)
    char("end")


SHOW = {"IF": "", "SKIPIF": "\u00abSkip Record If...\u00bb", "NEXTIF": "\u00abNext Record If...\u00bb", "NEXT": "\u00abNext Record\u00bb", "MERGEREC": "\u00abMerge Record #\u00bb", "FILLIN": "", "ASK": "", "ADDRESSBLOCK": "\u00abAddressBlock\u00bb", "GREETINGLINE": "\u00abGreetingLine\u00bb", "=": "0"}
PROPS = {}
WORD_CODES = {   # what Word itself writes for the two blocks
    "ADDRESSBLOCK": 'ADDRESSBLOCK \\f "<<_TITLE0_ >><<_FIRST0_>><< _LAST0_>><< _SUFFIX0_>><<\n_COMPANY_>><<\n_STREET1_>><<\n_STREET2_>><<\n_CITY_>><<\n_POSTAL_>><<\n_COUNTRY_>>" \\l 2057 \\c 1 \\e ""',
}
GREET = {"Title Last": "<<_TITLE0_>><< _LAST0_>>", "First": "<<_FIRST0_>>", "First Last": "<<_FIRST0_>><< _LAST0_>>"}


def word_code(code):
    kind = code.split()[0].upper()
    if kind == "GREETINGLINE":
        m = re.match(r'GREETINGLINE \\f "(Dear|To)? ?(Title Last|First Last|First)(.?)" \\e "(.*)"', code)
        return f'GREETINGLINE \\f "<<_BEFORE_ {m[1] or ""} >>{GREET[m[2]]}<<_AFTER_ {m[3]}>>" \\l 2057 \\e "{m[4]}"'
    return WORD_CODES.get(kind, code)


def put_field(p, t, look, own):
    if "p:fd;" not in look:
        return False
    code = unquote(next(w for w in look.split() if w.startswith("p:fd;")).split(";")[5])
    kind = code.split()[0].upper() if not code.startswith("=") else "="
    own = " ".join(w for w in own.split() if not w.startswith("p:"))
    result = SHOW.get(kind)
    if result is None:
        name = code.split()[1].strip('"') if len(code.split()) > 1 else kind
        result = {"DATE": datetime.date(2026, 12, 26).strftime("%-d %B %Y"), "DOCPROPERTY": PROPS.get(name, name)}.get(kind, f"\u00ab{name}\u00bb")
    for _ in t:
        real_field(p, word_code(code), result, own)
    return True


P.EXTRA_RUNS.insert(0, put_field)
P.EXTRA_RUNS.insert(0, X.put_long)
P.EXTRA_RUNS.insert(0, X.put_review)


def workbook(name, l, sheet="Sheet1"):
    """A list of data as an Excel workbook. Dates and money are real dates and numbers."""
    wb = Workbook()
    ws = wb.active
    ws.title = sheet
    ws.append(l["f"])
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in l["r"]:
        ws.append([datetime.datetime.strptime(v, "%Y-%m-%d") if isinstance(v, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", v) else v if v != "" else None for v in r])
    for k, f in enumerate(l["f"], 1):
        cells = [ws.cell(n, k) for n in range(2, ws.max_row + 1)]
        for c in cells:
            if isinstance(c.value, datetime.datetime):
                c.number_format = "dd/mm/yyyy"
            elif f in MONEY and isinstance(c.value, (int, float)):
                c.number_format = '"\u00a3"#,##0.00'
        ws.column_dimensions[ws.cell(1, k).column_letter].width = max(len(str(f)), *(12 if isinstance(c.value, datetime.datetime) else len(str(c.value or "")) for c in cells)) + 3
    wb.properties.creator, wb.properties.title = "Compute Lounge", name
    wb.save(OUT / name)
    print("wrote", name)


MONEY = {"Fee", "Paid", "Owed", "Price", "Cost", "Total", "Balance", "Deposit"}


def step(section, lesson):
    """The last task of a lesson: (its page, its finished page)."""
    les = json.loads((CONTENT / f"section-{section}.json").read_text(encoding="utf-8"))["lessons"]
    les = next(x for x in les if x["id"] == lesson)
    s = [x for x in les["steps"] if x["type"] == "code"][-1]
    return s["doc"], s["finish"]


def page_of(d):
    return {k: d[k] for k in ("paras", "page", "styles") if k in d}


def finished_letters(finish, title, name):
    """All the finished letters in one document, each on its own page, as Edit Individual Documents makes them."""
    paras = []
    for k, l in enumerate(merged(finish)):
        paras += (["\f"] if k else []) + [{"t": q["t"].replace("\u000b", "\n"), **{a: q[a] for a in ("m", "f", "c") if q.get(a)}} for q in l]
    P.build({**{k: finish[k] for k in ("page", "styles") if k in finish}, "paras": paras}, title, name)


def exam(section, lesson, letter, answer, finished, title, extra=()):
    d, f = step(section, lesson)
    PROPS.update(f.get("jobs", {}).get("props", {}))
    P.build(page_of(d), title, letter)
    P.build(page_of(f), title + " (master document)", answer)
    if finished:
        finished_letters(f, title + " (finished letters)", finished)
    for name, l in (d.get("lists") or {}).items():
        workbook(name, l)


def section_1():
    exam(1, "section-1-quiz-and-exam-task", "stars-letter.docx", "section-1-model-answer.docx", "section-1-finished-letters.docx", "Beacon Hill Stargazers")


def section_2():
    exam(2, "section-2-quiz-and-exam-task", "archers-letter.docx", "section-2-model-answer.docx", "section-2-finished-letters.docx", "Fox Hollow Archery Club")


def section_3():
    exam(3, "section-3-quiz-and-exam-task", "birds-letter.docx", "section-3-model-answer.docx", "section-3-finished-letters.docx", "Wren Valley Bird Count")


def section_4():
    exam(4, "section-4-quiz-and-exam-task", "shoes-letter.docx", "section-4-model-answer.docx", "section-4-finished-letters.docx", "Cobble Lane Shoe Repairs")


def section_5():
    les = next(x for x in json.loads((CONTENT / "section-5.json").read_text(encoding="utf-8"))["lessons"] if x["id"] == "section-5-quiz-and-exam-task")
    one, two = [x for x in les["steps"] if x["type"] == "code"]
    for name, l in one["doc"]["lists"].items():
        workbook(name, l)
    P.build(page_of(one["finish"]), "Fernside Seed Swap: labels (master document)", "section-5-model-answer.docx")
    P.build(page_of(two["finish"]), "Fernside Seed Swap: list (master document)", "section-5-list-model-answer.docx")
    finished_letters(one["finish"], "Fernside Seed Swap: finished labels", "section-5-finished-labels.docx")
    finished_letters(two["finish"], "Fernside Seed Swap: finished list", "section-5-finished-list.docx")


def section_6():
    d, f = step(6, "section-6-quiz-and-project")
    X.build(page_of(d), "Rowan Valley Footpath Report", "footpaths-report.docx")
    X.build(page_of(f), "Rowan Valley Footpath Report (model answer)", "section-6-model-answer.docx")


def section_7():
    d, f = step(7, "section-7-quiz-and-project")
    for x, name in ((d, "hall-rules-draft.docx"), (f, "section-7-model-answer.docx")):
        j = x.get("jobs", {})
        X.build(page_of(x), "Village Hall Rules", name, lambda doc, pairs: X.comments(doc, j.get("cm", {}), bool(j.get("track"))))


def section_8():
    d, f = step(8, "section-8-quiz-and-project")
    X.build(page_of(d), "Puffin Island Landing Permit", "puffin-permit-text.docx")
    X.build(page_of(f), "Puffin Island Landing Permit", "section-8-model-answer.docx", lambda doc, pairs: X.protect_forms(doc))
    X.as_template("section-8-model-answer.docx", "puffin-permit.dotx")


def section_9():
    les = {x["id"]: [q for q in x["steps"] if q["type"] == "code"] for x in json.loads((CONTENT / "section-9.json").read_text(encoding="utf-8"))["lessons"]}
    one, two, long_ = les["practice-paper-1-pinball-palace"][0], les["practice-paper-2-button-lane"], les["long-document-project-night-bus-guide"][0]
    for s, title, letter in ((one, "Pinball Palace", "pinball-letter.docx"), (two[0], "Button Lane Sewing Club", "sewing-letter.docx")):
        P.build(page_of(s["doc"]), title, letter)
        for name, l in s["doc"]["lists"].items():
            workbook(name, l)
    P.build(page_of(one["finish"]), "Pinball Palace (master document)", "section-9-model-answer.docx")
    finished_letters(one["finish"], "Pinball Palace (finished letters)", "section-9-pinball-letters.docx")
    P.build(page_of(two[0]["finish"]), "Button Lane Sewing Club (master document)", "section-9-sewing-model-answer.docx")
    finished_letters(two[0]["finish"], "Button Lane (letters for the members)", "section-9-member-letters.docx")
    finished_letters(two[1]["finish"], "Button Lane (letters for the guests)", "section-9-guest-letters.docx")
    finished_letters(two[2]["finish"], "Button Lane (labels)", "section-9-sewing-labels.docx")
    X.build(page_of(long_["doc"]), "Night Bus Guide", "night-bus-text.docx")
    X.build(page_of(long_["finish"]), "Night Bus Guide (model answer)", "section-9-night-bus-model-answer.docx")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
