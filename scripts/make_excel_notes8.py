"""Builds content/excel-course/notes-8.json (Excel Basic, Section 8 notes). Run: python3 scripts/make_excel_notes8.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section8.py. All numbers are made up.
Formula tasks show their solution as a table of what is typed; rule tasks show a locked sheet with the colours (generate.py, pc_sheet_solution).
Each practice task keeps the solution lines it was made from in OPS, and the build checks that the engine (js/excel-course.js) turns the
starter into exactly the solution's cells and rules (see check_with_engine)."""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402
from make_excel_section8 import (T, REM, IF_BOX, COUNTIF_BOX, SUMIF_BOX, CF_BOX, sheet as lesson_sheet, rule, fill_col, col,  # noqa: E402
                                 STOCK, STOCK_IF, RESULTS, SALES, SHELF, W3, WSALES, WSHELF)

ROOT = Path(__file__).resolve().parent.parent
IMG = {
    "signs": img("comparison-signs", "The six comparison signs with what they mean: = equal to, <> not equal to, > greater than, < less than, >= greater than or equal to, and <= less than or equal to. Beside them, the formula =B2>=50 with B2 holding 72 gives TRUE, and with B2 holding 45 gives FALSE"),
    "ifparts": img("if-parts", "The formula =IF(B2<5,\"Reorder\",\"OK\") with its three parts labelled: B2<5 is the logical test, \"Reorder\" is the value if true and \"OK\" is the value if false. The two commas between the parts are marked"),
    "count": img("countif-count", "A results table with Pass or Try again in column C. The three Pass cells are ticked, and an arrow leads from them to =COUNTIF(C2:C6,\"Pass\"), which shows 3"),
    "crit": img("countif-criteria", "Four COUNTIF criteria and what each one counts. \"Pass\" counts cells that say Pass. \">=50\" counts numbers of 50 or more. \"<>Art\" counts cells that do not say Art. The number 10 counts cells equal to 10. The signs and words are inside quotes"),
    "sumif": img("sumif-total", "A sales table with the types Snacks and Drinks in column B and the number sold in column C. The Snacks rows are shaded. Arrows from their numbers, 12, 15 and 9, lead to =SUMIF(B2:B6,\"Snacks\",C2:C6), which shows 36"),
    "many": img("countif-vs-sumif", "The same sales table used twice. =COUNTIF(B2:B6,\"Snacks\") answers how many: 3 rows. =SUMIF(B2:B6,\"Snacks\",C2:C6) answers how much: 36 sold"),
    "rules": img("highlight-cells-rules", "The Home tab with the Conditional Formatting menu open at Highlight Cells Rules, which lists Greater Than, Less Than and Equal To. Beside it, the Less Than box says Format cells that are LESS THAN 5 with Light Red Fill with Dark Red Text. Under it, a stock column where 3, 0 and 4 are coloured light red"),
    "clear": img("equal-to-and-clear", "A results column with an Equal To rule: Pass cells green and Try again cells yellow. Beside it, the Clear Rules menu with Clear Rules from Selected Cells and Clear Rules from Entire Sheet. A warning note shows a heading turned red by a Greater Than rule, because text counts as greater than any number"),
}
OPS = {}   # practice title -> the solution lines it was made from (checked against the engine, not written to the JSON)


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def task(level, title, text, cells, cols, rows, ops, explain, widths=None, target=(), fill=False, cond_=False, start_cf=None, sol_cf=None, fmt_=None):
    """A practice task. The solution's cells are the starter's with the solution's cell lines typed in; sol_cf: the rules it ends with."""
    OPS[title] = "\n".join(ops)
    starter = lesson_sheet(cells, cols, rows, target=target, widths=widths, fill=fill, cond_=cond_, cf=start_cf, fmt_=fmt_)
    typed = dict(cells)
    for line in ops:
        m = re.match(r"^([A-Z]{1,3}\d+): (.*)$", line)
        if m:
            typed[m.group(1)] = m.group(2)
    sol = {"cells": typed, "cols": cols, "rows": rows, "fmt": fmt_ if fmt_ is not None else bold_head(cols)}
    if sol_cf:
        sol["cf"] = sol_cf
    if widths:
        sol["widths"] = widths
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": sol, "explain": explain}


