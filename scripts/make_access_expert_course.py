"""Builds content/access-expert/course.json and the section pictures (Access Expert). Run: python3 scripts/make_access_expert_course.py
A section is on the page when its section-N.json is there, and its notes when notes-N.json is there. Add its picture in PICS and its practice files in PRACTICE."""
import json

from access_expert_lib import AC, AMBER, BLUE, FILES, GREEN, GREY, INK, LINE, PALE, PC, RED, arrow, box, button, card, code_box, file_, grid, lines, picture, rect, text, window


def tick(x, y, r=26):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#15803d"/>', f'<path d="M{x - 11} {y}l8 8l15 -17" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']


def lock(x, y, col=AC):
    return [f'<path d="M{x + 16} {y + 40}V{y + 26}a24 24 0 0 1 48 0V{y + 40}" fill="none" stroke="{col}" stroke-width="9"/>', rect(x, y + 40, 80, 62, col, col, 2, 8), f'<circle cx="{x + 40}" cy="{y + 66}" r="8" fill="#ffffff"/>', rect(x + 37, y + 68, 6, 18, "#ffffff", "#ffffff", 0)]


PICS = {   # section: (file name, alt text, what is drawn). 480 x 340, text 16 or larger
    1: ("section-1-organise", "An Excel file is linked to a database window with a tidy list of objects", [*file_(14, 70, 140, 170, "stock.xlsx", "Pump 14", "Valve 9", col="#15803d", size=17), arrow("M214 150H162"), *window(222, 40, 244, 250, "boiler-care", AC), *[x for k, n in enumerate(["Customers", "Jobs", "Engineers", "Stock (linked)"]) for x in (rect(238, 92 + k * 46, 212, 36, PALE if k == 3 else "#ffffff", AC if k == 3 else LINE, 2, 5), text(252, 117 + k * 46, n, 19, "start", bold=k == 3))], text(240, 326, "One place for all the data", 22, bold=True)]),
    2: ("section-2-forms-and-reports", "A form with a logo and a red cost, and a page with labels in two columns", [*window(14, 24, 220, 250, "Job form"), f'<path d="M44 108q14-34 28 0q-4 16-14 16t-14-16z" fill="#b45309"/>', text(150, 112, "Quarry Road", 19, bold=True), *[x for k, (a, b, c) in enumerate([("Kind", "Repair", "#ffffff"), ("Hours", "5", "#ffffff"), ("Cost", "$365.00", "#fecaca")]) for x in (text(30, 162 + k * 38, a, 18, "start", bold=True), rect(98, 140 + k * 38, 120, 30, c, LINE, 2, 3), text(108, 162 + k * 38, b, 18, "start"))], rect(262, 24, 204, 268, "#ffffff", LINE, 3, 3), *[rect(276 + c * 92, 42 + r * 60, 82, 48, PALE, AC, 2, 4) for c in (0, 1) for r in range(4)], text(364, 322, "two columns", 20, bold=True), text(124, 306, "logo and colours", 20, bold=True)]),
    3: ("section-3-sql-view", "A query in SQL: SELECT, FROM, WHERE and ORDER BY, with its result under it", [*code_box(24, 20, 432, ["SELECT Kind, Cost", "FROM Jobs", "WHERE Cost > 200", "ORDER BY Cost DESC;"], 21), arrow("M240 180V206"), *grid(110, 214, [130, 130], [["Kind", "Cost"], ["Repair", "$365.00"], ["Repair", "$320.00"]], 38, 20, {}, (1,))]),
    4: ("section-4-joins", "Two circles overlap: customers and jobs. A left join keeps every customer, also those with no jobs", ['<circle cx="176" cy="150" r="118" fill="#f6dfe0" stroke="#a4373a" stroke-width="4"/>', '<circle cx="312" cy="150" r="118" fill="#dbeafe" fill-opacity="0.75" stroke="#1d4ed8" stroke-width="4"/>', text(126, 130, "Customers", 20, bold=True), text(126, 160, "with no jobs", 18), text(244, 156, "both", 21, bold=True), text(366, 156, "Jobs", 21, bold=True), text(240, 312, "LEFT JOIN keeps every customer", 23, bold=True)]),
    5: ("section-5-macros", "A button starts three actions of a macro: open a form, show a message, print", [*button(24, 130, 128, "Start"), arrow("M160 151H200"), *[x for k, n in enumerate(["OpenForm", "If Paid = No", "MessageBox"]) for x in (box(210, 40 + k * 88, 246, 62, AMBER if k == 1 else (PALE, AC), 8, 3), text(333, 79 + k * 88, n, 23, bold=True), *([arrow(f"M333 {104 + k * 88}V{124 + k * 88}")] if k < 2 else []))], text(240, 322, "One click, many steps", 23, bold=True)]),
    6: ("section-6-vba", "Four lines of VBA: a Sub with an If that shows a message", [*code_box(20, 24, 440, ["If Me.Hours > 8 Then", '  MsgBox "Too many?"', "  Cancel = True", "End If"], 23), *card(90, 200, 300, 100, "Too many?", "The record is not saved", col=AMBER)]),
    7: ("section-7-vba-and-data", "A search box, a loop through records and a shield for errors", [rect(40, 24, 400, 54, "#ffffff", AC, 3, 27), text(70, 59, "O'Neil", 23, "start"), f'<circle cx="400" cy="48" r="12" fill="none" stroke="{AC}" stroke-width="4"/><path d="M409 57l12 12" stroke="{AC}" stroke-width="5"/>', *grid(60, 108, [70, 150, 130], [["1", "Service", "Paid"], ["2", "Repair", "Paid"], ["3", "Repair", ""]], 46, 21, {0: "#dcfce7", 1: "#dcfce7", 2: "#fff1b8"}, head="#dcfce7"), arrow("M438 130V240"), text(240, 296, "Find it, loop it, handle errors", 23, bold=True)]),
    8: ("section-8-split", "Two front ends, one for Ana and one for Ben, use the tables of one back end", [*file_(16, 20, 170, 120, "Ana", "forms, queries", size=18), *file_(294, 20, 170, 120, "Ben", "forms, queries", size=18), *file_(140, 196, 200, 128, "back end", "all the tables", col="#1d4ed8", size=19), arrow("M104 146L176 192"), arrow("M376 146L304 192")]),
    9: ("section-9-secure", "A lock on a database file, with a list of who changed what", [*file_(24, 40, 170, 220, "boiler_be", "Customers", col="#1d4ed8", size=19), *lock(66, 158), *grid(214, 60, [76, 86, 90], [["Who", "Old", "New"], ["Ana", "85", "95"], ["Ben", "No", "Yes"]], 48, 21), text(340, 246, "a change log", 20, bold=True), text(240, 312, "Who can open it? Who did what?", 23, bold=True)]),
    10: ("section-10-fast", "A clock and an index: the index finds a job after 3 records, without it Access reads 4,000", [f'<circle cx="90" cy="100" r="66" fill="#ffffff" stroke="{AC}" stroke-width="6"/><path d="M90 58V100L118 116" fill="none" stroke="{AC}" stroke-width="7" stroke-linecap="round"/>', text(318, 62, "no index: 4,000 read", 21), rect(182, 76, 276, 26, "#fecaca", "#b91c1c", 2, 4), text(318, 144, "index: 3 read", 21, bold=True), rect(182, 158, 16, 26, "#bbf7d0", "#15803d", 2, 4), *card(60, 214, 360, 96, "Compact, back up, test", "a check for every month")]),
    11: ("section-11-exam", "A practice exam with a clock of 50 minutes and a certificate", [rect(26, 24, 236, 286, "#ffffff", LINE, 3, 6), text(144, 60, "Practice Exam", 22, bold=True, fill=AC), *[x for k, n in enumerate(["Tables", "Queries", "Forms", "Reports"]) for x in (*tick(60, 104 + k * 52, 17), text(90, 111 + k * 52, n, 21, "start"))], f'<circle cx="372" cy="92" r="60" fill="{PALE}" stroke="{AC}" stroke-width="5"/>', text(372, 90, "50", 32, bold=True), text(372, 114, "minutes", 17), box(290, 184, 166, 118, AMBER, 8, 3), text(373, 226, "Certificate", 22, bold=True), text(373, 274, "\u2605", 38, fill="#b45309")]),
}
DATA = {1: ["donations.xlsx", "food-bank-2026.accdb"]}   # the files to link to or import from
TEXT = {1: "It has the two tables of the project. Put it in one folder with the other two files. Then link, import and tidy up as in the project.",
        2: "It has the table Orders of the project. First make a simple form and a report from it. Then finish them as in the project. Use a small picture of your own as the logo.",
        3: "It has the two tables of the project. Write the three queries in SQL View. The text file has the SQL of the model answer, to copy.",
        4: "It has the two tables of the project. Make a copy of the file before part 3, because that query changes data.",
        5: "It has the two tables of the project. First make the forms House form and Visit form, and put a button on House form. Then build the three macros. The file has no macros in it, so nothing is blocked.",
        6: "It has the table of the project. First make the form Event form with a button cmdSame. Then write the code. The text file has the code of the model answer. The database has no code in it, so nothing is blocked.",
        7: "It has the two tables of the project. First make the form with its search box and buttons. Then write the code. The text file has the code of the model answer. The database has no code in it, so nothing is blocked.",
        8: "It has the two tables of the project in one file. First make the form Order form. Then split the file, and use two folders on your computer as Ana's PC and the server. The model answer has the steps.",
        9: "It has the tables of the project. Use it for the password and the change log. Practise passwords only on this file, and write the password down.",
        10: "It has the tables of the project. Add the index, compact the file, make a backup and test it."}   # what to do with the practice files of a section
