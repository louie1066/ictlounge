"""Writes content/excel-igcse/course.json (Excel for IGCSE ICT: course page text, the "before you start" box, the self-check quiz and the section list).
Run: python3 scripts/make_excel_igcse_course.py
Sections 1 to 6 have lessons so far. The other sections show as "Coming soon" on the course page until their pull requests are merged.
The "Check what you know" questions use Excel Basic lessons for their links; the right answer is always listed first (generate.py places it)."""
import json
from pathlib import Path

XC = Path(__file__).resolve().parent.parent / "content" / "excel-igcse"
B = "../excel-course/"

COURSE = {
    "title": "Excel for IGCSE ICT: Spreadsheets the Exam Way",
    "page_title": "Excel for IGCSE ICT: Free Spreadsheet Practice Course",
    "intro": "Ready to go further with Excel? This course builds on Excel Basic and gets you ready for the spreadsheet tasks in the IGCSE ICT exam. You practise in a spreadsheet right on the page, with instant checks, and each section ends with an exam-style task, an exam tip and a practice file to try in Microsoft Excel.",
    "description": "A free spreadsheet course for IGCSE ICT students and adults who know the basics. Practise models, insert and delete, CSV files and more in a spreadsheet on the page, with exam-style tasks, exam tips and practice files.",
    "level": "IGCSE ICT",
    "teaches": "Microsoft Excel for the IGCSE ICT spreadsheet exam: spreadsheet models, absolute references, insert and delete, CSV files, accurate data entry, named ranges, rounding, counting, conditional totals, IF, lookups, filters, validation and printing",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Excel are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after Excel Basic. The lessons use Microsoft 365 Excel for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Excel. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a small spreadsheet to try: click a cell, type, and press <strong>Enter</strong>.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a sheet will show and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a spreadsheet with a <strong>Name Box</strong> and a <strong>formula bar</strong>, like Excel. <strong>Submit</strong> checks your cells and tells you what to fix. <strong>Show formulas</strong> shows what is typed in every cell.",
        "<strong>Exam tips:</strong> amber <strong>Exam tip</strong> boxes show what earns marks. Each section ends with an exam-style task and a practice file with a model answer to try in Excel itself.",
        "<strong>Save:</strong> your progress and your cells are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset sheet</strong> brings back the starting cells.",
    ],
    "should_know": {
        "intro": "This course takes the Excel Basic skills for granted. You should be able to:",
        "items": [
            {"text": "name a cell such as B3, and type text and numbers;", "link": "Excel Basic, Section 1", "href": B + "index.html#section-1"},
            {"text": "type a formula that starts with =, and use SUM and AVERAGE;", "link": "Excel Basic, Sections 2 and 3", "href": B + "index.html#section-2"},
            {"text": "copy a formula with the fill handle, and use $ in a reference;", "link": "Excel Basic, Section 4", "href": B + "index.html#section-4"},
            {"text": "format cells, sort a table, and use a simple IF.", "link": "Excel Basic, Sections 5, 6 and 8", "href": B + "index.html#section-5"},
        ],
    },
    "selfcheck": {
        "intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the Excel Basic lesson that teaches it.",
        "questions": [
            {"ask": "Which cell is in column C and row 4?", "options": ["C4", "4C", "D3", "C-4"], "skill": "Cells, Rows and Columns", "href": B + "cells-rows-and-columns.html"},
            {"ask": "You type a number in a cell and press Enter. Which side of the cell does the number line up on?", "options": ["The right", "The left", "The middle", "It changes each time"], "skill": "Typing Text and Numbers", "href": B + "typing-text-and-numbers.html"},
            {"ask": "Which formula adds up the numbers in B2 to B9?", "options": ["=SUM(B2:B9)", "=SUM(B2,B9)", "=ADD(B2:B9)", "=B2:B9"], "skill": "SUM and AutoSum", "href": B + "sum-and-autosum.html"},
            {"ask": "What does the fill handle (the small square at the corner of a cell) do?", "options": ["Copies the cell into the cells you drag over", "Opens the number format menu", "Sorts the column from A to Z", "Deletes the selected cells"], "skill": "The Fill Handle", "href": B + "the-fill-handle.html"},
            {"ask": "Column B has prices and B1 holds a rate. Which formula in C4 can be copied down and still use B1?", "options": ["=B4*$B$1", "=B4*B1", "=B$4*B1", "=$B4*B1"], "skill": "Absolute References", "href": B + "absolute-references.html"},
            {"ask": "How do you show the number 0.5 as 50%?", "options": ["Apply the Percentage number format", "Merge and Centre the cell", "Sort the column from A to Z", "Press the Delete key"], "skill": "Number Formats", "href": B + "number-formats.html"},
            {"ask": "You sort a table by the Score column, largest first. What happens to the names?", "options": ["Each name moves with its own score", "The names stay where they are", "The names are sorted on their own", "The names are deleted"], "skill": "Keep Rows Together", "href": B + "keep-rows-together.html"},
            {"ask": "B2 holds 50. What does =IF(B2>=50,\"Pass\",\"Fail\") show?", "options": ["Pass", "Fail", "50", "TRUE"], "skill": "IF: Pass or Try Again", "href": B + "the-if-function.html"},
        ],
    },
    "sections": [
        {"number": 1, "title": "Spreadsheet Models", "summary": "See how a model uses formulas, recap brackets, powers and $, insert and delete cells, type data accurately and open a CSV file.",
         "picture": {"src": "excel-igcse/section-1-spreadsheet-models.svg", "width": 480, "height": 340,
                     "alt": "A small spreadsheet with a price of 4, 30 tickets sold and an income of 120, and a note that asking what if the price is 5 gives an income of 150"},
         "file": "section-1.json", "notes": "notes-1.json",
         "practice": {"file": "excel-igcse/section-1-practice.xlsx", "answer": "excel-igcse/section-1-model-answer.xlsx"}},
        {"number": 2, "title": "Named Cells and Ranges", "summary": "Give a cell or a range a name, and use the name in formulas.",
         "picture": {"src": "excel-igcse/section-2-named-cells-and-ranges.svg", "width": 480, "height": 340,
                     "alt": "A small sheet with a tax rate of 0.2 in B1. The Name Box shows the name Rate, and the formula =B2*Rate is easy to read"},
         "file": "section-2.json", "notes": "notes-2.json",
         "practice": {"file": "excel-igcse/section-2-practice.xlsx", "answer": "excel-igcse/section-2-model-answer.xlsx"}},
        {"number": 3, "title": "Rounding and Counting", "summary": "Use INT and ROUND, count numbers, text and blanks, and COUNTIF.",
         "picture": {"src": "excel-igcse/section-3-rounding-and-counting.svg", "width": 480, "height": 340,
                     "alt": "A small sheet with a cost of 2.988 that ROUND turns into 2.99, and a COUNTIF that counts 5 fiction books"},
         "file": "section-3.json", "notes": "notes-3.json",
         "practice": {"file": "excel-igcse/section-3-practice.xlsx", "answer": "excel-igcse/section-3-model-answer.xlsx"}},
        {"number": 4, "title": "Conditional Totals", "summary": "Add, count or average only the rows that meet one or more conditions, with SUMIF, SUMIFS, COUNTIFS, AVERAGEIF and AVERAGEIFS, plus not tests and empty cells.",
         "picture": {"src": "excel-igcse/section-4-conditional-totals.svg", "width": 480, "height": 340,
                     "alt": "A small sheet with two Drink rows worth 30 and 22.5 and one Food row worth 18. SUMIF adds only the Drink rows to give 52.5, and AVERAGEIF averages only the Drink rows"},
         "file": "section-4.json", "notes": "notes-4.json",
         "practice": {"file": "excel-igcse/section-4-practice.xlsx", "answer": "excel-igcse/section-4-model-answer.xlsx"}},
        {"number": 5, "title": "Decisions", "summary": "Make a spreadsheet decide with IF, nested IF, AND, OR, NOT and blank tests.",
         "picture": {"src": "excel-igcse/section-5-decisions.svg", "width": 480, "height": 340,
                     "alt": "IF asks whether B2 is 10 or more. True leads to Award and false leads to Keep going"},
         "file": "section-5.json", "notes": "notes-5.json",
         "practice": {"file": "excel-igcse/section-5-practice.xlsx", "answer": "excel-igcse/section-5-model-answer.xlsx"}},
        {"number": 6, "title": "Lookups", "summary": "Find a value in a table with VLOOKUP, HLOOKUP and XLOOKUP, skip empty rows with IF, and use a table on another sheet or in a CSV file.",
         "picture": {"src": "excel-igcse/section-6-lookups.svg", "width": 480, "height": 340,
                     "alt": "A price table with the code MUG found in the first column and its price 4 read from the third column by a VLOOKUP formula"},
         "file": "section-6.json", "notes": "notes-6.json",
         "practice": {"file": "excel-igcse/section-6-practice.xlsx", "answer": "excel-igcse/section-6-model-answer.xlsx"}},
        {"number": 7, "title": "Interrogating and Checking Data", "summary": "Filter with AND, OR, NOT and wildcards, sort on two levels, check data with validation rules, and plan tests with normal, extreme and abnormal data.",
         "picture": {"src": "excel-igcse/section-7-interrogating-data.svg", "width": 480, "height": 340,
                     "alt": "A table of bookings filtered to show only two kayaks, next to a validation rule that accepts 8 people and rejects 9"},
         "file": "section-7.json", "notes": "notes-7.json",
         "practice": {"file": "excel-igcse/section-7-practice.xlsx", "answer": "excel-igcse/section-7-model-answer.xlsx"}},
        {"number": 8, "title": "Presenting and Printing", "summary": "Format a sheet for printing, set up the page, and print values and formulas."},
    ],
}


def main():
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "course.json")


if __name__ == "__main__":
    main()
