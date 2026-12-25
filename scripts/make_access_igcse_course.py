"""Builds content/access-igcse/course.json and the section pictures (Access Intermediate). Run: python3 scripts/make_access_igcse_course.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PC = ROOT / "content" / "access-igcse"
BUILT = {1: "section-1-import"}
ALT = {"section-1-import": "A text file of instruments with commas between the values, an arrow, and the same data as a table with InstrumentID as the key"}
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
    if n in BUILT:
        sec.update({"picture": {"src": f"access-igcse/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]}, "file": f"section-{n}.json",
                    "practice": {"file": f"access-igcse/section-{n}-practice.csv", "answer": f"access-igcse/section-{n}-model-answer.accdb",
                                 "text": "Import entries (the practice file) as the table Entries, as in the exam task. Compare your Design View with the model answer."}})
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
