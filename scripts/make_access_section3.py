"""Builds content/access-course/section-3.json (Access Basic, Section 3 Keep Data Correct). Run: python3 scripts/make_access_section3.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes3.py. Practice files: scripts/make_access_practice.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Good data).
Checked on 24 Dec 2026 against Microsoft support: Require a value in a field (General tab, Required = Yes; not for AutoNumber), Set default values for fields or controls
(only new records; Date() for today), Restrict data input by using validation rules (Between includes both ends; Table Design > Test Validation Rules), Create or delete a
values list field (Lookup Wizard, "I will type in the values that I want", Limit to List), Import or link to data in a text file (External Data > New Data Source > From
File > Text File; close the file first; the names must match; a record that breaks a rule is an error).
Not sure (claude/access-course-checks-for-mark.md): if a field with a rule can be left empty (tasks make it required too), and if real Access keeps the good rows of a file when one is bad
(the practice window in Lesson 6 does; the real practice .csv has no bad rows)."""
import json

from make_access_section1 import PC, base, chk, img, rec, table
from make_access_section2 import SAME, field

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Accurate data": "Data that is true and has no mistakes.",
    "Valid data": "Data that follows the rules of the table. It can still be wrong.",
    "Required field": "A field that you must fill in before Access saves the record.",
    "Default value": "A value that Access puts in each new record for you. You can change it.",
    "Validation rule": "A test that data must pass before Access accepts it, such as &gt;=0.",
    "Between": "A word for a range of values. Between 0 And 30 includes 0 and 30.",
    "Validation text": "The message that Access shows when data breaks a validation rule.",
    "Drop-down list": "A list of choices that opens when you click an arrow.",
    "Lookup Wizard": "A tool that helps you make a drop-down list, step by step.",
    "Limit to List": "A setting that stops people typing anything that is not in the list.",
    "CSV file": "A plain text file that holds a table, with commas between the values.",
    "Import": "To copy data from another file into your database.",
    "Append": "To add records to the end of a table that you already have.",
}
REM = {
    1: ["Wrong data gives wrong answers.", "It is easier to stop a mistake than to find it later."],
    2: ["Make a field required only if you will always know what to type.", "A default value goes in new records only, not in old ones."],
    3: ["A validation rule stops values that cannot be right.", "It cannot find every mistake, so check your data too."],
    4: ["Good validation text says how to fix the mistake, such as \u201cType an age from 0 to 30.\u201d"],
    5: ["Use a drop-down list when there are only a few answers.", "Everyone then spells them the same way."],
    6: ["Before you import, check that the field names in the file match your table.", "After you import, check the new records."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
CHECK = {"win": "Ctrl + F (find a value)", "note": "Access cannot know if a fact is true. Compare new records with the paper form or the email that they came from."}
REQUIRED = {"path": "Home > View > Design View", "mouse": "click the field, then set <strong>Required</strong> to <strong>Yes</strong> on the General tab below.", "win": "F6 (go to the Field Properties and back)",
            "note": "An AutoNumber field has no Required setting, because Access always fills it in."}
DEFAULT = {"mouse": "click the field in Design View, then type in <strong>Default Value</strong> on the General tab.", "note": "Access puts quotation marks around words for you. In a date field, type <strong>Date()</strong> to get today's date."}
RULE = {"mouse": "click the field in Design View, then type in <strong>Validation Rule</strong> on the General tab.", "note": "The button with three dots opens the Expression Builder, which helps with long rules. You do not need it for these."}
TEST = {"path": "Table Design > Test Validation Rules", "note": "This tests the records that are in the table already."}
TEXT = {"mouse": "click the field in Design View, then type in <strong>Validation Text</strong>, under Validation Rule.", "note": "If you leave it empty, Access shows a message of its own, which is longer and harder to read."}
LIST = {"mouse": "click the arrow in the field, then a value.", "win": "Alt + Down arrow (open the list)", "note": "You can also type the value. That is often quicker."}
WIZARD = {"mouse": "in Design View, open the <strong>Data Type</strong> list of the field and choose <strong>Lookup Wizard</strong>.", "note": "To change the list later, click the field and then the <strong>Lookup</strong> tab below. Row Source has the values, and Limit To List is there too."}
EXCEL = {"path": "External Data > New Data Source > From File > Excel", "note": "An Excel workbook works in almost the same way. Put the field names in the first row, and leave no empty rows above them."}
IMPORT = {"path": "External Data > New Data Source > From File > Text File", "note": "Close the CSV file and the table first. At the end, Access asks if you want to save the import steps. Click <strong>Close</strong> if you do not need them again."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Fee", "money"]]
A = [[1, "Biscuit", "Dog", 4, 90], [2, "Misty", "Cat", 2, 60], [3, "Pepper", "Rabbit", 1, 25], [4, "Rolo", "Dog", 7, 90]]
AGE = {"required": True, "rule": "Between 0 And 30", "message": "Type an age from 0 to 30."}
KINDS = ["Dog", "Cat", "Rabbit", "Goat"]


def af(**extra):   # the fields of Animals, with settings: af(Age={...})
    return [f + ([extra[f[0]]] if f[0] in extra else []) for f in AF]


def rules(*tables, **kw):   # a database whose Design View has the settings of this section
    return base(*tables, design=True, rules=True, **kw)


def ids(*n):
    return [{"AnimalID": i} for i in n]


OTHERS = "Something else changed too: look at {got}. Click Reset database to start again."
TEST_YES = "<p>If Access asks to test the old records, click <strong>Yes</strong>.</p>"
NEW_CSV = {"name": "new-animals.csv", "text": "AnimalName,Species,Age\nPoppy,Goat,2\nJuno,Dog,3\nFern,Cat,1\n"}
BAD_CSV = {"name": "new-animals.csv", "text": "AnimalName,Species,Age\nPoppy,Goat,2\nJuno,Dog,45\nFern,Cat,1\n"}
CF = [["AnimalID", "auto"], ["AnimalName", "text", {"required": True}], ["Species", "text"], ["Age", "number", AGE]]
C4 = [r[:4] for r in A]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "why-wrong-data-is-a-problem", "title": "Why Wrong Data Is a Problem",
        "summary": "See how one typing mistake gives a wrong answer, and learn the difference between valid and accurate data.",
        "steps": [
            {"type": "learn", "title": "One small mistake",
             "html": "<p>Willow Lane Animal Rescue asks its database: how many dogs do we have? The answer is 2, but there are 3 dogs. What went wrong?</p><p>Somebody typed <strong>Dgo</strong>. A person can guess what that means. Access cannot. It looks for exactly the word that you ask for.</p>"
                     "<p>We want <strong>accurate</strong> data.</p><!--term--><p>Try it: look down the Species column and find the mistake.</p>",
             "terms": [term("Accurate data")], "image": img("wrong-data-wrong-answers"), "base": base(table("Animals", AF, A[0], A[1], [4, "Rolo", "Dgo", 7, 90], [5, "Juno", "Dog", 3, 90], lock=True)),
             "after": "<p>Wrong data costs time and money. A wrong phone number means nobody answers. A wrong fee means a new owner pays too much.</p>"},
            {"type": "quiz", "ask": "Three dogs are in a table, but one has the species Dgo. You search for Dog. How many records do you get?", "options": ["2", "3", "1", "0"], "answer": 0,
             "explain": "Access finds the two records with exactly the word Dog. It does not know that Dgo is a mistake.", "pos": 2},
            {"type": "learn", "title": "Valid is not the same as accurate",
             "html": "<p>In this section you give a table some rules. For example: an age is from 0 to 30. Data that follows the rules is <strong>valid</strong>.</p><!--term-->"
                     "<p>Biscuit is 4 years old. If you type 400, a rule can stop you. If you type 14, the rule sees nothing wrong, because an animal can be 14. The data is valid, but it is not accurate.</p>",
             "terms": [term("Valid data")], "image": img("valid-or-accurate"),
             "after": "<p>So you need both:</p><ul><li><strong>rules</strong>, which stop values that cannot be right</li><li><strong>your own eyes</strong>, to compare the record with the paper form</li></ul>",
             "access": CHECK, "cheat": [{"code": "Accurate", "say": "The data is true"}, {"code": "Valid", "say": "The data follows the rules, but it can still be wrong"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The rule says that an age is from 0 to 30. Misty is 2 years old, but you type 12. What does Access do?",
             "options": ["It saves 12, because 12 follows the rule", "It changes 12 to 2", "It stops you, because Misty is 2", "It deletes the record of Misty"], "answer": 0, "explain": "12 is valid, but it is not accurate. Access does not know how old Misty is.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about data.", "code": ["Data that is true is", "[[accurate]].", "Data that follows the rules", "is [[valid]].", "Wrong data gives [[wrong]]", "answers."], "extra": ["required", "better"],
             "explain": "Valid data can still be wrong. Rules help, but you must check too."},
            {"type": "code", "title": "Find the mistake: a species with three spellings",
             "html": "<p>The centre has three dogs, but a search for Dog finds only one.</p><ul><li>Find the two records where the word Dog is spelled wrong.</li><li>Type <strong>Dog</strong> in both of them.</li></ul>",
             "base": base(table("Animals", AF, [1, "Biscuit", "Dgo", 4, 90], A[1], A[2], [4, "Rolo", "Dogg", 7, 90], [5, "Juno", "Dog", 3, 90]), tools=[]),
             "hint": "Look at the first and the fourth record. Click the word, take the old one out and type Dog.",
             "checks": [chk("records", "A search for Dog finds 3 records", "3 records should have the species Dog. Now there are {got}.", find={"Species": "Dog"}, is_=3), chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(1, 4))],
             "solution": ["Record 1 (Biscuit): Species = Dog", "Record 4 (Rolo): Species = Dog"]},
            {"type": "code", "title": "Your turn: check the paper cards",
             "html": "<p>Compare the table with the paper cards of the animals:</p><ul><li><strong>Biscuit:</strong> dog, 4 years, fee $90</li><li><strong>Misty:</strong> cat, 2 years, fee $60</li><li><strong>Pepper:</strong> rabbit, 1 year, fee $25</li><li><strong>Rolo:</strong> dog, 7 years, fee $90</li></ul><p>Two values in the table are not accurate. Find them and mend them.</p>",
             "base": base(table("Animals", AF, A[0], [2, "Misty", "Cat", 12, 60], A[2], [4, "Rolo", "Dog", 7, 900]), tools=[]),
             "hint": "Read one card at a time. Look at the age of Misty and the fee of Rolo.",
             "checks": [rec("Misty", "Age", 2, "Misty is 2 years old"), rec("Rolo", "Fee", 90, "The fee of Rolo is $90"), chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(2, 4))],
             "solution": ["Record 2 (Misty): Age = 2", "Record 4 (Rolo): Fee = 90"]},
        ]})

    # ---------- Lesson 2 ----------
    rf = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Adopted", "yesno"]]
    R = [[1, "Biscuit", "Dog", False], [2, "Misty", "Cat", True], [3, "Pepper", "Rabbit", False]]
    out.append({
        "id": "required-fields-and-default-values", "title": "Required Fields and Default Values",
        "summary": "Make sure that important facts are never left out, and let Access type the usual answer for you.",
        "steps": [
            {"type": "learn", "title": "This fact must be there",
             "html": "<p>A record without a name is not much use. You can tell Access that a field must have a value.</p><!--term--><p>Here AnimalName is a <strong>required field</strong>. Try it:</p><ol><li>In the new record row, type <strong>Dog</strong> under Species. Leave AnimalName empty.</li>"
                     "<li>Click a different record. Read the message.</li><li>Type the name <strong>Juno</strong>. Now you can leave the record.</li></ol>",
             "terms": [term("Required field")], "image": img("required-field"), "base": rules(table("Animals", [rf[0], ["AnimalName", "text", {"required": True}], *rf[2:]], *R)),
             "after": "<p>Be careful with this setting. If a fact is not always known, do not make it required. People then type anything, such as xxx, to get past it.</p>", "access": REQUIRED},
            {"type": "quiz", "ask": "A club has a table of members. Which field is a bad choice for Required?", "options": ["SecondPhone", "FirstName", "LastName", "JoinDate"], "answer": 0,
             "explain": "Many people have only one phone number. The club always knows the name and the day that a person joined.", "pos": 1},
            {"type": "learn", "title": "Let Access type it",
             "html": "<p>Most new animals at the centre are dogs. So why type Dog every time? Set a <strong>default value</strong>.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Species</strong> in the list of fields.</li><li>In the part below, type <strong>Dog</strong> in <strong>Default Value</strong>.</li>"
                     "<li>Click <strong>Save</strong>, then <strong>Datasheet View</strong>. Look at the row with the star.</li></ol>",
             "terms": [term("Default value")], "image": img("default-value"), "base": rules(table("Animals", rf, *R, view="design")),
             "after": "<p>Two more examples:</p><ul><li><strong>Adopted:</strong> the default value No is right for every new animal.</li><li><strong>A date field:</strong> <strong>Date()</strong> puts in the date of today.</li></ul>",
             "access": DEFAULT, "cheat": [{"code": "Required = Yes", "say": "Access saves the record only when this field has a value"}, {"code": "Default Value", "say": "Goes in every new record by itself"}, {"code": "Date()", "say": "The date of today, for a date field"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You set the Default Value of Species to Dog and save the table. What happens to the 3 animals that are there already?", "base": base(table("Animals", rf, *R)),
             "options": ["Nothing. They stay as they are", "They all become dogs", "Only Misty becomes a dog", "Access deletes them"], "answer": 0, "explain": "A default value goes only in new records. Misty is still a cat.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about the two settings.", "code": ["A [[required]] field must", "have a value.", "A [[default]] value goes in", "each [[new]] record."], "extra": ["old", "deleted"],
             "explain": "Required stops an empty field. A default value saves you typing."},
            {"type": "code", "title": "Find the mistake: a wrong default",
             "html": "<p>Every new animal gets the species <strong>Dgo</strong>. The mistake is in the design of the table.</p><ul><li>In Design View, change the Default Value of <strong>Species</strong> to <strong>Dog</strong>.</li><li>Save the table and go to <strong>Datasheet View</strong>.</li><li>Record 4 has the wrong species already. Mend it too.</li></ul>",
             "base": rules(table("Animals", [*rf[:2], ["Species", "text", {"default": "Dgo"}], rf[3]], *R, [4, "Rolo", "Dgo", False], view="design"), tools=["new"]),
             "hint": "Click Species in the list, then look for Default Value below it. A new default does not change old records, so you must type Dog in the record of Rolo yourself.",
             "checks": [field("Species", "The Default Value of Species is Dog", "The Default Value of Species should be Dog.", is_={"default": "Dog"}), rec("Rolo", "Species", "Dog", "Rolo is a dog"),
                        chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(4))],
             "solution": ["Field Species: Default Value = Dog", "[Save Animals]", "[Go to Datasheet View]", "Record 4 (Rolo): Species = Dog"]},
            {"type": "code", "title": "Your turn: three settings",
             "html": "<p>Open Design View and change three fields:</p><ul><li><strong>AnimalName:</strong> Required <strong>Yes</strong></li><li><strong>Species:</strong> Default Value <strong>Dog</strong></li><li><strong>Adopted:</strong> Default Value <strong>No</strong></li></ul><p>Save the table. If Access asks to test the old records, click <strong>Yes</strong>.</p>"
                     "<p>Then go to Datasheet View and add a new animal: a dog called <strong>Juno</strong>.</p>",
             "base": rules(table("Animals", rf, *R), tools=["new"]),
             "hint": "Click a field in the list, then change its settings in the part below. After you save, click Datasheet View and New. The word Dog is there already, so you type only the name.",
             "checks": [field("AnimalName", "AnimalName is required", "AnimalName should have Required = Yes.", is_={"required": True}), field("Species", "The Default Value of Species is Dog", "The Default Value of Species should be Dog.", is_={"default": "Dog"}),
                        field("Adopted", "The Default Value of Adopted is No", "The Default Value of Adopted should be No.", is_={"default": "No"}), chk("records", "There is a dog called Juno", "Add one record for Juno, with the species Dog. Now there are {got}.", find={"AnimalName": "Juno", "Species": "Dog"}, is_=1), SAME],
             "solution": ["[Open Animals in Design View]", "Field AnimalName: Required = Yes", "Field Species: Default Value = Dog", "Field Adopted: Default Value = No", "[Save Animals]", "[Go to Datasheet View]", "New record: AnimalName = Juno"]},
        ]})

    # ---------- Lesson 3 ----------
    req = {"required": True}
    table_rules = ("<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Rule</th><th scope=\"col\">It lets in</th></tr></thead><tbody><tr><td>&gt;=0</td><td>0 or more</td></tr><tr><td>&lt;=30</td><td>30 or less</td></tr><tr><td>&gt;0</td><td>more than 0, so not 0</td></tr>"
                   "<tr><td>&lt;30</td><td>less than 30, so not 30</td></tr></tbody></table>")
    out.append({
        "id": "validation-rules", "title": "Validation Rules",
        "summary": "Write short rules that stop values that cannot be right, such as an age of 300.",
        "steps": [
            {"type": "learn", "title": "Test every value",
             "html": "<p>No animal is minus 4 years old. A <strong>validation rule</strong> stops a value like that.</p><!--term--><p>You write most rules with these signs:</p>" + table_rules
                     + "<p>Try it: Fee has the rule <strong>&gt;=0</strong> here. Type <strong>-5</strong> as the fee of Misty and press <kbd>Tab</kbd>. Then press <kbd>Esc</kbd> to go back to the old value.</p>",
             "terms": [term("Validation rule")], "image": img("validation-rule-tests-values"), "base": rules(table("Animals", af(Fee={"required": True, "rule": ">=0"}), *A)),
             "after": "<p>Access tests the value when you leave the field. It keeps you there until the value is right, or until you press <kbd>Esc</kbd>.</p>", "access": RULE},
            {"type": "quiz", "ask": "A shop never sells 0 of anything. Which rule lets in 1, 2 and more, but stops 0?", "options": [">0", ">=0", "<0", "<=0"], "answer": 0,
             "explain": "The sign > means more than. With >=0, the value 0 is all right too.", "pos": 2},
            {"type": "learn", "title": "From here to there",
             "html": "<p>Often a value must be in a range. Then use the word <strong>Between</strong>.</p><!--term--><p>For words, use quotation marks and <strong>Or</strong>: <strong>\"Dog\" Or \"Cat\"</strong> lets in only these two.</p>"
                     "<p>Try it:</p><ol><li>Click <strong>Age</strong> and type <strong>Between 0 And 30</strong> in Validation Rule.</li><li>Save. Access asks to test the old records. Click <strong>Yes</strong> and read what it finds.</li><li>Go to Datasheet View and mend that record. Any age from 0 to 30 is fine.</li></ol>",
             "terms": [term("Between")], "image": img("how-to-write-a-rule"), "base": rules(table("Animals", af(Age=req), A[0], [2, "Misty", "Cat", 222, 60], *A[2:], view="design")),
             "after": "<p>A rule stops new mistakes. The old ones stay in the table until somebody mends them, so always test the old records.</p>", "access": TEST,
             "cheat": [{"code": ">=0", "say": "0 or more"}, {"code": "<=30", "say": "30 or less"}, {"code": "Between 0 And 30", "say": "From 0 to 30, with 0 and 30"}, {"code": '"Dog" Or "Cat"', "say": "Only one of these words"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Age has the rule Between 0 And 30. You type 30 and press Tab. What happens?",
             "options": ["Access accepts 30", "Access stops you, because 30 is too much", "Access changes 30 to 29", "Access asks for a new rule"], "answer": 0, "explain": "Between includes both ends. 0 and 30 are fine, but 31 is not.", "pos": 1},
            {"type": "fill", "ask": "Complete the rules.", "code": ["0 or more: [[>=0]]", "10 or less: [[<=10]]", "From 1 to 5:", "[[Between]] 1 And 5"], "extra": [">10", "From"],
             "explain": "The sign = goes at the end: >= and <=. Between needs the word And."},
            {"type": "code", "title": "Find the mistake: a rule the wrong way round",
             "html": "<p>Nobody can type a fee for a new animal. The rule of <strong>Fee</strong> lets in only 0 or less.</p><ul><li>Change the rule, so that it lets in <strong>0 or more</strong>.</li><li>Save the table.</li></ul>" + TEST_YES,
             "base": rules(table("Animals", af(Fee={"required": True, "rule": "<=0"}), *A, view="design"), tools=[]),
             "hint": "Click Fee in the list and look at Validation Rule below. The sign < means less than. You need the sign for more than, with = after it.",
             "checks": [field("Fee", "The rule of Fee lets in 0 or more, and nothing less", "The rule of Fee should let in 0 or more.", is_={"rule": {"pass": [0, 0.5, 90, 500], "stop": [-1, -0.5]}}), SAME],
             "solution": ["Field Fee: Validation Rule = >=0", "[Save Animals]"]},
            {"type": "code", "title": "Your turn: a rule for Age and a rule for Fee",
             "html": "<p>Both fields are required already. Now add the rules:</p><ul><li><strong>Age:</strong> from 0 to 30, with 0 and 30</li><li><strong>Fee:</strong> 0 or more</li></ul><p>Save the table and click <strong>Yes</strong> to test the old records. One animal has an age that cannot be right. It should be <strong>7</strong>. Mend it in Datasheet View.</p>",
             "base": rules(table("Animals", af(Age=req, Fee=req), *A[:3], [4, "Rolo", "Dog", 77, 90]), tools=[]),
             "hint": "For Age, type Between 0 And 30. For Fee, type >=0. The test tells you which animal has the wrong age.",
             "checks": [field("Age", "The rule of Age lets in 0 to 30 only", "The rule of Age should let in 0 to 30 only.", is_={"rule": {"pass": [0, 1, 15, 30], "stop": [-1, 31, 300]}}), field("Fee", "The rule of Fee lets in 0 or more", "The rule of Fee should let in 0 or more.", is_={"rule": {"pass": [0, 25, 500], "stop": [-1]}}),
                        rec("Rolo", "Age", 7, "Rolo is 7 years old"), chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(4))],
             "solution": ["[Open Animals in Design View]", "Field Age: Validation Rule = Between 0 And 30", "Field Fee: Validation Rule = >=0", "[Save Animals]", "[Go to Datasheet View]", "Record 4 (Rolo): Age = 7"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "validation-text", "title": "Validation Text",
        "summary": "Write a short message that tells people how to mend a wrong value.",
        "steps": [
            {"type": "learn", "title": "Tell people what to do",
             "html": "<p>A rule stops you, but it does not explain much. You can add your own message. It is called <strong>validation text</strong>.</p><!--term--><p>Try it: in this table, Age has a rule and a message. Fee has only a rule.</p><ol><li>Type <strong>300</strong> as the age of Misty and press <kbd>Tab</kbd>. Read the message and press <kbd>Esc</kbd>.</li>"
                     "<li>Type <strong>-5</strong> as her fee and press <kbd>Tab</kbd>. Which message helps you more?</li></ol>",
             "terms": [term("Validation text")], "image": img("rule-and-message"), "base": rules(table("Animals", af(Age=AGE, Fee={"required": True, "rule": ">=0"}), *A)),
             "after": "<p>Access shows your message in a small box with the button OK. Then you go back to the field and type a better value.</p>", "access": TEXT},
            {"type": "quiz", "ask": "When does Access show the validation text of a field?", "options": ["When a value breaks the rule", "Each time you open the table", "When a value is right", "When you print the table"], "answer": 0,
             "explain": "The text belongs to the rule. You see it only when somebody types a value that the rule stops.", "pos": 0},
            {"type": "learn", "title": "Write a message that helps",
             "html": "<p>Think of a person who has never seen this table. What does that person need to know?</p><ul><li>Say what to type: <strong>Type an age from 0 to 30.</strong></li><li>Use the same numbers as in the rule.</li><li>Be short and friendly. Do not write only <em>Wrong!</em></li></ul>"
                     "<p>Try it: click <strong>Fee</strong> and type a message in <strong>Validation Text</strong>. Save, go to Datasheet View and type a fee of -5 to see it.</p>",
             "image": img("a-message-that-helps"), "base": rules(table("Animals", af(Age=AGE, Fee={"required": True, "rule": ">=0"}), *A, view="design")),
             "after": "<p>If you change a rule later, change its text too. A message with the wrong numbers is worse than no message.</p>",
             "cheat": [{"code": "Validation Text", "say": "Your own message when a value breaks the rule"}, {"code": "Type an age from 0 to 30.", "say": "A good message says what to type"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "The rule is Between 1 And 5. The validation text is: Type a number from 1 to 10. You type 8. What happens?",
             "options": ["Access stops you and shows the text", "Access accepts 8, because the text says 10", "Access changes the rule to 10", "Access changes 8 to 5"], "answer": 0, "explain": "Only the rule tests the value. The text is just a message, and here it is wrong, so people will not understand why 8 is stopped.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about rules and messages.", "code": ["The [[rule]] tests the", "value.", "The [[text]] tells people", "[[how]] to mend it."], "extra": ["who", "format"],
             "explain": "The rule does the work, and the text helps the person who types."},
            {"type": "code", "title": "Find the mistake: the text does not fit the rule",
             "html": "<p>People at the centre do not understand this message. The rule lets in ages up to 30, but the text says something different.</p><ul><li>Click <strong>Age</strong> and compare the rule with the text.</li><li>Correct the <strong>text</strong>. The rule is right.</li><li>Save the table.</li></ul>",
             "base": rules(table("Animals", af(Age={**AGE, "message": "Type an age from 0 to 20."}), *A, view="design"), tools=[]),
             "hint": "The rule is Between 0 And 30. Change the last number in the Validation Text.",
             "checks": [field("Age", "The text of Age says 30, like the rule", "The Validation Text of Age should say 30.", is_={"message": ["30"], "rule": {"pass": [0, 30], "stop": [-1, 31]}}), SAME],
             "solution": ["Field Age: Validation Text = Type an age from 0 to 30.", "[Save Animals]"]},
            {"type": "code", "title": "Your turn: two rules with their messages",
             "html": "<p>Give both fields a rule and a message:</p><ul><li><strong>Age:</strong> the rule is there already. Write a message that has the numbers <strong>0</strong> and <strong>30</strong> in it.</li><li><strong>Fee:</strong> make the rule <strong>0 or more</strong>. Write a message that has the number <strong>0</strong> in it.</li></ul><p>Save the table.</p>" + TEST_YES,
             "base": rules(table("Animals", af(Age={"required": True, "rule": "Between 0 And 30"}, Fee=req), *A), tools=[]),
             "hint": "Click Design View first. For Fee, the rule is >=0. A message can be: Type a fee of 0 or more.",
             "checks": [field("Age", "Age has a message with the numbers 0 and 30", "Age needs a Validation Text with 0 and 30 in it.", is_={"message": ["0 ", "30"]}), field("Fee", "The rule of Fee lets in 0 or more", "The rule of Fee should let in 0 or more.", is_={"rule": {"pass": [0, 25, 500], "stop": [-1]}}),
                        field("Fee", "Fee has a message with the number 0", "Fee needs a Validation Text with 0 in it.", is_={"message": ["0"]}), SAME],
             "solution": ["[Open Animals in Design View]", "Field Age: Validation Text = Type an age from 0 to 30.", "Field Fee: Validation Rule = >=0, Validation Text = Type a fee of 0 or more.", "[Save Animals]"]},
        ]})

    # ---------- Lesson 5 ----------
    lf = [r[:4] for r in A]
    F4 = AF[:4]
    out.append({
        "id": "drop-down-lists", "title": "Drop-down Lists",
        "summary": "Give people a list to choose from, so that they never spell a word in two ways.",
        "steps": [
            {"type": "learn", "title": "Choose, do not type",
             "html": "<p>Dog, dogs, Dgo, Doggy: people find many ways to type one word. A <strong>drop-down list</strong> gives everyone the same words.</p><!--term--><p>Try it: click the arrow beside a species and choose a different one. Then add a new animal and choose its species from the list.</p>",
             "terms": [term("Drop-down list")], "image": img("drop-down-list"), "base": rules(table("Animals", [*F4[:2], ["Species", "text", {"list": KINDS, "only": True}], F4[3]], *lf)),
             "after": "<p>A list is good for the species, the days of the week or the size of a T-shirt. It is not good for names, because there are too many.</p>", "access": LIST},
            {"type": "quiz", "ask": "Which field is best for a drop-down list?", "options": ["T-shirt size: S, M, L or XL", "The first name of a member", "A phone number", "The date of a birthday"], "answer": 0,
             "explain": "There are only four sizes, so a short list works well. The other facts can have thousands of different values.", "pos": 1},
            {"type": "learn", "title": "Make a list with the Lookup Wizard",
             "html": "<p>The <strong>Lookup Wizard</strong> asks you three things and makes the list.</p><!--term--><p>Try it:</p><ol><li>Open the <strong>Data Type</strong> list beside Species and choose <strong>Lookup Wizard</strong>.</li><li>Choose <strong>I will type in the values that I want</strong> and click Next.</li>"
                     "<li>Type <strong>Dog</strong>, <strong>Cat</strong>, <strong>Rabbit</strong> and <strong>Goat</strong>, each on its own line. Click Next.</li><li>Tick <strong>Limit to List</strong> and click Finish. Then save the table.</li></ol><!--term-->",
             "terms": [term("Lookup Wizard"), term("Limit to List")], "image": img("lookup-wizard-steps"), "base": rules(table("Animals", F4, *lf, view="design")),
             "after": "<p>If you do not tick Limit to List, people can still type other words. The list is then only a help.</p>", "access": WIZARD,
             "cheat": [{"code": "Lookup Wizard", "say": "Makes a drop-down list (in the list of data types)"}, {"code": "Limit to List", "say": "Only the values in the list are allowed"}, {"code": "Alt + Down arrow", "say": "Opens the list with the keyboard"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The list has Dog, Cat, Rabbit and Goat, and Limit to List is on. You type Hamster and press Tab. What happens?",
             "options": ["Access does not accept Hamster", "Access adds Hamster to the list", "Access saves Hamster in the record", "Access changes Hamster to Rabbit"], "answer": 0, "explain": "With Limit to List, only the values in the list are allowed. To add Hamster, change the list in Design View.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about lists.", "code": ["The [[Lookup Wizard]] makes", "a drop-down list.", "[[Limit to List]] stops", "other values.", "A list is best for a [[few]]", "answers."], "extra": ["Field Size", "thousand"],
             "explain": "A short list is quick to use, and everyone spells the words the same way."},
            {"type": "code", "title": "Find the mistake: a list that lets everything in",
             "html": "<p>Species has a drop-down list, but somebody could still type <strong>Dgo</strong>.</p><ul><li>In Design View, click <strong>Species</strong> and set <strong>Limit To List</strong> to <strong>Yes</strong>.</li><li>Save the table and go to <strong>Datasheet View</strong>.</li><li>Find the record with the wrong species and choose <strong>Dog</strong> from the list.</li></ul>",
             "base": rules(table("Animals", [*F4[:2], ["Species", "text", {"list": KINDS}], F4[3]], *lf[:3], [4, "Rolo", "Dgo", 7], view="design"), tools=[]),
             "hint": "Limit To List is the last setting in the part under the fields. The wrong species is in the record of Rolo.",
             "checks": [field("Species", "Limit To List is Yes for Species", "The list of Species should have Limit To List = Yes.", is_={"list": KINDS, "only": True}), rec("Rolo", "Species", "Dog", "Rolo is a dog"), chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(4))],
             "solution": ["Field Species: Limit to List = Yes", "[Save Animals]", "[Go to Datasheet View]", "Record 4 (Rolo): Species = Dog"]},
            {"type": "code", "title": "Your turn: a list of homes",
             "html": "<p>Each animal lives in one of three places. Make a drop-down list for the field <strong>Home</strong>:</p><ul><li>Use the Lookup Wizard.</li><li>The values are <strong>Kennel</strong>, <strong>Cat room</strong> and <strong>Garden</strong>.</li><li>Tick <strong>Limit to List</strong>.</li><li>Save the table.</li></ul><p>Then go to Datasheet View. Choose <strong>Kennel</strong> for Rolo.</p>",
             "base": rules(table("Animals", [*AF[:3], ["Home", "text"]], [1, "Biscuit", "Dog", "Kennel"], [2, "Misty", "Cat", "Cat room"], [3, "Pepper", "Rabbit", "Garden"], [4, "Rolo", "Dog", None]), tools=[]),
             "hint": "In Design View, open the Data Type list beside Home. Lookup Wizard is the last one. Type each value on its own line.",
             "checks": [field("Home", "Home has a list with the three places, limited to the list", "Home needs a list with Kennel, Cat room and Garden, and Limit to List.", is_={"list": ["Kennel", "Cat room", "Garden"], "only": True}), rec("Rolo", "Home", "Kennel", "Rolo lives in the Kennel"), chk("unchanged", "The other records are the same as before", OTHERS, except_=ids(4))],
             "solution": ["[Open Animals in Design View]", "Field Home: List = Kennel; Cat room; Garden, Limit to List = Yes", "[Save Animals]", "[Go to Datasheet View]", "Record 4 (Rolo): Home = Kennel"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "import-a-csv-file", "title": "Import a List from Excel or a CSV File",
        "summary": "Bring a whole list into your database at once, and check it before and after.",
        "steps": [
            {"type": "learn", "title": "Do not type it again",
             "html": "<p>Another rescue centre sends you a list of 80 animals. You do not want to type them all. If the list is a <strong>CSV file</strong>, Access can read it.</p><!--term--><p>CSV means <em>comma-separated values</em>. Excel can save a sheet as a CSV file, and many other programs can too.</p><p>To bring the data in, you <strong>import</strong> it.</p><!--term-->",
             "terms": [term("CSV file"), term("Import")], "image": img("csv-file-to-table"),
             "after": "<p>Importing makes a copy. If somebody changes the CSV file later, your table does not change.</p>", "access": EXCEL},
            {"type": "quiz", "ask": "Here is one line of a CSV file: Poppy,Goat,2. How many fields does it have?", "options": ["3", "1", "2", "4"], "answer": 0, "explain": "The commas split the line into three values: Poppy, Goat and 2.", "pos": 0},
            {"type": "learn", "title": "Add the list to your table",
             "html": "<p>You can import a file as a new table, or <strong>append</strong> it to a table that is there.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Text File</strong>.</li><li>Choose <strong>Append a copy of the records to the table</strong> and click OK.</li><li>Tick <strong>First Row Contains Field Names</strong>. Look at the preview, then click Finish.</li><li>Read the message at the end.</li></ol>",
             "terms": [term("Append")], "image": img("field-names-must-match"), "base": base(table("Animals", CF, *C4), **{"import": [BAD_CSV]}),
             "after": "<p>One animal is missing: its age in the file is 45, and that breaks the rule of the table. Rules also work for an import.</p><p>The file has no column for AnimalID. That is fine, because Access gives the numbers itself.</p>", "access": IMPORT,
             "cheat": [{"code": "Text File", "say": "Imports a CSV file (External Data > New Data Source > From File)"}, {"code": "First Row Contains Field Names", "say": "Tick this when line 1 of the file has the names"}, {"code": "Append", "say": "Adds the records to a table that is there"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Your table has the field Species. In the CSV file, the same column is called Kind. You append the file. What does Access do?",
             "options": ["It tells you that there is no field called Kind", "It puts the data in Species by itself", "It changes the name of your field to Kind", "It sorts the table by Kind"], "answer": 0, "explain": "The names in the file must match the names in the table. Change Kind to Species in the file, and try again.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about importing.", "code": ["A [[CSV]] file has commas", "between the values.", "To [[append]] is to add", "records to a table.", "The field [[names]] must", "match."], "extra": ["delete", "colours"],
             "explain": "Check the names before you import. Then check the new records."},
            {"type": "code", "title": "Find the mistake: names in a record",
             "html": "<p>Somebody imported the file without the tick at First Row Contains Field Names. Then Poppy was typed a second time.</p><ul><li>Delete the record that holds the <strong>names of the fields</strong>.</li><li>Delete the <strong>second</strong> record of Poppy, the last one in the table.</li></ul>",
             "base": base(table("Animals", AF[:4], *C4, [5, "AnimalName", "Species", None], [6, "Poppy", "Goat", 2], [7, "Fern", "Cat", 1], [8, "Poppy", "Goat", 2]), tools=["delete"]),
             "hint": "Record 5 has the word AnimalName where a name should be. Click the box at the start of a row, then click Delete.",
             "checks": [chk("records", "No record holds the names of the fields", "The record with the word AnimalName is still there.", find={"AnimalName": "AnimalName"}, is_=0), chk("records", "Poppy is in the table once", "Poppy should be there once. Now: {got}.", find={"AnimalName": "Poppy"}, is_=1),
                        chk("records", "There are 6 records", "The table should have 6 records. It has {got}.", is_=6), chk("unchanged", "The other records are still there", OTHERS, except_=ids(5, 6, 8))],
             "solution": ["Delete record 8", "Delete record 5"]},
            {"type": "code", "title": "Your turn: import three animals",
             "html": "<p>The file <strong>new-animals.csv</strong> has three new animals.</p><ul><li>Click <strong>Text File</strong> and append the file to the table <strong>Animals</strong>.</li><li>The first row of the file has the field names.</li><li>Check the new records. The vet says that <strong>Fern</strong> is <strong>2</strong> years old, not 1. Correct her age.</li></ul>",
             "base": base(table("Animals", CF, *C4), tools=[], **{"import": [NEW_CSV]}),
             "hint": "Choose Append a copy of the records to the table. On the next page, tick First Row Contains Field Names. Fern is in the last record.",
             "checks": [chk("records", "The table has 7 records", "The table should have 7 records: 4 old ones and 3 new ones. It has {got}.", is_=7), chk("record", "Poppy and her facts are there", "The record of Poppy is not right: {got}.", find={"AnimalName": "Poppy"}, is_={"Species": "Goat", "Age": 2}),
                        chk("record", "Juno and his facts are there", "The record of Juno is not right: {got}.", find={"AnimalName": "Juno"}, is_={"Species": "Dog", "Age": 3}), rec("Fern", "Age", 2, "Fern is 2 years old"), SAME],
             "solution": ["[Import new-animals.csv into Animals]", "Record 7 (Fern): Age = 2"]},
        ]})

    # ---------- Lesson 7 ----------
    plan = ("<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Field</th><th scope=\"col\">Settings</th></tr></thead><tbody><tr><td>FirstName</td><td>Required: Yes</td></tr><tr><td>Club</td><td>Drop-down list: Art, Chess, Coding, Drama. Limit to List</td></tr>"
            "<tr><td>Age</td><td>Required: Yes. Rule: from 11 to 16. A message with the numbers 11 and 16 in it</td></tr><tr><td>Paid</td><td>Default Value: No</td></tr></tbody></table>")
    out.append({
        "id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
        "summary": "Check what you know, then protect the sign-up table of an after-school club, here and in Access.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished six more lessons. Now you can:</p><ul><li>say why wrong data is a problem</li><li>make a field required and give it a default value</li><li>write a validation rule</li><li>write a message that helps</li><li>make a drop-down list</li><li>import a CSV file</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Valid data is always true.", "options": ["True", "False"], "answer": 1, "explain": "False. Valid data follows the rules, but it can still be wrong. An age of 14 is valid, even when the animal is 4."},
            {"type": "quiz", "ask": "Which rule lets in the numbers 1 to 5, and nothing else, in a field for whole numbers?", "options": ["Between 1 And 5", ">=1", "<=5", ">1 And <5"], "answer": 0, "explain": "Between includes both ends. The rule >1 And <5 stops 1 and 5.", "pos": 2},
            {"type": "quiz", "ask": "What does a default value do?", "options": ["It fills in a field of each new record", "It stops an empty field", "It changes all the old records", "It shows a message"], "answer": 0, "explain": "The value is there when you start a new record, and you can change it. Old records stay as they are.", "pos": 0},
            {"type": "quiz", "ask": "Which validation text helps most?", "options": ["Type a number from 1 to 5.", "Wrong!", "Error in field 3", "Please try to do this again"], "answer": 0, "explain": "It says exactly what to type.", "pos": 3},
            {"type": "quiz", "ask": "With Limit to List, you can type only values that are in the list.", "options": ["True", "False"], "answer": 0, "explain": "True. Any other value is stopped."},
            {"type": "quiz", "ask": "You import a file. What should you do right after that?", "options": ["Check the new records", "Delete the old records", "Rename all the fields", "Turn off the rules"], "answer": 0, "explain": "Look at how many records came in, and compare a few with the file.", "pos": 1},
            {"type": "quiz", "ask": "Which field should be required in a table of club members?", "options": ["FirstName", "FaxNumber", "SecondPhone", "Notes"], "answer": 0, "explain": "The club always knows the first name of a member. The others are often empty.", "pos": 2},
            {"type": "fill", "ask": "Complete the sentences about good data.", "code": ["A [[rule]] tests a value.", "A [[list]] gives choices.", "A [[required]] field is never", "empty."], "extra": ["report", "deleted"], "explain": "Each setting stops a different kind of mistake."},
            {"type": "code", "project": True, "title": "Project: After-school club sign-up",
             "html": "<p>A school has four clubs after lessons. The table <strong>Members</strong> has no rules yet, so mistakes get in. Protect it with these settings:</p>" + plan
                     + "<ol><li>In <strong>Design View</strong>, change the four fields and save the table. Click <strong>Yes</strong> to test the old records.</li><li>One age cannot be right. <strong>Omar</strong> is <strong>16</strong>. Mend his record in <strong>Datasheet View</strong>.</li><li>Click <strong>Text File</strong> and append <strong>new-members.csv</strong> to Members. The first row has the field names.</li></ol>"
                     "<p>The file has no dates, so JoinDate stays empty for the new members. That is fine for now.</p>",
             "base": {"file": "after-school-clubs", "tables": [MEMBERS], "design": True, "rules": True, "tools": [], "import": [MEMBERS_CSV]},
             "hint": "For Age, type Between 11 And 16. For Club, choose Lookup Wizard in the Data Type list. Save before you go to Datasheet View. If a check is red, go back to Design View, change it and save again.",
             "checks": [field("FirstName", "FirstName is required", "FirstName should have Required = Yes.", is_={"required": True}), field("Club", "Club has the list with four clubs, limited to the list", "Club needs a list with Art, Chess, Coding and Drama, and Limit to List.", is_={"list": CLUBS, "only": True}),
                        field("Age", "Age is required, and its rule lets in 11 to 16 only", "Age should have Required = Yes and a rule that lets in 11 to 16 only.", is_={"required": True, "rule": {"pass": [11, 13, 16], "stop": [10, 17, 61]}}), field("Age", "Age has a message with the numbers 11 and 16", "Age needs a Validation Text with 11 and 16 in it.", is_={"message": ["11", "16"]}),
                        field("Paid", "The Default Value of Paid is No", "The Default Value of Paid should be No.", is_={"default": "No"}), rec("Omar", "Age", 16, "Omar is 16", {"FirstName": "Omar"}),
                        chk("records", "There are 7 members", "The table should have 7 records: 3 old ones and 4 new ones. It has {got}.", is_=7), chk("record", "Tara is in the Chess club", "The record of Tara is not right: {got}.", find={"FirstName": "Tara"}, is_={"Club": "Chess", "Age": 12}),
                        chk("unchanged", "The other old records are the same as before", OTHERS, except_=[{"FirstName": "Omar"}])],
             "solution": ["[Open Members in Design View]", "Field FirstName: Required = Yes", "Field Club: List = Art; Chess; Coding; Drama, Limit to List = Yes", "Field Age: Validation Rule = Between 11 And 16, Validation Text = Type an age from 11 to 16., Required = Yes", "Field Paid: Default Value = No", "[Save Members]",
                          "[Go to Datasheet View]", "Record 2 (Omar): Age = 16", "[Import new-members.csv into Members]"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now protect the same table in the real program. You need two files: the practice file and the text file <strong>new-members.csv</strong>. Save both in the same folder. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-clubs</strong>.</p>"
                     "<p><strong>Part 1: the settings</strong></p><ol><li>Right-click <strong>Members</strong> in the Navigation Pane and choose <strong>Design View</strong>.</li><li>Give FirstName, Club, Age and Paid the same settings as in the project.</li><li>Save the table. If Access asks to test the data, click <strong>Yes</strong>. It finds the age of Omar. Keep the new rule.</li>"
                     "<li>Go to Datasheet View and change the age of Omar to <strong>16</strong>.</li><li>Type an age of <strong>99</strong> somewhere. Read your message, click OK and press <kbd>Esc</kbd>.</li></ol>"
                     "<p><strong>Part 2: the import</strong></p><ol><li>Close the table Members.</li><li>Choose <strong>External Data</strong> &gt; <strong>New Data Source</strong> &gt; <strong>From File</strong> &gt; <strong>Text File</strong>.</li><li>Click <strong>Browse</strong> and find new-members.csv. Choose <strong>Append a copy of the records to the table</strong> and the table <strong>Members</strong>. Click OK.</li>"
                     "<li>Choose <strong>Delimited</strong> and click Next. Choose <strong>Comma</strong>, tick <strong>First Row Contains Field Names</strong> and click Next.</li><li>Click <strong>Finish</strong>, then <strong>Close</strong>.</li><li>Open Members and check the four new records.</li></ol><p>Then open the model answer to compare.</p>"},
        ]})
    return out


CLUBS = ["Art", "Chess", "Coding", "Drama"]
MF = [["MemberID", "auto"], ["FirstName", "text"], ["Club", "text"], ["Age", "number"], ["JoinDate", "date"], ["Paid", "yesno"]]
M = [[1, "Lena", "Art", 12, "2026-09-07", True], [2, "Omar", "Coding", 61, "2026-09-07", False], [3, "Priya", "Drama", 14, "2026-09-08", True]]
MEMBERS = table("Members", MF, *M)
MEMBERS_CSV = {"name": "new-members.csv", "text": "FirstName,Club,Age\nTara,Chess,12\nBen,Coding,11\nSofia,Art,15\nKofi,Drama,13\n"}
MEMBERS_DONE = table("Members", [MF[0], ["FirstName", "text", {"required": True}], ["Club", "text", {"list": CLUBS, "only": True}], ["Age", "number", {"required": True, "rule": "Between 11 And 16", "message": "Type an age from 11 to 16."}], MF[4], ["Paid", "yesno", {"default": "No"}]],
                     M[0], [2, "Omar", "Coding", 16, "2026-09-07", False], M[2], [4, "Tara", "Chess", 12, None, False], [5, "Ben", "Coding", 11, None, False], [6, "Sofia", "Art", 15, None, False], [7, "Kofi", "Drama", 13, None, False])

if __name__ == "__main__":
    data = lessons()
    (PC / "section-3.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-3.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
