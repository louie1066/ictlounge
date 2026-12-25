"""Builds content/flowchart-course-2/section-6.json (Flowcharts Advanced, Section 6 Faster Methods, an extra section after the certificate). Run: python3 scripts/make_flowchart2_section6.py
Key words, Remember boxes and examples were approved by Mark (claude/flowchart-advanced-section6-proposal.md).
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2029 to 2031, 9.3.6 to 9.3.10 (page 24): show the stages, describe the steps, compare. Learners do not draw these methods.

New here:
  show(method, name, list, ...)          the number cards that move, for a learn step (at <!--flow-->)
  stages(ask, method, name, list, ...)   the learner writes the stages. The answers come from js/flowchart-course.js, so they are never typed here
Wording: for a 13-year-old, one idea in each sentence. "Throw away" and "check" are the words that the animation uses too."""
import json
import re
import subprocess

from make_flowchart2_section1 import ALT, FC2, ROOT, choose, fill, img, learn, loop, out, quiz, rows, run, save, signs, sort
from make_flowchart2_section3b import chest_box, result, until

T26 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Binary search", "Check the middle of a sorted list. Throw away the half that cannot hold the value. Do it again.", "7 lockers: 3 checks at most"),
    ("Sorted list", "A list in order, ascending or descending.", "12, 19, 25, 34"),
    ("Insertion sort", "Take the next item and put it in the right place among the items before it.", "3, 6, 8 and 2 becomes 2, 3, 6, 8"),
    ("Merge", "Join two sorted lists into one sorted list.", "2, 5 and 1, 8 becomes 1, 2, 5, 8"),
    ("Merge sort", "Split the list into single items. Then merge them in pairs until there is one list.", "5, 2, 8, 1 becomes 1, 2, 5, 8"))}
REM26 = {k: [signs(x) for x in v] for k, v in {
    1: ["A binary search only works on a sorted list.", "Check the middle first, then throw away half."],
    2: ["Say which value you compare, and which half you throw away.", "Stop when you find the value, or when no items are left."],
    3: ["The first item is already \u201csorted\u201d. Begin with the second item.", "Write the whole list after each item is put in place."],
    4: ["Split until every item is alone. Then merge.", "When you merge, compare only the first item of each list."],
}.items()}
ALT.update({
    "halve-the-lockers": "Seven lockers in order: 12, 19, 25, 34, 41, 56 and 63. You look for 41. Check 1 is the middle, 34. 41 is larger, so 12, 19, 25 and 34 are crossed out. Check 2 is 56. 41 is smaller, so 56 and 63 are crossed out. Check 3 is 41: found.",
    "sorted-or-not": "Three lists. 12, 19, 25, 34 goes up: it is sorted in ascending order. 34, 25, 19, 12 goes down: it is sorted in descending order. 25, 12, 34, 19 goes up and down: it is not sorted.",
    "describe-each-check": "How to describe a search for 38, in four steps. 1 Name the middle: the middle value is 50. 2 Compare: 38 is smaller than 50. 3 Throw away: 50 and everything before it. 4 Do it again, or stop: the new middle is 21.",
    "two-in-the-middle": "Eight boxes: 3, 7, 11, 18, 24, 30, 42 and 55. Two are in the middle: 18 and 24. 18 is on the left, so take 18. Three boxes are before it and four boxes are after it.",
    "insert-a-card": "Sorted cards 3, 6 and 8, and the next card, 2. Step 1: take the 2. Step 2: 8, 6 and 3 each move one place to the right, so the first place is empty. Step 3: put the 2 in the empty place. Now the cards are 2, 3, 6, 8.",
    "insertion-stages": "The list 6, 3, 8, 2, 5 and its four stages. The sorted part is green and grows by one item each time. Stage 1: 3, 6, 8, 2, 5. Stage 2: 3, 6, 8, 2, 5. Stage 3: 2, 3, 6, 8, 5. Stage 4: 2, 3, 5, 6, 8.",
    "merge-two-queues": "Merge queue A, 2 and 5, with queue B, 1 and 8, in four steps. 1 Compare 2 and 1: take 1. 2 Compare 2 and 8: take 2. 3 Compare 5 and 8: take 5. 4 Only 8 is left: take 8. The new queue is 1, 2, 5, 8.",
    "split-then-merge": "A merge sort of 5, 2, 8, 1. Split: 5, 2 and 8, 1. Split again: 5, 2, 8 and 1 are alone. Merge in pairs: 2, 5 and 1, 8. Merge again: 1, 2, 5, 8.",
})


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM26[n])


def terms_of(*names):
    return [T26[n] for n in names]


def show(method, name, items, **more):
    return {"method": method, "name": name, "list": items, **more}


def stages(ask, method, name, items, explain, title="Your turn: write the stages", html="", **more):
    return {"type": "stages", "title": title, "ask": ask, "stages": show(method, name, items, task=True, **more), "explain": explain, **({"html": html} if html else {})}


def finds(*values):      # one button for each value to find
    return [{"label": str(v), "find": v} for v in values]


