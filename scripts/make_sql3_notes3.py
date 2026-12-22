"""Builds content/sql-course-3/notes-3.json (SQL Advanced Section 3 notes; key word cards, alt text and Remember points come from
make_sql3_section3.py). Run: python3 scripts/make_sql3_notes3.py
Same pattern as make_sql3_notes2.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. Concepts use "shop-small"; the last one sets "shop-large"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import LARGE, SMALL, L, step   # noqa: E402
from make_sql3_section3 import T3, ALT3, REM3, PRICE, window, average, sales, ranked, top   # noqa: E402
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T3, ALT3, REM3)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
PUZZLE = L("FROM sales", "WHERE genre = 'Puzzle';")
CHEAP = step("ranked", L("SELECT genre, title, price,", *window("ROW_NUMBER", "price, title", "genre"), "FROM games"))

concepts = [
 concept("keep-every-row-with-over", "OVER and shares",
  "<p>A <strong>window function</strong> finds a total, an average or a count, and keeps every row. To make one, write <strong>OVER ()</strong> after the function. You can then compare each row with the total, or work out its <strong>share</strong>.</p>",
  ["Window function", "OVER ()", "Share of the total"],
  ["Write the columns you want to see.", "Add a function, such as SUM(stock) or AVG(price).", "Write OVER () straight after it, and give the column a name with AS.", "For a share, multiply the part by 100.0 and divide by SUM(...) OVER ().", "Use ROUND to tidy the answer."],
  [("sql3-over", "over"), ("sql3-share", "share")],
  ("each Puzzle game beside the Puzzle total", TRY + "<p>Then change Puzzle to Sport.</p>", L("SELECT title, stock,", "  SUM(stock) OVER ()", "    AS total", "FROM games", "WHERE genre = 'Puzzle';"),
   ["WHERE runs first, so the window has only the 6 Puzzle games.", "Every row shows the same total, 165."]),
  [("ROUND(AVG(price), 2) OVER ()", "OVER must come straight after AVG(price), not after ROUND.", "ROUND(AVG(price) OVER (), 2)"),
   ("total * 100\n  / SUM(total) OVER ()", "Whole numbers lose their decimals in SQLite.", "total * 100.0\n  / SUM(total) OVER ()")], 1,
  [task("Easy", "The biggest stock", "<p>Change this query, so that it shows the <strong>biggest</strong> stock beside each game, not the total.</p>", L("SELECT title, stock,", "  SUM(stock) OVER ()", "FROM games;"),
        L("SELECT title, stock,", "  MAX(stock) OVER ()", "FROM games;"), ["Only the name of the function changes."]),
   task("Medium", "OVER in the wrong place", "<p>This query should show the average price beside each game. It stops with an error. Fix it.</p>", L("SELECT title, price,", "  ROUND(AVG(price), 2)", "    OVER () AS average", "FROM games;"),
        L("SELECT title, price,", *average(), "FROM games;"), ["OVER belongs to AVG, so it goes inside the brackets of ROUND."], broken=True),
   task("Challenge", "Share of the customers", "<p>Show each <strong>city</strong>, and its <strong>share</strong> of the customers who have a city. Show a percentage rounded to 1 decimal place.</p>", L("-- Share of the customers"),
        L("-- Share of the customers", *step("cities", L("SELECT city,", "  COUNT(*) AS total", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city")), "SELECT city,", "  ROUND(total * 100.0", "    / SUM(total) OVER (), 1)", "    AS share", "FROM cities;"), ["Count the customers for each city in a step.", "Leave out the customers with no city in WHERE."])]),

 concept("a-window-for-each-group", "PARTITION BY",
  "<p><strong>PARTITION BY</strong> splits the window into groups. Each group is a <strong>partition</strong>, and the function starts again for each one. Use it to compare a row with the other rows in its own group.</p>",
  ["PARTITION BY", "Partition"],
  ["Write the function, then OVER and an opening bracket.", "Inside the bracket, write PARTITION BY and the column that makes the groups.", "Close the bracket, and name the column with AS.", "Sort by the same column, so that each group stays together."],
  ("sql3-partition", "partition"),
  ("games on the same platform", TRY + "<p>Then change platform to genre in all three places.</p>", L("SELECT platform, title,", "  COUNT(*) OVER (", "    PARTITION BY platform)", "    AS games", "FROM games", "ORDER BY platform, title;"),
   ["Every Console row shows 10, and every PC row shows 7.", "All 40 games are still in the list."]),
  [("AVG(price) OVER ()\n  PARTITION BY genre", "PARTITION BY is outside the brackets.", "AVG(price) OVER (\n  PARTITION BY genre)"),
   ("AVG(price) OVER (\n  GROUP BY genre)", "A window does not use GROUP BY.", "AVG(price) OVER (\n  PARTITION BY genre)")], 2,
  [task("Easy", "Cheapest in the genre", "<p>Change this query, so that it shows the <strong>cheapest</strong> price in each genre, not the dearest.</p>", L("SELECT title, genre,", "  MAX(price) OVER (", "    PARTITION BY genre)", "FROM games;"),
        L("SELECT title, genre,", "  MIN(price) OVER (", "    PARTITION BY genre)", "FROM games;"), ["MIN finds the smallest value."]),
   task("Medium", "The brackets are missing", "<p>This query should show the total stock for each genre beside every game. It stops with an error. Fix it.</p>", L("SELECT title, genre,", "  SUM(stock) OVER", "    PARTITION BY genre", "FROM games;"),
        L("SELECT title, genre,", "  SUM(stock) OVER (", "    PARTITION BY genre)", "FROM games;"), ["Put round brackets around PARTITION BY genre."], broken=True),
   task("Challenge", "Dearest in its genre", "<p>Show the <strong>genre</strong>, <strong>title</strong> and <strong>price</strong> of every game that has the <strong>highest price in its genre</strong>. Find the highest price with a window in a named step.</p>", L("-- Dearest in its genre"),
        L("-- Dearest in its genre", *step("prices", L("SELECT genre, title, price,", "  MAX(price) OVER (", "    PARTITION BY genre)", "    AS highest", "FROM games")), "SELECT genre, title, price", "FROM prices", "WHERE price = highest;"), ["In the step, put the highest price beside every game.", "In the main query, keep the rows where the two prices are equal.", "8 games: Strategy has two at 59.99."])]),

 concept("number-the-rows", "ROW_NUMBER",
  "<p><strong>ROW_NUMBER()</strong> numbers the rows 1, 2, 3 and never repeats a number. The <strong>ORDER BY in OVER</strong> decides which row is number 1. A <strong>tie-breaker</strong> decides the order of equal rows.</p>",
  ["ROW_NUMBER()", "ORDER BY in OVER", "Tie-breaker"],
  ["Write ROW_NUMBER() with empty brackets.", "Write OVER and an opening bracket.", "To start again for each group, write PARTITION BY and a column.", "Write ORDER BY, the column that decides the order, and a tie-breaker.", "At the end of the query, add an ORDER BY to sort the result."],
  ("sql3-row-number", "number"),
  ("number the PC games by price", TRY + "<p>Then take out DESC, and the cheapest game is number 1.</p>", L("SELECT title, price,", *window("ROW_NUMBER", PRICE), "FROM games", "WHERE platform = 'PC'", "ORDER BY place;"),
   ["WHERE keeps the 7 PC games, and then they are numbered.", "The last line sorts the result by the numbers."]),
  [("ROW_NUMBER OVER (\n  ORDER BY price)", "The empty brackets are missing.", "ROW_NUMBER() OVER (\n  ORDER BY price)"),
   ("OVER (ORDER BY price\n  PARTITION BY genre)", "PARTITION BY must come first.", "OVER (PARTITION BY genre\n  ORDER BY price)")], 3,
  [task("Easy", "Number by stock", "<p>Change this query, so that the game with the most <strong>stock</strong> is number 1. Keep title as the tie-breaker.</p>", L("SELECT title, stock,", *window("ROW_NUMBER", PRICE), "FROM games;"),
        L("SELECT title, stock,", *window("ROW_NUMBER", "stock DESC, title"), "FROM games;"), ["Change price to stock inside OVER."]),
   task("Medium", "Brackets after the name", "<p>This query should number the customers in A to Z order of first name. It stops with an error. Fix it.</p>", L("SELECT first_name,", "  ROW_NUMBER OVER (", "    ORDER BY first_name)", "FROM customers;"),
        L("SELECT first_name,", "  ROW_NUMBER() OVER (", "    ORDER BY first_name)", "FROM customers;"), ["ROW_NUMBER is a function, so it needs brackets, even empty ones."], broken=True),
   task("Challenge", "Newest order first", "<p>Number the orders of <strong>each customer</strong>, with their <strong>newest</strong> order as number 1. Show the customer_id, the order_date and the number.</p>", L("-- Newest order first"),
        L("-- Newest order first", "SELECT customer_id,", "  order_date,", *window("ROW_NUMBER", "order_date DESC", "customer_id"), "FROM orders;"), ["Start again for each customer with PARTITION BY.", "Use DESC to put the newest date first."])]),

 concept("ranks-and-ties", "RANK and DENSE_RANK",
  "<p>When two rows are equal, it is a <strong>tie</strong>. <strong>RANK()</strong> and <strong>DENSE_RANK()</strong> give equal rows the same place. After a tie, RANK leaves a <strong>gap</strong>. DENSE_RANK does not.</p>",
  ["Tie", "RANK()", "DENSE_RANK()", "Gap"],
  ["Decide what should happen to equal rows.", "For different numbers, use ROW_NUMBER with a tie-breaker.", "For places like a race (1, 2, 2, 4), use RANK.", "For levels with no gaps (1, 2, 2, 3), use DENSE_RANK.", "With RANK and DENSE_RANK, do not add a tie-breaker, because it splits the tie."],
  ("sql3-ties", "ties"),
  ("the Puzzle chart", TRY + "<p>Then change RANK to DENSE_RANK, and compare the places after the tie.</p>", L(*sales(), "SELECT title, sold,", *window("RANK", "sold DESC"), *PUZZLE),
   ["Bubble Tower and Frost Bakery both sold 9, so they share place 2.", "There is no place 3."]),
  [("RANK() OVER ()", "With no ORDER BY, every row gets place 1.", "RANK() OVER (\n  ORDER BY sold DESC)"),
   ("RANK(sold) OVER (\n  ORDER BY sold DESC)", "The brackets of RANK stay empty. The column goes in ORDER BY.", "RANK() OVER (\n  ORDER BY sold DESC)")], 4,
  [task("Easy", "No gaps, please", "<p>Change this query, so that there are <strong>no gaps</strong> in the places.</p>", L("SELECT title, price,", *window("RANK", "price DESC"), "FROM games;"),
        L("SELECT title, price,", *window("DENSE_RANK", "price DESC"), "FROM games;"), ["Change only the name of the function."]),
   task("Medium", "Everyone is first", "<p>This query should rank the PC games by stock, with the most stock first. Every game is place 1. Fix it.</p>", L("SELECT title, stock,", "  RANK() OVER () AS place", "FROM games", "WHERE platform = 'PC';"),
        L("SELECT title, stock,", *window("RANK", "stock DESC"), "FROM games", "WHERE platform = 'PC';"), ["The window does not say what to rank by.", "Put ORDER BY stock DESC in the brackets after OVER."]),
   task("Challenge", "Rank inside the genre", "<p>Rank the games by price <strong>inside each genre</strong>, with the dearest as place 1. Equal prices share a place, as in a race. Show the genre, title, price and place.</p>", L("-- Rank inside the genre"),
        L("-- Rank inside the genre", "SELECT genre, title, price,", *window("RANK", "price DESC", "genre"), "FROM games;"), ["As in a race means RANK.", "Use PARTITION BY genre, then ORDER BY price DESC."])]),

 concept("top-3-in-every-genre", "The top 3 in each group",
  "<p>WHERE runs before the window, so it cannot test a place. Rank the rows in a named step, then <strong>filter the step</strong>. With PARTITION BY in the step, you get the <strong>top 3 per group</strong>.</p>",
  ["Filter a step", "Top 3 per group"],
  ["If you need totals first, make a step for them, such as sales.", "Make a step called ranked, with the place in it.", "Use PARTITION BY for the group, and ORDER BY for the best first.", "In the main query, read from ranked.", "Write WHERE place <= 3."],
  [("sql3-filter-step", "filter"), ("sql3-top-3", "top")],
  ("the best seller in each genre", TRY + "<p>Then change <code>= 1</code> to <code>&lt;= 2</code>.</p>", top(n=1),
   ["The step sales counts the copies, and the step ranked gives the places.", "There are 8 rows, because two Sport games share place 1."]),
  [("SELECT title,\n  RANK() OVER (\n    ORDER BY price DESC)\n    AS place\nFROM games\nWHERE place <= 3;", "WHERE runs before the place is made.", "WITH ranked AS (\n  SELECT title,\n    RANK() OVER (\n      ORDER BY price DESC)\n      AS place\n  FROM games)\nSELECT * FROM ranked\nWHERE place <= 3;"),
   ("ORDER BY sold DESC\nLIMIT 3", "This gives 3 rows in all, not 3 for each genre.", "PARTITION BY genre\nORDER BY sold DESC")], 5,
  [task("Easy", "The top 5", "<p>Change this query, so that it shows places 1 to <strong>5</strong> in each genre.</p>", top(), top(n=5), ["Change only the number in WHERE."]),
   task("Medium", "WHERE is too early", "<p>This query should show the 5 games with the most stock. It stops with an error. Fix it with a named step.</p>", L("SELECT title, stock,", *window("ROW_NUMBER", "stock DESC, title"), "FROM games", "WHERE place <= 5;"),
        L(*step("ranked", L("SELECT title, stock,", *window("ROW_NUMBER", "stock DESC, title"), "FROM games")), "SELECT * FROM ranked", "WHERE place <= 5;"), ["Put everything above the WHERE line in WITH ranked AS ( ... ).", "The main query is SELECT * FROM ranked, with the WHERE line."], broken=True),
   task("Challenge", "The cheapest in each genre", "<p>Show <strong>one</strong> game for each genre: the <strong>cheapest</strong>. If prices are equal, take the first title in A to Z order. Show the genre, title and price.</p>", L("-- The cheapest in each genre"),
        L("-- The cheapest in each genre", *CHEAP, "SELECT genre, title, price", "FROM ranked", "WHERE place = 1;"), ["Exactly one for each genre means ROW_NUMBER with a tie-breaker.", "Cheapest first means no DESC."])], db=LARGE),
]

notes = {"title": "Section 3 notes: Ranking with Windows",
         "summary": "Step-by-step notes for Section 3: OVER and shares, PARTITION BY, ROW_NUMBER, RANK and DENSE_RANK, and the top 3 in each group, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"The biggest stock": 40, "OVER in the wrong place": 40, "Share of the customers": None, "Cheapest in the genre": 40, "The brackets are missing": 40, "Dearest in its genre": 8, "Number by stock": 40, "Brackets after the name": 25,
         "Newest order first": 60, "No gaps, please": 40, "Everyone is first": 7, "Rank inside the genre": 40, "The top 5": None, "WHERE is too early": 5, "The cheapest in each genre": 7}

if __name__ == "__main__":
    if check(concepts, SHOWS, SMALL):
        sys.exit(1)
    save_notes(notes, 3)
