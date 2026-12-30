"""Builds content/sql-course/section-1.json (SQL Basic, Section 1 Meet Databases). Run: python3 scripts/make_sql_section1.py
Diagrams come from scripts/make_sql_diagrams.py (section_1). Notes: scripts/make_sql_notes1.py reuses T, ALT, REM and the helpers here.

Every query runs on a copy of files/sql-course/shop-small.db (scripts/make_shop_db.py). Code lines stay at about 30 characters
(phone width): one clause per line, SQL keywords in capitals. Checks (js/sql-run.js mark): result_equals, columns_are, row_count,
uses, runs, table_state, schema_has. Submit runs the learner's query and the step's "solution" on fresh copies and compares them.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SC = ROOT / "content" / "sql-course"
DB = ROOT / "files" / "sql-course" / "shop-small.db"
MAX = 30   # longest code line, in characters


def img(name, alt):
    return {"src": f"sql-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


# ---------- checks ----------
RUNS = {"type": "runs", "label": "Runs with no error", "fail": "Your query stopped with an error. Read the yellow box under your code to fix it."}


def same(label, fail, order=False):
    """result_equals: the last result table has the same rows as the solution's"""
    c = {"type": "result_equals", "label": label, "fail": fail}
    if order:
        c["order"] = True
    return c


def uses(word, label, fail, n=1, any_of=None):
    c = {"type": "uses", "label": label, "fail": fail, "min": n}
    if any_of:
        c["any"] = any_of
    else:
        c["word"] = word
    return c


def rows(n, label, fail):
    return {"type": "row_count", "is": n, "label": label, "fail": fail}


def whole(table, n):
    """The checks for "show every row of a table": same rows as the solution, uses FROM table"""
    return [same(f"Shows every row of the {table} table ({n} rows)", f"Show the whole {table} table with <code>SELECT * FROM {table};</code>."),
            uses(f"FROM {table}", f"Uses FROM {table}", f"Your query must look in the {table} table: <code>FROM {table}</code>."), RUNS]