LOCKERS, MIXED, RUNNERS = [12, 19, 25, 34, 41, 56, 63], [34, 12, 63, 25, 56, 19, 41], [8, 14, 23, 37, 45, 58, 72]
FALLING, EVEN, CARDS = [90, 77, 64, 50, 38, 21, 9], [3, 7, 11, 18, 24, 30, 42, 55], [6, 3, 8, 2, 5]
TICKETS, EIGHT = [5, 2, 8, 1], [38, 12, 50, 7, 21, 44, 3, 16]
MARK = "<strong>(1\u00a0mark)</strong>"


# ---------- The bonus flowchart of lesson 2 ----------
def halving(low="Low ← Middle + 1"):
    return ["INPUT Find", "Found ← FALSE", "Low ← 1", "High ← 7", *until("Found = TRUE OR Low > High?", "Middle ← DIV(Low + High, 2)", *choose("Locker[Middle] = Find?", ["OUTPUT Middle", "Found ← TRUE"],
            choose("Locker[Middle] < Find?", [low], ["High ← Middle - 1"]))), *choose("Found = FALSE?", out("Not here"))]


FILL_LOCKERS = [f"Locker[{k}] ← {v}" for k, v in enumerate(LOCKERS, 1)]
HALVES = chest_box("Binary search", halving(), FILL_LOCKERS)

