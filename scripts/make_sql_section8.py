"""Builds content/sql-course/section-8.json (SQL Basic, Section 8 Tables That Work Together). Run: python3 scripts/make_sql_section8.py
Same pattern as make_sql_section7.py (helpers, checks, shop-small.db, code lines of 30 characters at most, one clause per line).
Diagrams: scripts/make_sql_diagrams.py (section_8). Notes: scripts/make_sql_notes8.py reuses T8, ALT8, REM8 from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3), using the
same table_state idea as the page: a hidden SELECT after the learner's statements, compared with the same SELECT after the solution.
Foreign keys are NOT enforced in the shop file (SQLite needs PRAGMA foreign_keys = ON, and PRAGMA is blocked in the course), so a
learner can add an orphan row; the lessons say so plainly and find the orphan with a join count or with WHERE customer_id > 25.
Learners only ever change the orders table in lesson 5 (state('orders') marks it); games and customers are checked where a change could reach them."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql_section6 as s6   # noqa: E402
from make_sql_section6 import state, peek, need, one_col, GAMES, CUSTS   # noqa: E402
from make_sql_section7 import shape   # noqa: E402
from make_sql_section1 import SC, DB, MAX, L, img, same, RUNS   # noqa: E402,F401


def has_ref(table, target, label, fail):
    """The table's CREATE statement has a REFERENCES clause that points at the target table (SQLite keeps the statement text)"""
    return peek(f"SELECT COUNT(*) FROM sqlite_master WHERE name = '{table}' AND sql LIKE '%REFERENCES%{target}%'", label, fail)


ALT8 = {
    "repeat": "One big table repeats facts. A table called flat_orders has four rows, one for each of Quinn Taylor's orders. In every row the customer name Quinn Taylor and the city Stonehaven are written out again. The city is written four times, and the four copies are highlighted. If Quinn moves, all four copies have to change.",
    "split": "Two small tables instead of one big one. The customers table has one row for Quinn Taylor, customer_id 1, with the city Stonehaven written once. The orders table has four rows, and each one holds only customer_id 1, not the name or the city. If Quinn moves, one cell changes.",
    "fk": "A foreign key points at a primary key. The orders table has the columns order_id, customer_id and order_date. In the row for order 7 the customer_id is 21. An arrow goes from that 21 to the row with customer_id 21 in the customers table, which is Omar Hughes. The customer_id in customers is the primary key, and the customer_id in orders is the foreign key.",
    "onemany": "One customer, many orders. Ben Hughes is customer 22 in the customers table, in one row. The orders table has five rows with customer_id 22: orders 9, 35, 44, 59 and 60. Five arrows go from those rows back to the one customer. The customers table is the parent table, and the orders table is the child table.",
    "join": "A JOIN puts two tables side by side. The orders table and the customers table are matched where orders.customer_id equals customers.customer_id. The row for order 7 has customer_id 21, which matches Omar Hughes, so the joined result has one row with order 7 and Omar Hughes together. ON says which two columns must match.",
    "orphan": "An orphan row. The customers table has 25 customers, numbered 1 to 25. The orders table has an order with customer_id 999. An arrow from 999 points at nothing, because there is no customer 999. That order is an orphan row. SQLite in this course lets the order in. A join finds only 60 orders, while the table has 61.",
    "library": "A plan for a school library. Three tables. The members table has member_id, name and form. The books table has book_id, title and author. The loans table has loan_id, member_id, book_id and loan_date. Arrows go from member_id in loans to member_id in members, and from book_id in loans to book_id in books. Members and books are parent tables, and loans is the child table.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T8 = {
    "Duplicate data": {"word": "Duplicate data", "say": "The same fact written again and again in many rows.", "eg": "Stonehaven, 4 times", "mark": "Stonehaven, 4 times"},
    "Relationship": {"word": "Relationship", "say": "A link between two tables, made with a key.", "eg": "orders to customers", "mark": "orders to customers"},
    "Foreign key": {"word": "Foreign key", "say": "A column that holds the primary key of a row in another table.", "eg": "orders.customer_id", "mark": "orders.customer_id"},
    "REFERENCES": {"word": "REFERENCES", "say": "Says which table and key a foreign key points to.", "eg": "REFERENCES pets(pet_id)", "mark": "REFERENCES pets(pet_id)"},
    "Parent table": {"word": "Parent table", "say": "The table that owns the primary key.", "eg": "customers", "mark": "customers"},
    "Child table": {"word": "Child table", "say": "The table that holds the foreign key.", "eg": "orders", "mark": "orders"},
    "One-to-many": {"word": "One-to-many", "say": "One row in one table matches many rows in another.", "eg": "1 customer, 5 orders", "mark": "1 customer, 5 orders"},
    "JOIN": {"word": "JOIN", "say": "Puts rows from two tables side by side in one result.", "eg": "orders JOIN customers", "mark": "orders JOIN customers"},
    "ON": {"word": "ON", "say": "Says which two columns must match in a JOIN.", "eg": "ON a.id = b.id", "mark": "ON a.id = b.id"},
    "Dotted name": {"word": "Dotted name", "say": "A table name, a dot, then the column name.", "eg": "orders.customer_id", "mark": "orders.customer_id"},
    "Orphan row": {"word": "Orphan row", "say": "A row whose foreign key points at nothing.", "eg": "customer_id 999", "mark": "customer_id 999"},
    "UNIQUE": {"word": "UNIQUE", "say": "A rule: no two rows can have the same value in this column.", "eg": "email TEXT UNIQUE", "mark": "email TEXT UNIQUE"},
}

# Remember boxes, as approved by Mark (21 Dec 2026). Lesson 6 has none.
REM8 = {
    1: ["Store each fact once.",
        "Repeated data wastes space.",
        "If a repeated fact changes, every copy must change, and one can be missed.",
        "Split the data into tables and link them with keys."],
    2: ["A foreign key holds another table's primary key.",
        "<code>orders.customer_id</code> points to <code>customers.customer_id</code>.",
        "Foreign key values can repeat. Primary key values cannot.",
        "REFERENCES says where the key points."],
    3: ["One customer can have many orders, but each order has one customer.",
        "The \"many\" table holds the foreign key.",
        "To find a customer's orders, search orders for their customer_id.",
        "One order has many order_items in the same way."],
    4: ["JOIN puts two tables side by side, and ON says which columns match.",
        "Use a dotted name when two tables share a column name.",
        "A JOIN with no ON matches every row with every row.",
        "You will meet more JOINs in SQL Intermediate."],
    5: ["A foreign key should match a real row. A row with no match is an orphan.",
        "SQLite in this course lets orphans in. MySQL and others can stop them.",
        "If a joined count is smaller than the table's count, there are orphans.",
        "PRIMARY KEY and UNIQUE refuse duplicates with an error."],
}

