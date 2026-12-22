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


if __name__ == "__main__":
    want = sys.argv[1:] or ["1", "2", "3", "4", "5"]
    for n in want:
        globals()[f"section_{n}"]()
