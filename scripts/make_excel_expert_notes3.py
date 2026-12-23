"""Builds content/excel-expert/notes-3.json (Excel Expert, Section 3 notes). Run: python3 scripts/make_excel_expert_notes3.py  (after make_excel_expert_section3.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section3.py, and the lesson pictures. Its data (a made-up music school) is
different from the lessons'. Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section3 import XC, T, REM, HASH_BOX, FILTER_BOX, MIX_BOX, SORTBY_BOX, UNIQUE_BOX, KEEP_BOX, arr  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-3.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelEntry','entry'],['ExcelTables','tables'],['ExcelTeam','team'],['ExcelArrays','arrays'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced,X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(s.cells,d.names),v={};
for(let c=65;c<73;c++)for(let r=1;r<16;r++){const k=String.fromCharCode(c)+r;if(s.cells[k]||h.spill(k))v[k]=X.display(h.value(k))}
console.log(JSON.stringify({cells:s.cells,vals:v}))"""


def solve(sh, lines, shows=None):
    """The starter after its solution lines. shows: {"D2": ["36", "30"]} is what the cells must show from D2 down, and the cell after them must be empty; {"D2": "36"} is one cell."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        if isinstance(want, str):
            assert got["vals"].get(key) == want, (key, got["vals"].get(key), want)
            continue
        have = [got["vals"].get(f"{key[0]}{int(key[1:]) + n}") for n in range(len(want) + 1)]
        assert have == [*want, None], (key, have, want)
    return {k: v for k, v in sh.items() if k not in ("open", "target")} | {"cells": got["cells"]}


def terms(*words):
    return [{"term": w.split("|")[0], "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


W = {"A": 72, "B": 78, "C": 74, "D": 78, "E": 78, "F": 78, "G": 70}
FEES = [["Guitar", "6", "20"], ["Piano", "4", "25"], ["Drums", "3", "22"], ["Flute", "5", "18"]]
PUPILS = [["Aya", "Guitar", "Mon"], ["Bo", "Piano", "Tue"], ["Cleo", "Guitar", "Thu"], ["Dan", "Drums", "Mon"], ["Eli", "Piano", "Mon"], ["Fay", "Flute", "Thu"]]
LEVEL = [["Aya", "Guitar", "5"], ["Bo", "Piano", "2"], ["Cleo", "Guitar", "1"], ["Dan", "Drums", "4"], ["Eli", "Piano", "6"], ["Fay", "Flute", "3"]]
HOURS = [["Aya", "7"], ["Bo", "12"], ["Cleo", "4"], ["Dan", "9"], ["Eli", "15"]]
SALES = [["Strings", "30"], ["Sticks", "18"], ["Strings", "24"], ["Books", "45"], ["Strings", "12"], ["Books", "20"]]
BAND = ["Aya", "Bo", "Cleo", "Dan"]


def lst(head, rows, extra, cols, rows_, **kw):
    return arr(table(head, rows) | extra, cols, rows_, W, **kw)


def col_a(head, names):
    return {"A1": head} | {f"A{r}": n for r, n in enumerate(names, 2)}


CONCEPTS = [
    concept("one-formula-many-cells", "One Formula, Many Cells",
            "<p>One formula can work on a whole column and fill all the cells it needs. You never fill it down.</p>",
            ["Array", "Dynamic array formula", "Spill", "Spill range", "# (spill sign)", "#SPILL!"],
            ["Click the first cell and check that the cells under it are empty.", "Type = and drag over the whole column, not just one cell.", "Press Enter once. The answers spill down.", "To use all of them in another formula, write the first cell and #, such as D2#.", "To change or delete the answers, go to the first cell."],
            HASH_BOX,
            ("A music school", "<p>D2 multiplies the lessons by the price. Change <strong>B3</strong> to <strong>10</strong>. Which cells change?</p>",
             lst(["Class", "Lessons", "Price", "Cost"], FEES, {"D2": "=B2:B5*C2:C5", "F1": "Total", "F2": "=SUM(D2#)"}, 6, 7, open=["B3"], target=["B3"]),
             ["At first, the piano costs 4 × 25 = 100 and the total is 376.", "With 10 lessons, D3 shows 250 and F2 shows 526."], {"D2": ["120", "100", "66", "90"], "F2": "376"}),
            [("=B2*C2 when you want the whole list", "This gives only one answer.", "=B2:B5*C2:C5"), ("Typing in D4 to correct one answer", "Something is in the way then, so D2 shows #SPILL!.", "Change the formula in D2 or the numbers in the list")],
            [task("Easy", "Shorter lessons", "<p>Each price goes down by 3. In <strong>D2</strong>, show all the new prices with one formula.</p>",
                  lst(["Class", "Lessons", "Price", "New"], FEES, {}, 5, 7, target=["D2"]), ["D2: =C2:C5-3"], "<p>The range C2:C5 has four cells, so there are four answers.</p>", {"D2": ["17", "22", "19", "15"]}),
             task("Medium", "The cheapest class", "<p>In <strong>F2</strong>, show the smallest cost. Use the <strong>#</strong> sign.</p>",
                  lst(["Class", "Lessons", "Price", "Cost"], FEES, {"D2": "=B2:B5*C2:C5", "F1": "Smallest"}, 6, 7, target=["F2"]), ["F2: =MIN(D2#)"], "<p>D2# means D2:D5. The drums cost 66.</p>", {"F2": "66"})], (1, 2, 3, 4)),
    concept("filter-function", "FILTER",
            "<p>FILTER copies the rows that pass a test to a new place. When the data changes, the result changes too.</p>",
            ["FILTER", "Array|2", "Include", "If empty", "#CALC!"],
            ["Type =FILTER( and select the cells to show, without the headings.", "Type a comma and write the test for one column, with the same rows.", "Put text in quotation marks. Do not put them around numbers.", "Type a comma and what to show when there is nothing, such as \"None\".", "Close the bracket and press Enter."],
            FILTER_BOX,
            ("Who comes on Monday?", "<p>Change <strong>C3</strong> to <strong>Mon</strong>. Who joins the list?</p>",
             lst(["Name", "Class", "Day"], PUPILS, {"E1": "Monday", "E2": '=FILTER(A2:A7,C2:C7="Mon","None")'}, 5, 9, open=["C3"], target=["C3"]),
             ["At first, the list shows Aya, Dan and Eli.", "After the change, Bo is in the list too."], {"E2": ["Aya", "Dan", "Eli"]}),
            [("=FILTER(A2:A7,C2:C6=\"Mon\")", "The test has five rows, but the list has six.", "=FILTER(A2:A7,C2:C7=\"Mon\")"), ("=FILTER(A2:A7,C2:C7=Mon)", "Excel thinks that Mon is a name.", "Write \"Mon\" in quotation marks")],
            [task("Easy", "Guitar players", "<p>In <strong>E2</strong>, list the names and the days of the guitar players. Tip: show columns A to C. If there are none, show None.</p>",
                  lst(["Name", "Class", "Day"], PUPILS, {"E1": "Name", "F1": "Class", "G1": "Day"}, 7, 9, target=["E2"]), ['E2: =FILTER(A2:C7,B2:B7="Guitar","None")'], "<p>Aya comes on Monday and Cleo on Thursday.</p>", {"E2": ["Aya", "Cleo"], "G2": ["Mon", "Thu"]}),
             task("Medium", "A class with nobody in it", "<p><strong>E2</strong> looks for people who play the harp and shows an error. Change the formula, so that it shows <strong>Nobody</strong>.</p>",
                  lst(["Name", "Class", "Day"], PUPILS, {"E1": "Harp", "E2": '=FILTER(A2:A7,B2:B7="Harp")'}, 5, 9, open=["E2"], target=["E2"]), ['E2: =FILTER(A2:A7,B2:B7="Harp","Nobody")'], "<p>#CALC! means that no row passes and that If empty is missing.</p>", {"E2": ["Nobody"]})], (5, 6, 7, 8)),
    concept("filter-with-two-conditions", "FILTER with Two Conditions",
            "<p>Join two tests with * when both must be true. Use + when one is enough.</p>",
            ["* (and)", "+ (or)", "1 and 0", "Test in brackets"],
            ["Write each test in its own brackets.", "Ask yourself: must both be true, or is one enough?", "Put * between the tests for and.", "Put + between the tests for or.", "Add If empty at the end."],
            MIX_BOX,
            ("Level 3 or higher in guitar", "<p>Change the <strong>*</strong> in <strong>E2</strong> to <strong>+</strong>. Why does the list get longer?</p>",
             lst(["Name", "Class", "Level"], LEVEL, {"E1": "Names", "E2": '=FILTER(A2:A7,(B2:B7="Guitar")*(C2:C7>=3),"None")'}, 5, 9, open=["E2"], target=["E2"]),
             ["With *, only Aya plays the guitar and has level 3 or higher.", "With +, everybody who plays the guitar <strong>or</strong> has level 3 or higher is in the list. Only Bo is not."], {"E2": ["Aya"]}),
            [("B2:B7=\"Guitar\"*C2:C7>=3", "Excel multiplies before it compares.", "(B2:B7=\"Guitar\")*(C2:C7>=3)"), ("AND(B2:B7=\"Guitar\",C2:C7>=3)", "AND gives one answer for the whole list.", "Use * between the tests")],
            [task("Medium", "Two classes together", "<p>The drums and the flute share a concert. In <strong>E2</strong>, list the names of everybody in these two classes.</p>",
                  lst(["Name", "Class", "Level"], LEVEL, {"E1": "Concert"}, 5, 9, target=["E2"]), ['E2: =FILTER(A2:A7,(B2:B7="Drums")+(B2:B7="Flute"),"None")'], "<p>Nobody is in both classes, so use +. The list shows Dan and Fay.</p>", {"E2": ["Dan", "Fay"]}),
             task("Challenge", "In the middle", "<p>In <strong>E2</strong>, list the names of the people with a level <strong>from 2 to 4</strong>.</p>",
                  lst(["Name", "Class", "Level"], LEVEL, {"E1": "Middle"}, 5, 9, target=["E2"]), ['E2: =FILTER(A2:A7,(C2:C7>=2)*(C2:C7<=4),"None")'], "<p>The level must be 2 or more <strong>and</strong> 4 or less.</p>", {"E2": ["Bo", "Dan", "Fay"]})], (9, 10, 11)),
    concept("sort-and-sortby", "SORT and SORTBY",
            "<p>Both put a list in order in new cells. SORT uses the number of a column. SORTBY uses another list.</p>",
            ["SORT", "Sort index", "Sort order", "SORTBY"],
            ["Decide what you want to see: the whole list, or only one column?", "For the whole list, use SORT with the number of the column.", "To show one column in the order of another column, use SORTBY.", "Add -1 for largest first or Z to A.", "Leave empty cells under the formula for the answers."],
            SORTBY_BOX,
            ("Hours of practice", "<p>D2 lists the names, with the most hours first. Change <strong>B4</strong> to <strong>20</strong>. Where does Cleo go?</p>",
             lst(["Name", "Hours"], HOURS, {"D1": "Most first", "D2": "=SORTBY(A2:A6,B2:B6,-1)"}, 5, 8, open=["B4"], target=["B4"]),
             ["At first, Eli is at the top with 15 hours and Cleo is last.", "With 20 hours, Cleo goes to the top."], {"D2": ["Eli", "Bo", "Dan", "Aya", "Cleo"]}),
            [("=SORT(A2:B6,-1)", "The second part is the column, so Excel looks for column -1.", "=SORT(A2:B6,2,-1)"), ("=SORTBY(A2:A6,B2:B5,-1)", "The lists have different lengths, so you see #VALUE!.", "=SORTBY(A2:A6,B2:B6,-1)")],
            [task("Easy", "The whole list", "<p>In <strong>D2</strong>, show the names <strong>and</strong> the hours, with the fewest hours first. Use SORT.</p>",
                  lst(["Name", "Hours"], HOURS, {"D1": "Name", "E1": "Hours"}, 5, 8, target=["D2"]), ["D2: =SORT(A2:B6,2)"], "<p>The hours are in column 2. Smallest first is normal, so you can leave out the 1.</p>", {"D2": ["Cleo", "Aya", "Dan", "Bo", "Eli"], "E2": ["4", "7", "9", "12", "15"]}),
             task("Medium", "Beginners first", "<p>In <strong>E2</strong>, list only the <strong>classes</strong> (column B), in the order of the level, lowest first.</p>",
                  lst(["Name", "Class", "Level"], LEVEL, {"E1": "Class"}, 5, 9, target=["E2"]), ["E2: =SORTBY(B2:B7,C2:C7)"], "<p>The levels 1 to 6 decide the order, but you do not see them.</p>", {"E2": ["Guitar", "Piano", "Flute", "Drums", "Guitar", "Piano"]})], (12, 13, 14, 15)),
    concept("unique-function", "UNIQUE",
            "<p>UNIQUE takes the repeats out of a list. With SORT and SUMIFS, it makes a report that grows by itself.</p>",
            ["UNIQUE", "Exactly once", "Nested functions"],
            ["Type =UNIQUE( and select one column, without the heading.", "Put SORT around it for A to Z.", "For values with no repeat at all, add ,,TRUE.", "To add up the numbers for each value, use SUMIFS with the # sign.", "Do you see a value twice? Look for extra spaces."],
            UNIQUE_BOX,
            ("The school shop", "<p>D2 lists each product once, and E2 adds up its sales. Change <strong>A3</strong> to <strong>Picks</strong>.</p>",
             lst(["Item", "Paid"], SALES, {"D1": "Item", "E1": "Total", "D2": "=SORT(UNIQUE(A2:A7))", "E2": "=SUMIFS(B2:B7,A2:A7,D2#)"}, 5, 9, open=["A3"], target=["A3"]),
             ["At first: Books 65, Sticks 18 and Strings 66.", "Picks takes the place of Sticks, with the same 18. Both formulas change at once."], {"D2": ["Books", "Sticks", "Strings"], "E2": ["65", "18", "66"]}),
            [("=UNIQUE(A2:A7,TRUE)", "TRUE is in the second place, so Excel compares columns.", "=UNIQUE(A2:A7,,TRUE)"), ("=UNIQUE(SORT(A2:A7)", "One bracket is missing at the end.", "Count the brackets: every ( needs one )")],
            [task("Easy", "How many classes?", "<p>In <strong>E2</strong>, count how many <strong>different</strong> classes there are. Use one formula.</p>",
                  lst(["Name", "Class", "Day"], PUPILS, {"E1": "Classes"}, 5, 9, target=["E2"]), ["E2: =COUNTA(UNIQUE(B2:B7))"], "<p>UNIQUE works first and makes a list of four classes. COUNTA counts them.</p>", {"E2": "4"}),
             task("Medium", "Classes with one person", "<p>In <strong>E2</strong>, list the classes that have only <strong>one</strong> person.</p>",
                  lst(["Name", "Class", "Day"], PUPILS, {"E1": "One person"}, 5, 9, target=["E2"]), ["E2: =UNIQUE(B2:B7,,TRUE)"], "<p>Guitar and Piano appear two times, so they are left out.</p>", {"E2": ["Drums", "Flute"]})], (16, 17, 18, 24)),
    concept("sequence-and-randarray", "SEQUENCE and RANDARRAY",
            "<p>SEQUENCE makes numbers in order. RANDARRAY makes random numbers for games, test data and prize draws.</p>",
            ["SEQUENCE", "Rows and columns", "Start and step", "RANDARRAY", "Whole number"],
            ["For numbers in order: =SEQUENCE(rows, columns, start, step).", "For random numbers: =RANDARRAY(rows, columns, smallest, biggest, TRUE).", "Press F9 for new random numbers.", "To keep them, copy the cells and paste them as values in the same place.", "For a random order of names, put RANDARRAY inside SORTBY."],
            KEEP_BOX,
            ("Who plays first?", "<p>Four people play in a concert. C2 gives the places and D2 gives a random order. Click <strong>Calculate Now</strong> a few times.</p>",
             arr(col_a("Name", BAND) | {"C1": "Place", "D1": "Player", "C2": "=SEQUENCE(4)", "D2": "=SORTBY(A2:A5,RANDARRAY(4))"}, 4, 7, W, adv=["calc", "arrays"]),
             ["The places are always 1 to 4.", "The order of the names changes every time, but each name is there once."], {"C2": ["1", "2", "3", "4"]}),
            [("=SEQUENCE(1,5) for a list that goes down", "This makes 1 row and 5 columns.", "=SEQUENCE(5)"), ("Showing the winner while the formula is still there", "The next change on the sheet picks a new winner.", "Paste the result as values first")],
            [task("Easy", "Room numbers", "<p>The music rooms are 210, 220, 230 and 240. In <strong>A2</strong>, make this list with one formula.</p>",
                  arr({"A1": "Room"}, 4, 7, W, target=["A2"]), ["A2: =SEQUENCE(4,1,210,10)"], "<p>4 rows, 1 column, start at 210 and add 10 each time.</p>", {"A2": ["210", "220", "230", "240"]}),
             task("Medium", "A block of seats", "<p>In <strong>A2</strong>, number the seats in the hall: <strong>3 rows</strong> with <strong>5 seats</strong> each, from 1 to 15.</p>",
                  arr({"A1": "Seats"}, 6, 7, W, target=["A2"]), ["A2: =SEQUENCE(3,5)"], "<p>The first row is 1 to 5, the next row is 6 to 10, and the last row is 11 to 15.</p>", {"A2": ["1", "6", "11"], "E2": ["5", "10", "15"]})], (19, 20, 21, 22, 23)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k.split("|")[0], v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 3 Notes: Dynamic Arrays",
           "summary": "Notes for Excel Expert Section 3: formulas that spill, the # sign, FILTER, SORT, SORTBY, UNIQUE, SEQUENCE and RANDARRAY.",
           "concepts": CONCEPTS}
    (XC / "notes-3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-3.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
