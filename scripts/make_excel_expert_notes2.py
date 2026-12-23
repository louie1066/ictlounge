"""Builds content/excel-expert/notes-2.json (Excel Expert, Section 2 notes). Run: python3 scripts/make_excel_expert_notes2.py  (after make_excel_expert_section2.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section2.py, and the lesson pictures. Its data is different from the lessons'.
Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out, so the notes cannot disagree with the sheets."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section2 import XC, T, REM, LINK_BOX, CALC_BOX, RANGE_BOX, VER_BOX, CONS_BOX, FAKE, wb  # noqa: E402
from make_excel_advanced_section1 import sheet  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-2.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';globalThis.ExcelEntry=require(R+'excel-entry.js');globalThis.ExcelTables=require(R+'excel-tables.js');const T=globalThis.ExcelTeam=require(R+'excel-team.js');const A=globalThis.ExcelAdvanced=require(R+'excel-advanced.js');const X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(T.shown(d,0),d.names,T.other(d,0)),v={};
Object.keys(s.cells).forEach(k=>{v[k]=X.fmtValue(h.value(k),s.fmts[k],s.cells[k])});
console.log(JSON.stringify({cells:s.cells,vals:v,calc:d.calc||'automatic',old:s.old,er:s.er,spw:s.spw,prot:s.prot,lk:d.lk&&d.lk.open,src:d.fixed&&d.fixed.cells}))"""


