"""Builds content/excel-course/notes-6.json (Excel Basic, Section 6 notes). Run: python3 scripts/make_excel_notes6.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section6.py.
Every practice sheet can be sorted and filtered ("sort": true). A solution is worked out here by sorting or filtering the starter as Excel
would; a filtered solution is shown as a locked sheet with its rows hidden (generate.py, pc_sheet_solution). Each practice task keeps the
solution line it was made from in OPS, so the build can check the solution against js/excel-course.js (see check_with_engine)."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section5 import each  # noqa: E402
from make_excel_section6 import T, REM, SORT_BOX, NUM_SORT_BOX, SORTBOX_BOX, FILTER_BOX, NUMFILTER_BOX, table, bold_head  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = {
    "az": img("sort-a-to-z", "A list of six names before and after sorting. Before: Zara, Leo, Amir, Ella, Kofi, Mia. After Sort A to Z: Amir, Ella, Kofi, Leo, Mia, Zara. An arrow shows that A to Z is ascending and Z to A is descending"),
    "tab": img("data-tab-sort-filter", "The Sort and Filter group on Excel's Data tab, with the buttons Sort A to Z, Sort Z to A, Sort, Filter and Clear labelled. Below, a table whose bold header row Name and Club stays at the top while the rows under it are sorted"),
    "nums": img("sort-numbers", "A column of scores, 14, 9, 20, 12, 17 and 11, sorted two ways. Smallest to Largest gives 9, 11, 12, 14, 17, 20. Largest to Smallest gives 20, 17, 14, 12, 11, 9, so the top score is first"),
    "text": img("numbers-stored-as-text", "A column of scores where 12 lines up on the left because it is stored as text. After Sort Smallest to Largest the real numbers 9, 11, 14, 17, 20 come first, and the text 12 is left at the bottom"),
    "mix": img("sort-mixing-rows", "Two results of sorting a table of names and points by points. Wrong: only the Points column was sorted, so Ana now has 18 points, which belong to Ben. Right: the whole table was sorted, so each name kept its own points"),
    "box": img("sort-box", "The Sort box: Sort by Points, Order Largest to Smallest, and a ticked box My data has headers, with OK and Cancel buttons. Beside it, the yellow row for Ben moves to the top with its fill"),
    "arrows": img("filter-arrows", "A sports day table with filter arrows in the header row. The Event column is filtered to Relay, so its arrow shows a funnel. Only rows 3, 5 and 8 show, their row numbers are blue, and the hidden rows are skipped"),
    "numf": img("number-filters", "The filter arrow menu of the Points column: Sort Smallest to Largest, Sort Largest to Smallest, Clear Filter From Points, and Number Filters with Greater Than Or Equal To 8. Below, five rows with 8 or more points are showing, and the SUM total underneath still shows 62"),
}
OPS = {}   # practice title -> the solution line it was made from (checked against the engine, not written to the JSON)


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def sheet(cells, cols, rows, fmt=None, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows, "sort": True}
    if fmt:
        s["fmt"] = fmt
    s.update(kw)
    return s


def key(v, desc):
    """Excel's sort order for one value: numbers, then text (capitals do not matter); empty cells always last."""
    if v == "":
        return (2, 0)
    try:
        n = float(v.replace(",", ""))
        return (0, -n if desc else n)
    except ValueError:
        pass
    if "/" in v:   # a date typed day first, such as 19/06/2027
        d, m, y = (int(x) for x in v.split("/"))
        n = y * 400 + m * 32 + d
        return (0, -n if desc else n)
    return (1, "".join(chr(0x10FFFF - ord(ch)) for ch in v.lower()) if desc else v.lower())


def sort_rows(cells, fmt, cols, nrows, by, desc):
    """The starter sorted by column `by` (rows 2 to nrows), whole rows with their formats, as Excel does (a stable sort)."""
    rows = list(range(2, nrows + 1))
    order = sorted(rows, key=lambda r: key(cells.get(f"{by}{r}", ""), desc))
    out, fout = {k: v for k, v in cells.items() if int(k[1:]) == 1}, {k: v for k, v in (fmt or {}).items() if int(k[1:]) == 1}
    for to, frm in zip(rows, order):
        for c in range(cols):
            L = chr(65 + c)
            if f"{L}{frm}" in cells:
                out[f"{L}{to}"] = cells[f"{L}{frm}"]
            if f"{L}{frm}" in (fmt or {}):
                fout[f"{L}{to}"] = fmt[f"{L}{frm}"]
    return out, fout


