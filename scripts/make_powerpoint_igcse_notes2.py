"""Builds content/powerpoint-igcse/notes-2.json (PowerPoint for IGCSE ICT, Section 2 notes). Run: python3 scripts/make_powerpoint_igcse_notes2.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. "master" is a master as text, see the top of js/powerpoint-igcse.js."""
import json

from make_powerpoint_igcse_section2 import (BACK, BULLET, FONT, FOOT, LOGO, NUMBER, OPEN, PC, REM, RESET, SAM, T, TIP_AUTO, TIP_DETAILS, TIP_LEVELS, TIP_LOOK, TIP_ONCE, TIP_PLACE, deck, every, first, img, red, slide, sub)


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


POND = [first("School Pond", "A home for frogs"), slide("Who lives here", "Frogs", sub("They sleep in winter"), "Dragonflies"), slide("How to help", "Keep it clean", "Do not feed the frogs")]
CAFE = [first("Book Cafe", "Read and relax"), slide("What we sell", "Hot drinks", sub("Tea and cocoa"), "Second-hand books"), slide("Where we are", "Next to the library", "Open after school")]
KITES = [first("Kite Day", "On the big hill"), slide("What you need", "A kite", sub("Or make one with us"), "Some wind"), slide("Stay safe", "Look out for trees", "Hold the line tight")]
TOOLS = ["master"]

C = []
C.append({
    "id": "what-a-master-slide-is", "lesson": "what-a-master-slide-is", "title": "What a master slide is",
    "intro": "<p>Behind your slides there is one slide that controls how all of them look. You change it once, and every slide changes.</p><ul><li>The <strong>top</strong> slide in Slide Master view is the slide master. It reaches every slide.</li><li>The smaller slides under it are layout masters. Each one reaches only the slides with that layout.</li></ul>",
    "terms": terms("Slide master", "Slide Master view", "Layout master", "House style"),
    "steps": ["Choose <strong>View</strong>, then <strong>Slide Master</strong>.", "Click the <strong>top</strong> slide in the list on the left.", "Click the part that you want to change, such as the title.", "Make the change.", "Choose <strong>Slide Master</strong>, then <strong>Close Master View</strong>.", "Look at all your slides."],
    "powerpoint": OPEN, "excel": TIP_ONCE, "images": [img("one-master-many-slides"), img("top-slide-and-its-layouts")],
    "example": {"title": "One change, three slides", "intro": "<p>Open <strong>Slide Master</strong> and give the title another colour. Then close the view and count how many headings changed.</p>", "deck": deck(*POND, tools=TOOLS, at=2),
                "explain": ["All three headings have the new colour.", "You did not click any of the slides.", "A new slide would have the same colour from the start."]},
    "mistakes": [{"wrong": "Clicking a small slide on the left first", "why": "That is a layout master, so only the slides with that layout change.", "right": "Click the bigger slide at the top of the list"}],
    "practice": [
        task("Easy", "Green headings", "<p>On the slide master, make the headings <strong>Green</strong>.</p>", deck(*POND, tools=TOOLS), deck(*POND, master="t=c.green"), "<p>One change on the top slide reaches all three slides.</p>"),
        task("Medium", "Only the title slide", "<p>Make the heading <strong>Purple</strong> on the title slide only. Use its layout master.</p>", deck(*POND, tools=TOOLS), deck(*POND, master="title.t=c.purple"), "<p>Click <strong>Title Slide layout</strong> on the left. No other slide has that layout.</p>")],
    "remember": REM[1]})
