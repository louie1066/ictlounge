"""Builds content/access-course/notes-1.json (Access Basic, Section 1 notes). Run: python3 scripts/make_access_notes1.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import ADD, DELETE, DOGS, FILE, FORM, MOVE, OPEN, PC, REM, REPORT, SAVE, T, VIEW, animals, base, img, table


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do=None, solution=None):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, **({"do": do, "solution": solution} if do else {})}


BOOKS = [["BookID", "auto"], ["Title", "text"], ["Author", "text"], ["Pages", "number"]]
B = [[1, "The Glass Boat", "Mina Holt", 210], [2, "Night Train North", "Joe Abara", 184], [3, "Seven Small Keys", "Mina Holt", 96], [4, "A Map of Rain", "Lucy Penn", 320]]
books = lambda *rows, **kw: {"file": "book-club", "tables": [table("Books", BOOKS, *(rows or B), **kw)]}

C = []
C.append({
    "id": "what-a-database-is", "lesson": "what-a-database-is", "title": "What a database is",
    "intro": "<p>Data means facts. A database keeps a lot of facts in order, so that you can find the ones you need.</p><p>Microsoft Access is a program for making databases on a Windows computer. All the data is in tables, and each table is about one kind of thing.</p>",
    "terms": terms("Data", "Database"),
    "steps": ["Think about what you want to keep facts about, such as animals, books or members.", "Give each kind of thing its own table.", "Decide which facts you need about each one.", "Type the facts in, one thing in each row."],
    "images": [img("what-a-database-is"), img("spreadsheet-or-database")],
    "example": {"title": "A book club", "intro": "<p>This database is about books. Click the boxes and find the shortest book.</p>", "base": {**books(lock=True)},
                "explain": ["The shortest book is Seven Small Keys, with 96 pages.", "Each row is about one book.", "The members of the club are people, not books, so they would go in another table."]},
    "mistakes": [{"wrong": "Books and members typed in one table", "why": "A member has no pages, and a book has no phone number. Half of the boxes stay empty.", "right": "One table for books and one table for members"},
                 {"wrong": "Using a database to add up one shopping list", "why": "A spreadsheet is quicker for a few numbers.", "right": "A database for many records, a spreadsheet for sums"}],
    "practice": [
        task("Easy", "Find an answer", "<p>Which author wrote two of the books? Look down the Author column.</p>", {**books(lock=True)}, "<p>Mina Holt wrote The Glass Boat and Seven Small Keys.</p>"),
        task("Medium", "Two facts in the wrong places", "<p>In one record, the title and the author have changed places. Put them right.</p>", books(*B[:3], [4, "Lucy Penn", "A Map of Rain", 320]),
             "<p>It is record 4. The title is A Map of Rain and the author is Lucy Penn.</p>", ["Record 4: Title = A Map of Rain, Author = Lucy Penn"], books())],
    "remember": REM[1]})
C.append({
    "id": "the-access-window", "lesson": "the-access-window", "title": "The Access window",
    "intro": "<p>An Access file has many objects inside it.</p><ul><li>The <strong>Navigation Pane</strong> on the left lists the objects.</li><li>The <strong>ribbon</strong> at the top holds the buttons, sorted into tabs such as Home and Create.</li><li>An object that you open fills the space in the middle. Each one has its own tab.</li></ul>",
    "terms": terms("Object", "Navigation Pane", "Ribbon"),
    "steps": ["Find the object that you need in the Navigation Pane.", "Double-click its name.", "To go back to another open object, click its tab.", "To close an object, click the × on its tab.", "If the Navigation Pane is hidden, press <kbd>F11</kbd>."],
    "access": OPEN, "images": [img("access-window"), img("four-kinds-of-object")],
    "example": {"title": "One set of data, four objects", "intro": "<p>Open all four objects. Then change Misty's age in the table and open the form, the query or the report again.</p>",
                "base": base(animals(5), queries=[DOGS], forms=[FORM], reports=[REPORT], open="Animals"),
                "explain": ["The query Dogs shows only the dogs.", "The report shows the new age, because it gets its data from the table.", "On this page you can only look at the query, the form and the report. In later sections you will make your own."]},
    "mistakes": [{"wrong": "Typing in a report", "why": "A report is only for reading and printing.", "right": "Open the table, or a form, to change data"}],
    "practice": [
        task("Easy", "Open and close", "<p>Open the query <strong>Dogs</strong>. How many dogs are there? Then close it and go back to the table.</p>", base(animals(), queries=[DOGS]), "<p>There are 3 dogs: Biscuit, Rolo and Bruno. Click the × on the tab Dogs to close the query. The data is still safe in the table.</p>"),
        task("Medium", "Which table?", "<p>Tom cannot come on Friday now. Open the right table and change his day to <strong>Saturday</strong>.</p>",
             base(animals(4), table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["HelpDay", "text"]], [1, "Ines", "Monday"], [2, "Tom", "Friday"]), open=""),
             "<p>Tom is a person, so he is in the table Volunteers.</p>", ["[Open Volunteers]", "Record 2 (Tom): HelpDay = Saturday"],
             base(table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["HelpDay", "text"]], [1, "Ines", "Monday"], [2, "Tom", "Saturday"])))],
    "remember": REM[2]})
C.append({
    "id": "tables-records-and-fields", "lesson": "tables-records-and-fields", "title": "Tables, records and fields",
    "intro": "<p>A table has rows and columns. A row is a <strong>record</strong> and a column is a <strong>field</strong>. The field names are at the top, and they are not a record.</p>",
    "terms": terms("Table", "Record", "Field", "Datasheet View"),
    "steps": ["Read the field names first. They tell you which facts the table holds.", "Read across a row to learn everything about one thing.", "Read down a column to compare one fact, such as age.", "Check that each field holds only one kind of fact."],
    "access": VIEW, "images": [img("table-record-field"), img("one-fact-in-each-field")],
    "example": {"title": "Count the records and fields", "intro": "<p>Count the records, then the fields. The bar at the bottom of the table helps with one of them.</p>", "base": base(animals(6, lock=True)),
                "explain": ["There are 6 records, one for each animal.", "There are 5 fields: AnimalID, AnimalName, Species, Age and Adopted.", "Adopted has tick boxes. A tick means yes."]},
    "mistakes": [{"wrong": "Ines Costa in a field called FullName", "why": "You cannot sort by last name when both names are in one field.", "right": "Ines in FirstName and Costa in LastName"},
                 {"wrong": "nine in the Age field", "why": "Access cannot work with a number that is typed as a word.", "right": "9"}],
    "practice": [
        task("Easy", "Fill the gap", "<p>One book has no author. Type <strong>Joe Abara</strong> in the right place.</p>", books(B[0], [2, "Night Train North", None, 184], *B[2:]), "<p>It is record 2, Night Train North.</p>", ["Record 2: Author = Joe Abara"], books()),
        task("Medium", "One fact in each field", "<p>One record has the number of pages in the wrong field. Put it in the Pages field, as a number.</p>", books(*B[:2], [3, "Seven Small Keys (96 pages)", "Mina Holt", None], B[3]),
             "<p>The title of record 3 is only Seven Small Keys. The number 96 goes in Pages. The word pages is not needed.</p>", ["Record 3: Title = Seven Small Keys, Pages = 96"], books())],
    "remember": REM[3]})
C.append({
    "id": "move-around-a-table", "lesson": "move-around-a-table", "title": "Moving around a table",
    "intro": "<p>The row that you are in is the <strong>current record</strong>. Access marks it with a colour at the start of the row.</p><p>Use the keyboard to go from field to field. Use the record buttons at the bottom to jump to other records.</p>",
    "terms": terms("Current record", "Record buttons"),
    "steps": ["Click a field to start.", "Press <kbd>Tab</kbd> for the next field, or <kbd>Shift</kbd> + <kbd>Tab</kbd> to go back.", "Press the <kbd>Down arrow</kbd> for the same field in the next record.", "To jump, click a record button, or type a number in the box and press <kbd>Enter</kbd>."],
    "access": MOVE, "images": [img("move-from-field-to-field"), img("record-buttons")],
    "example": {"title": "A race with the keyboard", "intro": "<p>Click Biscuit. Go to Bruno's age without the mouse. How few keys do you need?</p>", "base": base(animals(), tools=[]),
                "explain": ["One way: press Tab twice to get to Age, then the Down arrow seven times.", "A quicker way: press Tab twice, then <kbd>Ctrl</kbd> + <kbd>Down arrow</kbd> for the last record.", "On a phone, use the record buttons and tap the field."]},
    "mistakes": [{"wrong": "Typing before you look at the name", "why": "You can change the wrong record, and Access saves it when you move on.", "right": "Check which record you are in, then type"}],
    "practice": [
        task("Easy", "Last, then first", "<p>Use the record buttons to go to the last record and then to the first. Which animals are they?</p>", base(animals(), tools=[]), "<p>The last one is Bruno and the first one is Biscuit.</p>"),
        task("Medium", "Two birthdays", "<p>Clover is now <strong>4</strong> and Hazel is now <strong>2</strong>. Change both ages. Use only the keyboard if you have one.</p>", base(animals(), tools=[]),
             "<p>Clover is record 5 and Hazel is record 7. From Clover's age, press the Down arrow twice.</p>", ["Record 5 (Clover): Age = 4", "Record 7 (Hazel): Age = 2"], base(animals(change={5: {"Age": 4}, 7: {"Age": 2}})))],
    "remember": REM[4]})
C.append({
    "id": "add-change-and-delete-records", "lesson": "add-change-and-delete-records", "title": "Adding, changing and deleting records",
    "intro": "<p>You add a record in the row with the star. A pencil at the start of a row means that the record is not saved yet.</p><p>While you see the pencil, <kbd>Esc</kbd> can take your change back.</p>",
    "terms": terms("New record row"),
    "steps": ["<strong>Add:</strong> press <kbd>Ctrl</kbd> + <kbd>+</kbd>, or click the row with the star. Type each fact and press <kbd>Tab</kbd>.", "<strong>Change:</strong> click the field and type. Press <kbd>Esc</kbd> if it was a mistake.", "<strong>Delete:</strong> click the record and press <kbd>Ctrl</kbd> + <kbd>-</kbd>. Read the question before you click Yes.", "Go to another record to save."],
    "access": ADD, "images": [img("add-a-record"), img("undo-or-delete")],
    "example": {"title": "Watch the pencil", "intro": "<p>Add an animal of your own. Watch the start of the row and the bar at the bottom while you type.</p>", "base": base(animals(5)),
                "access": DELETE,
                "explain": ["The star turns into a pencil when you start to type.", "AnimalID gets the next number by itself.", "The bar says <strong>All records saved</strong> after you go to another record."]},
    "mistakes": [{"wrong": "Deleting a record because one fact is wrong", "why": "You lose all the other facts too.", "right": "Change only the field that is wrong"},
                 {"wrong": "Typing a new animal over an old one", "why": "The old animal is gone from the table.", "right": "Use the row with the star"}],
    "practice": [
        task("Easy", "A new book", "<p>Add this book: Title <strong>The Quiet Bee</strong>, Author <strong>Sam Osei</strong>, Pages <strong>150</strong>.</p>", books(), "<p>The new record is number 5. You do not type the BookID.</p>", ["New record: Title = The Quiet Bee, Author = Sam Osei, Pages = 150"], books(*B, [5, "The Quiet Bee", "Sam Osei", 150])),
        task("Medium", "The same book twice", "<p>One book is in the table twice. Delete the second record. Then change the pages of A Map of Rain to <strong>302</strong>.</p>", books(*B, [5, "The Glass Boat", "Mina Holt", 210]),
             "<p>The Glass Boat has the numbers 1 and 5. Delete number 5, because it is the second one.</p>", ["Delete record 5", "Record 4: Pages = 302"], books(*B[:3], [4, "A Map of Rain", "Lucy Penn", 302]))],
    "remember": REM[5]})
C.append({
    "id": "saving-in-access", "lesson": "saving-in-access", "title": "Saving in Access",
    "intro": "<p>Access saves each record for you when you leave it. You save the design of the objects yourself with <kbd>Ctrl</kbd> + <kbd>S</kbd>.</p><p>Everything is in one file that ends in .accdb.</p>",
    "terms": terms(".accdb", "Enable Content"),
    "steps": ["Choose <strong>File</strong> &gt; <strong>New</strong> &gt; <strong>Blank database</strong>.", "Type a file name that says what is in it, choose a folder and click <strong>Create</strong>.", "Type your records. Access saves each one when you go to the next.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd> when you change the design, and give a new table a clear name."],
    "access": SAVE, "images": [img("who-saves-what"), img("accdb-and-enable-content")],
    "example": {"title": "Two kinds of saving", "intro": "<p>Add a record to this new table, then press Ctrl + S and call the table <strong>Members</strong>.</p>", "access": FILE,
                "base": {"file": "book-club", "tables": [table("Table1", [["MemberID", "auto"], ["FirstName", "text"], ["Town", "text"]], [1, "Ada", "Elmford"], [2, "Bilal", "Westbridge"], unsaved=True)], "tools": ["new"], "save": {"folders": ["Documents", "Clubs"]}},
                "explain": ["The record was saved when you left it. Access did not ask you anything.", "The table needed a name, so Access asked you for one.", "The file name in the red bar did not change. The file and the table each have their own name."]},
    "mistakes": [{"wrong": "Table1", "why": "This name does not say what is in the table.", "right": "Members"}, {"wrong": "Clicking Enable Content in a file from a stranger", "why": "The file could hold a harmful program.", "right": "Close the file. Click the button only if you trust it"}],
    "practice": [
        task("Easy", "A clear name", "<p>Save this new table with a name that says what is in it.</p>", {"file": "book-club", "tables": [table("Table1", BOOKS, *B[:2], unsaved=True)], "tools": []}, "<p>Press Ctrl + S. <strong>Books</strong> is a good name. The Navigation Pane shows the new name.</p>"),
        task("Medium", "A copy for today", "<p>Save the whole database with the name <strong>book-club-may</strong> in the <strong>Clubs</strong> folder. Then change the pages of The Glass Boat to <strong>212</strong>.</p>", {**books(), "save": {"folders": ["Documents", "Clubs"]}},
             "<p>Click Save Database As first. In Access, the change then goes into the new file, and the old file stays as it was.</p>", ["[Save the database as book-club-may in Clubs]", "Record 1: Pages = 212"], books([1, "The Glass Boat", "Mina Holt", 212], *B[1:]))],
    "remember": REM[6]})

(PC / "notes-1.json").write_text(json.dumps({
    "title": "Section 1 Notes: Meet Access",
    "summary": "Detailed notes for Access Basic Section 1: what a database is, the Access window, tables, records and fields, moving around, adding, changing and deleting records, and saving, with diagrams, databases to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
