#!/usr/bin/env python3
"""Section pictures for SQL Intermediate (images/sql-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
One picture is added with each new section."""
from section_pics_lib import *

c = Course("sql-course-2")

# 1 Grouping
p = Pic("Six games in three colours are sorted into three groups. A result table shows one row for each group: Puzzle 1, Racing 3 and Sport 2")
cols = {"R": BLUE, "S": GREEN, "P": AMBER}
for k, g in enumerate("RSRPSR"):
    p.rect(20, 24 + k * 38, 60, 30, cols[g])
p.line("M92 136H124")
y = 24
for g, n in (("P", 1), ("R", 3), ("S", 2)):
    h = 10 + n * 30
    p.rect(136, y, 88, h, WHITE)
    for k in range(n):
        p.rect(150, y + 8 + k * 30, 60, 24, cols[g])
    y += h + 8
p.line("M236 136H268")
for r, (a, b, g) in enumerate((("genre", "games", None), ("Puzzle", "1", "P"), ("Racing", "3", "R"), ("Sport", "2", "S"))):
    for k, v in enumerate((a, b)):
        p.rect(280 + k * 96, 56 + r * 40, 96, 40, cols[g] if g and k == 0 else GREY if r == 0 else WHITE, 0, 2)
        p.text(328 + k * 96, 83 + r * 40, v, 19, bold=(r == 0))
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "GROUP BY: one row for each group", 21, True)
c.add(1, "section-1-grouping.svg", p)

# 2 Joining Two Tables
p = Pic("Two tables, orders and customers, share the customer number 1. An arrow leads to one joined row: order 3 and the name Quinn")
for x, head, vals, col in ((20, ("order", "cust."), (("2", "11"), ("3", "1"), ("4", "2")), BLUE), (270, ("cust.", "name"), (("1", "Quinn"), ("2", "Adam"), ("3", "Ella")), GREEN)):
    p.text(x + 95, 26, "orders" if x == 20 else "customers", 19, bold=True, fill=col[1])
    for r, row in enumerate((head,) + vals):
        for k, v in enumerate(row):
            hit = (x == 20 and r == 2) or (x == 270 and r == 1)
            key = hit and k == (1 if x == 20 else 0)
            p.rect(x + k * 95, 36 + r * 36, 95, 36, AMBER if key else col if hit else GREY if r == 0 else WHITE, 0, 2)
            p.text(x + 47 + k * 95, 61 + r * 36, v, 18, bold=(r == 0))
p.line("M212 126L264 92")
p.line("M240 192V214")
for k, (v, col) in enumerate((("order 3", BLUE), ("Quinn", GREEN))):
    p.rect(130 + k * 110, 222, 110, 40, col, 0, 2); p.text(185 + k * 110, 248, v, 19, True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "INNER JOIN: match two tables", 21, True)
c.add(2, "section-2-joining.svg", p)

# 3 Joining More Tables
p = Pic("Four boxes in a chain, customers, orders, order_items and games, joined by three arrows. Below, a LEFT JOIN result shows Jack with NULL for his order")
for k, (name, col) in enumerate((("customers", BLUE), ("orders", GREEN), ("order_items", AMBER), ("games", PURPLE))):
    x, y = (20 if k in (0, 3) else 270), (20 if k < 2 else 86)
    p.rect(x, y, 190, 42, col); p.text(x + 95, y + 28, name, 20, True)
p.line("M216 41H262"); p.line("M365 66V80"); p.line("M264 107H218")
for r, (a, b) in enumerate((("name", "order"), ("Vera", "1"), ("Vera", "58"), ("Jack", "NULL"))):
    for k, v in enumerate((a, b)):
        p.rect(140 + k * 100, 146 + r * 30, 100, 30, GREY if r == 0 else AMBER if r == 3 else WHITE, 0, 2)
        p.text(190 + k * 100, 168 + r * 30, v, 18, bold=(r in (0, 3)))
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "LEFT JOIN: keep every row", 21, True)
c.add(3, "section-3-more-tables.svg", p)

# 4 Subqueries and CASE
p = Pic("A small query box sits inside a larger one and works out an average price. Below, arrows sort the price 7.99 into Budget, 19.99 into Standard and 59.99 into Premium")
p.rect(20, 14, 440, 92, BLUE); p.text(130, 68, "price >", 24, True)
p.rect(210, 30, 230, 60, AMBER); p.text(325, 68, "( average )", 22, True)
for k, (price, band, col) in enumerate((("7.99", "Budget", GREEN), ("19.99", "Standard", AMBER), ("59.99", "Premium", PURPLE))):
    y = 122 + k * 48
    p.rect(60, y, 100, 38, WHITE); p.text(110, y + 26, price, 19)
    p.line(f"M170 {y + 19}H252")
    p.rect(264, y, 150, 38, col); p.text(339, y + 26, band, 19, True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "Queries inside queries", 21, True)