C.append({
    "id": "headings-and-subheadings", "lesson": "headings-and-subheadings-on-the-master", "title": "Headings and subheadings",
    "intro": "<p>The title of the slide master sets the look of every heading. The subtitle on the Title Slide layout is the subheading.</p><p>If one slide looks different, somebody formatted it by hand. <strong>Reset</strong> brings it back to the master.</p>",
    "terms": terms("Heading", "Subheading", "Serif font", "Direct formatting"),
    "steps": ["Open the slide master and click the top slide.", "Click the title.", "Choose the font, the size, the style and the colour from the task.", "For a subheading, click the <strong>Title Slide</strong> layout and then the subtitle.", "Close the view.", "If a slide does not match, click it and choose <strong>Home</strong>, then <strong>Reset</strong>."],
    "powerpoint": {**FONT, "note": FONT["note"] + " Reset is also on the Home tab: " + RESET["note"][0].lower() + RESET["note"][1:]}, "excel": TIP_LOOK, "images": [img("parts-of-the-master")],
    "example": {"title": "A slide that does not follow", "intro": "<p>The master has dark blue headings. Slide 3 is red. Click slide 3 and choose <strong>Reset</strong>.</p>", "deck": deck(CAFE[0], CAFE[1], red(CAFE[2]), tools=["master", "reset"], master="t=c.darkblue", at=3),
                "explain": ["The red was direct formatting on slide 3.", "Reset took it away.", "Now the heading gets its colour from the master again."]},
    "mistakes": [{"wrong": "Thinking that the title slide is wrong because its heading is bigger", "why": "The Title Slide layout has its own size, 60 pt. It still gets the font and the colour of the master.", "right": "Leave it, unless the task asks for a size on the title slide"}],
    "practice": [
        task("Easy", "A serif font", "<p>On the slide master, set the headings to <strong>Georgia</strong>, <strong>36 pt</strong>.</p>", deck(*CAFE, tools=TOOLS), deck(*CAFE, master="t=f.georgia,s.36"), "<p>Georgia is a serif font. The title slide gets the font but keeps its own size.</p>"),
        task("Medium", "Bring it back", "<p>The headings on the master are green, but one slide does not follow. Find it and reset it.</p>", deck(CAFE[0], red(CAFE[1]), CAFE[2], tools=["master", "reset"], master="t=c.green"), deck(*CAFE, master="t=c.green"), "<p>It was slide 2. Do not change the master, because the master was right.</p>")],
    "remember": REM[2]})
C.append({
    "id": "bullet-styles", "lesson": "a-different-bullet-style-for-each-level", "title": "A bullet style for each level",
    "intro": "<p>The slide master has one line for each level of text. You click the line and choose its look.</p><ul><li><strong>First level:</strong> the main points.</li><li><strong>Second level:</strong> the sub-bullets.</li></ul>",
    "terms": terms("Bullet style", "Italic"),
    "steps": ["Open the slide master and click the top slide.", "Click the line <strong>First level</strong>. On a new master it says: Click to edit Master text styles.", "Choose its bullet, font and size.", "Click the line <strong>Second level</strong> and do the same.", "Close the view and look at a slide that has both levels."],
    "powerpoint": BULLET, "excel": TIP_LEVELS, "images": [img("levels-and-bullets")],
    "example": {"title": "Two levels, two looks", "intro": "<p>Slide 2 has both levels. Open the master and give each level another bullet. Watch slide 2 change.</p>", "deck": deck(*KITES, tools=TOOLS, master="1=k.square;2=i.1,k.dash", at=2),
                "explain": ["The main points have a square.", "The sub-bullet has a dash and is italic.", "Each level changes on its own."]},
    "mistakes": [{"wrong": "Typing a dash in front of the words", "why": "It is only a letter in the text. The line still has its old bullet, and the words are not the same any more.", "right": "Choose the dash as the bullet of that level on the master"}],
    "practice": [
        task("Easy", "Ticks", "<p>Give the first level a <strong>Tick</strong> as its bullet.</p>", deck(*KITES, tools=TOOLS, at=2), deck(*KITES, master="1=k.tick"), "<p>The sub-bullet keeps its dot.</p>"),
        task("Medium", "Smaller and italic", "<p>Second-level text: <strong>Arial</strong>, <strong>20 pt</strong>, <strong>italic</strong>, with <strong>dash</strong> bullets.</p>", deck(*KITES, tools=TOOLS, at=2), deck(*KITES, master="2=f.arial,s.20,i.1,k.dash"), "<p>Check all four parts: font, size, style and bullet.</p>")],
    "remember": REM[3]})
