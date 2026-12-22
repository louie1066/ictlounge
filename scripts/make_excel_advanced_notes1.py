"""Builds content/excel-advanced/notes-1.json (Excel Advanced, Section 1 notes). Run: python3 scripts/make_excel_advanced_notes1.py  (after make_excel_advanced_section1.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section1.py, and the lesson pictures. Its data is different from the lessons'.
Each practice solution is made from its solution lines by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, T, REM, F4_BOX, SHEET_BOX, FREEZE_BOX, COMMENT_BOX, LOCK_BOX, WORKBOOK_BOX, INPUT_BOX, block, bus, BUS_W  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-1.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const A=globalThis.ExcelAdvanced=require(process.argv[1]);const X=require(process.argv[2]);const i=JSON.parse(require('fs').readFileSync(0,'utf8'));
const d=A.solve(i.sheet,i.lines),st=s=>({fz:s.fz,unlocked:Object.keys(s.un),prot:s.prot,notes:s.notes,...(s.pv?{pivot:s.pv}:{}),...(s.cx?{chart:s.cx}:{}),...(Object.keys(s.lev).length?{groups:Object.fromEntries(Object.keys(s.lev).map(r=>[r+":"+r,s.lev[r]])),shut:s.shut}:{})});
const vals=d.sheets.map((s,k)=>{const h=X.makeSheet(s.cells,d.names,A.otherOf(d,k)),o={};Object.keys(s.cells).forEach(c=>{o[c]=i.look?X.fmtValue(h.value(c),s.fmts[c],s.cells[c]):X.display(h.value(c))});return o});
console.log(JSON.stringify({tabs:d.tabs,names:d.names,wprot:d.wprot,cf:d.cf,sheets:d.sheets.map(s=>({cells:s.cells,fmts:s.fmts,dv:s.dv,flt:s.flt,state:st(s)})),vals}))"""


def solve(sheet, lines, shows=None):
    """The starter after its solution lines. shows: {"C2": "12"} results that must come out (B2 on the second sheet is "2!B2")."""
    look = "dates" in sheet.get("adv", [])   # Section 3: results are written as the cells show them (15/03/2027), and formats that the solution adds are kept
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js" / "excel-advanced.js"), str(ROOT / "js" / "excel-course.js")], input=json.dumps({"sheet": sheet, "lines": lines, "look": look}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        k, c = (1, key[2:]) if key.startswith("2!") else (0, key)
        assert got["vals"][k].get(c) == want, (key, got["vals"][k].get(c), want)
    out = {k: v for k, v in sheet.items() if k not in ("open", "target")} | {"cells": got["sheets"][0]["cells"], "dv": got["sheets"][0]["dv"], "named": got["names"],
                                                                            "state": got["sheets"][0]["state"] | {"wprot": got["wprot"]}}
    if got["cf"]:
        out["cf"] = got["cf"]
    if got["sheets"][0].get("flt"):   # Section 7: a filter that is on stays on
        out["filter"] = got["sheets"][0]["flt"]
    if look or "subt" in sheet.get("adv", []):
        out["fmt"] = got["sheets"][0]["fmts"]
    if len(got["sheets"]) > 1:
        out["other"] = {k: v for k, v in sheet["other"].items() if k not in ("open", "target")} | {"tab": got["tabs"][0], "name": got["tabs"][1], "cells": got["sheets"][1]["cells"], "dv": got["sheets"][1]["dv"],
                                                                                                    "state": got["sheets"][1]["state"]}
    return out


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows=None):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


print_grid = {"cells": {"A1": "Photo prints", "A2": "One print", "B2": "5", "C2": "10", "D2": "25", "A3": "0.5", "A4": "2", "A5": "4"}, "cols": 5, "rows": 6, "bold": ["A1", "A2", "B2", "C2", "D2"], "fill": True, "adv": ["f4"],
              "widths": {"A": 112}, "target": block("BCD", 3, 5)}
times = {"cells": {"B1": "3", "C1": "4", "D1": "5", "A2": "6", "A3": "7", "A4": "8"}, "cols": 5, "rows": 5, "bold": ["B1", "C1", "D1", "A2", "A3", "A4"], "fill": True, "adv": ["f4"], "target": block("BCD", 2, 4)}
seeds = {"cells": {"A1": "Seed", "B1": "Packets", "C1": "Cost", "A2": "Bean", "B2": "6", "A3": "Pea", "B3": "4"}, "cols": 4, "rows": 5, "bold": ["A1", "B1", "C1"], "fill": True, "adv": ["f4"], "target": ["C2", "C3"],
         "other": {"tab": "Garden", "name": "Seed list", "edit": True, "cells": {"A1": "Seed", "B1": "Each", "A2": "Bean", "B2": "1.5", "A3": "Pea", "B3": "2"}, "bold": ["A1", "B1"]}}
