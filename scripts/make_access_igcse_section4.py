"""Access Intermediate, Section 4 Searching. Run: python3 scripts/make_access_igcse_section4.py
The criteria were checked against Microsoft support for Access Basic, Sections 5, 6 and 9 (examples of query criteria, wildcard characters: * ? # [ ] !). The answers are counted by the engine in the tests."""
from access_igcse_lib import *

T = {
    "Join line": "The line between two tables in a query. It shows which fields must match.",
    "Field order": "The order of the fields from left to right in the result.",
    "AND": "Both rules must be true. Type them in the same Criteria row.",
    "OR": "One of the rules is enough. Type the second one in the row under it.",
    "NOT": "Finds the records that do not match. In Access you can type Not or <>.",
    "Is Null": "The criteria that find empty fields.",
    "Wildcard": "A sign that stands for unknown letters or digits, such as * or ?.",
    "Square brackets": "The signs [ ] in a wildcard. [a-c] means one letter from a to c, and [!a] means any letter but a.",
    "Hidden sort field": "A second copy of a field that sorts the records but does not show in the result.",
}
REM = [
    "Add only the tables you need. Put the fields in the grid in the order that the task gives.",
    "With OR, repeat the AND rule on every row. If not, the second row lets the wrong records in.",
    "<> does not find empty fields. Use Is Null for them.",
    "B* starts with B. *B ends with B. *B* has B somewhere in it.",
    "? is one character, # is one digit, and [a-c] is one letter from a to c.",
    "Access sorts by the field on the left first. If the task wants a different order, add the sort field again and hide it.",
]
REM = [r.replace("<>", "&lt;&gt;") for r in REM]
W = Words(T, REM)
QD = {"path": "Create > Query Design"}


def b(*tables, **kw):
    names = [t["name"] for t in tables]
    return base(*tables, query=True, **({"relate": True, "relations": [x for x in LINKS if x[0] in names and x[2] in names]} if len(tables) > 1 else {}), **{"open": "", **kw})


def saved(n):
    return chk("query_saved", f"The query is saved as {n}", "The query is {got}. Save it with the name in the task.", name=n)


def fields(q, *f):
    return chk("query_fields", "The result shows the right fields in the right order", "The result shows: {got}. Compare the names and the order with the task.", name=q, is_=list(f), order=True)


def found(q, label, *where):
    return chk("query_records", label, "The result has {got}. Check the criteria.", name=q, where=list(where) if len(where) > 1 else where[0])


def by(q, label, *s):
    return chk("query_sorted", label, "The query is {got}.", name=q, by=[list(x) if isinstance(x, tuple) else [x] for x in s])


P_AND = picture("and-with-or", "Two design grids. Wrong: Strings and under 6 in the first row, but only Woodwind in the second row, so every woodwind price is found. Right: the rule under 6 is in both rows", [
    text(160, 40, "Wrong", 26, bold=True, fill="#b91c1c"), text(480, 40, "Right", 26, bold=True, fill="#15803d"),
    *[x for a, last, col in ((14, "", "#fee2e2"), (334, "<6", "#dcfce7")) for x in grid(a, 60, [80, 112, 100], [["Field:", "Family", "Price"], ["Criteria:", "Strings", "<6"], ["or:", "Woodwind", last]], 46, 19, {(2, 1): col, (2, 2): col})],
    text(160, 244, "Woodwind of any price", 21), text(160, 272, "gets in.", 21), text(480, 244, "Strings under 6,", 21), text(480, 272, "or woodwind under 6.", 21), box(60, 320, 520, 90, (PALE, AC), 10, 3), text(320, 358, "Family is Strings or Woodwind,", 23, bold=True), text(320, 390, "and the price is less than 6.", 23, bold=True)])
P_WILD = picture("where-the-star-goes", "B star starts with B and finds Bass drum. Star bass ends with bass and finds Double bass. Star bass star has bass anywhere and finds both", [
    text(320, 42, "Where does the * go?", 28, bold=True), *[x for k, (p, m, f) in enumerate([("bass*", "starts with bass", ["Bass drum"]), ("*bass", "ends with bass", ["Double bass"]), ("*bass*", "has bass in it", ["Bass drum", "Double bass"])]) for x in
     (box(24, 76 + k * 118, 130, 84, (PALE, AC), 10, 3), text(89, 127 + k * 118, p, 26, bold=True, mono=True), text(270, 126 + k * 118, m, 23), arrow(f"M376 {118 + k * 118}H424"), box(434, 76 + k * 118, 184, 84, GREEN, 10, 3), *[text(526, (127 if len(f) == 1 else 110 + j * 30) + k * 118, z, 23) for j, z in enumerate(f)])]])

