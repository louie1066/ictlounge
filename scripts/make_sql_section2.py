"""Builds content/sql-course/section-2.json (SQL Basic, Section 2 Choosing What to See). Run: python3 scripts/make_sql_section2.py
Same pattern as make_sql_section1.py (helpers, checks, shop-small.db, code lines of 30 characters at most, one clause per line).
Diagrams: scripts/make_sql_diagrams.py (section_2). Notes: scripts/make_sql_notes2.py reuses T2, ALT2, REM2 from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3).
Decimals: only sums that show clean numbers are used (price * 2, * 3, + 1, - 2 and whole-number stock sums); ROUND is Section 5."""
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import SC, DB, MAX, L, img, same, uses, rows, RUNS, whole   # noqa: E402,F401


def cols(names, order=True):
    c = {"type": "columns_are", "columns": names,
         "label": "Shows the columns " + ", ".join(names) + (" in that order" if order else ""),
         "fail": "Show exactly these columns" + (", in this order" if order else "") + ": <code>" + ", ".join(names) + "</code>."}
    if not order:
        c["order"] = False
    return c


ALT2 = {
    "choose": "Choosing columns. The games table has the columns game_id, title, genre, platform, price, stock and release_date. The query SELECT title, price FROM games; keeps only the title and price columns, with a comma between them, and the result table shows just those two columns for all 40 games.",
    "alias": "Renaming a column with AS. The query SELECT price AS cost FROM games; shows the price column under a new heading, cost. The values 19.99, 29.99 and 12.99 stay the same. Only the heading in the result changes: the table is not changed.",
    "distinct": "Removing repeats with DISTINCT. The genre column has 40 values, and Racing appears nine times. SELECT genre FROM games; shows all 40. SELECT DISTINCT genre FROM games; shows each different genre once: 7 rows.",
    "limit": "LIMIT shows only the first rows. The games table has 40 rows. SELECT * FROM games LIMIT 5; shows only rows 1 to 5, and the other 35 rows are left out.",
    "calc": "A calculation in a query. SELECT title, price * 2 FROM games; works out price times 2 for every row. Space Racer, 19.99, becomes 39.98; Drum Planet, 29.99, becomes 59.98. The price column in the table does not change.",
    "concat": "Joining text with two bars. first_name || ' ' || last_name joins Quinn, a space and Taylor into one piece of text: Quinn Taylor. The space is typed in single quotes.",
    "layout": "Comments and layout. A comment starts with two dashes and SQL ignores it. On the left, a query squashed onto one line is hard to read. On the right, the same query has a comment on top, SELECT, each column and FROM on their own lines, with the columns pushed in two spaces.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T2 = {
    "Clause": {"word": "Clause", "say": "One part of a query that starts with a keyword, such as SELECT or FROM.", "eg": "FROM games", "mark": "FROM games"},
    "Column list": {"word": "Column list", "say": "The columns to show, with a comma between each name.", "eg": "title, price", "mark": "title, price"},
    "Comma": {"word": "Comma", "say": "The , that separates one column name from the next.", "eg": "title, price", "mark": ","},
    "AS": {"word": "AS", "say": "Gives a column a new name in the result.", "eg": "price AS cost", "mark": "AS"},
    "Alias": {"word": "Alias", "say": "The new name you give a column. It only changes the heading in the result.", "eg": "cost", "mark": "cost"},
    "Duplicate": {"word": "Duplicate", "say": "A repeat: a row that is exactly the same as another.", "eg": "Racing, Racing", "mark": "Racing, Racing"},
    "DISTINCT": {"word": "DISTINCT", "say": "Removes repeated rows from the result.", "eg": "SELECT DISTINCT genre", "mark": "DISTINCT"},
    "LIMIT": {"word": "LIMIT", "say": "Sets the most rows the result will show.", "eg": "LIMIT 5", "mark": "LIMIT 5"},
    "Expression": {"word": "Expression", "say": "A calculation inside a query. SQL works it out for every row.", "eg": "price * 2", "mark": "price * 2"},
    "Operator": {"word": "Operator", "say": "A symbol that does a calculation: + - * /", "eg": "+  -  *  /", "mark": "+  -  *  /"},
    "Concatenate": {"word": "Concatenate", "say": "To join pieces of text into one piece of text.", "eg": "'Hi ' || 'Sam'", "mark": "||"},
    "||": {"word": "||", "say": "The two bars that join text together.", "eg": "first_name || last_name", "mark": "||"},
    "Single quotes": {"word": "Single quotes", "say": "The ' ' round text that you type into a query.", "eg": "' '", "mark": "' '"},
    "Comment": {"word": "Comment", "say": "A note for people that SQL ignores. It starts with --.", "eg": "-- show the prices", "mark": "-- show the prices"},
    "Layout": {"word": "Layout", "say": "How you arrange code with new lines and spaces so it is easy to read.", "eg": "SELECT and FROM on their own lines", "mark": "SELECT and FROM on their own lines"},
}

