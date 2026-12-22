"""Builds content/excel-advanced/section-6.json (Excel Advanced, Section 6 Cleaning and Combining Data). Run: python3 scripts/make_excel_advanced_section6.py
Diagrams: scripts/make_excel_advanced_diagrams.py 6. Notes: scripts/make_excel_advanced_notes6.py. Practice files: scripts/make_excel_advanced_practice.py 6.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), topic 17 (clean and split data, combine fields, compare and bring together two sources) and 8.3 (import
csv and txt). All data and tasks are original. The key word cards (T) and Remember sentences (REM) are as Mark approved them on 22 Dec 2026: do not reword them.
Microsoft support pages: opening a .txt starts the Text Import Wizard, a .csv opens without it; the text qualifier; Remove Duplicates keeps the first one;
Replace is Ctrl + H (Mac: Control + H). Capitals are ignored and an extra space counts in Remove Duplicates (codingtemple.com, coddy.tech)."""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, col, balance, on_sheet  # noqa: E402
from make_excel_advanced_section2 import grid, one, down, filled, table  # noqa: E402

T = {
    "Text file (.txt)": ("A file that holds plain text only, with no colours and no formulas.", "visits.txt", None),
    "Field": ("One kind of fact, such as a name or a date. Each field gets its own column.", "Name, Joined, Level", None),
    "Delimiter": ("The character that separates the fields, such as a tab, comma or semicolon.", "0041;Ana;Expert", ";"),
    "Text Import Wizard": ("The steps Excel shows when you open a .txt file.", "delimiter, column types, Finish", None),
    "Column data format": ("Tells Excel to treat a column as General, Text or Date.", "Date: DMY", None),
    "Leading zero": ("A zero at the start of a code, such as 0041.", "0041", "00"),
    "Text to Columns": ("Splits the text in one column into several columns.", "Ana Reyes becomes Ana and Reyes", None),
    "Destination": ("The first cell where the split data will go.", "B2", None),
    "Fixed width": ("Splits the text at set positions, not at a delimiter.", "LX0417 becomes LX and 0417", None),
    "Helper column": ("An extra column that holds a formula while you work.", '=B2&" "&A2', None),
    "Paste Values": ("Pastes the answers without the formulas.", "Ana Reyes, not =A2&\" \"&B2", None),
    "Data cleaning": ("Finding and fixing mistakes in data before you use it.", "Med becomes Medium", None),
    "Inconsistent data": ("The same thing written in different ways, such as Yes, Y and yes.", "Medium, Med, M", None),
    "Replace All": ("Changes every match in one go.", "Find Med, replace with Medium", None),
    "Duplicate": ("A record that is in the list more than once.", "Ana, Art and Ana, Art", None),
    "Remove Duplicates": ("Deletes repeated rows and keeps the first one.", "Data > Remove Duplicates", None),
    "Unique field": ("A field that is different for every record, such as a member number.", "0041, 0058, 0107", None),
    "Append": ("To add the records from one list under another list.", "4 rows + 3 rows = 7 rows", None),
    "Shared field": ("A field that is in both lists, used to match the records.", "the member number", None),
    "Unmatched record": ("A record that is in one list but not in the other.", "Not paid", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "Look at the file first to see which delimiter it uses.",
       "Check the preview. If everything is in one column, you chose the wrong delimiter.",
       "Save the file as .xlsx after you import it.",
       "Import codes and phone numbers as Text, or Excel removes the leading zeros.",
       "Choose the date order that the file uses, such as DMY. The wrong order can swap the day and the month.",
       "A .csv file opens without the wizard, so you cannot choose the column types.",
       "Leave enough empty columns on the right, or the split data can replace what is there.",
       "Text to Columns replaces the original column unless you change the Destination.",
       "Text to Columns does not update. If the original text changes, split it again.",
       "Use &amp; to combine fields, and add the space or dash yourself.",
       "Paste the values before you delete the original columns, or the formulas show #REF!.",
       "Keep a copy of the original data before you clean it.",
       "Use a filter list to see every different spelling in a column.",
       "Replace All can change part of a longer word. Tick \"Match entire cell contents\" to change whole cells only.",
       "Clean the data first. \"Ana\" and \"Ana \" with an extra space do not count as duplicates.",
       "Only the columns you tick are compared, but the whole row of the list is removed.",
       "Two people can have the same name. Tick a unique field, or tick every column.",
       "Capital letters make no difference: ANA and Ana count as duplicates.",
       "Put the columns in the same order before you append one list to another.",
       "Match on a unique field, not on a name.",
       "The shared field must be the same type in both lists: the text 0041 does not match the number 41.",
       "Check both ways. Each list can have records that the other one does not."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
OPEN_BOX = {"path": "File > Open > Browse", "note": "Change the file type from <strong>All Excel Files</strong> to <strong>Text Files</strong>, then choose the .txt file. Excel shows the wizard in <strong>three steps</strong>. This page puts them in one box."}
SAVE_BOX = {"path": "File > Save As > Excel Workbook (*.xlsx)", "note": "After you import a .txt file, it is still a text file. The name at the top of the window ends in <strong>.txt</strong>."}
PQ_BOX = {"path": "Data > Get & Transform Data > From Text/CSV", "note": "This newer way uses a tool called <strong>Power Query</strong>. It works for .txt and .csv files. To use the wizard with a .csv file, change the end of its name to <strong>.txt</strong> first."}
SPLIT_BOX = {"path": "Data > Data Tools > Text to Columns", "note": "Step 1 asks for <strong>Delimited</strong> or <strong>Fixed width</strong>. The <strong>Destination</strong> box is in step 3."}
FIX_BOX = {"path": "Data > Data Tools > Text to Columns > Fixed width", "note": "Click in the preview to add a line where the text must split. Double-click a line to remove it."}
PV_BOX = {"path": "Home > Paste > Values", "win": "Ctrl + Shift + V", "note": "In <strong>older Excel</strong>, use <strong>Paste Special > Values</strong>. On a Mac, press <kbd>Control</kbd> + <kbd>Command</kbd> + <kbd>V</kbd> to open Paste Special."}
REP_BOX = {"path": "Home > Find & Select > Replace", "win": "Ctrl + H", "note": "Click <strong>Options</strong> to see <strong>Match case</strong> and <strong>Match entire cell contents</strong>. On a Mac, press <kbd>Control</kbd> + <kbd>H</kbd>."}
COPY_BOX = {"mouse": "Right-click the sheet tab, then choose Move or Copy. Tick Create a copy.", "note": "Clean the copy. If something goes wrong, the original is still there."}
DUP_BOX = {"path": "Data > Data Tools > Remove Duplicates", "note": "To look before you delete, use <strong>Home > Conditional Formatting > Highlight Cells Rules > Duplicate Values</strong>. It colours the repeated values."}
CON_BOX = {"path": "Data > Data Tools > Consolidate", "note": "Consolidate is a different tool. It adds up the numbers from tables that have the same layout, such as one sheet for each month."}
EXAM_IMPORT = {"exam": True, "title": "Exam tip: plan the columns", "note": "Before you click <strong>Finish</strong>, look at every column. Codes and phone numbers are <strong>Text</strong>. Dates need the order that is in the file."}
EXAM_CHECK = {"exam": True, "title": "Exam tip: count the rows", "note": "Write down how many rows there are before and after you clean the data. If too many rows are gone, press <kbd>Ctrl</kbd> + <kbd>Z</kbd> and look at your ticks again."}

BOLD = ["A1", "B1", "C1", "D1", "E1", "F1", "G1"]


def data(cells, cols, rows, adv, widths=None, **kw):
    """A sheet with data tools: every cell can be changed."""
    return sheet(cells, cols, rows, adv=adv, widths=widths or {}, **({"bold": [k for k in BOLD if k in cells]} | kw))


def txt(name, lines, cols, widths, cells=None):
    """A sheet with a text file to import."""
    return data(cells or {}, cols, len(lines) + 1, ["import"], widths, bold=BOLD[:cols], txt={"name": name, "lines": lines})


def plain(cells, rows, label, show=None):
    """The cells show exactly this. They can be typed, imported or worked out."""
    return fix(chk("values", cells, label, "{got}.", is_=rows, exact=True)) | ({"show": show} if show else {})


def nof(cells):
    return chk("no_formulas", cells, f"{cells} holds values, not formulas", "{got}.")


def d(text):
    """The serial number of a date written as 03/04/2026."""
    a, b, c = (int(x) for x in text.split("/"))
    return (date(c, b, a) - date(1899, 12, 30)).days


def rows_of(lines, sep, dates=()):
    """The rows of a text file as the checks want them: dates (column numbers) become serial numbers and numbers become numbers."""
    out = []
    for n, line in enumerate(lines):
        out.append([v if n == 0 else d(v) if c in dates else v for c, v in enumerate(line.split(sep))])
    return out


# ---------- The exam workbook (all made up) ----------
DESK = ["No;Name;Joined;Level", "0041;Reyes, Ana;03/04/2026;Beginner", "0107;Silva, Bo;11/01/2026;Beg", "0058;Okoro, Chidi;25/02/2026;Expert", "0041;Reyes, Ana;03/04/2026;Beginner",
        "0093;Novak, Dana;07/05/2026;Exp", "0107;Silva, Bo;11/01/2026;Beginner", "0122;Haddad, Elias;30/06/2026;Beginner", "0088;Moreau, Fleur;12/03/2026;Expert"]
ONLINE = [("0058", 45), ("0041", 30), ("0150", 45), ("0122", 30)]
FULL = {"Beg": "Beginner", "Exp": "Expert"}
CLEAN = list(dict.fromkeys(tuple(FULL.get(v, v) for v in ln.split(";")) for ln in DESK[1:]))
NDESK, NCLEAN = len(DESK), len(CLEAN) + 1       # last rows, before and after cleaning
FEES = [dict(ONLINE).get(r[0], "Not paid") for r in CLEAN]
WHO = [next((r[1] for r in CLEAN if r[0] == no), "Not in desk list") for no, _ in ONLINE]
FEE = '=XLOOKUP(A{r},Online!$A$2:$A$5,Online!$B$2:$B$5,"Not paid")'
WHOFX = f'=XLOOKUP(A{{r}},Desk!$A$2:$A${NCLEAN},Desk!$B$2:$B${NCLEAN},"Not in desk list")'
E_W = {"A": 60, "B": 118, "C": 92, "D": 84, "E": 84, "F": 88, "G": 76}
SPLIT_NAMES = f"Split B2:B{NDESK} by Comma and Space, one, to E2"


def desk(clean=False, fees=False):
    """The Desk sheet after part 1. clean: after steps 1 and 2 of part 2; fees: with the fee formulas."""
    rows = [list(r) for r in CLEAN] if clean else [ln.split(";") for ln in DESK[1:]]
    cells = table(["No", "Name", "Joined", "Level", "Surname", "First name", "Fee"], [["'" + r[0], *r[1:], *r[1].split(", ")] for r in rows])
    return cells | (filled("G", FEE, 2, NCLEAN) if fees else {})


def online(done=False):
    return table(["No", "Fee", "Name"], [["'" + a, str(b)] for a, b in ONLINE]) | (filled("C", WHOFX, 2, 5) if done else {})


def second(name, cells, cols, rows, tab, **kw):
    return {"name": name, "tab": tab, "cells": cells, "cols": cols, "rows": rows, "edit": True, "bold": [k for k in BOLD if k in cells]} | kw


def lessons():
    out = []

    # ---------- Lesson 1: import a text file ----------
    visits = ["Day\tVisitors\tShop", "Mon\t84\t310", "Tue\t67\t255", "Wed\t120\t480", "Thu\t95\t362"]
    plants = ["Plant;Height;Water", "Fern;40;Daily", "Cactus;15;Monthly", "Ivy;90;Weekly", "Orchid;35;Weekly"]
    guests = ["Guest,Table,Meal", '"Reyes, Ana",4,Fish', '"Silva, Bo",2,Pasta', '"Novak, Dana",4,Pasta']
    parts = ["Part|Size|Stock", "Tyre|26|14", "Chain|9|30", "Pedal|10|8", "Saddle|7|5"]
    pets = ["Pet;Type;Age", "Rolo;Dog;4", "Misty;Cat;9", "Bean;Rabbit;2"]
    out.append({
        "id": "import-a-text-file", "title": "Import a Text File",
        "summary": "Open a .txt file in Excel and put each field in its own column.",
        "steps": [
            {"type": "learn", "title": "From a text file to a sheet",
             "html": "<p>Many programs can save their data as a text file. This one counts the visitors to a museum. Each line is one day.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Look at the file above the sheet. A tab separates the fields.</li><li>Click <strong>Open visits.txt</strong>.</li><li><strong>Tab</strong> is already ticked. Check the preview, then click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Text file (.txt)"), term("Field"), term("Text Import Wizard")],
             "image": img("text-file-to-columns", "A text file with the line 0041;Ana;Expert. Each semicolon starts a new field, so 0041, Ana and Expert go in three columns"),
             "sheet": txt("visits.txt", visits, 4, {"A": 72, "B": 84, "C": 72}),
             "excel": OPEN_BOX,
             "after": "<p>Each tab started a new column. The three fields are <strong>Day</strong>, <strong>Visitors</strong> and <strong>Shop</strong>.</p>",
             "cheat": [{"code": "File > Open > visits.txt", "say": "Starts the Text Import Wizard"}],
             "remember": rem(1)},
            {"type": "learn", "title": "Another delimiter",
             "html": "<p>Not every file uses tabs. Look between the fields in this one.</p><!--term-->"
                     "<ol><li>Click <strong>Open plants.txt</strong>. The preview shows one column.</li><li>Take the tick off <strong>Tab</strong> and tick <strong>Semicolon</strong>. Now there are three columns.</li><li>Click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Delimiter")],
             "sheet": txt("plants.txt", plants, 4, {"A": 84, "B": 72, "C": 84}),
             "after": "<p>The preview shows the result before you click Finish, so you can try different delimiters safely.</p>",
             "remember": rem(2)},
            {"type": "quiz", "ask": "A line in a file is: Lamp/12/9.50. Which delimiter does the file use?",
             "options": ["/", ".", "A space", "A tab"], "answer": 0, "explain": "The fields are Lamp, 12 and 9.50. The / is between them. The dot is part of the price."},
            {"type": "learn", "title": "A comma inside a name",
             "html": "<p>This file uses commas, but there is a comma <strong>inside</strong> each name too. The file has double quotes round the names.</p>"
                     "<ol><li>Click <strong>Open guests.txt</strong>.</li><li>Choose only <strong>Comma</strong>, then click <strong>Finish</strong>.</li></ol>",
             "sheet": txt("guests.txt", guests, 4, {"A": 108, "B": 60, "C": 72}),
             "after": "<p>\u201cReyes, Ana\u201d stays in one cell. Excel keeps everything between the quotes together, and it does not show the quotes.</p>",
             "excel": SAVE_BOX, "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": "A file uses semicolons, and there are no commas in it. You tick only Comma. How many columns does the preview show?",
             "options": ["1", "0", "2", "One for each semicolon"], "answer": 0, "explain": "Excel finds no commas, so it cannot split the lines. Everything stays in one column."},
            {"type": "fill", "ask": "Complete the steps to import a file with the line Ben;14;Judo.",
             "code": ["1. Look at the [[file]]", "2. Choose the [[semicolon]] as the delimiter", "3. Check the [[preview]]", "4. Click [[Finish]]"], "extra": ["comma", "formula"],
             "explain": "Look first, choose, check, then finish."},
            {"type": "code", "title": "Your turn: the bike shop",
             "html": "<p>Import <strong>parts.txt</strong>, so that each field is in its own column. The delimiter is not in the list, so type it in the <strong>Other</strong> box.</p>",
             "sheet": txt("parts.txt", parts, 4, {"A": 84, "B": 64, "C": 64}),
             "hint": "The delimiter is the line |. You can copy it from the file. Take the tick off Tab.",
             "checks": [plain("A1:C5", [["Part", "Size", "Stock"], ["Tyre", 26, 14], ["Chain", 9, 30], ["Pedal", 10, 8], ["Saddle", 7, 5]], "A1:C5 shows the three fields in three columns")],
             "solution": ["Import: Other |"]},
            {"type": "code", "title": "Find the mistake: one wide column",
             "html": "<p>Someone imported <strong>pets.txt</strong> with the wrong delimiter, so all the data is in column A. Import the file again and get it right.</p>",
             "sheet": txt("pets.txt", pets, 4, {"A": 116, "B": 72, "C": 60}, {f"A{r}": v for r, v in enumerate(pets, 1)}),
             "hint": "What is between Rolo and Dog in the file?",
             "checks": [plain("A1:C4", [["Pet", "Type", "Age"], ["Rolo", "Dog", 4], ["Misty", "Cat", 9], ["Bean", "Rabbit", 2]], "A1:C4 shows the three fields in three columns")],
             "solution": ["Import: Semicolon"]},
        ]})

    # ---------- Lesson 2: column types ----------
    clubs = ["Code\tClub\tPhone", "0041\tChess\t020555", "0107\tDrama\t020871", "0230\tRobotics\t020449"]
    trips = ["Trip;Date;Seats", "Castle;03/04/2027;40", "Aquarium;05/11/2027;32", "Theatre;09/25/2027;28"]
    staff = ["ID;Name;Started;Hours", "007;Ruth;05/01/2026;20", "012;Omar;12/03/2026;35", "031;Lena;28/06/2026;16"]
    keys = ["Key;Room;Cut on", "0016;Office;02/08/2026", "0009;Kitchen;14/08/2026", "0120;Garage;07/09/2026"]
    out.append({
        "id": "choose-the-column-types", "title": "Choose the Column Types",
        "summary": "Keep the zeros in codes and get the day and month right when you import a file.",
        "steps": [
            {"type": "learn", "title": "Where did the zeros go?",
             "html": "<p>The codes in this file start with zeros. Excel thinks that they are numbers, and a number does not need zeros at the start.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Open clubs.txt</strong>, then <strong>Finish</strong>. Look at column A: 0041 is now 41.</li><li>Open the file again. Above the first and third columns of the preview, choose <strong>Text</strong>. Click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Column data format"), term("Leading zero")],
             "image": img("column-types", "The code 0041 imported in two ways. As General it becomes the number 41. As Text it stays 0041"),
             "sheet": txt("clubs.txt", clubs, 4, {"A": 64, "B": 84, "C": 76}),
             "excel": EXAM_IMPORT,
             "after": "<p>Now the codes and the phone numbers have their zeros. They are on the <strong>left</strong> of their cells, because Excel treats them as text. You never add up codes, so text is the right type.</p>",
             "cheat": [{"code": "Column data format: Text", "say": "Keeps the zeros in 0041"}, {"code": "Do not import (skip)", "say": "Leaves a column out"}],
             "remember": rem(4)},
            {"type": "learn", "title": "Day first or month first?",
             "html": "<p>This file comes from the USA, where the <strong>month</strong> comes first. The last trip shows it: 09/25/2027 cannot be day 9 of month 25.</p>"
                     "<ol><li>Click <strong>Open trips.txt</strong> and choose <strong>Semicolon</strong>.</li><li>Above the second column, choose <strong>Date: MDY</strong> (month, day, year). Click <strong>Finish</strong>.</li></ol>",
             "sheet": txt("trips.txt", trips, 4, {"A": 84, "B": 96, "C": 60}),
             "after": "<p>This sheet shows the day first, so the castle trip is now <strong>04/03/2027</strong>, which is 4 March. With <strong>DMY</strong> it would be 3 April, and you would miss the trip.</p>",
             "cheat": [{"code": "Date: DMY", "say": "The file has the day first"}, {"code": "Date: MDY", "say": "The file has the month first"}],
             "remember": rem(5)},
            {"type": "quiz", "title": "Predict the result", "ask": "A file has the day first. It holds 07/08/2027, which is 7 August. You choose MDY by mistake. Which date does Excel store?",
             "options": ["8 July 2027", "7 August 2027", "It stays as text", "7 July 2027"], "answer": 0, "explain": "MDY reads 07 as the month and 08 as the day. There is no warning, because 8 July is a real date."},
            {"type": "learn", "title": "What about a CSV file?",
             "html": "<p>Excel opens a <strong>.csv</strong> file at once. It splits the fields at the commas and chooses every type itself. That is quick, but 0041 becomes 41.</p>"
                     "<p>If a .csv file holds codes or phone numbers, import it another way.</p>",
             "excel": PQ_BOX, "remember": rem(6)},
            {"type": "quiz", "ask": "A file has the fields Phone, Age, Height and Score. Which field must you import as Text?",
             "options": ["Phone", "Age", "Height", "Score"], "answer": 0, "explain": "A phone number can start with 0, and you never do maths with it. The other three are real numbers."},
            {"type": "fill", "ask": "Choose the type for each field.",
             "code": ["0093 (a member number): [[Text]]", "25/12/2027: [[Date: DMY]]", "12/25/2027: [[Date: MDY]]", "14.5 (a weight): [[General]]"], "extra": ["Date: YMD"],
             "explain": "There is no month 25, so 25 must be the day. A weight is an ordinary number."},
            {"type": "code", "title": "Your turn: the staff list",
             "html": "<p>Import <strong>staff.txt</strong>. Keep the zeros in the <strong>ID</strong>. The dates in the file have the <strong>day first</strong>.</p>",
             "sheet": txt("staff.txt", staff, 5, {"A": 56, "B": 72, "C": 96, "D": 64}),
             "hint": "Choose Semicolon first. Then set the first column to Text and the third to Date: DMY.",
             "checks": [plain("A2:A4", one(["007", "012", "031"]), "The IDs have their zeros"), plain("C2:C4", one([d("05/01/2026"), d("12/03/2026"), d("28/06/2026")]), "The dates have the right day and month", "dd/mm/yyyy"),
                        plain("D1:D4", one(["Hours", 20, 35, 16]), "The hours are numbers in column D")],
             "solution": ["Import: Semicolon, 1 Text, 3 Date DMY"]},
            {"type": "code", "title": "Find the mistake: lost zeros, swapped dates",
             "html": "<p>Someone imported <strong>keys.txt</strong> in a hurry. The key numbers lost their zeros, and the first key was cut on <strong>2 August</strong>, not 8 February. Import the file again with the right types.</p>",
             "sheet": txt("keys.txt", keys, 4, {"A": 64, "B": 80, "C": 96}, table(["Key", "Room", "Cut on"], [["16", "Office", "08/02/2026"], ["9", "Kitchen", "'14/08/2026"], ["120", "Garage", "09/07/2026"]])),
             "hint": "Column 1 is a code. In the file, is the first number of 14/08/2026 a day or a month?",
             "checks": [plain("A2:A4", one(["0016", "0009", "0120"]), "The key numbers have their zeros"), plain("C2:C4", one([d("02/08/2026"), d("14/08/2026"), d("07/09/2026")]), "The dates have the right day and month", "dd/mm/yyyy")],
             "solution": ["Import: Semicolon, 1 Text, 3 Date DMY"]},
        ]})

    # ---------- Lesson 3: Text to Columns ----------
    out.append({
        "id": "split-into-fields", "title": "Split into Fields",
        "summary": "Use Text to Columns to split one column into several, at a space, a comma or a set position.",
        "steps": [
            {"type": "learn", "title": "Two fields in one cell",
             "html": "<p>These names hold two fields: a first name and a surname. In Section 2 you used formulas to take text apart. This tool is quicker when you need it only once.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>A2:A5</strong> and click <strong>Text to Columns</strong>.</li><li>Take the tick off <strong>Tab</strong> and tick <strong>Space</strong>.</li><li>Change the <strong>Destination</strong> to <strong>B2</strong>. Click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Text to Columns"), term("Destination")],
             "image": img("text-to-columns", "Ana Reyes is in A2. Text to Columns splits it at the space. With the Destination B2, Ana goes in B2 and Reyes in C2, and A2 does not change"),
             "sheet": data(table(["Member", "First name", "Surname"], [["Ana Reyes"], ["Bo Silva"], ["Dana Novak"], ["Kofi Mensah"]]), 4, 6, ["split"], {"A": 108, "B": 92, "C": 84}),
             "excel": SPLIT_BOX,
             "after": "<p>The first names start in B2, the surnames are beside them, and column A is still there.</p>",
             "cheat": [{"code": "Data > Text to Columns", "say": "Split one column into several"}],
             "remember": rem(8)},
            {"type": "learn", "title": "Something in the way",
             "html": "<p>Column A holds a size and a colour. Column B already holds the prices.</p>"
                     "<ol><li>Select <strong>A2:A4</strong> and click <strong>Text to Columns</strong>. Take the tick off <strong>Tab</strong> and type <strong>-</strong> in the <strong>Other</strong> box. Do not change the Destination.</li><li>Click <strong>Finish</strong> and read the warning. Click <strong>Cancel</strong>.</li><li>Do it again with the Destination <strong>D2</strong>.</li></ol>",
             "sheet": data(table(["T-shirt", "Price"], [["M-Red", "12"], ["L-Blue", "14"], ["S-Green", "11"]]), 6, 5, ["split"], {"A": 84, "B": 60, "C": 40, "D": 72, "E": 72}),
             "after": "<p>If you click OK at the warning, the colours replace the prices. <kbd>Ctrl</kbd> + <kbd>Z</kbd> or the <strong>Undo</strong> button brings them back.</p>",
             "remember": rem(7)},
            {"type": "learn", "title": "No delimiter at all",
             "html": "<p>Each flight code has <strong>two letters</strong>, then a number. There is nothing between them, but the split is always in the same place.</p><!--term-->"
                     "<ol><li>Select <strong>A2:A4</strong>, click <strong>Text to Columns</strong> and choose <strong>Fixed width</strong>.</li><li>Type <strong>2</strong>, because the split comes after character 2.</li><li>Set the second column to <strong>Text</strong> and the Destination to <strong>B2</strong>. Click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Fixed width")],
             "sheet": data(table(["Flight", "Airline", "Number"], [["LX0417"], ["BR0902"], ["KM1160"]]), 4, 5, ["split"], {"A": 84, "B": 72, "C": 76}),
             "excel": FIX_BOX,
             "after": "<p>The airline is in B and the number is in C. You chose Text, so 0417 kept its zero.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds Silva, Bo with a space after the comma. You split it with only Comma ticked. What is in the second cell?",
             "options": ["Bo with a space before it", "Bo with no spaces", "Silva", "A comma, then Bo"], "answer": 0,
             "explain": "Excel splits at the comma and keeps the space. Tick Comma and Space together, and tick Treat consecutive delimiters as one, to get a clean Bo."},
            {"type": "learn", "title": "A tool or a formula?",
             "html": "<p>B2 and C2 came from Text to Columns. <strong>D2</strong> holds a formula that takes the city out of A2.</p><p>Change <strong>A2</strong> to <strong>Rome-IT</strong>.</p>",
             "sheet": data({"A1": "Airport", "B1": "City", "C1": "Country", "D1": "City (formula)", "A2": "Paris-FR", "B2": "Paris", "C2": "FR", "D2": '=LEFT(A2,FIND("-",A2)-1)'}, 4, 4, ["split"], {"A": 88, "B": 72, "C": 76, "D": 116}, target=["A2"]),
             "after": "<p>D2 shows <strong>Rome</strong>, but B2 still shows <strong>Paris</strong>. Use a formula if the data will change. Use Text to Columns for a job you do once.</p>",
             "remember": rem(9)},
            {"type": "fill", "ask": "Choose the setting for each column of data.",
             "code": ["Oslo/NO: Delimited, Other [[/]]", "Ana Reyes: Delimited, [[Space]]", "AB1234: [[Fixed width]]"], "extra": ["Comma", "Tab"],
             "explain": "AB1234 has no delimiter, so split it at a set position."},
            {"type": "code", "title": "Your turn: the team list",
             "html": "<p>Split the names in <strong>A2:A6</strong>. The surnames go in column B and the first names in column C. There must be no extra spaces, and the teams in column D must not change.</p>",
             "sheet": data(table(["Name", "Surname", "First name", "Team"], [["Haddad, Elias", "", "", "Red"], ["Moreau, Fleur", "", "", "Blue"], ["Okoro, Chidi", "", "", "Blue"], ["Tan, Mei", "", "", "Red"], ["Lund, Piet", "", "", "Green"]]), 5, 7, ["split"], {"A": 116, "B": 84, "C": 92, "D": 64}),
             "hint": "Tick Comma and Space, and Treat consecutive delimiters as one. The Destination is B2.",
             "checks": [plain("B2:C6", [["Haddad", "Elias"], ["Moreau", "Fleur"], ["Okoro", "Chidi"], ["Tan", "Mei"], ["Lund", "Piet"]], "B2:C6 shows the surnames and first names with no extra spaces"), plain("D2:D6", one(["Red", "Blue", "Blue", "Red", "Green"]), "The teams have not changed")],
             "solution": ["Split A2:A6 by Comma and Space, one, to B2"]},
            {"type": "code", "title": "Find the mistake: the short seat numbers",
             "html": "<p>Each ticket code is a <strong>one-letter</strong> block and a <strong>three-digit</strong> seat. After the split, seat 007 became 7. Split <strong>A2:A5</strong> again, so that column C keeps the zeros.</p>",
             "sheet": data(table(["Ticket", "Block", "Seat"], [["C007", "C", "7"], ["A112", "A", "112"], ["B034", "B", "34"], ["A005", "A", "5"]]), 4, 6, ["split"], {"A": 76, "B": 64, "C": 64}),
             "hint": "Choose Fixed width and split after character 1. What type must the second column be? This time you do want to replace the old data.",
             "checks": [plain("B2:C5", [["C", "007"], ["A", "112"], ["B", "034"], ["A", "005"]], "B2:C5 shows the block and the three-digit seat"), plain("A2:A5", one(["C007", "A112", "B034", "A005"]), "The ticket codes in column A have not changed")],
             "solution": ["Split A2:A5 at 1 to B2, 2 Text"]},
        ]})

    # ---------- Lesson 4: combine fields ----------
    PV = {"fill": True, "insdel": True}
    out.append({
        "id": "combine-fields", "title": "Combine Fields",
        "summary": "Join two fields into one, then keep the answers and remove the columns you do not need.",
        "steps": [
            {"type": "learn", "title": "Join two columns",
             "html": "<p>A badge printer needs the full name in one column. You know how to join text with &amp;.</p><!--term-->"
                     "<p>In <strong>C2</strong>, type <strong>=A2&amp;\" \"&amp;B2</strong>. Fill it down to the last row.</p>",
             "terms": [term("Helper column")],
             "sheet": data(table(["First name", "Surname", "Full name"], [["Ana", "Reyes"], ["Bo", "Silva"], ["Mei", "Tan"]]), 4, 5, ["pvals"], {"A": 92, "B": 80, "C": 112}, target=col("C", 2, 4), **PV),
             "after": "<p>Column C is a helper column. It shows the full names, but its formulas still need columns A and B.</p>",
             "cheat": [{"code": '=A2&" "&B2', "say": "Join two fields with a space between them"}],
             "remember": rem(10)},
            {"type": "learn", "title": "Keep the answers, lose the formulas",
             "html": "<p>Now you want only the full names.</p><!--term-->"
                     "<ol><li>Select <strong>C2:C4</strong> and copy it.</li><li>Leave the same cells selected and click <strong>Paste Values</strong>. Look at the formula bar: C2 now holds the name.</li><li>Click <strong>A1</strong>, then click <strong>Delete Column</strong> two times.</li></ol>",
             "terms": [term("Paste Values")],
             "image": img("paste-values", "Before Paste Values, C2 holds a formula that needs A2 and B2. After it, C2 holds the text Ana Reyes, so columns A and B can be deleted"),
             "sheet": data(table(["First name", "Surname", "Full name"], [["Ana", "Reyes"], ["Bo", "Silva"], ["Mei", "Tan"]]) | filled("C", '=A{r}&" "&B{r}', 2, 4), 4, 5, ["pvals"], {"A": 112, "B": 80, "C": 112}, **PV),
             "excel": PV_BOX,
             "after": "<p>The full names are now in column A, and nothing is broken. Press <strong>Undo</strong> until the formulas are back, then delete the columns <strong>without</strong> Paste Values. Every name turns into <strong>#REF!</strong>.</p>",
             "cheat": [{"code": "Paste Values", "say": "Keep the answers, not the formulas"}],
             "remember": rem(11)},
            {"type": "quiz", "title": "Predict the result", "ask": "D2 holds =B2&C2. You delete column B. What does D2 show? (It is in column C now.)",
             "options": ["#REF!", "The same text as before", "#VALUE!", "Only the text from the other column"], "answer": 0, "explain": "The formula needs a cell that is gone. Paste the values first, and the text stays."},
            {"type": "fill", "ask": "A2 holds Oslo and B2 holds Norway. Make: Oslo, Norway",
             "code": ["=[[A2]][[&]][[\", \"]][[&]][[B2]]"], "extra": ["\",\"", "+"],
             "explain": "The comma and the space go inside quotes. Without the space you get Oslo,Norway."},
            {"type": "code", "title": "Your turn: locker labels",
             "html": "<p>In <strong>C2:C5</strong>, combine the block and the number with a dash, such as <strong>N-07</strong>. Then turn the formulas in <strong>C2:C5</strong> into values.</p>",
             "sheet": data(table(["Block", "Number", "Label"], [["N", "'07"], ["N", "'18"], ["S", "'03"], ["E", "'22"]]), 4, 6, ["pvals"], {"A": 64, "B": 76, "C": 80}, target=col("C", 2, 5), fill=True),
             "hint": "Start with =A2&\"-\"&B2 and fill it down. Then copy C2:C5 and paste the values into the same cells.",
             "checks": [plain("C2:C5", one(["N-07", "N-18", "S-03", "E-22"]), "C2:C5 shows the labels"), nof("C2:C5")],
             "solution": down("C", '=A{r}&"-"&B{r}', 2, 5) + ["Paste values C2:C5 to C2"]},
            {"type": "code", "title": "Find the mistake: broken file names",
             "html": "<p>Column C should show file names such as <strong>plan v2.docx</strong>, with a space before the v. Fix the formulas in <strong>C2:C4</strong>. Do not change them into values.</p>",
             "sheet": data(table(["File", "Version", "File name"], [["plan", "2"], ["poster", "1"], ["budget", "4"]]) | filled("C", '=A{r}&"v"&B{r}&"docx"', 2, 4), 4, 5, ["pvals"], {"A": 76, "B": 76, "C": 120}, target=col("C", 2, 4), fill=True),
             "hint": "Look inside the quotes. Two characters are missing: a space and a dot.",
             "checks": [grid("C2:C4", one(["plan v2.docx", "poster v1.docx", "budget v4.docx"]))],
             "solution": down("C", '=A{r}&" v"&B{r}&".docx"', 2, 4)},
        ]})

    # ---------- Lesson 5: find and fix mistakes ----------
    shirts = [["Ana", "Medium"], ["Bo", "Med"], ["Chidi", "Large"], ["Dana", "Medium"], ["Elias", "M"], ["Fleur", "Large"], ["Kofi", "Med"]]
    out.append({
        "id": "find-and-fix-mistakes", "title": "Find and Fix Mistakes",
        "summary": "Spot words that are written in different ways, then fix them all at once.",
        "steps": [
            {"type": "learn", "title": "See every spelling",
             "html": "<p>A club wants to order T-shirts. People typed their own size, so there are several ways to write <strong>Medium</strong>.</p><!--term--><!--term-->"
                     "<p>Click the arrow in <strong>B1</strong> and look at the list. Then click <strong>Cancel</strong>.</p>",
             "terms": [term("Data cleaning"), term("Inconsistent data")],
             "sheet": data(table(["Name", "Size"], shirts), 4, 9, ["replace"], {"A": 84, "B": 92}, sort=True, filter={"box": "A1:B8", "crit": {}}),
             "excel": COPY_BOX,
             "after": "<p>The list shows <strong>Large</strong>, <strong>M</strong>, <strong>Med</strong> and <strong>Medium</strong>. The last three mean the same size. COUNTIF would count them separately, so the shop would send the wrong number of shirts.</p>",
             "remember": rem(12, 13)},
            {"type": "learn", "title": "Change them all",
             "html": "<p>Do not change the cells one by one.</p><!--term-->"
                     "<ol><li>Select <strong>B2:B8</strong> and click <strong>Replace\u2026</strong></li><li>Find <strong>Med</strong> and replace it with <strong>Medium</strong>. Click <strong>Replace All</strong>. Look at Ana: her size is now Mediumium!</li><li>Click <strong>Undo</strong>. Do it again, but tick <strong>Match entire cell contents</strong>.</li><li>Now change <strong>M</strong> to <strong>Medium</strong> in the same way.</li></ol>",
             "terms": [term("Replace All")],
             "image": img("replace-whole-cell", "Replace Med with Medium. Without the tick, Med becomes Medium, but Medium becomes Mediumium. With Match entire cell contents, only the cell that holds just Med changes"),
             "sheet": data(table(["Name", "Size"], shirts), 4, 9, ["replace"], {"A": 84, "B": 104}),
             "excel": REP_BOX,
             "after": "<p>Now there are only two sizes: Medium and Large. The first time went wrong because the word <strong>Med</strong>ium starts with Med.</p>",
             "cheat": [{"code": "Ctrl + H", "say": "Replace a word everywhere"}],
             "remember": rem(14)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds Catalogue. You replace cat with dog, and Match entire cell contents is off. What does A2 show?",
             "options": ["dogalogue", "Catalogue", "dog", "Dogalogue"], "answer": 0, "explain": "Capital letters do not matter unless you tick Match case, so Cat is a match. Excel types dog exactly as you wrote it."},
            {"type": "learn", "title": "Spaces you cannot see",
             "html": "<p>Two of these towns have extra spaces, so COUNTIF finds only one <strong>York</strong>. Use a helper column with TRIM, then put the clean text back.</p>"
                     "<ol><li>In <strong>B2</strong>, type <strong>=TRIM(A2)</strong>. Fill it down to B5.</li><li>Copy <strong>B2:B5</strong>. Click <strong>A2</strong>, then click <strong>Paste Values</strong>.</li></ol>",
             "sheet": data(table(["Town", "Clean", "", "York"], [[" York", "", "", '=COUNTIF(A2:A5,"York")'], ["Leeds"], ["York "], ["York"]]), 5, 6, ["pvals"], {"A": 80, "B": 80, "C": 32, "D": 64}, target=col("B", 2, 5), fill=True),
             "after": "<p>The count goes from <strong>1</strong> to <strong>3</strong>. You do not need the helper column any more, so you can empty it.</p>",
             "cheat": [{"code": "=TRIM(A2)", "say": "Then Paste Values over the original"}]},
            {"type": "quiz", "ask": "Column C should hold Yes or No. Which list shows inconsistent data?",
             "options": ["Yes, No, Y, No", "Yes, No, No, Yes", "No, No, No, No", "Yes, Yes, Yes, No"], "answer": 0, "explain": "Y means Yes, but Excel sees a different word. The other lists use only the two agreed words. It is fine if every answer is No."},
            {"type": "fill", "ask": "Change the grade B to Good in C2:C30. The word Biology is in the same column, and it must not change.",
             "code": ["1. Select [[C2:C30]]", "2. Find what: [[B]]", "3. Replace with: [[Good]]", "4. Tick [[Match entire cell contents]]"], "extra": ["Match case", "Biology"],
             "explain": "Match case would still change the B in Biology. Only a cell that holds just B must change."},
            {"type": "code", "title": "Your turn: the lunch survey",
             "html": "<p>The answers in <strong>B2:B9</strong> are written in different ways. Change them, so that every answer is <strong>Yes</strong> or <strong>No</strong>.</p>",
             "sheet": data(table(["Name", "Lunch?"], [["Ada", "Yes"], ["Ben", "Y"], ["Cleo", "No"], ["Drew", "N"], ["Eve", "Y"], ["Finn", "Nope"], ["Gita", "Yes"], ["Hugo", "N"]]), 4, 10, ["replace"], {"A": 76, "B": 84}),
             "hint": "Replace Y with Yes, N with No and Nope with No. Tick Match entire cell contents each time.",
             "checks": [plain("B2:B9", one(["Yes", "Yes", "No", "No", "Yes", "No", "Yes", "No"]), "Every answer is Yes or No, and no answer has changed its meaning"), plain("A2:A9", one(["Ada", "Ben", "Cleo", "Drew", "Eve", "Finn", "Gita", "Hugo"]), "The names have not changed")],
             "solution": ['Replace "Y" with "Yes" in B2:B9 (whole cell)', 'Replace "N" with "No" in B2:B9 (whole cell)', 'Replace "Nope" with "No" in B2:B9 (whole cell)']},
            {"type": "code", "title": "Find the mistake: strange streets",
             "html": "<p>Someone replaced <strong>St</strong> with <strong>Street</strong> everywhere. Mill Street is right, but <strong>Station Street</strong> and <strong>Stone Street</strong> are not. Repair <strong>A2:A6</strong>.</p>",
             "sheet": data(table(["Address"], [["Mill Street"], ["Streetation Street"], ["Streetone Street"], ["Hill Street"], ["Streetation Street"]]), 3, 7, ["replace"], {"A": 156}),
             "hint": "Replace Streetation with Station. Then do the same for Streetone.",
             "checks": [plain("A2:A6", one(["Mill Street", "Station Street", "Stone Street", "Hill Street", "Station Street"]), "Every street name is right")],
             "solution": ['Replace "Streetation" with "Station"', 'Replace "Streetone" with "Stone"']},
        ]})

    # ---------- Lesson 6: Remove Duplicates ----------
    out.append({
        "id": "remove-duplicates", "title": "Remove Duplicates",
        "summary": "Delete records that are in the list twice, without losing real ones.",
        "steps": [
            {"type": "learn", "title": "The same record twice",
             "html": "<p>Some people clicked <strong>Send</strong> twice, so they are in this list twice.</p><!--term--><!--term-->"
                     "<ol><li>Click any cell in the table, then <strong>Remove Duplicates</strong>.</li><li>Leave both columns ticked and click <strong>OK</strong>. Read the message under the sheet.</li></ol>",
             "terms": [term("Duplicate"), term("Remove Duplicates")],
             "sheet": data(table(["Name", "Class"], [["Ana", "Art"], ["Bo", "Judo"], ["ANA", "Art"], ["Ana", "Judo"], ["Bo", "Judo"]]), 4, 7, ["dups"], {"A": 84, "B": 84}),
             "excel": DUP_BOX,
             "after": "<p>Two rows are gone. <strong>Ana, Judo</strong> is still there, because it is not the same as Ana, Art. The rows below moved up.</p>",
             "cheat": [{"code": "Data > Remove Duplicates", "say": "Keeps the first of each record"}],
             "remember": rem(18)},
            {"type": "learn", "title": "Why is it still there?",
             "html": "<p>Kofi is in this list twice, but one <strong>Kofi</strong> has a space after it.</p>"
                     "<ol><li>Click <strong>Remove Duplicates</strong>, then <strong>OK</strong>. Excel finds nothing.</li><li>Click <strong>A4</strong> and type <strong>Kofi</strong> with no space.</li><li>Try Remove Duplicates again.</li></ol>",
             "sheet": data(table(["Name", "Score"], [["Kofi", "8"], ["Lena", "6"], ["Kofi ", "8"], ["Milo", "9"]]), 4, 6, ["dups"], {"A": 84, "B": 72}),
             "after": "<p>Now Excel removes the second Kofi. In a long list, use TRIM in a helper column to remove the spaces.</p>",
             "remember": rem(15)},
            {"type": "learn", "title": "Which columns must match?",
             "html": "<p>There are two people called <strong>Mei Tan</strong>, with different numbers. Number 14 is in the list twice, because he moved to another town.</p><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Remove Duplicates</strong>. Tick only <strong>Name</strong> and click <strong>OK</strong>. One Mei Tan is lost!</li><li>Click <strong>Undo</strong>. Do it again, but tick only <strong>No</strong>.</li></ol>",
             "terms": [term("Unique field")],
             "image": img("which-columns-match", "The same list compared in two ways. Compare Name only and a real person is lost, because two people are called Mei Tan. Compare No only and just the repeated member 14 is removed"),
             "sheet": data(table(["No", "Name", "Town"], [["11", "Mei Tan", "Ely"], ["14", "Piet Lund", "Bath"], ["17", "Mei Tan", "York"], ["14", "Piet Lund", "Leeds"]]), 4, 6, ["dups"], {"A": 52, "B": 92, "C": 72}),
             "excel": EXAM_CHECK,
             "after": "<p>With <strong>No</strong> ticked, both people called Mei Tan stay. Piet's first row stays, so his town is <strong>Bath</strong>. If the newest record must stay, sort the newest to the top first.</p>",
             "remember": rem(17)},
            {"type": "quiz", "ask": "A1:C9 holds Email, Name and Town. You tick only Email. What happens to a repeated email?",
             "options": ["The whole row in A:C is removed", "Only the email is removed", "The name and town move to the first row", "The cell turns empty and the row stays"], "answer": 0, "explain": "The ticks choose what Excel compares. The row goes from every column of the list.",
             "remember": rem(16)},
            {"type": "quiz", "title": "Predict the result", "ask": "A list with no heading holds Red, Blue, red and Blue. How many values are left after Remove Duplicates?",
             "options": ["2", "3", "4", "1"], "answer": 0, "explain": "Red and red count as the same, and so do the two Blues."},
            {"type": "fill", "ask": "Put the jobs in a safe order.",
             "code": ["1. Keep a [[copy]] of the data", "2. Remove extra [[spaces]] and fix the spelling", "3. Remove [[duplicates]]", "4. [[Count]] the rows to check"], "extra": ["headings", "Sort"],
             "explain": "If you remove duplicates before you clean the data, some repeats stay in the list."},
            {"type": "code", "title": "Your turn: the order list",
             "html": "<p>Every order has its own <strong>order number</strong>. Some orders are in the list twice, and the second one has a different spelling of the name. Remove the repeated orders and keep the first of each.</p>",
             "sheet": data(table(["Order", "Customer", "Total"], [["501", "J. Smith", "24"], ["502", "R. Costa", "18"], ["501", "John Smith", "24"], ["503", "J. Smith", "24"], ["502", "Costa R.", "18"], ["504", "P. Lund", "9"]]), 4, 8, ["dups"], {"A": 64, "B": 96, "C": 64}),
             "hint": "The names are different, so do not compare them. J. Smith also has two real orders. Tick only Order.",
             "checks": [plain("A2:C7", [[501, "J. Smith", 24], [502, "R. Costa", 18], [503, "J. Smith", 24], [504, "P. Lund", 9], ["", "", ""], ["", "", ""]], "Four orders are left, and each one is the first in the list")],
             "solution": ["Remove duplicates A1:C7 by A"]},
            {"type": "code", "title": "Find the mistake: hidden repeats",
             "html": "<p>Someone used Remove Duplicates, but <strong>Oak Road</strong> is still in the list twice for the same day. One of them is written in another way. Clean column A first, then remove the duplicates.</p>",
             "sheet": data(table(["Stop", "Day"], [["Oak Road", "Mon"], ["Pier", "Mon"], ["Oak Rd", "Mon"], ["Oak Road", "Tue"], ["Elm Rd", "Tue"]]), 4, 7, ["dups", "replace"], {"A": 88, "B": 64}),
             "hint": "Replace Rd with Road. Then compare both columns, because Oak Road on Tuesday is a real record.",
             "checks": [plain("A2:B6", [["Oak Road", "Mon"], ["Pier", "Mon"], ["Oak Road", "Tue"], ["Elm Road", "Tue"], ["", ""]], "Four stops are left, and every one says Road in full")],
             "solution": ['Replace "Rd" with "Road" in A2:A6', "Remove duplicates A1:B6 by all"]},
        ]})

    # ---------- Lesson 7: two sources ----------
    camp = table(["Card", "Name", "Paid"], [["C14", "Ada"], ["C21", "Ben"], ["C08", "Cleo"], ["C33", "Drew"]])
    pay = table(["Card", "Amount"], [["C08", "60"], ["C14", "75"], ["C40", "60"]])
    PAID = '=XLOOKUP(A{r},Payments!$A$2:$A$4,Payments!$B$2:$B$4,"Not paid")'
    out.append({
        "id": "bring-two-sources-together", "title": "Bring Two Sources Together",
        "summary": "Add one list under another, match records from two sheets and find what is missing.",
        "steps": [
            {"type": "learn", "title": "One list under the other",
             "html": "<p>The morning and afternoon visitors are on two sheets. You need one list.</p><!--term-->"
                     "<ol><li>Click the <strong>Afternoon</strong> tab. Select <strong>A2:B4</strong> and copy it. Leave the headings out.</li><li>Click the <strong>Morning</strong> tab. Click <strong>A5</strong>, the first empty row, and paste.</li></ol>",
             "terms": [term("Append")],
             "image": img("two-ways-to-combine", "Two ways to combine lists. Append puts the rows of one list under the other. Match uses a shared field to bring in a new column"),
             "sheet": data(table(["Name", "Tickets"], [["Ana", "2"], ["Bo", "1"], ["Chidi", "4"]]), 4, 9, ["pvals"], {"A": 84, "B": 76}, fill=True, other=second("Afternoon", table(["Name", "Tickets"], [["Dana", "3"], ["Elias", "2"], ["Fleur", "5"]]), 4, 9, "Morning", widths={"A": 84, "B": 76})),
             "excel": CON_BOX,
             "after": "<p>Now there are six visitors in one list. Both sheets had the <strong>name first</strong> and then the tickets, so the columns fit.</p>",
             "remember": rem(19)},
            {"type": "quiz", "ask": "List 1 has the columns Name, Age, Town. List 2 has Name, Town, Age. What do you do before you append list 2?",
             "options": ["Move the columns of list 2 into the order of list 1", "Sort both lists by name", "Delete the headings of list 1", "Join Age and Town into one column"], "answer": 0, "explain": "If you do not, towns go in the Age column. Copy list 2 without its headings."},
            {"type": "learn", "title": "Match the records",
             "html": "<p>The camp has a list of children. The payments are on another sheet, in a different order. The <strong>card number</strong> is in both lists.</p><!--term-->"
                     "<ol><li>Look at the <strong>Payments</strong> tab, then go back to <strong>Camp</strong>.</li><li>In <strong>C2</strong>, type <strong>" + PAID.replace("{r}", "2") + "</strong>. Fill it down to the last row.</li></ol>",
             "terms": [term("Shared field")],
             "sheet": data(camp, 4, 6, ["pvals", "f4"], {"A": 60, "B": 72, "C": 84}, target=col("C", 2, 5), fill=True, other=second("Payments", pay, 4, 6, "Camp", widths={"A": 60, "B": 76})),
             "after": "<p>Ada paid <strong>75</strong> and Cleo paid <strong>60</strong>. Ben and Drew are not on the Payments sheet. INDEX with MATCH inside IFERROR gives the same answers in older Excel.</p>",
             "cheat": [{"code": PAID.replace("{r}", "2"), "say": "Bring in a field from another sheet"}],
             "remember": rem(20)},
            {"type": "learn", "title": "Now check the other way",
             "html": "<p>The Camp sheet shows who did not pay. But did someone pay who is <strong>not</strong> on the camp list?</p><!--term-->"
                     "<p>This sheet starts with the payments. In <strong>C2</strong>, type <strong>=XLOOKUP(A2,Camp!$A$2:$A$5,Camp!$B$2:$B$5,\"Not on list\")</strong>. Fill it down.</p>",
             "terms": [term("Unmatched record")],
             "sheet": data(pay | {"C1": "Name"}, 4, 6, ["pvals", "f4"], {"A": 60, "B": 76, "C": 92}, target=col("C", 2, 4), fill=True, other=second("Camp", {k: v for k, v in camp.items() if k != "C1"}, 4, 6, "Payments", widths={"A": 60, "B": 72})),
             "after": "<p>Card <strong>C40</strong> paid 60, but it is not on the camp list. Someone typed the wrong card number, or a child is missing from the list. You find this only if you check from both sides.</p>",
             "remember": rem(22)},
            {"type": "learn", "title": "Same number, different type",
             "html": "<p>Number 0041 is on both sheets, but <strong>B2</strong> shows <strong>No fee</strong>. Here the number is <strong>text</strong>. On the Fees sheet it is a real number, 41.</p>"
                     "<p>In <strong>B2</strong>, change <strong>A2</strong> to <strong>VALUE(A2)</strong>. Fill it down.</p>",
             "sheet": data(table(["No", "Fee"], [["'0041"], ["'0058"]]) | filled("B", '=XLOOKUP(A{r},Fees!$A$2:$A$3,Fees!$B$2:$B$3,"No fee")', 2, 3), 4, 5, ["pvals", "f4"], {"A": 64, "B": 76}, target=["B2", "B3"], fill=True,
                           other=second("Fees", table(["No", "Fee"], [["58", "45"], ["41", "30"]]), 4, 5, "Members", widths={"A": 64, "B": 64})),
             "after": "<p>VALUE turns the text 0041 into the number 41, so now it matches. It is even better to import both files with the same column type.</p>",
             "remember": rem(21)},
            {"type": "quiz", "ask": "Two lists both hold Name, Birthday and Student number. Which shared field is the safest to match on?",
             "options": ["Student number", "Name", "Birthday", "Any of them"], "answer": 0, "explain": "Two students can have the same name or the same birthday. Each student number belongs to one person."},
            {"type": "fill", "ask": "Staff emails are on the Contacts sheet: IDs in A2:A9, emails in B2:B9. Show the email for the ID in A2, or None. You will fill the formula down.",
             "code": ["=XLOOKUP([[A2]],Contacts![[$A$2:$A$9]],Contacts![[$B$2:$B$9]],[[\"None\"]])"], "extra": ["$A$2", "A2:A9"],
             "explain": "Look for this row's ID, search the IDs, then answer from the emails. The $ signs keep both ranges in place."},
            {"type": "code", "title": "Your turn: two libraries",
             "html": "<p>The two branches of a library want one book list. Append the books on the <strong>South</strong> sheet to the list on the <strong>North</strong> sheet. The headings must appear only once.</p>",
             "sheet": data(table(["Code", "Title", "Copies"], [["B12", "The Long Tide", "3"], ["B07", "Paper Moons", "1"], ["B30", "Night Bus", "2"]]), 4, 9, ["pvals"], {"A": 60, "B": 116, "C": 68}, fill=True,
                           other=second("South", table(["Code", "Title", "Copies"], [["B44", "Red Harbour", "2"], ["B51", "Six Keys", "4"]]), 4, 9, "North", widths={"A": 60, "B": 116, "C": 68})),
             "hint": "On the South sheet, copy A2:C3. On the North sheet, paste into A5.",
             "checks": [plain("A1:C6", [["Code", "Title", "Copies"], ["B12", "The Long Tide", 3], ["B07", "Paper Moons", 1], ["B30", "Night Bus", 2], ["B44", "Red Harbour", 2], ["B51", "Six Keys", 4]], "The North sheet holds all five books under one row of headings"),
                        plain("A7:C7", [["", "", ""]], "There is nothing under the last book")],
             "solution": ["Copy South!A2:C3 to A5"]},
            {"type": "code", "title": "Find the mistake: the wrong room",
             "html": "<p>Two students are called <strong>Mei Tan</strong>, and column C gives them the same room. Change <strong>C2:C4</strong> so that the formula matches on the <strong>student number</strong>. If a student has no room, show <strong>None</strong>.</p>",
             "sheet": data(table(["No", "Name", "Room"], [["204", "Mei Tan"], ["211", "Piet Lund"], ["236", "Mei Tan"]]) | filled("C", '=XLOOKUP(B{r},Rooms!$B$2:$B$3,Rooms!$C$2:$C$3,"None")', 2, 4), 4, 5, ["pvals", "f4"], {"A": 56, "B": 88, "C": 68}, target=col("C", 2, 4), fill=True,
                           other=second("Rooms", table(["No", "Name", "Room"], [["236", "Mei Tan", "R5"], ["211", "Piet Lund", "R2"]]), 4, 5, "Students", widths={"A": 56, "B": 88, "C": 64})),
             "hint": "Look for A2, and search Rooms!$A$2:$A$3.",
             "checks": [grid("C2:C4", one(["None", "R2", "R5"])), on_sheet("C2", "Rooms")],
             "solution": down("C", '=XLOOKUP(A{r},Rooms!$A$2:$A$3,Rooms!$C$2:$C$3,"None")', 2, 4)},
        ]})

    # ---------- Lesson 8: quiz and exam task ----------
    names = [ln.split(";")[1].split(", ") for ln in DESK[1:]]
    raw = [ln.split(";") for ln in DESK[1:]]
    out.append({
        "id": "cleaning-data-exam-task", "title": "Quiz and Exam Task: Climbing Centre Members",
        "summary": "Check the whole section with a quiz, then import, clean and combine the member lists of a climbing centre.",
        "steps": [
            {"type": "learn", "title": "Section 6 in a nutshell",
             "html": "<ul><li><strong>Import:</strong> choose the delimiter, then the type of each column. Codes are Text.</li><li><strong>Split</strong> a column with Text to Columns. <strong>Combine</strong> columns with &amp;, then Paste Values.</li>"
                     "<li><strong>Clean:</strong> find different spellings with a filter list, then use Replace All.</li><li><strong>Remove duplicates</strong> after you clean. Compare a unique field, or every column.</li>"
                     "<li><strong>Two sources:</strong> append rows, or match on a shared field. Check both ways.</li></ul>"},
            {"type": "quiz", "ask": "You import a file and the code 0072 shows as 72. What do you do?",
             "options": ["Import it again and set that column to Text", "Type two zeros in front of every code", "Import it again with another delimiter", "Change the column to a date"], "answer": 0, "explain": "The file still has the zeros. The Text type keeps them."},
            {"type": "quiz", "ask": "Column A holds Ely, CB7 and column B is full. Where can you put the split data safely?",
             "options": ["In the first empty column on the right", "In column A", "In column B", "In A1"], "answer": 0, "explain": "The split needs two empty columns. Change the Destination, or the data in column B is replaced."},
            {"type": "quiz", "ask": "Why do you paste values over a helper column?",
             "options": ["So that you can delete the columns it used", "So that the answers update", "So that the text has no spaces", "So that the numbers turn into text"], "answer": 0, "explain": "Values do not need other cells. But they do not update any more."},
            {"type": "quiz", "ask": "Which two records does Remove Duplicates treat as the same, if every column is ticked?",
             "options": ["BATH, 12 and Bath, 12", "Bath, 12 and Bath, 21", "Bath, 12 and Baths, 12", "12, Bath and Bath, 12"], "answer": 0, "explain": "Capital letters make no difference. Every other pair has a real difference."},
            {"type": "quiz", "ask": "A formula beside each member looks up their payment and shows Not paid if there is none. What can this column never show you?",
             "options": ["A payment that belongs to nobody in the member list", "A member who has not paid", "How much a member paid", "A member whose payment is lower down the list"], "answer": 0,
             "explain": "The formula starts from the members, so it never looks at a payment with an unknown number. Start from the payments to find those."},
            {"type": "code", "title": "Exam task, part 1: import and split",
             "html": "<p><strong>Climbing Centre Members.</strong> The front desk saved its member list as <strong>desk.txt</strong>. The dates have the <strong>day first</strong>.</p>"
                     f"<ol><li>Import the file. Keep the zeros in the member numbers, and make sure that the dates are right.</li><li>In <strong>E1</strong> type <strong>Surname</strong>, and in <strong>F1</strong> type <strong>First name</strong>.</li><li>Split the names in <strong>B2:B{NDESK}</strong>. Put the surnames in column E and the first names in column F, with no extra spaces. Do not change column B.</li></ol>",
             "sheet": data({}, 7, NDESK + 1, ["import", "split"], {k: v for k, v in E_W.items() if k != "G"}, bold=BOLD, txt={"name": "desk.txt", "lines": DESK}),
             "hint": "Import: Semicolon, column 1 Text, column 3 Date: DMY. Split: Comma and Space, treated as one, with the Destination E2.",
             "checks": [plain(f"A2:A{NDESK}", one([r[0] for r in raw]), "The member numbers have their zeros"), plain(f"C2:C{NDESK}", one([d(r[2]) for r in raw]), "The dates have the right day and month", "dd/mm/yyyy"),
                        plain(f"B2:B{NDESK}", one([r[1] for r in raw]), "The full names are still in column B"), plain("E1:F1", [["Surname", "First name"]], "E1 and F1 hold the new headings"), plain(f"E2:F{NDESK}", names, "Columns E and F show the two parts of each name, with no extra spaces")],
             "solution": ["Import: Semicolon, 1 Text, 3 Date DMY", "E1: Surname", "F1: First name", SPLIT_NAMES]},
            {"type": "code", "title": "Exam task, part 2: clean and combine",
             "html": "<p>The fees that members paid on the website are on the <strong>Online</strong> sheet.</p>"
                     f"<ol><li>In column D, change <strong>Beg</strong> to <strong>Beginner</strong> and <strong>Exp</strong> to <strong>Expert</strong>.</li><li>Remove the records that are in the list twice. {len(CLEAN)} members should be left.</li>"
                     f"<li>In <strong>G2:G{NCLEAN}</strong>, use a formula to show the fee from the Online sheet. If there is no fee, show <strong>Not paid</strong>.</li><li>On the <strong>Online</strong> sheet, in <strong>C2:C5</strong>, use a formula to show the name in column B of the Desk sheet. If the number is not there, show <strong>Not in desk list</strong>.</li></ol>",
             "sheet": data(desk(), 7, NDESK + 1, ["split", "dups", "replace", "pvals", "f4"], E_W, fill=True, other=second("Online", online(), 7, NDESK + 1, "Desk", widths={"A": 60, "B": 60, "C": 132})),
             "hint": f"Tick Match entire cell contents for step 1. In step 3, XLOOKUP can search Online!$A$2:$A$5. In step 4, search Desk!$A$2:$A${NCLEAN}.",
             "checks": [plain(f"A2:D{NCLEAN}", [[r[0], r[1], d(r[2]), r[3]] for r in CLEAN], "Each member is in the list once, and every level is Beginner or Expert"), plain(f"A{NCLEAN + 1}:F{NDESK}", [[""] * 6 for _ in range(NDESK - NCLEAN)], "There are no more records under the last member"),
                        grid(f"G2:G{NCLEAN}", one(FEES)), grid("C2:C5", one(WHO)) | {"on": 2, "label": "Online sheet: C2:C5 holds formulas with the right answers"}],
             "solution": [f'Replace "Beg" with "Beginner" in D2:D{NDESK} (whole cell)', f'Replace "Exp" with "Expert" in D2:D{NDESK} (whole cell)', f"Remove duplicates A1:G{NDESK} by A, B, C, D", *down("G", FEE, 2, NCLEAN), "Go to Online", *down("C", WHOFX, 2, 5)]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the <strong>practice file</strong> and the <strong>text file</strong> below. Open the practice file. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do both parts of the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data_ = {"lessons": lessons()}
    balance(data_["lessons"])
    used = [t["word"] for les in data_["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data_["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data_["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
            assert not (st.get("remember") and st["type"] not in ("learn", "quiz")), (les["id"], st.get("title"))
    (XC / "section-6.json").write_text(json.dumps(data_, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-6.json", sum(len(x["steps"]) for x in data_["lessons"]), "steps")


if __name__ == "__main__":
    main()
