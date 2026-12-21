"""Builds content/sql-course/notes-7.json (SQL Basic Section 7 notes; key word cards, alt text and Remember points come from
make_sql_section7.py). Run: python3 scripts/make_sql_notes7.py
Same pattern as make_sql_notes6.py: every example, starter and solution is a statement on a copy of shop-small.db. The script runs each
one in SQLite before writing the JSON: examples and solutions must run, and starters marked "broken" must stop with an error.
Starters that are not marked "broken" run, but make the wrong table (a missing comma, the wrong type). Code lines stay at 30 characters."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section7 import T7, ALT7, REM7, SC, MAX, L, DB, check_facts   # noqa: E402


def terms(*names):
    return [{"term": T7[n]["word"], "say": T7[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT7[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "create-table", "lesson": "create-table", "title": "Making a table with CREATE TABLE",
  "intro": "<p><strong>CREATE TABLE</strong> makes a new table. Write its name, then put the columns in brackets. Each column needs a <strong>column definition</strong>: its name, then its data type, with a comma between the columns. A new table is an <strong>empty table</strong>: it has its columns, but no rows yet. Names use letters, numbers and _, with no spaces.</p>",
  "terms": terms("CREATE TABLE", "Column definition", "Empty table"),
  "steps": ["Type <code>CREATE TABLE</code> and the name of your table, then an opening bracket.",
            "Write each column on its own line: the name, then the type.",
            "Put a comma at the end of every column line except the last.",
            "Close the bracket, end with a semicolon and press Run."],
  "images": [im("sql-create-table", "create")],
  "example": {"title": "making a pets table", "intro": "<p>Click <strong>Try it</strong> and press Run. The count shows that the new table is empty. Look at the Tables panel to see the new table.</p>",
              "code": L("CREATE TABLE pets (", "  pet_id INTEGER,", "  name TEXT,", "  age INTEGER", ");", "SELECT COUNT(*) AS pets", "FROM pets;"),
              "explain": ["Three columns, each with a name and a type.", "The count is 0, because no rows were added."]},
  "mistakes": [
    {"wrong": "  author TEXT\n  pages INTEGER", "why": "A comma is missing. SQL does not stop. It reads the two lines as one column, so the table has a column too few.", "right": "  author TEXT,\n  pages INTEGER"},
    {"wrong": "CREATE TABLE my pets (", "why": "A table name cannot have a space, so SQL stops with an error.", "right": "CREATE TABLE my_pets ("}],
  "remember": REM7[1],
  "practice": [
    task("Easy", "A table of pets", "<p>Make a table called pets. It has two columns: name (text) and age (a whole number).</p>",
         L("-- Make the pets table"), L("CREATE TABLE pets (", "  name TEXT,", "  age INTEGER", ");"), ["Each column has a name and a type."]),
    task("Medium", "A table of teachers", "<p>Make a table called teachers with three columns: name (text), subject (text) and room (a whole number).</p>",
         L("-- Make the teachers table"), L("CREATE TABLE teachers (", "  name TEXT,", "  subject TEXT,", "  room INTEGER", ");"), ["Three columns, with commas between them and not after the last."]),
    task("Challenge", "Fix the table name", "<p>The statement stops with an error. Fix it.</p>",
         L("CREATE TABLE my cars (", "  brand TEXT", ");"), L("CREATE TABLE my_cars (", "  brand TEXT", ");"), ["A name cannot have a space.", "Use an underscore, my_cars."], broken=True)]},

 {"id": "choosing-data-types", "lesson": "choosing-data-types", "title": "Choosing data types",
  "intro": "<p>Every column holds one kind of fact. The <strong>data type</strong> says which kind. <strong>INTEGER</strong> is for whole numbers, <strong>TEXT</strong> is for words and letters, and <strong>REAL</strong> is for numbers with a decimal point. A <strong>DATE</strong> is kept as text with the year first. Phone numbers and codes are TEXT, because an INTEGER drops a 0 at the start. SQLite lets a wrong type in, but other databases refuse it, so pick the right type anyway.</p>",
  "terms": terms("Data type", "INTEGER", "TEXT", "REAL", "DATE"),
  "steps": ["Look at the facts the column will hold: words, whole numbers, decimals or dates.",
            "Choose TEXT, INTEGER, REAL or DATE to match.",
            "Ask: could it start with a 0? If so, choose TEXT.",
            "Write the type after the column's name."],
  "images": [im("sql-column-types", "types")],
  "example": {"title": "four types in one table", "intro": "<p>Click <strong>Try it</strong> and press Run. Each column holds its own kind of fact.</p>",
              "code": L("CREATE TABLE puppies (", "  name TEXT,", "  age INTEGER,", "  weight REAL,", "  born DATE", ");", "INSERT INTO puppies", "VALUES ('Rex', 2, 12.5,", "  '2024-05-01');", "SELECT * FROM puppies;"),
              "explain": ["Words are TEXT, the age is an INTEGER and the weight is REAL.", "The date is written year first, in quotes."]},
  "mistakes": [
    {"wrong": "phone INTEGER", "why": "A phone number is not a number to add up. An INTEGER drops a 0 at the start, so 0712345 becomes 712345.", "right": "phone TEXT"},
    {"wrong": "'21/12/2026'", "why": "Written day first, dates do not sort in the right order. Put the year first.", "right": "'2026-12-21'"}],
  "remember": REM7[2],
  "practice": [
    task("Easy", "A table of cars", "<p>Make a table called cars with brand (text), year (a whole number) and price (a decimal).</p>",
         L("-- Make the cars table"), L("CREATE TABLE cars (", "  brand TEXT,", "  year INTEGER,", "  price REAL", ");"), ["A price has a decimal point, so REAL."]),
    task("Medium", "A table of friends", "<p>Make a table called friends with name (text), phone (a number that can start with 0) and birthday (a date).</p>",
         L("-- Make the friends table"), L("CREATE TABLE friends (", "  name TEXT,", "  phone TEXT,", "  birthday DATE", ");"), ["The phone number is TEXT, so a 0 at the start stays."]),
    task("Challenge", "The wrong type", "<p>This table runs, but the phone column has the wrong type. Fix it, and press Reset database first.</p>",
         L("CREATE TABLE contacts (", "  name TEXT,", "  phone INTEGER", ");"), L("CREATE TABLE contacts (", "  name TEXT,", "  phone TEXT", ");"), ["An INTEGER would drop the 0 at the start of a phone number."])]},

 {"id": "primary-key-and-autoincrement", "lesson": "primary-key-and-autoincrement", "title": "PRIMARY KEY and AUTOINCREMENT",
  "intro": "<p>A <strong>PRIMARY KEY</strong> is the column that is different in every row. <strong>AUTOINCREMENT</strong> makes SQL count for you: each new row gets the next number, and a number is never used twice. It only works on a column that is exactly <code>INTEGER PRIMARY KEY</code>. Then you can leave the key out of your INSERT.</p>",
  "terms": terms("PRIMARY KEY", "AUTOINCREMENT"),
  "steps": ["Write the key column first, with the type <code>INTEGER</code>.",
            "After the type, write <code>PRIMARY KEY</code>, then <code>AUTOINCREMENT</code>.",
            "Add the other columns, with commas between.",
            "When you INSERT, name the other columns and leave the key out."],
  "images": [im("sql-primary-auto", "primary")],
  "example": {"title": "numbers made for you", "intro": "<p>Click <strong>Try it</strong> and press Run. You give only names, and SQL gives the numbers.</p>",
              "code": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");", "INSERT INTO pets (name)", "VALUES ('Rex'), ('Mia'),", "  ('Sam');", "SELECT * FROM pets;"),
              "explain": ["The rows get pet_id 1, 2 and 3.", "If you delete row 3, the next row gets 4, not 3."]},
  "mistakes": [
    {"wrong": "pet_id INT PRIMARY KEY\n  AUTOINCREMENT,", "why": "AUTOINCREMENT only works on INTEGER. INT is a different word, so SQL stops with an error.", "right": "pet_id INTEGER PRIMARY KEY\n  AUTOINCREMENT,"},
    {"wrong": "VALUES (1, 'Rex');\nVALUES (1, 'Mia');", "why": "Both rows use the key 1. A key must be different in every row, so SQL stops with an error.", "right": "Leave the key out and let AUTOINCREMENT count."}],
  "remember": REM7[3],
  "practice": [
    task("Easy", "A table with a key", "<p>Make a table called staff. The key, staff_id, counts for you. Add a name column (text).</p>",
         L("-- Make the staff table"), L("CREATE TABLE staff (", "  staff_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");"), ["INTEGER PRIMARY KEY AUTOINCREMENT, on two lines to keep them short."]),
    task("Medium", "Let SQL number the rows", "<p>The table is made for you. Add two people to it, Ada Kay and Max Rowe, without giving a staff_id.</p>",
         L("CREATE TABLE staff (", "  staff_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");", "-- Add the two people"),
         L("CREATE TABLE staff (", "  staff_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");", "INSERT INTO staff (name)", "VALUES ('Ada Kay'),", "  ('Max Rowe');", "SELECT * FROM staff;"), ["They get the numbers 1 and 2."]),
    task("Challenge", "INT or INTEGER?", "<p>The statement stops with an error. Fix it.</p>",
         L("CREATE TABLE rooms (", "  room_id INT PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");"), L("CREATE TABLE rooms (", "  room_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");"), ["AUTOINCREMENT needs the type INTEGER, not INT."], broken=True)]},

 {"id": "not-null-and-default", "lesson": "not-null-and-default", "title": "NOT NULL and DEFAULT",
  "intro": "<p><strong>NOT NULL</strong> is a rule: the column can never be empty, so an INSERT must give it a value. <strong>DEFAULT</strong> gives a column a value to use when you leave it out. If you do give a value, SQL uses yours. A column can have both rules, one after the other. A NOT NULL column with no DEFAULT must be in every INSERT.</p>",
  "terms": terms("NOT NULL", "DEFAULT"),
  "steps": ["After the column's type, write <code>NOT NULL</code> if it must always have a value.",
            "Write <code>DEFAULT</code> and a value if it should start with one.",
            "Text values go in single quotes. Numbers do not.",
            "In your INSERT, leave out a column that has a DEFAULT, to use it."],
  "images": [im("sql-not-null-default", "notnull")],
  "example": {"title": "a name that is needed", "intro": "<p>Click <strong>Try it</strong> and press Run. The city is left out, so it gets the default.</p>",
              "code": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT DEFAULT 'Unknown'", ");", "INSERT INTO members (name)", "VALUES ('Mia');", "SELECT * FROM members;"),
              "explain": ["The name was given. The city was not.", "SQL used the DEFAULT: Unknown."]},
  "mistakes": [
    {"wrong": "INSERT INTO members (city)\nVALUES ('Seaview');", "why": "The name is NOT NULL and has no DEFAULT, so it must be in the INSERT.", "right": "INSERT INTO members\n  (name, city)\nVALUES ('Mia', 'Seaview');"},
    {"wrong": "city TEXT DEFAULT Unknown", "why": "A text value needs single quotes, in a DEFAULT as everywhere else.", "right": "city TEXT DEFAULT 'Unknown'"}],
  "remember": REM7[4],
  "practice": [
    task("Easy", "A column that is needed", "<p>Make a table called clubs with name (text, NOT NULL) and room (text).</p>",
         L("-- Make the clubs table"), L("CREATE TABLE clubs (", "  name TEXT NOT NULL,", "  room TEXT", ");"), ["NOT NULL goes after the type."]),
    task("Medium", "A starting value", "<p>Make a table called tickets with seat (text, NOT NULL) and price (a decimal, DEFAULT 5.5). Then add a ticket for seat A1 with no price.</p>",
         L("-- Make the tickets table", "-- Add seat A1"),
         L("CREATE TABLE tickets (", "  seat TEXT NOT NULL,", "  price REAL DEFAULT 5.5", ");", "INSERT INTO tickets (seat)", "VALUES ('A1');", "SELECT * FROM tickets;"), ["Seat A1 gets the price 5.5."]),
    task("Challenge", "The missing name", "<p>The INSERT stops with an error. Fix it, so that the row Mia, Seaview is added.</p>",
         L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT", ");", "INSERT INTO members (city)", "VALUES ('Seaview');"),
         L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT", ");", "INSERT INTO members", "  (name, city)", "VALUES ('Mia', 'Seaview');"), ["name is NOT NULL, so it needs a value."], broken=True)]},

 {"id": "adding-rows-to-your-table", "lesson": "adding-rows-to-your-table", "title": "Adding rows to your new table",
  "intro": "<p>A new table has 0 rows. You fill it with INSERT, as you did in Section 6. Name the columns, leave out the key, and run a SELECT to check. UPDATE and DELETE work on your own table too. Your table lives in this editor only, and Reset database removes it.</p>",
  "terms": [],
  "steps": ["Make the table with CREATE TABLE.",
            "Add rows with <code>INSERT INTO</code>, naming the columns and leaving out the key.",
            "Check with <code>SELECT * FROM</code> and the table's name.",
            "Fix a row with UPDATE and WHERE, or remove it with DELETE and WHERE."],
  "images": [im("sql-new-rows", "newrows")],
  "example": {"title": "a table of books", "intro": "<p>Click <strong>Try it</strong> and press Run.</p>",
              "code": L("CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES ('Moon Pirates', 240),", "  ('Cake Wars', 180);", "SELECT * FROM books;"),
              "explain": ["One INSERT adds two rows.", "The rows get book_id 1 and 2."]},
  "mistakes": [
    {"wrong": "(title, pages)\nVALUES (240, 'Moon Pirates');", "why": "The values are in the wrong order. SQLite does not stop: it puts the number in the title and the words in pages.", "right": "(title, pages)\nVALUES ('Moon Pirates', 240);"},
    {"wrong": "Run the INSERT twice", "why": "With an automatic key, each run adds the row again, so you have two of the same book.", "right": "Run it once, then check with SELECT."}],
  "remember": REM7[5],
  "practice": [
    task("Easy", "One more book", "<p>The books table is made for you. Add one book: Blue Cat, 96 pages.</p>",
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "-- Add Blue Cat"),
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES ('Blue Cat', 96);", "SELECT * FROM books;"), ["Name the columns, then give the values in that order."]),
    task("Medium", "Add, change, remove", "<p>Add two books, then change Cake Wars to 200 pages, and remove Blue Cat.</p>",
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "-- Add Cake Wars (180) and", "-- Blue Cat (96), then change", "-- and remove"),
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "VALUES ('Cake Wars', 180),", "  ('Blue Cat', 96);", "UPDATE books", "SET pages = 200", "WHERE title = 'Cake Wars';", "DELETE FROM books", "WHERE title = 'Blue Cat';", "SELECT * FROM books;"), ["Section 6 works on your own table too."]),
    task("Challenge", "The wrong order", "<p>This INSERT runs, but the facts are in the wrong places. Fix it, and press Reset database first.</p>",
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES (240, 'Moon Pirates');"),
         L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES ('Moon Pirates', 240);"), ["The values follow the order of the column list."])]},

 {"id": "alter-and-drop-table", "lesson": "alter-and-drop-table", "title": "ALTER TABLE and DROP TABLE",
  "intro": "<p><strong>ALTER TABLE</strong> changes a table that already exists. <strong>ADD COLUMN</strong> adds a new column. The rows that are already there get NULL in it, or the DEFAULT. A NOT NULL column needs a DEFAULT when you add it. <strong>DROP TABLE</strong> deletes a whole table and all its rows, with no undo, so only drop tables you made yourself. <strong>IF EXISTS</strong> stops an error when the table is already gone.</p>",
  "terms": terms("ALTER TABLE", "ADD COLUMN", "DROP TABLE", "IF EXISTS"),
  "steps": ["To add a column, write <code>ALTER TABLE</code> and the table's name.",
            "On the next line, write <code>ADD COLUMN</code>, then the column's name and type.",
            "Add <code>DEFAULT</code> and a value if the old rows should start with one.",
            "To delete a table, write <code>DROP TABLE</code> and its name. Check the name twice."],
  "images": [im("sql-alter-add", "alter"), im("sql-drop-table", "drop")],
  "example": {"title": "adding a column", "intro": "<p>Click <strong>Try it</strong> and press Run. The old rows get the default colour.</p>",
              "code": L("CREATE TABLE pets (", "  name TEXT", ");", "INSERT INTO pets", "VALUES ('Rex'), ('Mia');", "ALTER TABLE pets", "ADD COLUMN colour TEXT", "  DEFAULT 'brown';", "SELECT * FROM pets;"),
              "explain": ["The new column is on the right.", "Rex and Mia were there first, so they get the DEFAULT."]},
  "mistakes": [
    {"wrong": "ADD COLUMN age INTEGER\n  NOT NULL;", "why": "The old rows would have nothing in a NOT NULL column, so SQL stops with an error.", "right": "ADD COLUMN age INTEGER\n  NOT NULL DEFAULT 0;"},
    {"wrong": "DROP TABLE games;", "why": "This deletes the shop's games table, and every game in it. There is no undo. Press Reset database if you do it by mistake.", "right": "Drop only tables you made yourself."}],
  "remember": REM7[6],
  "practice": [
    task("Easy", "Add a column", "<p>The pets table is made for you. Add a column called age (a whole number).</p>",
         L("CREATE TABLE pets (", "  name TEXT", ");", "-- Add the age column"), L("CREATE TABLE pets (", "  name TEXT", ");", "ALTER TABLE pets", "ADD COLUMN age INTEGER;"), ["ALTER TABLE, then ADD COLUMN, a name and a type."]),
    task("Medium", "A starting value", "<p>The pets table has two rows. Add a column called legs (a whole number) that starts at 4 for the old rows.</p>",
         L("CREATE TABLE pets (", "  name TEXT", ");", "INSERT INTO pets", "VALUES ('Rex'), ('Mia');", "-- Add the legs column"),
         L("CREATE TABLE pets (", "  name TEXT", ");", "INSERT INTO pets", "VALUES ('Rex'), ('Mia');", "ALTER TABLE pets", "ADD COLUMN legs INTEGER", "  DEFAULT 4;", "SELECT * FROM pets;"), ["Both old rows get 4."]),
    task("Challenge", "NOT NULL needs a DEFAULT", "<p>The ALTER stops with an error. Fix it so that Rex gets the age 0.</p>",
         L("CREATE TABLE pets (", "  name TEXT NOT NULL", ");", "INSERT INTO pets", "VALUES ('Rex');", "ALTER TABLE pets", "ADD COLUMN age INTEGER", "  NOT NULL;"),
         L("CREATE TABLE pets (", "  name TEXT NOT NULL", ");", "INSERT INTO pets", "VALUES ('Rex');", "ALTER TABLE pets", "ADD COLUMN age INTEGER", "  NOT NULL DEFAULT 0;"), ["A NOT NULL column needs a DEFAULT, so that old rows have a value."], broken=True)]},
]

notes = {"title": "Section 7 notes: Making Your Own Tables",
         "summary": "Step-by-step notes for Section 7: making a table with CREATE TABLE, choosing data types, primary keys and AUTOINCREMENT, NOT NULL and DEFAULT, adding rows to your own table, and changing or dropping tables, with diagrams, examples, common mistakes and practice tasks.",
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
            elif not runs(t["starter"]):
                bad += 1; print("STARTER ERRORS (not marked broken)", c["id"], t["title"])
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    bad += check_facts()
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-7.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-7.json", "a").write("\n")
    print("concepts", len(concepts), "practice tasks", sum(len(c["practice"]) for c in concepts), "planned broken starters", broken_n)
