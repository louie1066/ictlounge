"""Draws the diagrams of Data Analysis Basic into images/data-course/. Run: python3 scripts/make_data_course_pics.py [section number]
The course page pictures are 480 x 340 and the lesson pictures 640 x 480. Never edit the SVG files by hand."""
import math
import sys
from data_course_pics import *  # noqa: F403
from data_course_pics import _text
from data_course_data import WEEK, STATIONS, count

TRIPS = [["Day", "Station", "Rider", "Minutes"], ["Fri", "Castle", "Member", "11"], ["Sat", "Harbour", "Visitor", "34"], ["Sat", "Market", "Member", "10"], ["Sun", "Castle", "Visitor", "30"]]


def section_1():
    n = [count(WEEK, station=s) for s in STATIONS]
    write("section-1-start-with-a-spreadsheet", "A small table of bike trips beside a magnifying glass, with a bar chart that shows Harbour as the busiest station", "", [
        *table_pic(20, 36, [r[1:4:2] for r in TRIPS], 210, rh=40, size=17), '<circle cx="250" cy="150" r="46" fill="#dbeafe" fill-opacity="0.75" stroke="#1d4ed8" stroke-width="7"/><path d="M284 184l34 36" stroke="#1d4ed8" stroke-width="13" stroke-linecap="round"/>', _text(250, 162, "?", size=36, bold=True),
        *bars(330, 70, 134, 190, n, ["H", "C", "M", "P"], hot=0), box(20, 286, 440, 40, AMBER, rx=8, sw=2), fit(240, 313, "Harbour is the busiest station", 420, 20, True)], 480, 340)
    write("data-set-of-trips", "A table of bike trips with the headings Day, Start station, Rider and Minutes. One row is marked: Saturday, Harbour, Visitor, 34. It is one trip", "A data set: many trips in one table", [
        *table_pic(24, 66, TRIPS, 592, rh=48, size=21, shade_row=3), box(24, 356, 592, 100, AMBER, rx=12, sw=3), *lines(320, 406, ["One row = one trip", "On Saturday, a visitor started at Harbour and rode for 34 minutes."], 570, 20)])
    write("from-data-to-answer", "Three boxes with arrows: a table of data, then a careful look, then an answer: Harbour is the busiest station", "Data analysis turns data into an answer", flow([["Data", "40 rows", "of trips"], ["A careful look", "Sort, filter,", "count"], ["Answer", "Harbour is", "the busiest"]], note="Good question, tidy data, careful look"))
    g, cb = grid(110, 96, 4, 4, cw=112, rh=50, hw=40, hh=30, size=19, cells=cells(TRIPS[:4]))
    x, y, w, h = cb("A1"); x2, y2, w2, h2 = cb("A3"); x3, y3, w3, h3 = cb("D1")
    write("record-field-header", "A small table. The top row is marked header, one row is marked record, and the Minutes column is marked field", "The parts of a data table", [*g,
        f'<rect x="{x}" y="{y}" width="{4 * w}" height="{h}" fill="none" stroke="#b45309" stroke-width="5"/><rect x="{x2}" y="{y2}" width="{4 * w}" height="{h}" fill="none" stroke="#1d4ed8" stroke-width="5"/><rect x="{x3}" y="{y3}" width="{w}" height="{4 * h}" fill="none" stroke="#15803d" stroke-width="5"/>',
        fit(56, y + 32, "Header", 90, 21, True, fill="#b45309"), fit(56, y2 + 32, "Record", 90, 21, True, fill="#1d4ed8"), fit(x3 + w / 2, 366, "Field", 100, 21, True, fill="#15803d"), *foot("Record: a row.  Field: a column.  Header: the name of a field.", y=396)])
    parts = []
    for k, (name, ex, al, why) in enumerate((("Text", "Harbour", "start", "Lines up on the left"), ("Number", "25", "end", "Lines up on the right. Excel can add it."), ("Date", "03/05/2026", "end", "Lines up on the right. It is a number inside."))):
        y = 66 + k * 112
        parts += [box(24, y, 592, 98, COLS[k], rx=12, sw=3), fit(96, y + 58, name, 120, 25, True), box(180, y + 22, 170, 54, WHITE_BOX, rx=2, sw=2), fit(190 if al == "start" else 340, y + 57, ex, 150, 22, anchor=al), *lines(486, y + 49, why.split(". "), 246, 19, 26, False)]
    write("three-data-types", "Three boxes. Text, such as Harbour, lines up on the left. A number, such as 25, lines up on the right. A date, such as 03/05/2026, lines up on the right, because Excel stores it as a number", "Three data types", parts + foot("Keep one type of data in each column"))
    write("vague-and-clear-questions", "Two panels. Vague: Are we doing well? Clear: Which day had the most trips this week? The clear question has a measure, a group and a time", "A clear question is easier to answer", two((RED, "Vague", ["\u201cAre we doing well?\u201d", "", "What is \u201cwell\u201d?", "Which numbers?", "When?"]), (GREEN, "Clear", ["\u201cWhich day had the", "most trips this week?\u201d", "", "Count: trips", "Groups: days", "Time: this week"]), "If you can point at the columns, the question is clear"))
    write("measure-and-category", "The question Which station has the most trips? is split into two parts: most trips is the measure and station is the category", "Find the two parts of the question", [
        fit(320, 104, "Which station has the most trips?", 590, 33, True), arrow("M236 118V176", color="#15803d"), arrow("M494 118V176", color="#1d4ed8"), box(24, 184, 288, 170, GREEN, rx=12, sw=3), *lines(168, 269, ["Category", "Station", "It makes the groups"], 270, 22, 34), box(328, 184, 288, 170, BLUE, rx=12, sw=3), *lines(472, 269, ["Measure", "Number of trips", "It is what you compare"], 270, 22, 34), *foot("Category first, measure second", y=390)])
    small = [["Station", "Rider", "Min"], ["Park", "Member", "12"], ["Harbour", "Visitor", "41"], ["Castle", "Member", "16"]]
    done = [small[0], small[2], small[3], small[1]]
    write("sort-moves-whole-rows", "A table before and after a sort. The row with 41 minutes moves to the top, and its station and rider move with it", "A sort moves whole rows", [
        *table_pic(24, 100, small, 276, rh=46, size=17, shade_row=3), *table_pic(340, 100, done, 276, rh=46, size=17, shade_row=2), fit(162, 88, "Before", 200, 21, True), fit(478, 88, "After: largest first", 260, 21, True), arrow("M304 204H336"), box(24, 330, 592, 66, BLUE, rx=10, sw=2), *lines(320, 363, ["The trip of 41 minutes keeps its own station and rider."], 570, 20), *foot("Sort the whole table, not one column")])
    write("count-sum-average", "40 trips go into three boxes: COUNT gives 40, SUM gives 880 minutes, and AVERAGE gives 22 minutes. 880 divided by 40 is 22", "Three numbers that describe 40 trips", rows([("COUNT", "40", "How many trips?"), ("SUM", "880", "How many minutes together?"), ("AVERAGE", "22", "How long is a typical trip?")], note="880 / 40 = 22"))
    write("average-and-row-count", "Two bars. Castle has an average of 24 minutes from 7 trips. Tower has an average of 50 minutes from only 1 trip, with a warning sign", "How many rows are behind the average?", [
        *bars(60, 80, 270, 260, [24, 50], ["Castle", "Tower"], hot=1, size=20), box(364, 80, 252, 124, BLUE, rx=12, sw=3), *lines(490, 142, ["Castle", "7 trips", "You can trust it more"], 236, 20), box(364, 220, 252, 124, RED, rx=12, sw=3), *lines(490, 282, ["Tower", "Only 1 trip", "One long trip, no pattern"], 236, 20), *foot("Say it like this: 24 minutes, from 7 trips", y=404)])
    names, parts = (("Ask", "a clear question"), ("Collect", "the data"), ("Clean", "the mistakes"), ("Analyse", "count, compare"), ("Share", "what you found"), ("Act", "decide, do it")), []
    pos = [(112, 130), (320, 130), (528, 130), (528, 330), (320, 330), (112, 330)]
    for k, ((a, b), (cx, cy)) in enumerate(zip(names, pos)):
        parts += [box(cx - 86, cy - 55, 172, 110, COLS[k], rx=14, sw=3), *lines(cx, cy, [f"{k + 1}. {a}", b], 158, 20)]
    parts += [arrow("M201 130H230"), arrow("M409 130H438"), arrow("M528 188V271"), arrow("M439 330H410"), arrow("M231 330H202"), arrow("M112 272V189"), fit(320, 238, "then ask again", 200, 22, True), *foot("Most projects go round more than once")]
    write("analysis-cycle", "Six boxes in a circle with arrows: ask, collect, clean, analyse, share, act, and then back to ask", "The analysis cycle", parts)
    write("number-insight-action", "Three steps. Number: visitors 33 minutes, members 15 minutes. Insight: visitors ride longer than members. Action: give visitors comfortable bikes", "Do not stop at the number", rows([("Number", "Visitors: 33 minutes", "Members: 15 minutes"), ("Insight", "Visitors ride longer than members"), ("Action", "Put comfortable bikes at the stations", "that visitors use")], note="An answer helps only if someone can use it"))


