"""Builds content/access-course/notes-10.json (Access Basic, Section 10 notes). Run: python3 scripts/make_access_notes10.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished database; scripts/test_access_tasks.js compares them."""
import json

import make_access_section7 as F
import make_access_section8 as R
from make_access_section1 import PC, img, table
from make_access_section10 import BACKUP, BUILD, PLAN, REM, T
from make_access_section9 import QRY


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do, solution):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, "do": do, "solution": solution}


# A made-up film club
FF = [["FilmID", "auto"], ["FilmName", "text"], ["Minutes", "number"], ["Kind", "text"]]
FILMS = [[1, "The Paper Boat", 88, "Family"], [2, "Night Train North", 112, "Mystery"], [3, "Two Left Boots", 95, "Comedy"], [4, "The Quiet Robot", 104, "Family"], [5, "Lost in the Attic", 79, "Comedy"]]
KF = [["TicketID", "auto"], ["FilmID", "number"], ["Guest", "text"], ["ShowDate", "date"], ["Paid", "yesno"]]
TICKETS = [[1, 1, "Ada Moss", "2026-09-04", True], [2, 3, "Leo Park", "2026-09-11", False], [3, 1, "Tia Lane", "2026-09-04", True], [4, 4, "Max Hill", "2026-09-18", True], [5, 3, "Ada Moss", "2026-09-11", True], [6, 1, "Rob Finch", "2026-09-04", False]]
LINK = ["Films", "FilmID", "Tickets", "FilmID", True]
MIN = {"rule": "Between 1 And 240", "message": "Type 1 to 240 minutes."}
PF = [["PlanID", "auto"], ["FieldName", "text"], ["DataType", "text"], ["InTable", "text"]]
P = [[1, "FilmID", "AutoNumber", "Films"], [2, "FilmName", "Short Text", "Films"], [3, "Minutes", "Number", "Films"], [4, "TicketID", "AutoNumber", "Tickets"], [5, "FilmID", "Number", "Tickets"], [6, "Guest", "Short Text", "Tickets"], [7, "Paid", "Yes/No", "Tickets"]]


def films(rows=FILMS, **extra):   # extra: settings of a field, such as Minutes={...}
    return table("Films", [[*f, extra[f[0]]] if f[0] in extra else f for f in FF], *rows)


def tickets(rows=TICKETS):
    return table("Tickets", KF, *rows)


def plan(rows=P):
    return {"file": "film-club", "tables": [table("Plan", PF, *rows)]}


def one(*tables, **kw):
    return {"file": "film-club", "tables": list(tables), **kw}


def club(*tables, **kw):
    return {"file": "film-club", "tables": list(tables or (films(), tickets())), "relate": True, "relations": [LINK], "open": "", **kw}


def q(name, *grid, of="Films", **kw):
    return {"name": name, "of": of, "grid": [list(g) for g in grid], **kw}


K = {"table": "Tickets"}
GUESTS = q("Guest list", ["FilmName", {"sort": "Ascending"}], ["Guest", K], of=["Films", "Tickets"])
C = []
C.append({
    "id": "plan-your-database", "lesson": "plan-your-database", "title": "Plan your database",
    "intro": "<p>A good database starts on paper. First write down its <strong>purpose</strong>: what it is for, and who will use it. Then write down the questions that people will ask.</p><p>Each question shows you a field. If nobody ever asks for a fact, you do not need it.</p><p>These notes use a small film club that sells tickets.</p>",
    "terms": terms("Purpose", "Database plan"),
    "steps": ["Write the purpose in one sentence.", "Write down three to five questions.", "Make a table for each kind of thing, such as films and tickets.", "For each table, write down the fields and their data types.", "Mark the primary key of each table, and the foreign key on the many side."],
    "access": PLAN, "images": [img("from-a-question-to-a-field"), img("a-database-plan")],
    "example": {"title": "The plan of the film club", "intro": "<p>This plan has two tables. Look for the foreign key.</p>", "base": plan(),
                "explain": ["FilmID is there twice: an AutoNumber in Films, and a Number in Tickets.", "One film has many tickets, so the foreign key is in Tickets.", "Guest and Paid are facts about a ticket, not about a film."]},
    "mistakes": [{"wrong": "Making tables before you know the questions", "why": "You forget fields, and have to add them to every record later.", "right": "First the purpose and the questions, then the fields"}, {"wrong": "Keeping facts that nobody needs", "why": "It takes time to type them, and facts about people should be kept safe.", "right": "Only the facts that answer a question"}],
    "practice": [
        task("Easy", "The wrong table", "<p>In this plan, <strong>Guest</strong> is in the table Films. But one film has many guests. Mend the plan.</p>", plan([[*r[:3], "Films"] if r[1] == "Guest" else r for r in P]), "<p>Guest belongs in Tickets, because each ticket is for one guest.</p>", ["Record 6 (Guest): InTable = Tickets"], plan()),
        task("Medium", "A question with no field", "<p>People ask: <strong>On which day is my ticket for?</strong> The plan has no field for this. Add the field <strong>ShowDate</strong> with the data type <strong>Date/Time</strong> to the table <strong>Tickets</strong>.</p>", plan(), "<p>Now the plan can answer the question. A question with no field shows you what is missing.</p>", ["New record: FieldName = ShowDate, DataType = Date/Time, InTable = Tickets"], plan(P + [[8, "ShowDate", "Date/Time", "Tickets"]]))],
    "remember": REM[1]})
