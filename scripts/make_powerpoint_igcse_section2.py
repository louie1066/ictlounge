"""Builds content/powerpoint-igcse/section-2.json (PowerPoint for IGCSE ICT, Section 2 The Master Slide). Run: python3 scripts/make_powerpoint_igcse_section2.py
PR 2a: lessons 1 to 4. PR 2b: lessons 5 to 8, with the notes page (make_powerpoint_igcse_notes2.py) and the practice files.

Tasks are as in Section 1. "master" in a deck is the look of the slide master as one short text, and the tool "master" is Slide Master view: see the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences and plan: claude/powerpoint-igcse-section2-proposal.md.
Checked on 25 Dec 2026 against Microsoft support: View > Slide Master; the slide master is the top slide, with its layouts under it; Slide Master > Close Master View; not in PowerPoint for the web.
Bullets: on the master, select the line for a level, then Home > the arrow beside Bullets; a symbol that is not in the list: Bullets and Numbering > Customize. Slide Master > Background Styles > Format Background >
Solid fill. In our practice file the Title Slide layout has its own heading size (60 pt) and is centred, so these two do not follow the slide master.
Lessons 5 to 7: Shape Format or Picture Format > Size (small arrow) > Position, measured from the top left corner; moving the number box on the master; Insert > Header & Footer > Apply to All. Words that are only typed in the
footer box of the master do not come on the slides (Microsoft community answer), so lesson 6 fills the box with Header & Footer.
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: Reset takes away direct formatting, and the title slide keeps 60 pt."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, RESET, bare, lines  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

BASIC = "../powerpoint-course/"

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Slide master": "The slide that controls the look of all the other slides. The exam calls it the master slide.",
    "Slide Master view": "The view where you change the master. Choose View, then Slide Master.",
    "Layout master": "A smaller slide under the slide master. It controls one layout, such as Title Slide.",
    "House style": "The fonts, colours and logo that an organisation uses, so that all its work matches.",
    "Heading": "The main words at the top of a slide. In PowerPoint, this is the title.",
    "Subheading": "A smaller heading under the main one, such as the subtitle on a title slide.",
    "Serif font": "A font with small lines at the ends of its letters, such as Times New Roman.",
    "Direct formatting": "A change that you make on one slide only. That part of the slide stops following the master.",
    "Bullet style": "The mark in front of a point, such as a dot, a dash or a square.",
    "Italic": "Letters that lean to the right.",
    "Background Styles": "The button on the Slide Master tab where you change the background of every slide.",
    "Logo": "A small picture that stands for a school, a club or a company.",
    "Position": "How far an object is from the left side and the top of the slide, in centimetres.",
    "Centre number": "The number of the place where you take the exam. This is usually your school.",
    "Candidate number": "Your own number in the exam.",
    "Automatic slide number": "A number that PowerPoint puts in for you. On the master it looks like \u2039#\u203a.",
    "Slide number placeholder": "The box on the master that holds the number. Move it to move the number on your slides.",
}
REM = {
    1: ["Choose View, then Slide Master.", "Click the top slide before you change anything."],
    2: ["Format headings on the master, not on each slide.", "If one slide does not follow the master, click it and choose Home, then Reset."],
    3: ["On the master, click the line for the level you want.", "Then choose its bullet, font and size."],
    4: ["Set the background on the top slide, so that every slide gets it.", "Then check that the words are easy to read."],
    5: ["Put a logo or a line on the master once.", "Type its size and position, and check that it does not cover any words."],
    6: ["Choose Insert, then Header & Footer. Type your name, centre number and candidate number in the footer.", "Click Apply to All, so that they are in the same place on every slide."],
    7: ["The master sets where the number goes.", "To show it, choose Insert, then Slide Number, and click Apply to All."],
}

# "In PowerPoint" and "Exam tip" boxes
OPEN = {"path": "View > Slide Master", "note": "Click the <strong>top</strong> slide in the list on the left. When you finish, choose <strong>Slide Master</strong> &gt; <strong>Close Master View</strong>. "
        "On the slides here, one button opens and closes this view. PowerPoint for the web cannot change the master."}
FONT = {"path": "View > Slide Master, then Home > Font", "note": "Click the edge of the title box on the top slide first. Then choose the font, size and colour on the <strong>Home</strong> tab."}
BULLET = {"path": "View > Slide Master, then Home > Bullets (the small arrow)", "note": "Click the line for the level first. If the list has no dash, choose <strong>Bullets and Numbering</strong>, then <strong>Customize</strong>, and pick the dash from the symbols."}
BACK = {"path": "View > Slide Master, then Slide Master > Background Styles > Format Background", "note": "Click the top slide first. Choose <strong>Solid fill</strong>, then <strong>Color</strong>."}
TIP_ONCE = {"exam": True, "title": "Exam tip: use the master", "note": "When a task says <strong>master slide</strong>, make the change there. Do not format the slides one by one, even if they look the same in the end."}
TIP_LEVELS = {"exam": True, "title": "Exam tip: one level at a time", "note": "A task can ask for a font, a size, a style and a bullet for each level. Tick each one on the question paper when it is done."}
TIP_LOOK = {"exam": True, "title": "Exam tip: look at every slide", "note": "After you close the master, look at all the slides. If one does not match, it has direct formatting. Reset it."}

LOGO = {"path": "View > Slide Master, then Insert > Pictures", "note": "Click the top slide first. Then click the logo and choose <strong>Picture Format</strong>. Type the height in the <strong>Size</strong> group. Click the small arrow in the corner of that group for <strong>Position</strong>."}
RULE = {"path": "View > Slide Master, then Insert > Shapes > Line", "note": "Hold <kbd>Shift</kbd> while you draw, so that the line stays straight. Colour and thickness are in <strong>Shape Format</strong> &gt; <strong>Shape Outline</strong>. For the exact place, click the small arrow in the corner of the <strong>Size</strong> group."}
FOOT = {"path": "Insert > Header & Footer", "note": "On the <strong>Slide</strong> tab, tick <strong>Footer</strong> and type the words. Leave <strong>Don\u2019t show on title slide</strong> empty. Then click <strong>Apply to All</strong>. "
        "If you only type the words in the footer box on the master, they may not show on your slides."}
NUMBER = {"path": "View > Slide Master, then drag the \u2039#\u203a box", "note": "Click the top slide first. For an exact place, click the box and choose <strong>Shape Format</strong>, then the small arrow in the corner of the <strong>Size</strong> group. "
          "Close the master. Then choose <strong>Insert</strong> &gt; <strong>Slide Number</strong> and click <strong>Apply to All</strong>."}
TIP_PLACE = {"exam": True, "title": "Exam tip: nothing may overlap", "note": "A logo or a line must not touch any words, and it must be completely on the slide. Look at the title slide too, because its words are in another place."}
TIP_DETAILS = {"exam": True, "title": "Exam tip: exactly your details", "note": "Type your name, centre number and candidate number just as the paper asks. They must be in the same place on every slide."}
TIP_AUTO = {"exam": True, "title": "Exam tip: never type the number", "note": "If the task says <strong>automatic slide numbers</strong>, a number that you type yourself does not count."}
TIP_END = {"exam": True, "title": "Exam tip", "note": "Look at every slide after you close the master. The details, the number and the logo must be in the same place on each one, and must not cover any words."}   # approved words


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def two(title, left, right):
    return {"layout": "two", "title": title, "body": left, "body2": right}


def sub(words):
    return {"t": words, "f": "lv:1"}


def master(label, want):
    return chk("master", label, "{got}.", want=want)


def same(*slides):   # no word has changed. A new slide is allowed
    rows = lambda s: [bare(x) for b in ("subtitle", "body", "body2") for x in ([s[b]] if isinstance(s.get(b), str) else s.get(b, []))]   # noqa: E731
    return chk("source", "The words are the same as before", "Only the look should change. {got}.", want=[[bare(s["title"][0]) if isinstance(s["title"], list) else s["title"], rows(s)] for s in slides])


def saved(name):
    return chk("saved", f"It is saved as {name} in the Paper 2 folder", f"Save the presentation as {name} in the Paper 2 folder. Now the file " + "{got}.", name=name, folder="Paper 2")


FOLLOWS = chk("follows", "Every slide follows the master", "{got}. Click that slide, then click Reset.")
ROOM = chk("room", "Nothing overlaps, and nothing is off the slide", "{got}.")
SAVE_IN = {"folders": ["Documents", "Paper 2"], "name": "Presentation1"}

RADIO = [first("Radio Club", "Tune in at lunch"), slide("What we play", "New songs every Monday", "Old hits on Friday"), two("Who does what", ["Speakers", "Editors"], ["Music team", "News team"]), slide("Join us", "Come to room 4", "Bring your ideas")]
GREEN = [first("Recycling Team", "We need your help"), slide("What goes where", "Paper goes in the blue bins", "Cans go in the red bins"), slide("What we did last year", "We filled 90 blue bins", "We planted 12 trees"), slide("Help us", "Meet us at the bins on Tuesday", "Wear old clothes")]
CHESS = [first("Chess Club", "Everyone is welcome"), slide("Learn to play", "We meet at lunch", sub("In the library"), sub("On Tuesday and Thursday"), "We have ten boards"), slide("Our contest", "It starts in May", sub("One game each week"), "The winner gets a cup")]
BAKE = [first("Bake Sale", "In the main hall"), slide("What you can buy", "Cakes", sub("Carrot cake has no nuts"), "Bread and rolls"), slide("How to help", "Bake something small", sub("Write a list of what is in it"), "Sell cakes for ten minutes"), slide("When it is", "Friday at 12", "Bring some coins")]

BIKES = [first("Bike Repair Club", "Bring your bike on Friday"), slide("What we can fix", "Flat tyres", "Loose brakes", sub("We have spare parts")), slide("How it works", "Write your name on the list", "Leave your bike with us", sub("It takes one lunch break")), slide("Join the team", "We show you how", "You need no tools")]
OWLS = [first("Night Owl Walk", "A walk in the dark"), slide("Where we go", "We meet at the old gate", "We walk to the pond", sub("It takes one hour")), slide("What you may hear", "Tawny owls", "Foxes"), slide("What to wear", "A warm coat", "Boots")]
APPLES = [first("Apple Day", "In the school garden"), slide("What we do", "Pick apples", "Make juice"), slide("What to bring", "A strong bag", sub("Paper bags break"), "Gloves"), slide("When to come", "Saturday at 10", "We stop at 1")]
GULL = [first("Gull Point Lighthouse", "Open day on Saturday"), slide("What you can do", "Climb the 98 steps", "See the lamp room", "Visit the small museum"), slide("Getting here", "Take bus 12", sub("It stops at the harbour"), "Walk along the sea wall", sub("The path is flat")),
        slide("Staying safe", "Wear flat shoes", "Hold the rail", sub("Stay with your group")), slide("Food and drink", "Tea and cakes", sub("Open from 10 to 4")), slide("See you there", "Entry is free", "Bring a friend")]   # the exam task, as Mark approved it
SAM = "Sam Lee ZZ999 9999"   # made up


def every(slides, **kw):   # the same footer or number on every slide
    return [{**s, **kw} for s in slides]


def footer(label="Every slide has the details in the footer, the title slide too", words=SAM):
    return chk("footer", label, "{got}. Click Header & Footer, tick Footer, type " + words + ". Leave Don\u2019t show on title slide empty, and click Apply to All.", title=True, has=words)


NUMBERS = chk("number", "Every slide has an automatic slide number, the title slide too", "{got}. Click Slide Number, tick Slide number, leave Don\u2019t show on title slide empty, and click Apply to All.", title=True)


def red(s):   # the same slide with a red heading: direct formatting
    return {**s, "title": [{"t": s["title"], "look": "c:red"}]}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "what-a-master-slide-is", "title": "What a Master Slide Is",
        "summary": "Open Slide Master view, change one heading and watch every slide change with it.",
        "steps": [
            {"type": "learn", "title": "Change it once",
             "html": "<p>Think of a talk with 20 slides. You want every heading in dark blue. You could change them one by one, but that is slow, and it is easy to miss one.</p>"
                     "<p>PowerPoint has a better way. Behind all your slides there is one special slide.</p><!--term--><p>Schools and companies use it to keep their <strong>house style</strong>.</p><!--term-->",
             "terms": [term("Slide master"), term("House style")], "image": img("one-master-many-slides"),
             "after": f"<p>A theme also changes every slide. But the exam asks for an exact font, size and colour, and you set those on the master. You can read about themes in <a href=\"{BASIC}what-a-theme-is.html\">PowerPoint Basic</a>.</p>",
             "cheat": [{"code": "Slide master", "say": "Controls the look of all your slides"}]},
            {"type": "quiz", "ask": "Why is it better to change the heading colour on the slide master?",
             "options": ["One change reaches every slide", "The file gets a new name", "The words are checked for mistakes", "The slides are put in order"],
             "answer": 0, "explain": "You do the job once, and you cannot miss a slide."},
            {"type": "learn", "title": "Open the master",
             "html": "<p>You change the master in its own view.</p><!--term--><p>On the left you see one bigger slide at the top. That is the slide master. The smaller slides under it are its layouts.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Slide Master</strong>.</li><li>Click the title on the big slide. Then click <strong>Color</strong> and choose <strong>Blue</strong>.</li><li>Click <strong>Close Master View</strong>. Look at all four headings.</li></ol>",
             "terms": [term("Slide Master view"), term("Layout master")], "image": img("top-slide-and-its-layouts"),
             "deck": deck(*RADIO, tools=["master"], at=2),
             "after": "<p>Now try this: open the view again, click <strong>Two Content layout</strong> on the left and change the colour of its title. Only slide 3 changes, because it is the only slide with that layout.</p>",
             "powerpoint": OPEN, "cheat": [{"code": "View > Slide Master", "say": "Open the view where you change the master"}, {"code": "Top slide", "say": "A change here reaches every slide"}, {"code": "Layout master", "say": "A change here reaches one layout only"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "Lena clicks the top slide in Slide Master view and makes the title red. How many of these headings turn red?",
             "deck": deck(RADIO[0], RADIO[1], RADIO[2]),
             "options": ["All three", "Only the first one", "Only the one that is open", "None of them"],
             "answer": 0, "explain": "The top slide is the slide master. It reaches every slide, and the layout does not matter."},
            {"type": "fill", "ask": "Complete the sentences about the master.",
             "code": ["Choose [[View]], then", "Slide Master.", "Click the [[top]] slide first.", "A change there reaches", "[[every]] slide."],
             "extra": ["Insert", "one"],
             "explain": "The slide master is at the top. The layout masters are under it."},
            {"type": "code", "title": "Find the mistake: only some slides changed",
             "html": "<p>The Radio Club wants a <strong>blue</strong> heading on <strong>every</strong> slide. Someone opened Slide Master view, but clicked a layout master first. So only slides 2 and 4 are blue.</p><p>Make the change in the right place.</p>",
             "deck": deck(*RADIO, tools=["master"], master="content.t=c.blue", at=1), "powerpoint": TIP_ONCE,
             "hint": "Click Slide Master. Click the top slide on the left, then the title. Choose Blue in the Color list.",
             "checks": [master("The headings on the slide master are blue", "t=c.blue"), FOLLOWS, same(*RADIO)],
             "solution": lines(RADIO, "[Master, Title: Blue]")},
            {"type": "code", "title": "Your turn: a new slide follows too",
             "html": "<ol><li>On the slide master, make the headings <strong>Dark Red</strong>.</li><li>Close the master.</li><li>Add a new slide at the end. Title: <strong>Thank you</strong>. Bullet: <strong>Listen on Friday</strong>.</li></ol><p>Look at the heading of your new slide. It follows the master from the start.</p>",
             "deck": deck(*RADIO, tools=["master", "new"], at=1),
             "hint": "Click Slide Master, click the title on the top slide, and choose Dark Red in the Color list. Then close the view, click slide 4 and click New Slide.",
             "checks": [master("The headings on the slide master are dark red", "t=c.darkred"), chk("slides", "There are 5 slides", "There should be 5 slides. There are {got}.", is_=5),
                        chk("text", "The title of slide 5 is Thank you", "The title of slide 5 should be: Thank you. It is {got}.", slide=5, box="title", is_="Thank you"), chk("text", "Slide 5 says Listen on Friday", "The bullet on slide 5 should be: Listen on Friday. It is {got}.", slide=5, box="body", is_="Listen on Friday"),
                        FOLLOWS, same(*RADIO)],
             "solution": lines([*RADIO, slide("Thank you", "Listen on Friday")], "[Master, Title: Dark Red]")},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "headings-and-subheadings-on-the-master", "title": "Headings and Subheadings on the Master",
        "summary": "Set the font, size and colour of every heading at once, and bring back a slide that does not match.",
        "steps": [
            {"type": "learn", "title": "Which words are which?",
             "html": "<p>A task tells you how the <strong>headings</strong> must look.</p><!--term--><p>It can also ask for a <strong>subheading</strong>.</p><!--term-->"
                     "<p>Some tasks also use this word for first-level text with no bullet, so read the task carefully.</p>"
                     "<p>Try it: open <strong>Slide Master</strong>. Click <strong>Title Slide layout</strong> on the left, then click <strong>Subtitle</strong>. Give it another colour.</p>",
             "terms": [term("Heading"), term("Subheading")], "image": img("parts-of-the-master"), "deck": deck(*GREEN[:3], tools=["master"], at=1),
             "after": "<p>The subheading is only on the title slide, so you can change it on the Title Slide layout.</p>",
             "cheat": [{"code": "Heading", "say": "The title of a slide: Master title style"}, {"code": "Subheading", "say": "The subtitle: on the Title Slide layout"}]},
            {"type": "learn", "title": "Font, size and style",
             "html": "<p>Some tasks name a font. Others only say: use a <strong>serif font</strong>.</p><!--term--><p>A <strong>sans serif</strong> font, such as Arial, does not have these small lines.</p>"
                     "<p>Try it: on the slide master, set the title to <strong>Times New Roman</strong>, <strong>40 pt</strong> and <strong>bold</strong>. Close the view and look at all the slides.</p>",
             "terms": [term("Serif font")], "deck": deck(*GREEN, tools=["master"], at=2),
             "after": "<p>Did you see it? The title slide has the new font, but its heading is still bigger. The Title Slide layout has its <strong>own</strong> size, 60 pt, and it is always in the centre. So a new font or colour on the master reaches it, but a new size does not.</p>",
             "powerpoint": FONT, "cheat": [{"code": "Serif", "say": "Small lines on the letters: Times New Roman, Georgia"}, {"code": "Sans serif", "say": "No small lines: Arial, Calibri, Verdana"}]},
            {"type": "quiz", "ask": "A task says: use a serif font for the headings. Which one do you choose?",
             "options": ["Times New Roman", "Arial", "Calibri", "Verdana"],
             "answer": 0, "explain": "Times New Roman has small lines at the ends of its letters. The other three are sans serif fonts."},
            {"type": "quiz", "title": "Predict the result", "ask": "Omar sets the title on the slide master to Georgia, 36 pt. What happens to slide 1?",
             "deck": deck(GREEN[0], GREEN[1]),
             "options": ["It gets the new font, but keeps its size", "It gets the new size, but keeps its font", "It gets the new font and the new size", "It keeps its old font and its old size"],
             "answer": 0, "explain": "Slide 1 has the Title Slide layout, and that layout has its own heading size. The font still comes from the slide master."},
            {"type": "learn", "title": "A slide that does not follow",
             "html": "<p>Someone made a heading red on slide 3, not on the master.</p><!--term-->"
                     "<p>Try it:</p><ol><li>On the slide master, make the title <strong>Purple</strong>. Then close the view.</li><li>Slide 3 is still red. Click slide 3.</li><li>Click <strong>Reset</strong>. Now it follows the master again.</li></ol>",
             "terms": [term("Direct formatting")], "deck": deck(GREEN[0], GREEN[1], red(GREEN[2]), GREEN[3], tools=["master", "reset"], master="t=c.blue", at=3),
             "powerpoint": RESET, "cheat": [{"code": "Home > Reset", "say": "Take away direct formatting, so the slide follows the master"}], "remember": REM[2]},
            {"type": "fill", "ask": "Complete the sentences about headings.",
             "code": ["Format headings on the", "[[master]], not on each slide.", "A change on one slide is", "[[direct]] formatting.", "[[Reset]] takes it away."],
             "extra": ["Undo", "footer"],
             "explain": "If a slide does not match the others, look for direct formatting first."},
            {"type": "code", "title": "Find the mistake: one slide is different",
             "html": "<p>The master is right: every heading should be <strong>dark blue</strong>. But one slide has another colour.</p><p>Find it and make it follow the master. Do not change the master.</p>",
             "deck": deck(GREEN[0], GREEN[1], GREEN[2], red(GREEN[3]), tools=["master", "reset"], master="t=c.darkblue", at=1), "powerpoint": TIP_LOOK,
             "hint": "Look at the small slides. The heading of slide 4 is red. Click slide 4, then click Reset.",
             "checks": [FOLLOWS, master("The headings on the slide master are still dark blue", "t=c.darkblue"), same(*GREEN)],
             "solution": lines(GREEN, "[Reset slide 4]")},
            {"type": "code", "title": "Your turn: headings, subheading and text",
             "html": "<p>Make all these changes on the master.</p><ol><li>Headings: <strong>Times New Roman</strong>, <strong>40 pt</strong>, <strong>bold</strong>, in the <strong>centre</strong>.</li><li>First-level text: <strong>Arial</strong>, <strong>24 pt</strong>.</li>"
                     "<li>Subheading on the Title Slide layout: <strong>Dark Red</strong>.</li><li>Save the file as <strong>recycling</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*GREEN, tools=["master", "reset"], save=SAVE_IN, at=1),
             "hint": "For 1 and 2, click the top slide on the left. For 3, click Title Slide layout, then Subtitle. Center is in the Align list.",
             "checks": [master("The headings are Times New Roman, 40 pt and bold", "t=f.times,s.40,b.1"), master("The headings are in the centre", "t=al.center"), master("The first-level text is Arial, 24 pt", "1=f.arial,s.24"),
                        master("The subheading is dark red", "title.1=c.darkred"), FOLLOWS, same(*GREEN), saved("recycling")],
             "solution": lines(GREEN, "[Master, Title: Times New Roman, 40 pt, Bold, Center]", "[Master, First level: Arial, 24 pt]", "[Master, Title Slide layout, Subtitle: Dark Red]", "[Save as recycling in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "a-different-bullet-style-for-each-level", "title": "A Different Bullet Style for Each Level",
        "summary": "Give main points a square and sub-bullets a dash, with one change for each level on the master.",
        "steps": [
            {"type": "learn", "title": "Levels that people can see",
             "html": "<p>Main points and sub-bullets should not look the same. Then your audience can see at once what belongs together.</p><p>So a task can ask for a different <strong>bullet style</strong> for each level.</p><!--term-->"
                     "<p>The text of a lower level is often smaller, and sometimes <strong>italic</strong>.</p><!--term-->",
             "terms": [term("Bullet style"), term("Italic")], "image": img("levels-and-bullets"),
             "after": "<p>The master has one line for each level. You change the line, and all the bullets of that level change.</p>",
             "cheat": [{"code": "First level", "say": "The main points"}, {"code": "Second level", "say": "The sub-bullets"}]},
            {"type": "quiz", "ask": "You want a dash in front of every sub-bullet in the talk. What do you change?",
             "options": ["The second level on the slide master", "The first level on the slide master", "The title on the slide master", "Each sub-bullet on each slide"],
             "answer": 0, "explain": "A sub-bullet is at level 2. One change on the second level reaches all of them."},
            {"type": "learn", "title": "Set one level at a time",
             "html": "<p>Try it: open <strong>Slide Master</strong>, then:</p><ol><li>Click <strong>First level</strong>. In the Bullets list, choose <strong>Square</strong>.</li><li>Click <strong>Second level</strong>. Choose <strong>Dash</strong>, then <strong>20 pt</strong>, then click <strong><em>I</em></strong> for italic.</li>"
                     "<li>Close the view and look at slides 2 and 3.</li></ol>",
             "deck": deck(*CHESS, tools=["master"], at=2),
             "after": "<p>The first level did not change when you worked on the second level. Each level has its own look.</p>",
             "powerpoint": BULLET, "cheat": [{"code": "Bullets", "say": "Home > Bullets (arrow), after you click a level on the master"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "On this master, level 1 has a square and level 2 has a dash. Nia clicks before It starts in May and presses Tab. Which mark does the line get?",
             "deck": deck(slide("Our contest", "Ten players", "It starts in May", sub("One game each week"), "The winner gets a cup"), master="1=k.square;2=k.dash"),
             "options": ["A dash", "A square", "A dot", "No mark at all"],
             "answer": 0, "explain": "Tab moves the line in to level 2, so it gets the look of level 2: a dash."},
            {"type": "fill", "ask": "Complete the sentences about levels.",
             "code": ["Main points are the", "[[first]] level.", "Sub-bullets are the", "[[second]] level.", "Click the [[line]] for a level,", "then choose its bullet."],
             "extra": ["third", "theme"],
             "explain": "Click the right line first. If the wrong bullets change, press Ctrl + Z."},
            {"type": "code", "title": "Find the mistake: the wrong level",
             "html": "<p>The task was: <strong>second-level text must be italic, with dash bullets</strong>. Someone clicked the wrong line on the master, so the main points changed.</p>"
                     "<p>Put it right on the master:</p><ul><li>First level: <strong>square</strong> bullets, <strong>not</strong> italic.</li><li>Second level: <strong>dash</strong> bullets, <strong>italic</strong>.</li></ul>",
             "deck": deck(*CHESS, tools=["master"], master="1=i.1,k.dash", at=2), "powerpoint": TIP_LEVELS,
             "hint": "Click First level, click I to switch italic off, and choose Square. Then click Second level, click I and choose Dash.",
             "checks": [master("First-level text has square bullets", "1=k.square"), chk("format", "First-level text is not italic", "The main points are still {got}. Click First level on the master, then click I.", slide=2, box="body", line=1, italic=False),
                        master("Second-level text is italic, with dash bullets", "2=i.1,k.dash"), FOLLOWS, same(*CHESS)],
             "solution": lines(CHESS, "[Master, First level: Not italic, Square bullet]", "[Master, Second level: Italic, Dash bullet]")},
            {"type": "code", "title": "Your turn: two levels",
             "html": "<p>Make these changes on the slide master.</p><ol><li>First-level text: <strong>Arial</strong>, <strong>28 pt</strong>, with <strong>square</strong> bullets.</li><li>Second-level text: <strong>Arial</strong>, <strong>20 pt</strong>, <strong>italic</strong>, with <strong>dash</strong> bullets.</li>"
                     "<li>Save the file as <strong>chess-club</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*CHESS, tools=["master"], save=SAVE_IN, at=2),
             "hint": "Do everything for First level. Then click Second level and do the rest. Choose the size too, even when it looks right already.",
             "checks": [master("First level: Arial, 28 pt", "1=f.arial,s.28"), master("First level: square bullets", "1=k.square"), master("Second level: Arial, 20 pt and italic", "2=f.arial,s.20,i.1"), master("Second level: dash bullets", "2=k.dash"),
                        FOLLOWS, same(*CHESS), saved("chess-club")],
             "solution": lines(CHESS, "[Master, First level: Arial, 28 pt, Square bullet]", "[Master, Second level: Arial, 20 pt, Italic, Dash bullet]", "[Save as chess-club in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "background-colour-on-the-master", "title": "Background Colour",
        "summary": "Give every slide the same background from the master, and make sure that the words are easy to read on it.",
        "steps": [
            {"type": "learn", "title": "One background for every slide",
             "html": "<p>A background colour is part of the look too. If you set it on the slide master, every slide gets it, and new slides get it as well.</p><!--term-->"
                     "<p>Try it: open <strong>Slide Master</strong>. Click <strong>Background Styles</strong> and choose <strong>Pale Green</strong>. Then close the view.</p>",
             "terms": [term("Background Styles")], "deck": deck(*BAKE, tools=["master"], at=1),
             "powerpoint": BACK, "cheat": [{"code": "Background Styles", "say": "Slide Master tab: a new background for every slide"}]},
            {"type": "quiz", "ask": "A task says: every slide must have a pale yellow background. Where do you set it?",
             "options": ["On the top slide in Slide Master view", "On the title slide in Normal view", "On the layout master for Title Slide", "On each slide, one after the other"],
             "answer": 0, "explain": "The top slide is the slide master. It reaches every slide with one change."},
            {"type": "learn", "title": "Can people read it?",
             "html": "<p>Your words need good <strong>contrast</strong>. That means a big difference between light and dark: dark words on a light background, or light words on a dark one.</p>"
                     "<p>Try it: give the master a <strong>Dark Green</strong> background. The words are now hard to read. Then change <strong>Title</strong>, <strong>First level</strong> and <strong>Second level</strong> to <strong>White</strong>.</p>",
             "image": img("easy-and-hard-backgrounds"), "deck": deck(*BAKE, tools=["master"], at=2),
             "after": "<p>A pale background is quicker, because your dark words still work on it. If you choose a dark background, you must change every level of the text.</p>",
             "cheat": [{"code": "Pale background", "say": "Use dark words"}, {"code": "Dark background", "say": "Use white or very light words at every level"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "The master of this talk has black words on white. Sami changes only the background to Dark Blue. What is the problem?",
             "deck": deck(BAKE[1], BAKE[3]),
             "options": ["The words are too dark for the background", "The words are too small for the background", "The background is only on one slide", "The bullets change to another style"],
             "answer": 0, "explain": "Black on dark blue has almost no contrast. He should pick a pale background, or make the words white."},
            {"type": "fill", "ask": "Complete the sentences about backgrounds.",
             "code": ["Set the background on the", "[[top]] slide.", "On a pale background, use", "[[dark]] words.", "On a dark background, use", "[[light]] words."],
             "extra": ["last", "italic"],
             "explain": "The bigger the difference between the words and the background, the easier they are to read."},
            {"type": "code", "title": "Find the mistake: words that disappear",
             "html": "<p>The words on this master are dark blue, and so is the background. Nobody can read the slides.</p><p>Keep the words <strong>dark blue</strong>. Change the background of every slide to <strong>Pale Blue</strong>.</p>",
             "deck": deck(*BAKE, tools=["master"], master="t=c.darkblue;1=c.darkblue;2=c.darkblue;bg=darkblue", at=1),
             "hint": "Click Slide Master. Make sure that the top slide is chosen. Then click Background Styles and Pale Blue.",
             "checks": [master("The background on the slide master is Pale Blue", "bg=paleblue"), master("The words are still dark blue", "t=c.darkblue;1=c.darkblue;2=c.darkblue"),
                        chk("contrast", "All the words are easy to read", "The words need more contrast. {got}.", min=4.5), same(*BAKE)],
             "solution": lines(BAKE, "[Master, background: Pale Blue]")},
            {"type": "code", "title": "Your turn: put it all together",
             "html": "<p>This task uses all four lessons.</p><ol><li>Headings on the slide master: <strong>Georgia</strong>, <strong>bold</strong>, <strong>Dark Red</strong>.</li><li>First-level text: <strong>square</strong> bullets.</li><li>Background of every slide: <strong>Pale Yellow</strong>.</li>"
                     "<li>One slide has direct formatting. Make it follow the master.</li><li>Save the file as <strong>bake-sale</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(BAKE[0], BAKE[1], red(BAKE[2]), BAKE[3], tools=["master", "reset"], save=SAVE_IN, at=1), "powerpoint": TIP_LOOK,
             "hint": "Do steps 1 to 3 in Slide Master view. Close it, then click slide 3 and Reset. Save last.",
             "checks": [master("The headings are Georgia, bold and dark red", "t=f.georgia,b.1,c.darkred"), master("First-level text has square bullets", "1=k.square"), master("The background is Pale Yellow", "bg=paleyellow"),
                        FOLLOWS, chk("contrast", "All the words are easy to read", "The words need more contrast. {got}.", min=4.5), same(*BAKE), saved("bake-sale")],
             "solution": lines(BAKE, "[Reset slide 3]", "[Master, Title: Georgia, Bold, Dark Red]", "[Master, First level: Square bullet]", "[Master, background: Pale Yellow]", "[Save as bake-sale in Paper 2]")},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "lines-shapes-and-a-logo", "title": "Lines, Shapes and a Logo in an Exact Place",
        "summary": "Put a logo and a line on the master once, and type their exact size and position in centimetres.",
        "steps": [
            {"type": "learn", "title": "One logo for all your slides",
             "html": "<p>Many organisations want their logo on every slide.</p><!--term--><p>Do not paste it on each slide. Put it on the slide master once. Then it is on every slide, always in the same place.</p>"
                     "<p>A line or another shape works in the same way. People often use a line to keep the footer apart from the text.</p>"
                     "<p>Try it: open <strong>Slide Master</strong> and click <strong>Insert Logo</strong>. A bicycle comes on the master. Close the view and look at the slides. The logo is on all of them, but it is much too big.</p>",
             "terms": [term("Logo")], "deck": deck(*BIKES, tools=["master", "mobjects"], logo="bicycle", at=2),
             "after": "<p>Things on the master are <strong>behind</strong> the words of your slides. You cannot click them on a slide. To change them, you go back to the master.</p>",
             "powerpoint": LOGO, "cheat": [{"code": "Logo on the master", "say": "Insert it once, on the top slide"}]},
            {"type": "quiz", "ask": "You click the logo on slide 3, but you cannot select it. Why?",
             "options": ["The logo is on the slide master", "The logo has no alt text", "The logo is too small to click", "The slide has the wrong layout"],
             "answer": 0, "explain": "Open Slide Master view. There you can select the logo and change it for every slide."},
            {"type": "learn", "title": "Say exactly where",
             "html": "<p>A task can ask for an exact size and place, such as: <em>2 cm high, 30 cm from the left, 0.5 cm from the top</em>. Do not guess with the mouse. Type the numbers.</p><!--term-->"
                     "<p>PowerPoint measures to the <strong>top left corner</strong> of the object.</p>"
                     "<p>Try it: open <strong>Slide Master</strong> and click <strong>Logo</strong>. Type <strong>2</strong> for Height, <strong>30</strong> for Horizontal position and <strong>0.5</strong> for Vertical position.</p>",
             "terms": [term("Position")], "image": img("position-from-left-and-top"), "deck": deck(*BIKES, tools=["master", "mobjects"], logo="bicycle", master="pic=n.bicycle,x.1244,y.553,h.800", at=2),
             "after": "<p>When you type the height, the width changes too. So the logo keeps its shape.</p>",
             "powerpoint": {**LOGO, "path": "Picture Format > Size (the small arrow) > Position"}, "cheat": [{"code": "Horizontal position", "say": "How far from the left side of the slide"}, {"code": "Vertical position", "say": "How far from the top of the slide"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The logo is 0.5 cm from the top. Ana types 16 for Vertical position. Where does the logo go?",
             "deck": deck(BIKES[1], master="pic=n.bicycle,x.3000,y.50,h.200"),
             "options": ["Down, near the bottom of the slide", "Up, over the top edge of the slide", "To the left side of the slide", "To the middle of the slide"],
             "answer": 0, "explain": "The slide is 19.05 cm high. So 16 cm from the top is near the bottom."},
            {"type": "fill", "ask": "Complete the sentences about position.",
             "code": ["Horizontal position is", "measured from the [[left]].", "Vertical position is", "measured from the [[top]].", "Both are in [[centimetres]]."],
             "extra": ["right", "points"],
             "explain": "Both go to the top left corner of the object. The thickness of a line is in points (pt)."},
            {"type": "code", "title": "Find the mistake: a logo under the title",
             "html": "<p>Someone put the logo on the master, but it is in the same place as the headings. Nobody can read them well.</p><p>Do not delete the logo. Make it <strong>2 cm</strong> high, and put it <strong>30 cm</strong> from the left and <strong>0.5 cm</strong> from the top.</p>",
             "deck": deck(*BIKES, tools=["master", "mobjects"], logo="bicycle", master="t=c.darkblue;pic=n.bicycle,x.300,y.100,h.360", at=2), "powerpoint": TIP_PLACE,
             "hint": "Click Slide Master, then Logo. Type 2 for Height, 30 for Horizontal position and 0.5 for Vertical position.",
             "checks": [master("The logo is 2 cm high", "pic=n.bicycle,h.200"), master("The logo is in the right place", "pic=x.3000,y.50"), ROOM, same(*BIKES)],
             "solution": lines(BIKES, "[Master, Logo: Bicycle, 2 cm high, 30 cm from the left, 0.5 cm from the top]")},
            {"type": "code", "title": "Your turn: a line and a logo",
             "html": "<p>Put both of these on the slide master.</p><ol><li>The bicycle logo: <strong>2 cm</strong> high, <strong>30 cm</strong> from the left, <strong>0.5 cm</strong> from the top.</li>"
                     "<li>A line: <strong>Dark Red</strong>, <strong>3 pt</strong>, <strong>29 cm</strong> wide, <strong>2.4 cm</strong> from the left, <strong>17.4 cm</strong> from the top.</li><li>Save the file as <strong>bike-club</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*BIKES, tools=["master", "mobjects"], logo="bicycle", save=SAVE_IN, at=2), "powerpoint": RULE,
             "hint": "Click Insert Logo and type its three numbers. Then click Insert Line. Choose its color and weight, and type its three numbers.",
             "checks": [master("The logo is 2 cm high", "pic=n.bicycle,h.200"), master("The logo is in the right place", "pic=x.3000,y.50"), master("The line is dark red and 3 pt", "line=c.darkred,wt.300"), master("The line has the right width and place", "line=w.2900,x.240,y.1740"),
                        ROOM, same(*BIKES), saved("bike-club")],
             "solution": lines(BIKES, "[Master, Logo: Bicycle, 2 cm high, 30 cm from the left, 0.5 cm from the top]", "[Master, Line: Dark Red, 3 pt, 29 cm wide, 2.4 cm from the left, 17.4 cm from the top]", "[Save as bike-club in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "headers-and-footers-exam-details", "title": "Headers and Footers: Your Exam Details",
        "summary": "Put a name, a centre number and a candidate number in the same place on every slide.",
        "steps": [
            {"type": "learn", "title": "Whose work is it?",
             "html": "<p>In the exam, many people print the same slides. So each slide must say who made it. A task often asks for your name and two numbers.</p><!--term--><!--term-->"
                     "<p>On this page we use a made-up person: <strong>Sam Lee ZZ999 9999</strong>. Please do <strong>not</strong> type your own numbers here. Keep them for the exam.</p>",
             "terms": [term("Centre number"), term("Candidate number")],
             "cheat": [{"code": "ZZ999", "say": "A made-up centre number"}, {"code": "9999", "say": "A made-up candidate number"}]},
            {"type": "quiz", "ask": "Why must your details be on every slide?",
             "options": ["So the examiner knows whose work each slide is", "So the slides stay in the right order", "So the words on the slides are bigger", "So the file gets the right name"],
             "answer": 0, "explain": "Printed pages can get mixed up. Your details show that a slide is yours."},
            {"type": "learn", "title": "Three boxes at the bottom",
             "html": "<p>The master has three small boxes at the bottom: one for the <strong>date</strong>, one for the <strong>footer</strong> and one for the <strong>slide number</strong>. The master decides where they are. You decide what goes in them.</p>"
                     "<p>Try it:</p><ol><li>Click <strong>Header &amp; Footer</strong>.</li><li>Tick <strong>Footer</strong> and type <strong>Sam Lee ZZ999 9999</strong>.</li><li>Click <strong>Apply to All</strong>.</li><li>Open <strong>Slide Master</strong>. The footer box on the master has the details too.</li></ol>",
             "image": img("three-footer-boxes"), "deck": deck(*OWLS, tools=["master", "footer"], at=2),
             "after": "<p>There is no header box on a slide. If a task wants the details at the top, you move the footer box to the top on the master.</p>",
             "powerpoint": FOOT, "cheat": [{"code": "Insert > Header & Footer", "say": "Tick Footer, type the details, click Apply to All"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 2 is open. Leo types his details in the Header & Footer box and clicks Apply, not Apply to All. Which slides get the details?",
             "deck": deck(*OWLS[:3]),
             "options": ["Only slide 2", "Slides 1, 2 and 3", "Slides 2 and 3", "Only the title slide"],
             "answer": 0, "explain": "Apply is for the slide that is open. Apply to All is for every slide."},
            {"type": "fill", "ask": "Complete the sentences about exam details.",
             "code": ["Type your details in the", "[[footer]] box.", "Click Apply to [[All]].", "Then they are on [[every]] slide", "in the same place."],
             "extra": ["title", "one"],
             "explain": "Look at the title slide too. It also needs your details."},
            {"type": "code", "title": "Find the mistake: details on one slide",
             "html": "<p>Every slide must show <strong>Sam Lee ZZ999 9999</strong> in the footer. Someone clicked the wrong button, so only slide 2 has the details.</p><p>Put them on <strong>every</strong> slide, the title slide too.</p>",
             "deck": deck(OWLS[0], {**OWLS[1], "footer": SAM}, *OWLS[2:], tools=["master", "footer"], at=2), "powerpoint": TIP_DETAILS,
             "hint": "Click Header & Footer. The words are there already. Leave Don\u2019t show on title slide empty, and click Apply to All.",
             "checks": [footer(), ROOM, same(*OWLS)],
             "solution": lines(OWLS, f"[Footer: {SAM}]")},
            {"type": "code", "title": "Your turn: details and a line",
             "html": "<ol><li>Put <strong>Sam Lee ZZ999 9999</strong> in the footer of every slide.</li><li>On the slide master, add a line above the footer: <strong>Dark Blue</strong>, <strong>1.5 pt</strong>, <strong>29 cm</strong> wide, <strong>2.4 cm</strong> from the left, <strong>17.4 cm</strong> from the top.</li>"
                     "<li>Save the file as <strong>owl-walk</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*OWLS, tools=["master", "mobjects", "footer"], logo="owl", save=SAVE_IN, at=1),
             "hint": "For 1, click Header & Footer and use Apply to All. For 2, click Slide Master, then Insert Line, and type the numbers.",
             "checks": [footer(), master("The line is dark blue and 1.5 pt", "line=c.darkblue,wt.150"), master("The line has the right width and place", "line=w.2900,x.240,y.1740"), ROOM, same(*OWLS), saved("owl-walk")],
             "solution": lines(OWLS, f"[Footer: {SAM}]", "[Master, Line: Dark Blue, 1.5 pt, 29 cm wide, 2.4 cm from the left, 17.4 cm from the top]", "[Save as owl-walk in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "automatic-slide-numbers", "title": "Automatic Slide Numbers and Moving Placeholders",
        "summary": "Turn on numbers that are always right, and move the number box on the master to move every number.",
        "steps": [
            {"type": "learn", "title": "Numbers that are always right",
             "html": "<p>If you type a 3 on slide 3 and then move the slide, the 3 is wrong. An automatic number is never wrong, because PowerPoint counts for you.</p><!--term-->"
                     "<p>Try it: click <strong>Slide Number</strong>, tick <strong>Slide number</strong> and click <strong>Apply to All</strong>. Then move slide 3 up. Its number changes at once.</p>",
             "terms": [term("Automatic slide number")], "deck": deck(*APPLES, tools=["footer", "move"], at=3),
             "powerpoint": {**NUMBER, "path": "Insert > Slide Number", "note": "Tick <strong>Slide number</strong>. Leave <strong>Don\u2019t show on title slide</strong> empty if every slide needs a number. Then click <strong>Apply to All</strong>."},
             "cheat": [{"code": "Insert > Slide Number", "say": "Tick Slide number and click Apply to All"}, {"code": "\u2039#\u203a", "say": "The place of the number on the master"}]},
            {"type": "quiz", "ask": "What do you see in the slide number box on the slide master?",
             "options": ["\u2039#\u203a", "1", "The number of slides", "Your candidate number"],
             "answer": 0, "explain": "The master is for all slides, so it cannot show one number. \u2039#\u203a means: the number of the slide goes here."},
            {"type": "learn", "title": "Move the box, move every number",
             "html": "<p>The number is usually at the bottom right. A task can ask for another place, such as the top right. You move the box on the master.</p><!--term-->"
                     "<p>Try it: open <strong>Slide Master</strong> and click <strong>Slide number box</strong>. Type <strong>0</strong> for Vertical position. Close the view and look at all the slides.</p>",
             "terms": [term("Slide number placeholder")], "image": img("moving-the-number-box"), "deck": deck(*every(APPLES, number=True), tools=["master", "mnumber", "footer"], at=2),
             "after": "<p>The horizontal position stayed the same, so the number is still on the right. It went straight up. The other boxes on the master, such as the footer, can move in the same way in PowerPoint.</p>",
             "powerpoint": NUMBER, "cheat": [{"code": "Move the \u2039#\u203a box", "say": "On the top slide in Slide Master view"}], "remember": REM[7]},
            {"type": "quiz", "title": "Predict the result", "ask": "Zoe moves the number box to the top right on the slide master. But no slide shows a number yet. What must she do?",
             "deck": deck(*APPLES[:3], master="num=x.2392,y.0"),
             "options": ["Turn the number on with Apply to All", "Type the numbers in the box", "Move the box on every slide", "Save the file and open it again"],
             "answer": 0, "explain": "The master sets the place. Insert > Slide Number shows the number on the slides."},
            {"type": "fill", "ask": "Complete the sentences about slide numbers.",
             "code": ["The [[master]] sets where the", "number goes.", "[[Insert]] > Slide Number", "shows it.", "Never [[type]] the number."],
             "extra": ["Reset", "move"],
             "explain": "Two jobs: set the place on the master, then turn the number on."},
            {"type": "code", "title": "Find the mistake: every slide says 3",
             "html": "<p>Someone wanted slide numbers, but typed <strong>3</strong> in the footer. Now every slide says 3.</p><p>Take the 3 out of the footer. Then give <strong>every</strong> slide an <strong>automatic</strong> slide number.</p>",
             "deck": deck(*every(APPLES, footer="3"), tools=["master", "footer"], at=2), "powerpoint": TIP_AUTO,
             "hint": "Click Slide Number. Take the tick away from Footer, and tick Slide number. Then click Apply to All.",
             "checks": [chk("footer", "The typed 3 is gone from the footer", "{got}. Take the tick away from Footer and click Apply to All.", title=False, is_=False), NUMBERS, same(*APPLES)],
             "solution": lines(APPLES, "[Footer: none]", "[Slide numbers: on]")},
            {"type": "code", "title": "Your turn: numbers at the top",
             "html": "<ol><li>On the slide master, move the slide number box to the top: <strong>0 cm</strong> from the top. Keep it <strong>23.92 cm</strong> from the left.</li><li>Show automatic slide numbers on every slide, the title slide too.</li>"
                     "<li>Add a new slide at the end. Title: <strong>Thank you</strong>. Bullet: <strong>See you on Saturday</strong>. Look at its number.</li><li>Save the file as <strong>apple-day</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*APPLES, tools=["master", "mnumber", "footer", "new"], save=SAVE_IN, at=4),
             "hint": "For 1, click Slide Master, then Slide number box, and type 0 for Vertical position. For 2, click Slide Number and use Apply to All. Then add the slide.",
             "checks": [master("The number box is at the top right on the master", "num=x.2392,y.0"), NUMBERS, chk("slides", "There are 5 slides", "There should be 5 slides. There are {got}.", is_=5),
                        chk("text", "The title of slide 5 is Thank you", "The title of slide 5 should be: Thank you. It is {got}.", slide=5, box="title", is_="Thank you"), chk("text", "Slide 5 says See you on Saturday", "The bullet on slide 5 should be: See you on Saturday. It is {got}.", slide=5, box="body", is_="See you on Saturday"),
                        ROOM, same(*APPLES), saved("apple-day")],
             "solution": lines([*APPLES, slide("Thank you", "See you on Saturday")], "[Master, Slide number box: 0 cm from the top]", "[Slide numbers: on]", "[Save as apple-day in Paper 2]")},
        ]})

    # ---------- Lesson 8 ----------
    out.append({
        "id": "section-2-quiz-and-exam-task", "title": "Section 2 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: one master slide for the open day of a lighthouse.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first seven lessons of this section. Now you can:</p><ul><li>open the slide master and change the look of every slide</li><li>set the font, size, colour and bullet for headings and for each level of text</li><li>set one background for all slides</li>"
                     "<li>put a logo and a line in an exact place</li><li>add exam details and automatic slide numbers to every slide</li><li>find a slide that does not follow the master, and reset it</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which slide do you click first in Slide Master view, if every slide must change?",
             "options": ["The top slide on the left", "The Title Slide layout", "The last layout in the list", "The Title Only layout"],
             "answer": 0, "explain": "The top slide is the slide master. The others are layout masters."},
            {"type": "quiz", "ask": "If you make a heading red on one slide, that heading still follows the colour on the master.", "options": ["True", "False"], "answer": 1,
             "explain": "False. That is direct formatting. The heading stays red until you reset the slide."},
            {"type": "quiz", "ask": "A task says: second-level text must have dash bullets. What do you do?",
             "options": ["Click the second level on the master and choose a dash", "Click the first level on the master and choose a dash", "Type a dash in front of each sub-bullet", "Give every slide another layout"],
             "answer": 0, "explain": "One change on the second level reaches every sub-bullet."},
            {"type": "quiz", "ask": "A logo is 1 cm from the left and 16 cm from the top. In which corner is it?",
             "options": ["Bottom left", "Top left", "Bottom right", "Top right"],
             "answer": 0, "explain": "It is close to the left side, and 16 cm down on a slide that is 19.05 cm high."},
            {"type": "quiz", "ask": "A logo on the slide master is on every slide, and always in the same place.", "options": ["True", "False"], "answer": 0,
             "explain": "True. That is why you put it on the master, and not on each slide."},
            {"type": "quiz", "ask": "Which button puts the footer on every slide?",
             "options": ["Apply to All", "Apply", "Reset", "Background Styles"],
             "answer": 0, "explain": "Apply is only for the slide that is open."},
            {"type": "quiz", "ask": "What does \u2039#\u203a on the slide master mean?",
             "options": ["The slide number goes here", "The slide has a mistake", "The date goes here", "The slide is hidden"],
             "answer": 0, "explain": "It is the slide number placeholder. Each slide shows its own number there."},
            {"type": "quiz", "ask": "Every slide has the new font, but slide 5 does not. What is the best first step?",
             "options": ["Click slide 5 and choose Reset", "Change the font on slide 5 by hand", "Delete slide 5 and make it again", "Change the master a second time"],
             "answer": 0, "explain": "Slide 5 has direct formatting. Reset takes it away, so the slide follows the master."},
            {"type": "fill", "ask": "Complete the sentences about the master slide.",
             "code": ["Change the [[top]] slide.", "It reaches every slide.", "A slide with direct formatting", "needs a [[Reset]].", "Then look at [[every]] slide."],
             "extra": ["last", "footer"],
             "explain": "These three steps work for every master slide task."},
            {"type": "code", "project": True, "title": "Exam task: Gull Point Lighthouse Open Day",
             "html": "<p>You are helping a lighthouse to get its slides ready for an open day. The six slides are already imported.</p>"
                     "<ol><li>Open the master slide. Make these changes there, not on each slide.</li><li>Headings: Times New Roman, 40 pt, bold, dark blue.</li><li>First-level text: Arial, 28 pt, with square bullets.</li><li>Second-level text: Arial, 24 pt, italic, with dash bullets.</li>"
                     "<li>Background: pale yellow.</li><li>Lighthouse logo, 2 cm high, in the bottom left corner.</li><li>A dark blue line, 3 pt, across the slide above the footer.</li><li>\u201cSam Lee ZZ999 9999\u201d in the middle of the footer, on every slide.</li>"
                     "<li>Automatic slide numbers at the top right, on every slide.</li><li>Make slide 4 follow the master.</li><li>Save as <strong>lighthouse</strong> in the <strong>Paper 2</strong> folder.</li></ol>"
                     "<p>Use these exact places:</p><ul><li><strong>Logo:</strong> 0.5 cm from the left, 16.9 cm from the top</li><li><strong>Line:</strong> 29.21 cm wide, 2.33 cm from the left, 17.4 cm from the top</li><li><strong>Slide number box:</strong> 23.92 cm from the left, 0 cm from the top</li></ul>",
             "powerpoint": TIP_END, "deck": deck(*GULL[:3], red(GULL[3]), *GULL[4:], tools=["master", "mobjects", "mnumber", "footer", "reset"], save=SAVE_IN, at=1),
             "hint": "Steps 2 to 7 and the place of the number box are in Slide Master view. Choose every size, even when it looks right already. Close the view for steps 8 to 10. Save last: if you change something after saving, save it again.",
             "checks": [master("Headings: Times New Roman, 40 pt, bold, dark blue", "t=f.times,s.40,b.1,c.darkblue"), master("First level: Arial, 28 pt, square bullets", "1=f.arial,s.28,k.square"), master("Second level: Arial, 24 pt, italic, dash bullets", "2=f.arial,s.24,i.1,k.dash"),
                        master("The background is pale yellow", "bg=paleyellow"), master("The logo is 2 cm high, in the bottom left corner", "pic=n.lighthouse,h.200,x.50,y.1690"), master("The line is dark blue, 3 pt, above the footer", "line=c.darkblue,wt.300,w.2921,x.233,y.1740"),
                        footer(), master("The number box is at the top right on the master", "num=x.2392,y.0"), NUMBERS, FOLLOWS, ROOM, chk("contrast", "All the words are easy to read", "The words need more contrast. {got}.", min=4.5), same(*GULL), saved("lighthouse")],
             "solution": lines(GULL, "[Master, Title: Times New Roman, 40 pt, Bold, Dark Blue]", "[Master, First level: Arial, 28 pt, Square bullet]", "[Master, Second level: Arial, 24 pt, Italic, Dash bullet]", "[Master, background: Pale Yellow]",
                               "[Master, Logo: Lighthouse, 2 cm high, 0.5 cm from the left, 16.9 cm from the top]", "[Master, Line: Dark Blue, 3 pt, 29.21 cm wide, 2.33 cm from the left, 17.4 cm from the top]", "[Master, Slide number box: 0 cm from the top]",
                               f"[Footer: {SAM}]", "[Slide numbers: on]", "[Reset slide 4]", "[Save as lighthouse in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program. You need the practice file and the logo.</p>"
                     "<ol><li>Download the practice file and <strong>lighthouse-logo.png</strong>. Open the practice file in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>View</strong> &gt; <strong>Slide Master</strong>, then the <strong>top</strong> slide on the left.</li><li>Do steps 2 to 7 of the exam task there. For the logo, use <strong>Insert</strong> &gt; <strong>Pictures</strong>.</li>"
                     "<li>Move the <strong>\u2039#\u203a</strong> box to the top right. Then click <strong>Slide Master</strong> &gt; <strong>Close Master View</strong>.</li><li>Click <strong>Insert</strong> &gt; <strong>Header &amp; Footer</strong>. Tick <strong>Slide number</strong> and <strong>Footer</strong>, type the details and click <strong>Apply to All</strong>.</li>"
                     "<li>Click slide 4 and choose <strong>Home</strong> &gt; <strong>Reset</strong>.</li><li>Save the file as <strong>lighthouse-finished</strong>.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Open its slide master too, and look at each line and box there.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 1, 3, 0, 2]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-2.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-2.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
