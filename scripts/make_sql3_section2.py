"""Builds content/sql-course-3/section-2.json (SQL Advanced, Section 2 Tables That Join Themselves). Run: python3 scripts/make_sql3_section2.py
Same pattern as make_sql3_section1.py. Every lesson uses "shop-extra" (set on section 2 in course.json): the small shop with a staff table
(scripts/make_shop_extra.py). Diagrams: scripts/make_sql3_diagrams.py (section_2). Notes: scripts/make_sql3_notes2.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import (EXTRA, L, RUNS, same, need, quiz, predict, fill, task, step, builder, TRY,   # noqa: E402
                                test_lessons, check_lines, save)

ALT2 = {
    "self": "One staff table, used as two copies. Copy e holds the workers and copy m holds the managers. Dot has manager_id 2 in copy e. An arrow goes from that 2 to staff_id 2 in copy m, which is Cal. So the result row is Dot, Cal.",
    "left": "INNER JOIN or LEFT JOIN. With INNER JOIN, the result has 13 people and Ada is missing, because her manager_id is NULL. With LEFT JOIN, the result has all 14 people, and Ada has NULL in the manager column.",
    "tree": "The staff tree. Ada is at the top. Bea and Cal are below Ada. Gus and Lou are below Bea. Dot and Edie are below Cal. Joe and Kit are below Gus, Ivy is below Dot, and Fay and Hal are below Edie. Nell is below Joe, and Moe is below Fay.",
    "walk": "Walking down the tree in rounds. The starting row is Cal. Round 1 finds Edie and Dot. Round 2 finds Fay, Hal and Ivy. Round 3 finds Moe. Round 4 finds nobody, so the query stops. That is 7 people.",
    "path": "Levels and paths. Ada is level 1 with the path Ada. Cal is level 2 with the path Ada > Cal. Dot is level 3 with the path Ada > Cal > Dot. Ivy is level 4 with the path Ada > Cal > Dot > Ivy. Each step down adds 1 to the level and one name to the path.",
    "grid": "A grid made with CROSS JOIN: 7 genres down the side and 4 platforms across the top, so 28 boxes. A number shows how many games the shop has. Nine boxes show 0: Adventure on Console, Music on Handheld, PC and Phone, Puzzle on PC, Racing on Phone, Sport on Handheld and PC, and Strategy on PC.",
    "pairs": "Three ways to pair Dot, Edie and Gus. With no test there are 9 pairs, and people are paired with themselves. With the test not equal there are 6 pairs, but Dot with Edie comes back as Edie with Dot. With the test less than there are 3 pairs, each one once.",
    "tools": "Which tool do you need? For one level up or down, such as a person and their manager, use a self join. For every level, such as the whole tree, use WITH RECURSIVE. For every possible pair, such as a grid, use CROSS JOIN.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T2 = {c["word"]: c for c in [
    _c("Self join", "Joins a table to itself, to link two rows in the same table.", "staff AS e INNER JOIN staff AS m"),
    _c("Two aliases", "Two short names for one table, so SQL knows which copy you mean.", "staff AS e, staff AS m"),
    _c("Self-referencing key", "A foreign key that points to a row in its own table.", "manager_id → staff_id"),
    _c("LEFT self join", "Keeps every row, even one with no partner in the table.", "staff AS e LEFT JOIN staff AS m", "LEFT JOIN"),
    _c("Top row", "The row with nobody above it.", "manager_id IS NULL"),
    _c("Tree", "Data where each row has one row above it, up to the top.", "Ada, then Cal, then Dot"),
    _c("Walk down", "Start with one person, then find the people below, again and again.", "ON s.manager_id = t.staff_id"),
    _c("Walk up", "Start with one person, then find each manager above.", "ON s.staff_id = t.manager_id"),
    _c("Level", "How many steps down the tree a row is. The top is level 1.", "t.level + 1"),
    _c("Path", "The names from the top down to a row, joined as text.", "Ada > Cal > Dot"),
    _c("Tree order", "Sorting by path, so people come under their manager.", "ORDER BY path"),
    _c("CROSS JOIN", "The keywords that pair every row with every row, on purpose.", "genres CROSS JOIN platforms", "CROSS JOIN"),
    _c("Grid", "Every possible pair, so you can see which ones are missing.", "7 genres x 4 platforms = 28"),
    _c("Each pair once", "A test that stops A with B coming back as B with A.", "a.staff_id < b.staff_id"),
]}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM2 = {
    1: ["Give the table two short names, such as e for employee and m for manager.", "Match the manager_id of one copy to the staff_id of the other.", "Put a short name before every column, because both copies have the same columns."],
    2: ["An INNER self join leaves out the boss, because the boss has no manager.", "Use LEFT JOIN to keep everyone.", "Use COALESCE to show words in place of NULL."],
    3: ["Start with one person, then join the staff table to the step itself.", "The query stops when it finds nobody new, so this tree needs no WHERE to stop it.", "To find the boss, write <code>IS NULL</code>, not <code>= NULL</code>."],
    4: ["Start the level at 1, and add 1 each time you go down.", "Start the path with the name, and add the next name with <code>||</code>.", "Sort by path to put people under their manager."],
    5: ["A CROSS JOIN has no ON line. It makes every pair.", "Multiply the row counts before you run it: 20,000 x 1,000 is 20 million rows.", "Use it for small lists, such as a grid of genres and platforms."],
    6: ["Use a self join to go up or down one level.", "Use a recursive query to go through every level.", "Use a CROSS JOIN only when you want every pair."],
}

# ---------- Code used more than once ----------
WHO = L("SELECT e.name AS worker,", "  m.name AS manager")
EM = L("FROM staff AS e", "INNER JOIN staff AS m", "ON e.manager_id = m.staff_id")
EML = L("FROM staff AS e", "LEFT JOIN staff AS m", "ON e.manager_id = m.staff_id")
ME = L("FROM staff AS m", "LEFT JOIN staff AS e", "ON e.manager_id = m.staff_id")
BOSS = "WHERE manager_id IS NULL"


def tree(start=BOSS, cols=(), more=(), up=False, name="tree", key=False):
    """A step that walks the staff table from one person. cols and more: extra columns for the starting row and for the next rows"""
    key = key or up
    first = ["SELECT staff_id, name" + ("," if key or cols else "")] + (["  manager_id" + ("," if cols else "")] if key else []) + list(cols)
    nxt = ["SELECT s.staff_id, s.name" + ("," if key or more else "")] + (["  s.manager_id" + ("," if more else "")] if key else []) + list(more)
    on = ["ON s.staff_id", "  = t.manager_id"] if up else ["ON s.manager_id", "  = t.staff_id"]
    return step(name, L(*first, "FROM staff", start, "UNION ALL", *nxt, f"FROM {name} AS t", "INNER JOIN staff AS s", *on), recursive=True)


def person(n):
    return f"WHERE name = '{n}'"


LEVEL = dict(cols=["  1 AS level"], more=["  t.level + 1"])
BOTH = dict(cols=["  1 AS level,", "  name AS path"], more=["  t.level + 1,", "  t.path || ' > ' || s.name"])
HOURS = dict(cols=["  hours"], more=["  s.hours"])
LISTS = L(*step("genres", L("SELECT DISTINCT genre", "FROM games"), last=False), *step("platforms", L("SELECT DISTINCT platform", "FROM games"), first=False))
EVERY = L("FROM genres AS a", "CROSS JOIN platforms AS b")
STOCKED = L("LEFT JOIN games AS g", "ON g.genre = a.genre", "AND g.platform = b.platform")
LEADERS = step("leaders", L("SELECT staff_id, name", "FROM staff", "WHERE job LIKE '%leader'"))
PAIR = L("SELECT a.name AS one,", "  b.name AS two")
REC = need("RECURSIVE")

lessons = []
learn, lesson = builder(T2, ALT2, REM2, lessons)

# ---------- Lesson 1 ----------
lesson("self-join", "Join a Table to Itself",
 "Find each person's manager when workers and managers are in the same table.",
 learn("Meet the staff",
   "<p>The Pixel Games Shop has 14 people. They are all in one new table, called <code>staff</code>. Look at the column <code>manager_id</code>. It holds the <code>staff_id</code> of that person's manager.</p>"
   "<p>A foreign key usually points to another table. This one points to its own table, so it is a <strong>self-referencing key</strong>.</p><!--term-->",
   ["Self-referencing key"], code=L("SELECT staff_id, name,", "  job, manager_id", "FROM staff;"),
   after=[TRY + ". Dot has manager_id 2, and staff_id 2 is Cal. So Cal is Dot's manager.", "Ada owns the shop. She has no manager, so her manager_id is empty.", "The Tables panel also lists <code>old_customers</code>. You will use it in Section 5."],
   cheat=[("manager_id INTEGER\n  REFERENCES staff(staff_id)", "A key that points to a row in the same table.")]),
 learn("One table, two copies",
   "<p>You want a list with each worker beside their manager. Both names are in the same column of the same table. How can one row show two of them?</p>"
   "<p>Use the table twice. This is a <strong>self join</strong>.</p><!--term--><p>Give each copy its own short name. These <strong>two aliases</strong> tell SQL which copy you mean. Here <code>e</code> is the employee (the worker), and <code>m</code> is the manager.</p><!--term-->",
   ["Self join", "Two aliases"], pic=("sql3-self-join", "self"), code=L(*WHO, *EM[:-1], EM[-1] + ";"),
   after=[TRY + ": 13 rows, one for each worker who has a manager.", "SQL does not really copy the table. It reads the same table two times.", "Read the ON line aloud: the worker's manager_id is the manager's staff_id."],
   cheat=[("FROM staff AS e\nINNER JOIN staff AS m\nON e.manager_id = m.staff_id", "Puts each worker beside their manager.")]),
 learn("Which name do you mean?",
   "<p>Both copies have a column called <code>name</code>. If you write only <code>name</code>, SQL cannot choose, so it stops with an error.</p>",
   code=L("SELECT name", *EM[:-1], EM[-1] + ";"), err="ambiguous column name",
   after=[TRY + ", and read the yellow box.", "Change <code>name</code> to <code>e.name</code>, and it works.", "MySQL and SQL Server need the two short names as well."], rem=1),
 quiz("Why does a self join need two aliases?", ["Both copies have the same table name and columns", "SQL allows only short table names in a join", "The aliases save two new tables in the database", "The query runs faster with short names"], "Without two names, SQL cannot tell the worker's copy from the manager's copy."),
 quiz("In the staff table, Fay has manager_id 4. What does the 4 mean?", ["Fay's manager is the person with staff_id 4", "Fay looks after 4 people", "Fay is the fourth person in the table", "Fay has worked for 4 managers"], "The key points to a row in the same table. The person with staff_id 4 is Edie."),
 predict("Predict: Dot's manager is Cal. What will this query show?",
   L("SELECT m.name", *EM, "WHERE e.name = 'Dot';"), ["Cal", "Dot", "Ivy", "Ada"], "The test finds Dot in the worker's copy. The SELECT line shows the name from the manager's copy."),
 fill("Complete the query to show each worker's job beside their manager's job.",
   L("SELECT e.job, [[m.job]]", "FROM staff AS e", "INNER JOIN staff AS m", "ON e.manager_id = [[m.staff_id]];"), ["e.staff_id", "job", "m.manager_id"], "The second job comes from the manager's copy, and the ON line ends at the manager's staff_id."),
 task("Spot the bug: upside down", "<p>This query should show each worker and their manager. It runs, but it says that Ada works for Cal. Fix it.</p>",
   L(*WHO, "FROM staff AS e", "INNER JOIN staff AS m", "ON m.manager_id = e.staff_id;"), "The ON line is the wrong way round. The worker (e) has the manager_id, and the manager (m) has the staff_id.",
   [same("Shows each worker with the right manager", "Match the worker's manager_id to the manager's staff_id."), need("JOIN"), RUNS],
   L(*WHO, *EM[:-1], EM[-1] + ";")),
 task("Your turn: Edie's team", "<p>Show the <strong>name</strong> and <strong>job</strong> of everyone whose manager is <strong>Edie</strong>. Use a self join, and test the manager's name.</p>",
   L("-- Who works for Edie?"), "SELECT e.name, e.job FROM staff AS e INNER JOIN staff AS m ON e.manager_id = m.staff_id WHERE m.name = 'Edie';",
   [same("Shows the 2 people who work for Edie", "Show the worker's name and job, where the manager's name is Edie."), need("JOIN"), RUNS],
   L("-- Who works for Edie?", "SELECT e.name, e.job", *EM, "WHERE m.name = 'Edie';")),
 task("Your turn: more hours", "<p>Hours are the hours in a working week. Show the <strong>worker</strong>, the <strong>manager</strong> and the <strong>worker's hours</strong> for everyone who works <strong>30 hours or more</strong> and has a manager.</p>",
   L("-- 30 hours or more", *WHO, *EM[:-1], EM[-1] + ";"), "Add e.hours to the SELECT line. After the ON line, add WHERE e.hours >= 30.",
   [same("Shows the right people, with their manager and hours", "Show three columns: the worker, the manager and e.hours. Keep the workers with 30 hours or more."), need("JOIN"), RUNS],
   L("-- 30 hours or more", "SELECT e.name AS worker,", "  m.name AS manager,", "  e.hours", *EM, "WHERE e.hours >= 30;")))

# ---------- Lesson 2 ----------
lesson("left-self-join", "Keep the Boss with LEFT JOIN",
 "Show everyone in the shop, even the person with no manager, and find who looks after nobody.",
 learn("Who is missing?",
   "<p>The shop has 14 people, but the list in the last lesson had 13 rows. Ada is missing. Her manager_id is NULL, so she has no match, and INNER JOIN leaves her out.</p>"
   "<p>A <strong>LEFT self join</strong> keeps every worker.</p><!--term--><p>Ada is the <strong>top row</strong>.</p><!--term-->",
   ["LEFT self join", "Top row"], pic=("sql3-left-self-join", "left"), code=L(*WHO, *EML[:-1], EML[-1] + ";"),
   after=[TRY + ": 14 rows. Ada is there, with NULL for her manager.", "The left table is <code>staff AS e</code>, so every worker stays.", "Always check the number of rows: 14 people, 14 rows."],
   cheat=[("FROM staff AS e\nLEFT JOIN staff AS m\nON e.manager_id = m.staff_id", "Keeps everyone, even the person with no manager.")]),
 learn("Words in place of NULL",
   "<p>NULL looks odd in a list for people to read. You met <code>COALESCE</code> in SQL Intermediate. It gives the first value that is not NULL.</p>",
   code=L("SELECT e.name AS worker,", "  COALESCE(m.name,", "    'No manager') AS manager", *EML[:-1], EML[-1] + ";"),
   after=[TRY + ". Ada's manager now says <code>No manager</code>.", "The other 13 rows do not change."],
   cheat=[("COALESCE(m.name, 'No manager')", "Shows words when there is no match.")]),
 learn("Look down, not up",
   "<p>Now turn the question round: who looks after <strong>nobody</strong>? Put the manager's copy on the left, and look for managers with no worker.</p>",
   code=L("SELECT m.name, m.job", *ME, "WHERE e.staff_id IS NULL;"),
   after=[TRY + ": 6 people look after nobody.", "The left copy is now <code>m</code>, so everyone is tested as a manager.", "<code>e.staff_id IS NULL</code> means that no worker was found."],
   cheat=[("FROM staff AS m\nLEFT JOIN staff AS e\nON e.manager_id = m.staff_id\nWHERE e.staff_id IS NULL", "Finds the people who look after nobody.")], rem=2),
 quiz("Why does an INNER self join leave Ada out?", ["Her manager_id is NULL, so nothing matches it", "She is the first row in the table", "She works more hours than the others", "Her name is in the manager column already"], "NULL never matches a staff_id, so INNER JOIN has no pair for her."),
 quiz("Which copy goes first, straight after FROM, to keep every worker in a LEFT JOIN?", ["The worker's copy", "The manager's copy", "Either copy, it makes no difference", "The copy with fewer rows"], "LEFT JOIN keeps every row of the table named before it."),
 predict("Predict: 14 people work at the shop, and only Ada has no manager. What will this query show?",
   L("SELECT COUNT(m.staff_id)", *EML[:-1], EML[-1] + ";"), ["13", "14", "1", "0"], "The join gives 14 rows, but COUNT of a column does not count NULL. Ada's row has NULL there."),
 fill("Complete the query to find the person with no manager.",
   L("SELECT e.name", "FROM staff AS e", "[[LEFT JOIN]] staff AS m", "ON e.manager_id = m.staff_id", "WHERE m.staff_id [[IS NULL]];"), ["INNER JOIN", "= NULL", "IS NOT NULL"], "LEFT JOIN keeps the person with no match, and IS NULL finds the empty value."),
 task("Spot the bug: 13 people", "<p>This list should show all 14 people, with <code>No manager</code> for Ada. Ada is missing. Fix it.</p>",
   L("SELECT e.name AS worker,", "  COALESCE(m.name,", "    'No manager') AS manager", *EM[:-1], EM[-1] + ";"), "COALESCE is right, but INNER JOIN has already dropped Ada. Change the kind of join.",
   [same("Shows all 14 people, with No manager for Ada", "Keep every worker, even with no match."), need("LEFT JOIN"), RUNS],
   L("SELECT e.name AS worker,", "  COALESCE(m.name,", "    'No manager') AS manager", *EML[:-1], EML[-1] + ";")),
 task("Your turn: jobs, with the boss", "<p>Show each person's <strong>name</strong>, their <strong>job</strong> and their <strong>manager's job</strong>. Show all 14 people. For Ada, show <code>Nobody</code> in the last column.</p>",
   L("-- Jobs, with the boss"), "SELECT e.name, e.job, COALESCE(m.job, 'Nobody') FROM staff AS e LEFT JOIN staff AS m ON e.manager_id = m.staff_id;",
   [same("Shows 14 people, with Nobody for Ada", "Show e.name, e.job and the manager's job. Use COALESCE for the empty one."), need("LEFT JOIN"), RUNS],
   L("-- Jobs, with the boss", "SELECT e.name, e.job,", "  COALESCE(m.job, 'Nobody')", *EML[:-1], EML[-1] + ";")),
 task("Your turn: count each team", "<p>For all 14 people, show the <strong>name</strong> and <strong>how many people</strong> they look after directly. Someone who looks after nobody must show 0. Put the biggest number first. For the same number, use A to Z order of name.</p>",
   L("-- How many do they manage?", "SELECT m.name", *ME[:-1], ME[-1] + ";"), "Add COUNT(e.staff_id) AS total to the SELECT line. Then GROUP BY m.staff_id, m.name and ORDER BY total DESC, m.name.",
   [same("Shows 14 people with the right counts, biggest first", "Count e.staff_id for each manager, so that nobody gives 0. Sort by the count, then by name.", order=True), need("LEFT JOIN"), need("GROUP BY"), RUNS],
   L("-- How many do they manage?", "SELECT m.name,", "  COUNT(e.staff_id) AS total", *ME, "GROUP BY m.staff_id, m.name", "ORDER BY total DESC, m.name;")))

# ---------- Lesson 3 ----------
CAL = tree(person("Cal"))
lesson("walk-a-staff-tree", "Walk Down a Staff Tree",
 "Use a recursive query to find everyone below a person, however many levels there are.",
 learn("The shop is a tree",
   "<p>Cal looks after Edie and Dot. Edie looks after Fay and Hal, and Fay looks after Moe. When each row has one row above it, the data makes a <strong>tree</strong>.</p><!--term-->"
   "<p>One self join goes down one level. Two self joins go down two levels. But how many levels are there? You should not have to know.</p>",
   ["Tree"], pic=("sql3-staff-tree", "tree"), code=L("SELECT a.name,", "  b.name AS below,", "  c.name AS two_below", "FROM staff AS a", "INNER JOIN staff AS b", "ON b.manager_id = a.staff_id", "INNER JOIN staff AS c", "ON c.manager_id = b.staff_id", "WHERE a.name = 'Cal';"),
   after=[TRY + ": 3 rows, for Fay, Hal and Ivy.", "Moe is missing, because he is three levels below Cal.", "Trees are everywhere: folders on a computer, family trees and replies to a comment."]),
 learn("Go down until nobody is left",
   "<p>A recursive query can <strong>walk down</strong> the tree.</p><!--term--><p>The starting row is one person. The second SELECT joins the staff table to the step itself, and finds the people who work for the rows it has just found.</p>",
   ["Walk down"], pic=("sql3-walk-down", "walk"), code=L(*CAL, "SELECT name FROM tree;"),
   after=[TRY + ": 7 people, Cal and everyone below him.", "In the ON line, <code>t</code> is a person already found, and <code>s</code> is somebody who works for them.", "There is no WHERE to stop it. When a round finds nobody new, the query ends."],
   cheat=[("WITH RECURSIVE tree AS (\n  SELECT ... the first person\n  UNION ALL\n  SELECT s.staff_id, s.name\n  FROM tree AS t\n  INNER JOIN staff AS s\n  ON s.manager_id = t.staff_id)", "Finds a person and everyone below.")]),
 learn("Start at the top",
   "<p>To get the whole shop, start with the boss. The boss is the person whose manager_id is NULL.</p>",
   code=L(*tree(), "SELECT COUNT(*) FROM tree;"),
   after=[TRY + ": 14, so everyone is in the tree.", "Only the starting row has changed.", "This is a good test of the data. If the answer were 13, somebody would not be linked to the boss."],
   cheat=[("WHERE manager_id IS NULL", "Starts at the top of the tree.")]),
 learn("Go up instead",
   "<p>Who is above Moe? <strong>Walk up</strong> the tree: turn the ON line round, so that each round finds the manager of the last person.</p><!--term--><p>The step must also give the <code>manager_id</code>, because the next round needs it.</p>",
   ["Walk up"], code=L(*tree(person("Moe"), up=True, name="chain"), "SELECT name FROM chain;"),
   after=[TRY + ": Moe, Fay, Edie, Cal and Ada.", "It stops at Ada, because her manager_id is NULL and nobody matches it.", "This is how a computer finds the folder path of a file."],
   cheat=[("ON s.staff_id = t.manager_id", "Walks up: finds the manager of the last person.")], rem=3),
 quiz("What stops the walk down a staff tree?", ["A round that finds nobody new", "A LIMIT line that SQL adds for you", "The word RECURSIVE", "The end of the staff table"], "Each round looks for people below the last ones found. When there are none, the query is done."),
 quiz("Which ON line walks down, from a manager to the workers?", ["ON s.manager_id = t.staff_id", "ON s.staff_id = t.manager_id", "ON s.staff_id = t.staff_id", "ON s.name = t.name"], "t is a person already found. It looks for people (s) whose manager is that person."),
 predict("Predict: Dot looks after Ivy, and Ivy looks after nobody. What will this query show?",
   L(*tree(person("Dot")), "SELECT COUNT(*) FROM tree;"), ["2", "1", "3", "14"], "The starting row is Dot, and one round finds Ivy. The next round finds nobody."),
 fill("Complete the query to find Bea and everyone below her.",
   L("WITH RECURSIVE tree AS (", "  SELECT staff_id, name", "  FROM staff", "  WHERE name = 'Bea'", "  [[UNION ALL]]", "  SELECT s.staff_id, s.name", "  FROM [[tree]] AS t", "  INNER JOIN staff AS s", "  ON s.manager_id", "    = t.staff_id)", "SELECT name FROM tree;"), ["GROUP BY", "staff", "games"], "UNION ALL adds the new rows to the list, and the step reads from itself."),
 task("Spot the bug: an empty tree", "<p>This query should list all 14 people. It runs, but it shows no rows. Fix it.</p>",
   L(*tree("WHERE manager_id = NULL"), "SELECT name FROM tree;"), "Nothing is ever equal to NULL, so the starting row is not found. Use IS NULL.",
   [same("Shows all 14 people", "Start with the person whose manager_id is NULL."), REC, RUNS],
   L(*tree(), "SELECT name FROM tree;")),
 task("Your turn: Edie and her people", "<p>Show the <strong>name</strong> of Edie and everyone below her, at every level.</p>",
   L("-- Edie and her people"), "Copy the walk down query from this lesson. Change the starting row to WHERE name = 'Edie'.",
   [same("Shows Edie and the 3 people below her", "Start with Edie, then walk down."), REC, RUNS],
   L("-- Edie and her people", *tree(person("Edie")), "SELECT name FROM tree;")),
 task("Your turn: who is above Nell?", "<p>Show the <strong>name</strong> of each person <strong>above</strong> Nell, up to Ada. Do not show Nell.</p>",
   L("-- Who is above Nell?"), "Walk up from Nell, with manager_id in both SELECT lines and ON s.staff_id = t.manager_id. In the main query, add WHERE name <> 'Nell'.",
   [same("Shows the 4 people above Nell", "Start with Nell and walk up. Leave Nell out in the main query."), REC, RUNS],
   L("-- Who is above Nell?", *tree(person("Nell"), up=True, name="chain"), "SELECT name FROM chain", "WHERE name <> 'Nell';")))

# ---------- Lesson 4 ----------
lesson("levels-and-paths", "Levels and Paths",
 "Number each level of the tree, and build a path that shows how a person is linked to the boss.",
 learn("Count the levels",
   "<p>How far is each person from the top? Add a column to the walk. The starting row is <strong>level</strong> 1, and each round adds 1.</p><!--term-->",
   ["Level"], code=L(*tree(**LEVEL), "SELECT name, level FROM tree;"),
   after=[TRY + ". Ada is level 1, Bea and Cal are level 2, and so on down to level 5.", "The first SELECT names the column with <code>1 AS level</code>.", "The second SELECT uses the level of the person above: <code>t.level + 1</code>."],
   cheat=[("1 AS level\n...\nt.level + 1", "Counts how many steps down the tree a row is.")]),
 learn("Build a path",
   "<p>A <strong>path</strong> is all the names from the top down to one person.</p><!--term--><p>Build it in the same way. Start with the name. In each round, take the path of the person above, and join the next name to it with <code>||</code>.</p>",
   ["Path"], pic=("sql3-levels-paths", "path"), code=L(*tree(**BOTH), "SELECT level, path FROM tree;"),
   after=[TRY + ". Read Moe's row: Ada > Cal > Edie > Fay > Moe.", "The part in quotes, <code>' &gt; '</code>, is only text. You could use <code>' / '</code> instead.", "Each level has one more name in its path."],
   cheat=[("name AS path\n...\nt.path || ' > ' || s.name", "Joins the names from the top down to each person.")]),
 learn("Put the tree in order",
   "<p>The rows come out level by level, so Moe is a long way from Fay. Sort by the path, and each person comes under their manager. This is <strong>tree order</strong>.</p><!--term-->",
   ["Tree order"], code=L(*tree(**BOTH), "SELECT level, name FROM tree", "ORDER BY path;"),
   after=[TRY + ". Bea's people come first, then Cal's people.", "It works because a person's path starts with the path of their manager.", "Change <code>level, name</code> to <code>path</code> to see why."],
   cheat=[("ORDER BY path", "Puts each person under their manager.")]),
 learn("If you use MySQL or SQL Server",
   "<p>In these databases the starting row also decides how much text the path can hold, so <code>name AS path</code> may be too small for the longer paths. Make it wider in the <strong>starting row</strong>:</p>"
   "<ul><li><strong>MySQL:</strong> <code>CAST(name AS CHAR(200))</code>. Join text with <code>CONCAT(t.path, ' &gt; ', s.name)</code>.</li>"
   "<li><strong>SQL Server:</strong> <code>CAST(name AS VARCHAR(200))</code>. The second SELECT needs the same CAST round the whole path. Join text with <code>+</code> or CONCAT, and write WITH, not WITH RECURSIVE.</li><li><strong>SQLite</strong> (this course): no change is needed.</li></ul>", rem=4),
 quiz("Cal is level 2. Dot works for Cal. What is Dot's level?", ["3", "2", "1", "4"], "Each step down adds 1 to the level of the person above."),
 quiz("Why does ORDER BY path put Dot under Cal?", ["Dot's path starts with Cal's path", "Dot has a bigger staff_id than Cal", "D comes after C in the alphabet", "Dot started work after Cal"], "Ada > Cal > Dot begins with Ada > Cal, so it comes after Cal and before anyone who is not in Cal's part."),
 predict("Predict: the levels have 1, 2, 4, 5 and 2 people. What will this query show?",
   L(*tree(**LEVEL), "SELECT MAX(level) FROM tree;"), ["5", "14", "2", "4"], "MAX finds the biggest level. The tree has 5 levels."),
 fill("Complete the lines that count the levels.",
   L("WITH RECURSIVE tree AS (", "  SELECT staff_id, name,", "    [[1 AS level]]", "  FROM staff", "  WHERE manager_id IS NULL", "  UNION ALL", "  SELECT s.staff_id, s.name,", "    [[t.level + 1]]", "  FROM tree AS t", "  INNER JOIN staff AS s", "  ON s.manager_id", "    = t.staff_id)", "SELECT name, level FROM tree;"), ["s.level + 1", "level AS 1", "COUNT(*)"], "The top row is level 1. Every other row is one more than the row above it, which is t."),
 task("Spot the bug: everyone is level 2", "<p>This query should number the levels from 1 to 5. Everyone below Ada shows level 2. Fix it.</p>",
   L(*tree(cols=["  1 AS level"], more=["  1 + 1"]), "SELECT name, level FROM tree;"), "1 + 1 is always 2. Use the level of the person above, t.level.",
   [same("Shows 14 people, with levels from 1 to 5", "Add 1 to the level of the person above."), REC, RUNS],
   L(*tree(**LEVEL), "SELECT name, level FROM tree;")),
 task("Your turn: people on each level", "<p>The step gives each person's level. Show each <strong>level</strong> and the <strong>number of people</strong> on it, with level 1 at the top.</p>",
   L("-- People on each level", *tree(**LEVEL), "SELECT name, level FROM tree;"), "Change only the main query: SELECT level, COUNT(*) FROM tree GROUP BY level ORDER BY level;",
   [same("Shows 5 levels with the right number of people", "Group the tree by level, count the rows, and put level 1 first.", order=True), REC, need("GROUP BY"), RUNS],
   L("-- People on each level", *tree(**LEVEL), "SELECT level, COUNT(*)", "FROM tree", "GROUP BY level", "ORDER BY level;")),
 task("Your turn: Bea's part of the tree", "<p>Start at <strong>Bea</strong>, and walk down. Show only the <strong>path</strong> of each person, in tree order. Put <code> / </code> between the names, so that the second row is <code>Bea / Gus</code>.</p>",
   L("-- Bea's part of the tree"), "Start with WHERE name = 'Bea' and name AS path. In the second SELECT, write t.path || ' / ' || s.name. End with ORDER BY path.",
   [same("Shows 6 paths, from Bea down, in tree order", "Each path starts with Bea, and has a space, / and a space between the names.", order=True), REC, RUNS],
   L("-- Bea's part of the tree", *tree(person("Bea"), cols=["  name AS path"], more=["  t.path || ' / ' || s.name"]), "SELECT path FROM tree", "ORDER BY path;")))

# ---------- Lesson 5 ----------
lesson("cross-join", "Every Pair with CROSS JOIN",
 "Make every possible pair on purpose, find the gaps, and know when a cross join is a bad idea.",
 learn("Pair everything, on purpose",
   "<p>In SQL Intermediate, you made a cross join by accident when you forgot the ON line. But sometimes every pair is just what you need. Then write <strong>CROSS JOIN</strong>, to show that you mean it.</p><!--term-->"
   "<p>The games have 7 genres and 4 platforms. What are all the pairs?</p>",
   ["CROSS JOIN"], code=L(*LISTS, "SELECT a.genre, b.platform", *EVERY[:-1], EVERY[-1] + ";"),
   after=[TRY + ": 28 rows, because 7 x 4 is 28.", "The two steps make short lists, with no repeats.", "There is no ON line, because nothing has to match."],
   cheat=[("FROM genres AS a\nCROSS JOIN platforms AS b", "Every genre with every platform. No ON line.")]),
 learn("Find the gaps",
   "<p>All the pairs together make a <strong>grid</strong>.</p><!--term--><p>Now LEFT JOIN the real games to the grid. A pair with no game is a gap in the shop. It is like the calendar in Section 1: first make every row, then look for the empty ones.</p>",
   ["Grid"], pic=("sql3-grid", "grid"), code=L(*LISTS, "SELECT a.genre, b.platform", *EVERY, *STOCKED, "WHERE g.game_id IS NULL;"),
   after=[TRY + ": 9 gaps. The shop has no Racing game for a phone.", "The ON line has two tests, and both must be true.", "GROUP BY on its own could never show these, because there are no rows to group."],
   cheat=[("CROSS JOIN platforms AS b\nLEFT JOIN games AS g\nON ... AND ...\nWHERE g.game_id IS NULL", "Finds the pairs that do not exist yet.")]),
 learn("When to avoid it",
   "<p>A cross join grows very fast. Here are two small tables, 25 customers and 40 games.</p>",
   code=L("SELECT COUNT(*)", "FROM customers", "CROSS JOIN games;"),
   after=[TRY + ": 1,000 rows from two small tables.", "The big shop has 20,000 customers and 1,000 games. That would be 20 million rows.", "Multiply first. If the number is huge, you probably want a join with an ON line."]),
 learn("Each pair once",
   "<p>The three team leaders each have a chat with one another. Which pairs are there? A self join with no ON line gives 9 rows. Gus even meets Gus, and Dot with Edie comes back as Edie with Dot.</p>"
   "<p>The test <code>&lt;</code> gives <strong>each pair once</strong>.</p><!--term-->",
   ["Each pair once"], pic=("sql3-pairs", "pairs"), code=L(*LEADERS, *PAIR, "FROM leaders AS a", "INNER JOIN leaders AS b", "ON a.staff_id < b.staff_id;"),
   after=[TRY + ": 3 pairs.", "Nobody is paired with themselves, because no number is less than itself.", "Only one way round passes the test, because 4 &lt; 5 is true and 5 &lt; 4 is false."],
   cheat=[("ON a.staff_id < b.staff_id", "Pairs rows of one table, each pair once.")], rem=5),
 quiz("One list has 10 rows, and another has 6. How many rows does a CROSS JOIN give?", ["60", "16", "10", "4"], "Every row is paired with every row, so multiply: 10 x 6 = 60."),
 quiz("Which job needs a CROSS JOIN?", ["Every shirt size with every colour", "Each order with its customer", "Each worker with their manager", "Each game with its number of sales"], "Sizes and colours have no link between them, and you want every pair. The other jobs match a key."),
 predict("Predict: there are 3 team leaders. How many rows will this query count?",
   L(*LEADERS, "SELECT COUNT(*)", "FROM leaders AS a", "CROSS JOIN leaders AS b;"), ["9", "3", "6", "14"], "3 x 3 is 9. That includes each person paired with themselves."),
 fill("Complete the query to make every pair of team and platform.",
   L("WITH teams AS (", "  SELECT DISTINCT team", "  FROM staff),", "platforms AS (", "  SELECT [[DISTINCT]] platform", "  FROM games)", "SELECT t.team, p.platform", "FROM teams AS t", "[[CROSS JOIN]] platforms AS p;"), ["LEFT JOIN", "COUNT", "ON"], "DISTINCT keeps each platform once, and CROSS JOIN pairs them all with no ON line."),
 task("Spot the bug: seen twice", "<p>This query should show each pair of team leaders <strong>once</strong>. It shows 6 rows, because each pair is there twice. Fix it.</p>",
   L(*LEADERS, *PAIR, "FROM leaders AS a", "INNER JOIN leaders AS b", "ON a.staff_id <> b.staff_id;"), "The test <> only stops people meeting themselves. Use < so that only one way round is true.",
   [same("Shows 3 pairs, each one once", "Pair each leader only with the leaders who have a bigger staff_id."), need("JOIN"), RUNS],
   L(*LEADERS, *PAIR, "FROM leaders AS a", "INNER JOIN leaders AS b", "ON a.staff_id < b.staff_id;")),
 task("Your turn: the weekend rota", "<p>The step <code>days</code> has two rows, Sat and Sun. Show every <strong>name</strong> in the <strong>Online</strong> team with every <strong>day</strong>, so that the manager can tick the boxes.</p>",
   L("-- The weekend rota", *step("days", L("SELECT 'Sat' AS day", "UNION ALL", "SELECT 'Sun'"))), "SELECT s.name, d.day FROM staff AS s CROSS JOIN days AS d WHERE s.team = 'Online';",
   [same("Shows 12 rows: 6 people, 2 days", "Pair each person in the Online team with each day."), need("CROSS JOIN"), RUNS],
   L("-- The weekend rota", *step("days", L("SELECT 'Sat' AS day", "UNION ALL", "SELECT 'Sun'")), "SELECT s.name, d.day", "FROM staff AS s", "CROSS JOIN days AS d", "WHERE s.team = 'Online';")),
 task("Your turn: count every box", "<p>Show each <strong>genre</strong>, each <strong>platform</strong> and the <strong>number of games</strong> for that pair. A gap must show 0, so there are 28 rows.</p>",
   L("-- Count every box", *LISTS), "CROSS JOIN the two steps, LEFT JOIN games on genre and platform, then COUNT(g.game_id) and GROUP BY a.genre, b.platform.",
   [same("Shows 28 rows, with 0 for a gap", "Start from every pair, LEFT JOIN the games, and count g.game_id for each genre and platform."), need("CROSS JOIN"), need("LEFT JOIN"), RUNS],
   L("-- Count every box", *LISTS, "SELECT a.genre, b.platform,", "  COUNT(g.game_id) AS total", *EVERY, *STOCKED, "GROUP BY a.genre, b.platform;")))

# ---------- Lesson 6 ----------
P = "Who Works for Whom? {} of 6: {}"
lesson("section-2-quiz-and-project", "Section 2 Quiz and Project: Who Works for Whom?",
 "Check what you know about self joins and trees, then answer six questions about the shop's staff.",
 learn("Which tool do you need?",
   "<p>Three tools link rows in this section. Look at the picture, then try the quiz and the project.</p><p>Before you write a query, ask: do I need one level, every level, or every pair?</p>", pic=("sql3-tree-tools", "tools"), rem=6),
 quiz("You want each person's manager, and nobody further up. What do you need?", ["A self join", "A recursive query", "A CROSS JOIN", "A UNION ALL"], "One level up needs one self join. Recursive queries are for every level."),
 quiz("A folder can be inside another folder, and so on. You want everything inside one folder. What do you need?", ["A recursive query", "One self join", "A CROSS JOIN", "A GROUP BY"], "You do not know how many levels there are, so walk down until nothing is left."),
 quiz("A self join shows 13 of the 14 people. What is the most likely reason?", ["It is an INNER JOIN, and one person has no manager", "One person is in the table twice", "It needs a third alias", "The table needs a WHERE line"], "The top row has no match. LEFT JOIN keeps it."),
 predict("Predict: Joe looks after Nell, and Nell looks after nobody. What will this query show?",
   L(*tree(person("Joe"), **LEVEL), "SELECT MAX(level) FROM tree;"), ["2", "1", "5", "4"], "The walk starts at Joe with level 1, so Nell is level 2. The level counts from the starting row."),
 fill("Complete the query to find people who work more hours than their manager.",
   L("SELECT e.name", "FROM staff AS e", "INNER JOIN staff AS m", "ON [[e.manager_id]]", "  = m.staff_id", "WHERE e.hours > [[m.hours]];"), ["e.hours", "e.staff_id", "hours"], "The join puts the two people side by side. Then you can compare their hours."),
 task(P.format(1, "the staff list"), "<p>The owner wants to understand her team. Each task answers one of her questions.</p><p>Show each person's <strong>name</strong>, their <strong>job</strong> and their <strong>manager's name</strong>. Show all 14 people, with <code>No manager</code> for Ada.</p>",
   L("-- Job 1: the staff list"), "Use a LEFT self join, with COALESCE(m.name, 'No manager') for the last column.",
   [same("Shows 14 people, with No manager for Ada", "Show e.name, e.job and the manager's name. Keep every person."), need("LEFT JOIN"), RUNS],
   L("-- Job 1: the staff list", "SELECT e.name, e.job,", "  COALESCE(m.name,", "    'No manager') AS manager", *EML[:-1], EML[-1] + ";"), project=True),
 task(P.format(2, "who is in charge?"), "<p>Show the <strong>name</strong> of each manager and <strong>how many people</strong> they look after directly. Show only people who look after somebody. Put the biggest number first. For the same number, use A to Z order of name.</p>",
   L("-- Job 2: who is in charge?"), "Use an INNER self join. SELECT m.name, COUNT(*) AS total, then GROUP BY m.staff_id, m.name and ORDER BY total DESC, m.name.",
   [same("Shows 8 managers with the right counts, biggest first", "Group by the manager, count the workers, and sort by the count, then by name.", order=True), need("JOIN"), need("GROUP BY"), RUNS],
   L("-- Job 2: who is in charge?", "SELECT m.name,", "  COUNT(*) AS total", *EM, "GROUP BY m.staff_id, m.name", "ORDER BY total DESC, m.name;"), project=True),
 task(P.format(3, "here before the manager"), "<p>Who started work at the shop <strong>before</strong> their own manager did? Show the <strong>worker</strong> and the <strong>manager</strong>.</p><ul><li>The date is in the column <code>started</code>.</li><li>Dates like 2020-11-02 can be compared with &lt; and &gt;.</li></ul>",
   L("-- Job 3: here before them"), "Use the self join, then WHERE e.started < m.started.",
   [same("Shows the 2 people who started before their manager", "Compare the started date of the worker and the manager."), need("JOIN"), RUNS],
   L("-- Job 3: here before them", *WHO, *EM, "WHERE e.started < m.started;"), project=True),
 task(P.format(4, "the whole tree"), "<p>Show the <strong>level</strong> and the <strong>path</strong> of all 14 people, in tree order. Ada is level 1. Put <code> &gt; </code> between the names, as in <code>Ada &gt; Cal &gt; Dot</code>.</p>",
   L("-- Job 4: the whole tree"), "Start with 1 AS level, name AS path for the boss. Then t.level + 1 and t.path || ' > ' || s.name. End with ORDER BY path.",
   [same("Shows 14 rows with level and path, in tree order", "Start at the boss, add 1 to the level and a name to the path, and sort by path.", order=True), REC, RUNS],
   L("-- Job 4: the whole tree", *tree(**BOTH), "SELECT level, path FROM tree", "ORDER BY path;"), project=True),
 task(P.format(5, "Bea's hours"), "<p>Bea wants to know the size of her part of the shop. Count <strong>Bea and everyone below her</strong>, and add up their <strong>hours</strong>. Show both numbers in one row.</p>",
   L("-- Job 5: Bea's hours"), "Walk down from Bea, with hours in the first SELECT and s.hours in the second. Then SELECT COUNT(*), SUM(hours) FROM tree;",
   [same("Shows 6 people and 165 hours", "Walk down from Bea, then count the rows and add up the hours."), REC, need("SUM"), RUNS],
   L("-- Job 5: Bea's hours", *tree(person("Bea"), **HOURS), "SELECT COUNT(*), SUM(hours)", "FROM tree;"), project=True),
 task(P.format(6, "the games tournament"), "<p>The <strong>Online</strong> team has a games tournament. Everyone plays everyone else <strong>once</strong>. Show the two names in each match.</p><ul><li>The person with the smaller staff_id goes in the first column.</li><li>Well done: that is the last question!</li></ul>",
   L("-- Job 6: the tournament", *step("players", L("SELECT staff_id, name", "FROM staff", "WHERE team = 'Online'"))), "Join players AS a to players AS b with ON a.staff_id < b.staff_id, and show both names.",
   [same("Shows 15 matches, each pair once", "Pair each player with the players who have a bigger staff_id."), need("JOIN"), RUNS],
   L("-- Job 6: the tournament", *step("players", L("SELECT staff_id, name", "FROM staff", "WHERE team = 'Online'")), *PAIR, "FROM players AS a", "INNER JOIN players AS b", "ON a.staff_id < b.staff_id;"), project=True))

# Numbers the text states, checked by --test: (database, query, value)
_j = " ".join(EM)
FACTS = [(EXTRA, q, n) for q, n in [
    ("SELECT COUNT(*) FROM staff", 14), (f"SELECT COUNT(*) {_j}", 13), (f"SELECT COUNT(DISTINCT m.staff_id) {_j}", 8), ("SELECT name FROM staff WHERE staff_id = 4", "Edie"),
    ("SELECT GROUP_CONCAT(name) FROM staff WHERE manager_id IS NULL", "Ada"), (f"SELECT GROUP_CONCAT(e.name) {_j} WHERE e.started < m.started", "Dot,Hal"),
    ("SELECT COUNT(DISTINCT genre) FROM games", 7), ("SELECT COUNT(DISTINCT platform) FROM games", 4), ("SELECT COUNT(*) FROM customers", 25), ("SELECT COUNT(*) FROM games", 40),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing' AND platform = 'Phone'", 0), ("SELECT COUNT(*) FROM staff WHERE team = 'Online'", 6), ("SELECT COUNT(DISTINCT genre || platform) FROM games", 19)]]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, EXTRA) else 0)
    save(lessons, 2)
