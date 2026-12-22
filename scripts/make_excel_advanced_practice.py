"""Writes the Excel Advanced practice files and model answers into files/excel-advanced/ (one pair per section).
Run: python3 scripts/make_excel_advanced_practice.py [section number]   (needs openpyxl: pip install openpyxl; with a number, only that section is written)
Each practice file has the same task as the section's exam task, so learners can try it in Excel itself. All data is original."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Font, Protection
from openpyxl.workbook.defined_name import DefinedName

sys.path.insert(0, str(Path(__file__).resolve().parent))
OUT = Path(__file__).resolve().parent.parent / "files" / "excel-advanced"
OUT.mkdir(parents=True, exist_ok=True)
BOLD = Font(bold=True)
NOTE = Font(italic=True, color="1F4E79")


def put(ws, cells, bold):
    """Cells as typed on the page: numbers become numbers and formulas stay formulas."""
    for key, raw in cells.items():
        try:
            ws[key] = raw if raw.startswith("=") else int(raw) if raw.isdigit() else float(raw)
        except ValueError:
            ws[key] = raw
        if key in bold:
            ws[key].font = BOLD


def section_1():
    from make_excel_advanced_section1 import kayak
    steps = ["Exam task: Kayak Hire",
             "Part 1: the formulas",
             "1. On the Prices sheet, type one formula in C2 that uses mixed references. Copy it to C2:E4.",
             "2. Name the cell B6 on the Prices sheet as Club_discount.",
             "3. In B7 on the Prices sheet, work out the price of a single kayak for 1 hour (C2) after the club discount.",
             "4. On the Bookings sheet, in E4:E19, work out the club price: the full price after the club discount. Use the name.",
             "5. In E20, add up the club prices.",
             "Part 2: ready for the shop",
             "6. On the Prices sheet, add a note to B6: Club members only (Review > Notes > New Note).",
             "7. On the Bookings sheet, freeze rows 1 to 3 and column A (View > Freeze Panes).",
             "8. On the Bookings sheet, unlock only the cells staff type in, B4:C19 (Format Cells > Protection).",
             "9. Protect the Bookings sheet (Review > Protect Sheet). Do not use a password.",
             "10. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, book, prices = wb.active, wb.create_sheet("Bookings"), wb.create_sheet("Prices")
        info.title = "Task"
        b, p = kayak(answer)
        put(book, b, ("A1", "A3", "B3", "C3", "D3", "E3", "A20"))
        put(prices, p, ("A1", "B1", "C1", "D1", "E1"))
        info.column_dimensions["A"].width = 112
        for r, line in enumerate(["Model answer: compare it with your own work. The Bookings sheet has no password, so you can unprotect it to look at the formulas."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 2, 8) else BOLD
        for ws, widths in ((book, (12, 12, 9, 12, 12)), (prices, (22, 11, 9, 9, 9))):
            for c, w in zip("ABCDE", widths):
                ws.column_dimensions[c].width = w
        if answer:
            wb.defined_names["Club_discount"] = DefinedName("Club_discount", attr_text="Prices!$B$6")
            prices["B6"].comment = Comment("Club members only", "ComputeLounge")
            book.freeze_panes = "B4"
            for row in book["B4:C19"]:
                for cell in row:
                    cell.protection = Protection(locked=False)
            book.protection.sheet = True
        wb.calculation.fullCalcOnLoad = True   # Excel works out the formulas when the file opens
        name = "section-1-model-answer.xlsx" if answer else "section-1-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_2():
    from make_excel_advanced_section2 import parcels, P_BOLD, LAST
    steps = ["Exam task: Parcel Depot",
             "A code such as LIS-0450-X holds the city (LIS), the weight in grams (0450) and the service (X for express, S for standard).",
             "Part 1: split the codes",
             f"1. On the Parcels sheet, in C4:C{LAST}, extract the city.",
             f"2. In D4:D{LAST}, extract the weight as a real number.",
             f"3. In E4:E{LAST}, extract the service.",
             f"4. In D{LAST + 1}, add up the weights.",
             "Part 2: names and labels",
             f"5. In F4:F{LAST}, show each customer name without the extra spaces.",
             f"6. In G4:G{LAST}, extract the first name from column F.",
             f"7. In H4:H{LAST}, extract the surname from column F.",
             f"8. In I4:I{LAST}, make a label like this: Silva, Ana (LIS).",
             "9. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, ws = wb.active, wb.create_sheet("Parcels")
        info.title = "Task"
        put(ws, parcels(answer, answer), P_BOLD)
        info.column_dimensions["A"].width = 112
        for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 8) else BOLD
        for c, w in zip("ABCDEFGHI", (15, 18, 8, 12, 10, 16, 13, 12, 22)):
            ws.column_dimensions[c].width = w
        wb.calculation.fullCalcOnLoad = True
        name = "section-2-model-answer.xlsx" if answer else "section-2-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_3():
    """Dates and times are typed as real dates and times, and formula cells start with the formats the page uses."""
    from datetime import datetime, time
    from openpyxl.utils import get_column_letter
    from make_excel_advanced_section3 import rota, R_BOLD, LAST, TOT, WK, WE
    steps = ["Exam task: Ice Rink Rota",
             "The Rota sheet shows the date on which each shift starts. The dates are written with the day first.",
             "Part 1: days and pay dates",
             f"1. On the Rota sheet, in E4:E{LAST}, enter a formula that copies the date from column B. Format the cells to show only the full name of the day.",
             f"2. In F4:F{LAST}, use a formula to show Yes if the date is a Saturday or a Sunday, and No if it is not.",
             f"3. Staff are paid on the 5th of the next month. In G4:G{LAST}, use a formula to work out the pay date.",
             "Part 2: hours and pay",
             f"The rates are in B{WK} and B{WE}. The day on which a shift starts decides the rate. Some shifts end after midnight.",
             f"4. In H4:H{LAST}, work out the decimal hours. One formula must work for every row. If the cells look like times, change the format to Number.",
             f"5. In I4:I{LAST}, use column F and absolute references to show the correct rate.",
             f"6. In J4:J{LAST}, work out the pay.",
             f"7. In H{TOT} and J{TOT}, add up the hours and the pay.",
             "8. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, ws = wb.active, wb.create_sheet("Rota")
        info.title = "Task"
        cells = rota(answer, answer)
        put(ws, {k: v for k, v in cells.items() if k[0] not in "BCD" or int(k[1:]) > LAST or int(k[1:]) < 4}, R_BOLD)
        for r in range(4, LAST + 1):
            ws[f"B{r}"] = datetime.strptime(cells[f"B{r}"], "%d/%m/%Y")
            ws[f"B{r}"].number_format = "dd/mm/yyyy"
            for c in "CD":
                h, m = cells[f"{c}{r}"].split(":")
                ws[f"{c}{r}"] = time(int(h), int(m))
                ws[f"{c}{r}"].number_format = "hh:mm"
            if answer:
                for c, code in (("E", "dddd"), ("G", "dd/mm/yyyy"), ("H", "0.00"), ("I", '"$"#,##0.00'), ("J", '"$"#,##0.00')):
                    ws[f"{c}{r}"].number_format = code
        for k in (f"B{WK}", f"B{WE}") + ((f"J{TOT}",) if answer else ()):
            ws[k].number_format = '"$"#,##0.00'
        if answer:
            ws[f"H{TOT}"].number_format = "0.00"
        info.column_dimensions["A"].width = 130
        for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 7) else BOLD
        for n, w in enumerate((15, 13, 9, 9, 13, 11, 13, 9, 10, 11), 1):
            ws.column_dimensions[get_column_letter(n)].width = w
        wb.calculation.fullCalcOnLoad = True
        name = "section-3-model-answer.xlsx" if answer else "section-3-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_4():
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import PatternFill
    from make_excel_advanced_section4 import karts, K_BOLD, K_RULE, LAST, JR, SR
    steps = ["Exam task: Kart Race Night",
             "The Race sheet shows the laps and the total time, in seconds, of eight drivers. Two of them did not complete a lap.",
             "Part 1: averages and awards",
             f"1. On the Race sheet, in E4:E{LAST}, work out the average lap: total time divided by laps. If there is an error, show: No laps",
             f"2. In F4:F{LAST}, use IFS to show the award. No laps: None. 32 seconds or less: Gold. 36 seconds or less: Silver. Any other time: Finisher.",
             "Part 2: best results",
             f"3. In B{JR}:B{SR}, find the most laps for each group. Use one formula with absolute references and copy it down.",
             f"4. In C{JR}:C{SR}, find the fastest average lap for each group. Use one formula and copy it down.",
             f"5. Select A4:F{LAST}. Make a conditional formatting rule with a formula that colours the whole row of each driver with no laps.",
             "6. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, ws = wb.active, wb.create_sheet("Race")
        info.title = "Task"
        cells = karts(answer, answer)
        for name in ("MAXIFS(", "MINIFS(", "IFS("):   # Excel's files mark functions that came after 2007
            cells = {k: v.replace("=" + name, "=_xlfn." + name) for k, v in cells.items()}
        put(ws, cells, K_BOLD)
        for k in [f"E{r}" for r in range(4, LAST + 1)] + [f"C{JR}", f"C{SR}"]:
            ws[k].number_format = "0.00"
        if answer:
            ws.conditional_formatting.add(f"A4:F{LAST}", FormulaRule(formula=[K_RULE[1:]], fill=PatternFill(bgColor="FFC7CE"), font=Font(color="9C0006")))
        info.column_dimensions["A"].width = 130
        for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 6) else BOLD
        for c, w in zip("ABCDEF", (12, 12, 17, 12, 14, 11)):
            ws.column_dimensions[c].width = w
        wb.calculation.fullCalcOnLoad = True
        name = "section-4-model-answer.xlsx" if answer else "section-4-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_5():
    from openpyxl.worksheet.formula import ArrayFormula
    from make_excel_advanced_section5 import rooms, E_BOLD, E_FMT, E_W, B1, BN, PT, NO, E_TURN
    steps = ["Exam task: Escape Room Bookings",
             "The Bookings sheet shows the rooms and prices, the discounts and six bookings. Prices are per person. One booking has a room that is not in the list.",
             "Part 1: prices and discounts",
             f"1. On the Bookings sheet, in E{B1}:E{BN}, use INDEX and MATCH to find the price for the room and the day type. Use one formula and copy it down. If the room is not in the list, show: {NO}",
             f"2. In F{B1}:F{BN}, use LOOKUP to find the discount for the number of people.",
             "Part 2: hosts and a poster",
             f"3. In G{B1}:G{BN}, find the host of each room. If the room is not in the list, show: {NO}",
             f"4. In A{PT}, type one TRANSPOSE formula that turns B3:E7 round. In Excel 2019 and earlier, select A{PT}:E{PT + 3} first and press Ctrl + Shift + Enter.",
             "5. Save your work: Ctrl + S (Mac: Command + S)."]
    for answer in (False, True):
        wb = Workbook()
        info, ws = wb.active, wb.create_sheet("Bookings")
        info.title = "Task"
        put(ws, rooms(answer, answer), E_BOLD)
        for k in E_FMT:
            ws[k].number_format = "0%"
        if answer:   # stored as an array formula, so that every version of Excel fills the whole block
            ws[f"A{PT}"] = ArrayFormula(f"A{PT}:E{PT + 3}", E_TURN)
        info.column_dimensions["A"].width = 150
        for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 6) else BOLD
        for c, w in E_W.items():
            ws.column_dimensions[c].width = w / 7
        wb.calculation.fullCalcOnLoad = True
        name = "section-5-model-answer.xlsx" if answer else "section-5-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_6():
    """The practice workbook has only the Online sheet: learners import section-6-desk.txt themselves."""
    from datetime import datetime
    from make_excel_advanced_section6 import DESK, NDESK, NCLEAN, CLEAN, E_W, FEE, WHOFX, desk, online
    (OUT / "section-6-desk.txt").write_text("\r\n".join(DESK) + "\r\n", encoding="utf-8", newline="")
    steps = ["Exam task: Climbing Centre Members",
             "The front desk saved its member list as section-6-desk.txt. The fees that members paid on the website are on the Online sheet of this workbook.",
             "Part 1: import and split",
             "1. In Excel, open section-6-desk.txt (File > Open, file type Text Files). Choose Delimited and Semicolon. Set No to Text and Joined to Date: DMY.",
             "2. Right-click the sheet tab, choose Move or Copy, and move the sheet into this workbook. Name the sheet Desk.",
             "3. Type Surname in E1 and First name in F1.",
             f"4. Split the names in B2:B{NDESK} (Data > Text to Columns). Tick Comma and Space, and Treat consecutive delimiters as one. The Destination is E2.",
             "Part 2: clean and combine",
             "5. In column D, change Beg to Beginner and Exp to Expert (Ctrl + H, with Match entire cell contents).",
             f"6. Remove the records that are in the list twice (Data > Remove Duplicates, every column ticked). {len(CLEAN)} members should be left.",
             f"7. Type Fee in G1. In G2:G{NCLEAN}, use a formula to show the fee from the Online sheet. If there is no fee, show: Not paid",
             "8. On the Online sheet, in C2:C5, use a formula to show the name in column B of the Desk sheet. If the number is not there, show: Not in desk list",
             "9. Save your work as an Excel Workbook: Ctrl + S (Mac: Command + S)."]
    old = {FEE: '=IFERROR(INDEX(Online!$B$2:$B$5,MATCH(A{r},Online!$A$2:$A$5,0)),"Not paid")',   # works in every Excel, and LibreOffice can check it
           WHOFX: f'=IFERROR(INDEX(Desk!$B$2:$B${NCLEAN},MATCH(A{{r}},Desk!$A$2:$A${NCLEAN},0)),"Not in desk list")'}

    def excel_fx(key, raw):
        return next((new.replace("{r}", key[1:]) for fx, new in old.items() if raw == fx.replace("{r}", key[1:])), raw)
    for answer in (False, True):
        wb = Workbook()
        info = wb.active
        info.title = "Task"
        sheets = ([("Desk", desk(True, True), E_W)] if answer else []) + [("Online", online(answer), {"A": 60, "B": 60, "C": 132})]
        for name, cells, widths in sheets:
            ws = wb.create_sheet(name)
            for key, raw in cells.items():
                if raw.startswith("'"):
                    ws[key] = raw[1:]
                    ws[key].number_format = "@"
                elif name == "Desk" and key[0] == "C" and key != "C1":
                    ws[key] = datetime.strptime(raw, "%d/%m/%Y")
                    ws[key].number_format = "dd/mm/yyyy"
                else:
                    put(ws, {key: excel_fx(key, raw)}, [f"{c}1" for c in "ABCDEFG"])
            for c, w in widths.items():
                ws.column_dimensions[c].width = w / 7
        info.column_dimensions["A"].width = 150
        for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results. The lesson used XLOOKUP. INDEX with MATCH works in older Excel too."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 8) else BOLD
        wb.calculation.fullCalcOnLoad = True
        name = "section-6-model-answer.xlsx" if answer else "section-6-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)



def add_pivot(ws, cache, heads, rows, at, row, value, col=None, page=None, fmt=None):   # value (field, "count") counts the records
    """A real Excel pivot table on ws, with its cells filled in too, so that it also shows in programs that do not work pivot tables out. The four fields are
    column numbers of the list (0 is the first). value: (field, "sum" or "average"). page: (field, item). Returns the size (rows, columns) of the table."""
    from openpyxl.pivot.table import DataField, FieldItem, Location, PageField, PivotField, PivotTableStyle, RowColField, RowColItem, TableDefinition, Index
    vf, how = value
    items = lambda f: sorted({r[f] for r in rows})
    use = [r for r in rows if not page or r[page[0]] == page[1]]
    ri, ci = items(row), items(col) if col is not None else []
    name = {"sum": "Sum of ", "count": "Count of "}.get(how, "Average of ") + heads[vf]
    work = lambda part: (len(part) if how == "count" else sum(part) if how == "sum" else sum(part) / len(part)) if part else None
    r0, head = at, 2 if ci else 1
    grid = [[name, "Column Labels"], ["Row Labels", *ci, "Grand Total"]] if ci else [["Row Labels", name]]
    for x in ri + [None]:
        line = [x or "Grand Total"]
        for y in ci + [None]:
            line.append(work([r[vf] for r in use if x in (None, r[row]) and (y is None or r[col] == y)]))
        grid.append(line)
    for dy, line in enumerate(grid):
        for dx, v in enumerate(line):
            c = ws.cell(row=r0 + dy, column=1 + dx, value=v)
            c.font = BOLD if dy < head or dy == len(grid) - 1 else Font()
            if fmt and dy >= head and dx:
                c.number_format = "0.00"
    if page:
        ws.cell(row=1, column=1, value=heads[page[0]])
        ws.cell(row=1, column=2, value=page[1])
    pf = []
    for f in range(len(heads)):
        if f in (row, col) or page and f == page[0]:
            pf.append(PivotField(axis="axisRow" if f == row else "axisCol" if f == col else "axisPage", showAll=False, items=[FieldItem(x=k) for k in range(len(items(f)))] + [FieldItem(t="default")]))
        else:
            pf.append(PivotField(dataField=f == vf or None, showAll=False))
    line_items = lambda n: [RowColItem(x=[Index(v=k)]) for k in range(n)] + [RowColItem(t="grand", x=[Index(v=0)])]
    width = len(grid[-1])
    p = TableDefinition(name=f"PivotTable{len(ws.parent.worksheets)}", cacheId=1, dataCaption="Values", updatedVersion=6, minRefreshableVersion=3, createdVersion=6, useAutoFormatting=True, itemPrintTitles=True, indent=0, outline=True,
                        outlineData=True, multipleFieldFilters=False, applyWidthHeightFormats=True, chartFormat=1 if ci else 0,
                        location=Location(ref=f"A{r0}:{chr(64 + width)}{r0 + len(grid) - 1}", firstHeaderRow=1, firstDataRow=head, firstDataCol=1, **({"rowPageCount": 1, "colPageCount": 1} if page else {})),
                        pivotFields=pf, rowFields=[RowColField(x=row)], rowItems=line_items(len(ri)), colFields=[RowColField(x=col)] if ci else [], colItems=line_items(len(ci)) if ci else [RowColItem()],
                        pageFields=[PageField(fld=page[0], item=items(page[0]).index(page[1]), hier=-1)] if page else [],
                        dataFields=[DataField(name=name, fld=vf, baseField=0, baseItem=0, **({"subtotal": how} if how != "sum" else {}), **({"numFmtId": 2} if fmt else {}))],
                        pivotTableStyleInfo=PivotTableStyle(name="PivotStyleLight16", showRowHeaders=True, showColHeaders=True, showRowStripes=False, showColStripes=False, showLastColumn=True))
    p.cache = cache
    ws.add_pivot(p)
    ws.column_dimensions["A"].width = 16
    for k in range(2, width + 1):
        ws.column_dimensions[chr(64 + k)].width = 16
    return len(grid), width


def pivot_cache(sheet, ref, heads, rows):
    """The copy of the list that Excel keeps for its pivot tables. Excel reads the list again when the file opens."""
    from openpyxl.pivot.cache import CacheDefinition, CacheField, CacheSource, SharedItems, WorksheetSource
    from datetime import datetime, timedelta
    from openpyxl.pivot.fields import DateTimeField, Index, Number, Text
    from openpyxl.pivot.record import Record, RecordList
    fields, sets = [], []
    for f, h in enumerate(heads):
        vals = [r[f] for r in rows]
        if isinstance(vals[0], (int, float)):
            sets.append(None)
            fields.append(CacheField(name=h, numFmtId=0, sharedItems=SharedItems(containsSemiMixedTypes=False, containsString=False, containsNumber=True, containsInteger=True, minValue=min(vals), maxValue=max(vals))))
        elif isinstance(vals[0], datetime):
            sets.append(None)
            fields.append(CacheField(name=h, numFmtId=14, sharedItems=SharedItems(containsSemiMixedTypes=False, containsNonDate=False, containsDate=True, containsString=False, minDate=min(vals), maxDate=max(vals) + timedelta(days=1))))
        else:
            sets.append(sorted(set(vals)))
            fields.append(CacheField(name=h, numFmtId=0, sharedItems=SharedItems(_fields=[Text(v=v) for v in sets[-1]], count=len(sets[-1]))))
    cache = CacheDefinition(refreshOnLoad=True, refreshedBy="ComputeLounge", createdVersion=6, refreshedVersion=6, minRefreshableVersion=3, recordCount=len(rows),
                            cacheSource=CacheSource(type="worksheet", worksheetSource=WorksheetSource(ref=ref, sheet=sheet)), cacheFields=fields, id="rId1")
    cache.records = RecordList(r=[Record(_fields=[DateTimeField(v=v) if isinstance(v, datetime) else Number(v=v) if sets[f] is None else Index(v=sets[f].index(v)) for f, v in enumerate(r)]) for r in rows])
    return cache


def section_7():
    from openpyxl.chart import BarChart, Reference
    from openpyxl.chart.pivot import PivotSource
    from openpyxl.worksheet.filters import AutoFilter, FilterColumn, Filters
    from make_excel_advanced_section7 import CAMP, CAMP_HEAD, CAMPS, CAMP_TITLE, NC, avg, below, camp, subs, table
    last, best = NC + 3, max(CAMPS, key=lambda c: avg(camp(5, camp=c)))
    steps = ["Exam task: Holiday Camp Bookings",
             "Each row of the list is one booking. The fees are in dollars. The Filter, Subtotals and Bookings sheets hold the same list.",
             "Part 1: totals in the list",
             f"1. On the Filter sheet, in B1, use SUBTOTAL to add up the fees in F5:F{last}.",
             f"2. In B2, use SUBTOTAL to count the booking numbers in A5:A{last}. They are text.",
             "3. Filter the list to show only the Art camp.",
             "4. On the Subtotals sheet, sort the list by Camp, from A to Z.",
             "5. Add subtotals that show the total Fee for each Camp (Data > Outline > Subtotal).",
             "6. Show only the subtotals and the grand total (outline level 2).",
             "Part 2: pivot tables",
             "7. Make a pivot table of the list on the Bookings sheet, on a new worksheet. Put Camp in Rows and Week in Columns, and show the total Fee.",
             "8. Put Age in Filters and show only Junior.",
             f"9. Make a column pivot chart with the title: {CAMP_TITLE}",
             "10. Make another pivot table on a new worksheet. Show the average Fee for each Camp, with two decimal places. Use every booking.",
             "11. On the Bookings sheet, in H2, type the name of the camp with the highest average.",
             "12. Save your work: Ctrl + S (Mac: Command + S)."]
    heads = [f"{c}1" for c in "ABCDEFH"]
    for answer in (False, True):
        wb = Workbook()
        info, flt, sub, book = wb.active, wb.create_sheet("Filter"), wb.create_sheet("Subtotals"), wb.create_sheet("Bookings")
        info.title = "Task"
        put(flt, below({"A1": "Fees paid", "A2": "Bookings"} | ({"B1": f"=SUBTOTAL(9,F5:F{last})", "B2": f"=SUBTOTAL(3,A5:A{last})"} if answer else {}), CAMP_HEAD, CAMP), ["A1", "A2"] + [f"{c}4" for c in "ABCDEF"])
        put(book, table(CAMP_HEAD, CAMP) | {"H1": "Highest"} | ({"H2": best} if answer else {}), heads)
        if answer:
            cells, _, tot = subs(CAMP_HEAD, sorted(CAMP, key=lambda r: r[2]), 2, [5])
            put(sub, cells, heads + [f"C{n}" for n in tot])
            flt.auto_filter = AutoFilter(ref=f"A4:F{last}", filterColumn=[FilterColumn(colId=2, filters=Filters(filter=["Art"]))])
            for n, r in enumerate(CAMP, 5):
                flt.row_dimensions[n].hidden = r[2] != "Art"
            for n in range(2, tot[-1]):   # each booking is at outline level 2, and each subtotal at level 1
                sub.row_dimensions[n].outlineLevel = 1 if n in tot else 2
                sub.row_dimensions[n].hidden = n not in tot
                sub.row_dimensions[n].collapsed = n in tot
            rows = [[*r[:4], int(r[4]), int(r[5])] for r in CAMP]
            cache = pivot_cache("Bookings", f"A1:F{NC}", CAMP_HEAD, rows)
            one, two_ = wb.create_sheet("Camps and weeks"), wb.create_sheet("Average fee")
            high, wide = add_pivot(one, cache, CAMP_HEAD, rows, 3, 2, (5, "sum"), 1, (3, "Junior"))
            add_pivot(two_, cache, CAMP_HEAD, rows, 3, 2, (5, "average"), fmt=True)
            ch = BarChart()
            ch.title, ch.height, ch.width = CAMP_TITLE, 8, 15
            ch.add_data(Reference(one, min_col=2, max_col=wide - 1, min_row=4, max_row=1 + high), titles_from_data=True)
            ch.set_categories(Reference(one, min_col=1, min_row=5, max_row=1 + high))
            ch.x_axis.delete = ch.y_axis.delete = False
            ch.pivotSource = PivotSource(name=f"[section-7-model-answer.xlsx]Camps and weeks!{one._pivots[0].name}", fmtId=0)
            one.add_chart(ch, f"A{high + 5}")
        else:
            put(sub, table(CAMP_HEAD, CAMP), heads)
        info.column_dimensions["A"].width = 130
        for r, line in enumerate(["Model answer: compare it with your own work. The answers are on the other sheets: click a name below, or use the tabs at the bottom."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line).font = NOTE if answer or r not in (1, 3, 10) else BOLD
        if answer:   # a list of the sheets with links, so that the first sheet does not look empty
            guide = [("Sheet", "What it shows", "Answer to look for"),
                     ("Filter", "Part 1, steps 1 to 3: SUBTOTAL with the filter on Art", f"Fees {sum(camp(5, camp='Art'))}, bookings {len(camp(5, camp='Art'))}"),
                     ("Subtotals", "Part 1, steps 4 to 6: a total for each camp, at outline level 2. Click 3 to see every row", f"Grand total {sum(camp(5))}"),
                     ("Bookings", "The list that the pivot tables use, and step 11 in H2", f"Highest average: {best}"),
                     ("Camps and weeks", "Part 2, steps 7 to 9: the pivot table and the pivot chart", f"Grand total for Junior {sum(camp(5, age='Junior'))}"),
                     ("Average fee", "Part 2, step 10: the average fee for each camp", f"Grand total {avg(camp(5)):.2f}")]
            for r, line in enumerate(guide, 3):
                for c, v in enumerate(line, 1):
                    info.cell(row=r, column=c, value=v).font = BOLD if r == 3 else Font()
                if r > 3:
                    info.cell(row=r, column=1).hyperlink = f"#'{line[0]}'!A1"
                    info.cell(row=r, column=1).font = Font(color="0563C1", underline="single")
            for c, w in zip("ABC", (20, 84, 32)):
                info.column_dimensions[c].width = w
        for ws in (flt, sub, book):
            for c, w in zip("ABCDEFGH", (13, 10, 15, 10, 10, 9, 4, 12)):
                ws.column_dimensions[c].width = w
        wb.calculation.fullCalcOnLoad = True
        name = "section-7-model-answer.xlsx" if answer else "section-7-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def section_8():
    from openpyxl.chart import BarChart, LineChart, PieChart, Reference
    from openpyxl.chart.label import DataLabelList
    from openpyxl.chart.series import DataPoint
    from make_excel_advanced_section8 import MONTHS, PARK_HEAD, INCOME, INCOME_HEAD, under
    steps = ["Exam task: Water Park Season",
             "A water park is open from April to September. The numbers are on the Visitors sheet and the Income sheet.",
             "Task 1: adults and children (Visitors sheet)",
             "1. Make a comparative column chart of the Adults and Children for each month.",
             "2. Add the title: Adults and children each month. Add the axis titles: Month and Visitors. Show a legend.",
             "3. Set the scale: minimum 0, maximum 5000, major unit 1000.",
             "Task 2: visitors and temperature (Visitors sheet)",
             "4. Make a combination chart of the Month, the Total visitors and the Average temperature. Use separate ranges. Leave out the adults and the children.",
             "5. Show the visitors as columns. Show the temperature as a line on the secondary axis.",
             "6. Primary axis: 0 to 10000, major unit 2000. Secondary axis: 0 to 25, major unit 5.",
             "7. Add the title: Visitors and temperature. Add the axis titles: Month, Visitors and Temperature (\u00b0C).",
             "Task 3: where the money comes from (Income sheet)",
             "8. Make a pie chart of the Income for each Area. Leave out the staff. Add the title: Income for each area.",
             "9. Label each sector with its category name and percentage. Do not show a legend.",
             "10. Extract the Slide photos sector.",
             "Task 4: read the chart (Visitors sheet)",
             "11. In B12, type the month with the most visitors. In B13, type the warmest month. In B14, type Yes or No: is it the same month?",
             "12. Save your work: Ctrl + S (Mac: Command + S)."]

    def axis(ax, title, scale=None):
        ax.title, ax.delete = title, False
        if scale:
            ax.scaling.min, ax.scaling.max, ax.majorUnit = scale

    for answer in (False, True):
        wb = Workbook()
        info, vis, inc = wb.active, wb.create_sheet("Visitors"), wb.create_sheet("Income")
        info.title = "Task"
        heads = ["A1", *(f"{c}3" for c in "ABCDE")]
        put(vis, under("Water Park Season", PARK_HEAD, MONTHS) | {"A12": "Most visitors", "A13": "Warmest", "A14": "Same month?"} | ({"B12": "August", "B13": "July", "B14": "No"} if answer else {}), heads + ["A12", "A13", "A14"])
        put(inc, under("Income for the season", INCOME_HEAD, INCOME), heads)
        if answer:
            months = Reference(vis, min_col=1, min_row=4, max_row=9)
            one = BarChart()
            one.type, one.grouping, one.title, one.height, one.width = "col", "clustered", "Adults and children each month", 8.5, 16
            one.add_data(Reference(vis, min_col=2, max_col=3, min_row=3, max_row=9), titles_from_data=True)
            one.set_categories(months)
            axis(one.x_axis, "Month")
            axis(one.y_axis, "Visitors", (0, 5000, 1000))
            one.legend.position = "b"
            vis.add_chart(one, "G3")
            two, line = BarChart(), LineChart()
            two.type, two.grouping, two.title, two.height, two.width = "col", "clustered", "Visitors and temperature", 8.5, 16
            two.add_data(Reference(vis, min_col=4, min_row=3, max_row=9), titles_from_data=True)
            line.add_data(Reference(vis, min_col=5, min_row=3, max_row=9), titles_from_data=True)
            two.set_categories(months)
            line.set_categories(months)
            axis(two.x_axis, "Month")
            axis(two.y_axis, "Visitors", (0, 10000, 2000))
            axis(line.y_axis, "Temperature (\u00b0C)", (0, 25, 5))
            line.y_axis.axId, line.y_axis.crosses, line.y_axis.majorGridlines = 200, "max", None   # the secondary axis, on the right
            line.x_axis.axId, line.x_axis.crossAx, line.x_axis.delete, line.y_axis.crossAx = 500, 200, True, 500   # as Excel does it: the line has its own hidden month axis
            line.series[0].graphicalProperties.line.solidFill, line.series[0].smooth = "ED7D31", False
            two += line
            two.legend.position = "b"
            vis.add_chart(two, "G22")
            pie = PieChart()
            pie.title, pie.height, pie.width, pie.legend = "Income for each area", 9, 14, None
            pie.add_data(Reference(inc, min_col=3, min_row=3, max_row=7), titles_from_data=True)
            pie.set_categories(Reference(inc, min_col=1, min_row=4, max_row=7))
            pie.dataLabels = DataLabelList(showCatName=True, showPercent=True, showVal=False, showSerName=False, showLegendKey=False, showLeaderLines=False, dLblPos="outEnd")
            pie.series[0].data_points = [DataPoint(idx=2, explosion=20)]   # Slide photos
            inc.add_chart(pie, "E3")
        info.column_dimensions["A"].width = 130
        for r, line_ in enumerate(["Model answer: compare it with your own work. The answers are on the other sheets: click a name below, or use the tabs at the bottom."] if answer else steps, 1):
            info.cell(row=r, column=1, value=line_).font = NOTE if answer or r not in (1, 3, 7, 12, 16) else BOLD
        if answer:   # a list of the sheets with links, so that the first sheet does not look empty
            guide = [("Sheet", "What it shows", "Answer to look for"), ("Visitors", "Task 1: the comparative chart, beside the table", "Scale from 0 to 5000 in steps of 1000"),
                     ("Visitors", "Task 2: the combination chart, under the first chart", "Temperature is a line that uses the axis on the right"),
                     ("Income", "Task 3: the pie chart", "Slide photos is pulled out and says 15%"), ("Visitors", "Task 4: the answers in B12, B13 and B14", "August, July, No")]
            for r, row in enumerate(guide, 3):
                for c, v in enumerate(row, 1):
                    info.cell(row=r, column=c, value=v).font = BOLD if r == 3 else Font()
                if r > 3:
                    info.cell(row=r, column=1).hyperlink = f"#'{row[0]}'!A1"
                    info.cell(row=r, column=1).font = Font(color="0563C1", underline="single")
            for c, w in zip("ABC", (16, 60, 54)):
                info.column_dimensions[c].width = w
        for ws, widths in ((vis, (15, 10, 10, 14, 25)), (inc, (14, 9, 12))):
            for c, w in zip("ABCDE", widths):
                ws.column_dimensions[c].width = w
        wb.calculation.fullCalcOnLoad = True
        name = "section-8-model-answer.xlsx" if answer else "section-8-practice.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def newer(raw):
    """Excel's files mark functions that came after 2007."""
    import re
    return re.sub(r"(?<![A-Z.])(IFS|MAXIFS|MINIFS)\(", r"_xlfn.\1(", raw) if raw.startswith("=") else raw