# ---------- exam task: Silver Screen Props Store ----------
SF = [["ShelfID", "text"], ["Room", "text"], ["Keeper", "text"]]
SR = [["S1", "North Hall", "Ivy Marsh"], ["S2", "North Hall", "Leo Grant"], ["S3", "Cellar", "Ivy Marsh"], ["S4", "Attic", "Noor Aziz"]]
PF = [["PropID", "text"], ["Prop_Name", "text"], ["Kind", "text"], ["Used_In", "text"], ["Made", "date"], ["Value", "money"], ["Fragile", "yesno"], ["ShelfID", "text"]]
PR = [["PR01", "Crystal lamp", "Lamp", "Night Garden", "2019-04-12", 180, True, "S1"], ["PR02", "Desk lamp", "Lamp", "Paper Trail", "2022-08-30", 35, False, "S3"], ["PR03", "Garden lamp", "Lamp", "Night Garden", "2024-02-06", 95, True, "S4"], ["PR04", "Silver mirror", "Mirror", "The Clockmaker", "2018-11-21", 240, True, "S1"], ["PR05", "Hand mirror", "Mirror", None, "2023-05-17", 60, True, "S2"], ["PR06", "Tall clock", "Clock", "The Clockmaker", "2018-10-02", 320, True, "S3"],
      ["PR07", "Pocket clock", "Clock", "The Clockmaker", "2021-01-25", 110, False, "S2"], ["PR08", "Oak chair", "Chair", "Paper Trail", "2020-07-08", 75, False, "S3"], ["PR09", "Garden chair", "Chair", "Night Garden", "2024-03-19", 45, False, "S4"], ["PR10", "Glass vase", "Vase", None, "2025-09-03", 130, True, "S1"], ["PR11", "Stone vase", "Vase", "Night Garden", "2022-06-14", 88, False, "S4"], ["PR12", "Oil lamp", "Lamp", "The Clockmaker", "2019-12-01", 150, True, "S2"]]
PROPS = [table("Shelves", SF, SR), table("Props", PF, PR)]
PLINK = [["Shelves", "ShelfID", "Props", "ShelfID", True]]


