"""Builds content/excel-expert/notes-1.json (Excel Expert, Section 1 notes). Run: python3 scripts/make_excel_expert_notes1.py  (after make_excel_expert_section1.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section1.py, and the lesson pictures. Its data is different from the lessons'.
Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out, so the notes cannot disagree with the sheets."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section1 import XC, T, REM, MAKE_BOX, NAME_BOX, SERIES_BOX, FLASH_BOX, CODE_BOX, RULES_BOX, list_, tabled, cf  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-1.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';globalThis.ExcelEntry=require(R+'excel-entry.js');globalThis.ExcelTables=require(R+'excel-tables.js');const A=globalThis.ExcelAdvanced=require(R+'excel-advanced.js');const X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(s.cells,d.names),v={},look={};
Object.keys(s.cells).forEach(k=>{v[k]=X.fmtValue(h.value(k),s.fmts[k],s.cells[k]);look[k]=X.cfStyleAt(d.cf,h,s.cells,k)});
console.log(JSON.stringify({cells:s.cells,fmts:s.fmts,flt:s.flt,cf:d.cf,vals:v,look,tables:globalThis.ExcelTables.list(d.names)}))"""


def solve(sheet, lines, shows=None):
    """The starter after its solution lines. shows: {"C2": "12"} is what a cell must show; {"C2": "colour:green"} is its rule colour."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sheet, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        have = "colour:" + got["look"][key] if want.startswith("colour:") else got["vals"].get(key)
        assert have == want, (key, have, want)
    out = {k: v for k, v in sheet.items() if k not in ("open", "target", "filter", "tables", "cf", "bold")} | {"cells": got["cells"], "fmt": got["fmts"]}
    if got["cf"]:
        out["cf"] = got["cf"]
    if got["flt"]:
        out["filter"] = got["flt"]
    col = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if got["tables"]:
        out["tables"] = {t["name"]: {"box": f"{col[t['c1'] - 1]}{t['head']}:{col[t['c2'] - 1]}{t['r2']}", "total": t["total"], "band": t["band"]} for t in got["tables"]}
    return out


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


W = {"A": 104, "B": 104, "C": 92, "D": 84}
PETS = [["Rabbit", "4", "9"], ["Parrot", "2", "14"], ["Turtle", "3", "7"], ["Hamster", "6", "5"]]
VANS = [["Mon", "3", "20"], ["Tue", "5", "18"], ["Wed", "2", "25"], ["Thu", "4", "22"]]
CONCEPTS = [
    concept("excel-tables", "Excel Tables",
            "<p>A list is only cells. A table is one block that Excel understands, so it can grow, fill formulas and add itself up.</p>",
            ["Excel table", "Table name", "Banded rows", "Calculated column", "Total Row", "Convert to Range"],
            ["Click a cell in the list and press Ctrl + T (Mac: Command + T).", "Check the range and click OK.", "Give the table a name on the Table Design tab.", "Type one formula in an empty column. It fills every row.", "Turn on the Total Row to add up a column."],
            MAKE_BOX,
            ("A pet hotel", "<p>In <strong>A6</strong>, type <strong>Gecko</strong>, then <strong>1</strong> and <strong>6</strong> in the same row. Watch column D.</p>",
             tabled(table(["Pet", "Nights", "Fee", "Cost"], [[*r, f"=B{n}*C{n}"] for n, r in enumerate(PETS, 2)]), "A1:D5", name="Hotel", widths=W),
             ["The table grows to row 6.", "D6 works out 1 \u00d7 6 = 6 without a new formula."], {"D2": "36", "D5": "30"}),
            [("A table called Pet hotel", "A table name cannot have a space.", "Pet_hotel"), ("Leaving an empty row before the new data", "The table grows only when you type just under it.", "Type in the row just under the table")],
            [task("Easy", "Van trips", "<p>Make this list a table called <strong>Trips</strong>. Then turn on the <strong>Total Row</strong> and show the sum of <strong>Boxes</strong>.</p>",
                  list_(table(["Day", "Vans", "Boxes"], VANS), 4, 8, W),
                  ["Table A1:C5 as Trips", "Total row on"], "<p>Excel adds up the last column for you: 20 + 18 + 25 + 22 = 85.</p>", {"C6": "85"})], (1, 2, 3, 4)),
    concept("structured-references", "Structured References",
            "<p>With a table, a formula can say what it means. <strong>=SUM(Hotel[Cost])</strong> is easier to read than =SUM(D2:D5).</p>",
            ["Structured reference", "Column specifier", "@ (this row)", "Item specifier"],
            ["For a whole column, write the table name, then the column in square brackets.", "For one row, use @ before the column name.", "Click or drag cells while you type, and Excel writes the names.", "Use #Headers, #Totals or #All for a special part of the table."],
            NAME_BOX,
            ("The pet hotel again", "<p>Click <strong>D2</strong> and <strong>G1</strong> and read the formulas. Then add a new pet in row 6 and look at G1.</p>",
             tabled(table(["Pet", "Nights", "Fee", "Cost"], [[*r, "=[@Nights]*[@Fee]"] for r in PETS]) | {"F1": "All costs", "G1": "=SUM(Hotel[Cost])"}, "A1:D5", name="Hotel", cols=7, widths=W | {"E": 28, "F": 88, "G": 64}),
             ["D2 uses only its own row: 4 \u00d7 9 = 36.", "G1 adds up the whole Cost column, and it includes new rows."], {"D2": "36", "G1": "115"}),
            [("=[Nights]*[Fee]", "Without @, Excel uses the whole column, not this row.", "=[@Nights]*[@Fee]"), ("=[@Day rate]", "A name with a space needs its own brackets.", "=[@[Day rate]]")],
            [task("Medium", "Boxes in each van", "<p>In the table <strong>Trips</strong>, fill <strong>All boxes</strong> with Vans multiplied by Boxes. In <strong>G1</strong>, find the biggest number in that column. Use names.</p>",
                  tabled(table(["Day", "Vans", "Boxes", "All boxes"], VANS), "A1:D5", name="Trips", cols=7, widths=W | {"D": 116, "E": 28, "F": 76, "G": 64}, target=["D2", "G1"]) | {"cells": table(["Day", "Vans", "Boxes", "All boxes"], VANS) | {"F1": "Biggest"}},
                  ["D2: =[@Vans]*[@Boxes]", "G1: =MAX(Trips[All boxes])"], "<p>The column holds 60, 90, 50 and 88, so the biggest is 90.</p>", {"D2": "60", "D5": "88", "G1": "90"})], (5, 6, 7, 8)),
    concept("fill-series", "Fill Series",
            "<p>You give Excel the first number and a rule. It types the rest.</p>",
            ["Number series", "Step value", "Stop value", "Linear", "Growth"],
            ["Type the first number or date.", "Open Home > Fill > Series.", "Choose Columns to go down, or Rows to go across.", "Choose Linear to add, Growth to multiply or Date for dates.", "Type the step value and the stop value, then click OK."],
            SERIES_BOX,
            ("Bus times", "<p>A bus leaves every 12 minutes. Click <strong>A2</strong> and fill the minutes down to <strong>60</strong>, with the step <strong>12</strong>.</p>",
             list_({"A1": "Minutes", "A2": "0"}, 3, 9, W, sort=False, adv=["series"], target=["A2"]), ["The numbers are 0, 12, 24, 36, 48 and 60.", "With the stop value 55, Excel would stop at 48."], {"A2": "0"}),
            [("Rows, when you want to go down", "Rows fills the cells to the right.", "Columns"), ("Linear, step 10, from 50 down to 0", "A positive step can only go up.", "Linear, step -10")],
            [task("Easy", "Rocket countdown", "<p>Fill column A from <strong>10</strong> down to <strong>0</strong>, one number at a time.</p>", list_({"A1": "Seconds", "A2": "10"}, 3, 13, W, sort=False, adv=["series"], target=["A2"]),
                  ["Fill series A2: Columns, Linear, step -1, stop 0"], "<p>The step is -1, because each number is 1 less.</p>", {"A3": "9", "A12": "0"}),
             task("Medium", "Folding paper", "<p>Each time you fold a sheet of paper, the number of layers doubles. Fill the layers for folds 1 to 7 in <strong>B2:B8</strong>.</p>",
                  list_(table(["Fold", "Layers"], [[str(n)] for n in range(1, 8)]) | {"B2": "2"}, 3, 9, W, sort=False, adv=["series"], target=["B2"]),
                  ["Fill series B2:B8: Columns, Growth, step 2"], "<p>Doubling is Growth with the step 2. After 7 folds there are 128 layers.</p>", {"B3": "4", "B8": "128"})], (9, 10, 11)),
    concept("flash-fill", "Flash Fill",
            "<p>Show Excel one answer. It looks for the pattern and fills the rest.</p>",
            ["Flash Fill", "Example cell", "Preview"],
            ["Use an empty column right beside the data.", "Type the first answer and press Enter.", "Press Ctrl + E, or accept the grey preview with Enter.", "Check every row.", "If one is wrong, undo, type a second example there and try again."],
            FLASH_BOX,
            ("Book codes", "<p>In <strong>B2</strong>, type <strong>2019</strong>, then use Flash Fill to get the year of every book.</p>",
             list_(table(["Code", "Year"], [["ART-2019-07"], ["MUS-2021-15"], ["SCI-2020-03"], ["ART-2024-11"]]), 3, 7, W | {"A": 124}, sort=False, adv=["flash"], target=["B2"]),
             ["Excel takes the middle part of each code.", "The answers are typed values. If a code changes, the year does not."], {"A2": "ART-2019-07"}),
            [("Using Flash Fill in a column with an empty column beside it", "Excel looks at the data next to your example.", "Type the example right beside the data"), ("Trusting the first try", "One odd row can be wrong.", "Check every row")],
            [task("Easy", "Initials for lockers", "<p>Fill <strong>B2:B5</strong> with the initials of each player, such as <strong>MS</strong> for Mia Stone.</p>",
                  list_(table(["Player", "Initials"], [["Mia Stone"], ["Noah Berg"], ["Zara Khan"], ["Leo Diaz"]]), 3, 7, W | {"A": 124}, sort=False, adv=["flash"], target=["B2"]),
                  ["B2: MS", "Flash fill B2"], "<p>The pattern is the first letter of each word.</p>", {"B3": "NB", "B5": "LD"})], (12, 13, 14)),
    concept("custom-number-formats", "Custom Number Formats",
            "<p>A format code is like clothes for a number. The number inside stays the same, so your formulas still work.</p>",
            ["Format code", "0 (zero)", "# (hash)", "Section"],
            ["Select the cells and press Ctrl + 1 (Mac: Command + 1).", "Choose Custom at the bottom of the list.", "Type the code. Use 0 and # for digits and quotation marks for words.", "Use semicolons for different looks: positive; negative; zero; text.", "Check the sample, then click OK."],
            CODE_BOX,
            ("Room temperatures", "<p>Click the cells in column B. The formula bar shows only the numbers. Change <strong>B3</strong> to <strong>0</strong>.</p>",
             list_(table(["Room", "Degrees"], [["Kitchen", "21"], ["Freezer", "-18"], ["Garage", "7"]]), 3, 6, W | {"B": 128}, sort=False, open=["B3"], adv=["codes"], fmt={f"B{r}": {"nf": "custom", "code": '0 "\u00b0C";-0 "\u00b0C";"freezing"'} for r in (2, 3, 4)}),
             ["The code is <strong>0 \"\u00b0C\";-0 \"\u00b0C\";\"freezing\"</strong>.", "0 degrees shows the word freezing, but the cell still holds 0."], {"B2": "21 \u00b0C", "B3": "-18 \u00b0C"}),
            [("0 kg", "Words need quotation marks.", "0 \"kg\""), ("Typing 5 kg in the cell", "The cell holds text, so SUM leaves it out.", "Type 5 and use a format code")],
            [task("Easy", "Bus numbers", "<p>Show the bus numbers in <strong>A2:A5</strong> with three digits, such as <strong>008</strong>.</p>", list_(table(["Bus", "Seats"], [["8", "40"], ["25", "52"], ["103", "40"], ["9", "30"]]), 3, 7, W, sort=False, adv=["codes"], target=["A2", "A3", "A4", "A5"]),
                  ["Format A2:A5: Custom 000"], "<p>Three zeros mean at least three digits.</p>", {"A2": "008", "A3": "025", "A4": "103"}),
             task("Medium", "Goal difference", "<p>Show the numbers in <strong>B2:B5</strong> like this: <strong>+3</strong>, <strong>-2</strong> and <strong>level</strong> for zero. Use one code.</p>",
                  list_(table(["Team", "Difference"], [["Lions", "3"], ["Hawks", "-2"], ["Wolves", "0"], ["Sharks", "11"]]), 3, 7, W, sort=False, adv=["codes"], target=["B2", "B3", "B4", "B5"]),
                  ['Format B2:B5: Custom +0;-0;"level"'], "<p>The first section has a plus sign, the second has a minus sign, and the third has only a word.</p>", {"B2": "+3", "B3": "-2", "B4": "level", "B5": "+11"})], (15, 16, 17, 18)),
    concept("manage-colour-rules", "Managing colour rules",
            "<p>A sheet can have many conditional formatting rules. The Rules Manager shows them all, from top to bottom.</p>",
            ["Rules Manager", "Rule order", "Applies to", "Stop If True"],
            ["Open Conditional Formatting > Manage Rules.", "Choose This Worksheet, so that you see every rule.", "Put the strictest rule at the top.", "Check the cells in the Applies to box.", "Edit or delete old rules, then click OK."],
            RULES_BOX,
            ("Rain this week", "<p>Over 20 mm should be green and over 5 mm yellow. Open <strong>Manage Rules</strong> and correct the order.</p>",
             list_(table(["Day", "Rain (mm)"], [["Mon", "2"], ["Tue", "24"], ["Wed", "9"], ["Thu", "31"], ["Fri", "0"]]), 3, 7, W, sort=False, cond=True, adv=["manage"], cf=cf("B2:B6", ("gt", 5, "yellow"), ("gt", 20, "green"))),
             ["At first, 24 and 31 are yellow, because the rule for 5 is at the top.", "Move the rule for 20 up, and they become green."], {"B3": "colour:yellow", "B4": "colour:yellow"}),
            [("Over 50 above over 100", "120 is over 50 too, so it never gets the second colour.", "Over 100 above over 50"), ("Adding a new rule each time the limit changes", "Old rules stay in the list and still colour cells.", "Edit the old rule or delete it")],
            [task("Medium", "Low batteries", "<p>Below <strong>10</strong> should be red and below <strong>30</strong> yellow, for all the devices in <strong>B2:B6</strong>. Correct the order, and correct the cells of the red rule.</p>",
                  list_(table(["Device", "Battery"], [["Phone", "8"], ["Tablet", "26"], ["Laptop", "71"], ["Camera", "5"], ["Watch", "44"]]), 3, 7, W, sort=False, cond=True, adv=["manage"], cf=cf("B2:B6", ("lt", 30, "yellow")) + cf("B2:B3", ("lt", 10, "red"))),
                  ["Rule 2: move up", "Rule 1: applies to B2:B6"], "<p>The red rule is stricter, so it goes to the top. With B2:B6, it finds the camera too.</p>", {"B2": "colour:red", "B3": "colour:yellow", "B4": "colour:", "B5": "colour:red"})], (19, 20, 21, 22)),
]


def main():
    used = [t["term"] for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 1 Notes: Tables and Fast Data Entry",
           "summary": "Notes for Excel Expert Section 1: Excel Tables, structured references, Fill Series, Flash Fill, custom number formats and colour rules.",
           "concepts": CONCEPTS}
    (XC / "notes-1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-1.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