C.append({
    "id": "build-the-tables", "lesson": "build-the-tables", "title": "Build the tables",
    "intro": "<p>Build in this order: the tables, the rules, the relationship. Then type a little <strong>test data</strong>, and only after that the real records.</p><p>A rule needs two tests. A good value must go in, and a bad value must be stopped.</p>",
    "terms": terms("Test data"),
    "steps": ["Make each table in Design View, with its primary key.", "Set the rules: required fields, lists, validation rules and messages.", "Close the tables, and link them with referential integrity.", "Type a few test records with good and bad values.", "Delete the test records, and type the real ones."],
    "access": BUILD, "images": [img("build-in-this-order"), img("test-a-rule")],
    "example": {"title": "Test the rule", "intro": "<p>The rule for Minutes is <strong>Between 1 And 240</strong>. Change the Minutes of The Paper Boat to <strong>880</strong>, and press <kbd>Enter</kbd>. Then press <kbd>Esc</kbd>.</p>", "base": one(films(Minutes=MIN), rules=True),
                "explain": ["880 is more than 240, so Access stops it and shows the message.", "Esc brings the old value back.", "A film of 89 minutes would pass, even if it is not true. A rule cannot find every mistake."]},
    "mistakes": [{"wrong": "Testing only with good values", "why": "Then you do not know if the rule stops anything.", "right": "One good value and one bad value"}, {"wrong": "Forgetting the test records", "why": "They come up later in your queries and reports.", "right": "Delete them when the test is finished"}],
    "practice": [
        task("Easy", "Clean up after the test", "<p>The test is finished, but the test record is still there. Delete the film <strong>Test Film</strong>.</p>", one(films(FILMS + [[6, "Test Film", 1, "Comedy"]])), "<p>Only the five real films are left.</p>", ["Delete record 6"], one(films())),
        task("Medium", "A rule for the minutes", "<p>The table Films has no rules. In Design View, give <strong>Minutes</strong> the Validation Rule <strong>Between 1 And 240</strong> and the Validation Text <strong>Type 1 to 240 minutes.</strong> Save the table.</p>", one(films(), design=True, rules=True), "<p>Test it: 240 goes in, and 241 is stopped.</p>", ["[Open Films in Design View]", "Field Minutes: Validation Rule = Between 1 And 240, Validation Text = Type 1 to 240 minutes.", "[Save Films]"], one(films(Minutes=MIN), design=True, rules=True))],
    "remember": REM[2]})
C.append({
    "id": "ask-questions", "lesson": "ask-questions", "title": "Ask questions",
    "intro": "<p>Tables are full of data. A query turns it into <strong>information</strong>, because it answers a question.</p><p>Every query gives a result, also when the criteria are wrong. So work out the <strong>expected result</strong> yourself, and compare.</p>",
    "terms": terms("Information", "Expected result"),
    "steps": ["Say the question in words.", "Find the tables and fields that you need.", "Choose the criteria and the sort order.", "Count the records in the table yourself.", "Run the query and compare. Then save it."],
    "access": QRY, "images": [img("data-or-information"), img("work-out-the-answer-first")],
    "example": {"title": "Which films are longer than 100 minutes?", "intro": "<p>First count them in the table <strong>Films</strong>. Then open the query <strong>Long films</strong>.</p>", "base": club(query=True, queries=[q("Long films", ["FilmName"], ["Minutes", {"criteria": ">100"}])], open="Films"),
                "explain": ["You count 2: Night Train North with 112 and The Quiet Robot with 104.", "The query finds the same 2 films.", "The criteria are >100, so a film of exactly 100 minutes would not be there."]},
    "mistakes": [{"wrong": "Trusting a result because it looks neat", "why": "A query with the wrong criteria looks just as neat.", "right": "Compare it with your expected result"}, {"wrong": "Adding both tables when you need only one", "why": "Then films with no tickets are missing from the result.", "right": "Only the tables that the question needs"}],
    "practice": [
        task("Easy", "Short films", "<p>Which films are shorter than <strong>90</strong> minutes? Show <strong>FilmName</strong> and <strong>Minutes</strong>. Save the query as <strong>Short films</strong>.</p>", club(query=True), "<p>There are 2: The Paper Boat and Lost in the Attic.</p>", ["[Create a query in Design View]", "[Add table Films]", "[Add field FilmName]", "[Add field Minutes]", "Column Minutes: Criteria = <90", "[Save Query1 as Short films]"], club(query=True, queries=[q("Short films", ["FilmName"], ["Minutes", {"criteria": "<90"}])])),
        task("Medium", "Who has not paid?", "<p>Which guests have not paid, and for which film? Use both tables. Show <strong>FilmName</strong> and <strong>Guest</strong>. Use <strong>Paid</strong> for the criteria, but do not show it. Save the query as <strong>Not paid</strong>.</p>", club(query=True), "<p>Leo Park has not paid for Two Left Boots, and Rob Finch has not paid for The Paper Boat.</p>",
             ["[Create a query in Design View]", "[Add table Films]", "[Add table Tickets]", "[Add field FilmName]", "[Add field Guest]", "[Add field Paid]", "Column Paid: Criteria = No, Show = No", "[Save Query1 as Not paid]"], club(query=True, queries=[q("Not paid", ["FilmName"], ["Guest", K], ["Paid", {**K, "criteria": "No", "show": False}], of=["Films", "Tickets"])]))],
    "remember": REM[3]})
