"""Writes content/data-course/course.json (the start page of Data Analysis Basic). Run: python3 scripts/make_data_course_course.py [last section]
A section gets its lessons, notes and practice files when content/data-course/section-N.json exists; the others show as "Coming soon"."""
import json
import sys
from data_course_lib import DC, dump

B = "../excel-course/"
SECTIONS = [
    ("Start with a Spreadsheet", "Open a table of 40 bike trips, ask clear questions and find your first answers with sort, filter and three short formulas.", "start-with-a-spreadsheet",
     "A small table of bike trips beside a magnifying glass, with a bar chart that shows Harbour as the busiest station"),
    ("Clean the Data", "Find spaces, spelling mistakes, duplicates, empty cells and numbers stored as text, and fix them without losing the original.", "clean-the-data",
     "A messy list with harbour, HARBOUR and an empty cell goes through an arrow and becomes a tidy list"),
    ("Summarise with Formulas", "Choose between mean, median and mode, count and add with conditions, and make fair comparisons.", "summarise-with-formulas",
     "A row of numbers with the mean, the median and the mode marked under it"),
    ("Join and Group Data", "Bring facts from a second table with XLOOKUP, and put rows into groups with IF, weekdays and months.", "join-and-group-data",
     "Two tables joined by a line between their Station columns"),
    ("PivotTables", "Turn hundreds of rows into a small table, change the question in seconds, and filter with buttons.", "pivottables",
     "A long list goes through an arrow and becomes a small table with one row for each station"),
    ("Charts That Tell the Truth", "Choose the right chart, see the shape of your data, and spot charts that mislead.", "charts-that-tell-the-truth",
     "Two bar charts of the same numbers. One starts at 90 and looks dramatic, and one starts at 0 and looks calm"),
    ("Kinds of Data and Analysis", "Meet structured and unstructured data, the four kinds of analysis, and the rules for using data about people.", "kinds-of-data",
     "Four steps going up: what happened, why, what next and what should we do"),
    ("Build a Dashboard", "Plan one page for one reader, with big numbers, charts and one slicer that controls them all.", "build-a-dashboard",
     "A dashboard with three big numbers at the top, two charts and a row of slicer buttons"),
    ("Final Project: Should We Open on Sundays?", "Clean a list, find the answers, build a dashboard and write a short report. Then take the final quiz and get your certificate.", "final-project",
     "A sign that says Sunday with a question mark, a chart and a certificate"),
]
COURSE = {
    "title": "Data Analysis Basic: Find Answers with Excel",
    "page_title": "Learn Data Analysis with Excel: Free Beginner Course",
    "intro": "Learn to find answers in data. You start in a spreadsheet, with a table of bike trips, and you work on the page with instant checks. Clean messy lists, summarise them with formulas and PivotTables, draw honest charts, and build a dashboard. Each section ends with a project and a practice file to try in Microsoft Excel or Google Sheets.",
    "description": "A free beginner data analysis course with Excel. Clean data, use PivotTables, draw honest charts and build a dashboard on the page, with instant checks.",
    "level": "Beginner",
    "teaches": "Data analysis with Microsoft Excel and Google Sheets: data sets, records and fields, analysis questions, sorting and filtering, cleaning data, duplicates and missing values, mean, median and mode, COUNTIFS, SUMIFS and AVERAGEIFS, percentages and rates, XLOOKUP, PivotTables and slicers, choosing charts, histograms and scatter charts, misleading charts, descriptive, diagnostic, predictive and prescriptive analysis, data ethics and dashboards",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Excel are trademarks of the Microsoft group of companies. Google Sheets is a trademark of Google LLC. This course is not made or endorsed by Microsoft or Google.",
    "before": "You need a little Excel: how to type in cells and write a short formula. See <a href=\"#before-you-start\">Before you start</a> to check. The lessons use Microsoft 365 Excel for Windows, with notes for Google Sheets and for a Mac. You can do every lesson on this page, even without Excel.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a small spreadsheet to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a sheet will show and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a spreadsheet with the Excel buttons you need. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>One story:</strong> most lessons use made-up data from Saltmarsh Bikes, a small bike-hire company. No real people are in the data. Each lesson has its own numbers, so do not compare one lesson with another.",
        "<strong>Save:</strong> your progress and your sheets are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset sheet</strong> brings back the starting cells.",
    ],
    "should_know": {
        "intro": "This course starts with data, not with the parts of a spreadsheet. You should be able to:",
        "items": [
            {"text": "find a cell such as B3 and type in it;", "link": "Excel Basic, Section 1", "href": B + "index.html#section-1"},
            {"text": "write a formula that starts with = and uses cells;", "link": "Excel Basic, Section 2", "href": B + "index.html#section-2"},
            {"text": "use SUM and AVERAGE with a range such as B2:B8;", "link": "Excel Basic, Section 3", "href": B + "index.html#section-3"},
            {"text": "copy a formula, and lock a cell with $.", "link": "Excel Basic, Section 4", "href": B + "index.html#section-4"},
        ],
    },
    "selfcheck": {
        "intro": "Five quick questions. Answer them all, then click the button. Each wrong answer links to the Excel Basic lesson that teaches it.",
        "questions": [
            {"ask": "Which cell is in column C and row 4?", "options": ["C4", "4C", "C:4", "D3"], "skill": "Cells, rows and columns", "href": B + "LINK1"},
            {"ask": "B2 holds 6 and B3 holds 4. Which formula shows 10?", "options": ["=B2+B3", "B2+B3", "=6+B2", "=B2B3"], "skill": "Use cell references", "href": B + "LINK2"},
            {"ask": "What does =SUM(B2:B5) add up?", "options": ["The four cells from B2 to B5", "Only B2 and B5", "Two cells", "Column B and row 5"], "skill": "Ranges", "href": B + "LINK3"},
            {"ask": "Which formula works out the mean of B2 to B9?", "options": ["=AVERAGE(B2:B9)", "=SUM(B2:B9)", "=MEAN(B2:B9)", "=COUNT(B2:B9)"], "skill": "AVERAGE", "href": B + "LINK4"},
            {"ask": "C2 holds =B2*$E$1. You copy it to C3. What does C3 hold?", "options": ["=B3*$E$1", "=B2*$E$1", "=B3*$E$2", "=B2*E2"], "skill": "Absolute references", "href": B + "LINK5"},
        ],
    },
    "next_course": {"href": "../sql-course/index.html", "label": "Next: SQL Basic", "also": {"href": "../python-course/index.html", "label": "Or go to Python Basic"}},
}


