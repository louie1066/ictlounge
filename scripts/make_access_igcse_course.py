"""Builds content/access-igcse/course.json and the section pictures (Access Intermediate). Run: python3 scripts/make_access_igcse_course.py
A section is on the page when its section-N.json is there, and its notes when notes-N.json is there. Add its picture in PICS and its practice files in PRACTICE."""
import json
from pathlib import Path

from access_igcse_lib import AC, AMBER, BLUE, GREEN, INK, LINE, PALE, arrow, box, grid, picture, rect, text

ROOT = Path(__file__).resolve().parent.parent
PC = ROOT / "content" / "access-igcse"
ALT1 = "A text file of instruments with commas between the values, an arrow, and the same data as a table with InstrumentID as the key"


def tick(x, y, on=True):
    return [rect(x, y, 22, 22, AC if on else "#ffffff", AC, 2, 4)] + ([f'<path d="M{x + 5} {y + 11}l5 5l8 -10" fill="none" stroke="#ffffff" stroke-width="3"/>'] if on else [])


PICS = {   # section: (file name, alt text, what is drawn). 480 x 340, text 16 or larger
    2: ("section-2-formats", "The same values in two looks: 0.15 as 15%, 9 as \u00a39.00, a date as 08-Jan-27 and Yes as a tick", [
        *[x for k, (a, b) in enumerate([("0.15", "15%"), ("9", "\u00a39.00"), ("8/1/2027", "08-Jan-27"), ("Yes", "")]) for x in (box(30, 24 + k * 76, 160, 58, ("#f1f3f5", "#7b8794"), 8, 2), text(110, 61 + k * 76, a, 24), arrow(f"M200 {53 + k * 76}H268"), box(280, 24 + k * 76, 170, 58, (PALE, AC), 8, 2), text(365, 61 + k * 76, b, 24, bold=True))],
        *tick(354, 270)]),
    3: ("section-3-linked-tables", "Three tables in a row. Customers and Instruments each have a line to Hires, with a 1 at their side and the sign for many at the side of Hires", [
        *[x for a, y, names in ((14, 60, ["Customers", "CustomerID", "Last_Name"]), (326, 60, ["Instruments", "InstrumentID", "Family"]), (170, 170, ["Hires", "HireID", "CustomerID", "InstrumentID"])) for x in [rect(a, y, 140, 34, AC, AC, 2)] + [text(a + 10, y + 24, names[0], 18, "start", "#ffffff", True)] + [z for k, n in enumerate(names[1:]) for z in (rect(a, y + 34 + k * 32, 140, 32, "#ffffff", AC, 2), text(a + 10, y + 56 + k * 32, n, 17, "start", bold=n.endswith("ID") and k == 0))]],
        '<path d="M84 158V252H170M396 158V284H310" fill="none" stroke="#a4373a" stroke-width="4"/>', text(98, 182, "1", 20, bold=True), text(410, 182, "1", 20, bold=True), text(156, 244, "\u221e", 24, bold=True), text(324, 276, "\u221e", 24, bold=True)]),
    4: ("section-4-searching", "A list of instruments with two rows picked out by the criteria Strings and more than 5", [
        rect(20, 20, 440, 60, PALE, AC, 3, 10), text(240, 58, 'Family = "Strings" AND Daily_Price > 5', 21, bold=True), *grid(40, 104, [150, 130, 120], [["Name", "Family", "Price"], ["Violin", "Strings", "4.50"], ["Cello", "Strings", "9.00"], ["Flute", "Woodwind", "5.25"], ["Double bass", "Strings", "12.00"], ["Trumpet", "Brass", "6.00"]], 36, 19, {2: "#dcfce7", 4: "#dcfce7"}, (2,))]),
    5: ("section-5-calculated-fields", "Days 3 times price 9.00 makes a new field Total_Cost with 27.00", [
        *[x for a, n, v in ((20, "Days", "3"), (176, "Daily_Price", "9.00"), (332, "Total_Cost", "27.00")) for x in (rect(a, 60, 128, 40, AC if n == "Total_Cost" else "#e2e8f0", AC if n == "Total_Cost" else LINE, 2), text(a + 64, 87, n, 19, fill="#ffffff" if n == "Total_Cost" else INK, bold=True), rect(a, 100, 128, 60, "#ffffff", LINE, 2), text(a + 64, 141, v, 30, bold=True))], text(162, 141, "\u00d7", 30, bold=True), text(318, 141, "=", 30, bold=True),
        box(20, 210, 440, 76, (PALE, AC), 10, 3), text(240, 257, "Total_Cost: [Days]*[Daily_Price]", 24, bold=True)]),
    6: ("section-6-reports", "A report page with a title, column headings, three lines of data, an average at the end and a name at the bottom of the page", [
        rect(90, 12, 300, 316, "#ffffff", LINE, 3, 4), text(240, 46, "Instruments for hire", 22, fill=AC, bold=True), text(110, 80, "Name", 18, "start", bold=True), text(370, 80, "Price", 18, "end", bold=True), f'<path d="M110 90H370" stroke="{AC}" stroke-width="3"/>',
        *[x for k, (a, b) in enumerate([("Violin", "4.50"), ("Cello", "9.00"), ("Flute", "5.25")]) for x in (text(110, 116 + k * 30, a, 18, "start"), text(370, 116 + k * 30, b, 18, "end"))], f'<path d="M110 192H370" stroke="{INK}" stroke-width="2"/>', text(110, 220, "Average price", 18, "start", bold=True), text(370, 220, "6.25", 18, "end", bold=True), text(110, 310, "Your name, 12345", 17, "start"), text(370, 310, "Page 1", 17, "end")]),
    7: ("section-7-labels", "A sheet of labels, two across, each with the name in large bold text and a town under it", [
        rect(60, 10, 360, 320, "#ffffff", LINE, 3, 4), *[x for k, (n, t) in enumerate([("Asha Bell", "Port Ellery"), ("Ruth Cole", "Saltmarsh"), ("Sam Hart", "Saltmarsh"), ("Mei Lin", "Port Ellery"), ("Jan Novak", "Port Ellery"), ("Lena Ortiz", "Kittiwake Bay")]) for x in (box(74 + k % 2 * 170, 24 + k // 2 * 100, 160, 90, (PALE, AC), 8, 2), text(88 + k % 2 * 170, 62 + k // 2 * 100, n, 22, "start", bold=True), text(88 + k % 2 * 170, 90 + k // 2 * 100, t, 17, "start"))]]),
    8: ("section-8-forms", "A form with a title, a drop-down list for the family, two radio buttons and a check box", [
        rect(40, 14, 400, 312, "#ffffff", LINE, 3, 8), rect(40, 14, 400, 52, AC, AC, 3, 8), text(60, 49, "New instrument", 24, "start", "#ffffff", True), text(60, 110, "Family", 20, "start", bold=True), rect(190, 86, 220, 38, "#ffffff", LINE, 2, 4), text(202, 112, "Strings", 19, "start"), f'<path d="M382 100h16l-8 10z" fill="{INK}"/>',
        text(60, 176, "Condition", 20, "start", bold=True), f'<circle cx="202" cy="169" r="10" fill="#fff" stroke="{AC}" stroke-width="3"/><circle cx="202" cy="169" r="5" fill="{AC}"/><circle cx="312" cy="169" r="10" fill="#fff" stroke="{AC}" stroke-width="3"/>', text(222, 176, "New", 19, "start"), text(332, 176, "Used", 19, "start"), text(60, 242, "Available", 20, "start", bold=True), *tick(190, 224), text(60, 304, "Record 1 of 12", 18, "start")]),
    9: ("section-9-practice-papers", "An exam paper with ticks beside the steps, a clock and a certificate", [
        rect(30, 20, 250, 300, "#ffffff", LINE, 3, 6), text(50, 60, "Paper 2: Databases", 21, "start", AC, True), *[x for k, n in enumerate(["Import", "Link", "Search", "Report", "Labels"]) for x in (*tick(50, 86 + k * 44), text(86, 104 + k * 44, n, 20, "start"))],
        f'<circle cx="380" cy="90" r="58" fill="{PALE}" stroke="{AC}" stroke-width="5"/><path d="M380 52V90L406 108" fill="none" stroke="{AC}" stroke-width="6" stroke-linecap="round"/>', box(306, 190, 150, 110, AMBER, 8, 3), text(381, 232, "Certificate", 22, bold=True), text(381, 274, "\u2605", 34, fill="#b45309")]),
}
PRACTICE = {   # the practice files of a section: (what to do, kind of model answer)
    1: {"file": "section-1-practice.csv", "answer": "section-1-model-answer.accdb", "text": "Import entries (the practice file) as the table Entries, as in the exam task. Compare your Design View with the model answer."},
    2: {"file": "section-2-practice.accdb", "answer": "section-2-model-answer.accdb", "text": "Set the formats of the table Readings, as in the exam task."},
    3: {"file": "section-3-practice.accdb", "answer": "section-3-model-answer.accdb", "text": "Link the three tables, add the booking and change the phone number, as in the exam task."},
    4: {"file": "section-4-practice.accdb", "answer": "section-4-model-answer.pdf", "text": "Make the two queries of the exam task."},
    5: {"file": "section-5-practice.accdb", "answer": "section-5-model-answer.pdf", "text": "Make the query of the exam task, with its two calculated fields."},
    6: {"file": "section-6-practice.accdb", "answer": "section-6-model-answer.pdf", "text": "Make the query and the report of the exam task, and export the report as a PDF."},
    7: {"file": "section-7-practice.accdb", "answer": "section-7-model-answer.pdf", "text": "Make the query and the labels of the exam task."},
    8: {"file": "section-8-practice.accdb", "answer": "section-8-model-answer.pdf", "text": "Make the form of the exam task and use it to add the new pilot."},
    9: {"name": "Paper 1: Greywell Castle", "file": "section-9-paper-1-practice.accdb", "data": "section-9-workshops.csv", "answer": "section-9-paper-1-model-answer.accdb", "answer2": "section-9-model-answer.pdf",
        "text": "Do all the parts of Paper 1 in this one file, and save the text file in the same folder. The PDF has the answers for both papers.",
        "more": [{"name": "Paper 2: Clover Hill Honey", "file": "section-9-paper-2-practice.accdb", "answer": "section-9-paper-2-model-answer.accdb", "answer2": "section-9-model-answer.pdf", "text": "Do all the parts of Paper 2 in this one file."}]},
}
SECTIONS = [
    ("Import and Set Up Tables", "Import text files, set field names and data types, choose the primary key and check the result."),
    ("Numbers, Dates and Yes/No", "Set decimal places, currency symbols, percentages, dates, times and Yes/No displays."),
    ("Linked Tables", "Link tables with primary and foreign keys, then add and change records safely."),
    ("Searching", "Find exactly the records asked for with AND, OR, NOT, wildcards and two sorts."),
    ("Calculated Fields", "Work out new values in a query, with sums, brackets and percentages."),
    ("Reports the Exam Way", "Headers, footers, totals, alignment and a one page PDF."),
    ("Labels", "Make sheets of labels with the Label Wizard."),
    ("Data Entry Forms", "Design a clear form with drop-down lists, check boxes and radio buttons."),
    ("Practice Papers", "Two exam-style papers, a final quiz and a certificate."),
]
course = {
    "title": "Access for IGCSE ICT: Databases the Exam Way",
    "page_title": "Access for IGCSE ICT: Free Database Exam Practice Course",
    "intro": "Practise the database task of IGCSE ICT (0417) Paper 2. Work in databases like the ones in Microsoft Access right here in your browser, with instant checks, "
             "then try each section in Access with a practice file.",
    "description": "A free course for the IGCSE ICT 0417 database task: import CSV files, set data types and keys, search, calculate and report, with instant checks and exam-style tasks.",
    "level": "Intermediate",
    "teaches": "Microsoft Access for IGCSE ICT: importing text files, data types, primary and foreign keys, relationships, queries, calculated fields, reports and labels",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "You should know the basics of tables, queries, forms and reports, as taught in <a href=\"../access-course/index.html\">Access Basic</a>. The lessons use Microsoft 365 Access for Windows, "
              "but you can do them without it. For more exam practice, see <a href=\"../data-manipulation/index.html\">Unit 18 Data Manipulation</a>.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps.",
        "<strong>Practise:</strong> each task gives you a database to work in. <strong>Submit</strong> checks your work and tells you what to fix. In exam tasks, names must be exact.",
        "<strong>In Access:</strong> red <strong>In Access</strong> boxes show where to click. Each section has practice files to try in Access.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "should_know": {"intro": "This course builds on Access Basic. You should be able to:", "items": [
        {"text": "name tables, records, fields and primary keys;", "link": "Access Basic, Sections 1 and 2", "href": "../access-course/index.html#section-2"},
        {"text": "sort, filter and make a simple query;", "link": "Access Basic, Sections 4 to 6", "href": "../access-course/index.html#section-5"},
        {"text": "make a form and a report with a wizard, and link two tables.", "link": "Access Basic, Sections 7 to 9", "href": "../access-course/index.html#section-7"}]},
    "selfcheck": {"intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the Access Basic lessons that teach it.", "questions": []},
    "sections": [],
}
Q = [("What is one row of a table called?", ["A record", "A field", "A query", "A key"], "Records and fields", 1),
     ("Which field should be a primary key?", ["One that is different in every record", "One that is often empty", "One that repeats a lot", "The longest one"], "Primary keys", 2),
     ("Which data type suits a price?", ["Currency", "Short Text", "Yes/No", "AutoNumber"], "Data types", 2),
     ("What does a query do?", ["Shows the records that match a question", "Prints every table", "Deletes the old records", "Changes the data types"], "Queries", 5),
     ("Which criterion finds ages over 12?", [">12", "<12", "=>12", "12+"], "Criteria", 5),
     ("Two criteria on the same Criteria row are joined by which word?", ["AND", "OR", "NOT", "LIKE"], "AND and OR", 6),
     ("Which object is made for printing a neat list?", ["A report", "A form", "A query design", "A relationship"], "Reports", 8),
     ("What joins two tables?", ["A relationship between a primary key and a foreign key", "Two tables with the same title", "A report with both names", "A filter on both tables"], "Two tables", 9)]
course["selfcheck"]["questions"] = [{"ask": a, "options": o, "skill": s, "href": f"../access-course/index.html#section-{n}"} for a, o, s, n in Q]
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if (PC / f"section-{n}.json").exists():
        if n == 1:
            sec["picture"] = {"src": "access-igcse/section-1-import.svg", "width": 480, "height": 340, "alt": ALT1}
        else:
            name, alt, parts = PICS[n]
            sec["picture"] = picture(name, alt, parts, 480, 340)
        sec["file"] = f"section-{n}.json"
        if (PC / f"notes-{n}.json").exists():
            sec["notes"] = f"notes-{n}.json"
        if n in PRACTICE:
            put = lambda d: {k: v if k in ("text", "name") else [put(x) if isinstance(x, dict) else f"access-igcse/{x}" for x in v] if isinstance(v, list) else f"access-igcse/{v}" for k, v in d.items()}
            sec["practice"] = put(PRACTICE[n])
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

img = ROOT / "images" / "access-igcse"
img.mkdir(parents=True, exist_ok=True)
rows = [("HL101", "Violin", "Strings"), ("HL102", "Cello", "Strings"), ("HL103", "Flute", "Woodwind")]
t = lambda x, y, s, w=400, c="#1f2933", size=16: f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{c}">{s}</text>'
g = '<rect width="480" height="340" rx="14" fill="#fff"/><rect x="30" y="24" width="420" height="110" rx="8" fill="#f1f3f5" stroke="#7b8794"/>' + t(44, 50, "instruments.csv", 700)
g += t(44, 74, "InstrumentID,InstrumentName,Family") + "".join(t(44, 94 + i * 18, ",".join(r), size=15) for i, r in enumerate(rows[:2]))
g += '<path d="M240 146v30m-10-12 10 14 10-14" fill="none" stroke="#a4373a" stroke-width="5"/>'
g += '<rect x="30" y="190" width="420" height="130" rx="8" fill="#fff" stroke="#a4373a" stroke-width="2"/><rect x="31" y="191" width="418" height="34" rx="7" fill="#a4373a"/>'
g += t(44, 214, "&#128273; InstrumentID", 700, "#fff") + t(210, 214, "InstrumentName", 700, "#fff") + t(350, 214, "Family", 700, "#fff")
g += "".join(t(44, 250 + i * 26, r[0]) + t(210, 250 + i * 26, r[1]) + t(350, 250 + i * 26, r[2]) for i, r in enumerate(rows))
(img / "section-1-import.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 340" width="480" height="340">{g}</svg>\n', encoding="utf-8")
print("wrote course.json")
