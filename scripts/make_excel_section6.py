"""Builds content/excel-course/section-6.json (Excel Basic, Section 6 Sorting and Filtering). Run: python3 scripts/make_excel_section6.py
Diagrams: scripts/make_excel_diagrams.py (section_6). Notes: scripts/make_excel_notes6.py. Practice files: scripts/make_excel_practice.py (section_6).

Key word cards and Remember boxes were approved by Mark on 21 Dec 2026. Every Excel path and shortcut was checked against Microsoft's
support pages (21 Dec 2026): Sort data in a range or table (Data > Sort & Filter > Sort; Sort A to Z / Z to A; Smallest to Largest and
Largest to Smallest for numbers; Oldest to Newest for dates; column headings), Sort data in a table (Home > Sort & Filter, or Data > Sort;
My data has headers), Use a screen reader to sort or filter a table in Excel (Ctrl + Shift + L turns the filter arrows on and off;
Alt + A, S, A sorts A to Z; Alt + A, S, D sorts Z to A; Alt + A, S, S opens the Sort box; Alt + Down arrow opens a filter arrow menu),
Sort and filter data (Home > Sort & Filter > Filter; a drop-down arrow at the top of each column). The Mac filter shortcut
(Command + Shift + F) is from Microsoft Q&A. Film years were checked on 21 Dec 2026; "My rating" is made up.
Sheets with "sort": true show the Sort & Filter group (js/excel-course.js, part 4c)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img, text as text_check  # noqa: E402
from make_excel_section1 import fix  # noqa: E402
from make_excel_section5 import each  # noqa: E402


def sorted_(cell, by, order, label, fail, formats=False, numbers=False):
    """The data rows in cell (no header) are in order by column `by`, and every row is still a whole row (see checkSorted)."""
    c = {"type": "sorted", "cell": cell, "by": by, "order": order, "label": label, "fail": fail}
    if formats:
        c["formats"] = True
    if numbers:
        c["numbers"] = True
    return c


def filtered(cell, label, fail, where=None):
    """Filter arrows on the top row of cell; with where, exactly the matching rows show (see checkFiltered)."""
    c = {"type": "filtered", "cell": cell, "label": label, "fail": fail}
    if where is not None:
        c["where"] = where
    return c


def head_is(cell, word):
    return fix(text_check(cell, word, fail=f"{cell} should still say {word}, so the header row stays at the top. It has {{got}}."))


# Key word cards: (what it means, example, part of the example to highlight). Approved by Mark, 21 Dec 2026.
T = {
    "Sort": ("Puts the rows of a table in order.", "names A to Z", None),
    "Ascending": ("From first to last: A to Z, or smallest to largest.", "Ant, Bee, Cat", None),
    "Descending": ("From last to first: Z to A, or largest to smallest.", "Cat, Bee, Ant", None),
    "Header row": ("The top row with the column names. It stays at the top when you sort.", "Title, Year, Rating", None),
    "Smallest to Largest": ("Ascending order for numbers.", "3, 12, 40", None),
    "Largest to Smallest": ("Descending order for numbers.", "40, 12, 3", None),
    "Oldest to Newest": ("Ascending order for dates.", "2019, then 2023", None),
    "Number stored as text": ("A number Excel treats as text. It sorts in the wrong place.", "'12 lines up left", "'12"),
    "Record": ("One row that holds everything about one thing.", "one film: title, year, rating", None),
    "Sort Warning": ("Excel asks if it should include the columns next to your selection.", "Expand the selection", None),
    "Custom Sort": ("The Sort box, where you choose the column, the order and \u201cMy data has headers\u201d.", "Data > Sort", None),
    "Filter": ("Hides the rows you do not want to see. Nothing is deleted.", "show only comedy films", None),
    "Filter arrow": ("The small button in each heading cell. Click it to choose what to show.", "\u25be in B1", "\u25be"),
    "Clear Filter": ("Shows every row again.", "Clear Filter From \u201cGenre\u201d", None),
    "Number Filters": ("Shows rows greater than, less than or equal to a number.", "Rating greater than 7", None),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
        if mark:
            t["mark"] = mark
    return t


REM = {
    1: ["Click one cell in the column you want to sort by, then choose Sort A to Z or Sort Z to A.",
        "A to Z is ascending, and Z to A is descending.",
        "Excel keeps the header row at the top when it can tell the first row holds headings."],
    2: ["For numbers, the same buttons say Smallest to Largest and Largest to Smallest.",
        "Sort largest to smallest to put the top score first.",
        "If numbers line up on the left, they may be text and will not sort properly."],
    3: ["Never sort one column on its own, or each row gets mixed up with other rows' data.",
        "If you see a Sort Warning, choose Expand the selection.",
        "Formats move with their rows, so a highlighted row stays highlighted.",
        "Ctrl + Z undoes a sort that went wrong."],
    4: ["Turn on the filter arrows with Data > Filter or Ctrl + Shift + L.",
        "A filter hides rows. It does not delete them.",
        "A funnel on the arrow and blue row numbers tell you a filter is on.",
        "SUM still adds rows that a filter has hidden."],
    5: ["\u201cFilm collection\u201d sorts whole rows, keeps a highlighted row with its film, and filters to show one format."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
SORT_BOX = {"path": "Data > Sort & Filter > Sort A to Z", "win": "Alt, then A, then S, then A (one key after another)",
            "note": "Click one cell in the column you want to sort by first. <strong>Sort Z to A</strong> is the button next to it "
                    "(<kbd>Alt</kbd>, <kbd>A</kbd>, <kbd>S</kbd>, <kbd>D</kbd>). The same choices are on the Home tab too: "
                    "<strong>Home &gt; Editing &gt; Sort &amp; Filter</strong>."}
NUM_SORT_BOX = {"path": "Home > Editing > Sort & Filter > Sort Smallest to Largest",
                "note": "When the column holds numbers, Excel names the same two choices <strong>Sort Smallest to Largest</strong> and "
                        "<strong>Sort Largest to Smallest</strong>. For dates they are <strong>Sort Oldest to Newest</strong> and <strong>Sort Newest to Oldest</strong>."}
TEXTNUM_BOX = {"mouse": "Click a cell with a small green triangle in its corner, click the warning sign next to it, then choose <strong>Convert to Number</strong>.",
               "note": "Excel marks a number stored as text with a green triangle. You can also type the number again without the apostrophe."}
WARN_BOX = {"path": "Data > Sort & Filter > Sort A to Z",
            "note": "If you select only one column of a table and sort, Excel shows the <strong>Sort Warning</strong> box. "
                    "Choose <strong>Expand the selection</strong>, then click <strong>Sort</strong>. Each row then moves as a whole."}
SORTBOX_BOX = {"path": "Data > Sort & Filter > Sort", "win": "Alt, then A, then S, then S",
               "note": "The Sort box has <strong>Sort by</strong> (the column), <strong>Order</strong> and a <strong>My data has headers</strong> tick box. "
                       "<strong>Add Level</strong> sorts by a second column when two values in the first column are the same."}
FILTER_BOX = {"path": "Data > Sort & Filter > Filter", "win": "Ctrl + Shift + L", "mac": "Command + Shift + F",
              "note": "Click a cell in the table first. Arrows appear in the header row. Click an arrow, untick <strong>(Select All)</strong>, "
                      "tick the values you want and click <strong>OK</strong>. The bar at the bottom of Excel says how many records were found."}
NUMFILTER_BOX = {"path": "Filter arrow > Number Filters > Greater Than Or Equal To", "win": "Alt + Down Arrow opens the menu of the selected filter arrow",
                 "note": "<strong>Number Filters</strong> shows only for a column of numbers. For a column of text, the menu says <strong>Text Filters</strong>. "
                         "To show every row again, click <strong>Data &gt; Sort &amp; Filter &gt; Clear</strong>."}

HOW_SORT = ("<p>On this page, use the <strong>Sort &amp; Filter</strong> buttons above the sheet: <strong>A\u2192Z</strong> is Sort A to Z and "
            "<strong>Z\u2192A</strong> is Sort Z to A. <strong>Undo</strong> under the sheet puts things back.</p>")
HOW_FILTER = ("<p>On this page, click <strong>Filter</strong> above the sheet (or press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>L</kbd>). "
              "A small arrow <strong>\u25be</strong> appears in each header cell. Click it to open its menu.</p>")


def sheet(cells, cols, rows, fmt_=None, open_=(), target=(), widths=None, filter_=None):
    s = {"cells": cells, "cols": cols, "rows": rows, "sort": True}
    if fmt_:
        s["fmt"] = fmt_
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    if filter_:
        s["filter"] = filter_
    return s


def table(head, rows):
    """{"A1": head[0], ...} for a header row and data rows (lists of text)."""
    out = {}
    for r, line in enumerate([head] + rows, 1):
        for c, v in enumerate(line):
            if v != "":
                out[f"{chr(65 + c)}{r}"] = str(v)
    return out


def bold_head(n):
    return each([f"{chr(65 + c)}1" for c in range(n)], {"b": True})


def lessons():
    out = []

    # ---------- Lesson 1: Sort text A to Z and Z to A ----------
    clubs = table(["Name", "Club"], [["Zara", "Art"], ["Leo", "Chess"], ["Amir", "Music"], ["Ella", "Drama"], ["Kofi", "Chess"], ["Mia", "Art"]])
    clubs_za = table(["Name", "Club"], [["Zara", "Art"], ["Mia", "Art"], ["Leo", "Chess"], ["Kofi", "Chess"], ["Ella", "Drama"], ["Amir", "Music"]])
    words = table(["Word", "Letters"], [["river", 5], ["apple", 5], ["moon", 4], ["zebra", 5], ["kite", 4], ["banana", 6]])
    H2 = bold_head(2)
    out.append({
        "id": "sort-text-a-to-z", "title": "Sort Text A to Z and Z to A",
        "summary": "Put a list in alphabetical order with Sort A to Z, or the other way round with Sort Z to A, and see the header row stay at the top.",
        "steps": [
            {"type": "learn", "title": "Putting things in order",
             "html": "<p>A long list is easier to read in order. When you <strong>sort</strong> a table, Excel puts its rows in order by one column.</p>"
                     "<ul><li><strong>Ascending</strong> order goes from first to last: A to Z.</li>"
                     "<li><strong>Descending</strong> order goes from last to first: Z to A.</li></ul><!--term--><!--term--><!--term-->"
                     "<p>You do not need to select the whole table. Click <strong>one cell</strong> in the column you want to sort by, then click a sort button. "
                     "Excel finds the rest of the table by itself.</p>" + HOW_SORT +
                     "<p>Try it: click <strong>A2</strong>, then click <strong>A\u2192Z</strong>.</p>",
             "terms": [term("Sort"), term("Ascending"), term("Descending")],
             "image": img("sort-a-to-z", "A list of six names before and after sorting. Before: Zara, Leo, Amir, Ella, Kofi, Mia. After Sort A to Z: Amir, Ella, Kofi, Leo, Mia, Zara. An arrow shows that A to Z is ascending and Z to A is descending"),
             "sheet": sheet(clubs, 2, 7, fmt_=H2, target=["A2"]),
             "after": "<p>The names are now in alphabetical order, from Amir to Zara. Each person's club moved with them.</p>",
             "excel": SORT_BOX,
             "cheat": [{"code": "Sort A to Z", "say": "Ascending: A to Z (Data > Sort & Filter)"}, {"code": "Sort Z to A", "say": "Descending: Z to A"}]},
            {"type": "quiz", "ask": "You sort the names Zara, Leo, Amir and Ella from A to Z. Which name is at the top?",
             "options": ["Amir", "Zara", "Ella", "Leo"],
             "answer": 0, "explain": "A to Z is alphabetical order, so the name starting with A comes first: Amir."},
            {"type": "learn", "title": "The header row stays at the top",
             "html": "<p>Row 1 holds the column names, <strong>Name</strong> and <strong>Club</strong>. This is the <strong>header row</strong>.</p><!--term-->"
                     "<p>When the header row looks different from the data, for example in bold, Excel knows it is not a name and leaves it at the top. "
                     "Only the rows under it are sorted.</p>"
                     "<p>Try it: click <strong>B2</strong> in the Club column, then click <strong>Z\u2192A</strong>.</p>",
             "terms": [term("Header row")],
             "image": img("data-tab-sort-filter", "The Sort and Filter group on Excel's Data tab, with the buttons Sort A to Z, Sort Z to A, Sort, Filter and Clear labelled. Below, a table whose bold header row Name and Club stays at the top while the rows under it are sorted"),
             "sheet": sheet(clubs, 2, 7, fmt_=H2, target=["B2"]),
             "after": "<p>The clubs now go from Music down to Art, and <strong>Name</strong> and <strong>Club</strong> are still in row 1. "
                      "Capital letters do not matter when Excel sorts.</p>",
             "excel": SORT_BOX,
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A1 holds the bold heading Name, and A2 to A5 hold names. You click A3 and click Sort Z to A. What is in A1 now?",
             "sheet": {"cells": table(["Name"], [["Ben"], ["Ana"], ["Dev"], ["Cy"]]), "cols": 1, "rows": 5, "fmt": {"A1": {"b": True}}},
             "options": ["Name", "Dev", "Ana", "Cy"],
             "answer": 0, "explain": "The bold header row stays at the top. Only A2 to A5 are sorted, so A1 still says Name and A2 now says Dev."},
            {"type": "fill", "ask": "Complete the sentences about sorting.",
             "code": ["Sort A to Z puts text in [[ascending]] order.", "Sort Z to A puts text in [[descending]] order."],
             "extra": ["random", "header"],
             "explain": "A to Z is ascending, from first to last. Z to A is descending, from last to first."},
            {"type": "code", "title": "Find the mistake: the wrong way round",
             "html": "<p>A teacher wanted this list in alphabetical order, but someone sorted it <strong>Z to A</strong>. Now Zara is at the top.</p>"
                     "<p>Sort the table by <strong>Name</strong>, <strong>A to Z</strong>. Keep the header row at the top.</p>",
             "sheet": sheet(clubs_za, 2, 7, fmt_=H2, target=["A2"]),
             "hint": "Click any name, such as A2, then click A\u2192Z.",
             "checks": [sorted_("A2:B7", "A", "asc", "The names in A2 to A7 go from A to Z, with each club still next to its name",
                                "Sort the names A to Z. Now {got}."),
                        head_is("A1", "Name")],
             "solution": ["Sort A2:B7 by A: A to Z"]},
            {"type": "code", "title": "Your turn: a word list",
             "html": "<p>Put these spelling words in alphabetical order.</p>"
                     "<ul><li>Sort the table by <strong>Word</strong>, <strong>A to Z</strong>.</li>"
                     "<li>Each word must keep its number of letters next to it.</li></ul>"
                     "<p>You should see <strong>apple</strong> at the top and <strong>zebra</strong> at the bottom.</p>",
             "sheet": sheet(words, 2, 7, fmt_=H2),
             "hint": "Click a word in column A, then click A\u2192Z.",
             "checks": [sorted_("A2:B7", "A", "asc", "The words in A2 to A7 go from A to Z, each with its number of letters", "Sort the words A to Z. Now {got}."),
                        head_is("A1", "Word")],
             "solution": ["Sort A2:B7 by A: A to Z"]},
        ]})

    # ---------- Lesson 2: Sort numbers smallest to largest ----------
    scores = table(["Name", "Score"], [["Ana", 14], ["Ben", 9], ["Cai", 20], ["Dee", 12], ["Eli", 17], ["Fay", 11]])
    textnum = dict(scores, B5="'12")
    bad17 = dict(scores, B6="'17")
    times = table(["Runner", "Time"], [["Ola", 14.2], ["Raj", 13.8], ["Sue", 15.1], ["Tim", 13.5], ["Uma", 14.9], ["Viv", 13.9]])
    out.append({
        "id": "sort-numbers", "title": "Sort Numbers Smallest to Largest",
        "summary": "Sort numbers smallest to largest or largest to smallest, find the top score, and spot numbers stored as text that sort in the wrong place.",
        "steps": [
            {"type": "learn", "title": "Numbers in order",
             "html": "<p>The same two buttons sort numbers. For numbers, Excel calls them:</p>"
                     "<ul><li><strong>Smallest to Largest</strong>: ascending, such as 3, 12, 40.</li>"
                     "<li><strong>Largest to Smallest</strong>: descending, such as 40, 12, 3.</li></ul><!--term--><!--term-->"
                     "<p>Sorting largest to smallest is a quick way to find the top score: it ends up in the first row.</p>"
                     "<p>Try it: click <strong>B2</strong>, then click <strong>Z\u2192A</strong> to sort the scores largest to smallest.</p>",
             "terms": [term("Smallest to Largest"), term("Largest to Smallest")],
             "image": img("sort-numbers", "A column of scores, 14, 9, 20, 12, 17 and 11, sorted two ways. Smallest to Largest gives 9, 11, 12, 14, 17, 20. Largest to Smallest gives 20, 17, 14, 12, 11, 9, so the top score is first"),
             "sheet": sheet(scores, 2, 7, fmt_=H2, target=["B2"]),
             "after": "<p>Cai's 20 is at the top: the highest score. Each name moved with its score.</p>",
             "excel": NUM_SORT_BOX,
             "cheat": [{"code": "Smallest to Largest", "say": "Ascending order for numbers (the A\u2192Z button)"},
                       {"code": "Largest to Smallest", "say": "Descending order for numbers (the Z\u2192A button)"}]},
            {"type": "quiz", "ask": "You want the highest score in the first row of the table. Which sort do you choose?",
             "options": ["Largest to Smallest", "Smallest to Largest", "A to Z", "Oldest to Newest"],
             "answer": 0, "explain": "Largest to Smallest is descending order for numbers, so the biggest number comes first."},
            {"type": "learn", "title": "Dates, and numbers stored as text",
             "html": "<p>Excel keeps a date as a number, so dates sort in time order too. For dates, the buttons are <strong>Oldest to Newest</strong> "
                     "and <strong>Newest to Oldest</strong>.</p><!--term-->"
                     "<p>Sometimes a number is kept as text, for example when it was typed with an apostrophe, like <strong>'12</strong>. "
                     "A <strong>number stored as text</strong> lines up on the left of its cell, and Excel sorts it after all the real numbers.</p><!--term-->"
                     "<p>Try it: Dee's score in <strong>B5</strong> is text. Click <strong>B2</strong> and click <strong>A\u2192Z</strong>. Where does 12 end up?</p>",
             "terms": [term("Oldest to Newest"), term("Number stored as text")],
             "image": img("numbers-stored-as-text", "A column of scores where 12 lines up on the left because it is stored as text. After Sort Smallest to Largest the real numbers 9, 11, 14, 17, 20 come first, and the text 12 is left at the bottom"),
             "sheet": sheet(textnum, 2, 7, fmt_=H2, target=["B5"]),
             "after": "<p>12 went to the bottom, after 20, because it is text. Excel sorts numbers first, then text. "
                      "Typing 12 again without the apostrophe makes it a real number.</p>",
             "excel": TEXTNUM_BOX,
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2 to B5 hold the numbers 30, 4, 100 and 25. You sort them Smallest to Largest. Which number is at the top?",
             "sheet": {"cells": table(["Points"], [[30], [4], [100], [25]]), "cols": 1, "rows": 5, "fmt": {"A1": {"b": True}}},
             "options": ["4", "100", "30", "25"],
             "answer": 0, "explain": "Smallest to Largest puts the smallest number first. 4 is the smallest, then 25, 30 and 100."},
            {"type": "fill", "ask": "Complete the sentences about sorting numbers.",
             "code": ["Smallest to Largest is [[ascending]] order.", "Dates sort from Oldest to [[Newest]]."],
             "extra": ["descending", "Latest"],
             "explain": "Smallest to Largest is ascending, like A to Z. Excel names the date order Oldest to Newest."},
            {"type": "code", "title": "Find the mistake: 17 will not sort",
             "html": "<p>Eli's score in <strong>B6</strong> was typed as text, so it lines up on the left and sorts in the wrong place.</p>"
                     "<ul><li>Type <strong>17</strong> in <strong>B6</strong> again, as a number.</li>"
                     "<li>Then sort the table by <strong>Score</strong>, <strong>Largest to Smallest</strong>.</li></ul>"
                     "<p>You should see Cai's 20 at the top and Ben's 9 at the bottom.</p>",
             "sheet": sheet(bad17, 2, 7, fmt_=H2, open_=["B2", "B3", "B4", "B5", "B6", "B7"], target=["B6"]),
             "hint": "Click B6, type 17 and press Enter. Then click a score and click Z\u2192A.",
             "checks": [sorted_("A2:B7", "B", "desc", "Every score is a number, and the scores go from largest to smallest",
                                "Fix the text number, then sort largest to smallest. Now {got}.", numbers=True),
                        head_is("A1", "Name")],
             "solution": ["B6: 17", "Sort A2:B7 by B: Largest to Smallest"]},
            {"type": "code", "title": "Your turn: the fastest runner first",
             "html": "<p>These are the times, in seconds, for a 100 m race. The fastest runner has the <strong>smallest</strong> time.</p>"
                     "<p>Sort the table by <strong>Time</strong>, <strong>Smallest to Largest</strong>, so the fastest runner is first. "
                     "You should see <strong>Tim</strong> (13.5) at the top.</p>",
             "sheet": sheet(times, 2, 7, fmt_=H2),
             "hint": "Click a time in column B, then click A\u2192Z.",
             "checks": [sorted_("A2:B7", "B", "asc", "The times go from smallest to largest, each next to its runner", "Sort the times smallest to largest. Now {got}."),
                        head_is("A1", "Runner")],
             "solution": ["Sort A2:B7 by B: Smallest to Largest"]},
        ]})

    # ---------- Lesson 3: Keep rows together ----------
    team = table(["Name", "Team", "Points"], [["Ana", "Red", 12], ["Ben", "Blue", 18], ["Cai", "Gold", 7], ["Dee", "Red", 15], ["Eli", "Blue", 9], ["Fay", "Gold", 11]])
    star = {**bold_head(3), **each(["A3", "B3", "C3"], {"bg": "#FFF2CC"})}
    gap = table(["Name", "Points"], [["Ben", 18], ["Ana", 12], ["Cai", 7], ["", ""], ["Dee", 15], ["Eli", 9], ["Fay", 11]])
    out.append({
        "id": "keep-rows-together", "title": "Keep Rows Together",
        "summary": "Sort a whole table so each row moves as one record, answer Excel's Sort Warning, use the Sort box, and see formats move with their rows.",
        "steps": [
            {"type": "learn", "title": "A row is a record",
             "html": "<p>In a table, one row holds everything about one thing: a name, a team and the points. This is a <strong>record</strong>.</p><!--term-->"
                     "<p>When you sort, every record must move as a whole. If only one column moves, the points end up next to the wrong names, and the table is wrong.</p>"
                     "<p>If you select just one column and click a sort button, Excel shows a <strong>Sort Warning</strong>. "
                     "It asks if it should include the columns next to your selection.</p><!--term-->"
                     "<p>Try it: type <strong>C2:C7</strong> in the Name Box and press <kbd>Enter</kbd>. Click <strong>Z\u2192A</strong>, "
                     "choose <strong>Expand the selection</strong> and click <strong>Sort</strong>.</p>",
             "terms": [term("Record"), term("Sort Warning")],
             "image": img("sort-mixing-rows", "Two results of sorting a table of names and points by points. Wrong: only the Points column was sorted, so Ana now has 18 points, which belong to Ben. Right: the whole table was sorted, so each name kept its own points"),
             "sheet": sheet(team, 3, 7, fmt_=bold_head(3), widths={"A": 70, "B": 70, "C": 70}),
             "after": "<p>Each name, team and score moved together, so Ben's 18 is still Ben's. Try it again with <strong>Continue with the current selection</strong> "
                      "to see the rows get mixed up, then click <strong>Undo</strong>.</p>",
             "excel": WARN_BOX},
            {"type": "quiz", "ask": "Only the Points column is sorted. The Name column stays as it was. What happens?",
             "options": ["The points end up next to the wrong names", "The names move to stay with their own points", "Excel clears the names that do not match now", "The points go back to their old order later"],
             "answer": 0, "explain": "The points move but the names do not, so each name gets someone else's points. Always sort the whole table."},
            {"type": "learn", "title": "The Sort box, and formats that move",
             "html": "<p>The <strong>Sort</strong> button opens the Sort box. It lets you choose the column to sort by, the order, and tick "
                     "<strong>My data has headers</strong> so the header row stays at the top.</p><!--term-->"
                     "<p>A sort moves everything in a row: what is typed, formulas and formats. Ben's row has a yellow fill. After a sort, it is still Ben's row that is yellow.</p>"
                     "<p>If a sort goes wrong, press <kbd>Ctrl</kbd> + <kbd>Z</kbd> straight away to undo it.</p>"
                     "<p>Try it: click a cell in the table, click <strong>Sort</strong>, choose <strong>Points</strong> and <strong>Largest to Smallest</strong>, then click <strong>OK</strong>.</p>",
             "terms": [term("Custom Sort")],
             "image": img("sort-box", "The Sort box: Sort by Points, Order Largest to Smallest, and a ticked box My data has headers, with OK and Cancel buttons. Beside it, the yellow row for Ben moves to the top with its fill"),
             "sheet": sheet(team, 3, 7, fmt_=star, widths={"A": 70, "B": 70, "C": 70}),
             "after": "<p>Ben has the most points, so his row is now row 2, and the yellow fill went with it.</p>",
             "excel": SORTBOX_BOX,
             "cheat": [{"code": "Data > Sort", "say": "The Sort box: column, order and My data has headers"}, {"code": "Ctrl + Z", "say": "Undo a sort that went wrong"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Row 3, Ben's row, has a yellow fill. Ben has the most points. You sort the whole table by Points, Largest to Smallest. Where is the yellow fill now?",
             "sheet": {"cells": team, "cols": 3, "rows": 7, "fmt": star},
             "options": ["On row 2, with Ben", "On row 3, with Ana", "On every row", "Nowhere: sorting removes fills"],
             "answer": 0, "explain": "Formats move with their row. Ben's row goes to the top, row 2, and takes its yellow fill with it."},
            {"type": "fill", "ask": "Complete the sentences about keeping rows together.",
             "code": ["Choose [[Expand]] the selection to keep each row together.", "Press Ctrl + [[Z]] to undo a sort."],
             "extra": ["Continue", "Y"],
             "explain": "Expand the selection sorts the whole table. Ctrl + Z undoes the last thing you did."},
            {"type": "code", "title": "Find the mistake: an empty row splits the table",
             "html": "<p>Row 5 is empty. Excel stops the table at an empty row, so when someone clicked <strong>B2</strong> and sorted, "
                     "only rows 2 to 4 were sorted. Dee's 15 should be second.</p>"
                     "<ul><li>Select the whole table, <strong>A1:B8</strong> (type it in the Name Box).</li>"
                     "<li>Click <strong>Sort</strong>, choose <strong>Points</strong> and <strong>Largest to Smallest</strong>, and click <strong>OK</strong>.</li></ul>"
                     "<p>The empty row goes to the bottom, because empty cells always sort last.</p>",
             "sheet": sheet(gap, 2, 8, fmt_=H2),
             "hint": "Type A1:B8 in the Name Box and press Enter. Click Sort, pick Points and Largest to Smallest, then OK.",
             "checks": [sorted_("A2:B8", "B", "desc", "All the points, from row 2 to row 8, go from largest to smallest", "Sort the whole table largest to smallest. Now {got}."),
                        head_is("A1", "Name")],
             "solution": ["Sort A2:B8 by B: Largest to Smallest"]},
            {"type": "code", "title": "Your turn: the top scorer first",
             "html": "<p>Sort the whole table by <strong>Points</strong>, <strong>Largest to Smallest</strong>.</p>"
                     "<ul><li>Every name must keep its team and points.</li><li>Ben's yellow fill must stay on Ben's row.</li></ul>",
             "sheet": sheet(team, 3, 7, fmt_=star, widths={"A": 70, "B": 70, "C": 70}),
             "hint": "Click a cell in the Points column, such as C2, then click Z\u2192A.",
             "checks": [sorted_("A2:C7", "C", "desc", "The points go from largest to smallest, and every row, with its fill, moved as a whole",
                                "Sort the whole table by Points, largest to smallest. Now {got}.", formats=True),
                        head_is("A1", "Name")],
             "solution": ["Sort A2:C7 by C: Largest to Smallest"]},
        ]})

    # ---------- Lesson 4: Filter to show only some rows ----------
    sports = table(["Name", "Event", "Points"], [["Ana", "Sprint", 8], ["Ben", "Relay", 6], ["Cai", "Long jump", 9], ["Dee", "Relay", 10],
                                                 ["Eli", "Sprint", 5], ["Fay", "Long jump", 7], ["Gus", "Relay", 8], ["Hana", "Sprint", 9]])
    sports_total = dict(sports, A11="Total", C11="=SUM(C2:C9)")   # 62
    SW = {"A": 84, "B": 110, "C": 90}   # room for the filter arrows at 390px
    out.append({
        "id": "filter-rows", "title": "Filter to Show Only Some Rows",
        "summary": "Add filter arrows to a header row, show only the rows you need, use Number Filters, and clear a filter to see every row again.",
        "steps": [
            {"type": "learn", "title": "Show only the rows you need",
             "html": "<p>A <strong>filter</strong> hides the rows you do not want to see, so you can look at just some of them. Nothing is deleted.</p><!--term-->"
                     "<p>Turn the filter on and a <strong>filter arrow</strong> appears in each cell of the header row. "
                     "Click an arrow, tick the values you want to see and click <strong>OK</strong>.</p><!--term-->" + HOW_FILTER +
                     "<p>Try it: click <strong>A2</strong> and click <strong>Filter</strong>. Click the arrow in <strong>B1</strong> (Event), "
                     "untick <strong>(Select All)</strong>, tick <strong>Relay</strong> and click <strong>OK</strong>.</p>",
             "terms": [term("Filter"), term("Filter arrow")],
             "image": img("filter-arrows", "A sports day table with filter arrows in the header row. The Event column is filtered to Relay, so its arrow shows a funnel. Only rows 3, 5 and 8 show, their row numbers are blue, and the hidden rows are skipped"),
             "sheet": sheet(sports, 3, 9, fmt_=bold_head(3), widths=SW),
             "after": "<p>Only the three Relay rows show: 3 of 8 records. Look at the row numbers: they jump from 1 to 3 to 5 to 8, and they are blue. "
                      "The other rows are hidden, not deleted.</p>",
             "excel": FILTER_BOX,
             "cheat": [{"code": "Ctrl + Shift + L", "say": "Filter arrows on or off (Data > Filter)"}]},
            {"type": "quiz", "ask": "You filter a table to show only the Relay rows. What happens to the other rows?",
             "options": ["They are hidden, not deleted", "They are deleted", "They move to the bottom", "They turn yellow"],
             "answer": 0, "explain": "A filter only hides rows. Clear the filter and every row comes back."},
            {"type": "learn", "title": "Number Filters and Clear Filter",
             "html": "<p>For a column of numbers, the arrow menu has <strong>Number Filters</strong>. They show rows with a value greater than, less than or equal to a number.</p><!--term-->"
                     "<p>A funnel on an arrow and blue row numbers tell you a filter is on. To see every row again, use <strong>Clear Filter From</strong> in that arrow's menu, "
                     "or the <strong>Clear</strong> button.</p><!--term-->"
                     "<p>Be careful: <strong>SUM</strong> still adds the rows a filter hides. C11 adds C2 to C9, and it shows the same total whatever you filter.</p>"
                     "<p>Try it: click the arrow in <strong>C1</strong> (Points). Under Number Filters, choose <strong>Greater Than Or Equal To</strong>, "
                     "type <strong>8</strong> and click <strong>OK</strong>. Then click <strong>Clear</strong>.</p>",
             "terms": [term("Number Filters"), term("Clear Filter")],
             "image": img("number-filters", "The filter arrow menu of the Points column: Sort Smallest to Largest, Sort Largest to Smallest, Clear Filter From Points, and Number Filters with Greater Than Or Equal To 8. Below, five rows with 8 or more points are showing, and the SUM total underneath still shows 62"),
             "sheet": sheet(sports_total, 3, 11, fmt_=bold_head(3), widths=SW, filter_={"box": "A1:C9"}),
             "after": "<p>Five players have 8 points or more: 5 of 8 records. The total in C11 still shows <strong>62</strong>, the total of all eight rows. "
                      "After <strong>Clear</strong>, every row is back.</p>",
             "excel": NUMFILTER_BOX,
             "cheat": [{"code": "Alt + \u2193", "say": "Open the menu of the selected filter arrow"}, {"code": "Data > Clear", "say": "Show every row again (the arrows stay)"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "C2 to C9 add up to 62, and C11 holds =SUM(C2:C9). A filter shows only the three Relay rows, worth 6, 10 and 8 points. What does C11 show?",
             "options": ["62", "24", "38", "0"],
             "answer": 0, "explain": "SUM still adds rows that a filter hides, so C11 still shows 62, the total of all eight rows."},
            {"type": "fill", "ask": "Complete the sentences about filters.",
             "code": ["A filter [[hides]] rows. It does not delete them.", "Ctrl + Shift + [[L]] turns the filter arrows on or off."],
             "extra": ["deletes", "F"],
             "explain": "A filter only hides rows. Ctrl + Shift + L is the Windows shortcut for Data > Filter."},
            {"type": "code", "title": "Find the mistake: where did everyone go?",
             "html": "<p>A teacher opened this sheet and thought five players were missing. A filter was left on: it only shows the <strong>Sprint</strong> rows. "
                     "Look for the funnel in <strong>B1</strong> and the blue row numbers.</p>"
                     "<p>Show every row again.</p>",
             "sheet": sheet(sports, 3, 9, fmt_=bold_head(3), widths=SW, filter_={"box": "A1:C9", "crit": {"B": {"vals": ["sprint"]}}}),
             "hint": "Click Clear above the sheet, or click the arrow in B1 and choose Clear Filter From \u201cEvent\u201d.",
             "checks": [filtered("A1:C9", "Every row from 2 to 9 shows", "Show every row again. Now {got}.", where="all")],
             "solution": ["Clear filter"]},
            {"type": "code", "title": "Your turn: 8 points or more",
             "html": "<p>Filter the table to show only the players with <strong>8 points or more</strong>.</p>"
                     "<ul><li>Turn on the filter arrows.</li><li>Use the arrow in <strong>C1</strong>: Number Filters, Greater Than Or Equal To, 8.</li></ul>"
                     "<p>You should see 5 of 8 records.</p>",
             "sheet": sheet(sports, 3, 9, fmt_=bold_head(3), widths=SW),
             "hint": "Click a cell in the table and click Filter. Click the arrow in C1, choose Greater Than Or Equal To, type 8 and click OK.",
             "checks": [filtered("A1:C9", "The header row A1 to C1 has filter arrows", "Turn on the filter arrows for the table. Now {got}."),
                        filtered("A1:C9", "Only the rows with 8 points or more show", "Show only the rows with 8 points or more. Now {got}.",
                                 where={"col": "C", "op": ">=", "value": 8})],
             "solution": ["Filter A1:C9 by C: greater than or equal to 8"]},
        ]})

    # ---------- Lesson 5: Quiz and project ----------
    films = table(["Title", "Year", "Format", "My rating"],
                  [["Toy Story", 1995, "DVD", 8], ["Paddington", 2014, "Blu-ray", 9], ["Home Alone", 1990, "DVD", 7], ["Frozen", 2013, "Streaming", 8],
                   ["Finding Nemo", 2003, "DVD", 9], ["Matilda", 1996, "Streaming", 6], ["Coco", 2017, "Blu-ray", 10], ["The Lion King", 1994, "DVD", 9]])
    fav = {**bold_head(4), **each(["A8", "B8", "C8", "D8"], {"bg": "#FFF2CC"})}
    out.append({
        "id": "section-6-quiz-and-project", "title": "Quiz and Project: Film Collection",
        "summary": "Check what you learned in Section 6, then sort and filter a film collection, keeping every row and its highlight together, first here and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 6 in a nutshell",
             "html": "<ul><li><strong>Sort</strong> puts rows in order: A to Z or Z to A for text, Smallest to Largest for numbers, Oldest to Newest for dates.</li>"
                     "<li>Click one cell in the column to sort by. Excel sorts the whole table and keeps a bold header row at the top.</li>"
                     "<li>Every row is a record and moves as a whole, with its formats. If you see a Sort Warning, choose Expand the selection.</li>"
                     "<li>Empty cells always go to the bottom, and numbers stored as text sort after real numbers.</li>"
                     "<li>A <strong>filter</strong> hides rows, it does not delete them. Use the filter arrows, Number Filters and Clear. SUM still adds hidden rows.</li></ul>"
                     "<p>The project is a <strong>film collection</strong>: a list of films with the year, how you own each one and your own rating out of 10.</p>",
             "image": img("film-collection", "A film collection table with the columns Title, Year, Format and My rating, sorted by year from Home Alone (1990) to Coco (2017), with filter arrows in the header row. The Format column is filtered to DVD, and Coco's row has a yellow fill")},
            {"type": "quiz", "ask": "Which order puts text from A to Z?",
             "options": ["Ascending", "Descending", "Filtered", "Merged"],
             "answer": 0, "explain": "Ascending goes from first to last: A to Z for text, smallest to largest for numbers."},
            {"type": "quiz", "ask": "You sort a column of numbers with Sort Largest to Smallest. What is in the first row under the header?",
             "options": ["The largest number", "The smallest number", "The first number you typed", "An empty cell"],
             "answer": 0, "explain": "Largest to Smallest is descending order, so the biggest number comes first."},
            {"type": "quiz", "ask": "Where do empty cells go when you sort a column?",
             "options": ["To the bottom, whichever order you choose", "To the top, whichever order you choose", "To the top for A to Z, the bottom for Z to A", "They stay in the same rows as before"],
             "answer": 0, "explain": "Empty cells always go last, for A to Z and for Z to A."},
            {"type": "quiz", "ask": "Excel shows a Sort Warning. Which choice keeps each row together?",
             "options": ["Expand the selection", "Continue with the current selection", "Cancel and sort again", "Clear Filter"],
             "answer": 0, "explain": "Expand the selection sorts the whole table, so every record moves as a whole."},
            {"type": "quiz", "ask": "Which shortcut turns the filter arrows on or off in Excel for Windows?",
             "options": ["Ctrl + Shift + L", "Ctrl + F", "Ctrl + L", "Alt + F"],
             "answer": 0, "explain": "Ctrl + Shift + L turns the filter arrows on and off, the same as Data > Filter. On a Mac it is Command + Shift + F."},
            {"type": "quiz", "ask": "A filter deletes the rows it does not show.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. A filter only hides rows. Clear the filter and they come back."},
            {"type": "quiz", "ask": "The row numbers are blue and go 1, 2, 5, 8. What does this tell you?",
             "options": ["A filter is hiding some rows", "Rows 3, 4, 6 and 7 were deleted", "The rows are sorted Z to A", "The sheet is protected"],
             "answer": 0, "explain": "Blue row numbers that skip are the sign of a filter. The missing rows are hidden, not deleted."},
            {"type": "quiz", "ask": "One row in a table has a yellow fill. You sort the whole table. What happens to the yellow fill?",
             "options": ["It moves with its row", "It stays where it was", "It is removed", "It spreads to every row"],
             "answer": 0, "explain": "A sort moves everything in a row, formats included, so the yellow fill stays with its record."},
            {"type": "fill", "ask": "Complete the sentences about sorting.",
             "code": ["Click [[one]] cell in the column, then click Sort A to Z.", "Empty cells always sort to the [[bottom]]."],
             "extra": ["every", "top"],
             "explain": "One cell is enough: Excel finds the whole table. Empty cells go last whatever the order."},
            {"type": "fill", "ask": "Complete the sentences about filters.",
             "code": ["A [[funnel]] on a filter arrow shows that column is filtered.", "Number [[Filters]] show rows greater than a number."],
             "extra": ["star", "Sorts"],
             "explain": "The funnel and blue row numbers show a filter is on. Number Filters compare numbers, such as Greater Than."},
            {"type": "code", "project": True, "title": "Project: Film collection",
             "html": "<p>This is a family's <strong>film collection</strong>. Their favourite, <strong>Coco</strong>, has a yellow fill.</p>"
                     "<ul><li>Sort the table by <strong>Year</strong>, <strong>oldest first</strong> (Smallest to Largest).</li>"
                     "<li>Every film must keep its year, format and rating, and Coco must keep its yellow fill.</li>"
                     "<li>Then filter the table to show only the films on <strong>DVD</strong>.</li></ul>"
                     "<p>You should see <strong>4 of 8 records</strong>: Home Alone, The Lion King, Toy Story and Finding Nemo, in that order.</p>",
             "sheet": sheet(films, 4, 9, fmt_=fav, widths={"A": 120, "B": 84, "C": 100, "D": 116}),
             "hint": "Click a year, such as B2, and click A\u2192Z. Then click Filter, click the arrow in C1, tick only DVD and click OK.",
             "checks": [sorted_("A2:D9", "B", "asc", "The films go from the oldest year to the newest, each row whole, with Coco still yellow",
                                "Sort the films by Year, oldest first. Now {got}.", formats=True),
                        filtered("A1:D9", "The header row A1 to D1 has filter arrows", "Turn on the filter arrows for the table. Now {got}."),
                        filtered("A1:D9", "Only the DVD films show", "Show only the films on DVD. Now {got}.", where={"col": "C", "in": ["DVD"]}),
                        head_is("A1", "Title")],
             "solution": ["Sort A2:D9 by B: Smallest to Largest", "Filter A1:D9 by C: DVD"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and sort and filter the same film collection in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click a year, such as <strong>B2</strong>. Click <strong>Data &gt; Sort &amp; Filter &gt; Sort A to Z</strong>. The films now go from 1990 to 2017, and Coco is still yellow.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>Z</kbd>, then sort again with <strong>Data &gt; Sort</strong>: choose <strong>Year</strong> and <strong>Smallest to Largest</strong>, and check that <strong>My data has headers</strong> is ticked.</li>"
                     "<li>Click <strong>Data &gt; Filter</strong> (<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>L</kbd>). Click the arrow in <strong>C1</strong>, "
                     "untick <strong>(Select All)</strong>, tick <strong>DVD</strong> and click <strong>OK</strong>.</li>"
                     "<li>Look at the bottom of the Excel window: it says <strong>4 of 8 records found</strong>. The row numbers are blue.</li>"
                     "<li>Try a Number Filter on <strong>My rating</strong>: Greater Than Or Equal To 9. Then click <strong>Data &gt; Clear</strong>.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "excel": {"path": "Data > Sort & Filter", "win": "Ctrl + Shift + L turns the filter arrows on or off", "mac": "Command + Shift + F turns the filter arrows on or off"},
             "remember": REM[5]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 6)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-6.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-6.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
