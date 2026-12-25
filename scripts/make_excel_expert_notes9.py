"""Builds content/excel-expert/notes-9.json (Excel Expert, Section 9 notes). Run: python3 scripts/make_excel_expert_notes9.py  (after make_excel_expert_section9.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section9.py, and the lesson pictures. Its data (Blue Heron Boat Hire, made up) is different from the lessons'.
Most examples and tasks are code to read or correct ("vba" in place of a sheet). scripts/test_excel_vba_run.py runs all of the finished code in LibreOffice (run_checks below)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import sheet  # noqa: E402
from make_excel_expert_section9 import (XC, T, REM, SAVE_BOX, REC_BOX, REL_BOX, VBE_BOX, STEP_BOX, INSERT_BOX, COPY_BOX, recorded, interior, marker)  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-9.json").read_text(encoding="utf-8"))["lessons"]}
code = lambda *lines: {"vba": list(lines)}


def task(level, title, text, starter, solution, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words], "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel, "example": {"title": example[0], "intro": example[1], **example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


# ---------- Data: Blue Heron Boat Hire ----------
HIRES = [("Anna", 55), ("Ben", 70), ("Carla", 60), ("Dev", 95), ("Elsa", 40)]   # name, minutes
OVER = sum(m > 60 for _, m in HIRES)
assert OVER == 2 and HIRES[2][1] == 60
FILES = [("Hires.xlsx", "No"), ("Hires.xlsm", "Yes"), ("Prices.xlsx", "No")]


def files(answers):
    return {"cells": {"A1": "File", "B1": "Keeps macros?"} | {f"A{r}": f for r, (f, _) in enumerate(FILES, 2)} | ({f"B{r}": a for r, (_, a) in enumerate(FILES, 2)} if answers else {}), "cols": 2, "rows": 4, "widths": {"A": 104, "B": 156}, "bold": ["A1", "B1"]}


def grid(cells, cols=3, rows=7, **kw):
    return sheet(cells, cols, rows, widths={"A": 92, "B": 92, "C": 92}, **kw)


TIDY = recorded("TidyHires", ['Range("A1:C1").Select', "Selection.Font.Bold = True", *interior("5296274"), 'Columns("A:C").EntireColumn.AutoFit', 'Range("A1").Select'], "Ctrl+Shift+H")
STAMP = recorded("AddStamp", ['ActiveCell.FormulaR1C1 = "Closed by"', 'ActiveCell.Offset(0, 1).Range("A1").Select', 'ActiveCell.FormulaR1C1 = "Nora"'])
READ = ["Sub NewDay()", "    ' Empty the list for a new day", '    Range("A2:B6").ClearContents', '    Range("D1").Value = "Tuesday"', '    Range("D1").Font.Italic = True', "End Sub"]
LINE1, LINE2 = ['Range("D1").Select', "Selection.Font.Bold = True"], ['Range("D1").Font.Bold = True']
GREET = ["Sub Finish()", '    Range("E1").Value = "Checked"', '    Range("E1").Interior.Color = RGB(255, 192, 0)', '    MsgBox "The list is ready"', "End Sub"]
WHITE = [GREET[0], GREET[1], '    Range("E1").Interior.Color = RGB(0, 112, 192)', '    Range("E1").Font.Color = RGB(255, 255, 255)', *GREET[3:]]
LATE = marker("MarkOverTime", "overCount", 2, "> 60", 3, "Pay more", "OK", "boats came back late")
ROUND = ["Sub ColourLong()", "    Dim i As Long", "    Dim lastRow As Long", "    lastRow = Cells(Rows.Count, 1).End(xlUp).Row", "    For i = 2 To lastRow", "        If Cells(i, 2).Value > 90 Then", "            Cells(i, 1).Interior.Color = RGB(255, 192, 0)", "        End If", "    Next i", "End Sub"]
STAR = [x.replace("ColourLong", "StarLong").replace("Cells(i, 1).Interior.Color = RGB(255, 192, 0)", 'Cells(i, 3).Value = "Long trip"') for x in ROUND]

CONCEPTS = [
    concept("what-a-macro-is", "What a Macro Is, and Staying Safe", "<p>A macro does the same steps for you again and again. It can also do harm, so Excel asks you before it runs a macro from a file.</p>", ["Macro", "VBA", "Macro-enabled workbook", "Enable Content", "Blocked macros"],
            ["Find a job that you do often, with the same steps every time.", "Save the workbook as an Excel Macro-Enabled Workbook (.xlsm).", "When a file shows SECURITY WARNING, ask: who made it, and why does it need macros?", "Press Enable Content only when you know both answers.", "When a file shows SECURITY RISK, leave its macros blocked and check with the sender."], SAVE_BOX,
            ("Blue Heron Boat Hire", "<p>Blue Heron Boat Hire has three files. Which of them can keep macros?</p>", {"sheet": files(True)}, ["Only the file that ends in .xlsm can keep macros.", "You can still send the .xlsx files to people who do not need the macros."]),
            [("You enable the macros in a file to read a bill.", "Nobody needs macros to read a bill. It is a common trick.", "Leave them blocked and check with the sender"), ("Hires.xlsx with macros in it", "The macros are lost when you save and close the file.", "Hires.xlsm")],
            [task("Easy", "Three files", "<p>Type <strong>Yes</strong> or <strong>No</strong> for each file in column B.</p>", {"cells": files(False)["cells"]} | {k: v for k, v in files(False).items() if k != "cells"}, files(True), "<p>Look at the last letter: m is for macro.</p>")], (1, 2, 3, 4)),
    concept("record-a-macro", "Record a Macro", "<p>The recorder writes the code while you do the steps. You do not need to know VBA.</p>", ["Developer tab", "Macro recorder", "Macro name", "Shortcut key", "Store macro in"],
            ["Show the Developer tab: File > Options > Customize Ribbon.", "Practise the steps one time.", "Click Record Macro. Type a name and a shortcut, and choose This Workbook.", "Do the steps slowly.", "Click Stop Recording.", "Save the file, and run the macro on another sheet."], REC_BOX,
            ("Tidy the list of hires", "<p>This macro was recorded in Hires.xlsm. It makes the headings bold and green, and it fits the column widths.</p>", code(*TIDY), ["The lines with ' are comments. Excel adds them for you.", "The shortcut is Ctrl+Shift+H.", "5296274 is the light green from Standard Colors."]),
            [("Boat Hire 1", "A macro name cannot have spaces.", "BoatHire1 or Boat_Hire_1"), ("You click another sheet while you record.", "The macro goes to that sheet every time.", "Open the right sheet before you record")],
            [task("Easy", "Good names", "<p>Column A has three names that Excel does not accept. Type a good name for each one in column B.</p>", grid({"A1": "Wrong", "B1": "Right", "A2": "Boat List", "A3": "7Days", "A4": "Late-Boats"}, 2, 4, bold=["A1", "B1"]), grid({"A1": "Wrong", "B1": "Right", "A2": "Boat List", "A3": "7Days", "A4": "Late-Boats", "B2": "BoatList", "B3": "Days7", "B4": "Late_Boats"}, 2, 4, bold=["A1", "B1"]), "<p>Your names can be different. Use letters, numbers and _, and start with a letter.</p>")], (5, 6, 7, 8)),
    concept("absolute-or-relative-recording", "Absolute or Relative Recording", "<p>Does the macro always go to the same cells, or does it start from where you are? You choose before you record.</p>", ["Active cell", "Absolute recording", "Relative recording"],
            ["Is the place always the same? Turn Use Relative References off.", "Does the place change? Turn Use Relative References on, and select the starting cell first.", "Record the macro.", "Before you run a relative macro, select the starting cell again."], REL_BOX,
            ("Closed by Nora", "<p>Nora signs beside the last hire of the day. This macro was recorded with Use Relative References on.</p>", code(*STAMP), ["Offset(0, 1) means 0 rows down and 1 column to the right.", "If you run it from A9, \"Closed by\" is in A9 and \"Nora\" is in B9."]),
            [("Range(\"A9\").Select in a macro for lists of any length", "It goes to A9 even if the list ends in row 20.", "Record it with Use Relative References on"), ("You run a relative macro from A1.", "It writes over your heading.", "Select the starting cell first")],
            [task("Medium", "Follow the stamp", "<p>You select <strong>A5</strong> and run AddStamp. Do what the macro does: type the two texts in the right cells.</p>", grid({"A1": "Name", "B1": "Minutes", "A2": "Anna", "B2": "55", "A3": "Ben", "B3": "70"}, bold=["A1", "B1"]), grid({"A1": "Name", "B1": "Minutes", "A2": "Anna", "B2": "55", "A3": "Ben", "B3": "70", "A5": "Closed by", "B5": "Nora"}, bold=["A1", "B1"]), "<p>The macro writes in A5. Then it moves one column to the right, to B5.</p>")], (9, 10, 11, 12)),
    concept("read-the-code", "Read the Code", "<p>You can read a macro like a list of instructions, from top to bottom.</p>", ["Visual Basic Editor", "Module", "Sub and End Sub", "Object", "Property", "Method", "Comment"],
            ["Press Alt + F11 and double-click a module.", "Find the Sub line: it has the name of the macro.", "Read each line from the left: first the object, then what happens to it.", "Look for =. If you see it, a property gets a new value. If not, it is often a method."], VBE_BOX,
            ("A new day", "<p>What does this macro do?</p>", code(*READ), ["It empties A2:B6. ClearContents is a method: an action.", "It writes Tuesday in D1. Value is a property.", "It makes D1 italic."]),
            [("Range(\"D1\").Font.Bold", "This line does not say what to change.", 'Range("D1").Font.Bold = True'), ("Range(D1).Select", "The cell name is text, so it needs quotes.", 'Range("D1").Select')],
            [task("Easy", "One line is enough", "<p>These two lines were recorded. Write one line that does the same.</p>", code(*LINE1), code(*LINE2), "<p>Take away Select and Selection. The object goes first.</p>"),
             task("Medium", "Do what the code says", "<p>Read the macro NewDay above. Do its steps on this sheet.</p>", grid({"A1": "Name", "B1": "Minutes", "D1": "Monday"} | {f"A{r}": n for r, (n, _) in enumerate(HIRES, 2)} | {f"B{r}": str(m) for r, (_, m) in enumerate(HIRES, 2)}, 4, 6, bold=["A1", "B1"], ribbon=True), grid({"A1": "Name", "B1": "Minutes", "D1": "Tuesday"}, 4, 6, bold=["A1", "B1"], ribbon=True, fmt={"D1": {"i": True}}), "<p>The names and the minutes are gone. D1 says Tuesday, in italic.</p>")], (13, 14, 15)),
    concept("edit-the-code", "Edit the Code", "<p>A small change in the code is faster than a new recording.</p>", ["String", "RGB", "MsgBox", "Step Into"],
            ["Copy the code that works to a safe place.", "Change one thing: a text, a colour or a cell.", "Save the file and run the macro.", "Does it stop? Click Debug and look at the yellow line.", "Correct the line, and choose Run > Reset."], STEP_BOX,
            ("A message at the end", "<p>This macro writes Checked in E1, gives the cell an orange fill and shows a message.</p>", code(*GREET), ["Text is always in double quotes.", "RGB(255, 192, 0) is orange: a lot of red, some green and no blue.", "The macro waits until you click OK in the message."]),
            [("MsgBox Finished", "Without quotes, Excel looks for a variable with this name.", 'MsgBox "Finished"'), ("RGB(300, 0, 0)", "255 is the biggest number.", "RGB(255, 0, 0)")],
            [task("Medium", "Blue and white", "<p>Change the macro: E1 must have the fill <strong>RGB(0, 112, 192)</strong> and <strong>white</strong> text.</p>", code(*GREET), code(*WHITE), "<p>Change the numbers in the Interior line, and add one line with Font.Color.</p>"),
             task("Medium", "What is wrong here?", "<p>The macro stops at once. Find the two mistakes.</p>", code("Sub Finish()", '    Range("E1").Value = "Checked', '    MsgBox The list is ready', "End Sub"), code("Sub Finish()", '    Range("E1").Value = "Checked"', '    MsgBox "The list is ready"', "End Sub"), "<p>One quote is missing after Checked, and the text of the message has no quotes.</p>")], (16, 17, 18, 19)),
    concept("decisions-and-loops", "Decisions and Loops", "<p>A loop goes down the list. In every row, the macro decides what to do.</p>", ["Variable", "If ... Then ... Else", "For ... Next", "Cells(row, column)", "Last row"],
            ["Find the last row of the list.", "Set the counter to 0.", "Start the loop at row 2.", "Write the decision between For and Next.", "Close the If block with End If, and the loop with Next.", "Show the result with MsgBox."], INSERT_BOX,
            ("Who comes back late?", f"<p>A boat is hired for 60 minutes. The five times are {', '.join(str(m) for _, m in HIRES[:-1])} and {HIRES[-1][1]}. The macro marks everybody who needs more than 60 minutes.</p>", code(*LATE), [f"70 and 95 are more than 60, so the message says \"{OVER} boats came back late\".", "60 is not more than 60, so Carla is OK.", "The macro still works when the list has 200 rows."]),
            [("For i = 1 To lastRow", "Row 1 has the headings, not a time.", "For i = 2 To lastRow"), ("Next i before End If", "The If block starts inside the loop, so it must end inside the loop.", "End If, and then Next i")],
            [task("Medium", "Write, do not colour", "<p>This macro gives long trips an orange fill. Change it: it must write <strong>Long trip</strong> in <strong>column C</strong> of the same row. Give it the name <strong>StarLong</strong>.</p>", code(*ROUND), code(*STAR), "<p>Column C is column 3, so the cell is Cells(i, 3). Text needs double quotes.</p>")], (20, 21, 22, 23)),
    concept("copy-a-macro-to-another-workbook", "Copy a Macro to Another Workbook", "<p>A good macro is useful in more than one file. Copy its module.</p>", ["Project Explorer", "Copy a module", "Personal Macro Workbook"],
            ["Open both workbooks.", "Press Alt + F11, then Ctrl + R.", "Drag the module onto the name of the other workbook.", "Save the other workbook as .xlsm.", "Close the first workbook and test the copy."], COPY_BOX,
            ("Where do I keep the macro?", "<p>Nora has three macros. She thinks about who uses them.</p>", {"sheet": {"cells": {"A1": "Who uses it?", "B1": "Where?", "A2": "Only Nora, in every file", "B2": "Personal Macro Workbook", "A3": "The team, in one file", "B3": "In that file, as .xlsm", "A4": "Two shops, two files", "B4": "Copy the module"}, "cols": 2, "rows": 4, "widths": {"A": 124, "B": 140}, "bold": ["A1", "B1"], "fmt": {f"{c}{r}": {"wr": True} for c in "AB" for r in (2, 3, 4)}}},
             ["Your Personal Macro Workbook is only on your computer.", "Copies of a module are separate. Change each copy."]),
            [("You save the second workbook as .xlsx.", "The copied macros are lost.", "Save it as .xlsm"), ("You change the macro in one file and expect a change in the other.", "The two copies are not linked.", "Change both, or copy the module again")],
            [task("Easy", "Put the steps in order", "<p>Type the numbers 1 to 4 in column B.</p>", {"cells": {"A1": "Step", "B1": "Order", "A2": "Drag the module", "A3": "Test the copy", "A4": "Open both files", "A5": "Save as .xlsm"}, "cols": 2, "rows": 5, "widths": {"A": 140, "B": 64}, "bold": ["A1", "B1"]}, {"cells": {"A1": "Step", "B1": "Order", "A2": "Drag the module", "B2": "2", "A3": "Test the copy", "B3": "4", "A4": "Open both files", "B4": "1", "A5": "Save as .xlsm", "B5": "3"}, "cols": 2, "rows": 5, "widths": {"A": 140, "B": 64}, "bold": ["A1", "B1"]}, "<p>Save before you test: a macro cannot be undone.</p>")], (24, 25, 26)),
]


def run_checks(Book, ok):
    """Called by scripts/test_excel_vba_run.py: runs the finished code of the notes on a list like the one in the text."""
    b = Book("RiverShop.xlsx")
    data = ["Sub Fill()", 'Range("A2:C40").ClearContents'] + [f'Range("A{r}").Value = "{n}"\nRange("B{r}").Value = {m}' for r, (n, m) in enumerate(HIRES, 2)] + ["End Sub"]
    b.run("Stock", data)
    ok("notes: over time", b.run("Stock", LATE), f"{OVER} boats came back late")
    ok("notes: over time in column C", [b.text("Stock", f"C{r}") for r in range(2, 7)], ["OK", "Pay more", "OK", "Pay more", "OK"])
    b.run("Stock", ROUND)
    ok("notes: orange for more than 90", [b.cell("Stock", f"A{r}").CellBackColor == 0xFFC000 for r in range(2, 7)], [False, False, False, True, False])
    b.run("Stock", STAR)
    ok("notes: Long trip", b.text("Stock", "C5"), "Long trip")
    b.run("Stock", TIDY)
    ok("notes: light green headings", (b.cell("Stock", "C1").CellBackColor, b.cell("Stock", "C1").CharWeight), (0x92D050, 150.0))
    b.run("Stock", STAMP, "A9")
    ok("notes: the stamp from A9", (b.text("Stock", "A9"), b.text("Stock", "B9")), ("Closed by", "Nora"))
    ok("notes: the message", b.run("Stock", WHITE), "The list is ready")
    ok("notes: blue and white", (b.cell("Stock", "E1").CellBackColor, b.cell("Stock", "E1").CharColor, b.text("Stock", "E1")), (0x0070C0, 0xFFFFFF, "Checked"))
    b.run("Stock", READ)
    ok("notes: a new day", (b.text("Stock", "A2"), b.text("Stock", "B6"), b.text("Stock", "D1"), b.cell("Stock", "D1").CharPosture.value), ("", "", "Tuesday", "ITALIC"))


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:27]), "every approved card and Remember sentence is used once (27 and 28 are in the project)"
    out = {"title": "Section 9 Notes: Macros and VBA", "summary": "Notes for Excel Expert Section 9: safe macros, recording, absolute and relative references, reading and changing VBA code, loops and copying a macro.", "concepts": CONCEPTS}
    (XC / "notes-9.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-9.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
