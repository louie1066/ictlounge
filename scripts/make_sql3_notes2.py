"""Builds content/sql-course-3/notes-2.json (SQL Advanced Section 2 notes; key word cards, alt text and Remember points come from
make_sql3_section2.py). Run: python3 scripts/make_sql3_notes2.py
Same pattern as make_sql3_notes1.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. Every concept uses "shop-extra" (section 2 in course.json)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import EXTRA, L, step   # noqa: E402
from make_sql3_section2 import (T2, ALT2, REM2, WHO, EM, EML, ME, LISTS, EVERY, STOCKED, PAIR, LEVEL, BOTH, tree, person)   # noqa: E402
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T2, ALT2, REM2)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
end = lambda lines: lines[:-1] + [lines[-1] + ";"]   # noqa: E731
TRAINEE = step("trainees", L("SELECT staff_id, name", "FROM staff", "WHERE job = 'Trainee'"))
HELPERS = step("helpers", L("SELECT staff_id, name", "FROM staff", "WHERE job LIKE '%assistant'"))

concepts = [
 concept("self-join", "Self joins",
  "<p>A <strong>self join</strong> joins a table to itself. You need one when a row points to another row in the same table. In the <code>staff</code> table, <code>manager_id</code> holds the <code>staff_id</code> of that person's manager.</p>",
  ["Self join", "Two aliases", "Self-referencing key"],
  ["Write the table after FROM, with a short name, such as staff AS e.", "Join the same table again, with another short name, such as staff AS m.", "In ON, match the manager_id of the worker to the staff_id of the manager.", "Put a short name before every column in SELECT and WHERE."],
  ("sql3-self-join", "self"),
  ("workers and managers in different jobs", TRY + "<p>Then change Shop to Online.</p>", L("SELECT e.name, e.job,", "  m.name, m.job", *EM, "WHERE e.team = 'Shop';"),
   ["The first two columns come from the worker's copy.", "The last two come from the manager's copy.", "Cal is in the Shop team, and his manager is Ada."]),
  [("FROM staff\nINNER JOIN staff", "Both copies have the same name, so SQL cannot tell them apart.", "FROM staff AS e\nINNER JOIN staff AS m"),
   ("ON m.manager_id = e.staff_id", "This is the wrong way round. It puts each boss in the worker column.", "ON e.manager_id = m.staff_id")], 1,
  [task("Easy", "Who works for Gus?", "<p>Change this query, so that it shows the people who work for <strong>Gus</strong>.</p>", L("SELECT e.name", *EM, "WHERE m.name = 'Cal';"),
        L("SELECT e.name", *EM, "WHERE m.name = 'Gus';"), ["Only the name in the WHERE line changes.", "The test uses m, the manager's copy."]),
   task("Medium", "No short names", "<p>This query should show each worker and their manager. It stops with an error. Fix it.</p>", L("SELECT name, name", "FROM staff", "INNER JOIN staff", "ON manager_id = staff_id;"),
        L("SELECT e.name, m.name", *end(EM)), ["Give each copy a short name after AS.", "Then put e or m before every column."], broken=True),
   task("Challenge", "The same start year", "<p>Show each <strong>worker</strong> and their <strong>manager</strong>, if both started in the <strong>same year</strong>.</p>", L("-- The same start year"),
        L("-- The same start year", *WHO, *EM, "WHERE strftime('%Y',", "    e.started)", "  = strftime('%Y', m.started);"), ["strftime('%Y', ...) takes the year from a date.", "The answer has 2 rows, for Cal and Dot."])]),

 concept("left-self-join", "LEFT self joins",
  "<p>The boss has no manager, so an INNER self join leaves the boss out. A <strong>LEFT self join</strong> keeps everyone. It can also find the people who look after nobody.</p>",
  ["LEFT self join", "Top row"],
  ["Decide which copy must keep all its rows.", "Put that copy straight after FROM.", "Write LEFT JOIN and the other copy.", "Use COALESCE to show words in place of NULL.", "Check that the number of rows is right."],
  ("sql3-left-self-join", "left"),
  ("find the boss", TRY, L("SELECT e.name, e.job", *EML, "WHERE m.staff_id IS NULL;"),
   ["LEFT JOIN keeps Ada, with NULL in the manager's columns.", "The WHERE line keeps only the row with no match."]),
  [("FROM staff AS e\nINNER JOIN staff AS m", "The boss has no match, so INNER JOIN leaves her out.", "FROM staff AS e\nLEFT JOIN staff AS m"),
   ("COUNT(*) AS total", "This counts the manager's own row, so someone with no team shows 1.", "COUNT(e.staff_id) AS total")], 2,
  [task("Easy", "A dash for the boss", "<p>Change this query, so that Ada's manager shows as <code>-</code> and not as <code>No manager</code>.</p>", L("SELECT e.name,", "  COALESCE(m.name,", "    'No manager')", *end(EML)),
        L("SELECT e.name,", "  COALESCE(m.name, '-')", *end(EML)), ["Change only the words in quotes."]),
   task("Medium", "Somebody has 0", "<p>This query should count the people each person looks after. Moe looks after nobody, but he shows 1. Fix it.</p>", L("SELECT m.name, COUNT(*)", *ME, "GROUP BY m.staff_id, m.name;"),
        L("SELECT m.name,", "  COUNT(e.staff_id)", *ME, "GROUP BY m.staff_id, m.name;"), ["COUNT(*) counts every row, even one with no worker in it.", "COUNT(e.staff_id) does not count NULL."]),
   task("Challenge", "Free to help", "<p>Show the <strong>name</strong> and <strong>hours</strong> of the people in the <strong>Shop</strong> team who look after nobody. Put the most hours first.</p>", L("-- Free to help"),
        L("-- Free to help", "SELECT m.name, m.hours", *ME, "WHERE e.staff_id IS NULL", "AND m.team = 'Shop'", "ORDER BY m.hours DESC;"), ["Put the manager's copy on the left, and look for no worker.", "3 people: Ivy, Hal and Moe."])]),

 concept("walk-a-staff-tree", "Walking a tree",
  "<p>In a <strong>tree</strong>, each row has one row above it, up to the top. A recursive query can <strong>walk down</strong> from one person to everyone below, or <strong>walk up</strong> to the boss. You do not need to know how many levels there are.</p>",
  ["Tree", "Walk down", "Walk up"],
  ["Write WITH RECURSIVE and a name, such as tree.", "Write the starting row: one person, or the boss.", "Write UNION ALL.", "Join the staff table to the step itself.", "To go down, match s.manager_id to t.staff_id. To go up, match s.staff_id to t.manager_id."],
  [("sql3-staff-tree", "tree"), ("sql3-walk-down", "walk")],
  ("everyone below Cal, but not Cal", TRY + "<p>Then change Cal to Bea in both places.</p>", L(*tree(person("Cal")), "SELECT name FROM tree", "WHERE name <> 'Cal';"),
   ["The walk starts at Cal, so he is in the step.", "The main query leaves him out."]),
  [("WHERE manager_id = NULL", "Nothing is equal to NULL, so there is no starting row and the result is empty.", "WHERE manager_id IS NULL"),
   ("ON s.staff_id = t.staff_id", "Each round finds the same person again, so the query never ends.", "ON s.manager_id = t.staff_id")], 3,
  [task("Easy", "Everyone below Gus", "<p>Change this query, so that it shows <strong>Gus</strong> and everyone below him.</p>", L(*tree(person("Dot")), "SELECT name FROM tree;"),
        L(*tree(person("Gus")), "SELECT name FROM tree;"), ["Change only the name in the starting row.", "4 people: Gus, Joe, Kit and Nell."]),
   task("Medium", "Going the wrong way", "<p>This query should show Ivy and everyone <strong>above</strong> her. It shows only Ivy. Fix it.</p>", L(*tree(person("Ivy"), key=True, name="chain"), "SELECT name FROM chain;"),
        L(*tree(person("Ivy"), up=True, name="chain"), "SELECT name FROM chain;"), ["The ON line walks down, and nobody works for Ivy.", "Turn it round: ON s.staff_id = t.manager_id."]),
   task("Challenge", "Start from a job", "<p>How many people are in the <strong>Shop manager's</strong> part of the tree? Start with the person whose job is <code>Shop manager</code>, walk down, and show one number. Count the Shop manager too.</p>", L("-- The Shop manager's part"),
        L("-- The Shop manager's part", *tree("WHERE job = 'Shop manager'"), "SELECT COUNT(*) FROM tree;"), ["The starting row can test any column, such as job.", "7 people."])]),

 concept("levels-and-paths", "Levels and paths",
  "<p>A walk can carry extra columns. A <strong>level</strong> counts the steps from the top. A <strong>path</strong> joins the names from the top down to each person. Sort by the path to put the tree in order.</p>",
  ["Level", "Path", "Tree order"],
  ["In the starting row, write 1 AS level and name AS path.", "In the second SELECT, write t.level + 1.", "Then join the next name to the path of the person above, with ||.", "In the main query, write ORDER BY path."],
  ("sql3-levels-paths", "path"),
  ("only the first three levels", TRY + "<p>Then change 3 to 2.</p>", L(*tree(**BOTH), "SELECT level, path FROM tree", "WHERE level <= 3", "ORDER BY path;"),
   ["The step makes the whole tree.", "The main query keeps levels 1, 2 and 3: that is 7 people."]),
  [("s.level + 1", "The staff table has no level. The level is in the step, t.", "t.level + 1"),
   ("s.name || ' > ' || t.path", "This puts the new name in front, so the path is upside down.", "t.path || ' > ' || s.name")], 4,
  [task("Easy", "Start at 0", "<p>Some people call the top of a tree level 0. Change this query, so that Ada is level <strong>0</strong>.</p>", L(*tree(**LEVEL), "SELECT name, level FROM tree;"),
        L(*tree(cols=["  0 AS level"], more=["  t.level + 1"]), "SELECT name, level FROM tree;"), ["Change only the starting row.", "Every other level goes down by 1 too."]),
   task("Medium", "The path is upside down", "<p>Each path should start with Ada. Fix this query.</p>", L(*tree(cols=["  name AS path"], more=["  s.name || ' > ' || t.path"]), "SELECT path FROM tree", "ORDER BY path;"),
        L(*tree(cols=["  name AS path"], more=["  t.path || ' > ' || s.name"]), "SELECT path FROM tree", "ORDER BY path;"), ["The path of the person above comes first.", "The new name goes at the end."]),
   task("Challenge", "Furthest from the boss", "<p>Show the <strong>name</strong> of everyone on the <strong>lowest level</strong> of the tree. Find the level with a subquery. Do not type the number 5.</p>", L("-- Furthest from the boss"),
        L("-- Furthest from the boss", *tree(**LEVEL), "SELECT name FROM tree", "WHERE level = (", "  SELECT MAX(level)", "  FROM tree);"), ["The step is used twice, as in Section 1.", "Nell and Moe are on level 5."])]),

 concept("cross-join", "CROSS JOIN",
  "<p>A <strong>CROSS JOIN</strong> pairs every row with every row. Use it for short lists, to make a <strong>grid</strong> of every pair. To pair the rows of one table with each other, a self join with <code>&lt;</code> gives <strong>each pair once</strong>.</p>",
  ["CROSS JOIN", "Grid", "Each pair once"],
  ["Make two short lists, with DISTINCT.", "Multiply their row counts, to see how many pairs you will get.", "Write CROSS JOIN between them, with no ON line.", "To find the gaps, LEFT JOIN the real rows and look for NULL."],
  [("sql3-grid", "grid"), ("sql3-pairs", "pairs")],
  ("the gaps on PC", TRY + "<p>Then change PC to Handheld.</p>", L(*LISTS, "SELECT a.genre", *EVERY, *STOCKED, "WHERE g.game_id IS NULL", "AND b.platform = 'PC';"),
   ["The grid has 7 rows for PC, one for each genre.", "4 of them have no game."]),
  [("FROM customers\nCROSS JOIN orders", "This pairs every order with every customer, not only with its own.", "FROM customers AS c\nINNER JOIN orders AS o\nON o.customer_id\n  = c.customer_id"),
   ("ON a.staff_id <> b.staff_id", "Each pair comes twice, once each way round.", "ON a.staff_id < b.staff_id")], 5,
  [task("Easy", "How many pairs?", "<p>This query counts the pairs of customers and games. Change it, so that it counts the pairs of <strong>staff</strong> and <strong>games</strong>.</p>", L("SELECT COUNT(*)", "FROM customers", "CROSS JOIN games;"),
        L("SELECT COUNT(*)", "FROM staff", "CROSS JOIN games;"), ["14 x 40 = 560."]),
   task("Medium", "Trainees with themselves", "<p>The two trainees will work together for a day. This query should show <strong>one</strong> pair, but it shows 4 rows. Fix it.</p>", L(*TRAINEE, *PAIR, "FROM trainees AS a", "CROSS JOIN trainees AS b;"),
        L(*TRAINEE, *PAIR, "FROM trainees AS a", "INNER JOIN trainees AS b", "ON a.staff_id < b.staff_id;"), ["2 x 2 is 4, and that includes each person with themselves.", "The test < leaves one pair: Moe and Nell."]),
   task("Challenge", "Three assistants", "<p>The people with a job that ends in <code>assistant</code> work in pairs. Show each pair <strong>once</strong>. Put the smaller staff_id in the first column.</p>", L("-- Pairs of assistants"),
        L("-- Pairs of assistants", *HELPERS, *PAIR, "FROM helpers AS a", "INNER JOIN helpers AS b", "ON a.staff_id < b.staff_id;"), ["LIKE '%assistant' finds Fay, Hal and Ivy.", "3 people make 3 pairs."])]),
]

notes = {"title": "Section 2 notes: Tables That Join Themselves",
         "summary": "Step-by-step notes for Section 2: self joins, keeping the boss with LEFT JOIN, walking a staff tree, levels and paths, and CROSS JOIN, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"Who works for Gus?": [("Joe",), ("Kit",)], "No short names": 13, "The same start year": 2, "A dash for the boss": 14, "Somebody has 0": 14, "Free to help": [("Ivy", 25), ("Hal", 20), ("Moe", 15)],
         "Everyone below Gus": 4, "Going the wrong way": 4, "Start from a job": [(7,)], "Start at 0": 14, "The path is upside down": 14, "Furthest from the boss": 2,
         "How many pairs?": [(560,)], "Trainees with themselves": [("Moe", "Nell")], "Three assistants": 3}

if __name__ == "__main__":
    if check(concepts, SHOWS, EXTRA):
        sys.exit(1)
    save_notes(notes, 2)
