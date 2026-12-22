"""Builds content/sql-course-2/notes-1.json (SQL Intermediate Section 1 notes; key word cards, alt text and Remember points come from
make_sql2_section1.py). Run: python3 scripts/make_sql2_notes1.py
Same pattern as make_sql_notes4.py: every query runs on the big data set (shop-large.db.gz, read only). The script runs each one
before writing the JSON: examples and solutions must run, starters marked "broken" must fail, and FACTS must be true."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section1 import T1, ALT1, REM1, SC2, MAX, L, big_db   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T1[n]["word"], "say": T1[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT1[key]}


concepts = [
 {"id": "why-group", "lesson": "why-group", "title": "Why group rows?",
  "intro": "<p><code>COUNT(*)</code> on its own gives one number for the whole table. Often you want a number for each genre, city or month. A <strong>group</strong> is a set of rows that share the same value. Grouping gives one <strong>summary row</strong> for each group, in a single query.</p>",
  "terms": terms("Group", "Summary row"),
  "steps": ["Read the question and look for the words \"for each\" or \"per\".",
            "The word that comes next is the column to group by: \"for each <strong>genre</strong>\".",
            "Decide what to work out for each group, such as how many rows it has.",
            "Expect one row in the result for each group."],
  "images": [im("sql2-why-group", "group")],
  "example": {"title": "games for each genre", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change genre to platform in both places.</p>",
              "code": L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre;"),
              "explain": ["7 genres, so 7 rows.", "The 7 numbers add up to all 1,000 games."]},
  "mistakes": [
    {"wrong": "One query for each genre", "why": "It works, but 7 genres need 7 queries, and a new genre is easy to forget.", "right": "One query with GROUP BY."},
    {"wrong": "The row Racing, 209 is a game", "why": "It is a summary row. It is about all 209 Racing games together.", "right": "It sums up the whole group."}],
  "remember": REM1[1],
  "practice": [
    task("Easy", "Customers in each city", "<p>Show each city and how many customers live there.</p>",
         L("-- Customers in each city"), L("SELECT city, COUNT(*)", "FROM customers", "GROUP BY city;"), ["9 rows: 8 cities, and one row for customers with no city."]),
    task("Medium", "Order lines by quantity", "<p>Each order line has a quantity. Show each quantity and how many order lines have it. Use the order_items table.</p>",
         L("-- Lines by quantity"), L("SELECT quantity, COUNT(*)", "FROM order_items", "GROUP BY quantity;"), ["3 rows, for 1, 2 and 3.", "Most lines are for 1 copy: 114,270 of them."]),
    task("Challenge", "Fix the last line", "<p>This query stops with an error. Fix it so it counts the games on each platform.</p>",
         L("SELECT platform, COUNT(*)", "FROM games", "GROUP platform;"), L("SELECT platform, COUNT(*)", "FROM games", "GROUP BY platform;"),
         ["GROUP BY is two words."], broken=True)]},

 {"id": "group-by-count", "lesson": "group-by-count", "title": "GROUP BY with COUNT",
  "intro": "<p><strong>GROUP BY</strong> puts rows with the same value together. COUNT is an <strong>aggregate function</strong>: it turns many rows into one answer. With GROUP BY it gives one answer for each group. Rows where the value is empty go into one group of their own, the <strong>NULL group</strong>.</p>",
  "terms": terms("GROUP BY", "Aggregate function", "NULL group"),
  "steps": ["Write <code>SELECT</code>, the column to group by, and <code>COUNT(*)</code>. Name the count with AS.",
            "Write <code>FROM</code> and the table, then <code>WHERE</code> if you need it.",
            "Write <code>GROUP BY</code> and the same column.",
            "Add <code>ORDER BY</code> and the name of the count, with DESC, to see the biggest group first."],
  "images": [im("sql2-group-by", "groupby")],
  "example": {"title": "cities, biggest first", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take out the WHERE line and run it again.</p>",
              "code": L("SELECT city,", "  COUNT(*) AS total", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city", "ORDER BY total DESC;"),
              "explain": ["Millbridge is first, with 2,510 customers.", "Without WHERE there is one more row: 279 customers with no city."]},
  "mistakes": [
    {"wrong": "SELECT genre, COUNT(*)\nFROM games;", "why": "There is no GROUP BY, so you get one row for the whole table, with one genre next to it.", "right": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre;"},
    {"wrong": "SELECT COUNT(*)\nFROM games\nGROUP BY genre;", "why": "It runs, but you cannot tell which count belongs to which genre.", "right": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre;"}],
  "remember": REM1[2],
  "practice": [
    task("Easy", "Platforms, biggest first", "<p>Show each platform and its number of games, with the biggest first.</p>",
         L("-- Platforms, biggest first"), L("SELECT platform,", "  COUNT(*) AS total", "FROM games", "GROUP BY platform", "ORDER BY total DESC;"), ["Console is first, with 277 games."]),
    task("Medium", "PC games in each genre", "<p>Show each genre and how many of its games are for PC.</p>",
         L("-- PC games in each genre"), L("SELECT genre, COUNT(*)", "FROM games", "WHERE platform = 'PC'", "GROUP BY genre;"), ["6 rows. Music has no PC games, so it does not appear.", "Racing has the most: 58."]),
    task("Challenge", "Move a line", "<p>This query stops with an error. Fix it so it counts the sold-out games in each genre.</p>",
         L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre", "WHERE stock = 0;"), L("SELECT genre, COUNT(*)", "FROM games", "WHERE stock = 0", "GROUP BY genre;"),
         ["WHERE goes before GROUP BY.", "6 genres have sold-out games."], broken=True)]},

 {"id": "group-totals", "lesson": "group-totals", "title": "Totals and averages for each group",
  "intro": "<p>SUM, AVG, MIN and MAX work with GROUP BY too. A <strong>group total</strong> is SUM for each group, and a <strong>group average</strong> is AVG for each group. In the SELECT line, use only the columns you grouped by, and aggregate functions.</p>",
  "terms": terms("Group total", "Group average"),
  "steps": ["Write the column to group by after SELECT.",
            "Add the functions you need, with commas between them.",
            "Use <code>ROUND(AVG(price), 2)</code> for a tidy average.",
            "Finish with FROM and GROUP BY. Check that no other plain column is in SELECT."],
  "images": [im("sql2-group-totals", "totals")],
  "example": {"title": "a report for each platform", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add <code>MAX(price)</code>.</p>",
              "code": L("SELECT platform,", "  COUNT(*) AS games,", "  SUM(stock) AS copies,", "  ROUND(AVG(price), 2)", "    AS average", "FROM games", "GROUP BY platform;"),
              "explain": ["4 rows, with three answers for each platform.", "PC has the highest average price: 27.39."]},
  "mistakes": [
    {"wrong": "SELECT genre, title,\n  COUNT(*)\nFROM games\nGROUP BY genre;", "why": "title is not grouped, so SQLite shows the title of just one game in each group. Many other databases stop with an error.", "right": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre;"},
    {"wrong": "SELECT platform, SUM(stock)\nFROM games\nGROUP BY genre;", "why": "The groups are genres, but the names shown are platforms. The two columns should match.", "right": "SELECT platform, SUM(stock)\nFROM games\nGROUP BY platform;"}],
  "remember": REM1[3],
  "practice": [
    task("Easy", "Copies in each genre", "<p>Show each genre and its total stock.</p>",
         L("-- Copies in each genre"), L("SELECT genre, SUM(stock)", "FROM games", "GROUP BY genre;"), ["7 rows.", "Racing has the most copies: 6,154."]),
    task("Medium", "Puzzle stock by platform", "<p>Show each platform and the total stock of its Puzzle games.</p>",
         L("-- Puzzle stock by platform"), L("SELECT platform, SUM(stock)", "FROM games", "WHERE genre = 'Puzzle'", "GROUP BY platform;"), ["WHERE keeps the Puzzle games first.", "Handheld has the most: 1,314 copies."]),
    task("Challenge", "Close the brackets", "<p>This query stops with an error. Fix it so it shows the average price in each genre.</p>",
         L("SELECT genre,", "  ROUND(AVG(price, 2)", "FROM games", "GROUP BY genre;"), L("SELECT genre,", "  ROUND(AVG(price), 2)", "FROM games", "GROUP BY genre;"),
         ["AVG needs its own closing bracket.", "Then ROUND gets the 2."], broken=True)]},

 {"id": "groups-inside-groups", "lesson": "groups-inside-groups", "title": "Groups inside groups, and months",
  "intro": "<p>Put two columns after GROUP BY to make a group for each pair. A smaller group inside a group is a <strong>subgroup</strong>. To <strong>group by month</strong>, use <code>strftime('%Y-%m', order_date)</code>, give it a name with AS, and group by that name. Look out for a <strong>part year</strong>: its totals are low because months are missing.</p>",
  "terms": terms("Subgroup", "Group by month", "Part year"),
  "steps": ["For pairs, write both columns after SELECT and again after GROUP BY, with a comma between.",
            "For months, use <code>'%Y-%m'</code> in strftime. For years, use <code>'%Y'</code>.",
            "Name the new column with AS, such as <code>AS month</code>, and write <code>GROUP BY month</code>.",
            "Before you compare years, check the last date with <code>MAX(order_date)</code>."],
  "images": [im("sql2-subgroups", "subgroups"), im("sql2-months", "months")],
  "example": {"title": "orders in each month", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change <code>'%Y-%m'</code> to <code>'%Y'</code>.</p>",
              "code": L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*) AS total", "FROM orders", "GROUP BY month;"),
              "explain": ["47 months, from 2023-01 to 2026-11.", "December 2026 is missing, so 2026 is a part year."]},
  "mistakes": [
    {"wrong": "strftime('%m', order_date)", "why": "This keeps only the month number, so every January is mixed into one group.", "right": "strftime('%Y-%m', order_date)"},
    {"wrong": "2026 had fewer orders", "why": "The 2026 orders stop on 30 November. One month is missing, so the comparison is not fair.", "right": "2026 is a part year."}],
  "remember": REM1[4],
  "practice": [
    task("Easy", "Customers by year", "<p>Show each year and how many customers joined in it.</p>",
         L("-- Joined in each year"), L("SELECT", "  strftime('%Y',", "    joined) AS year,", "  COUNT(*)", "FROM customers", "GROUP BY year;"), ["8 rows, from 2019 to 2026."]),
    task("Medium", "Months of 2026", "<p>Show each month of 2026 and its number of orders.</p>",
         L("-- Months of 2026"), L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*)", "FROM orders", "WHERE order_date >=", "  '2026-01-01'", "GROUP BY month;"), ["11 rows: there is no December.", "January is the busiest, with 2,192 orders."]),
    task("Challenge", "Join the columns", "<p>This query stops with an error. Fix it so it counts the games for each platform and genre.</p>",
         L("SELECT platform, genre,", "  COUNT(*)", "FROM games", "GROUP BY platform genre;"), L("SELECT platform, genre,", "  COUNT(*)", "FROM games", "GROUP BY platform, genre;"),
         ["Two columns need a comma between them.", "25 rows."], broken=True)]},

 {"id": "having", "lesson": "having", "title": "HAVING: choosing groups",
  "intro": "<p><strong>HAVING</strong> keeps only the groups that pass a test. This is a <strong>group filter</strong>: a test on a whole group, such as how many rows it has. WHERE is different. It tests each row, before the groups are made. The lines of a query must be in the right <strong>clause order</strong>.</p>",
  "terms": terms("HAVING", "Group filter", "Clause order"),
  "steps": ["Ask what the test is about. One row: use WHERE. A whole group: use HAVING.",
            "Write WHERE before GROUP BY, if you need it.",
            "Write HAVING after GROUP BY, with the function in the test: <code>HAVING COUNT(*) > 100</code>.".replace(" > ", " &gt; "),
            "Put ORDER BY and LIMIT last."],
  "images": [im("sql2-where-having", "having"), im("sql2-clause-order", "order")],
  "example": {"title": "WHERE and HAVING together", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take out the HAVING line.</p>",
              "code": L("SELECT genre, COUNT(*)", "FROM games", "WHERE price < 10", "GROUP BY genre", "HAVING COUNT(*) >= 50;"),
              "explain": ["WHERE keeps the 244 games under 10.", "HAVING keeps the 2 genres with at least 50 of them."]},
  "mistakes": [
    {"wrong": "SELECT genre, COUNT(*)\nFROM games\nWHERE COUNT(*) > 100\nGROUP BY genre;", "why": "WHERE works before the groups are made, so it cannot use COUNT. This is an error.", "right": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre\nHAVING COUNT(*) > 100;"},
    {"wrong": "SELECT genre, COUNT(*)\nFROM games\nHAVING COUNT(*) > 100;", "why": "With no GROUP BY, the whole table is one group. You get one row, 1000, with one genre next to it.", "right": "SELECT genre, COUNT(*)\nFROM games\nGROUP BY genre\nHAVING COUNT(*) > 100;"}],
  "remember": REM1[5],
  "practice": [
    task("Easy", "Genres with over 200 games", "<p>Show the genres that have more than 200 games, with their counts.</p>",
         L("-- Over 200 games"), L("SELECT genre, COUNT(*)", "FROM games", "GROUP BY genre", "HAVING COUNT(*) > 200;"), ["3 genres: Adventure, Racing and Strategy."]),
    task("Medium", "Dearer genres", "<p>Show the genres with an average price above 26. Show the genre and the average, to 2 decimal places.</p>",
         L("-- Average above 26"), L("SELECT genre,", "  ROUND(AVG(price), 2)", "FROM games", "GROUP BY genre", "HAVING AVG(price) > 26;"), ["4 genres.", "Music is one of them, but it has only one game."]),
    task("Challenge", "Swap two lines", "<p>This query stops with an error. Fix it so it shows the platforms with more than 250 games.</p>",
         L("SELECT platform, COUNT(*)", "FROM games", "HAVING COUNT(*) > 250", "GROUP BY platform;"), L("SELECT platform, COUNT(*)", "FROM games", "GROUP BY platform", "HAVING COUNT(*) > 250;"),
         ["HAVING goes after GROUP BY.", "2 platforms: Console and Handheld."], broken=True)]},
]

notes = {"title": "Section 1 notes: Grouping",
         "summary": "Step-by-step notes for Section 1: why to group rows, GROUP BY with COUNT, totals and averages for each group, grouping by two columns and by month, and HAVING, with diagrams, examples, common mistakes and practice tasks on the big data set.",
         "concepts": concepts}

FACTS = [("SELECT COUNT(*) FROM customers WHERE city = 'Millbridge'", 2510), ("SELECT SUM(stock) FROM games WHERE genre = 'Puzzle' AND platform = 'Handheld'", 1314),
         ("SELECT COUNT(*) FROM (SELECT 1 FROM customers GROUP BY strftime('%Y', joined))", 8),
         ("SELECT MAX(n) FROM (SELECT COUNT(*) n FROM orders WHERE order_date >= '2026-01-01' GROUP BY strftime('%m', order_date))", 2192),
         ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY genre HAVING AVG(price) > 26)", 4),
         ("SELECT COUNT(*) FROM (SELECT 1 FROM games GROUP BY platform HAVING COUNT(*) > 250)", 2),
         ("SELECT COUNT(*) FROM games WHERE platform = 'PC' AND genre = 'Music'", 0), ("SELECT COUNT(*) FROM games HAVING COUNT(*) > 100", 1000)]
DB = big_db()


def runs(lines):
    """True if the code runs in SQLite on the big data set"""
    try:
        DB.execute("\n".join(lines)).fetchall()
        return True
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        for t in c["practice"]:
            if not runs(t["solution"]):
                bad += 1; print("SOLUTION FAILS", c["id"], t["title"])
            if t.pop("_broken", False) and runs(t["starter"]):
                bad += 1; print("BROKEN STARTER RUNS", c["id"], t["title"])
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    for q, n in FACTS:
        got = DB.execute(q).fetchone()[0]
        if got != n:
            bad += 1; print("FACT", q, "is", got, "not", n)
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-1.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-1.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
