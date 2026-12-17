# Source of content/logo-course-2/section-5.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/section-5.json (Logo Course 2, Section 5: Lists and Data).
Reading level about 11 to 12 years. No Cambridge pseudocode panel in this section (it is approved only for Sections 1, 3, 4 and 8);
one Grown-up corner mentions that Cambridge pseudocode calls a list an array, written Colours[1], counted from 1.
Engine facts used here (probed, see the PR 5 handover):
  - MAKE "c [red orange yellow]: PRINT :c shows red orange yellow, SHOW :c shows [red orange yellow]. No commas inside a list;
    MAKE "c red orange yellow (no brackets) is a mistake;
  - FIRST, LAST, ITEM n :list (counted from 1), COUNT, FPUT, LPUT; ITEM 4 of a 3-item list is a friendly mistake;
  - FPUT and LPUT give back a NEW list, so the answer must be kept with MAKE "list LPUT ... :list. Used alone they give the
    "gives an answer, but there is no command to use it" mistake;
  - LPUT :n * 10 :list fails (the * needs a number on both sides), so work the number out first with MAKE;
  - FOREACH :list [ ... ]: ? is the item, # is the item number; MAKE inside FOREACH changes a variable outside it;
  - LABEL writes text at the turtle in the pen colour (14 px, no size command)."""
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


def loop(kind, label, fail):
    return {"type": "uses_loop", "kind": kind, "label": label, "fail": fail}


def lst(label="Uses a list", fail="Make a list with square brackets, like MAKE \"colours [red green blue]."):
    return {"type": "list_used", "label": label, "fail": fail}


def cols(n, label, fail):
    return {"type": "colours", "min": n, "label": label, "fail": fail}


def task(step, outline="off"):
    """A code task with a dotted target: the outline starts hidden (Show outline brings it back), or showing on project parts."""
    step["outline"] = outline
    return step


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


PREDICT = "Predict what happens. Choose your answer, then run the code to check."

SWATCH = ["TO SWATCH", "  REPEAT 4 [FD 30 RT 90]", "  PU RT 45 FD 15 LT 45 PD", "  FILL", "  PU RT 45 BK 15 LT 45 PD", "END"]
BAR = ["TO BAR :h", "  SETPENSIZE 20", "  FD :h", "  BK :h", "  SETPENSIZE 1", "END"]
CAPTION = ["TO CAPTION :word", "  PU BK 26 LT 90 FD 14 RT 90", "  LABEL :word", "  LT 90 BK 14 RT 90 FD 26 PD", "END"]
NEXT50 = "PU RT 90 FD 50 LT 90 PD"

# ---------------------------------------------------------------- Lesson 1: What is a list?
L1 = {
    "id": "what-is-a-list",
    "title": "What Is a List?",
    "summary": "Keep many values under one name, write a list with square brackets, and see why a list is better than lots of variables.",
    "steps": [
        {"type": "learn", "title": "A list holds many values",
         "html": "<p>A variable holds <strong>one</strong> value, such as <code>:size</code> is 50. But what if you want to keep three colours, or a week of temperatures? You would need a lot of variables.</p>"
                 "<p>A <strong>list</strong> keeps many values together under one name. Think of a row of boxes. Each box holds one value.</p><!--term-->"
                 "<p>Each value in a list is called an <strong>item</strong>. The list in the picture has three items: red, orange and yellow.</p><!--term-->",
         "image": img("logo2-list-boxes.svg", "A variable and a list. The variable :size is one box holding 50. The list :colours is a row of three boxes holding red, orange and yellow, with item numbers 1, 2 and 3 under them. MAKE \"colours [red orange yellow] gives one name and three items."),
         "code": ["MAKE \"colours [red orange yellow]", "PRINT :colours", "SHOW :colours"],
         "after": "<ul><li>Try it. <code>PRINT</code> shows the items with spaces: <code>red orange yellow</code>.</li><li><code>SHOW</code> shows the list with its square brackets: <code>[red orange yellow]</code>. The brackets tell you it is a list.</li></ul>",
         "terms": [{"word": "List", "say": "Many values kept together under one name.", "eg": "MAKE \"colours [red orange yellow]", "mark": "[red orange yellow]"},
                   {"word": "Item", "say": "One value inside a list.", "eg": "[red orange yellow]", "mark": "orange"}],
         "cheat": [{"code": "MAKE \"colours [red orange yellow]", "say": "Make a list with three items."}, {"code": "SHOW :colours", "say": "Show a list, with its square brackets."}]},
        {"type": "learn", "title": "How to write a list",
         "html": "<p>There are three rules for writing a list:</p>"
                 "<ul><li>Put the items inside <strong>square brackets</strong> <code>[ ]</code>.</li><li>Put a <strong>space</strong> between items.</li><li>Do <strong>not</strong> use commas. A comma sticks to the word before it, so <code>red,</code> is not the same as <code>red</code>.</li></ul>"
                 "<p>A list can hold words or numbers. A list with nothing inside, <code>[]</code>, is an <strong>empty list</strong>. You will use one soon to start a list that you build up.</p><!--term-->",
         "image": img("logo2-list-writing.svg", "Right and wrong ways to write a list. Correct: [red orange yellow] with spaces between items, [40 90 65] with numbers, and [] as an empty list. Wrong: red orange yellow with no square brackets, and [red, orange, yellow] with commas that stick on."),
         "code": ["MAKE \"scores [40 90 65]", "MAKE \"nothing []", "PRINT :scores", "SHOW :nothing"],
         "after": "<ul><li>Try it. The empty list shows as <code>[]</code>.</li><li>Now add commas to <code>:scores</code>, like <code>[40, 90, 65]</code>. Run it and see what happens.</li></ul>",
         "terms": [{"word": "Empty list", "say": "A list with no items. It is written [].", "eg": "MAKE \"nothing []", "mark": "[]"}],
         "cheat": [{"code": "[40 90 65]", "say": "Square brackets, spaces, no commas."}, {"code": "MAKE \"nothing []", "say": "Start with an empty list."}],
         "html_after": ""},
        {"type": "learn", "title": "Why use a list?",
         "html": "<p>You could keep five scores in five variables, <code>:s1</code> to <code>:s5</code>. But then you need five names, and you cannot easily go through them one by one.</p>"
                 "<p>With a list there is one name, <code>:scores</code>. You can add items, count them and go through them all with a loop. You will learn how in the next lessons.</p>"
                 + grownup("<p>In the Cambridge IGCSE exam, a list is called an <strong>array</strong>. In pseudocode you write <code>Colours[1]</code> for the first item. Arrays count from 1 in the exam, just like Logo lists.</p>"),
         "image": img("logo2-list-vs-variables.svg", "Five variables s1 to s5, each holding one score, next to one list called :scores holding 40 90 65 30 80. The list has one name for all the values, so there is only one name to remember."),
         "code": ["MAKE \"scores [40 90 65 30 80]", "PRINT :scores"],
         "remember": ["A <strong>list</strong> keeps many values under one name.", "Each value in a list is an <strong>item</strong>.", "Write a list with <strong>square brackets</strong> and <strong>spaces</strong>. Do not use commas.", "An <strong>empty list</strong> is written <code>[]</code>."],
         "cheat": [{"code": "MAKE \"scores [40 90 65 30 80]", "say": "One name for five scores."}]},
        {"type": "quiz", "ask": "Which of these is a list written the right way?", "options": ["[red green blue]", "red green blue", "[red, green, blue]", "(red green blue)"], "answer": 0,
         "explain": "A list needs square brackets, spaces between the items and no commas. Without brackets it is not a list, and the commas stick to the words."},
        {"type": "quiz", "ask": "What goes between the items of a list?", "options": ["A space", "A comma", "A full stop", "Nothing"], "answer": 0,
         "explain": "Items are separated by spaces. A comma would stick to the item before it."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"pets [cat dog fish]", "SHOW :pets"],
         "options": ["[cat dog fish]", "cat dog fish", "pets", "[pets]"], "answer": 0,
         "explain": "SHOW prints a list with its square brackets. PRINT would show cat dog fish without them."},
        {"type": "quiz", "ask": "A list can only hold numbers.", "options": ["True", "False"], "answer": 1,
         "explain": "False. A list can hold words, numbers, or a mix of both."},
        {"type": "quiz", "ask": "How many items are in [4 8 15 16 23]?", "options": ["5", "4", "23", "1"], "answer": 0,
         "explain": "Count the values between the brackets: 4, 8, 15, 16 and 23. That is 5 items."},
        {"type": "fill", "ask": "Finish the program so it makes a list of three pets and prints it.",
         "code": ["MAKE \"pets [cat dog [[fish]]]", "PRINT [[:pets]]"], "extra": ["pets", ":cat"],
         "explain": "The last item goes before the closing bracket. To print a list you use its name with a colon, :pets."},
        {"type": "code", "title": "Spot the bug: the missing brackets",
         "html": "<p>This program should make a list of three colours and print it.</p>"
                 "<p>Press ▶ Run. Read the yellow Fix this box, then fix the bug.</p>",
         "starter": ["MAKE \"colours red orange yellow", "PRINT :colours"],
         "hint": "A list needs square brackets round its items: [red orange yellow].",
         "checks": [VALID, out(["red orange yellow"], "Prints red orange yellow", "The Output panel should show red orange yellow."), lst()],
         "solution": ["MAKE \"colours [red orange yellow]", "PRINT :colours"]},
        task({"type": "code", "title": "Your turn: a list of pets",
              "html": "<p>Make a list called <code>pets</code> with <strong>four</strong> animals in it. Then print it.</p>",
              "starter": ["; Make a list called pets with 4 animals", "; Print the list"],
              "hint": "MAKE \"pets [cat dog fish bird], then PRINT :pets.",
              "checks": [VALID, has(r"MAKE\s+\"pets\s+\[\s*\S+\s+\S+\s+\S+\s+\S+[^\]]*\]", "Makes a list called pets with 4 items", "Write MAKE \"pets [ ... ] with four words inside the square brackets, with spaces between them."),
                         has(r"\bPRINT\s+:pets", "Prints the list", "Print the list with PRINT :pets."), lst()],
              "solution": ["MAKE \"pets [cat dog fish bird]", "PRINT :pets"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: FIRST, LAST, ITEM, COUNT
L2 = {
    "id": "first-last-item-count",
    "title": "FIRST, LAST, ITEM and COUNT",
    "summary": "Pick items out of a list by position, count them, and use a list to choose colours for a drawing.",
    "steps": [
        {"type": "learn", "title": "FIRST and LAST",
         "html": "<p>Once you have a list, you can pick items out of it. <code>FIRST</code> gives the first item. <code>LAST</code> gives the last item.</p>"
                 "<p>They give an <strong>answer</strong>, just like <code>XCOR</code> does. So you use them inside another command, such as <code>PRINT</code> or <code>SETPC</code>.</p><!--term-->",
         "image": img("logo2-first-last.svg", "The list :colours holds red, orange, yellow and green. FIRST :colours points to the first item and gives red. LAST :colours points to the last item and gives green."),
         "code": ["MAKE \"colours [red orange yellow green]", "PRINT FIRST :colours", "PRINT LAST :colours", "SETPC FIRST :colours", "FD 80", "SETPC LAST :colours", "RT 90 FD 80"],
         "after": "<ul><li>Try it. The Output panel shows <code>red</code> and then <code>green</code>.</li><li>The turtle draws one line in red and one line in green. The colours came from the list.</li></ul>",
         "terms": [{"word": "FIRST", "say": "Gives the first item of a list. LAST gives the last item.", "eg": "FIRST :colours", "mark": "FIRST"}],
         "cheat": [{"code": "FIRST :colours", "say": "The first item of a list."}, {"code": "LAST :colours", "say": "The last item of a list."}]},
        {"type": "learn", "title": "ITEM: pick by number",
         "html": "<p>To pick any item, use <code>ITEM</code> with a number and a list. <code>ITEM 3 :colours</code> gives the third item.</p>"
                 "<p>Items are numbered from <strong>1</strong>, not from 0. The number of an item is called its <strong>index</strong>.</p><!--term-->"
                 "<p>If you ask for an item that is not there, such as item 4 of a list with only 3 items, Logo tells you in the Fix this box.</p>",
         "image": img("logo2-item-index.svg", "The list :colours holds red, orange, yellow and green with item numbers 1, 2, 3 and 4. ITEM 3 :colours gives yellow. A note says items are numbered from 1, not from 0."),
         "code": ["MAKE \"colours [red green blue]", "SETPC ITEM 1 :colours", "FD 80 RT 120", "SETPC ITEM 2 :colours", "FD 80 RT 120", "SETPC ITEM 3 :colours", "FD 80 RT 120"],
         "after": "<ul><li>Try it. A triangle appears, and each side has its own colour from the list.</li><li>Change the last <code>ITEM 3</code> to <code>ITEM 4</code> and run it. Read the Fix this box, then change it back.</li></ul>",
         "terms": [{"word": "ITEM", "say": "Gives the item at a number you choose. Numbers start at 1.", "eg": "ITEM 3 :colours", "mark": "ITEM 3"},
                   {"word": "Index", "say": "The number of an item in a list. The first item has index 1.", "eg": "ITEM 3 :colours", "mark": "3"}],
         "cheat": [{"code": "ITEM 3 :colours", "say": "The third item of the list."}]},
        {"type": "learn", "title": "COUNT: how many items?",
         "html": "<p><code>COUNT</code> gives the number of items in a list. <code>COUNT :scores</code> gives 5 if the list has five items.</p><!--term-->"
                 "<p>Together with <code>RANDOM</code>, it can pick a <strong>random item</strong> from any list. <code>RANDOM COUNT :colours</code> gives 0 up to one less than the count, so add 1 to get a number from 1 to the count.</p>"
                 "<p>The great thing is that the code still works when you add more colours to the list.</p>",
         "image": img("logo2-count.svg", "The list 5 8 3 9 6 has five items. COUNT :scores gives 5. Below it: MAKE \"pick 1 + RANDOM COUNT :colours, then SETPC ITEM :pick :colours. RANDOM COUNT gives 0 to COUNT minus 1, so add 1 to get 1 to COUNT."),
         "code": ["MAKE \"colours [red orange yellow green blue]", "PRINT COUNT :colours", "MAKE \"pick 1 + RANDOM COUNT :colours", "SETPC ITEM :pick :colours", "REPEAT 4 [FD 80 RT 90]"],
         "after": "<ul><li>Try it a few times. The square gets a different colour each time. The Output panel always shows <code>5</code>.</li><li>Add <code>magenta</code> to the list and run it again. Now <code>COUNT</code> gives 6, and nothing else needs to change.</li></ul>",
         "terms": [{"word": "COUNT", "say": "Gives how many items are in a list.", "eg": "COUNT :colours", "mark": "COUNT"}],
         "cheat": [{"code": "COUNT :colours", "say": "How many items are in the list."}, {"code": "1 + RANDOM COUNT :colours", "say": "A random item number, from 1 to COUNT."}],
         "remember": ["<code>FIRST</code> and <code>LAST</code> give the first and last item.", "<code>ITEM 3 :list</code> gives the third item. Items are numbered from <strong>1</strong>.", "<code>COUNT :list</code> gives how many items there are.", "<code>1 + RANDOM COUNT :list</code> is a random item number."]},
        {"type": "quiz", "ask": "MAKE \"colours [red orange yellow]. What does FIRST :colours give?", "options": ["red", "orange", "yellow", "1"], "answer": 0,
         "explain": "FIRST gives the first item of the list, which is red."},
        {"type": "quiz", "ask": "What does ITEM 3 [a b c d] give?", "options": ["c", "b", "d", "3"], "answer": 0,
         "explain": "Count from 1: a is item 1, b is item 2, and c is item 3."},
        {"type": "quiz", "ask": "What does COUNT [4 8 15 16 23] give?", "options": ["5", "23", "4", "[5]"], "answer": 0,
         "explain": "COUNT gives how many items there are, not what is in them. There are 5 items."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"n [5 8 3]", "PRINT FIRST :n + LAST :n"],
         "options": ["8", "53", "16", "5 3"], "answer": 0,
         "explain": "FIRST :n is 5 and LAST :n is 3. Logo adds them: 5 + 3 = 8."},
        {"type": "quiz", "ask": "The first item of a list is item 0.", "options": ["True", "False"], "answer": 1,
         "explain": "False. In Logo, and in Cambridge pseudocode, the first item is item 1."},
        {"type": "quiz", "ask": "Why is ITEM 6 [a b c] a mistake?", "options": ["The list only has 3 items", "ITEM needs a word", "Lists cannot hold letters", "6 is an even number"], "answer": 0,
         "explain": "The list has items 1, 2 and 3 only. There is no item 6, so Logo shows a Fix this box."},
        {"type": "fill", "ask": "Finish the code. It picks the second colour and prints how many colours there are.",
         "code": ["MAKE \"colours [red blue green]", "SETPC [[ITEM]] 2 :colours", "PRINT [[COUNT]] :colours"], "extra": ["FIRST", "LAST"],
         "explain": "ITEM 2 :colours picks the second item, which is blue. COUNT :colours gives how many items there are, which is 3."},
        {"type": "code", "title": "Spot the bug: an item that is not there",
         "html": "<p>This triangle should have three sides in three colours from the list. Press ▶ Run, read the Fix this box, then fix the bug.</p>",
         "starter": ["MAKE \"colours [red green blue]", "SETPC ITEM 1 :colours", "FD 70 RT 120", "SETPC ITEM 2 :colours", "FD 70 RT 120", "SETPC ITEM 4 :colours", "FD 70 RT 120"],
         "trace": ["REPEAT 3 [FD 70 RT 120]"],
         "hint": "The list has 3 items, so the last side should use ITEM 3.",
         "checks": [VALID, shape("Draws a triangle with sides of 70", "Your drawing is not a triangle with sides of 70 yet."), cols(3, "Uses three different colours", "Use ITEM 1, ITEM 2 and ITEM 3 to give the three sides three colours."), lst()],
         "solution": ["MAKE \"colours [red green blue]", "SETPC ITEM 1 :colours", "FD 70 RT 120", "SETPC ITEM 2 :colours", "FD 70 RT 120", "SETPC ITEM 3 :colours", "FD 70 RT 120"]},
        task({"type": "code", "title": "Your turn: a four-colour square",
              "html": "<p>Draw a square with sides of <strong>60</strong>. Use <code>ITEM</code> to give each side its own colour from the list. The list is made for you.</p>",
              "starter": ["MAKE \"colours [red orange green blue]", "; Before each side use SETPC ITEM 1, 2, 3 and 4 :colours"],
              "trace": ["REPEAT 4 [FD 60 RT 90]"],
              "hint": "SETPC ITEM 1 :colours, then FD 60 RT 90. Do the same with ITEM 2, ITEM 3 and ITEM 4.",
              "checks": [VALID, shape("Draws a square with sides of 60", "Your drawing is not a square with sides of 60 yet."), cols(4, "Uses four different colours", "Give each side its own colour with SETPC ITEM 1 :colours, SETPC ITEM 2 :colours, and so on."),
                         has(r"\bITEM\b", "Uses ITEM four times", "Use ITEM once for each side: ITEM 1, ITEM 2, ITEM 3 and ITEM 4.", 4), lst()],
              "solution": ["MAKE \"colours [red orange green blue]", "SETPC ITEM 1 :colours", "FD 60 RT 90", "SETPC ITEM 2 :colours", "FD 60 RT 90", "SETPC ITEM 3 :colours", "FD 60 RT 90", "SETPC ITEM 4 :colours", "FD 60 RT 90"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: FOREACH
L3 = {
    "id": "foreach",
    "title": "FOREACH: Do Something for Every Item",
    "summary": "Go through a list one item at a time, use ? for the item and # for its number, and draw a colour palette.",
    "steps": [
        {"type": "learn", "title": "FOREACH: one pass for each item",
         "html": "<p>Picking items one by one with <code>ITEM 1</code>, <code>ITEM 2</code> and <code>ITEM 3</code> gets long. A loop does it for you.</p>"
                 "<p><code>FOREACH</code> goes through a list from the first item to the last. It has two lists: the list of items, and the commands to run for each item. Inside the commands, the <strong>question mark</strong> <code>?</code> means <em>the item this time</em>.</p><!--term-->"
                 "<p>A list with 3 items makes 3 passes. The table in the picture shows the three passes.</p>",
         "image": img("logo2-foreach-flow.svg", "FOREACH [red orange yellow] [ ... ] goes round three times. On pass 1 the question mark is red and the hash is 1. On pass 2 it is orange and 2. On pass 3 it is yellow and 3. The commands in the second square brackets run once for each item."),
         "code": ["FOREACH [red orange yellow] [SETPC ? FD 60 RT 120]"],
         "after": "<ul><li>Try it. The triangle has three colours. <code>SETPC ?</code> used a different colour on each pass.</li><li>Add <code>green</code> to the list. Now there are four passes, and four sides.</li></ul>",
         "terms": [{"word": "FOREACH", "say": "Runs its commands once for every item in a list.", "eg": "FOREACH :colours [SETPC ?]", "mark": "FOREACH"}],
         "cheat": [{"code": "FOREACH :colours [ ... ]", "say": "Run the commands once for each item."}, {"code": "SETPC ?", "say": "Use the item as the pen colour."}]},
        {"type": "learn", "title": "Draw a colour palette",
         "html": "<p>A painter keeps a palette of colours. Let us draw one. The program has a procedure called <code>SWATCH</code> that draws one filled square. <code>FOREACH</code> calls it once for each colour in the list.</p>"
                 "<p>After each swatch, the turtle moves 40 to the right, ready for the next. Look at the picture: one list of six colours makes six swatches.</p>",
         "image": img("logo2-palette.svg", "A colour palette drawn with FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]. Six filled squares in a row: red, orange, yellow, green, blue and magenta. Add a colour to the list and you get one more swatch."),
         "code": SWATCH + ["MAKE \"colours [red orange yellow green blue magenta]", "PU SETXY -120 0 PD", "FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]"],
         "after": "<ul><li>Try it. Six filled squares appear in a row.</li><li>Add <code>purple</code> to the list. You get seven swatches, and you did not write a single new command.</li></ul>",
         "cheat": [{"code": "FOREACH :colours [SETPC ? SWATCH ...]", "say": "One swatch for each colour in the list."}]},
        {"type": "learn", "title": "# is the item number",
         "html": "<p>Inside <code>FOREACH</code>, there is a second helper. The hash sign <code>#</code> is the <strong>number of the item</strong>: 1 on the first pass, 2 on the second, and so on.</p><!--term-->"
                 "<p>You can use it in a sum. <code>FD # * 15</code> moves 15 on pass 1, 30 on pass 2, 45 on pass 3... Each line is longer than the one before, so you get a spiral.</p>",
         "code": ["FOREACH [red orange yellow green blue magenta] [SETPC ? FD # * 15 RT 60]"],
         "after": "<ul><li>Try it. The turtle draws a spiral of six lines. The lines get longer each time.</li><li>Use both helpers: <code>?</code> is the item, <code>#</code> is its number.</li></ul>",
         "terms": [{"word": "? and #", "say": "Inside FOREACH, ? is the item and # is the number of the item.", "eg": "FOREACH :colours [SETPC ? FD # * 15]", "mark": "#"}],
         "cheat": [{"code": "FD # * 15", "say": "Move further on every pass."}, {"code": "PRINT ?", "say": "Print each item."}],
         "remember": ["<code>FOREACH :list [ ... ]</code> runs its commands once for every item.", "<code>?</code> is the item on this pass.", "<code>#</code> is the number of the item: 1, 2, 3 ...", "An empty list gives <strong>zero</strong> passes."]},
        {"type": "quiz", "ask": "How many times does FOREACH [a b c d] [ ... ] run its commands?", "options": ["4", "1", "3", "It depends on the commands"], "answer": 0,
         "explain": "FOREACH runs once for each item. The list has 4 items, so there are 4 passes."},
        {"type": "quiz", "ask": "In FOREACH [red blue] [SETPC ?], what is ? on the second pass?", "options": ["blue", "red", "2", "COUNT"], "answer": 0,
         "explain": "? is the item for this pass. On the second pass that is the second item, blue."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["FOREACH [10 20 30] [PRINT ? * 2]"],
         "options": ["20, 40, 60", "10, 20, 30", "60", "2, 4, 6"], "answer": 0,
         "explain": "On each pass, ? is the item. 10 * 2 = 20, 20 * 2 = 40, 30 * 2 = 60."},
        {"type": "quiz", "ask": "In FOREACH, the # sign is the number of the item.", "options": ["True", "False"], "answer": 0,
         "explain": "True. # is 1 on the first pass, 2 on the second, and so on."},
        {"type": "quiz", "ask": "What does FOREACH [] [PRINT [Hi]] do?", "options": ["Nothing, because there are no items", "Prints Hi once", "Gives a mistake", "Prints Hi forever"], "answer": 0,
         "explain": "An empty list has no items, so FOREACH makes zero passes and the commands never run."},
        {"type": "fill", "ask": "Finish the code so each side of the square gets the next colour in the list.",
         "code": ["MAKE \"colours [red green blue]", "FOREACH :colours [SETPC [[?]] REPEAT 4 [FD 40 RT 90] RT 120]"], "extra": ["#", "ITEM"],
         "explain": "? is the item on each pass. SETPC ? uses it as the pen colour. The three squares are turned 120 degrees apart, each in a new colour."},
        {"type": "code", "title": "Spot the bug: one colour only",
         "html": "<p>This palette should show four <strong>different</strong> colours, one for each item in the list. But every swatch is the same colour.</p>"
                 "<p>Press ▶ Run, look at the drawing, then fix the bug.</p>",
         "starter": SWATCH + ["MAKE \"colours [red orange green blue]", "PU SETXY -100 0 PD", "FOREACH :colours [SETPC red SWATCH PU RT 90 FD 40 LT 90 PD]"],
         "hint": "SETPC red uses red every time. Use SETPC ? so that each pass uses the item.",
         "checks": [VALID, cols(4, "Uses four different colours", "Each swatch should use its own colour. Use SETPC ? instead of a fixed colour."), has(r"SETPC\s+\?", "Uses SETPC ?", "Write SETPC ? so the pen takes the colour of the item."), loop("FOREACH", "Uses FOREACH", "Keep the FOREACH loop.")],
         "solution": SWATCH + ["MAKE \"colours [red orange green blue]", "PU SETXY -100 0 PD", "FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]"]},
        task({"type": "code", "title": "Your turn: your own palette",
              "html": "<p>Make a palette of at least <strong>5</strong> colours of your own choice. <code>SWATCH</code> is made for you.</p>"
                      "<ol><li>Make a list of colours.</li><li>Move to the start with <code>PU SETXY -120 0 PD</code>.</li><li>Use <code>FOREACH</code> to draw one swatch for each colour.</li></ol>",
              "starter": SWATCH + ["; Make a list of at least 5 colours", "PU SETXY -120 0 PD", "; FOREACH: SETPC ?, SWATCH, then move 40 to the right"],
              "hint": "MAKE \"colours [red orange yellow green blue], then FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD].",
              "checks": [VALID, loop("FOREACH", "Uses FOREACH", "Use FOREACH :colours [ ... ] to go through the list."), lst(), cols(5, "Uses at least 5 colours", "Put at least five colours in your list."),
                         {"type": "fills", "min": 5, "label": "Fills at least 5 swatches", "fail": "Call SWATCH once for each colour. Five colours should make five swatches."}],
              "solution": SWATCH + ["MAKE \"colours [red orange yellow green blue]", "PU SETXY -120 0 PD", "FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: FPUT and LPUT
L4 = {
    "id": "build-a-list",
    "title": "Build a List: FPUT and LPUT",
    "summary": "Add items to the front or the end of a list, keep the new list with MAKE, and build a list in a loop.",
    "steps": [
        {"type": "learn", "title": "LPUT: add to the end",
         "html": "<p>A list does not have to stay the same. <code>LPUT</code> adds an item to the <strong>end</strong> (the last place) of a list.</p>"
                 "<p>Be careful: <code>LPUT</code> does not change your list. It gives back a <strong>new</strong> list. To keep it, put it back in the variable with <code>MAKE</code>.</p><!--term-->",
         "image": img("logo2-lput.svg", "LPUT adds to the end. The list 40 90 plus the item 65 makes a new list 40 90 65. The code is MAKE \"scores LPUT 65 :scores. A note says LPUT makes a new list and MAKE keeps it."),
         "code": ["MAKE \"scores [40 90]", "MAKE \"scores LPUT 65 :scores", "PRINT :scores"],
         "after": "<ul><li>Try it. The Output panel shows <code>40 90 65</code>.</li><li>Take away the <code>MAKE \"scores</code> part and run it. Logo says it has an answer but no command to use it. Put it back.</li></ul>",
         "terms": [{"word": "LPUT", "say": "Gives a new list with an item added at the end.", "eg": "MAKE \"scores LPUT 65 :scores", "mark": "LPUT"}],
         "cheat": [{"code": "MAKE \"scores LPUT 65 :scores", "say": "Add 65 to the end of the list."}]},
        {"type": "learn", "title": "FPUT: add to the front",
         "html": "<p><code>FPUT</code> works the same way, but it adds the item at the <strong>front</strong> (the first place). The other items move along one place.</p>"
                 "<p>An easy way to remember: <strong>F</strong>PUT is <strong>F</strong>ront, <strong>L</strong>PUT is <strong>L</strong>ast.</p><!--term-->",
         "image": img("logo2-fput.svg", "FPUT adds to the front. The item 40 plus the list 90 65 makes a new list 40 90 65. The code is MAKE \"scores FPUT 40 :scores. A note says FPUT is front and LPUT is last."),
         "code": ["MAKE \"scores [90 65]", "MAKE \"scores FPUT 40 :scores", "PRINT :scores"],
         "after": "<ul><li>Try it. The Output panel shows <code>40 90 65</code>.</li></ul>",
         "terms": [{"word": "FPUT", "say": "Gives a new list with an item added at the front.", "eg": "MAKE \"scores FPUT 40 :scores", "mark": "FPUT"}],
         "cheat": [{"code": "MAKE \"scores FPUT 40 :scores", "say": "Add 40 to the front of the list."}]},
        {"type": "learn", "title": "Build a list in a loop",
         "html": "<p>The most useful trick is to start with an empty list and add to it inside a loop. Each pass adds one item, so the list grows.</p>"
                 "<p>In the program below, each pass works out a size and adds it to the end of <code>:sizes</code>. Then <code>FOREACH</code> uses the finished list to draw five squares.</p>"
                 "<p>Work the number out first with <code>MAKE</code>. Writing <code>LPUT :n * 10 :list</code> in one go gives a mistake, because the <code>*</code> sign gets mixed up with the list.</p>",
         "image": img("logo2-build-loop.svg", "Building a list in a loop. MAKE \"sizes [] starts empty. Each pass of REPEAT adds REPCOUNT * 20 to the end. After pass 1 the list is 20. After pass 2 it is 20 40. After pass 3 it is 20 40 60. Each pass adds one item to the end."),
         "code": ["MAKE \"sizes []", "REPEAT 5 [MAKE \"n REPCOUNT * 20 MAKE \"sizes LPUT :n :sizes]", "PRINT :sizes", "FOREACH :sizes [REPEAT 4 [FD ? RT 90]]"],
         "after": "<ul><li>Try it. The Output panel shows <code>20 40 60 80 100</code>, and five squares of growing size appear.</li><li>Change <code>REPEAT 5</code> to <code>REPEAT 3</code>. The list is shorter, so there are fewer squares.</li></ul>",
         "remember": ["<code>LPUT</code> adds to the <strong>end</strong>. <code>FPUT</code> adds to the <strong>front</strong>.", "They give a <strong>new</strong> list. Keep it with <code>MAKE \"list LPUT ... :list</code>.", "Start with an empty list <code>[]</code> and add to it in a loop.", "Work out a number with <code>MAKE</code> before you use <code>LPUT</code>."],
         "cheat": [{"code": "MAKE \"sizes []", "say": "Start an empty list."}, {"code": "MAKE \"sizes LPUT :n :sizes", "say": "Add :n to the end, inside a loop."}]},
        {"type": "quiz", "ask": "What does LPUT 9 [1 2 3] give?", "options": ["[1 2 3 9]", "[9 1 2 3]", "[1 2 3]", "[9]"], "answer": 0,
         "explain": "LPUT adds to the end (the last place), so 9 comes after 3."},
        {"type": "quiz", "ask": "What does FPUT 0 [1 2 3] give?", "options": ["[0 1 2 3]", "[1 2 3 0]", "[0]", "[1 2 3]"], "answer": 0,
         "explain": "FPUT adds to the front (the first place), so 0 comes before 1."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"a [red]", "MAKE \"a FPUT \"blue :a", "MAKE \"a LPUT \"green :a", "PRINT :a"],
         "options": ["blue red green", "red blue green", "green red blue", "blue green red"], "answer": 0,
         "explain": "The list starts as red. FPUT puts blue at the front: blue red. LPUT puts green at the end: blue red green."},
        {"type": "quiz", "ask": "LPUT changes the list by itself, with no MAKE.", "options": ["True", "False"], "answer": 1,
         "explain": "False. LPUT gives back a new list. You must keep it with MAKE, or the new list is lost."},
        {"type": "quiz", "ask": "MAKE \"l []. Then LPUT runs three times, each kept with MAKE. What does COUNT :l give?", "options": ["3", "0", "1", "It depends on the items"], "answer": 0,
         "explain": "The list starts with 0 items. Each LPUT adds one, so after three there are 3 items."},
        {"type": "fill", "ask": "Finish the code so the list ends up as 5 10 20 30.",
         "code": ["MAKE \"scores [10 20]", "MAKE \"scores [[LPUT]] 30 :scores", "MAKE \"scores [[FPUT]] 5 :scores", "PRINT :scores"], "extra": ["ITEM", "COUNT"],
         "explain": "LPUT adds 30 to the end: 10 20 30. FPUT adds 5 to the front: 5 10 20 30."},
        {"type": "code", "title": "Spot the bug: the answer is lost",
         "html": "<p>This program should add 30 to the end of the list and print <code>10 20 30</code>.</p>"
                 "<p>Press ▶ Run, read the Fix this box, then fix the bug.</p>",
         "starter": ["MAKE \"scores [10 20]", "LPUT 30 :scores", "PRINT :scores"],
         "hint": "LPUT gives a new list. Keep it with MAKE \"scores LPUT 30 :scores.",
         "checks": [VALID, out(["10 20 30"], "Prints 10 20 30", "The Output panel should show 10 20 30."), has(r"MAKE\s+\"scores\s+LPUT", "Keeps the new list with MAKE", "Put the answer back into :scores with MAKE \"scores LPUT 30 :scores.")],
         "solution": ["MAKE \"scores [10 20]", "MAKE \"scores LPUT 30 :scores", "PRINT :scores"]},
        task({"type": "code", "title": "Your turn: nested squares",
              "html": "<p>Build a list called <code>sizes</code> that holds <strong>20, 40, 60, 80, 100, 120</strong>, using <code>LPUT</code> in a loop. Then use <code>FOREACH</code> to draw a square for each size.</p>",
              "starter": ["MAKE \"sizes []", "; REPEAT 6: work out REPCOUNT * 20 and add it to the end of :sizes", "; FOREACH :sizes: draw a square with sides of ?"],
              "trace": ["FOREACH [20 40 60 80 100 120] [REPEAT 4 [FD ? RT 90]]"],
              "hint": "REPEAT 6 [MAKE \"n REPCOUNT * 20 MAKE \"sizes LPUT :n :sizes], then FOREACH :sizes [REPEAT 4 [FD ? RT 90]].",
              "checks": [VALID, shape("Draws six squares from 20 to 120", "You need six squares with sides of 20, 40, 60, 80, 100 and 120."), has(r"\bLPUT\b", "Uses LPUT", "Build the list with LPUT inside a loop."), loop("FOREACH", "Uses FOREACH", "Use FOREACH :sizes [ ... ] to draw the squares."), lst()],
              "solution": ["MAKE \"sizes []", "REPEAT 6 [MAKE \"n REPCOUNT * 20 MAKE \"sizes LPUT :n :sizes]", "FOREACH :sizes [REPEAT 4 [FD ? RT 90]]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: data to pictures
L5 = {
    "id": "data-to-pictures",
    "title": "Data to Pictures: A Bar Chart",
    "summary": "Turn a list of numbers into a bar chart with FOREACH, fit it on the screen with a scale factor, and label the bars from a second list.",
    "steps": [
        {"type": "learn", "title": "Numbers become bars",
         "html": "<p>A list of numbers is called <strong>data</strong>. A picture of data is often easier to read than the numbers. A <strong>bar chart</strong> draws one bar for each number: the bigger the number, the taller the bar.</p><!--term-->"
                 "<p>You already know how to do this. The procedure <code>BAR</code> draws one thick line of a given height. <code>FOREACH</code> calls <code>BAR ?</code> once for each number, and the turtle moves right between bars.</p><!--term-->",
         "image": img("logo2-data-to-bars.svg", "The list 40 90 65 30 80 above a bar chart with five bars. FOREACH :data [BAR ?] draws one bar for each number. The 90 bar is the tallest and the 30 bar is the shortest."),
         "code": BAR + ["PU SETXY -100 -100 PD", "SETPC blue", "FOREACH [40 90 65 30 80] [BAR ? " + NEXT50 + "]"],
         "after": "<ul><li>Try it. Five blue bars appear. The 90 bar is the tallest.</li><li>The <code>BAR</code> procedure uses a thick pen, goes up <code>:h</code> and comes back down, then makes the pen thin again.</li><li>Change one number in the list and run it again. The bar changes.</li></ul>",
         "terms": [{"word": "Data", "say": "Facts or numbers that you collect and keep, for example in a list.", "eg": "[40 90 65 30 80]"},
                   {"word": "Bar chart", "say": "A chart with one bar for each value. A bigger value gives a taller bar.", "eg": "FOREACH :data [BAR ?]", "mark": "BAR ?"}],
         "cheat": [{"code": "FOREACH :data [BAR ?]", "say": "One bar for each number in the list."}]},
        {"type": "learn", "title": "A scale factor",
         "html": "<p>What if your numbers are small, like 4, 9 and 6? The bars would be only a few steps tall. What if they are large, like 500? They would run off the screen.</p>"
                 "<p>The fix is a <strong>scale factor</strong>: a number you multiply every value by. <code>BAR ? * :scale</code> makes every bar longer or shorter by the same amount, so the bars keep the right shape.</p><!--term-->"
                 "<p>The list itself is not changed. Only the drawing is.</p>",
         "image": img("logo2-bar-scale.svg", "Two bar charts of the data 4 9 6. With BAR ? the bars are too small to read. With BAR ? * 10, a scale of 10, the bars are clear. The scale factor makes all bars bigger by the same amount."),
         "code": BAR + ["MAKE \"scale 10", "PU SETXY -100 -100 PD", "SETPC green", "FOREACH [4 9 6 3 8] [BAR ? * :scale " + NEXT50 + "]"],
         "after": "<ul><li>Try it. The bars are clear to read. The tallest is 90 steps high.</li><li>Change <code>10</code> to <code>5</code>. The same chart gets smaller. Change it to <code>15</code>. It gets taller.</li></ul>",
         "terms": [{"word": "Scale factor", "say": "A number you multiply every value by, so a chart fits the screen.", "eg": "BAR ? * :scale", "mark": ":scale"}],
         "cheat": [{"code": "MAKE \"scale 10", "say": "Choose a scale factor in one place."}, {"code": "BAR ? * :scale", "say": "Make each bar bigger or smaller."}]},
        {"type": "learn", "title": "Labels from a second list",
         "html": "<p>A chart is not much use without labels. Keep the labels in a <strong>second list</strong>, in the same order as the numbers. Then the item number <code>#</code> finds the matching label.</p>"
                 "<p>On pass 3, <code>?</code> is the third number and <code>ITEM # :days</code> is the third day, <em>Wed</em>. The procedure <code>CAPTION</code> writes a word just under the bar with <code>LABEL</code>.</p>",
         "image": img("logo2-bar-labels.svg", "A bar chart with the labels Mon, Tue, Wed, Thu and Fri under the bars. The labels come from the list :days. On each pass, ITEM # :days uses the pass number to pick the matching day."),
         "code": BAR + CAPTION + ["MAKE \"days [Mon Tue Wed Thu Fri]", "PU SETXY -100 -100 PD", "SETPC blue", "FOREACH [40 90 65 30 80] [BAR ? CAPTION ITEM # :days " + NEXT50 + "]"],
         "after": "<ul><li>Try it. Each bar has its day under it.</li><li>Two lists, one loop. <code>?</code> reads the first list and <code>ITEM # :days</code> reads the second.</li></ul>",
         "remember": ["A list of numbers is <strong>data</strong>. A <strong>bar chart</strong> draws one bar for each number.", "<code>FOREACH :data [BAR ?]</code> draws the whole chart.", "A <strong>scale factor</strong>, <code>BAR ? * :scale</code>, makes the chart fit.", "A second list gives the labels. <code>ITEM # :labels</code> picks the matching one."],
         "cheat": [{"code": "CAPTION ITEM # :days", "say": "Write the matching day under the bar."}]},
        {"type": "quiz", "ask": "In a bar chart, what does a taller bar mean?", "options": ["A bigger number", "A later day", "A longer list", "A mistake"], "answer": 0,
         "explain": "The height of a bar shows the size of its number."},
        {"type": "quiz", "ask": "Why do we use a scale factor?", "options": ["To make the bars fit the screen and be easy to read", "To make the list longer", "To count the items", "To change the numbers in the list"], "answer": 0,
         "explain": "Multiplying every value by the same number keeps the bars in proportion, but makes them big enough to read, or small enough to fit."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"scale 20", "FOREACH [2 4] [PRINT ? * :scale]"],
         "options": ["40, 80", "2, 4", "20, 20", "22, 24"], "answer": 0,
         "explain": "On pass 1, 2 * 20 = 40. On pass 2, 4 * 20 = 80. These are the heights the bars would have."},
        {"type": "quiz", "ask": "BAR ? * 10 changes the numbers stored in the list.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The sum is worked out for the drawing only. The list keeps its original numbers."},
        {"type": "fill", "ask": "Finish the loop. It prints the scaled height of each bar, and the day that goes with it.",
         "code": ["MAKE \"scale 10", "MAKE \"days [Mon Tue Wed]", "FOREACH [4 9 6] [PRINT ? [[*]] :scale PRINT ITEM [[#]] :days]"], "extra": ["+", "?"],
         "explain": "* multiplies by the scale factor, so the heights are 40, 90 and 60. # is the number of the pass, so ITEM # :days picks the matching label."},
        {"type": "code", "title": "Spot the bug: tiny bars",
         "html": "<p>These marks are small numbers, so the bars should be scaled up by <code>:scale</code>. But the bars are tiny.</p>"
                 "<p>Press ▶ Run, look at the chart, then fix the bug.</p>",
         "starter": BAR + ["MAKE \"scale 10", "PU SETXY -100 -100 PD", "SETPC blue", "FOREACH [3 5 2 4 6] [BAR ? " + NEXT50 + "]"],
         "hint": "BAR ? uses the number as the height. Use BAR ? * :scale instead.",
         "checks": [VALID, has(r"BAR\s+\?\s*\*\s*:scale", "Multiplies each bar by :scale", "Write BAR ? * :scale so every bar is scaled."), loop("FOREACH", "Uses FOREACH", "Keep the FOREACH loop."),
                    {"type": "lines", "min": 5, "label": "Draws five bars", "fail": "The chart should have five bars. Check that the scale is used."}],
         "solution": BAR + ["MAKE \"scale 10", "PU SETXY -100 -100 PD", "SETPC blue", "FOREACH [3 5 2 4 6] [BAR ? * :scale " + NEXT50 + "]"]},
        task({"type": "code", "title": "Your turn: a bar chart of your own",
              "html": "<p>Make a bar chart of <strong>five numbers of your own</strong>, such as marks, scores or goals. <code>BAR</code> is made for you.</p>"
                      "<ol><li>Make a list of 5 numbers called <code>marks</code>, and a <code>scale</code> that makes your tallest bar about 100 high.</li><li>Move to the start with <code>PU SETXY -100 -100 PD</code>.</li><li>Use <code>FOREACH</code> and <code>BAR</code> to draw the chart.</li></ol>",
              "starter": BAR + ["; Make a list called marks with 5 numbers", "; Make a scale", "PU SETXY -100 -100 PD", "; FOREACH :marks: BAR ? * :scale, then move 50 to the right"],
              "hint": "MAKE \"marks [3 7 5 9 4], MAKE \"scale 10, then FOREACH :marks [BAR ? * :scale PU RT 90 FD 50 LT 90 PD].",
              "checks": [VALID, loop("FOREACH", "Uses FOREACH", "Use FOREACH :marks [ ... ] to go through the numbers."), lst(),
                         has(r"BAR\s+\?\s*\*\s*:scale", "Scales each bar", "Use BAR ? * :scale so the bars fit."),
                         has(r"MAKE\s+\"marks\s+\[\s*[\d.]+(\s+[\d.]+){4,}\s*\]", "Has a list of at least 5 numbers", "Make a list of five or more numbers, like MAKE \"marks [3 7 5 9 4]."),
                         {"type": "lines", "min": 5, "label": "Draws at least five bars", "fail": "The chart should show five bars."}],
              "solution": BAR + ["MAKE \"marks [3 7 5 9 4]", "MAKE \"scale 10", "PU SETXY -100 -100 PD", "FOREACH :marks [BAR ? * :scale " + NEXT50 + "]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and Weather chart project
TEMPS = "MAKE \"temps [14 18 21 17 25 22 16]"
DAYS = "MAKE \"days [Mon Tue Wed Thu Fri Sat Sun]"
P1 = [TEMPS, DAYS, "PU SETXY -150 -100 PD", "FOREACH :temps [SETPC blue BAR ? * 6 CAPTION ITEM # :days " + NEXT50 + "]"]
P2 = [TEMPS, DAYS, "MAKE \"best 0", "MAKE \"bestday \"Mon",
      "FOREACH :temps [IF ? > :best [MAKE \"best ? MAKE \"bestday ITEM # :days]]",
      "PU SETXY -150 -100 PD",
      "FOREACH :temps [IFELSE ? = :best [SETPC red] [SETPC blue] BAR ? * 6 CAPTION ITEM # :days " + NEXT50 + "]",
      "PRINT SE [Hottest day:] :bestday"]
L6 = {
    "id": "section-5-quiz-and-project",
    "title": "Section 5 Quiz and Project: Weather Chart",
    "summary": "Check what you know about lists, ITEM, COUNT, FOREACH, FPUT and LPUT. Then draw a weather chart with a bar for each day, and mark the hottest day in red.",
    "steps": [
        {"type": "quiz", "ask": "Which command gives the second item of :temps?", "options": ["ITEM 2 :temps", "FIRST :temps", "COUNT :temps", "ITEM 1 :temps"], "answer": 0,
         "explain": "ITEM 2 :temps gives the item at number 2. FIRST gives item 1, and COUNT gives how many items there are."},
        {"type": "quiz", "ask": "Which list is written the right way?", "options": ["[20 25 30]", "[20, 25, 30]", "20 25 30", "{20 25 30}"], "answer": 0,
         "explain": "A list needs square brackets and spaces. Commas stick to the numbers, and without brackets it is not a list."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"best 0", "FOREACH [3 9 4] [IF ? > :best [MAKE \"best ?]]", "PRINT :best"],
         "options": ["9", "3", "4", "0"], "answer": 0,
         "explain": "On each pass, :best changes only when ? is bigger than it. It goes 0, then 3, then 9. On the last pass 4 is not bigger than 9, so :best stays 9."},
        {"type": "quiz", "ask": "Inside FOREACH, # is the number of the item.", "options": ["True", "False"], "answer": 0,
         "explain": "True. # is 1 on the first pass, 2 on the second, and so on. It is how you find the matching label in a second list."},
        {"type": "quiz", "ask": "MAKE \"l [5]. After MAKE \"l LPUT 8 :l and MAKE \"l FPUT 2 :l, what is :l?", "options": ["[2 5 8]", "[5 8 2]", "[8 5 2]", "[2 8 5]"], "answer": 0,
         "explain": "LPUT puts 8 at the end: 5 8. FPUT puts 2 at the front: 2 5 8."},
        {"type": "quiz", "ask": "A scale factor changes the numbers in the list.", "options": ["True", "False"], "answer": 1,
         "explain": "False. It only changes the size of the bars in the drawing. The list keeps its numbers."},
        {"type": "fill", "ask": "Finish the code that finds the highest number.",
         "code": ["MAKE \"best 0", "FOREACH [14 25 17] [IF ? [[>]] :best [MAKE \"best ?]]", "PRINT :best"], "extra": ["<", "="],
         "explain": "The number replaces :best only when it is greater than :best. So the sign is >. The answer is 25."},
        {"type": "fill", "ask": "Finish the loop. It prints the height of each bar and the day that goes with it.",
         "code": ["MAKE \"days [Mon Tue Wed]", "FOREACH [14 18 21] [PRINT ? * 6 PRINT ITEM [[#]] :days]"], "extra": ["?", ":best"],
         "explain": "# is the number of the pass, so ITEM # :days picks the matching day."},
        {"type": "learn", "title": "Plan the weather chart",
         "html": "<p>Now for a project: a <strong>weather chart</strong>. You have the highest temperature for each day of a week, and you will draw a bar for each day, with its name under it. The hottest day's bar will be red.</p>"
                 "<p><strong>Break it into four small jobs</strong> and do them one at a time: 1) keep the data in two lists, 2) draw the bars with <code>FOREACH</code> and <code>BAR</code>, 3) add the labels with <code>CAPTION</code>, 4) find the highest value and mark it.</p>"
                 "<p>The two lists are made for you. The temperatures are in degrees Celsius.</p>",
         "image": img("logo2-weather-plan.svg", "A plan for the weather chart in four boxes with arrows. 1 Data: two lists, temps and days. 2 Bars: FOREACH and BAR. 3 Labels: CAPTION ITEM # :days. 4 Highest: find :best and draw its bar in red. Four small jobs, one at a time."),
         "cheat": [{"code": "FOREACH :temps [ ... ]", "say": "Go through the temperatures, one for each day."}]},
        {"type": "learn", "title": "Finding the highest value",
         "html": "<p>Which day was hottest? Your program can find out. Start with a variable <code>:best</code> at 0. Go through the list. Each time an item is bigger than <code>:best</code>, store it in <code>:best</code>.</p><!--term-->"
                 "<p>The table in the picture follows the 5 numbers, pass by pass. At the end, <code>:best</code> holds the highest value. This idea works for any list of numbers.</p>"
                 "<p>You can store the day at the same time: when you find a new best, also save <code>ITEM # :days</code>.</p>",
         "image": img("logo2-find-highest.svg", "Finding the highest value with MAKE \"best 0 and FOREACH :temps [IF ? > :best [MAKE \"best ?]]. A table follows the numbers 14, 18, 21, 17 and 25. :best changes from 0 to 14, then 18, then 21, then stays 21 for 17, then becomes 25. At the end :best is 25."),
         "terms": [{"word": "Highest value", "say": "The biggest number in a list. Find it by keeping the best so far while you go through the list.", "eg": "IF ? > :best [MAKE \"best ?]", "mark": "?"}],
         "cheat": [{"code": "IF ? > :best [MAKE \"best ?]", "say": "Keep the biggest number so far."}]},
        {"type": "code", "project": True, "title": "Project part 1: the chart",
         "html": "<p>The data and the <code>BAR</code> and <code>CAPTION</code> procedures are done. Write the rest:</p>"
                 "<ol><li>Move to the start with <code>PU SETXY -150 -100 PD</code>.</li><li>Use <code>FOREACH :temps</code> to draw each bar with <code>BAR ? * 6</code>, using <code>SETPC blue</code>.</li><li>Under each bar, write the day with <code>CAPTION ITEM # :days</code>.</li><li>Move 50 to the right before the next bar: <code>PU RT 90 FD 50 LT 90 PD</code>.</li></ol>"
                 "<p>Press ▶ Run. Seven blue bars, one for each day.</p>",
         "starter": BAR + CAPTION + [TEMPS, DAYS, "; Move to the start", "; FOREACH :temps: SETPC blue, BAR ? * 6, CAPTION ITEM # :days, move 50 right"],
         "hint": "PU SETXY -150 -100 PD, then FOREACH :temps [SETPC blue BAR ? * 6 CAPTION ITEM # :days PU RT 90 FD 50 LT 90 PD].",
         "checks": [VALID, lst(), loop("FOREACH", "Uses FOREACH", "Use FOREACH :temps [ ... ] to go through the temperatures."),
                    has(r"BAR\s+\?\s*\*", "Scales each bar", "Use BAR ? * 6 so each bar is 6 steps for each degree."),
                    has(r"CAPTION\s+ITEM\s+#\s+:days", "Labels each bar with ITEM # :days", "Write CAPTION ITEM # :days to put the matching day under each bar."),
                    {"type": "lines", "min": 7, "label": "Draws seven bars", "fail": "The chart should have seven bars. Check the loop and the move to the right."}],
         "solution": BAR + CAPTION + P1},
        {"type": "code", "project": True, "title": "Project part 2: mark the hottest day",
         "html": "<p>Now find the hottest day and draw its bar in red. Start from your part 1 code, which is here for you.</p>"
                 "<ol><li>Before the chart, set <code>:best</code> to 0 and <code>:bestday</code> to a word such as <code>\"Mon</code>.</li><li>Go through the list. When <code>?</code> is greater than <code>:best</code>, save both <code>?</code> and <code>ITEM # :days</code>.</li><li>In the drawing loop, use <code>IFELSE ? = :best [SETPC red] [SETPC blue]</code> instead of <code>SETPC blue</code>.</li><li>At the end print <code>PRINT SE [Hottest day:] :bestday</code>.</li></ol>",
         "starter": BAR + CAPTION + P1,
         "hint": "MAKE \"best 0, MAKE \"bestday \"Mon, then FOREACH :temps [IF ? > :best [MAKE \"best ? MAKE \"bestday ITEM # :days]]. In the drawing loop use IFELSE ? = :best [SETPC red] [SETPC blue].",
         "checks": [VALID, out_has("Fri", "Prints the hottest day, Fri", "The Output panel should show Hottest day: Fri."), cols(2, "Uses red for the highest bar and blue for the others", "Use red for the highest bar and blue for the rest."),
                    has(r">", "Compares each item with :best", "Use IF ? > :best [ ... ] to find a bigger number."), has(r"\bIFELSE\b", "Chooses red or blue with IFELSE", "Use IFELSE ? = :best [SETPC red] [SETPC blue] in the drawing loop."), loop("FOREACH", "Uses FOREACH", "Use FOREACH to go through the temperatures.")],
         "solution": BAR + CAPTION + P2},
        {"type": "learn", "title": "Well done, programmer!",
         "html": "<p>You turned a list of numbers into a real chart:</p>"
                 "<ul><li>You kept many values in a <strong>list</strong>, and picked <strong>items</strong> with <code>FIRST</code>, <code>LAST</code>, <code>ITEM</code> and <code>COUNT</code>.</li>"
                 "<li>You went through every item with <code>FOREACH</code>, using <code>?</code> and <code>#</code>, and built lists with <code>FPUT</code> and <code>LPUT</code>.</li>"
                 "<li>You drew a <strong>bar chart</strong> with a <strong>scale factor</strong> and labels, and found the <strong>highest value</strong>.</li></ul>"
                 "<p>Want more? Change the temperatures to your own week. Or find the lowest value and draw its bar in green. In Section 6 you will use maths, such as SIN and COS, to place things exactly.</p>"},
    ],
}

data = {"lessons": [L1, L2, L3, L4, L5, L6]}
for lesson in data["lessons"]:
    for s in lesson["steps"]:
        s.pop("html_after", None)
(ROOT / "section-5.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote section-5.json:", sum(len(l["steps"]) for l in data["lessons"]), "steps")