def main():
    ids = {les["title"]: les["id"] for n in range(1, 5) for les in json.loads((DC.parent / "excel-course" / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]}
    want = {"LINK1": "Cells, Rows and Columns", "LINK2": "Cell References", "LINK3": "Ranges", "LINK4": "AVERAGE", "LINK5": "Absolute References"}
    for q, key in zip(COURSE["selfcheck"]["questions"], want):
        hit = [t for t in ids if all(w.lower() in t.lower() for w in want[key].split()[:1])]
        hit = [t for t in ids if want[key].lower() in t.lower()] or hit
        q["href"], q["skill"] = B + ids[hit[0]] + ".html", hit[0]
    COURSE["sections"] = []
    for n, (title, summary, pic, alt) in enumerate(SECTIONS, 1):
        s = {"number": n, "title": title, "summary": summary}
        if (DC / f"section-{n}.json").exists() and n <= int((sys.argv[1:] or [9])[0]):
            s |= {"picture": {"src": f"data-course/section-{n}-{pic}.svg", "width": 480, "height": 340, "alt": alt}, "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                  "practice": {"file": f"data-course/section-{n}-practice.xlsx", "answer": f"data-course/section-{n}-model-answer.xlsx"}}
        COURSE["sections"].append(s)
    dump(DC / "course.json", COURSE)
    print("wrote course.json", [q["skill"] for q in COURSE["selfcheck"]["questions"]])


if __name__ == "__main__":
    main()
