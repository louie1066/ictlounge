"""Builds content/access-course/notes-4.json (Access Basic, Section 4 notes). Run: python3 scripts/make_access_notes4.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables; scripts/test_access_tasks.js compares them.
A finished table shows the records in the order that you see them, without the hidden ones."""
import json

from make_access_section1 import PC, img, table
from make_access_section4 import CLEAR, FIND, MATCH, REM, SELECT, SORT, SORT2, T, TICKS


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do=None, solution=None):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, **({"do": do, "solution": solution} if do else {})}


def shop(rows=None, lock=True, extra=None, **kw):   # the Bikes table of a hire shop. extra: more of the table, such as a filter
    return {"file": "bike-hire", "tables": [table("Bikes", BF, *(B if rows is None else rows), lock=lock, **(extra or {}))], "tools": [], **kw}


def done(*ids, **change):   # the finished table: these bikes in this order
    return {"file": "bike-hire", "tables": [table("Bikes", BF, *[change.get(f"b{i}", B[i - 1]) for i in ids])]}


BF = [["BikeID", "auto"], ["BikeName", "text"], ["Kind", "text"], ["DayPrice", "money"], ["IsOut", "yesno"]]
B = [[1, "Red Arrow", "Road", 18, False], [2, "Mud Runner", "Mountain", 24, True], [3, "City Breeze", "Town", 12, False], [4, "Hill Hopper", "Mountain", 20, False], [5, "Blue Arrow", "Road", 16, True], [6, "Little Bell", "Town", 9, False]]
C = []
C.append({
    "id": "sort-records", "lesson": "sort-records", "title": "Sorting records",
    "intro": "<p>A sort puts the records in order by one field. The whole record moves, so the facts stay together.</p><ul><li><strong>Ascending:</strong> A to Z, smallest to largest, oldest to newest</li><li><strong>Descending:</strong> Z to A, largest to smallest, newest to oldest</li></ul><p>These notes use the table of a bike hire shop.</p>",
    "terms": terms("Sort", "Ascending", "Descending"),
    "steps": ["Click any value in the field that you want to sort.", "Click <strong>Ascending</strong> or <strong>Descending</strong> on the Home tab.", "Look at the first and the last record. Is this the order that you want?", "Click <strong>Remove Sort</strong> to go back to the first order."],
    "access": SORT, "images": [img("sort-moves-whole-records"), img("ascending-and-descending")],
    "example": {"title": "The cheapest and the dearest bike", "intro": "<p>Click a price. Sort in ascending order, then in descending order. Look at the first record each time.</p>", "base": shop(sort=True),
                "explain": ["Ascending: Little Bell is first, for $9.", "Descending: Mud Runner is first, for $24.", "The name, the kind and the price of a bike always stay together."]},
    "mistakes": [{"wrong": "Clicking Ascending with the cursor in a different field", "why": "Access sorts the field that you are in.", "right": "Click a value in the right field first"}, {"wrong": "Ascending to see the newest date first", "why": "Ascending starts with the oldest date.", "right": "Descending"}],
    "practice": [
        task("Easy", "A to Z", "<p>Sort the bikes by <strong>BikeName</strong>, from A to Z. Which bike is first?</p>", shop(sort=True), "<p>Click a name, then Ascending. Blue Arrow is first.</p>", ["[Sort BikeName: A to Z]"], done(5, 3, 4, 6, 2, 1)),
        task("Medium", "The dearest first", "<p>A visitor wants the best bike, and the price does not matter. Put the bikes in order of price, with the highest price first.</p>", shop(sort=True), "<p>From high to low is descending. Mud Runner is first.</p>", ["[Sort DayPrice: Largest to Smallest]"], done(2, 4, 1, 5, 3, 6))],
    "remember": REM[1]})
