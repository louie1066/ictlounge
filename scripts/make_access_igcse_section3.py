"""Access Intermediate, Section 3 Linked Tables. Run: python3 scripts/make_access_igcse_section3.py
Relationships were checked for Access Basic, Section 9. Flat file and relational databases: syllabus 0417, section 18.1 (characteristics, uses, advantages and disadvantages)."""
from access_igcse_lib import *

T = {
    "Flat file database": "A database with all its data in one table.",
    "Relational database": "A database with two or more linked tables.",
    "Data redundancy": "The same data stored more than once when it is not needed.",
    "Foreign key": "A field that holds the primary key of a record in another table.",
    "One to many": "One record in the first table can match many records in the second table.",
    "Referential integrity": "A rule that stops a foreign key with no match in the other table.",
    "Linking table": "A table with a foreign key for each of the tables that it joins, such as Hires.",
    "New record row": "The empty row at the end of a table, marked with a star (*). Type a new record here.",
}
REM = [
    "A flat file has one table. A relational database has linked tables, so each fact is stored once.",
    "Use a flat file for a short, simple list. Use a relational database when the same data repeats.",
    "The primary key is different in every record. The foreign key can repeat.",
    "Link the primary key to the foreign key. Tick Enforce Referential Integrity, then take a screenshot of the line.",
    "Two relationships can meet in one table. Make each link on its own.",
    "Add a new record in the empty row at the end. Never type over an old record.",
]
W = Words(T, REM)
REL = {"path": "Database Tools > Relationships", "note": "Close the tables first. Click <strong>Add Tables</strong> if a table is missing. Drag the primary key onto the foreign key, tick <strong>Enforce Referential Integrity</strong> and click <strong>Create</strong>."}
FLAT = [["HireID", "text"], ["Customer", "text"], ["Town", "text"], ["Instrument", "text"], ["Days", "number"]]
FROWS = [["H301", "Mei Lin", "Port Ellery", "Violin", 7], ["H306", "Mei Lin", "Port Ellery", "Double bass", 2], ["H312", "Mei Lin", "Port Elery", "Cello", 6], ["H302", "Asha Bell", "Port Ellery", "Trumpet", 3], ["H308", "Asha Bell", "Port Ellery", "Clarinet", 7]]


def b(*tables, **kw):
    return base(*tables, relate=True, **kw)


def rel(one, by, many, label):
    return chk("relationship", label, "The link from " + one + " to " + many + ": {got}.", one=one, many=many, by=[by, by], enforced=True)


P_FLAT = picture("flat-file-or-relational", "A flat file repeats the customer Mei Lin and her town in three rows. In a relational database, Mei Lin is one record in Customers, and three hires point to her with C03", [
    text(320, 34, "Flat file: one table", 24, bold=True), *grid(70, 48, [90, 130, 150, 130], [["HireID", "Customer", "Town", "Instrument"], ["H301", "Mei Lin", "Port Ellery", "Violin"], ["H306", "Mei Lin", "Port Ellery", "Double bass"], ["H312", "Mei Lin", "Port Ellery", "Cello"]], 32, 18, {(k, c): "#fee2e2" for k in (1, 2, 3) for c in (1, 2)}),
    text(320, 226, "Relational: two linked tables", 24, bold=True), *grid(20, 246, [70, 100, 120], [["ID", "Name", "Town"], ["C03", "Mei Lin", "Port Ellery"]], 34, 18, {(1, 0): "#fff1b8"}), *grid(380, 246, [80, 60, 110], [["HireID", "ID", "Instrument"], ["H301", "C03", "Violin"], ["H306", "C03", "Double bass"], ["H312", "C03", "Cello"]], 34, 18, {(k, 1): "#fff1b8" for k in (1, 2, 3)}),
    '<path d="M55 314V400H345V336H372" fill="none" stroke="#475569" stroke-width="4" marker-end="url(#a)"/>', text(320, 446, "Each fact about a customer is stored once.", 23)])
