"""Builds content/access-course/notes-3.json (Access Basic, Section 3 notes). Run: python3 scripts/make_access_notes3.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section3 import CHECK, DEFAULT, EXCEL, IMPORT, LIST, REM, REQUIRED, RULE, T, TEST, TEXT, WIZARD


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do=None, solution=None):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, **({"do": do, "solution": solution} if do else {})}


def club(*tables, **kw):
    return {"file": "book-club", "tables": list(tables), **kw}


def design(t, **kw):   # a table whose design can be changed, with the settings of this section
    return club(t, design=True, rules=True, **kw)


def books(rows=None, view="", **extra):   # the Books table; extra: settings of a field, such as Pages={...}
    return table("Books", [f + ([extra[f[0]]] if f[0] in extra else []) for f in BF], *(B if rows is None else rows), **({"view": view} if view else {}))


BF = [["BookID", "auto"], ["Title", "text"], ["Genre", "text"], ["Pages", "number"]]
B = [[1, "The Glass Boat", "Adventure", 210], [2, "Night Train North", "Mystery", 184], [3, "Seven Small Keys", "Mystery", 96]]
GENRES = ["Adventure", "Mystery", "Funny"]
PAGES = {"required": True, "rule": "Between 1 And 2000", "message": "Type a number of pages from 1 to 2000."}
MF = [["MemberID", "auto"], ["FirstName", "text"], ["Phone", "text"], ["HasPaid", "yesno"]]
M = [[1, "Ada", "0555 0121", True], [2, "Bilal", "0555 0146", False], [3, "Chen", None, True]]
CSV = {"name": "new-books.csv", "text": "Title,Genre,Pages\nThe Loud Library,Funny,132\nA Map of Fog,Mystery,240\n"}
C = []
C.append({
    "id": "why-wrong-data-is-a-problem", "lesson": "why-wrong-data-is-a-problem", "title": "Why wrong data is a problem",
    "intro": "<p>Access finds exactly what you ask for. If a word is spelled wrong, or a number is in the wrong record, the answer is wrong too.</p><p><strong>Valid</strong> data follows the rules of the table. <strong>Accurate</strong> data is true. Good data is both.</p>",
    "terms": terms("Accurate data", "Valid data"),
    "steps": ["Decide which mistakes can happen: an empty field, a wrong number, two spellings.", "Set up the table so that Access stops them.", "Compare new records with the paper form or the email.", "Look through the table now and then for strange values."],
    "access": CHECK, "images": [img("wrong-data-wrong-answers"), img("valid-or-accurate")],
    "example": {"title": "Valid, but not accurate", "intro": "<p>Night Train North has 184 pages. Look at the number in the table. No rule could find this mistake.</p>", "base": club(table("Books", BF, B[0], [2, "Night Train North", "Mystery", 148], B[2], lock=True)),
                "explain": ["148 is a normal number of pages, so it is valid.", "It is not accurate: two digits changed places.", "Only a person with the book in hand can see this."]},
    "mistakes": [{"wrong": "Typing xxx in a field to go on quickly", "why": "The field looks full, but the fact is not there.", "right": "Leave it empty, and ask for the fact"}, {"wrong": "Trusting data because it follows the rules", "why": "Valid data can still be wrong.", "right": "Compare it with the form"}],
    "practice": [
        task("Easy", "Valid or accurate?", "<p>The rule for Pages is: from 1 to 2000. Seven Small Keys has 96 pages, but somebody types 69. Is that valid? Is it accurate?</p>", club(table("Books", BF, *B, lock=True)), "<p>It is valid, because 69 is from 1 to 2000. It is not accurate, because the book has 96 pages.</p>"),
        task("Medium", "One genre, two spellings", "<p>A search for Mystery finds only one book. Mend the record with the wrong spelling.</p>", club(table("Books", BF, B[0], [2, "Night Train North", "Mistery", 184], B[2])), "<p>It is record 2. The right word is Mystery, with a y.</p>", ["Record 2: Genre = Mystery"], club(table("Books", BF, *B)))],
    "remember": REM[1]})
C.append({
    "id": "required-fields-and-default-values", "lesson": "required-fields-and-default-values", "title": "Required fields and default values",
    "intro": "<p><strong>Required</strong> stops people from leaving a field empty. A <strong>default value</strong> fills in the usual answer, so there is less to type.</p>",
    "terms": terms("Required field", "Default value"),
    "steps": ["Open the table in Design View and click the field.", "Set <strong>Required</strong> to Yes, if you will always know this fact.", "Type the usual answer in <strong>Default Value</strong>, if there is one.", "Save the table.", "Add a record to see how it works."],
    "access": REQUIRED, "images": [img("required-field"), img("default-value")],
    "example": {"title": "See both settings", "intro": "<p>Look at the row with the star: Mystery is there already. Now choose that row, type <strong>300</strong> under Pages and click a different record. What does Access ask for?</p>", "access": DEFAULT, "base": club(books(Title={"required": True}, Genre={"default": "Mystery"})),
                "explain": ["Mystery is the default value of Genre.", "Title is required, so Access does not save a book without one.", "Type a title, or press <kbd>Esc</kbd> until the new record is gone."]},
    "mistakes": [{"wrong": "Required = Yes for a second phone number", "why": "Many people do not have one, so they type anything.", "right": "Required = No"}, {"wrong": "Expecting a new default to fill old records", "why": "It goes only in new records.", "right": "Change the old records yourself"}],
    "practice": [
        task("Easy", "Names, please", "<p>A member without a first name is no use. Make <strong>FirstName</strong> required and save the table.</p>", design(table("Members", MF, *M, view="design")), "<p>Click FirstName and set Required to Yes. All the old records have a name, so the test finds no problems.</p>",
             ["Field FirstName: Required = Yes", "[Save Members]"], club(table("Members", [MF[0], ["FirstName", "text", {"required": True}], *MF[2:]], *M))),
        task("Medium", "The usual genre", "<p>Most new books are adventures. Set the Default Value of <strong>Genre</strong> to <strong>Adventure</strong> and save. Then add the book <strong>Red Kite Summer</strong> with 150 pages.</p>", design(books(view="design")), "<p>You type only the title and the pages. Adventure is there already.</p>",
             ["Field Genre: Default Value = Adventure", "[Save Books]", "[Go to Datasheet View]", "New record: Title = Red Kite Summer, Pages = 150"], club(books([*B, [4, "Red Kite Summer", "Adventure", 150]], Genre={"default": "Adventure"})))],
    "remember": REM[2]})
C.append({
    "id": "validation-rules", "lesson": "validation-rules", "title": "Validation rules",
    "intro": "<p>A validation rule tests each value that somebody types. If the value does not pass, Access does not save it.</p><ul><li><strong>&gt;=0</strong> means 0 or more</li><li><strong>&lt;=30</strong> means 30 or less</li><li><strong>&gt;0</strong> means more than 0</li><li><strong>Between 0 And 30</strong> means 0 to 30, with both ends</li><li><strong>\"Dog\" Or \"Cat\"</strong> means one of these words</li></ul>",
    "terms": terms("Validation rule", "Between"),
    "steps": ["Think of the smallest and the biggest value that can be right.", "Click the field in Design View.", "Type the rule in <strong>Validation Rule</strong>.", "Save, and let Access test the old records.", "Try a good value and a bad value."],
    "access": RULE, "images": [img("validation-rule-tests-values"), img("how-to-write-a-rule")],
    "example": {"title": "Try the edges", "intro": "<p>Pages has the rule <strong>Between 1 And 2000</strong>. Type these values for a book, one at a time: <strong>0</strong>, <strong>1</strong>, <strong>2000</strong> and <strong>2001</strong>. Which ones pass?</p>", "access": TEST, "base": club(books(Pages={"required": True, "rule": "Between 1 And 2000"})),
                "explain": ["1 and 2000 pass, because Between has both ends in it.", "0 and 2001 are stopped.", "Always test a rule at its edges."]},
    "mistakes": [{"wrong": "=>0", "why": "The signs are the wrong way round.", "right": ">=0"}, {"wrong": ">0 for a price, when some things are free", "why": "This rule stops 0.", "right": ">=0"}, {"wrong": "0 to 30", "why": "Access does not understand this.", "right": "Between 0 And 30"}],
    "practice": [
        task("Easy", "No empty books", "<p>A book has 1 page or more. Give <strong>Pages</strong> the rule <strong>&gt;=1</strong> and save the table.</p>", design(books(view="design")), "<p>Every book in the table has more than 1 page, so all the old records pass the test.</p>", ["Field Pages: Validation Rule = >=1", "[Save Books]"], club(books(Pages={"rule": ">=1"}))),
        task("Medium", "A range, and an old mistake", "<p>Give <strong>Pages</strong> the rule <strong>Between 1 And 2000</strong> and save. Let Access test the old records. Then correct the wrong one: The Glass Boat has <strong>210</strong> pages.</p>", design(table("Books", BF, [1, "The Glass Boat", "Adventure", 21000], *B[1:], view="design")),
             "<p>The test finds 21000. The rule stops new mistakes, but you must mend the old one yourself.</p>", ["Field Pages: Validation Rule = Between 1 And 2000", "[Save Books]", "[Go to Datasheet View]", "Record 1: Pages = 210"], club(books(Pages={"rule": "Between 1 And 2000"})))],
    "remember": REM[3]})
C.append({
    "id": "validation-text", "lesson": "validation-text", "title": "Validation text",
    "intro": "<p>Validation text is your own message. Access shows it when a value breaks the rule. A good message says what to type.</p>",
    "terms": terms("Validation text"),
    "steps": ["Write the rule first.", "Type a short sentence in <strong>Validation Text</strong>.", "Start with a word such as Type or Choose.", "Use the same numbers as in the rule.", "Save, then type a wrong value to see your message."],
    "access": TEXT, "images": [img("rule-and-message"), img("a-message-that-helps")],
    "example": {"title": "Read the message", "intro": "<p>Type <strong>5000</strong> as the pages of a book and press <kbd>Tab</kbd>. Read the message. Then press <kbd>Esc</kbd>.</p>", "base": club(books(Pages=PAGES)),
                "explain": ["The message says which numbers are allowed.", "Nobody has to ask what went wrong.", "<kbd>Esc</kbd> puts the old number back."]},
    "mistakes": [{"wrong": "Wrong value!", "why": "The person does not know what to type.", "right": "Type a number of pages from 1 to 2000."}, {"wrong": "Changing the rule, but not the text", "why": "The message then has the wrong numbers.", "right": "Change both"}],
    "practice": [
        task("Easy", "Add a message", "<p>Pages has a rule already. Give it the text <strong>Type 1 or more.</strong> and save the table.</p>", design(books(view="design", Pages={"rule": ">=1"})), "<p>Click Pages and type the sentence in Validation Text, under the rule.</p>", ["Field Pages: Validation Text = Type 1 or more.", "[Save Books]"], club(books(Pages={"rule": ">=1", "message": "Type 1 or more."}))),
        task("Medium", "Rule and text together", "<p>Give Pages the rule <strong>Between 1 And 900</strong> and the text <strong>Type a number from 1 to 900.</strong> Save the table.</p>", design(books(view="design")), "<p>The rule and the text have the same two numbers.</p>",
             ["Field Pages: Validation Rule = Between 1 And 900, Validation Text = Type a number from 1 to 900.", "[Save Books]"], club(books(Pages={"rule": "Between 1 And 900", "message": "Type a number from 1 to 900."})))],
    "remember": REM[4]})
C.append({
    "id": "drop-down-lists", "lesson": "drop-down-lists", "title": "Drop-down lists",
    "intro": "<p>With a drop-down list, people choose a value and do not have to type it. It is quicker, and there is only one way to spell each word.</p>",
    "terms": terms("Drop-down list", "Lookup Wizard", "Limit to List"),
    "steps": ["Open the table in Design View.", "In the <strong>Data Type</strong> list of the field, choose <strong>Lookup Wizard</strong>.", "Choose <strong>I will type in the values that I want</strong> and click Next.", "Type each value in its own row and click Next.", "Tick <strong>Limit to List</strong> if other values are not allowed. Click Finish.", "Save the table."],
    "access": WIZARD, "images": [img("drop-down-list"), img("lookup-wizard-steps")],
    "example": {"title": "Try to break the list", "intro": "<p>Change the genre of a book with the arrow. Then type <strong>Scary</strong> and press <kbd>Tab</kbd>.</p>", "access": LIST, "base": club(books(Genre={"list": GENRES, "only": True})),
                "explain": ["You can choose Adventure, Mystery or Funny.", "Scary is not in the list, so Access stops it.", "To allow it, somebody must add it to the list in Design View."]},
    "mistakes": [{"wrong": "A list for first names", "why": "There are far too many names.", "right": "A list only for a few answers"}, {"wrong": "Forgetting Limit to List", "why": "People can still type a word that is not there.", "right": "Tick it, or set Limit To List to Yes"}],
    "practice": [
        task("Easy", "Close the gap", "<p>Genre has a list, but people can type other words. Set <strong>Limit To List</strong> to <strong>Yes</strong> and save the table.</p>", design(books(view="design", Genre={"list": GENRES})), "<p>Click Genre. Limit To List is the last setting below.</p>", ["Field Genre: Limit to List = Yes", "[Save Books]"], club(books(Genre={"list": GENRES, "only": True}))),
        task("Medium", "Make the list", "<p>Use the Lookup Wizard to give <strong>Genre</strong> a list with <strong>Adventure</strong>, <strong>Mystery</strong> and <strong>Funny</strong>. Tick Limit to List and save.</p>", design(books(view="design")), "<p>Type the three words, each on its own line.</p>",
             ["Field Genre: List = Adventure; Mystery; Funny, Limit to List = Yes", "[Save Books]"], club(books(Genre={"list": GENRES, "only": True})))],
    "remember": REM[5]})
C.append({
    "id": "import-a-csv-file", "lesson": "import-a-csv-file", "title": "Importing a list",
    "intro": "<p>A CSV file is a table in plain text. The first line often has the names of the fields. Each other line is one record, with commas between the values.</p><p>You can import it as a new table, or append the records to a table that you have.</p>",
    "terms": terms("CSV file", "Import", "Append"),
    "steps": ["Open the CSV file and look at it. Do the names match the fields of your table?", "Close the file.", "In Access, choose <strong>Text File</strong> and find the file.", "Choose a new table, or append to a table.", "Choose <strong>Comma</strong> and tick <strong>First Row Contains Field Names</strong>.", "Finish, read the message and check the new records."],
    "access": IMPORT, "images": [img("csv-file-to-table"), img("field-names-must-match")],
    "example": {"title": "With and without the tick", "intro": "<p>Click <strong>Text File</strong>, choose <strong>a new table</strong> and click OK. Look at the preview. Then tick <strong>First Row Contains Field Names</strong> and look again.</p>", "access": EXCEL, "base": club(books(), **{"import": [CSV]}),
                "explain": ["Without the tick, the names are a record, and the fields are called Field1, Field2 and Field3.", "With the tick, the names are at the top, where they belong.", "Go on to the last page to make the new table, or click Cancel."]},
    "mistakes": [{"wrong": "Forgetting First Row Contains Field Names", "why": "The names come into the table as a record.", "right": "Tick it when line 1 has the names"}, {"wrong": "Importing the same file twice", "why": "Every record is there two times.", "right": "Look at the table before you import again"}],
    "practice": [
        task("Easy", "Read a CSV file", "<p>A file has these three lines: <strong>Title,Pages</strong> then <strong>Blue Door,88</strong> then <strong>Ten Lamps,120</strong>. How many records will you get, and how many fields?</p>", club(books(lock=True)), "<p>Two records with two fields each. The first line has the names, so it is not a record.</p>"),
        task("Medium", "Add the new books", "<p>Append the file <strong>new-books.csv</strong> to the table Books. The first row has the field names.</p>", club(books(), **{"import": [CSV]}), "<p>Books has 5 records now. Access gave the new ones the numbers 4 and 5.</p>",
             ["[Import new-books.csv into Books]"], club(books([*B, [4, "The Loud Library", "Funny", 132], [5, "A Map of Fog", "Mystery", 240]])))],
    "remember": REM[6]})

(PC / "notes-3.json").write_text(json.dumps({
    "title": "Section 3 Notes: Keep Data Correct",
    "summary": "Detailed notes for Access Basic Section 3: valid and accurate data, required fields, default values, validation rules and text, drop-down lists, and importing a CSV file, with diagrams, databases to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-3.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
