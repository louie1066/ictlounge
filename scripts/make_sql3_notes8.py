"""Builds content/sql-course-3/notes-8.json (SQL Advanced Section 8 notes; key word cards, alt text and Remember points come from
make_sql3_section8.py). Run: python3 scripts/make_sql3_notes8.py
Same pattern as make_sql3_notes6.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. The first three concepts use "shop-large"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import LARGE, SMALL, L, step   # noqa: E402
from make_sql3_section6 import trigger, sale, table   # noqa: E402
from make_sql3_section8 import T8, ALT8, REM8, MONTHLY, FAIR, LAST, WHO, READY, ADDED, REMOVED, ONE, DIFF, SPENT, JOINS, THIS   # noqa: E402
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T8, ALT8, REM8)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
PLATFORMS = step("platforms", L("SELECT platform,", "  COUNT(*) AS total", "FROM games", "GROUP BY platform"), last=False)
QUARTER = lambda a, b: L("WHERE order_date", f"    >= '{a}'", "  AND order_date", f"    < '{b}'")   # noqa: E731
CITIES = L("SELECT c.city,", "  COUNT(*) AS never", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "WHERE o.order_id IS NULL", "  AND c.city = 'Oakport'", "GROUP BY c.city;")
JOINED = L("SELECT CASE", "  WHEN joined", "    < '2025-01-01'", "    THEN 'Old'", "  ELSE 'New' END AS status,", "  COUNT(*) AS total", "FROM customers", "GROUP BY status;")
TOP5 = L(*step("spent", SPENT, last=False), "ranked AS (", "  SELECT *, RANK() OVER (", "    ORDER BY money DESC)", "    AS place", "  FROM spent)", "SELECT place, customer_id,", "  ROUND(money, 2)", "FROM ranked", "WHERE place <= 5", "ORDER BY place;")
CITYT = L(*table("city_totals", "  city TEXT PRIMARY KEY,", "  people INTEGER NOT NULL"), "INSERT INTO city_totals", "SELECT city, COUNT(*)", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city;")
CITYADD = trigger("person_added", "AFTER INSERT", "customers", L("UPDATE city_totals", "SET people = people + 1", "WHERE city = NEW.city;"))
LIA = L("INSERT INTO customers", "VALUES (26, 'Lia', 'Park',", "  'lia.park@example.com',", "  'Seaview', '2026-12-01');")
SEAVIEW = L("SELECT * FROM city_totals", "WHERE city = 'Seaview';")

concepts = [
 concept("plan-the-report", "Planning a report",
  "<p>Start with a <strong>report brief</strong>: the questions, in plain words. Check which dates the data covers. Then build each answer from named steps, and end with a <strong>finding</strong>.</p>",
  ["Report brief", "Finding"],
  ["Write the questions.", "Find the first and last date in the data.", "Write one named step, and run it.", "Add the next step, and run it again.", "Write one plain sentence about the result."],
  ("sql3-report-plan", "plan"),
  ("the busiest month of all", TRY, L(*MONTHLY, "SELECT month, total", "FROM monthly", "ORDER BY total DESC", "LIMIT 1;"), ["The step counts the orders in each month.", "The main query sorts the months and keeps one.", "The finding: January 2025 was the busiest month, with 2,230 orders."]),
  [("Finding: total = 23,316", "This is only a number. Say what it means.", "Finding: 2026 has fewer orders\nso far. December is missing."),
   ("COUNT(strftime('%m', d))", "This counts every row. Count each month once.", "COUNT(DISTINCT\n  strftime('%m', d))")], 1,
  [task("Easy", "How many days?", "<p>On how many <strong>different days</strong> of 2026 were there orders? Show one number.</p>", L("-- Days with orders in 2026"), L("-- Days with orders in 2026", "SELECT COUNT(", "  DISTINCT order_date)", "FROM orders", "WHERE order_date", "  >= '2026-01-01';"), ["Use COUNT(DISTINCT order_date).", "There were orders on every day from 1 January to 30 November."]),
   task("Medium", "The step has another name", "<p>This query should count the months in the data, but it stops with an error. Fix it.</p>", L(*MONTHLY, "SELECT COUNT(*) FROM months;"), L(*MONTHLY, "SELECT COUNT(*)", "FROM monthly;"), ["The name after FROM must match the name after WITH.", "3 years of 12 months, and 11 more."], broken=True),
   task("Challenge", "Months over the average", "<p>How many months had <strong>more orders than the average</strong> month? The step is ready. Show one number.</p>", L(*MONTHLY, "SELECT * FROM monthly;"), L(*MONTHLY, "SELECT COUNT(*) FROM monthly", "WHERE total > (", "  SELECT AVG(total)", "  FROM monthly);"), ["Use the step twice: once in FROM, and once in a subquery with AVG."])], db=LARGE),

 concept("report-1-sales-and-trends", "Comparing years fairly",
  "<p>If one year has fewer months, a total is not fair. Make a <strong>like-for-like</strong> comparison, and show the <strong>percentage change</strong>. A <strong>total row</strong> at the end lets you check the whole table.</p>",
  ["Like-for-like", "Percentage change", "Total row"],
  ["Keep the same months in every year.", "Take the old number away from the new number.", "Multiply by 100.0, and divide by the old number.", "Add a total row with UNION ALL.", "Check that the total matches the number you found before."],
  [("sql3-like-for-like", "fair"), ("sql3-total-row", "total")],
  ("games on each platform, with a total", TRY, L(*PLATFORMS, "report AS (", "  SELECT * FROM platforms", "  UNION ALL", "  SELECT 'All', SUM(total)", "  FROM platforms)", "SELECT * FROM report", "ORDER BY platform = 'All',", "  platform;"), ["The step gives one row for each platform.", "The row All adds them up. There are 1,000 games.", "The first line of ORDER BY keeps All at the end."]),
  [("(new - old) * 100.0 / new", "Compare with the old number, so divide by it.", "(new - old) * 100.0 / old"),
   ("(90 - 120) * 100 / 121", "With whole numbers only, the decimals are lost.", "(90 - 120) * 100.0 / 121"),
   ("SELECT * FROM report\nORDER BY genre;", "All is in the A to Z list, so it is not last.", "SELECT * FROM report\nORDER BY genre = 'All',\n  genre;")], 2,
  [task("Easy", "Up or down?", "<p>A game sold 80 copies last year and 92 this year. Show the <strong>percentage change</strong>, rounded to 1 decimal place.</p>", L("-- From 80 to 92"), L("-- From 80 to 92", "SELECT ROUND((92 - 80)", "  * 100.0 / 80, 1);"), ["(new - old) * 100.0 / old", "The answer is 15.0."]),
   task("Medium", "Two columns, then one", "<p>This query should end with a total row, but it stops with an error. Fix it.</p>", L(*PLATFORMS, "report AS (", "  SELECT * FROM platforms", "  UNION ALL", "  SELECT SUM(total)", "  FROM platforms)", "SELECT * FROM report", "ORDER BY platform = 'All',", "  platform;"),
        L(*PLATFORMS, "report AS (", "  SELECT * FROM platforms", "  UNION ALL", "  SELECT 'All', SUM(total)", "  FROM platforms)", "SELECT * FROM report", "ORDER BY platform = 'All',", "  platform;"), ["Both parts of a UNION need the same number of columns.", "Add 'All' as the first column."], broken=True),
   task("Challenge", "January to March", "<p>Count the orders in <strong>January to March</strong> of 2025 and of 2026. Show the <strong>year</strong> and the <strong>total</strong>.</p>", L("-- The first three months"),
        L("-- The first three months", "SELECT", "  strftime('%Y',", "    order_date) AS year,", "  COUNT(*) AS total", "FROM orders", "WHERE order_date", "    >= '2025-01-01'", "  AND strftime('%m',", "    order_date) <= '03'", "GROUP BY year;"), ["Keep the months up to '03', and the years from 2025.", "Then group by year."])], db=LARGE),

 concept("report-2-customers-and-top-games", "Groups of customers",
  "<p>A <strong>customer group</strong> holds people who act in the same way. Find one fact about each customer, such as the last order, and use CASE to name the group. Use INTERSECT and EXCEPT to compare two lists of customers.</p>",
  ["Customer group"],
  ["Start from customers, and LEFT JOIN orders.", "Find the last order of each customer in a step.", "In CASE, test for IS NULL first.", "Count the customers in each group.", "Check that the groups add up to all the customers."],
  ("sql3-customer-groups", "groups"),
  ("customers from Oakport who never ordered", TRY + "<p>Then try another city.</p>", CITIES, ["LEFT JOIN keeps the customers with no orders.", "IS NULL then keeps only those customers."]),
  [("CASE\n  WHEN last_date\n    < '2026-01-01'\n    THEN 'Quiet'\n  ELSE 'Active' END", "A NULL date goes to ELSE, so people who never ordered look active.", "CASE\n  WHEN last_date IS NULL\n    THEN 'Never ordered'\n  ..."),
   ("this_year EXCEPT last_year", "This gives the new customers, not the ones who left.", "last_year EXCEPT this_year")], 3,
  [task("Easy", "Old and new", "<p>Put the customers in two groups by the date they <strong>joined</strong>: <code>Old</code> (before 2025) and <code>New</code> (the rest). Show the group and the number of customers.</p>", L("-- Old and new customers"), L("-- Old and new customers", *JOINED), ["Use CASE WHEN joined < '2025-01-01'.", "The two numbers add up to 20,000."]),
   task("Medium", "A comma too many", "<p>This query should count the customers who ordered in November 2026 but not in October 2026. It stops with an error. Fix it.</p>",
        L(*step("october", WHO("2026-10-01", "2026-11-01"), last=False), *step("november", WHO("2026-11-01", "2026-12-01"), first=False, last=False), "SELECT COUNT(*) FROM (", "  SELECT * FROM november", "  EXCEPT", "  SELECT * FROM october);"),
        L(*step("october", WHO("2026-10-01", "2026-11-01"), last=False), *step("november", WHO("2026-11-01", "2026-12-01"), first=False), "SELECT COUNT(*) FROM (", "  SELECT * FROM november", "  EXCEPT", "  SELECT * FROM october);"), ["There is no comma after the last step."], broken=True),
   task("Challenge", "The top 5 customers", "<p>Show the <strong>place</strong>, <strong>customer_id</strong> and <strong>money</strong> (rounded to 2 decimal places) of the 5 customers who have spent the most. Use RANK, so that a tie shows both. The step is ready.</p>", L(*step("spent", SPENT), "SELECT * FROM spent", "LIMIT 5;"), TOP5, ["Add a second step with RANK() OVER (ORDER BY money DESC).", "Then keep place <= 5. Customer 4342 is first."])], db=LARGE),

 concept("a-table-that-looks-after-itself", "A table that looks after itself",
  "<p>A <strong>summary table</strong> keeps totals ready, so that a report is quick. Triggers keep it right when the data changes. A <strong>self-check query</strong> proves that the totals still match.</p>",
  ["Summary table", "Self-check query"],
  ["Ask first if a view is fast enough. It is simpler.", "Create the table, and fill it with INSERT ... SELECT.", "Write a trigger for a new row, with an UPSERT.", "Write a trigger for a deleted row, and one for a changed row.", "Change some data, then run the self-check."],
  ("sql3-summary-table", "keeps"),
  ("a sale is added, then deleted", "<p>Press <strong>Reset database</strong>. Then click <strong>Try it</strong> and press Run.</p>", L(*READY, *ADDED, *REMOVED, *sale((1, 2)), *ONE(1), "DELETE FROM order_items", "WHERE item_id = 151;", *ONE(1)), ["Game 1 goes from 3 to 5, and back to 3.", "Each trigger does one job."]),
  [("copies = copies + NEW.quantity", "After an update, this forgets to take away the old number.", "copies = copies\n  - OLD.quantity\n  + NEW.quantity"),
   ("INSERT INTO game_totals\nSELECT game_id, SUM(quantity)\nFROM order_items;", "With no GROUP BY, there is only one row.", "INSERT INTO game_totals\nSELECT game_id, SUM(quantity)\nFROM order_items\nGROUP BY game_id;")], 4,
  [task("Easy", "Find the wrong total", "<p>Somebody changed a total by hand. Add a <strong>self-check</strong> that shows the wrong row. The table <code>game_totals</code> is ready.</p>", L(*READY, "UPDATE game_totals", "SET copies = 0", "WHERE game_id = 3;", "-- Your self-check:"), L(*READY, "UPDATE game_totals", "SET copies = 0", "WHERE game_id = 3;", "-- Your self-check:", *DIFF), ["Work out the real totals in a step.", "Then SELECT * FROM game_totals EXCEPT SELECT * FROM the step."]),
   task("Medium", "The game is there already", "<p>This trigger works for a new game, but this code stops with an error, because game 1 is in the table already. Fix the trigger. Press <strong>Reset database</strong> before you run it again.</p>",
        L(*READY, *trigger("sale_added", "AFTER INSERT", "order_items", L("INSERT INTO game_totals", "VALUES (NEW.game_id,", "  NEW.quantity);")), *sale((1, 2)), *ONE(1)), L(*READY, *ADDED, *sale((1, 2)), *ONE(1)), ["Add ON CONFLICT (game_id) DO UPDATE SET copies = copies + excluded.copies.", "Game 1 should have 5."], broken=True),
   task("Challenge", "People in each city", "<p>The table <code>city_totals</code> has the number of customers in each city. Write a trigger that adds 1 to the right city when a <strong>new customer</strong> is added. Then the code adds Lia, from Seaview.</p>", L(*CITYT, "", "-- Your trigger:", "", *LIA, *SEAVIEW), L(*CITYT, "", "-- Your trigger:", *CITYADD, "", *LIA, *SEAVIEW),
        ["AFTER INSERT ON customers, then UPDATE city_totals SET people = people + 1.", "The city is in NEW.city."])]),
]

notes = {"title": "Section 8 notes: Final Project: Shop Analyst",
         "summary": "Step-by-step notes for Section 8: planning a report, comparing years fairly, putting customers in groups and building a summary table that looks after itself, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows; None: printed, to read by eye)
SHOWS = {"How many days?": [(334,)], "The step has another name": [(47,)], "Months over the average": None, "Up or down?": [(15.0,)], "Two columns, then one": 5, "January to March": 2, "Old and new": 2, "A comma too many": None, "The top 5 customers": 5,
         "Find the wrong total": [(3, 0)], "The game is there already": [(1, 5)], "People in each city": 1}

if __name__ == "__main__":
    if check(concepts, SHOWS, SMALL):
        sys.exit(1)
    save_notes(notes, 8)