C.append({
    "id": "background-colour", "lesson": "background-colour-on-the-master", "title": "Background colour",
    "intro": "<p>Set the background on the slide master, and every slide gets it. Then check the contrast: the words and the background must be very different, one light and one dark.</p>",
    "terms": terms("Background Styles"),
    "steps": ["Open the slide master and click the top slide.", "Click <strong>Background Styles</strong>, then <strong>Format Background</strong>.", "Choose <strong>Solid fill</strong> and pick the colour.", "If the background is dark, make the title and every level of text white.", "Close the view and read every slide."],
    "powerpoint": BACK, "images": [img("easy-and-hard-backgrounds")],
    "example": {"title": "Light on dark", "intro": "<p>This master has a dark green background with white words. Open the master and change <strong>First level</strong> to black. Can you still read it?</p>", "deck": deck(*POND, tools=TOOLS, master="t=c.white;1=c.white;2=c.white;bg=darkgreen", at=2),
                "explain": ["White on dark green is easy to read.", "Black on dark green is not.", "Every level needs a light colour, not only the title."]},
    "mistakes": [{"wrong": "Changing the background of the title slide only", "why": "In Normal view, the change is for the slide that is open. The other slides stay white.", "right": "Set it on the top slide in Slide Master view"}],
    "practice": [
        task("Easy", "Pale blue", "<p>Give every slide a <strong>Pale Blue</strong> background.</p>", deck(*POND, tools=TOOLS), deck(*POND, master="bg=paleblue"), "<p>Dark words are easy to read on a pale colour.</p>"),
        task("Medium", "White on dark blue", "<p>The background is dark blue, and the title is white already. Make the <strong>first</strong> and <strong>second level</strong> white too.</p>", deck(*POND, tools=TOOLS, master="t=c.white;bg=darkblue", at=2), deck(*POND, master="t=c.white;1=c.white;2=c.white;bg=darkblue"), "<p>Slide 2 shows both levels, so it is a good slide to check.</p>")],
    "remember": REM[4]})
C.append({
    "id": "lines-and-a-logo", "lesson": "lines-shapes-and-a-logo", "title": "Lines, shapes and a logo",
    "intro": "<p>What you put on the slide master is on every slide, behind the words. You give an object an exact place with two numbers:</p><ul><li><strong>Horizontal position:</strong> from the left side of the slide.</li><li><strong>Vertical position:</strong> from the top of the slide.</li></ul><p>A widescreen slide is 33.87 cm wide and 19.05 cm high.</p>",
    "terms": terms("Logo", "Position"),
    "steps": ["Open the slide master and click the top slide.", "Insert the logo, or draw the line.", "Type its size.", "Type its horizontal and vertical position.", "Close the view.", "Check that it covers no words on any slide."],
    "powerpoint": LOGO, "excel": TIP_PLACE, "images": [img("position-from-left-and-top")],
    "example": {"title": "Four corners", "intro": "<p>The logo is in the top right corner. Open the master, click <strong>Logo</strong> and move it to the bottom right corner. Which number do you change?</p>", "deck": deck(*KITES, tools=["master", "mobjects"], logo="kite", master="pic=n.kite,x.3150,y.50,h.200", at=2),
                "explain": ["Only the vertical position changes, because the logo goes straight down.", "The logo is 2 cm high and the slide is 19.05 cm high.", "So 16.5 cm from the top works well. With 18 cm, a part of the logo is off the slide."]},
    "mistakes": [{"wrong": "Making the logo wider and wider until it looks right", "why": "The logo gets stretched, so its shape is wrong.", "right": "Type the height, and let PowerPoint change the width"}],
    "practice": [
        task("Easy", "Move the logo", "<p>Put the logo <strong>0.5 cm</strong> from the top. Do not change anything else.</p>", deck(*KITES, tools=["master", "mobjects"], logo="kite", master="pic=n.kite,x.3150,y.800,h.200"), deck(*KITES, master="pic=n.kite,x.3150,y.50,h.200"), "<p>The distance from the top is the vertical position.</p>"),
        task("Medium", "A line", "<p>Add a line to the master: <strong>Green</strong>, <strong>3 pt</strong>, <strong>29 cm</strong> wide, <strong>2.4 cm</strong> from the left, <strong>17.4 cm</strong> from the top.</p>", deck(*KITES, tools=["master", "mobjects"], logo="kite"), deck(*KITES, master="line=x.240,y.1740,w.2900,wt.300,c.green"), "<p>The line is under the text and above the footer, on every slide.</p>")],
    "remember": REM[5]})
