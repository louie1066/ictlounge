"""Builds content/access-course/section-2.json (Access Basic, Section 2 Build a Table). Run: python3 scripts/make_access_section2.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes2.py. Practice files: scripts/make_access_practice.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Design View).
Checked on 24 Dec 2026 against Microsoft support: Introduction to data types and field properties, Data types for Access desktop databases (Short Text up to 255),
Create a table and add fields (names up to 64 characters, no primary key: Yes makes an ID field, F6 for the properties), Create a new database (Create > Table
Design), Add or change a table's primary key (one per table, unique, never empty), Modify or change the data type (data can be cut or removed), Create or delete
a Short Text field (a deleted field cannot come back), Format Property (only the look), Format a date and time field (Medium Date 27-Aug-18), Backup your database."""
import json

from make_access_section1 import PC, animals, base, chk, img, rec, table

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Field name": "The name at the top of a column, such as Species.",
    "Data type": "The kind of data a field holds, such as text, a number or a date.",
    "Short Text": "Letters, numbers and symbols, up to 255 characters.",
    "Number": "A number you can do maths with, such as an age.",
    "Currency": "An amount of money.",
    "Date/Time": "A date, a time, or both.",
    "Yes/No": "One of two answers, shown as a tick box.",
    "Design View": "The view where you set up the fields of a table.",
    "Description": "A short note about a field. You can leave it empty.",
    "Primary key": "A field with a different value in every record, so each record can be found.",
    "AutoNumber": "A data type that gives each new record its own number.",
    "Field Properties": "The settings of a field, in the lower part of Design View.",
    "Field size": "The limit on what a field can hold, such as 30 characters.",
    "Format": "How a value looks on the screen and on paper.",
    "Backup": "A copy of a file, kept in case something goes wrong.",
}
REM = {
    1: ["Plan your fields before you make the table.", "Put one fact in each field."],
    2: ["Choose the data type that fits the data.", "A phone number is Short Text, because you do not do maths with it."],
    3: ["In Design View, each row is one field.", "Press Ctrl + S to save the table and give it a name."],
    4: ["Give every table a primary key.", "Two records can never have the same one."],
    5: ["Field size limits what you can type.", "Format only changes how the data looks."],
    6: ["When you delete a field, you also delete its data, and you cannot get it back.", "Make a backup first."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
NAMES = {"mouse": "in Datasheet View, double-click a field name at the top of a column to change it.",
         "note": "A field name can have up to 64 characters. Do not use only <strong>Name</strong> or <strong>Date</strong>: Access uses these words itself. AnimalName or ArrivalDate is better."}
TYPE = {"mouse": "in Design View, click the box in the <strong>Data Type</strong> column, then the arrow, and choose a type.",
        "note": "The list in Access is longer than the one here. The seven types on this page are enough for this course."}
DESIGN = {"path": "Home > View > Design View", "mouse": "right-click the table in the Navigation Pane and choose <strong>Design View</strong>.",
          "note": "To go back to the records, choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Datasheet View</strong>."}
CREATE = {"path": "Create > Table Design", "win": "Ctrl + S (save the table)", "note": "<kbd>Tab</kbd> goes to the next box in the design. On the first save, Access asks for a table name."}
KEY = {"path": "Table Design > Primary Key", "mouse": "right-click the field in Design View and choose <strong>Primary Key</strong>.",
       "note": "A small key shows beside the field. If you save a table with no primary key, Access offers to make one for you."}
PROPS = {"win": "F6 (go to the Field Properties and back)", "mouse": "click the field in the top part, then change <strong>Field Size</strong> on the General tab below.",
         "note": "Access has more number sizes. Long Integer and Double are the two you need most."}
FORMAT = {"mouse": "click the field, then click <strong>Format</strong> on the General tab and choose from the list.",
          "note": "Long Date and the money sign follow the settings of your Windows computer, so yours may look different. When Format is empty, dates also look the way Windows shows them."}
ROWS_BOX = {"path": "Table Design > Insert Rows", "mouse": "right-click a field in Design View and choose <strong>Insert Rows</strong> or <strong>Delete Rows</strong>.",
            "note": "Insert Rows puts an empty row above the field that you clicked. You can also type in the first empty row at the end."}
BACKUP = {"path": "File > Save As > Save Database As > Back Up Database", "note": "Then click <strong>Save As</strong>. Access puts today's date in the file name. You go on working in the first file, not in the backup."}

SUPPLIES = [["SupplyID", "auto"], ["ItemName", "text"], ["Packs", "number"], ["Price", "money"]]
S = [[1, "Dog biscuits", 12, 18.5], [2, "Hay", 5, 7], [3, "Cat food", 2, 14.25], [4, "Blankets", 9, 6.5]]
VOL = [["VolunteerID", "auto"], ["FirstName", "text"], ["Phone", "text"], ["HelpDay", "text"]]
V = [[1, "Ines", "0555 0134", "Monday"], [2, "Tom", "0555 0187", "Friday"], [3, "Aisha", "0555 0112", "Monday"]]


def field(name, label, fail, table_=None, **kw):
    return chk("field", label, fail + " Now it is: {got}.", name=name, **({"table": table_} if table_ else {}), **kw)


SAME = chk("unchanged", "The data in the records is the same as before", "Some data changed: look at {got}. Click Reset database to start again.")
SAVE_NO_KEY = "<li>If Access asks about a primary key, click <strong>No</strong>. You will learn about it in the next lesson.</li>"


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "plan-the-fields", "title": "Plan the Fields",
        "summary": "Decide which facts a table needs, and give each fact a field with a clear name.",
        "steps": [
            {"type": "learn", "title": "Start with questions",
             "html": "<p>Willow Lane Animal Rescue needs a table for its supplies, such as food and blankets. Do not start by typing. Start with a plan.</p><p>Ask: what must we know about each thing? What is it? How many packs are there? What does it cost? Each answer becomes a field.</p>"
                     "<p>Every field needs a clear <strong>field name</strong>.</p><!--term-->",
             "terms": [term("Field name")], "image": img("plan-the-fields"),
             "after": "<p>Good field names:</p><ul><li>say what is in the field: <strong>Packs</strong>, not Field2</li><li>are short</li><li>have no spaces, as in <strong>ItemName</strong>. Access allows spaces, but names without them are easier to use later</li></ul>"},
            {"type": "quiz", "ask": "A table will keep the day that each animal came to the centre. Which field name is the clearest?",
             "options": ["ArrivalDate", "Field3", "Animals", "Facts"], "answer": 0, "explain": "ArrivalDate says exactly what is in the field.", "pos": 2},
            {"type": "learn", "title": "Two facts? Make two fields",
             "html": "<p>Put one fact in each field. Look at the names in this table. The first name and the last name are together in one field.</p><p>Access sorts by the start of a field. So it can put these people in order by first name, but not by last name.</p>"
                     "<p>Try it: click the names and see how each one holds two facts.</p>",
             "image": img("split-the-field"), "base": base(table("Volunteers", [["VolunteerID", "auto"], ["FullName", "text"]], [1, "Ines Costa"], [2, "Tom Reed"], [3, "Aisha Khan"], lock=True)),
             "after": "<p>Two fields, <strong>FirstName</strong> and <strong>LastName</strong>, are better. An address is the same: use one field for the street and one for the town.</p><p>Leave out facts that you will not use. A shorter table is quicker to fill in and easier to keep right.</p>",
             "access": NAMES, "cheat": [{"code": "Plan first", "say": "Write down the facts that you need, one field for each"}, {"code": "ItemName", "say": "A clear field name: short, with no spaces"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You sort this table by FullName, from A to Z. Who comes first?",
             "base": base(table("Volunteers", [["VolunteerID", "auto"], ["FullName", "text"]], [1, "Ines Costa"], [2, "Tom Reed"], [3, "Aisha Khan"])),
             "options": ["Aisha Khan", "Ines Costa", "Tom Reed", "Nobody. It gives an error"], "answer": 0, "explain": "Access looks at the start of the field, so Aisha comes first. To put Costa first, you need a field for the last name.", "pos": 1},
            {"type": "fill", "ask": "Complete the sentences about planning.", "code": ["[[Plan]] your fields first.", "Put [[one]] fact in each", "field."], "extra": ["Delete", "every"],
             "explain": "A plan is quick to change on paper. One fact in each field makes the data easy to sort and find."},
            {"type": "code", "title": "Find the mistake: two facts in one field",
             "html": "<p>The table has fields for the first name and the last name, but one person has both names in FirstName.</p><ul><li>Find that record.</li><li>Leave only the first name in <strong>FirstName</strong>.</li><li>Type the last name in <strong>LastName</strong>.</li></ul>",
             "base": base(table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["LastName", "text"]], [1, "Ines", "Costa"], [2, "Tom Reed", None], [3, "Aisha", "Khan"]), tools=[]),
             "hint": "It is record 2. Click after Tom Reed and press Backspace until only Tom is left. Then type Reed in the next field.",
             "checks": [rec("Record 2", "FirstName", "Tom", "FirstName in record 2 is Tom", {"VolunteerID": 2}), rec("Record 2", "LastName", "Reed", "LastName in record 2 is Reed", {"VolunteerID": 2}),
                        chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}. Click Reset database to start again.", except_=[{"VolunteerID": 2}])],
             "solution": ["Record 2: FirstName = Tom, LastName = Reed"]},
            {"type": "code", "title": "Your turn: choose the better plan",
             "html": "<p>Here are three plans for a table of supplies. Each one has the same two things in it.</p><ul><li>Open <strong>PlanA</strong>, <strong>PlanB</strong> and <strong>PlanC</strong> and look at the field names and the facts.</li><li>Leave the best plan on the screen: clear names, and one fact in each field.</li><li>Click <strong>Submit</strong>.</li></ul>",
             "base": base(table("PlanA", [["ID", "auto"], ["Field1", "text"], ["Field2", "text"]], [1, "Hay", "5"], [2, "Cat food", "2"], lock=True), table("PlanB", [["ID", "auto"], ["ItemAndPacks", "text"]], [1, "Hay, 5 packs"], [2, "Cat food, 2 packs"], lock=True),
                          table("PlanC", [["ID", "auto"], ["ItemName", "text"], ["Packs", "number"]], [1, "Hay", 5], [2, "Cat food", 2], lock=True), open=""),
             "hint": "In one plan the names do not say what is in the field. In another plan, one field holds two facts.",
             "checks": [chk("open", "The best plan is on the screen", "Look again at the field names, and count the facts in each field. The table you can see now is: {got}.", name="PlanC")],
             "solution": ["[Open PlanC]"]},
        ]})

    # ---------- Lesson 2 ----------
    types = [["AnimalName", "text"], ["Age", "text"], ["Fee", "money"], ["Adopted", "yesno"]]
    out.append({
        "id": "data-types", "title": "Data Types",
        "summary": "Choose the right data type for words, numbers, money, dates and yes or no answers.",
        "steps": [
            {"type": "learn", "title": "What kind of fact is it?",
             "html": "<p>Access must know what kind of facts go in each field. This is the <strong>data type</strong>.</p><!--term--><p>These five types do most of the work:</p><!--term--><!--term--><!--term--><!--term--><!--term-->",
             "terms": [term(w) for w in ("Data type", "Short Text", "Number", "Currency", "Date/Time", "Yes/No")], "image": img("which-data-type"),
             "after": "<p>There is also <strong>Long Text</strong>, for notes of more than 255 characters.</p><p>The type helps you. A Number field does not take the word <em>four</em>, and a Date/Time field does not take 31 February.</p>"},
            {"type": "quiz", "ask": "Which data type is best for the price of a bag of dog biscuits?", "options": ["Currency", "Short Text", "Yes/No", "Date/Time"], "answer": 0,
             "explain": "A price is an amount of money, so Currency is best. Access shows the money sign for you.", "pos": 0},
            {"type": "learn", "title": "A phone number is not a number",
             "html": "<p>A phone number has digits (the signs 0 to 9), but you never add two phone numbers. If you use the type Number, Access also drops a zero at the start.</p><p>So use <strong>Short Text</strong> for phone numbers, postcodes and codes. The quick test: do you do maths with it?</p>"
                     "<p>Try it: this list shows the fields of a table. Each row has a field and its data type. Click <strong>Phone</strong>, open the list beside it and look at the types.</p>",
             "image": img("phone-number-as-text"), "base": base(table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["Phone", "text"], ["StartDate", "date"], ["HasKey", "yesno"]], view="design"), design=True),
             "after": "<p>The type also changes the order. As text, 10 comes <strong>before</strong> 9, because Access compares the first digit: 1 is less than 9. As numbers, 9 comes first.</p>",
             "access": TYPE, "cheat": [{"code": "Short Text", "say": "Words, codes and phone numbers"}, {"code": "Number", "say": "Numbers for maths"}, {"code": "Currency", "say": "Money"}, {"code": "Date/Time", "say": "Dates and times"}, {"code": "Yes/No", "say": "A tick box"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The field Phone has the data type Number. You type 05550134 and go to the next field. What do you see?",
             "options": ["5550134", "05550134", "0555 0134", "An empty box"], "answer": 0, "explain": "A number does not keep a zero at the start. In a Short Text field, every digit stays.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences. Choose the best data type.", "code": ["An age: [[Number]]", "A birthday: [[Date/Time]]", "A phone number:", "[[Short Text]]"], "extra": ["Currency", "Yes/No"],
             "explain": "You can do maths with an age. You do not do maths with a phone number, so it is Short Text."},
            {"type": "code", "title": "Find the mistake: ages as text",
             "html": "<p>The centre sorted its animals by age, and the animal of 10 came before the animal of 4. One field has the wrong data type.</p><ul><li>Look at the data types and find the wrong one.</li><li>Choose the right type from the list.</li><li>Click <strong>Save</strong>.</li></ul>",
             "base": base(table("Animals", types, ["Biscuit", "4", 90, False], ["Smudge", "10", 60, False], ["Clover", "3", 25, True], view="design", key="AnimalName"), design=True, tools=[]),
             "hint": "An age is a number, but the list says Short Text. Click the box beside Age and choose Number. Then click Save.",
             "checks": [field("Age", "Age has the data type Number", "Age should be Number.", is_={"type": "number"}), SAME, chk("fields", "The table still has 4 fields", "The table should have 4 fields. It has {got}.", is_=4)],
             "solution": ["Field Age: Data Type = Number", "[Save Animals]"]},
            {"type": "code", "title": "Your turn: four types to choose",
             "html": "<p>In this new table, every field is Short Text. Choose a better type for three of them:</p><ul><li><strong>StartDate:</strong> the first day of the volunteer</li><li><strong>HoursPerWeek:</strong> the centre adds these up</li><li><strong>HasKey:</strong> does this person have a key to the door?</li></ul><p>One other field is already right. Leave it as it is. Then click <strong>Save</strong>.</p>",
             "base": base(table("Volunteers", [["VolunteerID", "auto"], ["Phone", "text"], ["StartDate", "text"], ["HoursPerWeek", "text"], ["HasKey", "text"]], view="design"), design=True, tools=[]),
             "hint": "A day is Date/Time. Numbers that you add up are Number. A question with the answer yes or no is Yes/No.",
             "checks": [field("StartDate", "StartDate is Date/Time", "StartDate should be Date/Time.", is_={"type": "date"}), field("HoursPerWeek", "HoursPerWeek is Number", "HoursPerWeek should be Number.", is_={"type": "number"}),
                        field("HasKey", "HasKey is Yes/No", "HasKey should be Yes/No.", is_={"type": "yesno"}), field("Phone", "Phone is still Short Text", "Phone should stay Short Text.", is_={"type": "text"})],
             "solution": ["Field StartDate: Data Type = Date/Time", "Field HoursPerWeek: Data Type = Number", "Field HasKey: Data Type = Yes/No", "[Save Volunteers]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "make-a-table-in-design-view", "title": "Make a Table in Design View",
        "summary": "Open Design View, make a new table with your own fields, and save it.",
        "steps": [
            {"type": "learn", "title": "Two views of one table",
             "html": "<p>Until now you worked in Datasheet View, where each row is a record. A table has a second view for its fields.</p><!--term--><p>In Design View, <strong>each row is one field</strong>. You do not see the records there.</p>"
                     "<p>Try it: click <strong>Design View</strong> above the table. Look at the fields. Then click <strong>Datasheet View</strong> to see the animals again.</p>",
             "terms": [term("Design View")], "image": img("two-views-of-a-table"), "base": base(animals(5), design=True),
             "after": "<p>In the first column you see a small key beside AnimalID. The next lesson tells you what it does.</p>", "access": DESIGN},
            {"type": "quiz", "ask": "You want to see all the fields and their data types in one list. Which view do you need?", "options": ["Design View", "Datasheet View", "Report View", "Form View"], "answer": 0,
             "explain": "Design View shows a row for each field, with its name and its data type.", "pos": 1},
            {"type": "learn", "title": "Make a new table",
             "html": "<p>Now make a table for the supplies. Try it in this window:</p><ol><li>Click <strong>Table Design</strong>.</li><li>Type <strong>ItemName</strong> in the first Field Name box.</li><li>In the next row, type <strong>Packs</strong> and choose the type <strong>Number</strong>.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> (or click <strong>Save</strong>), type <strong>Supplies</strong> and click OK.</li></ol>"
                     "<p>Access then asks about a primary key. Click <strong>No</strong> for now.</p><p>The third column is for a <strong>description</strong>.</p><!--term-->",
             "terms": [term("Description")], "image": img("make-a-table-in-four-steps"), "base": base(animals(4), create=True, open=""),
             "after": "<p>Click <strong>Datasheet View</strong> to see your empty table. It is ready for records. When you click a field there, its description shows at the bottom of the window.</p>",
             "access": CREATE, "cheat": [{"code": "Create > Table Design", "say": "Starts a new table in Design View"}, {"code": "Home > View", "say": "Changes between Design View and Datasheet View"}, {"code": "Ctrl + S", "say": "Saves the design of the table"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You add a field in Design View. Then you click Datasheet View without saving. What does Access do?",
             "options": ["It asks you to save the table first", "It deletes the table", "It shows the records and forgets the field", "It closes the database"], "answer": 0, "explain": "Access must save the design before it can show the records with the new field.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about Design View.", "code": ["In [[Design View]], each row", "is one [[field]].", "Press [[Ctrl + S]] to save."], "extra": ["Datasheet View", "record"],
             "explain": "In Design View a row is a field. In Datasheet View a row is a record."},
            {"type": "code", "title": "Find the mistake: name and description",
             "html": "<p>Someone typed the name and the description of one field in the wrong columns.</p><ul><li>Find the field with three words as its name.</li><li>Make its Field Name <strong>Packs</strong>.</li><li>Type a short description, such as <strong>How many packs</strong>.</li><li>Save the table.</li></ul>",
             "base": base(table("Supplies", [["SupplyID", "auto"], ["ItemName", "text"], ["How many packs", "number", {"desc": "Packs"}], ["Price", "money"]], *S, view="design"), design=True, tools=[]),
             "hint": "Click in the Field Name box of the third row. Take the old words out and type Packs. Then do the same in the Description column. Press Ctrl + S at the end.",
             "checks": [field("Packs", "The field is called Packs and has its data", "Change the Field Name How many packs to Packs, and save.", from_="How many packs", is_={"type": "number"}),
                        field("Packs", "Packs has a description", "Type a description beside Packs.", is_={"desc": True}), SAME],
             "solution": ["Field How many packs: Field Name = Packs, Description = How many packs", "[Save Supplies]"]},
            {"type": "code", "title": "Your turn: make the Supplies table",
             "html": "<p>Make a new table with three fields:</p><ul><li><strong>ItemName</strong>, Short Text</li><li><strong>Packs</strong>, Number</li><li><strong>Price</strong>, Currency, with the description <strong>Price of one pack</strong></li></ul><p>Then:</p><ul><li>Save the table with the name <strong>Supplies</strong>.</li>" + SAVE_NO_KEY + "</ul>",
             "base": base(animals(4), create=True, open="", tools=[]),
             "hint": "Click Table Design first. Type each name in a new row, and choose the type beside it. Click Save when all three fields are there.",
             "checks": [chk("object_saved", "There is a new table called Supplies", "Save your new table with the name Supplies. Now it is {got}.", name="Supplies"),
                        field("ItemName", "ItemName is Short Text", "Supplies needs the field ItemName, Short Text.", "Supplies", is_={"type": "text"}), field("Packs", "Packs is Number", "Supplies needs the field Packs, Number.", "Supplies", is_={"type": "number"}),
                        field("Price", "Price is Currency, with a description", "Supplies needs the field Price, Currency, with a description.", "Supplies", is_={"type": "money", "desc": True})],
             "solution": ["[Create a table in Design View]", "New field: Field Name = ItemName, Data Type = Short Text", "New field: Field Name = Packs, Data Type = Number", "New field: Field Name = Price, Data Type = Currency, Description = Price of one pack", "[Save Table1 as Supplies]"]},
        ]})

    # ---------- Lesson 4 ----------
    two = [[1, "Biscuit", "Dog", 4, False], [2, "Misty", "Cat", 2, True], [4, "Rolo", "Dog", 7, False], [9, "Rolo", "Dog", 1, False]]
    out.append({
        "id": "primary-key-and-autonumber", "title": "Primary Key and AutoNumber",
        "summary": "Give each record a number of its own, so that Access can always find the right one.",
        "steps": [
            {"type": "learn", "title": "Which Rolo?",
             "html": "<p>The centre now has two dogs called Rolo. The vet says: Rolo needs his medicine. Which one?</p><p>A name is not enough. Each record needs one field that is <strong>different every time</strong>.</p><!--term-->"
                     "<p>Look at the AnimalID of the two dogs: 4 and 9. Now the vet can say: number 9.</p>",
             "terms": [term("Primary key")], "image": img("primary-key-two-rolos"), "base": base(animals(two, lock=True)),
             "after": "<p>You know such keys already: a student number, the number of a library card, the number of an order.</p><p>A primary key has two rules, and Access checks both:</p><ul><li>no two records can have the same value</li><li>it is never empty</li></ul><p>A table can have only one primary key.</p>"},
            {"type": "quiz", "ask": "A school has a table of students. Which field is the best primary key?", "options": ["StudentNumber", "FirstName", "Birthday", "ClassName"], "answer": 0,
             "explain": "Each student has a different number. Two students can share a first name, a birthday or a class.", "pos": 3},
            {"type": "learn", "title": "Let Access count",
             "html": "<p>The easiest primary key is a number that Access gives by itself.</p><!--term--><p>Try it in this design:</p><ol><li>In the empty row, type <strong>SupplyID</strong> and choose the type <strong>AutoNumber</strong>.</li><li>Stay in that row and click <strong>Primary Key</strong>. A key shows beside the field.</li><li>Click <strong>Save</strong>, then <strong>Datasheet View</strong>. Every record has a number.</li></ol>",
             "terms": [term("AutoNumber")], "image": img("autonumber-gives-numbers"), "base": base(table("Supplies", [f for f in SUPPLIES[1:]], *[r[1:] for r in S], view="design"), design=True),
             "after": "<p>Two things to know:</p><ul><li>A table can have only one AutoNumber field.</li><li>AutoNumber does not use a number again after you delete a record. A gap is fine.</li></ul>",
             "access": KEY, "cheat": [{"code": "Primary Key", "say": "Makes this field the primary key (a small key shows)"}, {"code": "AutoNumber", "say": "Access fills in the next number by itself"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "TagCode is the primary key of a table. One animal has the code A12. You type A12 for another animal too. What happens when you leave the record?",
             "options": ["Access does not save the record", "Access saves both records", "Access deletes the first animal", "Access changes the code to A13"], "answer": 0, "explain": "Two records can never have the same primary key. Access tells you, and you must type a different code.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about keys.", "code": ["The [[primary key]] is", "different in every record.", "[[AutoNumber]] gives the", "next number by itself."], "extra": ["description", "Currency"],
             "explain": "An AutoNumber field makes a good primary key, because Access never gives the same number twice."},
            {"type": "code", "title": "Find the mistake: the wrong key",
             "html": "<p>A second person called Tom wants to help, but Access will not save his record. The wrong field is the primary key.</p><ul><li>Look for the small key in Design View.</li><li>Make the field that is different for everyone the primary key.</li><li>Save the table.</li></ul>",
             "base": base(table("Volunteers", VOL, *V, view="design", key="FirstName"), design=True, tools=[]),
             "hint": "The key is beside FirstName now. Click VolunteerID, then click Primary Key. The key moves by itself. Then click Save.",
             "checks": [chk("primary_key", "VolunteerID is the primary key", "The primary key should be VolunteerID. Now it is: {got}.", name="VolunteerID"), SAME, chk("fields", "The table still has 4 fields", "The table should have 4 fields. It has {got}.", is_=4)],
             "solution": ["[Primary Key: VolunteerID]", "[Save Volunteers]"]},
            {"type": "code", "title": "Your turn: a key for Supplies",
             "html": "<p>The Supplies table has no primary key.</p><ul><li>Open <strong>Design View</strong>.</li><li>Add the field <strong>SupplyID</strong> with the type <strong>AutoNumber</strong>.</li><li>Make it the primary key.</li><li>Save the table.</li></ul>",
             "base": base(table("Supplies", SUPPLIES[1:], *[r[1:] for r in S]), design=True, tools=[]),
             "hint": "Type SupplyID in the empty row under Price. Choose AutoNumber from the list. Click Primary Key while you are still in that row, then click Save.",
             "checks": [field("SupplyID", "SupplyID is an AutoNumber field", "Add the field SupplyID with the type AutoNumber, and save.", is_={"type": "auto"}), chk("primary_key", "SupplyID is the primary key", "The primary key should be SupplyID. Now it is: {got}.", name="SupplyID"), SAME],
             "solution": ["[Open Supplies in Design View]", "New field: Field Name = SupplyID, Data Type = AutoNumber", "[Primary Key: SupplyID]", "[Save Supplies]"]},
        ]})

    # ---------- Lesson 5 ----------
    kilos = [["SupplyID", "auto"], ["ItemName", "text"], ["Kilos", "number"], ["BoughtOn", "date"]]
    K = [[1, "Dog biscuits", 12, "2026-03-05"], [2, "Hay", 20, "2026-03-09"], [3, "Cat food", 2, "2026-03-20"]]
    dates = [["SupplyID", "auto"], ["ItemName", "text"], ["BoughtOn", "date"], ["Price", "money"]]
    D = [[1, "Dog biscuits", "2026-03-05", 18.5], [2, "Hay", "2026-03-09", 7], [3, "Cat food", "2026-03-20", 14.25]]
    out.append({
        "id": "field-size-and-format", "title": "Field Size and Format",
        "summary": "Set how much a field can hold, and choose how dates and money look.",
        "steps": [
            {"type": "learn", "title": "Set a limit",
             "html": "<p>Click a field in Design View and look below the list. There you see its <strong>Field Properties</strong>.</p><!--term--><!--term--><p>For <strong>Short Text</strong>, the size is a number of characters. Letters, digits and spaces all count.</p>"
                     "<p>For <strong>Number</strong>, choose <strong>Long Integer</strong> for whole numbers and <strong>Double</strong> for numbers with decimals.</p><p>Try it: click <strong>ItemName</strong> and change its Field Size to 30. Then click <strong>Kilos</strong> and look at the list.</p>",
             "terms": [term("Field Properties"), term("Field size")], "image": img("field-size"), "base": base(table("Supplies", kilos, *K, view="design"), design=True),
             "after": "<p>A limit stops some mistakes, such as a whole sentence in a field for a code. But leave enough room. Think of the longest name that could come.</p>", "access": PROPS},
            {"type": "quiz", "ask": "A bag of hay weighs 2.5 kilos. Which Field Size does the Number field need?", "options": ["Double", "Long Integer", "25", "Short Text"], "answer": 0,
             "explain": "Double keeps decimals. Long Integer holds only whole numbers.", "pos": 1},
            {"type": "learn", "title": "Change the look",
             "html": "<p>The <strong>format</strong> of a field says how its data looks.</p><!--term--><p>Try it:</p><ol><li>Click <strong>BoughtOn</strong> and set its Format to <strong>Long Date</strong>.</li><li>Click <strong>Save</strong>, then <strong>Datasheet View</strong>. Look at the dates.</li><li>Go back and try <strong>Medium Date</strong>.</li></ol>",
             "terms": [term("Format")], "image": img("format-changes-the-look"), "base": base(table("Supplies", dates, *D, view="design"), design=True),
             "after": "<p>The dates did not change. Only their look did. It is the same for money: 7 and $7.00 are the same price.</p>", "access": FORMAT,
             "cheat": [{"code": "Field Size", "say": "The most characters in a Short Text field, or the kind of number"}, {"code": "Long Integer", "say": "Whole numbers"}, {"code": "Double", "say": "Numbers with decimals"}, {"code": "Format", "say": "How dates, numbers and money look"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The date 5-Mar-2026 is in a field with the Format Medium Date. What do you see in the table?",
             "options": ["05-Mar-26", "Thursday, 5 March 2026", "March", "46086"], "answer": 0, "explain": "Medium Date shows the day, a short month and two digits of the year. The date in the table is still 5 March 2026.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about the properties of a field.", "code": ["[[Field size]] sets a limit.", "[[Format]] changes the look.", "[[Double]] keeps decimals."], "extra": ["Primary key", "Long Integer"],
             "explain": "Field size limits what a field can hold. Format does not change the data."},
            {"type": "code", "title": "Find the mistake: lost decimals",
             "html": "<p>A bag of cat food weighs 2.4 kilos. Tom typed 2.4, but Access changed it to 2. The field can hold only whole numbers.</p><ul><li>In Design View, change the Field Size of <strong>Kilos</strong> to <strong>Double</strong>.</li><li>Save the table and go to <strong>Datasheet View</strong>.</li><li>Type <strong>2.4</strong> in the record for Cat food.</li></ul>",
             "base": base(table("Supplies", kilos, *K, view="design"), design=True, tools=[]),
             "hint": "Click Kilos in the list, then open the Field Size list below it. After you save, click Datasheet View. Cat food is record 3.",
             "checks": [field("Kilos", "Kilos has the Field Size Double", "Kilos should have the Field Size Double.", is_={"type": "number", "size": "Double"}), rec("Cat food", "Kilos", 2.4, "Cat food weighs 2.4 kilos", {"ItemName": "Cat food"}),
                        chk("unchanged", "The other records are the same as before", "Something else changed too: look at {got}.", except_=[{"SupplyID": 3}])],
             "solution": ["Field Kilos: Field Size = Double", "[Save Supplies]", "[Go to Datasheet View]", "Record 3 (Cat food): Kilos = 2.4"]},
            {"type": "code", "title": "Your turn: size and look",
             "html": "<p>Change two fields of this table:</p><ul><li><strong>ItemName:</strong> Field Size <strong>30</strong></li><li><strong>BoughtOn:</strong> Format <strong>Medium Date</strong></li></ul><p>Save the table. Then go to Datasheet View to see the dates.</p>",
             "base": base(table("Supplies", dates, *D), design=True, tools=[]),
             "hint": "Click Design View first. Click a field in the list, then change its properties below. Do not forget to save.",
             "checks": [field("ItemName", "ItemName has the Field Size 30", "ItemName should have the Field Size 30.", is_={"type": "text", "size": 30}), field("BoughtOn", "BoughtOn has the Format Medium Date", "BoughtOn should have the Format Medium Date.", is_={"type": "date", "format": "Medium Date"}), SAME],
             "solution": ["[Open Supplies in Design View]", "Field ItemName: Field Size = 30", "Field BoughtOn: Format = Medium Date", "[Save Supplies]"]},
        ]})

    # ---------- Lesson 6 ----------
    nmae = [["SupplyID", "auto"], ["Nmae", "text"], ["Packs", "number"]]
    colour = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Colour", "text"]]
    CO = [[1, "Biscuit", "Dog", "Brown"], [2, "Misty", "Cat", "Grey"], [3, "Hazel", "Guinea pig", "White"]]
    out.append({
        "id": "change-the-fields-of-a-table", "title": "Add, Rename and Delete a Field",
        "summary": "Change a table that already has data in it, and learn which changes can lose data.",
        "steps": [
            {"type": "learn", "title": "Safe changes",
             "html": "<p>A plan is never perfect. You can change the fields later, even when the table has data in it.</p><ul><li><strong>Rename</strong> a field: the data stays.</li><li><strong>Add</strong> a field: it is empty at first. You fill it in later.</li></ul>"
                     "<p>Try it: change <strong>Nmae</strong> to <strong>ItemName</strong>. Then add the field <strong>BoughtOn</strong> with the type Date/Time in the empty row. Save, and look at the table in Datasheet View.</p>",
             "image": img("add-or-rename-a-field"), "base": base(table("Supplies", nmae, *[r[:3] for r in S], view="design"), design=True),
             "after": "<p>Do you want the new field in a different place? Click a field and then <strong>Insert Rows</strong>. An empty row comes above it.</p>", "access": ROWS_BOX},
            {"type": "quiz", "ask": "You change the field name Nmae to ItemName and save. What happens to the names that were in the field?", "options": ["They stay in the field", "They are deleted", "They move to a new table", "They turn into numbers"], "answer": 0,
             "explain": "Renaming changes only the name at the top. The data stays.", "pos": 3},
            {"type": "learn", "title": "Changes that can lose data",
             "html": "<p>Be careful with these three:</p><ul><li><strong>Deleting</strong> a field takes away its data in every record.</li><li>A <strong>smaller Field Size</strong> cuts long values short.</li><li>A <strong>different data type</strong> can empty a field. The word <em>four</em> cannot turn into a number.</li></ul>"
                     "<p>So make a <strong>backup</strong> first.</p><!--term--><p>This is only a practice table, so try it: click <strong>Species</strong>, make its Field Size 6 and click Save. Read the warning. Then click <strong>Cancel</strong>.</p>",
             "terms": [term("Backup")], "image": img("what-can-be-lost"), "base": base(table("Animals", colour, *CO, view="design"), design=True),
             "after": "<p>Access warns you before it cuts or deletes data. Stop and read the message. If you click <strong>Go on</strong> or <strong>Yes</strong>, the data is gone.</p>", "access": BACKUP,
             "cheat": [{"code": "Insert Rows", "say": "Puts an empty row above this field"}, {"code": "Delete Rows", "say": "Deletes this field and all its data"}, {"code": "Back Up Database", "say": "Makes a copy of the file with today's date in its name"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You change the Field Size of Species to 6, save, and go on after the warning. What does the last record show now?", "base": base(table("Animals", colour, *CO)),
             "options": ["Guinea", "Guinea pig", "An empty box", "pig"], "answer": 0, "explain": "Access keeps the first 6 characters: Guinea. The rest is lost, even if you make the field bigger again.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about changing a table.", "code": ["Rename a field: the data", "[[stays]].", "Delete a field: the data", "is [[lost]].", "Make a [[backup]] first."], "extra": ["moves", "report"],
             "explain": "Deleting a field cannot be undone after you save, so keep a copy of the file."},
            {"type": "code", "title": "Find the mistake: the same fact twice",
             "html": "<p>Two fields hold the same fact, and one of them has a spelling mistake in its name. There is a backup, so you can go on.</p><ul><li>Delete the field <strong>Kind</strong>.</li><li>Change the field name <strong>Spceies</strong> to <strong>Species</strong>.</li><li>Save the table.</li></ul>",
             "base": base(table("Animals", [["AnimalID", "auto"], ["AnimalName", "text"], ["Spceies", "text"], ["Kind", "text"]], [1, "Biscuit", "Dog", "Dog"], [2, "Misty", "Cat", "Cat"], [3, "Pepper", "Rabbit", "Rabbit"], view="design"), design=True, tools=[]),
             "hint": "Click Kind, then click Delete Rows and Yes. Click in the box Spceies and type Species. Click Save at the end.",
             "checks": [field("Kind", "The field Kind is gone", "Delete the field Kind, and save the table.", gone=True), field("Species", "The field is called Species and has its data", "Change the name Spceies to Species. Do not make a new field.", from_="Spceies"),
                        field("AnimalName", "AnimalName is still there", "AnimalName should still be in the table.", from_="AnimalName"), SAME],
             "solution": ["Delete field Kind", "Field Spceies: Field Name = Species", "[Save Animals]"]},
            {"type": "code", "title": "Your turn: two new fields for Animals",
             "html": "<p>The centre wants to know when each animal came, and what a new owner pays.</p><ul><li>Add the field <strong>ArrivalDate</strong> with the type <strong>Date/Time</strong>.</li><li>Add the field <strong>Fee</strong> with the type <strong>Currency</strong>.</li><li>Save the table.</li><li>In <strong>Datasheet View</strong>, give Biscuit the ArrivalDate <strong>5-Mar-2026</strong> and the Fee <strong>90</strong>.</li></ul>",
             "base": base(animals(4), design=True, tools=[]),
             "hint": "Click Design View and type in the empty row under Adopted. Each new field needs its own row. After you save, click Datasheet View. The new fields are at the end of the table.",
             "checks": [field("ArrivalDate", "ArrivalDate is a Date/Time field", "Add the field ArrivalDate, Date/Time, and save.", is_={"type": "date"}), field("Fee", "Fee is a Currency field", "Add the field Fee, Currency, and save.", is_={"type": "money"}),
                        chk("record", "Biscuit has an arrival date and a fee", "Biscuit's record needs the ArrivalDate 5-Mar-2026 and the Fee 90. Wrong or missing: {got}.", find={"AnimalName": "Biscuit"}, is_={"ArrivalDate": "2026-03-05", "Fee": 90}), SAME],
             "solution": ["[Open Animals in Design View]", "New field: Field Name = ArrivalDate, Data Type = Date/Time", "New field: Field Name = Fee, Data Type = Currency", "[Save Animals]", "[Go to Datasheet View]", "Record 1 (Biscuit): ArrivalDate = 5-Mar-2026, Fee = 90"]},
        ]})

    # ---------- Lesson 7 ----------
    plan = ("<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Field Name</th><th scope=\"col\">Data Type</th><th scope=\"col\">Settings</th></tr></thead><tbody><tr><td>GameID</td><td>AutoNumber</td><td>Primary key</td></tr><tr><td>GameName</td><td>Short Text</td><td>Field Size 40</td></tr>"
            "<tr><td>Players</td><td>Number</td><td>Description: The most players</td></tr><tr><td>Price</td><td>Currency</td><td></td></tr><tr><td>DateBought</td><td>Date/Time</td><td>Format Medium Date</td></tr><tr><td>Lent</td><td>Yes/No</td><td></td></tr></tbody></table>")
    out.append({
        "id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
        "summary": "Check what you know, then build a table for a shelf of board games, here and in Access.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished six more lessons. Now you can:</p><ul><li>plan the fields of a table</li><li>choose a data type for each field</li><li>make a table in Design View</li><li>set a primary key</li><li>change the size and the look of a field</li><li>add, rename and delete a field</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which data type is best for a phone number?", "options": ["Short Text", "Number", "Currency", "AutoNumber"], "answer": 0, "explain": "You do not do maths with a phone number, and a Number field loses a zero at the start.", "pos": 1},
            {"type": "quiz", "ask": "Two records in a table can have the same primary key.", "options": ["True", "False"], "answer": 1, "explain": "False. The primary key is different in every record. Access stops you if you type the same one twice."},
            {"type": "quiz", "ask": "What does one row show in Design View?", "options": ["One field", "One record", "One table", "One report"], "answer": 0, "explain": "In Design View each row is a field, with its name, data type and description.", "pos": 3},
            {"type": "quiz", "ask": "You change the Format of a date from Medium Date to Long Date. What changes?", "options": ["Only the look of the date", "The day in the table", "The name of the field", "The data type"], "answer": 0, "explain": "Format changes how a value looks. The date itself stays the same.", "pos": 0},
            {"type": "quiz", "ask": "When you rename a field, its data stays in the table.", "options": ["True", "False"], "answer": 0, "explain": "True. Only the name at the top of the column changes."},
            {"type": "quiz", "ask": "A table is for the weight of parcels, such as 1.75 kilos. Which settings are right?", "options": ["Number, Field Size Double", "Number, Field Size Long Integer", "Short Text, Field Size 1", "Yes/No"], "answer": 0, "explain": "The weight is a number with decimals, so choose Number and Double.", "pos": 2},
            {"type": "quiz", "ask": "You want to delete a field from a table with 500 records. What should you do first?", "options": ["Make a backup of the database", "Delete all the records", "Rename the table", "Change the format of the field"], "answer": 0, "explain": "Deleting a field takes its data away in all 500 records, and you cannot get it back. A backup still has it.", "pos": 1},
            {"type": "fill", "ask": "Complete the sentences about fields.", "code": ["Each field holds [[one]]", "fact.", "Its [[data type]] says what", "kind of fact it is."], "extra": ["every", "backup"], "explain": "Plan one field for each fact, then choose the type that fits."},
            {"type": "code", "project": True, "title": "Project: Board game shelf",
             "html": "<p>A youth club has a shelf of board games and wants to know who can play what. Build the table from this plan.</p>" + plan
                     + "<ol><li>Click <strong>Table Design</strong> and make the six fields.</li><li>Make <strong>GameID</strong> the primary key.</li><li>Save the table with the name <strong>Games</strong>.</li><li>In <strong>Datasheet View</strong>, add two games:"
                     "<ul><li><strong>Castle Queue</strong>, 4 players, price 18.50, bought 5-Mar-2026, not lent</li><li><strong>Moon Farm</strong>, 6 players, price 24, bought 20-Apr-2026, lent</li></ul></li></ol>",
             "base": {"file": "board-games", "tables": [], "create": True},
             "hint": "Make all six fields before you save. Click a field, then look at the Field Properties for its size or format. If a check is red, go back to Design View, change it and save again.",
             "checks": [chk("object_saved", "There is a table called Games", "Save your table with the name Games. Now it is {got}.", name="Games"),
                        field("GameID", "GameID is an AutoNumber field", "Games needs the field GameID, AutoNumber.", "Games", is_={"type": "auto"}), chk("primary_key", "GameID is the primary key", "The primary key should be GameID. Now it is: {got}.", table="Games", name="GameID"),
                        field("GameName", "GameName is Short Text, Field Size 40", "Games needs the field GameName, Short Text, Field Size 40.", "Games", is_={"type": "text", "size": 40}), field("Players", "Players is a Number field with a description", "Games needs the field Players, Number, with a description.", "Games", is_={"type": "number", "desc": True}),
                        field("Price", "Price is a Currency field", "Games needs the field Price, Currency.", "Games", is_={"type": "money"}), field("DateBought", "DateBought is Date/Time, Format Medium Date", "Games needs the field DateBought, Date/Time, Format Medium Date.", "Games", is_={"type": "date", "format": "Medium Date"}),
                        field("Lent", "Lent is a Yes/No field", "Games needs the field Lent, Yes/No.", "Games", is_={"type": "yesno"}),
                        chk("record", "Castle Queue is there, with the right facts", "Check the record of Castle Queue. Wrong or missing: {got}.", table="Games", find={"GameName": "Castle Queue"}, is_={"Players": 4, "Price": 18.5, "DateBought": "2026-03-05", "Lent": False}),
                        chk("record", "Moon Farm is there, with the right facts", "Check the record of Moon Farm. Wrong or missing: {got}.", table="Games", find={"GameName": "Moon Farm"}, is_={"Players": 6, "Price": 24, "DateBought": "2026-04-20", "Lent": True}),
                        chk("records", "There are 2 records", "The table should have 2 records. It has {got}.", table="Games", is_=2)],
             "solution": ["[Create a table in Design View]", "New field: Field Name = GameID, Data Type = AutoNumber", "New field: Field Name = GameName, Data Type = Short Text, Field Size = 40", "New field: Field Name = Players, Data Type = Number, Description = The most players",
                          "New field: Field Name = Price, Data Type = Currency", "New field: Field Name = DateBought, Data Type = Date/Time, Format = Medium Date", "New field: Field Name = Lent, Data Type = Yes/No", "[Primary Key: GameID]", "[Save Table1 as Games]", "[Go to Datasheet View]",
                          "New record: GameName = Castle Queue, Players = 4, Price = 18.50, DateBought = 5-Mar-2026, Lent = No", "New record: GameName = Moon Farm, Players = 6, Price = 24, DateBought = 20-Apr-2026, Lent = Yes"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now help the youth club in the real program. The practice file has a table <strong>Friends</strong>, for the people who borrow games. It has two design mistakes. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> download the practice file and open it in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file, and you can still work in the table. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-board-games</strong>.</p>"
                     "<p><strong>Part 1: mend the table Friends</strong></p><ol><li>Right-click <strong>Friends</strong> in the Navigation Pane and choose <strong>Design View</strong>.</li><li>Phone is a Number field, so each phone number lost its zero. Change the data type to <strong>Short Text</strong>.</li>"
                     "<li>Click <strong>FirstName</strong> and choose <strong>Insert Rows</strong>. In the new row, make the field <strong>FriendID</strong>, AutoNumber, and set it as the primary key.</li><li>Save. Then type the phone numbers again in Datasheet View: Ada <strong>0555 0121</strong>, Bilal <strong>0555 0146</strong>, Chen <strong>0555 0163</strong>.</li></ol>"
                     "<p><strong>Part 2: build the table Games</strong></p><ol><li>Choose <strong>Create</strong> &gt; <strong>Table Design</strong>.</li><li>Make the same six fields as in the project, with the same settings.</li><li>Save the table as <strong>Games</strong> and add the two games.</li></ol><p>Then open the model answer to compare.</p>"},
        ]})
    return out


FRIENDS = table("Friends", [["FirstName", "text"], ["Phone", "number"], ["Town", "text"]], ["Ada", 5550121, "Elmford"], ["Bilal", 5550146, "Westbridge"], ["Chen", 5550163, "Elmford"])
FRIENDS_DONE = table("Friends", [["FriendID", "auto"], ["FirstName", "text"], ["Phone", "text"], ["Town", "text"]], [1, "Ada", "0555 0121", "Elmford"], [2, "Bilal", "0555 0146", "Westbridge"], [3, "Chen", "0555 0163", "Elmford"])
GAMES = table("Games", [["GameID", "auto"], ["GameName", "text", {"size": 40}], ["Players", "number", {"desc": "The most players"}], ["Price", "money"], ["DateBought", "date", {"format": "Medium Date"}], ["Lent", "yesno"]],
              [1, "Castle Queue", 4, 18.5, "2026-03-05", False], [2, "Moon Farm", 6, 24, "2026-04-20", True])

if __name__ == "__main__":
    data = lessons()
    (PC / "section-2.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-2.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