def lessons():
    return [
        lesson("fields-from-more-tables", "Fields from More Than One Table", "Choose fields from linked tables, in the order the task asks.",
               W.learn("Two tables in one query", "<p>A question can need data from two tables. Add both to the query. The join line comes from the relationship.</p><!--term--><p>The task often says \u201cshows only these fields in this order\u201d. Put them in the grid from left to right.</p><!--term-->", ("Join line", "Field order"), rem=1,
                       access={**QD, "note": "Add the tables, then double-click each field in the right order. In the wrong place? Drag the grey bar over the column."}),
               quiz("The task asks for Last_Name and Hire_Date. Which tables do you add?", ["Customers and Hires", "Customers only", "Hires only", "All the tables, always"], "Last_Name is in Customers and Hire_Date is in Hires.", 2),
               quiz("Why should you leave out tables that you do not need?", ["An extra table with no link gives wrong records", "Access can open only one table", "The query cannot be saved", "The fields change their names"], "A table that is not linked is put beside every record.", 0),
               code("Who hired when?", "<p>Make a query on <strong>Customers</strong> and <strong>Hires</strong> that shows only these fields in this order: <strong>First_Name</strong>, <strong>Last_Name</strong>, <strong>Hire_Date</strong>, <strong>Days</strong>. Run it, and save it as <strong>Who and when</strong>.</p>", b(customers(), hires()), "Click Query Design and tick both tables. First_Name must be in the first column.",
                    [chk("query_tables", "The query uses Customers and Hires", "The query uses: {got}.", name="Who and when", is_=["Customers", "Hires"]), fields("Who and when", "First_Name", "Last_Name", "Hire_Date", "Days"), saved("Who and when")],
                    ["[Create a query in Design View]", "[Add table Customers]", "[Add table Hires]", "[Add field First_Name from Customers]", "[Add field Last_Name from Customers]", "[Add field Hire_Date from Hires]", "[Add field Days from Hires]", "[Run]", "[Save Query1 as Who and when]"])),
        lesson("and-with-or", "AND with OR", "Repeat the AND rule on every row, so that no wrong record gets in.",
               W.learn("The rule that is easy to forget", "<p>AND goes in the same row. OR goes in the next row.</p><!--term--><!--term--><p>When a task has both, each row must hold <strong>all</strong> the rules that go together.</p>", ("AND", "OR"), image=P_AND, rem=2,
                       access={"path": "Create > Query Design", "note": "You can also type <strong>\"Strings\" Or \"Woodwind\"</strong> in one box. Then the other rule is needed only once."}),
               quiz("Find the mistake. Criteria row: Brass and >6. Next row: Percussion, and nothing under Daily_Price. What goes wrong?", ["Percussion of any price is found", "Brass of any price is found", "No records are found", "The query cannot run"], "The second row has only one rule, so every percussion instrument gets in.", 3),
               quiz("Which task needs an AND?", ["Strings that cost more than 5", "Strings or brass", "Everything but brass", "All the instruments"], "The family must be right and the price must be right.", 1),
               code("Strings or woodwind under 6", "<p>Find the instruments where the <strong>Family</strong> is <strong>Strings</strong> or <strong>Woodwind</strong>, and the <strong>Daily_Price</strong> is less than <strong>6</strong>. Show <strong>InstrumentName</strong>, <strong>Family</strong> and <strong>Daily_Price</strong>. Save the query as <strong>Under six</strong>.</p>", b(instruments()), "Type <6 in both rows under Daily_Price.",
                    [fields("Under six", "InstrumentName", "Family", "Daily_Price"), found("Under six", "The right records are found, and no others", {"Family": '"Strings"', "Daily_Price": "<6"}, {"Family": '"Woodwind"', "Daily_Price": "<6"}), saved("Under six")],
                    ["[Create a query in Design View]", "[Add table Instruments]", "[Add field InstrumentName]", "[Add field Family]", "[Add field Daily_Price]", "Column Family: Criteria = Strings, or = Woodwind", "Column Daily_Price: Criteria = <6, or = <6", "[Run]", "[Save Query1 as Under six]"])),
        lesson("not-and-empty-fields", "NOT, <> and Empty Fields", "Leave records out, and find the fields that are empty.",
               W.learn("Leave some out", "<p>The task may say \u201cnot\u201d, \u201cis not\u201d or \u201cexcept\u201d.</p><!--term--><p>An empty field is a special case.</p><!--term--><p>Try it: run the query with <strong>&lt;&gt;\"ZE1 4AB\"</strong>. Sam Hart has no postcode. Is he in the result?</p>", ("NOT", "Is Null"), rem=3, base=b(customers(), queries=[{"name": "Other postcodes", "of": "Customers", "grid": [["First_Name"], ["Last_Name"], ["Postcode", {"criteria": '<>"ZE1 4AB"'}]], "view": "design"}], open="Other postcodes"),
                       after="<p>No. An empty field is not equal and not different: Access does not know its value.</p>"),
               quiz("Which criteria find every family except Strings?", ['<>"Strings"', '"Strings"', '="Not Strings"', 'Like "Strings"'], "<> means not equal to. Not \"Strings\" works too.", 1),
               quiz("Which criteria find the customers with no postcode?", ["Is Null", '"No"', "0", '"empty"'], "Is Null finds empty fields.", 3),
               code("Two short lists", "<p>Make two queries on <strong>Customers</strong>. Show <strong>First_Name</strong>, <strong>Last_Name</strong> and the field in the rule.</p>" + ol("<strong>Not Saltmarsh</strong>: the customers whose <strong>Town</strong> is not Saltmarsh.", "<strong>No postcode</strong>: the customers whose <strong>Postcode</strong> is empty."), b(customers()), "Type <>Saltmarsh under Town, and Is Null under Postcode.",
                    [found("Not Saltmarsh", "The query Not Saltmarsh finds the right customers", {"Town": '<>"Saltmarsh"'}), fields("Not Saltmarsh", "First_Name", "Last_Name", "Town"), found("No postcode", "The query No postcode finds the right customer", {"Postcode": "Is Null"}), fields("No postcode", "First_Name", "Last_Name", "Postcode"), saved("Not Saltmarsh"), saved("No postcode")],
                    ["[Create a query in Design View]", "[Add table Customers]", "[Add field First_Name]", "[Add field Last_Name]", "[Add field Town]", "Column Town: Criteria = <>Saltmarsh", "[Run]", "[Save Query1 as Not Saltmarsh]", "[Create a query in Design View]", "[Add table Customers]", "[Add field First_Name]", "[Add field Last_Name]", "[Add field Postcode]", "Column Postcode: Criteria = Is Null", "[Run]", "[Save Query1 as No postcode]"])),
        lesson("wildcards-starts-ends-contains", "Wildcards: Starts With, Ends With, Contains", "Use * to find part of a word.",
               W.learn("The star stands for anything", "<p>The words of the task tell you where the * goes: \u201cstarts with\u201d, \u201cends with\u201d, \u201cincludes\u201d or \u201ccontains\u201d.</p><!--term--><p>Access adds the word Like for you: <strong>B*</strong> becomes <strong>Like \"B*\"</strong>.</p>", ("Wildcard",), image=P_WILD, rem=4),
               quiz("The task says: Street includes the word Road. What do you type?", ["*Road*", "Road", "Road*", "*Road"], "The word can be anywhere, so there is a * on both sides.", 0),
               quiz("Which names does *o find?", ["Cello", "Trombone", "Violin", "Flute"], "*o means: ends with o.", 2),
               code("Find the drums", "<p>Find the instruments whose name <strong>ends with drum</strong>. Show <strong>InstrumentName</strong>, <strong>Family</strong> and <strong>Weight_kg</strong>. Save the query as <strong>Drums</strong>.</p>", b(instruments()), "Type *drum under InstrumentName.",
                    [fields("Drums", "InstrumentName", "Family", "Weight_kg"), found("Drums", "The query finds the names that end with drum", {"InstrumentName": 'Like "*drum"'}), chk("query_records", "It still works with new names", "The query finds: {got}. The name must end with drum.", name="Drums", where={"InstrumentName": 'Like "*drum"'}, also=[["HL200", "Steel drum", "Percussion", 5, 6, "2026-01-01", True], ["HL201", "Drum stool", "Other", 5, 6, "2026-01-01", True]]), saved("Drums")],
                    ["[Create a query in Design View]", "[Add table Instruments]", "[Add field InstrumentName]", "[Add field Family]", "[Add field Weight_kg]", "Column InstrumentName: Criteria = *drum", "[Run]", "[Save Query1 as Drums]"])),
        lesson("more-wildcards", "More Wildcards: ?, # and [ ]", "Match one character, one digit or a group of letters.",
               W.learn("One character at a time", "<p>The star stands for any number of characters. These stand for exactly <strong>one</strong>:</p>" + look(("You type", "It finds", "Example"), ("?", "one character", "T?m finds Tom and Tim"), ("#", "one digit", "HL10# finds HL101 to HL109"), ("[a-c]*", "starts with a, b or c", "Asha, Bella, Carl"), ("[!a]*", "does not start with a", "Tom, Mei, Ruth")) + "<!--term-->", ("Square brackets",), rem=5,
                       after="<p>For # and [ ] type the word <strong>Like</strong> and the quotation marks yourself, such as <strong>Like \"HL10#\"</strong>. Without Like, Access may read these signs in a different way.</p>"),
               quiz('What does Like "ZS#*" find?', ["Postcodes with ZS and then a digit", "Postcodes that end with ZS", "Only the postcode ZS", "Postcodes with no digits"], "# is one digit, and * is anything after it.", 1),
               quiz('Which names does Like "[!T]*" leave out?', ["Trumpet and Trombone", "Violin and Cello", "Flute and Clarinet", "Every name"], "[!T] means: the first letter is not T.", 0),
               code("Letters A to M", "<p>Find the customers whose <strong>Last_Name</strong> starts with a letter from <strong>A</strong> to <strong>M</strong>. Show <strong>Last_Name</strong> and <strong>Town</strong>. Save the query as <strong>A to M</strong>.</p>", b(customers()), 'Type Like "[a-m]*" under Last_Name.',
                    [fields("A to M", "Last_Name", "Town"), found("A to M", "The query finds the names from A to M", {"Last_Name": 'Like "[a-m]*"'}), saved("A to M")],
                    ["[Create a query in Design View]", "[Add table Customers]", "[Add field Last_Name]", "[Add field Town]", 'Column Last_Name: Criteria = Like "[a-m]*"', "[Run]", "[Save Query1 as A to M]"])),
        lesson("sort-by-two-fields-in-any-order", "Sort by Two Fields in Any Order", "Sort by one field and then another, when the fields show in a different order.",
               W.learn("Left before right", "<p>With two sorts, Access uses the field on the <strong>left</strong> first.</p><p>The task may show Daily_Price before Family, but sort by Family first. Then add Family a second time, before Daily_Price, only for the sort.</p><!--term-->", ("Hidden sort field",), rem=6,
                       after=look(("Row", "Column 1", "Column 2", "Column 3"), ("Field", "Family", "Daily_Price", "Family"), ("Sort", "Ascending", "Descending", ""), ("Show", "no tick", "tick", "tick")),
                       access={"path": "Query Design > Show", "note": "Take the tick out of <strong>Show</strong> for the extra field. A report can also do its own sort (Section 6)."}),
               quiz("The grid has Town (Ascending) and then Last_Name (Ascending). How are the records sorted?", ["By town, and in each town by last name", "By last name, and then by town", "By town only", "By the primary key"], "Town is on the left, so it is the main sort.", 3),
               quiz("Your hidden sort field shows in the result. What did you forget?", ["To clear the tick in Show", "To save the query", "To add a second table", "To type criteria"], "A field with no tick in Show still sorts.", 2),
               code("Price first, but sorted by family", "<p>Make a query on <strong>Instruments</strong> that shows <strong>Daily_Price</strong>, <strong>Family</strong> and <strong>InstrumentName</strong>, in this order. Sort by <strong>Family</strong> in ascending order, and then by <strong>Daily_Price</strong> in descending order. Save it as <strong>By family</strong>.</p>", b(instruments()), "Put a hidden copy of Family in the first column, with the sort Ascending.",
                    [fields("By family", "Daily_Price", "Family", "InstrumentName"), by("By family", "Sorted by Family, then by Daily_Price (descending)", "Family", ("Daily_Price", "desc")), saved("By family")],
                    ["[Create a query in Design View]", "[Add table Instruments]", "[Add field Family]", "Column Family: Sort = Ascending, Show = No", "[Add field Daily_Price]", "Column Daily_Price: Sort = Descending", "[Add field Family]", "[Add field InstrumentName]", "[Run]", "[Save Query1 as By family]"])),
        lesson("silver-screen-props-store", "Quiz and Exam Task: Silver Screen Props Store", "Answer the section quiz, then make two searches as in the exam.",
               quiz("Kind is Lamp or Clock, and Value is over 100. How many times do you type >100 when Lamp and Clock are in two rows?", ["Twice", "Once", "Three times", "Never"], "The AND rule is needed in every row.", 0),
               quiz("Which criteria find names that contain glass?", ["*glass*", "glass", "glass*", "?glass?"], "There can be letters before and after the word.", 3),
               quiz("Which criteria leave out the records with S2?", ['Not "S2"', '"S2"', 'Like "S*"', "Is Null"], 'Not "S2" and <>"S2" do the same.', 1),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> take a screenshot of the query in <strong>Design View</strong>. Make the columns wide enough, so the examiner can read all the criteria.</p><p>Then count the records in the result. Does the number look right?</p>"),
               code("Exam task: Silver Screen Props Store", "<p>A film studio keeps its props on shelves. The tables are linked already.</p>" + ol("Make a query that shows only the fields <strong>Prop_Name</strong>, <strong>Kind</strong>, <strong>Value</strong>, <strong>Room</strong> and <strong>Keeper</strong>, in this order. It finds the props where <strong>Kind</strong> is <strong>Lamp</strong> or <strong>Clock</strong>, and <strong>Value</strong> is <strong>100 or more</strong>. Sort by <strong>Kind</strong> in ascending order and then by <strong>Value</strong> in descending order. Save it as <strong>Lamps and clocks</strong>.",
                    "Make a query that shows only <strong>PropID</strong>, <strong>Prop_Name</strong>, <strong>Used_In</strong> and <strong>Made</strong>. It finds the props where <strong>Prop_Name</strong> includes the text <strong>garden</strong> or <strong>Used_In</strong> is empty. Sort by <strong>Made</strong>, newest first. Save it as <strong>Garden or not used</strong>."),
                    {"file": "props-store", "tables": PROPS, "query": True, "relate": True, "relations": PLINK, "open": ""}, "In the first query, >=100 goes in both rows. In the second one, the two rules are in different rows.",
                    [fields("Lamps and clocks", "Prop_Name", "Kind", "Value", "Room", "Keeper"), found("Lamps and clocks", "Lamps and clocks finds the right records", {"Kind": '"Lamp"', "Value": ">=100"}, {"Kind": '"Clock"', "Value": ">=100"}), by("Lamps and clocks", "Lamps and clocks is sorted by Kind, then by Value (descending)", "Kind", ("Value", "desc")), saved("Lamps and clocks"),
                     fields("Garden or not used", "PropID", "Prop_Name", "Used_In", "Made"), found("Garden or not used", "Garden or not used finds the right records", {"Prop_Name": 'Like "*garden*"'}, {"Used_In": "Is Null"}), by("Garden or not used", "Garden or not used is sorted by Made, newest first", ("Made", "desc")), saved("Garden or not used")],
                    ["[Create a query in Design View]", "[Add table Shelves]", "[Add table Props]", "[Add field Prop_Name from Props]", "[Add field Kind from Props]", "[Add field Value from Props]", "[Add field Room from Shelves]", "[Add field Keeper from Shelves]", "Column Kind: Criteria = Lamp, or = Clock, Sort = Ascending", "Column Value: Criteria = >=100, or = >=100, Sort = Descending", "[Run]", "[Save Query1 as Lamps and clocks]",
                     "[Create a query in Design View]", "[Add table Props]", "[Add field PropID from Props]", "[Add field Prop_Name from Props]", "[Add field Used_In from Props]", "[Add field Made from Props]", "Column Prop_Name: Criteria = *garden*", "Column Used_In: or = Is Null", "Column Made: Sort = Descending", "[Run]", "[Save Query1 as Garden or not used]"])),
    ]


