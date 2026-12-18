# Source of content/logo-course-2/section-8.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-8.json (Logo Course 2, Section 8: Algorithms You Can See), the last section.
Reading level about 11 to 12 years. Cambridge pseudocode sits beside the Logo in this section (approved for Sections 1, 3, 4 and 8).
Lessons: 1 linear search, 2 binary search, 3 bubble sort, 4 animation (CLEAN and WAIT), 5 arrow keys and game loops, 6 counting steps
(Big-O in plain words), 7 quiz and "choose your project", then three project lessons (8 sorting show, 9 generative art, 10 turtle mine run):
the learner does ONE of them and prints the certificate there (the certificate is on all three project lessons).
Engine facts used here (probed in this chat, no engine change needed):
  - SETITEM changes a list in place, and two names for one list share it (MAKE "b :a is not a copy): swap with a temporary value;
  - ITEM needs a whole number (ITEM 2.5 gives a friendly message): halve with INT ((:low + :high) / 2);
  - a reporter used with a sum needs brackets: ITEM (:j + 1) :data, FACT (:n - 1); two-input reporters take no brackets: SENTENCE :a :b;
  - OUTPUT inside a WHILE inside a procedure leaves the procedure at once; STOP inside FOREVER ends the procedure (or the program at top level);
  - WAIT 60 is one second (WAIT is capped at 10 seconds); in the editor a program with WAIT, keys or FOREVER shows each frame at once
    (frame mode) and CLEAN wipes the picture between frames; Submit and the tests record WAIT and keep only the last frame;
  - key names: up, down, left, right, space, enter and letters in lower case; KEYP is true while a key is waiting; FOREVER ends on Stop or Esc;
  - with_input checks give keys and the number of FOREVER passes: every pass can read one key, so a long key list steers for many passes;
  - the editor draws 220 steps each way: a bar of 140 with a 24-wide pen, 36 apart, fits seven or eight bars."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt):
    return {"src": f"logo-course-2/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the one asked for yet. Check your numbers and the order of your steps. Press Show outline to see the target.", code=None):
    c = {"type": "shape", "label": label, "fail": fail}
    if code:
        c["code"] = code
    return c


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def out(lines, label, fail, extra=False):
    c = {"type": "output", "lines": lines, "label": label, "fail": fail}
    if extra:
        c["extra"] = True
    return c


def out_has(text, label, fail):
    return {"type": "output", "has": text, "label": label, "fail": fail}


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used is not None:
        c["used"] = used
    return c


def reports(name, cases, label, fail):
    return {"type": "reports", "name": name, "cases": cases, "label": label, "fail": fail}


def ends(x, y, label, fail, tol=2, heading=None):
    c = {"type": "ends_at", "tol": tol, "label": label, "fail": fail}
    if x is not None:
        c["x"] = x
    if y is not None:
        c["y"] = y
    if heading is not None:
        c["heading"] = heading
    return c


def cols(colour, label, fail):
    return {"type": "colours", "colour": colour, "label": label, "fail": fail}


def ncols(n, label, fail):
    return {"type": "colours", "min": n, "label": label, "fail": fail}


def loop(kind, label, fail):
    return {"type": "uses_loop", "kind": kind, "label": label, "fail": fail}


def lst(label="Uses a list", fail="Make a list with square brackets, like MAKE \"colours [red green blue]."):
    return {"type": "list_used", "label": label, "fail": fail}


def lines_min(n, label, fail):
    return {"type": "lines", "min": n, "label": label, "fail": fail}


def with_keys(keys, passes, checks, label, fail):
    return {"type": "with_input", "inputs": [], "keys": keys, "passes": passes, "checks": checks, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

# ------------------------------------------------------------------ shared code
DATA = "MAKE \"data [100 40 140 20 120 60 80]"
BAR = ["TO BAR :h", "  SETPENSIZE 24", "  FD :h", "  BK :h", "END"]
SHADE = ["TO SHADE :n :i :found", "  IF :n = :found [OUTPUT \"green]", "  IF :n = :i [OUTPUT \"orange]", "  IF :n < :i [OUTPUT \"grey]", "  OUTPUT \"blue", "END"]
BARS = ["TO BARS :i :found", "  PU SETXY -108 -90 SETH 0 PD", "  FOREACH :data [SETPC SHADE # :i :found BAR ? PU RT 90 FD 36 LT 90 PD]", "END"]
SEARCH_HELP = BAR + SHADE + BARS
LINEAR_PRINT = [DATA, "MAKE \"target 120", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0",
                "WHILE [AND :i <= :n :found = 0] [", "  PRINT SENTENCE [Checking item] :i", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  MAKE \"i :i + 1", "]",
                "PRINT SENTENCE [Found at] :found"]
LINEAR_BARS = [DATA, "MAKE \"target 120", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0",
               "WHILE [AND :i <= :n :found = 0] [", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  IF :found = 0 [MAKE \"i :i + 1]", "]",
               "BARS :i :found"]
FIND = ["TO FIND :target", "  LOCAL \"i", "  MAKE \"i 1", "  WHILE [:i <= COUNT :data] [", "    IF ITEM :i :data = :target [OUTPUT :i]", "    MAKE \"i :i + 1", "  ]", "  OUTPUT 0", "END"]

SORTED = "MAKE \"data [3 8 12 19 25 31 38 44 52 59 67 73 81 88 95]"
BINARY_PRINT = [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0",
                "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid INT ((:low + :high) / 2)", "  PRINT SENTENCE [Checking item] :mid",
                "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]",
                "PRINT SENTENCE [Found at] :found"]
BFIND = ["TO BFIND :target", "  LOCAL \"low", "  LOCAL \"high", "  LOCAL \"mid", "  MAKE \"low 1", "  MAKE \"high COUNT :data", "  WHILE [:low <= :high] [", "    MAKE \"mid INT ((:low + :high) / 2)",
         "    IF ITEM :mid :data = :target [OUTPUT :mid]", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "  OUTPUT 0", "END"]
ROW = ["TO ROWLINE :low :high :mid :y", "  PU SETXY -150 + (:low - 1) * 20 :y SETH 90 PD", "  SETPC blue SETPENSIZE 12", "  FD (:high - :low) * 20", "  PU SETXY -150 + (:mid - 1) * 20 :y PD", "  SETPC orange SETPENSIZE 18", "  FD 1", "END"]
RANGES = [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0", "MAKE \"y 90",
          "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid INT ((:low + :high) / 2)", "  ROWLINE :low :high :mid :y", "  MAKE \"y :y - 40",
          "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]",
          "PRINT :found"]

SWAP = ["TO SWAP :a :b", "  LOCAL \"t", "  MAKE \"t ITEM :a :data", "  SETITEM :a :data ITEM :b :data", "  SETITEM :b :data :t", "END"]
SORT = ["TO SORT", "  MAKE \"n COUNT :data", "  FOR [pass 1 :n - 1 1] [", "    FOR [j 1 :n - :pass 1] [", "      MAKE \"k :j + 1", "      IF ITEM :j :data > ITEM :k :data [SWAP :j :k]", "    ]", "  ]", "END"]
ROWBARS = ["TO ROW :y", "  PU SETXY -108 :y SETH 0 PD SETPC blue", "  FOREACH :data [BAR ? PU RT 90 FD 36 LT 90 PD]", "END"]
SORTSHADE = ["TO SORTSHADE :pos :j :last", "  IF :pos > :last [OUTPUT \"green]", "  IF OR :pos = :j :pos = :j + 1 [OUTPUT \"orange]", "  OUTPUT \"blue", "END"]
FRAME = ["TO FRAME :j :last", "  CLEAN", "  PU SETXY -108 -90 SETH 0 PD", "  FOREACH :data [SETPC SORTSHADE # :j :last BAR ? PU RT 90 FD 36 LT 90 PD]", "  WAIT 20", "END"]
ANIM_SORT = ["TO SORT", "  MAKE \"n COUNT :data", "  FOR [pass 1 :n - 1 1] [", "    FOR [j 1 :n - :pass 1] [", "      MAKE \"k :j + 1", "      FRAME :j :n - :pass + 1",
             "      IF ITEM :j :data > ITEM :k :data [SWAP :j :k]", "    ]", "  ]", "  FRAME 0 0", "END"]

# ---------------------------------------------------------------- Lesson 1: Linear search
L1 = {
    "id": "linear-search",
    "title": "Linear Search: Check Every Item",
    "summary": "Look for one value in a list by checking the items one at a time, print where it was found, and watch the search on bars.",
    "steps": [
        {"type": "learn", "title": "Looking for one item",
         "html": "<p>A computer often has to find one item in a long list: a name in a phone book, or a score in a table. A set of steps that does this is a <strong>search</strong> algorithm.</p><!--term-->"
                 "<p>The item you look for is the <strong>target</strong>.</p><!--term-->"
                 "<p>The simplest search is the <strong>linear search</strong>. Start at item 1. Check it. If it is not the target, move to item 2, and so on, until you find the target or run out of items.</p><!--term-->"
                 "<p>The list below has seven bar heights. The program looks for the target <code>120</code> and prints each item it checks.</p>",
         "image": img("logo2-linear-search.svg", "A linear search for 120 in the list 100, 40, 140, 20, 120, 60, 80. Seven boxes are numbered 1 to 7. An arrow moves along the boxes one by one. The first four boxes are crossed out because they are not 120. The fifth box holds 120 and is marked found at 5."),
         "code": LINEAR_PRINT,
         "pseudo": ["Found ← 0", "Index ← 1", "WHILE Index <= 7 AND Found = 0 DO", "  IF Data[Index] = Target THEN", "    Found ← Index", "  ENDIF", "  Index ← Index + 1", "ENDWHILE", "OUTPUT Found"],
         "after": "<ul><li>Try it. The Output panel shows <code>Checking item 1</code> up to <code>Checking item 5</code>, and then <code>Found at 5</code>.</li>"
                  "<li><code>:i</code> is the number of the item being checked. <code>ITEM :i :data</code> is that item.</li>"
                  "<li><code>:found</code> starts at 0. When the target is found it becomes the item number, and the loop ends.</li>"
                  "<li>The loop asks two questions at once: are there items left, and is the target still not found?</li></ul>",
         "terms": [{"word": "Search", "say": "An algorithm that looks through data to find one value.", "eg": "FIND 120", "mark": "FIND"},
                   {"word": "Target", "say": "The value that the search is looking for.", "eg": "MAKE \"target 120", "mark": "target"},
                   {"word": "Linear search", "say": "A search that checks the items one by one, in order, from the start.", "eg": "ITEM :i :data = :target", "mark": "ITEM :i :data"}],
         "cheat": [{"code": "ITEM :i :data = :target", "say": "Is item :i the one we want?"}, {"code": "WHILE [AND :i <= :n :found = 0] [ ... ]", "say": "Keep checking while items are left and nothing is found."}]},
        {"type": "learn", "title": "What if the target is not there?",
         "html": "<p>Sometimes the target is not in the list at all. Then the search checks <strong>every</strong> item and ends with <code>:found</code> still 0.</p>"
                 "<p>0 is a good \"not found\" answer, because the items are numbered from 1. After the loop, <code>IFELSE</code> prints the right message.</p>",
         "code": [DATA, "MAKE \"target 70", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0",
                  "WHILE [AND :i <= :n :found = 0] [", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  MAKE \"i :i + 1", "]",
                  "IFELSE :found = 0 [PRINT [Not found]] [PRINT SENTENCE [Found at] :found]"],
         "after": "<ul><li>Try it. The target 70 is not in the list, so the Output panel shows <code>Not found</code>.</li>"
                  "<li>The search had to check all 7 items to be sure.</li>"
                  "<li>Change 70 to 60. Now it prints <code>Found at 6</code>.</li>"
                  "<li>The best case is 1 check (the target is first). The worst case is checking every item.</li></ul>",
         "cheat": [{"code": "IFELSE :found = 0 [ ... ] [ ... ]", "say": "Print one message if nothing was found, and another if it was."}]},
        {"type": "learn", "title": "Watch the search on bars",
         "html": "<p>Numbers are hard to picture. Let us draw each item as a <strong>bar</strong>, and colour the bars by what the search has done.</p>"
                 "<ul><li><strong>Grey</strong>: already checked, not the target.</li><li><strong>Orange</strong>: the one being checked now.</li><li><strong>Green</strong>: found it.</li><li><strong>Blue</strong>: not checked yet.</li></ul>"
                 "<p>The helper procedures <code>BAR</code>, <code>SHADE</code> and <code>BARS</code> are written for you. <code>BARS :i :found</code> draws the whole row. The search loop stops moving <code>:i</code> when it finds the target.</p>",
         "image": img("logo2-bar-colours.svg", "Seven bars of different heights in a row. The first four bars are grey, because they were checked. The fifth bar is green, because it is the target. The last two bars are blue, because they were never checked. A key explains the colours: grey checked, orange checking now, green found, blue waiting."),
         "code": SEARCH_HELP + LINEAR_BARS,
         "after": "<ul><li>Try it. Four grey bars, one green bar and two blue bars show where the search stopped.</li>"
                  "<li>The two blue bars were never checked. A linear search stops as soon as it finds the target.</li>"
                  "<li>Change the target to <code>70</code>. Now every bar is grey, because the search checked them all.</li></ul>",
         "remember": ["A <strong>search</strong> looks for a <strong>target</strong> in a list.", "A <strong>linear search</strong> checks the items one by one, from the start.", "It stops when it finds the target, or when it runs out of items.", "For a list of <code>n</code> items, the worst case is <code>n</code> checks."],
         "cheat": [{"code": "BARS :i :found", "say": "Draw the bars. Bars before :i are grey, :found is green."}]},
        {"type": "quiz", "ask": "What does a linear search do?", "options": ["Checks the items one by one, from the first", "Starts in the middle of the list", "Puts the list in order", "Checks only the last item"], "answer": 0,
         "explain": "A linear search starts at item 1 and goes along the list in order. Starting in the middle is binary search, which is the next lesson."},
        {"type": "quiz", "ask": "A list has 100 items. The target is item 1. How many items does a linear search check?", "options": ["1", "100", "50", "99"], "answer": 0,
         "explain": "It checks item 1, finds the target, and stops. This is the best case."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"data [5 9 2 7]", "MAKE \"i 1", "WHILE [ITEM :i :data <> 2] [MAKE \"i :i + 1]", "PRINT :i"],
         "options": ["3", "2", "4", "1"], "answer": 0,
         "explain": "The loop keeps going while the item is not 2. Items 5 and 9 are not 2, so i grows to 3. Item 3 is 2, so the loop ends and 3 is printed."},
        {"type": "quiz", "ask": "A linear search needs the list to be in order.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A linear search checks every item in turn, so it works on any list. Binary search is the one that needs a sorted list."},
        {"type": "quiz", "ask": "A list has 7 items and the target is not in it. How many items does a linear search check?", "options": ["7", "1", "3", "0"], "answer": 0,
         "explain": "To be sure the target is missing, the search must check every item. This is the worst case."},
        {"type": "fill", "ask": "Finish the code. It should keep looping while items are left and the target is not found.",
         "code": [DATA, "MAKE \"target 60", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0", "WHILE [AND :i <= [[:n]] :found = [[0]]] [", "  IF ITEM :i :data = [[:target]] [ MAKE \"found :i ]", "  MAKE \"i :i + 1", "]", "PRINT :found"],
         "extra": [":found", "1"],
         "explain": "The loop stays on while :i is at most :n, and :found is still 0. The IF compares the item with :target."},
        {"type": "code", "title": "Spot the bug: the item that is never checked",
         "html": "<p>This search looks for <code>80</code>, which is the <strong>last</strong> item in the list. It should print <code>Found at 7</code>, but it says <code>Not found</code>.</p>"
                 "<p>Press ▶ Run and read the Output panel. Then fix the bug.</p>",
         "starter": [DATA, "MAKE \"target 80", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0", "WHILE [AND :i < :n :found = 0] [", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  MAKE \"i :i + 1", "]",
                     "IFELSE :found = 0 [PRINT [Not found]] [PRINT SENTENCE [Found at] :found]"],
         "hint": "The loop stops when :i is no longer smaller than :n, so item 7 is never checked. Use <= so that the last item is checked too.",
         "checks": [VALID, out(["Found at 7"], "Prints Found at 7", "The Output panel should show Found at 7, and nothing else."), has(r"<=", "Uses <= in the loop", "Change < to <= so the loop also checks the last item.")],
         "solution": [DATA, "MAKE \"target 80", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0", "WHILE [AND :i <= :n :found = 0] [", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  MAKE \"i :i + 1", "]",
                      "IFELSE :found = 0 [PRINT [Not found]] [PRINT SENTENCE [Found at] :found]"]},
        task({"type": "code", "title": "Your turn: a FIND function",
              "html": "<p>Write <code>FIND :target</code>. It must <strong>give back</strong> the number of the item where the target is, or <code>0</code> if it is not in the list.</p>"
                      "<ol><li>Start with <code>:i</code> at 1.</li><li>Loop while <code>:i</code> is at most <code>COUNT :data</code>.</li><li>If <code>ITEM :i :data</code> is the target, <code>OUTPUT :i</code>.</li><li>Otherwise add 1 to <code>:i</code>. After the loop, <code>OUTPUT 0</code>.</li></ol>"
                      "<p>The last lines print the answers for 120, 80 and 99.</p>",
              "starter": [DATA, "TO FIND :target", "  ; start i at 1", "  ; WHILE i is at most COUNT :data", "  ;   if the item is the target, OUTPUT :i", "  ;   otherwise add 1 to i", "  ; OUTPUT 0 if nothing was found", "END", "PRINT FIND 120", "PRINT FIND 80", "PRINT FIND 99"],
              "hint": "LOCAL \"i, MAKE \"i 1, WHILE [:i <= COUNT :data] [IF ITEM :i :data = :target [OUTPUT :i] MAKE \"i :i + 1], then OUTPUT 0 after the loop.",
              "checks": [VALID, reports("FIND", [[[120], 5], [[80], 7], [[100], 1], [[99], 0]], "FIND gives the right item number", "FIND 120 should give 5, FIND 80 should give 7, and FIND 99 should give 0 because 99 is not in the list."),
                         out(["5", "7", "0"], "Prints 5, 7 and 0", "The Output panel should show 5, 7 and 0."), loop(["WHILE", "FOR"], "Uses a loop", "Use WHILE or FOR to go along the list."), has(r"\bOUTPUT\b", "Uses OUTPUT", "FIND must give its answer back with OUTPUT.")],
              "solution": [DATA] + FIND + ["PRINT FIND 120", "PRINT FIND 80", "PRINT FIND 99"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: Binary search
L2 = {
    "id": "binary-search",
    "title": "Binary Search: Halve the List",
    "summary": "Search a sorted list by checking the middle and throwing half of the list away each time.",
    "steps": [
        {"type": "learn", "title": "Always guess the middle",
         "html": "<p>Remember the Guess my number game? The best way to play is to guess the <strong>middle</strong>. If the answer is too high, you throw away the top half. If it is too low, you throw away the bottom half.</p>"
                 "<p>That is a <strong>binary search</strong>.</p><!--term-->"
                 "<p>It only works if the list is <strong>sorted</strong>, which means the items are in order from smallest to biggest.</p><!--term-->"
                 "<p>The list below has 15 sorted numbers. The program looks for <code>59</code> and prints each item it checks.</p>",
         "image": img("logo2-binary-halving.svg", "A binary search for 59 in 15 sorted numbers. Round 1 checks the middle item, number 8 (44), and 59 is bigger, so the lower half is thrown away. Round 2 checks item 12 (73), and 59 is smaller, so the top is thrown away. Round 3 checks item 10 (59) and finds it. The range gets about half as long each round."),
         "code": BINARY_PRINT,
         "pseudo": ["Low ← 1", "High ← 15", "Found ← 0", "WHILE Low <= High AND Found = 0 DO", "  Mid ← (Low + High) DIV 2", "  IF Data[Mid] = Target THEN", "    Found ← Mid", "  ELSE", "    IF Data[Mid] < Target THEN", "      Low ← Mid + 1", "    ELSE", "      High ← Mid - 1", "    ENDIF", "  ENDIF", "ENDWHILE"],
         "after": "<ul><li>Try it. It checks items 8, 12 and 10, and then prints <code>Found at 10</code>. A linear search would need 10 checks.</li>"
                  "<li><code>:low</code> and <code>:high</code> mark the part of the list that is still possible. <code>:mid</code> is the item in the middle.</li>"
                  "<li>If the middle item is too small, the target must be above it, so <code>:low</code> moves up to <code>:mid + 1</code>. If it is too big, <code>:high</code> moves down to <code>:mid - 1</code>.</li>"
                  "<li>In pseudocode, <code>DIV</code> gives the whole-number part of a division. In Logo we use <code>INT</code>.</li></ul>",
         "terms": [{"word": "Binary search", "say": "A search that checks the middle of a sorted list, then throws half away each time.", "eg": "MAKE \"mid INT ((:low + :high) / 2)", "mark": "mid"},
                   {"word": "Sorted", "say": "Put in order, for example from the smallest number to the biggest.", "eg": "[3 8 12 19 25]", "mark": "3 8 12"}],
         "cheat": [{"code": "MAKE \"mid INT ((:low + :high) / 2)", "say": "The middle item of the part still possible."}, {"code": "MAKE \"low :mid + 1", "say": "The target is above the middle: throw the lower half away."}]},
        {"type": "learn", "title": "Low, high and mid",
         "html": "<p>Here is the same search with a <strong>trace</strong>. Each round prints three numbers: <code>:low</code>, <code>:high</code> and <code>:mid</code>.</p>"
                 "<p>Read them like a trace table: you can see the possible part of the list shrink.</p>",
         "image": img("logo2-low-high-mid.svg", "Fifteen boxes in a row, numbered 1 to 15. Three rows show the same search. In round 1 low is 1, high is 15 and mid is 8. In round 2 low is 9, high is 15 and mid is 12. In round 3 low is 9, high is 11 and mid is 10, and the target 59 is found. The part of the list that is still possible is shaded, and it shrinks each round."),
         "code": [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0", "PRINT [low high mid]",
                  "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid INT ((:low + :high) / 2)", "  PRINT SENTENCE SENTENCE :low :high :mid",
                  "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]"],
         "after": "<ul><li>Try it. The Output panel shows <code>1 15 8</code>, then <code>9 15 12</code>, then <code>9 11 10</code>.</li>"
                  "<li>15 items needed only 3 checks. Even for the worst target, 15 sorted items need at most 4 checks.</li>"
                  "<li>Change the target to <code>3</code>. It is the first item, but binary search still takes 4 checks, because it always starts in the middle.</li></ul>",
         "cheat": [{"code": "PRINT SENTENCE SENTENCE :low :high :mid", "say": "Print three values on one line."}]},
        {"type": "learn", "title": "Draw the halving",
         "html": "<p>Let us <strong>see</strong> the range get smaller. <code>ROWLINE</code> draws one blue line for the part of the list that is still possible, with an orange dot at the middle.</p>"
                 "<p>Each round draws a new row, a little lower. The rows get shorter: the picture shows the list being halved.</p>",
         "code": ROW + RANGES,
         "after": "<ul><li>Try it. Three rows appear. The top row covers all 15 items, the next about half, and the last only 3.</li>"
                  "<li>Each orange dot is the middle item that was checked. The last dot is the target.</li>"
                  "<li>A linear search would need ten rows to get to 59.</li></ul>",
         "remember": ["A <strong>binary search</strong> checks the middle item and throws half of the list away.", "The list must be <strong>sorted</strong> first.", "<code>:low</code> and <code>:high</code> mark the part of the list still possible.", "Doubling the list size adds only <strong>one</strong> more check."],
         "cheat": [{"code": "ROWLINE :low :high :mid :y", "say": "Draw the part of the list that is still possible."}]},
        {"type": "quiz", "ask": "What must be true about a list before a binary search?", "options": ["It must be sorted", "It must have an even number of items", "It must hold only numbers below 100", "It must have no repeats"], "answer": 0,
         "explain": "Binary search throws half away by comparing with the middle item. That only makes sense if the items are in order."},
        {"type": "quiz", "ask": ":low is 1 and :high is 9. What is INT ((:low + :high) / 2)?", "options": ["5", "4", "9", "10"], "answer": 0,
         "explain": "(1 + 9) / 2 = 5, and INT keeps the whole-number part. The middle item is item 5."},
        {"type": "quiz", "ask": "The middle item is smaller than the target. What should happen next?", "options": [":low becomes :mid + 1", ":high becomes :mid - 1", ":low becomes 1", "The search stops"], "answer": 0,
         "explain": "A smaller middle item means the target must be above it. So the lower half, and the middle itself, are thrown away: :low moves up to :mid + 1."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"low 1", "MAKE \"high 7", "MAKE \"mid INT ((:low + :high) / 2)", "PRINT :mid"],
         "options": ["4", "3", "7", "8"], "answer": 0,
         "explain": "(1 + 7) / 2 = 4. The middle of items 1 to 7 is item 4."},
        {"type": "quiz", "ask": "A sorted list has 15 items. At most how many items does a binary search check?", "options": ["4", "15", "8", "2"], "answer": 0,
         "explain": "Each check halves the list: 15, then 7, then 3, then 1. That is 4 checks at most."},
        {"type": "fill", "ask": "Finish the code. The middle item is too small, so the lower half must be thrown away.",
         "code": [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"mid INT ((:low [[+]] :high) / 2)", "IF ITEM :mid :data < :target [ MAKE \"low :mid [[+]] 1 ]", "IF ITEM :mid :data > :target [ MAKE \"high :mid [[-]] 1 ]", "PRINT SENTENCE :low :high"],
         "extra": ["*", "/"],
         "explain": "The middle is the sum of low and high, halved. A middle item that is too small moves low up to mid + 1. One that is too big moves high down to mid - 1."},
        {"type": "code", "title": "Spot the bug: the middle that is not a whole number",
         "html": "<p>This binary search should print <code>Found at 10</code>. But it stops with a mistake.</p>"
                 "<p>Press ▶ Run and read the yellow box. An item number must be a whole number. Then fix the bug.</p>",
         "starter": [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0",
                     "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid (:low + :high) / 2", "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]",
                     "PRINT SENTENCE [Found at] :found"],
         "hint": "(1 + 15) / 2 is 8, but (9 + 12) / 2 is 10.5, which is not an item number. Put INT before the sum in brackets: INT ((:low + :high) / 2).",
         "checks": [VALID, out(["Found at 10"], "Prints Found at 10", "The Output panel should show Found at 10."), has(r"\bINT\b", "Uses INT", "Use INT to keep only the whole-number part of the middle.")],
         "solution": [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0",
                      "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid INT ((:low + :high) / 2)", "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]",
                      "PRINT SENTENCE [Found at] :found"]},
        task({"type": "code", "title": "Your turn: a BFIND function",
              "html": "<p>Write <code>BFIND :target</code>. It does a binary search of the sorted list <code>:data</code> and <strong>gives back</strong> the item number, or <code>0</code> if the target is not there.</p>"
                      "<ol><li>Set <code>:low</code> to 1 and <code>:high</code> to <code>COUNT :data</code>.</li><li>While <code>:low</code> is at most <code>:high</code>, find <code>:mid</code> with <code>INT</code>.</li>"
                      "<li>If the middle item is the target, <code>OUTPUT :mid</code>. If it is smaller, move <code>:low</code>. Otherwise move <code>:high</code>.</li><li>After the loop, <code>OUTPUT 0</code>.</li></ol>",
              "starter": [SORTED, "TO BFIND :target", "  ; LOCAL low, high and mid", "  ; low is 1, high is COUNT :data", "  ; WHILE low is at most high:", "  ;   work out mid with INT", "  ;   found it? OUTPUT :mid", "  ;   too small? move low. Too big? move high", "  ; OUTPUT 0 at the end", "END", "PRINT BFIND 59", "PRINT BFIND 3", "PRINT BFIND 95", "PRINT BFIND 50"],
              "hint": "Copy the idea from the example: MAKE \"mid INT ((:low + :high) / 2), IF ITEM :mid :data = :target [OUTPUT :mid], then IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1].",
              "checks": [VALID, reports("BFIND", [[[59], 10], [[3], 1], [[95], 15], [[50], 0], [[44], 8]], "BFIND gives the right item number", "BFIND 59 should give 10, BFIND 3 should give 1, BFIND 95 should give 15 and BFIND 50 should give 0."),
                         out(["10", "1", "15", "0"], "Prints 10, 1, 15 and 0", "The Output panel should show 10, 1, 15 and 0."), has(r"\bINT\b", "Uses INT for the middle", "Use INT ((:low + :high) / 2) for the middle."),
                         has(r"\bWHILE\b", "Uses a WHILE loop", "Use WHILE [:low <= :high] [ ... ]."), lacks(r"\bFOREACH\b|\bFOR\b", "Does not check every item", "A binary search should not go through every item. Use WHILE with :low and :high.")],
              "solution": [SORTED] + BFIND + ["PRINT BFIND 59", "PRINT BFIND 3", "PRINT BFIND 95", "PRINT BFIND 50"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: Bubble sort
L3 = {
    "id": "bubble-sort",
    "title": "Bubble Sort: Swap the Neighbours",
    "summary": "Put a list in order by comparing neighbours and swapping them, pass after pass, and draw the list as bars before and after.",
    "steps": [
        {"type": "learn", "title": "Swapping two items",
         "html": "<p>To <strong>sort</strong> a list means to put its items in order. A <strong>swap</strong> is the basic move: two items change places.</p><!--term-->"
                 "<p>A swap needs a <strong>spare box</strong>. If you copy item 2 into item 1 straight away, the old item 1 is lost. So first put item 1 in a temporary variable <code>:t</code>.</p>",
         "image": img("logo2-swap.svg", "A swap in three steps with three boxes. Step 1: copy item 1, which is 50, into the spare box t. Step 2: copy item 2, which is 30, into item 1. Step 3: copy t, which is 50, into item 2. The two items have changed places. Without the spare box, item 1 would be overwritten and the value 50 would be lost."),
         "code": [DATA.replace("[100 40 140 20 120 60 80]", "[50 30 90]"), "MAKE \"t ITEM 1 :data", "SETITEM 1 :data ITEM 2 :data", "SETITEM 2 :data :t", "PRINT :data"],
         "pseudo": ["Temp ← Data[1]", "Data[1] ← Data[2]", "Data[2] ← Temp"],
         "after": "<ul><li>Try it. The list started as <code>50 30 90</code>. The Output panel shows <code>30 50 90</code>.</li>"
                  "<li><code>MAKE \"t ITEM 1 :data</code> saves item 1 in the spare box.</li>"
                  "<li><code>SETITEM 1 :data ITEM 2 :data</code> puts item 2 into place 1.</li>"
                  "<li><code>SETITEM 2 :data :t</code> puts the saved value into place 2.</li></ul>",
         "terms": [{"word": "Sort", "say": "Put items in order, such as smallest first.", "eg": "20 30 50 70 90", "mark": "20 30 50"},
                   {"word": "Swap", "say": "Make two items change places, using a spare box.", "eg": "SETITEM 1 :data ITEM 2 :data", "mark": "SETITEM"}],
         "cheat": [{"code": "SETITEM 1 :data 99", "say": "Change item 1 of the list to 99."}, {"code": "MAKE \"t ITEM 1 :data", "say": "Save an item in a spare box before it is overwritten."}]},
        {"type": "learn", "title": "One pass along the list",
         "html": "<p><strong>Bubble sort</strong> compares each item with its neighbour. If the left one is bigger, they swap. Then it moves one place along and does it again. One trip along the list is called a <strong>pass</strong>.</p><!--term-->"
                 "<p>After one pass the biggest item has <strong>bubbled up</strong> to the end, like a bubble rising in water.</p><!--term-->",
         "image": img("logo2-bubble-pass.svg", "One pass of bubble sort on 50, 30, 90, 20, 70. Four comparisons happen from left to right. 50 and 30 swap. 50 and 90 stay. 90 and 20 swap. 90 and 70 swap. The biggest item, 90, has bubbled to the end. The list is now 30, 50, 20, 70, 90."),
         "code": ["MAKE \"data [50 30 90 20 70]", "MAKE \"n COUNT :data", "FOR [j 1 :n - 1 1] [", "  MAKE \"k :j + 1", "  IF ITEM :j :data > ITEM :k :data [", "    MAKE \"t ITEM :j :data", "    SETITEM :j :data ITEM :k :data", "    SETITEM :k :data :t", "  ]", "]", "PRINT :data"],
         "after": "<ul><li>Try it. The list <code>50 30 90 20 70</code> becomes <code>30 50 20 70 90</code>.</li>"
                  "<li>The 90 was moved to the end. The rest of the list is still not in order.</li>"
                  "<li><code>:j</code> is the left neighbour, and <code>:k</code> is <code>:j + 1</code>, the right neighbour.</li>"
                  "<li>Working out <code>:k</code> on its own line keeps the <code>IF</code> short and easy to read.</li></ul>",
         "terms": [{"word": "Bubble sort", "say": "A sort that compares neighbours and swaps them when they are in the wrong order.", "eg": "IF ITEM :j :data > ITEM :k :data", "mark": ">"},
                   {"word": "Pass", "say": "One trip along the list, comparing neighbours.", "eg": "FOR [pass 1 :n - 1 1] [ ... ]", "mark": "pass"}],
         "cheat": [{"code": "IF ITEM :j :data > ITEM :k :data [ ... ]", "say": "Is the left neighbour bigger than the right one?"}]},
        {"type": "learn", "title": "All the passes",
         "html": "<p>One pass is not enough. Repeat the passes until the whole list is in order. For a list of <code>n</code> items, <code>n - 1</code> passes are enough.</p>"
                 "<p>After pass 1, the biggest item is in its final place. After pass 2, the two biggest are. So each pass can stop <strong>one item earlier</strong> than the pass before: the inner loop goes to <code>:n - :pass</code>.</p>"
                 "<p>The swap is its own procedure, <code>SWAP :a :b</code>, so the sort stays short and easy to read.</p>",
         "image": img("logo2-bubble-passes.svg", "A table of the passes of bubble sort on 50, 30, 90, 20, 70. Start: 50 30 90 20 70. After pass 1: 30 50 20 70 90. After pass 2: 30 20 50 70 90. After pass 3: 20 30 50 70 90. After pass 4: 20 30 50 70 90. The biggest items settle at the right end first and are shaded green."),
         "code": SWAP + ["MAKE \"data [50 30 90 20 70]", "MAKE \"n COUNT :data", "FOR [pass 1 :n - 1 1] [", "  FOR [j 1 :n - :pass 1] [", "    MAKE \"k :j + 1", "    IF ITEM :j :data > ITEM :k :data [SWAP :j :k]", "  ]", "  PRINT :data", "]"],
         "pseudo": ["FOR Pass ← 1 TO N - 1", "  FOR J ← 1 TO N - Pass", "    IF Data[J] > Data[J + 1] THEN", "      Temp ← Data[J]", "      Data[J] ← Data[J + 1]", "      Data[J + 1] ← Temp", "    ENDIF", "  NEXT J", "NEXT Pass"],
         "after": "<ul><li>Try it. One line is printed after each pass. The last line is <code>20 30 50 70 90</code>.</li>"
                  "<li>The outer loop counts the passes. The inner loop compares the neighbours.</li>"
                  "<li>Pass 4 changes nothing, because the list was already in order after pass 3. Plain bubble sort still does it.</li>"
                  "<li><code>SWAP :j :k</code> uses the spare box inside <code>SWAP</code>. <code>LOCAL \"t</code> keeps it private.</li></ul>",
         "remember": ["<strong>Sorting</strong> puts items in order.", "A <strong>swap</strong> needs a spare variable, or one value is lost.", "<strong>Bubble sort</strong> compares neighbours and swaps them when they are the wrong way round.", "After each <strong>pass</strong>, the biggest unsorted item has bubbled to the end."],
         "cheat": [{"code": "FOR [pass 1 :n - 1 1] [ FOR [j 1 :n - :pass 1] [ ... ] ]", "say": "Bubble sort: passes on the outside, neighbours on the inside."}, {"code": "SWAP :j :k", "say": "Swap two items of :data."}]},
        {"type": "learn", "title": "See the sort: before and after",
         "html": "<p>Now the bars. <code>ROW :y</code> draws the list as bars with the bottom of the bars at height <code>:y</code>. Draw one row before sorting and one after.</p>"
                 "<p>The helper procedures <code>BAR</code>, <code>ROW</code>, <code>SWAP</code> and <code>SORT</code> are written for you.</p>",
         "code": BAR + ROWBARS + SWAP + SORT + [DATA, "ROW 20", "SORT", "ROW -170"],
         "after": "<ul><li>Try it. The top row is the list as it was. The bottom row is the sorted list: the bars go up like a staircase.</li>"
                  "<li><code>SORT</code> changes <code>:data</code> itself, because <code>SETITEM</code> works on the list in place.</li>"
                  "<li>Change one number in the list, and run it again. The sort still works.</li></ul>",
         "cheat": [{"code": "ROW 20", "say": "Draw the list as a row of bars, with their bottoms at height 20."}, {"code": "SORT", "say": "Sort :data with bubble sort."}]},
        {"type": "quiz", "ask": "Why does a swap need a spare variable?", "options": ["Otherwise one of the values is overwritten and lost", "To make the swap faster", "Because SETITEM cannot change lists", "To count the swaps"], "answer": 0,
         "explain": "If item 1 is overwritten with item 2 first, the old value of item 1 is gone. The spare box keeps it safe."},
        {"type": "quiz", "ask": "After the first pass of bubble sort, where is the biggest item?", "options": ["At the end of the list", "At the start of the list", "In the middle", "Nowhere yet"], "answer": 0,
         "explain": "The biggest item keeps being swapped to the right until it reaches the end."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"data [3 1 2]", "MAKE \"t ITEM 1 :data", "SETITEM 1 :data ITEM 2 :data", "SETITEM 2 :data :t", "PRINT :data"],
         "options": ["1 3 2", "3 1 2", "1 2 3", "1 1 2"], "answer": 0,
         "explain": "This swaps items 1 and 2 only. The 3 and the 1 change places, and the 2 stays where it is."},
        {"type": "quiz", "ask": "A list has 6 items. How many passes does bubble sort need at most?", "options": ["5", "6", "3", "36"], "answer": 0,
         "explain": "n - 1 passes are enough. With 6 items that is 5."},
        {"type": "quiz", "ask": "Bubble sort compares each item with the item next to it.", "options": ["True", "False"], "answer": 0,
         "explain": "True. It compares neighbours, and swaps them if the left one is bigger."},
        {"type": "fill", "ask": "Finish the code. Swap the neighbours when the left one is bigger.",
         "code": ["MAKE \"data [5 3 4]", "MAKE \"j 1", "MAKE \"k 2", "IF ITEM :j :data [[>]] ITEM :k :data [", "  MAKE \"t ITEM :j :data", "  SETITEM :j :data ITEM :k :data", "  SETITEM :k :data [[:t]]", "]", "PRINT :data"],
         "extra": ["<", ":j"],
         "explain": "The swap happens when the left item is bigger than the right one. The saved value in :t goes into the right-hand place."},
        {"type": "code", "title": "Spot the bug: the lost value",
         "html": "<p>This <code>SWAP</code> forgot the spare box. The list should become <code>30 50 90</code>, but one value is lost.</p>"
                 "<p>Press ▶ Run and look at the Output panel. Then fix <code>SWAP</code>.</p>",
         "starter": ["TO SWAP :a :b", "  SETITEM :a :data ITEM :b :data", "  SETITEM :b :data ITEM :a :data", "END", "MAKE \"data [50 30 90]", "SWAP 1 2", "PRINT :data"],
         "hint": "After the first SETITEM, item :a already holds the other value, so the second SETITEM copies the same value back. Save item :a in :t first, and put :t into item :b.",
         "checks": [VALID, out(["30 50 90"], "Prints 30 50 90", "The Output panel should show 30 50 90. One value is lost if there is no spare box."), has(r"\bMAKE\s+\"t\b", "Saves an item in :t", "Start SWAP with MAKE \"t ITEM :a :data.")],
         "solution": SWAP + ["MAKE \"data [50 30 90]", "SWAP 1 2", "PRINT :data"]},
        task({"type": "code", "title": "Your turn: sort the other way",
              "html": "<p>This program sorts the list from the smallest to the biggest. Change it so that it sorts from the <strong>biggest to the smallest</strong>, and prints <code>90 70 50 30 20</code>.</p>"
                      "<p>You only need to change <strong>one</strong> symbol. Which one decides when two neighbours swap?</p>",
              "starter": SWAP + SORT + ["MAKE \"data [50 30 90 20 70]", "SORT", "PRINT :data"],
              "hint": "Neighbours swap when the left one is bigger (>). For biggest first, they must swap when the left one is smaller. Change > to < in SORT.",
              "checks": [VALID, out(["90 70 50 30 20"], "Prints 90 70 50 30 20", "The Output panel should show 90 70 50 30 20, biggest first."), has(r"ITEM\s+:j\s+:data\s*<\s*ITEM", "Swaps when the left item is smaller", "In SORT, change the > in the IF to <."), proc("SWAP", "SWAP is used", "SORT should still call SWAP.", inputs=2, used=1)],
              "solution": SWAP + [l.replace("> ITEM", "< ITEM") for l in SORT] + ["MAKE \"data [50 30 90 20 70]", "SORT", "PRINT :data"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: Animation with WAIT and CLEAN
L4 = {
    "id": "animating-algorithms",
    "title": "Animation: Watch an Algorithm Work",
    "summary": "Make pictures move with CLEAN and WAIT, then animate a search and a sort so you can watch every step.",
    "steps": [
        {"type": "learn", "title": "A moving picture is many pictures",
         "html": "<p>A film is a lot of still pictures shown one after another. Each still picture is a <strong>frame</strong>. If the frames change a little each time, your eyes see movement. This is <strong>animation</strong>.</p><!--term-->"
                 "<p>Logo makes a frame in three steps:</p><ol><li><code>CLEAN</code> wipes the drawing, but the turtle stays where it is.</li><li>Draw the picture for this frame.</li><li><code>WAIT</code> pauses, so your eyes can see the frame.</li></ol>"
                 "<p>Then the loop repeats with a slightly different picture. This square slides across the screen.</p>",
         "image": img("logo2-frames.svg", "A film strip of four frames. In each frame a square is a little further to the right. Under the strip, three steps repeat: CLEAN wipes the old picture, DRAW makes the new one, WAIT pauses. An arrow goes from WAIT back to CLEAN."),
         "code": ["FOR [x -100 100 20] [", "  CLEAN", "  PU SETXY :x 0 SETH 0 PD", "  REPEAT 4 [FD 30 RT 90]", "  WAIT 6", "]"],
         "after": "<ul><li>Try it. The square slides from left to right.</li>"
                  "<li>Each pass of the loop is one frame. <code>:x</code> is the place of the square, and it grows by 20 each frame.</li>"
                  "<li>Without <code>CLEAN</code>, every old square would stay on the screen, and you would see a long smear, not a moving square.</li>"
                  "<li>Press <strong>■ Stop</strong> any time to end an animation early.</li></ul>",
         "terms": [{"word": "Frame", "say": "One still picture in an animation.", "eg": "CLEAN  ...draw...  WAIT 6", "mark": "CLEAN"},
                   {"word": "Animation", "say": "Pictures that change a little each frame, so they seem to move.", "eg": "FOR [x -100 100 20] [ ... ]", "mark": "FOR"}],
         "cheat": [{"code": "CLEAN", "say": "Wipe the drawing. The turtle stays where it is."}, {"code": "WAIT 6", "say": "Pause for 6 sixtieths of a second."}]},
        {"type": "learn", "title": "How long is WAIT?",
         "html": "<p><code>WAIT 60</code> pauses for <strong>one second</strong>. <code>WAIT 30</code> is half a second, and <code>WAIT 6</code> is one tenth of a second.</p>"
                 "<p>A big number makes the animation slow, so you can study every frame. A small number makes it fast. A growing circle shows the idea.</p>",
         "code": ["FOR [size 10 100 10] [", "  CLEAN", "  ARC 360 :size", "  WAIT 10", "]"],
         "after": "<ul><li>Try it. A circle grows from small to big.</li>"
                  "<li>Change <code>WAIT 10</code> to <code>WAIT 40</code>. The animation is four times slower.</li>"
                  "<li>The Speed setting under the drawing does not change <code>WAIT</code>. You control the time yourself.</li>"
                  "<li>A program that uses <code>WAIT</code> shows each frame at once, and the program takes real time to finish.</li></ul>",
         "cheat": [{"code": "WAIT 60", "say": "Pause for one second."}]},
        {"type": "learn", "title": "Animate the search",
         "html": "<p>Now animate the linear search from lesson 1. Each time round the loop is one frame: <code>CLEAN</code>, draw the bars with <code>BARS</code>, then <code>WAIT</code>.</p>"
                 "<p>The orange bar is the item being checked. Watch it move along the list until it turns green.</p>",
         "code": SEARCH_HELP + [DATA, "MAKE \"target 120", "MAKE \"n COUNT :data", "MAKE \"i 1", "MAKE \"found 0",
                               "WHILE [AND :i <= :n :found = 0] [", "  CLEAN", "  BARS :i :found", "  WAIT 30", "  IF ITEM :i :data = :target [MAKE \"found :i]", "  IF :found = 0 [MAKE \"i :i + 1]", "]",
                               "CLEAN", "BARS :i :found"],
         "after": "<ul><li>Try it. The grey bars grow in number as the orange bar moves right. Then the last frame shows the green bar.</li>"
                  "<li>The loop draws the frame <strong>before</strong> it checks the item, so you see which bar is being checked.</li>"
                  "<li>The last <code>CLEAN</code> and <code>BARS</code> after the loop draw the final picture.</li></ul>",
         "cheat": [{"code": "CLEAN  BARS :i :found  WAIT 30", "say": "One frame of the animated search."}]},
        {"type": "learn", "title": "Animate the sort",
         "html": "<p>The bubble sort is just as easy to animate. A <code>FRAME</code> procedure wipes the screen, draws the bars and waits.</p>"
                 "<p>In each frame the two neighbours being compared are <strong>orange</strong>. Bars that have reached their final place are <strong>green</strong>. The rest are blue.</p>",
         "image": img("logo2-sort-frames.svg", "Four frames of an animated bubble sort on seven bars. Frame 1 compares the first two bars, shown in orange. Frame 2 shows them after a swap. Later frames show the biggest bars turning green at the right end. The last frame shows all seven bars in order, all green."),
         "code": BAR + SORTSHADE + FRAME + SWAP + ANIM_SORT + [DATA, "SORT"],
         "after": "<ul><li>Try it. The bars swap places in front of your eyes. The biggest bars turn green one by one.</li>"
                  "<li><code>FRAME :j :last</code> draws every bar. Bars after position <code>:last</code> are done, so they are green.</li>"
                  "<li>The last <code>FRAME 0 0</code> makes every bar green: the sort is finished.</li>"
                  "<li>The same <code>SORT</code> as before works. We only added <code>FRAME</code> calls to show what it is doing.</li></ul>",
         "remember": ["A <strong>frame</strong> is one still picture. Animation is many frames.", "A frame is <code>CLEAN</code>, draw, then <code>WAIT</code>.", "<code>WAIT 60</code> waits for one second.", "Show the state of the algorithm in each frame, to <strong>see</strong> how it works."],
         "cheat": [{"code": "FRAME :j :last", "say": "Draw one frame of the sort and wait."}]},
        {"type": "quiz", "ask": "What does CLEAN do?", "options": ["Wipes the drawing and leaves the turtle where it is", "Sends the turtle home", "Stops the program", "Rubs out the last line only"], "answer": 0,
         "explain": "CLEAN wipes the drawing. Unlike CLEARSCREEN, it does not move the turtle home."},
        {"type": "quiz", "ask": "How long does WAIT 30 wait?", "options": ["Half a second", "30 seconds", "One second", "A tenth of a second"], "answer": 0,
         "explain": "WAIT counts in sixtieths of a second. 30 sixtieths is half a second."},
        {"type": "quiz", "ask": "Why does each frame start with CLEAN?", "options": ["So the old frame does not stay on the screen", "To make the turtle faster", "To print the frame number", "To stop the loop"], "answer": 0,
         "explain": "Without CLEAN the new picture would be drawn on top of the old ones, and nothing would seem to move."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["FOR [i 1 3 1] [", "  CLEAN", "  PU HOME PD", "  REPEAT :i [FD 20 RT 90 FD 20 LT 90]", "  WAIT 10", "]"],
         "options": ["A staircase that grows by one step each frame", "Three staircases at once", "One step only", "Nothing, because WAIT stops it"], "answer": 0,
         "explain": "Frame 1 draws one step, frame 2 draws two, and frame 3 draws three. CLEAN wipes the old frame each time, so you see one staircase that grows."},
        {"type": "quiz", "ask": "An animation is many still pictures shown one after another.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Each picture is a frame, and each frame is a little different from the one before."},
        {"type": "fill", "ask": "Finish the frame. Wipe the screen, draw the bars, and then pause for half a second.",
         "code": ["FOR [i 1 4 1] [", "  [[CLEAN]]", "  PU SETXY :i * 30 - 80 0 PD", "  REPEAT 4 [FD 30 RT 90]", "  WAIT [[30]]", "]"], "extra": ["60", "HOME"],
         "explain": "CLEAN first, so the old frame disappears. WAIT 30 is half a second."},
        task({"type": "code", "title": "Spot the bug: the animation that smears",
              "html": "<p>This animation should slide one bar from the left to the right. But the old bars stay on the screen, so you get a whole row of bars.</p>"
                      "<p>Press ▶ Run to see the problem. Then fix the bug, so that the last frame shows <strong>one</strong> bar at the right.</p>",
              "starter": ["TO BAR :h", "  SETPENSIZE 24", "  FD :h", "  BK :h", "END", "SETPC blue", "FOR [x -100 100 40] [", "  PU SETXY :x -90 SETH 0 PD", "  BAR 80", "  WAIT 10", "]"],
              "hint": "Add CLEAN at the start of each frame, inside the loop. CLEAN wipes the old bar, so only the newest bar stays.",
              "checks": [VALID, has(r"\bCLEAN\b", "Uses CLEAN", "Add CLEAN at the start of the loop, so each frame starts with a clean screen."), has(r"\bWAIT\b", "Uses WAIT", "Keep WAIT so each frame stays on the screen for a moment."),
                         shape("The last frame is one bar at the right", "After the loop there should be just one bar, at the right. Old frames must be wiped with CLEAN.",
                               code=["TO BAR :h", "  SETPENSIZE 24", "  FD :h", "  BK :h", "END", "SETPC blue", "PU SETXY 100 -90 SETH 0 PD", "BAR 80"])],
              "solution": ["TO BAR :h", "  SETPENSIZE 24", "  FD :h", "  BK :h", "END", "SETPC blue", "FOR [x -100 100 40] [", "  CLEAN", "  PU SETXY :x -90 SETH 0 PD", "  BAR 80", "  WAIT 10", "]"]}, outline="off"),
        task({"type": "code", "title": "Your turn: animate the binary search",
              "html": "<p>The start of the binary search animation is ready. Each round of the loop should be one frame, using <code>ROWLINE</code> to show the part of the list that is still possible.</p>"
                      "<p>Make the loop show <strong>one row per round</strong>, with a pause. For every round:</p><ol><li><code>CLEAN</code> is not used here, because we want the rows to stay and pile up.</li><li>Draw the row with <code>ROWLINE</code>.</li><li><code>WAIT 30</code>, then move down 40 for the next row.</li></ol>",
              "starter": ROW + [SORTED, "MAKE \"target 59", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"found 0", "MAKE \"y 90",
                                "WHILE [AND :low <= :high :found = 0] [", "  MAKE \"mid INT ((:low + :high) / 2)", "  ; draw this round's row with ROWLINE", "  ; WAIT 30", "  MAKE \"y :y - 40",
                                "  IFELSE ITEM :mid :data = :target [MAKE \"found :mid] [", "    IFELSE ITEM :mid :data < :target [MAKE \"low :mid + 1] [MAKE \"high :mid - 1]", "  ]", "]"],
              "hint": "Add ROWLINE :low :high :mid :y and WAIT 30 inside the loop, before MAKE \"y :y - 40.",
              "checks": [VALID, has(r"\bROWLINE\s+:low\s+:high\s+:mid\s+:y\b", "Draws a row each round", "Inside the loop, call ROWLINE :low :high :mid :y.", 2), has(r"\bWAIT\b", "Waits in each round", "Add WAIT 30 inside the loop."),
                         shape("Draws three rows that get shorter", "The picture should have three rows, each one shorter than the one above.", code=ROW + RANGES[:-1])],
              "solution": ROW + [x for l in RANGES[:-1] for x in ([l, "  WAIT 30"] if l.startswith("  ROWLINE") else [l])]}, outline="off"),
    ],
}

# ---------------------------------------------------------------- Lesson 5: Arrow keys and game loops
KEYIF = ["    IF :k = \"up [SETH 0]", "    IF :k = \"right [SETH 90]", "    IF :k = \"down [SETH 180]", "    IF :k = \"left [SETH 270]"]
STEER = ["PU SETXY -150 -100 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + ["  ]", "  FD 3", "  WAIT 2", "]"]
EDGE = "  IF OR ABS XCOR > 180 ABS YCOR > 180 [BK 8]"
STEER_EDGE = ["PU SETXY -150 -100 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + ["  ]", "  FD 3", EDGE, "  WAIT 2", "]"]
GAME = ["PU SETXY 120 100 SETPC green PD", "ARC 360 12", "PU SETXY -150 -100 SETPC black SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + \
       ["  ]", "  FD 3", EDGE, "  IF DISTANCE [120 100] < 12 [PRINT [You win!] STOP]", "  WAIT 2", "]"]
GAME_KEYS = ["right"] * 90 + ["up"] * 70
PAINT = ["SETPENSIZE 3", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + ["    IF :k = \"r [SETPC red]", "    IF :k = \"g [SETPC green]", "    IF :k = \"b [SETPC blue]", "  ]", "  FD 3", EDGE, "  WAIT 2", "]"]

L5 = {
    "id": "arrow-keys-and-game-loops",
    "title": "Arrow Keys and Game Loops",
    "summary": "Read the keys that a player presses, steer the turtle with the arrow keys inside a game loop, and make a small game with a goal.",
    "steps": [
        {"type": "learn", "title": "Reading a key press",
         "html": "<p>So far your programs ran from start to end on their own. A <strong>game</strong> has to listen to the player. <code>READCHAR</code> waits for the player to press a key, and then gives back the <strong>name</strong> of the key.</p><!--term-->"
                 "<p>The arrow keys have the names <code>up</code>, <code>down</code>, <code>left</code> and <code>right</code>. Letters keep their own letter, in small letters. The space bar is <code>space</code>.</p>",
         "image": img("logo2-key-names.svg", "Four arrow keys drawn as a cross, with their names under them: up, left, down and right. Beside them are three more keys: the letter r, the space bar and the Enter key, with the names r, space and enter. READCHAR gives back one of these names as a word."),
         "code": ["PRINT [Press an arrow key]", "MAKE \"k READCHAR", "PRINT SENTENCE [You pressed] :k"],
         "test_keys": ["left"],
         "after": "<ul><li>Try it. The program waits. Press an arrow key on your keyboard, or tap an arrow button under the drawing.</li>"
                  "<li>The Output panel shows <code>You pressed left</code>, or whichever key you pressed.</li>"
                  "<li>The key name is a <strong>word</strong>. You can compare it with a word, like <code>:k = \"left</code>.</li></ul>",
         "terms": [{"word": "READCHAR", "say": "Waits for a key to be pressed and gives back its name, such as up or left.", "eg": "MAKE \"k READCHAR", "mark": "READCHAR"}],
         "cheat": [{"code": "MAKE \"k READCHAR", "say": "Wait for a key and keep its name in :k."}, {"code": "IF :k = \"left [SETH 270]", "say": "Turn to face left when the left key was pressed."}]},
        {"type": "learn", "title": "A game loop",
         "html": "<p><code>READCHAR</code> always <strong>waits</strong>. A game cannot wait, because the turtle must keep moving. So we use <code>KEYP</code>. It asks: <em>is a key press waiting?</em> It answers true or false, and never waits.</p><!--term-->"
                 "<p>The turtle keeps moving inside a <code>FOREVER</code> loop. This is a <strong>game loop</strong>. Each time round the loop:</p><ol><li>If a key is waiting, read it and turn.</li><li>Move the turtle forward.</li><li><code>WAIT</code> a moment, so the game runs at a speed you can follow.</li></ol><!--term-->"
                 "<p>A <code>FOREVER</code> loop never ends by itself. Press <strong>■ Stop</strong> (or the Esc key) to end the game.</p>",
         "image": img("logo2-game-loop.svg", "A game loop drawn as a circle of boxes with arrows. Box 1: is a key waiting? If yes, READCHAR and turn. Box 2: move forward. Box 3: WAIT. An arrow goes from WAIT back to the first box, so the loop repeats for ever until you press Stop."),
         "code": STEER,
         "test_keys": ["right", "down", "left"], "test_passes": 12,
         "after": "<ul><li>Try it. The turtle walks up the screen. Press an arrow key to turn it. Press <strong>■ Stop</strong> when you have had enough.</li>"
                  "<li>The turtle draws as it walks, so your path stays on the screen.</li>"
                  "<li>If you do not press a key, <code>KEYP</code> is false and the turtle just keeps going.</li>"
                  "<li>Make the game faster or slower by changing the <code>WAIT</code> number or the <code>FD</code> number.</li></ul>",
         "terms": [{"word": "KEYP", "say": "Asks if a key press is waiting. It says true or false and never waits.", "eg": "IF KEYP [ ... ]", "mark": "KEYP"},
                   {"word": "Game loop", "say": "A loop that goes on for ever: read the keys, move, draw, wait. In Logo it is FOREVER.", "eg": "FOREVER [ ... WAIT 2 ]", "mark": "FOREVER"}],
         "cheat": [{"code": "FOREVER [ ... ]", "say": "Repeat for ever. Stop it with the Stop button or Esc."}, {"code": "IF KEYP [ ... ]", "say": "Do something only if a key is waiting."}]},
        {"type": "learn", "title": "Stay on the screen",
         "html": "<p>In the game above, the turtle can walk off the edge of the screen. A game should have <strong>walls</strong>. After each move, check the position. If the turtle has gone too far, push it back.</p>"
                 "<p>You met <code>XCOR</code> and <code>YCOR</code> in Section 3, and <code>ABS</code> in Section 6. <code>ABS XCOR</code> is how far the turtle is from the middle, left or right. We use <code>OR</code>, so that either edge makes the turtle bounce back.</p>",
         "code": STEER_EDGE,
         "test_keys": ["left"], "test_passes": 120,
         "after": "<ul><li>Try it. Steer the turtle to the edge. It cannot go any further than about 180 steps from the middle.</li>"
                  "<li><code>OR ABS XCOR > 180 ABS YCOR > 180</code> is true when the turtle is too far left, right, up or down.</li>"
                  "<li><code>BK 8</code> pushes the turtle back inside.</li></ul>",
         "cheat": [{"code": "IF OR ABS XCOR > 180 ABS YCOR > 180 [BK 8]", "say": "Push the turtle back when it reaches an edge."}]},
        {"type": "learn", "title": "A goal to reach",
         "html": "<p>Now we can make a game. A green circle is the <strong>goal</strong>. The turtle starts at the bottom left. Steer it to the goal, and the game prints <code>You win!</code> and ends.</p>"
                 "<p><code>DISTANCE [120 100]</code> is how far the turtle is from the goal. When it is less than 12, you win. <code>STOP</code> ends the game.</p>",
         "code": GAME,
         "test_keys": GAME_KEYS, "test_passes": 300,
         "after": "<ul><li>Try it. Steer with the arrow keys to the green circle. The game says <code>You win!</code> and stops by itself.</li>"
                  "<li>The goal is drawn <strong>before</strong> the loop, so it stays on the screen.</li>"
                  "<li>Try moving the goal. Change both numbers in the <code>DISTANCE</code> line, and the <code>SETXY</code> line at the top, to the same place.</li></ul>",
         "remember": ["<code>READCHAR</code> waits for a key and gives back its name.", "<code>KEYP</code> asks if a key is waiting. It never waits.", "A <strong>game loop</strong> is a <code>FOREVER</code> loop with a <code>WAIT</code> in it.", "Check <code>XCOR</code>, <code>YCOR</code> and <code>DISTANCE</code> in the loop for walls and goals."],
         "cheat": [{"code": "IF DISTANCE [120 100] < 12 [ ... STOP]", "say": "Has the turtle reached the goal? Then finish the game."}]},
        {"type": "quiz", "ask": "What does KEYP tell the program?", "options": ["Whether a key press is waiting to be read", "The name of the last key", "How many keys the keyboard has", "Whether the game is over"], "answer": 0,
         "explain": "KEYP is true when a key has been pressed and not yet read. It never waits, so the game loop keeps going."},
        {"type": "quiz", "ask": "What does READCHAR give back when the player presses the left arrow?", "options": ["left", "37", "arrow", "a"], "answer": 0,
         "explain": "READCHAR gives back the name of the key as a word. The left arrow key is called left."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["IF KEYP [PRINT [A key was waiting]]", "PRINT [Finished]"],
         "options": ["Finished", "A key was waiting, then Finished", "Nothing at all", "A key was waiting"], "answer": 0,
         "explain": "No key has been pressed when the program starts, so KEYP is false and the IF does nothing. Then Finished is printed."},
        {"type": "quiz", "ask": "A FOREVER loop stops by itself after 100 times round.", "options": ["True", "False"], "answer": 1,
         "explain": "False. FOREVER never ends by itself. You stop it with the Stop button or the Esc key, or the program ends it with STOP."},
        {"type": "quiz", "ask": "Why does the game loop have a WAIT in it?", "options": ["So the game runs at a speed the player can follow", "To make the turtle draw a line", "To read the keys", "To end the game"], "answer": 0,
         "explain": "Without WAIT, the loop would run as fast as it can, and the turtle would race across the screen."},
        {"type": "fill", "ask": "Finish the code. When the right key is pressed, the turtle must face right (heading 90).",
         "code": ["PU SETXY -150 0 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k [[READCHAR]]", "    IF :k = \"right [ SETH [[90]] ]", "    IF :k = \"up [ SETH 0 ]", "  ]", "  FD 3", "  WAIT [[2]]", "]"],
         "test_passes": 40, "extra": ["KEYP", "180"],
         "explain": "READCHAR reads the key. Facing right is heading 90. WAIT 2 slows the loop so the player can follow the turtle."},
        task({"type": "code", "title": "Spot the bug: the key that does nothing",
              "html": "<p>This game should steer the turtle with the four arrow keys. But the <strong>left</strong> key does nothing.</p>"
                      "<p>Read the code and find out why. Remember the name of the left arrow. Then fix the bug. Submit tests the game by pressing keys for you.</p>",
              "starter": ["PU SETXY -150 -100 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR", "    IF :k = \"up [SETH 0]", "    IF :k = \"right [SETH 90]", "    IF :k = \"down [SETH 180]", "    IF :k = \"arrowleft [SETH 270]", "  ]", "  FD 3", EDGE, "  WAIT 2", "]"],
              "hint": "READCHAR gives back left for the left arrow key, not arrowleft. Change the word in the last IF.",
              "checks": [VALID, loop("FOREVER", "Uses a FOREVER game loop", "Keep the FOREVER loop."), with_keys(["left"], 5, [ends(-165, -100, "x", "x", tol=1, heading=270)], "The left key turns the turtle left", "Press the left key: the turtle should face left (heading 270) and walk to the left."),
                         with_keys(["right"], 5, [ends(-135, -100, "x", "x", tol=1, heading=90)], "The right key still works", "Press the right key: the turtle should face right (heading 90) and walk to the right.")],
              "solution": ["PU SETXY -150 -100 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR", "    IF :k = \"up [SETH 0]", "    IF :k = \"right [SETH 90]", "    IF :k = \"down [SETH 180]", "    IF :k = \"left [SETH 270]", "  ]", "  FD 3", EDGE, "  WAIT 2", "]"]}, outline="off"),
        task({"type": "code", "title": "Your turn: steer and paint",
              "html": "<p>Write a painting game. The arrow keys steer the turtle, like before. The <strong>letter keys</strong> change the pen colour:</p>"
                      "<ul><li><code>r</code> makes the pen red.</li><li><code>g</code> makes it green.</li><li><code>b</code> makes it blue.</li></ul>"
                      "<p>The loop and the wall check are made for you. Fill in the key rules. Submit presses the keys for you to test it.</p>",
              "starter": ["SETPENSIZE 3", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR", "    ; up: SETH 0, right: SETH 90, down: SETH 180, left: SETH 270", "    ; r: SETPC red, g: SETPC green, b: SETPC blue", "  ]", "  FD 3", EDGE, "  WAIT 2", "]"],
              "hint": "Copy the four IF lines for the arrow keys from the lessons. Then add IF :k = \"r [SETPC red], and the same for g (green) and b (blue).",
              "checks": [VALID, loop("FOREVER", "Uses a FOREVER game loop", "Keep the FOREVER loop."),
                         with_keys(["right", "down"], 6, [ends(3, -15, "x", "x", tol=1, heading=180)], "The arrow keys steer the turtle", "Press right, then down: the turtle should end at 3, -15 facing down (heading 180)."),
                         with_keys(["r"], 4, [cols("red", "x", "x")], "The r key paints red", "After the r key, the turtle should draw in red."),
                         with_keys(["g"], 4, [cols("green", "x", "x")], "The g key paints green", "After the g key, the turtle should draw in green."),
                         with_keys(["b"], 4, [cols("blue", "x", "x")], "The b key paints blue", "After the b key, the turtle should draw in blue.")],
              "solution": PAINT}, outline="off"),
    ],
}

# ---------------------------------------------------------------- Lesson 6: Counting steps (Big-O in plain words)
LINEARSTEPS = ["TO LINEARSTEPS :n", "  LOCAL \"steps", "  MAKE \"steps 0", "  FOR [i 1 :n 1] [MAKE \"steps :steps + 1]", "  OUTPUT :steps", "END"]
BINARYSTEPS = ["TO BINARYSTEPS :n", "  LOCAL \"steps", "  LOCAL \"low", "  LOCAL \"high", "  LOCAL \"mid", "  MAKE \"steps 0", "  MAKE \"low 1", "  MAKE \"high :n", "  WHILE [:low <= :high] [", "    MAKE \"mid INT ((:low + :high) / 2)",
               "    MAKE \"steps :steps + 1", "    MAKE \"low :mid + 1", "  ]", "  OUTPUT :steps", "END"]
BUBBLESTEPS = ["TO BUBBLESTEPS :n", "  LOCAL \"steps", "  MAKE \"steps 0", "  FOR [pass 1 :n - 1 1] [", "    FOR [j 1 :n - :pass 1] [MAKE \"steps :steps + 1]", "  ]", "  OUTPUT :steps", "END"]
TABLE = ["PRINT [items linear binary bubble]", "FOREACH [10 20 40 80] [", "  PRINT SENTENCE SENTENCE SENTENCE ? LINEARSTEPS ? BINARYSTEPS ? BUBBLESTEPS ?", "]"]

L6 = {
    "id": "counting-steps",
    "title": "Counting Steps: Which Algorithm Is Faster?",
    "summary": "Count the steps that searches and sorts need, see how the counts grow when the list gets longer, and meet Big-O in plain words.",
    "steps": [
        {"type": "learn", "title": "Count the steps, not the seconds",
         "html": "<p>Which is faster, a linear search or a binary search? You could time them in seconds. But the time depends on the computer. A better way is to count the <strong>steps</strong>. A <strong>step</strong> is one small piece of work, such as one check or one comparison.</p><!--term-->"
                 "<p>An algorithm that needs few steps is more <strong>efficient</strong>.</p><!--term-->"
                 "<p>The procedures below count the steps for a list of <code>n</code> items, in the <strong>worst case</strong>. The linear search checks all <code>n</code> items. The binary search halves the list each time, so <code>:low</code> keeps moving up until nothing is left.</p>",
         "image": img("logo2-count-steps.svg", "Counting steps for a list of 8 items. A linear search checks items 1 to 8, which is 8 steps. A binary search checks item 4, then 6, then 7, then 8, which is 4 steps. Each step is one tick mark."),
         "code": LINEARSTEPS + BINARYSTEPS + ["PRINT LINEARSTEPS 15", "PRINT BINARYSTEPS 15"],
         "after": "<ul><li>Try it. The Output panel shows <code>15</code> and then <code>4</code>.</li>"
                  "<li>A linear search of 15 items needs 15 steps. A binary search needs only 4.</li>"
                  "<li>Each procedure adds 1 to <code>:steps</code> every time it does one check. <code>OUTPUT :steps</code> gives the total back.</li>"
                  "<li><code>LOCAL</code> keeps <code>:steps</code> private to each procedure, so they cannot mix up each other's counts.</li></ul>",
         "terms": [{"word": "Step", "say": "One small piece of work in an algorithm, such as one comparison.", "eg": "MAKE \"steps :steps + 1", "mark": "steps"},
                   {"word": "Efficient", "say": "Needing few steps to do the job.", "eg": "BINARYSTEPS 15", "mark": "BINARYSTEPS"}],
         "cheat": [{"code": "MAKE \"steps :steps + 1", "say": "Count one step."}]},
        {"type": "learn", "title": "What happens when the list doubles?",
         "html": "<p>The size of the list matters. This program counts the steps for lists of 10, 20, 40 and 80 items. It also counts the comparisons for a bubble sort.</p>",
         "code": LINEARSTEPS + BINARYSTEPS + BUBBLESTEPS + TABLE,
         "after": "<ul><li>Try it. Look at how each column changes as the list doubles.</li>"
                  "<li><strong>Linear search</strong>: 10, 20, 40, 80. The steps double with the list.</li>"
                  "<li><strong>Binary search</strong>: 4, 5, 6, 7. Doubling the list adds only <strong>one</strong> step.</li>"
                  "<li><strong>Bubble sort</strong>: 45, 190, 780, 3160. Doubling the list makes about <strong>four times</strong> as many steps.</li></ul>",
         "image": img("logo2-growth.svg", "A table of steps for a list that doubles in size. For 10, 20, 40 and 80 items, linear search needs 10, 20, 40 and 80 steps, so it doubles each time. Binary search needs 4, 5, 6 and 7 steps, so it adds one each time. Bubble sort needs 45, 190, 780 and 3160 steps, so it grows about four times each time."),
         "cheat": [{"code": "FOREACH [10 20 40 80] [ ... ]", "say": "Try the same test on four list sizes."}]},
        {"type": "learn", "title": "Big-O in plain words",
         "html": "<p>Computer scientists describe how the number of steps <strong>grows</strong> when the list gets bigger. You have just seen three kinds of growth:</p>"
                 "<ul><li><strong>Straight-line growth</strong>: double the list, double the steps. This is a linear search.</li>"
                 "<li><strong>Very slow growth</strong>: double the list, add one step. This is a binary search.</li>"
                 "<li><strong>Fast growth</strong>: double the list, about four times the steps. This is a bubble sort.</li></ul>"
                 "<p>For a short list, all three are fine. For a list of a million items, the difference is huge. A binary search needs about 20 steps. A linear search needs up to a million.</p>"
                 + grownup("<p>Computer scientists write the growth in a short form called <strong>Big-O notation</strong>. A linear search is <code>O(n)</code>, which is said \"order n\". A binary search is <code>O(log n)</code>, \"order log n\". A bubble sort is <code>O(n²)</code>, \"order n squared\". Big-O ignores small details and looks only at the shape of the growth. You will meet it again if you study computer science after IGCSE.</p>"),
         "remember": ["Count the <strong>steps</strong>, not the seconds: steps are the same on every computer.", "A <strong>linear search</strong> needs about <code>n</code> steps. Double the list, double the steps.", "A <strong>binary search</strong> adds only one step when the list doubles.", "A <strong>bubble sort</strong> needs about four times the steps when the list doubles."],
         "cheat": [{"code": "O(n)  O(log n)  O(n²)", "say": "Big-O names for linear search, binary search and bubble sort."}]},
        {"type": "quiz", "ask": "Why do computer scientists count steps instead of timing seconds?", "options": ["The number of steps is the same on every computer", "Seconds are too hard to measure", "Steps are always smaller than seconds", "A computer cannot count seconds"], "answer": 0,
         "explain": "A fast computer and a slow computer take different times, but they need the same number of steps."},
        {"type": "quiz", "ask": "A linear search needs 100 steps for 100 items. About how many steps for 200 items?", "options": ["200", "101", "400", "100"], "answer": 0,
         "explain": "A linear search checks each item, so double the items means double the steps."},
        {"type": "quiz", "ask": "About how many checks does a binary search need for 1000 sorted items, at most?", "options": ["10", "1000", "500", "100"], "answer": 0,
         "explain": "1000 halves to 500, 250, 125, 62, 31, 15, 7, 3, 1: about 10 checks."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": BUBBLESTEPS + ["PRINT BUBBLESTEPS 4"],
         "options": ["6", "4", "3", "16"], "answer": 0,
         "explain": "With 4 items, pass 1 makes 3 comparisons, pass 2 makes 2 and pass 3 makes 1. 3 + 2 + 1 = 6."},
        {"type": "quiz", "ask": "When the list size doubles, bubble sort needs about twice as many steps.", "options": ["True", "False"], "answer": 1,
         "explain": "False. It needs about four times as many steps, so a bubble sort gets slow very quickly on long lists."},
        {"type": "fill", "ask": "Finish the step counter. It must count how many items a linear search checks.",
         "code": ["TO LINEARSTEPS :n", "  LOCAL \"steps", "  MAKE \"steps 0", "  FOR [i 1 :n 1] [MAKE \"steps :steps [[+]] 1]", "  [[OUTPUT]] :steps", "END", "PRINT LINEARSTEPS 12"], "extra": ["-", "PRINT"],
         "explain": "Each pass adds 1 to :steps. OUTPUT gives the final count back to whoever asked."},
        {"type": "code", "title": "Spot the bug: the counter that starts again",
         "html": "<p>This procedure should count the comparisons of a bubble sort. For 5 items the answer is <code>10</code>, but it prints <code>1</code>.</p>"
                 "<p>Press ▶ Run, then find the line that resets the count again and again.</p>",
         "starter": ["TO BUBBLESTEPS :n", "  LOCAL \"steps", "  FOR [pass 1 :n - 1 1] [", "    FOR [j 1 :n - :pass 1] [", "      MAKE \"steps 0", "      MAKE \"steps :steps + 1", "    ]", "  ]", "  OUTPUT :steps", "END", "PRINT BUBBLESTEPS 5"],
         "hint": "The line MAKE \"steps 0 runs every time round the inner loop, so the count goes back to 0 each time. Move it before the loops, so it only runs once.",
         "checks": [VALID, out(["10"], "Prints 10", "BUBBLESTEPS 5 should print 10."), reports("BUBBLESTEPS", [[[5], 10], [[6], 15], [[2], 1]], "BUBBLESTEPS counts correctly", "BUBBLESTEPS 5 should give 10, BUBBLESTEPS 6 should give 15 and BUBBLESTEPS 2 should give 1.")],
         "solution": BUBBLESTEPS + ["PRINT BUBBLESTEPS 5"]},
        task({"type": "code", "title": "Your turn: finish BINARYSTEPS",
              "html": "<p>This <code>BINARYSTEPS</code> counts the checks of a binary search that goes to the top of the list (the worst case). One line is missing, so it never stops.</p>"
                      "<p>After finding <code>:mid</code> and counting the step, the lower half is thrown away: <code>:low</code> must move up to <code>:mid + 1</code>. Add that line. The last lines print the steps for 15, 31 and 63 items.</p>",
              "starter": ["TO BINARYSTEPS :n", "  LOCAL \"steps", "  LOCAL \"low", "  LOCAL \"high", "  LOCAL \"mid", "  MAKE \"steps 0", "  MAKE \"low 1", "  MAKE \"high :n", "  WHILE [:low <= :high] [", "    MAKE \"mid INT ((:low + :high) / 2)", "    MAKE \"steps :steps + 1", "    ; throw the lower half away: move :low", "  ]", "  OUTPUT :steps", "END", "PRINT BINARYSTEPS 15", "PRINT BINARYSTEPS 31", "PRINT BINARYSTEPS 63"],
              "hint": "Add MAKE \"low :mid + 1 inside the WHILE loop, after the line that counts the step.",
              "checks": [VALID, reports("BINARYSTEPS", [[[7], 3], [[8], 4], [[15], 4], [[16], 5]], "BINARYSTEPS counts correctly", "BINARYSTEPS 7 should give 3, BINARYSTEPS 8 should give 4 and BINARYSTEPS 16 should give 5."),
                         out(["4", "5", "6"], "Prints 4, 5 and 6", "The Output panel should show 4, 5 and 6."), has(r"MAKE\s+\"low\s+:mid\s*\+\s*1", "Moves :low up", "Add MAKE \"low :mid + 1 inside the loop.", 1)],
              "solution": BINARYSTEPS + ["PRINT BINARYSTEPS 15", "PRINT BINARYSTEPS 31", "PRINT BINARYSTEPS 63"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 7: quiz and choose your project
L7 = {
    "id": "section-8-quiz-and-project",
    "title": "Section 8 Quiz and Choose Your Project",
    "summary": "Check what you know about searching, sorting, animation, keys and counting steps. Then choose a final project to finish the course.",
    "steps": [
        {"type": "learn", "title": "Section 8 review",
         "html": "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Choose <strong>one</strong> final project and build it.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "Which search needs the list to be sorted?", "options": ["Binary search", "Linear search", "Both of them", "Neither of them"], "answer": 0,
         "explain": "Binary search compares with the middle item and throws half away. That only works when the items are in order."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"data [30 10 20]", "MAKE \"t ITEM 1 :data", "SETITEM 1 :data ITEM 2 :data", "SETITEM 2 :data :t", "PRINT :data"],
         "options": ["10 30 20", "30 10 20", "10 20 30", "10 10 20"], "answer": 0,
         "explain": "This swaps items 1 and 2: 30 and 10 change places. Item 3 stays as it was."},
        {"type": "quiz", "ask": "About how many checks does a binary search need at most for 1000 sorted items?", "options": ["10", "1000", "500", "100"], "answer": 0,
         "explain": "Each check halves the list, so 1000 items need about 10 checks."},
        {"type": "quiz", "ask": "Which three things make one frame of an animation?", "options": ["CLEAN, draw, WAIT", "WAIT, WAIT, WAIT", "FD, BK, RT", "PRINT, STOP, OUTPUT"], "answer": 0,
         "explain": "Wipe the old picture with CLEAN, draw the new one, then WAIT so it can be seen."},
        {"type": "quiz", "ask": "Which of these never waits for the player to press a key?", "options": ["KEYP", "READCHAR", "Both of them", "Neither of them"], "answer": 0,
         "explain": "READCHAR waits for a key. KEYP only asks if a key is waiting, so a game loop can carry on."},
        {"type": "quiz", "ask": "Bubble sort can sort a list that is in a random order.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Bubble sort swaps neighbours until everything is in order, whatever the starting order."},
        {"type": "quiz", "ask": "A list of 6 items is sorted with bubble sort. After 2 passes, how many items are certain to be in their final place?", "options": ["2", "6", "4", "1"], "answer": 0,
         "explain": "Each pass puts the next biggest item at the end. After 2 passes, the 2 biggest items are in place."},
        {"type": "quiz", "ask": "A list gets twice as long. Which search needs only one more step?", "options": ["Binary search", "Linear search", "Both of them", "Neither of them"], "answer": 0,
         "explain": "Binary search halves the list each time, so doubling the list adds just one more halving."},
        {"type": "fill", "ask": "Finish the binary search step. The middle item is too big, so the top half must be thrown away.",
         "code": [SORTED, "MAKE \"target 25", "MAKE \"low 1", "MAKE \"high COUNT :data", "MAKE \"mid INT ((:low + :high) / 2)", "IFELSE ITEM :mid :data < :target [ MAKE \"low :mid + 1 ] [ MAKE \"high :mid [[-]] 1 ]", "PRINT SENTENCE [[[:low]]] :high"], "extra": ["+", ":mid"],
         "explain": "The middle item (44) is bigger than 25, so :high moves down to :mid - 1. The program then prints the new low and high."},
        {"type": "fill", "ask": "Finish the animation frame. Wipe the screen first, then wait for a moment.",
         "code": ["FOR [x -100 100 50] [", "  [[CLEAN]]", "  PU SETXY :x 0 PD", "  REPEAT 4 [FD 30 RT 90]", "  [[WAIT]] 6", "]"], "extra": ["HOME", "PRINT"],
         "explain": "CLEAN removes the last frame, and WAIT keeps the new one on the screen for a moment."},
        {"type": "learn", "title": "Choose your final project",
         "html": "<p>You now know how to search, sort, animate and read the keys. It is time for your <strong>final project</strong>. Choose <strong>one</strong>. Each has two parts and a printable certificate at the end.</p>"
                 "<ul><li><strong>Project A: Sorting Show.</strong> Colourful bars that sort themselves in front of your eyes.</li>"
                 "<li><strong>Project B: Generative Art.</strong> A program that paints a different picture each time, using RANDOM and a list of colours.</li>"
                 "<li><strong>Project C: Turtle Mine Run.</strong> A game: steer the turtle to the flag with the arrow keys, and miss the mines.</li></ul>"
                 "<p>Go to the project you have chosen:</p>"
                 "<p><a class=\"quiz-button pdf-secondary\" href=\"project-sorting-show.html\">Project A: Sorting Show</a> "
                 "<a class=\"quiz-button pdf-secondary\" href=\"project-generative-art.html\">Project B: Generative Art</a> "
                 "<a class=\"quiz-button pdf-secondary\" href=\"project-turtle-mine-run.html\">Project C: Turtle Mine Run</a></p>"
                 "<p>You can do more than one. Each one gives you a certificate.</p>",
         "image": img("logo2-projects.svg", "Three project cards side by side. Project A: Sorting Show, with eight coloured bars of different heights. Project B: Generative Art, with a scribbly coloured random walk. Project C: Turtle Mine Run, with a green flag, red mines and a path from the bottom left to the flag.")},
    ],
}

# ---------------------------------------------------------------- Project A: Sorting Show
COLS = "MAKE \"colours [red orange yellow green cyan blue violet magenta]"
DATA8 = "MAKE \"data [100 40 140 20 120 60 80 160]"
ROW8 = ["TO ROW :y", "  PU SETXY -126 :y SETH 0 PD", "  FOREACH :data [SETPC ITEM (? / 20) :colours BAR ? PU RT 90 FD 36 LT 90 PD]", "END"]
SORT8 = ["TO SORT", "  MAKE \"n COUNT :data", "  FOR [pass 1 :n - 1 1] [", "    FOR [j 1 :n - :pass 1] [", "      MAKE \"k :j + 1", "      IF ITEM :j :data > ITEM :k :data [", "        SWAP :j :k", "        FRAME", "      ]", "    ]", "  ]", "END"]
FRAME8 = ["TO FRAME", "  CLEAN", "  ROW -90", "  WAIT 15", "END"]
SHOW_ALL = BAR + SWAP + [COLS, DATA8] + ROW8 + FRAME8 + SORT8 + ["ROW -90", "SORT", "PRINT :data"]

PA = {
    "id": "project-sorting-show",
    "title": "Project A: Sorting Show",
    "final": True, "certificate": True, "certificate_text": "and built the Sorting Show project.",
    "summary": "Build a sorting show: eight coloured bars sort themselves with a bubble sort, one swap at a time, as an animation.",
    "steps": [
        {"type": "learn", "title": "Plan the show",
         "html": "<p>This is a big program, so <strong>break it into small jobs</strong>, as you did in Section 1:</p>"
                 "<ol><li><code>ROW :y</code>: draw the list as bars. Each bar gets its own colour, picked from a list of colours.</li><li><code>SWAP :a :b</code>: swap two items (it is given to you).</li><li><code>SORT</code>: bubble sort, which calls <code>SWAP</code>.</li><li><code>FRAME</code>: wipe the screen, draw the row, wait. <code>SORT</code> calls it after every swap.</li></ol>"
                 "<p>The colour of a bar depends on its <strong>value</strong>: the value divided by 20 is the item number in the colour list. So a bar keeps its colour when it moves, and you can follow each one.</p>"
                 "<p>You do jobs 1 in part 1, and job 4 in part 2.</p>",
         "image": img("logo2-show-plan.svg", "A plan for the sorting show in four boxes. 1 ROW: draw the bars, each in its own colour. 2 SWAP: change two items over. 3 SORT: bubble sort, calls SWAP. 4 FRAME: clean, draw the row, wait. Arrows show that SORT calls SWAP and FRAME."),
         "cheat": [{"code": "SETPC ITEM (? / 20) :colours", "say": "Pick the colour from the list using the bar's value."}]},
        task({"type": "code", "project": True, "title": "Project part 1: coloured bars",
              "html": "<p>Write the inside of <code>ROW :y</code>. It must:</p>"
                      "<ol><li>Move to <code>-126</code> across and <code>:y</code> up, facing up, with the pen down: <code>PU SETXY -126 :y SETH 0 PD</code>.</li>"
                      "<li>Use <code>FOREACH :data</code> to draw one bar for each item.</li><li>For each bar, set the colour with <code>SETPC ITEM (? / 20) :colours</code>, draw <code>BAR ?</code>, then move 36 to the right: <code>PU RT 90 FD 36 LT 90 PD</code>.</li></ol>"
                      "<p><code>BAR</code> and the lists are made for you. The last line draws the row.</p>",
              "starter": BAR + [COLS, DATA8, "TO ROW :y", "  ; move to the start of the row", "  ; FOREACH :data: colour, BAR ?, move 36 to the right", "END", "ROW -90"],
              "trace": BAR + [COLS, DATA8] + ROW8 + ["ROW -90"],
              "hint": "PU SETXY -126 :y SETH 0 PD, then FOREACH :data [SETPC ITEM (? / 20) :colours BAR ? PU RT 90 FD 36 LT 90 PD].",
              "checks": [VALID, shape("Draws eight coloured bars", "You need eight bars, each in its own colour, starting at the left.", code=BAR + [COLS, DATA8] + ROW8 + ["ROW -90"]), has(r"\bFOREACH\b", "Uses FOREACH", "Use FOREACH :data [ ... ] to draw one bar for each item."),
                         ncols(8, "Uses eight colours", "Pick the colour with SETPC ITEM (? / 20) :colours."), proc("ROW", "ROW has one input and is used", "Write TO ROW :y ... END and call it with ROW -90.", inputs=1, used=1)],
              "solution": BAR + [COLS, DATA8] + ROW8 + ["ROW -90"]}, outline="on"),
        task({"type": "code", "project": True, "title": "Project part 2: make it move",
              "html": "<p>Now the animation. <code>ROW</code>, <code>SWAP</code> and <code>SORT</code> are written for you. <code>SORT</code> already calls <code>FRAME</code> after every swap, but <code>FRAME</code> has no body yet.</p>"
                      "<ol><li>In <code>FRAME</code>, wipe the screen with <code>CLEAN</code>.</li><li>Draw the row with <code>ROW -90</code>.</li><li><code>WAIT 15</code>, a quarter of a second.</li></ol>"
                      "<p>Then run it, and watch the bars sort. At the end, the program prints the sorted list.</p>",
              "starter": BAR + SWAP + [COLS, DATA8] + ROW8 + ["TO FRAME", "  ; CLEAN, draw the row, WAIT 15", "END"] + SORT8 + ["ROW -90", "SORT", "PRINT :data"],
              "trace": BAR + [COLS, "MAKE \"data [20 40 60 80 100 120 140 160]"] + ROW8 + ["ROW -90"],
              "hint": "TO FRAME: CLEAN, then ROW -90, then WAIT 15. Nothing else changes.",
              "checks": [VALID, out(["20 40 60 80 100 120 140 160"], "Prints the sorted list", "The Output panel should show 20 40 60 80 100 120 140 160."), has(r"\bCLEAN\b", "Uses CLEAN", "Start FRAME with CLEAN."), has(r"\bWAIT\b", "Uses WAIT", "End FRAME with WAIT 15."),
                         shape("The last frame shows the sorted bars", "The bars should end up in order, from the shortest to the tallest.", code=BAR + [COLS, "MAKE \"data [20 40 60 80 100 120 140 160]"] + ROW8 + ["ROW -90"]),
                         proc("FRAME", "FRAME is called after the swaps", "SORT should call FRAME after every swap.", inputs=0, used=2)],
              "solution": BAR + SWAP + [COLS, DATA8] + ROW8 + FRAME8 + SORT8 + ["ROW -90", "SORT", "PRINT :data"]}, outline="on"),
        {"type": "learn", "title": "Well done, programmer!",
         "image": img("logo2-show-finished.svg", "The finished sorting show: eight bars in rainbow colours standing in order, from the shortest on the left to the tallest on the right."),
         "html": "<p>You built a program that <strong>shows</strong> an algorithm at work. You used a list, procedures, a bubble sort, SWAP and an animation, all in one project.</p>"
                 "<p>Want more? Change the numbers in <code>:data</code> (keep them to multiples of 20 up to 160), or make <code>WAIT</code> shorter to speed the show up.</p>"
                 "<p>Print your certificate on the next screen. Then try Python Course, which uses the same ideas.</p>"},
    ],
}

# ---------------------------------------------------------------- Project B: Generative art
WALK1 = ["MAKE \"colours [red orange magenta blue green]", "PU HOME PD SETPENSIZE 2", "REPEAT 200 [", "  SETPC ITEM (1 + RANDOM COUNT :colours) :colours", "  RT RANDOM 90 - 45", "  FD 4 + RANDOM 12",
         "  IF OR ABS XCOR > 180 ABS YCOR > 180 [SETH TOWARDS [0 0]]", "]"]
WALK2 = ["MAKE \"colours [red orange yellow green blue violet]", "TO WALK :steps", "  REPEAT :steps [", "    SETPC ITEM (1 + RANDOM COUNT :colours) :colours", "    RT RANDOM 100 - 50", "    FD 3 + RANDOM 10",
         "    IF OR ABS XCOR > 180 ABS YCOR > 180 [SETH TOWARDS [0 0]]", "  ]", "END", "SETPENSIZE 2", "PU SETXY -100 80 PD", "WALK 100", "SETPENSIZE 4", "PU SETXY 100 60 PD", "WALK 80", "SETPENSIZE 6", "PU SETXY 0 -90 PD", "WALK 60"]

PB = {
    "id": "project-generative-art",
    "title": "Project B: Generative Art",
    "final": True, "certificate": True, "certificate_text": "and made a piece of generative art.",
    "summary": "Write an algorithm that paints a different picture every time, using RANDOM, a list of colours and a loop.",
    "steps": [
        {"type": "learn", "title": "Art made by an algorithm",
         "html": "<p><strong>Generative art</strong> is art made by a program that follows a few rules and makes some random choices. Every run gives a new picture.</p>"
                 "<p>Our rules are for a <strong>random walk</strong>. Each step, the turtle:</p><ol><li>picks a random colour from a list,</li><li>turns a random amount,</li><li>moves forward a random distance,</li><li>and if it has gone too far from the middle, turns to face the middle again.</li></ol>"
                 "<p>You will write the rules in part 1, and turn them into a procedure of your own in part 2.</p>",
         "image": img("logo2-s8-random-walk.svg", "A random walk drawn as a scribbly line of many short coloured pieces, in red, orange, magenta, blue and green, wandering around the middle of the screen. A box lists four rules: pick a random colour, turn a random amount, move a random distance, turn back to the middle if too far away."),
         "code": WALK1,
         "after": "<ul><li>Try it. Run it a few times. Each picture is different.</li>"
                  "<li><code>ITEM (1 + RANDOM COUNT :colours) :colours</code> picks a random colour from the list.</li>"
                  "<li><code>RT RANDOM 90 - 45</code> turns between 45 left and 44 right.</li>"
                  "<li><code>SETH TOWARDS [0 0]</code> turns the turtle to face the middle.</li></ul>",
         "cheat": [{"code": "ITEM (1 + RANDOM COUNT :colours) :colours", "say": "A random item of the list."}, {"code": "SETH TOWARDS [0 0]", "say": "Face the middle of the screen."}]},
        task({"type": "code", "project": True, "title": "Project part 1: a random walk",
              "html": "<p>Write the loop of the random walk. Inside <code>REPEAT 200 [ ... ]</code>, do these four things in order:</p>"
                      "<ol><li><code>SETPC</code> with a random item of <code>:colours</code>.</li><li><code>RT RANDOM 90 - 45</code>.</li><li><code>FD 4 + RANDOM 12</code>.</li><li>If <code>OR ABS XCOR &gt; 180 ABS YCOR &gt; 180</code>, then <code>SETH TOWARDS [0 0]</code>.</li></ol>"
                      "<p>The list of colours and the start are made for you.</p>",
              "starter": ["MAKE \"colours [red orange magenta blue green]", "PU HOME PD SETPENSIZE 2", "REPEAT 200 [", "  ; pick a random colour", "  ; turn a random amount", "  ; move forward a random distance", "  ; face the middle if too far away", "]"],
              "hint": "SETPC ITEM (1 + RANDOM COUNT :colours) :colours, then RT RANDOM 90 - 45, then FD 4 + RANDOM 12, then the IF line.",
              "checks": [VALID, has(r"\bRANDOM\b", "Uses RANDOM", "Use RANDOM to make the colour, the turn and the distance random.", 3), has(r"\b(REPEAT|FOR|WHILE)\b", "Uses a loop", "Keep the REPEAT 200 loop."), lst(),
                         ncols(4, "Uses at least four colours", "Pick the colour at random from the list inside the loop."), lines_min(60, "Draws a long, winding path", "The walk should have many short pieces. Check that FD is inside the loop."),
                         has(r"TOWARDS", "Turns back to the middle", "Add IF OR ABS XCOR > 180 ABS YCOR > 180 [SETH TOWARDS [0 0]].")],
              "solution": WALK1}, outline="off"),
        task({"type": "code", "project": True, "title": "Project part 2: your own art",
              "html": "<p>Now make it <strong>yours</strong>. Turn the walk into a procedure with an input, <code>WALK :steps</code>, and use it to paint a picture of your own. For example, three walks in different places and with different pen sizes.</p>"
                      "<p>Your program must:</p><ul><li>have a procedure of your own that uses <code>REPEAT</code> or <code>FOR</code>,</li><li>use <code>RANDOM</code> and a list of colours (at least 4 colours),</li><li>stay on the screen, and</li><li>draw something long and winding.</li></ul>"
                      "<p>Ideas: change the colours, the turns, the pen size, or the places the walks start. Press ▶ Run many times, and keep the version you like best.</p>",
              "starter": ["; Write TO WALK :steps ... END", "; Make a list of colours", "; Use PU SETXY ... PD to start each walk in a new place", "; Call WALK more than once"],
              "hint": "Copy the loop from part 1 into TO WALK :steps, with REPEAT :steps [ ... ] instead of REPEAT 200. Then move with PU SETXY ... PD and call WALK 100 a few times.",
              "checks": [VALID, has(r"\bTO\s+\w+", "Has a procedure of your own", "Write a procedure with TO ... END, for example TO WALK :steps."), has(r"\bRANDOM\b", "Uses RANDOM", "Use RANDOM for the colours, the turns or the distances."), lst(),
                         has(r"\b(REPEAT|FOR|WHILE)\b", "Uses a loop", "Use REPEAT or FOR to take many steps."), ncols(4, "Uses at least four colours", "Use a list of at least four colours and pick from it at random."),
                         lines_min(80, "Draws a long, winding picture", "The picture should have many pieces. Use more steps, or call WALK more than once.")],
              "solution": WALK2}, outline="off"),
        {"type": "learn", "title": "Well done, programmer!",
         "image": img("logo2-art-finished.svg", "A finished piece of generative art: three coloured random walks in different places, drawn with thin, medium and thick pens, in six colours."),
         "html": "<p>You made art with an algorithm. The rules are yours, but the program makes thousands of small random choices, so you never get the same picture twice.</p>"
                 "<p>Want more? Add a <code>SETBG black</code> for a night sky, add a fourth walk, or turn the walk into a spiral by making each turn a little bigger.</p>"
                 "<p>Print your certificate on the next screen. Then try Python Course, which uses the same ideas.</p>"},
    ],
}

# ---------------------------------------------------------------- Project C: Turtle mine run
MINES = ["MAKE \"mines [[-50 -50] [20 40] [90 -30]]"]
MINERUN = MINES + ["PU SETXY 130 130 SETPC green PD", "ARC 360 12", "SETPC red", "FOREACH :mines [PU SETPOS ? PD ARC 360 10]", "PU SETXY -150 -150 SETPC black SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + \
          ["  ]", "  FD 3", EDGE, "  FOREACH :mines [IF DISTANCE ? < 14 [PRINT [Boom! Try again.] STOP]]", "  IF DISTANCE [130 130] < 12 [PRINT [You win!] STOP]", "  WAIT 2", "]"]
WIN_KEYS = ["right"] * 94 + ["up"] * 95
BOOM_KEYS = ["up"] * 33 + ["right"] * 45
RUN1 = ["PU SETXY -150 -150 SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + ["  ]", "  FD 3", EDGE, "  WAIT 2", "]"]

PC = {
    "id": "project-turtle-mine-run",
    "title": "Project C: Turtle Mine Run",
    "final": True, "certificate": True, "certificate_text": "and built the Turtle Mine Run game.",
    "summary": "Build a small game: steer the turtle with the arrow keys to the green flag, without touching the red mines.",
    "steps": [
        {"type": "learn", "title": "Plan the game",
         "html": "<p>The turtle starts at the bottom left. The goal is the green flag at the top right. Three red <strong>mines</strong> lie in the way. If the turtle goes near a mine, the game prints <code>Boom! Try again.</code> and ends.</p>"
                 "<p>Break the game into small jobs:</p><ol><li>The steering loop with the four arrow keys, and the walls (like the lesson before).</li><li>Draw the flag and the mines before the loop starts.</li><li>In the loop, test <code>DISTANCE</code> to each mine, and to the flag.</li></ol>"
                 "<p>The mines are a <strong>list of positions</strong>: <code>[[-50 -50] [20 40] [90 -30]]</code>. <code>FOREACH</code> goes through them, and <code>?</code> is one position. You do jobs 1 in part 1, and jobs 2 and 3 in part 2.</p>",
         "image": img("logo2-mine-run.svg", "A plan for the Turtle Mine Run. The screen shows a green flag at the top right, three red mines in the middle, and the turtle at the bottom left. A dotted path goes from the turtle along the bottom and up the right side to the flag, missing the mines. Three notes explain: steer with the arrow keys, near a mine means Boom, near the flag means You win."),
         "cheat": [{"code": "FOREACH :mines [IF DISTANCE ? < 14 [ ... STOP]]", "say": "Check the distance to every mine."}, {"code": "SETPOS ?", "say": "Move to a position kept in a list."}]},
        task({"type": "code", "project": True, "title": "Project part 1: steer and stay inside",
              "html": "<p>Write the game loop. The turtle starts at the bottom left (<code>-150 -150</code>), facing up. Inside <code>FOREVER [ ... ]</code>:</p>"
                      "<ol><li>If a key is waiting, read it with <code>READCHAR</code>, and turn: up is <code>SETH 0</code>, right is <code>SETH 90</code>, down is <code>SETH 180</code> and left is <code>SETH 270</code>.</li>"
                      "<li>Move <code>FD 3</code>.</li><li>Push the turtle back inside the walls: <code>IF OR ABS XCOR &gt; 180 ABS YCOR &gt; 180 [BK 8]</code>.</li><li><code>WAIT 2</code>.</li></ol>"
                      "<p>Submit presses the keys for you to test your game.</p>",
              "starter": ["PU SETXY -150 -150 SETH 0 PD", "FOREVER [", "  ; if a key is waiting, read it and turn", "  ; FD 3", "  ; stay inside the walls", "  ; WAIT 2", "]"],
              "hint": "Use the loop from the lesson: IF KEYP [MAKE \"k READCHAR then four IF :k = ... lines], FD 3, the IF OR ABS ... [BK 8] line, and WAIT 2.",
              "checks": [VALID, loop("FOREVER", "Uses a FOREVER game loop", "Put your game inside FOREVER [ ... ]."), has(r"\bKEYP\b", "Uses KEYP", "Use IF KEYP [ ... ] so the game never waits for a key."),
                         with_keys(["right"], 5, [ends(-135, -150, "x", "x", tol=1, heading=90)], "The right key steers right", "Press the right key: the turtle should face right (heading 90) and walk to the right."),
                         with_keys(["up", "left", "down"], 3, [ends(-153, -150, "x", "x", tol=1, heading=180)], "The left, up and down keys steer too", "The keys up, left and down in a row should end at -153, -150 facing down."),
                         with_keys(["left"], 40, [ends(-177, -150, "x", "x", tol=6, heading=270)], "The walls stop the turtle", "The turtle must not leave the screen. Add IF OR ABS XCOR > 180 ABS YCOR > 180 [BK 8].")],
              "solution": RUN1}, outline="off"),
        task({"type": "code", "project": True, "title": "Project part 2: the flag and the mines",
              "html": "<p>Add the goal and the danger. The mines list is made for you. Fill in two parts:</p>"
                      "<ol><li><strong>Before the loop:</strong> draw the flag, a green circle at <code>130 130</code> (<code>ARC 360 12</code>), and a red circle at each mine with <code>FOREACH :mines [PU SETPOS ? PD ARC 360 10]</code>.</li>"
                      "<li><strong>In the loop:</strong> if the turtle is closer than 14 to a mine, print <code>Boom! Try again.</code> and <code>STOP</code>. If it is closer than 12 to the flag, print <code>You win!</code> and <code>STOP</code>.</li></ol>"
                      "<p>The steering is made for you. Submit plays two games with pressed keys: one reaches the flag, and one hits a mine.</p>",
              "starter": MINES + ["; draw the flag (green) and the mines (red)", "PU SETXY -150 -150 SETPC black SETH 0 PD", "FOREVER [", "  IF KEYP [", "    MAKE \"k READCHAR"] + KEYIF + ["  ]", "  FD 3", EDGE, "  ; Boom! if near a mine", "  ; You win! if near the flag", "  WAIT 2", "]"],
              "trace": MINES + ["PU SETXY 130 130 SETPC green PD", "ARC 360 12", "SETPC red", "FOREACH :mines [PU SETPOS ? PD ARC 360 10]"],
              "hint": "Draw first: PU SETXY 130 130 SETPC green PD, ARC 360 12, SETPC red, then FOREACH :mines [PU SETPOS ? PD ARC 360 10]. In the loop: FOREACH :mines [IF DISTANCE ? < 14 [PRINT [Boom! Try again.] STOP]] and IF DISTANCE [130 130] < 12 [PRINT [You win!] STOP].",
              "checks": [VALID, loop("FOREACH", "Uses FOREACH for the mines", "Use FOREACH :mines [ ... ] to go through the mines."), has(r"\bDISTANCE\b", "Uses DISTANCE", "Use DISTANCE to find how far the turtle is from a mine and from the flag.", 2), cols("green", "Draws a green flag", "Draw the flag as a green circle."), cols("red", "Draws red mines", "Draw the mines as red circles."),
                         with_keys(WIN_KEYS, 300, [out_has("You win!", "x", "x")], "Reaching the flag prints You win!", "Steer right along the bottom and then up to the flag: the game should print You win!."),
                         with_keys(BOOM_KEYS, 300, [out_has("Boom", "x", "x")], "A mine prints Boom!", "Steer into the mine at -50 -50: the game should print Boom! Try again.")],
              "solution": MINERUN}, outline="on"),
        {"type": "learn", "title": "Well done, programmer!",
         "image": img("logo2-mine-finished.svg", "The finished Turtle Mine Run: a green flag at the top right, three red mines, and the turtle's path in black from the bottom left along the bottom edge and up the right side to the flag."),
         "html": "<p>You made a game with a game loop, key presses, a list of positions and <code>DISTANCE</code> tests. That is how real games decide whether you won or lost.</p>"
                 "<p>Want more? Add a fourth mine to the list, move the flag (change <strong>both</strong> places it appears), or add a counter that shows how many steps you took.</p>"
                 "<p>Print your certificate on the next screen. Then try Python Course, which uses the same ideas.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6, L7, PA, PB, PC]}
for lesson in data["lessons"]:
    for s in lesson["steps"]:
        s.pop("html_after", None)
        if len(s.get("remember", [])) > 4:  # a Remember box holds 1 to 4 points: join the last two
            s["remember"][3:] = [" ".join(s["remember"][3:])]
(ROOT / "section-8.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-8.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
