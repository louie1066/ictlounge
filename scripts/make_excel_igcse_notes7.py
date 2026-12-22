"""Builds content/excel-igcse/notes-7.json (Excel for IGCSE ICT, Section 7 notes). Run: python3 scripts/make_excel_igcse_notes7.py  (after make_excel_igcse_section7.py)
Reuses the approved key word cards, Remember lines and boxes from make_excel_igcse_section7.py, and the lesson pictures. Own small Plant Stall data (original).
Filter, sort and validation solutions are made by the page engine (needs node) from their solution lines."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import XC  # noqa: E402
from make_excel_section6 import FILTER_BOX  # noqa: E402
from make_excel_igcse_section6 import put  # noqa: E402
from make_excel_igcse_section7 import T, rem, CUSTOM_BOX, WILD_BOX, LEVEL_BOX, LIST_BOX, WHOLE_BOX, EXAM_ANDOR, EXAM_TEST  # noqa: E402
from make_excel_igcse_notes5 import raw  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-7.json").read_text(encoding="utf-8"))["lessons"]}

PLANTS = [("Plant", "Kind", "Stock", "Price"), ("Basil", "Herb", "12", "2"), ("Rose", "Flower", "5", "6"), ("Mint", "Herb", "8", "3"), ("Tulip", "Flower", "20", "4"), ("Fern", "Leaf", "6", "7"), ("Thyme", "Herb", "3", "2")]


def terms(*words):
    out = []
    for w in words:
        say, eg, mark = T[w]
        out.append({"term": w, "say": say, "eg": eg} | ({"mark": mark} if mark else {}))
    return out


def pics(lesson):
    return [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st]


def plants(extra=None, rows=7, arrows=True, **kw):
    sh = {"cells": put(PLANTS, "A", 1) | (extra or {}), "cols": 4, "rows": rows, "bold": ["A1", "B1", "C1", "D1"], "widths": {"A": 88, "B": 92, "C": 88, "D": 84}, "sort": True, "custom": True}
    if arrows:
        sh["filter"] = {"box": "A1:D7", "crit": {}}
    return sh | kw


def order(**kw):
    """An order form: plant, kind, how many."""
    return {"cells": put([("Buyer", "Kind", "Number"), ("Ana",), ("Ben",), ("Cal",)], "A", 1), "cols": 3, "rows": 4, "bold": ["A1", "B1", "C1"], "widths": {"B": 96}, "valid": True} | kw


JS = """const X=require(process.argv[1]),i=JSON.parse(require('fs').readFileSync(0,'utf8')),n=X.normSheet(i.sheet);
const s={cells:n.cells,fmts:X.startFmts(i.sheet),flt:n.flt,dv:n.dv};
for(const l of i.lines){const m=/^([A-Z]+\\d+): (.*)$/.exec(l);if(m){s.cells[m[1]]=m[2];continue}const d=X.parseDataOps(l);if(!d.length||d.some(x=>!x))throw new Error('Not read: '+l);X.applyDataOps(s,d)}
console.log(JSON.stringify({cells:s.cells,filter:s.flt,dv:s.dv}))"""


def solve(sheet, lines):
    """The starter after its solution lines, worked out by js/excel-course.js."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js" / "excel-course.js")], input=json.dumps({"sheet": sheet, "lines": lines}), capture_output=True, text=True, check=True)
    got = json.loads(run.stdout)
    out = {k: v for k, v in sheet.items() if k not in ("filter", "dv", "open", "target")} | {"cells": got["cells"]}
    if got["filter"]:
        out["filter"] = got["filter"]
    if got["dv"]:
        out["dv"] = got["dv"]
    return out


def task(level, title, text, starter, lines, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    c = {"id": lesson, "lesson": lesson, "title": title, "intro": intro}
    if words:
        c["terms"] = terms(*words)
    ex = {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]}
    if len(example) > 4:
        ex["excel"] = example[4]
    return c | {"steps": steps, "images": pics(lesson), "excel": excel, "example": ex,
                "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": remember}


F = "Filter A1:D7 by "
COUNT = {"A9": "Count"}


def counting(formula=""):
    return plants(COUNT | ({"D9": formula} if formula else {}), 9, False, open=["D9"], target=["D9"])