def list_sheet(ws, cells, heads):
    """A list with codes as text ('0041), dates (05/06/2027) and formulas."""
    import re
    from datetime import datetime
    for key, raw in cells.items():
        if raw.startswith("'"):
            ws[key] = raw[1:]
            ws[key].number_format = "@"
        elif re.fullmatch(r"\d\d/\d\d/\d{4}", raw):
            ws[key] = datetime.strptime(raw, "%d/%m/%Y")
            ws[key].number_format = "dd/mm/yyyy"
        else:
            put(ws, {key: newer(raw)}, ())
        if key in heads:
            ws[key].font = BOLD


def widths(ws, spec):
    for c, w in spec.items():
        ws.column_dimensions[c].width = w


def task_sheet(info, lines, bold, guide=None):
    """The first sheet: the tasks or, in a model answer (with a guide), a list of the sheets with links."""
    info.title = "Task"
    info.column_dimensions["A"].width = 150
    for r, line in enumerate(["Model answer: compare it with your own work. Your formulas can be different if they give the same results. Click a name below, or use the tabs at the bottom."] if guide else lines, 1):
        info.cell(row=r, column=1, value=line).font = NOTE if guide or r == 2 else BOLD if r == 1 or line.startswith(bold) else Font()
    for r, row in enumerate([("Sheet", "What it shows", "Answer to look for"), *guide] if guide else [], 3):
        for c, x in enumerate(row, 1):
            info.cell(row=r, column=c, value=x).font = BOLD if r == 3 else Font()
        if r > 3:
            info.cell(row=r, column=1).hyperlink = f"#'{row[0]}'!A1"
            info.cell(row=r, column=1).font = Font(color="0563C1", underline="single")
    if guide:
        widths(info, {"A": 16, "B": 74, "C": 66})


