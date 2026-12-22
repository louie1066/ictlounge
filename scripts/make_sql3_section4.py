"""Builds content/sql-course-3/section-4.json (SQL Advanced, Section 4 Change over Time). Run: python3 scripts/make_sql3_section4.py
Same pattern as make_sql3_section3.py. Lessons 1 to 5 use "shop-small" (set on section 4 in course.json); lesson 6 sets "shop-large".
Diagrams: scripts/make_sql3_diagrams.py (section_4). Notes: scripts/make_sql3_notes4.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import (SMALL, LARGE, L, RUNS, WITH, same, need, quiz, predict, fill, task, step, calendar, builder, TRY,   # noqa: E402
                                test_lessons, check_lines, save)

ALT4 = {
    "running": "A running total of orders. January 2025 has 2 orders and the running total is 2. February has 2, and 2 + 2 is 4. March has 5, and 4 + 5 is 9. April has 1, and 9 + 1 is 10.",
    "restart": "The total starts again each year. In October 2025 the shop has 2 orders and the running total is 27. In November 2025 it has 1, and the total is 28. January 2026 is a new year with 3 orders, so the total starts again at 3. February 2026 has 2, and the total is 5.",
    "lag": "LAG looks back and LEAD looks forward. The row for March 2025 has 5 orders. LAG gets 2 from the row before, February. LEAD gets 1 from the row after, April. The change in March is 5 minus 2, which is 3.",
    "missing": "The missing month. With no calendar, the row before January 2026 is November 2025, with 1 order, because December has no row. With a calendar step, December 2025 has a row with 0 orders, so LAG gives 0 for January 2026.",
    "days": "The days between customer 1's orders. The orders are on 10 February 2025, 3 June 2025, 20 October 2025 and 9 August 2026. The gaps are 113 days, 139 days and 293 days. The first order has no order before it, so its gap is NULL.",
    "moving": "A 3-month moving average. The orders are 2 in January, 2 in February, 5 in March, 1 in April and 1 in May 2025. For March the frame is January, February and March, and the average is 3. For April the frame moves down one row to February, March and April, and the average is 2.7.",
    "pivot": "From a long list to a pivot table. The long list has one row for each genre and year: Racing 2025 has 29, Racing 2026 has 22, Sport 2025 has 13 and Sport 2026 has 21. The pivot table has one row for each genre and one column for each year: Racing has 29 and 22, and Sport has 13 and 21.",
    "tools": "Which tool do you need? To see growth, use SUM with ORDER BY in OVER. To compare with the row before, use LAG. To count days, subtract two JULIANDAY numbers. To see the trend, use AVG with ROWS. To put years across the top, use SUM with CASE.",
}

# Key word cards, as approved by Mark (23 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T4 = {c["word"]: c for c in [
    _c("Running total", "A total that grows with each row.", "2, 4, 9, 10"),
    _c("SUM with ORDER BY", "Adds up the rows from the first one to this one.", "SUM(orders) OVER (ORDER BY month)", "ORDER BY month"),
    _c("Restart the total", "PARTITION BY starts the total again for each group.", "PARTITION BY year"),
    _c("LAG()", "Gets a value from an earlier row.", "LAG(orders) OVER (ORDER BY month)", "LAG(orders)"),
    _c("LEAD()", "Gets a value from a later row.", "LEAD(orders) OVER (ORDER BY month)", "LEAD(orders)"),
    _c("Change", "This value minus the one before.", "5 - 2 = 3", "3"),
    _c("Offset", "How many rows to go back or forward.", "LAG(sales, 12)", "12"),
    _c("JULIANDAY()", "Turns a date into a day number, so you can subtract dates.", "JULIANDAY(order_date)", "JULIANDAY"),
    _c("Days between", "One day number minus another.", "10 Feb to 3 June 2025 = 113 days", "113 days"),
    _c("Moving average", "The average of this row and a few rows before it.", "(2 + 2 + 5) / 3 = 3", "3"),
    _c("Frame", "The rows near this one that the window uses.", "ROWS BETWEEN 2 PRECEDING AND CURRENT ROW"),
    _c("2 PRECEDING", "Start two rows before this one.", "ROWS BETWEEN 2 PRECEDING AND CURRENT ROW", "2 PRECEDING"),
    _c("Pivot table", "A table with one group down the side and another across the top.", "genres down, years across"),
    _c("CASE inside SUM", "Adds a number only when the test is true.", "SUM(CASE WHEN year = '2025' THEN quantity ELSE 0 END)", "CASE WHEN year = '2025' THEN quantity"),
    _c("ELSE 0", "Shows 0, not NULL, when nothing matches.", "THEN quantity ELSE 0 END", "ELSE 0"),
]}

# Remember boxes, as approved by Mark (23 Dec 2026).
REM4 = {
    1: ["ORDER BY inside OVER turns a total into a running total.", "Rows with the same date get the same running total. Add a tie-breaker, such as <code>order_id</code>.", "Use PARTITION BY to start again for each year."],
    2: ["LAG looks back, and LEAD looks forward.", "The first row has nothing before it, so LAG gives NULL.", "LAG goes back one row, not one month. If a month is missing, it uses the month before that."],
    3: ["Use JULIANDAY before you subtract dates. In SQLite, one text date minus another gives the wrong answer.", "PARTITION BY <code>customer_id</code> keeps each customer's orders apart.", "A first order has no gap, so it shows NULL, and AVG leaves it out."],
    4: ["A moving average makes a jumpy list smoother, so you can see the trend.", "<code>2 PRECEDING</code> and the current row make 3 rows.", "The first two rows have fewer rows to use, so be careful with them."],
    5: ["GROUP BY makes the rows, and each CASE makes one column.", "Use ELSE 0 to show 0 in place of NULL.", "A new year needs a new column, because SQL does not add it for you."],
    6: ["Use SUM with ORDER BY to see growth, and LAG to see change.", "Use a moving average to see the trend.", "Check for missing months before you compare rows."],
}

# ---------- Code used more than once ----------
MONTH = L("strftime('%Y-%m',", "  order_date) AS month,")


def monthly(last=True, year=False):
    """The step monthly: the orders in each month (and the year, for PARTITION BY)"""
    extra = L("  strftime('%Y',", "    order_date) AS year,") if year else []
    return step("monthly", L("SELECT", *["  " + x for x in MONTH], *extra, "  COUNT(*) AS orders", "FROM orders", "GROUP BY " + ("year, month" if year else "month")), last=last)


def over(func, order="month", by=None, name="running", comma=False, frame=None, places=None):
    """A window column on short lines, with a frame of `frame` rows before this one, and ROUND if places is set"""
    first, *more = order.split(", ")   # a tie-breaker goes on its own line, so it fits a phone inside a step too
    inside = ([f"    PARTITION BY {by}"] if by else []) + [f"    ORDER BY {first}" + ("," if more else "")] + [f"      {m}" for m in more]
    if frame:
        inside += [f"    ROWS BETWEEN {frame} PRECEDING", "    AND CURRENT ROW"]
    head = f"  ROUND({func} OVER (" if places is not None else f"  {func} OVER ("
    return [head] + inside[:-1] + [inside[-1] + (f"), {places})" if places is not None else ")"), f"    AS {name}" + ("," if comma else "")]


def change(col="orders", offset=None, name="difference"):
    """orders - LAG(orders) OVER (ORDER BY month) AS difference (CHANGE is a reserved word in MySQL)"""
    return L(f"  {col} - LAG({col}{', ' + str(offset) if offset else ''})", "    OVER (ORDER BY month)", f"    AS {name}")


# Every month from January 2025 to November 2026, with 0 for the month that has no orders
FULL = L(*step("months", calendar("2025-01-01", "2026-11-01"), last=False, recursive=True),
         *step("monthly", L("SELECT strftime('%Y-%m',", "  m.day) AS month,", "COUNT(o.order_id) AS orders", "FROM months AS m", "LEFT JOIN orders AS o", "ON strftime('%Y-%m',", "    o.order_date)", "  = strftime('%Y-%m', m.day)", "GROUP BY month"), first=False))


def visits(extra="", last=True):
    """The step visits: each order with the date of the same customer's order before it"""
    return step("visits", L("SELECT customer_id,", "  order_date,", *over("LAG(order_date)", "order_date" + extra, "customer_id", "last_date"), "FROM orders"), last=last)


