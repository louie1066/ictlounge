"""Builds content/excel-expert/notes-12.json (Excel Expert, Section 12 notes). Run: python3 scripts/make_excel_expert_notes12.py  (after make_excel_expert_section12.py)
Reuses the approved key word cards, Remember sentences, Excel boxes and pictures of the lessons. Its data (Pebble Lane Dog Walks, made up) is different from the lessons'.
The practice tasks do the work of the Data Model by hand on a small sheet, so they work without Excel. The answers come from the same Python functions as in the lessons."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_notes11 import grid, task  # noqa: E402
from make_excel_expert_section11 import rows, total  # noqa: E402
from make_excel_expert_section12 import XC, T, REM, ADD_BOX, REL_BOX, MEASURE_BOX, PY_BOX, join, by, cost, different, only, whole, pre  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-12.json").read_text(encoding="utf-8"))["lessons"]}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words], "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel, "example": {"title": example[0], "intro": example[1], **example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


# ---------- Data: Pebble Lane Dog Walks ----------
WALK_HEAD, WALKS = ["Dog", "WalkerID", "Hours"], [("Rex", "W1", 2), ("Luna", "W2", 1), ("Rex", "W2", 3), ("Milo", "W1", 1), ("Luna", "W3", 2)]
WALKER_HEAD, WALKERS = ["WalkerID", "Walker", "Price"], [("W1", "Tess", 12), ("W2", "Hugo", 10)]
IVY = ("W3", "Ivy", 11)
W_ROWS = rows(WALK_HEAD, WALKS)
LOST = join(W_ROWS, (rows(WALKER_HEAD, WALKERS), "WalkerID"))
FULL = cost(join(W_ROWS, (rows(WALKER_HEAD, WALKERS + [IVY]), "WalkerID")), "Paid", "Hours")
hours, paid = (lambda d: total(d, "Hours")), (lambda d: total(d, "Paid"))
H_BY, P_BY, DOGS_BY = by(LOST, "Walker", hours), by(FULL, "Walker", paid), by(FULL, "Walker", lambda d: different(d, "Dog"))
SUM_PAID, DOGS, REX = paid(FULL), different(FULL, "Dog"), paid(only(FULL, "Dog", "Rex"))
assert (hours(W_ROWS), H_BY["(blank)"], SUM_PAID, DOGS, REX) == (9, 2, 98, 3, 54)

W3, KIND = (64, 90, 66), (190, 90)
SHARES = [("Hill", 30), ("Park", 50), ("Lake", 20)]
YARDS = [("Park", 5), ("Lake", 3), ("park", 4)]

CONCEPTS = [
    concept("the-data-model", "The Data Model", "<p>The Data Model keeps your tables together, but it does not mix them. Each fact stays in one place.</p>", ["Data Model", "Power Pivot", "Fact table", "Lookup table", "Add to Data Model"],
            ["Make an Excel table from each list, and give it a clear name.", "Click a cell in the table. Click Power Pivot > Add to Data Model.", "Do the same with the other tables.", "Click Insert > PivotTable > From Data Model."], ADD_BOX,
            ("Pebble Lane Dog Walks", "<p>Pebble Lane walks dogs for busy people. This is its fact table, <strong>Walks</strong>. The names and prices of the walkers are in a second table, <strong>Walkers</strong>.</p>", {"sheet": grid((1, WALK_HEAD, WALKS), widths=W3)}, ["Every walk is one row, so the list gets longer every day.", "The table has only the ID of the walker, not the name.", "If Tess changes her price, you correct one cell in Walkers."]),
            [("You copy the price into every row of Walks.", "If a price changes, you must correct many rows.", "Keep the price in the lookup table"), ("The tables are called Table1 and Table2.", "You do not know which one you need.", "Walks and Walkers")],
            [task("Easy", "Fact or lookup?", "<p>Type <strong>Fact</strong> or <strong>Lookup</strong> in column B.</p>", grid((1, ["Table", "Kind"], [("All the goals of a season", None), ("The teams and their towns", None), ("The rooms of a hotel", None), ("Every night that a room was booked", None)]), widths=KIND, wrap=("A2", "A3", "A4", "A5")), grid((1, ["Table", "Kind"], [("All the goals of a season", "Fact"), ("The teams and their towns", "Lookup"), ("The rooms of a hotel", "Lookup"), ("Every night that a room was booked", "Fact")]), widths=KIND, wrap=("A2", "A3", "A4", "A5")), "<p>A fact table grows each time something happens. A lookup table describes each item once.</p>")], (1, 2, 3)),
    concept("relationships", "Relationships", "<p>A relationship tells Excel which column of one table belongs to which column of another.</p>", ["Relationship", "Primary column", "Foreign column", "One-to-many", "Diagram View"],
            ["Click Data > Relationships > New.", "Table: the fact table. Column (Foreign): the matching column.", "Related Table: the lookup table. Related Column (Primary): the matching column.", "Look at the pivot table. Are the numbers different in each row?", "Is there a (blank) row? Find the missing value and add it to the lookup table."], REL_BOX,
            ("A walker with no name", "<p>Walkers has only W1 Tess and W2 Hugo. This is the pivot table of the hours.</p>", {"sheet": grid((1, ["Walker", "Hours"], [("Hugo", H_BY["Hugo"]), ("Tess", H_BY["Tess"]), ("(blank)", H_BY["(blank)"]), ("Grand Total", hours(W_ROWS))]), widths=(110, 70))}, ["Hugo and Tess have their own hours, so the relationship works.", "The walk with W3 has no name. Its 2 hours are beside (blank).", f"Add W3, Ivy, {IVY[2]} to Walkers and refresh."]),
            [("Every walker shows 9 hours.", "Excel does not know which walk belongs to which walker.", "Make the relationship"), ("W1 is in Walkers twice.", "The primary column must have different values.", "Take out the second W1")],
            [task("Easy", "Can it be the primary column?", "<p>Type <strong>Yes</strong> or <strong>No</strong> in column B.</p>", grid((1, ["Column", "Yes or No"], [("ID of a member, in Members", None), ("ID of a member, in Visits", None), ("First name, in Members", None)]), widths=KIND, wrap=("A2", "A3", "A4")), grid((1, ["Column", "Yes or No"], [("ID of a member, in Members", "Yes"), ("ID of a member, in Visits", "No"), ("First name, in Members", "No")]), widths=KIND, wrap=("A2", "A3", "A4")), "<p>A member comes many times, so the ID is in Visits many times. Two members can have the same first name.</p>"),
             task("Medium", "Follow the line", "<p>The walks are on top and the walkers start in row 6. Type the name of the walker beside each walk, in column C.</p>", grid((1, ["Dog", "WalkerID", "Walker"], [w[:2] for w in WALKS[:3]]), (6, ["WalkerID", "Walker"], [w[:2] for w in WALKERS]), widths=(90, 90, 80)), grid((1, ["Dog", "WalkerID", "Walker"], [(r["Dog"], r["WalkerID"], r["Walker"]) for r in FULL[:3]]), (6, ["WalkerID", "Walker"], [w[:2] for w in WALKERS]), widths=(90, 90, 80)), "<p>One row in Walkers can match many walks. This is a one-to-many relationship.</p>")], (4, 5, 6, 7)),
    concept("your-first-measures", "Your First Measures", "<p>A measure is a formula with a name. You write it once, and it works in every row of the pivot table.</p>", ["Measure", "DAX", "RELATED", "DISTINCTCOUNT", "DIVIDE", "Manage Measures"],
            ["Do you need one answer in each row? Add a calculated column in Power Pivot > Manage.", "Do you need totals? Click Power Pivot > Measures > New Measure.", "Choose the table and type a clear name.", "Type the formula and click Check Formula.", "Put the measure in Values."], MEASURE_BOX,
            ("What did the walks earn?", f"<p>The column <strong>Paid</strong> brings the price from Walkers. The measures use it.</p>{pre('=[Hours]*RELATED(Walkers[Price])', '=SUM(Walks[Paid])', '=DISTINCTCOUNT(Walks[Dog])')}", {"sheet": grid((1, ["Walker", "Total", "Dogs"], [*[(w, P_BY[w], DOGS_BY[w]) for w in sorted(P_BY)], ("Grand Total", SUM_PAID, DOGS)]), widths=(110, 70, 70))}, [f"The dogs of the three walkers add up to {sum(DOGS_BY.values())}.", f"The Grand Total says {DOGS}, because Rex and Luna each went with two walkers."]),
            [("=SUM(Walkers[Price])", "It adds each price once and forgets the hours.", "Work out Paid in every row first"), ("You look for Insert Calculated Field.", "You cannot use it with a Data Model.", "Make a measure")],
            [task("Easy", "Count the dogs", "<p>How many <strong>different</strong> dogs are in the list? Type the number in <strong>B7</strong>.</p>", grid((1, ["Walk", "Dog"], list(enumerate((w[0] for w in WALKS), 1))), (7, ["Dogs"], []), widths=(80, 90), last=7), grid((1, ["Walk", "Dog"], list(enumerate((w[0] for w in WALKS), 1))), (7, ["Dogs", str(DOGS)], []), widths=(80, 90)) | {"bold": ["A1", "B1", "A7"]}, "<p>Rex, Luna and Milo. DISTINCTCOUNT counts each name once.</p>"),
             task("Medium", "A total for each dog", "<p>Column C has the result of <strong>Paid</strong> for each walk. Type the total of each dog under <strong>row 8</strong>, as a measure does it.</p>", grid((1, ["Dog", "Hours", "Paid"], [(r["Dog"], r["Hours"], r["Paid"]) for r in FULL]), (8, ["Dog", "Total"], [("Luna",), ("Milo",), ("Rex",)]), widths=(80, 70, 70)), grid((1, ["Dog", "Hours", "Paid"], [(r["Dog"], r["Hours"], r["Paid"]) for r in FULL]), (8, ["Dog", "Total"], [(d, paid(only(FULL, "Dog", d))) for d in ("Luna", "Milo", "Rex")]), widths=(80, 70, 70)), f"<p>The three totals add up to {SUM_PAID}, because every walk has only one dog.</p>")], (8, 9, 10, 11, 12)),
    concept("calculate", "CALCULATE", "<p>CALCULATE takes a measure that you have and works it out with other filters.</p>", ["Filter context", "CALCULATE", "Filter argument", "ALL"],
            ["Make and check the simple measure first.", "Write CALCULATE, then the measure, then the filter.", "Put text in double quotation marks.", "For a share, divide by the measure with ALL."], MEASURE_BOX,
            ("Only Rex", f"<p>This measure shows the total of Rex, whatever is in the rows:</p>{pre('=CALCULATE([Total],Walks[Dog]=' + chr(34) + 'Rex' + chr(34) + ')')}", {"sheet": grid((1, ["Dog", "Total", "Only Rex"], [*[(d, paid(only(FULL, "Dog", d)), REX) for d in ("Luna", "Milo", "Rex")], ("Grand Total", SUM_PAID, REX)]), widths=(110, 70, 90))}, ["The rows filter the column Dog.", "CALCULATE replaces this filter with Rex.", "So every row shows the same number."]),
            [("Walks[Dog]=Rex", "Excel looks for something with the name Rex.", "Walks[Dog]=\"Rex\""), ("DIVIDE([Total],[Total])", "Every row shows 100%.", "Use CALCULATE and ALL for the second number")],
            [task("Medium", "Work out the shares", "<p>The total is 100. Type the share of each place in column C. Write only the number, without %.</p>", grid((1, ["Place", "Total", "Share"], [*[(p, n) for p, n in SHARES], ("All", sum(n for _, n in SHARES))]), widths=(80, 70, 70)), grid((1, ["Place", "Total", "Share"], [*[(p, n, whole(100 * n / sum(m for _, m in SHARES))) for p, n in SHARES], ("All", 100, 100)]), widths=(80, 70, 70)), "<p>Each place is divided by the total of all places. ALL gives you this total in every row.</p>")], (13, 14, 15, 16)),
    concept("a-taste-of-python-in-excel", "A Taste of Python in Excel", "<p>Python reads your table, does the work in the cloud and sends the result back to the cell.</p>", ["Python in Excel", "xl()", "DataFrame", "groupby", "Python object", "Excel value", "Run"],
            ["Click an empty cell. Click Formulas > Insert Python.", "Read the table with xl(). Give it the name df.", "Press Ctrl+Enter to run the code.", "Write the next code in a cell below.", "Choose Excel Value to see the numbers in cells."], PY_BOX,
            ("Hours of each dog", f"<p>The first line is in one cell. The other lines are in a cell below it.</p>{pre('df = xl(' + chr(34) + 'Walks[#All]' + chr(34) + ', headers=True)')}{pre('dogs = df.groupby(' + chr(34) + 'Dog' + chr(34) + ')', 'h = dogs[' + chr(34) + 'Hours' + chr(34) + '].sum()', 'h.reset_index()')}", {"sheet": grid((1, ["Dog", "Hours"], [(d, hours(only(FULL, "Dog", d))) for d in ("Luna", "Milo", "Rex")]), widths=(90, 70))}, ["groupby puts the walks of each dog together.", "sum adds their hours.", "reset_index keeps the names beside the numbers."]),
            [("df[\"hours\"]", "The heading is Hours, with a capital H.", "df[\"Hours\"]"), ("There is text under the Python cell.", "The result has no room, and you see #SPILL!.", "Clear the cells below")],
            [task("Medium", "Capital letters matter", "<p>Python uses <strong>groupby</strong> on this list and makes three groups. Type the sum of each group under <strong>row 6</strong>.</p>", grid((1, ["Place", "Hours"], YARDS), (6, ["Place", "Sum"], [("Lake",), ("Park",), ("park",)]), widths=(100, 80)), grid((1, ["Place", "Hours"], YARDS), (6, ["Place", "Sum"], [("Lake", 3), ("Park", 5), ("park", 4)]), widths=(100, 80)), "<p>To Python, Park and park are two places. Clean the names first, for example with Power Query.</p>")], (17, 18, 19, 20, 21)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:22]), "every approved card and Remember sentence is used once (22 is under Common mistakes: a notes part can have 5; 23 to 26 are in the project)"
    out = {"title": "Section 12 Notes: Power Pivot and Python", "summary": "Notes for Excel Expert Section 12: build a Data Model, link tables, write measures, change filters with CALCULATE and try Python in Excel.", "concepts": CONCEPTS}
    (XC / "notes-12.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-12.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
