"""Builds content/excel-igcse/notes-4.json (Excel for IGCSE ICT, Section 4 notes). Run: python3 scripts/make_excel_igcse_notes4.py  (after make_excel_igcse_section4.py)
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" / "Exam tip" boxes from make_excel_igcse_section4.py, and the lesson pictures.
The notes use their own small Fruit Stall data (original), so they do not repeat the lessons' tables. A notes practice solution is shown as a plain table of the cells."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import XC  # noqa: E402
from make_excel_igcse_section4 import (T, REM, SUMIF_BOX, COUNTIFS_BOX, AVERAGE_BOX, COUNT_BOX, EXAM_ORDER, EXAM_AVG, EXAM_NOT)  # noqa: E402
from make_excel_igcse_notes3 import sheet, widen  # noqa: E402

def terms(*words):
    """Key word cards for a concept, from this section's T (the notes3 helper reads Section 3's T)."""
    out = []
    for w in words:
        say, eg, mark = T[w]
        t = {"term": w, "say": say}
        if eg:
            t["eg"] = eg
        if mark:
            t["mark"] = mark
        out.append(t)
    return out


LESSONS = {l["id"]: l for l in json.loads((XC / "section-4.json").read_text(encoding="utf-8"))["lessons"]}


def raw(text):
    """Notes intro, steps, explanations and tasks are raw HTML: write < and & as entities (tags are left alone)."""
    text = re.sub(r"<(?![a-zA-Z/!])", "&lt;", text)
    return re.sub(r"&(?![a-zA-Z#]+;)", "&amp;", text)


def pic(lesson, src):
    """The picture of a lesson step, so the notes use the same alt text."""
    for st in LESSONS[lesson]["steps"]:
        if st.get("image", {}).get("src") == f"excel-igcse/{src}.svg":
            return st["image"]
    raise KeyError(src)


STALL = {"A1": "Fruit", "B1": "Colour", "C1": "Kilos", "D1": "Cost",
         "A2": "Apple", "B2": "Red", "C2": "4", "D2": "8", "A3": "Lime", "B3": "Green", "C3": "3", "D3": "4.5",
         "A4": "Cherry", "B4": "Red", "C4": "2", "D4": "9", "A5": "Pear", "B5": "Green", "C5": "5", "D5": "7.5",
         "A6": "Plum", "B6": "Red", "C6": "6", "D6": "12", "A7": "Grape", "B7": "Green", "C7": "1", "D7": "3"}
WEIGH = {"A1": "Fruit", "B1": "Kilos", "A2": "Apple", "B2": "4", "A3": "Lime", "B3": "3", "A4": "Cherry", "A5": "Pear", "B5": "5", "A6": "Plum", "A7": "Grape", "B7": "0"}


def stall(extra=None, rows=9, **kw):
    return sheet(STALL | (extra or {}), 4, rows, **kw)


CONCEPTS = [
    {"id": "sumif-adding-some-rows", "lesson": "sumif-adding-some-rows", "title": "SUMIF: adding some rows",
     "intro": "<p>SUMIF adds only the rows that pass a test. It checks one column (the range) and adds another column (the sum range).</p>"
              "<p>=SUMIF(range, criteria, sum_range). The range and the sum range must be the same size.</p>",
     "terms": terms("SUMIF", "Range", "Sum range"),
     "steps": ["Click the cell for the answer and type =SUMIF(.", "Select the range to test, such as the Colour column, then type a comma.",
               "Type the criteria in quote marks, such as \"Red\", then a comma.", "Select the sum range, such as the Cost column, then close the bracket and press Enter.",
               "Leave out the sum range to add the tested cells themselves, such as =SUMIF(D2:D7,\">=8\")."],
     "images": [pic("sumif-adding-some-rows", "sumif-ranges")],
     "excel": SUMIF_BOX,
     "example": {"title": "Cost of the red fruit",
                 "intro": "<p>What is the total cost of the fruit that is Red?</p>",
                 "sheet": stall({"A9": "Red cost", "B9": '=SUMIF(B2:B7,"Red",D2:D7)'}, 10, open=["B2"], target=["B9"]),
                 "explain": ["SUMIF checks B2:B7 for Red.", "It adds the Cost (D2:D7) of those rows: 8 + 9 + 12.", "Change B2 to Green and B9 drops to 21."]},
     "mistakes": [{"wrong": "=SUMIF(D2:D7,\"Red\",B2:B7)", "why": "The range and the sum range are swapped. Excel checks the Cost column for the word Red and adds the Colour column.", "right": "=SUMIF(B2:B7,\"Red\",D2:D7)"},
                  {"wrong": "=SUMIF(B2:B7,Red,D2:D7)", "why": "Text criteria need quote marks. Without them Excel thinks Red is a name and shows #NAME?.", "right": "=SUMIF(B2:B7,\"Red\",D2:D7)"}],
     "practice": [
         {"level": "Easy", "title": "Green cost",
          "task": "<p>In <strong>B9</strong> add up the <strong>Cost</strong> of the fruit that is <strong>Green</strong>.</p>",
          "starter": stall({"A9": "Green cost"}, 10, open=["B9"]),
          "solution": stall({"A9": "Green cost", "B9": '=SUMIF(B2:B7,"Green",D2:D7)'}, 10),
          "explain": "<p>The range is the Colour column and the sum range is the Cost column: 4.5 + 7.5 + 3 = 15.</p>"},
         {"level": "Medium", "title": "Kilos of the dearer fruit",
          "task": "<p>In <strong>B9</strong> add up the <strong>Kilos</strong> of the fruit whose <strong>Cost</strong> is <strong>8 or more</strong>.</p>",
          "starter": stall({"A9": "Kilos, cost 8+"}, 10, open=["B9"]),
          "solution": stall({"A9": "Kilos, cost 8+", "B9": '=SUMIF(D2:D7,">=8",C2:C7)'}, 10),
          "explain": "<p>Test the Cost column (D2:D7) for \">=8\" and add the Kilos column (C2:C7): Apple 4 + Cherry 2 + Plum 6 = 12.</p>"},
     ],
     "remember": REM[1]},
    {"id": "sumifs-two-conditions", "lesson": "sumifs-two-conditions", "title": "SUMIFS: two conditions",
     "intro": "<p>SUMIFS adds the rows that pass every test. The cells to add come FIRST, then each condition as a range and its criteria.</p>"
              "<p>=SUMIFS(sum_range, criteria_range1, criteria1, criteria_range2, criteria2). Every criteria range must be the same size as the sum range.</p>",
     "terms": terms("SUMIFS", "Condition", "All conditions"),
     "steps": ["Type =SUMIFS( and select the cells to add up, then a comma.", "Select the first range to test, a comma, then its criteria in quote marks, then a comma.",
               "Select the second range to test, a comma, then its criteria.", "Add more pairs if you need them, then close the bracket and press Enter."],
     "images": [pic("sumifs-two-conditions", "sumifs-both-true")],
     "excel": SUMIF_BOX,
     "example": {"title": "Big red fruit",
                 "intro": "<p>What is the total cost of the Red fruit weighing 4 kilos or more?</p>",
                 "sheet": stall({"A9": "Red, 4+ kilos", "B9": '=SUMIFS(D2:D7,B2:B7,"Red",C2:C7,">=4")'}, 10, open=["C4"], target=["B9"]),
                 "explain": ["The sum range is the Cost column D2:D7.", "Condition 1: Colour is Red. Condition 2: Kilos is 4 or more.", "Apple (8) and Plum (12) pass both, so the answer is 20.",
                             "Change C4 to 5 and Cherry passes too."], "excel": EXAM_ORDER},
     "mistakes": [{"wrong": "=SUMIFS(B2:B7,\"Red\",C2:C7,\">=4\",D2:D7)", "why": "The sum range is last, as in SUMIF. In SUMIFS it must come first.", "right": "=SUMIFS(D2:D7,B2:B7,\"Red\",C2:C7,\">=4\")"},
                  {"wrong": "=SUMIFS(D2:D7,B2:B6,\"Red\",C2:C7,\">=4\")", "why": "B2:B6 has 5 cells but D2:D7 has 6. Every criteria range must be the same size as the sum range, or Excel shows #VALUE!.", "right": "=SUMIFS(D2:D7,B2:B7,\"Red\",C2:C7,\">=4\")"}],
     "practice": [
         {"level": "Easy", "title": "Heavy green fruit",
          "task": "<p>In <strong>B9</strong> add up the <strong>Cost</strong> of the fruit that is <strong>Green</strong> and weighs <strong>3 kilos or more</strong>.</p>",
          "starter": stall({"A9": "Green, 3+ kilos"}, 10, open=["B9"]),
          "solution": stall({"A9": "Green, 3+ kilos", "B9": '=SUMIFS(D2:D7,B2:B7,"Green",C2:C7,">=3")'}, 10),
          "explain": "<p>Lime (4.5) and Pear (7.5) are Green and 3 kilos or more: 4.5 + 7.5 = 12.</p>"},
         {"level": "Medium", "title": "Kilos of cheap red fruit",
          "task": "<p>In <strong>B9</strong> add up the <strong>Kilos</strong> of the <strong>Red</strong> fruit that costs <strong>less than 10</strong>.</p>",
          "starter": stall({"A9": "Red, cost under 10"}, 10, open=["B9"]),
          "solution": stall({"A9": "Red, cost under 10", "B9": '=SUMIFS(C2:C7,B2:B7,"Red",D2:D7,"<10")'}, 10),
          "explain": "<p>This time the sum range is the Kilos column. Apple (cost 8) and Cherry (cost 9) pass: 4 + 2 = 6. Plum costs 12, so it is left out.</p>"},
     ],
     "remember": REM[2]},
    {"id": "countifs-two-or-more-conditions", "lesson": "countifs-two-or-more-conditions", "title": "COUNTIFS: two or more conditions",
     "intro": "<p>COUNTIFS counts the rows that pass every test. It is a list of pairs, each a range and its criteria. There is nothing to add up, so there is no sum range.</p>"
              "<p>To count between two numbers, use the same column twice.</p>",
     "terms": terms("COUNTIFS", "Condition pair"),
     "steps": ["Type =COUNTIFS( and select the first range to test, a comma, then its criteria in quote marks.", "Type a comma, select the second range to test, a comma, then its criteria.",
               "Add more pairs if you need them, then close the bracket and press Enter.", "For between two numbers, use the same column twice, with \">=\" for the lower limit and \"<=\" for the upper limit."],
     "images": [pic("countifs-two-or-more-conditions", "countifs-between")],
     "excel": COUNTIFS_BOX,
     "example": {"title": "Light green fruit",
                 "intro": "<p>How many Green fruits weigh 3 kilos or less?</p>",
                 "sheet": stall({"A9": "Green, 3 or less", "B9": '=COUNTIFS(B2:B7,"Green",C2:C7,"<=3")'}, 10, open=["C5"], target=["B9"]),
                 "explain": ["Pair 1: Colour is Green. Pair 2: Kilos is 3 or less.", "Lime (3) and Grape (1) pass both, so the answer is 2.", "Change C5 to 2 and Pear passes too."]},
     "mistakes": [{"wrong": "=COUNTIFS(B2:B7,\"Red\",B2:B7,\"Green\")", "why": "No row is both Red and Green, so the answer is 0. To count either one, add two COUNTIF formulas together.", "right": "=COUNTIF(B2:B7,\"Red\")+COUNTIF(B2:B7,\"Green\")"},
                  {"wrong": "=COUNTIF(B2:B7,\"Red\",C2:C7,\">=4\")", "why": "COUNTIF takes only one pair. For two conditions use COUNTIFS.", "right": "=COUNTIFS(B2:B7,\"Red\",C2:C7,\">=4\")"}],
     "practice": [
         {"level": "Easy", "title": "Heavy red fruit",
          "task": "<p>In <strong>B9</strong> count the fruit that is <strong>Red</strong> and weighs <strong>4 kilos or more</strong>.</p>",
          "starter": stall({"A9": "Red, 4+ kilos"}, 10, open=["B9"]),
          "solution": stall({"A9": "Red, 4+ kilos", "B9": '=COUNTIFS(B2:B7,"Red",C2:C7,">=4")'}, 10),
          "explain": "<p>Apple (4) and Plum (6) are Red and 4 kilos or more, so the answer is 2.</p>"},
         {"level": "Medium", "title": "Between 2 and 4 kilos",
          "task": "<p>In <strong>B9</strong> count the fruit that weighs <strong>between 2 and 4 kilos</strong>, including 2 and 4.</p>",
          "starter": stall({"A9": "Kilos 2 to 4"}, 10, open=["B9"]),
          "solution": stall({"A9": "Kilos 2 to 4", "B9": '=COUNTIFS(C2:C7,">=2",C2:C7,"<=4")'}, 10),
          "explain": "<p>Use the Kilos column twice. Apple (4), Lime (3) and Cherry (2) are inside the window, so the answer is 3.</p>"},
     ],
     "remember": REM[3]},
    {"id": "averageif-and-averageifs", "lesson": "averageif-and-averageifs", "title": "AVERAGEIF and AVERAGEIFS",
     "intro": "<p>AVERAGEIF averages only the rows that pass a test. AVERAGEIFS averages the rows that pass every test. Both can be asked in the exam.</p>"
              "<p>=AVERAGEIF(range, criteria, average_range) has the range first. =AVERAGEIFS(average_range, criteria_range1, criteria1, ...) has the average range first.</p>"
              "<p>If no row passes, Excel shows #DIV/0!. Empty cells in the average range are ignored.</p>",
     "terms": terms("AVERAGEIF", "AVERAGEIFS", "Average range", "#DIV/0!"),
     "steps": ["For one test, type =AVERAGEIF( then the range to test, the criteria in quote marks, and the cells to average.",
               "For two or more tests, type =AVERAGEIFS( then the cells to average first, and then each range with its criteria.",
               "To round the answer, put the whole formula inside ROUND, such as =ROUND(AVERAGEIF(...),1).", "If you see #DIV/0!, check the spelling of the text in quote marks."],
     "images": [pic("averageif-and-averageifs", "ifs-argument-order")],
     "excel": AVERAGE_BOX,
     "example": {"title": "Average cost of red fruit",
                 "intro": "<p>What is the average Cost of the Red fruit, rounded to 1 decimal place?</p>",
                 "sheet": stall({"A9": "Red average", "B9": '=ROUND(AVERAGEIF(B2:B7,"Red",D2:D7),1)'}, 10, open=["D2"], target=["B9"]),
                 "explain": ["AVERAGEIF averages the Cost of the Red rows: (8 + 9 + 12) / 3.", "That is 9.6666..., and ROUND to 1 place makes 9.7.", "Change D2 to 14 and watch B9."], "excel": EXAM_AVG},
     "mistakes": [{"wrong": "=AVERAGEIF(B2:B7,\"Reds\",D2:D7)", "why": "No row says Reds, so no row passes. There is nothing to average and Excel shows #DIV/0!.", "right": "=AVERAGEIF(B2:B7,\"Red\",D2:D7)"},
                  {"wrong": "=AVERAGEIFS(B2:B7,\"Red\",C2:C7,\">=4\",D2:D7)", "why": "AVERAGEIFS needs the average range first, like SUMIFS. Here the order is the AVERAGEIF order.", "right": "=AVERAGEIFS(D2:D7,B2:B7,\"Red\",C2:C7,\">=4\")"}],
     "practice": [
         {"level": "Easy", "title": "Average green kilos",
          "task": "<p>In <strong>B9</strong> find the average <strong>Kilos</strong> of the <strong>Green</strong> fruit.</p>",
          "starter": stall({"A9": "Green kilos"}, 10, open=["B9"]),
          "solution": stall({"A9": "Green kilos", "B9": '=AVERAGEIF(B2:B7,"Green",C2:C7)'}, 10),
          "explain": "<p>The Green fruit weigh 3, 5 and 1 kilos. 9 divided by 3 is 3.</p>"},
         {"level": "Medium", "title": "Average cost of heavy red fruit",
          "task": "<p>In <strong>B9</strong> find the average <strong>Cost</strong> of the <strong>Red</strong> fruit that weighs <strong>4 kilos or more</strong>.</p>",
          "starter": stall({"A9": "Red, 4+ kilos"}, 10, open=["B9"]),
          "solution": stall({"A9": "Red, 4+ kilos", "B9": '=AVERAGEIFS(D2:D7,B2:B7,"Red",C2:C7,">=4")'}, 10),
          "explain": "<p>Apple (8) and Plum (12) pass both tests. 20 divided by 2 is 10. The average range, Cost, comes first.</p>"},
     ],
     "remember": REM[4]},
    {"id": "not-criteria-everything-except", "lesson": "not-criteria-everything-except", "title": "NOT criteria: everything except",
     "intro": "<p>The sign <> means not equal to. Put it before the value inside the quote marks, such as \"<>Red\", to pick every row except that value.</p>"
              "<p>It works in SUMIF, COUNTIF and AVERAGEIF. In COUNTIF, a not test also counts the empty cells, so add the test \"<>\" (not empty) when blanks must be left out.</p>",
     "terms": terms("<> (not equal to)", "Not criteria"),
     "steps": ["Type the function, such as =COUNTIF(.", "Select the range to test, then a comma.", "Type the not test in quote marks, such as \"<>Red\".",
               "To use the value in a cell, join it with &: \"<>\"&E1.", "To leave out empty cells as well, use COUNTIFS and add the pair range,\"<>\"."],
     "images": [pic("not-criteria-everything-except", "not-criteria-blank")],
     "excel": SUMIF_BOX,
     "example": {"title": "Fruit that is not red",
                 "intro": "<p>How many fruits are not Red?</p>",
                 "sheet": stall({"A9": "Not red", "B9": '=COUNTIF(B2:B7,"<>Red")'}, 10, open=["B2"], target=["B9"]),
                 "explain": ["\"<>Red\" passes every row that is not Red.", "Lime, Pear and Grape pass, so the answer is 3.", "Change B2 to Green and the answer goes up to 4."], "excel": EXAM_NOT},
     "mistakes": [{"wrong": "=COUNTIF(B2:B7,<>Red)", "why": "A comparison must be inside quote marks. Without them Excel shows an error.", "right": "=COUNTIF(B2:B7,\"<>Red\")"},
                  {"wrong": "=COUNTIF(C2:C7,\"<>No\") to count the answered cells that are not No", "why": "Empty cells are not No either, so they are counted too.", "right": "=COUNTIFS(C2:C7,\"<>No\",C2:C7,\"<>\")"}],
     "practice": [
         {"level": "Easy", "title": "Cost of fruit that is not red",
          "task": "<p>In <strong>B9</strong> add up the <strong>Cost</strong> of the fruit that is <strong>not Red</strong>.</p>",
          "starter": stall({"A9": "Not red cost"}, 10, open=["B9"]),
          "solution": stall({"A9": "Not red cost", "B9": '=SUMIF(B2:B7,"<>Red",D2:D7)'}, 10),
          "explain": "<p>Lime (4.5), Pear (7.5) and Grape (3) are not Red: 4.5 + 7.5 + 3 = 15.</p>"},
         {"level": "Medium", "title": "Average kilos of fruit that is not green",
          "task": "<p>In <strong>B9</strong> find the average <strong>Kilos</strong> of the fruit that is <strong>not Green</strong>.</p>",
          "starter": stall({"A9": "Not green kilos"}, 10, open=["B9"]),
          "solution": stall({"A9": "Not green kilos", "B9": '=AVERAGEIF(B2:B7,"<>Green",C2:C7)'}, 10),
          "explain": "<p>Apple (4), Cherry (2) and Plum (6) are not Green. 12 divided by 3 is 4.</p>"},
     ],
     "remember": REM[5]},
    {"id": "empty-cells-countblank", "lesson": "empty-cells-countblank", "title": "Empty cells: COUNTBLANK",
     "intro": "<p>COUNTBLANK counts the empty cells in a range. COUNTIF(range,\"\") does the same, and COUNTIF(range,\"<>\") counts the cells that are not empty.</p>"
              "<p>An empty cell is not zero, and a cell with a space typed in it is not empty.</p>",
     "terms": terms("COUNTBLANK", "Empty string"),
     "steps": ["Type =COUNTBLANK( and select the range.", "Close the bracket and press Enter.", "To count the cells that are not empty, use =COUNTIF(range,\"<>\").",
               "To count the cells that hold 0, use =COUNTIF(range,0). It does not count empty cells."],
     "images": [pic("empty-cells-countblank", "empty-vs-zero")],
     "excel": COUNT_BOX,
     "example": {"title": "Fruit not weighed yet",
                 "intro": "<p>Some fruit has no weight yet. How many cells in the Kilos column are empty, and how many hold 0?</p>",
                 "sheet": sheet(WEIGH | {"A9": "Empty", "B9": "=COUNTBLANK(B2:B7)", "A10": "Holds 0", "B10": "=COUNTIF(B2:B7,0)"}, 3, 11, open=["B4"], target=["B9", "B10"]),
                 "explain": ["B4 and B6 are empty, so COUNTBLANK shows 2.", "Only B7 holds 0, so COUNTIF shows 1.", "Type 2 in B4: COUNTBLANK drops to 1."]},
     "mistakes": [{"wrong": "=COUNTA(B2:B7) to count the empty cells", "why": "COUNTA counts the cells that are NOT empty, so it shows 4 here, not 2.", "right": "=COUNTBLANK(B2:B7)"},
                  {"wrong": "=COUNTIF(B2:B7,0) to count the empty cells", "why": "An empty cell is not zero. This counts only the cells that hold 0.", "right": "=COUNTBLANK(B2:B7)"}],
     "practice": [
         {"level": "Easy", "title": "Count the gaps",
          "task": "<p>In <strong>B9</strong> count the <strong>empty</strong> cells in the Kilos column (B2:B7).</p>",
          "starter": sheet(WEIGH | {"A9": "Empty"}, 3, 10, open=["B9"]),
          "solution": sheet(WEIGH | {"A9": "Empty", "B9": "=COUNTBLANK(B2:B7)"}, 3, 10),
          "explain": "<p>Cherry and Plum have no weight, so B4 and B6 are empty and the answer is 2.</p>"},
         {"level": "Medium", "title": "Count the weighed fruit",
          "task": "<p>In <strong>B9</strong> count the cells in the Kilos column that are <strong>not empty</strong>. A weight of 0 counts as weighed.</p>",
          "starter": sheet(WEIGH | {"A9": "Weighed"}, 3, 10, open=["B9"]),
          "solution": sheet(WEIGH | {"A9": "Weighed", "B9": '=COUNTIF(B2:B7,"<>")'}, 3, 10),
          "explain": "<p>The test \"&lt;&gt;\" means not empty. Apple, Lime, Pear and Grape (0) have a value, so the answer is 4.</p>"},
     ],
     "remember": REM[6]},
]


def main():
    for c in CONCEPTS:
        c["intro"] = raw(c["intro"])
        c["steps"] = [raw(x) for x in c["steps"]]
        c["example"]["intro"] = raw(c["example"]["intro"])
        c["example"]["explain"] = [raw(x) for x in c["example"]["explain"]]
        for pr in c["practice"]:
            pr["task"] = raw(pr["task"])
            pr["explain"] = raw(pr["explain"])
        widen(c["example"]["sheet"])
        for pr in c["practice"]:
            widen(pr["starter"])
            widen(pr["solution"])
    data = {"title": "Section 4 Notes: Conditional Totals",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 4: SUMIF, SUMIFS, COUNTIFS, AVERAGEIF and AVERAGEIFS, not criteria, and empty cells with COUNTBLANK, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "notes-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-4.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