C.append({
    "id": "sort-by-two-fields", "lesson": "sort-by-two-fields", "title": "Sorting by two fields",
    "intro": "<p>When many records have the same value, a second field can put them in order. The <strong>main</strong> field makes the groups. The <strong>second</strong> field sorts inside each group.</p>",
    "terms": terms("Main sort field", "Second sort field"),
    "steps": ["Decide which field makes the groups. That is the main field.", "Sort the <strong>second</strong> field first.", "Sort the <strong>main</strong> field last.", "Check one group: is it in the right order inside?"],
    "access": SORT2, "images": [img("sort-by-two-fields"), img("second-field-first")],
    "example": {"title": "By kind, then by price", "intro": "<p>This table is sorted by Kind, and then by DayPrice. Look at the two mountain bikes.</p>", "base": shop(extra={"sort": [["Kind"], ["DayPrice"]]}, sort=True),
                "explain": ["Kind is the main field: Mountain, Road, Town.", "In each kind, the cheapest bike is first.", "To make this order, sort DayPrice first and Kind last."]},
    "mistakes": [{"wrong": "Sorting the main field first", "why": "The last sort is the strongest, so the wrong field makes the groups.", "right": "Second field first, main field last"}, {"wrong": "A second field when every value is different", "why": "If no two records have the same value, there is nothing left to decide.", "right": "One sort is enough"}],
    "practice": [
        task("Easy", "Which one is the main field?", "<p>Look at this table. It is sorted by two fields. Which one is the main field, and which one is the second?</p>", shop(extra={"sort": [["Kind"], ["BikeName"]]}), "<p>Kind is the main field: the kinds are together. BikeName is the second field: in each kind, the names go from A to Z.</p>"),
        task("Medium", "The price list", "<p>Make a price list: by <strong>Kind</strong> from A to Z, and in each kind the <strong>highest</strong> price first.</p>", shop(sort=True), "<p>Sort DayPrice in descending order. Then sort Kind in ascending order.</p>", ["[Sort DayPrice: Largest to Smallest]", "[Sort Kind: A to Z]"], done(2, 4, 1, 5, 3, 6))],
    "remember": REM[2]})
C.append({
    "id": "find-a-record", "lesson": "find-a-record", "title": "Finding a record",
    "intro": "<p>Find looks for a value and takes you to the record. All the other records stay where they are.</p><p>The setting <strong>Match</strong> decides how much of the field must be the same.</p>",
    "terms": terms("Find", "Whole Field", "Any Part of Field"),
    "steps": ["Click a value in the field that you want to search.", "Click <strong>Find</strong> or press <kbd>Ctrl</kbd> + <kbd>F</kbd>.", "Type the value in <strong>Find What</strong>.", "Choose <strong>Whole Field</strong> or <strong>Any Part of Field</strong>.", "Click <strong>Find Next</strong>. Click it again for the next match."],
    "access": FIND, "images": [img("find-goes-to-a-record"), img("whole-field-or-any-part")],
    "example": {"title": "Two arrows", "intro": "<p>Look for <strong>arrow</strong> in BikeName. Try Whole Field first, then Any Part of Field. Click Find Next until Access finishes.</p>", "access": MATCH, "base": shop(find=True),
                "explain": ["Whole Field finds nothing, because no bike is called just Arrow.", "Any Part of Field stops at Red Arrow, and then at Blue Arrow.", "After the last match, Access says that it has finished searching."]},
    "mistakes": [{"wrong": "Whole Field when you know only a part of the name", "why": "Everything in the field must match.", "right": "Any Part of Field"}, {"wrong": "Looking for a name while the cursor is in the price field", "why": "Find looks in the current field.", "right": "Click a name first, or look in all the fields"}],
    "practice": [
        task("Easy", "Will Access find it?", "<p>You look for <strong>City</strong> in BikeName with Whole Field. Does Access find City Breeze? What if you use Any Part of Field?</p>", shop(), "<p>With Whole Field: no, because the name has a second word. With Any Part of Field: yes.</p>"),
        task("Medium", "A new price", "<p>Find the bike <strong>Hill Hopper</strong> and change its price to <strong>22</strong>.</p>", shop(lock=False, find=True), "<p>Click a name, open Find and type Hill Hopper. It is record 4. Then change the price.</p>", ["[Find Hill Hopper in BikeName]", "Record 4 (Hill Hopper): DayPrice = 22"], done(1, 2, 3, 4, 5, 6, b4=[4, "Hill Hopper", "Mountain", 22, False]))],
    "remember": REM[3]})
