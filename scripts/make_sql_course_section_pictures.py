#!/usr/bin/env python3
"""Section pictures for SQL Basic (images/sql-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("sql-course")


def table(p, x, y, widths, rows, rh=34, hl=None, head=True, size=18):
    """A small table: the first row is the heading. hl: {(row, col): colour} fills a cell"""
    hl = hl or {}
    tw = sum(widths)
    for r, row in enumerate(rows):
        cx = x
        for k, (w, v) in enumerate(zip(widths, row)):
            col = hl.get((r, k), GREY if (r == 0 and head) else WHITE)
            p.rect(cx, y + r * rh, w, rh, col, 0, 2)
            p.text(cx + w / 2, y + r * rh + rh * .7, v, size, bold=(r == 0 and head), mono=(r == 0 and head))
            cx += w
    return y + len(rows) * rh


# 1 Meet Databases
p = Pic("A table called games with three columns, game_id, title and price, and two rows. The game_id column is marked as the primary key, one column is marked, and one row is marked")
p.text(210, 40, "games", 24, True, mono=True)
table(p, 30, 56, [80, 170, 110], [["game_id", "title", "price"], ["1", "Space Racer", "19.99"], ["2", "Drum Planet", "29.99"]], 40, hl={(1, 0): AMBER, (2, 0): AMBER}, size=19)
p.line("M70 196V182"); p.text(70, 220, "primary key", 18, True, fill=AMBER[1])
p.line("M225 196V182"); p.text(225, 220, "column", 19, True, fill=BLUE[1])
p.line("M418 136H396"); p.text(440, 142, "row", 19, True, fill=GREEN[1])
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "A database holds tables", 21, True)
c.add(1, "section-1-meet-databases.svg", p)

# 2 Choosing What to See
p = Pic("A query, SELECT title, price FROM games, and the result table that shows only the title and price columns")
p.code(40, 24, 400, ["SELECT title, price", "FROM games;"], 22)
p.line("M240 108V138")
table(p, 90, 146, [170, 130], [["title", "price"], ["Space Racer", "19.99"], ["Drum Planet", "29.99"]], 40, hl={(0, 0): BLUE, (0, 1): BLUE}, size=19)
p.text(240, 306, "Only the columns you ask for", 19, True, fill=LINE)
c.add(2, "section-2-choose.svg", p)

# 3 Searching with WHERE
p = Pic("A sieve called WHERE: many rows go in at the top, and only the rows that match come out at the bottom")
for k in range(12):
    p.rect(60 + (k % 6) * 62, 18 + (k // 6) * 32, 50, 24, GREEN if k in (2, 8) else GREY, 4, 2)
p.poly([(50, 96), (430, 96), (290, 190), (190, 190)], BLUE)
p.text(240, 150, "WHERE", 26, True, mono=True)
p.line("M240 192V222")
p.rect(150, 226, 70, 28, GREEN, 4, 2); p.rect(260, 226, 70, 28, GREEN, 4, 2)
p.code(50, 276, 380, ["WHERE city = 'Seaview'"], 20)
c.add(3, "section-3-where.svg", p)

# 4 Sorting and Counting
p = Pic("Three bars sorted from the tallest to the shortest, labelled ORDER BY price DESC, and a COUNT(*) box that shows the number of rows, 3")
for k, (h, v) in enumerate([(150, "59"), (110, "40"), (70, "20")]):
    x = 30 + k * 84
    p.rect(x, 200 - h, 70, h, BLUE); p.text(x + 35, 200 - h - 8, v, 19, True)
p.text(125, 232, "ORDER BY price DESC", 17, True, mono=True)
p.rect(290, 60, 170, 120, AMBER); p.text(375, 108, "COUNT(*)", 22, True, mono=True); p.text(375, 158, "3", 40, True, mono=True)
p.text(375, 206, "rows counted", 18, fill=LINE)
p.code(30, 264, 420, ["ORDER BY price DESC LIMIT 3"], 20)
c.add(4, "section-4-sort-count.svg", p)

# 5 Totals and Averages
p = Pic("A column holding 4, 8 and 6. SUM gives 18, AVG gives 6, MIN gives 4 and MAX gives 8")
for k, v in enumerate(["4", "8", "6"]):
    p.rect(30, 40 + k * 46, 80, 40, WHITE, 0, 2); p.text(70, 68 + k * 46, v, 22, True, mono=True)
p.text(70, 30, "price", 18, True, mono=True)
for k, (name, val, col) in enumerate([("SUM", "18", BLUE), ("AVG", "6", GREEN), ("MIN", "4", AMBER), ("MAX", "8", PURPLE)]):
    x, y = 170 + (k % 2) * 150, 40 + (k // 2) * 100
    p.rect(x, y, 136, 84, col); p.text(x + 68, y + 32, name, 21, True, mono=True); p.text(x + 68, y + 70, val, 30, True, mono=True)
p.line("M114 108H162")
p.text(240, 280, "Many rows, one answer", 21, True, fill=LINE)
c.add(5, "section-5-totals.svg", p)

# 6 Adding, Changing and Deleting
p = Pic("Three small tables: INSERT adds a new green row, UPDATE changes one amber cell, and DELETE removes a red row")
for k, (name, col) in enumerate([("INSERT", GREEN), ("UPDATE", AMBER), ("DELETE", RED)]):
    x = 14 + k * 154
    p.text(x + 72, 34, name, 20, True, mono=True)
    for r in range(3):
        c2 = col if (r == 2 and k == 0) or (r == 1 and k in (1, 2)) else WHITE
        p.rect(x, 50 + r * 40, 144, 40, c2, 0, 2)
    p.text(x + 72, 148, ["+ new row", "new value", "row gone"][k], 18, True, fill=col[1])
p.path("M" + str(14 + 2 * 154 + 10) + " 94L" + str(14 + 2 * 154 + 134) + " 118", RED[1], sw=3)
p.rect(30, 220, 420, 70, GREY); p.text(240, 262, "Always check with SELECT", 21, True)
c.add(6, "section-6-change-data.svg", p)

# 7 Making Your Own Tables
p = Pic("A CREATE TABLE statement for a table called pets with the columns pet_id and name, and the new empty table it makes")
p.code(24, 24, 250, ["CREATE TABLE pets (", "  pet_id INTEGER,", "  name TEXT", ");"], 19)
p.line("M276 90H310")
table(p, 312, 52, [80, 80], [["pet_id", "name"], ["", ""], ["", ""]], 40, size=17)
p.text(392, 196, "pets: empty", 19, True, fill=LINE)
p.rect(24, 250, 432, 60, BLUE); p.text(240, 288, "You design the columns", 21, True)
c.add(7, "section-7-create.svg", p)

# 8 Tables That Work Together
p = Pic("Two tables joined by a key: the customer_id in the orders table, a foreign key, points at the customer_id in the customers table, the primary key")
p.text(109, 28, "orders", 20, True, mono=True)
table(p, 14, 38, [80, 110], [["order_id", "customer_id"], ["7", "21"], ["8", "3"]], 40, hl={(1, 1): AMBER}, size=15)
p.text(366, 28, "customers", 20, True, mono=True)
table(p, 256, 38, [110, 110], [["customer_id", "first_name"], ["21", "Omar"], ["3", "Ana"]], 40, hl={(1, 0): GREEN}, size=15)
p.line("M206 98H252")
p.text(149, 190, "foreign key", 18, True, fill=AMBER[1]); p.text(311, 190, "primary key", 18, True, fill=GREEN[1])
p.rect(30, 236, 420, 60, BLUE); p.text(240, 274, "Keys link the tables", 21, True)
c.add(8, "section-8-keys.svg", p)

# 9 Final Project: Shop Detective
p = Pic("A magnifying glass over a table of shop data that shows the odd price 5999, a case card marked Case 8 of 8 with a green tick, and a gold star for the certificate")
table(p, 20, 150, [60, 100, 80], [["id", "title", "price"], ["1", "Star", "5999"], ["2", "Maze", "9.99"]], 38, hl={(1, 2): RED}, size=17)
p.circle(220, 214, 34, ("none", "#1d4ed8"), 5); p.path("M244 238L282 274", "#1d4ed8", sw=9)
p.rect(290, 30, 170, 96, AMBER); p.text(375, 66, "Case 8 of 8", 20, True); p.tick(375, 100, 14)
p.text(375, 188, "\u2605", 60, True, fill="#b45309"); p.text(375, 226, "Certificate", 20, True)
p.rect(30, 288, 420, 44, GREEN); p.text(240, 319, "Shop Detective", 24, True)
c.add(9, "section-9-detective.svg", p)

c.patch()
