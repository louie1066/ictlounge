"""Builds content/sql-course/section-7.json (SQL Basic, Section 7 Making Your Own Tables). Run: python3 scripts/make_sql_section7.py
Same pattern as make_sql_section6.py (helpers, checks, shop-small.db, code lines of 30 characters at most, one clause per line).
Diagrams: scripts/make_sql_diagrams.py (section_7). Notes: scripts/make_sql_notes7.py reuses T7, ALT7, REM7 from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3), using the
same table_state idea as the page: a hidden SELECT after the learner's statements, compared with the same SELECT after the solution.
New tables: the shape of a table (names, types, NOT NULL, DEFAULT, primary key) is marked with
SELECT ... FROM pragma_table_info('table'), because the schema_has check only looks at names. Names are lower-cased and types
upper-cased in that query, so 'Title text' and 'title TEXT' mark the same.
Learners only ever DROP tables they made themselves; tasks that could drop a shop table also check games and customers."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql_section6 as s6   # noqa: E402
from make_sql_section6 import state, peek, need, one_col, GAMES, CUSTS   # noqa: E402
from make_sql_section1 import SC, DB, MAX, L, img, same, RUNS   # noqa: E402,F401


def shape(table, label, fail, extra=""):
    """The columns of a table: name, type, NOT NULL, DEFAULT, primary key (what pragma_table_info says)"""
    return peek(f"SELECT lower(name), upper(type), \"notnull\", dflt_value, pk FROM pragma_table_info('{table}'){extra} ORDER BY cid", label, fail)


def rows_of(table, label, fail):
    return state(table, label, fail)


def gone(table, label, fail):
    return peek(f"SELECT COUNT(*) FROM sqlite_master WHERE name = '{table}'", label, fail)


ALT7 = {
    "create": "CREATE TABLE anatomy. The statement CREATE TABLE pets (pet_id INTEGER, name TEXT, age INTEGER); makes a new table called pets. Inside the brackets each column has a name and a type: pet_id INTEGER, name TEXT and age INTEGER. The new table has the three column headings and 0 rows.",
    "types": "Four data types. INTEGER holds whole numbers, such as 2024 or 12. TEXT holds words and letters, such as 'Rex' or '0712345'. REAL holds numbers with a decimal point, such as 6.99. DATE holds a date, which SQLite keeps as text with the year first, such as '2026-12-21'.",
    "primary": "AUTOINCREMENT counts for you. Three rows are added with only a name: Rex, Mia and Sam. SQL gives them pet_id 1, 2 and 3. If row 3 is deleted and Zed is added, Zed gets pet_id 4, not 3, because AUTOINCREMENT never uses a number twice.",
    "notnull": "NOT NULL and DEFAULT. A table has a name column that is NOT NULL and a city column with DEFAULT 'Unknown'. An INSERT with only a city is refused, because name must have a value. An INSERT with only a name works, and city is filled in with Unknown.",
    "newrows": "A new table starts empty. Step 1: CREATE TABLE books makes a table with the columns book_id, title, author and pages, and 0 rows. Step 2: an INSERT adds the first row, so the table has 1 row. Step 3: a second INSERT adds another row, so it has 2 rows. SQL gave book_id 1 and 2.",
    "alter": "ADD COLUMN on a table that already has rows. The pets table has two rows, Rex and Mia, with the columns pet_id and name. ALTER TABLE pets ADD COLUMN colour TEXT; adds a third column. The two old rows get NULL, which means empty, in the new colour column.",
    "drop": "DROP TABLE removes a whole table. The scrap table has a note column and two rows. DROP TABLE scrap; deletes the table and its rows, and it disappears from the list of tables. There is no undo. The other tables, such as games and customers, are not touched.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T7 = {
    "CREATE TABLE": {"word": "CREATE TABLE", "say": "Makes a new, empty table.", "eg": "CREATE TABLE songs (...);", "mark": "CREATE TABLE songs (...);"},
    "Column definition": {"word": "Column definition", "say": "A column's name and its data type, written in the brackets.", "eg": "title TEXT", "mark": "title TEXT"},
    "Empty table": {"word": "Empty table", "say": "A table with its columns but no rows yet.", "eg": "0 rows", "mark": "0 rows"},
    "Data type": {"word": "Data type", "say": "The kind of facts a column holds.", "eg": "INTEGER", "mark": "INTEGER"},
    "INTEGER": {"word": "INTEGER", "say": "Whole numbers, such as a year or a score.", "eg": "year INTEGER", "mark": "year INTEGER"},
    "TEXT": {"word": "TEXT", "say": "Words and letters. Phone numbers go here too, so a 0 at the start is kept.", "eg": "title TEXT", "mark": "title TEXT"},
    "REAL": {"word": "REAL", "say": "Numbers with a decimal point, such as a price.", "eg": "price REAL", "mark": "price REAL"},
    "DATE": {"word": "DATE", "say": "For dates. SQLite keeps them as text, with the year first.", "eg": "'2026-12-21'", "mark": "'2026-12-21'"},
    "PRIMARY KEY": {"word": "PRIMARY KEY", "say": "The column that is different in every row.", "eg": "song_id INTEGER PRIMARY KEY", "mark": "song_id INTEGER PRIMARY KEY"},
    "AUTOINCREMENT": {"word": "AUTOINCREMENT", "say": "SQL gives each new row the next number and never uses a number twice.", "eg": "PRIMARY KEY AUTOINCREMENT", "mark": "PRIMARY KEY AUTOINCREMENT"},
    "NOT NULL": {"word": "NOT NULL", "say": "A rule: this column can never be empty.", "eg": "title TEXT NOT NULL", "mark": "title TEXT NOT NULL"},
    "DEFAULT": {"word": "DEFAULT", "say": "The value SQL uses when you leave the column out.", "eg": "rating REAL DEFAULT 3", "mark": "rating REAL DEFAULT 3"},
    "ALTER TABLE": {"word": "ALTER TABLE", "say": "Changes a table that already exists.", "eg": "ALTER TABLE songs", "mark": "ALTER TABLE songs"},
    "ADD COLUMN": {"word": "ADD COLUMN", "say": "Adds a column. Old rows get NULL there, or the DEFAULT.", "eg": "ADD COLUMN genre TEXT", "mark": "ADD COLUMN genre TEXT"},
    "DROP TABLE": {"word": "DROP TABLE", "say": "Deletes a whole table and all its rows. There is no undo.", "eg": "DROP TABLE scrap;", "mark": "DROP TABLE scrap;"},
    "IF EXISTS": {"word": "IF EXISTS", "say": "Stops an error when the table is already gone.", "eg": "DROP TABLE IF EXISTS scrap;", "mark": "DROP TABLE IF EXISTS scrap;"},
}

# Remember boxes, as approved by Mark (21 Dec 2026). Lesson 7 has none.
REM7 = {
    1: ["CREATE TABLE makes a new, empty table.",
        "Put each column's name and type in brackets, with commas between them.",
        "Use letters, numbers and _ in names. No spaces, and do not start with a number.",
        "A table name that is already used gives an error."],
    2: ["Pick the type that fits the facts: INTEGER, TEXT, REAL or DATE.",
        "Phone numbers and codes are TEXT, because an INTEGER drops a 0 at the start.",
        "Dates are written as year-month-day, like '2026-12-21'.",
        "SQLite lets a wrong type in, but other databases refuse it. Pick the right type anyway."],
    3: ["A PRIMARY KEY is different in every row.",
        "INTEGER PRIMARY KEY AUTOINCREMENT makes SQL count for you: 1, 2, 3.",
        "Leave the key out of your INSERT and SQL fills it in.",
        "AUTOINCREMENT never reuses a number, even after you delete a row."],
    4: ["NOT NULL means the column must always have a value.",
        "DEFAULT is the value SQL uses when you leave the column out.",
        "You can still give a column with a DEFAULT its own value.",
        "A NOT NULL column with no DEFAULT must be in every INSERT."],
    5: ["Name the columns in your INSERT, so the order cannot go wrong.",
        "Run SELECT * after an INSERT to check the table.",
        "A new table has 0 rows until you add some.",
        "Your table lives in this editor only. Reset database removes it."],
    6: ["ALTER TABLE ... ADD COLUMN adds a column to a table that already has rows.",
        "Old rows get NULL in the new column, or its DEFAULT.",
        "DROP TABLE deletes a table and all its rows. There is no undo.",
        "Only drop tables you made yourself."],
}

RESET = "Press <strong>Reset database</strong> before you run your fixed statement, because the table is already made."
PETS = ["CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,"]   # the key lines of the pets table
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "create-table", "title": "Making a Table with CREATE TABLE",
 "summary": "Make a brand new table of your own with CREATE TABLE, naming each column and choosing its type.",
 "steps": [
  {"type": "learn", "title": "Your own table",
   "html": "<p>So far the shop's tables were ready made. Now you will build your own.</p>"
           "<p><strong>CREATE TABLE</strong> makes a new table. Write the table's name after it, then put the columns in brackets.</p><!--term-->"
           "<p>Each column needs a <strong>column definition</strong>: its name, then its data type. Put a comma between the columns.</p><!--term-->"
           "<p>The new table is an <strong>empty table</strong>: it has its columns, but no rows yet.</p><!--term-->",
   "terms": [T7["CREATE TABLE"], T7["Column definition"], T7["Empty table"]],
   "image": img("sql-create-table", ALT7["create"]),
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER,", "  name TEXT,", "  age INTEGER", ");", "SELECT COUNT(*) AS pets", "FROM pets;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>The table pets is made. The count says 0, because the table is empty.</li><li>Look at the Tables panel: pets is in the list, with three columns.</li><li>Press Run again. You get an error, because pets already exists. Press <strong>Reset database</strong> to start again.</li></ul>",
   "cheat": [{"code": "CREATE TABLE pets (\n  pet_id INTEGER,\n  name TEXT\n);", "say": "Makes a new, empty table."}]},
  {"type": "quiz", "ask": "Which statement makes a new table called pets?",
   "options": ["CREATE TABLE pets (name TEXT);", "MAKE TABLE pets (name TEXT);", "INSERT TABLE pets (name TEXT);", "NEW pets TABLE (name TEXT);"], "answer": 0,
   "explain": "CREATE TABLE, then the table's name, then the columns in brackets."},
  {"type": "learn", "title": "Choosing names",
   "html": "<p>A name can use letters, numbers and the underscore <code>_</code>. It cannot have spaces, and it cannot start with a number.</p>"
           "<p>This statement has a space in the table name. SQL gets stuck.</p>",
   "code": L("CREATE TABLE my pets (", "  name TEXT", ");"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run. Read the yellow box.</li><li>Change <code>my pets</code> to <code>my_pets</code> and press Run again. The table is made.</li></ul>",
   "cheat": [{"code": "my_pets", "say": "Use _ in a name, never a space."}],
   "remember": REM7[1]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows does the new table have? Choose, then run it to check.",
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER,", "  name TEXT", ");", "SELECT COUNT(*) AS total", "FROM pets;"),
   "options": ["1", "0", "2", "It stops with an error"], "answer": 1,
   "explain": "A new table is empty. It has columns, but no rows until you add some."},
  {"type": "fill", "ask": "Complete the statement that makes a table of books.",
   "code": L("[[CREATE]] [[TABLE]] books (", "  title [[TEXT]],", "  pages [[INTEGER]]", ");"),
   "extra": ["MAKE", "SELECT", "FROM"],
   "explain": "CREATE TABLE and a name start the statement. Each column has a name and a type."},
  {"type": "code", "title": "Spot the bug: a missing comma",
   "html": "<p>This statement should make a books table with <strong>three</strong> columns. It runs with no error, but the table is wrong.</p><ul><li>Run it, then look at the Tables panel. How many columns does books have?</li><li>Find the missing comma and fix the bug. " + RESET + "</li></ul>",
   "starter": L("CREATE TABLE books (", "  title TEXT,", "  author TEXT", "  pages INTEGER", ");"),
   "hint": "Every column but the last one ends with a comma. A comma is missing after author TEXT.",
   "checks": [shape("books", "The books table has title, author and pages (TEXT, TEXT, INTEGER)", "Make books with three columns: title TEXT, author TEXT and pages INTEGER. Check each comma."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE books (", "  title TEXT,", "  author TEXT,", "  pages INTEGER", ");")},
  {"type": "code", "title": "Your turn: a table of books",
   "html": "<p>Make a table called <strong>books</strong> with three columns.</p><ul><li><strong>title</strong>, which holds text</li><li><strong>author</strong>, which holds text</li><li><strong>pages</strong>, which holds whole numbers</li></ul>",
   "starter": L("-- Make the books table"),
   "hint": "CREATE TABLE books, then the three columns in brackets: title TEXT, author TEXT, pages INTEGER. Commas between them, not after the last.",
   "checks": [shape("books", "The books table has title, author and pages (TEXT, TEXT, INTEGER)", "Make books with three columns: title TEXT, author TEXT and pages INTEGER."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE books (", "  title TEXT,", "  author TEXT,", "  pages INTEGER", ");")},
  {"type": "code", "title": "Your turn: a table of players",
   "html": "<p>Make a table called <strong>players</strong> with these columns, in this order.</p><ul><li><strong>name</strong>, text</li><li><strong>score</strong>, whole numbers</li><li><strong>level</strong>, whole numbers</li></ul>",
   "starter": L("-- Make the players table"),
   "hint": "CREATE TABLE players (name TEXT, score INTEGER, level INTEGER); Put each column on its own line.",
   "checks": [shape("players", "The players table has name, score and level (TEXT, INTEGER, INTEGER)", "Make players with name TEXT, score INTEGER and level INTEGER, in that order."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE players (", "  name TEXT,", "  score INTEGER,", "  level INTEGER", ");")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "choosing-data-types", "title": "Choosing Data Types",
 "summary": "Pick the right data type for each column: INTEGER, TEXT, REAL or DATE.",
 "steps": [
  {"type": "learn", "title": "Four data types",
   "html": "<p>Every column holds one kind of fact. The <strong>data type</strong> says which kind.</p><!--term-->"
           "<p><strong>INTEGER</strong> is for whole numbers, such as an age or a year.</p><!--term-->"
           "<p><strong>TEXT</strong> is for words and letters.</p><!--term-->"
           "<p><strong>REAL</strong> is for numbers with a decimal point, such as a weight or a price.</p><!--term-->",
   "terms": [T7["Data type"], T7["INTEGER"], T7["TEXT"], T7["REAL"]],
   "image": img("sql-column-types", ALT7["types"]),
   "code": L("CREATE TABLE puppies (", "  name TEXT,", "  age INTEGER,", "  weight REAL", ");", "INSERT INTO puppies", "VALUES ('Rex', 2, 12.5);", "SELECT * FROM puppies;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The name is text, the age is a whole number and the weight has a decimal point.</li></ul>",
   "cheat": [{"code": "name TEXT,\nage INTEGER,\nweight REAL", "say": "Words, whole numbers, decimals."}]},
  {"type": "quiz", "ask": "Which type fits a price such as 6.99?",
   "options": ["INTEGER", "REAL", "TEXT", "NAME"], "answer": 1,
   "explain": "A price has a decimal point, so REAL is the right type. INTEGER is only for whole numbers."},
  {"type": "learn", "title": "Dates and phone numbers",
   "html": "<p>A <strong>DATE</strong> column is for dates. SQLite keeps a date as text, with the year first: <code>'2026-12-21'</code>.</p><!--term-->"
           "<p>A phone number is not really a number. You never add two phone numbers. It can start with 0, and an INTEGER drops that 0. So phone numbers are TEXT.</p>",
   "terms": [T7["DATE"]],
   "code": L("CREATE TABLE phones (", "  as_number INTEGER,", "  as_text TEXT", ");", "INSERT INTO phones", "VALUES ('0712345',", "  '0712345');", "SELECT * FROM phones;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The INTEGER column lost the 0 at the start. The TEXT column kept it.</li></ul>",
   "cheat": [{"code": "phone TEXT,\njoined DATE", "say": "Phone numbers are TEXT. Dates are DATE."}]},
  {"type": "learn", "title": "SQLite is relaxed",
   "html": "<p>Some databases refuse the wrong kind of fact. SQLite is more relaxed: it lets the word 'lots' into an INTEGER column.</p>"
           "<p><code>typeof</code> shows the kind of fact that SQLite stored. Here it says <strong>text</strong>, even though the column is INTEGER.</p>"
           "<p>Do not rely on this. Pick the right type, so your tables also work in other databases.</p>",
   "code": L("CREATE TABLE scores (", "  points INTEGER", ");", "INSERT INTO scores", "VALUES ('lots');", "SELECT points,", "  typeof(points) AS kind", "FROM scores;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>There was no error, but 'lots' is not a number. It is a mistake you would have to find yourself.</li></ul>",
   "cheat": [{"code": "typeof(points)", "say": "Shows the kind of fact that was stored."}],
   "remember": REM7[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: what does the code column show? Choose, then run it to check.",
   "code": L("CREATE TABLE codes (", "  code INTEGER", ");", "INSERT INTO codes", "VALUES ('0042');", "SELECT code", "FROM codes;"),
   "options": ["0042", "42", "'0042'", "It stops with an error"], "answer": 1,
   "explain": "An INTEGER column keeps a whole number, so it drops the 0s at the start. A TEXT column would keep 0042."},
  {"type": "fill", "ask": "Choose the right type for each column.",
   "code": L("CREATE TABLE items (", "  name [[TEXT]],", "  price [[REAL]],", "  quantity [[INTEGER]]", ");"),
   "extra": ["NUMBER", "WORD", "DECIMAL"],
   "explain": "The name is words, so TEXT. A price has a decimal point, so REAL. A quantity is a whole number, so INTEGER."},
  {"type": "code", "title": "Spot the bug: the wrong type",
   "html": "<p>This contacts table stores phone numbers as INTEGER, so a number such as 0712345 loses its 0. It runs with no error.</p><ul><li>Change the type of the phone column to the right one.</li><li>" + RESET + "</li></ul>",
   "starter": L("CREATE TABLE contacts (", "  name TEXT,", "  phone INTEGER", ");"),
   "hint": "A phone number is a text. Change INTEGER to TEXT in the phone column.",
   "checks": [shape("contacts", "contacts has name TEXT and phone TEXT", "The phone column must be TEXT, so a 0 at the start is kept."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE contacts (", "  name TEXT,", "  phone TEXT", ");")},
  {"type": "code", "title": "Your turn: a table of products",
   "html": "<p>Make a table called <strong>products</strong>. Choose the right type for each column.</p><ul><li><strong>name</strong>, the words</li><li><strong>price</strong>, with a decimal point</li><li><strong>stock</strong>, a whole number</li><li><strong>added</strong>, a date</li></ul>",
   "starter": L("-- Make the products table"),
   "hint": "Types in order: name TEXT, price REAL, stock INTEGER, added DATE.",
   "checks": [shape("products", "products has name TEXT, price REAL, stock INTEGER and added DATE", "Use TEXT for name, REAL for price, INTEGER for stock and DATE for added."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE products (", "  name TEXT,", "  price REAL,", "  stock INTEGER,", "  added DATE", ");")},
  {"type": "code", "title": "Your turn: a table of members",
   "html": "<p>Make a table called <strong>members</strong> for a club.</p><ul><li><strong>name</strong>, the words</li><li><strong>phone</strong>, which can start with 0</li><li><strong>joined</strong>, a date</li><li><strong>fee</strong>, with a decimal point</li></ul>",
   "starter": L("-- Make the members table"),
   "hint": "Types in order: name TEXT, phone TEXT, joined DATE, fee REAL.",
   "checks": [shape("members", "members has name TEXT, phone TEXT, joined DATE and fee REAL", "Use TEXT for name and phone, DATE for joined and REAL for fee."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE members (", "  name TEXT,", "  phone TEXT,", "  joined DATE,", "  fee REAL", ");")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "primary-key-and-autoincrement", "title": "PRIMARY KEY and AUTOINCREMENT",
 "summary": "Give every row its own number with a primary key, and let SQL count for you with AUTOINCREMENT.",
 "steps": [
  {"type": "learn", "title": "A key for every row",
   "html": "<p>In Section 1 you met primary keys. A <strong>PRIMARY KEY</strong> is the column that is different in every row.</p><!--term-->"
           "<p>You make one by writing PRIMARY KEY after the column's type. SQL then refuses a key that is already used.</p>",
   "terms": [T7["PRIMARY KEY"]],
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY,", "  name TEXT", ");", "INSERT INTO pets", "VALUES (1, 'Rex');", "INSERT INTO pets", "VALUES (1, 'Mia');"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Rex gets pet_id 1. Mia cannot have 1 as well, so SQL stops with an error.</li></ul>",
   "cheat": [{"code": "pet_id INTEGER PRIMARY KEY", "say": "A key that is different in every row."}]},
  {"type": "quiz", "ask": "What does a PRIMARY KEY column do?",
   "options": ["It holds a different value in every row", "It holds the first row of the table", "It must always hold text", "It hides the table from other people"], "answer": 0,
   "explain": "The primary key tells the rows apart, so no two rows can have the same key."},
  {"type": "learn", "title": "Let SQL count for you",
   "html": "<p>Choosing a new number each time is tiring. <strong>AUTOINCREMENT</strong> makes SQL do it: each new row gets the next number.</p><!--term-->"
           "<p>It only works on a column that is <code>INTEGER PRIMARY KEY</code>. Then you can leave the key out of your INSERT.</p>",
   "terms": [T7["AUTOINCREMENT"]],
   "image": img("sql-primary-auto", ALT7["primary"]),
   "code": L(*PETS, "  name TEXT", ");", "INSERT INTO pets (name)", "VALUES ('Rex'), ('Mia'),", "  ('Sam');", "SELECT * FROM pets;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>You gave three names and no numbers. SQL gave the rows pet_id 1, 2 and 3.</li></ul>",
   "cheat": [{"code": "pet_id INTEGER PRIMARY KEY\n  AUTOINCREMENT,", "say": "SQL counts 1, 2, 3 for you."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: what pet_id does Zed get? Choose, then run it to check.",
   "code": L(*PETS, "  name TEXT", ");", "INSERT INTO pets (name)", "VALUES ('Rex'), ('Mia'),", "  ('Sam');", "DELETE FROM pets", "WHERE pet_id = 3;", "INSERT INTO pets (name)", "VALUES ('Zed');", "SELECT * FROM pets;"),
   "options": ["3", "1", "4", "2"], "answer": 2,
   "explain": "AUTOINCREMENT never uses a number twice. Sam had 3, so the next number is 4, even though Sam is gone.",
   "remember": REM7[3]},
  {"type": "learn", "title": "If you use MySQL",
   "html": "<p>Most databases do the same job with different words. In MySQL you would write:</p>"
           "<ul><li><code>AUTO_INCREMENT</code> with an underscore, after PRIMARY KEY</li><li><code>INT</code> instead of INTEGER</li><li><code>VARCHAR(50)</code> for short text (up to 50 letters) where SQLite uses TEXT</li><li>a real <code>DATE</code> type for dates</li></ul>"
           "<p>The ideas are the same. Only the spelling changes.</p>",
   "cheat": [{"code": "id INT AUTO_INCREMENT\n  PRIMARY KEY", "say": "How MySQL counts for you."}]},
  {"type": "fill", "ask": "Complete the key column so that SQL counts for you.",
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER [[PRIMARY]] [[KEY]]", "    [[AUTOINCREMENT]],", "  name TEXT", ");"),
   "extra": ["UNIQUE", "COUNT", "AUTO"],
   "explain": "PRIMARY KEY makes the column the key. AUTOINCREMENT makes SQL count."},
  {"type": "code", "title": "Spot the bug: INT is not INTEGER",
   "html": "<p>This statement should make a pets table whose key counts for you. It stops with an error. Press <strong>Run</strong> and read the yellow box.</p><ul><li>Fix the bug, and run it again.</li></ul>",
   "starter": L("CREATE TABLE pets (", "  pet_id INT PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");"),
   "hint": "AUTOINCREMENT only works on a column whose type is exactly INTEGER. Change INT to INTEGER.",
   "checks": [shape("pets", "pets has pet_id INTEGER (the key) and name TEXT", "The key column must be pet_id INTEGER PRIMARY KEY, then name TEXT."),
              peek("SELECT COUNT(*) FROM sqlite_master WHERE name = 'pets' AND sql LIKE '%AUTOINCREMENT%'", "The key uses AUTOINCREMENT", "Keep AUTOINCREMENT after PRIMARY KEY."), need("AUTOINCREMENT"), RUNS],
   "solution": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");")},
  {"type": "code", "title": "Your turn: a table of movies",
   "html": "<p>Make a table called <strong>movies</strong>. The key must count for you.</p><ul><li><strong>movie_id</strong>, an INTEGER primary key that uses AUTOINCREMENT</li><li><strong>title</strong>, text</li><li><strong>year</strong>, a whole number</li></ul>",
   "starter": L("-- Make the movies table"),
   "hint": "CREATE TABLE movies, then movie_id INTEGER PRIMARY KEY AUTOINCREMENT (over two lines), title TEXT, year INTEGER.",
   "checks": [shape("movies", "movies has movie_id (key), title TEXT and year INTEGER", "Make movie_id INTEGER PRIMARY KEY AUTOINCREMENT, then title TEXT and year INTEGER."),
              peek("SELECT COUNT(*) FROM sqlite_master WHERE name = 'movies' AND sql LIKE '%AUTOINCREMENT%'", "The key uses AUTOINCREMENT", "Add AUTOINCREMENT after PRIMARY KEY."), need("CREATE TABLE"), RUNS],
   "solution": L("CREATE TABLE movies (", "  movie_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT,", "  year INTEGER", ");")},
  {"type": "code", "title": "Your turn: let SQL number the rows",
   "html": "<p>The movies table is made for you. Add two movies <strong>without giving a movie_id</strong>.</p><ul><li><strong>Moon Pirates</strong>, 2021</li><li><strong>Cake Wars</strong>, 2019</li></ul><p>SQL should give them the numbers 1 and 2. Do not run the CREATE twice: press Reset database first if you need to.</p>",
   "starter": L("CREATE TABLE movies (", "  movie_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT,", "  year INTEGER", ");", "-- Add the two movies"),
   "hint": "INSERT INTO movies (title, year) VALUES ('Moon Pirates', 2021), ('Cake Wars', 2019);",
   "checks": [rows_of("movies", "The movies table has the two movies, numbered 1 and 2", "Add Moon Pirates (2021) and Cake Wars (2019), naming the columns title and year."), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE movies (", "  movie_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT,", "  year INTEGER", ");", "INSERT INTO movies", "  (title, year)", "VALUES ('Moon Pirates', 2021),", "  ('Cake Wars', 2019);")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "not-null-and-default", "title": "NOT NULL and DEFAULT",
 "summary": "Make a column that must always have a value with NOT NULL, and give a column a value of its own with DEFAULT.",
 "steps": [
  {"type": "learn", "title": "A column that must have a value",
   "html": "<p>Normally a column can be empty. Empty is <strong>NULL</strong>. Sometimes that is wrong: a member with no name is no use.</p>"
           "<p><strong>NOT NULL</strong> after a column's type is a rule: the column can never be empty.</p><!--term-->"
           "<p>This INSERT leaves out the name, so SQL refuses it.</p>",
   "terms": [T7["NOT NULL"]],
   "image": img("sql-not-null-default", ALT7["notnull"]),
   "code": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT", ");", "INSERT INTO members (city)", "VALUES ('Seaview');"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Read the yellow box. It names the column that has no value: <code>members.name</code>.</li></ul>",
   "cheat": [{"code": "name TEXT NOT NULL", "say": "This column can never be empty."}]},
  {"type": "quiz", "ask": "What happens when you INSERT a row but leave out a NOT NULL column that has no DEFAULT?",
   "options": ["SQL stops with an error", "SQL puts 0 in the column", "SQL adds the row and leaves it empty", "SQL deletes the table"], "answer": 0,
   "explain": "NOT NULL is a rule. SQL refuses a row that breaks it, and no row is added."},
  {"type": "learn", "title": "A value of its own",
   "html": "<p><strong>DEFAULT</strong> gives a column a value to use when you leave it out of the INSERT.</p><!--term-->"
           "<p>Here a member who gives no city gets the city Unknown.</p>",
   "terms": [T7["DEFAULT"]],
   "code": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT DEFAULT 'Unknown'", ");", "INSERT INTO members (name)", "VALUES ('Mia');", "SELECT * FROM members;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>You gave no city, so SQL used the DEFAULT: Unknown.</li></ul>",
   "cheat": [{"code": "city TEXT DEFAULT 'Unknown'", "say": "Used when the column is left out."}]},
  {"type": "learn", "title": "Giving your own value",
   "html": "<p>A DEFAULT is only used when you leave the column out. If you give a value, SQL uses yours.</p>"
           "<p>NOT NULL and DEFAULT can be on the same column. Put them one after the other.</p>",
   "code": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT DEFAULT 'Unknown'", ");", "INSERT INTO members (name)", "VALUES ('Mia');", "INSERT INTO members", "  (name, city)", "VALUES ('Sam', 'Seaview');", "SELECT * FROM members;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Mia gets the default city. Sam keeps the city he was given.</li></ul>",
   "cheat": [{"code": "name TEXT NOT NULL\n  DEFAULT 'No name'", "say": "Both rules on one column."}],
   "remember": REM7[4]},
  {"type": "quiz", "predict": True, "ask": "Predict: what rating does the new track get? Choose, then run it to check.",
   "code": L("CREATE TABLE tracks (", "  title TEXT NOT NULL,", "  rating REAL DEFAULT 3", ");", "INSERT INTO tracks (title)", "VALUES ('Moon Garden');", "SELECT * FROM tracks;"),
   "options": ["NULL", "0", "3", "It stops with an error"], "answer": 2,
   "explain": "The title was given, and the rating was left out, so SQL used the DEFAULT, 3."},
  {"type": "fill", "ask": "Complete the rules for the columns.",
   "code": L("CREATE TABLE members (", "  name TEXT [[NOT]] [[NULL]],", "  city TEXT [[DEFAULT]] 'Unknown'", ");"),
   "extra": ["VALUE", "EMPTY", "SET"],
   "explain": "NOT NULL means the name is needed. DEFAULT gives the city a value when it is left out."},
  {"type": "code", "title": "Spot the bug: the name is missing",
   "html": "<p>This statement should add a member called <strong>Mia</strong> from <strong>Seaview</strong>. It stops with an error. Press <strong>Run</strong> and read the yellow box.</p><ul><li>Fix the INSERT so that the row is added.</li></ul>",
   "starter": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT", ");", "INSERT INTO members (city)", "VALUES ('Seaview');"),
   "hint": "The name is NOT NULL, so it must be in the INSERT. Add name to the column list, and 'Mia' to VALUES.",
   "checks": [rows_of("members", "members has one row: Mia from Seaview", "Add Mia from Seaview, giving both columns."), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE members (", "  name TEXT NOT NULL,", "  city TEXT", ");", "INSERT INTO members", "  (name, city)", "VALUES ('Mia', 'Seaview');")},
  {"type": "code", "title": "Your turn: a homework table",
   "html": "<p>Make a table called <strong>homework</strong> with three columns.</p><ul><li><strong>subject</strong>, text that is NOT NULL</li><li><strong>due</strong>, a date</li><li><strong>done</strong>, a whole number that is 0 unless you say otherwise (DEFAULT 0)</li></ul>",
   "starter": L("-- Make the homework table"),
   "hint": "subject TEXT NOT NULL, due DATE, done INTEGER DEFAULT 0, in that order.",
   "checks": [shape("homework", "homework has subject (NOT NULL), due and done (DEFAULT 0)", "Make subject TEXT NOT NULL, due DATE and done INTEGER DEFAULT 0."), need("CREATE TABLE"), need("NOT NULL"), need("DEFAULT"), RUNS],
   "solution": L("CREATE TABLE homework (", "  subject TEXT NOT NULL,", "  due DATE,", "  done INTEGER DEFAULT 0", ");")},
  {"type": "code", "title": "Your turn: use the defaults",
   "html": "<p>The homework table is made for you. Add two rows.</p><ul><li><strong>Maths</strong>, due 2026-12-22. Leave out <code>done</code>.</li><li><strong>Art</strong>, due 2026-12-23, done <strong>1</strong>.</li></ul>",
   "starter": L("CREATE TABLE homework (", "  subject TEXT NOT NULL,", "  due DATE,", "  done INTEGER DEFAULT 0", ");", "-- Add the two rows"),
   "hint": "Two INSERT statements, or one INSERT with two brackets. For Maths, name only subject and due.",
   "checks": [rows_of("homework", "homework has Maths (done 0) and Art (done 1)", "Add Maths with no done value, and Art with done 1."), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE homework (", "  subject TEXT NOT NULL,", "  due DATE,", "  done INTEGER DEFAULT 0", ");", "INSERT INTO homework", "  (subject, due)", "VALUES ('Maths',", "  '2026-12-22');", "INSERT INTO homework", "  (subject, due, done)", "VALUES ('Art',", "  '2026-12-23', 1);")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "adding-rows-to-your-table", "title": "Adding Rows to Your New Table",
 "summary": "Fill the table you made with INSERT, check it with SELECT, and use UPDATE and DELETE on it too.",
 "steps": [
  {"type": "learn", "title": "From empty to full",
   "html": "<p>A new table is empty. You fill it with the INSERT you learned in Section 6.</p>"
           "<p>Name the columns, leave out the key, and let SQL count. Then check the table with a SELECT.</p>",
   "image": img("sql-new-rows", ALT7["newrows"]),
   "code": L("CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  author TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, author, pages)", "VALUES ('Moon Pirates',", "  'Ada Kay', 240);", "SELECT * FROM books;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The table books now has one row, and book_id is 1.</li></ul>",
   "cheat": [{"code": "INSERT INTO books\n  (title, author, pages)\nVALUES ('Moon Pirates',\n  'Ada Kay', 240);", "say": "Names the columns, leaves out the key."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows does books have after this? Choose, then run it to check.",
   "code": L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "VALUES ('Moon Pirates', 240),", "  ('Cake Wars', 180),", "  ('Blue Cat', 96);", "SELECT COUNT(*) AS total", "FROM books;"),
   "options": ["1", "2", "3", "0"], "answer": 2,
   "explain": "One INSERT with three brackets adds three rows."},
  {"type": "learn", "title": "Everything from Section 6 works",
   "html": "<p>Your table is a real table. UPDATE and DELETE work on it, with WHERE, just as they did on the shop.</p>"
           "<p>Here the pages of book 2 change, and book 3 is removed.</p>",
   "code": L("CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES ('Moon Pirates', 240),", "  ('Cake Wars', 180),", "  ('Blue Cat', 96);", "UPDATE books", "SET pages = 200", "WHERE book_id = 2;", "DELETE FROM books", "WHERE book_id = 3;", "SELECT * FROM books;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Two rows are left. Cake Wars now has 200 pages.</li></ul>",
   "cheat": [{"code": "UPDATE books\nSET pages = 200\nWHERE book_id = 2;", "say": "Changes a row of your own table."}],
   "remember": REM7[5]},
  {"type": "fill", "ask": "Complete the statement that adds a book.",
   "code": L("INSERT INTO books", "  ([[title]], author)", "[[VALUES]] ('Blue Cat',", "  'Ada Kay');"),
   "extra": ["SET", "TABLE", "pages"],
   "explain": "Name the columns in brackets, then VALUES gives the facts in the same order."},
  {"type": "code", "title": "Spot the bug: values in the wrong order",
   "html": "<p>This statement should add a book called <strong>Moon Pirates</strong> with <strong>240</strong> pages. It runs with no error, but the facts are in the wrong places.</p><ul><li>Run it and look at the row. SQLite let a number in the title and a word in pages.</li><li>Fix the order. Press Reset database before you run your fix.</li></ul>",
   "starter": L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES (240, 'Moon Pirates');"),
   "hint": "The values must follow the order of the column list: the title first, then the pages.",
   "checks": [rows_of("books", "books has one row: Moon Pirates, 240", "The title is 'Moon Pirates' and the pages are 240. Check the order of the values."), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE books (", "  title TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, pages)", "VALUES ('Moon Pirates', 240);")},
  {"type": "code", "title": "Your turn: fill the books table",
   "html": "<p>The books table is made for you. Add these three books. Name the columns and leave out the book_id.</p><ul><li><strong>Moon Pirates</strong> by Ada Kay, 240 pages</li><li><strong>Cake Wars</strong> by Max Rowe, 180 pages</li><li><strong>Blue Cat</strong> by Ada Kay, 96 pages</li></ul>",
   "starter": L("CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  author TEXT,", "  pages INTEGER", ");", "-- Add the three books"),
   "hint": "INSERT INTO books (title, author, pages) VALUES (...), (...), (...); with a comma between the brackets.",
   "checks": [rows_of("books", "books has the three books, numbered 1 to 3", "Add all three books, with the title, author and pages of each."), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  author TEXT,", "  pages INTEGER", ");", "INSERT INTO books", "  (title, author, pages)", "VALUES ('Moon Pirates',", "  'Ada Kay', 240),", "  ('Cake Wars',", "  'Max Rowe', 180),", "  ('Blue Cat',", "  'Ada Kay', 96);")},
  {"type": "code", "title": "Your turn: a fruit table, start to end",
   "html": "<p>Do the whole job. Make a table called <strong>fruit</strong>, add three rows, and show them.</p><ul><li><strong>fruit_id</strong>: INTEGER PRIMARY KEY AUTOINCREMENT</li><li><strong>name</strong>: TEXT NOT NULL</li><li><strong>colour</strong>: TEXT</li><li>Rows: <strong>apple</strong> red, <strong>lemon</strong> yellow, <strong>plum</strong> purple</li></ul>",
   "starter": L("-- Make the fruit table", "-- Add the three fruits", "-- Show the table"),
   "hint": "CREATE TABLE first, then one INSERT INTO fruit (name, colour) with three brackets, then SELECT * FROM fruit;",
   "checks": [shape("fruit", "fruit has fruit_id (key), name (NOT NULL) and colour", "Make fruit_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL and colour TEXT."),
              rows_of("fruit", "fruit has apple, lemon and plum, numbered 1 to 3", "Add apple red, lemon yellow and plum purple."),
              same("The last statement shows the table (3 rows)", "End with SELECT * FROM fruit; It should show 3 rows."), need("CREATE TABLE"), need("INSERT INTO"), RUNS],
   "solution": L("CREATE TABLE fruit (", "  fruit_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT NOT NULL,", "  colour TEXT", ");", "INSERT INTO fruit", "  (name, colour)", "VALUES ('apple', 'red'),", "  ('lemon', 'yellow'),", "  ('plum', 'purple');", "SELECT * FROM fruit;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "alter-and-drop-table", "title": "ALTER TABLE and DROP TABLE",
 "summary": "Add a column to a table that already has rows, and delete a whole table you no longer need.",
 "steps": [
  {"type": "learn", "title": "Adding a column later",
   "html": "<p>What if you forget a column? You do not have to start again. <strong>ALTER TABLE</strong> changes a table that already exists.</p><!--term-->"
           "<p><strong>ADD COLUMN</strong> adds a new column on the right, with its name and type.</p><!--term-->"
           "<p>The rows that are already there have nothing for the new column, so they get NULL, which means empty.</p>",
   "terms": [T7["ALTER TABLE"], T7["ADD COLUMN"]],
   "image": img("sql-alter-add", ALT7["alter"]),
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");", "INSERT INTO pets (name)", "VALUES ('Rex'), ('Mia');", "ALTER TABLE pets", "ADD COLUMN colour TEXT;", "SELECT * FROM pets;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The table has a new column, colour. Rex and Mia have NULL in it.</li></ul>",
   "cheat": [{"code": "ALTER TABLE pets\nADD COLUMN colour TEXT;", "say": "Adds a column to a table that has rows."}]},
  {"type": "learn", "title": "A starting value for old rows",
   "html": "<p>Add a DEFAULT, and the old rows get that value instead of NULL.</p>"
           "<p>A column that is NOT NULL needs a DEFAULT when you add it. The old rows have to hold something.</p>",
   "code": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT", ");", "INSERT INTO pets (name)", "VALUES ('Rex'), ('Mia');", "ALTER TABLE pets", "ADD COLUMN colour TEXT", "  DEFAULT 'brown';", "SELECT * FROM pets;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Rex and Mia are both brown now.</li></ul>",
   "cheat": [{"code": "ADD COLUMN colour TEXT\n  DEFAULT 'brown';", "say": "Old rows get brown."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: what does the age column hold for Rex? Choose, then run it to check.",
   "code": L("CREATE TABLE pets (", "  name TEXT", ");", "INSERT INTO pets", "VALUES ('Rex');", "ALTER TABLE pets", "ADD COLUMN age INTEGER;", "SELECT * FROM pets;"),
   "options": ["0", "NULL", "1", "It stops with an error"], "answer": 1,
   "explain": "Rex was there before the column. With no DEFAULT, his age is NULL, which means empty."},
  {"type": "learn", "title": "Deleting a whole table",
   "html": "<p><strong>DROP TABLE</strong> deletes a whole table, with all its rows.</p><!--term-->"
           "<p>There is <strong>no undo</strong>. Only drop tables that you made yourself.</p>"
           "<p>If the table is already gone, DROP TABLE gives an error. Write <strong>IF EXISTS</strong> to skip the error.</p><!--term-->",
   "terms": [T7["DROP TABLE"], T7["IF EXISTS"]],
   "image": img("sql-drop-table", ALT7["drop"]),
   "code": L("CREATE TABLE scrap (", "  note TEXT", ");", "DROP TABLE scrap;", "DROP TABLE IF EXISTS scrap;", "SELECT COUNT(*) AS games", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>scrap is made and then dropped. The second DROP finds no table, but IF EXISTS stops an error.</li><li>The games table is not touched.</li></ul>",
   "cheat": [{"code": "DROP TABLE IF EXISTS scrap;", "say": "Deletes the table, with no error if it is gone."}],
   "remember": REM7[6]},
  {"type": "fill", "ask": "Complete the statement that adds a column.",
   "code": L("[[ALTER]] [[TABLE]] pets", "[[ADD]] [[COLUMN]] age INTEGER;"),
   "extra": ["CREATE", "INSERT", "UPDATE"],
   "explain": "ALTER TABLE names the table. ADD COLUMN gives the new column's name and type."},
  {"type": "code", "title": "Spot the bug: old rows with no value",
   "html": "<p>This statement should add an <strong>age</strong> column that is NOT NULL. It stops with an error. Press <strong>Run</strong> and read the yellow box.</p><ul><li>The old rows have to hold something. Fix the bug so that they get <strong>0</strong>.</li></ul>",
   "starter": L("CREATE TABLE pets (", "  name TEXT NOT NULL", ");", "INSERT INTO pets", "VALUES ('Rex');", "ALTER TABLE pets", "ADD COLUMN age INTEGER", "  NOT NULL;"),
   "hint": "Add DEFAULT 0 after NOT NULL.",
   "checks": [shape("pets", "pets has name (NOT NULL) and age (NOT NULL, DEFAULT 0)", "The age column must be INTEGER NOT NULL DEFAULT 0."), rows_of("pets", "Rex has age 0", "Rex must get the default age, 0."), need("DEFAULT"), RUNS],
   "solution": L("CREATE TABLE pets (", "  name TEXT NOT NULL", ");", "INSERT INTO pets", "VALUES ('Rex');", "ALTER TABLE pets", "ADD COLUMN age INTEGER", "  NOT NULL DEFAULT 0;")},
  {"type": "code", "title": "Your turn: add a column",
   "html": "<p>The movies table is made for you, with two movies. Add a column called <strong>seen</strong>. It holds whole numbers, and old rows start at <strong>0</strong>.</p>",
   "starter": L("CREATE TABLE movies (", "  movie_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT", ");", "INSERT INTO movies (title)", "VALUES ('Moon Pirates'),", "  ('Cake Wars');", "-- Add the seen column"),
   "hint": "ALTER TABLE movies, then ADD COLUMN seen INTEGER DEFAULT 0;",
   "checks": [shape("movies", "movies has movie_id, title and seen (INTEGER, DEFAULT 0)", "Add seen as INTEGER DEFAULT 0."), rows_of("movies", "Both movies have seen = 0", "The old rows should get 0 in seen."), need("ALTER TABLE"), need("ADD COLUMN"), RUNS],
   "solution": L("CREATE TABLE movies (", "  movie_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT", ");", "INSERT INTO movies (title)", "VALUES ('Moon Pirates'),", "  ('Cake Wars');", "ALTER TABLE movies", "ADD COLUMN seen INTEGER", "  DEFAULT 0;")},
  {"type": "code", "title": "Your turn: tidy up",
   "html": "<p>The scrap table is made for you. Delete it. Then use <strong>IF EXISTS</strong> to delete a table called <strong>ghost</strong>, which was never made, without an error.</p><ul><li>Only drop these two tables. Never drop games or customers.</li></ul>",
   "starter": L("CREATE TABLE scrap (", "  note TEXT", ");", "-- Delete scrap", "-- Delete ghost, if it exists"),
   "hint": "DROP TABLE scrap; and then DROP TABLE IF EXISTS ghost;",
   "checks": [gone("scrap", "The scrap table is gone", "Delete scrap with DROP TABLE scrap;"), GAMES, CUSTS, need("DROP TABLE", 2), need("IF EXISTS"), RUNS],
   "solution": L("CREATE TABLE scrap (", "  note TEXT", ");", "DROP TABLE scrap;", "DROP TABLE IF EXISTS ghost;")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "section-7-quiz-and-project", "title": "Quiz and Project: My Music Collection",
 "summary": "Test what you know about making tables, then build a table for your own music collection.",
 "steps": [
  {"type": "learn", "title": "Section 7 review",
   "html": "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer seven quiz questions.</li><li>Complete two statements by filling in the gaps.</li><li>Do the section project: build a music collection.</li></ol><p>Look at the picture to remember how a new table fills up.</p>",
   "image": img("sql-new-rows", ALT7["newrows"])},
  {"type": "quiz", "ask": "Which statement makes a new table?",
   "options": ["CREATE TABLE", "INSERT INTO", "ALTER TABLE", "DROP TABLE"], "answer": 0,
   "explain": "CREATE TABLE makes a table. INSERT INTO adds rows, ALTER TABLE changes a table and DROP TABLE deletes one."},
  {"type": "quiz", "ask": "Which data type is best for a phone number such as 0712345?",
   "options": ["INTEGER", "REAL", "TEXT", "DATE"], "answer": 2,
   "explain": "A phone number can start with 0, and an INTEGER drops it. TEXT keeps it."},
  {"type": "quiz", "ask": "Which column definition makes a key that counts for you?",
   "options": ["id INT PRIMARY KEY AUTOINCREMENT", "id INTEGER PRIMARY KEY AUTOINCREMENT", "id TEXT AUTOINCREMENT", "id INTEGER AUTOINCREMENT ONLY"], "answer": 1,
   "explain": "AUTOINCREMENT only works on a column that is INTEGER PRIMARY KEY. INT is not the same as INTEGER."},
  {"type": "quiz", "ask": "What does NOT NULL mean for a column?",
   "options": ["It must always have a value", "It can only hold numbers", "It cannot be changed", "It is the primary key"], "answer": 0,
   "explain": "NOT NULL is a rule: a row with that column empty is refused."},
  {"type": "quiz", "ask": "What does DEFAULT do?",
   "options": ["Gives a value for when the column is left out of the INSERT", "Gives a value that replaces whatever you type in the INSERT", "Makes sure that no two rows have the same value in that column", "Stops a row being added when the column is left out of INSERT"], "answer": 0,
   "explain": "DEFAULT is the starting value. It is used when you do not give the column a value."},
  {"type": "quiz", "ask": "True or false? After ADD COLUMN, the rows that were already there get NULL in the new column, unless the column has a DEFAULT.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The old rows were made before the column, so they hold nothing there. A DEFAULT gives them a starting value."},
  {"type": "quiz", "ask": "True or false? SQL has an undo button that brings back a table you dropped.",
   "options": ["True", "False"], "answer": 1,
   "explain": "DROP TABLE has no undo. In this course the Reset database button puts the shop back, but a real database has no such button."},
  {"type": "fill", "ask": "Complete the statement that makes a table.",
   "code": L("[[CREATE]] TABLE songs (", "  title [[TEXT]] NOT NULL,", "  year [[INTEGER]]", ");"),
   "extra": ["MAKE", "REAL", "DATE"],
   "explain": "CREATE TABLE starts it. A title is words, so TEXT, and a year is a whole number, so INTEGER."},
  {"type": "fill", "ask": "Complete the statement that adds a column.",
   "code": L("[[ALTER]] TABLE songs", "[[ADD]] COLUMN genre [[TEXT]];"),
   "extra": ["INSERT", "SET", "INTEGER"],
   "explain": "ALTER TABLE names the table, ADD COLUMN gives the new column a name and a type."},
  {"type": "code", "title": "Project: My music collection", "project": True,
   "html": "<p>Build a table for your music collection. Do these seven jobs, one after the other, and put a comment above each.</p><ol>"
           "<li><strong>Make the table.</strong> Call it <strong>songs</strong>, with <strong>song_id</strong> (INTEGER PRIMARY KEY AUTOINCREMENT), <strong>title</strong> (TEXT NOT NULL), <strong>artist</strong> (TEXT), <strong>year</strong> (INTEGER) and <strong>rating</strong> (REAL DEFAULT 3).</li>"
           "<li><strong>Add three songs.</strong> Moon Garden, Lena Fox, 2021, rating 5. Blue Cat, Ada Kay, 2019, rating 4.5. Night Bus, Max Rowe, 2023, rating 4.</li>"
           "<li><strong>Add a song with no rating.</strong> Quiet Rain, Ada Kay, 2020. Leave out the rating, so it gets the default.</li>"
           "<li><strong>Add a column.</strong> Call it <strong>genre</strong>, TEXT, with the DEFAULT <strong>'Pop'</strong>.</li>"
           "<li><strong>Change one song.</strong> Set the genre of song 2 to 'Rock'.</li>"
           "<li><strong>Tidy up.</strong> Make a table called <strong>scrap</strong> with one column, <strong>note</strong> TEXT, then drop it.</li>"
           "<li><strong>Check.</strong> Make it your last statement: count the songs, with a column called <strong>songs</strong>.</li></ol>"
           "<p>Press Reset database before you start, if you ran any of these already.</p>",
   "starter": L("-- 1: make the table", "-- 2: add three songs", "-- 3: a song with no rating", "-- 4: add a column", "-- 5: change one song", "-- 6: tidy up", "-- 7: check"),
   "hint": "CREATE TABLE once for songs and once for scrap, INSERT INTO twice, ALTER TABLE ... ADD COLUMN once, UPDATE once, DROP TABLE once. For job 7: SELECT COUNT(*) AS songs FROM songs;",
   "checks": [shape("songs", "Job 1: songs has song_id (key), title (NOT NULL), artist, year and rating (DEFAULT 3)", "Make songs with song_id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, artist TEXT, year INTEGER and rating REAL DEFAULT 3.", " WHERE name <> 'genre'"),
              peek("SELECT title, artist, year, rating FROM songs ORDER BY song_id", "Jobs 2 and 3: four songs, and Quiet Rain has rating 3", "Add Moon Garden, Blue Cat and Night Bus with their ratings, then Quiet Rain with no rating (it gets 3)."),
              shape("songs", "Job 4: songs has a genre column (TEXT, DEFAULT 'Pop')", "Add genre with ALTER TABLE songs ADD COLUMN genre TEXT DEFAULT 'Pop';", " WHERE name = 'genre'"),
              peek("SELECT song_id, genre FROM songs ORDER BY song_id", "Job 5: song 2 is Rock, the others are Pop", "Set the genre of song 2 to 'Rock' with WHERE song_id = 2."),
              gone("scrap", "Job 6: the scrap table is gone", "Make scrap, then drop it with DROP TABLE scrap;"),
              GAMES, CUSTS,
              one_col("songs"), same("Job 7: the last statement counts the songs (4)", "End with SELECT COUNT(*) AS songs FROM songs; The answer is 4."),
              need("CREATE TABLE", 2), need("INSERT INTO", 2), need("ADD COLUMN"), need("UPDATE"), need("DROP TABLE"), RUNS],
   "solution": L("-- 1: make the table", "CREATE TABLE songs (", "  song_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  artist TEXT,", "  year INTEGER,", "  rating REAL DEFAULT 3", ");",
                 "-- 2: add three songs", "INSERT INTO songs", "  (title, artist,", "  year, rating)", "VALUES ('Moon Garden',", "  'Lena Fox', 2021, 5),", "  ('Blue Cat',", "  'Ada Kay', 2019, 4.5),", "  ('Night Bus',", "  'Max Rowe', 2023, 4);",
                 "-- 3: a song with no rating", "INSERT INTO songs", "  (title, artist, year)", "VALUES ('Quiet Rain',", "  'Ada Kay', 2020);",
                 "-- 4: add a column", "ALTER TABLE songs", "ADD COLUMN genre TEXT", "  DEFAULT 'Pop';",
                 "-- 5: change one song", "UPDATE songs", "SET genre = 'Rock'", "WHERE song_id = 2;",
                 "-- 6: tidy up", "CREATE TABLE scrap (", "  note TEXT", ");", "DROP TABLE scrap;",
                 "-- 7: check", "SELECT COUNT(*) AS songs", "FROM songs;")},
 ]})


def check_facts():
    """Facts the text states, checked against the real data and the real SQLite (every number in the lessons is one of these)"""
    db = sqlite3.connect(":memory:")
    sqlite3.connect(DB).backup(db)
    q = lambda s: db.execute(s).fetchall()   # noqa: E731
    bad = 0

    def want(sql, exp):
        nonlocal bad
        try:
            got = q(sql)
        except sqlite3.Error as e:
            got = str(e)
        if got != exp:
            bad += 1
            print("FACT", sql, got, "expected", exp)

    want("SELECT COUNT(*) FROM games", [(40,)])
    want("SELECT COUNT(*) FROM sqlite_master WHERE name IN ('pets', 'books', 'songs', 'movies', 'members', 'scrap', 'fruit', 'homework', 'players', 'products', 'contacts')", [(0,)])
    # Section 7 behaviour, each on its own scratch copy
    def scratch(setup, sql, exp, err=None):
        nonlocal bad
        d = sqlite3.connect(":memory:")
        try:
            d.executescript(setup)
            got = d.execute(sql).fetchall()
            if err:
                bad += 1; print("FACT expected an error", err, sql)
            elif got != exp:
                bad += 1; print("FACT", sql, got, "expected", exp)
        except sqlite3.Error as e:
            if err is None:
                bad += 1; print("FACT unexpected error", e, sql)
            elif err not in str(e):
                bad += 1; print("FACT wrong error", e, "expected", err)
    scratch("CREATE TABLE c (code INTEGER); INSERT INTO c VALUES ('0042');", "SELECT code FROM c", [(42,)])
    scratch("CREATE TABLE s (points INTEGER); INSERT INTO s VALUES ('lots');", "SELECT typeof(points) FROM s", [("text",)])
    scratch("CREATE TABLE ph (a INTEGER, b TEXT); INSERT INTO ph VALUES ('0712345', '0712345');", "SELECT a, b FROM ph", [(712345, "0712345")])
    scratch("CREATE TABLE p (id INTEGER PRIMARY KEY AUTOINCREMENT, n TEXT); INSERT INTO p (n) VALUES ('a'),('b'),('c'); DELETE FROM p WHERE id = 3; INSERT INTO p (n) VALUES ('Zed');", "SELECT id FROM p WHERE n = 'Zed'", [(4,)])
    scratch("CREATE TABLE p (id INT PRIMARY KEY AUTOINCREMENT, n TEXT);", "SELECT 1", [], err="AUTOINCREMENT is only allowed on an INTEGER PRIMARY KEY")
    scratch("CREATE TABLE p (id INTEGER PRIMARY KEY, n TEXT); INSERT INTO p VALUES (1, 'a'); INSERT INTO p VALUES (1, 'b');", "SELECT 1", [], err="UNIQUE constraint failed")
    scratch("CREATE TABLE m (name TEXT NOT NULL, city TEXT); INSERT INTO m (city) VALUES ('x');", "SELECT 1", [], err="NOT NULL constraint failed: m.name")
    scratch("CREATE TABLE m (name TEXT NOT NULL, city TEXT DEFAULT 'Unknown'); INSERT INTO m (name) VALUES ('Mia');", "SELECT city FROM m", [("Unknown",)])
    scratch("CREATE TABLE t (title TEXT NOT NULL, rating REAL DEFAULT 3); INSERT INTO t (title) VALUES ('x');", "SELECT rating FROM t", [(3.0,)])
    scratch("CREATE TABLE a (n TEXT); INSERT INTO a VALUES ('Rex'); ALTER TABLE a ADD COLUMN age INTEGER;", "SELECT age FROM a", [(None,)])
    scratch("CREATE TABLE a (n TEXT); INSERT INTO a VALUES ('Rex'); ALTER TABLE a ADD COLUMN c TEXT DEFAULT 'brown';", "SELECT c FROM a", [("brown",)])
    scratch("CREATE TABLE a (n TEXT); INSERT INTO a VALUES ('Rex'); ALTER TABLE a ADD COLUMN age INTEGER NOT NULL;", "SELECT 1", [], err="Cannot add a NOT NULL column with default value NULL")
    scratch("CREATE TABLE a (n TEXT); DROP TABLE a; DROP TABLE a;", "SELECT 1", [], err="no such table")
    scratch("DROP TABLE IF EXISTS ghost;", "SELECT 1", [(1,)])
    scratch("CREATE TABLE my pets (name TEXT);", "SELECT 1", [], err="syntax error")
    scratch("CREATE TABLE b (title TEXT, author TEXT pages INTEGER);", "SELECT count(*) FROM pragma_table_info('b')", [(2,)])
    scratch("CREATE TABLE b (title TEXT, pages INTEGER); INSERT INTO b (title, pages) VALUES (240, 'Moon Pirates');", "SELECT typeof(title), typeof(pages) FROM b", [("text", "text")])
    scratch("CREATE TABLE x (d DATE); INSERT INTO x VALUES ('2026-12-21');", "SELECT typeof(d) FROM x", [("text",)])
    print("facts checked: 20, problems:", bad)
    return bad


def test():
    """Every starter fails and every solution passes (the page's marking, with Python's sqlite3). Reuses the Section 6 harness."""
    s6.lessons = lessons
    return s6.test()


if __name__ == "__main__":
    for les in lessons:   # keep code lines short (phone width); count key word markers against cards
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st.get("terms") and st["html"].count("<!--term-->") != len(st["terms"]):
                print("TERMS", les["id"], st.get("title"), st["html"].count("<!--term-->"), len(st["terms"]))
    if "--test" in sys.argv:
        sys.exit(1 if (test() + check_facts()) else 0)
    json.dump({"lessons": lessons}, open(SC / "section-7.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-7.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
