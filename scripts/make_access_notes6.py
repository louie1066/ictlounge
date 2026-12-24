"""Builds content/access-course/notes-6.json (Access Basic, Section 6 notes). Run: python3 scripts/make_access_notes6.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables and queries; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section5 import q
from make_access_section6 import AND, DATES, LIKE, NULL, OR, REM, T, YESNO


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do, solution):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, "do": do, "solution": solution}


F = [["ItemID", "auto"], ["Item", "text"], ["Colour", "text"], ["Shelf", "number"], ["FoundOn", "date"], ["Returned", "yesno"]]
R = [[1, "Towel", "Blue", 1, "2026-05-02", False], [2, "Goggles", "Black", 2, "2026-05-03", True], [3, "Swim cap", None, 2, "2026-05-09", False], [4, "Water bottle", "Green", 3, "2026-05-16", False], [5, "Beach towel", "Red", 1, "2026-05-23", True],
     [6, "Flip-flops", "Blue", 4, "2026-05-31", False], [7, "Goggles", "Blue", 2, "2026-06-01", False], [8, "Towel", None, 1, "2026-06-06", False], [9, "Umbrella", "Black", 5, "2026-06-13", True], [10, "Watch", None, 3, "2026-06-20", False]]


def pool(*queries, **kw):   # the lost property list of a swimming pool
    return {"file": "swimming-pool", "query": True, "tables": [table("LostItems", F, *R, lock=True)], "tools": [], **({"queries": list(queries)} if queries else {}), "open": "", **kw}


def ask(name, *grid, **kw):
    return q(name, *grid, of="LostItems", **kw)


def grid(name, *g):   # a query that is open in Design View
    return pool(ask(name, *g, view="design"), open=name)


def done(*queries):
    return {"file": "swimming-pool", "query": True, "tables": [table("LostItems", F, *R)], "queries": list(queries)}


NEW = pool(open="LostItems")
START = ["[Create a query in Design View]", "[Add table LostItems]"]
C = []
C.append({
    "id": "and-both-must-be-true", "lesson": "and-both-must-be-true", "title": "AND: both must be true",
    "intro": "<p>With <strong>AND</strong>, a record must pass every rule. Type the rules in the same row of the grid.</p><p>Are both rules about one field? Then type the word And between them, in one box.</p><p>These notes use the lost property list of a swimming pool.</p>",
    "terms": terms("AND", "Criteria row"),
    "steps": ["Say the question in words. Must all the rules be true?", "Type the first rule in the <strong>Criteria</strong> row, under its field.", "Type the next rule in the <strong>same row</strong>, under its field.", "Click <strong>Run</strong>."],
    "access": AND, "images": [img("and-both-must-be-true"), img("two-rules-in-one-box")],
    "example": {"title": "Blue things on shelf 1 or 2", "intro": "<p>Run this query. Then take the rule under Shelf away and run it again.</p>", "base": grid("Blue, low shelf", "Item", ["Colour", {"criteria": '"Blue"'}], ["Shelf", {"criteria": "<=2"}]),
                "explain": ["With both rules you see 2 items: a towel and goggles.", "With only the rule Blue you see 3 items. The flip-flops are on shelf 4.", "A new rule in the same row can only make the result smaller."]},
    "mistakes": [{"wrong": "One rule in the Criteria row and one in the row or", "why": "Then one rule is enough, and you get too many records.", "right": "Both rules in the Criteria row"}, {"wrong": ">=2 <=5", "why": "There is no word between the two rules.", "right": ">=2 And <=5"}],
    "practice": [
        task("Easy", "Blue goggles", "<p>A girl lost her <strong>blue goggles</strong>. Change this query, so that it finds only those.</p>", grid("Blue goggles", "Item", "Colour"), "<p>Type Goggles under Item and Blue under Colour, in the same row. You see 1 record.</p>", ["Column Item: Criteria = Goggles", "Column Colour: Criteria = Blue", "[Run]"], done(ask("Blue goggles", ["Item", {"criteria": '"Goggles"'}], ["Colour", {"criteria": '"Blue"'}]))),
        task("Medium", "The middle shelves", "<p>Make a new query with <strong>Item</strong> and <strong>Shelf</strong>. It finds the items with a shelf number of <strong>3 or more</strong> and <strong>4 or less</strong>. Use the word And.</p>", NEW, "<p>Type &gt;=3 And &lt;=4 under Shelf. You see Water bottle, Flip-flops and Watch.</p>", [*START, "[Add field Item]", "[Add field Shelf]", "Column Shelf: Criteria = >=3 And <=4", "[Run]"], done(ask("Query1", "Item", ["Shelf", {"criteria": ">=3 And <=4"}])))],
    "remember": REM[1]})
C.append({
    "id": "or-either-can-be-true", "lesson": "or-either-can-be-true", "title": "OR: either can be true",
    "intro": "<p>With <strong>OR</strong>, one of the rules is enough. Type the second rule in the row <strong>or</strong>.</p><p>Be careful with the word \u201cand\u201d. In words you say \u201cthe towels <strong>and</strong> the goggles\u201d. But one item is never both, so the query needs OR.</p>",
    "terms": terms("OR", "or row"),
    "steps": ["Type the first value in the <strong>Criteria</strong> row.", "Type the second value in the row <strong>or</strong>, under the same field.", "Is there another rule, such as a colour? Type it in <strong>both</strong> rows.", "Click <strong>Run</strong>."],
    "access": OR, "images": [img("or-one-is-enough"), img("repeat-the-rule")],
    "example": {"title": "Blue goggles or blue towels", "intro": "<p>Run this query. Then take Blue out of the row <strong>or</strong> and run it again. What is new in the result?</p>", "base": grid("Blue goggles or towels", ["Item", {"criteria": '"Goggles"', "or": '"Towel"'}], ["Colour", {"criteria": '"Blue"', "or": '"Blue"'}]),
                "explain": ["With Blue in both rows you see 2 items.", "With Blue only in the first row, the or row finds every towel, of any colour.", "Each row works on its own."]},
    "mistakes": [{"wrong": "\"Towel\" And \"Goggles\"", "why": "No item is a towel and goggles at the same time, so you find nothing.", "right": "\"Towel\" Or \"Goggles\""}, {"wrong": "Typing the second rule only in the first row", "why": "The or row does not know that rule.", "right": "Repeat the rule in the or row"}],
    "practice": [
        task("Easy", "Black or red", "<p>Change this query, so that it finds items that are <strong>Black</strong> or <strong>Red</strong>. Use the row or.</p>", grid("Black or red", "Item", "Colour"), "<p>Type Black in the Criteria row and Red in the row or. You see 3 items.</p>", ["Column Colour: Criteria = Black, or = Red", "[Run]"], done(ask("Black or red", "Item", ["Colour", {"criteria": '"Black"', "or": '"Red"'}]))),
        task("Medium", "Low or high", "<p>Make a new query with <strong>Item</strong> and <strong>Shelf</strong>. It finds what is on shelf <strong>1</strong>, or on shelf <strong>4 or higher</strong>. Use the row or.</p>", NEW, "<p>Type 1 in the Criteria row and &gt;=4 in the row or. You see 5 items.</p>", [*START, "[Add field Item]", "[Add field Shelf]", "Column Shelf: Criteria = 1, or = >=4", "[Run]"], done(ask("Query1", "Item", ["Shelf", {"criteria": "1", "or": ">=4"}])))],
    "remember": REM[2]})
C.append({
    "id": "not-and-empty-fields", "lesson": "not-and-empty-fields", "title": "NOT and empty fields",
    "intro": "<p><strong>Not</strong> finds everything that does not match. It needs a value to compare, so it leaves out empty fields.</p><p><strong>Is Null</strong> finds the empty fields. That is useful when you want to see which facts are missing.</p>",
    "terms": terms("Not", "Empty field", "Is Null"),
    "steps": ["Type <strong>Not</strong> and the value that you want to leave out.", "Run the query. Are records missing? Maybe the field is empty there.", "Do you want the empty ones too? Type <strong>Is Null</strong> in the row <strong>or</strong>."],
    "access": NULL, "images": [img("not-finds-the-others"), img("not-skips-empty-fields")],
    "example": {"title": "Not blue", "intro": "<p>Run this query. Then type <strong>Is Null</strong> in the row or, under Colour, and run it again.</p>", "base": grid("Not blue", "Item", ["Colour", {"criteria": 'Not "Blue"'}]),
                "explain": ["First you see 4 items: they have a colour, and it is not blue.", "With Is Null you see 3 more. Nobody wrote down their colour.", "Is Not Null finds the 7 items that have a colour."]},
    "mistakes": [{"wrong": "\"Is Null\"", "why": "With quotation marks, Access looks for that text.", "right": "Is Null"}, {"wrong": "Not \"Blue\", when you want the unknown colours too", "why": "Not leaves out the empty fields.", "right": "Not \"Blue\" Or Is Null"}],
    "practice": [
        task("Easy", "Which colour is missing?", "<p>Change this query, so that it finds the items with <strong>no colour</strong>. Then somebody can look at them and fill it in.</p>", grid("No colour", "Item", "Colour", "Shelf"), "<p>Type Is Null under Colour. You see Swim cap, Towel and Watch.</p>", ["Column Colour: Criteria = Is Null", "[Run]"], done(ask("No colour", "Item", ["Colour", {"criteria": "Is Null"}], "Shelf"))),
        task("Medium", "Maybe not black", "<p>A man lost something. He does not know the colour, but it was <strong>not black</strong>. Make a new query with <strong>Item</strong> and <strong>Colour</strong>. It finds what is not black, and also the items with <strong>no colour</strong>. Use the row or.</p>", NEW, "<p>Type Not Black in the Criteria row and Is Null in the row or. You see 8 items.</p>", [*START, "[Add field Item]", "[Add field Colour]", "Column Colour: Criteria = Not Black, or = Is Null", "[Run]"], done(ask("Query1", "Item", ["Colour", {"criteria": 'Not "Black"', "or": "Is Null"}])))],
    "remember": REM[3]})
C.append({
    "id": "wildcards", "lesson": "wildcards", "title": "Wildcards",
    "intro": "<p>A <strong>wildcard</strong> stands for letters that you do not know.</p><ul><li><strong>*</strong> stands for any number of characters</li><li><strong>?</strong> stands for exactly one character</li></ul><p>Access puts the word <strong>Like</strong> before the pattern.</p>",
    "terms": terms("Wildcard", "Asterisk (*)", "Question mark (?)", "Like"),
    "steps": ["Write down the letters that you know.", "Put a <strong>*</strong> where any number of letters can be missing.", "Put a <strong>?</strong> for each single letter that you cannot read.", "Run the query. Too many records? Add more letters to the pattern."],
    "access": LIKE, "images": [img("asterisk-patterns"), img("question-mark-one-character")],
    "example": {"title": "All kinds of towels", "intro": "<p>Run this query. Then try <strong>Towel*</strong> in place of <strong>*towel*</strong>. Which item goes away?</p>", "base": grid("Towels", ["Item", {"criteria": 'Like "*towel*"'}], "Colour"),
                "explain": ["*towel* finds 3 items, and one of them is Beach towel.", "Towel* finds only items that start with Towel.", "Capital letters do not matter here."]},
    "mistakes": [{"wrong": "*W for words that start with W", "why": "The * stands for letters before the W, so it finds words that end in W.", "right": "W*"}, {"wrong": "= \"W*\"", "why": "With = in place of Like, the * is a normal star.", "right": "Like \"W*\""}],
    "practice": [
        task("Easy", "It starts with W", "<p>The note says that the item starts with <strong>W</strong>, but the rest is wet and nobody can read it. Change this query, so that it finds these items.</p>", grid("Starts with W", "Item", "Shelf"), "<p>Type W* under Item. You see Water bottle and Watch.</p>", ["Column Item: Criteria = W*", "[Run]"], done(ask("Starts with W", ["Item", {"criteria": 'Like "W*"'}], "Shelf"))),
        task("Medium", "One letter is gone", "<p>The first letter of a label is gone, and the rest says <strong>atch</strong>. Make a new query with <strong>Item</strong> and <strong>FoundOn</strong>. It finds items with exactly <strong>one character</strong> before atch.</p>", NEW, "<p>Type ?atch under Item. You see Watch.</p>", [*START, "[Add field Item]", "[Add field FoundOn]", "Column Item: Criteria = ?atch", "[Run]"], done(ask("Query1", ["Item", {"criteria": 'Like "?atch"'}], "FoundOn")))],
    "remember": REM[4]})
C.append({
    "id": "dates-and-between", "lesson": "dates-and-between", "title": "Dates and Between",
    "intro": "<p><strong>Between</strong> finds everything from one value to another, with both ends. It works with numbers, prices and dates.</p><p>A date in criteria has a <strong>#</strong> before and after it. Before a date is &lt;, and after a date is &gt;.</p>",
    "terms": terms("Between ... And ...", "Number signs (#)"),
    "steps": ["Write down the first and the last value that you want.", "Type <strong>Between</strong>, the first value, <strong>And</strong>, the last value.", "Type the month of a date in letters, such as 5-Mar-2026.", "Run the query and check both ends."],
    "access": DATES, "images": [img("between-includes-both-ends"), img("dates-with-number-signs")],
    "example": {"title": "Found in May", "intro": "<p>Run this query. Then change <strong>31</strong> to <strong>30</strong> and run it again. Which item goes away?</p>", "base": grid("Found in May", "Item", ["FoundOn", {"criteria": "Between #1-May-2026# And #31-May-2026#"}]),
                "explain": ["You see 6 items. Somebody found the flip-flops on 31 May, the last day.", "With 30 May as the last date, the flip-flops are not in the result.", "&lt;#1-Jun-2026# finds the same 6 items here, because there is nothing older than May."]},
    "mistakes": [{"wrong": "Between 1-May-2026 Or 31-May-2026", "why": "Between always goes with And.", "right": "Between 1-May-2026 And 31-May-2026"}, {"wrong": "5/3/2026", "why": "It can be 5 March or 3 May.", "right": "5-Mar-2026"}],
    "practice": [
        task("Easy", "Shelves 2 to 4", "<p>Change this query, so that it finds what is on shelf <strong>2, 3 or 4</strong>. Use Between.</p>", grid("Shelves 2 to 4", "Item", "Shelf"), "<p>Type Between 2 And 4 under Shelf. You see 6 items.</p>", ["Column Shelf: Criteria = Between 2 And 4", "[Run]"], done(ask("Shelves 2 to 4", "Item", ["Shelf", {"criteria": "Between 2 And 4"}]))),
        task("Medium", "The first half of June", "<p>Make a new query with <strong>Item</strong> and <strong>FoundOn</strong>. It finds what came in <strong>from 1 June 2026 to 15 June 2026</strong>. Use Between.</p>", NEW, "<p>Type Between 1-Jun-2026 And 15-Jun-2026 under FoundOn. You see Goggles, Towel and Umbrella.</p>", [*START, "[Add field Item]", "[Add field FoundOn]", "Column FoundOn: Criteria = Between 1-Jun-2026 And 15-Jun-2026", "[Run]"], done(ask("Query1", "Item", ["FoundOn", {"criteria": "Between #1-Jun-2026# And #15-Jun-2026#"}])))],
    "remember": REM[5]})
C.append({
    "id": "yes-no-and-the-right-criteria", "lesson": "yes-no-and-the-right-criteria", "title": "Yes/No fields and the right criteria",
    "intro": "<p>In a Yes/No field, a tick is <strong>Yes</strong> and an empty box is <strong>No</strong>. Type the word with no quotation marks.</p><p>For a longer question, take the sentence apart. Each part becomes one rule under one field.</p>",
    "terms": terms("Yes/No criteria"),
    "steps": ["Say the question in words.", "Take it apart: which field does each part talk about?", "Type a rule for each part. The same row for AND, the row or for OR.", "Run the query.", "Check one record that should be in the result, and one that should not."],
    "access": YESNO, "images": [img("yes-no-criteria"), img("say-it-in-words-first"), img("which-criteria-do-i-need")],
    "example": {"title": "Blue things that are still here", "intro": "<p>\u201cWhich blue things did nobody pick up yet?\u201d Run this query. Then change <strong>No</strong> to <strong>Yes</strong>.</p>", "base": grid("Blue and still here", "Item", ["Colour", {"criteria": '"Blue"'}], ["Returned", {"criteria": "No"}]),
                "explain": ["With No you see 3 items: they have no tick in Returned.", "With Yes you see nothing, because no blue item went back to its owner.", "An empty result can be right. Look in the table to be sure."]},
    "mistakes": [{"wrong": "\"No\"", "why": "The field does not hold text, so Access says: Data type mismatch.", "right": "No"}, {"wrong": "Is Null for a box with no tick", "why": "A Yes/No field is never empty.", "right": "No"}],
    "practice": [
        task("Easy", "Back with the owner", "<p>Change this query, so that it finds the items that <strong>went back</strong> to their owners.</p>", grid("Went back", "Item", "Colour", "Returned"), "<p>Type Yes under Returned. You see 3 items: Goggles, Beach towel and Umbrella.</p>", ["Column Returned: Criteria = Yes", "[Run]"], done(ask("Went back", "Item", "Colour", ["Returned", {"criteria": "Yes"}]))),
        task("Medium", "Three rules", "<p>\u201cDo you have a towel of any kind from May that nobody picked up?\u201d Make a new query with <strong>Item</strong>, <strong>FoundOn</strong> and <strong>Returned</strong>, in this order. The item has the word <strong>towel</strong> in it, and it came in <strong>from 1 to 31 May 2026</strong>.</p>", NEW, "<p>Type *towel* under Item, Between 1-May-2026 And 31-May-2026 under FoundOn, and No under Returned, all in one row. You see 1 item, a towel from 2 May.</p>", [*START, "[Add field Item]", "[Add field FoundOn]", "[Add field Returned]", "Column Item: Criteria = *towel*", "Column FoundOn: Criteria = Between 1-May-2026 And 31-May-2026", "Column Returned: Criteria = No", "[Run]"], done(ask("Query1", ["Item", {"criteria": 'Like "*towel*"'}], ["FoundOn", {"criteria": "Between #1-May-2026# And #31-May-2026#"}], ["Returned", {"criteria": "No"}])))],
    "remember": REM[6]})

if __name__ == "__main__":
    (PC / "notes-6.json").write_text(json.dumps({
        "title": "Section 6 Notes: Better Questions",
        "summary": "Detailed notes for Access Basic Section 6: AND, OR, NOT, empty fields, wildcards, dates, Between and Yes/No fields in query criteria, with diagrams, databases to try and practice tasks.",
        "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote notes-6.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
