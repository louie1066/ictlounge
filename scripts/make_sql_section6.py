"""Builds content/sql-course/section-6.json (SQL Basic, Section 6 Adding, Changing and Deleting). Run: python3 scripts/make_sql_section6.py
Same pattern as make_sql_section2.py (helpers, checks, shop-small.db, code lines of 30 characters at most, one clause per line).
Diagrams: scripts/make_sql_diagrams.py (section_6). Notes: scripts/make_sql_notes6.py reuses T6, ALT6, REM6 from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3), including the
table_state checks (a hidden SELECT after the learner's statements, compared with the same SELECT after the solution).
Decimals: no price arithmetic (19.99 - 1 can show 18.989999...). Prices are set to a fixed value; stock sums use whole numbers.
Rows that nothing points to (no order uses them): game 29 Lava Builder and customer 13 Jack Rossi. They are the only ones deleted."""
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import SC, DB, MAX, L, img, same, uses, rows, RUNS   # noqa: E402,F401
from make_sql_section2 import cols   # noqa: E402


def state(table, label, fail):
    """table_state: after the learner's code, the whole table equals the table after the solution (so nothing else changed)"""
    return {"type": "table_state", "query": f"SELECT * FROM {table} ORDER BY 1", "order": True, "label": label, "fail": fail}


def peek(query, label, fail):
    """table_state on a few rows (used by the project so each task has its own check)"""
    return {"type": "table_state", "query": query, "order": True, "label": label, "fail": fail}


ALT6 = {
    "insert": "Adding a row with INSERT. The games table has 40 rows. The statement INSERT INTO games VALUES (41, 'Star Tiles', 'Puzzle', 'Phone', 6.99, 20, '2026-12-01'); gives one value for each of the seven columns, in the same order as the columns. A new row appears at the bottom of the table, and the table now has 41 rows.",
    "named": "Insert with named columns. INSERT INTO games (title, genre, platform, price, stock, release_date) lists six columns. The values follow in the same order. The game_id column is not in the list, so SQL fills it in with the next number, 41. A column that is left out and has no automatic number is empty, as the city of a new customer.",
    "update": "UPDATE and SET. The statement UPDATE games SET price = 14.99 WHERE game_id = 1; finds the row where game_id is 1, which is Space Racer. SET changes its price from 19.99 to 14.99. The other rows do not change.",
    "updateall": "UPDATE with no WHERE changes every row. On the left, UPDATE games SET stock = 0 WHERE game_id = 11; changes one row: 1 row changed. On the right, UPDATE games SET stock = 0; changes all 40 rows: 40 rows changed. There is no undo, so forgetting WHERE can empty the whole shop.",
    "delete": "Removing a row with DELETE. The statement DELETE FROM games WHERE game_id = 29; finds the row for Lava Builder and removes the whole row. The games table goes from 40 rows to 39 rows. The other rows stay. Without WHERE, every row would be removed.",
    "check": "Check your change with SELECT. Step 1: look at the row with a SELECT and the same WHERE, stock 3. Step 2: run the UPDATE with the same WHERE and see Done. 1 row was changed. Step 3: run the SELECT again and see stock 13. The same WHERE in the SELECT and in the UPDATE means you look at the rows you changed.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T6 = {
    "Statement": {"word": "Statement", "say": "One complete SQL instruction, ending in a semicolon.", "eg": "INSERT INTO ...;", "mark": "INSERT INTO ...;"},
    "INSERT INTO": {"word": "INSERT INTO", "say": "Adds a new row to a table.", "eg": "INSERT INTO games", "mark": "INSERT INTO games"},
    "VALUES": {"word": "VALUES", "say": "The facts to put in the new row.", "eg": "VALUES (41, 'Star Tiles')", "mark": "VALUES (41, 'Star Tiles')"},
    "Constraint": {"word": "Constraint", "say": "A rule a column must follow. SQL refuses a row that breaks it.", "eg": "NOT NULL", "mark": "NOT NULL"},
    "Automatic number": {"word": "Automatic number", "say": "A primary key that SQL fills in for you when you leave it out.", "eg": "game_id becomes 41", "mark": "game_id becomes 41"},
    "Several rows": {"word": "Several rows", "say": "One INSERT can add many rows, with commas between the brackets.", "eg": "VALUES (...), (...)", "mark": "VALUES (...), (...)"},
    "UPDATE": {"word": "UPDATE", "say": "Changes values in rows that are already there.", "eg": "UPDATE games", "mark": "UPDATE games"},
    "SET": {"word": "SET", "say": "Says which column gets which new value.", "eg": "SET price = 9.99", "mark": "SET price = 9.99"},
    "Every row": {"word": "Every row", "say": "With no WHERE, a change hits every row in the table.", "eg": "UPDATE games SET stock = 0;", "mark": "UPDATE games SET stock = 0;"},
    "No undo": {"word": "No undo", "say": "SQL cannot take a change back. Only Reset database does.", "eg": "the Reset database button", "mark": "the Reset database button"},
    "DELETE FROM": {"word": "DELETE FROM", "say": "Removes rows from a table.", "eg": "DELETE FROM games", "mark": "DELETE FROM games"},
    "Check query": {"word": "Check query", "say": "A SELECT you run after a change to see what happened.", "eg": "SELECT * FROM games WHERE game_id = 41;", "mark": "SELECT * FROM games WHERE game_id = 41;"},
    "Rows changed": {"word": "Rows changed", "say": "How many rows INSERT, UPDATE or DELETE touched. Check it is the number you expected.", "eg": "Done. 1 row was changed.", "mark": "Done. 1 row was changed."},
}

# Remember boxes, as approved by Mark (21 Dec 2026). Lesson 7 has none (as in Section 5).
REM6 = {
    1: ["INSERT INTO adds one new row to a table.",
        "VALUES gives one value for every column, in the same order as the table.",
        "Text and dates go in single quotes. Numbers do not.",
        "The primary key must be new, or SQL says \"UNIQUE constraint failed\"."],
    2: ["Name the columns in brackets after the table, then give the values in that order.",
        "You can leave out a column that has an automatic number or can be empty.",
        "You cannot leave out a NOT NULL column.",
        "Put commas between brackets to add several rows in one INSERT."],
    3: ["UPDATE changes rows that are already in the table.",
        "SET gives the new value. Use commas to change several columns.",
        "WHERE picks which rows change.",
        "SET can use the old value: <code>price = price - 2</code>."],
    4: ["Without WHERE, UPDATE changes every row.",
        "There is no undo. Only Reset database brings the shop back.",
        "Check the rows with SELECT and the same WHERE before you UPDATE.",
        "Look at the \"rows changed\" number. Is it what you expected?"],
    5: ["DELETE FROM removes whole rows.",
        "Without WHERE, DELETE removes every row in the table.",
        "Use the primary key in WHERE to remove exactly one row.",
        "DELETE removes whole rows. To change one value, use UPDATE."],
    6: ["After a change, run a SELECT to see the result.",
        "Use the same WHERE in your SELECT as in your change.",
        "Count the rows before and after.",
        "Run a changing statement once. Running INSERT twice adds the row twice or gives an error."],
}

