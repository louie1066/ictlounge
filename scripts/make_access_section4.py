"""Builds content/access-course/section-4.json (Access Basic, Section 4 Find, Sort and Filter). Run: python3 scripts/make_access_section4.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes4.py. Practice files: scripts/make_access_practice.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Sort and filter).
Checked on 24 Dec 2026 against Microsoft support: Sort records on text, numeric, or date values (right-click and choose a sort; the innermost field first, the outermost last;
all sorts are removed together; empty values come first in ascending order), Find records in an Access database (Home > Find; Look In, Match, Find Next; the Search box),
Apply a filter to view select records (Home > Filter, Selection, Toggle Filter, Advanced > Clear All Filters; filters on different fields join with AND; a new filter on
the same field takes the place of the old one; records stay hidden until the filter is removed).
Not sure (claude/access-course-checks-for-mark.md): Remove Sort or Clear All Sorts, the words in the Selection menu, and what Access asks when a sorted table is closed."""
import json

from make_access_section1 import FIELDS, PC, ROWS, base, chk, img, rec, table

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Sort": "To put records in order by the values in a field.",
    "Ascending": "Going up: A to Z, smallest to largest, or oldest to newest.",
    "Descending": "Going down: Z to A, largest to smallest, or newest to oldest.",
    "Main sort field": "The field that decides the order first.",
    "Second sort field": "The field that decides the order when the main sort field has the same value.",
    "Find": "A tool that takes you to a record that holds the value you type.",
    "Whole Field": "A Find setting. Everything in the field must match what you type.",
    "Any Part of Field": "A Find setting. What you type can be anywhere in the field.",
    "Filter": "To show only the records that match, and hide the others.",
    "Filter by selection": "A quick filter that uses the value you clicked.",
    "Filter list": "A list of the values in a field. Tick the ones you want to see.",
    "Clear All Filters": "A command that removes every filter, so you see all the records again.",
}
REM = {
    1: ["Sorting changes the order of the records.", "It does not change the data in them."],
    2: ["Sort the second field first.", "Sort the main field last."],
    3: ["Find takes you to a record. It does not hide the others.", "If you cannot find a word, try Any Part of Field."],
    4: ["A filter hides records.", "It does not delete them."],
    5: ["With filters on two fields, a record must match both.", "If records seem to be missing, look for a filter and clear it."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
SORT = {"path": "Home > Ascending, or Home > Descending", "mouse": "right-click a value in the field and choose a sort, such as <strong>Sort A to Z</strong>.",
        "note": "To take the sort away, click <strong>Remove Sort</strong> on the Home tab. Microsoft also calls this button <strong>Clear All Sorts</strong>."}
SORT2 = {"mouse": "right-click the second field and sort it. Then right-click the main field and sort it.",
         "note": "You cannot take away only one of the sorts. <strong>Remove Sort</strong> (or <strong>Clear All Sorts</strong>) takes them all away. If Access asks to save changes when you close the table, it means the new order. Your data is saved already."}
FIND = {"path": "Home > Find", "win": "Ctrl + F", "note": "There is also a <strong>Search</strong> box beside the record buttons, under the table. It jumps to the first match while you type."}
MATCH = {"mouse": "click the field first, then open Find and choose a setting in the <strong>Match</strong> list.", "note": "To look in all the fields, choose <strong>Current document</strong> in the <strong>Look In</strong> list."}
SELECT = {"path": "Home > Selection", "mouse": "right-click a value and choose, for example, <strong>Equals \"Dog\"</strong>.", "note": "The menu changes with the field. For numbers and dates it has choices for smaller or bigger values too."}
TICKS = {"path": "Home > Filter", "mouse": "click the arrow beside the field name.", "note": "The same menu has <strong>Text Filters</strong>, <strong>Number Filters</strong> or <strong>Date Filters</strong>, for example for all numbers between 2 and 5."}
CLEAR = {"path": "Home > Advanced > Clear All Filters", "mouse": "right-click a field and choose <strong>Clear filter from</strong> to clear only that one.", "note": "Look under the table, beside the record buttons. The word <strong>Filtered</strong> means that some records are hidden. Click it to switch the filters off or on."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["ArrivalDate", "date"]]
DATES = ["2026-03-05", "2026-01-19", "2026-05-11", "2025-11-02", "2026-04-27", "2025-08-30", "2026-06-08", "2026-02-14"]
A = [[*r[:4], d] for r, d in zip(ROWS, DATES)]
OTHERS = "Some data changed: look at {got}. Click Reset database to start again."
SAME = chk("unchanged", "The data in the records is the same as before", OTHERS)


def arrivals(**kw):   # the animals with the day they came in
    return table("Animals", AF, *A, **kw)


def homes(**kw):      # the animals with Adopted
    return table("Animals", FIELDS, *ROWS, **kw)


def look(*tables, **kw):   # a database to look at: no New and no Delete
    return base(*tables, tools=[], **kw)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "sort-records", "title": "Sort Records",
        "summary": "Put records in order: A to Z, smallest to largest, or oldest to newest.",
        "steps": [
            {"type": "learn", "title": "Put the records in order",
             "html": "<p>Who is the oldest animal at Willow Lane? In a list with no order, you must read every age. If the records are in order of age, the answer is at the top.</p><!--term-->"
                     "<p>A sort moves whole records. Each animal keeps its own species, age and date.</p><p>Try it: click any value under <strong>Age</strong>, then click <strong>Descending</strong>. Who is at the top?</p>",
             "terms": [term("Sort")], "image": img("sort-moves-whole-records"), "base": look(arrivals(lock=True), sort=True),
             "after": "<p>Smudge is at the top, with an age of 9. Click <strong>Remove Sort</strong> to see the first order again.</p><p>The line under a field name shows the <strong>current field</strong>. The sort buttons work on that field.</p>"},
            {"type": "quiz", "ask": "You sort the animals by Age. What happens to their names?", "options": ["Each name moves with its own age", "The names stay where they are", "The names go in order from A to Z", "The names are deleted"], "answer": 0,
             "explain": "A sort moves the whole record, so the name and the age stay together.", "pos": 1},
            {"type": "learn", "title": "Up or down",
             "html": "<p>There are two ways to sort: up or down.</p><!--term--><!--term--><p>Try it: sort <strong>ArrivalDate</strong> both ways. Which animal came first? Which one came last?</p>",
             "terms": [term("Ascending"), term("Descending")], "image": img("ascending-and-descending"), "base": look(arrivals(lock=True), sort=True),
             "after": "<p>Smudge came first, in August 2025. Hazel came last, in June 2026.</p><p>The arrow beside each field name also opens a menu with the two sorts. If a field is empty in some records, those records come first in ascending order.</p>",
             "access": SORT, "cheat": [{"code": "Ascending", "say": "A to Z, smallest to largest, oldest to newest"}, {"code": "Descending", "say": "Z to A, largest to smallest, newest to oldest"}, {"code": "Remove Sort", "say": "Takes every sort away"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You sort this table by AnimalName, descending. Which animal comes first?", "base": base(table("Animals", AF, *A[:6])), "options": ["Smudge", "Biscuit", "Misty", "Rolo"], "answer": 0,
             "explain": "Descending means Z to A for words. S comes after R, so Smudge is first and Rolo is second.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about sorting.", "code": ["A to Z is [[ascending]].", "9, 4, 1 is [[descending]].", "A sort changes the [[order]],", "not the data."], "extra": ["name", "filter"],
             "explain": "Ascending goes up, and descending goes down. The facts in each record stay the same."},
            {"type": "code", "title": "Find the mistake: the wrong way round",
             "html": "<p>A family wants to meet the <strong>youngest</strong> animals first. Somebody sorted the ages, but the oldest animal is at the top.</p><ul><li>Click a value under <strong>Age</strong>.</li><li>Sort the table so that the smallest age comes first.</li></ul>",
             "base": look(arrivals(lock=True, sort=[["Age", "desc"]]), sort=True), "hint": "From small to large is ascending. Click an age, then the button Ascending.",
             "checks": [chk("sorted", "The youngest animals come first", "The table should be sorted by Age, smallest to largest. Now it is: {got}.", by=[["Age"]])], "solution": ["[Sort Age: Smallest to Largest]"]},
            {"type": "code", "title": "Your turn: the newest animals",
             "html": "<p>The centre takes photos of all new animals. Sort the table so that the <strong>newest</strong> arrival is at the top.</p>",
             "base": look(arrivals(lock=True), sort=True), "hint": "The dates are in the field ArrivalDate. Newest to oldest is descending.",
             "checks": [chk("sorted", "The newest arrivals come first", "The table should be sorted by ArrivalDate, newest to oldest. Now it is: {got}.", by=[["ArrivalDate", "desc"]])], "solution": ["[Sort ArrivalDate: Newest to Oldest]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "sort-by-two-fields", "title": "Sort by Two Fields",
        "summary": "Group the records by one field, and put each group in order by a second field.",
        "steps": [
            {"type": "learn", "title": "When one field is not enough",
             "html": "<p>Sort the animals by Species, and the three dogs come together. But in what order are the dogs? That is what a second field is for.</p><!--term--><!--term-->"
                     "<p>This table is sorted by Species, and then by AnimalName. Look at the dogs: Biscuit, Bruno, Rolo.</p>",
             "terms": [term("Main sort field"), term("Second sort field")], "image": img("sort-by-two-fields"), "base": look(arrivals(lock=True, sort=[["Species"], ["AnimalName"]]), sort=True),
             "after": "<p>You often see lists like this:</p><ul><li>a class list by class, then by last name</li><li>a price list by kind of product, then by price</li></ul>"},
            {"type": "quiz", "ask": "A school list is in order of class. Inside each class, the names go from A to Z. Which is the main sort field?", "options": ["The class", "The name", "The age", "Both are the main field"], "answer": 0,
             "explain": "The class decides first. The name only decides the order inside a class.", "pos": 2},
            {"type": "learn", "title": "Start with the second field",
             "html": "<p>In a table, you sort one field at a time. The last sort is the strongest, so you work backwards:</p><ol><li>Sort the <strong>second</strong> field.</li><li>Sort the <strong>main</strong> field.</li></ol>"
                     "<p>Try it: sort <strong>Age</strong> ascending, then <strong>Species</strong> ascending. Now the cats come first, and the youngest cat is at the top.</p>",
             "image": img("second-field-first"), "base": look(arrivals(lock=True), sort=True),
             "after": "<p>To start again, click <strong>Remove Sort</strong>.</p><p>The two fields can go different ways. For example: Species from A to Z, and Age from largest to smallest.</p>",
             "access": SORT2, "cheat": [{"code": "Two sorts", "say": "Second field first, main field last"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You sort this table by Age, ascending. Then you sort it by Species, ascending. Which animal is at the top?", "base": base(table("Animals", AF[:4], *[r[:4] for r in A[:6]])), "options": ["Misty", "Pepper", "Smudge", "Biscuit"], "answer": 0,
             "explain": "Species is the main field, so the cats come first. Misty is 2 and Smudge is 9, so Misty is at the top.", "pos": 0},
            {"type": "fill", "ask": "You want a list by Species, and then by AnimalName. Complete the steps.", "code": ["1. Sort by [[AnimalName]].", "2. Sort by [[Species]].", "The [[last]] sort is the", "main one."], "extra": ["Age", "first"],
             "explain": "The second field goes first, and the main field goes last."},
            {"type": "code", "title": "Find the mistake: the sorts in the wrong order",
             "html": "<p>The centre wants a list by <strong>Species</strong>, with the youngest animal of each species first. Somebody sorted Species first and Age last. So Age is the main field, and the cats are not together.</p><p>Mend the order of the records.</p>",
             "base": look(arrivals(lock=True, sort=[["Age"], ["Species"]]), sort=True), "hint": "The table is in order of Age already. Which field must you sort last?",
             "checks": [chk("sorted", "The table is sorted by Species, then by Age, both ascending", "The main field should be Species, and the second one Age. Now the table is: {got}.", by=[["Species"], ["Age"]])], "solution": ["[Sort Species: A to Z]"]},
            {"type": "code", "title": "Your turn: the oldest of each species",
             "html": "<p>A vet wants to see the older animals of each species first. Sort the table like this:</p><ul><li>main field: <strong>Species</strong>, A to Z</li><li>second field: <strong>Age</strong>, largest to smallest</li></ul>",
             "base": look(arrivals(lock=True), sort=True), "hint": "Start with Age: click an age, then Descending. After that, sort Species.",
             "checks": [chk("sorted", "The main field is Species, A to Z", "The main field should be Species, ascending. Now the table is: {got}.", by=[["Species"]]), chk("sorted", "In each species, the oldest animal comes first", "The second field should be Age, descending. Now the table is: {got}.", by=[["Species"], ["Age", "desc"]])],
             "solution": ["[Sort Age: Largest to Smallest]", "[Sort Species: A to Z]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "find-a-record", "title": "Find a Record",
        "summary": "Go straight to one record, even when you know only a part of the word.",
        "steps": [
            {"type": "learn", "title": "Go straight to it",
             "html": "<p>Somebody phones about Hazel. There may be 500 animals in the table, and you do not want to look through them all.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click any value under <strong>AnimalName</strong>. Find looks in this field.</li><li>Click <strong>Find</strong>. The Find box opens under the table.</li><li>Type <strong>Hazel</strong> in Find What and click <strong>Find Next</strong>.</li></ol>",
             "terms": [term("Find")], "image": img("find-goes-to-a-record"), "base": look(arrivals(lock=True), find=True),
             "after": "<p>Find Next goes on to the next match. When there are no more, Access tells you that it has finished searching.</p>"},
            {"type": "quiz", "ask": "You use Find to look for Hazel. What happens to the other records?", "options": ["They stay where they are", "They are hidden", "They are deleted", "They move to the end"], "answer": 0,
             "explain": "Find only takes you to a record. It does not hide or move anything.", "pos": 3},
            {"type": "learn", "title": "All of it, or a part of it",
             "html": "<p>Click a value under <strong>Species</strong> and look for <strong>pig</strong>. Access finds nothing, but there is a guinea pig in the table. Why? Look at the setting <strong>Match</strong>.</p><!--term--><!--term-->"
                     "<p>Try it: change Match to <strong>Any Part of Field</strong> and click Find Next again.</p>",
             "terms": [term("Whole Field"), term("Any Part of Field")], "image": img("whole-field-or-any-part"), "base": look(arrivals(lock=True), find=True),
             "after": "<p>Capital letters do not matter here: pig, Pig and PIG give the same result.</p><p>With <strong>Look In</strong> you choose the current field or all the fields.</p>",
             "access": FIND, "cheat": [{"code": "Ctrl + F", "say": "Opens Find"}, {"code": "Whole Field", "say": "Everything in the field must match"}, {"code": "Any Part of Field", "say": "The word can be anywhere in the field"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You look for er in the field AnimalName, with Any Part of Field. Where does Access stop?", "base": base(table("Animals", AF[:4], *[r[:4] for r in A[:6]])), "options": ["At Pepper, and then at Clover", "Only at Pepper", "Only at Clover", "Access finds nothing"], "answer": 0,
             "explain": "Both names have er in them: Pepper and Clover. With Whole Field, Access would find nothing.", "pos": 1},
            {"type": "fill", "ask": "Complete the sentences about Find.", "code": ["[[Whole]] Field: all of it", "must match.", "Any [[Part]] of Field: it can", "be anywhere.", "Find [[Next]] goes to the", "next match."], "extra": ["Last", "Number"],
             "explain": "Start with Whole Field when you know the whole word. Try Any Part of Field when you do not."},
            {"type": "code", "title": "Find the mistake: \u201cWe have no guinea pig\u201d",
             "html": "<p>A volunteer looked for <strong>pig</strong> in Species with <strong>Whole Field</strong>. Access found nothing, so he said: \u201cWe have no guinea pig.\u201d That is not true.</p><p>Use the right setting to go to the record of the guinea pig, then click <strong>Submit</strong>.</p>",
             "base": look(arrivals(lock=True), find=True), "hint": "Click a species, open Find, type pig, and choose Any Part of Field in the Match list.", "access": MATCH,
             "checks": [chk("current", "The record of the guinea pig is the current record", "You are not in the record of the guinea pig yet. The current record is: {got}.", find={"Species": "Guinea pig"})], "solution": ["[Find pig in Species, Any Part of Field]"]},
            {"type": "code", "title": "Your turn: happy birthday, Rolo",
             "html": "<p>Rolo has his birthday today. He is <strong>8</strong> now.</p><ul><li>Find the record of <strong>Rolo</strong>.</li><li>Change his age to <strong>8</strong>.</li></ul>",
             "base": look(arrivals(), find=True), "hint": "Click a name first, so that Find looks in AnimalName. When Access is at Rolo, click his age.",
             "checks": [rec("Rolo", "Age", 8, "Rolo is 8 years old"), chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}. Click Reset database to start again.", except_=[{"AnimalID": 4}])],
             "solution": ["[Find Rolo in AnimalName]", "Record 4 (Rolo): Age = 8"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "filter-by-one-value", "title": "Filter by One Value",
        "summary": "Show only the records that you need, with two clicks.",
        "steps": [
            {"type": "learn", "title": "Show only what you need",
             "html": "<p>A family wants a dog. They do not need to see the cats and the rabbits.</p><!--term--><p>This table has a filter: only the dogs show. Look at the record buttons under the table. They say <strong>of 3</strong> and <strong>Filtered</strong>.</p>"
                     "<p>Try it: click <strong>Toggle Filter</strong>. All 8 animals are back. Click it again, and you see only the dogs.</p>",
             "terms": [term("Filter")], "image": img("filter-hides-records"), "base": look(arrivals(lock=True, filter={"Species": ["Dog"]}), filter=True),
             "after": "<p>To toggle means to switch between on and off, like a light.</p>"},
            {"type": "quiz", "ask": "A table has 8 records. With a filter you see 3. Where are the other 5?", "options": ["Still in the table, but hidden", "In a new table", "Deleted", "At the end of the list"], "answer": 0,
             "explain": "A filter only hides records. Switch it off, and you see all 8 again.", "pos": 0},
            {"type": "learn", "title": "Use the value you clicked",
             "html": "<p>The quickest filter starts with a value that you can see.</p><!--term--><ol><li>Click <strong>Cat</strong> in the table.</li><li>Click <strong>Selection</strong>.</li><li>Choose <strong>Equals \"Cat\"</strong>.</li></ol><p>Now you see two cats.</p>",
             "terms": [term("Filter by selection")], "image": img("filter-by-selection-steps"), "base": look(arrivals(lock=True), filter=True),
             "after": "<p>The other choices in the menu:</p><ul><li><strong>Does Not Equal \"Cat\":</strong> every animal that is not a cat</li><li><strong>Contains \"Cat\":</strong> the word can be a part of the value</li><li><strong>Does Not Contain \"Cat\":</strong> the word is nowhere in the value</li></ul>",
             "access": SELECT, "cheat": [{"code": "Selection", "say": "Filters by the value you clicked"}, {"code": "Toggle Filter", "say": "Switches the filter off and on"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click Cat, then Selection, then Does Not Equal \u201cCat\u201d. How many records do you see?", "base": base(table("Animals", AF[:4], *[r[:4] for r in A[:6]])), "options": ["4", "2", "6", "0"], "answer": 0,
             "explain": "There are 6 records, and 2 of them are cats. The filter shows the other 4.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about filters.", "code": ["A filter [[hides]] records.", "[[Selection]] uses the value", "you clicked.", "[[Toggle]] Filter switches it", "off and on."], "extra": ["deletes", "Sort"],
             "explain": "No record is lost when you filter a table."},
            {"type": "code", "title": "Find the mistake: the wrong filter",
             "html": "<p>A family wants to see the <strong>rabbits</strong>. Somebody clicked the wrong value, so only the cats show, and there is no rabbit to click.</p><ul><li>Click <strong>Toggle Filter</strong> to see all the animals.</li><li>Then filter the table so that only the rabbits show.</li></ul>",
             "base": look(arrivals(lock=True, filter={"Species": ["Cat"]}), filter=True), "hint": "When all the animals are back, click the word Rabbit. Then click Selection and choose Equals \"Rabbit\".",
             "checks": [chk("filtered", "You see only the rabbits", "The table should show the 2 rabbits and nothing else. Now there is {got}.", where={"Species": "Rabbit"})], "solution": ["[Toggle Filter]", "[Selection Species: Equals Rabbit]"]},
            {"type": "code", "title": "Your turn: everyone but the dogs",
             "html": "<p>The dogs are going for a walk. Show all the animals that stay at the centre: every animal that is <strong>not</strong> a dog.</p>",
             "base": look(arrivals(lock=True), filter=True), "hint": "Click the word Dog, then Selection. Which choice leaves the dogs out?",
             "checks": [chk("filtered", "You see the 5 animals that are not dogs", "The table should show the 5 animals that are not dogs. Now there is {got}.", where={"Species": ["Cat", "Rabbit", "Guinea pig"]})], "solution": ["[Selection Species: Does Not Equal Dog]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "filter-by-more-fields", "title": "Filter by More Than One Field",
        "summary": "Choose values from a list, use two filters together, and clear them again.",
        "steps": [
            {"type": "learn", "title": "Tick the values you want",
             "html": "<p>What if you want to see the cats <strong>and</strong> the rabbits? Selection uses only one value. A list lets you choose more.</p><!--term-->"
                     "<ol><li>Click the arrow beside <strong>Species</strong>.</li><li>Click <strong>(Select All)</strong> to take away all the ticks.</li><li>Tick <strong>Cat</strong> and <strong>Rabbit</strong>, then click <strong>OK</strong>.</li></ol>",
             "terms": [term("Filter list")], "image": img("filter-list-ticks"), "base": look(homes(lock=True), filter=True),
             "after": "<p>Now you see 4 animals. <strong>(Blanks)</strong> in the list means records where the field is empty.</p>", "access": TICKS},
            {"type": "quiz", "ask": "In the filter list of Species, only Dog and Cat are ticked. Which records do you see?", "options": ["All the dogs and all the cats", "Only animals that are both", "Everything but dogs and cats", "Only the first dog and the first cat"], "answer": 0,
             "explain": "In one list, a record needs only one of the ticked values.", "pos": 1},
            {"type": "learn", "title": "Two filters at once",
             "html": "<p>A family wants a dog that is still at the centre. That is two questions: is it a dog? Is it not adopted?</p><p>Try it:</p><ol><li>Filter <strong>Species</strong>, so that only Dog is ticked.</li><li>Filter <strong>Adopted</strong>, so that only No is ticked.</li></ol><p>You see Biscuit and Rolo. Bruno is a dog too, but he has a home already.</p>",
             "image": img("two-filters-both-match"), "base": look(homes(lock=True), filter=True),
             "after": "<p>Each field has one filter. If you filter Species again, the new filter takes the place of the old one.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "You filter this table: Species is Cat, and Adopted is Yes. Which records do you see?", "base": base(table("Animals", FIELDS, *ROWS[:6])), "options": ["Only Misty", "Misty and Smudge", "Misty and Clover", "Misty, Clover and Smudge"], "answer": 0,
             "explain": "A record must match both filters. Smudge is a cat, but not adopted. Clover is adopted, but not a cat.", "pos": 3},
            {"type": "learn", "title": "Take the filters away",
             "html": "<p>When your work is done, take the filters away. If you forget, the next person may think that records are missing.</p><!--term--><p>This table has two filters. Try it: click <strong>Clear All Filters</strong>.</p>",
             "terms": [term("Clear All Filters")], "image": img("toggle-or-clear"), "base": look(homes(lock=True, filter={"Species": ["Dog"], "Adopted": [False]}), filter=True),
             "after": "<p><strong>Toggle Filter</strong> is for a short look: the filters come back when you click it again. <strong>Clear All Filters</strong> is for the end of your work.</p>",
             "access": CLEAR, "cheat": [{"code": "Filter", "say": "Opens the list with tick boxes"}, {"code": "Two filters", "say": "A record must match both"}, {"code": "Clear All Filters", "say": "Removes every filter"}], "remember": REM[5]},
            {"type": "fill", "ask": "Complete the sentences about two filters.", "code": ["A record must match [[both]]", "filters.", "The word [[Filtered]] means", "some records are hidden.", "At the end, [[clear]] the", "filters."], "extra": ["one", "delete"],
             "explain": "If records seem to be missing, look for the word Filtered under the table."},
            {"type": "code", "title": "Find the mistake: \u201cFive animals are gone!\u201d",
             "html": "<p>A volunteer opens the table and sees only 3 animals. She thinks that somebody deleted the others. Look under the table. What do you see?</p><p>Bring all the records back, and leave <strong>no filter</strong> on the table.</p>",
             "base": look(homes(lock=True, filter={"Adopted": [True]}), filter=True), "hint": "Toggle Filter only switches the filter off. Which button removes it?",
             "checks": [chk("filtered", "There is no filter on the table", "There should be no filter at all. Now there is {got}.", none=True)], "solution": ["[Clear All Filters]"]},
            {"type": "code", "title": "Your turn: a small pet",
             "html": "<p>A family wants a <strong>cat</strong> or a <strong>rabbit</strong> that is <strong>not adopted</strong> yet. Show only the animals that they can choose from.</p>",
             "base": look(homes(lock=True), filter=True), "hint": "You need a filter on Species with two ticks, and a filter on Adopted with one tick.",
             "checks": [chk("filtered", "You see only cats and rabbits that are not adopted", "The table should show the 2 animals that match. Now there is {got}.", where={"Species": ["Cat", "Rabbit"], "Adopted": False})], "solution": ["[Filter Species: Cat; Rabbit]", "[Filter Adopted: No]"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
        "summary": "Check what you know about sorting, finding and filtering, then answer questions about the plants of a garden centre.",
        "steps": [
            {"type": "learn", "title": "Which tool do you need?",
             "html": "<p>You know three tools now. Choose one by looking at the question:</p><ul><li><strong>Sort</strong> when the order matters: the oldest, the cheapest, the newest</li><li><strong>Find</strong> when you need one record</li><li><strong>Filter</strong> when you need a group of records</li></ul><p>You can also use them together. For example: filter the cats, then sort them by age.</p>",
             "image": img("sort-find-or-filter"), "base": look(homes(lock=True), sort=True, find=True, filter=True), "after": "<p>Try all three here before you start the quiz.</p>"},
            {"type": "quiz", "ask": "What does a sort do?", "options": ["It puts the records in a different order", "It hides some of the records", "It changes the values in a field", "It makes a copy of the table"], "answer": 0, "explain": "Only the order changes. The data stays the same.", "pos": 2},
            {"type": "quiz", "ask": "Which list is in descending order?", "options": ["12, 7, 3", "3, 7, 12", "Ant, Bee, Cat", "7, 3, 12"], "answer": 0, "explain": "Descending goes from largest to smallest, or from Z to A.", "pos": 0},
            {"type": "quiz", "ask": "You want a list by Type, and then by Price. Which field do you sort first?", "options": ["Price", "Type", "Both at the same time", "It does not matter"], "answer": 0, "explain": "Price is the second field, so you sort it first. The last sort, Type, is the main one.", "pos": 3},
            {"type": "quiz", "ask": "You look for rose with Whole Field, but the field says Climbing rose. What happens?", "options": ["Access does not find it", "Access finds it", "Access changes it to rose", "Access hides it"], "answer": 0, "explain": "Whole Field needs everything in the field to match. Use Any Part of Field.", "pos": 1},
            {"type": "quiz", "ask": "A filter deletes the records that you do not see.", "options": ["True", "False"], "answer": 1, "explain": "False. A filter only hides them."},
            {"type": "quiz", "ask": "You see only the herbs. The table says Filtered. How do you remove the filter for good?", "options": ["Click Clear All Filters", "Click Remove Sort", "Close the Find box", "Delete the herbs"], "answer": 0, "explain": "Clear All Filters takes every filter away. Toggle Filter would only switch it off for now.", "pos": 2},
            {"type": "quiz", "ask": "One filter shows only trees. A second filter shows only a stock of 0. Which records do you see?", "options": ["Trees with a stock of 0", "All trees, and all plants with a stock of 0", "All plants that are not trees", "Only the first tree"], "answer": 0, "explain": "With two filters, a record must match both.", "pos": 0},
            {"type": "fill", "ask": "Which tool? Complete the lines.", "code": ["The newest plant: [[sort]]", "The record of Basil: [[find]]", "All the trees: [[filter]]"], "extra": ["delete", "import"], "explain": "Order: sort. One record: find. A group: filter."},
            {"type": "code", "project": True, "title": "Project: Garden centre plants",
             "html": "<p>A garden centre has 12 kinds of plants in the table <strong>Plants</strong>. Stock is the number of plants in the shop. The manager has four questions. They are in the table <strong>Answers</strong>.</p>"
                     "<ol><li>Use sort and filter in Plants to find the answers.</li><li>Somebody bought plants today. Find <strong>Thyme</strong> and change its stock to <strong>12</strong>.</li><li>Clear all the filters. Then leave Plants sorted by <strong>Type</strong> (A to Z), and in each type by <strong>Price</strong> (smallest to largest).</li><li>Open <strong>Answers</strong> and type your four answers. For \u201cHow many\u201d, type a number.</li></ol>",
             "base": {"file": "garden-centre", "tables": [PLANTS, ANSWERS], "tools": [], "sort": True, "find": True, "filter": True},
             "hint": "Question 1: sort Price, largest first. Question 2: filter the herbs, then sort Price, smallest first. Question 3: filter Stock and tick only 0. Question 4 needs two filters: Type and Stock. At the end, sort Price first and Type last.",
             "checks": [answer(1, "Silver birch", "Question 1: the plant with the highest price"), answer(2, "Mint", "Question 2: the herb with the lowest price"), answer(3, ["3", "three"], "Question 3: how many plants have a stock of 0"), answer(4, ["2", "two"], "Question 4: how many shrubs are in stock"),
                        rec("Thyme", "Stock", 12, "The stock of Thyme is 12", {"PlantName": "Thyme"}), chk("filtered", "There is no filter on Plants", "Plants should have no filter at all. Now there is {got}.", none=True),
                        chk("sorted", "Plants is sorted by Type, then by Price", "The main field should be Type and the second one Price, both ascending. Now Plants is: {got}.", by=[["Type"], ["Price"]]),
                        chk("unchanged", "The other plants are the same as before", OTHERS, except_=[{"PlantName": "Thyme"}])],
             "solution": ["[Sort Price: Largest to Smallest]", "[Filter Stock: 0]", "[Clear All Filters]", "[Filter Type: Shrub]", "[Selection Stock: Does Not Equal 0]", "[Clear All Filters]", "[Sort Price: Smallest to Largest]", "[Sort Type: A to Z]", "[Find Thyme in PlantName]", "Record 6 (Thyme): Stock = 12",
                          "[Open Answers]", "Record 1: Answer = Silver birch", "Record 2: Answer = Mint", "Record 3: Answer = 3", "Record 4: Answer = 2"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now answer the same questions in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-plants</strong>.</p>"
                     "<p><strong>Part 1: find the answers</strong></p><ol><li>Open the table <strong>Plants</strong>.</li><li>Click a price. On the <strong>Home</strong> tab, click <strong>Descending</strong>. Which plant costs the most?</li><li>Click the arrow beside <strong>Type</strong>, tick only <strong>Herb</strong> and click OK. Sort Price in ascending order. Which herb costs the least?</li>"
                     "<li>Choose <strong>Home</strong> &gt; <strong>Advanced</strong> &gt; <strong>Clear All Filters</strong>. Now find the answers to questions 3 and 4 with filters.</li><li>Clear all the filters again.</li></ol>"
                     "<p><strong>Part 2: find and change</strong></p><ol><li>Click a plant name and press <kbd>Ctrl</kbd> + <kbd>F</kbd>. Find <strong>Thyme</strong>, then click <strong>Cancel</strong>.</li><li>Change its stock to <strong>12</strong>.</li><li>Sort <strong>Price</strong> in ascending order, then <strong>Type</strong> in ascending order.</li></ol>"
                     "<p><strong>Part 3: your answers</strong></p><ol><li>Open the table <strong>Answers</strong> and type your four answers.</li></ol><p>Then open the model answer to compare. The plants there are in the order of PlantID, because a sort does not change the data.</p>"},
        ]})
    return out


def answer(n, want, label):
    return chk("record", label, f"Your answer to question {n} is not right yet. Now it is: {{got}}.", table="Answers", find={"QuestionID": n}, is_={"Answer": want})


PF = [["PlantID", "auto"], ["PlantName", "text"], ["Type", "text"], ["Price", "money"], ["Stock", "number"]]
P = [[1, "Lavender", "Shrub", 6.5, 14], [2, "Basil", "Herb", 2.5, 30], [3, "Sunflower", "Flower", 3, 22], [4, "Silver birch", "Tree", 28, 3], [5, "Mint", "Herb", 2, 0], [6, "Marigold", "Flower", 1.5, 40],
     [7, "Holly", "Shrub", 9, 0], [8, "Apple", "Tree", 24, 5], [9, "Thyme", "Herb", 2.75, 18], [10, "Rose", "Shrub", 12, 9], [11, "Pansy", "Flower", 1.25, 0], [12, "Rosemary", "Herb", 3.5, 11]]
QF = [["QuestionID", "auto"], ["Question", "text"], ["Answer", "text"]]
Q = ["Which plant costs the most?", "Which herb costs the least?", "How many have a stock of 0?", "How many shrubs are in stock?"]
PLANTS = table("Plants", PF, *P)
PLANTS_DONE = table("Plants", PF, *[[*r[:4], 12] if r[1] == "Thyme" else r for r in P])
ANSWERS = table("Answers", QF, *[[i, q, None] for i, q in enumerate(Q, 1)], lock=["Question"])
ANSWERS_DONE = table("Answers", QF, *[[i, q, a] for i, (q, a) in enumerate(zip(Q, ("Silver birch", "Mint", "3", "2")), 1)])

if __name__ == "__main__":
    data = lessons()
    (PC / "section-4.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-4.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