LESSONS = [
 {"id": "binary-search", "title": "Binary Search: Halve the List", "summary": "Find a value in a sorted list with only a few checks. Look in the middle, throw away half, and do it again.", "steps": [
    learn("A dark room with 7 lockers",
          "<p>You are at the swimming pool. Your key has the number <strong>41</strong>. There are 7 lockers, and their numbers go up from left to right.</p>"
          "<p>But the light is broken! Your small torch shows only <strong>one door</strong> at a time.</p>"
          "<p>You can start at the first door and check each one. That is a linear search, and it needs 5 checks.</p>"
          "<p>There is a faster way. Begin in the <strong>middle</strong>.</p><!--term-->",
          terms=terms_of("Binary search"), image=img("halve-the-lockers", 500), cheat=[{"code": "Binary search", "say": "Check the middle, throw away half, do it again"}]),
    learn("Why can you throw away half?",
          "<p>The door in the middle says 34. You want 41.</p>"
          "<ul><li>41 is <strong>larger</strong> than 34.</li><li>The numbers go up, so 41 must come <strong>after</strong> 34.</li><li>So it cannot be 34, or any door before it.</li></ul>"
          "<p>You looked at one door, but you can throw away <strong>four</strong>: 12, 19, 25 and 34.</p>"
          "<p>Now only 41, 56 and 63 are left. Do the same again: check the middle one.</p>",
          cheat=[{"code": "Value > middle", "say": "Ascending list: look after the middle"}, {"code": "Value < middle", "say": "Ascending list: look before the middle"}]),
    learn("Worked example: find 12",
          "<p>Now your key has the number <strong>12</strong>. Read the table one row at a time.</p>"
          + rows(("12, 19, 25, 34, 41, 56, 63", "<strong>34</strong>", "12 is smaller. Look before 34."), ("12, 19, 25", "<strong>19</strong>", "12 is smaller. Look before 19."), ("12", "<strong>12</strong>", "Found! Stop."), heads=("Items left", "Middle", "What next?")) +
          "<p>Say it in words: \u201cCheck 34, and go left. Check 19, and go left. Check 12, and stop.\u201d</p>"),
    learn("Watch it",
          "<p>Choose a number to find. The checked door has an orange edge. Doors that you throw away turn grey.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 34 needs only one check, because it is in the middle. No door needs more than three.</p>",
          stages=show("binary", "Lockers", LOCKERS, look="lockers", pick="Find", own=True, tries=finds(41, 12, 34))),
    quiz("The list is 3, 8, 15, 22, 40, 51, 60. You want to find 51. Which value do you check first?", ["22", "3", "51", "40"], 2,
         "A binary search always begins in the middle. There are three items before 22 and three items after it."),
    quiz("The list is 3, 8, 15, 22, 40, 51, 60. You want 51, and you checked 22. Which items are left?", ["40, 51, 60", "3, 8, 15", "22, 40, 51, 60", "51, 60"], 0,
         "51 is larger than 22, so throw away 22 and everything before it. 22 is finished too, because you checked it."),
    stages("Your key has the number 63. Which doors do you check? Write them in order.", "binary", "Lockers", LOCKERS,
           "63 is larger than 34, so look after 34. The middle is 56. 63 is larger again, and only 63 is left.", title="Your turn: find locker 63", html="<p>Tap the middle number first. You may not need every box.</p>", find=63),
    learn("The list must be sorted",
          "<p>When can you throw away half? Only when the numbers are in order.</p><!--term-->"
          "<p>Do you remember the two kinds of order? <strong>Ascending</strong> goes from the smallest to the largest. <strong>Descending</strong> goes from the largest to the smallest.</p>",
          terms=terms_of("Sorted list"), image=img("sorted-or-not", 420), cheat=[{"code": "Sorted list", "say": "In order: ascending or descending"}]),
    quiz("Somebody mixed up the lockers: 34, 12, 63, 25, 56, 19, 41. You use a binary search to find 19. What happens?", ["It misses 19 and says \u201cNot here\u201d", "It finds 19 in place 6", "It sorts the lockers first", "It checks all 7 lockers"], 3,
         "The middle is 25. 19 is smaller, so the search throws away the right side. But 19 is there!", title="Predict, then watch"),
    learn("Watch it go wrong",
          "<p>These lockers are not in order. Press Play.</p><!--flow-->"
          "<p>The search made no mistake in its steps. The <strong>list</strong> was wrong for this method.</p>"
          "<p>What can you do with a list that is not sorted?</p><ul><li>Use a <strong>linear search</strong>. It works in any order.</li><li>Or <strong>sort</strong> the list first. Then use a binary search.</li></ul>",
          stages=show("binary", "Mixed lockers", MIXED, look="lockers", find=19)),
    sort("Can you use a binary search here?", ("Yes", "No"),
         [("2, 5, 9, 14", "Yes"), ("7, 3, 12, 5", "No"), ("Words in a dictionary", "Yes"), ("90, 70, 40, 10", "Yes"), ("Books in a messy pile", "No"), ("Ben, Zoe, Ana, Leo", "No")],
         "A dictionary goes from A to Z, so it is sorted. 90, 70, 40, 10 is sorted too: it is in descending order.", title="Sorted or not?"),
    fill("The list is in ascending order. Tap the missing words.", ["1. Check the [[middle]] item.", "2. Is it the value? Then [[stop]].", "3. Is the value larger? Look [[after]] the item.", "4. Is the value smaller? Look [[before]] the item.", "5. Do the same with the items that are [[left]]."], ["first", "last"],
         "These five lines are the whole method. Each check throws away about half of the items."),
    stages("Runners stand in order of their shirt numbers. Find runner 23. Which numbers do you check?", "binary", "Runners", RUNNERS,
           "The middle is 37. 23 is smaller, so look before 37. The middle is now 14. 23 is larger, so only 23 is left.", title="Your turn: find the runner", find=23),
    remember(1, "You can now find a value in a sorted list with very few checks.")]},

 {"id": "describe-a-binary-search", "title": "Describe a Binary Search", "summary": "Explain each check in words, as an exam asks. Search a list that goes down, a list with 8 items, and for a value that is not there.", "steps": [
    learn("Tell a friend what to do",
          "<p>A friend is in the dark room with the lockers. You are on the phone. You must <strong>say</strong> each step.</p>"
          "<p>\u201cLook in the middle and go left\u201d is not clear enough. Which number is in the middle? Why left?</p>"
          "<p>An exam question can also say: \u201c<strong>Describe</strong> the steps of a binary search.\u201d For each check, say these things:</p>",
          image=img("describe-each-check", 560), cheat=[{"code": "Describe a check", "say": "Middle, compare, throw away, do it again"}]),
    learn("When the list goes down",
          "<p>This list is in <strong>descending</strong> order: 90, 77, 64, 50, 38, 21, 9.</p>"
          "<p>You want 38. The middle is 50, and 38 is smaller. Where are the smaller numbers? They come <strong>after</strong> 50 here!</p>"
          + rows(("Ascending: 12, 19, 25", "After", "Before"), ("Descending: 25, 19, 12", "Before", "After"), heads=("The list", "Value is larger: look", "Value is smaller: look")) +
          "<p>So look at the order of the list first. Then decide which side to throw away.</p>",
          cheat=[{"code": "Descending list", "say": "Larger values are before the middle, smaller values are after it"}]),
    learn("Watch it",
          "<p>The numbers go down from left to right. Choose a number to find.</p><!--flow-->"
          "<p><strong>What to notice:</strong> for 38, the search goes to the right. The smaller numbers are there.</p>",
          stages=show("binary", "Numbers", FALLING, down=True, pick="Find", tries=finds(38, 77, 90))),
    quiz("The list is 80, 66, 52, 45, 30, 17, 6. You want 17, and you checked 45. Which items are left?", ["30, 17, 6", "80, 66, 52", "45, 30, 17, 6", "17, 6"], 1,
         "The list goes down. 17 is smaller than 45, so it must come after 45. Throw away 45 and everything before it."),
    learn("Worked example: an answer with 4 marks",
          "<p><strong>Question:</strong> Describe the steps of a binary search that finds 38 in this list. <strong>(4 marks)</strong></p>"
          "<p>90, 77, 64, 50, 38, 21, 9</p>"
          f"<ol><li>The middle value is 50. {MARK}</li><li>38 is smaller, so throw away 50 and everything before it. {MARK}</li><li>The new middle is 21. 38 is larger, so throw away 21 and everything after it. {MARK}</li><li>Only 38 is left. It is the value, so stop. {MARK}</li></ol>"
          "<p>Every sentence has a <strong>number</strong> from the list. That makes the answer clear.</p>"),
    fill("The same list: 90, 77, 64, 50, 38, 21, 9. Describe the search for 77.", ["The middle value is [[50]].", "77 is [[larger]], so throw away 50 and everything [[after]] it.", "The new middle is [[77]].", "It is the value, so [[stop]]."], ["smaller", "before", "64"],
         "90, 77 and 64 are left after the first check. 77 is in the middle, so two checks are enough.", title="Your turn: describe it"),
    learn("What if the value is not there?",
          "<p>Your key says 30, but there is no locker 30. How does the search know?</p><!--flow-->"
          "<p><strong>What to notice:</strong> three checks are enough to be sure. The search stops because <strong>no items are left</strong>.</p>"
          "<p>So there are two reasons to stop. You find the value, or no items are left.</p>",
          stages=show("binary", "Lockers", LOCKERS, look="lockers", find=30), cheat=[{"code": "No items left", "say": "Stop: the value is not in the list"}]),
    quiz("A binary search looks for 20 in this list: 4, 9, 13, 18, 22, 27, 35. When does it stop?", ["After 27 and 22, when no items are left", "After the first check, because 18 is not 20", "After it checks all 7 items", "It never stops"], 3,
         "18 is the first middle. 20 is larger, so check 27, and then 22. Now nothing is left, so 20 is not in the list."),
    learn("Two items in the middle",
          "<p>This list has <strong>8</strong> items, so there is no single middle one. Two items are in the middle: 18 and 24.</p>"
          "<p>Take the <strong>left</strong> one. Do this every time in the same search.</p>"
          "<p>Some books take the right one. That works too, but never mix the two rules.</p>", image=img("two-in-the-middle", 300),
          cheat=[{"code": "Two in the middle", "say": "Take the left one, every time"}]),
    learn("Watch 8 items",
          "<p>Watch the search for 42. Two items are in the middle two times.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the first middle is 18. Then 24, 30, 42 and 55 are left, so the next middle is 30.</p>",
          stages=show("binary", "Numbers", EVEN, pick="Find", own=True, tries=finds(42, 7, 55))),
    learn("The same rule with DIV",
          "<p>A program finds the middle with the places, not with the values:</p>"
          "<p><strong>Middle ← DIV(Low + High, 2)</strong></p>"
          "<p>Low is the first place that is left. High is the last one. DIV divides and drops the part after the point. So you always get the left one.</p>"
          + rows(("1 to 8", "9 DIV 2 = <strong>4</strong>", "18"), ("5 to 8", "13 DIV 2 = <strong>6</strong>", "30"), ("7 to 8", "15 DIV 2 = <strong>7</strong>", "42"), heads=("Places left", "Middle place", "Value")) +
          "<p><strong>Note:</strong> in this course the first place is 1. In Python, and in 0478 exams from 2029, it is 0. The rule checks the same items.</p>",
          cheat=[{"code": "Middle ← DIV(Low + High, 2)", "say": "The place of the middle item"}]),
    stages("Find 50 in this list. There are 8 items, so remember the rule for the middle. Which values do you check?", "binary", "Numbers", [5, 12, 16, 21, 33, 48, 50, 67],
           "21 and 33 are in the middle, so take 21. Then 33, 48, 50 and 67 are left, so take 48. Then 50 and 67 are left, so take 50.", title="Your turn: 8 items", find=50),
    stages("This list goes down. Look for 75. Which values do you check before you know that it is not there?", "binary", "Numbers", [95, 82, 70, 61, 44, 20, 8],
           "75 is larger than 61, so look before it. 75 is smaller than 82, so look after it. Only 70 is left, and it is not 75.", title="Your turn: going down", find=75, down=True),
    learn("Bonus: the flowchart",
          "<p>This part is extra. Exams do not ask you to draw a binary search.</p>"
          "<p>The first box fills the 7 lockers. The program shows the <strong>place</strong> of the locker.</p><!--flow-->"
          "<p><strong>What to notice:</strong> Low and High move closer together. If Low is larger than High, no items are left.</p>",
          watch=run(HALVES, {"41": [41], "12": [12], "30": [30]}, pick="Find")),
    fill("Bonus: tap the missing parts of the flowchart, written as pseudocode.", ["Low ← [[1]]", "High ← 7", "REPEAT", "  Middle ← DIV(Low + High, 2)", "  IF Locker[Middle] = Find", "    THEN", "      OUTPUT Middle", "      Found ← TRUE", "    ELSE", "      IF Locker[Middle] < Find", "        THEN", "          Low ← Middle [[+ 1]]", "        ELSE", "          High ← Middle [[- 1]]", "      ENDIF", "  ENDIF", "UNTIL Found = TRUE OR [[Low]] > High"], ["Find", "7"],
         "The middle item is checked, so leave it out: Middle + 1 or Middle - 1. When Low is larger than High, nothing is left.", title="Bonus: fill in the blanks"),
    loop("Bonus: the search that never stops",
         "<p>You look for locker <strong>63</strong>, and this program goes on for ever!</p>"
         "<ol><li>Run it with 63. Watch Low and Middle.</li><li>They stay at 6. So the program checks locker 6 again and again.</li><li>Find <strong>Low ← Middle</strong>. The middle is already checked, so Low must go one place past it. Correct the box.</li></ol>"
         "<p>This task is extra. You can continue without it.</p>",
         [*FILL_LOCKERS, *halving()], "Look at High ← Middle - 1. It leaves the middle out. Low must do the same on its side.",
         [([63], [7]), ([25], [3]), ([41], [5]), ([12], [1]), ([30], ["Not here"])], start="\n".join([*FILL_LOCKERS, *halving("Low ← Middle")]), symbols=("process",), extra=["Low ← Middle - 1", "Low ← High"], optional=True,
         done="Low now goes past the middle, so the search always stops."),
    remember(2, "You can now describe a binary search with numbers and reasons.")]},

 {"id": "insertion-sort", "title": "Insertion Sort", "summary": "Sort a list like cards in your hand: take the next one and put it in its place. Write down every stage.", "steps": [
    learn("Cards in your hand",
          "<p>You play a card game. You hold 3, 6 and 8, in order. Then you get a <strong>2</strong>.</p>"
          "<p>You do not mix all the cards again. You put the 2 in its place, before the 3. The other cards move a little to the right.</p>"
          "<p>A computer can sort a whole list like this.</p><!--term-->",
          terms=terms_of("Insertion sort"), image=img("insert-a-card", 520), cheat=[{"code": "Insertion sort", "say": "Take the next item, put it in its place"}]),
    learn("How it works",
          "<p>The list has two parts: a <strong>sorted</strong> part on the left, and the rest.</p>"
          "<ol><li>The first item is alone, so it is already sorted.</li><li>Take the next item.</li><li>Compare it with the items before it, from right to left.</li><li>Move each larger item one place to the right.</li><li>Put your item in the empty place.</li><li>Do this again for every item.</li></ol>"
          "<p>The sorted part grows by one item each time.</p>",
          cheat=[{"code": "Sorted part", "say": "On the left. It grows by one item each time"}]),
    learn("Worked example: sort 5 cards",
          "<p>Sort 6, 3, 8, 2, 5 into ascending order. The sorted part is <strong>bold</strong>.</p>"
          + rows(("Start", "<strong>6</strong>, 3, 8, 2, 5"), ("3 goes before 6", "<strong>3, 6</strong>, 8, 2, 5"), ("8 stays after 6", "<strong>3, 6, 8</strong>, 2, 5"), ("2 goes first", "<strong>2, 3, 6, 8</strong>, 5"), ("5 goes between 3 and 6", "<strong>2, 3, 5, 6, 8</strong>"), heads=("What happens", "The list")) +
          "<p>8 is already in place. The list does not change, but still write the stage.</p>"),
    learn("Watch it",
          "<p>The card with the orange edge is the one in your hand.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 8 needs only one comparison. But 2 must go past 8, 6 and 3.</p>",
          stages=show("insertion", "Cards", CARDS, pick="Order", tries=[{"label": "Ascending"}, {"label": "Descending", "down": True}])),
    quiz("You sort 9, 4, 7, 1 with an insertion sort. Which item do you take first?", ["4, because 9 is already sorted", "9, because it is the first item", "1, because it is the smallest", "7, because it is in the middle"], 1,
         "One item alone is always sorted. So begin with the second item."),
    quiz("The list is now 4, 9, 7, 1. The sorted part is 4, 9. Where does 7 go?", ["Between 4 and 9", "Before 4", "After 9", "At the end of the list"], 2,
         "7 is smaller than 9, so 9 moves to the right. 7 is not smaller than 4, so stop there."),
    learn("Write every stage",
          "<p>An exam from 2029 can ask you to <strong>show the stages</strong> of an insertion sort. Write the <strong>whole list</strong> after each item is put in place.</p>"
          "<p>5 items need <strong>4</strong> stages, because the first item needs no work.</p>"
          "<p>Two stages can look the same. Write both. They show that you checked the item.</p>",
          image=img("insertion-stages", 470), cheat=[{"code": "5 items", "say": "4 stages: one for each item after the first"}]),
    stages("Sort 7, 2, 9, 4 into ascending order. Write the whole list after each item is put in place.", "insertion", "Cards", [7, 2, 9, 4],
           "2 goes before 7. 9 stays in its place, so stage 2 is the same as stage 1. Then 4 goes between 2 and 7.", title="Your turn: ascending"),
    quiz("The list is 5, 8, 3, 6. The sorted part is 5, 8, and you take 3. What is the list after 3 is put in place?", ["3, 5, 8, 6", "3, 8, 5, 6", "5, 3, 8, 6", "3, 5, 6, 8"], 3,
         "8 moves to the right, and then 5 moves to the right. 3 goes first. 3 and 5 do not just change places, and 6 must wait.", title="Find the right stage"),
    learn("Now the other way: descending",
          "<p>For descending order, the largest item goes first. So <strong>smaller</strong> items move to the right.</p>"
          + rows(("Start", "<strong>2</strong>, 6, 4"), ("6 goes before 2", "<strong>6, 2</strong>, 4"), ("4 goes between 6 and 2", "<strong>6, 4, 2</strong>"), heads=("What happens", "The list")) +
          "<p>Read the question two times. Is it ascending or descending?</p>",
          cheat=[{"code": "Ascending", "say": "Insertion sort: larger items move to the right"}, {"code": "Descending", "say": "Insertion sort: smaller items move to the right"}]),
    stages("Sort 4, 9, 1, 7 into descending order. Write the whole list after each item is put in place.", "insertion", "Cards", [4, 9, 1, 7],
           "9 goes before 4. 1 is the smallest so far, so it stays. Then 7 goes between 9 and 4.", title="Your turn: descending", down=True),
    sort("You know two sorts now. Which one does each sentence describe?", ("Insertion sort", "Bubble sort"),
         [("Compare neighbours and swap them", "Bubble sort"), ("Put the next item in its place", "Insertion sort"), ("The first item is already sorted", "Insertion sort"), ("Stop after a pass with no swaps", "Bubble sort"), ("It is like cards in your hand", "Insertion sort"), ("The largest value is last after pass 1", "Bubble sort")],
         "A bubble sort swaps neighbours in passes. An insertion sort takes one item and finds its place.", title="Bubble or insertion?"),
    fill("Tap the missing words. This sorts into ascending order.", ["1. The [[first]] item is already sorted.", "2. Take the [[next]] item.", "3. Move each [[larger]] item one place to the right.", "4. Put your item in the [[empty]] place.", "5. Do this until no items are [[left]]."], ["last", "smaller"],
         "The sorted part begins with one item. It grows until it is the whole list."),
    stages("Five parcels weigh 12, 5, 9, 20 and 3 kg. Sort them into ascending order with an insertion sort. Write each stage.", "insertion", "Parcels", [12, 5, 9, 20, 3],
           "5 goes before 12. 9 goes between 5 and 12. 20 stays in its place. 3 goes past all the others to the first place.", title="Your turn: five parcels"),
    remember(3, "You can now show every stage of an insertion sort.")]},

 {"id": "merge-sort", "title": "Merge Sort", "summary": "Split a list until every item is alone. Then merge the items in pairs, and write down every stage.", "steps": [
    learn("Two queues become one",
          "<p>It is lunchtime. Two queues wait for pizza, and every person has a ticket number. The numbers in each queue are in order.</p>"
          "<p>Then one of the two cooks goes home. Now the two queues must become <strong>one</strong> queue, and it must be in order too.</p>"
          "<p>Do you have to look at everybody? No! Look only at the <strong>first</strong> person in each queue. The smaller number goes next.</p><!--term-->",
          terms=terms_of("Merge"), image=img("merge-two-queues", 480), cheat=[{"code": "Merge", "say": "Two sorted lists become one sorted list"}]),
    learn("Worked example: merge 2, 5 and 1, 8",
          "<p>Read the table one row at a time.</p>"
          + rows(("2, 5", "1, 8", "1 is smaller than 2", "<strong>1</strong>"), ("2, 5", "8", "2 is smaller than 8", "1, <strong>2</strong>"), ("5", "8", "5 is smaller than 8", "1, 2, <strong>5</strong>"), ("empty", "8", "Only 8 is left", "1, 2, 5, <strong>8</strong>"), heads=("Queue A", "Queue B", "Compare", "New queue")) +
          "<p>Why is the first item enough? Each queue is sorted, so its smallest number is always at the front.</p>",
          cheat=[{"code": "To merge", "say": "Compare the first item of each list. Take the smaller one"}]),
    quiz("You merge 4, 9 and 3, 7 into ascending order. Which two values do you compare first?", ["4 and 3", "4 and 9", "9 and 7", "3 and 7"], 1,
         "Compare the first item of each list. 4 is first in one list, and 3 is first in the other."),
    quiz("You merge 4, 9 and 3, 7, and you took 3. Which two values do you compare next?", ["4 and 7", "9 and 7", "4 and 9", "3 and 4"], 2,
         "3 is gone, so 7 is now the first item of its list. 4 is still the first item of the other list."),
    learn("How do you sort a whole list?",
          "<p>You can only merge lists that are <strong>sorted</strong>. But 5, 2, 8, 1 is not sorted. What can you do?</p>"
          "<p>Here is the trick: a list with <strong>one</strong> item is always sorted. So split the list until every item is alone. Then merge.</p><!--term-->"
          "<p>First merge single items in pairs. Then merge the new lists in pairs. Stop when there is one list.</p>",
          terms=terms_of("Merge sort"), image=img("split-then-merge", 500), cheat=[{"code": "Merge sort", "say": "Split until every item is alone, then merge in pairs"}]),
    learn("Watch it",
          "<p>The lists that you merge are on top. The new list grows under them.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the splitting does not sort anything. All the sorting happens when you merge.</p>",
          stages=show("merge", "Tickets", TICKETS, pick="Order", tries=[{"label": "Ascending"}, {"label": "Descending", "down": True}])),
    quiz("Why does a merge sort split the list until every item is alone?", ["Because a list with one item is always sorted", "Because the computer can only store one item", "Because small numbers must go first", "Because the items change places when you split"], 3,
         "You can only merge sorted lists. A single item is the smallest sorted list."),
    learn("Write every stage",
          "<p>An exam from 2029 can ask you to <strong>show the stages</strong> of a merge sort. Write one line after each round of merging. Put a line | between the lists.</p>"
          + rows(("Start", "5 | 2 | 8 | 1"), ("Stage 1", "2 5 | 1 8"), ("Stage 2", "1 2 5 8"), heads=("Stage", "The lists")) +
          "<p>4 lists become 2 lists, and then 1 list. When you have one list, you are finished.</p>",
          cheat=[{"code": "2 5 | 1 8", "say": "Write each stage with a line between the lists"}]),
    stages("Sort 9, 4, 6, 3 into ascending order with a merge sort. Write each stage.", "merge", "Tickets", [9, 4, 6, 3],
           "9 and 4 become 4, 9. 6 and 3 become 3, 6. Then compare 4 and 3, 4 and 6, 9 and 6. Only 9 is left, so it goes last.", title="Your turn: 4 numbers"),
    quiz("Ben merges 2, 5 and 1, 8. He writes 2, 5, 1, 8. What is his mistake?", ["He joined the lists, but he did not compare the items", "He must split the lists again first", "He must begin with 8, the largest item", "There is no mistake"], 0,
         "To merge is more than to join. Compare the first items each time. The right answer is 1, 2, 5, 8.", title="Find the mistake"),
    learn("Now with 8 numbers",
          "<p>Sort 38, 12, 50, 7, 21, 44, 3, 16. 8 numbers need only one more stage than 4 numbers:</p>"
          "<ol><li>12\u00a038 | 7\u00a050 | 21\u00a044 | 3\u00a016</li><li>7\u00a012\u00a038\u00a050 | 3\u00a016\u00a021\u00a044</li><li>3 7 12 16 21 38 44 50</li></ol>"
          "<p>Press Play. Each step now shows one whole merge.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 8 lists become 4, then 2, then 1. So 8 numbers need 3 stages.</p>",
          stages=show("merge", "Numbers", EIGHT, quick=True), cheat=[{"code": "8 items", "say": "3 stages: 4 lists, 2 lists, 1 list"}]),
    quiz("The single items are 6, 1, 9, 5, 2, 8, 7, 4. What is stage 1 in ascending order?", ["1 6 | 5 9 | 2 8 | 4 7", "1 5 6 9 | 2 4 7 8", "6 1 | 9 5 | 2 8 | 7 4", "1 2 | 4 5 | 6 7 | 8 9"], 2,
         "Stage 1 merges neighbours in pairs: 6 and 1, 9 and 5, 2 and 8, 7 and 4. Each pair must be in order.", title="Find the right stage"),
    learn("Now the other way: descending",
          "<p>For descending order, take the <strong>larger</strong> of the two first items.</p>"
          + rows(("Start", "5 | 2 | 8 | 1"), ("Stage 1", "5 2 | 8 1"), ("Stage 2", "8 5 2 1"), heads=("Stage", "The lists")) +
          "<p>Every list goes down, in every stage. Do not sort up first and then turn the list round.</p>",
          cheat=[{"code": "Descending", "say": "Merge sort: take the larger first item"}]),
    stages("Sort these 8 numbers into descending order. Write each stage.", "merge", "Numbers", EIGHT,
           "Stage 1 makes 4 pairs, and each pair goes down. Stage 2 makes 2 lists of 4. In stage 3, compare the first items, 50 and 44, and take the larger one.", title="Your turn: descending", down=True),
    fill("Tap the missing words. This sorts into ascending order.", ["1. [[Split]] the list until every item is alone.", "2. [[Merge]] the lists in pairs.", "3. Compare the [[first]] item of each list.", "4. Take the [[smaller]] one.", "5. Do this until there is [[one]] list."], ["last", "larger"],
         "Split first, then merge. For descending order, only line 4 changes: take the larger one."),
    remember(4, "You can now show every stage of a merge sort.")]},
]