def section_2():
    write("section-2-clean-the-data", "A messy list with harbour, HARBOUR and an empty cell goes through an arrow and becomes a tidy list", "", [
        *table_pic(16, 60, [["Station", "Min"], ["harbour", "25"], ["HARBOUR ", ""], ["Harbor", "9 min"], ["harbour", "25"]], 200, rh=36, size=17, widths={"A": 104, "B": 66}), *table_pic(268, 60, [["Station", "Min"], ["Harbour", "25"], ["Harbour", ""], ["Harbour", "9"]], 196, rh=36, size=17),
        arrow("M230 160H262"), fit(116, 46, "Raw", 100, 21, True), fit(366, 46, "Clean", 100, 21, True), box(20, 288, 440, 38, GREEN, rx=8, sw=2), fit(240, 314, "Fix the mistakes, keep the original", 420, 20, True)], 480, 340)
    rows_ = [["Trip", "Station"], ["101", "Harbour"], ["102", "Harbor"], ["104", "Harbour\u2423"], ["106", "harbour"], ["107", "Harbour"]]
    write("dirty-data-count", "A list with Harbour, Harbor, Harbour with a space at the end, and harbour. Excel counts 3, but the right answer is 5", "Excel counts only the cells that match", [
        *table_pic(24, 64, rows_, 300, rh=46, size=20), *[tick(338, 64 + 28 + 46 * k + 28, ok) for k, ok in ((1, True), (2, False), (3, False), (4, True), (5, True))],
        box(392, 92, 224, 120, RED, rx=12, sw=3), *lines(504, 152, ["Excel says 3", "Two cells do not match"], 208, 21, 32), box(392, 228, 224, 120, GREEN, rx=12, sw=3), *lines(504, 288, ["The right answer: 5", "Clean first, then count"], 208, 21, 32), *foot("\u2423 is a space at the end. You cannot see it in Excel.")])
    write("five-problems", "Five boxes with an example each: spaces, different names, duplicates, gaps, and numbers stored as text", "Five common problems", rows([("Spaces", "\u201cCastle \u201d and \u201cCastle\u201d"), ("Names", "Market, Mkt, The Market"), ("Duplicates", "Trip 104 is there twice"), ("Gaps", "An empty cell"), ("Text", "\u201c25 min\u201d in place of 25")]))
    write("raw-and-clean-copy", "Two sheet tabs. Raw is locked and never changes. Clean is a copy that you work on. A cleaning log lists each change", "Three sheets keep you safe", rows([("Raw", "The original data", "You never change it"), ("Clean", "A copy", "You fix the mistakes here"), ("Log", "Where, what and why", "One line for each change")], note="Something wrong? Go back to Raw."))
    parts = []
    for y, label, word in ((76, "Before", "\u2423\u2423Old\u2423\u2423Market"), (236, "After TRIM", "Old\u2423Market")):
        parts += [fit(24, y + 24, label, 200, 22, True, anchor="start")]
        for k, ch in enumerate(word):
            parts += [box(24 + k * 45, y + 38, 43, 54, RED if ch == "\u2423" and y < 100 else WHITE_BOX if ch != "\u2423" else GREEN, rx=4, sw=2), _text(24 + k * 45 + 21, y + 74, "" if ch == "\u2423" else ch, size=26, bold=True)]
    write("trim-removes-spaces", "Red boxes show the extra spaces. Two spaces before Old and two between Old and Market become one space between the words", "=TRIM(A2) takes out extra spaces", parts + [fit(320, 200, "Red boxes are extra spaces", 560, 20), fit(320, 366, "One space stays between the words", 560, 20)] + foot("13 characters become 10"))
    write("match-entire-cell", "Replace N with No. Without Match entire cell contents, Nora becomes Noora. With it, only the cell that holds N changes", "Replace N with No", two((RED, "Tick is off", [*table_pic(48, 128, [["Before"], ["N"], ["Nora"]], 110, rh=48, size=20), arrow("M164 212H194"), *table_pic(200, 128, [["After"], ["No"], ["Noora"]], 106, rh=48, size=20), fit(168, 350, "Nora is wrong now", 250, 20, True)]), (GREEN, "Tick is on", [*table_pic(352, 128, [["Before"], ["N"], ["Nora"]], 110, rh=48, size=20), arrow("M468 212H498"), *table_pic(504, 128, [["After"], ["No"], ["Nora"]], 106, rh=48, size=20), fit(472, 350, "Only the cell with N changed", 270, 20, True)]), "Tick: Match entire cell contents"))
    write("duplicate-or-not", "Two pairs of rows. Trip 104 twice is a duplicate. Trip 102 and trip 103 have the same station and minutes, but different numbers, so both are real", "Look at the ID", [
        *table_pic(24, 70, [["Trip", "Station", "Min"], ["104", "Park", "30"], ["104", "Park", "30"]], 340, rh=44, size=20), box(384, 98, 232, 104, RED, rx=12, sw=3), *lines(500, 150, ["Duplicate", "Same ID: remove one"], 216, 20, 30),
        *table_pic(24, 246, [["Trip", "Station", "Min"], ["102", "Castle", "12"], ["103", "Castle", "12"]], 340, rh=44, size=20), box(384, 274, 232, 104, GREEN, rx=12, sw=3), *lines(500, 326, ["Two real trips", "Different IDs: keep both"], 216, 20, 30), *foot("The same facts can happen twice", y=422)])
    write("same-name-two-people", "Two members called Ana Silva with different birthdays. Compare only the name and one is deleted. Compare the name and the birthday and both stay", "Two people, one name", [
        *table_pic(110, 66, [["Name", "Birthday"], ["Ana Silva", "4 May 2011"], ["Ana Silva", "19 Oct 2012"]], 420, rh=42, size=20), box(24, 246, 288, 140, RED, rx=12, sw=3), *lines(168, 316, ["Compare Name", "One Ana is deleted", "That is wrong"], 270, 20, 32), box(328, 246, 288, 140, GREEN, rx=12, sw=3), *lines(472, 316, ["Name and Birthday", "Both people stay", "That is right"], 270, 20, 32), *foot("No ID? Compare several columns.")])
    a, b = [["Trip", "Min"], ["1", "18"], ["2", ""], ["3", "22"], ["4", "25"], ["5", ""], ["6", "15"]], [["Trip", "Min"], ["1", "18"], ["2", "0"], ["3", "22"], ["4", "25"], ["5", "0"], ["6", "15"]]
    write("empty-or-zero", "Two panels. With empty cells the average is 80 divided by 4, which is 20. With zeros it is 80 divided by 6, which is about 13", "Empty is not zero", two((GREEN, "Empty cells", [*table_pic(70, 110, a, 196, rh=30, size=18), fit(168, 376, "80 / 4 = 20", 250, 22, True)]), (RED, "Zeros", [*table_pic(374, 110, b, 196, rh=30, size=18), fit(472, 376, "80 / 6 = about 13", 250, 22, True)]), "AVERAGE leaves out empty cells, but it counts zeros"))
    g, cb = grid(60, 74, 2, 6, cw=120, rh=44, hw=40, hh=30, size=20, cells={"A1": t("Trip", bold=True), "B1": t("Minutes", bold=True), "A2": t("1", "right"), "B2": t("12", "right"), "A3": t("2", "right"), "B3": t("40"), "A4": t("3", "right"), "B4": t("18", "right"), "A5": t("4", "right"), "B5": t("25 min"), "A6": t("5", "right"), "B6": t("30", "right")})
    marks = [f'<rect x="{cb(k)[0]}" y="{cb(k)[1]}" width="{cb(k)[2]}" height="{cb(k)[3]}" fill="none" stroke="#b91c1c" stroke-width="4"/>' for k in ("B3", "B5")]
    write("text-left-number-right", "A column where 12, 18 and 30 line up on the right, and 40 and 25 min line up on the left. SUM gives 60. After cleaning, SUM gives 125", "Text goes left, numbers go right", [*g, *marks, box(364, 100, 252, 112, RED, rx=12, sw=3), *lines(490, 156, ["SUM shows 60", "It left out the red cells"], 236, 21, 32), box(364, 230, 252, 112, GREEN, rx=12, sw=3), *lines(490, 286, ["After cleaning: 125", "Every cell is a number"], 236, 21, 32), *foot("Put the unit in the heading: Minutes")])
    write("day-first-month-first", "The date 03/05/2026 is 3 May when the day comes first and March 5 when the month comes first. Writing 3 May 2026 is clear for everyone", "One date, two meanings", [fit(320, 112, "03/05/2026", 400, 50, True), arrow("M250 130V178"), arrow("M390 130V178"), box(24, 186, 288, 140, BLUE, rx=12, sw=3), *lines(168, 256, ["3 May 2026", "Day first", "Most countries"], 270, 22, 34), box(328, 186, 288, 140, AMBER, rx=12, sw=3), *lines(472, 256, ["March 5, 2026", "Month first", "The USA"], 270, 22, 34), *foot("Write the month as a word: 3 May 2026", GREEN, 370)])


