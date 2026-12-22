"""Builds content/sql-course-3/notes-4.json (SQL Advanced Section 4 notes; key word cards, alt text and Remember points come from
make_sql3_section4.py). Run: python3 scripts/make_sql3_notes4.py
Same pattern as make_sql3_notes3.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. All five concepts use "shop-small"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import SMALL, L, step   # noqa: E402
from make_sql3_section4 import T4, ALT4, REM4, FULL, COPIES, GAP, monthly, over, change, visits, sold, year, pivot   # noqa: E402
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T4, ALT4, REM4)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
WAITS = L("  ROUND(AVG(", "    JULIANDAY(order_date)", "    - JULIANDAY(last_date)", "    ), 1) AS average")

concepts = [
 concept("running-totals", "Running totals",
  "<p>A <strong>running total</strong> grows with each row. Put <strong>ORDER BY</strong> inside OVER, and SUM adds up the rows from the first one to this one. Add <strong>PARTITION BY</strong> to start the total again for each group.</p>",
  ["Running total", "SUM with ORDER BY", "Restart the total"],
  ["If you need totals for each month first, make them in a named step.", "Write SUM and the column, then OVER and an opening bracket.", "To start again for each group, write PARTITION BY and a column.", "Write ORDER BY and the column that puts the rows in order.", "If two rows can be equal, add a tie-breaker."],
  [("sql3-running-total", "running"), ("sql3-restart-total", "restart")],
  ("the stock of the Sport games, added up", TRY + "<p>Then change Sport to Racing.</p>", L("SELECT title, stock,", *over("SUM(stock)", "title"), "FROM games", "WHERE genre = 'Sport';"),
   ["Candy League has 19 and Garden Club has 28, so the second row shows 47.", "The last row shows 101, the stock of all 5 Sport games."]),
  [("SELECT title,\n  SUM(stock) OVER ()\nFROM games\nORDER BY title;", "ORDER BY is outside the brackets. It only sorts the result, so every row shows the full total.", "SELECT title,\n  SUM(stock) OVER (\n    ORDER BY title)\nFROM games;"),
   ("COUNT(*) OVER (\n  ORDER BY order_date)", "Two orders on one day are added together, so a number is missed.", "COUNT(*) OVER (\n  ORDER BY order_date,\n    order_id)")], 1,
  [task("Easy", "Copies so far", "<p>Change this query, so that it shows a <strong>running total</strong> of the quantity, in order of item_id, not the full total.</p>", L("SELECT item_id, quantity,", "  SUM(quantity) OVER ()", "    AS running", "FROM order_items;"),
        L("SELECT item_id, quantity,", *over("SUM(quantity)", "item_id"), "FROM order_items;"), ["Put ORDER BY item_id in the empty brackets."]),
   task("Medium", "The words are in the wrong order", "<p>This query should make a running total of the orders that starts again each year. It stops with an error. Fix it.</p>", L(*monthly(year=True), "SELECT month, orders,", "  SUM(orders) OVER (", "    ORDER BY month", "    PARTITION BY year)", "FROM monthly;"),
        L(*monthly(year=True), "SELECT month, orders,", "  SUM(orders) OVER (", "    PARTITION BY year", "    ORDER BY month)", "FROM monthly;"), ["Inside OVER, PARTITION BY always comes before ORDER BY."], broken=True),
   task("Challenge", "The 100th copy", "<p>In which month did the shop sell its <strong>100th copy</strong>? The step gives the copies sold in each month. Show one row, with the month and the running total.</p>", L("-- The 100th copy", *COPIES, "SELECT month, copies", "FROM monthly;"),
        L("-- The 100th copy", *COPIES[:-1], COPIES[-1] + ",", *step("totals", L("SELECT month,", *over("SUM(copies)"), "FROM monthly"), first=False), "SELECT month, running", "FROM totals", "WHERE running >= 100", "ORDER BY month", "LIMIT 1;"), ["Make the running total in a second step.", "Keep the rows where it is 100 or more, and take the first one.", "September 2025, with a running total of 104."])]),

 concept("this-month-and-last-month", "LAG and LEAD",
  "<p><strong>LAG()</strong> gets a value from an earlier row, and <strong>LEAD()</strong> gets one from a later row. Use them to find the <strong>change</strong> from one month to the next. The <strong>offset</strong> says how many rows to go.</p>",
  ["LAG()", "LEAD()", "Change", "Offset"],
  ["Make sure there is one row for each month. If a month can be missing, use a calendar step.", "Write LAG and the column you want from the row before.", "Write OVER with ORDER BY month in the brackets.", "For the change, subtract: this value minus the LAG value.", "To go back more than one row, add the offset, such as LAG(orders, 12)."],
  [("sql3-lag-lead", "lag"), ("sql3-missing-month", "missing")],
  ("the real change, with no missing month", TRY + "<p>Look at December 2025 and January 2026.</p>", L(*FULL, "SELECT month, orders,", *change(), "FROM monthly;"),
   ["December has 0 orders and November had 1, so the difference is -1.", "January has 3 orders, so the difference is 3."]),
  [("LAG(orders)\n  - orders", "Old minus new gives the wrong sign, and LAG needs OVER.", "orders - LAG(orders)\n  OVER (ORDER BY month)"),
   ("LAG(12, orders)", "The column comes first, and then the offset.", "LAG(orders, 12)")], 2,
  [task("Easy", "Look the other way", "<p>Change this query, so that it shows the orders of the <strong>next</strong> month, not the last one.</p>", L(*monthly(), "SELECT month, orders,", *over("LAG(orders)", name="other"), "FROM monthly;"),
        L(*monthly(), "SELECT month, orders,", *over("LEAD(orders)", name="other"), "FROM monthly;"), ["LEAD looks forward."]),
   task("Medium", "LAG on its own", "<p>This query should show the orders of the month before. It stops with an error. Fix it.</p>", L(*monthly(), "SELECT month, orders,", "  LAG(orders) AS last_month", "FROM monthly;"),
        L(*monthly(), "SELECT month, orders,", *over("LAG(orders)", name="last_month"), "FROM monthly;"), ["LAG is a window function, so it needs OVER.", "Tell it the order: ORDER BY month."], broken=True),
   task("Challenge", "Only the good months", "<p>Show the <strong>months</strong> that had <strong>more orders</strong> than the month before, and the <strong>difference</strong>. Use the calendar step, so that no month is missing.</p>", L("-- Only the good months", *FULL, "SELECT month, orders", "FROM monthly;"),
        L("-- Only the good months", *FULL[:-1], FULL[-1] + ",", *step("changes", L("SELECT month,", *change(), "FROM monthly"), first=False), "SELECT month, difference", "FROM changes", "WHERE difference > 0;"), ["WHERE cannot use a window, so find the difference in another step.", "Then keep the rows where it is above 0."])]),

 concept("days-between-orders", "Days between dates",
  "<p>SQLite stores dates as text. <strong>JULIANDAY()</strong> turns a date into a day number, so that you can subtract. Use it with LAG to find the <strong>days between</strong> one order and the next.</p>",
  ["JULIANDAY()", "Days between"],
  ["Get the earlier date with LAG, in a named step.", "To keep customers apart, use PARTITION BY customer_id.", "In the main query, put JULIANDAY( ) around each date.", "Subtract the earlier date from the later one."],
  ("sql3-days-between", "days"),
  ("how old is each PC game?", TRY + "<p>Then change the date to your next birthday.</p>", L("SELECT title,", "  JULIANDAY('2026-11-30')", "  - JULIANDAY(release_date)", "    AS days", "FROM games", "WHERE platform = 'PC';"),
   ["The later date comes first, so the answers are above 0.", "For an age in years, divide the days by 365.25."]),
  [("order_date - last_date", "SQLite subtracts only the years.", "JULIANDAY(order_date)\n  - JULIANDAY(last_date)"),
   ("JULIANDAY(last_date)\n  - JULIANDAY(order_date)", "The dates are the wrong way round, so the answer has a minus sign.", "JULIANDAY(order_date)\n  - JULIANDAY(last_date)")], 3,
  [task("Easy", "Days in a leap year", "<p>Change this query, so that it shows the number of days from 1 January <strong>2024</strong> to 1 January <strong>2025</strong>.</p>", L("SELECT", "  JULIANDAY('2026-01-01')", "  - JULIANDAY('2025-01-01');"),
        L("SELECT", "  JULIANDAY('2025-01-01')", "  - JULIANDAY('2024-01-01');"), ["The answer is 366, because 2024 was a leap year."]),
   task("Medium", "A spelling mistake", "<p>This query should show how many days before 30 November 2026 each customer joined. It stops with an error. Fix it.</p>", L("SELECT first_name,", "  JULIANDATE('2026-11-30')", "  - JULIANDATE(joined)", "    AS days", "FROM customers;"),
        L("SELECT first_name,", "  JULIANDAY('2026-11-30')", "  - JULIANDAY(joined)", "    AS days", "FROM customers;"), ["The name of the function is JULIANDAY. Change it in both places."], broken=True),
   task("Challenge", "Who waits the longest?", "<p>For each customer with <strong>more than one order</strong>, show the <strong>customer_id</strong> and their <strong>average wait</strong> in days, rounded to 1 decimal place. Put the longest first.</p>", L("-- Who waits the longest?", *visits(), "SELECT * FROM visits;"),
        L("-- Who waits the longest?", *visits(), "SELECT customer_id,", *WAITS, "FROM visits", "WHERE last_date IS NOT NULL", "GROUP BY customer_id", "ORDER BY average DESC;"), ["Leave out the first orders with WHERE last_date IS NOT NULL.", "Group by customer_id, and find the average of the days."])]),

 concept("moving-averages", "Moving averages",
  "<p>A <strong>moving average</strong> smooths a list that jumps up and down. The <strong>frame</strong> chooses which rows to use. With <strong>2 PRECEDING</strong> and the current row, each average uses 3 rows.</p>",
  ["Moving average", "Frame", "2 PRECEDING"],
  ["Make one row for each month or day.", "Write AVG and the column, then OVER and an opening bracket.", "Write ORDER BY and the date.", "Write ROWS BETWEEN 2 PRECEDING AND CURRENT ROW.", "Close the bracket, and use ROUND to tidy the answer.", "Be careful with the first rows, because they have fewer rows to use."],
  ("sql3-moving-average", "moving"),
  ("a 3-month average with no missing month", TRY + "<p>Then change 2 to 5 for a 6-month average.</p>", L(*FULL, "SELECT month, orders,", *over("AVG(orders)", name="average", frame=2, places=1), "FROM monthly;"),
   ["For December 2025 the average is (2 + 1 + 0) / 3 = 1.", "The calendar step gives December a row, so 3 rows are always 3 months."]),
  [("ROWS BETWEEN 3 PRECEDING\n  AND CURRENT ROW", "This uses 4 rows, because the current row counts too.", "ROWS BETWEEN 2 PRECEDING\n  AND CURRENT ROW"),
   ("AVG(orders) OVER (\n  ROWS BETWEEN 2 PRECEDING\n  AND CURRENT ROW)", "There is no ORDER BY, so \"before\" has no meaning.", "AVG(orders) OVER (\n  ORDER BY month\n  ROWS BETWEEN 2 PRECEDING\n  AND CURRENT ROW)")], 4,
  [task("Easy", "Five months", "<p>Change this query, so that each average uses <strong>5</strong> rows.</p>", L(*monthly(), "SELECT month,", *over("AVG(orders)", name="average", frame=2, places=1), "FROM monthly;"),
        L(*monthly(), "SELECT month,", *over("AVG(orders)", name="average", frame=4, places=1), "FROM monthly;"), ["Four rows before and this one make 5."]),
   task("Medium", "A word is missing", "<p>This query should show a 3-month moving average. It stops with an error. Fix it.</p>", L(*monthly(), "SELECT month,", "  AVG(orders) OVER (", "    ORDER BY month", "    ROWS BETWEEN 2 PRECEDING", "    CURRENT ROW)", "FROM monthly;"),
        L(*monthly(), "SELECT month,", "  AVG(orders) OVER (", "    ORDER BY month", "    ROWS BETWEEN 2 PRECEDING", "    AND CURRENT ROW)", "FROM monthly;"), ["BETWEEN always needs AND: BETWEEN this AND that."], broken=True),
   task("Challenge", "Full frames only", "<p>Show the 3-month moving average, rounded to 1 decimal place, but <strong>leave out</strong> the months that have fewer than 3 rows to use. Show the month and the average.</p>", L("-- Full frames only", *monthly(), "SELECT * FROM monthly;"),
        L("-- Full frames only", *monthly(last=False), *step("smooth", L("SELECT month,", *over("AVG(orders)", name="average", frame=2, places=1, comma=True), *over("COUNT(*)", name="rows_used", frame=2), "FROM monthly"), first=False), "SELECT month, average", "FROM smooth", "WHERE rows_used = 3;"), ["In a step, count the rows in the same frame with COUNT(*).", "In the main query, keep the rows where the count is 3.", "20 months: the first two are left out."])]),

 concept("pivot-tables", "Pivot tables",
  "<p>A <strong>pivot table</strong> has one group down the side and another across the top. GROUP BY makes the rows. A <strong>CASE inside SUM</strong> makes each column. <strong>ELSE 0</strong> shows 0, not NULL, when nothing matches.</p>",
  ["Pivot table", "CASE inside SUM", "ELSE 0"],
  ["Decide what goes down the side and what goes across the top.", "Make a step with one row for each sale, with both of those columns and the number to add.", "In the main query, write the column for the side.", "For each column across the top, write SUM(CASE WHEN ... THEN ... ELSE 0 END) and a name.", "Add GROUP BY and the column for the side."],
  ("sql3-pivot", "pivot"),
  ("games on each platform", TRY + "<p>Then add a third column for the Console games.</p>", L("SELECT genre,", "  SUM(CASE WHEN", "    platform = 'PC'", "    THEN 1 ELSE 0 END) AS pc,", "  SUM(CASE WHEN", "    platform = 'Phone'", "    THEN 1 ELSE 0 END)", "    AS phone", "FROM games", "GROUP BY genre;"),
   ["To count rows, add 1 for each match and 0 for the others.", "There is no step here, because one table has everything."]),
  [("SUM(CASE WHEN year = 2025\n  THEN quantity ELSE 0 END)", "strftime gives text, so the year needs quotes. Without them, nothing matches here.", "SUM(CASE WHEN year = '2025'\n  THEN quantity ELSE 0 END)"),
   ("GROUP BY genre, year", "This gives a row for each year again.", "GROUP BY genre")], 5,
  [task("Easy", "No more NULL", "<p>Change this query, so that Music shows <strong>0</strong>, not NULL.</p>", L(*sold(), "SELECT genre,", *year(2025, comma=False, other=False), "FROM sales", "GROUP BY genre;"),
        L(*sold(), "SELECT genre,", *year(2025, comma=False), "FROM sales", "GROUP BY genre;"), ["Add ELSE 0 before END."]),
   task("Medium", "CASE has no end", "<p>This query should count the games in each genre that have fewer than 10 in stock. It stops with an error. Fix it.</p>", L("SELECT genre,", "  SUM(CASE WHEN stock < 10", "    THEN 1 ELSE 0) AS low", "FROM games", "GROUP BY genre;"),
        L("SELECT genre,", "  SUM(CASE WHEN stock < 10", "    THEN 1 ELSE 0 END) AS low", "FROM games", "GROUP BY genre;"), ["Every CASE needs END."], broken=True),
   task("Challenge", "Months and years", "<p>Show a table with <strong>months</strong> 01 to 12 down the side, and the number of <strong>orders</strong> in <strong>2025</strong> and in <strong>2026</strong> across the top. Sort it by month.</p>", L("-- Months and years"),
        L("-- Months and years", *step("dates", L("SELECT", "  strftime('%m', order_date)", "    AS month,", "  strftime('%Y', order_date)", "    AS year", "FROM orders")), "SELECT month,", "  SUM(CASE WHEN year = '2025'", "    THEN 1 ELSE 0 END)", "    AS y2025,", "  SUM(CASE WHEN year = '2026'", "    THEN 1 ELSE 0 END)", "    AS y2026", "FROM dates", "GROUP BY month", "ORDER BY month;"), ["In a step, get the month with '%m' and the year with '%Y'.", "Add 1 for each order in the right year.", "11 rows: neither year has an order in December, so there is no row 12."])]),
]

notes = {"title": "Section 4 notes: Change over Time",
         "summary": "Step-by-step notes for Section 4: running totals, LAG and LEAD, days between dates, moving averages and pivot tables, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"Copies so far": 150, "The words are in the wrong order": 22, "The 100th copy": [("2025-09", 104)], "Look the other way": 22, "LAG on its own": 22, "Only the good months": None, "Days in a leap year": [(366,)], "A spelling mistake": 25,
         "Who waits the longest?": None, "Five months": 22, "A word is missing": 22, "Full frames only": 20, "No more NULL": 7, "CASE has no end": 7, "Months and years": 11}

if __name__ == "__main__":
    if check(concepts, SHOWS, SMALL):
        sys.exit(1)
    save_notes(notes, 4)
