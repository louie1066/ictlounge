"""Builds content/word-igcse/section-4.json (Word for IGCSE ICT, Section 4 Paragraphs, Tabs and Lists). Run: python3 scripts/make_word_igcse_section4.py
Word commands used here, for Microsoft 365: Home > Paragraph (dialog launcher), Special: First line and Hanging, Tabs button in the Paragraph box, Home > Bullets (Bullet Library), right-click > Adjust List
Indents (Bullet position, Text indent), Home > Numbering, Home > Sort, Insert > Drop Cap."""
from make_word_igcse_section1 import FOLDERS, TIP_NAME
from word_igcse_lib import *

T = {
    "Dialog launcher": "The small arrow in the corner of a group. It opens a box with more settings.",
    "Hanging indent": "The first line starts at the left, and the other lines start further in.",
    "Special": "The list in the Paragraph box where you choose First line or Hanging.",
    "Tabs box": "The box where you type the exact position and alignment of a tab stop.",
    "Tab stop alignment": "How the text lines up at a tab stop: left, center, right or decimal.",
    "Decimal tab stop": "Lines up numbers at their decimal point.",
    "Bullet library": "The list of bullet shapes that you can choose from.",
    "Adjust List Indents": "The box for the exact place of the bullets and the text of a list.",
    "Number format": "How a list counts, such as 1, 2, 3 or a, b, c.",
    "Sort": "Puts lines or rows in order, such as A to Z.",
    "Ascending": "From A to Z, or from the smallest number to the biggest.",
    "Descending": "From Z to A, or from the biggest number to the smallest.",
    "Drop cap": "A big first letter that goes down two or more lines.",
}
REM = {
    1: ["Open the Paragraph box for exact spacing.", "Type the number from the task, even if it is not in the list."],
    2: ["In a hanging paragraph, only the first line starts at the left.", "Set the indent in the Paragraph box. Do not press Tab or the space bar on every line."],
    3: ["Select all the lines first, then set the tab stops.", "Press Tab once between two columns, not again and again."],
    4: ["Use a decimal tab stop for prices.", "Set it a little further right than you think, so that long numbers fit."],
    5: ["Choose the shape in the Bullets list, and the exact place in Adjust List Indents.", "Every item of the list must have the same shape and the same indent."],
    6: ["Use the arrow beside Numbering to choose how the list counts.", "Use Increase Indent to make a sub-list."],
    7: ["Select only the list before you sort it.", "Look at the first and the last line to check the order."],
}
term = cards(T)
PT = ["para", "select"]
PBOX = {"path": "Home > Paragraph (small arrow)", "mouse": "Right-click the paragraph, then click Paragraph", "note": "Line spacing: choose <strong>Multiple</strong> and type the number at <strong>At</strong>."}
HANG = {"path": "Home > Paragraph (small arrow) > Special", "win": "Ctrl + T (hanging indent)", "note": "Type the distance at <strong>By</strong>."}
TABW = {"path": "Home > Paragraph (small arrow) > Tabs", "note": "Type the position, choose the alignment and click <strong>Set</strong> for each stop. Click <strong>OK</strong> at the end. You can also double-click a tab stop on the ruler."}
BULW = {"path": "Home > Bullets (arrow)", "mouse": "Right-click the list, then click Adjust List Indents", "note": "If the shape is not in the library, click <strong>Define New Bullet</strong> &gt; <strong>Symbol</strong>."}
NUMW = {"path": "Home > Numbering (arrow)", "note": "To go on counting after a paragraph without a number, right-click the number and click <strong>Continue Numbering</strong>."}
SORTW = {"path": "Home > Sort", "note": "The button has the letters <strong>A</strong> and <strong>Z</strong> and an arrow. For numbers, set <strong>Type</strong> to <strong>Number</strong>."}
DROPW = {"path": "Insert > Drop Cap", "note": "<strong>Drop Cap Options</strong> lets you type the number of lines."}
TIP_UNITS = tip("points or centimeters?", "Spacing before and after is in <strong>points</strong> (pt). Indents and tab stops are in <strong>centimeters</strong> (cm). Look at the unit in the task.")
TIP_LIST = tip("read the whole list step", "One step can ask for three things: the shape of the bullet, its place, and the space after the list. Tick each one.")
TIP_GAP = tip("space after a list", "A task can ask for no space between the items, but a space after the last item. Set the space after the list on the last item only.")
TIP_SAFE = tip("sort only the list", "If the title is selected too, it is sorted with the rest. Check it after every sort.")
SHOP = ["Clock Repair Day", "Bring one clock, and we will look at it for free. Our experts are here from ten to four, and the workshop cat is here all day.", "Please wind your clock before you come. A clock that is not wound cannot tell us what is wrong with it."]
WORDS_ = ["Pendulum\tA weight on a rod that swings from side to side. It keeps the clock at the same speed.", "Escapement\tThe part that makes the sound tick, tock. It lets the wheels turn a little at a time.", "Sundial\tA clock with no wheels at all. The shadow of a stick shows the time, but only when the sun shines."]
LIST = ["Toy boats", "Paper hats", "Lamp oil", "Old bells", "Brass keys"]