P_KEYS = picture("two-links-one-table", "Customers is linked to Hires by CustomerID, and Instruments is linked to Hires by InstrumentID. Each line has a 1 at the main table and the sign for many at Hires", [
    *[x for a, y, n in ((20, 40, ["Customers", "CustomerID", "First_Name", "Last_Name"]), (440, 40, ["Instruments", "InstrumentID", "InstrumentName", "Family"]), (225, 190, ["Hires", "HireID", "CustomerID", "InstrumentID", "Hire_Date"]))
      for x in [rect(a, y, 180, 38, AC, AC, 2), text(a + 12, y + 27, n[0], 21, "start", "#ffffff", True)] + [z for k, f in enumerate(n[1:]) for z in (rect(a, y + 38 + k * 36, 180, 36, "#fff1b8" if f in ("CustomerID", "InstrumentID") else "#ffffff", "#64748b", 2), text(a + 12, y + 63 + k * 36, f, 19, "start", bold=k == 0))]],
    '<path d="M110 186V282H219M530 186V318H411" fill="none" stroke="#a4373a" stroke-width="5"/>', text(130, 210, "1", 24, bold=True), text(510, 210, "1", 24, bold=True), text(203, 274, "\u221e", 28, bold=True), text(427, 310, "\u221e", 28, bold=True), text(320, 440, "Hires is the linking table: it has two foreign keys.", 23)])

# ---------- exam task: Lantern Night Market ----------
TF = [["TraderID", "text"], ["Trader_Name", "text"], ["Phone", "text"]]
TR = [["T01", "Hoi Yan Crafts", "555 0101"], ["T02", "Spice Corner", "555 0117"], ["T03", "Paper Moon", "555 0142"], ["T04", "Tiny Garden", "555 0160"], ["T05", "Noodle Cart", "555 0188"]]
PF = [["PitchID", "text"], ["Zone", "text"], ["Nightly_Fee", "money"], ["Has_Power", "yesno"]]
PR = [["P1", "River", 25, True], ["P2", "River", 25, False], ["P3", "Square", 32.5, True], ["P4", "Square", 32.5, True], ["P5", "Bridge", 18, False]]
BF = [["BookingID", "text"], ["TraderID", "text"], ["PitchID", "text"], ["Market_Date", "date"], ["Paid", "yesno"]]
BR = [["B501", "T02", "P3", "2027-05-01", True], ["B502", "T01", "P1", "2027-05-01", True], ["B503", "T05", "P4", "2027-05-01", False], ["B504", "T03", "P2", "2027-05-08", True], ["B505", "T02", "P3", "2027-05-08", True], ["B506", "T04", "P5", "2027-05-08", False], ["B507", "T05", "P4", "2027-05-15", False], ["B508", "T01", "P1", "2027-05-15", True]]
MARKET = [table("Traders", TF, TR), table("Pitches", PF, PR), table("Bookings", BF, BR)]