cafe = {"cells": {"A1": "Meal", "B1": "Price", "C1": "With tip", "A2": "Soup", "B2": "40", "A3": "Curry", "B3": "70"}, "cols": 4, "rows": 5, "bold": ["A1", "B1", "C1"], "fill": True, "names": True, "adv": ["f4"], "target": ["C2", "C3"],
        "other": {"tab": "Menu", "name": "Rates", "edit": True, "cells": {"A1": "Tip rate", "B1": "0.1"}, "bold": ["A1"], "target": ["B1"]}}
stops = {"cells": bus(), "cols": 10, "rows": 25, "bold": [f"{c}1" for c in "ABCDEFGHIJ"], "widths": BUS_W, "adv": ["freeze"]}
plant = {"cells": {"A1": "Day", "B1": "Height", "A2": "1", "B2": "4", "A3": "5", "B3": "6", "A4": "9", "B4": "31"}, "cols": 3, "rows": 5, "bold": ["A1", "B1"], "adv": ["notes"]}
paint = {"cells": {"A1": "Paint calculator", "A3": "Wall area (m2)", "B3": "36", "A4": "Coats", "B4": "2", "A6": "Litres", "B6": "=B3*B4/12"}, "cols": 3, "rows": 7, "bold": ["A1", "A6"], "widths": {"A": 138}, "adv": ["protect"], "open": ["B3", "B4"]}
read = {"cells": {"A1": "Reader", "B1": "Pages", "C1": "Days", "A2": "Finn", "B2": "240", "C2": "=B2/Goal!B1"}, "cols": 4, "rows": 4, "bold": ["A1", "B1", "C1"], "adv": ["book"],
        "other": {"tab": "Books", "name": "Goal", "edit": True, "cells": {"A1": "Pages a day", "B1": "30"}, "bold": ["A1"], "widths": {"A": 110}}}
pet = {"cells": {"A1": "Dog walk planner", "A3": "Walks each day", "B3": "2", "A4": "Minutes each", "B4": "25", "A6": "Minutes a week", "B6": "=B3*B4*7"}, "cols": 4, "rows": 7, "bold": ["A1", "A6"], "widths": {"A": 138}, "valid": True, "adv": ["input", "protect"], "open": ["B3", "B4"]}
MSG = {"range": "B3", "type": "whole", "op": "between", "a": 1, "b": 5, "style": "stop", "msg": "Type a whole number from 1 to 5.", "ititle": "Walks", "imsg": "How many walks? Type 1 to 5."}