GAP = L("  JULIANDAY(order_date)", "    - JULIANDAY(last_date)", "    AS days")
ITEMS = L("FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "INNER JOIN orders AS o", "ON i.order_id = o.order_id")


def sold(col="genre", last=True):
    """The step sales: one row for each item sold, with its genre or platform, its year and how many"""
    return step("sales", L(f"SELECT g.{col},", "  i.quantity,", "  strftime('%Y',", "    o.order_date) AS year", *ITEMS), last=last)


def year(y, comma=True, other=True):
    return L(f"  SUM(CASE WHEN year = '{y}'", "    THEN quantity" + (" ELSE 0" if other else "") + " END)", f"    AS y{y}" + ("," if comma else ""))


def pivot(col="genre", years=(2025, 2026), total=False, tail=None):
    cols = [x for k, y in enumerate(years) for x in year(y, comma=total or k < len(years) - 1)]
    return L(*sold(col), f"SELECT {col},", *cols, *(["  SUM(quantity) AS total"] if total else []), "FROM sales", f"GROUP BY {col}" + ("" if tail else ";"), *(tail or []))


COPIES = step("monthly", L("SELECT", "  strftime('%Y-%m',", "    o.order_date) AS month,", "  strftime('%Y',", "    o.order_date) AS year,", "  SUM(i.quantity) AS copies", "FROM order_items AS i", "INNER JOIN orders AS o", "ON i.order_id = o.order_id", "GROUP BY year, month"))
OVER, PART, LAG, JD, CASE = need("OVER"), need("PARTITION"), need("LAG"), need("JULIANDAY"), need("CASE")

lessons = []
learn, lesson = builder(T4, ALT4, REM4, lessons)

# ---------- Lesson 1 ----------
lesson("running-totals", "Running Totals",
 "Make a total that grows month by month, start it again each year, and handle two orders on the same day.",
 learn("A total that grows",
   "<p>How many orders did the shop have by the end of March? You need January, February and March added together. This is a <strong>running total</strong>: each row adds its own number to the total so far.</p><!--term-->"
   "<p>You know that <code>SUM(orders) OVER ()</code> adds up every row. Put <strong>ORDER BY</strong> in the brackets, and SUM adds up only the rows from the first one to this one.</p><!--term-->",
   ["Running total", "SUM with ORDER BY"], pic=("sql3-running-total", "running"), code=L(*monthly(), "SELECT month, orders,", *over("SUM(orders)"), "FROM monthly", "ORDER BY month;"),
   after=[TRY + ": 22 months. The running total starts at 2 and ends at 60.", "The step <code>monthly</code> counts the orders in each month.", "The last running total is always the full total. The shop has 60 orders."],
   cheat=[("SUM(orders) OVER (\n  ORDER BY month)", "A running total, in order of month.")]),
 learn("Start again each year",
   "<p>The owner wants a new total for each year. Add <strong>PARTITION BY year</strong>, and the running total starts again when the year changes.</p><!--term-->",
   ["Restart the total"], pic=("sql3-restart-total", "restart"), code=L(*monthly(year=True), "SELECT month, orders,", *over("SUM(orders)", by="year"), "FROM monthly", "ORDER BY month;"),
   after=[TRY + ". The total is 28 at the end of 2025. Then it starts again at 3 in January 2026.", "PARTITION BY comes first, and then ORDER BY.", "The step needs a <code>year</code> column, so that the window can use it."],
   cheat=[("SUM(orders) OVER (\n  PARTITION BY year\n  ORDER BY month)", "A running total that starts again each year.")]),
 learn("Two orders on one day",
   "<p>COUNT can make a running total too. This query numbers the orders by date. But something odd happens in July 2025. Run it, and look at the rows for orders 14 to 17.</p>",
   code=L("SELECT order_id, order_date,", *over("COUNT(*)", "order_date"), "FROM orders;"),
   after=[TRY + ". The running total goes 14, 16, 16, 17.", "Orders 15 and 16 have the same date, 9 July 2025. SQL treats them as equal, so it adds them both at once.", "To fix it, add a tie-breaker: <code>ORDER BY order_date, order_id</code>. Then you get 14, 15, 16, 17."],
   cheat=[("ORDER BY order_date,\n  order_id", "A tie-breaker, so that each row adds only itself.")], rem=1),
 quiz("What turns a total with OVER into a running total?", ["ORDER BY inside the brackets", "ORDER BY at the end of the query", "GROUP BY inside the brackets", "DESC at the end of the query"], "ORDER BY inside OVER tells SUM to add the rows from the first one to this one. ORDER BY at the end only sorts the result."),
 quiz("Two orders have the same date, and the window has only ORDER BY order_date. What do they show?", ["The same running total", "Two different running totals", "NULL in both of the rows", "An error about the dates"], "Equal rows are added together, so they show the same number. A tie-breaker separates them."),
 predict("Predict: the first four months have 2, 2, 5 and 1 orders. What number will this query show?",
   L(*monthly(last=False), *step("totals", L("SELECT month,", *over("SUM(orders)"), "FROM monthly"), first=False), "SELECT running FROM totals", "WHERE month = '2025-04';"), ["10", "1", "9", "60"], "2 + 2 + 5 + 1 = 10. The totals are made in a step first, so WHERE does not change them."),
 fill("Complete the query for a running total of the stock, in A to Z order of title.",
   L("SELECT title, stock,", "  [[SUM(stock)]] OVER (", "    [[ORDER BY title]])", "    AS running", "FROM games;"), ["COUNT(stock)", "PARTITION BY title", "GROUP BY title"], "SUM adds up the stock, and ORDER BY makes the total grow row by row."),
 task("Spot the bug: 16 comes twice", "<p>This query should number the orders 1 to 60, but two rows show 16 and no row shows 15. Fix it.</p>",
   L("SELECT order_id, order_date,", *over("COUNT(*)", "order_date"), "FROM orders;"), "Two orders share a date. Add order_id as a tie-breaker, after order_date in the brackets.",
   [same("Shows 60 orders, with 15 and 16 on different rows", "Order the window by order_date, and then by order_id."), OVER, RUNS],
   L("SELECT order_id, order_date,", *over("COUNT(*)", "order_date, order_id"), "FROM orders;")),
 task("Your turn: a growing shop", "<p>Show each customer's <strong>first name</strong>, the date they <strong>joined</strong> and the <strong>number of customers</strong> the shop had by that date. The first customer to join shows 1.</p>",
   L("-- A growing shop"), "Use COUNT(*) OVER (ORDER BY joined). No two customers joined on the same day.",
   [same("Shows 25 customers, numbered from 1 to 25 by date", "Count the rows in a window with ORDER BY joined."), OVER, RUNS],
   L("-- A growing shop", "SELECT first_name, joined,", *over("COUNT(*)", "joined", name="customers"), "FROM customers;")),
 task("Your turn: copies sold this year", "<p>The step gives the number of copies sold in each month. Show the <strong>month</strong>, the <strong>copies</strong> and a <strong>running total</strong> of the copies that <strong>starts again each year</strong>.</p>",
   L("-- Copies sold this year", *COPIES, "SELECT month, copies", "FROM monthly;"), "Add SUM(copies) OVER (PARTITION BY year ORDER BY month) to the last SELECT.",
   [same("Shows 22 months, and January 2026 starts again at 11", "Add up the copies in a window, split it by year and order it by month."), PART, RUNS],
   L("-- Copies sold this year", *COPIES, "SELECT month, copies,", *over("SUM(copies)", by="year"), "FROM monthly;")))

# ---------- Lesson 2 ----------
lesson("this-month-and-last-month", "This Month and Last Month",
 "Use LAG and LEAD to look at the row before or after, find the change, and watch out for a missing month.",
 learn("Look back one row",
   "<p>Was March better than February? To find out, you need two months on one row. <strong>LAG()</strong> gets a value from the row before.</p><!--term--><p>ORDER BY in OVER decides which row is \"before\". Here it is the month before.</p>",
   ["LAG()"], code=L(*monthly(), "SELECT month, orders,", *over("LAG(orders)", name="last_month"), "FROM monthly;"),
   after=[TRY + ". In March 2025, orders is 5 and last_month is 2.", "January 2025 is the first row. There is nothing before it, so LAG gives NULL.", "Put the column you want in the brackets of LAG."],
   cheat=[("LAG(orders) OVER (\n  ORDER BY month)", "The value from the row before.")]),
 learn("Find the change",
   "<p>Subtract the old value from the new one. This is the <strong>change</strong>.</p><!--term--><p>A number above 0 means the shop had more orders than before. A minus sign means it had fewer.</p>",
   ["Change"], code=L(*monthly(), "SELECT month, orders,", *change(), "FROM monthly;"),
   after=[TRY + ". In March 2025 the difference is 3. In April it is -4.", "New minus old is the right way round. Old minus new gives the wrong sign.", "A number minus NULL is NULL, so the first row has no change."],
   cheat=[("orders - LAG(orders)\n  OVER (ORDER BY month)", "The change since the row before.")]),
 learn("Look forward one row",
   "<p><strong>LEAD()</strong> does the opposite. It gets a value from the row after.</p><!--term-->",
   ["LEAD()"], pic=("sql3-lag-lead", "lag"), code=L(*monthly(), "SELECT month, orders,", *over("LAG(orders)", name="last_month", comma=True), *over("LEAD(orders)", name="next_month"), "FROM monthly;"),
   after=[TRY + ", and read across the row for March 2025: 5, 2 and 1.", "The last row, November 2026, has nothing after it, so LEAD gives NULL."],
   cheat=[("LEAD(orders) OVER (\n  ORDER BY month)", "The value from the row after.")]),
 learn("The missing month",
   "<p>LAG goes back one <strong>row</strong>. It does not know what a month is. The shop had no orders in December 2025, so that month has no row. What does January 2026 compare with?</p><p>This query uses LAG on the month, so you can see which row it finds.</p>",
   pic=("sql3-missing-month", "missing"), code=L(*monthly(), "SELECT month,", *over("LAG(month)", name="row_before"), "FROM monthly;"),
   after=[TRY + ". The row before 2026-01 is 2025-11, not 2025-12.", "So the change in January would be 3 - 1 = 2. But the real change from December is 3 - 0 = 3.", "The calendar step from Section 1 fixes this, because it gives every month a row."]),
 learn("The same month last year",
   "<p>LAG can go back more than one row. The second number in the brackets is the <strong>offset</strong>. With one row for every month, 12 rows back is the same month last year.</p><!--term--><p>The calendar step is at the top of this query, so December 2025 has a row with 0 orders.</p>",
   ["Offset"], code=L(*FULL, "SELECT month, orders,", *over("LAG(orders, 12)", name="year_ago"), "FROM monthly;"),
   after=[TRY + ": 23 months now, and December 2025 shows 0.", "January 2026 has 3 orders, and January 2025 had 2.", "The first 12 rows show NULL, because there is no month 12 rows before them.", "LAG and LEAD work in the same way in MySQL (version 8 or later) and SQL Server."],
   cheat=[("LAG(orders, 12) OVER (\n  ORDER BY month)", "The value from 12 rows before.")], rem=2),
 quiz("Why does LAG give NULL on the first row?", ["There is no row before it", "Its own value is always 0", "The window has no PARTITION BY", "The first row is a heading"], "LAG looks one row back. The first row has nothing behind it."),
 quiz("A list has one row for each week. How do you get the value from 4 weeks before?", ["LAG(sales, 4)", "LEAD(sales, 4)", "LAG(sales) * 4", "LAG(4, sales)"], "The offset is the second value in the brackets, and LAG looks back."),
 predict("Predict: October 2025 has 2 orders, November has 1 and January 2026 has 3. December has no row. What will this query show?",
   L(*monthly(last=False), *step("compared", L("SELECT month,", *over("LAG(orders)", name="old"), "FROM monthly"), first=False), "SELECT old FROM compared", "WHERE month = '2026-01';"), ["1", "0", "2", "NULL"], "LAG goes back one row, and that row is November, with 1 order."),
 fill("Complete the query to show each game's price beside the price of the next game in the list. The list goes from cheap to dear.",
   L("SELECT title, price,", "  [[LEAD(price)]] OVER (", "    [[ORDER BY price, title]])", "    AS next_price", "FROM games;"), ["LAG(price)", "PARTITION BY price", "GROUP BY title"], "The prices go up, so the next price is on the row after. That is the job of LEAD."),
 task("Spot the bug: the wrong sign", "<p>March 2025 had 3 <strong>more</strong> orders than February, but this query shows -3. Fix it.</p>",
   L(*monthly(), "SELECT month,", "  LAG(orders)", "    OVER (ORDER BY month)", "    - orders AS difference", "FROM monthly;"), "The change is new minus old. Start with orders, and take LAG(orders) away from it.",
   [same("Shows 22 months, and March 2025 is 3", "Subtract the LAG value from orders, not the other way round."), LAG, RUNS],
   L(*monthly(), "SELECT month,", *change(), "FROM monthly;")),
 task("Your turn: what came out next?", "<p>For every game, show the <strong>title</strong>, its <strong>release_date</strong> and the <strong>title of the next game</strong> to come out. Two games came out on the same day, so use <strong>title</strong> as the tie-breaker.</p>",
   L("-- What came out next?"), "Use LEAD(title) OVER (ORDER BY release_date, title).",
   [same("Shows 40 games, each with the next title", "Get the title from the row after, in order of release_date and then title."), need("LEAD"), RUNS],
   L("-- What came out next?", "SELECT title, release_date,", *over("LEAD(title)", "release_date, title", name="next_game"), "FROM games;")),
 task("Your turn: better than last year?", "<p>The calendar and the counts are ready. Show the <strong>month</strong>, the <strong>orders</strong> and the <strong>change</strong> since the <strong>same month last year</strong>.</p>",
   L("-- Better than last year?", *FULL, "SELECT month, orders", "FROM monthly;"), "Go back 12 rows: orders - LAG(orders, 12) OVER (ORDER BY month).",
   [same("Shows 23 months, and January 2026 is 1", "Subtract the value from 12 rows before."), LAG, RUNS],
   L("-- Better than last year?", *FULL, "SELECT month, orders,", *change(offset=12), "FROM monthly;")))

# ---------- Lesson 3 ----------
lesson("days-between-orders", "Days Between Orders",
 "Turn dates into day numbers, and find out how long each customer waits before they order again.",
 learn("Subtract two dates",
   "<p>How many days are there from 10 February to 3 June? The dates are stored as text, so SQLite cannot simply subtract them.</p>"
   "<p><strong>JULIANDAY()</strong> turns a date into a day number. Each day is 1 more than the day before.</p><!--term--><p>Subtract the two numbers to get the <strong>days between</strong> the dates. Put the later date first.</p><!--term-->",
   ["JULIANDAY()", "Days between"], code=L("SELECT", "  JULIANDAY('2025-06-03')", "  - JULIANDAY('2025-02-10')", "    AS days,", "  '2025-06-03'", "  - '2025-02-10' AS wrong;"),
   after=[TRY + ". The first answer is 113 days, which is right.", "The second answer is 0. SQLite reads only the year from the start of each text, so it works out 2025 - 2025.", "Wrong answers like this are dangerous, because there is no error."],
   cheat=[("JULIANDAY(new_date)\n  - JULIANDAY(old_date)", "The number of days between two dates.")]),
 learn("How long did they wait?",
   "<p>Now use LAG on the order date. PARTITION BY <code>customer_id</code> means that each customer is compared only with their own orders.</p><p>The step <code>visits</code> puts the two dates side by side, and the main query subtracts them.</p>",
   pic=("sql3-days-between", "days"), code=L(*visits(), "SELECT customer_id,", "  order_date,", *GAP, "FROM visits", "ORDER BY customer_id,", "  order_date;"),
   after=[TRY + ". Customer 1 waited 113 days, then 139, then 293.", "The first order of each customer shows NULL, because there is no order before it.", "Without PARTITION BY, customer 2's first order would be compared with customer 1's last one."],
   cheat=[("LAG(order_date) OVER (\n  PARTITION BY customer_id\n  ORDER BY order_date)", "The date of the same customer's order before.")]),
 learn("The average wait",
   "<p>AVG leaves out NULL, so the first orders do not spoil the answer. How long does a customer wait, on average?</p>",
   code=L(*visits(), "SELECT", "  COUNT(last_date) AS waits,", "  ROUND(AVG(", "    JULIANDAY(order_date)", "    - JULIANDAY(last_date)", "    ), 1) AS average", "FROM visits;"),
   after=[TRY + ": 36 waits, with an average of 202.8 days.", "There are 60 orders and 24 customers who have ordered. So 24 orders are first orders, and 60 - 24 = 36.", "<code>COUNT(last_date)</code> leaves out NULL too."], rem=3),
 learn("If you use MySQL or SQL Server",
   "<p>JULIANDAY belongs to SQLite. The other databases use <code>DATEDIFF</code>, and the dates go in a different order:</p>"
   "<ul><li><strong>MySQL:</strong> <code>DATEDIFF(new_date, old_date)</code>. The later date comes first.</li>"
   "<li><strong>SQL Server:</strong> <code>DATEDIFF(day, old_date, new_date)</code>. Say which unit you want, such as day. The earlier date comes first.</li></ul>"
   "<p>If your answers have a minus sign, the dates are the wrong way round.</p>"),
 quiz("What does '2026-08-09' - '2025-10-20' give in SQLite?", ["1, because it subtracts only the years", "293, because it counts all of the days", "10, because it counts only the months", "An error, because the dates are text"], "SQLite reads the number at the start of each text, so it works out 2026 - 2025. Use JULIANDAY to get 293."),
 quiz("Why does the window need PARTITION BY customer_id?", ["So each order is compared with the same customer's orders", "So each customer is shown on only one row of the result", "So the orders are sorted from the newest to the oldest", "So the customers with only one order are left out"], "Each customer is a group of their own, so LAG never looks at another customer's order."),
 predict("Predict: 24 customers have made 60 orders. How many rows have NULL in last_date?",
   L(*visits(), "SELECT COUNT(*) FROM visits", "WHERE last_date IS NULL;"), ["24", "36", "1", "0"], "Each customer has one first order, and it has no date before it."),
 fill("Complete the query to show how many days ago each game came out, counting back from 30 November 2026.",
   L("SELECT title,", "  [[JULIANDAY('2026-11-30')]]", "  - JULIANDAY(", "    [[release_date]]) AS days", "FROM games;"), ["'2026-11-30'", "'release_date'", "DATE('2026-11-30')"], "Both dates must be day numbers. The later date comes first."),
 task("Spot the bug: 0 days", "<p>This query should show the days between each order and the same customer's order before. Most of the answers are 0 or 1. Fix it.</p>",
   L(*visits(), "SELECT customer_id,", "  order_date,", "  order_date - last_date", "    AS days", "FROM visits;"), "The dates are text. Put JULIANDAY( ) around each one before you subtract.",
   [same("Shows 60 orders with the right number of days", "Subtract JULIANDAY(last_date) from JULIANDAY(order_date)."), JD, RUNS],
   L(*visits(), "SELECT customer_id,", "  order_date,", *GAP, "FROM visits;")),
 task("Your turn: new customers", "<p>How many days went by between one new customer and the next? Show the <strong>first name</strong>, the date they <strong>joined</strong> and the number of <strong>days</strong> since the customer before them joined.</p>",
   L("-- New customers"), "Make a step with first_name, joined and LAG(joined) OVER (ORDER BY joined) AS last_date. Then subtract the two JULIANDAY numbers. There is no PARTITION BY here.",
   [same("Shows 25 customers, and Mia is 2", "Compare each joined date with the one before it, in order of joined."), LAG, JD, RUNS],
   L("-- New customers", *step("joins", L("SELECT first_name, joined,", *over("LAG(joined)", "joined", name="last_date"), "FROM customers")), "SELECT first_name, joined,", "  JULIANDAY(joined)", "    - JULIANDAY(last_date)", "    AS days", "FROM joins;")),
 task("Your turn: back so soon", "<p>Which customers came back within <strong>60 days</strong>? Show the <strong>customer_id</strong>, the <strong>order_date</strong> and the number of <strong>days</strong> since their order before. Keep only waits of 60 days or fewer.</p><ul><li>The step is ready for you.</li></ul>",
   L("-- Back so soon", *visits(), "SELECT customer_id,", "  order_date", "FROM visits;"), "Add the days to SELECT. Then use WHERE JULIANDAY(order_date) - JULIANDAY(last_date) <= 60.",
   [same("Shows 4 orders", "Keep the rows where the days between the two dates are 60 or fewer."), JD, RUNS],
   L("-- Back so soon", *visits(), "SELECT customer_id,", "  order_date,", *GAP, "FROM visits", "WHERE JULIANDAY(order_date)", "  - JULIANDAY(last_date)", "  <= 60;")))

# ---------- Lesson 4 ----------
lesson("moving-averages", "Moving Averages",
 "Smooth out a list that jumps up and down, so that you can see where it is really going.",
 learn("Smooth the jumps",
   "<p>The shop had 5 orders in March 2025, 1 in April, 1 in May and 3 in June. Is it doing well or badly? One month alone cannot tell you.</p>"
   "<p>A <strong>moving average</strong> takes this month and a few months before it, and finds their average. Then it moves down one row and does it again.</p><!--term-->"
   "<p>The rows it uses are called the <strong>frame</strong>. The words <code>ROWS BETWEEN ... AND ...</code> choose the frame.</p><!--term-->",
   ["Moving average", "Frame"], pic=("sql3-moving-average", "moving"), code=L(*monthly(), "SELECT month, orders,", *over("AVG(orders)", name="average", frame=2, places=1), "FROM monthly;"),
   after=[TRY + ". March 2025 shows 3.0, because (2 + 2 + 5) / 3 = 3.", "The orders jump between 1 and 6, but the average changes more slowly.", "The frame goes inside the brackets of OVER, after ORDER BY."],
   cheat=[("AVG(orders) OVER (\n  ORDER BY month\n  ROWS BETWEEN 2 PRECEDING\n  AND CURRENT ROW)", "The average of this row and the 2 rows before it.")]),
 learn("How many rows?",
   "<p>Preceding means \"before\". So <strong>2 PRECEDING</strong> starts two rows before this one, and CURRENT ROW is where the frame ends. That is 2 + 1 = 3 rows.</p><!--term--><p>This query counts the rows in each frame.</p>",
   ["2 PRECEDING"], code=L(*monthly(), "SELECT month, orders,", *over("COUNT(*)", name="rows_used", frame=2), "FROM monthly;"),
   after=[TRY + ". The first row uses 1 row, the second uses 2, and all the others use 3.", "So the first two averages are not true 3-month averages. Do not trust them too much.", "ROWS counts rows, not months. December 2025 has no row, so January 2026 uses October, November and January. A calendar step fixes this."],
   cheat=[("ROWS BETWEEN 2 PRECEDING\n  AND CURRENT ROW", "A frame of 3 rows: two before, and this one.")]),
 learn("A bigger frame",
   "<p>More rows make a smoother line, but it is slower to show a real change. Change the frame to 5 PRECEDING, and each average uses 6 months.</p>",
   code=L(*monthly(), "SELECT month, orders,", *over("AVG(orders)", name="three", frame=2, places=1, comma=True), *over("AVG(orders)", name="six", frame=5, places=1), "FROM monthly;"),
   after=[TRY + ", and compare the columns <code>three</code> and <code>six</code>.", "Shops often use 7 days, because a week has busy days and quiet days. That is <code>6 PRECEDING</code>.", "The same words work with SUM. Then you get the total of the last few rows.", "They also work in MySQL (version 8 or later) and SQL Server."], rem=4),
 quiz("Each row is one day. Which frame gives a 7-day moving average?", ["ROWS BETWEEN 6 PRECEDING AND CURRENT ROW", "ROWS BETWEEN 7 PRECEDING AND CURRENT ROW", "ROWS BETWEEN 1 PRECEDING AND CURRENT ROW", "ROWS BETWEEN CURRENT ROW AND 7 PRECEDING"], "Six rows before and this row make 7 rows."),
 quiz("Why do people use a moving average?", ["To see the trend when the numbers jump up and down", "To find the one month with the most orders", "To take the quiet months out of the result", "To make the query run in less time"], "Each average mixes a few months, so one odd month does not hide the trend."),
 predict("Predict: January to April 2025 have 2, 2, 5 and 1 orders. What will this query show for April?",
   L(*monthly(last=False), *step("smooth", L("SELECT month,", *over("AVG(orders)", name="average", frame=2, places=1), "FROM monthly"), first=False), "SELECT average FROM smooth", "WHERE month = '2025-04';"), ["2.7", "2.5", "3.0", "1.0"], "The frame is February, March and April: (2 + 5 + 1) / 3 = 2.67, and ROUND makes it 2.7."),
 fill("Complete the query for a 4-month moving average.",
   L(*monthly(), "SELECT month,", "  AVG(orders) OVER (", "    [[ORDER BY month]]", "    ROWS BETWEEN", "    [[3 PRECEDING]]", "    AND CURRENT ROW)", "FROM monthly;"), ["4 PRECEDING", "GROUP BY month", "3 ROWS"], "Three rows before and this one make 4 rows. The window needs an order, or \"before\" means nothing."),
 task("Spot the bug: one month too many", "<p>This should be a <strong>3-month</strong> moving average, but it uses 4 months. Fix it.</p>",
   L(*monthly(), "SELECT month,", *over("AVG(orders)", name="average", frame=3, places=1), "FROM monthly;"), "The current row counts as one of the three. So how many rows before it do you need?",
   [same("Shows 22 months, and April 2025 is 2.7", "Use 2 rows before the current row."), OVER, RUNS],
   L(*monthly(), "SELECT month,", *over("AVG(orders)", name="average", frame=2, places=1), "FROM monthly;")),
 task("Your turn: smooth sales", "<p>The step gives the copies sold in each month. Show the <strong>month</strong>, the <strong>copies</strong> and the <strong>3-month moving average</strong> of the copies, rounded to <strong>1</strong> decimal place.</p>",
   L("-- Smooth sales", *COPIES, "SELECT month, copies", "FROM monthly;"), "Add ROUND(AVG(copies) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1).",
   [same("Shows 22 months, and March 2025 is 13.0", "Average the copies over this row and the 2 rows before it, rounded to 1 decimal place."), need("AVG"), OVER, RUNS],
   L("-- Smooth sales", *COPIES, "SELECT month, copies,", *over("AVG(copies)", name="average", frame=2, places=1), "FROM monthly;")),
 task("Your turn: the last 6 months", "<p>The owner wants to know how many orders came in during the <strong>last 6 months</strong>, for every month in the list. Show the <strong>month</strong> and the <strong>total</strong> of this month and the 5 months before it.</p><ul><li>The calendar step is ready, so December 2025 has a row with 0.</li></ul>",
   L("-- The last 6 months", *FULL, "SELECT month, orders", "FROM monthly;"), "It is a total, so use SUM(orders) in place of AVG. Six rows means 5 PRECEDING.",
   [same("Shows 23 months, and June 2025 is 14", "Add up this row and the 5 rows before it."), need("SUM"), OVER, RUNS],
   L("-- The last 6 months", *FULL, "SELECT month,", *over("SUM(orders)", name="total", frame=5), "FROM monthly;")))

# ---------- Lesson 5 ----------
lesson("pivot-tables", "Pivot Tables",
 "Turn a long list into a table with genres down the side and years across the top.",
 learn("Years across the top",
   "<p>GROUP BY genre and year gives a long list, with two rows for each genre. It is hard to compare the years. A <strong>pivot table</strong> puts the years side by side.</p><!--term-->"
   "<p>Each year needs its own column. Put a <strong>CASE inside SUM</strong>. For the 2025 column, it adds the quantity when the year is 2025, and adds 0 when it is not.</p><!--term-->",
   ["Pivot table", "CASE inside SUM"], pic=("sql3-pivot", "pivot"), code=pivot(),
   after=[TRY + ": 7 rows, one for each genre, and one column for each year.", "Racing sold 29 copies in 2025 and 22 in 2026. Sport went up from 13 to 21.", "The columns are called y2025 and y2026, because a name cannot start with a number."],
   cheat=[("SUM(CASE WHEN year = '2025'\n  THEN quantity ELSE 0 END)\n  AS y2025", "One column of a pivot table.")]),
 learn("Why ELSE 0?",
   "<p>The shop sold no Music games in 2025. This query has no ELSE, so CASE gives NULL when the test is false. If every value is NULL, then SUM gives NULL too.</p><p>With <strong>ELSE 0</strong>, the table shows 0, and that is easier to read.</p><!--term-->",
   ["ELSE 0"], code=L(*sold(), "SELECT genre,", *year(2025, comma=False, other=False), "FROM sales", "GROUP BY genre;"),
   after=[TRY + ". Music shows NULL.", "Put <code>ELSE 0</code> before END, and run it again. Music shows 0.", "The other genres do not change."],
   cheat=[("ELSE 0 END", "Add 0 when the test is false.")]),
 learn("Add a total",
   "<p>A column with no CASE adds up everything. Put it at the end to check your work: the years should add up to the total.</p>",
   code=pivot(total=True, tail=L("ORDER BY total DESC,", "  genre;")),
   after=[TRY + ". Platform: 17 + 34 = 51.", "If the numbers do not add up, a year is missing. In 2027 this table will need a new column, because SQL does not add one for you."]),
 learn("If you use MySQL or SQL Server",
   "<p>SUM with CASE works in all three databases, so it is the best way to learn first. Look out for these points:</p>"
   "<ul><li><strong>SQL Server</strong> also has a special word, <code>PIVOT</code>, that does the same job. You still have to list the columns yourself.</li>"
   "<li><strong>MySQL and SQLite</strong> do not have PIVOT, so use CASE.</li>"
   "<li><strong>To get the year:</strong> <code>strftime</code> belongs to SQLite. Use <code>YEAR(order_date)</code> in MySQL and SQL Server.</li></ul>", rem=5),
 quiz("What does GROUP BY genre do in a pivot table?", ["It makes one row for each genre", "It makes one column for each genre", "It makes one column for each year", "It sorts the genres from A to Z"], "GROUP BY makes the rows. Each SUM with a CASE makes one column."),
 quiz("You add sales from a new year, 2027, to the database. What happens to the pivot table?", ["Nothing, until you write a new column for 2027", "A new column for 2027 appears by itself", "The column for 2026 changes to show 2027", "The query stops with an error about 2027"], "You choose the columns when you write the query, so you must add the new one yourself."),
 predict("Predict: no Music games were sold in 2025. What will this query show?",
   L(*sold(), "SELECT SUM(CASE", "  WHEN year = '2025'", "  THEN quantity END)", "FROM sales", "WHERE genre = 'Music';"), ["NULL", "0", "1", "An empty table"], "There is no ELSE, so CASE gives NULL, and the sum of only NULL values is NULL. ELSE 0 would give 0."),
 fill("Complete the query to count the PC games and the Phone games in each genre.",
   L("SELECT genre,", "  SUM([[CASE WHEN]]", "    platform = 'PC'", "    THEN 1 [[ELSE 0]] END) AS pc,", "  SUM(CASE WHEN", "    platform = 'Phone'", "    THEN 1 ELSE 0 END)", "    AS phone", "FROM games", "[[GROUP BY genre]];"), ["ORDER BY genre", "ELSE 1", "WHERE"], "To count rows, add 1 for each match and 0 for the others."),
 task("Spot the bug: two equal columns", "<p>The two year columns show the same numbers. Fix the query.</p>",
   L(*sold(), "SELECT genre,", *year(2025), *year(2025, comma=False)[:-1], "    AS y2026", "FROM sales", "GROUP BY genre;"), "Look at the test in the second CASE. Which year does it look for?",
   [same("Shows 7 genres with the right numbers for each year", "The second CASE must test for 2026."), CASE, RUNS], pivot()),
 task("Your turn: platforms and years", "<p>The step gives the platform, the quantity and the year of each sale. Show one row for each <strong>platform</strong>, with the copies sold in <strong>2025</strong> and in <strong>2026</strong>.</p>",
   L("-- Platforms and years", *sold("platform"), "SELECT * FROM sales;"), "Change the last part. SELECT platform, then one SUM(CASE ...) for each year, FROM sales GROUP BY platform.",
   [same("Shows 4 platforms, with a column for each year", "Group by platform, and use one CASE for 2025 and one for 2026."), need("CASE", 2), RUNS],
   L("-- Platforms and years", *pivot("platform"))),
 task("Your turn: dear or cheap", "<p>For each <strong>genre</strong>, count the games that cost <strong>30 or more</strong>, and the games that cost <strong>less than 30</strong>. Show the genre and the two counts, in that order.</p>",
   L("-- Dear or cheap"), "Use the games table. SUM(CASE WHEN price >= 30 THEN 1 ELSE 0 END), and then the same with price < 30.",
   [same("Shows 7 genres with two counts each", "Add 1 for each game that passes the test, and 0 for the others."), need("CASE", 2), RUNS],
   L("-- Dear or cheap", "SELECT genre,", "  SUM(CASE WHEN price >= 30", "    THEN 1 ELSE 0 END)", "    AS dear,", "  SUM(CASE WHEN price < 30", "    THEN 1 ELSE 0 END)", "    AS cheap", "FROM games", "GROUP BY genre;")))

# ---------- Lesson 6 ----------
P = "Shop Trends {} of 6: {}"


def money(last=True):
    """The step monthly in the big shop: the money taken in each month"""
    return step("monthly", L("SELECT", "  strftime('%Y-%m',", "    o.order_date) AS month,", "  SUM(g.price * i.quantity)", "    AS money", *ITEMS, "GROUP BY month"), last=last)


ROAD = L(*money(last=False), *step("totals", L("SELECT month,", *over("SUM(money)"), "FROM monthly"), first=False), "SELECT month,", "  ROUND(running, 2)", "FROM totals", "WHERE running >= 5000000", "ORDER BY month", "LIMIT 1;")
FALLS = L(*money(last=False), *step("changes", L("SELECT month,", *change("money"), "FROM monthly"), first=False), "SELECT month,", "  ROUND(difference, 2)", "FROM changes", "WHERE difference IS NOT NULL", "ORDER BY difference", "LIMIT 5;")
AGO = L(*money(last=False), *step("compared", L("SELECT month, money,", *over("LAG(money, 12)", name="old"), "FROM monthly"), first=False), "SELECT month,", "  ROUND((money - old)", "    * 100.0 / old, 1)", "    AS growth", "FROM compared", "WHERE old IS NOT NULL;")
WAITS = L(*visits(", order_id"), "SELECT customer_id,", *GAP, "FROM visits", "ORDER BY days DESC,", "  customer_id", "LIMIT 5;")
SMOOTH = L(*money(), "SELECT month,", "  ROUND(money, 2) AS money,", *over("AVG(money)", name="average", frame=2, places=2), "FROM monthly;")
lesson("section-4-quiz-and-project", "Section 4 Quiz and Project: Shop Trends",
 "Check what you know about change over time, then find six trends in the big shop's sales.",
 learn("Which tool do you need?",
   "<p>You have five new ways to look at time. Look at the picture, then try the quiz and the project.</p><p>The project uses the big shop, with 100,000 orders from January 2023 to November 2026. Every month has orders, so you do not need a calendar step.</p>", pic=("sql3-time-tools", "tools"), rem=6),
 quiz("You want to know how much money the shop has taken so far, at the end of each month. What do you need?", ["SUM with ORDER BY in OVER", "SUM with PARTITION BY month", "LAG with an offset of 12", "AVG with a frame of 3 rows"], "\"So far\" means a running total."),
 quiz("A chart of daily visitors jumps up and down so much that you cannot see the trend. What helps?", ["A moving average", "A running total", "A pivot table", "LEAD with an offset of 1"], "An average of the last few days makes a smoother line."),
 quiz("The list has no row for August, because the shop was closed. What does LAG give for September?", ["The value for July", "The value for August", "The number 0", "NULL"], "LAG goes back one row, and that row is July. A calendar step would give August a row with 0."),
 predict("Predict: the big shop has 47 months of sales. How many rows have NULL in old?",
   L(*money(last=False), *step("compared", L("SELECT month,", *over("LAG(money, 12)", name="old"), "FROM monthly"), first=False), "SELECT COUNT(*) FROM compared", "WHERE old IS NULL;"), ["12", "1", "35", "47"], "The first 12 months have no month 12 rows before them. The other 35 do."),
 fill("Complete the query to find the days between each order and the same customer's order before.",
   L("SELECT customer_id,", "  JULIANDAY(order_date) -", "  JULIANDAY(", "    [[LAG(order_date)]] OVER (", "    [[PARTITION BY customer_id]]", "    ORDER BY order_date,", "      order_id))", "FROM orders", "LIMIT 20;"), ["LEAD(order_date)", "GROUP BY customer_id", "SUM(order_date)"], "LAG gets the date before, and PARTITION BY keeps to one customer."),
 task(P.format(1, "the road to 5 million"), "<p>Your project is to find six trends. The step that adds up the money is ready for you.</p><p>In which month did the shop's <strong>running total</strong> first reach <strong>5,000,000</strong>? Show one row, with the <strong>month</strong> and the running total, rounded to <strong>2</strong> decimal places.</p>",
   L("-- Trend 1: 5 million", *money(), "SELECT * FROM monthly;"), "Add a step called totals with SUM(money) OVER (ORDER BY month) AS running. Then keep the rows WHERE running >= 5000000, sort by month and use LIMIT 1.",
   [same("Shows May 2025", "Make the running total in a step. Then keep the first month that reaches 5000000."), OVER, RUNS], L("-- Trend 1: 5 million", *ROAD), project=True),
 task(P.format(2, "the biggest falls"), "<p>Which <strong>5 months</strong> fell the most from the month before? Show the <strong>month</strong> and the <strong>change</strong> in money, rounded to <strong>2</strong> decimal places. Put the biggest fall first.</p><ul><li>When you have the answer, look at the months. Four of them are the same month of the year. It is the shortest month!</li></ul>",
   L("-- Trend 2: biggest falls", *money(), "SELECT * FROM monthly;"), "Make a step with money - LAG(money) OVER (ORDER BY month) AS difference. Leave out NULL with WHERE difference IS NOT NULL. A fall is a minus number, so sort by difference with no DESC.",
   [same("Shows 5 months, and February 2026 is first", "Find each change in a step, leave out NULL, and put the smallest number first.", order=True), LAG, RUNS], L("-- Trend 2: biggest falls", *FALLS), project=True),
 task(P.format(3, "a year ago"), "<p>February is always short, so it is fairer to compare it with last February. For each month, show the <strong>month</strong> and the change since the <strong>same month last year</strong>, as a <strong>percentage</strong> rounded to <strong>1</strong> decimal place. Leave out the first 12 months.</p><ul><li>Percentage change = (new - old) * 100.0 / old</li></ul>",
   L("-- Trend 3: a year ago", *money(), "SELECT * FROM monthly;"), "Make a step with month, money and LAG(money, 12) OVER (ORDER BY month) AS old. Then use ROUND((money - old) * 100.0 / old, 1), and WHERE old IS NOT NULL.",
   [same("Shows 35 months, from January 2024", "Compare each month with the one 12 rows before, as a percentage of the old value."), LAG, RUNS], L("-- Trend 3: a year ago", *AGO), project=True),
 task(P.format(4, "the longest waits"), "<p>Which customers came back after a very long time? Find the <strong>5 longest waits</strong> between two orders by the same customer. Show the <strong>customer_id</strong> and the number of <strong>days</strong>, with the longest first. If two waits are equal, put the smaller customer_id first.</p><ul><li>Some customers ordered twice in one day, so use order_id as the tie-breaker in the window.</li></ul>",
   L("-- Trend 4: longest waits"), "In a step, use LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS last_date. Then subtract the JULIANDAY numbers, and use ORDER BY days DESC, customer_id LIMIT 5.",
   [same("Shows 5 waits, and the longest is 1,386 days", "Find the days between each customer's orders, and keep the 5 biggest.", order=True), LAG, PART, JD, RUNS], L("-- Trend 4: longest waits", *WAITS), project=True),
 task(P.format(5, "the smooth line"), "<p>Is the shop growing? Show the <strong>month</strong>, the <strong>money</strong> and the <strong>3-month moving average</strong> of the money. Round both numbers to <strong>2</strong> decimal places.</p>",
   L("-- Trend 5: the smooth line", *money(), "SELECT * FROM monthly;"), "Use ROUND(AVG(money) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2).",
   [same("Shows 47 months with the right averages", "Average the money over this month and the 2 months before it."), need("AVG"), OVER, RUNS], L("-- Trend 5: the smooth line", *SMOOTH), project=True),
 task(P.format(6, "genres by year"), "<p>Make the last table for the owner: one row for each <strong>genre</strong>, with the copies sold in <strong>2023</strong>, <strong>2024</strong>, <strong>2025</strong> and <strong>2026</strong>.</p><ul><li>The numbers for 2026 are lower. The data stops at 30 November 2026, so that year has only 11 months.</li><li>Well done: that is the last trend!</li></ul>",
   L("-- Trend 6: genres by year", *sold(), "SELECT * FROM sales", "LIMIT 10;"), "SELECT genre, then four SUM(CASE WHEN year = '...' THEN quantity ELSE 0 END) columns, FROM sales GROUP BY genre. Take out the LIMIT line.",
   [same("Shows 7 genres, with a column for each of the 4 years", "Use one CASE for each year, and group by genre."), need("CASE", 4), RUNS], L("-- Trend 6: genres by year", *pivot(years=(2023, 2024, 2025, 2026))), project=True), db=LARGE)

# Numbers the text states, checked by --test: (database, query, value)
_one = lambda code: " ".join(code).rstrip(";")   # noqa: E731
_in = lambda col, code, where: f"SELECT {col} FROM ({_one(code)}) WHERE {where}"   # noqa: E731
_run = L(*monthly(year=True), "SELECT month, orders,", *over("SUM(orders)", by="year"), "FROM monthly")
FACTS = [(SMALL, q, n) for q, n in [
    ("SELECT COUNT(*) FROM orders", 60), ("SELECT COUNT(DISTINCT customer_id) FROM orders", 24), ("SELECT GROUP_CONCAT(order_id) FROM orders WHERE order_date = '2025-07-09'", "15,16"), ("SELECT COUNT(*) FROM (SELECT 1 FROM orders GROUP BY order_date HAVING COUNT(*) > 1)", 1),
    ("SELECT COUNT(DISTINCT joined) FROM customers", 25), ("SELECT COUNT(DISTINCT strftime('%Y-%m', order_date)) FROM orders", 22), ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2025-12%'", 0),
    (_in("running", _run, "month = '2025-10'"), 27), (_in("running", _run, "month = '2025-11'"), 28), (_in("running", _run, "month = '2026-01'"), 3), (_in("running", _run, "month = '2026-02'"), 5),
    ("SELECT JULIANDAY('2025-06-03') - JULIANDAY('2025-02-10')", 113), ("SELECT '2025-06-03' - '2025-02-10'", 0), ("SELECT '2026-08-09' - '2025-10-20'", 1), ("SELECT JULIANDAY('2026-08-09') - JULIANDAY('2025-10-20')", 293),
    ("SELECT GROUP_CONCAT(order_date) FROM orders WHERE customer_id = 1", "2025-02-10,2025-06-03,2025-10-20,2026-08-09"), ("SELECT COUNT(*) FROM games WHERE genre = 'Music'", 1), ("SELECT COUNT(*) - COUNT(DISTINCT release_date) FROM games", 1),
    ("SELECT MAX(n) FROM (SELECT COUNT(*) AS n FROM orders GROUP BY strftime('%Y-%m', order_date))", 6),
    (_in("y2025 || ',' || y2026", pivot(), "genre = 'Racing'"), "29,22"), (_in("y2025 || ',' || y2026", pivot(), "genre = 'Sport'"), "13,21"), (_in("y2025 || ',' || y2026 || ',' || total", pivot(total=True), "genre = 'Platform'"), "17,34,51")]] + [(LARGE, q, n) for q, n in [
        ("SELECT COUNT(DISTINCT strftime('%Y-%m', order_date)) FROM orders", 47), ("SELECT MIN(order_date) FROM orders", "2023-01-01"), ("SELECT MAX(order_date) FROM orders", "2026-11-30"), ("SELECT COUNT(*) FROM orders", 100000),
        (_in("month", ROAD, "1"), "2025-05"), (_in("GROUP_CONCAT(month)", FALLS, "1"), "2026-02,2023-02,2025-09,2025-02,2024-02"), (_in("MAX(days)", WAITS, "1"), 1386), (_in("COUNT(*)", AGO, "1"), 35)]]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, SMALL) else 0)
    save(lessons, 4)
