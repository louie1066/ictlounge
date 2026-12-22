"""Builds content/sql-course-3/section-5.json (SQL Advanced, Section 5 Combining and Cleaning Data). Run: python3 scripts/make_sql3_section5.py
Same pattern as make_sql3_section4.py. Every lesson uses "shop-extra" (set on section 5 in course.json): the small shop, the staff table and
old_customers, a messy list of 30 rows for 24 people (make_shop_extra.py).
Diagrams: scripts/make_sql3_diagrams.py (section_5). Notes: scripts/make_sql3_notes5.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section6 import state, peek   # noqa: E402
from make_sql3_section1 import (EXTRA, L, RUNS, same, need, quiz, predict, fill, task, step, builder, TRY,   # noqa: E402
                                test_lessons, check_lines, save)

ALT5 = {
    "union": "UNION and UNION ALL. The first list is 1, 2, 3 and the second list is 2, 3, 4. UNION gives 1, 2, 3, 4, with no repeats. UNION ALL gives 1, 2, 3, 2, 3, 4, which is every row from both lists.",
    "sets": "Two circles that overlap: customers who ordered in 2025 and customers who ordered in 2026. 15 customers are in both circles, and INTERSECT finds them. 3 are only in 2025: 2025 EXCEPT 2026 finds them. 6 are only in 2026: 2026 EXCEPT 2025 finds them.",
    "tidy": "Cleaning one email in two steps. The messy text has spaces at both ends and capital letters: ALEC.DUNN@EXAMPLE.COM. TRIM takes off the spaces. Then LOWER makes the letters small, and the result is alec.dunn@example.com.",
    "price": "From text to a number in two steps. The text is $39.50. REPLACE takes out the dollar sign and gives the text 39.50. CAST changes it to the number 39.5, which you can add up and sort. With no REPLACE, CAST gives 0.",
    "date": "Cutting up the date 24/05/2019 with SUBSTR. The day, 24, starts at character 1 and is 2 characters long. The month, 05, starts at 4 and is 2 long. The year, 2019, starts at 7 and is 4 long. Joined again with dashes, the date is 2019-05-24.",
    "keep": "Keep the first row of each group. Rows 3 and 7 both have the clean email alec.dunn@example.com, so row 3 is kept and row 7 is deleted. Rows 12 and 26 both have ben.hughes@example.com, so row 12 is kept and row 26 is deleted. Row 4, pete.lamb@example.com, is there only once, so it is kept.",
    "json": "JSON text next to a table. The JSON has three keys, each with a value: name is Pip, city is Oakport and points is 40. JSON_EXTRACT with the path $.city gets Oakport. In a table, the keys become column names and the values become one row.",
    "order": "The order for cleaning a list. Step 1: tidy the text with TRIM and LOWER. Step 2: fix prices and dates with REPLACE, CAST and SUBSTR. Step 3: remove the duplicates, so 30 rows become 24. Step 4: add up. The total is 2,973.29. If you add up before step 3, you get 3,799.44, which is too big.",
}

# Key word cards, as approved by Mark (23 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T5 = {c["word"]: c for c in [
    _c("UNION", "Puts two lists together and removes repeats.", "SELECT ... UNION SELECT ...", "UNION"),
    _c("Label column", "A word you add to show which list a row came from.", "'staff' AS list", "'staff'"),
    _c("INTERSECT", "Keeps only the rows that are in both lists.", "2025 INTERSECT 2026", "INTERSECT"),
    _c("EXCEPT", "Keeps the rows in the first list that are not in the second.", "2025 EXCEPT 2026", "EXCEPT"),
    _c("TRIM()", "Removes spaces from the start and end.", "TRIM(' Oakport ')", "TRIM"),
    _c("LOWER()", "Changes all the letters to small letters.", "LOWER('OAKPORT')", "LOWER"),
    _c("REPLACE()", "Swaps one piece of text for another.", "REPLACE(spent, '$', '')", "REPLACE"),
    _c("Function inside a function", "The inside one works first.", "LOWER(TRIM(email))", "TRIM(email)"),
    _c("CAST()", "Changes a value to another type, such as text to a number.", "CAST('39.50' AS REAL)", "AS REAL"),
    _c("SUBSTR()", "Takes a piece of text: where to start, then how many characters.", "SUBSTR('24/05/2019', 7, 4)", "7, 4"),
    _c("Year-first date", "A date that sorts in the right order, even as text.", "2019-05-24"),
    _c("Hidden duplicate", "The same person twice, but typed in different ways.", "ALEC.DUNN@... and alec.dunn@..."),
    _c("Find duplicates", "Group the clean values, then keep groups with more than one row.", "HAVING COUNT(*) > 1"),
    _c("Keep the first", "Choose the lowest id in each group as the row to keep.", "MIN(old_id)"),
    _c("JSON", "A way to write data as text, used by many apps and websites.", '{"name": "Pip"}'),
    _c("Key and value", "A name and the data that belongs to it.", '"city": "Oakport"'),
    _c("JSON_EXTRACT()", "Gets one value out of JSON text.", "JSON_EXTRACT(data, '$.city')", "JSON_EXTRACT"),
    _c("Path", "Shows where the value is. <code>$</code> means the whole JSON.", "$.city"),
]}

# Remember boxes, as approved by Mark (23 Dec 2026).
REM5 = {
    1: ["UNION removes repeats. UNION ALL keeps every row.", "Both queries need the same number of columns, in the same order.", "Write ORDER BY once, at the very end."],
    2: ["INTERSECT finds who is in both lists.", "EXCEPT finds who is only in the first list, so the order of the queries matters.", "Both remove repeats, as UNION does."],
    3: ["To SQL, <code>'Oakport'</code>, <code>'oakport'</code> and <code>' Oakport '</code> are three different values.", "Use <code>LOWER(TRIM(...))</code> before you compare or group messy text.", "SELECT only shows clean text. Use UPDATE to save it."],
    4: ["Take out the <code>$</code> before you use CAST. In SQLite, <code>CAST('$39.50' AS REAL)</code> gives 0, with no error.", "Numbers stored as text sort in the wrong order: <code>'72.22'</code> comes after <code>'249.79'</code>.", "Find out if the day or the month comes first before you change a date."],
    5: ["Clean first, then look for duplicates.", "Run a SELECT to see the rows before you DELETE them.", "Group by something that belongs to one person, such as an email. Two people can have the same name."],
    6: ["JSON is text, with keys and values inside <code>{ }</code>.", "If the key is not there, JSON_EXTRACT gives NULL, not an error.", "Use normal columns for data you search often."],
    7: ["Clean, then remove duplicates, then add up.", "Duplicates make totals too big.", "Keep the old table until you have checked the new one."],
}

# ---------- Code used more than once ----------


def bought(y):
    """The customers who ordered in one year"""
    return L("SELECT customer_id", "FROM orders", "WHERE strftime('%Y',", f"    order_date) = '{y}'")


def price(name="price", comma=False, pad="  "):
    """spent as a number"""
    return [pad + "CAST(REPLACE(", pad + "  spent, '$', '') AS REAL)"] + ([pad + f"  AS {name}" + ("," if comma else "")] if name else [])


CUT = L("SUBSTR(joined, 7, 4)", "|| '-' ||", "SUBSTR(joined, 4, 2)", "|| '-' ||", "SUBSTR(joined, 1, 2)")


def realdate(comma=False):
    """joined with the year first, for both date styles"""
    return L("  CASE", "    WHEN joined LIKE '%/%'", "    THEN", *["      " + x for x in CUT], "    ELSE joined END", "    AS joined" + ("," if comma else ""))


def email(comma=False, name="email"):
    """The clean email. Its name goes on a line of its own, so it fits a phone inside a step too"""
    return ["  LOWER(TRIM(email))" + ("," if comma and not name else "")] + ([f"    AS {name}" + ("," if comma else "")] if name else [])


BYMAIL = "GROUP BY LOWER(TRIM(email))"
BYMAIL2 = L("  GROUP BY", "    LOWER(TRIM(email))")   # the same, inside a subquery


def repeats(which="MIN", key=BYMAIL2):
    """The rows that are not the first (or last) of their group"""
    return L("WHERE old_id NOT IN (", f"  SELECT {which}(old_id)", "  FROM old_customers", *key[:-1], key[-1] + ")")


def signup(name, city, points):
    rows = [f'\'{{"name": "{name}",'] + ([f'  "city": "{city}",'] if city else []) + [f'  "points": {points}}}\'']
    return rows


def signups(last=True):
    """The step signups: four sign-ups from the shop's app, each one JSON text in the column data"""
    out = []
    for k, (n, c, p) in enumerate((("Pip", "Oakport", 40), ("Uma", "Seaview", 75), ("Rex", "Oakport", 60), ("Fay", "", 20))):
        r = signup(n, c, p)
        out += (["UNION ALL"] if k else []) + ["SELECT " + r[0]] + r[1:-1] + [r[-1] + ("" if k else " AS data")]
    return step("signups", out, last=last)


