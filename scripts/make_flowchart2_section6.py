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

from make_flowchart2_section1 import ALT, FC2, ROOT, fill, img, learn, quiz, rows, save, signs, sort

T26 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Binary search", "Check the middle of a sorted list. Throw away the half that cannot hold the value. Do it again.", "7 lockers: 3 checks at most"),
    ("Sorted list", "A list in order, ascending or descending.", "12, 19, 25, 34"))}
REM26 = {k: [signs(x) for x in v] for k, v in {
    1: ["A binary search only works on a sorted list.", "Check the middle first, then throw away half."],
}.items()}
ALT.update({
    "halve-the-lockers": "Seven lockers in order: 12, 19, 25, 34, 41, 56 and 63. You look for 41. Check 1 is the middle, 34. 41 is larger, so 12, 19, 25 and 34 are crossed out. Check 2 is 56. 41 is smaller, so 56 and 63 are crossed out. Check 3 is 41: found.",
    "sorted-or-not": "Three lists. 12, 19, 25, 34 goes up: it is sorted in ascending order. 34, 25, 19, 12 goes down: it is sorted in descending order. 25, 12, 34, 19 goes up and down: it is not sorted.",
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
