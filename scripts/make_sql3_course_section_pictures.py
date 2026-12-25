#!/usr/bin/env python3
"""Section pictures for SQL Advanced (images/sql-course-3/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
One picture is added with each new section."""
from section_pics_lib import *

c = Course("sql-course-3")

# 1 Queries in Steps
p = Pic("Two named steps, totals and big, lead down to a main query. Beside them, a calendar shows November with 1 order, December with 0 and January with 3")
for k, (name, col) in enumerate((("totals", AMBER), ("big", PURPLE), ("SELECT", GREEN))):
    y = 22 + k * 82
    p.rect(20, y, 190, 54, col); p.text(115, y + 35, name, 22, True)
    if k < 2:
        p.line(f"M115 {y + 60}V{y + 74}")
for r, (a, b) in enumerate((("month", "orders"), ("Nov", "1"), ("Dec", "0"), ("Jan", "3"))):
    for k, v in enumerate((a, b)):
        p.rect(266 + k * 95, 40 + r * 46, 95, 46, GREY if r == 0 else AMBER if r == 2 else WHITE, 0, 2)
        p.text(313 + k * 95, 70 + r * 46, v, 20, bold=(r in (0, 2)))
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "WITH: one step at a time", 21, True)
c.add(1, "section-1-steps.svg", p)

# 2 Tables That Join Themselves
p = Pic("A small staff tree. Ada is at the top, Bea and Cal are below her, and Dot and Edie are below Cal")
for d in ("M240 64V88H130V112", "M240 64V88H350V112", "M350 156V180H280V204", "M350 156V180H420V204"):
    p.line(d, arrow=False)
for x, y, name, col in ((240, 20, "Ada", AMBER), (130, 112, "Bea", PURPLE), (350, 112, "Cal", PURPLE), (280, 204, "Dot", GREEN), (420, 204, "Edie", GREEN)):
    p.rect(x - 52, y, 104, 44, col); p.text(x, y + 30, name, 22, True)
p.text(110, 232, "manager_id", 18, True, mono=True); p.text(110, 256, "= staff_id", 18, True, mono=True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "One table, joined to itself", 21, True)
c.add(2, "section-2-tree.svg", p)

# 3 Ranking with Windows
p = Pic("A winners' stand. Two games share place 1, nobody has place 2, and one game has place 3")
for x, y, h, n, name, col in ((40, 92, 168, "1", "Planet", AMBER), (184, 92, 168, "1", "Volcano", AMBER), (328, 164, 96, "3", "Garden", GREEN)):
    p.rect(x, y, 112, h, col); p.text(x + 56, y + h / 2 + 18, n, 48, True); p.text(x + 56, y - 14, name, 20, True)
p.text(384, 92, "no place 2", 18, True)
p.text(168, 40, "367 each: a tie", 20, True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "RANK() OVER (...)", 21, True, mono=True)
c.add(3, "section-3-ranks.svg", p)

# 4 Change over Time
p = Pic("A bar chart of orders from January to June 2025: 2, 2, 5, 1, 1 and 3. A smooth line shows the 3-month moving average")
orders = [2, 2, 5, 1, 1, 3]
p.line("M40 250H450", arrow=False)
for k, n in enumerate(orders):
    x = 54 + k * 66
    p.rect(x, 250 - n * 38, 46, n * 38, BLUE); p.text(x + 23, 242 - n * 38, str(n), 20, True)
    p.text(x + 23, 270, "JFMAMJ"[k], 17, True)
p.path("M" + " L".join(f"{77 + k * 66} {250 - sum(orders[max(0, k - 2):k + 1]) / len(orders[max(0, k - 2):k + 1]) * 38:.0f}" for k in range(6)), stroke=AMBER[1], sw=6)
p.text(350, 50, "3-month average", 20, True); p.path("M232 44H262", stroke=AMBER[1], sw=6)
p.rect(14, 282, 452, 46, GREEN); p.text(240, 314, "What is the trend?", 21, True)
c.add(4, "section-4-trend.svg", p)

# 5 Combining and Cleaning Data
p = Pic("Two messy emails, one in capital letters and one with spaces, become one clean row: ben.hughes with a tick")
for y, t, col in ((22, "  BEN.HUGHES  ", RED), (84, "Ben.Hughes ", RED)):
    p.rect(70, y, 340, 48, col); p.text(240, y + 32, t.strip(), 24, True, mono=True)
p.line("M240 140V172"); p.text(262, 164, "TRIM and LOWER", 18, True, anchor="start")
p.rect(70, 180, 340, 56, GREEN, sw=4); p.text(226, 217, "ben.hughes", 27, True, mono=True)
p.path("M346 208L358 222L384 192", stroke=GREEN[1], sw=6)
p.text(240, 262, "2 rows, but only 1 person", 19, True)
p.rect(14, 282, 452, 46, BLUE); p.text(240, 314, "Clean it, then count it", 21, True)
c.add(5, "section-5-clean.svg", p)

# 6 Rules That Run Themselves
p = Pic("A sale of 2 copies goes to a trigger, and the trigger changes the stock from 12 to 10 by itself")
p.rect(20, 30, 180, 70, BLUE); p.text(110, 60, "a sale", 22, True); p.text(110, 86, "2 copies", 19)
p.line("M206 65H258")
p.rect(266, 30, 194, 70, AMBER, sw=4); p.text(363, 74, "TRIGGER", 25, True, mono=True)
p.line("M363 106V150")
p.rect(180, 158, 280, 84, GREEN); p.text(206, 210, "stock", 22, True, anchor="start"); p.text(318, 212, "12", 30, True); p.line("M344 201H386"); p.text(420, 212, "10", 30, True)
p.text(96, 206, "by itself", 21, True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "One change, two jobs done", 21, True)
c.add(6, "section-6-trigger.svg", p)

# 7 Faster Queries
p = Pic("A two-column index on game and date. The rows for game 77 are together in date order, and a lightning bolt shows that they are found fast")
for k, (g, d, col) in enumerate((("76", "10-02", GREY), ("77", "03-15", AMBER), ("77", "07-01", AMBER), ("77", "11-09", AMBER), ("78", "05-20", GREY))):
    y = 22 + k * 60
    p.rect(20, y, 100, 50, col); p.text(70, y + 33, g, 22, True)
    p.rect(128, y, 140, 50, col); p.text(198, y + 33, d, 21)
p.poly([(400, 50), (330, 190), (385, 190), (352, 300), (450, 140), (392, 140), (430, 50)], GREEN)
c.add(7, "section-7-index.svg", p)

# 8 Final Project: Shop Analyst
p = Pic("A report with a small bar chart, a total row and a tick, next to a certificate star")
p.rect(20, 18, 270, 250, WHITE, sw=4); p.text(155, 54, "Shop report", 23, True)
for k, (h, col) in enumerate(((70, BLUE), (96, AMBER), (56, BLUE), (84, GREEN))):
    p.rect(44 + k * 58, 176 - h, 44, h, col)
p.line("M36 178H274", arrow=False)
p.rect(36, 200, 238, 48, GREEN); p.text(56, 232, "All", 23, True, anchor="start"); p.text(254, 232, "-2.5%", 23, True, anchor="end")
p.poly([(385, 40), (404, 92), (460, 94), (416, 128), (432, 182), (385, 150), (338, 182), (354, 128), (310, 94), (366, 92)], AMBER)
p.text(385, 228, "Certificate", 22, True)
p.rect(14, 282, 452, 46, BLUE); p.text(240, 314, "Two reports, one analyst", 21, True)
c.add(8, "section-8-analyst.svg", p)

c.patch()
