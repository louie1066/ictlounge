"""Writes the Excel Expert practice files and model answers into files/excel-expert/ (one pair per section).
Run: python3 scripts/make_excel_expert_practice.py [section number]   (needs openpyxl, and XlsxWriter for sections 3 to 8 and 10: pip install openpyxl XlsxWriter; sections 8 and 10 also need node, playwright and Chrome, sections 11 and 12 playwright and Chrome)
Each practice file has the same task as the section's project, so learners can try it in Excel itself. All data is original."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font, PatternFill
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


def section_3():
    """Written with XlsxWriter: it can mark a formula as a dynamic array. With openpyxl, Excel would show { } around it, and D2# would give #REF!.
    Each formula is saved with its results, so that a program without FILTER can show them too."""
    import random
    import xlsxwriter
    from make_excel_expert_section3 import (ALL_CAMP, BOOK_HEAD, CABIN_F, CAMP, COST_F, DRAW_F, INCOME_F, OWED_F, PITCH_F, TOP_F, UNPAID_F, camp_cost, camp_income, owing)
    steps = ["Project: Lakeside Campsite Bookings",
             "Use the Report sheet. The list is already an Excel Table called Bookings.",
             "You need Microsoft 365, Excel 2021, Excel 2024 or Excel for the web.",
             "1. In H2, work out the cost of every booking with one formula: nights multiplied by the rate. Use the table names. In K7, add up the costs with H2#. It shows 1220.",
             "2. In J2, list each type of pitch once, from A to Z. In K2, work out the income of each type with SUMIFS, H2# and J2#. Cabin 600, Caravan 350, Tent 270.",
             "3. In L2, list the names of the guests who have not paid. If there are none, show None. In K8, add up what they owe with SUMIFS. It shows 519.",
             "4. In M2, list the names of the guests with a cabin who have not paid. In K9, add up what they owe. It shows 300.",
             "5. In N2, list all the names, with the highest cost first. Rossi is first and Mbeki is last.",
             "6. Add this booking in row 12: 511, Moreau, Cabin, 1, 60, No. Every list grows. Now K7 shows 1280, K8 shows 579 and K9 shows 360.",
             "7. On the Draw sheet, make the places 1 to 11 in A2 with SEQUENCE. In B2, put the names in a random order with SORTBY and RANDARRAY. Press F9 to mix them again.",
             "8. Keep the result of the draw: copy the names and use Home > Paste > Values in the same cells.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        rows = ALL_CAMP if answer else CAMP
        path = OUT / f"section-3-{'model-answer' if answer else 'practice'}.xlsx"
        wb = xlsxwriter.Workbook(str(path))
        bold, note = wb.add_format({"bold": True}), wb.add_format({"italic": True, "font_color": "#1F4E79"})
        info, ws, dr = wb.add_worksheet("Task"), wb.add_worksheet("Report"), wb.add_worksheet("Draw")
        info.set_column("A:A", 150)
        lines = ["Model answer: compare it with your own work. Click any answer to see the blue line around its spill range.",
                 "The Draw sheet still has its formula, so the names change each time Excel calculates. Your order will be different."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)
        ws.add_table(0, 0, len(rows), 5, {"name": "Bookings", "style": "Table Style Medium 2", "columns": [{"header": h} for h in BOOK_HEAD],
                                          "data": [[int(v) if v.isdigit() else v for v in r] for r in rows]})
        for c, w in zip("ABCDEFGHIJKLMN", (11, 11, 11, 10, 9, 9, 4, 9, 4, 14, 10, 12, 12, 12)):
            ws.set_column(f"{c}:{c}", w)
        dr.set_column("A:B", 12)
        for sh, key, word in ((ws, "H1", "Cost"), (ws, "J1", "Pitch"), (ws, "K1", "Income"), (ws, "L1", "Not paid"), (ws, "M1", "Cabins"), (ws, "N1", "By cost"), (ws, "J7", "Total"), (ws, "J8", "Owed"), (ws, "J9", "Owed, cabins"), (dr, "A1", "Place"), (dr, "B1", "Name")):
            sh.write_string(key, word, bold)

        def spill(sh, key, formula, results):
            """One dynamic array formula with its results (a list goes down)."""
            c, r = key[0], int(key[1:])
            fx = formula.replace("H2#", "ANCHORARRAY(H2)").replace("J2#", "ANCHORARRAY(J2)")
            sh.write_dynamic_array_formula(f"{key}:{c}{r + len(results) - 1}", fx, None, results[0])
            for n, v in enumerate(results[1:], 1):
                sh.write(f"{c}{r + n}", v)
        if answer:
            cost, inc, order = camp_cost(rows), camp_income(rows), sorted(rows, key=lambda x: -int(x[3]) * int(x[4]))
            draw = [x[1] for x in rows]
            random.Random(7).shuffle(draw)
            for key, f, res in (("H2", COST_F, cost), ("J2", PITCH_F, list(inc)), ("K2", INCOME_F, list(inc.values())), ("L2", UNPAID_F, owing(rows)[0]), ("M2", CABIN_F, owing(rows, "Cabin")[0]), ("N2", TOP_F, [x[1] for x in order]),
                                ("K7", "=SUM(H2#)", [sum(cost)]), ("K8", OWED_F, [owing(rows)[1]]), ("K9", '=SUMIFS(H2#,Bookings[Pitch],"Cabin",Bookings[Paid],"No")', [owing(rows, "Cabin")[1]])):
                spill(ws, key, f, res)
            spill(dr, "A2", "=SEQUENCE(11)", list(range(1, 12)))
            spill(dr, "B2", DRAW_F, draw)
        wb.close()
        print("wrote", path)


def section_4():
    """Written with XlsxWriter too. LET and its names, and LAMBDA and its parameters, need prefixes in the file (_xlfn. and _xlpm.), or Excel shows #NAME?."""
    import re
    from datetime import date, datetime, time
    import xlsxwriter
    from make_excel_expert_section4 import DESK_F, DUE_F, FREE, JOB_HEAD, JOBS, LATER, LEFT_F, PRICE_F, PRICES, DUE, ITEMS, REPAIR, STARTS, TODAY, left
    steps = ["Project: Oak Lane Furniture Repairs",
             "Use the Jobs sheet. You need Microsoft 365, Excel 2024 or Excel for the web.",
             "The date today is typed in L2 (17 March 2027), so your answers will match ours. The holidays are in L4 and L5.",
             "1. In H2, show the item with SWITCH: C is Chair, T is Table, B is Bookcase. Show Check for any other code. Fill it down to H9. Job 706 shows Check.",
             "2. In I2, work out the price of job 701 with LET. One hour costs 25. Add the materials. If the total is more than 250, take 10% off. I2 shows 118.",
             "3. In N2, write the same rule as a LAMBDA with the parameters hours and materials. Test it with (12,60). N2 shows 324.",
             "4. Save the LAMBDA with the name REPAIRPRICE: Formulas > Define Name. Leave out the call (12,60). Add a comment.",
             "5. In I2, use =REPAIRPRICE(F2,G2) and fill it down to I9. In I11, add up the prices. The total is 1615.5.",
             "6. In J2, find the due date with WORKDAY. Leave out the holidays. Fill it down to J9 and format the answers as dates. Job 707 is due on 5 April 2027.",
             "7. In K2, show Passed if the due date is before today. If not, count the working days from today to the due date with NETWORKDAYS. Leave out the holidays. Fill it down to K9.",
             "8. The shop now repairs desks. Add D and Desk to the formula in H2 and fill it down. Then change L2 to 22 March 2027. Jobs 701, 702, 704 and 706 show Passed.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]

    def midnight(d):
        return datetime.combine(d, time())

    def raw(f, r=2):
        """The formula as it must be in the file."""
        f = re.sub(r"\b(hours|materials|total)\b", r"_xlpm.\1", f.replace("{r}", str(r)))
        return re.sub(r"\b(LAMBDA|LET|SWITCH)\(", r"_xlfn.\1(", f)
    for answer in (False, True):
        path = OUT / f"section-4-{'model-answer' if answer else 'practice'}.xlsx"
        wb = xlsxwriter.Workbook(str(path))
        bold, note, day = wb.add_format({"bold": True}), wb.add_format({"italic": True, "font_color": "#1F4E79"}), wb.add_format({"num_format": "dd/mm/yyyy"})
        info, ws = wb.add_worksheet("Task"), wb.add_worksheet("Jobs")
        info.set_column("A:A", 150)
        lines = ["Model answer: compare it with your own work. Step 8 is done here too, so today is 22 March 2027 in L2.", "Open Formulas > Name Manager to see the function REPAIRPRICE."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)
        for c, w in zip("ABCDEFGHIJKLMN", (8, 12, 8, 12, 8, 8, 11, 11, 10, 12, 11, 12, 4, 10)):
            ws.set_column(f"{c}:{c}", w)
        for c, h in enumerate([*JOB_HEAD, "Item", "Price", "Due", "Days left", "Today"]):
            ws.write_string(0, c, h, bold)
        ws.write_string("N1", "Test", bold)
        ws.write_string("H11", "Total", bold)
        ws.write_string("L3", "Holidays", bold)
        ws.write_datetime("L2", midnight(LATER if answer else TODAY), day)
        for r, d in enumerate(FREE, 4):
            ws.write_datetime(f"L{r}", midnight(d), day)
        for r, (j, s) in enumerate(zip(JOBS, STARTS), 2):
            for c, v in zip("ABCEFG", (j[0], j[1], j[2], *j[4:])):
                ws.write(f"{c}{r}", int(v) if v.isdigit() else v)
            ws.write_datetime(f"D{r}", midnight(s), day)
        if answer:
            wb.define_name("REPAIRPRICE", raw(REPAIR))
            for r, (item, price, due, lf) in enumerate(zip(ITEMS, PRICES, DUE, left(LATER)), 2):
                ws.write_formula(f"H{r}", raw(DESK_F, r), None, "Desk" if item == "Check" else item)
                ws.write_formula(f"I{r}", raw(PRICE_F, r), None, price)
                ws.write_formula(f"J{r}", raw(DUE_F, r), day, (due - date(1899, 12, 30)).days)
                ws.write_formula(f"K{r}", raw(LEFT_F, r), None, lf)
            ws.write_formula("I11", "=SUM(I2:I9)", None, sum(PRICES))
            ws.write_dynamic_array_formula("N2:N2", raw(REPAIR + "(12,60)"), None, 324)
        wb.close()
        print("wrote", path)


def section_5():
    """The broken workbook of the project. It has a real circular reference in H10, so Excel shows a warning when it opens; the Task sheet says so. The stored answers
    are what Excel shows at first (0 in H10), so that the file also looks right in a preview."""
    import xlsxwriter
    from make_excel_expert_section5 import COST, HIRE, HIRE_HEAD, RIGHT, SLIPS
    steps = ["Project: Starlight Costume Hire",
             "When you open this file, Excel shows a warning about a circular reference. This is one of the mistakes. Click OK.",
             "The owner says: The numbers look wrong. There are 7 mistakes on the Hire sheet. Find and fix them one at a time. The tools are in Formulas > Formula Auditing.",
             "1. Add watches for F10 and K9: Formulas > Watch Window > Add Watch. Then find the number stored as text in column C and convert it. C10 shows 40.",
             "2. The cost is days x price per day + extras. One formula in column F does not match the others. Fix it. F6 shows 183.",
             "3. The total in F10 misses a booking. Fix it. F10 shows 1,150.",
             "4. Click K2 and use Trace Dependents. One cell in column G gets no arrow, because somebody typed a number over its formula. Put the formula back. G10 shows 287.50.",
             "5. The total in H10 uses its own cell. Fix it. H10 shows 862.50.",
             "6. K8 shows an error. Use Trace Precedents and find the empty cell. The average is the total cost divided by the total days. K8 shows 28.75.",
             "7. Four partners share the money that is left after the cleaning costs. K9 is much too high. Use Evaluate Formula (Windows) to see what Excel works out first. Fix it. K9 shows 210.",
             "8. Test your work: change the deposit rate in K2 to 30%. G10 shows 345 and H10 shows 805.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    n = [h[2] for h in HIRE]

    def answers(cost, dep, bad):
        bal = [c - d for c, d in zip(cost, dep)]
        out = {f"{c}{r}": v for c, col in (("F", cost), ("G", dep), ("H", bal)) for r, v in enumerate(col, 2)}
        days, total = sum(n) - (6 if bad else 0), sum(cost[:7] if bad else cost)
        return out | {"C10": days, "F10": total, "G10": sum(dep), "H10": 0 if bad else sum(bal), "K6": total, "K7": days, "K8": "#DIV/0!" if bad else total / days, "K9": total - 310 / 4 if bad else (total - 310) / 4}
    for answer in (False, True):
        path = OUT / f"section-5-{'model-answer' if answer else 'practice'}.xlsx"
        cells = RIGHT | ({"K2": "30%"} if answer else SLIPS)
        cost = [c - (15 if i == 4 and not answer else 0) for i, c in enumerate(COST)]
        dep = [20 if i == 3 and not answer else c * (0.3 if answer else 0.25) for i, c in enumerate(cost)]
        known = answers(cost, dep, not answer)
        wb = xlsxwriter.Workbook(str(path))
        bold, note, money, pct = wb.add_format({"bold": True}), wb.add_format({"italic": True, "font_color": "#1F4E79"}), wb.add_format({"num_format": "#,##0.00"}), wb.add_format({"num_format": "0%"})
        info, ws = wb.add_worksheet("Task"), wb.add_worksheet("Hire")
        info.set_column("A:A", 150)
        lines = ["Model answer: compare it with your own work. Step 8 is done here too, so the deposit rate in K2 is 30%.", "All 7 mistakes are fixed. Click a cell to read its formula."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)
        for c, w in zip("ABCDEFGHIJK", (10, 12, 7, 9, 8, 11, 11, 11, 3, 18, 11)):
            ws.set_column(f"{c}:{c}", w)
        for k, v in cells.items():
            fmt = money if k[0] in "FGH" or k in ("K6", "K8", "K9") else None
            if v.startswith("="):
                ws.write_formula(k, v, fmt, known[k])
            elif v.startswith("'"):
                ws.write_string(k, v[1:])
            elif v.endswith("%"):
                ws.write_number(k, int(v[:-1]) / 100, pct)
            elif v.isdigit():
                ws.write_number(k, int(v), fmt)
            else:
                ws.write_string(k, v, bold if k[1:] == "1" or k == "A10" else None)
        wb.close()
        print("wrote", path)


def section_6():
    """The project of Section 6. The model answer has a real Data Table and real scenarios. XlsxWriter cannot write these two, so what_if() puts them into the XML."""
    import xlsxwriter
    from make_excel_expert_section6 import INT_F, LEFT_F, LENDERS, LH, NEVER_F, OK_F, PAY_F, RAXES, RB, RED, RN, RPAY, RQ, RROWS, RTWO, SAVE_F, STUDIO, left
    steps = ["Project: Red Door Recording Studio",
             "Two friends want to open a small recording studio. Can they afford it? The equipment costs 26,000. They save a deposit of 6,000 and borrow 20,000. All the data is made up.",
             "For steps 6 and 7 you need Excel for Windows or Mac. Excel for the web does not have What-If Analysis.",
             "1. Offers sheet: they save 400 a month at 3% a year. In B11, find the months for the deposit with NPER. Round up. B11 shows 15.",
             "2. In D2, find the months for each lender with NPER. Round up. Show Never if the payment does not cover the first month's interest. Fill it down to D5. You see 47, 51, 42 and Never.",
             "3. In E2, show Yes if an offer fits both limits, or No. Fill it down to E5. Only River Bank shows Yes.",
             "4. Plan sheet: they choose River Bank and pay the loan back in 4 years. In B8, find the monthly payment with PMT as a positive number (483.58). In B9, find the total interest (3,211.75).",
             "5. Loan table sheet: fill in the first 6 months. After month 6, they still owe 17,814.63. Then fill the table down to month 48. The last end balance is 0.00.",
             "6. Plan sheet: name B11, B12 and B14 (Sessions, Price, Money_left). Save three scenarios for B11:B12: Normal month 45 and 40, Quiet month 36 and 38, Busy month 54 and 42. Make a scenario summary of B14. You see 166.42, -265.58 and 634.42.",
             "7. Plan sheet: in D2, type =B8. Then make a Data Table in D2:G5. The years are along the top (B7), and the rates are down the side (B6). For 7.5% and 4 years, it shows 483.58.",
             "8. The rate goes up to 9%. Change B6. B8 shows 497.70, B9 shows 3,889.64 and B14 shows 152.30. The old summary still shows 166.42, so make a new one.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    raw = {"B3": 26000, "B4": 6000, "B6": .075, "B7": 4, "B11": 45, "B12": 40, "B13": 1150}
    assert [float(x.rstrip("%")) / (100 if "%" in x else 1) for x in RED] == list(raw.values())
    three = [(x, [int(v) for v in x["v"]]) for x in (RN, RQ, RB)]
    for answer in (False, True):
        path = OUT / f"section-6-{'model-answer' if answer else 'practice'}.xlsx"
        wb = xlsxwriter.Workbook(str(path))
        bold, note, wrap = wb.add_format({"bold": True}), wb.add_format({"italic": True, "font_color": "#1F4E79"}), wb.add_format({"bold": True, "align": "right"})
        money, pct, pct1, grey = wb.add_format({"num_format": "#,##0.00"}), wb.add_format({"num_format": "0%"}), wb.add_format({"num_format": "0.0%"}), wb.add_format({"bold": True, "bg_color": "#D9D9D9"})
        info, of, pl, lo = (wb.add_worksheet(n) for n in ("Task", "Offers", "Plan", "Loan table"))
        info.set_column("A:A", 170)
        lines = ["Model answer: compare it with your own work. The rate is still 7.5%, so you can do step 8 here too.", "The scenarios are in Data > What-If Analysis > Scenario Manager on the Plan sheet. The Scenario Summary sheet shows the report."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)
        # Offers
        for c, w in zip("ABCDEFGH", (15, 8, 10, 9, 7, 3, 14, 9)):
            of.set_column(f"{c}:{c}", w)
        for c, h in enumerate(["Lender", "Rate", "A month", "Months", "OK?"]):
            of.write_string(0, c, h, bold)
        for r, (name, rate, a) in enumerate(LENDERS, 2):
            of.write_string(f"A{r}", name)
            of.write_number(f"B{r}", round(float(rate[:-1]) / 100, 4), pct1)
            of.write_number(f"C{r}", int(a))
            if answer:
                of.write_formula(f"D{r}", NEVER_F.replace("{r}", str(r)), None, [47, 51, 42, "Never"][r - 2])
                of.write_formula(f"E{r}", OK_F.replace("{r}", str(r)), None, "Yes" if r == 2 else "No")
        for r, (t, v) in enumerate((("Limits", None), ("Loan", 20000), ("Most a month", 520), ("Most months", 48)), 1):
            of.write_string(f"G{r}", t, None if v else bold)
            if v:
                of.write_number(f"H{r}", v)
        of.write_string("A7", "The deposit", bold)
        for r, t, v, f in ((8, "Goal", 6000, None), (9, "Yearly rate", .03, pct), (10, "Save a month", 400, None)):
            of.write_string(f"A{r}", t)
            of.write_number(f"B{r}", v, f)
        of.write_string("A11", "Months")
        # Plan
        for c, w in zip("ABCDEFG", (18, 12, 3, 10, 10, 10, 10)):
            pl.set_column(f"{c}:{c}", w)
        pl.write_string("A1", "River Bank loan", bold)
        for r, t in STUDIO.items():
            pl.write_string(f"A{r}", t)
        for k, v in raw.items():
            pl.write_number(k, v, pct1 if k == "B6" else None)
        pl.write_formula("B5", "=B3-B4", None, 20000)
        pl.write_formula("B14", LEFT_F, money, left(RED) if answer else 650)
        for k, v in RAXES.items():
            if k == "D2":
                if answer:
                    pl.write_formula(k, v, money, RPAY)
            else:
                pl.write_number(k, round(float(v.rstrip("%")) / 100, 4) if "%" in v else int(v), pct1 if "%" in v else None)
        # Loan table
        for c, w in zip("ABCDE", (8, 12, 10, 13, 12)):
            lo.set_column(f"{c}:{c}", w)
        for c, h in enumerate(LH):
            lo.write_string(0, c, h, bold)
        lo.freeze_panes(1, 0)
        for r, row in enumerate(RROWS if answer else RROWS[:6], 2):
            lo.write_number(f"A{r}", r - 1)
            if answer or r == 2:
                fs = ("=Plan!B5" if r == 2 else f"=E{r - 1}", f"=B{r}*Plan!$B$6/12", f"=Plan!$B$8-C{r}", f"=B{r}-D{r}")
                for c, f, v in list(zip("BCDE", fs, row))[:4 if answer else 1]:
                    lo.write_formula(f"{c}{r}", f, money, round(v, 9) + 0)
        if answer:
            of.write_formula("B11", SAVE_F, None, 15)
            pl.write_formula("B8", PAY_F, money, RPAY)
            pl.write_formula("B9", INT_F, money, RPAY * 48 - 20000)
            for r, row in enumerate(RTWO, 3):
                for c, v in zip("EFG", row):
                    pl.write_number(f"{c}{r}", v, money)
            for n, k in (("Sessions", "B11"), ("Price", "B12"), ("Money_left", "B14")):
                wb.define_name(n, f"=Plan!${k[0]}${k[1:]}")
            su = wb.add_worksheet("Scenario Summary")
            su.set_column("A:A", 17)
            su.set_column("B:E", 15)
            su.write_string("A1", "Scenario Summary", bold)
            for c, h in enumerate(["", "Current Values", *[x["n"] for x, _ in three]]):
                su.write(2, c, h, wrap)
            su.write_string("A4", "Changing Cells:", grey)
            su.write_string("A7", "Result Cells:", grey)
            report = [("Sessions", [45, *[v[0] for _, v in three]], None), ("Price", [40, *[v[1] for _, v in three]], None), ("", [], None), ("Money_left", [left(RED), *[left(RED, *v) for _, v in three]], money)]
            for r, (n, vals, f) in enumerate(report, 5):
                if n:
                    su.write_string(f"A{r}", n)
                    for c, v in zip("BCDE", vals):
                        su.write_number(f"{c}{r}", v, f)
            su.write_string("A10", "Current Values: the numbers in the sheet when this summary was made. The summary does not update.", note)
        wb.close()
        if answer:
            what_if(path, "Plan", "E3:G5", "B7", "B6", [(x["n"], {"B11": v[0], "B12": v[1]}) for x, v in three])
        print("wrote", path)


def section_7():
    """The project of Section 7 (Moonlight Mini Golf). A script cannot make slicers, so the model answer is a drawing of the dashboard in cells: the numbers are SUMIFS formulas on the list, and
    the chart is an ordinary Excel chart. Each result is worked out here too and must match the numbers of the lesson."""
    from datetime import datetime
    import xlsxwriter
    from make_excel_expert_section7 import GOLF, GOLF_HEAD, SIZES, golf, month
    steps = ["Project: Moonlight Mini Golf",
             "A mini golf centre has 3 courses. The manager wants one sheet that shows which course and which group size make the most money. All the data is made up.",
             "Use the Bookings sheet: 24 group bookings, April to September 2026. Slicers and pivot tables work in Excel for Windows and Mac. Excel for the web cannot do every step.",
             "1. Make a pivot table on a new sheet. Put Date in Rows and Takings in Values. Group the dates by Months only. The total is 1,982. Name the sheet Dashboard.",
             "2. Add Takings to Values two more times. Show one as % of Grand Total and one as Running Total In Date (or Months). August is 20.38%, and the running total ends at 1,982.",
             "3. Make a second pivot table from the same list. Choose Existing Worksheet and a cell on the Dashboard sheet, such as H3. Put Players in Rows and Takings in Values. Group from 1 to 12, by 4. You see 282, 918 and 782.",
             "4. In the second pivot table, add a calculated field: Profit =Takings-Costs. The total is 1,178.",
             "5. Add another calculated field: Margin =Profit/Takings. Show it as a percentage. The total is 59.43%, not the average of the three rows (57.56%).",
             "6. Add a slicer for Course. Use Report Connections to connect it to both pivot tables. Click Space: takings 686, profit 402, margin 58.60%.",
             "7. Clear the slicer. Take the share and the running total out of the first pivot table. Group its dates by Months and Quarters, and collapse the quarters. Make a column pivot chart with the title Takings by quarter. Choose a chart style and hide the field buttons. You see 836 and 1,146.",
             "8. Expand Quarter 3. You see 384, 404 and 358.",
             "9. Click Space in the slicer. Double-click the number for Quarter 3 (378). A new sheet lists 4 bookings: 84, 140, 42 and 112.",
             "10. Test the slicer: click each course. Every table and chart should change. Then save your work: Ctrl + S (Mac: Command + S)."]
    B = "Bookings!${0}$2:${0}$25"

    def fx(col, course="", size=None, span=None):
        """The SUMIFS formula and its answer. span: the first month and the month after the last one."""
        f = "SUMIFS(" + B.format(col) + (f',{B.format("A")},">="&DATE(2026,{span[0]},1),{B.format("A")},"<"&DATE(2026,{span[1]},1)' if span else "") + (f',{B.format("C")},">={size[1]}",{B.format("C")},"<={size[2]}"' if size else "") + (f',{B.format("B")},"{course}"' if course else "") + ")"
        if not (course or size or span):
            f = f"SUM({B.format(col)})"
        return f, golf("ABCDE".index(col), course or None, size, tuple(range(*span)) if span else None)

    for answer in (False, True):
        path = OUT / f"section-7-{'model-answer' if answer else 'practice'}.xlsx"
        wb = xlsxwriter.Workbook(str(path))
        fm = lambda **k: wb.add_format(k)
        bold, note = fm(bold=True), fm(italic=True, font_color="#1F4E79")
        info = wb.add_worksheet("Task")
        info.set_column("A:A", 170)
        lines = ["Model answer: compare it with your own work.", "This file shows the finished numbers and a drawing of the dashboard. It has formulas in place of pivot tables, and the slicer is only a picture made of cells, so you cannot click it.",
                 "Dashboard sheet: steps 1 to 8, with every course. Space only sheet: steps 6 and 9, after a click on Space in the slicer."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)
        if answer:
            head, headr, total = fm(bold=True, bg_color="#DDEBF7", bottom=1), fm(bold=True, bg_color="#DDEBF7", bottom=1, align="right"), dict(bold=True, bg_color="#DDEBF7", top=1)
            N, P = {"num_format": "#,##0"}, {"num_format": "0.00%"}
            plain, pct, tn, tp, tl, title = fm(**N), fm(**P), fm(**total, **N), fm(**total, **P), fm(**total), fm(bold=True, font_size=16, font_color="#1F3864")
            on, off, sl = fm(bg_color="#BDD7EE", border=1, border_color="#5B87AD", bold=True), fm(border=1, border_color="#BFBFBF"), fm(bold=True, bottom=2, bottom_color="#5B87AD")
            inside = fm(indent=1)
            for name, course in (("Dashboard", ""), ("Space only", "Space")):
                ws = wb.add_worksheet(name)
                ws.hide_gridlines(2)
                for c, w in (("A:A", 16), ("B:B", 3), ("C:C", 14), ("D:F", 15), ("G:G", 3), ("H:H", 14), ("I:K", 15)):
                    ws.set_column(c, w)
                ws.write_string("A1", "Moonlight Mini Golf: " + (f"{course} only" if course else "all courses"), title)
                ws.write_string("A3", "Course", sl)
                for k, t in enumerate(("Jungle", "Pirate", "Space"), 4):
                    ws.write_string(f"A{k}", t, on if not course or t == course else off)
                T = fx("D", course)
                for c, h in zip("CDEF", ("Row Labels", "Sum of Takings", "Share", "Running total")):
                    ws.write_string(f"{c}3", h, head if c == "C" else headr)
                run = 0
                for r, (mo, n) in enumerate(zip(("Apr", "May", "Jun", "Jul", "Aug", "Sep"), range(4, 10)), 4):
                    f, v = fx("D", course, span=(n, n + 1))
                    run += v
                    ws.write_string(f"C{r}", mo)
                    ws.write_formula(f"D{r}", "=" + f, plain, v)
                    ws.write_formula(f"E{r}", f"=D{r}/D$10", pct, v / T[1])
                    ws.write_formula(f"F{r}", f"=SUM(D$4:D{r})", plain, run)
                ws.write_string("C10", "Grand Total", tl)
                ws.write_formula("D10", "=" + T[0], tn, T[1])
                ws.write_formula("E10", "=SUM(E4:E9)", tp, 1)
                ws.write_blank("F10", None, tl)
                for c, h in zip("HIJK", ("Row Labels", "Sum of Takings", "Sum of Profit", "Sum of Margin")):
                    ws.write_string(f"{c}3", h, head if c == "H" else headr)
                for r, size in enumerate([*SIZES, None], 4):
                    t, c = fx("D", course, size), fx("E", course, size)
                    ws.write_string(f"H{r}", size[0] if size else "Grand Total", None if size else tl)
                    ws.write_formula(f"I{r}", "=" + t[0], plain if size else tn, t[1])
                    ws.write_formula(f"J{r}", f"={t[0]}-{c[0]}", plain if size else tn, t[1] - c[1])
                    ws.write_formula(f"K{r}", f"=J{r}/I{r}", pct if size else tp, (t[1] - c[1]) / t[1])
                # Quarters, with Quarter 3 open
                ws.write_string("C13", "Row Labels", head)
                ws.write_string("D13", "Sum of Takings", headr)
                for r, (t, span) in enumerate((("Qtr2", (4, 7)), ("Qtr3", (7, 10)), ("Jul", (7, 8)), ("Aug", (8, 9)), ("Sep", (9, 10)), ("Grand Total", None)), 14):
                    f, v = fx("D", course, span=span)
                    ws.write_string(f"C{r}", t, inside if r in (16, 17, 18) else tl if r == 19 else bold)
                    ws.write_formula(f"D{r}", "=" + f, tn if r == 19 else plain, v)
                q = [fx("D", course, span=x) for x in ((4, 7), (7, 10))]
                if not course:
                    assert [T[1], q[0][1], q[1][1]] == [1982, 836, 1146]
                    ch = wb.add_chart({"type": "column"})
                    ch.add_series({"name": "Total", "categories": f"='{name}'!$C$14:$C$15", "values": f"='{name}'!$D$14:$D$15", "fill": {"color": "#1F3864"}, "gap": 90, "data_labels": {"value": True}})
                    ch.set_title({"name": "Takings by quarter", "name_font": {"size": 14}})
                    ch.set_legend({"none": True})
                    ch.set_y_axis({"major_gridlines": {"visible": False}, "num_format": "#,##0"})
                    ch.set_chartarea({"fill": {"color": "#EAF2FA"}, "border": {"color": "#1F3864"}})
                    ch.set_plotarea({"fill": {"none": True}})
                    ch.set_size({"width": 470, "height": 280})
                    ws.insert_chart("H13", ch, {"description": "Column chart: takings of 836 in Quarter 2 and 1,146 in Quarter 3"})
                else:
                    assert [T[1], q[1][1]] == [686, 378]
                    ws.write_string("H13", "Step 9: the 4 bookings behind 378 (Show Details)", bold)
                    for c, h in zip("HIJK", ("Date", "Players", "Takings", "Costs")):
                        ws.write_string(f"{c}14", h, head if c == "H" else headr)
                    rows = [x for x in GOLF if x[1] == course and month(x) > 6]
                    assert [x[3] for x in rows] == ["84", "140", "42", "112"]
                    day = fm(num_format="dd/mm/yyyy", align="left")
                    for r, x in enumerate(rows, 15):
                        ws.write_datetime(f"H{r}", datetime.strptime(x[0], "%d/%m/%Y"), day)
                        for c, v in zip("IJK", x[2:]):
                            ws.write_number(f"{c}{r}", int(v))
                ws.set_landscape()
                ws.fit_to_pages(1, 1)
        bk = wb.add_worksheet("Bookings")
        bk.set_column("A:A", 12)
        bk.set_column("B:E", 10)
        for c, h in enumerate(GOLF_HEAD):
            bk.write_string(0, c, h, bold)
        date = fm(num_format="dd/mm/yyyy")
        for r, x in enumerate(GOLF, 1):
            bk.write_datetime(r, 0, datetime.strptime(x[0], "%d/%m/%Y"), date)
            bk.write_string(r, 1, x[1])
            for c in (2, 3, 4):
                bk.write_number(r, c, int(x[c]))
        bk.freeze_panes(1, 0)
        wb.close()
        print("wrote", path)


def chart_pictures(jobs):
    """PNG pictures of the page's own charts, for charts that a script cannot make in Excel. jobs: [(cells, solution lines)]."""
    import json
    import subprocess
    from playwright.sync_api import sync_playwright
    js = """const R=process.argv[1]+'/';globalThis.ExcelExpertCharts=require(R+'excel-expert-charts.js');globalThis.ExcelAdvanced=require(R+'excel-advanced.js');require(R+'excel-course.js');const E=globalThis.ExcelExpertCharts;
const col=c=>c.charCodeAt(0)-65,read=cells=>b=>{const m=/([A-Z])(\\d+):([A-Z])(\\d+)/.exec(b),o=[];for(let r=+m[2];r<=+m[4];r++){const w=[];for(let c=col(m[1]);c<=col(m[3]);c++){const v=cells[String.fromCharCode(65+c)+r];w.push(v===undefined?null:v===''||isNaN(v)?v:Number(v));}o.push(w);}return o;};
console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([cells,lines])=>{const rd=read(cells),ch=E.start(lines,rd);return [E.svg(ch,E.data(ch,rd),null),E.words(ch,E.data(ch,rd))];})))"""
    run = subprocess.run(["node", "-e", js, str(OUT.parent.parent / "js")], input=json.dumps(jobs), capture_output=True, text=True, check=True)
    css = (OUT.parent.parent / "css" / "styles.css").read_text(encoding="utf-8")
    out = []
    with sync_playwright() as p:
        chrome = Path("/usr/bin/google-chrome")
        b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 520, "height": 520}, device_scale_factor=2)
        for svg_, words in json.loads(run.stdout):
            pg.set_content(f'<style>{css}</style><style>body{{margin:0;background:#fff}}text{{font-family:Arial,sans-serif}}</style><div class="cx-pic" style="width:500px">{svg_}</div>')
            out.append((pg.locator("svg").screenshot(), words))
        b.close()
    return out


def section_8():
    """The project of Section 8 (Treetop Trail). A script cannot make these five chart types, so the model answer has a picture of each finished chart, beside the finished numbers (formulas)."""
    from io import BytesIO
    import xlsxwriter
    from make_excel_expert_section8 import VISITS, WEEKDAY, WEEKEND, MONEY, BOOKING, TAKINGS, TRAIL_ASKS, FINDINGS, TITLES, bins, box
    from make_excel_advanced_section2 import table
    steps = ["Project: Treetop Trail",
             "Treetop Trail is a walk high in the trees, with a cafe. The manager wants five charts for the end-of-season report. All the data is made up.",
             "You need Microsoft 365, or Excel 2021 or later, on Windows or on a Mac. In a browser, open the file in the Excel app if you cannot find a chart.",
             "1. Visits sheet: make a histogram of the minutes (B1:B23). Use a bin width of 20, an underflow bin of 40 and an overflow bin of 100. The columns show 1, 11, 7, 2 and 1.",
             "2. Visits sheet: make a box and whisker chart of A1:B23. The weekday median is 52 and the weekend median is 71. Excel uses Exclusive median. If your boxes are different, check Format Data Series.",
             "3. Check that the outlier points and the mean markers show. The unusual visit is 132 minutes. The weekend mean is 74.",
             "4. Money sheet: make a waterfall chart of A1:B8. The last column goes up to 20,000. That is wrong.",
             "5. Set Opening balance and Closing balance as totals: click the column two times, then right-click > Set as Total. Now the chart goes from 5,000 to 10,000.",
             "6. Booking sheet: make a funnel chart of A1:B6. In B8, work out the biggest drop (2,200). In B9, work out what part of the visitors pay (18%).",
             "7. Takings sheet: make a sunburst chart of A1:D9. Tickets is 18,400 and Cafe is 6,200.",
             "8. Questions sheet: choose the best chart for each question from the list in column B.",
             "9. Give every chart a title that says what it shows. Findings sheet: write one sentence for each chart.",
             "10. Save your work: Ctrl + S (Mac: Command + S)."]
    hb, wd, we = bins(WEEKDAY + WEEKEND, 40, 20, 100), box(WEEKDAY), box(WEEKEND)
    num = lambda rows: [[int(v) if v.lstrip("-").isdigit() else v for v in row] for row in rows]
    pics = chart_pictures([
        (table(["Day", "Minutes"], VISITS), ["Histogram of B1:B23", "Bins: width 20, underflow 40, overflow 100", "The data labels are on", "The horizontal axis title is Minutes", "The chart title is " + TITLES["hist"]]),
        (table(["Day", "Minutes"], VISITS), ["Box and Whisker chart of A1:B23", "The data labels are on", "The vertical axis title is Minutes", "The chart title is " + TITLES["box"]]),
        (table(["Item", "Amount"], MONEY), ["Waterfall chart of A1:B8", "Set as total: Opening balance, Closing balance", "The chart title is " + TITLES["fall"]]),
        (table(["Stage", "People"], BOOKING), ["Funnel chart of A1:B6", "The chart title is " + TITLES["funnel"]]),
        (table(["Area", "Type", "Item", "Takings"], TAKINGS), ["Sunburst chart of A1:D9", "The chart title is " + TITLES["sun"]])])
    for answer in (False, True):
        path = OUT / f"section-8-{'model-answer' if answer else 'practice'}.xlsx"
        wb = xlsxwriter.Workbook(str(path))
        fm = lambda **k: wb.add_format(k)
        bold, note, n0, pct, wrap, fill = fm(bold=True), fm(italic=True, font_color="#1F4E79"), fm(num_format="#,##0"), fm(num_format="0%"), fm(text_wrap=True, valign="top"), fm(bg_color="#FFF2CC", border=1, border_color="#D6B656")
        info = wb.add_worksheet("Task")
        info.set_column("A:A", 170)
        lines = ["Model answer: compare it with your own work.", "The charts here are pictures, so you cannot click them. The numbers beside them are formulas. Your charts can have other colours."] if answer else steps
        for r, line in enumerate(lines):
            info.write_string(r, 0, line, note if answer or r in (1, 2) else bold if r == 0 else None)

        def sheet_(name, heads, rows, widths):
            ws = wb.add_worksheet(name)
            for c, w in enumerate(widths):
                ws.set_column(c, c, w)
            for c, h in enumerate(heads):
                ws.write_string(0, c, h, bold)
            for r, row in enumerate(num(rows), 1):
                for c, v in enumerate(row):
                    if v != "":
                        ws.write(r, c, v, n0 if isinstance(v, int) else None)
            return ws

        def pic(ws, at, k):
            ws.insert_image(at, f"chart{k}.png", {"image_data": BytesIO(pics[k][0]), "x_scale": 0.5, "y_scale": 0.5, "description": "Picture of the finished chart. " + pics[k][1]})

        vs = sheet_("Visits", ["Day", "Minutes"], VISITS, [11, 9] + ([3, 20, 11, 11, 3] if answer else []))
        mo = sheet_("Money", ["Item", "Amount"], MONEY, [18, 10] + ([14, 3] if answer else []))
        bo = sheet_("Booking", ["Stage", "People"], BOOKING, [26, 9] + ([3] if answer else []))
        ta = sheet_("Takings", ["Area", "Type", "Item", "Takings"], TAKINGS, [10, 10, 14, 10] + ([3, 12, 10, 10, 3] if answer else []))
        bo.write_string("A8", "Biggest drop")
        bo.write_string("A9", "Paid, of all visitors")
        for c in ("B8", "B9"):
            bo.write_blank(c, None, fill)
        qs = wb.add_worksheet("Questions")
        qs.set_column("A:A", 36)
        qs.set_column("B:B", 20)
        qs.write_row("A1", ["Question", "Chart"], bold)
        for r, (q, a) in enumerate(TRAIL_ASKS, 1):
            qs.write_string(r, 0, q)
            qs.write(r, 1, a if answer else None, fill)
        qs.data_validation("B2:B5", {"validate": "list", "source": ["Histogram", "Box and Whisker", "Waterfall", "Funnel", "Sunburst", "Column"]})
        fi = wb.add_worksheet("Findings")
        fi.set_column("A:A", 20)
        fi.set_column("B:B", 60)
        fi.write_row("A1", ["Chart", "What to notice"], bold)
        for r, (n, t) in enumerate(FINDINGS, 1):
            fi.write_string(r, 0, n)
            fi.write(r, 1, t if answer else None, fm(text_wrap=True, bg_color="#FFF2CC", border=1, border_color="#D6B656"))
        if answer:
            vs.write_row("D1", ["Bin", "Visits"], bold)
            for r, (t, f, v) in enumerate((("40 or less", '=COUNTIF(B2:B23,"<=40")', hb[0]), ("40 to 60", '=COUNTIFS(B2:B23,">40",B2:B23,"<=60")', hb[1]), ("60 to 80", '=COUNTIFS(B2:B23,">60",B2:B23,"<=80")', hb[2]), ("80 to 100", '=COUNTIFS(B2:B23,">80",B2:B23,"<=100")', hb[3]), ("More than 100", '=COUNTIF(B2:B23,">100")', hb[4])), 1):
                vs.write_string(r, 3, t)
                vs.write_formula(r, 4, f, None, v)
            vs.write_row("D9", ["", "Weekday", "Weekend"], bold)
            for r, (t, f, k) in enumerate((("Quartile 1", "QUARTILE.EXC({},1)", "q1"), ("Median", "MEDIAN({})", "med"), ("Quartile 3", "QUARTILE.EXC({},3)", "q3"), ("Mean", "AVERAGE({})", "mean"), ("Longest visit", "MAX({})", None)), 9):
                vs.write_string(r, 3, t)
                for c, rng, q, l in ((4, "B2:B12", wd, WEEKDAY), (5, "B13:B23", we, WEEKEND)):
                    vs.write_formula(r, c, "=" + f.format(rng).replace("QUARTILE.EXC", "_xlfn.QUARTILE.EXC"), None, q[k] if k else max(l))
            vs.write_string("D16", "The weekend outlier is 132.", note)
            pic(vs, "H1", 0)
            pic(vs, "H20", 1)
            mo.write_string("C1", "Balance", bold)
            run = 0
            for r, (_, v) in enumerate(MONEY[:-1], 2):
                run += int(v)
                mo.write_formula(f"C{r}", f"=SUM(B$2:B{r})", n0, run)
            mo.write_formula("C8", "=B8", n0, 10000)
            pic(mo, "E1", 2)
            bo.write_formula("B8", "=B2-B3", n0, 2200)
            bo.write_formula("B9", "=B6/B2", pct, 0.18)
            pic(bo, "D1", 3)
            ta.write_row("F1", ["Area", "Total", "Share"], bold)
            for r, (n, rng, v) in enumerate((("Tickets", "D2:D5", 18400), ("Cafe", "D6:D9", 6200), ("Total", "D2:D9", 24600)), 2):
                ta.write_string(f"F{r}", n)
                ta.write_formula(f"G{r}", f"=SUM({rng})", n0, v)
                ta.write_formula(f"H{r}", f"=G{r}/G$4", pct, v / 24600)
            pic(ta, "J1", 4)
        for ws in wb.worksheets():   # one page each when printed, so no chart is cut
            ws.set_landscape()
            ws.fit_to_pages(1, 1)
        wb.close()
        print("wrote", path)


def what_if(path, sheet, answers, row, col, scens):
    """Turns typed answers into a real Data Table and adds scenarios. In the file, the first answer holds <f t="dataTable" .../>, and every answer keeps its value."""
    import re
    import zipfile
    from openpyxl import load_workbook
    part, first = f"xl/worksheets/sheet{load_workbook(path).sheetnames.index(sheet) + 1}.xml", answers.split(":")[0]
    with zipfile.ZipFile(path) as z:
        files = [(i, z.read(i.filename)) for i in z.infolist()]
    xml = '<scenarios current="0" show="0" sqref="B14">' + "".join(f'<scenario name="{n}" locked="1" count="{len(c)}" user="Compute Lounge">' + "".join(f'<inputCells r="{k}" val="{v}"/>' for k, v in c.items()) + "</scenario>" for n, c in scens) + "</scenarios>"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for i, data in files:
            if i.filename == part:
                text, n = re.subn(rf'(<c r="{first}"[^>]*>)(<v>)', rf'\1<f t="dataTable" ref="{answers}" dt2D="1" dtr="1" r1="{row}" r2="{col}"/>\2', data.decode("utf-8"))
                assert n == 1 and text.count("</sheetData>") == 1, "the first answer is there"
                data = text.replace("</sheetData>", "</sheetData>" + xml).encode("utf-8")
            z.writestr(i, data)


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


def section_9():
    """Section 9 (macros). Two sets: the lessons (Copper Kettle Tea Shop) and the project (Red Kite Couriers). All files are .xlsx with no macros, because Windows blocks macros in downloaded files.
    The macros are .txt files. The headings are plain on purpose: the learner's macro formats them."""
    import make_excel_expert_section9 as S

    def book(name, sheets, look=False, notes=()):
        wb = Workbook()
        wb.remove(wb.active)
        for title, lines in notes:
            ws = wb.create_sheet(title)
            ws.column_dimensions["A"].width = 130
            for r, line in enumerate(lines, 1):
                ws.cell(row=r, column=1).value = line
                ws.cell(row=r, column=1).data_type = "s"
                ws.cell(row=r, column=1).font = BOLD if r == 1 else Font()
        for title, head, rows in sheets:
            ws = wb.create_sheet(title)
            ws.append(head)
            for row in rows:
                ws.append(list(row))
            if look:
                for c in ws[1]:
                    c.font, c.fill = BOLD, PatternFill("solid", fgColor="A9D08E")
                for r in range(2, ws.max_row + 1):
                    if ws.cell(r, 4).value is not None:
                        ws.cell(r, 4).number_format = "0.00"
                for c, w in zip("ABCDEF", (6, 15, 9, 7, 10, 10)):
                    ws.column_dimensions[c].width = w
        wb.active = 0
        wb.save(OUT / name)
        print("wrote", name)

    shop = lambda rows: [(a, n, p, f"=B{r}*C{r}") for r, (a, n, p) in enumerate(rows, 2)]
    book("CopperKettle.xlsx", [("Saturday", S.SHOP_HEAD, shop(S.SATURDAY)), ("Sunday", S.SHOP_HEAD, shop(S.SUNDAY)), ("Stock", S.STOCK_HEAD, S.STOCK)])
    book("RiverShop.xlsx", [("Stock", S.STOCK_HEAD, S.RIVER)])
    jobs = lambda day, first, limit=None: [(first + k, *j, *(["Late" if j[3] > limit else "On time"] if limit else [])) for k, j in enumerate(S.DAYS[day])]
    first = {"Monday": 501, "Tuesday": 513, "Wednesday": 528}
    steps = ["Project: Red Kite Couriers",
             "Red Kite Couriers delivers parcels in one town. Every evening, someone formats the list and marks the late jobs by hand. Make macros that do it. All the data is made up.",
             "You need Excel on a computer. Excel for the web cannot make or run macros. The full steps are in the lesson on the website.",
             "1. Save this file as an Excel Macro-Enabled Workbook (.xlsm).",
             "2. Monday sheet, Use Relative References off: record FormatReport (Ctrl+Shift+Q). Bold headings with a yellow fill, column D with 2 decimals, column widths.",
             "3. Run FormatReport on the Tuesday sheet.",
             "4. Monday sheet, select B15, Use Relative References on: record AddSignOff. Type Checked by, Enter, Depot manager, Enter.",
             "5. Tuesday sheet, select B18: run AddSignOff.",
             "6. Edit the code: a colour of your own with RGB, and Night manager in place of Depot manager.",
             "7. Add the macro MarkLateJobs (more than 45 minutes is late). Run it on both days.",
             "8. Change the limit to 40 and run it again.",
             "9. Copy the module to Wednesday.xlsm and run the macro there."]
    book("Deliveries.xlsx", [(d, S.JOB_HEAD, jobs(d, first[d])) for d in ("Monday", "Tuesday")], notes=[("Task", steps)])
    book("Wednesday.xlsx", [("Wednesday", S.JOB_HEAD, jobs("Wednesday", first["Wednesday"]))])
    done = ["Model answer: compare it with your own work.", "This file has no macros, so Excel shows no warning. The code is in the file section-9-project-code.txt.", "The status uses the last limit: more than 40 minutes is late."]
    done += [f"{d}: {S.late(d, 45)} late jobs with the limit 45, and {S.late(d, 40)} with the limit 40." for d in S.DAYS]
    sign = [(None,) * 6, (None, "Checked by"), (None, "Night manager")]
    book("section-9-model-answer.xlsx", [(d, S.JOB_HEAD, jobs(d, first[d], 40) + (sign if d != "Wednesday" else [])) for d in S.DAYS], look=True, notes=[("Results", done)])

    def code(name, title, parts):
        out = [f"' {title}", "' Paste this into a module: Alt + F11, then Insert > Module.", "' ComputeLounge, Excel Expert, Section 9 (computelounge.com)", ""]
        for note, macro in parts:
            out += [f"' {note}", *macro, "", ""]
        (OUT / name).write_text("\r\n".join(out).rstrip() + "\r\n", encoding="ascii", newline="")
        print("wrote", name)

    code("section-9-lesson-code.txt", "Copper Kettle Tea Shop: the macros of lessons 2 to 7", [
        ("Lesson 2: recorded with Use Relative References off", S.TIDY), ("Lesson 3: always goes to A9", S.NOTE_FIXED), ("Lesson 3: recorded with Use Relative References on", S.NOTE_HERE),
        ("Lessons 6 and 7: the limit 12 gives 6 in CopperKettle and 5 in RiverShop", S.low_stock(12))])
    cut = S.EDITED.index("")
    code("section-9-project-code.txt", "Red Kite Couriers: the finished macros", [
        ("Parts 2 and 6", S.EDITED[:cut]), ("Parts 4 and 6", S.EDITED[cut + 1:]), ("Parts 7 to 9: the limit is 40 now", S.late_jobs(40))])


def add_link(path, book, tab, cells):
    """The parts that a link to another workbook needs. XlsxWriter cannot write them: the formula in the sheet is =[1]May!$B$3, and these parts say which file [1] is and keep the last values."""
    import zipfile
    ns, rel = "http://schemas.openxmlformats.org/spreadsheetml/2006/main", "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    rows = "".join(f'<row r="{k[1:]}"><cell r="{k}"><v>{v}</v></cell></row>' for k, v in cells.items())
    new = {"xl/externalLinks/externalLink1.xml": f'{head}<externalLink xmlns="{ns}"><externalBook xmlns:r="{rel}" r:id="rId1"><sheetNames><sheetName val="{tab}"/></sheetNames><sheetDataSet><sheetData sheetId="0">{rows}</sheetData></sheetDataSet></externalBook></externalLink>',
           "xl/externalLinks/_rels/externalLink1.xml.rels": f'{head}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{rel}/externalLinkPath" Target="{book}" TargetMode="External"/></Relationships>'}
    swap = {"xl/workbook.xml": ("</sheets>", '</sheets><externalReferences><externalReference r:id="rIdLink1"/></externalReferences>'),
            "xl/_rels/workbook.xml.rels": ("</Relationships>", f'<Relationship Id="rIdLink1" Type="{rel}/externalLink" Target="externalLinks/externalLink1.xml"/></Relationships>'),
            "[Content_Types].xml": ("</Types>", '<Override PartName="/xl/externalLinks/externalLink1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.externalLink+xml"/></Types>')}
    with zipfile.ZipFile(path) as z:
        files = [(i, z.read(i.filename)) for i in z.infolist()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for i, data in files:
            if i.filename in swap:
                a, b = swap[i.filename]
                text = data.decode("utf-8")
                assert text.count(a) == 1, (i.filename, a)
                data = text.replace(a, b).encode("utf-8")
            z.writestr(i, data)
        for name, text in new.items():
            z.writestr(name, text)


def add_scenarios(path, sheet, result, scens):
    """Saved scenarios (Scenario Manager), right after the cells of the sheet."""
    import zipfile
    from openpyxl import load_workbook
    part = f"xl/worksheets/sheet{load_workbook(path).sheetnames.index(sheet) + 1}.xml"
    xml = f'<scenarios current="0" show="0" sqref="{result}">' + "".join(f'<scenario name="{n}" locked="1" count="{len(c)}" user="Compute Lounge">' + "".join(f'<inputCells r="{k}" val="{v}"/>' for k, v in c.items()) + "</scenario>" for n, c in scens) + "</scenarios>"
    with zipfile.ZipFile(path) as z:
        files = [(i, z.read(i.filename)) for i in z.infolist()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for i, data in files:
            if i.filename == part:
                text = data.decode("utf-8")
                assert text.count("</sheetData>") == 1
                data = text.replace("</sheetData>", "</sheetData>" + xml).encode("utf-8")
            z.writestr(i, data)


def section_10():
    """The two practice exams. Each task has its own sheet (1.1 to 5.4) with the same cells as on the page, and the Tasks sheet has the text of every task.
    A script cannot make pivot tables or the new chart types: the learner makes the pivot table first, and the model answer has the finished numbers (formulas) and pictures of the charts."""
    import html
    import re
    from datetime import datetime
    from io import BytesIO
    import xlsxwriter
    import make_excel_expert_section10 as S

    def plain(text):
        """The text of a task without HTML."""
        text = re.sub(r"</li><li>", "; ", text)
        text = re.sub(r"</p>|<ul>|</ul>", " ", text)
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()

    first = {   # what is different in real Excel: goes before the text of the task (practice files)
        "A": {"2.1": "Open Suppliers.xlsx too.", "2.4": "Sheet 2.4 is empty. The sheets Bridge and Market are at the end of this workbook.",
              "4.3": "Copy the code from sheet 4.3. Press Alt + F11, choose Insert > Module and paste it. You need Excel on a computer.",
              "5.2": "First make a pivot table: Kind in Rows, and Sales in Values two times.", "5.3": "First make a pivot table: Kind in Rows and Sales in Values."},
        "B": {"4.3": "First make a pivot table: Room type in Rows and Paid in Values.", "4.4": "First make a pivot table: Age in Rows and Paid in Values.", "5.1": "First make a pivot table: Room type in Rows and Paid in Values."}}
    after = {"A": {"2.3": "This setting works for all of Excel. When you have checked your answer, set it back to Automatic."}, "B": {"3.2": "If the number does not change, open Bills.xlsx too, refresh the link again and press F9."}}
    intro = {
        "A": ["Save this file and Suppliers.xlsx in the same folder."],
        "B": ["Save this file and Bills.xlsx in the same folder. Close all other Excel files before you open this one, because task 3.1 needs its calculation setting.",
              "Excel shows a warning about a circular reference when you open the file. It belongs to task 4.2. Click OK. If Excel asks about links, do not update them yet: they belong to task 3.2.",
              "This workbook starts with Manual calculation. A number with a line through it is old. Press F9 to work it out again. When you finish, set Formulas > Calculation Options to Automatic."]}
    # Excel uses the calculation setting of the first open file for all files: with the practice file open, SORTBY in the model answer showed #VALUE! (Mark, 25 Dec 2026)
    manual = "Close the practice file before you open this one. If you see an error or numbers with a line through them, set Formulas > Calculation Options to Automatic. If an error stays, click the cell, press F2 and then Enter."
    extra = {"A": ("the headings in A1:C1", S.KINDS), "B": ("the headings in A1:C1", S.TEAM)}
    CODE = ["Sub BoldHeadings()", "'", "' BoldHeadings Macro", "'", "", "'", '    Range("A1:C1").Select', "    Selection.Font.Bold = True", "End Sub"]
    books = {"Suppliers.xlsx": ("March", [["Supplier", "Amount"], ["Northgate Books", 1260], ["Fern Press", 745], ["Harbour Maps", 390], ["Total", "=SUM(B2:B4)"]], 2395), "Bills.xlsx": ("May", [["Bill", "Amount"], ["Water", 210], ["Power", 412]], None)}
    for name, (tab, rows, total) in books.items():
        wb = xlsxwriter.Workbook(str(OUT / name))
        ws, bold = wb.add_worksheet(tab), wb.add_format({"bold": True})
        ws.set_column("A:A", 18)
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if str(v).startswith("="):
                    ws.write_formula(r, c, v, None, total)
                else:
                    ws.write(r, c, v, bold if r == 0 else None)
        wb.close()
        print("wrote", name)

    lessons = {"A": S.lesson2(), "B": S.lesson3()}
    for letter, les in lessons.items():
        tasks = {f'{st["exam"]["project"]}.{st["exam"]["task"]}': st for st in les["steps"] if "exam" in st}
        charts = {n: st for n, st in tasks.items() if any(x["type"] == "expert_chart" for x in st["checks"])}
        pics = dict(zip(charts, chart_pictures([(st["sheet"]["cells"], [x for x in st["solution"] if not re.match(r"[A-Z]+\d+:", x)]) for st in charts.values()])))
        for answer in (False, True):
            path = OUT / f"section-10-exam-{letter.lower()}{'-model-answer' if answer else ''}.xlsx"
            wb = xlsxwriter.Workbook(str(path))
            fm = lambda **k: wb.add_format(k)
            bold, note, wrap, link, day = fm(bold=True), fm(italic=True, font_color="#1F4E79", text_wrap=True, valign="top"), fm(text_wrap=True, valign="top"), fm(font_color="#0563C1", underline=1, valign="top"), fm(num_format="dd/mm/yyyy")
            pct, n0, n2, head, red, yellow = fm(num_format="0%"), fm(num_format="#,##0"), fm(num_format="0.00"), fm(bold=True, bg_color="#DDEBF7"), fm(bg_color="#FFC7CE", font_color="#9C0006"), fm(bg_color="#FFEB9C", font_color="#9C5700")
            info = wb.add_worksheet("Tasks")
            info.set_column("A:A", 8)
            info.set_column("B:B", 130)
            info.set_landscape()
            info.fit_to_pages(1, 0)
            info.write_string("B1", les["title"] + (": model answer" if answer else ""), bold)
            lines = ["Compare this file with your own work. The pivot tables are shown as formulas, and the charts and the slicer are only pictures, so you cannot click them.", *([manual] if letter == "B" else [])] if answer else \
                    ["20 tasks, 1 mark for each task, 50 minutes. Our goal is 14. Each task has its own sheet: click its number. All the data is made up.", *intro[letter]]
            row = 1
            for line in lines:
                info.write_string(row, 1, line, note)
                row += 1
            sheets = {n: wb.add_worksheet(n) for n in tasks}
            for n, st in tasks.items():
                p, k = n.split(".")
                if k == "1":
                    row += 1
                    info.write_string(row, 1, f'Project {p}: {les["exam"]["projects"][int(p) - 1]}', bold)
                    row += 1
                info.write_url(row, 0, f"internal:'{n}'!A1", link, n)
                text = " ".join(x for x in (first[letter].get(n, ""), plain(st["html"]), after[letter].get(n, "")) if x)
                info.write_string(row, 1, plain(st["title"].split(": ", 1)[1]) if answer else text.replace("The pivot table has the sales two times. ", ""), wrap)
                row += 1
            info.write_string(row + 1, 1, "Extra job (no marks)", bold)
            info.write_url(row + 2, 0, "internal:'Extra macro'!A1", link, "Extra")
            info.write_string(row + 2, 1, "Record a macro" if answer else f"Record a macro with the name BoldHeadings. It makes {extra[letter][0]} bold on the sheet Extra macro. Then save the file as an Excel Macro-Enabled Workbook (.xlsm).", wrap)

            def cell(ws, key, v, fmt=None, shown=None):
                """Writes a cell as Excel stores it: a number, a date, a percentage, text or a formula with its answer."""
                v = str(v)
                if v.startswith("="):
                    ws.write_formula(key, v, fmt, shown)
                elif re.fullmatch(r"\d\d?/\d\d?/\d{4}", v):
                    ws.write_datetime(key, datetime.strptime(v, "%d/%m/%Y"), fmt or day)
                elif re.fullmatch(r"\d+%", v):
                    ws.write_number(key, int(v[:-1]) / 100, fmt or pct)
                elif re.fullmatch(r"-?\d+(\.\d+)?", v):
                    ws.write_number(key, float(v), fmt)
                elif v:
                    ws.write_string(key, v, fmt)

            def fill(n, cells, fmt=None, shown=()):
                """The answers of a task: {cell: value}. shown: the results of the formulas, in the same order."""
                shown = list(shown)
                for key, v in cells.items():
                    cell(sheets[n], key, v, fmt, shown.pop(0) if str(v).startswith("=") and shown else None)

            def table(n, at, heads, rows, fmts=None):
                """A small table beside the data: the finished pivot table. A row holds text or (formula, answer)."""
                c0, r0 = "ABCDEFGHIJ".index(at[0]), int(at[1:]) - 1
                for c, h in enumerate(heads):
                    sheets[n].write_string(r0, c0 + c, h, head)
                for r, line in enumerate(rows, 1):
                    for c, v in enumerate(line):
                        fmt = (fmts or {}).get(c)
                        if isinstance(v, tuple):
                            sheets[n].write_formula(r0 + r, c0 + c, v[0], fmt, v[1])
                        elif isinstance(v, str) and re.fullmatch(r"\d\d/\d\d/\d{4}", v):
                            sheets[n].write_datetime(r0 + r, c0 + c, datetime.strptime(v, "%d/%m/%Y"), day)
                        else:
                            sheets[n].write(r0 + r, c0 + c, v, fmt)

            start = {"A": {"2.3": [60, 84, 70], "4.2": [12, 4600 - 3250 / 135, 8]}, "B": {"3.1": [180], "3.2": [385, 595], "4.1": [380], "4.2": [0]}}[letter]   # what the formulas show at first
            done = {"A": {"2.3": [78, 108, 80], "4.2": [12, 10, 8]}, "B": {"3.1": [270], "3.2": [622], "4.1": [380], "4.2": [30]}}[letter]
            for n, st in tasks.items():
                ws = sheets[n]
                ws.set_landscape()
                ws.fit_to_pages(1, 1)
                if "vba" in st:
                    ws.set_column("A:A", 60)
                    for r, line in enumerate(st["solution"] if answer else st["vba"]["start"]):
                        ws.write_string(r, 0, line)
                    continue
                sh = st["sheet"]
                for c, w in sh["widths"].items():
                    ws.set_column(f"{c}:{c}", w / 7)
                known = list((done if answer else start).get(n, []))
                skip = answer and n in {"A": ("3.1",), "B": ("2.2",)}[letter]
                for key, v in sh["cells"].items():
                    if skip or (letter, n, key, answer) == ("B", "3.2", "B3", True):
                        continue
                    if (letter, n, key) == ("A", "4.2", "E3") and answer:
                        v = "=(B3-C3)/D3"
                    if (letter, n, key) == ("B", "4.2", "B6") and answer:
                        v = "=SUM(B2:B5)"
                    if (letter, n, key) == ("B", "3.2", "B3"):
                        v = "=[1]May!$B$3"
                    cell(ws, key, v, bold if key in sh["bold"] else n2 if (letter, n) == ("A", "4.2") and key[0] == "E" else None, known.pop(0) if v.startswith("=") else None)
                if n in pics and answer:
                    at = "F1" if (letter, n) == ("B", "5.4") else "E1"
                    ws.insert_image(at, f"chart{letter}{n}.png", {"image_data": BytesIO(pics[n][0]), "x_scale": 0.5, "y_scale": 0.5, "description": "Picture of the finished chart. " + pics[n][1]})

            if letter == "A":
                for name, rows in (("Bridge", [["Crime", 42], ["Travel", 18], ["Children", 55]]), ("Market", [["Travel", 24], ["Cooking", 31], ["Crime", 29]])):
                    ws = wb.add_worksheet(name)
                    ws.write_row("A1", ["Kind", "Copies"], bold)
                    for r, x in enumerate(rows, 1):
                        ws.write_row(r, 0, x)
                rule = lambda n_, style: {"type": "cell", "criteria": "<", "value": n_, "format": style}
                for limit, style in ((5, red), (10, yellow)) if answer else ((10, yellow), (5, red)):   # the first rule is at the top of the list
                    sheets["1.4"].conditional_format("B2:B7", rule(limit, style))
            else:
                if not answer:
                    wb.set_calc_mode("manual")   # task 3.1: the income is old, and the answers in the file stay as they are
            if answer and letter == "A":
                fill("1.1", {f"A{r}": v for r, v in enumerate(range(210, 281, 10), 2)})
                fill("1.2", {f"B{r}": f"{a[0]}. {a.split()[1]}" for r, a in enumerate(S.AUTHORS, 2)})
                fill("1.3", {"A2": 4, "A3": 11, "A4": 27, "A5": 103}, fm(num_format='"Box "000'))
                fill("1.3", {"B2": 18, "B3": 0, "B4": 6, "B5": 0}, fm(num_format='0;-0;"Sold out"'))
                fill("2.1", {"B3": "=[1]March!$B$5", "B4": "=B2-B3"}, None, [2395, 1785])
                for (box, title, pw) in (("B2:B4", "Bridge", "bridge1"), ("C2:C4", "Market", "market1")):
                    sheets["2.2"].unprotect_range(box, title, pw)
                sheets["2.2"].protect("owner1")
                fill("2.3", {"B2": 26, "B3": 18, "B4": 40})
                table("2.4", "A1", ["", "Copies"], [["Crime", 71], ["Travel", 42], ["Children", 55], ["Cooking", 31]])
                for r, x in enumerate([["Order", "Customer", "Copies"], [3101, "Ivy Marsh", 2], [3102, "Omar Said", 1], [3103, "Ivy Marsh", 4], [3104, "Lena Fox", 1]]):
                    sheets["3.1"].write_row(r, 0, x, bold if r == 0 else None)
                sheets["3.2"].data_validation("B2:B5", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 20})
                sheets["3.3"].write_dynamic_array_formula("E2:E4", tasks["3.3"]["solution"][0].split(": ", 1)[1], None, "The Salt Road")
                sheets["3.3"].write_column("E3", ["Paper Moons", "Hollow Lane"])
                fill("3.4", {f"D{r}": f"=WORKDAY(B{r},C{r},$F$2:$F$3)" for r in (2, 3, 4)}, day, [46483, 46483, 46489])
                fill("4.1", {"B4": "=PMT(B2/12,B3*12,-B1)", "B5": "=B4*B3*12-B1"}, n2, [S.PAY, S.PAY * 36 - 9600])
                sheets["4.4"].write_row("N1", ["Spent", "Customers"], bold)
                for r, (t, f, v) in enumerate((("Up to 5", '=COUNTIF(A2:A21,"<=5")', 2), *[(f"{a} to {a + 5}", f'=COUNTIFS(A2:A21,">{a}",A2:A21,"<={a + 5}")', v) for a, v in ((5, 6), (10, 6), (15, 3), (20, 1))], ("Over 25", '=COUNTIF(A2:A21,">25")', 2)), 1):
                    sheets["4.4"].write_string(r, 13, t)
                    sheets["4.4"].write_formula(r, 14, f, None, v)
                q = lambda a, b: f"=SUMIFS(D2:D13,A2:A13,\">=\"&DATE(2026,{a},1),A2:A13,\"<\"&DATE(2026,{b},1))"
                table("5.1", "F1", ["Row Labels", "Sum of Sales"], [["Qtr1", (q(1, 4), 640)], ["Qtr2", (q(4, 7), 660)], ["Grand Total", ("=SUM(D2:D13)", 1300)]], {1: n0})
                kinds = ["Children", "Crime", "Travel"]
                table("5.2", "F1", ["Row Labels", "Sum of Sales", "Share"], [*[[k, (f'=SUMIFS(D$2:D$13,C$2:C$13,F{r})', S.total(kind=k)), (f"=G{r}/G$5", S.total(kind=k) / 1300)] for r, k in enumerate(kinds, 2)], ["Grand Total", ("=SUM(G2:G4)", 1300), ("=SUM(H2:H4)", 1)]], {1: n0, 2: fm(num_format="0.00%")})
                table("5.3", "F1", ["Row Labels", "Sum of Sales"], [*[[k, (f'=SUMIFS(D$2:D$13,C$2:C$13,F{r},B$2:B$13,"Market Sq")', S.total(kind=k, shop="Market Sq"))] for r, k in enumerate(kinds, 2)], ["Grand Total", ("=SUM(G2:G4)", 640)]], {1: n0})
                sheets["5.3"].write_string("I1", "Shop", fm(bold=True, bottom=2, bottom_color="#5B87AD"))
                sheets["5.3"].write_string("I2", "Bridge St", fm(border=1, border_color="#BFBFBF"))
                sheets["5.3"].write_string("I3", "Market Sq", fm(border=1, border_color="#5B87AD", bg_color="#BDD7EE", bold=True))
                for n in ("5.1", "5.2", "5.3"):
                    sheets[n].set_column("E:E", 4)
                    sheets[n].set_column("F:I", 14)
                sheets["2.4"].set_column("A:A", 14)
            if answer and letter == "B":
                fill("1.1", {f"B{r}": v for r, v in enumerate((4817, 2093, 7360, 1548, 9126, 5574), 2)})
                sheets["1.1"].write_string("D2", "Your codes are different. They must be whole numbers from 1000 to 9999, with no formula.")
                fill("1.2", {f"B{r}": g.lower().replace(" ", ".") + "@guest.example" for r, g in enumerate(S.GUESTS, 2)})
                fill("1.3", {"B2": 46.5, "B3": -20, "B4": 0, "B5": 118}, fm(num_format='$0.00;-$0.00;"Paid"'))
                sheets["1.4"].conditional_format("A2:D7", {"type": "formula", "criteria": '=AND($C2=$B2,$D2="No")', "format": red})
                fill("2.1", {f"A{r}": f"{d:02}/01/2027" for r, d in enumerate((4, 5, 6, 7, 8, 11, 12, 13), 2)})
                r = 2
                ws = sheets["2.2"]
                ws.write_row("A1", S.NIGHTS[0], bold)
                for land in ("Japan", "Norway", "Spain"):
                    mine = [x for x in S.NIGHTS[1:] if x[0] == land]
                    for x in mine:
                        ws.write_row(r - 1, 0, x)
                        ws.set_row(r - 1, None, None, {"level": 2})
                        r += 1
                    ws.write_string(r - 1, 0, f"{land} Total", bold)
                    ws.write_formula(r - 1, 2, f"=SUBTOTAL(9,C{r - len(mine)}:C{r - 1})", bold, sum(x[2] for x in mine))
                    ws.set_row(r - 1, None, None, {"level": 1})
                    r += 1
                ws.write_string(r - 1, 0, "Grand Total", bold)
                ws.write_formula(r - 1, 2, f"=SUBTOTAL(9,C2:C{r - 1})", bold, 27)
                sheets["2.3"].data_validation("B2:B5", {"validate": "list", "source": ["Dorm", "Twin", "Family"]})
                fill("2.3", {"B3": "Twin"})
                fill("2.4", {f"D{k}": f"=_xlfn.LET(_xlpm.total,B{k}*C{k},IF(B{k}>=7,_xlpm.total*0.9,_xlpm.total))" for k in range(2, 6)}, None, [72, 172.8, 150, 189])
                fill("3.1", {"B1": 15})
                fill("3.2", {"B3": 412})
                sheets["3.3"].write_dynamic_array_formula("E2:E6", "=SORTBY(A2:A6,C2:C6,-1)", None, "Bo")
                sheets["3.3"].write_column("E3", ["Dee", "Ada", "Eli", "Cy"])
                fill("3.4", dict(x.split(": ", 1) for x in tasks["3.4"]["solution"]), None, ["Yes", "No", "No", "Yes"])
                table("4.1", "D1", ["Scenario Summary", "Current values", "Winter", "Summer"], [["Beds a night (B1)", 40, 28, 56], ["Price (B2)", 25, 21, 29], ["Money left (B4)", ("=E2*E3-$B$3", 380), ("=F2*F3-$B$3", -32), ("=G2*G3-$B$3", 1004)]], {1: n0, 2: n0, 3: n0})
                sheets["4.1"].set_column("D:G", 18)
                kinds, f = ["Dorm", "Family", "Twin"], lambda c, r_: f"SUMIFS({c}$2:{c}$11,A$2:A$11,F{r_})"
                table("4.3", "F1", ["Row Labels", "Sum of Paid", "Sum of Profit"], [*[[k, ("=" + f("C", r_), S.paid(k)), (f"={f('C', r_)}-{f('D', r_)}", S.paid(k) - S.paid(k, k=3))] for r_, k in enumerate(kinds, 2)], ["Grand Total", ("=SUM(G2:G4)", S.paid()), ("=SUM(H2:H4)", S.paid() - S.paid(k=3))]], {1: n0, 2: n0})
                table("4.4", "F1", ["Row Labels", "Sum of Paid"], [*[[f"{a}-{a + 9}", (f'=SUMIFS(C$2:C$11,B$2:B$11,">={a}",B$2:B$11,"<={a + 9}")', S.paid(ages=(a, a + 9)))] for a in (18, 28, 38, 48)], ["Grand Total", ("=SUM(G2:G5)", S.paid())]], {1: n0})
                table("5.1", "F1", ["Room type", "Age", "Paid", "Costs"], [x for x in S.PAID[1:] if x[0] == "Twin"])
                sheets["5.1"].write_string("F6", "The 3 rows behind 410. Excel puts them on a new sheet.")
                for n in ("4.3", "4.4", "5.1"):
                    sheets[n].set_column("E:E", 4)
                    sheets[n].set_column("F:I", 14)
                fill("5.3", {"B7": "=B5/B2"}, pct, [0.2])
            ex = wb.add_worksheet("Extra macro")
            ex.set_column("A:C", 14)
            for r, x in enumerate(extra[letter][1]):
                ex.write_row(r, 0, x, bold if answer and r == 0 else None)
            if answer:
                ex.set_column("E:E", 44)
                ex.write_string("E1", "The code that Excel records", bold)
                ex.write_column("E2", CODE)
            wb.close()
            if (letter, answer) == ("A", True):
                add_link(path, "Suppliers.xlsx", "March", {"B5": 2395})
            if (letter, answer) == ("B", False):
                add_link(path, "Bills.xlsx", "May", {"B3": 385})
            if (letter, answer) == ("B", True):
                add_scenarios(path, "4.1", "B4", [("Winter", {"B1": 28, "B2": 21}), ("Summer", {"B1": 56, "B2": 29})])
            print("wrote", path)


def m_code():
    """The Power Query (M) code of the finished queries, in the words that Excel's own buttons write. Two lists of (query name, lines): the lessons and the project. scripts/test_power_query_code.js checks that Excel can read it."""
    def table(name, types):
        return [f'    Source = Excel.CurrentWorkbook(){{[Name="{name}"]}}[Content],', '    #"Changed Type" = Table.TransformColumnTypes(Source,{' + ", ".join(f'{{"{c}", {"type text" if t == "text" else "Int64.Type"}}}' for c, t in types) + "})"]

    def let(steps, last):
        return ["let", *steps[:-1], steps[-1], "in", f"    {last}"]

    def tidy(name, types, col, key, blank=True, rename=None):
        st, prev = table(name, types), '#"Changed Type"'
        st[-1] += ","
        if blank:
            st.append(f'    #"Removed Blank Rows" = Table.SelectRows({prev}, each not List.IsEmpty(List.RemoveMatchingItems(Record.FieldValues(_), {{"", null}}))),')
            prev = '#"Removed Blank Rows"'
        st += [f'    #"Trimmed Text" = Table.TransformColumns({prev},{{{{"{col}", Text.Trim, type text}}}}),', f'    #"Capitalized Each Word" = Table.TransformColumns(#"Trimmed Text",{{{{"{col}", Text.Proper, type text}}}}),',
               f'    #"Removed Duplicates" = Table.Distinct(#"Capitalized Each Word", {{"{key}"}})']
        if rename:
            st[-1] += ","
            st.append(f'    #"Renamed Columns" = Table.RenameColumns(#"Removed Duplicates",{{{{"{col}", "{rename}"}}}})')
        return let(st, '#"Renamed Columns"' if rename else '#"Removed Duplicates"')

    def paid(first, second, on, cols, new, n):
        names = ", ".join(f'"{c}"' for c in cols)
        return let([f'    Source = Table.NestedJoin({first}, {{"{on}"}}, {second}, {{"{on}"}}, "{second}", JoinKind.LeftOuter),', f'    #"Expanded {second}" = Table.ExpandTableColumn(Source, "{second}", {{{names}}}, {{{names}}}),',
                    f'    #"Added Custom" = Table.AddColumn(#"Expanded {second}", "{new}", each [{n}] * [Price]),', f'    #"Changed Type" = Table.TransformColumnTypes(#"Added Custom",{{{{"{new}", Int64.Type}}}})'], '#"Changed Type"')

    def rows_(name, keep, heads, names):
        st = table(name, [(keep, "text"), *[(h, "n") for h in heads]])
        st[-1] += ","
        return let([*st, f'    #"Unpivoted Other Columns" = Table.UnpivotOtherColumns(#"Changed Type", {{"{keep}"}}, "Attribute", "Value"),', f'    #"Renamed Columns" = Table.RenameColumns(#"Unpivoted Other Columns",{{{{"Attribute", "{names[0]}"}}, {{"Value", "{names[1]}"}}}})'], '#"Renamed Columns"')

    anti = lambda a, b, on: let([f'    Source = Table.NestedJoin({a}, {{"{on}"}}, {b}, {{"{on}"}}, "{b}", JoinKind.LeftAnti)'], "Source")
    both = lambda a, b: let([f"    Source = Table.Combine({{{a}, {b}}})"], "Source")
    text = lambda *c: [(x, "text") for x in c]
    lessons = [("Prices", let(table("PriceList", [("Product", "text"), ("Price", "n")]), '#"Changed Type"')),
               ("North", tidy("NorthList", [*text("Order", "Product"), ("Packs", "n")], "Product", "Order")), ("South", tidy("SouthList", [("Order", "text"), ("Packs", "n"), ("Item", "text")], "Item", "Order", blank=False, rename="Product")),
               ("AllSales", both("North", "South")), ("NoPrice", anti("AllSales", "Prices", "Product")), ("SalesPaid", paid("AllSales", "Prices", "Product", ["Price"], "Paid", "Packs")), ("MonthRows", rows_("MonthlyList", "Shop", ["Jan", "Feb", "Mar"], ("Month", "Sales"))),
               ("Stall", ["// A short way to join the files. Change the folder in the first step to your own folder.", *let(['    Source = Folder.Files("C:\\Weeks"),', '    #"Opened Files" = Table.AddColumn(Source, "Data", each Table.PromoteHeaders(Csv.Document([Content], [Delimiter=",", Encoding=65001]))),',
                          '    #"Kept Columns" = Table.SelectColumns(#"Opened Files",{"Name", "Data"}),', '    #"Expanded Data" = Table.ExpandTableColumn(#"Kept Columns", "Data", {"Day", "Product", "Packs"}),', '    #"Changed Type" = Table.TransformColumnTypes(#"Expanded Data",{{"Packs", Int64.Type}})'], '#"Changed Type"')])]
    project = [("LakesideClean", tidy("LakesideList", [*text("Booking", "Film", "Day"), ("Tickets", "n")], "Film", "Booking")), ("OldTownClean", tidy("OldTownList", [*text("Booking", "Day", "Film"), ("Tickets", "n")], "Film", "Booking")),
               ("AllBookings", both("LakesideClean", "OldTownClean")), ("Films", let(table("FilmList", [*text("Film", "Kind"), ("Price", "n")]), '#"Changed Type"')), ("NoPrice", anti("AllBookings", "Films", "Film")),
               ("Takings", paid("AllBookings", "Films", "Film", ["Kind", "Price"], "Takings", "Tickets")), ("TargetRows", rows_("TargetList", "Cinema", ["Thu", "Fri", "Sat"], ("Day", "Target")))]
    return lessons, project


def section_11():
    """Section 11 (Power Query). Two sets: the lessons (Bramble Stitch Yarn Shop) and the project (Velvet Curtain Cinemas). The lists are Excel tables with names such as NorthList, so that a query can be called North.
    A script cannot make queries, so the model answer has the finished tables, pictures of the steps and the code as text."""
    import io
    import zipfile
    from openpyxl.drawing.image import Image
    from playwright.sync_api import sync_playwright
    import make_excel_expert_section11 as S

    def book(name, sheets, notes=(), pictures=(), look="TableStyleMedium2"):
        """sheets: (sheet name, table name or None, headings, rows). A row of None is an empty row."""
        wb = Workbook()
        wb.remove(wb.active)
        for title, lines in notes:
            ws = wb.create_sheet(title)
            ws.column_dimensions["A"].width = 130
            for r, line in enumerate(lines, 1):
                ws.cell(row=r, column=1, value=line).alignment = Alignment(wrap_text=True, vertical="top")
            ws["A1"].font = BOLD
        for title, tab, head, data in sheets:
            ws = wb.create_sheet(title)
            ws.append(head)
            for r, row in enumerate(data, 2):
                for c, v in enumerate(row or (), 1):
                    ws.cell(row=r, column=c, value=v)
            for k in range(len(head)):
                L = "ABCDEFG"[k]
                ws.column_dimensions[L].width = max(11, *(len(str(row[k])) + 3 for row in data if row))
            if tab:
                t = Table(displayName=tab, ref=f"A1:{'ABCDEFG'[len(head) - 1]}{len(data) + 1}")
                t.tableStyleInfo = TableStyleInfo(name=look, showRowStripes=True)
                ws.add_table(t)
        if pictures:
            ws = wb.create_sheet("Pictures")
            ws.column_dimensions["A"].width = 60
            for k, (title, png) in enumerate(pictures):
                ws.cell(row=1 + k * 20, column=1, value=title).font = BOLD
                im = Image(io.BytesIO(png))
                im.width, im.height = 460, 345
                ws.add_image(im, f"A{2 + k * 20}")
        wb.active = 0
        wb.save(OUT / name)
        print("wrote", name)

    listed = lambda data: (list(data[0]), [list(r.values()) for r in data])
    book("BrambleStitch.xlsx", [("Price list", "PriceList", ["Product", "Price"], S.PRICES), ("North list", "NorthList", S.NORTH_HEAD, S.NORTH), ("South list", "SouthList", S.SOUTH_HEAD, S.SOUTH), ("Monthly sales", "MonthlyList", ["Shop", *S.MONTHS], S.MONTHLY)])
    with zipfile.ZipFile(OUT / "BrambleWeeks.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in S.WEEKS.items():
            info = zipfile.ZipInfo(f"{'Next week' if name == 'Week3' else 'Weeks'}/{name}.csv", (2026, 12, 25, 12, 0, 0))
            info.external_attr = 0o644 << 16
            z.writestr(info, "\r\n".join(",".join(map(str, r)) for r in [S.WEEK_HEAD, *data]) + "\r\n")
    print("wrote BrambleWeeks.zip")

    steps = ["Project: Velvet Curtain Cinemas", "Velvet Curtain has two cinemas. Every week they send lists of bookings that are not clean. Clean the lists, join them and work out the takings. All the data is made up.",
             "You need Excel with Power Query on a computer. The full steps are in the lesson on the website.",
             "1. LakesideClean: remove blank rows, trim Film, capitalize each word in Film, keep each Booking once. Load it as a connection only.", "2. OldTownClean: the same steps for the sheet Old Town.", "3. AllBookings: append the two queries as a new query.",
             "4. Films: a query from the sheet Films. NoPrice: find the film that is not in the list (merge with Left Anti).", f"5. Add {S.BAKERY[0]}, {S.BAKERY[1]}, {S.BAKERY[2]} to the sheet Films and refresh. Takings: merge AllBookings and Films (Left Outer), and bring Kind and Price.",
             "6. Add the custom column Takings: [Tickets] * [Price].", "7. TargetRows: unpivot the sheet Targets into Cinema, Day and Target.", "8. Paste the rows of New bookings under the list on Old Town, and refresh.", f"9. Add the column Sun to Targets ({S.SUNDAY[0]} and {S.SUNDAY[1]}), and refresh."]
    book("VelvetCurtain.xlsx", [("Lakeside", "LakesideList", S.LAKE_HEAD, S.LAKESIDE), ("Old Town", "OldTownList", S.TOWN_HEAD, S.OLD_TOWN), ("Films", "FilmList", S.FILM_HEAD, S.FILMS), ("Targets", "TargetList", ["Cinema", *S.DAYS], S.TARGETS), ("New bookings", None, S.TOWN_HEAD, S.NEW_BOOKINGS)], notes=[("Task", steps)])

    t = S.total
    done = ["Model answer: compare it with your own work.", "The tables show the result after part 9. This file has no queries: their code is in section-11-project-code.txt. The sheet Pictures shows the main ideas.",
            f"Part 1: {len(S.lake)} rows. Part 2: {len(S.town())} rows.", f"Part 3: {len(S.BOOKINGS)} rows and {t(S.BOOKINGS, 'Tickets')} tickets.", f"Part 4: {S.MISSING[0]['Film']}, {len(S.MISSING)} rows. After part 5, NoPrice has 0 rows.", f"Part 5: {len(S.BOOKINGS)} of {len(S.BOOKINGS)} rows match.",
            f"Part 6: {t(S.TAKINGS, 'Takings')} in total, and {S.COMEDY} for Comedy.", f"Part 7: {len(S.TARGET_ROWS)} rows, {t(S.TARGET_ROWS, 'Target')} in total.", f"Part 8: {len(S.BOOKINGS2)} rows, {t(S.BOOKINGS2, 'Tickets')} tickets, takings {t(S.TAKINGS2, 'Takings')}.", f"Part 9: {len(S.TARGET_ROWS2)} rows, {t(S.TARGET_ROWS2, 'Target')} in total."]
    folder, shots = OUT.parent.parent / "images" / "excel-expert", []
    with sync_playwright() as p:
        chrome = Path("/usr/bin/google-chrome")
        b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 660, "height": 500}, device_scale_factor=1.5)
        for title, name in (("Parts 1 and 2: Trim and Capitalize Each Word", "trim-and-capitals"), ("Parts 1 and 2: Applied Steps", "applied-steps-list"), ("Part 3: Append", "append-puts-rows-under"), ("Parts 4 and 5: Left Outer or Left Anti", "left-outer-or-left-anti"), ("Part 7: Unpivot Other Columns", "unpivot-other-columns"), ("Parts 8 and 9: Refresh", "refresh-runs-the-steps")):
            pg.set_content("<style>body{margin:0}svg{display:block}</style>" + (folder / f"{name}.svg").read_text(encoding="utf-8"))
            shots.append((title, pg.locator("svg").screenshot()))
        b.close()
    book("section-11-model-answer.xlsx", [(n, n, *listed(d)) for n, d in (("LakesideClean", S.lake), ("OldTownClean", S.town(S.NEW_BOOKINGS)), ("AllBookings", S.BOOKINGS2), ("Takings", S.TAKINGS2), ("TargetRows", S.TARGET_ROWS2))], notes=[("Results", done)], pictures=shots, look="TableStyleMedium7")

    for name, title, queries in zip(("section-11-lesson-code.txt", "section-11-project-code.txt"), ("Bramble Stitch Yarn Shop: the queries of lessons 1 to 6", "Velvet Curtain Cinemas: the finished queries"), m_code()):
        out = [f"// {title}", "// To see this code in Excel: open the editor and click Home > Advanced Editor. Make one query for each part, with the name in the line that starts with Query.", "// ComputeLounge, Excel Expert, Section 11 (computelounge.com)", ""]
        for qname, lines in queries:
            out += [f"// Query: {qname}", *lines, "", ""]
        (OUT / name).write_text("\r\n".join(out).rstrip() + "\r\n", encoding="ascii", newline="")
        print("wrote", name)


def section_12():
    """Section 12 (Power Pivot and Python). Two sets: the lessons (Juniper Soap Works) and the project (Thistledown Ferries). The tables have the names that the lessons use: Orders, Products, Shops; Bookings, Lines, Fares.
    A script cannot make a Data Model, so the model answer has the finished pivot tables as numbers, pictures of the steps and the code as text."""
    import io
    from openpyxl.drawing.image import Image
    from playwright.sync_api import sync_playwright
    import make_excel_expert_section12 as S

    def put(wb, title, tab, head, data, look="TableStyleMedium2", formats=()):
        ws = wb.create_sheet(title)
        for r, row in enumerate([head, *data], 1):
            for c, v in enumerate(row, 1):
                cell = ws.cell(row=r, column=c, value=v)
                if r > 1 and c <= len(formats) and formats[c - 1]:
                    cell.number_format = formats[c - 1]
        for k in range(len(head)):
            ws.column_dimensions["ABCDEFG"[k]].width = max(11, *(len(str(row[k])) + 4 for row in [head, *data]))
        if tab:
            t = Table(displayName=tab, ref=f"A1:{'ABCDEFG'[len(head) - 1]}{len(data) + 1}")
            t.tableStyleInfo = TableStyleInfo(name=look, showRowStripes=True)
            ws.add_table(t)

    def words(wb, title, lines):
        ws = wb.create_sheet(title)
        ws.column_dimensions["A"].width = 130
        for r, line in enumerate(lines, 1):
            ws.cell(row=r, column=1, value=line).alignment = Alignment(wrap_text=True, vertical="top")
        ws["A1"].font = BOLD

    def new():
        wb = Workbook()
        wb.remove(wb.active)
        return wb

    def save(wb, name):
        wb.active = 0
        wb.save(OUT / name)
        print("wrote", name)

    wb = new()
    put(wb, "Orders", "Orders", S.ORDER_HEAD, S.ORDERS)
    put(wb, "Products", "Products", S.PRODUCT_HEAD, S.PRODUCTS)
    put(wb, "Shops", "Shops", S.SHOP_HEAD, S.SHOPS)
    save(wb, "JuniperSoap.xlsx")

    wb = new()
    words(wb, "Task", ["Project: Thistledown Ferries", "Thistledown Ferries takes clubs to small islands. The bookings, the lines and the fares are in three separate tables. Join them and find out which line earns the most. All the data is made up.",
                       "You need Excel for Windows with Power Pivot. The full steps are in the lesson on the website.",
                       "1. Add Bookings, Lines and Fares to the Data Model. Link LineID and FareID. Make a pivot table: Line in Rows, Seats in Values.", "2. Find the bookings with no line: which LineID is missing?",
                       f"3. Add {', '.join(S.OTTER)} to the sheet Lines and refresh. Show the seats of each coast.", "4. Add the calculated column Cost to Bookings: seats times price. Make the measure Takings.", "5. Make the measures Clubs (count each club once) and Takings per Club.",
                       "6. Make the measure Adult Takings: only the fare Adult.", "7. Make the measure Line Share: one line divided by all lines, as a percentage.", "8. Paste the rows of New bookings under the table on the sheet Bookings, and refresh.", "9. Optional, with Python in Excel: add up all the seats, and the seats of each club."])
    put(wb, "Bookings", "Bookings", S.BOOK_HEAD, S.BOOKINGS)
    put(wb, "Lines", "Lines", S.LINE_HEAD, S.LINES)
    put(wb, "Fares", "Fares", S.FARE_HEAD, S.FARES)
    put(wb, "New bookings", None, S.BOOK_HEAD, S.NEW_BOOKINGS)
    save(wb, "ThistledownFerries.xlsx")

    folder, shots = OUT.parent.parent / "images" / "excel-expert", []
    with sync_playwright() as p:
        chrome = Path("/usr/bin/google-chrome")
        b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 660, "height": 500}, device_scale_factor=1.5)
        for title, name in (("Part 1: a relationship", "a-line-between-two-tables"), ("Part 2: why is there a (blank) row?", "why-is-there-a-blank-row"), ("Part 4: RELATED", "related-brings-the-price"), ("Part 5: DISTINCTCOUNT", "count-each-customer-once"), ("Part 6: CALCULATE", "the-parts-of-calculate"), ("Part 7: a share of the total", "a-share-of-the-total")):
            pg.set_content("<style>body{margin:0}svg{display:block}</style>" + (folder / f"{name}.svg").read_text(encoding="utf-8"))
            shots.append((title, pg.locator("svg").screenshot()))
        b.close()
    t, u = S.P1["Grand Total"], S.P2["Grand Total"]
    wb = new()
    words(wb, "Results", ["Model answer: compare it with your own work.", "This file has no Data Model. It shows the finished numbers. The code is in section-12-project-code.txt, and the sheet Pictures shows the main ideas from the lessons.",
                          f"Part 1: Seal Line {S.P1['Seal Line'][0]} seats, {t[0]} in total.", f"Part 2: (blank) has {S.by(S.TRIPS0, 'Line', S.seats)['(blank)']} seats. The missing LineID is L4.", f"Part 3: South has {S.by(S.TRIPS, 'Coast', S.seats)['South']} seats.", f"Part 4: takings {t[1]}, Seal Line {S.P1['Seal Line'][1]}.",
                          f"Part 5: {t[2]} clubs, {t[3]:g} for each club. Otter Line: {S.P1['Otter Line'][3]:g}.", f"Part 6: Adult Takings {t[4]}, Seal Line {S.P1['Seal Line'][4]}.", f"Part 7: Seal Line {S.P1['Seal Line'][5]:.0%}, Otter Line {S.P1['Otter Line'][5]:.0%}.",
                          f"Part 8: {u[0]} seats, takings {u[1]}, {u[2]} clubs, {u[3]:g} for each club.", f"Part 9: {u[0]} seats. Drum Circle has {S.CLUB_SEATS['Drum Circle']}."])
    head = ["Line", "Seats", "Takings", "Clubs", "Takings per Club", "Adult Takings", "Line Share"]
    for title, data in (("After part 7", S.P1), ("After part 8", S.P2)):
        put(wb, title, None, head, [[k, *v] for k, v in data.items()], formats=(None, "0", "0", "0", "0.00", "0", "0%"))
        for c in [*wb[title][1], *wb[title][wb[title].max_row]]:
            c.font = BOLD
    put(wb, "All bookings", "AllBookings", ["Booking", "Club", "Line", "Coast", "Fare", "Seats", "Cost"], [[r[k] for k in ("Booking", "Club", "Line", "Coast", "Fare", "Seats", "Cost")] for r in S.TRIPS2], look="TableStyleMedium7")
    put(wb, "Python", None, ["Club", "Seats"], [[k, S.CLUB_SEATS[k]] for k in sorted(S.CLUB_SEATS)])
    ws = wb.create_sheet("Pictures")
    ws.column_dimensions["A"].width = 60
    for k, (title, png) in enumerate(shots):
        ws.cell(row=1 + k * 20, column=1, value=title).font = BOLD
        im = Image(io.BytesIO(png))
        im.width, im.height = 460, 345
        ws.add_image(im, f"A{2 + k * 20}")
    save(wb, "section-12-model-answer.xlsx")

    for name, title, dax, py in (("section-12-lesson-code.txt", "Juniper Soap Works: the code of lessons 3 to 5", S.DAX, S.PY), ("section-12-project-code.txt", "Thistledown Ferries: the finished code", S.DAX2, S.PY2)):
        out = [title, "ComputeLounge, Excel Expert, Section 12 (computelounge.com)", "", "DAX", "Calculated column: Power Pivot > Manage, under Add Column. Measure: Power Pivot > Measures > New Measure.", ""]
        for n, line in dax:
            out += [n, line, ""]
        out += ["PYTHON", "Formulas > Insert Python. Paste the lines of one cell and press Ctrl+Enter. Put the cells on a sheet after all the others.", ""]
        for n, lines in py:
            out += [n, *lines, ""]
        (OUT / name).write_text("\r\n".join(out).rstrip() + "\r\n", encoding="ascii", newline="")
        print("wrote", name)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]:
        globals()[f"section_{n}"]()
