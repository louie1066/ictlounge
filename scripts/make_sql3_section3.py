"""Builds content/sql-course-3/section-3.json (SQL Advanced, Section 3 Ranking with Windows). Run: python3 scripts/make_sql3_section3.py
Same pattern as make_sql3_section2.py. Lessons 1 to 4 use "shop-small" (set on section 3 in course.json); lessons 5 and 6 set "shop-large".
Diagrams: scripts/make_sql3_diagrams.py (section_3). Notes: scripts/make_sql3_notes3.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import (SMALL, LARGE, L, RUNS, same, need, quiz, predict, fill, task, step, builder, TRY,   # noqa: E402
                                test_lessons, check_lines, save)

ALT3 = {
    "over": "GROUP BY or OVER. The shop has 4 Adventure games: Moon Quest 49.99, Comet Explorers 24.99, Garden Rescue 7.99 and Tiny Quest 7.99. GROUP BY gives one row, with the average price 22.74. OVER keeps all 4 rows, and puts the average 22.74 beside each one.",
    "share": "Share of the total stock. The shop has 876 games in stock. Racing has 232, which is 26.5%. Puzzle has 165, 18.8%. Platform has 148, 16.9%. Strategy has 122, 13.9%. Adventure has 103, 11.8%. Sport has 101, 11.5%. Music has 5, 0.6%.",
    "partition": "One window for each genre. The Adventure rows are one partition, and each has the average 22.74. The Music row is a partition on its own, with the average 29.99. The Sport rows are one partition, and each has the average 28.99.",
    "number": "Number the rows. Five games cost 59.99: Cloud Run, Lava Builder, Neon Tactics, Ocean Maze and Tiny Dash. ORDER BY price DESC, title puts them in A to Z order, so they get the numbers 1 to 5. Garden Club costs 49.99 and gets number 6.",
    "ties": "Three ways to number the Sport games. Turbo Club sold 10 and is 1 in all three columns. Candy League and Garden Club both sold 8: ROW_NUMBER gives 2 and 3, RANK gives 2 and 2, and DENSE_RANK gives 2 and 2. Jungle Club sold 6: it gets 4, 4 and 3. Jungle League sold 2: it gets 5, 5 and 4.",
    "filter": "Why WHERE cannot see the place. In one query, SQL does FROM first, then WHERE, then OVER, so the place does not exist yet when WHERE runs. With a named step, the step called ranked makes the place first. Then the main query reads from ranked, and WHERE place is less than or equal to 3 works.",
    "top": "The top 3 in three genres. Racing has 3 rows: Ocean Dash 379, River Pilots 374 and Puppy Pilots 373. Sport has 4 rows, because of ties: Planet League and Volcano Club share place 1 with 367, and Garden League and Laser Club 2 share place 3 with 361. Music has 1 row, Drum Planet with 290, because it has only one game.",
    "tools": "Which tool do you need? For one row for each group, use GROUP BY. To keep every row and add a total or an average, use OVER. To number the rows with no repeats, use ROW_NUMBER. For places that can be shared, use RANK or DENSE_RANK.",
}

# Key word cards, as approved by Mark (23 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T3 = {c["word"]: c for c in [
    _c("Window function", "Works out a value from many rows, but keeps every row.", "AVG(price) OVER ()"),
    _c("OVER ()", "Empty brackets mean: use all the rows.", "SUM(stock) OVER ()", "OVER ()"),
    _c("Share of the total", "One part divided by the whole, as a percentage.", "stock * 100.0 / SUM(stock) OVER ()", "/ SUM(stock) OVER ()"),
    _c("PARTITION BY", "Splits the rows into groups for the window, but keeps every row.", "OVER (PARTITION BY genre)", "PARTITION BY genre"),
    _c("Partition", "One group of rows inside a window.", "all the Sport games"),
    _c("ROW_NUMBER()", "Numbers the rows 1, 2, 3, and never repeats a number.", "ROW_NUMBER() OVER (ORDER BY price DESC)", "ROW_NUMBER()"),
    _c("ORDER BY in OVER", "Decides which row gets number 1.", "OVER (ORDER BY price DESC)", "ORDER BY price DESC"),
    _c("Tie-breaker", "A second column that decides the order of equal rows.", "ORDER BY price DESC, title", "title"),
    _c("Tie", "Two or more rows with the same value.", "Candy League 8, Garden Club 8", "8"),
    _c("RANK()", "Gives equal rows the same place, then skips places.", "1, 2, 2, 4", "2, 2"),
    _c("DENSE_RANK()", "Gives equal rows the same place, and skips nothing.", "1, 2, 2, 3", "2, 2, 3"),
    _c("Gap", "A place that nobody gets, because of a tie.", "1, 2, 2, 4 (no 3)", "no 3"),
    _c("Filter a step", "Put the ranking in a named step, then use WHERE on that step.", "FROM ranked WHERE place <= 3", "WHERE place <= 3"),
    _c("Top 3 per group", "The best three rows from each group, not from the whole table.", "PARTITION BY genre ... place <= 3"),
]}

# Remember boxes, as approved by Mark (23 Dec 2026).
REM3 = {
    1: ["GROUP BY gives one row for each group. A window function keeps every row.", "Empty brackets, <code>OVER ()</code>, use all the rows.", "Multiply by <code>100.0</code>, not <code>100</code>, or SQLite cuts off the decimals."],
    2: ["PARTITION BY starts again for each group.", "Use it to compare one row with its own group, such as a price with the average for its genre.", "Put PARTITION BY inside the brackets after OVER."],
    3: ["ROW_NUMBER never repeats a number, even for a tie.", "Add a tie-breaker, so the numbers are the same every time.", "The ORDER BY in OVER gives the numbers. Add another ORDER BY at the end to sort the result."],
    4: ["ROW_NUMBER gives 1, 2, 3, 4. RANK gives 1, 2, 2, 4. DENSE_RANK gives 1, 2, 2, 3.", "Use RANK for a competition, where two people can share second place.", "RANK and DENSE_RANK need ORDER BY in OVER. Without it, every row gets place 1."],
    5: ["WHERE cannot use a window function, so rank in a named step first.", "Then write <code>WHERE place &lt;= 3</code> in the main query.", "With RANK, a tie can give you more than 3 rows in a group."],
    6: ["Use GROUP BY for one row per group, and OVER to keep every row.", "Use PARTITION BY to start again for each group.", "Choose what happens to a tie before you choose the function."],
}

# ---------- Code used more than once ----------


def window(func, order=None, by=None, name="place", comma=False):
    """A ranking column on short lines: RANK() OVER ( PARTITION BY ... ORDER BY ...) AS place"""
    lines = [f"    ORDER BY {order}"] if order else []
    if order and "," in order and len(lines[0]) > 26:   # a long ORDER BY goes on two lines, so it fits a phone inside a step too
        first, second = order.split(", ")
        lines = [f"    ORDER BY {first},", f"      {second}"]
    inside = ([f"    PARTITION BY {by}"] if by else []) + lines
    return [f"  {func}() OVER ("] + inside[:-1] + [inside[-1] + ")", f"    AS {name}" + ("," if comma else "")]


def sales(col="genre", last=True):
    """The step sales: how many copies of each game were sold, with its genre or platform"""
    return step("sales", L(f"SELECT g.title, g.{col},", "  SUM(i.quantity) AS sold", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY g.game_id,", f"  g.title, g.{col}"), last=last)


def ranked(col="genre", func="RANK", order="sold DESC", by=True):
    """The step ranked: the rows of sales with a place"""
    return step("ranked", L(f"SELECT {col}, title,", "  sold,", *window(func, order, col if by else None), "FROM sales"), first=False)


def top(col="genre", n=3, **more):
    return L(*sales(col, last=False), *ranked(col, **more), f"SELECT {col}, place,", "  title, sold", "FROM ranked", f"WHERE place <= {n}" if n > 1 else "WHERE place = 1", f"ORDER BY {col}, place,", "  title;")


def average(by=""):
    return L(f"  ROUND(AVG(price) OVER ({by}" + ("), 2)" if not by else ""), *(["    ), 2)"] if by else []), "    AS average")


GENREAVG = L("  ROUND(AVG(price) OVER (", "    PARTITION BY genre), 2)", "    AS average")
STOCKS = step("stocks", L("SELECT genre,", "  SUM(stock) AS total", "FROM games", "GROUP BY genre"))
SHARE = L("  ROUND(total * 100.0", "    / SUM(total) OVER (), 1)", "    AS share")
SPORT = L("FROM sales", "WHERE genre = 'Sport'")
OVER, PART = need("OVER"), need("PARTITION")
PRICE = "price DESC, title"

lessons = []
learn, lesson = builder(T3, ALT3, REM3, lessons)

# ---------- Lesson 1 ----------
lesson("keep-every-row-with-over", "Keep Every Row with OVER",
 "Put an average or a total beside every row, and work out each genre's share of the stock.",
 learn("One row, or every row?",
   "<p>GROUP BY can find an average price, but it squashes the rows into one row for each group. You cannot see the games any more.</p>"
   "<p>A <strong>window function</strong> finds the same average and keeps every row.</p><!--term--><p>To make one, write <strong>OVER ()</strong> after the function. The window is the set of rows that it looks at. Empty brackets mean all the rows.</p><!--term-->",
   ["Window function", "OVER ()"], pic=("sql3-over", "over"), code=L("SELECT title, price,", *average(), "FROM games;"),
   after=[TRY + ": 40 rows, one for each game.", "The average price, 26.34, is beside every game.", "There is no GROUP BY line. The word OVER makes the difference."],
   cheat=[("AVG(price) OVER ()", "Puts the average of all the rows beside every row.")]),
 learn("Compare each row with the average",
   "<p>Now the price and the average are on the same row, so you can subtract one from the other. Which games cost more than the average?</p>",
   code=L("SELECT title, price,", "  ROUND(price", "    - AVG(price) OVER (), 2)", "    AS difference", "FROM games", "WHERE platform = 'PC';"),
   after=[TRY + ": 7 rows. A minus sign means cheaper than the average.", "WHERE runs first. So this window has only the 7 PC games, and the average is the PC average.", "Take out the WHERE line, and the average is for all 40 games."],
   cheat=[("price - AVG(price) OVER ()", "How far each price is from the average.")]),
 learn("A share of the total",
   "<p>How much of the shop's stock is in Racing games? Divide the part by the whole, and multiply by 100. This is a <strong>share of the total</strong>.</p><!--term--><p>The step <code>stocks</code> gives one row for each genre. The window adds up those 7 rows.</p>",
   ["Share of the total"], pic=("sql3-share", "share"), code=L(*STOCKS, "SELECT genre, total,", *SHARE, "FROM stocks", "ORDER BY total DESC;"),
   after=[TRY + ". Racing has 26.5% of the stock.", "<code>SUM(total) OVER ()</code> is 876 on every row.", "Change <code>100.0</code> to <code>100</code>, and Racing shows 26.0. Both numbers are whole numbers then, so SQLite cuts off the decimals before it rounds. SQL Server does this too, but MySQL does not."],
   cheat=[("total * 100.0\n  / SUM(total) OVER ()", "Each row's share of the total, as a percentage.")], rem=1),
 quiz("What does OVER () do to the rows of a query?", ["It keeps them all, and adds a value beside each one", "It joins them into one row for each group", "It sorts them from biggest to smallest", "It removes the rows below the average"], "A window function looks at many rows, but it does not squash them."),
 quiz("Why is it better to multiply by 100.0 than by 100 here?", ["A whole number divided by a whole number loses its decimals", "100.0 is a bigger number than 100", "OVER works only with decimals", "ROUND cannot use whole numbers"], "In SQLite, 232 * 100 / 876 gives 26. With 100.0 it gives 26.48..., and ROUND can do its job."),
 predict("Predict: there are 40 games and 7 genres. How many rows will this query show?",
   L("SELECT title,", "  SUM(stock) OVER ()", "FROM games;"), ["40", "1", "7", "876"], "A window function keeps every row, so there is one row for each game. The number on each row is 876."),
 fill("Complete the query to show each game's stock beside the biggest stock of all.",
   L("SELECT title, stock,", "  [[MAX(stock)]]", "    [[OVER ()]] AS biggest", "FROM games;"), ["GROUP BY", "COUNT(*)", "ORDER BY"], "MAX finds the biggest number, and OVER () puts it beside every row."),
 task("Spot the bug: no decimals", "<p>This query should show each genre's share of the stock, rounded to 1 decimal place. Racing shows 26.0, but it should be 26.5. Fix it.</p>",
   L(*STOCKS, "SELECT genre,", "  ROUND(total * 100", "    / SUM(total) OVER (), 1)", "    AS share", "FROM stocks;"), "Both sides of the division are whole numbers. Change 100 to 100.0.",
   [same("Shows 7 genres with the right shares", "Multiply by 100.0, so the decimals are kept."), OVER, RUNS],
   L(*STOCKS, "SELECT genre,", *SHARE, "FROM stocks;")),
 task("Your turn: Racing stock", "<p>For each <strong>Racing</strong> game, show the <strong>title</strong>, its <strong>stock</strong> and the <strong>total stock</strong> of all the Racing games. Do not use GROUP BY.</p>",
   L("-- Racing stock"), "SELECT title, stock, SUM(stock) OVER () AS total FROM games WHERE genre = 'Racing';",
   [same("Shows 9 Racing games, with 232 beside each one", "Add up the stock with SUM and OVER (). Keep only the Racing games in WHERE."), OVER, RUNS],
   L("-- Racing stock", "SELECT title, stock,", "  SUM(stock) OVER ()", "    AS total", "FROM games", "WHERE genre = 'Racing';")),
 task("Your turn: share of the games", "<p>The step counts the games on each platform. Show each <strong>platform</strong> and its <strong>share</strong> of all the games, as a percentage rounded to <strong>1</strong> decimal place.</p>",
   L("-- Share of the games", *step("counts", L("SELECT platform,", "  COUNT(*) AS total", "FROM games", "GROUP BY platform")), "SELECT platform, total", "FROM counts;"), "Change the last SELECT. Use ROUND(total * 100.0 / SUM(total) OVER (), 1).",
   [same("Shows 4 platforms with the right shares", "Show the platform and total * 100.0 / SUM(total) OVER (), rounded to 1 decimal place."), OVER, RUNS],
   L("-- Share of the games", *step("counts", L("SELECT platform,", "  COUNT(*) AS total", "FROM games", "GROUP BY platform")), "SELECT platform,", *SHARE, "FROM counts;")))

# ---------- Lesson 2 ----------
lesson("a-window-for-each-group", "A Window for Each Group",
 "Use PARTITION BY to compare each game with the other games in its own genre.",
 learn("Start again for each genre",
   "<p>Is Garden Club dear? It costs 49.99, and the average game costs 26.34. But it is fairer to compare it with other Sport games.</p>"
   "<p><strong>PARTITION BY</strong> splits the window into groups. The function works out each group on its own.</p><!--term--><p>Each group is called a <strong>partition</strong>.</p><!--term-->",
   ["PARTITION BY", "Partition"], pic=("sql3-partition", "partition"), code=L("SELECT genre, title, price,", *GENREAVG, "FROM games", "ORDER BY genre, title;"),
   after=[TRY + ": 40 rows. The average changes when the genre changes.", "Every Sport game has the Sport average, 28.99.", "PARTITION BY goes inside the brackets after OVER."],
   cheat=[("AVG(price) OVER (\n  PARTITION BY genre)", "Puts the average of its own genre beside every row.")]),
 learn("Dear for its genre",
   "<p>Subtract the genre's average from the price. The biggest number is the game that is dearest for its genre.</p>",
   code=L("SELECT title, genre,", "  ROUND(price - AVG(price)", "    OVER (PARTITION BY genre),", "    2) AS difference", "FROM games", "ORDER BY difference DESC;"),
   after=[TRY + ". Look at the top row, then look for Drum Planet.", "Drum Planet is the only Music game, so it is the same as its own average, and the difference is 0.", "The last line can use the name <code>difference</code>, because sorting happens at the end."],
   cheat=[("price - AVG(price)\n  OVER (PARTITION BY genre)", "How far a price is from the average of its genre.")]),
 learn("Two windows in one query",
   "<p>Each function has its own OVER, so one query can have several windows. This one counts the games in the genre and finds the dearest price in the genre.</p>",
   code=L("SELECT title, genre,", "  COUNT(*) OVER (", "    PARTITION BY genre)", "    AS games,", "  MAX(price) OVER (", "    PARTITION BY genre)", "    AS dearest", "FROM games", "ORDER BY genre, title;"),
   after=[TRY + ". There are 4 Adventure games, and the dearest costs 49.99.", "You can use COUNT, SUM, AVG, MIN and MAX with OVER.", "You can also split by two columns: <code>PARTITION BY genre, platform</code>."],
   cheat=[("COUNT(*) OVER (\n  PARTITION BY genre)", "How many rows are in the same group.")], rem=2),
 quiz("Where does PARTITION BY go?", ["Inside the brackets after OVER", "On its own line after WHERE", "Before the name of the table", "At the end of the query"], "It describes the window, so it is part of OVER ( ... )."),
 quiz("What is the difference between GROUP BY genre and PARTITION BY genre?", ["GROUP BY gives one row for each genre, but PARTITION BY keeps every row", "GROUP BY keeps every row, but PARTITION BY gives one row for each genre", "GROUP BY works only with text columns, but PARTITION BY works with numbers", "GROUP BY makes a new table, but PARTITION BY deletes some of the rows"], "Both make groups. Only GROUP BY squashes them."),
 predict("Predict: Music has only one game, Drum Planet, and it costs 29.99. What average will its row show?",
   L("SELECT title,", "  AVG(price) OVER (", "    PARTITION BY genre)", "FROM games", "WHERE title = 'Drum Planet';"), ["29.99", "26.34", "0", "NULL"], "The partition has one row, so the average is that game's own price."),
 fill("Complete the query to show how many games are on the same platform.",
   L("SELECT title, platform,", "  COUNT(*) OVER (", "    [[PARTITION BY]]", "    [[platform]]) AS games", "FROM games;"), ["GROUP BY", "genre", "title"], "The window starts again for each platform."),
 task("Spot the bug: the same average", "<p>This query should show the average price of each game's <strong>own genre</strong>. Every row shows 26.34. Fix it.</p>",
   L("SELECT title, genre,", *average(), "FROM games;"), "The brackets after OVER are empty, so the window is all the games. Add PARTITION BY genre.",
   [same("Shows 40 games, each with the average for its genre", "Split the window by genre."), PART, RUNS],
   L("SELECT title, genre,", *GENREAVG, "FROM games;")),
 task("Your turn: stock on the platform", "<p>For every game, show the <strong>title</strong>, the <strong>platform</strong>, its <strong>stock</strong> and the <strong>total stock</strong> of all the games on that platform.</p>",
   L("-- Stock on the platform"), "SELECT title, platform, stock, SUM(stock) OVER (PARTITION BY platform) AS total FROM games;",
   [same("Shows 40 games, each with the total for its platform", "Add up the stock with SUM, and split the window by platform."), PART, RUNS],
   L("-- Stock on the platform", "SELECT title, platform, stock,", "  SUM(stock) OVER (", "    PARTITION BY platform)", "    AS total", "FROM games;")),
 task("Your turn: share of the genre", "<p>For every game, show the <strong>title</strong>, the <strong>genre</strong> and the game's <strong>share</strong> of the stock in its genre. Show a percentage rounded to <strong>1</strong> decimal place.</p>",
   L("-- Share of the genre"), "Use ROUND(stock * 100.0 / SUM(stock) OVER (PARTITION BY genre), 1).",
   [same("Shows 40 games with the right shares", "Divide stock * 100.0 by the total stock of the genre. Round to 1 decimal place."), PART, RUNS],
   L("-- Share of the genre", "SELECT title, genre,", "  ROUND(stock * 100.0", "    / SUM(stock) OVER (", "    PARTITION BY genre), 1)", "    AS share", "FROM games;")))

# ---------- Lesson 3 ----------
lesson("number-the-rows", "Number the Rows with ROW_NUMBER",
 "Give every row a number, choose which row is number 1, and start again for each group.",
 learn("Who is number 1?",
   "<p>A chart needs numbers: 1, 2, 3. <strong>ROW_NUMBER()</strong> makes them.</p><!--term--><p>The <strong>ORDER BY in OVER</strong> decides which row gets number 1. Here the dearest game comes first.</p><!--term-->",
   ["ROW_NUMBER()", "ORDER BY in OVER"], code=L("SELECT title, price,", *window("ROW_NUMBER", "price DESC"), "FROM games;"),
   after=[TRY + ": 40 games, with the numbers 1 to 40.", "The brackets of ROW_NUMBER() are empty, because it does not need a column.", "Five games cost 59.99, but each has its own number. Who should be first?"],
   cheat=[("ROW_NUMBER() OVER (\n  ORDER BY price DESC)", "Numbers the rows. The dearest is 1.")]),
 learn("Break the tie",
   "<p>When prices are equal, SQL can choose any order. The numbers could change if the data moves, or on another computer.</p><p>Add a second column as a <strong>tie-breaker</strong>. With <code>title</code>, equal prices go in A to Z order.</p><!--term-->",
   ["Tie-breaker"], pic=("sql3-row-number", "number"), code=L("SELECT title, price,", *window("ROW_NUMBER", PRICE), "FROM games;"),
   after=[TRY + ". Cloud Run is number 1, because C comes before L, N, O and T.", "The best tie-breaker has no repeats, such as title here, or a primary key."],
   cheat=[("ORDER BY price DESC, title", "Equal prices are put in A to Z order.")]),
 learn("Numbers and order are two jobs",
   "<p>The ORDER BY in OVER only gives the numbers. It does not promise the order of the result. To choose that order, add an ORDER BY at the <strong>end</strong>.</p>",
   code=L("SELECT title, price,", *window("ROW_NUMBER", PRICE), "FROM games", "ORDER BY title;"),
   after=[TRY + ". The list is in A to Z order, but the numbers still go by price.", "Bubble Dash is first in the list, and it is number 26 by price.", "Change the last line to <code>ORDER BY place</code> to show the chart in order."],
   cheat=[("ORDER BY place;", "Sorts the result by the numbers.")]),
 learn("Start again for each customer",
   "<p>PARTITION BY works here too. The numbers start again at 1 for each customer, so you can see their first order, their second order and so on.</p><p>Write PARTITION BY first, then ORDER BY.</p>",
   code=L("SELECT customer_id,", "  order_date,", *window("ROW_NUMBER", "order_date", "customer_id"), "FROM orders", "ORDER BY customer_id, place;"),
   after=[TRY + ". Customer 1 has 4 orders, so the numbers go from 1 to 4.", "Then customer 2 starts at 1 again.", "No customer has two orders on one day, so there are no ties here."],
   cheat=[("ROW_NUMBER() OVER (\n  PARTITION BY customer_id\n  ORDER BY order_date)", "Numbers each customer's orders from 1.")], rem=3),
 quiz("Two games have the same price. What does ROW_NUMBER do?", ["It gives them two different numbers", "It gives them the same number", "It leaves both of them out", "It stops with an error"], "ROW_NUMBER never repeats a number. A tie-breaker decides which one comes first."),
 quiz("You want the newest game to be number 1. What goes in the brackets after OVER?", ["ORDER BY release_date DESC", "ORDER BY release_date", "PARTITION BY release_date", "ORDER BY 1"], "DESC puts the latest date first, so the newest game gets number 1."),
 predict("Predict: Ben has 5 orders, the most of any customer. What will this query show?",
   L(*step("numbered", L("SELECT", *window("ROW_NUMBER", "order_date", "customer_id"), "FROM orders")), "SELECT MAX(place)", "FROM numbered;"), ["5", "60", "1", "24"], "The numbers start again for each customer, so the biggest number is the most orders by one customer."),
 fill("Complete the query to number the games in each genre, with the cheapest first.",
   L("SELECT genre, title,", "  ROW_NUMBER() OVER (", "    [[PARTITION BY genre]]", "    [[ORDER BY price, title]])", "    AS place", "FROM games;"), ["GROUP BY genre", "ORDER BY genre", "WHERE price"], "PARTITION BY comes first, and starts again for each genre. ORDER BY then puts the cheapest first."),
 task("Spot the bug: the oldest is first", "<p>This list should number the games by date, with the <strong>newest</strong> game as number 1. Fix it.</p>",
   L("SELECT title, release_date,", "  ROW_NUMBER() OVER (", "    ORDER BY release_date,", "      title)", "    AS place", "FROM games;"), "Dates sort from oldest to newest. Add DESC straight after release_date.",
   [same("Shows 40 games, and Lava Maze is number 1", "Put the latest release_date first. Keep title as the tie-breaker."), need("ROW_NUMBER"), RUNS],
   L("SELECT title, release_date,", "  ROW_NUMBER() OVER (", "    ORDER BY", "      release_date DESC,", "      title)", "    AS place", "FROM games;")),
 task("Your turn: a price list for each platform", "<p>Show the <strong>platform</strong>, the <strong>title</strong> and a <strong>number</strong> for every game. Start again at 1 for each platform. The dearest game is number 1, and equal prices go in A to Z order of title.</p>",
   L("-- A list for each platform"), "Use ROW_NUMBER() OVER (PARTITION BY platform ORDER BY price DESC, title).",
   [same("Shows 40 games, numbered inside each platform", "Split by platform, then order by price DESC, title."), need("ROW_NUMBER"), PART, RUNS],
   L("-- A list for each platform", "SELECT platform, title,", *window("ROW_NUMBER", PRICE, "platform"), "FROM games;")),
 task("Your turn: who joined first?", "<p>Number the customers in the order they <strong>joined</strong>, with the first person as number 1. Show the <strong>first name</strong> and the <strong>number</strong>. Show the list in <strong>A to Z</strong> order of first name.</p>",
   L("-- Who joined first?"), "Put ORDER BY joined inside OVER, and ORDER BY first_name at the end of the query.",
   [same("Shows 25 names in A to Z order, with the right numbers", "The numbers go by joined, but the list goes by first_name.", order=True), need("ROW_NUMBER"), RUNS],
   L("-- Who joined first?", "SELECT first_name,", *window("ROW_NUMBER", "joined"), "FROM customers", "ORDER BY first_name;")))

# ---------- Lesson 4 ----------
lesson("ranks-and-ties", "Ranks and Ties",
 "Give equal rows the same place with RANK and DENSE_RANK, and choose the right one for the job.",
 learn("Share a place",
   "<p>Candy League and Garden Club both sold 8 copies. This is a <strong>tie</strong>.</p><!--term--><p>ROW_NUMBER makes one of them 2 and the other 3, which is not fair.</p><p><strong>RANK()</strong> gives both of them place 2. Two games have used up places 2 and 3, so the next game is place 4.</p><!--term-->",
   ["Tie", "RANK()"], code=L(*sales(), "SELECT title, sold,", *window("RANK", "sold DESC"), *SPORT, "ORDER BY place, title;"),
   after=[TRY + ": the places are 1, 2, 2, 4 and 5.", "This is how places work in a race. If two people share second place, the next one is fourth.", "Do not add a tie-breaker with RANK. It would split the tie."],
   cheat=[("RANK() OVER (\n  ORDER BY sold DESC)", "Equal rows share a place: 1, 2, 2, 4.")]),
 learn("No gaps",
   "<p>With RANK there is no place 3. That is a <strong>gap</strong>.</p><!--term--><p><strong>DENSE_RANK()</strong> also shares places, but it leaves no gaps. The next game is place 3.</p><!--term--><p>This query shows all three functions side by side.</p>",
   ["Gap", "DENSE_RANK()"], pic=("sql3-ties", "ties"), code=L(*sales(), "SELECT title, sold,", *window("ROW_NUMBER", "sold DESC, title", name="row_no", comma=True), *window("RANK", "sold DESC", name="place", comma=True), *window("DENSE_RANK", "sold DESC", name="dense"), *SPORT, "ORDER BY row_no;"),
   after=[TRY + ", and read across the row for Jungle Club: 4, 4 and 3.", "RANK tells you how many games did better: place 4 means that 3 games sold more.", "DENSE_RANK tells you the level: Jungle Club has the third best number of sales."],
   cheat=[("DENSE_RANK() OVER (\n  ORDER BY sold DESC)", "Equal rows share a place, with no gaps: 1, 2, 2, 3.")], rem=4),
 learn("If you use MySQL or SQL Server",
   "<p>All three functions work in the same way in these databases. Look out for these points:</p>"
   "<ul><li><strong>MySQL:</strong> window functions need version 8 or later. RANK is a reserved word there, so do not call a column <code>rank</code>. This course uses <code>place</code>.</li>"
   "<li><strong>SQL Server:</strong> ROW_NUMBER, RANK and DENSE_RANK must have an ORDER BY in OVER. Without it, the query stops with an error.</li>"
   "<li><strong>SQLite</strong> (this course): with no ORDER BY in OVER, RANK runs, but every row gets place 1.</li></ul>"),
 quiz("In a race, two runners share first place. With RANK, what place does the next runner get?", ["3", "2", "1", "4"], "Two runners have used places 1 and 2, so the next one is third."),
 quiz("You want the numbers 1, 2, 2, 3 for four rows. Which function gives them?", ["DENSE_RANK", "RANK", "ROW_NUMBER", "COUNT"], "DENSE_RANK shares a place for the tie, and then goes on with no gap."),
 predict("Predict: the Strategy games sold 7, 7, 5, 5, 4 and 2. What place will Robot Tactics, with 4, get?",
   L(*sales(), "SELECT title, sold,", *window("RANK", "sold DESC"), "FROM sales", "WHERE genre = 'Strategy';"), ["5", "3", "4", "2"], "Four games sold more, so RANK gives place 5. DENSE_RANK would give place 3."),
 fill("Complete the query to rank the games by stock. Equal stocks share a place, and there are no gaps.",
   L("SELECT title, stock,", "  [[DENSE_RANK()]] OVER (", "    ORDER BY [[stock DESC]])", "    AS place", "FROM games;"), ["ROW_NUMBER()", "RANK()", "stock, title"], "DENSE_RANK leaves no gaps, and DESC puts the biggest stock first."),
 task("Spot the bug: not fair", "<p>Bubble Tactics and Ocean Tactics both sold 7, so they should share place 1. The next two games should share place 3. Fix the query.</p>",
   L(*sales(), "SELECT title, sold,", *window("ROW_NUMBER", "sold DESC, title"), "FROM sales", "WHERE genre = 'Strategy';"), "Use RANK in place of ROW_NUMBER. Then take out the tie-breaker, title.",
   [same("Shows the places 1, 1, 3, 3, 5 and 6", "Use RANK, and order by sold DESC only."), need("RANK"), RUNS],
   L(*sales(), "SELECT title, sold,", *window("RANK", "sold DESC"), "FROM sales", "WHERE genre = 'Strategy';")),
 task("Your turn: price levels", "<p>The shop wants to number its <strong>price levels</strong>. Every game at 59.99 is level 1, every game at the next price is level 2, and so on, with no gaps. Show the <strong>title</strong>, the <strong>price</strong> and the <strong>level</strong>.</p>",
   L("-- Price levels"), "No gaps means DENSE_RANK. Use DENSE_RANK() OVER (ORDER BY price DESC) AS level.",
   [same("Shows 40 games with the right levels", "Use DENSE_RANK, with the dearest price first."), need("DENSE_RANK"), RUNS],
   L("-- Price levels", "SELECT title, price,", *window("DENSE_RANK", "price DESC", name="level"), "FROM games;")),
 task("Your turn: the best customers", "<p>The step counts the orders of each customer. Show the <strong>customer_id</strong>, the <strong>total</strong> and the <strong>place</strong>. The customer with the most orders is place 1. Equal totals share a place, as in a race.</p>",
   L("-- The best customers", *step("counts", L("SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id")), "SELECT customer_id, total", "FROM counts;"), "As in a race means RANK. Add RANK() OVER (ORDER BY total DESC) AS place to the last SELECT.",
   [same("Shows 24 customers with the right places", "Use RANK, with the biggest total first."), need("RANK"), RUNS],
   L("-- The best customers", *step("counts", L("SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id")), "SELECT customer_id, total,", *window("RANK", "total DESC"), "FROM counts;")))

# ---------- Lesson 5 ----------
lesson("top-3-in-every-genre", "The Top 3 in Every Genre",
 "Rank the games inside each genre, then keep only the best three, using the big shop.",
 learn("WHERE cannot see the place",
   "<p>This lesson uses the big shop, with 1,000 games and 100,000 orders. You want the 3 dearest games, so you try WHERE.</p>",
   code=L("SELECT title, price,", *window("ROW_NUMBER", PRICE), "FROM games", "WHERE place <= 3;"), err="misuse of aliased window function place",
   after=[TRY + ", and read the yellow box.", "SQL does the WHERE line first, and works out the window after that.", "So when WHERE runs, there is no <code>place</code> to test."]),
 learn("Rank first, then filter",
   "<p>You know what to do when one job must finish before the next: use a named step. Rank the rows in the step, then <strong>filter the step</strong>.</p><!--term-->",
   ["Filter a step"], pic=("sql3-filter-step", "filter"), code=L(*step("ranked", L("SELECT title, price,", *window("ROW_NUMBER", PRICE), "FROM games")), "SELECT * FROM ranked", "WHERE place <= 3;"),
   after=[TRY + ": 3 rows.", "In the main query, <code>place</code> is an ordinary column.", "This works in MySQL and SQL Server too."],
   cheat=[("WITH ranked AS (\n  SELECT ..., RANK() OVER (...)\n    AS place\n  FROM ...)\nSELECT * FROM ranked\nWHERE place <= 3;", "Rank in a step, then filter the step.")]),
 learn("The top 3 in each genre",
   "<p>LIMIT 3 gives 3 rows from the whole table. For the <strong>top 3 per group</strong>, put PARTITION BY in the window. Then every genre has its own place 1, 2 and 3.</p><!--term--><p>There are two steps here: <code>sales</code> counts the copies sold, and <code>ranked</code> gives the places.</p>",
   ["Top 3 per group"], pic=("sql3-top-3", "top"), code=top(),
   after=[TRY + ": 21 rows from 7 genres.", "Sport has 4 rows, because two games share place 3.", "Music has 1 row, because the shop has only one Music game."],
   cheat=[("RANK() OVER (\n  PARTITION BY genre\n  ORDER BY sold DESC)\n    AS place", "Ranks the games inside each genre.")]),
 learn("Which three?",
   "<p>Each function gives a different top 3. There are 7 genres, and Music has only one game, so ROW_NUMBER gives 6 x 3 + 1 = 19 rows. The others give more, because of ties.</p>"
   "<ul><li><strong>ROW_NUMBER: 19 rows.</strong> Never more than 3 in a genre, but a tie is split.</li><li><strong>RANK: 21 rows.</strong> A tie is kept, as in a race.</li><li><strong>DENSE_RANK: 23 rows.</strong> The games with the 3 best sales numbers.</li></ul>",
   code=L(*sales(last=False), *ranked(func="DENSE_RANK"), "SELECT COUNT(*) FROM ranked", "WHERE place <= 3;"),
   after=[TRY + ": 23.", "Change DENSE_RANK to RANK, and then to ROW_NUMBER, to see 21 and 19.", "None of them is wrong. Decide what should happen to a tie, then choose."], rem=5),
 quiz("Why does WHERE place <= 3 stop with an error in the same query as the window?", ["WHERE runs before the window is worked out", "WHERE can test only text columns", "A place cannot be compared with a number", "The word place is a reserved word in SQL"], "The place does not exist yet. A named step makes it first."),
 quiz("Which query gives the top 3 in each genre?", ["Rank with PARTITION BY genre in a step, then keep places 1 to 3", "Sort by genre and by sales, then finish the query with LIMIT 3", "Group by genre in a step, then keep the genres with 3 games", "Rank with no PARTITION BY in a step, then keep places 1 to 3"], "PARTITION BY gives each genre its own places. LIMIT 3 gives only 3 rows in all."),
 predict("Predict: there are 7 genres. In Sport, two games share first place. No other genre has a tie for first. How many rows will this query count?",
   L(*sales(last=False), *ranked(), "SELECT COUNT(*) FROM ranked", "WHERE place = 1;"), ["8", "7", "1", "3"], "Six genres have one winner, and Sport has two, so 6 + 2 = 8."),
 fill("Complete the query to show the 2 dearest games on each platform.",
   L("WITH ranked AS (", "  SELECT platform, title,", "    ROW_NUMBER() OVER (", "      [[PARTITION BY platform]]", "      ORDER BY", "        price DESC, title)", "      AS place", "  FROM games)", "SELECT * FROM ranked", "[[WHERE place <= 2]];"), ["GROUP BY platform", "LIMIT 2", "HAVING place <= 2"], "The step ranks the games on each platform, and the main query keeps places 1 and 2."),
 task("Spot the bug: only three games", "<p>This query should show the top 3 in <strong>every genre</strong>. It shows only 3 games in all. Fix it.</p>",
   top(by=False), "The window has no PARTITION BY, so there is only one place 1. Add PARTITION BY genre above ORDER BY in the step called ranked.",
   [same("Shows 21 games, the top 3 in each genre", "Split the window by genre."), PART, RUNS], top()),
 task("Your turn: the top 2", "<p>The two steps are ready. Finish the query to show the <strong>genre</strong>, <strong>title</strong> and <strong>place</strong> of the games in places <strong>1 and 2</strong> in each genre.</p>",
   L("-- The top 2", *sales(last=False), *ranked(), "SELECT genre, title, place", "FROM ranked;"), "The place is an ordinary column now. Add WHERE place <= 2.",
   [same("Shows only places 1 and 2 in each genre", "Filter the step called ranked with WHERE."), PART, RUNS],
   L("-- The top 2", *sales(last=False), *ranked(), "SELECT genre, title, place", "FROM ranked", "WHERE place <= 2;")),
 task("Your turn: exactly three", "<p>A poster has room for <strong>exactly 3</strong> games from each <strong>platform</strong>. Choose the games with the most <strong>stock</strong>. Break ties with A to Z order of title. Show the <strong>platform</strong>, <strong>title</strong>, <strong>stock</strong> and <strong>place</strong>.</p>",
   L("-- Exactly three"), "Exactly 3 means ROW_NUMBER. In a step, use PARTITION BY platform ORDER BY stock DESC, title. Then keep the places up to 3.",
   [same("Shows 12 games, 3 for each platform", "Number the games in each platform by stock DESC, title, and keep places 1 to 3."), need("ROW_NUMBER"), PART, RUNS],
   L("-- Exactly three", *step("ranked", L("SELECT platform, title,", "  stock,", *window("ROW_NUMBER", "stock DESC, title", "platform"), "FROM games")), "SELECT * FROM ranked", "WHERE place <= 3;")), db=LARGE)

# ---------- Lesson 6 ----------
P = "The Pixel Charts {} of 6: {}"
MONEY = step("takings", L("SELECT g.platform, SUM(", "  g.price * i.quantity)", "  AS money", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY g.platform"))
YEARS = step("sales", L("SELECT g.title, strftime(", "  '%Y', o.order_date)", "  AS year,", "  SUM(i.quantity) AS sold", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "INNER JOIN orders AS o", "ON i.order_id = o.order_id", "GROUP BY year,", "  g.game_id, g.title"), last=False)
lesson("section-3-quiz-and-project", "Section 3 Quiz and Project: The Pixel Charts",
 "Check what you know about windows and ranks, then make six charts for the shop's website.",
 learn("Which tool do you need?",
   "<p>You now have two ways to work with groups, and three ways to number rows. Look at the picture, then try the quiz and the project.</p><p>Before you write a query, ask: do I want to keep every row? What should happen to a tie?</p>", pic=("sql3-window-tools", "tools"), rem=6),
 quiz("You want one row for each genre, with its number of games. What do you need?", ["GROUP BY", "PARTITION BY", "ROW_NUMBER", "OVER ()"], "One row for each group is the job of GROUP BY."),
 quiz("You want every game, with the number of games in its genre beside it. What do you need?", ["COUNT(*) OVER (PARTITION BY genre)", "COUNT(*) with GROUP BY genre", "ROW_NUMBER() OVER (ORDER BY genre)", "COUNT(DISTINCT genre)"], "The window keeps every row, and PARTITION BY counts each genre on its own."),
 quiz("A school gives prizes for the 3 best scores. Pupils with the same score share a place, and there are no gaps. What do you use?", ["DENSE_RANK", "ROW_NUMBER", "RANK", "LIMIT 3"], "DENSE_RANK shares places and leaves no gaps, so places 1 to 3 are the 3 best scores."),
 predict("Predict: there are 1,000 games in the big shop. How many rows will this query count?",
   L(*step("ranked", L("SELECT title,", *window("ROW_NUMBER", PRICE, "genre"), "FROM games")), "SELECT COUNT(*) FROM ranked;"), ["1000", "7", "21", "3"], "Numbering the rows does not remove any. There is no WHERE, so all 1,000 rows are there."),
 fill("Complete the query to find the newest game in each genre.",
   L("WITH ranked AS (", "  SELECT genre, title,", "    [[ROW_NUMBER()]] OVER (", "      PARTITION BY genre", "      ORDER BY", "        release_date DESC,", "        title) AS place", "  FROM games)", "SELECT genre, title", "[[FROM ranked]]", "WHERE place = 1;"), ["COUNT(*)", "FROM games", "GROUP BY"], "The step numbers the games from newest to oldest in each genre. The main query keeps number 1."),
 task(P.format(1, "platform shares"), "<p>The shop wants some charts for its website. Each task makes one of them.</p><p>Which platform takes the most money? Show each <strong>platform</strong>, the <strong>money</strong> it has taken (rounded to <strong>2</strong> decimal places) and its <strong>share</strong> of all the money (a percentage rounded to <strong>1</strong> decimal place). Put the most money first.</p>",
   L("-- Chart 1: platform shares"), "In a step, find SUM(g.price * i.quantity) AS money for each platform. Then use ROUND(money, 2) and ROUND(money * 100.0 / SUM(money) OVER (), 1).",
   [same("Shows 4 platforms with the money and the share, most money first", "Add up the money for each platform in a step. Then divide by SUM(money) OVER ().", order=True), OVER, RUNS],
   L("-- Chart 1: platform shares", *MONEY, "SELECT platform,", "  ROUND(money, 2) AS money,", "  ROUND(money * 100.0", "    / SUM(money) OVER (), 1)", "    AS share", "FROM takings", "ORDER BY share DESC;"), project=True),
 task(P.format(2, "the price check"), "<p>Is each <strong>Sport</strong> game dear or cheap? Show the <strong>title</strong>, the <strong>price</strong> and the <strong>difference</strong> between the price and the average price of the Sport games. Round the difference to <strong>2</strong> decimal places. A dear game should have a number above 0.</p>",
   L("-- Chart 2: the price check"), "Use WHERE genre = 'Sport' and ROUND(price - AVG(price) OVER (), 2).",
   [same("Shows 99 Sport games with the right differences", "Take the average of the Sport games away from each price, and round to 2 decimal places."), OVER, RUNS],
   L("-- Chart 2: the price check", "SELECT title, price,", "  ROUND(price", "    - AVG(price) OVER (), 2)", "    AS difference", "FROM games", "WHERE genre = 'Sport';"), project=True),
 task(P.format(3, "the top 10"), "<p>Make the main chart: the <strong>10</strong> games that sold the most copies. Show the <strong>place</strong>, the <strong>title</strong> and the number <strong>sold</strong>, with place 1 at the top.</p><ul><li>The step that counts the copies is ready for you.</li></ul>",
   L("-- Chart 3: the top 10", *sales(), "SELECT title, sold", "FROM sales;"), "Add ROW_NUMBER() OVER (ORDER BY sold DESC, title) AS place. End with ORDER BY place LIMIT 10.",
   [same("Shows 10 games in order, and Silver Run is place 1", "Give each game a place by sold DESC, sort by place, and keep 10 rows.", order=True), OVER, RUNS],
   L("-- Chart 3: the top 10", *sales(), "SELECT", *window("ROW_NUMBER", "sold DESC, title", comma=True), "  title, sold", "FROM sales", "ORDER BY place", "LIMIT 10;"), project=True),
 task(P.format(4, "the Sport chart"), "<p>The owner cannot decide how to show ties. For the <strong>Sport</strong> games, show the <strong>title</strong>, the number <strong>sold</strong>, the place with <strong>RANK</strong> and the place with <strong>DENSE_RANK</strong>. Put the best seller first. For the same number, use A to Z order of title. Show the first <strong>10</strong> rows.</p>",
   L("-- Chart 4: the Sport chart", *sales(), "SELECT title, sold", *SPORT, "ORDER BY sold DESC, title", "LIMIT 10;"), "Add two columns to the last SELECT: RANK() OVER (ORDER BY sold DESC) and DENSE_RANK() OVER (ORDER BY sold DESC).",
   [same("Shows 10 Sport games with both places", "Use sold DESC in both windows. Keep the last two lines as they are.", order=True), need("RANK"), need("DENSE_RANK"), RUNS],
   L("-- Chart 4: the Sport chart", *sales(), "SELECT title, sold,", *window("RANK", "sold DESC", comma=True), *window("DENSE_RANK", "sold DESC", name="dense"), *SPORT, "ORDER BY sold DESC, title", "LIMIT 10;"), project=True),
 task(P.format(5, "the top 3 on every platform"), "<p>Show the <strong>3 best sellers</strong> on each <strong>platform</strong>. If two games share a place, show them both, as in a race. Show the <strong>platform</strong>, the <strong>place</strong>, the <strong>title</strong> and the number <strong>sold</strong>.</p>",
   L("-- Chart 5: every platform", *sales("platform"), "SELECT * FROM sales;"), "Add a second step called ranked, with RANK() OVER (PARTITION BY platform ORDER BY sold DESC) AS place. Then keep the places up to 3.",
   [same("Shows 13 games, because PC has a tie for place 3", "Rank inside each platform in a step, and then keep places 1 to 3."), need("RANK"), PART, RUNS],
   L("-- Chart 5: every platform", *top("platform")), project=True),
 task(P.format(6, "the game of the year"), "<p>Which game sold the most copies in each <strong>year</strong>? Show the <strong>year</strong>, the <strong>title</strong> and the number <strong>sold</strong>. If two games share first place, show them both.</p><ul><li>The step gives the sales of each game in each year.</li><li>Well done: that is the last chart!</li></ul>",
   L("-- Chart 6: game of the year", *YEARS[:-1], YEARS[-1][:-1], "SELECT * FROM sales;"), "Add a step called ranked, with RANK() OVER (PARTITION BY year ORDER BY sold DESC) AS place. Then use WHERE place = 1.",
   [same("Shows 5 games, because 2024 has two winners", "Rank inside each year in a step, and then keep place 1."), need("RANK"), PART, RUNS],
   L("-- Chart 6: game of the year", *YEARS, *ranked("year"), "SELECT year, title, sold", "FROM ranked", "WHERE place = 1", "ORDER BY year, title;"), project=True), db=LARGE)

# Numbers the text states, checked by --test: (database, query, value)
_one = lambda code: " ".join(code).rstrip(";")   # noqa: E731
_top = lambda f: _one(L(*sales(last=False), *ranked(func=f), "SELECT COUNT(*) FROM ranked", "WHERE place <= 3"))   # noqa: E731
FACTS = [(SMALL, q, n) for q, n in [
    ("SELECT COUNT(*) FROM games", 40), ("SELECT ROUND(AVG(price), 2) FROM games", 26.34), ("SELECT SUM(stock) FROM games", 876), ("SELECT COUNT(*) FROM games WHERE platform = 'PC'", 7), ("SELECT COUNT(*) FROM games WHERE genre = 'Racing'", 9),
    ("SELECT SUM(stock) FROM games WHERE genre = 'Racing'", 232), ("SELECT 232 * 100 / 876", 26), ("SELECT ROUND(AVG(price), 2) FROM games WHERE genre = 'Sport'", 28.99), ("SELECT ROUND(AVG(price), 2) FROM games WHERE genre = 'Adventure'", 22.74),
    ("SELECT COUNT(*) FROM games WHERE price = 59.99", 5), ("SELECT COUNT(*) FROM games WHERE genre = 'Music'", 1), ("SELECT COUNT(*) FROM orders WHERE customer_id = 1", 4), ("SELECT COUNT(*) FROM (SELECT 1 FROM orders GROUP BY customer_id, order_date HAVING COUNT(*) > 1)", 0),
    ("SELECT place FROM (SELECT title, ROW_NUMBER() OVER (ORDER BY price DESC, title) AS place FROM games) WHERE title = 'Bubble Dash'", 26), ("SELECT MAX(p) FROM (SELECT RANK() OVER () AS p FROM games)", 1), ("SELECT title FROM games ORDER BY release_date DESC", "Lava Maze"),
    ("SELECT COUNT(DISTINCT title) FROM games", 40), ("SELECT COUNT(DISTINCT joined) FROM customers", 25), ("SELECT COUNT(DISTINCT first_name) FROM customers", 25), ("SELECT COUNT(DISTINCT customer_id) FROM orders", 24)]] + [(LARGE, q, n) for q, n in [
        ("SELECT COUNT(*) FROM games", 1000), ("SELECT COUNT(DISTINCT title) FROM games", 1000), ("SELECT COUNT(*) FROM orders", 100000), ("SELECT COUNT(*) FROM games WHERE genre = 'Music'", 1), ("SELECT COUNT(*) FROM games WHERE genre = 'Sport'", 99),
        (_top("ROW_NUMBER"), 19), (_top("RANK"), 21), (_top("DENSE_RANK"), 23)]]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, SMALL) else 0)
    save(lessons, 3)