GAMES = state("games", "The games table is exactly right", "Check the change in the games table. Press Reset database and try again.")
CUSTS = state("customers", "The customers table is exactly right", "Check the change in the customers table. Press Reset database and try again.")


def one_col(name):
    return {"type": "columns_are", "columns": [name], "label": f"The result has one column, called {name}",
            "fail": f"Show one column, called <code>{name}</code>."}


def need(word, n=1):
    return uses(word, f"Uses {word}" + (f" {n} times" if n > 1 else ""), f"Use <code>{word}</code> in your code.", n=n)


lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "insert-a-row", "title": "Adding a Row with INSERT",
 "summary": "Add a new row to a table with INSERT INTO and VALUES, giving one value for every column.",
 "steps": [
  {"type": "learn", "title": "Adding one new row",
   "html": "<p>So far you have only looked at data. Now you will change it.</p>"
           "<p>A <strong>statement</strong> is one complete SQL instruction, ending in a semicolon. A query with SELECT is one kind of statement.</p><!--term-->"
           "<p><strong>INSERT INTO</strong> adds a new row to a table. Write the table name after it.</p><!--term-->"
           "<p><strong>VALUES</strong> gives the facts for the new row, in brackets, with a comma between them.</p><!--term-->",
   "terms": [T6["Statement"], T6["INSERT INTO"], T6["VALUES"]],
   "image": img("sql-insert-row", ALT6["insert"]),
   "code": L("INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');", "SELECT * FROM games", "WHERE game_id = 41;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>The INSERT adds the row. The SELECT shows it: game 41, Star Tiles.</li><li>Press Run again. You get an error, because 41 is already used. Press <strong>Reset database</strong> to start again.</li></ul>",
   "cheat": [{"code": "INSERT INTO games\nVALUES (41, 'Star Tiles',\n  'Puzzle', 'Phone', 6.99,\n  20, '2026-12-01');", "say": "Adds one new row to the games table."}]},
  {"type": "quiz", "ask": "Which statement adds a new row to the games table?",
   "options": ["INSERT INTO games VALUES (...);", "ADD ROW games VALUES (...);", "SELECT INTO games VALUES (...);", "INSERT games FROM VALUES (...);"], "answer": 0,
   "explain": "INSERT INTO and the table name start the statement, then VALUES and the facts in brackets."},
  {"type": "learn", "title": "One value for every column",
   "html": "<p>With this kind of INSERT you give <strong>one value for every column</strong>, in the same order as the table.</p>"
           "<p>The games table has seven columns: game_id, title, genre, platform, price, stock and release_date.</p>"
           "<p>Text and dates go in single quotes. Numbers do not. The primary key, game_id, must be a new number that no other row uses.</p>",
   "code": L("-- The columns, in order", "SELECT * FROM games", "LIMIT 1;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Read the headings from left to right. Your VALUES must follow that order.</li></ul>",
   "cheat": [{"code": "VALUES (41, 'Star Tiles', ...)", "say": "One value for each column, in table order."}],
   "remember": REM6[1]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will the games table have after this? Choose, then run it to check.",
   "code": L("INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');", "SELECT COUNT(*) AS games", "FROM games;"),
   "options": ["41", "40", "1", "7"], "answer": 0,
   "explain": "The table had 40 rows. INSERT adds one row, so it now has 41."},
  {"type": "fill", "ask": "Complete the statement so it adds a game.",
   "code": L("[[INSERT]] [[INTO]] games", "[[VALUES]] (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');"),
   "extra": ["ADD", "SELECT", "SET"],
   "explain": "INSERT INTO names the table, and VALUES gives the facts for the new row."},
  {"type": "code", "title": "Spot the bug: one value missing",
   "html": "<p>This statement should add game 41, but it stops with an error. Press <strong>Run</strong> and read the yellow box.</p><ul><li>How many values did it give, and how many columns are there?</li><li>Fix the bug. The price of the game is <strong>6.99</strong>.</li></ul>",
   "starter": L("INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone',", "  20, '2026-12-01');"),
   "hint": "The seven columns need seven values. The price is missing: put 6.99 between 'Phone' and 20.",
   "checks": [GAMES, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');")},
  {"type": "code", "title": "Your turn: a new customer",
   "html": "<p>Add this customer. The customers table has six columns: customer_id, first_name, last_name, email, city and joined.</p><ul><li>customer_id <strong>26</strong>, first name <strong>Tara</strong>, last name <strong>Singh</strong></li><li>email <strong>tara.singh@example.com</strong></li><li>city <strong>Seaview</strong>, joined <strong>2026-12-21</strong></li></ul>",
   "starter": L("-- Add Tara Singh"),
   "hint": "INSERT INTO customers, then VALUES with six values in the order of the columns. Text goes in single quotes.",
   "checks": [CUSTS, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO customers", "VALUES (26, 'Tara', 'Singh',", "  'tara.singh@example.com',", "  'Seaview', '2026-12-21');")},
  {"type": "code", "title": "Your turn: a game for the shelf",
   "html": "<p>Add this game to the games table: game_id <strong>41</strong>, title <strong>Moon Match</strong>, genre <strong>Puzzle</strong>, platform <strong>Handheld</strong>, price <strong>5.99</strong>, stock <strong>15</strong>, release date <strong>2026-12-05</strong>.</p>",
   "starter": L("-- Add Moon Match"),
   "hint": "Seven values, in the order of the columns: 41, then the title, genre and platform in quotes, then the price, the stock and the date in quotes.",
   "checks": [GAMES, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO games", "VALUES (41, 'Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05');")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "insert-named-columns", "title": "Insert with Named Columns",
 "summary": "Name the columns you are filling, leave out the ones SQL can fill in, and add several rows with one INSERT.",
 "steps": [
  {"type": "learn", "title": "Naming the columns",
   "html": "<p>Giving every value in the table's order is easy to get wrong. A better way is to <strong>name the columns</strong> in brackets after the table name.</p>"
           "<p>Then give the values in the same order as your list. Your list does not have to match the order of the table.</p>"
           "<p>The primary key can be left out. SQL then fills in the next number for you. It is an <strong>automatic number</strong>.</p><!--term-->",
   "terms": [T6["Automatic number"]],
   "image": img("sql-insert-named", ALT6["named"]),
   "code": L("INSERT INTO games", "  (title, genre, platform,", "  price, stock, release_date)", "VALUES ('Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');", "SELECT * FROM games", "WHERE game_id = 41;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>game_id is not in the column list, but the new row has game_id 41.</li></ul>",
   "cheat": [{"code": "INSERT INTO games\n  (title, genre, platform,\n  price, stock, release_date)\nVALUES ('Star Tiles', ...);", "say": "Names the columns. game_id is made for you."}]},
  {"type": "quiz", "ask": "You write INSERT INTO games (title, price) and then VALUES. In which order do you give the two values?",
   "options": ["The title first, then the price", "The price first, then the title", "The order of the games table", "Any order you like"], "answer": 0,
   "explain": "The values must follow your own column list. You listed title first, so the title value comes first."},
  {"type": "learn", "title": "Rules a column must follow",
   "html": "<p>Some columns have a rule. In the games table, every column is <strong>NOT NULL</strong>: it must always have a value.</p>"
           "<p>A rule like this is a <strong>constraint</strong>. SQL refuses a row that breaks it.</p><!--term-->"
           "<p>This statement only gives a title. It breaks the rule, so SQL stops with an error.</p>",
   "terms": [T6["Constraint"]],
   "code": L("INSERT INTO games (title)", "VALUES ('Star Tiles');"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Read the error. It names the column that has no value: <code>games.genre</code>.</li><li>No row was added. A row that breaks a rule is never half added.</li></ul>",
   "cheat": [{"code": "NOT NULL", "say": "This column must always have a value."}]},
  {"type": "learn", "title": "Leaving a column out",
   "html": "<p>The customers table is different. Only some of its columns are NOT NULL. The <strong>city</strong> column can be empty.</p>"
           "<p>So when you add a customer, you can leave out customer_id (an automatic number) and city (left empty).</p>",
   "code": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');", "SELECT * FROM customers", "WHERE customer_id = 26;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The new customer gets customer_id 26.</li><li>The city box is empty. It is NULL, the word for no value.</li></ul>",
   "cheat": [{"code": "INSERT INTO customers\n  (first_name, last_name,\n  email, joined)\nVALUES (...);", "say": "Leaves out customer_id and city."}]},
  {"type": "learn", "title": "Several rows at once",
   "html": "<p>One INSERT can add <strong>several rows</strong>. Put a comma between the brackets of each row.</p><!--term-->"
           "<p>Every row must give values for the same columns, in the same order.</p>",
   "terms": [T6["Several rows"]],
   "code": L("INSERT INTO games", "  (title, genre, platform,", "  price, stock, release_date)", "VALUES ('Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05'),", "  ('Star Tiles', 'Puzzle',", "  'Phone', 6.99, 20,", "  '2026-12-01');", "SELECT * FROM games", "WHERE game_id > 40;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Two new rows appear: game 41 and game 42.</li></ul>",
   "cheat": [{"code": "VALUES (...),\n  (...);", "say": "Adds several rows in one statement."}],
   "remember": REM6[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many games does the table have after this? Choose, then run it to check.",
   "code": L("INSERT INTO games", "  (title, genre, platform,", "  price, stock, release_date)", "VALUES ('Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05'),", "  ('Star Tiles', 'Puzzle',", "  'Phone', 6.99, 20,", "  '2026-12-01');", "SELECT COUNT(*) AS games", "FROM games;"),
   "options": ["42", "41", "2", "40"], "answer": 0,
   "explain": "The table had 40 rows and the one INSERT adds two rows, so it has 42."},
  {"type": "fill", "ask": "Complete the statement that adds a customer.",
   "code": L("INSERT INTO [[customers]]", "  ([[first_name]], last_name,", "  email, joined)", "[[VALUES]] ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');"),
   "extra": ["games", "SET", "city"],
   "explain": "The table name comes after INSERT INTO. The column list is in brackets, then VALUES and the facts."},
  {"type": "code", "title": "Spot the bug: a NOT NULL column left out",
   "html": "<p>This statement should add a customer, but it stops with an error. Press <strong>Run</strong> and read the yellow box.</p><ul><li>Which column has no value?</li><li>Fix the bug. The email is <strong>tara.singh@example.com</strong>.</li></ul>",
   "starter": L("INSERT INTO customers", "  (first_name, last_name,", "  joined)", "VALUES ('Tara', 'Singh',", "  '2026-12-21');"),
   "hint": "The email column is NOT NULL. Add email to the column list, and its value to VALUES, in the same place.",
   "checks": [CUSTS, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');")},
  {"type": "code", "title": "Your turn: a game with named columns",
   "html": "<p>Add the game <strong>Moon Match</strong>, genre <strong>Puzzle</strong>, platform <strong>Handheld</strong>, price <strong>5.99</strong>, stock <strong>15</strong>, release date <strong>2026-12-05</strong>.</p><ul><li>Name the columns, and leave out game_id.</li></ul>",
   "starter": L("-- Add Moon Match"),
   "hint": "INSERT INTO games, then the six column names in brackets, then VALUES with six values in the same order.",
   "checks": [GAMES, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO games", "  (title, genre, platform,", "  price, stock, release_date)", "VALUES ('Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05');")},
  {"type": "code", "title": "Your turn: two customers at once",
   "html": "<p>Add two customers with one INSERT. Name the columns first_name, last_name, email and joined, and leave out the others.</p><ul><li><strong>Tara Singh</strong>, tara.singh@example.com, joined 2026-12-21</li><li><strong>Leo Park</strong>, leo.park@example.com, joined 2026-12-21</li></ul>",
   "starter": L("-- Add two customers"),
   "hint": "One VALUES with two brackets, and a comma between the brackets: VALUES (...), (...);",
   "checks": [CUSTS, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21'),", "  ('Leo', 'Park',", "  'leo.park@example.com',", "  '2026-12-21');")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "update-and-set", "title": "UPDATE and SET",
 "summary": "Change values in rows that are already in a table with UPDATE and SET, and pick the rows with WHERE.",
 "steps": [
  {"type": "learn", "title": "Changing a value",
   "html": "<p>INSERT adds new rows. To change rows that are already there, use <strong>UPDATE</strong>.</p><!--term-->"
           "<p><strong>SET</strong> says which column gets which new value.</p><!--term-->"
           "<p>WHERE picks the row, just as it does in a search. Space Racer, game 1, costs 19.99. This statement cuts its price to 14.99.</p>",
   "terms": [T6["UPDATE"], T6["SET"]],
   "image": img("sql-update-set", ALT6["update"]),
   "code": L("UPDATE games", "SET price = 14.99", "WHERE game_id = 1;", "SELECT title, price", "FROM games", "WHERE game_id = 1;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The check at the end shows the new price: 14.99.</li><li>Only game 1 changed, because only game 1 matches the WHERE.</li></ul>",
   "cheat": [{"code": "UPDATE games\nSET price = 14.99\nWHERE game_id = 1;", "say": "Changes the price of game 1."}]},
  {"type": "quiz", "ask": "Which statement sets the stock of game 5 to 10?",
   "options": ["UPDATE games SET stock = 10 WHERE game_id = 5;", "UPDATE games SET game_id = 5 WHERE stock = 10;", "INSERT INTO games SET stock = 10;", "SET stock = 10 UPDATE games WHERE game_id = 5;"], "answer": 0,
   "explain": "UPDATE names the table, SET gives the new value, and WHERE picks the row."},
  {"type": "learn", "title": "Changing several columns",
   "html": "<p>To change more than one column in a row, put a comma between the changes.</p>"
           "<p>Do not put a comma after the last change.</p>",
   "code": L("UPDATE games", "SET price = 7.99,", "  stock = 50", "WHERE game_id = 11;", "SELECT title, price, stock", "FROM games", "WHERE game_id = 11;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Bubble Tactics now costs 7.99 and has 50 in stock.</li></ul>",
   "cheat": [{"code": "SET price = 7.99,\n  stock = 50", "say": "Changes two columns, with a comma between."}]},
  {"type": "learn", "title": "Using the old value",
   "html": "<p>The new value can be worked out from the old value. The right side of the equals sign is worked out first.</p>"
           "<p><code>stock = stock + 10</code> means: take the stock that is there now, add 10, and store the answer.</p>",
   "code": L("UPDATE games", "SET stock = stock + 10", "WHERE game_id = 11;", "SELECT title, stock", "FROM games", "WHERE game_id = 11;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run. Bubble Tactics had 3 in stock, so it now has 13.</li><li>Press Run again: it goes up by 10 again, because the old value is now 13.</li></ul>",
   "cheat": [{"code": "SET stock = stock + 10", "say": "Adds 10 to the stock that is there now."}],
   "remember": REM6[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: Ocean Tactics has 4 in stock. What will its stock be after this? Choose, then run it to check.",
   "code": L("UPDATE games", "SET stock = stock + 10", "WHERE game_id = 18;", "SELECT title, stock", "FROM games", "WHERE game_id = 18;"),
   "options": ["14", "10", "4", "40"], "answer": 0,
   "explain": "The old stock was 4. Adding 10 gives 14. The 10 is added to the old value, it does not replace it."},
  {"type": "fill", "ask": "Complete the statement that sets the stock of game 11 to 20.",
   "code": L("[[UPDATE]] games", "[[SET]] stock = 20", "[[WHERE]] game_id = 11;"),
   "extra": ["INSERT", "VALUES", "FROM"],
   "explain": "UPDATE names the table, SET gives the new value and WHERE picks the row."},
  {"type": "code", "title": "Spot the bug: a missing comma",
   "html": "<p>This statement should set the price of game 1 to <strong>14.99</strong> and its stock to <strong>20</strong>. It stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("UPDATE games", "SET price = 14.99", "  stock = 20", "WHERE game_id = 1;"),
   "hint": "Put a comma after 14.99, to separate the two changes.",
   "checks": [GAMES, need("UPDATE"), need("SET"), RUNS],
   "solution": L("UPDATE games", "SET price = 14.99,", "  stock = 20", "WHERE game_id = 1;")},
  {"type": "code", "title": "Your turn: restock a game",
   "html": "<p>Ocean Dash, game <strong>39</strong>, has 3 in stock. A delivery of <strong>25</strong> copies came in. Add them to its stock.</p>",
   "starter": L("-- Add 25 to game 39"),
   "hint": "UPDATE games, then SET stock = stock + 25, then WHERE game_id = 39;",
   "checks": [GAMES, need("UPDATE"), need("WHERE"), RUNS],
   "solution": L("UPDATE games", "SET stock = stock + 25", "WHERE game_id = 39;")},
  {"type": "code", "title": "Your turn: a customer moves",
   "html": "<p>Dev Brown, customer <strong>9</strong>, had no city in the table. Dev has moved to <strong>Seaview</strong>. Set the city.</p>",
   "starter": L("-- Set the city of customer 9"),
   "hint": "UPDATE customers, SET city = 'Seaview', WHERE customer_id = 9; Text goes in single quotes.",
   "checks": [CUSTS, need("UPDATE"), need("WHERE"), RUNS],
   "solution": L("UPDATE customers", "SET city = 'Seaview'", "WHERE customer_id = 9;")},
  {"type": "code", "title": "Your turn: a restock for a whole platform",
   "html": "<p>Add <strong>5</strong> to the stock of every game on the <strong>Handheld</strong> platform. One statement changes them all.</p><ul><li>WHERE can match many rows, not only one.</li><li>The yellow box says how many rows were changed.</li></ul>",
   "starter": L("-- Add 5 to Handheld games"),
   "hint": "SET stock = stock + 5, and WHERE platform = 'Handheld'",
   "checks": [GAMES, need("UPDATE"), need("WHERE"), RUNS],
   "solution": L("UPDATE games", "SET stock = stock + 5", "WHERE platform = 'Handheld';")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "why-update-needs-where", "title": "Why UPDATE Needs WHERE",
 "summary": "See what happens when UPDATE has no WHERE, why there is no undo, and how to stay safe.",
 "steps": [
  {"type": "learn", "title": "The everything-changed problem",
   "html": "<p>A shop assistant wants to mark one game as sold out. They write this statement, but they forget the WHERE.</p>"
           "<p>With no WHERE, SQL changes <strong>every row</strong> in the table.</p><!--term-->"
           "<p>The assistant has just marked all 40 games as sold out.</p>",
   "terms": [T6["Every row"]],
   "image": img("sql-update-all", ALT6["updateall"]),
   "code": L("UPDATE games", "SET stock = 0;", "SELECT COUNT(*) AS sold_out", "FROM games", "WHERE stock = 0;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The result says 40 games are sold out.</li><li>To see the number of changed rows, run just the UPDATE: the yellow box says <em>Done. 40 rows were changed.</em></li></ul>",
   "cheat": [{"code": "UPDATE games\nSET stock = 0;", "say": "No WHERE: changes every row."}]},
  {"type": "learn", "title": "There is no undo",
   "html": "<p>SQL does not ask \"are you sure?\" and it has <strong>no undo</strong>.</p><!--term-->"
           "<p>In this course, the <strong>Reset database</strong> button puts the whole shop back as it was. A real shop's database has no such button, so you must be careful.</p>"
           "<p>A safe habit: first write a SELECT with the same WHERE, and look at the rows. Only then change SELECT to UPDATE.</p>",
   "terms": [T6["No undo"]],
   "code": L("-- Press Reset database,", "-- then run this query.", "SELECT COUNT(*) AS sold_out", "FROM games", "WHERE stock = 0;"),
   "after": "<ul><li>Click <strong>Try it</strong>, press <strong>Reset database</strong>, then press Run.</li><li>No games are sold out now: the shop is back to how it started.</li></ul>",
   "cheat": [{"code": "SELECT * FROM games\nWHERE game_id = 11;", "say": "Look at the rows first, with the same WHERE."}],
   "remember": REM6[4]},
  {"type": "quiz", "ask": "You run UPDATE games SET price = 4.99; with no WHERE. How many games now cost 4.99?",
   "options": ["All 40 games", "Only game 1", "None of them", "Only the games with a price already"], "answer": 0,
   "explain": "With no WHERE, UPDATE changes every row. All 40 games cost 4.99 now, and there is no undo."},
  {"type": "quiz", "predict": True, "ask": "Predict: the yellow box will say how many rows were changed. Which number? Choose, then run it to check.",
   "code": L("UPDATE games", "SET stock = 0", "WHERE platform = 'Console';"),
   "options": ["10", "40", "1", "0"], "answer": 0,
   "explain": "Ten games are on the Console platform. The WHERE keeps the change to those rows, and the yellow box says 10 rows were changed."},
  {"type": "fill", "ask": "Complete the statement so that it changes only game 11.",
   "code": L("UPDATE games", "SET stock = 0", "[[WHERE]] game_id [[=]] 11;"),
   "extra": ["AND", "SET"],
   "explain": "WHERE with the primary key picks exactly one row. Without it, all 40 rows change."},
  {"type": "code", "title": "Spot the bug: the forgotten WHERE",
   "html": "<p>Garden Club, game <strong>4</strong>, is on sale for <strong>39.99</strong>. This statement changes the price of every game.</p><ul><li>Press <strong>Run</strong> and read the yellow box: how many rows were changed?</li><li>Press <strong>Reset database</strong>, then fix the bug so that only game 4 changes.</li></ul>",
   "starter": L("UPDATE games", "SET price = 39.99;"),
   "hint": "Add a WHERE line before the semicolon: WHERE game_id = 4",
   "checks": [GAMES, need("WHERE"), RUNS],
   "solution": L("UPDATE games", "SET price = 39.99", "WHERE game_id = 4;")},
  {"type": "code", "title": "Your turn: sold out",
   "html": "<p>Set the stock to <strong>0</strong> for every game in the <strong>Racing</strong> genre. They have all been recalled.</p><ul><li>Check the yellow box. Is the number of rows what you expected?</li></ul>",
   "starter": L("-- Racing games: stock 0"),
   "hint": "UPDATE games, SET stock = 0, WHERE genre = 'Racing';",
   "checks": [GAMES, need("UPDATE"), need("WHERE"), RUNS],
   "solution": L("UPDATE games", "SET stock = 0", "WHERE genre = 'Racing';")},
  {"type": "code", "title": "Your turn: a new email address",
   "html": "<p>Adam Varga, customer <strong>2</strong>, has a new email address: <strong>adam.v@example.com</strong>. Change it, and change nothing else.</p>",
   "starter": L("-- New email for customer 2"),
   "hint": "UPDATE customers, SET email = the new address in quotes, WHERE customer_id = 2;",
   "checks": [CUSTS, need("UPDATE"), need("WHERE"), RUNS],
   "solution": L("UPDATE customers", "SET email =", "  'adam.v@example.com'", "WHERE customer_id = 2;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "delete-rows", "title": "DELETE and WHERE",
 "summary": "Remove rows from a table with DELETE FROM, and see why WHERE matters here too.",
 "steps": [
  {"type": "learn", "title": "Removing a row",
   "html": "<p><strong>DELETE FROM</strong> removes whole rows from a table.</p><!--term-->"
           "<p>Just like UPDATE, it needs a WHERE to say which rows. The game Lava Builder, game 29, has never been sold, so the shop removes it.</p>",
   "terms": [T6["DELETE FROM"]],
   "image": img("sql-delete-row", ALT6["delete"]),
   "code": L("DELETE FROM games", "WHERE game_id = 29;", "SELECT COUNT(*) AS games", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The shop has 39 games now.</li><li>Games that nothing else uses are safe to remove. Lava Builder is in no order.</li></ul>",
   "cheat": [{"code": "DELETE FROM games\nWHERE game_id = 29;", "say": "Removes the row of game 29."}]},
  {"type": "quiz", "ask": "Which statement removes the game with game_id 29?",
   "options": ["DELETE FROM games WHERE game_id = 29;", "DELETE games WHERE game_id = 29;", "REMOVE FROM games WHERE game_id = 29;", "DELETE FROM games SET game_id = 29;"], "answer": 0,
   "explain": "DELETE FROM and the table name, then WHERE to pick the row."},
  {"type": "learn", "title": "DELETE with no WHERE",
   "html": "<p>With no WHERE, DELETE removes <strong>every row</strong>. The table stays, but it is empty.</p>"
           "<p>The primary key helps here: only one row has game_id 29, so a WHERE on the key removes exactly one row.</p>"
           "<p>DELETE removes whole rows. To change one value in a row, use UPDATE instead.</p>",
   "code": L("DELETE FROM games;", "SELECT COUNT(*) AS games", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The table has 0 rows. Press <strong>Reset database</strong> to get the games back.</li></ul>",
   "cheat": [{"code": "DELETE FROM games;", "say": "No WHERE: removes every row."}],
   "remember": REM6[5]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many customers are left after this? Choose, then run it to check.",
   "code": L("DELETE FROM customers", "WHERE customer_id = 13;", "SELECT COUNT(*) AS customers", "FROM customers;"),
   "options": ["24", "25", "1", "0"], "answer": 0,
   "explain": "The table had 25 customers. DELETE removes one row, so 24 are left."},
  {"type": "fill", "ask": "Complete the statement that removes customer 13.",
   "code": L("[[DELETE]] [[FROM]] customers", "[[WHERE]] customer_id = 13;"),
   "extra": ["REMOVE", "SET"],
   "explain": "DELETE FROM names the table, and WHERE picks the row."},
  {"type": "code", "title": "Spot the bug: the forgotten WHERE",
   "html": "<p>Only game <strong>29</strong>, Lava Builder, should be removed. This statement would remove every game.</p><ul><li>Press <strong>Run</strong> and read the yellow box: how many rows were changed?</li><li>Press <strong>Reset database</strong>, then fix the bug.</li></ul>",
   "starter": L("DELETE FROM games;"),
   "hint": "Add a line before the semicolon: WHERE game_id = 29",
   "checks": [GAMES, need("WHERE"), RUNS],
   "solution": L("DELETE FROM games", "WHERE game_id = 29;")},
  {"type": "code", "title": "Your turn: remove a customer",
   "html": "<p>Jack Rossi, customer <strong>13</strong>, asked to close his account. He has never placed an order. Remove his row.</p>",
   "starter": L("-- Remove customer 13"),
   "hint": "DELETE FROM customers, then WHERE customer_id = 13;",
   "checks": [CUSTS, need("DELETE FROM"), need("WHERE"), RUNS],
   "solution": L("DELETE FROM customers", "WHERE customer_id = 13;")},
  {"type": "code", "title": "Your turn: remove by title",
   "html": "<p>Remove the game titled <strong>Lava Builder</strong>. This time, do not use the game_id. Search for the title instead.</p>",
   "starter": L("-- Remove Lava Builder"),
   "hint": "WHERE title = 'Lava Builder'; Text goes in single quotes.",
   "checks": [GAMES, need("DELETE FROM"), need("WHERE"), RUNS],
   "solution": L("DELETE FROM games", "WHERE title = 'Lava Builder';")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "check-your-change", "title": "Check Your Change with SELECT",
 "summary": "Run a check query after every change: look at the rows, count them, and read the rows-changed number.",
 "steps": [
  {"type": "learn", "title": "Look before and after",
   "html": "<p>A <strong>check query</strong> is a SELECT you run after a change, to see what happened.</p><!--term-->"
           "<p>Use the same WHERE in the SELECT as in the change. Then you look at exactly the rows you changed.</p>"
           "<p>When a statement changes rows and shows no table, the yellow box says how many rows were changed. This is the <strong>rows changed</strong> number.</p><!--term-->",
   "terms": [T6["Check query"], T6["Rows changed"]],
   "image": img("sql-check-change", ALT6["check"]),
   "code": L("UPDATE games", "SET stock = stock + 10", "WHERE game_id = 11;", "-- Check query", "SELECT title, stock", "FROM games", "WHERE game_id = 11;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run. The check shows stock 13.</li><li>Delete the last four lines and run again: the yellow box says <em>Done. 1 row was changed.</em></li></ul>",
   "cheat": [{"code": "SELECT * FROM games\nWHERE game_id = 11;", "say": "A check query: look at the rows you changed."}]},
  {"type": "quiz", "ask": "Why write a SELECT with the same WHERE before you run an UPDATE?",
   "options": ["To see which rows will change", "To make the UPDATE run faster", "Because UPDATE will not run without it", "To undo the change later"], "answer": 0,
   "explain": "The SELECT shows the rows that match the WHERE. If they are the rows you want, you can change the SELECT into an UPDATE."},
  {"type": "learn", "title": "Count the rows",
   "html": "<p>Another good check is to count the rows before and after.</p>"
           "<p>If you add one row, the count goes up by one. If you remove one, it goes down by one. If it does not, something went wrong.</p>"
           "<p>Run a changing statement <strong>once</strong>. Running an INSERT twice adds the row twice, or gives an error if the key is already used.</p>",
   "code": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  '2026-12-21');", "SELECT COUNT(*) AS customers", "FROM customers;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run. The shop has 26 customers.</li><li>Press Run again: the email is already used, so you get an error. Press <strong>Reset database</strong> to start again.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*) FROM games;", "say": "Counts the rows, to check an INSERT or DELETE."}],
   "remember": REM6[6]},
  {"type": "quiz", "predict": True, "ask": "Predict: what does the check query show? Choose, then run it to check.",
   "code": L("UPDATE games", "SET stock = 0", "WHERE genre = 'Music';", "SELECT title, stock", "FROM games", "WHERE genre = 'Music';"),
   "options": ["Drum Planet, 0", "Drum Planet, 5", "No rows", "All 40 games"], "answer": 0,
   "explain": "Drum Planet is the only Music game. The UPDATE sets its stock to 0, and the check query shows that."},
  {"type": "fill", "ask": "Complete the check query that counts the sold-out games.",
   "code": L("[[SELECT]] COUNT(*) AS sold_out", "[[FROM]] games", "[[WHERE]] stock = 0;"),
   "extra": ["UPDATE", "SET"],
   "explain": "COUNT(*) counts the rows that match the WHERE."},
  {"type": "code", "title": "Spot the bug: a check of the wrong row",
   "html": "<p>This code cuts the price of game 1 to 14.99, then shows the row to check it. It should show the <strong>title and price of game 1</strong>.</p><ul><li>Press <strong>Run</strong>. Does the result show game 1?</li><li>Fix the check query.</li></ul>",
   "starter": L("UPDATE games", "SET price = 14.99", "WHERE game_id = 1;", "SELECT price", "FROM games", "WHERE game_id = 2;"),
   "hint": "The check query needs the title as well, and the WHERE must use game 1: WHERE game_id = 1",
   "checks": [cols(["title", "price"]), same("Shows the title and price of game 1", "Show the title and price of game 1: Space Racer."), GAMES, RUNS],
   "solution": L("UPDATE games", "SET price = 14.99", "WHERE game_id = 1;", "SELECT title, price", "FROM games", "WHERE game_id = 1;")},
  {"type": "code", "title": "Your turn: change and check",
   "html": "<p>Cut the price of Frost Dash, game <strong>3</strong>, to <strong>9.99</strong>. Then run a check query that shows its <strong>title and price</strong>.</p>",
   "starter": L("-- Change game 3, check it"),
   "hint": "First UPDATE games SET price = 9.99 WHERE game_id = 3; then SELECT title, price FROM games WHERE game_id = 3;",
   "checks": [cols(["title", "price"]), same("Shows the title and new price of game 3", "Show the title and price of game 3."), GAMES, need("UPDATE"), need("SELECT"), RUNS],
   "solution": L("UPDATE games", "SET price = 9.99", "WHERE game_id = 3;", "SELECT title, price", "FROM games", "WHERE game_id = 3;")},
  {"type": "code", "title": "Your turn: add and count",
   "html": "<p>Add the game <strong>Moon Match</strong> (game_id 41, Puzzle, Handheld, price 5.99, stock 15, release date 2026-12-05). Then count the games with a column called <strong>games</strong>.</p>",
   "starter": L("-- Add Moon Match, then count"),
   "hint": "INSERT INTO games VALUES (...); then SELECT COUNT(*) AS games FROM games; The count should be 41.",
   "checks": [one_col("games"), same("Shows the count: 41 games", "Count the games after the INSERT. The answer is 41."), GAMES, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO games", "VALUES (41, 'Moon Match',", "  'Puzzle', 'Handheld',", "  5.99, 15, '2026-12-05');", "SELECT COUNT(*) AS games", "FROM games;")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
 "summary": "Check what you know about INSERT, UPDATE and DELETE, then run the shop for a day.",
 "steps": [
  {"type": "learn", "title": "Section 6 review",
   "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer seven quiz questions.</li><li>Complete two statements by filling in the gaps.</li><li>Do the section project: run the shop for a day.</li></ol><p>Look at the picture to remember why WHERE matters.</p>",
   "image": img("sql-update-all", ALT6["updateall"])},
  {"type": "quiz", "ask": "Which statement adds a new row to a table?",
   "options": ["INSERT INTO", "UPDATE", "DELETE FROM", "SELECT"], "answer": 0,
   "explain": "INSERT INTO adds rows. UPDATE changes rows, DELETE FROM removes them and SELECT only looks."},
  {"type": "quiz", "ask": "Which statement sets the price of game 7 to 12.99?",
   "options": ["UPDATE games SET price = 12.99 WHERE game_id = 7;", "INSERT INTO games SET price = 12.99;", "UPDATE games WHERE game_id = 7 SET price = 12.99;", "SET games price = 12.99 WHERE game_id = 7;"], "answer": 0,
   "explain": "UPDATE, then the table, then SET with the new value, then WHERE."},
  {"type": "quiz", "ask": "True or false? An UPDATE with no WHERE changes every row in the table.",
   "options": ["True", "False"], "answer": 0,
   "explain": "With no WHERE, nothing limits the rows, so all of them change."},
  {"type": "quiz", "ask": "True or false? SQL has an undo button that takes back a DELETE.",
   "options": ["True", "False"], "answer": 1,
   "explain": "SQL has no undo. In this course the Reset database button puts the shop back, but a real database has no such button."},
  {"type": "quiz", "ask": "What does DELETE FROM games; do?",
   "options": ["Removes every row of the games table", "Removes the first row", "Removes the games table's columns", "Shows the games table"], "answer": 0,
   "explain": "With no WHERE, DELETE FROM removes every row. The empty table is still there."},
  {"type": "quiz", "ask": "Which clause says which rows an UPDATE or a DELETE should touch?",
   "options": ["WHERE", "VALUES", "SET", "LIMIT"], "answer": 0,
   "explain": "WHERE picks the rows. SET gives the new values and VALUES gives the values of a new row."},
  {"type": "quiz", "ask": "What should you run after a change to see what happened?",
   "options": ["A check query with SELECT", "The same statement again", "Another UPDATE", "DELETE FROM"], "answer": 0,
   "explain": "A SELECT with the same WHERE shows the rows you changed. Running the statement again could change the data twice."},
  {"type": "fill", "ask": "Complete the statement that adds one row to the games table.",
   "code": L("[[INSERT]] INTO games", "[[VALUES]] (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');"),
   "extra": ["ADD", "SET", "UPDATE"],
   "explain": "INSERT INTO names the table, and VALUES gives the facts."},
  {"type": "fill", "ask": "Complete the statement that removes one customer.",
   "code": L("[[DELETE]] FROM customers", "[[WHERE]] customer_id = 13;"),
   "extra": ["REMOVE", "SET"],
   "explain": "DELETE FROM and the table name, then WHERE picks the row."},
  {"type": "code", "title": "Project: Run the shop for a day", "project": True,
   "html": "<p>It is a busy day at the Pixel Games Shop. Do these eight jobs, one statement for each, and check the last one.</p><ol>"
           "<li><strong>New game.</strong> Add game <strong>41</strong>, Star Tiles, Puzzle, Phone, price 6.99, stock 20, released 2026-12-01.</li>"
           "<li><strong>New customer.</strong> Add Tara Singh, tara.singh@example.com, city Seaview, joined 2026-12-21. Name the columns and leave out customer_id.</li>"
           "<li><strong>Price cut.</strong> Garden Club (game 4) now costs 39.99.</li>"
           "<li><strong>Restock.</strong> Add 25 to the stock of Ocean Dash (game 39).</li>"
           "<li><strong>Moved house.</strong> Dev Brown (customer 9) now lives in Seaview.</li>"
           "<li><strong>Remove a game.</strong> Remove Lava Builder (game 29). Nobody ever bought it.</li>"
           "<li><strong>Remove a customer.</strong> Remove Jack Rossi (customer 13). He never ordered.</li>"
           "<li><strong>Check.</strong> Make it your last statement: count the games, with a column called <strong>games</strong>.</li></ol>"
           "<p>Put a comment above each job. Check each statement's rows-changed number.</p>",
   "starter": L("-- 1: new game", "-- 2: new customer", "-- 3: price cut", "-- 4: restock", "-- 5: moved house", "-- 6: remove a game", "-- 7: remove a customer", "-- 8: check"),
   "hint": "Use INSERT INTO twice, UPDATE three times and DELETE FROM twice, each with the right WHERE. For job 8: SELECT COUNT(*) AS games FROM games;",
   "checks": [peek("SELECT * FROM games WHERE game_id = 41", "Job 1: the new game is in the games table", "Add game 41: Star Tiles, Puzzle, Phone, 6.99, 20, 2026-12-01."),
              peek("SELECT * FROM customers WHERE customer_id > 25", "Job 2: the new customer is in the customers table", "Add Tara Singh with the named columns. She gets customer_id 26."),
              peek("SELECT price FROM games WHERE game_id = 4", "Job 3: Garden Club costs 39.99", "Set the price of game 4 to 39.99, with WHERE game_id = 4."),
              peek("SELECT stock FROM games WHERE game_id = 39", "Job 4: Ocean Dash has 25 more in stock", "Use SET stock = stock + 25 with WHERE game_id = 39."),
              peek("SELECT city FROM customers WHERE customer_id = 9", "Job 5: Dev Brown lives in Seaview", "Set the city of customer 9 to 'Seaview'."),
              peek("SELECT * FROM games WHERE game_id = 29", "Job 6: Lava Builder is removed", "Remove game 29 with DELETE FROM games WHERE game_id = 29."),
              peek("SELECT * FROM customers WHERE customer_id = 13", "Job 7: Jack Rossi is removed", "Remove customer 13 with DELETE FROM customers WHERE customer_id = 13."),
              GAMES, CUSTS,
              one_col("games"), same("Job 8: the last statement counts the games (40)", "End with SELECT COUNT(*) AS games FROM games; The answer is 40."),
              need("INSERT INTO", 2), need("UPDATE", 3), need("DELETE FROM", 2), RUNS],
   "solution": L("-- 1: new game", "INSERT INTO games", "VALUES (41, 'Star Tiles',", "  'Puzzle', 'Phone', 6.99,", "  20, '2026-12-01');",
                 "-- 2: new customer", "INSERT INTO customers", "  (first_name, last_name,", "  email, city, joined)", "VALUES ('Tara', 'Singh',", "  'tara.singh@example.com',", "  'Seaview', '2026-12-21');",
                 "-- 3: price cut", "UPDATE games", "SET price = 39.99", "WHERE game_id = 4;",
                 "-- 4: restock", "UPDATE games", "SET stock = stock + 25", "WHERE game_id = 39;",
                 "-- 5: moved house", "UPDATE customers", "SET city = 'Seaview'", "WHERE customer_id = 9;",
                 "-- 6: remove a game", "DELETE FROM games", "WHERE game_id = 29;",
                 "-- 7: remove a customer", "DELETE FROM customers", "WHERE customer_id = 13;",
                 "-- 8: check", "SELECT COUNT(*) AS games", "FROM games;")},
 ]})


def test():
    """Every starter fails and every solution passes, marked like js/sql-run.js but with Python's sqlite3 (a quick build check;
    the browser test does the same with the real page). table_state: the check's SELECT is run on the database after the code."""

    def run(sql, queries):
        db = sqlite3.connect(":memory:")
        sqlite3.connect(DB).backup(db)
        last, err, after = None, None, {}
        try:
            for stmt in [s for s in re.split(r";\s*(?:--[^\n]*\n?)?", re.sub(r"--[^\n]*", "", sql)) if s.strip()]:
                cur = db.execute(stmt)
                if cur.description:
                    last = ([d[0] for d in cur.description], cur.fetchall())
        except Exception as e:   # noqa: BLE001
            err = str(e)
        if err is None:
            for q in queries:
                try:
                    after[q] = db.execute(q).fetchall()
                except sqlite3.Error:   # e.g. the table was never made: the page marks this as a fail too
                    after[q] = None
        return last, err, after

    def uses_count(sql, word):
        text = re.sub(r"--[^\n]*", "", sql)
        text = re.sub(r"'[^']*'", "''", text)
        pat = r"\s+".join(re.escape(p) for p in word.split())
        if word[0].isalpha():
            pat = r"\b" + pat + (r"\b" if word[-1].isalnum() or word[-1] == "_" else "")
        return len(re.findall(pat, text, re.I))

    def mark(checks, sql, sol):
        qs = [c["query"] for c in checks if c["type"] == "table_state"]
        mine, merr, mafter = run(sql, qs)
        goal, gerr, gafter = run(sol, qs)
        if gerr:
            print("SOLUTION ERROR", gerr)
        out = []
        for c in checks:
            if c["type"] == "uses":
                out.append(any(uses_count(sql, w) >= c.get("min", 1) for w in c.get("any", [c.get("word")])))
            elif c["type"] == "runs":
                out.append(merr is None)
            elif merr:
                out.append(False)
            elif c["type"] == "table_state":
                a, b = mafter[c["query"]], gafter[c["query"]]
                out.append(a == b if c.get("order") else sorted(a, key=repr) == sorted(b, key=repr))
            elif not mine:
                out.append(False)
            elif c["type"] == "result_equals":
                key = (lambda r: r) if c.get("order") else (lambda r: sorted(r, key=repr))
                out.append(len(mine[0]) == len(goal[0]) and key([tuple(r) for r in mine[1]]) == key([tuple(r) for r in goal[1]]))
            elif c["type"] == "columns_are":
                have, need_ = [x.lower() for x in mine[0]], [x.lower() for x in c["columns"]]
                out.append(have == need_ if c.get("order", True) else sorted(have) == sorted(need_))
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


def check_facts():
    """Facts that the text states, checked against the real data (every number in the lessons is one of these)"""
    db = sqlite3.connect(DB)
    q = lambda s: db.execute(s).fetchall()   # noqa: E731
    want = [
        ("SELECT COUNT(*) FROM games", [(40,)]), ("SELECT COUNT(*) FROM customers", [(25,)]),
        ("SELECT price FROM games WHERE game_id = 1", [(19.99,)]), ("SELECT stock FROM games WHERE game_id = 11", [(3,)]),
        ("SELECT stock FROM games WHERE game_id = 18", [(4,)]), ("SELECT stock FROM games WHERE game_id = 39", [(3,)]),
        ("SELECT COUNT(*) FROM games WHERE platform = 'Console'", [(10,)]), ("SELECT title FROM games WHERE game_id = 29", [("Lava Builder",)]),
        ("SELECT COUNT(*) FROM order_items WHERE game_id = 29", [(0,)]), ("SELECT COUNT(*) FROM orders WHERE customer_id = 13", [(0,)]),
        ("SELECT first_name || ' ' || last_name FROM customers WHERE customer_id = 13", [("Jack Rossi",)]),
        ("SELECT city FROM customers WHERE customer_id = 9", [(None,)]), ("SELECT first_name || ' ' || last_name FROM customers WHERE customer_id = 9", [("Dev Brown",)]),
        ("SELECT first_name || ' ' || last_name FROM customers WHERE customer_id = 2", [("Adam Varga",)]),
        ("SELECT title FROM games WHERE genre = 'Music'", [("Drum Planet",)]), ("SELECT title FROM games WHERE game_id = 4", [("Garden Club",)]),
        ("SELECT title FROM games WHERE game_id = 3", [("Frost Dash",)]), ("SELECT title FROM games WHERE game_id = 39", [("Ocean Dash",)]),
        ("SELECT title FROM games WHERE game_id = 18", [("Ocean Tactics",)]), ("SELECT title FROM games WHERE game_id = 11", [("Bubble Tactics",)]),
        ("SELECT COUNT(*) FROM customers WHERE email IN ('tara.singh@example.com', 'leo.park@example.com', 'adam.v@example.com')", [(0,)]),
        ("SELECT COUNT(*) FROM games WHERE title IN ('Star Tiles', 'Moon Match')", [(0,)]),
        ("SELECT COUNT(*) FROM games WHERE platform = 'Phone'", [(12,)]), ("SELECT title FROM games WHERE game_id = 2", [("Drum Planet",)]),
        ("SELECT title FROM games WHERE game_id = 5", [("Tiny Quest",)]), ("SELECT COUNT(*) FROM games WHERE game_id = 8", [(1,)]),
        ("SELECT title FROM games WHERE game_id = 1", [("Space Racer",)]),
    ]
    bad = 0
    for sql, exp in want:
        if q(sql) != exp:
            bad += 1
            print("FACT", sql, q(sql), "expected", exp)
    print("facts checked:", len(want), "problems:", bad)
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
        sys.exit(1 if (test() + check_facts()) else 0)
    json.dump({"lessons": lessons}, open(SC / "section-6.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-6.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
