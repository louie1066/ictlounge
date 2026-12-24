"""Builds content/access-course/section-5.json (Access Basic, Section 5 Your First Queries). Run: python3 scripts/make_access_section5.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes5.py. Practice files: scripts/make_access_practice.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Queries).
Checked on 24 Dec 2026 against Microsoft support: Introduction to queries (Create > Query Design, double-click the table and the fields, Run on the Query Design tab, the Show
row, Ctrl + S asks for a name), Examples of query criteria (text in quotation marks, < <= > >=), Guide to expression syntax (<> means not equal), Save a sort order with a
table, query, form, or report (the Sort row; with more fields, the first one in the grid sorts first), Edit data in a query (a change is saved in the table).
Not sure (claude/access-course-checks-for-mark.md): that Access adds the quotation marks by itself, and if a record that does not match any more stays until the query runs again."""
import json

from make_access_section1 import PC, base, chk, img, table

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Query": "A question you ask the database, such as \u201cWhich animals are dogs?\u201d",
    "Query result": "The records and fields that answer the question.",
    "Query Design": "The button on the Create tab that starts a new query.",
    "Design grid": "The rows and columns where you build a query. Each column holds one field.",
    "Run": "To ask the question and see the result.",
    "Criteria": "The rules a record must pass to be in the result.",
    "Quotation marks": "The marks \" \" around text in criteria, such as \"Dog\". Numbers do not need them.",
    "Comparison operator": "A sign that compares two values, such as &gt; (more than) or &lt; (less than).",
    "Not equal to (<>)": "A sign that finds every value except the one you type.",
    "Sort row": "The row of the design grid where you choose Ascending or Descending.",
    "Show box": "A tick box in the design grid. Clear the tick to hide the field in the result.",
    "Saved query": "A query kept in the Navigation Pane. It keeps the question, not the answer.",
}
REM = {
    1: ["A table holds the data.", "A query asks the data a question."],
    2: ["Add only the fields you need.", "Click Run to see the result."],
    3: ["Type the criteria under the field you want to test.", "The value must match the whole field."],
    4: ["&gt; and &lt; leave out the number you type.", "&gt;= and &lt;= include it."],
    5: ["A query sorts by the field on the left first.", "A hidden field can still have criteria or a sort."],
    6: ["Run a saved query again to get an answer from the data as it is now.", "If you change data in the result, you change the table too."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
OPEN = {"mouse": "double-click a query in the Navigation Pane to see its result.", "path": "Home > View > Design View", "note": "The same button takes you back: <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Datasheet View</strong>."}
NEW = {"path": "Create > Query Design", "mouse": "double-click the table in the list of tables, then double-click each field that you need.", "note": "You can also drag a field to the grid. The <strong>Query Wizard</strong>, beside Query Design, makes a query with a few questions, but it has no step for criteria."}
RUN = {"path": "Query Design > Run", "mouse": "to take a field out, click the thin grey bar over its column and press <kbd>Delete</kbd>.", "note": "Go back to the grid with <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Design View</strong>."}
CRIT = {"mouse": "click the <strong>Criteria</strong> row under the field and type the value.", "note": "You can type Dog with no quotation marks. When you leave the box, Access adds them for you. The row <strong>or</strong> is for a second value. You learn that in Section 6."}
SIGNS = {"mouse": "type the sign and the number in the <strong>Criteria</strong> row, with no space, such as <strong>&gt;=5</strong>.", "note": "For money, type only the number. Leave out the money sign."}
ORDER = {"mouse": "click the <strong>Sort</strong> row under a field and choose <strong>Ascending</strong> or <strong>Descending</strong>.", "note": "To move a field, click the thin grey bar over its column. Then drag the bar to the left or to the right. On this page, use the small arrows on the bar."}
HIDE = {"mouse": "click the box in the <strong>Show</strong> row to take the tick away.", "note": "When you save and close a query, Access may move a hidden field to the right side of the grid. The result stays the same."}
SAVE = {"path": "File > Save", "win": "Ctrl + S", "note": "Access asks for a name the first time. A table and a query cannot have the same name."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Fee", "money"]]
A = [[1, "Biscuit", "Dog", 4, 90], [2, "Misty", "Cat", 2, 60], [3, "Pepper", "Rabbit", 1, 25], [4, "Rolo", "Dog", 7, 70], [5, "Clover", "Rabbit", 3, 25], [6, "Smudge", "Cat", 9, 40], [7, "Hazel", "Guinea pig", 1, 20], [8, "Bruno", "Dog", 5, 90]]


def q(name, *grid, of="Animals", **kw):   # a query: its fields, each a name or [name, {"criteria", "sort", "show"}]
    return {"name": name, "of": of, "grid": [[c] if isinstance(c, str) else list(c) for c in grid], **kw}


def rescue(*queries, rows=A, lock=True, **kw):
    kw.setdefault("tools", [])
    return base(table("Animals", AF, *rows, **({"lock": True} if lock else {})), query=True, **({"queries": list(queries)} if queries else {}), **{"open": "", **kw})


def grid_of(name, *grid):   # a query that is open in Design View
    return rescue(q(name, *grid, view="design"), open=name)


def shows(*fields, **kw):
    words = " and ".join([", ".join(fields[:-1]), fields[-1]]) if len(fields) > 1 else fields[0]
    return chk("query_fields", f"The result shows {words}", f"The result should show {words}, and no other field. Now it shows: {{got}}.", is_=list(fields), **kw)


def finds(label, where, also=(), **kw):
    return chk("query_records", label, "These are not the right records yet. Now the result has {got}.", where=where, **({"also": [list(r) for r in also]} if also else {}), **kw)


RAN = chk("query_view", "You ran the query and see the result", "The query is still {got}. Click Run to see the result.", is_="result")


def saved(name):
    return chk("query_saved", f"The query is saved with the name {name}", f"There should be a saved query with the name {name}. Now it is: {{got}}.", name=name)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "what-a-query-is", "title": "What a Query Is",
        "summary": "Ask your data a question, and see only the records and fields that answer it.",
        "steps": [
            {"type": "learn", "title": "Ask the data a question",
             "html": "<p>The table Animals holds everything about every animal. But most of the time you want to know only one thing. Which animals are dogs? Which ones cost less than $50?</p><!--term--><!--term-->"
                     "<p>Try it: open the query <strong>Dogs</strong>, under Queries in the Navigation Pane. Then open <strong>Young animals</strong>.</p>",
             "terms": [term("Query"), term("Query result")], "image": img("table-question-result"),
             "base": rescue(q("Dogs", "AnimalName", ["Species", {"criteria": '"Dog"'}]), q("Young animals", "AnimalName", "Species", ["Age", {"criteria": "<=2"}]), open="Animals"),
             "after": "<p>The two queries use the same table, but they ask different questions. So you get different results.</p>"},
            {"type": "quiz", "ask": "Which one is a good question for a query?", "options": ["Which animals are younger than 3?", "How do I print a table?", "What colour is the ribbon?", "Where is the Save button?"], "answer": 0,
             "explain": "A query asks about the data in your tables. Age is a field, so the query can find the answer.", "pos": 2},
            {"type": "learn", "title": "Three parts of every question",
             "html": "<p>Before you build a query, ask yourself three things:</p><ul><li><strong>Which table</strong> has the data?</li><li><strong>Which fields</strong> do I want to see?</li><li><strong>Which records</strong> do I want?</li></ul>"
                     "<p>Here is the result of the query Dogs. Try it: click <strong>Design View</strong> to see how the query is made. Can you find the three parts? Click <strong>Datasheet View</strong> to go back.</p>",
             "image": img("three-parts-of-a-question"), "base": rescue(q("Dogs", "AnimalName", ["Species", {"criteria": '"Dog"'}], "Age"), open="Dogs"),
             "after": "<p>A query has two views, like a table. <strong>Datasheet View</strong> shows the result. <strong>Design View</strong> shows the question.</p>",
             "access": OPEN, "cheat": [{"code": "Query", "say": "Asks the data in a table a question"}, {"code": "Design View", "say": "Shows how the query is made"}, {"code": "Datasheet View", "say": "Shows the result"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "A query asks this table for all the rabbits. It shows only the field AnimalName. What do you see?", "base": base(table("Animals", AF[:4], *[r[:4] for r in A[:6]])), "options": ["Pepper and Clover", "Pepper, Clover and their ages", "The word Rabbit two times", "All six names"], "answer": 0,
             "explain": "Two records are rabbits, and the query shows only their names.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about queries.", "code": ["A [[table]] holds the data.", "A [[query]] asks a question.", "The [[result]] has the records", "that answer it."], "extra": ["ribbon", "filter"],
             "explain": "The query does not hold any data of its own. The data stays in the table."},
            {"type": "code", "title": "Find the mistake: the wrong question",
             "html": "<p>A family can pay up to $40 for a pet. A volunteer opened the query <strong>Dogs</strong>, but that is a different question.</p><p>Open the query that answers this one: which animals have a fee of $40 or less?</p>",
             "base": rescue(q("Cats", "AnimalName", ["Species", {"criteria": '"Cat"'}]), q("Dogs", "AnimalName", ["Species", {"criteria": '"Dog"'}]), q("Low fees", "AnimalName", "Species", ["Fee", {"criteria": "<=40"}]), open="Dogs"),
             "hint": "Look at the names under Queries. Which one is about money?",
             "checks": [chk("open", "The query about the fees is open", "The query that you see now is: {got}. Open the one that is about the fee.", name="Low fees")], "solution": ["[Open Low fees]"]},
            {"type": "code", "title": "Your turn: from the question to the result",
             "html": "<p>Somebody left the query <strong>Cats</strong> open in Design View. The question is there, but you cannot see the answer.</p><p>Go to the <strong>result</strong>. Which cats live at Willow Lane?</p>",
             "base": rescue(q("Cats", "AnimalName", ["Species", {"criteria": '"Cat"'}], "Age", view="design"), open="Cats"), "hint": "The first button on the ribbon changes the view.",
             "checks": [chk("query_view", "You see the result of the query Cats", "The query is still {got}. Change the view to see the result.", name="Cats", is_="result")], "solution": ["[Go to Datasheet View]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "choose-the-fields", "title": "Choose the Fields",
        "summary": "Make your first query: choose a table, add the fields you need, and run it.",
        "steps": [
            {"type": "learn", "title": "Start a new query",
             "html": "<p>Now you make a query of your own. It shows only the names and the ages.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Query Design</strong>.</li><li>Choose the table <strong>Animals</strong> and click <strong>Add Selected Tables</strong>.</li><li>Double-click <strong>AnimalName</strong> in the list of fields. It goes into the grid.</li><li>Double-click <strong>Age</strong>.</li></ol><p>On a phone, tap a field once.</p>",
             "terms": [term("Query Design"), term("Design grid")], "image": img("fields-go-in-the-grid"), "base": rescue(),
             "after": "<p>There is a second way: open the list in the row <strong>Field</strong> of an empty column and choose a field there.</p>", "access": NEW},
            {"type": "quiz", "ask": "What does one column of the design grid hold?", "options": ["One field", "One record", "One table", "One answer"], "answer": 0,
             "explain": "In the grid, each column is for one field of the table.", "pos": 3},
            {"type": "learn", "title": "Run the query",
             "html": "<p>The grid holds only the question. To see the answer, you run the query.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Run</strong>.</li><li>Click <strong>Design View</strong> to go back to the grid.</li><li>Add the field <strong>Species</strong>, and run the query again.</li></ol>",
             "terms": [term("Run")], "image": img("run-shows-the-result"), "base": grid_of("Names and ages", "AnimalName", "Age"),
             "after": "<p>The columns in the result have the same order as in the grid.</p><p>A field in the wrong place? Click its column and then <strong>Delete Columns</strong>. The field leaves the query, but it stays in the table.</p>",
             "access": RUN, "cheat": [{"code": "Query Design", "say": "Starts a new query"}, {"code": "Double-click a field", "say": "Puts it in the grid"}, {"code": "Run", "say": "Shows the result"}, {"code": "Delete Columns", "say": "Takes a field out of the query"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. How big is the result?", "base": rescue(q("Fees", "AnimalName", "Fee"), rows=A[:5]), "options": ["5 records with 2 fields", "2 records with 5 fields", "5 records with 5 fields", "1 record with 2 fields"], "answer": 0,
             "explain": "There are two fields in the grid. The query has no other rules, so you see all 5 records.", "pos": 1},
            {"type": "fill", "ask": "Put the steps in the right words.", "code": ["1. Click Query [[Design]].", "2. Add a [[table]].", "3. Double-click the [[fields]].", "4. Click [[Run]]."], "extra": ["records", "Undo"],
             "explain": "Table first, then the fields, then Run."},
            {"type": "code", "title": "Find the mistake: numbers, but no names",
             "html": "<p>A volunteer wants a list of <strong>names</strong> and <strong>ages</strong>. This query shows the AnimalID and the age, so nobody knows which animal it is.</p><ul><li>Take <strong>AnimalID</strong> out of the grid.</li><li>Put <strong>AnimalName</strong> in.</li><li>Run the query.</li></ul>",
             "base": grid_of("Ages", "AnimalID", "Age"), "hint": "Click a box in the column AnimalID, then Delete Columns. Or open the list in the row Field and choose AnimalName there.",
             "checks": [shows("AnimalName", "Age"), RAN], "solution": ["[Delete column AnimalID]", "[Add field AnimalName]", "[Run]"]},
            {"type": "code", "title": "Your turn: a price list",
             "html": "<p>The centre wants a list for the front door. Make a <strong>new query</strong> on the table Animals. It shows these fields, in this order:</p><ol><li><strong>AnimalName</strong></li><li><strong>Species</strong></li><li><strong>Fee</strong></li></ol><p>Then run it.</p>",
             "base": rescue(open="Animals"), "hint": "Start with the button Query Design. Double-click the fields in the right order.",
             "checks": [chk("query_fields", "The result shows AnimalName, Species and Fee, in this order", "The result should show AnimalName, Species and Fee, in this order. Now it shows: {got}.", is_=["AnimalName", "Species", "Fee"], order=True), RAN],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Add field Species]", "[Add field Fee]", "[Run]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "find-an-exact-match", "title": "Criteria: Find an Exact Match",
        "summary": "Choose which records you get: only the dogs, or only the animals that are 1 year old.",
        "steps": [
            {"type": "learn", "title": "A rule for the records",
             "html": "<p>So far, your queries showed all the records. Now you choose. The row <strong>Criteria</strong> in the grid is the place for your rule.</p><!--term--><p>Try it:</p><ol><li>Click the row <strong>Criteria</strong> in the column <strong>Species</strong>.</li><li>Type <strong>Dog</strong> and press <kbd>Enter</kbd>.</li><li>Click <strong>Run</strong>.</li></ol>",
             "terms": [term("Criteria")], "image": img("criteria-choose-the-records"), "base": grid_of("Animals by species", "AnimalName", "Species", "Age"),
             "after": "<p>You see three dogs. The other animals are still in the table. They are only not in this result.</p>"},
            {"type": "quiz", "ask": "You want only the cats. Where do you type Cat?", "options": ["In the Criteria row, under Species", "In the Criteria row, under AnimalName", "In the Sort row, under Species", "In the Field row"], "answer": 0,
             "explain": "The word Cat is in the field Species, so the rule goes under Species.", "pos": 0},
            {"type": "learn", "title": "Text and numbers",
             "html": "<p>Look at the grid: <strong>\"Dog\"</strong> has quotation marks, because it is text.</p><!--term--><p>Try it:</p><ol><li>Take <strong>\"Dog\"</strong> away and type <strong>1</strong> under <strong>Age</strong>. Run the query. Who is 1 year old?</li><li>Go back. Take the 1 away, and type <strong>pig</strong> under <strong>Species</strong>. Run it again. Is there a guinea pig?</li></ol>",
             "terms": [term("Quotation marks")], "image": img("quotation-marks-for-text"), "base": grid_of("Dogs", "AnimalName", ["Species", {"criteria": '"Dog"'}], "Age"),
             "after": "<p>The word pig finds nothing, because the field says <strong>Guinea pig</strong>. Type <strong>guinea pig</strong>, and you find Hazel. Capital letters do not matter.</p>",
             "access": CRIT, "cheat": [{"code": '"Dog"', "say": "Text criteria: the whole field must be Dog"}, {"code": "1", "say": "Number criteria: digits only"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": rescue(q("My query", "AnimalName", ["Species", {"criteria": '"Cat"'}]), rows=A[:6]), "options": ["Misty and Smudge", "Only Misty", "Biscuit and Rolo", "All six names"], "answer": 0,
             "explain": "The rule is about Species. Two records have Cat there: Misty and Smudge.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about criteria.", "code": ["Text needs [[quotation]] marks.", "A [[number]] does not.", "The value must match the", "[[whole]] field."], "extra": ["question", "first"],
             "explain": "\u201cpig\u201d is only a part of Guinea pig, so it does not match."},
            {"type": "code", "title": "Find the mistake: no rabbits?",
             "html": "<p>A volunteer wants to see the <strong>rabbits</strong>, but her query finds nothing. There are rabbits in the table! Look at the grid. Where is the word Rabbit?</p><p>Mend the query and run it.</p>",
             "base": grid_of("Rabbits", ["AnimalName", {"criteria": '"Rabbit"'}], "Species", "Age"), "hint": "No animal has the name Rabbit. Take the word away there, and type it under the field that holds the kind of animal.",
             "checks": [finds("The result has all the rabbits, and only rabbits", {"Species": "Rabbit"}, [[9, "Dot", "Rabbit", 2, 25], [10, "Rabbit", "Dog", 1, 90]]), RAN], "solution": ["Column AnimalName: Criteria = (empty)", "Column Species: Criteria = Rabbit", "[Run]"]},
            {"type": "code", "title": "Your turn: the guinea pigs",
             "html": "<p>A family loves guinea pigs. Make a <strong>new query</strong> on Animals:</p><ul><li>fields: <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong></li><li>only the <strong>guinea pigs</strong></li></ul><p>Then run it.</p>",
             "base": rescue(open="Animals"), "hint": "The value must match the whole field, so type both words: Guinea pig.",
             "checks": [shows("AnimalName", "Species", "Age"), finds("The result has the guinea pigs, and no other animals", {"Species": "Guinea pig"}, [[9, "Nibbles", "Guinea pig", 2, 20]]), RAN],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Add field Species]", "[Add field Age]", "Column Species: Criteria = Guinea pig", "[Run]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "compare-numbers", "title": "Compare Numbers",
        "summary": "Ask for more than, less than, or anything but one value.",
        "steps": [
            {"type": "learn", "title": "More than, less than",
             "html": "<p>Which animals are older than 5? You cannot type every age. You use a sign.</p><!--term--><ul><li><strong>&gt;5</strong> means more than 5</li><li><strong>&gt;=5</strong> means 5 or more</li><li><strong>&lt;5</strong> means less than 5</li><li><strong>&lt;=5</strong> means 5 or less</li></ul>"
                     "<p>Try it: type <strong>&gt;5</strong> under Age and run the query. Then try <strong>&gt;=5</strong>. Which animal is new in the result?</p>",
             "terms": [term("Comparison operator")], "image": img("four-comparison-signs"), "base": grid_of("Older animals", "AnimalName", "Age"),
             "after": "<p>Bruno is 5. With &gt;5 he is not in the result. With &gt;=5 he is.</p>"},
            {"type": "quiz", "ask": "You want every animal that is 3 years old or older. What do you type under Age?", "options": [">=3", ">3", "<=3", "<3"], "answer": 0,
             "explain": "3 years old counts too, so you need the = sign.", "pos": 1},
            {"type": "learn", "title": "Anything but this",
             "html": "<p>A volunteer is afraid of dogs. He can help with every animal that is <strong>not</strong> a dog.</p><!--term--><p>Try it: type <strong>&lt;&gt;Dog</strong> under Species and run the query. Then go back and add <strong>&lt;50</strong> under Fee.</p>",
             "terms": [term("Not equal to (<>)")], "image": img("not-equal-to"), "base": grid_of("Not a dog", "AnimalName", "Species", "Fee"),
             "after": "<p>With two rules in the same row, a record must pass both. You learn more about that in Section 6.</p>",
             "access": SIGNS, "cheat": [{"code": ">5", "say": "More than 5"}, {"code": ">=5", "say": "5 or more"}, {"code": "<5", "say": "Less than 5"}, {"code": "<=5", "say": "5 or less"}, {"code": '<>"Dog"', "say": "Anything but Dog"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": rescue(q("My query", "AnimalName", ["Age", {"criteria": "<4"}]), rows=A[:6]), "options": ["Misty, Pepper and Clover", "Misty, Pepper, Clover and Biscuit", "Rolo and Smudge", "Only Biscuit"], "answer": 0,
             "explain": "Their ages are 2, 1 and 3. Biscuit is 4, and &lt;4 leaves out the number 4.".replace("&lt;", "<"), "pos": 3},
            {"type": "fill", "ask": "Which sign? Complete the lines.", "code": ["7 or more: [[>=]]7", "under 50: [[<]]50", "not a cat: [[<>]]\"Cat\""], "extra": [">", "<="],
             "explain": "\u201c7 or more\u201d includes 7. \u201cUnder 50\u201d leaves out 50."},
            {"type": "code", "title": "Find the mistake: Bruno is missing",
             "html": "<p>The vet checks all animals that are <strong>5 years old or older</strong>. Bruno is 5, but he is not in the result.</p><p>Mend the criteria and run the query.</p>",
             "base": grid_of("Check-up", "AnimalName", "Species", ["Age", {"criteria": ">5"}]), "hint": "The sign > leaves out the number itself. Which sign includes it?",
             "checks": [finds("The result has every animal of 5 or older", {"Age": ">=5"}, [[9, "Dot", "Cat", 6, 60], [10, "Juno", "Dog", 5, 90]]), RAN], "solution": ["Column Age: Criteria = >=5", "[Run]"]},
            {"type": "code", "title": "Your turn: under $50",
             "html": "<p>A family can pay <strong>less than $50</strong>. Make a <strong>new query</strong> on Animals:</p><ul><li>fields: <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Fee</strong></li><li>only animals with a fee of less than $50</li></ul><p>Then run it.</p>",
             "base": rescue(open="Animals"), "hint": "Type the sign and the number under Fee. Leave out the $ sign.",
             "checks": [shows("AnimalName", "Species", "Fee"), finds("The result has every animal with a fee of less than $50", {"Fee": "<50"}, [[9, "Dot", "Cat", 2, 50], [10, "Juno", "Dog", 5, 49.5]]), RAN],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Add field Species]", "[Add field Fee]", "Column Fee: Criteria = <50", "[Run]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "sort-a-query-and-hide-a-field", "title": "Sort a Query and Hide a Field",
        "summary": "Put the result in order, and leave out a field that you only need for the question.",
        "steps": [
            {"type": "learn", "title": "Put the result in order",
             "html": "<p>In Section 4 you sorted a table. A query can sort its own result, every time that you run it.</p><!--term--><p>Try it: under <strong>Species</strong>, choose <strong>Ascending</strong> in the row Sort. Do the same under <strong>Age</strong>. Then run the query.</p>",
             "terms": [term("Sort row")], "image": img("sort-from-the-left"), "base": grid_of("Animals in order", "Species", "Age", "AnimalName"),
             "after": "<p>Species is on the left, so it is the main sort field. Inside each species, the youngest animal comes first.</p><p>This is different from a table. In a table, you sort the main field <strong>last</strong>. In a query, you put it on the <strong>left</strong>.</p><p>Is a field in the wrong place? The small arrows over the grid move the column.</p>",
             "access": ORDER},
            {"type": "quiz", "ask": "In the grid, Type is on the left and Price is on the right. Both say Ascending. Which is the main sort field?", "options": ["Type, because it is on the left", "Price, because it is a number", "Price, because it is on the right", "Both are the main field"], "answer": 0,
             "explain": "A query looks at the sorts from left to right.", "pos": 2},
            {"type": "learn", "title": "Use it, but do not show it",
             "html": "<p>This query finds the dogs. The word Dog is on every line, and that tells you nothing new.</p><!--term--><p>Try it:</p><ol><li>Run the query and look at the column Species.</li><li>Go back to Design View. Under <strong>Species</strong>, take the tick out of the box <strong>Show</strong>.</li><li>Run the query again.</li></ol>",
             "terms": [term("Show box")], "image": img("hide-a-field"), "base": grid_of("Dogs", "AnimalName", "Age", ["Species", {"criteria": '"Dog"'}]),
             "after": "<p>You still see only the dogs. Do not delete the column Species: then the rule is gone too, and you see all the animals.</p>",
             "access": HIDE, "cheat": [{"code": "Sort: Ascending", "say": "Puts the result in order. The field on the left is the main one"}, {"code": "Show: no tick", "say": "Hides the field, but its criteria and sort still work"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. What do you see first?", "base": rescue(q("My query", "AnimalName", ["Age", {"sort": "Descending", "show": False}]), rows=A[:6]), "options": ["Smudge", "Smudge and the number 9", "Pepper", "Pepper and the number 1"], "answer": 0,
             "explain": "Smudge is the oldest, so this record is first. The field Age is hidden, so you do not see the number.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["The main sort field is on", "the [[left]].", "No tick in [[Show]] hides", "a field.", "A hidden field can still", "have [[criteria]]."], "extra": ["right", "Run"],
             "explain": "Hide a field when you need it for the question, but not in the result."},
            {"type": "code", "title": "Find the mistake: the species are mixed up",
             "html": "<p>The centre wants a list by <strong>Species</strong>, with the youngest animal of each species first. This query sorts by Age first, so the species are mixed up.</p><p>Move <strong>Species</strong> to the left of <strong>Age</strong>, and run the query.</p>",
             "base": grid_of("Species and age", ["Age", {"sort": "Ascending"}], ["Species", {"sort": "Ascending"}], "AnimalName"), "hint": "Use the small arrow over the column Species. It moves the column to the left.",
             "checks": [chk("query_sorted", "The main sort field is Species, and the second one is Age", "The query should sort by Species first and then by Age, both ascending. Now it is: {got}.", by=[["Species"], ["Age"]]), RAN], "solution": ["[Move column Species to 1]", "[Run]"]},
            {"type": "code", "title": "Your turn: the oldest dogs first",
             "html": "<p>A family wants an older dog. Make a <strong>new query</strong> on Animals:</p><ul><li>only the <strong>dogs</strong></li><li>the <strong>oldest</strong> dog first</li><li>the result shows only <strong>AnimalName</strong> and <strong>Age</strong></li></ul><p>Then run it.</p>",
             "base": rescue(open="Animals"), "hint": "You need three fields in the grid: AnimalName, Age and Species. One of them has no tick in Show.",
             "checks": [finds("The result has all the dogs, and only dogs", {"Species": "Dog"}, [[9, "Dot", "Cat", 6, 60], [10, "Juno", "Dog", 1, 90]]), chk("query_sorted", "The oldest dog comes first", "The query should sort by Age, descending. Now it is: {got}.", by=[["Age", "desc"]]), shows("AnimalName", "Age"), RAN],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Add field Age]", "[Add field Species]", "Column Age: Sort = Descending", "Column Species: Show = No, Criteria = Dog", "[Run]"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "save-and-run-again", "title": "Save and Run Again",
        "summary": "Keep a question, and ask it again when the data has changed.",
        "steps": [
            {"type": "learn", "title": "Keep the question",
             "html": "<p>People ask the same question again and again: which cats do you have today? You do not build the query every time. You save it once.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Save</strong>.</li><li>Type the name <strong>Cats</strong> and click <strong>OK</strong>.</li><li>Look in the Navigation Pane, under Queries.</li></ol>",
             "terms": [term("Saved query")], "image": img("a-query-keeps-the-question"),
             "base": rescue(), "after": "<p>Choose a name that tells you the question. After a month, nobody knows what Query1 is.</p>", "access": SAVE},
            {"type": "quiz", "ask": "Which is the best name for a query that finds animals with a fee under $50?", "options": ["Fee under 50", "Query1", "Animals", "My new query"], "answer": 0,
             "explain": "The name says what the query finds. Animals is the name of the table, so a query cannot have it.", "pos": 1},
            {"type": "learn", "title": "New data, new answer",
             "html": "<p>The query <strong>Cats</strong> is saved. Now the data changes. Try it:</p><ol><li>In the table <strong>Animals</strong>, change the age of <strong>Misty</strong> to <strong>3</strong>.</li><li>Click <strong>New</strong> and add <strong>Poppy</strong>, a <strong>Cat</strong> of <strong>1</strong>, with a fee of <strong>60</strong>.</li><li>Open the query <strong>Cats</strong>.</li></ol><p>Poppy is there, and Misty is 3. Nobody changed the query.</p>",
             "image": img("result-and-table-share-the-data"), "base": rescue(q("Cats", "AnimalName", "Age", ["Species", {"criteria": '"Cat"'}]), lock=False, open="Animals", tools=["new"]),
             "after": "<p>It works the other way too. Change an age in the result of the query, then look at the table. The table has the new age, because there is only one copy of the data.</p><p>Was the query open already? Then close it and open it again. That is a quick way to run it again.</p>",
             "cheat": [{"code": "Ctrl + S", "say": "Saves the query. A new one needs a name"}, {"code": "Open the query again", "say": "Asks the question again, with the data of now"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "The saved query Dogs shows 3 records. Then somebody adds a new dog to the table. You open the query again. How many records do you see?", "options": ["4", "3", "1", "None, you must make a new query"], "answer": 0,
             "explain": "The query keeps the question. It gets the answer from the table each time, so the new dog is there.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about saved queries.", "code": ["A saved query keeps the", "[[question]].", "The data stays in the", "[[table]].", "A change in the result", "also changes the [[table]]."], "extra": ["answer", "ribbon"],
             "explain": "There is only one copy of the data, and it is in the table."},
            {"type": "code", "title": "Find the mistake: a name that is not true",
             "html": "<p>The saved query <strong>Rabbits</strong> shows cats! Somebody typed the wrong word when they made it.</p><ul><li>Open the query <strong>Rabbits</strong> in Design View.</li><li>Change the criteria, so that it finds the <strong>rabbits</strong>.</li><li><strong>Save</strong> the query with the same name.</li></ul>",
             "base": rescue(q("Rabbits", "AnimalName", ["Species", {"criteria": '"Cat"'}], "Age"), open="Rabbits"), "hint": "The button Design View shows the grid. Change the word under Species, then click Save.",
             "checks": [finds("The query Rabbits finds the rabbits", {"Species": "Rabbit"}, [[9, "Dot", "Rabbit", 2, 25]], name="Rabbits"), saved("Rabbits")], "solution": ["[Open Rabbits in Design View]", "Column Species: Criteria = Rabbit", "[Save Rabbits]"]},
            {"type": "code", "title": "Your turn: small fees, and a new animal",
             "html": "<p>People often ask for animals with a small fee.</p><ol><li>Make a <strong>new query</strong> on Animals with <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Fee</strong>. It finds a fee of <strong>$25 or less</strong>.</li><li>Save it with the name <strong>Small fees</strong>, and close it.</li><li>A new animal comes in. Open the table <strong>Animals</strong> and add it: <strong>Nibbles</strong>, <strong>Guinea pig</strong>, age <strong>2</strong>, fee <strong>20</strong>.</li><li>Open <strong>Small fees</strong> again. Is Nibbles there?</li></ol>",
             "base": rescue(lock=False, tools=["new"], open=""), "hint": "$25 or less needs the sign <=. After you save, close the query with the \u00d7 on its tab.",
             "checks": [saved("Small fees"), shows("AnimalName", "Species", "Fee", name="Small fees"), finds("Small fees finds a fee of $25 or less", {"Fee": "<=25"}, [[20, "Dot", "Cat", 2, 25.5]], name="Small fees"),
                        chk("record", "Nibbles is in the table Animals", "Nibbles should be a guinea pig, age 2, with a fee of 20. Now this is: {got}.", find={"AnimalName": "Nibbles"}, is_={"Species": "Guinea pig", "Age": 2, "Fee": 20}),
                        chk("unchanged", "The other animals are the same as before", "Something else changed too: look at {got}. Click Reset database to start again."),
                        chk("query_view", "You opened Small fees again, and you see the result", "You should see the result of Small fees. Now it is: {got}.", name="Small fees", is_="result"), chk("open", "Small fees is the object that you see now", "Open Small fees at the end. Now you see: {got}.", name="Small fees")],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Add field Species]", "[Add field Fee]", "Column Fee: Criteria = <=25", "[Save Query1 as Small fees]", "[Close Small fees]", "[Open Animals]", "New record: AnimalName = Nibbles, Species = Guinea pig, Age = 2, Fee = 20", "[Open Small fees]"]},
        ]})
    out[-1]["steps"][0]["base"] = grid_of("Query1", "AnimalName", "Age", ["Species", {"criteria": '"Cat"'}])
    out[-1]["steps"][0]["base"]["queries"][0]["unsaved"] = True

    # ---------- Lesson 7 ----------
    def of(name, *checks):   # checks on one of the three queries
        return [{**c, "label": f"{name}: {c['label'][0].lower() + c['label'][1:]}", "name": name} for c in checks]
    out.append({
        "id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
        "summary": "Check what you know about queries, then answer three questions for a shop with second-hand bikes.",
        "steps": [
            {"type": "learn", "title": "From words to criteria",
             "html": "<p>People ask questions in words. You change the words into a field and criteria:</p><ul><li><strong>\u201cunder 50\u201d</strong> and <strong>\u201cless than 50\u201d</strong>: &lt;50</li><li><strong>\u201c50 or less\u201d</strong> and <strong>\u201cup to 50\u201d</strong>: &lt;=50</li><li><strong>\u201cover 5\u201d</strong> and <strong>\u201cmore than 5\u201d</strong>: &gt;5</li><li><strong>\u201cat least 5\u201d</strong> and <strong>\u201c5 or more\u201d</strong>: &gt;=5</li></ul>",
             "image": img("from-words-to-criteria"), "base": grid_of("Try it", "AnimalName", "Species", "Age", "Fee"), "after": "<p>Try each line of the picture here before you start the quiz.</p>"},
            {"type": "quiz", "ask": "What does a query do?", "options": ["It asks the data a question", "It makes a copy of the table", "It deletes the records that you do not need", "It prints a list"], "answer": 0, "explain": "A query shows the records and fields that answer a question. The data stays in the table.", "pos": 1},
            {"type": "quiz", "ask": "What does the button Run do?", "options": ["It shows the result", "It saves the query", "It adds a table", "It closes the query"], "answer": 0, "explain": "In Design View you build the question. Run shows the answer.", "pos": 3},
            {"type": "quiz", "ask": "Which criteria find every bike with the type Road?", "options": ['"Road" under Type', '"Road" under BikeName', "Road in the Sort row", '<>"Road" under Type'], "answer": 0, "explain": "The rule goes in the Criteria row, under the field that holds the type.", "pos": 0},
            {"type": "quiz", "ask": "A bike costs exactly $100. Which criteria find it?", "options": ["<=100", "<100", ">100", "<>100"], "answer": 0, "explain": "<= means 100 or less, so 100 itself is in the result.", "pos": 2},
            {"type": "quiz", "ask": "A field with no tick in Show cannot have criteria.", "options": ["True", "False"], "answer": 1, "explain": "False. A hidden field can still choose the records or sort them."},
            {"type": "quiz", "ask": "You want a list by Type, and in each type by Price. Where do you put the two fields?", "options": ["Type to the left of Price", "Price to the left of Type", "Both in one column", "The place does not matter"], "answer": 0, "explain": "A query sorts by the field on the left first.", "pos": 1},
            {"type": "quiz", "ask": "In the result of a query, you change a price from 80 to 75. What happens in the table?", "options": ["The price changes to 75 there too", "Nothing, the result is a copy", "The record is deleted", "A second record is added"], "answer": 0, "explain": "There is only one copy of the data. The result shows the records of the table.", "pos": 3},
            {"type": "fill", "ask": "Change the words into criteria.", "code": ["over 200: [[>]]200", "at least 200: [[>=]]200", "up to 200: [[<=]]200"], "extra": ["<", "<>"], "explain": "\u201cAt least\u201d and \u201cup to\u201d include the number."},
            {"type": "code", "project": True, "title": "Project: Second-hand bikes",
             "html": "<p>A shop sells second-hand bikes. Customers ask the same three questions every day. Make a query for each one on the table <strong>Bikes</strong>, and save it.</p>"
                     "<ol><li><strong>Road bikes:</strong> \u201cWhich road bikes do you have?\u201d Show <strong>BikeName</strong>, <strong>Type</strong> and <strong>Price</strong>, for the type Road only.</li>"
                     "<li><strong>Under 100:</strong> \u201cWhat costs less than $100?\u201d Show <strong>BikeName</strong> and <strong>Price</strong>.</li>"
                     "<li><strong>Price list:</strong> \u201cCan I see all the bikes, by type?\u201d Sort by <strong>Type</strong> (A to Z), and in each type by <strong>Price</strong> (lowest first). Show only <strong>BikeName</strong> and <strong>Price</strong>.</li>"
                     "<li>The bike <strong>Night Owl</strong> is cheaper now. Open the table and change its price to <strong>95</strong>. Then open <strong>Under 100</strong> again. Is Night Owl there?</li></ol>",
             "base": {"file": "second-hand-bikes", "query": True, "tables": [BIKES], "tools": [], "open": "Bikes"},
             "hint": "Save each query with the name in bold. For the price list, put Type to the left of Price in the grid, and take the tick out of Show under Type. Close a query before you start the next one.",
             "checks": [*of("Road bikes", saved("Road bikes"), shows("BikeName", "Type", "Price"), finds("It finds only the road bikes", {"Type": "Road"}, [[20, "Dot", "Road", 300, False]])),
                        *of("Under 100", saved("Under 100"), shows("BikeName", "Price"), finds("It finds every price of less than $100", {"Price": "<100"}, [[20, "Dot", "Road", 100, False], [21, "Dash", "Town", 99.5, False]])),
                        *of("Price list", saved("Price list"), chk("query_sorted", "The main sort is Type, and the second one is Price", "The query should sort by Type first and then by Price, both ascending. Now it is: {got}.", by=[["Type"], ["Price"]]), shows("BikeName", "Price"), finds("It finds all the bikes", {})),
                        chk("record", "The price of Night Owl is 95 in the table", "Night Owl should cost 95. Now the price is: {got}.", find={"BikeName": "Night Owl"}, is_={"Price": 95}),
                        chk("unchanged", "The other bikes are the same as before", "Something else changed too: look at {got}. Click Reset database to start again.", except_=[{"BikeName": "Night Owl"}]), chk("open", "You opened Under 100 again at the end", "Open the query Under 100 at the end. Now you see: {got}.", name="Under 100")],
             "solution": ["[Create a query in Design View]", "[Add table Bikes]", "[Add field BikeName]", "[Add field Type]", "[Add field Price]", "Column Type: Criteria = Road", "[Save Query1 as Road bikes]", "[Close Road bikes]",
                          "[Create a query in Design View]", "[Add table Bikes]", "[Add field BikeName]", "[Add field Price]", "Column Price: Criteria = <100", "[Save Query1 as Under 100]", "[Close Under 100]",
                          "[Create a query in Design View]", "[Add table Bikes]", "[Add field BikeName]", "[Add field Type]", "[Add field Price]", "Column Type: Sort = Ascending, Show = No", "Column Price: Sort = Ascending", "[Save Query1 as Price list]", "[Close Price list]",
                          "[Open Bikes]", "Record 7 (Night Owl): Price = 95", "[Open Under 100]"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now make the same three queries in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-bikes</strong>.</p>"
                     "<p><strong>Part 1: Road bikes</strong></p><ol><li>Choose <strong>Create</strong> &gt; <strong>Query Design</strong>. Double-click <strong>Bikes</strong> in the list of tables.</li><li>Double-click <strong>BikeName</strong>, <strong>Type</strong> and <strong>Price</strong>.</li><li>Type <strong>Road</strong> in the row Criteria, under Type.</li><li>Click <strong>Run</strong>. How many road bikes are there?</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> and type the name <strong>Road bikes</strong>.</li></ol>"
                     "<p><strong>Part 2: two more queries</strong></p><ol><li>Make <strong>Under 100</strong> with BikeName and Price. The criteria are <strong>&lt;100</strong>.</li><li>Make <strong>Price list</strong> with BikeName, Type and Price. Sort Type and Price in ascending order, and take the tick out of <strong>Show</strong> under Type.</li></ol>"
                     "<p><strong>Part 3: new data</strong></p><ol><li>Close the queries. Open the table <strong>Bikes</strong> and change the price of <strong>Night Owl</strong> to <strong>95</strong>.</li><li>Open <strong>Under 100</strong> again. It has one more record.</li></ol>"
                     "<p>The model answer is a PDF. It shows the design grid of each query, and the result that you should get.</p>"},
        ]})
    return out


BF = [["BikeID", "auto"], ["BikeName", "text"], ["Type", "text"], ["Price", "money"], ["Sold", "yesno"]]
B = [[1, "Silver Dart", "Road", 180, False], [2, "Mud King", "Mountain", 220, False], [3, "Daisy", "Town", 65, True], [4, "Trail Fox", "Mountain", 140, False], [5, "Blue Swift", "Road", 95, False], [6, "Postman", "Town", 80, False],
     [7, "Night Owl", "Town", 110, False], [8, "Tiny Rocket", "Child", 45, False], [9, "Rock Hopper", "Mountain", 100, True], [10, "Comet", "Road", 250, False], [11, "Little Star", "Child", 30, True], [12, "Old Faithful", "Town", 55, False]]
BIKES = table("Bikes", BF, *B)
BIKES_DONE = table("Bikes", BF, *[[*r[:3], 95, r[4]] if r[1] == "Night Owl" else r for r in B])
QUERIES = [q("Road bikes", "BikeName", ["Type", {"criteria": '"Road"'}], "Price", of="Bikes"), q("Under 100", "BikeName", ["Price", {"criteria": "<100"}], of="Bikes"),
           q("Price list", "BikeName", ["Type", {"sort": "Ascending", "show": False}], ["Price", {"sort": "Ascending"}], of="Bikes")]

if __name__ == "__main__":
    data = lessons()
    (PC / "section-5.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-5.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