def section_3():
    nums, y = (3, 5, 5, 6, 8, 9, 20), 120
    write("section-3-summarise-with-formulas", "A row of numbers with the mean, the median and the mode marked under it", "", [
        *[p for k, n in enumerate(nums) for p in (box(20 + k * 63, 76, 56, 60, AMBER if k == 3 else GREEN if k in (1, 2) else BLUE if k < 6 else RED, rx=8, sw=2), _text(48 + k * 63, 116, str(n), size=26, bold=True))],
        fit(111, 168, "mode: 5", 130, 21, True), fit(237, 168, "median: 6", 120, 21, True), arrow("M237 178V200"), box(60, 206, 360, 50, BLUE, rx=8, sw=2), fit(240, 239, "mean: 56 / 7 = 8", 330, 22, True), box(20, 280, 440, 44, AMBER, rx=8, sw=2), fit(240, 309, "One big number pulls the mean up", 420, 20, True)], 480, 340)
    parts = []
    for k, (last, mean_, col) in enumerate(((15, 15, GREEN), (120, 30, RED))):
        top = 62 + k * 172
        parts += [box(24, top, 592, 160, col, rx=12, sw=3)]
        for j, v in enumerate(sorted([12, 14, 15, 15, 16, 18, last])):
            parts += [box(44 + j * 62, top + 22, 54, 48, AMBER if j == 3 else WHITE_BOX, rx=6, sw=2), fit(71 + j * 62, top + 54, v, 50, 22, True)]
        parts += [fit(261, top + 98, "median: 15", 150, 21, True), arrow(f"M257 {top + 74}V{top + 82}", head=False), box(484, top + 22, 116, 112, WHITE_BOX, rx=8, sw=2), *lines(542, top + 78, ["mean", str(mean_)], 100, 24, 38, False), fit(200, top + 138, "without an outlier" if not k else "one trip of 120 minutes", 320, 20)]
    write("mean-and-median-outlier", "Seven trips. With 15 at the end, the mean and the median are both 15. With 120 at the end, the mean jumps to 30 but the median stays at 15", "An outlier moves the mean, not the median", parts + foot("The median is the number in the middle"))
    parts = [f'<path d="M80 330H600" stroke="{INK}" stroke-width="2.5"/>']
    for v in range(0, 41, 10):
        parts += [f'<path d="M{80 + v * 13} 330v8" stroke="{INK}" stroke-width="2"/>', _text(80 + v * 13, 358, str(v), size=18)]
    for name, vals, y, c in (("Bus A", (19, 20, 21, 20, 20), 140, "#1d4ed8"), ("Bus B", (8, 35, 12, 30, 15), 260, "#c2410c")):
        seen = {}
        parts += [fit(24, y + 7, name, 60, 20, True, anchor="start"), f'<path d="M{80 + min(vals) * 13} {y + 26}H{80 + max(vals) * 13}" stroke="{c}" stroke-width="5"/>', fit(80 + (min(vals) + max(vals)) / 2 * 13, y + 52, f"range {max(vals) - min(vals)}", 160, 19, True)]
        for v in vals:
            seen[v] = seen.get(v, 0) + 1
            parts.append(f'<circle cx="{80 + v * 13}" cy="{y + 8 - (seen[v] - 1) * 21}" r="9" fill="{c}"/>')
    parts += [f'<path d="M340 70V330" stroke="#15803d" stroke-width="3" stroke-dasharray="7 6"/>', fit(450, 84, "mean of both: 20", 200, 19, True, fill="#15803d")]
    write("same-mean-different-range", "Dots for two buses. Bus A is always close to 20 minutes. Bus B goes from 8 to 35 minutes. The mean of both is 20", "Same mean, different range", parts + foot("Give the range together with the mean"))
    write("countifs-two-gates", "Eight trips go through two gates. The first gate lets through Saturday, 5 trips. The second gate lets through Harbour, 3 trips", "A row must pass every test", flow([["8 trips", "all the rows"], ["Is it Sat?", "Yes: 5 trips", "No: 3 stop"], ["Harbour?", "Yes: 3 trips", "No: 2 stop"], ["Answer", "3"]], note='=COUNTIFS(A2:A9,"Sat",B2:B9,"Harbour")'))
    parts = []
    for k, (x, w, code, a, b) in enumerate(((112, 156, "D2:D9", "Add these", "numbers"), (290, 156, "B2:B9", "Look in", "this range"), (468, 104, "F2", "Find", "this word"))):
        parts += [box(x, 76, w, 76, COLS[k], rx=8, sw=3), _text(x + w / 2, 124, code, size=30, bold=True), arrow(f"M{x + w / 2} 158V206"), box(24 + k * 201, 212, 190, 116, COLS[k], rx=12, sw=3), *lines(119 + k * 201, 270, [f"{k + 1}. {a}", b], 170, 22, 34)]
    write("sumifs-three-parts", "The formula SUMIFS split into three parts: add these numbers, D2:D9; look in this range, B2:B9; and find this word, F2", "", [fit(320, 48, "=SUMIFS( numbers, range, condition )", 590, 27, True), *parts, *foot("AVERAGEIFS has the same parts in the same order", y=370)])
    x, parts = 24, []
    for k, (n, v) in enumerate((("Harbour", 40), ("Market", 27.5), ("Castle", 17.5), ("Park", 15))):
        w = 592 * v / 100
        parts += [f'<rect x="{x}" y="110" width="{w}" height="120" fill="{COLS[k][0]}" stroke="{COLS[k][1]}" stroke-width="3"/>', *lines(x + w / 2, 170, [n, f"{v:g}%"], w - 8, 20, 30)]
        x += w
    write("share-of-the-total", "A bar split into four parts: Harbour 40%, Market 27.5%, Castle 17.5% and Park 15%. Together they make 100%", "Each part of the total", parts + [fit(320, 280, "3,200 / 8,000 = 0.4 = 40%", 560, 27, True), fit(320, 324, "part / total", 560, 21)] + foot("All the shares together make 100%"))
    write("percentage-change-steps", "Three steps. 1: new minus old, 1200 - 800 = 400. 2: divide by the old number, 400 / 800 = 0.5. 3: show it as a percentage, 50%", "Park: from 800 to 1,200 trips", rows([("1. New - old", "1,200 - 800 = 400"), ("2. / old", "400 / 800 = 0.5"), ("3. Percent", "+50%")], note="Always divide by the old number"))
    names = ["Harbour", "Castle", "Market", "Park"]
    write("total-or-rate", "Two bar charts. By total trips, Harbour is first with 3200. By trips per bike, Park is first with 100 and Harbour has 80", "Two questions, two winners", two((WHITE_BOX, "Total trips", bars(44, 120, 250, 220, [3200, 1400, 2200, 1200], names, hot=0, size=17)), (WHITE_BOX, "Trips per bike", bars(348, 120, 250, 220, [80, 70, 88, 100], names, hot=3, size=17)), "The biggest total is not always the best"))
    write("per-what", "One number, 3200 trips, divided in three ways: by 200 days it is 16 per day, by 40 bikes it is 80 per bike, by 640 members it is 5 per member", "3,200 trips: divide by what?", rows([("/ 200 days", "16 trips per day", "Is the station busy?"), ("/ 40 bikes", "80 trips per bike", "Do we need more bikes?"), ("/ 640|members", "5 trips per member", "Do people like it?")], note="The question tells you what to divide by"))


