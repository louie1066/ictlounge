# Source of content/logo-course-2/notes-5.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-5.json: the Section 5 notes page of Logo Intermediate (Lists and Data).
One concept per lesson (the last one is about finding the highest value): what it is, key words, step by step, diagrams, a worked
example (Try it), common mistakes and practice tasks (Easy, Medium, Challenge) with starter code and a hidden solution.
Reading level about 11 to 12 years."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt, caption=None):
    d = {"src": f"logo-course-2/{name}", "alt": alt}
    if caption:
        d["caption"] = caption
    return d


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


SWATCH = ["TO SWATCH", "  REPEAT 4 [FD 30 RT 90]", "  PU RT 45 FD 15 LT 45 PD", "  FILL", "  PU RT 45 BK 15 LT 45 PD", "END"]
BAR = ["TO BAR :h", "  SETPENSIZE 20", "  FD :h", "  BK :h", "  SETPENSIZE 1", "END"]
CAPTION = ["TO CAPTION :word", "  PU BK 26 LT 90 FD 14 RT 90", "  LABEL :word", "  LT 90 BK 14 RT 90 FD 26 PD", "END"]
NEXT50 = "PU RT 90 FD 50 LT 90 PD"

notes = {
    "title": "Section 5 Notes: Lists and Data",
    "summary": "Detailed notes for Section 5 of Logo Intermediate: lists and items, FIRST, LAST, ITEM and COUNT, FOREACH with ? and #, building lists with FPUT and LPUT, bar charts from data with a scale factor and labels, and finding the highest value, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "lists-and-items", "lesson": "what-is-a-list", "title": "Lists and Items",
            "intro": "<p>A variable holds one value. A <strong>list</strong> holds many values under one name. Each value in a list is an <strong>item</strong>. Lists are written with square brackets and spaces, and never with commas.</p>",
            "terms": [{"term": "A list", "say": "keeps many values together under one name."},
                      {"term": "An item", "say": "is one value inside a list."},
                      {"term": "An empty list", "say": "has no items. It is written [ ]."}],
            "steps": ["Choose a name for the list and think of its items.",
                      "Write the items inside square brackets, with a space between them: <code>[red orange yellow]</code>.",
                      "Keep the list in a variable with <code>MAKE</code>: <code>MAKE \"colours [red orange yellow]</code>.",
                      "Use <code>PRINT :colours</code> to see the items, or <code>SHOW :colours</code> to see them with their brackets."],
            "images": [img("logo2-list-boxes.svg", "A variable holds one value. A list is a row of boxes, one for each item, with item numbers 1, 2 and 3."),
                       img("logo2-list-writing.svg", "Right and wrong ways to write a list: use square brackets and spaces, not commas."),
                       img("logo2-list-vs-variables.svg", "Five variables compared with one list holding the same five scores.")],
            "example": {"title": "a list of scores", "intro": "<p>The list keeps five scores under one name. The empty list has none.</p>",
                        "code": ["MAKE \"scores [40 90 65 30 80]", "MAKE \"nothing []", "PRINT :scores", "SHOW :scores", "SHOW :nothing"],
                        "explain": ["<code>PRINT</code> shows <code>40 90 65 30 80</code> with spaces.", "<code>SHOW</code> shows the square brackets, so you can see it is a list. The empty list shows as <code>[]</code>.",
                                    "There is one name, <code>:scores</code>, for all five values."]},
            "mistakes": [{"wrong": "MAKE \"colours red orange yellow", "why": "There are no square brackets, so Logo does not see a list. It reads only the first word and is confused by the rest.", "right": "MAKE \"colours [red orange yellow]"},
                         {"wrong": "MAKE \"colours [red, orange, yellow]\nSETPC FIRST :colours", "why": "The commas stick to the words, so the first item is red, with a comma, which is not a colour.", "right": "MAKE \"colours [red orange yellow]\nSETPC FIRST :colours"},
                         {"wrong": "PRINT colours", "why": "Without a colon, Logo thinks colours is a command. Use :colours to get the list.", "right": "MAKE \"colours [red orange yellow]\nPRINT :colours"}],
            "practice": [
                {"level": "Easy", "title": "Favourite foods", "task": "<p>Make a list called <code>foods</code> with three of your favourite foods. Print it.</p>",
                 "starter": ["; Make the list", "; Print it"], "solution": ["MAKE \"foods [pizza rice mango]", "PRINT :foods"],
                 "explain": pts("The three foods go inside square brackets with spaces between them.", "<code>PRINT :foods</code> shows them on one line.")},
                {"level": "Medium", "title": "Show the difference", "task": "<p>Make the list <code>[10 20 30]</code> called <code>nums</code>. Use <code>PRINT</code> and then <code>SHOW</code>. Which one shows the brackets?</p>",
                 "starter": ["; Make nums", "; PRINT and SHOW"], "solution": ["MAKE \"nums [10 20 30]", "PRINT :nums", "SHOW :nums"],
                 "explain": pts("<code>PRINT</code> shows <code>10 20 30</code>.", "<code>SHOW</code> shows <code>[10 20 30]</code>, with the brackets.")},
                {"level": "Challenge", "title": "Two lists", "task": "<p>Make a list <code>names</code> of three names, and a list <code>ages</code> of three numbers. The first name goes with the first age. Print <code>names</code> and then <code>ages</code>.</p>",
                 "starter": ["; names", "; ages", "; print both"], "solution": ["MAKE \"names [Ana Ben Cy]", "MAKE \"ages [12 13 12]", "PRINT :names", "PRINT :ages"],
                 "explain": pts("The two lists are in the same order, so item 1 of each belongs to the same person.", "In Section 5 you will use this idea to match numbers with labels.")}]
        },
        {
            "id": "first-last-item-count", "lesson": "first-last-item-count", "title": "FIRST, LAST, ITEM and COUNT",
            "intro": "<p>These four commands pick things out of a list. They give back an <strong>answer</strong>, so use them inside another command, such as <code>PRINT</code> or <code>SETPC</code>. Items are numbered from 1.</p>",
            "terms": [{"term": "FIRST and LAST", "say": "give the first and the last item of a list."},
                      {"term": "ITEM", "say": "gives the item at a number you choose, such as ITEM 3 :colours."},
                      {"term": "An index", "say": "is the number of an item. The first item has index 1."},
                      {"term": "COUNT", "say": "gives how many items are in a list."}],
            "steps": ["Use <code>FIRST :list</code> or <code>LAST :list</code> for the ends of the list.",
                      "Use <code>ITEM 3 :list</code> for any other place. Count from 1.",
                      "Use <code>COUNT :list</code> to find how many items there are.",
                      "For a random item, use <code>MAKE \"pick 1 + RANDOM COUNT :list</code> and then <code>ITEM :pick :list</code>."],
            "images": [img("logo2-first-last.svg", "FIRST points to the first item of a list and LAST points to the last item."),
                       img("logo2-item-index.svg", "ITEM 3 :colours gives the third item. Items are numbered from 1, not from 0."),
                       img("logo2-count.svg", "COUNT gives the number of items. 1 + RANDOM COUNT gives a random item number from 1 to COUNT.")],
            "example": {"title": "a colour triangle", "intro": "<p>Each side of the triangle takes its colour from the list.</p>",
                        "code": ["MAKE \"colours [red green blue]", "PRINT COUNT :colours", "SETPC ITEM 1 :colours", "FD 80 RT 120", "SETPC ITEM 2 :colours", "FD 80 RT 120", "SETPC LAST :colours", "FD 80 RT 120"],
                        "explain": ["The Output panel shows <code>3</code>, the number of items.", "The three sides are red, green and blue.", "Instead of ITEM 3, the last side uses <code>LAST</code>, which gives the same colour."]},
            "mistakes": [{"wrong": "MAKE \"colours [red green blue]\nSETPC ITEM 0 :colours", "why": "The first item is item 1. There is no item 0.", "right": "MAKE \"colours [red green blue]\nSETPC ITEM 1 :colours"},
                         {"wrong": "MAKE \"colours [red green blue]\nSETPC ITEM 4 :colours", "why": "The list has only 3 items, so there is no item 4.", "right": "MAKE \"colours [red green blue]\nSETPC ITEM 3 :colours"},
                         {"wrong": "MAKE \"colours [red green blue]\nMAKE \"pick RANDOM COUNT :colours\nSETPC ITEM :pick :colours", "why": "RANDOM COUNT can give 0, and there is no item 0. Add 1.", "right": "MAKE \"colours [red green blue]\nMAKE \"pick 1 + RANDOM COUNT :colours\nSETPC ITEM :pick :colours"}],
            "practice": [
                {"level": "Easy", "title": "The ends", "task": "<p>The list is <code>[4 8 15 16 23 42]</code>. Print its first item, its last item, and how many items it has.</p>",
                 "starter": ["MAKE \"nums [4 8 15 16 23 42]", "; Print FIRST, LAST and COUNT"], "solution": ["MAKE \"nums [4 8 15 16 23 42]", "PRINT FIRST :nums", "PRINT LAST :nums", "PRINT COUNT :nums"],
                 "explain": pts("The Output panel shows <code>4</code>, <code>42</code> and <code>6</code>.", "COUNT gives how many items, not the items themselves.")},
                {"level": "Medium", "title": "Different length sides", "task": "<p>The list <code>sides</code> is <code>[40 80 120]</code>. Draw a right-angled path: go forward by item 1, turn right 90, forward by item 2, turn right 90, and forward by item 3.</p>",
                 "starter": ["MAKE \"sides [40 80 120]", "; Use ITEM 1, ITEM 2 and ITEM 3"], "solution": ["MAKE \"sides [40 80 120]", "FD ITEM 1 :sides RT 90", "FD ITEM 2 :sides RT 90", "FD ITEM 3 :sides"],
                 "explain": pts("ITEM gives a number, so you can use it as the distance in <code>FD</code>.", "The path is 40 up, 80 across and 120 down.")},
                {"level": "Challenge", "title": "A random colour square", "task": "<p>The list has five colours. Choose one at random with <code>RANDOM COUNT</code>, set the pen to it, and draw a square with sides of 80.</p>",
                 "starter": ["MAKE \"colours [red orange green blue magenta]", "; Pick a random item number", "; SETPC and draw"], "solution": ["MAKE \"colours [red orange green blue magenta]", "MAKE \"pick 1 + RANDOM COUNT :colours", "SETPC ITEM :pick :colours", "REPEAT 4 [FD 80 RT 90]"],
                 "explain": pts("<code>RANDOM COUNT :colours</code> gives 0 to 4. Adding 1 makes it 1 to 5.", "If you add a sixth colour, nothing else needs to change.")}]
        },
        {
            "id": "foreach-loop", "lesson": "foreach", "title": "FOREACH: Go Through a List",
            "intro": "<p><code>FOREACH</code> runs its commands once for every item in a list. Inside the commands, <code>?</code> means the item on this pass, and <code>#</code> means the number of this pass.</p>",
            "terms": [{"term": "FOREACH", "say": "runs its commands once for every item in a list."},
                      {"term": "The question mark ?", "say": "is the item on this pass of the loop."},
                      {"term": "The hash sign #", "say": "is the number of this pass: 1, 2, 3 ..."}],
            "steps": ["Write <code>FOREACH</code>, then the list, such as <code>:colours</code> or a list in brackets.",
                      "In the second square brackets, write the commands to run for each item.",
                      "Use <code>?</code> where you need the item, for example <code>SETPC ?</code>.",
                      "Use <code>#</code> where you need the item number, for example <code>FD # * 15</code>."],
            "images": [img("logo2-foreach-flow.svg", "FOREACH goes round once for each item. The question mark is the item and the hash is its number."),
                       img("logo2-palette.svg", "A colour palette drawn with FOREACH and a SWATCH procedure.")],
            "example": {"title": "a colour palette", "intro": "<p>SWATCH draws a filled square. FOREACH calls it once for each colour.</p>",
                        "code": SWATCH + ["MAKE \"colours [red orange yellow green blue magenta]", "PU SETXY -120 0 PD", "FOREACH :colours [SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]"],
                        "explain": ["Six filled squares appear in a row, one for each colour.", "<code>?</code> is the colour on each pass, so <code>SETPC ?</code> changes the pen.", "Add a colour to the list and you get one more swatch."]},
            "mistakes": [{"wrong": "FOREACH [red blue] [SETPC red FD 50 RT 90]", "why": "SETPC red uses red on every pass. Use ? to take the colour of the item.", "right": "FOREACH [red blue] [SETPC ? FD 50 RT 90]"},
                         {"wrong": "FOREACH [red blue] SETPC ?", "why": "The commands must be in their own square brackets.", "right": "FOREACH [red blue] [SETPC ?]"},
                         {"wrong": "FOREACH [3 6 9] [PRINT item]", "why": "item is not a special word. Logo reads it as the command ITEM, which needs a number and a list. Use ? for the item on this pass.", "right": "FOREACH [3 6 9] [PRINT ?]"}],
            "practice": [
                {"level": "Easy", "title": "Double each number", "task": "<p>Print double each number in <code>[5 10 15]</code>. You should see <code>10</code>, <code>20</code> and <code>30</code>.</p>",
                 "starter": ["; FOREACH and PRINT ? * 2"], "solution": ["FOREACH [5 10 15] [PRINT ? * 2]"],
                 "explain": pts("On each pass, <code>?</code> is the next number.", "The sum <code>? * 2</code> is worked out and printed.")},
                {"level": "Medium", "title": "A rainbow spiral", "task": "<p>Use <code>FOREACH</code> with the list <code>[red orange yellow green blue magenta]</code>. On each pass set the pen to the item, go forward by <code>#</code> times 15, and turn right 60.</p>",
                 "starter": ["; FOREACH with SETPC ?, FD # * 15 and RT 60"], "solution": ["FOREACH [red orange yellow green blue magenta] [SETPC ? FD # * 15 RT 60]"],
                 "explain": pts("The lines are 15, 30, 45, 60, 75 and 90 long.", "Each line is a different colour, and each turn is 60.")},
                {"level": "Challenge", "title": "Four nested squares", "task": "<p>Use <code>FOREACH</code> with the list <code>[30 60 90 120]</code> to draw four squares of those sizes, each starting at the same corner. Use a different colour for each: red, orange, green and blue.</p>",
                 "starter": ["MAKE \"colours [red orange green blue]", "; FOREACH over the sizes", "; use ITEM # :colours for the colour"],
                 "solution": ["MAKE \"colours [red orange green blue]", "FOREACH [30 60 90 120] [SETPC ITEM # :colours REPEAT 4 [FD ? RT 90]]"],
                 "explain": pts("<code>?</code> is the size and <code>#</code> is the number of the pass.", "<code>ITEM # :colours</code> picks the colour in the same place as the size.")}]
        },
        {
            "id": "fput-lput", "lesson": "build-a-list", "title": "FPUT and LPUT: Build a List",
            "intro": "<p><code>LPUT</code> adds an item to the <strong>end</strong> of a list and <code>FPUT</code> adds one to the <strong>front</strong>. They give back a <strong>new</strong> list, so keep it with <code>MAKE</code>.</p>",
            "terms": [{"term": "LPUT", "say": "gives a new list with an item added at the end."},
                      {"term": "FPUT", "say": "gives a new list with an item added at the front."}],
            "steps": ["Start with an empty list: <code>MAKE \"sizes []</code>.",
                      "Add an item with <code>MAKE \"sizes LPUT :n :sizes</code>, or <code>FPUT</code> for the front.",
                      "If the item is a sum, work it out first with <code>MAKE</code>, then use <code>LPUT</code>.",
                      "Put <code>LPUT</code> in a loop to add one item each time round."],
            "images": [img("logo2-lput.svg", "LPUT adds an item to the end of a list and gives a new list. MAKE keeps it."),
                       img("logo2-fput.svg", "FPUT adds an item to the front of a list. FPUT is front, LPUT is last."),
                       img("logo2-build-loop.svg", "A list grows by one item on each pass of a loop.")],
            "example": {"title": "a list that grows", "intro": "<p>The loop builds the list, then FOREACH draws a square for each size.</p>",
                        "code": ["MAKE \"sizes []", "REPEAT 5 [MAKE \"n REPCOUNT * 20 MAKE \"sizes LPUT :n :sizes]", "PRINT :sizes", "FOREACH :sizes [REPEAT 4 [FD ? RT 90]]"],
                        "explain": ["The Output panel shows <code>20 40 60 80 100</code>.", "Each pass adds one item to the end. The list grows from 0 items to 5.", "Five squares appear, from small to big."]},
            "mistakes": [{"wrong": "MAKE \"scores [10 20]\nLPUT 30 :scores\nPRINT :scores", "why": "LPUT gives a new list, but nothing keeps it. The new list is lost.", "right": "MAKE \"scores [10 20]\nMAKE \"scores LPUT 30 :scores\nPRINT :scores"},
                         {"wrong": "MAKE \"sizes []\nREPEAT 3 [MAKE \"sizes LPUT REPCOUNT * 20 :sizes]", "why": "Logo mixes up the * sum with the list. Work the number out first.", "right": "MAKE \"sizes []\nREPEAT 3 [MAKE \"n REPCOUNT * 20 MAKE \"sizes LPUT :n :sizes]"},
                         {"wrong": "REPEAT 3 [MAKE \"list LPUT 5 :list]", "why": "The list was never made, so there is nothing to add to. Start with an empty list.", "right": "MAKE \"list []\nREPEAT 3 [MAKE \"list LPUT 5 :list]"}],
            "practice": [
                {"level": "Easy", "title": "Add to the end", "task": "<p>Start with <code>[1 2 3]</code>. Add 4 to the end, then print the list. You should see <code>1 2 3 4</code>.</p>",
                 "starter": ["MAKE \"nums [1 2 3]", "; LPUT 4 and keep it", "; PRINT"], "solution": ["MAKE \"nums [1 2 3]", "MAKE \"nums LPUT 4 :nums", "PRINT :nums"],
                 "explain": pts("LPUT adds at the end.", "MAKE keeps the new list in <code>:nums</code>.")},
                {"level": "Medium", "title": "Front and end", "task": "<p>Start with <code>[b c]</code>. Add <code>a</code> to the front and <code>d</code> to the end. Print the list. You should see <code>a b c d</code>.</p>",
                 "starter": ["MAKE \"letters [b c]", "; FPUT a", "; LPUT d", "; PRINT"], "solution": ["MAKE \"letters [b c]", "MAKE \"letters FPUT \"a :letters", "MAKE \"letters LPUT \"d :letters", "PRINT :letters"],
                 "explain": pts("A word that you add needs a quote mark in front, like <code>\"a</code>.", "FPUT puts <code>a</code> first. LPUT puts <code>d</code> last.")},
                {"level": "Challenge", "title": "Square numbers", "task": "<p>Build a list called <code>squares</code> of the first 5 square numbers: 1, 4, 9, 16 and 25. Use <code>LPUT</code> in a <code>REPEAT 5</code> loop with <code>REPCOUNT * REPCOUNT</code>. Print the list.</p>",
                 "starter": ["MAKE \"squares []", "; REPEAT 5: work out REPCOUNT * REPCOUNT, then LPUT it", "; PRINT"],
                 "solution": ["MAKE \"squares []", "REPEAT 5 [MAKE \"n REPCOUNT * REPCOUNT MAKE \"squares LPUT :n :squares]", "PRINT :squares"],
                 "explain": pts("The numbers are 1 * 1, 2 * 2, 3 * 3, 4 * 4 and 5 * 5.", "The number is worked out first with <code>MAKE \"n</code>, then added to the list.")}]
        },
        {
            "id": "bar-charts", "lesson": "data-to-pictures", "title": "Data to Pictures: Bar Charts",
            "intro": "<p>A list of numbers is called <strong>data</strong>. A <strong>bar chart</strong> shows each number as a bar, and the bigger the number, the taller the bar. <code>FOREACH</code> can draw the whole chart, and a <strong>scale factor</strong> makes it fit the screen.</p>",
            "terms": [{"term": "Data", "say": "means facts or numbers that you collect and keep, for example in a list."},
                      {"term": "A bar chart", "say": "has one bar for each value. A bigger value gives a taller bar."},
                      {"term": "A scale factor", "say": "is a number you multiply every value by so the chart fits the screen."}],
            "steps": ["Write a <code>BAR</code> procedure that draws one thick line of height <code>:h</code> and comes back.",
                      "Move to the left of the chart with <code>PU SETXY -100 -100 PD</code>.",
                      "Use <code>FOREACH :data [BAR ? * :scale ...]</code>, and move right after each bar.",
                      "For labels, keep them in a second list and write <code>CAPTION ITEM # :labels</code> in the same loop."],
            "images": [img("logo2-data-to-bars.svg", "A list of five numbers drawn as five bars with FOREACH and BAR."),
                       img("logo2-bar-scale.svg", "Without a scale factor the bars are tiny. With a scale of 10 they are easy to read."),
                       img("logo2-bar-labels.svg", "Labels come from a second list. ITEM # :days uses the pass number to pick the matching day.")],
            "example": {"title": "a labelled bar chart", "intro": "<p>Two lists, one loop: the numbers give the heights, the days give the labels.</p>",
                        "code": BAR + CAPTION + ["MAKE \"days [Mon Tue Wed Thu Fri]", "MAKE \"scale 2", "PU SETXY -100 -100 PD", "SETPC blue", "FOREACH [40 90 65 30 80] [BAR ? * :scale CAPTION ITEM # :days " + NEXT50 + "]"],
                        "explain": ["Five blue bars appear, each with its day under it.", "<code>?</code> reads the first list. <code>ITEM # :days</code> reads the second list.", "Change <code>:scale</code> and the whole chart gets bigger or smaller."]},
            "mistakes": [{"wrong": "FOREACH [3 5 2] [BAR ?]", "why": "The numbers are small, so the bars are tiny. Multiply by a scale factor.", "right": "MAKE \"scale 10\nFOREACH [3 5 2] [PRINT ? * :scale]"},
                         {"wrong": "FOREACH [40 90] [BAR ?]", "why": "Every bar is drawn on top of the one before, because the turtle never moves right.", "right": "PU SETXY -100 -100 PD\nFOREACH [40 90] [PRINT ?]"},
                         {"wrong": "MAKE \"days [Mon Tue]\nFOREACH [4 9 6] [PRINT ITEM # :days]", "why": "The labels list is shorter than the data list, so there is no third label.", "right": "MAKE \"days [Mon Tue Wed]\nFOREACH [4 9 6] [PRINT ITEM # :days]"}],
            "practice": [
                {"level": "Easy", "title": "Three bars", "task": "<p>Draw a bar chart of <code>[30 60 90]</code>. Use <code>SETPC green</code>. <code>BAR</code> is made for you.</p>",
                 "starter": BAR + ["PU SETXY -50 -100 PD", "; SETPC green", "; FOREACH ... BAR ?"], "solution": BAR + ["PU SETXY -50 -100 PD", "SETPC green", "FOREACH [30 60 90] [BAR ? " + NEXT50 + "]"],
                 "explain": pts("Each bar is as tall as its number.", "The move after each bar puts the next bar 50 to the right.")},
                {"level": "Medium", "title": "Test marks", "task": "<p>Draw a bar chart of the marks <code>[6 9 4 8 7]</code>. Use a scale factor of 10. <code>BAR</code> is made for you.</p>",
                 "starter": BAR + ["MAKE \"marks [6 9 4 8 7]", "; Make a scale", "PU SETXY -100 -100 PD", "; FOREACH"], "solution": BAR + ["MAKE \"marks [6 9 4 8 7]", "MAKE \"scale 10", "PU SETXY -100 -100 PD", "FOREACH :marks [BAR ? * :scale " + NEXT50 + "]"],
                 "explain": pts("Without the scale, the bars would be only 4 to 9 steps tall.", "With a scale of 10 the tallest bar is 90 steps.")},
                {"level": "Challenge", "title": "Goals with names", "task": "<p>Three players scored <code>[3 5 2]</code> goals. Their names are <code>[Ali Bo Cy]</code>. Draw a bar chart with a scale of 20, with each name under its bar. <code>BAR</code> and <code>CAPTION</code> are made for you.</p>",
                 "starter": BAR + CAPTION + ["MAKE \"goals [3 5 2]", "MAKE \"names [Ali Bo Cy]", "; Make a scale", "PU SETXY -50 -100 PD", "; FOREACH"],
                 "solution": BAR + CAPTION + ["MAKE \"goals [3 5 2]", "MAKE \"names [Ali Bo Cy]", "MAKE \"scale 20", "PU SETXY -50 -100 PD", "SETPC red", "FOREACH :goals [BAR ? * :scale CAPTION ITEM # :names " + NEXT50 + "]"],
                 "explain": pts("The goals give the heights and the names give the labels.", "<code>#</code> is the same for both lists, so each name stays with its bar.")}]
        },
        {
            "id": "highest-value", "lesson": "section-5-quiz-and-project", "title": "Finding the Highest Value",
            "intro": "<p>To find the biggest number in a list, keep a variable called <code>:best</code>. Go through the list with <code>FOREACH</code>, and each time an item is bigger than <code>:best</code>, store it. At the end, <code>:best</code> holds the highest value.</p>",
            "terms": [{"term": "The highest value", "say": "is the biggest number in a list. You find it by keeping the best so far."},
                      {"term": "A variable that changes inside FOREACH", "say": "keeps its new value after the loop ends."}],
            "steps": ["Start with <code>MAKE \"best 0</code> (this works when every number is above 0).",
                      "Go through the list: <code>FOREACH :temps [IF ? &gt; :best [MAKE \"best ?]]</code>.",
                      "To keep the matching label too, also write <code>MAKE \"bestday ITEM # :days</code> inside the <code>IF</code>.",
                      "Use <code>IFELSE ? = :best [SETPC red] [SETPC blue]</code> to colour the highest bar."],
            "images": [img("logo2-find-highest.svg", "A table that follows the variable best pass by pass as it goes from 0 to 25."),
                       img("logo2-weather-plan.svg", "A plan for the weather chart in four small jobs."),
                       img("logo2-weather-chart.svg", "The finished weather chart with the hottest bar in red.")],
            "example": {"title": "the hottest day", "intro": "<p>The loop finds the highest temperature and the day it happened.</p>",
                        "code": ["MAKE \"temps [14 18 21 17 25 22 16]", "MAKE \"days [Mon Tue Wed Thu Fri Sat Sun]", "MAKE \"best 0", "MAKE \"bestday \"Mon", "FOREACH :temps [IF ? > :best [MAKE \"best ? MAKE \"bestday ITEM # :days]]", "PRINT SE [Hottest day:] :bestday", "PRINT :best"],
                        "explain": ["The Output panel shows <code>Hottest day: Fri</code> and then <code>25</code>.", "<code>:best</code> goes 0, 14, 18, 21, then stays 21 for 17, then 25, and stays 25.", "The day is saved at the same moment, so <code>:bestday</code> always matches <code>:best</code>."]},
            "mistakes": [{"wrong": "MAKE \"best 0\nFOREACH [14 25 17] [IF ? < :best [MAKE \"best ?]]\nPRINT :best", "why": "The sign is the wrong way round. A smaller number never replaces 0, so :best stays 0.", "right": "MAKE \"best 0\nFOREACH [14 25 17] [IF ? > :best [MAKE \"best ?]]\nPRINT :best"},
                         {"wrong": "FOREACH [14 25 17] [IF ? > :best [MAKE \"best ?]]\nPRINT :best", "why": "The variable :best was never made, so Logo cannot compare with it. Start it before the loop.", "right": "MAKE \"best 0\nFOREACH [14 25 17] [IF ? > :best [MAKE \"best ?]]\nPRINT :best"},
                         {"wrong": "MAKE \"best 0\nMAKE \"best FOREACH [14 25 17] [IF ? > :best [?]]", "why": "FOREACH does not give an answer. Change :best inside the loop with MAKE.", "right": "MAKE \"best 0\nFOREACH [14 25 17] [IF ? > :best [MAKE \"best ?]]\nPRINT :best"}],
            "practice": [
                {"level": "Easy", "title": "The biggest score", "task": "<p>Find the highest score in <code>[12 30 25 8]</code> and print it. You should see <code>30</code>.</p>",
                 "starter": ["MAKE \"scores [12 30 25 8]", "; Start :best", "; FOREACH", "; PRINT"], "solution": ["MAKE \"scores [12 30 25 8]", "MAKE \"best 0", "FOREACH :scores [IF ? > :best [MAKE \"best ?]]", "PRINT :best"],
                 "explain": pts("<code>:best</code> only changes when a bigger number comes along.", "The order of the list does not matter.")},
                {"level": "Medium", "title": "The lowest value", "task": "<p>Find the lowest number in <code>[14 9 21 17]</code>. Start <code>:low</code> at a very big number, such as 1000. Print <code>:low</code>. You should see <code>9</code>.</p>",
                 "starter": ["MAKE \"nums [14 9 21 17]", "; Start :low at 1000", "; FOREACH", "; PRINT"], "solution": ["MAKE \"nums [14 9 21 17]", "MAKE \"low 1000", "FOREACH :nums [IF ? < :low [MAKE \"low ?]]", "PRINT :low"],
                 "explain": pts("The idea is the same, but the sign is <code>&lt;</code> and you start with a big number.", "Starting at 0 would not work, because no number is below 0.")},
                {"level": "Challenge", "title": "The best player", "task": "<p>Scores are <code>[7 12 9]</code> and the players are <code>[Ali Bo Cy]</code>. Find the highest score and the player who got it. Print <code>Winner:</code> and the name. You should see <code>Winner: Bo</code>.</p>",
                 "starter": ["MAKE \"scores [7 12 9]", "MAKE \"players [Ali Bo Cy]", "; :best and :winner", "; FOREACH", "; PRINT SE [Winner:] :winner"],
                 "solution": ["MAKE \"scores [7 12 9]", "MAKE \"players [Ali Bo Cy]", "MAKE \"best 0", "MAKE \"winner \"none", "FOREACH :scores [IF ? > :best [MAKE \"best ? MAKE \"winner ITEM # :players]]", "PRINT SE [Winner:] :winner"],
                 "explain": pts("When a new best score is found, the name is saved in the same step.", "<code>#</code> finds the player in the same place as the score.")}]
        },
    ],
}

(ROOT / "notes-5.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(notes["concepts"]), "concepts")
