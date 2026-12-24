"""Builds content/access-course/notes-2.json (Access Basic, Section 2 notes). Run: python3 scripts/make_access_notes2.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section2 import BACKUP, CREATE, DESIGN, FORMAT, KEY, NAMES, PROPS, REM, ROWS_BOX, T, TYPE


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do=None, solution=None):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, **({"do": do, "solution": solution} if do else {})}


def club(*tables, **kw):
    return {"file": "book-club", "tables": list(tables), **kw}


def books(fields, rows=None, **kw):
    return table("Books", fields, *(B if rows is None else rows), **kw)


BOOKS = [["BookID", "auto"], ["Title", "text"], ["Author", "text"], ["Pages", "number"]]
B = [[1, "The Glass Boat", "Mina Holt", 210], [2, "Night Train North", "Joe Abara", 184], [3, "Seven Small Keys", "Mina Holt", 96]]
MEMBERS = [["MemberID", "auto"], ["FirstName", "text"], ["LastName", "text"], ["Phone", "text"]]
M = [[1, "Ada", "Lind", "0555 0121"], [2, "Bilal", "Noor", "0555 0146"], [3, "Chen", "Wu", "0555 0163"]]
C = []
C.append({
    "id": "plan-the-fields", "lesson": "plan-the-fields", "title": "Planning the fields",
    "intro": "<p>A good table starts with a plan. Write down the questions that the table must answer. Each answer is one fact, and each fact gets its own field.</p>",
    "terms": terms("Field name"),
    "steps": ["Say what the table is about: one kind of thing, such as books.", "List the facts that you need about each one.", "Split a fact that has two parts, such as a full name.", "Give each field a short, clear name with no spaces.", "Leave out facts that nobody will use."],
    "access": NAMES, "images": [img("plan-the-fields"), img("split-the-field")],
    "example": {"title": "The members of a book club", "intro": "<p>Look at the fields. Each one answers one question about a member.</p>", "base": club(table("Members", MEMBERS, *M, lock=True)),
                "explain": ["FirstName and LastName are two fields, so the club can sort by either one.", "Phone is about how to contact the member.", "The books are not here. They are a different kind of thing, so they go in a table of their own."]},
    "mistakes": [{"wrong": "Field1, Field2, Field3", "why": "Nobody knows what is in them.", "right": "Title, Author, Pages"},
                 {"wrong": "Name", "why": "Access uses this word itself, and it does not say whose name it is.", "right": "FirstName or AuthorName"}],
    "practice": [
        task("Easy", "What is missing?", "<p>The club wants to know how long each book is. Is there a field for this? What is a good name for it?</p>", club(table("Books", BOOKS[:3], *[r[:3] for r in B], lock=True)), "<p>There is no field for it yet. <strong>Pages</strong> is a good name: short and clear.</p>"),
        task("Medium", "Split the names", "<p>In one record both names are in FirstName. Put each name in its own field.</p>", club(table("Members", MEMBERS, M[0], [2, "Bilal Noor", None, "0555 0146"], M[2])), "<p>It is record 2. FirstName is Bilal and LastName is Noor.</p>",
             ["Record 2: FirstName = Bilal, LastName = Noor"], club(table("Members", MEMBERS, *M)))],
    "remember": REM[1]})
C.append({
    "id": "data-types", "lesson": "data-types", "title": "Data types",
    "intro": "<p>The data type tells Access what kind of facts a field holds. With the right type, Access can stop wrong data, sort in the right order and do maths.</p><ul><li><strong>Short Text:</strong> words and codes</li><li><strong>Long Text:</strong> notes of more than 255 characters</li><li><strong>Number:</strong> numbers for maths</li><li><strong>Currency:</strong> money</li><li><strong>Date/Time:</strong> dates and times</li><li><strong>Yes/No:</strong> a tick box</li><li><strong>AutoNumber:</strong> a number that Access gives</li></ul>",
    "terms": terms("Data type", "Short Text", "Number", "Currency", "Date/Time", "Yes/No"),
    "steps": ["Ask: is it money? Then choose Currency.", "Is it a day or a time? Choose Date/Time.", "Is the answer only yes or no? Choose Yes/No.", "Do you do maths with it? Choose Number.", "For everything else, choose Short Text, or Long Text for long notes."],
    "access": TYPE, "images": [img("which-data-type"), img("phone-number-as-text")],
    "example": {"title": "The right type for each fact", "intro": "<p>This is the design of a table. Read the type of each field. Can you say why it fits?</p>",
                "base": club(table("Books", [["BookID", "auto"], ["Title", "text"], ["Pages", "number"], ["Price", "money"], ["DateBought", "date"], ["OnLoan", "yesno"]], view="design"), design=True),
                "explain": ["Pages is Number, because the club can add up the pages.", "Price is Currency, so it shows with a money sign.", "OnLoan is Yes/No: a book is on loan or it is not."]},
    "mistakes": [{"wrong": "A phone number as Number", "why": "Access drops the zero at the start, and you cannot type spaces.", "right": "Short Text"},
                 {"wrong": "Pages as Short Text", "why": "Access sorts 1000 before 96, because 1 comes before 9.", "right": "Number"}],
    "practice": [
        task("Easy", "A price as text", "<p>The field Price has the wrong type. Change it to Currency and save the table.</p>", club(table("Books", [["BookID", "auto"], ["Title", "text"], ["Price", "text"]], [1, "The Glass Boat", "8.5"], [2, "Night Train North", "6"], view="design"), design=True),
             "<p>The prices were good numbers, so nothing is lost. Now they show as $8.50 and $6.00.</p>", ["Field Price: Data Type = Currency", "[Save Books]"], club(table("Books", [["BookID", "auto"], ["Title", "text"], ["Price", "money"]], [1, "The Glass Boat", 8.5], [2, "Night Train North", 6]))),
        task("Medium", "Two types to change", "<p>Two fields have the wrong type. Change them and save the table. <strong>JoinDate</strong> is a day, and <strong>HasPaid</strong> has the answer yes or no.</p>", club(table("Members", [["MemberID", "auto"], ["Phone", "text"], ["JoinDate", "text"], ["HasPaid", "text"]], view="design"), design=True),
             "<p>JoinDate is Date/Time and HasPaid is Yes/No. Phone stays Short Text.</p>", ["Field JoinDate: Data Type = Date/Time", "Field HasPaid: Data Type = Yes/No", "[Save Members]"], club(table("Members", [["MemberID", "auto"], ["Phone", "text"], ["JoinDate", "date"], ["HasPaid", "yesno"]], view="design")))],
    "remember": REM[2]})
C.append({
    "id": "make-a-table-in-design-view", "lesson": "make-a-table-in-design-view", "title": "Making a table in Design View",
    "intro": "<p>A table has two views. In <strong>Datasheet View</strong> each row is a record. In <strong>Design View</strong> each row is a field.</p><p>You make a new table in Design View and then type the records in Datasheet View.</p>",
    "terms": terms("Design View", "Description"),
    "steps": ["Choose <strong>Create</strong> &gt; <strong>Table Design</strong>.", "Type a field name and press <kbd>Tab</kbd>.", "Choose the data type from the list.", "Type a description if the name needs one.", "Go to the next row for the next field.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd>, type a table name and click OK."],
    "access": CREATE, "images": [img("two-views-of-a-table"), img("make-a-table-in-four-steps")],
    "example": {"title": "From design to records", "intro": "<p>Look at the design, then click <strong>Datasheet View</strong>. Click a box in the Pages column and look at the bar at the bottom of the window.</p>", "access": DESIGN,
                "base": club(books([*BOOKS[:3], ["Pages", "number", {"desc": "The number of the last page"}]], view="design"), design=True),
                "explain": ["The four rows of the design are the four columns of the table.", "The bar at the bottom shows the description of the field that you are in.", "The key shows that BookID is the primary key."]},
    "mistakes": [{"wrong": "Typing a book title in the Field Name column", "why": "Design View is for the fields, not for the records.", "right": "Type titles in Datasheet View"},
                 {"wrong": "Closing the new table and clicking No", "why": "Then Access does not keep your design.", "right": "Click Yes, or press Ctrl + S before you close it"}],
    "practice": [
        task("Easy", "Explain a field", "<p>Give the field Pages the description <strong>The number of the last page</strong> and save the table.</p>", club(books(BOOKS, view="design"), design=True), "<p>Type it in the third column, in the row for Pages. Then click Save.</p>",
             ["Field Pages: Description = The number of the last page", "[Save Books]"], club(books([*BOOKS[:3], ["Pages", "number", {"desc": "The number of the last page"}]], view="design"))),
        task("Medium", "A table for meetings", "<p>Make a new table with two fields: <strong>MeetingDate</strong> (Date/Time) and <strong>Place</strong> (Short Text). Save it as <strong>Meetings</strong>. If Access asks about a primary key, click No.</p>", club(books(BOOKS), create=True, open=""),
             "<p>Click Table Design to start. The new table shows in the Navigation Pane after you save it.</p>", ["[Create a table in Design View]", "New field: Field Name = MeetingDate, Data Type = Date/Time", "New field: Field Name = Place, Data Type = Short Text", "[Save Table1 as Meetings]"],
             club(table("Meetings", [["MeetingDate", "date"], ["Place", "text"]], view="design", key="")))],
    "remember": REM[3]})
C.append({
    "id": "primary-key-and-autonumber", "lesson": "primary-key-and-autonumber", "title": "Primary key and AutoNumber",
    "intro": "<p>Two people can have the same name, and two books can have the same title. The primary key tells them apart. It is different in every record and never empty.</p><p>An AutoNumber field is an easy primary key: Access fills it in.</p>",
    "terms": terms("Primary key", "AutoNumber"),
    "steps": ["Open the table in Design View.", "Is there a field that is always different, such as a student number? Click it.", "If not, add a field such as BookID with the type AutoNumber.", "Click <strong>Primary Key</strong>. A small key shows beside the field.", "Save the table."],
    "access": KEY, "images": [img("primary-key-two-rolos"), img("autonumber-gives-numbers")],
    "example": {"title": "The same code twice", "intro": "<p>ShelfCode is the primary key here. Add a book with the code <strong>A1</strong> and see what happens. Then change the code to <strong>A3</strong>.</p>",
                "base": club(table("Books", [["ShelfCode", "text"], ["Title", "text"]], ["A1", "The Glass Boat"], ["A2", "Night Train North"], key="ShelfCode")),
                "explain": ["Access does not save a second A1.", "With A3, the record is saved.", "Press <kbd>Esc</kbd> twice if you want to take the new record away."]},
    "mistakes": [{"wrong": "FirstName as the primary key", "why": "The second Ada cannot join the club.", "right": "MemberID, an AutoNumber field"}, {"wrong": "Trying to fill the gaps in an AutoNumber field", "why": "The numbers only tell records apart. They do not count them.", "right": "Leave the gaps"}],
    "practice": [
        task("Easy", "Set the key", "<p>MemberID is different for every member, but it is not the primary key yet. Set it and save the table.</p>", club(table("Members", MEMBERS, *M, view="design", key=""), design=True), "<p>Click MemberID, then Primary Key, then Save.</p>", ["[Primary Key: MemberID]", "[Save Members]"], club(table("Members", MEMBERS, *M))),
        task("Medium", "Add a number", "<p>This table has no field that is always different. Add <strong>BookID</strong> with the type AutoNumber, make it the primary key and save.</p>", club(table("Books", BOOKS[1:], *[r[1:] for r in B], view="design"), design=True), "<p>Access gives the books the numbers 1, 2 and 3. The new field is at the end, and that is fine.</p>",
             ["New field: Field Name = BookID, Data Type = AutoNumber", "[Primary Key: BookID]", "[Save Books]"], club(table("Books", BOOKS[1:] + BOOKS[:1], *[r[1:] + r[:1] for r in B])))],
    "remember": REM[4]})
LOANS = [["BookID", "auto"], ["Title", "text"], ["Kilos", "number"], ["DateBought", "date"]]
L = [[1, "The Glass Boat", 1, "2026-01-12"], [2, "Night Train North", 1, "2026-02-03"]]
C.append({
    "id": "field-size-and-format", "lesson": "field-size-and-format", "title": "Field size and format",
    "intro": "<p>Each field has properties, in the lower part of Design View.</p><ul><li><strong>Field Size</strong> of Short Text: the most characters, from 1 to 255.</li><li><strong>Field Size</strong> of Number: Long Integer for whole numbers, Double for decimals.</li><li><strong>Format</strong>: how a date, a number or money looks.</li></ul>",
    "terms": terms("Field Properties", "Field size", "Format"),
    "steps": ["Click the field in the top part of Design View.", "Change its Field Size or Format in the part below.", "Save the table.", "Go to Datasheet View and check how it looks."],
    "access": PROPS, "images": [img("field-size"), img("format-changes-the-look")],
    "example": {"title": "Try the formats", "intro": "<p>Click DateBought and choose a Format. Save, then look in Datasheet View. Try a second one.</p>", "access": FORMAT, "base": club(table("Books", LOANS, *L, view="design"), design=True),
                "explain": ["Long Date shows 12 January 2026 with the name of the day.", "Medium Date shows 12-Jan-26.", "The date in the table is the same each time."]},
    "mistakes": [{"wrong": "Field Size 5 for a first name", "why": "Sebastian does not fit.", "right": "A size with enough room, such as 30"}, {"wrong": "Long Integer for a weight of 0.4 kilos", "why": "Access keeps only whole numbers, so it becomes 0.", "right": "Double"}],
    "practice": [
        task("Easy", "A limit for titles", "<p>Give Title the Field Size <strong>60</strong> and save the table.</p>", club(table("Books", LOANS, *L, view="design"), design=True), "<p>All the titles are shorter than 60 characters, so nothing is lost.</p>", ["Field Title: Field Size = 60", "[Save Books]"],
             club(table("Books", [LOANS[0], ["Title", "text", {"size": 60}], *LOANS[2:]], *L, view="design"))),
        task("Medium", "Decimals and dates", "<p>Kilos must hold decimals, and DateBought must look like 12-Jan-26. Change both fields, save, and type the weight <strong>0.4</strong> for The Glass Boat.</p>", club(table("Books", LOANS, *L, view="design"), design=True),
             "<p>Kilos gets the Field Size Double. DateBought gets the Format Medium Date. Then type 0.4 in Datasheet View.</p>", ["Field Kilos: Field Size = Double", "Field DateBought: Format = Medium Date", "[Save Books]", "[Go to Datasheet View]", "Record 1: Kilos = 0.4"],
             club(table("Books", [*LOANS[:2], ["Kilos", "number", {"size": "Double"}], ["DateBought", "date", {"format": "Medium Date"}]], [1, "The Glass Boat", 0.4, "2026-01-12"], L[1])))],
    "remember": REM[5]})
C.append({
    "id": "change-the-fields-of-a-table", "lesson": "change-the-fields-of-a-table", "title": "Adding, renaming and deleting a field",
    "intro": "<p>You can change a table that has data in it. Renaming and adding are safe. Deleting a field, making it smaller or changing its type can lose data.</p>",
    "terms": terms("Backup"),
    "steps": ["Make a backup of the database.", "Open the table in Design View.", "<strong>Rename:</strong> type a new name over the old one.", "<strong>Add:</strong> type in the empty row at the end, or use Insert Rows.", "<strong>Delete:</strong> click the field, then Delete Rows. Read the question.", "Save the table, and read any warning before you go on."],
    "access": ROWS_BOX, "images": [img("add-or-rename-a-field"), img("what-can-be-lost")],
    "example": {"title": "Read the warning", "intro": "<p>Make the Field Size of Title <strong>10</strong> and click Save. What does the warning say? Click Cancel.</p>", "access": BACKUP, "base": club(books(BOOKS, view="design"), design=True),
                "explain": ["All three titles are longer than 10 characters, so all three would be cut.", "Cancel keeps the data. You can set a bigger size or click Undo.", "If you go on, The Glass Boat becomes The Glass."]},
    "mistakes": [{"wrong": "Deleting a field to change its name", "why": "You lose the data in every record.", "right": "Type the new name over the old one"}, {"wrong": "Clicking Yes before you read the question", "why": "You cannot get a deleted field back.", "right": "Read it, and make a backup first"}],
    "practice": [
        task("Easy", "Rename a field", "<p>Change the field name <strong>Pgs</strong> to <strong>Pages</strong> and save the table.</p>", club(books([*BOOKS[:3], ["Pgs", "number"]], view="design"), design=True), "<p>The numbers are still there. Only the name changed.</p>", ["Field Pgs: Field Name = Pages", "[Save Books]"], club(books(BOOKS))),
        task("Medium", "One out, one in", "<p>The club does not use the field <strong>Colour</strong>. Delete it. Then add the field <strong>OnLoan</strong> with the type Yes/No, and save.</p>", club(table("Books", [*BOOKS[:2], ["Colour", "text"]], [1, "The Glass Boat", "Blue"], [2, "Night Train North", "Red"], view="design"), design=True),
             "<p>OnLoan is a new field, so none of its boxes are ticked yet.</p>", ["Delete field Colour", "New field: Field Name = OnLoan, Data Type = Yes/No", "[Save Books]"], club(table("Books", [*BOOKS[:2], ["OnLoan", "yesno"]], [1, "The Glass Boat", False], [2, "Night Train North", False])))],
    "remember": REM[6]})

(PC / "notes-2.json").write_text(json.dumps({
    "title": "Section 2 Notes: Build a Table",
    "summary": "Detailed notes for Access Basic Section 2: planning the fields, data types, Design View, primary key and AutoNumber, field size and format, and adding, renaming and deleting fields, with diagrams, databases to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-2.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