def pull(key, comma=False, name=None):
    return L("  JSON_EXTRACT(data,", f"    '$.{key}') AS {name or key}" + ("," if comma else ""))


TRIM, LOWER, CAST, SUBSTR, JX = need("TRIM"), need("LOWER"), need("CAST"), need("SUBSTR"), need("JSON_EXTRACT")

lessons = []
learn, lesson = builder(T5, ALT5, REM5, lessons)

# ---------- Lesson 1 ----------
lesson("union-and-union-all", "UNION and UNION ALL",
 "Put the rows of two queries into one list, with or without the repeats, and label where each row came from.",
 learn("Two lists become one",
   "<p>A JOIN puts tables side by side, so you get more <strong>columns</strong>. What if you want more <strong>rows</strong>?</p>"
   "<p><strong>UNION</strong> puts one list under the other. If a row is in both lists, you see it only once.</p><!--term-->",
   ["UNION"], pic=("sql3-union", "union"), code=L(*bought(2025), "UNION", *bought(2026)[:-1], bought(2026)[-1] + ";"),
   after=[TRY + ": 24 customers.", "The first query finds the customers who ordered in 2025. The second finds those who ordered in 2026.", "Many customers ordered in both years, or more than once in a year. UNION shows each one once."],
   cheat=[("SELECT ...\nUNION\nSELECT ...", "Two lists in one, with no repeats.")]),
 learn("Keep every row",
   "<p>You used <strong>UNION ALL</strong> in Section 1, to build recursive queries. It puts two lists together too, but it <strong>keeps the repeats</strong>.</p>",
   code=L(*bought(2025), "UNION ALL", *bought(2026)[:-1], bought(2026)[-1] + ";"),
   after=[TRY + ": 60 rows, one for each order.", "There were 28 orders in 2025 and 32 in 2026, and 28 + 32 = 60.", "UNION ALL does less work, because it does not look for repeats. Use it when you want every row, or when you know there are no repeats."],
   cheat=[("SELECT ...\nUNION ALL\nSELECT ...", "Two lists in one, with every row.")]),
 learn("Say where each row came from",
   "<p>The shop wants one list of everybody: customers and staff. The two tables are different, but both have a name.</p>"
   "<p>Add a <strong>label column</strong>, so that you can see who is who. A label is just text in quotes.</p><!--term-->",
   ["Label column"], code=L("SELECT first_name AS name,", "  'customer' AS list", "FROM customers", "UNION ALL", "SELECT name, 'staff'", "FROM staff", "ORDER BY name;"),
   after=[TRY + ": 39 people. 25 are customers and 14 are staff.", "The column names come from the first query. You do not need AS in the second one.", "Both queries give 2 columns, in the same order: the name, then the label.", "There is one ORDER BY, at the very end. It sorts the whole list."],
   cheat=[("SELECT name, 'staff'\nFROM staff", "Adds a label to every row.")], rem=1),
 quiz("Two lists both have the row Oakport. How many times does UNION show it?", ["Once", "Twice", "Never", "Three times"], "UNION removes repeats. UNION ALL would show it twice."),
 quiz("The first query gives 3 columns. How many must the second query give?", ["3", "1", "2", "Any number"], "Each row goes under the row above it, so both queries need the same number of columns."),
 predict("Predict: what number will this query show?",
   L("WITH names AS (", "  SELECT 'Ada' AS name", "  UNION", "  SELECT 'Ben'", "  UNION", "  SELECT 'Ada')", "SELECT COUNT(*) FROM names;"), ["2", "3", "1", "0"], "Ada is there twice, but UNION keeps her once. So the list is Ada and Ben."),
 fill("Complete the query to show all the genres and all the platforms in one list, from A to Z, with no repeats.",
   L("SELECT genre AS word", "FROM games", "[[UNION]]", "SELECT platform", "FROM games", "[[ORDER BY word]];"), ["JOIN", "UNION ALL", "GROUP BY word"], "UNION removes the repeats, and one ORDER BY at the end sorts the whole list."),
 task("Spot the bug: one column too many", "<p>This query should show one list of <strong>names</strong>: all the customers' first names and all the staff names. It stops with an error. Fix it.</p>",
   L("SELECT first_name, city", "FROM customers", "UNION", "SELECT name", "FROM staff;"), "The first query gives 2 columns and the second gives 1. The list needs only names, so take out city.",
   [same("Shows 39 names in one column", "Both queries should give only the name."), need("UNION"), RUNS],
   L("SELECT first_name", "FROM customers", "UNION", "SELECT name", "FROM staff;")),
 task("Your turn: two email lists", "<p>The shop has a new table, <code>customers</code>, and an old one, <code>old_customers</code>. Show <strong>every email</strong> from both tables in one list, and keep the repeats. Add a second column with the label <code>'new'</code> for customers and <code>'old'</code> for old_customers.</p><ul><li>Look at the old emails in your result. They are very messy! You will clean them in lesson 3.</li></ul>",
   L("-- Two email lists"), "SELECT email, 'new' FROM customers, then UNION ALL, then SELECT email, 'old' FROM old_customers.",
   [same("Shows 55 rows, each with its label", "Use UNION ALL, and give each query an email and a label."), need("UNION ALL"), RUNS],
   L("-- Two email lists", "SELECT email, 'new' AS list", "FROM customers", "UNION ALL", "SELECT email, 'old'", "FROM old_customers;")),
 task("Your turn: who came when?", "<p>Make a timeline of people. Show a <strong>name</strong>, a <strong>date</strong> and a <strong>label</strong>:</p><ul><li>for each customer: first_name, joined and <code>'joined'</code></li><li>for each member of staff: name, started and <code>'started'</code></li></ul><p>Put the earliest date first.</p>",
   L("-- Who came when?"), "Give the date a name in the first query, such as joined AS day. Then finish with ORDER BY day.",
   [same("Shows 39 people, with the earliest date first", "Give 3 columns in each query, and sort by the date at the very end.", order=True), need("UNION"), RUNS],
   L("-- Who came when?", "SELECT first_name AS name,", "  joined AS day,", "  'joined' AS label", "FROM customers", "UNION ALL", "SELECT name, started,", "  'started'", "FROM staff", "ORDER BY day;")))

