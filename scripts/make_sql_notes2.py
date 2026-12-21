"""Builds content/sql-course/notes-2.json (SQL Basic Section 2 notes; key word cards, alt text and Remember points come from
make_sql_section2.py). Run: python3 scripts/make_sql_notes2.py
Same pattern as make_sql_notes1.py: every example, starter and solution is a query on shop-small.db. The script runs each one in
SQLite before writing the JSON: examples and solutions must run, and starters marked "broken" must fail. Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section2 import T2, ALT2, REM2, SC, MAX, L, DB   # noqa: E402


def terms(*names):
    return [{"term": T2[n]["word"], "say": T2[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT2[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "choosing-columns", "lesson": "choosing-columns", "title": "Choosing columns",
  "intro": "<p>Instead of the star, name the columns you want after SELECT. This is a <strong>column list</strong>, with a <strong>comma</strong> between the names and none after the last. The result shows the columns in the order you list them. A query is made of <strong>clauses</strong>: SELECT is one, FROM is another. Put each clause on its own line.</p>",
  "terms": terms("Column list", "Comma", "Clause"),
  "steps": ["Type <code>SELECT</code>.",
            "List the columns you want, with a comma between them.",
            "On the next line, type <code>FROM</code> and the table name, then <code>;</code>.",
            "Press Run. The columns are in the order you listed them."],
  "images": [im("sql-choose-columns", "choose")],
  "example": {"title": "the title and genre of every game", "intro": "<p>Click <strong>Try it</strong> and press Run. Then swap the two names and run it again.</p>",
              "code": L("SELECT title, genre", "FROM games;"),
              "explain": ["The result has two columns, in the order you listed them.", "All 40 games are still there."]},
  "mistakes": [
    {"wrong": "SELECT title, price,\nFROM games;", "why": "A comma after the last column makes SQL get stuck at FROM.", "right": "SELECT title, price\nFROM games;"},
    {"wrong": "SELECT title price\nFROM games;", "why": "With no comma there is no error, but SQL reads price as a new name for title. You only get one column.", "right": "SELECT title, price\nFROM games;"}],
  "remember": REM2[1],
  "practice": [
    task("Easy", "Titles and platforms", "<p>Show the title and the platform of every game.</p>",
         L("-- Title and platform"), L("SELECT title, platform", "FROM games;"), ["Two names after SELECT, with a comma between them."]),
    task("Medium", "Emails and cities", "<p>Show each customer's email, then their city.</p>",
         L("-- Email and city"), L("SELECT email, city", "FROM customers;"), ["Table: customers.", "The email comes first, because you listed it first."]),
    task("Challenge", "Three columns, not two", "<p>Fix the query so that the result has three columns: title, price and genre.</p>",
         L("SELECT title price,", "  genre", "FROM games;"), L("SELECT title, price,", "  genre", "FROM games;"),
         ["The missing comma made price a new name for title.", "Now the list has three names with commas between them."])]},

 {"id": "renaming-with-as", "lesson": "renaming-with-as", "title": "Renaming a column with AS",
  "intro": "<p><strong>AS</strong> gives a column a new name in the result. The new name is an <strong>alias</strong>, and it goes after AS. An alias only changes the heading of the result: the table keeps its own column names. Use one word for an alias, and an underscore for a gap, like <code>game_name</code>.</p>",
  "terms": terms("AS", "Alias"),
  "steps": ["Write the column name.",
            "Type <code>AS</code>, then the new name (one word).",
            "Put a comma after it, unless it is the last column.",
            "Run it and read the new headings."],
  "images": [im("sql-alias", "alias")],
  "example": {"title": "friendly headings", "intro": "<p>Click <strong>Try it</strong> and press Run. Then open the Tables panel: the names there have not changed.</p>",
              "code": L("SELECT title AS game,", "  price AS cost", "FROM games;"),
              "explain": ["The headings are game and cost.", "The table still calls them title and price."]},
  "mistakes": [
    {"wrong": "title AS game name", "why": "An alias is one word, so SQL gets stuck at name.", "right": "title AS game_name"},
    {"wrong": "AS changes the table", "why": "A query only changes what the result shows. The table stays the same.", "right": "AS changes the heading of the result only."}],
  "remember": REM2[2],
  "practice": [
    task("Easy", "A contact column", "<p>Show each customer's email with the heading contact.</p>",
         L("-- Email as contact"), L("SELECT email AS contact", "FROM customers;"), ["email AS contact renames the column in the result."]),
    task("Medium", "Three new names", "<p>Show first_name as name, city as town and joined as since.</p>",
         L("-- Rename three columns"), L("SELECT first_name AS name,", "  city AS town,", "  joined AS since", "FROM customers;"),
         ["Commas after the first two, none after the last.", "Each alias is one word."]),
    task("Challenge", "Fix the alias", "<p>Fix the bug so that the title column has the heading game_name.</p>",
         L("SELECT title AS game name", "FROM games;"), L("SELECT title AS game_name", "FROM games;"), ["An alias is one word.", "An underscore makes a gap."], broken=True)]},

 {"id": "distinct", "lesson": "distinct", "title": "DISTINCT: no repeats",
  "intro": "<p>A row that is exactly the same as another is a <strong>duplicate</strong>. <strong>DISTINCT</strong> removes duplicates from the result: put it straight after SELECT. With two columns, DISTINCT looks at the pair, so only exact repeats of a pair go. The table itself does not change.</p>",
  "terms": terms("Duplicate", "DISTINCT"),
  "steps": ["Write <code>SELECT DISTINCT</code>.",
            "Add the column, or columns, you want.",
            "Add FROM and the table name.",
            "Run it: every different value shows once."],
  "images": [im("sql-distinct", "distinct")],
  "example": {"title": "every genre once", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take DISTINCT away and run it again.</p>",
              "code": L("SELECT DISTINCT genre", "FROM games;"),
              "explain": ["With DISTINCT there are 7 rows.", "Without it there are 40, one for each game."]},
  "mistakes": [
    {"wrong": "SELECT genre DISTINCT", "why": "DISTINCT must come straight after SELECT, before the column.", "right": "SELECT DISTINCT genre"},
    {"wrong": "DISTINCT only fixes the first column", "why": "With two columns it looks at the pair. Racing on PC and Racing on Console are different pairs.", "right": "SELECT DISTINCT genre, platform keeps each different pair once."}],
  "remember": REM2[3],
  "practice": [
    task("Easy", "The platforms", "<p>Show each platform once.</p>",
         L("-- Each platform once"), L("SELECT DISTINCT platform", "FROM games;"), ["There are 4 platforms."]),
    task("Medium", "The cities", "<p>Show each city of the customers once.</p>",
         L("-- Each city once"), L("SELECT DISTINCT city", "FROM customers;"), ["There are 8 rows: 7 cities and one NULL for customers with no city."]),
    task("Challenge", "Genre and platform pairs", "<p>Change the query so each different pair of genre and platform shows once.</p>",
         L("SELECT genre, platform", "FROM games;"), L("SELECT DISTINCT genre,", "  platform", "FROM games;"), ["19 different pairs.", "DISTINCT goes straight after SELECT and works on both columns."])]},

 {"id": "limit", "lesson": "limit", "title": "LIMIT: only the first rows",
  "intro": "<p><strong>LIMIT</strong> sets the most rows the result will show. It is the last clause, on its own line, and the semicolon goes after it. With no sorting you get the first rows stored in the table. If the table has fewer rows than the limit, you get them all.</p>",
  "terms": terms("LIMIT"),
  "steps": ["Write your SELECT and FROM lines.",
            "On the last line, type <code>LIMIT</code> and a number.",
            "End the line with a semicolon.",
            "Run it and count the rows."],
  "images": [im("sql-limit", "limit")],
  "example": {"title": "a quick peek", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change 3 to 100.</p>",
              "code": L("SELECT title, price", "FROM games", "LIMIT 3;"),
              "explain": ["Only 3 rows show.", "With 100 you would get all 40."]},
  "mistakes": [
    {"wrong": "SELECT *\nLIMIT 5\nFROM games;", "why": "LIMIT must come after FROM. It is the last clause.", "right": "SELECT *\nFROM games\nLIMIT 5;"},
    {"wrong": "LIMIT 1 finds the cheapest game", "why": "With no sorting, LIMIT gives the first stored row, not the cheapest. In Section 4 you will sort first.", "right": "LIMIT only cuts the number of rows."}],
  "remember": REM2[4],
  "practice": [
    task("Easy", "Five customers", "<p>Show the first 5 customers, with every column.</p>",
         L("-- First 5 customers"), L("SELECT *", "FROM customers", "LIMIT 5;"), ["LIMIT 5 shows 5 rows."]),
    task("Medium", "Two orders", "<p>Show the order_id and order_date of the first 2 orders.</p>",
         L("-- First 2 orders"), L("SELECT order_id, order_date", "FROM orders", "LIMIT 2;"), ["Choose the columns, then limit the rows."]),
    task("Challenge", "Fix the order", "<p>Fix the bug so that the query shows the first 3 orders.</p>",
         L("SELECT *", "LIMIT 3", "FROM orders;"), L("SELECT *", "FROM orders", "LIMIT 3;"), ["FROM comes before LIMIT.", "LIMIT is the last line."], broken=True)]},

 {"id": "calculations", "lesson": "calculations", "title": "Calculations in a query",
  "intro": "<p>A calculation in a query is an <strong>expression</strong>, and SQL works it out for every row. The symbols are <strong>operators</strong>: <code>+</code> <code>-</code> <code>*</code> <code>/</code>. Use AS to name the answer. Brackets work first. The table never changes, only the result. When you divide a whole number by a whole number the answer is a whole number: <code>5 / 2</code> is 2. Divide by <code>2.0</code> to keep the decimals.</p>",
  "terms": terms("Expression", "Operator"),
  "steps": ["Pick the column to calculate with.",
            "Add the operator and the number, such as <code>* 2</code>.",
            "Name the answer with AS.",
            "Run it. The new column holds the answer for every row."],
  "images": [im("sql-calculation", "calc")],
  "example": {"title": "double every price", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change <code>* 2</code> to <code>* 3</code>.</p>",
              "code": L("SELECT title,", "  price * 2 AS double_price", "FROM games;"),
              "explain": ["Space Racer: 19.99 * 2 = 39.98.", "The price column in the table has not changed."]},
  "mistakes": [
    {"wrong": "stock / 2 for 5 in stock gives 2.5", "why": "Whole number divided by whole number gives a whole number, so it gives 2.", "right": "stock / 2.0 gives 2.5"},
    {"wrong": "price * 2 changes the price in the table", "why": "A query only works out an answer for the result. The table stays the same.", "right": "The result has the new numbers. The table has the old ones."}],
  "remember": REM2[5],
  "practice": [
    task("Easy", "More stock", "<p>Show each title, and a column new_stock that is the stock plus 10.</p>",
         L("-- Title and new_stock"), L("SELECT title,", "  stock + 10 AS new_stock", "FROM games;"), ["+ adds.", "AS names the new column."]),
    task("Medium", "A sale", "<p>Show each title, and a column sale that is the price take away 2, then times 2. Use brackets.</p>",
         L("-- Title and sale"), L("SELECT title,", "  (price - 2) * 2 AS sale", "FROM games;"), ["Brackets work first: take away 2, then times 2."]),
    task("Challenge", "Half the stock", "<p>Fix the query so half the stock keeps its decimals (Drum Planet shows 2.5).</p>",
         L("SELECT title,", "  stock / 2 AS half", "FROM games;"), L("SELECT title,", "  stock / 2.0 AS half", "FROM games;"), ["2.0 has a decimal point, so the answer keeps its decimals."])]},

 {"id": "joining-text", "lesson": "joining-text", "title": "Joining text",
  "intro": "<p>To <strong>concatenate</strong> is to join pieces of text into one piece. In SQL, <strong>||</strong> (two bars) does it. Text you type goes in <strong>single quotes</strong>, so a space is <code>' '</code>. Do not use <code>+</code>: it is for numbers. If one part is missing (NULL), the whole joined text is missing.</p>",
  "terms": terms("Concatenate", "||", "Single quotes"),
  "steps": ["Write the first piece, a column name or text in single quotes.",
            "Type <code>||</code>, then the next piece.",
            "Add <code>' '</code> between pieces when you need a space.",
            "Name the joined column with AS."],
  "images": [im("sql-concat", "concat")],
  "example": {"title": "full names", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change <code>' '</code> to <code>', '</code>.</p>",
              "code": L("SELECT first_name || ' ' ||", "  last_name AS full_name", "FROM customers;"),
              "explain": ["Quinn, a space and Taylor make Quinn Taylor.", "AS full_name names the column."]},
  "mistakes": [
    {"wrong": "first_name + ' ' + last_name", "why": "+ is for numbers. SQL gives 0 for every row.", "right": "first_name || ' ' || last_name"},
    {"wrong": "first_name || last_name", "why": "There is no space, so the names run together: QuinnTaylor.", "right": "first_name || ' ' || last_name"}],
  "remember": REM2[6],
  "practice": [
    task("Easy", "Name and email", "<p>Show one column called contact that reads like <code>Quinn: quinn.taylor@example.com</code>.</p>",
         L("-- Name and email"), L("SELECT first_name || ': ' ||", "  email AS contact", "FROM customers;"), ["The text ': ' goes in single quotes."]),
    task("Medium", "Genre and title", "<p>Show one column called label that reads like <code>Racing: Space Racer</code>.</p>",
         L("-- Genre and title"), L("SELECT genre || ': ' ||", "  title AS label", "FROM games;"), ["Join the genre, the text ': ' and the title."]),
    task("Challenge", "Plus is not for text", "<p>Run the query: every row shows 0. Fix it so it shows each customer's full name.</p>",
         L("SELECT first_name + ' ' +", "  last_name AS full_name", "FROM customers;"), L("SELECT first_name || ' ' ||", "  last_name AS full_name", "FROM customers;"), ["Use || to join text."])]},

 {"id": "comments-and-tidy-layout", "lesson": "comments-and-tidy-layout", "title": "Comments and tidy layout",
  "intro": "<p>A <strong>comment</strong> is a note for people. It starts with <code>--</code>, and SQL ignores it. <strong>Layout</strong> is how you arrange your code: put each clause on its own line, and with a long column list put each column on its own line too, pushed in by two spaces. SQL does not mind, but people do.</p>",
  "terms": terms("Comment", "Layout"),
  "steps": ["Start a comment line with <code>--</code> and say what the query is for.",
            "Put SELECT, FROM and the other clauses each on their own line.",
            "For a long list of columns, put one column on each line.",
            "Use <code>--</code> in front of a line to switch it off for a moment."],
  "images": [im("sql-layout", "layout")],
  "example": {"title": "a tidy query", "intro": "<p>Click <strong>Try it</strong> and press Run. Then put <code>--</code> in front of <code>genre,</code> and run it again.</p>",
              "code": L("-- Titles, genres, prices", "SELECT", "  title,", "  genre,", "  price", "FROM games;"),
              "explain": ["The comment is ignored.", "Each column is on its own line, so it is easy to switch one off."]},
  "mistakes": [
    {"wrong": "-- SELECT title, price\nFROM games;", "why": "The -- turned the SELECT line into a comment, so the query starts at FROM.", "right": "SELECT title, price\nFROM games;"},
    {"wrong": "- Every game\nSELECT title\nFROM games;", "why": "A comment needs two dashes. One dash is a minus sign, which gives an error.", "right": "-- Every game"}],
  "remember": REM2[7],
  "practice": [
    task("Easy", "Add a comment", "<p>Add a comment line on top that says what the query shows, then run it.</p>",
         L("SELECT title, price", "FROM games;"), L("-- Titles and prices", "SELECT title, price", "FROM games;"), ["The comment starts with -- and SQL ignores it."]),
    task("Medium", "Switch a column off", "<p>Put -- in front of one line so that the genre column is left out.</p>",
         L("SELECT", "  title,", "  genre,", "  price", "FROM games;"), L("SELECT", "  title,", "  -- genre,", "  price", "FROM games;"), ["The line with -- is ignored.", "The result has title and price."]),
    task("Challenge", "Tidy it up", "<p>Rewrite the query with each clause and each column on its own line.</p>",
         L("SELECT title,genre,price", "FROM games;"), L("SELECT", "  title,", "  genre,", "  price", "FROM games;"), ["The result is the same.", "The layout is easier to read."])]},
]

notes = {"title": "Section 2 notes: Choosing What to See",
         "summary": "Step-by-step notes for Section 2: choosing columns, renaming with AS, DISTINCT, LIMIT, calculations, joining text, and comments and layout, with diagrams, examples, common mistakes and practice tasks.",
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
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-2.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-2.json", "a").write("\n")
    print("concepts", len(concepts))
