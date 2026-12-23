"""Builds content/excel-expert/section-2.json (Excel Expert, Section 2 Workbooks for a Team). Run: python3 scripts/make_excel_expert_section2.py
Diagrams: section_2() in make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Notes: make_excel_expert_notes2.py.
Practice files: make_excel_expert_practice.py 2 (Lesson 4 uses the sheet "Lesson 4" in the practice file).

All data is original (made-up phone repair desks and street food vans). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026
(claude/excel-expert-section2-proposal.md): do not reword them. Sheet options, solution lines and checks: see the top of js/excel-team.js.
Microsoft support pages (checked 23 Dec 2026): a link to a closed file shows the full path; links made by pointing are absolute; breaking a link cannot be undone;
Calculation Options are Automatic, Partial and Manual, for every open workbook, and the first workbook that opens sets the mode; F9 is for all open workbooks and
Shift + F9 for the active sheet; Allow Edit Ranges works only on an unprotected sheet, and the ranges start to work when the sheet is protected; Version History
needs OneDrive or SharePoint; Edit Anyway turns off Mark as Final; labels for Consolidate must match exactly; no links when the source is on the same sheet."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import sheet, balance  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Source workbook": ("The file that the data comes from.", "Costs.xlsx", None),
    "Destination workbook": ("The file that has the link in it.", "Summary.xlsx", None),
    "Workbook link": ("A formula that reads a cell in another workbook. Its other name is external reference.", "=[Costs.xlsx]June!$B$6", "[Costs.xlsx]June!"),
    "Full path": ("The folders and the file name. Excel shows it when the source is closed.", "'C:\\Team\\[Costs.xlsx]June'!$B$6", "C:\\Team\\[Costs.xlsx]"),
    "Refresh": ("Gets the newest values from the source.", "Data > Workbook Links", None),
    "Break link": ("Changes the link into its value.", "=[Costs.xlsx]June!$B$6 becomes 850", "850"),
    "Automatic": ("Excel works out the answers after every change.", "Formulas > Calculation Options", None),
    "Partial": ("Automatic, but Data Tables wait. Older versions call it Automatic Except for Data Tables.", "Calculation Options > Partial", None),
    "Manual": ("Excel waits until you tell it to calculate.", "Calculation Options > Manual", None),
    "Calculate Now": ("Works out every open workbook.", "F9", None),
    "Calculate Sheet": ("Works out only the sheet you are on.", "Shift + F9", None),
    "Allow Edit Ranges": ("Lets people change some locked cells on a protected sheet.", "Review > Allow Edit Ranges", None),
    "Range title": ("The name you give to the range.", "Harbour", None),
    "Range password": ("Opens only that range.", "One for each team", None),
    "Sheet password": ("Turns off the protection for the whole sheet.", "Only the owner has it", None),
    "Version History": ("A list of earlier copies of your file.", "File > Info > Version History", None),
    "Restore": ("Makes an earlier version the current one.", "Version History > Restore", None),
    "Always Open Read-Only": ("Asks readers to open the file without changing it.", "File > Info > Protect Workbook", None),
    "Mark as Final": ("Tells readers that the file is finished.", "File > Info > Protect Workbook", None),
    "Recover Unsaved Workbooks": ("Finds a file that you closed without saving.", "File > Info > Manage Workbook", None),
    "Consolidate": ("Puts numbers from several ranges into one summary.", "Data > Consolidate", None),
    "By position": ("Combines cells that are in the same place on every sheet.", "B2 + B2 + B2", None),
    "By category": ("Combines rows and columns that have the same labels.", "Drinks + Drinks + Drinks", None),
    "All references": ("The list of ranges to combine.", "Harbour!$A$1:$C$4", None),
    "Create links to source data": ("The summary changes when the source data changes.", "tick box", None),
}
REM = [None,
       "Put the file name in square brackets, then the sheet name, then ! and the cell.",
       "When the source is closed, Excel shows the full path as well.",
       "A link that you make by clicking has $ signs. Remove them before you fill down.",
       "You cannot undo Break Link, so save a copy of the file first.",
       "In Manual, old answers stay on the sheet until you press F9.",
       "The setting changes every open workbook, not only this one.",
       "If an answer does not change, check Formulas > Calculation Options.",
       "Go back to Automatic when you finish.",
       "Set up the ranges first, then protect the sheet.",
       "Leave the cells in the range locked. Anyone can change an unlocked cell.",
       "Give each team its own range password. Keep the sheet password to yourself.",
       "Without a sheet password, anyone can turn the protection off.",
       "Version History works only for files in OneDrive or SharePoint.",
       "Always Open Read-Only asks. It does not stop people editing.",
       "Mark as Final is a message, not a lock.",
       "For real security, use a password to open.",
       "Click an empty cell with space below it and to its right, then open Consolidate.",
       "Same layout on every sheet: use position. Same labels in a different order: use category.",
       "For category, include the labels in each range and tick Top row and Left column.",
       "Labels must match. Drink and Drinks make two rows.",
       "Without Create links to source data, run Consolidate again after a change."]


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- "In Excel" boxes ----------
LINK_BOX = {"mouse": "Open both files. Type =, go to the other file with <strong>View > Switch Windows</strong>, click the cell and press Enter.", "note": "You can also copy the cell, then use <strong>Home > Paste > Paste Link</strong>."}
CLOSED_BOX = {"path": "Data > Queries & Connections > Workbook Links", "note": "When you open a file with links, Excel can ask if you want to update them. Click <strong>Update</strong> only if you trust the source file."}
BREAK_BOX = {"path": "Data > Queries & Connections > Workbook Links > Break all", "note": "Older versions have <strong>Data > Edit Links > Break Link</strong>."}
CALC_BOX = {"path": "Formulas > Calculation > Calculation Options", "win": "F9", "mac": "F9 or Fn + F9", "note": "In Manual, the word <strong>Calculate</strong> at the bottom of the window means that some answers are old. Excel also calculates when you save, unless you turn that off."}
RANGE_BOX = {"path": "Review > Protect > Allow Edit Ranges > New", "note": "Excel asks you to type each password twice. In a company, <strong>Permissions</strong> can let named people edit a range without a password."}
RO_BOX = {"path": "File > Info > Protect Workbook > Always Open Read-Only", "note": "Click it again to turn it off."}
VER_BOX = {"path": "File > Info > Version History", "mac": "File > Browse Version History", "note": "You can also click the file name at the top of the window. On the web, use File > Info."}
CONS_BOX = {"path": "Data > Data Tools > Consolidate", "note": "Click the arrow at the end of the Reference box, drag over the cells on the other sheet, then click <strong>Add</strong>. Excel for the web does not have Consolidate."}
SOURCE_BOX = {"path": "Data > Data Tools > Consolidate > Create links to source data", "note": "Excel then writes formulas and puts the details in groups that you can open and close. It cannot do this when the source and the summary are on the same sheet."}

W3 = {"A": 92, "B": 92, "C": 92}
FAKE = "<p>Use only the practice passwords from this page. Never type a real password here.</p>"


def wb(cells, name, tab, src, new=None, cols=3, rows=6, open_=True, adv=("links",), swidths=None, **kw):
    """A destination workbook with a source workbook beside it."""
    r = max(int(k[1:]) for k in src)
    out = sheet(cells, cols, rows, adv=list(adv), **({"widths": W3, "bold": [k for k in cells if k[0] == "A" or k[1:] == "1"]} | kw),
                other={"name": name, "tab": tab, "cells": src, "cols": 2, "rows": r, "bold": ["A1", "B1", f"A{r}", f"B{r}"], "widths": swidths or {"A": 104, "B": 92}})
    if "links" in adv:
        out["links"] = {"open": open_} | ({"new": new} if new else {})
    return out


def costs(a, b, c, d):
    return {"A1": "Cost", "B1": "Amount", "A2": "Parts", "B2": str(a), "A3": "Rent", "B3": str(b), "A4": "Power", "B4": str(c), "A5": "Phone", "B5": str(d), "A6": "Total", "B6": str(a + b + c + d)}


JUNE = costs(420, 250, 60, 120)          # 850
JUNE2 = {"B3": "300", "B6": "900"}      # the rent goes up
SUM_ = {"A1": "June", "B1": "Amount", "A2": "Sales", "B2": "1400", "A3": "Costs", "A4": "Profit", "B4": "=B2-B3"}
SHORT, LONG = "=[Costs.xlsx]June!$B$6", "='C:\\Team\\[Costs.xlsx]June'!$B$6"
PRICES = {"A1": "Part", "B1": "Price", "A2": "Screen", "B2": "45", "A3": "Battery", "B3": "20", "A4": "Camera", "B4": "35", "A5": "Speaker", "B5": "15"}
PARTS = ["Screen", "Battery", "Camera", "Speaker"]


def uses_link(cell, ref, label=None):
    return chk("uses_link", cell, label or f"{cell} has a link to {ref}", "{got}.", ref=ref)


def mode(is_):
    return fix(chk("calc_mode", "A1", f"Calculation is set to {is_.capitalize()}", "{got}.", is_=is_))


def calculated(cells, rows, label):
    return fix(chk("calculated", cells, label, "{got}.", is_=rows))


def ranges(label, *want):
    return fix(chk("edit_ranges", "A1", label, "{got}.", is_=[{"title": t, "box": b, "pw": p} for t, b, p in want]))


def values(cells, rows, label, **kw):
    return fix(chk("values", cells, label, "{got}.", is_=rows, **kw))


def lessons():
    out = []

    # ---------- Lesson 1: Links to Other Workbooks ----------
    price_link = [f"=[Prices.xlsx]Parts!B{r}" for r in range(2, 6)]
    out.append({
        "id": "links-to-other-workbooks", "title": "Links to Other Workbooks",
        "summary": "Read a cell from another file, refresh the link, and break it when you send the file to someone.",
        "steps": [
            {"type": "learn", "title": "Read a cell in another file",
             "html": "<p>A phone repair desk keeps its costs in one file and its summary in another. You need the total cost in the summary. Do not type the number again. Link to it.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>B3</strong> and type <strong>=</strong>.</li><li>Click the tab <strong>[Costs.xlsx]June</strong> under the grid, then click <strong>B6</strong>.</li><li>Press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("Source workbook"), term("Destination workbook"), term("Workbook link")],
             "image": img("parts-of-a-workbook-link", "The link =[Costs.xlsx]June!$B$6 in three parts: the file in square brackets, the sheet with an exclamation mark, and the cell"),
             "sheet": wb(SUM_, "[Costs.xlsx]June", "Summary.xlsx", JUNE, target=["B3"]),
             "excel": LINK_BOX,
             "after": "<p>B3 shows <strong>850</strong>, and the profit is <strong>550</strong>. When the costs change, the summary can change too.</p>",
             "cheat": [{"code": "=[Costs.xlsx]June!$B$6", "say": "Reads B6 on the June sheet of the file Costs.xlsx"}],
             "remember": rem(1)},
            {"type": "quiz", "ask": "Team.xlsx has the formula =[Hours.xlsx]May!C9. Which file is the source?",
             "options": ["Hours.xlsx", "Team.xlsx", "May", "C9"], "answer": 0, "explain": "The data comes from Hours.xlsx, so it is the source. Team.xlsx has the link, so it is the destination. May is only a sheet."},
            {"type": "learn", "title": "Close the source file",
             "html": "<p>Most of the time, the source file is not open. What happens to the link then?</p><!--term-->"
                     "<ol><li>Click <strong>B3</strong> and read the formula.</li><li>Click <strong>Close Costs.xlsx</strong>. Look at the formula again.</li><li>Click <strong>Open Costs.xlsx</strong> and look once more.</li></ol>",
             "terms": [term("Full path")],
             "image": img("open-or-closed-source", "The same link twice. With the file open, it starts with [Costs.xlsx]. With the file closed, it starts with the folder C:\\Team"),
             "sheet": wb(SUM_ | {"B3": SHORT}, "[Costs.xlsx]June", "Summary.xlsx", JUNE),
             "after": "<p>The answer is still <strong>850</strong>, because Excel remembers the last value. The path tells Excel where to find the file later. If you move or rename the file, the link can stop working.</p>",
             "remember": rem(2)},
            {"type": "learn", "title": "Get the newest values",
             "html": "<p>Costs.xlsx is closed. A colleague opened it on another computer and changed the rent from 250 to 300. Your summary does not know that yet.</p><!--term-->"
                     "<ol><li>Look at B3. It still shows <strong>850</strong>.</li><li>Click <strong>Refresh all</strong>.</li></ol>",
             "terms": [term("Refresh")],
             "sheet": wb(SUM_ | {"B3": LONG}, "[Costs.xlsx]June", "Summary.xlsx", JUNE, new=JUNE2, open_=False),
             "excel": CLOSED_BOX,
             "after": "<p>The costs are <strong>900</strong> now, and the profit is <strong>500</strong>. While the source file is open, you do not need Refresh: Excel shows every change at once.</p>",
             "cheat": [{"code": "Data > Workbook Links > Refresh all", "say": "Gets the newest values from closed files"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The source file is closed. Someone changed a cell in it from 40 to 70. You have not refreshed the link. What does your link show?",
             "options": ["40", "70", "#REF!", "0"], "answer": 0, "explain": "Excel keeps the last value that it read. After Refresh, it shows 70."},
            {"type": "learn", "title": "Watch the $ signs",
             "html": "<p>You want the price of every part from <strong>Prices.xlsx</strong>. You make one link by clicking, then fill it down.</p>"
                     "<ol><li>Click <strong>B2</strong>. Drag down to <strong>B5</strong> and click <strong>Fill down</strong>, or press <kbd>Ctrl</kbd> + <kbd>D</kbd>. Every row shows 45, which is wrong.</li>"
                     "<li>Click <strong>B2</strong> again. In the formula bar, delete the two <strong>$</strong> signs and press <kbd>Enter</kbd>.</li><li>Select <strong>B2:B5</strong> and fill down again.</li></ol>",
             "image": img("dollar-signs-in-a-link", "Fill down with $B$2 gives 45 in every row. Fill down with B2 gives 45, 20 and 35, because the row number changes"),
             "sheet": wb({"A1": "Part", "B1": "Price"} | {f"A{r}": p for r, p in enumerate(PARTS, 2)} | {"B2": "=[Prices.xlsx]Parts!$B$2"}, "[Prices.xlsx]Parts", "Repairs.xlsx", PRICES, adv=["f4"], fill=True, open=["B2", "B3", "B4", "B5"], target=["B2", "B3", "B4", "B5"], bold=["A1", "B1"]),
             "after": "<p>Without the $ signs, the row changes: B2, B3, B4, B5. Each part gets its own price.</p>",
             "remember": rem(3)},
            {"type": "learn", "title": "Break the link",
             "html": "<p>You want to email the summary to your boss, who does not have Costs.xlsx. A broken link keeps the number, but it does not need the other file.</p><!--term-->"
                     "<ol><li>Click <strong>Break all</strong>. Read the warning, then click <strong>Break Links</strong>.</li><li>Click <strong>B3</strong> and look at the formula bar.</li></ol>",
             "terms": [term("Break link")],
             "image": img("break-a-link", "Before, the cell holds a link and shows 850. After Break link, the cell holds only the number 850"),
             "sheet": wb(SUM_ | {"B3": SHORT}, "[Costs.xlsx]June", "Summary.xlsx", JUNE),
             "excel": BREAK_BOX,
             "after": "<p>B3 is a typed number now: <strong>850</strong>. The formula for the profit still works, because it uses only cells in this file.</p>",
             "remember": rem(4)},
            {"type": "fill", "ask": "Complete the link to cell D4 on the sheet Stock in the file Shop.xlsx.",
             "code": ["=[Shop.xlsx][[Stock]][[!]][[D4]]"], "extra": ["Shop", ":", "[D4]"],
             "explain": "The file name in square brackets comes first. Then come the sheet name, an exclamation mark and the cell."},
            {"type": "code", "title": "Your turn: the July summary",
             "html": "<ol><li>In <strong>B3</strong>, make a link to the total cost in <strong>[Costs.xlsx]July</strong>.</li><li>In <strong>B4</strong>, work out the profit: sales minus costs.</li></ol>",
             "sheet": wb({"A1": "July", "B1": "Amount", "A2": "Sales", "B2": "1750", "A3": "Costs", "A4": "Profit"}, "[Costs.xlsx]July", "Summary.xlsx", costs(510, 300, 55, 115), target=["B3", "B4"]),
             "hint": "Type = in B3, click the other tab and click the cell beside Total. For the profit, subtract B3 from B2.",
             "checks": [uses_link("B3", "[Costs.xlsx]July!B6", "B3 has a link to the total in Costs.xlsx"), val("B3", 980), val("B4", 770, True)],
             "solution": ["B3: =[Costs.xlsx]July!$B$6", "B4: =B2-B3"]},
            {"type": "code", "title": "Your turn: price the parts",
             "html": "<p>Fill <strong>C2:C5</strong> with the prices from <strong>[Prices.xlsx]Parts</strong>. The parts are in the same order in both files. Then work out quantity times price in <strong>D2:D5</strong>.</p>",
             "sheet": wb(table(["Part", "Qty", "Price", "Cost"], [[p, q] for p, q in zip(PARTS, ("3", "6", "2", "4"))]), "[Prices.xlsx]Parts", "Repairs.xlsx", PRICES, cols=4, adv=["f4"], fill=True, widths={"A": 80, "B": 56, "C": 72, "D": 72}, bold=["A1", "B1", "C1", "D1"], target=[f"{c}{r}" for r in range(2, 6) for c in "CD"]),
             "hint": "Make the first link by clicking, delete its $ signs, then fill down. D2 is =B2*C2.",
             "checks": [uses_link("C2", "[Prices.xlsx]Parts!B2"), uses_link("C5", "[Prices.xlsx]Parts!B5"), values("C2:C5", [[45], [20], [35], [15]], "Every part has the right price", formula=True), values("D2:D5", [[135], [120], [70], [60]], "Every row has the right cost", formula=True)],
             "solution": [f"C{r}: {f}" for r, f in enumerate(price_link, 2)] + [f"D{r}: =B{r}*C{r}" for r in range(2, 6)]},
            {"type": "code", "title": "Your turn: ready to send",
             "html": "<p>Costs.xlsx is closed, and somebody has changed it. You want to send this summary to a person who does not have that file.</p><ol><li>Get the newest values.</li><li>Then break the link.</li></ol>",
             "sheet": wb(SUM_ | {"B3": LONG}, "[Costs.xlsx]June", "Summary.xlsx", JUNE, new=JUNE2, open_=False),
             "hint": "Use Refresh all first. If you break the link first, the old value stays for ever. Use Reset sheet to start again.",
             "checks": [val("B3", 900, label="B3 has the newest total, 900"), chk("no_formulas", "B3", "B3 has no link any more", "{got}."), val("B4", 500, True)],
             "solution": ["Links: refresh", "Links: break"]},
        ]})

    # ---------- Lesson 2: Calculation Options ----------
    FIX = {"A1": "Repair", "B1": "Jobs", "C1": "Price", "D1": "Income", "A2": "Screens", "B2": "3", "C2": "90", "A3": "Batteries", "B3": "5", "C3": "40", "A4": "Cameras", "B4": "2", "C4": "70"} | {f"D{r}": f"=B{r}*C{r}" for r in (2, 3, 4)}
    WF = {"A": 92, "B": 60, "C": 64, "D": 80}
    HEAD = ["A1", "B1", "C1", "D1"]

    def fixes(cells=None, **kw):
        return sheet(FIX | (cells or {}), 4, 7, **({"adv": ["calc"], "widths": WF, "bold": HEAD, "open": ["B2", "B3", "B4"]} | kw))

    out.append({
        "id": "calculation-options", "title": "Calculation Options",
        "summary": "Choose when Excel works out the answers, and find out why a total does not change.",
        "steps": [
            {"type": "learn", "title": "Tell Excel to wait",
             "html": "<p>Excel normally works out every formula after each change. In a very big workbook, this can make you wait. You can switch it off for a time.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Under <strong>Calculation Options</strong>, choose <strong>Manual</strong>.</li><li>Change <strong>B2</strong> from 3 to <strong>10</strong>. Look at D2 and D5.</li><li>Click <strong>Calculate Now</strong>, or press <kbd>F9</kbd>.</li></ol>",
             "terms": [term("Automatic"), term("Manual"), term("Calculate Now")],
             "image": img("manual-keeps-old-answers", "Three steps in Manual. B2 is 3 and the income is 270. B2 changes to 10, but the income is still 270. After F9, the income is 900"),
             "sheet": fixes({"A5": "Total", "D5": "=SUM(D2:D4)"}, bold=[*HEAD, "A5", "D5"], target=["B2"]),
             "excel": CALC_BOX,
             "after": "<p>D2 stayed at <strong>270</strong> until you calculated. Then it became <strong>900</strong>, and the total went from 610 to <strong>1240</strong>. Under the grid, <strong>Calculate</strong> tells you that some answers are old.</p>",
             "cheat": [{"code": "F9", "say": "Calculate Now: works out every open workbook"}],
             "remember": rem(5)},
            {"type": "quiz", "title": "Predict the result", "ask": "Calculation is set to Manual. A1 holds 4, and B1 holds =A1*5 and shows 20. You change A1 to 6. What does B1 show now?",
             "options": ["20", "30", "0", "#VALUE!"], "answer": 0, "explain": "In Manual, the old answer stays. B1 shows 30 only after you press F9."},
            {"type": "learn", "title": "This sheet, or everything?",
             "html": "<p>There are two ways to calculate. This workbook has two sheets, and it is in Manual.</p><!--term-->"
                     "<ol><li>On the <strong>Desk</strong> sheet, change <strong>B2</strong> from 12 to <strong>20</strong>.</li><li>Click <strong>Calculate Sheet</strong>. B4 changes to 600.</li>"
                     "<li>Go to the <strong>Report</strong> sheet. B2 is still 360.</li><li>Click <strong>Calculate Now</strong>.</li></ol>",
             "terms": [term("Calculate Sheet")],
             "image": img("f9-or-shift-f9", "F9 works out all the sheets in all the open files. Shift + F9 works out only the sheet you are on"),
             "sheet": sheet({"A1": "Desk", "A2": "Repairs", "B2": "12", "A3": "Price", "B3": "30", "A4": "Income", "B4": "=B2*B3"}, 3, 6, adv=["calc"], widths=W3, bold=["A1", "A4", "B4"], open=["B2"], target=["B2"], state={"calc": "manual"},
                            other={"name": "Report", "tab": "Desk", "edit": True, "cells": {"A1": "Report", "A2": "Income", "B2": "=Desk!B4"}, "bold": ["A1"], "widths": W3}),
             "excel": {"path": "Formulas > Calculation > Calculate Sheet", "win": "Shift + F9", "mac": "Shift + F9", "note": "The mode comes from the first workbook that you open. If that file was saved in Manual, the next files are in Manual too."},
             "after": "<p>Calculate Sheet left the Report sheet as it was. Calculate Now worked out both sheets, so the report shows <strong>600</strong>.</p>",
             "cheat": [{"code": "Shift + F9", "say": "Calculate Sheet: works out only this sheet"}],
             "remember": rem(6)},
            {"type": "learn", "title": "The third choice: Partial",
             "html": "<p>There is one more choice in the list.</p><!--term--><p>A <strong>Data Table</strong> here is not an Excel Table. It is a special tool that tries many numbers in one formula, so it can be slow. You will use it in Section 6. Everything else works as in Automatic.</p>",
             "terms": [term("Partial")]},
            {"type": "quiz", "ask": "You open a colleague's file first, and it was saved in Manual. Then you open your own file. How does your file calculate?",
             "options": ["In Manual too", "In Automatic, as always", "Only when you save it", "Not at all, because Excel locks it"], "answer": 0, "explain": "All open workbooks share one setting, and the first file sets it. Look at Calculation Options when your totals do not change."},
            {"type": "learn", "title": "Why is my total wrong?",
             "html": "<p>Someone sent you this file. The formulas look right, but the answers are wrong: 3 \u00d7 90 is not 180.</p>"
                     "<ol><li>Look at the <strong>Calculation Options</strong> list.</li><li>Choose <strong>Automatic</strong> and watch column D.</li></ol>",
             "sheet": fixes(state={"calc": "manual", "old": {"D2": "180", "D3": "160", "D4": "140"}}),
             "after": "<p>Nothing was wrong with the formulas. The file was in Manual, and nobody had calculated it. In Automatic, D2 is <strong>270</strong> and D3 is <strong>200</strong>.</p>",
             "remember": rem(7, 8)},
            {"type": "fill", "ask": "Which key or setting do you need?",
             "code": ["Calculate every open file: [[F9]]", "Calculate only this sheet: [[Shift + F9]]", "Calculate after every change: [[Automatic]]", "Wait until I say so: [[Manual]]"], "extra": ["F4", "Ctrl + E"],
             "explain": "F4 changes the $ signs in a reference, and Ctrl + E is Flash Fill."},
            {"type": "code", "title": "Your turn: three changes, one calculation",
             "html": "<ol><li>Set calculation to <strong>Manual</strong>.</li><li>Change the jobs: Screens <strong>6</strong>, Batteries <strong>9</strong>, Cameras <strong>4</strong>.</li><li>Then calculate <strong>once</strong>. Leave the setting on Manual.</li></ol>",
             "sheet": fixes(target=["B2", "B3", "B4"]),
             "hint": "Choose Manual in the list first. After the third change, press F9 or click Calculate Now.",
             "checks": [mode("manual"), values("B2:B4", [[6], [9], [4]], "The new numbers of jobs are in B2:B4"), calculated("D2:D4", [[540], [360], [280]], "Column D shows the new answers")],
             "solution": ["Calculation manual", "B2: 6", "B3: 9", "B4: 4", "Calculate now"]},
            {"type": "code", "title": "Your turn: a total from old answers",
             "html": "<p>This file is in Manual, and some of its answers are old.</p><ol><li>In <strong>D5</strong>, add up <strong>D2:D4</strong>.</li><li>The total uses the old answers. Make all the answers new.</li></ol>",
             "sheet": fixes({"A5": "Total"}, state={"calc": "manual", "old": {"D2": "180", "D3": "160"}}, bold=[*HEAD, "A5"], open=["D5"], target=["D5"]),
             "hint": "Type =SUM(D2:D4) in D5. It shows 480 at first. Press F9, or choose Automatic.",
             "checks": [val("D5", 610, True, label="D5 has a formula for the total"), calculated("D2:D5", [[270], [200], [140], [610]], "Every answer in column D is up to date")],
             "solution": ["D5: =SUM(D2:D4)", "Calculate now"]},
            {"type": "code", "title": "Find the mistake: the total that never changes",
             "html": "<p>A colleague says: \"I change the jobs, but the income stays the same. The formulas are broken.\" The formulas are fine. Change one setting, so that this never happens again.</p>",
             "sheet": fixes({"A5": "Total", "D5": "=SUM(D2:D4)"}, state={"calc": "manual", "old": {"D2": "90", "D5": "430"}}, bold=[*HEAD, "A5", "D5"]),
             "hint": "Calculate Now helps only once. Look at the Calculation Options list.",
             "checks": [mode("automatic"), calculated("D2:D5", [[270], [200], [140], [610]], "Every answer is up to date")],
             "solution": ["Calculation automatic"]},
        ]})

    # ---------- Lesson 3: Ranges That Others Can Edit ----------
    STOCK = table(["Part", "Central", "Airport", "Mall"], [["Screens", "8", "5", "6"], ["Batteries", "12", "9", "7"], ["Cameras", "4", "3", "5"]])
    WS = {"A": 88, "B": 74, "C": 74, "D": 66}
    CEN, AIR, MALL = {"title": "Central", "box": "B2:B4", "pw": "central1"}, {"title": "Airport", "box": "C2:C4", "pw": "airport1"}, {"title": "Mall", "box": "D2:D4", "pw": "mall1"}
    ALL4 = [f"{c}{r}" for r in range(1, 5) for c in "ABCD"]

    def desks(**kw):
        return sheet(STOCK | kw.pop("more", {}), kw.pop("cols", 4), 6, **({"adv": ["ranges"], "widths": WS, "bold": HEAD, "open": ALL4, "words": ["central1", "airport1", "mall1", "owner1"]} | kw))

    out.append({
        "id": "ranges-that-others-can-edit", "title": "Ranges That Others Can Edit",
        "summary": "Protect a sheet, but let each team change its own cells with its own password.",
        "steps": [
            {"type": "learn", "title": "One sheet, three teams",
             "html": "<p>Three repair desks count their parts in one sheet. Each desk should change only its own column. This sheet is protected already. You work at <strong>Central</strong>, and your password is <strong>central1</strong>.</p><!--term--><!--term-->"
                     f"<ol><li>Click <strong>B2</strong> and type <strong>9</strong>. Excel asks for a password. Type <strong>central1</strong> and click <strong>OK</strong>.</li><li>Type <strong>9</strong> in B2 again. Now it works.</li><li>Try to change <strong>C2</strong> with your password.</li></ol>{FAKE}",
             "terms": [term("Allow Edit Ranges"), term("Range password")],
             "image": img("a-range-for-each-team", "A protected sheet with three coloured columns, Central, Airport and Mall. Each column has its own key. The headings and the parts are locked for everyone"),
             "sheet": desks(state={"prot": True, "spw": "owner1", "ranges": [CEN, AIR, MALL]}),
             "excel": RANGE_BOX,
             "after": "<p>Your password opened only the Central column. C2 needs the password of the Airport desk. The headings and column A are not in any range, so nobody can change them.</p>"},
            {"type": "learn", "title": "Make a range yourself",
             "html": "<p>Now you are the owner of the sheet. It is not protected yet.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>B2:B4</strong> and click <strong>Allow Edit Ranges</strong>.</li><li>Type the title <strong>Central</strong> and the range password <strong>central1</strong>. Click <strong>Add range</strong>.</li>"
                     f"<li>Click <strong>Protect Sheet</strong> in the same box. Type the sheet password <strong>owner1</strong> and click <strong>OK</strong>.</li><li>Try to change B2, then C2.</li></ol>{FAKE}",
             "terms": [term("Range title"), term("Sheet password")],
             "sheet": desks(),
             "excel": RANGE_BOX,
             "after": "<p>B2 asks for the range password. C2 is locked, and no range opens it. The range did nothing before you protected the sheet.</p>",
             "cheat": [{"code": "Review > Allow Edit Ranges > New", "say": "Choose cells that people can change on a protected sheet"}],
             "remember": rem(9, 11)},
            {"type": "quiz", "ask": "The Allow Edit Ranges button is grey, and you cannot click it. Why?",
             "options": ["The sheet is protected already", "The sheet has no formulas", "The file is in OneDrive", "You have not saved the file"], "answer": 0, "explain": "You can set up ranges only while the sheet is not protected. Click Unprotect Sheet, change the ranges, then protect it again."},
            {"type": "learn", "title": "Locked is right",
             "html": "<p>This is a common mistake. Somebody made a range with a password for the Mall desk. But they also <strong>unlocked</strong> the same cells.</p>"
                     "<ol><li>Change <strong>D2</strong> to <strong>1</strong>. Does Excel ask for a password?</li><li>Click <strong>Unprotect Sheet</strong>. Does Excel ask for a password?</li></ol>",
             "image": img("locked-cells-and-ranges", "Two ways. A locked cell in a range asks for the password. An unlocked cell in a range does not ask, so anyone can change it"),
             "sheet": desks(state={"prot": True, "unlocked": ["D2:D4"], "ranges": [MALL]}),
             "after": "<p>Excel did not ask, both times. The cells were unlocked, so the range password had no effect. And the sheet had no password, so you could turn the protection off. To repair the cells, use <strong>Format Cells > Protection</strong> and tick <strong>Locked</strong>.</p>",
             "remember": rem(10, 12)},
            {"type": "quiz", "title": "Predict the result", "ask": "A protected sheet has a range called Team A with a password. Its cells are locked. You type in one of them. What happens?",
             "options": ["Excel asks for the password of Team A", "Excel changes the cell at once", "Excel asks for the sheet password", "Excel unprotects the whole sheet"], "answer": 0, "explain": "The range password opens only that range. The sheet password turns off the protection for the whole sheet, and only the owner needs it."},
            {"type": "fill", "ask": "Put the steps in the right order.",
             "code": ["1. [[Unprotect the sheet]]", "2. [[Add the ranges]]", "3. [[Protect the sheet]]", "4. [[Give each team its password]]"], "extra": ["Unlock all the cells", "Give everyone the sheet password"],
             "explain": "The cells stay locked. Keep the sheet password to yourself, or anyone could change everything."},
            {"type": "code", "title": "Your turn: two desks",
             "html": f"<ol><li>Make a range called <strong>Airport</strong> for <strong>C2:C4</strong>, with the password <strong>airport1</strong>.</li><li>Make a range called <strong>Mall</strong> for <strong>D2:D4</strong>, with the password <strong>mall1</strong>.</li><li>Protect the sheet with the password <strong>owner1</strong>.</li></ol>{FAKE}",
             "sheet": desks(),
             "hint": "Select the cells before you open Allow Edit Ranges. Add both ranges first, then click Protect Sheet.",
             "checks": [ranges("Airport can edit C2:C4 and Mall can edit D2:D4", ("Airport", "C2:C4", "airport1"), ("Mall", "D2:D4", "mall1")), fix(chk("sheet_password", "A1", "The sheet is protected with owner1", "{got}.", is_="owner1"))],
             "solution": ["Edit range C2:C4 as Airport (airport1)", "Edit range D2:D4 as Mall (mall1)", "Protect sheet (owner1)"]},
            {"type": "code", "title": "Your turn: a column for everyone",
             "html": f"<p>Everyone can write a note in column E, without a password. All the other cells must stay locked.</p><ol><li>Make a range called <strong>Notes</strong> for <strong>E2:E4</strong>. Leave its password empty.</li><li>Protect the sheet with the password <strong>owner1</strong>.</li><li>In <strong>E3</strong>, type <strong>Order more</strong>.</li></ol>{FAKE}",
             "sheet": desks(more={"E1": "Note"}, cols=5, widths=WS | {"E": 100}, bold=[*HEAD, "E1"], open=[*ALL4, "E1"], target=["E3"]),
             "hint": "A range without a password is open to all. Only the sheet needs a password here.",
             "checks": [ranges("Notes is for E2:E4 and has no password", ("Notes", "E2:E4", False)), fix(chk("sheet_password", "A1", "The sheet is protected with owner1", "{got}.", is_="owner1")), values("E3:E3", [["Order more"]], "E3 says Order more")],
             "solution": ["Edit range E2:E4 as Notes", "Protect sheet (owner1)", "E3: Order more"]},
            {"type": "code", "title": "Find the mistake: the forgotten row",
             "html": f"<p>The Airport desk (password <strong>airport1</strong>) says: \"We cannot change our cameras.\" The sheet is not protected at the moment, so that you can repair it.</p><ol><li>Find the mistake in the list of ranges. Delete the wrong range and make it again.</li><li>Protect the sheet with <strong>owner1</strong>.</li></ol>{FAKE}",
             "sheet": desks(state={"ranges": [CEN, AIR | {"box": "C2:C3"}]}),
             "hint": "The cameras are in row 4. Which cells does the Airport range have?",
             "checks": [ranges("Airport can edit C2:C4, and Central is as before", ("Central", "B2:B4", "central1"), ("Airport", "C2:C4", "airport1")), fix(chk("sheet_password", "A1", "The sheet is protected with owner1", "{got}.", is_="owner1"))],
             "solution": ["Delete edit range Airport", "Edit range C2:C4 as Airport (airport1)", "Protect sheet (owner1)"]},
        ]})

    # ---------- Lesson 4: Versions and Read-only Files ----------
    NEED = ("<p><strong>What you need:</strong> Excel on a computer. For Version History you also need a Microsoft account with <strong>OneDrive</strong>, or <strong>SharePoint</strong> at work or school. "
            "Our practice sheet cannot do these jobs, so you do them in Excel and type your result here.</p>")

    def answers(cells, target):
        return sheet(cells, 3, 5, widths={"A": 172, "B": 84, "C": 40}, bold=["A1", "B1"], target=target)

    out.append({
        "id": "versions-and-read-only-files", "title": "Versions and Read-only Files",
        "summary": "Go back to an earlier copy of a file, and ask people not to change it. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Go back in time",
             "html": f"{NEED}<p>Somebody deleted half of the shared stock list yesterday. If the file is in OneDrive, Excel has kept earlier copies.</p><!--term--><!--term--><ol><li>Open the file and click <strong>File > Info > Version History</strong>.</li><li>Click a version in the list. It opens as a separate copy, so you can look at it safely.</li><li>Is it the right one? Click <strong>Restore</strong>.</li></ol>",
             "terms": [term("Version History"), term("Restore")],
             "image": img("version-history", "A list of three versions of Stock.xlsx: today 10:40 with half the list gone, yesterday 16:05 with the full list, and Monday 09:12. An arrow shows that Restore brings back the version from yesterday"),
             "excel": VER_BOX,
             "after": "<p>The date and the name beside each version help you to choose. If you need only a few cells, copy them from the old version. Then you do not need to restore the whole file.</p>",
             "cheat": [{"code": "File > Info > Version History", "say": "Shows earlier versions of a file in OneDrive or SharePoint"}],
             "remember": rem(13)},
            {"type": "quiz", "ask": "A file is saved only on the desktop of your computer, not in OneDrive. Which tool will not work?",
             "options": ["Version History", "Mark as Final", "Protect Sheet", "Consolidate"], "answer": 0, "explain": "Version History needs a file in OneDrive or SharePoint. The other tools work with any Excel file."},
            {"type": "learn", "title": "You closed it without saving",
             "html": "<p>What if you click <strong>Don't Save</strong> by mistake? On Windows, there is a second place to look.</p><!--term--><p>Look there soon, because Excel keeps these copies only for a short time. If you find your file, save it at once.</p>",
             "terms": [term("Recover Unsaved Workbooks")],
             "excel": {"path": "File > Info > Manage Workbook > Recover Unsaved Workbooks", "note": "It works only if AutoRecover is on: <strong>File > Options > Save</strong>. On a Mac, Excel opens recovered files by itself after a crash."}},
            {"type": "learn", "title": "Please do not change this",
             "html": "<p>You finished a price list. People should read it, but not change it by accident. There are two polite ways to ask.</p><!--term--><!--term--><p>With <strong>Always Open Read-Only</strong>, Excel asks a question when the file opens. With <strong>Mark as Final</strong>, a yellow bar says that the file is final, and it has an <strong>Edit Anyway</strong> button.</p>",
             "terms": [term("Always Open Read-Only"), term("Mark as Final")],
             "image": img("ask-or-lock", "Three signs. Always Open Read-Only asks a question. Mark as Final shows a message. A password to open is a real lock"),
             "excel": RO_BOX,
             "after": "<p>Neither of them is a lock. To keep people out, use <strong>File > Info > Protect Workbook > Encrypt with Password</strong>, which you met in Excel Advanced. Keep that password safe, because Microsoft cannot find it for you.</p>",
             "remember": rem(14, 15, 16)},
            {"type": "quiz", "ask": "The file has the pay of every worker. Nobody else may read it. What do you use?",
             "options": ["A password to open", "Mark as Final", "Always Open Read-Only", "Protect Sheet"], "answer": 0, "explain": "Only a password to open stops other people from reading the file. The others are for people who may read it but should not change it."},
            {"type": "fill", "ask": "Which tool does each job?",
             "code": ["See how the file was last week: [[Version History]]", "Bring back last week's file: [[Restore]]", "Ask people to only read it: [[Always Open Read-Only]]", "Say that it is finished: [[Mark as Final]]"], "extra": ["Break Link", "Allow Edit Ranges"],
             "explain": "Break Link is for links to other files, and Allow Edit Ranges is for cells on a protected sheet."},
            {"type": "learn", "title": "Get the practice file", "practice": True,
             "html": "<p>Download the practice file. Open the sheet called <strong>Lesson 4</strong>. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>. You need this file for the next two tasks.</p>"},
            {"type": "code", "title": "In Excel: always open read-only",
             "html": "<ol><li>In Excel, click <strong>File > Info > Protect Workbook > Always Open Read-Only</strong>. Save the file and close it.</li><li>Open it again. Excel asks if you want to open it as read-only. Click <strong>Yes</strong>.</li>"
                     "<li>On the <strong>Lesson 4</strong> sheet, change <strong>B2</strong> from 25 to <strong>40</strong>. Look at the total in B5.</li><li>Try to save. Excel asks for a new name, because the file is read-only. Click <strong>Cancel</strong>, then close the file and do not save it.</li></ol><p>Type the total that you saw in <strong>B2</strong> below.</p><p>If the file is in OneDrive, Excel can show a bar with <strong>Edit Anyway</strong> and not ask a question. Do not click it.</p>",
             "sheet": answers({"A1": "What I saw in Excel", "B1": "Result", "A2": "Total with B2 = 40"}, ["B2"]),
             "hint": "The total adds up B2, B3 and B4. You can change cells in a read-only file, but you cannot save over it.",
             "checks": [val("B2", 100, label="The total from Excel is right", fail="That is not the total. It shows {got}. Check that B2 is 40 and that you did not change the other cells.")],
             "solution": ["B2: 100"]},
            {"type": "code", "title": "In Excel: look at an old version",
             "html": "<p>This task needs OneDrive or SharePoint. If you do not have it, open the help under the task and choose <strong>Skip this task</strong>.</p>"
                     "<ol><li>Save the practice file in OneDrive. When Excel asks about read-only, click <strong>No</strong>. Close the file.</li><li>Open it again. On <strong>Lesson 4</strong>, change <strong>B3</strong> from 20 to <strong>50</strong>. Save and close the file.</li>"
                     "<li>Open it once more and go to <strong>File > Info > Version History</strong>.</li><li>Open the older version. Look at the total in both versions.</li></ol><p>Type both totals below.</p>",
             "sheet": answers({"A1": "Version", "B1": "Total", "A2": "The newest version", "A3": "The older version"}, ["B2", "B3"]),
             "hint": "Is there no older version yet? Wait a few minutes, make one more small change in an empty cell, and save again.",
             "checks": [val("B2", 115, label="The newest total is right", fail="That is not the newest total. It shows {got}. Check that B3 is 50 and B2 is 25."), val("B3", 85, label="The older total is right", fail="That is not the older total. It shows {got}. In the older version, B2 is 25 and B3 is 20.")],
             "solution": ["B2: 115", "B3: 85"]},
        ]})

    # ---------- Lesson 5: Consolidate ----------
    C = {"adv": ["consol"]}
    WC = {"A": 96, "B": 84, "C": 84}

    def src(name, rows, head=("Part", "Sold", "Income")):
        return {"name": name, "cells": table(list(head)[:len(rows[0])], rows), "bold": ["A1", "B1", "C1"][:len(rows[0])], "widths": WC}

    same = [src(n, [["Screens", a], ["Batteries", b], ["Cameras", c]]) for n, a, b, c in (("Central", "5", "8", "2"), ("Airport", "3", "6", "1"), ("Mall", "4", "2", "3"))]
    mixed = [src("Central", [["Screens", "5", "450"], ["Batteries", "8", "320"]]), src("Airport", [["Batteries", "6", "240"], ["Cameras", "2", "140"], ["Screens", "3", "270"]])]
    odd = [mixed[0], src("Airport", [["Battery", "6", "240"], ["Cameras", "2", "140"], ["Screens", "3", "270"]])]
    stars = [src(n, [["Speed", a], ["Price", b], ["Staff", c]], ("Question", "Score")) for n, a, b, c in (("Central", "4", "3", "5"), ("Airport", "5", "2", "4"), ("Mall", "3", "4", "3"))]
    hours = [src("Week 1", [["Ola", "12", "3"], ["Raj", "20", "4"]], ("Name", "Hours", "Late")), src("Week 2", [["Raj", "18", "1"], ["Mei", "15", "2"], ["Ola", "10", "5"]], ("Name", "Hours", "Late")), src("Week 3", [["Mei", "14", "3"], ["Ola", "16", "2"]], ("Name", "Hours", "Late"))]
    out.append({
        "id": "consolidate", "title": "Consolidate",
        "summary": "Bring the numbers from several sheets into one summary, without writing a formula.",
        "steps": [
            {"type": "learn", "title": "Same layout: by position",
             "html": "<p>Each repair desk filled in the same form, on its own sheet. You want one total for each part. The three sheets are under the grid.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>B2</strong> on the summary, then click <strong>Consolidate</strong>.</li><li>In the box, on the <strong>Central</strong> sheet, drag over <strong>B2:B4</strong>. Click <strong>Add</strong>.</li>"
                     "<li>Do the same on <strong>Airport</strong> and <strong>Mall</strong>.</li><li>Leave the two label boxes empty and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Consolidate"), term("By position"), term("All references")],
             "image": img("consolidate-by-position", "Three sheets on top of each other. B2 on every sheet goes into B2 of the summary: 5 + 3 + 4 = 12"),
             "sheet": sheet({"A1": "Part", "B1": "All desks", "A2": "Screens", "A3": "Batteries", "A4": "Cameras"}, 3, 6, widths=WC, bold=["A1", "B1"], target=["B2", "B3", "B4"], sources=same, **C),
             "excel": CONS_BOX,
             "after": "<p>Excel added the cells in the same place: 5 + 3 + 4 = <strong>12</strong> screens. It did not look at the names of the parts.</p>",
             "cheat": [{"code": "Data > Consolidate", "say": "Combines ranges from several sheets into one summary"}],
             "remember": rem(17)},
            {"type": "quiz", "ask": "You consolidate by position. On one sheet, the first two rows are in a different order. What happens?",
             "options": ["Excel adds up numbers that do not belong together", "Excel puts the rows in the right order first", "Excel shows an error in both rows", "Excel leaves that sheet out"], "answer": 0, "explain": "By position, Excel looks only at the place of each cell. It gives no warning, so the wrong totals are easy to miss."},
            {"type": "learn", "title": "Different order: by category",
             "html": "<p>These two desks wrote their parts in a different order, and only one desk has cameras. Excel can use the <strong>labels</strong> to match them.</p><!--term-->"
                     "<ol><li>Click <strong>A1</strong> on the empty sheet, then click <strong>Consolidate</strong>.</li><li>On <strong>Central</strong>, drag over the whole list, <strong>A1:C3</strong>, with its labels. Click <strong>Add</strong>.</li>"
                     "<li>On <strong>Airport</strong>, drag over <strong>A1:C4</strong>. Click <strong>Add</strong>.</li><li>Tick <strong>Top row</strong> and <strong>Left column</strong>. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("By category")],
             "image": img("consolidate-by-category", "Two lists in a different order. Lines join the same labels, so Batteries 8 and Batteries 6 give 14 in the summary"),
             "sheet": sheet({}, 3, 6, widths=WC, target=["A1"], sources=mixed, **C),
             "excel": CONS_BOX,
             "after": "<p>Excel found Batteries on both sheets: 8 + 6 = <strong>14</strong>. Cameras are on one sheet only, so they have one number. The top left cell stays empty. In Excel, the rows can be in another order.</p>",
             "remember": rem(18, 19)},
            {"type": "learn", "title": "One letter can spoil it",
             "html": "<p>Here one desk wrote <strong>Batteries</strong> and the other desk wrote <strong>Battery</strong>.</p><ol><li>Consolidate <strong>Central A1:C3</strong> and <strong>Airport A1:C4</strong> at <strong>A1</strong>, with both label boxes ticked.</li><li>How many battery rows are there?</li></ol>",
             "image": img("labels-must-match", "Batteries and Batteries make one row with 14. Batteries and Battery make two rows, with 8 and 6"),
             "sheet": sheet({}, 3, 7, widths=WC, target=["A1"], sources=odd, **C),
             "after": "<p>There are two rows, with 8 and 6. For Excel, these are different labels. Correct the label on the source sheet, then consolidate again.</p>",
             "remember": rem(20)},
            {"type": "quiz", "title": "Predict the result", "ask": "You consolidate two lists by category. One has Tea and Milk. The other has Milk, Juice and Tea. How many rows of data does the summary have?",
             "options": ["3", "5", "2", "6"], "answer": 0, "explain": "Tea and Milk are in both lists, so they join. Juice has its own row. That makes three rows."},
            {"type": "learn", "title": "Values, or links?",
             "html": "<p>The summary that you made holds typed numbers. If a desk changes its sheet tomorrow, your summary will not change. In Excel, there is one more tick box for this.</p><!--term--><p>Our practice sheet does not have this box. Try it in Excel with the practice file at the end of this section.</p>",
             "terms": [term("Create links to source data")],
             "excel": SOURCE_BOX,
             "remember": rem(21)},
            {"type": "fill", "ask": "Position or category?",
             "code": ["Every sheet has the same form: [[position]]", "The rows are in a different order: [[category]]", "You select only the numbers: [[position]]", "You tick Top row and Left column: [[category]]"], "extra": [],
             "explain": "By position, only the place counts. By category, the labels count, so they must be in the ranges."},
            {"type": "code", "title": "Your turn: the average score",
             "html": "<p>Customers gave each desk a score from 1 to 5. The three sheets have the same layout.</p><p>In <strong>B2:B4</strong>, show the <strong>average</strong> score for each question. Use Consolidate.</p>",
             "sheet": sheet({"A1": "Question", "B1": "Average", "A2": "Speed", "A3": "Price", "A4": "Staff"}, 3, 6, widths=WC, bold=["A1", "B1"], target=["B2", "B3", "B4"], sources=stars, **C),
             "hint": "Click B2 first. Change the function from Sum to Average. Add B2:B4 from each sheet, and leave the label boxes empty.",
             "checks": [values("B2:B4", [[4], [3], [4]], "Each question has its average score")],
             "solution": ["Consolidate to B2: Average of Central!B2:B4, Airport!B2:B4, Mall!B2:B4"]},
            {"type": "code", "title": "Your turn: hours at the desk",
             "html": "<p>Three week sheets show the hours of each worker and how many times they were late. The names are in a different order each week.</p><p>Starting at <strong>A1</strong>, make one summary with the <strong>sum</strong> for each person.</p>",
             "sheet": sheet({}, 3, 7, widths=WC, target=["A1"], sources=hours, **C),
             "hint": "Use the labels: include row 1 and column A in each range, and tick both boxes. The lists do not all have the same number of rows.",
             "checks": [fix(chk("consolidated", "A1", "Every person has the right totals", "{got}.", cols=["Hours", "Late"], rows={"Ola": [38, 10], "Raj": [38, 5], "Mei": [29, 5]}))],
             "solution": ["Consolidate to A1: Sum of 'Week 1'!A1:C3, 'Week 2'!A1:C4, 'Week 3'!A1:C3; top row, left column"]},
            {"type": "code", "title": "Find the mistake: too few batteries",
             "html": "<p>This summary should show how many parts <strong>all three</strong> desks sold. The numbers are much too small. Compare them with the sheets, then make the summary again at <strong>B2</strong>.</p>",
             "sheet": sheet({"A1": "Part", "B1": "All desks", "A2": "Screens", "B2": "3", "A3": "Batteries", "B3": "3", "A4": "Cameras", "B4": "3"}, 3, 6, widths=WC, bold=["A1", "B1"], open=["B2", "B3", "B4"], sources=same, **C),
             "hint": "Every answer is 3, and there are three sheets. Which function counts instead of adding?",
             "checks": [values("B2:B4", [[12], [16], [6]], "Each part has the right total")],
             "solution": ["Consolidate to B2: Sum of Central!B2:B4, Airport!B2:B4, Mall!B2:B4"]},
        ]})

    # ---------- Lesson 6: Quiz and project ----------
    out.append({
        "id": "street-food-vans", "title": "Quiz and Project: Street Food Vans",
        "summary": "Check the whole section with a quiz, then build a weekend summary for three food vans.",
        "steps": [
            {"type": "learn", "title": "Section 2 in a nutshell",
             "html": "<ul><li>A <strong>workbook link</strong> reads a cell in another file. <strong>Refresh</strong> brings new values, and <strong>Break link</strong> keeps only the value.</li><li>In <strong>Manual</strong>, answers wait for <strong>F9</strong>. The setting is for all open files.</li>"
                     "<li><strong>Allow Edit Ranges</strong> gives each team its own cells on a protected sheet.</li><li><strong>Version History</strong> brings back an earlier file. <strong>Read-only</strong> and <strong>Final</strong> only ask.</li><li><strong>Consolidate</strong> combines sheets by position or by category.</li></ul>"},
            {"type": "quiz", "ask": "Which formula reads C3 on the sheet Trips in the file Vans.xlsx?",
             "options": ["=[Vans.xlsx]Trips!C3", "=Vans.xlsx[Trips]C3", "=[Trips]Vans.xlsx!C3", "=Trips![Vans.xlsx]C3"], "answer": 0, "explain": "The file goes first, in square brackets. Then come the sheet, an exclamation mark and the cell."},
            {"type": "quiz", "ask": "You break a link that shows 320. What does the cell hold after that?",
             "options": ["The number 320", "Nothing", "#REF!", "The same formula"], "answer": 0, "explain": "The formula becomes its value. The cell does not change any more when the source file changes."},
            {"type": "quiz", "ask": "Your totals stay the same after you change the numbers. What do you check first?",
             "options": ["Calculation Options", "Version History", "Mark as Final", "Number Format"], "answer": 0, "explain": "Excel is probably in Manual. Press F9 for new answers, or go back to Automatic."},
            {"type": "quiz", "ask": "Who should know the sheet password of a shared sheet?",
             "options": ["Only the owner", "Every team", "Each person who opens the file", "Nobody, because it is not needed"], "answer": 0, "explain": "The sheet password turns off all the protection. The teams need only the password of their own range."},
            {"type": "quiz", "ask": "You want to read last Tuesday's copy of a file in OneDrive. Where do you look?",
             "options": ["Version History", "Workbook Links", "Allow Edit Ranges", "Consolidate"], "answer": 0, "explain": "Version History lists earlier versions with their dates. You can open one without changing the current file."},
            {"type": "quiz", "ask": "Four shops have the same products in a different order. How do you consolidate their sheets?",
             "options": ["By category, with the labels in the ranges", "By position, with only the numbers", "By category, with only the numbers", "By position, in Manual calculation"], "answer": 0, "explain": "When the order is different, Excel needs the labels to match the rows."},
            {"type": "code", "title": "Project, part 1: one summary for three vans",
             "html": "<p><strong>Street Food Vans.</strong> Three vans sold food at a weekend festival. Each driver filled in a sheet, but the items are in a different order.</p><p>Starting at <strong>A1</strong>, combine <strong>Harbour</strong>, <strong>Park</strong> and <strong>Station</strong> into one summary with the sum of Sold and Takings.</p>",
             "sheet": sheet({}, 3, 7, widths=WC, target=["A1"], sources=[van(n) for n in VANS], **C),
             "hint": "Use category. Each list is A1:C4, and both label boxes need a tick.",
             "checks": [fix(chk("consolidated", "A1", "Every item has the right number sold and takings", "{got}.", cols=["Sold", "Takings"], rows=TOTAL))],
             "solution": ["Consolidate to A1: Sum of Harbour!A1:C4, Park!A1:C4, Station!A1:C4; top row, left column"]},
            {"type": "code", "title": "Project, part 2: the profit",
             "html": "<p>The costs of the weekend are in another file, <strong>Costs.xlsx</strong>.</p><ol><li>In <strong>B2</strong>, make a link to the total cost in <strong>[Costs.xlsx]June</strong>.</li><li>In <strong>B3</strong>, work out the profit: takings minus costs.</li></ol>",
             "sheet": wb({"A1": "Takings", "B1": "1650", "A2": "Costs", "A3": "Profit"}, "[Costs.xlsx]June", "Vans.xlsx", VAN_COSTS, target=["B2", "B3"], bold=["A1", "A2", "A3"]),
             "hint": "The total is in B6 of the June sheet. The profit is B1 minus B2.",
             "checks": [uses_link("B2", "[Costs.xlsx]June!B6", "B2 has a link to the total in Costs.xlsx"), val("B2", 850), val("B3", 800, True)],
             "solution": ["B2: =[Costs.xlsx]June!$B$6", "B3: =B1-B2"]},
            {"type": "code", "title": "Project, part 3: a new savings rate",
             "html": "<p>The team saves a part of the profit. This file is in <strong>Manual</strong>.</p><ol><li>Change the savings rate in <strong>B2</strong> to <strong>15%</strong>. The savings stay at 80.</li><li>Press <kbd>F9</kbd> or click <strong>Calculate Now</strong>. Now they are 120.</li><li>Set calculation back to <strong>Automatic</strong> for the next person.</li></ol>",
             "sheet": sheet({"A1": "Profit", "B1": "800", "A2": "Savings rate", "B2": "10%", "A3": "Savings", "B3": "=B1*B2"}, 3, 6, adv=["calc"], widths={"A": 112, "B": 92, "C": 60}, bold=["A1", "A2", "A3"], open=["B2"], target=["B2"], state={"calc": "manual"}),
             "hint": "Type 15% with the percent sign. The Calculation Options list is above the sheet.",
             "checks": [val("B2", 0.15, label="The savings rate is 15%", fail="The savings rate should be 15%. The cell holds {got}."), calculated("B3", [[120]], "The savings show 120"), mode("automatic")],
             "solution": ["B2: 15%", "Calculate now", "Calculation automatic"]},
            {"type": "code", "title": "Project, part 4: a plan for next weekend",
             "html": f"<p>Each van plans how much to take next weekend. Give every van its own column.</p><ul><li><strong>Harbour</strong>: B2:B5, password <strong>harbour1</strong></li><li><strong>Park</strong>: C2:C5, password <strong>park1</strong></li><li><strong>Station</strong>: D2:D5, password <strong>station1</strong></li></ul><p>Then protect the sheet with the password <strong>owner1</strong>.</p>{FAKE}",
             "sheet": sheet(PLAN, 4, 7, adv=["ranges"], widths=PLAN_W, bold=HEAD, open=[f"{c}{r}" for r in range(1, 6) for c in "ABCD"], words=["harbour1", "park1", "station1", "owner1"]),
             "hint": "Select B2:B5, open Allow Edit Ranges and add the first range. Do the same for the other two before you protect the sheet.",
             "checks": [ranges("Each van has its own range and password", *PLAN_R), fix(chk("sheet_password", "A1", "The sheet is protected with owner1", "{got}.", is_="owner1"))],
             "solution": [f"Edit range {b} as {t} ({p})" for t, b, p in PLAN_R] + ["Protect sheet (owner1)"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file and <strong>Costs.xlsx</strong> below. Save them in the same folder and open both. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the whole project again in Excel.</li>"
                     "<li>At the end, set <strong>Always Open Read-Only</strong>, save the file and compare it with the model answer.</li></ol>"},
        ]})
    return out


# ---------- The project: Street Food Vans (also used by the practice files) ----------
VANS = {"Harbour": [["Wraps", "40", "240"], ["Noodles", "32", "240"], ["Drinks", "60", "120"]],
        "Park": [["Drinks", "75", "150"], ["Wraps", "35", "210"], ["Cakes", "30", "90"]],
        "Station": [["Noodles", "28", "210"], ["Drinks", "45", "90"], ["Wraps", "50", "300"]]}
TOTAL = {"Wraps": [125, 750], "Noodles": [60, 450], "Drinks": [180, 360], "Cakes": [30, 90]}
PRICE = {"Wraps": 6, "Noodles": 7.5, "Drinks": 2, "Cakes": 3}
VAN_COSTS = {"A1": "Cost", "B1": "Amount", "A2": "Food", "B2": "520", "A3": "Fuel", "B3": "90", "A4": "Pitch fees", "B4": "240", "A6": "Total", "B6": "850"}
PLAN = {"A1": "Item", "B1": "Harbour", "C1": "Park", "D1": "Station", "A2": "Wraps", "B2": "45", "C2": "40", "D2": "50", "A3": "Noodles", "B3": "35", "C3": "0", "D3": "30", "A4": "Drinks", "B4": "60", "C4": "80", "D4": "50", "A5": "Cakes", "B5": "0", "C5": "35", "D5": "0"}
PLAN_W = {"A": 80, "B": 80, "C": 64, "D": 76}
PLAN_R = [("Harbour", "B2:B5", "harbour1"), ("Park", "C2:C5", "park1"), ("Station", "D2:D5", "station1")]
for rows in VANS.values():
    assert all(int(n) * PRICE[i] == int(t) for i, n, t in rows)
for item, (n, t) in TOTAL.items():
    assert n == sum(int(r[1]) for v in VANS.values() for r in v if r[0] == item) and t == n * PRICE[item]


def van(name):
    return {"name": name, "cells": table(["Item", "Sold", "Takings"], VANS[name]), "bold": ["A1", "B1", "C1"], "widths": {"A": 96, "B": 84, "C": 84}}


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-2.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
