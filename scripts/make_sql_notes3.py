"""Builds content/sql-course/notes-3.json (SQL Basic Section 3 notes; key word cards, alt text and Remember points come from
make_sql_section3.py). Run: python3 scripts/make_sql_notes3.py
Same pattern as make_sql_notes2.py, but every example, starter and solution is a query on the big data set (shop-large.db.gz,
read only). The script runs each one in SQLite before writing the JSON: examples and solutions must run, and starters marked
"broken" must fail. Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section3 import T3, ALT3, REM3, SC, MAX, L, big_db   # noqa: E402


def terms(*names):
    return [{"term": T3[n]["word"], "say": T3[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT3[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "why-where", "lesson": "why-where", "title": "Why we need WHERE",
  "intro": "<p>The shop's big <strong>data set</strong> has 20,000 customers, 1,000 games and 100,000 orders: far too many rows to read by eye. <strong>WHERE</strong> keeps only the rows that match a <strong>condition</strong>, a test that is true or false for each row. Keeping some rows and leaving the rest out is called a <strong>filter</strong>. WHERE goes on its own line, after FROM.</p>",
  "terms": terms("Data set", "WHERE", "Condition", "Filter"),
  "steps": ["Write <code>SELECT</code> and the columns you want.",
            "On the next line, write <code>FROM</code> and the table.",
            "On the next line, write <code>WHERE</code> and a condition, such as <code>city = 'Seaview'</code>.",
            "Press Run. Only the rows where the condition is true are shown."],
  "images": [im("sql-where-sieve", "sieve")],
  "example": {"title": "the customers from Seaview", "intro": "<p>Click <strong>Try it</strong> and press Run. The first time, download the data set when the page asks.</p>",
              "code": L("SELECT first_name, city", "FROM customers", "WHERE city = 'Seaview';"),
              "explain": ["2,461 rows out of 20,000.", "The page shows the first 100 rows, and says how many there are in total."]},
  "mistakes": [
    {"wrong": "SELECT *\nWHERE genre = 'Sport'\nFROM games;", "why": "WHERE must come after FROM, so SQL stops with an error.", "right": "SELECT *\nFROM games\nWHERE genre = 'Sport';"},
    {"wrong": "WHERE changes the table", "why": "WHERE only chooses which rows the result shows. The table keeps every row.", "right": "WHERE only filters the result."}],
  "remember": REM3[1],
  "practice": [
    task("Easy", "Lakeside customers", "<p>Show every column of the customers who live in Lakeside.</p>",
         L("-- Lakeside customers"), L("SELECT *", "FROM customers", "WHERE city = 'Lakeside';"), ["2,488 rows.", "Lakeside is text, so it goes in single quotes."]),
    task("Medium", "Console games", "<p>Show the title and genre of every game for Console.</p>",
         L("-- Console games"), L("SELECT title, genre", "FROM games", "WHERE platform = 'Console';"), ["277 rows.", "The condition is on platform, even though you do not show that column."]),
    task("Challenge", "Fix the order", "<p>This query stops with an error. Fix it so it shows every Adventure game.</p>",
         L("SELECT title", "WHERE genre = 'Adventure'", "FROM games;"), L("SELECT title", "FROM games", "WHERE genre = 'Adventure';"),
         ["WHERE goes after FROM.", "201 rows."], broken=True)]},

 {"id": "comparing-values", "lesson": "comparing-values", "title": "Comparing values",
  "intro": "<p>A <strong>comparison operator</strong> compares two values. <strong>=</strong> is equal to and <strong>&lt;&gt;</strong> is not equal to. <strong>&lt;</strong> is less than and <strong>&gt;</strong> is greater than: the open side faces the bigger value. <strong>&lt;=</strong> and <strong>&gt;=</strong> also let the value be equal; the equals sign goes second.</p>",
  "terms": terms("Comparison operator", "=", "<>", "< and >", "<= and >="),
  "steps": ["Choose the column to test, such as <code>price</code>.",
            "Choose the operator: <code>= &lt;&gt; &lt; &gt; &lt;= &gt;=</code>.",
            "Type the value to compare with.",
            "Run it, and read the number of rows under the Result box."],
  "images": [im("sql-compare", "compare")],
  "example": {"title": "games under 5", "intro": "<p>Click <strong>Try it</strong> and press Run. Then try <code>&lt;=</code> and <code>&gt;</code>.</p>",
              "code": L("SELECT title, price", "FROM games", "WHERE price < 5;"),
              "explain": ["81 games cost less than 5.", "All of them cost 4.99."]},
  "mistakes": [
    {"wrong": "WHERE stock => 50", "why": "The equals sign goes second, so => is an error.", "right": "WHERE stock >= 50"},
    {"wrong": "WHERE stock == 0", "why": "SQLite accepts ==, but most databases do not. Use one = sign.", "right": "WHERE stock = 0"}],
  "remember": REM3[2],
  "practice": [
    task("Easy", "Sold out", "<p>Show the title of every game with 0 in stock.</p>",
         L("-- Sold out"), L("SELECT title", "FROM games", "WHERE stock = 0;"), ["32 rows."]),
    task("Medium", "Plenty in stock", "<p>Show the title and stock of every game with 50 or more in stock.</p>",
         L("-- 50 or more in stock"), L("SELECT title, stock", "FROM games", "WHERE stock >= 50;"), ["168 rows.", "&gt;= keeps 50 as well."]),
    task("Challenge", "Fix the sign", "<p>This query stops with an error. Fix it so it shows the games that cost 49.99 or less.</p>",
         L("SELECT title, price", "FROM games", "WHERE price =< 49.99;"), L("SELECT title, price", "FROM games", "WHERE price <= 49.99;"),
         ["The equals sign goes second: &lt;=."], broken=True)]},

 {"id": "text-and-numbers", "lesson": "text-and-numbers", "title": "Text, numbers and dates",
  "intro": "<p>A <strong>text value</strong> goes in single quotes, like <code>'Racing'</code>. A <strong>number value</strong> has no quotes, like <code>19.99</code>. With =, text is <strong>case sensitive</strong>: <code>'racing'</code> does not find Racing. Dates are text written year, month, day, like <code>'2025-12-25'</code>, so &lt; and &gt; work on them too.</p>",
  "terms": terms("Text value", "Number value", "Case sensitive"),
  "steps": ["Look at a few rows first, to see how the text is spelled.",
            "Put text and dates in single quotes.",
            "Type numbers with no quotes.",
            "Match the capital letters exactly when you use =."],
  "images": [im("sql-text-number", "textnum")],
  "example": {"title": "Christmas Day orders", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the year to 2024.</p>",
              "code": L("SELECT *", "FROM orders", "WHERE order_date =", "  '2025-12-25';"),
              "explain": ["75 orders.", "The date is text, in quotes, written year-month-day."]},
  "mistakes": [
    {"wrong": "WHERE genre = Racing", "why": "Without quotes, SQL thinks Racing is a column name, and stops with an error.", "right": "WHERE genre = 'Racing'"},
    {"wrong": "WHERE genre = 'racing'", "why": "No error, but no rows: the capitals do not match.", "right": "WHERE genre = 'Racing'"}],
  "remember": REM3[3],
  "practice": [
    task("Easy", "Puzzle games", "<p>Show the title of every Puzzle game.</p>",
         L("-- Puzzle games"), L("SELECT title", "FROM games", "WHERE genre = 'Puzzle';"), ["133 rows.", "Puzzle has a capital P."]),
    task("Medium", "New games", "<p>Show the title and release_date of the games released on or after 1 January 2026.</p>",
         L("-- Released in 2026"), L("SELECT title, release_date", "FROM games", "WHERE release_date >=", "  '2026-01-01';"),
         ["82 rows.", "Dates compare in order, because the year comes first."]),
    task("Challenge", "Fix the quotes", "<p>This query stops with an error. Fix it so it shows the customers from Brookfield.</p>",
         L("SELECT first_name, city", "FROM customers", "WHERE city = Brookfield;"), L("SELECT first_name, city", "FROM customers", "WHERE city = 'Brookfield';"),
         ["Text goes in single quotes.", "2,497 rows."], broken=True)]},

 {"id": "and-or-not", "lesson": "and-or-not", "title": "AND, OR and NOT",
  "intro": "<p><strong>AND</strong> keeps a row only if both conditions are true, so the result gets smaller. <strong>OR</strong> keeps a row if at least one is true, so the result gets bigger. <strong>NOT</strong> turns a condition round. A <strong>truth table</strong> shows every result. Write the column name again after AND or OR.</p>",
  "terms": terms("AND", "OR", "NOT", "Truth table"),
  "steps": ["Write the first condition after WHERE.",
            "On the next line, pushed in two spaces, write AND or OR.",
            "Write the second condition in full, with its column name.",
            "Run it. AND makes fewer rows, OR makes more."],
  "images": [im("sql-truth-table", "truth")],
  "example": {"title": "Racing games for PC", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change AND to OR.</p>",
              "code": L("SELECT title, platform", "FROM games", "WHERE genre = 'Racing'", "  AND platform = 'PC';"),
              "explain": ["With AND: 58 rows.", "With OR: every Racing game plus every PC game."]},
  "mistakes": [
    {"wrong": "WHERE genre = 'Racing'\n  OR 'Sport'", "why": "No error, but SQL reads 'Sport' on its own as false, so you only get the Racing games.", "right": "WHERE genre = 'Racing'\n  OR genre = 'Sport'"},
    {"wrong": "WHERE price < 10 AND > 0", "why": "Each test needs its own column name, so this is an error.", "right": "WHERE price < 10\n  AND price > 0"}],
  "remember": REM3[4],
  "practice": [
    task("Easy", "Cheap phone games", "<p>Show the title and price of every Phone game that costs less than 10.</p>",
         L("-- Cheap phone games"), L("SELECT title, price", "FROM games", "WHERE platform = 'Phone'", "  AND price < 10;"), ["Both tests must be true."]),
    task("Medium", "Two genres", "<p>Show the title and genre of every Platform or Puzzle game.</p>",
         L("-- Platform or Puzzle"), L("SELECT title, genre", "FROM games", "WHERE genre = 'Platform'", "  OR genre = 'Puzzle';"), ["280 rows: 147 Platform and 133 Puzzle."]),
    task("Challenge", "Everything but Racing", "<p>Use NOT to show the title and genre of every game that is not a Racing game.</p>",
         L("-- Not Racing"), L("SELECT title, genre", "FROM games", "WHERE NOT genre = 'Racing';"), ["791 rows.", "The same as genre &lt;&gt; 'Racing'."])]},

 {"id": "between-and-in", "lesson": "between-and-in", "title": "BETWEEN and IN",
  "intro": "<p><strong>BETWEEN</strong> matches values from one value to another, and both ends count. Put the smaller value first, or you get no rows. It works for numbers and dates. <strong>IN</strong> matches any value in a list: put the list in brackets, with commas between the values. It is a short way to write many ORs.</p>",
  "terms": terms("BETWEEN", "IN"),
  "steps": ["For a range, write <code>column BETWEEN low AND high</code>.",
            "For a list, write <code>column IN (</code>, the values with commas, then <code>)</code>.",
            "Put text and dates in single quotes.",
            "Run it and check the number of rows."],
  "images": [im("sql-between-in", "between")],
  "example": {"title": "the orders in January 2024", "intro": "<p>Click <strong>Try it</strong> and press Run. Then swap the two dates.</p>",
              "code": L("SELECT *", "FROM orders", "WHERE order_date BETWEEN", "  '2024-01-01'", "  AND '2024-01-31';"),
              "explain": ["2,214 orders.", "With the dates swapped there are no rows."]},
  "mistakes": [
    {"wrong": "BETWEEN 20 AND 10", "why": "No error, but no rows: the smaller value must come first.", "right": "BETWEEN 10 AND 20"},
    {"wrong": "IN 'PC', 'Phone'", "why": "The list needs round brackets, so this is an error.", "right": "IN ('PC', 'Phone')"}],
  "remember": REM3[5],
  "practice": [
    task("Easy", "Mid-price games", "<p>Show the title and price of every game from 20 to 30.</p>",
         L("-- From 20 to 30"), L("SELECT title, price", "FROM games", "WHERE price", "  BETWEEN 20 AND 30;"), ["Both 20 and 30 would count."]),
    task("Medium", "Three towns", "<p>Show the first_name and city of every customer from Seaview, Oakport or Lakeside. Use IN.</p>",
         L("-- Three towns"), L("SELECT first_name, city", "FROM customers", "WHERE city IN ('Seaview',", "  'Oakport', 'Lakeside');"), ["7,393 rows."]),
    task("Challenge", "Fix the list", "<p>This query stops with an error. Fix it so it shows the games for PC or Console.</p>",
         L("SELECT title, platform", "FROM games", "WHERE platform", "  IN 'PC', 'Console';"), L("SELECT title, platform", "FROM games", "WHERE platform", "  IN ('PC', 'Console');"),
         ["The list goes in round brackets."], broken=True)]},

 {"id": "like-and-wildcards", "lesson": "like-and-wildcards", "title": "LIKE and wildcards",
  "intro": "<p><strong>LIKE</strong> matches text that fits a pattern. A <strong>wildcard</strong> stands for other letters: <code>%</code> is any number of letters, even none, and <code>_</code> is exactly one letter. LIKE ignores capitals for A to Z. Wildcards only work with LIKE, not with =.</p>",
  "terms": terms("LIKE", "Wildcard"),
  "steps": ["Write <code>column LIKE</code> and a pattern in single quotes.",
            "Use <code>%</code> where any letters can go: <code>'Moon%'</code>, <code>'%Kart'</code> or <code>'%Kart%'</code>.",
            "Use <code>_</code> for exactly one letter.",
            "Run it and check a few rows."],
  "images": [im("sql-like", "like")],
  "example": {"title": "titles with Kart in them", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take away the first %.</p>",
              "code": L("SELECT title", "FROM games", "WHERE title LIKE '%Kart%';"),
              "explain": ["47 titles.", "Without the first %, only titles that start with Kart are found."]},
  "mistakes": [
    {"wrong": "WHERE title = 'Moon%'", "why": "No error, but no rows: = does not use wildcards.", "right": "WHERE title LIKE 'Moon%'"},
    {"wrong": "WHERE title LIKE 'Moon*'", "why": "* is not a wildcard in SQL, so nothing matches.", "right": "WHERE title LIKE 'Moon%'"}],
  "remember": REM3[6],
  "practice": [
    task("Easy", "Starts with Pixel", "<p>Show every title that starts with Pixel.</p>",
         L("-- Starts with Pixel"), L("SELECT title", "FROM games", "WHERE title LIKE 'Pixel%';"), ["The % goes at the end."]),
    task("Medium", "Ends with Club", "<p>Show the title and genre of every game whose title ends with Club.</p>",
         L("-- Ends with Club"), L("SELECT title, genre", "FROM games", "WHERE title LIKE '%Club';"), ["The % goes at the start.", "These are all Sport games."]),
    task("Challenge", "Four-letter names", "<p>Show the first_name of every customer whose first name has exactly four letters.</p>",
         L("-- Four-letter names"), L("SELECT first_name", "FROM customers", "WHERE first_name", "  LIKE '____';"), ["Four underscores: one for each letter."])]},

 {"id": "empty-values", "lesson": "empty-values", "title": "Empty values: IS NULL",
  "intro": "<p><strong>NULL</strong> is an empty value: nothing was stored. It is not 0 and not empty text. Find empty values with <strong>IS NULL</strong>, and the rest with <strong>IS NOT NULL</strong>. <code>= NULL</code> is never true, so it finds no rows, with no error to warn you. NULLs are also left out by tests like <code>city &lt;&gt; 'Seaview'</code>.</p>",
  "terms": terms("NULL", "IS NULL"),
  "steps": ["Write <code>WHERE</code> and the column.",
            "Type <code>IS NULL</code> to find the empty values.",
            "Or type <code>IS NOT NULL</code> to find the values that are not empty.",
            "Never use <code>= NULL</code>."],
  "images": [im("sql-null", "null")],
  "example": {"title": "customers with no city", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add NOT before NULL.</p>",
              "code": L("SELECT *", "FROM customers", "WHERE city IS NULL;"),
              "explain": ["279 customers have no city.", "With IS NOT NULL: 19,721."]},
  "mistakes": [
    {"wrong": "WHERE city = NULL", "why": "= NULL is never true, so there are no rows.", "right": "WHERE city IS NULL"},
    {"wrong": "WHERE city = ''", "why": "Empty text is not the same as NULL. No city here is stored as empty text.", "right": "WHERE city IS NULL"}],
  "remember": REM3[7],
  "practice": [
    task("Easy", "Customers with a city", "<p>Show the first_name and city of every customer who has a city.</p>",
         L("-- Has a city"), L("SELECT first_name, city", "FROM customers", "WHERE city IS NOT NULL;"), ["19,721 rows."]),
    task("Medium", "No city, joined in 2026", "<p>Show every column of the customers with no city who joined on or after 1 January 2026.</p>",
         L("-- No city, joined 2026"), L("SELECT *", "FROM customers", "WHERE city IS NULL", "  AND joined >= '2026-01-01';"), ["Two tests joined with AND."]),
    task("Challenge", "Fix the test", "<p>This query finds no rows. Fix it so it shows the customers with no city.</p>",
         L("SELECT first_name, last_name", "FROM customers", "WHERE city = NULL;"), L("SELECT first_name, last_name", "FROM customers", "WHERE city IS NULL;"),
         ["= NULL is never true.", "IS NULL finds the 279 empty cities."])]},

 {"id": "brackets-in-conditions", "lesson": "brackets-in-conditions", "title": "Brackets in conditions",
  "intro": "<p>In SQL, <strong>AND works before OR</strong>, just as times works before plus in maths. So <code>a OR b AND c</code> means <code>a OR (b AND c)</code>. <strong>Brackets</strong> make a part work first: <code>(a OR b) AND c</code>. If a condition mixes AND and OR, use brackets.</p>",
  "terms": terms("Brackets"),
  "steps": ["Write the condition in words first: what must be true?",
            "Find the part that is an OR, such as Racing or Sport.",
            "Put brackets round that part.",
            "Add the AND part after the brackets, and run it."],
  "images": [im("sql-brackets", "brackets")],
  "example": {"title": "cheap Racing or Sport games", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take the brackets away and run it again.</p>",
              "code": L("SELECT title, genre, price", "FROM games", "WHERE (genre = 'Racing'", "  OR genre = 'Sport')", "  AND price < 10;"),
              "explain": ["With brackets: 78 rows, all under 10.", "Without them: 234 rows, with every Racing game."]},
  "mistakes": [
    {"wrong": "WHERE genre = 'Racing'\n  OR genre = 'Sport'\n  AND price < 10", "why": "AND works first, so every Racing game is kept, cheap or not.", "right": "WHERE (genre = 'Racing'\n  OR genre = 'Sport')\n  AND price < 10"},
    {"wrong": "WHERE (genre = 'Racing'\n  OR genre = 'Sport'\n  AND price < 10", "why": "Every ( needs a ), so this is an error.", "right": "WHERE (genre = 'Racing'\n  OR genre = 'Sport')\n  AND price < 10"}],
  "remember": REM3[8],
  "practice": [
    task("Easy", "Cheap PC or Phone games", "<p>Show the title, platform and price of every PC or Phone game under 10.</p>",
         L("-- Cheap PC or Phone"), L("SELECT title, platform, price", "FROM games", "WHERE (platform = 'PC'", "  OR platform = 'Phone')", "  AND price < 10;"), ["Brackets round the OR part."]),
    task("Medium", "Sold out Puzzle or Sport", "<p>Show the title and genre of every Puzzle or Sport game with 0 in stock.</p>",
         L("-- Sold out Puzzle or Sport"), L("SELECT title, genre", "FROM games", "WHERE (genre = 'Puzzle'", "  OR genre = 'Sport')", "  AND stock = 0;"), ["IN works too: genre IN ('Puzzle', 'Sport')."]),
    task("Challenge", "Close the bracket", "<p>This query stops with an error. Fix it so it shows the Racing or Platform games over 40.</p>",
         L("SELECT title, price", "FROM games", "WHERE (genre = 'Racing'", "  OR genre = 'Platform'", "  AND price > 40;"), L("SELECT title, price", "FROM games", "WHERE (genre = 'Racing'", "  OR genre = 'Platform')", "  AND price > 40;"),
         ["Every ( needs a )."], broken=True)]},
]

notes = {"title": "Section 3 notes: Searching with WHERE",
         "summary": "Step-by-step notes for Section 3: WHERE, comparisons, text, numbers and dates, AND, OR and NOT, BETWEEN and IN, LIKE and wildcards, IS NULL and brackets, with diagrams, examples, common mistakes and practice tasks on the big data set.",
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
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-3.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-3.json", "a").write("\n")
    print("concepts", len(concepts))
