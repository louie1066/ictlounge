"""Builds content/excel-advanced/notes-2.json (Excel Advanced, Section 2 notes). Run: python3 scripts/make_excel_advanced_notes2.py  (after make_excel_advanced_section2.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section2.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, col  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section2 import T, REM, TEXT_BOX, MID_BOX, FIND_BOX, JOIN_BOX, TRIM_BOX, VALUE_BOX, EXAM_FIND, table, filled, down  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-2.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def sh(heads, rows, target, extra=None, **kw):
    cells = table(heads, rows) | (extra or {})
    n = max(int(k[1:]) for k in cells)
    return {"cells": cells, "cols": len(heads) + 1, "rows": n + 1, "bold": [f"{'ABCDE'[i]}1" for i in range(len(heads))], "fill": True, "adv": ["f4"], "target": target} | kw


def ex(heads, rows, lines, shows, extra=None, **kw):
    """A finished example sheet."""
    return solve(sh(heads, rows, [], extra, **kw), lines, shows)


W = {"widths": {"A": 124}}
CONCEPTS = [
    concept("left-and-right", "LEFT and RIGHT",
            "<p>Codes often hold several facts in one cell. LEFT and RIGHT take characters from the two ends.</p>",
            ["Character", "LEFT", "RIGHT"],
            ["Look at the code and find the part you need.", "Is it at the start? Use LEFT. Is it at the end? Use RIGHT.", "Count the characters in that part.", "Type the cell, a comma and the number, then fill down."],
            TEXT_BOX,
            ("Train codes", "<p>The first 2 characters are the line. The last 3 are the number.</p>",
             ex(["Train", "Line", "Number"], [["NE-405"], ["SW-118"]], down("B", "=LEFT(A{r},2)", 2, 3) + down("C", "=RIGHT(A{r},3)", 2, 3), {"B2": "NE", "C3": "118"}), ["=LEFT(A2,2) takes N and E.", "=RIGHT(A2,3) takes 4, 0 and 5."]),
            [("=RIGHT(A2,3) gives 504", "RIGHT counts from the end, but it does not turn the text round.", "It gives 405"), ("=LEFT(A2;2)", "Excel in English uses commas between the parts.", "=LEFT(A2,2)")],
            [task("Easy", "Chess squares", "<p>A chess square has a letter and a digit. Show the letter in <strong>B2:B4</strong> and the digit in <strong>C2:C4</strong>.</p>",
                  sh(["Square", "Letter", "Digit"], [["E4"], ["B7"], ["H1"]], col("B", 2, 4) + col("C", 2, 4)), down("B", "=LEFT(A{r})", 2, 4) + down("C", "=RIGHT(A{r})", 2, 4),
                  "<p>You need only one character each time, so you can leave out the number. =LEFT(A2,1) is right too.</p>", {"B2": "E", "C4": "1"})], (1, 2, 3)),
    concept("mid-take-the-middle", "MID: take the middle",
            "<p>MID reaches the part of a text that LEFT and RIGHT cannot.</p>",
            ["MID", "Start position"],
            ["Count from the first character, which is number 1.", "Write down where your part starts.", "Count how many characters it has.", "Type =MID(cell,start,how many).", "To go to the end, use a big number such as 50."],
            MID_BOX,
            ("Film codes", "<p>The year starts at character 3.</p>", ex(["Film code", "Year"], [["DR1994UK"], ["CO2016FR"]], down("B", "=MID(A{r},3,4)", 2, 3), {"B2": "1994", "B3": "2016"}, **W), ["D is 1 and R is 2, so the year starts at 3.", "It has 4 digits."]),
            [("=MID(A2,3)", "MID needs all three parts.", "=MID(A2,3,4)"), ("=MID(A2,0,2)", "There is no character 0, so you get #VALUE!.", "=MID(A2,1,2)")],
            [task("Medium", "Month codes", "<p>Each invoice number has a month in the middle, such as <strong>INV-MAR-26</strong>. Show the month in <strong>B2:B4</strong>.</p>",
                  sh(["Invoice", "Month"], [["INV-MAR-26"], ["INV-JUL-08"], ["INV-DEC-15"]], col("B", 2, 4), **W), down("B", "=MID(A{r},5,3)", 2, 4),
                  "<p>INV and the dash are characters 1 to 4, so the month starts at 5 and has 3 letters.</p>", {"B2": "MAR", "B4": "DEC"})], (4, 5)),
    concept("find-where-is-it", "FIND: where is it?",
            "<p>FIND counts for you. It tells you where a character is, and you can use that number in other formulas.</p>",
            ["FIND", "Case-sensitive"],
            ["Type =FIND( and the character you want, in quotes.", "Type a comma and the cell to look in.", "Press Enter. The answer is a number.", "If you see #VALUE!, check the capital letters and the spaces."],
            FIND_BOX,
            ("Where is the full stop?", "<p>Each file name has a full stop at a different place.</p>", ex(["File", "Full stop at"], [["map.png"], ["holiday.jpg"]], down("B", '=FIND(".",A{r})', 2, 3), {"B2": "4", "B3": "8"}, widths={"A": 112, "B": 96}), ["map has 3 letters, so the full stop is number 4.", "holiday has 7 letters, so it is number 8."]),
            [("=FIND(@,A2)", "The character is text, so it needs quotes.", '=FIND("@",A2)'), ('=FIND(A2,"@")', "The parts are the wrong way round.", '=FIND("@",A2)')],
            [task("Easy", "Find the colon", "<p>Show the position of the <strong>colon</strong> (:) in <strong>B2:B4</strong>.</p>",
                  sh(["Label", "Colon at"], [["Size: large"], ["Colour: green"], ["Age: 14"]], col("B", 2, 4), **W), down("B", '=FIND(":",A{r})', 2, 4), "<p>The answers are 5, 7 and 4. The spaces come after the colon, so they do not change the answer.</p>", {"B2": "5", "B3": "7", "B4": "4"})], (6, 7, 8)),
    concept("split-text-at-a-space-or-dash", "Split text at a space or dash",
            "<p>When every row has a different length, find the separator first. Then use its position inside LEFT or MID.</p>",
            ["Separator", "Function inside a function"],
            ["Find the character that splits the parts.", "First part: LEFT, with FIND minus 1.", "Second part: MID, starting at FIND plus 1, with a big number at the end.", "Check a short row and a long row."],
            EXAM_FIND,
            ("Football scores", "<p>Each score has a colon between the goals. The ' at the start keeps the score as text. Without it, Excel reads 3:1 as a time.</p>", ex(["Score", "Home", "Away"], [["'3:1"], ["'12:10"]], down("B", '=LEFT(A{r},FIND(":",A{r})-1)', 2, 3) + down("C", '=MID(A{r},FIND(":",A{r})+1,50)', 2, 3), {"B2": "3", "C2": "1", "B3": "12", "C3": "10"}),
             ["In 12:10 the colon is character 3.", "LEFT takes 3 \u2212 1 = 2 characters: 12.", "MID starts at 3 + 1 = 4: 10."]),
            [('=LEFT(A2,FIND(":",A2))', "The colon is part of the answer.", '=LEFT(A2,FIND(":",A2)-1)'), ('=MID(A2,FIND(":",A2),50)', "The answer starts with the colon.", '=MID(A2,FIND(":",A2)+1,50)')],
            [task("Challenge", "Song and singer", "<p>Each line has a song, a slash and a singer. Show the song in <strong>B2:B4</strong> and the singer in <strong>C2:C4</strong>.</p>",
                  sh(["Track", "Song", "Singer"], [["Blue Boat/Nia"], ["Rain/Tomas"], ["Long Road/Suki"]], col("B", 2, 4) + col("C", 2, 4), widths={"A": 124, "B": 100}), down("B", '=LEFT(A{r},FIND("/",A{r})-1)', 2, 4) + down("C", '=MID(A{r},FIND("/",A{r})+1,50)', 2, 4),
                  "<p>Split at the slash, not at the space. Some songs have a space in the name.</p>", {"B2": "Blue Boat", "C2": "Nia", "B4": "Long Road", "C4": "Suki"})], (9, 10, 11)),
    concept("join-text-with-and", "Join text with &",
            "<p>The &amp; sign joins cells and your own words into one piece of text.</p>",
            ["Concatenate", "Text in quotes"],
            ["Write down the answer you want, such as Silva, Ana.", "Mark which parts come from cells and which parts you type.", "Put quotes round the parts you type, with the spaces inside.", "Put &amp; between all the parts."],
            JOIN_BOX,
            ("Bus signs", "<p>The sign joins the words with a number and a place.</p>", ex(["Bus", "To", "Sign"], [["7", "Harbour"], ["21", "Airport"]], down("C", '="Bus "&A{r}&" to "&B{r}', 2, 3), {"C2": "Bus 7 to Harbour", "C3": "Bus 21 to Airport"}, widths={"C": 150}),
             ["\u201cBus \u201d has a space at the end, and \u201c to \u201d has one on each side.", "A2 and B2 have no quotes."]),
            [('="A2"&" "&"B2"', "The quotes make Excel use the letters A2, not the cell.", '=A2&" "&B2'), ("=A2+B2", "The + sign adds numbers. With words it gives #VALUE!.", "=A2&B2")],
            [task("Medium", "Surname first", "<p>In <strong>C2:C4</strong>, show each name with the surname first, such as <strong>Okoro, Ada</strong>.</p>",
                  sh(["First name", "Surname", "List name"], [["Ada", "Okoro"], ["Ben", "Hill"], ["Mei", "Lin"]], col("C", 2, 4), widths={"A": 100, "C": 124}), down("C", '=B{r}&", "&A{r}', 2, 4), "<p>=B2&amp;\", \"&amp;A2 joins the surname, a comma with a space, and the first name.</p>", {"C2": "Okoro, Ada", "C4": "Lin, Mei"})], (12, 13, 14)),
    concept("len-and-trim", "LEN and TRIM (extra)",
            "<p>These two are not named in the syllabus, but they solve a common problem: spaces that you cannot see.</p>",
            ["LEN", "TRIM", "Extra space"],
            ["If two cells look the same but do not match, use LEN on both.", "If one is longer, it probably has an extra space.", "Use TRIM in a new column to clean the text.", "Use the clean column in your lookups and formulas."],
            TRIM_BOX,
            ("Clean the team names", "<p>Column B counts the characters. Column C is clean.</p>", ex(["Team", "Characters", "Clean"], [["Reds "], ["  Sky  Blues"]], down("B", "=LEN(A{r})", 2, 3) + down("C", "=TRIM(A{r})", 2, 3), {"B2": "5", "C2": "Reds", "B3": "12", "C3": "Sky Blues"}, widths={"A": 108, "B": 92, "C": 100}),
             ["Reds has 4 letters, so 5 means there is one extra space.", "TRIM keeps one space between Sky and Blues."]),
            [("TRIM to join two words", "TRIM always leaves one space between words.", "Use & to join text"), ("Using LEN on a price to see how big it is", "LEN counts characters, not the size of the number.", "Compare the numbers with >")],
            [task("Medium", "Count the clean text", "<p>In <strong>B2:B4</strong>, use <strong>one</strong> formula to count the characters <strong>after</strong> the extra spaces are removed.</p>",
                  sh(["Typed", "Characters"], [["  Kite"], ["Red  ball "], ["Toy   car"]], col("B", 2, 4), widths={"A": 108, "B": 92}), down("B", "=LEN(TRIM(A{r}))", 2, 4), "<p>TRIM works first because it is inside. Then LEN counts 4, 8 and 7.</p>", {"B2": "4", "B3": "8", "B4": "7"})], (15, 16, 17)),
    concept("pull-a-number-out-of-text", "Pull a number out of text",
            "<p>A text function always gives text. Before you can add the digits up, you must turn them into a number.</p>",
            ["Text number", "VALUE"],
            ["Take out the digits with LEFT, RIGHT or MID.", "Leave out units such as kg, and any letters.", "Put VALUE( ) round the formula.", "Check that the answer moves to the right side of the cell.", "Now use SUM, AVERAGE or any other calculation."],
            VALUE_BOX,
            ("Runs in minutes", "<p>The digits come before the space.</p>",
             ex(["Run", "Minutes"], [["28 min"], ["9 min"]], down("B", '=VALUE(LEFT(A{r},FIND(" ",A{r})-1))', 2, 3) + ["B4: =SUM(B2:B3)"], {"B2": "28", "B4": "37"}, {"A4": "Total"}), ["FIND gives 3 for 28 min, so LEFT takes 2 characters.", "VALUE turns 28 into a number, so the total works."]),
            [("=VALUE(A2) with 28 min", "VALUE cannot read the letters, so it shows #VALUE!.", '=VALUE(LEFT(A2,FIND(" ",A2)-1))'), ("=SUM(RIGHT(A2:A4,3))", "SUM still gets text, not numbers.", "Use VALUE in each row, then SUM the column")],
            [task("Challenge", "Plant heights", "<p>Each code ends with the height in centimetres, such as <strong>ROSE-045</strong>. Show the heights as numbers in <strong>B2:B4</strong>, and the average in <strong>B5</strong>.</p>",
                  sh(["Plant", "Height"], [["ROSE-045"], ["FERN-120"], ["LILY-075"]], col("B", 2, 5), {"A5": "Average"}, **W), down("B", "=VALUE(RIGHT(A{r},3))", 2, 4) + ["B5: =AVERAGE(B2:B4)"], "<p>The heights are 45, 120 and 75, and the average is 80. Without VALUE, AVERAGE shows #DIV/0! because there are no numbers.</p>",
                  {"B2": "45", "B5": "80"})], (18, 19, 20)),
]


def main():
    data = {"title": "Section 2 Notes: Working with Text",
            "summary": "Notes for Excel Advanced Section 2: LEFT, RIGHT, MID, FIND, joining text with &, LEN, TRIM and VALUE, with worked examples and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-2.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
