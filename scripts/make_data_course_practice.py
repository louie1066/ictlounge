"""Writes the practice files and model answers of Data Analysis Basic into files/data-course/. Run: python3 scripts/make_data_course_practice.py [section number]   (needs openpyxl)
Every number in a model answer is a formula, or is checked against the data with an assert. All data is made up."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import PageSetupProperties

sys.path.insert(0, str(Path(__file__).resolve().parent))
OUT = Path(__file__).resolve().parent.parent / "files" / "data-course"
BOLD, NOTE, HEAD = Font(bold=True), Font(italic=True, color="1F4E79"), PatternFill("solid", fgColor="E2EFDA")


def rows_to(ws, head, rows, at=1, widths=None):
    for c, h in enumerate(head, 1):
        cell = ws.cell(row=at, column=c, value=h)
        cell.font, cell.fill = BOLD, HEAD
    for r, line in enumerate(rows, at + 1):
        for c, v in enumerate(line, 1):
            ws.cell(row=r, column=c, value=v)
    for c, w in enumerate(widths or [], 1):
        ws.column_dimensions[get_column_letter(c)].width = w


def save(n, title, steps, build, answer_note="Model answer: compare it with your own work. Your formulas can be different if they give the same results."):
    """build(wb, answer) adds the sheets. The first sheet holds the steps, or the note of the model answer."""
    OUT.mkdir(parents=True, exist_ok=True)
    for answer in (False, True):
        wb = Workbook()
        info = wb.active
        info.title = "Task" if not answer else "Read me"
        info.column_dimensions["A"].width = 110
        for r, line in enumerate([title, answer_note] if answer else [title, "All the data is made up. Saltmarsh Bikes is not a real company.", *steps], 1):
            info.cell(row=r, column=1, value=line).font = BOLD if r == 1 else NOTE if r == 2 else Font()
        build(wb, answer)
        for ws in wb:   # each sheet prints on one page across
            ws.sheet_properties.pageSetUpPr = PageSetupProperties()
            ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight, ws.sheet_properties.pageSetUpPr.fitToPage = "landscape", 1, 0, True
        wb.calculation.fullCalcOnLoad = True
        name = f"section-{n}-{'model-answer' if answer else 'practice'}.xlsx"
        wb.save(OUT / name)
        print("wrote", name)


def section_1():
    from data_course_data import BUSY
    head = ["Day", "Start station", "Rider", "Minutes"]

    def build(wb, answer):
        ws, an = wb.create_sheet("Trips"), wb.create_sheet("Answers")
        rows_to(ws, head, BUSY, widths=(9, 16, 12, 11))
        ws.freeze_panes = "A2"
        q = [("Longest trip (minutes)", "=MAX(Trips!D2:D41)"), ("Number of trips", "=COUNT(Trips!D2:D41)"), ("Total minutes", "=SUM(Trips!D2:D41)"), ("Average minutes", "=AVERAGE(Trips!D2:D41)"),
             ("Trips from Harbour", 15), ("Station that needs more bikes on Saturday", "Harbour (11 of 22 trips)"), ("Station that needs more bikes on Sunday", "Park (9 of 18 trips)")]
        rows_to(an, ["Question", "Answer"], [(a, b if answer else None) for a, b in q], widths=(44, 28))
        an["A10"] = "Your sentence for the manager:"
        if answer:
            an["A11"] = "Put more bikes at Harbour on Saturday and at Park on Sunday, because half of the trips start there."
    save(1, "The Busy Weekend: 40 bike trips on one weekend", [
        "1. Look at the Trips sheet. What does one row stand for? Ctrl + Down Arrow takes you to the last row.",
        "2. On the Answers sheet, work out the longest trip, the number of trips, the total and the average. Use formulas.",
        "3. Go back to Trips. Turn on the filter (Data > Sort & Filter > Filter) and count the trips from Harbour.",
        "4. Filter the Day column for Sat. Which station has the most trips? Do the same for Sun.",
        "5. Clear the filter. Write one sentence for the manager in A11 on the Answers sheet.",
        "6. Save your work: Ctrl + S (Mac: Command + S)."], build)


def section_2():
    """60 rows with planted mistakes: names, towns, 4 copies, 3 gaps and 3 ages stored as text. The asserts check the answers."""
    import random
    r = random.Random(22)
    first, last = "Ana Ben Mia Tom Eva Raj Leo Zoe Kai Ida Sam Lily Omar Nina Hugo Amy".split(), "Silva Okoro Chen Reed Lopez Patel Banks Hart Novak Berg Costa Khan".split()
    names = r.sample([f"{a} {b}" for a in first for b in last], 56)
    towns = ["York"] * 24 + ["Bath"] * 18 + ["Leeds"] * 14
    r.shuffle(towns)
    ages = [r.randint(11, 17) for _ in range(56)]
    clean = [[f"S{i:02}", n, t_, a] for i, (n, t_, a) in enumerate(zip(names, towns, ages), 1)]
    for i in (7, 23, 41):
        clean[i][3] = None
    raw = [list(x) for x in clean]
    for i in range(0, 56, 5):
        raw[i][1] = [str.upper, str.lower, lambda x: " " + x, lambda x: x.replace(" ", "  ") + " "][i // 5 % 4](raw[i][1])
    york, bath = [x for x in raw if x[2] == "York"], [x for x in raw if x[2] == "Bath"]
    for x in york[2:20:4]:
        x[2] = "york city"
    for x in bath[1:14:5]:
        x[2] = "Bth"
    text = [x for x in raw if x[3] is not None][4:50:16]
    for x in text:
        x[3] = str(x[3])
    for i in (50, 37, 19, 12):
        raw.insert(i + 5, list(raw[i]))
    assert len(raw) == 60
    known = [x[3] for x in clean if x[3] is not None]
    count = {t_: sum(x[2] == t_ for x in clean) for t_ in ("York", "Bath", "Leeds")}
    assert count == {"York": 24, "Bath": 18, "Leeds": 14} and len(known) == 53

    def build(wb, answer):
        head, w = ["ID", "Name", "Town", "Age"], (8, 20, 14, 8)
        ws = wb.create_sheet("Raw")
        rows_to(ws, head, raw, widths=w)
        if answer:
            rows_to(wb.create_sheet("Clean"), head, clean, widths=w)
        log = wb.create_sheet("Log")
        rows_to(log, ["Where", "What I changed", "Why"], [["Name", "Used =PROPER(TRIM(...)) for the whole column", "Extra spaces and capitals"], ["Town", "york city to York (5 rows), Bth to Bath (3 rows)", "One name for each town"], ["4 rows", "Removed the copies", "The same ID was there twice"],
                                                                           ["Age", "3 ages changed to numbers", "Stored as text"], ["Age", "3 cells left empty", "Nobody knows the age"]] if answer else [], widths=(14, 52, 34))
        an = wb.create_sheet("Answers")
        rows_to(an, ["Question", "Answer"], [[q, f if answer else None] for q, f in (("How many children signed up?", "=COUNTA(Clean!A2:A57)"), ("From York", '=COUNTIF(Clean!C2:C57,"York")'), ("From Bath", '=COUNTIF(Clean!C2:C57,"Bath")'), ("From Leeds", '=COUNTIF(Clean!C2:C57,"Leeds")'),
                                                                               ("Missing ages", "=COUNTBLANK(Clean!D2:D57)"), ("Average age", "=AVERAGE(Clean!D2:D57)"))], widths=(34, 14))
        if answer:
            an["B7"].number_format = "0.0"
    save(2, "The Messy Sign-up List: 60 rows from three phones", [
        "1. Copy the Raw sheet and call the copy Clean. Never change Raw.",
        "2. Tidy the names with TRIM and PROPER in a new column. Copy the column and paste it over the old one as values (Paste Special > Values).",
        "3. There are only three towns: York, Bath and Leeds. Use Find and Replace.",
        "4. Remove the duplicates. The ID tells you which rows are the same child.",
        "5. Find the ages that are stored as text and change them to numbers. Leave the missing ages empty.",
        "6. Write each change on the Log sheet: where, what and why.",
        "7. Fill in the Answers sheet with formulas."], build)


def section_3():
    from data_course_data import MONTH, STATIONS, BIKES
    n = len(MONTH) + 1

    def build(wb, answer):
        ws, an = wb.create_sheet("June"), wb.create_sheet("Stations")
        rows_to(ws, ["Date", "Day", "Station", "Trips"], MONTH, widths=(13, 8, 12, 9))
        for r in range(2, n + 1):
            ws.cell(r, 1).number_format = "dd mmm yyyy"
        ws.freeze_panes = "A2"
        head = ["Station", "Bikes", "Total trips", "Mean per day", "Busiest day", "Quietest day", "Range", "Share", "Trips per bike"]
        T_, S_ = f"June!$D$2:$D${n}", f"June!$C$2:$C${n}"
        rows = []
        for r, s in enumerate(STATIONS, 2):
            f = [f"=SUMIFS({T_},{S_},A{r})", f"=AVERAGEIFS({T_},{S_},A{r})", f"=_xlfn.MAXIFS({T_},{S_},A{r})", f"=_xlfn.MINIFS({T_},{S_},A{r})", f"=E{r}-F{r}", f"=C{r}/$C$6", f"=C{r}/B{r}"]
            rows.append([s, BIKES[s], *(f if answer else [None] * 7)])
        rows_to(an, head, rows + [["Total", "=SUM(B2:B5)", "=SUM(C2:C5)" if answer else None]], widths=(12, 9, 13, 15, 14, 14, 10, 10, 16))
        for r in range(2, 6):
            an.cell(r, 4).number_format, an.cell(r, 8).number_format, an.cell(r, 9).number_format = "0.0", "0.0%", "0.0"
        an["A8"], an["A9"], an["A10"] = "Mean of all the numbers in column D of June", "Median of the same numbers", "Your sentence for the manager:"
        an["D8"], an["D9"] = (f"=AVERAGE(June!D2:D{n})", f"=MEDIAN(June!D2:D{n})") if answer else (None, None)
        an["D8"].number_format = "0.0"
        if answer:
            an["A11"] = "Harbour has the most trips, but Park works hardest: it has the most trips for each bike."
    save(3, "Which Station Works Hardest? Trips for 28 days in June", [
        "1. The June sheet has one row for each day and station. Look at it first.",
        "2. On the Stations sheet, fill in the total (SUMIFS) and the mean per day (AVERAGEIFS).",
        "3. Find the busiest and the quietest day. MAXIFS and MINIFS have the same parts as SUMIFS. Then work out the range.",
        "4. Add up the total in C6. Work out the share of each station. Lock the total with $.",
        "5. Work out the trips per bike.",
        "6. Work out the mean and the median of all the numbers in D8 and D9.",
        "7. Which station works hardest? Write one sentence in A11."], build)


def dates(ws, col, last, first=2):
    for r in range(first, last + 1):
        ws.cell(r, col).number_format = "dd mmm yyyy"


def section_4():
    from data_course_data import JOIN, RIDERS
    n = len(JOIN) + 1

    def build(wb, answer):
        ws, rd, an = wb.create_sheet("Trips"), wb.create_sheet("Riders"), wb.create_sheet("Compare")
        # XLOOKUP and TEXT: Excel stores new functions with the prefix _xlfn.
        extra = lambda r: [f'=_xlfn.XLOOKUP(B{r},Riders!$A$2:$A$81,Riders!$B$2:$B$81,"Unknown")', f'=TEXT(A{r},"ddd")', f'=IF(LEFT(E{r},1)="S","Weekend","Weekday")', f'=IF(C{r}<15,"Short",IF(C{r}<30,"Medium","Long"))']
        rows_to(ws, ["Date", "Rider", "Minutes", "Kind", "Day", "Part of week", "Length"], [[*x, *(extra(r) if answer else [])] for r, x in enumerate(JOIN, 2)], widths=(13, 9, 10, 12, 8, 14, 10))
        dates(ws, 1, n)
        ws.freeze_panes = "A2"
        rows_to(rd, ["Rider", "Kind"], RIDERS, widths=(10, 12))
        K, W, L, M = (f"Trips!${c}$2:${c}${n}" for c in "DFGC")
        lines_ = [("Trips", "=COUNTIFS({K},{c}$1)"), ("Average minutes", "=AVERAGEIFS({M},{K},{c}$1)"), ("Trips on weekdays", '=COUNTIFS({K},{c}$1,{W},"Weekday")'), ("Trips at the weekend", '=COUNTIFS({K},{c}$1,{W},"Weekend")'),
                  ("Short trips", '=COUNTIFS({K},{c}$1,{L},"Short")'), ("Medium trips", '=COUNTIFS({K},{c}$1,{L},"Medium")'), ("Long trips", '=COUNTIFS({K},{c}$1,{L},"Long")')]
        rows_to(an, ["", "Member", "Visitor"], [[a, *([f.format(K=K, W=W, L=L, M=M, c=c) for c in "BC"] if answer else [])] for a, f in lines_], widths=(28, 12, 12))
        an["B3"].number_format = an["C3"].number_format = "0.0"
        an["A10"] = "Trips with an unknown rider"
        an["A12"] = "Your sentence for the manager:"
        if answer:
            an["B10"] = f'=COUNTIF({K},"Unknown")'
            an["A13"] = "Members ride mostly on weekdays, for about 16 minutes. Visitors ride for about 40 minutes, and more than half of their trips are at the weekend. All the long trips with a known rider are by visitors. 6 trips have an unknown rider."
    save(4, "Members and Visitors: 300 trips and 80 riders", [
        "1. The Trips sheet has a rider number. The Riders sheet has the kind of each rider. Which column is the key?",
        "2. In column D of Trips, bring in the kind with XLOOKUP. If a rider is not on the list, show Unknown. (No XLOOKUP in your Excel? Use IFERROR and VLOOKUP with FALSE.)",
        "3. In column E, show the weekday with TEXT and \"ddd\". In column F, show Weekend or Weekday.",
        "4. In column G, make three groups: Short is under 15 minutes, Medium is 15 to under 30, and Long is 30 or more.",
        "5. Fill in the Compare sheet with COUNTIFS and AVERAGEIFS. How many trips have an unknown rider?",
        "6. Do members and visitors use the bikes in different ways? Write one sentence in A13."], build)


def section_5():
    from data_course_data import YEAR, MONTHS, STATIONS
    n = len(YEAR) + 1

    def build(wb, answer):
        ws = wb.create_sheet("Trips")
        rows_to(ws, ["Date", "Month", "Station", "Rider", "Minutes"], [[d, MONTHS[d.month - 1], *rest] for d, *rest in YEAR], widths=(13, 9, 12, 11, 10))
        dates(ws, 1, n)
        ws.freeze_panes = "A2"
        M, S_, R, Q = (f"Trips!${c}$2:${c}${n}" for c in "BCDE")
        if answer:
            an = wb.create_sheet("Your PivotTable")
            an["A1"] = "These tables use formulas. Your PivotTables should show the same numbers."
            L = "BCDE"
            rows_to(an, ["Count of trips", *STATIONS, "Grand Total", "Member", "Visitor"], [[m, *[f'=COUNTIFS({M},$A{r},{S_},{c}$3)' for c in L], f"=SUM(B{r}:E{r})", *[f'=COUNTIFS({M},$A{r},{R},{c}$3)' for c in "GH"]] for r, m in enumerate(MONTHS, 4)] + [["Grand Total", *[f"=SUM({c}4:{c}15)" for c in "BCDEFGH"]]], at=3, widths=(24, 11, 11, 11, 11, 13, 11, 11))
            rows_to(an, ["Average of minutes", "Member", "Visitor"], [["All trips", *[f"=AVERAGEIFS({Q},{R},{c}$18)" for c in "BC"]]], at=18)
            an["B19"].number_format = an["C19"].number_format = "0.0"
            rows_to(an, ["% of all visitor trips", "Visitor"], [[m, f"=H{r}/$H$16"] for m, r in (("Jun", 9), ("Jul", 10), ("Aug", 11))] + [["Together", "=SUM(B22:B24)"]], at=21)
            for r in range(22, 26):
                an.cell(r, 2).number_format = "0.0%"
            an["A27"] = "Check: rows in the list"
            an["B27"] = f"=COUNTA(Trips!A2:A{n})"
            an["A29"] = "Sentence: We need extra staff in June, July and August. More than half of all visitor trips are in these three months."
        else:
            an = wb.create_sheet("Answers")
            rows_to(an, ["Question", "Answer"], [["Busiest month (all trips)"], ["Trips in that month"], ["Station with the most trips"], ["Average minutes of a visitor trip"], ["Part of the visitor trips in June, July and August (%)"], ["Grand Total of the PivotTable"]], widths=(56, 16))
            an["A9"] = "Your sentence for the manager:"
    save(5, "A Year of Trips: 1,200 trips of 2025", [
        "1. Click a cell in the Trips list and press Ctrl + T (Mac: Command + T) to make it an Excel table.",
        "2. Choose Insert > PivotTable and put it on a new worksheet.",
        "3. Put Month in Rows, Station in Columns and Minutes in Values. Change Sum to Count: now you count the trips.",
        "4. Which month and which station are the busiest?",
        "5. Add a slicer for Rider and show only Visitor. Use Show Values As > % of Grand Total. Which part of the visitor trips is in June, July and August?",
        "6. Show the average minutes for members and visitors.",
        "7. Clear the slicer. Is the Grand Total the same as the number of rows in the list?",
        "8. Fill in the Answers sheet and write one sentence for the manager."], build)


def draw(kind, ws, at, title, cats, vals, names=True, xt=None, yt=None, low=None, legend=False, size=(15, 8)):
    """A chart on ws at a cell. cats and vals: (sheet, column, first row, last row); the row above vals holds the name."""
    from openpyxl.chart import BarChart, LineChart, PieChart, Reference
    c = {"column": BarChart, "line": LineChart, "pie": PieChart}[kind]()
    s, col_, a, b = vals
    c.add_data(Reference(s, min_col=col_, min_row=a - 1, max_row=b), titles_from_data=True)
    s, col_, a, b = cats
    c.set_categories(Reference(s, min_col=col_, min_row=a, max_row=b))
    c.title, (c.width, c.height) = title, size
    if not legend:
        c.legend = None
    if kind != "pie":
        c.x_axis.delete = c.y_axis.delete = False
        c.x_axis.title, c.y_axis.title = xt, yt
        c.y_axis.scaling.min = 0 if low is None else low
    if kind == "line":
        for x in c.series:
            x.smooth = False
    ws.add_chart(c, at)
    return c


def section_6():
    from openpyxl.chart import ScatterChart, Reference, Series
    from openpyxl.chart.trendline import Trendline
    from make_data_course_section6 import MIN, TEMP
    MO = list(zip("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), (230, 250, 320, 390, 450, 545, 650, 680, 480, 350, 255, 200)))
    SAT = [["Harbour", 96], ["Market", 94], ["Castle", 93], ["Park", 91]]

    def build(wb, answer):
        one, two_, three, four = (wb.create_sheet(t) for t in ("1 Months", "2 Happy riders", "3 Trip lengths", "4 Weather"))
        rows_to(one, ["Month", "Trips"], MO, widths=(12, 10))
        rows_to(two_, ["Station", "Happy riders (%)"], SAT, widths=(12, 17))
        rows_to(three, ["Minutes"], [[v] for v in MIN], widths=(12,))
        rows_to(four, ["Temperature", "Trips"], TEMP, widths=(14, 10))
        n = len(TEMP) + 1
        if not answer:
            draw("pie", one, "D2", "Months", (one, 1, 2, 13), (one, 2, 2, 13), legend=True)
            draw("column", two_, "D2", "Harbour is the best by far!", (two_, 1, 2, 5), (two_, 2, 2, 5), low=90)
            draw("column", three, "D2", "Trips", (three, 1, 2, 21), (three, 1, 2, 21))
            draw("line", four, "D2", "Weather and trips", (four, 1, 2, n), (four, 2, 2, n))
            for ws, r in ((one, 20), (two_, 20), (three, 24), (four, 20)):
                ws.cell(r, 1, "What is wrong with this chart?").font = BOLD
            return
        draw("line", one, "D2", "Trips almost triple from January to August, then fall", (one, 1, 2, 13), (one, 2, 2, 13), yt="Trips")
        one["A20"] = "Months are time, and a pie with 12 parts is hard to read. A line shows the change."
        draw("column", two_, "D2", "Riders are happy at every station: 91% to 96%", (two_, 1, 2, 5), (two_, 2, 2, 5), yt="Happy riders (%)")
        two_["A20"] = "The axis started at 90, so a small difference looked very big. Now it starts at 0."
        rows_to(three, ["Minutes"], [[v] for v in MIN])
        for r, (t_, lo, hi) in enumerate((("8 to 18", 8, 18), ("over 18 to 28", 18, 28), ("over 28 to 38", 28, 38), ("over 38 to 48", 38, 48)), 2):
            three.cell(r, 3, t_)
            three.cell(r, 4, f'=COUNTIFS($A$2:$A$21,"{">=" if r == 2 else ">"}{lo}",$A$2:$A$21,"<={hi}")')
        three["C1"], three["D1"] = "Minutes in the bin", "Trips"
        three["C1"].font = three["D1"].font = BOLD
        three.column_dimensions["C"].width = 20
        c = draw("column", three, "F2", "Most trips are short: 11 of 20 took 18 minutes or less", (three, 3, 2, 5), (three, 4, 2, 5), xt="Minutes", yt="Trips")
        c.gapWidth = 5
        three["A24"] = "One column for each trip does not show a pattern. A histogram does. Your histogram in Excel should have the same four columns: 11, 1, 2 and 6."
        s = ScatterChart()
        s.style, s.title, s.legend, s.width, s.height = 13, "There are more trips on warmer days", None, 15, 8
        x = Series(Reference(four, min_col=2, min_row=2, max_row=n), Reference(four, min_col=1, min_row=2, max_row=n), title="Trips")
        x.marker.symbol, x.graphicalProperties.line.noFill, x.trendline = "circle", True, Trendline(trendlineType="linear", dispEq=False, dispRSqr=False)
        x.marker.size, x.smooth = 8, False
        x.marker.graphicalProperties.solidFill = "1D4ED8"
        s.series.append(x)
        s.x_axis.delete = s.y_axis.delete = False
        s.x_axis.title, s.y_axis.title, s.y_axis.scaling.min = "Temperature", "Trips", 0
        four.add_chart(s, "D2")
        four["A20"] = "Two numbers for each day need a scatter chart. They go together, but the chart alone does not prove the reason."
    save(6, "Fix the Bad Charts: four charts from a report", [
        "1. Each sheet has a list and a bad chart. Say what is wrong and type it under the list.",
        "2. Draw a better chart beside it. The four questions are:",
        "    Months: how did the number of trips change?   Happy riders: is one station much better?",
        "    Trip lengths: how long are most trips? (Insert > Charts > Histogram, bin width 10)   Weather: do trips and temperature go together?",
        "3. Give each chart a headline title and an axis title with the unit.",
        "4. Compare your charts with the model answer."], build)


def section_7():
    import random
    r = random.Random(67)
    F = [("Date of the trip", "Keep", "We compare days."), ("Start station", "Keep", "It is part of the question."), ("Full name", "Remove", "We do not need to know who it is."), ("Exact age", "Change", "Use age groups, such as 25 to 59."), ("Phone number", "Remove", "The question does not need it."), ("Minutes", "Keep", "We compare long and short trips."),
         ("Home address", "Remove", "It shows where a person lives."), ("Member or visitor", "Keep", "We compare the two groups."), ("Photo", "Remove", "A photo shows who the person is."), ("Exact GPS route", "Change", "Use only the start and the end station."), ("Health problems", "Remove", "Very private, and we do not need it."), ("Best place for a new station", "Keep", "This is the question.")]
    groups = [("Under 25", 14, 200), ("25 to 59", 82, 500), ("60 or over", 24, 300)]
    who = [g for g, n, _ in groups for _ in range(n)]
    r.shuffle(who)
    place = ("Hospital", "Beach", "Train station", "Stadium")
    W = {"Under 25": (1, 5, 3, 5), "25 to 59": (2, 2, 8, 2), "60 or over": (7, 4, 2, 1)}
    ans = [[f"A{k:03}", g, r.choices(place, W[g])[0]] for k, g in enumerate(who, 1)]

    def build(wb, answer):
        fs, sv, an = wb.create_sheet("Fields"), wb.create_sheet("Survey"), wb.create_sheet("Compare")
        rows_to(fs, ["Field in the plan", "Keep, change or remove?", "Reason"], F if answer else [[f] for f, _, _ in F], widths=(30, 26, 44))
        rows_to(sv, ["Answer", "Age group", "Best place"], ans, widths=(10, 14, 16))
        sv.freeze_panes = "A2"
        rows_to(an, ["Age group", "Answers", "All riders", "Share of answers", "Share of riders"], [[g, *([f"=COUNTIF(Survey!$B$2:$B$121,A{k})"] if answer else [None]), n, *([f"=B{k}/$B$5", f"=C{k}/$C$5"] if answer else [])] for k, (g, _, n) in enumerate(groups, 2)] + [["Total", "=SUM(B2:B4)" if answer else None, "=SUM(C2:C4)"]], widths=(16, 18, 16, 18, 16))
        for k in range(2, 5):
            an.cell(k, 4).number_format = an.cell(k, 5).number_format = "0%"
        rows_to(an, ["Best place", *[g for g, *_ in groups], "All answers"], [[p, *([f"=COUNTIFS(Survey!$C$2:$C$121,$A{k},Survey!$B$2:$B$121,{c}$8)" for c in "BCD"] + [f"=SUM(B{k}:D{k})"] if answer else [])] for k, p in enumerate(place, 9)], at=8)
        an["A15"] = "Who is missing or too small, and what is your advice?"
        if answer:
            an["A16"] = "People from 25 to 59 gave 68% of the answers but are only 50% of the riders. The other two groups are too small."
            an["A17"] = "The groups want different places. So ask more people under 25 and over 59 before you choose the place."
    assert sum(n for _, n, _ in groups) == 120
    save(7, "Should We Collect This? A survey plan and 120 answers", [
        "The question of the survey: Where should the new station be?",
        "1. Fields: decide for each of the 12 fields: keep, change or remove. Write a short reason. Change means: make it less exact.",
        "2. Survey: here are the answers of 120 riders, without names.",
        "3. Compare: count the answers for each age group with COUNTIF. Then work out the two shares.",
        "4. Count the best place for each age group with COUNTIFS. Do all the groups want the same?",
        "5. Who is missing? Write your advice in A16."], build, "Model answer: your reasons can be different. Talk about them with someone.")


def big(ws, cells_):
    """Key numbers: a small label with a big number under it."""
    for at, label, f, nf in cells_:
        c, r = at[0], int(at[1:])
        ws[at], ws[f"{c}{r + 1}"] = label, f
        ws[at].font, ws[f"{c}{r + 1}"].font = Font(color="475569"), Font(bold=True, size=24, color="1F4E79")
        ws[f"{c}{r + 1}"].number_format = nf
        ws[f"{c}{r + 1}"].alignment = ws[at].alignment = Alignment(horizontal="left")
        ws.row_dimensions[r + 1].height = 34


def section_8():
    from data_course_data import YEAR, MONTHS, STATIONS
    n = len(YEAR) + 1

    def build(wb, answer):
        pl, ws, ds = wb.create_sheet("Plan"), wb.create_sheet("Trips"), wb.create_sheet("Dashboard")
        rows_to(pl, ["Question", "Answer"], [["Who reads the page?", "The manager" if answer else None], ["What will they decide?", "How many people work in each month, and where" if answer else None], ["Which three key numbers?", "Trips, change from last year, part of visitors" if answer else None], ["Which two questions for the charts?", "When do people ride? Where do they start?" if answer else None]], widths=(36, 50))
        rows_to(ws, ["Date", "Month", "Station", "Rider", "Minutes"], [[d, MONTHS[d.month - 1], *rest] for d, *rest in YEAR], widths=(13, 9, 12, 11, 10))
        dates(ws, 1, n)
        ws.freeze_panes = "A2"
        for c in "ABCDEF":
            ds.column_dimensions[c].width = 22
        if not answer:
            ds["A1"] = "Your headline:"
            ds["A3"] = "Last year there were 1,000 trips. Use this number for the change."
            return
        M, S_, R = (f"Trips!${c}$2:${c}${n}" for c in "BCD")
        ca = wb.create_sheet("Tables")
        rows_to(ca, ["Month", "Trips"], [[m, f"=COUNTIFS({M},A{r})"] for r, m in enumerate(MONTHS, 2)], widths=(14, 10))
        rows_to(ca, ["Station", "Trips"], [[s, f"=COUNTIFS({S_},A{r})"] for r, s in enumerate(sorted(STATIONS, key=lambda s: -sum(x[1] == s for x in YEAR)), 17)], at=16)
        ds["A1"] = "Harbour in summer needs the most help"
        ds["A1"].font = Font(bold=True, size=20)
        big(ds, [("A3", "Trips in 2025", f"=COUNTA(Trips!A2:A{n})", "#,##0"), ("C3", "Change from last year (1,000)", "=(A4-1000)/1000", "+0%;-0%"), ("E3", "Trips by visitors", f'=COUNTIFS({R},"Visitor")/A4', "0%")])
        draw("line", ds, "A6", "August is the busiest month", (ca, 1, 2, 13), (ca, 2, 2, 13), yt="Trips", size=(12, 8))
        draw("column", ds, "D6", "Most trips start at Harbour", (ca, 1, 17, 20), (ca, 2, 17, 20), yt="Trips", size=(12, 8))
        ds["A23"] = "Source: list of 1,200 trips in 2025 (made-up data). Updated 26 December 2026."
        ds["A24"] = "This model page uses formulas and has no slicer. Your page has PivotCharts and one slicer for Rider, connected to both PivotTables. With all the riders, the numbers must be the same."
    save(8, "The Manager's Monday Page: a dashboard for one reader", [
        "1. Fill in the Plan sheet before you do anything else.",
        "2. Make the Trips list an Excel table (Ctrl + T, Mac: Command + T).",
        "3. Put three key numbers at the top of the Dashboard sheet. Use formulas and a large font.",
        "4. Make a PivotTable for each question on a new sheet. Insert a PivotChart for each, and move the charts to the Dashboard sheet (Ctrl + X, Ctrl + V).",
        "5. Insert one slicer for Rider, move it to the Dashboard sheet and connect it to both PivotTables (Report Connections).",
        "6. Write a headline and a source note. Do the five checks.",
        "7. Clear the slicer and compare your numbers with the model answer."], build, "Model answer: your page can look different. The numbers must be the same when the slicer is clear.")


def section_9():
    from data_course_data import SHOP, DAYS
    clean = [[f"D{k:02}", *x] for k, x in enumerate(SHOP, 1)]
    raw = [list(x) for x in clean]
    sun = [x for x in raw if x[2] == "Sun"]
    for x in sun[::2]:
        x[2] = "Sunday"
    for x in raw[3:60:19]:
        x[2] = " " + x[2].lower()
    for x in raw[8:80:31]:
        x[4] = str(x[4])
    for k in (66, 40, 21):
        raw.insert(k + 3, list(raw[k]))
    n, cost = len(clean) + 1, {"Sat": 160, "Sun": 120}
    CHECK = [("Plan: reader, decision and three questions", 3), ("Clean: one name for each day, 3 copies removed, 3 numbers fixed", 3), ("Log: where, what and why", 2), ("Analysis: mean customers and mean money for each day", 3), ("Analysis: the cost is taken away, and Saturdays are compared", 2), ("Dashboard: headline, three key numbers, two charts, one slicer", 4), ("Report: answer, evidence, limits, next step", 3)]
    assert sum(m for _, m in CHECK) == 20

    def build(wb, answer):
        pl = wb.create_sheet("Plan")
        rows_to(pl, ["Part", "Your plan"], [[a, b if answer else None] for a, b in (("Reader", "The manager of Saltmarsh Bikes"), ("Decision", "Open the shop on Sundays or not"), ("Question 1", "How many customers come on a normal Sunday?"), ("Question 2", "Does a Sunday earn more than it costs?"), ("Question 3", "Did Saturdays lose customers in June?"))], widths=(16, 60))
        w, head = (8, 13, 10, 10, 12, 10), ["ID", "Date", "Day", "Weather", "Customers", "Earned"]
        ws = wb.create_sheet("Raw")
        rows_to(ws, head, raw, widths=w)
        dates(ws, 2, len(raw) + 1)
        ws.freeze_panes = "A2"
        co = wb.create_sheet("Costs")
        rows_to(co, ["Day", "Cost to open"], [[d, cost.get(d, 80)] for d in DAYS], widths=(10, 14))
        if answer:
            cl = wb.create_sheet("Clean")
            rows_to(cl, [*head, "Month"], [[*x, f'=TEXT(B{r},"mmm")'] for r, x in enumerate(clean, 2)], widths=(*w, 9))
            dates(cl, 2, n)
        lg = wb.create_sheet("Log")
        rows_to(lg, ["Where", "What I changed", "Why"], [["Day", "Sunday to Sun. Took out spaces and fixed capitals with TRIM and PROPER", "One name for each day"], ["3 rows", "Removed the copies", "The same ID was there twice"], ["Customers", "3 numbers changed from text", "SUM and AVERAGE leave out text"]] if answer else [], widths=(14, 66, 34))
        if answer:
            D_, C_, E_, G_ = (f"Clean!${c}$2:${c}${n}" for c in "CEFG")
            an = wb.create_sheet("Analysis")
            rows_to(an, ["June only", "Open days", "Mean customers", "Mean earned", "Cost", "Left"], [[d, f'=COUNTIFS({D_},A{r},{G_},"Jun")', f'=AVERAGEIFS({C_},{D_},A{r},{G_},"Jun")', f'=AVERAGEIFS({E_},{D_},A{r},{G_},"Jun")', f"=SUMIFS(Costs!$B$2:$B$8,Costs!$A$2:$A$8,A{r})", f"=D{r}-E{r}"] for r, d in enumerate(DAYS, 2)], widths=(16, 12, 16, 14, 10, 10))
            rows_to(an, ["Saturdays", "Mean customers"], [[m, f'=AVERAGEIFS({C_},{D_},"Sat",{G_},A{r})'] for r, m in enumerate(("Apr", "May", "Jun"), 12)], at=11)
            for r in range(2, 9):
                for c in "CDF":
                    an[f"{c}{r}"].number_format = "0.0"
            for r in range(12, 15):
                an[f"B{r}"].number_format = "0.0"
            ds = wb.create_sheet("Dashboard")
            for c in "ABCDEF":
                ds.column_dimensions[c].width = 22
            ds["A1"] = "Open the shop on Sundays"
            ds["A1"].font = Font(bold=True, size=20)
            big(ds, [("A3", "Customers on a Sunday", "=Analysis!C8", "0"), ("C3", "Earned on a Sunday", "=Analysis!D8", "0"), ("E3", "Left after the cost", "=Analysis!F8", "0")])
            draw("column", ds, "A6", "A Sunday leaves more than any day from Monday to Friday", (an, 1, 2, 8), (an, 6, 2, 8), yt="Left after the cost", size=(12, 8))
            draw("column", ds, "D6", "Saturday did not lose customers", (an, 1, 12, 14), (an, 2, 12, 14), yt="Mean customers", size=(12, 8))
            ds["A23"] = "Mean for one day. Source: sales list of the shop, April to June 2026 (made-up data)."
            ds["A24"] = "This model page uses formulas. Your page has PivotCharts and a slicer. The numbers must be the same for June."
        rp = wb.create_sheet("Report")
        rows_to(rp, ["Part", "Your sentence"], [["Answer", "Yes, open the shop on Sundays."], ["Evidence", "ev"], ["Limits", "We tested only four Sundays, and all of them were in June."], ["Next step", "Open every Sunday in July and August, then look at the numbers again."]] if answer else [["Answer"], ["Evidence"], ["Limits"], ["Next step"]], widths=(14, 110))
        if answer:
            rp["B3"] = '="A Sunday had "&ROUND(Analysis!C8,0)&" customers and left about "&ROUND(Analysis!F8,0)&" after the cost. A Monday left about "&ROUND(Analysis!F2,0)&". Saturday did not lose customers."'
        ck = wb.create_sheet("Check")
        rows_to(ck, ["What to check", "Marks", "Your marks"], [[a, b] for a, b in CHECK] + [["Total", "=SUM(B2:B8)", "=SUM(C2:C8)"]], widths=(70, 10, 12))
    save(9, "Final project: Should We Open on Sundays?", [
        "The manager writes: Should we open the shop on Sundays? I need to decide by Friday.",
        "The shop was closed on Sundays in April and May. In June it opened on four Sundays as a test.",
        "1. Plan: fill in the Plan sheet.",
        "2. Clean: copy the Raw sheet and call it Clean. Clean the copy and write each change on the Log sheet.",
        "3. Add a Month column with TEXT and \"mmm\". Compare the days in June: mean customers and mean money earned. The Costs sheet has the cost of each day.",
        "4. Compare the Saturdays in April, May and June.",
        "5. Dashboard: a headline, three key numbers, two charts and one slicer on a new sheet.",
        "6. Report: write four sentences on the Report sheet.",
        "7. Use the Check sheet to give yourself a mark out of 20. Then look at the model answer."], build, "Model answer: your dashboard can look different, but the numbers for June must be the same.")


if __name__ == "__main__":
    for k in [int(a) for a in sys.argv[1:]] or range(1, 10):
        if f"section_{k}" in globals():
            globals()[f"section_{k}"]()
