"""Builds content/excel-igcse/notes-6.json (Excel for IGCSE ICT, Section 6 notes). Run: python3 scripts/make_excel_igcse_notes6.py  (after make_excel_igcse_section6.py)
Reuses the approved key word cards, Remember lines and boxes from make_excel_igcse_section6.py, and the lesson pictures. Own small Library data (original)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import XC  # noqa: E402
from make_excel_igcse_section6 import T, rem, put, VBOX, HBOX, XBOX, LOCK_BOX, OTHER_BOX, EXAM_BLANK, EXAM_PLUS  # noqa: E402
from make_excel_igcse_notes3 import sheet, widen  # noqa: E402
from make_excel_igcse_notes5 import raw  # noqa: E402

LESSONS = {l["id"]: l for l in json.loads((XC / "section-6.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    out = []
    for w in words:
        say, eg, mark = T[w]
        out.append({"term": w, "say": say, "eg": eg} | ({"mark": mark} if mark else {}))
    return out


def pics(lesson):
    return [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st]


BOOKS = [("ID", "Title", "Days"), ("11", "Foxes", "14"), ("12", "Maths", "7"), ("13", "Space", "21")]
HEADS = ["D1", "E1", "F1"]


def books(ids, head, extra=None, **kw):
    return sheet(put([("ID", head)], "A", 1) | {f"A{r}": v for r, v in enumerate(ids, 2) if v} | put(BOOKS, "D", 1) | (extra or {}), 6, 5, bold=["A1", "B1", *HEADS], **kw)


ROOMS = [("Room", "Red", "Blue", "Green"), ("Seats", "20", "30", "24"), ("Floor", "1", "2", "2")]


def rooms(names, head, extra=None, **kw):
    return sheet(put([("Room", head)], "A", 1) | {f"A{r}": v for r, v in enumerate(names, 2)} | put(ROOMS, "A", 6) | (extra or {}), 4, 8,
                 bold=["A1", "B1", "A6", "B6", "C6", "D6", "A7", "A8"], **kw)


CLUBS = [("Art", "Chess"), ("Ana", "Cal"), ("Ben", "Dot"), ("Eve", "")]


def clubs(club, extra=None, **kw):
    return sheet({"A1": "Club", "B1": club, "A3": "No.", "B3": "Member", "A4": "1", "A5": "2", "A6": "3"} | put(CLUBS, "D", 1) | (extra or {}), 5, 6,
                 bold=["A1", "A3", "B3", "D1", "E1"], **kw)


def loans(extra=None, name="Books", **kw):
    return sheet(put([("ID", "Name", "Days"), ("13", "Ana"), ("11", "Ben"), ("12", "Cal")], "A", 1) | (extra or {}), 4, 5, bold=["A1", "B1", "C1"],
                 other={"name": name, "tab": "Loans", "cells": put(BOOKS, "A", 1), "cols": 3, "rows": 4, "bold": ["A1", "B1", "C1"]}, **kw)


def fillc(letter, f, first, last):
    return {f"{letter}{r}": f.format(r=r) for r in range(first, last + 1)}


def task(level, title, text, build, letter, f, first, last, explain):
    """build(extra, **kw) makes the sheet; the starter has the answer cells open, the solution has the formulas."""
    cells = [f"{letter}{r}" for r in range(first, last + 1)]
    return {"level": level, "title": title, "task": text, "starter": build({}, open=cells, target=cells, fill=True), "solution": build(fillc(letter, f, first, last)), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    ex_title, ex_intro, sh, explain = example[:4]
    c = {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps, "images": pics(lesson), "excel": excel,
         "example": {"title": ex_title, "intro": ex_intro, "sheet": sh, "explain": explain},
         "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": remember}
    if len(example) > 4:
        c["example"]["excel"] = example[4]
    return c


V = "=VLOOKUP(A{r},$D$2:$F$4,{c},FALSE)"
DAYS, TITLE = V.replace("{c}", "3"), V.replace("{c}", "2")
VB = '=IF(A{r}<>"",VLOOKUP(A{r},$D$2:$F$4,{c},FALSE),"")'
VE = '=IF(A{r}="","",VLOOKUP(A{r},$D$2:$F$4,{c},FALSE))'
H = "=HLOOKUP(A{r},$B$6:$D$8,{c},FALSE)"
P = "=HLOOKUP($B$1,$D$1:$E$4,A{r}+1,FALSE)"
P0 = '=IF(HLOOKUP($B$1,$D$1:$E$4,A{r}+1,FALSE)=0,"",HLOOKUP($B$1,$D$1:$E$4,A{r}+1,FALSE))'
S = "=VLOOKUP(A{r},{s}!$A$2:$C$4,{c},FALSE)"
X = "=XLOOKUP(A{r},$D$2:$D$4,${k}$2:${k}$4)"
XN = '=XLOOKUP(A{r},$D$2:$D$4,$E$2:$E$4,"No book")'

CONCEPTS = [
    concept("vlookup-find-a-row", "VLOOKUP: find a row", "<p>VLOOKUP searches down the first column of a table, then reads across to the answer.</p><p>=VLOOKUP(lookup value, table, index number, FALSE)</p>",
            ["Lookup table", "Lookup value", "VLOOKUP", "Index number"],
            ["Click the answer cell and type =VLOOKUP(.", "Click the cell with the value to find, then type a comma.", "Drag across the table, starting with the column you search. Type a comma.", "Type the number of the answer column, a comma and FALSE. Close the bracket and press Enter."],
            VBOX, ("How long can I keep it?", "<p>Find how many days book 12 can be kept.</p>", books(["12"], "Days", {"B2": "=VLOOKUP(A2,D2:F4,3,FALSE)"}, open=["A2"], target=["B2"]),
                   ["12 is found in column D.", "Days is column 3 of the table, so B2 shows 7.", "Type 13 in A2 and B2 shows 21."]),
            [("=VLOOKUP(A2,D2:F4,6,FALSE)", "Column F is the third column of the table. A number bigger than the table is wide gives #REF!.", "=VLOOKUP(A2,D2:F4,3,FALSE)")],
            [task("Easy", "Name the book", "<p>In <strong>B2</strong>, show the <strong>title</strong> of the book.</p>", lambda e, **k: books(["13"], "Title", e, **k), "B", "=VLOOKUP(A{r},D2:F4,2,FALSE)", 2, 2, "<p>Title is column 2 of the table.</p>")],
            rem(1)),
    concept("exact-match-and-locking-the-table", "FALSE and $ signs", "<p>End with FALSE, so Excel finds the same value and not a near one. Lock the table, so the formula can be filled down.</p>",
            ["Exact match (FALSE)"],
            ["Type the lookup in the first row.", "Click in the table range in the formula and press F4 (Mac: Command + T) to add the $ signs.", "Check that it ends with FALSE.", "Fill down, then check the last row."],
            LOCK_BOX, ("A list of loans", "<p>The table stays at $D$2:$F$4 in every row.</p>", books(["13", "11", "12"], "Days", fillc("B", DAYS, 2, 4), open=["A2"], target=["B2", "B3", "B4"]),
                       ["B3 looks up A3 in the same table.", "Type 99 in A2 and it shows #N/A, because there is no book 99."]),
            [("=VLOOKUP(A2,D2:F4,3,FALSE) filled down", "In the next row the table becomes D3:F5, so book 11 is missed.", "=VLOOKUP(A2,$D$2:$F$4,3,FALSE)"),
             ("=VLOOKUP(A2,$D$2:$F$4,3)", "With no FALSE, a missing ID gets a near match, which is wrong.", "=VLOOKUP(A2,$D$2:$F$4,3,FALSE)")],
            [task("Easy", "Three titles", "<p>Show the <strong>title</strong> in B2 to B4. Lock the table and fill down.</p>", lambda e, **k: books(["12", "13", "11"], "Title", e, **k), "B", TITLE, 2, 4, "<p>Only A2 changes as you fill down.</p>")],
            rem(3, 4)),
    concept("hlookup-search-across", "HLOOKUP: search across", "<p>Use HLOOKUP when the values you search for are along the top row. The index number counts rows.</p>",
            ["HLOOKUP"],
            ["Type =HLOOKUP(.", "Click the value to find, then a comma.", "Drag across the table, starting with the row you search. Lock it with $ signs.", "Type the number of the answer row, then FALSE."],
            HBOX, ("How many seats?", "<p>The room names are along the top.</p>", rooms(["Blue", "Red"], "Seats", fillc("B", H.replace("{c}", "2"), 2, 3), open=["A2"], target=["B2", "B3"]),
                   ["Seats is row 2 of the table.", "Blue has 30 seats and Red has 20."]),
            [("=VLOOKUP(A2,$B$6:$D$8,2,FALSE)", "The names are in a row, not a column, so VLOOKUP cannot find them.", "=HLOOKUP(A2,$B$6:$D$8,2,FALSE)")],
            [task("Easy", "Which floor?", "<p>Show the <strong>floor</strong> of each room in B2 and B3.</p>", lambda e, **k: rooms(["Green", "Red"], "Floor", e, **k), "B", H.replace("{c}", "3"), 2, 3, "<p>Floor is row 3 of the table.</p>")],
            rem(1, 2)),
    concept("if-with-a-lookup", "IF with a lookup", "<p>Put IF <strong>around</strong> a lookup to skip empty rows. Put IF <strong>inside</strong> a lookup to choose the answer column.</p>",
            [],
            ['Start with =IF(A2<>"",.', "Type the lookup, then a comma.", 'Type "" and close the bracket.', 'Or test for empty first: =IF(A2="","", then the lookup last. The result is the same.', 'To choose a column, use IF as the index number, such as IF(B2="Staff",3,2).'],
            EXAM_BLANK, ("One empty row", "<p>Row 3 has no ID yet.</p>", books(["13", "", "11"], "Days", fillc("B", VB.replace("{c}", "3"), 2, 4), open=["A3"], target=["B2", "B3", "B4"]),
                         ["B3 shows nothing, not #N/A.", "Type 12 in A3 and B3 shows 7."]),
            [('=VLOOKUP(A3,$D$2:$F$4,3,FALSE) for an empty A3', "There is nothing to find, so it shows #N/A.", '=IF(A3<>"",VLOOKUP(A3,$D$2:$F$4,3,FALSE),"")')],
            [task("Medium", "Titles with a gap", "<p>Show the <strong>title</strong> in B2 to B4, and nothing for an empty row.</p>", lambda e, **k: books(["12", "", "13"], "Title", e, **k), "B", VB.replace("{c}", "2"), 2, 4, '<p>The test A2<>"" comes first.</p>'),
             task("Medium", "Test for empty first", "<p>Start with <strong>=IF(A2=\"\",\"\",</strong> and put the lookup last. Show the <strong>days</strong> in B2 to B4.</p>", lambda e, **k: books(["", "11", "12"], "Days", e, **k), "B", VE.replace("{c}", "3"), 2, 4, "<p>Empty: show nothing. Not empty: do the VLOOKUP.</p>"),
             task("Challenge", "Title or days", "<p>Type one formula in <strong>B2</strong>. If <strong>B1</strong> says Title, show the title. If not, show the days.</p>", lambda e, **k: books(["11"], "Title", e, **k), "B", '=VLOOKUP(A{r},$D$2:$F$4,IF($B$1="Title",2,3),FALSE)', 2, 2, "<p>IF gives the index number 2 or 3.</p>")],
            rem(6, 7)),
    concept("lookup-a-list-with-plus-one", "A list with + 1", "<p>Use the item number to choose the row. Row 1 of the table holds the headings, so add 1.</p>",
            [],
            ["Number the rows 1, 2, 3 in column A.", "Type =HLOOKUP( and the heading cell, locked: $B$1.", "Add the locked table, with its heading row.", "For the row number, type the item number + 1, such as A4+1.", "If a list is short, use IF to show nothing in place of 0."],
            EXAM_PLUS, ("Who is in the club?", "<p>Change <strong>B1</strong> to Chess to see its members.</p>", clubs("Art", fillc("B", P0, 4, 6), open=["B1"], target=["B4", "B5", "B6"]),
                        ["B4 reads row 2 of the table: Ana.", "Chess has two members, so B6 shows nothing."]),
            [("=HLOOKUP($B$1,$D$1:$E$4,A4,FALSE)", "Row 1 is the heading, so the list starts with Art, not Ana.", "=HLOOKUP($B$1,$D$1:$E$4,A4+1,FALSE)")],
            [task("Medium", "The Art club", "<p>Show the three members of Art in B4 to B6.</p>", lambda e, **k: clubs("Art", e, **k), "B", P, 4, 6, "<p>A4+1 is 2, A5+1 is 3 and A6+1 is 4.</p>"),
             task("Challenge", "No zeros", "<p>Show the members of Chess in B4 to B6, and nothing where there is no member.</p>", lambda e, **k: clubs("Chess", e, **k), "B", P0, 4, 6, "<p>The lookup of an empty cell is 0, so IF tests for 0.</p>")],
            rem(5)),
    concept("lookup-from-another-sheet-or-file", "Another sheet or file", "<p>Put the sheet name and ! before the range. For a CSV file, use the file name: books.csv!$A$2:$C$4.</p>",
            [],
            ["Open both files, if the table is in another file.", "Type the lookup up to the table part.", "Click the other tab or file and drag across the table.", "Check the $ signs, then finish with the index number and FALSE."],
            OTHER_BOX, ("The table is on the Books sheet", "<p>Use the tabs to see both sheets.</p>", loans(fillc("C", S.replace("{s}", "Books").replace("{c}", "3"), 2, 4), open=["A2"], target=["C2", "C3", "C4"]),
                        ["C2 searches the Books sheet for 13 and shows 21.", "The formula is on the Loans sheet."]),
            [("=VLOOKUP(A2,$A$2:$C$4,3,FALSE)", "With no sheet name, Excel searches the sheet the formula is on.", "=VLOOKUP(A2,Books!$A$2:$C$4,3,FALSE)")],
            [task("Medium", "From a CSV file", "<p>The table is in <strong>books.csv</strong>. Show the <strong>days</strong> in C2 to C4.</p>", lambda e, **k: loans(e, name="books.csv", **k), "C", S.replace("{s}", "books.csv").replace("{c}", "3"), 2, 4, "<p>The file name takes the place of the sheet name.</p>")],
            rem(4)),
    concept("xlookup-and-not-found", "XLOOKUP and #N/A", "<p>XLOOKUP needs no index number and no FALSE. #N/A means that a lookup did not find the value.</p><p>=XLOOKUP(lookup value, cells to search, cells with the answers, message if not found)</p>",
            ["XLOOKUP", "#N/A"],
            ["Type =XLOOKUP( and the value to find.", "Add the cells to search, locked.", "Add the cells with the answers, locked. They must be the same size.", "If you like, add a message in quotes for a value that is not found."],
            XBOX, ("Your own message", "<p>There is no book 99.</p>", books(["11", "99"], "Title", fillc("B", XN, 2, 3), open=["A3"], target=["B2", "B3"]),
                   ["B2 shows Foxes.", "B3 shows No book, not #N/A. Type 13 in A3 to fix it."]),
            [("$D$2:$F$3 when the table ends in row 4", "The last row is missed, so book 13 shows #N/A.", "$D$2:$F$4")],
            [task("Easy", "Days with XLOOKUP", "<p>Use XLOOKUP to show the <strong>days</strong> in B2 and B3.</p>", lambda e, **k: books(["12", "11"], "Days", e, **k), "B", X.replace("{k}", "F"), 2, 3, "<p>Search column D and answer from column F.</p>")],
            rem(8)),
]


def main():
    for c in CONCEPTS:
        if not c["terms"]:
            del c["terms"]
        c["intro"] = raw(c["intro"])
        c["steps"] = [raw(x) for x in c["steps"]]
        c["example"]["explain"] = [raw(x) for x in c["example"]["explain"]]
        for pr in c["practice"]:
            pr["explain"] = raw(pr["explain"])
        for sh in [c["example"]["sheet"]] + [pr[k] for pr in c["practice"] for k in ("starter", "solution")]:
            widen(sh)
    data = {"title": "Section 6 Notes: Lookups",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 6: VLOOKUP, HLOOKUP, XLOOKUP, IF with a lookup, the + 1 row number and tables in another file, with practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-6.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-6.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
