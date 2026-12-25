"""Writes content/excel-advanced/course.json (Excel Advanced for A-Level IT: course page text, "Before you start", the self-check quiz and the section list).
Run: python3 scripts/make_excel_advanced_course.py
Only sections with a "file" have lessons; the others show as "Coming soon" on the course page. The right answer is always listed first (generate.py places it)."""
import json
from pathlib import Path

XC = Path(__file__).resolve().parent.parent / "content" / "excel-advanced"
B, M = "../excel-course/", "../excel-igcse/"

SOON = []
COURSE = {
    "title": "Excel Advanced: Spreadsheets for A-Level IT",
    "page_title": "Excel Advanced: Free Course for A-Level IT",
    "intro": "Take your Excel skills to the next level. This course follows the spreadsheet topics in Cambridge International AS and A Level Information Technology (9626), and it is just as useful for adults who already know the basics. You practise in a spreadsheet right on the page, with instant checks. Each section ends with an exam-style task and a practice file to try in Microsoft Excel. The last section has two full exam-style papers and a certificate.",
    "description": "A free advanced Excel course for A-Level IT (9626) students and adults. Practise lookups, pivot tables, exam charts and what-if models on the page, with instant checks, two exam-style papers and a certificate.",
    "level": "A Level",
    "teaches": "Microsoft Excel for Cambridge International AS and A Level IT: mixed references, formulas and names across sheets, freeze panes, comments and notes, cell, sheet and workbook protection, designing a spreadsheet for its users, text functions, dates and times, IFS, MAXIFS, MINIFS and error handling, INDEX, MATCH, LOOKUP, two-way lookups and TRANSPOSE, importing text files, Text to Columns, Remove Duplicates and combining data from two sources, SUBTOTAL, subtotals and grouped rows, pivot tables and pivot charts, comparative and combination charts, secondary axes, axis scales, chart labels and pie sectors, what-if models, scenarios, Goal Seek and testing a model",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Excel are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after Excel Intermediate. The lessons use Microsoft 365 Excel for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Excel. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a small spreadsheet to try, and some have two sheets with tabs.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a sheet will show and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a spreadsheet with a <strong>Name Box</strong>, a <strong>formula bar</strong> and the Excel buttons you need. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>Exam tips:</strong> amber <strong>Exam tip</strong> boxes show what earns marks. Each section ends with an exam-style task and a practice file with a model answer.",
        "<strong>Save:</strong> your progress and your sheets are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset sheet</strong> brings back the starting cells.",
    ],
    "should_know": {
        "intro": "This course takes the Excel Intermediate skills for granted. You should be able to:",
        "items": [
            {"text": "copy a formula, and use $ to lock a reference such as $E$1;", "link": "Excel Basic, Section 4", "href": B + "index.html#section-4"},
            {"text": "name a cell or range and use the name in a formula;", "link": "Excel Intermediate, Section 2", "href": M + "index.html#section-2"},
            {"text": "use IF, SUMIFS, COUNTIFS and a lookup function;", "link": "Excel Intermediate, Sections 4 to 6", "href": M + "index.html#section-4"},
            {"text": "sort and filter a table, and add a validation rule.", "link": "Excel Intermediate, Section 7", "href": M + "index.html#section-7"},
        ],
    },
    "selfcheck": {
        "intro": "Six quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.",
        "questions": [
            {"ask": "C4 holds =B4*$E$1. You copy it to C5. What does C5 hold?", "options": ["=B5*$E$1", "=B4*$E$1", "=B5*$E$2", "=B5*E2"], "skill": "Absolute References", "href": B + "absolute-references.html"},
            {"ask": "B2:B9 has the name Sold. Which formula adds up those cells?", "options": ["=SUM(Sold)", "=SUM(\"Sold\")", "=Sold", "=SUM(B:Sold)"], "skill": "Using Names in Formulas", "href": M + "using-names-in-formulas.html"},
            {"ask": "Which function adds up rows that meet two conditions?", "options": ["SUMIFS", "SUMIF", "COUNTIFS", "SUM"], "skill": "SUMIFS: Two Conditions", "href": M + "SUMIFS_LINK"},
            {"ask": "In =VLOOKUP(A2,$F$2:$H$9,3,FALSE), what does the 3 mean?", "options": ["Take the answer from the third column of the table", "Look at three rows", "Round to 3 decimal places", "Find the third match"], "skill": "VLOOKUP: Find a Row", "href": M + "VLOOKUP_LINK"},
            {"ask": "What does =IF(AND(B2>10,B2<20),\"Yes\",\"No\") show when B2 holds 20?", "options": ["No", "Yes", "TRUE", "20"], "skill": "AND Inside IF", "href": M + "AND_LINK"},
            {"ask": "A cell should accept only whole numbers from 1 to 5. Which tool do you use?", "options": ["Data Validation", "Conditional Formatting", "Filter", "Number Format"], "skill": "Data validation", "href": M + "VALID_LINK"},
        ],
    },
    "next_course": {"href": "../excel-expert/index.html", "label": "Next: Excel Expert", "also": {"href": "../sql-course/index.html", "label": "Or go to SQL Basic"}},
    "sections": [
        {"number": 1, "title": "Bigger Workbooks", "summary": "Fill a grid with one formula, work across sheets, freeze headings, add notes, and protect cells, sheets and workbooks.",
         "picture": {"src": "excel-advanced/section-1-bigger-workbooks.svg", "width": 480, "height": 340,
                     "alt": "A price grid filled by one formula, =$A2*B$1, with two sheet tabs called Orders and Prices under it and a padlock beside it"},
         "file": "section-1.json", "notes": "notes-1.json",
         "practice": {"file": "excel-advanced/section-1-practice.xlsx", "answer": "excel-advanced/section-1-model-answer.xlsx"}},
        {"number": 2, "title": "Working with Text", "summary": "Take text apart and join it with LEFT, RIGHT, MID, FIND and &, and turn text into numbers.",
         "picture": {"src": "excel-advanced/section-2-working-with-text.svg", "width": 480, "height": 340,
                     "alt": "The code LIS-0450-X split into three parts: LEFT gives LIS, MID gives 450 and RIGHT gives X. Under it is a formula that joins text"},
         "file": "section-2.json", "notes": "notes-2.json",
         "practice": {"file": "excel-advanced/section-2-practice.xlsx", "answer": "excel-advanced/section-2-model-answer.xlsx"}},
        {"number": 3, "title": "Dates and Times", "summary": "See how Excel stores dates and times, take dates apart, build new ones, and work out hours and pay.",
         "picture": {"src": "excel-advanced/section-3-dates-and-times.svg", "width": 480, "height": 340,
                     "alt": "A calendar page for Sunday 14 March 2027 with its serial number 46460, and a clock at 9:30. Under them is a formula that works out decimal hours"},
         "file": "section-3.json", "notes": "notes-3.json",
         "practice": {"file": "excel-advanced/section-3-practice.xlsx", "answer": "excel-advanced/section-3-model-answer.xlsx"}},
        {"number": 4, "title": "Smarter Decisions and Errors", "summary": "Use IFS, MAXIFS, MINIFS and MAXA, replace error codes with clear messages, and colour rows with your own rule.",
         "picture": {"src": "excel-advanced/section-4-smarter-decisions.svg", "width": 480, "height": 340,
                     "alt": "IFS gives Gold, Silver or Bronze from three tests. IFERROR turns #DIV/0! into the message No laps. A red box holds a rule that colours a row"},
         "file": "section-4.json", "notes": "notes-4.json",
         "practice": {"file": "excel-advanced/section-4-practice.xlsx", "answer": "excel-advanced/section-4-model-answer.xlsx"}},
        {"number": 5, "title": "Advanced Lookups", "summary": "Find any value with MATCH and INDEX, look up in two directions, use LOOKUP for bands, and turn a table round.",
         "picture": {"src": "excel-advanced/section-5-advanced-lookups.svg", "width": 480, "height": 340,
                     "alt": "A price table with the Cove row and the Car column coloured. They meet at 31. Under it is the formula INDEX with two MATCH functions"},
         "file": "section-5.json", "notes": "notes-5.json",
         "practice": {"file": "excel-advanced/section-5-practice.xlsx", "answer": "excel-advanced/section-5-model-answer.xlsx"}},
        {"number": 6, "title": "Cleaning and Combining Data", "summary": "Import text files, split and join fields, fix mistakes, remove duplicates and bring two sources together.",
         "picture": {"src": "excel-advanced/section-6-cleaning-data.svg", "width": 480, "height": 340,
                     "alt": "A messy list with Med, Medium and a repeated Ana goes through an arrow and becomes a clean list with three different people and one spelling of Medium"},
         "file": "section-6.json", "notes": "notes-6.json",
         "practice": {"file": "excel-advanced/section-6-practice.xlsx", "answer": "excel-advanced/section-6-model-answer.xlsx", "data": "excel-advanced/section-6-desk.txt",
                      "pack": {"file": "data-packs/clean-up-the-shop-sales-pack.zip", "title": "Clean Up the Shop Sales", "text": "has 250 shop orders with 29 mistakes to fix, a worksheet, a help sheet and the answers."}}},
        {"number": 7, "title": "Summarising Data", "summary": "Add up filtered rows with SUBTOTAL, add subtotals and groups to a list, and summarise data with pivot tables and pivot charts.",
         "picture": {"src": "excel-advanced/section-7-summarising-data.svg", "width": 480, "height": 340,
                     "alt": "A long list of stalls goes through an arrow and becomes a short list with one total for Books, Cakes and Toys and a grand total of 265"},
         "file": "section-7.json", "notes": "notes-7.json",
         "practice": {"file": "excel-advanced/section-7-practice.xlsx", "answer": "excel-advanced/section-7-model-answer.xlsx"}},
        {"number": 8, "title": "Exam Charts", "summary": "Draw comparative and combination charts from separate ranges, add a secondary axis, set the scale, add labels and pull out a pie sector.",
         "picture": {"src": "excel-advanced/section-8-exam-charts.svg", "width": 480, "height": 340,
                     "alt": "A combination chart with blue columns from Monday to Friday and an orange line. The columns use the scale on the left and the line uses the scale on the right"},
         "file": "section-8.json", "notes": "notes-8.json",
         "practice": {"file": "excel-advanced/section-8-practice.xlsx", "answer": "excel-advanced/section-8-model-answer.xlsx"}},
        {"number": 9, "title": "What-if Models and Final Paper", "summary": "Build a model with costs and profit, compare scenarios, work backwards with Goal Seek and test your model. Then do two exam-style papers, take the final quiz and get your certificate.",
         "picture": {"src": "excel-advanced/section-9-what-if-models.svg", "width": 480, "height": 340,
                     "alt": "A model with inputs on the left and a profit on the right. A blue arrow says What if and goes from the inputs to the profit. An orange arrow says Goal Seek and goes back"},
         "file": "section-9.json", "notes": "notes-9.json",
         "practice": {"name": "Paper 1: Riverside Open-air Theatre", "text": "It holds the whole paper, so you can try it in the real program.",
                      "file": "excel-advanced/section-9-paper-1-practice.xlsx", "answer": "excel-advanced/section-9-paper-1-model-answer.xlsx",
                      "more": [{"name": "Paper 2: Fix-It Cafe", "text": "It holds the whole paper, so you can try it in the real program.",
                                "file": "excel-advanced/section-9-paper-2-practice.xlsx", "answer": "excel-advanced/section-9-paper-2-model-answer.xlsx", "data": "excel-advanced/section-9-harbour.txt"}]}},
    ] + [{"number": n, "title": a, "summary": b} for n, (a, b) in enumerate(SOON, 10)],
}


def lesson_ids(*sections):
    root = XC.parent / "excel-igcse"
    return {les["title"]: les["id"] for n in sections for les in json.loads((root / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]}


def main():
    ids = lesson_ids(4, 5, 6, 7)
    text = json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n"
    for mark, title in (("SUMIFS_LINK", "SUMIFS: Two Conditions"), ("VLOOKUP_LINK", "VLOOKUP: Find a Row"), ("AND_LINK", "AND Inside IF"), ("VALID_LINK", "Validation Rules and Test Plans")):
        text = text.replace(mark, ids[title] + ".html")
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "course.json").write_text(text, encoding="utf-8")
    print("wrote", XC / "course.json")


if __name__ == "__main__":
    main()