def lessons():
    return [
        lesson("flat-file-and-relational", "Flat File and Relational Databases", "See the difference between one big table and linked tables.",
               W.learn("One table or more?", "<p>A <strong>flat file</strong> keeps everything in one table.</p><!--term--><p>A <strong>relational</strong> database splits the data. Each table is about one thing.</p><!--term--><p>Look at the red cells in the picture. The same name and town are typed three times.</p><!--term-->", ("Flat file database", "Relational database", "Data redundancy"), image=P_FLAT, rem=1),
               quiz("What makes a database relational?", ["Its tables are linked by keys", "It has more than 100 records", "It has a form and a report", "All its data is in one table"], "Linked tables make it relational.", 1),
               quiz("In a flat file, a customer moves to a new town. What can go wrong?", ["Some records keep the old town", "The table loses its records", "Access deletes the customer", "The primary key changes"], "The town is stored many times, so it is easy to miss one.", 3),
               code("Find the mistake in the flat file", "<p>In this flat file, the town of Mei Lin is typed three times. One of them is wrong. Correct it, so that all her records have the town <strong>Port Ellery</strong>.</p>", base(table("AllHires", FLAT, FROWS)), "Look at the spelling of Port Ellery in record 3.",
                    [chk("records", "Mei Lin has the town Port Ellery three times", "Records of Mei Lin with the town Port Ellery: {got}. There should be 3.", table="AllHires", find={"Customer": "Mei Lin", "Town": "Port Ellery"}, is_=3), chk("unchanged", "The other records did not change", "The record {got} changed too.", table="AllHires", except_=[{"HireID": "H312"}])],
                    ["Record 3: Town = Port Ellery"])),
        lesson("advantages-and-disadvantages", "Which One Would You Use?", "Learn the advantages and disadvantages of each kind of database.",
               W.learn("Good points and bad points", "<p>Neither kind is always better. It depends on the data.</p>" + look(("", "Flat file", "Relational"), ("Advantages", "Quick to make. Easy to understand. Easy to sort and search.", "Each fact is stored once. A change is made in one place. Less data to type and store."), ("Disadvantages", "Data repeats. Mistakes creep in when one copy is changed and another is not.", "Takes planning. You need to understand keys and links."), ("Good for", "A contact list or a list of books at home.", "A shop, a school or a library.")), rem=2),
               quiz("You want a list of your 40 games: title, year and maker. Which database fits best?", ["A flat file database", "A relational database", "Three linked tables", "A database with no fields"], "It is one short list and almost nothing repeats.", 0),
               quiz("A library lends 9,000 books to 700 members. Why is a relational database better?", ["Member details are stored once, not in every loan", "It needs no primary keys", "It can hold only one table", "It is faster to plan"], "One member can have many loans. The details stay in one record.", 2),
               fill("Complete the sentences.", ["A flat file is", "[[quick]] to make.", "In a relational database,", "you change a fact in", "[[one]] place."], ["slow", "every"], "Less repeated data means fewer mistakes.")),
        lesson("primary-and-foreign-keys", "Primary and Foreign Keys", "Find the two keys that link two tables.",
               W.learn("The same value in two tables", "<p>In <strong>Customers</strong>, CustomerID is the primary key. In <strong>Hires</strong>, the same field shows who hired the instrument. There it is a foreign key.</p><!--term--><!--term--><p>Try it: sort Hires by CustomerID. How many hires does C03 have?</p>", ("Foreign key", "One to many"), rem=3, base=base(hires(), customers(), sort=True, open="Hires"),
                       after="<p>C03 is there three times. In Customers it is there only once. That is one to many.</p>"),
               quiz("Which field in Hires is the foreign key that links to Instruments?", ["InstrumentID", "HireID", "Hire_Date", "Days"], "InstrumentID is the primary key of Instruments.", 3),
               quiz("Which of these is true about a foreign key?", ["Its values can repeat", "Its values must all be different", "It must be an AutoNumber", "It must be the first field"], "One customer can have many hires, so C03 can repeat.", 1),
               code("Set the primary key", "<p>The table <strong>Hires</strong> has no primary key. In Design View, make <strong>HireID</strong> the primary key and save the table. Do not add a new field.</p>", base(hires(key=""), design=True), "Click the row HireID, then click Primary Key. Save.",
                    [chk("primary_key", "HireID is the primary key", "The primary key is: {got}.", table="Hires", name="HireID"), chk("fields", "There are still 7 fields", "The table has {got} fields. It should have 7.", table="Hires", is_=7)],
                    ["[Open Hires in Design View]", "[Primary Key: HireID]", "[Save Hires]"])),
        lesson("make-a-relationship-with-evidence", "Make a One to Many Relationship", "Link two tables and save evidence of the relationship.",
               W.learn("What the examiner wants to see", "<p>The task says: \u201cCreate a one to many relationship.\u201d Your screenshot must show the type of the relationship.</p><!--term--><p>Two screenshots prove it:</p>" + ul("the box <strong>Edit Relationships</strong>, which shows both fields and the words One-To-Many;", "the <strong>Relationships</strong> window, with the marks 1 and \u221e on the line."), ("Referential integrity",), access=REL, rem=4,
                       after="<p>The marks 1 and \u221e show only when Enforce Referential Integrity is on.</p>"),
               quiz("Your line has no 1 and no \u221e. What did you forget?", ["To tick Enforce Referential Integrity", "To open both tables first", "To give the line a name", "To sort the foreign key"], "Double-click the line and tick the box.", 2),
               quiz("Access says that some records have no match. What do you check first?", ["The values in the foreign key", "The colour of the line", "The number of fields", "The title of the report"], "A value in the foreign key is not in the other table. It may be typed wrongly.", 0),
               code("Link customers and hires", "<p>Make a <strong>one to many</strong> relationship from <strong>CustomerID</strong> in <strong>Customers</strong> to <strong>CustomerID</strong> in <strong>Hires</strong>. Enforce referential integrity.</p>", b(customers(), hires(), open=""), "Click Relationships and add both tables. Drag CustomerID in Customers onto CustomerID in Hires.",
                    [rel("Customers", "CustomerID", "Hires", "Customers is linked to Hires by CustomerID, one to many, with referential integrity")],
                    ["[Open Relationships]", "[Add table Customers]", "[Add table Hires]", "[Link Customers.CustomerID to Hires.CustomerID, Enforce Referential Integrity]"])),
        lesson("three-tables-two-relationships", "Three Tables, Two Relationships", "Join three tables with two links.",
               W.learn("One table in the middle", "<p>Some exam tasks have three tables. One of them has <strong>two</strong> foreign keys.</p><!--term--><p>Each link is made in the same way as before. The order does not matter.</p>", ("Linking table",), image=P_KEYS, rem=5),
               quiz("Three tables are joined through one linking table. How many relationships do you make?", ["Two", "One", "Three", "Six"], "Each of the other two tables has one link to it.", 1),
               quiz("Which table is on the \u201cmany\u201d side of both links?", ["Hires", "Customers", "Instruments", "None of the tables"], "A customer and an instrument can both have many hires.", 3),
               code("Two links", "<p>Join all three tables:</p>" + ul("CustomerID in <strong>Customers</strong> to CustomerID in <strong>Hires</strong>;", "InstrumentID in <strong>Instruments</strong> to InstrumentID in <strong>Hires</strong>.") + "<p>Both are one to many, with referential integrity.</p>", b(customers(), hires(), instruments(), open=""), "Add the three tables. Make the first link, then the second one.",
                    [rel("Customers", "CustomerID", "Hires", "Customers is linked to Hires"), rel("Instruments", "InstrumentID", "Hires", "Instruments is linked to Hires")],
                    ["[Open Relationships]", "[Add table Customers]", "[Add table Hires]", "[Add table Instruments]", "[Link Customers.CustomerID to Hires.CustomerID, Enforce Referential Integrity]", "[Link Instruments.InstrumentID to Hires.InstrumentID, Enforce Referential Integrity]"])),
        lesson("add-and-change-records", "Add a Record and Change a Record", "Add a new record without losing an old one, and change the right record.",
               W.learn("The last row is for new records", "<p>The exam gives you one new record to add. Check every letter: each mistake can lose the mark.</p><!--term--><p>To change a record, find it first. Look at its key, not only at the name.</p>", ("New record row",), rem=6,
                       access={"path": "Home > New", "note": "To find a record, press <kbd>Ctrl</kbd> + <kbd>F</kbd>, type the key and click <strong>Find Next</strong>."}),
               quiz("You typed the new record over the first record. What have you lost?", ["The old data of that record", "The primary key of the table", "All the relationships", "The names of the fields"], "The old values are gone. Press Esc before you leave the record to undo it.", 2),
               quiz("A new hire has the CustomerID C12, but Access will not save it. Why?", ["There is no C12 in Customers", "The table is full", "C12 is too long", "Hires has no foreign key"], "Referential integrity needs a match in Customers.", 0),
               code("One new hire, one change", "<p>In the table <strong>Hires</strong>:</p>" + ol("Add this record: HireID <strong>H315</strong>, CustomerID <strong>C07</strong>, InstrumentID <strong>HL106</strong>, Hire_Date <strong>26-Feb-2027</strong>, Collect_Time <strong>10:30</strong>, Days <strong>5</strong>. It is not returned.", "The cello of hire <strong>H305</strong> is back. Tick <strong>Returned</strong> for that record."),
                    base(hires(), customers(), instruments(), relations=LINKS, find=True), "Click New to go to the empty row. Use Find to go to H305.",
                    [chk("record", "H315 is a new record with the right values", "The new record is not right yet: {got}.", table="Hires", find={"HireID": "H315"}, is_={"CustomerID": "C07", "InstrumentID": "HL106", "Hire_Date": "2027-02-26", "Collect_Time": "10:30", "Days": 5, "Returned": False}),
                     chk("record", "H305 is returned", "Returned for H305 is: {got}.", table="Hires", find={"HireID": "H305"}, is_={"Returned": True}), chk("records", "There are 15 records", "The table has {got} records. It should have 15.", table="Hires", is_=15), chk("unchanged", "No other record changed", "The old record {got} is different or gone.", table="Hires", except_=[{"HireID": "H305"}])],
                    ["New record: HireID = H315, CustomerID = C07, InstrumentID = HL106, Hire_Date = 26-Feb-2027, Collect_Time = 10:30, Days = 5", "Record 5 (H305): Returned = Yes"])),
        lesson("lantern-night-market", "Quiz and Exam Task: Lantern Night Market", "Answer the section quiz, then link three tables and add a record.",
               quiz("Which is an advantage of a relational database?", ["Each fact is stored only once", "It needs no planning", "It has only one table", "It has no primary keys"], "Less repeated data means fewer mistakes.", 3),
               quiz("Which key can have the same value in many records?", ["The foreign key", "The primary key", "The AutoNumber key", "No key at all"], "The foreign key is on the many side.", 1),
               quiz("Where do you type a new record?", ["In the empty row at the end", "In the first record", "In Design View", "In the Relationships window"], "The row with the star is for new records.", 0),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> the examiner checks that your new record is <strong>extra</strong>. Count the records before and after.</p><p>Show the whole Edit Relationships box in your screenshot. Do not cut off the words One-To-Many.</p>"),
               code("Exam task: Lantern Night Market", "<p>A town has a night market with lanterns. The database has the tables <strong>Traders</strong>, <strong>Pitches</strong> and <strong>Bookings</strong>.</p>" + ol("Make a one to many relationship between <strong>TraderID</strong> in Traders and <strong>TraderID</strong> in Bookings.", "Make a one to many relationship between <strong>PitchID</strong> in Pitches and <strong>PitchID</strong> in Bookings. Enforce referential integrity for both.",
                    "Add this record to <strong>Bookings</strong>: BookingID <strong>B509</strong>, TraderID <strong>T03</strong>, PitchID <strong>P5</strong>, Market_Date <strong>15-May-2027</strong>, Paid <strong>Yes</strong>.", "The Noodle Cart has a new phone number. In <strong>Traders</strong>, change the Phone of <strong>T05</strong> to <strong>555 0193</strong>."),
                    {**b(*MARKET, open=""), "file": "night-market"}, "Do the relationships first. Then open Bookings and use the empty row at the end.",
                    [rel("Traders", "TraderID", "Bookings", "Traders is linked to Bookings, one to many"), rel("Pitches", "PitchID", "Bookings", "Pitches is linked to Bookings, one to many"),
                     chk("record", "B509 is there with the right values", "The new booking is not right yet: {got}.", table="Bookings", find={"BookingID": "B509"}, is_={"TraderID": "T03", "PitchID": "P5", "Market_Date": "2027-05-15", "Paid": True}), chk("records", "Bookings has 9 records", "Bookings has {got} records. It should have 9.", table="Bookings", is_=9),
                     chk("unchanged", "The old bookings did not change", "The booking {got} is different or gone.", table="Bookings"), chk("record", "The phone number of T05 is 555 0193", "The phone number is {got}.", table="Traders", find={"TraderID": "T05"}, is_={"Phone": "555 0193"}), chk("unchanged", "The other traders did not change", "The trader {got} is different.", table="Traders", except_=[{"TraderID": "T05"}])],
                    ["[Open Relationships]", "[Add table Traders]", "[Add table Pitches]", "[Add table Bookings]", "[Link Traders.TraderID to Bookings.TraderID, Enforce Referential Integrity]", "[Link Pitches.PitchID to Bookings.PitchID, Enforce Referential Integrity]", "[Open Bookings]", "New record: BookingID = B509, TraderID = T03, PitchID = P5, Market_Date = 15-May-2027, Paid = Yes", "[Open Traders]", "Record 5: Phone = 555 0193"])),
    ]


