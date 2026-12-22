"""Builds content/sql-course-3/notes-5.json (SQL Advanced Section 5 notes; key word cards, alt text and Remember points come from
make_sql3_section5.py). Run: python3 scripts/make_sql3_notes5.py
Same pattern as make_sql3_notes4.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. All six concepts use "shop-extra"."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import EXTRA, L, step   # noqa: E402
from make_sql3_section5 import T5, ALT5, REM5, CITY, CUT, BYMAIL, bought, price, realdate, email, repeats, signups, pull   # noqa: E402
from make_sql3_notes1 import concept_for, check, save_notes   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T5, ALT5, REM5)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
semi = lambda code: code[:-1] + [code[-1] + ";"]   # noqa: E731
OLD = "FROM old_customers"

concepts = [
 concept("union-and-union-all", "UNION and UNION ALL",
  "<p><strong>UNION</strong> puts the rows of one query under the rows of another, and removes repeats. <strong>UNION ALL</strong> keeps every row. A <strong>label column</strong> shows which list a row came from.</p>",
  ["UNION", "Label column"],
  ["Write the first query, with no semicolon.", "On the next line, write UNION, or UNION ALL to keep repeats.", "Write the second query, with the same number of columns in the same order.", "If you want to know where a row came from, add a label in quotes to each query.", "Write ORDER BY once, at the very end."],
  ("sql3-union", "union"),
  ("cheap games and rare games", TRY + "<p>Then take out ALL. Are there fewer rows?</p>", L("SELECT title FROM games", "WHERE price < 10", "UNION ALL", "SELECT title FROM games", "WHERE stock < 5", "ORDER BY title;"),
   ["The first query finds games that cost less than 10. The second finds games with fewer than 5 in stock.", "A game that is cheap and rare is in both lists, so UNION ALL shows it twice."]),
  [("SELECT first_name\nFROM customers\nORDER BY first_name\nUNION\nSELECT name FROM staff;", "ORDER BY is in the middle. It sorts the whole list, so it goes at the end.", "SELECT first_name\nFROM customers\nUNION\nSELECT name FROM staff\nORDER BY first_name;"),
   ("SELECT first_name, city\nFROM customers\nUNION\nSELECT name FROM staff;", "The first query has 2 columns and the second has 1.", "SELECT first_name\nFROM customers\nUNION\nSELECT name FROM staff;")], 1,
  [task("Easy", "No more repeats", "<p>This query shows 80 rows, because it keeps every repeat. Change it, so that each word is there <strong>once</strong>.</p>", L("SELECT genre FROM games", "UNION ALL", "SELECT platform FROM games;"),
        L("SELECT genre FROM games", "UNION", "SELECT platform FROM games;"), ["Take out ALL.", "There are 7 genres and 4 platforms, and no word is in both lists, so you see 11 rows."]),
   task("Medium", "Sorted too soon", "<p>This query should show all the names from A to Z. It stops with an error. Fix it.</p>", L("SELECT first_name AS name", "FROM customers", "ORDER BY name", "UNION", "SELECT name FROM staff;"),
        L("SELECT first_name AS name", "FROM customers", "UNION", "SELECT name FROM staff", "ORDER BY name;"), ["ORDER BY goes at the very end, after the second query."], broken=True),
   task("Challenge", "Old and new", "<p>How many rows are in each customer table? Show two rows: the label <code>'new'</code> with the number of rows in customers, and the label <code>'old'</code> with the number of rows in old_customers.</p>", L("-- Old and new"),
        L("-- Old and new", "SELECT 'new' AS list,", "  COUNT(*) AS total", "FROM customers", "UNION ALL", "SELECT 'old', COUNT(*)", "FROM old_customers;"), ["Each query gives one row: a label and a count.", "The new table has 25 rows and the old one has 30."])]),

 concept("intersect-and-except", "INTERSECT and EXCEPT",
  "<p>These two compare lists. <strong>INTERSECT</strong> keeps the rows that are in both. <strong>EXCEPT</strong> starts with the first list, and takes away the rows that are in the second.</p>",
  ["INTERSECT", "EXCEPT"],
  ["Decide what you want to compare, such as customer_id. Use only that column.", "Write the query for the first list.", "Write INTERSECT for the rows in both lists, or EXCEPT for the rows only in the first.", "Write the query for the second list.", "For names and other details, put it all in a named step and join the step to a table."],
  ("sql3-intersect-except", "sets"),
  ("customers who have never ordered", TRY + "<p>Then change EXCEPT to INTERSECT.</p>", L("SELECT customer_id", "FROM customers", "EXCEPT", "SELECT customer_id", "FROM orders;"),
   ["Start with all the customers, and take away everyone who is in the orders table.", "Only customer 13, Jack, is left."]),
  [("SELECT customer_id\nFROM orders\nEXCEPT\nSELECT customer_id\nFROM customers;", "The lists are the wrong way round. Every order has a customer, so nothing is left.", "SELECT customer_id\nFROM customers\nEXCEPT\nSELECT customer_id\nFROM orders;"),
   ("SELECT customer_id,\n  order_date ...\nINTERSECT\nSELECT customer_id,\n  order_date ...", "Whole rows are compared. The dates are different, so no rows match.", "SELECT customer_id ...\nINTERSECT\nSELECT customer_id ...")], 2,
  [task("Easy", "PC, but not Phone", "<p>This query shows the genres that are on PC and on Phone. Change it, so that it shows the genres on PC that are <strong>not</strong> on Phone.</p>", L("SELECT genre FROM games", "WHERE platform = 'PC'", "INTERSECT", "SELECT genre FROM games", "WHERE platform = 'Phone';"),
        L("SELECT genre FROM games", "WHERE platform = 'PC'", "EXCEPT", "SELECT genre FROM games", "WHERE platform = 'Phone';"), ["EXCEPT takes away the Phone genres. Only Racing is left."]),
   task("Medium", "A word from another database", "<p>This query should find the customers who ordered in 2026, but not in 2025. It stops with an error. Fix it.</p>", L(*bought(2026), "MINUS", *semi(bought(2025))),
        L(*bought(2026), "EXCEPT", *semi(bought(2025))), ["Some databases say MINUS. In SQLite, MySQL and SQL Server, the word is EXCEPT."], broken=True),
   task("Challenge", "In both customer tables", "<p>Which people are in the <strong>new</strong> customers table and also in the <strong>old</strong> list? Show their emails. The old emails are messy, so use <code>LOWER(TRIM(email))</code> for them.</p>", L("-- In both customer tables"),
        L("-- In both customer tables", "SELECT email", "FROM customers", "INTERSECT", "SELECT", "  LOWER(TRIM(email))", OLD + ";"), ["Clean the old emails in the second query, so that they can match.", "14 people are in both tables. If you do not clean the emails, you find only 1."])]),

 concept("tidy-text", "Tidy text",
  "<p>Text that people type is often messy. <strong>TRIM()</strong> removes spaces at the ends, <strong>LOWER()</strong> makes small letters, and <strong>REPLACE()</strong> swaps one piece of text for another. You can put one <strong>function inside another</strong>.</p>",
  ["TRIM()", "LOWER()", "REPLACE()", "Function inside a function"],
  ["Look at the messy text with SELECT.", "Use TRIM to remove the spaces at the ends.", "Put LOWER round it, so that capitals do not matter.", "If there is a symbol you do not want, use REPLACE to swap it for nothing.", "Check the result with SELECT.", "To save it, use the same functions in UPDATE."],
  ("sql3-tidy-text", "tidy"),
  ("a neat city with one capital letter", TRY + "<p>Then do the same with full_name. What goes wrong?</p>", L("SELECT DISTINCT", "  UPPER(SUBSTR(", "    TRIM(city), 1, 1))", "  || LOWER(SUBSTR(", "    TRIM(city), 2)) AS city", OLD + ";"),
   ["SUBSTR takes the first letter, and UPPER makes it a capital. The rest is made small.", "With no third number, SUBSTR takes everything up to the end.", "A full name has two words, so the second word gets no capital letter."]),
  [("WHERE LOWER(TRIM(city))\n  = 'Oakport'", "LOWER gives small letters, so it never equals a word with a capital.", "WHERE LOWER(TRIM(city))\n  = 'oakport'"),
   ("REPLACE(spent, '$')", "REPLACE needs 3 things. To remove the $, the third one is two quotes with nothing between them.", "REPLACE(spent, '$', '')")], 3,
  [task("Easy", "Capital cities", "<p>Change this query, so that every city is in <strong>capital</strong> letters.</p>", L("SELECT DISTINCT", f"  {CITY}", OLD + ";"),
        L("SELECT DISTINCT", "  UPPER(TRIM(city))", OLD + ";"), ["UPPER is the opposite of LOWER."]),
   task("Medium", "Two things are not enough", "<p>This query should take the @example.com part off each new customer's email. It stops with an error. Fix it.</p>", L("SELECT REPLACE(email,", "  '@example.com')", "FROM customers;"),
        L("SELECT REPLACE(email,", "  '@example.com', '')", "FROM customers;"), ["Say what to put in its place. Two quotes with nothing between them means nothing at all."], broken=True),
   task("Challenge", "Save the names", "<p>Change the table, so that every <strong>full_name</strong> in old_customers has small letters and no extra spaces. Then show each name <strong>once</strong>.</p>", L("-- Save the names"),
        L("-- Save the names", "UPDATE old_customers", "SET full_name =", "  LOWER(TRIM(full_name));", "SELECT DISTINCT full_name", OLD + ";"), ["UPDATE saves the clean text. There is no WHERE, because every row must be clean.", "DISTINCT shows 24 names. Press Reset database to get the messy names back."])]),

 concept("fix-prices-and-dates", "Prices and dates",
  "<p>A price such as $39.50 is text, so you cannot sort it or add it up. <strong>CAST()</strong> makes it a number. A date such as 24/05/2019 is hard to sort too. <strong>SUBSTR()</strong> cuts it up, so that you can put the <strong>year first</strong>.</p>",
  ["CAST()", "SUBSTR()", "Year-first date"],
  ["For a price, take out the $ with REPLACE.", "Put CAST( ... AS REAL) round it.", "For a date, find out if the day or the month comes first.", "Cut out the year, the month and the day with SUBSTR.", "Join them with || and dashes: year, month, day.", "If only some of the dates are wrong, use CASE to choose them."],
  [("sql3-price-text", "price"), ("sql3-date-pieces", "date")],
  ("money for each year", TRY + "<p>Then add COUNT(*) to see how many rows each year has.</p>", L(*step("clean", L("SELECT", *realdate(True), *price(), OLD)), "SELECT", "  SUBSTR(joined, 1, 4)", "    AS year,", "  ROUND(SUM(price), 2)", "    AS total", "FROM clean", "GROUP BY year;"),
   ["The step fixes the date and the price in every row.", "The year is the first 4 characters of a year-first date.", "The repeats are still in this list, so the totals are too big. The next idea fixes that."]),
  [("CAST(spent AS REAL)", "A price with a $ becomes 0, and there is no error.", "CAST(REPLACE(\n  spent, '$', '') AS REAL)"),
   ("SUBSTR(joined, 7, 10)", "The second number is how many characters to take, not where to stop.", "SUBSTR(joined, 7, 4)")], 4,
  [task("Easy", "The month, please", "<p>This query cuts out the day. Change it, so that it cuts out the <strong>month</strong>.</p>", L("SELECT joined,", "  SUBSTR(joined, 1, 2)", OLD, "WHERE joined LIKE '%/%';"),
        L("SELECT joined,", "  SUBSTR(joined, 4, 2)", OLD, "WHERE joined LIKE '%/%';"), ["The day is characters 1 and 2, and the slash is 3. So the month starts at 4."]),
   task("Medium", "A comma in the wrong place", "<p>This query should show each price as a number. It stops with an error. Fix it.</p>", L("SELECT CAST(REPLACE(", "  spent, '$', ''), REAL)", OLD + ";"),
        L("SELECT CAST(REPLACE(", "  spent, '$', '') AS REAL)", OLD + ";"), ["CAST has no comma before the type. Use the word AS."], broken=True),
   task("Challenge", "Joined in 2020", "<p>Show the <strong>old_id</strong> and the <strong>year-first date</strong> of every row where the customer joined in <strong>2020</strong>. Put the earliest date first.</p>", L("-- Joined in 2020"),
        L("-- Joined in 2020", *step("dates", L("SELECT old_id,", *realdate(), OLD)), "SELECT * FROM dates", "WHERE joined LIKE '2020%'", "ORDER BY joined, old_id;"), ["Fix the dates in a step first.", "Then the year is at the start, so LIKE '2020%' finds it.", "10 rows. The earliest is 3 January 2020."])]),

 concept("find-and-delete-duplicates", "Duplicates",
  "<p>A <strong>hidden duplicate</strong> is the same person twice, typed in different ways. Group by the clean email to <strong>find duplicates</strong>. Then <strong>keep the first</strong> row of each group, and delete the others.</p>",
  ["Hidden duplicate", "Find duplicates", "Keep the first"],
  ["Choose something that belongs to one person, such as an email.", "Group by the clean value, and use HAVING COUNT(*) > 1 to see the repeats.", "Use MIN of the id to choose the row to keep in each group.", "Run a SELECT with WHERE ... NOT IN, and check the rows.", "Change SELECT to DELETE, and leave the WHERE part as it is.", "Count the rows that are left."],
  ("sql3-keep-first", "keep"),
  ("number the rows of each person", TRY + "<p>Look for the rows with number 2.</p>", L("SELECT old_id,", *email(True, "clean"), "  ROW_NUMBER() OVER (", "    PARTITION BY", "      LOWER(TRIM(email))", "    ORDER BY old_id)", "    AS number", OLD + ";"),
   ["This is another way to find repeats, with a window from Section 3.", "Each person starts again at 1, so a row with number 2 is a repeat."]),
  [("GROUP BY email\nHAVING COUNT(*) > 1", "The messy emails are all different, so this finds nothing.", "GROUP BY LOWER(TRIM(email))\nHAVING COUNT(*) > 1"),
   ("DELETE FROM old_customers\nWHERE old_id IN (\n  SELECT MIN(old_id) ...)", "This deletes the rows you want to keep. The word NOT is missing.", "DELETE FROM old_customers\nWHERE old_id NOT IN (\n  SELECT MIN(old_id) ...)")], 5,
  [task("Easy", "Only once", "<p>This query shows the people who are in the list more than once. Change it, so that it shows the people who are there <strong>only once</strong>.</p>", L("SELECT", *email(True, "clean"), "  COUNT(*) AS total", OLD, BYMAIL, "HAVING COUNT(*) > 1;"),
        L("SELECT", *email(True, "clean"), "  COUNT(*) AS total", OLD, BYMAIL, "HAVING COUNT(*) = 1;"), ["Change > to =.", "18 people are there once, and 6 are there twice. That makes 24."]),
   task("Medium", "WHERE or HAVING?", "<p>This query should find the clean emails that are there more than once. It stops with an error. Fix it.</p>", L("SELECT", *email(True, "clean"), "  COUNT(*) AS total", OLD, "WHERE COUNT(*) > 1", BYMAIL + ";"),
        L("SELECT", *email(True, "clean"), "  COUNT(*) AS total", OLD, BYMAIL, "HAVING COUNT(*) > 1;"), ["WHERE runs before the groups are made, so it cannot count them.", "Use HAVING, after GROUP BY."], broken=True),
   task("Challenge", "Clean, then delete", "<p>First save the clean <strong>email</strong> in every row with UPDATE. Then delete the repeats, and keep the <strong>first</strong> row of each person. Finish by showing <strong>how many rows</strong> are left.</p>", L("-- Clean, then delete"),
        L("-- Clean, then delete", "UPDATE old_customers", "SET email =", "  LOWER(TRIM(email));", "DELETE FROM old_customers", *semi(repeats(key=["  GROUP BY email"])), "SELECT COUNT(*)", OLD + ";"), ["After the UPDATE, the emails are clean, so GROUP BY email is enough.", "24 rows are left."])]),

 concept("a-first-look-at-json", "JSON",
  "<p><strong>JSON</strong> is a way to write data as text, with a <strong>key and a value</strong> for each piece. <strong>JSON_EXTRACT()</strong> gets one value out, and the <strong>path</strong> says which one.</p>",
  ["JSON", "Key and value", "JSON_EXTRACT()", "Path"],
  ["Look at the JSON, and find the key you want.", "Write JSON_EXTRACT and an opening bracket.", "Write the column that holds the JSON, and a comma.", "Write the path in single quotes: a dollar sign, a dot and the key.", "Close the bracket, and give the column a name with AS."],
  ("sql3-json", "json"),
  ("a list inside JSON", TRY + "<p>Then change 0 to 1.</p>", L("SELECT JSON_EXTRACT(", "  '{\"name\": \"Pip\",", "  \"games\": [\"Maze\", \"Kart\"]}',", "  '$.games[0]') AS game;"),
   ["A value can be a list, in square brackets.", "Lists in JSON count from 0, so [0] is the first one, Maze."]),
  [("JSON_EXTRACT(data, 'city')", "The path has no dollar sign and dot, so it stops with an error.", "JSON_EXTRACT(data, '$.city')"),
   ("JSON_EXTRACT(data, '$.City')", "Capital letters matter. The key is city, so this gives NULL.", "JSON_EXTRACT(data, '$.city')")], 6,
  [task("Easy", "Points, not names", "<p>Change this query, so that it shows the <strong>points</strong> of each person.</p>", L(*signups(), "SELECT", *pull("name"), "FROM signups;"),
        L(*signups(), "SELECT", *pull("points"), "FROM signups;"), ["Change the path to $.points, and change the name after AS too."]),
   task("Medium", "The JSON is broken", "<p>This query should show Maze. It stops with an error, because there is a mistake in the JSON. Fix it.</p>", L("SELECT JSON_EXTRACT(", "  '{\"title\" \"Maze\",", "  \"price\": 9}',", "  '$.title') AS title;"),
        L("SELECT JSON_EXTRACT(", "  '{\"title\": \"Maze\",", "  \"price\": 9}',", "  '$.title') AS title;"), ["There must be a colon between a key and its value."], broken=True),
   task("Challenge", "Who has no city?", "<p>Show the <strong>name</strong> of each person who did <strong>not</strong> give a city.</p>", L("-- Who has no city?", *signups(), "SELECT * FROM signups;"),
        L("-- Who has no city?", *signups(), "SELECT", *pull("name"), "FROM signups", "WHERE JSON_EXTRACT(data,", "  '$.city') IS NULL;"), ["If a key is not there, JSON_EXTRACT gives NULL.", "Use IS NULL, not = NULL. The answer is Fay."])]),
]

notes = {"title": "Section 5 notes: Combining and Cleaning Data",
         "summary": "Step-by-step notes for Section 5: UNION, INTERSECT and EXCEPT, tidy text, prices and dates, duplicates and JSON, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"No more repeats": 11, "Sorted too soon": 39, "Old and new": [("new", 25), ("old", 30)], "PC, but not Phone": [("Racing",)], "A word from another database": 6, "In both customer tables": 14,
         "Capital cities": 8, "Two things are not enough": 25, "Save the names": 24, "The month, please": 19, "A comma in the wrong place": 30, "Joined in 2020": 10,
         "Only once": 18, "WHERE or HAVING?": 6, "Clean, then delete": [(24,)], "Points, not names": [(40,), (75,), (60,), (20,)], "The JSON is broken": [("Maze",)], "Who has no city?": [("Fay",)]}

if __name__ == "__main__":
    if check(concepts, SHOWS, EXTRA):
        sys.exit(1)
    save_notes(notes, 5)
