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


def section_2():
    steps = ["Party budget: what to do",
             "1. The inputs are typed in for you in B1 to B5.",
             "2. Click B6 and type =(B2+B3)*B1 (food and drinks for everyone).",
             "   Try clicking the cells instead of typing the references.",
             "3. In B7 add the cake and balloons: =B6+B4",
             "4. In B8 take the total cost away from the budget: =B5-B7",
             "5. You should see 60, 75 and 25.",
             "6. Ask what if: change the guests in B1 to 12.",
             "   The money left becomes 13. Put B1 back to 10 afterwards.",
             "7. Save your work: Ctrl + S (Mac: Command + S)."]
    inputs = [("Guests", 10), ("Food each", 4), ("Drinks each", 2), ("Cake and balloons", 15), ("Budget", 100)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for r, (label, n) in enumerate(inputs, 1):
            ws.cell(row=r, column=1, value=label)
            ws.cell(row=r, column=2, value=n)
        for r, label in enumerate(("Food and drinks", "Total cost", "Money left"), 6):
            ws.cell(row=r, column=1, value=label).font = BOLD
        if answer:
            ws["B6"], ws["B7"], ws["B8"] = "=(B2+B3)*B1", "=B6+B4", "=B5-B7"
            for cell in ("B6", "B7", "B8"):
                ws[cell].font = BOLD
            ws["D1"] = "Model answer: compare it with your own work."
            ws["D1"].font = NOTE
        else:
            for cell in ("B6", "B7", "B8"):
                ws[cell].fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=4, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 20
        ws.column_dimensions["D"].width = 60
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-2-model-answer.xlsx" if answer else "section-2-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_3():
    steps = ["Sports day results: what to do",
             "1. The names and points are typed in for you in A1 to B6.",
             "2. Click B7. Click AutoSum on the Home tab (or press Alt + =).",
             "   Check that the dotted line goes round B2 to B6, then press Enter.",
             "3. In B8 type =AVERAGE( then drag across B2 to B6, type ) and press Enter.",
             "4. Do the same in B9 with MAX, in B10 with MIN and in B11 with COUNT.",
             "5. You should see 55, 11, 15, 7 and 5.",
             "6. Ask what if: change Dev's points in B5 to 17.",
             "   The answers become 65, 13, 17, 9 and 5. Put B5 back to 7 afterwards.",
             "7. Save your work: Ctrl + S (Mac: Command + S)."]
    people = [("Ana", 12), ("Ben", 9), ("Cara", 15), ("Dev", 7), ("Eva", 12)]
    labels = ["Total points", "Average", "Highest", "Lowest", "Pupils scored"]
    formulas = ["=SUM(B2:B6)", "=AVERAGE(B2:B6)", "=MAX(B2:B6)", "=MIN(B2:B6)", "=COUNT(B2:B6)"]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"], ws["B1"] = "Name", "Points"
        ws["A1"].font = ws["B1"].font = BOLD
        for r, (name, pts) in enumerate(people, 2):
            ws.cell(row=r, column=1, value=name)
            ws.cell(row=r, column=2, value=pts)
        for r, label in enumerate(labels, 7):
            ws.cell(row=r, column=1, value=label).font = BOLD
        if answer:
            for r, f in enumerate(formulas, 7):
                ws.cell(row=r, column=2, value=f).font = BOLD
            ws["D1"] = "Model answer: compare it with your own work."
            ws["D1"].font = NOTE
        else:
            for r in range(7, 12):
                ws.cell(row=r, column=2).fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=4, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["D"].width = 66
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-3-model-answer.xlsx" if answer else "section-3-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_4():
    steps = ["Price list with sales tax: what to do",
             "1. The tax rate, 10%, is in the input cell E2.",
             "2. Click C2 and type =B2*E2. Before you press Enter, click on E2",
             "   in the formula bar and press F4 (Mac: Command + T) to make it $E$2.",
             "3. Click C2 again and double-click its fill handle (the small square",
             "   at the bottom-right corner). Excel fills down to C6.",
             "4. In D2 type =B2+C2, press Enter, then double-click its fill handle.",
             "5. In B7 use AutoSum (Alt + =), then drag its fill handle right to D7.",
             "6. You should see 45, 4.5 and 49.5 in row 7.",
             "7. Click C3 to C6: the price moves, but $E$2 stays the same.",
             "8. Ask what if: change E2 to 20%. The tax becomes 9 and the total 54.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    items = [("Pen", 2), ("Notebook", 4), ("Ruler", 1.5), ("Bag", 25), ("Calculator", 12.5)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for c, head in zip("ABCD", ("Item", "Price", "Tax", "Total")):
            ws[f"{c}1"] = head
            ws[f"{c}1"].font = BOLD
        ws["E1"], ws["E2"] = "Tax rate", 0.1
        ws["E1"].font = BOLD
        ws["E2"].number_format = "0%"
        for r, (name, price) in enumerate(items, 2):
            ws.cell(row=r, column=1, value=name)
            ws.cell(row=r, column=2, value=price)
        ws["A7"] = "Total"
        ws["A7"].font = BOLD
        if answer:
            for r in range(2, 7):
                ws[f"C{r}"] = f"=B{r}*$E$2"
                ws[f"D{r}"] = f"=B{r}+C{r}"
            for c in "BCD":
                ws[f"{c}7"] = f"=SUM({c}2:{c}6)"
                ws[f"{c}7"].font = BOLD
            ws["G1"] = "Model answer: compare it with your own work."
            ws["G1"].font = NOTE
        else:
            for r in range(2, 7):
                ws[f"C{r}"].fill = ws[f"D{r}"].fill = TINT
            for c in "BCD":
                ws[f"{c}7"].fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=7, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 12
        ws.column_dimensions["E"].width = 10
        ws.column_dimensions["G"].width = 70
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-4-model-answer.xlsx" if answer else "section-4-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
