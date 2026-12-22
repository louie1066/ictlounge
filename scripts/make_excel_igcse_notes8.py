"""Builds content/excel-igcse/notes-8.json (Excel for IGCSE ICT, Section 8 notes). Run: python3 scripts/make_excel_igcse_notes8.py  (after make_excel_igcse_section8.py)
Reuses the approved key word cards, Remember lines and boxes from make_excel_igcse_section8.py, and the lesson pictures. Own small School Trip data (original).
Solutions are made by the page engine (needs node) from their solution lines."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import XC  # noqa: E402
from make_excel_igcse_section6 import put  # noqa: E402
from make_excel_igcse_section8 import T, rem, WIDTH_BOX, HIDE_BOX, ALIGN_BOX, NUM_BOX, CF_BOX, PAGE_BOX, PRINT_BOX, EXAM_PRINT  # noqa: E402
from make_excel_igcse_notes5 import raw  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-8.json").read_text(encoding="utf-8"))["lessons"]}

TRIP = [("Pupil", "Cost", "Paid", "Owes"), ("Ana", "150", "100", "=B2-C2"), ("Ben", "150", "150", "=B3-C3"), ("Cal", "150", "40", "=B4-C4")]

JS = """const X=require(process.argv[1]),i=JSON.parse(require('fs').readFileSync(0,'utf8')),n=X.normSheet(i.sheet);
const s={cells:n.cells,fmts:X.startFmts(i.sheet),pg:X.startPage(i.sheet),cf:n.cf,widths:n.widths};
for(const l of i.lines){const f=X.parseFormatOps(l),d=X.parseDataOps(l),m=/^([A-Z]+\\d+): (.*)$/.exec(l);
if(f.length){X.applyFormatOps(s.fmts,f)}else if(d.length){if(d.some(x=>!x))throw new Error('Not read: '+l);X.applyDataOps(s,d)}else if(m){s.cells[m[1]]=m[2]}else throw new Error(l)}
s.pg.pr={};console.log(JSON.stringify({cells:s.cells,fmt:s.fmts,setup:s.pg,cf:s.cf}))"""


def solve(sheet, lines):
    """The starter after its solution lines, worked out by js/excel-course.js."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js" / "excel-course.js")], input=json.dumps({"sheet": sheet, "lines": lines}), capture_output=True, text=True, check=True)
    got = json.loads(run.stdout)
    out = {k: v for k, v in sheet.items() if k not in ("fmt", "setup", "cf", "open", "target", "bold")} | {"cells": got["cells"], "setup": got["setup"]}
    if got["fmt"]:
        out["fmt"] = got["fmt"]
    if got["cf"]:
        out["cf"] = got["cf"]
    return out


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words]


def trip(**kw):
    return {"cells": put(TRIP, "A", 1), "cols": 4, "rows": 4, "bold": ["A1", "B1", "C1", "D1"], "fmt": {c: {"b": True} for c in ("A1", "B1", "C1", "D1")},
            "widths": {"A": 90, "B": 84, "C": 84, "D": 84}, "page": True, "ribbon": True} | kw


def task(level, title, text, starter, lines, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    c = {"id": lesson, "lesson": lesson, "title": title, "intro": intro}
    if words:
        c["terms"] = terms(*words)
    ex = {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]}
    pics = [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st]
    return c | {"steps": steps, "images": pics, "excel": excel, "example": ex,
                "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": remember}


MONEY = {f"{c}{r}": {"nf": "currency", "sym": "MOP$"} for c in "BCD" for r in range(2, 5)}
titled = {"cells": put([("School Trip",)] + TRIP, "A", 1), "cols": 4, "rows": 5, "widths": {"A": 90}, "ribbon": True, "page": True}

