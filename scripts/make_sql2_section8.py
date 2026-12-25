"""Builds content/sql-course-2/section-8.json (SQL Intermediate, Section 8 Final Project: Shop Detective 2). Run: python3 scripts/make_sql2_section8.py
Same pattern as make_sql2_section7.py. Lessons 1 to 3 use "shop-large" (read only), lesson 4 uses "shop-small-fk", lesson 5 is the final quiz
with the certificate (as in make_sql_section9.py).
Diagrams: scripts/make_sql2_diagrams.py (section_8). Notes: scripts/make_sql2_notes8.py reuses T8, ALT8, REM8 and the code below.
"err" on an example or a predict quiz is the error it should stop with (tested, then left out of the JSON).
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql2_section5 as s5   # noqa: E402
import make_sql_section3 as s3   # noqa: E402
from make_sql2_section5 import L, MAX, SC2, RUNS, same, peek, img, need, run, drop, refuses   # noqa: E402
from make_sql2_section6 import quiz, predict, fill, task, key2, has, pkey   # noqa: E402

LARGE, SMALL = "shop-large", "shop-small-fk"

ALT8 = {
    "plan": "A plan for a big question: how many copies are in an average order? One row of order_items is one order line. Step 1 is a step query that adds up the copies, so one row is one order: order 1 has 3 copies, order 2 has 1 and order 3 has 1. Step 2 uses that result to find the average, so one row is the whole shop.",
    "cross": "A cross-check. Way 1: a LEFT JOIN with IS NULL finds 35 empty orders. Way 2: there are 100,000 orders, and 99,965 of them have order lines. 100,000 take away 99,965 is 35. Both ways give 35.",
    "empty": "Finding the customers behind the empty orders. Start with orders, 100,000 rows. A LEFT JOIN to order_items with IS NULL keeps 35 empty orders. An INNER JOIN to customers adds a name and a city to each one, and there are still 35 rows.",
    "fair": "A fair comparison of two cities. In total, Brookfield brings in 1,022,928 and Stonehaven 999,758, so Brookfield looks better. But Brookfield has 2,497 customers and Stonehaven has 2,405. For each customer, Stonehaven brings in 415.70 and Brookfield 409.66, so Stonehaven is slightly ahead.",
    "own": "A plan for a recipe database. The recipes table has recipe_id and name. The ingredients table has ingredient_id and name. Between them is the link table recipe_items, with recipe_id, ingredient_id and grams. The first two columns together are its key. A crow's foot marks the many end of each line, at recipe_items.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}
T8 = {c["word"]: c for c in [
    _c("Grain", "What one row of a table or result stands for.", "one row = one order line", "one order line"),
    _c("Step query", "A small query that you test first, then use inside a bigger one.", "total for each order, then the average", "total for each order"),
    _c("Cross-check", "Finding the same number in a second way, to see if it is right.", "100,000 - 99,965 = 35"),
    _c("Estimate", "A careful guess, worked out from real numbers.", "35 orders x average order"),
    _c("Fair comparison", "Comparing groups of different sizes by using an average, not a total.", "money for each customer", "for each customer"),
    _c("Rule test", "Adding a bad row on purpose, to see that the database refuses it.", "stars = 9: error", "error"),
    _c("Sample report", "A query that shows your finished tables can answer a real question.", "recipes for each ingredient"),
]}

# Remember boxes, as approved by Mark (22 Dec 2026). Lesson 5 has none.
REM8 = {
    1: ["Say what one row of the answer stands for before you write the query.", "List the tables you need, then find the keys that join them.",
        "Build a long query from small step queries, and run each one.", "Check a big answer in a second way."],
    2: ["To find rows with no match, use LEFT JOIN, then IS NULL in WHERE.", "Join one more table at a time, and check the number of rows.", "An estimate is not a fact. Say how you worked it out."],
    3: ["A big total can just mean a big group. Compare averages too.", "To count customers who bought nothing, start from customers and use LEFT JOIN.", "When two results are close, say so. A small gap is weak evidence."],
    4: ["Draw the plan first: tables, keys and links.", "A many-to-many link needs a link table.", "Make the parent tables first, and fill them first.", "Test your rules with a bad row before you trust them."],
}

# ---------- Code used more than once ----------
LEFTI = L("LEFT JOIN order_items AS i", "ON o.order_id = i.order_id")
TOI = L("INNER JOIN order_items AS i", "ON o.order_id = i.order_id")
TOG = L("INNER JOIN games AS g", "ON i.game_id = g.game_id")
TOC = L("INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id")
EMPTY = L("FROM orders AS o", *LEFTI)
NOI = L("WHERE i.order_id IS NULL")
CHAIN = L("FROM customers AS c", "INNER JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", *TOI, *TOG)
SPENT = L("  SUM(g.price * i.quantity)", "    AS spent")
STONE = L("WHERE c.city = 'Stonehaven'")


def deep(lines, n=2):
    return [" " * n + x for x in lines]


def end(lines, mark=";"):
    return lines[:-1] + [lines[-1] + mark]


COPIES = L("SELECT order_id,", "  SUM(quantity) AS copies", "FROM order_items", "GROUP BY order_id")
EACH = L("SELECT c.customer_id,", "  c.city,", "  COALESCE(SUM(", "    g.price * i.quantity),", "    0) AS spent", "FROM customers AS c", "LEFT JOIN orders AS o", "ON c.customer_id", "  = o.customer_id",
         *LEFTI, "LEFT JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY c.customer_id")
ORDERSUM = L("SELECT i.order_id, SUM(", "  g.price * i.quantity)", "  AS total", "FROM order_items AS i", *TOG, "GROUP BY i.order_id")
BUYERS = L("SELECT o.customer_id,", *SPENT, "FROM orders AS o", *TOI, *TOG, "GROUP BY o.customer_id")
SBUY = L("SELECT o.customer_id,", *SPENT, *CHAIN, *STONE, "GROUP BY o.customer_id")
TOP5 = L("SELECT g.title,", "  SUM(i.quantity) AS copies", *CHAIN, *STONE, "GROUP BY g.game_id, g.title", "ORDER BY copies DESC,", "  g.game_id", "LIMIT 5;")

# The recipe database of lesson 4
RDROP = L("DROP VIEW IF EXISTS", "  recipe_list;", "DROP TABLE IF EXISTS", "  recipe_items;", "DROP TABLE IF EXISTS", "  ingredients;", *drop("recipes"))
RECIPES = L("CREATE TABLE recipes (", "  recipe_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL UNIQUE", ");")
INGRED = L("CREATE TABLE ingredients (", "  ingredient_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL UNIQUE", ");")
RLINK = L("CREATE TABLE recipe_items (", "  recipe_id INTEGER NOT NULL", "    REFERENCES recipes", "      (recipe_id),", "  ingredient_id INTEGER", "    NOT NULL",
          "    REFERENCES ingredients", "      (ingredient_id),", "  grams INTEGER NOT NULL", "    CHECK (grams > 0),", "  PRIMARY KEY (", "    recipe_id, ingredient_id)", ");")
FILLP = L("INSERT INTO recipes VALUES", "  (1, 'Pancakes'),", "  (2, 'Bread'),", "  (3, 'Omelette');", "INSERT INTO ingredients VALUES", "  (1, 'Flour'), (2, 'Eggs'),", "  (3, 'Milk');")
FILLC = L("INSERT INTO recipe_items", "VALUES (1, 1, 200),", "  (1, 2, 100), (1, 3, 300),", "  (2, 1, 500), (3, 2, 150);")
RTABLES = L(*RDROP, *RECIPES, *INGRED, *RLINK)
RALL = L(*RTABLES, "BEGIN;", *FILLP, *FILLC, "COMMIT;")
RVIEW = L("CREATE VIEW recipe_list AS", "SELECT r.name AS recipe,", "  g.name AS ingredient,", "  i.grams", "FROM recipe_items AS i", "INNER JOIN recipes AS r", "ON i.recipe_id", "  = r.recipe_id",
          "INNER JOIN ingredients AS g", "ON i.ingredient_id", "  = g.ingredient_id;")
RREPORT = L("SELECT ingredient,", "  COUNT(*) AS recipes", "FROM recipe_list", "GROUP BY ingredient", "ORDER BY recipes DESC,", "  ingredient;")

TRY = "Click <strong>Try it</strong>, then press <strong>Run</strong>"
AGAIN = "The DROP lines clear away your last try, so you can run the code again."
TODAY = "<li>Prices are today's prices.</li>"


def learn(title, html, terms=(), pic=None, code=None, after=None, cheat=None, rem=None, err=None):
    st = {"type": "learn", "title": title, "html": html}
    if terms:
        st["terms"] = [T8[t] for t in terms]
    if pic:
        st["image"] = img(pic[0], ALT8[pic[1]])
    if code:
        st["code"] = code
    if after:
        st["after"] = "<ul>" + "".join(f"<li>{a}</li>" for a in after) + "</ul>"
    if cheat:
        st["cheat"] = [{"code": c, "say": s} for c, s in cheat]
    if rem:
        st["remember"] = REM8[rem]
    if err:
        st["err"] = err
    return st


lessons = []


def lesson(id_, title, summary, *steps, db=None, **more):
    lessons.append({"id": id_, "title": title, "summary": summary, **({"db": db} if db else {}), **more, "steps": list(steps)})


# ---------- Lesson 1 ----------
lesson("plan-a-bigger-case", "Plan the Investigation",
 "Meet two new cases, and learn to break a big question into small queries that you can test.",
 learn("The owner needs you again",
   "<p>The owner of the Pixel Games Shop has two cases for you, with ten questions in all.</p><ul><li><strong>Case 1:</strong> why do some orders have nothing in them?</li><li><strong>Case 2:</strong> which city is best for a real shop?</li></ul>"
   "<p>Start every question with the <strong>grain</strong>: what does one row stand for?</p><!--term-->",
   ["Grain"], code=L("SELECT * FROM order_items", "LIMIT 5;"), after=[TRY + ". One row is one order line: one game in one order.", "An order with three different games has three rows here."]),
 learn("Small steps to a big answer",
   "<p>How many copies are in an average order? The table has one row for each order <strong>line</strong>, but the question is about <strong>orders</strong>. So first make a result with one row for each order.</p>"
   "<p>This is a <strong>step query</strong>. Run it on its own and read it. When it is right, put it inside the bigger query.</p><!--term-->",
   ["Step query"], pic=("sql2-case-plan", "plan"), code=end(COPIES + L("LIMIT 5")), after=[TRY + ". Now one row is one order.", "The next query can use this result as a table, in FROM."],
   cheat=[("FROM (\n  -- step query\n) AS t", "Test the step query first, then put it in FROM.")]),
 learn("Check it in a second way",
   "<p>A long query can run with no error and still be wrong. So do a <strong>cross-check</strong>: find the same number in a different way.</p><!--term-->"
   "<p>In Section 3 you found 35 orders with nothing in them. The shop has 100,000 orders. How many of them do have something in them?</p>",
   ["Cross-check"], pic=("sql2-cross-check", "cross"), code=L("SELECT COUNT(", "  DISTINCT order_id)", "FROM order_items;"), after=[TRY + ". The answer is 99,965.", "100,000 take away 99,965 is 35. The two ways agree."], rem=1),
 quiz("A query ends with GROUP BY city. What does one row of the result stand for?",
   ["One city", "One customer", "One order", "One order line"], "GROUP BY gives one row for each group, and here the group is a city."),
 quiz("You want the money taken in for each city. Which tables do you need?",
   ["customers, orders, order_items and games", "customers and orders", "customers and games", "orders, order_items and games"], "The city is in customers, the price is in games, and the other two tables link them."),
 predict("Predict: order 58775 has 4 order lines. How many rows will this show?",
   L("SELECT o.order_id", "FROM orders AS o", *TOI, "WHERE o.order_id = 58775;"), ["4", "1", "0", "16"], "After the join, one row is one order line. The order number is repeated on each row."),
 fill("Complete the query to find the average number of copies in an order.",
   L("SELECT [[AVG(copies)]]", "FROM (", *deep(COPIES[:-1]), "  [[GROUP BY]] order_id", ") AS t;"), ["AVG(quantity)", "ORDER BY", "COUNT(*)"], "The step query gives one row for each order. The outer query finds the average of those rows."),
 task("Spot the bug: the wrong grain", "<p>How many <strong>orders</strong> from 2026 have something in them? This query counts the order lines. Fix it, so that each order is counted once.</p>",
   L("SELECT COUNT(*)", "FROM orders AS o", *TOI, "WHERE o.order_date", "  >= '2026-01-01';"), "Use COUNT(DISTINCT o.order_id).",
   [same("Counts 23,316 orders, not lines", "One order can have many lines. Count the different order numbers."), RUNS],
   L("SELECT COUNT(", "  DISTINCT o.order_id)", "FROM orders AS o", *TOI, "WHERE o.order_date", "  >= '2026-01-01';")),
 task("Your turn: the cross-check", "<p>Now find the number of empty orders in the first way. Count the orders that have <strong>no</strong> rows in <code>order_items</code>. Show one number.</p>",
   L("-- Count the empty orders"), "SELECT COUNT(*) FROM orders AS o LEFT JOIN order_items AS i ON o.order_id = i.order_id WHERE i.order_id IS NULL;",
   [same("The answer is 35", "Join with LEFT JOIN, and keep the rows where <code>i.order_id</code> is NULL."), need("LEFT JOIN"), RUNS],
   L("-- Count the empty orders", "SELECT COUNT(*)", *EMPTY, *end(NOI))),
 task("Your turn: use a step query", "<p>What is the <strong>biggest</strong> number of copies in one order? The step query is written for you. Put it inside a bigger query that shows one number.</p>",
   L("-- Step query", *end(COPIES)), "SELECT MAX(copies) FROM ( the step query, with no semicolon ) AS t;",
   [same("Shows the biggest number of copies", "Find MAX(copies) from the step query."), need("MAX"), RUNS],
   L("-- Biggest order", "SELECT MAX(copies)", "FROM (", *deep(COPIES), ") AS t;")),
 db=LARGE)

# ---------- Lesson 2 ----------
C1 = "Case 1, question {} of 5: {}"
lesson("case-1-the-empty-orders", "Case 1: The Empty Orders",
 "Find out when the 35 empty orders were placed, who placed them and how much money the shop missed.",
 learn("What we know so far",
   "<p>35 orders have no order lines. The shop cannot tell what those customers wanted to buy, because the order does not say.</p><p>Start with the query that finds them. Every question in this case builds on it.</p>",
   code=L("SELECT o.order_id,", "  o.order_date, o.customer_id", *EMPTY, *NOI, "LIMIT 5;"), after=[TRY + ". One row is one empty order.", "LEFT JOIN keeps every order. IS NULL then keeps only the orders with no match."]),
 learn("Add one table at a time",
   "<p>You have customer numbers, but the owner wants names. Join <code>customers</code> next, and check the number of rows. There were 35 before, so there should still be 35.</p>",
   pic=("sql2-empty-orders", "empty"), code=L("SELECT COUNT(*)", *EMPTY, *TOC, *end(NOI)), after=[TRY + ". The answer is still 35, so the join is safe.", "More rows, or fewer, would mean a mistake in the ON line."],
   cheat=[("LEFT JOIN ...\nINNER JOIN ...\nWHERE i.order_id IS NULL;", "Empty orders, with facts about the customer.")]),
 learn("A careful guess",
   "<p>Some answers are not in the data. How many order lines are missing? You cannot know, but you can make an <strong>estimate</strong>.</p><!--term-->"
   "<p>The other 99,965 orders have 199,985 lines. Divide, to get the lines in an average order. Then multiply by 35.</p>",
   ["Estimate"], code=L("SELECT ROUND(", "  35 * 199985 / 99965.0)", "  AS missing_lines;"), after=[TRY + ". The estimate is about 70 lines.", "Write 99965.0, not 99965. A whole number divided by a whole number loses its decimals in SQLite."], rem=2),
 quiz("Why does this case need LEFT JOIN from orders, and not INNER JOIN?",
   ["INNER JOIN leaves out the orders with no lines", "INNER JOIN cannot join two tables", "LEFT JOIN is always faster", "LEFT JOIN sorts the orders by date"], "The empty orders have no match, so INNER JOIN would drop the rows we want."),
 quiz("You find 35 rows. Then you join customers, and there are 700 rows. What should you do?",
   ["Check the ON line of the new join", "Add LIMIT 35", "Use DISTINCT and carry on", "Trust it, because joins add rows"], "Each order has one customer, so the number of rows should not change."),
 quiz("Which of these is an estimate?",
   ["The shop missed about 70 order lines", "The shop has 100,000 orders", "35 orders have no lines", "The last order was on 30 November 2026"], "The other three are counted or read from the data."),
 predict("Predict: what will this query show?",
   L("SELECT COUNT(*)", "FROM orders AS o", *TOI, *end(NOI)), ["0", "35", "99965", "100000"], "INNER JOIN keeps only matched rows, so i.order_id is never NULL."),
 fill("Complete the query to list the empty orders.",
   L("SELECT o.order_id", "FROM orders AS o", "[[LEFT JOIN]] order_items AS i", "ON o.order_id = i.order_id", "WHERE i.order_id [[IS NULL]];"), ["INNER JOIN", "= NULL", "NOT IN"], "LEFT JOIN keeps every order, and IS NULL finds the ones with no match."),
 task("Spot the bug: no empty orders?", "<p>This query should count the empty orders, but it shows 0. Press <strong>Run</strong>, then fix it.</p>",
   L("SELECT COUNT(*)", *EMPTY, "WHERE i.order_id = NULL;"), "Nothing is ever equal to NULL. Use IS NULL.",
   [same("The answer is 35", "Test for an empty value with <code>IS NULL</code>."), RUNS],
   L("SELECT COUNT(*)", *EMPTY, *end(NOI))),
 task(C1.format(1, "when?"), "<p>Is the problem still happening? Show each <strong>year</strong> and the number of empty orders in it, with the earliest year first.</p>",
   L("-- Empty orders in each year"), "Use strftime('%Y', o.order_date) in SELECT and in GROUP BY, with the LEFT JOIN and IS NULL.",
   [same("Shows 2023, 2024 and 2025 with the right counts", "Group the 35 empty orders by the year of <code>order_date</code>.", order=True), need("GROUP BY"), RUNS],
   L("-- Empty orders in each year", "SELECT strftime('%Y',", "    o.order_date) AS year,", "  COUNT(*) AS empty_orders", *EMPTY, *NOI, "GROUP BY year", "ORDER BY year;"), project=True),
 task(C1.format(2, "where?"), "<p>There are no empty orders in 2026, so the problem seems to have stopped. Did it happen more in some places?</p><p>Show the <strong>3</strong> cities with the most empty orders: the <strong>city</strong> and the count.</p><ul><li>Put the biggest count first.</li><li>Several cities have the same count, so sort those from A to Z.</li></ul>",
   L("-- Cities with empty orders"), "Join customers too, then GROUP BY c.city, ORDER BY COUNT(*) DESC, c.city and LIMIT 3.",
   [same("Shows the 3 cities in the right order", "Join customers, group by city, and sort by the count and then by the city.", order=True), need("GROUP BY"), need("LIMIT"), RUNS],
   L("-- Cities with empty orders", "SELECT c.city,", "  COUNT(*) AS empty_orders", *EMPTY, *TOC, *NOI, "GROUP BY c.city", "ORDER BY empty_orders DESC,", "  c.city", "LIMIT 3;"), project=True),
 task(C1.format(3, "who?"), "<p>The owner wants to say sorry to the customers with an empty order in <strong>2025</strong>. Show the <strong>order_date</strong>, <strong>first_name</strong>, <strong>last_name</strong> and <strong>email</strong>, with the oldest order first.</p>",
   L("-- Who needs an email?"), "Add AND o.order_date LIKE '2025%' to the WHERE, then ORDER BY o.order_date.",
   [same("Shows the 6 customers, oldest order first", "Show four columns for the empty orders from 2025.", order=True), need("ORDER BY"), RUNS],
   L("-- Who needs an email?", "SELECT o.order_date,", "  c.first_name, c.last_name,", "  c.email", *EMPTY, *TOC, *NOI, "  AND o.order_date", "    LIKE '2025%'", "ORDER BY o.order_date;"), project=True),
 task(C1.format(4, "did they come back?"), "<p>Did the shop lose these customers? Count how many of the 35 customers placed an order in <strong>2026</strong>. Show one number, and count each customer once.</p><ul><li>Use a subquery to find the customers with an empty order.</li></ul>",
   L("-- Customers who came back"), "SELECT COUNT(DISTINCT customer_id) FROM orders WHERE order_date >= '2026-01-01' AND customer_id IN ( the customer_id of each empty order );",
   [same("The answer is 30", "Count different customers with an order in 2026, whose number is in the list from the subquery."), need("IN"), RUNS],
   L("-- Customers who came back", "SELECT COUNT(", "  DISTINCT customer_id)", "FROM orders", "WHERE order_date", "    >= '2026-01-01'", "  AND customer_id IN (", *deep(L("SELECT o.customer_id", *EMPTY, *NOI), 4), "  );"), project=True),
 task(C1.format(5, "how much money?"), "<p>About how much money did the shop miss? Estimate it: <strong>35</strong> times the money from an average order.</p><ul><li>The step query is written for you. It finds the total of every order.</li><li>Show one number, and round only at the end, to 2 decimal places.</li>" + TODAY + "</ul>",
   L("-- Step query", *end(ORDERSUM)), "SELECT ROUND(35 * AVG(total), 2) FROM ( the step query, with no semicolon ) AS t;",
   [same("The estimate is 2844.76", "Multiply AVG(total) by 35, then round the answer to 2 decimal places."), need("AVG"), RUNS],
   L("-- Estimate", "SELECT ROUND(", "  35 * AVG(total), 2)", "FROM (", *deep(ORDERSUM), ") AS t;"), project=True),
 learn("Case 1 closed",
   "<p>Here is what you can tell the owner.</p><ul><li>The empty orders stopped after August 2025.</li><li>Stonehaven had the most, with 9.</li><li>30 of the 35 customers ordered again in 2026.</li><li>The shop missed about 2,845. This is an estimate, at today's prices.</li></ul>"
   "<p>You know when and where it happened, but the data cannot say <strong>why</strong>. A good detective says that too.</p>"),
 db=LARGE)

# ---------- Lesson 3 ----------
C2 = "Case 2, question {} of 5: {}"
BANDS = L("  CASE", "    WHEN g.stock < 10", "      THEN 'Order now'", "    WHEN g.stock < 30", "      THEN 'Order soon'", "    ELSE 'OK'", "  END AS note")
lesson("case-2-where-to-open-a-shop", "Case 2: Where to Open a Shop",
 "Compare the cities fairly, choose one, then decide what to sell there and who to invite.",
 learn("Bigger is not always better",
   "<p>In Section 3, Brookfield brought in the most money. But does it have the best customers, or just more of them?</p>"
   "<p>For a <strong>fair comparison</strong>, divide the money by the number of customers.</p><!--term-->",
   ["Fair comparison"], pic=("sql2-fair-comparison", "fair"), code=L("SELECT city,", "  COUNT(*) AS customers", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city", "ORDER BY customers DESC;"),
   after=[TRY + ". The cities are not the same size.", "Brookfield has 2,497 customers and Stonehaven has 2,405."]),
 learn("Everybody counts",
   "<p>About 1 in 11 customers has never bought anything. They count too, because a city full of people who do not buy is not a good place for a shop.</p>"
   "<p>So start from <code>customers</code> and use LEFT JOIN all the way. COALESCE turns no money into 0.</p>",
   code=end(EACH + L("LIMIT 5")), after=[TRY + ". One row is one customer, even if they spent 0.", "This is the step query for the first question."],
   cheat=[("COALESCE(SUM(...), 0)", "Gives 0 for a customer with no orders.")]),
 learn("How big is the gap?",
   "<p>When you compare two results, look at the gap. If it is tiny, the order could change next month. Tell the owner that the race is close.</p>"
   "<p>In Case 1, Stonehaven had 9 empty orders and Oakport had 4. Should that worry the owner? Count all the orders in the two cities first.</p>",
   code=L("SELECT c.city,", "  COUNT(DISTINCT o.order_id)", "    AS orders", "FROM customers AS c", "INNER JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", "WHERE c.city IN", "  ('Stonehaven', 'Oakport')", "GROUP BY c.city;"),
   after=[TRY + ". Each city has about 12,200 orders.", "9 out of 12,200 is less than 1 in 1,000, and so is 4. The gap is tiny, so it does not make Stonehaven a bad choice."], rem=3),
 quiz("City A has 100 customers who spent 5,000. City B has 50 customers who spent 4,000. Which city spends more for each customer?",
   ["City B, with 80 each", "City A, with 50 each", "City A, because 5,000 is more", "They are the same"], "4,000 / 50 = 80, and 5,000 / 100 = 50."),
 quiz("You want an average that includes customers who bought nothing. Where should the query start?",
   ["FROM customers, with LEFT JOIN", "FROM customers, with INNER JOIN", "FROM orders, with LEFT JOIN", "FROM games, with INNER JOIN"], "LEFT JOIN from customers keeps everyone, with or without an order."),
 quiz("One city spends 415.70 for each customer and another spends 411.97. What should you tell the owner?",
   ["The first is ahead, but only just", "The first is far better", "The second is better", "The numbers must be wrong"], "The gap is under 1%, so it is weak evidence on its own."),
 predict("Predict: three customers spent 10, 20 and nothing. What does this show?",
   L("SELECT AVG(COALESCE(spent, 0))", "FROM (SELECT 10 AS spent", "  UNION ALL SELECT 20", "  UNION ALL SELECT NULL);"), ["10.0", "15.0", "30.0", "NULL"], "With COALESCE, the three values are 10, 20 and 0. 30 / 3 = 10. AVG on its own skips NULL and gives 15. UNION ALL puts the three rows together."),
 fill("Complete the step query, so that customers with no orders show 0.",
   L("SELECT c.customer_id,", "  [[COALESCE]](", "    SUM(i.quantity), 0)", "FROM customers AS c", "[[LEFT JOIN]] orders AS o", "ON c.customer_id", "  = o.customer_id", *LEFTI, "GROUP BY c.customer_id;"), ["INNER JOIN", "ROUND", "CASE"], "LEFT JOIN keeps the customer, and COALESCE changes the NULL to 0."),
 task("Spot the bug: missing people", "<p>This query should count all <strong>2,405</strong> customers in Stonehaven, but some are missing. Fix the join.</p>",
   L("SELECT COUNT(", "  DISTINCT c.customer_id)", "FROM customers AS c", "INNER JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", *end(STONE)), "INNER JOIN drops the customers who have no orders.",
   [same("Counts all 2,405 customers", "Keep the customers with no orders too."), need("LEFT JOIN"), RUNS],
   L("SELECT COUNT(", "  DISTINCT c.customer_id)", "FROM customers AS c", "LEFT JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", *end(STONE))),
 task(C2.format(1, "which city?"), "<p>Which <strong>3</strong> cities spend the most for each customer? Show the <strong>city</strong> and the average, with the biggest first.</p><ul><li>The step query is written for you. It gives the money spent by every customer, even if it is 0.</li><li>Leave out customers with no city.</li><li>Round to 2 decimal places.</li>" + TODAY + "</ul>",
   L("-- Step query", *end(EACH)), "SELECT city, ROUND(AVG(spent), 2) AS average FROM ( the step query ) AS t WHERE city IS NOT NULL GROUP BY city ORDER BY average DESC LIMIT 3;",
   [same("Shows Stonehaven, Oakport and Brookfield", "Find the average of <code>spent</code> for each city, biggest first, and keep 3.", order=True), need("AVG"), need("GROUP BY", 2), RUNS],
   L("-- Best cities", "SELECT city, ROUND(", "  AVG(spent), 2) AS average", "FROM (", *deep(EACH), ") AS t", "WHERE city IS NOT NULL", "GROUP BY city", "ORDER BY average DESC", "LIMIT 3;"), project=True),
 task(C2.format(2, "which games do they like?"), "<p>Stonehaven is just ahead, and the owner chooses it. In the whole shop, Adventure games bring in the most money. Is that true in Stonehaven?</p><p>Show each <strong>genre</strong> and the money it brings in from <strong>Stonehaven</strong>, with the biggest first.</p><ul><li>Round to 2 decimal places.</li>" + TODAY + "</ul>",
   L("-- Genres in Stonehaven"), "Join all four tables, add WHERE c.city = 'Stonehaven', then GROUP BY g.genre.",
   [same("Shows 7 genres, with Racing first", "Add up price times quantity for each genre, for Stonehaven only.", order=True), need("GROUP BY"), RUNS],
   L("-- Genres in Stonehaven", "SELECT g.genre, ROUND(SUM(", "  g.price * i.quantity), 2)", "  AS money", *CHAIN, *STONE, "GROUP BY g.genre", "ORDER BY money DESC;"), project=True),
 task(C2.format(3, "what goes in the window?"), "<p>The shop window has room for <strong>5</strong> games. Show the <strong>title</strong> and the number of <strong>copies</strong> sold for the 5 games that sell the most copies in <strong>Stonehaven</strong>.</p><ul><li>Group by the key and the title.</li><li>If two games have the same number, put the smaller game_id first.</li></ul>",
   L("-- Best sellers in Stonehaven"), "SUM(i.quantity) AS copies, GROUP BY g.game_id, g.title, ORDER BY copies DESC, g.game_id, LIMIT 5.",
   [same("Shows the 5 games in the right order", "Add up the quantity for each game, for Stonehaven only. Break ties with <code>game_id</code>.", order=True), need("GROUP BY"), need("LIMIT"), RUNS],
   L("-- Best sellers in Stonehaven", *TOP5), project=True),
 task(C2.format(4, "is there enough stock?"), "<p>Can the shop fill its window? Change the query, so that it shows the <strong>title</strong>, the <strong>stock</strong> and a <strong>note</strong> for the same 5 games, in the same order.</p><ul><li>Stock under 10: <code>Order now</code></li><li>Stock from 10 to 29: <code>Order soon</code></li><li>Anything else: <code>OK</code></li></ul>",
   L("-- Add the stock and a note", *TOP5), "SELECT g.title, g.stock, CASE WHEN g.stock < 10 THEN 'Order now' WHEN g.stock < 30 THEN 'Order soon' ELSE 'OK' END AS note. Then sort by SUM(i.quantity) DESC.",
   [same("Shows the right note for each game", "Show title, stock and note, and keep the games in the same order.", order=True), need("CASE"), RUNS],
   L("-- Add the stock and a note", "SELECT g.title, g.stock,", *BANDS, *CHAIN, *STONE, "GROUP BY g.game_id,", "  g.title, g.stock", "ORDER BY SUM(i.quantity)", "  DESC, g.game_id", "LIMIT 5;"), project=True),
 task(C2.format(5, "who is invited?"), "<p>The owner will invite Stonehaven's best customers to the opening. Count the customers in <strong>Stonehaven</strong> who have spent more than the <strong>average buyer</strong> in the whole shop. Show one number.</p>"
   "<ul><li>The step query is written for you. It gives the money spent by each buyer in Stonehaven.</li><li>For the average, use the same idea again, for all cities.</li>" + TODAY + "</ul>",
   L("-- Step query: Stonehaven", *end(SBUY)), "SELECT COUNT(*) FROM ( the step query ) AS s WHERE spent > (SELECT AVG(spent) FROM ( the same query with no WHERE ) AS a);",
   [same("The answer is 1,039", "Compare each <code>spent</code> with the average of <code>spent</code> for buyers in every city."), need("AVG"), RUNS],
   L("-- Who is invited?", "SELECT COUNT(*)", "FROM (", *deep(SBUY), ") AS s", "WHERE spent > (", "  SELECT AVG(spent)", "  FROM (", *deep(BUYERS), "  ) AS a", ");"), project=True),
 learn("Case 2 closed",
   "<p>Here is your report for the owner.</p><ul><li>Stonehaven spends the most for each customer, but Oakport is close behind.</li><li>Racing brings in the most money there.</li><li>Two of the five window games need more stock now.</li><li>1,039 customers get an invitation.</li></ul>"
   "<p>That is all ten questions. Well done, detective!</p>"),
 db=LARGE)

# ---------- Lesson 4 ----------
ROLES = L("CREATE TABLE films (", "  film_id INTEGER", "    PRIMARY KEY,", "  title TEXT NOT NULL", ");", "CREATE TABLE actors (", "  actor_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL", ");",
          "INSERT INTO films VALUES", "  (1, 'Moon Trip'),", "  (2, 'Lost Robot');", "INSERT INTO actors VALUES", "  (1, 'Ada'), (2, 'Ben');")
FDROP = L(*drop("roles", "actors", "films"))
ROLET = L("CREATE TABLE roles (", "  film_id INTEGER NOT NULL", "    REFERENCES films(film_id),", "  actor_id INTEGER NOT NULL", "    REFERENCES actors", "      (actor_id),", "  PRIMARY KEY (", "    film_id, actor_id)", ");")
_new = "m.name NOT IN ('games', 'customers', 'orders', 'order_items')"
KEY2 = peek(f"SELECT COUNT(*) > 0 FROM (SELECT m.name FROM sqlite_master AS m JOIN pragma_table_info(m.name) AS p WHERE m.type = 'table' AND p.pk > 0 AND {_new} GROUP BY m.name HAVING COUNT(*) >= 2)",
            "The link table has a key made from two columns", "End the link table with <code>PRIMARY KEY (first_id, second_id)</code>.")
LINK2 = peek(f"SELECT COUNT(*) > 0 FROM (SELECT m.name FROM sqlite_master AS m JOIN pragma_foreign_key_list(m.name) AS f WHERE m.type = 'table' AND {_new} GROUP BY m.name HAVING COUNT(DISTINCT lower(f.\"table\")) >= 2)",
             "The link table references both parent tables", "Give the link table two foreign keys with <code>REFERENCES</code>, one for each parent table.")
RULE = {"type": "uses", "any": ["CHECK", "UNIQUE"], "min": 1, "label": "Uses CHECK or UNIQUE", "fail": "Add a <code>CHECK</code> or <code>UNIQUE</code> rule to one of your tables."}


def rmin(n, label, fail):
    return {"type": "row_count", "min": n, "label": label, "fail": fail}


lesson("design-your-own-database", "Design and Build Your Own Database",
 "Plan, build, test and use a database of your own, with a link table, rules, a view and a report.",
 learn("Start with a drawing",
   "<p>Now you are the designer. Here is a small example: a recipe has many ingredients, and an ingredient is in many recipes. That is many-to-many, so it needs a link table.</p>"
   "<p>Draw your boxes, keys and crow's feet on paper first. Then build the parent tables, and the link table last.</p>",
   pic=("sql2-own-database", "own"), code=L(*RALL, "SELECT * FROM recipe_items;"), after=[TRY + ". The Tables panel now lists three new tables.", "The parents are filled first, because the link table points to them.", AGAIN]),
 learn("Try to break it",
   "<p>How do you know that your rules work? Do a <strong>rule test</strong>. Here somebody uses -50 grams of milk. The CHECK rule should say no.</p><!--term-->",
   ["Rule test"], code=L(*RALL, "INSERT INTO recipe_items", "VALUES (2, 3, -50);"), err="CHECK constraint failed", after=[TRY + ". The yellow box is good news: the bad row is refused.", "Change the row to <code>(1, 1, 50)</code>. The key refuses it, because Pancakes has flour already."]),
 learn("Ask it a question",
   "<p>A database is only useful if it answers questions. Save the join as a view. Then write a <strong>sample report</strong>.</p><!--term-->",
   ["Sample report"], code=L(*RALL, *RVIEW, *RREPORT), after=[TRY + ". Flour and eggs are each in two recipes.", "If the report is hard to write, look at your design again."],
   cheat=[("CREATE VIEW recipe_list AS\nSELECT ...", "Hides the joins of your link table.")], rem=4),
 quiz("A pupil can join many clubs, and a club has many pupils. How many tables do you need?",
   ["3: pupils, clubs and a link table", "2: pupils and clubs", "1: everything together", "4: one for each key"], "A many-to-many link needs a third table."),
 quiz("In which order do you fill the tables?",
   ["The parent tables, then the link table", "The link table, then the parent tables", "Any order will do", "All three in one INSERT"], "Each row in the link table must point to rows that are there already."),
 quiz("You add a bad row on purpose, and it goes in. What have you learned?",
   ["A rule is missing or wrong", "The database works well", "The row was good after all", "The table needs an index"], "A rule test should end with an error. If it does not, fix the rule."),
 predict("Predict: the key of recipe_items is the pair recipe_id and ingredient_id. What does this do?",
   L(*RALL, "INSERT INTO recipe_items", "VALUES (2, 1, 100);"), ["Error: Bread has flour already", "It adds more flour to Bread", "It replaces the old row", "It makes a new recipe"], "The pair 2 and 1 is in the table, and a primary key cannot repeat."),
 fill("Complete the end of the link table.",
   L("CREATE TABLE joins (", "  pupil_id INTEGER NOT NULL", "    [[REFERENCES]] pupils,", "  club_id INTEGER NOT NULL", "    REFERENCES clubs,", "  [[PRIMARY KEY]] (", "    pupil_id, club_id)", ");"), ["UNIQUE KEY", "JOIN", "CHECK"], "Two foreign keys, and one key made from both columns."),
 task("Spot the bug: the wrong order", "<p>This code stops with an error. Press <strong>Run</strong> and read the yellow box. Then move one part, so that every row goes in.</p>",
   L(*RTABLES, "-- Fill the link table", *FILLC, "-- Fill the parents", *FILLP, "SELECT COUNT(*)", "FROM recipe_items;"), "Fill recipes and ingredients first, then recipe_items.",
   [same("Shows 5 rows in the link table", "Move the INSERT for recipe_items below the other two."), RUNS],
   L(*RTABLES, "-- Fill the parents", *FILLP, "-- Fill the link table", *FILLC, "SELECT COUNT(*)", "FROM recipe_items;")),
 task("Your turn: films and actors", "<p>The tables <strong>films</strong> and <strong>actors</strong> are made for you. An actor can be in many films, and a film has many actors. Make the link table <strong>roles</strong>.</p><ul><li><strong>film_id</strong> references films, and <strong>actor_id</strong> references actors. Both are INTEGER and NOT NULL.</li><li>Together they are the key.</li></ul>",
   L(*FDROP, *ROLES, "-- Make roles"), "Two INTEGER NOT NULL columns with REFERENCES, then PRIMARY KEY (film_id, actor_id).",
   [has("roles", ["film_id", "actor_id"]), pkey("roles")("film_id", "actor_id"),
    refuses("Bad rows are refused and good rows go in", "Add REFERENCES to both columns, and one key on the pair.",
            ["INSERT INTO roles (film_id, actor_id) VALUES (1, 1), (1, 1)", "INSERT INTO roles (film_id, actor_id) VALUES (99, 1)", "INSERT INTO roles (film_id, actor_id) VALUES (1, 99)", "INSERT INTO roles (film_id, actor_id) VALUES (1, NULL)"],
            ["INSERT INTO roles (film_id, actor_id) VALUES (1, 1), (1, 2), (2, 1)"]), RUNS],
   L(*FDROP, *ROLES, "-- Make roles", *ROLET)),
 task("Your turn: another report", "<p>The recipe database and its view <strong>recipe_list</strong> are made for you. Use the view to show each <strong>recipe</strong> and its total <strong>grams</strong>, with the heaviest first.</p>",
   L(*RALL, *RVIEW, "-- Total grams per recipe"), "SELECT recipe, SUM(grams) FROM recipe_list GROUP BY recipe ORDER BY SUM(grams) DESC;",
   [same("Shows Pancakes, Bread and Omelette with their totals", "Add up the grams for each recipe in the view.", order=True), need("SUM"), need("GROUP BY"), RUNS],
   L(*RALL, *RVIEW, "-- Total grams per recipe", "SELECT recipe,", "  SUM(grams) AS total", "FROM recipe_list", "GROUP BY recipe", "ORDER BY total DESC;")),
 task("Project: build your own database", "<p>Choose a topic with a many-to-many link: players and teams, songs and playlists, pupils and clubs, or an idea of your own. Draw the plan, then write the code. Put a comment above each job.</p><ol>"
   "<li><strong>Tables.</strong> Make two parent tables, and a link table with two foreign keys and a two-column key.</li>"
   "<li><strong>A rule.</strong> Put a <code>CHECK</code> or <code>UNIQUE</code> rule in one of the tables.</li>"
   "<li><strong>Test data.</strong> Fill the parents, then the link table, between <code>BEGIN</code> and <code>COMMIT</code>.</li>"
   "<li><strong>A view.</strong> Save the join of all three tables as a view.</li>"
   "<li><strong>A report.</strong> End with a <code>GROUP BY</code> query on your view that shows at least 2 rows.</li></ol>"
   "<ul><li>Use new names, not games, customers, orders or order_items.</li><li>Press <strong>Reset database</strong> before you run your code again.</li><li>When it passes, do a rule test: add a bad row and see it refused.</li><li>The solution shows one example, with the recipes.</li></ul>",
   L("-- 1: tables", "-- 2: a rule (in a table)", "-- 3: test data", "-- 4: a view", "-- 5: a report"),
   "Look back at the recipe code in this lesson. CREATE TABLE three times, BEGIN, INSERT INTO, COMMIT, CREATE VIEW, then SELECT ... GROUP BY.",
   [need("CREATE TABLE", 3), LINK2, KEY2, RULE, need("BEGIN"), need("INSERT INTO", 3), need("COMMIT"), need("CREATE VIEW"), need("GROUP BY"),
    rmin(2, "The report shows at least 2 rows", "End with a GROUP BY query on your view that shows 2 rows or more."), RUNS],
   L(*RDROP, "-- 1 and 2: tables and rules", *RECIPES, *INGRED, *RLINK, "-- 3: test data", "BEGIN;", *FILLP, *FILLC, "COMMIT;", "-- 4: a view", *RVIEW, "-- 5: a report", *RREPORT), project=True),
)

# ---------- Lesson 5 ----------
lesson("section-8-final-quiz", "Final Quiz, Certificate and What Next",
 "Check what you learned in the whole course, then print your certificate.",
 learn("What you can do now",
   "<p>Well done, detective! You can now:</p><ul><li>group rows and filter the groups;</li><li>join two, three and four tables, and find rows with no match;</li><li>put one query inside another, and use CASE and COALESCE;</li>"
   "<li>protect your data with rules and transactions;</li><li>design tidy tables with links;</li><li>save queries as views, and speed up a search with an index.</li></ul><p>Answer the final quiz, then print your certificate.</p>"),
 quiz("Which clause keeps only the groups with more than 10 rows?", ["HAVING COUNT(*) > 10", "WHERE COUNT(*) > 10", "GROUP BY COUNT(*) > 10", "LIMIT 10"], "WHERE filters rows before they are grouped. HAVING filters the groups."),
 quiz("Two tables have 25 and 60 rows. You join them and forget the ON line. How many rows do you get?", ["1,500", "85", "60", "25"], "Every row pairs with every other row: 25 x 60 = 1,500."),
 quiz("Which join keeps the customers who have never ordered?", ["customers LEFT JOIN orders", "customers INNER JOIN orders", "orders LEFT JOIN customers", "orders INNER JOIN customers"], "LEFT JOIN keeps every row of the table on its left."),
 quiz("After a LEFT JOIN, which count gives 0 for a customer with no orders?", ["COUNT(o.order_id)", "COUNT(*)", "COUNT(1)", "COUNT(c.customer_id)"], "COUNT of a column skips NULL. The others count the customer's own row, so they give 1."),
 quiz("The list inside NOT IN has one NULL. What does the query show?", ["No rows", "Every row", "Only the rows with NULL", "An error"], "SQL cannot be sure that a value is different from NULL, so no row passes."),
 quiz("You run BEGIN, then a DELETE that goes wrong. How do you get the rows back?", ["ROLLBACK", "COMMIT", "DROP TABLE", "BEGIN again"], "ROLLBACK undoes every change since BEGIN, as long as you have not run COMMIT."),
 quiz("Why keep price_paid in order_items as well as price in games?", ["The price in games can change later", "Joins need two prices", "It makes the table smaller", "A foreign key needs it"], "The two are different facts: today's price, and the price on the day."),
 quiz("Which table is in first normal form?", ["One value in each cell, and a key", "A list of games in one cell", "Columns called game1, game2 and game3", "No key, and rows that repeat"], "First normal form means one value in each cell, no repeating columns, and a key."),
 quiz("What happens to a view when its base table changes?", ["It shows the new data next time you use it", "It must be created again", "It keeps the old data", "It is deleted"], "A view saves the query, not the rows."),
 quiz("The plan for a slow search on a big table says SCAN. What should you try first?", ["An index on the column in WHERE", "An index on the primary key", "An index on every column", "A view of the table"], "The right index can change the plan from SCAN to SEARCH."),
 fill("Complete the query for the genres that have an average price over 20.",
   L("SELECT genre, AVG(price)", "FROM games", "[[GROUP BY]] genre", "[[HAVING]] AVG(price) > 20;"), ["ORDER BY", "WHERE", "ON"], "Group first, then filter the groups."),
 fill("Complete the query for the games that cost more than the average.",
   L("SELECT title FROM games", "WHERE price > (", "  [[SELECT]] AVG(price)", "  FROM [[games]]);"), ["HAVING", "orders", "COUNT"], "The subquery runs first and gives one value."),
 learn("What next?",
   "<p>You have finished SQL Intermediate. Here is where to go next:</p><ul><li><a href=\"../sql-course-3/\">SQL Advanced</a>: build long reports in small steps, and show the months with no sales too.</li><li><a href=\"../php-course-2/\">PHP and SQL</a>: build web pages that use a database. You need <a href=\"../php-course/\">PHP Basic</a> first.</li><li><a href=\"../python-course/\">Python Basic</a>: write programs that draw with a turtle.</li><li><a href=\"../js-course/\">JavaScript Basic</a>: make web pages that do things.</li>"
   "<li><a href=\"../html-course/\">HTML Basic</a>: build your first web pages.</li><li><a href=\"../excel-course/\">Excel Basic</a>: work with data in a spreadsheet.</li></ul>"
   "<p>Keep practising too. Add more tables to your own database, and ask it harder questions.</p>"),
 certificate=True, certificate_text="and solved the Shop Detective 2 case with SQL: grouping, joins, subqueries, safe changes, views and indexes, and a linked database of their own.")

# Numbers the text states, checked by --test: (database, query, value)
_E = "FROM orders o LEFT JOIN order_items i ON o.order_id = i.order_id WHERE i.order_id IS NULL"
FACTS = [
    (LARGE, "SELECT COUNT(*) FROM orders", 100000), (LARGE, "SELECT COUNT(DISTINCT order_id) FROM order_items", 99965), (LARGE, "SELECT COUNT(*) FROM order_items", 199985),
    (LARGE, f"SELECT COUNT(*) {_E}", 35), (LARGE, f"SELECT COUNT(DISTINCT customer_id) {_E}", 35), (LARGE, f"SELECT MAX(order_date) {_E}", "2025-08-17"),
    (LARGE, "SELECT COUNT(*) FROM order_items WHERE order_id = 58775", 4), (LARGE, "SELECT COUNT(DISTINCT o.order_id) FROM orders o JOIN order_items i ON o.order_id = i.order_id WHERE order_date >= '2026-01-01'", 23316),
    (LARGE, "SELECT COUNT(*) FROM customers WHERE city = 'Brookfield'", 2497), (LARGE, "SELECT COUNT(*) FROM customers WHERE city = 'Stonehaven'", 2405),
    (LARGE, "SELECT ROUND(1.0 * COUNT(*) / (SELECT COUNT(*) FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders))) FROM customers", 11.0),
    (LARGE, "SELECT group_concat(sum) FROM (SELECT SUM(quantity) AS sum FROM order_items WHERE order_id < 4 GROUP BY order_id)", "3,1,1"),
    (LARGE, "SELECT CAST(ROUND(SUM(price * quantity)) AS INTEGER) FROM customers c JOIN orders o USING (customer_id) JOIN order_items i USING (order_id) JOIN games g USING (game_id) WHERE city = 'Brookfield'", 1022928),
    (LARGE, "SELECT CAST(ROUND(SUM(price * quantity)) AS INTEGER) FROM customers c JOIN orders o USING (customer_id) JOIN order_items i USING (order_id) JOIN games g USING (game_id) WHERE city = 'Stonehaven'", 999758),
]

_small, _big = s5.fk_db, s3.big_db().serialize()


def big():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.deserialize(_big)
    return db


def use(name):
    """run() and s5.mark() below start from this database"""
    s5.fk_db = big if name == LARGE else _small


def mark(checks, code, sol):
    """s5.mark, plus row_count, "any" in uses, and "order" in result_equals"""
    odd = lambda c: c["type"] == "row_count" or "any" in c
    plain = iter(s5.mark([c for c in checks if not odd(c)], code, sol))
    _, last, err, _ = run(code)
    goal, out = run(sol)[1], []
    text = "\n".join(x.split("--")[0] for x in code).upper()
    for c in checks:
        if c["type"] == "row_count":
            out.append(not err and bool(last) and len(last[1]) >= c["min"])
        elif "any" in c:
            out.append(any(w in text for w in c["any"]))
        else:
            ok = next(plain)
            out.append(ok and (c["type"] != "result_equals" or not c.get("order") or last[1] == goal[1]))
    return out


def test():
    bad = tasks = 0
    for name, q, n in FACTS:
        use(name)
        got = s5.fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        use(les.get("db") or SMALL)
        for k, st in enumerate(les["steps"], 1):
            if st["type"] == "code":
                tasks += 1
                ms, mt = mark(st["checks"], st["solution"], st["solution"]), mark(st["checks"], st["starter"], st["solution"])
                if not all(ms) or all(mt):
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt, run(st["solution"])[2])
                print("  task", les["id"], k, st["title"], "|", run(st["starter"])[2] or str((run(st["starter"])[1] or ["", []])[1][:2])[:80], "->", str((run(st["solution"])[1] or [0, ""])[1][:7])[:420])
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if bool(st.get("err")) != bool(err) or (st.get("err") or "") not in err:
                    bad += 1
                    print("EXAMPLE", les["id"], k, "error", repr(err), "planned", st.get("err"))
                print("  predict" if st.get("predict") else "  example", les["id"], k, err or [e[1][:8] for e in every], ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
            elif st["type"] == "fill" and "joins" not in st["code"][0]:
                err = run("\n".join(st["code"]).replace("[[", "").replace("]]", ""))[2]
                if err:
                    bad += 1
                    print("FILL", les["id"], k, err)
    print("tasks checked:", tasks, "problems:", bad)
    return bad


for _les in lessons:   # the predict quiz that stops with an error
    for _st in _les["steps"]:
        if _st.get("predict") and _st["options"][0].startswith("Error"):
            _st["err"] = "UNIQUE constraint failed"

if __name__ == "__main__":
    for les in lessons:
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st["type"] == "fill" and any(line.count("[[") > 1 for line in st["code"]):
                print("TWO GAPS", les["id"], st["ask"])
            if st["type"] == "learn" and st["html"].count("<!--term-->") != len(st.get("terms", [])):
                print("TERMS", les["id"], st.get("title"))
            for t in st.get("terms", []):
                if t["mark"] not in t["eg"]:
                    print("MARK", t["word"])
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    for les in lessons:
        for st in les["steps"]:
            st.pop("err", None)
    json.dump({"lessons": lessons}, open(SC2 / "section-8.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-8.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
