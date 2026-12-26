"""Builds content/powerpoint-igcse/section-6.json (PowerPoint for IGCSE ICT, Section 6 Links and Buttons). Run: python3 scripts/make_powerpoint_igcse_section6.py

Tasks are as in Section 1. Links and action buttons: see part 6 at the top of js/powerpoint-igcse.js.
All data and tasks are original, and every email address ends in .example. Approved cards, Remember sentences and exam task: claude/powerpoint-igcse-sections-6-8-proposal.md.
Checked on 26 Dec 2026. Microsoft support: Insert > Link > Insert Link with Existing File or Web Page, Place in This Document, E-mail Address and ScreenTip; right-click a link > Edit Link or Remove Link; Insert > Shapes > Action Buttons opens Action Settings with
Hyperlink to; a picture gets an action with Insert > Action; links work in the slide show, and with Ctrl + click in Normal view. Mark schemes: 0417/02 Oct/Nov 2024 (a shape as an action button), 0417/02 Oct/Nov 2025 and the 2027 specimen (links)."""
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import same, saved, SAVE_IN  # noqa: E402
from make_powerpoint_igcse_section3 import exact, pic, shape  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

BASIC = "../powerpoint-course/"

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Hyperlink": "Words or an object that take you somewhere when you click. Also called a link.",
    "Place in This Document": "The choice for a link to a slide in the same presentation.",
    "External file": "A file outside your presentation, such as a document or a spreadsheet.",
    "Existing File or Web Page": "The choice for a link to a file or a website.",
    "Broken link": "A link that does not work any more, because the file was moved or has a new name.",
    "E-mail Address": "The choice for a link that starts a new email.",
    "Subject": "The short title of an email.",
    "ScreenTip": "Words that show when the mouse rests on a link.",
    "Action button": "A shape that does something when you click it, such as going to another slide.",
    "Action Settings": "The box where you choose what a button does.",
    "Hyperlink to": "The list in Action Settings with the places a button can go.",
    "Edit Link": "The command that changes where a link goes.",
    "Remove Link": "The command that takes a link away. The words stay.",
    "Test": "To try something and check that it works.",
}
REM = {
    1: ["Select only the words that the task names.", "Then choose Insert > Link > Place in This Document."],
    2: ["Keep the presentation and the linked file together.", "If you move one, move the other too."],
    3: ["Copy the email address exactly.", "One wrong letter breaks the link."],
    4: ["Click the edge of the picture or shape first, then add the link.", "A ScreenTip tells people where it goes."],
    5: ["First draw the button.", "Then choose Hyperlink to, and pick the slide that the task names."],
    6: ["Links work in the slide show.", "Start the show and click every link once."],
}

