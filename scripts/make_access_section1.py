"""Builds content/access-course/section-1.json (Access Basic, Section 1 Meet Access). Run: python3 scripts/make_access_section1.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes1.py. Practice files: scripts/make_access_practice.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js).
Checked on 24 Dec 2026 against Microsoft support: Keyboard shortcuts for Access (Ctrl + N, S, +, -, Shift + Enter, Esc, F6, F11, Tab, arrows), Ways to add, edit,
and delete records (star, record buttons, when a record is saved, Esc once and twice, Home > Delete), Guide to the Access user interface and Use the Navigation
Pane (double-click, F11), Create a database in Access (Blank database, name first, Enable Content), Video: Create an Access desktop database (Table1 is not
saved by itself), Decide whether to trust a database, Backup your database in Access (File > Save As > Save Database As), Using Access or Excel to manage your data."""
import json
from pathlib import Path

from make_access_diagrams import ALT

PC = Path(__file__).resolve().parent.parent / "content" / "access-course"
FIELDS = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Adopted", "yesno"]]
ROWS = [[1, "Biscuit", "Dog", 4, False], [2, "Misty", "Cat", 2, True], [3, "Pepper", "Rabbit", 1, False], [4, "Rolo", "Dog", 7, False],
        [5, "Clover", "Rabbit", 3, True], [6, "Smudge", "Cat", 9, False], [7, "Hazel", "Guinea pig", 1, False], [8, "Bruno", "Dog", 5, True]]


def img(name):
    return {"src": f"access-course/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def animals(rows=None, change=None, **kw):
    """The Animals table. rows: how many of ROWS, or a list of rows. change: {AnimalID: {field: value}}."""
    rows = [list(r) for r in (ROWS if rows is None else ROWS[:rows] if isinstance(rows, int) else rows)]
    names = [f[0] for f in FIELDS]
    for r in rows:
        for f, v in (change or {}).get(r[0], {}).items():
            r[names.index(f)] = v
    return {"name": "Animals", "fields": FIELDS, "rows": rows, **kw}


def table(name, fields, *rows, **kw):
    return {"name": name, "fields": fields, "rows": [list(r) for r in rows], **kw}


def base(*tables, **kw):
    return {"file": "willow-lane", "tables": list(tables), **kw}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}   # is_ -> "is"


def rest(*ids, **kw):   # the records that the task does not talk about are as they were
    return chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}. Press Ctrl + Z to undo, or click Reset database to start again.",
               **({"except": [{"AnimalID": i} for i in ids]} if ids else {}), **kw)


def rec(name, field, want, label, find=None):
    return chk("record", label, f"{name}: {field} should be {want}. Now it is: {{got}}.", find=find or {"AnimalName": name}, is_={field: want if want not in ("Yes", "No") else want == "Yes"})


# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Data": "Facts, such as names, dates and prices.",
    "Database": "An organised store of data that you can search quickly.",
    "Object": "A part of an Access database, such as a table, query, form or report.",
    "Navigation Pane": "The list on the left that shows every object in the database.",
    "Ribbon": "The strip of tabs and buttons across the top of Access.",
    "Table": "Data in rows and columns, all about one kind of thing.",
    "Record": "One row of a table. It holds all the facts about one thing.",
    "Field": "One column of a table. It holds one kind of fact.",
    "Datasheet View": "The view that shows a table as rows and columns.",
    "Current record": "The record you are working on now.",
    "Record buttons": "The arrows at the bottom of a table that move you between records.",
    "New record row": "The empty row at the end of a table, marked with a star (*). Type here to add a record.",
    ".accdb": "The ending of a normal Access file name.",
    "Enable Content": "A button that turns on all parts of a database. Click it only if you trust the file.",
}
REM = {
    1: ["A database keeps data in order, so you can find it fast.", "Each table is about one kind of thing."],
    2: ["Double-click an object in the Navigation Pane to open it.", "Tables hold the data."],
    3: ["A record is a row.", "A field is a column."],
    4: ["Press Tab to go to the next field.", "Use the record buttons to go to another record."],
    5: ["Press Esc to undo a change before you leave the record.", "Check before you delete: you may not get the record back."],
    6: ["Access saves a record when you move to another one.", "Press Ctrl + S to save changes to the design of a table."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
OPEN = {"mouse": "double-click the object in the Navigation Pane.", "win": "F11 (show or hide the Navigation Pane)",
        "note": "Each object that you open gets its own tab. Click the × on a tab to close it."}
VIEW = {"path": "Home > View > Datasheet View", "note": "A table opens in this view by itself. You need the ribbon only if you see a different view."}
MOVE = {"win": "Tab (next field)", "note": "<kbd>Shift</kbd> + <kbd>Tab</kbd> goes back. The arrow keys work too. <kbd>Ctrl</kbd> + <kbd>Home</kbd> goes to the first field of the first record, and <kbd>Ctrl</kbd> + <kbd>End</kbd> to the last field of the last record."}
ADD = {"path": "Home > New", "win": "Ctrl + +", "mouse": "click the row with the star.", "note": "New is in the Records group. In a web browser, <kbd>Ctrl</kbd> + <kbd>+</kbd> makes the page bigger, but it adds a record while you work in the practice table here."}
DELETE = {"path": "Home > Delete", "win": "Ctrl + -", "mouse": "click the box at the start of the row, then press <kbd>Delete</kbd>.",
          "note": "Already in another record? <kbd>Ctrl</kbd> + <kbd>Z</kbd> can often undo your last change. Do not count on it for a record that you deleted."}
SAVE = {"win": "Ctrl + S", "mouse": "click <strong>Save</strong>, the small disk near the top of the window.",
        "note": "To save a record and stay in it, press <kbd>Shift</kbd> + <kbd>Enter</kbd>."}
FILE = {"path": "File > New > Blank database", "note": "Type a file name, choose a folder and click <strong>Create</strong>. Access asks for the name first, because it saves your records while you work. To save a copy with a new name later, use <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>."}

DOGS = {"name": "Dogs", "of": "Animals", "fields": ["AnimalName", "Species", "Age"], "where": {"Species": "Dog"}}
FORM = {"name": "Animal form", "of": "Animals"}
REPORT = {"name": "Animal list", "of": "Animals", "title": "Our animals", "fields": ["AnimalName", "Species", "Age"]}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "what-a-database-is", "title": "What a Database Is",
        "summary": "Find out what data and databases are, and when a database is better than a spreadsheet.",
        "steps": [
            {"type": "learn", "title": "Facts in order",
             "html": "<p>Think about a rescue centre with 200 animals. Each animal has a name, a species (the kind of animal it is) and an age. These facts are <strong>data</strong>.</p><!--term-->"
                     "<p>If each animal has a paper card, you must read 200 cards to find all the young cats. A <strong>database</strong> can show them in a second.</p><!--term-->"
                     "<p><strong>Microsoft Access</strong> is a program for making and using databases.</p>",
             "terms": [term("Data"), term("Database")], "image": img("what-a-database-is"),
             "after": "<p>You use databases every day, often without seeing them:</p><ul><li>a library knows who has each book</li><li>a shop knows how many pens are left</li><li>a sports club knows how to contact its members</li><li>a game keeps the best scores</li></ul>"},
            {"type": "quiz", "ask": "What is a database?",
             "options": ["An organised store of data that you can search", "A program that writes and formats letters and reports", "A set of slides that shows facts to people during a talk", "A set of web pages that are linked to each other"],
             "answer": 0, "explain": "A database keeps facts in order, so you can find the ones you need quickly.", "pos": 2},
            {"type": "learn", "title": "Spreadsheet or database?",
             "html": "<p>A spreadsheet also has rows and columns. So why use a database?</p>"
                     "<p>Excel is best for working with numbers. Access is best for keeping a lot of records tidy, even when many people use them.</p>"
                     "<p>All through this course you will help <strong>Willow Lane Animal Rescue</strong>. Here is its table of animals. Try it: click a few boxes and find the age of the rabbit called Clover.</p>",
             "image": img("spreadsheet-or-database"), "base": base(animals(lock=True)),
             "after": "<p>Clover is 3 years old. This table is only about animals. The people who help at the centre would go in a table of their own.</p>",
             "cheat": [{"code": "Data", "say": "Facts, such as names, dates and prices"}, {"code": "Database", "say": "An organised store of data that you can search"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You ask this database for all the rabbits. Which names will you get?", "base": base(animals()),
             "options": ["Pepper and Clover", "Only Pepper", "Clover and Hazel", "Biscuit, Rolo and Bruno"],
             "answer": 0, "explain": "Two animals have Rabbit in the Species column: Pepper and Clover. Hazel is a guinea pig.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about databases.",
             "code": ["Facts, such as names and", "prices, are [[data]].", "A [[database]] keeps them in", "order."],
             "extra": ["paper", "slide"],
             "explain": "Data means facts. A database is an organised store of data."},
            {"type": "code", "title": "Find the mistake: two facts in the wrong places",
             "html": "<p>Someone typed two facts about the last animal in the wrong places. A search for dogs would miss him.</p>"
                     "<ul><li>Find the animal that is called Dog.</li><li>Change AnimalName to <strong>Rolo</strong>.</li><li>Change Species to <strong>Dog</strong>.</li></ul>"
                     "<p>Click a box, take the old word out and type the new one. Then click <strong>Submit</strong>.</p>",
             "base": base(animals(4, {4: {"AnimalName": "Dog", "Species": "Rolo"}}), tools=[]),
             "hint": "It is record 4. Click in the box, press Backspace until the word has gone, then type. Did something go wrong? Press Esc, or click Undo.",
             "checks": [rec("Record 4", "AnimalName", "Rolo", "The name in record 4 is Rolo", {"AnimalID": 4}), rec("Record 4", "Species", "Dog", "The species in record 4 is Dog", {"AnimalID": 4}), rest(4)],
             "solution": ["Record 4: AnimalName = Rolo, Species = Dog"]},
            {"type": "code", "title": "Your turn: answer a visitor's question",
             "html": "<p>A visitor wants to give a home to the oldest animal.</p><ul><li>Look down the <strong>Age</strong> column.</li><li>Click any box in the row of the oldest animal.</li><li>Click <strong>Submit</strong>. Do not change anything.</li></ul>",
             "base": base(animals(), tools=[]),
             "hint": "Look for the biggest number in the Age column. The coloured row is the one that you chose.",
             "checks": [chk("current", "You chose the oldest animal", "The oldest animal is in a different row. You are in {got}.", find={"AnimalName": "Smudge"}), rest()],
             "solution": ["[Go to record 6 (Smudge)]"]},
        ]})

    # ---------- Lesson 2 ----------
    three = [animals(4), table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["HelpDay", "text"]], [1, "Ines", "Monday"], [2, "Tom", "Friday"], [3, "Aisha", "Monday"]),
             table("Food", [["FoodID", "auto"], ["FoodName", "text"], ["Bags", "number"]], [1, "Dog biscuits", 12], [2, "Hay", 5], [3, "Cat food", 2])]
    out.append({
        "id": "the-access-window", "title": "The Access Window",
        "summary": "Find the ribbon and the Navigation Pane, and open tables, queries, forms and reports.",
        "steps": [
            {"type": "learn", "title": "Around the Access window",
             "html": "<p>An Access database is one file with many parts inside it. Each part is an <strong>object</strong>.</p><!--term-->"
                     "<p>The <strong>Navigation Pane</strong> lists them all. It is like a contents page for your database.</p><!--term-->"
                     "<p>The buttons are on the <strong>ribbon</strong>, as in Word and Excel.</p><!--term-->",
             "terms": [term("Object"), term("Navigation Pane"), term("Ribbon")], "image": img("access-window"),
             "after": "<p>The object that you open fills the big space in the middle.</p>"},
            {"type": "quiz", "ask": "You want to see a list of every table and report in a database. Where do you look?",
             "options": ["In the Navigation Pane", "On the ribbon", "At the bottom of the table", "In the file name"],
             "answer": 0, "explain": "The Navigation Pane is on the left. It shows every object, sorted into groups such as Tables and Reports.", "pos": 1},
            {"type": "learn", "title": "Open an object",
             "html": "<p>Four kinds of object do most of the work:</p><ul><li>a <strong>table</strong> holds the data</li><li>a <strong>query</strong> asks the data a question</li><li>a <strong>form</strong> shows one record in a clear way</li><li>a <strong>report</strong> is ready to print</li></ul>"
                     "<p>Try it: double-click <strong>Animals</strong> in the Navigation Pane (on a phone, tap it once). Then open the other three objects.</p>",
             "image": img("four-kinds-of-object"), "base": base(animals(5), queries=[DOGS], forms=[FORM], reports=[REPORT], open=""),
             "after": "<p>All four show the same animals. The data is kept only in the table. The other objects get it from there.</p>",
             "access": OPEN,
             "cheat": [{"code": "Double-click", "say": "Opens an object in the Navigation Pane"}, {"code": "F11", "say": "Shows or hides the Navigation Pane"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The table Animals is open. You double-click Animal form in the Navigation Pane. What happens to the table?",
             "options": ["It stays open in its own tab", "It closes and loses its data", "It turns into a form", "It moves to another file"],
             "answer": 0, "explain": "Each open object has its own tab. Click the tab with the name Animals to go back to the table.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about the Access window.",
             "code": ["The [[Navigation Pane]]", "lists every object.", "[[Tables]] hold the data."],
             "extra": ["ribbon", "Reports"],
             "explain": "Open an object from the Navigation Pane. Queries, forms and reports show data that is kept in the tables."},
            {"type": "code", "title": "Find the mistake: the wrong object",
             "html": "<p>Sam wants to type in some new facts, but nothing happens when he types. He has opened a <strong>report</strong>. A report is for reading and printing.</p>"
                     "<p>Open the object that holds the data, then click <strong>Submit</strong>.</p>",
             "base": base(animals(5), queries=[DOGS], forms=[FORM], reports=[REPORT], open="Animal list"),
             "hint": "Look under the word Tables in the Navigation Pane. Double-click the name. On a phone, tap the Navigation Pane bar first.",
             "checks": [chk("open", "The table Animals is open", "Open the table Animals. The object you can see now is: {got}.", name="Animals")],
             "solution": ["[Open Animals]"]},
            {"type": "code", "title": "Your turn: is there enough cat food?",
             "html": "<p>This database has three tables. The centre needs to know how much cat food is left.</p><ul><li>Open the table that can tell you.</li><li>Click a box in the row about cat food.</li></ul>",
             "base": base(*three, tools=[]),
             "hint": "Animals are in one table, people are in another. Which table is about food? Open it, then click Cat food.",
             "checks": [chk("open", "The table Food is open", "Open the table about food. The object you can see now is: {got}.", name="Food"),
                        chk("current", "You are in the row about cat food", "Click a box in the row Cat food. You are in {got}.", table="Food", find={"FoodName": "Cat food"})],
             "solution": ["[Open Food]", "[Go to record 3 (Cat food)]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "tables-records-and-fields", "title": "Tables, Records and Fields",
        "summary": "Learn the names for the parts of a table, and why each field holds only one kind of fact.",
        "steps": [
            {"type": "learn", "title": "Rows and columns with names",
             "html": "<p>In Access, all the data is in <strong>tables</strong>.</p><!--term--><p>Each row is a <strong>record</strong>. The record for Misty holds everything we know about Misty.</p><!--term-->"
                     "<p>Each column is a <strong>field</strong>. The name of the field is at the top.</p><!--term-->",
             "terms": [term("Table"), term("Record"), term("Field")], "image": img("table-record-field"),
             "after": "<p>Where a record and a field meet, you find one fact. Misty and Age meet at the number 2, so Misty is 2 years old.</p>"},
            {"type": "quiz", "ask": "How many records does this table have?", "base": base(animals(3)),
             "options": ["3", "4", "5", "15"],
             "answer": 0, "explain": "There is one record for each animal, so there are 3. The top row has the field names. It is not a record. The table has 5 fields.", "pos": 1},
            {"type": "learn", "title": "One fact in each field",
             "html": "<p>When you open a table, you see it in <strong>Datasheet View</strong>.</p><!--term-->"
                     "<p>Keep one kind of fact in each field. If you type <strong>Cat, 9 years</strong> in Species, Access cannot sort the animals by age.</p>"
                     "<p>Try it: look at the bottom of the table. It tells you how many records there are. The box at the start of each row selects the whole record.</p>",
             "terms": [term("Datasheet View")], "image": img("one-fact-in-each-field"), "base": base(animals(lock=True)),
             "after": "<p>The first field, AnimalID, is a number that is different for every animal. Two dogs can both be called Rolo, but they never have the same AnimalID.</p>",
             "access": VIEW,
             "cheat": [{"code": "Record", "say": "One row: all the facts about one thing"}, {"code": "Field", "say": "One column: one kind of fact"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A new animal comes to the centre and you add it to the table. What changes?",
             "options": ["There is one more record", "There is one more field", "There is one more table", "There is one more database"],
             "answer": 0, "explain": "Each animal is a record, so the table gets one more row. The fields stay the same.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about a table.",
             "code": ["A [[record]] is a row.", "A [[field]] is a column."],
             "extra": ["report", "ribbon"],
             "explain": "A record holds all the facts about one thing. A field holds one kind of fact about every thing."},
            {"type": "code", "title": "Find the mistake: two facts in one field",
             "html": "<p>One record has two facts in the Species field, and its Age field is empty.</p><ul><li>Find that record.</li><li>Make the Species field say only <strong>Cat</strong>.</li><li>Type the age in the Age field, as a number.</li></ul>",
             "base": base(animals(6, {6: {"Species": "Cat, 9 years", "Age": None}}), tools=[]),
             "hint": "It is the record for Smudge. Click at the end of Cat, 9 years and press Backspace until only Cat is left. Then type 9 in the Age field.",
             "checks": [rec("Smudge", "Species", "Cat", "Smudge's species is Cat"), rec("Smudge", "Age", 9, "Smudge's age is 9"), rest(6)],
             "solution": ["Record 6 (Smudge): Species = Cat, Age = 9"]},
            {"type": "code", "title": "Your turn: finish Hazel's record",
             "html": "<p>Hazel's record is not finished. Here is her card:</p><ul><li>Species: <strong>Guinea pig</strong></li><li>Age: <strong>1</strong></li></ul><p>Type the two facts in the right fields.</p>",
             "base": base(animals(change={7: {"Species": None, "Age": None}}), tools=[]),
             "hint": "Hazel is record 7. Click the empty box in the Species column of her row and type. Then do the same in the Age column.",
             "checks": [rec("Hazel", "Species", "Guinea pig", "Hazel's species is Guinea pig"), rec("Hazel", "Age", 1, "Hazel's age is 1"), rest(7)],
             "solution": ["Record 7 (Hazel): Species = Guinea pig, Age = 1"]},
        ]})

    # ---------- Lesson 4 ----------
    people = [("Ines", "Monday"), ("Tom", "Friday"), ("Aisha", "Monday"), ("Leo", "Sunday"), ("Mei", "Tuesday"), ("Sofia", "Saturday"), ("Daniel", "Friday"), ("Nadia", "Sunday"), ("Kofi", "Tuesday"), ("Ella", "Thursday"), ("Ravi", "Monday"), ("Hana", "Saturday"), ("Omar", "Sunday"), ("Yuki", "Thursday")]
    out.append({
        "id": "move-around-a-table", "title": "Move Around a Table",
        "summary": "Move from field to field with the keyboard, and jump to any record with the record buttons.",
        "steps": [
            {"type": "learn", "title": "From field to field",
             "html": "<p>You can click any field with the mouse. When you have a lot to type, the keyboard is quicker.</p>"
                     "<p>Access marks the row that you are in. It is the <strong>current record</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Biscuit</strong> and press <kbd>Tab</kbd> a few times. At the end of the row, Tab goes to the next record. On a phone, tap the fields.</p>",
             "terms": [term("Current record")], "image": img("move-from-field-to-field"), "base": base(animals(5), tools=[]),
             "after": "<p>When you arrive with Tab, the whole fact is selected. If you type now, your typing takes its place. To change only a part of it, click in the field first.</p>",
             "access": MOVE,
             "cheat": [{"code": "Tab", "say": "Goes to the next field"}, {"code": "Shift + Tab", "say": "Goes back to the field before"}, {"code": "Down arrow", "say": "Goes to the same field in the next record"}]},
            {"type": "quiz", "ask": "You are in the Species field. Which key takes you to the Age field beside it?",
             "options": ["Tab", "Esc", "F11", "Delete"],
             "answer": 0, "explain": "Tab goes to the next field. Shift + Tab goes back.", "pos": 0},
            {"type": "learn", "title": "Jump to a record",
             "html": "<p>A real table can have thousands of records. The <strong>record buttons</strong> save you a lot of scrolling.</p><!--term-->"
                     "<p>Try it: click the button for the last record. Then type <strong>3</strong> in the number box and press <kbd>Enter</kbd>.</p>",
             "terms": [term("Record buttons")], "image": img("record-buttons"), "base": base(animals(), tools=[]),
             "after": "<p>The number in the box is the place of the record in the list. It is not always the same as the AnimalID.</p>",
             "access": {"mouse": "click the arrows at the bottom of the table.", "win": "Ctrl + Down arrow (last record)", "note": "<kbd>Ctrl</kbd> + <kbd>Up arrow</kbd> goes to the first record."},
             "cheat": [{"code": "Record: 3 of 8", "say": "The current record. Type a number and press Enter to go there"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The current record is 3. You click Next record twice, and then Previous record once. Which record are you in?",
             "options": ["Record 4", "Record 3", "Record 5", "Record 6"],
             "answer": 0, "explain": "Two steps forward from 3 is 5. One step back from 5 is 4.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about moving around.",
             "code": ["Press [[Tab]] for the next", "field.", "The [[record buttons]] take", "you to another record."],
             "extra": ["Esc", "ribbon"],
             "explain": "Tab moves between fields. The record buttons are at the bottom of the table."},
            {"type": "code", "title": "Find the mistake: a change in the wrong record",
             "html": "<p>It was Pepper's birthday, so someone changed an age to 2. But they were in the wrong record: they changed <strong>Rolo's</strong> age.</p><ul><li>Rolo is really <strong>7</strong>.</li><li>Pepper is now <strong>2</strong>.</li></ul><p>Put both ages right.</p>",
             "base": base(animals(change={4: {"Age": 2}}), at=4, tools=[]),
             "hint": "Look at the name before you type. Rolo is record 4 and Pepper is record 3. Use the Up arrow to go from Rolo's age to Pepper's age.",
             "checks": [rec("Rolo", "Age", 7, "Rolo's age is 7"), rec("Pepper", "Age", 2, "Pepper's age is 2"), rest(3, 4)],
             "solution": ["Record 4 (Rolo): Age = 7", "Record 3 (Pepper): Age = 2"]},
            {"type": "code", "title": "Your turn: record 11",
             "html": "<p>This table is longer. The volunteer in record 11 wants to help on a different day.</p><ul><li>Type <strong>11</strong> in the number box at the bottom and press <kbd>Enter</kbd>.</li><li>Change HelpDay from Monday to <strong>Friday</strong>.</li></ul>",
             "base": base(table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["HelpDay", "text"]], *[(k, *p) for k, p in enumerate(people, 1)]), tools=[]),
             "hint": "Record 11 is Ravi. Go to the HelpDay field in his row and type Friday.",
             "checks": [chk("record", "Ravi helps on Friday", "Ravi: HelpDay should be Friday. Now it is: {got}.", find={"VolunteerID": 11}, is_={"HelpDay": "Friday"}),
                        chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}. Press Ctrl + Z to undo, or click Reset database to start again.", **{"except": [{"VolunteerID": 11}]})],
             "solution": ["Record 11 (Ravi): HelpDay = Friday"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "add-change-and-delete-records", "title": "Add, Change and Delete a Record",
        "summary": "Type a new record, undo a change with Esc, and delete a record safely.",
        "steps": [
            {"type": "learn", "title": "Add a record",
             "html": "<p>New records always go at the end of the table, in the <strong>new record row</strong>.</p><!--term-->"
                     "<p>While you type, a <strong>pencil</strong> shows at the start of the row. It means that this record is not saved yet. When you go to another record, the pencil goes away and the record is saved.</p>"
                     "<p>Try it: click <strong>New</strong> and type <strong>Poppy</strong>. Press <kbd>Tab</kbd> and type <strong>Goat</strong>. Press <kbd>Tab</kbd> and type <strong>2</strong>. Then click another record.</p>",
             "terms": [term("New record row")], "image": img("add-a-record"), "base": base(animals(), tools=["new"]),
             "after": "<p>You did not type the AnimalID. Access gives each new record the next number. It does not fill the gaps, so some numbers can be missing from the list. That is fine.</p>",
             "access": ADD,
             "cheat": [{"code": "Ctrl + +", "say": "Goes to the new record row"}, {"code": "*", "say": "Marks the new record row"}, {"code": "Pencil", "say": "This record is not saved yet"}]},
            {"type": "quiz", "ask": "There is a pencil at the start of a row. What does it tell you?",
             "options": ["The record is being changed and is not saved yet", "The record is locked", "The record is the last one in the table", "The record has a spelling mistake"],
             "answer": 0, "explain": "The pencil goes away when the record is saved. That happens when you go to another record.", "pos": 1},
            {"type": "learn", "title": "Undo a change, or delete a record",
             "html": "<p>Did you type in the wrong place? If you are still in the record, press <kbd>Esc</kbd>. Once puts the field back. Twice puts the whole record back.</p>"
                     "<p>Deleting takes away the whole record, so Access asks you first. Read the name before you click Yes.</p>"
                     "<p>Try it: change Rolo's age and press <kbd>Esc</kbd> (or click <strong>Undo</strong>). Then click <strong>Hazel</strong> and click <strong>Delete</strong>.</p>",
             "image": img("undo-or-delete"), "base": base(animals()),
             "after": "<p>Hazel's number, 7, is now missing from the list. The other animals keep their own numbers.</p>",
             "access": DELETE,
             "cheat": [{"code": "Esc", "say": "Undoes the change in this field. Press it again to undo the whole record"}, {"code": "Ctrl + -", "say": "Deletes the current record. Access asks you first"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Rolo's age is 7. You type 8 in its place. You are still in the field, and you press Esc once. What is Rolo's age now?",
             "options": ["7", "8", "The field is empty", "87"],
             "answer": 0, "explain": "The change was not saved yet, so Esc brings back the 7.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about changing records.",
             "code": ["The star marks the", "[[new record row]].", "Press [[Esc]] to undo a", "change in a field."],
             "extra": ["Navigation Pane", "Tab"],
             "explain": "Type in the row with the star to add a record. Esc works while you are still in the record."},
            {"type": "code", "title": "Find the mistake: one cat, two records",
             "html": "<p>Two people typed in the same cat. Now the centre thinks it has two cats called Misty.</p><ul><li>Keep the first record, with AnimalID <strong>2</strong>.</li><li>Delete the second one, with AnimalID <strong>6</strong>.</li></ul>",
             "base": base(animals([*ROWS[:5], [6, "Misty", "Cat", 2, True], [7, "Hazel", "Guinea pig", 1, False]]), tools=["delete"]),
             "hint": "Click a box in the row with AnimalID 6. Click Delete, read the question, then click Yes. Did you delete the wrong one? Click Reset database.",
             "checks": [chk("records", "Misty is in the table once", "Misty should be in the table once. She is there {got} times.", find={"AnimalName": "Misty"}, is_=1),
                        chk("records", "The record with AnimalID 6 has gone", "Delete the record with AnimalID 6 and keep the one with AnimalID 2.", find={"AnimalID": 6}, is_=0), rest(6)],
             "solution": ["Delete record 6 (Misty)"]},
            {"type": "code", "title": "Your turn: a busy morning",
             "html": "<p>Two things happened today:</p><ul><li>A goat came in. Add a record: AnimalName <strong>Poppy</strong>, Species <strong>Goat</strong>, Age <strong>2</strong>. She is not adopted.</li><li>A family took <strong>Biscuit</strong> home. Tick the Adopted box in his record.</li></ul>",
             "base": base(animals()),
             "hint": "Click New to go to the row with the star. The box for AnimalID fills in by itself. For Biscuit, click the box in the Adopted column of his row.",
             "checks": [chk("record", "There is a record for Poppy, a goat of 2 years old", "Check the new record: the name is Poppy, the species is Goat and the age is 2. Wrong or missing: {got}.", find={"AnimalName": "Poppy"}, is_={"Species": "Goat", "Age": 2, "Adopted": False}),
                        chk("records", "There are 9 records", "The table should have 9 records. It has {got}.", is_=9), rec("Biscuit", "Adopted", "Yes", "Biscuit is adopted"), rest(1)],
             "solution": ["New record: AnimalName = Poppy, Species = Goat, Age = 2, Adopted = No", "Record 1 (Biscuit): Adopted = Yes"]},
        ]})

    # ---------- Lesson 6 ----------
    visits = [["VisitID", "auto"], ["AnimalName", "text"], ["Reason", "text"]]
    out.append({
        "id": "saving-in-access", "title": "Saving in Access",
        "summary": "Learn what Access saves for you, what you must save yourself, and when to click Enable Content.",
        "steps": [
            {"type": "learn", "title": "Who saves what?",
             "html": "<p>In Word, you save your work with Ctrl + S. Access works in a different way.</p><ul><li><strong>Records:</strong> Access saves a record for you when you go to another one.</li><li><strong>Design:</strong> you save the design of a table, such as its name and its fields.</li></ul>"
                     "<p>A new table is called <strong>Table1</strong> until you save it. Try it: press <kbd>Ctrl</kbd> + <kbd>S</kbd> (or click <strong>Save</strong>) and give the table the name <strong>Visits</strong>.</p>",
             "image": img("who-saves-what"), "base": base(table("Table1", visits, [1, "Misty", "Check-up"], [2, "Rolo", "Sore paw"], unsaved=True)),
             "after": "<p>Look at the Navigation Pane: the new name is there too. If you close a new table before you save it, Access asks you what to do.</p>",
             "access": SAVE,
             "cheat": [{"code": "Ctrl + S", "say": "Saves changes to the design of a table"}, {"code": "Shift + Enter", "say": "Saves the current record, and you stay in it"}]},
            {"type": "quiz", "ask": "You change an age and then click another record. What must you do to save the new age?",
             "options": ["Nothing. It is saved already", "Press Ctrl + S twice", "Close Access", "Click Enable Content"],
             "answer": 0, "explain": "Access saves a record when you go to another one.", "pos": 3},
            {"type": "learn", "title": "The database file",
             "html": "<p>The whole database, with all its objects, is one file. Its name ends in <strong>.accdb</strong>.</p><!--term-->"
                     "<p>When you open a file that Access does not know, you may see a yellow bar with the button <strong>Enable Content</strong>.</p><!--term-->"
                     "<p>A database can hold small programs, and a bad one could harm your computer. Did you make the file, or do you trust the person who did? Then you can click the button. If not, leave it.</p>",
             "terms": [term(".accdb"), term("Enable Content")], "image": img("accdb-and-enable-content"), "base": base(animals(4), bar=True, save={"folders": ["Documents", "Rescue"]}),
             "after": "<p>We made this practice file for you, so you can click the button. Then click <strong>Save Database As</strong> to see how to save a copy with a new name.</p>",
             "access": FILE,
             "cheat": [{"code": ".accdb", "say": "The ending of an Access file name"}, {"code": "Save Database As", "say": "Saves a copy of the whole file with a new name"}],
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You type a new age for Bruno. The pencil still shows when the power goes off. What will you most likely see when you open the table again?",
             "options": ["Bruno's old age", "Bruno's new age", "No record for Bruno", "An empty table"],
             "answer": 0, "explain": "The pencil means that the record was not saved yet, so the change is lost. The other records are safe.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about saving.",
             "code": ["An Access file name ends", "in [[.accdb]].", "Press [[Ctrl + S]] to save the", "design of a table."],
             "extra": [".docx", "Esc"],
             "explain": "Access saves records by itself. You save changes to the design."},
            {"type": "code", "title": "Find the mistake: a file nobody can find",
             "html": "<p>This database is called <strong>Database1</strong> and it is in the Downloads folder. Next week, nobody will know what is in it.</p><ul><li>Click <strong>Save Database As</strong>.</li><li>Type the name <strong>volunteers</strong>.</li><li>Choose the <strong>Rescue</strong> folder and click Save.</li></ul>",
             "base": {"file": "Database1", "tables": [table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["HelpDay", "text"]], [1, "Ines", "Monday"], [2, "Tom", "Friday"])], "tools": [], "save": {"folders": ["Downloads", "Documents", "Rescue"], "folder": "Downloads"}},
             "hint": "You do not need to type .accdb. It is there already.",
             "checks": [chk("saved", "The file is volunteers.accdb in the Rescue folder", "Save the database as volunteers in the Rescue folder. Now it is {got}.", name=["volunteers", "volunteer"], folder="Rescue")],
             "solution": ["[Save the database as volunteers in Rescue]"]},
            {"type": "code", "title": "Your turn: name the new table",
             "html": "<p>This new table is about visits to the vet. It has no real name yet.</p><ul><li>Add a record: AnimalName <strong>Hazel</strong>, Reason <strong>Long teeth</strong>.</li><li>Save the table with the name <strong>Visits</strong>.</li></ul>",
             "base": base(table("Table1", visits, [1, "Misty", "Check-up"], [2, "Rolo", "Sore paw"], unsaved=True), tools=["new"]),
             "hint": "Type in the row with the star first. Then press Ctrl + S, type Visits and click OK.",
             "checks": [chk("record", "Hazel's visit is in the table", "Add a record with the name Hazel and the reason Long teeth. Wrong or missing: {got}.", find={"AnimalName": "Hazel"}, is_={"Reason": "Long teeth"}),
                        chk("object_saved", "The table is saved with the name Visits", "Press Ctrl + S and save the table as Visits. Now it is {got}.", name="Visits"),
                        chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}.")],
             "solution": ["New record: AnimalName = Hazel, Reason = Long teeth", "[Save Table1 as Visits]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
        "summary": "Check what you know, then spend your first day at the rescue centre, here and in Access.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons. Now you can:</p><ul><li>say what a database is for</li><li>open objects from the Navigation Pane</li><li>name the parts of a table: records and fields</li><li>move around with the keys and the record buttons</li><li>add, change and delete records</li><li>say what Access saves for you</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "A table has a row for each book in a library. What is one row called?",
             "options": ["A record", "A field", "An object", "A report"], "answer": 0, "explain": "A record is a row. It holds all the facts about one book.", "pos": 2},
            {"type": "quiz", "ask": "The name, the species and the age of an animal can all go in the same field.",
             "options": ["True", "False"], "answer": 1, "explain": "False. Each field holds one kind of fact. Then Access can search and sort it."},
            {"type": "quiz", "ask": "How do you open a table that is in the Navigation Pane?",
             "options": ["Double-click it", "Press Esc", "Click it and press Delete", "Type its name in a field"], "answer": 0, "explain": "Double-click the name. You can also select it and press Enter.", "pos": 0},
            {"type": "quiz", "ask": "You typed in the wrong record, but you are still in it. What is the quickest way to put it right?",
             "options": ["Press Esc", "Delete the record", "Close the database", "Press Tab"], "answer": 0, "explain": "Esc undoes the change in the field. Press it again to undo the whole record.", "pos": 3},
            {"type": "quiz", "ask": "Access saves a record for you when you go to another record.",
             "options": ["True", "False"], "answer": 0, "explain": "True. You need Ctrl + S only for changes to the design."},
            {"type": "quiz", "ask": "Where do you type to add a new animal to the table?",
             "options": ["In the row with the star", "In the first row", "In the Navigation Pane", "In the number box at the bottom"], "answer": 0, "explain": "The new record row is at the end of the table. A star marks it.", "pos": 1},
            {"type": "quiz", "ask": "A stranger sends you a file called prizes.accdb. A yellow bar shows the button Enable Content. What should you do?",
             "options": ["Leave the button and close the file", "Click it to see the prizes", "Click it twice", "Save the file with a new name and click it"], "answer": 0, "explain": "Click Enable Content only if you trust the file. A database from a stranger could harm your computer.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about a table.",
             "code": ["The row you are in is the", "[[current record]].", "Press [[Tab]] to go to the next", "field."],
             "extra": ["Navigation Pane", "Esc"],
             "explain": "Access marks the current record at the start of its row. Tab moves from field to field."},
            {"type": "code", "project": True, "title": "Project: First day at the rescue centre",
             "html": "<p>It is Monday, your first day at Willow Lane. Open the table <strong>Animals</strong> and do these jobs.</p><ol><li><strong>Smudge</strong> is not 90 years old. Change his age to <strong>9</strong>.</li><li>A family took <strong>Rolo</strong> home. Tick the Adopted box in his record.</li>"
                     "<li><strong>Misty</strong> is in the table twice. Delete the record with AnimalID <strong>9</strong>.</li><li>Two animals came in. Add <strong>Poppy</strong>, a <strong>Goat</strong>, age <strong>2</strong>, and <strong>Fern</strong>, a <strong>Cat</strong>, age <strong>1</strong>. They are not adopted.</li>"
                     "<li>Save the database as <strong>willow-lane-monday</strong> in the <strong>Rescue</strong> folder.</li></ol>",
             "base": base(animals(change={6: {"Age": 90}}), open="", save={"folders": ["Documents", "Homework", "Rescue"]}),
             "hint": "Do the jobs in order. Look at the name before you type or delete. Click New once for each new animal. If you get lost, click Reset database and start again.",
             "checks": [rec("Smudge", "Age", 9, "Smudge is 9"), rec("Rolo", "Adopted", "Yes", "Rolo is adopted"),
                        chk("records", "Misty is in the table once, with AnimalID 2", "Delete the record of Misty with AnimalID 9 and keep the one with AnimalID 2.", find={"AnimalID": 9}, is_=0),
                        chk("record", "Poppy is there: a goat, 2 years old, not adopted", "Check Poppy's record: Goat, 2, not adopted. Wrong or missing: {got}.", find={"AnimalName": "Poppy"}, is_={"Species": "Goat", "Age": 2, "Adopted": False}),
                        chk("record", "Fern is there: a cat, 1 year old, not adopted", "Check Fern's record: Cat, 1, not adopted. Wrong or missing: {got}.", find={"AnimalName": "Fern"}, is_={"Species": "Cat", "Age": 1, "Adopted": False}),
                        chk("records", "There are 10 records", "The table should have 10 records. It has {got}.", is_=10), rest(4, 6, 9),
                        chk("saved", "The file is willow-lane-monday.accdb in the Rescue folder", "Save the database as willow-lane-monday in the Rescue folder. Now it is {got}.", name=["willow-lane-monday", "willow lane monday"], folder="Rescue")],
             "solution": ["[Open Animals]", "Record 6 (Smudge): Age = 9", "Record 4 (Rolo): Adopted = Yes", "Delete record 9 (Misty)", "New record: AnimalName = Poppy, Species = Goat, Age = 2, Adopted = No", "New record: AnimalName = Fern, Species = Cat, Age = 1, Adopted = No", "[Save the database as willow-lane-monday in Rescue]"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Do the same project in the real program. The practice file has the same table. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p><ol><li>Download the practice file and open it in Access. If a yellow bar shows <strong>Enable Content</strong>, you can click it: we made this file, and it has only a table in it. If a bar says that macros are blocked and has no such button, close the bar. There are no macros in this file, and you can still work in the table.</li>"
                     "<li>Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>willow-lane-monday</strong>.</li><li>Double-click <strong>Animals</strong> in the Navigation Pane.</li><li>Do jobs 1 to 4 of the project.</li><li>Close Access. It has saved your records for you.</li></ol>"
                     "<p>In Access you save the copy <strong>first</strong>, because each record is saved in the file while you work.</p><p>Then open the model answer to compare. The AnimalID numbers of Poppy and Fern may be different, and that is fine.</p>"},
        ]})
    return out


PROJECT_ROWS = [list(r) for r in ROWS] + [[9, "Misty", "Cat", 2, True]]
PROJECT_ROWS[5][3] = 90
data = lessons()
for step in data[6]["steps"]:   # the project's table has Misty twice (also used by scripts/make_access_practice.py)
    if step.get("project"):
        step["base"]["tables"][0]["rows"] = PROJECT_ROWS
        PROJECT = step

if __name__ == "__main__":
    (PC / "section-1.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-1.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
