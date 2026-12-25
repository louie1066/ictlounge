"""Builds content/powerpoint-igcse/section-2.json (PowerPoint for IGCSE ICT, Section 2 The Master Slide). Run: python3 scripts/make_powerpoint_igcse_section2.py
PR 2a: lessons 1 to 4. Lessons 5 to 8, the notes page and the practice files come in PR 2b.

Tasks are as in Section 1. "master" in a deck is the look of the slide master as one short text, and the tool "master" is Slide Master view: see the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences and plan: claude/powerpoint-igcse-section2-proposal.md.
Checked on 25 Dec 2026 against Microsoft support: View > Slide Master; the slide master is the top slide, with its layouts under it; Slide Master > Close Master View; not in PowerPoint for the web.
Bullets: on the master, select the line for a level, then Home > the arrow beside Bullets; a symbol that is not in the list: Bullets and Numbering > Customize. Slide Master > Background Styles > Format Background >
Solid fill. In our practice file the Title Slide layout has its own heading size (60 pt) and is centred, so these two do not follow the slide master.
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
}
REM = {
    1: ["Choose View, then Slide Master.", "Click the top slide before you change anything."],
    2: ["Format headings on the master, not on each slide.", "If one slide does not follow the master, click it and choose Home, then Reset."],
    3: ["On the master, click the line for the level you want.", "Then choose its bullet, font and size."],
    4: ["Set the background on the top slide, so that every slide gets it.", "Then check that the words are easy to read."],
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
SAVE_IN = {"folders": ["Documents", "Paper 2"], "name": "Presentation1"}

RADIO = [first("Radio Club", "Tune in at lunch"), slide("What we play", "New songs every Monday", "Old hits on Friday"), two("Who does what", ["Speakers", "Editors"], ["Music team", "News team"]), slide("Join us", "Come to room 4", "Bring your ideas")]
GREEN = [first("Recycling Team", "We need your help"), slide("What goes where", "Paper goes in the blue bins", "Cans go in the red bins"), slide("What we did last year", "We filled 90 blue bins", "We planted 12 trees"), slide("Help us", "Meet us at the bins on Tuesday", "Wear old clothes")]
CHESS = [first("Chess Club", "Everyone is welcome"), slide("Learn to play", "We meet at lunch", sub("In the library"), sub("On Tuesday and Thursday"), "We have ten boards"), slide("Our contest", "It starts in May", sub("One game each week"), "The winner gets a cup")]
BAKE = [first("Bake Sale", "In the main hall"), slide("What you can buy", "Cakes", sub("Carrot cake has no nuts"), "Bread and rolls"), slide("How to help", "Bake something small", sub("Write a list of what is in it"), "Sell cakes for ten minutes"), slide("When it is", "Friday at 12", "Bring some coins")]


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
