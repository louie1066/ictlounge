"""Builds content/excel-expert/section-9.json (Excel Expert, Section 9 Macros and VBA). Run: python3 scripts/make_excel_expert_section9.py
Diagrams: section_9() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert, the code box with: node scripts/test_excel_vba.js,
and the macros themselves in LibreOffice (which can run VBA) with: python3 scripts/test_excel_vba_run.py. Engine: js/excel-vba.js.

All data is original (Copper Kettle Tea Shop in lessons 1 to 7, Red Kite Couriers in the project, both made up). The key word cards (T) and Remember sentences (REM) are as Mark approved them on
24 Dec 2026 (claude/excel-expert-section9-proposal.md): do not reword them. The numbers in the text are worked out here with Python.
Checked on 24 Dec 2026 on Microsoft pages: the Record Macro box, macro names, "macros cannot be undone", Personal.xlsb, .xlsx keeps no macros, Enable Content, the SECURITY RISK bar and Mark of the Web,
Use Relative References, Project Explorer (Ctrl + R) and dragging a module. The recorded code (RECORDED) is what the recorder normally writes: compare it with real Excel before you change it."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_advanced_section1 import balance, sheet  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Macro": ("A saved set of steps that Excel can repeat for you.", "Format a report with one key press"),
    "VBA": ("The language that Excel macros are written in.", "Visual Basic for Applications"),
    "Macro-enabled workbook": ("A file type that can keep macros.", "Deliveries.xlsm"),
    "Enable Content": ("The button that lets the macros in a file run.", "On the SECURITY WARNING bar"),
    "Blocked macros": ("Macros that Excel will not run because the file came from the internet.", "The SECURITY RISK bar"),
    "Developer tab": ("The tab with the macro tools. It is hidden at first.", "File > Options > Customize Ribbon > Developer"),
    "Macro recorder": ("Writes your steps as code while you work.", "Record Macro, then Stop Recording"),
    "Macro name": ("Starts with a letter and has no spaces.", "FormatReport"),
    "Shortcut key": ("Keys that run the macro.", "Ctrl+Shift+Q"),
    "Store macro in": ("Where Excel keeps the macro.", "This Workbook"),
    "Active cell": ("The cell that is selected now.", "B15"),
    "Absolute recording": ("Saves the exact cells that you use.", "Always goes to B15"),
    "Relative recording": ("Saves how far you move from the active cell.", "One cell down"),
    "Visual Basic Editor": ("The window where you read and change code.", "Alt+F11"),
    "Module": ("A page that holds macros.", "Module1"),
    "Sub and End Sub": ("The first and last lines of a macro.", "Sub FormatReport() ... End Sub"),
    "Object": ("A thing in Excel that code can use.", 'Range("A1")'),
    "Property": ("Something about an object that you can change.", "Font.Bold = True"),
    "Method": ("An action that an object can do.", 'Columns("A:F").AutoFit'),
    "Comment": ("A note for people. Excel does not run it.", "' Make the headings bold"),
    "String": ("Text inside code, in double quotes.", '"Checked by"'),
    "RGB": ("A colour made from red, green and blue, each from 0 to 255.", "RGB(0, 112, 192)"),
    "MsgBox": ("Shows a message on the screen.", 'MsgBox "Finished"'),
    "Step Into": ("Runs the code one line at a time.", "F8"),
    "Variable": ("A name that holds a value.", "lateCount = 0"),
    "If ... Then ... Else": ("Chooses what to do.", "If minutes > 45 Then"),
    "For ... Next": ("Repeats lines a set number of times.", "For i = 2 To 13"),
    "Cells(row, column)": ("One cell, using numbers.", "Cells(2, 5) is E2"),
    "Last row": ("The row where the list ends.", "Cells(Rows.Count, 1).End(xlUp).Row"),
    "Project Explorer": ("The list of open workbooks and their modules.", "Ctrl+R"),
    "Copy a module": ("Drag it from one workbook to the other.", "Module1 to Wednesday.xlsm"),
    "Personal Macro Workbook": ("A hidden file for macros that you want in every workbook.", "PERSONAL.XLSB"),
}
REM = [None,
       "A normal .xlsx file cannot keep macros. Save the file as .xlsm.",
       "Press Enable Content only when you know who made the file and why it needs macros.",
       "If Excel blocks the macros in a file, leave them blocked until you have checked with the sender.",
       "You do not need macros just to read a file.",
       "Practise the steps once before you record. The recorder saves your mistakes too.",
       "Do not use a shortcut that you need, such as Ctrl+C. Your macro replaces it while the file is open.",
       "Save the file before you run a macro. Ctrl+Z cannot undo a macro.",
       "Press Stop Recording when you finish. If you forget, Excel keeps recording.",
       "Use absolute recording when the cells are always in the same place, such as headings.",
       "Use relative recording when the place changes, such as the end of a list.",
       "Check the Use Relative References button before you record. It stays on until you click it again.",
       "Select the starting cell before you run a relative macro.",
       "Excel runs the code from top to bottom, one line at a time.",
       "The dot joins an object to its property or method: Range(\"A1\").Font.Bold.",
       "The recorder often writes more lines than you need.",
       "Keep a copy of the code that works before you change it.",
       "Change one thing, then run the macro again.",
       "Text needs double quotes. Numbers do not.",
       "If the macro stops with an error, press Debug. The yellow line shows where it stopped.",
       "Every For needs a Next. Every If block needs an End If.",
       "Start the loop at row 2, because row 1 has the headings.",
       "Let the code find the last row, so the macro works on a list of any length.",
       "> 45 does not include 45. Test the number on the edge.",
       "Open both workbooks before you copy a module.",
       "Copying a module copies every macro in it.",
       "Save the second workbook as .xlsm too, or the copied macros are lost.",
       "Test a new macro on a copy of the file.",
       "Check the macro's answer by hand on a short list first."]


def term(word):
    say, eg = T[word]
    return {"word": word, "say": say, "eg": eg}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


# ---------- Data ----------
SHOP_HEAD = ["Item", "Sold", "Price", "Takings"]
SATURDAY = [("Tea pot", 24, 3.5), ("Scones", 31, 2.8), ("Soup", 12, 4.6), ("Toast", 18, 2.2), ("Juice", 15, 2.5), ("Cake", 27, 3.4)]
SUNDAY = [("Tea pot", 29, 3.5), ("Scones", 36, 2.8), ("Soup", 15, 4.6), ("Toast", 21, 2.2), ("Juice", 19, 2.5), ("Cake", 33, 3.4), ("Pie", 14, 4.2), ("Coffee", 26, 2.9)]
STOCK_HEAD = ["Item", "Stock", "Note"]
STOCK = [("Tea bags", 42), ("Scones", 8), ("Soup", 12), ("Bread", 6), ("Juice", 10), ("Cake", 4), ("Milk", 15), ("Coffee", 9), ("Butter", 10), ("Jam", 23)]
RIVER = [("Tea bags", 18), ("Scones", 5), ("Soup", 9), ("Bread", 14), ("Juice", 3), ("Cake", 7), ("Milk", 12), ("Coffee", 11)]
JOB_HEAD = ["Job", "Area", "Parcels", "Fee", "Minutes", "Status"]
DAYS = {
    "Monday": [("Hill End", 2, 6.5, 32), ("Old Town", 1, 4, 21), ("Riverside", 4, 8.5, 47), ("Station", 2, 5, 45), ("Old Town", 1, 4.5, 28), ("Hill End", 3, 7, 52), ("Riverside", 5, 9, 41), ("Station", 2, 5.5, 36), ("Old Town", 1, 4, 19), ("Riverside", 3, 8, 58), ("Hill End", 1, 6, 44), ("Station", 2, 5, 30)],
    "Tuesday": [("Station", 1, 5, 27), ("Riverside", 4, 8.5, 49), ("Old Town", 2, 4.5, 24), ("Hill End", 3, 7, 43), ("Riverside", 6, 9.5, 61), ("Station", 2, 5.5, 38), ("Old Town", 1, 4, 22), ("Hill End", 2, 6.5, 46), ("Station", 1, 5, 45), ("Riverside", 3, 8, 53), ("Old Town", 1, 4, 18), ("Hill End", 1, 6, 35), ("Riverside", 5, 9, 50), ("Station", 2, 5.5, 42), ("Old Town", 2, 4.5, 40)],
    "Wednesday": [("Old Town", 1, 4, 20), ("Hill End", 2, 6.5, 48), ("Riverside", 4, 8.5, 45), ("Station", 1, 5, 33), ("Riverside", 5, 9, 56), ("Old Town", 2, 4.5, 26), ("Hill End", 3, 7, 41), ("Station", 2, 5.5, 39), ("Riverside", 3, 8, 64), ("Old Town", 1, 4, 23)],
}
late = lambda day, limit: sum(j[3] > limit for j in DAYS[day])
low = lambda rows, limit: sum(n < limit for _, n in rows)
assert [late(d, 45) for d in DAYS] == [3, 5, 3] and [late(d, 40) for d in DAYS] == [6, 8, 5], "as in the approved project"
assert (low(STOCK, 10), low(STOCK, 12), low(RIVER, 12), low(RIVER, 10)) == (4, 6, 5, 4)
assert len(SATURDAY) + 1 == 7 and SUNDAY[7][0] == "Coffee", "A9 is free on Saturday and holds Coffee on Sunday"

# ---------- Macros ----------


def recorded(name, body, keys=""):
    """A macro as the recorder writes it, with its comment lines."""
    return [f"Sub {name}()", "'", f"' {name} Macro", "'", *([f"' Keyboard Shortcut: {keys}", "'"] if keys else []), *["    " + b if b else "" for b in body], "End Sub"]


def interior(colour):
    return ["With Selection.Interior", "    .Pattern = xlSolid", "    .PatternColorIndex = xlAutomatic", f"    .Color = {colour}", "    .TintAndShade = 0", "    .PatternTintAndShade = 0", "End With"]


TIDY = recorded("TidyHeadings", ['Range("A1:D1").Select', "Selection.Font.Bold = True", *interior("65535"), 'Columns("A:D").Select', 'Columns("A:D").EntireColumn.AutoFit', 'Range("A1").Select'], "Ctrl+Shift+Q")
NOTE_FIXED = recorded("NoteFixed", ['Range("A9").Select', 'ActiveCell.FormulaR1C1 = "Counted by"', 'Range("A10").Select'])
NOTE_HERE = recorded("NoteHere", ['ActiveCell.FormulaR1C1 = "Counted by"', 'ActiveCell.Offset(1, 0).Range("A1").Select', 'ActiveCell.FormulaR1C1 = "Sam"', 'ActiveCell.Offset(1, 0).Range("A1").Select'])
SHORT = ["Sub TidyHeadings()", "    ' Make the headings stand out", '    Range("A1:D1").Font.Bold = True', '    Range("A1:D1").Interior.Color = 65535', '    Columns("A:D").AutoFit', "End Sub"]
READY = ["Sub GetReady()", "    ' Prepare the list", '    Range("A1:C1").Font.Bold = True', '    Range("A6").Value = "Total"', '    Range("C6").Value = 120', "End Sub"]
BLUE = [*SHORT[:3], '    Range("A1:D1").Interior.Color = RGB(0, 112, 192)', '    Range("A1:D1").Font.Color = RGB(255, 255, 255)', SHORT[4], "End Sub"]
BLUE_MSG = [*BLUE[:-1], '    MsgBox "The headings are ready"', "End Sub"]
SIGN = ["Sub NoteHere()", '    ActiveCell.Value = "Counted by"', "    ActiveCell.Offset(1, 0).Select", '    ActiveCell.Value = "Sam"', "End Sub"]


def marker(name, count, col, test, out, yes, no, message):
    """MarkLowStock and MarkLateJobs: a loop with a decision."""
    return [f"Sub {name}()", "    Dim i As Long", "    Dim lastRow As Long", f"    Dim {count} As Long", "", "    lastRow = Cells(Rows.Count, 1).End(xlUp).Row", f"    {count} = 0", "",
            "    For i = 2 To lastRow", f"        If Cells(i, {col}).Value {test} Then", f'            Cells(i, {out}).Value = "{yes}"', f"            {count} = {count} + 1", "        Else", f'            Cells(i, {out}).Value = "{no}"', "        End If", "    Next i", "",
            f'    MsgBox {count} & " {message}"', "End Sub"]


def low_stock(limit=10):
    return marker("MarkLowStock", "lowCount", 2, f"< {limit}", 3, "Order", "OK", "to order")


def late_jobs(limit=45):
    return marker("MarkLateJobs", "lateCount", 5, f"> {limit}", 6, "Late", "On time", "late jobs")


FORMAT = recorded("FormatReport", ['Range("A1:F1").Select', "Selection.Font.Bold = True", *interior("65535"), 'Columns("D:D").Select', 'Selection.NumberFormat = "0.00"', 'Columns("A:F").Select', 'Columns("A:F").EntireColumn.AutoFit', 'Range("A1").Select'], "Ctrl+Shift+Q")
SIGN_OFF = recorded("AddSignOff", ['ActiveCell.FormulaR1C1 = "Checked by"', 'ActiveCell.Offset(1, 0).Range("A1").Select', 'ActiveCell.FormulaR1C1 = "Depot manager"', 'ActiveCell.Offset(1, 0).Range("A1").Select'])
swap = lambda code, *pairs: [__import__("functools").reduce(lambda t, p: t.replace(*p), pairs, x) for x in code]
EDITED = swap(FORMAT, ("65535", "RGB(169, 208, 142)")) + [""] + swap(SIGN_OFF, ("Depot manager", "Night manager"))
assert "Night manager" in "".join(EDITED) and "RGB(169" in "".join(EDITED)


# ---------- Checks ----------
def whole(name, label=None):
    return {"type": "vba_whole", "name": name, "label": label or f"The macro {name} is complete, from Sub to End Sub", "fail": "The code is not complete."}


def has(label, fail, *res, **kw):
    return {"type": "vba_has", "label": label, "fail": fail, **({"re": res[0]} if len(res) == 1 else {"any": list(res)}), **{("in" if k == "in_" else k): v for k, v in kw.items()}}


def lacks(label, fail, re_, **kw):
    return {"type": "vba_lacks", "label": label, "fail": fail, "re": re_, **{("in" if k == "in_" else k): v for k, v in kw.items()}}


def head_checks(name, box):
    return [has(f"It makes {box} bold", f"There is no line that makes the headings bold. Select {box} while you record, and press Ctrl + B.", r"\.Bold = True", in_=name),
            has(f"It uses the cells {box}", f"The code does not use {box}. Did you select those cells while you recorded?", r"Range\(\"" + box + r"\"\)", in_=name),
            has("It gives the headings a fill colour", "There is no fill colour in the code. Choose one with Home > Fill Color while you record.", r"\.(Color|ThemeColor) = ", in_=name),
            has("It fits the column widths", "There is no AutoFit in the code. Double-click the line between two column letters while you record.", r"\.AutoFit", in_=name)]


RECORD_AGAIN = "Record it again with the same name. Excel asks if you want to replace the old macro: click Yes."


def typed(rows, wide=176):
    """A small sheet for results from Excel. rows: (question, cell answer)."""
    n = len(rows) + 1
    cells = {"A1": "What I saw in Excel", "B1": "Result"} | {f"A{k}": q for k, (q, _) in enumerate(rows, 2)}
    return sheet(cells, 2, n, widths={"A": wide, "B": 112}, bold=["A1", "B1"], target=[f"B{k}" for k in range(2, n + 1)], fmt={f"A{k}": {"wr": True} for k in range(2, n + 1)})


def num(cell, n, label, fail):
    return fix(chk("value", cell, label, fail, is_=n))


def word(cell, t, label, fail):
    return fix(chk("text", cell, label, fail, is_=t))


def lst(head, rows, widths=None, **kw):
    cells = {f"{'ABCDEF'[c]}1": h for c, h in enumerate(head)} | {f"{'ABCDEF'[c]}{r}": str(v) for r, row in enumerate(rows, 2) for c, v in enumerate(row)}
    return sheet(cells, len(head), len(rows) + 1, widths=widths or {}, bold=[f"{'ABCDEF'[c]}1" for c in range(len(head))], **kw)


# ---------- Boxes ----------
NEED = "<p><strong>What you need:</strong> Excel on a computer. {} Excel for the web and the phone apps cannot make or run macros. No Excel here? Read the lesson, do the quizzes and choose <strong>Skip this task</strong> in the help under each Excel task.</p>"
MAC = "<strong>On a Mac</strong> (we have not tested this): {}"
DEV_BOX = {"path": "File > Options > Customize Ribbon", "mouse": "In the list on the right, tick <strong>Developer</strong> and click <strong>OK</strong>.", "note": MAC.format("Excel &gt; Preferences &gt; Ribbon &amp; Toolbar, then tick Developer.")}
SAVE_BOX = {"path": "File > Save As", "mouse": "In the list of file types, choose <strong>Excel Macro-Enabled Workbook (*.xlsm)</strong>."}
REC_BOX = {"path": "Developer > Record Macro", "note": "The same button is now <strong>Stop Recording</strong>. " + MAC.format("the buttons have the same names on the Developer tab.")}
RUN_BOX = {"path": "Developer > Macros", "win": "Alt + F8", "mouse": "Click the name of the macro, then <strong>Run</strong>."}
REL_BOX = {"path": "Developer > Use Relative References", "mouse": "The button is darker when it is on."}
VBE_BOX = {"path": "Developer > Visual Basic", "win": "Alt + F11", "mouse": "Double-click <strong>Module1</strong> on the left to see the code.", "note": "On some laptops, press <kbd>Fn</kbd> too. " + MAC.format("use Developer &gt; Visual Basic.")}
STEP_BOX = {"win": "F8", "mouse": "In the Visual Basic Editor: <strong>Debug &gt; Step Into</strong>. To stop, choose <strong>Run &gt; Reset</strong>."}
INSERT_BOX = {"win": "Alt + F11 (to open the editor)", "mouse": "In the Visual Basic Editor: <strong>Insert &gt; Module</strong>. Paste the code on the white page."}
COPY_BOX = {"win": "Ctrl + R (to show Project Explorer)", "mouse": "Hold the mouse button on <strong>Module1</strong> and drag it onto the name of the other workbook."}
BUTTON_BOX = {"path": "Developer > Insert > Button (Form Control)", "note": "You can also run a macro from a button on the sheet. Draw the button and choose your macro in the <strong>Assign Macro</strong> box."}
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"
GET_CODE = "<p>Now copy the code to this page:</p><ol><li>Click <strong>Developer > Macros</strong>, choose the macro and click <strong>Edit</strong>. A window with code opens.</li><li>Press <kbd>Ctrl</kbd> + <kbd>A</kbd>, then <kbd>Ctrl</kbd> + <kbd>C</kbd>.</li><li>Paste the code in the box below with <kbd>Ctrl</kbd> + <kbd>V</kbd>.</li></ol><p>The page only reads your code. It does not run it, and it does not send it anywhere.</p>"
q = lambda ask, options, explain, **kw: {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain} | kw


def lesson1():
    mails = [("Your own stock file", "Enable"), ("Email: prize_winner.xlsm", "Leave blocked"), ("File that your colleague Ana told you about", "Enable"), ("Bill that needs macros to open", "Leave blocked"), ("Free template from the web", "Leave blocked")]
    why = ["You made this file and you know its macros.", "You do not know the sender.", "You know who made it and why it has macros.", "Nobody needs macros to read a bill.", "You do not know who made it."]
    n = len(mails) + 1
    return {
        "id": "what-a-macro-is", "title": "What a Macro Is, and Staying Safe", "summary": "Meet macros and VBA, save a file that can keep macros, and learn when to press Enable Content.",
        "steps": [
            {"type": "learn", "title": "Let Excel do the boring part",
             "html": "<p>Every Saturday, the manager of <strong>Copper Kettle Tea Shop</strong> gets a plain list of sales. She makes the headings bold, adds a colour and fixes the column widths. She does the same steps every week.</p><p>Excel can remember steps like these and repeat them.</p><!--term--><!--term-->",
             "terms": [term("Macro"), term("VBA")],
             "image": img("macro-repeats-steps", "On the left, three steps by hand: bold, colour, widths. On the right, one key press does all three"),
             "after": "<p>You do not have to write VBA to make a macro. Excel can write it for you. You do that in the next lesson.</p>"},
            q("Which job is best for a macro?", ["Every Monday, you format a new list in the same way", "You choose a name for a new product", "You read a report and decide what to do", "You type one phone number"], "A macro is good at the same steps, again and again. It cannot think or choose for you."),
            {"type": "learn", "title": "A file that can keep macros", "html": "<p>An ordinary Excel file ends in <strong>.xlsx</strong>. It has no place for macros, and that makes it safe to share. If your file has macros, it needs another file type.</p><!--term-->",
             "terms": [term("Macro-enabled workbook")], "image": img("xlsx-or-xlsm", "Two files. Sales.xlsx keeps cells, formulas and charts but no macros. Sales.xlsm keeps all of them and macros too"),
             "excel": SAVE_BOX, "after": "<p>If you try to save macros in an .xlsx file, Excel warns you. If you save the file anyway, the macros are lost.</p>",
             "cheat": [{"code": ".xlsm", "say": "The file type that keeps macros"}], "remember": rem(1)},
            q("You record a macro in Sales.xlsx. Excel warns you when you save, but you keep the .xlsx type. You close the file and open it again. What happened?", ["The numbers are there, but the macro is gone", "The macro is there, but it is slower", "Excel changed the file to .xlsm", "The file is empty"], "An .xlsx file keeps the cells but not the macros. Read the warning, go back and save as .xlsm."),
            {"type": "learn", "title": "Two warning bars", "html": "<p>A macro can change or delete files, so criminals use macros too. That is why Excel does not run the macros in a file before you say yes.</p><!--term--><!--term--><p>The first bar gives you a choice. The second bar has no <strong>Enable Content</strong> button: Windows knows that the file came from the internet or from an email.</p>",
             "terms": [term("Enable Content"), term("Blocked macros")], "image": img("two-warning-bars", "Two bars. SECURITY WARNING has the button Enable Content: you decide. SECURITY RISK has only Learn More: the macros stay blocked"),
             "after": "<p>If you make a macro yourself, the file is from your own computer. Then you see the first bar when you open it again.</p>", "remember": rem(2, 3)},
            {"type": "learn", "title": "The trick to watch for", "html": "<p>An email says: \"Your bill is attached. Press <strong>Enable Content</strong> to see it.\" Stop! This is a common trick. The bill is not real, and the macro is harmful.</p><p>Are you not sure? Call the sender, but do not use a phone number from the email.</p>", "remember": rem(4)},
            {"type": "code", "title": "Your turn: enable or leave blocked?", "html": "<p>Five files have macros. Choose <strong>Enable</strong> or <strong>Leave blocked</strong> for each one from the list in column B.</p>",
             "sheet": sheet({"A1": "File", "B1": "Your choice"} | {f"A{k}": t for k, (t, _) in enumerate(mails, 2)}, 2, n, widths={"A": 176, "B": 124}, bold=["A1", "B1"], target=[f"B{k}" for k in range(2, n + 1)], fmt={f"A{k}": {"wr": True} for k in range(2, n + 1)}, dv=[{"range": f"B2:B{n}", "type": "list", "source": "Enable, Leave blocked"}]),
             "hint": "Do you know who made the file? Do you know why it needs macros? You need two times yes.",
             "checks": [word(f"B{k}", a, f"B{k} has the safe choice", f"B{k} has {{got}}. {w}") for k, ((_, a), w) in enumerate(zip(mails, why), 2)],
             "solution": [f"B{k}: {a}" for k, (_, a) in enumerate(mails, 2)]},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["Excel macros are written in [[VBA]].", "A file with macros ends in [[.xlsm]].", "To run the macros in a safe file, press", "  [[Enable Content]].", "No such button? The macros are [[blocked]]."], "extra": [".xlsx", "HTML"], "explain": "An .xlsx file cannot keep macros. HTML is the language of web pages."},
        ]}


def lesson2():
    return {
        "id": "record-a-macro", "title": "Record a Macro", "summary": "Show the Developer tab, record your first macro and run it with a shortcut. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Get the lesson files", "practice": 2, "html": NEED.format("We used Microsoft 365 on Windows.") + "<p>Download <strong>CopperKettle.xlsx</strong>. You use it in lessons 2 to 6. You need the second workbook only in lesson 7. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>. The file has no macros: you make them yourself.</p>",
             "after": "<p>Now save the file as <strong>CopperKettle.xlsm</strong>, as in lesson 1.</p>"},
            {"type": "learn", "title": "Show the Developer tab", "html": "<p>The macro tools are on a tab that Excel hides at first. You need to show it only one time.</p><!--term-->", "terms": [term("Developer tab")],
             "image": img("developer-tab", "The Developer tab. The Code group has five buttons: Visual Basic, Macros, Record Macro, Use Relative References and Macro Security"), "excel": DEV_BOX},
            {"type": "code", "title": "In Excel: find the buttons", "html": "<p>Show the Developer tab. Look at the <strong>Code</strong> group, on the left.</p><p>Which button opens the list of your macros? Type its name in <strong>B2</strong>.</p>",
             "sheet": typed([("Button that opens the list of macros", "")]), "hint": "It is the big button beside Visual Basic. Its name is one word.", "checks": [word("B2", "Macros", "B2 has the name of the button", "B2 has {got}. Look at the second big button in the Code group.")], "solution": ["B2: Macros"]},
            {"type": "learn", "title": "Four boxes to fill in", "html": "<p>When you click <strong>Record Macro</strong>, Excel asks four things. Then every step that you do becomes code.</p><!--term--><!--term--><!--term--><!--term-->",
             "terms": [term("Macro recorder"), term("Macro name"), term("Shortcut key"), term("Store macro in")],
             "image": img("record-macro-box", "The Record Macro box: Macro name TidyHeadings, Shortcut key Ctrl+Shift+Q, Store macro in This Workbook, and a description"), "excel": REC_BOX,
             "after": "<p>To get <strong>Ctrl+Shift+Q</strong>, hold <kbd>Shift</kbd> and press <kbd>Q</kbd> in the small box.</p>", "remember": rem(6)},
            q("Which macro name does Excel accept?", ["Tidy_Headings2", "Tidy Headings", "2TidyHeadings", "Tidy-Headings"], "A name starts with a letter. After that you can use letters, numbers and the underscore _, but no spaces and no hyphens."),
            {"type": "learn", "title": "Record your first macro", "html": "<p>Go to the sheet <strong>Saturday</strong>. Read all the steps first. Then do them.</p><ol><li>Click <strong>Developer > Record Macro</strong>. Name: <strong>TidyHeadings</strong>. Shortcut: <strong>Ctrl+Shift+Q</strong>. Store it in <strong>This Workbook</strong>. Click <strong>OK</strong>.</li><li>Select <strong>A1:D1</strong> and press <kbd>Ctrl</kbd> + <kbd>B</kbd>.</li><li>Click the arrow beside <strong>Home > Fill Color</strong>. Under <strong>Standard Colors</strong>, choose yellow.</li><li>Drag over the column letters <strong>A</strong> to <strong>D</strong>. Double-click the line between two of the letters. The widths fit the text.</li><li>Click <strong>A1</strong>.</li><li>Click <strong>Developer > Stop Recording</strong>.</li></ol>",
             "after": "<p>Do not click another sheet while you record. The macro would go to that sheet every time.</p>", "remember": rem(5, 8)},
            {"type": "code", "title": "In Excel: check your macro", "html": GET_CODE, "vba": {"start": [], "paste": True}, "hint": "Is something missing? " + RECORD_AGAIN, "checks": [whole("TidyHeadings"), *head_checks("TidyHeadings", "A1:D1")], "solution": TIDY},
            {"type": "learn", "title": "Run it", "html": "<p>Close the window with the code. Now let the macro work for you:</p><ol><li>Save the file.</li><li>Click the sheet <strong>Sunday</strong>. Its headings are still plain.</li><li>Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>Q</kbd>.</li></ol>", "excel": RUN_BOX,
             "after": "<p>Four steps took one key press. Save the file, close it and open it again. Do you see the bar with <strong>Enable Content</strong>? This is your own file, so you can press the button.</p>",
             "cheat": [{"code": "Alt+F8", "say": "Open the list of macros"}, {"code": "Ctrl+Shift+Q", "say": "Run the macro with this shortcut"}], "remember": rem(7)},
            q("You recorded TidyHeadings on Saturday, and then you ran it on Sunday. What changed on Sunday?", ["Only the look of the headings and the column widths", "The numbers of Saturday came to Sunday", "Nothing, because it was recorded on Saturday", "All the cells became bold"], "The macro repeats your steps on the sheet that is open. It does not copy the data."),
            q("You press Ctrl+Shift+Q on the wrong sheet. How do you get the old look back?", ["Close the file without saving and open it again", "Press Ctrl+Z", "Press Ctrl+Shift+Q again", "Click Stop Recording"], "Ctrl+Z cannot undo a macro. This is why you save the file before you run one."),
        ]}


def lesson3():
    return {
        "id": "absolute-or-relative-recording", "title": "Absolute or Relative Recording", "summary": "Record a macro that always goes to the same cells, and one that starts from where you are. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Which cell does the macro use?", "html": NEED.format("Use your file <strong>CopperKettle.xlsm</strong>.") + "<p>The recorder can write down your cells in two ways.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Active cell"), term("Absolute recording"), term("Relative recording")],
             "image": img("absolute-or-relative", "The macro runs with C5 selected. The absolute macro goes to A9. The relative macro writes in C5 and then one cell down, in C6"),
             "after": "<p>Excel uses absolute recording if you do not change anything. TidyHeadings is absolute, and that is right: headings are always in row 1.</p>", "remember": rem(9)},
            q("You record with absolute references: click A9 and type a note. Later you select D4 and run the macro. Where is the note?", ["In A9", "In D4", "In D13", "In the last empty cell of column A"], "An absolute macro saves the exact cell. It does not matter where you are."),
            q("You start in A9 and record with relative references: type \"Counted by\", go one cell down and type \"Sam\". Later you select C5 and run the macro. Where is \"Sam\"?", ["In C6", "In A10", "In C5", "In A6"], "A relative macro starts at the active cell, C5. One cell down is C6."),
            {"type": "learn", "title": "A note in a fixed place", "html": "<p>The shop wants a note under each list. First, do it the wrong way and see what happens.</p><ol><li>On <strong>Saturday</strong>, click <strong>A1</strong>. Check that <strong>Use Relative References</strong> is off.</li><li>Record a macro with the name <strong>NoteFixed</strong>, without a shortcut.</li><li>Click <strong>A9</strong>, type <strong>Counted by</strong> and press <kbd>Enter</kbd>.</li><li>Stop recording, and save the file.</li><li>Go to <strong>Sunday</strong> and look at cell <strong>A9</strong>. Now run <strong>NoteFixed</strong> there.</li></ol>",
             "vbacode": NOTE_FIXED, "after": "<p>This is the code. It always goes to A9.</p>"},
            {"type": "code", "title": "In Excel: what went wrong?", "html": "<p>Sunday has a longer list than Saturday. What does <strong>A9</strong> on Sunday say after you run NoteFixed? And which item was there before?</p>",
             "sheet": typed([("A9 on Sunday now", ""), ("A9 on Sunday before", "")]), "hint": "You cannot press Ctrl+Z after a macro. Open the practice file again if you did not see the old item.",
             "checks": [word("B2", "Counted by", "B2 has the new text in A9", "B2 has {got}. Run NoteFixed on the sheet Sunday and read A9."), word("B3", "Coffee", "B3 has the item that the macro wrote over", "B3 has {got}. The item sold 26 on Sunday.")], "solution": ["B2: Counted by", "B3: Coffee"]},
            {"type": "learn", "title": "A note where you are", "html": "<p>Type <strong>Coffee</strong> in A9 on Sunday again. Now make a better macro.</p><ol><li>On <strong>Saturday</strong>, delete the note in A9. Keep <strong>A9</strong> selected.</li><li>Click <strong>Use Relative References</strong>, so that it is on.</li><li>Record a macro with the name <strong>NoteHere</strong>.</li><li>Type <strong>Counted by</strong> and press <kbd>Enter</kbd>. Type <strong>Sam</strong> and press <kbd>Enter</kbd>.</li><li>Stop recording.</li></ol>", "excel": REL_BOX,
             "after": "<p>This time you selected the cell <strong>before</strong> you started to record. The macro will start in the cell that you choose.</p>", "remember": rem(10, 11)},
            {"type": "code", "title": "In Excel: check NoteHere", "html": GET_CODE, "vba": {"start": [], "paste": True}, "hint": "Do you see Range(\"A10\").Select? Then Use Relative References was off. " + RECORD_AGAIN,
             "checks": [whole("NoteHere"), has("It writes \"Counted by\" and \"Sam\"", "One of the two texts is not in the code. Type both while you record.", r"\"Counted by\"[\s\S]*\"Sam\"", in_="NoteHere"), has("It moves one cell down from the active cell", "There is no ActiveCell.Offset(1, 0) in the code. Turn on Use Relative References and record again.", r"ActiveCell\.Offset\(1, ?0\)", in_="NoteHere"),
                        lacks("It does not go to a fixed cell", "The code goes to a fixed cell. Select the cell before you start to record.", r"^Range\(\"[A-Z]+\d+\"\)\.Select", in_="NoteHere")], "solution": NOTE_HERE},
            {"type": "learn", "title": "Test it on the longer list", "html": "<p>Save the file. Go to <strong>Sunday</strong>. The list ends in row 9, so leave row 10 empty.</p><ol><li>Click <strong>A11</strong>.</li><li>Run <strong>NoteHere</strong>.</li></ol>", "remember": rem(12)},
            {"type": "code", "title": "In Excel: where is Sam?", "html": "<p>Which cell on Sunday has the name <strong>Sam</strong>? Type the cell, such as D5.</p>", "sheet": typed([("The cell with Sam", "")]), "hint": "The macro started in A11 and moved one cell down.",
             "checks": [word("B2", "A12", "B2 has the right cell", "B2 has {got}. Click A11 before you run the macro.")], "solution": ["B2: A12"]},
            {"type": "fill", "ask": "Which recording do you need?", "code": ["Make row 1 bold: [[absolute]]", "Sign under a list of any length: [[relative]]", "ActiveCell.Offset(1, 0) comes from", "  [[relative]] recording", 'Range("A9").Select comes from', "  [[absolute]] recording"], "extra": [], "explain": "Headings stay in one place. The end of a list moves. ActiveCell.Offset counts from the active cell, and Range(\"A9\") is a fixed cell."},
        ]}


def lesson4():
    return {
        "id": "read-the-code", "title": "Read the Code", "summary": "Open the Visual Basic Editor and understand what each line of a macro does.",
        "steps": [
            {"type": "learn", "title": "Where the code lives", "html": "<p>Recorded macros are not a secret. You can read every line.</p><!--term--><!--term-->", "terms": [term("Visual Basic Editor"), term("Module")],
             "image": img("visual-basic-editor", "The Visual Basic Editor. On the left, the workbook CopperKettle.xlsm with Module1. On the right, the code of the macro TidyHeadings"), "excel": VBE_BOX,
             "after": "<p>You can do this lesson without Excel. The code is on this page.</p>", "cheat": [{"code": "Alt+F11", "say": "Open the Visual Basic Editor"}]},
            {"type": "learn", "title": "The first line and the last line", "html": "<p>Every macro is between two lines. The lines in between are the steps.</p><!--term--><!--term-->", "terms": [term("Sub and End Sub"), term("Comment")], "vbacode": SHORT,
             "after": "<p>A comment starts with <strong>'</strong> and is green in Excel. The three steps make the headings bold, give them a yellow fill and fit the column widths.</p>", "cheat": [{"code": "Sub Name()", "say": "The first line of a macro"}, {"code": "End Sub", "say": "The last line of a macro"}, {"code": "' note", "say": "A comment for people"}], "remember": rem(13)},
            q("Which line does Excel not run?", ["' Fit the widths", 'Columns("A:D").AutoFit', 'Range("A1").Select', "Selection.Font.Bold = True"], "It starts with ', so it is a comment. It helps people to understand the code."),
            {"type": "learn", "title": "Read around the dot", "html": "<p>Most lines start with a thing. After the dot comes what you change, or what it does.</p><!--term--><!--term--><!--term-->", "terms": [term("Object"), term("Property"), term("Method")],
             "image": img("object-property-method", "Two lines of code in parts. Range A1 to D1, Font, Bold = True: object, property and value. Columns A to D, AutoFit: object and method"),
             "after": "<p>A property often has <strong>=</strong> and a new value after it. A method has no <strong>=</strong>: it is an action.</p>", "cheat": [{"code": 'Range("A1").Font.Bold = True', "say": "Change a property"}, {"code": 'Columns("A:D").AutoFit', "say": "Use a method"}], "remember": rem(14)},
            {"type": "fill", "ask": "Name each part of the code.", "code": ['Range("A1:D1") is an [[object]]', "Font.Bold = True changes a [[property]]", "AutoFit is a [[method]]", "' Check this later is a [[comment]]"], "extra": ["module", "shortcut"], "explain": "A module is the page that holds the macro. A shortcut only starts it."},
            q("What does this line do?", ["It writes 25 in B2", "It selects 25 cells", "It adds 25 to B2", "It goes to row 25"], "Value is the content of the cell. The line changes it to 25, and the old content is lost.", title="Predict the result", vbacode=['Range("B2").Value = 25']),
            {"type": "code", "title": "You are the macro", "html": "<p>Read the macro. Then do its steps yourself on the sheet, one line at a time.</p>", "vbacode": READY,
             "sheet": sheet({"A1": "Item", "B1": "Price", "C1": "Sold", "A2": "Tea pot", "B2": "3.5", "C2": "40", "A3": "Scones", "B3": "2.8", "C3": "50", "A4": "Soup", "B4": "4.6", "C4": "30"}, 4, 7, widths={"A": 84, "B": 64, "C": 64, "D": 48}, ribbon=True, target=["A6", "C6"]),
             "hint": "Line 1 is a comment, so do nothing. Then use the Bold button for A1:C1, and type in A6 and C6.",
             "checks": [fix(chk("format", "A1:C1", "A1:C1 is bold", "A1:C1 should be bold. Select the three cells and click B.", is_={"bold": True})), word("A6", "Total", "A6 has the text from the code", "A6 has {got}. Look at the line with A6."), num("C6", 120, "C6 has the number from the code", "C6 shows {got}. Look at the line with C6.")],
             "solution": ["Format A1:C1: Bold", "A6: Total", "C6: 120"]},
            {"type": "learn", "title": "The recorder writes a lot", "html": "<p>This is TidyHeadings as Excel recorded it. It does the same as the short macro in step 2.</p>", "vbacode": TIDY,
             "image": img("recorded-or-short", "Recorded code: Range A1 to D1 Select, then Selection Font Bold = True. Short code: Range A1 to D1 Font Bold = True. Both do the same"),
             "after": "<ul><li><strong>Selection</strong> means the cells that are selected now.</li><li><strong>With ... End With</strong> changes many properties of one object. Each line in it starts with a dot.</li><li><strong>.Color = 65535</strong> is yellow. In the next lesson you use an easier way to write colours.</li></ul>", "remember": rem(15)},
            q("Which single line does the same as these two lines?", ['Range("B2:B9").Font.Italic = True', 'Range("B2:B9").Select', "Selection.Font.Italic", 'Range("B2").Font.Italic = True'], "The object goes first, then the property and its new value. You do not need to select the cells.", vbacode=['Range("B2:B9").Select', "Selection.Font.Italic = True"]),
        ]}


def lesson5():
    broken = ["Sub NoteHere()", '    ActiveCell.Value = "Checked by', "    ActiveCell.Offset(1, 0).Select", "    ActiveCell.Value = Ana", "End Sub"]
    return {
        "id": "edit-the-code", "title": "Edit the Code", "summary": "Change the text and the colours in a macro, add a message, and find out why a macro stops. You practise on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Change the words", "html": "<p>Sam has a new job, and now Ana counts the stock. Do you have to record the macro again? No. Change one word in the code.</p><!--term-->", "terms": [term("String")], "vbacode": SIGN,
             "after": "<p><strong>Value</strong> does the same job as <strong>FormulaR1C1</strong> in your recorded macro. It is shorter and easier to read.</p>", "cheat": [{"code": 'ActiveCell.Value = "Ana"', "say": "Write text in the active cell"}], "remember": rem(16, 18)},
            {"type": "code", "title": "Your turn: a new name", "html": "<p>Change the macro. It must write <strong>Checked by</strong> in the first cell and <strong>Ana</strong> in the cell below.</p>", "vba": {"start": SIGN}, "hint": "Change only the words between the double quotes.",
             "checks": [whole("NoteHere"), has("The first text is \"Checked by\"", "There is no \"Checked by\" in the code. Change \"Counted by\".", r"ActiveCell\.Value = \"Checked by\"$"), has("The second text is \"Ana\"", "There is no \"Ana\" in double quotes. Change \"Sam\".", r"ActiveCell\.Value = \"Ana\"$"), has("It still moves one cell down", "The line with Offset is gone. Click Reset code to get it back.", r"ActiveCell\.Offset\(1, ?0\)")],
             "solution": swap(SIGN, ("Counted by", "Checked by"), ("Sam", "Ana"))},
            {"type": "learn", "title": "Mix your own colour", "html": "<p>The recorder writes a colour as one long number, such as 65535. Nobody can read that. Use <strong>RGB</strong> and say how much red, green and blue you want.</p><!--term-->", "terms": [term("RGB")],
             "image": img("rgb-colours", "Six colours with their numbers: red 255, 0, 0; green 0, 176, 80; blue 0, 112, 192; yellow 255, 255, 0; white 255, 255, 255; black 0, 0, 0"),
             "after": "<p>Does your recorded macro have a line with <strong>.ThemeColor</strong>? Then you chose a colour from the top of the list. Delete that line and the line with <strong>.TintAndShade</strong> under it, and write <strong>.Color = RGB(0, 112, 192)</strong> in their place.</p>", "cheat": [{"code": "Interior.Color = RGB(0, 112, 192)", "say": "Change the fill colour"}, {"code": "Font.Color = RGB(255, 255, 255)", "say": "Change the text colour"}]},
            q("Which colour is RGB(255, 0, 0)?", ["Red", "Green", "Blue", "White"], "The first number is red, and 255 is the most that you can have. There is no green and no blue."),
            {"type": "code", "title": "Your turn: blue headings", "html": "<p>The shop wants <strong>blue</strong> headings with <strong>white</strong> text.</p><ol><li>Change the fill colour to <strong>RGB(0, 112, 192)</strong>.</li><li>Under that line, add a new line that makes the text of A1:D1 white. White is <strong>RGB(255, 255, 255)</strong>.</li></ol>", "vba": {"start": SHORT}, "hint": "The new line is like the line above it, but with Font.Color in place of Interior.Color.",
             "checks": [whole("TidyHeadings"), has("The fill of A1:D1 is RGB(0, 112, 192)", "The fill colour is not RGB(0, 112, 192). Change 65535 in the line with Interior.Color.", r"^Range\(\"A1:D1\"\)\.Interior\.Color = RGB\(0, ?112, ?192\)$"), has("The text of A1:D1 is RGB(255, 255, 255)", "There is no line that makes the text white. Start with Range(\"A1:D1\").Font.Color", r"^Range\(\"A1:D1\"\)\.Font\.Color = RGB\(255, ?255, ?255\)$"), has("The headings are still bold", "The line with Font.Bold is gone.", r"\.Font\.Bold = True")], "solution": BLUE},
            {"type": "learn", "title": "Say something", "html": "<p>A macro is fast. Did it work? A message tells the user.</p><!--term--><p>Put the line at the end, before <strong>End Sub</strong>. The macro waits until you click <strong>OK</strong>.</p>", "terms": [term("MsgBox")], "vbacode": ['MsgBox "The headings are ready"'], "cheat": [{"code": 'MsgBox "Finished"', "say": "Show a message"}]},
            {"type": "learn", "title": "When a macro stops", "html": "<p>If Excel cannot run a line, it shows a box with an error. Click <strong>Debug</strong> to see the line. Correct it, and choose <strong>Run > Reset</strong>.</p><p>Do you want to watch the macro work? Go through it slowly.</p><!--term-->", "terms": [term("Step Into")],
             "image": img("debug-yellow-line", "Code with one yellow line, Range A1 to D1 Font Bald = True. The word should be Bold. Debug shows the line where the macro stopped"), "excel": STEP_BOX, "cheat": [{"code": "F8", "say": "Run one line, then wait"}], "remember": rem(17, 19)},
            {"type": "code", "title": "Find the mistake: two quotes and a name", "html": "<p>Somebody changed this macro in a hurry, and now it does not work. Find the <strong>two</strong> mistakes and correct them. The macro must write <strong>Checked by</strong> and <strong>Ana</strong>.</p>", "vba": {"start": broken}, "hint": "Every text needs a double quote at the start and at the end.",
             "checks": [whole("NoteHere"), has("\"Checked by\" has both of its quotes", "\"Checked by\" needs a double quote at the end too.", r"= \"Checked by\"$"), has("Ana is text", "Ana has no quotes, so Excel thinks that it is a variable. Write \"Ana\".", r"= \"Ana\"$")], "solution": swap(SIGN, ("Counted by", "Checked by"), ("Sam", "Ana"))},
            {"type": "code", "title": "In Excel: change your macro", "html": "<p>Open <strong>CopperKettle.xlsm</strong> and press <kbd>Alt</kbd> + <kbd>F11</kbd>. Double-click <strong>Module1</strong>. Excel can put new macros in a new module, so look in <strong>Module2</strong> too.</p><ol><li>In <strong>TidyHeadings</strong>, change the fill colour to a colour of your own with <strong>RGB</strong>.</li><li>Before <strong>End Sub</strong>, add a <strong>MsgBox</strong> with a message.</li><li>Go back to Excel, save the file and run the macro.</li><li>Does it work? Copy the code of the macro and paste it below.</li></ol>", "vba": {"start": [], "paste": True}, "hint": "In the recorded code, the line is .Color = 65535. Change only the number: .Color = RGB(255, 192, 0).",
             "checks": [whole("TidyHeadings"), has("The colour uses RGB", "There is no .Color = RGB(...) in TidyHeadings.", r"\.Color = RGB\(\d{1,3}, ?\d{1,3}, ?\d{1,3}\)", in_="TidyHeadings"), has("It shows a message", "There is no MsgBox with a text in double quotes in TidyHeadings.", r"^MsgBox ?\(?\"[^\"]+\"", in_="TidyHeadings")],
             "solution": swap(TIDY[:-1], ("65535", "RGB(255, 192, 0)")) + ['    MsgBox "The headings are ready"', "End Sub"]},
            q("Excel shows an error and you click Debug. One line is yellow. What does the yellow line tell you?", ["The macro stopped at this line", "This line is a comment", "This line is correct", "The macro is finished"], "Read this line first: look for a spelling mistake or a missing quote. Then choose Run > Reset."),
        ]}


def lesson6():
    small = STOCK[:3] + [STOCK[5]]
    assert [n for _, n in small] == [42, 8, 12, 4]
    table = '<table class="lesson-table"><thead><tr><th scope="col">Row</th><th scope="col">Item</th><th scope="col">Stock</th></tr></thead><tbody>' + "".join(f"<tr><td>{r}</td><td>{a}</td><td>{n}</td></tr>" for r, (a, n) in enumerate(small, 2)) + "</tbody></table>"
    code = low_stock()
    rows, c = [["", "", "", "0"]], 0
    for r, (_, n) in enumerate(small, 2):
        c += n < 10
        rows.append([str(r), str(n), "Order" if n < 10 else "OK", str(c) if n < 10 else ""])
    bad = [x for x in swap(code, ("If Cells(i, 2)", "If Cells(i, 1)")) if x.strip() != "Next i"]
    return {
        "id": "decisions-and-loops", "title": "Decisions and Loops", "summary": "Write a macro that goes down a list of any length and decides what to do in each row. You practise on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "A macro that decides", "html": BEYOND.format("The recorder cannot write decisions or loops, and the exam asks only for simple macros. But this is where VBA saves you hours.") + "<p>The shop must order an item when there are fewer than <strong>10</strong> left. A macro can check that.</p><!--term--><!--term-->", "terms": [term("Variable"), term("If ... Then ... Else")],
             "image": img("if-then-else-paths", "A question, Is the stock less than 10? Yes goes to Order. No goes to OK. Both paths meet at End If"), "vbacode": ["Dim stock As Long", 'stock = Range("B3").Value', "", "If stock < 10 Then", '    Range("C3").Value = "Order"', "Else", '    Range("C3").Value = "OK"', "End If"],
             "after": "<p><strong>Dim</strong> makes a variable. <strong>As Long</strong> means that it holds a whole number.</p>", "cheat": [{"code": "Dim n As Long", "say": "Make a variable for a whole number"}, {"code": "If n < 10 Then", "say": "Start a decision"}]},
            q("B3 holds 10. What does the macro write in C3?", ["OK", "Order", "10", "Nothing"], "10 is not less than 10, so Excel goes to Else.", title="Predict the result", vbacode=['If Range("B3").Value < 10 Then', '    Range("C3").Value = "Order"', "Else", '    Range("C3").Value = "OK"', "End If"]),
            {"type": "learn", "title": "Cells with numbers", "html": "<p>For a loop, you need a cell name that can change. <strong>Cells</strong> uses a number for the row and a number for the column. The row goes first.</p><!--term--><p>Click a cell on the sheet. <strong>B3</strong> is <strong>Cells(3, 2)</strong>: row 3, column 2.</p>", "terms": [term("Cells(row, column)")], "sheet": lst(STOCK_HEAD, [(a, n, "") for a, n in STOCK[:5]], widths={"A": 84, "B": 64, "C": 72}), "cheat": [{"code": "Cells(3, 2)", "say": "The cell B3"}]},
            q("Which cell is Cells(5, 3)?", ["C5", "E3", "C3", "E5"], "The row goes first: row 5. The third column is C."),
            {"type": "learn", "title": "Repeat it for every row", "html": "<p>Ten items need ten decisions. Do not write the code ten times. Use a loop.</p><!--term-->", "terms": [term("For ... Next")], "vbacode": ["For i = 2 To 11", '    Cells(i, 3).Value = "OK"', "Next i"],
             "image": img("loop-down-the-rows", "A list with rows 2 to 5. The variable i points to row 2, then 3, then 4, then 5. After Next i, the loop goes back to For"),
             "after": "<p>The first time, <strong>i</strong> is 2, so the macro writes in C2. The next time, i is 3. After i = 11, the loop ends.</p>", "cheat": [{"code": "For i = 2 To 11 ... Next i", "say": "Repeat for rows 2 to 11"}], "remember": rem(20, 21)},
            {"type": "learn", "title": "Where does the list end?", "html": "<p>Next week the list can have 14 items. Then <strong>For i = 2 To 11</strong> stops too early. Let the macro find the end.</p><!--term--><p>This line starts at the bottom of column A and goes up to the first cell that is not empty. It is the same as <kbd>Ctrl</kbd> + <kbd>↑</kbd>.</p>", "terms": [term("Last row")],
             "image": img("find-the-last-row", "Column A with a list that ends in row 11. An arrow goes up from the bottom of the sheet and stops at row 11, the last filled cell"), "cheat": [{"code": "Cells(Rows.Count, 1).End(xlUp).Row", "say": "The last filled row in column A"}], "remember": rem(22)},
            {"type": "learn", "title": "The whole macro", "html": "<p>Here are all the parts together. Read it from top to bottom.</p>", "vbacode": code, "copy": True,
             "after": "<ul><li><strong>lowCount</strong> starts at 0. It goes up by 1 for each item to order.</li><li>The <strong>If</strong> block is inside the loop, so the macro decides again in every row.</li><li><strong>&amp;</strong> joins the number and the text: \"4 to order\".</li></ul>", "remember": rem(23)},
            {"type": "trace", "ask": "Be the computer. What is in each variable and cell while the macro runs?", "html": f"<p>The macro <strong>MarkLowStock</strong> runs on this short list. Cells(i, 2) is the stock and Cells(i, 3) is the note.</p>{table}", "columns": ["i", "Cells(i, 2)", "Cells(i, 3)", "lowCount"], "rows": rows, "given": 2, "note": "Each row is one time through the loop. Leave lowCount empty when it does not change.",
             "explain": f"Only 8 and 4 are less than 10, so lowCount goes up two times. The message is \"{c} to order\"."},
            {"type": "code", "title": "Find the mistakes: an endless problem", "html": "<p>This macro has <strong>two</strong> mistakes. The loop has no end, and the If line looks at the wrong column. The stock is in column B. Correct the code.</p>", "vba": {"start": bad}, "hint": "Add Next i after End If. In Cells(i, 1), the 1 is column A.",
             "checks": [whole("MarkLowStock"), has("The decision looks at column B", "The If line must look at column B: Cells(i, 2).", r"^If Cells\(i, ?2\)\.Value < 10 Then$"), has("The count still goes up", "The line lowCount = lowCount + 1 is gone.", r"^lowCount = lowCount \+ 1$")], "solution": code},
            {"type": "code", "title": "In Excel: run the loop", "html": "<p>Use your file <strong>CopperKettle.xlsm</strong>.</p><ol><li>Press <kbd>Alt</kbd> + <kbd>F11</kbd> and choose <strong>Insert > Module</strong>.</li><li>Paste the macro. The <strong>Copy code</strong> button is under it.</li><li>Go to the sheet <strong>Stock</strong>, save the file and run <strong>MarkLowStock</strong>. Type the number from the message in <strong>B2</strong>.</li><li>In the code, change 10 to <strong>12</strong>, so that the shop orders earlier. Run the macro again and type the new number in <strong>B3</strong>.</li></ol>",
             "excel": INSERT_BOX, "vbacode": code, "copy": True, "sheet": typed([("To order, limit 10", ""), ("To order, limit 12", "")]), "hint": "The sheet Stock must be open when you run the macro. Soup has 12, and 12 is not less than 12.",
             "checks": [num("B2", low(STOCK, 10), "B2 has the number for the limit 10", "B2 shows {got}. Run the macro on the sheet Stock with < 10 in the code."), num("B3", low(STOCK, 12), "B3 has the number for the limit 12", "B3 shows {got}. Check that the code has < 12, not <= 12.")], "solution": [f"B2: {low(STOCK, 10)}", f"B3: {low(STOCK, 12)}"]},
            {"type": "fill", "ask": "Complete a macro that colours big sales.", "code": ["For i = 2 To [[lastRow]]", "    If Cells(i, 2).Value > 25 [[Then]]", "        Cells(i, 2).Interior.Color =", "            [[RGB]](255, 192, 0)", "    [[End If]]", "[[Next]] i"], "extra": ["End Sub", "Else"], "explain": "The If block ends before the loop does, because it is inside the loop."},
        ]}


def lesson7():
    return {
        "id": "copy-a-macro-to-another-workbook", "title": "Copy a Macro to Another Workbook", "summary": "Use a macro in a second workbook, and keep your best macros ready for every file. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "One macro, two shops", "html": NEED.format("Use <strong>CopperKettle.xlsm</strong> and the second workbook, <strong>RiverShop.xlsx</strong>.") + "<p>Copper Kettle opens a new shop by the river. It has its own stock list. You do not need to write MarkLowStock again.</p><!--term--><!--term-->", "terms": [term("Project Explorer"), term("Copy a module")],
             "image": img("copy-a-module", "Project Explorer with two workbooks. Module2 is dragged from CopperKettle.xlsm to RiverShop.xlsm, and a copy of Module2 is there"), "excel": COPY_BOX,
             "after": "<p>The first workbook keeps its macros. If you change one copy later, the other copy does not change.</p>", "cheat": [{"code": "Ctrl+R", "say": "Show Project Explorer in the editor"}], "remember": rem(24, 25)},
            {"type": "learn", "title": "Do it in Excel", "practice": 2, "html": "<ol><li>Open <strong>CopperKettle.xlsm</strong> and enable its macros.</li><li>Open <strong>RiverShop.xlsx</strong> and save it as <strong>RiverShop.xlsm</strong>.</li><li>Press <kbd>Alt</kbd> + <kbd>F11</kbd>. Find the module with <strong>MarkLowStock</strong>: double-click each one to look.</li><li>Drag this module onto <strong>VBAProject (RiverShop.xlsm)</strong>.</li><li>Save RiverShop.xlsm. Close CopperKettle.xlsm, so that you test the copy.</li></ol>", "remember": rem(26)},
            {"type": "code", "title": "In Excel: the river shop", "html": "<p>Go to the sheet <strong>Stock</strong> in RiverShop.xlsm. Run <strong>MarkLowStock</strong>. The limit in your code is still <strong>12</strong>.</p><p>Type the number from the message in <strong>B2</strong>.</p>", "sheet": typed([("To order in the river shop", "")]), "hint": "If you see 4, the limit in your code is 10. Change it to 12 and run the macro again.",
             "checks": [num("B2", low(RIVER, 12), "B2 has the number from the message", "B2 shows {got}. Check that the code has < 12 and that the sheet Stock of RiverShop.xlsm is open.")], "solution": [f"B2: {low(RIVER, 12)}"]},
            q("Module2 holds NoteHere and MarkLowStock. You need only MarkLowStock in the other workbook, but you drag Module2. What do you get there?", ["Both macros", "Only MarkLowStock", "Only the first macro", "A link to the first workbook"], "A module is copied as a whole. You can delete the macro that you do not need, from Sub to End Sub."),
            q("You change the limit in RiverShop.xlsm. What happens in CopperKettle.xlsm?", ["Nothing", "The limit changes there too", "Excel asks which limit is right", "The macro is deleted"], "Each workbook has its own copy of the module."),
            {"type": "learn", "title": "A macro for every workbook", "html": "<p>Do you use the same macro in many files? You can keep it in one place, and it is always ready on your computer.</p><!--term--><ol><li>Click <strong>Record Macro</strong>. In <strong>Store macro in</strong>, choose <strong>Personal Macro Workbook</strong>.</li><li>Record your steps.</li><li>When you close Excel, it asks if you want to save the Personal Macro Workbook. Click <strong>Save</strong>.</li></ol>", "terms": [term("Personal Macro Workbook")], "excel": BUTTON_BOX,
             "after": "<p>Other people do not have your Personal Macro Workbook. If they need the macro, put it in the file itself.</p>"},
            q("Your team gets a new report file every week. Everybody must be able to use the macro in it. Where do you keep the macro?", ["In the report file, saved as .xlsm", "In your Personal Macro Workbook", "In an .xlsx file", "In a comment on the sheet"], "The Personal Macro Workbook is only on your own computer. An .xlsx file cannot keep macros."),
        ]}


PROJ_WHY = "<p><strong>Red Kite Couriers</strong> delivers parcels in one town. Every evening, someone formats the list of the day and marks the late jobs by hand. Make macros that do it.</p>"


def project():
    return {
        "id": "red-kite-couriers", "title": "Quiz and Project: Red Kite Couriers", "summary": "Check the whole section with a quiz, then make three macros for a courier company in real Excel.",
        "steps": [
            {"type": "learn", "title": "Section 9 in a nutshell", "html": "<ul><li>A <strong>macro</strong> repeats steps. Save the file as <strong>.xlsm</strong> to keep it.</li><li><strong>Absolute</strong> recording goes to fixed cells. <strong>Relative</strong> recording starts at the active cell.</li><li>In the <strong>Visual Basic Editor</strong> you can read and change the code.</li><li><strong>If</strong> decides, and <strong>For ... Next</strong> repeats.</li><li>Copy a <strong>module</strong> to use its macros in another workbook.</li></ul><p>Other people will trust your macro. Test it well before you give it to them.</p>", "remember": rem(27, 28)},
            q("A file from an unknown sender shows a SECURITY RISK bar. What do you do?", ["Leave the macros blocked and check with the sender", "Save the file as .xlsx and trust it", "Copy the macros into your own file", "Turn off the warnings in Excel"], "You do not know who made the file or what its macros do."),
            q("What does this macro do with the active cell?", ["It writes Done and then goes one cell down", "It writes Done one cell down", "It writes Done in A1", "It deletes the cell"], "Excel runs the lines from top to bottom: first it writes, and then it moves.", vbacode=['ActiveCell.Value = "Done"', "ActiveCell.Offset(1, 0).Select"]),
            q("A list has headings in row 1 and 20 names under them. What is in lastRow?", ["21", "20", "1", "22"], "The names are in rows 2 to 21, so the last filled row is 21.", title="Predict the result", vbacode=["lastRow = Cells(Rows.Count, 1).End(xlUp).Row"]),
            q("B2:B4 hold 5, 8 and 8. What does the message say?", ["2", "3", "8", "0"], "8 is more than 7 two times, so n goes up two times.", title="Predict the result", vbacode=["n = 0", "For i = 2 To 4", "    If Cells(i, 2).Value > 7 Then", "        n = n + 1", "    End If", "Next i", "MsgBox n"]),
            {"type": "code", "title": "Project, part 1: a file for macros", "html": PROJ_WHY + "<p>Download the files in the next step if you do not have them: <strong>Deliveries.xlsx</strong> has the sheets Monday and Tuesday, and <strong>Wednesday.xlsx</strong> is for part 9.</p><p>Open Deliveries.xlsx and save it so that it can keep macros. How does the name of the file end now? Type the ending in <strong>B2</strong>.</p>",
             "sheet": typed([("Deliveries now ends in", "")]), "hint": "File > Save As > Excel Macro-Enabled Workbook. Type the dot too.", "checks": [word("B2", ".xlsm", "B2 has the right file ending", "B2 has {got}. A macro-enabled workbook has another ending.")], "solution": ["B2: .xlsm"]},
            {"type": "learn", "title": "Project files", "practice": True, "html": "<p>Download the practice file and the second workbook. Look at the VBA code and the model answer only when you finish.</p>"},
            {"type": "code", "title": "Project, part 2: record FormatReport", "html": "<p>Go to the sheet <strong>Monday</strong>. Check that <strong>Use Relative References</strong> is <strong>off</strong>. Record a macro with the name <strong>FormatReport</strong> and the shortcut <strong>Ctrl+Shift+Q</strong>:</p><ol><li>Make <strong>A1:F1</strong> bold and give it a yellow fill from <strong>Standard Colors</strong>.</li><li>Click the column letter <strong>D</strong>. Press <kbd>Ctrl</kbd> + <kbd>1</kbd> and choose <strong>Number</strong> with 2 decimal places.</li><li>Select the columns <strong>A</strong> to <strong>F</strong> and fit their widths.</li><li>Click <strong>A1</strong> and stop recording.</li></ol>" + GET_CODE,
             "vba": {"start": [], "paste": True}, "hint": "Is something missing? " + RECORD_AGAIN, "checks": [whole("FormatReport"), *head_checks("FormatReport", "A1:F1"), has("It gives column D two decimals", "Column D has no number format with two decimals. Click the letter D first, so that the macro works on a longer list too.", r"Columns\(\"D:D\"\)[\s\S]*NumberFormat = \"[^\"]*0\.00", in_="FormatReport")], "solution": FORMAT},
            q("Run FormatReport on Tuesday with Ctrl+Shift+Q. What changes there?", ["The headings, the look of the fees and the column widths", "Only the headings, because Tuesday is longer", "The jobs of Monday come to Tuesday", "Nothing, because the macro belongs to Monday"], "The macro works on the sheet that is open. You selected the whole column D, so all 15 fees have two decimals.", title="Project, part 3: run it on Tuesday"),
            {"type": "code", "title": "Project, part 4: record AddSignOff", "html": "<p>Somebody must sign under the list, and the lists do not have the same length. You need a <strong>relative</strong> macro.</p><ol><li>On <strong>Monday</strong>, select <strong>B15</strong>. Turn on <strong>Use Relative References</strong>.</li><li>Record a macro with the name <strong>AddSignOff</strong>.</li><li>Type <strong>Checked by</strong> and press <kbd>Enter</kbd>. Type <strong>Depot manager</strong> and press <kbd>Enter</kbd>.</li><li>Stop recording.</li></ol>" + GET_CODE,
             "vba": {"start": [], "paste": True}, "hint": "Do you see Range(\"B16\").Select? Then Use Relative References was off. " + RECORD_AGAIN, "checks": [whole("AddSignOff"), has("It writes \"Checked by\" and \"Depot manager\"", "One of the two texts is not in the code.", r"\"Checked by\"[\s\S]*\"Depot manager\"", in_="AddSignOff"), has("It moves one cell down from the active cell", "There is no ActiveCell.Offset(1, 0) in the code. Turn on Use Relative References and record again.", r"ActiveCell\.Offset\(1, ?0\)", in_="AddSignOff"),
                                                                                                                       lacks("It does not go to a fixed cell", "The code goes to a fixed cell. Select B15 before you start to record.", r"^Range\(\"[A-Z]+\d+\"\)\.Select", in_="AddSignOff")], "solution": SIGN_OFF},
            {"type": "code", "title": "Project, part 5: sign Tuesday", "html": "<p>On <strong>Tuesday</strong>, the list ends in row 16. Click <strong>B18</strong> and run <strong>AddSignOff</strong>.</p><p>Which cell says <strong>Depot manager</strong>?</p>", "sheet": typed([("The cell with Depot manager", "")]), "hint": "The macro starts in B18 and moves one cell down.", "checks": [word("B2", "B19", "B2 has the right cell", "B2 has {got}. Click B18 before you run the macro.")], "solution": ["B2: B19"]},
            {"type": "code", "title": "Project, part 6: edit both macros", "html": "<p>The company has a new colour, and now the <strong>night manager</strong> signs the lists.</p><ol><li>In <strong>FormatReport</strong>, change the fill to a colour of your own with <strong>RGB</strong>.</li><li>In <strong>AddSignOff</strong>, change <strong>Depot manager</strong> to <strong>Night manager</strong>.</li><li>Test both macros. Then paste <strong>both</strong> of them in the box. Are they in two modules? Paste one under the other.</li></ol>", "vba": {"start": [], "paste": True}, "hint": "The colour line in the recorded code is .Color = 65535. Change only the number.",
             "checks": [whole("FormatReport", "Both macros are complete"), has("FormatReport has a colour with RGB", "There is no .Color = RGB(...) in FormatReport.", r"\.Color = RGB\(\d{1,3}, ?\d{1,3}, ?\d{1,3}\)", in_="FormatReport"), has("AddSignOff writes \"Night manager\"", "There is no \"Night manager\" in AddSignOff.", r"\"Night manager\"", in_="AddSignOff"), lacks("\"Depot manager\" is gone", "\"Depot manager\" is still in the code.", "Depot manager")], "solution": EDITED},
            {"type": "code", "title": "Project, part 7: mark the late jobs", "html": "<p>A job is late when it takes <strong>more than 45 minutes</strong>. This macro writes Late or On time in column F and counts the late jobs.</p><ol><li>In the editor, choose <strong>Insert > Module</strong> and paste the code.</li><li>Save the file. Run <strong>MarkLateJobs</strong> on Monday and on Tuesday.</li><li>Type the two numbers from the messages.</li></ol>", "vbacode": late_jobs(), "copy": True, "sheet": typed([("Late jobs on Monday", ""), ("Late jobs on Tuesday", "")]), "hint": "Each day has one job of exactly 45 minutes. It is not late. Count by hand on Monday to check the macro.",
             "checks": [num("B2", late("Monday", 45), "B2 has the number for Monday", "B2 shows {got}. Open the sheet Monday and run the macro again."), num("B3", late("Tuesday", 45), "B3 has the number for Tuesday", "B3 shows {got}. Open the sheet Tuesday and run the macro again.")], "solution": [f"B2: {late('Monday', 45)}", f"B3: {late('Tuesday', 45)}"]},
            {"type": "code", "title": "Project, part 8: a faster promise", "html": "<p>The company now promises to deliver in 40 minutes. A job is late when it takes <strong>more than 40 minutes</strong>.</p><p>Change the limit in the code. Run the macro on both days again, and type the new numbers.</p>", "sheet": typed([("Late jobs on Monday", ""), ("Late jobs on Tuesday", "")]), "hint": "Change only the number 45 in the If line. Keep the sign >.",
             "checks": [num("B2", late("Monday", 40), "B2 has the new number for Monday", "B2 shows {got}. Check that the code has > 40."), num("B3", late("Tuesday", 40), "B3 has the new number for Tuesday", "B3 shows {got}. One job takes exactly 40 minutes. It is not late, so do not use >=.")], "solution": [f"B2: {late('Monday', 40)}", f"B3: {late('Tuesday', 40)}"]},
            {"type": "code", "title": "Project, part 9: a new workbook", "html": "<p>Wednesday's list is in another file.</p><ol><li>Open <strong>Wednesday.xlsx</strong> and save it as <strong>Wednesday.xlsm</strong>.</li><li>Copy the module with <strong>MarkLateJobs</strong> to it.</li><li>Run the macro there. The limit is still <strong>40</strong>.</li><li>Save the file, close it and open it again. Is the macro still there?</li></ol><p>Type the number of late jobs.</p>", "sheet": typed([("Late jobs on Wednesday", "")]), "hint": "Drag the module in Project Explorer. If you see 3, the limit in your code is 45.",
             "checks": [num("B2", late("Wednesday", 40), "B2 has the number for Wednesday", "B2 shows {got}. Run the copy in Wednesday.xlsm, with > 40 in the code.")], "solution": [f"B2: {late('Wednesday', 40)}"]},
        ]}


def main():
    data = {"lessons": [lesson1(), lesson2(), lesson3(), lesson4(), lesson5(), lesson6(), lesson7(), project()]}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
            assert not (st["type"] != "learn" and st.get("remember")), "a Remember box only shows on a learn step"
    (XC / "section-9.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-9.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks", len(T), "cards", len(REM) - 1, "remember")


if __name__ == "__main__":
    main()
