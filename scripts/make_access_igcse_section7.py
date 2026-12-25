"""Access Intermediate, Section 7 Labels. Run: python3 scripts/make_access_igcse_section7.py
Checked on 26 Dec 2026 against Microsoft support, Create mailing labels in Access: Create > Labels, the pages of the Label Wizard (size with Dimensions and Number across, font, prototype label, sort by, name),
type text and punctuation in the prototype, Print Preview is the only view that shows the labels side by side, change the design in Design View."""
from access_igcse_lib import *

T = {
    "Label report": "A report that prints each record on its own small label.",
    "Label Wizard": "The pages in Access that help you make labels, step by step.",
    "Number across": "How many labels are beside each other on the sheet.",
    "Prototype label": "The example label in the wizard. You put the fields and the words on it.",
    "Field in curly brackets": "A field on the prototype label, such as {Last_Name}. The value from the record prints in its place.",
    "Font weight": "How thick the letters are, such as normal or bold.",
}
REM = [
    "One record makes one label. Make the query first if the task wants only some records.",
    "Find the number of labels across in the task, and choose a size with this number.",
    "Type the spaces, commas and words between the fields yourself. Press Enter for a new line.",
    "Format only the line that the task names. Leave the other lines the same as each other.",
    "Choose the records with a query, and the order on the sort page. Check all the labels in Print Preview.",
]
W = Words(T, REM)
WIZ = {"path": "Create > Labels"}
QTOWN = {"name": "Port Ellery members", "of": "Customers", "grid": [["First_Name"], ["Last_Name"], ["Street"], ["Town", {"criteria": '"Port Ellery"'}], ["Postcode"]]}


def lb(*tables, **kw):
    return base(*tables, report=True, labels=True, query=True, **{"open": "", **kw})


def lc(kind, n, label, fail, **kw):
    return chk(kind, label, fail, name=n, **kw)


def saved(n):
    return lc("report_saved", n, f"The labels are saved as {n}", "The labels are {got}. Save them.")


def lines(n, *ls):
    return lc("label_lines", n, "The lines of the label are right", "I found: {got}. Compare the lines, the spaces and the commas with the task.", is_=list(ls))


