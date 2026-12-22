"""Builds content/sql-course-3/notes-6.json (SQL Advanced Section 6 notes; key word cards, alt text and Remember points come from
make_sql3_section6.py). Run: python3 scripts/make_sql3_notes6.py
Same pattern as make_sql3_notes5.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. All five concepts use "shop-extra"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import EXTRA, L   # noqa: E402
from make_sql3_section6 import (T6, ALT6, REM6, table, key, trigger, sale, stock, STOP, CLUB, CONFLICT, ADDUP, SHOWCLUB, TAKE, SALE, HISTORY, LOG,   # noqa: E402
                                PRICES, SETPRICE, SHOWHIST, CHANGED, OVER, TOOMANY, REORDER, SIMPLELOW, DELIVER, BRING, COUNTITEMS)
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T6, ALT6, REM6)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
WORDS = L(*table("words", "  word TEXT PRIMARY KEY,", "  times INTEGER"), "INSERT INTO words", "VALUES ('maze', 1);")
JOINS = table("news", "  message TEXT")
HELLO = lambda text: trigger("say_hello", "AFTER INSERT", "customers", text)   # noqa: E731
LIA = L("INSERT INTO customers", "VALUES (26, 'Lia', 'Park',", "  'lia.park@example.com',", "  'Seaview', '2026-12-01');")
STOCKLOG = table("stock_log", "  game_id INTEGER,", "  old_stock INTEGER,", "  new_stock INTEGER")
MOVED = table("moves", "  first_name TEXT,", "  old_city TEXT,", "  new_city TEXT")
MOVE = L("UPDATE customers", "SET city = 'Oakport'", "WHERE customer_id IN (2, 3);")
FREE = trigger("no_free_games", "BEFORE UPDATE OF price", "games", STOP("A price must be over 0"), L("WHEN NEW.price <= 0"))
SETSTOCK = lambda n: L("UPDATE games", f"SET stock = {n}", "WHERE game_id = 1;")   # noqa: E731

concepts = [
 concept("upsert-add-or-update", "UPSERT",
  "<p>An <strong>UPSERT</strong> adds a row, or updates it if it is already there. Write a normal INSERT, and then <strong>ON CONFLICT</strong> says what to do when the key is used already.</p>",
  ["UPSERT", "ON CONFLICT", "excluded", "DO NOTHING"],
  ["Write a normal INSERT, with no semicolon at the end.", "Write ON CONFLICT, and the primary key in round brackets.", "To change the old row, write DO UPDATE SET.", "Use excluded for the new values, such as excluded.points.", "To keep the old row, write DO NOTHING.", "Finish with one semicolon."],
  ("sql3-upsert", "upsert"),
  ("count the same word again", TRY + "<p>Then change 'maze' to 'kart'.</p>", L(*WORDS, "INSERT INTO words", "VALUES ('maze', 1)", "ON CONFLICT (word)", "DO UPDATE SET", "  times = times + 1;", "SELECT * FROM words;"),
   ["The word maze is there already, so times goes from 1 to 2.", "A new word gets a new row, with 1."]),
  [("ON CONFLICT (points)\nDO UPDATE SET ...", "points is not a key, so many rows can have the same value. Use the primary key.", "ON CONFLICT (customer_id)\nDO UPDATE SET ..."),
   ("DO UPDATE SET\n  points = excluded.points", "This replaces the old points. To add to them, use both values.", "DO UPDATE SET\n  points =\n    points + excluded.points")], 1,
  [task("Easy", "Do not change her points", "<p>This code changes the points of customer 3 to 0. Change it, so that customer 3 <strong>keeps</strong> her 50 points.</p>", L(*CLUB, "INSERT INTO club_points", "VALUES (3, 0), (7, 0)", CONFLICT, "DO UPDATE SET", "  points = excluded.points;", *SHOWCLUB),
        L(*CLUB, "INSERT INTO club_points", "VALUES (3, 0), (7, 0)", CONFLICT, "DO NOTHING;", *SHOWCLUB), ["DO NOTHING keeps the row that is there.", "Customer 7 is new, so that row is added."]),
   task("Medium", "One word is missing", "<p>This code should give 10 more points to customer 5. It stops with an error. Fix it.</p>", L(*CLUB, "INSERT INTO club_points", "VALUES (5, 10)", CONFLICT, "UPDATE SET", "  points =", "    points + excluded.points;", *SHOWCLUB),
        L(*CLUB, "INSERT INTO club_points", "VALUES (5, 10)", CONFLICT, *ADDUP, *SHOWCLUB), ["The words are DO UPDATE SET.", "Customer 5 has 20 + 10 = 30 points."], broken=True),
   task("Challenge", "The best of two scores", "<p>Customer 3 has 50 points and customer 5 has 20. New numbers come in: <strong>30</strong> for customer 3 and <strong>45</strong> for customer 5. Use an UPSERT that keeps the <strong>higher</strong> number for each customer. Then show the table.</p>", L("-- The best of two scores", *CLUB),
        L("-- The best of two scores", *CLUB, "INSERT INTO club_points", "VALUES (3, 30), (5, 45)", CONFLICT, "DO UPDATE SET points =", "  MAX(points,", "    excluded.points);", *SHOWCLUB), ["In SQLite, MAX with two values gives the bigger one.", "Customer 3 keeps 50, and customer 5 gets 45."])]),

 concept("your-first-trigger", "Triggers",
  "<p>A <strong>trigger</strong> is SQL that is saved in the database and runs by itself when a table changes. The statements go between <strong>BEGIN</strong> and <strong>END</strong>, and <strong>NEW</strong> is the row that was just added.</p>",
  ["Trigger", "AFTER INSERT ON", "BEGIN ... END", "NEW"],
  ["Write CREATE TRIGGER and a clear name.", "Say when it runs and which table it watches, such as AFTER INSERT ON order_items.", "Write BEGIN.", "Write the statements, with a semicolon after each one. Use NEW for the values in the new row.", "Write END and a semicolon.", "Test it: add a row, then use SELECT to see what the trigger did."],
  ("sql3-trigger-fires", "fires"),
  ("a message for each new customer", TRY + "<p>Then change the message.</p>", L(*JOINS, *HELLO(L("INSERT INTO news", "VALUES ('Welcome, ' ||", "  NEW.first_name);")), "DELETE FROM customers", "WHERE customer_id = 26;", *LIA, "SELECT * FROM news;"),
   ["The trigger waits for a new row in customers.", "It joins some text to NEW.first_name, and adds it to the table news.", "The DELETE line takes out Lia, so you can run the code again."]),
  [("BEGIN\n  UPDATE games\n  SET stock = stock - 1\nEND;", "Each statement in the trigger needs its own semicolon.", "BEGIN\n  UPDATE games\n  SET stock = stock - 1;\nEND;"),
   ("BEGIN\n  UPDATE games\n  SET stock = stock - 1;\nEND;", "There is no WHERE, so every game loses 1.", "BEGIN\n  UPDATE games\n  SET stock = stock - 1\n  WHERE game_id =\n    NEW.game_id;\nEND;")], 2,
  [task("Easy", "Plus, not minus", "<p>The table <code>deliveries</code> is for new games that arrive. This trigger takes them away from the stock. Change it, so that it <strong>adds</strong> them.</p>", L(*DELIVER, *trigger("delivery_in", "AFTER INSERT", "deliveries", TAKE), *BRING(2, 3), *stock(2)),
        L(*DELIVER, *trigger("delivery_in", "AFTER INSERT", "deliveries", L("UPDATE games", "SET stock =", "  stock + NEW.quantity", "WHERE game_id = NEW.game_id;")), *BRING(2, 3), *stock(2)), ["Change the minus sign to a plus sign.", "Drum Planet goes from 5 to 8."]),
   task("Medium", "The end is not the end", "<p>This code should sell 2 copies of game 1 and show the stock. It stops with an error. Fix it.</p>", L(*SALE[:-1], "END", *sale((1, 2)), *stock(1)),
        L(*SALE, *sale((1, 2)), *stock(1)), ["END needs a semicolon. Without it, SQL thinks that the next statement is part of the trigger."], broken=True),
   task("Challenge", "Points for an order", "<p>Every order gives the customer <strong>5</strong> club points. Write a trigger that runs after a row is added to <code>orders</code>. If the customer is not in <code>club_points</code>, add them with 5. If they are there, add 5 to their points.</p><p>Then add order 61, for customer <strong>3</strong>, on <strong>2026-12-01</strong>, and show club_points.</p>", L("-- Points for an order", *CLUB),
        L("-- Points for an order", *CLUB, *trigger("order_points", "AFTER INSERT", "orders", L("INSERT INTO club_points", "VALUES (NEW.customer_id, 5)", CONFLICT, "DO UPDATE SET", "  points = points + 5;")), "INSERT INTO orders", "VALUES (61, 3, '2026-12-01');", *SHOWCLUB), ["Put an UPSERT inside the trigger.", "Customer 3 goes from 50 to 55."])]),

 concept("old-and-new", "OLD, NEW and WHEN",
  "<p>When a row is updated, <strong>OLD</strong> is the row before and <strong>NEW</strong> is the row after. A <strong>history table</strong> can keep the old values. <strong>WHEN</strong> gives the trigger a test, so it runs only for the changes you choose.</p>",
  ["OLD", "AFTER UPDATE OF", "WHEN", "History table"],
  ["Make a history table with a column for each value you want to keep.", "Create a trigger with AFTER UPDATE OF and the column to watch.", "Add WHEN and a test, if some changes do not matter.", "In the body, INSERT the values of OLD and NEW into the history table.", "For a deleted row, use AFTER DELETE and OLD."],
  ("sql3-old-new", "oldnew"),
  ("who moved to a new city?", TRY + "<p>Ella, customer 3, lives in Oakport already. Is she in the list?</p>", L(*MOVED, *trigger("moved", "AFTER UPDATE OF city", "customers", L("INSERT INTO moves", "VALUES (OLD.first_name,", "  OLD.city, NEW.city);"), L("WHEN OLD.city <> NEW.city")), *MOVE, "SELECT * FROM moves;"),
   ["Two rows are updated, but only Adam has a new city.", "If the old city is NULL, the test is not true, so that change is not saved. For that, use <code>OLD.city IS NOT NEW.city</code>."]),
  [("AFTER INSERT ON games\n...\nVALUES (OLD.price)", "A new row has no old version. SQL makes the trigger, but it stops with an error when it runs.", "AFTER INSERT ON games\n...\nVALUES (NEW.price)"),
   ("AFTER UPDATE OF price\n  ON games\nBEGIN\n  WHEN NEW.price > 10", "WHEN is in the wrong place. It goes before BEGIN.", "AFTER UPDATE OF price\n  ON games\nWHEN NEW.price > 10\nBEGIN")], 3,
  [task("Easy", "Only real changes", "<p>This history has a row for a price that did not change. Add a <strong>WHEN</strong> line, so that only real changes are saved.</p>", L(*HISTORY, *PRICES, *SETPRICE("29.99", 2), *SETPRICE("15.99", 3), *SHOWHIST),
        L(*HISTORY, *trigger("price_log", "AFTER UPDATE OF price", "games", LOG, CHANGED), *SETPRICE("29.99", 2), *SETPRICE("15.99", 3), *SHOWHIST), ["Write WHEN OLD.price <> NEW.price before BEGIN.".replace("<>", "&lt;&gt;"), "Only game 3 is in the history, from 12.99 to 15.99."]),
   task("Medium", "There is no old row", "<p>This trigger should save the customer_id of each new order. It stops with an error when an order is added. Fix it.</p>", L(*table("log", "  customer_id INTEGER"), *trigger("log_order", "AFTER INSERT", "orders", L("INSERT INTO log", "VALUES (OLD.customer_id);")), "INSERT INTO orders", "VALUES (61, 9, '2026-12-01');", "SELECT * FROM log;"),
        L(*table("log", "  customer_id INTEGER"), *trigger("log_order", "AFTER INSERT", "orders", L("INSERT INTO log", "VALUES (NEW.customer_id);")), "INSERT INTO orders", "VALUES (61, 9, '2026-12-01');", "SELECT * FROM log;"), ["After an INSERT there is only NEW.", "Press Reset database before you run it again, because the order may be there already."], broken=True),
   task("Challenge", "When the stock goes down", "<p>The table <code>stock_log</code> has 3 columns: game_id, old_stock and new_stock. Write a trigger on <code>games</code> that saves these values, but only when the stock goes <strong>down</strong>.</p><p>Then set the stock of game 1 to <strong>20</strong>, then to <strong>15</strong>, and show stock_log.</p>", L("-- When the stock goes down", *STOCKLOG),
        L("-- When the stock goes down", *STOCKLOG, *trigger("went_down", "AFTER UPDATE OF stock", "games", L("INSERT INTO stock_log", "VALUES (OLD.game_id,", "  OLD.stock, NEW.stock);"), L("WHEN NEW.stock < OLD.stock")), *SETSTOCK(20), *SETSTOCK(15), "SELECT * FROM stock_log;"), ["From 12 to 20 is up, so it is not saved.", "From 20 to 15 is down, so there is one row."])]),

 concept("a-trigger-that-says-no", "A trigger that says no",
  "<p>A <strong>BEFORE</strong> trigger runs before the change is made. If something is wrong, <strong>RAISE()</strong> stops the change and shows your message. Unlike CHECK, a trigger can <strong>look in another table</strong>.</p>",
  ["BEFORE", "RAISE()", "Look in another table"],
  ["Decide what must never happen.", "If CHECK can do it, use CHECK.", "If not, create a BEFORE trigger on the table that changes.", "In WHEN, write a test that is true for a <strong>bad</strong> change.", "In the body, write SELECT RAISE(ABORT, 'your message');", "Test it with a good change and a bad one."],
  ("sql3-says-no", "saysno"),
  ("no games for free", TRY + "<p>Then change 4.99 to 0. What do you see?</p>", L(*FREE, *SETPRICE("4.99", 5), "SELECT title, price", "FROM games", "WHERE game_id = 5;"),
   ["4.99 is more than 0, so the change is made.", "With 0, the trigger stops the change and shows the message.", "This rule is about one row, so CHECK could do it too. The trigger lets you choose the words that people see."]),
  [("BEGIN\n  RAISE(ABORT, 'No!');\nEND;", "RAISE cannot be on its own. Put SELECT before it.", "BEGIN\n  SELECT RAISE(ABORT, 'No!');\nEND;"),
   ("WHEN NEW.quantity <= 5\n...\nRAISE(ABORT, 'Too many')", "The test is the wrong way round. It must be true for the bad changes.", "WHEN NEW.quantity > 5\n...\nRAISE(ABORT, 'Too many')")], 4,
  [task("Easy", "A little more space", "<p>This trigger stops a sale of more than 2 copies, so the shop cannot sell 4. Change it, so that a sale of up to <strong>5</strong> is allowed.</p>", L(*trigger("too_many", "BEFORE INSERT", "order_items", STOP("Too many copies"), L("WHEN NEW.quantity > 2")), *sale((1, 4)), *COUNTITEMS),
        L(*trigger("too_many", "BEFORE INSERT", "order_items", STOP("Too many copies"), L("WHEN NEW.quantity > 5")), *sale((1, 4)), *COUNTITEMS), ["Change 2 to 5. The test is now false for 4, so the sale is saved.", "There were 150 rows, and now there are 151."], broken=True),
   task("Medium", "RAISE needs two things", "<p>This trigger should stop anyone who deletes an order. It stops with an error when you create it. Fix it. The code counts the orders, so you should see 60.</p>", L(*trigger("keep_orders", "BEFORE DELETE", "orders", L("SELECT RAISE(", "  'Do not delete orders');")), "SELECT COUNT(*) FROM orders;"),
        L(*trigger("keep_orders", "BEFORE DELETE", "orders", STOP("Do not delete orders")), "SELECT COUNT(*) FROM orders;"), ["RAISE needs to know what to do, and then the message. Add ABORT and a comma.", "There is no WHEN, so it stops every delete."], broken=True),
   task("Challenge", "No sales to nobody", "<p>Write a trigger that stops a new order if its <strong>customer_id</strong> is not in <code>customers</code>. The message is <code>No such customer</code>.</p><p>Then add order 61, for customer <strong>4</strong>, on <strong>2026-12-01</strong>, and show <strong>how many orders</strong> there are. After that, try customer 99.</p>", L("-- No sales to nobody"),
        L("-- No sales to nobody", *trigger("real_customer", "BEFORE INSERT", "orders", STOP("No such customer"), L("WHEN NEW.customer_id", "  NOT IN (", "  SELECT customer_id", "  FROM customers)")), "INSERT INTO orders", "VALUES (61, 4, '2026-12-01');", "SELECT COUNT(*) FROM orders;"), ["Customer 4 is there, so the order is saved. Now there are 61.", "Customer 99 is not there, so you see the message.", "A foreign key does the same job, and it is simpler. Use a foreign key when you make your own tables."])]),

 concept("when-not-to-use-a-trigger", "When not to use a trigger",
  "<p>A trigger does <strong>hidden work</strong>, so people can be surprised by it. One trigger can start another in a <strong>trigger chain</strong>. If there is a simpler tool, use that. <strong>DROP TRIGGER</strong> removes one you do not need.</p>",
  ["Hidden work", "Trigger chain", "DROP TRIGGER"],
  ["Ask if DEFAULT, CHECK, a foreign key or a view can do the job.", "If you use a trigger, give it a clear name.", "Make sure that the app does not do the same job too.", "Look at the list of triggers when a number is a surprise.", "Remove a trigger with DROP TRIGGER and its name."],
  [("sql3-double-change", "double"), ("sql3-trigger-chain", "chain"), ("sql3-choose-tool", "choose")],
  ("DEFAULT does it with no trigger", TRY + "<p>Then give Ben 10 points in the INSERT.</p>", L(*table("members", "  name TEXT,", "  points INTEGER DEFAULT 100"), "INSERT INTO members (name)", "VALUES ('Ada'), ('Ben');", "SELECT * FROM members;"),
   ["Each new member gets 100 points, and there is no trigger.", "DEFAULT is easy to see, because it is in CREATE TABLE."]),
  [("DROP sale_stock;", "SQL needs to know what kind of thing it is.", "DROP TRIGGER sale_stock;"),
   ("CREATE TRIGGER sale_stock\n... (fixed code)", "The old one is still there, so you get an error. Drop it first.", "DROP TRIGGER sale_stock;\nCREATE TRIGGER sale_stock\n... (fixed code)")], 5,
  [task("Easy", "Turn it off", "<p>The shop wants to change the stock by hand today. Remove the trigger <code>sale_stock</code> <strong>before</strong> the sale, so that the stock stays at 12.</p>", L(*SALE, "", "-- Remove it here:", "", *sale((1, 2)), *stock(1)),
        L(*SALE, "", "-- Remove it here:", "DROP TRIGGER sale_stock;", "", *sale((1, 2)), *stock(1)), ["DROP TRIGGER sale_stock; removes it.", "The sale is saved, but the stock does not change."]),
   task("Medium", "The wrong name", "<p>This code should remove the trigger and then show the stock. It stops with an error. Fix it.</p>", L(*SALE, "DROP TRIGGER stock_sale;", *stock(2)),
        L(*SALE, "DROP TRIGGER sale_stock;", *stock(2)), ["The names must match. Look at the Tables panel to find the right name."], broken=True),
   task("Challenge", "A list with no trigger", "<p>In the lesson, a trigger put games with low stock in a table. Make a <strong>view</strong> called <code>low_games</code> that shows the <strong>title</strong> and <strong>stock</strong> of every game with fewer than <strong>5</strong> in stock. Then show the view.</p>", L("-- A list with no trigger"),
        L("-- A list with no trigger", "DROP VIEW IF EXISTS", "  low_games;", "CREATE VIEW low_games AS", "SELECT title, stock", "FROM games", "WHERE stock < 5;", "SELECT * FROM low_games;"), ["The view looks at the stock each time, so it is always right.", "It also shows games that were low before you made it. A trigger sees only new changes."])]),
]

notes = {"title": "Section 6 notes: Rules That Run Themselves",
         "summary": "Step-by-step notes for Section 6: UPSERT, triggers, OLD and NEW, triggers that stop a change, and when not to use one, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"Do not change her points": [(3, 50), (5, 20), (7, 0)], "One word is missing": [(3, 50), (5, 30)], "The best of two scores": [(3, 50), (5, 45)],
         "Plus, not minus": [("Drum Planet", 8)], "The end is not the end": [("Space Racer", 10)], "Points for an order": [(3, 55), (5, 20)],
         "Only real changes": [(3, 12.99, 15.99)], "There is no old row": [(9,)], "When the stock goes down": [(1, 20, 15)],
         "A little more space": [(151,)], "RAISE needs two things": [(60,)], "No sales to nobody": [(61,)],
         "Turn it off": [("Space Racer", 12)], "The wrong name": [("Drum Planet", 5)], "A list with no trigger": 5}

if __name__ == "__main__":
    if check(concepts, SHOWS, EXTRA):
        sys.exit(1)
    save_notes(notes, 6)