def set_axis(ax, title, scale):
    ax.title, ax.delete = title, False
    if scale:
        ax.scaling.min, ax.scaling.max, ax.majorUnit = scale


def pick_list(ws, cells, items):
    from openpyxl.worksheet.datavalidation import DataValidation
    dv = DataValidation(type="list", formula1='"' + ",".join(items) + '"', allow_blank=True, showErrorMessage=True)
    ws.add_data_validation(dv)
    dv.add(cells)


def section_9():
    paper_1()
    paper_2()


def paper_1():
    from openpyxl.chart import BarChart, Reference
    from openpyxl.worksheet.datavalidation import DataValidation
    from make_excel_advanced_section9 import bookings, BOOK_BOLD, PRICES, SUMMARY, SUMMARY_FX, NIGHT, NIGHT_FX, WHATIF, PLAN
    steps = ["AS-style paper: Riverside Open-air Theatre (30 marks, about 50 minutes)",
             "The marks are in brackets. All the data is made up.",
             "Task 1: the booking sheet (10 marks). Use the Bookings sheet. Fill in D4:I13 with formulas.",
             "1. Show: the text before the dash. (2)",
             "2. Zone: the last letter. (1)",
             "3. Day: Weekend for Saturday and Sunday, else Weekday. (2)",
             "4. Price: a two-way lookup on the Prices sheet. (2)",
             "5. Discount: 20% for 10 or more seats, 10% for 6 to 9, else 0. (2)",
             "6. Cost: the cost after the discount. (1)",
             "Task 2: the summary (6 marks). Use the Bookings sheet.",
             "7. In B17:D19, show the number of seats for each show and zone. Use one formula with mixed references, and copy it. (3)",
             "8. In D21, work out the total cost. (1)",
             "9. In D22, show the largest weekday booking: the most seats in one booking. (1)",
             "10. In D23, count the weekend bookings with 6 seats or more. (1)",
             "Task 3: the chart (4 marks). Use A16:D19 on the Bookings sheet.",
             "11. Make a comparative column chart of the seats for each show, with one series for each zone. If the shows are in the legend, use Switch Row/Column. (1)",
             "12. Title: Seats booked by show and zone. (1)",
             "13. Axis titles: Show and Seats. Show a legend. (1)",
             "14. Scale: 0 to 12, with an interval of 2. (1)",
             "Task 4: the model for one night (3 marks). Use the Night sheet, and formulas with cell references.",
             "15. B11 income, and B12 variable costs. (1)",
             "16. B13 fixed costs: the licence, the stage and the pay for all the staff. (1)",
             "17. B14 total costs, and B15 profit. (1)",
             "Task 5: what if? (4 marks). Use the Night sheet.",
             "18. Rainy night: type 120 tickets in B3. Type the profit in B17. (1)",
             "19. Sunny night: type 240 tickets in B3. Type the profit in B18. (1)",
             "20. Go back to 180 tickets. Which ticket price gives a profit of $640? Use Goal Seek. (2)",
             "Task 6: make it safe (3 marks)",
             "21. On the Night sheet, B3 takes whole numbers from 0 to 300. Use the Stop style, with an input message and an error message. (1)",
             "22. Unlock only B3:B4 and protect the sheet. Do not use a password. (1)",
             "23. On the Test plan sheet, choose the type of data and the result for 300 and 301 tickets. (1)",
             "Save your work: Ctrl + S (Mac: Command + S)."]
    guide = [("Bookings", "Task 1: the formulas in D4:I13", "The first cost is 48 and the last one is 81"), ("Bookings", "Task 2: the summary in B17:D19 and D21:D23", "551.80, 8 and 4"), ("Bookings", "Task 3: the chart, beside the list", "Three groups of columns, with F, M and B in the legend"),
             ("Night", "Task 4: the formulas in B11:B15", "At 180 tickets and $11, the profit was 280"), ("Night", "Task 5: the two profits, and the price from Goal Seek", "-290, 850 and a price of 13"),
             ("Night", "Task 6: the rule on B3, and the protected sheet (no password)", "Only B3 and B4 can be changed"), ("Test plan", "Task 6: the test data", "300 is extreme and accepted. 301 is abnormal and rejected")]
    for answer in (False, True):
        wb = Workbook()
        info, book, prices, night, plan = wb.active, wb.create_sheet("Bookings"), wb.create_sheet("Prices"), wb.create_sheet("Night"), wb.create_sheet("Test plan")
        task_sheet(info, steps, "Task ", guide if answer else None)
        list_sheet(book, bookings(answer) | SUMMARY | (SUMMARY_FX if answer else {}), BOOK_BOLD + ["A15", "A16", "B16", "C16", "D16"])
        put(prices, PRICES, ("A1", "A3", "B3", "C3"))
        put(night, NIGHT | WHATIF | (NIGHT_FX | {"B4": "13", "B17": "-290", "B18": "850"} if answer else {}), ("A1", "A15"))
        put(plan, PLAN | ({"B2": "Extreme", "C2": "Accepted", "B3": "Abnormal", "C3": "Rejected"} if answer else {}), ("A1", "B1", "C1"))
        pick_list(plan, "B2:B3", ["Normal", "Extreme", "Abnormal"])
        pick_list(plan, "C2:C3", ["Accepted", "Rejected"])
        for r in range(4, 14):
            book[f"H{r}"].number_format = "0%"
            book[f"I{r}"].number_format = "0.00"
        book["D21"].number_format = "0.00"
        widths(book, dict(zip("ABCDEFGHI", (14, 12, 8, 11, 8, 11, 8, 10, 10))))
        widths(prices, {"A": 16, "B": 11, "C": 11})
        widths(night, {"A": 26, "B": 11})
        widths(plan, {"A": 14, "B": 14, "C": 12})
        if answer:
            ch = BarChart()
            ch.type, ch.grouping, ch.title, ch.height, ch.width = "col", "clustered", "Seats booked by show and zone", 8.5, 16
            ch.add_data(Reference(book, min_col=2, max_col=4, min_row=16, max_row=19), titles_from_data=True)
            ch.set_categories(Reference(book, min_col=1, min_row=17, max_row=19))
            set_axis(ch.x_axis, "Show", None)
            set_axis(ch.y_axis, "Seats", (0, 12, 2))
            ch.legend.position = "b"
            book.add_chart(ch, "K3")
            dv = DataValidation(type="whole", operator="between", formula1="0", formula2="300", allow_blank=True, errorStyle="stop", showErrorMessage=True, errorTitle="Tickets sold", error="There is room for 300 guests. Type a whole number from 0 to 300.",
                                showInputMessage=True, promptTitle="Tickets sold", prompt="Type a whole number from 0 to 300.")
            night.add_data_validation(dv)
            dv.add("B3")
            night["B3"].protection = night["B4"].protection = Protection(locked=False)
            night.protection.sheet = True
        wb.calculation.fullCalcOnLoad = True
        name = f"section-9-paper-1-{'model-answer' if answer else 'practice'}.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


