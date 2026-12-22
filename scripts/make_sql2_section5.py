"""Builds content/sql-course-2/section-5.json (SQL Intermediate, Section 5 Safe Changes). Run: python3 scripts/make_sql2_section5.py
Same pattern as make_sql2_section4.py. Every lesson uses "shop-small-fk" (set in course.json): the small shop file with foreign keys
switched on. Tables can be changed. Code that makes a table starts with DROP TABLE IF EXISTS, so it can be run again.
Diagrams: scripts/make_sql2_diagrams.py (section_5). Notes: scripts/make_sql2_notes5.py reuses T5, ALT5, REM5 and the tests.
Rules on a learner's table are marked with a "refuses" check: bad rows must be refused and good rows accepted, however the rule is written.
"err" on an example or a predict quiz is the error it should stop with (tested, then left out of the JSON).
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3), that every example
runs (or stops with its planned error), and that the numbers in the text are still true (FACTS)."""
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import MAX, L, same, uses, RUNS   # noqa: E402
from make_sql_section6 import state, peek   # noqa: E402
from make_sql2_section1 import SC2, img   # noqa: E402
from make_sql2_section2 import small_db   # noqa: E402

ALT5 = {
    "rules": "Rules guard a table. The testers table has the rules email UNIQUE and CHECK stars is 5 or less. The row Ana, ana@example.com, 4 follows both rules, so it goes in. The row Bo, ana@example.com, 3 is refused by UNIQUE, because the email is used already. The row Cy, cy@example.com, 9 is refused by CHECK, because 9 is more than 5.",
    "pair": "A two-column UNIQUE rule on customer_id and game_id. The reviews table has the pairs 16 and 1, 16 and 2, and 8 and 1. Customer 16 appears twice and game 1 appears twice, and that is fine. A new row with the pair 16 and 1 is refused, because that pair is already in the table.",
    "fk": "An enforced foreign key. The customers table has rows 1 to 25. A new order for customer 13 is accepted, because customer 13 exists. A new order for customer 999 is refused, because no customer has that number. Deleting customer 16 is refused too, because orders 1 and 58 still point to that customer.",
    "ondelete": "Three choices for ON DELETE. Team 1 has two players, Ada and Ben, and someone deletes team 1. With RESTRICT, the delete is refused: the team and both players stay. With CASCADE, the team is deleted and so are Ada and Ben. With SET NULL, the team is deleted, and Ada and Ben stay with an empty team_id.",
    "tx": "One sale is three changes in a transaction. BEGIN starts it. Step 1 adds a row to orders. Step 2 adds a row to order_items. Step 3 takes 1 from the stock in games. COMMIT saves all three changes together.",
    "rollback": "COMMIT or ROLLBACK. Space Racer costs 19.99. After BEGIN, an UPDATE with no WHERE sets every price to 0. ROLLBACK goes back to BEGIN, and the price is 19.99 again. COMMIT would keep the price of 0, and then ROLLBACK could not bring the old price back.",
    "tools": "Which tool keeps your data safe? To stop an empty value, use NOT NULL. To stop a repeat, use UNIQUE. To stop a silly value, use CHECK. To stop a link to nothing, use a foreign key. To keep changes together, use BEGIN and COMMIT. To undo a mistake before COMMIT, use ROLLBACK.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T5 = {
    "Constraint": {"word": "Constraint", "say": "A rule on a table. SQL refuses data that breaks it.", "eg": "NOT NULL", "mark": "NOT NULL"},
    "UNIQUE": {"word": "UNIQUE", "say": "No two rows can have the same value in this column.", "eg": "email TEXT UNIQUE", "mark": "UNIQUE"},
    "CHECK": {"word": "CHECK", "say": "A test that each new or changed value must pass.", "eg": "CHECK (stars <= 5)", "mark": "CHECK (stars <= 5)"},
    "Two-column UNIQUE": {"word": "Two-column UNIQUE", "say": "The same pair of values cannot be used twice.", "eg": "UNIQUE (customer_id, game_id)", "mark": "customer_id, game_id"},
    "Enforced": {"word": "Enforced", "say": "The rule is switched on, so SQL refuses bad data.", "eg": "customer_id 999: refused", "mark": "refused"},
    "PRAGMA foreign_keys": {"word": "PRAGMA foreign_keys", "say": "Switches foreign key checks on in SQLite.", "eg": "PRAGMA foreign_keys = ON;", "mark": "ON"},
    "ON DELETE": {"word": "ON DELETE", "say": "Says what happens to child rows when the parent row is deleted.", "eg": "ON DELETE CASCADE", "mark": "ON DELETE"},
    "RESTRICT": {"word": "RESTRICT", "say": "Refuses the delete while child rows exist.", "eg": "ON DELETE RESTRICT", "mark": "RESTRICT"},
    "CASCADE": {"word": "CASCADE", "say": "Deletes the child rows too.", "eg": "ON DELETE CASCADE", "mark": "CASCADE"},
    "SET NULL": {"word": "SET NULL", "say": "Keeps the child rows and empties their foreign key.", "eg": "ON DELETE SET NULL", "mark": "SET NULL"},
    "Transaction": {"word": "Transaction", "say": "A group of changes that belong together.", "eg": "BEGIN; ... COMMIT;", "mark": "BEGIN; ... COMMIT;"},
    "BEGIN": {"word": "BEGIN", "say": "Starts a transaction.", "eg": "BEGIN;", "mark": "BEGIN"},
    "COMMIT": {"word": "COMMIT", "say": "Saves all the changes and ends the transaction.", "eg": "COMMIT;", "mark": "COMMIT"},
    "ROLLBACK": {"word": "ROLLBACK", "say": "Undoes every change since BEGIN.", "eg": "ROLLBACK;", "mark": "ROLLBACK"},
    "All or nothing": {"word": "All or nothing", "say": "Every step is saved, or none of them are.", "eg": "order + item + stock", "mark": "order + item + stock"},
}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM5 = {
    1: ["UNIQUE stops the same value being used twice.",
        "CHECK tests a value when you add it and when you change it.",
        "In SQLite, NULL passes both rules. Add NOT NULL if the column must have a value."],
    2: ["An enforced foreign key refuses a row that points at nothing.",
        "You cannot delete a parent row while child rows point to it, unless ON DELETE says what to do.",
        "SQLite needs <code>PRAGMA foreign_keys = ON;</code> each time you connect. In this section it is already on."],
    3: ["With no ON DELETE, SQL refuses the delete, much like RESTRICT.",
        "CASCADE can delete many rows at once, so use it with care.",
        "SET NULL only works if the foreign key column can be empty."],
    4: ["Use a transaction when two or more changes belong together.",
        "BEGIN starts it, and COMMIT saves it.",
        "With no BEGIN, each change is saved straight away."],
    5: ["ROLLBACK undoes every change since BEGIN.",
        "After COMMIT, ROLLBACK cannot undo the changes.",
        "In SQLite, one failed step does not undo the steps before it. Use ROLLBACK to undo them."],
    6: ["Let the table stop bad data with NOT NULL, UNIQUE, CHECK and foreign keys.",
        "Choose what ON DELETE does before you delete a parent row.",
        "BEGIN, check with SELECT, then COMMIT or ROLLBACK."],
}


def need(word, n=1):
    return uses(word, f"Uses {word}" + (f" {n} times" if n > 1 else ""), f"Use <code>{word}</code> in your code" + (f" {n} times." if n > 1 else "."), n=n)


def refuses(label, fail, refuse, allow):
    """The learner's table refuses every statement in refuse because of a rule, and accepts every one in allow (each is undone)"""
    return {"type": "refuses", "label": label, "fail": fail, "refuse": refuse, "allow": allow}


def whole(table):
    return state(table, f"The {table} table is exactly right", f"Check the rows in the {table} table. Press Reset database and try again.")


def drop(*tables):
    return [f"DROP TABLE IF EXISTS {t};" for t in tables]


GAMES, CUSTS, ORDERS, ITEMS = whole("games"), whole("customers"), whole("orders"), whole("order_items")
RESET = "Press <strong>Reset database</strong> before you run your code again, because the change is already made."
AGAIN = "The DROP TABLE lines clear away your last try, so you can run the code again."

TESTERS = L(*drop("testers"), "CREATE TABLE testers (", "  name TEXT NOT NULL,", "  email TEXT UNIQUE,", "  stars INTEGER", "    CHECK (stars <= 5)", ");")
REVIEWS = L(*drop("reviews"), "CREATE TABLE reviews (", "  customer_id INTEGER,", "  game_id INTEGER,", "  stars INTEGER,", "  UNIQUE (", "    customer_id, game_id)", ");")


def teams(rule, key="  team_id INTEGER"):
    """Two linked tables, teams and players, with the ON DELETE rule. Ada and Ben are in team 1, Cleo is in team 2."""
    return L(*drop("players", "teams"), "CREATE TABLE teams (", "  team_id INTEGER PRIMARY KEY,", "  name TEXT", ");",
             "CREATE TABLE players (", "  name TEXT,", key, "    REFERENCES teams(team_id)", *([f"    {rule}"] if rule else []), ");",
             "INSERT INTO teams", "VALUES (1, 'Foxes'),", "  (2, 'Owls');", "INSERT INTO players", "VALUES ('Ada', 1),", "  ('Ben', 1), ('Cleo', 2);")