def solve(sh, lines, shows=None):
    """The starter after its solution lines. shows: {"C2": "12"} is what a cell must show."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        assert got["vals"].get(key) == want, (key, got["vals"].get(key), want)
    out = {k: v for k, v in sh.items() if k not in ("open", "target", "state", "links", "sources")} | {"cells": got["cells"]}
    st = {}
    if got["calc"] != "automatic":
        st |= {"calc": got["calc"], "old": {k: v["v"] for k, v in (got["old"] or {}).items() if v["v"] is not None}}
    if got["er"]:
        st["ranges"] = got["er"]
    if got["prot"]:
        st |= {"prot": True, "spw": got["spw"]}
    if st:
        out["state"] = st
    if got["src"] and sh.get("other"):
        out["other"] = sh["other"] | {"cells": got["src"]}
        out["links"] = {"open": bool(got["lk"])}
    if "consol" in sh.get("adv", []):
        del out["adv"]   # the finished summary as a plain table, without the source sheets
    return out


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    out = {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
           "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel}
    if example:
        solve(example[2], [], example[4])   # the results that the text talks about
        out["example"] = {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]}
    return out | {"mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


W = {"A": 104, "B": 88, "C": 88, "D": 80}
CAMP = {"A1": "Item", "B1": "Cost", "A2": "Food", "B2": "310", "A3": "Bus", "B3": "180", "A4": "Tents", "B4": "95", "A5": "Total", "B5": "585"}
ROOMS = table(["Room", "Nights", "Price", "Income"], [["Sea view", "4", "80"], ["Garden", "6", "55"], ["Family", "3", "110"]]) | {f"D{r}": f"=B{r}*C{r}" for r in (2, 3, 4)}
SHIFT = table(["Day", "Kitchen", "Reception"], [["Mon", "Ada", "Tom"], ["Tue", "Ada", "Kim"], ["Wed", "Luis", "Tom"]])
CLUBS = [{"name": n, "cells": table(["Kit", "Lent"], rows), "bold": ["A1", "B1"], "widths": W} for n, rows in
         (("North", [["Boards", "7"], ["Suits", "9"]]), ("South", [["Suits", "4"], ["Fins", "5"], ["Boards", "3"]]))]
FORMS = [{"name": n, "cells": table(["Day", "Guests"], [["Sat", a], ["Sun", b]]), "bold": ["A1", "B1"], "widths": W} for n, a, b in (("May", "40", "35"), ("June", "52", "41"))]
CONCEPTS = [
    concept("links-to-other-workbooks", "Links to Other Workbooks",
            "<p>A link reads a cell in another file. You type the number once, and other files can use it.</p>",
            ["Source workbook", "Destination workbook", "Workbook link", "Full path", "Refresh", "Break link"],
            ["Open both files.", "In the destination, type = and click the cell in the source file. Press Enter.", "To fill the link down, delete its $ signs first.", "If the source was closed, use Data > Workbook Links > Refresh all.", "Before you send the file away, save a copy and break the links."],
            LINK_BOX,
            ("A school camp", "<p>Camp.xlsx is closed, and somebody has changed the price of the food. Click <strong>B3</strong> and read the full path. Then click <strong>Refresh all</strong>.</p>",
             wb({"A1": "Camp", "B1": "Amount", "A2": "Money paid", "B2": "700", "A3": "Costs", "B3": "='C:\\Team\\[Camp.xlsx]Costs'!$B$5", "A4": "Left", "B4": "=B2-B3"}, "[Camp.xlsx]Costs", "Report.xlsx", CAMP, new={"B2": "335", "B5": "610"}, open_=False, widths=W),
             ["At first, B3 shows 585, the last value that Excel read.", "After Refresh, it shows 610, and there is 90 left."], {"B3": "585", "B4": "115"}),
            [("=Camp.xlsx!B5", "The brackets and the sheet name are missing.", "=[Camp.xlsx]Costs!B5"), ("Renaming the source file", "The link looks for the old name.", "Keep the name, or change the source in Workbook Links")],
            [task("Easy", "The cost of the bus", "<p>In <strong>B2</strong>, make a link to the cost of the bus in <strong>[Camp.xlsx]Costs</strong>.</p>",
                  wb({"A1": "Bus", "A2": "Price"}, "[Camp.xlsx]Costs", "Letter.xlsx", CAMP, target=["B2"], widths=W), ["B2: =[Camp.xlsx]Costs!$B$3"], "<p>The bus is in row 3 of the source, so the link ends in $B$3. It shows 180.</p>", {"B2": "180"})], (1, 2, 3, 4)),
    concept("calculation-options", "Calculation Options",
            "<p>In Automatic, Excel works all the time. In Manual, it waits for you. That helps with very big files, but old answers can trick you.</p>",
            ["Automatic", "Partial", "Manual", "Calculate Now", "Calculate Sheet"],
            ["Go to Formulas > Calculation Options.", "Choose Manual before you change a lot of numbers in a slow file.", "Press F9 for every open file, or Shift + F9 for this sheet only.", "Look for the word Calculate at the bottom of the window. It means that some answers are old.", "Choose Automatic again when you finish."],
            CALC_BOX,
            ("A small hotel", "<p>This file is in Manual. Change <strong>B2</strong> to <strong>5</strong> and look at D2. Then press <kbd>F9</kbd>.</p>",
             sheet(ROOMS, 4, 6, adv=["calc"], widths=W, bold=["A1", "B1", "C1", "D1"], open=["B2"], target=["B2"], state={"calc": "manual"}),
             ["Before F9, D2 stays at 320.", "After F9, it shows 5 \u00d7 80 = 400."], {"D2": "320", "D4": "330"}),
            [("Typing the formula again because the answer is old", "The formula is fine. The file is in Manual.", "Press F9 or choose Automatic"), ("Sending a file that is still in Manual", "The next person sees old answers.", "Set it back to Automatic before you save")],
            [task("Medium", "Old answers", "<p>The income of the rooms is wrong. Find out why, and make every answer right for good. Change only a setting.</p>",
                  sheet(ROOMS, 4, 6, adv=["calc"], widths=W, bold=["A1", "B1", "C1", "D1"], state={"calc": "manual", "old": {"D2": "240", "D3": "110"}}), ["Calculation automatic"], "<p>The file was in Manual. In Automatic, D2 is 320 and D3 is 330.</p>", {"D2": "320", "D3": "330"})], (5, 6, 7, 8)),
    concept("ranges-that-others-can-edit", "Ranges That Others Can Edit",
            "<p>A protected sheet is closed to everyone. Allow Edit Ranges makes small doors in it, and each door can have its own key.</p>",
            ["Allow Edit Ranges", "Range title", "Range password", "Sheet password"],
            ["Check that the sheet is not protected and that the cells are locked.", "Select the cells and go to Review > Allow Edit Ranges > New.", "Type a title and a range password.", "Make a range for each team.", "Click Protect Sheet and type a different password, only for you."],
            RANGE_BOX,
            ("Who works when?", f"<p>The sheet is protected. The kitchen has the password <strong>kitchen1</strong>. Change <strong>B4</strong> to <strong>Ada</strong>. Then try to change C4.</p>{FAKE}",
             sheet(SHIFT, 3, 5, adv=["ranges"], widths=W, bold=["A1", "B1", "C1"], open=[f"{c}{r}" for r in range(1, 5) for c in "ABC"], words=["kitchen1", "desk1", "boss1"],
                   state={"prot": True, "spw": "boss1", "ranges": [{"title": "Kitchen", "box": "B2:B4", "pw": "kitchen1"}, {"title": "Reception", "box": "C2:C4", "pw": "desk1"}]}),
             ["kitchen1 opens only B2:B4.", "C4 asks for the password of the reception."], {"B4": "Luis"}),
            [("Unlocking the cells and giving them a range password", "An unlocked cell never asks for a password.", "Leave the cells locked"), ("One password for all the teams", "Then every team can change every range.", "One password for each range")],
            [task("Easy", "A range for the kitchen", f"<p>Make a range called <strong>Kitchen</strong> for <strong>B2:B4</strong>, with the password <strong>kitchen1</strong>. Then protect the sheet with <strong>boss1</strong>.</p>{FAKE}",
                  sheet(SHIFT, 3, 5, adv=["ranges"], widths=W, bold=["A1", "B1", "C1"], open=[f"{c}{r}" for r in range(1, 5) for c in "ABC"], words=["kitchen1", "boss1"]),
                  ["Edit range B2:B4 as Kitchen (kitchen1)", "Protect sheet (boss1)"], "<p>Add the range first. After that, protect the sheet, so that the range starts to work.</p>", {"B2": "Ada"})], (9, 10, 11, 12)),
    concept("versions-and-read-only-files", "Versions and Read-only Files",
            "<p>When many people use one file, somebody will change the wrong thing one day. You can go back to an earlier version, and you can ask people to only read the file.</p>",
            ["Version History", "Restore", "Always Open Read-Only", "Mark as Final", "Recover Unsaved Workbooks"],
            ["Keep shared files in OneDrive or SharePoint.", "To go back, open File > Info > Version History and click a version.", "Check it, then click Restore.", "To ask people not to change a file, use File > Info > Protect Workbook > Always Open Read-Only.", "If you closed a file without saving, look in File > Info > Manage Workbook soon."],
            VER_BOX, None,
            [("Using Mark as Final to hide pay data", "Anyone can click Edit Anyway, and everyone can read the file.", "Use a password to open"), ("Looking for Version History in a file on the desktop", "Excel keeps versions only in OneDrive or SharePoint.", "Save the file in OneDrive first")],
            [], (13, 14, 15, 16)),
    concept("consolidate", "Consolidate",
            "<p>Consolidate combines lists from several sheets. It can add, count, average, or find the biggest or smallest number.</p>",
            ["Consolidate", "By position", "By category", "All references", "Create links to source data"],
            ["Click the first cell for the summary.", "Go to Data > Consolidate and choose the function.", "Select the cells on the first sheet and click Add. Do this for every sheet.", "If the order is different, include the labels and tick Top row and Left column.", "Click OK and check one of the totals yourself."],
            CONS_BOX,
            ("Two surf clubs", "<p>Click <strong>A1</strong> and open <strong>Consolidate</strong>. Add <strong>North A1:B3</strong> and <strong>South A1:B4</strong>. Tick <strong>Top row</strong> and <strong>Left column</strong>.</p>",
             sheet({}, 3, 6, adv=["consol"], widths=W, target=["A1"], sources=CLUBS),
             ["Boards: 7 + 3 = 10. Suits: 9 + 4 = 13.", "Fins are only in the South club, so they have their own row with 5."], {}),
            [("Selecting only the numbers when the order is different", "Excel cannot see the labels, so it uses the position.", "Include the labels and tick both boxes"), ("Waiting for the summary to change by itself", "The numbers are values.", "Run Consolidate again, or use Create links to source data")],
            [task("Easy", "Weekend guests", "<p>The two sheets have the same layout. In <strong>B2:B3</strong>, show the biggest number of guests for each day. Use the function <strong>Max</strong>.</p>",
                  sheet({"A1": "Day", "B1": "Most", "A2": "Sat", "A3": "Sun"}, 3, 5, adv=["consol"], widths=W, bold=["A1", "B1"], target=["B2", "B3"], sources=FORMS),
                  ["Consolidate to B2: Max of May!B2:B3, June!B2:B3"], "<p>By position is enough here. The biggest numbers are 52 and 41, both in June.</p>", {"B2": "52", "B3": "41"}),
             task("Medium", "All the surf kit", "<p>Combine the two clubs at <strong>A1</strong> with their labels, so that you see the total for each kind of kit.</p>",
                  sheet({}, 3, 6, adv=["consol"], widths=W, target=["A1"], sources=CLUBS),
                  ["Consolidate to A1: Sum of North!A1:B3, South!A1:B4; top row, left column"], "<p>The rows are in a different order, so you need category. In Excel, the rows of the summary can be in another order.</p>", {"B2": "10", "B3": "13", "B4": "5"})], (17, 18, 19, 20, 21)),
]


def main():
    used = [t["term"] for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 2 Notes: Workbooks for a Team",
           "summary": "Notes for Excel Expert Section 2: links to other workbooks, calculation options, ranges that others can edit, versions, read-only files and Consolidate.",
           "concepts": CONCEPTS}
    (XC / "notes-2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-2.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
