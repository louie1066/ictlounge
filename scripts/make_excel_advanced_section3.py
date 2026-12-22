"""Builds content/excel-advanced/section-3.json (Excel Advanced, Section 3 Dates and Times). Run: python3 scripts/make_excel_advanced_section3.py
Diagrams: scripts/make_excel_advanced_diagrams.py 3. Notes: scripts/make_excel_advanced_notes3.py. Practice files: scripts/make_excel_advanced_practice.py 3.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 8: insert, extract and calculate with date and time (DATE, TIME, WEEKDAY, DAY, MONTH,
YEAR), and date and time formats. All data and tasks are original. The key word cards (T) and Remember sentences (REM) are as Mark approved them on
22 Dec 2026: do not reword them. The engine's date functions were compared with LibreOffice (22 Dec 2026).
Microsoft support pages: WEEKDAY counts Sunday as 1 unless a return type is given; a time is a fraction of a day; a negative time shows as number signs;
[h]:mm shows more than 24 hours. Dates are typed day first, as in Excel with UK region settings."""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, col, balance  # noqa: E402
from make_excel_advanced_section2 import grid, one, fn, down, filled, table  # noqa: E402

DMY = "dd/mm/yyyy"


# ---------- Dates, times and checks ----------
def serial(text):
    """"14/03/2027" -> 46460"""
    d, m, y = (int(x) for x in text.split("/"))
    return (date(y, m, d) - date(1899, 12, 30)).days


def clock(text):
    """"9:30" -> the part of a day"""
    h, m = (int(x) for x in text.split(":"))
    return (h * 60 + m) / 1440


def dates(cells, days, label=None):
    """Every cell holds a formula that gives this date. Messages show dates, not serial numbers."""
    return grid(cells, one([serial(d) for d in days]), label or f"{cells} holds formulas that give the right dates") | {"show": DMY}


def times(cells, list_, show="hh:mm"):
    return grid(cells, one([clock(t) for t in list_]), f"{cells} holds formulas that give the right times") | {"show": show}


def shown(cells, rows, label):
    return fix(chk("shown", cells, label, "{got}.", is_=[[r] for r in rows]))


def look(cells, code):
    """Starting formats: {"B2": {"nf": "custom", "code": code}}, or a named format such as number"""
    f = {"nf": code} if code in ("general", "number", "currency", "shortdate", "longdate", "time") else {"nf": "custom", "code": code}
    return {k: dict(f) for k in cells}