CONCEPTS = [
    concept("mixed-references", "Mixed references",
            "<p>When you copy a formula, Excel changes its cell references. Two $ signs stop all changes. One $ sign stops half of them, which is exactly what a grid needs.</p>",
            ["Mixed reference", "Locked column", "Locked row"],
            ["Type the formula for the first cell of the grid without any $ signs.", "Look at the side headings. They stay in one column, so put $ before that column letter.", "Look at the top headings. They stay in one row, so put $ before that row number.", "Fill the formula right, then down.", "Check the last cell of the grid by hand."],
            F4_BOX,
            ("A times table", "<p>Every cell uses the number at the side and the number at the top.</p>", solve(times, [f"{c}{r}: =$A{r}*{c}$1" for r in (2, 3, 4) for c in "BCD"], {"B2": "18", "D4": "40"}),
             ["B2 holds =$A2*B$1, which is 6 \u00d7 3 = 18.", "D4 holds =$A4*D$1, which is 8 \u00d7 5 = 40.", "Column A and row 1 never change."]),
            [("=A$2*$B1", "The $ signs are on the wrong halves: the row of the side heading and the column of the top heading are locked.", "=$A2*B$1"), ("=$A$2*$B$1", "Nothing can move, so every cell shows the same answer.", "=$A2*B$1")],
            [task("Medium", "Photo prints", "<p>Column A has the price of one print and row 2 has the number of prints. Fill <strong>B3:D5</strong> with one formula.</p>", print_grid, [f"{c}{r}: =$A{r}*{c}$2" for r in (3, 4, 5) for c in "BCD"],
                  "<p>B3 is =$A3*B$2. The last cell, D5, should show 100 (4 \u00d7 25).</p>", {"B3": "2.5", "D5": "100"})], (1, 2, 3)),
    concept("formulas-across-sheets", "Formulas across sheets",
            "<p>A formula can use cells from any sheet in the workbook, and even from another file. You only have to say where the cell is.</p>",
            ["Sheet reference", "Workbook name", "External reference"],
            ["Type = and the start of your formula.", "Click the tab of the other sheet, then click the cell.", "Finish the formula and press Enter. Excel takes you back.", "If you use the same cell many times, give it a name instead."],
            SHEET_BOX,
            ("Seeds on two sheets", "<p>The packets are on <strong>Garden</strong> and the prices are on <strong>Seed list</strong>.</p>", solve(seeds, [f"C{r}: =B{r}*'Seed list'!B{r}" for r in (2, 3)], {"C2": "9", "C3": "8"}),
             ["C2 holds =B2*'Seed list'!B2, which is 6 \u00d7 1.5 = 9.", "The sheet name has a space, so it is in single quotes."]),
            [("=Seed list!B2", "The space makes Excel think the name ends after Seed.", "='Seed list'!B2"), ("=B2!Prices", "The parts are the wrong way round.", "=Prices!B2")],
            [task("Medium", "A tip for every meal", "<p>Name <strong>B1</strong> on the <strong>Rates</strong> sheet as <strong>Tip</strong>. Then in <strong>C2:C3</strong> on Menu, work out the price with the tip added.</p>", cafe,
                  ["Go to Rates", "Name B1 as Tip", "Go to Menu", "C2: =B2*(1+Tip)", "C3: =B3*(1+Tip)"], "<p>=B2*(1+Tip) gives 44, and C3 gives 77. The name works on both sheets, so there is no Rates! in the formula.</p>", {"C2": "44", "C3": "77"})], (4, 5, 6)),
    concept("freeze-panes", "Freeze panes",
            "<p>In a long table the headings soon scroll off the screen. Freezing keeps them in view.</p>",
            ["Freeze Panes", "Unfreeze Panes"],
            ["Decide which rows and columns must stay.", "Click the cell just below those rows and just to the right of those columns.", "Choose Freeze Panes.", "Scroll both ways to check.", "To change it, choose Unfreeze Panes first."],
            FREEZE_BOX,
            ("Bus passengers", "<p>This table is frozen at <strong>B2</strong>. Scroll down and to the right.</p>", solve(stops, ["Freeze panes at B2"]), ["Row 1 is above B2, so the days stay.", "Column A is to the left of B2, so the stops stay."]),
            [("Selecting row 1, then Freeze Panes", "Excel freezes what is above the selection, and nothing is above row 1.", "Click A2, or choose Freeze Top Row"), ("Freezing to repeat headings on paper", "Freezing only changes the screen.", "Page Layout > Print Titles")],
            [task("Easy", "Only the headings", "<p>Freeze <strong>row 1</strong> and no columns.</p>", stops, ["Freeze top row"], "<p>Choose Freeze Top Row. Clicking A2 and choosing Freeze Panes does the same thing.</p>")], (7, 8, 9)),
    concept("comments-and-notes", "Comments and notes",
            "<p>Both attach words to a cell. The difference is whether you want an answer.</p>",
            ["Comment", "Note"],
            ["Select the cell.", "Choose New Comment to ask or discuss, or New Note to explain.", "Type your words. Say something the sheet does not show.", "To remove it, select the cell and choose Delete."],
            COMMENT_BOX,
            ("A strange measurement", "<p>Click <strong>B4</strong> to read the comment and its reply, and <strong>B1</strong> to read the note.</p>",
             solve(plant, ["Note on B1: Height in centimetres, from the soil to the top leaf.", "Comment on B4: Is 31 correct? It was 6 last time.", "Reply on B4: No, it should be 13."]),
             ["The note gives the unit.", "The comment asks a question, so it needs a reply.", "The value in B4 is still 31. Someone must change it."]),
            [("Using a note to ask a question", "A note has no reply box, so the answer has nowhere to go.", "Use a comment"), ("\u201cThis is the height\u201d", "The heading already says so.", "\u201cHeight in centimetres\u201d")],
            [task("Easy", "Say where it came from", "<p>Add a <strong>note</strong> to <strong>A1</strong> that says day 1 is the day the seed was planted.</p>", plant, ["Note on A1: Day 1 is the day the seed was planted."], "<p>Click A1, choose New Note and type the words. Click A1 again to read it.</p>")], (10, 11)),
    concept("protect-cells-and-sheets", "Protect cells and sheets",
            "<p>Protection works in two parts: a <strong>Locked</strong> setting on each cell, and <strong>Protect Sheet</strong>, which switches the locks on.</p>",
            ["Locked cell", "Unlocked cell", "Protect Sheet"],
            ["Select the cells people should type in.", "Open Format Cells, choose the Protection tab and untick Locked.", "Choose Review > Protect Sheet and click OK.", "Test it: type in an input cell, then in a formula cell."],
            LOCK_BOX,
            ("A protected paint calculator", "<p>Only <strong>B3</strong> and <strong>B4</strong> are unlocked.</p>", solve(paint, ["Unlock B3:B4", "Protect sheet"], {"B6": "6"}), ["The wall area and coats can be changed.", "The formula in B6 cannot."]),
            [("Protecting the sheet and nothing else", "Every cell starts locked, so nobody can type anywhere.", "Unlock the inputs first"), ("Protecting a sheet to hide data", "People can still read it and copy it.", "Use a password to open the file")],
            [task("Medium", "Safe calculator", "<p>Unlock only <strong>B3:B4</strong>, then protect the sheet.</p>", paint, ["Unlock B3:B4", "Protect sheet"], "<p>Unlock first. Once the sheet is protected, the Protection box cannot be used.</p>")], (12, 13, 14)),
    concept("protect-a-workbook", "Protect a workbook",
            "<p>There are three kinds of protection. Choose the one that fits the problem.</p><ul><li><strong>Protect Sheet:</strong> the cells on one sheet.</li><li><strong>Protect Workbook:</strong> the sheet tabs.</li><li><strong>A password to open:</strong> the whole file.</li></ul>",
            ["Protect Workbook", "Password to open"],
            ["Give every sheet a clear name first.", "Choose Review > Protect Workbook and click OK.", "If the data is private, also add a password to open the file.", "Keep the password somewhere safe."],
            WORKBOOK_BOX,
            ("Reading goals", "<p>The workbook is protected, so the sheets cannot be renamed. You can still read both sheets.</p>", solve(read, ["Protect workbook"], {"C2": "8"}), ["C2 uses B1 on the Goal sheet: 240 \u00f7 30 = 8 days.", "If someone could delete Goal, C2 would show #REF!."]),
            [("Protect Workbook to stop people reading", "It guards only the sheet tabs. Anyone can open the file.", "A password to open"), ("Protect Workbook to guard a formula", "The cells can still be changed.", "Protect Sheet")],
            [task("Medium", "A clearer name", "<p>Rename the <strong>Goal</strong> sheet to <strong>Daily goal</strong>, then protect the workbook.</p>", read, ["Rename sheet Goal to Daily goal", "Protect workbook"], "<p>Excel changes the formula in C2 to =B2/'Daily goal'!B1 for you, with quotes because of the space.</p>", {"C2": "8"})], (15, 16, 17)),
    concept("design-for-the-user", "Design for the user",
            "<p>A good spreadsheet is easy for <strong>someone else</strong> to use. Plan it around them.</p>",
            ["Audience", "Input message"],
            ["Ask who will use it, and what they need to do.", "Make separate areas for inputs, calculations and results.", "Add an input message and a validation rule to each input.", "Unlock the inputs and protect the sheet.", "Ask a real user to try it."],
            INPUT_BOX,
            ("A dog walk planner", "<p>Click <strong>B3</strong> to see the input message. The sheet is protected.</p>", solve(pet | {"dv": [MSG]}, ["Unlock B3:B4", "Protect sheet"], {"B6": "350"}), ["The message appears when you select the cell.", "Typing 9 brings up the error alert.", "The formula in B6 is safe."]),
            [("Inputs mixed in with formulas", "Users cannot tell where to type.", "Put all the inputs in one labelled area"), ("An error alert that says \u201cWrong\u201d", "It does not help the user to fix it.", "\u201cType a whole number from 1 to 5.\u201d")],
            [task("Challenge", "Ready to share", "<p>Give <strong>B4</strong> a rule (a <strong>whole number</strong> between <strong>5</strong> and <strong>120</strong>) and an input message. Then unlock <strong>B3:B4</strong> and protect the sheet.</p>", pet,
                  ["Validate B4: whole number between 5 and 120", "Input message B4: Minutes | Type a whole number from 5 to 120.", "Unlock B3:B4", "Protect sheet"], "<p>Add the rule and the message first. You cannot change them after the sheet is protected.</p>")], (18, 19, 20, 21)),
]


def main():
    data = {"title": "Section 1 Notes: Bigger Workbooks",
            "summary": "Notes for Excel Advanced Section 1: mixed references, formulas across sheets, freeze panes, comments and notes, protection and design, with practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-1.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
