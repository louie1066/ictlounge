"""Builds content/excel-igcse/notes-2.json (Excel for IGCSE ICT, Section 2 notes). Run: python3 scripts/make_excel_igcse_notes2.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" / "Exam tip" boxes from make_excel_igcse_section2.py.
A notes practice solution is shown as a plain table of the cells, so each "explain" also says which names to make."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import (T, REM, XC, img, NAMEBOX_BOX, DEFINE_BOX, MANAGER_BOX, LIST_BOX, CREATE_BOX, USE_BOX, EXAM_NAME)  # noqa: E402


def terms(*words):
    out = []
    for w in words:
        say, eg, mark = T[w]
        t = {"term": w, "say": say}
        if eg:
            t["eg"] = eg
        if mark:
            t["mark"] = mark
        out.append(t)
    return out


def sheet(cells, cols=3, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows}
    s.update(kw)
    return s


TAX = {"A1": "Tax rate", "B1": "0.2", "A3": "Item", "B3": "Price", "C3": "Tax", "A4": "Pens", "B4": "50", "C4": "=B4*Rate", "A5": "Ruler", "B5": "80", "C5": "=B5*Rate"}
SOLD = {"A1": "Day", "B1": "Sold", "A2": "Mon", "B2": "6", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "4", "A5": "Thu", "B5": "7", "A6": "Fri", "B6": "5", "A8": "Total"}
BOOK1 = {"A1": "Price per book", "B1": "4", "A3": "Day", "B3": "Books sold", "C3": "Income", "A4": "Mon", "B4": "18"}

CONCEPTS = [
    {"id": "why-name-a-cell", "lesson": "why-name-a-cell", "title": "Why name a cell?",
     "intro": "<p>A name is a word that stands for a cell. Instead of =B4*B1, a formula can say =B4*Rate. Anyone reading it can see what it does, and it is easier to check.</p>"
              "<p>Excel has rules for names, so not every word is allowed.</p>",
     "terms": terms("Name", "Valid name"),
     "steps": ["Pick a name that says what the cell holds, such as Tax_rate.", "Start with a letter or an underscore, and use no spaces.",
               "Check it does not look like a cell reference, such as B3 or Tax2.", "Use the name in your formulas where the cell reference would go."],
     "images": [img("why-name-a-cell", "Two versions of the same tax formula. =B4*B1 needs you to look at B1 to find out what it is. =B4*Rate says what the cell holds, because B1 has been given the name Rate"),
                img("valid-names", "A table of names. Tax_rate and Pocket_money are valid. Tax rate is not valid because it has a space, 3Rate is not valid because it starts with a number, and B3 is not valid because it looks like a cell")],
     "example": {"title": "Tax with a named rate",
                 "intro": "<p>The cell B1 has the name Rate. Click it and look at the Name Box, then change the rate.</p>",
                 "sheet": sheet(TAX, 4, 6, names=True, named={"Rate": "B1"}, open=["B1"], bold=["A3", "B3", "C3"], target=["C4", "C5"]),
                 "explain": ["The Name Box shows Rate when B1 is selected.", "C4 holds =B4*Rate.", "Change B1 and both tax amounts change."]},
     "mistakes": [{"wrong": "Tax rate (a space in the name)", "why": "A name cannot have spaces, so Excel will not make it.", "right": "Tax_rate"},
                  {"wrong": "B3 (as a name)", "why": "It looks like a cell reference, so Excel does not allow it.", "right": "Book_price"}],
     "practice": [
         {"level": "Easy", "title": "Use the name",
          "task": "<p>The cell B1 has the name <strong>Rate</strong>. In <strong>C4</strong> type a formula for the tax that uses the name.</p>",
          "starter": sheet({"A1": "Tax rate", "B1": "0.1", "A3": "Price", "B3": "Tax", "A4": "50"}, 3, 5, names=True, named={"Rate": "B1"}, open=["B4"]),
          "solution": sheet({"A1": "Tax rate", "B1": "0.1", "A3": "Price", "B3": "Tax", "A4": "50", "B4": "=A4*Rate"}, 3, 5),
          "explain": "<p>Type =A4*Rate in B4. The name Rate stands for B1, so the answer is 50 \u00d7 0.1 = 5.</p>"},
         {"level": "Medium", "title": "Spot the invalid names",
          "task": "<p>Which of <strong>Pocket_money</strong>, <strong>Pocket money</strong>, <strong>4Sale</strong> and <strong>D5</strong> are valid names? Type the valid ones in A1 and A2.</p>",
          "starter": sheet({}, 2, 3, open=["A1", "A2"]),
          "solution": sheet({"A1": "Pocket_money", "A2": "(only one is valid)"}, 2, 3),
          "explain": "<p>Only Pocket_money is valid. Pocket money has a space, 4Sale starts with a number, and D5 looks like a cell.</p>"},
     ],
     "remember": REM[1]},
    {"id": "naming-a-cell", "lesson": "naming-a-cell", "title": "Naming a cell",
     "intro": "<p>There are two ways to name a cell: the Name Box, and Formulas > Define Name. Both make a name that works in the whole workbook. The Name Manager lists the names and is where you change or delete them.</p>",
     "terms": terms("Name Box", "Define Name", "Refers to", "Name Manager"),
     "steps": ["Click the cell you want to name.", "Click the Name Box, type the name and press Enter.",
               "Or click Formulas > Define Name, type the name, check Refers to, and click OK.", "To go to a named cell later, type its name in the Name Box.",
               "To change or delete a name, open Formulas > Name Manager."],
     "images": [img("name-box-steps", "Three steps: click the cell B1, click the Name Box and type Price, then press Enter. Afterwards the Name Box shows Price whenever B1 is selected"),
                img("define-name-box", "The Define Name box with Name set to Price and Refers to set to =Sheet1!$B$1. The Refers to line shows the cell the name stands for"),
                img("name-manager-list", "The Name Manager with two names. Price refers to =Sheet1!$B$1 and Sold refers to =Sheet1!$B$4:$B$8. Buttons beside the list say New, Edit and Delete")],
     "excel": NAMEBOX_BOX,
     "example": {"title": "Name the price",
                 "intro": "<p>Click B1, type Price in the Name Box and press Enter. Then open the Name Manager.</p>",
                 "sheet": sheet(BOOK1, 4, 6, names=True, bold=["A3", "B3", "C3"], target=["B1"]),
                 "explain": ["The name Price now refers to B1.", "Typing Price in the Name Box takes you back to B1.", "The Name Manager lists it with its cells."]},
     "mistakes": [{"wrong": "Typing Price in cell B1", "why": "That puts the word in the cell. It does not name the cell.", "right": "Select B1, then type Price in the Name Box"},
                  {"wrong": "Trying to delete a name in the Name Box", "why": "The Name Box can only make a name or go to one.", "right": "Formulas > Name Manager > Delete"}],
     "practice": [
         {"level": "Easy", "title": "Name the rate",
          "task": "<p>Give the cell <strong>B1</strong> the name <strong>Rate</strong>.</p>",
          "starter": sheet({"A1": "VAT rate", "B1": "0.15"}, 3, 3, names=True, open=[]),
          "solution": sheet({"A1": "VAT rate", "B1": "0.15"}, 3, 3),
          "explain": "<p>Click B1, type Rate in the Name Box and press Enter. In Excel, check it in Formulas > Name Manager.</p>"},
         {"level": "Medium", "title": "Fix the wrong cell",
          "task": "<p>The name <strong>Rate</strong> was given to B3 by mistake. Delete it in the Name Manager, then name <strong>B1</strong> as <strong>Rate</strong>.</p>",
          "starter": sheet({"A1": "Discount rate", "B1": "0.1", "A3": "Price", "B3": "40"}, 3, 4, names=True, named={"Rate": "B3"}, open=[]),
          "solution": sheet({"A1": "Discount rate", "B1": "0.1", "A3": "Price", "B3": "40"}, 3, 4),
          "explain": "<p>Open the Name Manager, select Rate and click Delete. Then select B1 and type Rate in the Name Box. Rate now refers to B1.</p>"},
     ],
     "remember": REM[2]},
    {"id": "naming-a-range", "lesson": "naming-a-range", "title": "Naming a range",
     "intro": "<p>A range is a block of cells, such as B2:B6. A named range gives the whole block one name, so you can write =SUM(Sold) instead of =SUM(B2:B6).</p>"
              "<p>Select the whole range before you type the name, and leave out headings and totals.</p>",
     "terms": terms("Range", "Named range"),
     "steps": ["Drag to select the cells, such as B2 to B6.", "Click the Name Box, type the name and press Enter.", "Use the name inside a function: =SUM(Sold).",
               "Use the arrow beside the Name Box to find the name again."],
     "images": [img("named-range", "A column of five numbers from B2 to B6 with a bracket around them labelled Sold. The formula =SUM(Sold) is the same as =SUM(B2:B6) and gives 31")],
     "excel": LIST_BOX,
     "example": {"title": "Name the sales and add them up",
                 "intro": "<p>Select B2:B6 and name it Sold. Then type =SUM(Sold) in B8.</p>",
                 "sheet": sheet(SOLD, 3, 9, names=True, bold=["A1", "B1", "A8"], open=["B8"], target=["B2", "B6", "B8"]), "excel": CREATE_BOX,
                 "explain": ["Sold refers to B2:B6.", "=SUM(Sold) adds all five cells and gives 31."]},
     "mistakes": [{"wrong": "Naming B1:B6 as Sold", "why": "B1 is a heading, so the name covers a cell that is not a sale.", "right": "B2:B6"},
                  {"wrong": "Naming B2:B8 as Sold when B8 is the total", "why": "The total would count itself.", "right": "B2:B6"}],
     "practice": [
         {"level": "Easy", "title": "Name the marks",
          "task": "<p>Name the range <strong>B2:B6</strong> as <strong>Marks</strong>.</p>",
          "starter": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "9", "A4": "T3", "B4": "4", "A5": "T4", "B5": "7", "A6": "T5", "B6": "4"}, 3, 7, names=True, open=[]),
          "solution": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "9", "A4": "T3", "B4": "4", "A5": "T4", "B5": "7", "A6": "T5", "B6": "4"}, 3, 7),
          "explain": "<p>Drag from B2 to B6, then type Marks in the Name Box and press Enter. Marks refers to B2:B6.</p>"},
         {"level": "Medium", "title": "Average with a name",
          "task": "<p>The range B2:B6 is already named <strong>Marks</strong>. In <strong>B8</strong> type a formula that uses AVERAGE and the name.</p>",
          "starter": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "9", "A4": "T3", "B4": "4", "A5": "T4", "B5": "7", "A6": "T5", "B6": "4", "A8": "Average"}, 3, 9, names=True, named={"Marks": "B2:B6"}, open=["B8"]),
          "solution": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "9", "A4": "T3", "B4": "4", "A5": "T4", "B5": "7", "A6": "T5", "B6": "4", "A8": "Average", "B8": "=AVERAGE(Marks)"}, 3, 9),
          "explain": "<p>=AVERAGE(Marks) adds 6 + 9 + 4 + 7 + 4 = 30 and divides by 5, so it shows 6.</p>"},
     ],
     "remember": REM[3]},
    {"id": "using-names-in-formulas", "lesson": "using-names-in-formulas", "title": "Using names in formulas",
     "intro": "<p>Type the name where the cell reference would go. A name always points at the same cells, like $B$1, so you can copy the formula and the name does not move.</p>"
              "<p>If Excel shows #NAME?, it does not know a word in your formula. A name also follows its cells when you insert or delete rows.</p>",
     "terms": terms("Name in a formula", "#NAME?"),
     "steps": ["Create the name first.", "Type the formula, using the name where the reference would go.", "If you see #NAME?, check the spelling of the name.",
               "If you see #REF!, the cells the name stood for were deleted."],
     "images": [img("name-errors", "Two errors. =B5*Rte shows #NAME? because the name is spelt Rate. =B4*Rate shows #REF! after the cells that Rate stood for were deleted")],
     "excel": USE_BOX,
     "example": {"title": "A sale price with a named discount",
                 "intro": "<p>The cell B1 is named Discount. Type the formula in C4, C5 and C6.</p>",
                 "sheet": sheet({"A1": "Discount", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "40", "C4": "=B4*(1-Discount)", "A5": "Ruler", "B5": "25", "C5": "=B5*(1-Discount)"},
                                4, 6, names=True, named={"Discount": "B1"}, bold=["A3", "B3", "C3"], open=["B1"], target=["C4", "C5"]),
                 "explain": ["C4 holds =B4*(1-Discount).", "Discount stands for B1, which is 0.1.", "Change B1 and the sale prices change."]},
     "mistakes": [{"wrong": "=B4*Rte", "why": "Rte is not a name Excel knows, so the formula shows #NAME?.", "right": "=B4*Rate"},
                  {"wrong": "=B4*\"Rate\"", "why": "Quote marks make Rate into text, not a name.", "right": "=B4*Rate"}],
     "practice": [
         {"level": "Easy", "title": "Fix the spelling",
          "task": "<p>The name <strong>Rate</strong> is on B1. The formula in <strong>C4</strong> shows #NAME?. Retype it correctly.</p>",
          "starter": sheet({"A1": "Tax rate", "B1": "0.2", "A3": "Price", "B3": "50", "A4": "Tax", "B4": "=B3*Rte"}, 3, 5, names=True, named={"Rate": "B1"}, open=["B4"]),
          "solution": sheet({"A1": "Tax rate", "B1": "0.2", "A3": "Price", "B3": "50", "A4": "Tax", "B4": "=B3*Rate"}, 3, 5),
          "explain": "<p>Type =B3*Rate. The misspelt Rte is not a name, so it gave #NAME?. Now the answer is 10.</p>"},
         {"level": "Medium", "title": "Name it, then use it",
          "task": "<p>Name <strong>B1</strong> as <strong>Discount</strong>. Then in <strong>C4</strong> type the sale price: the price times (1 \u2212 Discount).</p>",
          "starter": sheet({"A1": "Discount", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "40"}, 4, 5, names=True, open=["B1"]),
          "solution": sheet({"A1": "Discount", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "40", "C4": "=B4*(1-Discount)"}, 4, 5),
          "explain": "<p>Name B1 as Discount, then type =B4*(1-Discount) in C4. The answer is 36.</p>"},
     ],
     "remember": REM[4]},
]


def widen(sh):
    """A column gets a width when its text is longer than the default column fits, as in the lessons."""
    need = {}
    for k, v in sh["cells"].items():
        v = str(v)
        col = "".join(ch for ch in k if ch.isalpha())
        if not v.startswith("=") and not v.replace(".", "").isdigit() and len(v) > 7:
            need[col] = max(need.get(col, 0), min(180, 11 * len(v) + 14))
    if need and "widths" not in sh:
        sh["widths"] = need


def main():
    for c in CONCEPTS:
        widen(c["example"]["sheet"])
        for pr in c["practice"]:
            widen(pr["starter"])
            widen(pr["solution"])
    data = {"title": "Section 2 Notes: Named Cells and Ranges",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 2: why names help, naming a cell and a range, using names in formulas and the #NAME? error, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "notes-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-2.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
