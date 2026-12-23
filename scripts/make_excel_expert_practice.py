"""Writes the Excel Expert practice files and model answers into files/excel-expert/ (one pair per section).
Run: python3 scripts/make_excel_expert_practice.py [section number]   (needs openpyxl: pip install openpyxl)
Each practice file has the same task as the section's project, so learners can try it in Excel itself. All data is original."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableFormula, TableStyleInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_practice import put, BOLD, NOTE  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "files" / "excel-expert"
OUT.mkdir(parents=True, exist_ok=True)


def section_1():
    from make_excel_expert_section1 import JOBS, NEW_JOB, JOB_HEAD, jobs
    steps = ["Project: Candle Workshop Jobs",
             "Use the Jobs list sheet.",
             "1. Click A2. Use Home > Fill > Series to fill the job numbers down, from 101 to 105.",
             "2. In C2, type the first name of the customer. Use Flash Fill (Ctrl + E) for the other rows.",
             "3. Make the list a table (Ctrl + T, Mac: Command + T) and name it Jobs. In G1, type Total. In G2, type =[@Quantity]*[@[Price each]]",
             "4. In I2, type =SUM(Jobs[Total]). It shows 340. Then add this job in row 7: 106, Theo Lind, Theo, Tealights, 800, 0.08. Now I2 shows 404.",
             "5. Select the job numbers and use the custom format \"Job \"000 (Ctrl + 1, Mac: Command + 1).",
             "6. Colour totals over 100 green and totals over 50 amber (Yellow Fill with Dark Yellow Text). Check the order in Conditional Formatting > Manage Rules.",
             "7. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, ws = wb.active, wb.create_sheet("Jobs list")
        info.title = "Task"
        info.column_dimensions["A"].width = 130
        lines = ["Model answer: compare it with your own work. Click a cell in the list to see the Table Design tab."] if answer else steps
        for r, line in enumerate(lines, 1):
            info.cell(row=r, column=1).value = line
            info.cell(row=r, column=1).data_type = "s"   # a step that holds a formula is still text
            info.cell(row=r, column=1).font = NOTE if answer or r == 2 else BOLD if r == 1 else Font()
        cells = jobs([*JOBS, NEW_JOB]) if answer else {k: v for k, v in jobs(JOBS, first=False).items() if k not in ("A3", "A4", "A5", "A6")}
        put(ws, cells | {"I1": "All jobs"}, [] if answer else [f"{c}1" for c in "ABCDEF"])
        ws["I1"].font = BOLD
        for c, w in zip("ABCDEFGHI", (11, 17, 14, 16, 13, 14, 12, 4, 12)):
            ws.column_dimensions[c].width = w
        last = 7 if answer else 6
        for r in range(2, last + 1):
            ws[f"F{r}"].number_format = "0.00"
        if answer:
            ws["G1"] = "Total"
            t = Table(displayName="Jobs", ref="A1:G7")
            t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
            t._initialise_columns()
            for col, head in zip(t.tableColumns, [*JOB_HEAD, "Total"]):
                col.name = head
            fx = "Jobs[[#This Row],[Quantity]]*Jobs[[#This Row],[Price each]]"   # how a file stores [@Quantity]*[@[Price each]]
            t.tableColumns[6].calculatedColumnFormula = TableFormula(attr_text=fx)
            for r in range(2, 8):
                ws[f"G{r}"] = "=" + fx
                ws[f"A{r}"].number_format = '"Job "000'
            ws.add_table(t)
            ws["I2"] = "=SUM(Jobs[Total])"
            for limit, bg, ink in (("100", "FFC6EFCE", "FF006100"), ("50", "FFFFEB9C", "FF9C5700")):   # the first rule is at the top of the list
                ws.conditional_formatting.add("G2:G7", CellIsRule(operator="greaterThan", formula=[limit], fill=PatternFill(bgColor=bg, fill_type="solid"), font=Font(color=ink)))
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = f"section-1-{'model-answer' if answer else 'practice'}.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1"]:
        globals()[f"section_{n}"]()
