"""Builds content/excel-igcse/notes-5.json (Excel for IGCSE ICT, Section 5 notes). Run: python3 scripts/make_excel_igcse_notes5.py  (after make_excel_igcse_section5.py)
Reuses the approved key word cards, Remember boxes and boxes from make_excel_igcse_section5.py, and the lesson pictures. Own small Parcel data (original)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import XC  # noqa: E402
from make_excel_igcse_section5 import T, rem, IF_BOX, LOGIC_BOX  # noqa: E402
from make_excel_igcse_notes3 import sheet, widen  # noqa: E402

LESSONS = {l["id"]: l for l in json.loads((XC / "section-5.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    out = []
    for w in words:
        say, eg, mark = T[w]
        out.append({"term": w, "say": say, "eg": eg} | ({"mark": mark} if mark else {}))
    return out


def raw(text):
    text = re.sub(r"<(?![a-zA-Z/!])", "&lt;", text)
    return re.sub(r"&(?![a-zA-Z#]+;)", "&amp;", text)


def pic(lesson):
    return next(st["image"] for st in LESSONS[lesson]["steps"] if "image" in st)


PARCELS = {"A1": "Parcel", "B1": "Kilos", "C1": "Express", "D1": "Result",
           "A2": "P1", "B2": "2", "C2": "No", "A3": "P2", "B3": "12", "C3": "Yes", "A4": "P3", "B4": "6", "C4": "Yes", "A5": "P4", "C5": "No"}


def parcels(extra=None, **kw):
    return sheet(PARCELS | (extra or {}), 4, 6, **kw)


def rows(f, last=5):
    return {f"D{r}": f.format(r=r) for r in range(2, last + 1)}


def practice(level, title, task, formula, explain):
    cells = [f"D{r}" for r in range(2, 6)]
    return {"level": level, "title": title, "task": task, "starter": parcels(open=cells, fill=True), "solution": parcels(rows(formula)), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, formula, ex_title, ex_intro, explain, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps, "images": [pic(lesson)], "excel": excel,
            "example": {"title": ex_title, "intro": ex_intro, "sheet": parcels(rows(formula), open=["B2"], target=["D2"]), "explain": explain},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": remember}


CONCEPTS = [
    concept("if-recap-two-answers", "IF: two answers", "<p>IF asks a question and shows one of two answers.</p><p>=IF(logical test, value if true, value if false)</p>",
            ["IF function", "Logical test", "Value if true", "Value if false"],
            ["Click the answer cell and type =IF(.", "Type the test, such as B2>=10, then a comma.", "Type the answer for true in quotes, then a comma.", "Type the answer for false, close the bracket and press Enter."],
            IF_BOX, '=IF(B{r}>=10,"Heavy","Light")', "Heavy or light", "<p>A parcel of 10 kilos or more is Heavy.</p>",
            ["D3 shows Heavy because 12 is 10 or more.", "D5 shows Light because the empty cell counts as 0."],
            [("=IF(B2>=10,Heavy,Light)", "Text needs quote marks, or Excel shows #NAME?.", '=IF(B2>=10,"Heavy","Light")')],
            [practice("Easy", "Big or small", "<p>Show <strong>Big</strong> for 5 kilos or more, else <strong>Small</strong>, in D2 to D5.</p>", '=IF(B{r}>=5,"Big","Small")', "<p>The test is B2>=5.</p>"),
             practice("Medium", "Express charge", "<p>Show <strong>20</strong> if Express is Yes, else <strong>5</strong>, in D2 to D5.</p>", '=IF(C{r}="Yes",20,5)', "<p>Numbers need no quotes. Text in the test does.</p>")],
            rem(1)),
    concept("nested-if-three-answers", "Nested IF: three answers", "<p>Put a second IF where the value if false goes. Excel stops at the first true test.</p>",
            ["Nested IF", "Order of tests"],
            ["Start with the biggest limit: =IF(B2>=10,\"Large\",", "Add the second IF for the next limit.", "Give the last answer, then close both brackets."],
            IF_BOX, '=IF(B{r}>=10,"Large",IF(B{r}>=5,"Medium","Small"))', "Three sizes", "<p>Sort the parcels into Large, Medium and Small.</p>",
            ["D3 is Large (12).", "D4 is Medium (6).", "D2 is Small (2)."],
            [('=IF(B2>=5,"Medium",IF(B2>=10,"Large","Small"))', "The smaller limit is tested first, so Large can never show.", '=IF(B2>=10,"Large",IF(B2>=5,"Medium","Small"))')],
            [practice("Easy", "Price bands", "<p>Show <strong>30</strong> for 10 kilos or more, <strong>20</strong> for 5 or more, else <strong>10</strong>.</p>", "=IF(B{r}>=10,30,IF(B{r}>=5,20,10))", "<p>Test 10 first.</p>"),
             practice("Medium", "Which van", "<p>Show <strong>Van C</strong> for 12 or more, <strong>Van B</strong> for 6 or more, else <strong>Van A</strong>.</p>", '=IF(B{r}>=12,"Van C",IF(B{r}>=6,"Van B","Van A"))', "<p>Biggest limit first: 12, then 6.</p>")],
            rem(2)),
    concept("and-inside-if", "AND inside IF", "<p>AND is true only when every test is true. Use it for two conditions, or for a number between two limits.</p>",
            ["AND", "Between two numbers"],
            ["Type =IF(AND(.", "Type the first test, a comma, then the second test.", "Close the AND bracket, then give the two answers."],
            LOGIC_BOX, '=IF(AND(B{r}>=5,C{r}="Yes"),"Van","Post")', "Which way to send", "<p>A parcel goes by Van if it is 5 kilos or more and Express.</p>",
            ["D3 and D4 show Van.", "D2 shows Post: both tests are false."],
            [("=IF(5<=B2<=10,\"Yes\",\"No\")", "Excel does not read this as between 5 and 10.", '=IF(AND(B2>=5,B2<=10),"Yes","No")')],
            [practice("Easy", "Small and not urgent", "<p>Show <strong>Cheap</strong> if Kilos is under 5 and Express is No, else <strong>Normal</strong>.</p>", '=IF(AND(B{r}<5,C{r}="No"),"Cheap","Normal")', "<p>Both tests must be true.</p>"),
             practice("Medium", "Middle parcels", "<p>Show <strong>Mid</strong> for 5 to 10 kilos, else <strong>Other</strong>.</p>", '=IF(AND(B{r}>=5,B{r}<=10),"Mid","Other")', "<p>Two tests on the same cell.</p>")],
            rem(3)),
    concept("or-and-not-inside-if", "OR and NOT inside IF", "<p>OR is true when at least one test is true. NOT turns a test round.</p>",
            ["OR", "NOT"],
            ["Type =IF(OR(.", "Type the tests with a comma between them.", "Close the OR bracket, then give the two answers.", "For NOT, put one test inside NOT( )."],
            LOGIC_BOX, '=IF(OR(B{r}>=10,C{r}="Yes"),"Check","OK")', "Which to check", "<p>Check a parcel that is 10 kilos or more, or Express.</p>",
            ["D3 and D4 show Check.", "D2 and D5 show OK."],
            [('=IF(OR(C2="Yes","Maybe"),"Check","OK")', "Each part of OR needs a full test.", '=IF(OR(C2="Yes",C2="Maybe"),"Check","OK")')],
            [practice("Easy", "Heavy or urgent", "<p>Show <strong>Fast</strong> if Kilos is over 8 or Express is Yes, else <strong>Slow</strong>.</p>", '=IF(OR(B{r}>8,C{r}="Yes"),"Fast","Slow")', "<p>One true test is enough.</p>"),
             practice("Medium", "Not express", "<p>Use NOT. Show <strong>Standard</strong> if the parcel is not Express, else nothing.</p>", '=IF(NOT(C{r}="Yes"),"Standard","")', '<p>"" shows nothing.</p>')],
            rem(4)),
    concept("empty-cells-in-if", "Empty cells in IF", "<p>An empty cell counts as 0 in a number test. Test for blank first.</p>",
            ["Blank test", "Blank answer"],
            ['Start with =IF(B2="","",.', "Put your normal IF after it.", "Close both brackets and fill down."],
            IF_BOX, '=IF(B{r}="","",IF(B{r}>=10,"Heavy","Light"))', "No weight, no answer", "<p>P4 has not been weighed, so it should show nothing.</p>",
            ["D5 shows nothing.", "Type 3 in B5 and D5 shows Light."],
            [('=IF(B5>=10,"Heavy","Light") for an empty cell', "The empty cell counts as 0, so it shows Light.", '=IF(B5="","",IF(B5>=10,"Heavy","Light"))')],
            [practice("Easy", "Double the weight", "<p>Show nothing for a blank, else Kilos times 2.</p>", '=IF(B{r}="","",B{r}*2)', "<p>The blank test comes first.</p>"),
             practice("Medium", "Weigh me", "<p>Show <strong>Weigh</strong> for a blank, else <strong>Ready</strong>.</p>", '=IF(B{r}="","Weigh","Ready")', "<p>The value if true can be any text.</p>")],
            rem(5)),
]


def main():
    for c in CONCEPTS:
        c["intro"] = raw(c["intro"])
        c["steps"] = [raw(x) for x in c["steps"]]
        c["example"]["intro"] = raw(c["example"]["intro"])
        c["example"]["explain"] = [raw(x) for x in c["example"]["explain"]]
        for pr in c["practice"]:
            pr["task"] = raw(pr["task"])
            pr["explain"] = raw(pr["explain"])
        for sh in [c["example"]["sheet"]] + [pr[k] for pr in c["practice"] for k in ("starter", "solution")]:
            widen(sh)
    data = {"title": "Section 5 Notes: Decisions",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 5: IF, nested IF, AND, OR, NOT and empty cells, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-5.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