PRACTICE = {n: {"file": f"section-{n}-practice.accdb", **({"data": DATA[n]} if n in DATA else {}), **({"code": f"section-{n}-code.txt", "code_name": "SQL" if n in (3, 4, 10) else "VBA code"} if (FILES / f"section-{n}-code.txt").exists() else {}), "answer": f"section-{n}-model-answer.pdf", "text": t}
            for n, t in TEXT.items() if (FILES / f"section-{n}-practice.accdb").exists()}   # scripts/make_access_expert_practice.py makes the files
ex = lambda x, name, data: {"name": name, "file": f"section-11-exam-{x}-practice.accdb", "data": data, "answer": f"section-11-exam-{x}-model-answer.pdf", "text": "It has the tables of the exam. Save the two source files in the same folder. First make the simple queries, forms and reports that the tasks name. Then do the 20 tasks."}
PRACTICE[11] = {**ex("a", "Practice Exam A: Rainbow Stained Glass", ["glass-prices.xlsx", "rainbow-2026.accdb"]), "more": [ex("b", "Practice Exam B: Sunny Side Window Blinds", ["cloth-list.xlsx", "blinds-north.accdb"])]}
SECTIONS = [
    ("Organise a Work Database", "Linked tables, objects from another file, captions, the Total Row and Replace."),
    ("Forms and Reports for Work", "Control properties, tab order, logos, colour rules, columns and print settings."),
    ("SQL View", "Read, write and fix the SQL behind every Access query."),
    ("Joins and Stronger Queries", "Keep every customer, find what is missing, join lists and change data with SQL."),
    ("Macros", "Let Access do several steps for you, with decisions and rules, and no code."),
    ("First Steps in VBA", "Write short code: messages, decisions, your own functions and events."),
    ("VBA That Works with Data", "Look up values, build a search form, loop through records and handle errors."),
    ("Split and Share", "Front end and back end, broken links, two people at once and new versions."),
    ("Keep Data Secure", "Trust, passwords, folder rights, a locked design and a change log."),
    ("Keep It Fast and Safe", "Indexes, slow queries, Compact and Repair, backups and a monthly check."),
    ("Practice Exams and Certificate", "Two practice exams in the style of MO-500, a work project, a final quiz and your certificate."),
]
course = {
    "title": "Access Expert: Databases for Professionals",
    "page_title": "Access Expert: Free Course for Professionals (MO-500)",
    "intro": "Build and look after a database that a whole office can use. Learn the last skills for the exam MO-500, and then SQL, macros, VBA, sharing and security. You work right here in your browser, with instant checks, and then try it in Access.",
    "description": "A free expert Access course: linked tables, SQL View, outer joins, macros, VBA, split databases, security and speed, with two MO-500 style practice exams.",
    "level": "Expert",
    "teaches": "Microsoft Access for professionals: linked tables, form and report design, Access SQL, outer joins and subqueries, macros, data macros, VBA, split databases, security, indexes and maintenance",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Access are trademarks of the Microsoft group of companies. This is a ComputeLounge course, not a Microsoft certificate. It is not made or endorsed by Microsoft.",
    "before": "You should know tables, relationships, queries, forms and reports, as taught in <a href=\"../access-igcse/index.html\">Access Intermediate</a> and <a href=\"../access-advanced/index.html\">Access Advanced</a>. The lessons use Microsoft 365 Access for Windows, but you can finish every lesson without it.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps.",
        "<strong>Practise:</strong> each task gives you a database to work in. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>In Access:</strong> red <strong>In Access</strong> boxes show where to click. Some lessons also have a part to do in real Access. This part is optional.",
        "<strong>Beyond the exam (*):</strong> these lessons are not part of MO-500. They teach what you need at work.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "next_course": {"href": "../sql-course-2/index.html", "label": "Next: SQL Intermediate", "also": {"href": "../excel-expert/index.html", "label": "Or go to Excel Expert"}},
    "should_know": {"intro": "This is the last of four levels. You should be able to:", "items": [
        {"text": "set field types, rules, default values and input masks;", "link": "Access Advanced, Section 3", "href": "../access-advanced/index.html#section-3"},
        {"text": "make queries with several tables, calculations and totals;", "link": "Access Advanced, Sections 4 and 5", "href": "../access-advanced/index.html#section-4"},
        {"text": "make a grouped report, and a form with a subform.", "link": "Access Advanced, Sections 7 and 8", "href": "../access-advanced/index.html#section-7"}]},
    "selfcheck": {"intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the lessons that teach it.", "questions": []},
    "sections": [],
}
Q = [("Two tables have a one-to-many link. What stops a job for a customer who does not exist?", ["Referential integrity", "A caption", "A Total Row", "An input mask"], "Referential integrity", "access-advanced", 3),
     ("Which mask fits a code such as B201?", [">L000", ">0LLL", ">LLLL", ">0000"], "Input masks", "access-advanced", 3),
     ("What does Nz([Price],0) do?", ["It shows 0 when Price is empty", "It rounds Price to 0", "It deletes empty records", "It counts the prices"], "Functions in queries", "access-advanced", 4),
     ("How do you ask for a town when the query runs?", ["[Enter the town]", "\"Enter the town\"", "(Enter the town)", "=Ask(town)"], "Parameter queries", "access-advanced", 4),
     ("In a query with totals, what does Where do?", ["It chooses records before the total", "It adds up the records", "It makes a group", "It sorts the groups"], "The Total row in queries", "access-advanced", 5),
     ("What should you do before you run a delete query?", ["Back up and look at the records", "Compact the file", "Close all tables", "Hide the table"], "Action queries", "access-advanced", 6),
     ("Where does a total for each group of a report go?", ["In the group footer", "In the page header", "In the report header", "In the detail"], "Grouped reports", "access-advanced", 7),
     ("A form shows one customer and a small table with the customer's jobs. What is the small table?", ["A subform", "A report", "A switchboard", "A query"], "Subforms", "access-advanced", 8)]
course["selfcheck"]["questions"] = [{"ask": a, "options": o, "skill": s, "href": f"../{c}/index.html#section-{n}"} for a, o, s, c, n in Q]
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if (PC / f"section-{n}.json").exists():
        name, alt, parts = PICS[n]
        sec["picture"] = picture(name, alt, parts, 480, 340)
        sec["file"] = f"section-{n}.json"
        if (PC / f"notes-{n}.json").exists():
            sec["notes"] = f"notes-{n}.json"
        if n in PRACTICE and (FILES / PRACTICE[n]["answer"]).exists():
            put = lambda d: {k: v if k in ("text", "name", "code_name") else [put(x) if isinstance(x, dict) else f"access-expert/{x}" for x in v] if isinstance(v, list) else f"access-expert/{v}" for k, v in d.items()}
            sec["practice"] = put(PRACTICE[n])
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json")
