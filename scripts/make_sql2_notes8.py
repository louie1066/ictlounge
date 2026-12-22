"""Builds content/sql-course-2/notes-8.json (SQL Intermediate Section 8 notes; key word cards, alt text and Remember points come from
make_sql2_section8.py). Run: python3 scripts/make_sql2_notes8.py
Same pattern as make_sql2_notes7.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. The first three concepts set "db": "shop-large"."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section8 import (T8, ALT8, REM8, SC2, MAX, L, LARGE, SMALL, use, run, drop, deep, end, LEFTI, TOI, TOG, EMPTY, TOC, NOI, CHAIN, COPIES, EACH, RALL,   # noqa: E402
                                RVIEW, RREPORT)
from make_sql_notes4 import task   # noqa: E402


def concept(id_, title, intro, names, steps, pic, example, mistakes, rem, practice, db=None):
    return {"id": id_, "lesson": id_, "title": title, **({"db": db} if db else {}), "intro": intro, "terms": [{"term": T8[n]["word"], "say": T8[n]["say"]} for n in names], "steps": steps,
            "images": [{"src": f"sql-course-2/{pic[0]}.svg", "alt": ALT8[pic[1]]}],
            "example": {"title": example[0], "intro": example[1], "code": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM8[rem], "practice": practice}


TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
LINES = L("SELECT order_id,", "  COUNT(*) AS lines", "FROM order_items", "GROUP BY order_id")
CITYSTEP = L("SELECT c.customer_id,", "  COUNT(o.order_id) AS n", "FROM customers AS c", "LEFT JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", "WHERE c.city = 'Oakport'", "GROUP BY c.customer_id")
PC = L("SELECT ROUND(SUM(", "  g.price * i.quantity), 2)", "  AS money", *CHAIN, "WHERE c.city = 'Oakport'", "  AND g.platform = 'PC';")
SONGS = L("DROP TABLE IF EXISTS", "  list_songs;", *drop("songs", "lists"), "CREATE TABLE lists (", "  list_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL", ");", "CREATE TABLE songs (", "  song_id INTEGER", "    PRIMARY KEY,", "  title TEXT NOT NULL,",
          "  seconds INTEGER", "    CHECK (seconds > 0)", ");")
SLINK = L("CREATE TABLE list_songs (", "  list_id INTEGER NOT NULL", "    REFERENCES lists(list_id),", "  song_id INTEGER NOT NULL", "    REFERENCES songs(song_id),", "  PRIMARY KEY (", "    list_id, song_id)", ");")
SFILL = L("INSERT INTO lists VALUES", "  (1, 'Study'), (2, 'Run');", "INSERT INTO songs VALUES", "  (1, 'Blue Sky', 200),", "  (2, 'Fast Lane', 180);", "INSERT INTO list_songs VALUES", "  (1, 1), (2, 1), (2, 2);")

concepts = [
 concept("plan-a-bigger-case", "Planning a bigger case",
  "<p>Start with the <strong>grain</strong>: what does one row of the answer stand for? Then build the query from small <strong>step queries</strong>, and do a <strong>cross-check</strong> at the end.</p>",
  ["Grain", "Step query", "Cross-check"],
  ["Say what one row of the answer stands for.", "List the tables, and the keys that join them.", "Write a step query and run it.", "Put it in FROM, in brackets, with a short name.", "Find the answer again in a second way."],
  ("sql2-case-plan", "plan"),
  ("the average number of copies in an order", TRY, L("SELECT ROUND(AVG(copies), 1)", "FROM (", *deep(COPIES), ") AS t;"), ["The step query gives one row for each order.", "The outer query gives one row for the whole shop.", "To test the step query, run only the lines inside the brackets."]),
  [("FROM (\n  SELECT ... ;\n) AS t", "There is no semicolon inside the brackets.", "FROM (\n  SELECT ...\n) AS t;"),
   ("SELECT COUNT(*)\nFROM orders AS o\nINNER JOIN order_items AS i", "This counts order lines, not orders.", "SELECT COUNT(\n  DISTINCT o.order_id)")], 1,
  [task("Easy", "What is one row?", "<p>Show the number of order lines in each order, for the first <strong>5</strong> orders. One row is one order.</p>", L("-- Lines in each order"), L("-- Lines in each order", *end(LINES + L("ORDER BY order_id", "LIMIT 5"))), ["Group order_items by order_id.", "Order 4 has 2 lines."]),
   task("Medium", "A semicolon too many", "<p>This code stops with an error. Fix it, so that it shows the biggest number of lines in one order.</p>",
        L("SELECT MAX(lines)", "FROM (", *deep(end(LINES)), ") AS t;"), L("SELECT MAX(lines)", "FROM (", *deep(LINES), ") AS t;"), ["Take out the semicolon after order_id.", "The step query must finish at the bracket."], broken=True),
   task("Challenge", "Check it twice", "<p>1,853 customers have never ordered. Cross-check it: in one query, take the number of different customers in <code>orders</code> away from the number of <code>customers</code>.</p>",
        L("-- Customers who never ordered"), L("-- Customers who never ordered", "SELECT COUNT(*) - (", "  SELECT COUNT(", "    DISTINCT customer_id)", "  FROM orders)", "FROM customers;"), ["20,000 customers take away 18,147 who have ordered.", "The two ways agree."])], db=LARGE),

 concept("case-1-the-empty-orders", "Finding what is missing",
  "<p>LEFT JOIN with IS NULL finds rows that have no match. Add other tables one at a time. When the data cannot give an exact answer, make an <strong>estimate</strong>.</p>",
  ["Estimate"],
  ["Start from the table that has all the rows.", "LEFT JOIN the table that may have no match.", "Keep the rows where its key IS NULL.", "Join one more table, and count the rows again.", "If you estimate, say how."],
  ("sql2-empty-orders", "empty"),
  ("empty orders in Stonehaven", TRY, L("SELECT o.order_date,", "  c.first_name", *EMPTY, *TOC, *NOI, "  AND c.city = 'Stonehaven'", "ORDER BY o.order_date;"), ["There are 9 rows, one for each empty order.", "The LEFT JOIN comes first, then the INNER JOIN for the name."]),
  [("WHERE i.order_id = NULL", "Nothing is equal to NULL, so this finds no rows.", "WHERE i.order_id IS NULL"),
   ("SELECT 7 / 2;", "Two whole numbers give a whole number, 3.", "SELECT 7 / 2.0;")], 2,
  [task("Easy", "The first and the last", "<p>Show the date of the first empty order and the date of the last one, in one row.</p>", L("-- First and last empty order"), L("-- First and last empty order", "SELECT MIN(o.order_date),", "  MAX(o.order_date)", *EMPTY, *end(NOI)), ["Use MIN and MAX on the empty orders.", "5 January 2023 and 17 August 2025."]),
   task("Medium", "Which order_id?", "<p>This code stops with an error, because two tables have the column. Fix it, so that it counts the empty orders.</p>",
        L("SELECT COUNT(*)", *EMPTY, "WHERE order_id IS NULL;"), L("SELECT COUNT(*)", *EMPTY, *end(NOI)), ["Write i.order_id, the column from order_items."], broken=True),
   task("Challenge", "Missing copies", "<p>Estimate how many <strong>copies</strong> were missing from the 35 empty orders. Multiply 35 by the average number of copies in an order, and round to a whole number.</p>",
        L("-- Step query", *end(COPIES)), L("-- Estimate", "SELECT ROUND(", "  35 * AVG(copies))", "FROM (", *deep(COPIES), ") AS t;"), ["The step query gives the copies in each order.", "This is an estimate, not a fact."])], db=LARGE),

 concept("case-2-where-to-open-a-shop", "Comparing groups fairly",
  "<p>A big total can just mean a big group. For a <strong>fair comparison</strong>, use an average, and decide who counts. LEFT JOIN from customers includes the people who bought nothing.</p>",
  ["Fair comparison"],
  ["Ask if the groups are the same size.", "Write a step query with one row for each customer.", "Use LEFT JOIN and COALESCE, so that nobody is lost.", "Find the average for each group.", "Look at the gap before you decide."],
  ("sql2-fair-comparison", "fair"),
  ("the average for one city", TRY, L("SELECT ROUND(AVG(spent), 2)", "FROM (", *deep(EACH), ") AS t", "WHERE city = 'Oakport';"), ["The answer is 411.97 for each customer in Oakport.", "Customers with no orders count as 0."]),
  [("FROM customers AS c\nINNER JOIN orders AS o", "This loses the customers with no orders.", "FROM customers AS c\nLEFT JOIN orders AS o"),
   ("AVG(spent)", "If spent can be NULL, AVG skips those customers.", "AVG(COALESCE(spent, 0))")], 3,
  [task("Easy", "Orders for each customer", "<p>What is the average number of orders for each customer in <strong>Oakport</strong>, including those with none? The step query is written for you. Round to 2 decimal places.</p>",
        L("-- Step query", *end(CITYSTEP)), L("-- Average orders", "SELECT ROUND(AVG(n), 2)", "FROM (", *deep(CITYSTEP), ") AS t;"), ["Put the step query in FROM.", "COUNT(o.order_id) gives 0 for a customer with no orders."]),
   task("Medium", "A name for the money", "<p>This code stops with an error, because the average of <code>spend</code> does not exist. Read the step query and fix it.</p>",
        L("SELECT ROUND(AVG(spend), 2)", "FROM (", *deep(EACH), ") AS t", "WHERE city = 'Hillcrest';"), L("SELECT ROUND(AVG(spent), 2)", "FROM (", *deep(EACH), ") AS t", "WHERE city = 'Hillcrest';"), ["The step query calls the column spent."], broken=True),
   task("Challenge", "PC games in Oakport", "<p>How much money have <strong>PC</strong> games brought in from <strong>Oakport</strong>? Show one number, rounded to 2 decimal places.</p>", L("-- PC money from Oakport"), L("-- PC money from Oakport", *PC), ["Four tables: customers, orders, order_items and games.", "Two tests in WHERE, one for the city and one for the platform."])], db=LARGE),

 concept("design-your-own-database", "Building your own database",
  "<p>Draw the plan, build the parents and then the link table. Do a <strong>rule test</strong> with a bad row. A <strong>sample report</strong> shows that the design works.</p>",
  ["Rule test", "Sample report"],
  ["Draw the tables, keys and links.", "Create the parent tables, then the link table.", "Add rules: NOT NULL, UNIQUE, CHECK and foreign keys.", "Fill the parents, then the link table, in a transaction.", "Try a bad row.", "Save the join as a view, and write a report."],
  ("sql2-own-database", "own"),
  ("the recipe database", TRY, L(*RALL, *RVIEW, *RREPORT), ["Three tables, a view and a report.", "Eggs and flour are each in 2 recipes.", "The DROP lines let you run the code again."]),
  [("INSERT INTO list_songs ...\nINSERT INTO songs ...", "The song is not there yet, so the foreign key refuses the row.", "INSERT INTO songs ...\nINSERT INTO list_songs ..."),
   ("song1 TEXT, song2 TEXT", "Numbered columns break first normal form.", "list_id INTEGER,\nsong_id INTEGER")], 4,
  [task("Easy", "The link table", "<p>The tables <strong>lists</strong> and <strong>songs</strong> are made for you. Make the link table <strong>list_songs</strong> with <strong>list_id</strong> and <strong>song_id</strong>, and one key on the pair. Then add song 1 to list 1, and show the link table.</p>",
        L(*SONGS, "INSERT INTO lists", "VALUES (1, 'Study');", "INSERT INTO songs", "VALUES (1, 'Blue Sky', 200);", "-- Make list_songs"),
        L(*SONGS, "INSERT INTO lists", "VALUES (1, 'Study');", "INSERT INTO songs", "VALUES (1, 'Blue Sky', 200);", "-- Make list_songs", *SLINK, "INSERT INTO list_songs", "VALUES (1, 1);", "SELECT * FROM list_songs;"), ["Each column references its own parent table.", "PRIMARY KEY (list_id, song_id) goes last."]),
   task("Medium", "The rule that says no", "<p>This code stops with an error, because a rule refuses one song. Give the song 210 seconds, and count the songs.</p>",
        L(*SONGS, "INSERT INTO songs", "VALUES (1, 'Blue Sky', 0);", "SELECT COUNT(*) FROM songs;"), L(*SONGS, "INSERT INTO songs", "VALUES (1, 'Blue Sky', 210);", "SELECT COUNT(*) FROM songs;"), ["CHECK (seconds > 0) refuses 0.", "The rule did its job."], broken=True),
   task("Challenge", "Minutes in each list", "<p>The three tables are made and filled. Show the <strong>name</strong> of each list and its total <strong>seconds</strong>, with the longest first.</p>",
        L(*SONGS, *SLINK, *SFILL, "-- Seconds in each list"),
        L(*SONGS, *SLINK, *SFILL, "-- Seconds in each list", "SELECT l.name,", "  SUM(s.seconds) AS total", "FROM lists AS l", "INNER JOIN list_songs AS x", "ON l.list_id = x.list_id", "INNER JOIN songs AS s", "ON x.song_id = s.song_id", "GROUP BY l.list_id, l.name", "ORDER BY total DESC;"), ["Go through the link table.", "Run has 380 seconds and Study has 200."])]),
]

notes = {"title": "Section 8 notes: Final Project: Shop Detective 2",
         "summary": "Step-by-step notes for Section 8: planning a big query in small steps, finding missing rows, comparing groups fairly and building your own linked database, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (None: printed, to read by eye)
SHOWS = {"What is one row?": 5, "Check it twice": [(1853,)], "The first and the last": [("2023-01-05", "2025-08-17")], "Which order_id?": [(35,)], "The link table": [(1, 1)], "The rule that says no": [(1,)],
         "Minutes in each list": [("Run", 380), ("Study", 200)]}


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        use(c.get("db") or SMALL)
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, start, serr, _ = run(t["starter"])
            want = SHOWS.get(t["title"])
            ok = bool(got) and bool(got[1]) and (want is None or (len(got[1]) == want if isinstance(want, int) else got[1] == want))
            if err or not ok:
                bad += 1; print("SOLUTION", c["id"], t["title"], err, got)
            if want is None:
                print("  shows", t["title"], got and got[1][:5])
            if t.pop("_broken", False) != bool(serr):
                bad += 1; print("BROKEN?", c["id"], t["title"], serr)
            if start and got and start[1] == got[1]:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
        _, got, err, every = run(c["example"]["code"])
        print("example", c["id"], err or [e[1][:9] for e in every])
        bad += bool(err)
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-8.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-8.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
