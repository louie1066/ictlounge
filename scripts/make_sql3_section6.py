"""Builds content/sql-course-3/section-6.json (SQL Advanced, Section 6 Rules That Run Themselves). Run: python3 scripts/make_sql3_section6.py
Same pattern as make_sql3_section5.py. Every lesson uses "shop-extra" (set on section 6 in course.json). Small tables such as club_points
and price_history are made inside the examples; DROP ... IF EXISTS lines clear away the last try, so an example can be run again.
Triggers are marked with two checks: works() (a "trigger_works" check: hidden statements fire the trigger, and the result must match the
solution's) and refuses() (the trigger must say no to some statements and yes to others). Any trigger name is accepted.
Diagrams: scripts/make_sql3_diagrams.py (section_6). Notes: scripts/make_sql3_notes6.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section6 import state, peek   # noqa: E402
from make_sql2_section5 import refuses   # noqa: E402
from make_sql3_section1 import (EXTRA, L, RUNS, same, need, quiz, predict, fill, task, builder, TRY,   # noqa: E402
                                test_lessons, check_lines, save)

ALT6 = {
    "upsert": "What an UPSERT does. A new row, customer 3 with 10 points, goes to the club_points table. SQL asks: is customer 3 there already? If no, the row is added. If yes, DO UPDATE adds the points, so 50 becomes 60.",
    "fires": "How a trigger works. You type one INSERT: a sale of 2 copies of game 1. The trigger sale_stock sees the new row and runs an UPDATE by itself. The stock of Space Racer goes from 12 to 10.",
    "oldnew": "Which words a trigger can use. INSERT has only NEW. UPDATE has OLD and NEW. DELETE has only OLD. An example of UPDATE: OLD.price is 19.99 and NEW.price is 17.99.",
    "saysno": "A BEFORE trigger is like a guard at a door. Drum Planet has 5 in stock. A sale of 3 is let through and saved. A sale of 9 is stopped with the message Not enough in stock, and nothing is saved.",
    "double": "The stock changes twice. A sale of 2 copies is saved. The trigger takes 2 from the stock, so 12 becomes 10. Then the app takes 2 as well, so 10 becomes 8. The right answer is 10.",
    "chain": "A trigger chain. A sale of 3 copies of Drum Planet is added to order_items. The first trigger changes the stock from 5 to 2. That change starts the second trigger, which adds the game to the reorder table.",
    "choose": "Which tool for the job? To fill in a missing value, use DEFAULT. For a rule about one row, use CHECK. For a total that is always right, use a view. To add a row or update it, use UPSERT. To change another table by itself, use an AFTER trigger. To say no after looking in another table, use a BEFORE trigger.",
}

# Key word cards, as approved by Mark (23 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T6 = {c["word"]: c for c in [
    _c("UPSERT", "Adds a row, or updates it if it is already there.", "INSERT ... ON CONFLICT ..."),
    _c("ON CONFLICT", "Says what to do when the key is already used.", "ON CONFLICT (customer_id)", "ON CONFLICT"),
    _c("excluded", "The new row that could not be added.", "points + excluded.points", "excluded.points"),
    _c("DO NOTHING", "Skips the new row and keeps the old one, with no error.", "ON CONFLICT (customer_id) DO NOTHING", "DO NOTHING"),
    _c("Trigger", "SQL that runs by itself when a table changes.", "CREATE TRIGGER sale_stock", "TRIGGER"),
    _c("AFTER INSERT ON", "Runs the trigger after a row is added to this table.", "AFTER INSERT ON order_items", "AFTER INSERT ON"),
    _c("BEGIN ... END", "Holds the statements that the trigger runs.", "BEGIN UPDATE ...; END;"),
    _c("NEW", "The row that was just added.", "NEW.quantity", "NEW"),
    _c("OLD", "The row as it was before the change.", "OLD.price", "OLD"),
    _c("AFTER UPDATE OF", "Runs the trigger only when this column is updated.", "AFTER UPDATE OF price ON games", "UPDATE OF price"),
    _c("WHEN", "A test. The trigger runs only if it is true.", "WHEN OLD.price <> NEW.price", "WHEN"),
    _c("History table", "A table that keeps the old values.", "price_history"),
    _c("BEFORE", "Runs the trigger before the change is made.", "BEFORE INSERT ON order_items", "BEFORE"),
    _c("RAISE()", "Stops the change and shows your own message.", "RAISE(ABORT, 'Not enough in stock')", "RAISE"),
    _c("Look in another table", "A trigger can check a different table. CHECK cannot.", "(SELECT stock FROM games ...)"),
    _c("DROP TRIGGER", "Removes a trigger. The data stays.", "DROP TRIGGER sale_stock;", "DROP TRIGGER"),
    _c("Hidden work", "A change you did not type, made by a trigger.", "stock: 12, then 10", "10"),
    _c("Trigger chain", "One trigger makes a change that starts another.", "sale > stock > reorder list"),
]}

# Remember boxes, as approved by Mark (23 Dec 2026).
REM6 = {
    1: ["UPSERT is one statement: add the row, or update it if it is there.", "The column after ON CONFLICT must be a PRIMARY KEY or UNIQUE.", "<code>points</code> is the value in the table. <code>excluded.points</code> is the new value."],
    2: ["You create a trigger once. Then it runs every time.", "Put a semicolon after each statement inside BEGIN ... END, and one after END.", "This BEGIN does not start a transaction, so there is no COMMIT."],
    3: ["INSERT has only NEW. DELETE has only OLD. UPDATE has both.", "The trigger runs once for each row. Change 9 prices, and it runs 9 times.", "AFTER UPDATE OF runs even if the new value is the same. Use WHEN to skip those rows."],
    4: ["<code>RAISE(ABORT, ...)</code> stops the statement and shows your message.", "If one row is refused, none of the rows in that INSERT are added.", "Use CHECK for a rule about one row. Use a trigger when the rule needs another table."],
    5: ["If a number changes and you do not know why, look for a trigger in the Tables panel.", "If your app and a trigger both change the stock, it changes twice.", "Try the simplest tool first: DEFAULT, CHECK, a foreign key or a view."],
    6: ["You run an UPSERT yourself. A trigger runs by itself.", "Use AFTER to do more work. Use BEFORE to say no.", "Test a trigger twice: with a change it should act on, and one it should not."],
}

# ---------- Code used more than once ----------
deep = lambda lines: ["  " + x for x in lines]   # noqa: E731


def table(name, *cols):
    """A small table, made again each time the code runs. A long column goes on two lines"""
    return L("DROP TABLE IF EXISTS", f"  {name};", "CREATE TABLE", f"  {name} (", *cols, ");")


def key(col="customer_id"):
    return [f"  {col}", "    INTEGER PRIMARY KEY,"]


def trigger(name, when, on, body, test=(), drop=True):
    """A trigger. when: "AFTER INSERT"; test: the WHEN lines; body: the statements between BEGIN and END"""
    clear = L("DROP TRIGGER IF EXISTS", f"  {name};") if drop else []
    head = [f"{when} ON {on}"] if len(f"{when} ON {on}") <= 30 else [when, f"  ON {on}"]
    return clear + L(f"CREATE TRIGGER {name}", *head, *test, "BEGIN", *deep(body), "END;")


def sale(*rows):
    """New rows in order_items, in order 60: (game_id, quantity)"""
    return L("INSERT INTO order_items (", "  order_id, game_id, quantity)", *[("VALUES " if k == 0 else "  ") + f"(60, {g}, {q})" + (";" if k == len(rows) - 1 else ",") for k, (g, q) in enumerate(rows)])


def stock(*ids):
    return L("SELECT title, stock", "FROM games", f"WHERE game_id = {ids[0]};" if len(ids) == 1 else f"WHERE game_id IN ({', '.join(map(str, ids))});")


def works(label, fail, *tries):
    """The learner's trigger does the same as the solution's. tries: (hidden statements that fire it, query to look at)"""
    return {"type": "trigger_works", "label": label, "fail": fail, "tries": [{"do": d, "see": s} for d, s in tries]}


BUY = lambda g, q: f"INSERT INTO order_items (order_id, game_id, quantity) VALUES (60, {g}, {q})"   # noqa: E731
CLUB = L(*table("club_points", *key(), "  points INTEGER"), "INSERT INTO club_points", "VALUES (3, 50), (5, 20);")
CONFLICT = "ON CONFLICT (customer_id)"
ADDUP = L("DO UPDATE SET", "  points =", "    points + excluded.points;")
SHOWCLUB = L("SELECT * FROM club_points;")
TAKE = L("UPDATE games", "SET stock =", "  stock - NEW.quantity", "WHERE game_id = NEW.game_id;")
SALE = trigger("sale_stock", "AFTER INSERT", "order_items", TAKE)
HISTORY = table("price_history", "  game_id INTEGER,", "  old_price REAL,", "  new_price REAL")
LOG = L("INSERT INTO price_history", "VALUES (OLD.game_id,", "  OLD.price, NEW.price);")
PRICES = trigger("price_log", "AFTER UPDATE OF price", "games", LOG)
CHANGED = L("WHEN OLD.price <> NEW.price")
STOP = lambda words: L("SELECT RAISE(ABORT,", f"  '{words}');")   # noqa: E731
OVER = L("WHEN NEW.quantity > (", "  SELECT stock FROM games", "  WHERE game_id = NEW.game_id)")
TOOMANY = trigger("too_many", "BEFORE INSERT", "order_items", STOP("Not enough in stock"), OVER)
REORDER = table("reorder", *key("game_id"), "  stock INTEGER")
LOWBODY = L("INSERT INTO reorder", "VALUES (NEW.game_id,", "  NEW.stock)", "ON CONFLICT (game_id)", "DO UPDATE SET", "  stock = excluded.stock;")
LOW = trigger("low_stock", "AFTER UPDATE OF stock", "games", LOWBODY, L("WHEN NEW.stock < 5"))
ORDER = L("INSERT INTO orders", "VALUES (61, 3, '2026-12-01');")

SELLS = works("A sale takes the right number from the stock", "Take <code>NEW.quantity</code> from the stock of the game in <code>NEW.game_id</code>, and leave the other games alone.",
              ("UPDATE games SET stock = 20; " + BUY(7, 4), "SELECT game_id, stock FROM games"), ("UPDATE games SET stock = 20; " + BUY(12, 1) + "; " + BUY(12, 3), "SELECT game_id, stock FROM games"))
CLEARS = "The DROP lines clear away your last try, so you can run the code again."
NOTYET = "<li>Test it with a change that is <strong>allowed</strong>. A change that is refused stops your code with an error, so take it out before you press Submit. Submit tries both kinds for you.</li>"
TRIGGER = need("CREATE TRIGGER")

lessons = []
learn, lesson = builder(T6, ALT6, REM6, lessons)

# ---------- Lesson 1 ----------
SCORES = L(*table("scores", "  player TEXT PRIMARY KEY,", "  best INTEGER"), "INSERT INTO scores", "VALUES ('Ada', 70),", "  ('Ben', 90);")
lesson("upsert-add-or-update", "UPSERT: Add or Update",
 "Write one statement that adds a new row, or updates the row if it is already there.",
 learn("The row is already there",
   "<p>The shop has a club. Members get points when they buy games. The table <code>club_points</code> has one row for each member.</p>"
   "<p>Ella is customer 3, and she has 50 points. She gets 10 more. What happens if you add a new row for her?</p>",
   code=L(*CLUB, "INSERT INTO club_points", "VALUES (3, 10);"), err="UNIQUE constraint failed",
   after=[TRY + ". It stops with an error, because customer_id is the primary key and 3 is already used.", "For Ella you need UPDATE. For a new member you need INSERT.", "It would be easier if one statement could do both."]),
 learn("Add it, or update it",
   "<p>An <strong>UPSERT</strong> does both jobs. The name is a mix of <strong>up</strong>date and in<strong>sert</strong>.</p><!--term-->"
   "<p>Start with a normal INSERT. Then <strong>ON CONFLICT</strong> says what to do if the key is already there.</p><!--term-->",
   ["UPSERT", "ON CONFLICT"], pic=("sql3-upsert", "upsert"), code=L(*CLUB, "INSERT INTO club_points", "VALUES (3, 10)", CONFLICT, "DO UPDATE SET", "  points = points + 10;", *SHOWCLUB),
   after=[TRY + ". Customer 3 now has 60 points.", "Change <code>(3, 10)</code> to <code>(8, 10)</code> and run it again. Customer 8 is not there, so a new row is added.", "There is one semicolon, at the very end. The INSERT and the ON CONFLICT part are one statement.", CLEARS],
   cheat=[("INSERT INTO ...\nVALUES (...)\nON CONFLICT (key_column)\nDO UPDATE SET ...;", "Adds a row, or updates it if the key is there.")]),
 learn("Use the new value",
   "<p>In the last example you typed 10 twice. With many rows, each one can have a different number.</p>"
   "<p><strong>excluded</strong> is the new row that could not be added. So <code>excluded.points</code> is the number of new points.</p><!--term-->",
   ["excluded"], code=L(*CLUB, "INSERT INTO club_points", "VALUES (3, 10), (5, 25),", "  (8, 40)", CONFLICT, *ADDUP, *SHOWCLUB),
   after=[TRY + ". Customer 3 has 60, customer 5 has 45, and customer 8 is new with 40.", "<code>points</code> on its own is the number in the table now.", "To <strong>replace</strong> the old value and not add to it, write <code>points = excluded.points</code>."],
   cheat=[("excluded.points", "The value in the new row, inside DO UPDATE SET.")]),
 learn("Leave it alone",
   "<p>Sometimes the old row should stay as it is. You want to add only the people who are missing.</p><p>For that, write <strong>DO NOTHING</strong>.</p><!--term-->",
   ["DO NOTHING"], code=L(*CLUB, "INSERT INTO club_points", "VALUES (3, 0), (11, 0)", CONFLICT, "DO NOTHING;", *SHOWCLUB),
   after=[TRY + ". Customer 11 is added with 0 points. Customer 3 still has 50.", "There is no error, so you may not notice that a row was skipped. Check with SELECT."],
   cheat=[("ON CONFLICT (key_column)\nDO NOTHING;", "Skips a row whose key is there already.")], rem=1),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> write <code>ON DUPLICATE KEY UPDATE</code>. You do not name the column. Give the new row a name after VALUES, such as <code>AS new</code>, and then use <code>new.points</code>.</li>"
   "<li><strong>SQL Server:</strong> there is no ON CONFLICT. It has a different statement, called <code>MERGE</code>.</li></ul>"),
 quiz("In DO UPDATE SET points = points + excluded.points, what is excluded.points?", ["The points in the new row", "The points in the table now", "The points after the change", "The points that were deleted"], "excluded is the new row that could not be added. The word points on its own is the value in the table."),
 quiz("You add 5 new members with one INSERT. One of them is in the table already, and her row must not change. What do you write?", ["ON CONFLICT (customer_id) DO NOTHING", "ON CONFLICT (customer_id) DO UPDATE", "WHERE customer_id IS NULL", "ORDER BY customer_id"], "DO NOTHING skips her row and adds the other four."),
 predict("Predict: customer 5 has 20 points at the start. How many points will this show?",
   L(*CLUB, "INSERT INTO club_points", "VALUES (5, 30)", CONFLICT, *ADDUP, "SELECT points", "FROM club_points", "WHERE customer_id = 5;"), ["50", "30", "20", "An error"], "Customer 5 is there already, so SQL updates the row: 20 + 30 = 50."),
 fill("Complete the code. Ada has won again. If she is in the table, add 1 to her total.",
   L("CREATE TABLE wins (", "  name TEXT PRIMARY KEY,", "  total INTEGER);", "INSERT INTO wins", "VALUES ('Ada', 1)", "ON CONFLICT [[(name)]]", "DO [[UPDATE SET]]", "  total = total + 1;"), ["(total)", "NOTHING", "INSERT INTO"], "The key is name, so name goes after ON CONFLICT. Then DO UPDATE SET says how to change the row."),
 task("Spot the bug: the wrong column", "<p>This code should give <strong>10</strong> points to customer 3 and <strong>15</strong> points to customer 9. It stops with an error. Fix it.</p>",
   L(*CLUB, "INSERT INTO club_points", "VALUES (3, 10), (9, 15)", "ON CONFLICT (points)", *ADDUP, *SHOWCLUB), "ON CONFLICT needs the column that must be different in every row. Which column is the primary key?",
   [state("club_points", "Customer 3 has 60 points, customer 5 has 20 and customer 9 has 15", "Put the primary key after ON CONFLICT. Do not change the points."), need("ON CONFLICT"), RUNS],
   L(*CLUB, "INSERT INTO club_points", "VALUES (3, 10), (9, 15)", CONFLICT, *ADDUP, *SHOWCLUB)),
 task("Your turn: a new high score", "<p>The table <code>scores</code> has the best score of each player. Ada has 70 and Ben has 90.</p><p>With <strong>one</strong> INSERT, add <strong>Ada with 85</strong> and <strong>Cy with 40</strong>. If a player is there already, <strong>replace</strong> their best score with the new one. Then show the table.</p>",
   L("-- A new high score", *SCORES), "INSERT INTO scores VALUES ('Ada', 85), ('Cy', 40) ON CONFLICT (player) DO UPDATE SET best = excluded.best;",
   [state("scores", "Ada has 85, Ben has 90 and Cy has 40", "Use one UPSERT for Ada and Cy. Replace the score, and do not add to it."), need("ON CONFLICT"), RUNS],
   L("-- A new high score", *SCORES, "INSERT INTO scores", "VALUES ('Ada', 85),", "  ('Cy', 40)", "ON CONFLICT (player)", "DO UPDATE SET", "  best = excluded.best;", "SELECT * FROM scores;")),
 task("Your turn: only the new ones", "<p>Customers <strong>3, 8 and 11</strong> want to be in the club. Add all three with <strong>0</strong> points, in one INSERT. If a customer is in the club already, <strong>do not change</strong> their points. Then show the table.</p>",
   L("-- Only the new ones", *CLUB), "Write the three rows after VALUES. Then use ON CONFLICT (customer_id) DO NOTHING;",
   [state("club_points", "Customers 8 and 11 have 0 points, and customer 3 still has 50", "Add three rows with 0 points, and skip the ones that are there already."), need("DO NOTHING"), RUNS],
   L("-- Only the new ones", *CLUB, "INSERT INTO club_points", "VALUES (3, 0), (8, 0),", "  (11, 0)", CONFLICT, "DO NOTHING;", *SHOWCLUB)))

# ---------- Lesson 2 ----------
WELCOME = trigger("welcome", "AFTER INSERT", "customers", L("INSERT INTO club_points", "VALUES (", "  NEW.customer_id, 100);"))
KIT = L("INSERT INTO customers", "VALUES (26, 'Kit', 'Moss',", "  'kit.moss@example.com',", "  'Oakport', '2026-12-01');")
COUNTS = table("order_counts", *key(), "  total INTEGER")
COUNTER = trigger("count_orders", "AFTER INSERT", "orders", L("INSERT INTO order_counts", "VALUES (NEW.customer_id, 1)", CONFLICT, "DO UPDATE SET", "  total = total + 1;"))
ONEONLY = trigger("sale_stock", "AFTER INSERT", "order_items", L("UPDATE games", "SET stock = stock - 1", "WHERE game_id = NEW.game_id;"))
lesson("your-first-trigger", "Your First Trigger",
 "Write a rule that changes the stock by itself every time a game is sold.",
 learn("The job you forget",
   "<p>When the shop sells a game, there are two jobs. Add a row to <code>order_items</code>, and take the number sold from the <code>stock</code> in <code>games</code>.</p><p>Space Racer is game 1, with 12 in stock. The shop sells 2.</p>",
   code=L(*sale((1, 2)), *stock(1)),
   after=[TRY + ". The stock is still 12. Somebody forgot the second job!", "Now the shop thinks it has 2 games that it does not have."]),
 learn("A rule that runs by itself",
   "<p>The database can do the second job for you. A <strong>trigger</strong> is SQL that you save in the database. When a table changes, the trigger runs by itself.</p><!--term--><p>It is like a light that comes on when you open the fridge. You open the door, and the light does its own job.</p>",
   ["Trigger"], pic=("sql3-trigger-fires", "fires")),
 learn("Write the trigger",
   "<p>Here is the whole trigger. It has three parts:</p>"
   "<p><strong>When does it run?</strong> <code>AFTER INSERT ON order_items</code> means: each time a row is added to that table.</p><!--term-->"
   "<p><strong>What does it do?</strong> The statements go between <code>BEGIN</code> and <code>END</code>.</p><!--term-->"
   "<p><strong>Which row?</strong> <code>NEW</code> is the row that was just added. So <code>NEW.quantity</code> is the number sold.</p><!--term-->",
   ["AFTER INSERT ON", "BEGIN ... END", "NEW"], code=L(*SALE, *sale((1, 2)), *stock(1)),
   after=[TRY + ". The stock is 10, and you did not type an UPDATE for this sale.", "Run it again. There is one more sale, so the stock goes down to 8.", "The trigger is in the <strong>Tables panel</strong>, with its table and the time it runs.", CLEARS],
   cheat=[("CREATE TRIGGER name\nAFTER INSERT ON table_name\nBEGIN\n  ...;\nEND;", "SQL that runs after each new row."), ("NEW.quantity", "A value in the row that was just added.")]),
 learn("It works for every row",
   "<p>You create a trigger once. After that it watches the table all the time.</p><p>What if one INSERT adds two rows?</p>",
   code=L(*SALE, *sale((1, 2), (3, 5)), *stock(1, 3)),
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "Space Racer goes from 12 to 10, and Frost Dash goes from 38 to 33.", "The trigger ran two times, once for each new row. Each time, NEW was a different row."], rem=2),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> after the table name you must also write <code>FOR EACH ROW</code>. SQLite lets you write it too, but you do not need it.</li>"
   "<li><strong>SQL Server:</strong> there is no NEW. A trigger reads the new rows from a table called <code>inserted</code>, and it runs once for the whole statement.</li></ul>"),
 quiz("A trigger runs AFTER INSERT ON orders. What does NEW.customer_id give you?", ["The customer in the order just added", "The customer with the highest number", "The customer who joined last", "The customer in the first order"], "NEW is the row that was just added to the table, so NEW.customer_id is the customer in that row."),
 quiz("The shop makes 200 sales a day. How many times must it run CREATE TRIGGER?", ["Once, and then it stays", "Once for each sale", "Once every morning", "Once for each game"], "The trigger is saved in the database. It runs by itself for every sale until you remove it."),
 predict("Predict: Frost Dash has 38 in stock. What number will this show?",
   L(*trigger("sale_stock", "AFTER INSERT", "order_items", TAKE, drop=False), *sale((3, 8)), "SELECT stock FROM games", "WHERE game_id = 3;"), ["30", "38", "37", "46"], "The trigger takes NEW.quantity from the stock: 38 - 8 = 30."),
 fill("Complete the trigger. It should run each time an order is added.",
   L("CREATE TABLE messages (", "  customer_id INTEGER);", "CREATE TRIGGER say_thanks", "[[AFTER INSERT ON]] orders", "BEGIN", "  INSERT INTO messages", "  VALUES ([[NEW]].customer_id);", "[[END]];"), ["AFTER ORDER BY", "COMMIT", "INTO"], "AFTER INSERT ON names the table to watch, NEW is the row just added, and END finishes the trigger."),
 task("Spot the bug: always one", "<p>This trigger should take the number sold from the stock. The shop sells <strong>3</strong> copies of Frost Dash, but the stock goes down by only <strong>1</strong>. Fix the trigger.</p>",
   L(*ONEONLY, *sale((3, 3)), *stock(3)), "The trigger takes 1 every time. Which value has the number that was sold?",
   [SELLS, TRIGGER, RUNS], L(*SALE, *sale((3, 3)), *stock(3))),
 task("Your turn: welcome!", "<p>Every new customer gets <strong>100</strong> club points. Write a trigger that runs after a row is added to <code>customers</code>. It should add a row to <code>club_points</code> with the new <strong>customer_id</strong> and <strong>100</strong>.</p><ul><li>The code adds a customer called Kit, so you can see if your trigger works.</li><li>Write your trigger in the gap, above Kit's row.</li></ul>",
   L("-- Welcome!", *CLUB, "", "-- Your trigger:", "", "-- A new customer:", *KIT, *SHOWCLUB), "CREATE TRIGGER welcome AFTER INSERT ON customers BEGIN INSERT INTO club_points VALUES (NEW.customer_id, 100); END;",
   [works("A new customer gets 100 points", "Add a row to <code>club_points</code> with <code>NEW.customer_id</code> and 100.", ("INSERT INTO customers VALUES (90, 'Test', 'One', 'test.one@example.com', NULL, '2026-12-02')", "SELECT * FROM club_points WHERE customer_id = 90")), TRIGGER, RUNS],
   L("-- Welcome!", *CLUB, "", "-- Your trigger:", *WELCOME, "", "-- A new customer:", *KIT, *SHOWCLUB)),
 task("Your turn: count the orders", "<p>The table <code>order_counts</code> is empty. Write a trigger that counts new orders for each customer.</p><p>After a row is added to <code>orders</code>:</p><ul><li>if the customer is not in <code>order_counts</code>, add them with a total of <strong>1</strong></li><li>if they are there, add <strong>1</strong> to their total.</li></ul><p>You can put an UPSERT inside a trigger. The code adds two orders for customer 3, so the total should be 2.</p>",
   L("-- Count the orders", *COUNTS, "", "-- Your trigger:", "", "-- Two orders:", "INSERT INTO orders", "VALUES (61, 3, '2026-12-01'),", "  (62, 3, '2026-12-02');", "SELECT * FROM order_counts;"), "Inside BEGIN ... END: INSERT INTO order_counts VALUES (NEW.customer_id, 1) ON CONFLICT (customer_id) DO UPDATE SET total = total + 1;",
   [works("The first order adds a row, and the next ones add 1", "Use an UPSERT in the trigger, with <code>NEW.customer_id</code> and 1.", ("DELETE FROM order_counts; INSERT INTO orders VALUES (91, 7, '2026-12-03'); INSERT INTO orders VALUES (92, 7, '2026-12-03'); INSERT INTO orders VALUES (93, 9, '2026-12-03')", "SELECT * FROM order_counts")), TRIGGER, RUNS],
   L("-- Count the orders", *COUNTS, "", "-- Your trigger:", *COUNTER, "", "-- Two orders:", "INSERT INTO orders", "VALUES (61, 3, '2026-12-01'),", "  (62, 3, '2026-12-02');", "SELECT * FROM order_counts;")))

# ---------- Lesson 3 ----------
SETPRICE = lambda p, g=1: L("UPDATE games", f"SET price = {p}", f"WHERE game_id = {g};")   # noqa: E731
SHOWHIST = L("SELECT * FROM price_history;")
GONE = table("cancelled", "  order_id INTEGER,", "  customer_id INTEGER,", "  order_date TEXT")
CANCEL = trigger("order_gone", "AFTER DELETE", "orders", L("INSERT INTO cancelled", "VALUES (OLD.order_id,", "  OLD.customer_id,", "  OLD.order_date);"))
LEFT = table("old_staff", "  name TEXT,", "  job TEXT")
RISES = table("price_rises", "  game_id INTEGER,", "  old_price REAL,", "  new_price REAL")
RISE = trigger("rise_log", "AFTER UPDATE OF price", "games", L("INSERT INTO price_rises", "VALUES (OLD.game_id,", "  OLD.price, NEW.price);"), L("WHEN NEW.price > OLD.price"))
SAMEPRICE = "SELECT game_id, old_price, new_price FROM price_history"
lesson("old-and-new", "OLD and NEW: Keep a History",
 "Save the old value before it is gone, and choose which changes a trigger acts on.",
 learn("Keep the old price",
   "<p>When you change a price with UPDATE, the old price is gone. The shop wants to keep it, in a <strong>history table</strong>.</p><!--term-->"
   "<p>This trigger runs only when the price is updated. It does not run when the stock or the title changes.</p><!--term-->"
   "<p>When a row is updated, there are two versions of it. <strong>OLD</strong> is the row before, and <strong>NEW</strong> is the row after.</p><!--term-->",
   ["History table", "AFTER UPDATE OF", "OLD"], code=L(*HISTORY, *PRICES, *SETPRICE("17.99"), *SHOWHIST),
   after=[TRY + ". The history has one row: game 1, from 19.99 to 17.99.", "<code>games</code> has only the new price. <code>price_history</code> has both.", CLEARS],
   cheat=[("AFTER UPDATE OF price ON games", "Runs when the price column is updated."), ("OLD.price, NEW.price", "The value before and after the change.")]),
 learn("When can you use OLD and NEW?",
   "<p>It depends on what happened to the row. A new row has no old version. A deleted row has no new version.</p><p>This example keeps the name and the job of each person who leaves the staff.</p>",
   pic=("sql3-old-new", "oldnew"), code=L(*LEFT, *trigger("staff_left", "AFTER DELETE", "staff", L("INSERT INTO old_staff", "VALUES (OLD.name, OLD.job);")), "DELETE FROM staff", "WHERE staff_id = 14;", "SELECT * FROM old_staff;"),
   after=[TRY + ". The person is not in <code>staff</code> now, but <code>old_staff</code> has the name and the job.", "A DELETE trigger uses OLD, because the row was there before and is gone now."],
   cheat=[("AFTER DELETE ON staff", "Runs after a row is deleted. Use OLD.")]),
 learn("Once for each row",
   "<p>The shop has a sale: all the Racing games are 1.00 cheaper. That is one UPDATE, but it changes 9 games.</p>",
   code=L(*HISTORY, *PRICES, "UPDATE games", "SET price =", "  ROUND(price - 1, 2)", "WHERE genre = 'Racing';", *SHOWHIST),
   after=[TRY + ". There are 9 rows in the history, one for each game.", "The trigger ran 9 times. Each time, OLD and NEW were a different game."]),
 learn("Only if it is different",
   "<p>What if somebody sets the price to the same number again? The trigger still runs, and the history gets a row that tells you nothing.</p><p><strong>WHEN</strong> gives the trigger a test. It goes after the table name and before BEGIN.</p><!--term-->",
   ["WHEN"], code=L(*HISTORY, *trigger("price_log", "AFTER UPDATE OF price", "games", LOG, CHANGED), *SETPRICE("29.99", 2), *SETPRICE("9.99", 5), *SHOWHIST),
   after=[TRY + ". There are two updates, but only one row in the history.", "Drum Planet cost 29.99 already, so WHEN is false. Tiny Quest goes from 7.99 to 9.99, so WHEN is true.", "Take out the WHEN line and run it again. Now there are 2 rows."],
   cheat=[("WHEN OLD.price <> NEW.price", "The trigger runs only if the test is true.")], rem=3),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> OLD and NEW are the same as here. But there is no <code>UPDATE OF</code> and no WHEN. Write <code>AFTER UPDATE ON games</code>, and put the test inside the trigger with IF.</li>"
   "<li><strong>SQL Server:</strong> the old rows are in a table called <code>deleted</code>, and the new rows are in <code>inserted</code>.</li></ul>"),
 quiz("A trigger runs AFTER DELETE ON games. How do you get the title of the game that was deleted?", ["OLD.title", "NEW.title", "games.title", "excluded.title"], "The row was there before the change and is gone now, so only OLD has it."),
 quiz("A trigger runs AFTER UPDATE OF price ON games. Which statement does not make it run?", ["UPDATE games SET stock = 5", "UPDATE games SET price = 5", "UPDATE games SET price = price * 2", "UPDATE games SET stock = 5, price = 5"], "Only the stock is updated there, and this trigger waits for the price column."),
 predict("Predict: there are 5 Sport games, and each price goes up by 2. What number will this show?",
   L(*HISTORY[2:], *trigger("price_log", "AFTER UPDATE OF price", "games", LOG, drop=False), "UPDATE games", "SET price = price + 2", "WHERE genre = 'Sport';", "SELECT COUNT(*)", "FROM price_history;"), ["5", "1", "10", "2"], "The trigger runs once for each row that is updated, so the history has 5 rows."),
 fill("Complete the trigger. It should save the old stock, but only when the stock is different.",
   L("CREATE TABLE stock_log (", "  game_id INTEGER,", "  old_stock INTEGER);", "CREATE TRIGGER log_stock", "AFTER UPDATE [[OF stock]]", "  ON games", "[[WHEN]] OLD.stock", "  <> NEW.stock", "BEGIN", "  INSERT INTO stock_log", "  VALUES (OLD.game_id,", "    [[OLD.stock]]);", "END;"), ["NEW.stock", "WHERE", "INTO stock"], "UPDATE OF names the column, WHEN is the test, and OLD.stock is the value before the change."),
 task("Spot the bug: old or new?", "<p>The history should show that Space Racer went <strong>from 19.99 to 17.99</strong>. It shows 17.99 two times. Fix the trigger.</p>",
   L(*HISTORY, *trigger("price_log", "AFTER UPDATE OF price", "games", L("INSERT INTO price_history", "VALUES (NEW.game_id,", "  NEW.price, NEW.price);")), *SETPRICE("17.99"), *SHOWHIST), "The columns are game_id, old_price and new_price. Which word gives the price before the change?",
   [works("The history has the price before and the price after", "Save <code>OLD.price</code> first, then <code>NEW.price</code>.", ("DELETE FROM price_history; UPDATE games SET price = 10 WHERE game_id = 7; DELETE FROM price_history; UPDATE games SET price = 12.5 WHERE game_id = 7", SAMEPRICE)), TRIGGER, RUNS],
   L(*HISTORY, *PRICES, *SETPRICE("17.99"), *SHOWHIST)),
 task("Your turn: cancelled orders", "<p>The shop wants to remember orders that are deleted. The table <code>cancelled</code> is ready, with the same 3 columns as <code>orders</code>.</p><p>Write a trigger that runs after a row is <strong>deleted</strong> from <code>orders</code>, and saves its <strong>order_id</strong>, <strong>customer_id</strong> and <strong>order_date</strong> in <code>cancelled</code>.</p>",
   L("-- Cancelled orders", *GONE, "", "-- Your trigger:", "", "-- Delete one order:", "DELETE FROM orders", "WHERE order_id = 7;", "SELECT * FROM cancelled;"), "CREATE TRIGGER order_gone AFTER DELETE ON orders. The values are OLD.order_id, OLD.customer_id and OLD.order_date.",
   [works("A deleted order is saved in cancelled", "Use <code>AFTER DELETE ON orders</code>, and save the 3 values of OLD.", ("DELETE FROM cancelled; DELETE FROM orders WHERE order_id IN (20, 21)", "SELECT order_id, customer_id, order_date FROM cancelled")), TRIGGER, RUNS],
   L("-- Cancelled orders", *GONE, "", "-- Your trigger:", *CANCEL, "", "-- Delete one order:", "DELETE FROM orders", "WHERE order_id = 7;", "SELECT * FROM cancelled;")),
 task("Your turn: only when it goes up", "<p>The shop wants a list of prices that went <strong>up</strong>. Write a trigger on <code>games</code> that saves the <strong>game_id</strong>, the <strong>old price</strong> and the <strong>new price</strong> in <code>price_rises</code>, but only if the new price is <strong>higher</strong>.</p><ul><li>In the test, game 1 goes down and game 3 goes up. So you should see only game 3.</li></ul>",
   L("-- Only when it goes up", *RISES, "", "-- Your trigger:", "", "-- Two changes:", *SETPRICE("9.99", 1), *SETPRICE("14.99", 3), "SELECT * FROM price_rises;"), "Use AFTER UPDATE OF price ON games, then WHEN NEW.price > OLD.price.",
   [works("Only prices that go up are saved", "Test with <code>WHEN NEW.price &gt; OLD.price</code>, and save 3 values.", ("UPDATE games SET price = 10; DELETE FROM price_rises; UPDATE games SET price = 8 WHERE game_id = 4; UPDATE games SET price = 10 WHERE game_id = 5; UPDATE games SET price = 15 WHERE game_id = 6", "SELECT game_id, old_price, new_price FROM price_rises")), TRIGGER, RUNS],
   L("-- Only when it goes up", *RISES, "", "-- Your trigger:", *RISE, "", "-- Two changes:", *SETPRICE("9.99", 1), *SETPRICE("14.99", 3), "SELECT * FROM price_rises;")))

# ---------- Lesson 4 ----------
JUMP = trigger("big_jump", "BEFORE UPDATE OF price", "games", STOP("Too big a jump"), L("WHEN NEW.price", "  > OLD.price * 2"))
TEAM = trigger("has_team", "BEFORE DELETE", "staff", STOP("This person has a team"), L("WHEN OLD.staff_id IN (", "  SELECT manager_id", "  FROM staff)"))
UNDER = [x.replace(">", "<") for x in OVER]
COUNTITEMS = L("SELECT COUNT(*)", "FROM order_items;")
lesson("a-trigger-that-says-no", "A Trigger That Says No",
 "Stop a change that breaks the shop's rules, and show a message that people understand.",
 learn("Minus 4 games",
   "<p>Drum Planet is game 2, and there are only <strong>5</strong> in stock. What happens if the shop sells <strong>9</strong>?</p>",
   code=L(*SALE, *sale((2, 9)), *stock(2)),
   after=[TRY + ". The stock is -4. A shop cannot have minus 4 games!", "This trigger runs <strong>after</strong> the row is saved, and it does not ask if there are enough."]),
 learn("Check first, then say no",
   "<p>A <strong>BEFORE</strong> trigger runs before the row is saved. So it can look first.</p><!--term--><p><strong>RAISE()</strong> stops the change. <code>ABORT</code> means stop, and the text is your own message.</p><!--term-->",
   ["BEFORE", "RAISE()"], pic=("sql3-says-no", "saysno"), code=L(*TOOMANY, *sale((2, 9))), err="Not enough in stock",
   after=[TRY + ". The sale is stopped, and you see the message.", "WHEN finds the stock of the game in the new row. Then it checks if the quantity is bigger.", "Write <code>SELECT</code> before RAISE.", "Change 9 to 5 and run it again. Now it works, because 5 is not more than 5."],
   cheat=[("SELECT RAISE(ABORT,\n  'message');", "In a trigger: stops the change and shows a message.")]),
 learn("All of it, or none of it",
   "<p>This INSERT has two sales. Space Racer has 12 in stock, so 2 is fine. Turbo Club has only 1, so 4 is too many.</p>",
   code=L(*TOOMANY, *sale((1, 2), (30, 4))), err="Not enough in stock",
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "It stops at the second row. Now delete all the code, and run <code>SELECT COUNT(*) FROM order_items;</code> to see what was saved.", "There are still 150 rows. The first sale was good, but it was in the same statement, so it was not saved."]),
 learn("Trigger or CHECK?",
   "<p>In SQL Intermediate you used CHECK to stop bad values. CHECK is shorter, so why not use it here?</p><p>CHECK can see only the row you are adding. It cannot <strong>look in another table</strong>, and the stock is in <code>games</code>.</p><!--term-->",
   ["Look in another table"], code=L("CREATE TABLE basket (", "  game_id INTEGER,", "  quantity INTEGER CHECK (", "    quantity <= (SELECT", "      MAX(stock) FROM games))", ");"), err="subqueries prohibited",
   after=[TRY + ". SQL refuses to make this table, because there is a SELECT inside CHECK.", "For a rule such as <em>quantity must be more than 0</em>, CHECK is the best tool.", "CHECK also cannot compare the old value with the new one. A trigger can."], rem=4),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> there is no RAISE. A trigger stops a change with <code>SIGNAL SQLSTATE '45000'</code> and a message.</li>"
   "<li><strong>SQL Server:</strong> there are no BEFORE triggers. An AFTER trigger looks at the rows, and uses ROLLBACK to undo a bad change.</li></ul>"),
 quiz("A trigger must stop a sale if there are not enough games. When should it run?", ["BEFORE INSERT ON order_items", "AFTER DELETE ON order_items", "BEFORE DELETE ON games", "AFTER UPDATE OF title ON games"], "Look before the new row is saved. If the number is too big, RAISE stops it."),
 quiz("One INSERT adds 3 rows. The trigger uses RAISE(ABORT, ...) on the third one. How many rows are saved?", ["0", "2", "3", "1"], "ABORT undoes the whole statement, so the two good rows are not saved either."),
 predict("Predict: order_items has 150 rows, and Turbo Club has 1 in stock. What will this show?",
   L(*trigger("too_many", "BEFORE INSERT", "order_items", STOP("Not enough in stock"), OVER, drop=False), *sale((30, 1)), *COUNTITEMS), ["151", "150", "1", "The message Not enough in stock"], "The trigger says no only if the quantity is more than the stock. 1 is not more than 1, so the sale is saved."),
 fill("Complete the trigger. It should stop anyone who tries to delete a game that is still in stock.",
   L("CREATE TRIGGER keep_games", "[[BEFORE]] DELETE ON games", "WHEN [[OLD.stock]] > 0", "BEGIN", "  SELECT [[RAISE(ABORT]],", "    'Still in stock');", "END;"), ["NEW.stock", "WHERE", "ROUND("], "BEFORE looks first, OLD is the row that will be deleted, and RAISE stops the change."),
 task("Spot the bug: it stops the good sales", "<p>This trigger should stop a sale when the quantity is <strong>more</strong> than the stock. But it stops a sale of 2 copies of Space Racer, and there are 12 of them! Fix the trigger.</p>",
   L(*trigger("too_many", "BEFORE INSERT", "order_items", STOP("Not enough in stock"), UNDER), *sale((1, 2)), *COUNTITEMS), "Read the WHEN line. When the test is true, the sale is stopped. Is < the right sign?",
   [refuses("Stops a sale that is too big, and lets the others through", "Stop the sale only when <code>NEW.quantity</code> is more than the stock.", [BUY(2, 6), BUY(30, 2)], [BUY(2, 5), BUY(7, 1)]), need("RAISE"), RUNS],
   L(*TOOMANY, *sale((1, 2)), *COUNTITEMS)),
 task("Your turn: too big a jump", "<p>Somebody typed 199.9 for a price, and they wanted 19.99. Write a trigger that stops a new price if it is <strong>more than 2 times</strong> the old price. The message is <code>Too big a jump</code>.</p><ul>" + NOTYET + "</ul>",
   L("-- Too big a jump", "", "-- Your trigger:", "", "-- This one is allowed:", *SETPRICE("24.99"), "SELECT price FROM games", "WHERE game_id = 1;"), "Use BEFORE UPDATE OF price ON games, then WHEN NEW.price > OLD.price * 2, and SELECT RAISE(ABORT, 'Too big a jump'); in the body.",
   [refuses("Stops a price that is more than 2 times the old one", "Compare <code>NEW.price</code> with <code>OLD.price * 2</code>, before the update.", ["UPDATE games SET price = 80 WHERE game_id = 2", "UPDATE games SET price = 16 WHERE game_id = 5"], ["UPDATE games SET price = 59.98 WHERE game_id = 2", "UPDATE games SET price = 5 WHERE game_id = 2", "UPDATE games SET stock = 90 WHERE game_id = 2"]), need("RAISE"), RUNS],
   L("-- Too big a jump", "", "-- Your trigger:", *JUMP, "", "-- This one is allowed:", *SETPRICE("24.99"), "SELECT price FROM games", "WHERE game_id = 1;")),
 task("Your turn: who looks after the team?", "<p>If you delete a manager, the people in their team have no manager. Write a trigger that stops you from deleting anyone in <code>staff</code> who <strong>is a manager</strong>. The message is <code>This person has a team</code>.</p><ul><li>A person is a manager if their <code>staff_id</code> is in the <code>manager_id</code> column.</li>" + NOTYET + "</ul>",
   L("-- Who has a team?", "", "-- Your trigger:", "", "-- This one is allowed:", "DELETE FROM staff", "WHERE staff_id = 14;", "SELECT COUNT(*) FROM staff;"), "Use BEFORE DELETE ON staff, then WHEN OLD.staff_id IN (SELECT manager_id FROM staff).",
   [refuses("Keeps the managers, and lets you delete the others", "Look for <code>OLD.staff_id</code> in the <code>manager_id</code> column.", ["DELETE FROM staff WHERE staff_id = 1", "DELETE FROM staff WHERE staff_id = 2"], ["DELETE FROM staff WHERE staff_id = 13"]), need("RAISE"), RUNS],
   L("-- Who has a team?", "", "-- Your trigger:", *TEAM, "", "-- This one is allowed:", "DELETE FROM staff", "WHERE staff_id = 14;", "SELECT COUNT(*) FROM staff;")))

# ---------- Lesson 5 ----------
TWICE = trigger("sale_stock_2", "AFTER INSERT", "order_items", TAKE)
BYHAND = L("UPDATE games", "SET stock = stock - 2", "WHERE game_id = 1;")
SIMPLELOW = trigger("low_stock", "AFTER UPDATE OF stock", "games", L("INSERT INTO reorder", "VALUES (NEW.game_id,", "  NEW.stock);"), L("WHEN NEW.stock < 5"))
VIEW = L("DROP VIEW IF EXISTS", "  order_totals;", "CREATE VIEW order_totals AS", "SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id;")
lesson("when-not-to-use-a-trigger", "When Not to Use a Trigger",
 "See how triggers can surprise people, remove one, and choose a simpler tool when there is one.",
 learn("Who changed the stock?",
   "<p>A friend looks at your database. They add one sale, and a number in a different table changes. Nothing in their code says so.</p><p>That is <strong>hidden work</strong>. It is useful, but it can also confuse people.</p><!--term-->",
   ["Hidden work"], code=L(*SALE, *sale((1, 2)), "SELECT name, tbl_name", "FROM sqlite_master", "WHERE type = 'trigger';"),
   after=[TRY + ". This query lists every trigger and its table. <code>sqlite_master</code> is a table that SQLite keeps for itself.", "In this course, you can also look in the Tables panel.", "Give a trigger a clear name, such as <code>sale_stock</code>, and tell your team about it."],
   cheat=[("SELECT name, tbl_name\nFROM sqlite_master\nWHERE type = 'trigger';", "Lists the triggers in an SQLite database.")]),
 learn("The same job, done twice",
   "<p>The shop has the trigger <code>sale_stock</code>. The person who writes the shop's app does not know about it. So the app also takes the games from the stock.</p>",
   pic=("sql3-double-change", "double"), code=L(*SALE, *sale((1, 2)), "", "-- The app does it too:", *BYHAND, *stock(1)),
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "The shop sold 2, but the stock goes from 12 to 8.", "Choose one place for each job: the app or the trigger, but not both."]),
 learn("Remove a trigger",
   "<p><strong>DROP TRIGGER</strong> removes a trigger. The changes it has made stay, but it does not run any more.</p><!--term-->",
   ["DROP TRIGGER"], code=L(*SALE, *sale((3, 5)), "DROP TRIGGER sale_stock;", *sale((3, 5)), *stock(3)),
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "Frost Dash goes from 38 to 33 with the first sale. The second sale changes nothing, because the trigger is gone.", "<code>DROP TRIGGER IF EXISTS</code> gives no error if there is no trigger with that name. That is why it is at the top of the examples.", "To change a trigger, drop it and create it again."],
   cheat=[("DROP TRIGGER sale_stock;", "Removes a trigger.")]),
 learn("One trigger starts another",
   "<p>A trigger can change a table that has a trigger of its own. Then that one runs too. This is a <strong>trigger chain</strong>.</p><!--term-->",
   ["Trigger chain"], pic=("sql3-trigger-chain", "chain"), code=L(*REORDER, *SALE, *SIMPLELOW, *sale((2, 3)), "SELECT * FROM reorder;"),
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "You typed one sale. The first trigger changed the stock, and that made the second trigger add a row to <code>reorder</code>.", "Two triggers in a chain are easy to follow. With five or six, it is hard to find out why a number changed."]),
 learn("Try the simplest tool first",
   "<p>Before you write a trigger, ask if there is an easier way:</p><ul><li><strong>Fill in a missing value:</strong> use DEFAULT.</li><li><strong>A rule about one row:</strong> use CHECK, NOT NULL or UNIQUE.</li><li><strong>A link to a row that must be there:</strong> use a foreign key.</li>"
   "<li><strong>A total that is always right:</strong> use a view. It is worked out each time you look, so it is never out of date.</li></ul><p>Use a trigger when the change must happen in <strong>another table</strong>, every time, no matter who makes it.</p>", rem=5),
 quiz("The quantity in every order must be more than 0. What is the simplest tool?", ["CHECK", "A trigger with RAISE", "A view", "An UPSERT"], "This rule is about one value in one row, so CHECK does it with a few words."),
 quiz("You need the number of orders for each customer, and it must always be right. What is the simplest tool?", ["A view with COUNT", "A trigger on orders", "A history table", "A DEFAULT value"], "A view counts the orders each time you look at it. There is nothing to keep up to date."),
 predict("Predict: Space Racer has 12 in stock, and this shop has the same trigger two times. What will it show?",
   L(*trigger("sale_stock", "AFTER INSERT", "order_items", TAKE, drop=False), *trigger("sale_stock_2", "AFTER INSERT", "order_items", TAKE, drop=False), *sale((1, 3)), "SELECT stock FROM games", "WHERE game_id = 1;"), ["6", "9", "12", "3"], "Both triggers run, and each one takes 3. So the stock is 12 - 3 - 3 = 6."),
 fill("Complete the code to remove a trigger, with no error if it is not there.",
   L("DROP [[TRIGGER]]", "  [[IF EXISTS]] price_log;"), ["TABLE", "IF NULL", "WHEN"], "DROP TRIGGER removes it, and IF EXISTS stops the error if there is nothing to remove."),
 task("Spot the bug: 2 too few", "<p>The shop sells <strong>2</strong> copies of Space Racer. The stock should go from 12 to <strong>10</strong>, but it goes to 8. The trigger does its job, and then the code does the same job again.</p><p>Keep the trigger, and fix the code.</p>",
   L(*SALE, *sale((1, 2)), *BYHAND, *stock(1)), "Which statement does the same job as the trigger? Take it out.",
   [peek("SELECT stock FROM games WHERE game_id = 1", "Space Racer has 10 in stock", "Take out the UPDATE that is not in the trigger. If you see another number, press Reset database."), SELLS, RUNS],
   L(*SALE, *sale((1, 2)), *stock(1))),
 task("Your turn: one trigger too many", "<p>The code makes two triggers that do the same job. Remove <code>sale_stock_2</code> <strong>before</strong> the sale, so that the stock of Space Racer goes from 12 to 10.</p>",
   L("-- One too many", *SALE, *TWICE, "", "-- Remove one here:", "", *sale((1, 2)), *stock(1)), "Write DROP TRIGGER sale_stock_2; in the gap.",
   [peek("SELECT stock FROM games WHERE game_id = 1", "Space Racer has 10 in stock", "Remove <code>sale_stock_2</code> before the sale, and keep <code>sale_stock</code>."), SELLS, RUNS],
   L("-- One too many", *SALE, *TWICE, "", "-- Remove one here:", "DROP TRIGGER sale_stock_2;", "", *sale((1, 2)), *stock(1))),
 task("Your turn: no trigger needed", "<p>In lesson 2 you counted orders with a trigger and an extra table. Now do it the simple way.</p><p>Make a <strong>view</strong> called <code>order_totals</code>. It shows each <strong>customer_id</strong> in <code>orders</code> and their <strong>number of orders</strong>. Then the code adds an order for customer 3, and shows the view.</p>",
   L("-- No trigger needed", "", "-- Your view:", "", *ORDER, "SELECT * FROM order_totals;"), "CREATE VIEW order_totals AS SELECT customer_id, COUNT(*) AS total FROM orders GROUP BY customer_id;",
   [peek("SELECT * FROM order_totals ORDER BY 1", "The view has the right number for each customer", "Show the customer_id and COUNT(*) from <code>orders</code>, grouped by customer_id."), need("CREATE VIEW"), RUNS],
   L("-- No trigger needed", "", "-- Your view:", *VIEW, "", *ORDER, "SELECT * FROM order_totals;")))

# ---------- Lesson 6 ----------
P = "The Stock Room {} of 6: {}"
ROOM = L(*table("stock_room", *key("game_id"), "  boxes INTEGER"), "INSERT INTO stock_room", "VALUES (18, 2), (25, 6),", "  (39, 1);")
DELIVER = table("deliveries", "  game_id INTEGER,", "  quantity INTEGER")
ARRIVE = trigger("delivery_in", "AFTER INSERT", "deliveries", L("UPDATE games", "SET stock =", "  stock + NEW.quantity", "WHERE game_id = NEW.game_id;"))
BACK = trigger("sale_back", "AFTER DELETE", "order_items", L("UPDATE games", "SET stock =", "  stock + OLD.quantity", "WHERE game_id = OLD.game_id;"))
FULL = trigger("shelf_full", "BEFORE INSERT", "deliveries", STOP("The shelf is full"), L("WHEN NEW.quantity + (", "  SELECT stock FROM games", "  WHERE game_id = NEW.game_id)", "  > 50"))
BRING = lambda g, q: L("INSERT INTO deliveries", f"VALUES ({g}, {q});")   # noqa: E731
FALL = L("UPDATE games", "SET stock = 4", "WHERE game_id = 2;", "UPDATE games", "SET stock = 3", "WHERE game_id = 2;")
ALLSTOCK = "SELECT game_id, stock FROM games"
lesson("section-6-quiz-and-project", "Section 6 Quiz and Project: The Stock Room",
 "Check what you know about UPSERT and triggers, then build a stock room that looks after itself.",
 learn("Which tool do you need?",
   "<p>You now have many tools for keeping data right. Look at the picture, and say what each one is for.</p><p>Then try the quiz and the project. Each job starts with a fresh database, so a mistake in one job does not change the next.</p>", pic=("sql3-choose-tool", "choose"), rem=6),
 quiz("A trigger must put an order in a history table when the order is deleted. What does it use?", ["AFTER DELETE and OLD", "AFTER DELETE and NEW", "AFTER INSERT and OLD", "BEFORE INSERT and NEW"], "The row is gone after a DELETE, so its values are in OLD."),
 quiz("A trigger gives no error when you create it, but it takes the wrong number from the stock. What should you do?", ["DROP it, fix it and create it again", "Run CREATE TRIGGER two times", "Add a second trigger to fix the first", "Put COMMIT before END"], "You cannot edit a trigger. Drop it, and create the right one. Then test it."),
 quiz("Which of these runs by itself?", ["A trigger", "An UPSERT", "A SELECT", "A DROP TRIGGER"], "A trigger runs when its table changes. You must run the others yourself."),
 predict("Predict: Drum Planet has 5 in stock. The trigger runs WHEN NEW.stock < 5. How many rows will reorder have?",
   L(*REORDER[2:], *trigger("low_stock", "AFTER UPDATE OF stock", "games", LOWBODY, L("WHEN NEW.stock < 5"), drop=False), *FALL, "SELECT COUNT(*) FROM reorder;"), ["1", "2", "0", "3"], "The trigger runs two times, for 4 and for 3. The first time it adds a row, and the second time the UPSERT updates it."),
 fill("Complete the trigger. It should stop a new order with a date before 2025.",
   L("CREATE TRIGGER new_dates", "BEFORE INSERT ON [[orders]]", "[[WHEN]] NEW.order_date", "  < '2025-01-01'", "BEGIN", "  SELECT RAISE([[ABORT]],", "    'Too long ago');", "END;"), ["WHERE", "customers", "COMMIT"], "WHEN tests the new row, and RAISE(ABORT, ...) stops it."),
 task(P.format(1, "boxes arrive"), "<p>Your project is to run the shop's stock room. The table <code>stock_room</code> has the number of boxes for each game.</p><p>New boxes arrive: <strong>5</strong> boxes of game <strong>18</strong> and <strong>4</strong> boxes of game <strong>30</strong>. Add them with <strong>one UPSERT</strong>. If the game is there already, add the new boxes to the old number. Then show the table.</p>",
   L("-- Job 1: boxes arrive", *ROOM), "INSERT INTO stock_room VALUES (18, 5), (30, 4) ON CONFLICT (game_id) DO UPDATE SET boxes = boxes + excluded.boxes;",
   [state("stock_room", "Game 18 has 7 boxes, game 30 has 4, and the others are the same", "Use an UPSERT that adds <code>excluded.boxes</code> to <code>boxes</code>."), need("ON CONFLICT"), RUNS],
   L("-- Job 1: boxes arrive", *ROOM, "INSERT INTO stock_room", "VALUES (18, 5), (30, 4)", "ON CONFLICT (game_id)", "DO UPDATE SET", "  boxes =", "    boxes + excluded.boxes;", "SELECT * FROM stock_room;"), project=True),
 task(P.format(2, "deliveries in"), "<p>The table <code>deliveries</code> is ready. Write a trigger that runs after a row is added to it, and <strong>adds</strong> the quantity to the <code>stock</code> of that game in <code>games</code>.</p><p>The code brings 10 copies of Turbo Club, so its stock should go from 1 to <strong>11</strong>.</p>",
   L("-- Job 2: deliveries in", *DELIVER, "", "-- Your trigger:", "", "-- A delivery:", *BRING(30, 10), *stock(30)), "It is like sale_stock from lesson 2, but on deliveries, and with + in place of -.",
   [works("A delivery adds to the stock of the right game", "Add <code>NEW.quantity</code> to the stock of the game in <code>NEW.game_id</code>.", ("UPDATE games SET stock = 20; INSERT INTO deliveries VALUES (7, 4), (9, 6)", ALLSTOCK)), TRIGGER, RUNS],
   L("-- Job 2: deliveries in", *DELIVER, "", "-- Your trigger:", *ARRIVE, "", "-- A delivery:", *BRING(30, 10), *stock(30)), project=True),
 task(P.format(3, "sale cancelled"), "<p>When a sale is cancelled, its row is <strong>deleted</strong> from <code>order_items</code>. Write a trigger that puts the games <strong>back</strong> in stock.</p><p>The code deletes a sale of 1 copy of Jungle League, so its stock should go from 18 to <strong>19</strong>.</p>",
   L("-- Job 3: sale cancelled", "", "-- Your trigger:", "", "-- Cancel a sale:", "DELETE FROM order_items", "WHERE item_id = 150;", *stock(33)), "Use AFTER DELETE ON order_items. The deleted row is OLD, so add OLD.quantity to the stock of OLD.game_id.",
   [works("A cancelled sale goes back in stock", "Use <code>AFTER DELETE</code>, and add <code>OLD.quantity</code> to the stock of the game in <code>OLD.game_id</code>.", ("UPDATE games SET stock = 20; DELETE FROM order_items WHERE item_id IN (1, 2, 4)", ALLSTOCK)), TRIGGER, RUNS],
   L("-- Job 3: sale cancelled", "", "-- Your trigger:", *BACK, "", "-- Cancel a sale:", "DELETE FROM order_items", "WHERE item_id = 150;", *stock(33)), project=True),
 task(P.format(4, "the shelf is full"), "<p>There is space for <strong>50</strong> copies of each game. Write a trigger that stops a delivery if the stock <strong>plus</strong> the new quantity is <strong>more than 50</strong>. The message is <code>The shelf is full</code>.</p><ul><li>Frost Dash has 38. A delivery of 12 is allowed, but 20 is not.</li>" + NOTYET + "</ul>",
   L("-- Job 4: the shelf is full", *DELIVER, "", "-- Your trigger:", "", "-- This one is allowed:", *BRING(3, 12), "SELECT * FROM deliveries;"), "BEFORE INSERT ON deliveries. In WHEN, put a subquery in brackets to get the stock: NEW.quantity + (SELECT stock FROM games WHERE game_id = NEW.game_id) > 50.",
   [refuses("Stops a delivery that takes a game over 50", "Add <code>NEW.quantity</code> to the stock of that game, and compare the total with 50.", ["INSERT INTO deliveries VALUES (3, 20)", "INSERT INTO deliveries VALUES (3, 13)", "INSERT INTO deliveries VALUES (1, 39)"], ["INSERT INTO deliveries VALUES (3, 12)", "INSERT INTO deliveries VALUES (30, 49)"]), need("RAISE"), RUNS],
   L("-- Job 4: the shelf is full", *DELIVER, "", "-- Your trigger:", *FULL, "", "-- This one is allowed:", *BRING(3, 12), "SELECT * FROM deliveries;"), project=True),
 task(P.format(5, "the reorder list"), "<p>The shop must buy more of a game when there are fewer than 5. The table <code>reorder</code> is ready.</p><p>Write a trigger that runs when the <strong>stock</strong> in <code>games</code> is updated and the new stock is <strong>less than 5</strong>:</p><ul><li>if the game is not in <code>reorder</code>, add its <strong>game_id</strong> and its <strong>new stock</strong></li><li>if it is there, change its stock to the new number.</li></ul><p>In the test, Drum Planet goes to 4 and then to 3. So you should see one row, with 3.</p>",
   L("-- Job 5: the reorder list", *REORDER, "", "-- Your trigger:", "", "-- Two changes:", *FALL, "SELECT * FROM reorder;"), "AFTER UPDATE OF stock ON games, WHEN NEW.stock < 5. In the body: INSERT INTO reorder VALUES (NEW.game_id, NEW.stock) ON CONFLICT (game_id) DO UPDATE SET stock = excluded.stock;",
   [works("Low games are on the list once, with the newest stock", "Use <code>WHEN NEW.stock &lt; 5</code>, and an UPSERT in the body.", ("UPDATE games SET stock = 20; DELETE FROM reorder; UPDATE games SET stock = 4 WHERE game_id = 7; UPDATE games SET stock = 2 WHERE game_id = 7; UPDATE games SET stock = 5 WHERE game_id = 8", "SELECT game_id, stock FROM reorder")), TRIGGER, RUNS],
   L("-- Job 5: the reorder list", *REORDER, "", "-- Your trigger:", *LOW, "", "-- Two changes:", *FALL, "SELECT * FROM reorder;"), project=True),
 task(P.format(6, "all together"), "<p>Now build a chain. The reorder trigger is ready. Write the <strong>sale</strong> trigger: after a row is added to <code>order_items</code>, take the quantity from the stock of that game.</p><p>Then the code sells 3 copies of Drum Planet. There are 5 in stock, so it should be on the reorder list with <strong>2</strong>.</p><ul><li>You type one sale, and the database does the other two jobs.</li></ul>",
   L("-- Job 6: all together", *REORDER, *LOW, "", "-- Your sale trigger:", "", "-- A sale:", *sale((2, 3)), "SELECT * FROM reorder;"), "It is the sale_stock trigger from lesson 2. Its UPDATE changes the stock, and that starts low_stock.",
   [works("A sale changes the stock, and a low game goes on the list", "Take <code>NEW.quantity</code> from the stock of the game in <code>NEW.game_id</code>. Keep the reorder trigger as it is.", ("UPDATE games SET stock = 20; DELETE FROM reorder; " + BUY(7, 4) + "; " + BUY(9, 17), ALLSTOCK), ("UPDATE games SET stock = 20; DELETE FROM reorder; " + BUY(7, 4) + "; " + BUY(9, 17), "SELECT game_id, stock FROM reorder")),
    same("Shows Drum Planet, game 2, with 2 in stock", "Finish with <code>SELECT * FROM reorder;</code>. If the number is wrong, press Reset database."), TRIGGER, RUNS],
   L("-- Job 6: all together", *REORDER, *LOW, "", "-- Your sale trigger:", *SALE, "", "-- A sale:", *sale((2, 3)), "SELECT * FROM reorder;"), project=True))

# Numbers the text states, checked by --test: (database, query, value)
FACTS = [(EXTRA, q, n) for q, n in [
    ("SELECT GROUP_CONCAT(title || ' ' || stock || ' ' || price, ', ') FROM games WHERE game_id IN (1, 2, 3, 5, 30, 33)", "Space Racer 12 19.99, Drum Planet 5 29.99, Frost Dash 38 12.99, Tiny Quest 28 7.99, Turbo Club 1 29.99, Jungle League 18 24.99"),
    ("SELECT COUNT(*) FROM order_items", 150), ("SELECT COUNT(*) FROM games WHERE genre = 'Racing'", 9), ("SELECT COUNT(*) FROM games WHERE genre = 'Sport'", 5),
    ("SELECT first_name FROM customers WHERE customer_id = 3", "Ella"), ("SELECT MAX(order_id) FROM orders", 60), ("SELECT MAX(customer_id) FROM customers", 25),
    ("SELECT game_id || ' ' || quantity FROM order_items WHERE item_id = 150", "33 1"), ("SELECT COUNT(*) FROM staff WHERE manager_id IN (13, 14)", 0), ("SELECT COUNT(*) FROM games WHERE stock > 50", 0)]]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, EXTRA) else 0)
    save(lessons, 6)
