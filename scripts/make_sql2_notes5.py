"""Builds content/sql-course-2/notes-5.json (SQL Intermediate Section 5 notes; key word cards, alt text and Remember points come from
make_sql2_section5.py). Run: python3 scripts/make_sql2_notes5.py
Same pattern as make_sql2_notes4.py, on the small shop with foreign keys on. The script runs every example and solution before writing
the JSON: they must run with no error (unless "err" says which error to expect), and starters marked "broken" must stop with an error.
SHOWS holds the last result of each practice solution, as the text says."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section5 import T5, ALT5, REM5, SC2, MAX, L, TESTERS, drop, teams, run, fk_db   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T5[n]["word"], "say": T5[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT5[key]}


SCORES = L(*drop("scores"), "CREATE TABLE scores (", "  player TEXT,", "  round INTEGER,", "  points INTEGER", "    CHECK (points >= 0),", "  UNIQUE (player, round)", ");")
RACER = L("SELECT title, stock", "FROM games", "WHERE game_id = 1;")

concepts = [
 {"id": "unique-and-check", "lesson": "unique-and-check", "title": "UNIQUE and CHECK",
  "intro": "<p>A <strong>constraint</strong> is a rule on a table. SQL refuses any row that breaks it, so bad data never gets in. <strong>UNIQUE</strong> stops a value being used twice, and <strong>CHECK</strong> tests each value. A <strong>two-column UNIQUE</strong> stops the same pair being used twice.</p>",
  "terms": terms("Constraint", "UNIQUE", "CHECK", "Two-column UNIQUE"),
  "steps": ["Write each column with its name and type.",
            "Ask what could go wrong: an empty value, a repeat or a silly number.",
            "Add NOT NULL, UNIQUE or CHECK after the type.",
            "For a rule on two columns, add UNIQUE and both names in brackets, after the last column.",
            "Test the rule: try to add a bad row."],
  "images": [im("sql2-table-rules", "rules"), im("sql2-unique-pair", "pair")],
  "example": {"title": "a table that guards itself", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change 4 to 6, and read the yellow box.</p>",
              "code": L(*TESTERS, "INSERT INTO testers", "VALUES ('Ana',", "  'ana@example.com', 4);", "SELECT * FROM testers;"),
              "explain": ["The email cannot repeat, and stars must be 5 or less.", "DROP TABLE IF EXISTS clears away your last try."]},
  "mistakes": [
    {"wrong": "stars INTEGER\n  CHECK stars <= 5", "why": "The test needs round brackets.", "right": "stars INTEGER\n  CHECK (stars <= 5)"},
    {"wrong": "customer_id INTEGER UNIQUE,\ngame_id INTEGER UNIQUE", "why": "These are two separate rules. Each customer could then appear only once, and so could each game.", "right": "customer_id INTEGER,\ngame_id INTEGER,\nUNIQUE (\n  customer_id, game_id)"}],
  "remember": REM5[1],
  "practice": [
    task("Easy", "No minus ages", "<p>Make a table called <strong>pets</strong> with <strong>name</strong> (TEXT) and <strong>age</strong> (INTEGER, 0 or more). Add Rex, aged 3, and show the table.</p>",
         L(*drop("pets"), "-- Make pets"), L(*drop("pets"), "-- Make pets", "CREATE TABLE pets (", "  name TEXT,", "  age INTEGER", "    CHECK (age >= 0)", ");", "INSERT INTO pets", "VALUES ('Rex', 3);", "SELECT * FROM pets;"), ["1 row.", "Test your rule: try to add a pet aged -1."]),
    task("Medium", "Only two sizes", "<p>This table should allow only the sizes <code>Small</code> and <code>Large</code>. It stops with an error. Fix it.</p>",
         L(*drop("shirts"), "CREATE TABLE shirts (", "  colour TEXT,", "  size TEXT CHECK size IN", "    ('Small', 'Large')", ");", "INSERT INTO shirts", "VALUES ('Blue', 'Large');", "SELECT * FROM shirts;"),
         L(*drop("shirts"), "CREATE TABLE shirts (", "  colour TEXT,", "  size TEXT CHECK (size IN", "    ('Small', 'Large'))", ");", "INSERT INTO shirts", "VALUES ('Blue', 'Large');", "SELECT * FROM shirts;"), ["The whole test goes in brackets: CHECK ( ... ).", "The list for IN has its own brackets inside."], broken=True),
    task("Challenge", "One score for each round", "<p>Make a table called <strong>scores</strong> with <strong>player</strong>, <strong>round</strong> and <strong>points</strong>. Points cannot be below 0, and a player has only one score in each round. Add Ada's scores: 12 in round 1 and 15 in round 2. Show the table.</p>",
         L(*drop("scores"), "-- Make scores"), L(*SCORES, "INSERT INTO scores", "VALUES ('Ada', 1, 12),", "  ('Ada', 2, 15);", "SELECT * FROM scores;"), ["2 rows.", "UNIQUE (player, round) goes after the last column.", "Test it: a second score for Ada in round 1 is refused."])]},

 {"id": "foreign-keys-that-work", "lesson": "foreign-keys-that-work", "title": "Foreign keys that work",
  "intro": "<p>A foreign key is <strong>enforced</strong> when the database checks it. SQL then refuses a child row that points at nothing, and it refuses to delete a parent row that still has children. SQLite checks foreign keys only after you switch them on with <code>PRAGMA foreign_keys = ON;</code> In this section they are on.</p>",
  "terms": terms("Enforced", "PRAGMA foreign_keys"),
  "steps": ["In the child table, add a column for the parent's key.",
            "After its type, write REFERENCES, the parent table and its primary key.",
            "To add data, add the parent row first, then the child row.",
            "To delete data, delete the child rows first, then the parent row."],
  "images": [im("sql2-foreign-key-on", "fk")],
  "example": {"title": "an order for a real customer", "intro": "<p>Click <strong>Try it</strong> and press Run. Then press Reset database, change 13 to 999 and run it again.</p>",
              "code": L("INSERT INTO orders", "VALUES (61, 13, '2026-12-01');", "SELECT *", "FROM orders", "WHERE order_id = 61;"),
              "explain": ["Customer 13 exists, so the order goes in.", "Customer 999 does not exist, so SQL refuses the order."]},
  "mistakes": [
    {"wrong": "DELETE FROM orders\nWHERE order_id = 58;", "why": "The order still has rows in order_items, so SQL refuses.", "right": "DELETE FROM order_items\nWHERE order_id = 58;\nDELETE FROM orders\nWHERE order_id = 58;"},
    {"wrong": "game_id INTEGER\n  REFERENCES games(title)", "why": "A foreign key should point to the parent's primary key.", "right": "game_id INTEGER\n  REFERENCES games(game_id)"}],
  "remember": REM5[2],
  "practice": [
    task("Easy", "A game with no sales", "<p>Delete Lava Builder, game <strong>29</strong>. It has never been sold. Then count the games.</p>",
         L("-- Delete game 29"), L("-- Delete game 29", "DELETE FROM games", "WHERE game_id = 29;", "SELECT COUNT(*) FROM games;"), ["39", "No row in order_items points to game 29, so SQL allows the delete."]),
    task("Medium", "Delete in the right order", "<p>This code should delete order <strong>57</strong> and its items. It stops with an error. Fix it.</p>",
         L("DELETE FROM orders", "WHERE order_id = 57;", "DELETE FROM order_items", "WHERE order_id = 57;", "SELECT COUNT(*) FROM orders;"),
         L("DELETE FROM order_items", "WHERE order_id = 57;", "DELETE FROM orders", "WHERE order_id = 57;", "SELECT COUNT(*) FROM orders;"), ["Delete the child rows first.", "59 orders are left."], broken=True),
    task("Challenge", "Game reviews", "<p>Make a table called <strong>reviews</strong> with <strong>words</strong> (TEXT) and <strong>game_id</strong>, which must be a real game. Add the review <code>Great fun</code> for game <strong>30</strong>. Then use a join to show the words and the game's title.</p>",
         L(*drop("reviews"), "-- Make reviews"), L(*drop("reviews"), "-- Make reviews", "CREATE TABLE reviews (", "  words TEXT,", "  game_id INTEGER", "    REFERENCES games(game_id)", ");", "INSERT INTO reviews", "VALUES ('Great fun', 30);", "SELECT r.words, g.title", "FROM reviews AS r", "INNER JOIN games AS g", "ON r.game_id = g.game_id;"), ["1 row: Great fun, Turbo Club.", "The foreign key makes sure that the join always finds a game."])]},

 {"id": "on-delete-choices", "lesson": "on-delete-choices", "title": "ON DELETE choices",
  "intro": "<p><strong>ON DELETE</strong> says what happens to the child rows when their parent is deleted. <strong>RESTRICT</strong> refuses the delete. <strong>CASCADE</strong> deletes the child rows too. <strong>SET NULL</strong> keeps them and empties their foreign key.</p>",
  "terms": terms("ON DELETE", "RESTRICT", "CASCADE", "SET NULL"),
  "steps": ["Ask: do the child rows still mean something without the parent?",
            "If not, use CASCADE.",
            "If they do, use SET NULL, and let the column be empty.",
            "If nobody should delete a parent with children, use RESTRICT.",
            "Write your choice straight after REFERENCES."],
  "images": [im("sql2-on-delete", "ondelete")],
  "example": {"title": "a team leaves the contest", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change SET NULL to CASCADE.</p>",
              "code": L(*teams("ON DELETE SET NULL"), "DELETE FROM teams", "WHERE team_id = 1;", "SELECT * FROM players;"),
              "explain": ["With SET NULL, Ada and Ben stay with no team.", "With CASCADE, only Cleo is left."]},
  "mistakes": [
    {"wrong": "team_id INTEGER NOT NULL\n  REFERENCES teams(team_id)\n  ON DELETE SET NULL", "why": "SET NULL cannot empty a NOT NULL column, so every delete is refused.", "right": "team_id INTEGER\n  REFERENCES teams(team_id)\n  ON DELETE SET NULL"},
    {"wrong": "team_id INTEGER\n  ON DELETE CASCADE\n  REFERENCES teams(team_id)", "why": "ON DELETE goes after REFERENCES, not before it.", "right": "team_id INTEGER\n  REFERENCES teams(team_id)\n  ON DELETE CASCADE"}],
  "remember": REM5[3],
  "practice": [
    task("Easy", "Delete the players too", "<p>This delete is refused. Change one word, so that deleting team 1 deletes its players too.</p>",
         L(*teams("ON DELETE RESTRICT"), "DELETE FROM teams", "WHERE team_id = 1;", "SELECT * FROM players;"), L(*teams("ON DELETE CASCADE"), "DELETE FROM teams", "WHERE team_id = 1;", "SELECT * FROM players;"), ["Change RESTRICT to CASCADE.", "1 row: Cleo."], broken=True),
    task("Medium", "Put the rule in the right place", "<p>The players should stay when team 1 is deleted, but this code stops with an error. Fix it.</p>",
         L(*drop("players", "teams"), "CREATE TABLE teams (", "  team_id INTEGER PRIMARY KEY", ");", "CREATE TABLE players (", "  name TEXT,", "  team_id INTEGER", "    ON DELETE SET NULL", "    REFERENCES teams(team_id)", ");", "INSERT INTO teams VALUES (1);", "INSERT INTO players", "VALUES ('Ada', 1);", "DELETE FROM teams;", "SELECT * FROM players;"),
         L(*drop("players", "teams"), "CREATE TABLE teams (", "  team_id INTEGER PRIMARY KEY", ");", "CREATE TABLE players (", "  name TEXT,", "  team_id INTEGER", "    REFERENCES teams(team_id)", "    ON DELETE SET NULL", ");", "INSERT INTO teams VALUES (1);", "INSERT INTO players", "VALUES ('Ada', 1);", "DELETE FROM teams;", "SELECT * FROM players;"), ["REFERENCES comes first, then ON DELETE.", "Ada is still there, with NULL for her team."], broken=True),
    task("Challenge", "Gifts for a customer", "<p>Make a table called <strong>gifts</strong> with <strong>item</strong> (TEXT) and <strong>customer_id</strong>, which references customers. A gift goes when its customer goes. Add a <code>Cap</code> for customer <strong>13</strong> and a <code>Mug</code> for customer <strong>8</strong>. Delete customer 13, then show the gifts.</p>",
         L("-- Make gifts"), L("-- Make gifts", "CREATE TABLE gifts (", "  item TEXT,", "  customer_id INTEGER", "    REFERENCES customers", "      (customer_id)", "    ON DELETE CASCADE", ");", "INSERT INTO gifts", "VALUES ('Cap', 13),", "  ('Mug', 8);", "DELETE FROM customers", "WHERE customer_id = 13;", "SELECT * FROM gifts;"), ["1 row: the Mug for customer 8.", "Press Reset database if you want to run it again."])]},

 {"id": "begin-and-commit", "lesson": "begin-and-commit", "title": "BEGIN and COMMIT",
  "intro": "<p>A <strong>transaction</strong> is a group of changes that belong together. <strong>BEGIN</strong> starts it. The changes are not saved, and other people cannot see them, until <strong>COMMIT</strong> saves them all at once.</p>",
  "terms": terms("Transaction", "BEGIN", "COMMIT"),
  "steps": ["List the changes that belong together.",
            "Write BEGIN and a semicolon.",
            "Write each change. Add parent rows before child rows.",
            "Write COMMIT and a semicolon."],
  "images": [im("sql2-transaction", "tx")],
  "example": {"title": "one sale", "intro": "<p>Click <strong>Try it</strong> and press Run. Press Reset database before you run it again.</p>",
              "code": L("BEGIN;", "INSERT INTO orders", "VALUES (61, 13, '2026-12-01');", "INSERT INTO order_items", "VALUES (151, 61, 1, 1);", "UPDATE games", "SET stock = stock - 1", "WHERE game_id = 1;", "COMMIT;", *RACER),
              "explain": ["Three changes, saved together.", "The stock of Space Racer goes from 12 to 11."]},
  "mistakes": [
    {"wrong": "BEGIN;\nUPDATE games\nSET stock = 5\nWHERE game_id = 1;", "why": "There is no COMMIT, so the change is not saved.", "right": "BEGIN;\nUPDATE games\nSET stock = 5\nWHERE game_id = 1;\nCOMMIT;"},
    {"wrong": "BEGIN;\nUPDATE ...;\nBEGIN;\nUPDATE ...;\nCOMMIT;", "why": "A transaction is open already, so the second BEGIN is an error.", "right": "BEGIN;\nUPDATE ...;\nUPDATE ...;\nCOMMIT;"}],
  "remember": REM5[4],
  "practice": [
    task("Easy", "Two new prices", "<p>In one transaction, set the price of game <strong>1</strong> to 15 and the price of game <strong>2</strong> to 25. Then show the title and price of both games.</p>",
         L("-- Two new prices"), L("-- Two new prices", "BEGIN;", "UPDATE games", "SET price = 15", "WHERE game_id = 1;", "UPDATE games", "SET price = 25", "WHERE game_id = 2;", "COMMIT;", "SELECT title, price", "FROM games", "WHERE game_id IN (1, 2);"), ["2 rows: Space Racer at 15 and Drum Planet at 25."]),
    task("Medium", "One BEGIN is enough", "<p>This code stops with an error. Fix it, so that both changes are in one transaction.</p>",
         L("BEGIN;", "UPDATE games", "SET stock = 20", "WHERE game_id = 11;", "BEGIN;", "UPDATE games", "SET stock = 20", "WHERE game_id = 25;", "COMMIT;", "SELECT COUNT(*) FROM games", "WHERE stock = 20;"),
         L("BEGIN;", "UPDATE games", "SET stock = 20", "WHERE game_id = 11;", "UPDATE games", "SET stock = 20", "WHERE game_id = 25;", "COMMIT;", "SELECT COUNT(*) FROM games", "WHERE stock = 20;"), ["Take out the second BEGIN.", "4: two games had 20 in stock already."], broken=True),
    task("Challenge", "A sale with two games", "<p>Customer <strong>7</strong> buys 1 copy of game <strong>3</strong> and 1 copy of game <strong>17</strong> on 2026-12-01. Write the whole sale as one transaction: order 61, items 151 and 152, and both stock changes. Then show the title and stock of both games.</p>",
         L("-- A sale with two games"), L("-- A sale with two games", "BEGIN;", "INSERT INTO orders", "VALUES (61, 7, '2026-12-01');", "INSERT INTO order_items", "VALUES (151, 61, 3, 1),", "  (152, 61, 17, 1);", "UPDATE games", "SET stock = stock - 1", "WHERE game_id IN (3, 17);", "COMMIT;", "SELECT title, stock", "FROM games", "WHERE game_id IN (3, 17);"), ["Frost Dash has 37 and Garden Jump has 19.", "One UPDATE can change both games."])]},

 {"id": "rollback", "lesson": "rollback", "title": "ROLLBACK",
  "intro": "<p><strong>ROLLBACK</strong> undoes every change since BEGIN. Use it when you see a mistake, or when one step fails. It makes a set of changes <strong>all or nothing</strong>. After COMMIT, it is too late.</p>",
  "terms": terms("ROLLBACK", "All or nothing"),
  "steps": ["Write BEGIN before a risky change.",
            "Make the change.",
            "Look at the rows with SELECT.",
            "If they are right, use COMMIT. If they are wrong, use ROLLBACK."],
  "images": [im("sql2-rollback", "rollback"), im("sql2-safe-tools", "tools")],
  "example": {"title": "try a change, then undo it", "intro": "<p>Click <strong>Try it</strong> and press Run. Compare the two results.</p>",
              "code": L("BEGIN;", "UPDATE games", "SET stock = 0;", *RACER, "ROLLBACK;", *RACER),
              "explain": ["Inside the transaction, the stock is 0.", "After ROLLBACK, it is 12 again."]},
  "mistakes": [
    {"wrong": "UPDATE games\nSET price = 0;\nROLLBACK;", "why": "There is no BEGIN, so the change was saved straight away. ROLLBACK gives an error.", "right": "BEGIN;\nUPDATE games\nSET price = 0;\nROLLBACK;"},
    {"wrong": "BEGIN;\nUPDATE games\nSET price = 0;\nCOMMIT;\nROLLBACK;", "why": "COMMIT saved the mistake and ended the transaction.", "right": "BEGIN;\nUPDATE games\nSET price = 0;\nROLLBACK;"}],
  "remember": REM5[5],
  "practice": [
    task("Easy", "Bring them back", "<p>This code deletes every row in order_items, and stops there. Add one line to undo it. Then count the rows.</p>",
         L("BEGIN;", "DELETE FROM order_items;"), L("BEGIN;", "DELETE FROM order_items;", "ROLLBACK;", "SELECT COUNT(*)", "FROM order_items;"), ["150: every row is back."]),
    task("Medium", "Too late to undo", "<p>This code should try a change and undo it. It stops with an error. Fix it.</p>",
         L("UPDATE games", "SET stock = 99;", "ROLLBACK;", "SELECT MAX(stock) FROM games;"), L("BEGIN;", "UPDATE games", "SET stock = 99;", "ROLLBACK;", "SELECT MAX(stock) FROM games;"), ["Put BEGIN before the UPDATE. Press Reset database before you run it again.", "40, the biggest stock before the change."], broken=True),
    task("Challenge", "Undo, then do it right", "<p>The shop wants to take 2 off the price of <strong>Racing</strong> games only. This UPDATE changes every game. Undo it, make the right change in a new transaction and save it. Then show the highest price of the Racing games and of all games.</p>",
         L("BEGIN;", "UPDATE games", "SET price = price - 2;", "-- Undo it, then do it right"),
         L("BEGIN;", "UPDATE games", "SET price = price - 2;", "-- Undo it, then do it right", "ROLLBACK;", "BEGIN;", "UPDATE games", "SET price = price - 2", "WHERE genre = 'Racing';", "COMMIT;", "SELECT ROUND(MAX(price), 2)", "FROM games", "WHERE genre = 'Racing';", "SELECT MAX(price) FROM games;"), ["57.99 for Racing games and 59.99 for all games.", "ROLLBACK first, or the Racing games lose 4."])]},
]

notes = {"title": "Section 5 notes: Safe Changes",
         "summary": "Step-by-step notes for Section 5: UNIQUE and CHECK, foreign keys that work, ON DELETE choices, BEGIN and COMMIT, and ROLLBACK, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says
SHOWS = {"No minus ages": [("Rex", 3)], "Only two sizes": [("Blue", "Large")], "One score for each round": [("Ada", 1, 12), ("Ada", 2, 15)], "A game with no sales": [(39,)], "Delete in the right order": [(59,)],
         "Game reviews": [("Great fun", "Turbo Club")], "Delete the players too": [("Cleo", 2)], "Put the rule in the right place": [("Ada", None)], "Gifts for a customer": [("Mug", 8)], "Two new prices": [("Space Racer", 15), ("Drum Planet", 25)],
         "One BEGIN is enough": [(4,)], "A sale with two games": [("Frost Dash", 37), ("Garden Jump", 19)], "Bring them back": [(150,)], "Too late to undo": [(40,)], "Undo, then do it right": [(59.99,)]}


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, start, serr, _ = run(t["starter"])
            if err or not got or got[1] != SHOWS[t["title"]]:
                bad += 1; print("SOLUTION", c["id"], t["title"], err, got)
            if t["title"] == "Undo, then do it right" and every[0][1] != [(57.99,)]:
                bad += 1; print("RACING", every)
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
    if fk_db().execute("SELECT GROUP_CONCAT(stock) FROM games WHERE game_id IN (1, 3, 17)").fetchone()[0] != "12,38,20":
        bad += 1; print("FACT stock")
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-5.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-5.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
