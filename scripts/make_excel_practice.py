"""Writes the Excel Basic practice files and model answers into files/excel-course/ (one pair per section).
Run: python3 scripts/make_excel_practice.py   (needs openpyxl: pip install openpyxl)
Each practice file has the same task as the section project, so learners can try it in Excel itself."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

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


def section_5():
    steps = ["Invoice: what to do",
             "1. Type the formulas: D7 =SUM(D3:D6), D8 =D7*B8, D9 =D7+D8.",
             "2. Select A1 to D1 and click Home > Merge & Center.",
             "   Make the title bold and pick size 14 in the Font Size box.",
             "3. Select A2 to D2. Press Ctrl + B and pick a light Fill Color.",
             "4. Click A3 and click Home > Wrap Text.",
             "5. Select B3 to B6, hold Ctrl and select D3 to D9 as well.",
             "   Press Ctrl + Shift + $ for Currency (Mac: Control + Shift + $).",
             "6. Click B8 and click % (Percent Style). It shows 10%.",
             "7. Select A2 to D6 and pick All Borders from the Borders button.",
             "8. You should see $23.00, $2.30 and $25.30 in D7 to D9.",
             "9. Press Ctrl + P to see the print preview: borders print, gridlines do not.",
             "10. Save your work: Ctrl + S (Mac: Command + S)."]
    items = [("Paintbrushes, set of 10", 4.5, 2), ("Glue", 1.25, 4), ("Card", 0.6, 10), ("Scissors", 3, 1)]
    money = '"$"#,##0.00'
    thin = Side(style="thin", color="000000")
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        ws["A1"] = "Invoice"
        for c, head in zip("ABCD", ("Item", "Price", "Qty", "Total")):
            ws[f"{c}2"] = head
        for r, (name, price, qty) in enumerate(items, 3):
            ws.cell(row=r, column=1, value=name)
            ws.cell(row=r, column=2, value=price)
            ws.cell(row=r, column=3, value=qty)
            ws[f"D{r}"] = f"=B{r}*C{r}"
        ws["A7"], ws["A8"], ws["B8"], ws["A9"] = "Subtotal", "Tax rate", 0.1, "Total to pay"
        if answer:
            ws["D7"], ws["D8"], ws["D9"] = "=SUM(D3:D6)", "=D7*B8", "=D7+D8"
            ws.merge_cells("A1:D1")
            ws["A1"].font = Font(bold=True, size=14)
            ws["A1"].alignment = Alignment(horizontal="center")
            for c in "ABCD":
                ws[f"{c}2"].font = BOLD
                ws[f"{c}2"].fill = PatternFill("solid", fgColor="E2EFDA")
            ws["A3"].alignment = Alignment(wrap_text=True)
            for r in range(3, 7):
                ws[f"B{r}"].number_format = money
            for r in range(3, 10):
                ws[f"D{r}"].number_format = money
            ws["B8"].number_format = "0%"
            for r in range(2, 7):
                for c in "ABCD":
                    ws[f"{c}{r}"].border = Border(left=thin, right=thin, top=thin, bottom=thin)
            ws["F1"] = "Model answer: compare it with your own work."
            ws["F1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["D"].width = 11
        ws.column_dimensions["F"].width = 75
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-5-model-answer.xlsx" if answer else "section-5-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_6():
    """Film collection: sort by year, keep Coco's yellow row with it, filter to DVD. The steps go in column F, after an empty column E,
    so Excel does not count them as part of the table. Run only this one: python3 -c "import make_excel_practice as m; m.section_6()" in scripts/."""
    steps = ["Film collection: what to do",
             "1. Click a year, such as B2. Click Data > Sort & Filter > Sort A to Z.",
             "   The films now go from 1990 to 2017. Coco is still yellow.",
             "2. Press Ctrl + Z, then sort again with Data > Sort:",
             "   Sort by Year, Order Smallest to Largest, My data has headers ticked.",
             "3. Click Data > Filter (Ctrl + Shift + L; Mac: Command + Shift + F).",
             "4. Click the arrow in C1 (Format). Untick (Select All), tick DVD, click OK.",
             "5. The bar at the bottom of Excel says 4 of 8 records found.",
             "   The row numbers are blue and skip the hidden rows.",
             "6. Try a Number Filter on My rating: Greater Than Or Equal To 9.",
             "   Then click Data > Clear to show every row again.",
             "7. Save your work: Ctrl + S (Mac: Command + S)."]
    films = [("Toy Story", 1995, "DVD", 8), ("Paddington", 2014, "Blu-ray", 9), ("Home Alone", 1990, "DVD", 7), ("Frozen", 2013, "Streaming", 8),
             ("Finding Nemo", 2003, "DVD", 9), ("Matilda", 1996, "Streaming", 6), ("Coco", 2017, "Blu-ray", 10), ("The Lion King", 1994, "DVD", 9)]
    yellow = PatternFill("solid", fgColor="FFF2CC")
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for c, head in zip("ABCD", ("Title", "Year", "Format", "My rating")):
            ws[f"{c}1"] = head
            ws[f"{c}1"].font = BOLD
        rows = sorted(films, key=lambda f: f[1]) if answer else films
        for r, film in enumerate(rows, 2):
            for c, v in enumerate(film, 1):
                ws.cell(row=r, column=c, value=v)
                if film[0] == "Coco":
                    ws.cell(row=r, column=c).fill = yellow
        if answer:
            ws.auto_filter.ref = "A1:D9"
            ws.auto_filter.add_filter_column(2, ["DVD"])   # column C, counted from 0
            for r, film in enumerate(rows, 2):
                if film[2] != "DVD":
                    ws.row_dimensions[r].hidden = True
            ws["F1"] = "Model answer: sorted by Year, oldest first, and filtered to DVD (4 of 8 records)."
            ws["F1"].font = NOTE
        else:
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["C"].width = 11
        ws.column_dimensions["D"].width = 11
        ws.column_dimensions["F"].width = 75
        name = "section-6-model-answer.xlsx" if answer else "section-6-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_7():
    """Weather chart: a line chart of the temperature and a column chart of the rain, each with a title and axis titles. The weather is
    made up. The steps go in column E, after an empty column D. The model answer holds two real Excel charts (openpyxl).
    Run only this one: python3 -c "import make_excel_practice as m; m.section_7()" in scripts/."""
    from openpyxl.chart import BarChart, LineChart, Reference
    steps = ["Weather chart: what to do",
             "1. Select A1:B8 (the days and the temperatures).",
             "2. Click Insert > Charts > Insert Line or Area Chart > Line with Markers.",
             "3. Click the chart title and type Temperature this week.",
             "4. Click the + beside the chart and tick Axis Titles.",
             "   Click each Axis Title and type Day and Temperature (\u00b0C).",
             "5. Now the rain: select A1:A8, hold Ctrl (Mac: Command) and select C1:C8.",
             "6. Click Insert > Charts > Insert Column or Bar Chart > Clustered Column.",
             "7. Title it Rain this week, with the axis titles Day and Rain (mm).",
             "8. Drag each chart by its edge so it does not cover the table.",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    week = [("Mon", 14, 2), ("Tue", 16, 0), ("Wed", 15, 5), ("Thu", 11, 12), ("Fri", 12, 8), ("Sat", 17, 1), ("Sun", 19, 0)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for c, head in zip("ABC", ("Day", "Max temp (\u00b0C)", "Rain (mm)")):
            ws[f"{c}1"] = head
            ws[f"{c}1"].font = BOLD
        for r, day in enumerate(week, 2):
            for c, v in enumerate(day, 1):
                ws.cell(row=r, column=c, value=v)
        days = Reference(ws, min_col=1, min_row=2, max_row=8)
        if answer:
            line = LineChart()
            line.title, line.x_axis.title, line.y_axis.title = "Temperature this week", "Day", "Temperature (\u00b0C)"
            line.add_data(Reference(ws, min_col=2, min_row=1, max_row=8), titles_from_data=True)
            line.set_categories(days)
            line.series[0].marker.symbol = "circle"
            line.series[0].smooth = False   # straight lines between the points, as Excel draws Line with Markers
            line.legend = None
            line.x_axis.delete = line.y_axis.delete = False   # show both axes (newer Excel hides them unless this is set)
            line.width, line.height = 15, 7.5
            ws.add_chart(line, "E2")
            col = BarChart()
            col.type = "col"
            col.title, col.x_axis.title, col.y_axis.title = "Rain this week", "Day", "Rain (mm)"
            col.add_data(Reference(ws, min_col=3, min_row=1, max_row=8), titles_from_data=True)
            col.set_categories(days)
            col.legend = None
            col.x_axis.delete = col.y_axis.delete = False
            col.width, col.height = 15, 7.5
            ws.add_chart(col, "E18")
            ws["E1"] = "Model answer: a line chart of the temperature and a column chart of the rain, each with a title and axis titles."
            ws["E1"].font = NOTE
        else:
            for r, line_text in enumerate(steps, 1):
                ws.cell(row=r, column=5, value=line_text).font = BOLD if r == 1 else NOTE
            ws.column_dimensions["E"].width = 72
        ws.column_dimensions["B"].width = 15
        ws.column_dimensions["C"].width = 11
        name = "section-7-model-answer.xlsx" if answer else "section-7-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_8():
    """Stock checker: IF in D2:D7, COUNTIF in C9, SUMIF in C10 and a Less Than 5 rule on C2:C7 (Excel's Light Red Fill with Dark Red
    Text). The shop is made up. The steps go in column F, after an empty column E. The model answer holds the formulas and a real
    conditional formatting rule (openpyxl CellIsRule).
    Run only this one: python3 -c "import make_excel_practice as m; m.section_8()" in scripts/."""
    from openpyxl.formatting.rule import CellIsRule
    steps = ["Stock checker: what to do",
             "1. Click D2 and type =IF(C2<5,\"Reorder\",\"OK\") then press Enter.",
             "2. Click D2 again and double-click its fill handle to fill it down to D7.",
             "3. In C9 type =COUNTIF(D2:D7,\"Reorder\")  (you should see 3).",
             "4. In C10 type =SUMIF(B2:B7,\"Snacks\",C2:C7)  (you should see 27).",
             "5. Select C2:C7. Click Home > Conditional Formatting >",
             "   Highlight Cells Rules > Less Than. Type 5, keep",
             "   Light Red Fill with Dark Red Text and click OK.",
             "6. Change the Juice stock in C7 to 2: D7 says Reorder, C9 says 4",
             "   and C7 turns red. Then change it back to 8.",
             "7. Save your work: Ctrl + S (Mac: Command + S)."]
    shop = [("Pens", "Stationery", 24), ("Rulers", "Stationery", 3), ("Glue sticks", "Stationery", 0),
            ("Crisps", "Snacks", 4), ("Apples", "Snacks", 15), ("Juice", "Snacks", 8)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for c, head in zip("ABCD", ("Item", "Type", "Stock", "Status")):
            ws[f"{c}1"] = head
            ws[f"{c}1"].font = BOLD
        for r, row in enumerate(shop, 2):
            for c, v in enumerate(row, 1):
                ws.cell(row=r, column=c, value=v)
        ws["A9"], ws["A10"] = "To reorder", "Snacks in stock"
        ws["A9"].font = ws["A10"].font = BOLD
        if answer:
            for r in range(2, 8):
                ws[f"D{r}"] = f'=IF(C{r}<5,"Reorder","OK")'
            ws["C9"] = '=COUNTIF(D2:D7,"Reorder")'
            ws["C10"] = '=SUMIF(B2:B7,"Snacks",C2:C7)'
            ws.conditional_formatting.add("C2:C7", CellIsRule(operator="lessThan", formula=["5"],
                                                              fill=PatternFill("solid", start_color="FFC7CE", end_color="FFC7CE"),
                                                              font=Font(color="9C0006")))
            ws["F1"] = "Model answer: IF in D2:D7, COUNTIF in C9, SUMIF in C10 and a Less Than 5 rule on C2:C7."
            ws["F1"].font = NOTE
        else:
            for cell in ["D2", "D3", "D4", "D5", "D6", "D7", "C9", "C10"]:
                ws[cell].fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
            ws.column_dimensions["F"].width = 66
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["B"].width = 12
        ws.column_dimensions["D"].width = 10
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-8-model-answer.xlsx" if answer else "section-8-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_9():
    """Monthly budget: SUM totals, Left over, % of income with $B$4, an IF warning, Currency and Percentage formats, a red Less Than 0 rule on
    B9, a pie chart of A5:B7 and landscape page setup. All the numbers are made up. The steps go in column F, after an empty column E.
    Run only this one: python3 -c "import make_excel_practice as m; m.section_9()" in scripts/."""
    from openpyxl.chart import PieChart, Reference
    from openpyxl.chart.label import DataLabelList
    from openpyxl.formatting.rule import CellIsRule
    steps = ["Monthly budget: what to do",
             "1. In B4 type =SUM(B2:B3). In B8 type =SUM(B5:B7).",
             "2. In B9 type =B4-B8  (you should see 60).",
             "3. In C5 type =B5/$B$4 then fill it down to C7.",
             "4. In B10 type =IF(B8>B4,\"Over budget\",\"On budget\").",
             "5. Select B2:B9 and press Ctrl + Shift + $. Select C5:C7",
             "   and press Ctrl + Shift + %. Make A4:B4, A8:B8 and A9:B9",
             "   bold, and give A1:C1 a fill colour.",
             "6. Select B9. Click Home > Conditional Formatting >",
             "   Highlight Cells Rules > Less Than. Type 0 and click OK.",
             "7. Select A5:B7 (no totals). Click Insert > Charts >",
             "   Insert Pie or Doughnut Chart > Pie. Title it Where my money goes.",
             "8. Change Fun in B7 to 100: B10 says Over budget, B9 turns red.",
             "   Then change it back to 30.",
             "9. Click Page Layout > Orientation > Landscape, then press",
             "   Ctrl + P to see the print preview. Press Esc to go back.",
             "10. Save your work: Ctrl + S (Mac: Command + S). Then try File >",
             "   Save As > CSV (Comma delimited) and open that copy in Notepad."]
    rows = [("Item", "Amount", "% of income"), ("Allowance", 60, None), ("Job", 90, None), ("Total income", None, None),
            ("Food", 45, None), ("Phone", 15, None), ("Fun", 30, None), ("Total spending", None, None), ("Left over", None, None),
            ("Check", None, None)]
    for answer in (False, True):
        wb = Workbook()
        ws = wb.active
        ws.title = "Sheet1"
        for r, row in enumerate(rows, 1):
            for c, v in enumerate(row, 1):
                if v is not None:
                    ws.cell(row=r, column=c, value=v)
        for r in (1, 4, 8, 9):
            ws[f"A{r}"].font = BOLD
        for c in "ABC":
            ws[f"{c}1"].font = BOLD
        if answer:
            ws["B4"], ws["B8"], ws["B9"] = "=SUM(B2:B3)", "=SUM(B5:B7)", "=B4-B8"
            for r in (5, 6, 7):
                ws[f"C{r}"] = f"=B{r}/$B$4"
                ws[f"C{r}"].number_format = "0%"
            ws["B10"] = '=IF(B8>B4,"Over budget","On budget")'
            for r in range(2, 10):
                ws[f"B{r}"].number_format = '"$"#,##0.00'
            for cell in ("B4", "B8", "B9"):
                ws[cell].font = BOLD
            for c in "ABC":
                ws[f"{c}1"].fill = PatternFill("solid", start_color="C6EFCE", end_color="C6EFCE")
            ws.conditional_formatting.add("B9", CellIsRule(operator="lessThan", formula=["0"],
                                                           fill=PatternFill("solid", start_color="FFC7CE", end_color="FFC7CE"),
                                                           font=Font(color="9C0006")))
            pie = PieChart()
            pie.title = "Where my money goes"
            pie.add_data(Reference(ws, min_col=2, min_row=5, max_row=7))
            pie.set_categories(Reference(ws, min_col=1, min_row=5, max_row=7))
            pie.dataLabels = DataLabelList()
            pie.dataLabels.showVal = True
            pie.dataLabels.showSerName = pie.dataLabels.showCatName = pie.dataLabels.showLegendKey = pie.dataLabels.showPercent = False
            pie.height, pie.width = 7.5, 11
            ws.add_chart(pie, "E2")
            ws.page_setup.orientation = "landscape"
            ws.page_setup.fitToWidth = 1
            ws.page_setup.fitToHeight = 0
            ws.sheet_properties.pageSetUpPr.fitToPage = True
            ws["E17"] = "Model answer: SUM, a $ reference, formats, an IF warning, a Less Than 0 rule and a pie chart of A5:B7."
            ws["E17"].font = NOTE
        else:
            for cell in ["B4", "B8", "B9", "C5", "C6", "C7", "B10"]:
                ws[cell].fill = TINT
            for r, line in enumerate(steps, 1):
                ws.cell(row=r, column=6, value=line).font = BOLD if r == 1 else NOTE
            ws.column_dimensions["F"].width = 62
        ws.column_dimensions["A"].width = 16
        ws.column_dimensions["B"].width = 14
        ws.column_dimensions["C"].width = 13
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-9-model-answer.xlsx" if answer else "section-9-practice.xlsx"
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
    section_9()
