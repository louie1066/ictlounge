"""Builds content/access-course/course.json (Access Basic: titles, how it works, the ten sections). Run: python3 scripts/make_access_course.py
A section is "Coming soon" until its number is in BUILT; then it gets its lessons file, notes, practice files and picture.
Plan: claude/access-course-plan.md in the project."""
import json
from pathlib import Path

from make_access_diagrams import ALT

PC = Path(__file__).resolve().parent.parent / "content" / "access-course"
BUILT = {1: "section-1-meet-access", 2: "section-2-build-a-table", 3: "section-3-keep-data-correct", 4: "section-4-find-sort-and-filter", 5: "section-5-your-first-queries", 6: "section-6-better-questions", 7: "section-7-forms", 8: "section-8-reports", 9: "section-9-two-tables", 10: "section-10-toy-library"}   # section number -> its picture
PRACTICE_TEXT = {2: "First mend the table Friends, then build the table Games.",
                 3: "Add rules, a list and messages to the table Members, then import the text file.",
                 4: "Sort, find and filter the table Plants, then type what you found in the table Answers.",
                 5: "Make three queries on the table Bikes. The model answer is a PDF with the design grid and the result of each query.",
                 6: "Make four queries on the table Volunteers. The model answer is a PDF with the design grid and the result of each query.",
                 7: "Make a form for the table Bookings, change its layout, and use it to add and change bookings. The model answer is a PDF with the finished form.",
                 8: "Make a report from the table Sales with groups, a count and a sum, fit it on one page, and save it as a PDF. The model answer is a PDF with the finished report.",
                 9: "Mend one wrong number, link the tables Cottages and Bookings, and make a query on both. There are two model answers: the linked tables as an Access file, and the finished query as a PDF.",
                 10: "Finish the tables Toys and Loans, link them, and make three queries, a form and a report. There are two model answers: the finished tables as an Access file, and the queries, the form and the report as a PDF."}   # when the practice file is not the project
ANSWER_PDF = {5, 6, 7, 8}   # queries, forms and reports cannot be put in an .accdb here, so the model answer is a PDF
ANSWER_2 = {9, 10}   # linked tables in an .accdb, and a PDF for the queries (and in Section 10 the form and the report)
PRACTICE_DATA = {3: "new-members.csv"}   # a file to import, in files/access-course
SECTIONS = [
    ("Meet Access", "Find out what a database is, find your way around the Access window, move around a table, and add, change, delete and save records."),
    ("Build a Table", "Plan the fields, choose data types, and make a table of your own with a primary key."),
    ("Keep Data Correct", "Stop mistakes before they get in, with required fields, rules, helpful messages and drop-down lists."),
    ("Find, Sort and Filter", "Put records in order, find one record fast, and show only the records you need."),
    ("Your First Queries", "Ask your data a question, choose what to show, and save the question to use again."),
    ("Better Questions", "Use AND, OR, wildcards, dates and Yes/No fields to ask exactly what you mean."),
    ("Forms", "Make a clear screen for adding and finding records, one at a time."),
    ("Reports", "Turn records into a neat list to print, with groups, counts and totals."),
    ("Two Tables", "Link two tables, so you type each fact only once."),
    ("Final Project: Toy Library", "Plan and build a whole database with two tables, queries, a form and a report, then print your certificate."),
]

course = {
    "title": "Access Basic: Databases for Beginners",
    "page_title": "Learn Microsoft Access: Free Database Course for Beginners",
    "intro": "New to databases? Start here. You work in tables like the ones in Microsoft Access right here in your browser, with instant checks, and each section "
             "ends with a practice file to try in Access. Start with reading and changing records, then build your own tables, ask questions with queries, make "
             "forms and reports, and finish with a whole database. You do not need to write any code.",
    "description": "A free beginner Microsoft Access course for ages 12 and up and adults. Work in practice databases with instant checks, then try each "
                   "section in Access with a practice file and model answer.",
    "level": "Beginner",
    "teaches": "Microsoft Access: tables, records and fields, data types, primary keys, validation, sorting and filtering, queries, forms, reports, relationships",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "before": "No experience needed. Access runs on Windows only. You can do every lesson and get the certificate on this page without it. The lessons use Microsoft 365 Access. "
              "Would you like to ask questions by typing code? Try <a href=\"../sql-course/index.html\">SQL Basic</a>.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a small database to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a database to work in, with buttons and keys like the ones in Access. <strong>Submit</strong> checks your data and tells you what to fix. Capital letters and extra spaces do not matter unless the task says so.",
        "<strong>In Access:</strong> red <strong>In Access</strong> boxes show where to click on the ribbon and which keys to press. Each section has a practice file and a model answer to try in Access itself.",
        "<strong>Save:</strong> your progress and your databases are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset database</strong> brings back the starting data.",
    ],
    # The gold button at the end of the last lesson, and a second course to try
    "next_course": {"href": "../sql-course/index.html", "label": "Next: SQL Basic", "also": {"href": "../excel-course/index.html", "label": "Or go to Excel Basic"}},
    "sections": [],
}
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        sec.update({"picture": {"src": f"access-course/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]},
                    "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"access-course/section-{n}-practice.accdb", "answer": f"access-course/section-{n}-model-answer.{'pdf' if n in ANSWER_PDF else 'accdb'}"}})
    if n in PRACTICE_TEXT:
        sec["practice"]["text"] = PRACTICE_TEXT[n]
    if n in ANSWER_2:
        sec["practice"]["answer2"] = f"access-course/section-{n}-model-answer.pdf"
    if n in PRACTICE_DATA:
        sec["practice"]["data"] = f"access-course/{PRACTICE_DATA[n]}"
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
