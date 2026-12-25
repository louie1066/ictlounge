"""Builds content/access-course/section-10.json (Access Basic, Section 10 Final Project: Toy Library, the last section). Run: python3 scripts/make_access_section10.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes10.py. Practice files: scripts/make_access_practice.py and make_access_answer_pdf.py.

Lessons 1 to 4 use a small database for a made-up Hill Walking Club (Walks and Signups). The toy library is only in the project, so it is new work.
Checked on 25 Dec 2026 against Microsoft support: Back up your database (File > Save As > Save Database As > Back Up Database > Save As; the file name gets the date; Access closes the first file, makes the
backup and opens the first file again), going back to a backup (close and rename the first file, so that the backup can have its name).
The other steps are those of Sections 2 to 9. The page has no button Back Up Database: the lesson shows it with a diagram and an In Access box."""
import json

import make_access_section7 as F
import make_access_section8 as R
from make_access_section1 import PC, base, chk, img, table
from make_access_section2 import CREATE, field
from make_access_section9 import QRY, from_both, linked, query, saved, shows

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Purpose": "What the database is for, and who will use it.",
    "Database plan": "The tables, fields and keys you need, written down before you open Access.",
    "Test data": "A few made-up records that you type to check that your tables and rules work.",
    "Information": "Data that answers a question, such as which toys are not back yet.",
    "Expected result": "The answer you work out yourself first, so that you can check the query.",
    "Back Up Database": "The command that makes a copy of the whole database, with the date in the file name.",
    "Restore": "To use a backup in place of a file that is lost or damaged.",
    "Checklist": "A list of things to check, so that you do not forget any.",
}
REM = {
    1: ["Write down the questions people will ask. Then choose the fields that answer them.", "Make one table for each kind of thing, and give each table a primary key."],
    2: ["Set up the fields, rules and relationship before you type lots of records.", "Test each rule with one good value and one bad value."],
    3: ["Say the question in words first. Then choose the tables, fields and criteria.", "Work out one answer yourself, and check that the query finds it."],
    4: ["Make a form for typing and a report for reading.", "Back up often, and keep the backup in another place."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
PLAN = {"path": "File > New > Blank database", "note": "Do this when your plan is ready. Access asks for a file name first, because it saves your records while you work."}
BUILD = {**CREATE, "note": "Then set the rules in the Field Properties. Close the tables, and make the relationship with <strong>Database Tools</strong> &gt; <strong>Relationships</strong>."}
BACKUP = {"path": "File > Save As > Save Database As > Back Up Database", "note": "Then click <strong>Save As</strong>, choose a folder and click <strong>Save</strong>. Access puts today\u2019s date in the file name. You go on working in the first file, not in the backup."}

WF = [["WalkID", "auto"], ["WalkName", "text"], ["Miles", "number"], ["Level", "text"], ["StartPlace", "text"]]
W = [[1, "Lake Loop", 3, "Easy", "Boat House"], [2, "Crow Hill", 7, "Hard", "Old Bridge"], [3, "Mill Path", 4, "Easy", "Boat House"], [4, "Pine Ridge", 6, "Medium", "Car Park"], [5, "Sunset Walk", 2, "Easy", "Old Bridge"], [6, "Stone Circle", 8, "Hard", "Car Park"]]
SF = [["SignupID", "auto"], ["WalkID", "number"], ["WalkerName", "text"], ["SignupDate", "date"], ["Paid", "yesno"]]
S = [[1, 1, "Ana Ruiz", "2026-05-02", True], [2, 2, "Ben Cole", "2026-05-03", False], [3, 1, "Cara Dunn", "2026-05-05", True], [4, 4, "Dev Patel", "2026-05-06", True], [5, 2, "Ana Ruiz", "2026-05-08", False],
     [6, 3, "Eva Lind", "2026-05-09", True], [7, 1, "Finn Gray", "2026-05-10", False], [8, 4, "Cara Dunn", "2026-05-11", False], [9, 5, "Ben Cole", "2026-05-12", True], [10, 2, "Gita Rao", "2026-05-14", True]]
LEVELS = ["Easy", "Medium", "Hard"]
MILES = {"required": True, "rule": "Between 1 And 20", "message": "Type 1 to 20 miles."}
LINK = ["Walks", "WalkID", "Signups", "WalkID", True]
SU = {"table": "Signups"}
PF = [["PlanID", "auto"], ["FieldName", "text"], ["DataType", "text"], ["InTable", "text"]]
P = [[1, "WalkID", "AutoNumber", "Walks"], [2, "WalkName", "Short Text", "Walks"], [3, "Miles", "Number", "Walks"], [4, "Level", "Short Text", "Walks"], [5, "SignupID", "AutoNumber", "Signups"], [6, "WalkID", "Number", "Signups"], [7, "WalkerName", "Short Text", "Signups"], [8, "SignupDate", "Date/Time", "Signups"], [9, "Paid", "Yes/No", "Signups"]]


def wf(**extra):   # the fields of Walks, with settings: wf(Miles={...})
    return [[*f, extra[f[0]]] if f[0] in extra else f for f in WF]


READY = wf(WalkName={"required": True}, Miles=MILES, Level={"list": LEVELS, "only": True})


def walks(rows=W, fields=WF, **kw):
    return table("Walks", fields, *rows, **kw)


def signups(rows=S, **kw):
    return table("Signups", SF, *rows, **kw)


def club(*tables, **kw):
    return {**base(*(tables or (walks(), signups())), relate=True, relations=[LINK], **{"open": "", **kw}), "file": "walking-club"}


def plain(*tables, **kw):
    return {**base(*tables, **kw), "file": "walking-club"}


def same(tab, key, *ids, note="Click Reset database to start again."):
    return chk("unchanged", f"The other records in {tab} are the same as before", f"Something else changed in {tab} too: look at {{got}}. {note}", table=tab, **({"except": [{key: i} for i in ids]} if ids else {}))


def finds(label, name, where, also=None):
    return chk("query_records", label, "These are not the right records yet. Now the result has {got}.", name=name, where=where, **({"also": also} if also else {}))


def ordered(name, by, words):
    return chk("query_sorted", f"{name}: sorted by {words}", f"The result of {name} should be sorted by {words}. Now it is {{got}}.", name=name, by=[[by]])


def q(name, *grid, of="Walks", **kw):
    return {"name": name, "of": of, "grid": [[c] if isinstance(c, str) else list(c) for c in grid], **kw}


SIGNUP_LIST = query("Sign-up list", ["WalkName", {"sort": "Ascending"}], ["WalkerName", SU], ["SignupDate", SU], of=("Walks", "Signups"))


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "plan-your-database", "title": "Plan Your Database",
        "summary": "Decide what a database is for, and write down its tables, fields and keys before you build it.",
        "steps": [
            {"type": "learn", "title": "What is it for?",
             "html": "<p>In this section, you put together everything from this course. The lessons build a small database for the <strong>Hill Walking Club</strong>. At the end, you build a whole database for a toy library on your own.</p><p>Start with two questions: What is the database for? Who will use it?</p><!--term-->"
                     "<p>The helpers of the club plan walks and want to see who is coming. Here is the finished database. Try it:</p><ol><li>Open <strong>Walks</strong>. How long is Crow Hill?</li><li>Open <strong>Signups</strong>. Who has not paid yet?</li></ol>",
             "terms": [term("Purpose")], "image": img("from-a-question-to-a-field"), "base": plain(walks(), signups(), open="Walks"),
             "after": "<p>Crow Hill is 7 miles long. Four sign-ups are not paid. The database can answer these questions because somebody thought of the fields <strong>Miles</strong> and <strong>Paid</strong>.</p>"},
            {"type": "quiz", "ask": "What do you do first when you make a new database?", "options": ["Write down what it is for", "Choose the colours of the form", "Type all the records", "Print a report"], "answer": 0,
             "explain": "When you know the purpose, you know which facts to keep.", "pos": 1},
            {"type": "learn", "title": "Write the plan",
             "html": "<p>Now write down the tables. Walks and sign-ups are two kinds of things, so there are two tables.</p><!--term--><p>For each table, choose the fields, the data types and the primary key. One walk has many sign-ups, so <strong>Signups</strong> gets the foreign key.</p>"
                     "<p>A sheet of paper is fine for a plan. Here, the plan is in a table. Try it:</p><ol><li>Find <strong>WalkID</strong>. In how many tables is it?</li><li>Which data type does it have in each table?</li></ol>",
             "terms": [term("Database plan")], "image": img("a-database-plan"), "base": plain(table("Plan", PF, *P)),
             "after": "<p>WalkID is in both tables. In Walks it is the primary key, an AutoNumber. In Signups it is the foreign key, a Number.</p>",
             "access": PLAN, "cheat": [{"code": "Purpose", "say": "What the database is for, and who will use it"}, {"code": "Questions first", "say": "Each question shows you a field that you need"}, {"code": "Database plan", "say": "Tables, fields, data types and keys, on paper"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "Look at this plan for the table Walks. Which question can this database not answer?", "base": plain(table("Plan", PF, *P[:4])), "options": ["Where does Lake Loop start?", "How long is Lake Loop?", "Is Lake Loop easy or hard?", "Which walks are longer than 5 miles?"], "answer": 0,
             "explain": "The plan has no field for the place where a walk starts. So the club added StartPlace.", "pos": 3},
            {"type": "fill", "ask": "Complete the plan.", "code": ["Two kinds of things:", "[[two]] tables", "A different number for each walk:", "the [[primary]] key", "The number of the walk in Signups:", "the [[foreign]] key"], "extra": ["one", "secret"],
             "explain": "The foreign key goes in the table on the many side."},
            {"type": "code", "title": "Find the mistake: a plan with two mistakes",
             "html": "<p>This plan for the walking club has two mistakes:</p><ul><li><strong>Miles</strong> has a data type that you cannot do maths with. It should be a <strong>Number</strong>.</li><li><strong>WalkerName</strong> is in the wrong table. A walk has many walkers.</li></ul><p>Mend the plan.</p>",
             "base": plain(table("Plan", PF, *[[r[0], r[1], "Short Text" if r[1] == "Miles" else r[2], "Walks" if r[1] == "WalkerName" else r[3]] for r in P])), "hint": "Type Number in the DataType of Miles, and Signups in the InTable of WalkerName.",
             "checks": [chk("record", "Miles is planned as a Number", "The DataType of Miles should be Number. Now it is: {got}.", table="Plan", find={"FieldName": "Miles"}, is_={"DataType": "Number"}),
                        chk("record", "WalkerName is planned in the table Signups", "WalkerName should be in the table Signups. Now it is: {got}.", table="Plan", find={"FieldName": "WalkerName"}, is_={"InTable": "Signups"}), same("Plan", "PlanID", 3, 7)],
             "solution": ["Record 3 (Miles): DataType = Number", "Record 7 (WalkerName): InTable = Signups"]},
            {"type": "code", "title": "Your turn: finish the plan",
             "html": "<p>This plan is not finished. Fill in the two empty data types:</p><ul><li><strong>SignupDate</strong> is a <strong>date</strong>.</li><li><strong>Paid</strong> has only two answers, <strong>yes</strong> or <strong>no</strong>.</li></ul><p>The foreign key is missing too. Add a new record for it: FieldName <strong>WalkID</strong>, DataType <strong>Number</strong>, InTable <strong>Signups</strong>.</p>",
             "base": plain(table("Plan", PF, *[[i, r[1], None if r[1] in ("SignupDate", "Paid") else r[2], r[3]] for i, r in enumerate((r for r in P if r[0] != 6), 1)])), "hint": "Use the names of the data types in Access: Date/Time and Yes/No. Then click New.",
             "checks": [chk("records", "SignupDate has the data type Date/Time", "The DataType of SignupDate should be Date/Time. The number of records that are right is {got}.", table="Plan", find={"FieldName": "SignupDate", "DataType": ["Date/Time", "Date / Time", "Date"]}, is_=1),
                        chk("records", "Paid has the data type Yes/No", "The DataType of Paid should be Yes/No. The number of records that are right is {got}.", table="Plan", find={"FieldName": "Paid", "DataType": ["Yes/No", "Yes / No", "YesNo"]}, is_=1),
                        chk("records", "The foreign key WalkID is planned in Signups, as a Number", "There should be one record with WalkID, Number, Signups. There are {got}.", table="Plan", find={"FieldName": "WalkID", "DataType": "Number", "InTable": "Signups"}, is_=1), same("Plan", "PlanID", 7, 8)],
             "solution": ["Record 7 (SignupDate): DataType = Date/Time", "Record 8 (Paid): DataType = Yes/No", "New record: FieldName = WalkID, DataType = Number, InTable = Signups"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "build-the-tables", "title": "Build the Tables",
        "summary": "Turn the plan into tables, rules and a relationship, and test them before you type all the records.",
        "steps": [
            {"type": "learn", "title": "Build in the right order",
             "html": "<p>Your plan is ready, so building is quick. But do not type all the records yet. First make the tables, then the rules, and then the relationship.</p>"
                     "<p>Try it: <strong>Walks</strong> is open in Design View.</p><ol><li>Click <strong>Level</strong>. Which words are in its list?</li><li>Click <strong>Miles</strong>. What is its Validation Rule?</li></ol>",
             "image": img("build-in-this-order"), "base": plain(walks(W[:1], READY, view="design"), design=True, rules=True, open="Walks"),
             "after": "<p>Level has a list with Easy, Medium and Hard. Miles must be between 1 and 20. If you add a rule late, you may have to mend many old records.</p>"},
            {"type": "quiz", "ask": "Why do you make the rules before you type 200 records?", "options": ["The rules stop mistakes while you type", "Access cannot add a rule later", "The records are in a better order", "Rules make the typing shorter"], "answer": 0,
             "explain": "A rule checks each record when you type it. You can add rules later too, but then old mistakes can be in the table already.", "pos": 2},
            {"type": "learn", "title": "Test it with a few records",
             "html": "<p>Does your rule work? Do not hope. Test it.</p><!--term--><p>Try it: type these in the empty row of <strong>Walks</strong>.</p><ol><li>Name <strong>Test Walk</strong>, Miles <strong>50</strong>. Read the message.</li><li>Change Miles to <strong>5</strong>, and go to a different record. Is it saved?</li><li>Delete the test record. It is not a real walk.</li></ol>",
             "terms": [term("Test data")], "image": img("test-a-rule"), "base": plain(walks(W[:2], READY), rules=True, open="Walks"),
             "after": "<p>50 is a bad value, so Access stops you. 5 is a good value, so Access saves it. Now you know that the rule works.</p>",
             "access": BUILD, "cheat": [{"code": "Tables, rules, relationship", "say": "Build in this order"}, {"code": "Test data", "say": "A good value must go in, a bad value must be stopped"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "Miles has the rule Between 1 And 20. You type four test values. Which one does Access stop?", "options": ["0", "1", "12", "20"], "answer": 0,
             "explain": "Between includes both ends, so 1 and 20 are fine. 0 is too small.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about building.", "code": ["First the [[tables]],", "then the rules.", "Link the tables with", "a [[relationship]].", "Test with a good value", "and a [[bad]] value."], "extra": ["long", "report"],
             "explain": "After the test, take out the test records and type the real ones."},
            {"type": "code", "title": "Find the mistake: the test found it",
             "html": "<p>A helper tested the table <strong>Walks</strong> with <strong>50</strong> miles, and Access saved it. That is not right! The longest walk of the club is 20 miles.</p><p>Look at the rule and the message of <strong>Miles</strong> in Design View.</p><ol><li>Mend the <strong>Validation Rule</strong>: it must let in only <strong>1 to 20</strong>.</li><li><strong>Save</strong> the table.</li></ol>",
             "base": plain(walks(W, wf(Miles={"required": True, "rule": "Between 1 And 200", "message": "Type 1 to 20 miles."})), design=True, rules=True), "hint": "Click Miles in Design View. The message is right, but the rule has one 0 too many.",
             "checks": [field("Miles", "The rule of Miles lets in 1 to 20 only", "The rule of Miles should let in 1 to 20 only.", "Walks", is_={"rule": {"pass": [1, 8, 20], "stop": [0, 21, 50, 200]}}), field("Miles", "The message has the numbers 1 and 20", "The Validation Text of Miles should still say 1 to 20.", "Walks", is_={"message": ["1", "20"]}), same("Walks", "WalkID")],
             "solution": ["[Open Walks in Design View]", "Field Miles: Validation Rule = Between 1 And 20", "[Save Walks]"]},
            {"type": "code", "title": "Your turn: build the second table",
             "html": "<p><strong>Walks</strong> is ready. Now build the table <strong>Signups</strong> from the plan:</p><ol><li>Click <strong>Table Design</strong> and make these fields: <strong>SignupID</strong> (AutoNumber), <strong>WalkID</strong> (Number), <strong>WalkerName</strong> (Short Text), <strong>SignupDate</strong> (Date/Time) and <strong>Paid</strong> (Yes/No).</li><li>Make <strong>SignupID</strong> the primary key, and save the table as <strong>Signups</strong>.</li>"
                     "<li>Click <strong>Relationships</strong>. Link <strong>WalkID</strong> to <strong>WalkID</strong>, with <strong>Enforce Referential Integrity</strong>.</li></ol>",
             "base": plain(walks(W, READY), create=True, design=True, rules=True, relate=True, open=""), "hint": "Do the three jobs in order. In the Relationships window, add both tables and drag WalkID from Walks onto WalkID in Signups.",
             "checks": [chk("object_saved", "There is a table called Signups", "Save your table with the name Signups. Now it is {got}.", name="Signups"), field("SignupID", "SignupID is an AutoNumber", "Signups needs the field SignupID, AutoNumber.", "Signups", is_={"type": "auto"}),
                        chk("primary_key", "SignupID is the primary key", "The primary key should be SignupID. Now it is: {got}.", table="Signups", name="SignupID"), field("WalkID", "WalkID is a Number, Long Integer", "Signups needs the field WalkID, a Number with the size Long Integer.", "Signups", is_={"type": "number", "size": "Long Integer"}),
                        field("WalkerName", "WalkerName is Short Text", "Signups needs the field WalkerName, Short Text.", "Signups", is_={"type": "text"}), field("SignupDate", "SignupDate is Date/Time", "Signups needs the field SignupDate, Date/Time.", "Signups", is_={"type": "date"}), field("Paid", "Paid is Yes/No", "Signups needs the field Paid, Yes/No.", "Signups", is_={"type": "yesno"}),
                        linked("Walks", "Signups", ("WalkID", "WalkID")), linked("Walks", "Signups", ("WalkID", "WalkID"), rule=True)],
             "solution": ["[Create a table in Design View]", "New field: Field Name = SignupID, Data Type = AutoNumber", "New field: Field Name = WalkID, Data Type = Number", "New field: Field Name = WalkerName, Data Type = Short Text", "New field: Field Name = SignupDate, Data Type = Date/Time", "New field: Field Name = Paid, Data Type = Yes/No",
                          "[Primary Key: SignupID]", "[Save Table1 as Signups]", "[Close Signups]", "[Open Relationships]", "[Add table Walks]", "[Add table Signups]", "[Link Walks.WalkID to Signups.WalkID, Enforce Referential Integrity]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "ask-questions", "title": "Ask Questions",
        "summary": "Turn data into information with queries, and check that each answer is right.",
        "steps": [
            {"type": "learn", "title": "From data to information",
             "html": "<p>The tables are full now. But a long list of records does not tell a helper much. A query does.</p><!--term--><p>Try it:</p><ol><li>Open <strong>Signups</strong>. This is data.</li><li>Open the query <strong>Not paid</strong>. This is information: now the helper knows who to ask for the money.</li></ol>",
             "terms": [term("Information")], "image": img("data-or-information"), "base": club(query=True, open="Signups", queries=[query("Not paid", ["WalkName"], ["WalkerName", SU], ["Paid", {**SU, "criteria": "No", "show": False}], of=("Walks", "Signups"))]),
             "after": "<p>Four sign-ups are not paid: two for Crow Hill, one for Lake Loop and one for Pine Ridge.</p>"},
            {"type": "quiz", "ask": "Which of these is information?", "options": ["Three walks are shorter than 5 miles", "7, 4, 6, 2, 8 and 3", "A table with 200 records", "A field with the name Miles"], "answer": 0,
             "explain": "It answers a question. The numbers alone are data: they do not say what they are about.", "pos": 3},
            {"type": "learn", "title": "Is the answer right?",
             "html": "<p>A query always gives an answer, even when you made a mistake in the criteria. So work out the answer yourself first.</p><!--term-->"
                     "<p>The question is: <strong>Which walks are shorter than 5 miles?</strong> Try it:</p><ol><li>Open <strong>Walks</strong> and count them.</li><li>Open the query <strong>Short walks</strong>. Does it find the same number?</li></ol>",
             "terms": [term("Expected result")], "image": img("work-out-the-answer-first"), "base": club(query=True, open="Walks", queries=[q("Short walks", ["WalkName", {"sort": "Ascending"}], ["Miles", {"criteria": "<5"}])]),
             "after": "<p>You count 3 walks, and the query finds 3: Lake Loop, Mill Path and Sunset Walk. The query is right.</p>",
             "access": QRY, "cheat": [{"code": "Question in words", "say": "It tells you the tables, the fields and the criteria"}, {"code": "Expected result", "say": "Your own answer, to compare with the query"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Which walks are Hard and longer than 7 miles? Work out the answer from the table. How many records should the query find?", "base": plain(walks(lock=True), tools=[]), "options": ["1", "2", "3", "6"], "answer": 0,
             "explain": "Crow Hill is Hard, but it is exactly 7 miles. Only Stone Circle is longer than 7.", "pos": 1},
            {"type": "fill", "ask": "Turn the question into a query: Who comes to Lake Loop?", "code": ["The names of the walks are in", "[[Walks]]", "The names of the walkers are in", "[[Signups]]", "Criteria under WalkName:", "[[Lake Loop]]"], "extra": ["Paid", "Who"],
             "explain": "The question needs two tables. The join line puts them together."},
            {"type": "code", "title": "Find the mistake: the wrong people",
             "html": "<p>The query <strong>Not paid</strong> should show the sign-ups that are <strong>not paid</strong>. A helper counted them in the table: there are <strong>4</strong>. But the query finds 6.</p><p>Find the mistake, mend the query and <strong>save</strong> it.</p>",
             "base": club(query=True, open="Not paid", queries=[query("Not paid", ["WalkName"], ["WalkerName", SU], ["Paid", {**SU, "criteria": "Yes"}], of=("Walks", "Signups"), view="design")]), "hint": "Which boxes have a tick: the people who paid, or the people who did not? Look at the Criteria under Paid.",
             "checks": [finds("The result has the sign-ups that are not paid", "Not paid", {"Paid": "No"}, {"Signups": [[11, 3, "Ada Moss", "2026-05-15", False], [12, 3, "Leo Park", "2026-05-15", True]]}), from_both("Walks", "Signups", name="Not paid"), saved("Not paid")],
             "solution": ["Column Paid: Criteria = No", "[Save Not paid]"]},
            {"type": "code", "title": "Your turn: two questions",
             "html": "<p>Make two queries for the club. Work out the answers in the tables first.</p><ol><li><strong>Which walks are Easy?</strong> Show <strong>WalkName</strong>, <strong>Miles</strong> and <strong>Level</strong>. Sort by <strong>Miles</strong>, <strong>Ascending</strong>. Save the query as <strong>Easy walks</strong>.</li>"
                     "<li><strong>Who comes to Crow Hill?</strong> Use both tables. Show <strong>WalkName</strong>, <strong>WalkerName</strong> and <strong>SignupDate</strong>. Save the query as <strong>Crow Hill walkers</strong>.</li></ol>",
             "base": club(query=True), "hint": "The first question needs only the table Walks. For the second one, add Walks and Signups, and type Crow Hill under WalkName. Each query should find 3 records.",
             "checks": [saved("Easy walks"), shows("WalkName", "Miles", "Level", name="Easy walks"), finds("Easy walks: the result has the easy walks, and no others", "Easy walks", {"Level": '"Easy"'}), ordered("Easy walks", "Miles", "Miles, Ascending"),
                        saved("Crow Hill walkers"), from_both("Walks", "Signups", name="Crow Hill walkers"), shows("WalkName", "WalkerName", "SignupDate", name="Crow Hill walkers"), finds("Crow Hill walkers: the result has the sign-ups for Crow Hill, and no others", "Crow Hill walkers", {"WalkName": '"Crow Hill"'})],
             "solution": ["[Create a query in Design View]", "[Add table Walks]", "[Add field WalkName]", "[Add field Miles]", "[Add field Level]", "Column Miles: Sort = Ascending", "Column Level: Criteria = Easy", "[Save Query1 as Easy walks]", "[Close Easy walks]",
                          "[Create a query in Design View]", "[Add table Walks]", "[Add table Signups]", "[Add field WalkName]", "[Add field WalkerName]", "[Add field SignupDate]", "Column WalkName: Criteria = Crow Hill", "[Save Query1 as Crow Hill walkers]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "make-a-form-and-a-report-and-back-up", "title": "Make a Form and a Report, and Back Up",
        "summary": "Give helpers a form to type in and a report to read, check them, and keep a safe copy of the database.",
        "steps": [
            {"type": "learn", "title": "Check before you share",
             "html": "<p>Helpers should not have to work in the tables. Give them a <strong>form</strong> to type new sign-ups, and a <strong>report</strong> to read or print.</p><p>Before other people see your work, check it.</p><!--term-->"
                     "<p>Try it: the report <strong>Sign-up list for helpers</strong> is open. Read the checklist in the picture and check each point.</p>",
             "terms": [term("Checklist")], "image": img("check-before-you-share"), "base": club(query=True, form=True, report=True, queries=[SIGNUP_LIST], forms=[F.form("Sign-up form", "WalkID", "WalkerName", "SignupDate", "Paid", of="Signups", title="Join a walk")], reports=[R.report("Sign-up list for helpers", "WalkName", "WalkerName", "SignupDate", of="Sign-up list", title="Sign-up list", sort=[["WalkName"]], totals=[["WalkerName", "Count Records"]])], open="Sign-up list for helpers"),
             "after": "<p>The report passes every point. It has a clear title, whole words, an order from A to Z, a count of 10, and it fits on one page.</p>"},
            {"type": "quiz", "ask": "A helper adds new sign-ups every day. What do you make for this job?", "options": ["A form", "A report", "A PDF", "A backup"], "answer": 0,
             "explain": "You type in a form. You read a report or a PDF, and a backup is a safe copy.", "pos": 2},
            {"type": "learn", "title": "Keep a safe copy",
             "html": "<p>A computer can break. Somebody can delete the wrong table. So make a backup of the whole file.</p><!--term--><p>Keep the backup in another place, such as a USB drive or a different computer. If the backup is on the same computer and the computer breaks, you lose both.</p><!--term-->"
                     "<p>To restore the database, close Access. Give the damaged file a different name. Then give the backup the old name.</p>",
             "terms": [term("Back Up Database"), term("Restore")], "image": img("back-up-and-restore"),
             "access": BACKUP, "cheat": [{"code": "Form", "say": "To type records"}, {"code": "Report", "say": "To read or print"}, {"code": "Back Up Database", "say": "A copy of the file, with the date in its name"}, {"code": "Restore", "say": "Use the backup in place of the damaged file"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You make a backup on Monday. On Tuesday, you add 5 records. On Wednesday, the file is damaged and you restore the backup. What happened to the 5 records?", "options": ["They are not in the backup", "They are in the backup too", "They are in the Navigation Pane", "Access adds them by itself"], "answer": 0,
             "explain": "A backup has only what was there when you made it. That is why you back up often.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about backups.", "code": ["A backup is a [[copy]]", "of the whole database.", "Access puts the [[date]]", "in the file name.", "Keep the backup in", "[[another]] place."], "extra": ["password", "the same"],
             "explain": "The date shows you which backup is the newest."},
            {"type": "code", "title": "Find the mistake: a report that is not ready",
             "html": "<p>Use the checklist on this report. It has two mistakes:</p><ul><li>The title is still <strong>Report1</strong>. It should be <strong>Sign-up list</strong>.</li><li>You cannot read all the words in one column.</li></ul><p>Mend them in Layout View and <strong>save</strong> the report.</p>",
             "base": club(query=True, report=True, queries=[SIGNUP_LIST], reports=[R.report("Helper list", ["WalkName", {"width": 5}], "WalkerName", "SignupDate", of="Sign-up list", title="Report1", sort=[["WalkName"]], view="layout")], open="Helper list"), "hint": "Double-click the title to change it. Make the column WalkName wider, for example 14.",
             "checks": [R.titled("Sign-up list", "Helper list"), R.wide("WalkName", "WalkerName", "SignupDate", name="Helper list"), chk("report_fits", "All the columns fit across one page", "The report is {got}. Make a column narrower.", name="Helper list"), R.saved("Helper list")],
             "solution": ["Report title: Sign-up list", "Column WalkName: Width = 14", "[Save Helper list]"]},
            {"type": "code", "title": "Your turn: a form and a report",
             "html": "<p>Make a form and a report for the helpers.</p><ol><li>Use the <strong>Form Wizard</strong> with the table <strong>Signups</strong>. Take <strong>WalkID</strong>, <strong>WalkerName</strong>, <strong>SignupDate</strong> and <strong>Paid</strong>, <strong>Columnar</strong>. The title is <strong>Sign-up form</strong>.</li>"
                     "<li>Use the form to add a sign-up: WalkID <strong>6</strong>, <strong>Hugo Berg</strong>, <strong>16-May-2026</strong>, paid.</li><li>Use the <strong>Report Wizard</strong> with the query <strong>Sign-up list</strong>. Take all three fields, and sort by <strong>WalkName</strong>. The title is <strong>Walkers</strong>.</li></ol>",
             "base": club(query=True, form=True, report=True, queries=[SIGNUP_LIST]), "hint": "In the form, click New first. Then type the four facts and tick Paid. In the Report Wizard, choose the query Sign-up list, not a table.",
             "checks": [F.saved("Sign-up form"), F.on_form("WalkID", "WalkerName", "SignupDate", "Paid", name="Sign-up form"), F.looks("columnar", "Sign-up form"), chk("record", "Hugo Berg is signed up for walk 6, and has paid", "Check the sign-up of Hugo Berg. Wrong or missing: {got}.", table="Signups", find={"WalkerName": "Hugo Berg"}, is_={"WalkID": 6, "SignupDate": "2026-05-16", "Paid": True}), same("Signups", "SignupID"),
                        R.saved("Walkers"), chk("report_of", "The report gets its data from the query Sign-up list", "The data should come from the query Sign-up list. Now it comes from {got}.", name="Walkers", is_="Sign-up list"), R.on_report("WalkName", "WalkerName", "SignupDate", name="Walkers"), R.by(("WalkName", "WalkName"), name="Walkers")],
             "solution": ["[Form Wizard: Signups; WalkID, WalkerName, SignupDate, Paid; Columnar; Sign-up form]", "New record: WalkID = 6, WalkerName = Hugo Berg, SignupDate = 16-May-2026, Paid = Yes", "[Report Wizard: Sign-up list; WalkName, WalkerName, SignupDate; Sort = WalkName; Portrait; Walkers]"]},
        ]})

    # ---------- Lesson 5 ----------
    qz = lambda ask, options, explain, pos=None: {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **({} if pos is None else {"pos": pos})}
    out.append({
        "id": "section-10-final-quiz-and-project", "title": "Final Quiz and Project",
        "summary": "Ten questions about the whole course, and then your final project: a database for a toy library.",
        "certificate": True, "certificate_text": "and built a database with two linked tables, queries, a form and a report.",
        "steps": [
            {"type": "learn", "title": "A whole database, step by step",
             "html": "<p>You know all the parts now. This is how they fit together:</p><ul><li><strong>Plan:</strong> the purpose, the questions, the tables and the keys.</li><li><strong>Build:</strong> the tables, the rules and the relationship.</li><li><strong>Test:</strong> with good and bad values.</li><li><strong>Ask:</strong> with queries.</li><li><strong>Show:</strong> with a form and a report.</li><li><strong>Protect:</strong> with a backup.</li></ul>"
                     "<p>First there are ten questions about the whole course. Then comes the project.</p>", "image": img("a-whole-database-step-by-step")},
            qz("In a table of toys, what is one record?", ["All the facts about one toy", "The names of all the toys", "The word at the top of a column", "The whole table"], "A record is a row. It holds all the facts about one thing.", 2),
            qz("Which data type is best for a phone number such as 0555 0134?", ["Short Text", "Number", "Currency", "Yes/No"], "A Number field loses the 0 at the start. You never do maths with a phone number.", 0),
            {"type": "quiz", "ask": "True or false? A validation rule can make sure that every value is true.", "options": ["True", "False"], "answer": 1, "explain": "A rule can only test if a value is allowed. The age 5 passes the rule, even when the toy is for children of 8."},
            qz("Some records are missing from a table that you just opened. What do you look for first?", ["A filter", "A primary key", "A report", "A new record row"], "A filter hides records. Clear it to see them all again.", 1),
            qz("You want the toys that are puzzles and are for age 3 or under. Where do the two rules go?", ["In the same row of the grid", "In the row or, under each other", "In the Show row", "In two different queries"], "Rules in the same row are joined with AND, so a toy must pass both.", 3),
            qz("Which criteria find every name that starts with B?", ["Like \"B*\"", "Like \"*B\"", "= \"B\"", "Not \"B\""], "The * stands for any characters after the B.", 0),
            qz("Which criteria find records with an empty field?", ["Is Null", "Not", "= 0", "Like \"*\""], "Is Null finds a field with nothing in it. A 0 is a value, so it is not empty.", 2),
            {"type": "quiz", "ask": "True or false? When you change data in a form, the data in the table changes too.", "options": ["True", "False"], "answer": 0, "explain": "The form has no data of its own. It shows the records of the table."},
            qz("One toy can have many loans. Where does the foreign key go?", ["In the table Loans", "In the table Toys", "In both tables", "In the query"], "The foreign key goes in the table on the many side. Each loan has the number of one toy.", 1),
            qz("Referential integrity is on. What does Access stop?", ["A loan for a toy that is not there", "Two loans for the same toy", "A toy with no loans", "A query on two tables"], "Every foreign key needs a match in the other table. Two loans for one toy, and a toy with no loans, are fine.", 3),
            {"type": "fill", "ask": "Which object do you use for each job?", "code": ["Keep the data: a [[table]]", "Ask a question: a [[query]]", "Type a new loan: a [[form]]", "Print a list: a [[report]]"], "extra": ["backup", "label"], "explain": "These are the four objects of this course."},
            PART1, PART2, PART3,
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now do the project in the real program. You need a Windows computer with Access. If you do not have one, go on to the next step. You get your certificate without it.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-toy-library</strong>.</p><p>The file has both tables with their records. They have no keys, no rules and no relationship.</p>"
                     "<p><strong>Part 1: build</strong></p><ol><li>In <strong>Toys</strong>, the age of the Farm Puzzle is wrong. Type <strong>3</strong>.</li><li>In Design View, make <strong>ToyID</strong> the primary key of <strong>Toys</strong>. Set <strong>ToyName</strong> to Required.</li><li>Give <strong>Kind</strong> a list with the <strong>Lookup Wizard</strong>: Building, Pretend, Puzzle and Vehicle. Tick <strong>Limit To List</strong>.</li><li>Give <strong>MinAge</strong> the rule <strong>Between 0 And 12</strong> and a message. Save the table.</li>"
                     "<li>Make <strong>LoanID</strong> the primary key of <strong>Loans</strong>. Save the table, and <strong>close both tables</strong>.</li><li>Choose <strong>Database Tools</strong> &gt; <strong>Relationships</strong>. Link ToyID to ToyID, with <strong>Enforce Referential Integrity</strong>.</li></ol>"
                     "<p><strong>Part 2: ask</strong></p><ol><li>Make the three queries of the project: <strong>Toys for under fives</strong>, <strong>Building or puzzle</strong> and <strong>Not back yet</strong>.</li><li>Do they find 7, 5 and 6 records?</li></ol>"
                     "<p><strong>Part 3: show and protect</strong></p><ol><li>Make the form <strong>Loan form</strong> with the title <strong>Borrow a toy</strong>. Add the loan of <strong>Mia Long</strong>: ToyID 7, 11-Apr-2026, not returned.</li><li>Make the report <strong>Toys to bring back</strong> from the query <strong>Not back yet</strong>, with a count. If the wizard asks how you want to view your data, choose <strong>by Loans</strong>. Save the report as a PDF.</li><li>Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Back Up Database</strong>. Look at the name of the backup.</li></ol>"
                     "<p>There are two model answers. The .accdb file has the finished tables and the relationship. The PDF shows the queries, the form and the report.</p>"},
            {"type": "learn", "title": "Now make your own database",
             "html": "<p>Make a database for something that <strong>you</strong> know: a collection, a club, a sports team or a small shop. This page cannot check it, so use the checklist:</p>"
                     "<ul><li>I wrote down the purpose and three questions.</li><li>I have two tables, and each one is about one kind of thing.</li><li>Each table has a primary key, and each field holds one fact.</li><li>Important fields are required, and I have a rule with a clear message.</li><li>I tested the rules with a good value and a bad value.</li><li>The tables are linked, with referential integrity.</li><li>I have three queries, and I worked out one answer myself.</li><li>I have a form with a clear title, and a report that fits on the page.</li><li>I made a backup and keep it in another place.</li></ul>"
                     "<p>Is the database about real people? Ask them first, keep only the facts that you need, and do not share the file.</p>"},
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now plan, build and use a whole database. Choose what to learn next:</p>"
                     "<ul><li><a href=\"../sql-course/index.html\"><strong>SQL Basic</strong></a>: ask a database questions by typing code. You know tables, records and keys already.</li><li><a href=\"../excel-course/index.html\"><strong>Excel Basic</strong></a>: spreadsheets for beginners. Add up numbers and make charts.</li>"
                     "<li><a href=\"../word-course/index.html\"><strong>Word Basic</strong></a>: letters, guides and reports.</li><li><a href=\"../powerpoint-course/index.html\"><strong>PowerPoint Basic</strong></a>: plan and give a talk.</li><li><strong>Access Intermediate (for IGCSE ICT):</strong> coming soon.</li></ul>"
                     "<p>Click <strong>Finish lesson</strong> to get your certificate.</p>"},
        ]})
    return out


# ---------- The project ----------
TF = [["ToyID", "auto"], ["ToyName", "text"], ["Kind", "text"], ["MinAge", "number"], ["WeeklyFee", "money"]]
TOY = [[1, "Wooden Train", "Vehicle", 3, 2], [2, "Rainbow Blocks", "Building", 2, 1.5], [3, "Pirate Ship", "Pretend", 4, 2.5], [4, "Farm Puzzle", "Puzzle", 3, 1], [5, "Marble Run", "Building", 5, 3],
       [6, "Doctor Set", "Pretend", 3, 1.5], [7, "Space Puzzle", "Puzzle", 6, 1], [8, "Fire Engine", "Vehicle", 2, 2], [9, "Robot Kit", "Building", 8, 3.5], [10, "Tea Set", "Pretend", 3, 1]]
WRONG = [[*r[:3], 30, r[4]] if r[1] == "Farm Puzzle" else r for r in TOY]
KINDS = ["Building", "Pretend", "Puzzle", "Vehicle"]
TOY_DONE = [TF[0], ["ToyName", "text", {"required": True}], ["Kind", "text", {"list": KINDS, "only": True}], ["MinAge", "number", {"rule": "Between 0 And 12", "message": "Type an age from 0 to 12."}], TF[4]]
LF = [["LoanID", "auto"], ["ToyID", "number"], ["Borrower", "text"], ["LoanDate", "date"], ["Returned", "yesno"]]
LOAN = [[1, 3, "Nora Blake", "2026-03-02", True], [2, 1, "Sam Reed", "2026-03-02", True], [3, 5, "Ivy Chan", "2026-03-04", False], [4, 8, "Omar Aziz", "2026-03-07", True], [5, 4, "Lena Fox", "2026-03-07", False], [6, 1, "Tom Hale", "2026-03-14", False],
        [7, 2, "Nora Blake", "2026-03-14", True], [8, 6, "Ben Ward", "2026-03-21", False], [9, 3, "Kim Lee", "2026-03-21", True], [10, 8, "Ivy Chan", "2026-04-01", False], [11, 10, "Paul Dean", "2026-04-04", True], [12, 3, "Sam Reed", "2026-04-04", False]]
NEW_LOAN = [13, 7, "Mia Long", "2026-04-11", False]
TOY_LINK = ["Toys", "ToyID", "Loans", "ToyID", True]
LO = {"table": "Loans"}
UNDER = q("Toys for under fives", ["ToyName", {"sort": "Ascending"}], ["MinAge", {"criteria": "<5"}], of="Toys")
EITHER = q("Building or puzzle", "ToyName", ["Kind", {"criteria": '"Building"', "or": '"Puzzle"'}], of="Toys")
BACK = query("Not back yet", ["ToyName"], ["Borrower", LO], ["LoanDate", {**LO, "sort": "Ascending"}], ["Returned", {**LO, "criteria": "No", "show": False}], of=("Toys", "Loans"))
LOAN_FORM = F.form("Loan form", "ToyID", "Borrower", "LoanDate", "Returned", of="Loans", title="Borrow a toy", layout="columnar")
BACK_REPORT = R.report("Toys to bring back", "ToyName", "Borrower", "LoanDate", of="Not back yet", title="Toys to bring back", sort=[["LoanDate"]], totals=[["ToyName", "Count Records"]])
# For the files. In the practice file, the two numbers are AutoNumber already (Access cannot change a filled field to AutoNumber), but there is no primary key
TOYS_PLAIN, LOANS_PLAIN = table("Toys", TF, *WRONG, key=""), table("Loans", LF, *LOAN, key="")
TOYS_DONE, LOANS = table("Toys", TOY_DONE, *TOY), table("Loans", LF, *LOAN)
LOANS_DONE = table("Loans", LF, *LOAN, NEW_LOAN)


def library(*tables, **kw):
    return {"file": "toy-library", "tables": list(tables or (TOYS_DONE, LOANS)), "relate": True, "relations": [TOY_LINK], "query": True, "open": "", **kw}


def finds_toys(label, name, where, also):
    return finds(f"{name}: {label}", name, where, also)


BY = ("ToyID", "ToyID")
PART1 = {"type": "code", "project": True, "title": "Project part 1: build",
         "html": "<p>A small toy library lends toys to families. The helpers want to know which toys they have, who borrowed them, and what is not back yet. The table <strong>Toys</strong> is there. The table for the loans is missing.</p>"
                 "<ol><li>In <strong>Toys</strong>, the <strong>Farm Puzzle</strong> has the age 30. Change <strong>MinAge</strong> to <strong>3</strong>.</li>"
                 "<li>In Design View, set <strong>ToyName</strong> to <strong>Required</strong>. Give <strong>Kind</strong> a drop-down list with <strong>Building</strong>, <strong>Pretend</strong>, <strong>Puzzle</strong> and <strong>Vehicle</strong>, with <strong>Limit to List</strong>.</li>"
                 "<li>Give <strong>MinAge</strong> a rule that lets in <strong>0 to 12</strong> only, and a message with both numbers. Save the table.</li>"
                 "<li>Make a new table with the fields <strong>LoanID</strong> (AutoNumber), <strong>ToyID</strong> (Number), <strong>Borrower</strong> (Short Text), <strong>LoanDate</strong> (Date/Time) and <strong>Returned</strong> (Yes/No). <strong>LoanID</strong> is the primary key. Save it as <strong>Loans</strong>.</li>"
                 "<li>Link <strong>Toys</strong> to <strong>Loans</strong>, with <strong>Enforce Referential Integrity</strong>.</li>"
                 "<li>Add the first loan: <strong>Nora Blake</strong> borrowed toy <strong>3</strong> on <strong>2-Mar-2026</strong>. It is not back yet.</li></ol>",
         "base": {"file": "toy-library", "tables": [table("Toys", TF, *WRONG)], "create": True, "design": True, "rules": True, "relate": True, "open": "Toys"},
         "hint": "Do the jobs in this order. Mend the age before you make the rule. The Lookup Wizard is in the list of data types. In the Relationships window, drag ToyID from Toys onto ToyID in Loans.",
         "checks": [chk("record", "The Farm Puzzle is for age 3", "Farm Puzzle: MinAge should be 3. Now it is: {got}.", table="Toys", find={"ToyName": "Farm Puzzle"}, is_={"MinAge": 3}), same("Toys", "ToyID", 4),
                    field("ToyName", "ToyName is required", "ToyName should have Required = Yes.", "Toys", is_={"required": True}), field("Kind", "Kind has the list with four kinds, limited to the list", "Kind needs a list with Building, Pretend, Puzzle and Vehicle, and Limit to List.", "Toys", is_={"list": KINDS, "only": True}),
                    field("MinAge", "The rule of MinAge lets in 0 to 12 only", "MinAge should have a rule that lets in 0 to 12 only.", "Toys", is_={"rule": {"pass": [0, 3, 12], "stop": [-1, 13, 30]}}), field("MinAge", "MinAge has a message with the numbers 0 and 12", "MinAge needs a Validation Text with 0 and 12 in it.", "Toys", is_={"message": ["0", "12"]}),
                    chk("object_saved", "There is a table called Loans", "Save your new table with the name Loans. Now it is {got}.", name="Loans"), field("LoanID", "LoanID is an AutoNumber", "Loans needs the field LoanID, AutoNumber.", "Loans", is_={"type": "auto"}), chk("primary_key", "LoanID is the primary key of Loans", "The primary key of Loans should be LoanID. Now it is: {got}.", table="Loans", name="LoanID"),
                    field("ToyID", "ToyID in Loans is a Number, Long Integer", "Loans needs the field ToyID, a Number with the size Long Integer.", "Loans", is_={"type": "number", "size": "Long Integer"}), field("Borrower", "Borrower is Short Text", "Loans needs the field Borrower, Short Text.", "Loans", is_={"type": "text"}),
                    field("LoanDate", "LoanDate is Date/Time", "Loans needs the field LoanDate, Date/Time.", "Loans", is_={"type": "date"}), field("Returned", "Returned is Yes/No", "Loans needs the field Returned, Yes/No.", "Loans", is_={"type": "yesno"}), linked("Toys", "Loans", BY), linked("Toys", "Loans", BY, rule=True),
                    chk("record", "The loan of Nora Blake is there", "Check the loan of Nora Blake: toy 3, 2-Mar-2026, not returned. Wrong or missing: {got}.", table="Loans", find={"Borrower": "Nora Blake"}, is_={"ToyID": 3, "LoanDate": "2026-03-02", "Returned": False})],
         "solution": ["Record 4 (Farm Puzzle): MinAge = 3", "[Open Toys in Design View]", "Field ToyName: Required = Yes", "Field Kind: List = Building; Pretend; Puzzle; Vehicle, Limit to List = Yes", "Field MinAge: Validation Rule = Between 0 And 12, Validation Text = Type an age from 0 to 12.", "[Save Toys]", "[Close Toys]",
                      "[Create a table in Design View]", "New field: Field Name = LoanID, Data Type = AutoNumber", "New field: Field Name = ToyID, Data Type = Number", "New field: Field Name = Borrower, Data Type = Short Text", "New field: Field Name = LoanDate, Data Type = Date/Time", "New field: Field Name = Returned, Data Type = Yes/No", "[Primary Key: LoanID]", "[Save Table1 as Loans]", "[Go to Datasheet View]", "[Close Loans]",
                      "[Open Relationships]", "[Add table Toys]", "[Add table Loans]", "[Link Toys.ToyID to Loans.ToyID, Enforce Referential Integrity]", "[Open Loans]", "New record: ToyID = 3, Borrower = Nora Blake, LoanDate = 2-Mar-2026, Returned = No"]}
PART2 = {"type": "code", "project": True, "title": "Project part 2: ask",
         "html": "<p>The tables are finished, and there are 12 loans now. The helpers have three questions. Make a query for each one.</p>"
                 "<ol><li><strong>Which toys are for children under 5?</strong> Show <strong>ToyName</strong> and <strong>MinAge</strong>, with a MinAge <strong>less than 5</strong>. Sort by <strong>ToyName</strong>, Ascending. Save it as <strong>Toys for under fives</strong>.</li>"
                 "<li><strong>Which toys are for building, or are a puzzle?</strong> Show <strong>ToyName</strong> and <strong>Kind</strong>. Save it as <strong>Building or puzzle</strong>.</li>"
                 "<li><strong>Which toys are not back yet, and who has them?</strong> Use both tables. Show <strong>ToyName</strong>, <strong>Borrower</strong> and <strong>LoanDate</strong>. Use <strong>Returned</strong> for the criteria, but do not show it. Sort by <strong>LoanDate</strong>, Ascending. Save it as <strong>Not back yet</strong>.</li></ol>",
         "base": library(), "hint": "Work out each answer in the tables first: you should find 7, 5 and 6 records. In the second query, type Puzzle in the row or. In the third one, type No under Returned and take away its tick in Show.",
         "checks": [saved(UNDER["name"]), shows("ToyName", "MinAge", name=UNDER["name"]), finds_toys("the toys with a MinAge less than 5", UNDER["name"], {"MinAge": "<5"}, [[11, "Farm Animals", "Pretend", 5, 1], [12, "Shape Box", "Puzzle", 1, 1]]), ordered(UNDER["name"], "ToyName", "ToyName, Ascending"),
                    saved(EITHER["name"]), shows("ToyName", "Kind", name=EITHER["name"]), finds_toys("the building toys and the puzzles", EITHER["name"], [{"Kind": '"Building"'}, {"Kind": '"Puzzle"'}], [[11, "Farm Animals", "Pretend", 5, 1], [12, "Shape Box", "Puzzle", 1, 1]]),
                    saved(BACK["name"]), from_both("Toys", "Loans", name=BACK["name"]), shows("ToyName", "Borrower", "LoanDate", name=BACK["name"]), finds_toys("the loans that are not returned", BACK["name"], {"Returned": "No"}, {"Loans": [[13, 9, "Ada Moss", "2026-04-10", False], [14, 7, "Leo Park", "2026-04-10", True]]}), ordered(BACK["name"], "LoanDate", "LoanDate, Ascending")],
         "solution": ["[Create a query in Design View]", "[Add table Toys]", "[Add field ToyName]", "[Add field MinAge]", "Column ToyName: Sort = Ascending", "Column MinAge: Criteria = <5", "[Save Query1 as Toys for under fives]", "[Close Toys for under fives]",
                      "[Create a query in Design View]", "[Add table Toys]", "[Add field ToyName]", "[Add field Kind]", "Column Kind: Criteria = Building, or = Puzzle", "[Save Query1 as Building or puzzle]", "[Close Building or puzzle]",
                      "[Create a query in Design View]", "[Add table Toys]", "[Add table Loans]", "[Add field ToyName]", "[Add field Borrower]", "[Add field LoanDate]", "[Add field Returned]", "Column LoanDate: Sort = Ascending", "Column Returned: Criteria = No, Show = No", "[Save Query1 as Not back yet]"]}
PART3 = {"type": "code", "project": True, "title": "Project part 3: show",
         "html": "<p>Now make a form and a report, so that the helpers do not have to work in the tables.</p>"
                 "<ol><li>Make a form for the table <strong>Loans</strong> with <strong>ToyID</strong>, <strong>Borrower</strong>, <strong>LoanDate</strong> and <strong>Returned</strong>. Leave out LoanID. Save it as <strong>Loan form</strong>.</li><li>Change the title at the top of the form to <strong>Borrow a toy</strong>, and save the form again.</li>"
                 "<li>Use the form to add a loan: toy <strong>7</strong>, <strong>Mia Long</strong>, <strong>11-Apr-2026</strong>, not returned.</li>"
                 "<li>Make a report from the query <strong>Not back yet</strong> with all three fields, sorted by <strong>LoanDate</strong>. Save it as <strong>Toys to bring back</strong>.</li><li>Add a <strong>count</strong> of the records. Check that you can read everything and that it fits on one page. Save the report.</li>"
                 "<li>Make a <strong>PDF</strong> of the report with the name <strong>toys-to-bring-back</strong>.</li></ol>",
         "base": library(form=True, report=True, queries=[BACK]), "hint": "The Form Wizard and the Report Wizard are the quickest way. Change the title and add the count in Layout View. If you change the report after you make the PDF, make the PDF again.",
         "checks": [F.saved("Loan form"), F.on_form("ToyID", "Borrower", "LoanDate", "Returned", name="Loan form"), F.titled("Borrow a toy", "Loan form"), chk("record", "The loan of Mia Long is there", "Check the loan of Mia Long: toy 7, 11-Apr-2026, not returned. Wrong or missing: {got}.", table="Loans", find={"Borrower": "Mia Long"}, is_={"ToyID": 7, "LoanDate": "2026-04-11", "Returned": False}), same("Loans", "LoanID"),
                    R.saved("Toys to bring back"), chk("report_of", "The report gets its data from the query Not back yet", "The data should come from the query Not back yet. Now it comes from {got}.", name="Toys to bring back", is_="Not back yet"), R.on_report("ToyName", "Borrower", "LoanDate", name="Toys to bring back"), R.by(("LoanDate", "LoanDate"), name="Toys to bring back"), R.total("Count Records", name="Toys to bring back"),
                    R.wide("ToyName", "Borrower", "LoanDate", name="Toys to bring back"), chk("report_fits", "All the columns fit across one page", "The report is {got}. Make a column narrower.", name="Toys to bring back"), chk("report_pdf", "There is a PDF with the name toys-to-bring-back", "There should be a PDF of this report with the name toys-to-bring-back. Now there is {got}.", name="toys-to-bring-back", of="Toys to bring back")],
         "solution": ["[Form Wizard: Loans; ToyID, Borrower, LoanDate, Returned; Columnar; Loan form]", "[Go to Layout View]", "Form title: Borrow a toy", "[Save Loan form]", "[Go to Form View]", "New record: ToyID = 7, Borrower = Mia Long, LoanDate = 11-Apr-2026, Returned = No",
                      "[Report Wizard: Not back yet; ToyName, Borrower, LoanDate; Sort = LoanDate; Portrait; Toys to bring back]", "[Go to Layout View]", "[Total ToyName: Count Records]", "[Save Toys to bring back]", "[Go to Print Preview]", "[Publish PDF: toys-to-bring-back]"]}

if __name__ == "__main__":
    data = lessons()
    (PC / "section-10.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-10.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
