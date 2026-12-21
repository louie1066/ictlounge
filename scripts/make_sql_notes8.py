"""Builds content/sql-course/notes-8.json (SQL Basic Section 8 notes; key word cards, alt text and Remember points come from
make_sql_section8.py). Run: python3 scripts/make_sql_notes8.py
Same pattern as make_sql_notes7.py: every example, starter and solution is a statement on a copy of shop-small.db. The script runs each
one in SQLite before writing the JSON: examples and solutions must run, and starters marked "broken" must stop with an error.
Starters that are not marked "broken" run, but give a wrong answer (one row changed, no link made). Code lines stay at 30 characters.
No row counts are stated that check_facts() in make_sql_section8.py does not check."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section8 import T8, ALT8, REM8, SC, MAX, L, DB, check_facts, FLAT, PETVET, JOIN7, ORPH2   # noqa: E402


def terms(*names):
    return [{"term": T8[n]["word"], "say": T8[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT8[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


FLAT2 = L("CREATE TABLE flat_loans (", "  loan_id INTEGER,", "  member TEXT,", "  form TEXT,", "  book TEXT", ");", "INSERT INTO flat_loans", "VALUES (1, 'Lena Fox', '8A',", "  'Moon Pirates'),", "  (2, 'Lena Fox', '8A',", "  'Cake Wars'),", "  (3, 'Lena Fox', '8A',", "  'Blue Cat');")

concepts = [
 {"id": "why-not-one-table", "lesson": "why-not-one-table", "title": "Why not put everything in one table?",
  "intro": "<p>One big table repeats facts. If each order row also holds the customer's name and city, a city is written again for every order. That is <strong>duplicate data</strong>. It wastes space, and when the fact changes, every copy must change. One missed copy leaves the data wrong. The fix is to store each fact once, in its own table, and link the tables with keys. A link like this is a <strong>relationship</strong>.</p>",
  "terms": terms("Duplicate data", "Relationship"),
  "steps": ["Look for a fact that is written again and again in many rows.",
            "Move that fact into its own table, with one row for each customer, pupil or product.",
            "Give that table a primary key, such as customer_id.",
            "In the other table, keep only the key, not the repeated facts."],
  "images": [im("sql-repeat-data", "repeat"), im("sql-split-tables", "split")],
  "example": {"title": "a city written four times", "intro": "<p>Click <strong>Try it</strong> and press Run. This table is only for the notes. The city is in every row.</p>",
              "code": FLAT + L("SELECT * FROM flat_orders;"),
              "explain": ["Stonehaven is written in all four rows.", "If Quinn moves, all four rows need a new city."]},
  "mistakes": [
    {"wrong": "UPDATE flat_orders\nSET city = 'Seaview'\nWHERE order_id = 3;", "why": "This changes one copy of the city. The other copies still say Stonehaven, so the table now disagrees with itself.", "right": "UPDATE flat_orders\nSET city = 'Seaview'\nWHERE customer =\n  'Quinn Taylor';"},
    {"wrong": "order_id, customer, city, game", "why": "The customer and the city are repeated in every order row. Keep each kind of fact in its own table.", "right": "order_id, customer_id"}],
  "remember": REM8[1],
  "practice": [
    task("Easy", "Count the copies", "<p>The flat_loans table is made for you. Count how many rows say the form <strong>8A</strong>. Call the column copies.</p>",
         FLAT2 + L("-- Count the copies of 8A"), FLAT2 + L("SELECT COUNT(*) AS copies", "FROM flat_loans", "WHERE form = '8A';"), ["The form 8A is written once for every loan. These are copies of one fact."]),
    task("Medium", "Change every copy", "<p>Lena Fox moved to form 8B. Change the form in every row for Lena Fox.</p>",
         FLAT2 + L("-- Change the form for Lena"), FLAT2 + L("UPDATE flat_loans", "SET form = '8B'", "WHERE member = 'Lena Fox';", "SELECT * FROM flat_loans;"), ["WHERE picks the member, so every copy changes."]),
    task("Challenge", "Only one row changed", "<p>This UPDATE runs, but it changes only one row. Fix it so that all of Lena's rows change to 8B. Press Reset database first.</p>",
         FLAT2 + L("UPDATE flat_loans", "SET form = '8B'", "WHERE loan_id = 1;"), FLAT2 + L("UPDATE flat_loans", "SET form = '8B'", "WHERE member = 'Lena Fox';"), ["Pick the rows by the member, not by one loan.", "With one table this is easy to get wrong. With two tables you change one row."])]},

 {"id": "primary-and-foreign-keys", "lesson": "primary-and-foreign-keys", "title": "Primary keys and foreign keys",
  "intro": "<p>A <strong>foreign key</strong> is a column that holds the primary key of a row in another table. In the shop, orders.customer_id holds a customer's primary key. The table that owns the primary key is the <strong>parent table</strong> (customers). The table that holds the foreign key is the <strong>child table</strong> (orders). When you make a table, write <strong>REFERENCES</strong> and the parent table and key in brackets to say where the foreign key points. A foreign key can repeat. A primary key cannot.</p>",
  "terms": terms("Foreign key", "Parent table", "Child table", "REFERENCES"),
  "steps": ["Find the column in the child table that holds the other table's key, such as customer_id.",
            "Take its value, for example 21.",
            "Look in the parent table for the row where the primary key is 21.",
            "When you make a table, write REFERENCES, the parent table and its key in brackets."],
  "images": [im("sql-fk-link", "fk")],
  "example": {"title": "a visit that points at a pet", "intro": "<p>Click <strong>Try it</strong> and press Run. Both visits hold the key of the same pet.</p>",
              "code": PETVET + L("SELECT * FROM visits;"),
              "explain": ["pet_id in visits is a foreign key. It points at pets.", "Both visits have pet_id 1. A foreign key can repeat."]},
  "mistakes": [
    {"wrong": "pet_id INTEGER,", "why": "This column holds a pet's key, but nothing says so. SQL does not stop you, and the link is not written down.", "right": "pet_id INTEGER\n  REFERENCES pets(pet_id),"},
    {"wrong": "SELECT * FROM customers\nWHERE order_id = 7;", "why": "The customers table has no order_id column. The order's customer_id is the link, so look in orders first.", "right": "SELECT * FROM customers\nWHERE customer_id = 21;"}],
  "remember": REM8[2],
  "practice": [
    task("Easy", "Who placed order 3?", "<p>Order 3 has a customer_id. Look it up in the orders table, then show that customer's first_name and last_name.</p>",
         L("-- 1: look at order 3", "-- 2: show that customer"), L("SELECT *", "FROM orders", "WHERE order_id = 3;", "SELECT first_name, last_name", "FROM customers", "WHERE customer_id = 1;"), ["Order 3 has customer_id 1.", "Customer 1 is in the customers table."]),
    task("Medium", "A child table", "<p>The forms table is made for you. Make a table called pupils with pupil_id (INTEGER PRIMARY KEY), form_id (INTEGER that REFERENCES forms(form_id)) and name (TEXT).</p>",
         L("CREATE TABLE forms (", "  form_id INTEGER", "    PRIMARY KEY,", "  title TEXT", ");", "-- Make the pupils table"),
         L("CREATE TABLE forms (", "  form_id INTEGER", "    PRIMARY KEY,", "  title TEXT", ");", "CREATE TABLE pupils (", "  pupil_id INTEGER", "    PRIMARY KEY,", "  form_id INTEGER", "    REFERENCES forms", "      (form_id),", "  name TEXT", ");"), ["form_id in pupils is the foreign key. forms is the parent table."]),
    task("Challenge", "A bracket is missing", "<p>The statement stops with an error. Fix it.</p>",
         L("CREATE TABLE forms (", "  form_id INTEGER", "    PRIMARY KEY", ");", "CREATE TABLE pupils (", "  form_id INTEGER", "    REFERENCES forms", "      (form_id", ");"),
         L("CREATE TABLE forms (", "  form_id INTEGER", "    PRIMARY KEY", ");", "CREATE TABLE pupils (", "  form_id INTEGER", "    REFERENCES forms", "      (form_id)", ");"), ["The key name after REFERENCES goes in brackets, and the brackets must close."], broken=True)]},

 {"id": "one-customer-many-orders", "lesson": "one-customer-many-orders", "title": "One customer, many orders",
  "intro": "<p>A customer is in the customers table once, but can have many orders. This is a <strong>one-to-many</strong> link. The foreign key is always in the \"many\" table: each order holds one customer_id. To find a customer's orders, search the orders table for their customer_id. The same idea works one step on: one order has many rows in order_items.</p>",
  "terms": terms("One-to-many"),
  "steps": ["Find the customer's customer_id in the customers table.",
            "Search the orders table: <code>WHERE customer_id = </code> that number.",
            "Use COUNT(*) to count the orders, or SELECT to list them.",
            "Add ORDER BY order_date to put them in date order."],
  "images": [im("sql-one-many", "onemany")],
  "example": {"title": "the orders of customer 22", "intro": "<p>Click <strong>Try it</strong> and press Run. All the rows hold the same customer_id.</p>",
              "code": L("SELECT *", "FROM orders", "WHERE customer_id = 22", "ORDER BY order_date;"),
              "explain": ["Every row has customer_id 22, but each has its own order_id.", "The orders table is the \"many\" side, so it holds the foreign key."]},
  "mistakes": [
    {"wrong": "SELECT * FROM orders\nWHERE order_id = 22;", "why": "order_id picks one order. To find a customer's orders, use the foreign key column.", "right": "SELECT * FROM orders\nWHERE customer_id = 22;"},
    {"wrong": "SELECT * FROM customers\nWHERE customer_id = 22;", "why": "This shows the customer, not the orders. The orders are in the orders table.", "right": "SELECT * FROM orders\nWHERE customer_id = 22;"}],
  "remember": REM8[3],
  "practice": [
    task("Easy", "Count a customer's orders", "<p>Count the orders of customer <strong>5</strong>. Call the column orders.</p>",
         L("-- Count customer 5's orders"), L("SELECT COUNT(*) AS orders", "FROM orders", "WHERE customer_id = 5;"), ["The foreign key customer_id is in the orders table."]),
    task("Medium", "Newest first", "<p>Show the order_id and order_date of customer <strong>12</strong>'s orders, newest first.</p>",
         L("-- Customer 12, newest first"), L("SELECT order_id, order_date", "FROM orders", "WHERE customer_id = 12", "ORDER BY order_date DESC;"), ["DESC puts the newest date first."]),
    task("Challenge", "The wrong column", "<p>This should list the orders of customer 9. It runs, but it searches the wrong column. Fix it.</p>",
         L("SELECT *", "FROM orders", "WHERE order_id = 9;"), L("SELECT *", "FROM orders", "WHERE customer_id = 9;"), ["order_id picks one order. customer_id picks all the orders of one customer."])]},

 {"id": "reading-two-tables", "lesson": "reading-two-tables", "title": "Reading two tables together",
  "intro": "<p>A <strong>JOIN</strong> puts rows from two tables side by side in one result. <strong>ON</strong> says which two columns must match. When both tables have a column with the same name, write a <strong>dotted name</strong>: the table, a dot, then the column, such as <code>orders.customer_id</code>. Read a JOIN from the top: FROM gives the first table, JOIN the second, ON the matching rule, and SELECT picks the columns. In this course you read and change simple JOINs. SQL Intermediate has more.</p>",
  "terms": terms("JOIN", "ON", "Dotted name"),
  "steps": ["Start with <code>FROM orders</code>, the first table.",
            "Add <code>JOIN customers</code>, the second table.",
            "Add <code>ON orders.customer_id = customers.customer_id</code>, so each order meets its own customer.",
            "In SELECT, use dotted names to pick columns from either table."],
  "images": [im("sql-join-side", "join")],
  "example": {"title": "an order with its customer", "intro": "<p>Click <strong>Try it</strong> and press Run. You get one row with facts from both tables.</p>",
              "code": JOIN7 + L("WHERE orders.order_id = 7;"),
              "explain": ["order_id comes from orders. The names come from customers.", "ON matched the order's customer_id with the customer's customer_id."]},
  "mistakes": [
    {"wrong": "FROM orders\nJOIN customers;", "why": "There is no ON, so SQL pairs every order with every customer. It does not give an error, but the result is far too big.", "right": "FROM orders\nJOIN customers\nON orders.customer_id\n  = customers.customer_id;"},
    {"wrong": "SELECT customer_id\nFROM orders\nJOIN customers\nON ...", "why": "Both tables have a customer_id, so SQL does not know which one you mean. It stops with an error.", "right": "SELECT orders.customer_id"}],
  "remember": REM8[4],
  "practice": [
    task("Easy", "Change the order", "<p>This join shows the name of the customer who placed order 7. Change it to order <strong>20</strong>.</p>",
         JOIN7 + L("WHERE orders.order_id = 7;"), JOIN7 + L("WHERE orders.order_id = 20;"), ["Only the number in WHERE changes."]),
    task("Medium", "Orders from Oakport", "<p>Count the orders placed by customers who live in <strong>Oakport</strong>. Call the column orders. The join is written for you.</p>",
         L("SELECT COUNT(*) AS orders", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "-- Add the WHERE here"),
         L("SELECT COUNT(*) AS orders", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE customers.city", "  = 'Oakport';"), ["The city is in the customers table, so use customers.city."]),
    task("Challenge", "Which customer_id?", "<p>The statement stops with an error. Fix it.</p>",
         L("SELECT customer_id,", "  customers.last_name", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE orders.order_id = 7;"),
         L("SELECT orders.customer_id,", "  customers.last_name", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE orders.order_id = 7;"), ["Both tables have customer_id, so SQL needs the table name too."], broken=True)]},

 {"id": "why-keys-stop-mistakes", "lesson": "why-keys-stop-mistakes", "title": "Why keys stop mistakes",
  "intro": "<p>A foreign key should match a real row. A row that matches nothing is an <strong>orphan row</strong>. SQLite in this course lets orphans in, so you must look for them: a JOIN leaves orphans out, so a joined count that is smaller than the table's count means there are orphans. If you know the parent's keys, a WHERE can find them too. Some rules do stop mistakes: a PRIMARY KEY cannot repeat, and a column marked <strong>UNIQUE</strong> cannot repeat either.</p>",
  "terms": terms("Orphan row", "UNIQUE"),
  "steps": ["Add the new row with INSERT, and check the foreign key is a real key.",
            "Count the rows in the child table.",
            "Count again with a JOIN to the parent table.",
            "If the JOIN count is smaller, find the orphans and fix or delete them."],
  "images": [im("sql-orphan-row", "orphan")],
  "example": {"title": "an order for a customer who is not there", "intro": "<p>Click <strong>Try it</strong> and press Run. The join finds fewer orders than the table holds.</p>",
              "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "SELECT COUNT(*) AS joined", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
              "explain": ["SQLite added the order. There is no customer 999.", "The join leaves the orphan out, so it finds 60 rows, and the table has 61."]},
  "mistakes": [
    {"wrong": "VALUES (225, '2026-12-21');", "why": "A typing mistake in a foreign key makes an orphan. SQLite does not stop it, so there is no error to warn you.", "right": "VALUES (25, '2026-12-21');"},
    {"wrong": "'quinn.taylor@example.com'", "why": "That email is already used, and the column is UNIQUE. SQL stops with an error, and no row is added.", "right": "'ann.lee@example.com'"}],
  "remember": REM8[5],
  "practice": [
    task("Easy", "Count what joins", "<p>An orphan order was added. Count how many orders have a customer, using a join. Call the column joined.</p>",
         L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "-- Count the joined orders"),
         L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "SELECT COUNT(*) AS joined", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"), ["The orphan has no customer, so the join leaves it out."]),
    task("Medium", "Find the orphans", "<p>Two orphan orders were added. Show them: every column of the orders with a customer_id above 25.</p>",
         ORPH2 + L("-- Find the orphan orders"), ORPH2 + L("SELECT *", "FROM orders", "WHERE customer_id > 25;"), ["The customers table stops at 25, so a bigger customer_id cannot match."]),
    task("Challenge", "A repeated email", "<p>The INSERT stops with an error, because the email is already used. Give the new customer a different email.</p>",
         L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Ann', 'Lee',", "  'quinn.taylor@example.com',", "  '2026-12-21');"),
         L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Ann', 'Lee',", "  'ann.lee@example.com',", "  '2026-12-21');", "SELECT * FROM customers", "WHERE last_name = 'Lee';"), ["The email column is UNIQUE, so a new customer needs a new email."], broken=True)]},
]

notes = {"title": "Section 8 notes: Tables That Work Together",
         "summary": "Step-by-step notes for Section 8: why data is split into tables, primary keys and foreign keys, one-to-many links, reading a simple JOIN, and why keys stop mistakes, with diagrams, examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(SC / "notes-8.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-8.json", "a").write("\n")
    print("concepts", len(concepts), "practice tasks", sum(len(c["practice"]) for c in concepts), "planned broken starters", broken_n)
