"""Builds content/word-course/section-5.json (Word Basic, Section 5 Styles). Run: python3 scripts/make_word_section5.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes5.py. Practice files: scripts/make_word_practice.py 5.

Checked on 22 Dec 2026 against Microsoft support: Keyboard shortcuts in Word, Windows and Mac (Heading 1, Heading 2, Normal), Add a heading in a Word
document, Use the Navigation pane in Word (View > Navigation Pane, Ctrl + F, dragging headings), Making documents accessible, Make your Word documents
accessible (heading order), Using scan mode (Narrator: 1 and 2 jump to the next heading of that level). Update to Match Selection and dragging in Word for
Windows only: Microsoft Q&A. Sizes 12, 20 and 16 pt: office-watch.com. Juggling on the wall of an Egyptian tomb about 4,000 years ago: laopera.org, Wikipedia."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img
from make_word_section4 import par, same_words

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Style": "A set of formats with a name. It can set the font, size, colour and spacing in one click.",
    "Styles gallery": "The box of styles on the Home tab.",
    "Title": "The style for the name of the whole document.",
    "Heading 1": "The style for the name of each main part.",
    "Heading 2": "The style for a smaller part inside a main part.",
    "Normal": "The style for ordinary text. Word uses it until you choose another style.",
    "Update to Match Selection": "Changes a style so that it looks like the text you selected.",
    "Navigation pane": "A list of your headings at the side of the page. Click a heading to go to it.",
    "Screen reader": "A program that reads aloud what is on the screen. Many people who are blind or have low vision use one.",
    "Heading level": "Shows how important a heading is. Heading 1 is the top level, and Heading 2 is the level below it.",
}
REM = {
    1: ["Use the same style for headings of the same kind, so that they all match."],
    2: ["Use Title once, at the top. Use Heading 1 for main parts and Heading 2 for smaller parts inside them.", "Press Ctrl + Alt + 1 for Heading 1, Ctrl + Alt + 2 for Heading 2 and Ctrl + Shift + N for Normal."],
    3: ["Change the style, not each heading. The other headings with that style change too."],
    4: ["Only text with a heading style shows in the Navigation pane. Big, bold text does not."],
    5: ["Big, bold text is not a heading to a screen reader. Use a heading style.", "Do not skip a level. Put Heading 2 under a Heading 1."],
}
# The styles as in STYLES in js/word-course.js: [name, look, paragraph format]
STYLES = {"t": ["Title", "s:28", "st:title ls:1 sa:4"], "h1": ["Heading 1", "s:20 c:teal", "st:h1 sb:18 sa:4"], "h2": ["Heading 2", "s:16 c:teal", "st:h2 sb:8 sa:4"]}


def term(word):
    return {"word": word, "say": T[word]}


def styled(t, key, look=None):
    """A paragraph in a style ("t" Title, "h1", "h2"), such as styled("Food", "h1"). look: when it looks different from its style."""
    return {"t": t, "look": look or STYLES[key][1], "f": STYLES[key][2]}


def plain(t):
    return t if isinstance(t, str) else t["t"]


def is_(n, name, words):   # paragraph n has a style
    return par(f"{words} has the style {name}", f"{words} should have the style {name}. It is {{got}}.", n, style=name)


def look(name, label, **f):   # the style itself has these formats
    return chk("style_look", label, f"The style {name} {{got}}. Change the look of one heading, then use Update {name} to Match Selection.", style=name, is_=f)


ORDER = chk("heading_order", "No level is skipped", "Check the order of your headings: {got}.")

# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
GALLERY = {"path": "Home > Styles", "note": "Click in the heading, then click a style. You do not have to select the text. If you select only a few words, Word may change only those words. Click the small arrow at the side of the box to see more styles."}
KEYS = {"path": "Home > Styles", "win": "Ctrl + Alt + 1 (Heading 1), Ctrl + Alt + 2 (Heading 2), Ctrl + Shift + N (Normal)", "mac": "Command + Option + 1 or 2, Command + Shift + N",
        "note": "Title has no keys of its own. On our page, use the button for Normal: in a browser, <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>N</kbd> can open a new window."}
UPDATE = {"path": "Home > Styles", "mouse": "Right-click the style, then click Update Heading 1 to Match Selection", "note": "On our page you can also click the small arrow beside the style. In Word, <strong>Modify</strong> in the same menu opens a box where you can change the style too."}
NAV = {"path": "View > Navigation Pane", "win": "Ctrl + F", "note": "Click <strong>Headings</strong> at the top of the pane. In Word for Windows, you can also drag a heading in the pane to move that whole part. This does not work on a Mac."}
READER = {"path": "Home > Styles", "note": "Windows has a free screen reader called Narrator. When its scan mode is on, <kbd>1</kbd> jumps to the next Heading 1 and <kbd>2</kbd> jumps to the next Heading 2."}

CAMP = [styled("Camp Handbook", "t"), "Read this before we leave. Keep it in your bag.",
        styled("Arriving", "h1"), "The bus stops at the gate. Walk up the path to the big red barn.", "Tell a leader that you are there. You get a name card and a map.", "Put your phone in the box at the desk if you want us to look after it.",
        styled("Tents", "h1"), "Four people sleep in each tent. The list is on the barn door.", styled("Your bed", "h2"), "Bring a sleeping bag. The camp has mats and pillows.", styled("Quiet time", "h2"), "Lights go out at 21:00. Please whisper after that.",
        styled("Food", "h1"), "We cook on a fire when it is dry, and in the barn when it rains.", styled("Breakfast", "h2"), "Breakfast is at 8:00. There is porridge, bread and fruit.", styled("Dinner", "h2"), "Each tent cooks once. Your day is on the list in the kitchen.",
        styled("Lake", "h1"), "Swim only when a leader is there. Everyone wears a life jacket in the boats.", "Hang wet towels on the line, not on the tents.",
        styled("Going home", "h1"), "The bus leaves at 15:00 on Sunday. Pack before lunch.", "Look for lost things on the table in the barn."]


def lessons():
    out = []
    S, U, N = ["select", "style"], ["select", "font", "biu", "colour", "style", "update"], ["select", "style", "nav"]

    # ---------- Lesson 1 ----------
    out.append({
        "id": "what-a-style-is", "title": "What a Style Is",
        "summary": "Give a heading its size, colour and spacing with one click, and make all your headings match.",
        "steps": [
            {"type": "learn", "title": "Many formats in one click",
             "html": "<p>To make a good heading you could change the size, then the colour, then the space around it. A <strong>style</strong> does all of that at once.</p><!--term-->"
                     "<p>In Word, you choose a style from the <strong>Styles gallery</strong>.</p><!--term-->"
                     "<p>Try it: click anywhere in <strong>New members</strong> and click the <strong>Heading 1</strong> button. Then do the same in <strong>Meeting times</strong>.</p>",
             "terms": [term("Style"), term("Styles gallery")], "image": img("one-click-many-formats"),
             "doc": doc("New members", "Everyone is welcome. You do not have to be good at chess.", "Meeting times", "We play on Mondays and Thursdays after school.", tools=S),
             "after": "<p>Each heading took one click. A style changes the <strong>whole paragraph</strong> the cursor is in.</p>",
             "word": GALLERY, "cheat": [{"code": "Home > Styles", "say": "The Styles gallery"}]},
            {"type": "quiz", "ask": "What is a style?",
             "options": ["A set of formats with a name", "A kind of printer paper", "A copy of your document", "A list of spelling mistakes"],
             "answer": 0, "explain": "A style such as Heading 1 has a font, a size, a colour and spacing. One click gives them all to a paragraph."},
            {"type": "learn", "title": "Which style is this?",
             "html": "<p>Every paragraph in Word has a style, even if you never chose one. The button of that style has a blue line around it.</p>"
                     "<p>Try it: click in each line of the page and look at the buttons. Which two lines have the same style?</p>",
             "image": img("one-style-many-headings"),
             "doc": doc(styled("Cakes", "h1"), "We need six cakes for the sale.", styled("Drinks", "h1"), "Bring juice, not cola.", tools=S),
             "after": "<p><strong>Cakes</strong> and <strong>Drinks</strong> both have the style Heading 1, so they look the same. The other two lines have the style Normal.</p>",
             "cheat": [{"code": "Click in a line", "say": "The Styles gallery shows its style"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the word bikes. Nothing is selected. You click Heading 1. What changes?",
             "doc": doc("Repair your bikes", "Bring your own tools if you can."),
             "options": ["All of the first line", "Only the word bikes", "Both lines", "Nothing at all"],
             "answer": 0, "explain": "With nothing selected, a style goes to the whole paragraph the cursor is in. The second line is another paragraph."},
            {"type": "fill", "ask": "Complete the sentences about styles.",
             "code": ["A [[style]] is a set of", "formats with a name. You find", "styles on the [[Home]] tab."],
             "extra": ["cursor", "View"],
             "explain": "The Styles gallery is on the Home tab, beside the Font and Paragraph buttons."},
            {"type": "code", "title": "Find the mistake: headings that do not match",
             "html": "<p>Somebody made these headings by hand, on three different days. They should all look the same.</p><ul><li>Give <strong>Tickets</strong>, <strong>Food</strong> and <strong>Parking</strong> the style <strong>Heading 1</strong>.</li><li>Do not change the other lines.</li></ul>",
             "doc": doc({"t": "Tickets", "look": "b s:18"}, "Buy them at the gate.", {"t": "Food", "look": "u s:14 c:red"}, "There are three food stalls.", {"t": "Parking", "look": "i s:22 c:blue"}, "Park behind the church.", tools=S),
             "hint": "Click in Tickets, then click the Heading 1 button. Do the same in Food and in Parking. The style takes the old formats away.",
             "checks": [is_(1, "Heading 1", "Tickets"), is_(3, "Heading 1", "Food"), is_(5, "Heading 1", "Parking"), look("Heading 1", "All the headings look the same", bold=False, italic=False, underline=False, size=20),
                        par("Buy them at the gate has not changed", "The line under Tickets should be Normal. It is {got}.", 2, style="Normal"), par("There are three food stalls has not changed", "The line under Food should be Normal. It is {got}.", 4, style="Normal"),
                        par("Park behind the church has not changed", "The line under Parking should be Normal. It is {got}.", 6, style="Normal")],
             "solution": ["Tickets", "Buy them at the gate.", "Food", "There are three food stalls.", "Parking", "Park behind the church.", "[Style lines 1, 3, 5: Heading 1]"]},
            {"type": "code", "title": "Your turn: a museum leaflet",
             "html": "<p>This leaflet has three headings, but you cannot see them. Find the three short lines that name a part, and give each one the style <strong>Heading 1</strong>.</p>",
             "doc": doc("The old boats", "The oldest boat was found under a field in 1931.", "The map room", "Here you can see how the coast has moved.", "The shop", "Buy a postcard or build a paper boat.", tools=S),
             "hint": "A heading is short, has no full stop and says what comes next. Look at lines 1, 3 and 5.",
             "checks": [is_(1, "Heading 1", "The old boats"), is_(3, "Heading 1", "The map room"), is_(5, "Heading 1", "The shop"), par("The first text is Normal", "The oldest boat line should be Normal. It is {got}.", 2, style="Normal"),
                        par("The second text is Normal", "The Here you can see line should be Normal. It is {got}.", 4, style="Normal"), par("The third text is Normal", "The Buy a postcard line should be Normal. It is {got}.", 6, style="Normal")],
             "solution": ["The old boats", "The oldest boat was found under a field in 1931.", "The map room", "Here you can see how the coast has moved.", "The shop", "Buy a postcard or build a paper boat.", "[Style lines 1, 3, 5: Heading 1]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "title-headings-and-normal", "title": "Title, Headings and Normal",
        "summary": "Choose the right style for the name of a document, its main parts, its smaller parts and its text.",
        "steps": [
            {"type": "learn", "title": "The title and the main parts",
             "html": "<p>The name at the top of a document has its own style, called <strong>Title</strong>.</p><!--term--><p>Each main part starts with a <strong>Heading 1</strong>.</p><!--term-->"
                     "<p>Try it: click in <strong>Our Street</strong> and click <strong>Title</strong>. Then give <strong>The people</strong> and <strong>The shops</strong> the style <strong>Heading 1</strong>.</p>",
             "terms": [term("Title"), term("Heading 1")], "image": img("title-headings-and-normal"),
             "doc": doc("Our Street", "Canal Street is short, but a lot happens here.", "The people", "Mr Adeyemi has lived at number 4 since he was born.", "The shops", "The baker opens at six in the morning.", tools=S),
             "after": "<p>Now you can see at once what the page is about and where each part starts.</p>",
             "word": KEYS, "cheat": [{"code": "Ctrl + Alt + 1", "say": "Heading 1 (Mac: Command + Option + 1)"}, {"code": "Title", "say": "Use it once, at the top"}]},
            {"type": "quiz", "ask": "A report has a name and five main parts. How many times do you use the style Title?",
             "options": ["Once", "Five times", "Six times", "Never"],
             "answer": 0, "explain": "Title is for the name of the whole document. The five main parts each get a Heading 1."},
            {"type": "learn", "title": "Smaller parts and ordinary text",
             "html": "<p>A long part can have smaller parts inside it. Each one starts with a <strong>Heading 2</strong>.</p><!--term--><p>Everything else is ordinary text.</p><!--term-->"
                     "<p>Try it: click after <strong>Pets</strong> and press <kbd>Enter</kbd>. Click <strong>Heading 2</strong> and type <strong>Cats</strong>. Press <kbd>Enter</kbd> and type <strong>Cats sleep a lot.</strong></p>",
             "terms": [term("Heading 2"), term("Normal")], "image": img("enter-after-a-heading"),
             "doc": doc(styled("Pets", "h1"), tools=S),
             "after": "<p>You did not have to click Normal. After a title or a heading, <kbd>Enter</kbd> goes back to ordinary text.</p>",
             "cheat": [{"code": "Ctrl + Alt + 2", "say": "Heading 2 (Mac: Command + Option + 2)"}, {"code": "Ctrl + Shift + N", "say": "Normal (Mac: Command + Shift + N)"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is at the end of the heading. You press Enter and type a sentence. Which style does the sentence have?",
             "doc": doc(styled("How to get there", "h1")),
             "options": ["Normal", "Heading 1", "Heading 2", "Title"],
             "answer": 0, "explain": "A heading is nearly always followed by ordinary text, so Word goes back to Normal for you."},
            {"type": "fill", "ask": "Which style does each part need?",
             "code": ["The name of the document:", "[[Title]]", "A main part: [[Heading 1]]", "A part inside a main part:", "[[Heading 2]]"],
             "extra": ["Normal"],
             "explain": "Title is for the whole document, Heading 1 for main parts and Heading 2 for smaller parts. Normal is for the text."},
            {"type": "code", "title": "Find the mistake: Title everywhere",
             "html": "<p>Somebody liked the big letters and used <strong>Title</strong> for every heading. The last line is a heading by mistake.</p>"
                     "<ul><li>Keep <strong>Looking After Bees</strong> as the Title.</li><li>Give <strong>What bees need</strong> and <strong>Dangers</strong> the style <strong>Heading 1</strong>.</li><li>Give the last line the style <strong>Normal</strong>.</li></ul>",
             "doc": doc(styled("Looking After Bees", "t"), styled("What bees need", "t"), "Bees need flowers, water and a dry place to sleep.", styled("Dangers", "t"), styled("Some sprays for the garden can kill bees.", "h1"), tools=S),
             "hint": "Click in a line, then click the right style. The last line is a whole sentence with a full stop, so it is ordinary text.",
             "checks": [is_(1, "Title", "Looking After Bees"), is_(2, "Heading 1", "What bees need"), is_(4, "Heading 1", "Dangers"), par("The line about flowers is Normal", "The line about flowers should be Normal. It is {got}.", 3, style="Normal"), par("The last line is Normal", "The last line should be Normal. It is {got}.", 5, style="Normal")],
             "solution": ["Looking After Bees", "What bees need", "Bees need flowers, water and a dry place to sleep.", "Dangers", "Some sprays for the garden can kill bees.", "[Style lines 2, 4: Heading 1]", "[Style line 5: Normal]"]},
            {"type": "code", "title": "Your turn: a sports day plan",
             "html": "<p>Give this plan the right styles.</p><ul><li><strong>Sports Day</strong> is the title.</li><li><strong>Morning</strong> and <strong>Afternoon</strong> are main parts.</li><li><strong>Running</strong>, <strong>Jumping</strong> and <strong>Team games</strong> are smaller parts.</li></ul><p>Leave the ordinary text as it is.</p>",
             "doc": doc("Sports Day", "Morning", "Running", "The first race starts at 9:15.", "Jumping", "Long jump is next to the sand pit.", "Afternoon", "Team games", "Each class plays three games.", tools=S),
             "hint": "Title for the first line. Heading 1 for Morning and Afternoon. Heading 2 for Running, Jumping and Team games.",
             "checks": [is_(1, "Title", "Sports Day"), is_(2, "Heading 1", "Morning"), is_(3, "Heading 2", "Running"), is_(5, "Heading 2", "Jumping"), is_(7, "Heading 1", "Afternoon"), is_(8, "Heading 2", "Team games"),
                        *[par(f"The line {w} is Normal", f"The line {w} should be Normal. It is {{got}}.", n, style="Normal") for n, w in ((4, "about the first race"), (6, "about long jump"), (9, "about three games"))]],
             "solution": ["Sports Day", "Morning", "Running", "The first race starts at 9:15.", "Jumping", "Long jump is next to the sand pit.", "Afternoon", "Team games", "Each class plays three games.",
                          "[Style line 1: Title]", "[Style lines 2, 7: Heading 1]", "[Style lines 3, 5, 8: Heading 2]"]},
        ]})

    # ---------- Lesson 3 ----------
    RED1 = "s:24 c:darkred"
    out.append({
        "id": "change-a-style", "title": "Change a Style Once",
        "summary": "Change the look of one heading, update the style, and watch all the other headings follow.",
        "steps": [
            {"type": "learn", "title": "One change for every heading",
             "html": "<p>You have a long report with thirty headings, and you want them all in red. You do not have to change thirty headings. You change the <strong>style</strong>.</p><!--term-->"
                     "<ol><li>Double-click the heading <strong>Rivers</strong> to select it.</li><li>Change its <strong>Font Color</strong> to <strong>Dark Red</strong>.</li><li>Click the small arrow beside <strong>Heading 1</strong>, or right-click the button.</li><li>Click <strong>Update Heading 1 to Match Selection</strong>.</li></ol>",
             "terms": [term("Update to Match Selection")], "image": img("update-to-match-selection"),
             "doc": doc(styled("Rivers", "h1"), "Rivers carry sand and stones to the sea.", styled("Lakes", "h1"), "The water in a lake moves slowly.", styled("Oceans", "h1"), "Oceans cover most of the Earth.", tools=U),
             "after": "<p>Step 2 changed one heading. Step 4 changed the style, so <strong>Lakes</strong> and <strong>Oceans</strong> turned red too.</p>",
             "word": UPDATE, "cheat": [{"code": "Right-click a style > Update to Match Selection", "say": "The style takes the look of the selected text"}]},
            {"type": "quiz", "ask": "Why is it better to change the style than to change each heading?",
             "options": ["All the headings change together", "The document gets shorter", "The headings become links", "It checks the spelling"],
             "answer": 0, "explain": "One change to the style reaches every heading that uses it, so you cannot forget one."},
            {"type": "learn", "title": "Each style changes on its own",
             "html": "<p>When you change Heading 1, only text with the style Heading 1 changes. Title, Heading 2 and Normal stay as they are.</p>"
                     "<p>Try it: double-click <strong>Kites</strong>. Make it <strong>bold</strong> and <strong>Purple</strong>, then update <strong>Heading 2</strong>. Watch <strong>Balloons</strong>. Then click in the last line and click <strong>Heading 2</strong>.</p>",
             "image": img("by-hand-or-with-a-style"),
             "doc": doc(styled("Things that fly", "h1"), styled("Kites", "h2"), "A kite needs wind.", styled("Balloons", "h2"), "Hot air is lighter than cold air.", "Paper planes", tools=U),
             "after": "<p>The new heading <strong>Paper planes</strong> got the new look at once. The Heading 1 did not change.</p>",
             "cheat": [{"code": "Ctrl + Z", "say": "Undo also takes back a change to a style"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select Bread, make it Green, and update Heading 1 to match. What happens?",
             "doc": doc(styled("Bread", "h1"), "Mix flour and water.", styled("Soup", "h1"), "Cut the onions."),
             "options": ["Bread and Soup are both green", "Only Bread is green", "The whole page is green", "Soup turns into Normal text"],
             "answer": 0, "explain": "Bread and Soup have the same style, so both get the new colour. The other lines are Normal and do not change."},
            {"type": "fill", "ask": "Put the steps in order.",
             "code": ["1. [[Change]] one heading.", "2. Right-click its [[style]].", "3. Click Update to Match", "   [[Selection]]."],
             "extra": ["Delete", "Printer"],
             "explain": "First make one heading look right. Then let the style copy it."},
            {"type": "code", "title": "Find the mistake: one forgotten heading",
             "html": "<p>Somebody changed the headings one by one, and forgot <strong>Winter</strong>. Repair it by changing the style.</p><ul><li>Click in <strong>Spring</strong>, which looks right.</li><li>Update <strong>Heading 1</strong> so that it matches.</li></ul>",
             "doc": doc(styled("Spring", "h1", RED1), "Plant the seeds.", styled("Summer", "h1", RED1), "Water the garden every evening.", styled("Autumn", "h1", RED1), "Pick the apples.", styled("Winter", "h1"), "Read a book about gardens.", tools=U),
             "hint": "Click in Spring. Then click the small arrow beside Heading 1 and choose Update Heading 1 to Match Selection.",
             "checks": [look("Heading 1", "The style Heading 1 is 24 pt and Dark Red", size=24, colour="Dark Red"), is_(1, "Heading 1", "Spring"), is_(3, "Heading 1", "Summer"), is_(5, "Heading 1", "Autumn"), is_(7, "Heading 1", "Winter"),
                        par("The other lines are Normal", "The line under Winter should be Normal. It is {got}.", 8, style="Normal")],
             "solution": ["Spring", "Plant the seeds.", "Summer", "Water the garden every evening.", "Autumn", "Pick the apples.", "Winter", "Read a book about gardens.", "[Change Heading 1: 24 pt, Dark Red]"]},
            {"type": "code", "title": "Your turn: new colours for the band",
             "html": "<p>The band wants a new look. Change the two styles, not the headings one by one.</p><ul><li><strong>Heading 1:</strong> bold, <strong>Dark Blue</strong>.</li><li><strong>Heading 2:</strong> <strong>Purple</strong>.</li></ul>",
             "doc": doc(styled("The band", "h1"), styled("Drums", "h2"), "Leo has played since he was five.", styled("Guitar", "h2"), "Aisha writes most of the songs.", styled("Next shows", "h1"), "We play in the park on 6 June.", tools=U),
             "hint": "Select The band, make it bold and Dark Blue, then update Heading 1. Next, select Drums, make it Purple and update Heading 2.",
             "checks": [look("Heading 1", "The style Heading 1 is bold and Dark Blue", bold=True, colour="Dark Blue"), look("Heading 2", "The style Heading 2 is Purple", colour="Purple"), is_(1, "Heading 1", "The band"), is_(2, "Heading 2", "Drums"), is_(4, "Heading 2", "Guitar"), is_(6, "Heading 1", "Next shows")],
             "solution": ["The band", "Drums", "Leo has played since he was five.", "Guitar", "Aisha writes most of the songs.", "Next shows", "We play in the park on 6 June.", "[Change Heading 1: Bold, Dark Blue]", "[Change Heading 2: Purple]"]},
        ]})

    # ---------- Lesson 4 ----------
    FAIR = [styled("Book Fair", "t"), "The fair is in the main hall on Friday.", styled("Selling books", "h1"), "Write the price in pencil on the first page.", {"t": "Buying books", "look": "b s:20"}, "Bring coins. We cannot take cards.",
            styled("Helpers", "h1"), "Helpers come at 8:30 to put out the tables.", {"t": "Clearing up", "look": "b s:20"}, "Books that are left go to the hospital."]
    out.append({
        "id": "navigation-pane", "title": "The Navigation Pane",
        "summary": "Open a list of your headings, jump to any part of a long document, and find headings that are not real.",
        "steps": [
            {"type": "learn", "title": "Jump to any part",
             "html": "<p>In a long document, scrolling takes time. The <strong>Navigation pane</strong> is faster.</p><!--term-->"
                     "<p>Try it: click the <strong>Navigation Pane</strong> button. Click <strong>Lake</strong> in the pane. Then click <strong>Breakfast</strong>. What time is breakfast?</p>",
             "terms": [term("Navigation pane")], "image": img("navigation-pane"), "doc": doc(*CAMP, tools=N),
             "after": "<p>Each click took you to that part, and the cursor went there too. Breakfast is at 8:00.</p>",
             "word": NAV, "cheat": [{"code": "View > Navigation Pane", "say": "Shows a list of your headings"}, {"code": "Click a heading in the pane", "say": "Goes to that part"}]},
            {"type": "quiz", "ask": "Your report is 40 pages long. What is the quickest way to get to the part called Results?",
             "options": ["Click Results in the Navigation pane", "Scroll until you see it", "Print the report and look for it", "Press Enter until you get there"],
             "answer": 0, "explain": "If Results has a heading style, it is in the pane. One click takes you there."},
            {"type": "learn", "title": "What shows in the pane",
             "html": "<p>The pane lists text with a <strong>heading style</strong>. Heading 2 is moved in a little, under its Heading 1. The Title does not show, and neither does ordinary text, even if it is big and bold.</p>"
                     "<p>Try it: <strong>Snacks</strong> looks like a heading, but it is not in the pane. Click in it and click <strong>Heading 1</strong>. Watch the pane.</p>",
             "image": img("what-shows-in-the-pane"),
             "doc": doc(styled("Film Night", "t"), styled("The film", "h1"), "We vote for the film on Tuesday.", {"t": "Snacks", "look": "b s:20"}, "Popcorn is free.", styled("Seats", "h1"), "Bring a cushion.", tools=N, navopen=True),
             "after": "<p>So the pane is also a good test. If a heading is missing from it, that heading does not have a heading style.</p>",
             "cheat": [{"code": "Missing from the pane?", "say": "Give it a heading style"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You open the Navigation pane for this page. Which lines does it list?",
             "doc": doc(styled("Our Trip", "t"), styled("The train", "h1"), "It leaves at 8:20.", {"t": "The hotel", "look": "b s:20"}, "We share rooms."),
             "options": ["Only The train", "The train and The hotel", "Our Trip and The train", "All five lines"],
             "answer": 0, "explain": "Only The train has a heading style. Our Trip is a Title, and The hotel is ordinary text made big and bold."},
            {"type": "quiz", "ask": "Dragging a heading in the pane moves that whole part of the document in Word for Windows.",
             "options": ["True", "False"], "answer": 0, "explain": "True. The heading and the text below it move together. In Word for Mac you cannot drag headings in the pane."},
            {"type": "code", "title": "Find the mistake: headings missing from the pane",
             "html": "<p>This page seems to have four headings. Open the <strong>Navigation pane</strong>: it lists only two.</p><p>Give the two missing ones the style <strong>Heading 1</strong>.</p>",
             "doc": doc(*FAIR, tools=N),
             "hint": "The pane shows Selling books and Helpers. Look at the page for two more lines that look like headings. Click in each one, then click Heading 1.",
             "checks": [is_(5, "Heading 1", "Buying books"), is_(9, "Heading 1", "Clearing up"), is_(3, "Heading 1", "Selling books"), is_(7, "Heading 1", "Helpers"), look("Heading 1", "All the headings look the same", bold=False, size=20),
                        is_(1, "Title", "Book Fair"), same_words(" ".join(plain(p) for p in FAIR))],
             "solution": [*(plain(p) for p in FAIR), "[Style lines 5, 9: Heading 1]"]},
            {"type": "code", "title": "Your turn: change the handbook",
             "html": "<p>The camp handbook has two changes. Use the <strong>Navigation pane</strong> to go to each part.</p>"
                     "<ul><li>In <strong>Quiet time</strong>, lights now go out at <strong>21:30</strong>.</li><li>In <strong>Going home</strong>, the bus now leaves at <strong>16:00</strong>.</li></ul>",
             "doc": doc(*CAMP, tools=N),
             "hint": "Open the pane and click Quiet time. Change 21:00 to 21:30. Then click Going home and change 15:00 to 16:00.",
             "checks": [chk("text", "Lights go out at 21:30", "In Quiet time, the line should be: Lights go out at 21:30. Please whisper after that. It is {got}.", para=12, is_="Lights go out at 21:30. Please whisper after that."),
                        chk("text", "The bus leaves at 16:00", "In Going home, the line should be: The bus leaves at 16:00 on Sunday. Pack before lunch. It is {got}.", para=23, is_="The bus leaves at 16:00 on Sunday. Pack before lunch."),
                        is_(11, "Heading 2", "Quiet time"), is_(22, "Heading 1", "Going home"), chk("paragraphs", "Nothing else is missing", "The page should have 24 paragraphs. Yours has {got}.", is_=24)],
             "solution": [plain(p).replace("21:00", "21:30").replace("15:00", "16:00") for p in CAMP]},
        ]})

    # ---------- Lesson 5 ----------
    ZOO = [styled("City Farm", "t"), styled("Opening hours", "h2"), "Open every day from 10 to 4.", styled("Animals", "h1"), styled("Goats", "h2"), "You can feed the goats at noon.", styled("Ducks", "h2"), "Please do not give them bread."]
    out.append({
        "id": "headings-and-screen-readers", "title": "Headings and Screen Readers",
        "summary": "Find out how headings help people who listen to a document, and put heading levels in a good order.",
        "steps": [
            {"type": "learn", "title": "Listening to a page",
             "html": "<p>Not everyone reads with their eyes. Some people listen to a document with a <strong>screen reader</strong>.</p><!--term-->"
                     "<p>You can look at a page and see where each part starts. A person who listens cannot see big letters. With real headings, they can jump from part to part. Without them, they may have to listen to everything.</p>",
             "terms": [term("Screen reader")], "image": img("what-a-screen-reader-says"),
             "after": "<p>So a heading style does two jobs. It changes how the text looks, and it tells the computer: this is a heading.</p>",
             "word": READER, "cheat": [{"code": "A heading style", "say": "Lets people who listen jump from part to part"}]},
            {"type": "quiz", "ask": "Why is big, bold text a problem for somebody who uses a screen reader?",
             "options": ["The program does not know it is a heading", "The program cannot read bold letters", "The program reads it too loudly", "The program leaves it out"],
             "answer": 0, "explain": "The words are read aloud like any other text. Only a heading style says that a new part starts."},
            {"type": "learn", "title": "Levels in a good order",
             "html": "<p>Headings have <strong>levels</strong>, like folders inside folders.</p><!--term-->"
                     "<p>Do not choose a heading because you like its size. Choose it for its level. If you want smaller letters, change the style.</p>"
                     "<p>Try it: <strong>Beaches</strong> is a main part, but it has the style Heading 2. Look at the pane: it seems to belong to <strong>Mountains</strong>. Give it the style <strong>Heading 1</strong>.</p>",
             "terms": [term("Heading level")], "image": img("heading-levels"),
             "doc": doc(styled("Mountains", "h1"), styled("Snow", "h2"), "There is snow until May.", styled("Beaches", "h2"), styled("Sand", "h2"), "The sand is black.", tools=N, navopen=True),
             "after": "<p>Now <strong>Beaches</strong> is a main part, and <strong>Sand</strong> belongs to it.</p>",
             "cheat": [{"code": "Heading 1, then Heading 2", "say": "Never start with a Heading 2"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "Somebody listens to this page and jumps to the next Heading 1 again and again. Which headings do they hear?",
             "doc": doc(styled("Summer", "h1"), styled("June", "h2"), "School ends.", styled("Winter", "h1"), styled("January", "h2"), "It snows."),
             "options": ["Summer and Winter", "June and January", "Summer and June", "All four headings"],
             "answer": 0, "explain": "Summer and Winter are the two Heading 1 lines. This lets people skip the smaller parts and find a main part quickly."},
            {"type": "fill", "ask": "Complete the sentences about heading levels.",
             "code": ["The top level is [[Heading 1]].", "Do not [[skip]] a level.", "Heading 2 goes [[under]] it."],
             "extra": ["print", "Normal"],
             "explain": "Start with Heading 1. A Heading 2 always belongs to the Heading 1 above it."},
            {"type": "code", "title": "Find the mistake: a level is skipped",
             "html": "<p>On this page, <strong>Opening hours</strong> is a main part. Somebody gave it the style Heading 2, because they wanted smaller letters. Now the page starts at the second level.</p><p>Give <strong>Opening hours</strong> the right style.</p>",
             "doc": doc(*ZOO, tools=N, navopen=True),
             "hint": "A main part needs Heading 1. Click in Opening hours and click Heading 1.",
             "checks": [ORDER, is_(2, "Heading 1", "Opening hours"), is_(4, "Heading 1", "Animals"), is_(5, "Heading 2", "Goats"), is_(7, "Heading 2", "Ducks"), is_(1, "Title", "City Farm")],
             "solution": [*(plain(p) for p in ZOO), "[Style line 2: Heading 1]"]},
            {"type": "code", "title": "Your turn: a page for every reader",
             "html": "<p>This page has only big, bold text. Give it real styles, so that everybody can find their way.</p><ul><li>One <strong>Title</strong>.</li><li>Two main parts: <strong>Joining</strong> and <strong>Borrowing</strong>.</li><li>Two smaller parts inside Borrowing: <strong>Books</strong> and <strong>Games</strong>.</li></ul>",
             "doc": doc({"t": "Your Library", "look": "b s:28"}, {"t": "Joining", "look": "b s:20"}, "It is free. Bring a letter with your address on it.", {"t": "Borrowing", "look": "b s:20"}, {"t": "Books", "look": "b s:16"}, "Keep up to ten books for three weeks.", {"t": "Games", "look": "b s:16"}, "Keep one game for one week.", tools=N),
             "hint": "Title for Your Library. Heading 1 for Joining and Borrowing. Heading 2 for Books and Games. Open the Navigation pane to check.",
             "checks": [is_(1, "Title", "Your Library"), is_(2, "Heading 1", "Joining"), is_(4, "Heading 1", "Borrowing"), is_(5, "Heading 2", "Books"), is_(7, "Heading 2", "Games"), ORDER,
                        *[par(f"The line {w} is Normal", f"The line {w} should be Normal. It is {{got}}.", n, style="Normal") for n, w in ((3, "about joining"), (6, "about ten books"), (8, "about one game"))]],
             "solution": ["Your Library", "Joining", "It is free. Bring a letter with your address on it.", "Borrowing", "Books", "Keep up to ten books for three weeks.", "Games", "Keep one game for one week.",
                          "[Style line 1: Title]", "[Style lines 2, 4: Heading 1]", "[Style lines 5, 7: Heading 2]"]},
        ]})

    # ---------- Lesson 6 ----------
    JUG = ["Juggling", "Juggling means throwing and catching several things, so that at least one is always in the air.", "What you need", "Three small beanbags are best for beginners. They do not roll away when you drop them.",
           "How to start", "Stand in front of a bed. The beanbags you drop land on it, so you do not have to bend down.", "One beanbag", "Throw it from hand to hand. Each throw goes up to the height of your eyes.",
           "Two beanbags", "Throw the first one. When it is at its highest point, throw the second one from your other hand.", "A very old hobby", "A painting in an Egyptian tomb shows people juggling. It is about 4,000 years old."]
    out.append({
        "id": "section-5-quiz-and-project", "title": "Quiz and Project: Hobby Fact Sheet",
        "summary": "Check what you learned in Section 5, then give a fact sheet about juggling real headings, first here on the page and then in Word.",
        "steps": [
            {"type": "learn", "title": "Section 5 in a nutshell",
             "html": "<ul><li>A <strong>style</strong> is a set of formats with a name. One click gives them all to a paragraph.</li><li><strong>Title</strong> is for the name of the document. <strong>Heading 1</strong> is for main parts and <strong>Heading 2</strong> for smaller parts inside them.</li>"
                     "<li><strong>Normal</strong> is for ordinary text.</li><li><strong>Update to Match Selection</strong> changes a style, and every heading that uses it.</li><li>The <strong>Navigation pane</strong> lists your headings. Click one to go to it.</li>"
                     "<li>Real headings help people who use a <strong>screen reader</strong>.</li></ul><p>Answer the questions below, then do the project.</p>"},
            {"type": "quiz", "ask": "Which style is best for a smaller part inside a main part?",
             "options": ["Heading 2", "Title", "Heading 1", "Normal"],
             "answer": 0, "explain": "Heading 1 is for main parts. A smaller part inside one of them gets a Heading 2."},
            {"type": "quiz", "ask": "Which keys give a paragraph the style Heading 1?",
             "options": ["Ctrl + Alt + 1", "Ctrl + 1", "Ctrl + Shift + N", "Ctrl + H"],
             "answer": 0, "explain": "Ctrl + Alt + 1 is Heading 1. Ctrl + 1 sets single line spacing, Ctrl + Shift + N is Normal and Ctrl + H opens Replace."},
            {"type": "quiz", "ask": "Text that is big and bold always shows in the Navigation pane.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The pane lists only text with a heading style."},
            {"type": "quiz", "ask": "You want all twenty headings of a report in blue. What is the best way?",
             "options": ["Change one, then update the style", "Change all twenty by hand", "Select the whole report and make it blue", "Type the headings again"],
             "answer": 0, "explain": "Update to Match Selection copies the new look to the style, so all the headings that use it change."},
            {"type": "quiz", "ask": "You press Enter at the end of a Heading 1. Which style does the new paragraph have?",
             "options": ["Normal", "Heading 1", "Heading 2", "Title"],
             "answer": 0, "explain": "Word expects ordinary text after a heading, so it goes back to Normal."},
            {"type": "quiz", "ask": "How do real headings help a person who uses a screen reader?",
             "options": ["They can jump from part to part", "The voice speaks more slowly", "The letters get bigger on the screen", "The pictures are read first"],
             "answer": 0, "explain": "The screen reader knows where each part starts, so the listener can go straight to the part they want."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A [[style]] can change every", "heading at once. The [[Navigation]]", "pane lists your headings."],
             "extra": ["Clipboard", "space"],
             "explain": "Styles keep headings the same. The Navigation pane uses them to make a list you can click."},
            {"type": "code", "project": True, "title": "Project: Hobby fact sheet",
             "html": "<p>This fact sheet has good facts but no real headings. Follow the steps.</p>"
                     "<ol><li>Give <strong>Juggling</strong> the style <strong>Title</strong>.</li><li>Give the three main parts the style <strong>Heading 1</strong>: <strong>What you need</strong>, <strong>How to start</strong> and <strong>A very old hobby</strong>.</li>"
                     "<li>Give the two smaller parts the style <strong>Heading 2</strong>: <strong>One beanbag</strong> and <strong>Two beanbags</strong>.</li>"
                     "<li>Change the style Heading 1 to <strong>24 pt</strong> and <strong>Purple</strong>, for all three main parts at once.</li><li>Open the <strong>Navigation pane</strong> and check that all five headings are in it.</li></ol>",
             "doc": doc(JUG[0], JUG[1], {"t": JUG[2], "look": "b s:16"}, JUG[3], {"t": JUG[4], "look": "u s:18"}, JUG[5], {"t": JUG[6], "look": "b"}, JUG[7], {"t": JUG[8], "look": "b"}, JUG[9], {"t": JUG[10], "look": "b s:16"}, JUG[11], tools=[*U, "nav"]),
             "hint": "Give every heading its style first. Then select What you need, make it 24 pt and Purple, click the small arrow beside Heading 1 and choose Update Heading 1 to Match Selection.",
             "checks": [is_(1, "Title", "Juggling"), is_(3, "Heading 1", "What you need"), is_(5, "Heading 1", "How to start"), is_(11, "Heading 1", "A very old hobby"), is_(7, "Heading 2", "One beanbag"), is_(9, "Heading 2", "Two beanbags"),
                        look("Heading 1", "The style Heading 1 is 24 pt and Purple", size=24, colour="Purple"), look("Heading 2", "The style Heading 2 has not changed", size=16, bold=False),
                        *[par(f"The text under {w} is Normal", f"The text under {w} should be Normal. It is {{got}}.", n, style="Normal") for n, w in ((2, "Juggling"), (4, "What you need"), (6, "How to start"), (8, "One beanbag"), (10, "Two beanbags"), (12, "A very old hobby"))],
                        NO_BLANK, same_words(" ".join(JUG))],
             "solution": [*JUG, "[Style line 1: Title]", "[Style lines 3, 5, 11: Heading 1]", "[Style lines 7, 9: Heading 2]", "[Change Heading 1: 24 pt, Purple]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and give the same fact sheet real headings in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click in <strong>Juggling</strong>. On the <strong>Home</strong> tab, click <strong>Title</strong> in the Styles gallery.</li><li>Click in each main part and press <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>1</kbd>.</li>"
                     "<li>Click in each smaller part and press <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>2</kbd>.</li><li>Select <strong>What you need</strong> and make it 24 pt and Purple. Right-click <strong>Heading 1</strong> in the gallery and click <strong>Update Heading 1 to Match Selection</strong>.</li>"
                     "<li>Click <strong>View</strong> &gt; <strong>Navigation Pane</strong> and check your five headings.</li><li>Save the file as <strong>juggling-fact-sheet</strong>.</li></ol>"
                     "<p>Then open the model answer to compare. Next, write a fact sheet about your own hobby.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3, 2, 0, 1, 3, 0, 2, 3, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-5.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-5.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
