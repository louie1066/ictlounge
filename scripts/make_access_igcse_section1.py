"""Builds content/access-igcse/section-1.json and its practice files (Access Intermediate, Section 1 Import and Set Up Tables).
Run: python3 scripts/make_access_igcse_section1.py   (from anywhere). Plan and approved cards: the project doc access-igcse-course-plan.md."""
import csv
import io
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PC = ROOT / "content" / "access-igcse"
FILES = ROOT / "files" / "access-igcse"


def text(header, rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([header] + rows)
    return out.getvalue().rstrip("\n")


# ---------- the data of Harbour Lane Instrument Hire ----------
HEAD = ["InstrumentID", "InstrumentName", "Family", "Weight_kg", "Daily_Price", "Bought", "Available"]
ROWS = [["HL101", "Violin", "Strings", "0.5", "4.50", "14/03/2024", "Yes"], ["HL102", "Cello", "Strings", "3.2", "9.00", "02/11/2023", "No"],
        ["HL103", "Flute", "Woodwind", "0.4", "5.25", "25/06/2025", "Yes"], ["HL104", "Clarinet", "Woodwind", "0.8", "5.00", "18/01/2024", "Yes"],
        ["HL105", "Trumpet", "Brass", "1.3", "6.00", "30/08/2022", "No"], ["HL106", "Trombone", "Brass", "2.1", "6.50", "07/05/2025", "Yes"],
        ["HL107", "Snare drum", "Percussion", "4.6", "7.75", "21/09/2023", "Yes"], ["HL108", "Keyboard", "Keyboards", "5.4", "8.50", "12/12/2025", "No"]]
CSV = text(HEAD, ROWS)
NAMES = HEAD
BAD = [list(r) for r in ROWS]
BAD[2][3] = "light"
BAD[5][3] = "about 2"
BAD_CSV = text(HEAD, BAD)

# The exam task: Giant Vegetable Show
random.seed(7)
GROWERS = ["Asha Bell", "Tom Reyes", "Mei Lin", "Omar Said", "Ruth Cole", "Jan Novak", "Lena Ortiz", "Sam Hart", "Priya Nair", "Carl Ambrose"]
VEG = [("Pumpkin", 20, 90, 0), ("Marrow", 5, 30, 0), ("Onion", 1, 4, 12), ("Carrot", 1, 3, 8), ("Cabbage", 4, 18, 30)]
VHEAD = ["EntryID", "Grower", "Vegetable", "Leaves", "Weight_kg", "Entry_Fee", "Entry_Date", "Judged"]
VROWS = []
for i in range(30):
    veg, lo, hi, leaves = VEG[i % 5]
    VROWS.append([f"GV{201 + i}", GROWERS[(i * 3) % 10], veg, str(random.randint(leaves // 2, leaves) if leaves else random.randint(2, 9)),
                  f"{random.uniform(lo, hi):.2f}", f"{[2.5, 3, 4.5][i % 3]:.2f}", f"{3 + (i * 7) % 26:02d}/09/2027", "Yes" if i % 4 else "No"])
VCSV = text(VHEAD, VROWS)


def base(*files, **kw):
    return {"file": "harbour-lane", "tables": [], "create": True, "design": True, "importMore": True,
            "import": [{"name": n, "text": t} for n, t in files], **kw}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}


def made(table, count):
    return [chk("records", f"The table {table} has all {count} records", f"I looked for {count} records in a table called {table}. Found: {{got}}.", table=table, is_=count)]


def field(table, name, kind, label, size=None):
    return chk("field", label, f"{name} is not set yet. Now: {{got}}. Click Reset database and import the file again, or change it in Design View and save.",
               table=table, name=name, is_={"type": kind, **({"size": size} if size else {})})


def key(table, name):
    return chk("primary_key", f"{name} is the primary key", "The primary key is wrong. Now it is: {got}.", table=table, name=name)


def count(table, n):
    return chk("fields", f"There are {n} fields, with no extra ID field", f"The table should have {n} fields. It has {{got}}.", table=table, is_=n)


T = {
    "Source file": "A file you are given to use in a task.",
    "Evidence Document": "A document where you put screenshots that prove what you did.",
    "Table structure": "The field names, data types and primary key of a table.",
    "CSV file": "A plain text file that holds a table, with commas between the values.",
    "Delimiter": "The sign between the values in a text file, such as a comma.",
    "Field Options": "The part of the import wizard where you set the name and data type of each field.",
    "Integer": "A whole number, such as 12.",
    "Decimal": "A number with a part after the point, such as 4.5.",
    "Boolean": "Data with only two values, such as Yes and No. In Access, the data type is Yes/No.",
    "Choose my own primary key": "The choice in the import wizard that makes one of your own fields the primary key.",
    "Date order": "The order of day, month and year in a date. DMY means day, month, year.",
    "Import errors table": "A table Access makes when it cannot import some of the values. It shows the field and the row of each problem.",
}
REM = [
    "Read the whole task first. Do the steps in order, and save your evidence after each one.",
    "Each field has one data type. The primary key is different in every record.",
    "Choose External Data > New Data Source > From File > Text File. Tick First Row Contains Field Names.",
    "Click each column and check its name and data type. Type field names exactly as the task shows them.",
    "Choose your own primary key, and pick the field that the task names. Do not let Access add an ID field.",
    "Look at the dates in the file first. If the day comes first, set the date order to DMY.",
    "Count the records and look for empty fields. Then check the data types in Design View.",
]


def learn(title, html, words=(), **kw):
    step = {"type": "learn", "title": title, "html": html}
    if words:
        step["terms"] = [{"word": w, "say": T[w]} for w in words]
        step["cheat"] = [{"code": w, "say": T[w].rstrip(".")} for w in words]
    step.update(kw)
    return step


def quiz(ask, options, explain, pos, **kw):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": pos, **kw}


def code(title, html, b, hint, checks, solution):
    return {"type": "code", "title": title, "html": html, "base": b, "hint": hint, "checks": checks, "solution": solution}


IMPORT = {"path": "External Data > New Data Source > From File > Text File", "note": "Choose the file, keep <strong>Import the source data into a new table</strong> and click <strong>OK</strong>."}
FULL = "Family: Short Text; Weight_kg: Double; Daily_Price: Currency; Bought: Date With Time; Available: Yes/No"
TYPES_OF = [("InstrumentName", "text", None), ("Weight_kg", "number", "Double"), ("Daily_Price", "money", None), ("Bought", "date", None), ("Available", "yesno", None)]
LABEL = {"text": "Short Text", "number": "a Double number", "money": "Currency", "date": "Date/Time", "yesno": "Yes/No"}


def types(table):
    return [field(table, n, t, f"{n} is {LABEL[t]}", s) for n, t, s in TYPES_OF]


def lessons():
    out = []
    out.append({"id": "the-database-task", "title": "The Database Task in Paper 2",
        "summary": "See what the database task asks you to do, and what to save as evidence.",
        "steps": [
            learn("One task, four jobs", "<p>In Paper 2 of IGCSE ICT (0417), the database task is a chain of jobs. You <strong>import</strong> data, <strong>link</strong> tables, <strong>search</strong> the data and make a <strong>report</strong>.</p><!--term-->"
                  "<p>You also show what you did. The examiner cannot see your screen, so you paste screenshots into one document.</p><!--term-->", ("Source file", "Evidence Document"),
                  after="<p>A mistake near the start can spoil the later jobs. A date that is read as text cannot be sorted by date.</p>", remember=[REM[0]]),
            quiz("Why do you save screenshots in the Evidence Document?", ["To prove what you did on screen", "To make the database run faster", "To save the source files again", "To choose the primary key"],
                 "The examiner marks what you show. A screenshot proves a data type or a formula.", 2),
            {"type": "fill", "ask": "Complete the sentences.", "code": ["A file you are given is a", "[[source]] file. You paste", "screenshots in the", "[[Evidence]] Document."], "extra": ["backup", "Report"],
             "explain": "You read the source files, and the Evidence Document shows your work."},
        ]})
    out.append({"id": "tables-fields-and-keys", "title": "Quick Recap: Tables, Fields and Keys",
        "summary": "Check that you remember tables, records, fields, data types and the primary key.",
        "steps": [
            learn("The structure of a table", "<p>A <strong>table</strong> holds records (rows) and fields (columns). Each field has one <strong>data type</strong>, such as Short Text, Number or Date/Time.</p><!--term-->"
                  "<p>The <strong>primary key</strong> is a field whose value is different in every record, such as InstrumentID. No two instruments share one.</p>"
                  "<p>All through this course you will help <strong>Harbour Lane Instrument Hire</strong>, a shop that lends musical instruments.</p>", ("Table structure",), remember=[REM[1]]),
            quiz("Which field would make the best primary key for a table of instruments?", ["InstrumentID", "Family", "Daily_Price", "Available"],
                 "Two instruments can have the same family or price. Each has its own InstrumentID.", 1),
            quiz("A field holds prices such as 4.50. Which data type fits best?", ["Currency", "Short Text", "Date/Time", "Yes/No"],
                 "Currency is made for money, so sums stay exact.", 3),
        ]})
    out.append({"id": "import-a-csv-file", "title": "Import a CSV File as a New Table",
        "summary": "Bring a CSV file into Access as a new table with the Import Text Wizard.",
        "steps": [
            learn("Text files with commas", "<p>Exam data usually comes as a text file. In a CSV file, each line is one record and commas separate the values.</p><!--term--><p>The first line often holds the field names.</p><!--term-->"
                  "<p>This is the start of the file <strong>instruments.csv</strong>:</p><p><code>InstrumentID,InstrumentName,Family</code><br><code>HL101,Violin,Strings</code></p>", ("CSV file", "Delimiter"),
                  access=IMPORT, remember=[REM[2]]),
            quiz("In a CSV file, what usually separates one value from the next?", ["A comma", "A full stop", "A new page", "A capital letter"], "CSV means comma-separated values.", 0),
            code("Import the instruments", "<ul><li>Click <strong>Text File</strong> and choose <strong>instruments.csv</strong>.</li><li>Tick <strong>First Row Contains Field Names</strong>.</li><li>Keep the suggested types for now, click <strong>Next</strong> and then <strong>Next</strong> again if asked.</li><li>Keep the table name <strong>instruments</strong> and finish.</li></ul>",
                 base(("instruments.csv", CSV)), "Tick First Row Contains Field Names on the first page of the wizard, or the names become a record.",
                 made("instruments", 8) + [chk("fields_exact", "The field names come from the first row", "Some field names are missing: {got}. Tick First Row Contains Field Names.", table="instruments", is_=["InstrumentID", "InstrumentName"])],
                 ["[Import instruments.csv as instruments; DMY]"]),
        ]})
    out.append({"id": "names-and-data-types", "title": "Set Field Names and Data Types While You Import",
        "summary": "Name each field and choose its data type in Field Options.",
        "steps": [
            learn("Check every column", "<p>Access guesses the data types. It can guess wrong, so check each column.</p><!--term--><p>The exam uses its own words for the types:</p><!--term--><!--term--><!--term-->", ("Field Options", "Integer", "Decimal", "Boolean"),
                  after="<div class=\"acc-staticbox\"><table class=\"acc-static\"><thead><tr><th scope=\"col\">The task says</th><th scope=\"col\">Choose in the wizard</th></tr></thead><tbody><tr><td>Text</td><td>Short Text</td></tr><tr><td>Integer</td><td>Long Integer</td></tr><tr><td>Decimal</td><td>Double</td></tr><tr><td>Currency</td><td>Currency</td></tr><tr><td>Date</td><td>Date With Time</td></tr><tr><td>Boolean</td><td>Yes/No</td></tr></tbody></table></div>",
                  remember=[REM[3]]),
            quiz("The task says the field Seats is Integer. Which type do you choose?", ["Long Integer", "Double", "Short Text", "Currency"], "Integer means a whole number.", 2),
            quiz("Which of these values needs the Double type?", ["6.75", "12", "Yes", "Violin"], "Double holds numbers with a part after the point.", 0),
            code("Set the types", "<p>Import <strong>instruments.csv</strong> as a table called <strong>Instruments</strong>. On the Field Options page set:</p><ul><li>Weight_kg: <strong>Double</strong></li><li>Daily_Price: <strong>Currency</strong></li><li>Bought: <strong>Date With Time</strong>, with Date Order <strong>DMY</strong></li><li>Available: <strong>Yes/No</strong></li></ul>",
                 base(("instruments.csv", CSV)), "Pick each column in the Column list, then its Data Type. Advanced: Date Order is at the bottom.",
                 made("Instruments", 8) + types("Instruments"), [f"[Import instruments.csv as Instruments; DMY; {FULL}]"]),
        ]})
    out.append({"id": "your-own-primary-key", "title": "Choose the Primary Key Yourself",
        "summary": "Make your own field the primary key and avoid an extra ID field.",
        "steps": [
            learn("No extra ID field", "<p>The wizard offers <strong>Let Access add primary key</strong>. That makes a new field called ID. In the exam, the file already has a key, so an extra field loses marks.</p><!--term-->", ("Choose my own primary key",), remember=[REM[4]]),
            quiz("The file already has a field called MemberID with a different value in every record. What should you do?",
                 ["Choose MemberID as your own primary key", "Let Access add an ID field as the key", "Import the table with no key at all", "Delete MemberID before importing"],
                 "The task names a key that is in the data already. Choose it.", 1),
            code("Choose the key", "<p>Import <strong>instruments.csv</strong> as <strong>Instruments</strong>. Keep your types from before, and make <strong>InstrumentID</strong> the primary key.</p>",
                 base(("instruments.csv", CSV)), "On the last page choose Choose my own primary key, then pick InstrumentID.",
                 made("Instruments", 8) + [key("Instruments", "InstrumentID"), count("Instruments", 7)] + types("Instruments"),
                 [f"[Import instruments.csv as Instruments; DMY; {FULL}; Key = InstrumentID]"]),
        ]})
    out.append({"id": "dates-in-the-right-order", "title": "Dates: Day, Month, Year in the Right Order",
        "summary": "Tell Access whether the day or the month comes first.",
        "steps": [
            learn("Which number is the day?", "<p>The date 02/11/2023 is 2 November in the UK, but 11 February in the USA. Access must be told which one your file means.</p><!--term--><p>Look for a number above 12. In 25/06/2025, the 25 can only be a day, so the day is first.</p>", ("Date order",),
                  access={"path": "Import Text Wizard > Advanced > Date Order", "note": "Change <strong>MDY</strong> to <strong>DMY</strong> when the day is first."}, remember=[REM[5]]),
            quiz("A file holds the date 30/08/2022. Which date order do you need?", ["DMY", "MDY", "YMD", "MYD"], "30 cannot be a month, so the day is first.", 3),
            code("Read the dates", "<p>Import <strong>instruments.csv</strong> as <strong>Instruments</strong> with <strong>InstrumentID</strong> as the key. Set the Bought field to <strong>Date With Time</strong> and the date order to <strong>DMY</strong>. Every record must have its date.</p>",
                 base(("instruments.csv", CSV)), "If some dates are empty, the date order is wrong. Click Reset database and try again.",
                 made("Instruments", 8) + [field("Instruments", "Bought", "date", "Bought is Date/Time"),
                     chk("complete", "Every record has its date", "{got}. Check the date order.", table="Instruments", fields=["Bought"]),
                     chk("record", "The date of the Cello is 2 November 2023", "The Cello should have the date 2-Nov-2023. Now it is: {got}.", table="Instruments", find={"InstrumentID": "HL102"}, is_={"Bought": "2023-11-02"})],
                 [f"[Import instruments.csv as Instruments; DMY; Bought: Date With Time; Key = InstrumentID]"]),
        ]})
    out.append({"id": "check-the-import", "title": "Check the Import",
        "summary": "Count the records, look for gaps and read the import errors table.",
        "steps": [
            learn("Do not trust it until you check", "<p>An import can finish and still be wrong. If a value does not fit its type, Access leaves the field empty.</p><!--term-->", ("Import errors table",),
                  after="<p>Open the errors table from the Navigation Pane. It tells you the field and the row. Fix the value, or fix the data type, and check again.</p>", remember=[REM[6]]),
            quiz("After an import, you see a new table with a name ending in _ImportErrors. What does it mean?", ["Some values could not be imported", "The whole import failed", "The table now has two keys", "Access has made a backup"],
                 "The other values are imported. The table lists the ones with a problem.", 0),
            code("Find the problem and fix it", "<p>This file has two bad weights. Import <strong>instruments-new.csv</strong> as <strong>NewStock</strong>, with Weight_kg as <strong>Double</strong> and InstrumentID as the key. Then open the errors table, find the two empty weights, and type them in: <strong>0.4</strong> for HL103 and <strong>2.1</strong> for HL106.</p>",
                 base(("instruments-new.csv", BAD_CSV)), "The errors table shows row 3 and row 6. Open NewStock and type the weights in those records.",
                 made("NewStock", 8) + [chk("complete", "No weight is empty", "{got}.", table="NewStock", fields=["Weight_kg"]),
                     chk("record", "HL103 weighs 0.4 kg", "HL103 should weigh 0.4. Now it is: {got}.", table="NewStock", find={"InstrumentID": "HL103"}, is_={"Weight_kg": 0.4}),
                     chk("record", "HL106 weighs 2.1 kg", "HL106 should weigh 2.1. Now it is: {got}.", table="NewStock", find={"InstrumentID": "HL106"}, is_={"Weight_kg": 2.1})],
                 ["[Import instruments-new.csv as NewStock; DMY; Weight_kg: Double; Key = InstrumentID]", "[Open NewStock]", "Record 3: Weight_kg = 0.4", "Record 6: Weight_kg = 2.1"]),
        ]})
    out.append({"id": "giant-vegetable-show", "title": "Quiz and Exam Task: Giant Vegetable Show",
        "summary": "Answer the section quiz, then import and set up a table as the exam asks.",
        "steps": [
            quiz("A task asks for field names exactly as shown. Which name matches Entry_Fee?", ["Entry_Fee", "entry_fee", "Entry Fee", "EntryFee"], "Capitals and the underscore both count.", 1),
            quiz("Which setting decides whether 04/09/2027 is in September or April?", ["The date order", "The delimiter", "The primary key", "The table name"], "With DMY it is 4 September.", 3),
            quiz("A field holds only Yes or No. Which data type does the exam call it?", ["Boolean", "Integer", "Decimal", "Currency"], "In Access it is called Yes/No.", 2),
            learn("Exam tip", "<p><strong>Exam tip:</strong> take a screenshot of Design View after the import. It shows the field names, the data types and the key in one picture.</p>"
                  "<p>Read the task for the exact table name too. Marks are lost for a different name.</p>"
                  "<p>For more exam practice, see <a href=\"../data-manipulation/index.html\">Unit 18 Data Manipulation</a>.</p>"),
            code("Exam task: Giant Vegetable Show", "<p>A village show records its giant vegetables. Using <strong>entries.csv</strong>:</p><ol><li>Import it as a new table called <strong>Entries</strong>.</li><li>Use these exact field names: EntryID, Grower, Vegetable, Leaves, Weight_kg, Entry_Fee, Entry_Date, Judged.</li><li>Leaves is Integer, Weight_kg is Decimal, Entry_Fee is Currency, Entry_Date is Date, Judged is Boolean.</li><li>EntryID is the primary key. Do not add any other field.</li></ol>",
                 base(("entries.csv", VCSV)), "Set the date order to DMY, because some days are above 12.",
                 made("Entries", 30) + [chk("fields_exact", "The field names are exact", "These names are missing or different: {got}.", table="Entries", is_=VHEAD), count("Entries", 8), key("Entries", "EntryID"),
                     field("Entries", "Leaves", "number", "Leaves is Integer", "Long Integer"), field("Entries", "Weight_kg", "number", "Weight_kg is Decimal", "Double"),
                     field("Entries", "Entry_Fee", "money", "Entry_Fee is Currency"), field("Entries", "Entry_Date", "date", "Entry_Date is Date/Time"), field("Entries", "Judged", "yesno", "Judged is Yes/No"),
                     chk("complete", "Every record has its date", "{got}. Check the date order.", table="Entries", fields=["Entry_Date"])],
                 ["[Import entries.csv as Entries; DMY; Leaves: Long Integer; Weight_kg: Double; Entry_Fee: Currency; Entry_Date: Date With Time; Judged: Yes/No; Key = EntryID]"]),
        ]})
    return out


if __name__ == "__main__":
    PC.mkdir(parents=True, exist_ok=True)
    FILES.mkdir(parents=True, exist_ok=True)
    (PC / "section-1.json").write_text(json.dumps({"lessons": lessons()}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, body in (("section-1-practice.csv", VCSV), ("section-1-instruments.csv", CSV)):
        (FILES / name).write_text(body + "\n", encoding="utf-8")
    print("wrote section-1.json and the CSV files")