def lines(cells):
    return [f"{k}: {v}" for k, v in cells.items()]


AGES = table(["Name", "Age"], [["Sam", 17], ["Tia", 18], ["Uma", 21], ["Vic", 15]])
TEMPS = table(["Day", "Max (\u00b0C)"], [["Mon", 24], ["Tue", 31], ["Wed", 28], ["Thu", 33]])
POINTS = table(["Name", "Points"], [["Ana", 120], ["Ben", 95], ["Cai", 100], ["Dee", 60]])
RSVP = table(["Name", "Coming?"], [["Ana", "Yes"], ["Ben", "No"], ["Cai", "Yes"], ["Dee", "Yes"], ["Eli", "No"]])
MARKS = table(["Name", "Mark"], [["Ana", 85], ["Ben", 62], ["Cai", 91], ["Dee", 80], ["Eli", 74], ["Fay", 88]])
TEAMS = table(["Name", "Team"], [["Ana", "Red"], ["Ben", "Blue"], ["Cai", "Red"], ["Dee", "Green"], ["Eli", "Blue"], ["Fay", "Red"]])
CAKES = table(["Seller", "Cake", "Sold"], [["Ana", "Lemon", 6], ["Ben", "Chocolate", 9], ["Ana", "Chocolate", 4], ["Cai", "Lemon", 7], ["Ben", "Lemon", 5]])
BILLS = table(["Bill", "Cost ($)"], [["Phone", 18], ["Internet", 35], ["Music", 11], ["Gym", 42], ["Bus pass", 25]])
QUIZ = table(["Name", "Score"], [["Ana", 64], ["Ben", 38], ["Cai", 47], ["Dee", 81], ["Eli", 55]])
LATE = table(["Name", "Day", "Arrived"], [["Ana", "Mon", "On time"], ["Ben", "Mon", "Late"], ["Cai", "Tue", "On time"], ["Dee", "Tue", "Late"], ["Eli", "Wed", "On time"]])
STEPS = table(["Day", "Steps"], [["Mon", 6200], ["Tue", 11500], ["Wed", 8400], ["Thu", 12300], ["Fri", 9900]])
W2 = {"A": 84, "B": 90}
WN = {"A": 84, "B": 90, "C": 96}