# ---------- Lesson 2 ----------
lesson("intersect-and-except", "Who Came Back, Who Left",
 "Compare two lists of customers: find the ones in both lists, and the ones in only one.",
 learn("In both lists",
   "<p>Which customers ordered in 2025 <strong>and</strong> came back in 2026? You have two lists, and you want the customers who are in both.</p><p>That is the job of <strong>INTERSECT</strong>.</p><!--term-->",
   ["INTERSECT"], pic=("sql3-intersect-except", "sets"), code=L(*bought(2025), "INTERSECT", *bought(2026)[:-1], bought(2026)[-1] + ";"),
   after=[TRY + ": 15 customers came back.", "Write it just like UNION: one query, then the word, then the other query.", "Each customer is there once, even with many orders."],
   cheat=[("SELECT ...\nINTERSECT\nSELECT ...", "The rows that are in both lists.")]),
 learn("Only in the first list",
   "<p>Some customers ordered in 2025, but not in 2026. The shop wants to send them a message.</p><p><strong>EXCEPT</strong> starts with the first list, and takes away everyone in the second.</p><!--term-->",
   ["EXCEPT"], code=L(*bought(2025), "EXCEPT", *bought(2026)[:-1], bought(2026)[-1] + ";"),
   after=[TRY + ": customers 12, 21 and 25.", "Now swap 2025 and 2026, and run it again. You get 6 different customers: the ones who ordered in 2026 but not in 2025.", "So the order matters for EXCEPT. For UNION and INTERSECT, you get the same rows both ways round."],
   cheat=[("SELECT ...\nEXCEPT\nSELECT ...", "The rows in the first list that are not in the second.")]),
 learn("Now add their names",
   "<p>Numbers are not much use for a message. You need names.</p><p>Do not add more columns to the two queries, because INTERSECT and EXCEPT compare <strong>whole rows</strong>. Put the list in a named step, and join it to <code>customers</code>.</p>",
   code=L(*step("lost", L(*bought(2025), "EXCEPT", *bought(2026))), "SELECT c.first_name, c.email", "FROM lost AS l", "INNER JOIN customers AS c", "ON l.customer_id", "  = c.customer_id;"),
   after=[TRY + ": Iris, Omar and Grace.", "If you add <code>order_date</code> to both queries, no row in 2025 can be the same as a row in 2026. So INTERSECT finds nothing, and EXCEPT takes nothing away."], rem=2),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> UNION works in every version. INTERSECT and EXCEPT need version 8.0.31 or later.</li><li><strong>SQL Server:</strong> all of them work in the same way as here.</li></ul>"),
 quiz("List A is 1, 2, 3. List B is 2, 3, 4. What does A EXCEPT B give?", ["1", "4", "2 and 3", "1 and 4"], "Start with 1, 2, 3 and take away 2 and 3, because they are in list B. That leaves 1."),
 quiz("You want the customers who are on the email list and have also placed an order. What do you put between the two queries?", ["INTERSECT", "EXCEPT", "UNION", "UNION ALL"], "They must be in both lists, so use INTERSECT."),
 predict("Predict: 24 customers have ordered. 15 ordered in both years, and 3 ordered only in 2025. What will this query show?",
   L(*step("fresh", L(*bought(2026), "EXCEPT", *bought(2025))), "SELECT COUNT(*) FROM fresh;"), ["6", "3", "15", "21"], "24 - 15 - 3 = 6. They ordered in 2026, but not in 2025."),
 fill("Complete the query to find the games that nobody has bought.",
   L("SELECT game_id", "FROM games", "[[EXCEPT]]", "SELECT game_id", "FROM [[order_items]];"), ["INTERSECT", "UNION", "customers"], "Start with all the games, and take away the ones that are in an order. Only game 29 is left."),
 task("Spot the bug: the wrong way round", "<p>This query should find the <strong>new</strong> customers: the ones who ordered in <strong>2026</strong>, but <strong>not in 2025</strong>. It finds the wrong 3 customers. Fix it.</p>",
   L(*bought(2025), "EXCEPT", *bought(2026)[:-1], bought(2026)[-1] + ";"), "EXCEPT keeps rows from the first list. Which year must come first?",
   [same("Shows 6 customers", "Start with the customers of 2026, and take away those of 2025."), need("EXCEPT"), RUNS],
   L(*bought(2026), "EXCEPT", *bought(2025)[:-1], bought(2025)[-1] + ";")),
 task("Your turn: play it anywhere", "<p>Which <strong>genres</strong> have a game on <strong>PC</strong> and also a game on <strong>Phone</strong>?</p>",
   L("-- Play it anywhere"), "SELECT genre FROM games WHERE platform = 'PC', then INTERSECT, then the same query for 'Phone'.",
   [same("Shows Adventure and Platform", "Find the genres on PC and the genres on Phone, and keep the ones in both lists."), need("INTERSECT"), RUNS],
   L("-- Play it anywhere", "SELECT genre FROM games", "WHERE platform = 'PC'", "INTERSECT", "SELECT genre FROM games", "WHERE platform = 'Phone';")),
 task("Your turn: say thank you", "<p>The shop wants to thank the customers who came back. The two lists are ready for you. Find the customers who are in <strong>both</strong>, and show their <strong>first_name</strong>.</p>",
   L("-- Say thank you", *bought(2025), "UNION", *bought(2026)[:-1], bought(2026)[-1] + ";"), "Change UNION to INTERSECT, and put the two queries in a step: WITH back AS ( ... ). Then join back to customers on customer_id.",
   [same("Shows 15 names", "Use INTERSECT in a step, then join the step to customers."), need("INTERSECT"), need("JOIN"), RUNS],
   L("-- Say thank you", *step("back", L(*bought(2025), "INTERSECT", *bought(2026))), "SELECT c.first_name", "FROM back AS b", "INNER JOIN customers AS c", "ON b.customer_id", "  = c.customer_id;")))

