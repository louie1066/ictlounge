"""Builds content/access-course/section-6.json (Access Basic, Section 6 Better Questions). Run: python3 scripts/make_access_section6.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes6.py. Practice files: scripts/make_access_practice.py and make_access_answer_pdf.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Queries).
Checked on 24 Dec 2026 against Microsoft support: Examples of query criteria (same row = AND, or row = OR, Not, Is Null, Is Not Null, * and ?, Between with dates is the same as
>= and <=, # around dates, Yes and No, data type mismatch for other text in a Yes/No field), Apply criteria to text values, Use wildcards in queries.
Not sure (claude/access-course-checks-for-mark.md): that Not leaves out empty fields, that Between includes both ends for numbers, and that Access adds Like, # and quotation marks by itself."""
import json

from make_access_section1 import PC, base, chk, img, table
from make_access_section5 import RAN, finds, q, saved, shows

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "AND": "Joins two rules. A record must pass both rules to be in the result.",
    "Criteria row": "The row where you type your rules. Rules in the same row are joined with AND.",
    "OR": "Joins two rules. A record must pass at least one of them.",
    "or row": "The row under Criteria. A record can pass the rules in this row instead.",
    "Not": "Finds the records that do not match, such as Not \"Dog\".",
    "Empty field": "A field with nothing typed in it. Access calls this null.",
    "Is Null": "Finds records where the field is empty. Is Not Null finds records where it is filled in.",
    "Wildcard": "A sign that stands for letters you do not know.",
    "Asterisk (*)": "Stands for any number of characters, even none. B* finds Bruno and Biscuit.",
    "Question mark (?)": "Stands for exactly one character. R?lo finds Rolo.",
    "Like": "The word that goes before a pattern with wildcards, such as Like \"B*\".",
    "Between ... And ...": "Finds values from the first one to the last one, and includes both.",
    "Number signs (#)": "The marks # # around a date in criteria, such as #5-Mar-2026#.",
    "Yes/No criteria": "Type Yes to find ticked boxes, or No to find boxes with no tick. Do not use quotation marks.",
}
REM = {
    1: ["Rules in the same row must all be true.", "Each rule you add with AND can make the result smaller, never bigger."],
    2: ["Use OR to find dogs and cats together, because no animal is both.", "Each row works on its own, so repeat any rule that both rows need."],
    3: ["Not does not find empty fields.", "Use Is Null to find them."],
    4: ["Use * for any number of characters and ? for exactly one."],
    5: ["Between includes the first and the last value.", "Put # signs around dates."],
    6: ["Say your question in words first.", "Then check a few records to see that the result is right."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
AND = {"mouse": "click the <strong>Criteria</strong> row under each field and type a rule in the same row.", "note": "For two rules in one box, type the word <strong>And</strong> between them, such as <strong>&gt;=2 And &lt;=5</strong>."}
OR = {"mouse": "type the first value in the <strong>Criteria</strong> row and the second one in the row <strong>or</strong>.", "note": "Three values? Use the empty row under <strong>or</strong>. Access has more rows there. You can also type all of them in one box: <strong>Dog Or Cat Or Rabbit</strong>."}
NULL = {"mouse": "type <strong>Is Null</strong> or <strong>Is Not Null</strong> in the <strong>Criteria</strong> row, with no quotation marks.", "note": "Capital letters do not matter. If you see \"Is Null\" with quotation marks, Access is looking for that text. Take the marks away."}
LIKE = {"mouse": "type the pattern in the <strong>Criteria</strong> row, such as <strong>B*</strong>.", "note": "When you leave the box, Access writes <strong>Like \"B*\"</strong>. You can also type all of it yourself."}
DATES = {"mouse": "type the date in the <strong>Criteria</strong> row, such as <strong>5-Mar-2026</strong>.", "note": "When you leave the box, Access puts the # signs around the date. It may also show the date in the style of your computer, such as #05/03/2026#."}
YESNO = {"mouse": "type <strong>Yes</strong> or <strong>No</strong> in the <strong>Criteria</strong> row under the field with the tick boxes.", "note": "True and False work too."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Fee", "money"], ["Carer", "text"], ["Arrived", "date"], ["Adopted", "yesno"]]
A = [[1, "Biscuit", "Dog", 4, 90, "Ana", "2026-03-05", False], [2, "Misty", "Cat", 2, 60, "Ben", "2026-01-19", True], [3, "Pepper", "Rabbit", 1, 25, None, "2026-03-12", False],
     [4, "Rolo", "Dog", 7, 70, "Ana", "2025-11-02", False], [5, "Clover", "Rabbit", 3, 25, "Ben", "2026-02-14", True], [6, "Smudge", "Cat", 9, 40, None, "2026-03-31", False],
     [7, "Hazel", "Guinea pig", 1, 20, "Ana", "2026-04-08", False], [8, "Bruno", "Dog", 5, 90, "Cara", "2026-02-28", True], [9, "Dusty", "Cat", 3, 60, "Ben", "2026-04-01", False], [10, "Rosie", "Dog", 2, 90, None, "2026-03-18", False]]


class Rescue:
    """The table Animals with only the fields that a lesson needs, so it fits on a small screen."""

    def __init__(self, *fields):
        self.at = [0, 1] + [i for i, f in enumerate(AF) if f[0] in fields]
        self.fields = [AF[i] for i in self.at]

    def rows(self, rows):
        return [[r[i] for i in self.at] for r in rows]

    def base(self, *queries, rows=A, **kw):
        return base(table("Animals", self.fields, *self.rows(rows), lock=True), query=True, tools=[], **({"queries": list(queries)} if queries else {}), **{"open": "", **kw})

    def design(self, name, *grid):   # a query that is open in Design View
        return self.base(q(name, *grid, view="design"), open=name)

    def finds(self, label, where, *also, **kw):   # also: more records to test the query with
        return finds(label, where, self.rows([[20 + i, *r] for i, r in enumerate(also)]), **kw)


def new(*fields, also=()):   # the first steps of a new query on Animals
    return ["[Create a query in Design View]", "[Add table Animals]", *[f"[Add field {f}]" for f in fields], *also, "[Run]"]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    d = Rescue("Species", "Age", "Fee")
    out.append({
        "id": "and-both-must-be-true", "title": "AND: Both Must Be True",
        "summary": "Use two rules together, and find only the records that pass both.",
        "steps": [
            {"type": "learn", "title": "Two rules in one row",
             "html": "<p>A family wants a <strong>dog</strong>, and it must be <strong>younger than 5</strong>. That is one question with two rules.</p><!--term--><!--term--><p>Try it:</p><ol><li>Type <strong>Dog</strong> in the Criteria row, under <strong>Species</strong>.</li><li>In the <strong>same row</strong>, type <strong>&lt;5</strong> under <strong>Age</strong>.</li><li>Click <strong>Run</strong>.</li></ol>",
             "terms": [term("AND"), term("Criteria row")], "image": img("and-both-must-be-true"), "base": d.design("Young dogs", "AnimalName", "Species", "Age"),
             "after": "<p>You see Biscuit and Rosie. Rolo and Bruno are dogs too, but they are not younger than 5. Misty is young, but she is a cat.</p>"},
            {"type": "quiz", "ask": "Two rules must both be true. Where do you type them?", "options": ["In the same row of the grid", "In two different rows", "In two different queries", "In the Sort row"], "answer": 0,
             "explain": "Rules in the same row are joined with AND.", "pos": 2},
            {"type": "learn", "title": "Two rules for one field",
             "html": "<p>Sometimes both rules are about the same field: <strong>2 or older</strong>, and <strong>5 or younger</strong>. You cannot use two boxes for that, so you type the word <strong>And</strong>.</p><p>Try it:</p><ol><li>Type <strong>&gt;=2 And &lt;=5</strong> under <strong>Age</strong>.</li><li>Run the query. How many animals do you see?</li><li>Go back and add <strong>Cat</strong> under Species. Run it again. Is the result bigger or smaller?</li></ol>",
             "image": img("two-rules-in-one-box"), "base": d.design("From 2 to 5", "AnimalName", "Species", "Age"),
             "after": "<p>First you see 6 animals. With the rule Cat you see only 2. A new rule in the same row can only take records away.</p>",
             "access": AND, "cheat": [{"code": "Same row", "say": "AND: every rule must be true"}, {"code": ">=2 And <=5", "say": "Two rules for one field"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": d.base(q("My query", "AnimalName", ["Species", {"criteria": '"Dog"'}], ["Fee", {"criteria": "<80"}]), rows=A[:8]), "options": ["Only Rolo", "Rolo, Biscuit and Bruno", "Misty and Smudge", "All animals under $80"], "answer": 0,
             "explain": "Three animals are dogs: Biscuit, Rolo and Bruno. Only Rolo also has a fee of less than $80.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about AND.", "code": ["AND: a record must pass", "[[both]] rules.", "Type the rules in the", "[[same]] row.", "4 to 8 years: >=4 [[And]] <=8"], "extra": ["one", "Or"],
             "explain": "One field or two fields: with AND, every rule must be true."},
            {"type": "code", "title": "Find the mistake: too many animals",
             "html": "<p>A family wants a <strong>dog</strong> that is <strong>younger than 5</strong>. This query also finds old dogs, and cats and rabbits! Look at the rows of the two rules.</p><p>Mend the query and run it.</p>",
             "base": d.design("Young dogs", "AnimalName", ["Species", {"criteria": '"Dog"'}], ["Age", {"or": "<5"}]), "hint": "The rule <5 is in the row or. Take it away there, and type it in the Criteria row, beside \"Dog\".",
             "checks": [d.finds("The result has only dogs that are younger than 5", {"Species": "Dog", "Age": "<5"}, ["Juno", "Dog", 5, 90, None, None, False], ["Dot", "Dog", 1, 90, None, None, False]), RAN], "solution": ["Column Age: or = (empty)", "Column Age: Criteria = <5", "[Run]"]},
            {"type": "code", "title": "Your turn: a dog for up to $70",
             "html": "<p>Another family wants a <strong>dog</strong>. They can pay <strong>up to $70</strong>. Make a <strong>new query</strong> on Animals:</p><ul><li>fields: <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Fee</strong></li><li>only dogs with a fee of $70 or less</li></ul><p>Then run it.</p>",
             "base": d.base(open="Animals"), "hint": "\u201cUp to 70\u201d includes 70, so use <=. Type both rules in the Criteria row.",
             "checks": [shows("AnimalName", "Species", "Fee"), d.finds("The result has only dogs with a fee of $70 or less", {"Species": "Dog", "Fee": "<=70"}, ["Juno", "Dog", 5, 70.5, None, None, False], ["Dot", "Dog", 1, 30, None, None, False]), RAN],
             "solution": new("AnimalName", "Species", "Fee", also=["Column Species: Criteria = Dog", "Column Fee: Criteria = <=70"])},
        ]})

    # ---------- Lesson 2 ----------
    d = Rescue("Species", "Age")
    out.append({
        "id": "or-either-can-be-true", "title": "OR: Either Can Be True",
        "summary": "Find records that match one rule or the other, such as cats or rabbits.",
        "steps": [
            {"type": "learn", "title": "One or the other",
             "html": "<p>A family has a small flat. They would like a <strong>cat</strong> or a <strong>rabbit</strong>. One of the two is enough.</p><!--term--><!--term--><p>Try it:</p><ol><li>Type <strong>Cat</strong> in the Criteria row, under <strong>Species</strong>.</li><li>Type <strong>Rabbit</strong> in the row <strong>or</strong>, just under Cat.</li><li>Click <strong>Run</strong>.</li></ol>",
             "terms": [term("OR"), term("or row")], "image": img("or-one-is-enough"), "base": d.design("Cat or rabbit", "AnimalName", "Species", "Age"),
             "after": "<p>You see 5 animals: three cats and two rabbits. You can also type both in one box: <strong>Cat Or Rabbit</strong>. The result is the same.</p>"},
            {"type": "quiz", "ask": "Somebody says: \u201cShow me the cats and the dogs.\u201d What do you type under Species?", "options": ["Cat Or Dog", "Cat And Dog", "Cat, then Dog in the Sort row", "Not Cat"], "answer": 0,
             "explain": "In words we say \u201cand\u201d, but no animal is a cat and a dog. For each record, one of the two is enough. That is OR.", "pos": 1},
            {"type": "learn", "title": "Each row works on its own",
             "html": "<p>Now the question is: <strong>dogs or cats that are younger than 5</strong>. A volunteer made this query.</p><p>Try it:</p><ol><li>Click <strong>Run</strong>. Smudge is in the result, but he is 9!</li><li>Go back. The row <strong>or</strong> says only: cats. It has no rule about the age.</li><li>Type <strong>&lt;5</strong> under Age in the row <strong>or</strong> too. Run the query again.</li></ol>",
             "image": img("repeat-the-rule"), "base": d.design("Young dogs and cats", "AnimalName", ["Species", {"criteria": '"Dog"', "or": '"Cat"'}], ["Age", {"criteria": "<5"}]),
             "after": "<p>Now you see Biscuit, Misty, Dusty and Rosie. There is a shorter way: type <strong>Dog Or Cat</strong> in one box. Then there is only one row, and you type &lt;5 once.</p>",
             "access": OR, "cheat": [{"code": "Row or", "say": "OR: a record can pass this row instead"}, {"code": '"Dog" Or "Cat"', "say": "Two values in one box"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": d.base(q("My query", "AnimalName", ["Species", {"criteria": '"Rabbit"', "or": '"Guinea pig"'}]), rows=A[:8]), "options": ["Pepper, Clover and Hazel", "Only Hazel", "Pepper and Clover", "No names, no animal is both"], "answer": 0,
             "explain": "Two rabbits pass the first row, and one guinea pig passes the or row.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about OR.", "code": ["OR: [[one]] of the rules", "is enough.", "Each [[row]] works on its own.", "So [[repeat]] a rule that", "both rows need."], "extra": ["field", "hide"],
             "explain": "A rule in the Criteria row does nothing for the or row."},
            {"type": "code", "title": "Find the mistake: no animals at all",
             "html": "<p>The vet wants a list of all the <strong>cats and dogs</strong>. A volunteer typed that word for word, and the query finds nothing.</p><p>Mend the query and run it.</p>",
             "base": d.design("Cats and dogs", "AnimalName", ["Species", {"criteria": '"Cat" And "Dog"'}], "Age"), "hint": "Which animal is a cat and a dog at the same time? None. Change And to Or.",
             "checks": [d.finds("The result has all the cats and all the dogs", [{"Species": "Cat"}, {"Species": "Dog"}], ["Juno", "Dog", 5, 90, None, None, False], ["Dot", "Cat", 1, 60, None, None, False], ["Snow", "Rabbit", 1, 25, None, None, False]), RAN], "solution": ["Column Species: Criteria = Cat Or Dog", "[Run]"]},
            {"type": "code", "title": "Your turn: the very young and the old",
             "html": "<p>The vet looks at the youngest and the oldest animals more often. Make a <strong>new query</strong> on Animals:</p><ul><li>fields: <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong></li><li>animals of <strong>1 year or younger</strong>, or of <strong>7 years or older</strong></li></ul><p>Then run it.</p>",
             "base": d.base(open="Animals"), "hint": "Both rules are about Age: <=1 and >=7. Type one in the Criteria row and one in the row or.",
             "checks": [shows("AnimalName", "Species", "Age"), d.finds("The result has every animal of 1 or younger, and every animal of 7 or older", [{"Age": "<=1"}, {"Age": ">=7"}], ["Juno", "Dog", 0, 90, None, None, False], ["Dot", "Cat", 6, 60, None, None, False], ["Snow", "Rabbit", 8, 25, None, None, False]), RAN],
             "solution": new("AnimalName", "Species", "Age", also=["Column Age: Criteria = <=1, or = >=7"])},
        ]})

    # ---------- Lesson 3 ----------
    d = Rescue("Species", "Carer")
    out.append({
        "id": "not-and-empty-fields", "title": "NOT and Empty Fields",
        "summary": "Leave out one value, and find the fields that nobody filled in.",
        "steps": [
            {"type": "learn", "title": "Not: leave these out",
             "html": "<p>A volunteer is afraid of dogs. She wants a list of all the other animals.</p><!--term--><p>Try it: type <strong>Not Dog</strong> under <strong>Species</strong> and run the query.</p>",
             "terms": [term("Not")], "image": img("not-finds-the-others"), "base": d.design("No dogs", "AnimalName", "Species"),
             "after": "<p>You see 6 animals. In Section 5 you typed &lt;&gt;Dog for this. Both give the same result. But Not can also turn round a longer rule, such as <strong>Not (Dog Or Cat)</strong>.</p>"},
            {"type": "quiz", "ask": "Which criteria find every animal that is not a rabbit?", "options": ['Not "Rabbit"', 'Or "Rabbit"', '"Not Rabbit"', '"No Rabbit"'], "answer": 0,
             "explain": "Not goes before the quotation marks. Inside the marks, it is only a part of the text.", "pos": 0},
            {"type": "learn", "title": "The empty ones are missing",
             "html": "<p>Each animal has a carer, a volunteer who feeds it. But some animals do not have one yet. Then the field <strong>Carer</strong> is empty.</p><!--term--><!--term--><p>Try it:</p><ol><li>Run this query. It finds 4 animals. Ana has 3. But there are 10 animals!</li><li>Go back. Take the rule away and type <strong>Is Null</strong> under Carer. Run the query again.</li></ol>",
             "terms": [term("Empty field"), term("Is Null")], "image": img("not-skips-empty-fields"), "base": d.design("Not Ana", "AnimalName", "Species", ["Carer", {"criteria": 'Not "Ana"'}]),
             "after": "<p>There are the other three: Pepper, Smudge and Rosie. An empty field has no value to compare, so Not \"Ana\" leaves it out. Now try <strong>Is Not Null</strong>: you see the 7 animals that have a carer.</p>",
             "access": NULL, "cheat": [{"code": 'Not "Dog"', "say": "Everything but Dog. Empty fields are left out too"}, {"code": "Is Null", "say": "The field is empty"}, {"code": "Is Not Null", "say": "The field is filled in"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. How many records do you see?", "base": d.base(q("My query", "AnimalName", ["Carer", {"criteria": "Is Not Null"}]), rows=A[:6]), "options": ["4", "2", "6", "None"], "answer": 0,
             "explain": "Biscuit, Misty, Rolo and Clover have a carer. For Pepper and Smudge the field is empty.", "pos": 2},
            {"type": "fill", "ask": "Which criteria? Complete the lines.", "code": ["everything but cats:", "[[Not]] \"Cat\"", "the field is empty:", "Is [[Null]]", "the field is filled in:", "Is [[Not Null]]"], "extra": ["Or", "Empty"],
             "explain": "Is Null and Is Not Null have no quotation marks."},
            {"type": "code", "title": "Find the mistake: nobody is \u201cempty\u201d",
             "html": "<p>Which animals have <strong>no carer yet</strong>? A volunteer typed the word empty, and the query finds nothing.</p><p>Mend the query and run it.</p>",
             "base": d.design("No carer yet", "AnimalName", "Species", ["Carer", {"criteria": '"empty"'}]), "hint": "Access looks for a carer with the name empty. Which two words find a field with nothing in it?",
             "checks": [d.finds("The result has every animal with no carer", {"Carer": "Is Null"}, ["Juno", "Dog", 5, 90, None, None, False], ["Dot", "Cat", 1, 60, "Ana", None, False]), RAN], "solution": ["Column Carer: Criteria = Is Null", "[Run]"]},
            {"type": "code", "title": "Your turn: Ben is on holiday",
             "html": "<p>Ben is away this week. The other volunteers want a list of <strong>all</strong> the animals that Ben does <strong>not</strong> look after. The animals with <strong>no carer</strong> must be on the list too.</p><p>Make a <strong>new query</strong> on Animals with <strong>AnimalName</strong> and <strong>Carer</strong>, and run it.</p>",
             "base": d.base(open="Animals"), "hint": "You need two rules, and one of them is enough: Not Ben in the Criteria row, and Is Null in the row or.",
             "checks": [shows("AnimalName", "Carer"), d.finds("The result has every animal that is not Ben's, also the ones with no carer", [{"Carer": 'Not "Ben"'}, {"Carer": "Is Null"}], ["Juno", "Dog", 5, 90, "Dev", None, False], ["Dot", "Cat", 1, 60, "Ben", None, False], ["Snow", "Rabbit", 1, 25, None, None, False]), RAN],
             "solution": new("AnimalName", "Carer", also=["Column Carer: Criteria = Not Ben, or = Is Null"])},
        ]})

    # ---------- Lesson 4 ----------
    d = Rescue("Species", "Age")
    out.append({
        "id": "wildcards", "title": "Wildcards",
        "summary": "Find a word when you know only a part of it.",
        "steps": [
            {"type": "learn", "title": "Only a part of the name",
             "html": "<p>A boy visited the centre last week. He loved one animal, but he remembers only that its name starts with a <strong>B</strong>.</p><!--term--><!--term--><p>Try it:</p><ol><li>Type <strong>B*</strong> under <strong>AnimalName</strong> and run the query.</li><li>Go back and type <strong>*o</strong>. Which names end in o?</li><li>Now try <strong>*e*</strong>. The e can be at any place in the name.</li></ol>",
             "terms": [term("Wildcard"), term("Asterisk (*)")], "image": img("asterisk-patterns"), "base": d.design("Name search", "AnimalName", "Species"),
             "after": "<p>B* finds Biscuit and Bruno. *o finds Rolo and Bruno. *e* finds Pepper, Clover, Smudge, Hazel and Rosie.</p>"},
            {"type": "quiz", "ask": "Which pattern finds all the names that end in y?", "options": ["*y", "y*", "*y*", "y"], "answer": 0,
             "explain": "The missing letters come before the y, so the * goes before it. *y* finds a y at any place.", "pos": 3},
            {"type": "learn", "title": "Exactly one character",
             "html": "<p>The name on a tag is hard to read. You see an R, then one letter that you cannot read, then lo.</p><!--term--><!--term--><p>Try it:</p><ol><li>Type <strong>R?lo</strong> under <strong>AnimalName</strong> and run the query.</li><li>Go back and look at the grid. The word <strong>Like</strong> is there now.</li><li>Try <strong>R*</strong> instead. What is different?</li></ol>",
             "terms": [term("Question mark (?)"), term("Like")], "image": img("question-mark-one-character"), "base": d.design("Hard to read", "AnimalName", "Species"),
             "after": "<p>R?lo finds only Rolo. R* finds Rosie too, because * can stand for any number of letters.</p>",
             "access": LIKE, "cheat": [{"code": 'Like "B*"', "say": "Starts with B"}, {"code": 'Like "*o"', "say": "Ends in o"}, {"code": 'Like "*e*"', "say": "Has an e in it"}, {"code": 'Like "R?lo"', "say": "One character in the place of ?"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": d.base(q("My query", ["AnimalName", {"criteria": 'Like "*er"'}], "Species"), rows=A[:8]), "options": ["Pepper and Clover", "Only Pepper", "Pepper, Clover and Hazel", "All names with an e"], "answer": 0,
             "explain": "The names must end in er. Hazel has an e, but it does not end in er.", "pos": 1},
            {"type": "fill", "ask": "Complete the patterns.", "code": ["starts with S: [[S*]]", "ends in S: [[*S]]", "S, one letter, then m:", "[[S?m]]"], "extra": ["S*m*", "?S"],
             "explain": "S?m finds Sam and Sim, but not Steam. The ? is for one character only."},
            {"type": "code", "title": "Find the mistake: the star is in the wrong place",
             "html": "<p>Which animals have a name that <strong>starts with S</strong>? This query finds nothing, but Smudge is in the table!</p><p>Mend the query and run it.</p>",
             "base": d.design("Starts with S", ["AnimalName", {"criteria": 'Like "*S"'}], "Species"), "hint": "*S looks for names that end in S. The missing letters come after the S.",
             "checks": [d.finds("The result has every name that starts with S", {"AnimalName": "S*"}, ["Snow", "Rabbit", 1, 25, None, None, False], ["Boris", "Dog", 3, 90, None, None, False], ["Jasper", "Cat", 3, 60, None, None, False]), RAN], "solution": ["Column AnimalName: Criteria = S*", "[Run]"]},
            {"type": "code", "title": "Your turn: a tag with two missing letters",
             "html": "<p>You find a name tag on the floor. The <strong>first two letters</strong> are gone, and the rest says <strong>sty</strong>. Which animals can it belong to?</p><p>Make a <strong>new query</strong> on Animals with <strong>AnimalName</strong> and <strong>Species</strong>. It finds names with exactly <strong>two characters</strong> before <strong>sty</strong>. Then run it.</p>",
             "base": d.base(open="Animals"), "hint": "Use one ? for each letter that is gone. The * is not right here, because it can stand for more letters.",
             "checks": [shows("AnimalName", "Species"), d.finds("The result has names with exactly two characters before sty", {"AnimalName": "??sty"}, ["Rusty", "Dog", 1, 90, None, None, False], ["Crusty", "Dog", 3, 90, None, None, False]), RAN],
             "solution": new("AnimalName", "Species", also=["Column AnimalName: Criteria = ??sty"])},
        ]})

    # ---------- Lesson 5 ----------
    d = Rescue("Age", "Arrived")
    out.append({
        "id": "dates-and-between", "title": "Dates and Between",
        "summary": "Find everything from one value to another, such as all the animals that came in March.",
        "steps": [
            {"type": "learn", "title": "From here to there",
             "html": "<p>In Lesson 1 you typed &gt;=2 And &lt;=5. There is a way that is easier to read.</p><!--term--><p>Try it:</p><ol><li>Type <strong>Between 2 And 5</strong> under <strong>Age</strong> and run the query.</li><li>Look for the lowest and the highest age in the result. Are 2 and 5 there?</li></ol>",
             "terms": [term("Between ... And ...")], "image": img("between-includes-both-ends"), "base": d.design("From 2 to 5", "AnimalName", "Age"),
             "after": "<p>Yes: Misty and Rosie are 2, and Bruno is 5. Between always includes both ends.</p>"},
            {"type": "quiz", "ask": "Which prices does Between 10 And 20 find?", "options": ["10, 15 and 20", "Only 15", "10 and 15, but not 20", "15 and 20, but not 10"], "answer": 0,
             "explain": "Both ends are in the result, and everything from 10 to 20.", "pos": 1},
            {"type": "learn", "title": "Dates in criteria",
             "html": "<p>Dates work like numbers. A later date is \u201cmore\u201d than an earlier one.</p><!--term--><p>Try it:</p><ol><li>Type <strong>&lt;1-Mar-2026</strong> under <strong>Arrived</strong>. Run the query. These animals came <strong>before</strong> 1 March.</li><li>Go back and type <strong>Between 1-Mar-2026 And 31-Mar-2026</strong>. Run it again. Who came in March?</li></ol>",
             "terms": [term("Number signs (#)")], "image": img("dates-with-number-signs"), "base": d.design("Arrivals", "AnimalName", "Arrived"),
             "after": "<p>You see Biscuit, Pepper, Smudge and Rosie. Look at the grid: there is a # before and after each date.</p><p>Type the month in letters. A date such as 5/3/2026 is 5 March in some countries and 3 May in others.</p>",
             "access": DATES, "cheat": [{"code": "Between 2 And 5", "say": "From 2 to 5, with both ends"}, {"code": "#5-Mar-2026#", "say": "A date in criteria"}, {"code": "<#1-Mar-2026#", "say": "Before 1 March 2026"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": d.base(q("My query", "AnimalName", ["Arrived", {"criteria": "Between #1-Feb-2026# And #28-Feb-2026#"}]), rows=A[:8]), "options": ["Clover and Bruno", "Only Clover", "Misty and Clover", "Clover, Bruno and Biscuit"], "answer": 0,
             "explain": "Bruno came on 28 February. That is the last date, and Between includes it.", "pos": 2},
            {"type": "fill", "ask": "Complete the criteria.", "code": ["from 3 to 6:", "[[Between]] 3 And 6", "after 5 March 2026:", "[[>]]#5-Mar-2026#", "in June 2026:", "Between #1-Jun-2026#", "[[And]] #30-Jun-2026#"], "extra": ["Or", "<"],
             "explain": "After a date is >, and before a date is <."},
            {"type": "code", "title": "Find the mistake: one day too short",
             "html": "<p>The centre wants everyone who arrived in <strong>March 2026</strong>. Smudge came on the last day of March, but he is not in the result.</p><p>Mend the criteria and run the query.</p>",
             "base": d.design("March", "AnimalName", ["Arrived", {"criteria": "Between #1-Mar-2026# And #30-Mar-2026#"}]), "hint": "How many days does March have?",
             "checks": [d.finds("The result has every animal that arrived in March 2026", {"Arrived": "Between #1-Mar-2026# And #31-Mar-2026#"}, ["Juno", "Dog", 5, 90, None, "2026-03-01", False], ["Dot", "Cat", 1, 60, None, "2025-03-10", False]), RAN], "solution": ["Column Arrived: Criteria = Between 1-Mar-2026 And 31-Mar-2026", "[Run]"]},
            {"type": "code", "title": "Your turn: six weeks of arrivals",
             "html": "<p>The centre writes a letter to its helpers about the new animals. Make a <strong>new query</strong> on Animals:</p><ul><li>fields: <strong>AnimalName</strong> and <strong>Arrived</strong></li><li>animals that arrived <strong>from 1 February 2026 to 15 March 2026</strong>, both days included</li><li>the first arrival at the top: sort <strong>Arrived</strong> in ascending order</li></ul><p>Then run it.</p>",
             "base": d.base(open="Animals"), "hint": "Type Between 1-Feb-2026 And 15-Mar-2026 under Arrived. Choose Ascending in the Sort row.",
             "checks": [shows("AnimalName", "Arrived"), d.finds("The result has every arrival from 1 February to 15 March 2026", {"Arrived": "Between #1-Feb-2026# And #15-Mar-2026#"}, ["Juno", "Dog", 5, 90, None, "2026-02-01", False], ["Dot", "Cat", 1, 60, None, "2026-03-15", False], ["Snow", "Rabbit", 1, 25, None, "2026-03-16", False]),
                        chk("query_sorted", "The first arrival comes first", "The query should sort by Arrived, ascending. Now it is: {got}.", by=[["Arrived"]]), RAN],
             "solution": new("AnimalName", "Arrived", also=["Column Arrived: Criteria = Between 1-Feb-2026 And 15-Mar-2026", "Column Arrived: Sort = Ascending"])},
        ]})

    # ---------- Lesson 6 ----------
    d = Rescue("Species", "Age", "Adopted")
    out.append({
        "id": "yes-no-and-the-right-criteria", "title": "Yes/No Fields and the Right Criteria",
        "summary": "Test a tick box, turn a whole sentence into criteria, and check that the result is right.",
        "steps": [
            {"type": "learn", "title": "Tick or no tick?",
             "html": "<p>The field <strong>Adopted</strong> has a tick when an animal has a new home. A tick means Yes. An empty box means No.</p><!--term--><p>Try it:</p><ol><li>Type <strong>No</strong> under <strong>Adopted</strong> and run the query. These animals still need a home.</li><li>Go back and type <strong>Yes</strong>. Run it again.</li></ol>",
             "terms": [term("Yes/No criteria")], "image": img("yes-no-criteria"), "base": d.design("Homes", "AnimalName", "Species", "Adopted"),
             "after": "<p>Seven animals need a home, and three have one. A Yes/No field is never empty: with no tick, it is No. So you do not need Is Null here.</p>", "access": YESNO},
            {"type": "quiz", "ask": "What do you type under Adopted to find the animals that still need a home?", "options": ["No", '"No"', "Is Null", "Empty"], "answer": 0,
             "explain": "A box with no tick is No. Quotation marks are for text, and this field does not hold text.", "pos": 3},
            {"type": "learn", "title": "Say it in words, then check",
             "html": "<p>A family asks: <strong>\u201cDo you have young cats that still need a home?\u201d</strong> Take the sentence apart. Each part is one rule.</p><p>Try it:</p><ol><li>Type <strong>Cat</strong>, <strong>&lt;5</strong> and <strong>No</strong> in the Criteria row.</li><li>Run the query.</li><li>Check it: open the table <strong>Animals</strong> and look at all the cats. Did the query choose the right ones?</li></ol>",
             "image": img("say-it-in-words-first"), "base": d.design("Young cats", "AnimalName", "Species", "Age", "Adopted"),
             "after": "<p>Only Dusty is in the result. Misty has a home already, and Smudge is 9. A query always gives <strong>an</strong> answer, but you must check that it is the answer to <strong>your</strong> question.</p>",
             "cheat": [{"code": "Yes", "say": "The box has a tick"}, {"code": "No", "say": "The box has no tick"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You run this query. Which names do you see?", "base": d.base(q("My query", "AnimalName", ["Species", {"criteria": '"Dog"'}], ["Adopted", {"criteria": "No"}]), rows=A[:8]), "options": ["Biscuit and Rolo", "Biscuit, Rolo and Bruno", "Only Bruno", "All animals with no tick"], "answer": 0,
             "explain": "Biscuit, Rolo and Bruno are dogs. Bruno has a tick, so he has a home already.", "pos": 0},
            {"type": "fill", "ask": "Take the sentence apart: \u201crabbits up to 3 years old that need a home\u201d.", "code": ["Species: [[\"Rabbit\"]]", "Age: [[<=3]]", "Adopted: [[No]]"], "extra": ["<3", "Yes"],
             "explain": "\u201cUp to 3\u201d includes 3. \u201cNeed a home\u201d means that the box has no tick."},
            {"type": "code", "title": "Find the mistake: Misty has a home",
             "html": "<p>The centre makes a poster of the <strong>rabbits and cats</strong> that still <strong>need a home</strong>. But Misty is in the result, and she has a home already.</p><p>Mend the query and run it.</p>",
             "base": d.design("Poster", "AnimalName", ["Species", {"criteria": '"Rabbit"', "or": '"Cat"'}], ["Adopted", {"criteria": "No"}]), "hint": "Each row works on its own. The row or has no rule about Adopted.",
             "checks": [d.finds("The result has only rabbits and cats that need a home", [{"Species": "Rabbit", "Adopted": "No"}, {"Species": "Cat", "Adopted": "No"}], ["Dot", "Cat", 1, 60, None, None, True], ["Snow", "Rabbit", 1, 25, None, None, False], ["Juno", "Dog", 1, 25, None, None, False]), RAN], "solution": ["Column Adopted: or = No", "[Run]"]},
            {"type": "code", "title": "Your turn: a calm dog",
             "html": "<p>An older couple asks: <strong>\u201cWhich dogs of 4 years or older still need a home?\u201d</strong></p><p>Make a <strong>new query</strong> on Animals. The result shows only <strong>AnimalName</strong> and <strong>Age</strong>. Then run it.</p>",
             "base": d.base(open="Animals"), "hint": "You need four fields in the grid. Type the three rules in one row, and take the tick out of Show under Species and under Adopted.",
             "checks": [shows("AnimalName", "Age"), d.finds("The result has dogs of 4 or older that need a home", {"Species": "Dog", "Age": ">=4", "Adopted": "No"}, ["Juno", "Dog", 8, 90, None, None, True], ["Dot", "Cat", 6, 60, None, None, False], ["Max", "Dog", 3, 90, None, None, False]), RAN],
             "solution": new("AnimalName", "Species", "Age", "Adopted", also=["Column Species: Criteria = Dog, Show = No", "Column Age: Criteria = >=4", "Column Adopted: Criteria = No, Show = No"])},
        ]})

    # ---------- Lesson 7 ----------
    def of(name, *checks):   # checks on one of the four queries
        return [{**c, "label": f"{name}: {c['label'][0].lower() + c['label'][1:]}", "name": name} for c in checks]
    d = Rescue("Species", "Carer", "Arrived")
    out.append({
        "id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
        "summary": "Check what you know about criteria, then answer four questions for a team of weekend volunteers.",
        "steps": [
            {"type": "learn", "title": "Which criteria do I need?",
             "html": "<p>Before you type, ask yourself:</p><ul><li>Must <strong>all</strong> the rules be true? Use the same row.</li><li>Is <strong>one</strong> of them enough? Use the row or.</li><li>Is the field <strong>empty</strong>? Use Is Null.</li><li>Do you know only a <strong>part</strong> of the word? Use a wildcard.</li><li>From one value <strong>to</strong> another? Use Between.</li></ul>",
             "image": img("which-criteria-do-i-need"), "base": d.design("Try it", "AnimalName", "Species", "Carer", "Arrived"), "after": "<p>Try some of the lines of the picture here before you start the quiz.</p>"},
            {"type": "quiz", "ask": "Two rules are in the same row of the grid. Which records are in the result?", "options": ["Those that pass both rules", "Those that pass one of the rules", "Those that pass no rule", "All the records"], "answer": 0, "explain": "The same row means AND, so both rules must be true.", "pos": 2},
            {"type": "quiz", "ask": "You want volunteers who work in the shop or in the kitchen. What do you type under Job?", "options": ['"Shop" Or "Kitchen"', '"Shop" And "Kitchen"', '"Shop or Kitchen"', 'Not "Kitchen"'], "answer": 0, "explain": "One of the two is enough. The word Or goes between the two values, outside the quotation marks.", "pos": 0},
            {"type": "quiz", "ask": "Not \"Shop\" also finds the volunteers with an empty field Job.", "options": ["True", "False"], "answer": 1, "explain": "False. Not leaves out the empty fields. Use Is Null to find them."},
            {"type": "quiz", "ask": "Which criteria find Rose garden and Vegetable garden?", "options": ['Like "*garden"', 'Like "garden*"', '"garden"', 'Like "?garden"'], "answer": 0, "explain": "The words end in garden, so the * goes before it. The ? stands for one character only.", "pos": 3},
            {"type": "quiz", "ask": "Which dates does Between #1-May-2026# And #31-May-2026# find?", "options": ["All of May, with the first and the last day", "From 2 May to 30 May", "Only 1 May and 31 May", "Every day but the days in May"], "answer": 0, "explain": "Between includes both ends.", "pos": 1},
            {"type": "quiz", "ask": "CanDrive is a Yes/No field. What do you type to find the people who can drive?", "options": ["Yes", '"Yes"', "Is Null", "Like Yes"], "answer": 0, "explain": "Yes finds the boxes with a tick. It has no quotation marks.", "pos": 2},
            {"type": "quiz", "ask": "The Criteria row says Dog and <5. The or row says only Cat. Which cats are in the result?", "options": ["Cats of any age", "Cats younger than 5", "No cats", "Cats that are dogs too"], "answer": 0, "explain": "Each row works on its own, and the or row has no rule about the age.", "pos": 0},
            {"type": "fill", "ask": "Change the words into criteria.", "code": ["no job yet: Is [[Null]]", "starts with K: Like [[\"K*\"]]", "from 5 to 9:", "[[Between]] 5 And 9"], "extra": ["\"*K\"", "Not"], "explain": "The words of the question tell you which criteria you need."},
            {"type": "code", "project": True, "title": "Project: Weekend volunteers",
             "html": "<p>A community centre has a team of weekend volunteers. The manager has four questions. Make a query for each one on the table <strong>Volunteers</strong>, and save it.</p>"
                     "<ol><li><strong>Kitchen or shop:</strong> \u201cWho works in the kitchen or in the shop?\u201d Show <strong>FirstName</strong> and <strong>Job</strong>.</li>"
                     "<li><strong>Spring drivers:</strong> \u201cWho can drive, and started from 1 March 2026 to 31 May 2026?\u201d Show only <strong>FirstName</strong> and <strong>StartDate</strong>.</li>"
                     "<li><strong>Gardeners:</strong> \u201cWho has a job with the word garden in it?\u201d Show <strong>FirstName</strong> and <strong>Job</strong>.</li>"
                     "<li><strong>No job yet:</strong> \u201cWho has no job yet?\u201d Show only <strong>FirstName</strong> and <strong>StartDate</strong>.</li></ol>",
             "base": {"file": "weekend-volunteers", "query": True, "tables": [VOLUNTEERS], "tools": [], "open": "Volunteers"},
             "hint": "Save each query with the name in bold, and close it before you start the next one. A field that you need only for a rule goes in the grid too, with no tick in Show.",
             "checks": [*of("Kitchen or shop", saved("Kitchen or shop"), shows("FirstName", "Job"), finds("It finds everybody in the kitchen or in the shop", [{"Job": "Kitchen"}, {"Job": "Shop"}], [[20, "Dot", "Garden", "2026-04-01", True], [21, "Max", "Kitchen", "2026-07-01", False]])),
                        *of("Spring drivers", saved("Spring drivers"), shows("FirstName", "StartDate"), finds("It finds the drivers who started from 1 March to 31 May 2026", {"StartDate": "Between #1-Mar-2026# And #31-May-2026#", "CanDrive": "Yes"}, [[20, "Dot", "Shop", "2026-06-01", True], [21, "Max", "Shop", "2025-04-01", True], [22, "Ida", None, "2026-05-31", False]])),
                        *of("Gardeners", saved("Gardeners"), shows("FirstName", "Job"), finds("It finds every job with the word garden in it", {"Job": "*garden*"}, [[20, "Dot", "Garden shop", "2026-06-01", True], [21, "Max", "Shop", "2026-04-01", True]])),
                        *of("No job yet", saved("No job yet"), shows("FirstName", "StartDate"), finds("It finds everybody with an empty field Job", {"Job": "Is Null"}, [[20, "Dot", None, "2026-07-01", False], [21, "Max", "Shop", "2026-04-01", True]]))],
             "solution": ["[Create a query in Design View]", "[Add table Volunteers]", "[Add field FirstName]", "[Add field Job]", "Column Job: Criteria = Kitchen, or = Shop", "[Save Query1 as Kitchen or shop]", "[Close Kitchen or shop]",
                          "[Create a query in Design View]", "[Add table Volunteers]", "[Add field FirstName]", "[Add field StartDate]", "[Add field CanDrive]", "Column StartDate: Criteria = Between 1-Mar-2026 And 31-May-2026", "Column CanDrive: Criteria = Yes, Show = No", "[Save Query1 as Spring drivers]", "[Close Spring drivers]",
                          "[Create a query in Design View]", "[Add table Volunteers]", "[Add field FirstName]", "[Add field Job]", "Column Job: Criteria = *garden*", "[Save Query1 as Gardeners]", "[Close Gardeners]",
                          "[Create a query in Design View]", "[Add table Volunteers]", "[Add field FirstName]", "[Add field StartDate]", "[Add field Job]", "Column Job: Criteria = Is Null, Show = No", "[Save Query1 as No job yet]"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now make the same four queries in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-volunteers</strong>.</p>"
                     "<p><strong>Part 1: Kitchen or shop</strong></p><ol><li>Choose <strong>Create</strong> &gt; <strong>Query Design</strong> and add the table <strong>Volunteers</strong>.</li><li>Double-click <strong>FirstName</strong> and <strong>Job</strong>.</li><li>Under Job, type <strong>Kitchen</strong> in the row Criteria and <strong>Shop</strong> in the row or.</li><li>Click <strong>Run</strong>. You should see 5 people.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> and type the name <strong>Kitchen or shop</strong>.</li></ol>"
                     "<p><strong>Part 2: Spring drivers</strong></p><ol><li>Make a query with FirstName, StartDate and CanDrive.</li><li>Under StartDate, type <strong>Between 1-Mar-2026 And 31-May-2026</strong>. Click another box. Does Access add the # signs?</li><li>Under CanDrive, type <strong>Yes</strong> and take the tick out of <strong>Show</strong>.</li></ol>"
                     "<p><strong>Part 3: two more queries</strong></p><ol><li>Make <strong>Gardeners</strong> with FirstName and Job. The criteria are <strong>*garden*</strong>.</li><li>Make <strong>No job yet</strong> with FirstName, StartDate and Job. The criteria under Job are <strong>Is Null</strong>. Hide the field Job.</li></ol>"
                     "<p>The model answer is a PDF. It shows the design grid of each query, and the result that you should get.</p>"},
        ]})
    return out


VF = [["VolunteerID", "auto"], ["FirstName", "text"], ["Job", "text"], ["StartDate", "date"], ["CanDrive", "yesno"]]
V = [[1, "Amira", "Shop", "2026-01-10", True], [2, "Tom", "Garden", "2026-03-07", False], [3, "Lucia", "Kitchen", "2026-04-18", True], [4, "Daniel", None, "2026-06-06", False], [5, "Priya", "Shop", "2026-05-02", False], [6, "Samir", "Rose garden", "2026-03-01", True],
     [7, "Sofia", "Kitchen", "2026-02-21", False], [8, "Omar", None, "2026-06-13", True], [9, "Grace", "Vegetable garden", "2026-05-31", True], [10, "Leo", "Shop", "2026-02-28", True], [11, "Nadia", None, "2026-04-25", True], [12, "Hugo", "Garden", "2026-06-20", False]]
VOLUNTEERS = table("Volunteers", VF, *V)
VOL_QUERIES = [q("Kitchen or shop", "FirstName", ["Job", {"criteria": '"Kitchen"', "or": '"Shop"'}], of="Volunteers"),
               q("Spring drivers", "FirstName", ["StartDate", {"criteria": "Between #1-Mar-2026# And #31-May-2026#"}], ["CanDrive", {"criteria": "Yes", "show": False}], of="Volunteers"),
               q("Gardeners", "FirstName", ["Job", {"criteria": 'Like "*garden*"'}], of="Volunteers"), q("No job yet", "FirstName", "StartDate", ["Job", {"criteria": "Is Null", "show": False}], of="Volunteers")]

if __name__ == "__main__":
    data = lessons()
    (PC / "section-6.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-6.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
