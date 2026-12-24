"""Builds content/access-course/notes-8.json (Access Basic, Section 8 notes). Run: python3 scripts/make_access_notes8.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables and reports; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section8 import FIT, GRP, ONE, OPEN, REM, T, TOT, WIZ, report


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do, solution):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, "do": do, "solution": solution}


F = [["RepairID", "auto"], ["Item", "text"], ["Kind", "text"], ["Helper", "text"], ["RepairDay", "date"], ["Cost", "money"]]
R = [[1, "Desk lamp", "Electric", "Ivy", "2026-10-03", 4], [2, "Kitchen chair", "Wood", "Noah", "2026-10-03", 6], [3, "Toaster", "Electric", "Ivy", "2026-10-03", 9.5], [4, "Winter coat", "Clothes", "Sara", "2026-10-10", 3],
     [5, "Picture frame", "Wood", "Noah", "2026-10-10", 2.5], [6, "Radio", "Electric", "Ivy", "2026-10-17", 12], [7, "Jeans", "Clothes", "Sara", "2026-10-17", 2]]


def cafe(*reports, rows=R, **kw):   # the repairs of a repair cafe
    return {"file": "repair-cafe", "report": True, "tables": [table("Repairs", F, *rows)], **({"reports": list(reports)} if reports else {}), "open": "", **kw}


def rep(name, *columns, **kw):
    return report(name, *columns, of="Repairs", **kw)


def fitted(name, *columns, **kw):   # as the wizard makes the widths: columns are [field, width]
    return rep(name, *[[c, {"width": w}] for c, w in columns], **kw)


def changed(n, **new):   # the rows, with new values in the repair n
    names = [f[0] for f in F]
    return [[new.get(k, v) for k, v in zip(names, r)] if r[0] == n else r for r in R]


COST = rep("Cost list", "Item", "Kind", "Cost", title="What the repairs cost", sort=[["Item"]])
TOOL = [[f[0], {"width": 12}] for f in F]   # the columns that the Report tool makes
WOOD = {"name": "Wood jobs", "of": "Repairs", "grid": [["Item"], ["Kind", {"criteria": '"Wood"', "show": False}], ["Helper"], ["Cost"]]}
C = []
C.append({
    "id": "what-a-report-is-for", "lesson": "what-a-report-is-for", "title": "What a report is for",
    "intro": "<p>A <strong>report</strong> shows data on a neat page, with a title. You read it, print it or send it. You cannot type in it.</p><p>The data comes from the <strong>record source</strong>: a table or a query. So a wrong value is mended in the table, not in the report.</p><p>These notes use the jobs of a repair cafe, where helpers mend broken things.</p>",
    "terms": terms("Report", "Record source"),
    "steps": ["Open the report from the Navigation Pane and read it.", "Is a value wrong? Open the table and change it there.", "Go to another record, so that the change is saved.", "Open the report again."],
    "access": OPEN, "images": [img("table-form-or-report"), img("a-report-shows-the-newest-data")],
    "example": {"title": "The same data, a neat page", "intro": "<p>Read the report <strong>Cost list</strong>. Then open the table <strong>Repairs</strong>. What is different?</p>", "base": cafe(COST, open="Cost list"),
                "explain": ["The report shows only three of the six fields.", "The items go from A to Z in the report. In the table, they are in order of RepairID.", "The costs are the same, because there is only one copy of the data."]},
    "mistakes": [{"wrong": "Trying to type in a report", "why": "A report is only for reading.", "right": "Change the data in the table or in a form"}, {"wrong": "Printing an old report after you change the data", "why": "The paper shows the old data.", "right": "Open the report again, then print it"}],
    "practice": [
        task("Easy", "The toaster", "<p>The report <strong>Cost list</strong> says that the toaster cost $9.50. That is wrong. It was <strong>$8.50</strong>. Mend it in the right place.</p>", cafe(COST, open="Cost list"), "<p>Open the table Repairs. The toaster is record 3. Open the report again to see $8.50.</p>", ["[Open Repairs]", "Record 3 (Toaster): Cost = 8.50"], cafe(COST, rows=changed(3, Cost=8.5))),
        task("Medium", "Two mistakes", "<p>Compare the report <strong>Cost list</strong> with these notes from Sara: <em>Jeans, Clothes, $2.50. Radio, Electric, $11.</em> Mend the two costs.</p>", cafe(COST, open="Cost list"), "<p>Radio is record 6 and Jeans is record 7 in the table.</p>", ["[Open Repairs]", "Record 6 (Radio): Cost = 11", "Record 7 (Jeans): Cost = 2.50"], cafe(COST, rows=[*changed(6, Cost=11)[:6], [*R[6][:5], 2.5]]))],
    "remember": REM[1]})
C.append({
    "id": "make-a-report-with-one-click", "lesson": "make-a-report-with-one-click", "title": "Make a report with one click",
    "intro": "<p>The button <strong>Report</strong> makes a report with all the fields of a table or query. It opens in Layout View. To read it, change to <strong>Report View</strong>.</p><p>A new report is not saved yet. Give it a name.</p>",
    "terms": terms("Report tool", "Report View"),
    "steps": ["Click the table or query in the Navigation Pane.", "Choose <strong>Create</strong> &gt; <strong>Report</strong>.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd> and type a name.", "Click <strong>Report View</strong> to read the report."],
    "access": ONE, "images": [img("report-in-one-click"), img("three-views-of-a-report")],
    "example": {"title": "A table and a query", "intro": "<p>Click the table <strong>Repairs</strong>, and then <strong>Report</strong>. Then do the same with the query <strong>Wood jobs</strong>. Compare the two reports.</p>", "base": cafe(query=True, queries=[WOOD]),
                "explain": ["The first report has 6 columns and 7 lines of data.", "The second report has 3 columns and 2 lines, because the query finds only the wood jobs.", "The title is the name of the table or query. You can change it."]},
    "mistakes": [{"wrong": "Clicking Report with the wrong table selected", "why": "The report shows the wrong data.", "right": "Close it, choose No, and click the right table first"}, {"wrong": "Closing the report and choosing No", "why": "Then the new report is lost.", "right": "Press Ctrl + S and type a name"}],
    "practice": [
        task("Easy", "Every job", "<p>Make a report with all the fields of the table <strong>Repairs</strong>. Save it as <strong>All repairs</strong>.</p>", cafe(), "<p>Click Repairs, click Report, and press Ctrl + S.</p>", ["[Create a report for Repairs]", "[Save Report1 as All repairs]"], cafe(rep("All repairs", *TOOL, title="Repairs"))),
        task("Medium", "Only the wood jobs", "<p>Noah wants a report about the wood jobs. Use the query <strong>Wood jobs</strong>. Save the report as <strong>Wood report</strong>.</p>", cafe(query=True, queries=[WOOD]), "<p>Click the query, not the table. The report has the fields Item, Helper and Cost.</p>", ["[Create a report for Wood jobs]", "[Save Report1 as Wood report]"], cafe(report("Wood report", *[[c, {"width": 12}] for c in ("Item", "Helper", "Cost")], of="Wood jobs", title="Wood jobs"), query=True, queries=[WOOD]))],
    "remember": REM[2]})
C.append({
    "id": "report-wizard", "lesson": "report-wizard", "title": "Report Wizard: fields and sort order",
    "intro": "<p>The <strong>Report Wizard</strong> asks five questions: which fields, which groups, which order, which layout and which title. It saves the report for you.</p><p>A report has its own order. The table stays as it is.</p>",
    "terms": terms("Report Wizard", "Report title"),
    "steps": ["Choose <strong>Create</strong> &gt; <strong>Report Wizard</strong>.", "Double-click the fields in the order that you want.", "Leave the groups empty for one long list.", "Choose the sort order.", "Choose Portrait or Landscape.", "Type a clear title and click <strong>Finish</strong>."],
    "access": WIZ, "images": [img("report-wizard-steps"), img("a-report-has-its-own-order")],
    "example": {"title": "From cheap to expensive", "intro": "<p>This report is in Layout View. Click <strong>Group &amp; Sort</strong> and sort it by <strong>Cost</strong>, Smallest to Largest. Then try Largest to Smallest.</p>", "base": cafe(rep("Cost list", "Item", "Cost", title="What the repairs cost", view="layout"), open="Cost list"),
                "explain": ["From small to large, the jeans are at the top, with $2.00.", "From large to small, the radio is at the top, with $12.00.", "Look at the table: its order did not change."]},
    "mistakes": [{"wrong": "A title such as Report1", "why": "Nobody knows what the page is about.", "right": "A title such as What the repairs cost"}, {"wrong": "Sorting the table to change a report", "why": "A report has an order of its own.", "right": "Use Group & Sort in the report"}],
    "practice": [
        task("Easy", "From A to Z", "<p>Sort this report by <strong>Item</strong>, A to Z, and give it the title <strong>Repairs from A to Z</strong>. Save it.</p>", cafe(rep("Item list", "Item", "Kind", "Helper", title="Report1", view="layout"), open="Item list"), "<p>Desk lamp is at the top now, and Winter coat is at the end.</p>", ["Report title: Repairs from A to Z", "[Sort by Item]", "[Save Item list]"], cafe(rep("Item list", "Item", "Kind", "Helper", title="Repairs from A to Z", sort=[["Item"]]))),
        task("Medium", "The big jobs first", "<p>Use the Report Wizard. Choose <strong>Item</strong>, <strong>Helper</strong> and <strong>Cost</strong>, with no groups. Sort by <strong>Cost</strong>, Largest to Smallest. Leave Portrait. The title is <strong>The most expensive repairs</strong>.</p>", cafe(open="Repairs"), "<p>The radio is at the top, with $12.00. Change the second list beside Sort by.</p>", ["[Report Wizard: Repairs; Item, Helper, Cost; Sort = Cost (desc); Portrait; The most expensive repairs]"], cafe(fitted("The most expensive repairs", ("Item", 13), ("Helper", 6), ("Cost", 6), sort=[["Cost", "desc"]])))],
    "remember": REM[3]})
C.append({
    "id": "group-records", "lesson": "group-records", "title": "Group records",
    "intro": "<p>A <strong>group</strong> puts records with the same value together. The <strong>group header</strong> above it shows the value.</p><p>Choose a field with only a few different values, such as a kind, a class or a town.</p>",
    "terms": terms("Group", "Group header"),
    "steps": ["Open the report in <strong>Layout View</strong>.", "Right-click a value in the column for the groups.", "Choose <strong>Group On</strong>.", "Click <strong>Group &amp; Sort</strong> to put the records in each group in order.", "Save the report."],
    "access": GRP, "images": [img("put-the-records-in-groups"), img("which-field-makes-good-groups")],
    "example": {"title": "Three ways to group", "intro": "<p>Group this report by <strong>Kind</strong>. Then try <strong>Helper</strong>, and then <strong>Item</strong>. Which one is not helpful?</p>", "base": cafe(rep("Job list", "Item", "Kind", "Helper", title="Jobs", view="layout"), open="Job list"),
                "explain": ["Kind makes 3 groups: Clothes, Electric and Wood.", "Helper makes 3 groups too: Ivy, Noah and Sara.", "Item makes 7 groups with one record each. That does not help anyone."]},
    "mistakes": [{"wrong": "Groups by an ID field", "why": "Every ID is different, so each group has only one record.", "right": "Group by a field with the same value in many records"}, {"wrong": "Dog, dog and Dogs in the same field", "why": "Dogs is a different value, so it gets its own group.", "right": "Use a drop-down list in the table"}],
    "practice": [
        task("Easy", "Jobs for each helper", "<p>Group this report by <strong>Helper</strong>. Save it.</p>", cafe(rep("Job list", "Item", "Helper", "Cost", title="Jobs for each helper", view="layout"), open="Job list"), "<p>Helper moves to the left. Ivy has 3 jobs, Noah has 2 and Sara has 2.</p>", ["[Group On Helper]", "[Save Job list]"], cafe(rep("Job list", "Helper", "Item", "Cost", title="Jobs for each helper", group="Helper"))),
        task("Medium", "Kinds of jobs", "<p>Use the Report Wizard. Choose <strong>Kind</strong>, <strong>Item</strong> and <strong>Cost</strong>. Group on <strong>Kind</strong>, and sort by <strong>Item</strong>, A to Z. Leave Portrait. The title is <strong>Repairs by kind</strong>.</p>", cafe(open="Repairs"), "<p>The groups are Clothes, Electric and Wood. In Electric, the order is Desk lamp, Radio, Toaster.</p>", ["[Report Wizard: Repairs; Kind, Item, Cost; Group = Kind; Sort = Item; Portrait; Repairs by kind]"], cafe(fitted("Repairs by kind", ("Kind", 8), ("Item", 13), ("Cost", 6), group="Kind", sort=[["Item"]])))],
    "remember": REM[4]})
C.append({
    "id": "count-and-total", "lesson": "count-and-total", "title": "Count and total",
    "intro": "<p><strong>Count Records</strong> tells you how many records there are. <strong>Sum</strong> adds up the numbers in a field.</p><p>With groups, you get a <strong>group total</strong> under each group and a <strong>grand total</strong> at the end.</p>",
    "terms": terms("Count Records", "Sum", "Group total", "Grand total"),
    "steps": ["Open the report in <strong>Layout View</strong>.", "Click a value in the column.", "Click <strong>Totals</strong>. Choose <strong>Sum</strong> for how much, or <strong>Count Records</strong> for how many.", "Check the grand total. Is it possible?", "Save the report."],
    "access": TOT, "images": [img("count-or-sum"), img("group-totals-and-the-grand-total")],
    "example": {"title": "How much for each kind?", "intro": "<p>Add a <strong>Sum</strong> of <strong>Cost</strong> to this report. Then add <strong>Count Records</strong> on Item.</p>", "base": cafe(rep("Kind report", "Kind", "Item", "Cost", title="Repairs by kind", group="Kind", sort=[["Item"]], view="layout"), open="Kind report"),
                "explain": ["Clothes cost $5.00, Electric $25.50 and Wood $8.50.", "The grand total is $39.00.", "There are 7 repairs: 2, 3 and 2."]},
    "mistakes": [{"wrong": "A sum of RepairID", "why": "An ID is a name, not an amount. The answer means nothing.", "right": "Count Records to know how many"}, {"wrong": "Looking for Sum in a text field", "why": "You cannot add up words.", "right": "Sum works on numbers and money"}],
    "practice": [
        task("Easy", "How many jobs?", "<p>Add a <strong>count</strong> of the records on <strong>Item</strong>. Save the report.</p>", cafe(rep("Helper report", "Helper", "Item", title="Who mends what?", group="Helper", view="layout"), open="Helper report"), "<p>Ivy 3, Noah 2, Sara 2, and 7 in all.</p>", ["[Total Item: Count Records]", "[Save Helper report]"], cafe(rep("Helper report", "Helper", "Item", title="Who mends what?", group="Helper", totals=[["Item", "Count Records"]]))),
        task("Medium", "The wrong total", "<p>This report adds up the numbers of the repairs. Take that sum away. Add a <strong>sum</strong> of <strong>Cost</strong>, and save the report.</p>", cafe(rep("Money report", "RepairID", "Item", "Cost", title="What did we pay?", totals=[["RepairID", "Sum"]], view="layout"), open="Money report"), "<p>28 was the sum of 1 to 7, and it means nothing. The cafe paid $39.00.</p>", ["[Take away total RepairID: Sum]", "[Total Cost: Sum]", "[Save Money report]"], cafe(rep("Money report", "RepairID", "Item", "Cost", title="What did we pay?", totals=[["Cost", "Sum"]])))],
    "remember": REM[5]})
C.append({
    "id": "make-it-fit-the-page", "lesson": "make-it-fit-the-page", "title": "Make it fit the page",
    "intro": "<p><strong>Print Preview</strong> shows the pages as they look on paper. Look at them before you print.</p><p>Cut-off words and <strong>####</strong> mean that a column is too narrow. An extra page with one column means that the report is too wide.</p>",
    "terms": terms("Print Preview", "Portrait and landscape", "PDF"),
    "steps": ["Click <strong>Print Preview</strong> and look at every page.", "Is a column too narrow? Make it wider in Layout View.", "Is the report too wide? Make other columns narrower, or click <strong>Landscape</strong>.", "Save the report.", "Click <strong>PDF or XPS</strong>, type a name and click <strong>Publish</strong>."],
    "access": FIT, "images": [img("print-preview-finds-problems"), img("portrait-or-landscape"), img("a-pdf-for-people-without-access")],
    "example": {"title": "One page or two?", "intro": "<p>This report is open in Print Preview. How many pages are there? Click <strong>Landscape</strong>, and look again.</p>", "base": cafe(rep("All repairs", *TOOL, title="All the repairs", view="preview"), open="All repairs"),
                "explain": ["In portrait, the last column is on page 2.", "In landscape, everything is on one page.", "You can also go to Layout View and make some columns narrower."]},
    "mistakes": [{"wrong": "Deleting a date because it shows ####", "why": "The date is fine. The column is too narrow.", "right": "Make the column wider"}, {"wrong": "Sending the .accdb file to everybody", "why": "People need Access to open it, and they get all your data.", "right": "Send a PDF of the report"}],
    "practice": [
        task("Easy", "Turn the page", "<p>Turn this report to <strong>Landscape</strong>, so that it fits on one page. Save it.</p>", cafe(rep("All repairs", *TOOL, title="All the repairs", view="preview"), open="All repairs"), "<p>Click Landscape and then Save. There is one page now.</p>", ["[Landscape]", "[Save All repairs]"], cafe(rep("All repairs", *TOOL, title="All the repairs", landscape=True))),
        task("Medium", "Only #### signs", "<p>Nobody can read the days and the costs. Make <strong>RepairDay</strong> 12 characters wide and <strong>Cost</strong> 8 characters wide: click <strong>Wider</strong> until every value is there. Then save the report.</p>", cafe(rep("Day list", "Item", ["RepairDay", {"width": 6}], ["Cost", {"width": 4}], title="Repairs by day", sort=[["RepairDay"]], view="layout"), open="Day list"), "<p>Three clicks on Wider for RepairDay and two for Cost are enough. A date such as 10-Oct-2026 needs 11 characters.</p>", ["Column RepairDay: Width = 12", "Column Cost: Width = 8", "[Save Day list]"], cafe(rep("Day list", "Item", ["RepairDay", {"width": 12}], ["Cost", {"width": 8}], title="Repairs by day", sort=[["RepairDay"]])))],
    "remember": REM[6]})

if __name__ == "__main__":
    (PC / "notes-8.json").write_text(json.dumps({
        "title": "Section 8 Notes: Reports",
        "summary": "Detailed notes for Access Basic Section 8: what a report is for, the Report tool, the Report Wizard, groups, counts and totals, Print Preview and PDF, with diagrams, databases to try and practice tasks.",
        "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote notes-8.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
