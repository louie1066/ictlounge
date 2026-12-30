"""Builds content/word-course/section-9.json (Word Basic, Section 9 Final Project: Local Area Guide). Run: python3 scripts/make_word_section9.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes9.py. Practice files: scripts/make_word_practice.py 9.

Checked on 22 Dec 2026 against Microsoft support: Improve accessibility with the Accessibility Checker (Review > Check Accessibility; the pane is called Accessibility or
Accessibility Assistant), Rules for the Accessibility Checker (it cannot find every problem), Check grammar, spelling and more in Word (Review > Editor, or Review >
Spelling & Grammar), Check spelling and grammar in Office (F7). Everything else was checked for Sections 1 to 8. Gull Point is a made-up town (see Section 6)."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img
from make_word_section4 import par
from make_word_section5 import is_ as style_is, styled
from make_word_section6 import P as PIC, pic
from make_word_section7 import TB, cells, lines, table
from make_word_section8 import BR, P, PRACTICE, breaks, has, new_page, show, toc

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Audience": "The people who will read your document.",
    "Outline": "A short list of the parts of your document, in order.",
    "Draft": "A first version that you will make better later.",
    "Proofread": "Read your text slowly to find mistakes.",
    "Checklist": "A list of things to check, so that you do not forget any.",
    "Accessibility Checker": "A tool in Word that finds things that may be hard for some people to read or use.",
}
REM = {
    1: ["Think about your readers first. What do they need to know?", "Write an outline before you type. Each part of the outline becomes a heading."],
    2: ["Type the words first. Then add the styles and lists.", "Use bullets for things in any order, and numbers for steps."],
    3: ["Give every picture alt text, and give every table a header row.", "Make the contents list last. If you change anything after that, update it."],
    4: ["The spelling checker can miss mistakes, so read your text yourself too.", "Save the PDF last, after every check."],
}


def term(word):
    return {"word": word, "say": T[word]}


bullet = lambda t: {"t": t, "f": "li:bullet"}
number = lambda t: {"t": t, "f": "li:number"}
TOC_OK = lambda after, more="": chk("contents", "The contents list is under the title and matches the headings and pages", "Your contents list {got}. " + (more or "Click Update Table, then Update entire table."), after=after)

# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
PLAN = {"path": "View > Outline", "note": "Word has an <strong>Outline</strong> view for long documents. For a short guide, a list on paper is enough."}
STYLE = {"path": "Home > Styles", "win": "Ctrl + Alt + 1 (Heading 1), Ctrl + Alt + 2 (Heading 2)", "mac": "Command + Option + 1 or 2", "note": "Then use <strong>Home</strong> &gt; <strong>Bullets</strong> or <strong>Numbering</strong> for the lists."}
PICTURE = {"path": "Insert > Pictures", "note": "On the <strong>Picture Format</strong> tab, use <strong>Wrap Text</strong> &gt; <strong>Square</strong> and <strong>Alt Text</strong>. Use your own photo, or a picture that you are allowed to use."}
TABLE = {"path": "Insert > Table", "note": "Then tick <strong>Table Design</strong> &gt; <strong>Header Row</strong>. For a table on more than one page, use <strong>Table Layout</strong> &gt; <strong>Repeat Header Rows</strong> too."}
LIST = {"path": "References > Table of Contents > Automatic Table 1", "mouse": "To update: right-click the list, then click Update Field", "note": "Choose <strong>Update entire table</strong>. Then the words and the page numbers are both correct."}
SPELL = {"path": "Review > Editor, or Review > Spelling & Grammar", "win": "F7", "mac": "Option + Command + L", "note": "You can also right-click a word with a red line."}
ACCESS = {"path": "Review > Check Accessibility", "note": "This is the <strong>Accessibility Checker</strong>. It opens beside your page and shows, for example, pictures with no alt text. It cannot find every problem, so look at your pages yourself too. Our practice page does not have it."}

# The guide in the project
SEE = "The lighthouse was built in 1874. It has 112 steps, and there is no lift. Walk up slowly and stop to look out of the small windows. From the top you can see three islands and, on a clear day, the hills behind the town. The light still turns every night, but now a computer looks after it. It is open every day in summer, and at weekends in winter."
BOATS = "Fishing boats come home early in the morning. Sit on the wall, eat some fresh fish and watch the boats."
HELLO = "Gull Point is a small town by the sea. This guide helps you to plan one day here."
THINGS = ["A warm jacket", "Water and a snack", "Shoes for the lighthouse steps"]
FERRY = "A small ferry goes from the harbour to Seal Island."
TROUBLE = ["Do not go into the water.", "Shout for the lifeguard.", "Throw the person something that floats."]
TIMES = [("Ferry", "Leaves", "Comes back"), ("First", "9:30", "11:30"), ("Last", "2:30", "4:30")]
TITLE = "Gull Point: A Visitor\u2019s Guide"
WORDS = [TITLE, "Welcome", HELLO, "Please bring:", *THINGS, "Places to Visit", "The Lighthouse", SEE, "The Harbour", BOATS, "Getting Around", FERRY, "Stay Safe", "If somebody is in trouble in the water:", *TROUBLE]
BOAT = pic("boat", w=7, crop=(30, 0, 0, 0), alt="A sailing boat with a white sail and an orange sail near the harbour")
TEXT = [styled(TITLE, "t"), "", styled("Welcome", "h1"), HELLO, "Please bring:", *map(bullet, THINGS), styled("Places to Visit", "h1"), styled("The Lighthouse", "h2"), SEE, styled("The Harbour", "h2"), BOATS, BOAT,
        styled("Getting Around", "h1"), FERRY, styled("Stay Safe", "h1"), "If somebody is in trouble in the water:", *map(number, TROUBLE)]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    MIX = ["Places to Visit", "Getting Around", "My Exam Results", "Where to Eat", "Stay Safe"]
    PARTS = [TITLE, "Places to Visit", "The Lighthouse", "The Harbour", "Getting Around", "Stay Safe"]
    out.append({
        "id": "plan-your-guide", "title": "Plan Your Guide",
        "summary": "Decide who will read your guide, write an outline, and choose the best tool for each kind of fact.",
        "steps": [
            {"type": "learn", "title": "Who will read it?",
             "html": "<p>In this section you use everything from Sections 1 to 8 to make a guide to a town. Our town is <strong>Gull Point</strong>, a made-up place by the sea. At the end, you can make a guide to your own area.</p><p>First, think about your readers.</p><!--term-->"
                     "<p>Try it: this page is for <strong>visitors</strong>. One line does not help them. Find it and delete it.</p>",
             "terms": [term("Audience")], "image": img("who-will-read-it"),
             "doc": doc(styled("A Day in Gull Point", "h1"), "The beach is ten minutes from the station.", "My brother has a new bike.", "The fish shop opens at eleven.", tools=["select"]),
             "after": "<p>The line about the bike is true, but visitors do not need it. A good guide has only the facts that its readers need.</p>"},
            {"type": "quiz", "ask": "Your guide is for families with small children. Which fact helps them the most?",
             "options": ["Where the playground is", "Who was mayor in 1950", "How you made the guide", "Which font you chose"],
             "answer": 0, "explain": "Families want to know where the children can play. Always ask: what does my audience need?"},
            {"type": "learn", "title": "Write an outline",
             "html": "<p>Before you type, make a list of the parts of your guide.</p><!--term--><p>You can write it on paper or in Word. Move the parts around until the order makes sense.</p>"
                     "<p>Try it: under <strong>My Area</strong>, type three parts for a guide to the place where you live. Press <kbd>Enter</kbd> after each one.</p>",
             "terms": [term("Outline")], "image": img("outline-to-headings"),
             "doc": doc(styled("My Area", "h1"), "", tools=["style"]),
             "after": "<p>Each of your three parts can be a <strong>Heading 1</strong>. A part inside a part, such as The Harbour in Places to Visit, is a <strong>Heading 2</strong>.</p>",
             "word": PLAN, "cheat": [{"code": "Outline", "say": "The parts of your document, in order"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You insert a contents list in this document. How many lines are there under the word Contents?",
             "doc": doc(styled("Our Village", "t"), styled("Shops", "h1"), "There are two.", styled("Walks", "h1"), "Try the river path.", styled("Buses", "h1"), "Number 6 goes to the city."), "options": ["3", "1", "4", "7"],
             "answer": 0, "explain": "Shops, Walks and Buses are headings, so each one gets a line. The title and the normal text are not in the list."},
            {"type": "learn", "title": "Choose the best tool",
             "html": "<p>Look at each part of your outline. What kind of facts are in it?</p><ul><li><strong>Times and prices</strong> are easy to find in a table.</li><li><strong>Things to bring</strong> can be in any order, so use bullets.</li><li><strong>Steps</strong> have an order, so use numbers.</li><li>A <strong>picture</strong> shows what a place looks like.</li></ul>"
                     "<p>Try it: these bus times are hard to find. Click the empty line and insert a table with <strong>2 columns</strong> and <strong>3 rows</strong>. Put the times in it.</p>",
             "image": img("which-tool-is-best"),
             "doc": doc("Bus 4 leaves at 9:10, bus 7 leaves at 9:25 and bus 12 leaves at 9:40.", "", tools=["table", "rows"]),
             "after": "<p>Now a reader can find a bus in one second. Do not use a tool only because it looks nice. Use it when it helps.</p>",
             "cheat": [{"code": "Table", "say": "For times, prices and other facts of the same kind"}, {"code": "Bullets or Numbering", "say": "Bullets for things, numbers for steps"}]},
            {"type": "fill", "ask": "Complete the plan.",
             "code": ["Ferry times: a [[table]]", "Things to bring: a", "[[bulleted]] list", "Steps to follow: a", "[[numbered]] list"],
             "extra": ["header", "margin"],
             "explain": "The steps need numbers, because their order matters."},
            {"type": "code", "title": "Find the mistake: a part that does not help",
             "html": "<p>This is an outline for a guide for <strong>visitors</strong>. One part is not for them.</p><p>Find it and delete the whole line. Do not leave an empty line.</p>",
             "doc": doc(*MIX, tools=["select"]),
             "hint": "Do visitors want to read about exam results? Select that line and press Delete. If an empty line is left, press Backspace.",
             "checks": [chk("text", "The part that does not help is gone", "\u201cMy Exam Results\u201d is still there. Visitors do not need it.", lacks="exam"), has("Places to Visit Getting Around Where to Eat Stay Safe", "The other four parts are still there, in order", "Some of the other parts are missing. Click Undo to bring them back."), NO_BLANK],
             "solution": [t for t in MIX if "Exam" not in t]},
            {"type": "code", "title": "Your turn: from outline to headings",
             "html": "<p>Turn this outline into real headings.</p><ol><li>Give <strong>the first line</strong> the style <strong>Title</strong>.</li><li>Give <strong>Places to Visit</strong>, <strong>Getting Around</strong> and <strong>Stay Safe</strong> the style <strong>Heading 1</strong>.</li><li>The Lighthouse and The Harbour are inside Places to Visit. Give them <strong>Heading 2</strong>.</li></ol>",
             "doc": doc(*PARTS, tools=["style"]),
             "hint": "Click in a line, then click the style. You do not have to select the words.",
             "checks": [style_is(1, "Title", "The first line"), style_is(2, "Heading 1", "Places to Visit"), style_is(3, "Heading 2", "The Lighthouse"), style_is(4, "Heading 2", "The Harbour"), style_is(5, "Heading 1", "Getting Around"), style_is(6, "Heading 1", "Stay Safe")],
             "solution": [*PARTS, "[Style line 1: Title]", "[Style line 2: Heading 1]", "[Style lines 3-4: Heading 2]", "[Style lines 5-6: Heading 1]"]},
        ]})

    # ---------- Lesson 2 ----------
    RULES = ["Look at the flags.", "Swim where the lifeguard can see you.", "Come out when you feel cold."]
    PACK = ["Sun cream", "A hat", "Some money for lunch"]
    out.append({
        "id": "build-the-text", "title": "Build the Text",
        "summary": "Type a first version, then turn it into a clear page with styles and lists.",
        "steps": [
            {"type": "learn", "title": "Start with a draft",
             "html": "<p>Do not try to make your page perfect at once. Type the words first, and do not think about how they look.</p><!--term-->"
                     "<p>Try it: finish this draft. Click at the end and type two short sentences about the beach.</p>",
             "terms": [term("Draft")], "image": img("draft-to-document"),
             "doc": doc("The Beach", "The beach is long and clean."),
             "after": "<p>The Beach does not look like a heading yet, and that is fine. Short sentences are good for a guide, because visitors read it while they walk.</p>",
             "cheat": [{"code": "Draft", "say": "Words first. The look comes later"}]},
            {"type": "quiz", "ask": "You have your outline. What do you do next?",
             "options": ["Type the words of each part", "Choose the colour of the title", "Insert the contents list", "Print the document"],
             "answer": 0, "explain": "The words come first. When you know what the text says, you can choose its styles, lists and pictures."},
            {"type": "learn", "title": "Then styles, then lists",
             "html": "<p>Now give the draft its shape.</p>"
                     "<ol><li>Click in <strong>Boat Trips</strong> and click <strong>Heading 1</strong>.</li><li>Select the three lines from <strong>Buy</strong> to <strong>Sit</strong>. Click <strong>Numbering</strong>, because these are steps.</li></ol>",
             "doc": doc("Boat Trips", "The trip takes one hour. This is what you do:", "Buy a ticket at the blue hut.", "Put on a life jacket.", "Sit down before the boat leaves.", tools=["select", "style", "list"]),
             "after": "<p>Two clicks, and the page is much easier to read. If the lines were things to bring, you would choose <strong>Bullets</strong>.</p>",
             "word": STYLE, "cheat": [{"code": "Heading 1, Heading 2", "say": "For each part of your outline"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select the last three lines and click Numbering. What is in front of Turn left at the bank?",
             "doc": doc("How to find the museum:", "Walk down Hill Street.", "Turn left at the bank.", "Look for the red door."), "options": ["2.", "3.", "1.", "A bullet"],
             "answer": 0, "explain": "The list starts at Walk down Hill Street, which is 1. So Turn left at the bank is 2."},
            {"type": "fill", "ask": "Put the work in a good order.",
             "code": ["1. Write an [[outline]].", "2. Type a [[draft]].", "3. Add [[styles]] and lists."],
             "extra": ["PDF", "caption"],
             "explain": "First the plan, then the words, then the look."},
            {"type": "code", "title": "Find the mistake: rules that nobody reads",
             "html": "<p>This page has two problems:</p><ul><li>The first line is only <strong>bold text</strong>. It should have the style <strong>Heading 1</strong>.</li><li>The three rules are steps, but they are in one long line.</li></ul><p>Put each rule on its own line. Then make a <strong>numbered list</strong>.</p>",
             "doc": doc({"t": "Beach Safety", "look": "b"}, " ".join(RULES), tools=["select", "style", "list"]),
             "hint": "Click before Swim and press Enter. Do the same before Come. Then select the three rules and click Numbering. Click in Beach Safety and click Heading 1.",
             "checks": [style_is(1, "Heading 1", "Beach Safety"), chk("paragraphs", "The heading and the three rules are on four lines", "Your page has {got} lines with text. It should have 4.", is_=4), has(" ".join(RULES), "The three rules are there, in order", "Some words are missing. Click Undo to bring them back."),
                        par("The three rules are a numbered list", "{got}. Select the three rules and click Numbering.", paras=[2, 4], list="number"), NO_BLANK],
             "solution": ["Beach Safety", *RULES, "[Style line 1: Heading 1]", "[Paragraph lines 2-4: Numbering]"]},
            {"type": "code", "title": "Your turn: what to bring",
             "html": "<p>Write this part of the guide yourself.</p><ol><li>Type the heading <strong>What to Bring</strong>, with the style <strong>Heading 1</strong>.</li><li>Under it, type <strong>For a day at the beach, you need:</strong></li><li>Make a <strong>bulleted list</strong> with three things: <strong>Sun cream</strong>, <strong>A hat</strong> and <strong>Some money for lunch</strong>.</li></ol>",
             "doc": doc("", tools=["select", "style", "list"]),
             "hint": "Type the five lines first. Press Enter once after each line. Then click in the first line and click Heading 1. Select the last three lines and click Bullets.",
             "checks": [has("What to Bring", "The heading is there", "Type: What to Bring", para=1), style_is(1, "Heading 1", "The first line"), has("For a day at the beach, you need", "The sentence is there", "Line 2 should say: For a day at the beach, you need:", para=2),
                        *[has(w, f"The list has: {w}", f"Line {n} should say: {w}", para=n) for n, w in enumerate(PACK, 3)], par("The three things are a bulleted list", "{got}. Select the three things and click Bullets.", paras=[3, 5], list="bullet"), NO_BLANK],
             "solution": ["What to Bring", "For a day at the beach, you need:", *PACK, "[Style line 1: Heading 1]", "[Paragraph lines 3-5: Bullets]"]},
        ]})

    # ---------- Lesson 3 ----------
    OLDTOC = [styled("Gull Point", "t"), *toc((1, "The Lighthouse", 1), (1, "The Beach", 1)), styled("The Lighthouse", "h1"), pic("lighthouse", w=9, h=5), "You can see three islands from the top.", BR, styled("The Beach", "h1"), "It is long and clean."]
    BUS = [("Bus", "Goes to", "Every"), ("4", "The harbour", "20 minutes"), ("9", "The station", "30 minutes")]
    TRAVEL = [styled("Travel Guide", "t"), "", styled("Getting Around", "h1"), "All buses start at the town hall.", BR, styled("On Foot", "h1"), "You can walk from the station to the beach in ten minutes."]
    out.append({
        "id": "add-a-picture-a-table-and-a-contents-list", "title": "Add a Picture, a Table and a Contents List",
        "summary": "Add the parts that help your readers, in an order that saves you work.",
        "steps": [
            {"type": "learn", "title": "A picture that helps",
             "html": "<p>A picture shows visitors what to look for. Keep it small, so that there is room for the words.</p>"
                     "<ol><li>Click the lighthouse.</li><li>Click <strong>Wrap Text</strong> and choose <strong>Square, picture on the right</strong>.</li><li>Click <strong>Alt Text</strong> and say what the picture shows.</li></ol>",
             "image": img("a-page-from-a-good-guide"),
             "doc": doc(styled("The Lighthouse", "h1"), pic("lighthouse", SEE, w=4), tools=["wrap", "alt", "size"]),
             "after": "<p>The words and the picture share the space. The alt text does not show on the page, but a screen reader reads it aloud.</p>",
             "word": PICTURE, "cheat": [{"code": "Wrap Text > Square", "say": "Puts the words beside the picture"}, {"code": "Alt Text", "say": "Says what the picture shows, for people who cannot see it"}]},
            {"type": "quiz", "ask": "Which alt text is the best for the picture of the lighthouse?",
             "options": ["A red and white lighthouse on a rock by the sea", "A nice picture that I found and added to my guide", "Picture of a lighthouse, file name lighthouse.png", "Look at this amazing photo, it is my favourite one"],
             "answer": 0, "explain": "Good alt text says what is in the picture. A file name or the word Picture does not help anybody."},
            {"type": "learn", "title": "A table that is easy to read",
             "html": "<p>The top row of a table should say what is in each column.</p>"
                     "<ol><li>Click in the table.</li><li>Click <strong>Header Row</strong> to switch it on.</li><li>Select the top row and make it <strong>bold</strong>.</li></ol>",
             "doc": doc(styled("Tickets", "h1"), *table(("Ticket", "One day", "One week"), ("Adult", "$4", "$15"), ("Child", "$2", "$7"), head=False), "Children under 5 travel free.", tools=["select", "biu", "rows", "design"]),
             "after": "<p>Bold is for your eyes. <strong>Header Row</strong> is for Word: it tells Word that the top row is special.</p>",
             "word": TABLE, "cheat": [{"code": "Table Design > Header Row", "say": "Marks the top row as the names of the columns"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You put a big picture on page 1 of this document, and Shops moves to page 2. What does the contents list say about Shops?",
             "doc": doc(*toc((1, "Welcome", 1), (1, "Shops", 1)), styled("Welcome", "h1"), "It is good to see you here.", styled("Shops", "h1"), "The market is open on Friday."), "options": ["Page 1, until you update the list", "Page 2, because Word saw the change", "It is not in the list any more", "Page 0"],
             "answer": 0, "explain": "The list does not change by itself while you work. Click Update Table, and it says page 2."},
            {"type": "learn", "title": "The contents list comes last",
             "html": "<p>Every new picture, table or page break can move your headings to another page. So make the contents list at the end.</p>"
                     "<ol><li>Click at the start of <strong>Where to Eat</strong> and click <strong>Page Break</strong>.</li><li>Click <strong>Page Number</strong> and choose <strong>Bottom of Page, Center</strong>.</li><li>Click the empty line under the title. Click <strong>Table of Contents</strong>.</li></ol>",
             "image": img("contents-list-last"),
             "doc": doc(styled("Gull Point", "t"), "", styled("Where to Stay", "h1"), "The Sea View Hotel is next to the beach.", styled("Where to Eat", "h1"), "Try the fish soup at the harbour.", tools=["break", "number", "contents"]),
             "after": "<p>Where to Eat is on page 2, and the list says so. If you made the list first, it would still say page 1.</p>",
             "word": LIST, "cheat": [{"code": "Contents list last", "say": "Then the page numbers are correct"}], "remember": REM[3]},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A picture needs [[alt text]].", "A table needs a [[header]] row.", "The [[contents]] list comes", "last."],
             "extra": ["red line", "margin"],
             "explain": "The first two help people who use a screen reader. The last one saves you work."},
            {"type": "code", "title": "Find the mistake: a guide made too quickly",
             "html": "<p>This guide has three problems:</p><ul><li>The lighthouse is <strong>stretched</strong>. It looks short and fat.</li><li>It has no <strong>alt text</strong>.</li><li>The contents list says that The Beach is on page 1. Look again!</li></ul><p>Fix all three.</p>",
             "doc": doc(*OLDTOC, tools=["size", "alt", "contents"]),
             "hint": "Click the lighthouse and click Reset Picture & Size. While it is still selected, click Alt Text and write what it shows. Then click Update Table, choose Update entire table and click OK.",
             "checks": [PIC("lighthouse", "The lighthouse is not stretched", "lighthouse {got}. Click it, then click Reset Picture & Size.", stretched=False), PIC("lighthouse", "The lighthouse has good alt text", "lighthouse {got}. Say what the picture shows, with the word lighthouse in it.", alt=["lighthouse"]), TOC_OK(1)],
             "solution": ["Gull Point", "[Contents list]", "The Lighthouse", "[Lighthouse picture]", "You can see three islands from the top.", "[Page break]", "The Beach", "It is long and clean.", "[Picture Lighthouse: Not stretched]", "[Alt text Lighthouse: A red and white lighthouse on a rock by the sea]"]},
            {"type": "code", "title": "Your turn: getting around",
             "html": "<p>Finish this short travel guide.</p><ol><li>Under the line about the town hall, insert a table with <strong>3 columns</strong> and <strong>3 rows</strong>. Type these words in it:</li></ol>"
                     "<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Bus</th><th scope=\"col\">Goes to</th><th scope=\"col\">Every</th></tr></thead><tbody><tr><td>4</td><td>The harbour</td><td>20 minutes</td></tr><tr><td>9</td><td>The station</td><td>30 minutes</td></tr></tbody></table>"
                     "<ol start=\"2\"><li>Check that <strong>Header Row</strong> is on, and make the top row <strong>bold</strong>.</li><li>Put a page number at the <strong>bottom</strong>, in the <strong>center</strong>.</li><li>Insert a contents list on the empty line under the title.</li></ol>",
             "doc": doc(*TRAVEL, tools=["select", "biu", "table", "rows", "design", "number", "contents"]),
             "hint": "Click at the end of \u201cAll buses start at the town hall.\u201d and click Table. Press Tab to go to the next cell. For the bold row, click Bus, then Select and Select Row. Make the contents list last.",
             "checks": [cells(*BUS, label="The table has the bus times", fail="It should have the same words as the table above, in the same cells."), TB("The table is under the line about the buses", "Click at the end of the line about the town hall, then insert it.", after=3), TB("Header Row is on", "Click in the table, then click Header Row.", head=True), TB("The top row is bold", "Select the top row, then click B.", head_look={"bold": True}),
                        P("The page number is at the bottom, in the center", "Click Page Number, then Bottom of Page, Center.", number="bottom center"), TOC_OK(1, "Click the empty line under the title and click Table of Contents. If the list is there already, click Update Table, then Update entire table.")],
             "solution": ["Travel Guide", "[Contents list]", "Getting Around", "All buses start at the town hall.", *lines(*BUS), "[Page break]", "On Foot", TRAVEL[-1], "[Header Row on]", "[Row 1: Bold]", "[Page number: Bottom of Page, Center]"]},
        ]})

    # ---------- Lesson 4 ----------
    WALK = ["Walk form the harbour to the old mill.", "It takes about forty minutes.", "Two families live there now, and there garden is full of roses."]
    WALKED = [WALK[0].replace("form", "from"), WALK[1], WALK[2].replace("there garden", "their garden")]
    LAST = [styled("Kite Beach", "t"), *toc((1, "The Beach", 1), (1, "The Hill", 2)), styled("The Beach", "h1"), "The water is warm in Augest.", BR, styled("The Kite Hill", "h1"), pic("kite", w=4), "It is windy here, so bring a kite."]
    out.append({
        "id": "check-and-share", "title": "Check and Share",
        "summary": "Find the last mistakes with a checklist, then save your guide and make a PDF.",
        "steps": [
            {"type": "learn", "title": "Read it yourself",
             "html": "<p>The spelling checker is quick, but it does not know what you want to say.</p><!--term-->"
                     "<p>Try it: one mistake on this page has a red line, and one has not. Find them both and correct them.</p>",
             "terms": [term("Proofread")], "image": img("the-checker-and-you"),
             "doc": doc("The bus leaves form the staton.", "It is a ten-minute ride to the beach.", tools=["select"], spell={"staton": ["station", "stations"]}),
             "after": "<p><strong>staton</strong> is not a word, so it has a red line. <strong>form</strong> is a word, but it should be <strong>from</strong>. It is a good idea to ask a friend to read your guide too.</p>",
             "word": SPELL, "cheat": [{"code": "F7", "say": "Checks the spelling (Mac: Option + Command + L)"}, {"code": "Proofread", "say": "Read it slowly yourself, too"}]},
            {"type": "quiz", "ask": "Which mistake can a spelling checker miss?",
             "options": ["We saw the see.", "We saw the seaa.", "We saww the sea.", "Wee saw thhe sea."],
             "answer": 0, "explain": "see is a real word, so it may have no red line. The other sentences have words like seaa, saww and thhe, which are not real words."},
            {"type": "learn", "title": "Use a checklist",
             "html": "<p>There are a lot of things to check in a guide. Do not try to remember them all.</p><!--term--><!--term-->"
                     "<p>Try it: click <strong>Print</strong> and look at every page. Something is wrong on page 2. Close the preview and fix it.</p>",
             "terms": [term("Checklist"), term("Accessibility Checker")], "image": img("check-before-you-share"),
             "doc": doc(styled("Morning", "h1"), "Start with a walk on the beach.", BR, BR, styled("Afternoon", "h1"), "Take the ferry to the island.", tools=["break", "print"], page={"number": "bottom center"}),
             "after": "<p>Page 2 was empty, because there were two page breaks. Click at the start of <strong>Afternoon</strong> and press <kbd>Backspace</kbd> to take one away. Now there are two pages.</p>",
             "word": ACCESS, "cheat": [{"code": "Review > Check Accessibility", "say": "Finds things that are hard for some people to read or use"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You save a PDF of your guide. Then you correct a time in the Word file. What does the PDF show?",
             "options": ["The old time", "The new time", "Both times", "An empty space"],
             "answer": 0, "explain": "A PDF does not change when the Word file changes. That is why you make the PDF last. If you change something, save the PDF again.", "remember": REM[4]},
            {"type": "fill", "ask": "Complete the last jobs.",
             "code": ["1. [[Proofread]] every page.", "2. [[Update]] the contents list.", "3. Save the .docx file.", "4. Save a [[PDF]] to share."],
             "extra": ["Crop", "draft"],
             "explain": "The PDF comes last, so that it has all your corrections."},
            {"type": "code", "title": "Find the mistake: no red lines",
             "html": "<p>Word shows no red lines on this page, but there are <strong>two wrong words</strong>. They are real words in the wrong place.</p><p>Read the page slowly. Correct both words, and do not change anything else.</p>",
             "doc": doc(*WALK, tools=["select"]),
             "hint": "Look at the second word of line 1. Then look at line 3: whose garden is it?",
             "checks": [chk("text", "Line 1 is correct", "Line 1 has a word that should be from. It says {got}.", para=1, is_=WALKED[0]), chk("text", "Line 2 has not changed", "Line 2 was correct: It takes about forty minutes. Now it says {got}.", para=2, is_=WALKED[1]),
                        chk("text", "Line 3 is correct", "The garden belongs to the families. Which word do you need? It says {got}.", para=3, is_=WALKED[2])],
             "solution": WALKED},
            {"type": "code", "title": "Your turn: the last checks",
             "html": "<p>This guide is nearly ready. Work through the checklist.</p><ol><li><strong>Words:</strong> correct the word with the red line.</li><li><strong>Picture:</strong> give the kite alt text.</li><li><strong>Contents list:</strong> one heading has a new name. Update the whole list.</li>"
                     "<li><strong>Save:</strong> save it as <strong>kite-beach</strong> in the folder <strong>School</strong>.</li><li><strong>Share:</strong> save it as a <strong>PDF</strong> too, with the same name and in the same folder.</li></ol>",
             "doc": doc(*LAST, tools=["select", "alt", "contents", "print", "pdf"], spell={"augest": ["August", "August\u2019s"]}, save={**PRACTICE, "name": "Document1"}),
             "hint": "The month is August. Click the kite, then Alt Text. Click Update Table and choose Update entire table. For the last two jobs, use Save As two times: first with the type Word Document, then with PDF.",
             "checks": [has("The water is warm in August.", "August is spelled right", "Correct the word with the red line: August."), PIC("kite", "The kite has good alt text", "kite {got}. Say what the picture shows, with the word kite in it.", alt=["kite"]), TOC_OK(1),
                        chk("saved", "The .docx file is called kite-beach, in School", "The Word file {got}. Click Save As and choose Word Document.", name="kite-beach", folder="School"), chk("pdf", "The PDF is called kite-beach, in School, and has your last changes", "Your PDF {got}. Click Save As, and choose PDF under Save as type.", name="kite-beach", folder="School")],
             "solution": ["Kite Beach", "[Contents list]", "The Beach", "The water is warm in August.", "[Page break]", "The Kite Hill", "[Kite picture]", "It is windy here, so bring a kite.", "[Alt text Kite: A red, yellow and blue kite high in the sky]", "[Save as kite-beach in School]", "[Save as PDF kite-beach in School]"]},
        ]})

    # ---------- Lesson 5 ----------
    n = {t: k for k, t in enumerate(WORDS, 1)}
    DONE = [TITLE, "[Contents list]", *WORDS[1:7], "[Page break]", *WORDS[7:12], "[Sailing boat picture]", "[Page break]", *WORDS[12:14], *lines(*TIMES), *WORDS[14:]]
    out.append({
        "id": "section-9-quiz-and-project", "title": "Final Quiz and Project: Local Area Guide", "certificate": True,
        "certificate_text": "and made a guide with headings, a picture, a table, page numbers and a contents list.",
        "summary": "Check what you learned in the whole course, make the Gull Point guide in two parts, and print your certificate.",
        "steps": [
            {"type": "learn", "title": "Section 9 in a nutshell",
             "html": "<ul><li><strong>Plan:</strong> think about your audience and write an outline.</li><li><strong>Build:</strong> type a draft, then add styles and lists.</li><li><strong>Add:</strong> pictures with alt text and tables with a header row. The contents list comes last.</li>"
                     "<li><strong>Check:</strong> proofread, use a checklist, and update the contents list.</li><li><strong>Share:</strong> keep the .docx file, and send a PDF.</li></ul><p>Next: eight questions about the whole course, and then your final project.</p>",
             "image": img("the-finished-guide")},
            {"type": "quiz", "ask": "You are typing a long paragraph and come to the end of the line. What do you do?",
             "options": ["Keep typing: Word starts the next line", "Press Enter", "Press the space bar until you reach the next line", "Press Tab"],
             "answer": 0, "explain": "Word wrap starts new lines for you. Press Enter only for a new paragraph."},
            {"type": "quiz", "ask": "You deleted the wrong paragraph. What is the quickest way to get it back?",
             "options": ["Ctrl + Z", "Ctrl + S", "Ctrl + P", "Type it again"],
             "answer": 0, "explain": "Ctrl + Z is Undo. It takes back the last thing you did."},
            {"type": "quiz", "ask": "What is the best way to make a bigger gap after every paragraph?",
             "options": ["Set the space after the paragraph", "Press Enter two times", "Make the text bigger", "Insert a page break"],
             "answer": 0, "explain": "Space after gives the same gap everywhere, and there are no empty lines to delete later."},
            {"type": "quiz", "ask": "All your headings should be dark blue. They have the style Heading 1. What do you do?",
             "options": ["Change the style Heading 1 once", "Change each heading by hand", "Type all the headings again", "Use the highlight button"],
             "answer": 0, "explain": "Change one heading, then use Update Heading 1 to Match Selection. All the others follow."},
            {"type": "quiz", "ask": "Dragging the side of a picture keeps its shape.",
             "options": ["True", "False"], "answer": 1, "explain": "False. A side handle stretches the picture. Drag a corner to keep its shape."},
            {"type": "quiz", "ask": "Which of these is the best job for a table?",
             "options": ["The opening times of four shops", "A letter to your aunt", "The title of a story", "A photo of a beach"],
             "answer": 0, "explain": "Four shops have the same kinds of facts: a name, an opening time and a closing time. That fits in rows and columns."},
            {"type": "quiz", "ask": "Your guide has a new heading. How do you get it into the contents list?",
             "options": ["Update the entire table", "Update page numbers only", "Type it in the list yourself", "Save the document again"],
             "answer": 0, "explain": "Update entire table reads all your headings again. Page numbers only does not add new words."},
            {"type": "quiz", "ask": "Why do you keep the .docx file after you make a PDF?",
             "options": ["It is much easier to change", "It is always a smaller file", "A PDF stops working after a month", "A PDF cannot be printed"],
             "answer": 0, "explain": "The .docx file is for you, when you want to change something. The PDF is for your readers."},
            {"type": "fill", "ask": "One last time: complete the sentences.",
             "code": ["Think about your [[audience]].", "Write an [[outline]].", "Type a [[draft]].", "Then [[proofread]] it."],
             "extra": ["ribbon", "footer"],
             "explain": "These four steps work for a guide, a report, a letter or a story."},
            {"type": "code", "project": True, "title": "Project part 1: the text",
             "html": "<p>Here is the draft of <strong>Gull Point: A Visitor\u2019s Guide</strong>. All the words are there. Give them their shape.</p>"
                     "<ol><li>First line: the style <strong>Title</strong>.</li><li><strong>Welcome</strong>, <strong>Places to Visit</strong>, <strong>Getting Around</strong> and <strong>Stay Safe</strong>: the style <strong>Heading 1</strong>.</li><li><strong>The Lighthouse</strong> and <strong>The Harbour</strong>: the style <strong>Heading 2</strong>.</li>"
                     "<li>The three things under <strong>Please bring:</strong> are a <strong>bulleted list</strong>.</li><li>The last three lines are steps, so make a <strong>numbered list</strong>.</li></ol>",
             "doc": doc(*WORDS, tools=["select", "style", "list"]),
             "hint": "Click in a heading and click its style. For a list, click at the start of its first line, hold Shift and click at the end of its last line. Then click Bullets or Numbering.",
             "checks": [style_is(1, "Title", "The first line"), *[style_is(n[t], "Heading 1", t) for t in ("Welcome", "Places to Visit", "Getting Around", "Stay Safe")], *[style_is(n[t], "Heading 2", t) for t in ("The Lighthouse", "The Harbour")],
                        par("The things to bring are a bulleted list", "{got}. Select the three things and click Bullets.", paras=[n[THINGS[0]], n[THINGS[-1]]], list="bullet"), par("The last three lines are a numbered list", "{got}. Select the last three lines and click Numbering.", paras=[n[TROUBLE[0]], n[TROUBLE[-1]]], list="number"),
                        par("\u201cPlease bring:\u201d is not in a list", "This line should be normal text. It is {got}. Click in the line and click Bullets to take it out of the list.", para=n["Please bring:"], list="none"), chk("text", "The words have not changed", "Some words are different from the start. Click Undo, or Reset page.", is_=" ".join(WORDS)), NO_BLANK],
             "solution": [*WORDS, "[Style line 1: Title]", *[f"[Style line {n[t]}: Heading 1]" for t in ("Welcome", "Places to Visit", "Getting Around", "Stay Safe")], *[f"[Style line {n[t]}: Heading 2]" for t in ("The Lighthouse", "The Harbour")],
                          f"[Paragraph lines {n[THINGS[0]]}-{n[THINGS[-1]]}: Bullets]", f"[Paragraph lines {n[TROUBLE[0]]}-{n[TROUBLE[-1]]}: Numbering]"]},
            {"type": "code", "project": True, "title": "Project part 2: pictures, table and pages",
             "html": "<p>The text is ready, and a boat is already in its place. Now finish the guide.</p>"
                     "<ol><li>Click at the start of <strong>The lighthouse was built in 1874</strong> and insert the <strong>Lighthouse</strong>. Make it about <strong>4 cm</strong> wide, choose <strong>Square, picture on the right</strong>, and write <strong>alt text</strong>.</li>"
                     "<li>Click the <strong>boat</strong> and insert a <strong>caption</strong>, such as <strong>A boat in the harbour</strong>.</li>"
                     "<li>Under the line about the ferry, insert this table. Make the top row <strong>bold</strong>.</li></ol>"
                     "<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Ferry</th><th scope=\"col\">Leaves</th><th scope=\"col\">Comes back</th></tr></thead><tbody><tr><td>First</td><td>9:30</td><td>11:30</td></tr><tr><td>Last</td><td>2:30</td><td>4:30</td></tr></tbody></table>"
                     "<ol start=\"4\"><li>Start a new page at <strong>Places to Visit</strong> and at <strong>Getting Around</strong>.</li><li>Put a page number at the <strong>bottom</strong>, in the <strong>center</strong>.</li><li>Insert a contents list on the empty line under the title.</li><li>Save the guide as a <strong>PDF</strong> called <strong>gull-point-guide</strong> in the folder <strong>School</strong>.</li></ol>",
             "doc": doc(*TEXT, tools=["select", "biu", "pic", "size", "wrap", "alt", "caption", "table", "rows", "design", "break", "number", "contents", "print", "pdf"], save={**PRACTICE, "name": "Document1"}),
             "hint": "Go through the list from top to bottom. While the lighthouse is selected, use Width, Wrap Text and Alt Text. For the table, click at the end of the line about the ferry. If you change something after the contents list, click Update Table and save the PDF again.",
             "checks": [PIC("lighthouse", "The lighthouse is at the start of the text about it", "lighthouse {got}. Put the cursor before \u201cThe lighthouse was built\u201d, then insert it.", after=n[SEE] - 1), PIC("lighthouse", "The lighthouse is about 4 cm wide and not stretched", "lighthouse {got}. Click Reset Picture & Size, then type 4 for the width.", width_min=3.5, width_max=4.5, stretched=False),
                        PIC("lighthouse", "The words go around the lighthouse, which is on the right", "lighthouse {got}. Choose Square, picture on the right.", side="right"), PIC("lighthouse", "The lighthouse has good alt text", "lighthouse {got}. Say what the picture shows, with the word lighthouse in it.", alt=["lighthouse"]),
                        chk("caption", "The boat has a caption", "The boat {got}. Click it, click Insert Caption and write about the boat or the harbour.", name="boat", has=["boat", "harbour", "harbor", "sail"]),
                        cells(*TIMES, label="The table has the ferry times", fail="It should have the same words as the table above, in the same cells."), TB("The top row is bold, and Header Row is on", "Select the top row and click B. Then check that Header Row is on.", head=True, head_look={"bold": True}),
                        new_page("Places to Visit"), new_page("Getting Around"), breaks(2), P("The page number is at the bottom, in the center", "Click Page Number, then Bottom of Page, Center.", number="bottom center"),
                        TOC_OK(1, "Put it on the empty line under the title. If it is there already, click Update Table, then Update entire table."), NO_BLANK,
                        chk("pdf", "The finished guide is saved as a PDF called gull-point-guide in School", "Your PDF {got}. Click Save As, and choose PDF under Save as type.", name="gull-point-guide", folder="School")],
             "solution": [*DONE, f"[Insert Lighthouse at the start of line {n[SEE]}]", "[Picture Lighthouse: 4 cm wide, Square right]", "[Alt text Lighthouse: A red and white lighthouse on a rock by the sea]", "[Caption Sailing boat: A boat in the harbour]", "[Header Row on]", "[Row 1: Bold]", "[Page number: Bottom of Page, Center]", "[Save as PDF gull-point-guide in School]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and make the same guide in the real program. The practice file has the plain text from part 1.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Save our two pictures on your computer: <a href=\"../files/word-course/lighthouse-picture.png\" download>the lighthouse</a> and <a href=\"../files/word-course/boat-picture.png\" download>the boat</a>.</li>"
                     "<li>Add the styles and the two lists, as in part 1.</li><li>Click before <strong>The lighthouse was built</strong>. Click <strong>Insert</strong> &gt; <strong>Pictures</strong> &gt; <strong>This Device</strong> and choose the lighthouse. Set the width to 4 cm, choose <strong>Wrap Text</strong> &gt; <strong>Square</strong>, and drag it to the right.</li>"
                     "<li>Press <kbd>Enter</kbd> after the text about the harbour and insert the boat. Use <strong>Crop</strong> to hide the bin on the left, and make the picture 7 cm wide. Click <strong>References</strong> &gt; <strong>Insert Caption</strong>.</li><li>Write alt text for both pictures.</li>"
                     "<li>Insert the ferry table, the two page breaks and the page number.</li><li>Press <kbd>Enter</kbd> after the title and give the new line the style <strong>Normal</strong>. Click <strong>References</strong> &gt; <strong>Table of Contents</strong> &gt; <strong>Automatic Table 1</strong>.</li>"
                     "<li>Click <strong>Review</strong> &gt; <strong>Check Accessibility</strong>. Then look at every page with <kbd>Ctrl</kbd> + <kbd>P</kbd>.</li><li>Save the file as <strong>gull-point-guide</strong>, and then as a <strong>PDF</strong>.</li></ol>"
                     "<p>Then open the model answer to compare.</p>"},
            {"type": "learn", "title": "Now make your own guide",
             "html": "<p>Make a guide to the place where <strong>you</strong> live, in Word. Two or three pages are enough. This page cannot check it, so use the checklist:</p>"
                     "<ul><li>I know who my readers are.</li><li>I have a title and at least three headings, all with real styles.</li><li>I have a bulleted or numbered list.</li><li>I have a picture that I am allowed to use. It has alt text and is not stretched.</li><li>I have a table with a header row.</li>"
                     "<li>I have page numbers and a contents list, and I updated the list.</li><li>I read every page slowly, and a friend read it too.</li><li>I saved a .docx file and a PDF.</li></ul>"
                     "<p>If you share your guide, leave out your home address and phone number, and ask people before you use a photo of them.</p>"},
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now plan, write, check and share a real document. Choose what to learn next:</p>"
                     "<ul><li><a href=\"../excel-course/index.html\"><strong>Excel Basic</strong></a>: spreadsheets for beginners. Learn to add up numbers and make charts.</li><li><a href=\"../html-course/index.html\"><strong>HTML Basic</strong></a>: build your first web pages.</li>"
                     "<li><strong>Word Intermediate (for IGCSE ICT)</strong>: <em>Coming soon.</em></li><li><a href=\"../powerpoint-course/index.html\"><strong>PowerPoint Basic</strong></a>: presentations for beginners. Learn to make slides and run a slide show.</li></ul>"
                     "<p>Click <strong>Finish lesson</strong> to get your certificate.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 3, 1, 0, 2, 1, 3, 2, 0, 1, 2, 0, 3, 1, 0, 2]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-9.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-9.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
