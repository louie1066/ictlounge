"""Draws the Section 9 (Data Analysis) SVG diagrams for Python Course 2 into images/python-course-2/.

Run:  python3 scripts/make_python2_diagrams_s9.py
Uses the shared helpers and look of scripts/make_python2_diagrams.py and the doc() page from make_python2_diagrams_s8.py.
Every diagram gets a <title>; the lesson JSON carries the longer alt text.
"""
from make_python2_diagrams import (AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, arrow, box, chip, code_panel, cross,
                                   lines2, save, text, tick)
from make_python2_diagrams_s8 import doc

G, R, A = "#15803d", "#b91c1c", "#b45309"


def cells(x, y, labels, w=70, h=48, col=BLUE, size=24, gap=6, mono=True):
    out = []
    for k, lab in enumerate(labels):
        out += chip(x + k * (w + gap), y, w, h, lab, col, size=size, mono=mono, bold=False)
    return out


def pipeline():
    b = [text(320, 38, "The analysis pipeline", 28, bold=True)]
    stages = [("1 Load", "read the file", BLUE), ("2 Clean", "skip bad rows", AMBER), ("3 Analyse", "totals, groups", GREEN), ("4 Report", "show the results", PURPLE)]
    for k, (name, sub, col) in enumerate(stages):
        x = 12 + k * 156
        b.append(box(x, 70, 126, 110, col))
        b.append(text(x + 63, 118, name, 23, bold=True))
        lab = sub.split(" ", 1)
        b += lines2(x + 63, 150, lab[0], lab[1], size=19)
        if k < 3:
            b.append(arrow(f"M{x + 128} 125H{x + 154}"))
    b.append(box(20, 230, 600, 120, GREY))
    b += [text(320, 276, "Each stage has one job.", 24, bold=True), text(320, 316, "The result of one stage feeds the next stage.", 24)]
    save("data-pipeline.svg", "The analysis pipeline: 1 Load the file, 2 Clean by skipping bad rows, 3 Analyse with totals and groups, 4 Report the results. The result of each stage feeds the next", b, h=380)