def lessons():
    out = []
    out.append(lesson(
        "exact-spacing", "Exact Spacing in the Paragraph Box", "Set the space before, after and between lines with exact numbers.",
        learn("Open the Paragraph box",
              "<p>The menu for line spacing has only a few numbers. For all the others, open the <strong>Paragraph</strong> box.</p><!--term-->"
              "<ol><li>Click in the second paragraph.</li><li>Click <strong>Paragraph box</strong>.</li><li>Type <strong>15</strong> at <strong>Before</strong>, <strong>9</strong> at <strong>After</strong> and <strong>1.3</strong> at <strong>Multiple, at</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Dialog launcher")], image=img("paragraph-box"), doc=doc(*SHOP, tools=PT),
              after="<p>You can type any number, also one that is not in a list.</p>", word=PBOX, cheat=cheat(("Paragraph box", "Exact spacing, indents and alignment"), ("Multiple, at 1.3", "A line spacing of your own"))),
        quiz("A task says: set the line spacing to 1.25 lines. What do you choose in the Paragraph box?", ["Multiple, at 1.25", "Exactly, at 1.25", "After, 1.25 pt", "Double"], "Exactly 1.25 pt would make the lines disappear, because it is much smaller than the letters."),
        learn("Three paragraphs at once",
              "<p>Select more than one paragraph, and the box changes them all.</p><ol><li>Press <kbd>Ctrl</kbd> + <kbd>A</kbd> on the page, or click <strong>Select All</strong>.</li><li>Open the <strong>Paragraph box</strong>. Set <strong>Alignment</strong> to <strong>Justified</strong> and <strong>After</strong> to <strong>14</strong>.</li></ol>",
              doc=doc(*SHOP, tools=PT), after="<p>In an exam task, spacing usually belongs in a style. Use the Paragraph box when the task names one paragraph, such as the one after a table.</p>", word=TIP_UNITS, remember=REM[1]),
        predict("Paragraph 1 has 6 pt after. Paragraph 2 has 10 pt before. How much space does Word put between them?", ["16 pt", "10 pt", "6 pt", "4 pt"], "In a normal Word document, the two are added: 6 + 10 = 16."),
        fill("Complete the sentences.", ["The small arrow in a group is", "the [[dialog launcher]].", "Spacing before and after is in", "[[points]]."], ["centimeters", "ruler"], "Indents and tab stops are in centimeters."),
        task("Find the mistake: Exactly the wrong numbers",
             "<p>The task asked for this on <strong>all three</strong> paragraphs: <strong>0 pt before</strong>, <strong>6 pt after</strong>, line spacing <strong>1.25</strong>. Somebody mixed up the numbers.</p>",
             (d := doc(p(SHOP[0], "ls:1.25 sb:6 sa:0"), p(SHOP[1], "ls:1.5 sb:6 sa:0"), p(SHOP[2], "ls:1.25 sa:6"), tools=PT)), "Click Select All, then open the Paragraph box and type the three numbers.",
             [PARA("All paragraphs have 0 pt before and 6 pt after", "Select it and use the Paragraph box.", *[x[:20] for x in SHOP], before=0, after=6), PARA("The line spacing is 1.25", "Type 1.25 at Multiple.", *[x[:20] for x in SHOP], line=1.25)],
             Sol(d).form("*", "Click Select All. Paragraph box: Before 0, After 6, Multiple at 1.25. Click OK.", ls="1.25", sb=None, sa="6")),
        task("Your turn: three different paragraphs",
             "<ol><li>First line: <strong>centered</strong>, <strong>18 pt after</strong>.</li><li>Second paragraph: <strong>justified</strong>, line spacing <strong>1.4</strong>, <strong>10 pt after</strong>.</li><li>Third paragraph: <strong>justified</strong>, line spacing <strong>1.4</strong>, <strong>22 pt before</strong>.</li></ol>",
             (d := doc(*SHOP, tools=PT)), "Click in each paragraph and open the box. Do one paragraph at a time.",
             [PARA("The first line is centered, with 18 pt after", "Use the Paragraph box.", SHOP[0], align="center", after=18), PARA("The second paragraph is right", "Use the Paragraph box.", SHOP[1][:20], align="justify", line=1.4, after=10), PARA("The third paragraph is right", "Use the Paragraph box.", SHOP[2][:20], align="justify", line=1.4, before=22)],
             Sol(d).form(SHOP[0], "First line. Paragraph box: Centered, After 18.", al="center", sa="18").form(SHOP[1][:20], "Second paragraph. Paragraph box: Justified, Multiple at 1.4, After 10.", al="justify", ls="1.4", sa="10").form(SHOP[2][:20], "Third paragraph. Paragraph box: Justified, Multiple at 1.4, Before 22.", al="justify", ls="1.4", sb="22")),
    ))

    out.append(lesson(
        "indented-and-hanging-paragraphs", "Indented and Hanging Paragraphs", "Move a paragraph in, or only its first line, or all the lines but the first.",
        learn("Three kinds of indents",
              "<p>Compare the three pictures. Which lines move?</p><!--term-->"
              "<ol><li>Click in the second paragraph and open the <strong>Paragraph box</strong>.</li><li>Type <strong>2</strong> at <strong>Left</strong> and <strong>2</strong> at <strong>Right</strong>. Click <strong>OK</strong>.</li><li>Now click in the third paragraph. Choose <strong>First line</strong> at <strong>Special</strong> and type <strong>1</strong> at <strong>By</strong>.</li></ol>",
              terms=[term("Special")], image=img("three-indents"), doc=doc(*SHOP, tools=PT), after="<p>An indented paragraph is good for a quotation. A first line indent is common in novels.</p>", word=PBOX, cheat=cheat(("Special: First line", "Only the first line moves in"), ("Left and Right", "The whole paragraph moves in"))),
        quiz("In a hanging paragraph, which line starts furthest to the left?", ["The first line", "The last line", "The second line", "All the lines start together"], "The other lines hang under the text of the first line."),
        learn("A list of words",
              "<p>A hanging indent is perfect for a list of words with their meanings. The word stands out at the left.</p><!--term-->"
              "<ol><li>Click <strong>Select All</strong> and open the <strong>Paragraph box</strong>.</li><li>Choose <strong>Hanging</strong> at <strong>Special</strong> and type <strong>3</strong> at <strong>By</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Hanging indent")], doc=doc(*WORDS_, tools=PT), after="<p>There is one <kbd>Tab</kbd> after each word. It jumps to the hanging indent by itself.</p>", word=HANG, cheat=cheat(("Special: Hanging", "All lines but the first move in")), remember=REM[2]),
        predict("A paragraph has a hanging indent of 2 cm. You add ten more words at the end. Where do the new lines start?", ["2 cm from the left", "At the left margin", "4 cm from the left", "In the center"], "All the lines after the first one start at the hanging indent."),
        fill("Complete the sentences.", ["In a [[hanging]] paragraph, the", "first line stays at the left.", "You choose it in the list", "[[Special]]."], ["justified", "Spacing"], "First line is the other choice in the same list."),
        task("Find the mistake: spaces and Enter on every line",
             "<p>Somebody pressed <kbd>Enter</kbd> in the middle of the sentence and typed spaces to make it look like a hanging paragraph.</p><ol><li>Make it one paragraph again: delete the extra <kbd>Enter</kbd> and the spaces.</li><li>Give it a <strong>hanging</strong> indent of <strong>3 cm</strong>.</li></ol>",
             (d := doc("Pendulum\tA weight on a rod that swings from side", "                to side. It keeps the clock at the same speed.", tools=PT, marks=True)), "Click at the start of the second line. Delete the spaces, then press Backspace and type one space.",
             [HAS("swings from side to side", "It is one paragraph again", "Delete the Enter and the spaces between \u201cside\u201d and \u201cto side\u201d. Leave one space."), chk("paragraphs", "There is only one paragraph", "Your page has {got} paragraphs.", is_=1), PARA("It has a hanging indent of 3 cm", "Paragraph box: Special, Hanging, By 3.", "Pendulum", hanging=3, left=0)],
             (lambda s: (s.d.__setitem__("paras", [p(WORDS_[0], "hg:3")]), s.say("Delete the spaces. Press Backspace at the start of the second line, and type one space.", "Paragraph box: Special Hanging, By 3. Click OK."))[-1])(Sol(d))),
        task("Your turn: a quotation and a word list",
             "<ol><li>The paragraph that starts with <strong>Time is</strong>: <strong>1.5 cm</strong> left indent and <strong>1.5 cm</strong> right indent.</li><li>The paragraph that starts with <strong>My grandfather</strong>: a <strong>first line</strong> indent of <strong>0.8 cm</strong>.</li><li>The two words with their meanings: a <strong>hanging</strong> indent of <strong>2.5 cm</strong>.</li></ol>",
             (d := doc("My grandfather repaired clocks for fifty years. He worked at a small table by the window, because he needed the light more than the heat.", "Time is patient with people who are patient with clocks, he said, and then he looked for his glasses.", *WORDS_[1:], tools=PT)), "Select the last two paragraphs together.",
             [PARA("The quotation is indented 1.5 cm on both sides", "Paragraph box: Left and Right.", "Time is", left=1.5, right=1.5, first=0, hanging=0), PARA("The first paragraph has a first line indent of 0.8 cm", "Paragraph box: Special, First line.", "My grandfather", first=0.8, left=0), PARA("Both words have a hanging indent of 2.5 cm", "Paragraph box: Special, Hanging.", "Escapement", "Sundial", hanging=2.5, left=0)],
             Sol(d).form("Time is", "Click in the quotation. Paragraph box: Left 1.5, Right 1.5.", il="1.5", ir="1.5").form("My grandfather", "Click in the first paragraph. Special: First line, By 0.8.", fi="0.8").form(["Escapement", "Sundial"], "Select the last two paragraphs. Special: Hanging, By 2.5.", hg="2.5")),
    ))

    TIMES = ["Tour\tGuide\tPlaces", "Long hall\tImani\t24", "Tower\tTheo\t8", "Night of the bells\tLucas\t120"]
    out.append(lesson(
        "left-center-and-right-tab-stops", "Left, Center and Right Tab Stops", "Line up text in columns with exact tab stops.",
        learn("The Tabs box",
              "<p>In Word Basic you used one tab stop. Now you use several, each with its own alignment.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Select All</strong>, then <strong>Tabs</strong>.</li><li>Type <strong>7</strong>, choose <strong>Center</strong> and click <strong>Set</strong>.</li><li>Type <strong>12</strong>, choose <strong>Right</strong> and click <strong>Set</strong>. Then click <strong>Close</strong>.</li></ol>",
              terms=[term("Tabs box"), term("Tab stop alignment")], image=img("four-tab-stops"), doc=doc(*TIMES, tools=["tabs", "select"]),
              after="<p>The names are centered at 7 cm. The numbers end at 12 cm, so the last digits are under each other.</p>", word=TABW, cheat=cheat(("Tabs box", "Exact position and alignment of tab stops"), ("Right tab stop", "The text ends at the stop"))),
        quiz("You want a column of whole numbers with the last digits under each other. Which tab stop do you use?", ["Right", "Left", "Center", "No tab stop"], "At a right tab stop, the text ends at the stop."),
        learn("One Tab is enough",
              "<p>Some people press <kbd>Tab</kbd> two or three times, until it looks right. With a tab stop, one is enough.</p><ol><li>Click <strong>\u00b6</strong>. Every arrow is a Tab.</li><li>Take away the extra tabs in the second line: click before the name and press <kbd>Backspace</kbd>.</li><li>Select both lines and set a <strong>left</strong> tab stop at <strong>6</strong>.</li></ol>",
              doc=doc("Long hall\tImani", "Tower\t\t\tTheo", tools=["tabs", "select"], marks=True), after="<p>If a name gets longer, the columns still line up.</p>", word=tip("tabs or a table?", "Use tab stops when the task says tab stops or tabbed text. For a grid with lines around it, use a table."), remember=REM[3]),
        predict("A line has a center tab stop at 8 cm. After the Tab you type a long name. How does it move while you type?", ["To both sides of 8 cm", "Only to the right", "Only to the left", "Down to the next line"], "The middle of the text stays at the tab stop."),
        fill("Complete the sentences.", ["At a [[right]] tab stop, the", "text ends at the stop.", "Press Tab only [[once]] between", "two columns."], ["left", "twice"], "Set the tab stops after you select all the lines."),
        task("Find the mistake: only the first line",
             "<p>The tab stops were set in the first line only, and one of them has the wrong alignment.</p><p>Set these tab stops for <strong>all four lines</strong>: <strong>center at 7 cm</strong> and <strong>right at 13 cm</strong>.</p>",
             (d := doc(p(TIMES[0], "tb:l7|r13"), *TIMES[1:], tools=["tabs", "select"])), "Click Select All and open Tabs. Set 7 again with Center: it takes the place of the old one.",
             [PARA("All four lines have a center tab stop at 7 cm and a right one at 13 cm", "Select all the lines and use Tabs.", *[t.split("\t")[0] for t in TIMES], tabs=[["c", 7], ["r", 13]])], Sol(d).form("*", "Click Select All. Tabs: 7, Center, Set. Then 13, Right, Set.", tb="c7|r13")),
        task("Your turn: a program for the evening",
             "<p>Line up this program.</p><ol><li>Put one <kbd>Tab</kbd> between the time, the event and the room, in place of the comma and the space.</li><li>Set these tab stops for all three lines: <strong>left at 3 cm</strong> and <strong>right at 15 cm</strong>.</li></ol>",
             (d := doc("19:00, Doors open, Hall", "19:30, First bells, Tower", "20:15, Hot chocolate, Ticket office", tools=["tabs", "select"], marks=True)), "Select a comma and the space after it, then press Tab. There are six places.",
             [LACKS(",", "There are no commas left", "Put a Tab in place of each comma."), chk("paragraph", "There are two tabs in each line", "{got}.", is_={"tabs": 2}), PARA("The tab stops are left at 3 cm and right at 15 cm", "Select all the lines and use Tabs.", "19:00", "19:30", "20:15", tabs=[["l", 3], ["r", 15]]), chk("no_extra_spaces", "There are no spaces beside the tabs", "There are {got} extra spaces.")],
             (lambda s: (s.d.__setitem__("paras", [p(q.replace(", ", "\t"), "tb:l3|r15") for q in s.d["paras"]]), s.say("Select each comma with the space after it and press Tab.", "Select All. Tabs: 3, Left, Set. Then 15, Right, Set."))[-1])(Sol(d))),
    ))

    PRICE = ["Map of the museum\t2.50", "Brass pocket clock\t114.75", "Pencil\t0.8", "Clock oil\t12.05"]
    out.append(lesson(
        "decimal-tab-stops", "Decimal Tab Stops", "Line up prices and other numbers at the decimal point.",
        learn("The points under each other",
              "<p>Look at these prices. It is hard to see which one is the biggest.</p><!--term-->"
              "<ol><li>Click <strong>Select All</strong>, then <strong>Tabs</strong>.</li><li>Type <strong>9</strong>, choose <strong>Decimal</strong> and click <strong>Set</strong>. Click <strong>Close</strong>.</li></ol>",
              terms=[term("Decimal tab stop")], image=img("four-tab-stops"), doc=doc(*PRICE, tools=["tabs", "select"]), after="<p>Now all the points are at 9 cm. The long number sticks out to the left, so you see at once that it is the biggest.</p>", word=TABW, cheat=cheat(("Decimal tab stop", "The points are under each other"))),
        quiz("The numbers are 3.5, 12.25 and 100.75. Which tab stop lines them up best?", ["Decimal", "Left", "Center", "Right"], "A right tab stop would put 3.5 one digit too far to the right."),
        learn("Numbers with no point",
              "<p>What happens to a whole number at a decimal tab stop?</p><ol><li>Click at the end of the last line and press <kbd>Enter</kbd>.</li><li>Type <strong>Postcard</strong>, press <kbd>Tab</kbd> and type <strong>3</strong>.</li><li>Now type <strong>.25</strong> after the 3.</li></ol>",
              doc=doc(*[p(t, "tb:d9") for t in PRICE], tools=["tabs", "select"]), after="<p>The 3 ends at the stop, because its decimal point would come after it.</p>", word=tip("say what you see", "If a task says line up the numbers at the decimal point, it means a decimal tab stop. Moving the numbers with spaces earns nothing."), remember=REM[4]),
        predict("A decimal tab stop is at 10 cm. You type 45.99. Where is the 4?", ["To the left of 10 cm", "To the right of 10 cm", "Exactly at 10 cm", "At the left margin"], "The point is at 10 cm, so the digits before it are to its left."),
        fill("Complete the sentences.", ["A [[decimal]] tab stop lines up", "the points.", "A whole number [[ends]] at the", "stop."], ["center", "starts"], "It works for prices, times and weights."),
        task("Find the mistake: the wrong kind of stop",
             "<p>These prices are at a <strong>right</strong> tab stop, and the points are not under each other.</p><p>Change it: a <strong>decimal</strong> tab stop at <strong>8 cm</strong>, and no other tab stop.</p>",
             (d := doc(*[p(t, "tb:r8|l11") for t in PRICE], tools=["tabs", "select"])), "Select All, then Tabs. Click Clear All first.", [PARA("Every line has only a decimal tab stop at 8 cm", "Select all the lines. Use Clear All, then Set.", *[t.split("\t")[0] for t in PRICE], tabs=[["d", 8]])], Sol(d).form("*", "Select All. Tabs: Clear All. Then 8, Decimal, Set.", tb="d8")),
        task("Your turn: a price list with three columns",
             "<p>Set the tab stops for <strong>all four</strong> lines: the color <strong>centered at 6.5 cm</strong>, and the price at a <strong>decimal</strong> tab stop at <strong>12 cm</strong>. Then make the space after each line <strong>3 pt</strong>.</p>",
             (d := doc("Boat\tColor\tPrice", "Small paper boat\tred\t0.75", "Big paper boat\tblue\t1.2", "Captain's hat\twhite and gold\t10.05", tools=["tabs", *PT])), "Select All. Use Tabs twice, then the Paragraph box.",
             [PARA("The tab stops are center at 6.5 cm and decimal at 12 cm", "Select all the lines and use Tabs.", "Boat", "Small", "Big", "Captain", tabs=[["c", 6.5], ["d", 12]]), PARA("There are 3 pt after each line", "Use the Paragraph box.", "Boat", "Small", "Big", "Captain", after=3)],
             Sol(d).form("*", "Select All. Tabs: 6.5, Center, Set. Then 12, Decimal, Set.", tb="c6.5|d12").form("*", "Paragraph box: After 3.", sa="3")),
    ))

    out.append(lesson(
        "bullets-with-exact-indents", "Bullets: Shape and Exact Indent", "Choose the shape of the bullet and type its exact place.",
        learn("Choose the shape",
              "<p>A click on <strong>Bullets</strong> makes a round bullet. Tasks often ask for another shape.</p><!--term-->"
              "<ol><li>Select the five short lines.</li><li>Click <strong>Bullets</strong> and choose the <strong>square</strong> one.</li><li>Try the <strong>arrow</strong> and the <strong>tick</strong> too.</li></ol>",
              terms=[term("Bullet library")], doc=doc("For sale at the museum:", *LIST, tools=["bullets", "select"]), after="<p>The whole list has the same shape. A list with two shapes looks like a mistake.</p>", word=BULW, cheat=cheat(("Bullets (arrow)", "Shows the bullet shapes"))),
        quiz("A task says: use square bullets. Your list has round ones. What do you do?", ["Select the list and choose the square in the library", "Type a square in front of each line", "Make the round bullets bold", "Put the list in a table"], "Select all the items first, so that they all change."),
        learn("The exact place",
              "<p>An exam task may say: <em>the bullet is 1.5 cm from the left margin</em>.</p><!--term-->"
              "<ol><li>Click in the list and select all five items.</li><li>Click <strong>Adjust List Indents</strong>.</li><li>Type <strong>1.5</strong> at <strong>Bullet position</strong> and <strong>2.5</strong> at <strong>Text indent</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Adjust List Indents")], image=img("bullet-position"), doc=doc("For sale at the museum:", *[p(t, "li:bullet") for t in LIST], tools=["bullets", "select"]), after="<p>In real Word, this box changes the whole list, even if you click in only one item.</p>", word=TIP_LIST, cheat=cheat(("Adjust List Indents", "Exact place of the bullet and the text")), remember=REM[5]),
        predict("The bullet position is 1 cm and the text indent is 1.6 cm. An item is two lines long. Where does its second line start?", ["At 1.6 cm", "At 1 cm", "At the margin", "At 2.6 cm"], "All the text of the item lines up at the text indent."),
        fill("Complete the sentences.", ["The shapes are in the", "[[bullet library]].", "For the exact place, use", "Adjust List [[Indents]]."], ["Breaks", "Sort"], "Do not move a bullet with spaces."),
        task("Find the mistake: a mixed list",
             "<p>This list should have <strong>square</strong> bullets, and all the bullets should be at <strong>1 cm</strong> with the text at <strong>1.75 cm</strong>. Look at the five items.</p>",
             (d := doc("For sale at the museum:", p(LIST[0], "li:bullet bu:square bp:1 tp:1.75"), p(LIST[1], "li:bullet bp:1 tp:1.75"), p(LIST[2], "li:bullet bu:square bp:2 tp:2.75"), "- " + LIST[3], p(LIST[4], "li:bullet bu:square bp:1 tp:1.75"), tools=["bullets", "select"])), "One item has a typed hyphen. Delete it with its space. Then select all five items.",
             [LACKS("- Old", "There is no typed hyphen", "Delete the hyphen and the space in front of Old bells."), PARA("All five items have a square bullet", "Select the list and choose the square.", *LIST, bullet="square"), PARA("The bullets are at 1 cm and the text at 1.75 cm", "Select the list and use Adjust List Indents.", *LIST, bullet_at=1, text_at=1.75), PARA("The first line is not in the list", "Click in it and choose None.", "For sale", bullet="")],
             (lambda s: (s.setp(4, t=LIST[3]), s.say("Delete the hyphen and the space in front of Old bells."), s.form(LIST, "Select the five items. Bullets: square. Adjust List Indents: 1 and 1.75.", li="bullet", bu="square", bp="1", tp="1.75"))[-1])(Sol(d))),
        task("Your turn: an exam-style list step",
             "<p>Format the five things as a bulleted list:</p><ul><li><strong>arrow</strong> bullets</li><li>the bullet at <strong>1.5 cm</strong> and the text at <strong>2.2 cm</strong></li><li><strong>0 pt</strong> after each item, but <strong>12 pt</strong> after the <strong>last</strong> item</li></ul>",
             (d := doc("You can buy these things:", *LIST, "We close the shop at four.", tools=["bullets", *PT])), "Select the five items for the first three settings. Then click in Brass keys and set 12 pt after.",
             [PARA("All five items have an arrow bullet", "Select the list and choose the arrow.", *LIST, bullet="arrow"), PARA("The bullets are at 1.5 cm and the text at 2.2 cm", "Use Adjust List Indents.", *LIST, bullet_at=1.5, text_at=2.2), PARA("The first four items have 0 pt after", "Use the Paragraph box.", *LIST[:4], after=0), PARA("The last item has 12 pt after", "Click in it and use the Paragraph box.", LIST[4], after=12), PARA("The other lines are not in the list", "Choose None.", "You can", "We close", bullet="")],
             Sol(d).form(LIST, "Select the five items. Bullets: arrow. Adjust List Indents: 1.5 and 2.2. Paragraph box: After 0.", li="bullet", bu="arrow", bp="1.5", tp="2.2", sa="0").form(LIST[4], "Click in Brass keys. Paragraph box: After 12.", sa="12"), word=TIP_GAP),
    ))

    STEPS = ["Fold the paper in half", "Fold the corners to the middle", "Fold the edges up", "Pull the sides apart"]
    RULES = ["Before the race", "Check that your boat floats", "Write your name on it", "On the day", "Be at the lake at nine", "Bring dry socks"]
    out.append(lesson(
        "numbered-lists-abc-and-roman", "Numbered Lists: a, b, c and i, ii, iii", "Choose how a list counts, and make a sub-list with its own numbers.",
        learn("Not only 1, 2, 3",
              "<p>A list can count with letters or with Roman numbers.</p><!--term-->"
              "<ol><li>Select the four lines.</li><li>Click <strong>Numbering</strong> and choose <strong>a, b, c</strong>.</li><li>Now choose <strong>i, ii, iii</strong>.</li></ol>",
              terms=[term("Number format")], image=img("number-formats"), doc=doc(*STEPS, tools=["bullets", "select"]), after="<p>Roman numbers: i is 1, v is 5 and x is 10. So iv is 4 and ix is 9.</p>", word=NUMW, cheat=cheat(("Numbering (arrow)", "1, 2, 3 or a, b, c or i, ii, iii"))),
        quiz("When is a numbered list better than a bulleted list?", ["When the order matters", "When the items are short", "When there are only two items", "When the text is bold"], "The steps for folding a boat must be in the right order."),
        learn("A list in a list",
              "<p>Rules often have parts: 1, then a and b under it.</p><ol><li>Click in <strong>Check that your boat floats</strong> and click <strong>Increase Indent</strong>.</li><li>Do the same for the next line, and for the last two lines.</li></ol>",
              doc=doc(*[p(t, "li:number nu:123") for t in RULES], tools=["bullets", "indent", "select"]), after="<p>The sub-list counts a, b, and starts again at a under the next number.</p>", word=tip("match the sample", "If the question paper shows a list, look closely: is it 1. or 1) or (1)? Is the sub-list a, b or i, ii?"), cheat=cheat(("Increase Indent", "Makes a sub-list")), remember=REM[6]),
        predict("A list counts a, b, c, d. You delete the second item. How do the others count?", ["a, b, c", "a, c, d", "b, c, d", "1, 2, 3"], "Word counts again after every change."),
        fill("Complete the sentences.", ["The Roman number for 4 is", "[[iv]].", "To make a sub-list, click", "[[Increase Indent]]."], ["vi", "Sort"], "The number vi is 6."),
        task("Find the mistake: typed letters",
             "<p>Somebody typed the letters by hand. Then a step was missing, and now the letters are wrong.</p><ol><li>Delete the typed letters.</li><li>Make a real list that counts <strong>a, b, c</strong> with a full stop.</li></ol>",
             (d := doc("a. " + STEPS[0], "b. " + STEPS[1], "b. " + STEPS[2], "d. " + STEPS[3], tools=["bullets", "select"])), "Delete the letter, the full stop and the space in each line. Then select the four lines.",
             [LACKS("b. Fold", "The typed letters are gone", "Delete the letters that somebody typed."), PARA("The four steps count a, b, c, d", "Select the lines. Use Numbering, a, b, c.", *STEPS, number="abc")],
             (lambda s: (s.d.__setitem__("paras", [p(t, "li:number nu:abc") for t in STEPS]), s.say("Delete the typed letter, full stop and space in each line.", "Select the four lines. Numbering: a, b, c."))[-1])(Sol(d))),
        task("Your turn: rules for the race",
             "<ol><li>Make a numbered list of all six lines that counts <strong>I, II, III</strong> in capital Roman numbers.</li><li>Put the two lines under <strong>Before the race</strong> and the two lines under <strong>On the day</strong> in a <strong>sub-list</strong>.</li><li>The sub-list counts <strong>i, ii, iii</strong>.</li></ol>",
             (d := doc(*RULES, tools=["bullets", "indent", "select"])), "First number all the lines. Then use Increase Indent for the four lines of the sub-lists. Select each pair and choose i, ii, iii.",
             [PARA("The two main lines count I, II", "Use Numbering, I, II, III.", RULES[0], RULES[3], number="III", level=1), PARA("The other lines are in a sub-list", "Use Increase Indent.", RULES[1], RULES[2], RULES[4], RULES[5], level=2), PARA("The sub-list counts i, ii", "Select the pair. Use Numbering, i, ii, iii.", RULES[1], RULES[2], RULES[4], RULES[5], number="iii")],
             Sol(d).form("*", "Select All. Numbering: I, II, III.", li="number", nu="III").form([RULES[1], RULES[2], RULES[4], RULES[5]], "Select each pair. Increase Indent. Then Numbering: i, ii, iii.", lv="1", nu="iii")),
    ))

    CITY = ["Oslo", "Lima", "Cairo", "Tokyo", "Accra", "Dublin"]
    STORY = "On a cold night in March, the tower clock struck thirteen. The baker heard it first, because he was awake already. He put down his bread, opened the window and counted again. Then he put on his coat and went to look for the clock keeper."
    out.append(lesson(
        "sort-a-list-and-add-a-drop-cap", "Sort a List and Add a Drop Cap", "Put lines in order, and start a story with a big letter.",
        learn("A to Z in one click",
              "<p>Never sort a list by hand. It is slow, and it is easy to lose a line.</p><!--term--><!--term--><!--term-->"
              "<ol><li>Select the six cities, but not the first line.</li><li>Click <strong>Sort</strong>. Leave <strong>Text</strong> and <strong>Ascending</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Sort"), term("Ascending"), term("Descending")], image=img("sort-and-drop-cap"), doc=doc("Our visitors came from:", *[p(c, "li:bullet") for c in CITY], tools=["sort", "bullets", "select"]),
              after="<p>Accra is first and Tokyo is last. The bullets stayed in place.</p>", word=SORTW, cheat=cheat(("Sort", "Puts lines in order"), ("Ascending", "A to Z, small to big"))),
        quiz("You sort 9, 100 and 25 as Text, not as Number. Which one comes first?", ["100", "9", "25", "They stay in the same order"], "Text is sorted letter by letter, and 1 comes before 2 and 9. For numbers, choose the type Number."),
        learn("A big first letter",
              "<p>Magazines and old books often start a story with a very big letter.</p><!--term-->"
              "<ol><li>Click in the story.</li><li>Click <strong>Drop Cap</strong> &gt; <strong>Dropped, 3 lines</strong>.</li></ol>",
              terms=[term("Drop cap")], doc=doc("The Thirteenth Bell", STORY, tools=["dropcap", "select"]), after="<p>Use a drop cap once, at the start. One on every paragraph is hard to read.</p>", word={**DROPW}, cheat=cheat(("Insert > Drop Cap", "A big first letter")), remember=REM[7]),
        predict("You sort the years 1998, 2004, 1987 and 2020 in descending order. Which year comes first?", ["2020", "1987", "1998", "2004"], "Descending goes from the biggest to the smallest."),
        fill("Complete the sentences.", ["A to Z is [[ascending]] order.", "A big first letter is called a", "[[drop cap]]."], ["descending", "header"], "Z to A is descending order."),
        task("Find the mistake: the title was sorted too",
             "<p>Somebody selected everything and clicked Sort. Now the title is in the middle of the list.</p><p>Put <strong>Our visitors came from:</strong> back at the top. The cities stay in <strong>ascending</strong> order.</p>",
             (d := doc(*sorted([*CITY, "Our visitors came from:"]), tools=["sort", "select", "clip"])), "Select the whole title line and cut it. Click at the start of the first city, press Enter, go up and paste.",
             [ORDER("The title is first and the cities are in order", "Move the title to the top. Sort only the cities.", "Our visitors", *sorted(CITY)), chk("paragraphs", "There are seven lines", "Your page has {got} lines.", is_=7), NO_BLANK],
             (lambda s: (s.d.__setitem__("paras", ["Our visitors came from:", *sorted(CITY)]), s.say("Cut the title line and paste it at the top.", "Check that the cities are in the order A to Z."))[-1])(Sol(d))),
        task("Your turn: sort and drop",
             "<ol><li>Sort the five lines with the scores in <strong>descending</strong> order. Use the type <strong>Number</strong>, so that the best score is first.</li><li>Give the paragraph that starts with <strong>On a cold</strong> a drop cap of <strong>2 lines</strong>.</li></ol>",
             (d := doc("The Thirteenth Bell", STORY, "Best scores in the clock quiz:", "95 Mira", "8 Theo", "120 Lucas", "42 Anna", "77 Omar", tools=["sort", "dropcap", "select"])), "Select only the five lines with numbers.",
             [ORDER("The best score is first", "Select the five lines. Sort: Number, Descending.", "Best scores", "120", "95", "77", "42", "8"), PARA("The story has a drop cap of 2 lines", "Use Drop Cap, Dropped, 2 lines.", "On a cold", dropcap=2), PARA("No other line has a drop cap", "Choose None.", "The Thirteenth", "Best scores", dropcap=0)],
             (lambda s: (s.d["paras"].__setitem__(slice(3, 8), ["120 Lucas", "95 Mira", "77 Omar", "42 Anna", "8 Theo"]), s.say("Select the five lines. Sort: Number, Descending."), s.form("On a cold", "Click in the story. Drop Cap: Dropped, 2 lines.", dc="2"))[-1])(Sol(d))),
    ))

    RACE = ["Paper Boat Race", "Every June, a hundred paper boats race across Mill Lake. The boats are small, but the captains are very serious. Last year the winner was a boat made from a pizza box.",
            "What you need", "Strong paper", "A pencil", "Dry socks", "Candle wax", "Prices", "Entry for one boat\t2.50", "Entry for a family\t8.25", "Captain's hat\t11.5",
            "Rules", "Before the race", "Check that your boat floats", "Write your name on it", "On the day", "Be at the lake at nine", "Do not swim after your boat",
            "Good luck\tNobody goes home without a prize. The smallest boat, the strangest boat and the boat that sinks first all win something."]
    NEED, PRI, MAIN, SUB = RACE[3:7], RACE[8:11], [RACE[12], RACE[15]], [RACE[13], RACE[14], RACE[16], RACE[17]]
    out.append(lesson(
        "section-4-quiz-and-exam-task", "Section 4 Quiz and Exam Task", "Check what you know, then finish the leaflet for a paper boat race.",
        learn("What you can do now", "<p>You have finished the first seven lessons. Now you can:</p><ul><li>set exact spacing in the Paragraph box</li><li>make indented and hanging paragraphs</li><li>set left, center, right and decimal tab stops</li><li>choose the shape and the exact place of bullets</li><li>make lists that count a, b, c or i, ii, iii</li><li>sort a list and add a drop cap</li></ul><p>This lesson has a short quiz and an exam-style task.</p>"),
        quiz("Which box has Before, After and Special?", ["The Paragraph box", "The Tabs box", "The Columns box", "The Save As box"], "Open it with the small arrow in the corner of the Paragraph group."),
        true_false("In a hanging paragraph, the first line moves in and the others stay at the margin.", False, "False. That is a first line indent. In a hanging paragraph, the first line stays."),
        quiz("Prices should line up at the point. Which tab stop is right?", ["Decimal", "Center", "Left", "Right"], "It puts every decimal point at the same place."),
        quiz("The bullet is 1 cm from the margin and the text is 1.8 cm from the margin. Where do you type 1.8?", ["Text indent", "Bullet position", "Spacing after", "Right indent"], "Both numbers count from the left margin."),
        true_false("The Roman number ix is 9.", True, "True. One less than ten: ix."),
        quiz("What is descending order for names?", ["Z to A", "A to Z", "The shortest name first", "The longest name first"], "Ascending is A to Z."),
        quiz("How do you make a sub-list in a numbered list?", ["Increase Indent", "Sort", "Drop Cap", "Clear All"], "In Word, the Tab key does it too, at the start of the item."),
        fill("Complete the sentences.", ["Type exact tab stops in the", "[[Tabs]] box.", "A big letter over some lines", "is a [[drop cap]]."], ["Breaks", "bullet"], "Select all the lines before you set tab stops."),
        task("Exam task: Paper Boat Race",
             "<p>Finish this leaflet for a race with paper boats.</p><ol><li>The title: font <strong>Georgia</strong>, <strong>26 pt</strong>. In the first paragraph, make the words <strong>very serious</strong> <strong>bold and italic</strong>. <em>(2 marks)</em></li><li>The paragraph that starts with <strong>Every June</strong>: a drop cap of <strong>3 lines</strong>. <em>(1 mark)</em></li><li>Sort the four things under <strong>What you need</strong> in <strong>ascending</strong> order. <em>(1 mark)</em></li><li>Make them a list with <strong>square</strong> bullets. The bullets are at <strong>1 cm</strong> and the text at <strong>1.8 cm</strong>. <em>(2 marks)</em></li>"
             "<li>The three lines under <strong>Prices</strong>: a <strong>decimal</strong> tab stop at <strong>9 cm</strong>. <em>(1 mark)</em></li><li>The six lines under <strong>Rules</strong>: a numbered list that counts <strong>1, 2, 3</strong>. The two lines under <strong>Before the race</strong> and under <strong>On the day</strong> are a sub-list that counts <strong>a, b, c</strong>. <em>(3 marks)</em></li><li>The last paragraph: a <strong>hanging</strong> indent of <strong>2.5 cm</strong> and <strong>12 pt before</strong>. <em>(2 marks)</em></li><li>Save the document as <strong>BOATRACE</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := doc(p(RACE[0], "", "b s:22"), RACE[1], *[p(t, "", "b") if t in ("What you need", "Prices", "Rules") else t for t in RACE[2:]], tools=["biu", "font", "bullets", "indent", "tabs", "para", "sort", "dropcap", "select", "save"], save={"folders": FOLDERS, "name": "Document1"})),
             "Select only the lines that each step names. Sort first, then add the bullets. Save last.",
             [chk("format", "The title is Georgia, 26 pt", "The title is {got}.", para=1, is_={"font": "Georgia", "size": 26}), chk("format", "\u201cvery serious\u201d is bold and italic", "\u201cvery serious\u201d is {got}.", words="very serious", is_={"bold": True, "italic": True}),
              PARA("The first paragraph has a drop cap of 3 lines", "Use Drop Cap.", "Every June", dropcap=3), ORDER("The four things are in ascending order", "Select the four lines and use Sort.", "What you need", *sorted(NEED), "Prices"), PARA("They have square bullets", "Select the list and choose the square.", *NEED, bullet="square"), PARA("The bullets are at 1 cm and the text at 1.8 cm", "Use Adjust List Indents.", *NEED, bullet_at=1, text_at=1.8),
              PARA("The prices have a decimal tab stop at 9 cm", "Select the three lines and use Tabs.", *[t[:12] for t in PRI], tabs=[["d", 9]]), PARA("The two main rules count 1, 2", "Use Numbering.", *MAIN, number="123", level=1), PARA("The other rules are a sub-list that counts a, b", "Use Increase Indent.", *SUB, number="abc", level=2),
              PARA("The last paragraph has a hanging indent of 2.5 cm and 12 pt before", "Use the Paragraph box.", "Good luck", hanging=2.5, before=12), PARA("The headings are not in a list", "Choose None.", "What you need", "Prices", "Rules", bullet="", number=""), SAVED("BOATRACE")],
             (lambda s: (s.look("Paper Boat Race", "f:georgia s:26", "Select the title. Georgia, 26."), s.look("very serious", "b i", "Select very serious. Click Bold and Italic."), s.form("Every June", "Click in the first paragraph. Drop Cap: Dropped, 3 lines.", dc="3"), s.d["paras"].__setitem__(slice(3, 7), sorted(NEED)), s.say("Select the four things. Sort: Text, Ascending."), s.form(NEED, "Bullets: square. Adjust List Indents: 1 and 1.8.", li="bullet", bu="square", bp="1", tp="1.8"), s.form([t[:12] for t in PRI], "Select the three prices. Tabs: 9, Decimal, Set.", tb="d9"),
                         s.form(MAIN, "Select the six rules. Numbering: 1, 2, 3 with a full stop.", li="number", nu="123"), s.form(SUB, "Select each pair under a rule. Increase Indent, then Numbering: a, b, c.", li="number", nu="abc", lv="1"), s.form("Good luck", "Click in the last paragraph. Paragraph box: Hanging, By 2.5, Before 12.", hg="2.5", sb="12"), s.save("BOATRACE"))[-1])(Sol(d)), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the eight steps of the exam task above.</li><li>Click <strong>\u00b6</strong> and check that there is only one tab in each line.</li></ol>", practice=True, after="<p>Compare your document with the model answer. Click in each part and look at its settings.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(4, lessons())
