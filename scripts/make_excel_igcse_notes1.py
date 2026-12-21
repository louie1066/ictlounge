"""Builds content/excel-igcse/notes-1.json (Excel for IGCSE ICT, Section 1 notes). Run: python3 scripts/make_excel_igcse_notes1.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" / "Exam tip" boxes from make_excel_igcse_section1.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section1 import T, REM, XC, img, INSERT_BOX, DELETE_BOX, CSV_OPEN_BOX, SAVEAS_BOX, EXAM_ACCURACY, F4_BOX  # noqa: E402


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


DISCO = {"A1": "Ticket price", "B1": "4", "A2": "Tickets sold", "B2": "30", "A3": "Income", "B3": "=B1*B2"}
STOCK = {"A1": "Item", "B1": "Qty", "A2": "Pens", "B2": "5", "A3": "Ruler", "B3": "2", "A4": "Paper", "B4": "4", "A5": "Total", "B5": "=SUM(B2:B4)"}

CONCEPTS = [
    {"id": "what-a-spreadsheet-model-is", "lesson": "what-a-spreadsheet-model-is", "title": "What a spreadsheet model is",
     "intro": "<p>A spreadsheet model copies a real situation, such as a school disco or a shop. You type the inputs, formulas work with them, and the results show in other cells.</p>"
              "<p>The big benefit is what-if analysis: change an input, and every result updates straight away. Then you can try ideas on a computer before you spend any money.</p>",
     "terms": terms("Spreadsheet model", "Variable", "What-if analysis"),
     "steps": ["Type the numbers that can change (the inputs) in their own cells, with a label beside each.",
               "Write formulas that use those cells by reference, such as =B1*B2.", "Change an input and look at the results.", "Never type a result that a formula can work out."],
     "images": [img("model-what-if", "A model drawn as three boxes: inputs (a price of 4 and 30 sold), a formula (price times sold), and a result (an income of 120). Below, a what-if: changing the price to 5 makes the income 150")],
     "example": {"title": "A disco model",
                 "intro": "<p>Change the price or the tickets sold and watch the income.</p>",
                 "sheet": sheet(DISCO, 3, 4, open=["B1", "B2"], bold=["A1", "B1", "A3", "B3"], target=["B3"]),
                 "explain": ["B1 and B2 are the variables.", "B3 holds the formula =B1*B2.", "Change B1 to 5 and the income becomes 150."]},
     "mistakes": [{"wrong": "B3: 120 (typed in)", "why": "A typed result never changes, so the model stops working as soon as an input changes.", "right": "=B1*B2"}],
     "practice": [
         {"level": "Easy", "title": "Ask what if",
          "task": "<p>Change the ticket price so that the income in B3 is <strong>150</strong>.</p>",
          "starter": sheet(DISCO, 3, 4, open=["B1"], bold=["A1", "B1", "A3", "B3"]),
          "solution": sheet(DISCO | {"B1": "5"}, 3, 4, bold=["A1", "B1", "A3", "B3"]),
          "explain": "<p>150 \u00f7 30 tickets is 5. Type 5 in B1.</p>"},
         {"level": "Medium", "title": "Add the profit",
          "task": "<p>The disco costs <strong>40</strong> (B4). In <strong>B5</strong> type a formula for the profit, which is income minus costs.</p>",
          "starter": sheet(DISCO | {"A4": "Costs", "B4": "40", "A5": "Profit"}, 3, 6, bold=["A1", "B1", "A3", "B3", "A5"]),
          "solution": sheet(DISCO | {"A4": "Costs", "B4": "40", "A5": "Profit", "B5": "=B3-B4"}, 3, 6, bold=["A1", "B1", "A3", "B3", "A5"]),
          "explain": "<p>=B3-B4 gives 120 - 40 = 80. If the price changes, the profit changes too.</p>"},
     ],
     "remember": REM[1]},
    {"id": "quick-recap-formulas", "lesson": "quick-recap-formulas", "title": "Formulas you need: a recap",
     "intro": "<p>This recap covers the formula skills that the rest of the course uses: operators and brackets, powers, locking a value with $, and the difference between a formula and a function.</p>",
     "terms": terms("Formula", "Operator", "Power (^)", "BIDMAS", "Absolute reference", "Function"),
     "steps": ["Start every formula with = and use cell references.", "Use brackets to make Excel work out a part first.", "Remember BIDMAS: brackets, powers, multiply and divide, then add and subtract.",
               "Put a value that never changes (such as a rate) in its own cell and write it with $ signs.", "Use a function, such as SUM, when a question asks for one."],
     "images": [img("order-of-operations-bidmas", "The order Excel works in: brackets first, then powers, then multiply and divide, then add and subtract, working left to right at the same level. The example =2+3*2^2 gives 14"),
                img("lock-the-rate", "A small sheet with a rate of 0.8 in B1 and three prices. The sale formulas in column C are =B4*$B$1, =B5*$B$1 and =B6*$B$1, so the rate cell stays the same when the formula is copied down")],
     "example": {"title": "Brackets change the answer",
                 "intro": "<p>Look at the formulas with Show formulas.</p>",
                 "sheet": sheet({"A1": "No brackets", "B1": "=2+3*4", "A2": "With brackets", "B2": "=(2+3)*4", "A3": "A power", "B3": "=2^3"}, 3, 4, lock_all=True, bold=["B1", "B2", "B3"]),
                 "explain": ["=2+3*4 is 14, because 3*4 is worked out first.", "=(2+3)*4 is 20, because the brackets come first.", "=2^3 is 2 x 2 x 2, which is 8."]},
     "mistakes": [{"wrong": "=B4*B1 (copied down)", "why": "The reference B1 moves down to B2, B3 and so on when the formula is copied, so the rate is lost.", "right": "=B4*$B$1"},
                  {"wrong": "=B1+B2*2 for (B1+B2) x 2", "why": "Without brackets, B2*2 is worked out before the add.", "right": "=(B1+B2)*2"}],
     "excel": F4_BOX,
     "practice": [
         {"level": "Easy", "title": "Use brackets",
          "task": "<p>A room is 4 m wide (B1) and 3 m high (B2). In <strong>B3</strong> type a formula for the perimeter, (width + height) \u00d7 2.</p>",
          "starter": sheet({"A1": "Width", "B1": "4", "A2": "Height", "B2": "3", "A3": "Perimeter"}, 3, 4, bold=["A3"]),
          "solution": sheet({"A1": "Width", "B1": "4", "A2": "Height", "B2": "3", "A3": "Perimeter", "B3": "=(B1+B2)*2"}, 3, 4, bold=["A3"]),
          "explain": "<p>(4 + 3) \u00d7 2 = 14. The brackets make the addition happen first.</p>"},
         {"level": "Medium", "title": "Lock the rate",
          "task": "<p>Sale prices are the price times the rate in <strong>B1</strong>. In <strong>C4</strong> and <strong>C5</strong> type formulas that use <strong>$B$1</strong>.</p>",
          "starter": sheet({"A1": "Rate", "B1": "0.5", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Hat", "B4": "12", "A5": "Cap", "B5": "8"}, 4, 6, bold=["A3", "B3", "C3"]),
          "solution": sheet({"A1": "Rate", "B1": "0.5", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Hat", "B4": "12", "C4": "=B4*$B$1", "A5": "Cap", "B5": "8", "C5": "=B5*$B$1"}, 4, 6, bold=["A3", "B3", "C3"]),
          "explain": "<p>=B4*$B$1 gives 6 and =B5*$B$1 gives 4. $B$1 stays on the rate wherever the formula is copied.</p>"},
     ],
     "remember": REM[2]},
    {"id": "insert-and-delete", "lesson": "insert-and-delete", "title": "Insert and delete",
     "intro": "<p>Insert adds blank cells, a row or a column. Delete removes them. Excel moves the cells around them, and it changes the formulas that use them, so they keep working.</p>",
     "terms": terms("Insert", "Delete"),
     "steps": ["Click a cell in the row (or column) you want to insert next to, or click the row number (or column letter).", "Click Insert Row or Insert Column. The new row goes above, and the new column goes to the left.",
               "To remove a row or column, pick it and click Delete Row or Delete Column.", "Check any formulas that use the cells, and look for #REF!."],
     "images": [img("insert-a-row", "A list with Pens, Ruler and Paper and a total of =SUM(B2:B4) in B5. After inserting a row above row 3 there is a blank row 3, Ruler and Paper move down, and the total moves to B6 with the formula =SUM(B2:B5)"),
                img("delete-a-column", "A table with columns Name, T1, Note and T2. After deleting the Note column, T2 moves left into column C and the gap closes. A note says the Delete key only clears what is inside the cells")],
     "example": {"title": "Insert a row in a stock list",
                 "intro": "<p>Click a cell in row 3, click Insert Row, and watch the total.</p>",
                 "sheet": sheet(STOCK, 4, 8, insdel=True, bold=["A1", "B1", "A5", "B5"]),
                 "excel": INSERT_BOX,
                 "explain": ["The new row 3 is blank.", "Ruler and Paper move down.", "The total moves to B6, and its formula becomes =SUM(B2:B5)."]},
     "mistakes": [{"wrong": "Press the Delete key to remove a column", "why": "The Delete key only clears the cells. The empty column stays, so the gap is still there.", "right": "Delete Column (Home > Cells > Delete)"},
                  {"wrong": "=B1+#REF!", "why": "A formula shows #REF! when a cell it needed was deleted.", "right": "Retype the formula with cells that exist, such as =B1+B2"}],
     "excel": DELETE_BOX,
     "practice": [
         {"level": "Easy", "title": "Insert a missing row",
          "task": "<p>Insert a row above row 3, then type <strong>Rubber</strong> and <strong>1</strong> in A3 and B3.</p>",
          "starter": sheet(STOCK, 4, 8, insdel=True, bold=["A1", "B1", "A5", "B5"]),
          "solution": sheet({"A1": "Item", "B1": "Qty", "A2": "Pens", "B2": "5", "A3": "Rubber", "B3": "1", "A4": "Ruler", "B4": "2", "A5": "Paper", "B5": "4", "A6": "Total", "B6": "=SUM(B2:B5)"}, 4, 8, bold=["A1", "B1", "A6", "B6"]),
          "explain": "<p>The total moves to B6 and shows 12. You did not have to change the formula.</p>"},
         {"level": "Medium", "title": "Delete a column",
          "task": "<p>Delete column C (Notes). The total in E2 moves, and should still show 16.</p>",
          "starter": sheet({"A1": "Name", "B1": "Test 1", "C1": "Notes", "D1": "Test 2", "E1": "Total", "A2": "Ali", "B2": "7", "C2": "late", "D2": "9", "E2": "=B2+D2"}, 6, 4, insdel=True, bold=["A1", "B1", "C1", "D1", "E1"]),
          "solution": sheet({"A1": "Name", "B1": "Test 1", "C1": "Test 2", "D1": "Total", "A2": "Ali", "B2": "7", "C2": "9", "D2": "=B2+C2"}, 6, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>Test 2 and Total move one column left. The formula becomes =B2+C2, and still gives 16.</p>"},
     ],
     "remember": REM[3]},
    {"id": "accuracy-of-data-entry", "lesson": "accuracy-of-data-entry", "title": "Accuracy of data entry",
     "intro": "<p>Every formula trusts the data you typed. One wrong digit gives a wrong answer, and Excel will not warn you. In an exam, marks go to data that matches the paper exactly.</p>",
     "terms": terms("Data entry error", "Proofread"),
     "steps": ["Read the data on the paper, and type it exactly: same spelling, capitals, spaces and numbers.", "Put each value in the cell the question names.",
               "Add no colours, borders or bold unless the question asks.", "Proofread: point at each cell and the matching item on the paper."],
     "images": [img("check-every-cell", "The data from a question paper beside the data a student typed. Sally was typed as Sallly and 15 was typed as 51, both marked in red as mistakes to find by proofreading cell by cell")],
     "example": {"title": "Spot the errors",
                 "intro": "<p>The paper says Sally 12, Omar 9, Mei Ling 15, Tomas 7. Compare it with this sheet.</p>",
                 "sheet": sheet({"A1": "Name", "B1": "Score", "A2": "Sallly", "B2": "12", "A3": "Omar", "B3": "9", "A4": "Mei Ling", "B4": "51", "A5": "Tomas", "B5": "7"}, 3, 6, lock_all=True, bold=["A1", "B1"]),
                 "explain": ["Sallly has an extra l.", "51 should be 15: the digits are swapped.", "The other cells match the paper."]},
     "mistakes": [{"wrong": "Tomas  (with a space after it)", "why": "The extra space is invisible, but Excel sees a different word.", "right": "Tomas"},
                  {"wrong": "12 kg in a cell", "why": "A number with a unit is text, so a formula cannot add it.", "right": "12"}],
     "excel": EXAM_ACCURACY,
     "practice": [
         {"level": "Easy", "title": "Fix the typing errors",
          "task": "<p>The paper says <strong>Ravi 14</strong> and <strong>Lena 8</strong>. Correct the two mistakes.</p>",
          "starter": sheet({"A1": "Name", "B1": "Score", "A2": "Rovi", "B2": "14", "A3": "Lena", "B3": "80"}, 3, 4, open=["A2", "B3"], bold=["A1", "B1"]),
          "solution": sheet({"A1": "Name", "B1": "Score", "A2": "Ravi", "B2": "14", "A3": "Lena", "B3": "8"}, 3, 4, bold=["A1", "B1"]),
          "explain": "<p>Rovi should be Ravi, and 80 should be 8. Both were typing slips.</p>"},
     ],
     "remember": REM[4]},
    {"id": "open-a-csv-file-and-save-as-xlsx", "lesson": "open-a-csv-file-and-save-as-xlsx", "title": "CSV files and .xlsx files",
     "intro": "<p>A CSV file is plain text with a comma between the cells. It holds values only. An .xlsx file is an Excel workbook, and it can keep formulas, formatting and several sheets.</p>",
     "terms": terms("CSV file", ".xlsx file"),
     "steps": ["Open the CSV file in Excel: File > Open > Browse.", "Check the data looks right in the cells.", "Save As .xlsx straight away, using the file name the question gives.", "Now add formulas and formatting."],
     "images": [img("csv-vs-xlsx", "A CSV file shown as plain text lines with commas, and an arrow labelled Save As .xlsx to an Excel workbook that keeps formulas, colours, column widths and many sheets")],
     "example": {"title": "A CSV file just opened",
                 "intro": "<p>Click Save As .xlsx, then look at the file name bar.</p>",
                 "sheet": sheet({"A1": "Event", "B1": "Price", "C1": "Sold", "A2": "Quiz night", "B2": "3", "C2": "40", "A3": "Film club", "B3": "2", "C3": "25"}, 4, 5, csv="TICKETS.CSV"),
                 "excel": SAVEAS_BOX,
                 "explain": ["Each comma in the file started a new cell.", "The file bar shows TICKETS.CSV until you save it as a workbook.", "After Save As .xlsx the sheet can keep formulas."]},
     "mistakes": [{"wrong": "Add formulas, then save as CSV", "why": "A CSV file keeps values only, so the formulas and the formatting are lost.", "right": "Save As .xlsx first, then add formulas"}],
     "excel": CSV_OPEN_BOX,
     "practice": [
         {"level": "Easy", "title": "Save, then add a formula",
          "task": "<p>Save the file as .xlsx, then type a formula in <strong>D2</strong> for the income (price \u00d7 sold).</p>",
          "starter": sheet({"A1": "Item", "B1": "Price", "C1": "Sold", "D1": "Income", "A2": "Case", "B2": "5", "C2": "12"}, 5, 4, csv="CASES.CSV", bold=["A1", "B1", "C1", "D1"]),
          "solution": sheet({"A1": "Item", "B1": "Price", "C1": "Sold", "D1": "Income", "A2": "Case", "B2": "5", "C2": "12", "D2": "=B2*C2"}, 5, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>D2 shows 60. Saving first means the formula is kept in the workbook.</p>"},
     ],
     "remember": REM[5]},
]


def main():
    data = {"title": "Section 1 Notes: Spreadsheet Models", "summary": "Detailed notes for Excel for IGCSE ICT Section 1: models, recap formulas, insert and delete, accurate data entry and CSV files, with diagrams, examples to try and practice tasks.", "concepts": CONCEPTS}
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "notes-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-1.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