N = [
    ("flat-file-and-relational", "Flat file and relational databases", "A flat file keeps all its data in one table. A relational database has linked tables.", ["Flat file database", "Relational database", "Data redundancy"],
     ["Look for data that repeats.", "Put each kind of thing in its own table.", "Give each table a primary key.", "Link the tables with keys."], [("The town of a customer typed in every hire", "One copy can be wrong, and a change must be made many times.", "The town stored once, in Customers")], P_FLAT),
    ("advantages-and-disadvantages", "Which one would you use?", "Choose the kind of database that fits the data.", [], ["Ask: is it one short list?", "Ask: does the same data repeat?", "Choose a flat file for a simple list.", "Choose a relational database when data repeats."],
     [("\u201cA relational database is always better\u201d", "It takes more planning. For one short list, a flat file is enough.", "A reason that fits the data in the question")], None),
    ("primary-and-foreign-keys", "Primary and foreign keys", "The same value in two tables links their records.", ["Foreign key", "One to many"], ["Find the primary key of the first table.", "Find the same data in the second table. That is the foreign key.", "Check that both have the same data type."],
     [("A primary key with the same value twice", "A primary key must be different in every record.", "The repeated value in the foreign key only")], None),
    ("make-a-relationship-with-evidence", "Make a relationship", "Drag the primary key onto the foreign key, and save a screenshot that shows the type.", ["Referential integrity"],
     ["Close all tables.", "Click Database Tools &gt; Relationships and add the tables.", "Drag the primary key onto the foreign key.", "Tick Enforce Referential Integrity.", "Take a screenshot, then click Create."], [("A line with no 1 and \u221e", "Referential integrity is off, so the type does not show.", "Enforce Referential Integrity ticked")], None),
    ("three-tables-two-relationships", "Three tables, two relationships", "A linking table has a foreign key for each of the other tables.", ["Linking table"], ["Find the table with two foreign keys.", "Link the first table to it.", "Link the second table to it.", "Check that both lines show 1 and \u221e."],
     [("A line between Customers and Instruments", "They have no field in common.", "Both tables linked to Hires")], P_KEYS),
    ("add-and-change-records", "Add and change records", "A new record goes in the empty row. A change goes in the record with the right key.", ["New record row"], ["Open the table and count the records.", "Click New and type the values.", "Check each value against the task.", "Count again: there must be one more."],
     [("The new record typed over the first one", "The old record is lost, and so is the mark.", "The new record in the empty row at the end")], None),
]
if __name__ == "__main__":
    write(3, "Linked Tables", "Notes for Access for IGCSE ICT Section 3: flat file and relational databases, primary and foreign keys, one to many relationships and safe changes to records.", W, lessons(), N)
