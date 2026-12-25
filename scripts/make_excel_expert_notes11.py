"""Builds content/excel-expert/notes-11.json (Excel Expert, Section 11 notes). Run: python3 scripts/make_excel_expert_notes11.py  (after make_excel_expert_section11.py)
Reuses the approved key word cards, Remember sentences, Excel boxes and pictures of the lessons. Its data (Little Comet Toy Repairs, made up) is different from the lessons'.
The practice tasks do one Power Query step by hand on a small sheet, so they work without Excel. The answers come from the same Python functions as in the lessons."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section11 import (XC, T, REM, START_BOX, FORMAT_BOX, APPEND_BOX, MERGE_BOX, PIVOT_BOX, REFRESH_BOX, rows, clean, append, merge, unpivot, paid, total)  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-11.json").read_text(encoding="utf-8"))["lessons"]}


def task(level, title, text, starter, solution, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words], "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel, "example": {"title": example[0], "intro": example[1], **example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def grid(*blocks, widths, wrap=(), last=0):
    """A sheet with one or more lists, one under the other (they fit on a phone). blocks: (first row number, headings, rows). last: the last row of the sheet."""
    L, cells, bold = "ABCDEFGH", {}, []
    for at, head, data in blocks:
        for c, h in enumerate(head):
            cells[f"{L[c]}{at}"] = h
            bold.append(f"{L[c]}{at}")
        for r, row in enumerate(data, at + 1):
            for c, v in enumerate(row):
                if v is not None:
                    cells[f"{L[c]}{r}"] = str(v)
            last = max(last, r)
    return {"cells": cells, "cols": len(widths), "rows": last, "widths": dict(zip(L, widths)), "bold": bold} | ({"fmt": {k: {"wr": True} for k in wrap}} if wrap else {})


vals = lambda data: [list(r.values()) for r in data]

# ---------- Data: Little Comet Toy Repairs ----------
JOBS = [("J1", "teddy bear", 2), ("J2", "ROBOT", 1), ("J3", "Kite ", 3), ("J2", "Robot", 1)]
HEAD = ["Job", "Toy", "Hours"]
CLEAN = clean(rows(HEAD, JOBS), "Toy", "Job")
MAY = [("J4", "Kite", 1), ("J5", "Train", 2)]
BOTH = append(CLEAN, rows(HEAD, MAY))
COST_HEAD, COST = ["Toy", "Price"], [("Kite", 5), ("Robot", 8), ("Teddy Bear", 6)]
JOINED = merge(BOTH, rows(COST_HEAD, COST), "Toy")
LOST = merge(BOTH, rows(COST_HEAD, COST), "Toy", anti=True)
FULL = paid(merge(BOTH, rows(COST_HEAD, COST + [("Train", 7)]), "Toy"), "Hours", "Pay")
CROSS_HEAD, CROSS = ["Toy", "2025", "2026"], [("Kite", 14, 18), ("Robot", 9, 12)]
YEARS = unpivot(rows(CROSS_HEAD, CROSS), "Toy", ("Year", "Jobs"))
STALLS_HEAD, STALLS = ["Town", "Sat", "Sun"], [("Hill", 6, 4), ("Port", 3, 8)]
STALL_ROWS = unpivot(rows(STALLS_HEAD, STALLS), "Town", ("Day", "Jobs"))
assert len(CLEAN) == 3 and len(BOTH) == 5 and [r["Toy"] for r in LOST] == ["Train"] and total(FULL, "Pay") == 12 + 8 + 15 + 5 + 14
null = lambda data: [[("null" if v is None else v) for v in r] for r in data]

W3 = (54, 104, 64)
KITES = [(1, ["Job", "Toy"], [("K1", "Kite"), ("K2", "Kite"), ("K1", "Kite"), ("K3", "Robot")])]
TWO = [(1, ["Job", "Toy"], [("J1", "Kite")]), (4, ["Job", "Item"], [("J8", "Train")])]
FILES = [("June1.csv", "Day, Toy, Hours", "Yes"), ("June2.csv", "Day, Toy, Hours", "Yes"), ("June3.csv", "Date, Toy, Hours", "No"), ("photo.jpg", "No headings", "No")]

CONCEPTS = [
    concept("what-power-query-does", "What Power Query Does", "<p>Power Query reads a list, does your steps and puts a clean copy on a new sheet. Next time, it can do all of that again.</p>", ["Power Query", "Query", "Source", "Power Query Editor", "Load"],
            ["Click one cell in your list.", "Click Data > From Table/Range. The editor opens.", "Give the query a clear name on the right.", "Do your steps.", "Click Home > Close & Load."], START_BOX,
            ("Little Comet Toy Repairs", "<p>Little Comet repairs toys. This is the list of jobs that it gets every month. What is wrong with it?</p>", {"sheet": grid((1, HEAD, JOBS), widths=W3)}, ["Teddy bear, Robot and Kite are not written in the same way.", "There is an extra space after Kite. You cannot see it.", "Job J2 is there twice.", "The list comes every month, so it is a good job for Power Query."]),
            [("You correct a number in the green table.", "The next refresh writes over it.", "Correct it in the source, and refresh"), ("The query has the name Table1_2.", "Nobody knows what it does.", "Jobs, or another clear name")],
            [task("Easy", "What comes first?", "<p>Column A has four steps in the wrong order. Type the right order, 1 to 4, in column B.</p>", grid((1, ["Step", "Order"], [("Close & Load", None), ("Click the list", None), ("Clean the data", None), ("From Table/Range", None)]), widths=(160, 70)), grid((1, ["Step", "Order"], [("Close & Load", 4), ("Click the list", 1), ("Clean the data", 3), ("From Table/Range", 2)]), widths=(160, 70)), "<p>First choose the source, then open the editor, clean the data, and load it.</p>")], (1, 2, 3, 4)),
    concept("clean-with-saved-steps", "Clean with Saved Steps", "<p>Every click in the editor becomes a step in a list. Excel does the steps from top to bottom.</p>", ["Applied Steps", "Data type", "Trim", "Capitalize Each Word", "Remove Duplicates"],
            ["Take out empty rows: Home > Remove Rows > Remove Blank Rows.", "Check the type of each column: ABC is text, 123 is a whole number.", "Select the column with names. Use Trim and then Capitalize Each Word.", "Select the column with the numbers of the orders or jobs. Use Remove Duplicates.", "Look at the number of rows."], FORMAT_BOX,
            ("Clean the toy jobs", "<p>This is the list of jobs after Trim, Capitalize Each Word and Remove Duplicates.</p>", {"sheet": grid((1, HEAD, vals(CLEAN)), widths=W3)}, [f"The source had {len(JOBS)} rows. Now there are {len(CLEAN)}, because J2 was there twice.", "Every toy has one clear name."]),
            [("Remove Duplicates on Toy", "You keep only one job for each toy.", "Remove Duplicates on Job"), ("You press Ctrl+Z in the editor.", "It does not take back a step.", "Click the X next to the step")],
            [task("Easy", "Clean four names", "<p>Type the clean names in column B, as Trim and Capitalize Each Word do it.</p>", grid((1, ["Before", "After"], [("  paper boat",), ("KITE",), ("music Box ",), ("train",)]), widths=(120, 120)), grid((1, ["Before", "After"], [("  paper boat", "Paper Boat"), ("KITE", "Kite"), ("music Box ", "Music Box"), ("train", "Train")]), widths=(120, 120)), "<p>Each word starts with a capital letter. All the other letters are small.</p>"),
             task("Medium", "Keep each job once", "<p>The list on top has four jobs. Do <strong>Remove Duplicates</strong> on <strong>Job</strong>: type the rows that stay under the headings in <strong>row 7</strong>.</p>", grid(*KITES, (7, ["Job", "Toy"], []), widths=(80, 100), last=10), grid(*KITES, (7, ["Job", "Toy"], [("K1", "Kite"), ("K2", "Kite"), ("K3", "Robot")]), widths=(80, 100)), "<p>K1 and K2 are two different jobs, so both stay. They are both about a kite, and that is fine.</p>")], (5, 6, 7, 8, 9)),
    concept("append-lists", "Append Lists", "<p>Append makes one long list from two or more lists.</p>", ["Append", "Append Queries as New", "null", "Connection only"],
            ["Make a clean query from each list.", "Load them as a connection only if you do not need them on a sheet.", "In the editor, click Home > Append Queries > Append Queries as New.", "Choose the lists and click OK.", "Is there a column with null? Compare the headings and correct them."], APPEND_BOX,
            ("April and May", "<p>April has 3 jobs and May has 2. This is the list after Append.</p>", {"sheet": grid((1, HEAD, vals(BOTH)), widths=W3)}, ["The jobs of May are under the jobs of April.", f"{len(CLEAN)} + {len(MAY)} = {len(BOTH)} rows.", "The headings Job, Toy and Hours are the same in both lists."]),
            [("Toy in one list and Toys in the other", "Append makes two columns.", "Use the same heading in both lists"), ("Append to get the price of each toy", "Append adds rows, not columns.", "Use Merge")],
            [task("Medium", "One heading is different", "<p>List 1 starts in row 1, and list 2 starts in row 4. Append them by hand under the headings in <strong>row 7</strong>, as if both headings were the same. Write list 1 first.</p>", grid(*TWO, (7, ["Job", "Toy"], []), widths=(80, 100), last=9), grid(*TWO, (7, ["Job", "Toy"], [("J1", "Kite"), ("J8", "Train")]), widths=(80, 100)), "<p>In Excel, change the heading Item to Toy first. If you do not, you get a third column with null in it.</p>")], (10, 11, 12, 13)),
    concept("merge-lists", "Merge Lists", "<p>Merge looks in a second list for you and brings the columns that you need.</p>", ["Merge", "Matching column", "Join kind", "Left Outer", "Left Anti", "Expand button", "Custom Column"],
            ["In the editor, click Home > Merge Queries > Merge Queries as New.", "Choose the two lists. Click the matching column in each one.", "Choose the join kind: Left Anti to find problems, Left Outer to bring columns.", "Read how many rows match, and click OK.", "Click the two arrows in the new column and tick the columns that you want.", "Add a Custom Column if you need to work something out."], MERGE_BOX,
            ("What does each job cost?", "<p>The price list has Kite, Robot and Teddy Bear. This is the list of jobs after a Left Outer merge.</p>", {"sheet": grid((1, [*HEAD, "Price"], null(vals(JOINED))), widths=(48, 96, 64, 60))}, ["All 5 jobs are still there.", "Train is not in the price list, so its price is null.", "With Left Anti you see only the job with the train."]),
            [("Left Anti, when you want all the jobs", "You see only the jobs with no price.", "Left Outer"), ("The price list has Kite twice.", "Every job with a kite comes twice.", "Remove the duplicates in the price list")],
            [task("Easy", "Outer or anti?", "<p>Type <strong>Outer</strong> or <strong>Anti</strong> in column B.</p>", grid((1, ["You want", "Left ..."], [("All jobs and their prices", None), ("Jobs with no price", None), ("Toys that nobody repaired", None)]), widths=(180, 76), wrap=("A2", "A3", "A4")), grid((1, ["You want", "Left ..."], [("All jobs and their prices", "Outer"), ("Jobs with no price", "Anti"), ("Toys that nobody repaired", "Anti")]), widths=(180, 76), wrap=("A2", "A3", "A4")), "<p>For the last one, the list of toys is the first list and the list of jobs is the second.</p>"),
             task("Medium", "A column with a formula", "<p>The train now costs 7 an hour. The Custom Column is <strong>[Hours] * [Price]</strong>. Type its results in column C.</p>", grid((1, ["Hours", "Price", "Pay"], [(r["Hours"], r["Price"]) for r in FULL]), widths=(84, 84, 84)), grid((1, ["Hours", "Price", "Pay"], [(r["Hours"], r["Price"], r["Pay"]) for r in FULL]), widths=(84, 84, 84)), "<p>A Custom Column does the same sum in every row. In Excel you write the formula only once.</p>")], (14, 15, 16, 17)),
    concept("unpivot-a-table", "Unpivot a Table", "<p>A crosstab is good to read. A list is good to work with. Unpivot makes the list for you.</p>", ["Crosstab", "Unpivot", "Attribute", "Value", "Unpivot Other Columns"],
            ["Open the crosstab in the editor.", "Select the column or columns on the left that must stay.", "Click Transform > Unpivot Columns > Unpivot Other Columns.", "Change Attribute and Value to clear names.", "Close and load."], PIVOT_BOX,
            ("Jobs in two years", "<p>The table had one row for each toy, and one column for each year. This is the list after Unpivot.</p>", {"sheet": grid((1, ["Toy", "Year", "Jobs"], vals(YEARS)), widths=(74, 60, 60))}, ["There are 2 toys and 2 years, so there are 4 rows.", "Now you can filter by year, or make a pivot table."]),
            [("You select the months and choose Unpivot Only Selected Columns.", "A new month does not become rows.", "Select what stays, then Unpivot Other Columns"), ("The headings Attribute and Value stay.", "Other people do not know what they mean.", "Year and Jobs")],
            [task("Medium", "Unpivot by hand", "<p>The table on top is a crosstab. Write the list under the headings in <strong>row 5</strong>. Do all of Hill first.</p>", grid((1, STALLS_HEAD, STALLS), (5, ["Town", "Day", "Jobs"], []), widths=(80, 70, 70), last=9), grid((1, STALLS_HEAD, STALLS), (5, ["Town", "Day", "Jobs"], vals(STALL_ROWS)), widths=(80, 70, 70)), "<p>Four numbers give four rows.</p>")], (18, 19, 20)),
    concept("refresh-with-new-data", "Refresh with New Data", "<p>This is why the work is worth it: new data comes, and you click once.</p>", ["Refresh", "From Folder", "Combine Files", "Sample File", "Data Source Settings"],
            ["Add the new rows to the source, or put the new file in the folder.", "Click Data > Refresh All.", "Check the number of rows and one total.", "Did the folder move? Data > Get Data > Data Source Settings > Change Source."], REFRESH_BOX,
            ("Which files can join?", "<p>Little Comet has a folder with four files. The query joins the files with the headings Day, Toy, Hours. Which files are right?</p>", {"sheet": grid((1, ["File", "Headings", "OK?"], FILES), widths=(90, 140, 48))}, ["June3.csv has Date in place of Day. Correct the heading in the file.", "The photo has no data. Move it to another folder."]),
            [("You add rows and wait.", "The query does not look by itself.", "Click Data > Refresh All"), ("Somebody changes the heading Hours to Time.", "The query looks for Hours and stops with an error.", "Give the heading its old name back")],
            [task("Easy", "Count the rows", "<p>Every file has 10 rows of data. How many rows does the query have after a refresh? Type the numbers in column B.</p>", grid((1, ["Files in the folder", "Rows"], [("2 files", None), ("3 files", None), ("12 files", None)]), widths=(150, 70)), grid((1, ["Files in the folder", "Rows"], [("2 files", 20), ("3 files", 30), ("12 files", 120)]), widths=(150, 70)), "<p>The headings of each file are not counted as rows.</p>")], (21, 22, 23, 24)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:25]), "every approved card and Remember sentence is used once (25 to 27 are in the project)"
    out = {"title": "Section 11 Notes: Power Query", "summary": "Notes for Excel Expert Section 11: clean a list with saved steps, append and merge lists, unpivot a crosstab, join the files in a folder and refresh.", "concepts": CONCEPTS}
    (XC / "notes-11.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-11.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