def parallel():
    b = [text(320, 36, "Load the file into two lists", 27, bold=True)]
    b += doc(20, 60, 200, 230, "weather.txt", ["Mon,18", "Tue,21", "Wed,19", "Thu,24", "Fri,16"], 23, WHITE)
    b += [arrow("M226 190H276")]
    b += [text(450, 84, "days", 23, bold=True, mono=True), text(450, 284, "temps", 23, bold=True, mono=True)]
    b += cells(290, 100, ["Mon", "Tue", "Wed", "Thu", "Fri"], w=60, h=46, col=BLUE, size=21)
    b += cells(290, 206, ["18", "21", "19", "24", "16"], w=60, h=46, col=GREEN, size=21)
    for k in range(5):
        b.append(f'<path d="M{320 + k * 66} 148V204" stroke="{LINE}" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    b.append(box(20, 336, 600, 90, GREY))
    b += [text(320, 372, "Position 3 in both lists is the same reading:", 22, bold=True), text(320, 405, "days[3] is Thu and temps[3] is 24", 22, mono=True)]
    save("data-parallel-arrays.svg", "The file weather.txt holds the lines Mon,18 and Tue,21 down to Fri,16. Loading it makes two parallel lists: days holds Mon, Tue, Wed, Thu, Fri and temps holds 18, 21, 19, 24, 16. The same place in each list belongs to the same reading", b, h=450)


def bad_rows():
    b = [text(320, 36, "Raw data can hold bad rows", 27, bold=True)]
    rows = [("Mon,18", True, "good"), ("Tue,", False, "number missing"), ("Wed,abc", False, "not a number"), ("Thu,24", True, "good"), ("Fri,18", True, "good")]
    b += doc(20, 56, 190, 290, "weather.txt", [r[0] for r in rows], 24, WHITE)
    for k, (_, ok, why) in enumerate(rows):
        y = 62 + 62 + k * 36 - 8
        b.append(tick(250, y - 6, 12) if ok else cross(250, y - 6, 11))
        b.append(text(280, y, why, 22, anchor="start", bold=not ok, fill=G if ok else R))
    b.append(box(20, 372, 600, 70, AMBER))
    b += [text(320, 415, "A bad row is missing a part or holds the wrong kind of data", 20, bold=True)]
    save("data-bad-rows.svg", "The file weather.txt has five rows. Mon,18, Thu,24 and Fri,18 are good. Tue, is a bad row because the number is missing. Wed,abc is a bad row because abc is not a number. A bad row is missing a part or holds the wrong kind of data", b, h=470)


def try_except():
    b = [text(320, 36, "try and except", 27, bold=True)]
    b += chip(150, 60, 340, 64, "try:  t = int(p[1])", BLUE, size=26, mono=True)
    b += [arrow("M250 126L130 188"), arrow("M390 126L510 188")]
    b += [text(130, 160, "it works", 22, bold=True, fill=G), text(510, 160, "ValueError", 22, bold=True, fill=R)]
    b.append(box(20, 192, 220, 100, GREEN))
    b += lines2(130, 232, "use the number,", "add it to the lists", size=21)
    b.append(box(400, 192, 220, 100, RED))
    b += lines2(510, 232, "except ValueError:", "skip the row", size=21)
    b += [arrow("M130 296V330"), arrow("M510 296V330")]
    b.append(box(20, 334, 600, 70, GREY))
    b += [text(320, 378, "Then the loop carries on with the next row", 23, bold=True)]
    save("data-try-except.svg", "A flow of try and except. The program tries t = int(p[1]). If it works, it uses the number and adds it to the lists. If it gives a ValueError, the except part skips the row. Then the loop carries on with the next row", b, h=430)


def skip_count():
    b = [text(320, 36, "Skip the bad rows, count them", 27, bold=True)]
    rows = [("Mon,18", True), ("Thu,24", True), ("Fri,18", True), ("Tue,", False), ("Wed,abc", False)]
    for k, (r, ok) in enumerate(rows):
        y = 62 + k * 62
        b += chip(20, y, 170, 48, r, GREEN if ok else RED, size=23, mono=True, bold=False)
        b.append(arrow(f"M194 {y + 24}H{300 if ok else 340}"))
    b.append(box(304, 54, 300, 192, BLUE))
    b += [text(454, 124, "good rows", 24, bold=True), text(454, 160, "go in the", 21), text(454, 188, "days and temps lists", 21)]
    b.append(box(344, 252, 260, 130, AMBER))
    b += [text(474, 296, "skipped = skipped + 1", 20, bold=True, mono=True), text(474, 348, "skipped is 2", 26, bold=True)]
    b.append(text(320, 418, "Say how many rows you skipped", 22, bold=True))
    save("data-skip-count.svg", "Of the five rows, Mon,18 and Thu,24 and Fri,18 are good and go into the days and temps lists. The bad rows Tue, and Wed,abc are skipped, and the program adds 1 to a skipped counter each time, so skipped is 2", b, h=440)


def average():
    b = [text(320, 36, "The average of the good readings", 27, bold=True)]
    b += cells(160, 62, ["18", "24", "18"], w=100, h=56, col=GREEN, size=28)
    b += [arrow("M320 124V160")]
    b.append(box(120, 164, 400, 70, BLUE))
    b += [text(320, 210, "total = 18 + 24 + 18 = 60", 25, bold=True, mono=True)]
    b += [arrow("M320 238V270")]
    b.append(box(60, 274, 520, 84, GREEN))
    b += [text(320, 306, "average = total / len(temps)", 23, bold=True, mono=True), text(320, 340, "= 60 / 3 = 20.0", 23, bold=True, mono=True)]
    b.append(box(60, 380, 520, 60, RED))
    b += [cross(100, 410, 13), text(340, 418, "Not 60 / 5 lines: 2 rows were skipped", 21, bold=True)]
    save("data-average.svg", "The good readings are 18, 24 and 18. The total is 60. The average is the total divided by the number of good readings, 60 divided by 3, which is 20.0. It is not 60 divided by 5 lines, because two rows were skipped", b, h=460)


def highest():
    b = [text(320, 36, "Find the highest reading", 27, bold=True)]
    b += [text(105 + k * 150, 78, f"place {k}", 20, fill=LINE) for k in range(3)]
    for k, v in enumerate(["18", "24", "18"]):
        b += chip(40 + k * 150, 92, 130, 56, v, GREEN if k == 1 else BLUE, size=26, mono=True, bold=k == 1)
    for k, v in enumerate(["Mon", "Thu", "Fri"]):
        b += chip(40 + k * 150, 158, 130, 44, v, GREY, size=22, mono=True, bold=False)
    b += [arrow("M320 290V212")]
    b += [text(320, 322, "best = 1", 30, bold=True, mono=True)]
    b.append(box(60, 346, 520, 70, PURPLE))
    b += [text(320, 391, "days[best] is Thu and temps[best] is 24", 22, bold=True, mono=True)]
    b.append(text(344, 262, "place of the highest", 21, bold=True, anchor="start"))
    save("data-highest.svg", "Three readings sit in places 0, 1 and 2 with the values 18, 24 and 18 and the days Mon, Thu and Fri. The program keeps the place of the highest in best, which is 1. Then days[best] gives Thu and temps[best] gives 24", b, h=440)


def categories():
    b = [text(320, 36, "Sort each reading into a category", 27, bold=True)]
    b.append(f'<path d="M30 110H610" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>')
    b += [text(215, 86, "15", 24, bold=True, mono=True), text(425, 86, "22", 24, bold=True, mono=True)]
    b += [f'<path d="M215 100V122M425 100V122" stroke="{LINE}" stroke-width="4"/>']
    b += [box(30, 140, 180, 80, BLUE), text(120, 172, "cold", 24, bold=True), text(120, 204, "t < 15", 21, mono=True)]
    b += [box(230, 140, 190, 80, GREEN), text(325, 172, "mild", 24, bold=True), text(325, 204, "t < 22", 21, mono=True)]
    b += [box(440, 140, 170, 80, RED), text(525, 172, "hot", 24, bold=True), text(525, 204, "else", 21, mono=True)]
    b += [text(120, 266, "cold = cold + 1", 19, mono=True), text(325, 266, "mild = mild + 1", 19, mono=True), text(525, 266, "hot = hot + 1", 19, mono=True)]
    b.append(box(20, 304, 600, 100, GREY))
    b += [text(320, 346, "One counter for each category.", 23, bold=True), text(320, 382, "if / elif / else: each reading goes one way only", 22)]
    save("data-categories.svg", "A number line with two limits, 15 and 22. A reading under 15 is cold and adds to the cold counter. A reading from 15 to 21 is mild and adds to the mild counter. A reading of 22 or more is hot and adds to the hot counter. Each category has its own counter, and if, elif and else send each reading one way only", b, h=430)


def adds_up():
    b = [text(320, 36, "The counters add up", 27, bold=True)]
    for k, (lab, n, col) in enumerate([("cold", "0", BLUE), ("mild", "2", GREEN), ("hot", "1", RED)]):
        x = 20 + k * 130
        b.append(box(x, 70, 112, 110, col))
        b += [text(x + 56, 108, lab, 24, bold=True), text(x + 56, 160, n, 40, bold=True, mono=True)]
    b += [text(430, 140, "=", 40, bold=True), box(470, 70, 140, 110, PURPLE), text(540, 108, "good", 22, bold=True), text(540, 160, "3", 40, bold=True, mono=True)]
    b.append(box(40, 220, 560, 70, GREY))
    b += [text(320, 264, "0 + 2 + 1 = 3 = len(temps)", 26, bold=True, mono=True)]
    b.append(box(40, 316, 560, 70, AMBER))
    b += [text(320, 360, "If they do not match, there is a bug", 24, bold=True)]
    save("data-counters-add-up.svg", "The cold counter is 0, the mild counter is 2 and the hot counter is 1. They add up to 3, which equals the number of good readings, len(temps). If the counters do not add up to the number of good readings, there is a bug", b, h=420)


def fstring():
    b = [text(320, 36, "An f-string puts values into text", 27, bold=True)]
    b += chip(60, 60, 520, 62, 'f"{day}: {t} degrees"', BLUE, size=28, mono=True, bold=False)
    b += [arrow("M200 126V176"), arrow("M370 126V176")]
    b += [text(214, 160, "day", 20, mono=True, bold=True, anchor="start"), text(384, 160, "t", 20, mono=True, bold=True, anchor="start")]
    b += chip(120, 180, 160, 52, '"Thu"', GREEN, size=26, mono=True)
    b += chip(300, 180, 140, 52, "24", GREEN, size=26, mono=True)
    b += [arrow("M320 238V280")]
    b.append(box(120, 284, 400, 66, PURPLE))
    b += [text(320, 328, "Thu: 24 degrees", 28, bold=True, mono=True)]
    b.append(text(320, 392, "Start with f, then put each name in { }", 22, bold=True))
    save("data-fstring-report.svg", "The f-string f\"{day}: {t} degrees\" has two slots, day and t. The slots are filled with the values Thu and 24, so the program shows Thu: 24 degrees. An f-string starts with f and each name goes in curly brackets", b, h=420)


def columns():
    b = [text(320, 36, "Line up the columns", 27, bold=True)]
    b += [text(320, 76, 'f"{day:<6}{t:>4}"', 26, bold=True, mono=True)]
    for r, (d, t) in enumerate([("Mon", "18"), ("Thu", "24"), ("Fri", "9")]):
        y = 104 + r * 66
        for k in range(10):
            x = 100 + k * 44
            col = BLUE if k < 6 else GREEN
            b.append(f'<rect x="{x}" y="{y}" width="42" height="52" rx="4" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>')
        for k, ch in enumerate(d):
            b.append(text(100 + k * 44 + 21, y + 35, ch, 26, mono=True, bold=True))
        for k, ch in enumerate(t.rjust(4)):
            if ch != " ":
                b.append(text(100 + (6 + k) * 44 + 21, y + 35, ch, 26, mono=True, bold=True))
    b += [text(232, 320, "{day:<6}", 22, mono=True, bold=True, fill=BLUE[1]), text(232, 350, "left, 6 wide", 21)]
    b += [text(496, 320, "{t:>4}", 22, mono=True, bold=True, fill=GREEN[1]), text(496, 350, "right, 4 wide", 21)]
    b.append(box(20, 372, 600, 60, GREY))
    b += [text(320, 410, "Width and alignment make the columns straight", 22, bold=True)]
    save("data-columns.svg", "The f-string f\"{day:<6}{t:>4}\" gives each day a space 6 characters wide, with the text on the left, and each temperature a space 4 characters wide, with the number on the right. The rows Mon 18, Thu 24 and Fri 9 line up in straight columns", b, h=450)


def report_layout():
    b = [text(320, 36, "A tidy report", 27, bold=True)]
    b += code_panel(60, 60, 360, 220, ["WEATHER REPORT", "--------------", "Readings: 3", "Skipped: 2", "Average: 20.0"], size=24)
    b += [arrow("M436 100H480"), text(560, 106, "heading", 24, bold=True), arrow("M436 168H480"), text(560, 174, "results", 24, bold=True)]
    b.append(box(40, 312, 560, 100, GREY))
    b += [text(320, 354, "Headings first, then the results.", 24, bold=True), text(320, 390, "One f-string for each line of results", 22)]
    save("data-report-layout.svg", "A tidy report has a heading, WEATHER REPORT, and a line of dashes first. Then come the results, one on each line: Readings: 3, Skipped: 2 and Average: 20.0. Each result line is made with an f-string", b, h=440)


def bar_repeat():
    b = [text(320, 36, "A bar is a character times a number", 27, bold=True)]
    b += chip(40, 60, 260, 56, '"#" * 5', BLUE, size=28, mono=True, bold=False)
    b += [arrow("M310 88H350")]
    for k in range(5):
        b.append(box(366 + k * 44, 62, 40, 52, GREEN, rx=6))
        b.append(text(386 + k * 44, 98, "#", 28, mono=True, bold=True))
    b += chip(40, 150, 260, 56, '"-" * 10', BLUE, size=28, mono=True, bold=False)
    b += [arrow("M310 178H350")]
    b += [text(488, 190, "----------", 30, mono=True, bold=True)]
    b += chip(40, 240, 260, 56, '"ab" * 3', BLUE, size=28, mono=True, bold=False)
    b += [arrow("M310 268H350")]
    b += [text(450, 280, "ababab", 30, mono=True, bold=True)]
    b.append(box(40, 326, 560, 70, GREY))
    b += [text(320, 370, "The number says how many times to repeat", 23, bold=True)]
    save("data-bar-repeat.svg", "Multiplying a string by a number repeats it. \"#\" * 5 makes five hash characters, \"-\" * 10 makes ten dashes and \"ab\" * 3 makes ababab. The number says how many times to repeat. This is how a text bar chart draws a bar", b, h=420)


def bar_label():
    b = [text(320, 36, "Label first, then the bar", 27, bold=True)]
    b += code_panel(60, 60, 520, 112, ["Mon  ##################", "Thu  ########################", "Fri  ##################"], size=19)
    b += [text(104, 236, "label", 22, bold=True, fill=BLUE[1]), text(300, 236, "bar", 22, bold=True, fill=GREEN[1])]
    b += [arrow("M104 208V178"), arrow("M300 208V178")]
    b.append(box(40, 290, 560, 100, GREY))
    b += [text(320, 332, 'bar = "#" * t', 25, mono=True, bold=True), text(320, 368, 'print(f"{day:<5}{bar}")', 22, mono=True)]
    save("data-bar-label.svg", "A text bar chart has one line for each reading. Each line starts with a label, the day, then the bar. Mon has a bar of 18 hashes, Thu has 24 and Fri has 18. The code makes the bar with \"#\" * t and prints the label and the bar with an f-string", b, h=420)


def bar_scale():
    b = [text(320, 36, "Scale big numbers down", 27, bold=True)]
    data = [("120", 12), ("45", 4), ("80", 8)]
    for k, (v, n) in enumerate(data):
        y = 64 + k * 66
        b += [text(70, y + 36, v, 26, mono=True, bold=True, anchor="end")]
        b += [arrow(f"M84 {y + 28}H116")]
        for j in range(n):
            b.append(box(126 + j * 36, y + 6, 32, 44, GREEN, rx=4))
    b.append(box(40, 272, 560, 70, AMBER))
    b += [text(320, 316, "n = int(s / 10)   so   1 # = 10", 26, mono=True, bold=True)]
    b.append(box(40, 360, 560, 60, GREY))
    b += [text(320, 398, "Divide every value by the same number", 22, bold=True)]
    save("data-bar-scale.svg", "Big numbers make bars too long, so the program scales them down. Dividing by 10, the value 120 gets 12 hash characters, 45 gets 4 and 80 gets 8. One hash stands for 10. Every value is divided by the same number so the bars keep their shape", b, h=450)


def project_plan():
    b = [text(320, 36, "The weather data analyser", 27, bold=True)]
    stages = [("Load", "weather.txt", BLUE), ("Clean", "skip + count", AMBER), ("Analyse", "average, top, groups", GREEN), ("Report", "print + bars", PURPLE)]
    for k, (name, sub, col) in enumerate(stages):
        x = 14 + k * 156
        b.append(box(x, 62, 126, 96, col))
        b += [text(x + 63, 98, name, 23, bold=True)]
        for j, part in enumerate(sub.split(" ", 1) if k in (1, 3) else sub.split(", ", 1) if k == 2 else [sub]):
            b.append(text(x + 63, 128 + j * 22, part, 17))
        if k < 3:
            b.append(arrow(f"M{x + 128} 110H{x + 154}"))
    b += code_panel(60, 184, 330, 262, ["WEATHER REPORT", "Readings: 3", "Skipped: 2", "Average: 20.0", "Hottest: Thu 24", "Cold: 0", "Mild: 2", "Hot: 1"], size=19)
    b += code_panel(60, 458, 330, 84, ["CHART", "Mon  ######"], size=19)
    b += [arrow("M410 316H450"), text(530, 308, "build one", 22, bold=True), text(530, 338, "stage at a time", 22, bold=True)]
    save("data-project-plan.svg", "The plan for the weather analyser: load weather.txt, clean by skipping and counting bad rows, analyse with the average, the hottest day and group counts, then report with printed results and a text bar chart. The report shows WEATHER REPORT, Readings, Skipped, Average, Hottest, Cold, Mild, Hot and a CHART with one bar for each day. Build one stage at a time", b, h=560)


if __name__ == "__main__":
    for fn in (pipeline, parallel, bad_rows, try_except, skip_count, average, highest, categories, adds_up, fstring, columns, report_layout,
               bar_repeat, bar_label, bar_scale, project_plan):
        fn()
    print("wrote 16 Section 9 diagrams")
