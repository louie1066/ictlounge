"""Builds content/excel-expert/notes-5.json (Excel Expert, Section 5 notes). Run: python3 scripts/make_excel_expert_notes5.py  (after make_excel_expert_section5.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section5.py, and the lesson pictures. Its data (a made-up city car park) is
different from the lessons'. Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section5 import XC, T, REM, TRACE_BOX, MAC_BOX, CHECK_BOX, WATCH_BOX, LOOP_BOX, TR, EV, ER, WA, LO, grid, at  # noqa: E402
from make_excel_advanced_section2 import table, filled  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-5.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelEntry','entry'],['ExcelTables','tables'],['ExcelTeam','team'],['ExcelArrays','arrays'],['ExcelFunctions','functions'],['ExcelAudit','audit'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced,X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(s.cells,d.names),v={};
for(const k in s.cells)v[k]=X.display(h.value(k));
console.log(JSON.stringify({cells:s.cells,vals:v,watch:d.watch.map(w=>w.k),named:d.names,flags:Object.keys(globalThis.ExcelAudit.flags(d,0)),loops:globalThis.ExcelAudit.loops(d,0)}))"""


def solve(sh, lines, shows=None, left=()):
    """The starter after its solution lines. shows: {"D2": "36"}. left: the cells that may still have a green triangle or be in a loop."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        assert got["vals"].get(key) == want, (key, got["vals"].get(key), want)
    assert sorted(got["loops"] + (got["flags"] if ER in sh["adv"] else [])) == sorted(left), (got["loops"], got["flags"])
    return {k: v for k, v in sh.items() if k not in ("open", "target", "state")} | {"cells": got["cells"]} | ({"state": sh.get("state", {}) | {"watch": got["watch"]}} if got["watch"] else {}) | ({"named": got["named"]} if got["named"] else {})


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4], example[5] if len(example) > 5 else ())   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


W = {"A": 82, "B": 62, "C": 62, "D": 66, "E": 74}
WP = {"A": 120, "B": 74, "C": 40}
HEAD = ["Day", "Cars", "Price"]
CARS = [["Mon", "40", "5"], ["Tue", "30", "5"], ["Wed", "50", "4"], ["Thu", "20", "6"]]
PARK = table(HEAD, CARS) | {"D1": "Income", "A6": "All", "D6": "=SUM(D2:D5)"} | filled("D", "=B{r}*C{r}", 2, 5)   # 200, 150, 200, 120: 670

CONCEPTS = [
    concept("trace-precedents-and-dependents", "Trace Precedents and Dependents",
            "<p>Arrows show how the cells on a sheet work together. Use them before you change or delete something.</p>",
            ["Precedent", "Dependent", "Tracer arrow", "Remove Arrows"],
            ["Click the cell you want to know about.", "Click Trace Precedents to see the cells that it uses.", "Click Trace Dependents to see the formulas that need it.", "Click the same button again for one more level.", "Click Remove Arrows when you have finished."],
            TRACE_BOX,
            ("A city car park", "<p>Click <strong>D6</strong> and click <strong>Trace Precedents</strong> two times. Then click <strong>C3</strong> and click <strong>Trace Dependents</strong>.</p>",
             grid(PARK, 5, 7, W, TR, target=["D6", "C3"]), ["D6 uses D2:D5, and these cells use the cars and the prices.", "Only D3 uses C3. The total in D6 needs D3, so it needs C3 too."], {"D6": "670"}),
            [("You delete a cell because it looks old.", "A formula on the sheet can still need it.", "Click it and use Trace Dependents first."), ("You trace the cell that shows #DIV/0! only one time.", "The error can start one level further back.", "Click Trace Precedents again and follow the red arrow.")],
            [task("Easy", "Two levels", "<p>Show <strong>two levels</strong> of precedents for <strong>D6</strong>.</p>", grid(PARK, 5, 7, W, TR, target=["D6"]), ["Trace precedents D6 x2"], "<p>The first click shows D2:D5. The second click shows columns B and C.</p>", {"D6": "670"}),
             task("Medium", "Where does the error start?", "<p>B6 shows an error. Follow the red arrow. Type <strong>7</strong> in the cell that is empty.</p>",
                  grid({"A1": "One week", "B1": "Value", "A2": "Income", "B2": "840", "A3": "Days", "A4": "Income a day", "B4": "=B2/B3", "A5": "Costs a day", "B5": "45", "A6": "Profit a day", "B6": "=B4-B5"}, 3, 7, WP, TR, open=["B3"], target=["B6"]),
                  ["B3: 7"], "<p>The red arrow goes from B4 to B6. B4 divides by B3, and B3 was empty.</p>", {"B4": "120", "B6": "75"})], (1, 2, 3, 4)),
    concept("evaluate-formula", "Evaluate Formula",
            "<p>Evaluate Formula is like a slow-motion film of a formula. You see every step.</p>",
            ["Evaluate Formula", "Underlined part", "Step In", "Restart"],
            ["Click a cell with a formula.", "Click Evaluate Formula.", "Look at the underlined part. It is next.", "Click Evaluate again and again, and stop when a result looks wrong.", "Use Step In to look inside a cell."],
            MAC_BOX,
            ("Day tickets and night tickets", "<p>Evaluate <strong>B5</strong>. Which sum does Excel do first?</p>",
             grid({"A1": "One day", "B1": "Value", "A2": "Day cars", "B2": "30", "A3": "Night cars", "B3": "10", "A4": "Ticket", "B4": "6", "A5": "Income", "B5": "=(B2+B3)*B4"}, 3, 6, WP, EV, target=["B5"]),
             ["The brackets come first: 30+10 is 40.", "Then 40*6 is 240."], {"B5": "240"}),
            [("=B2+B3*B4", "Excel multiplies first, so only the night cars pay.", "=(B2+B3)*B4"), ("=B2-B3/2 for half of the difference", "Excel divides B3 by 2 first.", "=(B2-B3)/2")],
            [task("Easy", "Go to the end", "<p>Evaluate <strong>D2</strong> to the end. What is the last sum before the answer?</p>",
                  grid({"A1": "Day", "B1": "Cars", "C1": "Price", "D1": "Income", "A2": "Fri", "B2": "60", "C2": "5", "D2": "=B2*C2-20"}, 5, 4, W, EV, target=["D2"]), ["Evaluate D2"], "<p>60*5 gives 300. The last sum is 300-20.</p>", {"D2": "280"}),
             task("Medium", "The tax goes wrong", "<p>The price with tax should be (income + fee) × 1.2. Evaluate <strong>B5</strong> and fix the formula.</p>",
                  grid({"A1": "One car", "B1": "Value", "A2": "Income", "B2": "10", "A3": "Fee", "B3": "2", "A4": "Tax", "B4": "1.2", "A5": "With tax", "B5": "=B2+B3*B4"}, 3, 6, WP, EV, open=["B5"], target=["B5"]), ["B5: =(B2+B3)*B4"], "<p>Without brackets, Excel works out 2*1.2 first. The right answer is 12*1.2 = 14.4.</p>", {"B5": "14.4"})], (5, 6, 7, 8)),
    concept("error-checking-rules", "Error Checking Rules",
            "<p>Excel checks your formulas all the time. A green triangle asks you to look again.</p>",
            ["Green triangle", "Inconsistent formula", "Omits adjacent cells", "Number stored as text", "Ignore Error"],
            ["Click a cell with a green triangle.", "Click the warning sign and read the first line.", "Read the formula, and compare it with its neighbours.", "Choose the fix, or choose Ignore Error if the cell is right.", "Check the total after each fix."],
            CHECK_BOX,
            ("Three triangles", "<p>Click each cell with a green triangle, and then the warning sign. What is wrong?</p>",
             grid(PARK | {"B3": "'30", "D4": "=B4+C4", "D6": "=SUM(D2:D4)"}, 5, 7, W, ER, open=["B3", "D4", "D6"], target=["B3", "D4", "D6"]),
             ["B3 holds a number stored as text.", "D4 adds, but the formulas above and below multiply.", "D6 misses D5."], {"D4": "54"}, ["B3", "D4", "D6"]),
            [("You choose Ignore Error for every triangle.", "Real mistakes stay in the workbook.", "Read the formula first."), ("You think a sheet with no triangles has no mistakes.", "Excel does not see a typed number or a wrong price.", "Check a few answers yourself.")],
            [task("Easy", "Text numbers", "<p>The total in <strong>B6</strong> is too low. Change the numbers in <strong>B2 to B5</strong> that are stored as text.</p>",
                  grid(table(HEAD[:2], [c[:2] for c in CARS]) | {"B3": "'30", "B5": "'20", "A6": "All", "B6": "=SUM(B2:B5)"}, 4, 7, W, ER, open=at("B", 2, 5), target=["B3", "B5"]), ["Convert B2:B5 to number"], "<p>B3 and B5 were text, so SUM left them out: 90 becomes 140.</p>", {"B6": "140"}),
             task("Medium", "Fix two formulas", "<p>Fix the two cells with a green triangle in column D.</p>",
                  grid(PARK | {"D3": "=B3*5+C3", "D6": "=SUM(D2:D4)"}, 5, 7, W, ER, open=["D3", "D6"], target=["D3", "D6"]), ["D3: =B3*C3", "D6: =SUM(D2:D5)"], "<p>D3 must match D2 and D4. D6 must go down to D5.</p>", {"D3": "150", "D6": "670"})], (9, 10, 11, 12)),
    concept("watch-window", "Watch Window",
            "<p>The Watch Window shows important cells while you work on another part of the workbook.</p>",
            ["Watch Window", "Watch", "Add Watch", "Delete Watch"],
            ["Click the cell that matters, such as a total.", "Click Watch Window and then Add Watch.", "Check the cell and click Add.", "Go to another place and change a number.", "Look at the value in the box."],
            WATCH_BOX,
            ("What if the price goes up?", "<p>The total in D6 is in the Watch Window. Change <strong>C2</strong> to <strong>6</strong>.</p>",
             grid(PARK, 5, 7, W, WA, open=["C2"], target=["C2"], state={"watch": ["D6"]}), ["At first, the total is 670.", "With a price of 6 on Monday, it is 710."], {"D6": "670"}),
            [("You watch twenty cells.", "You cannot see which one matters.", "Watch only the totals."), ("You think Delete Watch deletes the cell.", "It takes out only the line in the box.", "Use the Delete key to clear a cell.")],
            [task("Easy", "Your first watch", "<p>Add a watch for <strong>D6</strong>. Then change the cars on Thursday in <strong>B5</strong> to <strong>45</strong>.</p>",
                  grid(PARK, 5, 7, W, WA, open=["B5"], target=["D6", "B5"]), ["Add watch D6", "B5: 45"], "<p>25 more cars at a price of 6 bring in 150 more.</p>", {"D6": "820"}),
             task("Medium", "A clear name", "<p>Give <strong>D6</strong> the name <strong>Week_income</strong> in the Name Box. Add a watch for it. Then delete the watch for <strong>D2</strong>.</p>",
                  grid(PARK, 5, 7, W, WA, names=True, target=["D6"], state={"watch": ["D2"]}), ["Name D6 as Week_income", "Add watch D6", "Delete watch D2"], "<p>The Watch Window has one line, and its name says what it is.</p>", {"D6": "670"})], (13, 14, 15, 16)),
    concept("circular-references", "Circular References",
            "<p><span class=\"xl-beyond\">Beyond the exam</span> A formula in a loop needs its own answer, so Excel can never finish it.</p>",
            ["Circular reference", "Indirect loop", "Status bar", "Iterative calculation"],
            ["Read the warning and click OK.", "Look at the status bar. It names a cell in the loop.", "Read the formula in that cell. Does it use its own cell?", "If not, use Trace Precedents to follow the loop.", "Change one formula so that the circle is broken."],
            LOOP_BOX,
            ("The total that shows 0", "<p>Look at the status bar. Then change <strong>B6</strong> to <strong>=SUM(B2:B5)</strong>.</p>",
             grid(table(HEAD[:2], [c[:2] for c in CARS]) | {"A6": "All", "B6": "=SUM(B2:B6)"}, 4, 7, W, LO, open=["B6"], target=["B6"]), ["At first, B6 uses its own cell.", "With the right range, it shows 140."], {"B6": "0"}, ["B6"]),
            [("=SUM(D2:D6) in D6", "The total includes its own cell.", "=SUM(D2:D5)"), ("You turn on iterative calculation to stop the warning.", "The mistake is still there, but you cannot see it.", "Fix the formula.")],
            [task("Easy", "A row that uses itself", "<p>One income uses its own cell. Find it and fix it. The income is cars × price.</p>",
                  grid(PARK | {"D3": "=B3*D3"}, 5, 7, W, LO, open=at("D", 2, 5), target=at("D", 2, 5)), ["D3: =B3*C3"], "<p>D3 used D3. The price is in C3.</p>", {"D3": "150", "D6": "670"}),
             task("Challenge", "The gift to the school", "<p>The car park gives <strong>20%</strong> of its profit to a school. The profit is the income minus the costs. The money that is left is the profit minus the gift.</p><p>Fix <strong>B5</strong>, so that the loop is broken.</p>",
                  grid({"A1": "One month", "B1": "Value", "A2": "Income", "B2": "3000", "A3": "Costs", "B3": "1000", "A4": "Profit", "B4": "=B2-B3", "A5": "Gift", "B5": "=B6*20%", "A6": "Left", "B6": "=B4-B5"}, 3, 7, WP, TR, LO, open=["B5"], target=["B5"]), ["B5: =B4*20%"], "<p>The gift needs the profit in B4, not the money that is left in B6.</p>", {"B5": "400", "B6": "1600"})], (17, 18, 19, 20)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:21]), "every approved card and Remember sentence is used once (21 and 22 are in the project)"
    out = {"title": "Section 5 Notes: Find and Fix Errors",
           "summary": "Notes for Excel Expert Section 5: tracer arrows, Evaluate Formula, green triangles, the Watch Window and circular references.",
           "concepts": CONCEPTS}
    (XC / "notes-5.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-5.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