CONCEPTS = [
    concept("rows-and-columns", "Rows and columns", "<p>Make columns wide enough, and hide what should not print.</p>", ["Hide"],
            ["Select a cell in the column.", "Choose Column Width and type a number, or double-click the line beside the column letter.", "To hide, right-click the column letter or row number and choose Hide."],
            WIDTH_BOX, ("A hidden column", "<p>Column <strong>C</strong> is hidden. Column D still works it out.</p>", solve(trip(), ["Hide column C"]), ["The letters jump from B to D.", "Owes still uses the amount paid."]),
            [("Deleting a column to hide it", "The data is lost and formulas show #REF!.", "Hide the column")],
            [task("Easy", "Room for money", "<p>Make column <strong>A</strong> <strong>20</strong> wide and row <strong>1</strong> <strong>24</strong> high.</p>", trip(), ["Column A width 20", "Row 1 height 24"], "<p>Use Column Width and Row Height.</p>")], rem(1, 2)),
    concept("wrap-merge-and-fill", "Wrap, merge and fill", "<p>A clear title and clear headings make a sheet easy to read.</p>", ["Merge and centre", "Wrap text"],
            ["Type the title in the first cell.", "Select across the table and click Merge & Center.", "Select the headings and turn on Wrap Text, bold and a fill colour."],
            ALIGN_BOX, ("A finished title", "<p>The title is merged across A1 to D1.</p>", solve(titled, ["Format A1:D1: Merge and centre", "Format A1: Bold, Size 16", "Format A2:D2: Bold, Fill colour Light blue"]), ["The merged cell is still called A1."]),
            [("Typing the title in B1, then merging A1:D1", "Only the top-left value is kept, so the title is lost.", "Type the title in A1")],
            [task("Easy", "Centre the title", "<p>Merge and centre <strong>A1:D1</strong> and give it a <strong>Light yellow</strong> fill.</p>", titled, ["Format A1:D1: Merge and centre", "Format A1: Fill colour Light yellow"], "<p>Select A1:D1 first.</p>")], rem(3)),
    concept("currency-percent-decimals", "Money, percentages and places", "<p>A number format changes the look. The value stays the same.</p>", ["Number format"],
            ["Select the cells.", "Choose Currency and the MOP$ symbol, or click %.", "Use Increase or Decrease Decimal."],
            NUM_BOX, ("Money in MOP", "<p>B2 to D4 are formatted as MOP$.</p>", solve(trip(widths={c: 110 for c in "ABCD"}), ["Format B2:D4: Currency MOP$"]), ["The formula bar still shows plain numbers."]),
            [("Typing MOP and the number as text", "Excel cannot add text.", "Type the number, then apply the format")],
            [task("Medium", "No cents", "<p>Show <strong>B2:D4</strong> as <strong>MOP$</strong> with <strong>0</strong> decimal places.</p>", trip(widths={c: 110 for c in "ABCD"}), ["Format B2:D4: Currency MOP$, 0 decimal places"], "<p>Choose Currency (MOP$), then Decrease Decimal twice.</p>")], rem(4)),
    concept("two-conditional-formatting-rules", "Two colour rules", "<p>One set of cells can have two rules.</p>", [],
            ["Select the cells.", "Make the first Highlight Cells rule.", "Select the same cells and make the second rule."],
            CF_BOX, ("Who still owes?", "<p>Red for more than 100, green for less than 1.</p>", solve(trip(cond=True), ["Highlight D2:D4: greater than 100 (red)", "Highlight D2:D4: less than 1 (green)"]), ["Ben owes 0, so his cell is green.", "Cal owes 110, so his cell is red."]),
            [("Greater than 100 when 100 should be coloured", "100 is not greater than 100.", "Greater than 99, for whole numbers")],
            [task("Medium", "Part payments", "<p>Colour <strong>C2:C4</strong>: <strong>less than 100</strong> in <strong>yellow</strong> and <strong>greater than 120</strong> in <strong>green</strong>.</p>", trip(cond=True), ["Highlight C2:C4: less than 100 (yellow)", "Highlight C2:C4: greater than 120 (green)"], "<p>Make two rules on the same cells.</p>")], []),
    concept("page-setup", "Page setup", "<p>Set the page before you print.</p>", ["Page orientation", "Fit to page", "Gridlines and headings", "Header and footer"],
            ["Choose Portrait or Landscape.", "Set Scale to Fit if the question gives a number of pages.", "Tick Print for gridlines and headings if asked.", "Add your details in the header or footer."],
            PAGE_BOX, ("Ready to print", "<p>This sheet is set to landscape, with gridlines and a footer. Click Print Preview.</p>", solve(trip(), ["Page orientation: Landscape", "Page gridlines: on", "Page footer: Sam Lee, MO123, 4007"]), ["The footer is at the bottom of the page."]),
            [("Typing your name in a cell below the table", "A footer prints on every page. A cell prints once.", "Use Header & Footer")],
            [task("Medium", "Set it up", "<p>Set <strong>Landscape</strong>, <strong>1 page wide</strong>, with <strong>headings</strong> printed.</p>", trip(), ["Page orientation: Landscape", "Page fit: 1 page wide", "Page headings: on"], "<p>All three are in the Page Layout buttons. Use Print Preview to check.</p>")], rem(5, 6, 8)),
    concept("print-preview-and-printing", "Preview and print", "<p>Check the preview, then print the values and, if asked, the formulas.</p>", ["Print preview", "Show formulas", "Print area"],
            ["Press Ctrl + P and check every page.", "Print the values.", "Press Ctrl + ` to show formulas, widen columns, preview and print again."],
            PRINT_BOX, ("A print area", "<p>Only <strong>A1:B4</strong> is set to print. Click Print Preview.</p>", solve(trip(), ["Page area: A1:B4"]), ["Paid and Owes are left out."]),
            [("Printing formulas without checking", "Long formulas get cut off.", "Preview, widen, then print")],
            [task("Challenge", "Names and costs only", "<p>Set the print area to <strong>A1:B4</strong> with gridlines on.</p>", trip(), ["Page area: A1:B4", "Page gridlines: on"], "<p>Select A1:B4, click Set Print Area, then Print Gridlines.</p>")], rem(7, 9, 10)),
]
CONCEPTS[5]["excel"] = PRINT_BOX


def main():
    for c in CONCEPTS:
        c["intro"] = raw(c["intro"])
        c["steps"] = [raw(x) for x in c["steps"]]
        c["example"]["explain"] = [raw(x) for x in c["example"]["explain"]]
        if not c["remember"]:
            del c["remember"]
        for m in c["mistakes"]:
            m["why"] = raw(m["why"])
        for pr in c["practice"]:
            pr["explain"] = raw(pr["explain"])
    data = {"title": "Section 8 Notes: Presenting and Printing",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 8: column width, hide, wrap, merge, number formats, two colour rules, page setup and printing, with practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-8.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-8.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
