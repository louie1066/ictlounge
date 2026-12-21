"""Builds content/sql-course/notes-5.json (SQL Basic Section 5 notes; key word cards, alt text and Remember points come from
make_sql_section5.py). Run: python3 scripts/make_sql_notes5.py
Same pattern as make_sql_notes4.py: every example, starter and solution is a query on the big data set (shop-large.db.gz, read
only). The script runs each one in SQLite before writing the JSON: examples and solutions must run, and starters marked "broken"
must fail. Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section5 import T5, ALT5, REM5, SC, MAX, L, big_db   # noqa: E402


def terms(*names):
    return [{"term": T5[n]["word"], "say": T5[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT5[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "sum", "lesson": "sum", "title": "SUM: adding up",
  "intro": "<p>Counting tells you how many rows there are. <strong>SUM</strong> adds up the values in a column instead, and gives one number: the <strong>total</strong>. It works on numbers, and it leaves out empty values (NULL). <code>SUM(quantity)</code> is the number of items sold, but <code>COUNT(*)</code> is only the number of order lines.</p>",
  "terms": terms("SUM", "Total"),
  "steps": ["Write <code>SELECT SUM(</code> and the name of a number column, then a closing bracket.",
            "Use <code>AS</code> and a name if you want a clear column name.",
            "On the next line, write <code>FROM</code> and the table.",
            "Add <code>WHERE</code> if you only want to add up some rows. Then press Run."],
  "images": [im("sql-sum", "sum")],
  "example": {"title": "all the items sold", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change SUM to COUNT and run it again.</p>",
              "code": L("SELECT SUM(quantity)", "  AS items_sold", "FROM order_items;"),
              "explain": ["314326 items sold.", "COUNT(*) gives 199985: the order lines, not the items."]},
  "mistakes": [
    {"wrong": "SELECT SUM(*)\nFROM order_items;", "why": "SUM needs a column name. SUM(*) is an error. Only COUNT can use *.", "right": "SELECT SUM(quantity)\nFROM order_items;"},
    {"wrong": "SELECT SUM(title)\nFROM games;", "why": "SUM adds numbers. It cannot add up words, so you get 0.", "right": "SELECT SUM(stock)\nFROM games;"}],
  "remember": REM5[1],
  "practice": [
    task("Easy", "Copies in stock", "<p>Add up the stock of all the games. Call the result copies.</p>",
         L("-- Copies in stock"), L("SELECT SUM(stock) AS copies", "FROM games;"), ["29530 copies.", "The shop has 1,000 games."]),
    task("Medium", "Copies of one game", "<p>How many copies of game number 2 have been sold? Add up the quantity of the order lines where game_id is 2.</p>",
         L("-- Copies of game 2"), L("SELECT SUM(quantity)", "FROM order_items", "WHERE game_id = 2;"), ["290 copies of Drum Planet.", "WHERE keeps the order lines of game 2 first."]),
    task("Challenge", "The right table", "<p>This query stops with an error. Fix it so it adds up the stock of the games.</p>",
         L("SELECT SUM(stock)", "FROM order_items;"), L("SELECT SUM(stock)", "FROM games;"),
         ["The stock column is in the games table.", "order_items has quantity, not stock."], broken=True)]},

 {"id": "avg-round", "lesson": "avg-round", "title": "AVG and ROUND",
  "intro": "<p><strong>AVG</strong> works out the average: the total divided by how many values there are. Averages often have a long tail of digits. <strong>ROUND</strong> rounds a number to the digits you choose. The number after the comma is how many <strong>decimal places</strong> to keep. Empty values are left out of the average.</p>",
  "terms": terms("AVG", "ROUND", "Decimal places"),
  "steps": ["Write <code>SELECT AVG(</code> and a number column.",
            "Wrap it in ROUND: <code>ROUND(AVG(price), 2)</code>.",
            "Choose how many decimal places to keep: 2 for money, 1 or 2 for most averages.",
            "Write <code>FROM</code> and the table, then press Run."],
  "images": [im("sql-avg-round", "avg")],
  "example": {"title": "average price, tidied", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take ROUND away and run it again.</p>",
              "code": L("SELECT ROUND(AVG(price), 2)", "  AS avg_price", "FROM games;"),
              "explain": ["25.86 is the average price.", "Without ROUND you get 25.855."]},
  "mistakes": [
    {"wrong": "SELECT AVG(price, 2)\nFROM games;", "why": "AVG takes only one column, so this is an error. The 2 belongs to ROUND.", "right": "SELECT ROUND(AVG(price), 2)\nFROM games;"},
    {"wrong": "ROUND(AVG(price))", "why": "With no second number, ROUND keeps no decimal places. The average price becomes 26.0.", "right": "ROUND(AVG(price), 2)"}],
  "remember": REM5[2],
  "practice": [
    task("Easy", "Average quantity", "<p>Work out the average quantity of the order lines, with 1 decimal place.</p>",
         L("-- Average quantity"), L("SELECT ROUND(AVG(quantity), 1)", "FROM order_items;"), ["1.6 copies in a line.", "The 1 keeps one decimal place."]),
    task("Medium", "Average Console price", "<p>Work out the average price of the Console games, with 2 decimal places.</p>",
         L("-- Average Console price"), L("SELECT ROUND(AVG(price), 2)", "FROM games", "WHERE platform = 'Console';"), ["24.82.", "WHERE keeps the Console games first."]),
    task("Challenge", "Close the bracket", "<p>This query stops with an error. Fix it so it shows the average price with 2 decimal places.</p>",
         L("SELECT ROUND(AVG(price), 2", "FROM games;"), L("SELECT ROUND(AVG(price), 2)", "FROM games;"),
         ["Every ( needs a ).", "25.86."], broken=True)]},

 {"id": "min-max", "lesson": "min-max", "title": "MIN and MAX",
  "intro": "<p><strong>MIN</strong> finds the smallest value in a column and <strong>MAX</strong> finds the biggest. They work on numbers, dates and text. For dates, MIN is the oldest. For text, MIN is first in A to Z order. They give you the value, not the whole row.</p>",
  "terms": terms("MIN", "MAX"),
  "steps": ["Write <code>SELECT MIN(</code> or <code>MAX(</code> and a column, then a closing bracket.",
            "Use both in one query with a comma between them.",
            "Write <code>FROM</code> and the table, and <code>WHERE</code> if you need it.",
            "To see the whole row, use <code>ORDER BY</code> with <code>LIMIT 1</code> instead."],
  "images": [im("sql-min-max", "minmax")],
  "example": {"title": "cheapest and dearest", "intro": "<p>Click <strong>Try it</strong> and press Run. Then use release_date instead of price.</p>",
              "code": L("SELECT MIN(price)", "  AS cheapest,", "  MAX(price)", "  AS dearest", "FROM games;"),
              "explain": ["The cheapest game costs 4.99.", "The dearest game costs 99.99."]},
  "mistakes": [
    {"wrong": "SELECT MIN(title)\nFROM games;", "why": "This is not the cheapest game. MIN(title) is the first title in A to Z order. Use MIN(price) for the cheapest price.", "right": "SELECT MIN(price)\nFROM games;"},
    {"wrong": "MAX(price) shows the title", "why": "MAX gives only the value. Use ORDER BY price DESC, title and LIMIT 1 to see the game.", "right": "ORDER BY price DESC, title\nLIMIT 1"}],
  "remember": REM5[3],
  "practice": [
    task("Easy", "Smallest and biggest stock", "<p>Show the smallest and the biggest stock of the games.</p>",
         L("-- Smallest and biggest stock"), L("SELECT MIN(stock),", "  MAX(stock)", "FROM games;"), ["Some games have 0 in stock.", "The most stock is 59."]),
    task("Medium", "Oldest and newest game", "<p>Show the oldest and the newest release_date of the games.</p>",
         L("-- Oldest and newest game"), L("SELECT MIN(release_date),", "  MAX(release_date)", "FROM games;"), ["2016-01-09 is the oldest.", "2026-11-28 is the newest."]),
    task("Challenge", "Add the brackets", "<p>This query stops with an error. Fix it so it shows the biggest price.</p>",
         L("SELECT MAX price", "FROM games;"), L("SELECT MAX(price)", "FROM games;"),
         ["A function needs brackets.", "99.99."], broken=True)]},

 {"id": "report", "lesson": "report", "title": "Several totals in one query",
  "intro": "<p>You can use many functions in one SELECT, with a comma between them. A query that shows several totals together is a <strong>report</strong>. Give each function a name with <code>AS</code>. A query with only functions gives one row. Do not add a plain column such as title, because SQL has to pick one title and the answer means nothing.</p>",
  "terms": terms("Report"),
  "steps": ["Write <code>SELECT</code> and the first function with <code>AS</code> and a name.",
            "Put a comma, then the next function, one on each line.",
            "Write <code>FROM</code> and the table.",
            "Press Run. You get one row with a column for each function."],
  "images": [im("sql-report", "report")],
  "example": {"title": "an order lines report", "intro": "<p>Click <strong>Try it</strong> and press Run.</p>",
              "code": L("SELECT COUNT(*) AS lines,", "  SUM(quantity) AS items,", "  MAX(quantity) AS biggest", "FROM order_items;"),
              "explain": ["199985 lines hold 314326 items.", "The biggest quantity in one line is 3."]},
  "mistakes": [
    {"wrong": "SELECT title, SUM(stock)\nFROM games;", "why": "SUM gives one number, but there are 1,000 titles. SQL picks one title that means nothing.", "right": "SELECT SUM(stock)\nFROM games;"},
    {"wrong": "SELECT MIN(price) AS low\n  MAX(price) AS high\nFROM games;", "why": "There is no comma between the two functions, so SQL stops with an error.", "right": "SELECT MIN(price) AS low,\n  MAX(price) AS high\nFROM games;"}],
  "remember": REM5[4],
  "practice": [
    task("Easy", "A customers report", "<p>Show how many customers there are (customers), the oldest joined date (first_joined) and the newest joined date (last_joined).</p>",
         L("-- Customers report"), L("SELECT COUNT(*) AS customers,", "  MIN(joined)", "    AS first_joined,", "  MAX(joined)", "    AS last_joined", "FROM customers;"), ["20000 customers.", "They joined between 2019-01-01 and 2026-11-30."]),
    task("Medium", "An order lines report", "<p>Show the order lines (lines), the items sold (items) and the average quantity with 2 decimal places (avg_quantity).</p>",
         L("-- Order lines report"), L("SELECT COUNT(*) AS lines,", "  SUM(quantity) AS items,", "  ROUND(AVG(quantity), 2)", "    AS avg_quantity", "FROM order_items;"), ["199985 lines, 314326 items.", "The average is 1.57."]),
    task("Challenge", "Add the comma", "<p>This query stops with an error. Fix it so it shows the number of order lines and the items sold.</p>",
         L("SELECT COUNT(*) AS lines", "  SUM(quantity) AS items", "FROM order_items;"), L("SELECT COUNT(*) AS lines,", "  SUM(quantity) AS items", "FROM order_items;"),
         ["A comma goes between the functions."], broken=True)]},

 {"id": "totals-where", "lesson": "totals-where", "title": "Totals with WHERE",
  "intro": "<p>Add WHERE to a SUM, AVG, MIN or MAX query. SQL keeps only the matching rows first. This is a <strong>filter</strong>. The function then works on those rows only. Without a WHERE, the total covers every row. You can work out the stock value too: <code>SUM(price * stock)</code> adds up the price times the stock of every game. Use ROUND on money and averages.</p>",
  "terms": terms("Filter"),
  "steps": ["Write the function, such as <code>SELECT SUM(stock)</code>.",
            "On the next line, write <code>FROM</code> and the table.",
            "On the next line, write <code>WHERE</code> and the test that keeps the rows you want.",
            "Wrap money and averages in <code>ROUND(..., 2)</code>. Then press Run."],
  "images": [im("sql-total-where", "where")],
  "example": {"title": "stock of the Puzzle games", "intro": "<p>Click <strong>Try it</strong> and press Run. Then try another genre.</p>",
              "code": L("SELECT SUM(stock)", "FROM games", "WHERE genre = 'Puzzle';"),
              "explain": ["The 133 Puzzle games hold 4,132 copies.", "WHERE keeps the Puzzle games first."]},
  "mistakes": [
    {"wrong": "SELECT SUM(stock)\nWHERE platform = 'PC'\nFROM games;", "why": "WHERE must come after FROM, so SQL stops with an error.", "right": "SELECT SUM(stock)\nFROM games\nWHERE platform = 'PC';"},
    {"wrong": "WHERE platform = 'pc'", "why": "With = the capital letters must match. Nothing matches, so SUM gives an empty answer.", "right": "WHERE platform = 'PC'"}],
  "remember": REM5[5],
  "practice": [
    task("Easy", "Handheld stock", "<p>Add up the stock of the Handheld games.</p>",
         L("-- Handheld stock"), L("SELECT SUM(stock)", "FROM games", "WHERE platform = 'Handheld';"), ["8106 copies.", "258 games are for Handheld."]),
    task("Medium", "Sport stock value", "<p>Work out the stock value of the Sport games: price times stock, added up, with 2 decimal places.</p>",
         L("-- Sport stock value"), L("SELECT ROUND(", "  SUM(price * stock), 2)", "FROM games", "WHERE genre = 'Sport';"), ["80078.04.", "99 Sport games."]),
    task("Challenge", "WHERE after FROM", "<p>This query stops with an error. Fix it so it shows the average price of the Sport games.</p>",
         L("SELECT AVG(price)", "WHERE genre = 'Sport'", "FROM games;"), L("SELECT AVG(price)", "FROM games", "WHERE genre = 'Sport';"),
         ["FROM comes before WHERE."], broken=True)]},

 {"id": "dates", "lesson": "dates", "title": "Dates: years and months",
  "intro": "<p>The shop writes dates as text in one <strong>date format</strong>: year-month-day, such as 2025-12-25. You can compare them and use BETWEEN. To pick out one part of a date, use <strong>strftime</strong> with a <strong>format code</strong>: <code>%Y</code> is the year and <code>%m</code> is the month. The answer is text, so write it in quotes.</p>",
  "terms": terms("Date format", "strftime", "Format code"),
  "steps": ["Decide which part of the date you need: the year (<code>%Y</code>), the month (<code>%m</code>) or both (<code>%Y-%m</code>).",
            "Write <code>strftime('%Y', order_date)</code> with your format code and your date column.",
            "Compare it with text in quotes, such as <code>= '2025'</code>.",
            "Or use <code>BETWEEN</code> with the first and last day. Then press Run."],
  "images": [im("sql-strftime", "date")],
  "example": {"title": "orders in one month", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the month.</p>",
              "code": L("SELECT COUNT(*)", "FROM orders", "WHERE strftime('%Y-%m',", "  order_date) = '2025-12';"),
              "explain": ["2210 orders in December 2025.", "BETWEEN '2025-12-01' AND '2025-12-31' gives the same answer."]},
  "mistakes": [
    {"wrong": "WHERE strftime('%Y', joined)\n  = 2025", "why": "strftime gives text, so the year needs quotes. Without them nothing matches and COUNT gives 0.", "right": "WHERE strftime('%Y', joined)\n  = '2025'"},
    {"wrong": "WHERE strftime('%y', joined)\n  = '2025'", "why": "The year code is a capital %Y. SQL does not understand %y, so nothing matches.", "right": "WHERE strftime('%Y', joined)\n  = '2025'"}],
  "remember": REM5[6],
  "practice": [
    task("Easy", "Orders in 2025", "<p>How many orders were placed in 2025? Use strftime.</p>",
         L("-- Orders in 2025"), L("SELECT COUNT(*)", "FROM orders", "WHERE strftime('%Y',", "  order_date) = '2025';"), ["25760 orders.", "BETWEEN '2025-01-01' AND '2025-12-31' gives the same."]),
    task("Medium", "Orders in March 2025", "<p>How many orders were placed in March 2025? Use the format code that gives the year and month together.</p>",
         L("-- Orders in March 2025"), L("SELECT COUNT(*)", "FROM orders", "WHERE strftime('%Y-%m',", "  order_date) = '2025-03';"), ["2124 orders.", "The text '2025-03' needs quotes."]),
    task("Challenge", "Add the comma", "<p>This query stops with an error. Fix it so it counts the orders from 2025.</p>",
         L("SELECT COUNT(*)", "FROM orders", "WHERE strftime('%Y'", "  order_date) = '2025';"), L("SELECT COUNT(*)", "FROM orders", "WHERE strftime('%Y',", "  order_date) = '2025';"),
         ["strftime needs a comma between the format code and the date."], broken=True)]},
]

notes = {"title": "Section 5 notes: Totals and Averages",
         "summary": "Step-by-step notes for Section 5: SUM, AVG with ROUND, MIN and MAX, several totals in one query, totals with WHERE, and dates with strftime, with diagrams, examples, common mistakes and practice tasks on the big data set.",
         "concepts": concepts}


DB = big_db()


def runs(lines):
    """True if the code runs in SQLite on the big data set (read only: nothing here changes it)"""
    try:
        DB.executescript("\n".join(lines))
        return True
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        for t in c["practice"]:
            if not runs(t["solution"]):
                bad += 1; print("SOLUTION FAILS", c["id"], t["title"])
            if t.pop("_broken", False) and runs(t["starter"]):
                bad += 1; print("BROKEN STARTER RUNS", c["id"], t["title"])
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
        for m in c["mistakes"]:
            for line in (m["wrong"] + "\n" + m["right"]).split("\n"):
                if len(line) > MAX:
                    print("LONG mistake", c["id"], repr(line))
    # mistakes that the notes say stop with an error: they must
    for q in ["SELECT SUM(*) FROM order_items", "SELECT AVG(price, 2) FROM games",
              "SELECT MIN(price) AS low MAX(price) AS high FROM games"]:
        if runs([q + ";"]):
            bad += 1; print("MISTAKE RUNS", q)
    # numbers the explanations state, checked against the file
    for q, n in [("SELECT SUM(quantity) FROM order_items", 314326), ("SELECT COUNT(*) FROM order_items", 199985),
                 ("SELECT SUM(stock) FROM games", 29530), ("SELECT COUNT(*) FROM games", 1000),
                 ("SELECT SUM(quantity) FROM order_items WHERE game_id = 2", 290),
                 ("SELECT title FROM games WHERE game_id = 2", "Drum Planet"),
                 ("SELECT ROUND(AVG(quantity), 1) FROM order_items", 1.6),
                 ("SELECT ROUND(AVG(price), 2) FROM games WHERE platform = 'Console'", 24.82),
                 ("SELECT ROUND(AVG(price), 2) FROM games", 25.86), ("SELECT AVG(price) FROM games", 25.855),
                 ("SELECT ROUND(AVG(price)) FROM games", 26),
                 ("SELECT MIN(price) FROM games", 4.99), ("SELECT MAX(price) FROM games", 99.99),
                 ("SELECT MAX(stock) FROM games", 59), ("SELECT MIN(stock) FROM games", 0),
                 ("SELECT MIN(release_date) FROM games", "2016-01-09"), ("SELECT MAX(release_date) FROM games", "2026-11-28"),
                 ("SELECT MAX(quantity) FROM order_items", 3), ("SELECT COUNT(*) FROM customers", 20000),
                 ("SELECT MIN(joined) FROM customers", "2019-01-01"), ("SELECT MAX(joined) FROM customers", "2026-11-30"),
                 ("SELECT ROUND(AVG(quantity), 2) FROM order_items", 1.57),
                 ("SELECT SUM(stock) FROM games WHERE genre = 'Puzzle'", 4132), ("SELECT COUNT(*) FROM games WHERE genre = 'Puzzle'", 133),
                 ("SELECT SUM(stock) FROM games WHERE platform = 'Handheld'", 8106),
                 ("SELECT COUNT(*) FROM games WHERE platform = 'Handheld'", 258),
                 ("SELECT ROUND(SUM(price * stock), 2) FROM games WHERE genre = 'Sport'", 80078.04),
                 ("SELECT COUNT(*) FROM games WHERE genre = 'Sport'", 99),
                 ("SELECT SUM(stock) FROM games WHERE platform = 'pc'", None),
                 ("SELECT SUM(title) FROM games", 0),
                 ("SELECT COUNT(*) FROM orders WHERE strftime('%Y-%m', order_date) = '2025-12'", 2210),
                 ("SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2025-12-01' AND '2025-12-31'", 2210),
                 ("SELECT COUNT(*) FROM orders WHERE strftime('%Y', order_date) = '2025'", 25760),
                 ("SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2025-01-01' AND '2025-12-31'", 25760),
                 ("SELECT COUNT(*) FROM orders WHERE strftime('%Y-%m', order_date) = '2025-03'", 2124),
                 ("SELECT COUNT(*) FROM customers WHERE strftime('%Y', joined) = 2025", 0),
                 ("SELECT COUNT(*) FROM customers WHERE strftime('%y', joined) = '2025'", 0)]:
        got = DB.execute(q).fetchone()[0]
        if got != n:
            bad += 1; print("FACT", q, "is", got, "not", n)
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-5.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-5.json", "a").write("\n")
    print("concepts", len(concepts))