ALT = {
    "tables": "Spreadsheet or database? A spreadsheet is one sheet of boxes that you scroll through and look at. A database holds tables: games with 40 rows, customers with 25, orders with 60 and order_items with 150. You ask, and it finds. A database keeps data in tables and can search millions of rows in a moment.",
    "parts": "The parts of the games table, with columns game_id, title, genre and price. The price column is one kind of fact. The row for Drum Planet is a row, or record: everything about one game. The box holding 19.99, the price of Space Racer, is a field: one fact.",
    "types": "Every column has a data type. TEXT holds letters and words, such as 'Space Racer'. INTEGER holds whole numbers, such as 12. REAL holds decimal numbers, such as 19.99. A date is stored as text, year-month-day, such as '2024-03-15'. Text and dates go in single quotes; numbers do not.",
    "key": "A primary key is never repeated. In the games table, game_id goes 1, 2, 3, 4 and is never the same twice, so it is the primary key. The genre Racing appears twice, so genre is not a key. The key finds exactly one row: game 3 is always Frost Dash.",
    "editor": "The SQL editor. 1: type your query in the dark box, such as SELECT * FROM games;. 2: press the orange Run button. Reset database puts the data back. 3: the Tables panel shows each table, its number of rows and its columns. 4: the result table shows the rows found, with a line such as 40 rows in 0.01 s.",
    "query": "The parts of the query SELECT * FROM games;. SELECT means show, the star means every column, FROM means look in, games is the table, and the semicolon is the end. The result is a table with every row of games: 40 rows.",
    "error": "Reading an error message. The query SELECT * on line 1 and FROM game; on line 2 gives the help: Line 2: There is no table called game. Did you mean games? The steps: 1 read the line number, 2 read what is wrong, 3 fix that line, 4 run again. Most errors are spelling mistakes in a name.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T = {
    "Data": {"word": "Data", "say": "Facts and figures, such as names, prices and dates.", "eg": "Space Racer, 19.99", "mark": "19.99"},
    "Database": {"word": "Database", "say": "An organised store of data that a computer can search quickly.", "eg": "shop.db", "mark": "shop.db"},
    "Table": {"word": "Table", "say": "Data in rows and columns, all about one kind of thing.", "eg": "games", "mark": "games"},
    "Row": {"word": "Row", "say": "One line across a table: everything about one thing.", "eg": "1 | Space Racer | 19.99", "mark": "1 | Space Racer | 19.99"},
    "Column": {"word": "Column", "say": "One line down a table: the same kind of fact for every row.", "eg": "price", "mark": "price"},
    "Field": {"word": "Field", "say": "One box in a table: one fact about one thing.", "eg": "19.99", "mark": "19.99"},
    "Record": {"word": "Record", "say": "All the fields in one row. Another name for a row.", "eg": "1 | Space Racer | 19.99", "mark": "1 | Space Racer | 19.99"},
    "Data type": {"word": "Data type", "say": "The kind of data a column holds, such as text or a number.", "eg": "price REAL", "mark": "REAL"},
    "Text": {"word": "Text", "say": "Letters, words or a mix, like a name or an email.", "eg": "'Space Racer'", "mark": "'Space Racer'"},
    "Integer": {"word": "Integer", "say": "A whole number, with no decimal point.", "eg": "stock 12", "mark": "12"},
    "Real": {"word": "Real", "say": "SQL's name for a number with a decimal point, like a price.", "eg": "19.99", "mark": "19.99"},
    "Date": {"word": "Date", "say": "A day, written year-month-day.", "eg": "'2026-12-21'", "mark": "'2026-12-21'"},
    "Primary key": {"word": "Primary key", "say": "A column whose value is different in every row, so each row can be found.", "eg": "game_id", "mark": "game_id"},
    "Unique": {"word": "Unique", "say": "Never repeated: no two rows have the same value.", "eg": "1, 2, 3, 4", "mark": "1, 2, 3, 4"},
    "ID": {"word": "ID", "say": "Short for identity number: the number that names one row.", "eg": "customer_id 7", "mark": "7"},
    "SQL": {"word": "SQL", "say": "Structured Query Language: the language for asking a database questions.", "eg": "SELECT * FROM games;", "mark": "SELECT * FROM games;"},
    "Query": {"word": "Query", "say": "A question you ask the database, written in SQL.", "eg": "SELECT * FROM games;", "mark": "SELECT * FROM games;"},
    "Keyword": {"word": "Keyword", "say": "A word with a special meaning in SQL. We write keywords in capitals.", "eg": "SELECT", "mark": "SELECT"},
    "Result table": {"word": "Result table", "say": "The rows and columns the database sends back when you run a query.", "eg": "40 rows in 0.01 s", "mark": "40 rows"},
    "Schema": {"word": "Schema", "say": "The list of a database's tables and their columns.", "eg": "games: game_id, title, price", "mark": "games: game_id, title, price"},
    "SELECT": {"word": "SELECT", "say": "Says which columns to show.", "eg": "SELECT *", "mark": "SELECT"},
    "*": {"word": "*", "say": "Means every column.", "eg": "SELECT *", "mark": "*"},
    "FROM": {"word": "FROM", "say": "Says which table to look in.", "eg": "FROM games", "mark": "FROM"},
    "Semicolon": {"word": "Semicolon", "say": "The ; that ends an SQL statement.", "eg": "FROM games;", "mark": ";"},
    "Error message": {"word": "Error message", "say": "Says why the database could not run your query.", "eg": "no such table: game", "mark": "no such table: game"},
    "Syntax error": {"word": "Syntax error", "say": "The query is not written in a way SQL understands, like a misspelt keyword.", "eg": "SELEC * FROM games;", "mark": "SELEC"},
    "Debugging": {"word": "Debugging", "say": "Finding and fixing mistakes.", "eg": "SELEC becomes SELECT", "mark": "SELECT"},
}

REM = {
    1: ["A database stores data in tables.",
        "Each table is about one kind of thing, such as games or customers.",
        "A row is one thing; a column is one kind of fact."],
    2: ["A field is one fact; a record is one row of facts.",
        "Every column has one data type.",
        "Dates are written year-month-day, like 2026-12-21."],
    3: ["Every table needs a primary key.",
        "A primary key is never repeated and never empty.",
        "Names can repeat, so an ID number makes a better key."],
    4: ["SQL is the language for talking to databases.",
        "A query is a question; the answer is a result table.",
        "Write SQL keywords in capitals so they stand out.",
        "The Tables panel lists every table and column you can use."],
    5: ["<code>SELECT * FROM games;</code> shows every column and every row of games.",
        "SELECT says what to show; FROM says where to look.",
        "Put each part on its own line.",
        "End a query with a semicolon."],
    6: ["Read the error message first: it names the problem.",
        "\"no such table\" or \"no such column\" usually means a spelling mistake.",
        "\"syntax error\" names the word where SQL got stuck: check that word and the one before it.",
        "Fix one mistake, then run again."],
    7: ["A database is tables of rows and columns.",
        "<code>SELECT * FROM table;</code> shows a whole table.",
        "Check the Tables panel for the right names."],
}