CONCEPTS = [
    {"id": "comparisons-and-if", "lesson": "the-if-function", "title": "Comparisons and IF",
     "intro": "<p>A <strong>comparison</strong> such as =B2&gt;=50 asks a question and gives <strong>TRUE</strong> or <strong>FALSE</strong>. "
              "The <strong>IF function</strong> turns that answer into words or numbers: its <strong>logical test</strong> decides whether it shows the "
              "<strong>value if true</strong> or the <strong>value if false</strong>.</p>",
     "terms": terms("Comparison", "TRUE and FALSE", "Equal to (=)", "Greater than (>)", "Less than (<)",
                    "Greater than or equal to (>=)", "Less than or equal to (<=)", "Not equal to (<>)", "IF function", "Logical test", "Value if true / Value if false"),
     "steps": ["Decide the question, such as \u201cis the stock less than 5?\u201d, and write it as a comparison: B2<5.",
               "Type =IF( then the comparison, a comma, the answer for TRUE, a comma, and the answer for FALSE. Close the bracket.",
               "Put text answers in quotes, such as \"Reorder\". Leave numbers without quotes.",
               "Press Enter, then fill the formula down to test every row."],
     "images": [IMG["signs"], IMG["ifparts"]],
     "example": {"excel": IF_BOX, "title": "Stock status",
                 "intro": "<p>Change a stock number in column B and watch column C.</p>",
                 "sheet": lesson_sheet({**STOCK, "C1": "Status", **STOCK_IF}, 3, 6, open_=col("B", 2, 6), widths={"A": 70, "B": 70, "C": 90}),
                 "explain": ["Each row's IF tests its own stock: B2, B3, B4 and so on.", "Fewer than 5 shows Reorder; 5 or more shows OK.", "The answers change as soon as a number changes."]},
     "mistakes": [{"wrong": "=IF(B2<5,Reorder,OK)", "why": "Words without quotes look like names, so Excel shows #NAME?.", "right": "=IF(B2<5,\"Reorder\",\"OK\")"},
                  {"wrong": "=B2>50 for \u201c50 or more\u201d", "why": "50 itself gives FALSE, because 50 is not greater than 50.", "right": "=B2>=50"},
                  {"wrong": "=IF(B2>=30,\"0\",\"5\")", "why": "The quotes make 0 and 5 text, so they cannot be added up later.", "right": "=IF(B2>=30,0,5)"}],
     "practice": [
         task("Easy", "18 or over?", "<p>In <strong>C2:C5</strong>, show TRUE when the age is <strong>18 or more</strong>. Type it in C2 and fill it down.</p>",
              {**AGES, "C1": "18 or over?"}, 3, 5, lines(fill_col("C", 2, 5, "=B{r}>=18")),
              "<p>=B2&gt;=18 gives FALSE, TRUE, TRUE, FALSE. Tia is exactly 18, and &gt;= counts her.</p>", widths=WN, target=col("C", 2, 5), fill=True),
         task("Medium", "Hot days", "<p>In <strong>C2:C5</strong>, use IF to show <strong>Hot</strong> when the temperature is more than 30, and <strong>OK</strong> when it is not.</p>",
              {**TEMPS, "C1": "Hot?"}, 3, 5, lines(fill_col("C", 2, 5, '=IF(B{r}>30,"Hot","OK")')),
              "<p>=IF(B2&gt;30,\"Hot\",\"OK\") shows OK, Hot, OK, Hot. The words are in quotes.</p>", widths=WN, target=col("C", 2, 5), fill=True),
         task("Challenge", "Bonus points", "<p>Players with <strong>100 points or more</strong> get a bonus of <strong>10</strong>; the others get <strong>0</strong>. Show the bonus as a number in <strong>C2:C5</strong>.</p>",
              {**POINTS, "C1": "Bonus"}, 3, 5, lines(fill_col("C", 2, 5, "=IF(B{r}>=100,10,0)")),
              "<p>=IF(B2&gt;=100,10,0) shows 10, 0, 10, 0. The answers are numbers, so they have no quotes and can be added up later.</p>", widths=WN, target=col("C", 2, 5), fill=True),
     ],
     "remember": REM[1][:1] + REM[2][:3]},
    {"id": "countif", "lesson": "countif", "title": "COUNTIF",
     "intro": "<p><strong>COUNTIF</strong> counts the cells in a range that meet a condition, the <strong>criteria</strong>. "
              "The criteria can be text, such as \"Pass\", or a comparison in quotes, such as \"&gt;=50\".</p>",
     "terms": terms("COUNTIF", "Criteria"),
     "steps": ["Pick the range to look in, such as C2:C6.",
               "Decide what to look for: a word, a number or a comparison.",
               "Type =COUNTIF(range, criteria), with text and comparisons in quotes.",
               "Check the answer by counting the matching cells yourself."],
     "images": [IMG["count"], IMG["crit"]],
     "example": {"excel": COUNTIF_BOX, "title": "How many passed",
                 "intro": "<p>Change a result in column C to Pass or Try again and watch B8.</p>",
                 "sheet": lesson_sheet({**RESULTS, "A8": "Passed", "B8": '=COUNTIF(C2:C6,"Pass")'}, 3, 8, open_=col("C", 2, 6), widths=W3,
                                       fmt_={**bold_head(3), "A8": {"b": True}}),
                 "explain": ["COUNTIF looks at C2:C6 only.", "It counts the cells that say Pass, with any capitals.", "It counts again whenever a result changes."]},
     "mistakes": [{"wrong": "=COUNTIF(B2:B6,>=50)", "why": "Excel will not accept a comparison without quotes.", "right": "=COUNTIF(B2:B6,\">=50\")"},
                  {"wrong": "=COUNTA(C2:C6) to count the passes", "why": "COUNTA counts every cell that is not empty.", "right": "=COUNTIF(C2:C6,\"Pass\")"},
                  {"wrong": "=COUNT(C2:C6) to count words", "why": "COUNT counts only numbers, so it shows 0.", "right": "Use COUNTIF with the word as the criteria"}],
     "practice": [
         task("Easy", "Party replies", "<p>In <strong>B8</strong>, count how many replied <strong>Yes</strong>.</p>",
              {**RSVP, "A8": "Coming"}, 2, 8, ['B8: =COUNTIF(B2:B6,"Yes")'], "<p>=COUNTIF(B2:B6,\"Yes\") shows 3.</p>", widths=W2, target=["B8"],
              fmt_={**bold_head(2), "A8": {"b": True}}),
         task("Medium", "Marks over 80", "<p>In <strong>B9</strong>, count the marks that are <strong>more than 80</strong>.</p>",
              {**MARKS, "A9": "Over 80"}, 2, 9, ['B9: =COUNTIF(B2:B7,">80")'],
              "<p>=COUNTIF(B2:B7,\"&gt;80\") shows 3: 85, 91 and 88. Dee's 80 is not more than 80.</p>", widths=W2, target=["B9"], fmt_={**bold_head(2), "A9": {"b": True}}),
         task("Challenge", "Not in the Red team", "<p>In <strong>B9</strong>, count the pupils who are <strong>not</strong> in the Red team.</p>",
              {**TEAMS, "A9": "Not Red"}, 2, 9, ['B9: =COUNTIF(B2:B7,"<>Red")'],
              "<p>=COUNTIF(B2:B7,\"&lt;&gt;Red\") shows 3. &lt;&gt; means not equal to, and it goes inside the quotes.</p>", widths=W2, target=["B9"],
              fmt_={**bold_head(2), "A9": {"b": True}}),
     ],
     "remember": REM[3]},
    {"id": "sumif", "lesson": "sumif", "title": "SUMIF",
     "intro": "<p><strong>SUMIF</strong> adds up only the numbers that meet a condition. It tests one range and adds the matching numbers in the "
              "<strong>sum range</strong>. Leave the sum range out when the tested cells are the numbers to add.</p>",
     "terms": terms("SUMIF", "Sum range"),
     "steps": ["Find the range to test, such as the types in B2:B6.",
               "Write the criteria, such as \"Snacks\" or \"&gt;10\".",
               "Find the sum range, the numbers to add, such as C2:C6. It must line up with the tested range.",
               "Type =SUMIF(range, criteria, sum range)."],
     "images": [IMG["sumif"], IMG["many"]],
     "example": {"excel": SUMIF_BOX, "title": "Snacks sold",
                 "intro": "<p>Change a type in column B and watch C8.</p>",
                 "sheet": lesson_sheet({**SALES, "A8": "Snacks", "C8": '=SUMIF(B2:B6,"Snacks",C2:C6)'}, 3, 8, open_=col("B", 2, 6), widths=WSALES,
                                       fmt_={**bold_head(3), "A8": {"b": True}}),
                 "explain": ["SUMIF tests B2:B6 for the word Snacks.", "It adds the numbers on the same rows in C2:C6: 12, 15 and 9.", "The total changes when a type changes."]},
     "mistakes": [{"wrong": "=SUMIF(C2:C6,\"Snacks\",B2:B6)", "why": "The ranges are swapped, so it looks for Snacks among the numbers: 0.", "right": "=SUMIF(B2:B6,\"Snacks\",C2:C6)"},
                  {"wrong": "=COUNTIF(B2:B6,\"Snacks\") for the snacks sold", "why": "COUNTIF counts the rows (3), not the number sold.", "right": "Use SUMIF to add the numbers"},
                  {"wrong": "A sum range that starts on another row", "why": "Each type lines up with the wrong number.", "right": "Start both ranges on the same row"}],
     "practice": [
         task("Easy", "Ana's cakes", "<p>In <strong>C8</strong>, add up the cakes that <strong>Ana</strong> sold.</p>",
              {**CAKES, "A8": "Ana sold"}, 3, 8, ['C8: =SUMIF(A2:A6,"Ana",C2:C6)'], "<p>=SUMIF(A2:A6,\"Ana\",C2:C6) adds 6 and 4: 10.</p>",
              widths={"A": 84, "B": 100, "C": 60}, target=["C8"], fmt_={**bold_head(3), "A8": {"b": True}}),
         task("Medium", "Big bills", "<p>In <strong>B8</strong>, add up the bills that cost <strong>more than $20</strong>.</p>",
              {**BILLS, "A8": "Over $20"}, 2, 8, ['B8: =SUMIF(B2:B6,">20")'],
              "<p>=SUMIF(B2:B6,\"&gt;20\") adds 35, 42 and 25: 102. The tested cells are the numbers to add, so there is no sum range.</p>",
              widths={"A": 90, "B": 80}, target=["B8"], fmt_={**bold_head(2), "A8": {"b": True}}),
         task("Challenge", "Lemon cakes", "<p>In <strong>C8</strong>, add up the <strong>Lemon</strong> cakes sold, by any seller.</p>",
              {**CAKES, "A8": "Lemon"}, 3, 8, ['C8: =SUMIF(B2:B6,"Lemon",C2:C6)'],
              "<p>=SUMIF(B2:B6,\"Lemon\",C2:C6) adds 6, 7 and 5: 18. This time the range to test is column B, the cake.</p>",
              widths={"A": 84, "B": 100, "C": 60}, target=["C8"], fmt_={**bold_head(3), "A8": {"b": True}}),
     ],
     "remember": REM[4][:2] + REM[4][3:]},
    {"id": "conditional-formatting", "lesson": "conditional-formatting", "title": "Conditional formatting",
     "intro": "<p><strong>Conditional formatting</strong> colours a cell only when it meets a <strong>rule</strong>, such as Less Than 5. "
              "The colours change by themselves when the numbers change. Highlight Cells Rules has Greater Than, Less Than and Equal To.</p>",
     "terms": terms("Conditional formatting", "Rule"),
     "steps": ["Select the cells to colour, without the heading.",
               "Click Home > Conditional Formatting > Highlight Cells Rules and choose Greater Than, Less Than or Equal To.",
               "Type the value, pick the colours and click OK.",
               "To remove a rule, select the cells and click Home > Conditional Formatting > Clear Rules > Clear Rules from Selected Cells."],
     "images": [IMG["rules"], IMG["clear"]],
     "example": {"excel": CF_BOX, "title": "Low stock",
                 "intro": "<p>B2:B7 has a Less Than 5 rule. Change a number in column B and watch the colours.</p>",
                 "sheet": lesson_sheet(SHELF, 2, 7, open_=col("B", 2, 7), widths=WSHELF, cond_=True, cf=[rule("B2:B7", "lt", 5)]),
                 "explain": ["3, 0 and 4 are less than 5, so they are light red.", "A new number below 5 turns red at once.", "A number of 5 or more loses the colour."]},
     "mistakes": [{"wrong": "Selecting the heading with the numbers", "why": "Text counts as greater than any number, so a Greater Than rule colours the heading.", "right": "Select only the data, such as B2:B7"},
                  {"wrong": "Greater Than when you mean \u201clow\u201d", "why": "The full cells are coloured instead of the ones that need attention.", "right": "Clear the rule and use Less Than"},
                  {"wrong": "Lots of rules and colours", "why": "Nothing stands out any more.", "right": "Use one or two colours"}],
     "practice": [
         task("Easy", "Low quiz scores", "<p>Colour the scores in <strong>B2:B6</strong> that are <strong>less than 50</strong>, with the light red colours.</p>",
              QUIZ, 2, 6, ["Highlight B2:B6: less than 50 (red)"], "<p>Select B2:B6, click Less Than, type 50 and click OK. 38 and 47 turn light red.</p>",
              widths=W2, target=col("B", 2, 6), cond_=True, sol_cf=[rule("B2:B6", "lt", 50)]),
         task("Medium", "Late arrivals", "<p>Colour the cells in <strong>C2:C6</strong> that say <strong>Late</strong>, with the yellow colours.</p>",
              LATE, 3, 6, ["Highlight C2:C6: equal to Late (yellow)"], "<p>Select C2:C6, click Equal To, type Late, pick Yellow Fill with Dark Yellow Text and click OK.</p>",
              widths={"A": 70, "B": 60, "C": 100}, target=col("C", 2, 6), cond_=True, sol_cf=[rule("C2:C6", "eq", "Late", "yellow")]),
         task("Challenge", "Wrong goal", "<p>The rule on <strong>B2:B6</strong> is Greater Than 8000, but the goal is <strong>more than 10000</strong> steps. "
                                          "Clear the rule and add a <strong>Greater Than 10000</strong> rule in green.</p>",
              STEPS, 2, 6, ["Clear rules B2:B6", "Highlight B2:B6: greater than 10000 (green)"],
              "<p>Clear Rules from Selected Cells removes the old rule. The new green rule colours Tuesday's 11500 and Thursday's 12300.</p>",
              widths=W2, target=col("B", 2, 6), cond_=True, start_cf=[rule("B2:B6", "gt", 8000)], sol_cf=[rule("B2:B6", "gt", 10000, "green")]),
     ],
     "remember": REM[5]},
]