# ---------- Lesson 3 ----------
CITY = "LOWER(TRIM(city))"
lesson("tidy-text", "Tidy Text",
 "Use TRIM, LOWER and REPLACE to clean spaces, capital letters and symbols out of a messy list.",
 learn("A very messy list",
   "<p>The shop has found an old customer list from 2018 to 2020. Different people typed it, and nobody checked it. It is in the table <code>old_customers</code>.</p><p>Let us look for the customers in Oakport.</p>",
   code=L("SELECT old_id, city", "FROM old_customers", "WHERE city = 'Oakport';"),
   after=[TRY + ": only 2 rows. But there are really 9!", "Now run <code>SELECT * FROM old_customers;</code> and look at the cities. Some have capitals, and some have spaces.", "To SQL, <code>'OAKPORT '</code> and <code>'Oakport'</code> are not equal, so WHERE misses them."]),
 learn("Cut off the spaces",
   "<p>Spaces at the start or end of text are hard to see. <strong>TRIM()</strong> removes them.</p><!--term--><p>This query puts square brackets round each city, so that you can see where the text starts and ends.</p>",
   ["TRIM()"], code=L("SELECT", "  '[' || city || ']'", "    AS before,", "  '[' || TRIM(city) || ']'", "    AS after", "FROM old_customers;"),
   after=[TRY + ", and compare the two columns.", "TRIM removes spaces at both ends. It does not touch a space in the middle, such as the one in Alec Dunn."],
   cheat=[("TRIM(city)", "The text with no spaces at the start or end.")]),
 learn("Make the letters small",
   "<p><strong>LOWER()</strong> changes every letter to a small letter. Then <code>OAKPORT</code> and <code>oakport</code> are the same.</p><!--term-->"
   "<p>You need both jobs, so put one <strong>function inside the other</strong>. TRIM cleans the text first, and then LOWER works on the result.</p><!--term-->",
   ["LOWER()", "Function inside a function"], pic=("sql3-tidy-text", "tidy"), code=L("SELECT old_id,", f"  {CITY} AS city", "FROM old_customers", f"WHERE {CITY}", "  = 'oakport';"),
   after=[TRY + ". Now there are 9 rows.", "The word after <code>=</code> must be in small letters too: <code>'oakport'</code>.", "<code>UPPER()</code> does the opposite, and makes every letter a capital."],
   cheat=[("LOWER(TRIM(city))", "Clean text: no spaces at the ends, and small letters.")]),
 learn("Swap one thing for another",
   "<p>Look at the <code>spent</code> column. Some prices have a dollar sign and some do not. <strong>REPLACE()</strong> swaps one piece of text for another.</p><!--term--><p>To remove the <code>$</code>, swap it for nothing: two quotes with no space between them.</p>",
   ["REPLACE()"], code=L("SELECT spent,", "  REPLACE(spent, '$', '')", "    AS clean", "FROM old_customers;"),
   after=[TRY + ". The dollar signs are gone from the second column.", "REPLACE needs 3 things: the text, what to find, and what to put there.", "It changes every match in the text, not only the first one."],
   cheat=[("REPLACE(spent, '$', '')", "The text with every $ taken out.")]),
 learn("Save the clean text",
   "<p>SELECT shows you clean text, but the table is still messy. To save it, use <strong>UPDATE</strong>.</p><p>There is no WHERE here, because you want to clean every row. That is safe: text that is clean already stays the same.</p>",
   code=L("UPDATE old_customers", f"SET city = {CITY};", "SELECT city, COUNT(*)", "FROM old_customers", "GROUP BY city;"),
   after=[TRY + ". There are 8 cities. Before the UPDATE, SQL counted 26 different ones!", "Always test with SELECT first. Then use the same functions in UPDATE.", "To get the messy list back, press <strong>Reset database</strong>.", "TRIM, LOWER and REPLACE work in MySQL too. In SQL Server, TRIM needs the 2017 version or later."],
   cheat=[("UPDATE old_customers\nSET city =\n  LOWER(TRIM(city));", "Saves the clean text in the table.")], rem=3),
 quiz("In LOWER(TRIM(email)), which function works first?", ["TRIM, because it is inside", "LOWER, because it is on the left", "Both, at the same time", "LOWER, because of the alphabet"], "SQL works from the inside out. TRIM cleans the text, and LOWER gets the result."),
 quiz("You run SELECT TRIM(city) FROM old_customers. What happens to the table?", ["Nothing changes in it", "The spaces are deleted from it", "It gets a new column", "The empty cities are deleted"], "SELECT only shows a result. To change the table, you need UPDATE."),
 predict("Predict: what will this query show?",
   L("SELECT REPLACE(", "  '10-12-2026', '-', '/');"), ["10/12/2026", "10/12-2026", "10-12-2026", "10122026"], "REPLACE changes every dash to a slash, not only the first one."),
 fill("Complete the query to show each city once, in clean text.",
   L("SELECT DISTINCT", "  [[LOWER]](", "  [[TRIM]](city))", "FROM old_customers;"), ["ROUND", "COUNT", "REPLACE"], "TRIM removes the spaces, and LOWER makes the letters small. Then DISTINCT can see which cities are the same."),
 task("Spot the bug: no Seaview", "<p>This query should find the old customers in Seaview, but it shows no rows. There are 6 of them. Fix it.</p>",
   L("SELECT old_id, city", "FROM old_customers", f"WHERE {CITY}", "  = 'Seaview';"), "LOWER gives text with no capitals. Is there a capital letter in the word after the = sign?",
   [same("Shows 6 rows", "Compare the clean city with a word in small letters."), LOWER, TRIM, RUNS],
   L("SELECT old_id, city", "FROM old_customers", f"WHERE {CITY}", "  = 'seaview';")),
 task("Your turn: rows for each city", "<p>Show each <strong>clean city</strong> and its <strong>number of rows</strong> in <code>old_customers</code>. Use small letters and no extra spaces. Put the biggest number first. For the same number, use A to Z order of city.</p>",
   L("-- Rows for each city"), "SELECT LOWER(TRIM(city)) AS place, COUNT(*) AS total ... GROUP BY place ORDER BY total DESC, place. A new name, such as place, keeps the clean city apart from the messy one.",
   [same("Shows 8 cities, and oakport has 9 rows", "Group by the clean city, and put the biggest number first. If you see 26 rows, GROUP BY used the messy column. Give the clean city a new name, such as <code>place</code>.", order=True), TRIM, need("GROUP BY"), RUNS],
   L("-- Rows for each city", "SELECT", f"  {CITY} AS place,", "  COUNT(*) AS total", "FROM old_customers", "GROUP BY place", "ORDER BY total DESC, place;")),
 task("Your turn: save the clean emails", "<p>Change the table, so that every <strong>email</strong> in <code>old_customers</code> has small letters and no extra spaces. Then show the whole table.</p>",
   L("-- Save the clean emails"), "UPDATE old_customers SET email = LOWER(TRIM(email)); and then SELECT * FROM old_customers;",
   [state("old_customers", "Every email in the table is clean, and nothing else has changed", "Set <code>email</code> to its clean text, with no WHERE. If you changed something else, press Reset database."), need("UPDATE"), RUNS],
   L("-- Save the clean emails", "UPDATE old_customers", "SET email =", "  LOWER(TRIM(email));", "SELECT * FROM old_customers;")))

