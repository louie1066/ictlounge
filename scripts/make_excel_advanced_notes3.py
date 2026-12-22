"""Builds content/excel-advanced/notes-3.json (Excel Advanced, Section 3 notes). Run: python3 scripts/make_excel_advanced_notes3.py  (after make_excel_advanced_section3.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section3.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, col  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section3 import T, REM, REGION_BOX, PARTS_BOX, DATE_BOX, WEEKDAY_BOX, CUSTOM_BOX, TIME_BOX, EXAM_PAY, table, filled, down, look  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-3.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def sh(heads, rows, target, extra=None, **kw):
    cells = table(heads, rows) | (extra or {})
    n = max(int(k[1:]) for k in cells)
    return {"cells": cells, "cols": len(heads) + (len(heads) < 4), "rows": n + 1, "bold": [f"{'ABCDE'[i]}1" for i in range(len(heads))], "fill": True, "adv": ["f4", "dates"], "target": target,
            "widths": {c: 104 for c in "ABCDE"[:len(heads)]}} | kw


def ex(heads, rows, lines, shows, extra=None, **kw):
    """A finished example sheet."""
    return solve(sh(heads, rows, [], extra, **kw), lines, shows)


CONCEPTS = [
    concept("how-excel-stores-dates", "How Excel stores dates",
            "<p>Excel keeps each date as a whole number and counts up by 1 each day. That is why you can calculate with dates.</p>",
            ["Serial number", "Text date"],
            ["Type the date with slashes, such as 14/03/2027.", "Check that it sits on the right side of the cell.", "To move on, add a number of days.", "To count days, subtract the earlier date from the later one.", "Add 1 if both the first and the last day count."],
            REGION_BOX,
            ("A seed diary", "<p>The seeds need 60 days to grow. The last column shows how many days there really were.</p>",
             ex(["Planted", "Ready by", "Picked", "Days"], [["01/03/2027", "", "05/05/2027"], ["10/11/2027", "", "08/01/2028"]], down("B", "=A{r}+60", 2, 3) + down("D", "=C{r}-A{r}", 2, 3), {"B2": "30/04/2027", "D2": "65", "B3": "09/01/2028", "D3": "59"}),
             ["=A2+60 moves on 60 days, over the end of March.", "=C2-A2 counts the days between planting and picking."]),
            [("Typing 3rd May 2027", "Excel cannot read 3rd, so the cell holds text.", "Type 03/05/2027"), ("=A2-B2 with the later date in B2", "The answer is below zero.", "=B2-A2")],
            [task("Easy", "Hotel nights and days", "<p>In <strong>C2:C4</strong>, work out the number of <strong>nights</strong>. In <strong>D2:D4</strong>, work out the number of <strong>days</strong>, with the first and the last day included.</p>",
                  sh(["Arrive", "Leave", "Nights", "Days"], [["09/04/2027", "12/04/2027"], ["28/05/2027", "04/06/2027"], ["30/12/2027", "02/01/2028"]], col("C", 2, 4) + col("D", 2, 4)), down("C", "=B{r}-A{r}", 2, 4) + down("D", "=B{r}-A{r}+1", 2, 4),
                  "<p>There is always one day more than there are nights.</p>", {"C2": "3", "D2": "4", "C3": "7", "D4": "4"})], (1, 2, 3)),
    concept("day-month-and-year", "DAY, MONTH and YEAR",
            "<p>These three functions take a date apart. Use them when you want to count, sort or compare by month or year.</p>",
            ["DAY", "MONTH", "YEAR"],
            ["Choose the part that you need.", "Type the function with the cell inside the brackets, such as =MONTH(A2).", "Fill it down.", "If you see a date in 1900, change the format to General."],
            PARTS_BOX,
            ("Club members", "<p>Each member joined on a different date.</p>", ex(["Joined", "Month", "Year"], [["17/09/2025"], ["02/01/2027"]], down("B", "=MONTH(A{r})", 2, 3) + down("C", "=YEAR(A{r})", 2, 3), {"B2": "9", "C2": "2025", "B3": "1"}), ["September is month 9.", "YEAR gives all four digits."]),
            [("=RIGHT(A2,4) for the year", "The cell holds a number such as 46460, so you get 6460.", "=YEAR(A2)"), ("=MONTH(3)", "MONTH reads a date. The number 3 is 3 January 1900, so the answer is 1.", "=MONTH(A2)")],
            [task("Medium", "Summer or not?", "<p>In <strong>B2:B4</strong>, show <strong>Summer</strong> if the month is after May and before September. Show <strong>Other</strong> if it is not. Use one formula.</p>",
                  sh(["Trip", "Season"], [["12/06/2027"], ["31/05/2027"], ["04/08/2027"]], col("B", 2, 4)), down("B", '=IF(AND(MONTH(A{r})>5,MONTH(A{r})<9),"Summer","Other")', 2, 4),
                  "<p>June, July and August are months 6, 7 and 8. In countries south of the equator, summer is at a different time of year.</p>", {"B2": "Summer", "B3": "Other", "B4": "Summer"})], (4, 5)),
    concept("date-build-a-date", "DATE: build a date",
            "<p>DATE makes a real date from three numbers. The numbers can come from cells, from other functions or from you.</p>",
            ["DATE", "Roll over"],
            ["Write the year first, then the month, then the day.", "To change one part, use YEAR, MONTH and DAY and add to that part.", "For the 1st of the month, use 1 for the day.", "For the last day of the month, add 1 to the month and use 0 for the day."],
            DATE_BOX,
            ("Rent days", "<p>Rent is paid on the 1st of the next month. Column C shows the last day of this month.</p>",
             ex(["Moved in", "First rent", "Month ends"], [["18/04/2027"], ["05/12/2027"]], down("B", "=DATE(YEAR(A{r}),MONTH(A{r})+1,1)", 2, 3) + down("C", "=DATE(YEAR(A{r}),MONTH(A{r})+1,0)", 2, 3), {"B2": "01/05/2027", "C2": "30/04/2027", "B3": "01/01/2028", "C3": "31/12/2027"}),
             ["In row 3 the month is 13, so Excel moves on to January 2028.", "Day 0 is one day before the 1st."]),
            [("=DATE(14,3,2027)", "The parts are in the wrong order.", "=DATE(2027,3,14)"), ("=A2+30 for the same day next month", "Months have 28 to 31 days, so the day changes.", "=DATE(YEAR(A2),MONTH(A2)+1,DAY(A2))")],
            [task("Challenge", "Dentist visits", "<p>The next visit is <strong>6 months</strong> after the last one, on the same day of the month. Work it out in <strong>B2:B4</strong>.</p>",
                  sh(["Last visit", "Next visit"], [["11/02/2027"], ["25/08/2027"], ["07/12/2027"]], col("B", 2, 4)), down("B", "=DATE(YEAR(A{r}),MONTH(A{r})+6,DAY(A{r}))", 2, 4),
                  "<p>August is month 8, and 8 + 6 = 14. Month 14 is February of the next year.</p>", {"B2": "11/08/2027", "B3": "25/02/2028", "B4": "07/06/2028"})], (6, 7, 8)),
    concept("weekday-which-day-is-it", "WEEKDAY: which day is it?",
            "<p>WEEKDAY turns a date into a number from 1 to 7. Put it inside an IF to treat some days differently.</p>",
            ["WEEKDAY", "Return type"],
            ["Type =WEEKDAY( and the cell with the date.", "Add ,2 to make Monday number 1.", "Test the number: above 5 is the weekend.", "Check one row with a real calendar."],
            WEEKDAY_BOX,
            ("Bus times", "<p>The bus has a different timetable at the weekend.</p>", ex(["Date", "Day number", "Timetable"], [["01/10/2027"], ["02/10/2027"]], down("B", "=WEEKDAY(A{r},2)", 2, 3) + down("C", '=IF(B{r}>5,"Weekend","Weekday")', 2, 3), {"B2": "5", "C2": "Weekday", "B3": "6", "C3": "Weekend"}),
             ["1 October 2027 is a Friday, so it is day 5.", "2 October is a Saturday, so it is day 6."]),
            [('=WEEKDAY(A2)="Sunday"', "WEEKDAY gives a number, not a name.", "=WEEKDAY(A2)=1"), ("=WEEKDAY(A2)>5 for the weekend", "Sunday is 1 here, so it is missed, and Friday is 6.", "=WEEKDAY(A2,2)>5")],
            [task("Medium", "Market day", "<p>A market opens only on <strong>Wednesdays</strong>. In <strong>B2:B5</strong>, show <strong>Open</strong> or <strong>Closed</strong>.</p>",
                  sh(["Date", "Market"], [["06/04/2027"], ["07/04/2027"], ["11/04/2027"], ["14/04/2027"]], col("B", 2, 5)), down("B", '=IF(WEEKDAY(A{r},2)=3,"Open","Closed")', 2, 5),
                  "<p>With return type 2, Wednesday is number 3. =WEEKDAY(A2)=4 is right too.</p>", {"B2": "Closed", "B3": "Open", "B4": "Closed", "B5": "Open"})], (9, 10, 11)),
    concept("date-formats", "Date formats",
            "<p>A custom format decides how a date looks. The date in the cell does not change.</p>",
            ["Custom format", "dddd", "mmm"],
            ["Select the cells.", "Open the Custom format box.", "Type the code letters, with the spaces and slashes you want.", "Look at the sample before you click OK."],
            CUSTOM_BOX,
            ("One date, three looks", "<p>Every cell in a row holds the same number.</p>", ex(["Date", "Day", "Short"], [["28/08/2027"], ["01/02/2028"]], down("B", "=A{r}", 2, 3) + down("C", "=A{r}", 2, 3) + ["Format B2:B3: Custom dddd", "Format C2:C3: Custom d mmm yy"], {"B2": "Saturday", "C2": "28 Aug 27", "B3": "Tuesday", "C3": "1 Feb 28"}),
             ["dddd gives the full name of the day.", "d mmm yy gives a short date with a month name."]),
            [("Typing Sunday over the date", "The date is lost, so you cannot sort or calculate with it.", "Keep the date and use dddd"), ("Using mmmm to get Mar", "Four letters give the full name: March.", "mmm")],
            [task("Easy", "Diary headings", "<p>Column B holds a copy of each date. Format <strong>B2:B4</strong> to look like <strong>Tue 09/11</strong>.</p>",
                  sh(["Date", "Heading"], [["09/11/2027"], ["10/11/2027"], ["04/12/2027"]], col("B", 2, 4), filled("B", "=A{r}", 2, 4), fmt=look(col("B", 2, 4), "shortdate")), ["Format B2:B4: Custom ddd dd/mm"],
                  "<p>The code is <strong>ddd dd/mm</strong>. Three letters give Tue, and two letters keep the 0 in 09.</p>", {"B2": "Tue 09/11", "B4": "Sat 04/12"})], (12, 13)),
    concept("times-and-the-time-function", "Times and the TIME function",
            "<p>A time is part of a day, so 12:00 is 0.5. TIME makes a time from hours, minutes and seconds.</p>",
            ["Time value", "TIME"],
            ["Type times with a colon, such as 9:30.", "To build a time, type =TIME(hours,minutes,seconds).", "To move on or back, add or subtract a TIME.", "If you see a decimal such as 0.4, change the format to Time or hh:mm."],
            TIME_BOX,
            ("Baking bread", "<p>The bread needs 1 hour and 20 minutes in the oven.</p>", ex(["In the oven", "Ready"], [["09:50"], ["15:15"]], down("B", "=A{r}+TIME(1,20,0)", 2, 3), {"B2": "11:10", "B3": "16:35"}), ["TIME(1,20,0) is 1 hour, 20 minutes and 0 seconds.", "9:50 plus 1:20 is 11:10."]),
            [("Typing 9.30", "That is the number 9.3, which is more than 9 days.", "Type 9:30"), ("=A2+20 for 20 minutes", "This adds 20 days.", "=A2+TIME(0,20,0)")],
            [task("Medium", "Train delays", "<p>Column B shows how many minutes late each train is. In <strong>C2:C4</strong>, work out the new time.</p>",
                  sh(["Due", "Minutes late", "New time"], [["07:55", "12"], ["10:20", "5"], ["16:48", "75"]], col("C", 2, 4)), down("C", "=A{r}+TIME(0,B{r},0)", 2, 4), "<p>TIME can take 75 minutes. It works out that this is 1 hour and 15 minutes.</p>", {"C2": "08:07", "C3": "10:25", "C4": "18:03"})], (14, 15, 16)),
    concept("hours-worked", "Hours worked",
            "<p>Subtract the start time from the finish time. Then multiply by 24 if you need an ordinary number for pay.</p>",
            ["Duration", "Decimal hours", "[h]:mm", "Night shift"],
            ["Subtract: finish minus start.", "If a shift can pass midnight, use IF to add 1 to the finish time.", "Multiply by 24 to get decimal hours.", "Multiply by the pay for one hour.", "For a long total, use the format [h]:mm."],
            EXAM_PAY,
            ("Security guards", "<p>The first guard works in the day and the second works at night.</p>",
             ex(["Start", "Finish", "Hours", "Pay at $11"], [["08:30", "17:00"], ["20:15", "04:15"]], down("C", "=(IF(B{r}<A{r},B{r}+1,B{r})-A{r})*24", 2, 3) + down("D", "=C{r}*11", 2, 3), {"C2": "8.50", "D2": "$93.50", "C3": "8.00", "D3": "$88.00"}, fmt=look(["C2", "C3"], "number") | look(["D2", "D3"], "currency")),
             ["In row 3 the finish is smaller than the start, so IF adds 1 day.", "The IF is in brackets, so Excel subtracts before it multiplies by 24."]),
            [("7:30 \u00d7 $12 gives $3.75", "7:30 is stored as 0.3125 of a day.", "Multiply by 24 as well: $90"), ("A total of 30 hours shows as 6:00", "The format h:mm starts again after 24 hours.", "Use [h]:mm")],
            [task("Challenge", "Piano practice", "<p>In <strong>C2:C4</strong>, work out how long each practice lasted. In <strong>C5</strong>, add up the times and format the total so that it can go above 24 hours.</p>",
                  sh(["Start", "Finish", "Time"], [["08:00", "17:30"], ["09:15", "18:00"], ["10:30", "19:45"]], col("C", 2, 5), {"A5": "Total"}, fmt=look(col("C", 2, 5), "h:mm")), down("C", "=B{r}-A{r}", 2, 4) + ["C5: =SUM(C2:C4)", "Format C5: Custom [h]:mm"],
                  "<p>The times are 9:30, 8:45 and 9:15. The total is 27:30. With h:mm it would show 3:30.</p>", {"C2": "9:30", "C3": "8:45", "C5": "27:30"})], (17, 18, 19, 20)),
]


def main():
    data = {"title": "Section 3 Notes: Dates and Times",
            "summary": "Notes for Excel Advanced Section 3: how Excel stores dates and times, DATE, DAY, MONTH, YEAR, WEEKDAY and TIME, custom formats and hours worked, with practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-3.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