def sorted_task(level, title, task, cells, cols, nrows, by, desc, words, explain, fmt=None, widths=None):
    out, fout = sort_rows(cells, fmt, cols, nrows, by, desc)
    OPS[title] = f"Sort A2:{chr(64 + cols)}{nrows} by {by}: {words}"
    extra = {"widths": widths} if widths else {}
    sol = {"cells": out, "cols": cols, "rows": nrows, **({"fmt": fout} if fout else {}), **extra}
    return {"level": level, "title": title, "task": task, "starter": sheet(cells, cols, nrows, fmt, **extra), "solution": sol, "explain": explain}


def filter_task(level, title, task, cells, cols, nrows, crit, lines, explain, fmt=None, widths=None):
    OPS[title] = "\n".join(lines)
    extra = {"widths": widths} if widths else {}
    sol = {"cells": cells, "cols": cols, "rows": nrows, "fmt": fmt or bold_head(cols), "filter": {"box": f"A1:{chr(64 + cols)}{nrows}", "crit": crit}, **extra}
    return {"level": level, "title": title, "task": task, "starter": sheet(cells, cols, nrows, fmt, **extra), "solution": sol, "explain": explain}


PETS = table(["Pet", "Owner"], [["Rabbit", "Sam"], ["Dog", "Lea"], ["Cat", "Tom"], ["Hamster", "Ana"]])
FRUIT = table(["Fruit", "Stock"], [["banana", 12], ["Apple", 5], ["cherry", 8], ["apricot", 3]])
LAPS = table(["Runner", "Laps"], [["Ana", 8], ["Ben", 6], ["Cai", 9], ["Dee", 7]])
PRICES = table(["Item", "Price"], [["Pen", 1.5], ["Bag", 24], ["Book", 7.99], ["Ruler", 0.8]])
EVENTS = table(["Event", "Date"], [["Fair", "19/06/2027"], ["Picnic", "05/06/2027"], ["Quiz", "12/05/2027"], ["Disco", "03/07/2027"]])
TEAM = table(["Name", "Team", "Points"], [["Ana", "Red", 12], ["Ben", "Blue", 18], ["Cai", "Gold", 7], ["Dee", "Red", 15]])
CLASS = table(["Name", "House", "Points"], [["Kim", "Oak", 14], ["Lou", "Ash", 9], ["Max", "Elm", 11], ["Nia", "Ash", 16], ["Oli", "Oak", 10]])
SHELTER = table(["Pet", "Name", "Age"], [["Dog", "Rex", 4], ["Cat", "Tia", 2], ["Dog", "Bo", 11], ["Rabbit", "Pip", 1], ["Cat", "Moss", 9], ["Dog", "Fudge", 6]])
SPORTS = table(["Name", "Event", "Points"], [["Ana", "Sprint", 8], ["Ben", "Relay", 6], ["Cai", "Long jump", 9], ["Dee", "Relay", 10],
                                             ["Eli", "Sprint", 5], ["Fay", "Long jump", 7], ["Gus", "Relay", 8], ["Hana", "Sprint", 9]])
H2, H3 = bold_head(2), bold_head(3)
W3 = {"A": 70, "B": 90, "C": 70}

