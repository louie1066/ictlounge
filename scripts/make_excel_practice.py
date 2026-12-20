"""Writes the Excel Basic practice files and model answers into files/excel-course/ (one pair per section).
Run: python3 scripts/make_excel_practice.py   (needs openpyxl: pip install openpyxl)
Each practice file has the same task as the section project, so learners can try it in Excel itself."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

OUT = Path(__file__).resolve().parent.parent / "files" / "excel-course"
OUT.mkdir(parents=True, exist_ok=True)
BOLD = Font(bold=True)
NOTE = Font(italic=True, color="1F4E79")
TINT = PatternFill("solid", fgColor="FFF6CC")


def section_1():
    steps = ["My shopping list: what to do",
             "1. Type Item in A1 and Price in B1.",
             "2. Type Bread, Milk, Eggs and Apples in A2 to A5.",
             "3. Type the prices in B2 to B5: 1.20, 0.95, 2.50 and 1.80.",
             "   Type numbers only, with no money sign.",
             "4. The total in B6 should then show 6.45.",
             "5. Double-click the line between the column letters A and B",
             "   to make column A fit the items.",
             "6. Save your work: Ctrl + S (Mac: Command + S)."]
    items = [("Bread", 1.2), ("Milk", 0.95), ("Eggs", 2.5), ("Apples", 1.8)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A6"], ws["B6"] = "Total", "=B2+B3+B4+B5"
        ws["A6"].font = ws["B6"].font = BOLD
        if answer:
            ws["A1"], ws["B1"] = "Item", "Price"
            for r, (name, price) in enumerate(items, 2):
                ws.cell(row=r, column=1, value=name)
                ws.cell(row=r, column=2, value=price)
            ws.column_dimensions["A"].width = 10
            ws["D1"] = "Model answer: compare it with your own work."
            ws["D1"].font = NOTE
        else:
            for cell in ("A1", "B1", "A2", "A3", "A4", "A5", "B2", "B3", "B4", "B5"):
                ws[cell].fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=4, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["D"].width = 60
        wb.calculation.fullCalcOnLoad = True   # Excel works out B6 when the file opens
        name = "section-1-model-answer.xlsx" if answer else "section-1-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    section_1()