REM2 = {
    1: ["SELECT can name the columns you want, instead of the star.",
        "Put a comma between column names, but not after the last one.",
        "The result shows the columns in the order you list them.",
        "FROM says which table the columns come from."],
    2: ["AS gives a column a new name in the result.",
        "The new name is an alias. It changes the heading only, not the table.",
        "Use one word for an alias, with an underscore for a gap, like <code>game_name</code>."],
    3: ["DISTINCT removes repeated rows from the result.",
        "Put DISTINCT straight after SELECT.",
        "With two columns, DISTINCT keeps each different pair once.",
        "The table itself does not change."],
    4: ["LIMIT sets the most rows the result will show.",
        "LIMIT is the last line of the query, just before the semicolon.",
        "With no sorting, you get the first rows stored in the table.",
        "If the table has fewer rows than the limit, you get them all."],
    5: ["<code>+ - * /</code> do sums on every row.",
        "The table does not change, only the result.",
        "Brackets work first, as in maths.",
        "Dividing whole numbers gives a whole number: <code>5 / 2</code> is 2. Use <code>5 / 2.0</code> for 2.5."],
    6: ["<code>||</code> joins text together.",
        "Text you type goes in single quotes, such as <code>' '</code> for a space.",
        "Do not use <code>+</code> to join text.",
        "If one part is missing, the whole joined text is missing."],
    7: ["A comment starts with <code>--</code>, and SQL ignores it.",
        "Comments explain a query to people.",
        "Put each clause on its own line.",
        "With a long column list, put each column on its own line."],
    8: ["SELECT names the columns, with commas between them.",
        "AS renames, DISTINCT removes repeats and LIMIT caps the rows.",
        "<code>+ - * /</code> calculate, and <code>||</code> joins text.",
        "<code>--</code> starts a comment. Keep one clause per line."],
}

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "choosing-columns", "title": "Choosing Columns",
 "summary": "Pick only the columns you want with SELECT, put commas between them, and choose the order they appear in.",
 "steps": [
  {"type": "learn", "title": "Naming the columns you want",
   "html": "<p>In Section 1 you used <code>SELECT *</code> to show every column. Often you only want a few.</p>"
           "<p>To choose columns, write their names after SELECT. This is a <strong>column list</strong>.</p><!--term-->"
           "<p>Put a <strong>comma</strong> between one name and the next. Do not put a comma after the last one.</p><!--term-->",
   "terms": [T2["Column list"], T2["Comma"]],
   "image": img("sql-choose-columns", ALT2["choose"]),
   "code": L("SELECT title, price", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>The result has only two columns: title and price.</li><li>All 40 games are still there. Only the columns are chosen.</li></ul>",
   "cheat": [{"code": "SELECT title, price\nFROM games;", "say": "Shows only the title and price columns."}]},
  {"type": "quiz", "ask": "Which query shows only the title and genre of every game?",
   "options": ["SELECT title, genre FROM games;", "SELECT * FROM games;", "SELECT title genre, FROM games;", "SELECT games FROM title, genre;"], "answer": 0,
   "explain": "Write the column names after SELECT, with a comma between them. SELECT * would show every column."},
  {"type": "learn", "title": "Clauses and the order of columns",
   "html": "<p>A query is made of <strong>clauses</strong>. Each clause starts with a keyword: SELECT is one clause, and FROM is another.</p><!--term-->"
           "<p>The result shows the columns in the order you list them. The table's own order does not matter.</p>"
           "<p>Put each clause on its own line, so a long query stays easy to read.</p>",
   "terms": [T2["Clause"]],
   "code": L("SELECT price, title", "FROM games;"),
   "after": "<ul><li>Try it and press Run. The price column comes first now.</li><li>In the games table, title is before price. The result follows your list.</li><li>Change the order again: type <code>title, price</code>.</li></ul>",
   "cheat": [{"code": "SELECT price, title", "say": "The columns appear in the order you list them."}],
   "remember": REM2[1]},
  {"type": "quiz", "predict": True, "ask": "Predict: which column comes first in the result? Choose, then run the query to check.",
   "code": L("SELECT genre, title", "FROM games;"),
   "options": ["genre", "title", "game_id", "price"], "answer": 0,
   "explain": "The result follows your list, so genre comes first and title second. game_id and price are not in the list, so they are left out."},
  {"type": "fill", "ask": "Complete the query so it shows the title and the price.",
   "code": L("SELECT [[title]][[,]] [[price]]", "[[FROM]] games;"),
   "extra": ["table", ";", "games"],
   "explain": "The column names go after SELECT, with a comma between them. FROM says which table to look in."},
  {"type": "code", "title": "Spot the bug: a missing comma",
   "html": "<p>This query should show the title and the price. Press <strong>Run</strong> and look at the result.</p><ul><li>There is no error message. But how many columns does the result have?</li><li>Fix the bug so that both columns show.</li></ul>",
   "starter": L("SELECT title price", "FROM games;"),
   "hint": "Without a comma, SQL thinks price is a new name for title. Put a comma between title and price.",
   "checks": [cols(["title", "price"]), same("Shows the title and price of all 40 games", "Show both columns for every game."), uses("FROM games", "Uses FROM games", "Look in the games table: <code>FROM games</code>."), RUNS],
   "solution": L("SELECT title, price", "FROM games;")},
  {"type": "code", "title": "Your turn: the customer list",
   "html": "<p>Show the <strong>first_name</strong>, <strong>last_name</strong> and <strong>email</strong> of every customer, in that order.</p><ul><li>Check the column names in the Tables panel.</li><li>Put commas between the names.</li></ul>",
   "starter": L("-- Show names and emails"),
   "hint": "SELECT first_name, last_name, then email on the next line. Then FROM customers; on its own line.",
   "checks": [cols(["first_name", "last_name", "email"]), same("Shows 25 customers with those three columns", "Show the three columns for every customer."), uses("FROM customers", "Uses FROM customers", "Look in the customers table: <code>FROM customers</code>."), RUNS],
   "solution": L("-- Show names and emails", "SELECT first_name, last_name,", "  email", "FROM customers;")},
  {"type": "code", "title": "Your turn: change the order",
   "html": "<p>Show the <strong>genre</strong> first, then the <strong>title</strong>, then the <strong>platform</strong> of every game.</p>",
   "starter": L("-- Genre, title, platform"),
   "hint": "The order you type is the order of the result: SELECT genre, title, platform",
   "checks": [cols(["genre", "title", "platform"]), same("Shows 40 games with those three columns", "Show the three columns for every game."), uses("FROM games", "Uses FROM games", "Look in the games table: <code>FROM games</code>."), RUNS],
   "solution": L("-- Genre, title, platform", "SELECT genre, title, platform", "FROM games;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "renaming-with-as", "title": "Renaming a Column with AS",
 "summary": "Give a column a new name in the result with AS, so the headings are short, clear and friendly.",
 "steps": [
  {"type": "learn", "title": "A new name for a column",
   "html": "<p>The heading of a result column is the column's name. Sometimes you want a nicer heading.</p>"
           "<p><strong>AS</strong> gives a column a new name in the result.</p><!--term-->"
           "<p>The new name is called an <strong>alias</strong>. It goes after AS.</p><!--term-->",
   "terms": [T2["AS"], T2["Alias"]],
   "image": img("sql-alias", ALT2["alias"]),
   "code": L("SELECT title,", "  price AS cost", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The price column now has the heading <strong>cost</strong>.</li><li>The numbers are the same. Only the heading changed.</li></ul>",
   "cheat": [{"code": "price AS cost", "say": "Shows the price column with the heading cost."}]},
  {"type": "quiz", "ask": "What does AS do in a query?",
   "options": ["Gives a column a new name in the result", "Changes the name of the column in the table", "Deletes a column", "Adds up a column"], "answer": 0,
   "explain": "AS gives a column an alias: a new heading in the result. The table itself is never changed by a SELECT."},
  {"type": "learn", "title": "Aliases for friendly headings",
   "html": "<p>An alias only changes the heading of the result. The table keeps the old name, so you can use the old name in your next query.</p>"
           "<p>Use <strong>one word</strong> for an alias. If you want a gap, use an underscore, like <code>game_name</code>.</p>"
           "<p>You can rename as many columns as you like. Put a comma after each one except the last.</p>",
   "code": L("SELECT first_name AS name,", "  email AS contact", "FROM customers;"),
   "after": "<ul><li>Try it and press Run.</li><li>The headings are name and contact.</li><li>Open the Tables panel. The customers table still has first_name and email.</li></ul>",
   "cheat": [{"code": "first_name AS name", "say": "Renames a column. One word, with _ for a gap."}],
   "remember": REM2[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: what is the heading of the result column? Choose, then run the query to check.",
   "code": L("SELECT price AS cost", "FROM games;"),
   "options": ["cost", "price", "price AS cost", "games"], "answer": 0,
   "explain": "The alias is the new heading, so the column is called cost. The numbers underneath are still the prices."},
  {"type": "fill", "ask": "Complete the query so the title column is called game.",
   "code": L("SELECT title [[AS]] [[game]]", "FROM games;"),
   "extra": ["IS", "name"],
   "explain": "AS comes after the column name, and the alias comes after AS."},
  {"type": "code", "title": "Spot the bug: two words",
   "html": "<p>This query should call the title column <strong>game_name</strong>, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("SELECT title AS game name,", "  price", "FROM games;"),
   "hint": "An alias is one word. Join the two words with an underscore: game_name.",
   "checks": [cols(["game_name", "price"]), same("Shows the title and price of all 40 games", "Show the title and the price of every game."), uses("AS", "Uses AS", "Rename the column with <code>AS</code>."), RUNS],
   "solution": L("SELECT title AS game_name,", "  price", "FROM games;")},
  {"type": "code", "title": "Your turn: friendly headings",
   "html": "<p>Show every game's <strong>title</strong> with the heading <strong>game</strong>, and its <strong>price</strong> with the heading <strong>cost</strong>.</p>",
   "starter": L("-- Rename two columns"),
   "hint": "SELECT title AS game, then price AS cost on the next line, with a comma after game. Then FROM games;",
   "checks": [cols(["game", "cost"]), same("Shows the title and price of all 40 games", "Show the title and the price of every game."), uses("AS", "Uses AS twice", "Use <code>AS</code> for both columns.", n=2), RUNS],
   "solution": L("-- Rename two columns", "SELECT title AS game,", "  price AS cost", "FROM games;")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "distinct", "title": "DISTINCT: No Repeats",
 "summary": "Remove repeated rows from a result with DISTINCT, to see every different genre, platform or city once.",
 "steps": [
  {"type": "learn", "title": "Repeats in a column",
   "html": "<p>Many games share a genre. Run this query and you see Racing, Platform and the others again and again.</p>"
           "<p>A row that is exactly the same as another is a <strong>duplicate</strong>.</p><!--term-->"
           "<p>Often you do not want the repeats. You want to know: which different genres are there?</p>",
   "terms": [T2["Duplicate"]],
   "code": L("SELECT genre", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>There are 40 rows, one for each game.</li><li>Racing appears nine times. Scroll down to find it.</li></ul>",
   "cheat": [{"code": "duplicate", "say": "A row that is exactly the same as another."}]},
  {"type": "quiz", "ask": "In a result, what is a duplicate?",
   "options": ["A row that is exactly the same as another", "A column that has the same name as another one", "A row that has an empty value in every column", "A value that is bigger than all of the others"], "answer": 0,
   "explain": "A duplicate is a repeat. The genre Racing appears nine times, so Racing is repeated nine times in that result."},
  {"type": "learn", "title": "DISTINCT",
   "html": "<p><strong>DISTINCT</strong> removes repeated rows from the result.</p><!--term-->"
           "<p>Put DISTINCT straight after SELECT, before the column names.</p>"
           "<p>The table does not change. DISTINCT only changes what the result shows.</p>",
   "terms": [T2["DISTINCT"]],
   "image": img("sql-distinct", ALT2["distinct"]),
   "code": L("SELECT DISTINCT genre", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>Now there are only 7 rows: each genre once.</li><li>Change <code>genre</code> to <code>platform</code> and run it again.</li></ul>",
   "cheat": [{"code": "SELECT DISTINCT genre", "say": "Shows each different genre once."}]},
  {"type": "learn", "title": "DISTINCT with two columns",
   "html": "<p>With two columns, DISTINCT looks at the pair. Racing on PC and Racing on Console are two different pairs, so both stay. Only exact repeats of a pair go.</p>"
           "<p>DISTINCT works on the whole row, not on one column.</p>",
   "code": L("SELECT DISTINCT genre,", "  platform", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>There are 19 different pairs of genre and platform.</li><li>No pair is shown twice.</li></ul>",
   "cheat": [{"code": "SELECT DISTINCT a, b", "say": "Keeps each different pair of values once."}],
   "remember": REM2[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this query show? Choose, then run it to check.",
   "code": L("SELECT DISTINCT platform", "FROM games;"),
   "options": ["4", "40", "7", "1"], "answer": 0,
   "explain": "The shop sells games on 4 platforms: PC, Console, Phone and Handheld. DISTINCT shows each one once."},
  {"type": "fill", "ask": "Complete the query so every genre shows once.",
   "code": L("SELECT [[DISTINCT]] genre", "[[FROM]] games;"),
   "extra": ["UNIQUE", "IN"],
   "explain": "DISTINCT goes straight after SELECT, then the column. FROM says which table."},
  {"type": "code", "title": "Spot the bug: DISTINCT in the wrong place",
   "html": "<p>This query should show each platform once, but it stops with an error. Press <strong>Run</strong>, read the yellow box and fix the bug.</p>",
   "starter": L("SELECT platform DISTINCT", "FROM games;"),
   "hint": "DISTINCT goes straight after SELECT, before the column name.",
   "checks": [same("Shows the 4 different platforms", "Show each platform once."), rows(4, "Shows 4 rows", "There are 4 platforms, so show 4 rows."), uses("DISTINCT", "Uses DISTINCT", "Remove the repeats with <code>DISTINCT</code>."), RUNS],
   "solution": L("SELECT DISTINCT platform", "FROM games;")},
  {"type": "code", "title": "Your turn: where do customers live?",
   "html": "<p>Show each <strong>city</strong> in the customers table once.</p><ul><li>Look at the result. One row says NULL in grey. It stands for customers with no city: a missing value.</li><li>You will meet missing values in Section 3.</li></ul>",
   "starter": L("-- Each city once"),
   "hint": "SELECT DISTINCT city on one line, then FROM customers; on the next.",
   "checks": [cols(["city"]), same("Shows each city once (8 rows)", "Show each city once."), uses("DISTINCT", "Uses DISTINCT", "Remove the repeats with <code>DISTINCT</code>."), RUNS],
   "solution": L("-- Each city once", "SELECT DISTINCT city", "FROM customers;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "limit", "title": "LIMIT: Only the First Rows",
 "summary": "Show only the first few rows of a result with LIMIT, so you can peek at a big table without scrolling.",
 "steps": [
  {"type": "learn", "title": "Only the first rows",
   "html": "<p>Some tables have thousands of rows. You do not always want to see them all.</p>"
           "<p><strong>LIMIT</strong> sets the most rows the result will show. LIMIT 5 shows the first 5 rows.</p><!--term-->"
           "<p>LIMIT goes on its own line, after FROM, and it is the last clause of the query.</p>",
   "terms": [T2["LIMIT"]],
   "image": img("sql-limit", ALT2["limit"]),
   "code": L("SELECT *", "FROM games", "LIMIT 5;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Only 5 rows show, even though the table has 40.</li><li>Change <code>5</code> to <code>10</code> and run it again.</li></ul>",
   "cheat": [{"code": "LIMIT 5;", "say": "Shows at most 5 rows. It is the last line."}]},
  {"type": "quiz", "ask": "Where does LIMIT go in a query?",
   "options": ["On the last line, after FROM", "On the first line, before SELECT", "Between SELECT and FROM", "Inside the table name"], "answer": 0,
   "explain": "LIMIT is the last clause. The semicolon goes at the end of the LIMIT line."},
  {"type": "learn", "title": "A quick peek",
   "html": "<p>LIMIT is great for a quick peek at a table, with the columns you choose.</p>"
           "<p>With no sorting, you get the first rows <strong>stored</strong> in the table. In Section 4 you will learn to sort first, so that LIMIT gives you the cheapest or newest.</p>"
           "<p>If the table has fewer rows than the limit, you just get all of them.</p>",
   "code": L("SELECT title, price", "FROM games", "LIMIT 3;"),
   "after": "<ul><li>Try it and press Run. You see three games.</li><li>Now change the limit to <code>100</code>. How many rows do you get?</li></ul>",
   "cheat": [{"code": "SELECT title, price\nFROM games\nLIMIT 3;", "say": "A quick peek at three games."}],
   "remember": REM2[4]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this query show? Choose, then run it to check.",
   "code": L("SELECT *", "FROM customers", "LIMIT 100;"),
   "options": ["25", "100", "1", "0"], "answer": 0,
   "explain": "LIMIT only sets the most rows. The customers table has just 25 rows, so you get all 25."},
  {"type": "fill", "ask": "Complete the query so it shows only the first 3 games.",
   "code": L("SELECT title", "FROM games", "[[LIMIT]] [[3]];"),
   "extra": ["TOP", "40"],
   "explain": "LIMIT comes last, followed by the most rows you want."},
  {"type": "code", "title": "Spot the bug: LIMIT in the wrong place",
   "html": "<p>This query should show the first 5 games, but it stops with an error. Press <strong>Run</strong>, read the yellow box and fix the bug.</p>",
   "starter": L("SELECT *", "LIMIT 5", "FROM games;"),
   "hint": "FROM comes before LIMIT. LIMIT is the last line.",
   "checks": [rows(5, "Shows 5 rows", "Show the first 5 games."), same("Shows the first 5 games", "Show the first 5 rows of games.", order=True), uses("LIMIT", "Uses LIMIT", "Use <code>LIMIT 5</code>."), RUNS],
   "solution": L("SELECT *", "FROM games", "LIMIT 5;")},
  {"type": "code", "title": "Your turn: the first customers",
   "html": "<p>Show the <strong>first_name</strong> and <strong>city</strong> of the first <strong>4</strong> customers.</p>",
   "starter": L("-- First 4 customers"),
   "hint": "SELECT first_name, city then FROM customers then LIMIT 4; each on its own line.",
   "checks": [cols(["first_name", "city"]), rows(4, "Shows 4 rows", "Show only 4 customers."), same("Shows the first 4 customers", "Show the first 4 customers.", order=True), uses("LIMIT", "Uses LIMIT", "Use <code>LIMIT 4</code>."), RUNS],
   "solution": L("-- First 4 customers", "SELECT first_name, city", "FROM customers", "LIMIT 4;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "calculations", "title": "Calculations in a Query",
 "summary": "Do sums inside a query with + - * and /, name the answer with AS, use brackets, and watch out for dividing whole numbers.",
 "steps": [
  {"type": "learn", "title": "Sums in a query",
   "html": "<p>A query can do sums. A calculation in a query is an <strong>expression</strong>. SQL works it out for every row.</p><!--term-->"
           "<p>The symbols are <strong>operators</strong>: <code>+</code> add, <code>-</code> take away, <code>*</code> times and <code>/</code> divide.</p><!--term-->"
           "<p>Here the shop doubles every price.</p>",
   "terms": [T2["Expression"], T2["Operator"]],
   "image": img("sql-calculation", ALT2["calc"]),
   "code": L("SELECT title,", "  price * 2", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>Space Racer cost 19.99. In the new column it shows 39.98.</li><li>The price column in the table has not changed.</li></ul>",
   "cheat": [{"code": "price * 2", "say": "A calculation. SQL works it out for every row."},
             {"code": "+  -  *  /", "say": "Add, take away, times, divide."}]},
  {"type": "quiz", "ask": "What does price * 2 show for a game that costs 12.99?",
   "options": ["25.98", "14.99", "6.495", "12.992"], "answer": 0,
   "explain": "The star means times, so 12.99 * 2 = 25.98. The price in the table stays 12.99."},
  {"type": "learn", "title": "Name it, and use brackets",
   "html": "<p>The new column's heading is the sum itself. Use <strong>AS</strong> to give it a better name.</p>"
           "<p>Brackets work first, as in maths. In <code>(price - 2) * 2</code> the take away happens before the times.</p>",
   "code": L("SELECT title,", "  (price - 2) * 2 AS sale", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>Space Racer: 19.99 - 2 = 17.99, then times 2 = 35.98.</li><li>Take the brackets away and run it again. The numbers change, because times comes first.</li></ul>",
   "cheat": [{"code": "(price - 2) * 2", "say": "Brackets work first."},
             {"code": "price * 2 AS double_price", "say": "Name the answer with AS."}]},
  {"type": "learn", "title": "Dividing whole numbers",
   "html": "<p>Careful: when you divide a whole number by a whole number, SQL gives a <strong>whole number</strong>. The part after the point is dropped. So <code>5 / 2</code> is 2, not 2.5.</p>"
           "<p>To get the decimal answer, divide by a number with a decimal point: <code>5 / 2.0</code> is 2.5.</p>",
   "code": L("SELECT title, stock,", "  stock / 2,", "  stock / 2.0", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>Find Drum Planet. It has 5 in stock. <code>stock / 2</code> gives 2 and <code>stock / 2.0</code> gives 2.5.</li></ul>",
   "cheat": [{"code": "5 / 2   5 / 2.0", "say": "Gives 2 and 2.5: whole numbers give whole numbers."}],
   "remember": REM2[5]},
  {"type": "quiz", "predict": True, "ask": "Predict: Drum Planet has 5 in stock. What does stock / 2 show for it? Choose, then run the query to check.",
   "code": L("SELECT title, stock / 2", "FROM games;"),
   "options": ["2", "2.5", "3", "10"], "answer": 0,
   "explain": "Both numbers are whole numbers, so the answer is a whole number and the .5 is dropped. stock / 2.0 would give 2.5."},
  {"type": "fill", "ask": "Complete the query so it shows each game's stock plus 10.",
   "code": L("SELECT title,", "  stock [[+]] [[10]]", "FROM games;"),
   "extra": ["-", "*"],
   "explain": "The + operator adds. The answer is worked out for every row; the stock column does not change."},
  {"type": "code", "title": "Spot the bug: a whole-number answer",
   "html": "<p>This query should show half of each game's stock, with decimals when the stock is odd. Press <strong>Run</strong>: Drum Planet shows 2, but it should show 2.5. Fix the bug.</p>",
   "starter": L("SELECT title,", "  stock / 2 AS half", "FROM games;"),
   "hint": "Divide by 2.0 instead of 2, so the answer keeps its decimals.",
   "checks": [cols(["title", "half"]), same("Shows each game with half its stock, as a decimal", "Drum Planet should show 2.5. Divide by a number with a decimal point."), RUNS],
   "solution": L("SELECT title,", "  stock / 2.0 AS half", "FROM games;")},
  {"type": "code", "title": "Your turn: double prices",
   "html": "<p>Show each game's <strong>title</strong>, and a column called <strong>double_price</strong> that holds the price times 2.</p>",
   "starter": L("-- Title and double price"),
   "hint": "SELECT title, then price * 2 AS double_price on the next line, then FROM games;",
   "checks": [cols(["title", "double_price"]), same("Shows each game with its price times 2", "Make double_price with <code>price * 2</code>."), uses("*", "Uses * (times)", "Work it out with <code>price * 2</code>."), RUNS],
   "solution": L("-- Title and double price", "SELECT title,", "  price * 2 AS double_price", "FROM games;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "joining-text", "title": "Joining Text",
 "summary": "Join pieces of text into one with ||, add spaces with single quotes, and see why + does not join text.",
 "steps": [
  {"type": "learn", "title": "Two bars join text",
   "html": "<p>To <strong>concatenate</strong> is to join pieces of text into one piece of text.</p><!--term-->"
           "<p>In SQL, two bars <code>||</code> do the joining.</p><!--term-->"
           "<p>This query joins every customer's first name and last name.</p>",
   "terms": [T2["Concatenate"], T2["||"]],
   "image": img("sql-concat", ALT2["concat"]),
   "code": L("SELECT first_name || last_name", "FROM customers;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The names are joined, but they run together: QuinnTaylor. We need a space.</li></ul>",
   "cheat": [{"code": "a || b", "say": "Joins two pieces of text."}]},
  {"type": "quiz", "ask": "What does the || operator do?",
   "options": ["Joins pieces of text together", "Adds two numbers to make a total", "Compares two pieces of text", "Splits a piece of text into two"], "answer": 0,
   "explain": "Two bars join text: 'Hi ' || 'Sam' makes 'Hi Sam'. Numbers are added with +."},
  {"type": "learn", "title": "Adding a space",
   "html": "<p>Text you type yourself goes in <strong>single quotes</strong>.</p><!--term-->"
           "<p>A space is text too: <code>' '</code>. Put it between the two names.</p>"
           "<p>Give the joined column a name with AS.</p>",
   "terms": [T2["Single quotes"]],
   "code": L("SELECT first_name || ' ' ||", "  last_name AS full_name", "FROM customers;"),
   "after": "<ul><li>Try it and press Run.</li><li>The names now read Quinn Taylor, with a space.</li><li>Change <code>' '</code> to <code>' - '</code> and run it again.</li></ul>",
   "cheat": [{"code": "first_name || ' ' || last_name", "say": "Joins two names with a space between."}]},
  {"type": "learn", "title": "Missing values",
   "html": "<p>Two customers have no city: their city is a missing value. When one part of a joined text is missing, the whole joined text is missing.</p>"
           "<p>Missing values show as grey NULL. You will search for them in Section 3.</p>",
   "code": L("SELECT first_name || ' in ' ||", "  city AS home", "FROM customers;"),
   "after": "<ul><li>Try it and press Run.</li><li>Most rows say, for example, Quinn in Stonehaven.</li><li>Find the two rows that say NULL. Those customers have no city.</li></ul>",
   "cheat": [{"code": "NULL", "say": "A missing value. Joined with text, the answer is NULL too."}],
   "remember": REM2[6]},
  {"type": "quiz", "predict": True, "ask": "Predict what this query shows. Choose, then run it to check.",
   "code": L("SELECT title + ' Deluxe'", "FROM games;"),
   "options": ["0 for every game", "Space Racer Deluxe, and so on", "An error message", "Only the first game"], "answer": 0,
   "explain": "The + operator is for numbers, not text. SQL treats the title as 0, so every row shows 0. Join text with ||."},
  {"type": "fill", "ask": "Complete the query so it joins the names with a space.",
   "code": L("SELECT first_name [[||]] ' ' [[||]]", "  last_name [[AS]] full_name", "FROM customers;"),
   "extra": ["+", ","],
   "explain": "|| joins text, ' ' is a space, and AS names the new column."},
  {"type": "code", "title": "Spot the bug: plus is not for text",
   "html": "<p>This query should show each customer's full name. Press <strong>Run</strong>: every row shows 0. Fix the bug.</p>",
   "starter": L("SELECT first_name + ' ' +", "  last_name AS full_name", "FROM customers;"),
   "hint": "Join text with || (two bars), not with +.",
   "checks": [cols(["full_name"]), same("Shows every customer's full name", "Each row should read like Quinn Taylor."), uses("||", "Uses ||", "Join the text with <code>||</code>.", n=2), RUNS],
   "solution": L("SELECT first_name || ' ' ||", "  last_name AS full_name", "FROM customers;")},
  {"type": "code", "title": "Your turn: a label for every game",
   "html": "<p>Show one column called <strong>game</strong> that reads like <code>Space Racer (PC)</code>: the title, a space, then the platform in brackets.</p>",
   "starter": L("-- Title and platform"),
   "hint": "title || ' (' || platform || ')' AS game. Put each || at the end of a line to keep lines short.",
   "checks": [cols(["game"]), same("Shows every game as title (platform)", "Each row should read like Space Racer (PC)."), uses("||", "Uses || three times", "Join the pieces with <code>||</code>.", n=3), RUNS],
   "solution": L("-- Title and platform", "SELECT title || ' (' ||", "  platform || ')' AS game", "FROM games;")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "comments-and-tidy-layout", "title": "Comments and Tidy Layout",
 "summary": "Add comments that SQL ignores, and lay out a query clearly with each clause and each column on its own line.",
 "steps": [
  {"type": "learn", "title": "Comments",
   "html": "<p>A <strong>comment</strong> is a note for people. SQL ignores it.</p><!--term-->"
           "<p>A comment starts with two dashes <code>--</code> and lasts to the end of the line.</p>"
           "<p>Comments tell the next person, or you tomorrow, what a query is for.</p>",
   "terms": [T2["Comment"]],
   "image": img("sql-layout", ALT2["layout"]),
   "code": L("-- Every game and its price", "SELECT title, price", "FROM games;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The comment is grey and the query runs as normal.</li></ul>",
   "cheat": [{"code": "-- a note", "say": "A comment: SQL ignores the rest of the line."}]},
  {"type": "quiz", "ask": "What does SQL do with a comment?",
   "options": ["Ignores it", "Runs it as a query", "Shows it in the result", "Reports an error"], "answer": 0,
   "explain": "A comment is for people. SQL skips everything from -- to the end of the line."},
  {"type": "learn", "title": "Tidy layout",
   "html": "<p><strong>Layout</strong> is how you arrange code with new lines and spaces. SQL does not mind, but people do.</p><!--term-->"
           "<p>Put each clause on its own line. When there are many columns, put each column on its own line too, pushed in by two spaces.</p>"
           "<p>You can also use <code>--</code> to switch a line off for a moment, to see what changes.</p>",
   "terms": [T2["Layout"]],
   "code": L("-- Tidy layout", "SELECT", "  title,", "  genre,", "  price", "FROM games;"),
   "after": "<ul><li>Try it and press Run.</li><li>Put <code>--</code> in front of <code>genre,</code> and run it again. The genre column disappears.</li></ul>",
   "cheat": [{"code": "SELECT\n  title,\n  price\nFROM games;", "say": "A tidy layout: one clause or column per line."}],
   "remember": REM2[7]},
  {"type": "quiz", "predict": True, "ask": "Predict: which columns does this query show? Choose, then run it to check.",
   "code": L("SELECT title,", "  -- price,", "  genre", "FROM games;"),
   "options": ["title and genre", "title, price and genre", "price only", "Nothing: it is an error"], "answer": 0,
   "explain": "The line with -- is ignored, so price is left out. The result shows title and genre."},
  {"type": "fill", "ask": "Complete the comment and the query.",
   "code": L("[[--]] Every title", "SELECT title", "[[FROM]] games;"),
   "extra": ["//", "IN"],
   "explain": "A comment starts with --. FROM says which table to look in."},
  {"type": "code", "title": "Spot the bug: a comment that hides code",
   "html": "<p>This query should show the title and price, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("-- SELECT title, price", "FROM games;"),
   "hint": "The -- turned the SELECT line into a comment. Take it away.",
   "checks": [cols(["title", "price"]), same("Shows the title and price of every game", "Show the title and the price of every game."), uses("SELECT", "Uses SELECT", "The query must start with <code>SELECT</code>."), RUNS],
   "solution": L("SELECT title, price", "FROM games;")},
  {"type": "code", "title": "Your turn: tidy it up",
   "html": "<p>This query works, but it is squashed together. Rewrite it with each column and each clause on its own line, and add a comment on top. Also give the price column the heading <strong>cost</strong>.</p><p>Submit checks the columns and rows, not the layout: tidy it so that you can read it.</p>",
   "starter": L("SELECT title,genre,price", "FROM games;"),
   "hint": "Put SELECT on a line, then title, genre and price AS cost each on their own line with two spaces in front, then FROM games;",
   "checks": [cols(["title", "genre", "cost"]), same("Shows title, genre and cost of every game", "Show the title, genre and price (as cost) of every game."), uses("AS", "Uses AS", "Rename price with <code>AS cost</code>."), RUNS],
   "solution": L("-- Titles, genres and prices", "SELECT", "  title,", "  genre,", "  price AS cost", "FROM games;")},
 ]})

# ---------- Lesson 8 ----------
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
 "summary": "Check what you know about columns, AS, DISTINCT, LIMIT, calculations, joining text and comments, then make the shop's price list.",
 "steps": [
  {"type": "learn", "title": "Section 2 review",
   "html": "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer seven quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: the shop's price list.</li></ol><p>Look at the picture to remember how choosing columns works.</p>",
   "image": img("sql-choose-columns", ALT2["choose"]),
   "remember": REM2[8]},
  {"type": "quiz", "ask": "Which query shows only the genre and the price of every game?",
   "options": ["SELECT genre, price FROM games;", "SELECT genre price, FROM games;", "SELECT * genre, price FROM games;", "SELECT games FROM genre, price;"], "answer": 0,
   "explain": "Name the columns after SELECT, with a comma between them, and no comma after the last one."},
  {"type": "quiz", "ask": "What does price AS cost do?",
   "options": ["Shows the price column with the heading cost", "Changes the table's column name to cost", "Multiplies the price by cost", "Deletes the price column"], "answer": 0,
   "explain": "AS gives the column an alias, a new heading in the result. The table is not changed."},
  {"type": "quiz", "ask": "True or false? DISTINCT removes repeated rows from a result.",
   "options": ["True", "False"], "answer": 0,
   "explain": "SELECT DISTINCT genre shows each genre once, so the result has no repeats."},
  {"type": "quiz", "ask": "How many rows does SELECT * FROM games LIMIT 5; show?",
   "options": ["5", "40", "1", "6"], "answer": 0,
   "explain": "LIMIT 5 shows at most 5 rows, so the result has 5 rows out of the 40."},
  {"type": "quiz", "ask": "What does 7 / 2 give in SQL, when both are whole numbers?",
   "options": ["3", "3.5", "4", "2"], "answer": 0,
   "explain": "Dividing a whole number by a whole number gives a whole number, so the .5 is dropped. 7 / 2.0 gives 3.5."},
  {"type": "quiz", "ask": "Which symbol joins pieces of text?",
   "options": ["||", "+", "--", "*"], "answer": 0,
   "explain": "Two bars join text. + is for numbers, -- starts a comment and * means times."},
  {"type": "quiz", "ask": "How does a comment start in SQL?",
   "options": ["--", "||", "//", ";;"], "answer": 0,
   "explain": "A comment starts with two dashes and lasts to the end of the line. SQL ignores it."},
  {"type": "fill", "ask": "Complete the query so it shows each platform once.",
   "code": L("SELECT [[DISTINCT]] platform", "[[FROM]] games", "[[LIMIT]] 4;"),
   "extra": ["UNIQUE", "WHERE", "AS"],
   "explain": "DISTINCT goes after SELECT, FROM names the table, and LIMIT goes last."},
  {"type": "fill", "ask": "Complete the sentences about SQL.",
   "code": L("A new column name is an [[alias]].", "[[||]] joins pieces of text."),
   "extra": ["clause", "+"],
   "explain": "An alias is a new heading made with AS, and two bars join text."},
  {"type": "code", "title": "Project: The shop's price list", "project": True,
   "html": "<p>The shop wants a list of its genres and a price list for the window.</p><ul>"
           "<li><strong>Query 1:</strong> show each different <strong>genre</strong> once.</li>"
           "<li><strong>Query 2</strong> (make it last): show the first <strong>10</strong> games with three columns:<ul>"
           "<li><strong>game</strong>: the title, a space and the platform in brackets, like <code>Space Racer (PC)</code></li>"
           "<li><strong>price</strong>: the price as it is</li>"
           "<li><strong>price_for_two</strong>: the price times 2</li></ul></li>"
           "<li>Put a comment above each query, and end each one with a semicolon.</li></ul>"
           "<p>The Result box shows the result of the last query.</p>",
   "starter": L("-- 1: every genre", "-- 2: the price list"),
   "hint": "Query 1 is SELECT DISTINCT genre on one line and FROM games; on the next. For query 2 use title || ' (' || platform || ')' AS game, then price, then price * 2 AS price_for_two, FROM games and LIMIT 10;",
   "checks": [uses("DISTINCT", "Query 1 uses DISTINCT", "Show each genre once with <code>DISTINCT</code>."),
              uses("||", "Joins text with || (twice)", "Join the title and platform with <code>||</code>.", n=2),
              uses("*", "Uses * for price_for_two", "Work out the price times 2 with <code>*</code>."),
              uses("LIMIT", "Uses LIMIT", "Show only 10 games with <code>LIMIT 10</code>."),
              cols(["game", "price", "price_for_two"]),
              rows(10, "The last query shows 10 rows", "Show the first 10 games."),
              same("The last query is the price list for the first 10 games", "Check the three columns for the first 10 games.", order=True),
              RUNS],
   "solution": L("-- 1: every genre", "SELECT DISTINCT genre", "FROM games;", "-- 2: the price list",
                 "SELECT title || ' (' ||", "  platform || ')' AS game,", "  price,", "  price * 2 AS price_for_two", "FROM games", "LIMIT 10;")},
 ]})


def test():
    """Every starter fails and every solution passes, marked like js/sql-run.js but with Python's sqlite3 (a quick build check;
    the browser test does the same with the real page)."""

    def run(sql):
        db = sqlite3.connect(":memory:")
        sqlite3.connect(DB).backup(db)
        last, err = None, None
        try:
            for stmt in [s for s in re.split(r";\s*(?:--[^\n]*\n?)?", re.sub(r"--[^\n]*", "", sql)) if s.strip()]:
                cur = db.execute(stmt)
                if cur.description:
                    last = ([d[0] for d in cur.description], cur.fetchall())
        except Exception as e:   # noqa: BLE001
            err = str(e)
        return last, err

    def uses_count(sql, word):
        text = re.sub(r"--[^\n]*", "", sql)
        text = re.sub(r"'[^']*'", "''", text)
        pat = r"\s+".join(re.escape(p) for p in word.split())
        if word[0].isalpha():
            pat = r"\b" + pat + (r"\b" if word[-1].isalnum() or word[-1] == "_" else "")
        return len(re.findall(pat, text, re.I))

    def mark(checks, sql, sol):
        mine, merr = run(sql)
        goal, _ = run(sol)
        out = []
        for c in checks:
            if c["type"] == "uses":
                out.append(any(uses_count(sql, w) >= c.get("min", 1) for w in c.get("any", [c.get("word")])))
            elif c["type"] == "runs":
                out.append(merr is None)
            elif merr or not mine:
                out.append(False)
            elif c["type"] == "result_equals":
                key = (lambda r: r) if c.get("order") else (lambda r: sorted(r, key=repr))
                out.append(len(mine[0]) == len(goal[0]) and key([tuple(r) for r in mine[1]]) == key([tuple(r) for r in goal[1]]))
            elif c["type"] == "columns_are":
                have, need = [x.lower() for x in mine[0]], [x.lower() for x in c["columns"]]
                out.append(have == need if c.get("order", True) else sorted(have) == sorted(need))
            elif c["type"] == "row_count":
                out.append(len(mine[1]) == c["is"])
            else:
                out.append(True)
        return out

    bad = 0
    for les in lessons:
        for n, st in enumerate(les["steps"], 1):
            if st["type"] != "code":
                continue
            sol, start = "\n".join(st["solution"]), "\n".join(st["starter"])
            ms, mt = mark(st["checks"], sol, sol), mark(st["checks"], start, sol)
            if not all(ms) or all(mt):
                bad += 1
                print("FAIL", les["id"], n, st["title"], "solution", ms, "starter", mt)
    print("tasks checked:", sum(st["type"] == "code" for l in lessons for st in l["steps"]), "problems:", bad)
    return bad


if __name__ == "__main__":
    for les in lessons:   # keep code lines short (phone width); count key word markers against cards
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st.get("terms") and st["html"].count("<!--term-->") != len(st["terms"]):
                print("TERMS", les["id"], st.get("title"), st["html"].count("<!--term-->"), len(st["terms"]))
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    json.dump({"lessons": lessons}, open(SC / "section-2.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-2.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
