"""Builds content/sql-course/notes-1.json (SQL Basic Section 1 notes; key word cards, alt text and Remember points come from
make_sql_section1.py). Run: python3 scripts/make_sql_notes1.py
Every example, starter and solution is a query on shop-small.db. The script runs each one in SQLite before writing the JSON:
examples and solutions must run, and starters marked "broken" must fail. Code lines stay at about 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import T, ALT, REM, SC, MAX, L, DB   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "what-a-database-is", "lesson": "what-a-database-is", "title": "What a database is",
  "intro": "<p>Apps keep their <strong>data</strong>, such as names, prices and dates, in a <strong>database</strong>: an organised store that a computer can search in a moment. A database keeps its data in <strong>tables</strong>, each about one kind of thing. A <strong>row</strong> goes across a table and holds everything about one thing. A <strong>column</strong> goes down and holds one kind of fact for every row.</p>",
  "terms": terms("Data", "Database", "Table", "Row", "Column"),
  "steps": ["Click <strong>Try it</strong> to open the query in an editor.",
            "Press <strong>Run</strong>.",
            "Read the <strong>Result</strong> table: each row is one thing, each column one kind of fact.",
            "Change the table name and press Run again."],
  "images": [im("sql-database-tables", "tables"), im("sql-table-parts", "parts")],
  "example": {"title": "every game in the shop", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change <code>games</code> to <code>customers</code> and run it again.</p>",
              "code": L("SELECT *", "FROM games;"),
              "explain": ["The shop sells 40 games, so the result has 40 rows.", "Each row is one game.", "Each column, such as price, is one kind of fact."]},
  "mistakes": [
    {"wrong": "A row is one kind of fact.", "why": "That is a column. A row goes across the table and holds everything about one thing.", "right": "Row: one thing. Column: one kind of fact."},
    {"wrong": "Typing a query, then waiting", "why": "A query only runs when you press Run.", "right": "Type the query, then press ▶ Run."}],
  "remember": REM[1],
  "practice": [
    task("Easy", "The customers", "<p>Show every row of the customers table.</p>",
         L("-- Show the customers"), L("SELECT *", "FROM customers;"), ["The customers table has 25 rows: one per customer."]),
    task("Medium", "Count by eye", "<p>Show the orders table. How many rows does it have? (Read the line under the result.)</p>",
         L("-- Show the orders"), L("SELECT *", "FROM orders;"), ["The orders table has 60 rows.", "The line under the result says 60 rows."]),
    task("Challenge", "Biggest table", "<p>Show each of the four tables, one at a time. Which one has the most rows?</p>",
         L("SELECT *", "FROM games;"), L("SELECT *", "FROM order_items;"),
         ["order_items has 150 rows: the most.", "The Tables panel also shows every table's row count."])]},

 {"id": "fields-records-and-data-types", "lesson": "fields-records-and-data-types", "title": "Fields, records and data types",
  "intro": "<p>Each box in a table is a <strong>field</strong>: one fact about one thing. All the fields in a row make a <strong>record</strong>. Every column has a <strong>data type</strong>, the kind of data it holds. This course uses four: <strong>text</strong> for words, <strong>integer</strong> for whole numbers, <strong>real</strong> for numbers with a decimal point, and <strong>dates</strong>, written year-month-day and kept as text. Text and dates go in single quotes in SQL; numbers do not.</p>",
  "terms": terms("Field", "Record", "Data type", "Text", "Integer", "Real", "Date"),
  "steps": ["Run a query to see a table.",
            "Pick one row: that is a record.",
            "Pick one box in it: that is a field.",
            "Point at a column in the Tables panel to see its data type."],
  "images": [im("sql-data-types", "types")],
  "example": {"title": "the data types of games", "intro": "<p>Click <strong>Try it</strong> and press Run. Look at each column and decide its data type.</p>",
              "code": L("SELECT *", "FROM games;"),
              "explain": ["title, genre and platform are text.", "game_id and stock are integers.", "price is real.", "release_date is a date, kept as text."]},
  "mistakes": [
    {"wrong": "15-03-2024", "why": "The shop writes dates year-month-day, so that they sort into the right order.", "right": "2024-03-15"},
    {"wrong": "price is an integer", "why": "19.99 has a decimal point, so price is real. Integers are whole numbers only.", "right": "price is REAL"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Find a field", "<p>Show the games table. What is in the price field of the record for Frost Dash (game 3)?</p>",
         L("-- Show the games"), L("SELECT *", "FROM games;"), ["Frost Dash costs 12.99.", "12.99 is a field; the whole row is the record."]),
    task("Medium", "Dates", "<p>Show the orders table. What date was order 1 made on? Write it the way the database does.</p>",
         L("-- Show the orders"), L("SELECT *", "FROM orders;"), ["Read the order_date field in the first row.", "Order 1 was made on 2025-01-09: year, month, day."]),
    task("Challenge", "Spot the types", "<p>Show the customers table. Which column holds dates, and which holds the primary key's whole numbers?</p>",
         L("-- Show the customers"), L("SELECT *", "FROM customers;"), ["joined holds dates.", "customer_id holds integers."])]},

 {"id": "primary-keys", "lesson": "primary-keys", "title": "Primary keys",
  "intro": "<p>Two rows can share a name or a price, so each table has a <strong>primary key</strong>: a column whose value is <strong>unique</strong>, never repeated and never empty. Most keys are an <strong>ID</strong> number, such as game_id. The key finds exactly one row: game 3 is always Frost Dash. In the Tables panel, a 🔑 marks each key.</p>",
  "terms": terms("Primary key", "Unique", "ID"),
  "steps": ["Show a table.",
            "Look for a column where no value is repeated.",
            "Check the 🔑 in the Tables panel.",
            "Ask: could two rows ever share this value? If yes, it is not a key."],
  "images": [im("sql-primary-key", "key")],
  "example": {"title": "keys in the order items", "intro": "<p>Click <strong>Try it</strong> and press Run. Which column is never repeated?</p>",
              "code": L("SELECT *", "FROM order_items;"),
              "explain": ["item_id is never repeated: it is the key.", "order_id repeats: one order can hold several games.", "game_id repeats: a game is bought many times."]},
  "mistakes": [
    {"wrong": "first_name as the key", "why": "Two customers can have the same first name, so it is not unique.", "right": "customer_id as the key"},
    {"wrong": "genre as the key", "why": "Many games are Racing games, so genre repeats.", "right": "game_id as the key"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Orders key", "<p>Show the orders table and name its primary key.</p>",
         L("-- Show the orders"), L("SELECT *", "FROM orders;"), ["order_id is the key: 1 to 60, never repeated."]),
    task("Medium", "Fix and find", "<p>Fix the bug, then name the key of the table.</p>",
         L("SELECT *", "FROM customer;"), L("SELECT *", "FROM customers;"), ["The table is customers, with an s.", "customer_id is the key."], broken=True),
    task("Challenge", "Not a key", "<p>Show the order_items table. Explain why order_id cannot be its primary key.</p>",
         L("-- Show order_items"), L("SELECT *", "FROM order_items;"), ["order_id repeats when an order has several games.", "A key is never repeated, so item_id is the key."])]},

 {"id": "what-sql-is", "lesson": "what-sql-is", "title": "What SQL is",
  "intro": "<p><strong>SQL</strong> is the language for asking a database questions. Each question is a <strong>query</strong>. SQL is built from <strong>keywords</strong> such as SELECT and FROM, which we write in capitals. When you press Run, the database sends back a <strong>result table</strong>. The Tables panel shows the database's <strong>schema</strong>: every table and column, so you know the names to use.</p>",
  "terms": terms("SQL", "Query", "Keyword", "Result table", "Schema"),
  "steps": ["Type the query in the dark box.",
            "Click names in the Tables panel to add them.",
            "Press <strong>▶ Run</strong>.",
            "Read the result table, and the line under it: how many rows, and how fast."],
  "images": [im("sql-editor-tour", "editor")],
  "example": {"title": "capitals or not", "intro": "<p>Click <strong>Try it</strong> and press Run. Both queries do the same: the result shows the last one.</p>",
              "code": L("select *", "from customers;", "SELECT *", "FROM customers;"),
              "explain": ["SQL does not mind capitals.", "Capitals make the keywords stand out from names."]},
  "mistakes": [
    {"wrong": "Guessing a table name", "why": "A guess like customer gives an error. The schema has the exact names.", "right": "Check the Tables panel first."},
    {"wrong": "Expecting every result to show", "why": "With several queries in the box, the Result shows the last one only.", "right": "Put the query you want to see last."}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Click a name", "<p>Finish the query by clicking <strong>games</strong> in the Tables panel, then add <code>;</code>.</p>",
         L("SELECT *", "FROM "), L("SELECT *", "FROM games;"), ["Clicking a name types it exactly right."], broken=True),
    task("Medium", "Small letters", "<p>Rewrite the query with every keyword in capitals.</p>",
         L("select *", "from orders;"), L("SELECT *", "FROM orders;"), ["Both work, but capitals are easier to read."]),
    task("Challenge", "Last one shows", "<p>Write two queries: one for orders, then one for customers. Which result does the editor show?</p>",
         L("-- Two queries"), L("SELECT *", "FROM orders;", "SELECT *", "FROM customers;"), ["The Result shows the last query: customers."])]},

 {"id": "your-first-query", "lesson": "your-first-query", "title": "Your first query",
  "intro": "<p>Every query that reads data starts with <strong>SELECT</strong>, which says which columns to show. The star <strong>*</strong> means every column. <strong>FROM</strong> says which table to look in, and a <strong>semicolon</strong> ends the query. Put SELECT and FROM on their own lines: SQL does not mind new lines, and the query stays easy to read.</p>",
  "terms": terms("SELECT", "*", "FROM", "Semicolon"),
  "steps": ["Type <code>SELECT</code>, a space and <code>*</code>.",
            "On the next line, type <code>FROM</code> and the table name.",
            "End with a semicolon <code>;</code>.",
            "Press Run."],
  "images": [im("sql-query-parts", "query")],
  "example": {"title": "the whole games table", "intro": "<p>Click <strong>Try it</strong> and press Run. Then put the query on one line and run it again.</p>",
              "code": L("SELECT *", "FROM games;"),
              "explain": ["SELECT * shows every column.", "FROM games looks in the games table.", "; ends the query."]},
  "mistakes": [
    {"wrong": "SELECT * FORM games;", "why": "FORM is a spelling mistake, so SQL gets stuck at it.", "right": "SELECT * FROM games;"},
    {"wrong": "FROM games SELECT *;", "why": "SELECT always comes first, then FROM.", "right": "SELECT * FROM games;"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "All the orders", "<p>Write a query that shows the whole orders table.</p>",
         L("-- Your query"), L("SELECT *", "FROM orders;"), ["SELECT * then FROM orders;"]),
    task("Medium", "Wrong order", "<p>Fix the query: its parts are in the wrong order.</p>",
         L("FROM games", "SELECT *;"), L("SELECT *", "FROM games;"), ["SELECT comes first, then FROM."], broken=True),
    task("Challenge", "One line", "<p>Write the query for the customers table on <strong>one</strong> line. Then split it over two lines again. Do both give the same result?</p>",
         L("-- One line first"), L("SELECT * FROM customers;"), ["Yes: SQL does not mind new lines.", "Two lines are easier to read."])]},

 {"id": "reading-an-error-message", "lesson": "reading-an-error-message", "title": "Reading an error message",
  "intro": "<p>When the database cannot run a query, it gives an <strong>error message</strong> saying what is wrong. A <strong>syntax error</strong> means the query is not written in a way SQL understands, such as a misspelt keyword: the message names the word where SQL got stuck. \"no such table\" means a name is wrong. Finding and fixing mistakes is called <strong>debugging</strong>.</p>",
  "terms": terms("Error message", "Syntax error", "Debugging"),
  "steps": ["Read the line number in the yellow box.",
            "Read what is wrong.",
            "Check the word SQL got stuck at, and the word before it.",
            "Fix it and press Run again.",
            "If there is another error, fix that one next."],
  "images": [im("sql-error-reading", "error")],
  "example": {"title": "two kinds of error", "intro": "<p>Click <strong>Try it</strong> and press Run. Read the yellow box, fix line 1, run it, then fix line 2.</p>",
              "code": L("SELEC *", "FROM gamez;"),
              "explain": ["Line 1: SELEC is a syntax error.", "Line 2: there is no table called gamez.", "Fix one, run again, then fix the next."]},
  "mistakes": [
    {"wrong": "Changing many things at once", "why": "You will not know which change fixed it, or which one broke something new.", "right": "Fix one mistake, then run again."},
    {"wrong": "SELECT *\ngames;", "why": "FROM is missing, so SQL does not know games is a table.", "right": "SELECT *\nFROM games;"}],
  "remember": REM[6],
  "practice": [
    task("Easy", "A missing s", "<p>Fix the bug so the query shows every order.</p>",
         L("SELECT *", "FROM order;"), L("SELECT *", "FROM orders;"), ["The table is orders."], broken=True),
    task("Medium", "Misspelt keyword", "<p>Fix the bug so the query shows every customer.</p>",
         L("SELET *", "FROM customers;"), L("SELECT *", "FROM customers;"), ["SELET is a syntax error: the keyword is SELECT."], broken=True),
    task("Challenge", "Three bugs", "<p>Fix all three bugs so the query shows every order item.</p>",
         L("SELCT *", "FORM", "order_item;"), L("SELECT *", "FROM", "order_items;"),
         ["SELCT should be SELECT.", "FORM should be FROM.", "The table is order_items."], broken=True)]},
]

notes = {"title": "Section 1 notes: Meet Databases",
         "summary": "Step-by-step notes for Section 1: databases, tables, rows and columns, data types, primary keys, the SQL editor, your first query and error messages, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}


def runs(lines):
    """True if the code runs in SQLite on a copy of the shop data"""
    db = sqlite3.connect(":memory:")
    sqlite3.connect(DB).backup(db)
    try:
        db.executescript("\n".join(lines))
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
        if c["example"]["title"] != "two kinds of error" and not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-1.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-1.json", "a").write("\n")
    print("concepts", len(concepts))
