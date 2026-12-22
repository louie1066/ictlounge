"""Writes the Excel for IGCSE ICT practice files and model answers into files/excel-igcse/ (one pair per section) and the CSV starter files.
Run: python3 scripts/make_excel_igcse_practice.py   (needs openpyxl: pip install openpyxl)
Each practice file has the same task as the section's exam task, so learners can try it in Excel itself. All data is original."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font

OUT = Path(__file__).resolve().parent.parent / "files" / "excel-igcse"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parent))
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


def section_3():
    from openpyxl.workbook.defined_name import DefinedName
    rows = [("Ali", "Red", 4.62), ("Bea", "Blue", 5.18), ("Cy", "Red", 3.95), ("Dee", "Green", 4.87), ("Eli", "Blue", "Absent"),
            ("Fay", "Green", 5.41), ("Gus", "Red", None), ("Hal", "Blue", 4.09)]
    steps = ["Exam task: Sports Day",
             "1. Name B4:B11 as House and C4:C11 as Jumps (Name Box, then Enter).",
             "2. B13: COUNT of Jumps. B14: COUNTA of A4:A11. B15: the text cells in Jumps.",
             "3. B16: COUNTIF of House for \"Red\". B17: COUNTIF of Jumps for 4.5 or more.",
             "4. B18: longest jump, ROUND to 1 place. B19: average jump, ROUND to 2 places.",
             "5. B20: INT of Ali's jump. B23: COUNTIF of House using the cell B22.",
             "6. Check your names in Formulas > Name Manager, then save: Ctrl + S (Mac: Command + S)."]
    labels = {13: "Jumps measured", 14: "Names entered", 15: "Cells with text", 16: "Red house entries", 17: "Jumps of 4.5 m or more",
              18: "Longest jump (1 place)", 19: "Average jump (2 places)", 20: "Ali's jump, whole metres", 22: "House to count", 23: "Entries from that house"}
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"] = "Sports Day: Long Jump"
        ws["A1"].font = BOLD
        for c, h in enumerate(("Name", "House", "Distance (m)"), 1):
            ws.cell(row=3, column=c, value=h).font = BOLD
        for r, (n, h, d) in enumerate(rows, 4):
            ws.cell(row=r, column=1, value=n)
            ws.cell(row=r, column=2, value=h)
            if d is not None:
                ws.cell(row=r, column=3, value=d)
        for r, t in labels.items():
            ws.cell(row=r, column=1, value=t).font = BOLD
        ws["B22"] = "Blue"
        if answer:
            wb.defined_names["House"] = DefinedName("House", attr_text="Sheet1!$B$4:$B$11")
            wb.defined_names["Jumps"] = DefinedName("Jumps", attr_text="Sheet1!$C$4:$C$11")
            f = {"B13": "=COUNT(Jumps)", "B14": "=COUNTA(A4:A11)", "B15": "=COUNTA(Jumps)-COUNT(Jumps)", "B16": '=COUNTIF(House,"Red")', "B17": '=COUNTIF(Jumps,">=4.5")',
                 "B18": "=ROUND(MAX(Jumps),1)", "B19": "=ROUND(AVERAGE(Jumps),2)", "B20": "=INT(C4)", "B23": "=COUNTIF(House,B22)"}
            for k, v in f.items():
                ws[k] = v
            ws["F1"] = "Model answer: compare it with your own work."
            ws["F1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 26
        ws.column_dimensions["B"].width = 12
        ws.column_dimensions["C"].width = 14
        ws.column_dimensions["F"].width = 76
        wb.calculation.fullCalcOnLoad = True
        name = "section-3-model-answer.xlsx" if answer else "section-3-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_4():
    from openpyxl.workbook.defined_name import DefinedName
    rows = [("Basil", "Herb", 1, 18, 54), ("Mint", "Herb", 1, 25, 75), ("Rose", "Flower", 1, 6, 48), ("Tulip", "Flower", 2, 30, 60),
            ("Lavender", "Shrub", 2, 9, 72), ("Basil", "Herb", 2, 22, 66), ("Daisy", "Flower", 2, None, None), ("Rose", "Flower", 3, 11, 88),
            ("Mint", "Herb", 3, 15, 45), ("Lavender", "Shrub", 3, 7, 56)]
    steps = ["Exam task: Plant Sale",
             "1. Name B4:B13 as Type, C4:C13 as Week, D4:D13 as Sold and E4:E13 as Income (Name Box, then Enter).",
             "2. B16: SUMIF for the income of Herb. B17: SUMIFS for the income of Flower in week 2 or later.",
             "3. B18: COUNTIF for the plants that are not Herb. B19: COUNTIFS for week 2 rows with 20 or more sold.",
             "4. B20: AVERAGEIF for the average sold of Herb. B21: AVERAGEIFS for Herb in weeks 1 and 2, ROUND to 1 place.",
             "5. B22: COUNTBLANK of Sold. B23: SUMIF for the income of everything not Flower.",
             "6. B26: SUMIF for the income of the type in B25 (use the cell B25).",
             "7. Check your names in Formulas > Name Manager, then save: Ctrl + S (Mac: Command + S)."]
    labels = {15: "Answers", 16: "Herb income", 17: "Flower income, week 2 or later", 18: "Plants that are not Herb", 19: "Week 2 rows with 20 or more sold",
              20: "Average sold, Herb", 21: "Average sold, Herb, weeks 1 and 2 (1 place)", 22: "Empty Sold cells", 23: "Income of everything not Flower",
              25: "Type to total", 26: "Income of that type"}
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"] = "Plant Sale"
        ws["A1"].font = BOLD
        for c, h in enumerate(("Plant", "Type", "Week", "Sold", "Income"), 1):
            ws.cell(row=3, column=c, value=h).font = BOLD
        for r, row in enumerate(rows, 4):
            for c, v in enumerate(row, 1):
                if v is not None:
                    ws.cell(row=r, column=c, value=v)
        for r, t in labels.items():
            ws.cell(row=r, column=1, value=t).font = BOLD
        ws["B25"] = "Shrub"
        if answer:
            for nm, ref in (("Type", "$B$4:$B$13"), ("Week", "$C$4:$C$13"), ("Sold", "$D$4:$D$13"), ("Income", "$E$4:$E$13")):
                wb.defined_names[nm] = DefinedName(nm, attr_text="Sheet1!" + ref)
            f = {"B16": '=SUMIF(Type,"Herb",Income)', "B17": '=SUMIFS(Income,Type,"Flower",Week,">=2")', "B18": '=COUNTIF(Type,"<>Herb")',
                 "B19": '=COUNTIFS(Week,2,Sold,">=20")', "B20": '=AVERAGEIF(Type,"Herb",Sold)', "B21": '=ROUND(AVERAGEIFS(Sold,Type,"Herb",Week,"<3"),1)',
                 "B22": "=COUNTBLANK(Sold)", "B23": '=SUMIF(Type,"<>Flower",Income)', "B26": "=SUMIF(Type,B25,Income)"}
            for k, v in f.items():
                ws[k] = v
            ws["G1"] = "Model answer: compare it with your own work."
            ws["G1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=7, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 44
        for col in "BCDE":
            ws.column_dimensions[col].width = 11
        ws.column_dimensions["G"].width = 96
        wb.calculation.fullCalcOnLoad = True
        name = "section-4-model-answer.xlsx" if answer else "section-4-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_5():
    from make_excel_igcse_section5 import BIKES, FORMULAS
    steps = ["Exam task: Bike Hire. Type each formula in row 4, then fill it down to row 9.",
             "E: nothing if Hours is blank, else Day (5 or more), Half day (2 or more) or Short.",
             "F: No deposit if Age is 18 or more OR Member is Yes, else Deposit.",
             "G: Free lock if Hours is 5 or more AND Member is Yes, else nothing.",
             "H: use NOT. Helmet if the rider is not 16 or older, else nothing.",
             "Check two rows by hand, then save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"] = "Bike Hire"
        ws["A1"].font = BOLD
        for c, h in enumerate(("Name", "Hours", "Age", "Member", "Hire", "Deposit", "Lock", "Helmet"), 1):
            ws.cell(row=3, column=c, value=h).font = BOLD
        for r, row in enumerate(BIKES, 4):
            for c, v in enumerate(row, 1):
                if v:
                    ws.cell(row=r, column=c, value=int(v) if v.isdigit() else v)
        if answer:
            for letter, f in FORMULAS.items():
                for r in range(4, 10):
                    ws[f"{letter}{r}"] = f.replace("B4", f"B{r}").replace("C4", f"C{r}").replace("D4", f"D{r}")
            ws["J1"] = "Model answer: compare it with your own work."
            ws["J1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=10, value=line).font = BOLD if r == 1 else NOTE
        for col in "ABCDEFGH":
            ws.column_dimensions[col].width = 13
        ws.column_dimensions["J"].width = 90
        wb.calculation.fullCalcOnLoad = True
        name = "section-5-model-answer.xlsx" if answer else "section-5-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_6():
    from make_excel_igcse_section6 import HEAD, HIRE, KITROWS, FORMULAS, PACK, PACK_FORMULA

    def num(v):
        return float(v) if "." in v else int(v) if v.isdigit() else v

    hire = ["Exam task 1: the hire bill. The table is on the Kit sheet. Type each formula in row 5, then fill it down to row 10.",
            "Two rows are empty. An empty row must show nothing.",
            "B: look up the code on the Kit sheet and show the item.",
            "D: look up the price: the Member price if Type is Member, else the Visitor price.",
            "F: Price times Days. F11: the total cost.",
            "Then do task 2 on the Packing sheet."]
    pack = ["Exam task 2: the packing list. The headings are in row 1 of the table D1:F6.",
            "B4: use HLOOKUP and the number in column A to show the list for the trip in B1. Fill down to row 8.",
            "Show nothing when there is no item. Then change B1 to River and to Snow to test it.",
            "Save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws, kit, pk = wb.active, wb.create_sheet("Kit"), wb.create_sheet("Packing")
        ws.title = "Hire"
        ws["A1"] = "Camp Kit Hire"
        ws["A1"].font = BOLD
        for sheet, top, left, rows in ((ws, 4, 1, [HEAD] + HIRE), (kit, 1, 1, KITROWS), (pk, 1, 4, PACK)):
            for r, row in enumerate(rows, top):
                for c, v in enumerate(row, left):
                    if v:
                        sheet.cell(row=r, column=c, value=num(v))
                    if r == top:
                        sheet.cell(row=r, column=c).font = BOLD
        ws["A11"] = "Total"
        ws["A11"].font = BOLD
        for key, v in {"A1": "Trip", "A3": "No.", "B3": "Pack"}.items():
            pk[key] = v
            pk[key].font = BOLD
        pk["B1"] = "Hills"
        for r in range(4, 9):
            pk.cell(row=r, column=1, value=r - 3)
        if answer:
            for letter, f in FORMULAS.items():
                for r in range(5, 11):
                    ws[f"{letter}{r}"] = f.format(r=r)
            ws["F11"] = "=SUM(F5:F10)"
            for r in range(4, 9):
                pk[f"B{r}"] = PACK_FORMULA.format(r=r)
            for sheet in (ws, pk):
                sheet["H1"] = "Model answer: compare it with your own work."
                sheet["H1"].font = NOTE
        else:
            for sheet, steps in ((ws, hire), (pk, pack)):
                for r, line in enumerate(steps, 1):
                    sheet.cell(row=r, column=8, value=line).font = BOLD if r == 1 else NOTE
        for sheet in (ws, kit, pk):
            for col in "ABCDEF":
                sheet.column_dimensions[col].width = 14
            sheet.column_dimensions["H"].width = 100
        wb.calculation.fullCalcOnLoad = True
        name = "section-6-model-answer.xlsx" if answer else "section-6-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_7():
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.worksheet.filters import CustomFilter, CustomFilters, FilterColumn
    from make_excel_igcse_section7 import HIRE, HIRE_HEAD

    task1 = ["Exam task 1: search the hire list. The table is A1:E11.",
             "E13: count the hires with a reference that starts with K. Use COUNTIF and a wildcard.",
             "E14: count the hires that cost 30 or more.",
             "Sort the table by Area (A to Z), then by Cost (largest to smallest).",
             "Filter the table to show only the hires with a cost from 18 to 40 that are not in the Bay area.",
             "Then do task 2 on the Form sheet."]
    task2 = ["Exam task 2: a booking form that checks itself.",
             "Give B2:B6 a drop-down list: Kayak, Canoe, Sailboat.",
             "Give C2:C6 a rule: whole numbers from 1 to 6, with a Stop alert and your own message.",
             "Mia wants a Canoe for 6 people. Fill in B2 and C2.",
             "B9:B11: type the type of test data for the People rule: Normal, Extreme or Abnormal.",
             "Test the rule: type 4, 6 and 7 in C3.",
             "Save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws, fm = wb.active, wb.create_sheet("Form")
        ws.title = "Hires"
        rows = sorted(HIRE, key=lambda r: (r[2], -int(r[4]))) if answer else HIRE
        for r, row in enumerate([HIRE_HEAD] + list(rows), 1):
            for c, v in enumerate(row, 1):
                ws.cell(row=r, column=c, value=int(v) if v.isdigit() else v)
                if r == 1:
                    ws.cell(row=r, column=c).font = BOLD
        ws["A13"], ws["A14"] = "K hires", "30 or more"
        for c, v in enumerate(("Name", "Boat", "People"), 1):
            fm.cell(row=1, column=c, value=v).font = BOLD
        fm["A2"] = "Mia"
        for key, v in {"A8": "Data", "B8": "Type of data", "A9": 4, "A10": 6, "A11": 7}.items():
            fm[key] = v
        fm["A8"].font = fm["B8"].font = BOLD
        if answer:
            ws["E13"], ws["E14"] = '=COUNTIF(A2:A11,"K*")', '=COUNTIF(E2:E11,">=30")'
            ws.auto_filter.ref = "A1:E11"
            ws.auto_filter.filterColumn = [
                FilterColumn(colId=2, customFilters=CustomFilters(customFilter=[CustomFilter(operator="notEqual", val="Bay")])),
                FilterColumn(colId=4, customFilters=CustomFilters(_and=True, customFilter=[CustomFilter(operator="greaterThanOrEqual", val="18"), CustomFilter(operator="lessThanOrEqual", val="40")]))]
            for r, row in enumerate(rows, 2):
                ws.row_dimensions[r].hidden = row[2] == "Bay" or not 18 <= int(row[4]) <= 40
            boats = DataValidation(type="list", formula1='"Kayak,Canoe,Sailboat"', allow_blank=True, showErrorMessage=True, errorTitle="Boat", error="Pick a boat from the list")
            people = DataValidation(type="whole", operator="between", formula1="1", formula2="6", allow_blank=True, showErrorMessage=True, errorStyle="stop", errorTitle="People", error="Enter a whole number from 1 to 6")
            for rule, cells in ((boats, "B2:B6"), (people, "C2:C6")):
                rule.add(cells)
                fm.add_data_validation(rule)
            for key, v in {"B2": "Canoe", "C2": 6, "B9": "Normal", "B10": "Extreme", "B11": "Abnormal"}.items():
                fm[key] = v
            for sheet in (ws, fm):
                sheet["G1"] = "Model answer: compare it with your own work."
                sheet["G1"].font = NOTE
        else:
            for sheet, steps in ((ws, task1), (fm, task2)):
                for r, line in enumerate(steps, 1):
                    sheet.cell(row=r, column=7, value=line).font = BOLD if r == 1 else NOTE
        for sheet in (ws, fm):
            for col in "ABCDE":
                sheet.column_dimensions[col].width = 14
            sheet.column_dimensions["G"].width = 100
        wb.calculation.fullCalcOnLoad = True
        name = "section-7-model-answer.xlsx" if answer else "section-7-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_8():
    from openpyxl.styles import Alignment, PatternFill
    from make_excel_igcse_section8 import FERRY, FERRY_HEAD, ferry_cells

    steps = ["Exam-style paper: Island Ferry ticket sales.",
             "D4:D9: takings = price x tickets. E4:E9: Busy if tickets are 60 or more, otherwise Quiet.",
             "C10 and D10: totals. C11: average tickets, rounded to a whole number. C12: count the Busy routes.",
             "Merge and centre the title across A1:E1, size 16. Headings bold. Money in MOP$ with 2 decimal places.",
             "Footer: your name, centre number and candidate number. Landscape, 1 page wide.",
             "Print the values. Then show formulas, print gridlines and headings, and print the formulas on 1 page.",
             "Save: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Ferry"
        for key, v in ferry_cells(answer).items():
            ws[key] = int(v) if v.isdigit() else v
        for c in "ABCDE":
            ws.column_dimensions[c].width = 30 if c in "CE" and answer else 18
        if answer:
            ws.merge_cells("A1:E1")
            ws["A1"].alignment = Alignment(horizontal="center")
            ws["A1"].font = Font(bold=True, size=16)
            for c in "ABCDE":
                ws[f"{c}3"].font = BOLD
                ws[f"{c}3"].fill = PatternFill("solid", fgColor="DDEBF7")
            for key in [f"B{r}" for r in range(4, 10)] + [f"D{r}" for r in range(4, 11)]:
                ws[key].number_format = '"MOP$"#,##0.00'
            ws.oddFooter.center.text = "Mia Chan, MO123, 4021"
            ws.page_setup.orientation = "landscape"
            ws.sheet_properties.pageSetUpPr.fitToPage = True
            ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
            ws.print_options.gridLines = ws.print_options.headings = True
            ws["G1"], ws["G1"].font = "Model answer: compare it with your own work.", NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=7, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["G"].width = 100
        wb.calculation.fullCalcOnLoad = True
        name = "section-8-model-answer.xlsx" if answer else "section-8-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
