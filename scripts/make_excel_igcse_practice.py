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


if __name__ == "__main__":
    section_1()
