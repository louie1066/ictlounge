"""Builds content/flowchart-course-2/notes-6.json (Flowcharts Advanced, Section 6 notes: the same methods in full, for revision and printing).
Key word cards, alt text and Remember points come from make_flowchart2_section6.py, and every answer comes from js/flowchart-course.js. Run: python3 scripts/make_flowchart2_notes6.py"""
from make_flowchart2_notes1 import stask
from make_flowchart2_notes2 import im
from make_flowchart2_section1 import FC2, rows, signs
from make_flowchart2_section6 import CARDS, EIGHT, FALLING, LOCKERS, MARK, REM26, T26, TICKETS, finds, show, written
from make_flowchart_notes1 import save_notes
from make_flowchart_notes3 import bad, points


def terms(*names):
    return [{"term": T26[n]["word"], "say": T26[n]["say"], "eg": T26[n]["eg"]} for n in names]


def gtask(level, title, text, method, name, items, *explain, **more):
    """A search or a sort: the learner writes the stages. The answer is worked out, not typed."""
    spec = show(method, name, items, **more)
    got = written(spec)[0]
    lines = [", ".join(map(str, got[0][0]))] if method == "binary" else [f"Stage {k}: " + " | ".join(", ".join(map(str, g)) for g in r) for k, r in enumerate(got[1:], 1)]
    answer = f"<p>Check these values: <strong>{lines[0]}</strong></p>" if method == "binary" else "<ul>" + "".join(f"<li>{x}</li>" for x in lines) + "</ul>"
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": {"stages": {**spec, "task": True}}, "solution": {"list": answer}, "explain": '<ul class="pc-points">' + "".join(f"<li>{signs(e)}</li>" for e in explain) + "</ul>"}


