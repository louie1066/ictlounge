"""Builds content/sql-course/notes-4.json (SQL Basic Section 4 notes; key word cards, alt text and Remember points come from
make_sql_section4.py). Run: python3 scripts/make_sql_notes4.py
Same pattern as make_sql_notes3.py: every example, starter and solution is a query on the big data set (shop-large.db.gz, read
only). The script runs each one in SQLite before writing the JSON: examples and solutions must run, and starters marked "broken"
must fail. Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section4 import T4, ALT4, REM4, SC, MAX, L, big_db   # noqa: E402


def terms(*names):
    return [{"term": T4[n]["word"], "say": T4[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT4[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "order-by", "lesson": "order-by", "title": "ORDER BY: putting rows in order",
  "intro": "<p>Rows come out in the order they were stored. <strong>ORDER BY</strong> puts the rows of the result in order, which is called to <strong>sort</strong> them. <strong>ASC</strong> puts the smallest first, or A to Z, and it is the default. <strong>DESC</strong> puts the biggest first, or Z to A. ORDER BY goes on its own line, after FROM and WHERE.</p>",
  "terms": terms("ORDER BY", "Sort", "ASC", "DESC"),
  "steps": ["Write <code>SELECT</code> and the columns you want.",
            "On the next lines, write <code>FROM</code> and the table, and <code>WHERE</code> if you need it.",
            "Write <code>ORDER BY</code> and the column to sort by.",
            "Add <code>DESC</code> if you want the biggest first. Then press Run."],
  "images": [im("sql-order-by", "orderby")],
  "example": {"title": "games, dearest first", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take DESC away and run it again.</p>",
              "code": L("SELECT title, price", "FROM games", "ORDER BY price DESC;"),
              "explain": ["Golden Comet Quest is first, at 99.99.", "Without DESC, the cheapest games come first."]},
  "mistakes": [
    {"wrong": "SELECT title, price\nORDER BY price\nFROM games;", "why": "ORDER BY must come after FROM, so SQL stops with an error.", "right": "SELECT title, price\nFROM games\nORDER BY price;"},
    {"wrong": "ORDER BY changes the table", "why": "ORDER BY only changes the order of the result. The table keeps its rows as they were.", "right": "ORDER BY only sorts rows."}],
  "remember": REM4[1],
  "practice": [
    task("Easy", "Cheapest first", "<p>Show the title and price of every game, with the cheapest first.</p>",
         L("-- Cheapest first"), L("SELECT title, price", "FROM games", "ORDER BY price;"), ["ASC is the default, so you can leave it out.", "1,000 rows: the page shows the first 100."]),
    task("Medium", "Games from Z to A", "<p>Show the title of every game in Z to A order.</p>",
         L("-- Z to A"), L("SELECT title", "FROM games", "ORDER BY title DESC;"), ["DESC works for text too.", "Wizard Tower is first."]),
    task("Challenge", "Fix the order", "<p>This query stops with an error. Fix it so it shows the games with the biggest stock first.</p>",
         L("SELECT title, stock", "ORDER BY stock DESC", "FROM games;"), L("SELECT title, stock", "FROM games", "ORDER BY stock DESC;"),
         ["ORDER BY goes after FROM.", "The biggest stock is 59."], broken=True)]},

 {"id": "order-by-two", "lesson": "order-by-two", "title": "Sorting by two columns",
  "intro": "<p>When two rows have the same value in the sort column, that is a <strong>tie</strong>. Add a comma and a second column, a <strong>tie-breaker</strong>, to put the tied rows in order. SQL sorts by the first column, and uses the second only for ties. Each column has its own ASC or DESC.</p>",
  "terms": terms("Tie", "Tie-breaker"),
  "steps": ["Choose the main column to sort by, such as <code>genre</code>.",
            "Choose a second column for the ties, such as <code>price</code>.",
            "Write them after ORDER BY with a comma between: <code>ORDER BY genre, price DESC</code>.",
            "Add ASC or DESC after each column if you need it. Then press Run."],
  "images": [im("sql-order-two", "two")],
  "example": {"title": "genre, then dearest first", "intro": "<p>Click <strong>Try it</strong> and press Run. Then swap the two columns and run it again.</p>",
              "code": L("SELECT title, genre, price", "FROM games", "ORDER BY genre, price DESC;"),
              "explain": ["Genres go A to Z.", "Inside each genre, the dearest game is first."]},
  "mistakes": [
    {"wrong": "ORDER BY genre price DESC", "why": "The two columns need a comma between them, so this is an error.", "right": "ORDER BY genre, price DESC"},
    {"wrong": "ORDER BY price DESC, genre", "why": "SQL sorts by price first. Genre only sorts the games with the same price.", "right": "ORDER BY genre, price DESC"}],
  "remember": REM4[2],
  "practice": [
    task("Easy", "Platform, then price", "<p>Show the title, platform and price of every game, sorted by platform and then by price.</p>",
         L("-- Platform, then price"), L("SELECT title, platform, price", "FROM games", "ORDER BY platform, price;"), ["Console games come first.", "Inside each platform, the cheapest are first."]),
    task("Medium", "Genre, then newest", "<p>Show the title, genre and release_date of every game. Sort by genre, and put the newest first inside each genre.</p>",
         L("-- Genre, then newest"), L("SELECT title, genre,", "  release_date", "FROM games", "ORDER BY genre,", "  release_date DESC;"), ["DESC only belongs to release_date.", "Pirate Rescue 3 is the first Adventure game."]),
    task("Challenge", "Add the comma", "<p>This query stops with an error. Fix it so it sorts by platform, then by title.</p>",
         L("SELECT title, platform", "FROM games", "ORDER BY platform title;"), L("SELECT title, platform", "FROM games", "ORDER BY platform, title;"),
         ["A comma goes between sort columns."], broken=True)]},

 {"id": "top-10", "lesson": "top-10", "title": "Top 10 lists",
  "intro": "<p>A <strong>top 10 list</strong> is the first 10 rows of a sorted result. Sort the rows with ORDER BY, then keep 10 with <code>LIMIT 10</code> on the last line. Each row has a <strong>rank</strong>: its place in the list. When rows tie, add a tie-breaker so the list is the same every time.</p>",
  "terms": terms("Top 10 list", "Rank"),
  "steps": ["Write the SELECT and FROM lines.",
            "Add <code>ORDER BY</code> with the column to rank by. Use <code>DESC</code> for the biggest first.",
            "Add a tie-breaker, such as <code>, title</code>.",
            "Last of all, add <code>LIMIT 10</code> to keep the first 10 rows."],
  "images": [im("sql-top10", "top10")],
  "example": {"title": "the 10 dearest games", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change DESC to ASC.</p>",
              "code": L("SELECT title, price", "FROM games", "ORDER BY price DESC, title", "LIMIT 10;"),
              "explain": ["Golden Comet Quest is 1st, at 99.99.", "The other nine all cost 59.99, in A to Z order."]},
  "mistakes": [
    {"wrong": "SELECT title, price\nFROM games\nLIMIT 10\nORDER BY price DESC;", "why": "LIMIT must come after ORDER BY, so SQL stops with an error.", "right": "SELECT title, price\nFROM games\nORDER BY price DESC\nLIMIT 10;"},
    {"wrong": "ORDER BY price DESC\nLIMIT 10", "why": "90 games tie at 59.99, so places 2 to 10 can change. Add a tie-breaker.", "right": "ORDER BY price DESC, title\nLIMIT 10"}],
  "remember": REM4[3],
  "practice": [
    task("Easy", "The 3 cheapest games", "<p>Show the title and price of the 3 cheapest games. Use the title as a tie-breaker.</p>",
         L("-- 3 cheapest games"), L("SELECT title, price", "FROM games", "ORDER BY price, title", "LIMIT 3;"), ["81 games cost 4.99, so the title decides.", "Atomic Explorers is first."]),
    task("Medium", "The 5 newest orders", "<p>Show the order_id and order_date of the 5 newest orders. Use order_id as a tie-breaker, with the biggest first.</p>",
         L("-- 5 newest orders"), L("SELECT order_id, order_date", "FROM orders", "ORDER BY order_date DESC,", "  order_id DESC", "LIMIT 5;"), ["Many orders share one date.", "Order 100000 is the newest."]),
    task("Challenge", "LIMIT last", "<p>This query stops with an error. Fix it so it shows the 5 games with the most stock.</p>",
         L("SELECT title, stock", "FROM games", "LIMIT 5", "ORDER BY stock DESC, title;"), L("SELECT title, stock", "FROM games", "ORDER BY stock DESC, title", "LIMIT 5;"),
         ["LIMIT goes last."], broken=True)]},

 {"id": "count-star", "lesson": "count-star", "title": "COUNT(*): how many?",
  "intro": "<p>A <strong>function</strong> is a built-in tool that works something out for you: you write its name, then brackets. <strong>COUNT(*)</strong> counts the rows in the result and gives one number. It counts every row, so it works on the 100,000 orders in a moment. Use <code>AS</code> to give the number a clear name.</p>",
  "terms": terms("Function", "COUNT(*)"),
  "steps": ["Write <code>SELECT COUNT(*)</code>.",
            "On the next line, write <code>FROM</code> and the table.",
            "Add <code>AS</code> and a name if you want a clear column name.",
            "Press Run. You get one row with one number."],
  "images": [im("sql-count", "count")],
  "example": {"title": "how many orders", "intro": "<p>Click <strong>Try it</strong> and press Run.</p>",
              "code": L("SELECT COUNT(*) AS total", "FROM orders;"),
              "explain": ["100000 orders.", "The page shows 100 rows at most, but COUNT counts every row."]},
  "mistakes": [
    {"wrong": "SELECT COUNT *\nFROM orders;", "why": "A function needs brackets, so this is an error.", "right": "SELECT COUNT(*)\nFROM orders;"},
    {"wrong": "SELECT COUNT(*)\nFROM orders\nLIMIT 10;", "why": "COUNT gives one row, so LIMIT 10 changes nothing. It does not count only 10 orders.", "right": "SELECT COUNT(*)\nFROM orders;"}],
  "remember": REM4[4],
  "practice": [
    task("Easy", "Count the games", "<p>Count the rows of the games table.</p>",
         L("-- Count the games"), L("SELECT COUNT(*)", "FROM games;"), ["1000 games."]),
    task("Medium", "Count the order lines", "<p>Count the rows of the order_items table, and call the column lines.</p>",
         L("-- Count the order lines"), L("SELECT COUNT(*) AS lines", "FROM order_items;"), ["199985 rows.", "AS gives the column a clear name."]),
    task("Challenge", "Close the bracket", "<p>This query stops with an error. Fix it so it counts the customers.</p>",
         L("SELECT COUNT(*", "FROM customers;"), L("SELECT COUNT(*)", "FROM customers;"),
         ["Every ( needs a ).", "20000 customers."], broken=True)]},

 {"id": "count-where", "lesson": "count-where", "title": "COUNT with WHERE",
  "intro": "<p>Add WHERE to a COUNT query. SQL keeps the <strong>matching rows</strong>, the rows where the condition is true, and COUNT counts only those. Every WHERE test from Section 3 works here: AND, OR, BETWEEN, IN, LIKE and IS NULL. The number is always exact, even when the result would be thousands of rows.</p>",
  "terms": terms("Matching rows"),
  "steps": ["Write <code>SELECT COUNT(*)</code>.",
            "On the next line, write <code>FROM</code> and the table.",
            "On the next line, write <code>WHERE</code> and the condition.",
            "Press Run. The number is how many rows match."],
  "images": [im("sql-count-where", "countwhere")],
  "example": {"title": "cheap Racing games", "intro": "<p>Click <strong>Try it</strong> and press Run. Then try <code>genre = 'Sport'</code>.</p>",
              "code": L("SELECT COUNT(*)", "FROM games", "WHERE genre = 'Racing'", "  AND price < 10;"),
              "explain": ["53 Racing games cost less than 10.", "AND needs both tests to be true."]},
  "mistakes": [
    {"wrong": "SELECT COUNT(*)\nWHERE genre = 'Racing'\nFROM games;", "why": "WHERE must come after FROM, so SQL stops with an error.", "right": "SELECT COUNT(*)\nFROM games\nWHERE genre = 'Racing';"},
    {"wrong": "SELECT COUNT(*)\nFROM customers\nWHERE city = 'seaview';", "why": "With = the capital letters must match, so this counts 0.", "right": "SELECT COUNT(*)\nFROM customers\nWHERE city = 'Seaview';"}],
  "remember": REM4[5],
  "practice": [
    task("Easy", "Console games", "<p>How many games are for Console?</p>",
         L("-- Console games"), L("SELECT COUNT(*)", "FROM games", "WHERE platform = 'Console';"), ["277 games."]),
    task("Medium", "Orders in November 2026", "<p>How many orders were placed from 1 November 2026 to 30 November 2026?</p>",
         L("-- Orders in November 2026"), L("SELECT COUNT(*)", "FROM orders", "WHERE order_date BETWEEN", "  '2026-11-01'", "  AND '2026-11-30';"), ["2174 orders.", "BETWEEN includes both days."]),
    task("Challenge", "Quote the text", "<p>This query stops with an error. Fix it so it counts the Console games.</p>",
         L("SELECT COUNT(*)", "FROM games", "WHERE platform = Console;"), L("SELECT COUNT(*)", "FROM games", "WHERE platform = 'Console';"),
         ["Text goes in single quotes.", "277 games."], broken=True)]},

 {"id": "count-distinct", "lesson": "count-distinct", "title": "COUNT(column) and COUNT(DISTINCT)",
  "intro": "<p><strong>COUNT(column)</strong> counts the rows where that column is not empty, so it skips NULL. <code>COUNT(*)</code> counts every row. <strong>COUNT(DISTINCT)</strong> counts each different value once: <code>COUNT(DISTINCT genre)</code> tells you how many genres there are, not how many games.</p>",
  "terms": terms("COUNT(column)", "COUNT(DISTINCT)"),
  "steps": ["Decide what to count: every row, the rows with a value, or the different values.",
            "Use <code>COUNT(*)</code> for every row.",
            "Use <code>COUNT(column)</code> for the rows where that column is not empty.",
            "Use <code>COUNT(DISTINCT column)</code> for the different values. DISTINCT goes inside the brackets."],
  "images": [im("sql-count-distinct", "distinct")],
  "example": {"title": "customers and cities", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add <code>COUNT(DISTINCT city)</code> as a third column.</p>",
              "code": L("SELECT COUNT(*),", "  COUNT(city)", "FROM customers;"),
              "explain": ["20000 customers, 19721 with a city.", "The 279 other rows have a NULL city."]},
  "mistakes": [
    {"wrong": "SELECT DISTINCT COUNT(genre)\nFROM games;", "why": "This counts all 1000 games, then removes repeats from a single number. DISTINCT must go inside the brackets.", "right": "SELECT COUNT(DISTINCT genre)\nFROM games;"},
    {"wrong": "COUNT(city) counts them all", "why": "COUNT(city) skips empty cities: 19721, not 20000. Use COUNT(*) to count every row.", "right": "COUNT(*) counts every row."}],
  "remember": REM4[6],
  "practice": [
    task("Easy", "Different platforms", "<p>How many different platforms do the games have?</p>",
         L("-- Different platforms"), L("SELECT COUNT(DISTINCT", "  platform)", "FROM games;"), ["4 platforms: PC, Console, Phone and Handheld."]),
    task("Medium", "Customers who ordered in 2025", "<p>How many different customers placed an order in 2025?</p>",
         L("-- Ordered in 2025"), L("SELECT COUNT(DISTINCT", "  customer_id)", "FROM orders", "WHERE order_date BETWEEN", "  '2025-01-01'", "  AND '2025-12-31';"), ["13282 customers.", "DISTINCT stops a customer who ordered twice from counting twice."]),
    task("Challenge", "Fill the brackets", "<p>This query stops with an error. Fix it so it counts the different genres.</p>",
         L("SELECT COUNT(DISTINCT)", "FROM games;"), L("SELECT COUNT(DISTINCT genre)", "FROM games;"),
         ["COUNT(DISTINCT) needs a column name.", "7 genres."], broken=True)]},
]

notes = {"title": "Section 4 notes: Sorting and Counting",
         "summary": "Step-by-step notes for Section 4: ORDER BY with ASC and DESC, sorting by two columns, top 10 lists, COUNT(*), COUNT with WHERE, COUNT(column) and COUNT(DISTINCT), with diagrams, examples, common mistakes and practice tasks on the big data set.",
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
    # numbers the explanations state, checked against the file
    for q, n in [("SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2026-11-01' AND '2026-11-30'", 2174),
                 ("SELECT COUNT(DISTINCT customer_id) FROM orders WHERE order_date BETWEEN '2025-01-01' AND '2025-12-31'", 13282),
                 ("SELECT MAX(stock) FROM games", 59), ("SELECT title FROM games ORDER BY title DESC LIMIT 1", "Wizard Tower"),
                 ("SELECT title FROM games WHERE genre = 'Adventure' ORDER BY release_date DESC LIMIT 1", "Pirate Rescue 3"),
                 ("SELECT title FROM games ORDER BY price, title LIMIT 1", "Atomic Explorers"),
                 ("SELECT order_id FROM orders ORDER BY order_date DESC, order_id DESC LIMIT 1", 100000),
                 ("SELECT COUNT(*) FROM customers WHERE city = 'seaview'", 0)]:
        got = DB.execute(q).fetchone()[0]
        if got != n:
            bad += 1; print("FACT", q, "is", got, "not", n)
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-4.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-4.json", "a").write("\n")
    print("concepts", len(concepts))