def section_4():
    ta, tb = [["Station", "Trips"], ["Market", "31"], ["Harbour", "52"], ["Park", "18"]], [["Station", "Bikes"], ["Harbour", "40"], ["Market", "25"], ["Park", "12"]]
    write("section-4-join-and-group-data", "Two tables joined by a line between their Station columns", "", [
        *table_pic(14, 60, ta, 206, rh=40, size=17), *table_pic(260, 60, tb, 206, rh=40, size=17), arrow("M92 262V284H338V262", color=HOT, head=False), box(130, 266, 170, 38, AMBER, rx=8, sw=2), fit(215, 292, "Key: Station", 160, 20, True)], 480, 340)
    g1, c1 = grid(24, 98, 2, 5, cw=122, rh=44, hw=34, hh=28, size=20, cells=cells([*ta, ["Harbour", "48"]]))
    g2, c2 = grid(342, 98, 2, 4, cw=120, rh=44, hw=34, hh=28, size=20, cells=cells(tb))
    ring = lambda c, k, n: '<rect x="{}" y="{}" width="{}" height="{}" fill="none" stroke="#c2410c" stroke-width="5"/>'.format(c(k)[0], c(k)[1], c(k)[2], c(k)[3] * n)
    write("two-tables-one-key", "A trips table and a stations table. A line joins the Station column of both. Station is the key", "The key joins the two tables", [fit(170, 84, "Trips", 200, 22, True), fit(480, 84, "Stations (lookup table)", 270, 22, True), *g1, *g2, ring(c1, "A1", 5), ring(c2, "A1", 4), arrow("M119 352V378H436V310", color=HOT, head=False), box(196, 358, 160, 40, AMBER, rx=8, sw=2), fit(276, 385, "Key: Station", 150, 21, True), *foot("The same column is in both tables")])
    write("one-fact-one-place", "One big table repeats 40 bikes in every Harbour row. With two tables, the 40 is there only once", "Write each fact once", two((RED, "One big table", [*table_pic(36, 110, [["Trip", "Station", "Bikes"], ["1", "Harbour", "40"], ["2", "Harbour", "40"], ["3", "Harbour", "40"], ["4", "Harbour", "40"]], 264, rh=36, size=17), fit(168, 366, "Change it again and again", 260, 20, True)]), (GREEN, "Two tables", [*table_pic(350, 110, [["Trip", "Station"], ["1", "Harbour"], ["2", "Harbour"]], 244, rh=34, size=17), *table_pic(350, 248, [["Station", "Bikes"], ["Harbour", "40"]], 244, rh=34, size=17), fit(472, 372, "Change it once", 260, 20, True)]), "Harbour gets 5 new bikes: how many cells change?"))
    parts = []
    for k, (code, a, b) in enumerate((("A2", "Find", "this station"), ("F2:F5", "Look in", "the Station column"), ("G2:G5", "Give back", "the Bikes number"))):
        x = 24 + k * 201
        parts += [box(x + 27, 76, 136, 76, COLS[k], rx=8, sw=3), _text(x + 95, 124, code, size=30, bold=True), arrow(f"M{x + 95} 158V206"), box(x, 212, 190, 116, COLS[k], rx=12, sw=3), *lines(x + 95, 270, [f"{k + 1}. {a}", b], 178, 21, 34)]
    write("xlookup-three-parts", "The formula XLOOKUP split into three parts: find A2, look in the Station column F2 to F5, and give back the value from the Bikes column G2 to G5", "", [fit(320, 48, "=XLOOKUP( what, where, give back )", 590, 27, True), *parts, *foot("Lock both ranges with $ before you fill down", y=370)])
    write("two-reasons-for-na", "Two reasons for #N/A. Reason 1: Harbor is spelled wrong, so fix the word. Reason 2: Tower is not in the table, so add a row to the table", "#N/A: why is there no match?", two((AMBER, "A mistake", ["Trips: Harbor", "Table: Harbour", "", "Fix the word", "in the trips table"]), (BLUE, "Something new", ["Trips: Tower", "Table: no Tower", "", "Add a row", "to the lookup table"]), "Look at the key first"))
    parts = [f'<path d="M50 250H600" stroke="{INK}" stroke-width="4"/>']
    for k, (a, b, name, say) in enumerate(((0, 15, "Short", "under 15"), (15, 30, "Medium", "15 to under 30"), (30, 60, "Long", "30 or more"))):
        x, w = 50 + a * 9, (b - a) * 9
        parts += [box(x, 130, w, 116, COLS[k], rx=0, sw=3), *lines(x + w / 2, 188, [name, say], w - 6, 19, 32)]
    for v in (0, 15, 30, 45, 60):
        parts += [f'<path d="M{50 + v * 9} 250v12" stroke="{INK}" stroke-width="3"/>', _text(50 + v * 9, 286, str(v), size=20, bold=v in (15, 30))]
    parts += [fit(545, 324, "minutes", 120, 20), arrow("M185 352V298", color=HOT), arrow("M320 352V298", color=HOT), box(130, 352, 245, 42, WHITE_BOX, rx=8, sw=2), fit(252, 380, "boundaries: 15 and 30", 235, 20, True)]
    write("groups-on-a-line", "A line from 0 to 60 minutes with boundaries at 15 and 30. Under 15 is Short, from 15 to under 30 is Medium, and 30 or more is Long", "Three groups, two boundaries", parts + foot("30 is Long, because Long starts at 30"))
    write("date-to-weekday-and-month", "The date 06/06/2026 goes into TEXT. With dddd it gives Saturday, with ddd Sat, and with mmmm June", "A date knows its weekday", [box(200, 60, 240, 62, BLUE, rx=10, sw=3), fit(320, 101, "06/06/2026", 220, 28, True), *[p for k, (c, a) in enumerate((("dddd", "Saturday"), ("ddd", "Sat"), ("mmmm", "June"))) for p in (arrow(f"M320 122V150H{119 + k * 201}V176"), box(24 + k * 201, 182, 190, 60, WHITE_BOX, rx=8, sw=2), fit(119 + k * 201, 220, f'"{c}"', 170, 24, True), arrow(f"M{119 + k * 201} 244V282"), box(24 + k * 201, 288, 190, 76, COLS[k + 1], rx=10, sw=3), fit(119 + k * 201, 335, a, 170, 26, True))], *foot('=TEXT(A2,"dddd")')])


