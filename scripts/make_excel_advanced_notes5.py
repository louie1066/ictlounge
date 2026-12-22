"""Builds content/excel-advanced/notes-5.json (Excel Advanced, Section 5 notes). Run: python3 scripts/make_excel_advanced_notes5.py  (after make_excel_advanced_section5.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section5.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, col  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section5 import T, REM, TWO_WAY, MATCH_BOX, INDEX_BOX, LOOKUP_BOX, TRANSPOSE_BOX, XL_BOX, EXAM_LOCK, EXAM_TWO, table, filled, down, side  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-5.json").read_text(encoding="utf-8"))["lessons"]}
EDGE_BOX = {"exam": True, "title": "Exam tip: look at the list first", "note": "If the list goes up, use <strong>1</strong>. If it goes down, use <strong>-1</strong>. If the exact value must be there, use <strong>0</strong>."}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def sh(heads, data, target, extra=None, **kw):
    cells = table(heads, data) | (extra or {})
    n = max(int(k[1:]) for k in cells)
    return {"cells": cells, "cols": len(heads) + (len(heads) < 4), "rows": n + 1, "bold": [f"{'ABCDEFGH'[i]}1" for i in range(len(heads))], "fill": True, "adv": ["f4"], "target": target,
            "widths": {c: 100 for c in "ABCDEFGH"[:len(heads)]}} | kw


def ex(heads, data, lines, shows, extra=None, **kw):
    """A finished example sheet."""
    return solve(sh(heads, data, [], extra, **kw), lines, shows)


CONCEPTS = [
    concept("match-find-the-position", "MATCH: find the position",
            "<p>MATCH looks for a value in one row or one column. It tells you how far along the list the value is.</p>",
            ["MATCH", "Position", "Match type"],
            ["Type the value to look for, or click its cell.", "Select the list, without its heading.", "End with 0 for an exact match.", "Count in the list to check: the first cell is 1."],
            MATCH_BOX,
            ("A day of the week", "<p>The days go across, so the range is one row.</p>", ex(["Mon", "Tue", "Wed", "Thu"], [], ['B3: =MATCH("Wed",A1:D1,0)', 'B4: =MATCH("Sun",A1:D1,0)'], {"B3": "3", "B4": "#N/A"}, {"A3": "Wed", "A4": "Sun"}),
             ["Wed is the third cell of A1:D1.", "Sun is not there, so MATCH shows #N/A."]),
            [('=MATCH("Wed",A1:D1)', "Without the 0, Excel looks for the nearest match in a sorted list.", '=MATCH("Wed",A1:D1,0)'), ('=MATCH("Tea",A2:C9,0)', "The range has three columns. MATCH can search only one row or one column.", '=MATCH("Tea",A2:A9,0)')],
            [task("Easy", "Song requests", "<p>Column A is a playlist. In <strong>D2:D3</strong>, show when each song in column C will play: 1 for the first song, 2 for the second, and so on.</p>",
                  sh(["Playlist", "", "Song", "Place"], [["Blue Van", "", "Tin Roof"], ["Slow Rain", "", "Blue Van"], ["Tin Roof"], ["Paper Sun"]], col("D", 2, 3)), down("D", "=MATCH(C{r},$A$2:$A$5,0)", 2, 3),
                  "<p>The $ signs keep the playlist in place when you fill down.</p>", {"D2": "3", "D3": "1"})], (1, 2, 3)),
    concept("match-nearest-value", "MATCH: the nearest value",
            "<p>Use match type 1 or -1 when your number is between two numbers in the list.</p>",
            ["Nearest match", "Ascending order"],
            ["Look at the order of the list.", "Sorted up: use 1 to get the nearest value that is not bigger.", "Sorted down: use -1 to get the nearest value that is not smaller.", "Test a number that is exactly on an edge."],
            EDGE_BOX,
            ("Age groups", "<p>The groups start at 0, 13 and 18.</p>", ex(["From age", "", "Age", "Group"], [["0", "", "12"], ["13", "", "13"], ["18", "", "40"]], down("D", "=MATCH(C{r},$A$2:$A$4,1)", 2, 4), {"D2": "1", "D3": "2", "D4": "3"}),
             ["12 is less than 13, so it stays in group 1.", "13 is on the edge, so it starts group 2."]),
            [("=MATCH(12,A2:A4,0)", "12 is not in the list, so an exact match shows #N/A.", "=MATCH(12,A2:A4,1)"), ("Type 1 with the list 18, 13, 0", "Type 1 needs the smallest number first.", "0, 13, 18")],
            [task("Medium", "Cardboard boxes", "<p>The boxes are sorted from the largest. In <strong>D2:D4</strong>, find the position of the smallest box that can hold the books in column C.</p>",
                  sh(["Box holds", "", "Books", "Position"], [["80", "", "25"], ["50", "", "50"], ["30", "", "61"], ["10"]], col("D", 2, 4)), down("D", "=MATCH(C{r},$A$2:$A$5,-1)", 2, 4),
                  "<p>25 books need the box for 30, because the box for 10 is too small. 50 books fit exactly.</p>", {"D2": "3", "D3": "2", "D4": "1"})], (4, 5)),
    concept("index-value-by-position", "INDEX: get a value by position",
            "<p>INDEX goes down and across inside a range, then brings back the value it finds there.</p>",
            ["INDEX", "Row number", "Column number"],
            ["Select the range with the answers.", "Type how many rows to go down.", "Type how many columns to go across.", "For a list in one column, stop after the row number."],
            INDEX_BOX,
            ("A game board", "<p>The board is A1:C3.</p>", ex(["Sun", "Moon", "Star"], [["Fish", "Bird", "Frog"], ["Leaf", "Tree", "Rose"]], ["B5: =INDEX(A1:C3,3,1)", "B6: =INDEX(A1:C3,1,3)"], {"B5": "Leaf", "B6": "Star"}, {"A5": "3, 1", "A6": "1, 3"}, bold=[]),
             ["3, 1 means the third row and the first column.", "1, 3 means the first row and the third column."]),
            [("=INDEX(A1:C3,1,4)", "The range has only three columns, so this shows #REF!.", "=INDEX(A1:C3,1,3)"), ("=INDEX(2,3,B2:D4)", "The range must come first.", "=INDEX(B2:D4,2,3)")],
            [task("Easy", "The dinner menu", "<p>Column C holds a menu number for each table. In <strong>D2:D4</strong>, show the dish.</p>",
                  sh(["Dish", "", "Number", "Order"], [["Soup", "", "4"], ["Pasta", "", "1"], ["Curry", "", "2"], ["Salad"]], col("D", 2, 4)), down("D", "=INDEX($A$2:$A$5,C{r})", 2, 4),
                  "<p>The menu is one column, so INDEX needs only the row number.</p>", {"D2": "Salad", "D3": "Soup", "D4": "Pasta"})], (6, 7, 8)),
    concept("index-with-match", "INDEX with MATCH",
            "<p>MATCH finds the position and INDEX uses it. Together they make a lookup that can answer from any column.</p>",
            ["INDEX with MATCH", "Left lookup"],
            ["Type =INDEX( and select the column with the answers.", "Type MATCH( and the value to look for.", "Select the column to search. Use the same rows as before.", "Type 0 and close both brackets.", "Add $ to both ranges before you fill down."],
            EXAM_LOCK,
            ("Whose locker?", "<p>The names are to the left of the locker numbers.</p>", ex(["Name", "Locker", "", "Locker", "Name"], [["Ada", "208", "", "115"], ["Bo", "131"], ["Cy", "115"]], ["E2: =INDEX(A2:A4,MATCH(D2,B2:B4,0))"], {"E2": "Cy"}),
             ["MATCH finds 115 in position 3.", "INDEX takes the third name, Cy."]),
            [("=INDEX(A2:A9,MATCH(D2,B1:B9,0))", "The ranges start on different rows, so the answer is one row too low.", "=INDEX(A2:A9,MATCH(D2,B2:B9,0))"), ("=MATCH(INDEX(D2,B2:B9,0),A2:A9)", "The functions are the wrong way round.", "=INDEX(A2:A9,MATCH(D2,B2:B9,0))")],
            [task("Medium", "Car park", "<p>In <strong>F2:F3</strong>, show the owner of each number plate in column E. Lock both ranges.</p>",
                  sh(["Owner", "Colour", "Plate", "", "Plate", "Owner"], [["Mrs Ito", "Red", "KX 41", "", "BD 07"], ["Mr Lund", "Grey", "BD 07", "", "MN 93"], ["Ms Moss", "Blue", "MN 93"]], col("F", 2, 3)), down("F", "=INDEX($A$2:$A$4,MATCH(E{r},$C$2:$C$4,0))", 2, 3),
                  "<p>Search column C and answer from column A. VLOOKUP cannot do this.</p>", {"F2": "Mr Lund", "F3": "Ms Moss"})], (9, 10, 11)),
    concept("two-way-lookup", "Two-way lookup",
            "<p>When the answer depends on a row <strong>and</strong> a column, use INDEX with two MATCH functions.</p>",
            ["Two-way lookup"],
            ["Select only the answers for INDEX, without any headings.", "First MATCH: search the headings down the side.", "Second MATCH: search the headings across the top.", "End each MATCH with 0.", "Test one answer by eye."],
            EXAM_TWO,
            ("Goals each season", "<p>How many goals did Uma score in 2025?</p>", ex(["Player", "2024", "2025", "2026"], [["Tom", "7", "9", "4"], ["Uma", "11", "6", "8"]], ['B6: =INDEX(B2:D3,MATCH(B4,A2:A3,0),MATCH(B5,B1:D1,0))'], {"B6": "6"}, {"A4": "Player", "B4": "Uma", "A5": "Year", "B5": "2025", "A6": "Goals"}),
             ["The first MATCH gives 2, for Uma.", "The second MATCH gives 2, for 2025.", "Row 2, column 2 of B2:D3 is 6."]),
            [("=INDEX(B2:D4,MATCH(F2,B1:D1,0),MATCH(F1,A2:A4,0))", "The column number is first. INDEX needs the row number first.", TWO_WAY), ("=INDEX(A1:D4,MATCH(F1,A2:A4,0),MATCH(F2,B1:D1,0))", "The headings are in the INDEX range, so the answer is up and to the left of the right cell.", TWO_WAY)],
            [task("Challenge", "Parcel prices", "<p>In <strong>G2:G4</strong>, find the price for each size and speed. Use one formula that you can fill down.</p>",
                  sh(["Size", "Slow", "Fast", "", "Size", "Speed", "Price"], [["Small", "3", "7", "", "Large", "Slow"], ["Medium", "5", "10", "", "Small", "Fast"], ["Large", "8", "16", "", "Medium", "Fast"]], col("G", 2, 4)), down("G", "=INDEX($B$2:$C$4,MATCH(E{r},$A$2:$A$4,0),MATCH(F{r},$B$1:$C$1,0))", 2, 4),
                  "<p>The size gives the row and the speed gives the column.</p>", {"G2": "8", "G3": "7", "G4": "10"})], (12, 13)),
    concept("lookup-nearest-match", "LOOKUP",
            "<p>LOOKUP always finds the nearest match. It is short and easy for bands, but it is not safe for exact values.</p>",
            ["LOOKUP", "Result range"],
            ["Sort the bands from smallest to largest.", "Start with the smallest value that anyone can type.", "Type the value, the list to search and the list with the answers.", "Make both lists the same size."],
            LOOKUP_BOX,
            ("Sun cream", "<p>The UV number decides what to do.</p>", ex(["UV from", "Advice", "", "UV", "Advice"], [["0", "None", "", "2"], ["3", "Hat", "", "9"], ["8", "Stay in"]], down("E", "=LOOKUP(D{r},$A$2:$A$4,$B$2:$B$4)", 2, 3), {"E2": "None", "E3": "Stay in"}),
             ["2 is below 3, so it is still in the first band.", "9 is above 8, so it is in the last band."]),
            [('=LOOKUP("P12",A2:A9,C2:C9) for a product code', "If P12 is missing, you get the answer for another code.", '=INDEX(C2:C9,MATCH("P12",A2:A9,0))'), ("=LOOKUP(D2,A2:A6,B2:B5)", "The two lists are not the same size.", "=LOOKUP(D2,A2:A6,B2:B6)")],
            [task("Medium", "Swimming badges", "<p>In <strong>E2:E4</strong>, use LOOKUP to show the badge for each distance in metres.</p>",
                  sh(["From (m)", "Badge", "", "Swam", "Badge"], [["0", "Starter", "", "75"], ["25", "Duck", "", "400"], ["100", "Otter", "", "24"], ["400", "Shark"]], col("E", 2, 4)), down("E", "=LOOKUP(D{r},$A$2:$A$5,$B$2:$B$5)", 2, 4),
                  "<p>75 is between 25 and 100, so it gets Duck. 400 is exactly on the edge, so it gets Shark.</p>", {"E2": "Duck", "E3": "Shark", "E4": "Starter"})], (14, 15, 16)),
    concept("transpose-turn-a-table-round", "TRANSPOSE: turn a table round",
            "<p>TRANSPOSE swaps the rows and columns of a table. One formula fills all the cells it needs.</p>",
            ["TRANSPOSE", "Spill", "#SPILL!"],
            ["Count the rows and columns, then swap the two numbers.", "Find an empty space of that size.", "Type the formula in its top-left cell and press Enter.", "Do not fill the formula or type over the answers."],
            TRANSPOSE_BOX,
            ("Two lists side by side", "<p>A1:B3 has 3 rows and 2 columns, so the answer has 2 rows and 3 columns.</p>", ex(["Pet", "Age"], [["Dog", "4"], ["Cat", "9"]], ["A5: =TRANSPOSE(A1:B3)"], {}, rows=7),
             ["The formula is only in A5.", "The headings Pet and Age now go down column A."]),
            [("Typing a new number over an answer", "The formula then has no space, so it shows #SPILL!.", "Change the number in the original table"), ("Copying the formula to every cell", "Each copy tries to fill its own block of cells.", "Type the formula once")],
            [task("Easy", "Bus times", "<p>In <strong>A4</strong>, turn the table <strong>A1:D2</strong> round, so that the stops go down the page.</p>",
                  sh(["Stop", "Mill", "Park", "Zoo"], [["Minutes", "4", "11", "19"]], ["A4"], rows=8), ["A4: =TRANSPOSE(A1:D2)"],
                  "<p>2 rows and 4 columns become 4 rows and 2 columns, so the answer fills A4:B7.</p>", {})], (17, 18, 19)),
    concept("choosing-a-lookup", "Choosing a lookup",
            "<p>First decide what kind of answer you need. Then choose the function.</p>",
            ["Lookup direction"],
            ["One exact answer: XLOOKUP, or INDEX with MATCH.", "A row and a column together: INDEX with two MATCH functions.", "A band, such as a grade: LOOKUP, or MATCH with 1.", "Only the position: MATCH.", "A whole table turned round: TRANSPOSE."],
            XL_BOX,
            ("Exact or nearest?", "<p>Both formulas look for 18 in the same list.</p>", ex(["From", "Price", "", "Exact", "Nearest"], [["1", "9"], ["10", "7"], ["25", "5"]], ["D2: =INDEX(B2:B4,MATCH(18,A2:A4,0))", "E2: =LOOKUP(18,A2:A4,B2:B4)"], {"D2": "#N/A", "E2": "7"}),
             ["18 is not in the list, so an exact match shows #N/A.", "18 is in the band that starts at 10, so LOOKUP shows 7."]),
            [("LOOKUP for a username", "A band makes no sense here. A wrong name could get in.", "INDEX with MATCH and 0"), ("=VLOOKUP(F2,A2:D9,1,FALSE) to answer from the left", "VLOOKUP always searches the first column.", "=INDEX(A2:A9,MATCH(F2,D2:D9,0))")],
            [task("Challenge", "The bike shop", "<p>In <strong>F2</strong>, find the <strong>model</strong> with the code <strong>B7</strong>. In <strong>F3</strong>, find the <strong>repair price</strong> for a job of <strong>50</strong> minutes. The price list starts in A6.</p>",
                  sh(["Model", "Wheels", "Code", "", "Question", "Answer"], [["Dash", "26", "B4", "", "Code B7"], ["Peak", "29", "B7", "", "50 min"], ["City", "28", "B2"]], ["F2", "F3"], {"A6": "Minutes from", "B6": "Price", "A7": "0", "B7": "10", "A8": "30", "B8": "18", "A9": "60", "B9": "27"},
                     bold=["A1", "B1", "C1", "E1", "F1", "A6", "B6"]), ['F2: =INDEX(A2:A4,MATCH("B7",C2:C4,0))', "F3: =LOOKUP(50,A7:A9,B7:B9)"],
                  "<p>The code needs an exact match, and its answer is on the left. The minutes are a band.</p>", {"F2": "Peak", "F3": "18"})], (20, 21, 22)),
]


def main():
    data = {"title": "Section 5 Notes: Advanced Lookups",
            "summary": "Notes for Excel Advanced Section 5: MATCH, INDEX, INDEX with MATCH, two-way lookups, LOOKUP and TRANSPOSE, with examples, common mistakes and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-5.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