# ---------- Lesson 4 ----------
lesson("fix-prices-and-dates", "Fix Prices and Dates",
 "Turn text such as $39.50 into a real number, and put two styles of date into one.",
 learn("When 72 is more than 249",
   "<p>Who spent the most? Sort by <code>spent</code> and see.</p>",
   code=L("SELECT old_id, spent", "FROM old_customers", "ORDER BY spent DESC", "LIMIT 5;"),
   after=[TRY + ". The first row is 72.22, but somebody spent 249.79.", "The prices are stored as <strong>text</strong>. SQL sorts text one character at a time, and 7 comes after 2.", "The prices with a <code>$</code> are in a group of their own, at the other end of the list."]),
 learn("Text into a number",
   "<p><strong>CAST()</strong> changes a value to another type. <code>AS REAL</code> makes a number with a decimal point.</p><!--term--><p>Take out the <code>$</code> first, with REPLACE.</p>",
   ["CAST()"], pic=("sql3-price-text", "price"), code=L("SELECT old_id,", *price(), "FROM old_customers", "ORDER BY price DESC", "LIMIT 5;"),
   after=[TRY + ". Now 249.79 is first, and 245 is next.", "245.00 shows as 245, because it is a number now."],
   cheat=[("CAST(REPLACE(\n  spent, '$', '') AS REAL)", "A price such as $39.50, as a number.")]),
 learn("A mistake with no error",
   "<p>What happens if you forget REPLACE? This query adds up the prices in both ways.</p>",
   code=L("SELECT", "  CAST('$39.50' AS REAL)", "    AS one_price,", "  ROUND(SUM(CAST(", "    spent AS REAL)), 2)", "    AS wrong,", "  ROUND(SUM(", *price(None, pad="    "), "    ), 2) AS right_total", "FROM old_customers;"),
   after=[TRY + ". The wrong total is 1,747.28. The right one is 3,799.44.", "SQLite cannot read <code>$39.50</code> as a number, so it gives 0. There is no error.", "15 of the 30 prices have a <code>$</code>, so half of them were counted as 0."]),
 learn("Cut a date into pieces",
   "<p>Some dates look like <code>2019-05-24</code> and some look like <code>24/05/2019</code>. A date with the <strong>year first</strong> sorts in the right order, and it works with strftime and JULIANDAY.</p><!--term-->"
   "<p>To change the others, cut them into pieces with <strong>SUBSTR()</strong>. Say where to start, and how many characters to take.</p><!--term-->",
   ["Year-first date", "SUBSTR()"], pic=("sql3-date-pieces", "date"), code=L("SELECT joined,", "  SUBSTR(joined, 7, 4)", "    AS year,", "  SUBSTR(joined, 4, 2)", "    AS month,", "  SUBSTR(joined, 1, 2)", "    AS day", "FROM old_customers", "WHERE joined LIKE '%/%';"),
   after=[TRY + ": 19 rows have a date with slashes.", "The slash counts as a character too, so the year starts at number 7.", "Is 02/01/2018 in January or February? Look for a day above 12. This list has 24/05/2019, and the middle number is never above 12. So the day comes first, and 02/01/2018 is 2 January."],
   cheat=[("SUBSTR(joined, 7, 4)", "Start at character 7, and take 4 characters.")]),
 learn("Make every date the same",
   "<p>Now join the pieces with dashes, with the year first. Some dates are right already, so use <strong>CASE</strong>: if there is a slash, fix the date. If not, leave it alone.</p>",
   code=L("SELECT old_id,", *realdate(), "FROM old_customers", "ORDER BY 2;"),
   after=[TRY + ". The first date is 2018-01-01, and the last is 2020-12-24.", "<code>LIKE '%/%'</code> means: there is a slash somewhere in the text.", "<code>ORDER BY 2</code> sorts by the second column of the result. ORDER BY joined would also work."],
   cheat=[("CASE\n  WHEN joined LIKE '%/%'\n  THEN ...\n  ELSE joined END", "Fixes only the dates with a slash.")], rem=4),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> write <code>CAST(... AS DECIMAL(8,2))</code> for a price. Join text with <code>CONCAT(a, '-', b)</code>, because <code>||</code> means OR there.</li>"
   "<li><strong>SQL Server:</strong> the name is <code>SUBSTRING</code>, not SUBSTR. For a price, use <code>DECIMAL(8,2)</code>. Join text with CONCAT.</li></ul>"),
 quiz("Why does '72.22' come after '249.79' when they are text?", ["7 comes after 2, and SQL looks at the first character first", "72.22 has fewer characters, and short text comes last", "SQL sorts text by the number after the decimal point", "SQL does not sort text, so the order is only luck"], "Text is sorted one character at a time, from the left. Numbers are sorted by size."),
 quiz("You get a list with the date 03/04/2020. How can you find out which number is the month?", ["Look for other dates in the list with a number above 12", "The month is always the first number in a date", "The month is always the second number in a date", "Use CAST, because it knows the style of the date"], "Some countries write the day first, and some write the month first. A number above 12 must be a day."),
 predict("Predict: what will this query show?",
   L("SELECT SUBSTR(", "  '24/05/2019', 4, 2);"), ["05", "5/20", "/0", "24"], "Characters 1 to 3 are 24/ so character 4 is 0. Take 2 characters, and you get 05."),
 fill("Complete the query to find the average price.",
   L("SELECT AVG([[CAST]](REPLACE(", "    spent, '$', '')", "    AS [[REAL]]))", "FROM old_customers;"), ["TRIM", "TEXT", "DATE"], "CAST ... AS REAL makes a number, and AVG can use it."),
 task("Spot the bug: half the money", "<p>This query should add up everything in the <code>spent</code> column. It shows 1747.28, but the right total is 3799.44. Fix it.</p>",
   L("SELECT ROUND(SUM(", "  CAST(spent AS REAL)", "  ), 2) AS total", "FROM old_customers;"), "Half the prices have a $ sign. Use REPLACE(spent, '$', '') inside CAST.",
   [same("Shows 3799.44", "Take out the dollar signs before CAST."), need("REPLACE"), CAST, RUNS],
   L("SELECT ROUND(SUM(", *price(None), "  ), 2) AS total", "FROM old_customers;")),
 task("Your turn: the big spenders", "<p>Show the <strong>old_id</strong> and the <strong>price as a number</strong> for each row where the customer spent <strong>more than 200</strong>.</p>",
   L("-- The big spenders"), "Use CAST(REPLACE(spent, '$', '') AS REAL) after SELECT, and again in WHERE, with > 200.",
   [same("Shows 6 rows", "Change spent to a number, and keep the rows above 200."), CAST, RUNS],
   L("-- The big spenders", "SELECT old_id,", *price(), "FROM old_customers", "WHERE", *price(None), "  > 200;")),
 task("Your turn: year first", "<p>For the rows with a <strong>slash</strong> in the date, show the <strong>old_id</strong> and the date with the <strong>year first</strong>, like 2019-05-24.</p>",
   L("-- Year first", "SELECT old_id, joined", "FROM old_customers", "WHERE joined LIKE '%/%';"), "Join three pieces with || '-' || between them: SUBSTR(joined, 7, 4), then SUBSTR(joined, 4, 2), then SUBSTR(joined, 1, 2).",
   [same("Shows 19 rows, and row 6 is 2018-12-27", "Put the year first, then the month, then the day, with a dash between them."), SUBSTR, RUNS],
   L("-- Year first", "SELECT old_id,", *["  " + x for x in CUT], "  AS joined", "FROM old_customers", "WHERE joined LIKE '%/%';")))

