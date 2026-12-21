"""Builds content/sql-course/notes-6.json (SQL Basic Section 6 notes; key word cards, alt text and Remember points come from
make_sql_section6.py). Run: python3 scripts/make_sql_notes6.py
Same pattern as make_sql_notes2.py: every example, starter and solution is a statement on shop-small.db. The script runs each one in
SQLite before writing the JSON: examples and solutions must run, and starters marked "broken" must stop with an error.
Starters that are not marked "broken" run, but change the wrong rows or nothing (a forgotten WHERE). Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section6 import T6, ALT6, REM6, SC, MAX, L, DB, check_facts   # noqa: E402


def terms(*names):
    return [{"term": T6[n]["word"], "say": T6[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT6[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "insert-a-row", "lesson": "insert-a-row", "title": "Adding a row with INSERT",
  "intro": "<p>A <strong>statement</strong> is one complete SQL instruction, ending in a semicolon. <strong>INSERT INTO</strong> adds a new row to a table, and <strong>VALUES</strong> gives the facts for the row. Give one value for every column, in the same order as the table. Text and dates go in single quotes, numbers do not. The primary key must be a number that no other row uses.</p>",
  "terms": terms("Statement", "INSERT INTO", "VALUES"),
  "steps": ["Type <code>INSERT INTO</code> and the table name.",
            "On the next line, type <code>VALUES</code> and an opening bracket.",
            "Give one value for each column, in the table's order, with commas between them.",
            "Close the bracket and end with a semicolon, then press Run."],
  "images": [im("sql-insert-row", "insert")],
  "example": {"title": "adding a game", "intro": "<p>Click <strong>Try it</strong> and press Run. The check at the end shows the new row. Press Reset database before you try it again.</p>",
              "code": L("INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');", "SELECT * FROM games", "WHERE game_id = 41;"),
              "explain": ["Seven values for the seven columns, in the order of the table.", "The text and the date are in single quotes. The numbers are not."]},
  "mistakes": [
    {"wrong": "VALUES (41, 'Star Tiles',\n  'Puzzle', 'Phone',\n  20, '2026-12-01');", "why": "Only six values for seven columns, so SQL stops with an error. Count the columns.", "right": "VALUES (41, 'Star Tiles',\n  'Puzzle', 'Phone', 6.99,\n  20, '2026-12-01');"},
    {"wrong": "INSERT INTO games\nVALUES (41, Star Tiles, ...);", "why": "Text must be in single quotes. Without them SQL reads Star and Tiles as names.", "right": "VALUES (41, 'Star Tiles', ...);"}],
  "remember": REM6[1],
  "practice": [
    task("Easy", "A new game", "<p>Add game 41: Moon Match, Puzzle, Handheld, price 5.99, stock 15, released 2026-12-05.</p>",
         L("-- Add Moon Match"), L("INSERT INTO games", "VALUES (41, 'Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05');"), ["Seven values, in the order of the columns."]),
    task("Medium", "A new customer", "<p>Add customer 26: Tara Singh, tara.singh@example.com, city Seaview, joined 2026-12-21.</p>",
         L("-- Add Tara Singh"), L("INSERT INTO customers", "VALUES (26, 'Tara', 'Singh',", "  'tara.singh@example.com',", "  'Seaview', '2026-12-21');"), ["Table: customers, with six columns.", "customer_id is a number, so it has no quotes."]),
    task("Challenge", "Count the values", "<p>Fix the statement so that it adds the customer. The city is Seaview.</p>",
         L("INSERT INTO customers", "VALUES (26, 'Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');"), L("INSERT INTO customers", "VALUES (26, 'Tara', 'Singh',", "  'tara.singh@example.com',", "  'Seaview', '2026-12-21');"),
         ["The table has six columns, but there were only five values.", "The city goes before the date, in the order of the columns."], broken=True)]},

 {"id": "insert-named-columns", "lesson": "insert-named-columns", "title": "Insert with named columns",
  "intro": "<p>Name the columns in brackets after the table, then give the values in that order. You can leave out a column that has an <strong>automatic number</strong>, such as the primary key, or one that can be empty. A column that is NOT NULL is a <strong>constraint</strong>: SQL refuses a row that leaves it out. One INSERT can add <strong>several rows</strong>, with commas between the brackets.</p>",
  "terms": terms("Automatic number", "Constraint", "Several rows"),
  "steps": ["Type <code>INSERT INTO</code>, the table name and the column names in brackets.",
            "Leave out the primary key, and any column that can be empty.",
            "On the next line, type <code>VALUES</code> and the values in the same order as your list.",
            "For more rows, put a comma after each bracket except the last."],
  "images": [im("sql-insert-named", "named")],
  "example": {"title": "a customer with no city", "intro": "<p>Click <strong>Try it</strong> and press Run. The new customer gets an automatic customer_id, and no city.</p>",
              "code": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');", "SELECT * FROM customers", "WHERE customer_id = 26;"),
              "explain": ["customer_id 26 was made for you.", "The city is NULL: it was left out."]},
  "mistakes": [
    {"wrong": "INSERT INTO customers\n  (first_name, last_name,\n  joined)\nVALUES (...);", "why": "The email column is NOT NULL, so a customer must have one. SQL stops with an error.", "right": "(first_name, last_name,\n  email, joined)"},
    {"wrong": "INSERT INTO games\n  (title, price)\nVALUES (4.99, 'Zap');", "why": "The values must follow your own list. Here the price would go in the title column.", "right": "VALUES ('Zap', 4.99);"}],
  "remember": REM6[2],
  "practice": [
    task("Easy", "A game with named columns", "<p>Add Moon Match (Puzzle, Handheld, price 5.99, stock 15, released 2026-12-05). Name the columns and leave out game_id.</p>",
         L("-- Add Moon Match"), L("INSERT INTO games", "  (title, genre, platform,", "  price, stock, release_date)", "VALUES ('Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05');"), ["Six names, six values, in the same order.", "game_id is made for you."]),
    task("Medium", "Two customers at once", "<p>Add Tara Singh and Leo Park (leo.park@example.com), both joined 2026-12-21. Leave out the city.</p>",
         L("-- Add two customers"), L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21'),", "  ('Leo', 'Park',", "  'leo.park@example.com',", "  '2026-12-21');"), ["One INSERT, two brackets, a comma between them.", "Both customers get an automatic number."]),
    task("Challenge", "The missing email", "<p>Fix the statement so that it adds Tara Singh. Her email is tara.singh@example.com.</p>",
         L("INSERT INTO customers", "  (first_name, last_name,", "  joined)", "VALUES ('Tara', 'Singh',", "  '2026-12-21');"), L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');"),
         ["The email column is NOT NULL, so it cannot be left out.", "Add it to the list and to VALUES, in the same place."], broken=True)]},

 {"id": "update-and-set", "lesson": "update-and-set", "title": "UPDATE and SET",
  "intro": "<p><strong>UPDATE</strong> changes values in rows that are already in a table. <strong>SET</strong> says which column gets which new value, and <strong>WHERE</strong> picks the rows. To change several columns, put a comma between the changes. The new value can use the old one: <code>stock = stock + 10</code> adds 10 to the stock that is there now.</p>",
  "terms": terms("UPDATE", "SET"),
  "steps": ["Type <code>UPDATE</code> and the table name.",
            "On the next line, type <code>SET</code>, the column, an equals sign and the new value.",
            "Add <code>WHERE</code> and a test that picks the row.",
            "Run it, then run a SELECT to check."],
  "images": [im("sql-update-set", "update")],
  "example": {"title": "a price cut", "intro": "<p>Click <strong>Try it</strong> and press Run. The check at the end shows the new price.</p>",
              "code": L("UPDATE games", "SET price = 14.99", "WHERE game_id = 1;", "SELECT title, price", "FROM games", "WHERE game_id = 1;"),
              "explain": ["Only game 1 matches the WHERE, so only its price changes.", "The check shows Space Racer at 14.99."]},
  "mistakes": [
    {"wrong": "SET price = 14.99\n  stock = 20", "why": "There is no comma between the two changes. SQL stops with an error.", "right": "SET price = 14.99,\n  stock = 20"},
    {"wrong": "SET stock = stock + 10,\nWHERE game_id = 8;", "why": "A comma after the last change makes SQL get stuck at WHERE.", "right": "SET stock = stock + 10\nWHERE game_id = 8;"}],
  "remember": REM6[3],
  "practice": [
    task("Easy", "A new price", "<p>Drum Planet, game 2, now costs 24.99. Change its price.</p>",
         L("-- Game 2: price 24.99"), L("UPDATE games", "SET price = 24.99", "WHERE game_id = 2;"), ["SET gives the new price, WHERE picks game 2."]),
    task("Medium", "Two changes at once", "<p>Tiny Quest, game 5, now costs 6.99 and has 40 in stock. Change both in one statement.</p>",
         L("-- Game 5: price and stock"), L("UPDATE games", "SET price = 6.99,", "  stock = 40", "WHERE game_id = 5;"), ["A comma between the two changes, none after the last."]),
    task("Challenge", "The extra comma", "<p>Fix the statement so that it adds 10 to the stock of game 8.</p>",
         L("UPDATE games", "SET stock = stock + 10,", "WHERE game_id = 8;"), L("UPDATE games", "SET stock = stock + 10", "WHERE game_id = 8;"),
         ["The comma after the last change made SQL get stuck at WHERE.", "Take it away and the statement runs."], broken=True)]},

 {"id": "why-update-needs-where", "lesson": "why-update-needs-where", "title": "Why UPDATE needs WHERE",
  "intro": "<p>With no WHERE, UPDATE changes <strong>every row</strong> in the table. SQL does not ask \"are you sure?\", and there is <strong>no undo</strong>. In this course, Reset database puts the shop back. A safe habit: write a SELECT with the same WHERE first, look at the rows, then change SELECT into UPDATE. Always read the rows-changed number in the yellow box.</p>",
  "terms": terms("Every row", "No undo"),
  "steps": ["Write the statement with its WHERE line first.",
            "Check which rows match: <code>SELECT * FROM games WHERE ...</code>",
            "Change SELECT into UPDATE and add SET.",
            "Run it and read the rows-changed number. Is it what you expected?"],
  "images": [im("sql-update-all", "updateall")],
  "example": {"title": "a change with a WHERE", "intro": "<p>Click <strong>Try it</strong> and press Run, then take the WHERE line away and run it again. Press Reset database to put the shop back.</p>",
              "code": L("UPDATE games", "SET stock = 0", "WHERE platform = 'Console';"),
              "explain": ["With the WHERE, 10 rows are changed.", "Without it, all 40 rows change."]},
  "mistakes": [
    {"wrong": "UPDATE games\nSET price = 39.99;", "why": "No WHERE, so all 40 games now cost 39.99. There is no undo.", "right": "UPDATE games\nSET price = 39.99\nWHERE game_id = 4;"},
    {"wrong": "WHERE game_id = 4 is optional", "why": "WHERE is the only thing that limits the rows. Leave it out and every row changes.", "right": "Always write WHERE, and check with a SELECT first."}],
  "remember": REM6[4],
  "practice": [
    task("Easy", "One game sold out", "<p>Set the stock of game 11 to 0, and change nothing else.</p>",
         L("-- Game 11: stock 0"), L("UPDATE games", "SET stock = 0", "WHERE game_id = 11;"), ["The yellow box says 1 row was changed."]),
    task("Medium", "A whole platform", "<p>Set the stock to 0 for every Phone game.</p>",
         L("-- Phone games: stock 0"), L("UPDATE games", "SET stock = 0", "WHERE platform = 'Phone';"), ["There are 12 Phone games, so 12 rows are changed."]),
    task("Challenge", "The forgotten WHERE", "<p>Only customer 9 moved to Seaview. The statement would move every customer. Fix it, and press Reset database first if you ran it.</p>",
         L("UPDATE customers", "SET city = 'Seaview';"), L("UPDATE customers", "SET city = 'Seaview'", "WHERE customer_id = 9;"), ["Without WHERE, all 25 customers move.", "WHERE customer_id = 9 picks one row."])]},

 {"id": "delete-rows", "lesson": "delete-rows", "title": "DELETE and WHERE",
  "intro": "<p><strong>DELETE FROM</strong> removes whole rows from a table. Add WHERE to say which rows. With no WHERE, every row is removed and the table is left empty. Use the primary key in WHERE to remove exactly one row. DELETE removes whole rows: to change one value, use UPDATE.</p>",
  "terms": terms("DELETE FROM"),
  "steps": ["Type <code>DELETE FROM</code> and the table name.",
            "On the next line, type <code>WHERE</code> and a test that picks the rows.",
            "End with a semicolon and press Run.",
            "Read the rows-changed number, then check with a SELECT."],
  "images": [im("sql-delete-row", "delete")],
  "example": {"title": "removing a game", "intro": "<p>Click <strong>Try it</strong> and press Run. Game 29 has never been sold, so no order uses it.</p>",
              "code": L("DELETE FROM games", "WHERE game_id = 29;", "SELECT COUNT(*) AS games", "FROM games;"),
              "explain": ["One row is removed.", "The count now says 39."]},
  "mistakes": [
    {"wrong": "DELETE games\nWHERE game_id = 29;", "why": "The word FROM is missing, so SQL stops with an error.", "right": "DELETE FROM games\nWHERE game_id = 29;"},
    {"wrong": "DELETE FROM games;", "why": "No WHERE, so every game is removed.", "right": "DELETE FROM games\nWHERE game_id = 29;"}],
  "remember": REM6[5],
  "practice": [
    task("Easy", "Remove a customer", "<p>Remove customer 13, Jack Rossi. He has never ordered.</p>",
         L("-- Remove customer 13"), L("DELETE FROM customers", "WHERE customer_id = 13;"), ["One row is removed."]),
    task("Medium", "Remove by title", "<p>Remove the game titled Lava Builder. Do not use the game_id.</p>",
         L("-- Remove Lava Builder"), L("DELETE FROM games", "WHERE title = 'Lava Builder';"), ["Text goes in single quotes.", "Only one game has that title."]),
    task("Challenge", "The missing word", "<p>Fix the statement so that it removes game 29.</p>",
         L("DELETE games", "WHERE game_id = 29;"), L("DELETE FROM games", "WHERE game_id = 29;"), ["DELETE must be followed by FROM."], broken=True)]},

 {"id": "check-your-change", "lesson": "check-your-change", "title": "Check your change with SELECT",
  "intro": "<p>A <strong>check query</strong> is a SELECT you run after a change, to see what happened. Use the same WHERE in the SELECT as in the change. When a statement shows no table, the yellow box gives the <strong>rows changed</strong> number. Count the rows before and after. Run a changing statement once: running INSERT twice adds the row twice, or gives an error.</p>",
  "terms": terms("Check query", "Rows changed"),
  "steps": ["Write a SELECT with the same WHERE, and look at the rows.",
            "Run the UPDATE, INSERT or DELETE once.",
            "Read the rows-changed number in the yellow box.",
            "Run the SELECT again and compare."],
  "images": [im("sql-check-change", "check")],
  "example": {"title": "change and check", "intro": "<p>Click <strong>Try it</strong> and press Run. The check shows the new stock.</p>",
              "code": L("UPDATE games", "SET stock = stock + 10", "WHERE game_id = 11;", "SELECT title, stock", "FROM games", "WHERE game_id = 11;"),
              "explain": ["Bubble Tactics had 3 in stock. It now has 13.", "The WHERE is the same in both statements."]},
  "mistakes": [
    {"wrong": "UPDATE ... WHERE game_id = 1;\nSELECT ... WHERE game_id = 2;", "why": "The check looks at a different row from the change, so it proves nothing.", "right": "Use the same WHERE in both."},
    {"wrong": "Run the INSERT again to be sure", "why": "A second run adds the row again, or stops with an error because the key is used.", "right": "Run it once, then check with SELECT."}],
  "remember": REM6[6],
  "practice": [
    task("Easy", "Look first", "<p>Write the check query that shows the title and stock of game 11.</p>",
         L("-- Title and stock of game 11"), L("SELECT title, stock", "FROM games", "WHERE game_id = 11;"), ["The same WHERE you would use in an UPDATE."]),
    task("Medium", "Change and check", "<p>Set the price of game 3 to 9.99, then show its title and price.</p>",
         L("-- Change game 3, check it"), L("UPDATE games", "SET price = 9.99", "WHERE game_id = 3;", "SELECT title, price", "FROM games", "WHERE game_id = 3;"), ["The check shows Frost Dash at 9.99."]),
    task("Challenge", "Delete and count", "<p>Remove customer 13, then count the customers with a column called customers.</p>",
         L("-- Remove 13, then count"), L("DELETE FROM customers", "WHERE customer_id = 13;", "SELECT COUNT(*) AS customers", "FROM customers;"), ["There were 25 customers, so 24 are left."])]},
]

notes = {"title": "Section 6 notes: Adding, Changing and Deleting",
         "summary": "Step-by-step notes for Section 6: adding rows with INSERT, naming columns, changing rows with UPDATE and SET, why WHERE matters, removing rows with DELETE, and checking your change, with diagrams, examples, common mistakes and practice tasks.",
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
    broken_n = 0
    for c in concepts:
        for t in c["practice"]:
            if not runs(t["solution"]):
                bad += 1; print("SOLUTION FAILS", c["id"], t["title"])
            if t.pop("_broken", False):
                broken_n += 1
                if runs(t["starter"]):
                    bad += 1; print("BROKEN STARTER RUNS", c["id"], t["title"])
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    bad += check_facts()
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-6.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-6.json", "a").write("\n")
    print("concepts", len(concepts), "practice tasks", sum(len(c["practice"]) for c in concepts), "planned broken starters", broken_n)
