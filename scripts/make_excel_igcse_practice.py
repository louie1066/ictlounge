"""Writes the Excel for IGCSE ICT practice files and model answers into files/excel-igcse/ (one pair per section) and the CSV starter files.
Run: python3 scripts/make_excel_igcse_practice.py   (needs openpyxl: pip install openpyxl)
Each practice file has the same task as the section's exam task, so learners can try it in Excel itself. All data is original."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font

OUT = Path(__file__).resolve().parent.parent / "files" / "excel-igcse"
OUT.mkdir(parents=True, exist_ok=True)
BOLD = Font(bold=True)
NOTE = Font(italic=True, color="1F4E79")

RUNNERS = [("Dara", 5, 2), ("Eli", 8, 1.5), ("Fay", 10, 1)]


def section_1():
    # The CSV starter: open it in Excel, then Save As .xlsx
    lines = ["Runner,Km run,Pledge per km,Raised"] + [f"{n},{k},{p}," for n, k, p in RUNNERS] + ["", "Total raised,,,"]
    (OUT / "section-1-funrun.csv").write_text("\r\n".join(lines) + "\r\n", encoding="ascii")
    print("wrote", OUT / "section-1-funrun.csv")
    steps = ["Exam task: The Fun Run",
             "1. Save this file as FUNRUN.xlsx (File > Save As).",
             "2. Insert a new row above row 3 (select row 3, then Home > Insert > Insert Sheet Rows).",
             "3. In A3 to C3 type Gus, 6 and 2.",
             "4. In D2 to D5 type formulas for the money raised: km x pledge per km.",
             "5. In D7 use the SUM function to add up D2 to D5.",
             "6. The total in D7 should show 44.",
             "7. Proofread every cell against these steps, then save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        rows = list(RUNNERS)
        if answer:
            rows.insert(1, ("Gus", 6, 2))
        for c, h in enumerate(("Runner", "Km run", "Pledge per km", "Raised"), 1):
            ws.cell(row=1, column=c, value=h).font = BOLD
        for r, (n, k, p) in enumerate(rows, 2):
            ws.cell(row=r, column=1, value=n)
            ws.cell(row=r, column=2, value=k)
            ws.cell(row=r, column=3, value=p)
            if answer:
                ws.cell(row=r, column=4, value=f"=B{r}*C{r}")
        total_row = 7 if answer else 6
        ws.cell(row=total_row, column=1, value="Total raised").font = BOLD
        if answer:
            ws["D7"] = "=SUM(D2:D5)"
            ws["D7"].font = BOLD
            ws["F1"] = "Model answer: compare it with your own work."
            ws["F1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 14
        ws.column_dimensions["C"].width = 16
        ws.column_dimensions["F"].width = 70
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-1-model-answer.xlsx" if answer else "section-1-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_2():
    from openpyxl.workbook.defined_name import DefinedName
    days = [("Mon", 18), ("Tue", 25), ("Wed", 12), ("Thu", 30), ("Fri", 21)]
    steps = ["Exam task: The Book Fair",
             "1. Name cell B1 as Price (click B1, type Price in the Name Box, press Enter).",
             "2. Name the range B4:B8 as Sold.",
             "3. In C4 to C8 type formulas for the income: =Price*B4 and so on.",
             "4. In B10 use SUM with the name Sold.",
             "5. In B11 use MAX with the name Sold.",
             "6. In B12 use AVERAGE with the name Sold.",
             "7. Check your names in Formulas > Name Manager, then save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"], ws["B1"] = "Price per book", 4
        ws["A1"].font = BOLD
        for c, h in enumerate(("Day", "Books sold", "Income"), 1):
            ws.cell(row=3, column=c, value=h).font = BOLD
        for r, (d, n) in enumerate(days, 4):
            ws.cell(row=r, column=1, value=d)
            ws.cell(row=r, column=2, value=n)
            if answer:
                ws.cell(row=r, column=3, value=f"=Price*B{r}")
        for r, h in ((10, "Total sold"), (11, "Most sold"), (12, "Average sold")):
            ws.cell(row=r, column=1, value=h).font = BOLD
        if answer:
            wb.defined_names["Price"] = DefinedName("Price", attr_text="Sheet1!$B$1")
            wb.defined_names["Sold"] = DefinedName("Sold", attr_text="Sheet1!$B$4:$B$8")
            ws["B10"], ws["B11"], ws["B12"] = "=SUM(Sold)", "=MAX(Sold)", "=AVERAGE(Sold)"
            ws["F1"] = "Model answer: compare it with your own work."
            ws["F1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["B"].width = 12
        ws.column_dimensions["F"].width = 76
        wb.calculation.fullCalcOnLoad = True
        name = "section-2-model-answer.xlsx" if answer else "section-2-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    section_1()
    section_2()
