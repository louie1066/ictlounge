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


def section_2():
    """Practice file (with the sheet for Lesson 4), model answer and Costs.xlsx, the source workbook. Excel stores a link as [1]June!B6 and the file name in a part of its own."""
    from openpyxl.packaging.relationship import Relationship
    from openpyxl.workbook.external_link.external import ExternalBook, ExternalCell, ExternalLink, ExternalRow, ExternalSheetData, ExternalSheetDataSet, ExternalSheetNames
    from openpyxl.worksheet.protection import SheetProtection
    from openpyxl.utils.protection import hash_password
    from make_excel_expert_section2 import VANS, TOTAL, VAN_COSTS, PLAN, PLAN_R, van
    steps = ["Project: Street Food Vans",
             "Save this file and Costs.xlsx in the same folder, and open both files.",
             "1. On the Weekend sheet, click A1. Use Data > Consolidate to add up Harbour A1:C4, Park A1:C4 and Station A1:C4. Tick Top row and Left column.",
             "2. In F1, add up the Takings column of your summary. It shows 1650.",
             "3. In F2, make a link to the total cost, cell B6 on the June sheet of Costs.xlsx. It shows 850. In F3, work out the profit: F1 minus F2. It shows 800.",
             "4. F4 holds the savings rate and F5 works out the savings. Set Formulas > Calculation Options to Manual. Change F4 to 15%. F5 stays the same until you press F9. Then it shows 120.",
             "5. Set Calculation Options back to Automatic.",
             "6. On the Next weekend sheet, use Review > Allow Edit Ranges. Harbour: B2:B5, password harbour1. Park: C2:C5, password park1. Station: D2:D5, password station1.",
             "7. Protect the Next weekend sheet with the password owner1.",
             "8. Use File > Info > Protect Workbook > Always Open Read-Only, then save: Ctrl + S (Mac: Command + S).",
             "Extra: do step 1 again on a new sheet and tick Create links to source data. Click the + buttons beside the row numbers.",
             "The Lesson 4 sheet belongs to the lesson Versions and Read-only Files, not to this project.",
             "All passwords here are for practice only. Never use them for a real file."]
    costs = Workbook()
    costs.active.title = "June"
    put(costs.active, VAN_COSTS, ["A1", "B1", "A6"])
    costs.active["B6"] = "=SUM(B2:B4)"
    costs.active.column_dimensions["A"].width = 14
    costs.calculation.fullCalcOnLoad = True
    costs.save(OUT / "Costs.xlsx")
    print("wrote", OUT / "Costs.xlsx")
    for answer in (False, True):
        wb = Workbook()
        info, ws, nx = wb.active, wb.create_sheet("Weekend"), None
        info.title = "Task"
        info.column_dimensions["A"].width = 150
        lines = ["Model answer: compare it with your own work.",
                 "Weekend: the summary holds values. Excel can put the items in another order. F2 is a link to Costs.xlsx, so keep both files in the same folder.",
                 "Next weekend: the sheet is protected with owner1. The range passwords are harbour1, park1 and station1.",
                 "This file is set to Always Open Read-Only, so Excel can ask a question when you open it."] if answer else steps
        for r, line in enumerate(lines, 1):
            info.cell(row=r, column=1).value = line
            info.cell(row=r, column=1).font = NOTE if answer or r == 2 else BOLD if r == 1 else Font()
        for name in VANS:
            v = wb.create_sheet(name)
            put(v, van(name)["cells"], ["A1", "B1", "C1"])
        nx = wb.create_sheet("Next weekend")
        put(nx, PLAN, ["A1", "B1", "C1", "D1"])
        put(ws, {"E1": "Takings", "E2": "Costs", "E3": "Profit", "E4": "Savings rate", "E5": "Savings"}, [f"E{r}" for r in range(1, 6)])
        ws["F4"], ws["F5"] = 0.15 if answer else 0.1, "=F3*F4"
        ws["F4"].number_format = "0%"
        ws.column_dimensions["A"].width = ws.column_dimensions["E"].width = 14
        if answer:
            put(ws, {"B1": "Sold", "C1": "Takings"} | {f"{c}{r}": str(v) for r, (item, (n, t)) in enumerate(TOTAL.items(), 2) for c, v in zip("ABC", (item, n, t))}, [])
            ws["F1"], ws["F2"], ws["F3"] = "=SUM(C2:C5)", "=[1]June!$B$6", "=F1-F2"
            link = ExternalLink(externalBook=ExternalBook(sheetNames=ExternalSheetNames(sheetName=["June"]),
                                                          sheetDataSet=ExternalSheetDataSet(sheetData=[ExternalSheetData(sheetId=0, row=[ExternalRow(r=6, cell=[ExternalCell(r="B6", v="850")])])])))   # the last value, for when the links are not updated
            link.externalBook.id = "rId1"
            link.file_link = Relationship(type="externalLinkPath", Target="Costs.xlsx", TargetMode="External", Id="rId1")
            wb._external_links.append(link)
            nx.protection = SheetProtection(sheet=True, password="owner1")
        else:
            four = wb.create_sheet("Lesson 4")
            put(four, {"A1": "Part", "B1": "In stock", "A2": "Screens", "B2": "25", "A3": "Batteries", "B3": "20", "A4": "Cameras", "B4": "40", "A5": "Total", "B5": "=SUM(B2:B4)"}, ["A1", "B1", "A5", "B5"])
            four.column_dimensions["A"].width = 14
        wb.calculation.fullCalcOnLoad = True
        path = OUT / f"section-2-{'model-answer' if answer else 'practice'}.xlsx"
        wb.save(path)
        if answer:
            add_ranges(path, "Next weekend", [(t, b, hash_password(p)) for t, b, p in PLAN_R])
        print("wrote", path)


def add_ranges(path, sheet, ranges):
    """Allow Edit Ranges and Always Open Read-Only: openpyxl cannot write them, so they go into the XML, right after <sheetProtection> and before <workbookPr>."""
    import re
    import zipfile
    from openpyxl import load_workbook
    part = f"xl/worksheets/sheet{load_workbook(path).sheetnames.index(sheet) + 1}.xml"
    with zipfile.ZipFile(path) as z:
        files = [(i, z.read(i.filename)) for i in z.infolist()]
    xml = "<protectedRanges>" + "".join(f'<protectedRange password="{h}" sqref="{b}" name="{t}"/>' for t, b, h in ranges) + "</protectedRanges>"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for i, data in files:
            if i.filename == part:
                text, n = re.subn(r"(<sheetProtection[^>]*/>)", lambda m: m.group(1) + xml, data.decode("utf-8"))
                assert n == 1, "the sheet is protected"
                data = text.encode("utf-8")
            if i.filename == "xl/workbook.xml":
                text, n = re.subn(r"<workbookPr\b", '<fileSharing readOnlyRecommended="1"/><workbookPr', data.decode("utf-8"))
                assert n == 1, "one workbookPr"
                data = text.encode("utf-8")
            z.writestr(i, data)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1", "2"]:
        globals()[f"section_{n}"]()