def section_5():
    st = [["Harbour", "120"], ["Castle", "40"], ["Market", "80"], ["Park", "50"]]
    small = [["Station", "Minutes"], *sorted(st), ["Total", "290"]]
    long_ = [["Station", "Rider", "Min"], ["Harbour", "Visitor", "40"], ["Harbour", "Member", "12"], ["Castle", "Member", "10"], ["Harbour", "Visitor", "38"], ["Market", "Member", "14"], ["Park", "Visitor", "50"]]
    write("section-5-pivottables", "A long list goes through an arrow and becomes a small table with one row for each station", "", [
        *table_pic(14, 40, [[a, c] for a, b, c in long_[:6]], 190, rh=33, size=17), arrow("M212 160H262", color=HOT), *table_pic(270, 60, small, 196, rh=33, size=17), box(30, 292, 420, 38, AMBER, rx=8, sw=2), fit(240, 317, "One row for each station", 400, 20, True)], 480, 340)
    write("list-to-pivottable", "A list of 12 trips goes through an arrow and becomes a small table with the total minutes for four stations: Castle 40, Harbour 120, Market 80 and Park 50", "From a long list to a small table", [fit(160, 80, "The list: 12 trips", 260, 21, True), *table_pic(24, 92, long_, 290, rh=35, size=18), fit(170, 388, "and 6 more rows", 260, 19), arrow("M324 210H374", color=HOT), fit(498, 80, "The PivotTable", 230, 21, True), *table_pic(384, 92, small, 232, rh=35, size=18), *foot("Excel adds up the minutes for each station")])
    parts = [box(24, 62, 300, 330, WHITE_BOX, rx=12, sw=3), fit(174, 94, "PivotTable Fields", 280, 21, True)]
    for k, (h, v) in enumerate((("Filters", ""), ("Columns", ""), ("Rows", "Station"), ("Values", "Sum of Minutes"))):
        y = 108 + k * 70
        parts += [fit(40, y + 16, h, 100, 18, k > 1, anchor="start"), box(40, y + 22, 268, 36, GREY_BOX if not v else (GREEN if k == 2 else AMBER), rx=5, sw=2), *([fit(174, y + 47, v, 250, 20, True)] if v else [])]
    write("rows-and-values", "The PivotTable Fields list. Station goes in the Rows box and Sum of Minutes goes in the Values box. The PivotTable gets one line for each station", "Fill two boxes", [*parts, arrow("M330 288H348V170H380", color="#15803d"), arrow("M330 358H366", color="#b45309"), *table_pic(384, 92, small, 232, rh=35, size=18), fit(500, 352, "Sum of Minutes fills", 230, 19), fit(500, 378, "the number column", 230, 19), *foot("Groups in Rows, number in Values")])
    g, cb = grid(70, 78, 4, 6, cw=116, rh=46, hw=36, hh=28, size=20, cells=cells([["", "Member", "Visitor", "Total"], ["Castle", "10", "30", "40"], ["Harbour", "42", "78", "120"], ["Market", "44", "36", "80"], ["Park", "", "50", "50"], ["Total", "96", "194", "290"]]))
    x, y, w, h = cb("C3")
    write("rows-and-columns", "A PivotTable with stations down the side and riders across the top. The cell where Harbour and Visitor meet shows 78", "Where a row and a column meet", [*g, f'<rect x="{cb("A3")[0]}" y="{y}" width="{w * 3}" height="{h}" fill="none" stroke="#15803d" stroke-width="4"/><rect x="{x}" y="{cb("C1")[1]}" width="{w}" height="{h * 3}" fill="none" stroke="#1d4ed8" stroke-width="4"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f59e0b" fill-opacity="0.25" stroke="#c2410c" stroke-width="5"/>', *foot("Visitors rode 78 minutes from Harbour")])
    write("sum-count-average", "Three questions for the same five visitor trips. Sum: 194 minutes in total. Count: 5 trips. Average: 38.8 minutes for one trip", "Five visitor trips: 40, 38, 50, 30, 36", rows([("Sum", "194 minutes", "How much in total?"), ("Count", "5 trips", "How many?"), ("Average", "38.8 minutes", "How long is one trip?")], note="The question tells you which one to use"))
    a = [["", "Summer", "Winter"], ["Harbour", "30%", "10%"], ["Castle", "9%", "6%"], ["Market", "13%", "12%"], ["Park", "18%", "2%"]]
    b = [["", "Summer", "Winter"], ["Harbour", "75%", "25%"], ["Castle", "60%", "40%"], ["Market", "52%", "48%"], ["Park", "90%", "10%"]]
    write("percent-of-what", "Two tables of the same trips. In % of Grand Total, all the cells together make 100%. In % of Row Total, each row makes 100%: Harbour 75% and 25%, Park 90% and 10%", "A percentage of what?", two((BLUE, "% of Grand Total", [*table_pic(34, 112, a, 268, rh=40, size=17), *lines(168, 366, ["All the cells: 100%"], 260, 20)]), (GREEN, "% of Row Total", [*table_pic(338, 112, b, 268, rh=40, size=17), *lines(472, 366, ["Each row: 100%"], 260, 20)]), "Say what the percentage is a part of"))
    write("slicer-buttons", "A slicer with the buttons Member and Visitor. Member is on, and the PivotTable beside it shows only the trips of members", "A slicer: filter with a click", [box(24, 80, 220, 230, WHITE_BOX, rx=8, sw=3), fit(134, 118, "Rider", 190, 23, True), box(44, 140, 180, 62, ("#1d4ed8", "#1d4ed8"), rx=6, sw=2), fit(134, 178, "Member", 160, 22, True, fill="#ffffff"), box(44, 220, 180, 62, GREY_BOX, rx=6, sw=2), fit(134, 258, "Visitor", 160, 22), arrow("M254 172H318", color=HOT), *table_pic(330, 88, [["Station", "Trips"], ["Castle", "1"], ["Harbour", "3"], ["Market", "3"], ["Total", "7"]], 286, rh=44, size=20), fit(473, 362, "only members", 280, 20, True), *foot("The list does not change")])
    write("refresh-the-copy", "The list says 330 but the PivotTable still says 300. After Refresh, both say 330", "The PivotTable keeps a copy", [*[p for k, (t1, v, c) in enumerate((("Before Refresh", "300", RED), ("After Refresh", "330", GREEN))) for p in (fit(24, 88 + k * 168, t1, 300, 21, True, anchor="start"), box(24, 100 + k * 168, 240, 100, BLUE, rx=12, sw=3), *lines(144, 150 + k * 168, ["The list", "330 trips"], 220, 21, 32), arrow(f"M270 {150 + k * 168}H370", color="#94a3b8" if not k else "#15803d"), box(376, 100 + k * 168, 240, 100, c, rx=12, sw=3), *lines(496, 150 + k * 168, ["The PivotTable", f"{v} trips"], 220, 21, 32), fit(320, 138 + k * 168, "old copy" if not k else "Refresh", 92, 18, True))], *foot("Change the list, then Refresh")])


def pie(cx, cy, r, vals, cols=(DOT, HOT, "#15803d", "#6d28d9"), labels=None):
    out, a, tot = [], -math.pi / 2, sum(vals)
    for k, v in enumerate(vals):
        b = a + 2 * math.pi * v / tot
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{cx} {cy}L{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}A{r} {r} 0 {big} 1 {cx + r * math.cos(b):.1f} {cy + r * math.sin(b):.1f}Z" fill="{cols[k]}" stroke="#ffffff" stroke-width="3"/>')
        m = (a + b) / 2
        if labels:
            out.append(_text(round(cx + r * 0.6 * math.cos(m), 1), round(cy + r * 0.6 * math.sin(m) + 7, 1), labels[k], size=20, bold=True, fill="#ffffff"))
        a = b
    return out