def check_with_engine():
    """Applies each practice task's solution lines to its starter with js/excel-course.js: the cells and rules must equal the solution's,
    and differ from the starter's."""
    tasks = [{"title": p["title"], "op": OPS[p["title"]], "starter": p["starter"], "solution": p["solution"]} for c in CONCEPTS for p in c["practice"]]
    js = """
const X = require(%s); const tasks = JSON.parse(require("fs").readFileSync(0, "utf8")); let bad = 0;
for (const t of tasks) {
  const cells = X.normSheet(t.starter).cells, sol = X.parseSolution(t.op);
  Object.keys(sol).forEach(k => { cells[k] = sol[k]; });
  const st = { cells, fmts: X.startFmts(t.starter), flt: null, chart: null, cf: X.startCf(t.starter) };
  const ops = X.parseDataOps(t.op);
  if (ops.some(o => !o)) { bad++; console.log("UNKNOWN LINE", t.title); continue; }
  X.applyDataOps(st, ops);
  const want = X.normSheet(t.solution), sh = X.makeSheet(st.cells), sh0 = X.makeSheet(X.normSheet(t.starter).cells);
  const shown = Object.keys(sol).map(k => k + "=" + X.display(sh.value(k))).join(" ");
  const same = JSON.stringify(st.cells) === JSON.stringify(want.cells) && JSON.stringify(st.cf) === JSON.stringify(want.cf);
  const unchanged = JSON.stringify(X.normSheet(t.starter).cells) === JSON.stringify(want.cells) && JSON.stringify(X.startCf(t.starter)) === JSON.stringify(want.cf);
  if (!same) { bad++; console.log("DIFFERENT FROM THE ENGINE", t.title, JSON.stringify(st.cf), JSON.stringify(want.cf)); }
  else if (unchanged) { bad++; console.log("STARTER SAME AS SOLUTION", t.title); }
  else if (Object.keys(sol).some(k => /^#/.test(X.display(sh.value(k))))) { bad++; console.log("ERROR VALUE", t.title, shown); }
  else { console.log("ok", t.title.padEnd(22), shown, st.cf.map(r => r.range + " " + r.op + " " + r.v + " " + r.style).join("; ")); }
}
process.exit(bad ? 1 : 0);""" % json.dumps(str(ROOT / "js" / "excel-course.js"))
    res = subprocess.run(["node", "-e", js], input=json.dumps(tasks), text=True, capture_output=True)
    print(res.stdout + res.stderr)
    if res.returncode:
        sys.exit("notes-8: a practice solution does not match the engine")


def main():
    check_with_engine()
    data = {"title": "Section 8 Notes: Simple Decisions",
            "summary": "Detailed notes for Excel Basic Section 8: comparisons and TRUE or FALSE, the IF function, COUNTIF, SUMIF and conditional formatting "
                       "with Highlight Cells Rules, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-8.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-8.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
