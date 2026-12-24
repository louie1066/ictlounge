"""Builds content/access-course/section-9.json (Access Basic, Section 9 Two Tables). Run: python3 scripts/make_access_section9.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes9.py. Practice files: scripts/make_access_practice.py and make_access_answer_pdf.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Relationships).
Checked on 24 Dec 2026 against Microsoft support: Create, edit or delete a relationship (Database Tools > Relationships, Add Tables, drag the primary key onto the foreign key, Edit Relationships,
Enforce Referential Integrity, Create; the same data type, or AutoNumber with Number, Long Integer; the names can be different; 1 and the sign for many only with referential integrity),
Guide to table relationships (one to many, orphan records), Join tables and queries (the join line comes from the relationship; only records that match).
Not sure (claude/access-course-checks-for-mark.md): the exact messages, an empty foreign key, and if both tables must be closed first."""
import json

from make_access_section1 import PC, base, chk, img, rec, rest, table
from make_access_section7 import A as ALL_A

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Repeated data": "The same fact typed in more than one record.",
    "Inconsistent data": "Facts that do not agree, such as Misty with the age 2 in one record and 3 in another.",
    "Foreign key": "A field that holds the primary key of a record in another table.",
    "Long Integer": "The Field Size a foreign key needs when it links to an AutoNumber.",
    "Relationship": "A link between two tables, made with a primary key and a foreign key.",
    "One to many": "One record in the first table can match many records in the second table.",
    "Relationships window": "The place where you link tables. It shows each table as a box, with lines between them.",
    "Edit Relationships": "The box that opens when you drag one key onto the other. It shows which two fields will be linked.",
    "Referential integrity": "A rule that keeps two tables in step. Every foreign key you type must have a match in the other table.",
    "Orphan record": "A record with a foreign key that has no match, such as a visit for an animal that is not there.",
    "1 and \u221e": "The marks on a relationship line when referential integrity is on. 1 is the \u201cone\u201d side and \u221e is the \u201cmany\u201d side.",
    "Join line": "The line between two tables in a query. It shows which fields must match.",
    "Table row": "The row of the design grid that shows which table each field comes from.",
    "Matching records": "Records from two tables that have the same key value.",
}
REM = {
    1: ["Type each fact once.", "Keep facts about animals in one table and facts about visits in another."],
    2: ["The two key fields can have different names, but they must hold the same kind of data.", "Link an AutoNumber to a Number field."],
    3: ["The foreign key goes in the table on the \u201cmany\u201d side.", "The same value can be there many times."],
    4: ["Click Database Tools &gt; Relationships.", "Drag the primary key onto the foreign key, then click Create."],
    5: ["Add the animal first, then its visits.", "Access will not delete an animal that still has visits."],
    6: ["A query on two tables shows only the records that match.", "An animal with no visits is not in the result."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
TWO = {"mouse": "double-click each table in the Navigation Pane. Each one opens in its own tab.", "note": "Click a tab to go from one table to the other."}
SIZE = {"path": "Home > View > Design View", "mouse": "click the foreign key field. Its <strong>Field Size</strong> is under the list of fields.", "note": "A new Number field is a Long Integer already. Save the design with <kbd>Ctrl</kbd> + <kbd>S</kbd>."}
MANY = {"path": "Home > Ascending", "mouse": "click a value in AnimalID first. Then all the visits of one animal are together.", "note": "A sort only changes the order. The records stay the same."}
REL = {"path": "Database Tools > Relationships", "mouse": "drag the primary key of one table onto the foreign key of the other table.", "note": "Close both tables first: Access cannot change a table that is open. Is a table missing? Click <strong>Add Tables</strong> on the <strong>Relationships Design</strong> tab. Is a line missing? Click <strong>All Relationships</strong>."}
RULE = {"path": "Relationships Design > Edit Relationships", "mouse": "click the line first, or double-click it. Then tick <strong>Enforce Referential Integrity</strong> and click OK.", "note": "There are two more boxes under it, and their names start with <strong>Cascade</strong>. Leave them empty. To delete a relationship, click its line and press <kbd>Delete</kbd>."}
QRY = {"path": "Create > Query Design", "mouse": "add both tables. The join line comes by itself. Then double-click the fields that you need.", "note": "In Access, the names in the Field list start with the name of the table, such as Animals.AnimalName."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"]]
A = [r[:4] for r in ALL_A]
VF = [["VisitID", "auto"], ["AnimalID", "number"], ["VisitDate", "date"], ["Reason", "text"], ["Cost", "money"]]
V = [[1, 2, "2026-02-03", "Check-up", 30], [2, 4, "2026-02-10", "Sore paw", 45], [3, 1, "2026-03-09", "Vaccination", 25], [4, 3, "2026-03-20", "Long teeth", 40], [5, 2, "2026-03-24", "Vaccination", 25], [6, 4, "2026-03-31", "Check-up", 30],
     [7, 6, "2026-04-02", "Check-up", 30], [8, 1, "2026-04-14", "Check-up", 30], [9, 6, "2026-04-21", "Long teeth", 40], [10, 4, "2026-05-05", "Vaccination", 25], [11, 8, "2026-05-12", "Sore paw", 45], [12, 2, "2026-05-19", "Check-up", 30]]
LINK = ["Animals", "AnimalID", "Visits", "AnimalID"]
NAME = {r[0]: r for r in A}
BF = [["ListID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["VisitDate", "date"], ["Reason", "text"]]


def rows_with(rows, fields, change):
    names, out = [f[0] for f in fields], [list(r) for r in rows]
    for r in out:
        for f, v in (change or {}).get(r[0], {}).items():
            r[names.index(f)] = v
    return out


def animals(rows=A, change=None, **kw):
    return table("Animals", AF, *rows_with(rows, AF, change), **kw)


def visits(rows=V, change=None, keep=None, **kw):
    at = [i for i, f in enumerate(VF) if not keep or f[0] in keep]
    return table("Visits", [VF[i] for i in at], *[[r[i] for i in at] for r in rows_with(rows, VF, change)], **kw)


def big(n=12, change=None):   # everything in one table, as somebody without a second table would do it
    return table("VisitList", BF, *rows_with([[v[0], *NAME[v[1]][1:4], v[2], v[3]] for v in V[:n]], BF, change))


def two(*tables, on=None, **kw):
    """Animals and Visits. on: None for no relationship, False for one without referential integrity, True for one with it."""
    return base(*(tables or (animals(), visits())), relate=True, **({} if on is None else {"relations": [LINK + [True] * on]}), **{"open": "", **kw})


def linked(one="Animals", many="Visits", by=("AnimalID", "AnimalID"), rule=False):
    if rule:
        return chk("relationship", "Referential integrity is on", f"The link between {one} and {many} is {{got}}. Tick Enforce Referential Integrity.", one=one, many=many, by=list(by), enforced=True)
    return chk("relationship", f"{one}.{by[0]} is linked to {many}.{by[1]}", f"{one}.{by[0]} should be linked to {many}.{by[1]}. Now the link is {{got}}.", one=one, many=many, by=list(by))


def same_as_before(tab, *ids, key="VisitID"):
    return chk("unchanged", f"The other records in {tab} are the same as before", f"Something else changed in {tab} too: look at {{got}}. Click Reset database to start again.", table=tab, **({"except": [{key: i} for i in ids]} if ids else {}))


def visit(label, find, want, fail):
    return chk("record", label, fail + " Wrong or missing: {got}.", table="Visits", find=find, is_=want)


def query(name, *grid, of=("Animals", "Visits"), **kw):
    return {"name": name, "of": list(of), "grid": [list(g) if isinstance(g, (list, tuple)) else [g] for g in grid], **kw}


def words(names):
    return ", ".join(names[:-1]) + " and " + names[-1]


def shows(*fields, name=None):
    return chk("query_fields", f"The result shows {words(fields)}", f"The result should show {words(fields)}, and nothing else. Now it shows: {{got}}.", is_=list(fields), **({"name": name} if name else {}))


def from_both(*tabs, name=None):
    return chk("query_tables", f"The query uses the tables {words(tabs)}", f"The query should use {words(tabs)}. Now it has: {{got}}.", is_=list(tabs), **({"name": name} if name else {}))


def saved(name):
    return chk("query_saved", f"The query is saved with the name {name}", f"There should be a saved query with the name {name}. Now it is: {{got}}.", name=name)


VOL = table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["Phone", "text"]], [1, "Ana", "0555 0101"], [2, "Ben", "0555 0102"], [3, "Cara", "0555 0103"], [4, "Dina", "0555 0104"])
SHIFTS = table("Shifts", [["ShiftID", "auto"], ["VolunteerID", "number"], ["ShiftDay", "text"], ["Hours", "number"]], [1, 2, "Monday", 3], [2, 1, "Monday", 4], [3, 2, "Wednesday", 3], [4, 4, "Friday", 2], [5, 1, "Saturday", 5], [6, 2, "Saturday", 4])
TEXTKEY = [["VisitID", "auto"], ["AnimalID", "text", {"size": 10}], ["VisitDate", "date"], ["Reason", "text"]]
FEW_A, FEW_V = [A[1], A[3], A[6]], [V[0], V[1], V[4]]   # Misty, Rolo and Hazel, and three visits


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "why-one-big-table-causes-problems", "title": "Why One Big Table Causes Problems",
        "summary": "See what goes wrong when you type the same facts again and again, and how a second table helps.",
        "steps": [
            {"type": "learn", "title": "The same facts, again and again",
             "html": "<p>The animals at Willow Lane go to the vet. Somebody put all the visits in one big table. Each visit has the name, the species and the age of the animal too.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Look for <strong>Misty</strong>. In how many records is she?</li><li>Misty has a birthday. She is <strong>3</strong> now. Change her age everywhere.</li></ol>",
             "terms": [term("Repeated data")], "image": img("repeated-data-in-one-table"), "base": base(big()),
             "after": "<p>Misty is in 3 records, so you typed the same age 3 times. Think of an animal with 40 visits!</p>"},
            {"type": "quiz", "ask": "In the big table, which fact is typed again for every visit of Misty?", "options": ["Her species", "The date of the visit", "The reason for the visit", "The ListID"], "answer": 0,
             "explain": "Misty is a cat at every visit, so Cat is repeated data. The date and the reason belong to one visit.", "pos": 2},
            {"type": "learn", "title": "Two tables, each fact once",
             "html": "<p>Repeated data takes time to type. But there is a bigger problem. What if you forget one record?</p><!--term-->"
                     "<p>With two tables, this cannot happen. <strong>Animals</strong> has the facts about each animal. <strong>Visits</strong> has the facts about each visit.</p><p>Try it:</p><ol><li>In <strong>Animals</strong>, change the age of Misty to <strong>3</strong>.</li><li>Open <strong>Visits</strong>. Is there an age to change?</li></ol>",
             "terms": [term("Inconsistent data")], "image": img("facts-that-do-not-agree"), "base": base(animals(), visits(), open="Animals"),
             "after": "<p>You typed the new age only once. Visits has no ages. It has an AnimalID, and in the next lesson you find out why.</p>",
             "access": TWO, "cheat": [{"code": "Repeated data", "say": "The same fact in more than one record"}, {"code": "Two tables", "say": "One for each kind of thing, such as animals and visits"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "This is one big table. Rolo turns 8. You change his age in the first of his records, and then you stop. What is wrong now?", "base": base(big(6)),
             "options": ["Rolo has two different ages", "Rolo has no age", "Rolo is in the table only once", "Nothing is wrong"], "answer": 0, "explain": "One record says 8, and the other one still says 7. That is inconsistent data.", "pos": 1},
            {"type": "fill", "ask": "Complete the sentences about good tables.", "code": ["Type each fact [[once]].", "The same fact in many records", "is [[repeated]] data.", "Facts about animals and facts", "about visits go in [[two]] tables."], "extra": ["twice", "secret"],
             "explain": "Each table is about one kind of thing."},
            {"type": "code", "title": "Find the mistake: how old is Misty?",
             "html": "<p>In this big table, the ages of <strong>Misty</strong> do not agree. The vet looked at her card: she is <strong>2</strong>.</p><p>Find the wrong ages and mend them.</p>",
             "base": base(big(change={5: {"Age": 3}, 12: {"Age": 12}})), "hint": "Look at every record with the name Misty. Two of the three ages are wrong.",
             "checks": [chk("records", "Misty is 2 years old in all her records", "Misty should have the age 2 in 3 records. Now it is right in {got}.", find={"AnimalName": "Misty", "Age": 2}, is_=3),
                        chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}. Press Ctrl + Z to undo, or click Reset database to start again.", **{"except": [{"ListID": 5}, {"ListID": 12}]})],
             "solution": ["Record 5 (Misty): Age = 2", "Record 12 (Misty): Age = 2"]},
            {"type": "code", "title": "Your turn: the right table",
             "html": "<p>Two things happened today. Put each fact in the right table:</p><ul><li><strong>Rolo</strong> had a birthday. He is <strong>8</strong> now.</li><li><strong>Hazel</strong> went to the vet for the first time. Add a visit with AnimalID <strong>7</strong>, VisitDate <strong>26-May-2026</strong>, Reason <strong>Check-up</strong> and Cost <strong>30</strong>.</li></ul>",
             "base": base(animals(), visits(), open="Animals"), "hint": "The age of an animal is in Animals. For the visit, open Visits and click New.",
             "checks": [rec("Rolo", "Age", 8, "Rolo is 8 in the table Animals"), visit("The visit of Hazel is in the table Visits", {"AnimalID": 7}, {"VisitDate": "2026-05-26", "Reason": "Check-up", "Cost": 30}, "Check the new visit: AnimalID 7, 26-May-2026, Check-up, 30."),
                        rest(4, table="Animals"), same_as_before("Visits")],
             "solution": ["Record 4 (Rolo): Age = 8", "[Open Visits]", "New record: AnimalID = 7, VisitDate = 26-May-2026, Reason = Check-up, Cost = 30"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "primary-key-and-foreign-key", "title": "Primary Key and Foreign Key",
        "summary": "Use a number to show which animal a visit is about, and give that number the right data type.",
        "steps": [
            {"type": "learn", "title": "Whose visit is it?",
             "html": "<p>The table Visits has no names. It has the field <strong>AnimalID</strong>. In Animals, AnimalID is the primary key, so each number stands for one animal.</p><!--term-->"
                     "<p>Try it:</p><ol><li>In <strong>Visits</strong>, look at visit <strong>4</strong>. Which AnimalID does it have?</li><li>Open <strong>Animals</strong> and find that number. Who went to the vet?</li></ol>",
             "terms": [term("Foreign key")], "image": img("a-foreign-key-points-to-a-record"), "base": base(animals(), visits(), open="Visits"),
             "after": "<p>Visit 4 has the AnimalID 3, and animal 3 is Pepper the rabbit.</p>"},
            {"type": "quiz", "ask": "Why does Visits have an AnimalID and not a name?", "options": ["Two animals can have the same name", "A name is too long for a table", "Access cannot store names", "Numbers are easier to read"], "answer": 0,
             "explain": "There can be two dogs called Max. They have the same name, but each one has its own AnimalID.", "pos": 0},
            {"type": "learn", "title": "The right kind of field",
             "html": "<p>In Animals, AnimalID is an AutoNumber: Access makes a new number for each animal. In Visits, AnimalID must <strong>not</strong> be an AutoNumber, because <strong>you</strong> type which animal it is. So it is a <strong>Number</strong> field.</p><!--term-->"
                     "<p>Try it: Visits is open in Design View.</p><ol><li>Click the field <strong>VisitID</strong>. Which data type does it have?</li><li>Click <strong>AnimalID</strong>. Look at its data type and its Field Size.</li></ol>",
             "terms": [term("Long Integer")], "image": img("the-two-keys-must-match"), "base": base(animals(), visits(view="design"), design=True, open="Visits"),
             "after": "<p>VisitID is the primary key of Visits, so it is an AutoNumber. AnimalID is a foreign key: a Number with the size Long Integer.</p>",
             "access": SIZE, "cheat": [{"code": "Primary key", "say": "A different value in every record of its own table"}, {"code": "Foreign key", "say": "Holds the primary key of a record in another table"}, {"code": "Long Integer", "say": "The Field Size for a foreign key that links to an AutoNumber"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "Look at the last visit in the table. Which animal is it about?", "base": base(animals(A[:4]), visits(V[:4], keep=["VisitID", "AnimalID", "Reason"])), "options": ["Pepper", "Rolo", "Biscuit", "Misty"], "answer": 0,
             "explain": "The last visit has the AnimalID 3. In Animals, number 3 is Pepper. The 4 beside it is the number of the visit.", "pos": 3},
            {"type": "fill", "ask": "Which key is it?", "code": ["AnimalID in Animals:", "the [[primary]] key", "AnimalID in Visits:", "a [[foreign]] key", "Its data type in Visits:", "[[Number]]"], "extra": ["AutoNumber", "second"],
             "explain": "A foreign key takes its value from the primary key of another table."},
            {"type": "code", "title": "Find the mistake: a key made of text",
             "html": "<p>In this table <strong>Visits</strong>, the foreign key <strong>AnimalID</strong> has the wrong data type. It is <strong>Short Text</strong>, so it does not fit the AutoNumber in Animals.</p><p>Open Visits in Design View. Change the data type to <strong>Number</strong>, with the Field Size <strong>Long Integer</strong>. Then <strong>save</strong> the table.</p>",
             "base": base(animals(), table("Visits", TEXTKEY, *[[v[0], str(v[1]), v[2], v[3]] for v in V]), design=True, open="Visits"), "hint": "Click Design View. Choose Number in the row AnimalID, and look at its Field Size under the list. Then press Ctrl + S.",
             "checks": [chk("field", "AnimalID in Visits is a Number, Long Integer", "AnimalID in Visits should be a Number with the size Long Integer. Now it is: {got}.", table="Visits", name="AnimalID", from_="AnimalID", is_={"type": "number", "size": "Long Integer"}),
                        chk("record", "The visits still have their numbers", "Visit 1 should still have the AnimalID 2. Now it is: {got}.", table="Visits", find={"VisitID": 1}, is_={"AnimalID": "2"})],
             "solution": ["[Open Visits in Design View]", "Field AnimalID: Data Type = Number", "[Save Visits]"]},
            {"type": "code", "title": "Your turn: add the foreign key",
             "html": "<p>This table <strong>Visits</strong> has three visits, but nobody can see which animals they are about.</p><ol><li>In Design View, add the field <strong>AnimalID</strong> with the data type <strong>Number</strong>. <strong>Save</strong> the table.</li><li>Go to Datasheet View and type the numbers. The check-up was for <strong>Misty</strong>, the sore paw for <strong>Rolo</strong>, and the vaccination for <strong>Biscuit</strong>.</li></ol>",
             "base": base(animals(), visits(V[:3], keep=["VisitID", "VisitDate", "Reason"]), design=True, open="Visits"), "hint": "Type AnimalID in the first empty row of Design View. You find the numbers of the animals in the table Animals.",
             "checks": [chk("field", "Visits has the field AnimalID, a Number, Long Integer", "Visits should have a field AnimalID, a Number with the size Long Integer. Now it is: {got}.", table="Visits", name="AnimalID", is_={"type": "number", "size": "Long Integer"})]
                       + [visit(f"Visit {i} is for {n}", {"VisitID": i}, {"AnimalID": k}, f"Visit {i} should have the number of {n}.") for i, n, k in ((1, "Misty", 2), (2, "Rolo", 4), (3, "Biscuit", 1))],
             "solution": ["[Open Visits in Design View]", "New field: Field Name = AnimalID, Data Type = Number", "[Save Visits]", "[Go to Datasheet View]", "Record 1: AnimalID = 2", "Record 2: AnimalID = 4", "Record 3: AnimalID = 1"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "one-to-many", "title": "One to Many",
        "summary": "Learn how one animal can have many visits, and which table gets the foreign key.",
        "steps": [
            {"type": "learn", "title": "One animal, many visits",
             "html": "<p>The two keys can link the two tables.</p><!--term--><p>Rolo has <strong>one</strong> record in Animals. But he can go to the vet many times.</p><!--term-->"
                     "<p>Try it:</p><ol><li>In <strong>Visits</strong>, click a value in <strong>AnimalID</strong> and then click <strong>Ascending</strong>.</li><li>Rolo is number <strong>4</strong>. How many visits does he have?</li><li>Which numbers from 1 to 8 are missing?</li></ol>",
             "terms": [term("Relationship"), term("One to many")], "image": img("one-animal-many-visits"), "base": base(animals(), visits(), sort=True, open="Visits"),
             "after": "<p>Rolo has 3 visits. The numbers 5 and 7 are missing: Clover and Hazel have no visits. That is fine. \u201cMany\u201d can also be one, or none.</p>"},
            {"type": "quiz", "ask": "Which of these is one to many?", "options": ["One class and its students", "One person and their birthday", "One country and its flag", "One book and its first page"], "answer": 0,
             "explain": "One class has many students. A person has only one birthday, a country one flag and a book one first page.", "pos": 1},
            {"type": "learn", "title": "Where does the foreign key go?",
             "html": "<p>Here somebody did it the wrong way round. The visits are fields in the table <strong>Animals</strong>: Visit1, Visit2 and Visit3.</p>"
                     "<p>Try it: Rolo has a new visit, <strong>Sore ear</strong>. Where can you type it?</p>",
             "image": img("where-the-foreign-key-goes"), "base": base(table("Animals", [["AnimalID", "auto"], ["AnimalName", "text"], ["Visit1", "text"], ["Visit2", "text"], ["Visit3", "text"]], [1, "Biscuit", "Vaccination", "Check-up", None], [2, "Misty", "Check-up", "Vaccination", "Check-up"], [3, "Pepper", "Long teeth", None, None], [4, "Rolo", "Sore paw", "Check-up", "Vaccination"])),
             "after": "<p>There is no room for it. With the foreign key in <strong>Visits</strong>, a new visit is only a new record, and there is always room.</p>",
             "access": MANY, "cheat": [{"code": "One to many", "say": "One animal, many visits"}, {"code": "The many side", "say": "The table with the foreign key"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Bruno is animal 8 and has 1 visit. You add 2 more visits for him. How often is the number 8 in each AnimalID field then?", "options": ["Once in Animals, 3 times in Visits", "3 times in Animals, once in Visits", "Once in Animals, once in Visits", "3 times in Animals, 3 times in Visits"], "answer": 0,
             "explain": "Bruno has one record in Animals. Each visit has the number 8, so it is there 3 times in Visits.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about one to many.", "code": ["One animal has [[many]] visits.", "Each visit is for", "[[one]] animal.", "The foreign key goes in", "the table [[Visits]]."], "extra": ["Animals", "no"],
             "explain": "The foreign key goes on the many side."},
            {"type": "code", "title": "Find the mistake: Clover was not there",
             "html": "<p>The table Visits says that <strong>Clover</strong> had a check-up on <strong>2-Apr-2026</strong>. But Clover has never been to the vet. It was <strong>Smudge</strong>.</p><p>Mend the visit, so that it is about Smudge.</p>",
             "base": base(animals(), visits(change={7: {"AnimalID": 5}}), open="Visits"), "hint": "Do not change a name in Animals. Find the visit of 2-Apr-2026 in Visits, and type the AnimalID of Smudge.",
             "checks": [visit("The visit of 2-Apr-2026 is for Smudge", {"VisitID": 7}, {"AnimalID": 6}, "The visit of 2-Apr-2026 should have the number of Smudge."), chk("unchanged", "The animals are the same as before", "Something changed in Animals: look at {got}. Click Reset database to start again.", table="Animals"), same_as_before("Visits", 7)],
             "solution": ["Record 7: AnimalID = 6"]},
            {"type": "code", "title": "Your turn: a goat with two visits",
             "html": "<p>A goat came in last week, and it has been to the vet twice.</p><ol><li>In <strong>Animals</strong>, add <strong>Poppy</strong>, a <strong>Goat</strong>, age <strong>2</strong>. Look at her AnimalID.</li><li>In <strong>Visits</strong>, add her two visits: <strong>20-May-2026</strong>, <strong>Check-up</strong>, <strong>30</strong>, and <strong>27-May-2026</strong>, <strong>Vaccination</strong>, <strong>25</strong>.</li></ol>",
             "base": base(animals(), visits(), open="Animals"), "hint": "Access gives Poppy the number 9. Type 9 in AnimalID in both visits.",
             "checks": [chk("record", "Poppy is in Animals: a goat of 2 years old", "Check the record of Poppy in Animals. Wrong or missing: {got}.", table="Animals", find={"AnimalName": "Poppy"}, is_={"AnimalID": "9", "Species": "Goat", "Age": 2}),
                        chk("records", "Poppy has two visits", "There should be 2 visits with the number of Poppy. Now there are {got}.", table="Visits", find={"AnimalID": 9}, is_=2),
                        visit("The check-up is right", {"VisitDate": "2026-05-20"}, {"AnimalID": 9, "Reason": "Check-up", "Cost": 30}, "Look at the visit of 20-May-2026."), visit("The vaccination is right", {"VisitDate": "2026-05-27"}, {"AnimalID": 9, "Reason": "Vaccination", "Cost": 25}, "Look at the visit of 27-May-2026."), same_as_before("Visits")],
             "solution": ["New record: AnimalName = Poppy, Species = Goat, Age = 2", "[Open Visits]", "New record: AnimalID = 9, VisitDate = 20-May-2026, Reason = Check-up, Cost = 30", "New record: AnimalID = 9, VisitDate = 27-May-2026, Reason = Vaccination, Cost = 25"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "make-a-relationship", "title": "Make a Relationship",
        "summary": "Tell Access which two fields belong together, by dragging one key onto the other.",
        "steps": [
            {"type": "learn", "title": "Open the Relationships window",
             "html": "<p><strong>You</strong> know that the two AnimalID fields belong together. Now you tell Access.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Relationships</strong>.</li><li>Tick <strong>Animals</strong> and <strong>Visits</strong>, and click <strong>Add Selected Tables</strong>.</li><li>Find the primary key in each table. It has a key sign.</li></ol>",
             "terms": [term("Relationships window")], "image": img("the-relationships-window"), "base": two(open="Animals"),
             "after": "<p>There is no line between the tables yet. Access does not know that they belong together.</p>"},
            {"type": "quiz", "ask": "On which tab of Access do you find the button Relationships?", "options": ["Database Tools", "Home", "Create", "External Data"], "answer": 0, "explain": "It is Database Tools > Relationships.", "pos": 0},
            {"type": "learn", "title": "Drag one key onto the other",
             "html": "<p>Now link the tables.</p><!--term--><p>Try it:</p><ol><li>Drag <strong>AnimalID</strong> from Animals onto <strong>AnimalID</strong> in Visits. (On a phone, tap the first field and then the second one.)</li><li>Check the two fields in the box.</li><li>Click <strong>Create</strong>.</li></ol><p>You can also click <strong>Edit Relationships</strong> and choose the two fields from the lists.</p>",
             "terms": [term("Edit Relationships")], "image": img("drag-one-key-onto-the-other"), "base": {**two(open="Relationships"), "relate": ["Animals", "Visits"]},
             "after": "<p>Now a line goes from key to key. You do not need to save it: Access did that when you clicked Create.</p>",
             "access": REL, "cheat": [{"code": "Database Tools > Relationships", "say": "Opens the window where you link tables"}, {"code": "Drag key to key", "say": "Makes a relationship"}, {"code": "Create", "say": "Saves the relationship"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You make a relationship between Animals and Visits. What happens to the records in the two tables?", "options": ["Nothing. They stay the same", "The visits move to Animals", "The animals with no visits are deleted", "The names are copied to Visits"], "answer": 0,
             "explain": "A relationship is only a link. The data stays where it is.", "pos": 3},
            {"type": "fill", "ask": "Put the steps in order.", "code": ["1. Open [[Relationships]].", "2. Add the two [[tables]].", "3. Drag the primary key", "onto the [[foreign]] key.", "4. Click [[Create]]."], "extra": ["records", "Delete"],
             "explain": "Check the two fields before you click Create."},
            {"type": "code", "title": "Find the mistake: the wrong two fields",
             "html": "<p>Ben made a relationship, but he dropped the key on the wrong field. The line goes to <strong>VisitID</strong>. Now visit 1 belongs to animal 1, visit 2 to animal 2, and so on. That makes no sense!</p><p>Change the relationship, so that it links <strong>AnimalID</strong> to <strong>AnimalID</strong>.</p>",
             "base": two(open="Relationships", relations=[["Animals", "AnimalID", "Visits", "VisitID"]]), "hint": "Click the button Edit Relationships. In the second list for Visits, choose AnimalID. Then click OK.",
             "checks": [linked()], "solution": ["[Delete the link Animals to Visits]", "[Link Animals.AnimalID to Visits.AnimalID]"]},
            {"type": "code", "title": "Your turn: volunteers and shifts",
             "html": "<p>A shift is the time when somebody works. One volunteer can have many shifts.</p><p>Link the table <strong>Volunteers</strong> to the table <strong>Shifts</strong>. Look at the fields first: which field is in both tables?</p>",
             "base": base(VOL, SHIFTS, relate=True, open="Volunteers"), "hint": "Click Relationships and add both tables. Drag VolunteerID from Volunteers onto VolunteerID in Shifts, and click Create.",
             "checks": [linked("Volunteers", "Shifts", ("VolunteerID", "VolunteerID"))], "solution": ["[Open Relationships]", "[Add table Volunteers]", "[Add table Shifts]", "[Link Volunteers.VolunteerID to Shifts.VolunteerID]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "referential-integrity", "title": "Referential Integrity",
        "summary": "Switch on the rule that stops visits for animals that are not there.",
        "steps": [
            {"type": "learn", "title": "Switch the rule on",
             "html": "<p>A plain link does not stop mistakes. You can still type a visit for animal <strong>20</strong>, and there is no animal 20.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Edit Relationships</strong>. Tick <strong>Enforce Referential Integrity</strong> and click <strong>OK</strong>. (Enforce means: make sure that everybody follows the rule.)</li><li>Look at the line. What is new?</li></ol><!--term-->",
             "terms": [term("Referential integrity"), term("1 and \u221e")], "image": img("the-signs-on-the-line"), "base": two(on=False, open="Relationships"),
             "after": "<p>The line is thicker, and it has the marks 1 and \u221e. The sign \u221e means \u201cno end\u201d: there can be as many visits as you like.</p>"},
            {"type": "quiz", "ask": "You see 1 beside Animals and \u221e beside Visits. What does that tell you?", "options": ["One animal can have many visits", "One visit can have many animals", "There is only one animal", "The visits never end"], "answer": 0,
             "explain": "1 is the one side and \u221e is the many side.", "pos": 1},
            {"type": "learn", "title": "What Access stops now",
             "html": "<p>The rule stops records that belong to nobody.</p><!--term--><p>Try it:</p><ol><li>In <strong>Visits</strong>, add a visit with the AnimalID <strong>20</strong>. Then click another record. What does Access say?</li><li>Press <kbd>Esc</kbd> (or click <strong>Undo</strong>) until the new record is gone.</li><li>In <strong>Animals</strong>, delete <strong>Rolo</strong>. What happens?</li></ol>",
             "terms": [term("Orphan record")], "image": img("what-referential-integrity-stops"), "base": two(on=True, open="Visits"),
             "after": "<p>Access stops both. Animal 20 is not there, and Rolo still has 3 visits. Without Rolo, his visits would be orphan records.</p>",
             "access": RULE, "cheat": [{"code": "Enforce Referential Integrity", "say": "Every foreign key must have a match"}, {"code": "1 and \u221e", "say": "The one side and the many side"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "Referential integrity is on. Hazel has no visits. You delete her record in Animals. What happens?", "options": ["Access asks you, and then deletes the record", "Access stops you", "Access deletes all the visits too", "Access gives her a visit"], "answer": 0,
             "explain": "No visit needs Hazel, so there is no problem. Access asks first, as it does for every record that you delete.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about the rule.", "code": ["A visit for an animal that is", "not there is an [[orphan]] record.", "Add the [[animal]] first,", "then its [[visits]]."], "extra": ["report", "twin"],
             "explain": "A foreign key needs a match, so the match must be there first."},
            {"type": "code", "title": "Find the mistake: a visit for nobody",
             "html": "<p>Ana wants to switch on referential integrity, but Access says no. One visit has an AnimalID that is not in Animals.</p><ol><li>Find that visit in <strong>Visits</strong>. It was a visit of <strong>Misty</strong>. Type the right number.</li><li>Go back to <strong>Relationships</strong>. Switch on <strong>Enforce Referential Integrity</strong>.</li></ol>",
             "base": two(animals(), visits(change={12: {"AnimalID": 22}}), on=False, sort=True, open="Relationships"), "hint": "There are 8 animals, so look for a number above 8. A sort by AnimalID puts it at the end. Then use Edit Relationships.",
             "checks": [visit("The visit has the number of Misty", {"VisitID": 12}, {"AnimalID": 2}, "Visit 12 should have the number of Misty."), linked(), linked(rule=True), same_as_before("Visits", 12)],
             "solution": ["[Open Visits]", "Record 12: AnimalID = 2", "[Open Relationships]", "[Edit the link Animals to Visits: Enforce Referential Integrity]"]},
            {"type": "code", "title": "Your turn: one leaves, one comes",
             "html": "<p>Referential integrity is on. Do these jobs:</p><ol><li><strong>Clover</strong> now lives on a farm. Delete her record in Animals.</li><li>A new cat came in: <strong>Fern</strong>, a <strong>Cat</strong>, age <strong>1</strong>. Add her to Animals.</li><li>Fern went to the vet on <strong>28-May-2026</strong> for a <strong>Vaccination</strong>. The cost was <strong>25</strong>. Add the visit.</li></ol>",
             "base": two(on=True, open="Animals"), "hint": "Fern gets the number 9. Click another record after you type her age, so that she is saved. Then open Visits.",
             "checks": [chk("records", "Clover is not in Animals any more", "The record of Clover should be gone.", table="Animals", find={"AnimalName": "Clover"}, is_=0), chk("record", "Fern is in Animals: a cat, 1 year old", "Check the record of Fern. Wrong or missing: {got}.", table="Animals", find={"AnimalName": "Fern"}, is_={"Species": "Cat", "Age": 1}),
                        visit("The visit of Fern is in Visits", {"AnimalID": 9}, {"VisitDate": "2026-05-28", "Reason": "Vaccination", "Cost": 25}, "Check the visit of Fern: 28-May-2026, Vaccination, 25."), rest(5, table="Animals"), same_as_before("Visits"), linked(rule=True)],
             "solution": ["Delete record 5 (Clover)", "New record: AnimalName = Fern, Species = Cat, Age = 1", "[Open Visits]", "New record: AnimalID = 9, VisitDate = 28-May-2026, Reason = Vaccination, Cost = 25"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "a-query-on-two-tables", "title": "A Query on Two Tables",
        "summary": "Show names from one table and visits from the other, side by side in one result.",
        "steps": [
            {"type": "learn", "title": "Put the names back",
             "html": "<p>Visits has only numbers, and that is hard to read. A query can take fields from <strong>both</strong> tables.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Query Design</strong>. Tick both tables and click <strong>Add Selected Tables</strong>. Do you see the line?</li><li>Double-click <strong>AnimalName</strong> in Animals. (On a phone, tap it.)</li><li>Double-click <strong>VisitDate</strong> and <strong>Reason</strong> in Visits.</li><li>Click <strong>Run</strong>.</li></ol>",
             "terms": [term("Join line")], "image": img("a-query-on-two-tables"), "base": two(on=True, query=True, open="Visits"),
             "after": "<p>There are 12 records, one for each visit. Each visit has the right name beside it, and nobody had to type the names again.</p>"},
            {"type": "quiz", "ask": "Where does the join line in the query come from?", "options": ["From the relationship between the tables", "From the sort order", "From the names of the animals", "From the Criteria row"], "answer": 0,
             "explain": "You linked the tables in the Relationships window, so Access knows which fields must match.", "pos": 2},
            {"type": "learn", "title": "Which records do you see?",
             "html": "<p>The grid now has a row that you need: it shows where each field comes from.</p><!--term--><p>The query puts records together when their keys match.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Look at the row <strong>Table</strong> in the grid.</li><li>Click <strong>Run</strong>. How often do you see Misty? Can you find <strong>Hazel</strong> or <strong>Clover</strong>?</li><li>Go back to Design View. Type <strong>Check-up</strong> in Criteria under <strong>Reason</strong>, and run the query again.</li></ol>",
             "terms": [term("Table row"), term("Matching records")], "image": img("only-records-that-match"), "base": two(on=True, query=True, queries=[query("Visit list", ["AnimalName", {"sort": "Ascending"}], ["VisitDate", {"table": "Visits"}], ["Reason", {"table": "Visits"}], view="design")], open="Visit list"),
             "after": "<p>Misty is there 3 times, because she has 3 visits. Hazel and Clover have no visits, so they are not there. With the rule, you see 5 check-ups.</p>",
             "access": QRY, "cheat": [{"code": "Two tables in a query", "say": "Fields from both, side by side"}, {"code": "Join line", "say": "Shows which fields must match"}, {"code": "Table row", "say": "Shows where a field comes from"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "A query uses both tables. It shows AnimalName and Reason, with no criteria. How many records are in the result?", "base": base(animals(FEW_A), visits(FEW_V, keep=["VisitID", "AnimalID", "Reason"])), "options": ["3", "4", "6", "9"], "answer": 0,
             "explain": "There are 3 visits, and each one finds its animal: Misty twice and Rolo once. Hazel has no visits, so she is left out.", "pos": 1},
            {"type": "fill", "ask": "Complete the grid of a query on both tables.", "code": ["Field: AnimalName", "Table: [[Animals]]", "Field: Reason", "Table: [[Visits]]", "The line between the tables", "is the [[join]] line."], "extra": ["Queries", "dashed"],
             "explain": "The row Table shows where each field comes from."},
            {"type": "code", "title": "Find the mistake: who is number 4?",
             "html": "<p>The query <strong>Vet costs</strong> shows only numbers. Nobody at the desk knows who animal 4 is.</p><p>Mend the query in Design View:</p><ul><li>add the table <strong>Animals</strong></li><li>put <strong>AnimalName</strong> in the grid, and take <strong>AnimalID</strong> out</li><li><strong>save</strong> the query</li></ul>",
             "base": two(on=True, query=True, queries=[query("Vet costs", "AnimalID", "Reason", "Cost", of=("Visits",))], open="Vet costs"), "hint": "Click Design View, and then Add Tables. Click the grey bar over AnimalID and then Delete Columns. The order of the fields does not matter.",
             "checks": [from_both("Visits", "Animals", name="Vet costs"), shows("AnimalName", "Reason", "Cost", name="Vet costs"), saved("Vet costs")],
             "solution": ["[Open Vet costs in Design View]", "[Add table Animals]", "[Add field AnimalName]", "[Delete column AnimalID]", "[Save Vet costs]"]},
            {"type": "code", "title": "Your turn: all the check-ups",
             "html": "<p>The vet wants a list of the <strong>check-ups</strong>. Make a query on both tables:</p><ul><li>It shows <strong>AnimalName</strong>, <strong>Species</strong> and <strong>VisitDate</strong>.</li><li>Only visits with the Reason <strong>Check-up</strong> are in it. You do not see the Reason.</li><li>It is sorted by <strong>VisitDate</strong>, <strong>Ascending</strong>.</li><li>Save it with the name <strong>Check-ups</strong>.</li></ul>",
             "base": two(on=True, query=True), "hint": "You need four fields in the grid. Type Check-up under Reason and take away its tick in Show.",
             "checks": [saved("Check-ups"), from_both("Animals", "Visits", name="Check-ups"), shows("AnimalName", "Species", "VisitDate", name="Check-ups"),
                        chk("query_records", "The result has the check-ups, and no other visits", "The result should have all the check-ups and no other visits. Now it has {got}.", name="Check-ups", where={"Reason": '"Check-up"'}, also={"Visits": [[13, 8, "2026-06-01", "Check-up", 30], [14, 3, "2026-06-02", "Sore paw", 45]]}),
                        chk("query_sorted", "Sorted by VisitDate, Ascending", "The result should be sorted by VisitDate, Ascending. Now it is {got}.", name="Check-ups", by=[["VisitDate"]])],
             "solution": ["[Create a query in Design View]", "[Add table Animals]", "[Add table Visits]", "[Add field AnimalName]", "[Add field Species]", "[Add field VisitDate]", "[Add field Reason]", 'Column Reason: Criteria = Check-up, Show = No', "Column VisitDate: Sort = Ascending", "[Save Query1 as Check-ups]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-9-quiz-and-project", "title": "Section 9 Quiz and Project",
        "summary": "Check what you know about two tables, then link the cottages and bookings of a holiday company.",
        "steps": [
            {"type": "learn", "title": "Two tables, step by step",
             "html": "<p>Do you have one big table with the same facts again and again? This is how you go from one table to two:</p><ol><li><strong>Split</strong> the facts: a table for each kind of thing.</li><li>Add a <strong>foreign key</strong> on the many side.</li><li><strong>Mend</strong> the data, so that every foreign key has a match.</li><li><strong>Link</strong> the tables in the Relationships window.</li><li>Switch on <strong>referential integrity</strong>.</li><li>Ask questions with a <strong>query</strong> on both tables.</li></ol>",
             "image": img("two-tables-step-by-step"), "base": two(on=True, query=True, open="Relationships"), "after": "<p>Look at the tables and the line once more before you start the quiz.</p>"},
            {"type": "quiz", "ask": "A shop types the address of a customer again for every order. What is that called?", "options": ["Repeated data", "A foreign key", "A join line", "An orphan record"], "answer": 0, "explain": "The address is the same fact in many records. It belongs in a table of customers.", "pos": 1},
            {"type": "quiz", "ask": "One customer can have many orders. Where does the foreign key go?", "options": ["In the table Orders", "In the table Customers", "In both tables", "In a new report"], "answer": 0, "explain": "It goes on the many side. Each order says which customer it is for.", "pos": 3},
            {"type": "quiz", "ask": "The two fields that you link must have the same name.", "options": ["True", "False"], "answer": 1, "explain": "False. The names can be different. The kind of data must be the same."},
            {"type": "quiz", "ask": "The primary key is an AutoNumber. Which data type does the foreign key need?", "options": ["Number", "AutoNumber", "Short Text", "Yes/No"], "answer": 0, "explain": "A Number with the Field Size Long Integer. You type the value yourself, so it cannot be an AutoNumber.", "pos": 0},
            {"type": "quiz", "ask": "Referential integrity is on. You type an order for customer 50, but there is no customer 50. What does Access do?", "options": ["It does not save the order", "It makes a customer 50", "It changes the number to 1", "It deletes the other orders"], "answer": 0, "explain": "The order would be an orphan record. Add the customer first.", "pos": 2},
            {"type": "quiz", "ask": "With referential integrity on, you can delete a customer who still has orders.", "options": ["True", "False"], "answer": 1, "explain": "False. The orders would lose their customer, so Access stops you."},
            {"type": "quiz", "ask": "A customer has no orders. You run a query on Customers and Orders. Is the customer in the result?", "options": ["No, there is no order that matches", "Yes, with an empty order", "Yes, but in red", "Only when you sort by name"], "answer": 0, "explain": "A query on two linked tables shows only the records that match.", "pos": 1},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["link two tables:", "Database Tools > [[Relationships]]", "the box with the two fields:", "[[Edit]] Relationships", "the many side has the sign:", "[[\u221e]]"], "extra": ["1", "Print"],
             "explain": "You see 1 and \u221e only when referential integrity is on."},
            PROJECT,
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now do the same project in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-cottages</strong>.</p>"
                     "<p><strong>Part 1: the wrong number</strong></p><ol><li>Open <strong>Bookings</strong>. Find the booking with a CottageID that is not in <strong>Cottages</strong>.</li><li>Type the CottageID of <strong>Harbour Loft</strong>.</li><li><strong>Close both tables.</strong></li></ol>"
                     "<p><strong>Part 2: the relationship</strong></p><ol><li>Choose <strong>Database Tools</strong> &gt; <strong>Relationships</strong>. Add both tables. If you do not see them, click <strong>Add Tables</strong>.</li><li>Drag <strong>CottageID</strong> from Cottages onto <strong>CottageID</strong> in Bookings.</li><li>Tick <strong>Enforce Referential Integrity</strong>. Leave the two Cascade boxes empty. Click <strong>Create</strong>.</li><li>Do you see 1 and \u221e on the line? Close the window. If Access asks to save the layout, click <strong>Yes</strong>.</li></ol>"
                     "<p><strong>Part 3: the query</strong></p><ol><li>Choose <strong>Create</strong> &gt; <strong>Query Design</strong> and add both tables.</li><li>Add <strong>CottageName</strong>, <strong>Guest</strong>, <strong>StartDate</strong>, <strong>Nights</strong> and <strong>Village</strong>.</li><li>Type <strong>Sandy Bay</strong> in Criteria under Village, and take away its tick in Show. Sort StartDate in ascending order.</li><li>Click <strong>Run</strong>. Do you have 7 records? Save the query as <strong>Sandy Bay bookings</strong>.</li></ol>"
                     "<p>There are two model answers. The .accdb file has the two tables with the relationship. To see the line, choose <strong>Database Tools</strong> &gt; <strong>Relationships</strong>, and click <strong>All Relationships</strong> if the window is empty. The PDF shows the finished query.</p>"},
        ]})
    return out


CF = [["CottageID", "auto"], ["CottageName", "text"], ["Village", "text"], ["Sleeps", "number"], ["PricePerNight", "money"]]
COTTAGES = table("Cottages", CF, [1, "Rose Cottage", "Hillford", 4, 80], [2, "Mill House", "Riverton", 6, 120], [3, "Sea View", "Sandy Bay", 2, 65], [4, "The Old Barn", "Hillford", 8, 150], [5, "Harbour Loft", "Sandy Bay", 3, 75])
KF = [["BookingID", "auto"], ["CottageID", "number"], ["Guest", "text"], ["StartDate", "date"], ["Nights", "number"]]
K = [[1, 3, "Nora Blake", "2026-06-06", 3], [2, 1, "Sam Reed", "2026-06-06", 7], [3, 2, "Ivy Chan", "2026-06-13", 7], [4, 5, "Omar Aziz", "2026-06-13", 4], [5, 3, "Lena Fox", "2026-06-20", 2], [6, 1, "Tom Hale", "2026-06-20", 7],
     [7, 9, "Maria Silva", "2026-06-27", 5], [8, 3, "Nora Blake", "2026-07-04", 4], [9, 2, "Ben Ward", "2026-07-04", 7], [10, 5, "Kim Lee", "2026-07-11", 3], [11, 1, "Ivy Chan", "2026-07-11", 7], [12, 3, "Paul Dean", "2026-07-18", 7]]
BOOKED = table("Bookings", KF, *K)
BOOKED_DONE = table("Bookings", KF, *[[5 if (r[0], i) == (7, 1) else v for i, v in enumerate(r)] for r in K])
BOOKED_LINK = ["Cottages", "CottageID", "Bookings", "CottageID", True]
BAY = {"name": "Sandy Bay bookings", "of": ["Cottages", "Bookings"], "grid": [["CottageName"], ["Guest", {"table": "Bookings"}], ["StartDate", {"table": "Bookings", "sort": "Ascending"}], ["Nights", {"table": "Bookings"}], ["Village", {"criteria": '"Sandy Bay"', "show": False}]]}
BY = ("CottageID", "CottageID")
PROJECT = {"type": "code", "project": True, "title": "Project: Holiday cottage bookings",
           "html": "<p>A small company rents out holiday cottages. It has two tables, <strong>Cottages</strong> and <strong>Bookings</strong>, but they are not linked yet.</p><ol><li>One booking has a <strong>CottageID</strong> that is not in Cottages. Maria Silva booked <strong>Harbour Loft</strong>. Mend the number.</li>"
                   "<li>Link <strong>Cottages</strong> to <strong>Bookings</strong> in the Relationships window, with <strong>Enforce Referential Integrity</strong>.</li><li>Who comes to <strong>Sandy Bay</strong>? Make a query on both tables. It shows <strong>CottageName</strong>, <strong>Guest</strong>, <strong>StartDate</strong> and <strong>Nights</strong>.</li>"
                   "<li>Show only the bookings in the <strong>Village</strong> Sandy Bay. You do not see the village in the result.</li><li>Sort by <strong>StartDate</strong>, <strong>Ascending</strong>.</li><li>Save the query as <strong>Sandy Bay bookings</strong>.</li></ol>",
           "base": {"file": "holiday-cottages", "tables": [COTTAGES, BOOKED], "relate": True, "query": True, "open": "Bookings"},
           "hint": "Do the jobs in order. Access does not switch on referential integrity before the wrong number is mended. In the query, Village comes from Cottages: type Sandy Bay under it and take away its tick in Show.",
           "checks": [chk("record", "Maria Silva has booked Harbour Loft", "The booking of Maria Silva should have the CottageID of Harbour Loft. Now it is: {got}.", table="Bookings", find={"BookingID": 7}, is_={"CottageID": 5}),
                      same_as_before("Bookings", 7, key="BookingID"), linked("Cottages", "Bookings", BY), linked("Cottages", "Bookings", BY, rule=True), saved("Sandy Bay bookings"),
                      from_both("Cottages", "Bookings", name="Sandy Bay bookings"), shows("CottageName", "Guest", "StartDate", "Nights", name="Sandy Bay bookings"),
                      chk("query_records", "The result has the bookings in Sandy Bay, and no others", "The result should have the bookings in Sandy Bay, and no others. Now it has {got}.", name="Sandy Bay bookings", where={"Village": '"Sandy Bay"'}, also={"Bookings": [[13, 5, "Ada Moss", "2026-08-01", 2], [14, 4, "Leo Park", "2026-08-01", 7]]}),
                      chk("query_sorted", "Sorted by StartDate, Ascending", "The result should be sorted by StartDate, Ascending. Now it is {got}.", name="Sandy Bay bookings", by=[["StartDate"]])],
           "solution": ["Record 7: CottageID = 5", "[Open Relationships]", "[Add table Cottages]", "[Add table Bookings]", "[Link Cottages.CottageID to Bookings.CottageID, Enforce Referential Integrity]", "[Create a query in Design View]", "[Add table Cottages]", "[Add table Bookings]",
                        "[Add field CottageName]", "[Add field Guest]", "[Add field StartDate]", "[Add field Nights]", "[Add field Village]", "Column Village: Criteria = Sandy Bay, Show = No", "Column StartDate: Sort = Ascending", "[Save Query1 as Sandy Bay bookings]"]}

if __name__ == "__main__":
    data = lessons()
    (PC / "section-9.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-9.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