C.append({
    "id": "exam-details-in-the-footer", "lesson": "headers-and-footers-exam-details", "title": "Exam details in the footer",
    "intro": f"<p>The slide master has three small boxes at the bottom: the date, the footer and the slide number. Your exam details usually go in the footer.</p><p>The details in these notes are made up: <strong>{SAM}</strong>.</p>",
    "terms": terms("Centre number", "Candidate number"),
    "steps": ["Choose <strong>Insert</strong>, then <strong>Header &amp; Footer</strong>.", "Tick <strong>Footer</strong>.", "Type your details exactly as the task says.", "Leave <strong>Don\u2019t show on title slide</strong> empty, if every slide needs them.", "Click <strong>Apply to All</strong>.", "Look at every slide."],
    "powerpoint": FOOT, "excel": TIP_DETAILS, "images": [img("three-footer-boxes")],
    "example": {"title": "Apply or Apply to All?", "intro": "<p>Click <strong>Header &amp; Footer</strong>, tick <strong>Footer</strong> and type a made-up name. Click <strong>Apply</strong>. Then open the box again and click <strong>Apply to All</strong>.</p>", "deck": deck(*CAFE, tools=["master", "footer"], at=2),
                "explain": ["Apply gave the footer to one slide.", "Apply to All gave it to every slide.", "On all of them, the footer is in the place that the master sets."]},
    "mistakes": [{"wrong": "Drawing a text box with your name on each slide", "why": "The boxes are not in exactly the same place, and it is easy to miss a slide.", "right": "Use the footer, with Apply to All"}],
    "practice": [
        task("Easy", "Every slide", f"<p>Put <strong>{SAM}</strong> in the footer of every slide.</p>", deck(*CAFE, tools=["master", "footer"]), deck(*every(CAFE, footer=SAM)), "<p>The title slide has the details too.</p>"),
        task("Medium", "A missing slide", "<p>The title slide does not show the details. Put them on <strong>every</strong> slide.</p>", deck(CAFE[0], *every(CAFE[1:], footer=SAM), tools=["master", "footer"], at=2), deck(*every(CAFE, footer=SAM)), "<p>Take the tick away from <strong>Don\u2019t show on title slide</strong>, then click <strong>Apply to All</strong>.</p>")],
    "remember": REM[6]})
C.append({
    "id": "slide-numbers", "lesson": "automatic-slide-numbers", "title": "Automatic slide numbers",
    "intro": "<p>Slide numbers are two jobs. The master sets <strong>where</strong> the number goes. Insert &gt; Slide Number <strong>shows</strong> it on the slides.</p>",
    "terms": terms("Automatic slide number", "Slide number placeholder"),
    "steps": ["Open the slide master and click the top slide.", "Click the box with \u2039#\u203a and move it to the place in the task.", "Close the view.", "Choose <strong>Insert</strong>, then <strong>Slide Number</strong>.", "Tick <strong>Slide number</strong> and click <strong>Apply to All</strong>.", "Check that no number covers any words."],
    "powerpoint": NUMBER, "excel": TIP_AUTO, "images": [img("moving-the-number-box")],
    "example": {"title": "One box moves them all", "intro": "<p>The numbers are at the top right. Open the master, click <strong>Slide number box</strong> and type <strong>17.66</strong> for Vertical position. Where are the numbers now?</p>", "deck": deck(*every(POND, number=True), tools=["master", "mnumber", "footer"], master="num=x.2392,y.0", at=2),
                "explain": ["17.66 cm is the usual place, near the bottom.", "All three numbers moved together.", "The number of each slide did not change."]},
    "mistakes": [{"wrong": "Typing 1 over \u2039#\u203a on the master", "why": "Then the box holds the letter 1, not a number that PowerPoint counts.", "right": "Leave \u2039#\u203a as it is, and only move the box"}],
    "practice": [
        task("Easy", "Turn them on", "<p>Show an automatic slide number on <strong>every</strong> slide.</p>", deck(*POND, tools=["master", "footer"]), deck(*every(POND, number=True)), "<p>The numbers are 1, 2 and 3.</p>"),
        task("Medium", "To the top", "<p>The numbers are on already. Move them to the top right: <strong>0 cm</strong> from the top, on the master.</p>", deck(*every(POND, number=True), tools=["master", "mnumber", "footer"]), deck(*every(POND, number=True), master="num=x.2392,y.0"), "<p>You change one number on the master, and all the slide numbers move.</p>")],
    "remember": REM[7]})

(PC / "notes-2.json").write_text(json.dumps({
    "title": "Section 2 Notes: The Master Slide",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 2: the slide master, headings and subheadings, bullet styles, background colour, lines and a logo, exam details in the footer, and automatic slide numbers, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-2.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
