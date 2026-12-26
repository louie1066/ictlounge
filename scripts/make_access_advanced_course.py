"""Builds content/access-advanced/course.json and the section pictures (Access Advanced). Run: python3 scripts/make_access_advanced_course.py
A section is on the page when its section-N.json is there, and its notes when notes-N.json is there. Add its picture in PICS and its practice files in PRACTICE."""
import json

from access_advanced_lib import AC, AMBER, BLUE, GREEN, INK, LINE, PALE, PC, arrow, box, ent, foot, grid, picture, rect, text


def tick(x, y):
    return [rect(x, y, 22, 22, AC, AC, 2, 4), f'<path d="M{x + 5} {y + 11}l5 5l8 -10" fill="none" stroke="#ffffff" stroke-width="3"/>']


PICS = {   # section: (file name, alt text, what is drawn). 480 x 340, text 16 or larger
    1: ("section-1-erd", "Three round boxes. Members and Sessions each have a line with a crow's foot at Bookings", [*ent(14, 40, 140, "Members", ["MemberID", "Last_Name"], size=18), *ent(326, 40, 140, "Sessions", ["SessionID", "Room"], size=18), *ent(170, 190, 140, "Bookings", ["MemberID", "SessionID", "Paid"], size=18),
        '<path d="M84 148V250H170M396 148V250H310" fill="none" stroke="#1f2937" stroke-width="3.5"/>', *foot(84, 148, 84, 190, "1", "x")[1:2], *foot(396, 148, 396, 190, "1", "x")[1:2], *foot(140, 250, 170, 250, "x", "M")[2:], *foot(340, 250, 310, 250, "x", "M")[2:]]),
    2: ("section-2-normalisation", "One big table is split into three small tables, with the steps 1NF, 2NF and 3NF", [rect(30, 30, 420, 74, "#f1f3f5", "#7b8794", 2, 6), text(240, 76, "one big table", 26, bold=True), *[x for k, n in enumerate(["1NF", "2NF", "3NF"]) for x in (arrow(f"M{100 + k * 140} 110V150"), text(140 + k * 140, 140, n, 22, bold=True, fill=AC))],
        *[x for k, n in enumerate(["Members", "Bookings", "Sessions"]) for x in ent(20 + k * 153, 170, 134, n, ["key", "facts"], round_=False, size=18)]]),
    3: ("section-3-dictionary", "A data dictionary with field names, data types and sizes, and a tick for a table that is built from it", [*grid(20, 24, [150, 150, 70, 70], [["Field name", "Data type", "Size", "Key"], ["MemberID", "Text", "5", "PK"], ["Joined", "Date/Time", "", ""], ["Fee", "Currency", "", ""], ["Paid", "Boolean", "", ""]], 38, 19), arrow("M240 222V256"), box(110, 264, 260, 56, (PALE, AC), 8, 3), text(228, 300, "Table built", 24, bold=True), *tick(320, 281)]),
    4: ("section-4-parameters", "A box Enter Parameter Value asks for the town. Under it is the criteria with a question in square brackets", [box(70, 20, 340, 176, ("#ffffff", AC), 8, 3), rect(70, 20, 340, 42, AC, AC, 3, 8), text(88, 48, "Enter Parameter Value", 20, "start", "#ffffff", True), text(92, 98, "Enter the town", 21, "start"), rect(92, 112, 296, 36, "#ffffff", LINE, 2, 4), text(104, 137, "Fenwick", 21, "start"), text(330, 180, "OK", 20, bold=True), box(20, 226, 440, 84, (PALE, AC), 10, 3), text(240, 260, "Criteria under Town:", 20), text(240, 292, "[Enter the town]", 25, bold=True)]),
    5: ("section-5-crosstab", "A crosstab: categories down the side, months across the top and the number of people where they meet", [*grid(28, 40, [150, 90, 90, 90], [["Category", "Jan", "Feb", "Mar"], ["Electronics", "4", "3", "2"], ["Metal", "", "2", ""], ["Wood", "3", "4", "3"]], 52, 23, {(1, 1): "#dcfce7", (1, 2): "#dcfce7", (1, 3): "#dcfce7"}, (1, 2, 3)), text(240, 296, "rows and columns meet", 23, bold=True)]),
    6: ("section-6-action-queries", "Four boxes: make table, append, update and delete, with a warning sign", [*[x for k, (a, b) in enumerate([("Make Table", "a new table"), ("Append", "add records"), ("Update", "new values"), ("Delete", "take records out")]) for x in (box(20 + k % 2 * 226, 20 + k // 2 * 110, 212, 92, (PALE, AC), 10, 3), text(126 + k % 2 * 226, 60 + k // 2 * 110, a, 25, bold=True), text(126 + k % 2 * 226, 92 + k // 2 * 110, b, 20))], f'<path d="M90 316L118 262L146 316z" fill="#fde68a" stroke="#b45309" stroke-width="4" stroke-linejoin="round"/>', text(118, 308, "!", 30, bold=True), text(290, 300, "Back up first", 25, bold=True)]),
    7: ("section-7-grouped-reports", "A report with a heading for each category, its records and a total under each group", [rect(80, 10, 320, 320, "#ffffff", LINE, 3, 4), text(240, 44, "Workshops by category", 21, fill=AC, bold=True), *[x for k, (g, a, b, p, q, t) in enumerate([("Electronics", "First robot", "Light box", "30.00", "18.00", "48.00"), ("Wood", "Make a stool", "Spoon carving", "24.00", "12.00", "36.00")]) for x in (rect(94, 60 + k * 132, 292, 30, PALE, PALE), text(104, 82 + k * 132, g, 19, "start", bold=True), text(120, 114 + k * 132, a, 18, "start"), text(376, 114 + k * 132, p, 18, "end"), text(120, 140 + k * 132, b, 18, "start"), text(376, 140 + k * 132, q, 18, "end"), f'<path d="M296 150V150M290 {150 + k * 132}H380" stroke="{INK}" stroke-width="2"/>', text(120, 172 + k * 132, "Total", 18, "start", bold=True), text(376, 172 + k * 132, t, 18, "end", bold=True))]]),
    8: ("section-8-subform", "A form for one member with a small table of bookings in it, and a menu with three buttons beside it", [rect(16, 20, 290, 300, "#ffffff", LINE, 3, 8), rect(16, 20, 290, 42, AC, AC, 3, 8), text(32, 48, "Member M101", 21, "start", "#ffffff", True), text(32, 94, "Name", 19, "start", bold=True), rect(110, 74, 180, 30, "#ffffff", LINE, 2, 4), text(120, 95, "Asha Bell", 18, "start"), *grid(32, 130, [90, 110, 58], [["Session", "Date", "Paid"], ["S201", "9-Jan", "Yes"], ["S203", "23-Jan", "Yes"], ["S206", "20-Feb", "Yes"]], 36, 18), text(160, 304, "subform", 19),
        *[x for k, n in enumerate(["Members", "Report", "Exit"]) for x in (box(328, 60 + k * 78, 136, 56, (AC, AC), 8, 2), text(396, 95 + k * 78, n, 21, fill="#ffffff", bold=True))]]),
    9: ("section-9-files", "Files and database kinds: a page with an index beside a list of records", [rect(24, 30, 150, 250, PALE, AC, 3, 6), text(99, 62, "Index", 23, bold=True), *[text(40, 104 + k * 44, n, 20, "start") for k, n in enumerate(["A \u2192 1", "F \u2192 40", "M \u2192 85", "S \u2192 120"])], arrow("M180 148H250"), *grid(260, 60, [70, 126], [["40", "Farah"], ["41", "Finn"], ["42", "Freya"], ["43", "Grace"], ["44", "Hugo"]], 40, 20, {0: "#dcfce7"}), text(240, 320, "Go near it, then read on", 21, bold=True)]),
    10: ("section-10-practice-papers", "An exam paper with ticks beside the stages, a clock and a certificate", [rect(30, 20, 250, 300, "#ffffff", LINE, 3, 6), text(50, 60, "Paper 2: Databases", 21, "start", AC, True), *[x for k, n in enumerate(["ERD", "3NF", "Build", "Queries", "Report"]) for x in (*tick(50, 86 + k * 44), text(86, 104 + k * 44, n, 20, "start"))],
        f'<circle cx="380" cy="90" r="58" fill="{PALE}" stroke="{AC}" stroke-width="5"/><path d="M380 52V90L406 108" fill="none" stroke="{AC}" stroke-width="6" stroke-linecap="round"/>', box(306, 190, 150, 110, AMBER, 8, 3), text(381, 232, "Certificate", 22, bold=True), text(381, 274, "\u2605", 34, fill="#b45309")]),
}
PRACTICE = {   # the practice files of a section. The files of paper 1 and 2 are in "more"
    1: {"answer": "section-1-model-answer.pdf", "text": "Draw both ERDs of the exam task on paper or in Word, and compare them with the model answer."},
    2: {"file": "section-2-practice.csv", "answer": "section-2-model-answer.accdb", "text": "Open the file, find the four tables of the exam task, and build them in Access. The model answer has the finished tables."},
    3: {"file": "section-3-practice.accdb", "data": "section-3-practice.csv", "answer": "section-3-model-answer.accdb", "text": "The database has the table Potters, and the text file has the pots. Build the table Pots from its data dictionary, and link the two. Compare your Design View with the model answer."},
    4: {"file": "section-4-practice.accdb", "answer": "section-4-model-answer.pdf", "text": "Make the queries of the exam task."},
    5: {"file": "section-5-practice.accdb", "answer": "section-5-model-answer.pdf", "text": "Make the queries of the exam task. For part 3, first make the query Average by scale: Scale with Group By, and Average_Worth: [Worth] with Avg."},
    6: {"file": "section-6-practice.accdb", "answer": "section-6-model-answer.accdb", "text": "Make a copy of the file first. Then make and run the queries of the exam task. The model answer shows the tables after all four."},
    7: {"file": "section-7-practice.accdb", "answer": "section-7-model-answer.pdf", "text": "First make the query Works for sale. Its design is in the model answer. Then make the report of the exam task and export it as an .rtf file."},
    8: {"file": "section-8-practice.accdb", "answer": "section-8-model-answer.pdf", "text": "Make the form with its subform, a simple report called Show list, and the switchboard."},
    10: {"name": "Paper 1: Foxglove Flower Farm", "file": "section-10-paper-1-practice.accdb", "data": "section-10-flowers.csv", "answer": "section-10-paper-1-model-answer.accdb", "answer2": "section-10-model-answer.pdf", "text": "Do all the parts of Paper 1 in this file, and import the text file in part 3. The PDF has the answers for both papers.",
         "more": [{"name": "Paper 2: Snow Globe Workshop", "file": "section-10-paper-2-practice.accdb", "data": "section-10-jobs.csv", "answer": "section-10-paper-2-model-answer.accdb", "answer2": "section-10-model-answer.pdf", "text": "Do all the parts of Paper 2 in this file. Import the text file in part 2, and link all four tables before part 3."}]},
}
SECTIONS = [
    ("Design with ERDs", "Find the entities, choose the links and draw conceptual, logical and physical ERDs."),
    ("Normalisation", "Take one big table to first, second and third normal form."),
    ("Data Dictionary and Build", "Plan every field, then build tables with input masks, validation, keys and links."),
    ("Queries That Ask, and Smarter Calculations", "Ask for a value when the query runs, and calculate with text, dates and decisions."),
    ("Summary, Crosstab and Nested Queries", "Total groups, make a crosstab, use a query in a query and find duplicates."),
    ("Queries That Change Data", "Make tables, append, update and delete, and keep the data safe."),
    ("Grouped Reports and Exports", "Group headers, totals for each group, titles that change, and files to export."),
    ("Forms, Subforms and Menus", "Forms with calculations, buttons and a subform, and a menu to open them."),
    ("Files and Database Systems", "The theory for Paper 1: file formats, file access, kinds of database and MIS."),
    ("Practice Papers", "Two exam-style papers, a final quiz and a certificate."),
]
course = {
    "title": "Access for A-Level IT: Design and Build Databases",
    "page_title": "Access for A-Level IT 9626: Free Database Course",
    "intro": "Learn the database topic of Cambridge International AS & A Level IT (9626). Design, build and search databases right here in your browser, with instant checks, then try each section in Access with a practice file.",
    "description": "A free course for the A-Level IT 9626 database topic: ERDs, normalisation, data dictionaries, parameter, crosstab and action queries, subforms and menus.",
    "level": "Advanced",
    "teaches": "Microsoft Access for A-Level IT: ERDs, normalisation to 3NF, data dictionaries, input masks, parameter queries, totals and crosstab queries, action queries, grouped reports, subforms and switchboards",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "You should know linked tables, queries, calculated fields and reports, as taught in <a href=\"../access-igcse/index.html\">Access Intermediate</a>. The lessons use Microsoft 365 Access for Windows, but you can do them without it. "
              "For pivot tables, which the exam can ask for too, see <a href=\"../excel-advanced/index.html#section-7\">Excel Advanced, Section 7</a>.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps.",
        "<strong>Practise:</strong> each task gives you a design board or a database to work in. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>In Access:</strong> red <strong>In Access</strong> boxes show where to click. Most sections have practice files to try in Access.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "next_course": {"href": "../access-expert/index.html", "label": "Next: Access Expert", "also": {"href": "../sql-course/index.html", "label": "Or go to SQL Basic"}},
    "should_know": {"intro": "This course builds on Access Intermediate. You should be able to:", "items": [
        {"text": "import a file, and set data types and a primary key;", "link": "Access Intermediate, Sections 1 and 2", "href": "../access-igcse/index.html#section-1"},
        {"text": "link tables, and search with AND, OR and wildcards;", "link": "Access Intermediate, Sections 3 and 4", "href": "../access-igcse/index.html#section-3"},
        {"text": "make a calculated field, a report and a form.", "link": "Access Intermediate, Sections 5 to 8", "href": "../access-igcse/index.html#section-5"}]},
    "selfcheck": {"intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the Access Intermediate lessons that teach it.", "questions": []},
    "sections": [],
}
Q = [("What does a foreign key hold?", ["The primary key of a record in another table", "The password of the database", "The name of the table", "The number of records"], "Foreign keys", 3),
     ("Which setting stops a foreign key that has no match?", ["Enforce Referential Integrity", "Limit to List", "Decimal Places", "First Row Contains Field Names"], "Referential integrity", 3),
     ("Which criterion finds names that start with B?", ['Like "B*"', 'Like "*B"', '="B"', '>"B"'], "Wildcards", 4),
     ("You need Town Fenwick OR Town Ottery, and in both cases Paid Yes. Where does Yes go?", ["On both rows, Criteria and or", "On the first row only", "In the row Sort", "In the name of the field"], "AND with OR", 4),
     ("Which one is a correct calculated field?", ["Total: [Fee]*[People]", "Total = Fee * People", "[Fee]*[People]: Total", "=[Fee]x[People]"], "Calculated fields", 5),
     ("Where does a total for the whole report go?", ["In the report footer", "In the page header", "In the title", "In the detail"], "Report sections", 6),
     ("Which formula gives an average?", ["=Avg([Fee])", "=Average([Fee])", "=Mean([Fee])", "=Sum([Fee])/2"], "Calculated controls", 6),
     ("Which control suits a choice of one from three?", ["Radio buttons", "A check box", "A text box", "A title"], "Form controls", 8)]
course["selfcheck"]["questions"] = [{"ask": a, "options": o, "skill": s, "href": f"../access-igcse/index.html#section-{n}"} for a, o, s, n in Q]
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if (PC / f"section-{n}.json").exists():
        name, alt, parts = PICS[n]
        sec["picture"] = picture(name, alt, parts, 480, 340)
        sec["file"] = f"section-{n}.json"
        if (PC / f"notes-{n}.json").exists():
            sec["notes"] = f"notes-{n}.json"
        if n in PRACTICE and (PC.parent.parent / "files" / "access-advanced" / PRACTICE[n]["answer"]).exists():
            put = lambda d: {k: v if k in ("text", "name") else [put(x) for x in v] if isinstance(v, list) else f"access-advanced/{v}" for k, v in d.items()}
            sec["practice"] = put(PRACTICE[n])
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json")