RESET = "Press <strong>Reset database</strong> before you run your fixed statement, because the change is already made."
FLAT = L("CREATE TABLE flat_orders (", "  order_id INTEGER,", "  customer TEXT,", "  city TEXT,", "  game TEXT", ");",
         "INSERT INTO flat_orders", "VALUES (3, 'Quinn Taylor',", "  'Stonehaven', 'Tiny Dash'),", "  (12, 'Quinn Taylor',", "  'Stonehaven',", "  'Robot Tactics'),",
         "  (27, 'Quinn Taylor',", "  'Stonehaven',", "  'Jungle Club'),", "  (49, 'Quinn Taylor',", "  'Stonehaven', 'Lava Maze');")
PETVET = L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE visits (", "  visit_id INTEGER", "    PRIMARY KEY,", "  pet_id INTEGER", "    REFERENCES pets(pet_id),", "  visit_date TEXT", ");",
           "INSERT INTO pets", "VALUES (1, 'Rex');", "INSERT INTO visits", "VALUES (1, 1, '2026-12-01'),", "  (2, 1, '2026-12-15');")
JOIN7 = L("SELECT orders.order_id,", "  customers.first_name,", "  customers.last_name", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id")
ORPH2 = L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (70, '2026-12-20'),", "  (71, '2026-12-21');")
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "why-not-one-table", "title": "Why Not Put Everything in One Table?",
 "summary": "See what goes wrong when one big table repeats the same facts, and why a database splits its data into tables.",
 "steps": [
  {"type": "learn", "title": "One big table",
   "html": "<p>Imagine the shop kept every fact in one big table. Each row is an order, with the customer's name and city written in the row too.</p>"
           "<p>Quinn Taylor ordered four times, so the city Stonehaven is written four times. That is <strong>duplicate data</strong>: the same fact written again and again.</p><!--term-->",
   "terms": [T8["Duplicate data"]],
   "image": img("sql-repeat-data", ALT8["repeat"]),
   "code": FLAT + L("SELECT * FROM flat_orders;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>This table is only for the lesson. Look at the city column: Stonehaven is in every row.</li></ul>",
   "cheat": [{"code": "SELECT * FROM flat_orders;", "say": "Shows the whole lesson table."}]},
  {"type": "quiz", "ask": "How many times is the city Stonehaven written in the flat_orders table?",
   "options": ["1", "3", "4", "5"], "answer": 2,
   "explain": "There is one row for each of Quinn's four orders, and every row has the city."},
  {"type": "learn", "title": "When a fact changes",
   "html": "<p>Quinn moves to Seaview. You must change the city, but the city is written in four rows.</p>"
           "<p>This UPDATE changes only order 3. The other three rows still say Stonehaven. Now the table says that Quinn lives in two places at once.</p>",
   "code": FLAT + L("UPDATE flat_orders", "SET city = 'Seaview'", "WHERE order_id = 3;", "SELECT * FROM flat_orders;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>One row says Seaview. Three rows say Stonehaven. Which one is right? Nobody can tell.</li></ul>",
   "cheat": [{"code": "UPDATE flat_orders\nSET city = 'Seaview'\nWHERE order_id = 3;", "say": "Changes one row only."}]},
  {"type": "learn", "title": "Store each fact once",
   "html": "<p>A database fixes this with more than one table. The customers table has one row for Quinn. The orders table does not repeat the name or the city. It holds only Quinn's customer_id, 1.</p>"
           "<p>Now the city is written once. The two tables are linked by the customer_id. A link like this is a <strong>relationship</strong>.</p><!--term-->",
   "terms": [T8["Relationship"]],
   "image": img("sql-split-tables", ALT8["split"]),
   "code": L("SELECT first_name, city", "FROM customers", "WHERE customer_id = 1;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>There is one row for Quinn. If Quinn moves, you change one cell, and every order is right.</li></ul>",
   "cheat": [{"code": "SELECT city\nFROM customers\nWHERE customer_id = 1;", "say": "Finds a customer by their key."}],
   "remember": REM8[1]},
  {"type": "fill", "ask": "Complete the query that finds Quinn's city.",
   "code": L("SELECT [[city]]", "FROM [[customers]]", "WHERE customer_id = [[1]];"),
   "extra": ["orders", "2", "games"],
   "explain": "The city is stored once, in the customers table. Quinn's customer_id is 1."},
  {"type": "code", "title": "Spot the bug: only one row changed",
   "html": "<p>Quinn moved to Seaview. This UPDATE should change the city in <strong>every</strong> row for Quinn Taylor, but it only changes one. It runs with no error.</p><ul><li>Run it and look at the table.</li><li>Fix the WHERE so that all four rows change. Use the customer column.</li></ul>",
   "starter": FLAT + L("UPDATE flat_orders", "SET city = 'Seaview'", "WHERE order_id = 3;"),
   "hint": "Pick the rows by the customer, not by one order: WHERE customer = 'Quinn Taylor'.",
   "checks": [state("flat_orders", "All four rows say Seaview", "Change the city in every row for Quinn Taylor. Use WHERE customer = 'Quinn Taylor'."), need("UPDATE"), RUNS],
   "solution": FLAT + L("UPDATE flat_orders", "SET city = 'Seaview'", "WHERE customer =", "  'Quinn Taylor';")},
  {"type": "code", "title": "Your turn: count the copies",
   "html": "<p>The flat_orders table is made for you. Count how many rows say the city <strong>Stonehaven</strong>. Call the column <strong>copies</strong>.</p>",
   "starter": FLAT + L("-- Count the Stonehaven rows"),
   "hint": "SELECT COUNT(*) AS copies FROM flat_orders WHERE city = 'Stonehaven';",
   "checks": [one_col("copies"), same("The answer is 4", "Count the rows where the city is 'Stonehaven'. The answer is 4."), need("COUNT"), RUNS],
   "solution": FLAT + L("SELECT COUNT(*) AS copies", "FROM flat_orders", "WHERE city = 'Stonehaven';")},
  {"type": "code", "title": "Your turn: the city, stored once",
   "html": "<p>In the shop, Quinn Taylor is customer <strong>1</strong>. Show Quinn's city from the customers table. Show one column: <strong>city</strong>.</p>",
   "starter": L("-- Show the city of customer 1"),
   "hint": "SELECT city FROM customers WHERE customer_id = 1;",
   "checks": [one_col("city"), same("The answer is Stonehaven", "Show the city of the customer whose customer_id is 1."), need("WHERE"), RUNS],
   "solution": L("SELECT city", "FROM customers", "WHERE customer_id = 1;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "primary-and-foreign-keys", "title": "Primary Keys and Foreign Keys",
 "summary": "Link two tables with a foreign key: a column that holds the primary key of a row in another table.",
 "steps": [
  {"type": "learn", "title": "A link between two tables",
   "html": "<p>Look at the orders table. It has a column called customer_id. That number is the primary key of a row in the customers table.</p>"
           "<p>A column that holds another table's primary key is a <strong>foreign key</strong>.</p><!--term-->"
           "<p>The table that owns the primary key is the <strong>parent table</strong>. Here it is customers.</p><!--term-->"
           "<p>The table that holds the foreign key is the <strong>child table</strong>. Here it is orders.</p><!--term-->",
   "terms": [T8["Foreign key"], T8["Parent table"], T8["Child table"]],
   "code": L("SELECT *", "FROM orders", "LIMIT 5;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>order_id is the primary key of orders. customer_id is a foreign key.</li><li>Different orders can have the same customer_id. Look for a number that repeats.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM orders\nLIMIT 5;", "say": "Shows the first five orders."}]},
  {"type": "quiz", "ask": "Which column in the orders table is the foreign key?",
   "options": ["order_id", "order_date", "customer_id", "item_id"], "answer": 2,
   "explain": "customer_id holds the primary key of a customer in the customers table. order_id is orders' own primary key."},
  {"type": "learn", "title": "Follow the link by hand",
   "html": "<p>Order 7 has the customer_id <strong>21</strong>. To find out who that is, go to the customers table and look for the row where customer_id is 21.</p>"
           "<p>The picture shows the link from the foreign key to the primary key.</p>",
   "image": img("sql-fk-link", ALT8["fk"]),
   "code": L("SELECT *", "FROM customers", "WHERE customer_id = 21;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Order 7 was placed by Omar Hughes.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM customers\nWHERE customer_id = 21;", "say": "Follows a foreign key to its row."}]},
  {"type": "learn", "title": "Writing the link: REFERENCES",
   "html": "<p>When you make a table, you can say which column is a foreign key. Write <strong>REFERENCES</strong>, then the parent table and its key in brackets.</p><!--term-->"
           "<p>Here a vet keeps a pets table and a visits table. Each visit points at a pet.</p>",
   "terms": [T8["REFERENCES"]],
   "code": PETVET + L("SELECT * FROM visits;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Both visits have pet_id 1, because both are for Rex. A foreign key can repeat.</li><li>In pets, pet_id 1 is used once. A primary key cannot repeat.</li></ul>",
   "cheat": [{"code": "pet_id INTEGER\n  REFERENCES pets(pet_id)", "say": "Says where the foreign key points."}],
   "remember": REM8[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many visits are for pet 1? Choose, then run it to check.",
   "code": PETVET + L("SELECT COUNT(*) AS total", "FROM visits", "WHERE pet_id = 1;"),
   "options": ["1", "2", "0", "3"], "answer": 1,
   "explain": "Both visits have the foreign key 1. Many rows in the child table can point at one row in the parent table."},
  {"type": "fill", "ask": "Complete the foreign key in the visits table.",
   "code": L("CREATE TABLE visits (", "  visit_id INTEGER", "    PRIMARY KEY,", "  pet_id INTEGER", "    [[REFERENCES]] pets([[pet_id]])", ");"),
   "extra": ["KEY", "visit_id", "LINK"],
   "explain": "REFERENCES, then the parent table's name, then its key in brackets."},
  {"type": "code", "title": "Spot the bug: no link",
   "html": "<p>The visits table should point at pets, but it has no REFERENCES. It runs with no error, so nothing tells you the link is missing.</p><ul><li>Add the REFERENCES clause to the pet_id column.</li><li>" + RESET + "</li></ul>",
   "starter": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE visits (", "  visit_id INTEGER", "    PRIMARY KEY,", "  pet_id INTEGER,", "  visit_date TEXT", ");"),
   "hint": "Write REFERENCES pets(pet_id) after INTEGER in the pet_id column, then the comma.",
   "checks": [has_ref("visits", "pets", "visits.pet_id references pets", "Add REFERENCES pets(pet_id) to the pet_id column of visits."), shape("visits", "visits has visit_id, pet_id and visit_date", "Keep the three columns: visit_id INTEGER, pet_id INTEGER and visit_date TEXT."), need("REFERENCES"), RUNS],
   "solution": L("CREATE TABLE pets (", "  pet_id INTEGER PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE visits (", "  visit_id INTEGER", "    PRIMARY KEY,", "  pet_id INTEGER", "    REFERENCES pets(pet_id),", "  visit_date TEXT", ");")},
  {"type": "code", "title": "Your turn: who placed order 20?",
   "html": "<p>Follow the link by hand, in two steps.</p><ol><li>Look at order 20 in the orders table. Write down its customer_id.</li><li>Show that customer's <strong>first_name</strong> and <strong>last_name</strong> from the customers table.</li></ol><p>Your last query must show the customer.</p>",
   "starter": L("-- 1: look at order 20", "-- 2: show that customer"),
   "hint": "Step 1: SELECT * FROM orders WHERE order_id = 20; The customer_id is 12. Step 2: SELECT first_name, last_name FROM customers WHERE customer_id = 12;",
   "checks": [same("The last query shows the customer who placed order 20", "End with a query on the customers table: the first_name and last_name of the customer whose customer_id is in order 20."), need("customers"), RUNS],
   "solution": L("-- 1: look at order 20", "SELECT *", "FROM orders", "WHERE order_id = 20;", "-- 2: show that customer", "SELECT first_name, last_name", "FROM customers", "WHERE customer_id = 12;")},
  {"type": "code", "title": "Your turn: make a linked table",
   "html": "<p>The teachers table is made for you. Make a table called <strong>classes</strong> that points at it.</p><ul><li><strong>class_id</strong>, an INTEGER primary key</li><li><strong>teacher_id</strong>, a whole number that REFERENCES teachers(teacher_id)</li><li><strong>name</strong>, text</li></ul>",
   "starter": L("CREATE TABLE teachers (", "  teacher_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");", "-- Make the classes table"),
   "hint": "CREATE TABLE classes, then class_id INTEGER PRIMARY KEY, teacher_id INTEGER REFERENCES teachers(teacher_id), name TEXT.",
   "checks": [shape("classes", "classes has class_id (key), teacher_id INTEGER and name TEXT", "Make classes with class_id INTEGER PRIMARY KEY, teacher_id INTEGER and name TEXT, in that order."), has_ref("classes", "teachers", "classes.teacher_id references teachers", "Add REFERENCES teachers(teacher_id) to the teacher_id column."), need("CREATE TABLE"), need("REFERENCES"), RUNS],
   "solution": L("CREATE TABLE teachers (", "  teacher_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE classes (", "  class_id INTEGER", "    PRIMARY KEY,", "  teacher_id INTEGER", "    REFERENCES teachers", "      (teacher_id),", "  name TEXT", ");")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "one-customer-many-orders", "title": "One Customer, Many Orders",
 "summary": "Find all the orders of one customer, and see how one order holds many items in the same way.",
 "steps": [
  {"type": "learn", "title": "One to many",
   "html": "<p>Ben Hughes is customer 22. He is in the customers table once, but he has placed several orders.</p>"
           "<p>One row in one table matches many rows in another. This is a <strong>one-to-many</strong> link.</p><!--term-->"
           "<p>The foreign key is always in the \"many\" table. Each order holds one customer_id, so it belongs to one customer.</p>",
   "terms": [T8["One-to-many"]],
   "image": img("sql-one-many", ALT8["onemany"]),
   "code": L("SELECT COUNT(*) AS orders", "FROM orders", "WHERE customer_id = 22;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Customer 22 has 5 orders.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*) AS orders\nFROM orders\nWHERE customer_id = 22;", "say": "Counts one customer's orders."}]},
  {"type": "quiz", "ask": "In \"one customer has many orders\", which table holds the foreign key?",
   "options": ["customers", "orders", "games", "order_items"], "answer": 1,
   "explain": "The foreign key is in the \"many\" table. Every order holds a customer_id."},
  {"type": "learn", "title": "List the orders",
   "html": "<p>To see a customer's orders, search the orders table for their customer_id. Add ORDER BY to put them in date order.</p>",
   "code": L("SELECT *", "FROM orders", "WHERE customer_id = 22", "ORDER BY order_date;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>All five rows have customer_id 22, and each has its own order_id.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM orders\nWHERE customer_id = 22\nORDER BY order_date;", "say": "Lists a customer's orders by date."}]},
  {"type": "learn", "title": "One order, many items",
   "html": "<p>The same idea works one step further. An order can hold several games. Each game is a row in the order_items table, and each row holds the order_id of its order.</p>"
           "<p>So order_items is the child table, and orders is its parent table.</p>",
   "code": L("SELECT *", "FROM order_items", "WHERE order_id = 5;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Order 5 has three items. Each row has a game_id and a quantity.</li></ul>",
   "cheat": [{"code": "SELECT *\nFROM order_items\nWHERE order_id = 5;", "say": "Lists the items in one order."}],
   "remember": REM8[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows does order 7 have in order_items? Choose, then run it to check.",
   "code": L("SELECT *", "FROM order_items", "WHERE order_id = 7;"),
   "options": ["1", "2", "3", "0"], "answer": 1,
   "explain": "Order 7 has two items. One order can hold many items."},
  {"type": "fill", "ask": "Complete the query that counts the orders of customer 18.",
   "code": L("SELECT COUNT(*) AS orders", "FROM [[orders]]", "WHERE [[customer_id]] = [[18]];"),
   "extra": ["customers", "order_id", "4"],
   "explain": "The orders are in the orders table. The foreign key customer_id tells you whose they are."},
  {"type": "code", "title": "Spot the bug: the wrong table",
   "html": "<p>This query should show the <strong>orders</strong> of customer 18. It runs with no error, but it shows the customer, not the orders.</p><ul><li>Fix the table in the FROM line.</li></ul>",
   "starter": L("SELECT *", "FROM customers", "WHERE customer_id = 18;"),
   "hint": "The orders are in the orders table. Change customers to orders.",
   "checks": [same("The result is the four orders of customer 18", "Show the rows of the orders table where customer_id is 18."), need("orders"), RUNS],
   "solution": L("SELECT *", "FROM orders", "WHERE customer_id = 18;")},
  {"type": "code", "title": "Your turn: count one customer's orders",
   "html": "<p>Quinn Taylor is customer <strong>1</strong>. Count how many orders Quinn has placed. Call the column <strong>orders</strong>.</p>",
   "starter": L("-- Count customer 1's orders"),
   "hint": "SELECT COUNT(*) AS orders FROM orders WHERE customer_id = 1;",
   "checks": [one_col("orders"), same("The answer is 4", "Count the rows of the orders table where customer_id is 1. The answer is 4."), need("COUNT"), RUNS],
   "solution": L("SELECT COUNT(*) AS orders", "FROM orders", "WHERE customer_id = 1;")},
  {"type": "code", "title": "Your turn: newest order first",
   "html": "<p>Show the order_id and order_date of customer <strong>18</strong>'s orders, with the newest order first.</p>",
   "starter": L("-- Customer 18, newest first"),
   "hint": "SELECT order_id, order_date FROM orders WHERE customer_id = 18 ORDER BY order_date DESC;",
   "checks": [same("The four orders are in date order, newest first", "Show order_id and order_date for customer 18, with ORDER BY order_date DESC.", order=True), need("ORDER BY"), RUNS],
   "solution": L("SELECT order_id, order_date", "FROM orders", "WHERE customer_id = 18", "ORDER BY order_date DESC;")},
  {"type": "code", "title": "Your turn: what is in order 5?",
   "html": "<p>Show the <strong>game_id</strong> and <strong>quantity</strong> of every item in order <strong>5</strong>.</p>",
   "starter": L("-- The items in order 5"),
   "hint": "SELECT game_id, quantity FROM order_items WHERE order_id = 5;",
   "checks": [same("The result is the three items of order 5", "Show game_id and quantity from order_items where order_id is 5."), need("order_items"), RUNS],
   "solution": L("SELECT game_id, quantity", "FROM order_items", "WHERE order_id = 5;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "reading-two-tables", "title": "Reading Two Tables Together",
 "summary": "Read a simple JOIN, which puts rows from two tables side by side, and change it to answer your own question.",
 "steps": [
  {"type": "learn", "title": "Two tables side by side",
   "html": "<p>So far you looked up a customer by hand. A <strong>JOIN</strong> does the lookup for you. It puts rows from two tables side by side in one result.</p><!--term-->"
           "<p><strong>ON</strong> says which two columns must match. Here, the customer_id in orders must equal the customer_id in customers.</p><!--term-->"
           "<p>Both tables have a column called customer_id, so you write a <strong>dotted name</strong>: the table name, a dot, then the column.</p><!--term-->",
   "terms": [T8["JOIN"], T8["ON"], T8["Dotted name"]],
   "image": img("sql-join-side", ALT8["join"]),
   "code": JOIN7 + L("WHERE orders.order_id = 7;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>One row: order 7 and the name of the customer, Omar Hughes. You did not have to look up the 21.</li><li>You will meet more JOINs in SQL Intermediate. Here you only read them and change them.</li></ul>",
   "cheat": [{"code": "FROM orders\nJOIN customers\nON orders.customer_id\n  = customers.customer_id", "say": "Matches each order to its customer."}]},
  {"type": "quiz", "ask": "What does ON tell SQL in a JOIN?",
   "options": ["Which two columns must match", "Which table to delete", "How many rows to show", "Which row is the first"], "answer": 0,
   "explain": "ON gives the matching rule, such as orders.customer_id = customers.customer_id."},
  {"type": "learn", "title": "Read it line by line",
   "html": "<p>Read a JOIN in the order SQL does it.</p><ol><li><code>FROM orders</code>: start with the orders table.</li><li><code>JOIN customers</code>: bring in the customers table.</li><li><code>ON ...</code>: pair each order with the customer whose customer_id matches.</li><li><code>SELECT</code>: pick the columns you want from both tables.</li></ol>",
   "code": L("SELECT orders.order_id,", "  customers.first_name,", "  orders.order_date", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "ORDER BY orders.order_id", "LIMIT 5;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The result has columns from both tables: the order_id and order_date come from orders, and the first_name comes from customers.</li></ul>",
   "cheat": [{"code": "SELECT orders.order_id,\n  customers.first_name", "say": "Dotted names pick the table."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: whose name does this show for order 12? Choose, then run it to check.",
   "code": JOIN7 + L("WHERE orders.order_id = 12;"),
   "options": ["Vera Ito", "Quinn Taylor", "Omar Hughes", "Ben Hughes"], "answer": 1,
   "explain": "Order 12 holds customer_id 1, and customer 1 is Quinn Taylor."},
  {"type": "quiz", "predict": True, "ask": "Predict: the ON line is missing. There are 60 orders and 25 customers. How many rows does the result have? Choose, then run it to check.",
   "code": L("SELECT COUNT(*) AS total", "FROM orders", "JOIN customers;"),
   "options": ["60", "25", "1,500", "85"], "answer": 2,
   "explain": "Without ON, SQL pairs every order with every customer: 60 times 25 is 1,500 rows. It does not give an error, so check your counts.",
   "remember": REM8[4]},
  {"type": "fill", "ask": "Complete the matching rule.",
   "code": L("SELECT orders.order_id,", "  customers.last_name", "FROM orders", "[[JOIN]] customers", "[[ON]] orders.customer_id", "  = [[customers]].customer_id;"),
   "extra": ["WHERE", "SET", "games"],
   "explain": "JOIN names the second table. ON gives the rule: the two customer_id columns must be equal."},
  {"type": "code", "title": "Spot the bug: no ON",
   "html": "<p>This query should count the orders, one row for each. It runs with no error, but the count is much too big.</p><ul><li>Run it and read the number.</li><li>Add the ON line that matches the two customer_id columns. The count should be <strong>60</strong>.</li></ul>",
   "starter": L("SELECT COUNT(*) AS total", "FROM orders", "JOIN customers;"),
   "hint": "Add ON orders.customer_id = customers.customer_id before the semicolon. Put it on two lines.",
   "checks": [same("The answer is 60", "After the JOIN add ON orders.customer_id = customers.customer_id. The count should be 60."), need("ON"), RUNS],
   "solution": L("SELECT COUNT(*) AS total", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id;")},
  {"type": "code", "title": "Your turn: change the join",
   "html": "<p>This join shows the first name of the customer who placed order 7. Change it so that it shows the <strong>city</strong> of the customer who placed order <strong>30</strong>.</p><ul><li>Show two columns: <strong>order_id</strong> and <strong>city</strong>.</li></ul>",
   "starter": L("SELECT orders.order_id,", "  customers.first_name", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE orders.order_id = 7;"),
   "hint": "Change first_name to city (it is in customers), and 7 to 30.",
   "checks": [same("The result is order 30 with its customer's city", "Show orders.order_id and customers.city for order 30."), need("JOIN"), RUNS],
   "solution": L("SELECT orders.order_id,", "  customers.city", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE orders.order_id = 30;")},
  {"type": "code", "title": "Your turn: orders from Seaview",
   "html": "<p>Count how many orders were placed by customers who live in <strong>Seaview</strong>. The join is written for you.</p><ul><li>Add a WHERE for the city. The city is in the customers table.</li><li>Show one column, called <strong>orders</strong>.</li></ul>",
   "starter": L("SELECT COUNT(*) AS orders", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "-- Add the WHERE here"),
   "hint": "End with WHERE customers.city = 'Seaview';",
   "checks": [one_col("orders"), same("The answer is 11", "Add WHERE customers.city = 'Seaview'; The answer is 11."), need("WHERE"), RUNS],
   "solution": L("SELECT COUNT(*) AS orders", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id", "WHERE customers.city", "  = 'Seaview';")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "why-keys-stop-mistakes", "title": "Why Keys Stop Mistakes",
 "summary": "See what happens when a foreign key points at nothing, find the broken row, and meet UNIQUE.",
 "steps": [
  {"type": "learn", "title": "A foreign key that points at nothing",
   "html": "<p>The customers table has 25 customers, numbered 1 to 25. What if an order is added for customer 999?</p>"
           "<p>That order points at nothing. It is an <strong>orphan row</strong>: a row whose foreign key matches no row in the parent table.</p><!--term-->"
           "<p>Some databases refuse an orphan. SQLite, the database in this course, <strong>lets it in</strong>. It is up to you to look out for it.</p>",
   "terms": [T8["Orphan row"]],
   "image": img("sql-orphan-row", ALT8["orphan"]),
   "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "SELECT COUNT(*) AS orders", "FROM orders;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>No error. The orders table now has 61 rows, and one of them has no customer.</li><li>Press <strong>Reset database</strong> to remove the orphan.</li></ul>",
   "cheat": [{"code": "VALUES (999, '2026-12-21');", "say": "A customer_id that does not exist."}]},
  {"type": "learn", "title": "Find the orphan by counting",
   "html": "<p>A JOIN keeps only the rows that match. An orphan has no match, so it disappears from the join.</p>"
           "<p>The orders table has 61 rows. How many rows does the join find? One order is missing.</p>",
   "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "SELECT COUNT(*) AS joined", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The join finds 60 rows, but the table has 61. The difference, 1, is the orphan.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*) AS joined\nFROM orders\nJOIN customers\nON ...", "say": "A smaller count means orphans."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: two orphan orders are added. How many rows does the join count find? Choose, then run it to check.",
   "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (998, '2026-12-20'),", "  (999, '2026-12-21');", "SELECT COUNT(*) AS joined", "FROM orders", "JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
   "options": ["62", "60", "58", "2"], "answer": 1,
   "explain": "The orphans match no customer, so the join leaves them out. It still finds the original 60 orders."},
  {"type": "learn", "title": "Find the orphan by its number",
   "html": "<p>There is a quicker way when you know the parent's keys. The customers table stops at 25, so any customer_id above 25 cannot match.</p>"
           "<p>Find the orphan, then remove it with DELETE and a WHERE, as you did in Section 6.</p>",
   "code": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (999, '2026-12-21');", "SELECT *", "FROM orders", "WHERE customer_id > 25;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>One row: the orphan, with customer_id 999.</li><li>To remove it you would run <code>DELETE FROM orders WHERE customer_id &gt; 25;</code></li></ul>",
   "cheat": [{"code": "SELECT *\nFROM orders\nWHERE customer_id > 25;", "say": "Finds orders with no customer."}]},
  {"type": "learn", "title": "Keys that refuse duplicates",
   "html": "<p>Some rules do stop mistakes, even in SQLite. A primary key cannot repeat. A column marked <strong>UNIQUE</strong> cannot repeat either.</p><!--term-->"
           "<p>The email column in customers is UNIQUE. This INSERT uses Quinn's email again, so SQL refuses it.</p>",
   "terms": [T8["UNIQUE"]],
   "code": L("INSERT INTO customers", "  (first_name, last_name,", "  email, joined)", "VALUES ('Ann', 'Lee',", "  'quinn.taylor@example.com',", "  '2026-12-21');"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Read the yellow box. It says UNIQUE constraint failed, and it names the column: <code>customers.email</code>.</li><li>No row is added. This rule protects the data, so the error is a good thing.</li></ul>",
   "cheat": [{"code": "email TEXT UNIQUE", "say": "No two rows can share an email."}],
   "remember": REM8[5]},
  {"type": "quiz", "ask": "True or false? SQLite in this course always refuses an order for a customer who does not exist.",
   "options": ["True", "False"], "answer": 1,
   "explain": "SQLite lets an orphan in, so you have to check for orphans yourself. Other databases, such as MySQL, can stop them."},
  {"type": "fill", "ask": "Complete the query that counts the orders that have a customer.",
   "code": L("SELECT [[COUNT]](*) AS joined", "FROM orders", "JOIN customers", "[[ON]] orders.customer_id", "  = customers.[[customer_id]];"),
   "extra": ["WHERE", "SUM", "order_id"],
   "explain": "COUNT(*) counts the matched rows. ON gives the matching rule."},
  {"type": "code", "title": "Spot the bug: a typing mistake",
   "html": "<p>The new order should be for customer <strong>25</strong>, but the typist wrote 225. SQLite does not stop it, so it runs with no error. The order is an orphan.</p><ul><li>Fix the customer_id.</li><li>" + RESET + "</li></ul>",
   "starter": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (225, '2026-12-21');"),
   "hint": "Change 225 to 25.",
   "checks": [state("orders", "The new order is for customer 25", "The new order should have customer_id 25."), need("INSERT INTO"), RUNS],
   "solution": L("INSERT INTO orders", "  (customer_id, order_date)", "VALUES (25, '2026-12-21');")},
  {"type": "code", "title": "Your turn: find the orphans",
   "html": "<p>Two orphan orders were added by mistake. Find them. Show every column of the orders that have a customer_id <strong>above 25</strong>.</p>",
   "starter": ORPH2 + L("-- Find the orphan orders"),
   "hint": "SELECT * FROM orders WHERE customer_id > 25;",
   "checks": [same("The result is the two orphan orders", "Show all the rows of orders where customer_id is above 25."), need("WHERE"), RUNS],
   "solution": ORPH2 + L("SELECT *", "FROM orders", "WHERE customer_id > 25;")},
  {"type": "code", "title": "Your turn: remove the orphans",
   "html": "<p>Remove the two orphan orders. Use the same rule that found them. Do not touch the other orders.</p>",
   "starter": ORPH2 + L("-- Remove the orphan orders"),
   "hint": "DELETE FROM orders WHERE customer_id > 25;",
   "checks": [state("orders", "The orders table is back to its 60 orders", "Remove only the orders with customer_id above 25."), CUSTS, need("DELETE FROM"), need("WHERE"), RUNS],
   "solution": ORPH2 + L("DELETE FROM orders", "WHERE customer_id > 25;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-8-quiz-and-project", "title": "Quiz and Project: Plan a School Library",
 "summary": "Test what you know about keys and linked tables, then plan and build the three tables of a school library.",
 "steps": [
  {"type": "learn", "title": "Section 8 review",
   "html": "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer seven quiz questions.</li><li>Complete two statements by filling in the gaps.</li><li>Do the section project: plan and build a school library.</li></ol><p>Look at the plan. A good plan comes first: three tables, and two arrows that show the links.</p>",
   "image": img("sql-library-plan", ALT8["library"])},
  {"type": "quiz", "ask": "Why is a customer's city stored once, in the customers table, and not in every order?",
   "options": ["It saves space", "SQL cannot store a city twice", "Orders have no room for text", "A city must be a number"], "answer": 0,
   "explain": "One copy saves space, and when the city changes you change one cell, so the data cannot go out of step."},
  {"type": "quiz", "ask": "Which column in order_items points at the games table?",
   "options": ["order_id", "item_id", "quantity", "game_id"], "answer": 3,
   "explain": "game_id holds the primary key of a game, so it is a foreign key. order_id points at orders."},
  {"type": "quiz", "ask": "True or false? Foreign key values can repeat, but primary key values cannot.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Many orders can have the same customer_id. A primary key is different in every row."},
  {"type": "quiz", "ask": "In \"one customer has many orders\", which table is the parent table?",
   "options": ["orders", "customers", "order_items", "games"], "answer": 1,
   "explain": "The parent table owns the primary key. orders is the child table, because it holds the foreign key."},
  {"type": "quiz", "ask": "What does ON do in a JOIN?",
   "options": ["It says which table comes first", "It says what order to sort rows in", "It says which two columns must match", "It says which columns to show"], "answer": 2,
   "explain": "ON gives the matching rule, such as orders.customer_id = customers.customer_id."},
  {"type": "quiz", "ask": "True or false? An order for a customer who does not exist is an orphan row.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Its foreign key points at nothing, so it is an orphan."},
  {"type": "quiz", "ask": "True or false? The join count is smaller than the table's row count. This can mean there are orphans.",
   "options": ["True", "False"], "answer": 0,
   "explain": "A join keeps only the rows that match, so orphans are left out and the count is smaller."},
  {"type": "fill", "ask": "Complete the loans table so that it points at the members table.",
   "code": L("CREATE TABLE loans (", "  loan_id INTEGER PRIMARY KEY,", "  member_id INTEGER", "    [[REFERENCES]] members", "      ([[member_id]])", ");"),
   "extra": ["KEY", "loan_id", "LINK"],
   "explain": "REFERENCES, then the parent table's name, then its key in brackets."},
  {"type": "fill", "ask": "Complete the join that shows the title of each borrowed book.",
   "code": L("SELECT books.title", "FROM loans", "[[JOIN]] books", "[[ON]] loans.book_id", "  = books.[[book_id]];"),
   "extra": ["WHERE", "SET", "loan_id"],
   "explain": "JOIN brings in the books table. ON says the two book_id columns must match."},
  {"type": "code", "title": "Project: Plan a school library", "project": True,
   "html": "<p>A school library needs to know who borrowed which book. The picture shows the plan: <strong>members</strong> and <strong>books</strong> are parent tables, and <strong>loans</strong> is the child table with two foreign keys. Build it. Put a comment above each job.</p><ol>"
           "<li><strong>Members.</strong> Make <strong>members</strong>: member_id (INTEGER PRIMARY KEY AUTOINCREMENT), name (TEXT NOT NULL) and form (TEXT).</li>"
           "<li><strong>Books.</strong> Make <strong>books</strong>: book_id (INTEGER PRIMARY KEY AUTOINCREMENT), title (TEXT NOT NULL) and author (TEXT).</li>"
           "<li><strong>Loans.</strong> Make <strong>loans</strong>: loan_id (INTEGER PRIMARY KEY AUTOINCREMENT), member_id (INTEGER, REFERENCES members), book_id (INTEGER, REFERENCES books) and loan_date (TEXT).</li>"
           "<li><strong>Fill members and books.</strong> Members: Lena Fox, form 8A, and Max Rowe, form 8B. Books: Moon Pirates by Ada Kay, Cake Wars by Max Rowe and Blue Cat by Ada Kay.</li>"
           "<li><strong>Add four loans</strong> (member, book, date): 1, 1, 2026-12-01. 1, 2, 2026-12-02. 2, 3, 2026-12-03. And 9, 1, 2026-12-04, where the librarian typed the wrong member.</li>"
           "<li><strong>Remove the orphan.</strong> Delete the loan for member 9.</li>"
           "<li><strong>Check.</strong> The last query is written for you. It shows who borrowed what. Keep it as your last statement.</li></ol>"
           "<p>Press Reset database before you start, if you ran any of these already.</p>",
   "starter": L("-- 1: members", "-- 2: books", "-- 3: loans", "-- 4: fill members and books", "-- 5: four loans", "-- 6: remove the orphan", "-- 7: check (keep this)", "SELECT members.name,", "  books.title", "FROM loans", "JOIN members", "ON loans.member_id", "  = members.member_id", "JOIN books", "ON loans.book_id", "  = books.book_id;"),
   "hint": "CREATE TABLE three times (members and books first), INSERT INTO three times, then DELETE FROM loans WHERE member_id = 9; In loans write member_id INTEGER REFERENCES members(member_id), and the same for books.",
   "checks": [shape("members", "Job 1: members has member_id (key), name (NOT NULL) and form", "Make members with member_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL and form TEXT."),
              shape("books", "Job 2: books has book_id (key), title (NOT NULL) and author", "Make books with book_id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL and author TEXT."),
              shape("loans", "Job 3: loans has loan_id (key), member_id, book_id and loan_date", "Make loans with loan_id INTEGER PRIMARY KEY AUTOINCREMENT, member_id INTEGER, book_id INTEGER and loan_date TEXT."),
              has_ref("loans", "members", "Job 3: loans.member_id references members", "Add REFERENCES members(member_id) to the member_id column."),
              has_ref("loans", "books", "Job 3: loans.book_id references books", "Add REFERENCES books(book_id) to the book_id column."),
              peek("SELECT name, form FROM members ORDER BY member_id", "Job 4: the two members are in the table", "Add Lena Fox (8A) and Max Rowe (8B) to members."),
              peek("SELECT title, author FROM books ORDER BY book_id", "Job 4: the three books are in the table", "Add Moon Pirates, Cake Wars and Blue Cat with their authors."),
              peek("SELECT member_id, book_id, loan_date FROM loans ORDER BY loan_id", "Jobs 5 and 6: three good loans, and the loan for member 9 is gone", "Add the four loans, then delete the one for member 9."),
              GAMES, CUSTS,
              same("Job 7: the last query shows three loans", "Keep the check query as your last statement. It shows 3 loans when the tables are right."),
              need("CREATE TABLE", 3), need("INSERT INTO", 3), need("DELETE FROM"), need("REFERENCES", 2), RUNS],
   "solution": L("-- 1: members", "CREATE TABLE members (", "  member_id INTEGER", "    PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT NOT NULL,", "  form TEXT", ");",
                 "-- 2: books", "CREATE TABLE books (", "  book_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  title TEXT NOT NULL,", "  author TEXT", ");",
                 "-- 3: loans", "CREATE TABLE loans (", "  loan_id INTEGER PRIMARY KEY", "    AUTOINCREMENT,", "  member_id INTEGER", "    REFERENCES members", "      (member_id),", "  book_id INTEGER", "    REFERENCES books", "      (book_id),", "  loan_date TEXT", ");",
                 "-- 4: fill members and books", "INSERT INTO members", "  (name, form)", "VALUES ('Lena Fox', '8A'),", "  ('Max Rowe', '8B');", "INSERT INTO books", "  (title, author)", "VALUES ('Moon Pirates',", "  'Ada Kay'),", "  ('Cake Wars', 'Max Rowe'),", "  ('Blue Cat', 'Ada Kay');",
                 "-- 5: four loans", "INSERT INTO loans", "  (member_id, book_id,", "  loan_date)", "VALUES (1, 1, '2026-12-01'),", "  (1, 2, '2026-12-02'),", "  (2, 3, '2026-12-03'),", "  (9, 1, '2026-12-04');",
                 "-- 6: remove the orphan", "DELETE FROM loans", "WHERE member_id = 9;",
                 "-- 7: check (keep this)", "SELECT members.name,", "  books.title", "FROM loans", "JOIN members", "ON loans.member_id", "  = members.member_id", "JOIN books", "ON loans.book_id", "  = books.book_id;")},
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

    def scratch(setup, sql, exp, err=None):
        nonlocal bad
        d = sqlite3.connect(":memory:")
        sqlite3.connect(DB).backup(d)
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

    want("SELECT COUNT(*), MAX(customer_id) FROM customers", [(25, 25)])
    want("SELECT COUNT(*) FROM orders", [(60,)])
    want("SELECT first_name, last_name, city, email FROM customers WHERE customer_id = 1", [("Quinn", "Taylor", "Stonehaven", "quinn.taylor@example.com")])
    want("SELECT order_id FROM orders WHERE customer_id = 1 ORDER BY order_id", [(3,), (12,), (27,), (49,)])
    want("SELECT first_name, last_name FROM customers WHERE customer_id = 22", [("Ben", "Hughes")])
    want("SELECT order_id FROM orders WHERE customer_id = 22 ORDER BY order_id", [(9,), (35,), (44,), (59,), (60,)])
    want("SELECT COUNT(*) FROM orders WHERE customer_id = 18", [(4,)])
    want("SELECT customer_id FROM orders WHERE order_id IN (7, 12, 20, 30) ORDER BY order_id", [(21,), (1,), (12,), (11,)])
    want("SELECT first_name, last_name FROM customers WHERE customer_id = 21", [("Omar", "Hughes")])
    want("SELECT COUNT(*) FROM order_items WHERE order_id IN (5, 7)", [(5,)])
    want("SELECT COUNT(*) FROM order_items WHERE order_id = 5", [(3,)])
    want("SELECT COUNT(*) FROM order_items WHERE order_id = 7", [(2,)])
    want("SELECT COUNT(*) FROM orders JOIN customers", [(1500,)])
    want("SELECT COUNT(*) FROM orders JOIN customers ON orders.customer_id = customers.customer_id", [(60,)])
    want("SELECT COUNT(*) FROM orders JOIN customers ON orders.customer_id = customers.customer_id WHERE customers.city = 'Seaview'", [(11,)])
    want("SELECT COUNT(*) FROM orders WHERE customer_id > 25", [(0,)])
    want("SELECT COUNT(*) FROM sqlite_master WHERE name IN ('flat_orders', 'pets', 'visits', 'teachers', 'classes', 'members', 'books', 'loans')", [(0,)])
    # behaviour on scratch copies
    scratch("INSERT INTO orders (customer_id, order_date) VALUES (999, '2026-12-21');", "SELECT COUNT(*) FROM orders", [(61,)])
    scratch("INSERT INTO orders (customer_id, order_date) VALUES (999, '2026-12-21');", "SELECT COUNT(*) FROM orders JOIN customers ON orders.customer_id = customers.customer_id", [(60,)])
    scratch("INSERT INTO orders (customer_id, order_date) VALUES (998, '2026-12-20'), (999, '2026-12-21');", "SELECT COUNT(*) FROM orders JOIN customers ON orders.customer_id = customers.customer_id", [(60,)])
    scratch("INSERT INTO orders (customer_id, order_date) VALUES (70, '2026-12-20'), (71, '2026-12-21');", "SELECT order_id FROM orders WHERE customer_id > 25", [(61,), (62,)])
    scratch("INSERT INTO customers (first_name, last_name, email, joined) VALUES ('Ann', 'Lee', 'quinn.taylor@example.com', '2026-12-21');", "SELECT 1", [], err="UNIQUE constraint failed: customers.email")
    scratch("CREATE TABLE pets (pet_id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE visits (visit_id INTEGER PRIMARY KEY, pet_id INTEGER REFERENCES pets(pet_id), d TEXT); INSERT INTO visits VALUES (1, 77, 'x');", "SELECT COUNT(*) FROM visits", [(1,)])
    print("facts checked:", 17 + 7, "problems:", bad)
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
    json.dump({"lessons": lessons}, open(SC / "section-8.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-8.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