def line_pic(x, y, w, h, vals, top, colour=DOT):
    pts = [(x + (k + 0.5) * w / len(vals), y + h - v / top * h) for k, v in enumerate(vals)]
    return [f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="2.5"/>', '<path d="M' + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f'" fill="none" stroke="{colour}" stroke-width="4"/>', *[f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="{colour}"/>' for a, b in pts]]


def section_6():
    names = ["Harbour", "Castle", "Market", "Park"]
    write("section-6-charts-that-tell-the-truth", "Two bar charts of the same numbers. One starts at 90 and looks dramatic, and one starts at 0 and looks calm", "", [
        *bars(50, 50, 160, 190, [96, 100], ["A", "B"], base=94), _text(34, 246, "94", size=17), tick(120, 306, False), *bars(290, 50, 160, 190, [96, 100], ["A", "B"]), _text(276, 246, "0", size=17), tick(358, 306, True), fit(130, 32, "axis from 94", 200, 20, True), fit(370, 32, "axis from 0", 200, 20, True)], 480, 340)
    parts = []
    for k, (q, n) in enumerate((("Compare groups", "Column chart"), ("Follow time", "Line chart"), ("Parts of a whole", "Pie chart"))):
        x = 24 + k * 201
        parts += [box(x, 66, 190, 56, COLS[k], rx=10, sw=3), fit(x + 95, 101, q, 180, 20, True), arrow(f"M{x + 95} 124V152"), box(x, 158, 190, 236, WHITE_BOX, rx=10, sw=2), fit(x + 95, 380, n, 180, 21, True)]
        parts += bars(x + 20, 180, 150, 150, [9, 6, 4], None, hot=0, labels=False) if k == 0 else line_pic(x + 20, 180, 150, 150, [2, 3, 5, 6, 8], 9) if k == 1 else pie(x + 95, 262, 70, [70, 30], labels=["70%", "30%"])
    write("question-to-chart", "Three questions and their charts. Compare groups: a column chart. Follow time: a line chart. Parts of a whole: a pie chart", "Which chart for which question?", parts + foot("First the question, then the chart"))
    write("order-the-bars", "Two column charts of the same data. On the left, the stations are in A to Z order. On the right, the biggest station comes first, so the order is clear", "The same numbers, two orders", two((WHITE_BOX, "A to Z", bars(44, 120, 250, 220, [73, 160, 98, 59], ["Castle", "Harbour", "Market", "Park"])), (GREEN, "Biggest first", bars(348, 120, 250, 220, [160, 98, 73, 59], ["Harbour", "Market", "Castle", "Park"], hot=0, colour=PALE)), "Biggest first: the winner is easy to see"))
    x, y, w, h = 70, 76, 520, 236
    parts = [f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="2.5"/>', fit(x + w / 2, y + h + 58, "minutes", 200, 20)]
    for k, n in enumerate((11, 1, 2, 6)):
        bx, bh = x + 20 + k * 120, n / 12 * h
        parts += [f'<rect x="{bx}" y="{y + h - bh:.1f}" width="120" height="{bh:.1f}" fill="{DOT if n > 5 else "#94a3b8"}" stroke="#ffffff" stroke-width="3"/>', _text(bx + 60, round(y + h - bh - 8, 1), str(n), size=22, bold=True)]
    parts += [_text(x + 20 + k * 120, y + h + 28, str(8 + k * 10), size=20, bold=True) for k in range(5)]
    mx = x + 20 + (24.8 - 8) * 12
    parts += [f'<path d="M{mx:.1f} 106V{y + h}" stroke="{HOT}" stroke-width="4" stroke-dasharray="9 6"/>', fit(mx + 14, 118, "mean: 24.8", 180, 21, True, anchor="start", fill=HOT)]
    write("histogram-two-hills", "A histogram of 20 trips with two hills. 11 trips are from 8 to 18 minutes and 6 trips are from 38 to 48 minutes. The mean, 24.8, is in the empty part between them", "20 trips: two hills", parts + foot("Almost nobody rides for 25 minutes"))
    pts = [[6, 120], [8, 150], [9, 135], [12, 190], [14, 205], [15, 240], [17, 250], [19, 300], [21, 310], [23, 350], [25, 340], [28, 400]]
    x, y, w, h = 90, 70, 500, 262
    px, py = x + 21 / 30 * w, y + h - 310 / 450 * h
    parts = [*dots(x, y, w, h, pts, 30, 450, hot=(8,)), f'<path d="M{px} {py + 9:.1f}V{y + h}M{px - 9} {py:.1f}H{x}" stroke="{HOT}" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/>', _text(px, y + h + 26, "21", size=20, bold=True), _text(x - 24, round(py + 7, 1), "310", size=20, bold=True), fit(x + w - 90, y + h + 48, "temperature", 180, 20), fit(x + 14, y + 16, "trips", 90, 20, anchor="start"), box(px + 24, py + 32, 108, 40, AMBER, rx=8, sw=2), fit(px + 78, py + 59, "one day", 100, 20, True)]
    write("scatter-one-dot", "A scatter chart. One dot is one day: 21 degrees across and 310 trips up. The dots go up from left to right", "One dot is one day", parts + foot("Warmer days have more trips"))
    write("correlation-third-thing", "Warm weather has an arrow to ice cream sales and an arrow to bike trips. Between ice cream and bike trips there is only a dotted line: they go together, but one does not cause the other", "The third thing", [box(190, 66, 260, 84, AMBER, rx=12, sw=3), *lines(320, 108, ["Warm weather", "the real reason"], 240, 21, 30), arrow("M250 154L170 240", color=HOT), arrow("M390 154L470 240", color=HOT), box(24, 250, 230, 84, BLUE, rx=12, sw=3), fit(139, 300, "Ice cream sales", 210, 22, True), box(386, 250, 230, 84, GREEN, rx=12, sw=3), fit(501, 300, "Bike trips", 210, 22, True), f'<path d="M258 292H382" stroke="{INK}" stroke-width="3" stroke-dasharray="5 7"/>', fit(320, 280, "together", 110, 19, True), fit(320, 322, "not a cause", 120, 19), *foot("Correlation is not cause")])
    write("cut-axis", "Two column charts of 96 and 100. The left one starts at 94, so the second column is three times as high. The right one starts at 0, and the columns are almost the same", "The same numbers: 96 and 100", two((RED, "The axis starts at 94", [*bars(80, 120, 200, 210, [96, 100], ["Shop A", "Shop B"], base=94, size=19), _text(60, 336, "94", size=20, bold=True), fit(168, 382, "B looks 3 times as big", 270, 20, True)]), (GREEN, "The axis starts at 0", [*bars(384, 120, 200, 210, [96, 100], ["Shop A", "Shop B"], size=19), _text(368, 336, "0", size=20, bold=True), fit(472, 382, "Almost the same", 270, 20, True)]), "Look at the axis first"))
    write("pie-over-100", "A pie chart with 60%, 45% and 40% has a red cross: together it is 145%. A column chart with the same numbers has a green tick", "Favourite sports: choose one or more", two((RED, "Not a whole", [*pie(168, 214, 88, [60, 45, 40], labels=["60%", "45%", "40%"]), fit(168, 338, "Together: 145%", 260, 21, True), tick(158, 374, False)]), (GREEN, "Use columns", [*bars(348, 120, 250, 190, [60, 45, 40], ["Football", "Swim", "Cycle"], size=18), tick(462, 372, True)]), "A pie must make 100%"))
    vals, nm = [160, 98, 73, 59], ["Harbour", "Market", "Castle", "Park"]
    write("label-or-headline", "The same column chart twice. The title Trips per station only names the data. The title Harbour has twice as many trips as Castle says what you found", "Which title helps the reader?", [box(24, 62, 288, 330, WHITE_BOX, rx=12, sw=3), box(328, 62, 288, 330, WHITE_BOX, rx=12, sw=3), fit(168, 108, "Trips per station", 264, 21, True), *lines(472, 101, ["Harbour has twice as", "many trips as Castle"], 268, 21, 26, False, bold=True), *bars(44, 140, 250, 200, vals, nm), *bars(348, 140, 250, 200, vals, nm, hot=0), fit(168, 384, "a label", 200, 19), fit(472, 384, "a finding", 200, 19), *foot("Say what you found")])


def person(x, y, colour, s=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{13 * s}" fill="{colour}"/><path d="M{x - 20 * s} {y + 46 * s}v{-10 * s}a{20 * s} {20 * s} 0 0 1 {40 * s} 0v{10 * s}Z" fill="{colour}"/>'


def section_7():
    four = (("Descriptive", "What happened?"), ("Diagnostic", "Why?"), ("Predictive", "What next?"), ("Prescriptive", "What should we do?"))
    write("section-7-kinds-of-data", "Four steps going up: what happened, why, what next and what should we do", "", [p for k, (a, b) in enumerate((("1", "What happened?"), ("2", "Why?"), ("3", "What next?"), ("4", "What to do?"))) for p in (box(20 + k * 72, 250 - k * 66, 224, 58, COLS[k], rx=8, sw=3), fit(132 + k * 72, 286 - k * 66, b, 208, 21, True))], 480, 340)
    write("structured-and-unstructured", "Two groups. Structured data: a table of trips, a price list, a list of members. Unstructured data: messages, photos, videos and phone calls", "Does it fit in a table?", two((GREEN, "Structured", [*table_pic(40, 120, [["Day", "Station", "Min"], ["Sat", "Park", "35"], ["Sun", "Market", "12"], ["Sun", "Castle", "20"]], 256, rh=40, size=18), *lines(168, 350, ["A field for each fact", "Easy to sort and count"], 264, 20, 28, False)]), (AMBER, "Unstructured", [box(348, 118, 248, 56, WHITE_BOX, rx=14, sw=2), fit(472, 153, "“The app is so slow!”", 230, 19), box(348, 188, 110, 100, WHITE_BOX, rx=6, sw=2), '<circle cx="376" cy="214" r="10" fill="#f59e0b"/><path d="M354 282l32-40 24 26 16-16 26 30Z" fill="#15803d"/>', box(476, 188, 120, 100, WHITE_BOX, rx=6, sw=2), '<path d="M520 214v48l38-24Z" fill="#b91c1c"/>', *lines(472, 338, ["Text, photos, video, sound", "You must read or look first"], 264, 20, 28, False)]), "Structured data goes straight into a spreadsheet"))
    parts = [box(24, 62, 592, 76, BLUE, rx=12, sw=3), *lines(320, 100, ["What happened?", "Trips fell from 205 to 160 in week 3"], 570, 21, 30), arrow("M320 142V170", color=HOT), fit(320, 198, "Why? Three ideas", 300, 22, True)]
    for k, (a, b, c) in enumerate((("Rain", "2 days, like week 1", 0), ("Price", "3, no change", 0), ("Broken bikes", "from 2 to 12", 1))):
        parts += [box(24 + k * 201, 214, 190, 176, GREEN if c else GREY_BOX, rx=12, sw=3), *lines(119 + k * 201, 266, [a, b], 178, 20, 32), tick(107 + k * 201, 356, bool(c), 1.2)]
    write("describe-then-diagnose", "First what happened: trips fell from 205 to 160. Then three ideas: rain, no; price, no; broken bikes, yes, from 2 to 12", "First what, then why", parts + foot("The data supports one of the ideas"))
    write("four-kinds-of-analysis", "Four steps going up. Descriptive: what happened? Diagnostic: why? Predictive: what next? Prescriptive: what should we do?", "Four kinds of analysis", [p for k, (a, b) in enumerate(four) for p in (box(24 + k * 118, 318 - k * 84, 238, 74, COLS[k], rx=10, sw=3), *lines(143 + k * 118, 355 - k * 84, [a, b], 226, 21, 28))] + foot("Each step needs the one before it"))
    write("four-sources", "Four sources of data. A survey asks people. A sensor measures, such as a counter on a bike path. A record is made when something happens, such as a sale. Open data is shared by others for everyone to use", "Four places to get data", rows([("Survey", "You ask people", "Are the bikes comfortable?"), ("Sensor", "A machine measures", "A counter on the bike path"), ("Records", "You write down what happens", "Every trip, sale and repair"), ("Open data", "Others share it with everyone", "Weather and city numbers")]))
    write("fair-question", "A pushing question, Do you love our great new bikes, has a cross. A fair question, How comfortable was your bike, 1 to 5, has a tick", "Ask, do not push", [box(24, 66, 592, 150, RED, rx=12, sw=3), tick(52, 146, False, 1.5), *lines(350, 140, ["“Do you love our great new bikes?”", "It pushes people to say yes"], 480, 22, 36), box(24, 236, 592, 160, GREEN, rx=12, sw=3), tick(50, 318, True, 1.5), fit(350, 280, "“How comfortable was your bike?”", 480, 24, True), *[p for k in range(5) for p in (f'<circle cx="{210 + k * 70}" cy="330" r="25" fill="#ffffff" stroke="#15803d" stroke-width="3"/>', _text(210 + k * 70, 338, str(k + 1), size=22, bold=True))], fit(210, 382, "not at all", 100, 19), fit(490, 382, "very", 100, 19), *foot("Fair questions give honest data")])
    ok = (("Date", 1), ("Name", 0), ("Station", 1), ("Phone number", 0), ("Minutes", 1), ("Home address", 0))
    write("only-what-you-need", "A form with six fields. Date, station and minutes have a tick: the question needs them. Name, phone number and home address have a cross: the question does not need them", "Which station is the busiest?", [p for k, (a, c) in enumerate(ok) for p in (box(24 + (1 - c) * 304, 112 + k // 2 * 90, 288, 76, GREEN if c else RED, rx=10, sw=3), fit(150 + (1 - c) * 304, 158 + k // 2 * 90, a, 190, 22, True), tick(262 + (1 - c) * 304, 154 + k // 2 * 90, bool(c), 1.2))] + [fit(168, 94, "Needed", 260, 22, True), fit(472, 94, "Not needed", 260, 22, True)] + foot("Do not collect it, and nobody can lose it"))
    parts = [box(24, 66, 400, 270, GREEN, rx=20, sw=3), box(440, 66, 176, 270, GREY_BOX, rx=20, sw=3), fit(224, 100, "Asked in the app", 380, 22, True), fit(528, 100, "Not asked", 160, 22, True)]
    parts += [person(74 + k % 4 * 100, 146 + k // 4 * 96, "#15803d", 1.1) for k in range(7)] + [person(484 + k % 2 * 88, 146 + k // 2 * 96, "#64748b", 1.1) for k in range(3)] + [fit(224, 322, "“The app is easy!”", 380, 20), fit(528, 322, "It did not open", 164, 19)]
    write("who-is-missing", "Ten people. Seven who use the app are inside the survey circle and say that it is easy. Three who could not open the app are outside, and nobody asked them", "Who is missing?", parts + [fit(320, 380, "The answer looks better than it is", 580, 21, True)] + foot("Bias: one side is not heard"))


def kpi(x, y, w, h, small, big, extra, c=BLUE):
    return [box(x, y, w, h, c, rx=8, sw=2.5), fit(x + w / 2, y + 24, small, w - 10, 18), fit(x + w / 2, y + h / 2 + 18, big, w - 10, 32, True), *([fit(x + w / 2, y + h - 10, extra, w - 10, 18)] if extra else [])]


def section_8():
    sn = ["Harbour", "Castle", "Market", "Park"]
    write("section-8-build-a-dashboard", "A dashboard with three big numbers at the top, two charts and a row of slicer buttons", "", [box(10, 10, 460, 320, WHITE_BOX, rx=10, sw=3), *[p for k, (a, b) in enumerate((("Trips", "500"), ("Change", "+25%"), ("Best day", "Sat"))) for p in (box(24 + k * 146, 24, 140, 70, COLS[k], rx=8, sw=2), fit(94 + k * 146, 48, a, 130, 18), fit(94 + k * 146, 82, b, 130, 28, True))],
        *bars(34, 110, 190, 130, [200, 90, 130, 80], ["H", "C", "M", "P"], hot=0), *bars(262, 110, 190, 130, [140, 200, 160], ["Fri", "Sat", "Sun"], hot=1), box(34, 278, 200, 38, ("#1d4ed8", "#1d4ed8"), rx=6, sw=2), fit(134, 304, "Member", 180, 19, True, fill="#ffffff"), box(246, 278, 200, 38, GREY_BOX, rx=6, sw=2), fit(346, 304, "Visitor", 180, 19)], 480, 340)
    write("dashboard-layout", "A plan for a dashboard. A headline is at the top, then three big numbers, then two charts side by side, a slicer with buttons on the left, and the source at the bottom", "A plan on paper", [box(24, 58, 592, 398, WHITE_BOX, rx=10, sw=3), box(40, 72, 560, 50, AMBER, rx=8, sw=2), fit(320, 105, "1. Headline: what we found", 540, 22, True),
        *[p for k in range(3) for p in (box(40 + k * 190, 134, 180, 70, BLUE, rx=8, sw=2), fit(130 + k * 190, 176, ("2. Number", "2. Number", "2. Number")[k], 170, 21, True))], box(40, 216, 128, 184, PURPLE, rx=8, sw=2), *lines(104, 308, ["4. Slicer", "buttons"], 116, 20, 28), box(180, 216, 204, 184, GREEN, rx=8, sw=2), *lines(282, 308, ["3. Chart", "Where?"], 180, 21, 30), box(396, 216, 204, 184, GREEN, rx=8, sw=2), *lines(498, 308, ["3. Chart", "When?"], 180, 21, 30), box(40, 410, 560, 34, GREY_BOX, rx=6, sw=2), fit(320, 434, "5. Source and date", 540, 19)])
    write("three-kpis", "Three boxes with big numbers. Trips 500, up 25% from last week. Visitors 58%. Busiest day Saturday", "Three numbers in two seconds", [*kpi(24, 90, 190, 210, "Trips", "500", "up 25%", BLUE), *kpi(225, 90, 190, 210, "Visitors", "58%", "288 of 500 trips", GREEN), *kpi(426, 90, 190, 210, "Busiest day", "Sat", "200 trips", AMBER), fit(320, 350, "Small words tell the reader what the number means", 580, 20), *foot("Three to five numbers, not ten")])
    write("two-pivots-one-list", "One list of trips has two arrows. One goes to a PivotTable by station with a chart, and one goes to a PivotTable by day with a chart", "One list, two questions", [box(210, 58, 220, 62, AMBER, rx=10, sw=3), fit(320, 98, "The list of trips", 200, 23, True), arrow("M260 122V130H168V160", color=HOT), arrow("M380 122V130H472V160", color=HOT), box(24, 164, 288, 230, BLUE, rx=12, sw=3), fit(168, 196, "Where?", 260, 22, True), *bars(48, 206, 240, 150, [200, 90, 130, 80], sn, hot=0), box(328, 164, 288, 230, GREEN, rx=12, sw=3), fit(472, 196, "When?", 260, 22, True), *bars(352, 206, 240, 150, [140, 200, 160], ["Fri", "Sat", "Sun"], hot=1), *foot("A PivotTable and a chart for each question")])
    write("slicer-connections", "One slicer for Rider with two arrows. Both arrows go to charts: trips for each station and trips for each day. One click changes both", "One slicer, two connections", [box(24, 130, 170, 190, WHITE_BOX, rx=8, sw=3), fit(109, 164, "Rider", 150, 22, True), box(40, 180, 138, 54, ("#1d4ed8", "#1d4ed8"), rx=6, sw=2), fit(109, 214, "Member", 126, 21, True, fill="#ffffff"), box(40, 246, 138, 54, GREY_BOX, rx=6, sw=2), fit(109, 280, "Visitor", 126, 21), arrow("M200 190H236V140H268", color=HOT), arrow("M200 260H236V310H268", color=HOT),
        box(276, 58, 340, 160, WHITE_BOX, rx=12, sw=3), *bars(300, 74, 290, 110, [74, 40, 70, 28], sn), box(276, 230, 340, 164, WHITE_BOX, rx=12, sw=3), *bars(300, 246, 290, 112, [92, 66, 54], ["Fri", "Sat", "Sun"]), *foot("One click changes both charts")])
    write("five-checks", "A list with five ticks: refresh, clear the slicers, titles fit, units and dates, ask a friend", "Five checks before you share", [p for k, a in enumerate(("Refresh all the PivotTables", "Clear the slicers and check the total", "Do the titles fit the numbers?", "Are there units and dates?", "Ask a friend: what is the message?")) for p in (box(24, 60 + k * 80, 592, 70, COLS[k], rx=10, sw=3), tick(50, 98 + k * 80, True, 1.3), fit(108, 103 + k * 80, a, 490, 22, True, anchor="start"))])


def section_9():
    e = [100, 160, 440, 260]
    write("section-9-final-project", "A sign that says Sunday with a question mark, a chart and a certificate", "", [box(24, 40, 190, 110, ("#1d4ed8", "#1d4ed8"), rx=12, sw=3), fit(119, 88, "OPEN ON", 170, 22, True, fill="#ffffff"), fit(119, 126, "SUNDAY?", 170, 30, True, fill="#ffffff"), f'<path d="M119 150V300" stroke="{INK}" stroke-width="8"/>', *bars(246, 40, 200, 130, e, ["M", "W", "Sa", "Su"], hot=3, size=17), box(246, 210, 200, 110, AMBER, rx=6, sw=3), fit(346, 244, "CERTIFICATE", 184, 20, True), '<path d="M270 262H422M290 280H402" stroke="#b45309" stroke-width="3"/><circle cx="414" cy="298" r="15" fill="#c2410c"/>'], 480, 340)
    write("final-project-steps", "Four steps with arrows: read the brief and plan, clean the data, find the answers, and report with a dashboard and a recommendation", "The final project", rows([("1. Plan", "Read the brief", "Write three questions"), ("2. Clean", "Fix a copy of the list", "Write a log"), ("3. Analyse", "Compare one normal day", "Take away the cost"), ("4. Report", "One dashboard", "Four sentences")]))
    write("sunday-dashboard", "A dashboard. Headline: Open on Sundays. Three big numbers: 33 customers, 260 earned, 140 left after the costs. A column chart shows the money earned: Monday 100, Wednesday 160, Saturday 440 and Sunday 260", "", [box(16, 12, 608, 456, WHITE_BOX, rx=12, sw=3), fit(320, 52, "Open the shop on Sundays", 560, 28, True), *kpi(36, 70, 180, 104, "Customers", "33", "", BLUE), *kpi(230, 70, 180, 104, "Earned", "260", "", GREEN), *kpi(424, 70, 180, 104, "Left after costs", "140", "", AMBER), fit(320, 206, "Sunday earns more than Monday and Wednesday", 570, 20, True), *bars(80, 214, 480, 190, e, ["Mon", "Wed", "Sat", "Sun"], hot=3, size=20), fit(320, 456, "Mean for one day in June. Source: sales list of the shop.", 570, 18)])


if __name__ == "__main__":
    which = [int(a) for a in sys.argv[1:]] or range(1, 10)
    for k in which:
        if f"section_{k}" in globals():
            globals()[f"section_{k}"]()