# "In PowerPoint" and "Exam tip" boxes
PLACE = {"path": "Insert > Link > Insert Link > Place in This Document", "win": "Ctrl + K", "note": "Click the slide in the list, then <strong>OK</strong>. The words turn blue and get a line under them. You can also right-click the selected words and choose <strong>Link</strong>."}
FILE = {"path": "Insert > Link > Insert Link > Existing File or Web Page", "note": "Click the file in the list, or type the address of a website in the <strong>Address</strong> box. PowerPoint stores the place of the file, not the file itself. So save both in the same folder before you make the link."}
MAIL = {"path": "Insert > Link > Insert Link > E-mail Address", "note": "PowerPoint puts <strong>mailto:</strong> in front of the address by itself. Leave it there. Type the <strong>Subject</strong> in the box under it."}
TIPBOX = {"path": "Insert > Link > Insert Link > ScreenTip", "note": "The <strong>ScreenTip</strong> button is at the top right of the box. Type the words, then click <strong>OK</strong> two times. The tip shows in the slide show, when the mouse rests on the link. On the slides here, the ScreenTip has its own field in the box."}
BUTTON = {"path": "Insert > Shapes > Action Buttons", "note": "They are at the bottom of the list. Draw one, and <strong>Action Settings</strong> opens by itself. Do you need another shape, such as a sun? Draw the shape, leave it selected and choose <strong>Insert</strong> &gt; <strong>Action</strong>. PowerPoint for the web has no action buttons."}
EDIT = {"mouse": "right-click the link, then click <strong>Edit Link</strong> or <strong>Remove Link</strong>.", "note": "In Normal view, a click on a link only puts the cursor in the words. Hold <kbd>Ctrl</kbd> and click to follow it, or run the slide show."}
TIP_WORDS = {"exam": True, "title": "Exam tip: only the words in the task", "note": "The task often puts the words for the link in <strong>bold</strong>. Link those words and no others. A link on the whole line can lose the mark."}
TIP_FILE = {"exam": True, "title": "Exam tip: file name", "note": "Do not give a file a new name after you link to it. If the task tells you to save it with a new name, do that first and make the link after that."}
TIP_MAIL = {"exam": True, "title": "Exam tip: copy and compare", "note": "Read the address in your box letter by letter and compare it with the task. The subject must be exact too, with the same capital letters."}
TIP_SHAPE = {"exam": True, "title": "Exam tip: the shape, not its words", "note": "If the task says <strong>link the picture</strong> or <strong>use the shape</strong>, select the object itself. When the cursor is in its words, only the words get the link."}
TIP_NAMED = {"exam": True, "title": "Exam tip: next is not a name", "note": "The task names a slide. <strong>Next Slide</strong> may go there today, but not after a slide moves. Choose <strong>First Slide</strong>, <strong>Last Slide</strong> or <strong>Slide\u2026</strong> and pick the title."}
TIP_TEST = {"exam": True, "title": "Exam tip: one minute for a test", "note": "Run the slide show and click every link. A link that goes to the wrong slide looks the same as a good one on paper, but your evidence shows it."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def enc(t):   # as enc() in js/powerpoint-igcse.js
    return quote(t, safe="-_.").replace("~", "%7E")


def ln(words, to, before="", after="", tip=""):   # a line with a link on some of its words
    return {"t": before + words + after, "m": [x for x in ([len(before), ""], [len(words), "ln:" + to + ("~" + enc(tip) if tip else "")], [len(after), ""]) if x[0]]}


def link(label, n, words=None, of=None, **kw):
    return {**chk("link", label, "{got}.", slide=n), **({"words": words} if words else {"of": of}), **kw}


def tidy(n):
    return chk("tidy", f"Slide {n}: nothing overlaps", "{got}.", slide=n)


SHOW = ["show", "link"]
TESTED = chk("tested", "You clicked every link in the slide show", "{got}.")

# Decks (all made up)
WALK = first("Winter Lantern Walk", "Bring a light and a friend")
ROUTE = slide("The route", "Start at the old mill", "Walk along the river", "Finish at the bridge")
MAKE = slide("Make a lantern", "A glass jar", "Coloured paper", "A small light")
WHEN = slide("When and where", "Friday at six", "Meet at the old mill")
BOATS = first("Paper Boat Race", "Fold it, float it, win it")
FOLD = slide("How to fold a boat", "Use one sheet of paper", "Fold it in half two times")
BEES = first("The Bee Garden", "Flowers for busy bees")
PLANTS = slide("What to plant", "Lavender", "Sunflowers", "Clover")
NIGHT = first("Night Bus Guide", "Get home after ten")
PARK = first("Ramp Street Skate Park", "Wheels, ramps and helmets")
RULES = slide("Park rules", "Wear a helmet", "One rider on the ramp")
LESSONS = slide("Learn to skate", "Lessons on Saturday", "We lend you a board")

# The exam task, as Mark approved it
KETTLE = [first("Copper Kettle Cooking School", "Learn to cook with us"), slide("Our courses", "Start with our bread course for beginners", "Then try soups and stews", "End with a cake"), slide("Bread for beginners", "Four evenings in March", "You take your bread home"),
          slide("Prices", "Each evening has one low price", "See the full price list for groups"), slide("Contact us", "Email the school with your question", "We answer in one day"), slide("See you soon", "Bring an apron", "We have everything else")]
APPLE = pic("apple", 27, 1.6, 4.5, 4.5, alt="A red apple")
KETTLE[0] = {**KETTLE[0], "pics": [APPLE]}
KETTLE_STEPS = ['[Link "bread course", slide 2: slide 3]', '[Link "full price list", slide 4: file price-list.pdf]', '[Link "Email the school", slide 5: email hello@copperkettle.example, subject Course question]', "[Link Apple, slide 1: slide 2, ScreenTip See our courses]",
                "[Insert Sun on slide 6]", "[Shape Sun 1, slide 6: 4 cm high, 4 cm wide, 28.5 cm from the left, 14 cm from the top]", "[Action Sun 1, slide 6: First Slide]"]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    plan = slide("Plan your evening", "See the route before you go", "Learn how to make a lantern", "Wear warm shoes")
    walk = [WALK, plan, ROUTE, MAKE, WHEN]
    out.append({
        "id": "link-text-to-another-slide", "title": "Link Text to Another Slide",
        "summary": "Make a few words into a link that jumps to a slide in the same presentation.",
        "steps": [
            {"type": "learn", "title": "Jump to any slide",
             "html": "<p>A slide show usually goes from one slide to the next. A link lets you jump.</p><!--term--><!--term-->",
             "terms": [term("Hyperlink"), term("Place in This Document")], "image": img("four-places-for-a-link"), "powerpoint": PLACE,
             "cheat": [{"code": "Insert > Link", "say": "Make a link from the words or the object that you selected"}, {"code": "Ctrl + K", "say": "The same, with the keyboard"}]},
            {"type": "quiz", "ask": "The task says: link the text \u201cfull menu\u201d to slide 5. The line on the slide is \u201cLook at our full menu here\u201d. What do you select?",
             "options": ["full menu", "Look at our full menu here", "The whole text box", "The title of slide 5"],
             "answer": 0, "explain": "Select only the words that the task names."},
            {"type": "learn", "title": "Make your first link",
             "html": "<p>Try it:</p><ol><li>On slide 2, select the words <strong>the route</strong>. A double-click selects one word; drag for more.</li><li>Click <strong>Link</strong>. <strong>Place in This Document</strong> is open.</li><li>Choose <strong>Slide 3: The route</strong>, then <strong>OK</strong>. The words are blue now.</li><li>Click <strong>From Current Slide</strong> and click the link.</li></ol>",
             "deck": deck(*walk, tools=SHOW, at=2),
             "after": "<p>While you edit, a click on the link does nothing. It works in the slide show.</p>", "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "In the slide show, Mina clicks the blue words. Which slide comes next?",
             "deck": deck(WALK, slide("Plan your evening", ln("make a lantern", "s4", "Learn how to ")), ROUTE, MAKE),
             "options": ["The slide the link points to", "Always the next slide", "Always the first slide", "The end of the show"],
             "answer": 0, "explain": "The link says where to go. A click beside the link still brings the next slide."},
            {"type": "fill", "ask": "Complete the steps for a link to a slide.",
             "code": ["[[Select]] the words.", "Insert > [[Link]].", "Place in This [[Document]].", "Choose the [[slide]]. OK."],
             "extra": ["Delete", "folder"], "explain": "Selecting comes first. The link goes on what you selected."},
            {"type": "code", "title": "Find the mistake: too many words",
             "html": "<p>The task was: link only the words <strong>the route</strong> to the slide <strong>The route</strong>.</p><p>Somebody linked the whole line. Remove that link, then link only the two words.</p>",
             "deck": deck(WALK, {**plan, "body": [ln("See the route before you go", "s3"), *plan["body"][1:]]}, ROUTE, MAKE, WHEN, tools=SHOW, at=2), "powerpoint": TIP_WORDS,
             "hint": "Click in the blue line, then Remove Link. Now select only: the route. Click Link and choose slide 3.",
             "checks": [link("Only the words \u201cthe route\u201d have the link", 2, "the route"), link("The link goes to the slide The route", 2, "the route", to="s3"), same(*walk)],
             "solution": lines(walk, '[Remove Link "See the route before you go", slide 2]', '[Link "the route", slide 2: slide 3]')},
            {"type": "code", "title": "Your turn: two links",
             "html": "<ol><li>Slide 2: link only the words <strong>make a lantern</strong> to the slide <strong>Make a lantern</strong>.</li><li>Slide 4: link only the words <strong>small light</strong> to the slide <strong>When and where</strong>.</li><li>Save the file as <strong>lanterns</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*walk, tools=SHOW, save=SAVE_IN, at=2),
             "hint": "Select the words, click Link and choose the slide by its title. On slide 4, leave the letter A out.",
             "checks": [link("Slide 2: \u201cmake a lantern\u201d goes to Make a lantern", 2, "make a lantern", to="s4"), link("Slide 4: \u201csmall light\u201d goes to When and where", 4, "small light", to="s5"), saved("lanterns")],
             "solution": lines(walk, '[Link "make a lantern", slide 2: slide 4]', '[Link "small light", slide 4: slide 5]', "[Save as lanterns in Paper 2]")},
        ]})

    # ---------- Lesson 2 ----------
    enter = slide("Enter the race", "Fill in the entry form", "Read the race rules first", "Bring your boat on Sunday")
    docs = ["entry-form-2027.docx", "race-rules.pdf"]
    out.append({
        "id": "link-to-a-file", "title": "Link to a File",
        "summary": "Open a document from a slide, and learn why such a link can break.",
        "steps": [
            {"type": "learn", "title": "A way out of the presentation",
             "html": "<p>A link can open another file, such as a price list or a form.</p><!--term--><!--term-->",
             "terms": [term("External file"), term("Existing File or Web Page")], "powerpoint": FILE,
             "cheat": [{"code": "Existing File or Web Page", "say": "Link to a file or a website"}]},
            {"type": "learn", "title": "Why links break",
             "html": "<p>The link remembers the name of the file and the place where it was.</p><!--term--><p>What breaks a link?</p><ul><li>The file gets a new name.</li><li>The file goes to another folder.</li><li>You send only the presentation to a friend.</li></ul>",
             "terms": [term("Broken link")], "image": img("why-a-link-breaks"), "remember": REM[2]},
            {"type": "quiz", "ask": "Your presentation has a link to menu.docx. You copy only the presentation to a memory stick. What happens on another computer?",
             "options": ["The link is broken", "The link works", "The menu opens in PowerPoint", "The words of the link are gone"],
             "answer": 0, "explain": "The file menu.docx is not on the memory stick, so there is nothing to open. Copy both files."},
            {"type": "learn", "title": "Link to a form",
             "html": "<p>On the slides here, the box shows the files in the folder of the presentation.</p><p>Try it:</p><ol><li>Select the words <strong>entry form</strong>.</li><li>Click <strong>Link</strong>, then <strong>Existing File or Web Page</strong>.</li><li>Choose <strong>entry-form-2027.docx</strong>, then <strong>OK</strong>.</li><li>Run the show from this slide and click the link. A message says what would open.</li></ol>",
             "deck": deck(BOATS, enter, tools=SHOW, docs=docs, at=2)},
            {"type": "fill", "ask": "Complete the sentences about files.",
             "code": ["A file outside the slides is", "an [[external]] file.", "Keep both files in one", "[[folder]]. A new file name", "[[breaks]] the link."],
             "extra": ["internal", "repairs"], "explain": "The link stores only the name and the place."},
            {"type": "code", "title": "Find the mistake: a new name",
             "html": "<p>The link on <strong>entry form</strong> worked last year. Then the file got a new name.</p><p>Run the slide show and click the link: it is broken. Then edit the link, so that it goes to the file that is in the folder now.</p>",
             "deck": deck(BOATS, {**enter, "body": [ln("entry form", "f.entry-form-2026.docx", "Fill in the "), *enter["body"][1:]]}, FOLD, tools=SHOW, docs=docs, at=2), "powerpoint": TIP_FILE,
             "hint": "Click in the blue words, then Link. The box opens as Edit Hyperlink. Choose the entry form of 2027 in the list, then OK.",
             "checks": [link("\u201centry form\u201d goes to the file entry-form-2027.docx", 2, "entry form", file="entry-form-2027.docx"), same(BOATS, enter, FOLD)],
             "solution": lines([BOATS, enter, FOLD], '[Link "entry form", slide 2: file entry-form-2027.docx]')},
            {"type": "code", "title": "Your turn: rules and folding",
             "html": "<ol><li>Slide 2: link only the words <strong>race rules</strong> to the file <strong>race-rules.pdf</strong>.</li><li>Slide 2: link only the word <strong>boat</strong> to the slide <strong>How to fold a boat</strong>.</li><li>Run the slide show and <strong>click both links</strong>.</li><li>Save the file as <strong>boat-race</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(BOATS, enter, FOLD, tools=SHOW, docs=docs, save=SAVE_IN, at=2),
             "hint": "Two kinds of link: Existing File or Web Page for the rules, Place in This Document for the boat. In the show, the link to the file shows a message and the show stays on the slide.",
             "checks": [link("\u201crace rules\u201d goes to race-rules.pdf", 2, "race rules", file="race-rules.pdf"), link("\u201cboat\u201d goes to the slide How to fold a boat", 2, "boat", to="s3"), TESTED, saved("boat-race")],
             "solution": lines([BOATS, enter, FOLD], '[Link "race rules", slide 2: file race-rules.pdf]', '[Link "boat", slide 2: slide 3]', "[Test all the links]", "[Save as boat-race in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    ask = slide("Ask us", "Write to the garden team", "We answer on Monday")
    out.append({
        "id": "link-to-an-email-address", "title": "Link to an Email Address",
        "summary": "Make a link that starts a new email with the right address and subject.",
        "steps": [
            {"type": "learn", "title": "One click, a new email",
             "html": "<p>A link can start an email. The address is there already, and the subject too, if you want.</p><!--term--><!--term-->",
             "terms": [term("E-mail Address"), term("Subject")], "image": img("a-link-to-an-email"), "powerpoint": MAIL,
             "cheat": [{"code": "E-mail Address", "say": "A link that starts a new email"}]},
            {"type": "quiz", "ask": "Which address is typed correctly for the task: hello@beegarden.example?",
             "options": ["hello@beegarden.example", "hello@bee-garden.example", "helo@beegarden.example", "hello.beegarden.example"],
             "answer": 0, "explain": "Every letter and every sign must be the same. An email address always has one @."},
            {"type": "learn", "title": "Fill in both boxes",
             "html": "<p>Try it:</p><ol><li>Select <strong>Write to the garden team</strong>.</li><li>Click <strong>Link</strong>, then <strong>E-mail Address</strong>.</li><li>Type the address <strong>team@beegarden.example</strong>.</li><li>Type the subject <strong>My question</strong>, then click <strong>OK</strong>.</li><li>Test the link in the slide show.</li></ol>",
             "deck": deck(BEES, ask, tools=SHOW, at=2),
             "after": "<p>Addresses that end in .example belong to nobody. That is why we use them for practice.</p>", "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Somebody clicks this link in the slide show. What opens?",
             "deck": deck(slide("Ask us", ln("Write to the garden team", "m.team%40beegarden.example!My%20question"), "We answer on Monday")),
             "options": ["A new email to the garden team", "The website of the garden", "The next slide", "An email from the garden team"],
             "answer": 0, "explain": "The link starts a new email in the email program. You still write it and send it yourself."},
            {"type": "fill", "ask": "Complete the sentences about email links.",
             "code": ["Choose [[E-mail Address]].", "The address has one [[@]].", "The title of an email is", "its [[subject]]."],
             "extra": ["ScreenTip", "#"], "explain": "Compare both boxes with the task before you click OK."},
            {"type": "code", "title": "Find the mistake: one letter",
             "html": "<p>The task was: link <strong>Write to the garden team</strong> to <strong>team@beegarden.example</strong> with the subject <strong>Bee question</strong>.</p><p>The email never arrives. Edit the link.</p>",
             "deck": deck(BEES, slide("Ask us", ln("Write to the garden team", "m.team%40beegardn.example!bee%20question"), "We answer on Monday"), PLANTS, tools=SHOW, at=2), "powerpoint": TIP_MAIL,
             "hint": "Click in the link, then Link. Read the address letter by letter. Then look at the first letter of the subject.",
             "checks": [link("The address is exact", 2, "Write to the garden team", mail="team@beegarden.example"), link("The subject is exact", 2, "Write to the garden team", subject="Bee question")],
             "solution": lines([BEES, ask, PLANTS], '[Link "Write to the garden team", slide 2: email team@beegarden.example, subject Bee question]')},
            {"type": "code", "title": "Your turn: lost something?",
             "html": "<ol><li>Slide 3: link only the words <strong>Send us an email</strong> to the address <strong>lost@nightbus.example</strong>.</li><li>Give the email the subject <strong>Lost on the bus</strong>.</li><li>Save the file as <strong>night-bus</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(NIGHT, slide("Where it stops", "The cinema", "The hospital", "The station"), slide("Did you lose something?", "Send us an email and tell us what it was", "We keep things for a month"), tools=SHOW, save=SAVE_IN, at=3),
             "hint": "Select the four words at the start of the line. Choose Link, then E-mail Address. Fill in both boxes.",
             "checks": [link("\u201cSend us an email\u201d goes to lost@nightbus.example", 3, "Send us an email", mail="lost@nightbus.example"), link("The subject is Lost on the bus", 3, "Send us an email", subject="Lost on the bus"), saved("night-bus")],
             "solution": lines([NIGHT, slide("Where it stops", "The cinema", "The hospital", "The station"), slide("Did you lose something?", "Send us an email and tell us what it was", "We keep things for a month")], '[Link "Send us an email", slide 3: email lost@nightbus.example, subject Lost on the bus]', "[Save as night-bus in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    OBJ = [*SHOW, "alt", "exact"]
    sunpic = lambda **kw: pic("flower", 25, 6.5, 5, 6, alt="A flower", **kw)   # noqa: E731
    more = lambda **kw: shape("round", 1, 24, 13, 7, 2.6, "What to plant", "darkgreen", "", ts=20, **kw)   # noqa: E731
    bee2 = slide("Help the bees", "They need flowers all year", "They drink water too")
    out.append({
        "id": "link-from-a-picture-or-shape", "title": "Link from a Picture or Shape, with a ScreenTip",
        "summary": "Make an object into a link, and tell people where it goes.",
        "steps": [
            {"type": "learn", "title": "Objects can be links too",
             "html": "<p>A picture or a shape is easier to hit than a few words. But it is not blue, so how do people know where it goes?</p><!--term-->",
             "terms": [term("ScreenTip")], "image": img("a-screentip"), "powerpoint": TIPBOX,
             "cheat": [{"code": "Insert Link > ScreenTip", "say": "Words that show when the mouse rests on the link"}]},
            {"type": "quiz", "ask": "What does a ScreenTip do?",
             "options": ["It says where the link goes", "It opens the link by itself", "It describes a picture for a screen reader", "It changes the colour of the link"],
             "answer": 0, "explain": "It is a small label for the mouse. Alt text is something else: it describes the picture."},
            {"type": "learn", "title": "Link a flower",
             "html": "<p>Try it:</p><ol><li>Click the flower. A frame shows around it.</li><li>Click <strong>Link</strong> and choose <strong>Slide 3: What to plant</strong>.</li><li>Type the ScreenTip <strong>See the plants</strong>, then click <strong>OK</strong>.</li><li>The small sign on the picture says that it has a link. You see it only while you edit.</li><li>Run the show from this slide. Rest the mouse on the flower, then click it.</li></ol>",
             "deck": deck(BEES, {**bee2, "pics": [sunpic()]}, PLANTS, tools=OBJ, at=2),
             "after": "<p>A phone has no mouse, so you do not see the ScreenTip there.</p>", "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the words of a shape, and you add a link. What gets the link?",
             "deck": deck({**bee2, "pics": [more(ln="s3", lt=True)]}),
             "options": ["Only the words", "The whole shape", "The slide", "Nothing"],
             "answer": 0, "explain": "The words are selected, not the shape. A click beside the words, but still on the shape, does not follow the link."},
            {"type": "fill", "ask": "Complete the sentences about objects with a link.",
             "code": ["Click the [[edge]] of the shape", "first. Then add the link.", "A [[ScreenTip]] tells people", "where it goes. It shows when", "the [[mouse]] rests on it."],
             "extra": ["middle", "footer"], "explain": "When the frame has no cursor in it, the whole shape is selected."},
            {"type": "code", "title": "Find the mistake: only the words",
             "html": "<p>The task was: use the green <strong>shape</strong> as a link to the slide <strong>What to plant</strong>.</p><p>Now only the words inside it have the link. Give the link to the shape itself.</p>",
             "deck": deck(BEES, {**bee2, "pics": [more(ln="s3", lt=True)]}, PLANTS, tools=OBJ, at=2), "powerpoint": TIP_SHAPE,
             "hint": "Click the shape one time, so that you see the frame but no cursor. Click Link, check the slide, then click OK.",
             "checks": [link("The shape itself has the link", 2, of={"kind": "round"}), link("It goes to the slide What to plant", 2, of={"kind": "round"}, to="s3")],
             "solution": lines([BEES, bee2, PLANTS], "[Link Rounded Rectangle 1, slide 2: slide 3]")},
            {"type": "code", "title": "Your turn: a sun and a tip",
             "html": "<ol><li>Slide 1: link the <strong>picture of the sun</strong> to the slide <strong>What to plant</strong>.</li><li>Give the link the ScreenTip <strong>Plants for a sunny garden</strong></li><li>Test the link in the slide show.</li><li>Save the file as <strong>bee-garden</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck({**BEES, "pics": [pic("sun", 27, 1.5, 4.5, 4.5, alt="A yellow sun")]}, bee2, PLANTS, tools=OBJ, save=SAVE_IN, at=1),
             "hint": "Click the sun, then Link. Choose slide 3 and type the ScreenTip in the same box.",
             "checks": [link("The sun goes to the slide What to plant", 1, of={"pic": "sun"}, to="s3"), link("The ScreenTip is exact", 1, of={"pic": "sun"}, tip="Plants for a sunny garden"), TESTED, saved("bee-garden")],
             "solution": lines([BEES, bee2, PLANTS], "[Link Sun, slide 1: slide 3, ScreenTip Plants for a sunny garden]", "[Test all the links]", "[Save as bee-garden in Paper 2]")},
        ]})

    # ---------- Lesson 5 ----------
    ACT = [*SHOW, "action", "shape", "exact", "fill", "alt"]
    skate = [PARK, RULES, LESSONS, slide("Opening times", "Every day from 9 to 8", "Lights until 8 in winter")]
    out.append({
        "id": "action-buttons", "title": "Action Buttons",
        "summary": "Draw a button, or use any shape as one, and choose what it does.",
        "steps": [
            {"type": "learn", "title": "Buttons for your slides",
             "html": "<p>An action button is a shape with a job. PowerPoint has ready-made ones, and any other shape can be a button too.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Action button"), term("Action Settings"), term("Hyperlink to")], "image": img("action-buttons-and-shapes"), "powerpoint": BUTTON,
             "cheat": [{"code": "Insert > Shapes > Action Buttons", "say": "Ready-made buttons"}, {"code": "Insert > Action", "say": "Make the selected shape into a button"}]},
            {"type": "quiz", "ask": "You drew a star. How do you make it into an action button?",
             "options": ["Select it, then Insert > Action", "Select it, then Animations > Appear", "Type the word Button in it", "Draw an action button on top of it"],
             "answer": 0, "explain": "Insert > Action opens Action Settings for any shape or picture that is selected."},
            {"type": "learn", "title": "Home, please",
             "html": "<p>Try it:</p><ol><li>Click <strong>Shapes</strong>, then <strong>Action Button Home</strong>. Action Settings opens by itself, with First Slide.</li><li>Click <strong>OK</strong>.</li><li>Drag the button to the bottom right corner.</li><li>Run the show from this slide and click the button.</li><li>Now draw a <strong>Sun</strong>. Click <strong>Action</strong> and choose <strong>Last Slide</strong>.</li></ol>",
             "deck": deck(*skate, tools=ACT, shapes=["abhome", "abprev", "abnext", "sunny", "star"], at=3), "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The button on slide 2 has the setting Next Slide. Then you move slide 4 up, so that it comes after slide 2. Where does the button go now?",
             "deck": deck(*[{**s, "pics": [shape("abnext", 1, 28, 14, 3, 3, ln="next")]} if i == 1 else s for i, s in enumerate(skate)]),
             "options": ["To the slide that was slide 4", "To Learn to skate, as before", "To the first slide", "Nowhere, it is broken"],
             "answer": 0, "explain": "Next Slide means the slide that comes next at that moment. If the task names a slide, choose that slide by its title."},
            {"type": "fill", "ask": "Complete the steps for a button.",
             "code": ["1. [[Draw]] the shape.", "2. Insert > [[Action]].", "3. Choose [[Hyperlink to]].", "4. Pick the [[slide]]. OK."],
             "extra": ["Hide", "Transition"], "explain": "With a ready-made action button, step 2 happens by itself."},
            {"type": "code", "title": "Find the mistake: next is not the name",
             "html": "<p>The task was: the button on slide 2 must go to the slide <strong>Opening times</strong>.</p><p>It goes to <strong>Next Slide</strong>. That is another slide. Change the action.</p>",
             "deck": deck(PARK, {**RULES, "pics": [shape("abnext", 1, 28, 14, 3, 3, ln="next")]}, *skate[2:], tools=ACT, at=2), "powerpoint": TIP_NAMED,
             "hint": "Click the button, then Action. Choose Slide\u2026 in the list. A second list opens: choose Opening times.",
             "checks": [link("The button goes to the slide Opening times", 2, of={"kind": "abnext"}, to="s4"), chk("source", "The slides are the same", "{got}.", want=[[s["title"], [s["subtitle"]] if "subtitle" in s else s["body"]] for s in skate])],
             "solution": lines(skate, "[Action Action Button Next 1, slide 2: slide 4]")},
            {"type": "code", "title": "Your turn: a star that goes home",
             "html": "<ol><li>Slide 4: add a <strong>star</strong> shape, <strong>3.5 cm</strong> high and <strong>3.5 cm</strong> wide.</li><li>Put it in the <strong>bottom right corner</strong>. It must not cover any words.</li><li>Make it an <strong>action button</strong> that goes to the <strong>first slide</strong>.</li><li>Test it in the slide show.</li><li>Save the file as <strong>skate-park</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*skate, tools=ACT, save=SAVE_IN, at=4),
             "hint": "Shapes > Star. Type the sizes in Size & Position. For the corner, 29 and 14.5 is a good position. Then click Action and choose First Slide.",
             "checks": [exact("The star is 3.5 cm high and 3.5 cm wide", 4, {"kind": "star"}, h=3.5, w=3.5), {**chk("media", "It is in the bottom right corner", "The star {got}.", slide=4, of={"kind": "star"}), "corner": "br"}, tidy(4), link("The star goes to the first slide", 4, of={"kind": "star"}, to=["first", "s1"]), TESTED, saved("skate-park")],
             "solution": lines(skate, "[Insert Star on slide 4]", "[Shape Star 1, slide 4: 3.5 cm high, 3.5 cm wide, 29 cm from the left, 14.5 cm from the top]", "[Action Star 1, slide 4: First Slide]", "[Test all the links]", "[Save as skate-park in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    menu = slide("Find what you need", "Read the park rules", "Book a lesson", "Look at the opening times")
    linked = {**menu, "body": [ln("park rules", "s3", "Read the "), ln("Book a lesson", "s3"), "Look at the opening times"]}
    parks = [PARK, menu, RULES, LESSONS, skate[3]]
    out.append({
        "id": "test-edit-and-remove-links", "title": "Test, Edit and Remove Links",
        "summary": "Click every link once, repair the wrong ones, and take away what you do not need.",
        "steps": [
            {"type": "learn", "title": "A link can look right and be wrong",
             "html": "<p>A good link and a wrong link look the same: blue, with a line under it. You find the difference only when you click.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Test"), term("Edit Link"), term("Remove Link")], "image": img("test-every-link"), "powerpoint": EDIT,
             "cheat": [{"code": "Right-click a link > Edit Link", "say": "Change where it goes"}, {"code": "Right-click a link > Remove Link", "say": "Take the link away. The words stay"}]},
            {"type": "quiz", "ask": "You click a link in Normal view and nothing happens. Is it broken?",
             "options": ["Maybe not. Test it in the slide show", "Yes. Delete the words", "Yes. Make a new presentation", "No. Links never work"],
             "answer": 0, "explain": "While you edit, a click puts the cursor in the words. Links work in the slide show."},
            {"type": "learn", "title": "Test two links",
             "html": "<p>Slide 2 has two links. One of them is wrong.</p><p>Try it:</p><ol><li>Run the show from slide 2. Click <strong>park rules</strong>. Is it the right slide?</li><li>Go back to slide 2 and click <strong>Book a lesson</strong>.</li><li>End the show. Click in the wrong link, then <strong>Link</strong>, and choose the right slide.</li></ol>",
             "deck": deck(PARK, linked, RULES, LESSONS, tools=SHOW, at=2),
             "after": "<p>On a computer, you can also right-click the link and choose <strong>Edit Link</strong>.</p>", "remember": REM[6]},
            {"type": "quiz", "ask": "You choose Remove Link. What is left on the slide?",
             "options": ["The words, without the link", "An empty line", "The link, without the words", "The words, but in another font"],
             "answer": 0, "explain": "Only the link goes away. The words stay where they are."},
            {"type": "fill", "ask": "Complete the sentences about testing.",
             "code": ["Start the [[slide show]].", "Click [[every]] link once.", "Wrong place? [[Edit]] the link.", "Not needed? [[Remove]] it."],
             "extra": ["Hide", "one"], "explain": "This takes about a minute."},
            {"type": "code", "title": "Find the mistake: an old link",
             "html": "<p>The last line was once <strong>Book a lesson</strong>. Then somebody typed new words, but the link still goes to the old slide.</p><ol><li>The words <strong>opening times</strong> must go to the slide <strong>Opening times</strong>.</li><li>Do not change the other links.</li></ol>",
             "deck": deck(PARK, slide("Find what you need", ln("park rules", "s3", "Read the "), ln("Book a lesson", "s4"), ln("opening times", "s4", "Look at the ")), RULES, LESSONS, skate[3], tools=SHOW, at=2), "powerpoint": TIP_TEST,
             "hint": "Click in the words opening times, then Link. Now it says slide 4. Choose slide 5.",
             "checks": [link("\u201copening times\u201d goes to Opening times", 2, "opening times", to="s5"), link("\u201cpark rules\u201d still goes to Park rules", 2, "park rules", to="s3"), link("\u201cBook a lesson\u201d still goes to Learn to skate", 2, "Book a lesson", to="s4")],
             "solution": lines(parks, '[Link "opening times", slide 2: slide 5]')},
            {"type": "code", "title": "Your turn: check them all",
             "html": "<p>These slides have four links. Test them, then put them right:</p><ol><li><strong>park rules</strong> must go to the slide Park rules.</li><li><strong>Book a lesson</strong> must start an email to <strong>lessons@rampstreet.example</strong>.</li><li>The word <strong>Lights</strong> on slide 5 needs no link. <strong>Remove</strong> it. The word stays.</li><li>The home button on slide 5 is right. Leave it.</li><li>After your last change, click <strong>every link</strong> in the slide show.</li><li>Save the file as <strong>all-links</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(PARK, slide("Find what you need", ln("park rules", "s4", "Read the "), ln("Book a lesson", "m.lesson%40rampstreet.example"), "Look at the opening times"), RULES, LESSONS, slide("Opening times", "Every day from 9 to 8", ln("Lights", "s2", "", " until 8 in winter"), pics=[shape("abhome", 1, 28, 14, 3, 3, ln="first")]), tools=[*SHOW, "action", "exact"], save=SAVE_IN, at=2),
             "hint": "Two links are wrong and one is not needed. Click in a link, then Link or Remove Link. For the test, start the show from the beginning: after a click on an email link, the show stays on the slide.",
             "checks": [link("\u201cpark rules\u201d goes to Park rules", 2, "park rules", to="s3"), link("\u201cBook a lesson\u201d goes to the right address", 2, "Book a lesson", mail="lessons@rampstreet.example"), link("\u201cLights\u201d has no link", 5, "Lights", gone=True), link("The home button still goes to the first slide", 5, of={"kind": "abhome"}, to=["first", "s1"]), same(*parks), TESTED, saved("all-links")],
             "solution": lines(parks, '[Link "park rules", slide 2: slide 3]', '[Link "Book a lesson", slide 2: email lessons@rampstreet.example]', '[Remove Link "Lights", slide 5]', "[Test all the links]", "[Save as all-links in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-6-quiz-and-exam-task", "title": "Section 6 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: links and a button for a cooking school.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>link a few words to a slide, a file or an email address</li><li>link a picture or a shape, with a ScreenTip</li><li>make an action button from any shape</li><li>test links, edit them and remove them</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which choice links to a slide in the same presentation?",
             "options": ["Place in This Document", "Existing File or Web Page", "E-mail Address", "Create New Document"],
             "answer": 0, "explain": "This document is the presentation that is open, so its slides are in the list."},
            {"type": "quiz", "ask": "Moving a linked file to another folder can break the link.", "options": ["True", "False"], "answer": 0,
             "explain": "True. The link looks for the file in the old place."},
            {"type": "quiz", "ask": "A ScreenTip and alt text are the same thing.", "options": ["True", "False"], "answer": 1,
             "explain": "False. A ScreenTip shows when the mouse rests on a link. Alt text describes a picture for people who cannot see it."},
            {"type": "quiz", "ask": "Where do you choose what an action button does?",
             "options": ["In Action Settings", "In the Notes pane", "In Header & Footer", "In the Format pane"],
             "answer": 0, "explain": "Action Settings has the list Hyperlink to."},
            {"type": "quiz", "ask": "The button must go to the slide Prices. Which setting is safe, also when slides move?",
             "options": ["Slide\u2026, then Prices", "Next Slide", "Last Slide", "Previous Slide"],
             "answer": 0, "explain": "The link stays with the slide Prices. The other settings depend on the order of the slides."},
            {"type": "quiz", "ask": "Where do you test links?",
             "options": ["In the slide show", "In Slide Sorter", "In the print preview", "In Slide Master view"],
             "answer": 0, "explain": "In the slide show, a click follows the link."},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "The task said: link only the words full price list to price-list.pdf. Add an action button that goes to the first slide. Look at the slide. Which mark is lost?",
             "deck": deck(slide("Prices", "Each evening has one low price", ln("See the full price list for groups", "f.price-list.pdf"), pics=[shape("abhome", 1, 28, 14, 3, 3, ln="first")])),
             "options": ["Only the right words are linked", "There is an action button", "The button covers no words", "The spelling of the title"],
             "answer": 0, "explain": "The whole line is a link. Only full price list should be blue."},
            {"type": "fill", "ask": "Complete the list to tick off in the exam.",
             "code": ["Only the right [[words]]?", "The right slide or [[file]]?", "The [[address]] exact?", "Every link [[tested]]?"],
             "extra": ["colour", "hidden"], "explain": "These four checks cover the marks for links."},
            {"type": "code", "project": True, "title": "Exam task: Copper Kettle Cooking School",
             "html": "<p>You are helping a cooking school to finish its slides. The six slides are already imported.</p>"
                     "<ol><li>Slide 2: link <strong>only</strong> the words <strong>bread course</strong> [1] to the slide <strong>Bread for beginners</strong> [1].</li><li>Slide 4: link the words <strong>full price list</strong> [1] to the file <strong>price-list.pdf</strong> [1].</li><li>Slide 5: link the words <strong>Email the school</strong> to <strong>hello@copperkettle.example</strong> [1], with the subject <strong>Course question</strong> [1].</li>"
                     "<li>Slide 1: link the <strong>picture of the apple</strong> to the slide <strong>Our courses</strong> [1], with the ScreenTip <strong>See our courses</strong> [1].</li><li>Slide 6: add a <strong>sun</strong> shape, <strong>4 cm</strong> high and <strong>4 cm</strong> wide [1], in the <strong>bottom right corner</strong> with no overlap [1]. Make it an <strong>action button</strong> [1] that goes to the <strong>first slide</strong> [1].</li><li>Save as <strong>copper-kettle</strong> in the <strong>Paper 2</strong> folder.</li></ol><p>12 marks.</p>",
             "powerpoint": TIP_TEST,
             "deck": deck(*KETTLE, tools=[*ACT], docs=["price-list.pdf", "recipes.docx"], save=SAVE_IN, at=2),
             "hint": "For words: select them, then Link. For the apple: click it, then Link. For the sun: Shapes > Sun, type both sizes and 28.5 and 14 for the position in Size & Position, then Action > First Slide. Save at the end: if you change something after saving, save it again.",
             "checks": [link("Slide 2: only \u201cbread course\u201d has the link", 2, "bread course"), link("Slide 2: it goes to Bread for beginners", 2, "bread course", to="s3"), link("Slide 4: only \u201cfull price list\u201d has the link", 4, "full price list"), link("Slide 4: it goes to price-list.pdf", 4, "full price list", file="price-list.pdf"),
                        link("Slide 5: the address is exact", 5, "Email the school", mail="hello@copperkettle.example"), link("Slide 5: the subject is exact", 5, "Email the school", subject="Course question"), link("Slide 1: the apple goes to Our courses", 1, of={"pic": "apple"}, to="s2"), link("Slide 1: the ScreenTip is exact", 1, of={"pic": "apple"}, tip="See our courses"),
                        exact("Slide 6: the sun is 4 cm high and 4 cm wide", 6, {"kind": "sunny"}, h=4, w=4), {**chk("media", "Slide 6: the sun is in the bottom right corner", "The sun {got}.", slide=6, of={"kind": "sunny"}), "corner": "br"}, tidy(6), link("Slide 6: the sun is an action button", 6, of={"kind": "sunny"}), link("Slide 6: it goes to the first slide", 6, of={"kind": "sunny"}, to=["first", "s1"]), same(*KETTLE), saved("copper-kettle")],
             "solution": lines(KETTLE, *KETTLE_STEPS, "[Save as copper-kettle in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program.</p><ol><li>Download the practice file and <strong>price-list.pdf</strong>. Put both in one folder. Open the practice file in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Select the words, then use <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Insert Link</strong>.</li><li>Click the edge of the apple before you add its link. The <strong>ScreenTip</strong> button is in the same box.</li>"
                     "<li>Draw the sun with <strong>Insert</strong> &gt; <strong>Shapes</strong>. Type its size on the <strong>Shape Format</strong> tab. Then choose <strong>Insert</strong> &gt; <strong>Action</strong>.</li><li>Run the slide show and click every link.</li><li>Save the file as <strong>copper-kettle-finished</strong> in the same folder.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Keep it in the same folder as price-list.pdf, or its link is broken.</p>"},
        ]})
    return out


POS = [2, 0, 1, 3, 1, 2, 0, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-6.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-6.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