N = [
    ("fields-from-more-tables", "Fields from more than one table", "Add the linked tables, then put the fields in the grid in the order of the task.", ["Join line", "Field order"], ["Read which fields the task asks for.", "Find the table of each field.", "Add only these tables.", "Double-click the fields in the right order.", "Run the query."],
     [("All the right fields in the wrong order", "The task says \u201cin this order\u201d, so you can lose the mark.", "The fields from left to right as in the task")], None),
    ("and-with-or", "AND with OR", "Rules in one row belong together. Every row must hold all the rules that belong together.", ["AND", "OR"], ["Say the rule in words.", "Type the first group in the Criteria row.", "Type the second group in the row or.", "Repeat the AND rule in both rows."], [("The AND rule only in the first row", "The second row lets in records that break the rule.", "The AND rule in both rows")], P_AND),
    ("not-and-empty-fields", "NOT and empty fields", "Use Not or &lt;&gt; to leave records out. Use Is Null for empty fields.", ["NOT", "Is Null"], ["Type &lt;&gt; and the value, such as &lt;&gt;\"Brass\".", "Do you want empty fields too? Type Is Null in the row or."], [("&lt;&gt;\"Brass\" to find empty fields", "Access does not count an empty field as different.", "Is Null")], None),
    ("wildcards-starts-ends-contains", "Starts with, ends with, contains", "The star stands for any number of characters.", ["Wildcard"], ["Find the words in the task: starts with, ends with, includes.", "Put the * where other letters can be.", "Run the query and look at the names."], [("Road* for a street that ends with Road", "This finds streets that start with Road.", "*Road")], P_WILD),
    ("more-wildcards", "?, # and [ ]", "These signs each stand for one character.", ["Square brackets"], ["Use ? for any one character.", "Use # for one digit.", "Use [a-c] for one letter of a group, and [!a] for any other letter.", "Type Like and the quotation marks yourself."], [("Like \"HL#\" for HL101", "One # is one digit, but there are three.", "Like \"HL###\"")], None),
    ("sort-by-two-fields-in-any-order", "Sort by two fields", "The sort field on the left comes first.", ["Hidden sort field"], ["Decide which field is the main sort.", "Is it on the left? Then set both sorts.", "If not, add it again on the left, set its sort and clear Show.", "Take the sort away from the copy that shows."], [("Daily_Price sorted before Family", "Daily_Price is on the left, so it becomes the main sort.", "A hidden copy of Family in the first column")], None),
]
if __name__ == "__main__":
    write(4, "Searching", "Notes for Access for IGCSE ICT Section 4: queries on linked tables, AND with OR, NOT, empty fields, wildcards and sorting by two fields.", W, lessons(), N)
