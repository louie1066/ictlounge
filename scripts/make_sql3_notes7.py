"""Builds content/sql-course-3/notes-7.json (SQL Advanced, Section 7 notes: Faster Queries). Run: python3 scripts/make_sql3_notes7.py
Same pattern as make_sql3_notes6.py. Cards, Remember boxes, diagrams and code come from make_sql3_section7.py.
Every example and solution is run here; every practice starter must give a different result from its solution."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section7 import (LARGE, VISITS, L, T7, ALT7, REM7, PLAN, CLEAR, IGAME, ITWO, IDATE, SOLD, SUBQ, JOINQ, CHECK, MONTHF, MONTHR, visits, semi, use, run)   # noqa: E402
from make_sql3_notes1 import concept_for, save_notes, MAX   # noqa: E402
from make_sql_notes4 import task   # noqa: E402

concept = concept_for(T7, ALT7, REM7)
CITY = L("SELECT city,", "  COUNT(*) AS total", "FROM customers", "GROUP BY city;")
BYPRICE = L("SELECT title, price", "FROM games", "ORDER BY price;")
LATEST = visits("visit_date", "WHERE game_id = 25", "ORDER BY visit_date DESC;")
YEARF = L("WHERE SUBSTR(visit_date,", "  1, 4) = '2025';")
YEARR = L("WHERE visit_date", "    >= '2025-01-01'", "  AND visit_date", "    < '2026-01-01';")
FEW = lambda q: [x.replace("<= 200", "<= 50") for x in q]   # noqa: E731
SPENT = L("SELECT c.customer_id,", "  (SELECT MIN(order_date)", "   FROM orders AS o", "   WHERE o.customer_id", "     = c.customer_id)", "    AS first_order", "FROM customers AS c", "WHERE c.customer_id <= 50", "ORDER BY c.customer_id;")
SPENTJ = L("SELECT c.customer_id,", "  MIN(o.order_date)", "    AS first_order", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "WHERE c.customer_id <= 50", "GROUP BY c.customer_id", "ORDER BY c.customer_id;")

concepts = [
 concept("reading-a-longer-plan", "Reading a longer plan",
  "<p>A query with a join, a group and a sort gives a <strong>plan</strong> with several lines. Each line is one job. The first table line is the table read first, which is the <strong>join order</strong>.</p>",
  ["Join order", "Temporary B-tree", "Automatic index"],
  ["Put EXPLAIN QUERY PLAN in front of the query, and run it.", "Read the detail column from the top.", "Find the table that is read first.", "Look for TEMP B-TREE and AUTOMATIC, which mean extra work."],
  ("sql3-long-plan", "plan"),
  ("The plan of a sales report", "<p>This report joins, groups and sorts, so its plan has four lines.</p>", L(*PLAN, *SOLD),
   ["SCAN i reads every order item.", "SEARCH g finds each game by its primary key.", "The two TEMP B-TREE lines group the rows and then sort them."]),
  [("SELECT title FROM games\nORDER BY price;\nEXPLAIN QUERY PLAN", "EXPLAIN QUERY PLAN must come before the query, not after it.", "EXPLAIN QUERY PLAN\nSELECT title FROM games\nORDER BY price;")], 1,
  [task("Easy", "Ask for a plan", "<p>Show the <strong>plan</strong> for this query.</p>", L(*BYPRICE), L(*PLAN, *BYPRICE), ["The plan has a SCAN line and a TEMP B-TREE line for ORDER BY."]),
   task("Medium", "No sort needed", "<p>This plan has a sorting step. The list does not need to be in order. Change the query so that the plan has <strong>one line</strong>.</p>", L(*PLAN, *BYPRICE), L(*PLAN, *BYPRICE[:-2], "FROM games;"), ["With no ORDER BY, there is nothing to sort."]),
   task("Challenge", "Group the cities", "<p>Show the plan for a query that counts the customers in each <strong>city</strong>.</p>", L("-- The plan for the cities"), L("-- The plan for the cities", *PLAN, *CITY), ["GROUP BY city needs a temporary B-tree."])], db=LARGE),
 concept("an-index-on-two-columns", "An index on two columns",
  "<p>A <strong>two-column index</strong> is sorted by its first column, and then by its second. The <strong>column order</strong> decides which searches it helps. If it holds every column the query needs, it is a <strong>covering index</strong>.</p>",
  ["Two-column index", "Column order", "Covering index"],
  ["Find the column that WHERE matches with =.", "Put that column first in the index.", "Put the column you sort by second.", "Read the plan to check that the sorting step has gone."],
  [("sql3-two-column", "two"), ("sql3-column-order", "order")],
  ("Newest visits to one game", "<p>The index finds game 25, and its dates are already in order.</p>", L(*CLEAR, *ITWO, *PLAN, *LATEST),
   ["CLEAR: the DROP INDEX lines remove old indexes.", "The index starts with game_id, the column matched with =.", "There is no TEMP B-TREE line."]),
  [("CREATE INDEX v\nON visits (\n  visit_date, game_id);", "The date is first, so a search for one game cannot jump to its rows.", "CREATE INDEX v\nON visits (\n  game_id, visit_date);")], 2,
  [task("Easy", "Remove the sort", "<p>Add a <strong>two-column</strong> index so that this plan has no sorting step.</p>", L(*CLEAR, *PLAN, *LATEST), L(*CLEAR, *ITWO, *PLAN, *LATEST), ["game_id is first, and visit_date is second."]),
   task("Medium", "Make it cover", "<p>Change the query so that the plan says <code>COVERING INDEX</code>.</p>", L(*CLEAR, *ITWO, *PLAN, *visits("*", "WHERE game_id = 50;")), L(*CLEAR, *ITWO, *PLAN, *visits("visit_date", "WHERE game_id = 50;")), ["visit_date is in the index, so the table is not opened."]),
   task("Challenge", "Swap the order", "<p>This search uses <strong>visit_date alone</strong>. Change the index so that the plan says <code>SEARCH</code>.</p>", L(*CLEAR, *ITWO, *PLAN, *visits("*", "WHERE visit_date", "  = '2026-11-01';")), L(*CLEAR, *IDATE, *PLAN, *visits("*", "WHERE visit_date", "  = '2026-11-01';")), ["An index must start with the column that the search uses."])], db=VISITS),
 concept("functions-that-stop-an-index", "Functions that stop an index",
  "<p>A <strong>function on a column</strong> changes each value before it is compared, so a normal index cannot help. A <strong>range search</strong> leaves the column on its own.</p>",
  ["Function on a column", "Range search"],
  ["Find any function around a column in WHERE.", "Write the first value you want, with >=.", "Write the first value you do not want, with <.", "Read the plan. It should say SEARCH."],
  ("sql3-function-stops", "function"),
  ("One month of visits", "<p>The range lets the database jump to 1 November.</p>", L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHR)),
   ["The column visit_date has no function around it.", "The plan says SEARCH, using visits_date."]),
  [("WHERE strftime('%Y-%m',\n  visit_date) = '2026-11';", "The function must be worked out for every row.", "WHERE visit_date\n    >= '2026-11-01'\n  AND visit_date\n    < '2026-12-01';")], 3,
  [task("Easy", "Free the date", "<p>Rewrite the WHERE part so that the plan says <code>SEARCH</code>.</p>", L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHF)), L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHR)), ["Use >= the first day and < the first day of the next month."]),
   task("Medium", "A whole year", "<p>This plan reads every row for <strong>2025</strong>. Fix it.</p>", L(*CLEAR, *IDATE, *PLAN, *visits("*", *YEARF)), L(*CLEAR, *IDATE, *PLAN, *visits("*", *YEARR)), ["SUBSTR is a function, so write two dates instead."]),
   task("Challenge", "Two filters", "<p>Show the plan for the visits to game <strong>25</strong> in November 2026. Change the index so that <strong>both</strong> filters are used.</p>", L(*CLEAR, *IGAME, *PLAN, *visits("*", "WHERE game_id = 25", "  AND visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-12-01';")), L(*CLEAR, *ITWO, *PLAN, *visits("*", "WHERE game_id = 25", "  AND visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-12-01';")), ["The plan shows game_id and visit_date in its brackets."])], db=VISITS),
 concept("rewrite-a-slow-query", "Rewriting a slow query",
  "<p>A <strong>correlated subquery</strong> uses a value from the outer row, so it can run once for every row. To <strong>rewrite</strong> it is to get the same answer another way, often with a LEFT JOIN and GROUP BY.</p>",
  ["Correlated subquery", "Rewrite", "Same-answer check"],
  ["Keep the old query, so you can compare.", "Join the two tables with LEFT JOIN.", "Group by the key of the outer table.", "Use EXCEPT to check that the answers match."],
  ("sql3-rewrite", "rewrite"),
  ("Check the rewrite", "<p>Old and new are two named steps. <code>EXCEPT</code> shows any old row that is missing from the new result.</p>", CHECK,
   ["No rows means that every old row is in the new result.", "Swap the two names to check the other way."]),
  [("FROM customers AS c\nINNER JOIN orders AS o", "Customers with no orders disappear.", "FROM customers AS c\nLEFT JOIN orders AS o")], 4,
  [task("Easy", "Fifty customers", "<p>This rewrite should show the first <strong>50</strong> customers. Change it.</p>", semi(JOINQ), semi(FEW(JOINQ)), ["Only the number in WHERE changes."]),
   task("Medium", "Keep everyone", "<p>Customers with no orders are missing. Fix the join.</p>", semi([x.replace("LEFT JOIN", "INNER JOIN") for x in JOINQ]), semi(JOINQ), ["LEFT JOIN keeps every customer and gives them 0."]),
   task("Challenge", "First order", "<p>Rewrite this query with <strong>LEFT JOIN</strong>, <strong>GROUP BY</strong> and <strong>MIN</strong>, and then add a column <code>orders</code> that counts them.</p>", SPENT, L(*SPENTJ[:2], "    AS first_order,", "  COUNT(o.order_id)", "    AS orders", *SPENTJ[3:]), ["One join gives both answers at once."])], db=LARGE),
 concept("section-7-quiz-and-project", "Fixing a slow report",
  "<p>A <strong>slow report</strong> is often slow because of how it is asked. Work in small steps, so that you know which change helped.</p>",
  ["Slow report"],
  ["Read the plan.", "Change one thing.", "Read the plan again.", "Check that the answer is still right."],
  ("sql3-fix-report", "fix"),
  ("A fixed report", "<p>A good index and a range give a plan with one short line.</p>", L(*CLEAR, *ITWO, *PLAN, *visits("visit_date", "WHERE game_id = 25", "  AND visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-12-01';")),
   ["The index matches the game first, then the dates.", "COVERING INDEX means the table is not opened."]),
  [("-- change three things\n-- then run once", "You cannot tell which change helped, or which one broke the answer.", "-- change one thing\n-- then read the plan")], 5,
  [task("Easy", "Plan first", "<p>Show the plan of this report.</p>", L(*CLEAR, *LATEST), L(*CLEAR, *PLAN, *LATEST), ["It reads every row and then sorts."]),
   task("Medium", "One change", "<p>Make <strong>one</strong> change, a new index, so that the plan says SEARCH.</p>", L(*CLEAR, *PLAN, *LATEST), L(*CLEAR, *IGAME, *PLAN, *LATEST), ["The search is fixed. The sort is still there."]),
   task("Challenge", "Finish the job", "<p>Now change the index so that the sorting step goes too.</p>", L(*CLEAR, *IGAME, *PLAN, *LATEST), L(*CLEAR, *ITWO, *PLAN, *LATEST), ["A second column keeps the dates in order."])], db=VISITS),
]

notes = {"title": "Section 7 notes: Faster Queries",
         "summary": "Step-by-step notes for Section 7: longer query plans, indexes on two columns, functions that stop an index, rewriting a slow query and fixing a slow report, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}


def check():
    bad = 0
    for c in concepts:
        use(c["db"])
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, first, serr, first_every = run(t["starter"])
            if err or serr or not (got and got[1]):
                bad += 1; print("SOLUTION", c["id"], t["title"], err, serr, got)
            elif first and first[1] == got[1]:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
            print(" ", t["title"], str(got and (len(got[1]), got[1][:3]))[:150])
        _, got, err, every = run(c["example"]["code"])
        print("example", c["id"], err or str([e[1][:4] for e in every])[:200])
        bad += bool(err)
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                bad += 1; print("LONG", c["id"], repr(line))
    return bad


if __name__ == "__main__":
    if check():
        sys.exit(1)
    save_notes(notes, 7)