C.append({
    "id": "filter-by-one-value", "lesson": "filter-by-one-value", "title": "Filtering by one value",
    "intro": "<p>A filter shows the records that match and hides the others. Nothing is deleted.</p><p>With <strong>filter by selection</strong>, you click a value in the table and use it as the filter.</p>",
    "terms": terms("Filter", "Filter by selection"),
    "steps": ["Click a value that you want to see, such as Road.", "Click <strong>Selection</strong>.", "Choose <strong>Equals</strong> to see only these records, or <strong>Does Not Equal</strong> to see all the others.", "Look at the number of records under the table.", "Click <strong>Toggle Filter</strong> to switch the filter off."],
    "access": SELECT, "images": [img("filter-hides-records"), img("filter-by-selection-steps")],
    "example": {"title": "Only the road bikes", "intro": "<p>This table has a filter on Kind. Click <strong>Toggle Filter</strong> two times and watch the number under the table.</p>", "base": shop(extra={"filter": {"Kind": ["Road"]}}, filter=True),
                "explain": ["With the filter you see 2 records.", "Without it you see all 6.", "The bikes were in the table all the time."]},
    "mistakes": [{"wrong": "Typing the missing records again", "why": "They are only hidden. Now you have them twice.", "right": "Look for the word Filtered first"}, {"wrong": "Clicking the value that you do not want, and then Equals", "why": "You see only the wrong records.", "right": "Choose Does Not Equal"}],
    "practice": [
        task("Easy", "Town bikes", "<p>Show only the <strong>Town</strong> bikes. How many are there?</p>", shop(filter=True), "<p>Click Town, then Selection, then Equals \"Town\". There are 2.</p>", ["[Selection Kind: Equals Town]"], done(3, 6)),
        task("Medium", "No mountains here", "<p>A visitor wants any bike that is <strong>not</strong> a mountain bike. Show these bikes.</p>", shop(filter=True), "<p>Click Mountain, then Selection, then Does Not Equal \"Mountain\". You see 4 bikes.</p>", ["[Selection Kind: Does Not Equal Mountain]"], done(1, 3, 5, 6))],
    "remember": REM[4]})
C.append({
    "id": "filter-by-more-fields", "lesson": "filter-by-more-fields", "title": "Filtering by more fields, and clearing filters",
    "intro": "<p>The <strong>filter list</strong> has a tick box for each value. In one list, a record needs only one of the ticked values.</p><p>You can also filter two fields. Then a record must match <strong>both</strong> filters.</p>",
    "terms": terms("Filter list", "Clear All Filters"),
    "steps": ["Click the arrow beside a field name.", "Click <strong>(Select All)</strong> to take all the ticks away.", "Tick the values that you want and click OK.", "Do the same with a second field, if you need to.", "At the end, click <strong>Clear All Filters</strong>."],
    "access": TICKS, "images": [img("filter-list-ticks"), img("two-filters-both-match"), img("toggle-or-clear")],
    "example": {"title": "Road bikes that you can take now", "intro": "<p>This table has two filters: Kind is Road, and IsOut is No. Click <strong>Clear All Filters</strong> to see all the bikes.</p>", "access": CLEAR, "base": shop(extra={"filter": {"Kind": ["Road"], "IsOut": [False]}}, filter=True),
                "explain": ["Only Red Arrow matches both filters.", "Blue Arrow is a road bike too, but somebody has it today.", "After Clear All Filters, you see 6 bikes and the words No Filter."]},
    "mistakes": [{"wrong": "Two filters, to see road bikes and also all bikes that are out", "why": "Two filters show only the records that match both.", "right": "Use one filter at a time"}, {"wrong": "Leaving a filter on when your work is done", "why": "The next person thinks that records are missing.", "right": "Clear All Filters"}],
    "practice": [
        task("Easy", "Two kinds", "<p>Show the <strong>Road</strong> bikes and the <strong>Town</strong> bikes together.</p>", shop(filter=True), "<p>Open the list of Kind. Take all the ticks away, then tick Road and Town.</p>", ["[Filter Kind: Road; Town]"], done(1, 3, 5, 6)),
        task("Medium", "Free for today", "<p>Show the <strong>Mountain</strong> and <strong>Town</strong> bikes that are <strong>not</strong> out. How many can a visitor choose from?</p>", shop(filter=True), "<p>You need two filters: Kind with two ticks, and IsOut with only No. There are 3 bikes.</p>", ["[Filter Kind: Mountain; Town]", "[Filter IsOut: No]"], done(3, 4, 6)),
        task("Medium", "Bring them back", "<p>This table shows only 2 of the 6 bikes. Take all the filters away.</p>", shop(extra={"filter": {"IsOut": [True]}}, filter=True), "<p>Click Clear All Filters. Toggle Filter would only switch the filter off.</p>", ["[Clear All Filters]"], done(1, 2, 3, 4, 5, 6))],
    "remember": REM[5]})

(PC / "notes-4.json").write_text(json.dumps({
    "title": "Section 4 Notes: Find, Sort and Filter",
    "summary": "Detailed notes for Access Basic Section 4: sorting by one and two fields, Find, filter by selection, the filter list and clearing filters, with diagrams, databases to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-4.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