# ---------- Lesson 5 ----------
FIND = L("SELECT", *email(True, "clean"), "  COUNT(*) AS total", "FROM old_customers", BYMAIL, "HAVING COUNT(*) > 1;")
WIPE = L("DELETE FROM old_customers", *repeats()[:-1], repeats()[-1] + ";")
lesson("find-and-delete-duplicates", "Find and Delete Duplicates",
 "Find people who are in the list twice, choose which row to keep, and delete the others safely.",
 learn("The duplicates that hide",
   "<p>Some people are in the old list twice. But their emails are typed in different ways, so they do not look the same. This is a <strong>hidden duplicate</strong>.</p><!--term-->"
   "<p>To find them, group by the <strong>clean</strong> email. Then keep the groups with more than one row.</p><!--term-->",
   ["Hidden duplicate", "Find duplicates"], code=FIND,
   after=[TRY + ": 6 people are in the list twice.", "Now change the GROUP BY line to <code>GROUP BY email</code> and run it again. There are no rows, because no two messy emails are the same.", "HAVING tests the groups. WHERE tests single rows."],
   cheat=[("GROUP BY LOWER(TRIM(email))\nHAVING COUNT(*) > 1", "Values that are there more than once.")]),
 learn("Which row do you keep?",
   "<p>You want to keep one row for each person. An easy rule is to <strong>keep the first</strong>: the row with the lowest <code>old_id</code>.</p><!--term-->",
   ["Keep the first"], pic=("sql3-keep-first", "keep"), code=L("SELECT", *email(True, "clean"), "  MIN(old_id) AS keep_id", "FROM old_customers", BYMAIL + ";"),
   after=[TRY + ": 24 rows, one for each person.", "Alec Dunn is in rows 3 and 7, so his <code>keep_id</code> is 3.", "Somebody who is in the list once has only one id, so that row is kept."],
   cheat=[("MIN(old_id)", "The first row of each group.")]),
 learn("Look before you delete",
   "<p>Every row that is <strong>not</strong> in the list of rows to keep is a repeat. Use NOT IN with a subquery to see them.</p>",
   code=L("SELECT old_id, full_name", "FROM old_customers", *repeats()[:-1], repeats()[-1] + ";"),
   after=[TRY + ": rows 7, 17, 20, 26, 28 and 29.", "30 rows - 24 people = 6 repeats, so the number is right.", "Always do this check first. A DELETE has no undo, unless it is in a transaction."]),
 learn("Delete the repeats",
   "<p>The rows are right, so change the first lines from SELECT to <strong>DELETE</strong>. The WHERE part stays exactly the same.</p>",
   code=L(*WIPE, "SELECT COUNT(*)", "FROM old_customers;"),
   after=[TRY + ". 24 rows are left.", "To get the 6 rows back, press <strong>Reset database</strong>.", "<strong>MySQL:</strong> a DELETE cannot read the same table in a subquery. Save the ids to keep in another table first, and use that table in the subquery."],
   cheat=[("DELETE FROM old_customers\nWHERE old_id NOT IN (\n  SELECT MIN(old_id)\n  FROM old_customers\n  GROUP BY\n    LOWER(TRIM(email)))", "Keeps the first row of each group.")], rem=5),
 quiz("Why is an email better than a name for finding duplicates?", ["Two people can have the same name", "Emails are shorter than most names", "SQL cannot group by a person's name", "Names always have capital letters"], "If two people are both called Sam Quinn, grouping by name would delete one of them by mistake."),
 quiz("What should you do just before you run a DELETE?", ["Run a SELECT with the same WHERE", "Take out the WHERE line", "Sort the table by its id", "Add an ORDER BY line"], "The SELECT shows you exactly which rows will go."),
 predict("Predict: the list has 30 rows, for 24 different people. What will this query show?",
   L("SELECT COUNT(*)", "FROM old_customers", *repeats()[:-1], repeats()[-1] + ";"), ["6", "24", "30", "12"], "One row stays for each person, and 30 - 24 = 6 rows are repeats."),
 fill("Complete the query to find the clean names that are in the list more than once.",
   L("SELECT LOWER(TRIM(full_name))", "FROM old_customers", "[[GROUP BY]]", "  LOWER(TRIM(full_name))", "[[HAVING]] COUNT(*) > 1;"), ["WHERE", "ORDER BY", "DISTINCT"], "GROUP BY makes one group for each clean name. HAVING keeps the groups with more than one row."),
 task("Spot the bug: nothing is deleted", "<p>This code should delete the 6 repeats, but all 30 rows are still there. Fix it.</p>",
   L("DELETE FROM old_customers", *repeats(key=["  GROUP BY email"])[:-1], repeats(key=["  GROUP BY email"])[-1] + ";", "SELECT COUNT(*)", "FROM old_customers;"), "No two messy emails are the same, so every row is the first of its group. Group by the clean email.",
   [peek("SELECT old_id FROM old_customers ORDER BY 1", "The table has 24 rows, with the first row of each person", "Group by <code>LOWER(TRIM(email))</code> in the subquery. Then the repeats are found."), need("DELETE"), RUNS],
   L(*WIPE, "SELECT COUNT(*)", "FROM old_customers;")),
 task("Your turn: the first and the last", "<p>For each person who is in the list <strong>more than once</strong>, show the <strong>clean email</strong>, the <strong>lowest</strong> old_id and the <strong>highest</strong> old_id.</p>",
   L("-- The first and the last"), "SELECT LOWER(TRIM(email)), MIN(old_id), MAX(old_id), then GROUP BY LOWER(TRIM(email)) and HAVING COUNT(*) > 1.",
   [same("Shows 6 people, each with two ids", "Group by the clean email, and keep the groups with more than one row."), need("MAX"), need("HAVING"), RUNS],
   L("-- The first and the last", "SELECT", *email(True, None), "  MIN(old_id), MAX(old_id)", "FROM old_customers", BYMAIL, "HAVING COUNT(*) > 1;")),
 task("Your turn: keep the newest row", "<p>The owner has changed the rule. The <strong>last</strong> row that was typed is the one to keep. Delete the other rows, so that each person has only the row with the <strong>highest</strong> old_id. Then show how many rows are left.</p>",
   L("-- Keep the newest row"), "Use the same DELETE as in the lesson, but with MAX(old_id) in the subquery. Finish with SELECT COUNT(*) FROM old_customers;",
   [peek("SELECT old_id FROM old_customers ORDER BY 1", "The table has 24 rows, with the last row of each person", "Keep the rows with <code>MAX(old_id)</code>. If you deleted the wrong ones, press Reset database."), same("Shows 24", "Count the rows after the DELETE."), need("DELETE"), RUNS],
   L("-- Keep the newest row", "DELETE FROM old_customers", *repeats("MAX")[:-1], repeats("MAX")[-1] + ";", "SELECT COUNT(*)", "FROM old_customers;")))