# ---------- Key word cards and Remember sentences, as approved (22 Dec 2026) ----------
T = {
    "Serial number": ("The number Excel stores for a date. It goes up by 1 each day.", "14/03/2027 is 46460", "46460"),
    "Text date": ("A date that Excel treats as text, so it cannot calculate with it.", "\u201c14th March 2027\u201d", None),
    "DAY": ("Gives the day of the month, from 1 to 31.", "=DAY(A2) gives 14", "DAY"),
    "MONTH": ("Gives the month as a number, from 1 to 12.", "=MONTH(A2) gives 3", "MONTH"),
    "YEAR": ("Gives the year as four digits.", "=YEAR(A2) gives 2027", "YEAR"),
    "DATE": ("Makes a date from a year, a month and a day.", "=DATE(2027,3,14)", "DATE"),
    "Roll over": ("When a month or day is too big, Excel moves on to the next year or month.", "=DATE(2027,14,1) gives 01/02/2028", "14"),
    "WEEKDAY": ("Gives the day of the week as a number.", "=WEEKDAY(A2)", "WEEKDAY"),
    "Return type": ("The part of WEEKDAY that sets which day is number 1.", "=WEEKDAY(A2,2)", ",2"),
    "Custom format": ("A format you build yourself from code letters.", "dd/mm/yyyy", None),
    "dddd": ("Shows the full name of the day.", "Sunday", None),
    "mmm": ("Shows the first three letters of the month.", "Mar", None),
    "Time value": ("A time stored as part of a day.", "12:00 is 0.5", "0.5"),
    "TIME": ("Makes a time from hours, minutes and seconds.", "=TIME(9,30,0)", "TIME"),
    "Duration": ("How long something lasts.", "09:00 to 16:30 is 7:30", "7:30"),
    "Decimal hours": ("Hours written as an ordinary number.", "7:30 is 7.5 hours", "7.5"),
    "[h]:mm": ("A format that shows totals of more than 24 hours.", "37:30", None),
    "Night shift": ("Work that starts on one day and ends on the next.", "22:00 to 06:00", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "A date is a number, so you can add days to it or subtract one date from another.",
       "End date minus start date leaves out the first day. Add 1 to count both days.",
       "If DAY, MONTH or YEAR shows #VALUE!, check whether the date is text.",
       "DAY, MONTH and YEAR give ordinary numbers, not dates.",
       "If the answer looks like a date in 1900, change the cell\u2019s format to General.",
       "The order in DATE is always year, month, day.",
       "To move to the next month, add 1 to the month inside DATE.",
       "Day 0 gives the last day of the month before.",
       "WEEKDAY counts Sunday as 1 unless you add a return type.",
       "With return type 2, Monday is 1 and Sunday is 7.",
       "With return type 2, a number above 5 means the weekend.",
       "A format changes how a date looks. It does not change the number stored.",
       "d shows 5, dd shows 05, ddd shows Fri and dddd shows Friday.",
       "One whole day is 1, so one hour is 1/24.",
       "Type a colon in a time: 9:30, not 9.30.",
       "To add 45 minutes, add TIME(0,45,0).",
       "Finish time minus start time gives the hours worked.",
       "Multiply by 24 to turn a time into decimal hours before you work out pay.",
       "If a shift passes midnight, add 1 to the finish time.",
       "Use [h]:mm for a total of more than 24 hours."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
REGION_BOX = {"path": "Windows: Settings > Time & language > Language & region",
              "note": "This page reads dates day first: 14/03/2027 is 14 March. Your computer\u2019s region settings decide the order in Excel. With US settings, type the month first."}
PARTS_BOX = {"path": "Formulas > Function Library > Date & Time",
             "note": "This menu lists every date and time function. <strong>TODAY()</strong> gives today\u2019s date. Its answer changes each day, so this course does not use it in tasks."}
DATE_BOX = {"path": "Formulas > Function Library > Date & Time > DATE",
            "note": "The box calls the three parts <strong>Year</strong>, <strong>Month</strong> and <strong>Day</strong>. Always type the year with four digits."}
WEEKDAY_BOX = {"path": "Formulas > Function Library > Date & Time > WEEKDAY",
               "note": "When you type the comma after the date, Excel shows a list of return types. Choose <strong>2</strong> for Monday to Sunday."}
CUSTOM_BOX = {"path": "Home > Number > More Number Formats > Custom", "win": "Ctrl + 1", "mac": "Command + 1",
              "note": "Type the code in the <strong>Type</strong> box and look at the <strong>Sample</strong>. Then click <strong>OK</strong>."}
TIME_BOX = {"path": "Formulas > Function Library > Date & Time > TIME",
            "note": "The same menu has <strong>HOUR</strong> and <strong>MINUTE</strong>, which take a time apart, and <strong>NOW()</strong>, which gives the date and time now."}
HOURS_BOX = {"path": "Home > Number > More Number Formats > Custom",
             "note": "Type <strong>[h]:mm</strong> in the <strong>Type</strong> box. The square brackets tell Excel not to start again at 0 after 24 hours."}
EXAM_LOOK = {"exam": True, "title": "Exam tip: format or function?",
             "note": "Read the question carefully. If it says <strong>format</strong> the date to show the day, use a custom format. If it says <strong>extract</strong> the day, use a function."}
EXAM_PAY = {"exam": True, "title": "Exam tip: check one row by hand",
            "note": "If someone works 8 hours at $10 an hour, the pay must be $80. If your answer is about $3, you forgot to multiply by 24."}

DT = {"fill": True, "adv": ["f4", "dates"]}
H = ["A1", "B1", "C1", "D1", "E1"]
WD = {"A": 104, "B": 104, "C": 104, "D": 104}

# ---------- The exam workbook (all made up): name, date the shift starts, start, finish ----------
SHIFTS = [("Amina", "26/11/2027", "16:00", "21:30"), ("Bruno", "27/11/2027", "09:00", "17:00"), ("Chika", "27/11/2027", "21:00", "02:00"), ("Dario", "28/11/2027", "10:00", "16:30"),
          ("Amina", "30/11/2027", "07:00", "12:15"), ("Elsa", "03/12/2027", "22:30", "06:30"), ("Bruno", "04/12/2027", "12:00", "20:00"), ("Dario", "06/12/2027", "08:45", "15:00")]
LAST = 3 + len(SHIFTS)
TOT, WK, WE = LAST + 1, LAST + 3, LAST + 4   # the rows of the totals and the two rates
R_HEADS = {"A1": "Ice Rink Rota", "A3": "Name", "B3": "Date", "C3": "Start", "D3": "Finish", "E3": "Day", "F3": "Weekend?", "G3": "Pay date", "H3": "Hours", "I3": "Rate", "J3": "Pay",
           f"A{TOT}": "Total", f"A{WK}": "Weekday rate", f"A{WE}": "Weekend rate"}
R_ONE = {"E": "=B{r}", "F": '=IF(WEEKDAY(B{r},2)>5,"Yes","No")', "G": "=DATE(YEAR(B{r}),MONTH(B{r})+1,5)"}
R_TWO = {"H": "=(IF(D{r}<C{r},D{r}+1,D{r})-C{r})*24", "I": f'=IF(F{{r}}="Yes",$B${WE},$B${WK})', "J": "=H{r}*I{r}"}
R_TOTAL = {f"H{TOT}": f"=SUM(H4:H{LAST})", f"J{TOT}": f"=SUM(J4:J{LAST})"}
R_FMT = {f"B{WK}": {"nf": "currency"}, f"B{WE}": {"nf": "currency"}} | look(col("H", 4, TOT), "number") | look(col("I", 4, LAST) + col("J", 4, TOT), "currency")
NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WDAY = [(serial(d) - 2) % 7 for _, d, _, _ in SHIFTS]   # 0 is Monday
HOURS = [round((clock(b) + (clock(b) < clock(a)) - clock(a)) * 24, 6) for _, _, a, b in SHIFTS]
RATE = [15 if w > 4 else 12 for w in WDAY]
PAY = [h * r for h, r in zip(HOURS, RATE)]
PAYDAY = [("05/12/2027" if "/11/" in d else "05/01/2028") for _, d, _, _ in SHIFTS]


def rota(one_=False, two_=False):
    """The Ice Rink Rota cells. one_, two_: with the formulas of part 1 and part 2."""
    cells = dict(R_HEADS) | {f"B{WK}": "12", f"B{WE}": "15"}
    for r, row in enumerate(SHIFTS, 4):
        cells |= {f"{c}{r}": v for c, v in zip("ABCD", row)}
    for on, part in ((one_, R_ONE), (two_, R_TWO)):
        if on:
            for c, f in part.items():
                cells |= filled(c, f, 4, LAST)
    return cells | (R_TOTAL if two_ else {})


R_BOLD = list(R_HEADS)
R_W = {"A": 116, "B": 100, "C": 60, "D": 64, "E": 96, "F": 96, "G": 100, "H": 64, "I": 72, "J": 84}


def lessons():
    out = []

    # ---------- Lesson 1: How Excel stores dates ----------
    out.append({
        "id": "how-excel-stores-dates", "title": "How Excel Stores Dates",
        "summary": "See the number behind every date, count days correctly and spot a date that is really text.",
        "steps": [
            {"type": "learn", "title": "The number behind the date",
             "html": "<p>A date looks like words and signs, but Excel keeps it as a whole number.</p><!--term-->"
                     "<p>See it for yourself. Click <strong>A2</strong>. In the <strong>Number format</strong> list above the sheet, choose <strong>General</strong>. Then choose <strong>Short date</strong> to change it back.</p>",
             "terms": [term("Serial number")],
             "image": img("date-serial-numbers", "Three days in a row with their serial numbers. 13 March 2027 is 46459, 14 March 2027 is 46460 and 15 March 2027 is 46461. Each day adds 1"),
             "sheet": sheet(table(["Date"], [["14/03/2027"], ["15/03/2027"], ["25/12/2027"]]), 3, 5, bold=H[:1], widths=WD, target=["A2"], **DT),
             "after": "<p>A2 shows <strong>46460</strong>. Day 1 was 1 January 1900, and Excel has counted up ever since. Only the look of the cell changed.</p>",
             "excel": REGION_BOX},
            {"type": "quiz", "ask": "Excel stores 14/03/2027 as 46460. Which number does it store for 16/03/2027?",
             "options": ["46462", "46461", "46460.2", "16032027"], "answer": 0, "explain": "Each day adds 1. The 16th is two days after the 14th, so add 2."},
            {"type": "learn", "title": "Add days to a date",
             "html": "<p>A bill must be paid within 30 days. In <strong>B2</strong>, type <strong>=A2+30</strong> and fill down.</p>",
             "sheet": sheet(table(["Bill date", "Pay by"], [["14/03/2027"], ["20/04/2027"], ["10/12/2027"]]), 3, 5, bold=H[:2], widths=WD, target=col("B", 2, 4), **DT),
             "after": "<p>The first bill must be paid by <strong>13/04/2027</strong>. Excel knows how many days each month has, so you do not need to count them.</p>",
             "cheat": [{"code": "=A2+30", "say": "The date 30 days after A2"}],
             "remember": rem(1)},
            {"type": "learn", "title": "Count the days",
             "html": "<p>A camp starts on Monday 3 May and ends on Friday 7 May. That is <strong>5</strong> days of camp.</p>"
                     "<p>In <strong>C2</strong>, type <strong>=B2-A2</strong>. Then try <strong>=B2-A2+1</strong> in <strong>D2</strong>.</p>",
             "sheet": sheet(table(["Starts", "Ends", "End \u2212 start", "Days of camp"], [["03/05/2027", "07/05/2027"]]), 4, 4, bold=H[:4], widths=WD | {"D": 120}, target=["C2", "D2"], **DT),
             "after": "<p>C2 shows <strong>4</strong>, because Friday is 4 days after Monday. D2 shows <strong>5</strong>, because it counts Monday as well.</p>",
             "cheat": [{"code": "=B2-A2+1", "say": "Days from A2 to B2, counting both"}],
             "remember": rem(2)},
            {"type": "quiz", "title": "Predict the result", "ask": "A festival starts on 10/06/2027 (A2) and ends on 12/06/2027 (B2). What does =B2-A2+1 show?",
             "options": ["3", "2", "1", "13/06/2027"], "answer": 0, "explain": "12 \u2212 10 is 2. Add 1 to count the first day too: the 10th, 11th and 12th."},
            {"type": "learn", "title": "A date that is not a date",
             "html": "<p>Column B should show the next day. Look at <strong>B3</strong>.</p><!--term-->"
                     "<p>Excel does not know what <strong>14th</strong> means, so it keeps the whole cell as text. Type <strong>14/03/2027</strong> in <strong>A3</strong> to fix it.</p>",
             "terms": [term("Text date")],
             "sheet": sheet(table(["Date", "Next day"], [["12/03/2027"], ["14th March 2027"], ["20/03/2027"]]) | filled("B", "=A{r}+1", 2, 4), 3, 5, bold=H[:2], widths={"A": 128, "B": 104}, open=["A3"], target=["A3"], fmt=look(col("B", 2, 4), "shortdate"), **DT),
             "after": "<p>B3 now shows <strong>15/03/2027</strong>. There is another clue: real dates sit on the <strong>right</strong> of a cell and text sits on the <strong>left</strong>. In the next lesson you will meet DAY, MONTH and YEAR. They show the same error when a date is text.</p>",
             "remember": rem(3)},
            {"type": "fill", "ask": "A2 holds the first day of a trip and B2 holds the last day. Complete the formulas.",
             "code": ["One week after the trip ends: =[[B2]]+[[7]]", "Days of the trip, counting both ends: =B2[[-]]A2+[[1]]"], "extra": ["A2", "+", "30"],
             "explain": "One week is 7 days. For the number of days, subtract the dates and add 1 for the first day."},
            {"type": "code", "title": "Your turn: library loans",
             "html": "<p>A library lends each item for <strong>21 days</strong>.</p><ol><li>In <strong>C2:C5</strong>, work out the date each item is due back.</li>"
                     "<li>In <strong>E2:E5</strong>, work out how many days late each item came back.</li></ol>",
             "sheet": sheet(table(["Item", "Borrowed", "Due back", "Returned", "Days late"], [["Atlas", "01/02/2027", "", "22/02/2027"], ["Novel", "15/02/2027", "", "13/03/2027"], ["Comic", "20/12/2027", "", "11/01/2028"], ["DVD", "10/02/2028", "", "05/03/2028"]]),
                            5, 6, bold=H, widths={"A": 72, "B": 100, "C": 100, "D": 100, "E": 84}, target=col("C", 2, 5) + col("E", 2, 5), **DT),
             "hint": "Due back is the borrowed date plus 21. Days late is the returned date minus the due date.",
             "checks": [dates("C2:C5", ["22/02/2027", "08/03/2027", "10/01/2028", "02/03/2028"]), grid("E2:E5", one([0, 5, 1, 3]))],
             "solution": down("C", "=B{r}+21", 2, 5) + down("E", "=D{r}-C{r}", 2, 5)},
            {"type": "code", "title": "Find the mistake: a day is missing",
             "html": "<p>A holiday club charges for every day, with the first and the last day included. The day camp on row 2 runs from Monday to Friday, but the sheet says 4 days.</p><p>Fix <strong>C2:C4</strong>.</p>",
             "sheet": sheet(table(["First day", "Last day", "Days"], [["05/07/2027", "09/07/2027"], ["12/07/2027", "13/07/2027"], ["19/07/2027", "30/07/2027"]]) | filled("C", "=B{r}-A{r}", 2, 4), 4, 5, bold=H[:3], widths=WD, open=col("C", 2, 4), target=col("C", 2, 4), **DT),
             "hint": "The formula leaves out the first day. Add it back.",
             "checks": [grid("C2:C4", one([5, 2, 12]))],
             "solution": down("C", "=B{r}-A{r}+1", 2, 4)},
        ]})

    # ---------- Lesson 2: DAY, MONTH and YEAR ----------
    odd = sheet(table(["Date", "Day"], [["14/03/2027"], ["25/12/2027"]]) | filled("B", "=DAY(A{r})", 2, 3), 3, 4, bold=H[:2], widths=WD, target=["B2", "B3"], fmt=look(["B2", "B3"], "shortdate"), **DT)
    out.append({
        "id": "day-month-and-year", "title": "DAY, MONTH and YEAR",
        "summary": "Take a date apart, so that you can count, sort or compare by month or year.",
        "steps": [
            {"type": "learn", "title": "Take a date apart",
             "html": "<p>LEFT and RIGHT do not work on dates, because the cell really holds a number such as 46460. Use these three functions instead.</p><!--term--><!--term--><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=DAY(A2)</strong>. In <strong>C2</strong>, type <strong>=MONTH(A2)</strong>. In <strong>D2</strong>, type <strong>=YEAR(A2)</strong>. Fill each one down.</p>",
             "terms": [term("DAY"), term("MONTH"), term("YEAR")],
             "image": img("day-month-year", "The date 14/03/2027 in cell A2 split into three numbers: DAY gives 14, MONTH gives 3 and YEAR gives 2027"),
             "sheet": sheet(table(["Date", "Day", "Month", "Year"], [["14/03/2027"], ["05/11/2026"], ["25/12/2027"]]), 4, 5, bold=H[:4], widths={"A": 104}, target=[k for c in "BCD" for k in col(c, 2, 4)], **DT),
             "excel": PARTS_BOX,
             "after": "<p>Row 2 shows <strong>14</strong>, <strong>3</strong> and <strong>2027</strong>. The month is 3, not 03 or March.</p>",
             "cheat": [{"code": "=DAY(A2)", "say": "The day of the month, 1 to 31"}, {"code": "=MONTH(A2)", "say": "The month, 1 to 12"}, {"code": "=YEAR(A2)", "say": "The year, with 4 digits"}],
             "remember": rem(4)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds 09/10/2027 (day first). What does =MONTH(A2) show?",
             "options": ["10", "9", "October", "2027"], "answer": 0, "explain": "The day comes first, so this is 9 October. MONTH gives the number 10, not the name."},
            {"type": "learn", "title": "A very old date",
             "html": "<p>The formulas in column B are right, but the answers look like dates in the year 1900. The cells have a <strong>date format</strong>, so Excel shows 14 as day number 14.</p>"
                     "<p>Drag over <strong>B2:B3</strong>. In the <strong>Number format</strong> list, choose <strong>General</strong>.</p>",
             "sheet": odd,
             "after": "<p>Now you see <strong>14</strong> and <strong>25</strong>. Nothing was wrong with the formulas.</p>",
             "remember": rem(5)},
            {"type": "quiz", "ask": "A2 holds 31/12/2026 and B2 holds 01/01/2027. What does =YEAR(B2)-YEAR(A2) show?",
             "options": ["1", "0", "365", "2"], "answer": 0, "explain": "2027 \u2212 2026 is 1, although only one day has passed. This formula compares the year numbers. It does not count full years."},
            {"type": "learn", "title": "Count by month",
             "html": "<p>How many bookings are in March? Column C already holds each month number. Now COUNTIF can count them.</p>"
                     "<p>In <strong>C7</strong>, type <strong>=COUNTIF(C2:C6,3)</strong>.</p>",
             "sheet": sheet(table(["Booking", "Date", "Month"], [["Party", "06/03/2027"], ["Concert", "17/04/2027"], ["Wedding", "20/03/2027"], ["Quiz night", "02/03/2028"], ["Dance", "11/09/2027"]]) | {"A7": "In March"} | filled("C", "=MONTH(B{r})", 2, 6), 4, 8, bold=H[:3] + ["A7"], widths={"A": 96, "B": 104}, target=["C7"], **DT),
             "after": "<p>The answer is <strong>3</strong>. One of them is in March 2028. If you need one year only, make a year column too and use COUNTIFS.</p>",
             "cheat": [{"code": "=COUNTIF(C2:C6,3)", "say": "How many month numbers are 3 (March)"}]},
            {"type": "fill", "ask": "A2 holds 23/08/2027. Complete the formulas.",
             "code": ["8: =[[MONTH]](A2)", "2027: =[[YEAR]](A2)", "23: =[[DAY]](A2)"], "extra": ["DATE", "LEFT"],
             "explain": "Each function gives one part of the date as an ordinary number."},
            {"type": "code", "title": "Your turn: whale sightings",
             "html": "<p>A boat crew writes down the date of every whale they see.</p><ol><li>In <strong>C2:C6</strong>, show the month number.</li><li>In <strong>D2:D6</strong>, show the year.</li>"
                     "<li>In <strong>D7</strong>, count the sightings in <strong>2027</strong>.</li></ol>",
             "sheet": sheet(table(["Whale", "Date", "Month", "Year"], [["Humpback", "18/07/2026"], ["Minke", "02/05/2027"], ["Humpback", "29/06/2027"], ["Fin", "30/09/2026"], ["Minke", "11/07/2027"]]) | {"A7": "In 2027"}, 4, 8, bold=H[:4] + ["A7"], widths={"A": 100, "B": 104}, target=col("C", 2, 6) + col("D", 2, 7), **DT),
             "hint": "Use MONTH and YEAR on column B. Then use COUNTIF on column D and look for 2027.",
             "checks": [fn("C2", "MONTH"), grid("C2:C6", one([7, 5, 6, 9, 7])), fn("D2", "YEAR"), grid("D2:D6", one([2026, 2027, 2027, 2026, 2027])), val("D7", 3, formula=True)],
             "solution": down("C", "=MONTH(B{r})", 2, 6) + down("D", "=YEAR(B{r})", 2, 6) + ["D7: =COUNTIF(D2:D6,2027)"]},
            {"type": "code", "title": "Find the mistake: month 30?",
             "html": "<p>Column B should show the <strong>month</strong> of each birthday, but one answer is 30. A year has only 12 months.</p><p>Fix <strong>B2:B4</strong>.</p>",
             "sheet": sheet(table(["Birthday", "Month"], [["30/01/2012"], ["07/08/2011"], ["12/12/2012"]]) | filled("B", "=DAY(A{r})", 2, 4), 3, 5, bold=H[:2], widths=WD, open=col("B", 2, 4), target=col("B", 2, 4), **DT),
             "hint": "The formula takes out the wrong part of the date.",
             "checks": [fn("B2", "MONTH"), grid("B2:B4", one([1, 8, 12]))],
             "solution": down("B", "=MONTH(A{r})", 2, 4)},
        ]})

    # ---------- Lesson 3: DATE ----------
    out.append({
        "id": "date-build-a-date", "title": "DATE: Build a Date",
        "summary": "Put a year, a month and a day together, move to the next month or year, and find the last day of a month.",
        "steps": [
            {"type": "learn", "title": "Three numbers make a date",
             "html": "<p>Sometimes the day, the month and the year are in different cells. DATE puts them together.</p><!--term-->"
                     "<p>In <strong>D2</strong>, type <strong>=DATE(C2,B2,A2)</strong> and fill down. Look at the order: the year comes first.</p>",
             "terms": [term("DATE")],
             "sheet": sheet(table(["Day", "Month", "Year", "Date"], [["14", "3", "2027"], ["1", "9", "2027"], ["29", "2", "2028"]]), 4, 5, bold=H[:4], widths={"D": 104}, target=col("D", 2, 4), **DT),
             "excel": DATE_BOX,
             "after": "<p>D2 shows <strong>14/03/2027</strong>. It is a real date, so you can add days to it or change its format.</p>",
             "cheat": [{"code": "=DATE(2027,3,14)", "say": "14 March 2027"}],
             "remember": rem(6)},
            {"type": "quiz", "ask": "Which formula makes the date 5 October 2027?",
             "options": ["=DATE(2027,10,5)", "=DATE(5,10,2027)", "=DATE(2027,5,10)", "=DATE(5/10/2027)"], "answer": 0, "explain": "DATE wants the year, then the month, then the day, with commas between them."},
            {"type": "learn", "title": "The same day next month",
             "html": "<p>Adding 30 days does not always give the same day next month, because months have different lengths. Take the date apart, add 1 to the month and build it again.</p>"
                     "<p>In <strong>B2</strong>, type <strong>=DATE(YEAR(A2),MONTH(A2)+1,DAY(A2))</strong> and fill down.</p><!--term-->",
             "terms": [term("Roll over")],
             "image": img("date-roll-over", "The formula DATE(2027,14,1). Month 12 is December 2027, month 13 is January 2028 and month 14 is February 2028, so the answer is 01/02/2028"),
             "sheet": sheet(table(["Date", "Next month"], [["14/03/2027"], ["20/12/2027"], ["31/01/2027"]]), 3, 5, bold=H[:2], widths=WD, target=col("B", 2, 4), **DT),
             "after": "<p>In row 3 the month is 12 + 1 = 13, so Excel moves on to January 2028. In row 4 there is no 31 February, so Excel counts on to <strong>03/03/2027</strong>. Take care with days after the 28th.</p>",
             "cheat": [{"code": "=DATE(YEAR(A2),MONTH(A2)+1,DAY(A2))", "say": "One month after A2"}],
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the result", "ask": "What does =DATE(2027,13,1) give?",
             "options": ["1 January 2028", "1 December 2027", "13 January 2027", "#NUM!"], "answer": 0, "explain": "Month 12 is December 2027. Month 13 rolls over to January of the next year."},
            {"type": "learn", "title": "The last day of a month",
             "html": "<p>Some months end on the 30th, some on the 31st, and February changes. Here is a trick: ask for <strong>day 0</strong> of the next month. Excel goes back one day from the 1st.</p>"
                     "<p>In <strong>B2</strong>, type <strong>=DATE(YEAR(A2),MONTH(A2)+1,0)</strong> and fill down.</p>",
             "sheet": sheet(table(["Date", "Month ends"], [["14/03/2027"], ["09/02/2027"], ["05/02/2028"]]), 3, 5, bold=H[:2], widths=WD, target=col("B", 2, 4), **DT),
             "after": "<p>February ends on the 28th in 2027 and on the 29th in 2028, which is a leap year. Excel works this out for you.</p>",
             "cheat": [{"code": "=DATE(YEAR(A2),MONTH(A2)+1,0)", "say": "The last day of the month in A2"}],
             "remember": rem(8)},
            {"type": "fill", "ask": "A2 holds a date. Complete the formula for the first day of the next month.",
             "code": ["=DATE([[YEAR]](A2),[[MONTH]](A2)[[+1]],[[1]])"], "extra": ["DAY", "0", "31"],
             "explain": "Keep the year, add 1 to the month, and use 1 for the day."},
            {"type": "code", "title": "Your turn: museum passes",
             "html": "<p>A museum pass lasts for <strong>one year</strong>. The museum sends a reminder on the <strong>1st day of the month</strong> in which the pass ends.</p>"
                     "<ol><li>In <strong>C2:C5</strong>, work out the same day and month in the <strong>next year</strong>.</li><li>In <strong>D2:D5</strong>, use the date in column C to work out the reminder date.</li></ol><p>Use <strong>DATE</strong> in both columns.</p>",
             "sheet": sheet(table(["Pass", "Starts", "Ends", "Reminder"], [["P-31", "08/01/2027"], ["P-32", "19/02/2027"], ["P-33", "30/06/2027"], ["P-34", "24/12/2027"]]), 4, 6, bold=H[:4], widths={"A": 64} | {c: 104 for c in "BCD"}, target=col("C", 2, 5) + col("D", 2, 5), **DT),
             "hint": "For the end date, add 1 to YEAR(B2) and keep the month and the day. For the reminder, keep the year and month of C2 and use 1 for the day.",
             "checks": [fn("C2", "DATE"), dates("C2:C5", ["08/01/2028", "19/02/2028", "30/06/2028", "24/12/2028"]), fn("D2", "DATE"), dates("D2:D5", ["01/01/2028", "01/02/2028", "01/06/2028", "01/12/2028"])],
             "solution": down("C", "=DATE(YEAR(B{r})+1,MONTH(B{r}),DAY(B{r}))", 2, 5) + down("D", "=DATE(YEAR(C{r}),MONTH(C{r}),1)", 2, 5)},
            {"type": "code", "title": "Find the mistake: a date from long ago",
             "html": "<p>Column D should join the day, the month and the year. Row 2 should be 6 April 2027, but the dates are about 100 years too early.</p><p>Fix <strong>D2:D4</strong>.</p>",
             "sheet": sheet(table(["Day", "Month", "Year", "Date"], [["6", "4", "2027"], ["17", "10", "2027"], ["3", "1", "2028"]]) | filled("D", "=DATE(A{r},B{r},C{r})", 2, 4), 4, 5, bold=H[:4], widths={"D": 104}, open=col("D", 2, 4), target=col("D", 2, 4), fmt=look(col("D", 2, 4), "shortdate"), **DT),
             "hint": "The cells are in the order day, month, year. What order does DATE want?",
             "checks": [fn("D2", "DATE"), dates("D2:D4", ["06/04/2027", "17/10/2027", "03/01/2028"])],
             "solution": down("D", "=DATE(C{r},B{r},A{r})", 2, 4)},
        ]})

    # ---------- Lesson 4: WEEKDAY ----------
    week = [["14/03/2027"], ["15/03/2027"], ["19/03/2027"], ["20/03/2027"]]
    out.append({
        "id": "weekday-which-day-is-it", "title": "WEEKDAY: Which Day Is It?",
        "summary": "Find the day of the week from a date, and use it in an IF to treat weekends differently.",
        "steps": [
            {"type": "learn", "title": "A number for each day",
             "html": "<p>Shops, trains and swimming pools often have different prices or times at the weekend. First you need to know which day a date falls on.</p><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=WEEKDAY(A2)</strong> and fill down.</p>",
             "terms": [term("WEEKDAY")],
             "sheet": sheet(table(["Date", "Day number"], week), 3, 6, bold=H[:2], widths=WD, target=col("B", 2, 5), **DT), "excel": WEEKDAY_BOX,
             "after": "<p>14 March 2027 is a Sunday, so B2 shows <strong>1</strong>. Monday is 2, Friday is 6 and Saturday is 7.</p>",
             "cheat": [{"code": "=WEEKDAY(A2)", "say": "1 is Sunday, 7 is Saturday"}],
             "remember": rem(9)},
            {"type": "quiz", "ask": "A2 holds the date of a Tuesday. What does =WEEKDAY(A2) show?",
             "options": ["3", "2", "Tuesday", "4"], "answer": 0, "explain": "Without a return type, Sunday is 1, Monday is 2 and Tuesday is 3."},
            {"type": "learn", "title": "Start the week on Monday",
             "html": "<p>With the first method, Saturday is 7 and Sunday is 1, so the weekend is split. You can change where the count starts.</p><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=WEEKDAY(A2,2)</strong> and fill down.</p>",
             "terms": [term("Return type")],
             "image": img("weekday-numbers", "Two rows of day numbers. With WEEKDAY(A2), Sunday is 1 and Saturday is 7. With WEEKDAY(A2,2), Monday is 1, Saturday is 6 and Sunday is 7"),
             "sheet": sheet(table(["Date", "Day number"], week), 3, 6, bold=H[:2], widths=WD, target=col("B", 2, 5), **DT),
             "after": "<p>Sunday is now <strong>7</strong>, Monday is 1, Friday is 5 and Saturday is 6. The two weekend days are together at the end.</p>",
             "cheat": [{"code": "=WEEKDAY(A2,2)", "say": "1 is Monday, 7 is Sunday"}],
             "remember": rem(10)},
            {"type": "quiz", "ask": "=WEEKDAY(A2,2) shows 5. Which day is it?",
             "options": ["Friday", "Thursday", "Saturday", "Wednesday"], "answer": 0, "explain": "With return type 2, Monday is 1, so Friday is 5."},
            {"type": "learn", "title": "Is it the weekend?",
             "html": "<p>Now put WEEKDAY inside an IF. Saturday is 6 and Sunday is 7, so test for a number <strong>above 5</strong>.</p>"
                     "<p>In <strong>B2</strong>, type <strong>=IF(WEEKDAY(A2,2)&gt;5,\"Weekend\",\"Weekday\")</strong> and fill down.</p>",
             "sheet": sheet(table(["Date", "Type of day"], week), 3, 6, bold=H[:2], widths=WD, target=col("B", 2, 5), **DT),
             "after": "<p>The 14th (Sunday) and the 20th (Saturday) are at the weekend.</p>",
             "cheat": [{"code": "=IF(WEEKDAY(A2,2)>5,\"Weekend\",\"Weekday\")", "say": "Tests for Saturday or Sunday"}],
             "remember": rem(11)},
            {"type": "fill", "ask": "A2 holds a date. Complete the formula that shows Closed on Mondays and Open on other days.",
             "code": ["=IF([[WEEKDAY]](A2,[[2]])=[[1]],\"Closed\",\"Open\")"], "extra": ["DAY", "7"],
             "explain": "With return type 2, Monday is number 1."},
            {"type": "code", "title": "Your turn: swimming pool prices",
             "html": "<p>A pool charges <strong>$9</strong> at the weekend and <strong>$6</strong> on other days.</p><ol><li>In <strong>B2:B6</strong>, show the day number, with Monday as 1.</li><li>In <strong>C2:C6</strong>, use IF to show the price.</li></ol>",
             "sheet": sheet(table(["Visit", "Day number", "Price"], [["02/07/2027"], ["03/07/2027"], ["04/07/2027"], ["05/07/2027"], ["10/07/2027"]]), 4, 7, bold=H[:3], widths=WD, target=col("B", 2, 6) + col("C", 2, 6), fmt=look(col("C", 2, 6), "currency"), **DT),
             "hint": "Use WEEKDAY with return type 2 in column B. In column C, test whether B2 is above 5.",
             "checks": [fn("B2", "WEEKDAY"), grid("B2:B6", one([5, 6, 7, 1, 6])), fn("C2", "IF"), grid("C2:C6", one([6, 9, 9, 6, 9]))],
             "solution": down("B", "=WEEKDAY(A{r},2)", 2, 6) + down("C", "=IF(B{r}>5,9,6)", 2, 6)},
            {"type": "code", "title": "Find the mistake: Friday is not the weekend",
             "html": "<p>16 July 2027 is a Friday, 17 July is a Saturday and 18 July is a Sunday. The sheet says that Friday is at the weekend and Sunday is not.</p><p>Fix <strong>B2:B5</strong>.</p>",
             "sheet": sheet(table(["Date", "Weekend?"], [["16/07/2027"], ["17/07/2027"], ["18/07/2027"], ["19/07/2027"]]) | filled("B", '=IF(WEEKDAY(A{r})>5,"Yes","No")', 2, 5), 3, 6, bold=H[:2], widths=WD, open=col("B", 2, 5), target=col("B", 2, 5), **DT),
             "hint": "The test >5 works only when Monday is number 1. Which part of WEEKDAY is missing?",
             "checks": [fn("B2", "WEEKDAY"), grid("B2:B5", one(["No", "Yes", "Yes", "No"]))],
             "solution": down("B", '=IF(WEEKDAY(A{r},2)>5,"Yes","No")', 2, 5)},
        ]})

    # ---------- Lesson 5: Date formats ----------
    mar = [["05/03/2027"], ["14/03/2027"], ["01/11/2027"]]
    out.append({
        "id": "date-formats", "title": "Date Formats",
        "summary": "Build your own date format from code letters, to show the name of the day or the month.",
        "steps": [
            {"type": "learn", "title": "Build your own format",
             "html": "<p>Short date and Long date are ready-made. With code letters you can choose exactly what to show: <strong>d</strong> for the day, <strong>m</strong> for the month and <strong>y</strong> for the year.</p><!--term-->"
                     "<p>Drag over <strong>A2:A4</strong> and click <strong>Custom\u2026</strong> above the sheet. Type <strong>d mmmm yyyy</strong>, look at the sample, and click <strong>OK</strong>.</p>",
             "terms": [term("Custom format")],
             "sheet": sheet(table(["Date"], mar), 3, 5, bold=H[:1], widths={"A": 156}, target=col("A", 2, 4), **DT), "excel": CUSTOM_BOX,
             "after": "<p>A2 shows <strong>5 March 2027</strong>. Click the cell and look at the formula bar: the date you typed is still there.</p>",
             "remember": rem(12)},
            {"type": "learn", "title": "Names of days and months",
             "html": "<p>One or two letters give a number. Three or four letters give a name.</p><!--term--><!--term-->"
                     "<p>Columns B and C hold copies of the date. Give <strong>B2:B4</strong> the custom format <strong>dddd</strong> and give <strong>C2:C4</strong> the custom format <strong>mmm</strong>.</p>",
             "terms": [term("dddd"), term("mmm")],
             "image": img("date-format-codes", "The code letters for Friday 5 March 2027. d gives 5, dd gives 05, ddd gives Fri and dddd gives Friday. m gives 3, mm gives 03, mmm gives Mar and mmmm gives March"),
             "sheet": sheet(table(["Date", "Day", "Month"], mar) | filled("B", "=A{r}", 2, 4) | filled("C", "=A{r}", 2, 4), 4, 5, bold=H[:3], widths=WD, target=col("B", 2, 4) + col("C", 2, 4), fmt=look(col("B", 2, 4) + col("C", 2, 4), "shortdate"), **DT),
             "after": "<p>Row 2 shows <strong>Friday</strong> and <strong>Mar</strong>. Both cells still hold the number 46451.</p>",
             "cheat": [{"code": "dddd", "say": "Custom format: the day\u2019s full name"}, {"code": "mmm", "say": "Custom format: a short month name"}],
             "remember": rem(13), "excel": EXAM_LOOK},
            {"type": "quiz", "ask": "Which code shows a date as Mon 3 May 2027?",
             "options": ["ddd d mmm yyyy", "dddd dd mmm yyyy", "d ddd m yyyy", "ddd dd mm yy"], "answer": 0, "explain": "Three letters give a short name: Mon and May. One d gives 3 with no 0 in front, and yyyy gives all four digits."},
            {"type": "quiz", "ask": "A2 holds 14/03/2027 and its format is dddd, so it shows Sunday. What does =A2=\"Sunday\" give?",
             "options": ["FALSE", "TRUE", "Sunday", "#VALUE!"], "answer": 0, "explain": "The cell only looks like the word Sunday. It holds the number 46460. To test the day, use WEEKDAY."},
            {"type": "fill", "ask": "The date is 5 March 2027, a Friday. Complete the format codes.",
             "code": ["05/03/2027: [[dd]]/mm/yyyy", "Friday 5 March: [[dddd]] d [[mmmm]]", "Mar 27: [[mmm]] yy"], "extra": ["d", "mm", "ddd"],
             "explain": "Two letters keep the 0 in front. Three letters give a short name and four letters give the full name."},
            {"type": "code", "title": "Your turn: a cinema poster",
             "html": "<p>A cinema wants the dates to be easy to read. Columns B and C hold copies of the date. Change only the <strong>formats</strong>.</p>"
                     "<ol><li>In <strong>B2:B5</strong>, show the full name of the day, such as <strong>Friday</strong>.</li><li>In <strong>C2:C5</strong>, show the day and the full month, such as <strong>7 May</strong>.</li></ol>",
             "sheet": sheet(table(["Date", "Day", "Poster date"], [["07/05/2027"], ["08/05/2027"], ["02/06/2027"], ["21/09/2027"]]) | filled("B", "=A{r}", 2, 5) | filled("C", "=A{r}", 2, 5), 4, 6, bold=H[:3], widths={"A": 104, "B": 104, "C": 128}, target=col("B", 2, 5) + col("C", 2, 5), fmt=look(col("B", 2, 5) + col("C", 2, 5), "shortdate"), **DT),
             "hint": "Drag over the cells and click Custom\u2026. The code for a full name has four letters. For 7 May you need one d, a space and the code for the full month.",
             "checks": [shown("B2:B5", ["Friday", "Saturday", "Wednesday", "Tuesday"], "B2:B5 shows the full name of the day"), shown("C2:C5", ["7 May", "8 May", "2 June", "21 September"], "C2:C5 shows dates such as 7 May")],
             "solution": ["Format B2:B5: Custom dddd", "Format C2:C5: Custom d mmmm"]},
            {"type": "code", "title": "Find the mistake: the month comes first",
             "html": "<p>A club in Kenya writes the day first, but someone used a format with the month first. 4 June looks like 6 April, and some dates look impossible.</p>"
                     "<p>Change the format of <strong>B2:B4</strong>, so that the dates look like <strong>04/06/2027</strong> for 4 June.</p>",
             "sheet": sheet(table(["Match", "Date"], [["Home", "04/06/2027"], ["Away", "18/06/2027"], ["Final", "30/06/2027"]]), 3, 5, bold=H[:2], widths=WD, target=col("B", 2, 4), fmt=look(col("B", 2, 4), "mm/dd/yyyy"), **DT),
             "hint": "Open Custom\u2026 and look at the code. Swap the dd and the mm. Short date works too.",
             "checks": [shown("B2:B4", ["04/06/2027", "18/06/2027", "30/06/2027"], "B2:B4 shows the day first")],
             "solution": ["Format B2:B4: Custom dd/mm/yyyy"]},
        ]})

    # ---------- Lesson 6: Times and TIME ----------
    out.append({
        "id": "times-and-the-time-function", "title": "Times and the TIME Function",
        "summary": "See how Excel stores a time as part of a day, build a time from numbers and add minutes to it.",
        "steps": [
            {"type": "learn", "title": "A time is part of a day",
             "html": "<p>A whole day is 1. So a time is a number between 0 and 1.</p><!--term-->"
                     "<p>Drag over <strong>B2:B5</strong> and choose <strong>Number</strong> in the Number format list. Then type a time of your own in <strong>A5</strong>, such as <strong>9:30</strong>.</p>",
             "terms": [term("Time value")],
             "image": img("time-part-of-a-day", "A bar that shows one whole day. 00:00 is 0, 06:00 is 0.25, 12:00 is 0.5, 18:00 is 0.75 and the end of the day is 1"),
             "sheet": sheet(table(["Time", "The same time"], [["06:00"], ["12:00"], ["18:00"], ["21:00"]]) | filled("B", "=A{r}", 2, 5), 3, 6, bold=H[:2], widths={"A": 84, "B": 132}, open=["A5"], target=["A5"] + col("B", 2, 5), fmt=look(col("B", 2, 5), "hh:mm"), **DT),
             "after": "<p>06:00 is a quarter of a day, so it is <strong>0.25</strong>. 12:00 is half a day, and 18:00 is three quarters.</p>",
             "remember": rem(14, 15)},
            {"type": "quiz", "ask": "Excel stores a time as 0.75. What time is it?",
             "options": ["18:00", "07:50", "07:30", "09:00"], "answer": 0, "explain": "0.75 is three quarters of a day. 24 \u00d7 0.75 = 18 hours, so it is 18:00."},
            {"type": "learn", "title": "Build a time",
             "html": "<p>If the hours and minutes are in different cells, TIME puts them together.</p><!--term-->"
                     "<p>In <strong>C2</strong>, type <strong>=TIME(A2,B2,0)</strong> and fill down. The last part is the seconds.</p>",
             "terms": [term("TIME")],
             "sheet": sheet(table(["Hours", "Minutes", "Time"], [["9", "30"], ["14", "5"], ["23", "59"]]), 4, 5, bold=H[:3], target=col("C", 2, 4), **DT), "excel": TIME_BOX,
             "after": "<p>C3 shows <strong>2:05 PM</strong>. Excel picks a format with AM and PM. For the 24-hour clock, use the custom format <strong>hh:mm</strong>.</p>",
             "cheat": [{"code": "=TIME(9,30,0)", "say": "9 hours, 30 minutes, 0 seconds"}]},
            {"type": "learn", "title": "Add minutes to a time",
             "html": "<p>Each lesson lasts 45 minutes. You cannot type <strong>+45</strong>, because that would add 45 <strong>days</strong>. Use TIME to make 45 minutes first.</p>"
                     "<p>In <strong>B2</strong>, type <strong>=A2+TIME(0,45,0)</strong> and fill down.</p>",
             "sheet": sheet(table(["Starts", "Ends"], [["08:30"], ["09:20"], ["11:50"]]), 3, 5, bold=H[:2], target=col("B", 2, 4), **DT),
             "after": "<p>The first lesson ends at <strong>09:15</strong>. Excel moves on to the next hour by itself.</p>",
             "cheat": [{"code": "=A2+TIME(0,45,0)", "say": "45 minutes after the time in A2"}],
             "remember": rem(16)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds 10:30. What does =A2+TIME(1,15,0) show in a cell with the format hh:mm?",
             "options": ["11:45", "10:45", "11:15", "25:30"], "answer": 0, "explain": "TIME(1,15,0) is 1 hour and 15 minutes. 10:30 plus 1:15 is 11:45."},
            {"type": "fill", "ask": "A2 holds the start time of a match. Complete the formulas.",
             "code": ["90 minutes later: =A2+TIME([[0]],[[90]],0)", "2 hours earlier: =A2[[-]]TIME([[2]],0,0)"], "extra": ["24", "+", "9"],
             "explain": "TIME turns 90 minutes into 1 hour and 30 minutes for you. The hours come first."},
            {"type": "code", "title": "Your turn: film times",
             "html": "<p>Column C holds the length of each film in minutes. In <strong>D2:D5</strong>, work out when each film <strong>ends</strong>. Use <strong>TIME</strong>.</p>",
             "sheet": sheet(table(["Film", "Starts", "Minutes", "Ends"], [["Deep Snow", "13:15", "95"], ["Lost Key", "15:00", "120"], ["Moon Bus", "17:40", "88"], ["Old Oak", "20:05", "134"]]), 5, 6, bold=H[:4], widths={"A": 100}, target=col("D", 2, 5), **DT),
             "hint": "Start with B2 and add TIME. The minutes are in C2, and the hours and seconds are 0.",
             "checks": [fn("D2", "TIME"), times("D2:D5", ["14:50", "17:00", "19:08", "22:19"])],
             "solution": down("D", "=B{r}+TIME(0,C{r},0)", 2, 5)},
            {"type": "code", "title": "Find the mistake: fifteen minutes later",
             "html": "<p>A gym wants every class to open its doors <strong>15 minutes before</strong> the start. Column C shows ####### because the answers are below zero.</p><p>Fix <strong>C2:C4</strong>.</p>",
             "sheet": sheet(table(["Class", "Starts", "Doors open"], [["Yoga", "07:00"], ["Boxing", "12:10"], ["Dance", "18:30"]]) | filled("C", "=B{r}-15", 2, 4), 4, 5, bold=H[:3], widths={"C": 96}, open=col("C", 2, 4), target=col("C", 2, 4), fmt=look(col("C", 2, 4), "hh:mm"), **DT),
             "hint": "The formula takes away 15 days. Use TIME to make 15 minutes.",
             "checks": [fn("C2", "TIME"), times("C2:C4", ["6:45", "11:55", "18:15"])],
             "solution": down("C", "=B{r}-TIME(0,15,0)", 2, 4)},
        ]})

    # ---------- Lesson 7: Hours worked ----------
    five = [["Mon", "09:00", "16:30"], ["Tue", "09:00", "16:30"], ["Wed", "08:30", "16:00"], ["Thu", "10:00", "17:30"], ["Fri", "09:00", "16:30"]]
    out.append({
        "id": "hours-worked", "title": "Hours Worked",
        "summary": "Work out how long a shift lasts, turn it into decimal hours for pay, and handle totals over 24 hours and night shifts.",
        "steps": [
            {"type": "learn", "title": "How long is the shift?",
             "html": "<p>Times are numbers, so you can subtract them.</p><!--term--><p>In <strong>D2</strong>, type <strong>=C2-B2</strong> and fill down.</p>",
             "terms": [term("Duration")],
             "sheet": sheet(table(["Name", "Start", "Finish", "Worked"], [["Ravi", "09:00", "16:30"], ["Lena", "08:15", "12:00"], ["Otto", "13:30", "18:20"]]), 5, 5, bold=H[:4], target=col("D", 2, 4), fmt=look(col("D", 2, 4), "h:mm"), **DT),
             "after": "<p>Ravi worked <strong>7:30</strong>, which means 7 hours and 30 minutes. It looks like a time of day, but it is a length of time.</p>",
             "cheat": [{"code": "=C2-B2", "say": "Finish time minus start time"}],
             "remember": rem(17)},
            {"type": "learn", "title": "Hours you can use for pay",
             "html": "<p>Ravi earns $12 an hour. You cannot multiply 7:30 by 12, because Excel stores 7:30 as part of a day (0.3125).</p><!--term-->"
                     "<p>There are 24 hours in a day, so multiply by 24 first. In <strong>D2</strong>, type <strong>=(C2-B2)*24</strong>. In <strong>E2</strong>, type <strong>=D2*12</strong>. Fill both down.</p>",
             "terms": [term("Decimal hours")],
             "image": img("time-to-decimal-hours", "Finish 16:30 minus start 09:00 gives 7:30, which Excel stores as 0.3125 of a day. Multiplied by 24 it is 7.5 hours. 7.5 hours at $12 an hour is $90"),
             "sheet": sheet(table(["Name", "Start", "Finish", "Hours", "Pay"], [["Ravi", "09:00", "16:30"], ["Lena", "08:15", "12:00"]]), 5, 4, bold=H, target=["D2", "D3", "E2", "E3"], fmt=look(["D2", "D3"], "number") | look(["E2", "E3"], "currency"), **DT),
             "excel": EXAM_PAY,
             "after": "<p>Ravi worked <strong>7.50</strong> hours and earns <strong>$90.00</strong>. In Excel, the answer may look like a time. If it does, change the format to Number.</p>",
             "cheat": [{"code": "=(C2-B2)*24", "say": "Hours worked as an ordinary number"}],
             "remember": rem(18)},
            {"type": "quiz", "ask": "A shift lasts 6:15. How many decimal hours is that?",
             "options": ["6.25", "6.15", "6.5", "0.26"], "answer": 0, "explain": "15 minutes is a quarter of an hour, so it is 6.25 hours, not 6.15."},
            {"type": "learn", "title": "More than 24 hours",
             "html": "<p>This person worked 7 hours and 30 minutes on each of five days. The total should be 37:30, but <strong>D7</strong> shows something else.</p><!--term-->"
                     "<p>The normal format starts again at 0 after each full day. Click <strong>D7</strong>, open <strong>Custom\u2026</strong> and type <strong>[h]:mm</strong>.</p>",
             "terms": [term("[h]:mm")],
             "sheet": sheet(table(["Day", "Start", "Finish", "Worked"], five) | filled("D", "=C{r}-B{r}", 2, 6) | {"A7": "Total", "D7": "=SUM(D2:D6)"}, 5, 8, bold=H[:4] + ["A7"], target=["D7"], fmt=look(col("D", 2, 7), "h:mm"), **DT),
             "excel": HOURS_BOX,
             "after": "<p>D7 changes from 13:30 to <strong>37:30</strong>. The missing part was one full day, which is 24 hours.</p>",
             "cheat": [{"code": "[h]:mm", "say": "Custom format: hours can go above 24"}],
             "remember": rem(20)},
            {"type": "learn", "title": "Work past midnight",
             "html": "<p>Nadia starts at 22:00 and finishes at 06:00 the next day. Now the finish time is <strong>smaller</strong> than the start time.</p><!--term-->"
                     "<p><strong>D3</strong> shows ####### because Excel cannot show a time below zero. Finish is on the next day, so add 1 day, but only when it is needed.</p>"
                     "<p>In <strong>D2</strong>, type <strong>=IF(C2&lt;B2,C2+1,C2)-B2</strong> and fill down.</p>",
             "terms": [term("Night shift")],
             "image": img("night-shift", "A night shift from 22:00 to 06:00 across midnight: 2 hours before midnight and 6 hours after it, 8 hours in all. The formula adds 1 to the finish time because it is on the next day"),
             "sheet": sheet(table(["Name", "Start", "Finish", "Worked"], [["Ravi", "09:00", "16:30"], ["Nadia", "22:00", "06:00"], ["Sven", "19:30", "00:15"]]) | filled("D", "=C{r}-B{r}", 2, 4), 5, 5, bold=H[:4], open=col("D", 2, 4), target=col("D", 2, 4), fmt=look(col("D", 2, 4), "h:mm"), **DT),
             "after": "<p>Nadia worked <strong>8:00</strong> and Sven worked 4:45. Ravi\u2019s answer is still 7:30, so one formula works for every row.</p>",
             "cheat": [{"code": "=IF(C2<B2,C2+1,C2)-B2", "say": "Time worked, also past midnight"}],
             "remember": rem(19)},
            {"type": "quiz", "ask": "Why does the night shift formula add 1 to the finish time?",
             "options": ["1 is one whole day", "1 is one hour", "1 is one minute", "It counts the first hour"], "answer": 0, "explain": "Excel stores times as parts of a day. The finish time is on the next day, so it needs one whole day more."},
            {"type": "fill", "ask": "D2 holds a duration, such as 5:30. The pay is $10 an hour. Complete the formulas.",
             "code": ["Decimal hours: =D2*[[24]]", "Pay: =D2*[[24]]*[[10]]", "To show a total above 24 hours, put the h of h:mm in [[square]] brackets."], "extra": ["60", "round"],
             "explain": "Multiply by 24 to change part of a day into hours. Then multiply by the pay for one hour."},
            {"type": "code", "title": "Your turn: the bakery team",
             "html": "<p>Bakers often start before midnight. They earn <strong>$14</strong> an hour.</p><ol><li>In <strong>D2:D5</strong>, work out the <strong>decimal hours</strong>. One formula must work for every row.</li>"
                     "<li>In <strong>E2:E5</strong>, work out the pay.</li><li>In <strong>E6</strong>, add up the pay.</li></ol>",
             "sheet": sheet(table(["Baker", "Start", "Finish", "Hours", "Pay"], [["Farah", "23:00", "05:30"], ["Goran", "04:00", "11:00"], ["Hye-jin", "21:45", "03:00"], ["Ivo", "05:15", "13:30"]]) | {"A6": "Total"}, 6, 7, bold=H + ["A6"], target=col("D", 2, 5) + col("E", 2, 6), fmt=look(col("D", 2, 5), "number") | look(col("E", 2, 6), "currency"), **DT),
             "hint": "Use IF(C2<B2,C2+1,C2)-B2 in brackets, then multiply by 24. The pay is the hours times 14.",
             "checks": [grid("D2:D5", one([6.5, 7, 5.25, 8.25])), grid("E2:E5", one([91, 98, 73.5, 115.5])), val("E6", 378, formula=True)],
             "solution": down("D", "=(IF(C{r}<B{r},C{r}+1,C{r})-B{r})*24", 2, 5) + down("E", "=D{r}*14", 2, 5) + ["E6: =SUM(E2:E5)"]},
            {"type": "code", "title": "Find the mistake: very low pay",
             "html": "<p>Tessa worked 8 hours at $10 an hour. The sheet says she earned $3.33.</p><p>Fix the pay in <strong>E2:E4</strong>. Do not change column D.</p>",
             "sheet": sheet(table(["Name", "Start", "Finish", "Worked", "Pay"], [["Tessa", "09:00", "17:00"], ["Umar", "10:00", "14:30"], ["Vera", "07:30", "13:15"]]) | filled("D", "=C{r}-B{r}", 2, 4) | filled("E", "=D{r}*10", 2, 4), 6, 5, bold=H, open=col("E", 2, 4), target=col("E", 2, 4), fmt=look(col("D", 2, 4), "h:mm") | look(col("E", 2, 4), "currency"), **DT),
             "hint": "D2 is part of a day, not a number of hours. What do you multiply by to get hours?",
             "checks": [grid("E2:E4", one([80, 45, 57.5]))],
             "solution": down("E", "=D{r}*24*10", 2, 4)},
        ]})

    # ---------- Lesson 8: Quiz and exam task ----------
    in1 = [k for k in R_HEADS if k[0] in "ABCDEFG" and k not in (f"A{TOT}", f"A{WK}", f"A{WE}")]
    p1 = {k: v for k, v in rota().items() if k in in1 or k[0] in "BCD" and k not in (f"B{WK}", f"B{WE}") or k[0] == "A" and int(k[1:]) <= LAST}
    out.append({
        "id": "dates-and-times-exam-task", "title": "Quiz and Exam Task: Ice Rink Rota",
        "summary": "Check the whole section with a quiz, then work out days, hours, pay and pay dates for an ice rink team.",
        "steps": [
            {"type": "learn", "title": "Section 3 in a nutshell",
             "html": "<ul><li>A <strong>date</strong> is a whole number and a <strong>time</strong> is part of a day.</li><li><strong>DAY</strong>, <strong>MONTH</strong> and <strong>YEAR</strong> take a date apart. <strong>DATE</strong> builds one.</li>"
                     "<li><strong>WEEKDAY</strong> with return type 2 counts Monday as 1.</li><li>A <strong>custom format</strong>, such as dddd, changes only the look.</li>"
                     "<li><strong>TIME</strong> builds a time. Multiply a time by <strong>24</strong> to get decimal hours.</li><li>After midnight, add <strong>1</strong> to the finish time.</li></ul>"},
            {"type": "quiz", "ask": "A2 holds 20/12/2027. What does =DATE(YEAR(A2),MONTH(A2)+1,1) give?",
             "options": ["01/01/2028", "01/12/2027", "20/01/2028", "01/01/2027"], "answer": 0, "explain": "Month 12 + 1 is 13, which rolls over to January 2028. The day is 1."},
            {"type": "quiz", "ask": "Which formula is TRUE only for a Saturday or a Sunday?",
             "options": ["=WEEKDAY(A2,2)>5", "=WEEKDAY(A2)>5", "=DAY(A2)>5", "=WEEKDAY(A2,2)<5"], "answer": 0, "explain": "With return type 2, Saturday is 6 and Sunday is 7. DAY gives the day of the month, not the day of the week."},
            {"type": "quiz", "ask": "Which custom format shows 09/08/2027 as Mon 9 Aug?",
             "options": ["ddd d mmm", "dddd d mmmm", "ddd dd mm", "d ddd mmm"], "answer": 0, "explain": "ddd is Mon, d is 9 and mmm is Aug."},
            {"type": "quiz", "ask": "B2 holds 08:00 and C2 holds 14:30. What does =(C2-B2)*24 give?",
             "options": ["6.5", "6.3", "0.27", "156"], "answer": 0, "explain": "The shift is 6 hours and 30 minutes. As decimal hours that is 6.5."},
            {"type": "quiz", "ask": "A total of 40 hours shows as 16:00. What should you do?",
             "options": ["Use the format [h]:mm", "Add 24 to the total", "Use the format hh:mm", "Multiply by 60"], "answer": 0, "explain": "The total is right, but h:mm starts again after 24 hours. The square brackets stop that."},
            {"type": "code", "title": "Exam task, part 1: days and pay dates",
             "html": "<p><strong>Ice Rink Rota.</strong> The sheet shows the date on which each shift <strong>starts</strong>.</p>"
                     f"<ol><li>In <strong>E4:E{LAST}</strong>, enter a formula that copies the date from column B. Format the cells to show only the <strong>full name of the day</strong>.</li>"
                     f"<li>In <strong>F4:F{LAST}</strong>, use a formula to show <strong>Yes</strong> if the date is a Saturday or a Sunday, and <strong>No</strong> if it is not.</li>"
                     f"<li>Staff are paid on the <strong>5th of the next month</strong>. In <strong>G4:G{LAST}</strong>, use a formula to work out the pay date.</li></ol>",
             "sheet": sheet(p1, 7, LAST + 1, bold=in1, widths={k: v for k, v in R_W.items() if k in "ABCDEFG"}, target=[k for c in "EFG" for k in col(c, 4, LAST)], **DT),
             "hint": "Column E is =B4 with the custom format dddd. Column F puts WEEKDAY with return type 2 inside an IF. Column G is a DATE with 1 added to the month and 5 for the day.",
             "checks": [dates(f"E4:E{LAST}", [d for _, d, _, _ in SHIFTS], f"E4:E{LAST} holds formulas that copy the dates"), shown(f"E4:E{LAST}", [NAMES[w] for w in WDAY], f"E4:E{LAST} shows the full name of the day"),
                        fn("F4", "WEEKDAY"), grid(f"F4:F{LAST}", one(["Yes" if w > 4 else "No" for w in WDAY])), fn("G4", "DATE"), dates(f"G4:G{LAST}", PAYDAY)],
             "solution": down("E", R_ONE["E"], 4, LAST) + [f"Format E4:E{LAST}: Custom dddd"] + down("F", R_ONE["F"], 4, LAST) + down("G", R_ONE["G"], 4, LAST)},
            {"type": "code", "title": "Exam task, part 2: hours and pay",
             "html": f"<p>The rates are in <strong>B{WK}</strong> and <strong>B{WE}</strong>. The day on which a shift starts decides the rate for the whole shift. Some shifts end after midnight.</p>"
                     f"<ol><li>In <strong>H4:H{LAST}</strong>, work out the <strong>decimal hours</strong>. One formula must work for every row.</li>"
                     f"<li>In <strong>I4:I{LAST}</strong>, use column F and absolute references to show the correct rate.</li><li>In <strong>J4:J{LAST}</strong>, work out the pay.</li>"
                     f"<li>In <strong>H{TOT}</strong> and <strong>J{TOT}</strong>, add up the hours and the pay.</li></ol>",
             "sheet": sheet(rota(True), 10, WE + 1, bold=R_BOLD, widths=R_W, target=col("H", 4, TOT) + col("I", 4, LAST) + col("J", 4, TOT), fmt=R_FMT | look(col("E", 4, LAST), "dddd") | look(col("G", 4, LAST), "shortdate"), **DT),
             "hint": f"For the hours, add 1 to the finish time when it is smaller than the start time, subtract the start time, then multiply by 24. For the rate, use IF(F4=\"Yes\",$B${WE},$B${WK}).",
             "checks": [grid(f"H4:H{LAST}", one(HOURS)), chk("absolute_ref", "I4", f"I4 uses $B${WE}", f"I4 should use $B${WE} with both $ signs. It has {{got}}.", ref=f"B{WE}"), grid(f"I4:I{LAST}", one(RATE)), grid(f"J4:J{LAST}", one(PAY)),
                        val(f"H{TOT}", sum(HOURS), formula=True), val(f"J{TOT}", sum(PAY), formula=True)],
             "solution": [x for c, f in R_TWO.items() for x in down(c, f, 4, LAST)] + [f"{k}: {v}" for k, v in R_TOTAL.items()]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do both parts of the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-3.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