P_REC = picture("one-record-one-label", "Four records of the table Customers become four labels on a sheet, two across", [
    *grid(12, 90, [112, 122], [["Name", "Town"], ["Asha Bell", "Port Ellery"], ["Tom Reyes", "Saltmarsh"], ["Mei Lin", "Port Ellery"], ["Omar Said", "Kittiwake"]], 46, 18), text(130, 60, "4 records", 25, bold=True), arrow("M258 205H318", width=5), text(478, 60, "4 labels, 2 across", 25, bold=True), rect(334, 80, 290, 300, "#ffffff", LINE, 3, 4),
    *[x for k, (n, t) in enumerate([("Asha Bell", "Port Ellery"), ("Tom Reyes", "Saltmarsh"), ("Mei Lin", "Port Ellery"), ("Omar Said", "Kittiwake")]) for x in (box(344 + k % 2 * 138, 92 + k // 2 * 110, 130, 100, (PALE, AC), 8, 2), text(354 + k % 2 * 138, 136 + k // 2 * 110, n, 20, "start", bold=True), text(354 + k % 2 * 138, 166 + k // 2 * 110, t, 18, "start"))], text(320, 430, "Each record gets its own label.", 24)])
P_PROTO = picture("prototype-and-label", "The prototype has {First_Name} {Last_Name}, then {Street}, then {Town}, {Postcode}. The label shows Mei Lin, 45 Harbour Road, Port Ellery, ZE1 9TF", [
    text(320, 40, "You type this in the prototype label:", 24, bold=True), rect(60, 58, 520, 140, "#ffffff", LINE, 3, 6), text(80, 98, "{First_Name} {Last_Name}", 25, "start", mono=True), text(80, 138, "{Street}", 25, "start", mono=True), text(80, 178, "{Town}, {Postcode}", 25, "start", mono=True), arrow("M320 206V252", width=5), text(320, 288, "This prints on the label:", 24, bold=True),
    box(150, 306, 340, 130, (PALE, AC), 10, 3), text(174, 344, "Mei Lin", 25, "start"), text(174, 382, "45 Harbour Road", 25, "start"), text(174, 420, "Port Ellery, ZE1 9TF", 25, "start")])

# ---------- exam task: Bright Sparks Science Fair ----------
KF = [["EntryID", "text"], ["First_Name", "text"], ["Last_Name", "text"], ["School", "text"], ["Project", "text"], ["Table_No", "number"], ["Age_Group", "text"]]
KR = [["SF01", "Ana", "Costa", "Hill School", "Solar Oven", 4, "Junior"], ["SF02", "Ben", "Okoro", "Bay Academy", "Talking Robot", 11, "Senior"], ["SF03", "Chloe", "Wong", "Oak Primary", "Rain Alarm", 2, "Junior"], ["SF04", "Dev", "Shah", "Lake College", "Wind Car", 9, "Senior"], ["SF05", "Ella", "Frost", "Hill School", "Paper Bridge", 7, "Junior"], ["SF06", "Finn", "Moss", "Bay Academy", "Water Rocket", 12, "Senior"], ["SF07", "Gia", "Ricci", "Oak Primary", "Bean Maze", 1, "Junior"],
      ["SF08", "Hugo", "Lang", "Lake College", "Magnet Train", 10, "Senior"], ["SF09", "Iris", "Bloom", "Hill School", "Colour Clock", 5, "Junior"], ["SF10", "Jude", "Park", "Oak Primary", "Egg Lift", 3, "Junior"]]


def lessons():
    return [
        lesson("what-a-label-report-is", "What a Label Report Is", "See how one record becomes one label.",
               W.learn("Small reports on one sheet", "<p>Exam tasks can ask for labels: for a letter, a box, a badge or a ticket.</p><!--term--><p>Access has a wizard for it.</p><!--term-->", ("Label report", "Label Wizard"), image=P_REC, rem=1, access={**WIZ, "note": "Click the table or query in the Navigation Pane <strong>first</strong>. Then click <strong>Labels</strong>."}),
               quiz("A query finds 9 records. How many labels do you get?", ["9", "1", "18", "3"], "Each record makes one label.", 2),
               quiz("What do you click before you click Labels?", ["The table or query with the data", "The last report", "The Print button", "The title of the window"], "The wizard uses the table or query that is selected.", 0)),
        lesson("size-across-and-down", "The Label Wizard: Size, Across and Down", "Choose a label size with the right number across.",
               W.learn("Two across, or three?", "<p>The first page of the wizard asks for the size. A task may say \u201cwith two labels across the page\u201d.</p><!--term--><p>Look for this number in the list. The other number, the size in mm, decides how many labels go down the page.</p>", ("Number across",), rem=2,
                       after=look(("Dimensions", "Number across", "On an A4 page"), ("99.1 mm x 67.7 mm", "2", "8 labels"), ("99.1 mm x 38.1 mm", "2", "14 labels"), ("63.5 mm x 38.1 mm", "3", "21 labels"), ("199.6 mm x 143.5 mm", "1", "2 labels")), access={**WIZ, "note": "Choose <strong>Metric</strong> to see the sizes in mm. The list is long and has a product number for each size. Any size with the right number across is fine, if your text fits."}),
               quiz("The task says: three labels across the page. Which size fits?", ["63.5 mm x 38.1 mm", "99.1 mm x 38.1 mm", "199.6 mm x 143.5 mm", "99.1 mm x 67.7 mm"], "It has 3 in the column Number across.", 3),
               code("Name labels, two across", "<p>Make labels from the table <strong>Customers</strong>:</p>" + ul("a size with <strong>2</strong> labels across;", "one line with <strong>First_Name</strong>, a <strong>space</strong> and <strong>Last_Name</strong>;", "the name <strong>Name labels</strong>."), lb(customers()), "Click Customers in the Navigation Pane, then Labels. On the page of the prototype, click First_Name, type a space and click Last_Name.",
                    [lc("label_size", "Name labels", "There are 2 labels across", "The labels are {got}.", across=2), lines("Name labels", "{First_Name} {Last_Name}"), saved("Name labels")],
                    ["[Label Wizard: Customers; 2 across; {First_Name} {Last_Name}; Name labels]"])),
        lesson("fields-commas-and-spaces", "Fields, Commas and Spaces", "Put fields, words and punctuation on the label.",
               W.learn("Build the prototype", "<p>The wizard shows one example label. What you put there prints on every label.</p><!--term--><!--term--><p>You can type words too, such as <strong>To:</strong> or <strong>Table</strong>. They are the same on every label.</p>", ("Prototype label", "Field in curly brackets"), image=P_PROTO, rem=3),
               quiz("Your label shows MeiLin. What did you forget?", ["A space between the two fields", "The Last_Name field", "A new line", "The curly brackets"], "Access puts the values beside each other. The space is your job.", 1),
               quiz("Find the mistake: the task wants Table 7, but the label shows only 7.", ["The word Table was not typed", "The field Table_No is missing", "The label is too small", "The sort is wrong"], "Type the word and a space, and then add the field.", 2),
               code("Address labels", "<p>Make labels from <strong>Customers</strong> with <strong>2</strong> across and these four lines:</p>" + ol("the word <strong>To:</strong>, a space, First_Name, a space, Last_Name", "Street", "Town, a comma, a space, Postcode", "the words <strong>From Harbour Lane</strong>") + "<p>Save them as <strong>Address labels</strong>.</p>", lb(customers()), "Line 1 is To: {First_Name} {Last_Name}. Line 3 is {Town}, {Postcode}. Press Enter after each line.",
                    [lc("label_size", "Address labels", "There are 2 labels across", "The labels are {got}.", across=2), lines("Address labels", "To: {First_Name} {Last_Name}", "{Street}", "{Town}, {Postcode}", "From Harbour Lane"), saved("Address labels")],
                    ["[Label Wizard: Customers; 2 across; To: {First_Name} {Last_Name} | {Street} | {Town}, {Postcode} | From Harbour Lane; Address labels]"])),
        lesson("make-one-line-stand-out", "Make One Line Stand Out", "Make one line bold and bigger, and leave the others plain.",
               W.learn("One line at a time", "<p>In the wizard, the font is the same for <strong>all</strong> the lines. To change only one line, finish the wizard and open the labels in <strong>Design View</strong>.</p><!--term-->", ("Font weight",), rem=4,
                       access={"path": "Format > Font", "note": "In Design View, click the box of the line. Make it bold and choose a size. A bigger font needs a taller box, so drag its bottom edge."}),
               quiz("The task says: only the name is bold. What do you do in the wizard?", ["Leave the weight normal, and make the name bold later", "Choose bold on the page of the font", "Type the name in capitals", "Put the name on two lines"], "Bold in the wizard makes every line bold.", 0),
               quiz("After you made the name bigger, its bottom part is cut off. What do you change?", ["The height of its box", "The number across", "The sort order", "The name of the report"], "The box is too low for the bigger letters.", 3),
               code("The name in bold", "<p>Open the labels <strong>Door labels</strong> in Design View. Make <strong>only the first line</strong> bold with the size <strong>16</strong>. Save the labels.</p>", lb(customers(), reports=[{"name": "Door labels", "of": "Customers", "labels": {"across": 2, "lines": ["{First_Name} {Last_Name}", "{Town}", "Harbour Lane customer"]}, "columns": [], "view": "design"}], open="Door labels"), "Click the first line. Font Weight and Font Size are under the label.",
                    [lc("label_look", "Door labels", "Only line 1 is bold and big (16)", "{got}.", line=1, min=16), lines("Door labels", "{First_Name} {Last_Name}", "{Town}", "Harbour Lane customer"), lc("label_fits", "Door labels", "All the text fits on the labels", "This does not fit: {got}."), saved("Door labels")],
                    ["Label line 1: Bold = Yes, Font Size = 16", "[Save Door labels]"])),
        lesson("choose-sort-and-sign-your-labels", "Choose, Sort and Sign Your Labels", "Print only some records, in the right order, with your details on each label.",
               W.learn("Three last things", "<p>A label task often asks for three more things:</p>" + ul("<strong>only some records</strong>: make a query first, and make the labels from the query;", "<strong>an order</strong>: choose the fields on the sort page of the wizard;", "<strong>your details</strong>: type your name and numbers as the last line of the prototype.") + "<p>Only <strong>Print Preview</strong> shows the labels beside each other. Report View shows them in one long column.</p>", rem=5,
                       access={"path": "Create > Labels", "note": "You can add a sort later too: Design View, <strong>Group &amp; Sort</strong>."}),
               quiz("The labels must be in order of Postcode. Where do you choose this?", ["On the sort page of the wizard", "On the page of the font", "On the page of the size", "In the field list"], "The wizard asks which fields to sort by.", 2),
               quiz("You see all the labels in one column. Which view is this?", ["Report View", "Print Preview", "Datasheet View", "The Navigation Pane"], "Go to Print Preview to see the real sheet.", 1),
               code("Letters to Port Ellery", "<p>The query <strong>Port Ellery members</strong> finds the customers in Port Ellery. Make labels from this <strong>query</strong>:</p>" + ul("<strong>2</strong> across;", "line 1: First_Name, a space, Last_Name; line 2: Street; line 3: Town, a space, Postcode; line 4: <strong>Kai Moreno ZZ999 0123</strong>;", "sorted by <strong>Last_Name</strong>;", "the name <strong>Port Ellery labels</strong>."), lb(customers(), queries=[QTOWN]), "Click the query in the Navigation Pane, not the table. Then click Labels.",
                    [lc("report_of", "Port Ellery labels", "The labels come from the query", "The data comes from {got}.", is_="Port Ellery members"), lc("label_size", "Port Ellery labels", "There are 2 labels across", "The labels are {got}.", across=2), lines("Port Ellery labels", "{First_Name} {Last_Name}", "{Street}", "{Town} {Postcode}", "Kai Moreno ZZ999 0123"), lc("report_sorted", "Port Ellery labels", "Sorted by Last_Name", "The labels are {got}.", by=[["Last_Name"]]), saved("Port Ellery labels")],
                    ["[Label Wizard: Port Ellery members; 2 across; {First_Name} {Last_Name} | {Street} | {Town} {Postcode} | Kai Moreno ZZ999 0123; Sort = Last_Name; Port Ellery labels]"])),
        lesson("bright-sparks-science-fair", "Quiz and Exam Task: Bright Sparks Science Fair", "Answer the section quiz, then make badges as in the exam.",
               quiz("What does {School} on the prototype print?", ["The school of each record", "The word School", "The name of the table", "An empty line"], "A field in curly brackets prints its value.", 1),
               quiz("Which part of the wizard sets two labels side by side?", ["The size of the label", "The font of the lines", "The sort order", "The name of the report"], "Each size has its own number across.", 0),
               quiz("Which view shows the sheet as it will print?", ["Print Preview", "Report View", "Layout View", "Design View"], "Only Print Preview shows the labels beside each other.", 3),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> a label task can be worth 10 marks. Most of them are for small things: the right records, the right lines, one bold line, the sort and your details.</p><p>Print or save <strong>all</strong> the pages of labels, not only the first one.</p>"),
               code("Exam task: Bright Sparks Science Fair", "<p>A science fair needs badges for the students. Using the table <strong>Entries</strong>:</p>" + ol("Make a query called <strong>Juniors</strong> that finds only the entries where <strong>Age_Group</strong> is <strong>Junior</strong>. It shows all the fields that you need for the badges.", "Make labels from this query with <strong>two</strong> labels across the page.",
                    "Each label has five lines: <strong>Bright Sparks Science Fair</strong>; First_Name, a space, Last_Name; School; Project; the word <strong>Table</strong>, a space, Table_No.", "Only the <strong>second</strong> line, with the student\u2019s name, is <strong>bold</strong>, with the size <strong>14</strong> or more. The other lines are plain and smaller.", "Sort the labels by <strong>Last_Name</strong> in ascending order.", "Save the labels as <strong>Badges</strong>."),
                    {"file": "science-fair", "tables": [table("Entries", KF, KR)], "query": True, "report": True, "labels": True, "open": ""}, "Finish the wizard first. Then open Design View and change only line 2.",
                    [chk("query_records", "The query Juniors finds only the juniors", "The query finds {got}.", name="Juniors", where={"Age_Group": '"Junior"'}), chk("query_saved", "The query is saved as Juniors", "The query is {got}.", name="Juniors"), lc("report_of", "Badges", "The labels come from the query Juniors", "The data comes from {got}.", is_="Juniors"), lc("label_size", "Badges", "There are 2 labels across", "The labels are {got}.", across=2),
                     lines("Badges", "Bright Sparks Science Fair", "{First_Name} {Last_Name}", "{School}", "{Project}", "Table {Table_No}"), lc("label_look", "Badges", "Only the name is bold, with the size 14 or more", "{got}.", line=2, min=14), lc("label_fits", "Badges", "All the text fits on the labels", "This does not fit: {got}."), lc("report_sorted", "Badges", "Sorted by Last_Name", "The labels are {got}.", by=[["Last_Name"]]), saved("Badges")],
                    ["[Create a query in Design View]", "[Add table Entries]", "[Add field First_Name]", "[Add field Last_Name]", "[Add field School]", "[Add field Project]", "[Add field Table_No]", "[Add field Age_Group]", "Column Age_Group: Criteria = Junior", "[Run]", "[Save Query1 as Juniors]",
                     "[Label Wizard: Juniors; 2 across; Bright Sparks Science Fair | {First_Name} {Last_Name} | {School} | {Project} | Table {Table_No}; Sort = Last_Name; Badges]", "[Go to Design View]", "Label line 2: Bold = Yes, Font Size = 14", "[Save Badges]"])),
    ]


N = [
    ("what-a-label-report-is", "What a label report is", "Labels are a report with one small box for each record.", ["Label report", "Label Wizard"], ["Decide which records need a label.", "Make a query if you need only some of them.", "Click the table or query in the Navigation Pane.", "Click Create &gt; Labels."], [("Labels made from the table when the task wants only some records", "Every record gets a label.", "Labels made from a query")], P_REC),
    ("size-across-and-down", "Size, across and down", "Each label size has a number across.", ["Number across"], ["Read how many labels the task wants across.", "Look at the column Number across.", "Choose a size with this number and enough room for your lines."], [("A size with 3 across when the task says 2", "The layout is wrong, and the text may not fit.", "A size with 2 in the column Number across")], None),
    ("fields-commas-and-spaces", "Fields, commas and spaces", "The prototype label shows what prints on every label.", ["Prototype label", "Field in curly brackets"], ["Add the first field.", "Type the space or the comma.", "Add the next field.", "Press Enter for a new line.", "Type words that are the same on every label."], [("{Town}{Postcode}", "It prints Port ElleryZE1 9TF.", "{Town}, {Postcode}")], P_PROTO),
    ("make-one-line-stand-out", "Make one line stand out", "Change one line in Design View, after the wizard.", ["Font weight"], ["Leave the font normal in the wizard.", "Open the labels in Design View.", "Click the line and make it bold and bigger.", "Check in Print Preview that nothing is cut off."], [("Bold chosen in the wizard", "All the lines are bold, so no line stands out.", "Only one line bold, in Design View")], None),
    ("choose-sort-and-sign-your-labels", "Choose, sort and sign", "A query chooses the records. The wizard sorts them. Your details are the last line.", [], ["Make and check the query.", "Make the labels from the query.", "Type your details as the last line.", "Choose the sort fields.", "Look at every page in Print Preview."], [("Labels checked in Report View", "This view shows one column, so you cannot see the sheet.", "Labels checked in Print Preview")], None),
]
if __name__ == "__main__":
    write(7, "Labels", "Notes for Access for IGCSE ICT Section 7: label reports, the Label Wizard, prototype labels, one bold line, sorting and your details.", W, lessons(), N)
