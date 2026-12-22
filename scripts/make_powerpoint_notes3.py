"""Builds content/powerpoint-course/notes-3.json (PowerPoint Basic, Section 3 notes). Run: python3 scripts/make_powerpoint_notes3.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section3 import ALIGN, BOLD, COLOUR, LEVEL, REM, SAYIT, SIZE, SPACING, SPELL, T, TESTIT, f, sub


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def looks(title, *body, **kw):   # a Title and Content slide whose title can have formats too
    return {"layout": "content", "title": title, "body": list(body), **kw}


C = []
C.append({
    "id": "bullets-and-sub-bullets", "lesson": "bullets-and-sub-bullets", "title": "Bullets and sub-bullets",
    "intro": "<p>A bullet point is one short idea. A sub-bullet is a detail that belongs to the point above it.</p><p>PowerPoint makes sub-bullets smaller and moves them to the right, so people can see what belongs together.</p>",
    "terms": terms("Bullet point", "Sub-bullet", "List level"),
    "steps": ["Type a main point and press <kbd>Enter</kbd>.", "Press <kbd>Tab</kbd>. The new line moves to the right.", "Type the detail.", "Press <kbd>Enter</kbd>, then <kbd>Shift</kbd> + <kbd>Tab</kbd>, to write the next main point."],
    "powerpoint": LEVEL, "images": [img("list-levels")],
    "example": {"title": "Which points belong together?", "intro": "<p>Look at this list. Then add one more sub-bullet under <strong>Evening</strong>.</p>",
                "deck": deck(slide("Our market", "Morning", sub("Fruit and bread"), "Evening", sub("Live music")), tools=["list"]),
                "explain": ["Morning and Evening are main points, at level 1.", "Fruit and bread is a detail about the morning, so it is at level 2.", "When you press Enter after a sub-bullet, the next line is a sub-bullet too."]},
    "mistakes": [{"wrong": "Moving a line with the space bar", "why": "The line moves a little, but it keeps the big dot and the big letters, and it is never quite straight.", "right": "Press Tab at the start of the point"},
                 {"wrong": "A sub-bullet under every point", "why": "The slide fills up, and people stop reading.", "right": "Use one only when a point needs a detail"}],
    "practice": [
        task("Easy", "One detail", "<p>Make <strong>At half past ten</strong> a sub-bullet of Break.</p>", deck(slide("Today", "Break", "At half past ten", "Lunch"), tools=["list"]), [slide("Today", "Break", sub("At half past ten"), "Lunch")],
             "<p>Click just before the A of At and press Tab.</p>"),
        task("Medium", "Two teams", "<p>Add two sub-bullets: <strong>Kai and Rosa</strong> under Red team, and <strong>Ben and Lily</strong> under Blue team.</p>", deck(slide("Quiz teams", "Red team", "Blue team"), tools=["list"]),
             [slide("Quiz teams", "Red team", sub("Kai and Rosa"), "Blue team", sub("Ben and Lily"))], "<p>Click at the end of Red team and press Enter, then Tab. Type the names. Do the same after Blue team.</p>")],
    "remember": REM[1]})
C.append({
    "id": "font-size-and-bold", "lesson": "font-size-and-bold", "title": "Font, size and bold",
    "intro": "<p>Three things change how letters look:</p><ul><li><strong>Font:</strong> the design of the letters.</li><li><strong>Size:</strong> how big they are, in points (pt).</li><li><strong>Bold:</strong> thick, dark letters for a word that matters.</li></ul>",
    "terms": terms("Font", "Font size", "pt", "Bold"),
    "steps": ["Select the text. Press <kbd>Ctrl</kbd> + <kbd>A</kbd> to select all the text in the box.", "On the <strong>Home</strong> tab, choose the font.", "Choose the size.", "Press <kbd>Ctrl</kbd> + <kbd>B</kbd> to make one or two important words bold."],
    "powerpoint": SIZE, "images": [img("font-size-and-bold")],
    "example": {"title": "Big title, normal points", "intro": "<p>Click in the title, then in a point. Look at the size button each time.</p>",
                "deck": deck(looks("Chess club", f("Mondays after school", ""), {"t": "Beginners are welcome", "m": [[9, "b"], [12, ""]]}), tools=["font", "biu"]),
                "explain": ["The title is 44 pt and the points are 28 pt.", "Only the word Beginners is bold, so people see it first.", "There is one font on the whole slide."]},
    "mistakes": [{"wrong": "Every word in bold", "why": "Nothing stands out when everything looks the same.", "right": "Bold for one or two words"}, {"wrong": "A different font on each slide", "why": "It looks as if the slides come from different talks.", "right": "One or two fonts for the whole talk"}],
    "practice": [
        task("Easy", "One bold word", "<p>Make the word <strong>tonight</strong> bold.</p>", deck(slide("Star watching", "Meet us tonight", "Bring a blanket"), tools=["biu"]), [slide("Star watching", {"t": "Meet us tonight", "m": [[8, ""], [7, "b"]]}, "Bring a blanket")],
             "<p>Double-click the word to select it, then press Ctrl + B.</p>"),
        task("Medium", "Fix the sizes", "<p>Make the title <strong>44 pt</strong> and both points <strong>28 pt</strong>.</p>", deck(looks(f("My robot", "s:24"), f("It has two arms", "s:40"), f("It can pick up a cup", "s:20")), tools=["font"]),
             [looks(f("My robot", "s:44"), f("It has two arms", "s:28"), f("It can pick up a cup", "s:28"))], "<p>Press Ctrl + A in each box before you choose the size. Then every letter gets the same size.</p>")],
    "remember": REM[2]})
C.append({
    "id": "text-colour-alignment-and-line-spacing", "lesson": "text-colour-alignment-and-line-spacing", "title": "Text colour, alignment and line spacing",
    "intro": "<p>Small changes make a slide look tidy. Give the title a dark colour, line up your points on the left, and put a little space between them.</p>",
    "terms": terms("Font colour", "Alignment", "Line spacing"),
    "steps": ["Select the title and choose a dark colour from <strong>Font Color</strong>.", "Press <kbd>Ctrl</kbd> + <kbd>E</kbd> if you want the title in the center.", "Click in the box with the points and press <kbd>Ctrl</kbd> + <kbd>A</kbd>.", "Choose <strong>1.5</strong> from <strong>Line Spacing</strong>."],
    "powerpoint": {**ALIGN, "note": ALIGN["note"] + " Font Color and Line Spacing are on the Home tab too. " + SPACING["note"]}, "images": [img("text-alignment"), img("line-spacing-slides")],
    "example": {"title": "The same slide, before and after", "intro": "<p>Slide 1 is plain. Slide 2 has a dark blue title in the center and more space between the points. Try to make slide 1 look the same.</p>",
                "deck": deck(slide("Rules for the lab", "Tie back long hair", "Wear your glasses", "Do not run"), looks(f("Rules for the lab", "c:darkblue", "al:center"), *[f(x, line="ls:1.5") for x in ("Tie back long hair", "Wear your glasses", "Do not run")]), tools=["colour", "align", "line"]),
                "explain": ["The dark blue title is still easy to read.", "The points stay on the left, so every line starts in the same place.", "Line spacing 1.5 keeps the points apart."]},
    "mistakes": [{"wrong": "A list in the center", "why": "Each line starts in a different place, so it is hard to find the next point.", "right": "Lists on the left"}, {"wrong": "Red text, and nothing else, to show what is important", "why": "Some people cannot tell red from other colours.", "right": "A word such as Important, or bold letters"}],
    "practice": [
        task("Easy", "Back to the left", "<p>Line up the three points on the left.</p>", deck(looks("Pack your bag", *[f(x, line="al:center") for x in ("Books", "Pens", "Lunch")]), tools=["align"]), [slide("Pack your bag", "Books", "Pens", "Lunch")],
             "<p>Press Ctrl + A in the box, then Ctrl + L.</p>"),
        task("Medium", "A calm slide", "<p>Give the title the colour <strong>Purple</strong> and the points a line spacing of <strong>2.0</strong>.</p>", deck(slide("Time to breathe", "Sit down", "Close your eyes", "Count to ten"), tools=["colour", "line"]),
             [looks(f("Time to breathe", "c:purple"), *[f(x, line="ls:2") for x in ("Sit down", "Close your eyes", "Count to ten")])], "<p>There are only three short points, so there is room for a lot of space between them.</p>")],
    "remember": REM[3]})
C.append({
    "id": "fewer-words", "lesson": "fewer-words", "title": "Fewer words",
    "intro": "<p>People read faster than you speak. If all your words are on the slide, they finish before you do, and they stop listening.</p><p>Put only the main points on the slide. Say the rest.</p>",
    "terms": terms("Wall of text", "Key word"),
    "steps": ["Read the long text and find the key words.", "Write one short point for each idea.", "Take out words such as <strong>please remember that</strong>.", "Put what you want to say in the notes pane.", "Still too many points? Make a second slide."],
    "powerpoint": SAYIT, "images": [img("wall-of-text"), img("from-a-paragraph-to-points")],
    "example": {"title": "One idea, two ways", "intro": "<p>Both slides say the same thing. Which one can you read in two seconds?</p>",
                "deck": deck(slide("Our garden", f("Every day at lunch somebody from our class goes outside to give the plants some water, and on Fridays we all pull out the weeds together.", line="li:none")), slide("Our garden", "Water the plants every day", "Pull out weeds on Fridays"), tools=["show"]),
                "explain": ["Under the title, slide 1 has 26 words. Slide 2 has 10.", "The key words are water, every day, weeds and Fridays.", "When you speak, you can say who does it and at what time."]},
    "mistakes": [{"wrong": "Reading the slide out loud, word for word", "why": "Your audience can read it too, and faster.", "right": "Short points, explained in your own words"}, {"wrong": "Points of only one word", "why": "Nobody knows what Water means without the rest of the idea.", "right": "Water the plants every day"}],
    "practice": [
        task("Easy", "Cut one sentence", "<p>Change the sentence into this short point: <strong>Close the gate</strong></p>", deck(slide("At the farm", "Please do not forget that the gate always has to be closed again after you have walked through it"), tools=["list"]), [slide("At the farm", "Close the gate")],
             "<p>Press Ctrl + A and type the short point. You can say why it matters: the goats get out.</p>"),
        task("Medium", "Three points", "<p>Turn the text into three points about the pancakes: what to <strong>mix</strong>, what to <strong>heat</strong> and what to <strong>turn</strong>. Your words can be different from the solution.</p>",
             deck(slide("Pancakes", "First you should mix the eggs, the milk and the flour, then you need to heat some butter in a pan, and when one side is brown you have to turn the pancake."), tools=["list"]),
             [slide("Pancakes", "Mix eggs, milk and flour", "Heat some butter in a pan", "Turn it when one side is brown")], "<p>Each point starts with the thing to do, so the slide is easy to follow while you cook.</p>")],
    "remember": REM[4]})
C.append({
    "id": "text-people-can-read", "lesson": "text-people-can-read", "title": "Text people can read from the back",
    "intro": "<p>Check three things on every slide:</p><ul><li><strong>Size:</strong> nothing under 18 pt, and 24 pt or bigger for main points.</li><li><strong>Contrast:</strong> dark on light, or light on dark.</li><li><strong>Font:</strong> plain letters, such as Arial.</li></ul>",
    "terms": terms("Contrast", "Sans serif font"),
    "steps": ["Click in each box and look at the size button.", "Make small text bigger. If it does not fit, cut some words.", "Change pale colours to dark ones.", "Run the slide show and look at it from the back of the room."],
    "powerpoint": {**TESTIT, "note": TESTIT["note"] + " To change a colour, use Home > Font Color."}, "images": [img("read-from-the-back"), img("strong-and-weak-contrast"), img("sans-serif-fonts")],
    "example": {"title": "Three weak lines", "intro": "<p>Each point on this slide has one problem. Find it, then fix it.</p>",
                "deck": deck(looks("Our concert", f("Doors open at seven", "s:14"), f("Tickets at the door", "c:lightgrey"), f("Tell your friends", "f:times")), tools=["font", "colour"]),
                "explain": ["The first point is 14 pt, which is too small.", "The second point is light grey on white, so the contrast is weak.", "The third point is in Times New Roman, which has small lines on its letters. Arial is plainer."]},
    "mistakes": [{"wrong": "Making text smaller until it fits", "why": "Then nobody at the back can read it.", "right": "Fewer words, or a second slide"}, {"wrong": "Yellow or light green letters on a white slide", "why": "They are too pale, and a projector makes them paler.", "right": "Dark blue, dark red, purple or black"}],
    "practice": [
        task("Easy", "Bigger, please", "<p>Make the point <strong>28 pt</strong>.</p>", deck(looks("Exit", f("Use the green door", "s:10")), tools=["font"]), [looks("Exit", f("Use the green door", "s:28"))], "<p>Select the whole point first, then choose 28.</p>"),
        task("Medium", "Two problems", "<p>Make the title <strong>Dark Blue</strong> and give the points the font <strong>Arial</strong>.</p>", deck(looks(f("Clean seas", "c:lightblue"), f("Pick up plastic", "f:times"), f("Use a cloth bag", "f:times")), tools=["font", "colour"]),
             [looks(f("Clean seas", "c:darkblue"), f("Pick up plastic", "f:arial"), f("Use a cloth bag", "f:arial"))], "<p>Light blue is too pale for a white slide. Dark blue has strong contrast.</p>")],
    "remember": REM[5]})
C.append({
    "id": "check-your-spelling", "lesson": "check-your-spelling", "title": "Check your spelling",
    "intro": "<p>First let PowerPoint check the words. Then read the slides yourself. The checker finds words that do not exist. It can miss a real word in the wrong place.</p>",
    "terms": terms("Spelling mark", "Proofread"),
    "steps": ["Press <kbd>F7</kbd>, or right-click a word with a red line.", "Click the right spelling.", "Is it a name, and is it right? Click <strong>Ignore All</strong>.", "Now read every slide out loud, slowly.", "Ask a friend to read the slides too."],
    "powerpoint": SPELL, "images": [img("spelling-marks-on-a-slide"), img("what-the-checker-misses")],
    "example": {"title": "One red line, one hidden mistake", "intro": "<p>Fix the word with the red line. Then find the wrong word that has no red line.</p>",
                "deck": deck(slide("Visit the castle", "It is very beutiful", "The walls are too metres thick"), tools=["list"], spell={"beutiful": ["beautiful"]}),
                "explain": ["Beutiful is not a word, so it has a red line. It should be beautiful.", "Too is a real word, so there is no red line. It should be two.", "Reading out loud does not help with too and two. Here you have to look closely."]},
    "mistakes": [{"wrong": "Clicking the first suggestion every time", "why": "It may be a different word, such as fiend for friend.", "right": "Read the suggestions, then choose"}, {"wrong": "Checking only for red lines", "why": "Words such as form, hear and to may have no red line.", "right": "Proofread every slide"}],
    "practice": [
        task("Easy", "A red line", "<p>Fix the word with the red line.</p>", deck(slide("Tomorrow", "We visit the libary"), tools=["list"], spell={"libary": ["library"]}), [slide("Tomorrow", "We visit the library")], "<p>Press F7, or right-click the word, and choose library.</p>"),
        task("Medium", "No red lines", "<p>Two words are wrong, and there are no red lines. Fix them.</p>", deck(slide("Beach day", "We will meat at nine", "Bring you're towel"), tools=["list"], spell={}), [slide("Beach day", "We will meet at nine", "Bring your towel")],
             "<p>Meat is food, and meet is what friends do. You're means you are, so it should be your.</p>")],
    "remember": REM[6]})

(PC / "notes-3.json").write_text(json.dumps({
    "title": "Section 3 Notes: Text on Slides",
    "summary": "Detailed notes for PowerPoint Basic Section 3: bullets and sub-bullets, font, size and bold, text colour, alignment and line spacing, using fewer words, text people can read from the back, and checking your spelling, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-3.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