# ---------- Lesson 6 ----------
lesson("a-first-look-at-json", "A First Look at JSON",
 "Read data that an app or website sends as JSON text, and turn it into normal columns.",
 learn("Data as text",
   "<p>When an app sends data to a website, it often sends <strong>JSON</strong>. JSON is text, so any program can read it.</p><!--term-->"
   "<p>It is made of <strong>keys and values</strong>, inside curly brackets. A key is like a column name, and its value is like a cell.</p><!--term-->"
   "<ul><li>The key is always in double quotes. Then there is a colon, and then the value.</li><li>Text values are in double quotes too. Numbers are not.</li><li>A comma goes between one pair and the next.</li></ul>",
   ["JSON", "Key and value"], pic=("sql3-json", "json")),
 learn("Get one value",
   "<p><strong>JSON_EXTRACT()</strong> gets a value out of the text. Give it the JSON, and then a <strong>path</strong> to the value you want.</p><!--term--><!--term-->",
   ["JSON_EXTRACT()", "Path"], code=L("SELECT JSON_EXTRACT(", *["  " + x for x in signup("Pip", "Oakport", 40)[:-1]], "  " + signup("Pip", "Oakport", 40)[-1] + ",", "  '$.city') AS city;"),
   after=[TRY + ". It shows Oakport.", "The JSON is inside single quotes, because SQL sees it as text. The double quotes are part of the JSON.", "Change <code>$.city</code> to <code>$.points</code>, and run it again.", "Capital letters matter in a path: <code>$.City</code> is not the same key as <code>$.city</code>."],
   cheat=[("JSON_EXTRACT(data, '$.city')", "The value of the key city.")]),
 learn("Turn JSON into a table",
   "<p>The shop's app has sent four new sign-ups. Each one is JSON text, in a column called <code>data</code>. The step <code>signups</code> holds them.</p><p>Use JSON_EXTRACT once for each column you want.</p>",
   code=L(*signups(), "SELECT", *pull("name", True), *pull("city", True), *pull("points"), "FROM signups;"),
   after=[TRY + ". Four JSON texts become a table with 3 columns.", "Fay did not give a city. The key is not in her JSON, so you see NULL. There is no error.", "If you spell a key wrong, you get NULL in every row, so check your spelling."]),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> JSON_EXTRACT keeps the double quotes round text, so you get <code>\"Oakport\"</code>. Put <code>JSON_UNQUOTE( )</code> round it to take them off.</li>"
   "<li><strong>SQL Server:</strong> use <code>JSON_VALUE(data, '$.city')</code>. You need the 2016 version or later.</li></ul>"
   "<p>JSON is good for data that arrives from another program. For data you search every day, make normal columns. They are easier to read, and they can have rules such as NOT NULL.</p>", rem=6),
 quiz("In the JSON {\"title\": \"Maze\", \"price\": 9}, what is price?", ["A key", "A value", "A path", "A table"], "The key is the name, price. Its value is 9."),
 quiz("Which path gets the value of the key title?", ["$.title", "title.$", "$title", "title"], "The $ means the whole JSON. Then a dot and the key show where to look."),
 predict("Predict: look at the capital letter in the path. What will this query show?",
   L("SELECT JSON_EXTRACT(", "  '{\"title\": \"Maze\"}',", "  '$.Title');"), ["NULL", "Maze", "title", "An error"], "The key is title, with a small t. There is no key called Title, so you get NULL."),
 fill("Complete the query to get the price as a number.",
   L("SELECT [[JSON_EXTRACT]](", "  '{\"title\": \"Maze\",", "  \"price\": 9}',", "  [['$.price']]) AS price;"), ["'price'", "SUBSTR", "'price.$'"], "JSON_EXTRACT reads the JSON, and the path is a dollar sign, a dot and the key."),
 task("Spot the bug: a bad path", "<p>This query should show the name in each sign-up. It stops with an error. Press <strong>Run</strong>, read the yellow box, and fix it.</p>",
   L(*signups(), "SELECT", "  JSON_EXTRACT(data,", "    'name') AS name", "FROM signups;"), "Every path starts with a dollar sign and a dot.",
   [same("Shows Pip, Uma, Rex and Fay", "Use the path <code>$.name</code>."), JX, RUNS],
   L(*signups(), "SELECT", *pull("name"), "FROM signups;")),
 task("Your turn: 50 points or more", "<p>The four sign-ups are ready for you. Show the <strong>name</strong> and the <strong>points</strong> of each person with <strong>50 or more</strong> points.</p>",
   L("-- 50 points or more", *signups(), "SELECT * FROM signups;"), "Use JSON_EXTRACT(data, '$.name') and JSON_EXTRACT(data, '$.points') after SELECT. Then use the points again in WHERE, with >= 50.",
   [same("Shows Uma with 75 and Rex with 60", "Get the name and the points, and keep the rows with 50 points or more."), JX, RUNS],
   L("-- 50 points or more", *signups(), "SELECT", *pull("name", True), *pull("points"), "FROM signups", "WHERE JSON_EXTRACT(data,", "  '$.points') >= 50;")),
 task("Your turn: points for each city", "<p>Show each <strong>city</strong> and its <strong>total points</strong>. Leave out anyone with <strong>no city</strong>.</p>",
   L("-- Points for each city", *signups(), "SELECT * FROM signups;"), "SUM works on JSON_EXTRACT(data, '$.points'). Group by the city, and use WHERE JSON_EXTRACT(data, '$.city') IS NOT NULL.",
   [same("Shows Oakport with 100 and Seaview with 75", "Add up the points for each city, and leave out the row where the city is NULL."), JX, need("GROUP BY"), RUNS],
   L("-- Points for each city", *signups(), "SELECT", *pull("city", True), "  SUM(JSON_EXTRACT(data,", "    '$.points')) AS total", "FROM signups", "WHERE JSON_EXTRACT(data,", "  '$.city') IS NOT NULL", "GROUP BY city;")))

# ---------- Lesson 7 ----------
P = "Clean the List {} of 6: {}"


def people(*cols, last=True):
    """The step people: one clean row for each person (DISTINCT works, because the repeats are the same when they are clean)"""
    return step("people", L("SELECT DISTINCT", *cols), last=last)