CONCEPTS = [
    {"id": "sort-text", "lesson": "sort-text-a-to-z", "title": "Sort text A to Z and Z to A",
     "intro": "<p>To <strong>sort</strong> a table is to put its rows in order by one column. <strong>Ascending</strong> order goes A to Z, and "
              "<strong>descending</strong> order goes Z to A. A bold <strong>header row</strong> stays at the top.</p>",
     "terms": terms("Sort", "Ascending", "Descending", "Header row"),
     "steps": ["Click one cell in the column you want to sort by. You do not need to select the whole table.",
               "Click Data > Sort & Filter > Sort A to Z, or Sort Z to A.",
               "Check that the header row is still at the top and every row moved as a whole.",
               "If something went wrong, press Ctrl + Z straight away."],
     "images": [IMG["az"], IMG["tab"]],
     "example": {"excel": SORT_BOX, "title": "Pets in order",
                 "intro": "<p>Click A2 and click A\u2192Z, then click B2 and click Z\u2192A. Watch each owner stay next to their pet.</p>",
                 "sheet": sheet(PETS, 2, 5, H2),
                 "explain": ["Sort A to Z puts Cat first and Rabbit last.", "Sort Z to A on Owner puts Tom first.", "Row 1 stays at the top because it is bold."]},
     "mistakes": [{"wrong": "Selecting just the column of names and sorting", "why": "The other columns may not move, so rows get mixed up.", "right": "Click one cell in the column, and let Excel find the table"},
                  {"wrong": "A header row that looks like the data", "why": "Excel may sort the headings in among the data.", "right": "Make the header row bold, or tick My data has headers in the Sort box"},
                  {"wrong": "Expecting capitals to come first", "why": "Excel sorts without caring about capitals: apple and Apple are the same.", "right": "Use the same style of capitals in a column, so it looks neat"}],
     "practice": [
         sorted_task("Easy", "Pets A to Z", "<p>Sort the table by <strong>Pet</strong>, <strong>A to Z</strong>.</p>", PETS, 2, 5, "A", False, "A to Z",
                     "<p>Click a pet, such as A2, then click A\u2192Z. Cat comes first and Rabbit last.</p>", fmt=H2),
         sorted_task("Medium", "Owners Z to A", "<p>Sort the table by <strong>Owner</strong>, <strong>Z to A</strong>.</p>", PETS, 2, 5, "B", True, "Z to A",
                     "<p>Click an owner, such as B2, then click Z\u2192A. Tom is first, and each pet moved with its owner.</p>", fmt=H2),
         sorted_task("Challenge", "Capitals do not matter", "<p>Sort the fruit <strong>A to Z</strong>. Some names start with a capital letter. Where does <strong>Apple</strong> go?</p>",
                     FRUIT, 2, 5, "A", False, "A to Z",
                     "<p>Apple, apricot, banana, cherry: Excel ignores capitals, so Apple and apricot are both A words and sort by their next letters.</p>", fmt=H2),
     ],
     "remember": REM[1]},
    {"id": "sort-numbers", "lesson": "sort-numbers", "title": "Sort numbers and dates",
     "intro": "<p>The same buttons sort numbers: <strong>Smallest to Largest</strong> is ascending and <strong>Largest to Smallest</strong> is descending. "
              "Dates sort <strong>Oldest to Newest</strong>. A <strong>number stored as text</strong> sorts after all the real numbers.</p>",
     "terms": terms("Smallest to Largest", "Largest to Smallest", "Oldest to Newest", "Number stored as text"),
     "steps": ["Click one cell in the column of numbers or dates.", "Click Sort A to Z for Smallest to Largest, or Sort Z to A for Largest to Smallest.",
               "To find the top score, sort Largest to Smallest: it is in the first row.",
               "If a number lines up on the left, it is text. Type it again without the apostrophe, then sort."],
     "images": [IMG["nums"], IMG["text"]],
     "example": {"excel": NUM_SORT_BOX, "title": "Top runner",
                 "intro": "<p>Click B2 and sort Largest to Smallest. Then sort Smallest to Largest.</p>",
                 "sheet": sheet(LAPS, 2, 5, H2),
                 "explain": ["Largest to Smallest puts Cai's 9 laps first.", "Smallest to Largest puts Ben's 6 laps first.", "Every name moved with its number."]},
     "mistakes": [{"wrong": "Numbers typed with an apostrophe or a space", "why": "They are text, so they sort after the real numbers.", "right": "Type numbers on their own, so they line up on the right"},
                  {"wrong": "Sorting smallest to largest to find the top score", "why": "The top score ends up at the bottom.", "right": "Sort Largest to Smallest to put it first"},
                  {"wrong": "Dates typed as words, like next Friday", "why": "Excel cannot tell they are dates, so they sort as text.", "right": "Type dates as 19/06/2027"}],
     "practice": [
         sorted_task("Easy", "Fewest laps first", "<p>Sort the table by <strong>Laps</strong>, <strong>Smallest to Largest</strong>.</p>", LAPS, 2, 5, "B", False, "Smallest to Largest",
                     "<p>Click a number in column B and click A\u2192Z. Ben's 6 is at the top.</p>", fmt=H2),
         sorted_task("Medium", "Dearest first", "<p>Sort the table by <strong>Price</strong>, <strong>Largest to Smallest</strong>.</p>", PRICES, 2, 5, "B", True, "Largest to Smallest",
                     "<p>Click a price and click Z\u2192A. The bag, at 24, is first, and the ruler, at 0.8, is last.</p>", fmt=H2),
         sorted_task("Challenge", "Events in date order", "<p>Sort the events by <strong>Date</strong>, <strong>Oldest to Newest</strong>.</p>", EVENTS, 2, 5, "B", False, "Oldest to Newest",
                     "<p>Dates are numbers to Excel, so Sort A to Z puts the earliest first: Quiz (12 May), Picnic, Fair, then Disco (3 July).</p>", fmt=H2, widths={"B": 110}),
     ],
     "remember": REM[2]},
    {"id": "keep-rows-together", "lesson": "keep-rows-together", "title": "Keep rows together",
     "intro": "<p>Each row of a table is a <strong>record</strong>. A sort must move every record as a whole, or names end up next to the wrong numbers. "
              "If you select only one column, Excel shows a <strong>Sort Warning</strong>. The <strong>Sort box</strong> lets you pick the column and the order.</p>",
     "terms": terms("Record", "Sort Warning", "Custom Sort"),
     "steps": ["Click one cell in the table, not a whole column.", "If you see the Sort Warning, choose Expand the selection and click Sort.",
               "For more control, click Data > Sort. Choose Sort by, Order, and tick My data has headers.",
               "Formats, such as a yellow fill, move with their row.", "Check the result. Press Ctrl + Z if any row is mixed up."],
     "images": [IMG["mix"], IMG["box"]],
     "example": {"excel": SORTBOX_BOX, "title": "Sort Warning, then Sort box",
                 "intro": "<p>Type C2:C5 in the Name Box and click Z\u2192A to see the Sort Warning. Then click Sort and sort by Team, A to Z.</p>",
                 "sheet": sheet(TEAM, 3, 5, {**H3, **each(["A3", "B3", "C3"], {"bg": "#FFF2CC"})}, widths=W3),
                 "explain": ["Expand the selection keeps each name with its team and points.", "Continue with the current selection would mix up the rows.",
                             "Ben's yellow fill moves with Ben."]},
     "mistakes": [{"wrong": "Choosing Continue with the current selection", "why": "Only one column moves, so the rows get mixed up.", "right": "Choose Expand the selection"},
                  {"wrong": "An empty row in the middle of the table", "why": "Excel stops the table at the empty row and sorts only part of it.", "right": "Remove empty rows, or select the whole table before you sort"},
                  {"wrong": "Saving after a sort that went wrong", "why": "The mixed-up rows are hard to put back later.", "right": "Press Ctrl + Z straight away, before you do anything else"}],
     "practice": [
         sorted_task("Easy", "Top points first", "<p>Sort the whole table by <strong>Points</strong>, <strong>Largest to Smallest</strong>.</p>", TEAM, 3, 5, "C", True, "Largest to Smallest",
                     "<p>Click C2 and click Z\u2192A. Ben (18) is first, then Dee (15).</p>", fmt=H3, widths=W3),
         sorted_task("Medium", "The yellow row moves", "<p>Sort by <strong>Name</strong>, <strong>Z to A</strong>. Nia's row is yellow: it must stay yellow.</p>",
                     CLASS, 3, 6, "A", True, "Z to A", "<p>Click A2 and click Z\u2192A. Oli is first and Nia second, still yellow.</p>",
                     fmt={**H3, **each(["A5", "B5", "C5"], {"bg": "#FFF2CC"})}, widths=W3),
         sorted_task("Challenge", "Sort by house", "<p>Use the <strong>Sort</strong> box to sort by <strong>House</strong>, <strong>A to Z</strong>. "
                     "Who comes first: Lou or Nia?</p>", CLASS, 3, 6, "B", False, "A to Z",
                     "<p>Lou and Nia are both in Ash. When two values are the same, they keep the order they had, so Lou stays above Nia. "
                     "In Excel, Add Level could sort them by a second column too.</p>", fmt=H3, widths=W3),
     ],
     "remember": REM[3]},
    {"id": "filter-rows", "lesson": "filter-rows", "title": "Filter to show only some rows",
     "intro": "<p>A <strong>filter</strong> hides the rows you do not want to see, without deleting them. A <strong>filter arrow</strong> in each header cell opens a menu. "
              "<strong>Number Filters</strong> compare numbers, and <strong>Clear Filter</strong> shows every row again.</p>",
     "terms": terms("Filter", "Filter arrow", "Number Filters", "Clear Filter"),
     "steps": ["Click a cell in the table and click Data > Filter (Ctrl + Shift + L).", "Click the arrow in a header cell.",
               "Untick (Select All) and tick the values you want, or choose a Number Filter such as Greater Than.",
               "Click OK. The row numbers turn blue, and a funnel shows on the arrow.", "Click Data > Clear to show every row again."],
     "images": [IMG["arrows"], IMG["numf"]],
     "example": {"excel": FILTER_BOX, "title": "Relay runners only",
                 "intro": "<p>Click Filter, then use the arrow in B1 to show only Relay. Then try a Number Filter on Points, and click Clear.</p>",
                 "sheet": sheet(SPORTS, 3, 9, H3, widths={"A": 84, "B": 110, "C": 90}),
                 "explain": ["Only 3 of 8 records show for Relay.", "The hidden row numbers are skipped, and the others are blue.", "Clear brings every row back."]},
     "mistakes": [{"wrong": "Thinking hidden rows were deleted", "why": "A filter only hides rows, so they still count in SUM.", "right": "Look for the funnel and blue row numbers, then clear the filter"},
                  {"wrong": "Leaving a filter on and sending the file", "why": "The next person may think data is missing.", "right": "Clear the filter, or say that it is on"},
                  {"wrong": "Ticking values when you want a range of numbers", "why": "It is slow, and new numbers are not ticked.", "right": "Use Number Filters, such as Greater Than Or Equal To"}],
     "practice": [
         filter_task("Easy", "Only the dogs", "<p>Turn on the filter arrows and show only the <strong>Dog</strong> rows.</p>", SHELTER, 3, 7, {"A": {"vals": ["dog"]}},
                     ["Filter A1:C7 by A: Dog"], "<p>Click the arrow in A1, untick (Select All), tick Dog and click OK: 3 of 6 records.</p>", fmt=H3),
         filter_task("Medium", "Young pets", "<p>Show only the pets younger than <strong>5</strong>: a Number Filter, <strong>Less Than</strong> 5.</p>", SHELTER, 3, 7, {"C": {"op": "<", "v": 5}},
                     ["Filter A1:C7 by C: less than 5"], "<p>Rex (4), Tia (2) and Pip (1) show. Fudge is 6, so it is hidden.</p>", fmt=H3),
         filter_task("Challenge", "Two filters", "<p>Show only the <strong>Sprint</strong> rows with <strong>8 points or more</strong>. You need a filter on two columns.</p>",
                     SPORTS, 3, 9, {"B": {"vals": ["sprint"]}, "C": {"op": ">=", "v": 8}}, ["Filter A1:C9 by B: Sprint", "Filter A1:C9 by C: greater than or equal to 8"],
                     "<p>Filter Event to Sprint first, then Points to Greater Than Or Equal To 8. Ana (8) and Hana (9) show; Eli (5) is hidden. "
                     "Each filter hides more rows.</p>", fmt=H3, widths={"A": 84, "B": 110, "C": 90}),
     ],
     "remember": REM[4]},
]


