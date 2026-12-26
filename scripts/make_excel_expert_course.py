"""Writes content/excel-expert/course.json (Excel Expert for Professionals: course page text, "Before you start", the self-check quiz and the section list).
Run: python3 scripts/make_excel_expert_course.py
Plan: claude/excel-expert-course-plan.md in the project (approved by Mark, 23 Dec 2026). Basis: the Microsoft Excel Expert exam MO-211, plus work tools that the
exam leaves out. Only sections with a "file" have lessons; the others show as "Coming soon". The right answer is always listed first (generate.py places it)."""
import json
from pathlib import Path

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"
A = "../excel-advanced/"

COURSE = {
    "title": "Excel Expert: Spreadsheets for Professionals",
    "page_title": "Excel Expert: Free Course for Professionals",
    "intro": "Learn the Excel tools that save hours at work. This course follows the topics of the Microsoft Excel Expert exam (MO-211) and adds tools that the exam leaves out. You practise in a spreadsheet right on the page, with instant checks.",
    "description": "A free expert Excel course for work and for the MO-211 exam topics. Start with Excel Tables, Flash Fill and custom number formats, and practise on the page with instant checks.",
    "level": "Professional",
    "teaches": "Microsoft Excel for professionals: Excel Tables, table names, calculated columns, the Total Row, structured references such as Orders[Total] and [@Price], Fill Series, Flash Fill, custom number formats, conditional formatting rules, workbook links, calculation options, Allow Edit Ranges, Version History, Consolidate, dynamic array formulas, the spill sign (#), FILTER, SORT, SORTBY, UNIQUE, SEQUENCE, RANDARRAY, SWITCH, LET, LAMBDA, named functions, TODAY, NOW, WORKDAY, NETWORKDAYS, PMT, NPER, ROUNDUP, forecasts with IF and AND, loan tables, Scenario Manager, Data Tables, grouped pivot tables, Show Values As, calculated fields, slicers, pivot chart styles, dashboards, histograms, box and whisker charts, waterfall charts, funnel charts, sunburst charts, macros, absolute and relative recording, macro security, the Visual Basic Editor, VBA code, If statements and loops in VBA, copying a macro to another workbook, and Power Query: Applied Steps, append, merge, unpivot, From Folder and refresh",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Excel are trademarks of the Microsoft group of companies. This is a Compute Lounge course. It is not made or endorsed by Microsoft, and its certificate is not a Microsoft certificate.",
    "before": "Best after Excel Advanced, or if you already use Excel at work. The lessons use Microsoft 365 Excel for Windows, with notes where a Mac is different. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram and a small spreadsheet to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a sheet will show and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a spreadsheet with a <strong>Name Box</strong>, a <strong>formula bar</strong> and the Excel buttons you need. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>Beyond the exam:</strong> lessons with this label teach tools that are useful at work but are not in the list of MO-211 exam topics.",
        "<strong>Save:</strong> your progress and your sheets are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset sheet</strong> brings back the starting cells.",
    ],
    "should_know": {
        "intro": "This course takes the Excel Advanced skills for granted. You should be able to:",
        "items": [
            {"text": "use a formula across sheets and lock part of a reference, such as $A3;", "link": "Excel Advanced, Section 1", "href": A + "index.html#section-1"},
            {"text": "write IFS and IFERROR, and colour cells with your own rule;", "link": "Excel Advanced, Section 4", "href": A + "index.html#section-4"},
            {"text": "look up a value with INDEX and MATCH;", "link": "Excel Advanced, Section 5", "href": A + "index.html#section-5"},
            {"text": "use SUBTOTAL and make a simple pivot table.", "link": "Excel Advanced, Section 7", "href": A + "index.html#section-7"},
        ],
    },
    "selfcheck": {
        "intro": "Six quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.",
        "questions": [
            {"ask": "B3 holds =$A3*B$2. You copy it to C4. What does C4 hold?", "options": ["=$A4*C$2", "=$A3*B$2", "=$B4*C$3", "=$A4*C$3"], "skill": "Mixed References", "href": A + "mixed-references.html"},
            {"ask": "A filter hides some rows. Which formula adds up only the rows that show?", "options": ["=SUBTOTAL(9,C2:C20)", "=SUM(C2:C20)", "=COUNT(C2:C20)", "=SUBTOTAL(1,C2:C20)"], "skill": "The SUBTOTAL Function", "href": A + "the-subtotal-function.html"},
            {"ask": "What does =MATCH(\"Tea\",A2:A9,0) give you?", "options": ["The position of Tea in the list", "The price of Tea", "TRUE or FALSE", "The number of cells that say Tea"], "skill": "MATCH: Find the Position", "href": A + "match-find-the-position.html"},
            {"ask": "Which formula shows \"No sales\" instead of #DIV/0!?", "options": ["=IFERROR(B2/C2,\"No sales\")", "=IF(B2/C2,\"No sales\")", "=ISERROR(B2/C2)", "=IFS(B2/C2,\"No sales\")"], "skill": "IFERROR: Clear Messages", "href": A + "iferror.html"},
            {"ask": "You want the total sales for each town, without typing a formula. Which tool is best?", "options": ["Pivot table", "Freeze Panes", "Text to Columns", "Data Validation"], "skill": "Your First Pivot Table", "href": A + "your-first-pivot-table.html"},
            {"ask": "A model gives a profit of 200. Which tool finds the price that gives a profit of 500?", "options": ["Goal Seek", "Subtotal", "Remove Duplicates", "Custom Sort"], "skill": "Goal Seek", "href": A + "goal-seek.html"},
        ],
    },
    "next_course": {"href": "../sql-course/index.html", "label": "Next: SQL Basic", "also": {"href": "../python-course/index.html", "label": "Or go to Python Basic"}},   # shown at the end of the last bonus section that has lessons
    "sections": [
        {"number": 1, "title": "Tables and Fast Data Entry", "summary": "Turn a list into an Excel Table that grows by itself, and use its names in formulas. Then fill cells fast with Fill Series and Flash Fill, write your own number formats and manage colour rules.",
         "picture": {"src": "excel-expert/section-1-tables-and-fast-data-entry.svg", "width": 480, "height": 340,
                     "alt": "A blue and white Excel Table called Orders with a new row being added at the bottom. Under it is the formula =SUM(Orders[Total])"},
         "file": "section-1.json", "notes": "notes-1.json",
         "practice": {"file": "excel-expert/section-1-practice.xlsx", "answer": "excel-expert/section-1-model-answer.xlsx"}},
            {"number": 2, "title": "Workbooks for a Team", "summary": "Link workbooks, control when Excel calculates, let other people edit some cells, go back to an earlier version, and bring several sheets together.",
         "picture": {"src": "excel-expert/section-2-workbooks-for-a-team.svg", "width": 480, "height": 340,
                     "alt": "Three sheets, Harbour, Park and Station, with arrows into one summary sheet. A key and a padlock are beside it"},
         "file": "section-2.json", "notes": "notes-2.json",
         "practice": {"file": "excel-expert/section-2-practice.xlsx", "answer": "excel-expert/section-2-model-answer.xlsx", "data": "excel-expert/Costs.xlsx"}},
        {"number": 3, "title": "Dynamic Arrays", "summary": "Write one formula that fills many cells, and pull out the rows you need with FILTER. Then sort lists with SORT and SORTBY, take out repeats with UNIQUE, and make number lists and random numbers.",
         "picture": {"src": "excel-expert/section-3-dynamic-arrays.svg", "width": 480, "height": 340,
                     "alt": "One formula in the top cell of a column. A blue line and an arrow show that it fills all five cells"},
         "file": "section-3.json", "notes": "notes-3.json",
         "practice": {"file": "excel-expert/section-3-practice.xlsx", "answer": "excel-expert/section-3-model-answer.xlsx"}},
        {"number": 4, "title": "Formulas That Are Easy to Read", "summary": "Turn codes into words with SWITCH, name the parts of a formula with LET, and make your own functions with LAMBDA. Then work with today's date, working days and holidays.",
         "picture": {"src": "excel-expert/section-4-easy-to-read.svg", "width": 480, "height": 340,
                     "alt": "A long formula with cell names only, and under it the same formula with LET and clear words"},
         "file": "section-4.json", "notes": "notes-4.json",
         "practice": {"file": "excel-expert/section-4-practice.xlsx", "answer": "excel-expert/section-4-model-answer.xlsx"}},
        {"number": 5, "title": "Find and Fix Errors", "summary": "Trace where a number comes from, go through a formula step by step, and read the green triangles. Then watch important cells, find circular references and repair a broken workbook.",
         "picture": {"src": "excel-expert/section-5-find-and-fix-errors.svg", "width": 480, "height": 340,
                     "alt": "Two cells with blue arrows to a total. The total has a green triangle, and a magnifying glass is over it"},
         "file": "section-5.json", "notes": "notes-5.json",
         "practice": {"file": "excel-expert/section-5-practice.xlsx", "answer": "excel-expert/section-5-model-answer.xlsx"}},
        {"number": 6, "title": "Money and Forecasts", "summary": "Work out loan payments with PMT, find out how long a loan takes with NPER, test plans against your limits and build a loan table. Then compare good and bad months with Scenario Manager, and try many values with a Data Table.",
         "picture": {"src": "excel-expert/section-6-money-and-forecasts.svg", "width": 480, "height": 340,
                     "alt": "Five bars, one for each year of a loan. Each bar is lower than the one before. Above them is the formula =PMT(6%/12,5*12,-18000)"},
         "file": "section-6.json", "notes": "notes-6.json",
         "practice": {"file": "excel-expert/section-6-practice.xlsx", "answer": "excel-expert/section-6-model-answer.xlsx"}},
        {"number": 7, "title": "Expert Pivot Tables", "summary": "Group dates into months and numbers into sizes, show totals as percentages and running totals, and make new fields with a formula. Then filter with slicers, style a pivot chart, look behind any number and build a dashboard.",
         "picture": {"src": "excel-expert/section-7-expert-pivot-tables.svg", "width": 480, "height": 340,
                     "alt": "A long list of dates goes into a small pivot table with three months. Each month shows its sales and its share of the total"},
         "file": "section-7.json", "notes": "notes-7.json",
         "practice": {"file": "excel-expert/section-7-practice.xlsx", "answer": "excel-expert/section-7-model-answer.xlsx"}},
        {"number": 8, "title": "Expert Charts", "summary": "Draw histograms with your own bins, compare groups with box and whisker charts, and show how a total goes up and down with a waterfall chart. Then find where people stop with a funnel chart, show groups inside groups with a sunburst chart, and choose the right chart for each question.",
         "picture": {"src": "excel-expert/section-8-expert-charts.svg", "width": 480, "height": 340,
                     "alt": "Three small charts side by side: a histogram, a box and whisker chart with one dot, and a waterfall chart"},
         "file": "section-8.json", "notes": "notes-8.json",
         "practice": {"file": "excel-expert/section-8-practice.xlsx", "answer": "excel-expert/section-8-model-answer.xlsx"}},
        {"number": 9, "title": "Macros and VBA", "summary": "Record macros that repeat your steps, and learn when it is safe to enable them. Then read and change the VBA code, write a macro that checks every row of a list, and copy it to another workbook. You need Excel on a computer for some lessons.",
         "picture": {"src": "excel-expert/section-9-macros-and-vba.svg", "width": 480, "height": 340,
                     "alt": "A plain list, a key press and the same list with coloured headings and a late job marked. Under them is a line of VBA code"},
         "file": "section-9.json", "notes": "notes-9.json",
         "practice": {"name": "Project: Red Kite Couriers", "file": "excel-expert/Deliveries.xlsx", "answer": "excel-expert/section-9-model-answer.xlsx", "data": "excel-expert/Wednesday.xlsx", "data_name": "Second workbook", "code": "excel-expert/section-9-project-code.txt",
                      "more": [{"name": "Lessons 2 to 7: Copper Kettle Tea Shop", "file": "excel-expert/CopperKettle.xlsx", "answer": "excel-expert/section-9-lesson-code.txt", "data": "excel-expert/RiverShop.xlsx", "data_name": "Second workbook",
                                "text": "You make the macros yourself, so the files have none. The model answer is the code as text."}]}},
        {"number": 10, "title": "Practice Exams and Certificate", "summary": "See how the MO-211 exam works, and do two full practice exams of 20 tasks with a timer. The result page shows what to study next. Then answer the final quiz and print your certificate.",
         "picture": {"src": "excel-expert/section-10-practice-exams.svg", "width": 480, "height": 340,
                     "alt": "A clock with 50 minutes, a list of tasks with ticks and one flag, and a bar for each exam area"},
         "file": "section-10.json", "notes": "notes-10.json",
         "practice": {"name": "Practice Exam A: Second Page Bookshop", "file": "excel-expert/section-10-exam-a.xlsx", "answer": "excel-expert/section-10-exam-a-model-answer.xlsx", "data": "excel-expert/Suppliers.xlsx",
                      "text": "It has the 20 tasks of the exam and one extra macro job. Save the source workbook in the same folder.",
                      "more": [{"name": "Practice Exam B: Anchor Street Hostel", "file": "excel-expert/section-10-exam-b.xlsx", "answer": "excel-expert/section-10-exam-b-model-answer.xlsx", "data": "excel-expert/Bills.xlsx",
                                "text": "It has the 20 tasks of the exam and one extra macro job. Save the source workbook in the same folder."}]}},
        {"number": 11, "title": "Bonus: Power Query", "summary": "Clean messy lists with steps that Excel remembers, put lists under each other, bring prices from another list and turn a crosstab into a list. Then add new data and let one click do all the work again. You need Excel for this section.",
         "picture": {"src": "excel-expert/section-11-power-query.svg", "width": 480, "height": 340,
                     "alt": "Two messy lists go into a box with three steps: clean, join, refresh. One clean table comes out"},
         "file": "section-11.json", "notes": "notes-11.json",
         "practice": {"name": "Project: Velvet Curtain Cinemas", "file": "excel-expert/VelvetCurtain.xlsx", "answer": "excel-expert/section-11-model-answer.xlsx", "code": "excel-expert/section-11-project-code.txt", "code_name": "Power Query code",
                      "more": [{"name": "Lessons 1 to 6: Bramble Stitch Yarn Shop", "file": "excel-expert/BrambleStitch.xlsx", "answer": "excel-expert/section-11-lesson-code.txt", "data": "excel-expert/BrambleWeeks.zip",
                                "text": "You make the queries yourself, so the files have none. The model answer is the code of the finished queries as text."}]}},
        {"number": 12, "title": "Bonus: Power Pivot and Python", "summary": "Put several tables in one Data Model, link them and make one pivot table from all of them. Write measures that work in every cell, change their filters with CALCULATE, and try a little Python. You need Excel for Windows for most of this section.",
         "picture": {"src": "excel-expert/section-12-power-pivot-and-python.svg", "width": 480, "height": 340,
                     "alt": "A table Orders in the middle, linked to the tables Products and Shops. Under them are a measure and a line of Python code"},
         "file": "section-12.json", "notes": "notes-12.json",
         "practice": {"name": "Project: Thistledown Ferries", "file": "excel-expert/ThistledownFerries.xlsx", "answer": "excel-expert/section-12-model-answer.xlsx", "code": "excel-expert/section-12-project-code.txt", "code_name": "DAX and Python code",
                      "more": [{"name": "Lessons 1 to 5: Juniper Soap Works", "file": "excel-expert/JuniperSoap.xlsx", "answer": "excel-expert/section-12-lesson-code.txt",
                                "text": "You make the Data Model yourself, so the file has none. The model answer is the finished code as text."}]}},
    ],
}


def main():
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "course.json")


if __name__ == "__main__":
    main()
