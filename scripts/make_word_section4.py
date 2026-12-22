"""Builds content/word-course/section-4.json (Word Basic, Section 4 Paragraphs and Lists). Run: python3 scripts/make_word_section4.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes4.py. Practice files: scripts/make_word_practice.py 4.

Checked on 22 Dec 2026 against Microsoft support: Keyboard shortcuts in Word, Windows and Mac (align, Ctrl + 1, 5, 2, Ctrl + M, Ctrl + Shift + M,
Ctrl + Shift + L), Adjust indents and spacing, Insert or add tab stops, Indent the first line of a paragraph (Tab), Create a bulleted or numbered
list (* or 1. and a space), Change List Level. Tab and Shift + Tab for sub-lists are on the page for Word for the web.
No shortcut is listed for Numbering, so the lesson teaches the button."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Align left": "Lines text up on the left side of the page.",
    "Center": "Puts text in the middle of the line.",
    "Align right": "Lines text up on the right side of the page.",
    "Justify": "Lines text up on both sides by making the gaps between words wider.",
    "Line spacing": "How far apart the lines in a paragraph are.",
    "Space before": "The gap above a paragraph.",
    "Space after": "The gap below a paragraph.",
    "Indent": "Moves a paragraph in from the side of the page.",
    "First line indent": "Moves in only the first line of a paragraph.",
    "Tab stop": "A place on the line where text jumps to when you press Tab.",
    "Bulleted list": "A list with a small mark, such as a dot, before each item.",
    "Numbered list": "A list with a number before each item. Word does the counting for you.",
    "Sub-list": "A list inside another list, moved in to the right.",
}
REM = {
    1: ["Press Ctrl + L for left, Ctrl + E for centre, Ctrl + R for right and Ctrl + J for justify.", "Do not use spaces to move text to the middle."],
    2: ["Use the same line spacing for all your main text."],
    3: ["Press Enter once at the end of a paragraph. Use space before or after to make a bigger gap."],
    4: ["Use an indent or the Tab key to move text in, not a row of spaces."],
    5: ["Use bullets when the order does not matter.", "Press Enter twice to end the list."],
    6: ["Use numbers when the order matters.", "Press Tab to start a sub-list. Press Shift + Tab to go back."],
}


def term(word):
    return {"word": word, "say": T[word]}


def pf(t, f, look=""):
    """A paragraph with a paragraph format, such as pf("Title", "al:center sa:12"). The formats are listed at the top of js/word-course.js."""
    return {"t": t, "f": f, **({"look": look} if look else {})}


def par(label, fail, para=None, paras=None, **is_):
    """A paragraph check: number para, or paras=[first, last], or the whole page."""
    return chk("paragraph", label, fail, **({"para": para} if para else {}), **({"paras": paras} if paras else {}), is_=is_)


NO_PAD = chk("no_space_padding", "No rows of spaces are used to move text", "{got} line(s) still have a row of spaces. Delete the spaces.")


def same_words(text):
    return chk("text", "The words have not changed", "Some words are different from the start. Your page says {got}.", is_=text)


# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
ALIGN = {"path": "Home > Align Left, Center, Align Right or Justify", "win": "Ctrl + L (left), Ctrl + E (centre), Ctrl + R (right), Ctrl + J (justify)",
         "mac": "Command + L, E, R or J", "note": "The buttons are in the Paragraph group. The cursor can be anywhere in the paragraph, so you do not have to select it."}
LINE = {"path": "Home > Line and Paragraph Spacing", "win": "Ctrl + 1 (single), Ctrl + 5 (1.5 lines), Ctrl + 2 (double)",
        "note": "Use the button on our page. In a browser, <kbd>Ctrl</kbd> + a number goes to another tab."}
SPACE = {"path": "Layout > Spacing > Before or After", "note": "Click the small arrows, or type a number and press <kbd>Enter</kbd>. The unit is points (pt), the same as for font size."}
INDENT = {"path": "Home > Increase Indent or Decrease Indent", "win": "Ctrl + M (move in), Ctrl + Shift + M (move back)", "mac": "Control + Shift + M (move in), Command + Shift + M (move back)",
          "note": "For a first line indent, click in front of the first word and press <kbd>Tab</kbd>."}
TABS = {"path": "Home > small arrow in the corner of the Paragraph group > Tabs", "note": "Type a place in the <strong>Tab stop position</strong> box, such as 8 cm. Click <strong>Set</strong>, then <strong>OK</strong>. "
        "Our page has a short list of places. In Word you can choose any place."}
BULLETS = {"path": "Home > Bullets", "win": "Ctrl + Shift + L", "mac": "Command + Shift + L", "note": "Click the small arrow beside the button to choose another mark, such as a square."}
NUMBERS = {"path": "Home > Numbering", "note": "You can also type <strong>1.</strong> and a space at the start of a line. Word then starts the list for you."}
SUB = {"path": "Home > Numbering (small arrow) > Change List Level", "win": "Tab (move in), Shift + Tab (move back out)", "note": "Click in front of the first letter of the item before you press <kbd>Tab</kbd>. <strong>Increase Indent</strong> does the same job."}


def lessons():
    out = []
    align, line, space, indent, tab, bullets = (["select", x] for x in ("align", "line", "space", "indent", "tab", "list"))
    numbers = ["select", "list", "indent"]
    H = "b s:16"
    STORM = "The storm began at noon. By two, the river had reached the bridge, and by four it had covered the road to the village."

    # ---------- Lesson 1 ----------
    out.append({
        "id": "align-text", "title": "Align Text",
        "summary": "Line text up on the left, in the centre, on the right or on both sides with one click.",
        "steps": [
            {"type": "learn", "title": "Left, centre or right",
             "html": "<p>To <strong>align</strong> text means to line it up. Most text lines up on the left.</p><!--term-->"
                     "<p>A title often looks good in the middle.</p><!--term--><p>In a letter, the date is sometimes on the right.</p><!--term-->"
                     "<p>Try it: click in <strong>Class picnic</strong> and click the <strong>Center</strong> button. Then click in the last line and click <strong>Align Right</strong>. Rest the mouse on a button to see its name.</p>",
             "terms": [term("Align left"), term("Center"), term("Align right")], "image": img("four-ways-to-align"),
             "doc": doc({"t": "Class picnic", "look": "b s:24"}, "Bring something to share.", "From the Year 8 council", tools=align),
             "after": "<p>You did not select anything. Alignment changes the <strong>whole paragraph</strong> the cursor is in.</p>",
             "word": ALIGN, "cheat": [{"code": "Ctrl + E", "say": "Centre (Mac: Command + E)"}, {"code": "Ctrl + L", "say": "Align left"}, {"code": "Ctrl + R", "say": "Align right"}]},
            {"type": "quiz", "ask": "You want to centre a title. What must you do before you click Center?",
             "options": ["Click anywhere in the title", "Press the space bar ten times", "Make the title bold", "Press Enter after every word"],
             "answer": 0, "explain": "Alignment works on the whole paragraph, so the cursor only has to be somewhere in the title."},
            {"type": "learn", "title": "Straight on both sides",
             "html": "<p>Newspapers and books often have text that is straight on both sides. That is <strong>justified</strong> text.</p><!--term-->"
                     "<p>Try it: click in the paragraph and click <strong>Justify</strong>. Look at the right side and at the gaps between the words.</p>",
             "terms": [term("Justify")], "image": img("how-justify-works"), "doc": doc(STORM, tools=align),
             "after": "<p>The last line stays short. In a narrow space the gaps can get very wide, so <strong>Align Left</strong> is often easier to read.</p>",
             "cheat": [{"code": "Ctrl + J", "say": "Justify: straight on both sides"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the word party. You press Ctrl + E. What happens?",
             "doc": doc("Garden party", "Saturday at three"),
             "options": ["Garden party moves to the middle", "Only the word party moves", "Both lines move to the middle", "The word party is deleted"],
             "answer": 0, "explain": "Ctrl + E centres the whole paragraph with the cursor in it. The second line is another paragraph, so it stays on the left."},
            {"type": "fill", "ask": "Which button makes this happen?",
             "code": ["Straight on both sides:", "[[Justify]]", "In the middle of the line:", "[[Center]]"],
             "extra": ["Bold", "Align Left"],
             "explain": "Justify makes both sides straight. Center puts each line in the middle."},
            {"type": "code", "title": "Find the mistake: a title pushed with spaces",
             "html": "<p>Somebody pressed the space bar again and again to move this title to the middle. On another page size it will be in the wrong place.</p>"
                     "<ul><li>Delete the spaces in front of <strong>Talent show</strong>.</li><li>Centre the title with the <strong>Center</strong> button.</li></ul>",
             "doc": doc({"t": "                Talent show", "look": "b s:20"}, "Sing, dance or tell a joke.", "Sign up at the office by Friday.", tools=align),
             "hint": "Click in front of the T and press Backspace until the title is at the left side. Then click Center.",
             "checks": [NO_PAD, chk("text", "The title is Talent show, with no spaces in front of it", "The title should be: Talent show. It is {got}. Check for a space in front of it.", para=1, is_="Talent show", exact=True),
                        chk("no_extra_spaces", "There are no extra spaces", "{got} extra space(s) are left. Delete them."),
                        par("The title is centred", "The title should be centred. It is {got}.", 1, align="center"),
                        par("The other lines are aligned left", "The other lines should be aligned left. {got}.", paras=[2, 3], align="left")],
             "solution": ["Talent show", "Sing, dance or tell a joke.", "Sign up at the office by Friday.", "[Format line 1: Bold, 20 pt]", "[Paragraph line 1: Center]"]},
            {"type": "code", "title": "Your turn: a page about a storm",
             "html": "<p>Line up each part of this report.</p><ul><li><strong>Centre</strong> the title.</li><li><strong>Justify</strong> the long paragraph.</li><li>Align the last line, with the name, to the <strong>right</strong>.</li></ul>",
             "doc": doc({"t": "The day of the storm", "look": "b s:20"}, STORM, "By Tomas Reed", tools=align),
             "hint": "Click in a line, then click its button. The buttons are in this order: left, centre, right, justify.",
             "checks": [par("The title is centred", "The title should be centred. It is {got}.", 1, align="center"), par("The long paragraph is justified", "The long paragraph should be justified. It is {got}.", 2, align="justify"),
                        par("The name is on the right", "The last line should be aligned right. It is {got}.", 3, align="right"), same_words(f"The day of the storm {STORM} By Tomas Reed")],
             "solution": ["The day of the storm", STORM, "By Tomas Reed", "[Paragraph line 1: Center]", "[Paragraph line 2: Justify]", "[Paragraph line 3: Align Right]"]},
        ]})

    # ---------- Lesson 2 ----------
    OWL = "Owls hunt at night. They can hear a mouse move under the leaves, even when they cannot see it."
    WING = "Their feathers have soft edges, so they fly almost without a sound."
    out.append({
        "id": "line-spacing", "title": "Line Spacing",
        "summary": "Give the lines of a paragraph more room, for one paragraph or for the whole document.",
        "steps": [
            {"type": "learn", "title": "Room between the lines",
             "html": "<p>Long text is tiring to read when the lines are too close together.</p><!--term-->"
                     "<p>Try it: click in the first paragraph. Click the <strong>Line and Paragraph Spacing</strong> button and choose <strong>2.0</strong>. Then try 1.0 and 1.5.</p>",
             "terms": [term("Line spacing")], "image": img("line-spacing"), "doc": doc(OWL, WING, tools=line),
             "after": "<p><strong>1.0</strong> is called single spacing and <strong>2.0</strong> is called double spacing.</p>",
             "word": LINE, "cheat": [{"code": "Line and Paragraph Spacing", "say": "Sets the room between the lines"}]},
            {"type": "quiz", "ask": "Your teacher wants to write notes between the lines of your printed essay. Which line spacing helps most?",
             "options": ["2.0", "1.0", "1.15", "1.5"],
             "answer": 0, "explain": "2.0 is double spacing. Of these four, it leaves the most room between the lines."},
            {"type": "learn", "title": "Change the whole page",
             "html": "<p>Line spacing changes only the paragraphs you have chosen. To change all of them, press <kbd>Ctrl</kbd> + <kbd>A</kbd> first.</p>"
                     "<p>Try it: press <kbd>Ctrl</kbd> + <kbd>A</kbd>, then choose <strong>1.5</strong>.</p>",
             "doc": doc(pf(OWL, "ls:1"), pf(WING, "ls:2.5"), "Owls cannot move their eyes, so they turn their heads instead.", tools=line),
             "after": "<p>Now all three paragraphs match, and the page looks tidy.</p>",
             "cheat": [{"code": "Ctrl + A, then 1.5", "say": "The same line spacing everywhere"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the second paragraph. Nothing is selected. You choose 2.0. What changes?",
             "doc": doc("Ants live in big groups called colonies.", "A colony has one queen or more, and many workers."),
             "options": ["Only the second paragraph", "Only the first paragraph", "Both paragraphs", "Only the line with the cursor"],
             "answer": 0, "explain": "With nothing selected, the change goes to the whole paragraph the cursor is in, and to no other."},
            {"type": "fill", "ask": "Complete the sentences about line spacing.",
             "code": ["Double spacing is [[2.0]].", "To change every paragraph,", "press Ctrl + [[A]] first."],
             "extra": ["1.0", "L"],
             "explain": "2.0 is double and 1.0 is single. Ctrl + A selects everything."},
            {"type": "code", "title": "Find the mistake: three different spacings",
             "html": "<p>Every paragraph in this text has a different line spacing. Give them <strong>all</strong> the line spacing <strong>1.5</strong>.</p>",
             "doc": doc(pf("The tram museum opens again on Sunday after a long winter break.", "ls:1"), pf("Visitors can ride a tram from 1912 and ring the bell at every stop.", "ls:3"), "Tickets are sold on the tram, so there is no need to book.", tools=line),
             "hint": "Press Ctrl + A to select the whole page, then choose 1.5.",
             "checks": [par("All the paragraphs have line spacing 1.5", "Every paragraph should have line spacing 1.5. {got}.", line=1.5), chk("paragraphs", "There are still three paragraphs", "There should be 3 paragraphs. Your page has {got}.", is_=3)],
             "solution": ["The tram museum opens again on Sunday after a long winter break.", "Visitors can ride a tram from 1912 and ring the bell at every stop.", "Tickets are sold on the tram, so there is no need to book.", "[Paragraph everything: 1.5 line spacing]"]},
            {"type": "code", "title": "Your turn: ready for comments",
             "html": "<p>This story is going to be printed, so a friend can write comments on it.</p><ul><li>Give the two story paragraphs <strong>2.0</strong> line spacing.</li><li>Leave the title as it is.</li></ul>",
             "doc": doc({"t": "The last lighthouse", "look": "b s:20"}, "Nobody had lit the lamp for thirty years. Then, one foggy night, Nadia saw it shine.", "She put on her boots, took her torch and ran down to the beach.", tools=line),
             "hint": "Drag across both story paragraphs, but not the title. Then choose 2.0.",
             "checks": [par("Both story paragraphs have line spacing 2.0", "Both story paragraphs should have line spacing 2.0. {got}.", paras=[2, 3], line=2), par("The title has not changed", "The title should keep line spacing 1.15. It has {got}.", 1, line=1.15)],
             "solution": ["The last lighthouse", "Nobody had lit the lamp for thirty years. Then, one foggy night, Nadia saw it shine.", "She put on her boots, took her torch and ran down to the beach.", "[Paragraph lines 2-3: 2.0 line spacing]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "space-before-and-after", "title": "Space Before and After",
        "summary": "Make gaps between paragraphs without empty lines, and keep each heading close to its text.",
        "steps": [
            {"type": "learn", "title": "A gap without empty lines",
             "html": "<p>Many people press <kbd>Enter</kbd> two or three times to make a gap. Word has a better way.</p><!--term-->"
                     "<p>Try it: press <kbd>Ctrl</kbd> + <kbd>A</kbd>. Click <strong>After</strong> and choose <strong>24 pt</strong>. Then choose <strong>0 pt</strong> to see the difference.</p>",
             "terms": [term("Space after")], "image": img("empty-lines-or-space-after"), "doc": doc("Doors open at six.", "Tickets are free.", "See you there!", tools=space),
             "after": "<p>One change moved every gap. With empty lines, you would have to fix each gap yourself.</p>",
             "word": SPACE, "cheat": [{"code": "Layout > Spacing > After", "say": "Sets the gap below a paragraph"}]},
            {"type": "quiz", "ask": "Why is space after better than empty lines?",
             "options": ["You can change all the gaps at once", "It makes the letters bigger", "It uses less ink", "It checks your spelling"],
             "answer": 0, "explain": "Select the paragraphs, choose one number, and every gap is the same. Empty lines must be changed one by one."},
            {"type": "learn", "title": "Space above a heading",
             "html": "<p>A heading should sit close to the text below it, and further away from the text above it. Then readers see at once what belongs together.</p><!--term-->"
                     "<p>Try it: click in <strong>Lunch</strong>. Click <strong>Before</strong> and choose <strong>18 pt</strong>. Then click <strong>After</strong> and choose <strong>6 pt</strong>.</p>",
             "terms": [term("Space before")], "image": img("space-before-and-after"),
             "doc": doc("The bus stops at the gate.", {"t": "Lunch", "look": H}, "Bring your own food. There is no shop near the lake.", tools=space),
             "after": "<p>The heading and its text now look like one block.</p>",
             "cheat": [{"code": "Layout > Spacing > Before", "say": "Sets the gap above a paragraph"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click in the first line and choose 0 pt for After. What happens?",
             "doc": doc(pf("Please knock first.", "sa:24"), "We are recording."),
             "options": ["The second line moves up", "The first line disappears", "The first line moves down", "The two lines become one line"],
             "answer": 0, "explain": "The gap below the first line has gone, so the second line moves up. They are still two paragraphs."},
            {"type": "fill", "ask": "Before or after?",
             "code": ["The gap above a paragraph", "is space [[before]].", "The gap below a paragraph", "is space [[after]]."],
             "extra": ["between", "inside"],
             "explain": "Word reads from the top of the page: before is above the paragraph and after is below it."},
            {"type": "code", "title": "Find the mistake: gaps made with Enter",
             "html": "<p>This message is full of empty lines.</p><ul><li>Delete all the empty lines.</li><li>Then give <strong>every</strong> paragraph a space after of <strong>12 pt</strong>.</li></ul>",
             "doc": doc("The school shop has moved.", "", "", "You can find it next to the hall.", "", "It is open at break and after lunch.", tools=space),
             "hint": "Click on an empty line and press Backspace. When they have all gone, press Ctrl + A, click After and choose 12 pt.",
             "checks": [NO_BLANK, chk("paragraphs", "There are three paragraphs", "There should be 3 paragraphs. Your page has {got}.", is_=3), par("Every paragraph has 12 pt after it", "Every paragraph should have 12 pt after it. {got}.", after=12)],
             "solution": ["The school shop has moved.", "You can find it next to the hall.", "It is open at break and after lunch.", "[Paragraph everything: 12 pt after]"]},
            {"type": "code", "title": "Your turn: two headings",
             "html": "<p>Make the two headings, <strong>Getting there</strong> and <strong>What it costs</strong>, look as if they belong to the text below them.</p><ul><li>Space before: <strong>18 pt</strong>.</li><li>Space after: <strong>6 pt</strong>.</li></ul><p>Do not change the other paragraphs.</p>",
             "doc": doc({"t": "Climbing wall", "look": "b s:24"}, {"t": "Getting there", "look": H}, "Take bus 9 to the sports centre.", {"t": "What it costs", "look": H}, "The first visit is free. You can borrow a helmet.", tools=space),
             "hint": "Click in the first heading and set Before and After. Then do the same in the second heading.",
             "checks": [par("Getting there has 18 pt before and 6 pt after", "Getting there should have 18 pt before and 6 pt after. It has {got}.", 2, before=18, after=6), par("What it costs has 18 pt before and 6 pt after", "What it costs should have 18 pt before and 6 pt after. It has {got}.", 4, before=18, after=6),
                        par("The title has not changed", "The title should have 0 pt before and 8 pt after. It has {got}.", 1, before=0, after=8), par("The bus line has not changed", "The bus line should have 0 pt before and 8 pt after. It has {got}.", 3, before=0, after=8),
                        par("The last line has not changed", "The last line should have 0 pt before and 8 pt after. It has {got}.", 5, before=0, after=8), NO_BLANK],
             "solution": ["Climbing wall", "Getting there", "Take bus 9 to the sports centre.", "What it costs", "The first visit is free. You can borrow a helmet.", "[Paragraph line 2: 18 pt before, 6 pt after]", "[Paragraph line 4: 18 pt before, 6 pt after]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "indents-and-tabs", "title": "Indents and Tabs",
        "summary": "Move a paragraph in, start a story with a first line indent, and line up columns with the Tab key.",
        "steps": [
            {"type": "learn", "title": "Move a paragraph in",
             "html": "<p>An <strong>indent</strong> makes a paragraph stand out from the text around it, such as something a person said.</p><!--term-->"
                     "<p>In many story books, only the first line moves in.</p><!--term-->"
                     "<p>Try it: click in the second paragraph and click <strong>Increase Indent</strong>. Then click in front of the first word of the last paragraph and press <kbd>Tab</kbd>.</p>",
             "terms": [term("Indent"), term("First line indent")], "image": img("indent-and-first-line-indent"),
             "doc": doc("We asked the winner how she felt.", "\u201cI was so tired that I nearly stopped, but my sister was shouting my name.\u201d", "After the race she slept for eleven hours and missed her own party.", tools=indent),
             "after": "<p>On a phone, use the <strong>Tab</strong> button under the page. <strong>Decrease Indent</strong> moves a paragraph back.</p>",
             "word": INDENT, "cheat": [{"code": "Ctrl + M", "say": "Indent (Mac: Control + Shift + M)"}, {"code": "Ctrl + Shift + M", "say": "Take the indent away"}, {"code": "Tab at the start", "say": "First line indent"}]},
            {"type": "quiz", "ask": "In a story, only the first line of each paragraph starts further in. What is this called?",
             "options": ["A first line indent", "Justified text", "A line space", "A tab stop"],
             "answer": 0, "explain": "A first line indent moves only the first line. It shows readers where a new paragraph starts."},
            {"type": "learn", "title": "Line things up with Tab",
             "html": "<p>To make a straight column, press <kbd>Tab</kbd> <strong>once</strong> between the two parts of a line. The text jumps to the next <strong>tab stop</strong>.</p><!--term-->"
                     "<p>Try it: each line below has one tab in it. Press <kbd>Ctrl</kbd> + <kbd>A</kbd>, click <strong>Tab stop</strong> and choose <strong>8 cm</strong>. Then try 6 cm.</p>",
             "terms": [term("Tab stop")], "image": img("tab-stops"), "doc": doc("Mia\tscissors", "Hassan\tpaper", "Li\tglue", tools=tab, marks=True),
             "after": "<p>The blue arrows are the tabs. The whole column moved, because every line has one tab and the same tab stop.</p>",
             "word": TABS, "cheat": [{"code": "Tab", "say": "Jumps to the next tab stop"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "Both lines have one tab in them and a tab stop at 4 cm. You select them both and change the tab stop to 8 cm. What happens?",
             "doc": doc(pf("Bus\t8:10", "ts:4"), pf("Train\t8:45", "ts:4")),
             "options": ["The times move to the right", "The times move to the left", "The times disappear", "Bus and Train move to the right"],
             "answer": 0, "explain": "8 cm is further from the left side than 4 cm. Only the text after the tab moves, and it stays in a straight column."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["To move text in, use an", "[[indent]] or the [[Tab]] key,", "not a row of spaces."],
             "extra": ["Enter", "font"],
             "explain": "Rows of spaces go wrong when the font or the size changes. Indents and tabs stay straight."},
            {"type": "code", "title": "Find the mistake: a crooked column",
             "html": "<p>Someone used spaces to line up the clubs, but the column is not straight.</p><ul><li>In each line, delete the spaces and press <kbd>Tab</kbd> once.</li><li>Give all three lines a tab stop at <strong>8 cm</strong>.</li></ul>",
             "doc": doc("Monday       Chess", "Wednesday    Drama", "Friday       Judo", tools=tab),
             "hint": "Click in front of Chess and press Backspace until it touches Monday. Then press Tab. When all three lines are done, press Ctrl + A and choose 8 cm.",
             "checks": [NO_PAD, par("Each line has one tab", "Each line should have exactly one tab. {got}.", tabs=1), chk("no_extra_spaces", "There are no extra spaces", "{got} extra space(s) are left. Delete them."),
                        par("Each line has a tab stop at 8 cm", "Each line should have a tab stop at 8 cm. {got}.", tab=8), same_words("Monday Chess Wednesday Drama Friday Judo")],
             "solution": ["Monday\tChess", "Wednesday\tDrama", "Friday\tJudo", "[Paragraph everything: Tab stop 8 cm]"]},
            {"type": "code", "title": "Your turn: a page from a story",
             "html": "<p>Make this look like a page from a book.</p><ul><li>Give the first and the second paragraph a <strong>first line indent</strong>.</li><li>The last paragraph is a note that Idris finds. <strong>Indent</strong> the whole paragraph by one step.</li></ul>",
             "doc": doc("Idris pushed the old door. It was not locked, and it opened without a sound.", "Inside, a lamp was still warm. Somebody had left in a hurry. On the table was a note.", "\u201cDo not wait for me. Feed the parrot, and never tell him about the map.\u201d", tools=indent),
             "hint": "Click in front of Idris and press Tab. Do the same in front of Inside. Then click in the last paragraph and click Increase Indent once.",
             "checks": [par("The first paragraph has a first line indent", "The first paragraph should have a first line indent and no other indent. It has {got}.", 1, first=True), par("The second paragraph has a first line indent", "The second paragraph should have a first line indent and no other indent. It has {got}.", 2, first=True),
                        par("The first two paragraphs have no other indent", "Only their first line should move in. {got}.", paras=[1, 2], indent=0), par("The note is indented one step", "The note should be indented one step. It is {got}.", 3, indent=1), par("All the lines of the note move in", "In the note, the whole paragraph should move in. It has {got}.", 3, first=False)],
             "solution": ["Idris pushed the old door. It was not locked, and it opened without a sound.", "Inside, a lamp was still warm. Somebody had left in a hurry. On the table was a note.", "\u201cDo not wait for me. Feed the parrot, and never tell him about the map.\u201d",
                          "[Paragraph lines 1-2: First line indent]", "[Paragraph line 3: Indent 1]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "bulleted-lists", "title": "Bulleted Lists",
        "summary": "Turn lines into a bulleted list, type a new list, and end it with Enter.",
        "steps": [
            {"type": "learn", "title": "Turn lines into a list",
             "html": "<p>A long sentence full of things is hard to follow. A list lets people see each thing quickly.</p><!--term-->"
                     "<p>Try it: drag across the four things, from <strong>gloves</strong> to <strong>water</strong>. Then click the <strong>Bullets</strong> button.</p>",
             "terms": [term("Bulleted list")], "image": img("sentence-or-bulleted-list"), "doc": doc("For the beach clean, bring:", "gloves", "a hat", "strong shoes", "water", tools=bullets),
             "after": "<p>Each paragraph gets one bullet. Click the button again to take the bullets away.</p>",
             "word": BULLETS, "cheat": [{"code": "Ctrl + Shift + L", "say": "Bullets (Mac: Command + Shift + L)"}]},
            {"type": "quiz", "ask": "Which of these fits best in a bulleted list?",
             "options": ["Things to pack in a suitcase", "Steps for changing a tyre", "The top three runners in a race", "A letter to a friend"],
             "answer": 0, "explain": "You can pack a suitcase in any order. Steps and winners have an order, so they need numbers."},
            {"type": "learn", "title": "Type a list",
             "html": "<p>You can also start a list while you type. Type <strong>*</strong> and a space at the start of a line, and Word makes a bullet.</p>"
                     "<ol><li>Click on the empty line and type <strong>*</strong>, a space and <strong>apples</strong>.</li><li>Press <kbd>Enter</kbd> and type <strong>rice</strong>.</li><li>Press <kbd>Enter</kbd> <strong>twice</strong> to end the list.</li><li>Type <strong>Thank you!</strong></li></ol>",
             "doc": doc("Please buy:", "", tools=bullets),
             "after": "<p>The first <kbd>Enter</kbd> made a new bullet. The second one took it away, so you could type normal text again.</p>",
             "cheat": [{"code": "* and a space", "say": "Starts a bulleted list"}, {"code": "Enter twice", "say": "Ends the list"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is after the word tent. You press Enter once. What do you see?",
             "doc": doc(pf("map", "li:bullet"), pf("tent", "li:bullet")),
             "options": ["A new empty bullet below tent", "An empty line with no bullet", "The word tent without its bullet", "A number 3 below tent"],
             "answer": 0, "explain": "Enter starts the next item, so a new bullet appears. Press Enter again on the empty item to end the list."},
            {"type": "fill", "ask": "Complete the sentences about lists.",
             "code": ["Use bullets when the [[order]]", "does not matter. Press", "[[Enter]] twice to end the list."],
             "extra": ["colour", "Tab"],
             "explain": "If the order matters, use numbers. Enter on an empty item ends the list."},
            {"type": "code", "title": "Find the mistake: bullets typed by hand",
             "html": "<p>This list has a hyphen (-) and a space typed in front of every item. When an item is longer than one line, it will look untidy.</p>"
                     "<ul><li>Delete the hyphens and the spaces after them.</li><li>Give the three items real bullets.</li></ul>",
             "doc": doc("To plant a window box, you need:", "- a long box with holes in the bottom, so that the water can run out", "- soil", "- six small plants", tools=bullets),
             "hint": "Click just after each hyphen and its space, and press Backspace twice. Then drag across the three items and click Bullets.",
             "checks": [chk("text", "There are no typed hyphens", "There is still a hyphen (-) in your list. Delete it.", lacks="-"), chk("no_extra_spaces", "There are no spaces left in front of the items", "{got} extra space(s) are left. Delete them."),
                        par("The three items have bullets", "The three items should have bullets. {got}.", paras=[2, 4], list="bullet"), par("The first line has no bullet", "The first line should not be in the list. It is {got}.", 1, list="none")],
             "solution": ["To plant a window box, you need:", "a long box with holes in the bottom, so that the water can run out", "soil", "six small plants", "[Paragraph lines 2-4: Bullets]"]},
            {"type": "code", "title": "Your turn: from sentence to list",
             "html": "<p>Below the first line, make a bulleted list with these four things: <strong>water</strong>, <strong>a map</strong>, <strong>warm socks</strong> and <strong>a whistle</strong>.</p><p>Then end the list and type this as normal text: <strong>Meet at the station at nine.</strong></p>",
             "doc": doc("For the mountain walk, please bring:", "", tools=bullets),
             "hint": "On the empty line, type * and a space, then water. Press Enter after each item. After a whistle, press Enter twice.",
             "checks": [chk("text", "The first line is still there", "The first line should be: For the mountain walk, please bring: It is {got}.", para=1, is_="For the mountain walk, please bring:"),
                        *[chk("text", f"Item {k} is {w}", f"Item {k} should be: {w}. It is {{got}}.", para=k + 1, is_=w) for k, w in enumerate(("water", "a map", "warm socks", "a whistle"), 1)],
                        par("The four items have bullets", "The four items should have bullets. {got}.", paras=[2, 5], list="bullet"),
                        chk("text", "The last line is: Meet at the station at nine.", "The last line should be: Meet at the station at nine. It is {got}.", para=6, is_="Meet at the station at nine."),
                        par("The last line has no bullet", "The last line should be normal text. It is {got}.", 6, list="none"), NO_BLANK],
             "solution": ["For the mountain walk, please bring:", "water", "a map", "warm socks", "a whistle", "Meet at the station at nine.", "[Paragraph lines 2-5: Bullets]"]},
        ]})

    # ---------- Lesson 6 ----------
    N, N1 = "li:number", "li:number lv:1"
    out.append({
        "id": "numbered-lists-and-sub-lists", "title": "Numbered Lists and Sub-lists",
        "summary": "Let Word count the steps for you, and put a smaller list inside a list.",
        "steps": [
            {"type": "learn", "title": "Word does the counting",
             "html": "<p>Steps have an order, so they need numbers. Do not type the numbers yourself.</p><!--term-->"
                     "<p>Try it: press <kbd>Ctrl</kbd> + <kbd>A</kbd> and click <strong>Numbering</strong>. Then select the whole line <strong>Eat a biscuit.</strong> and press <kbd>Delete</kbd>. Watch the numbers.</p>",
             "terms": [term("Numbered list")], "image": img("numbered-list-counts"), "doc": doc("Dig a small hole.", "Eat a biscuit.", "Put in the seed.", "Water it every day.", tools=numbers),
             "after": "<p>Click three times in a line to select all of it. When it has gone, Word counts again: the old step 3 is now step 2.</p>",
             "word": NUMBERS, "cheat": [{"code": "Home > Numbering", "say": "Numbers the paragraphs"}, {"code": "1. and a space", "say": "Starts a numbered list"}]},
            {"type": "quiz", "ask": "Why is the Numbering button better than typing the numbers yourself?",
             "options": ["Word counts again when you add or delete a step", "The numbers are always blue", "Typed numbers cannot be printed", "The button puts the steps in the right order"],
             "answer": 0, "explain": "The numbers change by themselves. But Word does not know the right order of the steps: that is your job."},
            {"type": "learn", "title": "A list inside a list",
             "html": "<p>Some steps have smaller parts. Put them in a <strong>sub-list</strong>.</p><!--term-->"
                     "<p>Try it: click in front of <strong>Put in a towel.</strong> and press <kbd>Tab</kbd>. Do the same with <strong>Add a snack.</strong></p>"
                     "<p>Then press <kbd>Shift</kbd> + <kbd>Tab</kbd> to move the last one back.</p>",
             "terms": [term("Sub-list")], "image": img("sub-lists"), "doc": doc(pf("Pack your bag.", N), pf("Put in a towel.", N), pf("Add a snack.", N), pf("Lock the door.", N), tools=numbers),
             "after": "<p>The sub-list has letters: a, b, c. The numbers of the main list changed too. On a phone, use the <strong>Tab</strong> buttons under the page.</p>",
             "word": SUB, "cheat": [{"code": "Tab", "say": "At the start of an item: starts a sub-list"}, {"code": "Shift + Tab", "say": "Moves the item back to the main list"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You put the cursor in front of Shut and press Tab. What does the list look like?",
             "doc": doc(pf("Get ready.", N), pf("Shut the window.", N), pf("Turn on the fan.", N)),
             "options": ["Shut the window is a, and Turn on the fan is 2", "Shut the window is 2, and Turn on the fan is 3", "All three items are in the sub-list", "The list has lost all its numbers"],
             "answer": 0, "explain": "Shut the window moves into a sub-list under step 1, so it becomes a. Turn on the fan is now the second step of the main list."},
            {"type": "fill", "ask": "Which keys do you press at the start of an item?",
             "code": ["Start a sub-list: [[Tab]]", "Move back out: [[Shift]] + Tab"],
             "extra": ["Enter", "Ctrl"],
             "explain": "Tab moves the item in. Shift + Tab moves it back out to the main list."},
            {"type": "code", "title": "Find the mistake: numbers typed by hand",
             "html": "<p>Look at the numbers: 1, 2, 2, 4. Someone typed them by hand and got them wrong.</p><ul><li>Delete the typed numbers, the full stops after them and the spaces.</li><li>Number the four steps with the <strong>Numbering</strong> button.</li></ul>",
             "doc": doc("How to wash a bike", "1. Rinse off the mud.", "2. Wash the frame with soap.", "2. Dry it with an old towel.", "4. Put oil on the chain.", tools=numbers),
             "hint": "Click just in front of the first word of a step, such as Rinse, and press Backspace three times. When all four are done, drag across the steps and click Numbering.",
             "checks": [*[chk("text", f"Step {k} is: {w}", f"Step {k} should be: {w} It is {{got}}.", para=k + 1, is_=w, exact=True) for k, w in enumerate(("Rinse off the mud.", "Wash the frame with soap.", "Dry it with an old towel.", "Put oil on the chain."), 1)],
                        chk("no_extra_spaces", "There are no spaces left in front of the steps", "{got} extra space(s) are left. Delete them."), par("The four steps are in a numbered list", "The four steps should be in a numbered list. {got}.", paras=[2, 5], list="number", level=1),
                        par("The title is not in the list", "The title should not be in the list. It is {got}.", 1, list="none")],
             "solution": ["How to wash a bike", "Rinse off the mud.", "Wash the frame with soap.", "Dry it with an old towel.", "Put oil on the chain.", "[Paragraph lines 2-5: Numbering]"]},
            {"type": "code", "title": "Your turn: a museum visit",
             "html": "<p>Make a plan for a museum visit.</p><ul><li>Put everything below the title in a <strong>numbered list</strong>.</li><li>Move <strong>See the dinosaur.</strong> and <strong>Draw a fossil.</strong> into a <strong>sub-list</strong> under step 2.</li></ul>",
             "doc": doc({"t": "Our museum plan", "look": H}, "Meet at the main door.", "Visit the first floor.", "See the dinosaur.", "Draw a fossil.", "Eat lunch in the garden.", tools=numbers),
             "hint": "Drag across the five lines and click Numbering. Then click in front of See and press Tab. Do the same in front of Draw.",
             "checks": [par("Everything below the title is in a numbered list", "The five lines should be in a numbered list. {got}.", paras=[2, 6], list="number"), par("Steps 1 and 2 are in the main list", "Meet and Visit should be in the main list. {got}.", paras=[2, 3], level=1),
                        par("The dinosaur and the fossil are in a sub-list", "These two items should be in a sub-list, one step in. {got}.", paras=[4, 5], level=2), par("Lunch is in the main list", "Lunch should be in the main list. It is {got}.", 6, level=1), par("The title is not in the list", "The title should not be in the list. It is {got}.", 1, list="none")],
             "solution": ["Our museum plan", "Meet at the main door.", "Visit the first floor.", "See the dinosaur.", "Draw a fossil.", "Eat lunch in the garden.", "[Paragraph lines 2-6: Numbering]", "[Paragraph lines 4-5: Level 2]"]},
        ]})

    # ---------- Lesson 7 ----------
    RECIPE = ["Cucumber Boats", "Makes 8 boats. Ready in 15 minutes.", "What you need", "2 cucumbers", "a small tub of soft cheese", "4 spoons of sweetcorn", "1 red pepper", "What to do",
              "Wash the cucumbers and the pepper.", "Make four boats from each cucumber.", "Cut it in half across the middle.", "Cut both halves along their length.", "Scoop out the seeds with a spoon.", "Mix the cheese and the sweetcorn.",
              "Fill the boats and put strips of pepper on top.", "Recipe by Ines"]
    out.append({
        "id": "section-4-quiz-and-project", "title": "Quiz and Project: Recipe Card",
        "summary": "Check what you learned in Section 4, then set out a recipe card with lists and good spacing, first here on the page and then in Word.",
        "steps": [
            {"type": "learn", "title": "Section 4 in a nutshell",
             "html": "<ul><li><strong>Align</strong> text to the left, centre or right, or <strong>justify</strong> it.</li><li><strong>Line spacing</strong> is the room between the lines of a paragraph.</li>"
                     "<li><strong>Space before</strong> and <strong>space after</strong> make gaps between paragraphs, without empty lines.</li><li>An <strong>indent</strong> moves a paragraph in. <kbd>Tab</kbd> jumps to the next <strong>tab stop</strong>.</li>"
                     "<li>Use <strong>bullets</strong> when the order does not matter and <strong>numbers</strong> when it does.</li><li><kbd>Tab</kbd> at the start of an item makes a <strong>sub-list</strong>.</li></ul><p>Answer the questions below, then do the project.</p>"},
            {"type": "quiz", "ask": "Which keys centre a paragraph?",
             "options": ["Ctrl + E", "Ctrl + C", "Ctrl + J", "Ctrl + L"],
             "answer": 0, "explain": "Ctrl + E centres. Ctrl + L aligns left, Ctrl + J justifies and Ctrl + C copies."},
            {"type": "quiz", "ask": "What is the best way to make a bigger gap between two paragraphs?",
             "options": ["Set the space after the first one", "Press Enter three times", "Use a bigger font for the first one", "Type a row of full stops"],
             "answer": 0, "explain": "Space after makes the gap for you, and you can change it later with one click."},
            {"type": "quiz", "ask": "Pressing the space bar many times is a good way to line up a column.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The column goes crooked when the font or the words change. Press Tab once and set a tab stop."},
            {"type": "quiz", "ask": "You are writing the steps for a science experiment. What should you use?",
             "options": ["A numbered list", "A bulleted list", "Justified text", "A first line indent"],
             "answer": 0, "explain": "The steps must be done in order, so they need numbers."},
            {"type": "quiz", "ask": "You are typing a bulleted list and you have finished. How do you get back to normal text?",
             "options": ["Press Enter twice", "Press Ctrl + S", "Press Tab twice", "Type a full stop"],
             "answer": 0, "explain": "The first Enter makes an empty item. The second Enter ends the list."},
            {"type": "quiz", "ask": "A paragraph has line spacing 1.0. You change it to 1.5. What happens?",
             "options": ["Its lines move further apart", "Its letters get bigger", "It moves in from the left", "A gap appears only below it"],
             "answer": 0, "explain": "Line spacing changes the room between the lines of the paragraph. The letters stay the same size."},
            {"type": "fill", "ask": "Complete the sentences about tools.",
             "code": ["[[Justify]] makes both sides", "of the text straight.", "An [[indent]] moves text in."],
             "extra": ["Highlight", "Undo"],
             "explain": "Justify makes the gaps between words wider, so both sides are straight. An indent moves a paragraph in from the side."},
            {"type": "code", "project": True, "title": "Project: Recipe card",
             "html": "<p>All the words of this recipe are here, but the page is hard to use in a kitchen. Follow the steps.</p>"
                     "<ol><li><strong>Centre</strong> the title and the line below it.</li>"
                     "<li>Give the two headings, <strong>What you need</strong> and <strong>What to do</strong>, a space before of <strong>18 pt</strong> and a space after of <strong>6 pt</strong>.</li>"
                     "<li>Put the four things under What you need in a <strong>bulleted list</strong>.</li><li>Put the seven lines under What to do, from Wash to Fill, in a <strong>numbered list</strong>.</li>"
                     "<li>Move the two lines that start with <strong>Cut</strong> into a <strong>sub-list</strong>.</li><li>Align the last line to the <strong>right</strong>.</li></ol>",
             "doc": doc({"t": RECIPE[0], "look": "b s:24"}, *[{"t": t, "look": H} if t in ("What you need", "What to do") else t for t in RECIPE[1:]], tools=["select", "align", "space", "list", "indent"]),
             "hint": "Work from the top of the page to the bottom. For the sub-list, click in front of each Cut and press Tab. Always look at the list of checks to see what is left.",
             "checks": [par("The title and the line below it are centred", "The first two lines should be centred. {got}.", paras=[1, 2], align="center"),
                        par("What you need has 18 pt before and 6 pt after", "What you need should have 18 pt before and 6 pt after. It has {got}.", 3, before=18, after=6), par("What to do has 18 pt before and 6 pt after", "What to do should have 18 pt before and 6 pt after. It has {got}.", 8, before=18, after=6),
                        par("The four things you need have bullets", "The four things you need should have bullets. {got}.", paras=[4, 7], list="bullet", level=1), par("The steps are in a numbered list", "All seven lines, from Wash to Fill, should be in a numbered list. {got}.", paras=[9, 15], list="number"),
                        par("The first two steps are in the main list", "Wash and Make should be in the main list. {got}.", paras=[9, 10], level=1), par("The two Cut lines are in a sub-list", "The two Cut lines should be in a sub-list, one step in. {got}.", paras=[11, 12], level=2),
                        par("The last three steps are in the main list", "Scoop, Mix and Fill should be in the main list. {got}.", paras=[13, 15], level=1), par("The last line is on the right", "The last line should be aligned right and not in a list. It is {got}.", 16, align="right", list="none"),
                        par("What you need is not in a list", "What you need should not be in a list. It is {got}.", 3, list="none"), par("What to do is not in a list", "What to do should not be in a list. It is {got}.", 8, list="none"), NO_BLANK, same_words(" ".join(RECIPE))],
             "solution": [*RECIPE, "[Paragraph lines 1-2: Center]", "[Paragraph line 3: 18 pt before, 6 pt after]", "[Paragraph line 8: 18 pt before, 6 pt after]", "[Paragraph lines 4-7: Bullets]", "[Paragraph lines 9-15: Numbering]", "[Paragraph lines 11-12: Level 2]", "[Paragraph line 16: Align Right]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and set out the same recipe card in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Select the first two lines. On the <strong>Home</strong> tab, click <strong>Center</strong>.</li>"
                     "<li>Click in <strong>What you need</strong>. On the <strong>Layout</strong> tab, set <strong>Before</strong> to 18 pt and <strong>After</strong> to 6 pt. Do the same for <strong>What to do</strong>.</li>"
                     "<li>Select the four things you need and click <strong>Home</strong> &gt; <strong>Bullets</strong>.</li><li>Select the steps and click <strong>Home</strong> &gt; <strong>Numbering</strong>.</li>"
                     "<li>Click in front of each line that starts with <strong>Cut</strong> and press <kbd>Tab</kbd>.</li><li>Align the last line to the right. Save the file as <strong>recipe-card</strong>.</li></ol>"
                     "<p>Then open the model answer to compare. Ask an adult to help with the knife if you make the boats!</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 1, 3, 2, 0, 3, 1, 0, 2, 3, 0, 1, 2, 0]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-4.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-4.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