SEARCH, SORT = ("Linear search", "Binary search"), ("Bubble sort", "Merge sort")
CONCEPTS = [
 {"id": "binary-search-notes", "lesson": "binary-search", "title": "Binary search",
  "intro": signs("<p>A <strong>binary search</strong> finds a value in a sorted list. It looks at the middle item first. Then it throws away the half that cannot hold the value.</p>"
           "<p>Why does this work? The list is in order. If your value is larger than the middle one, it must come after it.</p>"
           + rows(("Larger than the middle", "Look after it"), ("Smaller than the middle", "Look before it"), ("The same", "Found. Stop."), heads=("Your value is", "What to do")) +
           "<p>This table is for an ascending list. In a descending list, the two sides change places.</p>"),
  "terms": terms("Binary search", "Sorted list"),
  "steps": points("Make sure that the list is sorted.", "Check the middle item.", "Is it the value? Then stop.", "If not, throw away the middle item and the wrong half.", "Do the same with the items that are left.", "Stop when no items are left: the value is not in the list."),
  "images": [im("halve-the-lockers", 500), im("sorted-or-not", 420)],
  "example": {"title": "find a locker", "intro": "<p>Choose a number to find, and press Play.</p>", "stages": show("binary", "Lockers", LOCKERS, look="lockers", pick="Find", own=True, tries=finds(41, 12, 34, 30)),
              "explain": points("41 needs three checks: 34, 56 and 41.", "34 is in the middle, so it needs only one check.", "30 is not there. After 34, 19 and 25, no items are left.")},
  "mistakes": [bad("Begin with the first item", "That is a linear search.", "Begin with the middle item"),
               bad("Use it on a list that is not sorted", "It can miss a value that is there.", "Sort the list first"),
               bad("Keep the middle item in the next half", "You checked it already.", "Throw the middle item away too")],
  "remember": REM26[1],
  "practice": [
    gtask("Easy", "Find the bus", "Buses stand in order of their numbers. Find bus <strong>28</strong>. Which numbers do you check?", "binary", "Buses", [4, 11, 17, 28, 36, 49, 52], "28 is in the middle of the seven buses.", "One check is enough.", find=28),
    gtask("Medium", "Find the page", "These pages are in order. Find page <strong>15</strong>. Which pages do you check?", "binary", "Pages", [6, 15, 22, 40, 58, 73, 91], "15 is smaller than 40, so look before 40.", "The new middle is 15.", find=15),
    gtask("Challenge", "Is seat 60 taken?", "The list shows the taken seats, in order. Search for seat <strong>60</strong>. Which seats do you check before you know that it is free?", "binary", "Taken seats", [9, 18, 27, 35, 44, 66, 80], "60 is larger than 35, so look after it.", "60 is smaller than 66, so look before it.", "Only 44 is left, and it is not 60. The seat is free.", find=60)]},

 {"id": "describe-binary-search-notes", "lesson": "describe-a-binary-search", "title": "Describe a binary search",
  "intro": signs("<p>An exam can ask you to <strong>describe</strong> the steps. Then you write sentences, not only numbers. For each check, say the middle value, compare it, and say what you throw away.</p>"
           "<p><strong>Question:</strong> Describe a binary search that finds 77 in 90, 77, 64, 50, 38, 21, 9.</p>"
           f"<ol><li>The middle value is 50. {MARK}</li><li>77 is larger, so throw away 50 and everything after it. {MARK}</li><li>The new middle is 77. {MARK}</li><li>It is the value, so stop. {MARK}</li></ol>"
           "<p>With an even number of items, two are in the middle. Take the left one every time.</p>"),
  "steps": points("Look at the order: ascending or descending?", "Write the middle value.", "Write if your value is larger or smaller.", "Write what you throw away: before or after.", "Do this again for each check.", "Write why the search stops."),
  "images": [im("describe-each-check", 560), im("two-in-the-middle", 300)],
  "example": {"title": "a list that goes down", "intro": "<p>This list is in descending order. Choose a number to find.</p>", "stages": show("binary", "Numbers", FALLING, down=True, pick="Find", tries=finds(38, 77, 90)),
              "explain": points("38 is smaller than 50. In this list, smaller numbers come after 50.", "77 is larger than 50, so the search goes to the left.", "90 needs three checks: 50, 77 and 90.")},
  "mistakes": [bad("\u201cGo left\u201d with no reason", "The reader does not know why.", "77 is larger than 50, so look before 50"),
               bad("The left middle first, then the right one", "Do not mix the two rules.", "Take the left one every time"),
               bad("Nothing about the end", "One mark can be for the last step.", "It is the value, so stop")],
  "remember": REM26[2],
  "practice": [
    stask("Easy", "Before or after?", "The list is 70, 61, 53, 42, 30, 18, 5. The middle is 42. Where do you look for each value?", ("Before 42", "After 42"), [("61", "Before 42"), ("5", "After 42"), ("30", "After 42"), ("70", "Before 42")], "The list goes down. Larger values come first, so they are before 42."),
    gtask("Medium", "Going down", "This list is in descending order. Find <strong>18</strong>. Which values do you check?", "binary", "Numbers", [70, 61, 53, 42, 30, 18, 5], "18 is smaller than 42, so it comes after 42.", "The new middle is 18.", down=True, find=18),
    gtask("Challenge", "Eight prices", "There are 8 prices in ascending order. Find <strong>25</strong>. Which prices do you check?", "binary", "Prices", [2, 5, 9, 14, 20, 25, 31, 40], "14 and 20 are in the middle, so take 14.", "20, 25, 31 and 40 are left. Take the left middle one, 25.", find=25)]},

 {"id": "insertion-sort-notes", "lesson": "insertion-sort", "title": "Insertion sort",
  "intro": signs("<p>An <strong>insertion sort</strong> works like cards in your hand. The left part of the list is sorted. You take the next item and put it in its place there.</p>"
           "<p>To make room, larger items move one place to the right. For descending order, smaller items move.</p>"
           + rows(("Start", "<strong>6</strong>, 3, 8, 2, 5"), ("1", "<strong>3, 6</strong>, 8, 2, 5"), ("2", "<strong>3, 6, 8</strong>, 2, 5"), ("3", "<strong>2, 3, 6, 8</strong>, 5"), ("4", "<strong>2, 3, 5, 6, 8</strong>"), heads=("Stage", "The list (the sorted part is bold)"))),
  "terms": terms("Insertion sort"),
  "steps": points("The first item is already sorted.", "Take the next item.", "Compare it with the items before it, from right to left.", "Move each larger item one place to the right.", "Put your item in the empty place.", "Write the whole list. Then take the next item."),
  "images": [im("insert-a-card", 520), im("insertion-stages", 470)],
  "example": {"title": "sort five cards", "intro": "<p>Press Play. The card with the orange edge is the one in your hand.</p>", "stages": show("insertion", "Cards", CARDS, pick="Order", tries=[{"label": "Ascending"}, {"label": "Descending", "down": True}]),
              "explain": points("5 items need 4 stages.", "8 is already in its place, so the list stays the same. Still write this stage.", "2 is the smallest, so it goes to the front.")},
  "mistakes": [bad("Begin with the first item", "One item alone is already sorted.", "Begin with the second item"),
               bad("Leave out a stage that looks the same", "You can lose a mark.", "Write a line for every item"),
               bad("Swap the item with the first one", "That breaks the order of the sorted part.", "Move the larger items to the right")],
  "remember": REM26[3],
  "practice": [
    gtask("Easy", "Three ages", "Sort these ages into ascending order with an insertion sort. Write each stage.", "insertion", "Ages", [14, 9, 11], "9 goes before 14.", "11 goes between 9 and 14."),
    gtask("Medium", "Four scores", "Sort these scores into <strong>descending</strong> order. Write each stage.", "insertion", "Scores", [30, 45, 20, 50], "45 goes before 30.", "20 is the smallest, so it stays in its place.", "50 goes to the front.", down=True),
    gtask("Challenge", "Five heights", "Five plants have these heights in cm. Sort them into ascending order. Write each stage.", "insertion", "Plants", [18, 25, 7, 21, 10], "25 stays in its place, but write the stage.", "7 goes to the front.", "10 goes past 25, 21 and 18.")]},

 {"id": "merge-sort-notes", "lesson": "merge-sort", "title": "Merge sort",
  "intro": signs("<p>To <strong>merge</strong> is to join two sorted lists into one sorted list. Compare only the first item of each list, and take the smaller one.</p>"
           "<p>A <strong>merge sort</strong> splits the list until every item is alone. A list with one item is always sorted. Then it merges the lists in pairs, again and again.</p>"
           + rows(("Start", "5 | 2 | 8 | 1"), ("Stage 1", "2 5 | 1 8"), ("Stage 2", "1 2 5 8"), heads=("Stage", "The lists")) +
           "<p>If one list has no partner, it waits. Write it again in the next stage.</p>"),
  "terms": terms("Merge", "Merge sort"),
  "steps": points("Split the list until every item is alone.", "Merge the lists in pairs.", "Compare the first item of each list, and take the smaller one.", "If one list is empty, take the rest of the other one.", "Write all the lists. Then merge again, until there is one list."),
  "images": [im("merge-two-queues", 480), im("split-then-merge", 500)],
  "example": {"title": "four numbers, then eight", "intro": "<p>With 4 numbers, you see every comparison. With 8 numbers, each step is one whole merge.</p>", "stages": show("merge", "Numbers", TICKETS, pick="Sort", tries=[{"label": "4 numbers"}, {"label": "8 numbers", "list": EIGHT, "quick": True}]),
              "explain": points("Splitting does not sort anything. Merging does.", "4 numbers need 2 stages.", "8 numbers need 3 stages.")},
  "mistakes": [bad("2 5 and 1 8 become 2 5 1 8", "This only joins the lists.", "2 5 and 1 8 become 1 2 5 8"),
               bad("Sort up, then turn the list round", "The stages do not show descending order.", "Use descending order in every stage"),
               bad("Leave out the list with no partner", "A number is lost.", "Write it again in the next stage")],
  "remember": REM26[4],
  "practice": [
    gtask("Easy", "Four tickets", "Sort these tickets into ascending order with a merge sort. Write each stage.", "merge", "Tickets", [7, 4, 2, 9], "7 and 4 become 4, 7. The pair 2, 9 is already in order.", "Then compare 4 and 2, 4 and 9, and 7 and 9."),
    gtask("Medium", "Five numbers", "Sort these 5 numbers into ascending order. One list has no partner! Write each stage.", "merge", "Numbers", [8, 5, 1, 6, 3], "3 has no partner, so it waits for two stages.", "In stage 3, 3 goes between 1 and 5."),
    gtask("Challenge", "Eight scores", "Sort these scores into <strong>descending</strong> order. Write each stage.", "merge", "Scores", [15, 40, 22, 9, 31, 60, 18, 27], "Take the larger first item every time.", "8 numbers need 3 stages.", down=True)]},

 {"id": "compare-methods-notes", "lesson": "which-method-is-best", "title": "Compare the methods",
  "intro": signs("<p><strong>Efficiency</strong> is about time and memory. A good method needs few checks, and not too much memory.</p>"
           "<p>These are the <strong>most</strong> checks in a search:</p>"
           + rows(("7", "7", "3"), ("1000", "1000", "10"), ("1,000,000", "1,000,000", "20"), heads=("Items", "Linear search", "Binary search")) +
           "<p>These are the comparisons that sort 1000 items:</p>"
           + rows(("Backwards", "999,000", "about 5,000"), ("Already sorted", "999", "about 5,000"), heads=("Order at the start", "Bubble sort", "Merge sort"))),
  "terms": terms("Efficiency"),
  "steps": points("Do you want to find something, or put things in order?", "To find: is the list sorted?", "Sorted: use a binary search. Not sorted: use a linear search, or sort it first.", "To sort: is the list long and mixed? Use a merge sort.", "Is there little memory, or is the list almost sorted? Think about a bubble sort."),
  "images": [im("choose-a-search", 350), im("halve-a-thousand", 520), im("memory-for-a-sort", 430)],
  "example": {"title": "how many checks?", "intro": "<p>Find 63, and then 12. Count the checks. How many does a linear search need?</p>", "stages": show("binary", "Lockers", LOCKERS, look="lockers", pick="Find", tries=finds(63, 12)),
              "explain": points("63 is the last item. A linear search needs 7 checks, and a binary search needs 3.", "12 is the first item. A linear search finds it with 1 check.", "Compare the most checks: 7 and 3.")},
  "mistakes": [bad("\u201cA binary search is always better\u201d", "It does not work on a list that is not sorted.", "It is better for long, sorted lists"),
               bad("\u201cA merge sort is faster\u201d and nothing more", "Say when, and say why.", "It needs fewer comparisons for a long, mixed list"),
               bad("Write about only one method", "To compare, you need both.", "Write a sentence about each method")],
  "remember": REM26[5],
  "practice": [
    stask("Easy", "Choose the search", "You search each list one time. Which search is better?", SEARCH, [("2000 surnames from A to Z", "Binary search"), ("Toys in a big box", "Linear search"), ("800 dates in order", "Binary search"), ("30 mixed numbers", "Linear search")], "A binary search needs a sorted list."),
    stask("Medium", "Choose the sort", "Which sort fits each job better?", SORT, [("A million mixed numbers, and a lot of memory", "Merge sort"), ("20 numbers, and almost no free memory", "Bubble sort"), ("Check a list that is already in order", "Bubble sort"), ("A long list that is backwards", "Merge sort")], "A merge sort saves time on long lists. A bubble sort saves memory."),
    stask("Challenge", "True or false?", "Read each sentence slowly. Is it true?", ("True", "False"), [("A linear search works on a sorted list too", "True"), ("A binary search checks every item", "False"), ("A merge sort needs memory for a second list", "True"), ("A bubble sort always needs many passes", "False"), ("2000 items need twice as many binary checks as 1000", "False")], "2000 items need only one more check than 1000. And a bubble sort needs one pass if the list is already sorted.")]},
]

if __name__ == "__main__":
    save_notes(6, "Section 6 Notes: Faster Methods", "How a binary search, an insertion sort and a merge sort work, how to write their stages, and how to choose the best method, with worked examples and tasks.", CONCEPTS, FC2)