# One sale: customer 13 buys 1 copy of game 1, Space Racer (stock 12)
ORDER = L("INSERT INTO orders", "VALUES (61, 13, '2026-12-01');")
ITEM = L("INSERT INTO order_items", "VALUES (151, 61, 1, 1);")
STOCK = L("UPDATE games", "SET stock = stock - 1", "WHERE game_id = 1;")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "unique-and-check", "title": "UNIQUE and CHECK",
 "summary": "Give a table rules, so that SQL refuses repeated values and silly numbers before they get in.",
 "steps": [
  {"type": "learn", "title": "Rules that guard a table",
   "html": "<p>The shop asks people to test new games and give them up to 5 stars. What if someone signs up twice, or types 50 stars? One bad row can spoil every total.</p>"
           "<p>You can put a rule on the table. A rule is called a <strong>constraint</strong>. You already know NOT NULL.</p><!--term-->"
           "<p><strong>UNIQUE</strong> stops a repeat. You met it at the end of SQL Basic.</p><!--term-->"
           "<p><strong>CHECK</strong> is new. You write a test, and every value must pass it.</p><!--term-->",
   "terms": [T5["Constraint"], T5["UNIQUE"], T5["CHECK"]],
   "image": img("sql2-table-rules", ALT5["rules"]),
   "code": L(*TESTERS, "INSERT INTO testers", "VALUES ('Ana',", "  'ana@example.com', 4);", "SELECT * FROM testers;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>: Ana goes in, because her row follows every rule.</li><li>The first line clears away your last try, so you can run the code again.</li></ul>",
   "cheat": [{"code": "email TEXT UNIQUE", "say": "No two rows can share an email."}, {"code": "stars INTEGER\n  CHECK (stars <= 5)", "say": "Refuses more than 5 stars."}]},
  {"type": "learn", "title": "Watch SQL say no", "err": "CHECK constraint failed",
   "html": "<p>Now Cy tries to give 9 stars. The test <code>stars &lt;= 5</code> is false for 9, so SQL refuses the row.</p>",
   "code": L(*TESTERS, "INSERT INTO testers", "VALUES ('Cy',", "  'cy@example.com', 9);"),
   "after": "<ul><li>Try it and press Run. Read the yellow box: it names the rule that was broken.</li><li>Change 9 to 5 and run it again. The row goes in.</li><li>CHECK tests changes too. An UPDATE that sets stars to 9 is refused in the same way.</li></ul>",
   "cheat": [{"code": "CHECK constraint failed", "say": "A value did not pass the test."}]},
  {"type": "quiz", "ask": "The table has CHECK (stars <= 5). A row has 4 stars, and an UPDATE tries to change it to 6. What happens?",
   "options": ["SQL refuses the change, and the row keeps 4", "The row changes to 6", "The row changes to 5", "The row is deleted"], "answer": 0,
   "explain": "CHECK tests values when you add them and when you change them. A refused change leaves the row as it was."},
  {"type": "learn", "title": "One review for each game",
   "html": "<p>Customers can review many games, and each game can have many reviews. But one customer should review one game only <strong>once</strong>.</p>"
           "<p>UNIQUE on customer_id alone is too strict: it would allow one review for each customer. The rule must look at <strong>both</strong> columns together. This is a <strong>two-column UNIQUE</strong>.</p><!--term-->"
           "<p>It goes on a line of its own, after the last column.</p>",
   "terms": [T5["Two-column UNIQUE"]],
   "image": img("sql2-unique-pair", ALT5["pair"]),
   "code": L(*REVIEWS, "INSERT INTO reviews", "VALUES (16, 1, 5),", "  (16, 2, 3),", "  (8, 1, 4);", "SELECT * FROM reviews;"),
   "after": "<ul><li>Try it and press Run: 3 reviews. Customer 16 is there twice, for two different games.</li><li>Change <code>(8, 1, 4)</code> to <code>(16, 1, 4)</code> and run it again. The pair 16 and 1 is used already, so SQL refuses it.</li></ul>",
   "cheat": [{"code": "UNIQUE (customer_id, game_id)", "say": "The same pair cannot be used twice."}]},
  {"type": "learn", "title": "NULL gets through",
   "html": "<p>These rules have one gap. NULL means \"not known\", so SQL cannot say that it breaks a rule. In SQLite, NULL passes both UNIQUE and CHECK.</p>",
   "code": L(*TESTERS, "INSERT INTO testers", "VALUES ('Dee', NULL, NULL),", "  ('Eve', NULL, NULL);", "SELECT * FROM testers;"),
   "after": "<ul><li>Try it and press Run: both rows go in, with no email and no stars.</li><li>To close the gap, add NOT NULL: <code>email TEXT NOT NULL UNIQUE</code>.</li></ul>",
   "cheat": [{"code": "email TEXT NOT NULL UNIQUE", "say": "Must have a value, with no repeats."}],
   "remember": REM5[1]},
  {"type": "quiz", "ask": "Each customer can vote once for each game. Which rule do you need?",
   "options": ["UNIQUE (customer_id, game_id)", "customer_id INTEGER UNIQUE", "game_id INTEGER UNIQUE", "CHECK (customer_id = game_id)"], "answer": 0,
   "explain": "The pair must not repeat. UNIQUE on one column alone would allow only one vote for each customer, or one for each game."},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this show? Choose, then run the code to check.",
   "code": L(*REVIEWS, "INSERT INTO reviews", "VALUES (5, 1, 4), (5, 2, 4),", "  (6, 1, 4), (6, 2, 4);", "SELECT * FROM reviews;"),
   "options": ["4", "2", "1", "0, because there is an error"], "answer": 0,
   "explain": "All four pairs are different: 5 and 1, 5 and 2, 6 and 1, 6 and 2. The stars can repeat, because they are not in the rule."},
  {"type": "fill", "ask": "Complete the table so that a code cannot repeat and a price cannot be below 0.",
   "code": L("CREATE TABLE extras (", "  code TEXT [[UNIQUE]],", "  price REAL", "    [[CHECK]] (price >= 0)", ");"),
   "extra": ["WHERE", "DEFAULT", "HAVING"],
   "explain": "UNIQUE stops a repeat. CHECK holds the test, in brackets."},
  {"type": "code", "title": "Spot the bug: no stars at all",
   "html": "<p>Stars should go from <strong>1 to 5</strong>. This table lets in 0 stars, and even -3. Press <strong>Run</strong> to see it, then fix the rule.</p><ul><li>Then change Fay's stars to <strong>1</strong>, so that her row is allowed.</li></ul>",
   "starter": L(*drop("testers"), "CREATE TABLE testers (", "  name TEXT NOT NULL,", "  stars INTEGER", "    CHECK (stars <= 5)", ");", "INSERT INTO testers", "VALUES ('Fay', 0);", "SELECT * FROM testers;"),
   "hint": "Use CHECK (stars BETWEEN 1 AND 5), then change the 0 in the INSERT to 1.",
   "checks": [refuses("The table refuses 0, -3 and 6 stars, and accepts 1 to 5", "Your rule should allow 1, 2, 3, 4 and 5, and nothing else.",
                      [f"INSERT INTO testers (name, stars) VALUES ('x', {n})" for n in (0, -3, 6)], [f"INSERT INTO testers (name, stars) VALUES ('x', {n})" for n in (1, 3, 5)]),
              same("Shows Fay with 1 star", "Change Fay's stars to 1, and keep the SELECT."), need("CHECK"), RUNS],
   "solution": L(*drop("testers"), "CREATE TABLE testers (", "  name TEXT NOT NULL,", "  stars INTEGER", "    CHECK (", "      stars BETWEEN 1 AND 5)", ");", "INSERT INTO testers", "VALUES ('Fay', 1);", "SELECT * FROM testers;")},
  {"type": "code", "title": "Your turn: gift vouchers",
   "html": "<p>Make a table called <strong>vouchers</strong> with two columns.</p><ul><li><strong>code</strong>: TEXT. It must have a value, and it cannot repeat.</li><li><strong>amount</strong>: INTEGER. It must be <strong>5 or more</strong>.</li></ul>",
   "starter": L(*drop("vouchers"), "-- Make vouchers"),
   "hint": "CREATE TABLE vouchers (code TEXT NOT NULL UNIQUE, amount INTEGER CHECK (amount >= 5));",
   "checks": [{"type": "schema_has", "table": "vouchers", "columns": ["code", "amount"], "label": "vouchers has the columns code and amount", "fail": "Make a table called <code>vouchers</code> with <code>code</code> and <code>amount</code>."},
              refuses("A code must have a value and cannot repeat", "Put <code>NOT NULL UNIQUE</code> after <code>code TEXT</code>.",
                      ["INSERT INTO vouchers (code, amount) VALUES ('A1', 10), ('A1', 20)", "INSERT INTO vouchers (code, amount) VALUES (NULL, 10)"], ["INSERT INTO vouchers (code, amount) VALUES ('A1', 10), ('B2', 10)"]),
              refuses("The amount must be 5 or more", "Add <code>CHECK (amount &gt;= 5)</code> to the amount column.",
                      ["INSERT INTO vouchers (code, amount) VALUES ('A1', 4)"], ["INSERT INTO vouchers (code, amount) VALUES ('A1', 5)", "INSERT INTO vouchers (code, amount) VALUES ('A1', 500)"]), RUNS],
   "solution": L(*drop("vouchers"), "-- Make vouchers", "CREATE TABLE vouchers (", "  code TEXT NOT NULL UNIQUE,", "  amount INTEGER", "    CHECK (amount >= 5)", ");")},
  {"type": "code", "title": "Your turn: one vote each",
   "html": "<p>The shop is choosing its game of the year. Make a table called <strong>votes</strong>.</p><ul><li>The columns are <strong>customer_id</strong> and <strong>game_id</strong>, both INTEGER.</li><li>A customer can vote for many games, but only <strong>once</strong> for each game.</li></ul>",
   "starter": L(*drop("votes"), "-- Make votes"),
   "hint": "After the two columns, add a comma and then UNIQUE (customer_id, game_id)",
   "checks": [{"type": "schema_has", "table": "votes", "columns": ["customer_id", "game_id"], "label": "votes has the columns customer_id and game_id", "fail": "Make a table called <code>votes</code> with <code>customer_id</code> and <code>game_id</code>."},
              refuses("The same pair is refused, and different pairs go in", "Put one rule on both columns: <code>UNIQUE (customer_id, game_id)</code>.",
                      ["INSERT INTO votes (customer_id, game_id) VALUES (1, 7), (1, 7)"], ["INSERT INTO votes (customer_id, game_id) VALUES (1, 7), (1, 8), (2, 7)"]), RUNS],
   "solution": L(*drop("votes"), "-- Make votes", "CREATE TABLE votes (", "  customer_id INTEGER,", "  game_id INTEGER,", "  UNIQUE (", "    customer_id, game_id)", ");")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "foreign-keys-that-work", "title": "Foreign Keys That Work",
 "summary": "Switch foreign keys on, and see SQL refuse an order for a customer who does not exist.",
 "steps": [
  {"type": "learn", "title": "No customer, no order", "err": "FOREIGN KEY constraint failed",
   "html": "<p>In SQL Basic you added an order for customer 999. No customer has that number, but the order went in, and it became an orphan row.</p>"
           "<p>In this section the foreign keys are <strong>enforced</strong>. The same INSERT now stops with an error.</p><!--term-->",
   "terms": [T5["Enforced"]],
   "image": img("sql2-foreign-key-on", ALT5["fk"]),
   "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-01');"),
   "after": "<ul><li>Click <strong>Try it</strong> and press <strong>Run</strong>. Read the yellow box.</li><li>Change 999 to 13 and run it again. Customer 13 is Jack, so the order goes in.</li></ul>",
   "cheat": [{"code": "FOREIGN KEY constraint failed", "say": "A key points to a row that is not there."}]},
  {"type": "learn", "title": "The switch in SQLite",
   "html": "<p>SQLite keeps foreign key checks <strong>off</strong> until you ask for them. If you use SQLite at home, run this line first, each time you connect to your database:</p>"
           "<p><code>PRAGMA foreign_keys = ON;</code></p><!--term-->"
           "<ul><li>In this section the switch is already on. The editor does not let you use PRAGMA.</li><li>MySQL, PostgreSQL and SQL Server check foreign keys without a switch.</li></ul>",
   "terms": [T5["PRAGMA foreign_keys"]],
   "cheat": [{"code": "PRAGMA foreign_keys = ON;", "say": "For SQLite at home. Run it each time you connect."}]},
  {"type": "quiz", "ask": "You use SQLite at home, and an order for customer 999 goes in with no error. What is the most likely reason?",
   "options": ["Foreign key checks are switched off", "The orders table has no primary key", "999 is too big for INTEGER", "The customers table is full"], "answer": 0,
   "explain": "SQLite checks foreign keys only after PRAGMA foreign_keys = ON."},
  {"type": "learn", "title": "Parents are protected", "err": "FOREIGN KEY constraint failed",
   "html": "<p>The rule works in the other direction too. Vera is customer 16, and she has 2 orders. If you delete Vera, her orders point at nothing. So SQL refuses.</p>",
   "code": L("DELETE FROM customers", "WHERE customer_id = 16;"),
   "after": "<ul><li>Try it and press Run: SQL says that other rows still point to this one.</li><li>Change 16 to 13. Jack has no orders, so he can be deleted.</li><li>To remove a customer with orders, delete the child rows first.</li></ul>",
   "cheat": [{"code": "order_items, orders, customers", "say": "Delete the child rows first and the parent last."}],
   "remember": REM5[2]},
  {"type": "quiz", "ask": "You want to delete one order. Which rows must you delete first?",
   "options": ["Its rows in order_items", "Its customer", "The games in it", "All the other orders"], "answer": 0,
   "explain": "The rows in order_items point to the order, so they are its child rows. The customer is the order's parent, and can stay."},
  {"type": "quiz", "predict": True, "ask": "Predict: Jack is customer 13 and has no orders. What number will this show? Choose, then run the code to check.",
   "code": L("DELETE FROM customers", "WHERE customer_id = 13;", "SELECT COUNT(*)", "FROM customers;"),
   "options": ["24", "25", "0", "No number, because there is an error"], "answer": 0,
   "explain": "No order points to Jack, so SQL allows the delete. There were 25 customers, and now there are 24."},
  {"type": "fill", "ask": "Complete the table so that each repair must be for a real game.",
   "code": L("CREATE TABLE repairs (", "  problem TEXT,", "  game_id INTEGER", "    [[REFERENCES]]", "    games([[game_id]])", ");"),
   "extra": ["UNIQUE", "problem", "CHECK"],
   "explain": "REFERENCES makes game_id a foreign key. It points to the primary key of games."},
  {"type": "code", "title": "Spot the bug: the order that will not go in",
   "html": "<p>This order is for Grace, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p><ul><li>Find Grace's number in the customers table.</li></ul>",
   "starter": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (52, '2026-12-01');"),
   "hint": "Run SELECT * FROM customers WHERE first_name = 'Grace'; Her customer_id is 25, not 52.",
   "checks": [ORDERS, need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (25, '2026-12-01');")},
  {"type": "code", "title": "Your turn: goodbye, Vera",
   "html": "<p>Vera is customer <strong>16</strong>. She wants the shop to delete everything about her. Her orders are <strong>1</strong> and <strong>58</strong>.</p><ol><li>Delete the order_items rows for orders 1 and 58.</li><li>Delete her orders.</li><li>Delete Vera from customers.</li></ol><p>" + RESET + "</p>",
   "starter": L("-- 1: her order items", "-- 2: her orders", "-- 3: Vera"),
   "hint": "DELETE FROM order_items WHERE order_id IN (1, 58); then DELETE FROM orders WHERE customer_id = 16; then DELETE FROM customers WHERE customer_id = 16;",
   "checks": [ITEMS, ORDERS, CUSTS, need("DELETE FROM", 3), RUNS],
   "solution": L("-- 1: her order items", "DELETE FROM order_items", "WHERE order_id IN (1, 58);", "-- 2: her orders", "DELETE FROM orders", "WHERE customer_id = 16;", "-- 3: Vera", "DELETE FROM customers", "WHERE customer_id = 16;")},
  {"type": "code", "title": "Your turn: a wish list",
   "html": "<p>Make a table called <strong>wishes</strong> for games that people hope to get.</p><ul><li><strong>person</strong> is TEXT.</li><li><strong>game_id</strong> is an INTEGER that references the key of games.</li><li>Then add one wish: <strong>Noor</strong> would like game <strong>5</strong>.</li></ul>",
   "starter": L(*drop("wishes"), "-- Make wishes", "-- Add Noor's wish"),
   "hint": "game_id INTEGER REFERENCES games(game_id) in the CREATE TABLE. Then INSERT INTO wishes VALUES ('Noor', 5);",
   "checks": [refuses("A wish for game 999 is refused, and a wish for game 1 goes in", "Link game_id to the games table with <code>REFERENCES games(game_id)</code>.",
                      ["INSERT INTO wishes (person, game_id) VALUES ('x', 999)"], ["INSERT INTO wishes (person, game_id) VALUES ('x', 1)"]),
              peek("SELECT person, game_id FROM wishes", "Noor's wish is in the table", "Add one row: Noor and game 5."), RUNS],
   "solution": L(*drop("wishes"), "-- Make wishes", "CREATE TABLE wishes (", "  person TEXT,", "  game_id INTEGER", "    REFERENCES games(game_id)", ");", "-- Add Noor's wish", "INSERT INTO wishes", "VALUES ('Noor', 5);")},
 ]})

# ---------- Lesson 3 ----------
DEL1 = L("DELETE FROM teams", "WHERE team_id = 1;")
SHOWP = L("SELECT * FROM players;")
lessons.append({"id": "on-delete-choices", "title": "ON DELETE Choices",
 "summary": "Choose what happens to the child rows when a parent row is deleted: refuse, delete them too, or keep them with an empty key.",
 "steps": [
  {"type": "learn", "title": "What about the children?", "err": "FOREIGN KEY constraint failed",
   "html": "<p>The shop runs a games contest with teams and players. A team leaves. What should happen to its players?</p>"
           "<p>You decide when you make the table. Add <strong>ON DELETE</strong> after REFERENCES, then your choice.</p><!--term-->"
           "<p>The first choice is <strong>RESTRICT</strong>. It refuses to delete a team that still has players.</p><!--term-->",
   "terms": [T5["ON DELETE"], T5["RESTRICT"]],
   "image": img("sql2-on-delete", ALT5["ondelete"]),
   "code": L(*teams("ON DELETE RESTRICT"), *DEL1),
   "after": "<ul><li>Try it and press Run: the delete is refused, because Ada and Ben are in team 1.</li><li>" + AGAIN + " The child table goes first.</li><li>If you leave ON DELETE out, SQL also refuses. Writing RESTRICT makes your choice clear.</li></ul>",
   "cheat": [{"code": "REFERENCES teams(team_id)\n  ON DELETE RESTRICT", "say": "Refuses to delete a team that has players."}]},
  {"type": "learn", "title": "CASCADE: delete them too",
   "html": "<p>A cascade is a waterfall that falls step by step. With <strong>CASCADE</strong>, deleting the team deletes its players too.</p><!--term-->"
           "<p>Use it when the child rows mean nothing without the parent, such as the items in an order.</p>",
   "terms": [T5["CASCADE"]],
   "code": L(*teams("ON DELETE CASCADE"), *DEL1, *SHOWP),
   "after": "<ul><li>Try it and press Run: only Cleo is left.</li><li>Take care: you deleted 1 team, but 3 rows are gone. SQL does not ask you first.</li></ul>",
   "cheat": [{"code": "ON DELETE CASCADE", "say": "Deletes the child rows too."}]},
  {"type": "quiz", "ask": "A customer has 5 orders, and each order has 3 items. Every foreign key uses CASCADE. You delete the customer. How many rows go in all?",
   "options": ["21", "1", "6", "8"], "answer": 0,
   "explain": "1 customer, 5 orders and 15 items: 21 rows. A cascade goes on from table to table."},
  {"type": "learn", "title": "SET NULL: keep them, but empty the key",
   "html": "<p>Perhaps the players want to stay and find a new team. <strong>SET NULL</strong> keeps their rows, and makes team_id empty.</p><!--term-->"
           "<p>The column must be allowed to be empty. If team_id is NOT NULL, SQL refuses the delete.</p>",
   "terms": [T5["SET NULL"]],
   "code": L(*teams("ON DELETE SET NULL"), *DEL1, *SHOWP),
   "after": "<ul><li>Try it and press Run: Ada and Ben are still there, with NULL for their team.</li><li>Cleo is in team 2, so her row does not change.</li></ul>",
   "cheat": [{"code": "ON DELETE SET NULL", "say": "Keeps the child rows with an empty key."}],
   "remember": REM5[3]},
  {"type": "quiz", "ask": "The shop deletes a customer, but it must keep the customer's old reviews. Which choice fits?",
   "options": ["SET NULL", "CASCADE", "RESTRICT", "UNIQUE"], "answer": 0,
   "explain": "SET NULL keeps each review and empties its customer_id. CASCADE would delete the reviews, and RESTRICT would stop you deleting the customer."},
  {"type": "quiz", "predict": True, "ask": "Predict: this time team 2 is deleted. How many players will be left? Choose, then run the code to check.",
   "code": L(*teams("ON DELETE CASCADE"), "DELETE FROM teams", "WHERE team_id = 2;", *SHOWP),
   "options": ["2", "1", "3", "0"], "answer": 0,
   "explain": "Only Cleo is in team 2, so only Cleo goes. Ada and Ben are left."},
  {"type": "fill", "ask": "Complete the table so that deleting a game deletes its photos too.",
   "code": L("CREATE TABLE photos (", "  file TEXT,", "  game_id INTEGER", "    REFERENCES games(game_id)", "    ON [[DELETE]]", "    [[CASCADE]]", ");"),
   "extra": ["RESTRICT", "UPDATE", "SET NULL"],
   "explain": "ON DELETE says when, and CASCADE says what to do: delete the child rows too."},
  {"type": "code", "title": "Spot the bug: the team that will not go",
   "html": "<p>The players should stay when team 1 is deleted, with an empty team_id. But the delete stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p><ul><li>" + AGAIN + "</li></ul>",
   "starter": L(*teams("ON DELETE SET NULL", "  team_id INTEGER NOT NULL"), *DEL1, *SHOWP),
   "hint": "SET NULL needs a column that can be empty. Take NOT NULL off team_id in the players table.",
   "checks": [same("Shows all 3 players, two of them with no team", "Keep ON DELETE SET NULL, and let team_id be empty."),
              peek("SELECT * FROM teams", "Only the Owls are left in teams", "Keep the line that deletes team 1."), need("SET NULL"), RUNS],
   "solution": L(*teams("ON DELETE SET NULL"), *DEL1, *SHOWP)},
  {"type": "code", "title": "Your turn: a birthday list",
   "html": "<p>The shop keeps a list of birthdays. If a customer is deleted, their birthday should be deleted too.</p><ul><li>Add the missing <strong>ON DELETE</strong> choice to the table.</li><li>Then delete <strong>Jack</strong>, customer <strong>13</strong>, from customers.</li></ul><p>" + RESET + "</p>",
   "starter": L("CREATE TABLE birthdays (", "  day TEXT,", "  customer_id INTEGER", "    REFERENCES customers", "      (customer_id)", ");", "INSERT INTO birthdays", "VALUES ('4 May', 13),", "  ('9 June', 16);", "-- Delete Jack"),
   "hint": "Put ON DELETE CASCADE after (customer_id), before the closing bracket. Then DELETE FROM customers WHERE customer_id = 13;",
   "checks": [peek("SELECT day, customer_id FROM birthdays", "Jack's birthday is gone, and 9 June is still there", "Use <code>ON DELETE CASCADE</code>, then delete customer 13."), CUSTS, need("CASCADE"), RUNS],
   "solution": L("CREATE TABLE birthdays (", "  day TEXT,", "  customer_id INTEGER", "    REFERENCES customers", "      (customer_id)", "    ON DELETE CASCADE", ");", "INSERT INTO birthdays", "VALUES ('4 May', 13),", "  ('9 June', 16);", "-- Delete Jack", "DELETE FROM customers", "WHERE customer_id = 13;")},
  {"type": "code", "title": "Your turn: keep the posters",
   "html": "<p>Make a table called <strong>posters</strong>. If the shop stops selling a game, it still keeps the poster.</p><ol><li>The columns are <strong>name</strong>, TEXT, and <strong>game_id</strong>, an INTEGER that references games. Choose the right ON DELETE.</li><li>Add two posters: <strong>Lava</strong> for game 29, and <strong>Racer</strong> for game 1.</li><li>Delete game <strong>29</strong> from games. It has never been sold, so nothing else points to it.</li></ol><p>" + RESET + "</p>",
   "starter": L("-- 1: make posters", "-- 2: add two posters", "-- 3: delete game 29"),
   "hint": "game_id INTEGER REFERENCES games(game_id) ON DELETE SET NULL. Then INSERT INTO posters VALUES ('Lava', 29), ('Racer', 1); Then DELETE FROM games WHERE game_id = 29;",
   "checks": [peek("SELECT name, game_id FROM posters ORDER BY name", "Lava has no game now, and Racer still has game 1", "Use <code>ON DELETE SET NULL</code>, add both posters, then delete game 29."), GAMES, need("SET NULL"), RUNS],
   "solution": L("-- 1: make posters", "CREATE TABLE posters (", "  name TEXT,", "  game_id INTEGER", "    REFERENCES games(game_id)", "    ON DELETE SET NULL", ");", "-- 2: add two posters", "INSERT INTO posters", "VALUES ('Lava', 29),", "  ('Racer', 1);", "-- 3: delete game 29", "DELETE FROM games", "WHERE game_id = 29;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "begin-and-commit", "title": "BEGIN and COMMIT",
 "summary": "Group the changes that belong together into one transaction, and save them all at once.",
 "steps": [
  {"type": "learn", "title": "One sale, three changes",
   "html": "<p>Jack buys a copy of Space Racer. The shop must make three changes: add an order, add an order item, and take 1 from the stock.</p>"
           "<p>What if the power goes off after the first change? The shop has an order with nothing in it. To stop this, put the changes in a <strong>transaction</strong>.</p><!--term-->"
           "<p><strong>BEGIN</strong> starts the transaction, and <strong>COMMIT</strong> saves every change in it.</p><!--term--><!--term-->",
   "terms": [T5["Transaction"], T5["BEGIN"], T5["COMMIT"]],
   "image": img("sql2-transaction", ALT5["tx"]),
   "code": L("BEGIN;", *ORDER, *ITEM, *STOCK, "COMMIT;", "SELECT title, stock", "FROM games", "WHERE game_id = 1;"),
   "after": "<ul><li>Try it and press Run: Space Racer had 12 in stock, and now it has 11.</li><li>If you run it again, order 61 is already there, so you get an error. Press <strong>Reset database</strong> first.</li></ul>",
   "cheat": [{"code": "BEGIN;\n...\nCOMMIT;", "say": "Saves all the changes in between, together."}]},
  {"type": "quiz", "ask": "Which job needs a transaction?",
   "options": ["Taking money from one account and adding it to another", "Showing every game in A to Z order", "Counting the customers in each city", "Finding the dearest game"], "answer": 0,
   "explain": "Those two changes belong together: if only one happens, money is lost. The other jobs only read data, so they change nothing."},
  {"type": "learn", "title": "Not saved until COMMIT",
   "html": "<p>Between BEGIN and COMMIT, <strong>you</strong> can see your changes. But they are not saved yet, and other people who use the database cannot see them.</p>"
           "<p>This code has no COMMIT, so the transaction stays open.</p>",
   "code": L("BEGIN;", "UPDATE games", "SET stock = 50", "WHERE game_id = 30;", "SELECT title, stock", "FROM games", "WHERE game_id = 30;"),
   "after": "<ul><li>Try it and press Run. Under the result, the editor tells you that the transaction is still open.</li><li>Now delete all the code, type only <code>COMMIT;</code> and press Run. The change is saved.</li><li>If you leave BEGIN out, SQL saves each change as soon as it runs.</li><li>In SQL Server, write BEGIN TRANSACTION. In MySQL, you can write START TRANSACTION.</li></ul>",
   "cheat": [{"code": "COMMIT;", "say": "Saves the changes in the open transaction."}],
   "remember": REM5[4]},
  {"type": "quiz", "ask": "You run BEGIN and an UPDATE. Then your computer loses power before COMMIT. What is in the database when it starts again?",
   "options": ["The old values", "The new values", "Half of the new values", "An empty table"], "answer": 0,
   "explain": "Changes in a transaction are not saved until COMMIT. With no COMMIT, the database goes back to how it was before BEGIN."},
  {"type": "quiz", "predict": True, "ask": "Predict: the shop starts with 60 orders. What number will this show? Choose, then run the code to check.",
   "code": L("BEGIN;", "INSERT INTO orders", "VALUES (61, 5, '2026-12-01');", "INSERT INTO orders", "VALUES (62, 6, '2026-12-01');", "COMMIT;", "SELECT COUNT(*) FROM orders;"),
   "options": ["62", "61", "60", "2"], "answer": 0,
   "explain": "COMMIT saves both new orders, so there are 60 + 2 = 62."},
  {"type": "fill", "ask": "Complete the transaction that moves 10 points from one player to another.",
   "code": L("[[BEGIN]];", "UPDATE scores", "SET points = points - 10", "WHERE player_id = 1;", "[[UPDATE]] scores", "SET points = points + 10", "WHERE player_id = 2;", "[[COMMIT]];"),
   "extra": ["END IF", "INSERT", "SELECT"],
   "explain": "BEGIN starts it, the two UPDATE statements move the points, and COMMIT saves them together."},
  {"type": "code", "title": "Spot the bug: the wrong way round",
   "html": "<p>Two games get new prices, and both changes should be saved together. The code stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("COMMIT;", "UPDATE games", "SET price = 9.99", "WHERE game_id = 3;", "UPDATE games", "SET price = 9.99", "WHERE game_id = 17;", "BEGIN;"),
   "hint": "BEGIN goes first and COMMIT goes last. Swap them.",
   "checks": [GAMES, uses("BEGIN", "Uses BEGIN", "Start the transaction with <code>BEGIN</code>."), uses("COMMIT", "Uses COMMIT", "Save the changes with <code>COMMIT</code>."), RUNS],
   "solution": L("BEGIN;", "UPDATE games", "SET price = 9.99", "WHERE game_id = 3;", "UPDATE games", "SET price = 9.99", "WHERE game_id = 17;", "COMMIT;")},
  {"type": "code", "title": "Your turn: Sofia's order",
   "html": "<p>Sofia is customer <strong>8</strong>. She buys <strong>2 copies</strong> of game <strong>5</strong> on <strong>2026-12-01</strong>. Make the three changes in one transaction.</p><ol><li>Add order <strong>61</strong>.</li><li>Add order item <strong>151</strong>. Its columns are item_id, order_id, game_id and quantity.</li><li>Take <strong>2</strong> from the stock of game 5.</li></ol><p>" + RESET + "</p>",
   "starter": L("BEGIN;", "-- 1: the order", "-- 2: the order item", "-- 3: the stock"),
   "hint": "INSERT INTO orders VALUES (61, 8, '2026-12-01'); then INSERT INTO order_items VALUES (151, 61, 5, 2); then UPDATE games SET stock = stock - 2 WHERE game_id = 5; then COMMIT;",
   "checks": [ORDERS, ITEMS, GAMES, need("BEGIN"), need("COMMIT"), RUNS],
   "solution": L("BEGIN;", "-- 1: the order", "INSERT INTO orders", "VALUES (61, 8, '2026-12-01');", "-- 2: the order item", "INSERT INTO order_items", "VALUES (151, 61, 5, 2);", "-- 3: the stock", "UPDATE games", "SET stock = stock - 2", "WHERE game_id = 5;", "COMMIT;")},
  {"type": "code", "title": "Your turn: a return",
   "html": "<p>Vera sends back order <strong>58</strong>. It has one line: <strong>2 copies</strong> of game <strong>36</strong>. In one transaction:</p><ol><li>Put the 2 copies back into the stock of game 36.</li><li>Delete the order's row in order_items.</li><li>Delete the order.</li></ol><ul><li>Delete the child row before its parent.</li><li>" + RESET + "</li></ul>",
   "starter": L("-- Order 58 comes back"),
   "hint": "BEGIN; then UPDATE games SET stock = stock + 2 WHERE game_id = 36; then DELETE FROM order_items WHERE order_id = 58; then DELETE FROM orders WHERE order_id = 58; then COMMIT;",
   "checks": [GAMES, ITEMS, ORDERS, need("BEGIN"), need("COMMIT"), RUNS],
   "solution": L("-- Order 58 comes back", "BEGIN;", "UPDATE games", "SET stock = stock + 2", "WHERE game_id = 36;", "DELETE FROM order_items", "WHERE order_id = 58;", "DELETE FROM orders", "WHERE order_id = 58;", "COMMIT;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "rollback", "title": "ROLLBACK",
 "summary": "Undo a mistake with ROLLBACK, and make sure that a set of changes happens completely or not at all.",
 "steps": [
  {"type": "learn", "title": "An undo button at last",
   "html": "<p>In SQL Basic, an UPDATE with no WHERE changed every row, and there was no undo. Inside a transaction, there is.</p>"
           "<p><strong>ROLLBACK</strong> takes the database back to how it was at BEGIN.</p><!--term-->",
   "terms": [T5["ROLLBACK"]],
   "image": img("sql2-rollback", ALT5["rollback"]),
   "code": L("BEGIN;", "UPDATE games", "SET price = 0;", "SELECT MAX(price) FROM games;", "ROLLBACK;", "SELECT MAX(price) FROM games;"),
   "after": "<ul><li>Try it and press Run. The first result is 0: every game is free!</li><li>The second result is 59.99, because ROLLBACK put all 40 prices back.</li></ul>",
   "cheat": [{"code": "ROLLBACK;", "say": "Undoes every change since BEGIN."}]},
  {"type": "quiz", "ask": "You run BEGIN, three UPDATE statements, then ROLLBACK. What is undone?",
   "options": ["All three updates", "Only the last update", "Only the first update", "Nothing, because there was no error"], "answer": 0,
   "explain": "ROLLBACK goes all the way back to BEGIN, so it undoes every change in the transaction."},
  {"type": "learn", "title": "All or nothing", "err": "FOREIGN KEY constraint failed",
   "html": "<p>A sale should be <strong>all or nothing</strong>: every step is saved, or none of them are.</p><!--term-->"
           "<p>In this sale, step 1 works. Step 2 fails, because there is no game 99. In SQLite, step 1 is <strong>not</strong> undone for you. The transaction is still open, and the new order is waiting in it.</p>",
   "terms": [T5["All or nothing"]],
   "code": L("BEGIN;", *ORDER, "INSERT INTO order_items", "VALUES (151, 61, 99, 1);", "COMMIT;"),
   "after": "<ol><li>Try it and press Run. SQL stops at the error, so it never gets to COMMIT.</li><li>Delete all the code. Type <code>SELECT COUNT(*) FROM orders;</code> and press Run: 61. The half-made order is there.</li><li>Now run only <code>ROLLBACK;</code> and count again: 60. The shop is tidy.</li></ol>",
   "cheat": [{"code": "ROLLBACK;", "say": "After an error, undoes the steps that worked."}]},
  {"type": "learn", "title": "Look, then decide",
   "html": "<p>A transaction lets you look before you save. Use these steps for any big change:</p><ol><li>BEGIN.</li><li>Make the change.</li><li>Check it with SELECT.</li><li>If it is right, COMMIT. If it is wrong, ROLLBACK.</li></ol>",
   "code": L("BEGIN;", "UPDATE games", "SET stock = stock + 10", "WHERE platform = 'PC';", "SELECT title, stock", "FROM games", "WHERE platform = 'PC';"),
   "after": "<ul><li>Try it and press Run: 7 PC games have 10 more in stock. The transaction is still open.</li><li>You decide. Delete the code, then run only <code>COMMIT;</code> or only <code>ROLLBACK;</code></li><li>After COMMIT it is too late for ROLLBACK.</li><li>MySQL cannot undo CREATE TABLE or DROP TABLE like this. It saves them straight away.</li></ul>",
   "cheat": [{"code": "BEGIN;\n-- change\n-- SELECT to check\nCOMMIT; or ROLLBACK;", "say": "Look before you save."}],
   "remember": REM5[5]},
  {"type": "quiz", "ask": "True or false? If you run COMMIT and then see a mistake, ROLLBACK can still undo it.",
   "options": ["True", "False"], "answer": 1,
   "explain": "COMMIT ends the transaction and saves it. ROLLBACK then gives an error, because no transaction is open."},
  {"type": "quiz", "predict": True, "ask": "Predict: order_items has 150 rows. What number will this show? Choose, then run the code to check.",
   "code": L("BEGIN;", "DELETE FROM order_items;", "ROLLBACK;", "SELECT COUNT(*)", "FROM order_items;"),
   "options": ["150", "0", "1", "No number, because there is an error"], "answer": 0,
   "explain": "The DELETE has no WHERE, so it removes every row. ROLLBACK brings all 150 back."},
  {"type": "fill", "ask": "A DELETE removed too many rows. Complete the code to undo it.",
   "code": L("[[BEGIN]];", "DELETE FROM order_items", "WHERE quantity > 0;", "-- Oh no, that is every row", "[[ROLLBACK]];"),
   "extra": ["COMMIT", "SELECT", "RETURN"],
   "explain": "BEGIN starts the transaction, and ROLLBACK goes back to it."},
  {"type": "code", "title": "Spot the bug: saved too soon",
   "html": "<p>This code makes every game free by mistake, then tries to undo it. It stops with an error, and the prices stay at 0. Press <strong>Run</strong>, then fix the bug.</p><ul><li>Press <strong>Reset database</strong> before you run your fixed code.</li></ul>",
   "starter": L("BEGIN;", "UPDATE games", "SET price = 0;", "COMMIT;", "ROLLBACK;", "SELECT MAX(price) FROM games;"),
   "hint": "COMMIT saves the mistake. Take the COMMIT line out.",
   "checks": [same("Shows 59.99 again", "Undo the change before it is saved."), GAMES, need("BEGIN"), need("ROLLBACK"), RUNS],
   "solution": L("BEGIN;", "UPDATE games", "SET price = 0;", "ROLLBACK;", "SELECT MAX(price) FROM games;")},
  {"type": "code", "title": "Your turn: the wrong customers",
   "html": "<p>Quinn, customer <strong>1</strong>, has moved to <strong>Lakeside</strong>. But this UPDATE has no WHERE, so it moves everybody.</p><ol><li>Undo the mistake with ROLLBACK.</li><li>Start a <strong>new</strong> transaction, and move only Quinn.</li><li>Save it.</li></ol>",
   "starter": L("BEGIN;", "UPDATE customers", "SET city = 'Lakeside';", "-- 1: undo it", "-- 2: move only Quinn", "-- 3: save it"),
   "hint": "ROLLBACK; then BEGIN; then UPDATE customers SET city = 'Lakeside' WHERE customer_id = 1; then COMMIT;",
   "checks": [CUSTS, need("ROLLBACK"), need("BEGIN", 2), need("COMMIT"), RUNS],
   "solution": L("BEGIN;", "UPDATE customers", "SET city = 'Lakeside';", "-- 1: undo it", "ROLLBACK;", "-- 2: move only Quinn", "BEGIN;", "UPDATE customers", "SET city = 'Lakeside'", "WHERE customer_id = 1;", "-- 3: save it", "COMMIT;")},
  {"type": "code", "title": "Your turn: only one left",
   "html": "<p>Jack wants <strong>2 copies</strong> of Turbo Club, game <strong>30</strong>. Press <strong>Run</strong> and look at the stock: it goes to -1, so the shop does not have enough.</p><ol><li>Undo the whole sale.</li><li>Jack takes <strong>1 copy</strong> instead. Write the sale again in a new transaction, with order 61 and item 151.</li><li>Save it.</li></ol><p>" + RESET + "</p>",
   "starter": L("BEGIN;", *ORDER, "INSERT INTO order_items", "VALUES (151, 61, 30, 2);", "UPDATE games", "SET stock = stock - 2", "WHERE game_id = 30;", "SELECT title, stock", "FROM games", "WHERE game_id = 30;", "-- 1: undo the sale", "-- 2: sell 1 copy", "-- 3: save it"),
   "hint": "Write ROLLBACK; then BEGIN; Then copy the two INSERT statements and the UPDATE, and change each 2 copies to 1. End with COMMIT;",
   "checks": [ORDERS, ITEMS, GAMES, need("ROLLBACK"), need("COMMIT"), RUNS],
   "solution": L("BEGIN;", *ORDER, "INSERT INTO order_items", "VALUES (151, 61, 30, 2);", "UPDATE games", "SET stock = stock - 2", "WHERE game_id = 30;", "SELECT title, stock", "FROM games", "WHERE game_id = 30;", "-- 1: undo the sale", "ROLLBACK;", "-- 2: sell 1 copy", "BEGIN;", *ORDER,
                 "INSERT INTO order_items", "VALUES (151, 61, 30, 1);", "UPDATE games", "SET stock = stock - 1", "WHERE game_id = 30;", "-- 3: save it", "COMMIT;")},
 ]})

# ---------- Lesson 6 ----------
GC = "Open a Game Club"
MEMBERS = L("CREATE TABLE members (", "  member_id INTEGER", "    PRIMARY KEY,", "  customer_id INTEGER", "    NOT NULL UNIQUE", "    REFERENCES customers", "      (customer_id)", "    ON DELETE CASCADE,", "  points INTEGER NOT NULL", "    CHECK (points >= 0)", ");")
THREE = L("INSERT INTO members", "VALUES (1, 16, 50),", "  (2, 8, 30), (3, 13, 10);")
PRIZES = L("CREATE TABLE prizes (", "  name TEXT NOT NULL,", "  member_id INTEGER", "    REFERENCES", "      members(member_id)", "    ON DELETE SET NULL", ");")
TWO = L("INSERT INTO prizes", "VALUES ('Poster', 1),", "  ('Mug', 3);")
CLEAR = drop("prizes", "members")
BUILT = L("-- The club so far", *CLEAR, *MEMBERS, *THREE)
MEMROWS = peek("SELECT member_id, customer_id, points FROM members ORDER BY 1", "The members table is exactly right", "Check the member_id, customer_id and points of each member.")
SOFAR = "<ul><li>The first part of the code builds the club so far. Leave it as it is, and write your code at the end.</li></ul>"
ADDM = "INSERT INTO members (member_id, customer_id, points) VALUES "
lessons.append({"id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
 "summary": "Check what you know about safe changes, then build a club with tables that look after themselves in Open a Game Club.",
 "steps": [
  {"type": "learn", "title": "Section 5 review",
   "html": "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer eight quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Do the section project: Open a Game Club.</li></ol><p>Look at the picture to help you choose the right tool.</p>",
   "image": img("sql2-safe-tools", ALT5["tools"]), "remember": REM5[6]},
  {"type": "quiz", "ask": "What is a constraint?",
   "options": ["A rule on a table", "A copy of a table", "A slow query", "A kind of join"], "answer": 0, "explain": "SQL refuses data that breaks a constraint."},
  {"type": "quiz", "ask": "Which rule stops a stock number below 0?",
   "options": ["CHECK (stock >= 0)", "UNIQUE (stock)", "stock NOT NULL", "WHERE stock >= 0"], "answer": 0, "explain": "CHECK holds a test. UNIQUE only stops repeats, and NOT NULL only stops empty values."},
  {"type": "quiz", "ask": "True or false? In SQLite, two rows can both have NULL in a UNIQUE column.",
   "options": ["True", "False"], "answer": 0, "explain": "NULL passes the rule. Add NOT NULL if every row must have a value."},
  {"type": "quiz", "ask": "An enforced foreign key refuses an order for customer 999. Why?",
   "options": ["There is no customer 999", "Customer 999 has too many orders", "999 is used twice", "The order has no date"], "answer": 0, "explain": "A foreign key must point to a real row in the parent table."},
  {"type": "quiz", "ask": "Which ON DELETE choice deletes the child rows too?",
   "options": ["CASCADE", "RESTRICT", "SET NULL", "COMMIT"], "answer": 0, "explain": "RESTRICT refuses the delete, and SET NULL keeps the child rows with an empty key."},
  {"type": "quiz", "ask": "What does COMMIT do?",
   "options": ["Saves the changes and ends the transaction", "Starts a transaction", "Undoes the last change", "Checks for bad data"], "answer": 0, "explain": "BEGIN starts it, COMMIT saves it and ROLLBACK undoes it."},
  {"type": "quiz", "ask": "Step 2 of 3 fails in an open SQLite transaction. What should you do to leave no half-made changes?",
   "options": ["Run ROLLBACK", "Run COMMIT", "Run BEGIN again and again", "Drop the table"], "answer": 0, "explain": "Step 1 is still waiting in the transaction. ROLLBACK undoes it, but COMMIT would save it."},
  {"type": "quiz", "ask": "What is the safest order for a big change?",
   "options": ["BEGIN, change, SELECT, COMMIT", "Change, BEGIN, COMMIT, SELECT", "BEGIN, COMMIT, change, SELECT", "SELECT, change, ROLLBACK, BEGIN"], "answer": 0, "explain": "Look at the change with SELECT before you save it. If it is wrong, use ROLLBACK in place of COMMIT."},
  {"type": "fill", "ask": "Complete the table. Each ticket is for a real customer, and it goes when the customer goes.",
   "code": L("CREATE TABLE tickets (", "  seat TEXT [[UNIQUE]],", "  customer_id INTEGER", "    [[REFERENCES]] customers", "      (customer_id)", "    ON DELETE [[CASCADE]]", ");"),
   "extra": ["CHECK", "SET NULL", "JOIN"], "explain": "No two tickets have the same seat. REFERENCES makes the link, and CASCADE deletes the tickets with the customer."},
  {"type": "fill", "ask": "Complete the code: try a change, look at it, then undo it.",
   "code": L("[[BEGIN]];", "UPDATE games", "SET stock = 0;", "[[SELECT]] title, stock", "FROM games;", "[[ROLLBACK]];"),
   "extra": ["COMMIT", "INSERT", "CHECK"], "explain": "Nothing is saved, because ROLLBACK goes back to BEGIN."},
  {"type": "code", "title": f"{GC} 1 of 6: the members table", "project": True,
   "html": "<p>The shop is opening a club, and you will build its tables. Make a table called <strong>members</strong> with three columns.</p>"
           "<ul><li><strong>member_id</strong>: INTEGER, the primary key.</li><li><strong>customer_id</strong>: INTEGER. It must have a value, and it cannot repeat. It references customers, and the member is deleted when the customer is deleted.</li><li><strong>points</strong>: INTEGER. It must have a value, and it cannot be below 0.</li></ul>",
   "starter": L(*CLEAR, "-- Make members"),
   "hint": "customer_id INTEGER NOT NULL UNIQUE REFERENCES customers(customer_id) ON DELETE CASCADE, then points INTEGER NOT NULL CHECK (points >= 0)",
   "checks": [{"type": "schema_has", "table": "members", "columns": ["member_id", "customer_id", "points"], "label": "members has the three columns", "fail": "Make <code>members</code> with <code>member_id</code>, <code>customer_id</code> and <code>points</code>."},
              refuses("Each customer can join only once, and customer_id cannot be empty", "Put <code>NOT NULL UNIQUE</code> on customer_id.", [ADDM + "(1, 16, 5), (2, 16, 5)", ADDM + "(1, NULL, 5)"], [ADDM + "(1, 16, 5), (2, 8, 5)"]),
              refuses("A member must be a real customer", "Link customer_id to the customers table with REFERENCES.", [ADDM + "(1, 999, 5)"], [ADDM + "(1, 13, 5)"]),
              refuses("Points must have a value, and cannot be below 0", "Add <code>NOT NULL</code> and <code>CHECK (points &gt;= 0)</code> to points.", [ADDM + "(1, 16, -1)", ADDM + "(1, 16, NULL)"], [ADDM + "(1, 16, 0)"]),
              peek("SELECT upper(\"on_delete\") FROM pragma_foreign_key_list('members')", "Deleting a customer deletes the member", "Add <code>ON DELETE CASCADE</code> after REFERENCES."),
              peek("SELECT lower(name) FROM pragma_table_info('members') WHERE pk > 0", "member_id is the primary key", "Write <code>PRIMARY KEY</code> after member_id INTEGER."), RUNS],
   "solution": L(*CLEAR, "-- Make members", *MEMBERS)},
  {"type": "code", "title": f"{GC} 2 of 6: the first members", "project": True,
   "html": "<p>Three customers join the club. Add them all.</p><ul><li>Member 1: Vera, customer <strong>16</strong>, with <strong>50</strong> points.</li><li>Member 2: Sofia, customer <strong>8</strong>, with <strong>30</strong> points.</li><li>Member 3: Jack, customer <strong>13</strong>, with <strong>10</strong> points.</li></ul>" + SOFAR,
   "starter": L("-- The club so far", *CLEAR, *MEMBERS, "-- Add three members"),
   "hint": "INSERT INTO members VALUES (1, 16, 50), (2, 8, 30), (3, 13, 10);",
   "checks": [MEMROWS, need("INSERT INTO"), RUNS],
   "solution": L("-- The club so far", *CLEAR, *MEMBERS, "-- Add three members", *THREE)},
  {"type": "code", "title": f"{GC} 3 of 6: the prizes table", "project": True,
   "html": "<p>Members can win prizes. If a member leaves, the club keeps the prize for somebody else.</p>"
           "<ol><li>Make a table called <strong>prizes</strong>. It has <strong>name</strong>, TEXT, which must have a value, and <strong>member_id</strong>, an INTEGER that references members. Choose the right ON DELETE.</li><li>Add two prizes: <strong>Poster</strong> for member 1 and <strong>Mug</strong> for member 3.</li></ol>" + SOFAR,
   "starter": L(*BUILT, "-- 1: make prizes", "-- 2: add two prizes"),
   "hint": "member_id INTEGER REFERENCES members(member_id) ON DELETE SET NULL. Then INSERT INTO prizes VALUES ('Poster', 1), ('Mug', 3);",
   "checks": [refuses("A prize must have a name and a real member", "Put <code>NOT NULL</code> on name, and link member_id to members with REFERENCES.", ["INSERT INTO prizes (name, member_id) VALUES (NULL, 1)", "INSERT INTO prizes (name, member_id) VALUES ('x', 99)"], ["INSERT INTO prizes (name, member_id) VALUES ('x', 2)", "INSERT INTO prizes (name, member_id) VALUES ('x', NULL)"]),
              peek("SELECT upper(\"on_delete\") FROM pragma_foreign_key_list('prizes')", "The prize stays when a member leaves", "Add <code>ON DELETE SET NULL</code> after REFERENCES."),
              peek("SELECT name, member_id FROM prizes ORDER BY name", "The Poster and the Mug are in the table", "Add Poster for member 1 and Mug for member 3."), RUNS],
   "solution": L(*BUILT, "-- 1: make prizes", *PRIZES, "-- 2: add two prizes", *TWO)},
  {"type": "code", "title": f"{GC} 4 of 6: a gift of points", "project": True,
   "html": "<p>Vera gives <strong>20</strong> of her points to Sofia. Vera is member <strong>1</strong> and Sofia is member <strong>2</strong>.</p><ul><li>Use one transaction, so that no points can be lost on the way.</li></ul>" + SOFAR,
   "starter": L(*BUILT, "-- Move 20 points"),
   "hint": "BEGIN; then UPDATE members SET points = points - 20 WHERE member_id = 1; then UPDATE members SET points = points + 20 WHERE member_id = 2; then COMMIT;",
   "checks": [peek("SELECT member_id, points FROM members ORDER BY 1", "Vera has 30 points, Sofia has 50 and Jack still has 10", "Take 20 from member 1 and add 20 to member 2."), need("BEGIN"), need("UPDATE", 2), need("COMMIT"), RUNS],
   "solution": L(*BUILT, "-- Move 20 points", "BEGIN;", "UPDATE members", "SET points = points - 20", "WHERE member_id = 1;", "UPDATE members", "SET points = points + 20", "WHERE member_id = 2;", "COMMIT;")},
  {"type": "code", "title": f"{GC} 5 of 6: undo a mistake", "project": True,
   "html": "<p>Jack used his points, so his total should be 0. But somebody forgot the WHERE, and now everyone has 0 points. The transaction is still open.</p><ol><li>Undo the mistake.</li><li>In a new transaction, set only Jack's points to 0. He is member <strong>3</strong>.</li><li>Save it.</li></ol>" + SOFAR,
   "starter": L(*BUILT, "-- The mistake", "BEGIN;", "UPDATE members", "SET points = 0;", "-- 1: undo it", "-- 2: change only Jack", "-- 3: save it"),
   "hint": "ROLLBACK; then BEGIN; then UPDATE members SET points = 0 WHERE member_id = 3; then COMMIT;",
   "checks": [peek("SELECT member_id, points FROM members ORDER BY 1", "Vera has 50 points, Sofia has 30 and Jack has 0", "Undo the first UPDATE, then change only member 3."), need("ROLLBACK"), need("BEGIN", 2), need("COMMIT"), RUNS],
   "solution": L(*BUILT, "-- The mistake", "BEGIN;", "UPDATE members", "SET points = 0;", "-- 1: undo it", "ROLLBACK;", "-- 2: change only Jack", "BEGIN;", "UPDATE members", "SET points = 0", "WHERE member_id = 3;", "-- 3: save it", "COMMIT;")},
  {"type": "code", "title": f"{GC} 6 of 6: goodbye, Jack", "project": True,
   "html": "<p>Jack closes his account with the shop. Now see your rules at work.</p><ol><li>Delete Jack, customer <strong>13</strong>, from <strong>customers</strong>. Do not touch members or prizes yourself.</li><li>Show every column of <strong>prizes</strong>. The Mug is still there, with no owner.</li></ol>" + SOFAR + "<p>" + RESET + "</p>",
   "starter": L(*BUILT, *PRIZES, *TWO, "-- 1: delete Jack", "-- 2: show the prizes"),
   "hint": "DELETE FROM customers WHERE customer_id = 13; then SELECT * FROM prizes;",
   "checks": [CUSTS, peek("SELECT member_id FROM members ORDER BY 1", "Jack is not a member now", "Delete Jack from customers. CASCADE deletes his row in members."),
              same("Shows both prizes, and the Mug has no owner", "End with <code>SELECT * FROM prizes;</code>"), RUNS],
   "solution": L(*BUILT, *PRIZES, *TWO, "-- 1: delete Jack", "DELETE FROM customers", "WHERE customer_id = 13;", "-- 2: show the prizes", "SELECT * FROM prizes;")},
 ]})

# Numbers the text states, checked by --test: (query, number)
FACTS = [
    ("SELECT COUNT(*) FROM customers", 25), ("SELECT COUNT(*) FROM orders", 60), ("SELECT MAX(order_id) FROM orders", 60), ("SELECT COUNT(*) FROM order_items", 150), ("SELECT MAX(item_id) FROM order_items", 150),
    ("SELECT first_name FROM customers WHERE customer_id = 13", "Jack"), ("SELECT COUNT(*) FROM orders WHERE customer_id = 13", 0), ("SELECT first_name FROM customers WHERE customer_id = 16", "Vera"),
    ("SELECT GROUP_CONCAT(order_id) FROM orders WHERE customer_id = 16", "1,58"), ("SELECT GROUP_CONCAT(game_id || 'x' || quantity) FROM order_items WHERE order_id = 58", "36x2"),
    ("SELECT first_name FROM customers WHERE customer_id = 8", "Sofia"), ("SELECT GROUP_CONCAT(customer_id) FROM customers WHERE first_name = 'Grace'", "25"), ("SELECT first_name FROM customers WHERE customer_id = 1", "Quinn"),
    ("SELECT city = 'Lakeside' FROM customers WHERE customer_id = 1", 0), ("SELECT title || stock || price FROM games WHERE game_id = 1", "Space Racer1219.99"), ("SELECT title || stock FROM games WHERE game_id = 30", "Turbo Club1"),
    ("SELECT title FROM games WHERE game_id = 29", "Lava Builder"), ("SELECT COUNT(*) FROM order_items WHERE game_id = 29", 0), ("SELECT MAX(price) FROM games", 59.99), ("SELECT COUNT(*) FROM games", 40),
    ("SELECT COUNT(*) FROM games WHERE platform = 'PC'", 7), ("SELECT COUNT(*) FROM order_items WHERE quantity <= 0", 0),
]


def fk_db():
    """A fresh copy of the small shop with foreign keys on, and transactions left to the code (as in js/sql-worker.js)"""
    db = small_db()
    db.isolation_level = None
    db.execute("PRAGMA foreign_keys = ON")
    return db


def run(lines, db=None):
    """Runs each statement in turn. Returns (db, last result (columns, rows) or None, error or "", every result)"""
    db, last, every, buf = db or fk_db(), None, [], ""
    for ch in re.sub(r"--[^\n]*", "", lines if isinstance(lines, str) else "\n".join(lines)) + "\n;":
        buf += ch
        if ch == ";" and sqlite3.complete_statement(buf):
            if buf.strip("; \n"):
                try:
                    cur = db.execute(buf)
                    if cur.description:
                        last = ([d[0] for d in cur.description], cur.fetchall())
                        every.append(last)
                except sqlite3.Error as e:
                    return db, last, str(e), every
            buf = ""
    if buf.strip("; \n"):   # a last statement that never ends, such as CREATE TRIGGER with no semicolon after END
        try:
            db.execute(buf)
        except sqlite3.Error as e:
            return db, last, str(e), every
    return db, last, "", every


def tried(db, sql):
    db.execute("SAVEPOINT t")
    said = ""
    try:
        db.execute(sql)
    except sqlite3.Error as e:
        said = str(e)
    db.execute("ROLLBACK TO t")
    db.execute("RELEASE t")
    return said


def worked(db, w):
    """Runs the hidden statements of a trigger_works try, looks at the result, and undoes it all"""
    db.execute("SAVEPOINT w")
    try:
        for q in w["do"].split(";"):
            db.execute(q)
        got = sorted(db.execute(w["see"]).fetchall(), key=repr)
    except sqlite3.Error as e:
        got = str(e)
    db.execute("ROLLBACK TO w")
    db.execute("RELEASE w")
    return got


def mark(checks, code, sol):
    """The page's marking (js/sql-run.js mark), for the check types this section uses"""
    (db, last, err, _), (gdb, goal, _, _) = run(code), run(sol)
    text, out = re.sub(r"'[^']*'", "''", re.sub(r"--[^\n]*", "", "\n".join(code))), []

    def rows(d, q):
        try:
            return d.execute(q).fetchall()
        except sqlite3.Error as e:
            return str(e)
    for c in checks:
        t = c["type"]
        if t == "uses":
            ok = len(re.findall(r"\b" + r"\s+".join(c["word"].split()) + r"\b", text, re.I)) >= c["min"]
        elif t == "runs":
            ok = not err
        elif err:
            ok = False
        elif t == "result_equals":
            ok = bool(last) and sorted(last[1], key=repr) == sorted(goal[1], key=repr)
        elif t == "table_state":
            got, want = rows(db, c["query"]), rows(gdb, c["query"])
            assert not isinstance(want, str), (c["query"], want)
            ok = got == want
        elif t == "schema_has":
            ok = {x.lower() for x in c["columns"]} <= {r[1].lower() for r in rows(db, f"PRAGMA table_info({c['table']})")}
        elif t == "trigger_works":
            ok = all(worked(db, w) == worked(gdb, w) and not isinstance(worked(gdb, w), str) for w in c["tries"])
        elif t == "refuses":
            own = re.findall(r"RAISE\s*\(\s*\w+\s*,\s*'([^']*)'", "\n".join(code))   # a trigger's own message (SQL Advanced Section 6)
            ok = all("constraint failed" in tried(db, q) or tried(db, q) in own for q in c["refuse"]) and all(tried(db, q) == "" for q in c["allow"])
        else:
            raise SystemExit("unknown check " + t)
        out.append(ok)
    return out


def test():
    bad = tasks = 0
    for q, n in FACTS:
        got = fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        for k, st in enumerate(les["steps"], 1):
            if st["type"] == "code":
                tasks += 1
                ms, mt = mark(st["checks"], st["solution"], st["solution"]), mark(st["checks"], st["starter"], st["solution"])
                if not all(ms) or all(mt):
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt)
                if "Spot the bug" in st["title"]:
                    print("  bug", les["id"], "->", run(st["starter"])[2] or run(st["starter"])[1])
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if (st.get("err") or "") not in err or bool(st.get("err")) != bool(err):
                    bad += 1
                    print("EXAMPLE", les["id"], k, "error", repr(err), "planned", st.get("err"))
                print("  predict" if st.get("predict") else "  example", les["id"], k, err or [e[1][:4] for e in every], ("rows %d" % len(last[1])) if last else "", ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
    print("tasks checked:", tasks, "problems:", bad)
    return bad


if __name__ == "__main__":
    for les in lessons:   # keep code lines short (phone width); count key word markers against cards
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st["type"] == "fill" and any(line.count("[[") > 1 for line in st["code"]):
                print("TWO GAPS", les["id"], st["ask"])
            if st["type"] == "learn" and st["html"].count("<!--term-->") != len(st.get("terms", [])):
                print("TERMS", les["id"], st.get("title"), st["html"].count("<!--term-->"), len(st.get("terms", [])))
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    for les in lessons:
        for st in les["steps"]:
            st.pop("err", None)
    json.dump({"lessons": lessons}, open(SC2 / "section-5.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-5.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