YEARS = L(*people(*email(True), *realdate(), "FROM old_customers"), "SELECT", "  SUBSTR(joined, 1, 4)", "    AS year,", "  COUNT(*) AS total", "FROM people", "GROUP BY year;")
SPENT = L(*people(*email(True), *price(), "FROM old_customers"), "SELECT ROUND(SUM(price), 2)", "FROM people;")
GONE = L("SELECT", *email(), "FROM old_customers", "EXCEPT", "SELECT email", "FROM customers;")
NEWTABLE = L("DROP TABLE IF EXISTS", "  clean_customers;", "CREATE TABLE", "  clean_customers (", "  email TEXT PRIMARY KEY,", "  city TEXT,", "  joined TEXT,", "  spent REAL", ");")
FILLIT = L("INSERT INTO clean_customers", "SELECT DISTINCT", *email(True, None), f"  {CITY},", *realdate(True), *price(None), "FROM old_customers;")
lesson("section-5-quiz-and-project", "Section 5 Quiz and Project: Clean the Old Customer List",
 "Check what you know about combining and cleaning data, then turn a messy list into a table you can trust.",
 learn("The right order",
   "<p>The order of your work matters. If you add up the money before you remove the duplicates, some people are counted twice.</p><p>Look at the picture, then try the quiz and the project. Each job starts with the messy list again, so a mistake in one job does not change the next.</p>", pic=("sql3-clean-order", "order"), rem=7),
 quiz("You have a list of last year's members and a list of this year's. You want the people who did not come back. What do you use?", ["Last year EXCEPT this year", "This year EXCEPT last year", "Last year INTERSECT this year", "Last year UNION this year"], "Start with last year's members, and take away the ones who are in this year's list."),
 quiz("A total is much too small, and there is no error. The prices are text such as $12.00. What is the likely cause?", ["CAST gave 0, because of the dollar signs", "SUM leaves out the largest numbers", "ROUND removed all of the decimals", "TRIM deleted some of the rows"], "SQLite cannot read $12.00 as a number, so CAST gives 0. Take out the $ with REPLACE first."),
 quiz("Which of these can find the same email typed in two ways?", ["GROUP BY LOWER(TRIM(email))", "GROUP BY email", "ORDER BY email", "WHERE email = email"], "The two emails are equal only after they are cleaned, so group by the clean text."),
 predict("Predict: the old list has 24 different people, and 14 of them are also in the new customers table. What will this query show?",
   L(*step("gone", GONE[:-1] + ["FROM customers"]), "SELECT COUNT(*) FROM gone;"), ["10", "14", "24", "38"], "24 - 14 = 10 people are only in the old list."),
 fill("Complete the query to show each old price as a number.",
   L("SELECT CAST(", "  [[REPLACE]](spent,", "    '$', '')", "  [[AS REAL]]) AS price", "FROM old_customers;"), ["SUBSTR", "AS TEXT", "TRIM"], "REPLACE takes out the dollar sign, and CAST makes a number."),
 task(P.format(1, "everyone once"), "<p>Your project is to clean the old customer list. Start with the people.</p><p>Show each <strong>clean email</strong> once: small letters, no extra spaces and no repeats.</p>",
   L("-- Job 1: everyone once", "SELECT email", "FROM old_customers;"), "SELECT DISTINCT LOWER(TRIM(email)) FROM old_customers;",
   [same("Shows 24 clean emails", "Clean each email with LOWER and TRIM, and use DISTINCT."), LOWER, TRIM, RUNS], L("-- Job 1: everyone once", "SELECT DISTINCT", *email(), "FROM old_customers;"), project=True),
 task(P.format(2, "who is there twice?"), "<p>Show the <strong>clean email</strong> of each person who is in the list <strong>more than once</strong>, and the <strong>number of rows</strong> they have.</p>",
   L("-- Job 2: there twice"), "Group by LOWER(TRIM(email)), and use HAVING COUNT(*) > 1.",
   [same("Shows 6 people with 2 rows each", "Group by the clean email, and keep the groups with more than one row."), need("GROUP BY"), need("HAVING"), RUNS], L("-- Job 2: there twice", *FIND), project=True),
 task(P.format(3, "who joined when?"), "<p>How many people joined in each <strong>year</strong>? The step <code>people</code> has one row for each person, but its dates are still messy.</p><p>Fix the dates in the step, so that they all have the year first. Then show each <strong>year</strong> and its <strong>number of people</strong>.</p>",
   L("-- Job 3: who joined when?", *people(*email(True), "  joined", "FROM old_customers"), "SELECT * FROM people;"), "In the step, change joined to CASE WHEN joined LIKE '%/%' THEN ... ELSE joined END AS joined. In the main query, the year is SUBSTR(joined, 1, 4).",
   [same("Shows 12 people in 2018, 4 in 2019 and 8 in 2020", "Fix the dates in the step first. Then group by the first 4 characters of the date."), SUBSTR, need("GROUP BY"), RUNS], L("-- Job 3: who joined when?", *YEARS), project=True),
 task(P.format(4, "the real total"), "<p>How much money did these people spend? Add up the prices, but count each person only <strong>once</strong>. Show one number, rounded to <strong>2</strong> decimal places.</p><ul><li>When a person is in the list twice, both rows show the same money.</li></ul>",
   L("-- Job 4: the real total", *people(*email(True), "  spent", "FROM old_customers"), "SELECT * FROM people;"), "In the step, change spent to CAST(REPLACE(spent, '$', '') AS REAL) AS price. Now the repeats are the same, so DISTINCT removes them. Then use ROUND(SUM(price), 2).",
   [same("Shows 2973.29", "If you see 3799.44, some people are counted twice. Change the price to a number inside the step, so that DISTINCT can remove the repeats."), CAST, need("SUM"), RUNS], L("-- Job 4: the real total", *SPENT), project=True),
 task(P.format(5, "come back!"), "<p>The shop wants to write to the people who are in the <strong>old</strong> list, but are <strong>not</strong> in the new <code>customers</code> table. Show their <strong>clean emails</strong>.</p>",
   L("-- Job 5: come back!"), "Start with the clean emails from old_customers. Then use EXCEPT and SELECT email FROM customers. The new emails are clean already.",
   [same("Shows 10 emails", "Clean the old emails first. Then take away the emails in <code>customers</code>."), TRIM, RUNS], L("-- Job 5: come back!", *GONE), project=True),
 task(P.format(6, "a table you can trust"), "<p>Now save the clean list. The new table <code>clean_customers</code> is made for you, but it is empty.</p><p>Fill it with <strong>one row for each person</strong>, using INSERT INTO and SELECT DISTINCT. Then show the table.</p><ul><li><strong>email</strong> and <strong>city</strong>: small letters, no extra spaces</li><li><strong>joined</strong>: the year first</li><li><strong>spent</strong>: a number</li><li>The messy table stays as it is, so you can check your work.</li></ul>",
   L("-- Job 6: a table to trust", *NEWTABLE, "SELECT *", "FROM clean_customers;"), "INSERT INTO clean_customers SELECT DISTINCT, then four clean values in the same order as the columns: LOWER(TRIM(email)), LOWER(TRIM(city)), the CASE for the date, and CAST(REPLACE(spent, '$', '') AS REAL).",
   [peek("SELECT email FROM clean_customers ORDER BY 1", "The table has the 24 clean emails, once each", "Fill <code>clean_customers</code> with one row for each clean email."),
    peek("SELECT email, city FROM clean_customers ORDER BY 1", "The cities are clean", "Use <code>LOWER(TRIM(city))</code> for the second column."),
    peek("SELECT email, joined FROM clean_customers ORDER BY 1", "The dates have the year first", "Use CASE and SUBSTR to fix the dates with a slash."),
    peek("SELECT email, spent, typeof(spent) FROM clean_customers ORDER BY 1", "The money is stored as numbers", "Take out the dollar sign, and use CAST ... AS REAL."), RUNS],
   L("-- Job 6: a table to trust", *NEWTABLE, *FILLIT, "SELECT *", "FROM clean_customers;"), project=True))

# Numbers the text states, checked by --test: (database, query, value)
_one = lambda code: " ".join(code).rstrip(";")   # noqa: E731
_n = lambda code: f"SELECT COUNT(*) FROM ({_one(code)})"   # noqa: E731
_ids = lambda code, col: f"SELECT GROUP_CONCAT({col}) FROM (SELECT * FROM ({_one(code)}) ORDER BY 1)"   # noqa: E731
FACTS = [(EXTRA, q, n) for q, n in [
    ("SELECT COUNT(*) FROM old_customers", 30), ("SELECT COUNT(DISTINCT LOWER(TRIM(email))) FROM old_customers", 24), ("SELECT COUNT(DISTINCT email) FROM old_customers", 30),
    ("SELECT COUNT(DISTINCT city) FROM old_customers", 26), ("SELECT COUNT(DISTINCT LOWER(TRIM(city))) FROM old_customers", 8),
    ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2025%'", 28), ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2026%'", 32),
    ("SELECT COUNT(*) FROM customers", 25), ("SELECT COUNT(*) FROM staff", 14),
    ("SELECT COUNT(*) FROM (SELECT joined AS d FROM customers UNION SELECT started FROM staff)", 39),
    (_n(L(*bought(2025), "INTERSECT", *bought(2026))), 15), (_ids(L(*bought(2025), "EXCEPT", *bought(2026)), "customer_id"), "12,21,25"), (_n(L(*bought(2026), "EXCEPT", *bought(2025))), 6),
    ("SELECT GROUP_CONCAT(game_id) FROM (SELECT game_id FROM games EXCEPT SELECT game_id FROM order_items)", "29"),
    ("SELECT COUNT(*) FROM old_customers WHERE city = 'Oakport'", 2), ("SELECT COUNT(*) FROM old_customers WHERE LOWER(TRIM(city)) = 'oakport'", 9), ("SELECT COUNT(*) FROM old_customers WHERE LOWER(TRIM(city)) = 'seaview'", 6),
    ("SELECT COUNT(*) FROM old_customers WHERE spent LIKE '$%'", 15), ("SELECT COUNT(*) FROM old_customers WHERE joined LIKE '%/%'", 19), ("SELECT CAST('$39.50' AS REAL)", 0),
    ("SELECT ROUND(SUM(CAST(spent AS REAL)), 2) FROM old_customers", 1747.28), ("SELECT ROUND(SUM(CAST(REPLACE(spent, '$', '') AS REAL)), 2) FROM old_customers", 3799.44),
    ("SELECT GROUP_CONCAT(old_id) FROM old_customers " + _one(repeats()), "7,17,20,26,28,29"), (_n(GONE), 10), (f"SELECT * FROM ({_one(SPENT)})", 2973.29)]]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, EXTRA) else 0)
    save(lessons, 5)
