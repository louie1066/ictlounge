"""Builds content/sql-course-2/section-6.json (SQL Intermediate, Section 6 Designing a Database). Run: python3 scripts/make_sql2_section6.py
Same pattern and checker as make_sql2_section5.py, on "shop-small-fk". Most lessons make their own small tables, each starting with
DROP TABLE IF EXISTS (child table first), so code can be run again.
Diagrams: scripts/make_sql2_diagrams.py (section_6). Notes: scripts/make_sql2_notes6.py reuses T6, ALT6, REM6 and the tables below.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql2_section5 as s5   # noqa: E402
from make_sql2_section5 import L, MAX, SC2, RUNS, same, uses, peek, img, need, refuses, drop, run, fk_db, whole, state   # noqa: E402,F401

ALT6 = {
    "messy": "One messy table with the columns customer, city, game and price. Vera is in two rows, with the city Lakeside in both. Changing one of them to Bayview is an update problem. A new game with no buyer cannot be added properly, which is an insert problem. Deleting Jack's only row also loses the Maze game and its price, which is a delete problem.",
    "nf1": "First normal form. Before: Vera's row holds the list Racer, Puzzler in one cell. After: two rows, Vera with Racer and Vera with Puzzler, so each cell holds one value.",
    "nf2": "Second normal form. A table has the key order_no and game_id, and the columns title and quantity. The title depends only on game_id, which is part of the key. So the title moves to a titles table, and the order lines keep order_no, game_id and quantity.",
    "nf3": "Third normal form. An orders table has order_no, buyer and city. The city depends on the buyer, not on the order number. So the city moves to a buyers table, and each order keeps only the buyer.",
    "link": "Many-to-many. Three players and two clubs. Ada is in both clubs, and the Chess club has two players. A link table called joined holds one row for each pair: player 1 and club 1, player 1 and club 2, player 2 and club 1.",
    "er": "An ER diagram of the shop. Four boxes, customers, orders, order_items and games, each listing its main attributes. Lines join them. A crow's foot marks the many end: at orders, and at order_items from both orders and games.",
    "price": "Saving the price paid. A game costs 19.99 when it is sold, and the order saves price_paid 19.99. Later the game's price in the games table changes to 24.99. The order still shows 19.99.",
    "project": "The project: one signups table with repeated names and phone numbers is split into three tidy tables, players, events and the link table entries.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML.
_c = lambda word, say, eg: {"word": word, "say": say, "eg": eg, "mark": eg}
T6 = {c["word"]: c for c in [
    _c("Update problem", "A fact is changed in one row but missed in another. Also called an update anomaly.", "Vera: Bayview, Vera: Lakeside"),
    _c("Insert problem", "You cannot add one fact without another. Also called an insert anomaly.", "new game, no customer yet"),
    _c("Delete problem", "Deleting one fact loses another. Also called a delete anomaly.", "delete Jack, lose his game"),
    _c("Normalisation", "Splitting messy tables into tidy ones, step by step.", "1NF, 2NF, 3NF"),
    _c("First normal form (1NF)", "One value in each cell, no repeating columns, and a key for every row.", "one game in each row"),
    _c("Repeating columns", "Numbered columns that hold the same kind of fact.", "game1, game2, game3"),
    _c("Composite key", "A primary key made from two or more columns.", "PRIMARY KEY (order_id, game_id)"),
    _c("Depends on", "If you know one value, you can look up the other.", "game_id gives title"),
    _c("Second normal form (2NF)", "1NF, and every other column depends on the whole key.", "title moves to games"),
    _c("Third normal form (3NF)", "2NF, and no column depends on another column that is not a key.", "city moves to customers"),
    _c("Many-to-many", "Many rows in one table match many rows in another.", "games and orders"),
    _c("Link table", "A table that joins two others by holding both their keys.", "order_items"),
    _c("INSERT ... SELECT", "Adds the rows that a query finds.", "INSERT INTO players SELECT ..."),
    _c("ER diagram", "A picture of the tables and the links between them. ER means entity relationship.", "customers, orders"),
    _c("Attribute", "A fact about an entity. It becomes a column.", "first_name"),
    _c("Crow's foot", 'The three-pronged mark at the "many" end of a line.', "customers —&lt; orders"),
    _c("Price paid", "The price on the day of the sale, stored with the sale.", "price_paid REAL"),
    _c("Snapshot", "A copy of a value, kept as it was at that moment.", "19.99 on 1 December"),
]}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM6 = {
    1: ["Store each fact in one place only.", "A messy table causes trouble when you add, change or delete a row.", "If one table is about two different things, split it."],
    2: ["Put one value in each cell, not a list.", "Do not use numbered columns such as game1, game2 and game3. Use more rows.", "Give every row a primary key."],
    3: ["2NF: every other column depends on the whole key, not on part of it.", "A 1NF table whose only key is one column is already in 2NF.",
        "3NF: no column depends on another column that is not a key.", "In SQLite, add NOT NULL to each column of a composite key, because NULL can get in."],
    4: ["A many-to-many link needs a third table.", "The link table holds a foreign key to each of the other two tables.",
        "A composite key stops the same pair being added twice.", "Facts about the pair, such as quantity, go in the link table."],
    5: ["Each box is a table, and each line is a link.", 'The crow\'s foot goes at the "many" end, where the foreign key is.', "Draw the diagram before you write CREATE TABLE."],
    6: ["The price in games is today's price. It can change.", "Save the price paid in order_items when the sale is made.",
        "This is not duplicate data. Today's price and the price paid are two different facts."],
    7: ["1NF: one value in each cell. 2NF: the whole key. 3NF: nothing but the key.", "Use a link table for many-to-many.", "After you split a table, count the rows and check the totals."],
}

# A game stall's one messy table
MESSY = L(*drop("sales"), "CREATE TABLE sales (", "  customer TEXT,", "  city TEXT,", "  game TEXT,", "  price INTEGER", ");", "INSERT INTO sales VALUES",
          "  ('Vera', 'Lakeside',", "    'Racer', 20),", "  ('Vera', 'Lakeside',", "    'Puzzler', 10),", "  ('Sofia', 'Hilltop',", "    'Racer', 20),", "  ('Jack', 'Hilltop',", "    'Maze', 15);")
SALES = L("SELECT * FROM sales;")
CITY1 = L("UPDATE sales", "SET city = 'Bayview'", "WHERE customer = 'Vera'", "  AND game = 'Racer';")
LISTS = L(*drop("lists"), "CREATE TABLE lists (", "  player TEXT,", "  games TEXT", ");", "INSERT INTO lists VALUES", "  ('Ada', 'Racer 2, Maze'),", "  ('Ben', 'Racer');")
PICKS = L(*drop("picks"), "CREATE TABLE picks (", "  pick_id INTEGER", "    PRIMARY KEY,", "  player TEXT,", "  game TEXT", ");")


def key2(table, a, b, *cols, notnull=True):
    """A table whose key is the two columns a and b"""
    nn = " NOT NULL" if notnull else ""
    return L(*drop(table), f"CREATE TABLE {table} (", f"  {a} INTEGER{nn},", f"  {b} INTEGER{nn},", *[f"  {c}," for c in cols], "  PRIMARY KEY (", f"    {a}, {b})", ");")


def pkey(table, label="The key uses both columns"):
    return lambda a, b: peek(f"SELECT lower(name) FROM pragma_table_info('{table}') WHERE pk > 0 ORDER BY 1", label,
                             f"Add <code>PRIMARY KEY ({a}, {b})</code> after the last column.")


def has(table, cols):
    return {"type": "schema_has", "table": table, "columns": cols, "label": f"{table} has the right columns",
            "fail": f"Make <code>{table}</code> with " + ", ".join(f"<code>{c}</code>" for c in cols) + "."}


AGAIN = "The DROP TABLE lines clear away your last try, so you can run the code again."
RESET = "Press <strong>Reset database</strong> before you run your code again, because the change is already made."


def quiz(ask, options, explain, **more):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **more}


def predict(ask, code, options, explain):
    return quiz(ask, options, explain, predict=True, code=code)


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def task(title, html, starter, hint, checks, solution, **more):
    return {"type": "code", "title": title, "html": html, "starter": starter, "hint": hint, "checks": checks, "solution": solution, **more}


def learn(title, html, terms=(), pic=None, code=None, after=None, cheat=None, rem=None):
    st = {"type": "learn", "title": title, "html": html}
    if terms:
        st["terms"] = [T6[t] for t in terms]
    if pic:
        st["image"] = img(pic[0], ALT6[pic[1]])
    if code:
        st["code"] = code
    if after:
        st["after"] = "<ul>" + "".join(f"<li>{a}</li>" for a in after) + "</ul>"
    if cheat:
        st["cheat"] = [{"code": c, "say": s} for c, s in cheat]
    if rem:
        st["remember"] = REM6[rem]
    return st


lessons = []


def lesson(id_, title, summary, *steps):
    lessons.append({"id": id_, "title": title, "summary": summary, "steps": list(steps)})


TRY = "Click <strong>Try it</strong>, then press <strong>Run</strong>"

# ---------- Lesson 1 ----------
lesson("messy-table-problems", "Problems in a Messy Table",
 "See why one big table with repeated facts goes wrong when you change, add or delete rows.",
 learn("One table for everything",
   "<p>A friend runs a game stall and keeps every sale in one table. It looks handy, but Vera's city is written twice. In SQL Basic you called this <strong>duplicate data</strong>.</p>",
   pic=("sql2-messy-table", "messy"), code=L(*MESSY, *SALES), after=[TRY + ". Count how often each fact appears.", AGAIN]),
 learn("Three kinds of trouble",
   "<p>Repeated facts cause three problems. An <strong>update problem</strong> leaves two different answers.</p><!--term-->"
   "<p>An <strong>insert problem</strong> stops you adding one fact on its own.</p><!--term-->"
   "<p>A <strong>delete problem</strong> throws away a fact you still wanted.</p><!--term-->",
   ["Update problem", "Insert problem", "Delete problem"], code=L(*MESSY, *CITY1, *SALES),
   after=[TRY + ". Where does Vera live now? The table gives two answers.", "Only one of her two rows was changed."],
   cheat=[("-- one fact, one place", "Repeated facts go wrong when one copy changes.")], rem=1),
 quiz("The shop wants to add a new game, but nobody has bought it yet. The only table holds sales. Which problem is this?",
   ["Insert problem", "Update problem", "Delete problem", "Join problem"], "The game cannot be added without a customer and a sale."),
 predict("Predict: Jack's only row is deleted. How many rows mention the Maze game now?",
   L(*MESSY, "DELETE FROM sales", "WHERE customer = 'Jack';", "SELECT COUNT(*) FROM sales", "WHERE game = 'Maze';"),
   ["0", "1", "4", "No number, because there is an error"], "Jack's row was the only place that held the game and its price. This is a delete problem."),
 fill("Complete the code, so that every row for Vera gets the new city.",
   L("UPDATE sales", "[[SET]] city = 'Bayview'", "[[WHERE]] customer = 'Vera';"), ["HAVING", "VALUES", "FROM"],
   "WHERE customer = 'Vera' matches both of her rows."),
 task("Spot the bug: two homes", "<p>Vera has moved to <strong>Bayview</strong>. This code changes only one of her rows. Fix it.</p><ul><li>" + AGAIN + "</li></ul>",
   L(*MESSY, *CITY1, *SALES), "Take the AND line out, so that WHERE matches every row for Vera. Keep the semicolon.",
   [peek("SELECT customer, city, game FROM sales ORDER BY 1, 3", "Both of Vera's rows say Bayview, and nobody else moved", "Every row for Vera needs the new city, and no other row."), need("UPDATE"), RUNS],
   L(*MESSY, "UPDATE sales", "SET city = 'Bayview'", "WHERE customer = 'Vera';", *SALES)),
 task("Your turn: a new price", "<p><strong>Racer</strong> now costs <strong>18</strong>. It is in more than one row. Change every one of them with one UPDATE, then show the table.</p>",
   L(*MESSY, "-- New price for Racer"), "UPDATE sales SET price = 18 WHERE game = 'Racer'; then SELECT * FROM sales;",
   [peek("SELECT customer, game, price FROM sales ORDER BY 1, 2", "Both Racer rows cost 18", "Set the price of every Racer row to 18."), need("UPDATE"), RUNS],
   L(*MESSY, "-- New price for Racer", "UPDATE sales", "SET price = 18", "WHERE game = 'Racer';", *SALES)),
 task("Your turn: a game with no buyer", "<p>The stall now sells <strong>Kart</strong> for <strong>25</strong>. Try to add it to <code>sales</code> with only a game and a price, then show the table.</p><ul><li>Look at the empty cells. This row is not really a sale: that is the insert problem.</li></ul>",
   L(*MESSY, "-- Add Kart"), "INSERT INTO sales (game, price) VALUES ('Kart', 25); then SELECT * FROM sales;",
   [peek("SELECT customer, city, game, price FROM sales ORDER BY 3, 1", "Kart is added with no customer and no city", "Name only the <code>game</code> and <code>price</code> columns in your INSERT."), need("INSERT INTO"), RUNS],
   L(*MESSY, "-- Add Kart", "INSERT INTO sales", "  (game, price)", "VALUES ('Kart', 25);", *SALES)),
)

# ---------- Lesson 2 ----------
FIX1 = L("INSERT INTO picks VALUES", "  (1, 'Ada', 'Racer 2'),", "  (2, 'Ada', 'Maze'),", "  (3, 'Ben', 'Racer');")
lesson("first-normal-form", "First Normal Form",
 "Put one value in each cell, take out repeating columns and give every row a key.",
 learn("A list in a cell",
   "<p>Tidying tables in steps is called <strong>normalisation</strong>.</p><!--term-->"
   "<p>Here Ada's games are one long list in one cell. A search for one game is now hard.</p>",
   ["Normalisation"], code=L(*LISTS, "SELECT player FROM lists", "WHERE games LIKE '%Racer%';"),
   after=[TRY + ". We want the players of Racer, but Ada has <strong>Racer 2</strong>, a different game.", "<code>games = 'Racer'</code> would miss a game inside a list."]),
 learn("The first step",
   "<p>The first step is <strong>first normal form</strong>, or 1NF: one value in each cell, and a key for every row.</p><!--term-->",
   ["First normal form (1NF)"], pic=("sql2-first-normal-form", "nf1"), code=L(*PICKS, *FIX1, "SELECT player FROM picks", "WHERE game = 'Racer';"),
   after=[TRY + ": only Ben, which is right.", "Each game now has its own row."], cheat=[("-- 1NF", "One value in each cell, and a key.")]),
 learn("Repeating columns",
   "<p>Splitting a list into <strong>game1</strong>, <strong>game2</strong> and <strong>game3</strong> is no better. These are <strong>repeating columns</strong>.</p><!--term-->"
   "<ul><li>A fourth game will not fit.</li><li>Most rows have empty cells.</li><li>A search must look in every column.</li></ul>",
   ["Repeating columns"], rem=2),
 quiz("Which table is NOT in first normal form?",
   ["A cell holds 'Red, Blue'", "Each row has one colour and a key", "Each row has one price and a key", "Each row has one name and a key"], "A list in a cell breaks the rule of one value in each cell."),
 quiz("A table has the columns phone1, phone2 and phone3. What is the best fix?",
   ["A table with one phone number in each row", "Add a column called phone4", "Put all three numbers in one cell", "Delete the phone numbers"], "More rows can hold any number of phones. More columns cannot."),
 predict("Predict: how many rows will this show?",
   L(*LISTS, "SELECT * FROM lists", "WHERE games = 'Maze';"), ["0", "1", "2", "No number, because there is an error"], "The cell holds 'Racer 2, Maze', which is not the same as 'Maze'."),
 fill("Complete the table so that every row has its own key.",
   L("CREATE TABLE hats (", "  hat_id INTEGER", "    [[PRIMARY KEY]],", "  player TEXT,", "  colour TEXT", ");"), ["UNIQUE", "CHECK", "LIST"], "A primary key is different in every row."),
 task("Spot the bug: two games in one cell", "<p>This table breaks 1NF. Press <strong>Run</strong>: the search for Maze finds nothing. Change the INSERT, so that each row holds <strong>one</strong> game.</p><ul><li>Ada plays Maze and Kart. Ben plays Racer.</li></ul>",
   L(*PICKS, "INSERT INTO picks VALUES", "  (1, 'Ada', 'Maze, Kart'),", "  (2, 'Ben', 'Racer');", "SELECT player FROM picks", "WHERE game = 'Maze';"),
   "Make 3 rows with the keys 1, 2 and 3: two rows for Ada and one for Ben.",
   [peek("SELECT player, game FROM picks ORDER BY 1, 2", "One game in each row", "Add one row for each player and game."), same("The search finds Ada", "Keep the SELECT for Maze."), RUNS],
   L(*PICKS, "INSERT INTO picks VALUES", "  (1, 'Ada', 'Maze'),", "  (2, 'Ada', 'Kart'),", "  (3, 'Ben', 'Racer');", "SELECT player FROM picks", "WHERE game = 'Maze';")),
 task("Your turn: away with the numbers", "<p>A table had the columns <code>pet1</code> and <code>pet2</code>. Make a tidy table called <strong>pets</strong> in their place.</p><ul><li><strong>pet_id</strong> (INTEGER, the primary key), <strong>owner</strong> and <strong>pet</strong> (both TEXT).</li><li>Add: Mia has a Cat and a Dog. Leo has a Fish.</li></ul>",
   L(*drop("pets"), "-- Make pets"), "CREATE TABLE pets (pet_id INTEGER PRIMARY KEY, owner TEXT, pet TEXT); then INSERT three rows.",
   [has("pets", ["pet_id", "owner", "pet"]), peek("SELECT owner, pet FROM pets ORDER BY 1, 2", "Three rows, one pet in each", "Add Mia's Cat, Mia's Dog and Leo's Fish."),
    peek("SELECT lower(name) FROM pragma_table_info('pets') WHERE pk > 0", "pet_id is the primary key", "Write <code>PRIMARY KEY</code> after pet_id INTEGER."), RUNS],
   L(*drop("pets"), "-- Make pets", "CREATE TABLE pets (", "  pet_id INTEGER", "    PRIMARY KEY,", "  owner TEXT,", "  pet TEXT", ");", "INSERT INTO pets VALUES", "  (1, 'Mia', 'Cat'),", "  (2, 'Mia', 'Dog'),", "  (3, 'Leo', 'Fish');")),
)

# ---------- Lesson 3 ----------
BASKET = key2("basket", "order_no", "game_id", "title TEXT", "quantity INTEGER")
BIN = L("INSERT INTO basket VALUES", "  (1, 5, 'Maze', 2),", "  (1, 6, 'Kart', 1),", "  (2, 5, 'Maze', 1);")
MARKS = key2("marks", "pupil_id", "exam_id", "score INTEGER")
lesson("second-and-third-normal-form", "Second and Third Normal Form",
 "Use a composite key, then move each fact to the table where it belongs.",
 learn("A key from two columns",
   "<p>In an order basket, neither the order number nor the game number is unique on its own. Together they are. This is a <strong>composite key</strong>.</p><!--term-->"
   "<p>Look at the title. If you know <code>game_id</code>, you can look up the title. We say the title <strong>depends on</strong> game_id.</p><!--term-->",
   ["Composite key", "Depends on"], code=L(*BASKET, *BIN, "SELECT * FROM basket;"), after=[TRY + ". 'Maze' is written twice."],
   cheat=[("PRIMARY KEY (\n  order_no, game_id)", "One key made from two columns.")]),
 learn("Second normal form",
   "<p>The title depends on <strong>part</strong> of the key only. <strong>Second normal form</strong> does not allow this.</p><!--term-->"
   "<p>Move the title to a table of its own, with game_id as its key. The basket keeps the quantity, because it depends on both columns.</p>",
   ["Second normal form (2NF)"], pic=("sql2-second-normal-form", "nf2"), cheat=[("-- 2NF", "Depends on the whole key.")]),
 learn("Third normal form",
   "<p>An orders table holds order_no, buyer and city. The city depends on the buyer, and the buyer is not the key. <strong>Third normal form</strong> does not allow this.</p><!--term-->"
   "<p>Move the city to a buyers table.</p>",
   ["Third normal form (3NF)"], pic=("sql2-third-normal-form", "nf3"), cheat=[("-- 3NF", "Depends on nothing but the key.")], rem=3),
 quiz("A table has the key (pupil_id, exam_id). Which column breaks 2NF?",
   ["pupil_name", "score", "grade", "time_taken"], "The name depends on pupil_id alone, which is only part of the key."),
 quiz("A pupils table has pupil_id, house and house_colour. The colour depends on the house. What should you do?",
   ["Move house_colour to a houses table", "Delete the house column", "Make house_colour the key", "Nothing, the table is in 3NF"], "house_colour depends on a column that is not the key."),
 predict("Predict: what happens here?",
   L(*BASKET, "INSERT INTO basket VALUES", "  (1, 5, 'Maze', 2),", "  (1, 6, 'Kart', 1);", "SELECT COUNT(*) FROM basket;"),
   ["It shows 2", "It shows 1", "Error: the key 1 is used twice", "It shows 0"], "The pairs 1 and 5, and 1 and 6, are different. Order 1 can appear many times."),
 fill("Complete the table so that a pupil has only one score for each exam.",
   L("CREATE TABLE marks (", "  pupil_id INTEGER [[NOT NULL]],", "  exam_id INTEGER NOT NULL,", "  score INTEGER,", "  [[PRIMARY KEY]] (", "    pupil_id, exam_id)", ");"),
   ["UNIQUE KEY", "REFERENCES", "DEFAULT"], "The composite key goes after the last column. NOT NULL keeps empty values out."),
 task("Spot the bug: two primary keys", "<p>This table should have <strong>one</strong> key made from two columns. Press <strong>Run</strong>, read the yellow box and fix it.</p>",
   L(*drop("marks"), "CREATE TABLE marks (", "  pupil_id INTEGER", "    PRIMARY KEY,", "  exam_id INTEGER", "    PRIMARY KEY,", "  score INTEGER", ");"),
   "Take out both PRIMARY KEY lines. Add PRIMARY KEY (pupil_id, exam_id) after the last column.",
   [pkey("marks")("pupil_id", "exam_id"), refuses("The same pupil can sit two exams, but not one exam twice", "Use one key on both columns.",
     ["INSERT INTO marks (pupil_id, exam_id) VALUES (1, 1), (1, 1)"], ["INSERT INTO marks (pupil_id, exam_id) VALUES (1, 1), (1, 2), (2, 1)"]), RUNS],
   L(*drop("marks"), "CREATE TABLE marks (", "  pupil_id INTEGER,", "  exam_id INTEGER,", "  score INTEGER,", "  PRIMARY KEY (", "    pupil_id, exam_id)", ");")),
 task("Your turn: seats at the show", "<p>Make a table called <strong>seats</strong>. A seat can be booked once for each show.</p><ul><li><strong>show_id</strong> and <strong>seat</strong>: INTEGER, both NOT NULL. Together they are the key.</li><li><strong>name</strong>: TEXT.</li></ul>",
   L(*drop("seats"), "-- Make seats"), "show_id INTEGER NOT NULL, seat INTEGER NOT NULL, name TEXT, PRIMARY KEY (show_id, seat)",
   [has("seats", ["show_id", "seat", "name"]), pkey("seats")("show_id", "seat"),
    refuses("A seat cannot be booked twice, or left empty", "Use NOT NULL on both columns and one key on the pair.",
      ["INSERT INTO seats (show_id, seat) VALUES (1, 4), (1, 4)", "INSERT INTO seats (show_id, seat) VALUES (1, NULL)", "INSERT INTO seats (show_id, seat) VALUES (NULL, 4)"],
      ["INSERT INTO seats (show_id, seat) VALUES (1, 4), (2, 4), (1, 5)"]), RUNS],
   L(*drop("seats"), "-- Make seats", *key2("seats", "show_id", "seat", "name TEXT")[1:])),
 task("Your turn: to 3NF", "<p>Each house has one colour. Make two tables, so that each colour is written <strong>once</strong>.</p><ol><li><strong>houses</strong>: house (TEXT, the primary key) and colour (TEXT). Add Oak, green, and Elm, red.</li><li><strong>pupils</strong>: name (TEXT) and house (TEXT), which references houses. Add Mia in Oak, Leo in Oak and Zara in Elm.</li></ol>",
   L(*drop("pupils", "houses"), "-- 1: houses", "-- 2: pupils"), "Make houses first. In pupils, write house TEXT REFERENCES houses(house).",
   [peek("SELECT house, colour FROM houses ORDER BY 1", "houses is right", "Add Oak, green, and Elm, red. Use small letters for the colours."),
    peek("SELECT name, house FROM pupils ORDER BY 1", "pupils is right", "Add Mia, Leo and Zara with their houses."),
    refuses("A pupil's house must exist", "Add <code>REFERENCES houses(house)</code> to the house column of pupils.", ["INSERT INTO pupils (name, house) VALUES ('x', 'Ash')"], ["INSERT INTO pupils (name, house) VALUES ('x', 'Elm')"]), RUNS],
   L(*drop("pupils", "houses"), "-- 1: houses", "CREATE TABLE houses (", "  house TEXT PRIMARY KEY,", "  colour TEXT", ");", "INSERT INTO houses VALUES", "  ('Oak', 'green'),", "  ('Elm', 'red');",
     "-- 2: pupils", "CREATE TABLE pupils (", "  name TEXT,", "  house TEXT", "    REFERENCES houses(house)", ");", "INSERT INTO pupils VALUES", "  ('Mia', 'Oak'),", "  ('Leo', 'Oak'),", "  ('Zara', 'Elm');")),
)

# ---------- Lesson 4 ----------
CLUB = L(*drop("joined", "players", "clubs"), "CREATE TABLE players (", "  player_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");",
         "CREATE TABLE clubs (", "  club_id INTEGER", "    PRIMARY KEY,", "  club TEXT", ");",
         "INSERT INTO players VALUES", "  (1, 'Ada'), (2, 'Ben');", "INSERT INTO clubs VALUES", "  (1, 'Chess'), (2, 'Art');")
JOINED = L("CREATE TABLE joined (", "  player_id INTEGER NOT NULL", "    REFERENCES players", "      (player_id),", "  club_id INTEGER NOT NULL", "    REFERENCES clubs(club_id),",
           "  PRIMARY KEY (", "    player_id, club_id)", ");")
PAIRS = L("INSERT INTO joined VALUES", "  (1, 1), (1, 2), (2, 1);")
SHOWJ = L("SELECT p.name, c.club", "FROM joined AS j", "INNER JOIN players AS p", "ON j.player_id", "  = p.player_id", "INNER JOIN clubs AS c", "ON j.club_id = c.club_id;")
BUDGET = L(*drop("bargains"), "CREATE TABLE bargains (", "  title TEXT,", "  price REAL", ");")
lesson("link-tables", "Many-to-Many and Link Tables",
 "Join two tables that match many-to-many with a link table, and fill tables from a query.",
 learn("Many on both sides",
   "<p>A player can join many clubs, and a club has many players. This is <strong>many-to-many</strong>.</p><!--term-->"
   "<p>One foreign key cannot hold many values. So you add a third table, a <strong>link table</strong>, with one row for each pair.</p><!--term-->",
   ["Many-to-many", "Link table"], pic=("sql2-link-table", "link"), code=L(*CLUB, *JOINED, *PAIRS, *SHOWJ),
   after=[TRY + ": Ada is in two clubs, and Chess has two players.", "The key stops the same pair going in twice."],
   cheat=[("PRIMARY KEY (\n  player_id, club_id)", "Each pair only once.")]),
 learn("Fill a table from a query",
   "<p>You do not have to type rows that are already in the database. <strong>INSERT ... SELECT</strong> adds the rows that a query finds. It has no VALUES.</p><!--term-->",
   ["INSERT ... SELECT"], code=L(*BUDGET, "INSERT INTO bargains", "SELECT title, price", "FROM games", "WHERE price < 10;", "SELECT * FROM bargains;"),
   after=[TRY + ". Every game under 10 is copied into bargains.", "The columns of the SELECT go into the columns of the table, in order."],
   cheat=[("INSERT INTO t\nSELECT a, b FROM s;", "Add the rows that a query finds.")], rem=4),
 quiz("Which pair is many-to-many?",
   ["Pupils and the subjects they study", "A customer and their orders", "A team and its players", "A game and its one price"], "A pupil studies many subjects, and a subject has many pupils."),
 quiz("In the shop, which table is the link table between orders and games?",
   ["order_items", "customers", "orders", "games"], "It holds order_id and game_id, and the quantity for that pair."),
 predict("Predict: how many rows will this show?",
   L(*CLUB, *JOINED, *PAIRS, "SELECT * FROM joined", "WHERE club_id = 1;"), ["2", "1", "3", "0"], "Ada and Ben are both in club 1."),
 fill("Complete the code to copy the names of all customers into a list.",
   L("[[INSERT]] INTO names", "[[SELECT]] first_name", "[[FROM]] customers;"), ["VALUES", "UPDATE", "WHERE"], "INSERT ... SELECT has no VALUES."),
 task("Spot the bug: only one club each", "<p>Ada cannot join a second club. Press <strong>Run</strong> to see the error. Then fix the key of the link table.</p>",
   L(*CLUB, "CREATE TABLE joined (", "  player_id INTEGER", "    PRIMARY KEY,", "  club_id INTEGER", ");", *PAIRS, "SELECT * FROM joined;"),
   "Take PRIMARY KEY off player_id. Add PRIMARY KEY (player_id, club_id) after club_id.",
   [pkey("joined")("player_id", "club_id"), same("Shows the three pairs", "Keep the three rows and the SELECT."), RUNS],
   L(*CLUB, "CREATE TABLE joined (", "  player_id INTEGER,", "  club_id INTEGER,", "  PRIMARY KEY (", "    player_id, club_id)", ");", *PAIRS, "SELECT * FROM joined;")),
 task("Your turn: favourite games", "<p>Customers can mark many games as favourites. Make the link table <strong>favs</strong>.</p><ul><li><strong>customer_id</strong> references customers, and <strong>game_id</strong> references games. Both are NOT NULL.</li><li>Together they are the key.</li></ul>",
   L(*drop("favs"), "-- Make favs"), "Each column is INTEGER NOT NULL REFERENCES ..., then PRIMARY KEY (customer_id, game_id).",
   [has("favs", ["customer_id", "game_id"]), pkey("favs")("customer_id", "game_id"),
    refuses("Each pair goes in once, for a real customer and a real game", "Add REFERENCES to both columns, and one key on the pair.",
      ["INSERT INTO favs (customer_id, game_id) VALUES (1, 1), (1, 1)", "INSERT INTO favs (customer_id, game_id) VALUES (999, 1)", "INSERT INTO favs (customer_id, game_id) VALUES (1, 999)", "INSERT INTO favs (customer_id, game_id) VALUES (NULL, 1)"],
      ["INSERT INTO favs (customer_id, game_id) VALUES (1, 1), (1, 2), (2, 1)"]), RUNS],
   L(*drop("favs"), "-- Make favs", "CREATE TABLE favs (", "  customer_id INTEGER NOT NULL", "    REFERENCES customers", "      (customer_id),", "  game_id INTEGER NOT NULL", "    REFERENCES games(game_id),", "  PRIMARY KEY (", "    customer_id, game_id)", ");")),
 task("Your turn: the racing shelf", "<p>Fill the table <strong>racing</strong> with the <strong>title</strong> and <strong>stock</strong> of every Racing game. Use one INSERT ... SELECT, then show the table.</p>",
   L(*drop("racing"), "CREATE TABLE racing (", "  title TEXT,", "  stock INTEGER", ");", "-- Fill it"), "INSERT INTO racing SELECT title, stock FROM games WHERE genre = 'Racing';",
   [peek("SELECT title, stock FROM racing ORDER BY 1", "racing holds every Racing game once", "Copy title and stock for the Racing games only."), need("INSERT INTO"), need("SELECT"), RUNS],
   L(*drop("racing"), "CREATE TABLE racing (", "  title TEXT,", "  stock INTEGER", ");", "-- Fill it", "INSERT INTO racing", "SELECT title, stock", "FROM games", "WHERE genre = 'Racing';", "SELECT * FROM racing;")),
)

# ---------- Lesson 5 ----------
BANDS = L(*drop("songs", "bands"), "CREATE TABLE bands (", "  band_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");")
SONGS = L("CREATE TABLE songs (", "  title TEXT,", "  band_id INTEGER", "    REFERENCES bands(band_id)", ");")
lesson("er-diagrams", "ER Diagrams",
 "Draw your tables and the links between them before you write any SQL.",
 learn("Draw it first",
   "<p>In SQL Basic you met an <strong>entity</strong>: a kind of thing you store facts about. An <strong>ER diagram</strong> shows each entity as a box, with lines for the links.</p><!--term-->"
   "<p>Each fact inside a box is an <strong>attribute</strong>.</p><!--term-->"
   "<p>A <strong>crow's foot</strong> marks the many end of a line.</p><!--term-->",
   ["ER diagram", "Attribute", "Crow's foot"], pic=("sql2-er-diagram", "er"), cheat=[("parent —< child", "One parent, many children. The child holds the key.")]),
 learn("From diagram to tables",
   "<p>A diagram says: one band has many songs. So the box for songs is at the many end, and songs holds the foreign key.</p>",
   code=L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets');", "INSERT INTO songs VALUES", "  ('Sky', 1), ('Sea', 1);", "SELECT * FROM songs;"),
   after=[TRY + ". Two songs point to one band."], rem=5),
 quiz("In the line customers —&lt; orders, which table holds the foreign key?",
   ["orders", "customers", "Both tables", "Neither table"], "The foreign key is at the many end, where the crow's foot is."),
 quiz("Which of these is an attribute in the shop?",
   ["price", "games", "the line between two boxes", "SELECT"], "price is a fact about a game, so it is a column."),
 quiz("Orders and games are many-to-many. How does an ER diagram of the shop show this?",
   ["With order_items in the middle and two crow's feet on it", "With one line with no ends", "With games inside the orders box", "With two copies of games"], "The link table turns one many-to-many into two one-to-many links."),
 predict("Predict: how many rows will this show?",
   L(*BANDS, *SONGS, "INSERT INTO bands VALUES", "  (1, 'Comets'), (2, 'Owls');", "INSERT INTO songs VALUES", "  ('Sky', 1), ('Sea', 1);", "SELECT b.name, s.title", "FROM bands AS b", "INNER JOIN songs AS s", "ON b.band_id = s.band_id;"),
   ["2", "1", "4", "0"], "Comets has two songs. Owls has none, so INNER JOIN leaves it out."),
 fill("The diagram says: authors —&lt; books. Complete the table at the many end.",
   L("CREATE TABLE books (", "  title TEXT,", "  author_id INTEGER", "    [[REFERENCES]]", "    [[authors]](author_id)", ");"), ["books", "UNIQUE", "CHECK"], "The many end holds the key of the one end."),
 task("Spot the bug: the key at the wrong end", "<p>One team has many players. But here the team points to <strong>one</strong> player, so a second player cannot be linked. Move the key to the other table.</p><ul><li>Make <code>teams</code> with team_id and name. Make <code>players</code> with name and team_id, which references teams.</li><li>Keep the DROP TABLE lines.</li></ul>",
   L(*drop("players", "teams"), "CREATE TABLE players (", "  player_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE teams (", "  team_id INTEGER", "    PRIMARY KEY,", "  name TEXT,", "  player_id INTEGER", "    REFERENCES players", "      (player_id)", ");"),
   "Make teams first. players then has team_id INTEGER REFERENCES teams(team_id).",
   [has("players", ["name", "team_id"]), has("teams", ["team_id", "name"]),
    refuses("A player's team must exist", "Link players.team_id to teams with REFERENCES.", ["INSERT INTO players (name, team_id) VALUES ('x', 99)"], ["INSERT INTO players (name, team_id) VALUES ('x', NULL)"]),
    peek("SELECT COUNT(*) FROM pragma_table_info('teams') WHERE name = 'player_id'", "teams no longer has player_id", "Take <code>player_id</code> out of teams."), RUNS],
   L(*drop("players", "teams"), "CREATE TABLE teams (", "  team_id INTEGER", "    PRIMARY KEY,", "  name TEXT", ");", "CREATE TABLE players (", "  name TEXT,", "  team_id INTEGER", "    REFERENCES teams(team_id)", ");")),
 task("Your turn: shelves and books", "<p>The diagram says <strong>shelves —&lt; books</strong>. Build both tables.</p><ul><li><strong>shelves</strong>: shelf_id (the primary key) and room (TEXT).</li><li><strong>books</strong>: title (TEXT) and shelf_id, which references shelves.</li></ul>",
   L(*drop("books", "shelves"), "-- Make shelves, then books"), "books holds shelf_id INTEGER REFERENCES shelves(shelf_id).",
   [has("shelves", ["shelf_id", "room"]), has("books", ["title", "shelf_id"]),
    refuses("A book's shelf must exist", "Link books.shelf_id to shelves with REFERENCES.", ["INSERT INTO books (title, shelf_id) VALUES ('x', 99)"], ["INSERT INTO books (title, shelf_id) VALUES ('x', NULL)"]), RUNS],
   L(*drop("books", "shelves"), "-- Make shelves, then books", "CREATE TABLE shelves (", "  shelf_id INTEGER", "    PRIMARY KEY,", "  room TEXT", ");", "CREATE TABLE books (", "  title TEXT,", "  shelf_id INTEGER", "    REFERENCES shelves", "      (shelf_id)", ");")),
)

# ---------- Lesson 6 ----------
TOTAL58 = L("SELECT ROUND(SUM(", "  g.price * i.quantity), 2)", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "WHERE i.order_id = 58;")
PAID58 = L("SELECT ROUND(SUM(", "  price_paid * quantity), 2)", "FROM order_items", "WHERE order_id = 58;")
ADD = L("ALTER TABLE order_items", "ADD COLUMN price_paid REAL;")
BACK = L("UPDATE order_items", "SET price_paid = (", "  SELECT price FROM games", "  WHERE games.game_id", "    = order_items.game_id);")
DEAR = L("UPDATE games", "SET price = price * 2", "WHERE game_id = 36;")
NEWSALE = L("INSERT INTO orders", "VALUES (61, 13, '2026-12-01');")
lesson("price-paid", "Saving the Price Paid",
 "Store the price on the day of the sale, so that old orders do not change when prices do.",
 learn("Yesterday's order, today's price",
   "<p>The shop works out an order's total from the price in <strong>games</strong>. Watch order 58 when game 36 gets dearer.</p>",
   code=L(*TOTAL58, *DEAR, *TOTAL58),
   after=[TRY + ". The total of an old order doubles, but the customer paid the old price.", "Press <strong>Reset database</strong> afterwards."]),
 learn("Keep a copy",
   "<p>Each order item needs its own <strong>price paid</strong>.</p><!--term-->"
   "<p>This copy is a <strong>snapshot</strong>. It stays the same when the shop changes its prices.</p><!--term-->"
   "<p>The shop never saved its old prices. So for past orders, today's price is only a <strong>best guess</strong>.</p>",
   ["Price paid", "Snapshot"], pic=("sql2-price-paid", "price"), code=L(*ADD, *BACK, *DEAR, *PAID58),
   after=["Press <strong>Reset database</strong>, then " + TRY[0].lower() + TRY[1:] + ". The paid total does not change.",
          "The query in brackets finds the price for the game in each row."],
   cheat=[("ALTER TABLE order_items\nADD COLUMN price_paid REAL;", "Add a place for the price paid.")], rem=6),
 quiz("Why is price_paid not duplicate data?",
   ["It is a different fact: the price on the day of the sale", "It is written in a different table", "It has a different data type", "It is only there to make joins faster"], "Today's price and the price paid can be different."),
 quiz("A game's price goes up. What should happen to an order made last month?",
   ["Its total stays the same", "Its total goes up too", "The order is deleted", "The order is made again"], "The customer paid the price of that day."),
 predict("Predict: right after adding the column, how many rows have a price_paid? order_items has 150 rows.",
   L(*ADD, "SELECT COUNT(price_paid)", "FROM order_items;"), ["0", "150", "1", "No number, because there is an error"], "A new column is NULL in every row until you fill it. COUNT skips NULL."),
 fill("Complete the code to add the new column and see it.",
   L("[[ALTER]] TABLE order_items", "[[ADD]] COLUMN price_paid REAL;", "SELECT * [[FROM]] order_items;"), ["CREATE", "INSERT", "INTO"], "ALTER TABLE changes a table that exists."),
 task("Spot the bug: the total still moves", "<p>The shop saved price_paid, but this total still changes with the price. Press <strong>Run</strong>, then fix the last query.</p><ul><li>Press <strong>Reset database</strong> before you run your fixed code.</li></ul>",
   L(*ADD, *BACK, *DEAR, *TOTAL58), "Use price_paid * quantity from order_items. You do not need the join.",
   [same("Shows 39.98, the amount paid", "Add up <code>price_paid * quantity</code> for order 58."), need("price_paid"), RUNS],
   L(*ADD, *BACK, *DEAR, *PAID58)),
 task("Your turn: fill the column", "<p>Add the column <strong>price_paid</strong> to order_items. Fill every row with the price of its game. Then show all of order_items.</p><p>" + RESET + "</p>",
   L("-- 1: add the column", "-- 2: fill it", "-- 3: show the rows"), "ALTER TABLE, then UPDATE order_items SET price_paid = (SELECT price FROM games WHERE games.game_id = order_items.game_id);",
   [{"type": "table_state", "query": "SELECT item_id, price_paid FROM order_items ORDER BY 1", "order": True, "label": "Every item has the right price paid", "fail": "Fill price_paid in every row with the price of that row's game."}, RUNS],
   L("-- 1: add the column", *ADD, "-- 2: fill it", *BACK, "-- 3: show the rows", "SELECT * FROM order_items;")),
 task("Your turn: a sale done right", "<p>Jack, customer 13, buys <strong>2 copies</strong> of game <strong>5</strong>. The column is added for you, and so is order 61.</p><ul><li>Add item <strong>151</strong> with INSERT ... SELECT, so that the price comes from <strong>games</strong>. Do not type the price.</li></ul><p>" + RESET + "</p>",
   L(*ADD, *NEWSALE, "-- Add item 151"), "INSERT INTO order_items SELECT 151, 61, 5, 2, price FROM games WHERE game_id = 5;",
   [whole("order_items"), need("SELECT"), RUNS],
   L(*ADD, *NEWSALE, "-- Add item 151", "INSERT INTO order_items", "SELECT 151, 61, 5, 2, price", "FROM games", "WHERE game_id = 5;")),
)

# ---------- Lesson 7: quiz and project ----------
FM = "Fix the Messy Table"
def rows(*r):
    out = []
    for i, (p, ph, ev, d, f) in enumerate(r):
        out += [f"  ('{p}', '{ph}',", f"    '{ev}', '{d}', {f})" + ("," if i < len(r) - 1 else ";")]
    return out


SIGN = [("Mia", "0701", "Race", "12-05", 5), ("Mia", "0709", "Puzzle", "12-12", 3), ("Leo", "0702", "Race", "12-05", 5),
        ("Zara", "0703", "Puzzle", "12-12", 3), ("Leo", "0702", "Puzzle", "12-12", 3), ("Zara", "0703", "Retro", "12-19", 4)]
CLEAR = drop("entries", "players", "events", "signups")
SIGNUPS = L(*CLEAR, "CREATE TABLE signups (", "  player TEXT,", "  phone TEXT,", "  event TEXT,", "  day TEXT,", "  fee INTEGER", ");", "INSERT INTO signups VALUES", *rows(*SIGN))
MIA = L("UPDATE signups", "SET phone = '0701'", "WHERE player = 'Mia';")
FIXED = L(*SIGNUPS, *MIA)
PLAYERS = L("CREATE TABLE players (", "  player_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL,", "  phone TEXT", ");",
            "INSERT INTO players", "  (name, phone)", "SELECT DISTINCT", "  player, phone", "FROM signups;")
EVENTS = L("CREATE TABLE events (", "  event_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL,", "  day TEXT,", "  fee INTEGER", ");",
           "INSERT INTO events", "  (name, day, fee)", "SELECT DISTINCT", "  event, day, fee", "FROM signups;")
ENTRIES = L("CREATE TABLE entries (", "  player_id INTEGER NOT NULL", "    REFERENCES players", "      (player_id),", "  event_id INTEGER NOT NULL", "    REFERENCES events", "      (event_id),",
            "  fee_paid INTEGER,", "  PRIMARY KEY (", "    player_id, event_id)", ");")
FILL = L("INSERT INTO entries", "SELECT p.player_id,", "  e.event_id, s.fee", "FROM signups AS s", "INNER JOIN players AS p", "ON p.name = s.player", "INNER JOIN events AS e", "ON e.name = s.event;")
WHO = L("SELECT e.name, p.name,", "  n.fee_paid", "FROM entries AS n", "INNER JOIN players AS p", "ON n.player_id", "  = p.player_id", "INNER JOIN events AS e", "ON n.event_id", "  = e.event_id;")
CHECKN = L("SELECT COUNT(*), SUM(fee)", "FROM signups;")
SOFAR = "<ul><li>The first part of the code builds the work so far. Leave it as it is, and write your code at the end.</li></ul>"
P6 = ["INSERT INTO entries (player_id, event_id) VALUES "]
lesson("section-6-quiz-and-project", "Section 6 Quiz and Project",
 "Check what you know about design, then turn one messy table of game events into tidy linked tables.",
 learn("Section 6 review",
   "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer eight quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Do the section project: Fix the Messy Table.</li></ol>",
   pic=("sql2-design-project", "project"), rem=7),
 quiz("What is normalisation?", ["Splitting messy tables into tidy ones, step by step", "Making a database bigger", "Sorting rows in order", "Saving a copy of a table"], "1NF, 2NF and 3NF are its first three steps."),
 quiz("A sales table loses a game's price when its last sale is deleted. What is this?", ["A delete problem", "An insert problem", "An update problem", "A join problem"], "Deleting one fact lost another."),
 quiz("Which rule belongs to 1NF?", ["One value in each cell", "Every table has two keys", "No table has a foreign key", "Each table has one row"], "1NF also needs a key and no repeating columns."),
 quiz("What is a composite key?", ["A key made from two or more columns", "A key that points to another table", "A key that is a number", "A key that can be empty"], "The values must be different when taken together."),
 quiz("A table is in 3NF when it is in 2NF and...", ["no column depends on another column that is not a key", "it has no foreign keys", "it has only two columns", "it has a composite key"], "Each fact depends on the key and nothing but the key."),
 quiz("How do you store a many-to-many link?", ["With a link table", "With a list in one cell", "With game1, game2 and game3", "With one foreign key"], "The link table has one row for each pair."),
 quiz("In an ER diagram, where is the crow's foot?", ["At the many end of the line", "At the one end of the line", "Inside the primary key", "Above the biggest table"], "The many end holds the foreign key."),
 quiz("Why save price_paid with an order item?", ["The price of the game can change later", "The games table may have no price", "Joins cannot use two tables", "It makes the order number unique"], "It is a snapshot of the price on the day."),
 fill("Complete the link table for pupils and clubs.",
   L("CREATE TABLE joins (", "  pupil_id INTEGER [[NOT NULL]],", "  club_id INTEGER NOT NULL,", "  [[PRIMARY KEY]] (", "    pupil_id, club_id)", ");"), ["UNIQUE KEY", "DEFAULT", "DISTINCT"],
   "Both columns together are the key."),
 fill("Fill a table of cities, with each city once.",
   L("[[INSERT]] INTO cities", "SELECT [[DISTINCT]] city", "FROM customers;"), ["VALUES", "UPDATE", "GROUP"], "DISTINCT takes out the repeats."),
 task(f"{FM} 1 of 6: one player, two numbers", "<p>A club keeps its game events in one table, <strong>signups</strong>. One player has two different phone numbers.</p><ul><li>The right number is <strong>0701</strong>. Correct every row for that player.</li></ul>" + SOFAR,
   L(*SIGNUPS, "-- Correct the phone number"), "Run SELECT DISTINCT player, phone FROM signups; to find the player. Then UPDATE signups SET phone = '0701' WHERE player = 'Mia';",
   [peek("SELECT player, phone, event FROM signups ORDER BY 1, 3", "Each player has one phone number", "Set the phone of every row for that player to 0701."), need("UPDATE"), RUNS],
   L(*SIGNUPS, "-- Correct the phone number", *MIA), project=True),
 task(f"{FM} 2 of 6: the players table", "<p>Make a table called <strong>players</strong> with <strong>player_id</strong> (INTEGER, the primary key), <strong>name</strong> (TEXT NOT NULL) and <strong>phone</strong> (TEXT).</p><ul><li>Fill it from signups with INSERT ... SELECT DISTINCT, so that each player appears once. SQL numbers the players for you.</li></ul>" + SOFAR,
   L("-- So far", *FIXED, "-- Make and fill players"), "INSERT INTO players (name, phone) SELECT DISTINCT player, phone FROM signups;",
   [has("players", ["player_id", "name", "phone"]), peek("SELECT name, phone FROM players ORDER BY 1", "Three players, each once", "Copy each player and phone once, with DISTINCT."),
    peek("SELECT lower(name) FROM pragma_table_info('players') WHERE pk > 0", "player_id is the primary key", "Write <code>PRIMARY KEY</code> after player_id INTEGER."), need("DISTINCT"), RUNS],
   L("-- So far", *FIXED, "-- Make and fill players", *PLAYERS), project=True),
 task(f"{FM} 3 of 6: the events table", "<p>Now do the same for the events. Make <strong>events</strong> with <strong>event_id</strong> (the primary key), <strong>name</strong> (TEXT NOT NULL), <strong>day</strong> (TEXT) and <strong>fee</strong> (INTEGER).</p><ul><li>Fill it from signups. In signups, the name is in the <code>event</code> column.</li></ul>" + SOFAR,
   L("-- So far", *FIXED, *PLAYERS, "-- Make and fill events"), "INSERT INTO events (name, day, fee) SELECT DISTINCT event, day, fee FROM signups;",
   [has("events", ["event_id", "name", "day", "fee"]), peek("SELECT name, day, fee FROM events ORDER BY 1", "Three events, each once", "Copy each event, day and fee once, with DISTINCT."),
    peek("SELECT lower(name) FROM pragma_table_info('events') WHERE pk > 0", "event_id is the primary key", "Write <code>PRIMARY KEY</code> after event_id INTEGER."), RUNS],
   L("-- So far", *FIXED, *PLAYERS, "-- Make and fill events", *EVENTS), project=True),
 task(f"{FM} 4 of 6: the link table", "<p>A player enters many events, and an event has many players. Make the link table <strong>entries</strong>.</p><ul><li><strong>player_id</strong> references players, and <strong>event_id</strong> references events. Both are NOT NULL.</li><li><strong>fee_paid</strong> (INTEGER) keeps the fee on the day of the sign-up.</li><li>The key is the pair.</li></ul>" + SOFAR,
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, "-- Make entries"), "Two INTEGER NOT NULL columns with REFERENCES, then fee_paid INTEGER, then PRIMARY KEY (player_id, event_id).",
   [has("entries", ["player_id", "event_id", "fee_paid"]), pkey("entries")("player_id", "event_id"),
    refuses("Each pair goes in once, for a real player and event", "Add REFERENCES to both columns, and one key on the pair.",
      [P6[0] + "(1, 1), (1, 1)", P6[0] + "(99, 1)", P6[0] + "(1, 99)", P6[0] + "(1, NULL)"], [P6[0] + "(1, 1), (1, 2), (2, 1)"]), RUNS],
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, "-- Make entries", *ENTRIES), project=True),
 task(f"{FM} 5 of 6: move the sign-ups", "<p>Fill <strong>entries</strong> from the old table. Join signups to players by name, and to events by name. Each row needs the player_id, the event_id and the fee.</p>" + SOFAR,
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, *ENTRIES, "-- Fill entries"), "INSERT INTO entries SELECT p.player_id, e.event_id, s.fee FROM signups AS s INNER JOIN players AS p ON p.name = s.player INNER JOIN events AS e ON e.name = s.event;",
   [peek("SELECT p.name, e.name, n.fee_paid FROM entries AS n JOIN players AS p ON p.player_id = n.player_id JOIN events AS e ON e.event_id = n.event_id ORDER BY 1, 2",
         "All six sign-ups are in entries", "Each sign-up should become one row, with the right player, event and fee."), need("INNER JOIN", 2), RUNS],
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, *ENTRIES, "-- Fill entries", *FILL), project=True),
 task(f"{FM} 6 of 6: check nothing was lost", "<p>Your tidy tables are ready. Now prove that they are complete.</p><ol><li>Count the rows of signups and add up the fees.</li><li>Join all three new tables. Show the <strong>event name</strong>, the <strong>player name</strong> and <strong>fee_paid</strong>. You should get the same number of rows, and the same total.</li></ol>" + SOFAR,
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, *ENTRIES, *FILL, "-- 1: count signups", "-- 2: who is in each event"), "SELECT COUNT(*), SUM(fee) FROM signups; then join entries to players and events, and select e.name, p.name, n.fee_paid.",
   [same("The last result lists all six entries", "End with the event name, player name and fee_paid from the three joined tables."), need("COUNT"), need("INNER JOIN", 4), RUNS],
   L("-- So far", *FIXED, *PLAYERS, *EVENTS, *ENTRIES, *FILL, "-- 1: count signups", *CHECKN, "-- 2: who is in each event", *WHO), project=True),
)

# Numbers the text states, checked by --test: (query, value)
FACTS = [
    ("SELECT COUNT(*) FROM order_items", 150), ("SELECT GROUP_CONCAT(game_id || 'x' || quantity) FROM order_items WHERE order_id = 58", "36x2"),
    ("SELECT ROUND(price * 2, 2) FROM games WHERE game_id = 36", 39.98), ("SELECT COUNT(*) FROM customers WHERE customer_id = 13 AND first_name = 'Jack'", 1),
    ("SELECT MAX(order_id) FROM orders", 60), ("SELECT MAX(item_id) FROM order_items", 150), ("SELECT COUNT(*) > 0 FROM games WHERE price < 10", 1), ("SELECT COUNT(*) > 0 FROM games WHERE genre = 'Racing'", 1),
]


def test():
    bad = tasks = 0
    for q, n in FACTS:
        got = fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        for k, st in enumerate(les["steps"], 1):
            if st["type"] == "code":
                tasks += 1
                ms, mt = s5.mark(st["checks"], st["solution"], st["solution"]), s5.mark(st["checks"], st["starter"], st["solution"])
                twice = run(st["solution"], run(st["solution"])[0])[2]
                if not all(ms) or all(mt):
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt, run(st["solution"])[2])
                if "Spot the bug" in st["title"]:
                    print("  bug", les["id"], "->", run(st["starter"])[2] or run(st["starter"])[1])
                if twice:
                    print("  runs once only:", st["title"], "->", twice)
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if err:
                    bad += 1
                    print("EXAMPLE", les["id"], k, "error", err)
                print("  predict" if st.get("predict") else "  example", les["id"], k, [e[1][:5] for e in every], ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
    print("tasks checked:", tasks, "problems:", bad)
    return bad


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
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    json.dump({"lessons": lessons}, open(SC2 / "section-6.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-6.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
