"""Builds content/sql-course-2/notes-6.json (SQL Intermediate Section 6 notes; key word cards, alt text and Remember points come from
make_sql2_section6.py). Run: python3 scripts/make_sql2_notes6.py
Same pattern as make_sql2_notes5.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section6 import T6, ALT6, REM6, SC2, MAX, L, drop, run, MESSY, SALES, PICKS, BASKET, BIN, CLUB, JOINED, PAIRS, SHOWJ, BANDS, SONGS, ADD, BACK, DEAR, PAID58, NEWSALE   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T6[n]["word"], "say": T6[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT6[key]}


def concept(id_, title, intro, names, steps, image, example, mistakes, rem, practice):
    return {"id": id_, "lesson": id_, "title": title, "intro": intro, "terms": terms(*names), "steps": steps, "images": [image],
            "example": {"title": example[0], "intro": example[1], "code": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM6[rem], "practice": practice}


TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"

concepts = [
 concept("messy-table-problems", "Problems in a messy table",
  "<p>When one table holds facts about different things, facts are written again and again. That causes an <strong>update problem</strong>, an <strong>insert problem</strong> and a <strong>delete problem</strong>.</p>",
  ["Update problem", "Insert problem", "Delete problem"],
  ["Read along one row and name each thing it is about.", "Look for facts that appear in more than one row.", "Ask: what happens if one copy changes?", "Ask: what is lost if a row is deleted?"],
  im("sql2-messy-table", "messy"),
  ("one change, two answers", TRY, L(*MESSY, "UPDATE sales", "SET city = 'Bayview'", "WHERE game = 'Puzzler';", *SALES), ["Only one of Vera's rows changed.", "The table now gives her two cities."]),
  [("UPDATE sales\nSET city = 'Bayview'\nWHERE customer = 'Vera'\n  AND game = 'Racer';", "Only one copy of the fact changes.", "UPDATE sales\nSET city = 'Bayview'\nWHERE customer = 'Vera';")], 1,
  [task("Easy", "Count the copies", "<p>How many rows hold the city <code>Hilltop</code>? Write a query that counts them.</p>",
        L(*MESSY, "-- Count the Hilltop rows"), L(*MESSY, "-- Count the Hilltop rows", "SELECT COUNT(*) FROM sales", "WHERE city = 'Hilltop';"), ["2", "Sofia and Jack each have one row."]),
   task("Medium", "Fix the whole fact", "<p>Sofia has moved to <strong>Bayview</strong>. Change her city, then show the table.</p>",
        L(*MESSY, "-- Sofia moves"), L(*MESSY, "-- Sofia moves", "UPDATE sales", "SET city = 'Bayview'", "WHERE customer = 'Sofia';", "SELECT city FROM sales", "WHERE customer = 'Sofia';"), ["Name the customer in WHERE, not one of her games."]),
   task("Challenge", "See the delete problem", "<p>Delete Sofia's sale. Then count how many rows still mention <code>Racer</code>.</p>",
        L(*MESSY, "-- Delete, then count"), L(*MESSY, "-- Delete, then count", "DELETE FROM sales", "WHERE customer = 'Sofia';", "SELECT COUNT(*) FROM sales", "WHERE game = 'Racer';"), ["1: Vera's row.", "If that row went too, the price of Racer would be lost."])]),

 concept("first-normal-form", "First normal form",
  "<p><strong>Normalisation</strong> tidies tables in steps. The first step is <strong>first normal form</strong>: one value in each cell, no <strong>repeating columns</strong>, and a key for every row.</p>",
  ["Normalisation", "First normal form (1NF)", "Repeating columns"],
  ["Find cells that hold a list.", "Find numbered columns, such as game1 and game2.", "Give each value a row of its own.", "Add a primary key."],
  im("sql2-first-normal-form", "nf1"),
  ("one game in each row", TRY, L(*PICKS, "INSERT INTO picks VALUES", "  (1, 'Ada', 'Racer 2'),", "  (2, 'Ada', 'Maze'),", "  (3, 'Ben', 'Racer');", "SELECT * FROM picks;"), ["3 rows, one value in each cell.", "pick_id is different in every row."]),
  [("player TEXT,\ngame1 TEXT,\ngame2 TEXT", "Numbered columns are repeating columns.", "pick_id INTEGER PRIMARY KEY,\nplayer TEXT,\ngame TEXT")], 2,
  [task("Easy", "Count one game", "<p>Add the rows <code>(1, 'Ada', 'Maze')</code> and <code>(2, 'Ben', 'Maze')</code> to picks. Then count the players of Maze.</p>",
        L(*PICKS, "-- Add, then count"), L(*PICKS, "-- Add, then count", "INSERT INTO picks VALUES", "  (1, 'Ada', 'Maze'),", "  (2, 'Ben', 'Maze');", "SELECT COUNT(*) FROM picks", "WHERE game = 'Maze';"), ["2", "With one value in each cell, = finds every player."]),
   task("Medium", "Keys must differ", "<p>This code stops with an error. Fix it, so that both rows go in.</p>",
        L(*PICKS, "INSERT INTO picks VALUES", "  (1, 'Ada', 'Maze'),", "  (1, 'Ada', 'Kart');", "SELECT game FROM picks;"),
        L(*PICKS, "INSERT INTO picks VALUES", "  (1, 'Ada', 'Maze'),", "  (2, 'Ada', 'Kart');", "SELECT game FROM picks;"), ["A primary key cannot repeat.", "Give the second row the key 2."], broken=True),
   task("Challenge", "Split a list", "<p>A cell held <code>Red, Blue</code> for Mia's hats. Make a table <strong>hats</strong> with <strong>hat_id</strong> (primary key), <strong>owner</strong> and <strong>colour</strong>. Add one row for each hat, then show the table.</p>",
        L(*drop("hats"), "-- Make hats"), L(*drop("hats"), "-- Make hats", "CREATE TABLE hats (", "  hat_id INTEGER", "    PRIMARY KEY,", "  owner TEXT,", "  colour TEXT", ");", "INSERT INTO hats VALUES", "  (1, 'Mia', 'Red'),", "  (2, 'Mia', 'Blue');", "SELECT * FROM hats;"), ["2 rows, one colour in each."])]),

 concept("second-and-third-normal-form", "Second and third normal form",
  "<p>A <strong>composite key</strong> uses two or more columns. In <strong>2NF</strong>, every other column depends on the whole key. In <strong>3NF</strong>, no column depends on another column that is not a key.</p>",
  ["Composite key", "Depends on", "Second normal form (2NF)", "Third normal form (3NF)"],
  ["Find the key of the table.", "For each other column, ask what it depends on.", "Only part of the key? Move it to a new table (2NF).", "A column that is not the key? Move it to a new table (3NF)."],
  im("sql2-second-normal-form", "nf2"),
  ("a key from two columns", TRY, L(*BASKET, *BIN, "SELECT * FROM basket", "WHERE order_no = 1;"), ["Order 1 has two games.", "The pair order_no and game_id is different in every row."]),
  [("order_no INTEGER PRIMARY KEY,\ngame_id INTEGER PRIMARY KEY", "A table has only one primary key.", "PRIMARY KEY (\n  order_no, game_id)"),
   ("PRIMARY KEY (a, b)\nwith a INTEGER", "SQLite lets NULL into a composite key.", "a INTEGER NOT NULL")], 3,
  [task("Easy", "Same game, new order", "<p>Add a row to the basket: order <strong>3</strong>, game <strong>5</strong>, <code>Maze</code>, quantity 4. Then count the rows with game 5.</p>",
        L(*BASKET, *BIN, "-- Add order 3"), L(*BASKET, *BIN, "-- Add order 3", "INSERT INTO basket VALUES", "  (3, 5, 'Maze', 4);", "SELECT COUNT(*) FROM basket", "WHERE game_id = 5;"), ["3", "The pair 3 and 5 is new, so it goes in."]),
   task("Medium", "The pair is used", "<p>This code stops with an error. Order 1 should have one more copy of game 5. Change the last line so that it runs.</p>",
        L(*BASKET, *BIN, "INSERT INTO basket VALUES", "  (1, 5, 'Maze', 1);", "SELECT quantity FROM basket;"),
        L(*BASKET, *BIN, "UPDATE basket", "SET quantity = 3", "WHERE order_no = 1", "  AND game_id = 5;", "SELECT quantity FROM basket;"), ["The pair 1 and 5 is used already.", "Use UPDATE to change the quantity to 3."], broken=True),
   task("Challenge", "Move the colour", "<p>Make a table <strong>houses</strong> with <strong>house</strong> (TEXT, primary key) and <strong>colour</strong>. Add Oak, green. Then show the table.</p>",
        L(*drop("houses"), "-- Make houses"), L(*drop("houses"), "-- Make houses", "CREATE TABLE houses (", "  house TEXT PRIMARY KEY,", "  colour TEXT", ");", "INSERT INTO houses VALUES", "  ('Oak', 'green');", "SELECT * FROM houses;"), ["The colour is now written once for each house."])]),

 concept("link-tables", "Link tables",
  "<p>A <strong>many-to-many</strong> link needs a <strong>link table</strong> with the keys of both tables. <strong>INSERT ... SELECT</strong> fills a table from a query.</p>",
  ["Many-to-many", "Link table", "INSERT ... SELECT"],
  ["Make the two main tables, each with a primary key.", "Make a third table with both keys as foreign keys.", "Make the pair its primary key.", "Add one row for each pair."],
  im("sql2-link-table", "link"),
  ("players and clubs", TRY, L(*CLUB, *JOINED, *PAIRS, *SHOWJ), ["joined holds three pairs.", "Two joins turn the numbers into names."]),
  [("INSERT INTO bargains\nVALUES\nSELECT title, price\nFROM games;", "INSERT ... SELECT has no VALUES.", "INSERT INTO bargains\nSELECT title, price\nFROM games;")], 4,
  [task("Easy", "One more pair", "<p>Ben joins the Art club. Add the pair, then count the rows in joined.</p>",
        L(*CLUB, *JOINED, *PAIRS, "-- Ben joins Art"), L(*CLUB, *JOINED, *PAIRS, "-- Ben joins Art", "INSERT INTO joined VALUES", "  (2, 2);", "SELECT COUNT(*) FROM joined;"), ["4"]),
   task("Medium", "No VALUES here", "<p>This code stops with an error. Fix it, so that it copies the PC games.</p>",
        L(*drop("pc"), "CREATE TABLE pc (title TEXT);", "INSERT INTO pc VALUES", "SELECT title FROM games", "WHERE platform = 'PC';", "SELECT COUNT(*) FROM pc;"),
        L(*drop("pc"), "CREATE TABLE pc (title TEXT);", "INSERT INTO pc", "SELECT title FROM games", "WHERE platform = 'PC';", "SELECT COUNT(*) FROM pc;"), ["Take out VALUES.", "7 PC games are copied."], broken=True),
   task("Challenge", "Who is in Chess?", "<p>Join joined to players, and show the names of the players in club <strong>1</strong> in A to Z order.</p>",
        L(*CLUB, *JOINED, *PAIRS, "-- Who is in club 1?"), L(*CLUB, *JOINED, *PAIRS, "-- Who is in club 1?", "SELECT p.name", "FROM joined AS j", "INNER JOIN players AS p", "ON j.player_id", "  = p.player_id", "WHERE j.club_id = 1", "ORDER BY p.name;"), ["2 rows: Ada and Ben."])]),

 concept("er-diagrams", "ER diagrams",
  "<p>An <strong>ER diagram</strong> shows entities as boxes, their <strong>attributes</strong> inside, and lines for the links. A <strong>crow's foot</strong> marks the many end.</p>",
  ["ER diagram", "Attribute", "Crow's foot"],
  ["Write a box for each entity.", "List the attributes and mark the primary key.", "Draw a line between linked boxes.", "Put the crow's foot at the many end, where the foreign key goes."],
  im("sql2-er-diagram", "er"),
  ("one band, many songs", TRY, L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "INSERT INTO songs VALUES", "  ('Sky', 1), ('Sea', 1);", "SELECT COUNT(*) FROM songs", "WHERE band_id = 1;"), ["songs is at the many end.", "Both songs hold band_id 1."]),
  [("bands holds song_id", "The key is at the wrong end, so a band could have one song only.", "songs holds band_id")], 5,
  [task("Easy", "One more song", "<p>Add the song <code>Sun</code> for band <strong>1</strong>. Then count the songs.</p>",
        L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "-- Add Sun"), L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "-- Add Sun", "INSERT INTO songs VALUES", "  ('Sun', 1);", "SELECT COUNT(*) FROM songs;"), ["1"]),
   task("Medium", "A band that is not there", "<p>This song points to a band that does not exist. Fix the number.</p>",
        L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "INSERT INTO songs VALUES", "  ('Sky', 9);", "SELECT band_id FROM songs;"),
        L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "INSERT INTO songs VALUES", "  ('Sky', 1);", "SELECT band_id FROM songs;"), ["The foreign key must match a band.", "Band 1 is the only one."], broken=True),
   task("Challenge", "Orders in the diagram", "<p>Follow the lines of the shop diagram: show the titles of the games in order <strong>58</strong>.</p>",
        L("-- Games in order 58"), L("-- Games in order 58", "SELECT g.title", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "WHERE i.order_id = 58;"), ["order_items links the order to games."])]),

 concept("price-paid", "Saving the price paid",
  "<p>Prices change. Store the <strong>price paid</strong> with each order item. It is a <strong>snapshot</strong>, so old totals stay the same.</p>",
  ["Price paid", "Snapshot"],
  ["Add a price_paid column to order_items.", "Fill old rows with the best price you know.", "Save the price with every new sale.", "Work out totals from price_paid."],
  im("sql2-price-paid", "price"),
  ("a total that stays", "<p>Click <strong>Try it</strong>, press <strong>Reset database</strong>, then press Run.</p>", L(*ADD, *BACK, *DEAR, *PAID58), ["The game is dearer, but order 58 is still 39.98."]),
  [("SUM(g.price * i.quantity)", "This uses today's price, so old totals move.", "SUM(price_paid * quantity)")], 6,
  [task("Easy", "Add the column", "<p>Add <strong>price_paid</strong> to order_items. Then count how many rows have a value.</p>",
        L("-- Add the column"), L("-- Add the column", *ADD, "SELECT COUNT(price_paid)", "FROM order_items;"), ["0: a new column is empty.", "Press Reset database before you run it again."]),
   task("Medium", "Name the right column", "<p>This total should use the price paid, but it stops with an error. Fix it.</p>",
        L(*ADD, *BACK, "SELECT SUM(", "  paid * quantity)", "FROM order_items", "WHERE order_id = 58;"),
        L(*ADD, *BACK, "SELECT SUM(", "  price_paid * quantity)", "FROM order_items", "WHERE order_id = 58;"), ["The column is called price_paid.", "Press Reset database first."], broken=True),
   task("Challenge", "A new sale", "<p>Order 61 is made for you. Add item <strong>151</strong>: 1 copy of game <strong>1</strong>, with the price taken from games. Then show the price_paid of item 151.</p>",
        L(*ADD, *NEWSALE, "-- Add item 151"), L(*ADD, *NEWSALE, "-- Add item 151", "INSERT INTO order_items", "SELECT 151, 61, 1, 1, price", "FROM games", "WHERE game_id = 1;", "SELECT price_paid", "FROM order_items", "WHERE item_id = 151;"), ["19.99, the price of Space Racer.", "Press Reset database before you run it again."])]),
]

notes = {"title": "Section 6 notes: Designing a Database",
         "summary": "Step-by-step notes for Section 6: problems in a messy table, first, second and third normal form, link tables, ER diagrams and saving the price paid, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says
SHOWS = {"Count the copies": [(2,)], "Fix the whole fact": [("Bayview",)], "See the delete problem": [(1,)], "Count one game": [(2,)], "Keys must differ": [("Maze",), ("Kart",)],
         "Split a list": [(1, "Mia", "Red"), (2, "Mia", "Blue")], "Same game, new order": [(3,)], "The pair is used": [(3,), (1,), (1,)], "Move the colour": [("Oak", "green")],
         "One more pair": [(4,)], "No VALUES here": [(7,)], "Who is in Chess?": [("Ada",), ("Ben",)], "One more song": [(1,)], "A band that is not there": [(1,)],
         "Orders in the diagram": None, "Add the column": [(0,)], "Name the right column": [(39.98,)], "A new sale": [(19.99,)]}


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, start, serr, _ = run(t["starter"])
            if err or not got or (SHOWS[t["title"]] is not None and got[1] != SHOWS[t["title"]]):
                bad += 1; print("SOLUTION", c["id"], t["title"], err, got)
            if t.pop("_broken", False) != bool(serr):
                bad += 1; print("BROKEN?", c["id"], t["title"], serr)
            if start and got and start[1] == got[1]:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
        _, got, err, every = run(c["example"]["code"])
        print("example", c["id"], err or [e[1] for e in every])
        bad += bool(err)
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-6.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-6.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
