"""Builds content/excel-igcse/section-7.json (Excel for IGCSE ICT, Section 7 Interrogating and Checking Data). Run: python3 scripts/make_excel_igcse_section7.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes7.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet or past paper data): the Boat Hire Club bookings (lessons 1-7) and the Harbour Hire exam tasks (lesson 8).
The engine (js/excel-course.js) gained Custom Filters (And / Or, text tests, wildcards), Add Level, Data Validation, error alerts and drop-down lists here.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026.
Facts checked on Microsoft's support pages (22 Dec 2026): the wildcards * and ?, the three alert styles, and that validation only checks typed data."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section2 import chk  # noqa: E402
from make_excel_section6 import filtered, FILTER_BOX  # noqa: E402
from make_excel_igcse_section1 import balance, text  # noqa: E402
from make_excel_igcse_section2 import img, widen, XC  # noqa: E402
from make_excel_igcse_section5 import vals, quiz, fill, code  # noqa: E402
from make_excel_igcse_section6 import put, fn  # noqa: E402

T = {
    "Filter": ("Shows only the rows you ask for and hides the rest. Nothing is deleted.", "Type = Kayak", None),
    "Custom filter": ("Joins two tests on one column with And or Or.", ">=10 And <=20", "And"),
    "Wildcard": ("A symbol that stands for letters you do not know: * for any number, ? for exactly one.", "S* finds Sam and Sofia", "S*"),
    "Sort level": ("One step in a sort. Level 2 only puts rows in order when level 1 is the same.", "Sort by Type, then by Price", None),
    "Data validation": ("A rule that checks data as you type it into a cell.", "whole number, 1 to 8", None),
    "Drop-down list": ("A validation rule that lets you pick from a set list.", "Kayak, Canoe, Paddleboard", None),
    "Error alert": ("The message Excel shows when data breaks the rule.", "\u201cEnter a whole number from 1 to 8\u201d", None),
    "Test plan": ("A table of tests: the data to enter, what should happen and what did happen.", "Enter 9: should be rejected", None),
    "Normal data": ("Sensible data inside the limits. It should be accepted.", "5 (limits 1 to 8)", "5"),
    "Extreme data": ("Data right on the edge of the limits. It should be accepted.", "1 and 8", None),
    "Abnormal data": ("Data that breaks the rule. It should be rejected.", "9, -2 or \u201cfive\u201d", None),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say, "eg": eg}
    if mark:
        t["mark"] = mark
    return t


REM = ["A filter hides rows. It does not delete them.",
       "Filters on two columns work like AND: a row must pass both.",
       "Between includes both end numbers.",
       "For NOT, use \"does not equal\" (<>).",
       "Use * for any number of characters and ? for exactly one. Wildcards work on text, not on numbers.",
       "Sort by the main column first, then add a level for the next column.",
       "Validation checks data you type. It does not stop wrong data that is pasted in or already there.",
       "Use the Stop style to block wrong data. Warning and Information still let it in.",
       "Extreme data is on the limit and is accepted. One step past the limit is abnormal.",
       "Write the expected result before you do the test."]


def rem(*which):
    """Remember lines by number (1 to 10). The boxes are raw HTML."""
    return [REM[n - 1].replace("<", "&lt;").replace(">", "&gt;") for n in which]


CUSTOM_BOX = {"path": "Filter arrow > Number Filters > Between",
              "note": "Excel opens the <strong>Custom AutoFilter</strong> box, with two tests and a choice of <strong>And</strong> or <strong>Or</strong>. For a column of words, the menu says <strong>Text Filters</strong>."}
WILD_BOX = {"path": "Filter arrow > Text Filters > Equals",
            "note": "Type the wildcard in the box, such as <strong>S*</strong>. <strong>Begins With</strong>, <strong>Ends With</strong> and <strong>Contains</strong> are in the same menu and need no wildcard."}
LEVEL_BOX = {"path": "Data > Sort & Filter > Sort", "note": "Choose the first column in <strong>Sort by</strong>, click <strong>Add Level</strong>, then choose the second column in <strong>Then by</strong>."}
LIST_BOX = {"path": "Data > Data Tools > Data Validation",
            "note": "On the <strong>Settings</strong> tab, set <strong>Allow</strong> to <strong>List</strong>. Type the choices in <strong>Source</strong>, with a comma between them, or select cells that hold them."}
WHOLE_BOX = {"path": "Data > Data Tools > Data Validation",
             "note": "Set the rule on the <strong>Settings</strong> tab. Choose the <strong>Style</strong> and type your message on the <strong>Error Alert</strong> tab."}
CIRCLE_BOX = {"path": "Data > Data Tools > Data Validation > Circle Invalid Data", "note": "Use the small arrow beside <strong>Data Validation</strong>. <strong>Clear Validation Circles</strong> takes the rings away."}
EXAM_FILTER = {"exam": True, "title": "Exam tip: count the rows", "note": "After a filter, look at how many records were found. Then check two rows by eye against the question."}
EXAM_WORDS = {"exam": True, "title": "Exam tip: more than, or at least?", "note": "<strong>More than 20</strong> means &gt;20. <strong>20 or more</strong> and <strong>at least 20</strong> mean &gt;=20."}
EXAM_ANDOR = {"exam": True, "title": "Exam tip: \u201cand\u201d can mean Or", "note": "\u201cShow the kayaks and the canoes\u201d needs <strong>Or</strong>. One booking cannot be both a kayak and a canoe."}
EXAM_WILD = {"exam": True, "title": "Exam tip: where does the * go?", "note": "Starts with K is <strong>K*</strong>. Ends with K is <strong>*K</strong>. K anywhere is <strong>*K*</strong>."}
EXAM_SORT = {"exam": True, "title": "Exam tip: keep the rows together", "note": "Click one cell in the table, or select every column of it, before you sort. Never sort one column on its own."}
EXAM_TEST = {"exam": True, "title": "Exam tip: pick the edge numbers", "note": "For limits of 1 to 8, the extreme data is <strong>1</strong> and <strong>8</strong>. Give the exact number, not \u201ca big number\u201d."}

# The Boat Hire Club bookings (made up)
BOOK = [("Sam", "Kayak", "2", "18"), ("Priya", "Canoe", "3", "24"), ("Sofia", "Kayak", "1", "9"), ("Leo", "Paddleboard", "1", "12"), ("Ana", "Canoe", "2", "16"),
        ("Omar", "Paddleboard", "2", "20"), ("Nadia", "Kayak", "2", "15"), ("Kim", "Paddleboard", "1", "10"), ("Lena", "Canoe", "4", "28")]
HEAD = ("Member", "Type", "People", "Price")
W4 = {"A": 98, "B": 124, "C": 96, "D": 84}
TABLE = "A1:D10"
ON = {"box": TABLE, "crit": {}}


def book(crit=None, rows=None, extra=None, nrows=10, **kw):
    """The bookings with filter arrows on (crit: a filter that is already set, such as {"B": {"vals": ["canoe"]}})."""
    sh = {"cells": put([HEAD] + (rows or BOOK), "A", 1) | (extra or {}), "cols": 4, "rows": nrows, "bold": ["A1", "B1", "C1", "D1"], "widths": dict(W4),
          "sort": True, "custom": True, "filter": {"box": TABLE, "crit": crit or {}}, "open": [], "target": []}
    sh.update(kw)
    return sh


def show(label, where, fail="The wrong rows show: {got}."):
    return [filtered(TABLE, label, fail, where)]


def in_order(cell, first, then, label):
    """first and then: (column letter, "asc" or "desc")."""
    return {"type": "sorted", "cell": cell, "by": first[0], "order": first[1], "then": [{"by": then[0], "order": then[1]}], "label": label, "fail": "Not in the right order yet: {got}."}


def rule(cell, is_, label, fail="Check the rule on " "{cell}: {{got}}."):
    return {"type": "validation", "cell": cell, "is": is_, "label": label, "fail": fail.format(cell=cell)}


def form(rows, dv=(), n=6, **kw):
    """A short booking form: name, type and number of people."""
    sh = {"cells": put([("Member", "Type", "People")] + rows, "A", 1), "cols": 3, "rows": n, "bold": ["A1", "B1", "C1"], "widths": {"A": 98, "B": 130, "C": 96}, "valid": True, "dv": list(dv), "open": [], "target": []}
    sh.update(kw)
    return sh


TYPES = "Kayak, Canoe, Paddleboard"
LIST = {"range": "B2:B6", "type": "list", "source": TYPES, "title": "Type", "msg": "Pick a type from the list"}
PEOPLE = {"range": "C2:C6", "type": "whole", "op": "between", "a": 1, "b": 8, "title": "People", "msg": "Enter a whole number from 1 to 8"}
IS_LIST = {"type": "list", "items": ["Kayak", "Canoe", "Paddleboard"]}
IS_18 = {"type": "whole", "op": "between", "a": 1, "b": 8}

PLAN_HEAD = ("Data", "Type of data", "Expected", "Actual")
PLAN_LISTS = [{"range": "B4:B7", "type": "list", "source": "Normal, Extreme, Abnormal"}, {"range": "C4:D7", "type": "list", "source": "Accept, Reject"}]


def lessons():
    out = []

    # 1. Text filters
    out.append({"id": "filter-by-text", "title": "Filter by Text",
                "summary": "Ask a table a question with a text filter, and show more than one value at a time.",
                "steps": [
                    {"type": "learn", "title": "Ask the table a question",
                     "html": "<p>To <strong>interrogate</strong> data means to ask it questions, such as \"Who booked a kayak?\"</p>"
                             "<p>A <strong>filter</strong> answers by hiding the rows you do not need.</p><!--term-->"
                             "<p>This table holds the bookings of a boat hire club. Each heading has a filter arrow <strong>\u25be</strong>.</p>"
                             "<p>Try it:</p><ol><li>Click the arrow in <strong>B1</strong>.</li><li>Untick <strong>(Select All)</strong>.</li><li>Tick <strong>Kayak</strong> and click <strong>OK</strong>.</li></ol>",
                     "terms": [term("Filter")],
                     "image": img("filter-hides-rows", "Five bookings before and after a filter for Kayak. The two canoe rows, 3 and 5, are hidden, and the row numbers 1, 2, 4 and 6 are left"),
                     "excel": FILTER_BOX,
                     "sheet": book(),
                     "after": "<p>Three rows show: Sam, Sofia and Nadia. The row numbers jump from 2 to 4, because row 3 is hidden.</p><p>To see every row again, click <strong>Clear</strong>.</p>",
                     "cheat": [{"code": "Data > Filter", "say": "Puts a filter arrow in each heading"}],
                     "remember": rem(1)},
                    quiz("You filter the Type column to show only Canoe. What happens to the kayak rows?", ["They are hidden", "They are deleted", "They move to the bottom", "They turn grey"],
                         "A filter only hides rows. Clear the filter and they come back.", title="Predict the result"),
                    {"type": "learn", "title": "More than one value",
                     "html": "<p>You can tick <strong>two or more</strong> values. A row shows if it has any one of them.</p>"
                             "<p>Try it: show the <strong>canoes</strong> and the <strong>paddleboards</strong>. Tick both, then click OK.</p>",
                     "sheet": book(),
                     "after": "<p>Six of the nine records show. Only the kayak rows are hidden.</p>",
                     "cheat": [{"code": "Tick two boxes", "say": "Shows rows with either value"}]},
                    fill("Complete the sentences about filters.", ["A filter [[hides]] the rows you do not need.", "Click [[Clear]] to see every row again.", "Tick two values to show rows with [[either]] of them."],
                         ["deletes", "Sort"], "Hidden rows are still in the table, so Clear can bring them back."),
                    code("Your turn: kayaks and canoes",
                         "<p>The club wants to see every booking for a <strong>kayak</strong> or a <strong>canoe</strong>.</p><p>Filter the <strong>Type</strong> column.</p>",
                         book(), "Click the arrow in B1. Untick Paddleboard and leave the other two ticked.",
                         show("Only the kayak and canoe rows show", {"col": "B", "in": ["Kayak", "Canoe"]}), [f"Filter {TABLE} by B: Kayak, Canoe"], excel=EXAM_FILTER),
                    code("Find the mistake: a filter left on",
                         "<p>You want every booking with <strong>1</strong> in the <strong>People</strong> column. There should be three, but only one shows.</p><p>An old filter is still on in the Type column. Clear it, and keep the filter on People.</p>",
                         book({"B": {"vals": ["kayak"]}, "C": {"vals": ["1"]}}), "A funnel on an arrow means a filter is on. Open the arrow in B1 and click Clear Filter From \u201cType\u201d.",
                         show("Every booking for 1 person shows", {"col": "C", "in": ["1"]}), ["No filter", f"Filter {TABLE} by C: 1"]),
                ]})

    # 2. Number filters
    out.append({"id": "filter-by-number", "title": "Filter by Number",
                "summary": "Use number filters to find values that are greater than, between two numbers, or not equal to a number.",
                "steps": [
                    {"type": "learn", "title": "Between two numbers",
                     "html": "<p>Which bookings cost from 10 to 20? That needs <strong>two tests</strong>: 10 or more, <strong>and</strong> 20 or less.</p>"
                             "<p>A <strong>custom filter</strong> joins two tests.</p><!--term-->"
                             "<p>Try it:</p><ol><li>Click the arrow in <strong>D1</strong>.</li><li>Under Number Filters, choose <strong>between</strong>.</li><li>Type <strong>10</strong> in the first box and <strong>20</strong> in the second. Click <strong>OK</strong>.</li></ol>",
                     "terms": [term("Custom filter")],
                     "image": img("filter-between", "A number line from 5 to 30 with the prices of nine bookings. The part from 10 to 20 is shaded, and the prices 10 and 20 on the edges are included"),
                     "excel": CUSTOM_BOX,
                     "sheet": book(),
                     "after": "<p>Six rows show. Kim paid exactly 10 and Omar paid exactly 20, and both are in the answer.</p>",
                     "cheat": [{"code": ">=10 And <=20", "say": "Between 10 and 20, with both ends"}],
                     "remember": rem(3)},
                    quiz("Prices are 9, 10, 16, 20 and 24. How many show with a filter for between 10 and 20?", ["3", "1", "2", "5"],
                         "10, 16 and 20 show. Between includes both end numbers.", title="Predict the result"),
                    {"type": "learn", "title": "Pick the right test",
                     "html": "<p>Read the question slowly. Small words change the test.</p>"
                             "<table class=\"lesson-table\"><thead><tr><th>The question says</th><th>Use</th></tr></thead><tbody>"
                             "<tr><td>more than 20</td><td>greater than 20</td></tr><tr><td>20 or more, at least 20</td><td>greater than or equal to 20</td></tr>"
                             "<tr><td>under 20, less than 20</td><td>less than 20</td></tr><tr><td>20 or less, up to 20</td><td>less than or equal to 20</td></tr>"
                             "<tr><td>not 20</td><td>does not equal 20</td></tr></tbody></table>"
                             "<p>Try it: filter <strong>Price</strong> for <strong>greater than 20</strong>. Then change it to <strong>greater than or equal to 20</strong>.</p>",
                     "sheet": book(),
                     "after": "<p>The first filter shows two rows. The second shows three, because Omar paid exactly 20.</p>",
                     "cheat": [{"code": ">=20", "say": "20 or more: 20 is included"}]},
                    fill("Match the words to the test.", ["at least 5 means [[>=]] 5", "fewer than 5 means [[<]] 5", "not 5 means [[<>]] 5"], [">", "<="], "At least 5 includes 5. Fewer than 5 does not."),
                    code("Your turn: mid-price bookings",
                         "<p>Show the bookings with a <strong>Price</strong> from <strong>15 to 24</strong>. Include both 15 and 24.</p>",
                         book(), "Click the arrow in D1, choose between, then type 15 and 24.",
                         show("Only prices from 15 to 24 show", {"col": "D", "op": ">=", "value": 15, "join": "and", "op2": "<=", "value2": 24}), [f"Filter {TABLE} by D: between 15 and 24"], excel=EXAM_WORDS),
                    code("Your turn: not two people",
                         "<p>Show every booking that is <strong>not</strong> for <strong>2</strong> people. Use one test on the <strong>People</strong> column.</p>",
                         book(), "Click the arrow in C1 and choose does not equal. Type 2 beside it.",
                         show("No booking for 2 people shows", {"col": "C", "op": "<>", "value": 2}), [f"Filter {TABLE} by C: does not equal 2"]),
                    code("Find the mistake: a booking is missing",
                         "<p>The club wants bookings that cost <strong>20 or more</strong>. Omar paid 20, but he is not in the list.</p><p>Fix the filter on <strong>Price</strong>.</p>",
                         book({"D": {"op": ">", "v": 20}}), "The filter says greater than 20. It should be greater than or equal to 20.",
                         show("Every booking of 20 or more shows", {"col": "D", "op": ">=", "value": 20}), [f"Filter {TABLE} by D: greater than or equal to 20"]),
                ]})

    # 3. AND, OR and NOT
    out.append({"id": "and-or-not-in-filters", "title": "AND, OR and NOT in Filters",
                "summary": "Combine tests: filter two columns for AND, use Or in a custom filter, and use does not equal for NOT.",
                "steps": [
                    {"type": "learn", "title": "AND: two columns",
                     "html": "<p>Which <strong>kayak</strong> bookings cost <strong>15 or less</strong>? A row must pass both tests.</p>"
                             "<p>Set a filter on one column, then set another filter on the next column.</p>"
                             "<p>Try it: filter <strong>Type</strong> for Kayak. Then filter <strong>Price</strong> for less than or equal to 15.</p>",
                     "image": img("filter-and-or", "Two overlapping circles, Kayak and 15 or less. With AND only the overlap in the middle is coloured, so a row must pass both tests. With OR both whole circles are coloured, so one test is enough"),
                     "sheet": book(),
                     "after": "<p>Two rows show: Sofia and Nadia. Sam has a kayak, but he paid 18.</p>",
                     "cheat": [{"code": "Type = Kayak, Price <= 15", "say": "Two columns filtered: a row must pass both"}],
                     "remember": rem(2)},
                    {"type": "learn", "title": "OR: one of two tests",
                     "html": "<p>Which bookings were very cheap <strong>or</strong> very expensive? Look for a price <strong>less than 10</strong> or <strong>greater than 25</strong>.</p>"
                             "<p>Try it: open the arrow in <strong>D1</strong>. Set the first test, choose <strong>Or</strong>, then set the second test.</p>",
                     "excel": CUSTOM_BOX,
                     "sheet": book(),
                     "after": "<p>Two rows show: Sofia (9) and Lena (28). With <strong>And</strong> no row would show, because no price is under 10 and over 25 at the same time.</p>",
                     "cheat": [{"code": "<10 Or >25", "say": "A row shows if it passes either test"}]},
                    quiz("A filter on Price has the tests <10 And >25. How many rows show?", ["None", "All of them", "Two", "One"],
                         "No number is less than 10 and greater than 25 at the same time.", title="Predict the result"),
                    {"type": "learn", "title": "NOT: leave one out",
                     "html": "<p>To show everything <strong>but</strong> the canoes, use <strong>does not equal</strong>.</p>"
                             "<p>Try it: open the arrow in <strong>B1</strong>. Under Text Filters, choose <strong>does not equal</strong> and type <strong>Canoe</strong>.</p>",
                     "sheet": book(),
                     "after": "<p>Six rows show. Capital letters do not matter in a filter, so <strong>canoe</strong> works too.</p>",
                     "cheat": [{"code": "<>Canoe", "say": "NOT: every type but Canoe"}],
                     "remember": rem(4)},
                    fill("Pick AND, OR or NOT for each question.", ["Kayaks that cost under 15: [[AND]]", "Prices under 10, and prices over 25: [[OR]]", "Every type but Canoe: [[NOT]]"], ["IF", "SUM"],
                         "The word \"and\" in a question can still mean OR. Ask if one row could pass both tests."),
                    code("Your turn: canoes for a small group",
                         "<p>Show the bookings where <strong>Type</strong> is <strong>Canoe</strong> and <strong>People</strong> is <strong>less than 4</strong>.</p>",
                         book(), "Set two filters: tick Canoe in B1, then use less than 4 in C1.",
                         show("Only canoes for fewer than 4 people show", [{"col": "B", "in": ["Canoe"]}, {"col": "C", "op": "<", "value": 4}]),
                         [f"Filter {TABLE} by B: Canoe", f"Filter {TABLE} by C: less than 4"]),
                    code("Find the mistake: And or Or?",
                         "<p>The club wants the bookings for <strong>1</strong> person and the bookings for <strong>4</strong> people. No rows show.</p><p>Fix the filter on <strong>People</strong>.</p>",
                         book({"C": {"op": "=", "v": 1, "join": "and", "op2": "=", "v2": 4}}), "One booking cannot be for 1 person and for 4 people. Change And to Or.",
                         show("The bookings for 1 person and for 4 people show", {"col": "C", "in": ["1", "4"]}), [f"Filter {TABLE} by C: equals 1 or equals 4"], excel=EXAM_ANDOR),
                ]})

    # 4. Wildcards
    def count(formula=""):
        return book(None, None, {"A12": "Count"} | ({"D12": formula} if formula else {}), 12, filter=None, open=["D12"], target=["D12"])

    out.append({"id": "wildcards", "title": "Wildcards",
                "summary": "Use * and ? to find text when you only know part of it, in a filter and in COUNTIF.",
                "steps": [
                    {"type": "learn", "title": "The star *",
                     "html": "<p>Sometimes you know only part of a word. A <strong>wildcard</strong> stands for the part you do not know.</p><!--term-->"
                             "<p>The star <strong>*</strong> means <strong>any number</strong> of characters, even none.</p>"
                             "<p>Try it: open the arrow in <strong>A1</strong>. Choose <strong>equals</strong> and type <strong>S*</strong>.</p>",
                     "terms": [term("Wildcard")],
                     "image": img("wildcards-star-and-question-mark", "S star finds Sam and Sofia. Star a finds names that end in a, such as Priya, Sofia and Ana. Three question marks find names with exactly three letters, such as Sam, Leo, Ana and Kim"),
                     "excel": WILD_BOX,
                     "sheet": book(),
                     "after": "<p>Sam and Sofia show. Now try <strong>*a</strong> to find the names that end in a.</p>",
                     "cheat": [{"code": "S*", "say": "Starts with S"}, {"code": "*a", "say": "Ends with a"}, {"code": "*di*", "say": "Has di anywhere"}]},
                    {"type": "learn", "title": "The question mark ?",
                     "html": "<p>The question mark <strong>?</strong> means <strong>exactly one</strong> character.</p>"
                             "<p>So <strong>???</strong> finds names with exactly three letters.</p>"
                             "<p>Try it: filter <strong>Member</strong> with <strong>equals</strong> and <strong>???</strong></p>",
                     "sheet": book(),
                     "after": "<p>Sam, Leo, Ana and Kim show. A wildcard does not work on a column of numbers, such as Price.</p>",
                     "cheat": [{"code": "???", "say": "Exactly three characters"}],
                     "remember": rem(5)},
                    quiz("The names are Lena, Leo, Lee and Alex. Which names does Le? find?", ["Leo and Lee", "Lena, Leo and Lee", "Lena only", "All four names"],
                         "Le? needs Le and then exactly one more letter.", title="Predict the result"),
                    {"type": "learn", "title": "Wildcards in COUNTIF",
                     "html": "<p>Wildcards also work in the criteria of <strong>COUNTIF</strong> and <strong>SUMIF</strong>. Put them in quote marks.</p>"
                             "<p>D12 counts the types that start with K.</p>"
                             "<p>Try it: change <strong>\"K*\"</strong> in <strong>D12</strong> to <strong>\"P*\"</strong>.</p>",
                     "sheet": count('=COUNTIF(B2:B10,"K*")'),
                     "after": "<p>There are three kayaks and three paddleboards, so D12 shows 3 both times.</p>",
                     "cheat": [{"code": '=COUNTIF(B2:B10,"K*")', "say": "Count the cells that start with K"}]},
                    fill("Complete the criteria.", ["Starts with B: [[B*]]", "Ends with B: [[*B]]", "B and one more character: [[B?]]"], ["?B", "*B*"], "The wildcard goes where the letters are missing."),
                    code("Your turn: names that end in a",
                         "<p>Use a wildcard to show only the members with a name that <strong>ends in a</strong>.</p>",
                         book(), "Open the arrow in A1, choose equals and type *a. You can also use ends with and type a.",
                         show("Only names that end in a show", {"col": "A", "op": "ends", "value": "a"}), [f"Filter {TABLE} by A: equals *a"], excel=EXAM_WILD),
                    code("Your turn: count with a wildcard",
                         "<p>In <strong>D12</strong>, use COUNTIF to count the members with a name that <strong>starts with L</strong>.</p>",
                         count(), 'The range is A2:A10 and the criteria are "L*".', vals("D", [2], 12) + [fn_countif("D12")], ['D12: =COUNTIF(A2:A10,"L*")']),
                    code("Find the mistake: the wrong wildcard",
                         "<p><strong>D12</strong> should count the names that start with <strong>S</strong>. It shows 0, but Sam and Sofia are in the list.</p><p>Fix the formula in <strong>D12</strong>.</p>",
                         count('=COUNTIF(A2:A10,"S?")'), 'S? only finds names with two letters. Use S*.', vals("D", [2], 12) + [fn_countif("D12")], ['D12: =COUNTIF(A2:A10,"S*")']),
                ]})

    # 5. Two-level sort
    price_first = sorted(BOOK, key=lambda r: (int(r[3]), r[1]))
    out.append({"id": "sort-on-two-levels", "title": "Sort on Two Levels",
                "summary": "Sort a table by one column, then add a level to put equal rows in order by a second column.",
                "steps": [
                    {"type": "learn", "title": "Why two levels?",
                     "html": "<p>Sort the bookings by Type and the three canoes come together. But which canoe comes first?</p>"
                             "<p>A second <strong>sort level</strong> decides that.</p><!--term-->"
                             "<p>Try it:</p><ol><li>Click a cell in the table, then click <strong>Sort</strong>.</li><li>In Sort by, choose <strong>Type</strong>, A to Z.</li><li>Click <strong>Add Level</strong>. In Then by, choose <strong>Price</strong>, Smallest to Largest.</li><li>Click <strong>OK</strong>.</li></ol>",
                     "terms": [term("Sort level")],
                     "image": img("two-level-sort", "A table sorted by Type from A to Z, then by Price from smallest to largest. The canoes are together with prices 16, 24 and 28, then the kayaks with 9, 15 and 18"),
                     "excel": LEVEL_BOX,
                     "sheet": book(filter=None),
                     "after": "<p>Inside each type, the prices go up: 16, 24, 28, then 9, 15, 18, then 10, 12, 20.</p>",
                     "cheat": [{"code": "Sort by Type, then by Price", "say": "Price only decides when Type is the same"}],
                     "remember": rem(6)},
                    quiz("Rows are sorted by Type (A to Z), then by Price (Largest to Smallest). Which row is at the top?", ["Canoe, 28", "Paddleboard, 20", "Canoe, 16", "Kayak, 28"],
                         "Type decides first, so a canoe is at the top. Then the largest canoe price comes first.", title="Predict the result"),
                    fill("Complete the steps of a two-level sort.", ["Click a cell in the table, then click [[Sort]].", "Choose the main column in [[Sort by]].", "Click [[Add Level]].", "Choose the second column in [[Then by]]."], ["Filter", "Clear"],
                         "The main column is always the first level."),
                    code("Your turn: biggest groups first",
                         "<p>Sort the bookings by <strong>People</strong>, <strong>largest to smallest</strong>. Where the number is the same, sort by <strong>Member</strong>, <strong>A to Z</strong>.</p>",
                         book(filter=None), "People is the first level. Click Add Level and choose Member.",
                         [in_order("A2:D10", ("C", "desc"), ("A", "asc"), "The rows are in order by People, then by Member")], ["Sort A2:D10 by C: Largest to Smallest, then by A: A to Z"], excel=EXAM_SORT),
                    code("Find the mistake: the levels are the wrong way round",
                         "<p>This table should be in order by <strong>Type</strong> (A to Z), then by <strong>Price</strong> (largest to smallest). Someone sorted it by Price first, so the types are mixed up.</p><p>Sort it again.</p>",
                         book(rows=price_first, filter=None), "Sort by Type first. Then add a level for Price, Largest to Smallest.",
                         [in_order("A2:D10", ("B", "asc"), ("D", "desc"), "The rows are in order by Type, then by Price")], ["Sort A2:D10 by B: A to Z, then by D: Largest to Smallest"]),
                ]})

    # 6. Drop-down list
    out.append({"id": "drop-down-lists", "title": "Data Validation: Drop-down Lists",
                "summary": "Stop spelling mistakes with a data validation rule that lets people pick from a list.",
                "steps": [
                    {"type": "learn", "title": "Check data as it goes in",
                     "html": "<p>One person types Kayak, another types <strong>Kyak</strong>. A filter for Kayak then misses a row.</p>"
                             "<p><strong>Data validation</strong> checks each entry before it goes into the cell.</p><!--term-->"
                             "<p>One kind of rule is a <strong>drop-down list</strong>.</p><!--term-->"
                             "<p>Try it: click <strong>B4</strong>, then its arrow <strong>\u25be</strong>, and pick a type. Next, type <strong>Kyak</strong> in <strong>B5</strong> and press Enter.</p>",
                     "terms": [term("Data validation"), term("Drop-down list")],
                     "image": img("validation-gate", "Data validation drawn as a gate. Kayak is on the list, so it goes into the cell. Kyak is not on the list, so it is stopped and an error alert shows"),
                     "sheet": form([("Sam", "Kayak", "2"), ("Priya", "Canoe", "3"), ("Leo", "", "1"), ("Kim", "", "1")], [LIST], valid=False, open=["B4", "B5"], target=["B4", "B5"]),
                     "after": "<p><strong>Kyak</strong> is not on the list, so Excel stops it. Click <strong>Cancel</strong> to leave the cell empty, or <strong>Retry</strong> to type again.</p>",
                     "cheat": [{"code": "Allow: List", "say": "Pick from a set list of choices"}]},
                    {"type": "learn", "title": "Make the list",
                     "html": "<p>Now make the rule yourself.</p>"
                             "<ol><li>Select <strong>B2:B6</strong>. (Drag, or type B2:B6 in the Name Box and press Enter.)</li><li>Click <strong>Data Validation</strong>.</li>"
                             "<li>In Allow, choose <strong>List</strong>.</li><li>In Source, type <strong>Kayak, Canoe, Paddleboard</strong></li><li>Click <strong>OK</strong>. Then click <strong>B2</strong> and pick from its arrow.</li></ol>",
                     "excel": LIST_BOX,
                     "sheet": form([("Sam",), ("Priya",), ("Leo",), ("Kim",), ("Lena",)]),
                     "after": "<p>Each cell from B2 to B6 now has the same list.</p>",
                     "cheat": [{"code": "Source: Kayak, Canoe", "say": "Put a comma between the choices"}]},
                    quiz("B2 has the list Kayak, Canoe, Paddleboard with a Stop alert. Someone types Raft. What happens?", ["Excel shows an error alert", "Raft joins the list", "The cell shows #N/A", "Excel changes it to Kayak"],
                         "Raft is not on the list, so it breaks the rule.", title="Predict the result"),
                    {"type": "learn", "title": "What the rule does not check",
                     "html": "<p>Here <strong>B3</strong> already held a mistake <strong>before</strong> the rule was made. The rule did not notice.</p>"
                             "<p>Pasted data is not checked either.</p>"
                             "<p>Try it: click <strong>Circle Invalid Data</strong>. Then pick the right type in <strong>B3</strong>.</p>",
                     "excel": CIRCLE_BOX,
                     "sheet": form([("Sam", "Kayak", "2"), ("Sofia", "Kyak", "1"), ("Leo", "Paddleboard", "1"), ("Ana", "Canoe", "2")], [LIST], open=["B3"], target=["B3"]),
                     "after": "<p>The red ring goes when the data is right.</p>",
                     "cheat": [{"code": "Circle Invalid Data", "say": "Puts a ring round data that breaks a rule"}],
                     "remember": rem(7)},
                    fill("Complete the sentences.", ["Data validation checks data as you [[type]] it.", "In Allow, choose [[List]] for a drop-down list.", "Put a [[comma]] between the choices."], ["print", "full stop"], "The choices go in the Source box."),
                    code("Your turn: paid or not?",
                         "<p>The form needs a <strong>Paid</strong> column. Give <strong>C2:C6</strong> a drop-down list with two choices: <strong>Yes</strong> and <strong>No</strong>.</p><p>Then choose <strong>Yes</strong> for Sam in <strong>C2</strong>.</p>",
                         form([("Sam", "Kayak"), ("Priya", "Canoe"), ("Leo", "Paddleboard"), ("Kim", "Paddleboard"), ("Lena", "Canoe")]) | {"cells": put([("Member", "Type", "Paid"), ("Sam", "Kayak"), ("Priya", "Canoe"), ("Leo", "Paddleboard"), ("Kim", "Paddleboard"), ("Lena", "Canoe")], "A", 1), "target": [f"C{r}" for r in range(2, 7)]},
                         "Select C2:C6, click Data Validation, choose List and type Yes, No in Source.",
                         [rule("C2:C6", {"type": "list", "items": ["Yes", "No"]}, "C2:C6 has a list with Yes and No"), text("C2", "Yes")], ["Validate C2:C6: list Yes, No", "C2: Yes"]),
                    code("Find the mistake: a word in the list is wrong",
                         "<p>Kim booked a <strong>Paddleboard</strong>, but nobody can pick it. The list says <strong>Paddelboard</strong>.</p><ol><li>Fix the list on <strong>B2:B6</strong>.</li><li>Pick <strong>Paddleboard</strong> in <strong>B5</strong>.</li></ol>",
                         form([("Sam", "Kayak", "2"), ("Priya", "Canoe", "3"), ("Ana", "Canoe", "2"), ("Kim", "", "1")], [LIST | {"source": "Kayak, Canoe, Paddelboard"}], open=["B5"], target=["B5"]),
                         "Select B2:B6, click Data Validation and correct the word in Source.",
                         [rule("B2:B6", IS_LIST, "The list on B2:B6 has the right three words"), text("B5", "Paddleboard")], [f"Validate B2:B6: list {TYPES}", "B5: Paddleboard"]),
                ]})

    # 7. Whole numbers, error alerts and test plans
    plan = {"A1": "People:"} | put([PLAN_HEAD, ("5", "Normal", "Accept", "Accept"), ("8",), ("9",), ("-2",)], "A", 3)
    boxes = [f"{c}{r}" for r in (5, 6, 7) for c in "BCD"]
    out.append({"id": "validation-rules-and-test-plans", "title": "Validation Rules and Test Plans",
                "summary": "Allow only whole numbers between two limits, write an error alert, and test the rule with normal, extreme and abnormal data.",
                "steps": [
                    {"type": "learn", "title": "Whole numbers with limits",
                     "html": "<p>A boat can carry from <strong>1 to 8</strong> people. A rule can refuse any other number.</p>"
                             "<p>When data breaks the rule, an <strong>error alert</strong> shows. You write its message.</p><!--term-->"
                             "<p>Try it: type <strong>12</strong> in <strong>C2</strong> and press Enter. Then try <strong>2.5</strong>, and then <strong>4</strong>.</p>",
                     "terms": [term("Error alert")],
                     "excel": WHOLE_BOX,
                     "sheet": form([("Sam", "Kayak"), ("Priya", "Canoe"), ("Leo", "Canoe")], [PEOPLE], valid=False, open=["C2"], target=["C2"]),
                     "after": "<p>12 is too big and 2.5 is not a whole number. A good message says what <strong>is</strong> allowed.</p>",
                     "cheat": [{"code": "Whole number, between, 1, 8", "say": "Allows 1, 2, 3 and so on up to 8"}]},
                    {"type": "learn", "title": "Three styles of alert",
                     "html": "<table class=\"lesson-table\"><thead><tr><th>Style</th><th>What it does</th></tr></thead><tbody><tr><td><strong>Stop</strong></td><td>Keeps the wrong data out</td></tr>"
                             "<tr><td><strong>Warning</strong></td><td>Asks if you are sure, then lets you choose</td></tr><tr><td><strong>Information</strong></td><td>Only tells you</td></tr></tbody></table>"
                             "<p>Try it: C2 has a Stop alert, C3 a Warning and C4 an Information alert. Type <strong>12</strong> in each one.</p>",
                     "sheet": form([("Stop",), ("Warning",), ("Information",)], [PEOPLE | {"range": "C2"}, PEOPLE | {"range": "C3", "style": "warning"}, PEOPLE | {"range": "C4", "style": "information"}], n=5, valid=False,
                                   open=["C2", "C3", "C4"], target=["C2", "C3", "C4"]) | {"cells": put([("Style", "", "People"), ("Stop",), ("Warning",), ("Information",)], "A", 1), "widths": {"A": 130, "B": 60, "C": 96}},
                     "after": "<p>Only the Stop alert keeps 12 out every time.</p>",
                     "cheat": [{"code": "Style: Stop", "say": "Wrong data cannot go in"}],
                     "remember": rem(8)},
                    quiz("A cell allows whole numbers from 1 to 8, with a Warning alert. Someone types 12 and clicks Yes. What is in the cell?", ["12", "8", "Nothing", "#VALUE!"],
                         "A Warning lets the person keep the entry. Only Stop blocks it.", title="Predict the result"),
                    code("Your turn: write the rule",
                         "<p>Give <strong>C2:C6</strong> a rule: a <strong>whole number between 1 and 8</strong>. Use the <strong>Stop</strong> style and type a helpful error message.</p><p>Then test it: type <strong>8</strong> in <strong>C2</strong>.</p>",
                         form([("Sam", "Kayak"), ("Priya", "Canoe"), ("Leo", "Canoe"), ("Kim", "Paddleboard"), ("Lena", "Canoe")], target=[f"C{r}" for r in range(2, 7)]),
                         "Select C2:C6 and click Data Validation. Choose Whole number and between, type 1 and 8, then type a message such as Enter a whole number from 1 to 8.",
                         [rule("C2:C6", IS_18 | {"style": "stop", "msg": True}, "C2:C6 takes whole numbers from 1 to 8, with a Stop alert and a message"), vals_typed("C2", 8)],
                         ["Validate C2:C6: whole number between 1 and 8", "Error alert C2:C6 (stop): Enter a whole number from 1 to 8", "C2: 8"]),
                    {"type": "learn", "title": "Plan your tests",
                     "html": "<p>How do you know a rule works? You <strong>test</strong> it, and you plan the tests first.</p><!--term-->"
                             "<p>Use three types of test data. The limits here are 1 to 8.</p><!--term--><!--term--><!--term-->",
                     "terms": [term("Test plan"), term("Normal data"), term("Extreme data"), term("Abnormal data")],
                     "image": img("test-data-number-line", "A number line from minus 2 to 10 for a rule of 1 to 8. The numbers 2 to 7 are normal, 1 and 8 are extreme, and 0, 9 and beyond are abnormal"),
                     "cheat": [{"code": "Normal: 5", "say": "Inside the limits: accepted"}, {"code": "Extreme: 1, 8", "say": "On the limits: accepted"}, {"code": "Abnormal: 9, five", "say": "Breaks the rule: rejected"}],
                     "remember": rem(9, 10)},
                    fill("A rule allows whole numbers from 10 to 50. Name the type of test data.", ["30 is [[normal]] data.", "50 is [[extreme]] data.", "51 is [[abnormal]] data."], ["live", "sorted"], "50 is on the limit, so it is accepted. 51 is one step past it."),
                    code("Your turn: fill in the test plan",
                         "<p><strong>B1</strong> has the rule: whole numbers from 1 to 8. The first test is done for you.</p>"
                         "<ol><li>For the data <strong>8</strong>, <strong>9</strong> and <strong>-2</strong>, choose the <strong>Type of data</strong>.</li><li>Choose the <strong>Expected</strong> result: Accept or Reject.</li>"
                         "<li>Do each test: type the data in <strong>B1</strong>. Then choose the <strong>Actual</strong> result.</li></ol><p>Each cell with a dotted border has a drop-down list. You can also type the word.</p>",
                         {"cells": plan, "cols": 4, "rows": 7, "bold": ["A1", "A3", "B3", "C3", "D3"], "widths": {"A": 84, "B": 124, "C": 96, "D": 92}, "open": ["B1"], "target": boxes,
                          "dv": [PEOPLE | {"range": "B1"}] + PLAN_LISTS},
                         "8 is on the limit, so it is extreme and accepted. 9 and -2 break the rule, so they are abnormal and rejected.",
                         [plan_cell(f"{c}{r}", w) for r, ws in ((5, ("Extreme", "Accept", "Accept")), (6, ("Abnormal", "Reject", "Reject")), (7, ("Abnormal", "Reject", "Reject"))) for c, w in zip("BCD", ws)],
                         [f"{c}{r}: {w}" for r, ws in ((5, ("Extreme", "Accept", "Accept")), (6, ("Abnormal", "Reject", "Reject")), (7, ("Abnormal", "Reject", "Reject"))) for c, w in zip("BCD", ws)], excel=EXAM_TEST),
                    code("Find the mistake: extreme data is refused",
                         "<p>A test with <strong>1</strong> should be accepted, but the rule on <strong>C2:C6</strong> refuses it. Try it in C2.</p><ol><li>Fix the rule, so it allows whole numbers from <strong>1 to 8</strong>.</li><li>Type <strong>1</strong> in <strong>C2</strong>.</li></ol>",
                         form([("Sam", "Kayak"), ("Priya", "Canoe", "3"), ("Leo", "Canoe", "2")], [PEOPLE | {"a": 2}], open=["C2"], target=["C2"]),
                         "The Minimum is 2. Select C2:C6, click Data Validation and change it to 1.",
                         [rule("C2:C6", IS_18, "C2:C6 allows whole numbers from 1 to 8"), vals_typed("C2", 1)],
                         ["Validate C2:C6: whole number between 1 and 8", "Error alert C2:C6 (stop): Enter a whole number from 1 to 8", "C2: 1"]),
                ]})

    # 8. Quiz and exam tasks
    hire = {"cells": put([HIRE_HEAD] + HIRE, "A", 1) | {"A13": "K hires", "A14": "30 or more"}, "cols": 5, "rows": 14, "bold": [f"{c}1" for c in "ABCDE"], "widths": {"A": 104, "B": 118, "C": 82, "D": 84, "E": 78},
            "sort": True, "custom": True, "open": ["E13", "E14"], "target": ["E13", "E14"]}
    form2 = {"cells": put([("Name", "Boat", "People"), ("Mia",)], "A", 1) | put([("Data", "Type of data"), ("4",), ("6",), ("7",)], "A", 8), "cols": 3, "rows": 11, "bold": ["A1", "B1", "C1", "A8", "B8"],
             "widths": {"A": 84, "B": 130, "C": 96}, "valid": True, "open": [], "target": ["B2", "C2", "B9", "B10", "B11"]}
    out.append({"id": "section-7-quiz-and-exam-task", "title": "Quiz and Exam Task: Harbour Hire",
                "summary": "Check what you know about filters, sorting and validation, then try two exam-style tasks.",
                "steps": [
                    quiz("Which filter shows prices from 5 to 10, with 5 and 10 included?", [">=5 And <=10", ">5 And <10", ">=5 Or <=10", "<5 And >10"], "Both ends are included, so use >= and <=. A price must pass both tests, so use And."),
                    quiz("Which text does the filter B*t find?", ["Boat", "Tab", "Boats", "Coat"], "The word must start with B and end with t."),
                    quiz("You sort by Area, then by Cost. When does Cost decide the order?", ["When two rows have the same Area", "When the Cost is larger", "Only for the first row", "Before Area does"], "The second level only decides between rows that are equal in the first level."),
                    quiz("A rule accepts whole numbers from 10 to 99. Which number is extreme data?", ["99", "100", "50", "9.5"], "99 is on the limit, so it is extreme and accepted. 100 is one step past it."),
                    quiz("You add a validation rule to a column that already has a wrong value. What happens to that value?", ["It stays in the cell", "It is deleted", "It turns red", "It becomes 0"], "Validation checks what you type next. Use Circle Invalid Data to find old mistakes."),
                    {"type": "learn", "title": "Read task 1 first",
                     "html": "<p>Harbour Hire keeps a list of its boat hires: a reference, the boat, the area, the hours and the cost.</p>"
                             "<p>Do these steps in order:</p><ol><li><strong>E13:</strong> count the hires with a reference that starts with <strong>K</strong>. Use COUNTIF and a wildcard.</li>"
                             "<li><strong>E14:</strong> count the hires that cost <strong>30 or more</strong>.</li>"
                             "<li><strong>Sort</strong> the table by <strong>Area</strong> (A to Z), then by <strong>Cost</strong> (largest to smallest).</li>"
                             "<li><strong>Filter</strong> the table to show only the hires with a cost from <strong>18 to 40</strong> that are <strong>not</strong> in the <strong>Bay</strong> area.</li></ol>",
                     "excel": EXAM_WORDS},
                    code("Exam task 1: search the hire list", "<p>Do the four steps above. The table is A1:E11.</p>", hire,
                         'E13 is =COUNTIF(A2:A11,"K*"). For the filter, use between 18 and 40 on Cost, and does not equal Bay on Area.',
                         vals("E", [3, 5], 13) + [fn_countif("E13"), in_order("A2:E11", ("C", "asc"), ("E", "desc"), "The table is in order by Area, then by Cost"),
                          filtered("A1:E11", "Only hires from 18 to 40 that are not in the Bay area show", "The wrong rows show: {got}.", [{"col": "E", "op": ">=", "value": 18, "join": "and", "op2": "<=", "value2": 40}, {"col": "C", "op": "<>", "value": "Bay"}])],
                         ['E13: =COUNTIF(A2:A11,"K*")', 'E14: =COUNTIF(E2:E11,">=30")', "Sort A2:E11 by C: A to Z, then by E: Largest to Smallest", "Filter A1:E11 by E: between 18 and 40", "Filter A1:E11 by C: does not equal Bay"], excel=EXAM_FILTER),
                    code("Exam task 2: a booking form that checks itself",
                         "<ol><li>Give <strong>B2:B6</strong> a drop-down list: <strong>Kayak, Canoe, Sailboat</strong>.</li><li>Give <strong>C2:C6</strong> a rule: whole numbers from <strong>1 to 6</strong>, with a <strong>Stop</strong> alert and your own message.</li>"
                         "<li>Mia wants a <strong>Canoe</strong> for <strong>6</strong> people. Fill in <strong>B2</strong> and <strong>C2</strong>.</li><li>In <strong>B9:B11</strong>, type the type of test data for the People rule: Normal, Extreme or Abnormal.</li></ol>",
                         form2, "Select B2:B6 first and use Data Validation with List. 6 is on the limit and 7 is one step past it.",
                         [rule("B2:B6", {"type": "list", "items": ["Kayak", "Canoe", "Sailboat"]}, "B2:B6 has a list of the three boats"),
                          rule("C2:C6", {"type": "whole", "op": "between", "a": 1, "b": 6, "style": "stop", "msg": True}, "C2:C6 takes whole numbers from 1 to 6, with a Stop alert and a message"),
                          text("B2", "Canoe"), vals_typed("C2", 6), plan_cell("B9", "Normal"), plan_cell("B10", "Extreme"), plan_cell("B11", "Abnormal")],
                         ["Validate B2:B6: list Kayak, Canoe, Sailboat", "Validate C2:C6: whole number between 1 and 6", "Error alert C2:C6 (stop): Enter a whole number from 1 to 6", "B2: Canoe", "C2: 6", "B9: Normal", "B10: Extreme", "B11: Abnormal"], excel=EXAM_TEST),
                    {"type": "learn", "title": "Now try it in Excel", "practice": True,
                     "html": "<p>Open Excel and try both exam tasks in the real program.</p>"
                             "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                             "<li>Do task 1 on the <strong>Hires</strong> sheet and task 2 on the <strong>Form</strong> sheet.</li>"
                             "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                             "<p>The practice file has the data and the steps. Then open the model answer to compare.</p>",
                     "remember": rem(2, 3, 6, 9)},
                ]})
    return out


def fn_countif(cell):
    return chk("uses_function", cell, f"{cell} uses COUNTIF", f"{cell} should use COUNTIF, such as =COUNTIF(A2:A10,\"K*\"). It has {{got}}.", name="COUNTIF")


def vals_typed(cell, n):
    c = chk("value", cell, f"{cell} holds {n}", f"{cell} should hold {n}. It shows {{got}}.")
    c["is"] = n
    return c


def plan_cell(cell, word):
    """A test plan answer: the label and the message do not give it away."""
    what = {"B": "type of data", "C": "expected result", "D": "actual result"}[cell[0]]
    c = text(cell, word)
    return c | {"label": f"The {what} in {cell} is right", "fail": f"Check the {what} in {cell}. It has {{got}}."}


HIRE_HEAD = ("Ref", "Boat", "Area", "Hours", "Cost")
HIRE = [("K01", "Kayak", "Lake", "2", "18"), ("C01", "Canoe", "River", "3", "33"), ("K02", "Kayak", "River", "1", "9"), ("P01", "Paddleboard", "Lake", "2", "20"), ("S01", "Sailboat", "Bay", "3", "60"),
        ("C02", "Canoe", "Lake", "4", "44"), ("K03", "Kayak", "Bay", "2", "18"), ("S02", "Sailboat", "Lake", "2", "40"), ("P02", "Paddleboard", "River", "3", "30"), ("C03", "Canoe", "Bay", "1", "11")]


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    for les in data["lessons"]:   # a sheet with no filter arrows needs no "filter" key
        for st in les["steps"]:
            if st.get("sheet", {}).get("filter", 1) is None:
                del st["sheet"]["filter"]
    (XC / "section-7.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-7.json", sum(len(les["steps"]) for les in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