CONCEPTS = [
    concept("filter-by-text", "Filter by text", "<p>A filter shows the rows that match and hides the rest.</p>", ["Filter"],
            ["Click a cell in the table.", "Click Data > Filter. An arrow shows in each heading.", "Click the arrow in the column you want.", "Untick (Select All), tick the values to show and click OK."],
            FILTER_BOX, ("The herbs on the plant stall", "<p>The filter on <strong>Kind</strong> is already set to Herb.</p>", solve(plants(), [F + "B: Herb"]), ["Three rows show: Basil, Mint and Thyme.", "Click Clear to see all six plants."]),
            [("Deleting the rows you do not need", "The data is lost, and the next question may need it.", "Filter the table. Clear the filter when you finish.")],
            [task("Easy", "Two kinds", "<p>Show the <strong>flowers</strong> and the <strong>leaf</strong> plants.</p>", plants(), [F + "B: Flower, Leaf"], "<p>Tick Flower and Leaf. Three rows show: Rose, Tulip and Fern.</p>")], rem(1)),
    concept("filter-by-number", "Filter by number", "<p>Number filters test each value: greater than, less than, between and more.</p>", ["Custom filter"],
            ["Click the arrow in a column of numbers.", "Choose the test, such as between.", "Type the number or numbers and click OK.", "Check the rows with numbers on the edge."],
            CUSTOM_BOX, ("Stock from 5 to 12", "<p>The filter on <strong>Stock</strong> is set to between 5 and 12.</p>", solve(plants(), [F + "C: between 5 and 12"]), ["Basil has 12 and Rose has 5. Both are on the edge, so both show.", "Tulip (20) and Thyme (3) are hidden."]),
            [("Greater than 5 for \"5 or more\"", "A row with exactly 5 is missed.", "Greater than or equal to 5")],
            [task("Easy", "Cheap plants", "<p>Show the plants with a <strong>Price</strong> of <strong>3 or less</strong>.</p>", plants(), [F + "D: less than or equal to 3"], "<p>Three rows show: Basil, Mint and Thyme.</p>"),
             task("Medium", "Mid prices", "<p>Show the plants that cost from <strong>3 to 6</strong>.</p>", plants(), [F + "D: between 3 and 6"], "<p>Three rows show: Rose (6), Mint (3) and Tulip (4).</p>")], rem(3)),
    concept("and-or-not-in-filters", "AND, OR and NOT", "<p><strong>AND</strong>: filter two columns. <strong>OR</strong>: choose Or in a custom filter. <strong>NOT</strong>: use does not equal.</p>", [],
            ["Ask: must a row pass both tests, or just one?", "For AND on two columns, set one filter after the other.", "For OR in one column, set two tests and choose Or.", "For NOT, choose does not equal."],
            EXAM_ANDOR, ("Herbs with low stock", "<p>Two filters are on: Kind is Herb, and Stock is less than 10.</p>", solve(plants(), [F + "B: Herb", F + "C: less than 10"]), ["Mint (8) and Thyme (3) pass both tests.", "Basil is a herb, but it has 12 in stock, so it is hidden."]),
            [("<5 And >10", "No number passes both tests, so no rows show.", "<5 Or >10")],
            [task("Medium", "Very low or very high", "<p>Show the plants with <strong>Stock</strong> less than 5 <strong>or</strong> greater than 10.</p>", plants(), [F + "C: less than 5 or greater than 10"], "<p>Three rows show: Basil (12), Tulip (20) and Thyme (3).</p>"),
             task("Challenge", "Not herbs, and not dear", "<p>Show the plants that are <strong>not</strong> herbs and cost <strong>less than 7</strong>.</p>", plants(), [F + "B: does not equal Herb", F + "D: less than 7"], "<p>Two rows show: Rose and Tulip. Fern costs exactly 7, so it is hidden.</p>")], rem(2, 4)),
    concept("wildcards", "Wildcards", "<p>Use <strong>*</strong> for any number of characters and <strong>?</strong> for exactly one.</p>", ["Wildcard"],
            ["Work out which part of the word you know.", "Put * or ? where letters are missing.", "Use it in a text filter, or in quote marks in COUNTIF."],
            WILD_BOX, ("Count with a wildcard", "<p>D9 counts the plants that start with <strong>T</strong>.</p>", counting('=COUNTIF(A2:A7,"T*")'), ["Tulip and Thyme start with T, so D9 shows 2.", "Change T* to *n and D9 counts Fern, the only name that ends in n."]),
            [('=COUNTIF(A2:A7,"T?")', "? is one character, so this only finds names with two letters.", '=COUNTIF(A2:A7,"T*")')],
            [task("Easy", "Four letters", "<p>Show the plants with a name of exactly <strong>four</strong> letters. Use wildcards.</p>", plants(), [F + "A: equals ????"], "<p>Type ???? beside equals. Rose, Mint and Fern show.</p>"),
             task("Medium", "Count the i names", "<p>In <strong>D9</strong>, count the plants that have an <strong>i</strong> anywhere in the name.</p>", counting(), ['D9: =COUNTIF(A2:A7,"*i*")'], "<p>Basil, Mint and Tulip have an i, so D9 shows 3.</p>")], rem(5)),
    concept("sort-on-two-levels", "Sort on two levels", "<p>The first level puts the rows in order. The second level only decides between rows that are equal in the first.</p>", ["Sort level"],
            ["Click one cell in the table.", "Click Data > Sort.", "Choose the main column and its order.", "Click Add Level and choose the second column and its order. Click OK."],
            LEVEL_BOX, ("By Kind, then by Price", "<p>This table is sorted by <strong>Kind</strong> (A to Z), then by <strong>Price</strong> (smallest to largest).</p>", solve(plants(arrows=False), ["Sort A2:D7 by B: A to Z, then by D: Smallest to Largest"]), ["The flowers come first, with prices 4 and 6.", "The herbs come next: 2, 2 and 3."]),
            [("Sort by Price, then sort again by Kind on its own column only", "One column moves without the others, so the rows get mixed up.", "Use one sort with two levels, on the whole table")],
            [task("Medium", "Most stock in each kind", "<p>Sort by <strong>Kind</strong> (A to Z), then by <strong>Stock</strong> (largest to smallest).</p>", plants(arrows=False), ["Sort A2:D7 by B: A to Z, then by C: Largest to Smallest"], "<p>Tulip is at the top, with a stock of 20. Then Rose, Basil, Mint, Thyme and Fern.</p>")], rem(6)),
    concept("drop-down-lists", "Drop-down lists", "<p>Data validation checks data as you type it. A list rule lets people pick, so there are no spelling mistakes.</p>", ["Data validation", "Drop-down list"],
            ["Select the cells for the rule.", "Click Data > Data Validation.", "In Allow, choose List.", "In Source, type the choices with commas between them. Click OK."],
            LIST_BOX, ("Pick a kind", "<p>B2 to B4 have a list. Click a cell, then its arrow.</p>", order(valid=False, dv=[{"range": "B2:B4", "type": "list", "source": "Herb, Flower, Leaf", "msg": "Pick a kind from the list"}], target=["B2", "B3", "B4"]), ["Pick Herb in B2.", "Type Tree in B3. An error alert stops it."]),
            [("Source: Herb Flower Leaf", "With no commas, Excel sees one long choice.", "Source: Herb, Flower, Leaf")],
            [task("Easy", "Make a size list", "<p>Give <strong>B2:B4</strong> a drop-down list with <strong>Small</strong> and <strong>Large</strong>. Then pick <strong>Small</strong> for Ana.</p>", order(cells=put([("Buyer", "Size", "Number"), ("Ana",), ("Ben",), ("Cal",)], "A", 1), target=["B2", "B3", "B4"]),
                  ["Validate B2:B4: list Small, Large", "B2: Small"], "<p>Allow: <strong>List</strong>. Source: <strong>Small, Large</strong>.</p>")], rem(7)),
    concept("validation-rules-and-test-plans", "Rules and test plans", "<p>A whole number rule keeps data between two limits. Test it with normal, extreme and abnormal data.</p>", ["Error alert", "Test plan", "Normal data", "Extreme data", "Abnormal data"],
            ["Select the cells and open Data Validation.", "Choose Whole number and between, then type the limits.", "Choose the Stop style and type a message that says what is allowed.", "Write a test plan, then type each piece of test data and note what happens."],
            WHOLE_BOX, ("From 1 to 20 plants", "<p>C2 to C4 take whole numbers from 1 to 20.</p>", order(valid=False, dv=[{"range": "C2:C4", "type": "whole", "op": "between", "a": 1, "b": 20, "title": "Number", "msg": "Enter a whole number from 1 to 20"}], target=["C2", "C3", "C4"]),
                        ["Type 20 in C2. It is extreme data, and it is accepted.", "Type 21 in C3. It is abnormal data, and it is rejected."], EXAM_TEST),
            [("Extreme data: 21, for a limit of 20", "21 is past the limit, so it is abnormal.", "Extreme data: 20")],
            [task("Medium", "Limit the order", "<p>Give <strong>C2:C4</strong> a rule: whole numbers from <strong>1 to 10</strong>, with a Stop alert and your own message. Then type an <strong>extreme</strong> value in C2.</p>", order(target=["C2", "C3", "C4"]),
                  ["Validate C2:C4: whole number between 1 and 10", "Error alert C2:C4 (stop): Enter a whole number from 1 to 10", "C2: 10"], "<p>Allow: <strong>Whole number</strong>. Data: <strong>between</strong>. Minimum: <strong>1</strong>. Maximum: <strong>10</strong>. Extreme data is 1 or 10.</p>"),
             task("Challenge", "Name the test data", "<p>The rule is whole numbers from 1 to 10. In <strong>B2:B4</strong>, type <strong>Normal</strong>, <strong>Extreme</strong> or <strong>Abnormal</strong> for each value.</p>",
                  {"cells": put([("Data", "Type"), ("6",), ("11",), ("1",)], "A", 1), "cols": 2, "rows": 4, "bold": ["A1", "B1"], "widths": {"B": 110}, "target": ["B2", "B3", "B4"]},
                  ["B2: Normal", "B3: Abnormal", "B4: Extreme"], "<p>6 is inside the limits, 11 is past the limit and 1 is on the limit.</p>")], rem(8, 9, 10)),
]


def main():
    for c in CONCEPTS:
        c["intro"] = raw(c["intro"])
        c["steps"] = [raw(x) for x in c["steps"]]
        c["example"]["explain"] = [raw(x) for x in c["example"]["explain"]]
        for m in c["mistakes"]:
            m["why"] = raw(m["why"])
        for pr in c["practice"]:
            pr["explain"] = raw(pr["explain"])
    data = {"title": "Section 7 Notes: Interrogating and Checking Data",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 7: text and number filters, AND, OR, NOT, wildcards, two-level sorts, data validation and test plans, with practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-7.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-7.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