def paper_2():
    """The practice workbook has no Harbour sheet: learners import section-9-harbour.txt themselves."""
    from datetime import datetime
    from openpyxl.chart import BarChart, LineChart, Reference
    from make_excel_advanced_section9 import HARBOUR, HILL_RAW, HILL_ROWS, JOB_HEAD, JOBS, KG_FX, SHARE_FX, WEIGHTS, WEIGHT_FX, KINDS_HEAD, KINDS, THIRD, THIRD_FX, REASONS, jobs, filled, table
    (OUT / "section-9-harbour.txt").write_text("\r\n".join(HARBOUR) + "\r\n", encoding="utf-8", newline="")
    nh = len(HILL_RAW) + 1
    steps = ["A Level-style paper: Fix-It Cafe (30 marks, about 50 minutes)",
             "Two repair cafes, Harbour and Hill, mend things for free or for a small donation. The marks are in brackets. All the data is made up.",
             "Task 1: import (4 marks). In Excel, open section-9-harbour.txt (File > Open, file type Text Files). The dates have the day first.",
             "1. Choose the right delimiter. (1)",
             "2. Keep the zeros in the Job numbers. (1)",
             "3. Make sure that every Date has the right day and month. (1)",
             "4. Do not import the Notes column. (1)",
             "Then right-click the sheet tab, choose Move or Copy, and move the sheet into this workbook. Name the sheet Harbour.",
             "Task 2: clean and combine (5 marks). Use the Hill sheet.",
             f"5. Split C2:C{nh} into Kind (column C) and Item (column D), with no extra spaces. (2)",
             "6. Change Comp to Computer. Do not change the other cells. (1)",
             "7. One job is in the list twice. Remove the duplicate, so that 8 jobs are left. (1)",
             "8. Copy the 8 rows under the list on the Harbour sheet, so that it has 16 jobs. (1)",
             "Task 3: formulas (5 marks). Use the Harbour sheet. The Weights sheet has a usual weight for each kind.",
             "9. Type Weight (kg) in H1. In H2:H17, show the weight for each kind. If the kind is not on the Weights sheet, show: No weight (3)",
             "10. In D19, use SUMIFS to add up the weight of the fixed items. (1)",
             "11. In D20, work out the share of jobs that were fixed. (1)",
             "Task 4: pivot table (5 marks)",
             "12. On a new sheet, make a pivot table of the 16 jobs. Put Kind in Rows (1) and Branch in Columns (1).",
             "13. Show the Count of Job in Values. (1)",
             "14. Put Result in Filters and show only Fixed. (1)",
             "15. Which branch fixed more? Type its name in J2 on the Harbour sheet. (1)",
             "Task 5: combination chart (5 marks). Use the Kinds sheet.",
             "16. Show Jobs as columns, and Average minutes as a line on the secondary axis. (2)",
             "17. Primary axis: 0 to 5, interval 1. Secondary axis: 0 to 75, interval 15. (1)",
             "18. Title: Jobs and repair time. (1)",
             "19. Axis titles: Kind, Jobs and Average minutes. (1)",
             "Task 6: a model for a third cafe (6 marks). Use the Third cafe sheet.",
             "20. In B17:D19, show the money left for every number of jobs and every donation. Type one formula with mixed references in B17, and copy it. (3)",
             "21. Use Goal Seek to find how many jobs the cafe needs to break even at a donation of $4. (2)",
             "22. Click A22 and choose one reason why the forecast could be wrong. (1)",
             "Save your work as an Excel Workbook: Ctrl + S (Mac: Command + S)."]
    guide = [("Harbour", "Tasks 1 and 2: the imported list, with the 8 Hill jobs under it", "16 jobs, and job numbers with their zeros"), ("Hill", "Task 2: the clean list", "8 jobs, and Computer in full"), ("Harbour", "Task 3: the formulas in H2:H17, D19 and D20", "33 kg and 81.25%. The garden lamp has no weight"),
             ("Fixed jobs", "Task 4: the pivot table. The answer is in J2 on the Harbour sheet", "Hill, 7 to 6"), ("Kinds", "Task 5: the combination chart", "The line uses the axis on the right"),
             ("Third cafe", "Task 6: the what-if table, Goal Seek and the reason", "72 jobs a month to break even")]
    heads = [f"{c}1" for c in "ABCDEFGH"]
    wide = dict(zip("ABCDEFGHIJ", (8, 12, 18, 11, 10, 11, 10, 13, 4, 12)))
    for answer in (False, True):
        wb = Workbook()
        info = wb.active
        task_sheet(info, steps, "Task ", guide if answer else None)
        if answer:
            har = wb.create_sheet("Harbour")
            list_sheet(har, jobs(JOBS) | {"H1": "Weight (kg)", "J1": "Fixed more", "J2": "Hill", "A19": "Weight of the fixed items (kg)", "A20": "Share of jobs that were fixed", "D19": KG_FX, "D20": SHARE_FX} | filled("H", WEIGHT_FX, 2, 17), heads + ["J1"])
            har["D20"].number_format = "0.00%"
            widths(har, wide)
        hill, weights, kinds, third = (wb.create_sheet(n) for n in ("Hill", "Weights", "Kinds", "Third cafe"))
        list_sheet(hill, jobs(HILL_ROWS if answer else HILL_RAW), heads)
        widths(hill, wide)
        put(weights, WEIGHTS, heads)
        widths(weights, {"A": 13, "B": 13})
        put(kinds, table(KINDS_HEAD, KINDS), heads)
        widths(kinds, {"A": 13, "B": 8, "C": 17})
        put(third, THIRD | (THIRD_FX | {"B3": "72", "A22": REASONS[0]} if answer else {}), ("A1", "A12", "A15", "A16", "B16", "C16", "D16"))
        pick_list(third, "A22", REASONS)
        widths(third, {"A": 34, "B": 9, "C": 9, "D": 9})
        if answer:
            rows = [[r[0], datetime.strptime(r[1], "%d/%m/%Y"), r[2], r[3], int(r[4]), r[5], r[6]] for r in JOBS]
            add_pivot(wb.create_sheet("Fixed jobs"), pivot_cache("Harbour", "A1:G17", JOB_HEAD, rows), JOB_HEAD, rows, 3, 2, (0, "count"), 6, (5, "Fixed"))
            bars, line, cats = BarChart(), LineChart(), Reference(kinds, min_col=1, min_row=2, max_row=6)
            bars.type, bars.grouping, bars.title, bars.height, bars.width = "col", "clustered", "Jobs and repair time", 8.5, 16
            bars.add_data(Reference(kinds, min_col=2, min_row=1, max_row=6), titles_from_data=True)
            line.add_data(Reference(kinds, min_col=3, min_row=1, max_row=6), titles_from_data=True)
            bars.set_categories(cats)
            line.set_categories(cats)
            set_axis(bars.x_axis, "Kind", None)
            set_axis(bars.y_axis, "Jobs", (0, 5, 1))
            set_axis(line.y_axis, "Average minutes", (0, 75, 15))
            line.y_axis.axId, line.y_axis.crosses, line.y_axis.majorGridlines = 200, "max", None   # the secondary axis, as in section_8
            line.x_axis.axId, line.x_axis.crossAx, line.x_axis.delete, line.y_axis.crossAx = 500, 200, True, 500
            line.series[0].graphicalProperties.line.solidFill, line.series[0].smooth = "ED7D31", False
            bars += line
            bars.legend.position = "b"
            kinds.add_chart(bars, "E2")
        wb.calculation.fullCalcOnLoad = True
        name = f"section-9-paper-2-{'model-answer' if answer else 'practice'}.xlsx"
        wb.save(OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    want = sys.argv[1:] or ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    for n in want:
        globals()[f"section_{n}"]()
