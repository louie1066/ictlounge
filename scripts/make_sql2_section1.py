"""Builds content/sql-course-2/section-1.json (SQL Intermediate, Section 1 Grouping). Run: python3 scripts/make_sql2_section1.py
Same pattern as make_sql_section4.py (SQL Basic): every editor opens the big data set ("db": "shop-large" on section 1 in
course.json; read only). Diagrams: scripts/make_sql2_diagrams.py (section_1). Notes: scripts/make_sql2_notes1.py reuses T1, ALT1, REM1.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3) on the big file,
and that the numbers in the text are still true (FACTS)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import ROOT, MAX, L, same, uses, rows, RUNS   # noqa: E402
from make_sql_section2 import cols   # noqa: E402
import make_sql_section3 as s3   # noqa: E402

SC2 = ROOT / "content" / "sql-course-2"
big_db = s3.big_db


def img(name, alt):
    return {"src": f"sql-course-2/{name}.svg", "alt": alt, "width": 640, "height": 480}


ALT1 = {
    "group": "One number, or one for each group. COUNT(*) on the games table gives one number, 1000. Grouping by genre gives one summary row for each genre: Adventure 201, Racing 209, Sport 99, and four more.",
    "groupby": "How GROUP BY works. Six games are listed with their genres: Racing, Sport, Racing, Puzzle, Sport, Racing. GROUP BY genre puts rows with the same genre together. COUNT(*) then counts each group: Puzzle 1, Racing 3, Sport 2.",
    "totals": "Totals for each group. Two PC games cost 10 and 20. Three Phone games cost 5, 10 and 15. AVG(price) is worked out for each group on its own: 15 for PC and 10 for Phone.",
    "subgroups": "Groups inside groups. GROUP BY genre, platform splits the 209 Racing games into four subgroups: Console 50, Handheld 51, PC 58 and Phone 50. The four numbers add up to 209.",
    "months": "Group by month. The format '%Y-%m' keeps the year, so January 2025 and January 2026 are separate groups with 2230 and 2192 orders. The format '%m' alone puts every January into one group of 8771 orders. The year 2026 is a part year, because its orders stop in November.",
    "having": "WHERE and HAVING. The 1,000 games go in at the top. WHERE price < 10 filters the rows, so 244 games are left. GROUP BY genre makes 6 groups. HAVING COUNT(*) >= 50 filters the groups, so 2 are left: Racing 53 and Strategy 61.",
    "order": "The order to write a query: SELECT, FROM, WHERE to filter rows, GROUP BY to make groups, HAVING to filter groups, ORDER BY to sort, and LIMIT to keep the first few.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T1 = {
    "Group": {"word": "Group", "say": "Rows that share the same value.", "eg": "all the Racing games", "mark": "Racing"},
    "Summary row": {"word": "Summary row", "say": "One row that sums up a whole group.", "eg": "Racing, 209", "mark": "209"},
    "GROUP BY": {"word": "GROUP BY", "say": "Puts rows with the same value together.", "eg": "GROUP BY genre", "mark": "GROUP BY"},
    "Aggregate function": {"word": "Aggregate function", "say": "A function that turns many rows into one answer.", "eg": "COUNT, SUM, AVG", "mark": "COUNT"},
    "NULL group": {"word": "NULL group", "say": "The group for rows where the value is empty.", "eg": "279 customers with no city", "mark": "no city"},
    "Group total": {"word": "Group total", "say": "SUM worked out for each group.", "eg": "SUM(stock)", "mark": "SUM"},
    "Group average": {"word": "Group average", "say": "AVG worked out for each group.", "eg": "AVG(price)", "mark": "AVG"},
    "Subgroup": {"word": "Subgroup", "say": "A smaller group inside a group.", "eg": "Racing games on PC", "mark": "on PC"},
    "Group by month": {"word": "Group by month", "say": "Uses strftime to put dates into months.", "eg": "'%Y-%m'", "mark": "%Y-%m"},
    "Part year": {"word": "Part year", "say": "A year with some months missing.", "eg": "2026 stops in November", "mark": "stops in November"},
    "HAVING": {"word": "HAVING", "say": "Keeps only the groups that pass a test.", "eg": "HAVING COUNT(*) > 100", "mark": "HAVING"},
    "Group filter": {"word": "Group filter", "say": "A test on a whole group, not on one row.", "eg": "genres with over 100 games", "mark": "over 100"},
    "Clause order": {"word": "Clause order", "say": "The order you must write the parts of a query.", "eg": "WHERE, GROUP BY, HAVING, ORDER BY", "mark": "GROUP BY, HAVING"},
}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM1 = {
    1: ["COUNT without groups gives one number for the whole table.",
        "Grouping gives one summary row for each group.",
        "Look for the words \"for each\" or \"per\" in a question."],
    2: ["<code>GROUP BY genre</code> gives one row for each genre.",
        "Put the grouped column in SELECT too, so you can see which group is which.",
        "Empty values (NULL) make a group of their own."],
    3: ["SUM, AVG, MIN and MAX work on each group separately.",
        "In SELECT, use only grouped columns and aggregate functions.",
        "Any other column shows a value from just one row in the group."],
    4: ["<code>GROUP BY genre, platform</code> makes one row for each pair found in the data.",
        "Use <code>'%Y-%m'</code> to group by month. <code>'%m'</code> alone mixes the years together.",
        "Check for part years before you compare totals."],
    5: ["WHERE filters rows before grouping. HAVING filters groups after.",
        "COUNT and SUM cannot go in WHERE. Put them in HAVING.",
        "The order is WHERE, GROUP BY, HAVING, ORDER BY, LIMIT."],
    6: ["GROUP BY gives one summary row for each group.",
        "WHERE is for rows. HAVING is for groups.",
        "Sort the groups with ORDER BY, and use LIMIT for a top list."],
}

# Numbers the text states, checked by --test against the big file: (query, number)
FACTS = [(f"SELECT COUNT(*) FROM games WHERE genre = '{g}'", n) for g, n in
         (("Adventure", 201), ("Music", 1), ("Platform", 147), ("Puzzle", 133), ("Racing", 209), ("Sport", 99), ("Strategy", 210))]
FACTS += [(f"SELECT COUNT(*) FROM games WHERE platform = '{p}'", n) for p, n in (("Console", 277), ("Handheld", 258), ("PC", 246), ("Phone", 219))]
FACTS += [(f"SELECT COUNT(*) FROM games WHERE genre = 'Racing' AND platform = '{p}'", n) for p, n in (("Console", 50), ("Handheld", 51), ("PC", 58), ("Phone", 50))]
FACTS += [(f"SELECT COUNT(*) FROM orders WHERE strftime('%Y', order_date) = '{y}'", n) for y, n in (("2023", 25460), ("2024", 25464), ("2025", 25760), ("2026", 23316))]
FACTS += [
    ("SELECT COUNT(*) FROM games", 1000), ("SELECT COUNT(*) FROM customers WHERE city IS NULL", 279), ("SELECT COUNT(DISTINCT city) FROM customers", 8),
    ("SELECT ROUND(AVG(price), 2) FROM games WHERE platform = 'PC'", 27.39), ("SELECT ROUND(AVG(price), 2) FROM games WHERE platform = 'Console'", 24.82),
    ("SELECT SUM(stock) FROM games WHERE genre = 'Racing'", 6154), ("SELECT SUM(stock) FROM games WHERE genre = 'Music'", 5),
    ("SELECT MAX(price) FROM games WHERE genre = 'Adventure'", 99.99),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY genre, platform)", 25),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM orders GROUP BY strftime('%Y-%m', order_date))", 47),
    ("SELECT COUNT(*) FROM orders WHERE strftime('%m', order_date) = '01'", 8771),
    ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2025-01%'", 2230), ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2026-01%'", 2192),
    ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2023-01%'", 2135), ("SELECT MAX(order_date) FROM orders", "2026-11-30"),
    ("SELECT COUNT(*) FROM games WHERE price < 10", 244), ("SELECT COUNT(*) FROM (SELECT 1 FROM games WHERE price < 10 GROUP BY genre)", 6),
    ("SELECT COUNT(*) FROM games WHERE price < 10 AND genre = 'Racing'", 53), ("SELECT COUNT(*) FROM games WHERE price < 10 AND genre = 'Strategy'", 61),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games WHERE price < 10 GROUP BY genre HAVING COUNT(*) >= 50)", 2),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY genre HAVING COUNT(*) > 100)", 5),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY genre HAVING COUNT(*) > 200)", 3),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY genre HAVING SUM(stock) > 5000)", 3),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM customers GROUP BY city HAVING COUNT(*) > 2450)", 6),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM orders GROUP BY customer_id HAVING COUNT(*) >= 15)", 37),
    ("SELECT MAX(n) FROM (SELECT COUNT(*) AS n FROM orders GROUP BY customer_id)", 18),
    ("SELECT COUNT(*) FROM order_items WHERE quantity = 1", 114270),
    ("SELECT COUNT(*) FROM (SELECT 1 FROM games WHERE stock = 0 GROUP BY genre)", 6),
]

DBNOTE = "<p class=\"pc-dbnote\">This section uses the shop's <strong>big data set</strong> from SQL Basic. If you have not downloaded it yet, press <strong>Download the data set</strong> above the editor (about 3 MB). Your browser keeps it, so you only download it once.</p>"

GB = uses("GROUP BY", "Uses GROUP BY", "Make the groups with <code>GROUP BY</code>.")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "why-group", "title": "Why Group Rows?",
 "summary": "See why one total is often not enough, and how grouping gives an answer for each genre, city or month.",
 "steps": [
  {"type": "learn", "title": "One number is not enough",
   "html": "<p>Welcome back to the Pixel Games Shop. In SQL Basic you counted all the games with <code>COUNT(*)</code>. That gives <strong>one number</strong> for the whole table.</p>"
           "<p>The shop owner now asks: <em>how many games do we have in each genre?</em> You could count the Racing games, then the Sport games, then the Puzzle games. That is a new query for every genre.</p>" + DBNOTE,
   "code": L("SELECT COUNT(*)", "FROM games", "WHERE genre = 'Racing';"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>: 209 Racing games.</li><li>Change Racing to Sport and run it again: 99 games.</li><li>There are 7 genres, so this way needs 7 queries.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*) FROM games;", "say": "One number for the whole table."}]},
  {"type": "learn", "title": "One row for each group",
   "html": "<p>A <strong>group</strong> is a set of rows that share the same value. All the Racing games are one group. All the Sport games are another.</p><!--term-->"
           "<p>SQL can make every group in one query. You get one <strong>summary row</strong> for each group: here, the genre and how many games it has.</p><!--term-->"
           "<p>Run the query to see it work. The next lesson explains the new line, <code>GROUP BY</code>.</p>",
   "terms": [T1["Group"], T1["Summary row"]],
   "image": img("sql2-why-group", ALT1["group"]),
   "code": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre;"),
   "after": "<ul><li>Try it and press Run.</li><li>7 rows: one for each genre.</li><li>The seven numbers add up to 1,000, so every game is in one group.</li></ul>",
   "cheat": [{"code": "GROUP BY genre", "say": "One summary row for each genre."}],
   "remember": REM1[1]},
  {"type": "quiz", "ask": "Which question needs groups?",
   "options": ["How many games are there for each platform?", "How many games are there?", "What is the dearest game?", "How many games are for PC?"], "answer": 0,
   "explain": "\"For each platform\" asks for one answer per platform. The other questions have one answer each."},
  {"type": "quiz", "predict": True, "ask": "Predict: the games are for PC, Console, Phone or Handheld. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT platform, COUNT(*)", "FROM games", "GROUP BY platform;"),
   "options": ["4", "1", "7", "1,000"], "answer": 0,
   "explain": "There are 4 platforms, so there are 4 groups and 4 summary rows. The query reads all 1,000 games, but shows one row for each group."},
  {"type": "quiz", "ask": "True or false? A summary row shows one game from the group.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A summary row sums up the whole group. The row Racing, 209 is about all 209 Racing games, not about one of them."},
  {"type": "fill", "ask": "Complete the query so it counts the games on each platform.",
   "code": L("SELECT platform, COUNT(*)", "FROM games", "GROUP BY [[platform]];"),
   "extra": ["COUNT(*)", "games", "price"],
   "explain": "\"On each platform\" tells you what to group by: the platform column."},
  {"type": "code", "title": "Your turn: change the group",
   "html": "<p>This query counts the games in each <strong>genre</strong>. Change it so it counts the games on each <strong>platform</strong>.</p><ul><li>You need to change two words.</li></ul>",
   "starter": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre;"),
   "hint": "Change genre to platform in the SELECT line and in the GROUP BY line.",
   "checks": [same("Shows the 4 platforms and their counts", "Show each platform and how many games it has."), rows(4, "Finds 4 rows", "There should be one row for each of the 4 platforms."), GB, RUNS],
   "solution": L("SELECT platform, COUNT(*)", "FROM games", "GROUP BY platform;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "group-by-count", "title": "GROUP BY with COUNT",
 "summary": "Write GROUP BY yourself, count each group, sort the groups, and meet the group for empty values.",
 "steps": [
  {"type": "learn", "title": "How GROUP BY works",
   "html": "<p><strong>GROUP BY</strong> puts rows with the same value together. It goes on its own line, after FROM.</p><!--term-->"
           "<p>COUNT is an <strong>aggregate function</strong>: it turns many rows into one answer. SUM, AVG, MIN and MAX are aggregate functions too. With GROUP BY, the function works on each group and gives one answer per group.</p><!--term-->",
   "terms": [T1["GROUP BY"], T1["Aggregate function"]],
   "image": img("sql2-group-by", ALT1["groupby"]),
   "code": L("SELECT genre,", "  COUNT(*) AS games", "FROM games", "GROUP BY genre;"),
   "after": "<ul><li>Try it and press Run.</li><li>AS gives the count a clear name.</li><li>Now take <code>genre,</code> out of the SELECT line and run it again. You see the 7 counts, but not which genre each one belongs to.</li></ul>",
   "cheat": [{"code": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre;", "say": "Counts the rows in each group."}]},
  {"type": "quiz", "ask": "Why should genre be in the SELECT line as well as in GROUP BY?",
   "options": ["So you can see which group each count belongs to", "Because COUNT(*) does not work without it", "So the games are sorted by price", "Because GROUP BY needs two columns"], "answer": 0,
   "explain": "The query runs without it, but the result is a list of numbers with no names."},
  {"type": "learn", "title": "Sort the groups",
   "html": "<p>Add <code>ORDER BY</code> after <code>GROUP BY</code> to sort the summary rows. You can sort by the count, using the name you gave it with AS.</p>"
           "<p>Add <code>LIMIT</code> as the last line to make a top list, just as you did in SQL Basic.</p>",
   "code": L("SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre", "ORDER BY total DESC;"),
   "after": "<ul><li>Try it and press Run.</li><li>Strategy is first with 210 games. Racing is next with 209.</li><li>Music is last, with only 1 game.</li></ul>",
   "cheat": [{"code": "GROUP BY genre\nORDER BY total DESC", "say": "Biggest groups first. total is the name given with AS."}]},
  {"type": "learn", "title": "The group with no name",
   "html": "<p>Some customers have no city. Their city is NULL, which means empty.</p>"
           "<p>GROUP BY puts all of these rows in one group, the <strong>NULL group</strong>. It gets a summary row like any other group.</p><!--term-->",
   "terms": [T1["NULL group"]],
   "code": L("SELECT city, COUNT(*)", "FROM customers", "GROUP BY city;"),
   "after": "<ul><li>Try it and press Run.</li><li>9 rows: 8 cities and one NULL row with 279 customers.</li><li>To leave that group out, add <code>WHERE city IS NOT NULL</code> before GROUP BY.</li></ul>",
   "cheat": [{"code": "WHERE city IS NOT NULL", "say": "Leaves out the empty values, so there is no NULL group."}],
   "remember": REM1[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: each order line has a quantity of 1, 2 or 3. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT quantity, COUNT(*)", "FROM order_items", "GROUP BY quantity;"),
   "options": ["3", "1", "6", "199,985"], "answer": 0,
   "explain": "There are 3 different quantities, so there are 3 groups. The biggest group is quantity 1, with 114,270 order lines."},
  {"type": "fill", "ask": "Complete the query so it counts the customers in each city, biggest first.",
   "code": L("SELECT city,", "  COUNT(*) AS total", "FROM customers", "[[GROUP BY]] city", "[[ORDER BY]] total DESC;"),
   "extra": ["SORT BY", "WHERE", "LIMIT"],
   "explain": "GROUP BY makes one row for each city. ORDER BY then sorts those rows by the count."},
  {"type": "code", "title": "Spot the bug: only one row",
   "html": "<p>This query should count the games in <strong>each genre</strong>. It runs, but it shows only one row. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT genre, COUNT(*)", "FROM games;"),
   "hint": "Without GROUP BY, COUNT counts the whole table. Add GROUP BY genre as the last line.",
   "checks": [same("Shows the 7 genres and their counts", "Show each genre and how many games it has."), GB, RUNS],
   "solution": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre;")},
  {"type": "code", "title": "Your turn: sold out games",
   "html": "<p>How many games are <strong>sold out</strong> in each genre? Show the <strong>genre</strong> and the count.</p><ul><li>A sold-out game has a stock of 0.</li><li>Put WHERE before GROUP BY.</li></ul>",
   "starter": L("-- Sold out in each genre"),
   "hint": "WHERE stock = 0, then GROUP BY genre;",
   "checks": [same("Shows the 6 genres with sold-out games", "Count only the games with a stock of 0, for each genre."), uses("WHERE", "Uses WHERE", "Choose the sold-out games with <code>WHERE</code>."), GB, RUNS],
   "solution": L("-- Sold out in each genre", "SELECT genre, COUNT(*)", "FROM games", "WHERE stock = 0", "GROUP BY genre;")},
  {"type": "code", "title": "Your turn: the 5 best customers",
   "html": "<p>Which customers have placed the most orders? Show the <strong>customer_id</strong> and the number of orders for the <strong>top 5</strong>.</p><ul><li>Use the orders table.</li><li>Put the biggest number first.</li><li>Use customer_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Top 5 customers"),
   "hint": "GROUP BY customer_id, then ORDER BY total DESC, customer_id, then LIMIT 5;",
   "checks": [same("Shows the 5 customers with the most orders", "Count the orders for each customer_id, biggest first, and keep 5 rows.", order=True), rows(5, "Finds 5 rows", "Keep 5 rows with <code>LIMIT 5</code>."), GB, RUNS],
   "solution": L("-- Top 5 customers", "SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id", "ORDER BY total DESC,", "  customer_id", "LIMIT 5;")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "group-totals", "title": "Totals and Averages for Each Group",
 "summary": "Use SUM, AVG, MIN and MAX with GROUP BY, and learn which columns can go in the SELECT line.",
 "steps": [
  {"type": "learn", "title": "SUM and AVG for each group",
   "html": "<p>Every aggregate function works with GROUP BY.</p>"
           "<p>A <strong>group total</strong> is SUM worked out for each group.</p><!--term-->"
           "<p>A <strong>group average</strong> is AVG worked out for each group. Use ROUND to keep 2 decimal places.</p><!--term-->",
   "terms": [T1["Group total"], T1["Group average"]],
   "image": img("sql2-group-totals", ALT1["totals"]),
   "code": L("SELECT platform,", "  SUM(stock) AS copies,", "  ROUND(AVG(price), 2)", "    AS average", "FROM games", "GROUP BY platform;"),
   "after": "<ul><li>Try it and press Run.</li><li>4 rows, with two answers for each platform.</li><li>PC games have the highest average price, 27.39. Console games have the lowest, 24.82.</li></ul>",
   "cheat": [{"code": "SUM(stock)", "say": "With GROUP BY: the total for each group."}, {"code": "ROUND(AVG(price), 2)", "say": "With GROUP BY: the average for each group, to 2 decimal places."}]},
  {"type": "quiz", "ask": "What does SUM(stock) give when the query has GROUP BY genre?",
   "options": ["One total for each genre", "One total for all the games", "The stock of every game", "How many genres there are"], "answer": 0,
   "explain": "The function works on one group at a time, so each genre gets its own total."},
  {"type": "learn", "title": "MIN and MAX for each group",
   "html": "<p>MIN gives the smallest value in each group, and MAX gives the biggest. Put commas between the functions to make a small report.</p>",
   "code": L("SELECT genre,", "  MIN(price) AS cheapest,", "  MAX(price) AS dearest", "FROM games", "GROUP BY genre;"),
   "after": "<ul><li>Try it and press Run.</li><li>The dearest Adventure game costs 99.99.</li><li>Music has the same number twice, because it has only one game.</li></ul>",
   "cheat": [{"code": "MIN(price), MAX(price)", "say": "With GROUP BY: the smallest and biggest in each group."}]},
  {"type": "learn", "title": "What can go in SELECT?",
   "html": "<p>The shop has 209 Racing games, but the result has only one Racing row. So which title should that row show? There is no good answer.</p>"
           "<p>SQLite does not stop you. It picks the title of <strong>one</strong> game in the group, and that is easy to misread. Many other databases stop with an error.</p>"
           "<p>So keep to this rule. In SELECT, use only the columns you grouped by, and aggregate functions.</p>",
   "code": L("SELECT genre, title,", "  COUNT(*)", "FROM games", "GROUP BY genre;"),
   "after": "<ul><li>Try it and press Run.</li><li>Each row shows one title, but the count is for the whole genre.</li><li>Take out <code>title,</code> and the result makes sense again.</li></ul>",
   "cheat": [{"code": "SELECT genre, SUM(stock)\nFROM games\nGROUP BY genre;", "say": "SELECT holds the grouped column and aggregate functions only."}],
   "remember": REM1[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: which genre is in the first row? Choose, then run the query to check.",
   "code": L("SELECT genre,", "  SUM(stock) AS copies", "FROM games", "GROUP BY genre", "ORDER BY copies DESC;"),
   "options": ["Racing", "Adventure", "Music", "Strategy"], "answer": 0,
   "explain": "DESC puts the biggest total first. Racing has 6,154 copies. Strategy has one more game than Racing, but fewer copies in stock."},
  {"type": "fill", "ask": "Complete the query for the average price in each genre.",
   "code": L("SELECT genre,", "  ROUND([[AVG]](price), 2)", "FROM games", "GROUP BY [[genre]];"),
   "extra": ["SUM", "price", "COUNT"],
   "explain": "AVG works out the average. GROUP BY genre gives one average for each genre."},
  {"type": "code", "title": "Spot the bug: the wrong group",
   "html": "<p>This query should show the total stock for each <strong>platform</strong>. It runs, but there are 7 rows, and there are only 4 platforms. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT platform, SUM(stock)", "FROM games", "GROUP BY genre;"),
   "hint": "The column in SELECT and the column in GROUP BY should match.",
   "checks": [same("Shows the total stock for the 4 platforms", "Show each platform and its total stock."), rows(4, "Finds 4 rows", "There should be one row for each of the 4 platforms."), GB, RUNS],
   "solution": L("SELECT platform, SUM(stock)", "FROM games", "GROUP BY platform;")},
  {"type": "code", "title": "Your turn: average price by genre",
   "html": "<p>Show each <strong>genre</strong> and its <strong>average price</strong>, with the dearest genre first.</p><ul><li>Round the average to 2 decimal places.</li><li>Name it <code>average</code>, and sort by that name.</li></ul>",
   "starter": L("-- Average price by genre"),
   "hint": "ROUND(AVG(price), 2) AS average, then GROUP BY genre, then ORDER BY average DESC;",
   "checks": [cols(["genre", "average"]), same("Shows the 7 genres, highest average first", "Show each genre with its average price to 2 decimal places, biggest first.", order=True), GB, RUNS],
   "solution": L("-- Average price by genre", "SELECT genre,", "  ROUND(AVG(price), 2)", "    AS average", "FROM games", "GROUP BY genre", "ORDER BY average DESC;")},
  {"type": "code", "title": "Your turn: the best-selling games",
   "html": "<p>Which games have sold the most copies? Show the <strong>game_id</strong> and the total <strong>quantity</strong> for the <strong>top 5</strong>.</p><ul><li>Use the order_items table.</li><li>Use game_id as the tie-breaker, smallest first.</li><li>You only see the id for now. Section 2 shows how to join tables and get the title too.</li></ul>",
   "starter": L("-- Top 5 best sellers"),
   "hint": "SUM(quantity) AS sold, then GROUP BY game_id, then ORDER BY sold DESC, game_id, then LIMIT 5;",
   "checks": [same("Shows the 5 best-selling games", "Add up the quantity for each game_id, biggest first, and keep 5 rows.", order=True), uses("SUM", "Uses SUM", "Add up the copies with <code>SUM(quantity)</code>."), GB, RUNS],
   "solution": L("-- Top 5 best sellers", "SELECT game_id,", "  SUM(quantity) AS sold", "FROM order_items", "GROUP BY game_id", "ORDER BY sold DESC,", "  game_id", "LIMIT 5;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "groups-inside-groups", "title": "Groups Inside Groups, and Months",
 "summary": "Group by two columns, group orders by month or year, and spot a year that is not complete.",
 "steps": [
  {"type": "learn", "title": "Group by two columns",
   "html": "<p>Write two columns after GROUP BY, with a comma between them. SQL makes one group for each <strong>pair</strong> of values found in the table.</p>"
           "<p>Each genre is split into platforms. A smaller group inside a group is a <strong>subgroup</strong>.</p><!--term-->",
   "terms": [T1["Subgroup"]],
   "image": img("sql2-subgroups", ALT1["subgroups"]),
   "code": L("SELECT genre, platform,", "  COUNT(*)", "FROM games", "GROUP BY genre, platform;"),
   "after": "<ul><li>Try it and press Run.</li><li>25 rows, one for each pair. There are 58 Racing games for PC.</li><li>Look for Music: it has only one row, because its one game is for Console.</li></ul>",
   "cheat": [{"code": "GROUP BY genre, platform", "say": "One row for each pair of genre and platform in the data."}]},
  {"type": "quiz", "ask": "7 genres and 4 platforms could make 28 pairs. Why does the result have only 25 rows?",
   "options": ["Music has games on only one platform", "GROUP BY shows 25 rows at most", "Three of the games have no price", "SQL joins small groups together"], "answer": 0,
   "explain": "SQL only makes groups for pairs that are in the table. Music has one game, for Console, so its other three pairs do not appear."},
  {"type": "learn", "title": "Group by month",
   "html": "<p>In SQL Basic you used <code>strftime</code> to take the month out of a date. You can group by the answer. This is how to <strong>group by month</strong>.</p><!--term-->"
           "<p>Give the month a name with AS, then use that name after GROUP BY.</p>"
           "<p>Use <code>'%Y-%m'</code>, so each month keeps its year. With <code>'%m'</code> alone, every January from every year goes into one group.</p>",
   "terms": [T1["Group by month"]],
   "image": img("sql2-months", ALT1["months"]),
   "code": L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*) AS total", "FROM orders", "GROUP BY month;"),
   "after": "<ul><li>Try it and press Run.</li><li>47 rows: one for each month from January 2023 to November 2026.</li><li>Change <code>'%Y-%m'</code> to <code>'%m'</code> and run it again. Now there are 12 rows, with all the years mixed.</li></ul>",
   "cheat": [{"code": "strftime('%Y-%m', order_date)", "say": "The year and month, such as 2025-12. Group by it for monthly totals."}]},
  {"type": "learn", "title": "Watch out for a part year",
   "html": "<p>Now group the orders by year. The total for 2026 looks low. Did the shop have a bad year?</p>"
           "<p>No. The orders in this data stop on 30 November 2026, so December is missing. 2026 is a <strong>part year</strong>, and it is not fair to compare it with a full year.</p><!--term-->",
   "terms": [T1["Part year"]],
   "code": L("SELECT", "  strftime('%Y',", "    order_date) AS year,", "  COUNT(*) AS total", "FROM orders", "GROUP BY year;"),
   "after": "<ul><li>Try it and press Run: 25,760 orders in 2025, and 23,316 in 2026.</li><li>To check a year, look at its last date with <code>MAX(order_date)</code>.</li></ul>",
   "cheat": [{"code": "strftime('%Y', order_date)", "say": "The year on its own. Check that each year is complete."}],
   "remember": REM1[4]},
  {"type": "quiz", "predict": True, "ask": "Predict: the orders run from January 2023 to November 2026. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT", "  strftime('%m',", "    order_date) AS month,", "  COUNT(*)", "FROM orders", "GROUP BY month;"),
   "options": ["12", "47", "4", "100,000"], "answer": 0,
   "explain": "'%m' keeps only the month number, 01 to 12, so there are 12 groups. January holds the orders from four different Januaries."},
  {"type": "fill", "ask": "Complete the query so it counts the customers who joined in each year.",
   "code": L("SELECT", "  strftime('[[%Y]]',", "    joined) AS year,", "  COUNT(*)", "FROM customers", "GROUP BY [[year]];"),
   "extra": ["%m", "joined", "COUNT(*)"],
   "explain": "%Y takes the year out of the date. The new column is called year, so you can group by that name."},
  {"type": "code", "title": "Spot the bug: the years are mixed",
   "html": "<p>This query should count the orders in <strong>each month of each year</strong>. It runs, but every January is in one group. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT", "  strftime('%m',", "    order_date) AS month,", "  COUNT(*)", "FROM orders", "GROUP BY month;"),
   "hint": "Keep the year with the month: '%Y-%m'",
   "checks": [same("Shows the 47 months, such as 2025-01", "Show each month with its year, such as 2025-01, and its number of orders."), rows(47, "Finds 47 rows", "There should be one row for each of the 47 months."), GB, RUNS],
   "solution": L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*)", "FROM orders", "GROUP BY month;")},
  {"type": "code", "title": "Your turn: stock by platform and genre",
   "html": "<p>Show the <strong>platform</strong>, the <strong>genre</strong> and the <strong>total stock</strong> for each pair.</p><ul><li>Show platform first, then genre, then the total.</li></ul>",
   "starter": L("-- Stock for each pair"),
   "hint": "SELECT platform, genre, SUM(stock), then FROM games, then GROUP BY platform, genre;",
   "checks": [same("Shows the 25 pairs and their stock", "Show the platform, the genre and the total stock for each pair."), uses("SUM", "Uses SUM", "Add up the stock with <code>SUM(stock)</code>."), GB, RUNS],
   "solution": L("-- Stock for each pair", "SELECT platform, genre,", "  SUM(stock)", "FROM games", "GROUP BY platform, genre;")},
  {"type": "code", "title": "Your turn: the months of 2025",
   "html": "<p>Count the orders in each month of <strong>2025</strong>. Show the month, such as <code>2025-01</code>, and the count.</p><ul><li>Use WHERE to keep only the orders from 2025.</li></ul>",
   "starter": L("-- Orders by month in 2025"),
   "hint": "WHERE order_date BETWEEN '2025-01-01' AND '2025-12-31', on the lines before GROUP BY.",
   "checks": [same("Shows the 12 months of 2025", "Show each month of 2025, such as 2025-01, and its number of orders."), rows(12, "Finds 12 rows", "There should be one row for each month of 2025."), GB, RUNS],
   "solution": L("-- Orders by month in 2025", "SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*)", "FROM orders", "WHERE order_date BETWEEN", "  '2025-01-01'", "  AND '2025-12-31'", "GROUP BY month;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "having", "title": "HAVING: Choosing Groups",
 "summary": "Keep only the groups that pass a test with HAVING, and know when to use WHERE instead.",
 "steps": [
  {"type": "learn", "title": "Filter the groups",
   "html": "<p>The owner asks: <em>which genres have more than 100 games?</em> This is not a test on one game. It is a test on a whole group, called a <strong>group filter</strong>.</p><!--term-->"
           "<p><strong>HAVING</strong> keeps only the groups that pass a test. It goes straight after GROUP BY.</p><!--term-->",
   "terms": [T1["Group filter"], T1["HAVING"]],
   "code": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre", "HAVING COUNT(*) > 100;"),
   "after": "<ul><li>Try it and press Run.</li><li>5 genres are left. Sport has 99 games and Music has 1, so they are left out.</li><li>Change 100 to 200. Now 3 genres are left.</li></ul>",
   "cheat": [{"code": "HAVING COUNT(*) > 100", "say": "Keeps only the groups with more than 100 rows."}]},
  {"type": "quiz", "ask": "Which line keeps only the cities with more than 2,450 customers?",
   "options": ["HAVING COUNT(*) > 2450", "WHERE COUNT(*) > 2450", "GROUP BY COUNT(*) > 2450", "LIMIT 2450"], "answer": 0,
   "explain": "The test is about the size of a group, so it goes in HAVING. COUNT cannot go in WHERE."},
  {"type": "learn", "title": "WHERE first, HAVING after",
   "html": "<p>You can use both in one query. They work at different times:</p>"
           "<ul><li><strong>WHERE</strong> filters the <strong>rows</strong>, before they are grouped.</li><li><strong>HAVING</strong> filters the <strong>groups</strong>, after they are made.</li></ul>"
           "<p>This query keeps the games under 10, groups them by genre, and then keeps the genres with at least 50 of those cheap games.</p>",
   "image": img("sql2-where-having", ALT1["having"]),
   "code": L("SELECT genre, COUNT(*)", "FROM games", "WHERE price < 10", "GROUP BY genre", "HAVING COUNT(*) >= 50;"),
   "after": "<ul><li>Try it and press Run.</li><li>2 rows: Racing has 53 cheap games and Strategy has 61.</li><li>Take out the HAVING line to see all 6 groups.</li></ul>",
   "cheat": [{"code": "WHERE price < 10", "say": "Filters rows, before grouping."}, {"code": "HAVING COUNT(*) >= 50", "say": "Filters groups, after grouping."}]},
  {"type": "learn", "title": "The order of the lines",
   "html": "<p>SQL only accepts the parts of a query in one order. This is the <strong>clause order</strong>.</p><!--term-->"
           "<p>You do not need every line in every query. Leave out the ones you do not use, but keep the rest in this order.</p>",
   "terms": [T1["Clause order"]],
   "image": img("sql2-clause-order", ALT1["order"]),
   "code": L("SELECT genre,", "  SUM(stock) AS copies", "FROM games", "WHERE price < 50", "GROUP BY genre", "HAVING copies > 3000", "ORDER BY copies DESC", "LIMIT 3;"),
   "after": "<ul><li>Try it and press Run. This query uses every line.</li><li>Move the HAVING line above GROUP BY and run it again. Read the yellow box, then move it back.</li></ul>",
   "cheat": [{"code": "WHERE, GROUP BY, HAVING,\nORDER BY, LIMIT", "say": "The order of the lines after FROM."}],
   "remember": REM1[5]},
  {"type": "quiz", "ask": "The owner wants the average price of PC games in each genre. Where does the test for PC go?",
   "options": ["In WHERE, because it is about each game", "In HAVING, because there are groups", "In ORDER BY, because it sorts the games", "In SELECT, because PC is a platform"], "answer": 0,
   "explain": "Each game is for PC or it is not, so this is a test on rows. WHERE removes the other games before the averages are worked out."},
  {"type": "quiz", "predict": True, "ask": "Predict: Adventure has 201 games, Racing has 209 and Strategy has 210. The other genres have fewer than 150. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre", "HAVING COUNT(*) > 201;"),
   "options": ["2", "3", "7", "1"], "answer": 0,
   "explain": "Only Racing and Strategy are left. Adventure has exactly 201, and 201 is not greater than 201. To keep it, use >= 201."},
  {"type": "fill", "ask": "Complete the query: count the PC games in each genre, and keep the genres with more than 50.",
   "code": L("SELECT genre, COUNT(*)", "FROM games", "[[WHERE]] platform = 'PC'", "GROUP BY genre", "[[HAVING]] COUNT(*) > 50;"),
   "extra": ["ORDER BY", "LIMIT", "AND"],
   "explain": "WHERE tests each game's platform. HAVING tests the size of each group."},
  {"type": "code", "title": "Spot the bug: COUNT in WHERE",
   "html": "<p>This query should show the genres with more than 200 games. It stops with an error. Press <strong>Run</strong>, read the yellow box, then fix the bug.</p>",
   "starter": L("SELECT genre, COUNT(*)", "FROM games", "WHERE COUNT(*) > 200", "GROUP BY genre;"),
   "hint": "A test on a group goes in HAVING, on the line after GROUP BY.",
   "checks": [same("Shows the 3 genres with more than 200 games", "Show the genres that have more than 200 games, with their counts."), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), RUNS],
   "solution": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre", "HAVING COUNT(*) > 200;")},
  {"type": "code", "title": "Your turn: lots of stock",
   "html": "<p>Show each <strong>genre</strong> and its <strong>total stock</strong>, but only the genres with more than <strong>5,000</strong> copies.</p><ul><li>Type 5000 with no comma.</li></ul>",
   "starter": L("-- Genres with lots of stock"),
   "hint": "GROUP BY genre, then HAVING SUM(stock) > 5000;",
   "checks": [same("Shows the 3 genres with over 5,000 copies", "Show the genres whose total stock is more than 5000, with their totals."), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), GB, RUNS],
   "solution": L("-- Genres with lots of stock", "SELECT genre, SUM(stock)", "FROM games", "GROUP BY genre", "HAVING SUM(stock) > 5000;")},
  {"type": "code", "title": "Your turn: rows and groups",
   "html": "<p>Look only at games that cost <strong>more than 30</strong>. Show each <strong>platform</strong> and how many of these games it has, but only the platforms with <strong>more than 70</strong> of them.</p><ul><li>One test is about each game. The other is about each group.</li></ul>",
   "starter": L("-- Dearer games by platform"),
   "hint": "WHERE price > 30, then GROUP BY platform, then HAVING COUNT(*) > 70;",
   "checks": [same("Shows the platforms with more than 70 games over 30", "Count the games over 30 on each platform, and keep the counts above 70."), uses("WHERE", "Uses WHERE", "Test the price of each game with <code>WHERE</code>."), uses("HAVING", "Uses HAVING", "Test the size of each group with <code>HAVING</code>."), RUNS],
   "solution": L("-- Dearer games by platform", "SELECT platform, COUNT(*)", "FROM games", "WHERE price > 30", "GROUP BY platform", "HAVING COUNT(*) > 70;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about GROUP BY and HAVING, then write the Shop by Numbers report.",
 "steps": [
  {"type": "learn", "title": "Section 1 review",
   "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer eight quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: a report called Shop by Numbers.</li></ol><p>Look at the picture to remember when WHERE and HAVING work.</p>",
   "image": img("sql2-where-having", ALT1["having"]), "remember": REM1[6]},
  {"type": "quiz", "ask": "What does GROUP BY city do?",
   "options": ["Makes one summary row for each city", "Sorts the rows by city", "Shows only rows that have a city", "Counts how many cities there are"], "answer": 0,
   "explain": "GROUP BY puts rows with the same city together, and the result has one row for each group."},
  {"type": "quiz", "ask": "True or false? HAVING filters groups after they are made.",
   "options": ["True", "False"], "answer": 0, "explain": "WHERE filters rows first. Then the groups are made. Then HAVING filters the groups."},
  {"type": "quiz", "ask": "Which of these is an aggregate function?",
   "options": ["SUM", "WHERE", "GROUP BY", "DESC"], "answer": 0, "explain": "SUM turns many rows into one answer. The others are keywords that shape the query."},
  {"type": "quiz", "ask": "Where does GROUP BY go?",
   "options": ["After WHERE and before HAVING", "Before FROM", "After ORDER BY", "Before WHERE"], "answer": 0,
   "explain": "The order is WHERE, GROUP BY, HAVING, ORDER BY, LIMIT."},
  {"type": "quiz", "ask": "What happens to rows where the grouped column is empty?",
   "options": ["They go into one group of their own, NULL", "They are left out of the result", "Each one makes a new group", "The query stops with an error"], "answer": 0,
   "explain": "All the empty values go into the NULL group. Use WHERE with IS NOT NULL to leave it out."},
  {"type": "quiz", "ask": "Which format groups orders by month and keeps the years apart?",
   "options": ["'%Y-%m'", "'%m'", "'%Y'", "'%d'"], "answer": 0, "explain": "'%Y-%m' gives values such as 2025-01. '%m' alone gives 01 for every January."},
  {"type": "quiz", "ask": "True or false? You can write WHERE SUM(stock) > 100.",
   "options": ["True", "False"], "answer": 1, "explain": "An aggregate function cannot go in WHERE. Use HAVING SUM(stock) > 100 after GROUP BY."},
  {"type": "quiz", "ask": "How many rows can GROUP BY genre, platform give?",
   "options": ["One for each pair found in the table", "Always 2", "One for each game", "One for each genre"], "answer": 0,
   "explain": "Each different pair of genre and platform is a group. Pairs that are not in the table do not appear."},
  {"type": "fill", "ask": "Complete the query for the average price on each platform.",
   "code": L("SELECT platform,", "  ROUND([[AVG]](price), 2)", "FROM games", "[[GROUP BY]] platform;"),
   "extra": ["ORDER BY", "MAX", "HAVING"], "explain": "AVG works out the average, and GROUP BY gives one for each platform."},
  {"type": "fill", "ask": "Complete the query for the customers with 17 or more orders.",
   "code": L("SELECT customer_id, COUNT(*)", "FROM orders", "GROUP BY [[customer_id]]", "[[HAVING]] COUNT(*) >= 17;"),
   "extra": ["WHERE", "order_id", "LIMIT"], "explain": "Group by the customer, then keep the groups with 17 or more rows."},
  {"type": "code", "title": "Shop by Numbers 1 of 6: games in each genre", "project": True,
   "html": "<p>Your project is a report for the shop owner. Each task is one line of the report.</p><p>How many games are in <strong>each genre</strong>? Show the genre and the count, with the <strong>biggest first</strong>.</p>",
   "starter": L("-- Report 1: genres"),
   "hint": "COUNT(*) AS total, then GROUP BY genre, then ORDER BY total DESC;",
   "checks": [same("Shows the 7 genres, biggest first", "Show each genre and its number of games, biggest first.", order=True), GB, RUNS],
   "solution": L("-- Report 1: genres", "SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre", "ORDER BY total DESC;")},
  {"type": "code", "title": "Shop by Numbers 2 of 6: average prices", "project": True,
   "html": "<p>What is the <strong>average price</strong> on each platform? Show the platform and the average.</p><ul><li>Round the average to 2 decimal places.</li></ul>",
   "starter": L("-- Report 2: average prices"),
   "hint": "ROUND(AVG(price), 2), then GROUP BY platform;",
   "checks": [same("Shows the 4 platforms and their average prices", "Show each platform and its average price to 2 decimal places."), GB, RUNS],
   "solution": L("-- Report 2: average prices", "SELECT platform,", "  ROUND(AVG(price), 2)", "FROM games", "GROUP BY platform;")},
  {"type": "code", "title": "Shop by Numbers 3 of 6: orders by year", "project": True,
   "html": "<p>How many orders were placed in <strong>each year</strong>? Show three columns: the <strong>year</strong>, the <strong>count</strong> and the <strong>last order date</strong> in that year.</p><ul><li>Use MAX(order_date) for the last date.</li><li>Which year is a part year? The last date tells you.</li></ul>",
   "starter": L("-- Report 3: orders by year"),
   "hint": "strftime('%Y', order_date) AS year, COUNT(*), MAX(order_date), then GROUP BY year;",
   "checks": [same("Shows the 4 years, their orders and last dates", "Show the year, the number of orders and the last order date."), uses("MAX", "Uses MAX", "Find the last date with <code>MAX(order_date)</code>."), GB, RUNS],
   "solution": L("-- Report 3: orders by year", "SELECT", "  strftime('%Y',", "    order_date) AS year,", "  COUNT(*),", "  MAX(order_date)", "FROM orders", "GROUP BY year;")},
  {"type": "code", "title": "Shop by Numbers 4 of 6: the busiest months", "project": True,
   "html": "<p>Which were the <strong>3 busiest months</strong>? Show the month, such as <code>2025-01</code>, and the number of orders, with the busiest first.</p>",
   "starter": L("-- Report 4: busiest months"),
   "hint": "Group by strftime('%Y-%m', order_date), sort by the count with DESC, then LIMIT 3;",
   "checks": [same("Shows the 3 busiest months", "Show the 3 months with the most orders, busiest first.", order=True), rows(3, "Finds 3 rows", "Keep 3 rows with <code>LIMIT 3</code>."), GB, RUNS],
   "solution": L("-- Report 4: busiest months", "SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*) AS total", "FROM orders", "GROUP BY month", "ORDER BY total DESC", "LIMIT 3;")},
  {"type": "code", "title": "Shop by Numbers 5 of 6: the big cities", "project": True,
   "html": "<p>Which <strong>cities</strong> have more than <strong>2,450</strong> customers? Show the city and the count.</p>",
   "starter": L("-- Report 5: big cities"),
   "hint": "GROUP BY city, then HAVING COUNT(*) > 2450;",
   "checks": [same("Shows the 6 cities with more than 2,450 customers", "Show the cities with more than 2450 customers, and their counts."), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), RUNS],
   "solution": L("-- Report 5: big cities", "SELECT city, COUNT(*)", "FROM customers", "GROUP BY city", "HAVING COUNT(*) > 2450;")},
  {"type": "code", "title": "Shop by Numbers 6 of 6: loyal customers", "project": True,
   "html": "<p>The owner wants to send a thank-you card to every customer with <strong>15 or more orders</strong>. Show the <strong>customer_id</strong> and the number of orders.</p><ul><li>Put the most orders first.</li><li>Use customer_id as the tie-breaker, smallest first.</li><li>Well done: that finishes the report!</li></ul>",
   "starter": L("-- Report 6: loyal customers"),
   "hint": "GROUP BY customer_id, then HAVING COUNT(*) >= 15, then ORDER BY total DESC, customer_id;",
   "checks": [same("Shows the 37 customers with 15 or more orders", "Show the customers with 15 or more orders, most orders first, then by customer_id.", order=True), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), RUNS],
   "solution": L("-- Report 6: loyal customers", "SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id", "HAVING COUNT(*) >= 15", "ORDER BY total DESC,", "  customer_id;")},
 ]})


def test():
    """Marked like js/sql-run.js but with Python's sqlite3 on the big data set (make_sql_section3.py test(), pointed at our lessons).
    Also runs every example in a learn step."""
    s3.lessons, s3.FACTS = lessons, FACTS
    bad, db = s3.test(), big_db()
    for les in lessons:
        for st in les["steps"]:
            if st["type"] == "learn" and st.get("code"):
                r = db.execute("\n".join(st["code"])).fetchall()
                print("  example", les["id"], "->", len(r), r[:3])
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
        sys.exit(1 if test() else 0)
    SC2.mkdir(parents=True, exist_ok=True)
    json.dump({"lessons": lessons}, open(SC2 / "section-1.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-1.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