ALL = lambda t: L("SELECT *", f"FROM {t};")   # noqa: E731  the whole table, one clause per line

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "what-a-database-is", "title": "What a Database Is",
 "summary": "Find out what a database is, meet tables, rows and columns, and run your first look at the Pixel Games Shop.",
 "steps": [
  {"type": "learn", "title": "Data everywhere",
   "html": "<p>Every app you use keeps <strong>data</strong>: names, scores, prices, dates and messages.</p><!--term-->"
           "<p>The data is kept in a <strong>database</strong>. A database is organised, so the computer can find any piece of data in a moment, even among millions.</p><!--term-->"
           "<p>A games shop, a school and a music app all use databases. In this course you explore the database of an invented shop: the <strong>Pixel Games Shop</strong>.</p>",
   "terms": [T["Data"], T["Database"]],
   "image": img("sql-database-tables", ALT["tables"]),
   "code": ALL("games"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>The <strong>Result</strong> table shows every game the shop sells.</li><li>Scroll down the result: there are 40 games.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM games;", "say": "Shows every row of the games table."}]},
  {"type": "quiz", "ask": "Why do apps keep their data in a database?",
   "options": ["So the computer can find any piece of data quickly", "So the data looks colourful", "So nobody can ever read it", "Because a database cannot hold numbers"], "answer": 0,
   "explain": "A database keeps data organised, so the computer can find what it needs in a moment, even among millions of rows."},
  {"type": "learn", "title": "Tables, rows and columns",
   "html": "<p>A database keeps its data in <strong>tables</strong>. Each table is about one kind of thing. The shop has a table of games, a table of customers and a table of orders.</p><!--term-->"
           "<p>A <strong>row</strong> goes across the table. It holds everything about one thing, such as one game.</p><!--term-->"
           "<p>A <strong>column</strong> goes down the table. It holds the same kind of fact for every row, such as the price of every game.</p><!--term-->",
   "terms": [T["Table"], T["Row"], T["Column"]],
   "image": img("sql-table-parts", ALT["parts"]),
   "code": ALL("customers"),
   "after": "<ul><li>Try it and press Run. This is the customers table.</li><li>Each row is one customer. Each column is one kind of fact: first name, email, city.</li><li>Change <code>customers</code> to <code>orders</code> and run it again.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM customers;", "say": "Shows every row of the customers table."}],
   "remember": REM[1]},
  {"type": "quiz", "ask": "In the games table, what does one row hold?",
   "options": ["Everything about one game", "The price of every game", "Every table in the database", "One letter of a game's title"], "answer": 0,
   "explain": "A row goes across the table and holds everything about one game. A column, such as price, holds one kind of fact for every game."},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows does the customers table have? Choose, then run the query to check.",
   "code": ALL("customers"),
   "options": ["25", "40", "60", "150"], "answer": 0,
   "explain": "The shop has 25 customers, so the customers table has 25 rows: one row per customer. The games table has 40 rows."},
  {"type": "fill", "ask": "Complete the sentence about tables.",
   "code": L("A [[row]] holds one customer.", "A [[column]] holds every email."),
   "extra": ["table", "field"],
   "explain": "A row goes across the table: one customer. A column goes down: the same fact, such as the email, for every customer."},
  {"type": "code", "title": "Your turn: the orders table",
   "html": "<p>Show every row of the <strong>orders</strong> table. Use the query from the examples, but change the table name.</p><p>Press <strong>Run</strong> to see the result, then <strong>Submit</strong>.</p>",
   "starter": L("-- Show the orders table"),
   "hint": "Type SELECT * on one line and FROM orders; on the next.",
   "checks": whole("orders", 60),
   "solution": L("-- Show the orders table", "SELECT *", "FROM orders;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "fields-records-and-data-types", "title": "Fields, Records and Data Types",
 "summary": "Learn what a field and a record are, and meet the four data types this course uses: text, integer, real and date.",
 "steps": [
  {"type": "learn", "title": "Fields and records",
   "html": "<p>Each box in a table is a <strong>field</strong>. It holds one fact about one thing, such as the price of one game.</p><!--term-->"
           "<p>All the fields in one row make a <strong>record</strong>. Record is another name for a row.</p><!--term-->"
           "<p>In the games table, one record holds a game's ID, title, genre, platform, price, stock and release date.</p>",
   "terms": [T["Field"], T["Record"]],
   "code": ALL("games"),
   "after": "<ul><li>Try it and press Run.</li><li>Find the record for Space Racer. Its price field holds 19.99.</li><li>Find the field that says how many copies of Drum Planet are in stock.</li></ul>",
   "cheat": [{"code": "field / record", "say": "One box / one whole row."}]},
  {"type": "quiz", "ask": "Space Racer costs 19.99. What is 19.99 in the games table?",
   "options": ["A field", "A table", "A record", "A database"], "answer": 0,
   "explain": "19.99 is one fact in one box: a field. The whole row for Space Racer is a record."},
  {"type": "learn", "title": "Data types",
   "html": "<p>Every column holds one <strong>data type</strong>: one kind of data.</p><!--term-->"
           "<ul><li><strong>Text</strong>: letters and words, such as a title or an email.</li><!--term-->"
           "<li><strong>Integer</strong>: a whole number, such as the number in stock.</li><!--term-->"
           "<li><strong>Real</strong>: a number with a decimal point, such as a price.</li><!--term-->"
           "<li><strong>Date</strong>: a day, written year-month-day, such as 2024-03-15. SQLite keeps dates as text.</li></ul><!--term-->"
           "<p>In SQL, text and dates go in single quotes, like <code>'Racing'</code>. Numbers do not.</p>",
   "terms": [T["Data type"], T["Text"], T["Integer"], T["Real"], T["Date"]],
   "image": img("sql-data-types", ALT["types"]),
   "code": ALL("orders"),
   "after": "<ul><li>Try it and press Run.</li><li>order_id and customer_id are integers. order_date is a date.</li><li>Open the <strong>Tables</strong> panel and point at a column name: it shows the column's data type.</li></ul>",
   "cheat": [{"code": "TEXT  INTEGER  REAL", "say": "Words, whole numbers, decimal numbers."},
             {"code": "'2024-03-15'", "say": "A date: year-month-day, in single quotes."}],
   "remember": REM[2]},
  {"type": "quiz", "ask": "Which data type fits the price of a game, such as 19.99?",
   "options": ["Real", "Integer", "Text", "Date"], "answer": 0,
   "explain": "19.99 has a decimal point, so it is a real number. Integer is only for whole numbers, such as 12."},
  {"type": "quiz", "ask": "True or false? A date like 2024-03-15 is written day-month-year.",
   "options": ["True", "False"], "answer": 1,
   "explain": "It is year-month-day: 2024 is the year, 03 the month and 15 the day. Dates in this order sort into the right order."},
  {"type": "fill", "ask": "Match each value to its data type.",
   "code": L("12 is an [[INTEGER]]", "19.99 is a [[REAL]]", "'Leo' is [[TEXT]]"),
   "extra": ["DATE", "FIELD"],
   "explain": "12 is a whole number, 19.99 has a decimal point, and 'Leo' is letters in quotes."},
  {"type": "code", "title": "Your turn: the order items",
   "html": "<p>The <strong>order_items</strong> table lists every game in every order, with how many copies were bought.</p><ul><li>Show every row of the order_items table.</li><li>Look at the result: every column holds whole numbers, so they are all integers.</li></ul>",
   "starter": L("-- Show the order_items table"),
   "hint": "SELECT * on one line, then FROM order_items; on the next. Watch the underscore _ in order_items.",
   "checks": whole("order_items", 150),
   "solution": L("-- Show the order_items table", "SELECT *", "FROM order_items;")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "primary-keys", "title": "Primary Keys",
 "summary": "Find out why every table needs a primary key: a value that is never repeated, so each row can be found.",
 "steps": [
  {"type": "learn", "title": "One value per row",
   "html": "<p>Two customers can have the same first name. Two games can have the same price. So how does the database tell rows apart?</p>"
           "<p>Each table has a <strong>primary key</strong>: a column whose value is different in every row.</p><!--term-->"
           "<p>The key must be <strong>unique</strong>: never repeated. It must never be empty either.</p><!--term-->",
   "terms": [T["Primary key"], T["Unique"]],
   "image": img("sql-primary-key", ALT["key"]),
   "code": ALL("games"),
   "after": "<ul><li>Try it and press Run.</li><li>Look at the game_id column: 1, 2, 3 and so on. No number is used twice.</li><li>Now look at genre: Racing appears many times. That is why genre cannot be the key.</li></ul>",
   "cheat": [{"code": "game_id", "say": "The primary key of games: never repeated."}]},
  {"type": "quiz", "ask": "Which column of the games table could be the primary key?",
   "options": ["game_id", "genre", "price", "platform"], "answer": 0,
   "explain": "game_id is different for every game. Many games share a genre, a price or a platform, so those columns repeat."},
  {"type": "learn", "title": "ID numbers",
   "html": "<p>Most primary keys are an <strong>ID</strong>: a number that names one row. Each table in the shop has one: game_id, customer_id, order_id and item_id.</p><!--term-->"
           "<p>Names make bad keys, because two people can share a name. An ID number is given out once and never used again.</p>"
           "<p>In the <strong>Tables</strong> panel, a 🔑 key marks each table's primary key.</p>",
   "terms": [T["ID"]],
   "code": ALL("customers"),
   "after": "<ul><li>Try it and press Run. customer_id is the key: 1 to 25.</li><li>Find the 🔑 next to customer_id in the Tables panel.</li><li>The email column is also never repeated, but an ID number is shorter and never changes.</li></ul>",
   "cheat": [{"code": "customer_id", "say": "An ID: the primary key of customers."}],
   "remember": REM[3]},
  {"type": "quiz", "ask": "True or false? A primary key can be the same in two rows, if the rows are in different years.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A primary key is never repeated in its table, whatever else is in the row. That is what lets the database find exactly one row."},
  {"type": "quiz", "ask": "Why is first_name a bad primary key for the customers table?",
   "options": ["Two customers could have the same first name", "Names are too long to store", "Names cannot be text", "A table can only have numbers in it"], "answer": 0,
   "explain": "A key must be unique. Two customers called Sam would have the same first name, so it could not tell them apart."},
  {"type": "code", "title": "Spot the bug: a missing letter",
   "html": "<p>This query should show the orders table, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("SELECT *", "FROM order;"),
   "hint": "The table is called orders, with an s at the end. Check the Tables panel.",
   "checks": whole("orders", 60),
   "solution": L("SELECT *", "FROM orders;")},
  {"type": "code", "title": "Your turn: find the key",
   "html": "<p>Show every row of the <strong>order_items</strong> table. Then look at the result.</p><ul><li>Which column is never repeated? That is the primary key.</li><li>Check your answer: find the 🔑 in the Tables panel.</li></ul>",
   "starter": L("-- Show order_items"),
   "hint": "SELECT * on one line, FROM order_items; on the next. The key is item_id.",
   "checks": whole("order_items", 150),
   "solution": L("-- Show order_items", "SELECT *", "FROM order_items;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "what-sql-is", "title": "What SQL Is",
 "summary": "Meet SQL, the language for asking databases questions, and take a tour of the SQL editor: Run, the Tables panel and the result table.",
 "steps": [
  {"type": "learn", "title": "Asking questions",
   "html": "<p>To get data out of a database, you ask it a question in a special language: <strong>SQL</strong>. You can say it \"S-Q-L\" or \"sequel\".</p><!--term-->"
           "<p>A question written in SQL is called a <strong>query</strong>.</p><!--term-->"
           "<p>SQL is made of <strong>keywords</strong>, words with a special meaning, such as SELECT and FROM. SQL does not mind capital letters, but we write keywords in capitals so they stand out from names.</p><!--term-->"
           "<p>Almost every app and website uses SQL. This course uses SQLite, a small database that runs right here in your browser.</p>",
   "terms": [T["SQL"], T["Query"], T["Keyword"]],
   "code": ALL("games"),
   "after": "<ul><li>Try it and press Run.</li><li>Now change the code to small letters: <code>select * from games;</code> and run it again. It still works.</li><li>Capitals just make SQL easier to read.</li></ul>",
   "cheat": [{"code": "SELECT  FROM", "say": "Keywords: written in capitals."}]},
  {"type": "quiz", "ask": "What is a query?",
   "options": ["A question you ask a database, written in SQL", "A table in a database where the answers are kept", "A mistake that stops your SQL code from running", "The name you give to a column when you make a table"], "answer": 0,
   "explain": "A query is a question for the database. SELECT * FROM games; asks: show me everything in the games table."},
  {"type": "learn", "title": "The SQL editor",
   "html": "<p>Here is how the editor works.</p>"
           "<ol><li>Type your query in the dark box.</li><li>Press <strong>▶ Run</strong>. The answer appears in the <strong>Result</strong> box: a <strong>result table</strong>.</li>"
           "<li>The <strong>Tables</strong> panel lists every table and column. This list is the database's <strong>schema</strong>. Click a name to add it to your query.</li>"
           "<li>Under the result you see how many rows were found and how long it took.</li></ol><!--term--><!--term-->"
           "<p>A result table shows up to 100 rows. If more match, it says something like <code>Showing 100 of 4,213 rows</code>. <strong>Reset database</strong> puts the shop data back as it was.</p>",
   "terms": [T["Result table"], T["Schema"]],
   "image": img("sql-editor-tour", ALT["editor"]),
   "code": L("SELECT *", "FROM "),
   "after": "<ul><li>Try it. The query is not finished.</li><li>Put the cursor after FROM, then click <strong>customers</strong> in the Tables panel. Add a <code>;</code> at the end.</li><li>Press Run.</li></ul>",
   "cheat": [{"code": "▶ Run", "say": "Runs the query and shows the result table."}],
   "remember": REM[4]},
  {"type": "quiz", "ask": "Where can you check the exact name of every table and column?",
   "options": ["In the Tables panel", "In the result table only", "In the browser's address bar", "Nowhere: you must guess"], "answer": 0,
   "explain": "The Tables panel shows the schema: every table, how many rows it has, and its columns. Click a name to add it to your query."},
  {"type": "quiz", "ask": "True or false? SQL only works if keywords are in capital letters.",
   "options": ["True", "False"], "answer": 1,
   "explain": "select works just like SELECT. We write keywords in capitals so a query is easy to read."},
  {"type": "code", "title": "Your turn: use the Tables panel",
   "html": "<p>Show every row of the <strong>customers</strong> table.</p><ul><li>Type <code>SELECT *</code>, then <code>FROM</code> on the next line.</li><li>Click <strong>customers</strong> in the Tables panel to add the name, then type <code>;</code>.</li></ul>",
   "starter": L("SELECT *", "FROM "),
   "hint": "The second line should read FROM customers; with a semicolon at the end.",
   "checks": whole("customers", 25),
   "solution": L("SELECT *", "FROM customers;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "your-first-query", "title": "Your First Query",
 "summary": "Learn every part of SELECT * FROM games;: SELECT, the star, FROM, the table name and the semicolon.",
 "steps": [
  {"type": "learn", "title": "SELECT and the star",
   "html": "<p>Every query that reads data starts with <strong>SELECT</strong>. SELECT says which columns to show.</p><!--term-->"
           "<p>The star <code>*</code> means every column. So <code>SELECT *</code> means: show every column.</p><!--term-->"
           "<p>In Section 2 you will choose single columns instead of the star.</p>",
   "terms": [T["SELECT"], T["*"]],
   "image": img("sql-query-parts", ALT["query"]),
   "code": ALL("games"),
   "after": "<ul><li>Try it and press Run. Every column of games appears: game_id, title, genre, platform, price, stock and release_date.</li></ul>",
   "cheat": [{"code": "SELECT *", "say": "Show every column."}]},
  {"type": "learn", "title": "FROM and the semicolon",
   "html": "<p><strong>FROM</strong> says which table to look in. The table's name comes straight after it.</p><!--term-->"
           "<p>A <strong>semicolon</strong> <code>;</code> ends the query, like a full stop ends a sentence.</p><!--term-->"
           "<p>SQL does not mind spaces and new lines. Put SELECT and FROM on their own lines: long queries stay easy to read, even on a phone.</p>",
   "terms": [T["FROM"], T["Semicolon"]],
   "code": ALL("games"),
   "after": "<ul><li>Try it and press Run.</li><li>Change <code>games</code> to <code>customers</code> and run it again.</li><li>Now put the whole query on one line. It still works.</li></ul>",
   "cheat": [{"code": "FROM games;", "say": "Look in the games table; ; ends the query."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what this query shows. Choose, then run it to check.",
   "code": ALL("orders"),
   "options": ["Every column and every row of orders", "Only the first row of orders", "Only the order_id column", "Every table in the database"], "answer": 0,
   "explain": "The star means every column, and with no other rule SQL gives every row. orders has 60 rows."},
  {"type": "fill", "ask": "Complete the query so it shows the whole games table.",
   "code": L("[[SELECT]] [[*]]", "[[FROM]] games[[;]]"),
   "extra": ["SHOW", "IN", ":"],
   "explain": "SELECT says what to show, * means every column, FROM says which table, and ; ends the query."},
  {"type": "code", "title": "Spot the bug: FORM",
   "html": "<p>This query should show the games table, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("SELECT *", "FORM games;"),
   "hint": "FORM is a spelling mistake. The keyword is FROM.",
   "checks": whole("games", 40),
   "solution": L("SELECT *", "FROM games;")},
  {"type": "code", "title": "Your turn: write it from scratch",
   "html": "<p>Write a query that shows every column and every row of the <strong>customers</strong> table.</p><ul><li>Put SELECT on line 1 and FROM on line 2.</li><li>End with a semicolon.</li></ul>",
   "starter": L("-- Your query here"),
   "hint": "Line 1: SELECT *  Line 2: FROM customers;",
   "checks": whole("customers", 25) + [uses("*", "Uses * for every column", "Use the star <code>*</code> to show every column.")],
   "solution": L("-- Your query here", "SELECT *", "FROM customers;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "reading-an-error-message", "title": "Reading an Error Message",
 "summary": "Find out what an error message tells you, read the two most common errors, and fix them step by step.",
 "steps": [
  {"type": "learn", "title": "When a query goes wrong",
   "html": "<p>If the database cannot run your query, it gives an <strong>error message</strong> instead of a result. It says what is wrong.</p><!--term-->"
           "<p>In the editor, a red line in the Result box shows the message, and the yellow <strong>Check your code</strong> box explains it in plain words, with the line number.</p>"
           "<p>A mistake in code is called a bug. Finding and fixing bugs is called <strong>debugging</strong>. Every coder does it, every day.</p><!--term-->",
   "terms": [T["Error message"], T["Debugging"]],
   "image": img("sql-error-reading", ALT["error"]),
   "code": L("SELECT *", "FROM game;"),
   "after": "<ul><li>Try it and press Run. Read the red message, then the yellow box.</li><li>Click <strong>Show me line 2</strong>, fix the name, and run it again.</li></ul>",
   "cheat": [{"code": "no such table: game", "say": "The table name is wrong: check its spelling."}]},
  {"type": "quiz", "ask": "The error says: no such table: custmers. What should you do?",
   "options": ["Fix the spelling to customers", "Add more rows to the table", "Delete the whole query", "Write the query in small letters"], "answer": 0,
   "explain": "There is no table called custmers: it is a spelling mistake. The table is customers. The Tables panel shows the right spelling."},
  {"type": "learn", "title": "Syntax errors",
   "html": "<p>A <strong>syntax error</strong> means the query is not written in a way SQL understands. A misspelt keyword, such as SELEC, is a syntax error.</p><!--term-->"
           "<p>The message says where SQL got stuck: <code>near \"SELEC\": syntax error</code>. Look at that word, and at the word just before it.</p>"
           "<p>Fix the first error, then run again. One mistake can cause more messages, so fixing it often fixes the rest.</p>",
   "terms": [T["Syntax error"]],
   "code": L("SELEC *", "FROM games;"),
   "after": "<ul><li>Try it and press Run. SQL got stuck at SELEC.</li><li>Fix it to SELECT and run it again.</li></ul>",
   "cheat": [{"code": "near \"SELEC\": syntax error", "say": "SQL got stuck at SELEC: check that word."}],
   "remember": REM[6]},
  {"type": "quiz", "ask": "The message says near \"FORM\": syntax error. Which word should you check first?",
   "options": ["FORM", "SELECT", "The semicolon", "The table name in the Tables panel"], "answer": 0,
   "explain": "SQL got stuck at FORM, so check that word first. FORM should be FROM."},
  {"type": "quiz", "predict": True, "ask": "Predict what happens when you run this query. Choose, then run it to check.",
   "code": L("SELECT *", "games;"),
   "options": ["A syntax error, because FROM is missing", "It shows the games table", "It shows an empty table", "It shows every table"], "answer": 0,
   "explain": "Without FROM, SQL does not know that games is a table, so it gets stuck at games. Every query that reads a table needs FROM."},
  {"type": "code", "title": "Spot the bug: a wrong table name",
   "html": "<p>This query should show the order items, but it stops with an error. Press <strong>Run</strong>, read the yellow box, and fix the bug.</p>",
   "starter": L("SELECT *", "FROM orderitems;"),
   "hint": "Check the Tables panel: the table is order_items, with an underscore.",
   "checks": whole("order_items", 150),
   "solution": L("SELECT *", "FROM order_items;")},
  {"type": "code", "title": "Your turn: two bugs",
   "html": "<p>This query has <strong>two</strong> bugs. Fix the first one, run it, then fix the second. When it works, it shows every customer.</p>",
   "starter": L("SELEC *", "FROM custmers;"),
   "hint": "SELEC should be SELECT, and custmers should be customers.",
   "checks": whole("customers", 25),
   "solution": L("SELECT *", "FROM customers;")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about databases, tables, keys and your first query, then find your way round the shop.",
 "steps": [
  {"type": "learn", "title": "Section 1 review",
   "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer seven quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: Find your way round the shop.</li></ol><p>Look at the picture to remember the parts of a table.</p>",
   "image": img("sql-table-parts", ALT["parts"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which query shows every row of the games table?",
   "options": ["SELECT * FROM games;", "SELECT games;", "FROM games SELECT *;", "SHOW * FROM games;"], "answer": 0,
   "explain": "SELECT comes first, then what to show (* for every column), then FROM and the table name, then a semicolon."},
  {"type": "quiz", "ask": "What does one column of a table hold?",
   "options": ["The same kind of fact for every row", "Everything about one thing", "Every table in the database", "One query"], "answer": 0,
   "explain": "A column goes down the table and holds one kind of fact, such as every price. A row holds everything about one thing."},
  {"type": "quiz", "ask": "True or false? A primary key is never repeated in its table.",
   "options": ["True", "False"], "answer": 0,
   "explain": "A primary key is unique and never empty, so it finds exactly one row."},
  {"type": "quiz", "ask": "Which data type fits the number of copies in stock, such as 12?",
   "options": ["Integer", "Real", "Text", "Date"], "answer": 0,
   "explain": "Stock is always a whole number, so it is an integer. Real is for numbers with a decimal point, such as prices."},
  {"type": "quiz", "ask": "How is the date 15 March 2024 written in the shop database?",
   "options": ["2024-03-15", "15-03-2024", "03/15/2024", "15 March"], "answer": 0,
   "explain": "Dates are written year-month-day, so they sort into the right order."},
  {"type": "quiz", "ask": "Where do you find every table and column name of the database?",
   "options": ["The Tables panel (the schema)", "The yellow help box", "The Run button", "The semicolon"], "answer": 0,
   "explain": "The Tables panel shows the schema: every table, its row count and its columns."},
  {"type": "quiz", "ask": "The message is: no such table: game. What is the most likely mistake?",
   "options": ["The table name is misspelt", "The database is empty", "SELECT is missing a star", "The query has too many lines"], "answer": 0,
   "explain": "\"no such table\" means the name after FROM does not match a table. Here an s is missing: games."},
  {"type": "fill", "ask": "Complete the query so it shows the whole customers table.",
   "code": L("SELECT [[*]]", "[[FROM]] [[customers]];"),
   "extra": ["ALL", "IN", "customer"],
   "explain": "* means every column, FROM says where to look, and the table is customers, with an s."},
  {"type": "fill", "ask": "Complete the sentence about the games table.",
   "code": L("game_id is the [[primary key]].", "Each row is a [[record]]."),
   "extra": ["column", "query"],
   "explain": "game_id is never repeated, so it is the primary key. A row is also called a record."},
  {"type": "code", "title": "Project: Find your way round the shop", "project": True,
   "html": "<p>Explore all four tables of the Pixel Games Shop in one go.</p><ul>"
           "<li>Write <strong>four</strong> queries, one for each table: customers, orders, order_items and games.</li>"
           "<li>Put each query on its own lines, and end each one with a semicolon.</li>"
           "<li>Make the <strong>games</strong> query the last one. The Result box shows the result of the last query.</li>"
           "<li>Add a comment line starting with <code>--</code> above each query, saying what it shows.</li></ul>"
           "<p><strong>Extra challenge:</strong> use the result tables to answer these. How many customers are there? What is the title of game 2? Which order has order_id 1, and on what date?</p>",
   "starter": L("-- All the customers", "SELECT *", "FROM customers;"),
   "hint": "Copy the three lines and change the comment and the table name each time. Finish with SELECT * and FROM games;",
   "checks": [uses("FROM customers", "Has a query for customers", "Add a query that looks <code>FROM customers</code>."),
              uses("FROM orders", "Has a query for orders", "Add a query that looks <code>FROM orders</code>."),
              uses("FROM order_items", "Has a query for order_items", "Add a query that looks <code>FROM order_items</code>."),
              uses("SELECT", "Uses SELECT four times", "Write four queries, each starting with SELECT.", n=4),
              same("The last query shows the whole games table", "Make the last query show the whole games table: <code>SELECT * FROM games;</code>."),
              RUNS],
   "solution": L("-- All the customers", "SELECT *", "FROM customers;", "-- All the orders", "SELECT *", "FROM orders;",
                 "-- What was in each order", "SELECT *", "FROM order_items;", "-- Every game", "SELECT *", "FROM games;")},
 ]})


def test():
    """Every starter fails and every solution passes, marked like js/sql-run.js but with Python's sqlite3 (a quick build check;
    the browser test does the same with the real page)."""
    import re
    import sqlite3

    def run(sql):
        db = sqlite3.connect(":memory:")
        sqlite3.connect(DB).backup(db)
        last, err = None, None
        try:
            for stmt in [s for s in re.split(r";\s*(?:--[^\n]*\n?)?", re.sub(r"--[^\n]*", "", sql)) if s.strip()]:
                cur = db.execute(stmt)
                if cur.description:
                    last = ([d[0] for d in cur.description], cur.fetchall())
        except Exception as e:   # noqa: BLE001
            err = str(e)
        return last, err

    def uses_count(sql, word):
        text = re.sub(r"--[^\n]*", "", sql)
        text = re.sub(r"'[^']*'", "''", text)
        pat = r"\s+".join(re.escape(p) for p in word.split())
        if word[0].isalpha():
            pat = r"\b" + pat + (r"\b" if word[-1].isalnum() or word[-1] == "_" else "")
        return len(re.findall(pat, text, re.I))

    def mark(checks, sql, sol):
        mine, merr = run(sql)
        goal, _ = run(sol)
        out = []
        for c in checks:
            if c["type"] == "uses":
                out.append(any(uses_count(sql, w) >= c.get("min", 1) for w in c.get("any", [c.get("word")])))
            elif c["type"] == "runs":
                out.append(merr is None)
            elif merr or not mine:
                out.append(False)
            elif c["type"] == "result_equals":
                key = (lambda r: r) if c.get("order") else sorted
                out.append(len(mine[0]) == len(goal[0]) and key([tuple(r) for r in mine[1]]) == key([tuple(r) for r in goal[1]]))
            elif c["type"] == "row_count":
                out.append(len(mine[1]) == c["is"])
            else:
                out.append(True)
        return out

    bad = 0
    for les in lessons:
        for n, st in enumerate(les["steps"], 1):
            if st["type"] != "code":
                continue
            sol, start = "\n".join(st["solution"]), "\n".join(st["starter"])
            ms, mt = mark(st["checks"], sol, sol), mark(st["checks"], start, sol)
            if not all(ms) or all(mt):
                bad += 1
                print("FAIL", les["id"], n, st["title"], "solution", ms, "starter", mt)
    print("tasks checked:", sum(st["type"] == "code" for l in lessons for st in l["steps"]), "problems:", bad)
    return bad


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
        sys.exit(1 if test() else 0)
    json.dump({"lessons": lessons}, open(SC / "section-1.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-1.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
