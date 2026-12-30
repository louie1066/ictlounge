"""Builds content/powerpoint-course/section-3.json (PowerPoint Basic, Section 3 Text on Slides). Run: python3 scripts/make_powerpoint_section3.py
Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes3.py. Practice files: scripts/make_powerpoint_practice.py 3.

Checked on 22 Dec 2026 against Microsoft support: Use keyboard shortcuts to create PowerPoint presentations (Ctrl + B, Ctrl + L, E and R, Ctrl + Shift + > and <),
Add text, bullets, and sub-bullets (Tab, Shift + Tab, Increase List Level; the page is about PowerPoint for the web), Change text alignment, indentation, and spacing
in PowerPoint (Home > Line spacing), Check spelling in your presentation (Review > Spelling, right-click, Ignore All, Add to Dictionary), Check spelling and grammar
in Office (F7), Make your PowerPoint presentations accessible to people with disabilities (18 pt or larger, sans serif fonts, strong contrast).
"Five points" and "24 pt" are our own advice, so the lessons do not call them rules."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import txt

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Bullet point": "A short line of text with a small mark, such as a dot, in front of it.",
    "Sub-bullet": "A point that belongs to the point above it. It is moved in to the right.",
    "List level": "How far in a point sits. Main points are level 1 and sub-bullets are level 2.",
    "Font": "The design of the letters, such as Arial or Times New Roman.",
    "Font size": "How big the letters are.",
    "pt": "Short for point, the unit for font size. A bigger number means bigger letters.",
    "Bold": "Makes text thicker and darker so that it stands out.",
    "Font colour": "The colour of the letters.",
    "Alignment": "Where text lines up in its box: left, center or right.",
    "Line spacing": "How far apart the lines of text are.",
    "Wall of text": "A slide with so many words that people read it and stop listening to you.",
    "Key word": "A word that carries the main meaning. Keep the key words and cut the rest.",
    "Contrast": "How different the text colour is from the colour behind it.",
    "Sans serif font": "A font with no small lines at the ends of its letters, such as Arial.",
    "Spelling mark": "A wavy red line under a word that PowerPoint thinks is spelled wrong.",
    "Proofread": "Read your work slowly to find mistakes.",
}
REM = {
    1: ["Click at the start of a point and press Tab to make it a sub-bullet. Press Shift + Tab to move it back.", "Use a sub-bullet only to add a detail to the point above it."],
    2: ["Select the text first, then change its font, size or bold.", "Make the title bigger than the rest of the text."],
    3: ["Line up lists on the left. Center only short text, such as a title.", "Do not use colour as the only way to show that something is important."],
    4: ["Put short points on the slide and say the rest out loud.", "Try to keep to five short points or fewer on a slide."],
    5: ["Do not use text smaller than 18 pt. For main points, 24 pt or bigger is better.", "Use dark text on a light background, or light text on a dark one."],
    6: ["Press F7 to check the spelling.", "The checker can miss a real word in the wrong place, such as \"form\" for \"from\". Read every slide yourself."],
}

# "In PowerPoint" boxes
BULLETS = {"path": "Home > Bullets", "note": "The points in a Title and Content slide have bullets already. Click <strong>Bullets</strong> to turn them off or on for the lines you select."}
LEVEL = {"path": "Home > Increase List Level", "win": "Tab", "note": "Put the cursor at the <strong>start</strong> of the point before you press <kbd>Tab</kbd>. In the middle of a line, <kbd>Tab</kbd> makes a gap in the text. "
         "To move the point back, press <kbd>Shift</kbd> + <kbd>Tab</kbd> or click <strong>Decrease List Level</strong>."}
FONT = {"path": "Home > Font (the box with the font name)", "note": "To change all the text in a box, click in the box and press <kbd>Ctrl</kbd> + <kbd>A</kbd> first."}
SIZE = {"path": "Home > Font Size (the box with a number)", "win": "Ctrl + Shift + >", "note": "The keys <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>&gt;</kbd> make the text bigger, one step at a time. <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>&lt;</kbd> makes it smaller."}
BOLD = {"path": "Home > Bold (the B button)", "win": "Ctrl + B", "mac": "Command + B", "note": "Press the same keys again to turn Bold off."}
COLOUR = {"path": "Home > Font Color (the arrow beside the letter A)", "note": "PowerPoint shows rows of colours. The dark ones are the easiest to read on a white slide."}
ALIGN = {"path": "Home > Center (or Align Left, Align Right)", "win": "Ctrl + E", "note": "<kbd>Ctrl</kbd> + <kbd>L</kbd> lines text up on the left, and <kbd>Ctrl</kbd> + <kbd>R</kbd> on the right."}
SPACING = {"path": "Home > Line Spacing", "note": "Select all the points first, so that every line gets the same spacing."}
SAYIT = {"mouse": "click <strong>Notes</strong> at the bottom of the window, then type there what you want to say.", "note": "The notes help you while you speak. Your audience does not see them on the slides."}
TESTIT = {"path": "Slide Show > From Beginning", "win": "F5", "note": "Then walk to the back of the room. If you cannot read a slide from there, your audience cannot read it either."}
SPELL = {"path": "Review > Spelling", "win": "F7", "mouse": "right-click the word with the red line, then click the right spelling.",
         "note": "Is it a name, and is it right? Click <strong>Ignore All</strong>. To stop the red line in other presentations too, click <strong>Add to Dictionary</strong>."}


def term(word):
    return {"word": word, "say": T[word]}


def f(text, look="", line=""):   # a line with formats (see js/powerpoint-course.js)
    return {"t": text, **({"look": look} if look else {}), **({"f": line} if line else {})}


def sub(text):   # a sub-bullet
    return f(text, line="lv:1")


def fmt(n, box, label, fail, **kw):
    return chk("format", label, fail, slide=n, box=box, **kw)


def sol(slides, *done):   # a finished presentation as solution lines. Formats are in "done" as [Format ...] lines
    out = []
    say = lambda x: x["t"] if isinstance(x, dict) else x
    for n, s in enumerate(slides, 1):
        out += [f"Slide {n}", "Title: " + say(s["title"])] + (["Subtitle: " + say(s["subtitle"])] if s.get("subtitle") else [])
        out += [("-- " if isinstance(x, dict) and "lv:1" in x.get("f", "") else "- ") + say(x) for x in s.get("body", [])]
    return out + list(done)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "bullets-and-sub-bullets", "title": "Bullets and Sub-bullets",
        "summary": "Write points that are easy to follow, and add a detail under a point with the Tab key.",
        "steps": [
            {"type": "learn", "title": "One line, one point",
             "html": "<p>You know this already: in a Title and Content slide, every line starts with a dot. Each line is a <strong>bullet point</strong>. Press <kbd>Enter</kbd> and the next one begins.</p><!--term-->"
                     "<p>Bullets show people where each point starts. They work best with a few words, not with whole sentences.</p>"
                     "<p>Try it: click after <strong>Clean its home</strong>, press <kbd>Enter</kbd> and add a point of your own. Then click the <strong>Bullets</strong> button twice and watch the dot.</p>",
             "terms": [term("Bullet point")], "deck": deck(slide("Looking after a rabbit", "Give it hay", "Clean its home"), tools=["list"]),
             "after": "<p>Pressed <kbd>Enter</kbd> once too often? Press <kbd>Backspace</kbd> until the cursor is back at the end of your last point.</p>",
             "powerpoint": BULLETS, "cheat": [{"code": "Enter", "say": "Starts the next bullet point"}, {"code": "Home > Bullets", "say": "Turns the dots on or off"}]},
            {"type": "quiz", "ask": "You are at the end of a bullet point and you press Enter. What happens?",
             "options": ["A new bullet point starts", "A new slide starts", "The text gets bigger", "The slide show starts"],
             "answer": 0, "explain": "Enter starts the next point. For a new slide, you press Ctrl + M."},
            {"type": "learn", "title": "A point under a point",
             "html": "<p>Sometimes a point needs a detail. Put the detail under it, a little to the right. This is a <strong>sub-bullet</strong>.</p><!--term-->"
                     "<p>PowerPoint calls the steps to the right <strong>levels</strong>.</p><!--term-->"
                     "<p>Try it: click just before the <strong>N</strong> of <strong>Need long walks</strong> and press <kbd>Tab</kbd>. Do the same with <strong>Sleep a lot</strong>. Then press <kbd>Shift</kbd> + <kbd>Tab</kbd> to move one back.</p>"
                     "<p>On a phone or tablet, use the two buttons with a small arrow and lines.</p>",
             "terms": [term("Sub-bullet"), term("List level")], "image": img("list-levels"), "deck": deck(slide("Pets", "Dogs", "Need long walks", "Cats", "Sleep a lot"), tools=["list"]),
             "after": "<p>A sub-bullet is smaller than a main point, so people see at once which is which. Two levels are enough for most slides.</p>",
             "powerpoint": LEVEL, "cheat": [{"code": "Tab", "say": "At the start of a point: makes it a sub-bullet"}, {"code": "Shift + Tab", "say": "Moves the point back to the left"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click just before the word Carrots and press Tab. What does the slide show?",
             "deck": deck(slide("Our shopping list", "Vegetables", "Carrots", "Bread")),
             "options": ["Carrots is under Vegetables, further to the right", "Carrots moves to a new slide", "Carrots is now the title", "Carrots and Bread change places"],
             "answer": 0, "explain": "Carrots becomes a sub-bullet of Vegetables. Bread is still a main point."},
            {"type": "fill", "ask": "Complete the sentences about levels.",
             "code": ["[[Tab]] makes a sub-bullet.", "[[Shift + Tab]] moves the", "point back."],
             "extra": ["Enter", "Ctrl + M"],
             "explain": "Tab moves a point in and Shift + Tab moves it out again. The cursor must be at the start of the point."},
            {"type": "code", "title": "Find the mistake: a main point in the wrong place",
             "html": "<p>This slide has two main points: <strong>Things to wear</strong> and <strong>Things to eat</strong>. One of them looks like a detail, because it is a sub-bullet.</p><p>Move it back so that it is a main point again.</p>",
             "deck": deck(slide("A day at the pool", "Things to wear", sub("Swimming cap"), sub("Goggles"), sub("Things to eat"), sub("A banana")), tools=["list"]),
             "hint": "Click just before the T of Things to eat, then press Shift + Tab. You can also use the button Decrease List Level.",
             "checks": [chk("levels", "Things to eat is a main point, and the other levels are the same", "The levels are not right yet. {got}.", slide=1, box="body", is_=[1, 2, 2, 1, 2]),
                        chk("text", "The fourth line is still Things to eat", "The fourth line should be: Things to eat. It is {got}.", slide=1, box="body", line=4, is_="Things to eat")],
             "solution": sol([slide("A day at the pool", "Things to wear", sub("Swimming cap"), sub("Goggles"), "Things to eat", sub("A banana"))])},
            {"type": "code", "title": "Your turn: sort the lunch",
             "html": "<p>Every line on this slide is a main point, so nobody can see what belongs together.</p><ul><li>Make <strong>An apple</strong> a sub-bullet of Fruit.</li><li>Make <strong>A carrot</strong> a sub-bullet of Vegetables.</li>"
                     "<li>Add one more sub-bullet under A carrot: <strong>Some cucumber</strong></li></ul>",
             "deck": deck(slide("What is in my lunch box?", "Fruit", "An apple", "Vegetables", "A carrot"), tools=["list"]),
             "hint": "Click at the start of An apple and press Tab. When A carrot is a sub-bullet, click at its end and press Enter. The new line is a sub-bullet too.",
             "checks": [chk("lines", "There are five lines", "There should be five lines under the title. There are {got}.", slide=1, box="body", is_=5),
                        chk("text", "The last line is Some cucumber", "The fifth line should be: Some cucumber. It is {got}.", slide=1, box="body", line=5, is_="Some cucumber"),
                        chk("levels", "Fruit and Vegetables are main points, and the food is under them", "The levels are not right yet. {got}.", slide=1, box="body", is_=[1, 2, 1, 2, 2])],
             "solution": sol([slide("What is in my lunch box?", "Fruit", sub("An apple"), "Vegetables", sub("A carrot"), sub("Some cucumber"))])},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "font-size-and-bold", "title": "Font, Size and Bold",
        "summary": "Choose a font, make text bigger or smaller, and use bold for the words that matter most.",
        "steps": [
            {"type": "learn", "title": "Choose a font",
             "html": "<p>Letters come in many designs. Each design is a <strong>font</strong>.</p><!--term-->"
                     "<p>First tell PowerPoint which text to change. Drag across the words to <strong>select</strong> them, or press <kbd>Ctrl</kbd> + <kbd>A</kbd> to select everything in the box.</p>"
                     "<p>Try it: select the title, click the first button in the text row and pick <strong>Georgia</strong>. Then try three other fonts.</p>",
             "terms": [term("Font")], "image": img("font-size-and-bold"), "deck": deck(slide("School Music Night", "Songs from ten countries", "Free entry"), tools=["font"]),
             "after": "<p>One font, or two at most, is enough for a whole talk. With more, your slides look untidy.</p>",
             "powerpoint": FONT, "cheat": [{"code": "Ctrl + A", "say": "Selects all the text in the box"}, {"code": "Home > Font", "say": "Changes the design of the letters"}]},
            {"type": "quiz", "ask": "You want to change the font of the title. What do you do first?",
             "options": ["Select the title", "Save the file", "Add a new slide", "Press Enter"],
             "answer": 0, "explain": "PowerPoint changes the text that you select. If nothing is selected, it does not know which words you mean."},
            {"type": "learn", "title": "Bigger or smaller",
             "html": "<p>The <strong>font size</strong> is a number. It is measured in points, or <strong>pt</strong>.</p><!--term--><!--term-->"
                     "<p>On these practice slides a title is <strong>44 pt</strong> and a main point is <strong>28 pt</strong>. A title should always be bigger than the rest, so that people read it first.</p>"
                     "<p>Try it: select <strong>Free entry</strong> and choose <strong>40</strong> from the size list. Then use the two buttons with a big and a small <strong>A</strong>.</p>",
             "terms": [term("Font size"), term("pt")], "deck": deck(slide("School Music Night", "Songs from ten countries", "Free entry"), tools=["font"]),
             "powerpoint": SIZE, "cheat": [{"code": "Home > Font Size", "say": "Chooses how big the letters are"}, {"code": "Ctrl + Shift + >", "say": "Makes the selected text one step bigger"}, {"code": "Ctrl + Shift + <", "say": "Makes the selected text one step smaller"}]},
            {"type": "learn", "title": "Bold for the words that matter",
             "html": "<p><strong>Bold</strong> letters are thicker, so the eye goes to them first.</p><!--term-->"
                     "<p>Try it: select the word <strong>free</strong> and press <kbd>Ctrl</kbd> + <kbd>B</kbd>. Press the keys again to turn it off.</p>",
             "terms": [term("Bold")], "deck": deck(slide("Come to the show", "It is free for pupils", "Doors open at six"), tools=["font", "biu"]),
             "after": "<p>Use bold for one or two words. If everything is bold, nothing stands out. Do not use underline for this: on a screen, underlined words look like a link.</p>",
             "powerpoint": BOLD, "cheat": [{"code": "Ctrl + B", "say": "Turns bold on or off for the selected text"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select only the word Friday and press Ctrl + B. What changes?",
             "deck": deck(slide("Sports day", "We start on Friday", "Bring some water")),
             "options": ["Only the word Friday is bold", "Every word on the slide is bold", "The whole first point is bold", "Friday becomes a sub-bullet"],
             "answer": 0, "explain": "Bold changes the text you select, and nothing else."},
            {"type": "fill", "ask": "Complete the sentences about how text looks.",
             "code": ["Ctrl + [[B]] makes text bold.", "Font size is measured in", "[[pt]]."],
             "extra": ["D", "cm"],
             "explain": "B is for bold. Font size is measured in points, and pt is short for point."},
            {"type": "code", "title": "Find the mistake: a title that hides",
             "html": "<p>On this slide the points are bigger than the title, so people read the title last.</p><ul><li>Make the title <strong>44 pt</strong>.</li><li>Make both points <strong>28 pt</strong>.</li></ul>",
             "deck": deck({"layout": "content", "title": f("Our bike club", "s:20"), "body": [f("We meet on Saturdays", "s:48"), f("We ride to the lake", "s:48")]}, tools=["font"]),
             "hint": "Click in the title, press Ctrl + A and choose 44 from the size list. Then click in the box under it, press Ctrl + A and choose 28.",
             "checks": [fmt(1, "title", "The title is 44 pt", "All of the title should be 44 pt. Some of it is {got}.", size=44),
                        fmt(1, "body", "Both points are 28 pt", "Both points should be 28 pt. Some of the text is {got}.", size=28),
                        chk("text", "The words of the title are still there", "The title should still say: Our bike club. It is {got}.", slide=1, box="title", is_="Our bike club")],
             "solution": sol([slide("Our bike club", "We meet on Saturdays", "We ride to the lake")], "[Format slide 1, title: 44 pt]", "[Format slide 1, text: 28 pt]")},
            {"type": "code", "title": "Your turn: a slide that people notice",
             "html": "<p>Make this slide stand out.</p><ul><li>Give the title the size <strong>54</strong> and make it <strong>bold</strong>.</li><li>In the points, make only the words <strong>free cake</strong> bold.</li></ul>",
             "deck": deck(slide("Our library is ten!", "Come on Tuesday", "Games and free cake"), tools=["font", "biu"]),
             "hint": "To select two words, drag across them, or double-click free, hold Shift and press the right arrow key until cake is selected too.",
             "checks": [fmt(1, "title", "The title is bold and 54 pt", "All of the title should be bold and 54 pt. Some of it is {got}.", bold=True, size=54),
                        fmt(1, "body", "The words free cake are bold", "The words free cake should be bold. They are {got}.", words="free cake", bold=True),
                        fmt(1, "body", "Games and is not bold", "Only free cake should be bold. The words before it are {got}.", words="Games and", bold=False),
                        fmt(1, "body", "Come on Tuesday is not bold", "The first point should not be bold. It is {got}.", line=1, bold=False)],
             "solution": sol([slide("Our library is ten!", "Come on Tuesday", "Games and free cake")], "[Format slide 1, title: Bold, 54 pt]", "[Format slide 1, text \"free cake\": Bold]")},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "text-colour-alignment-and-line-spacing", "title": "Text Colour, Alignment and Line Spacing",
        "summary": "Colour a title, line text up in its box, and give your points some space.",
        "steps": [
            {"type": "learn", "title": "Give the title a colour",
             "html": "<p>Black text on every slide is easy to read, but it can look dull. A dark colour for the title makes a slide more friendly.</p><!--term-->"
                     "<p>Try it: select the title and choose <strong>Dark Blue</strong>. Then try <strong>Yellow</strong>. Can you still read it?</p>",
             "terms": [term("Font colour")], "deck": deck(slide("Our recycling plan", "Paper goes in the blue box", "Urgent: we need more boxes"), tools=["colour"]),
             "after": "<p>Look at the second point. The word <strong>Urgent</strong> says that it is important. If you only made it red, some people would miss it, because not everyone can see the difference between red and other colours.</p>",
             "powerpoint": COLOUR, "cheat": [{"code": "Home > Font Color", "say": "Changes the colour of the letters"}]},
            {"type": "quiz", "ask": "A speaker says: The points in red are the most important. Why is that a problem?",
             "options": ["Some people cannot tell red from other colours", "Red text is hard to print on most printers", "PowerPoint may change red to black in a show", "Red letters look smaller than other letters"],
             "answer": 0, "explain": "Use a word as well, such as Important, or make the text bold. Then everyone can see it."},
            {"type": "learn", "title": "Left, center or right",
             "html": "<p><strong>Alignment</strong> is about where the text sits in its box.</p><!--term-->"
                     "<p>Lists are easiest to read on the left, because every line starts in the same place. A short title can go in the center.</p>"
                     "<p>Try it: click in the title and press <kbd>Ctrl</kbd> + <kbd>E</kbd>. Then press <kbd>Ctrl</kbd> + <kbd>R</kbd> and <kbd>Ctrl</kbd> + <kbd>L</kbd>.</p>",
             "terms": [term("Alignment")], "image": img("text-alignment"), "deck": deck(slide("Meet our team", "Ana runs the shop", "Leo paints the signs"), tools=["align"]),
             "after": "<p>You do not have to select the whole line. Alignment works on the line the cursor is in.</p>",
             "powerpoint": ALIGN, "cheat": [{"code": "Ctrl + L", "say": "Lines text up on the left"}, {"code": "Ctrl + E", "say": "Puts text in the center"}, {"code": "Ctrl + R", "say": "Lines text up on the right"}]},
            {"type": "learn", "title": "Space between the lines",
             "html": "<p>Short points that sit close together can look like one block. More <strong>line spacing</strong> pulls them apart.</p><!--term-->"
                     "<p>Try it: click in the box with the points and press <kbd>Ctrl</kbd> + <kbd>A</kbd>. Then choose <strong>1.5</strong> from the line spacing list.</p>",
             "terms": [term("Line spacing")], "image": img("line-spacing-slides"), "deck": deck(slide("Wash your hands", "Use warm water", "Use soap", "Count to twenty", "Dry them well"), tools=["line"]),
             "after": "<p>More space also fills an empty slide in a good way. You do not need extra words, or empty lines made with <kbd>Enter</kbd>.</p>",
             "powerpoint": SPACING, "cheat": [{"code": "Home > Line Spacing", "say": "Moves lines closer together or further apart"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the title. You press Ctrl + E. What happens?",
             "deck": deck(slide("Goodbye!", "Thank you for coming")),
             "options": ["The title moves to the center of its box", "All the text on the slide moves to the center", "The title is deleted", "The show ends"],
             "answer": 0, "explain": "Only the line with the cursor moves. The point under it stays on the left."},
            {"type": "fill", "ask": "Complete the sentences about alignment.",
             "code": ["Ctrl + [[L]] is for left.", "Ctrl + [[E]] is for center."],
             "extra": ["C", "M"],
             "explain": "Ctrl + C is Copy and Ctrl + M is New Slide, so the key for center is E."},
            {"type": "code", "title": "Find the mistake: a list that wobbles",
             "html": "<p>Someone put this list in the center. Every line starts in a different place, so it is hard to follow.</p><p>Line up <strong>all four</strong> points on the left. Leave the title in the center.</p>",
             "deck": deck({"layout": "content", "title": f("How to plant a tree", line="al:center"), "body": [f(x, line="al:center") for x in ("Dig a deep hole", "Put the tree in", "Fill the hole with soil", "Water it every week")]}, tools=["align"]),
             "hint": "Click in the box with the points and press Ctrl + A to select them all. Then press Ctrl + L.",
             "checks": [fmt(1, "body", "All four points are on the left", "Every point should be on the left. At least one is {got}.", align="left"),
                        fmt(1, "title", "The title is still in the center", "The title should stay in the center. It is {got}.", align="center"),
                        chk("lines", "There are still four points", "There should be four points. There are {got}.", slide=1, box="body", is_=4)],
             "solution": sol([slide("How to plant a tree", "Dig a deep hole", "Put the tree in", "Fill the hole with soil", "Water it every week")], "[Format slide 1, text: Align Left]")},
            {"type": "code", "title": "Your turn: a tidy slide",
             "html": "<p>Make this slide look good.</p><ol><li>Title: <strong>Dark Blue</strong>, in the <strong>center</strong></li><li>Points: line spacing <strong>1.5</strong>, on the left</li></ol>",
             "deck": deck(slide("Three ways to save water", "Take short showers", "Turn off the tap", "Fix a tap that drips"), tools=["colour", "align", "line"]),
             "hint": "Select the whole title before you choose the colour. For the points, press Ctrl + A in their box before you choose 1.5.",
             "checks": [fmt(1, "title", "The title is Dark Blue", "All of the title should be Dark Blue. Some of it is {got}.", colour="Dark Blue"),
                        fmt(1, "title", "The title is in the center", "The title should be in the center. It is {got}.", align="center"),
                        fmt(1, "body", "The points have line spacing 1.5", "Every point should have line spacing 1.5. At least one has {got}.", spacing={"is": 1.5}),
                        fmt(1, "body", "The points are on the left", "The points should be on the left. At least one is {got}.", align="left")],
             "solution": sol([slide("Three ways to save water", "Take short showers", "Turn off the tap", "Fix a tap that drips")], "[Format slide 1, title: Dark Blue, Center]", "[Format slide 1, text: 1.5 lines]")},
        ]})

    # ---------- Lesson 4 ----------
    WALL = "If you are going to join our art club then please remember that you will need to bring your own paints and also some brushes, and it is a good idea to wear an old shirt because paint can be very messy."
    SUNS = "To grow a sunflower you first need to push the seeds into some soil, and after that you have to give them water every day, and you should also put the pot in a place that gets a lot of light."
    out.append({
        "id": "fewer-words", "title": "Fewer Words",
        "summary": "Turn a long paragraph into a few short points, and say the rest yourself.",
        "steps": [
            {"type": "learn", "title": "A wall of text",
             "html": "<p>Look at slide 1. What did you do? You started to read. Your audience does the same, and while they read, they do not listen to you.</p><!--term-->"
                     "<p>Now look at slide 2. It takes two seconds to read, and then all eyes are on you.</p><p>Try it: run the slide show and see how each slide feels.</p>",
             "terms": [term("Wall of text")], "image": img("wall-of-text"), "deck": deck(slide("Art club", f(WALL, line="li:none")), slide("Art club", "Bring paints", "Bring brushes", "Wear an old shirt"), tools=["show"]),
             "after": "<p>The slides are there to help people follow you. They are not a script for you to read out.</p>",
             "cheat": [{"code": "Wall of text", "say": "Too many words on one slide"}]},
            {"type": "quiz", "ask": "A slide has eighty words on it. What does the audience do?",
             "options": ["They read, and stop listening to you", "They listen better", "They remember every word", "They look at you, not at the slide"],
             "answer": 0, "explain": "People cannot read one thing and listen to another thing well at the same time."},
            {"type": "learn", "title": "Three steps to short points",
             "html": "<ol><li>Find the <strong>key words</strong>.</li><li>Write <strong>one short point</strong> for each idea.</li><li>Say everything else <strong>out loud</strong>.</li></ol><!--term-->"
                     "<p>You can often leave out words such as <strong>you need to</strong>, <strong>please remember that</strong> and <strong>it is a good idea to</strong>.</p>"
                     "<p>Try it: change the long sentence on this slide into two short points.</p>",
             "terms": [term("Key word")], "image": img("from-a-paragraph-to-points"), "deck": deck(slide("Our class fish", "You need to feed the fish every morning, and you must clean the tank once a week."), tools=["list"]),
             "after": "<p>If a box is too full, our practice slides say <strong>Too much text</strong>. PowerPoint may make the letters smaller so that they fit. That does not fix the problem: now people have to read a lot of <strong>tiny</strong> words. Cut words, or use two slides.</p>",
             "powerpoint": SAYIT, "cheat": [{"code": "Key words", "say": "Keep these and cut the rest"}, {"code": "Notes pane", "say": "A place for the things you want to say"}], "remember": REM[4]},
            {"type": "quiz", "title": "Choose the best point", "ask": "Which short point can take the place of this sentence?",
             "deck": deck(slide("At the museum", f("Please make sure that you do not touch any of the paintings while you are walking around the museum.", line="li:none"))),
             "options": ["Do not touch the paintings", "Paintings", "Please make sure that you do not", "The museum has many paintings to look at"],
             "answer": 0, "explain": "It keeps the key words and the meaning. One word alone is too short, because nobody knows what to do."},
            {"type": "fill", "ask": "Complete the sentences about using fewer words.",
             "code": ["Keep the [[key words]].", "Say the rest [[out loud]]."],
             "extra": ["long sentences", "in tiny letters"],
             "explain": "The slide has the main points. You explain them."},
            {"type": "code", "title": "Find the mistake: one point is too long",
             "html": "<p>Two of these points are short. One is much too long.</p><p>Change the long one to <strong>six words or fewer</strong>. Keep the meaning, and keep the word <strong>arm</strong>.</p>",
             "deck": deck(slide("Safe cycling", "Wear a helmet", "When you want to turn left or right you should hold out your arm first so that the drivers behind you know", "Use lights at night"), tools=["list"]),
             "hint": "What should the rider do before a turn? Write only that, such as: Hold out your arm to turn.",
             "checks": [chk("lines", "There are still three points", "There should be three points. There are {got}.", slide=1, box="body", is_=3),
                        chk("few_words", "The second point has six words or fewer", "The second point should have six words or fewer. It has {got}.", slide=1, box="body", line=2, max=6),
                        chk("text", "The second point has the word arm", "The second point should have the word arm in it. It is {got}.", slide=1, box="body", line=2, has="arm")],
             "solution": sol([slide("Safe cycling", "Wear a helmet", "Hold out your arm to turn", "Use lights at night")])},
            {"type": "code", "title": "Your turn: grow a sunflower",
             "html": "<p>Turn this wall of text into <strong>three short points</strong>.</p><ul><li>Use <strong>18 words or fewer</strong> in all.</li><li>Keep these three key words: <strong>soil</strong>, <strong>water</strong> and <strong>light</strong>.</li></ul>",
             "deck": deck(slide("Grow a sunflower", SUNS, lock=["title"]), tools=["list"]),
             "hint": "Click in the box, press Ctrl + A and type the first point. Press Enter for the next one. Say what to do with the seeds, the water and the pot.",
             "checks": [chk("lines", "There are three points", "There should be three points. There are {got}.", slide=1, box="body", is_=3),
                        chk("few_words", "The points have 18 words or fewer in all", "Use 18 words or fewer. Now there are {got}.", slide=1, box="body", max=18)]
                       + [chk("text", f"The word {w} is there", f"One of the points should have the word {w}. The box says {{got}}.", slide=1, box="body", has=w) for w in ("soil", "water", "light")],
             "solution": sol([slide("Grow a sunflower", "Push the seeds into the soil", "Water them every day", "Put the pot in the light")])},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "text-people-can-read", "title": "Text People Can Read from the Back",
        "summary": "Make text big and clear enough for the last row: size, contrast and a plain font.",
        "steps": [
            {"type": "learn", "title": "Think of the last row",
             "html": "<p>You sit close to your screen. Your audience does not. Text that looks fine to you can be too small for the people at the back.</p>"
                     "<ul><li>Do not go below <strong>18 pt</strong>. Microsoft gives this advice too.</li><li>For main points, <strong>24 pt or bigger</strong> is better.</li></ul>"
                     "<p>Try it: the last point on this slide is 12 pt. Move back from your screen. Can you read it? Make it <strong>28 pt</strong>.</p>",
             "image": img("read-from-the-back"), "deck": deck({"layout": "content", "title": "The school trip", "body": ["We leave at eight", "Lunch is at the farm", f("Bring a coat, because it can rain", "s:12")]}, tools=["font"]),
             "after": "<p>If big text does not fit, do not make it smaller. Use fewer words or make a second slide.</p>",
             "powerpoint": TESTIT, "cheat": [{"code": "18 pt", "say": "The smallest size for text on a slide"}, {"code": "24 pt or bigger", "say": "A good size for main points"}]},
            {"type": "quiz", "ask": "What is the smallest font size you should use on a slide?",
             "options": ["18 pt", "8 pt", "12 pt", "44 pt"],
             "answer": 0, "explain": "Text smaller than 18 pt is hard to read from the back. 44 pt is a good size for a title."},
            {"type": "learn", "title": "Strong contrast",
             "html": "<p>Big text can still be hard to read. Pale grey letters on a white slide almost disappear, and a projector in a bright room makes it worse. The problem is weak <strong>contrast</strong>.</p><!--term-->"
                     "<p>Try it: look at the four lines here. Give the two weak ones a dark colour.</p>",
             "terms": [term("Contrast")], "image": img("strong-and-weak-contrast"),
             "deck": deck({"layout": "content", "title": "Which can you read?", "body": [f("Dark Blue on white", "c:darkblue"), f("Yellow on white", "c:yellow"), f("Dark Red on white", "c:darkred"), f("Light Grey on white", "c:lightgrey")]}, tools=["colour"]),
             "after": "<p>Light text on a dark background works well too. You will make dark backgrounds in Section 4.</p>",
             "cheat": [{"code": "Contrast", "say": "Dark text on light, or light text on dark"}], "remember": REM[5]},
            {"type": "learn", "title": "Plain letters",
             "html": "<p>Some fonts have small lines at the ends of the letters. Others do not. On a slide, the plain ones are easier to read.</p><!--term-->"
                     "<p>Try it: select the title and change it from <strong>Times New Roman</strong> to <strong>Arial</strong>. Look at the ends of the letters.</p>",
             "terms": [term("Sans serif font")], "image": img("sans-serif-fonts"), "deck": deck({"layout": "content", "title": f("Tall trees in the forest", "f:times"), "body": ["Oak", "Pine"]}, tools=["font"]),
             "after": "<p>Aptos, Arial, Calibri and Verdana are sans serif fonts. Fonts that look like handwriting are fun for one word on a poster, but not for a list.</p>",
             "powerpoint": FONT, "cheat": [{"code": "Sans serif", "say": "Plain letters, such as Arial, Aptos and Verdana"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "This slide is shown in a room with a lot of sun. What will happen?",
             "deck": deck({"layout": "content", "title": f("Summer fair", "c:lightgrey"), "body": [f("Saturday at noon", "c:yellow")]}),
             "options": ["People will find it hard to read", "It will be easy to read, because the letters are big", "The colours will get darker", "Only the title will be hard to read"],
             "answer": 0, "explain": "The letters are big, but the contrast is weak. Both the grey and the yellow are too pale for a white slide."},
            {"type": "fill", "ask": "Complete the sentences about clear text.",
             "code": ["Nothing under [[18]] pt.", "On a white slide, use", "[[dark]] text."],
             "extra": ["8", "pale"],
             "explain": "Big letters and strong contrast help everyone, at the front and at the back."},
            {"type": "code", "title": "Find the mistake: small and pale",
             "html": "<p>Nobody at the back can read these points. They have two problems: the size and the colour.</p><ul><li>Make both points <strong>24 pt or bigger</strong>.</li><li>Give them a <strong>dark</strong> colour, or choose <strong>Automatic</strong>.</li></ul>",
             "deck": deck({"layout": "content", "title": "Fire drill", "body": [f("Leave your bag", "s:12 c:lightgrey"), f("Walk to the field", "s:12 c:lightgrey")], "lock": ["title"]}, tools=["font", "colour"]),
             "hint": "Click in the box with the points and press Ctrl + A. Choose a size, then choose a colour. Dark Blue, Dark Red and Purple are dark enough.",
             "checks": [fmt(1, "body", "Both points are 24 pt or bigger", "Both points should be 24 pt or bigger. Some of the text is {got}.", size={"min": 24}),
                        chk("contrast", "The text has strong contrast", "The contrast is still too weak: {got}.", slide=1, min=4.5),
                        chk("lines", "There are still two points", "There should be two points. There are {got}.", slide=1, box="body", is_=2)],
             "solution": sol([slide("Fire drill", "Leave your bag", "Walk to the field")], "[Format slide 1, text: 28 pt, Dark Blue]")},
            {"type": "code", "title": "Your turn: ready for the last row",
             "html": "<p>Check both slides and fix what people cannot read.</p><ol><li>No text on any slide is smaller than <strong>18 pt</strong>.</li><li>All the text has strong contrast.</li><li>The title of slide 2 is in a sans serif font, such as <strong>Arial</strong>.</li></ol>",
             "deck": deck({"layout": "title", "title": f("Bird Watching", "c:orange"), "subtitle": f("By Yuki", "s:14")}, {"layout": "content", "title": f("What you need", "f:times"), "body": ["Good shoes", f("A small notebook", "s:16"), f("A lot of time", "c:lightgreen")]}, tools=["font", "colour"]),
             "hint": "Slide 1 has two problems and slide 2 has three. Click in a line and look at the size and colour buttons. They show what that line has.",
             "checks": [chk("min_size", "All the text is 18 pt or bigger", "Some text is still too small: {got}.", min=18),
                        chk("contrast", "All the text has strong contrast", "Some text is still too pale: {got}.", min=4.5),
                        fmt(2, "title", "The title of slide 2 is in a sans serif font", "The title of slide 2 should be in Aptos, Arial, Calibri or Verdana. It is in {got}.", font=["Aptos", "Arial", "Calibri", "Verdana"])],
             "solution": sol([first("Bird Watching", "By Yuki"), slide("What you need", "Good shoes", "A small notebook", "A lot of time")], "[Format slide 1, title: Dark Blue]", "[Format slide 1, subtitle: 24 pt]", "[Format slide 2, title: Arial]", "[Format slide 2, text line 2: 28 pt]", "[Format slide 2, text line 3: Dark Red]")},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "check-your-spelling", "title": "Spelling: What the Checker Misses",
        "summary": "Fix the words with red lines, tell PowerPoint that a name is right, and find the mistakes it does not see.",
        "steps": [
            {"type": "learn", "title": "Red lines",
             "html": "<p>A spelling mistake on a big screen is easy to see, for everyone. PowerPoint helps you: it puts a <strong>spelling mark</strong> under words it does not know.</p><!--term-->"
                     "<p>Try it: press <kbd>F7</kbd> or click <strong>Spelling</strong>. Choose the right spelling for each word. You can also right-click a word with a red line.</p>",
             "terms": [term("Spelling mark")], "image": img("spelling-marks-on-a-slide"),
             "deck": deck(slide("Film night", "Friday at six", "Bring a freind"), slide("What to bring", "A warm blankit", "Something to drink"), tools=["list"], spell={"freind": ["friend", "fiend"], "blankit": ["blanket"]}),
             "after": "<p>Our practice slides know only a few words, so they do not find every mistake. In PowerPoint, the checker looks at every word.</p>",
             "powerpoint": SPELL, "cheat": [{"code": "F7", "say": "Checks the spelling on all your slides"}, {"code": "Right-click a red line", "say": "Shows the right spelling"}]},
            {"type": "quiz", "ask": "Your friend is called Zofia. Her name is right, but it has a red line. What do you do?",
             "options": ["Click Ignore All", "Change her name", "Delete the slide", "Make the name smaller"],
             "answer": 0, "explain": "The checker does not know every name. Ignore All takes the red line away and leaves the name as it is."},
            {"type": "learn", "title": "Mistakes with no red line",
             "html": "<p>The checker looks at each word: is it a real word? <strong>Form</strong> is a real word. So <strong>a letter form Ana</strong> may have no red line, but it is wrong.</p>"
                     "<p>Only you can find these mistakes. <strong>Proofread</strong> every slide.</p><!--term-->"
                     "<ul><li>Read it out loud.</li><li>Read the last point first, then go up.</li><li>Ask a friend to read it too.</li></ul>"
                     "<p>Try it: press <kbd>F7</kbd> or click <strong>Spelling</strong> on this slide. Then find and fix the three mistakes yourself.</p>",
             "terms": [term("Proofread")], "image": img("what-the-checker-misses"), "deck": deck(slide("Letters from abroad", "We got a letter form Ana", "She lives hear", "It is to cold there"), tools=["list"], spell={}),
             "after": "<p>The right words are <strong>from</strong>, <strong>here</strong> and <strong>too</strong>.</p>",
             "cheat": [{"code": "Proofread", "say": "Read slowly, out loud, before you present"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You press F7. Does the checker put a red line under the wrong word?",
             "deck": deck(slide("The school bus", "It leaves form the gate")),
             "options": ["No, because form is a real word", "Yes, under form", "Yes, under gate", "No, because slides have no spelling checker"],
             "answer": 0, "explain": "It should say from. The checker sees a real word, so you have to find this mistake yourself."},
            {"type": "fill", "ask": "Complete the sentences about checking your slides.",
             "code": ["Press [[F7]] to check spelling.", "Then [[read]] every slide", "yourself."],
             "extra": ["F5", "print"],
             "explain": "F5 starts the slide show. F7 checks the spelling, and then your own eyes do the rest."},
            {"type": "code", "title": "Find the mistakes: no red lines here",
             "html": "<p>The spelling check found nothing on this slide. But <strong>two</strong> words are wrong. They sound like the right words.</p><p>Find them and fix them.</p>",
             "deck": deck(slide("The winter fair", "Their are games for everyone", "You can by hot soup", "Bring your family", lock=["title"]), tools=["list"], spell={}),
             "hint": "Read each point out loud. Which word means a place, or that something exists? Which word means to pay for something?",
             "checks": [chk("text", "The first point is right", "The first point still has a mistake. It is {got}.", slide=1, box="body", line=1, is_=["There are games for everyone", "There're games for everyone"]),
                        chk("text", "The second point is right", "The second point still has a mistake. It is {got}.", slide=1, box="body", line=2, is_="You can buy hot soup"),
                        chk("text", "The third point is the same", "The third point was right. It should say: Bring your family. It is {got}.", slide=1, box="body", line=3, is_="Bring your family")],
             "solution": sol([slide("The winter fair", "There are games for everyone", "You can buy hot soup", "Bring your family")])},
            {"type": "code", "title": "Your turn: check a whole talk",
             "html": "<p>Get these two slides ready.</p><ol><li>Press <kbd>F7</kbd> or click <strong>Spelling</strong>. Fix the two words that are spelled wrong.</li><li><strong>Zofia</strong> is a name and it is right. Choose <strong>Ignore All</strong> for it.</li>"
                     "<li>Now read the slides. One more word is wrong, and it has no red line. Fix it.</li></ol>",
             "deck": deck(first("My Best Freind", "By Zofia"), slide("Why I like her", "She is allways kind", "She makes me laugh", "We walk home form school"), tools=["list"], spell={"freind": ["friend", "fiend"], "zofia": ["sofa"], "allways": ["always", "hallways"]}),
             "hint": "Look at the last point on slide 2. Where do they walk from?",
             "checks": [chk("spelling", "There are no red lines left", "There is still a red line. It is under {got}.", words=["freind", "zofia", "allways"]),
                        txt(1, "title", "My Best Friend"), txt(1, "subtitle", "By Zofia", "The name is still Zofia"),
                        chk("text", "She is always kind", "The first point on slide 2 should be: She is always kind. It is {got}.", slide=2, box="body", line=1, is_="She is always kind"),
                        chk("text", "The last point has no mistake", "The last point still has a mistake. It is {got}.", slide=2, box="body", line=3, is_="We walk home from school")],
             "solution": sol([first("My Best Friend", "By Zofia"), slide("Why I like her", "She is always kind", "She makes me laugh", "We walk home from school")], "[Ignore Zofia]")},
        ]})

    # ---------- Lesson 7 ----------
    PACK = "Please remember that every camper has to bring a warm sleeping bag, and also a torch that works, and it is very important that you do not forget a bottle of water."
    out.append({
        "id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
        "summary": "Check what you know, then fix a talk with a wall of text, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>use bullets and sub-bullets</li><li>change the font, size and colour of text</li><li>line text up and give it space</li>"
                     "<li>turn a paragraph into short points</li><li>make text that people can read from the back</li><li>check your spelling, and find what the checker misses</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which keys turn a sub-bullet back into a main point?",
             "options": ["Shift + Tab", "Ctrl + E", "Enter", "Ctrl + B"],
             "answer": 0, "explain": "Shift + Tab moves the point back to the left. The cursor must be at the start of the point."},
            {"type": "quiz", "ask": "A title should be bigger than the points under it.", "options": ["True", "False"], "answer": 0,
             "explain": "True. People read the biggest text first, and the title tells them what the slide is about."},
            {"type": "quiz", "ask": "Your points do not fit in the box. What is the best thing to do?",
             "options": ["Cut words, or use a second slide", "Shrink the text until it fits", "Stretch the box off the slide", "Put the lines much closer together"],
             "answer": 0, "explain": "Small text only moves the problem to your audience. Fewer words help everyone."},
            {"type": "quiz", "ask": "Which text is the easiest to read on a white slide?",
             "options": ["Dark blue, 28 pt", "Yellow, 40 pt", "Black, 10 pt", "Light grey, 18 pt"],
             "answer": 0, "explain": "It is big enough and dark enough. Each of the other three is too small or too pale."},
            {"type": "quiz", "ask": "If there are no red lines, there are no spelling mistakes.", "options": ["True", "False"], "answer": 1,
             "explain": "False. A real word in the wrong place, such as form for from, may have no red line."},
            {"type": "quiz", "ask": "Where should a list of points line up?",
             "options": ["On the left", "In the center", "On the right", "It does not matter"],
             "answer": 0, "explain": "On the left, every line starts in the same place, so the eye finds the next point quickly."},
            {"type": "quiz", "ask": "Which of these is a good point for a slide?",
             "options": ["Turn off the lights", "Lights", "You should really try to remember to turn off the lights", "It is a fact that lights use energy when they are on"],
             "answer": 0, "explain": "It is short and it says what to do. You can explain the rest when you speak."},
            {"type": "fill", "ask": "Complete the sentences about text on slides.",
             "code": ["Put [[short]] points on the", "slide. Say the rest.", "[[F7]] checks the spelling."],
             "extra": ["long", "F5"],
             "explain": "Short points let people listen to you. F5 is the key for the slide show."},
            {"type": "code", "project": True, "title": "Project: Fix the wall of text",
             "html": "<p>This talk tells a class how to get ready for camp. The ideas are good, but the text is not. Your jobs:</p>"
                     "<ol><li><strong>Slide 2:</strong> turn the wall of text into <strong>three short points</strong>, with 15 words or fewer in all. Keep the words <strong>sleeping bag</strong>, <strong>torch</strong> and <strong>water</strong>.</li>"
                     "<li><strong>Slide 3:</strong> make <strong>Walk to the lake</strong> and <strong>Sing by the fire</strong> sub-bullets.</li>"
                     "<li><strong>Slide 4:</strong> make the points <strong>24 pt or bigger</strong> and give them a <strong>dark</strong> colour.</li>"
                     "<li>Check the spelling of the whole talk. One word has a red line, and one more wrong word has <strong>no</strong> red line. Fix both.</li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(first("Getting Ready for Camp", "By Class 8", lock=True), slide("What to bring", PACK, lock=["title"]), slide("What we will do", "In the morning", "Walk to the lake", "In the evening", "Sing by the fire", lock=["title"]),
                          {"layout": "content", "title": "Remember", "body": [f("Bring the form form your parents", "s:14 c:lightgrey"), f("Come tomorow at eight", "s:14 c:lightgrey")], "lock": ["title"]},
                          tools=["text", "show"], spell={"tomorow": ["tomorrow"]}),
             "hint": "Do one slide at a time. On slide 2, press Ctrl + A and type the first new point. On slide 4, read each point out loud: which word is there twice?",
             "checks": [chk("lines", "Slide 2 has three points", "Slide 2 should have three points. It has {got}.", slide=2, box="body", is_=3),
                        chk("few_words", "Slide 2 has 15 words or fewer under the title", "Use 15 words or fewer on slide 2. Now there are {got}.", slide=2, box="body", max=15)]
                       + [chk("text", f"Slide 2 still says {w}", f"One of the points on slide 2 should have: {w}. The box says {{got}}.", slide=2, box="body", has=w) for w in ("sleeping bag", "torch", "water")]
                       + [chk("levels", "Slide 3 has two main points, each with a sub-bullet", "The levels on slide 3 are not right yet. {got}.", slide=3, box="body", is_=[1, 2, 1, 2]),
                          fmt(4, "body", "The points on slide 4 are 24 pt or bigger", "The points on slide 4 should be 24 pt or bigger. Some of the text is {got}.", size={"min": 24}),
                          chk("contrast", "All the text has strong contrast", "Some text is still too pale: {got}.", min=4.5),
                          chk("text", "The first point on slide 4 is right", "The first point on slide 4 still has a mistake. It is {got}.", slide=4, box="body", line=1, is_="Bring the form from your parents"),
                          chk("text", "The second point on slide 4 is right", "The second point on slide 4 should be: Come tomorrow at eight. It is {got}.", slide=4, box="body", line=2, is_="Come tomorrow at eight"), SHOW],
             "solution": sol([first("Getting Ready for Camp", "By Class 8"), slide("What to bring", "A warm sleeping bag", "A torch that works", "A bottle of water"), slide("What we will do", "In the morning", sub("Walk to the lake"), "In the evening", sub("Sing by the fire")),
                              slide("Remember", "Bring the form from your parents", "Come tomorrow at eight")], "[Format slide 4, text: 28 pt, Dark Blue]", "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a talk about baking bread. It has the same kinds of problems.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li><strong>Slide 2:</strong> turn the wall of text into three short points.</li><li><strong>Slide 3:</strong> make the two details sub-bullets with <kbd>Tab</kbd>.</li>"
                     "<li><strong>Slide 4:</strong> the points are in the center. Line them up on the left and choose line spacing <strong>1.5</strong>.</li>"
                     "<li><strong>Slide 5:</strong> make the points 28 pt and give them a dark colour.</li><li>Press <kbd>F7</kbd> to check the spelling. Then read every slide: one wrong word has no red line.</li>"
                     "<li>Press <kbd>F5</kbd> and go through the whole show. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your short points can be different, if they are short and clear.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 1, 3, 0, 2, 3, 1, 0, 2, 1, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-3.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-3.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