C.append({
    "id": "make-a-form-and-a-report-and-back-up", "lesson": "make-a-form-and-a-report-and-back-up", "title": "Make a form and a report, and back up",
    "intro": "<p>A form is for typing, and a report is for reading. Go through a <strong>checklist</strong> before other people use them.</p><p>Then make a backup of the whole file. If the file is lost or damaged, you can restore it.</p>",
    "terms": terms("Checklist", "Back Up Database", "Restore"),
    "steps": ["Make a form for the table where people add records.", "Make a report from a query, with a sort order and a count.", "Go through your checklist: title, whole words, order, count, page.", "Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Back Up Database</strong>, and click <strong>Save As</strong>.", "Keep the backup in another place."],
    "access": BACKUP, "images": [img("check-before-you-share"), img("back-up-and-restore")],
    "example": {"title": "Check this report", "intro": "<p>This is the guest list of the film club. Go through the checklist. Is everything right?</p>", "base": club(query=True, report=True, queries=[GUESTS], reports=[R.report("Guests", "FilmName", "Guest", of="Guest list", title="Guest list", sort=[["FilmName"]], totals=[["Guest", "Count Records"]])], open="Guests"),
                "explain": ["The title is clear, and you can read every word.", "The films are in order from A to Z, and the count is 6.", "The report gets its data from the query, so a new ticket comes in the list by itself."]},
    "mistakes": [{"wrong": "A backup in the same folder of the same computer", "why": "If the computer breaks, you lose both files.", "right": "A USB drive, or a different computer"}, {"wrong": "Making only one backup, a long time ago", "why": "It does not have the records that you typed after that.", "right": "Back up often, for example every week"}],
    "practice": [
        task("Easy", "A form for tickets", "<p>Use the <strong>Form Wizard</strong> with the table <strong>Tickets</strong>. Take <strong>FilmID</strong>, <strong>Guest</strong>, <strong>ShowDate</strong> and <strong>Paid</strong>, <strong>Columnar</strong>. The title is <strong>Ticket form</strong>.</p>", club(form=True), "<p>TicketID is not on the form, because Access fills it in.</p>", ["[Form Wizard: Tickets; FilmID, Guest, ShowDate, Paid; Columnar; Ticket form]"], club(form=True, forms=[F.form("Ticket form", "FilmID", "Guest", "ShowDate", "Paid", of="Tickets", title="Ticket form", layout="columnar")])),
        task("Medium", "A report with a count", "<p>Use the <strong>Report Wizard</strong> with the query <strong>Guest list</strong>. Take both fields and sort by <strong>FilmName</strong>. The title is <strong>Guests</strong>. Then add a <strong>count</strong> of the column <strong>Guest</strong>, and save.</p>", club(query=True, report=True, queries=[GUESTS]), "<p>The count is 6. It is the number of tickets, not the number of people: Ada Moss has two tickets.</p>", ["[Report Wizard: Guest list; FilmName, Guest; Sort = FilmName; Portrait; Guests]", "[Go to Layout View]", "[Total Guest: Count Records]", "[Save Guests]"],
             club(query=True, report=True, queries=[GUESTS], reports=[R.report("Guests", ["FilmName", {"width": 15}], ["Guest", {"width": 9}], of="Guest list", title="Guests", sort=[["FilmName"]], totals=[["Guest", "Count Records"]])]))],
    "remember": REM[4]})

if __name__ == "__main__":
    (PC / "notes-10.json").write_text(json.dumps({
        "title": "Section 10 Notes: Final Project",
        "summary": "Detailed notes for Access Basic Section 10: plan a database, build and test the tables, ask questions, make a form and a report, and back up, with diagrams, databases to try and practice tasks.",
        "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote notes-10.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