def written(spec):      # what js/flowchart-course.js writes down for one search or sort
    js = "const C=require('./js/flowchart-course.js'),f=C.stageFrames(JSON.parse(process.argv[1]));console.log(JSON.stringify([f[f.length-1].rows,f[f.length-1].text]))"
    return json.loads(subprocess.run(["node", "-e", js, json.dumps(spec)], cwd=ROOT, capture_output=True, text=True, check=True).stdout)


def prove():
    """Every stage that the lessons state."""
    def checks(items, find, *want):
        got, end = written(show("binary", "", items, find=find))
        assert got == [[list(want)]], (items, find, got, want)
        return end
    for find, want in ((41, (34, 56, 41)), (12, (34, 19, 12)), (34, (34,)), (63, (34, 56, 63))):
        assert "This is the value" in checks(LOCKERS, find, *want)
    checks(RUNNERS, 23, 37, 14, 23)
    checks([3, 8, 15, 22, 40, 51, 60], 51, 22, 51)
    assert "Not here. But 19 is in place 6" in checks(MIXED, 19, 25, 12, 63)
    for items, down, *cases in ((FALLING, True, (38, 50, 21, 38), (77, 50, 77), (90, 50, 77, 90)), (EVEN, False, (42, 18, 30, 42)), (LOCKERS, False, (30, 34, 19, 25)), ([4, 9, 13, 18, 22, 27, 35], False, (20, 18, 27, 22)),
                                ([80, 66, 52, 45, 30, 17, 6], True, (17, 45, 17)), ([5, 12, 16, 21, 33, 48, 50, 67], False, (50, 21, 48, 50)), ([95, 82, 70, 61, 44, 20, 8], True, (75, 61, 82, 70))):
        for find, *want in cases:
            got, end = written(show("binary", "", items, find=find, down=down))
            assert got == [[want]] and ("This is the value" in end) == (find in items), (items, find, got)
            low, high, seen = 0, len(items) - 1, []      # the same rule with places that begin at 0
            while low <= high and find not in seen:
                m = (low + high) // 2
                seen.append(items[m])
                low, high = (m + 1, high) if (items[m] > find) == down else (low, m - 1)
            assert seen == want, (items, find, seen)
    for items, down, want in ((CARDS, False, "3 6 8 2 5 > 3 6 8 2 5 > 2 3 6 8 5 > 2 3 5 6 8"), ([7, 2, 9, 4], False, "2 7 9 4 > 2 7 9 4 > 2 4 7 9"), ([4, 9, 1, 7], True, "9 4 1 7 > 9 4 1 7 > 9 7 4 1"),
                              ([9, 4, 7, 1], False, "4 9 7 1 > 4 7 9 1 > 1 4 7 9"), ([5, 8, 3, 6], False, "5 8 3 6 > 3 5 8 6 > 3 5 6 8"), ([2, 6, 4], True, "6 2 4 > 6 4 2"), ([12, 5, 9, 20, 3], False, "5 12 9 20 3 > 5 9 12 20 3 > 5 9 12 20 3 > 3 5 9 12 20")):
        assert " > ".join(" ".join(map(str, r[0])) for r in written(show("insertion", "", items, down=down))[0][1:]) == want, items
    for items, down, want in ((TICKETS, False, "5 | 2 | 8 | 1 > 2 5 | 1 8 > 1 2 5 8"), (TICKETS, True, "5 | 2 | 8 | 1 > 5 2 | 8 1 > 8 5 2 1"), ([9, 4, 6, 3], False, "9 | 4 | 6 | 3 > 4 9 | 3 6 > 3 4 6 9"),
                              (EIGHT, False, "38 | 12 | 50 | 7 | 21 | 44 | 3 | 16 > 12 38 | 7 50 | 21 44 | 3 16 > 7 12 38 50 | 3 16 21 44 > 3 7 12 16 21 38 44 50"),
                              (EIGHT, True, "38 | 12 | 50 | 7 | 21 | 44 | 3 | 16 > 38 12 | 50 7 | 44 21 | 16 3 > 50 38 12 7 | 44 21 16 3 > 50 44 38 21 16 12 7 3"),
                              ([6, 1, 9, 5, 2, 8, 7, 4], False, "6 | 1 | 9 | 5 | 2 | 8 | 7 | 4 > 1 6 | 5 9 | 2 8 | 4 7 > 1 5 6 9 | 2 4 7 8 > 1 2 4 5 6 7 8 9")):
        assert " > ".join(" | ".join(" ".join(map(str, g)) for g in r) for r in written(show("merge", "", items, down=down))[0]) == want, items
        lists, mine = [[v] for v in items], []      # the same stages, worked out again in Python
        while len(lists) > 1:
            lists = [sorted(lists[k] + lists[k + 1], reverse=down) for k in range(0, len(lists), 2)]
            mine.append(" | ".join(" ".join(map(str, g)) for g in lists))
        assert " > ".join(mine) == want.split(" > ", 1)[1], items
    for v in range(8, 70):
        assert result(HALVES, [v]) == [str(LOCKERS.index(v) + 1) if v in LOCKERS else "Not here"], v
    assert result([*FILL_LOCKERS, *halving("Low ← Middle")], [63]) == "for ever"
    assert max(len(written(show("binary", "", LOCKERS, find=v))[0][0][0]) for v in LOCKERS) == 3 and LOCKERS.index(41) + 1 == 5


if __name__ == "__main__":
    prove()
    for les in LESSONS:      # the text of a lesson is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), st["title"]
            assert "stages" not in st or st["type"] == "stages" or "<!--flow-->" in st["html"], st["title"]
    save(6, LESSONS, FC2)