def check_with_engine():
    """Applies each practice task's solution line to its starter with js/excel-course.js, and checks it gives the solution shown."""
    tasks = []
    for c in CONCEPTS:
        for p in c["practice"]:
            tasks.append({"title": p["title"], "op": OPS[p["title"]], "starter": p["starter"], "solution": p["solution"]})
    js = """
const X = require(%s); const tasks = JSON.parse(require("fs").readFileSync(0, "utf8")); let bad = 0;
for (const t of tasks) {
  const st = { cells: X.normSheet(t.starter).cells, fmts: X.startFmts(t.starter), flt: X.startFilter(t.starter) };
  X.applyDataOps(st, X.parseDataOps(t.op));
  const want = { cells: X.normSheet(t.solution).cells, fmts: X.startFmts(t.solution), flt: X.startFilter(t.solution) };
  const same = JSON.stringify(Object.keys(st.cells).sort().map(k => [k, st.cells[k]])) === JSON.stringify(Object.keys(want.cells).sort().map(k => [k, want.cells[k]]))
    && JSON.stringify(Object.keys(st.fmts).sort().map(k => [k, st.fmts[k]])) === JSON.stringify(Object.keys(want.fmts).sort().map(k => [k, want.fmts[k]]))
    && JSON.stringify(st.flt && st.flt.crit) === JSON.stringify(want.flt && want.flt.crit);
  const starterSame = JSON.stringify(X.normSheet(t.starter).cells) === JSON.stringify(want.cells) && !want.flt;
  if (!same || starterSame) { bad++; console.log(same ? "STARTER SAME AS SOLUTION" : "DIFFERENT FROM THE ENGINE", t.title, JSON.stringify(st.cells)); }
  else { console.log("ok", t.title); }
}
process.exit(bad ? 1 : 0);""" % json.dumps(str(ROOT / "js" / "excel-course.js"))
    res = subprocess.run(["node", "-e", js], input=json.dumps(tasks), text=True, capture_output=True)
    print(res.stdout + res.stderr)
    if res.returncode:
        sys.exit("notes-6: a practice solution does not match the engine")


def main():
    check_with_engine()
    data = {"title": "Section 6 Notes: Sorting and Filtering",
            "summary": "Detailed notes for Excel Basic Section 6: sorting text A to Z, sorting numbers and dates, keeping rows together with their formats, "
                       "the Sort Warning and the Sort box, and filters with filter arrows, Number Filters and Clear, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-6.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-6.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
