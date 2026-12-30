"""Builds content/access-course/section-8.json (Access Basic, Section 8 Reports). Run: python3 scripts/make_access_section8.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes8.py. Practice files: scripts/make_access_practice.py and make_access_answer_pdf.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Reports).
Checked on 24 Dec 2026 against Microsoft support: Create a simple report (Create > Report: all the fields, Layout View, an open report shows the most recent data), Introduction to
reports, Create a grouped or summary report (wizard: fields, groups, sort order, title = name, opens in Print Preview; right-click > Group On moves the field to the left;
right-click > Total > Sum, Average, Count Records), Preview and print a report (Portrait, Landscape, Close Print Preview), Distribute a report (External Data > PDF or XPS, Publish).
Not sure (claude/access-course-checks-for-mark.md): what else the Report tool adds (date, page number, count), the layout page of the wizard, ##### and extra pages."""
import json

from make_access_section1 import PC, base, chk, img, rec, rest, table
from make_access_section7 import A, AF

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Report": "A neat page made from the data in a table or query. Use it to read, print or share the data.",
    "Record source": "The table or query that a report gets its data from.",
    "Report tool": "The Report button on the Create tab. It makes a report with all the fields of the table or query you chose.",
    "Report View": "The view where you read a report on the screen. You cannot change the data here.",
    "Report Wizard": "A set of steps that makes a report. You choose the fields, the groups, the sort order and the title.",
    "Report title": "The words at the top of a report that say what it is about. In the Report Wizard, the title is also the name of the saved report.",
    "Group": "Records put together because they have the same value in one field, such as all the dogs.",
    "Group header": "The line above a group that shows what the group is, such as Dog.",
    "Count Records": "Counts how many records there are.",
    "Sum": "Adds up the numbers in a field.",
    "Group total": "A count or sum for one group. It is shown under the group.",
    "Grand total": "A count or sum for all the records. It is shown at the end of the report.",
    "Print Preview": "The view that shows how a report will look on paper, page by page.",
    "Portrait and landscape": "The two ways to turn a page. Portrait is tall. Landscape is wide.",
    "PDF": "A file that looks the same on every computer. People can read it without Access.",
}
REM = {
    1: ["A report does not keep its own copy of the data.", "Open it again to see the newest data."],
    2: ["Click the table or query first, then click Create &gt; Report.", "Press Ctrl + S to save the report."],
    3: ["The Report Wizard asks for groups first, then for the sort order.", "The records in each group are sorted."],
    4: ["Group by a field that has the same value in many records, such as Species.", "Do not group by a field that is different in every record, such as AnimalID."],
    5: ["Count Records tells you how many. Sum adds up numbers.", "Do not add up ID numbers: the answer means nothing."],
    6: ["Check Print Preview before you print or make a PDF.", "Look for cut-off words, ##### and empty pages."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
OPEN = {"mouse": "double-click a report in the Navigation Pane to open it.", "note": "It opens in Report View. If the report was already open when you changed the data, close it and open it again."}
ONE = {"path": "Create > Report", "mouse": "click the table or query in the Navigation Pane first. Click it once. You do not need to open it.", "note": "The report opens in Layout View. To read it, choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Report View</strong>. Access may also put the date, the time and a page number on the report."}
WIZ = {"path": "Create > Report Wizard", "mouse": "double-click a field to put it on the report, or use the button <strong>&gt;</strong>.", "note": "Access also asks for a layout. You can leave the one that is chosen. After Finish, the report is in Print Preview. Click <strong>Close Print Preview</strong>. If Access then shows Design View, choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Report View</strong>."}
GRP = {"path": "Report Layout Design > Group & Sort", "mouse": "in Layout View, right-click a value in the column and choose <strong>Group On</strong>.", "note": "Access puts a pane for groups under the report: click <strong>Add a group</strong> or <strong>Add a sort</strong>. On this page, <strong>Group &amp; Sort</strong> opens a small box. The names of the tabs can be a little different in your version."}
TOT = {"path": "Report Layout Design > Totals", "mouse": "in Layout View, right-click a value in the column, point to <strong>Total</strong> and choose <strong>Sum</strong> or <strong>Count Records</strong>.", "note": "Access also has Average, Max and Min. It may show only the number. On this page, the word Count or Sum is above it."}
FIT = {"path": "Home > View > Print Preview", "mouse": "or right-click the report in the Navigation Pane and choose <strong>Print Preview</strong>. To change a width, go to Layout View and drag the edge of the column.", "note": "To make a PDF, choose <strong>External Data</strong> &gt; <strong>PDF or XPS</strong>, type a file name and click <strong>Publish</strong>. To print on paper, press <kbd>Ctrl</kbd> + <kbd>P</kbd>."}


def report(name, *columns, of="Animals", **kw):   # columns: field names, or [name, {"label", "width"}]
    return {"name": name, "of": of, **({"columns": list(columns)} if columns else {}), **kw}


def rescue(*reports, keep=None, change=None, extra=(), rows=A, **kw):
    """The Animals table with only the fields in keep (left out: all), and reports. change: {AnimalID: {field: value}}."""
    names = [f[0] for f in AF]
    rows = [list(r) for r in rows]
    for r in rows:
        for f, v in (change or {}).get(r[0], {}).items():
            r[names.index(f)] = v
    at = [i for i, n in enumerate(names) if n == "AnimalID" or not keep or n in keep]
    animals = table("Animals", [AF[i] for i in at], *[[r[i] for i in at] for r in rows])
    return base(animals, *extra, report=True, **({"reports": list(reports)} if reports else {}), **{"open": "", **kw})


def words(names):
    return " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else names[0]


def who(name):
    return {"name": name} if name else {}


def on_report(*fields, name=None, order=False):
    return chk("report_fields", f"The report has {words(fields)}" + (", in this order" if order else ""), "The report should have " + words(fields) + (", in this order" if order else ", and no other field") + ". Now it has: {got}.", is_=list(fields), **who(name), **({"order": True} if order else {}))


def saved(name):
    return chk("report_saved", f"The report is saved with the name {name}", f"There should be a saved report with the name {name}. Now it is: {{got}}.", name=name)


def titled(title, name=None):
    return chk("report_title", f"The title of the report is {title}", f"The title should be {title}. Now it is {{got}}.", is_=title, **who(name))


def headed(want, name=None):
    return chk("report_labels", "The headings are right: " + words(list(want.values())), "One heading is not right yet: {got}.", is_=want, **who(name))


def grouped(field, name=None):
    return chk("report_group", f"The records are in groups by {field}", f"The report should have groups by {field}. Now it is {{got}}.", is_=field, **who(name))


def by(*sorts, name=None):   # each sort: a field, or [field, "desc"], and the words for the check
    label = words([w for s, w in sorts])
    return chk("report_sorted", f"Sorted by {label}", f"The records should be sorted by {label}. Now the report is {{got}}.", by=[[s] if isinstance(s, str) else s for s, w in sorts], **who(name))


def total(how, field=None, name=None, gone=False):
    what = ("a sum of " + field if how == "Sum" else "a count of the records")
    return chk("report_total", f"There is {'no ' + what[2:] if gone else what}", f"The report should {'not ' if gone else ''}have {what}. Now it has: {{got}}.", how=how, **({"field": field} if field else {}), **({"gone": True} if gone else {}), **who(name))


def wide(*fields, name=None):
    return chk("report_size", f"You can read everything in {words(fields)}", "Look again: {got}. Make it wider.", fields=list(fields), **who(name))


def fits(name=None):
    return chk("report_fits", "All the columns fit across one page", "The report is {got}. Make a column narrower, or turn the page.", **who(name))


ALL = [f[0] for f in AF]
HELPERS = table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["Job", "text"]], [1, "Ana", "Shop"], [2, "Ben", "Dog walker"], [3, "Cara", "Kitchen"], [4, "Dina", "Shop"], [5, "Eric", "Dog walker"], [6, "Farah", "Shop"])
THREE = table("Volunteers", HELPERS["fields"], *HELPERS["rows"][:3])
DOGS = {"name": "Dogs", "of": "Animals", "grid": [["AnimalName", {"sort": "Ascending"}], ["Species", {"criteria": '"Dog"', "show": False}], ["Fee"]]}
CATS = {"name": "Cats", "of": "Animals", "grid": [["AnimalName", {"sort": "Ascending"}], ["Species", {"criteria": '"Cat"', "show": False}], ["Age"], ["Fee"]]}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    fees = report("Fee list", "AnimalName", "Species", "Fee", title="Fees at Willow Lane", sort=[["AnimalName"]])
    keep = ["AnimalName", "Species", "Fee"]
    out.append({
        "id": "what-a-report-is-for", "title": "What a Report Is For",
        "summary": "See how a report shows data on a neat page, and where the data comes from.",
        "steps": [
            {"type": "learn", "title": "A page for other people",
             "html": "<p>A table is good for you, but it is not nice to hang on a wall. A report shows the same data on a neat page, with a title.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Look at the table <strong>Animals</strong>.</li><li>Open the report <strong>Fee list</strong> under Reports in the Navigation Pane.</li><li>Click a fee and try to type. What happens?</li></ol>",
             "terms": [term("Report")], "image": img("table-form-or-report"), "base": rescue(fees, keep=keep, open="Animals"),
             "after": "<p>Nothing happens. A report is for reading and printing. The order is different too: this report is sorted by name.</p>"},
            {"type": "quiz", "ask": "Which job is a report made for?", "options": ["Printing a price list for visitors", "Typing in a new animal", "Choosing a data type", "Correcting a wrong age"], "answer": 0,
             "explain": "A report is for reading, printing and sharing. For typing, use a table or a form.", "pos": 2},
            {"type": "learn", "title": "Where the data comes from",
             "html": "<p>Every report has a record source. It can be a table, or a query.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Open the report <strong>Fee list</strong>. What does Rolo cost?</li><li>Open the table <strong>Animals</strong>. Change the fee of <strong>Rolo</strong> to <strong>60</strong> and go to another record.</li><li>Close the report with the \u00d7 on its tab, and open it again. What does Rolo cost now?</li><li>Open <strong>Dog fees</strong>. Its record source is the query <strong>Dogs</strong>. Which animals do you see?</li></ol>",
             "terms": [term("Record source")], "image": img("a-report-shows-the-newest-data"), "base": rescue(fees, report("Dog fees", "AnimalName", "Fee", of="Dogs", title="Fees for our dogs"), keep=keep, query=True, queries=[DOGS], open="Fee list"),
             "after": "<p>Both reports show $60 for Rolo. Dog fees shows only the dogs, because the query finds only the dogs.</p>",
             "access": OPEN, "cheat": [{"code": "Report", "say": "Shows data on a neat page to read or print"}, {"code": "Record source", "say": "The table or query under the report"}, {"code": "Double-click", "say": "Opens a report from the Navigation Pane"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The record source of a report is this table. You delete the record of Misty in the table, and open the report again. How many animals does it show?", "base": rescue(keep=["AnimalName", "Species"], rows=A[:4]),
             "options": ["3", "4", "1", "0, the report is empty"], "answer": 0, "explain": "The report reads the table again. There are only 3 records now.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences about reports.", "code": ["A report gets its data", "from its record [[source]].", "That is a table or a [[query]].", "To change the data,", "open the [[table]]."], "extra": ["title", "ribbon"],
             "explain": "A report only shows the data. The data stays in the table."},
            {"type": "code", "title": "Find the mistake: a very expensive cat",
             "html": "<p>A visitor looks at the report <strong>Fee list</strong> and laughs: <strong>Misty</strong> costs <strong>$6,000</strong>! The right fee is <strong>$60</strong>.</p><p>You cannot type in the report. Mend the fee where the data is kept.</p>",
             "base": rescue(fees, keep=keep, change={2: {"Fee": 6000}}, open="Fee list"), "hint": "Open the table Animals. Misty is record 2. Type 60 in Fee.",
             "checks": [rec("Misty", "Fee", 60, "The fee for Misty is $60"), rest(2)], "solution": ["[Open Animals]", "Record 2 (Misty): Fee = 60"]},
            {"type": "code", "title": "Your turn: two new fees",
             "html": "<p>There are two new fees. Change them in the table:</p><ul><li><strong>Bruno</strong>: <strong>$75</strong></li><li><strong>Hazel</strong>: <strong>$15</strong></li></ul><p>Then open the report <strong>Fee list</strong> and check that it shows the new fees. Leave the report open.</p>",
             "base": rescue(fees, keep=keep, open="Animals"), "hint": "Bruno is record 8 and Hazel is record 7. Then double-click Fee list in the Navigation Pane.",
             "checks": [rec("Bruno", "Fee", 75, "The fee for Bruno is $75"), rec("Hazel", "Fee", 15, "The fee for Hazel is $15"), rest(7, 8), chk("report_view", "The report Fee list is open", "The report Fee list is {got}. Open it from the Navigation Pane.", is_="report", name="Fee list")],
             "solution": ["Record 8 (Bruno): Fee = 75", "Record 7 (Hazel): Fee = 15", "[Open Fee list]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "make-a-report-with-one-click", "title": "Make a Report with One Click",
        "summary": "Turn a table or a query into a report with the Report button, then save it.",
        "steps": [
            {"type": "learn", "title": "Click the table, then click Report",
             "html": "<p>The quickest report takes two clicks.</p><!--term--><p>Try it:</p><ol><li>Click the table <strong>Animals</strong> in the Navigation Pane. (On a phone, tap it. It opens, and that is fine.)</li><li>Click the button <strong>Report</strong>.</li><li>Scroll to the right. Do you see a dashed line?</li></ol>",
             "terms": [term("Report tool")], "image": img("report-in-one-click"), "base": rescue(),
             "after": "<p>There is a column for each of the 7 fields, and a line for each of the 8 records. The dashed line is the edge of the page. This report is too wide for the paper. You will mend that in Lesson 6.</p>"},
            {"type": "quiz", "ask": "What do you do before you click Report?", "options": ["Click the table or query you want", "Open a blank page in Print Preview", "Type the report title into a table", "Save the table as a new database"], "answer": 0,
             "explain": "Access makes the report for the table or query that you clicked in the Navigation Pane.", "pos": 1},
            {"type": "learn", "title": "Read it, then save it",
             "html": "<p>A new report opens in Layout View, the view for changing how it looks. To read it, use a different view.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Report View</strong>. The boxes around the headings are gone.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> or click <strong>Save</strong>. Type the name <strong>Animal report</strong>.</li><li>Close the report, and open it again from the Navigation Pane.</li></ol>",
             "terms": [term("Report View")], "image": img("three-views-of-a-report"), "base": rescue(report("Report1", "AnimalName", "Species", "Age", title="Animals", view="layout", unsaved=True), keep=["AnimalName", "Species", "Age"], open="Report1"),
             "after": "<p>If you close a new report and choose No, the report is gone. The records are safe in the table.</p>",
             "access": ONE, "cheat": [{"code": "Create > Report", "say": "Makes a report with all the fields"}, {"code": "Report View", "say": "Read the report"}, {"code": "Layout View", "say": "Change how the report looks"}, {"code": "Ctrl + S", "say": "Saves the report with a name"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The table Volunteers has 3 fields and 3 records. You click it, and then you click Report. What do you see?", "base": base(THREE), "options": ["3 columns and 3 lines of data", "1 column and 3 lines of data", "3 columns and 1 line of data", "Only the headings"], "answer": 0,
             "explain": "The Report tool uses all the fields and all the records.", "pos": 3},
            {"type": "fill", "ask": "Which view is it?", "code": ["read the report:", "[[Report]] View", "change its look:", "[[Layout]] View", "see the paper pages:", "Print [[Preview]]"], "extra": ["Datasheet", "Record"],
             "explain": "A new report opens in Layout View."},
            {"type": "code", "title": "Find the mistake: a report about the wrong thing",
             "html": "<p>Ana wants a report about the <strong>animals</strong>. But she clicked the wrong table first. Her new report shows the volunteers.</p><p>Close her report <strong>without</strong> saving it. Then make a report for the table <strong>Animals</strong> and save it as <strong>Animal report</strong>.</p>",
             "base": rescue(report("Report1", of="Volunteers", title="Volunteers", view="layout", unsaved=True), keep=["AnimalName", "Species", "Age"], extra=[THREE], open="Report1"), "hint": "Click the \u00d7 on the tab Report1 and choose No. Click Animals in the Navigation Pane, click Report, and save.",
             "checks": [saved("Animal report"), chk("report_of", "The report shows the table Animals", "The report should show the table Animals. Now it shows {got}.", is_="Animals", name="Animal report")], "solution": ["[Close Report1]", "[Create a report for Animals]", "[Save Report1 as Animal report]"]},
            {"type": "code", "title": "Your turn: only the cats",
             "html": "<p>A family wants to read about the cats, and only the cats. The query <strong>Cats</strong> finds them.</p><ul><li>Make a report for the <strong>query Cats</strong> with one click.</li><li>Save it as <strong>Cat report</strong>.</li><li>Leave it open in <strong>Report View</strong>.</li></ul>",
             "base": rescue(keep=["AnimalName", "Species", "Age", "Fee"], query=True, queries=[CATS]), "hint": "Click Cats under Queries, not the table. Then click Report, save, and click Report View.",
             "checks": [saved("Cat report"), chk("report_of", "The record source is the query Cats", "The record source should be the query Cats. Now it is {got}.", is_="Cats", name="Cat report"), chk("report_view", "The report is open in Report View", "The report is {got}. Click Report View.", is_="report", name="Cat report")],
             "solution": ["[Create a report for Cats]", "[Save Report1 as Cat report]", "[Go to Report View]"]},
        ]})

    # ---------- Lesson 3 ----------
    keep = ["AnimalName", "Species", "Age", "Fee"]
    out.append({
        "id": "report-wizard", "title": "Report Wizard: Fields and Sort Order",
        "summary": "Choose the fields for a report, put the records in order, and give it a clear title.",
        "steps": [
            {"type": "learn", "title": "Answer five questions",
             "html": "<p>Visitors do not need every field. In the wizard, you choose.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Report Wizard</strong>. Double-click <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong>. (On a phone, tap them.) Click <strong>Next</strong>.</li><li>Leave <strong>(no groups)</strong>. Click <strong>Next</strong>.</li><li>In <strong>Sort by</strong>, choose <strong>AnimalName</strong>, A to Z. Click <strong>Next</strong>.</li>"
                     "<li>Leave <strong>Portrait</strong>. Click <strong>Next</strong>.</li><li>Type the title <strong>Meet our animals</strong> and click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Report Wizard")], "image": img("report-wizard-steps"), "base": rescue(open="Animals"),
             "after": "<p>You see the page as it looks on paper. The report is saved already. Click <strong>Close Print Preview</strong> to go back.</p>"},
            {"type": "quiz", "ask": "You want a report with 3 of the 7 fields. Which button is the quickest?", "options": ["Report Wizard", "Report", "Form Wizard", "Table Design"], "answer": 0,
             "explain": "The Report tool takes all 7 fields. In the Report Wizard you choose 3.", "pos": 1},
            {"type": "learn", "title": "A good title and a good order",
             "html": "<p>A title such as Animals does not say much. And a list with no order is hard to read. You can change both in Layout View.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the title and type <strong>Animals from low to high fee</strong>.</li><li>Click <strong>Group &amp; Sort</strong>. In <strong>Sort by</strong>, choose <strong>Fee</strong> and <strong>Smallest to Largest</strong>. Click <strong>OK</strong>.</li><li>Save the report. Then open the table. Did its order change?</li></ol>",
             "terms": [term("Report title")], "image": img("a-report-has-its-own-order"), "base": rescue(report("Animal report", "AnimalName", "Species", "Fee", title="Animals", view="layout"), keep=keep, open="Animal report"),
             "after": "<p>The table has the same order as before. Only the report is sorted. The name of the report did not change either: it is still Animal report in the Navigation Pane.</p>",
             "access": WIZ, "cheat": [{"code": "Report Wizard", "say": "You choose the fields, groups, order and title"}, {"code": "Group & Sort", "say": "Changes the groups and the order in Layout View"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "In the Report Wizard you sort this table by Age, Largest to Smallest. Which animal is at the top of the report?", "base": rescue(keep=["AnimalName", "Species", "Age"], rows=A[:4]), "options": ["Rolo", "Biscuit", "Pepper", "Misty"], "answer": 0,
             "explain": "Rolo is 7, and that is the largest age here.", "pos": 2},
            {"type": "fill", "ask": "Put the questions of the wizard in order.", "code": ["1. Which [[fields]]?", "2. Any [[groups]]?", "3. Which [[sort order]]?", "4. Portrait or landscape?", "5. What [[title]]?"], "extra": ["password", "macro"],
             "explain": "Groups come before the sort order, because the records are sorted in each group."},
            {"type": "code", "title": "Find the mistake: a list that nobody can use",
             "html": "<p>This report has the title <strong>Untitled</strong>, and its names go from <strong>Z to A</strong>. Mend it in Layout View:</p><ul><li>the title is <strong>Animals from A to Z</strong></li><li>the records are sorted by <strong>AnimalName</strong>, <strong>A to Z</strong></li></ul><p>Then <strong>save</strong> the report.</p>",
             "base": rescue(report("Name list", "AnimalName", "Species", "Age", title="Untitled", sort=[["AnimalName", "desc"]]), keep=keep, open="Name list"), "hint": "Click Layout View first. The order is in Group & Sort.",
             "checks": [titled("Animals from A to Z", "Name list"), by(("AnimalName", "AnimalName, A to Z"), name="Name list"), saved("Name list")], "solution": ["[Go to Layout View]", "Report title: Animals from A to Z", "[Sort by AnimalName]", "[Save Name list]"]},
            {"type": "code", "title": "Your turn: the oldest animals first",
             "html": "<p>Old animals often wait a long time for a home. Make a report that shows them first. Use the <strong>Report Wizard</strong>:</p><ul><li>the fields <strong>AnimalName</strong>, <strong>Age</strong> and <strong>Species</strong>, in this order</li><li>no groups</li><li>sorted by <strong>Age</strong>, <strong>Largest to Smallest</strong></li><li>the title <strong>Oldest animals first</strong></li></ul>",
             "base": rescue(keep=keep, open="Animals"), "hint": "The columns are in the order in which you choose the fields. Change the second list beside Sort by to Largest to Smallest.",
             "checks": [saved("Oldest animals first"), on_report("AnimalName", "Age", "Species", name="Oldest animals first", order=True), by((["Age", "desc"], "Age, Largest to Smallest"), name="Oldest animals first")], "solution": ["[Report Wizard: Animals; AnimalName, Age, Species; Sort = Age (desc); Portrait; Oldest animals first]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "group-records", "title": "Group Records",
        "summary": "Put records with the same value together, such as all the dogs, and choose a field that makes good groups.",
        "steps": [
            {"type": "learn", "title": "All the dogs together",
             "html": "<p>In a long list, the dogs and the cats are mixed. A report can put them in groups.</p><!--term-->"
                     "<p>Try it with the <strong>Report Wizard</strong>:</p><ol><li>Choose <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong>.</li><li>In <strong>Group on</strong>, choose <strong>Species</strong>.</li><li>Sort by <strong>AnimalName</strong>, A to Z.</li><li>Leave Portrait. Type the title <strong>Animals by species</strong> and click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Group")], "image": img("put-the-records-in-groups"), "base": rescue(keep=keep, open="Animals"),
             "after": "<p>There are four groups: Cat, Dog, Guinea pig and Rabbit. In each group, the names go from A to Z. Species is on the left now, and it is written only once for each group.</p>"},
            {"type": "quiz", "ask": "A school has a table of 300 students. Which field makes the best groups?", "options": ["Class", "StudentID", "Email", "Phone"], "answer": 0,
             "explain": "Many students are in the same class. An ID, an email and a phone number are different for each student, so each group would have only one record.", "pos": 0},
            {"type": "learn", "title": "Group a report that you have",
             "html": "<p>You do not need the wizard. You can add groups to a report in Layout View.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Right-click a species in the report and choose <strong>Group On Species</strong>. (On a phone, use <strong>Group &amp; Sort</strong>.)</li><li>Find the group header <strong>Dog</strong>. How many dogs are under it?</li><li>Now group on <strong>AnimalName</strong>. Is that a good idea?</li><li>Click <strong>Undo</strong>.</li></ol>",
             "terms": [term("Group header")], "image": img("which-field-makes-good-groups"), "base": rescue(report("Animal report", "AnimalName", "Species", "Age", title="Our animals", view="layout"), keep=keep, open="Animal report"),
             "after": "<p>There are 3 dogs. Groups by name are not helpful: every group has only one animal.</p>",
             "access": GRP, "cheat": [{"code": "Group On", "say": "Puts records with the same value together"}, {"code": "Group header", "say": "Shows the name of the group"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You make a report of this table with groups by Job. How many groups are there?", "base": base(HELPERS), "options": ["3", "6", "2", "1"], "answer": 0,
             "explain": "There are three different jobs: Dog walker, Kitchen and Shop. Each one is a group.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about groups.", "code": ["Records in a [[group]] have", "the [[same]] value in one field.", "The line above it is", "the group [[header]]."], "extra": ["different", "footer"],
             "explain": "Without groups, a report is one long list."},
            {"type": "code", "title": "Find the mistake: eight little groups",
             "html": "<p>Ben wanted to see the dogs together and the cats together. But he grouped the report by the wrong field. Now every animal has its own group.</p><p>In Layout View, change the groups to <strong>Species</strong>. Then <strong>save</strong> the report.</p>",
             "base": rescue(report("Species report", "AnimalName", "Species", "Age", title="Animals by species", group="AnimalName"), keep=keep, open="Species report"), "hint": "Click Layout View. Then click Group & Sort and choose Species in the list Group on.",
             "checks": [grouped("Species", "Species report"), on_report("Species", "AnimalName", "Age", name="Species report"), saved("Species report")], "solution": ["[Go to Layout View]", "[Group On Species]", "[Save Species report]"]},
            {"type": "code", "title": "Your turn: who does what?",
             "html": "<p>Make a report about the helpers with the <strong>Report Wizard</strong>. The table is <strong>Volunteers</strong>.</p><ul><li>the fields <strong>FirstName</strong> and <strong>Job</strong></li><li>groups by <strong>Job</strong></li><li>in each group, sorted by <strong>FirstName</strong>, A to Z</li><li>the title <strong>Volunteers by job</strong></li></ul>",
             "base": {"file": "willow-lane", "report": True, "tables": [HELPERS], "open": "Volunteers"}, "hint": "Choose both fields on the first page. The second page asks for the groups, and the third page for the order.",
             "checks": [saved("Volunteers by job"), on_report("Job", "FirstName", name="Volunteers by job"), grouped("Job", "Volunteers by job"), by(("FirstName", "FirstName, A to Z"), name="Volunteers by job")],
             "solution": ["[Report Wizard: Volunteers; FirstName, Job; Group = Job; Sort = FirstName; Portrait; Volunteers by job]"]},
        ]})

    # ---------- Lesson 5 ----------
    groups = lambda name="Fees by species", **kw: report(name, "Species", "AnimalName", "Fee", **{"title": "Fees by species", "group": "Species", "sort": [["AnimalName"]], "view": "layout", **kw})
    out.append({
        "id": "count-and-total", "title": "Count and Total",
        "summary": "Let the report count the records and add up the numbers, for each group and for the whole list.",
        "steps": [
            {"type": "learn", "title": "How many?",
             "html": "<p>How many cats are there? And how many animals in all? The report can count for you.</p><!--term--><p>Try it:</p><ol><li>Click a name in the column <strong>AnimalName</strong>.</li><li>Click <strong>Totals</strong>, and then <strong>Total AnimalName: Count Records</strong>.</li><li>Look under each group, and at the end of the report.</li></ol>",
             "terms": [term("Count Records")], "image": img("count-or-sum"), "base": rescue(groups(), keep=keep, open="Fees by species"),
             "after": "<p>There are 2 cats, 3 dogs, 1 guinea pig and 2 rabbits. That makes 8 animals.</p>"},
            {"type": "quiz", "ask": "Five people order lunch. You want to know how much money they pay all together. What do you need?", "options": ["Sum of the prices", "Count Records", "Groups by price", "Sum of the order numbers"], "answer": 0,
             "explain": "Sum adds up the prices. Count Records would only tell you that there are 5 orders.", "pos": 2},
            {"type": "learn", "title": "How much?",
             "html": "<p>Sum works only on fields with numbers or money.</p><!--term--><!--term--><!--term--><p>Try it:</p><ol><li>Click a fee in the column <strong>Fee</strong>.</li><li>Click <strong>Totals</strong>, and then <strong>Total Fee: Sum</strong>.</li><li>Find the group total for the dogs, and the grand total.</li><li>Click a name and open <strong>Totals</strong> again. Why is there no Sum?</li></ol>",
             "terms": [term("Sum"), term("Group total"), term("Grand total")], "image": img("group-totals-and-the-grand-total"), "base": rescue(groups(), keep=keep, open="Fees by species"),
             "after": "<p>The dogs cost $250 all together, and the grand total is $420. A name is text, so there is nothing to add up. To take a total away, click it again in Totals.</p>",
             "access": TOT, "cheat": [{"code": "Count Records", "say": "How many records?"}, {"code": "Sum", "say": "How much all together?"}, {"code": "Group total", "say": "Under each group"}, {"code": "Grand total", "say": "At the end of the report"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "A report of this table has groups by Species and a sum of Fee. What is the group total for the rabbits?", "base": rescue(keep=["AnimalName", "Species", "Fee"], rows=[A[2], A[3], A[4], A[7]]), "options": ["$50.00", "$25.00", "2", "$210.00"], "answer": 0,
             "explain": "Pepper and Clover are the rabbits: $25 and $25 make $50. The grand total of all four animals is $210.", "pos": 1},
            {"type": "fill", "ask": "Which word is it?", "code": ["how many records:", "[[Count]] Records", "add up the numbers:", "[[Sum]]", "for one group:", "[[group]] total", "for all the records:", "[[grand]] total"], "extra": ["Sort", "header"],
             "explain": "If a report has no groups, there is only a grand total."},
            {"type": "code", "title": "Find the mistake: 36 animals?",
             "html": "<p>The boss asks: \u201cHow many animals do we have?\u201d Omar looks at his report and says \u201c36\u201d. But there are only 8! He added up the numbers in <strong>AnimalID</strong>.</p><p>In Layout View, take away the wrong total, and add a <strong>count</strong> of the records. Then <strong>save</strong> the report.</p>",
             "base": rescue(report("How many", "AnimalID", "AnimalName", "Species", title="How many animals?", totals=[["AnimalID", "Sum"]]), keep=keep, open="How many"), "hint": "Click a number in AnimalID and click Totals. The first line takes the sum away. You can put the count on any column.",
             "checks": [total("Sum", "AnimalID", "How many", gone=True), total("Count Records", name="How many"), saved("How many")], "solution": ["[Go to Layout View]", "[Take away total AnimalID: Sum]", "[Total AnimalName: Count Records]", "[Save How many]"]},
            {"type": "code", "title": "Your turn: a report for the boss",
             "html": "<p>The boss wants to know two things about each species: <strong>how many</strong> animals there are, and <strong>how much</strong> the fees make all together.</p><p>Change this report in Layout View:</p><ol><li>Group it by <strong>Species</strong>.</li><li>Add a <strong>count</strong> of the records.</li><li>Add a <strong>sum</strong> of <strong>Fee</strong>.</li><li>Save the report.</li></ol>",
             "base": rescue(report("Boss report", "AnimalName", "Species", "Fee", title="Animals and fees", view="layout"), keep=keep, open="Boss report"), "hint": "Make the groups first. Then click a name, and Totals. Then click a fee, and Totals.",
             "checks": [grouped("Species", "Boss report"), total("Count Records", name="Boss report"), total("Sum", "Fee", "Boss report"), saved("Boss report")], "solution": ["[Group On Species]", "[Total AnimalName: Count Records]", "[Total Fee: Sum]", "[Save Boss report]"]},
        ]})

    # ---------- Lesson 6 ----------
    full = [["AnimalID", {"width": 12}], ["AnimalName", {"width": 12}], ["Species", {"width": 12}], ["Age", {"width": 12}], ["Fee", {"width": 12}], ["Arrived", {"width": 12}], ["Adopted", {"width": 12}]]
    narrow = [["AnimalName", {"width": 12}], ["Species", {"width": 6}], ["Fee", {"width": 4}], ["Arrived", {"width": 12}]]
    out.append({
        "id": "make-it-fit-the-page", "title": "Make It Fit the Page",
        "summary": "Look at the pages before you print, mend widths, turn the page, and make a PDF.",
        "steps": [
            {"type": "learn", "title": "Look before you print",
             "html": "<p>A report can look fine on the screen and bad on paper. So look at the pages first.</p><!--term--><!--term--><p>Try it:</p><ol><li>Click <strong>Print Preview</strong>. How many pages are there? What is on page 2?</li><li>Click <strong>Landscape</strong>. How many pages are there now?</li><li>Click <strong>Zoom</strong> to make the page bigger, and again to see all of it.</li></ol>",
             "terms": [term("Print Preview"), term("Portrait and landscape")], "image": img("portrait-or-landscape"), "base": rescue(report("Animal report", *full, title="Our animals"), open="Animal report"),
             "after": "<p>In portrait, the last columns do not fit, so they go on a second page. In landscape, all 7 columns fit on one page.</p>"},
            {"type": "quiz", "ask": "Page 2 of a report shows only the last column, and nothing else. What is wrong?", "options": ["The report is too wide for the page", "The report has too many records", "The printer has no ink", "The report has no title"], "answer": 0,
             "explain": "The columns are wider than the page. Make some columns narrower, or turn the page to landscape.", "pos": 0},
            {"type": "learn", "title": "Mend it, then make a PDF",
             "html": "<p>Two columns in this report are too narrow. And your friends do not have Access, so you want to send them a file that they can open.</p><!--term--><p>Try it:</p><ol><li>Look at the columns Species and Fee. What is wrong with them?</li><li>Click <strong>Layout View</strong>. Click a fee, and click <strong>Wider</strong> until you see the money. Do the same for Species.</li><li>Click <strong>Print Preview</strong>, and then <strong>PDF or XPS</strong>. Type a file name and click <strong>Publish</strong>.</li></ol>",
             "terms": [term("PDF")], "image": img("print-preview-finds-problems"), "base": rescue(report("Fee list", *narrow, title="Fees", sort=[["AnimalName"]]), open="Fee list"),
             "after": "<p>Words that do not fit are cut off. Numbers and dates that do not fit turn into <strong>####</strong>. The data is not gone: the column is only too narrow. This page does not make a real file, but Access does.</p>",
             "access": FIT, "cheat": [{"code": "Print Preview", "say": "Shows the pages as they look on paper"}, {"code": "Landscape", "say": "Turns the page on its side"}, {"code": "####", "say": "The column is too narrow for the number"}, {"code": "PDF or XPS", "say": "Makes a file that people can read without Access"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You make a PDF of a report. Then you change a fee in the table. What does the PDF show?", "options": ["The old fee", "The new fee", "####", "An empty box"], "answer": 0,
             "explain": "A PDF is like a photo: it does not change any more. Make a new PDF after you change the data.", "pos": 3},
            {"type": "fill", "ask": "What can you do?", "code": ["you see ####:", "make the column [[wider]]", "too many columns:", "turn to [[landscape]]", "no Access:", "send a [[PDF]]"], "extra": ["query", "shorter"],
             "explain": "Check Print Preview again after every change."},
            {"type": "code", "title": "Find the mistake: What does ### mean?",
             "html": "<p>This report is ready to print, or is it? The <strong>dates</strong> and the <strong>fees</strong> show only # signs, and one <strong>species</strong> is cut off.</p><p>Make these three columns wide enough. The report must still fit across <strong>one page</strong>. Then <strong>save</strong> it.</p>",
             "base": rescue(report("Arrivals", ["AnimalName", {"width": 14}], ["Species", {"width": 5}], ["Arrived", {"width": 6}], ["Fee", {"width": 3}], title="New arrivals", sort=[["Arrived"]]), open="Arrivals"), "hint": "Click Layout View, click a column, and click Wider. The line under the report tells you when it is wide enough.",
             "checks": [wide("Species", "Arrived", "Fee", name="Arrivals"), fits("Arrivals"), saved("Arrivals")], "solution": ["[Go to Layout View]", "Column Species: Width = 11", "Column Arrived: Width = 12", "Column Fee: Width = 7", "[Save Arrivals]"]},
            {"type": "code", "title": "Your turn: ready to send",
             "html": "<p>The town office wants a list of <strong>all</strong> the animals with <strong>all</strong> the fields. This report has them, but it is two pages wide.</p><ol><li>In Print Preview, turn the page so that all the columns fit across <strong>one page</strong>.</li><li><strong>Save</strong> the report.</li><li>Make a PDF with the name <strong>all-animals</strong>.</li></ol>",
             "base": rescue(report("Full list", *full, title="All the animals at Willow Lane"), open="Full list"), "hint": "Print Preview, Landscape, Save, and then PDF or XPS. Take away the old file name and type all-animals.",
             "checks": [on_report(*ALL, name="Full list"), fits("Full list"), saved("Full list"), chk("report_pdf", "There is a PDF with the name all-animals", "There should be a PDF of this report with the name all-animals. Now there is {got}.", name="all-animals", of="Full list")],
             "solution": ["[Go to Print Preview]", "[Landscape]", "[Save Full list]", "[Publish PDF: all-animals]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-8-quiz-and-project", "title": "Section 8 Quiz and Project",
        "summary": "Check what you know about reports, then make a report for a plant sale.",
        "steps": [
            {"type": "learn", "title": "Which button do I need?",
             "html": "<p>Before you start, ask yourself:</p><ul><li>Do you want <strong>all</strong> the fields? Use <strong>Report</strong>.</li><li>Do you want to <strong>choose</strong> fields and groups? Use the <strong>Report Wizard</strong>.</li><li>Do you want to <strong>change</strong> widths, headings, groups or totals? Use <strong>Layout View</strong>.</li><li>Do you want to <strong>see the pages</strong>? Use <strong>Print Preview</strong>.</li></ul>",
             "image": img("which-report-button-do-i-need"), "base": rescue(open="Animals"), "after": "<p>Try each button once here before you start the quiz.</p>"},
            {"type": "quiz", "ask": "What is the record source of a report?", "options": ["The table or query with its data", "The person who made it", "The title at the top", "The printer it uses"], "answer": 0, "explain": "The report reads its data from the record source each time you open it.", "pos": 1},
            {"type": "quiz", "ask": "You see a wrong price in a report. Where do you mend it?", "options": ["In the table", "In Report View", "In Print Preview", "In the PDF"], "answer": 0, "explain": "The data is in the table. Open the report again to see the right price.", "pos": 3},
            {"type": "quiz", "ask": "Sorting a report also changes the order of the records in the table.", "options": ["True", "False"], "answer": 1, "explain": "False. A report has its own order."},
            {"type": "quiz", "ask": "A shop has a table of 500 sales. Which field makes good groups?", "options": ["Month", "SaleID", "ReceiptNumber", "ExactTime"], "answer": 0, "explain": "Many sales are in the same month. The other three are different for each sale.", "pos": 0},
            {"type": "quiz", "ask": "Which total tells you how many records are in each group?", "options": ["Count Records", "Sum", "Average", "Max"], "answer": 0, "explain": "Count Records counts. Sum adds up the numbers in a field.", "pos": 2},
            {"type": "quiz", "ask": "A column shows #### where a date should be. What does that mean?", "options": ["The column is too narrow", "The date is wrong", "The record is deleted", "The field is empty"], "answer": 0, "explain": "The date is fine. Make the column wider in Layout View.", "pos": 1},
            {"type": "quiz", "ask": "Your aunt does not have Access. How can she read your report?", "options": ["Send her a PDF", "Send her the .accdb file", "Send her the query", "She cannot read it"], "answer": 0, "explain": "A PDF opens on almost every phone, tablet and computer.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["see the pages: Print [[Preview]]", "a tall page: [[portrait]]", "total for one group:", "[[group]] total", "total at the end:", "[[grand]] total"], "extra": ["Layout", "landscape"], "explain": "To save the report after a change, press Ctrl + S."},
            {"type": "code", "project": True, "title": "Project: Plant sale report",
             "html": "<p>A school garden club sold plants on two days. The head teacher wants one neat page: what did they sell, and how much money did they make? The sales are in the table <strong>Sales</strong>.</p>"
                     "<ol><li>Use the <strong>Report Wizard</strong> with the fields <strong>PlantType</strong>, <strong>Plant</strong>, <strong>SaleDate</strong>, <strong>Pots</strong> and <strong>Amount</strong>. Group on <strong>PlantType</strong>, and sort by <strong>Plant</strong>, A to Z. Leave Portrait. The title is <strong>Plant sale report</strong>.</li>"
                     "<li>In Layout View, change the heading SaleDate to <strong>Date</strong> and the heading Amount to <strong>Money</strong>.</li><li>Add a <strong>count</strong> of the sales.</li><li>Add a <strong>sum</strong> of <strong>Amount</strong>.</li>"
                     "<li>Look at the grand total of the money. If you see # signs, make the column wider. All the columns must still fit across one page.</li><li><strong>Save</strong> the report.</li><li>Make a PDF with the name <strong>plant-sale</strong>.</li></ol>",
             "base": {"file": "garden-club", "report": True, "tables": [SALES], "open": "Sales"},
             "hint": "Do the wizard first, and click Close Print Preview and Layout View after it. For the count, click a plant and then Totals. Make the PDF last, after you save.",
             "checks": [saved("Plant sale report"), on_report("PlantType", "Plant", "SaleDate", "Pots", "Amount", name="Plant sale report"), grouped("PlantType", "Plant sale report"), by(("Plant", "Plant, A to Z"), name="Plant sale report"), titled("Plant sale report", "Plant sale report"),
                        headed({"SaleDate": "Date", "Amount": "Money"}, "Plant sale report"), total("Count Records", name="Plant sale report"), total("Sum", "Amount", "Plant sale report"), wide("PlantType", "Plant", "SaleDate", "Pots", "Amount", name="Plant sale report"), fits("Plant sale report"),
                        chk("report_pdf", "There is a PDF with the name plant-sale", "There should be a PDF of this report with the name plant-sale. Now there is {got}.", name="plant-sale", of="Plant sale report")],
             "solution": ["[Report Wizard: Sales; PlantType, Plant, SaleDate, Pots, Amount; Group = PlantType; Sort = Plant; Portrait; Plant sale report]", "[Go to Layout View]", "Column SaleDate: Heading = Date", "Column Amount: Heading = Money", "[Total Plant: Count Records]", "[Total Amount: Sum]",
                          "Column Amount: Width = 8", "[Save Plant sale report]", "[Go to Print Preview]", "[Publish PDF: plant-sale]"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now make the same report in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-plant-sale</strong>.</p>"
                     "<p><strong>Part 1: the wizard</strong></p><ol><li>Click the table <strong>Sales</strong> once. Choose <strong>Create</strong> &gt; <strong>Report Wizard</strong>.</li><li>Choose <strong>PlantType</strong>, <strong>Plant</strong>, <strong>SaleDate</strong>, <strong>Pots</strong> and <strong>Amount</strong>.</li><li>Make groups by <strong>PlantType</strong>, and sort by <strong>Plant</strong>.</li><li>Leave the layout and Portrait. Type the title <strong>Plant sale report</strong> and click <strong>Finish</strong>.</li></ol>"
                     "<p><strong>Part 2: headings and totals</strong></p><ol><li>Click <strong>Close Print Preview</strong>. Choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Layout View</strong>.</li><li>Double-click the headings and type <strong>Date</strong> and <strong>Money</strong>.</li><li>Right-click a plant, point to <strong>Total</strong>, and choose <strong>Count Records</strong>.</li><li>Right-click an amount, point to <strong>Total</strong>, and choose <strong>Sum</strong>.</li><li>Make every column wide enough. Drag its right edge.</li><li>Save the report.</li></ol>"
                     "<p><strong>Part 3: the page</strong></p><ol><li>Right-click the report in the Navigation Pane and choose <strong>Print Preview</strong>. Check every page.</li><li>Close Print Preview. Choose <strong>External Data</strong> &gt; <strong>PDF or XPS</strong>. Type the name <strong>plant-sale</strong> and click <strong>Publish</strong>.</li><li>Open your PDF. Is the grand total $119.00?</li></ol>"
                     "<p>The model answer is a PDF. It shows the finished report. Your colours, and the lines in the report, can be different.</p>"},
        ]})
    return out


SF = [["SaleID", "auto"], ["SaleDate", "date"], ["Plant", "text"], ["PlantType", "text"], ["Pots", "number"], ["Amount", "money"]]
SALES = table("Sales", SF, [1, "2026-05-16", "Lavender", "Flower", 3, 13.5], [2, "2026-05-16", "Tomato", "Vegetable", 6, 12], [3, "2026-05-16", "Basil", "Herb", 4, 8], [4, "2026-05-16", "Strawberry", "Fruit", 5, 15], [5, "2026-05-16", "Mint", "Herb", 2, 5], [6, "2026-05-17", "Marigold", "Flower", 8, 16],
              [7, "2026-05-17", "Courgette", "Vegetable", 2, 5], [8, "2026-05-17", "Rosemary", "Herb", 3, 10.5], [9, "2026-05-17", "Thyme", "Herb", 1, 2.5], [10, "2026-05-17", "Sunflower", "Flower", 4, 8], [11, "2026-05-17", "Pepper", "Vegetable", 3, 9.5], [12, "2026-05-17", "Raspberry", "Fruit", 2, 14])
SALE_REPORT = report("Plant sale report", ["PlantType", {"width": 12}], ["Plant", {"width": 14}], ["SaleDate", {"label": "Date", "width": 13}], ["Pots", {"width": 6}], ["Amount", {"label": "Money", "width": 10}], of="Sales", title="Plant sale report", group="PlantType", sort=[["Plant"]], totals=[["Plant", "Count Records"], ["Amount", "Sum"]])

if __name__ == "__main__":
    data = lessons()
    (PC / "section-8.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-8.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
