"""Builds content/access-course/notes-5.json (Access Basic, Section 5 notes). Run: python3 scripts/make_access_notes5.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables and queries; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section5 import CRIT, HIDE, NEW, OPEN, ORDER, REM, RUN, SAVE, SIGNS, T, q


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do=None, solution=None):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, **({"do": do, "solution": solution} if do else {})}


F = [["InstrumentID", "auto"], ["Instrument", "text"], ["Family", "text"], ["MonthPrice", "money"], ["Stock", "number"]]
R = [[1, "Violin", "Strings", 15, 6], [2, "Flute", "Wind", 12, 4], [3, "Guitar", "Strings", 10, 9], [4, "Drum kit", "Percussion", 30, 1], [5, "Trumpet", "Wind", 18, 3], [6, "Cello", "Strings", 25, 2], [7, "Keyboard", "Keys", 20, 5], [8, "Triangle", "Percussion", 2, 12]]


def hire(*queries, rows=R, lock=True, **kw):   # the Instruments table of a music school
    kw.setdefault("tools", [])
    return {"file": "music-school", "query": True, "tables": [table("Instruments", F, *rows, **({"lock": True} if lock else {}))], **({"queries": list(queries)} if queries else {}), "open": "", **kw}


def ask(name, *grid, **kw):
    return q(name, *grid, of="Instruments", **kw)


def grid(name, *g):   # a query that is open in Design View
    return hire(ask(name, *g, view="design"), open=name)


def seen(name, *g):   # a query with its result
    return hire(ask(name, *g), open=name)


def done(*queries, rows=R):
    return {"file": "music-school", "query": True, "tables": [table("Instruments", F, *rows)], "queries": list(queries)}


START = ["[Create a query in Design View]", "[Add table Instruments]"]
C = []
C.append({
    "id": "what-a-query-is", "lesson": "what-a-query-is", "title": "What a query is",
    "intro": "<p>A table holds all the data. A query shows only the part that answers your question.</p><p>Every query has three parts: a <strong>table</strong>, the <strong>fields</strong> that you want to see, and the <strong>records</strong> that you want.</p><p>These notes use the table of a music school that hires out instruments.</p>",
    "terms": terms("Query", "Query result"),
    "steps": ["Say your question in words.", "Decide which table has the data.", "Choose the fields that you want to see.", "Decide which records you want."],
    "access": OPEN, "images": [img("table-question-result"), img("three-parts-of-a-question")],
    "example": {"title": "Which instruments have strings?", "intro": "<p>This is the result of the query Strings. Click <strong>Design View</strong> to see the question, and <strong>Datasheet View</strong> to go back.</p>", "base": seen("Strings", "Instrument", ["Family", {"criteria": '"Strings"'}]),
                "explain": ["The table has 8 instruments. The result has 3.", "The query shows 2 of the 5 fields.", "The other instruments are still in the table."]},
    "mistakes": [{"wrong": "Thinking that a query deletes the other records", "why": "A query only shows data.", "right": "Open the table: everything is there"}, {"wrong": "Making a new table for every question", "why": "Then you have the same data in many places.", "right": "One table, and a query for each question"}],
    "practice": [
        task("Easy", "Find the three parts", "<p>\u201cWhat are the names and prices of the wind instruments?\u201d Which table, which fields and which records do you need?</p>", hire(open="Instruments"), "<p>Table: Instruments. Fields: Instrument and MonthPrice. Records: those with Wind in Family.</p>")],
    "remember": REM[1]})
C.append({
    "id": "choose-the-fields", "lesson": "choose-the-fields", "title": "Making a query and choosing the fields",
    "intro": "<p>You build a query in the <strong>design grid</strong>. Each column of the grid holds one field. When you run the query, you see the result.</p>",
    "terms": terms("Query Design", "Design grid", "Run"),
    "steps": ["Click <strong>Query Design</strong>.", "Choose the table and click <strong>Add Selected Tables</strong>.", "Double-click each field that you need, in the order that you want.", "Click <strong>Run</strong>.", "Click <strong>Design View</strong> if you want to change something."],
    "access": NEW, "images": [img("fields-go-in-the-grid"), img("run-shows-the-result")],
    "example": {"title": "A list for the front desk", "intro": "<p>This query has two fields. Click <strong>Run</strong>, then go back and add <strong>Stock</strong>.</p>", "access": RUN, "base": grid("Prices", "Instrument", "MonthPrice"),
                "explain": ["The result has the same fields as the grid, in the same order.", "There are no criteria, so you see all 8 records.", "Delete Columns takes a field out of the query, not out of the table."]},
    "mistakes": [{"wrong": "Adding every field", "why": "The result is as hard to read as the table.", "right": "Only the fields that answer the question"}, {"wrong": "Waiting for the result in Design View", "why": "The grid shows only the question.", "right": "Click Run"}],
    "practice": [
        task("Easy", "Two fields", "<p>Make a new query on Instruments that shows <strong>Instrument</strong> and <strong>Stock</strong>. Run it.</p>", hire(open="Instruments"), "<p>Click Query Design, add the table, and double-click the two fields. You see 8 records.</p>", [*START, "[Add field Instrument]", "[Add field Stock]", "[Run]"], done(ask("Query1", "Instrument", "Stock"))),
        task("Medium", "The wrong order", "<p>This query shows the price first and the name last. Put <strong>Instrument</strong> first.</p>", grid("Names first", "MonthPrice", "Instrument"), "<p>Click the small arrow over Instrument. It moves the column to the left. In Access, you drag the grey bar.</p>", ["[Move column Instrument to 1]", "[Run]"], done(ask("Names first", "Instrument", "MonthPrice")))],
    "remember": REM[2]})
C.append({
    "id": "find-an-exact-match", "lesson": "find-an-exact-match", "title": "Criteria for an exact match",
    "intro": "<p>Criteria are the rules for the records. You type them in the row <strong>Criteria</strong>, under the field that you want to test.</p><ul><li><strong>Text</strong> has quotation marks: \"Wind\"</li><li><strong>Numbers</strong> have none: 12</li></ul>",
    "terms": terms("Criteria", "Quotation marks"),
    "steps": ["Find the field that holds the value.", "Click the row <strong>Criteria</strong> in that column.", "Type the whole value. Access puts the quotation marks around text.", "Click <strong>Run</strong> and read the result: is it what you asked for?"],
    "access": CRIT, "images": [img("criteria-choose-the-records"), img("quotation-marks-for-text")],
    "example": {"title": "Only the wind instruments", "intro": "<p>Run this query. Then go back and change the criteria to <strong>Strings</strong>.</p>", "base": grid("By family", "Instrument", ["Family", {"criteria": '"Wind"'}]),
                "explain": ["With \"Wind\" you see Flute and Trumpet.", "With \"Strings\" you see Violin, Guitar and Cello.", "\"String\" finds nothing, because the value must match the whole field."]},
    "mistakes": [{"wrong": "\"Wind\" under Instrument", "why": "No instrument has the name Wind.", "right": "\"Wind\" under Family"}, {"wrong": "\"12\" under MonthPrice", "why": "Quotation marks are for text, and a price is a number.", "right": "12"}],
    "practice": [
        task("Easy", "Percussion", "<p>Change this query, so that it finds only the <strong>Percussion</strong> instruments.</p>", grid("Percussion", "Instrument", "Family"), "<p>Type Percussion in the Criteria row under Family. You see Drum kit and Triangle.</p>", ["Column Family: Criteria = Percussion", "[Run]"], done(ask("Percussion", "Instrument", ["Family", {"criteria": '"Percussion"'}]))),
        task("Medium", "Exactly $20", "<p>A parent has $20 a month. Make a new query with <strong>Instrument</strong> and <strong>MonthPrice</strong> that finds what costs exactly <strong>20</strong>.</p>", hire(open="Instruments"), "<p>Type 20 under MonthPrice, with no quotation marks and no $ sign. The answer is Keyboard.</p>", [*START, "[Add field Instrument]", "[Add field MonthPrice]", "Column MonthPrice: Criteria = 20", "[Run]"], done(ask("Query1", "Instrument", ["MonthPrice", {"criteria": "20"}])))],
    "remember": REM[3]})
C.append({
    "id": "compare-numbers", "lesson": "compare-numbers", "title": "Comparing numbers",
    "intro": "<p>With a <strong>comparison operator</strong> you ask for a range of values.</p><ul><li><strong>&gt;</strong> more than</li><li><strong>&gt;=</strong> this or more</li><li><strong>&lt;</strong> less than</li><li><strong>&lt;=</strong> this or less</li><li><strong>&lt;&gt;</strong> not equal to</li></ul>",
    "terms": terms("Comparison operator", "Not equal to (<>)"),
    "steps": ["Say the question in words: is it \u201cmore than\u201d or \u201cthis or more\u201d?", "Choose the sign.", "Type the sign and then the number, with the = at the end: &gt;= and &lt;=.", "Run the query, and look at the records with exactly that number. Should they be there?"],
    "access": SIGNS, "images": [img("four-comparison-signs"), img("not-equal-to")],
    "example": {"title": "Up to $15 a month", "intro": "<p>Run this query. Then change <strong>&lt;=15</strong> to <strong>&lt;15</strong> and run it again. Which instrument goes away?</p>", "base": grid("Up to 15", "Instrument", ["MonthPrice", {"criteria": "<=15"}]),
                "explain": ["&lt;=15 finds Violin, Flute, Guitar and Triangle.", "&lt;15 leaves out Violin, because it costs exactly 15.", "\u201cUp to 15\u201d includes 15, so &lt;=15 is right here."]},
    "mistakes": [{"wrong": "=>5", "why": "The signs are the wrong way round.", "right": ">=5"}, {"wrong": ">$20", "why": "Criteria for money have no money sign.", "right": ">20"}],
    "practice": [
        task("Easy", "More than 5 in stock", "<p>Change this query, so that it finds instruments with <strong>more than 5</strong> in stock.</p>", grid("Many", "Instrument", "Stock"), "<p>Type >5 under Stock. You see Violin, Guitar and Triangle. Keyboard has exactly 5, so it is not there.</p>".replace(">5", "&gt;5"), ["Column Stock: Criteria = >5", "[Run]"], done(ask("Many", "Instrument", ["Stock", {"criteria": ">5"}]))),
        task("Medium", "No strings", "<p>A pupil does not want an instrument with strings. Make a new query with <strong>Instrument</strong> and <strong>Family</strong> that finds everything <strong>but</strong> the family Strings.</p>", hire(open="Instruments"), "<p>Type &lt;&gt;Strings under Family. You see 5 instruments.</p>", [*START, "[Add field Instrument]", "[Add field Family]", "Column Family: Criteria = <>Strings", "[Run]"], done(ask("Query1", "Instrument", ["Family", {"criteria": '<>"Strings"'}])))],
    "remember": REM[4]})
C.append({
    "id": "sort-a-query-and-hide-a-field", "lesson": "sort-a-query-and-hide-a-field", "title": "Sorting a query and hiding a field",
    "intro": "<p>The row <strong>Sort</strong> puts the result in order. With two sorts, the field on the <strong>left</strong> is the main one.</p><p>The box <strong>Show</strong> decides if you see a field in the result. A hidden field still does its work.</p>",
    "terms": terms("Sort row", "Show box"),
    "steps": ["Put the main sort field on the left, and the second one to the right of it.", "Choose <strong>Ascending</strong> or <strong>Descending</strong> under each one.", "Take the tick out of <strong>Show</strong> under a field that you do not want to see.", "Run the query."],
    "access": ORDER, "images": [img("sort-from-the-left"), img("hide-a-field")],
    "example": {"title": "The wind instruments, cheapest first", "intro": "<p>Run this query. You do not see the field Family, but it chooses the records.</p>", "access": HIDE, "base": grid("Wind", "Instrument", ["MonthPrice", {"sort": "Ascending"}], ["Family", {"criteria": '"Wind"', "show": False}]),
                "explain": ["The result has Flute for $12 and Trumpet for $18.", "MonthPrice has an ascending sort, so the lowest price comes first.", "Family is hidden: there is no tick in Show."]},
    "mistakes": [{"wrong": "Deleting the column of a field that you do not want to see", "why": "Its criteria and its sort are gone too.", "right": "Take the tick out of Show"}, {"wrong": "The main sort field on the right", "why": "A query sorts from left to right.", "right": "Move it to the left"}],
    "practice": [
        task("Easy", "The dearest first", "<p>Change this query, so that the instrument with the <strong>highest</strong> price comes first.</p>", grid("Dearest first", "Instrument", "MonthPrice"), "<p>Choose Descending under MonthPrice. Drum kit is first.</p>", ["Column MonthPrice: Sort = Descending", "[Run]"], done(ask("Dearest first", "Instrument", ["MonthPrice", {"sort": "Descending"}]))),
        task("Medium", "By family, then by price", "<p>Make a new query with <strong>Family</strong>, <strong>MonthPrice</strong> and <strong>Instrument</strong>, in this order. Sort by Family (A to Z), and in each family by MonthPrice (lowest first).</p>", hire(open="Instruments"), "<p>Both sorts are Ascending. Family is on the left, so it is the main one. Keyboard is first, because Keys comes first in A to Z.</p>", [*START, "[Add field Family]", "[Add field MonthPrice]", "[Add field Instrument]", "Column Family: Sort = Ascending", "Column MonthPrice: Sort = Ascending", "[Run]"], done(ask("Query1", ["Family", {"sort": "Ascending"}], ["MonthPrice", {"sort": "Ascending"}], "Instrument")))],
    "remember": REM[5]})
C.append({
    "id": "save-and-run-again", "lesson": "save-and-run-again", "title": "Saving a query and running it again",
    "intro": "<p>A saved query keeps the <strong>question</strong>. The data stays in the table. So the same query can give a new answer tomorrow.</p>",
    "terms": terms("Saved query"),
    "steps": ["Click <strong>Save</strong>, or press <kbd>Ctrl</kbd> + <kbd>S</kbd>.", "Type a name that says what the query finds.", "Later, double-click the query in the Navigation Pane to run it.", "Is it open already? Close it and open it again."],
    "access": SAVE, "images": [img("a-query-keeps-the-question"), img("result-and-table-share-the-data")],
    "example": {"title": "Nearly gone", "intro": "<p>The query <strong>Nearly gone</strong> finds a stock of 3 or less. In the table, change the stock of <strong>Flute</strong> to <strong>3</strong>. Then open the query.</p>", "base": hire(ask("Nearly gone", "Instrument", ["Stock", {"criteria": "<=3"}]), lock=False, open="Instruments"),
                "explain": ["Before the change, the query finds 3 instruments.", "After the change, Flute is in the result too.", "If you change a stock in the result, the table changes as well."]},
    "mistakes": [{"wrong": "Keeping the name Query1", "why": "Nobody knows what it finds.", "right": "A name such as Nearly gone"}, {"wrong": "Thinking that the result is a copy", "why": "A change in the result goes to the table.", "right": "Type in a result only when you want to change the data"}],
    "practice": [
        task("Easy", "What does it show?", "<p>The saved query Wind shows 2 records today. Tomorrow, the school buys a clarinet and adds it to the table. How many records does the query show then?</p>", hire(ask("Wind", "Instrument", ["Family", {"criteria": '"Wind"'}]), open="Wind"), "<p>3. A clarinet is a wind instrument, and the query looks in the table each time that you run it.</p>"),
        task("Medium", "Save it", "<p>Make a new query with <strong>Instrument</strong> and <strong>MonthPrice</strong> for everything that costs <strong>less than $15</strong>. Save it with the name <strong>Under 15</strong>.</p>", hire(open="Instruments"), "<p>Type &lt;15 under MonthPrice, then click Save. You find the query in the Navigation Pane.</p>", [*START, "[Add field Instrument]", "[Add field MonthPrice]", "Column MonthPrice: Criteria = <15", "[Save Query1 as Under 15]"], done(ask("Under 15", "Instrument", ["MonthPrice", {"criteria": "<15"}])))],
    "remember": REM[6]})

(PC / "notes-5.json").write_text(json.dumps({
    "title": "Section 5 Notes: Your First Queries",
    "summary": "Detailed notes for Access Basic Section 5: what a query is, choosing fields, criteria, comparing numbers, sorting and hiding fields, and saving a query, with diagrams, databases to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