c.add(4, "section-4-subqueries.svg", p)

# 5 Safe Changes
p = Pic("A CHECK rule of 1 to 5 lets in a row with 4 stars and refuses a row with 9 stars. Below, BEGIN leads to a change, and an arrow marked ROLLBACK goes back to BEGIN")
for k, (v, end, col) in enumerate((("4 stars", "goes in", GREEN), ("9 stars", "refused", RED))):
    y = 22 + k * 58
    p.rect(20, y, 120, 42, WHITE); p.text(80, y + 28, v, 20, True)
    p.line(f"M150 {y + 21}H172")
    p.rect(330, y, 130, 42, col); p.text(395, y + 28, end, 20, True)
    p.line(f"M298 {y + 21}H320")
p.rect(182, 16, 108, 112, BLUE); p.text(236, 66, "CHECK", 21, True); p.text(236, 94, "1 to 5", 20)
p.rect(40, 156, 120, 42, GREEN); p.text(100, 184, "BEGIN", 20, True)
p.line("M170 177H308")
p.rect(320, 156, 120, 42, AMBER); p.text(380, 184, "change", 20, True)
p.line("M380 208V236H100V212")
p.text(240, 260, "ROLLBACK", 20, True)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "Safe changes: rules and undo", 21, True)
c.add(5, "section-5-safe-changes.svg", p)

# 6 Designing a Database
p = Pic("One messy table is split into three tidy tables, players, entries and events, and a crow's foot line joins the outer tables to the middle one")
for r in range(3):
    for k in range(4):
        p.rect(120 + k * 60, 18 + r * 30, 60, 30, RED if r == 0 else WHITE, 0, 2)
p.line("M240 118V144")
for k, (name, col) in enumerate((("players", BLUE), ("entries", GREEN), ("events", PURPLE))):
    x = 16 + k * 162
    p.rect(x, 160, 124, 38, col); p.text(x + 62, 186, name, 20, True)
    for r in range(2):
        p.rect(x, 198 + r * 28, 124, 28, WHITE, 0, 2)
p.line("M142 212H176", arrow=False); p.line("M338 212H304", arrow=False)
for d in ("M164 212L178 200", "M164 212L178 224", "M316 212L302 200", "M316 212L302 224"):
    p.line(d, arrow=False)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "Design: tidy, linked tables", 21, True)
c.add(6, "section-6-design.svg", p)

# 7 Views and Indexes
p = Pic("A sorted index list with customers 776, 777 and 778. Arrows go from 777 to its two matching rows in a long table, and the other rows are not read")
p.text(80, 26, "index", 20, True); p.text(360, 26, "visits", 20, True)
for r, v in enumerate(("776", "777", "777", "778")):
    p.rect(20, 48 + r * 44, 120, 44, GREEN if v == "777" else WHITE, 0, 2); p.text(80, 77 + r * 44, v, 20, bold=(v == "777"))
for r in range(7):
    hit = r in (1, 5)
    p.rect(270, 38 + r * 31, 180, 31, GREEN if hit else WHITE, 0, 2)
    if hit:
        p.text(360, 61 + r * 31, "777", 19, True)
p.line("M150 114L258 86"); p.line("M150 158L258 206")
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "Index: jump to the rows", 21, True)
c.add(7, "section-7-views-indexes.svg", p)

# 8 Final Project: Shop Detective 2
p = Pic("A magnifying glass over a bar chart of three cities finds the tallest bar. Beside it, two case cards are ticked, Case 1 the empty orders and Case 2 the new shop")
for k, (h, col) in enumerate(((110, BLUE), (160, GREEN), (90, BLUE))):
    p.rect(30 + k * 58, 226 - h, 44, h, col)
p.line("M20 230H210", arrow=False)
p.circle(110, 92, 62, ("none", "#1d4ed8"), 5); p.path("M154 136L196 178", "#1d4ed8", sw=9)
for k, (a, b, col) in enumerate((("Case 1", "empty orders", AMBER), ("Case 2", "a new shop", PURPLE))):
    y = 30 + k * 108
    p.rect(250, y, 210, 88, col); p.text(340, y + 38, a, 22, True); p.text(340, y + 68, b, 19)
    p.tick(436, y + 26, 14)
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "Shop Detective 2: two cases", 21, True)
c.add(8, "section-8-detective-2.svg", p)

c.patch()
