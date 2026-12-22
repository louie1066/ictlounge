"""Builds content/powerpoint-course/section-1.json (PowerPoint Basic, Section 1 Meet PowerPoint). Run: python3 scripts/make_powerpoint_section1.py
Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes1.py. Practice files: scripts/make_powerpoint_practice.py.

Tasks: "deck" is the starting slides, "solution" the finished presentation as lines (see js/powerpoint-course.js).
Checked on 22 Dec 2026 against Microsoft support: Use keyboard shortcuts to create PowerPoint presentations (Ctrl + N, M, S, Z, Y, Page Up and Page Down),
PowerPoint keyboard shortcuts for Windows and Mac (Command + Shift + N, Command + Shift + Return), Use keyboard shortcuts to deliver PowerPoint
presentations (F5, Shift + F5, Esc), Create a presentation (New, Blank Presentation), Add, rearrange, duplicate, and delete slides (Home, New Slide), Play a
slide show (Slide Show tab, From Beginning, From Current Slide), Add speaker notes (Notes pane, Notes on the status bar), Add text to a slide (PowerPoint
makes the text smaller), What is AutoSave."""
import json
from pathlib import Path

from make_powerpoint_diagrams import ALT

PC = Path(__file__).resolve().parent.parent / "content" / "powerpoint-course"


def img(name):
    return {"src": f"powerpoint-course/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def deck(*slides, **kw):
    return {"slides": list(slides), **kw}


def first(title="", subtitle="", **kw):   # a Title Slide
    return {"layout": "title", "title": title, "subtitle": subtitle, **kw}


def slide(title="", *body, **kw):   # a Title and Content slide
    return {"layout": "content", "title": title, "body": list(body), **kw}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}   # is_ -> "is"


SHOW = chk("show", "You ran the slide show from slide 1 to the last slide", "Run the slide show from slide 1 and go on to the last slide. The show {got}.")
TITLES = chk("titles", "Every slide has its own title", "Give every slide a different title. {got}.")

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Presentation": "A set of slides that helps you explain something to people.",
    "Slide": "One page of a presentation.",
    "Audience": "The people who watch and listen to your presentation.",
    "Ribbon": "The strip of tabs and buttons across the top of PowerPoint.",
    "Thumbnail": "A small picture of a slide. Click it to go to that slide.",
    "Notes pane": "The space under the slide where you type notes to help you speak.",
    "Placeholder": "A box on a slide that is ready for your text or a picture.",
    "Title slide": "The first slide. It tells people what the presentation is about.",
    "Undo": "Takes back the last thing you did.",
    "Slide show": "Your slides shown one at a time on the full screen.",
    "AutoSave": "Saves your changes for you while you work on a file kept online in OneDrive.",
    ".pptx": "The ending of a normal PowerPoint file name.",
}
REM = {
    1: ["Slides help people follow your talk.", "You are the one who explains it."],
    2: ["The big slide in the middle is the one you are working on.", "The thumbnails show all your slides."],
    3: ["Click a placeholder, then type.", "Press Ctrl + Z to undo a mistake and Ctrl + Y to redo it."],
    4: ["Press Ctrl + M to add a new slide.", "Click a thumbnail to go to a slide."],
    5: ["Press F5 to start the show from the first slide.", "Press Esc to end it."],
    6: ["Press Ctrl + S to save.", "Give each file a name that says what is in it."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In PowerPoint" boxes (Microsoft 365 PowerPoint for Windows; Mac where it is different)
NEW = {"path": "File > New > Blank Presentation", "win": "Ctrl + N", "mac": "Command + N",
       "note": "Use the keys in PowerPoint itself. In a web browser, <kbd>Ctrl</kbd> + <kbd>N</kbd> opens a new browser window instead."}
NOTES = {"mouse": "click <strong>Notes</strong> on the status bar at the bottom of the window. It shows or hides the notes pane.",
         "note": "The Normal view has the thumbnails, the slide and the notes together. If your window looks different, click <strong>View</strong>, then <strong>Normal</strong>."}
TYPE = {"mouse": "click inside the placeholder, then type.",
        "note": "If you type too much, PowerPoint makes the text smaller to fit the box. The practice slides here do not do that. They tell you when there is too much text."}
UNDO = {"win": "Ctrl + Z", "mac": "Command + Z", "mouse": "click <strong>Undo</strong>, the curved arrow near the top of the window.",
        "note": "For Redo, press <kbd>Ctrl</kbd> + <kbd>Y</kbd> (Mac: <kbd>Command</kbd> + <kbd>Y</kbd>)."}
ADD = {"path": "Home > New Slide", "win": "Ctrl + M", "mac": "Command + Shift + N",
       "note": "Use the Mac keys in PowerPoint itself. In some web browsers they open a private window."}
MOVE = {"win": "Page Down (next slide)", "mouse": "click a thumbnail.", "note": "<kbd>Page Up</kbd> goes to the slide before."}
RUN = {"path": "Slide Show > From Beginning", "win": "F5", "mac": "Command + Shift + Return",
       "note": "On some laptops you hold the <kbd>Fn</kbd> key and press <kbd>F5</kbd>. To end the show, press <kbd>Esc</kbd>."}
HERE = {"path": "Slide Show > From Current Slide", "win": "Shift + F5", "mac": "Command + Return"}
SAVE = {"path": "File > Save As", "win": "Ctrl + S", "mac": "Command + S",
        "note": "The first time you save, PowerPoint asks for a name and a place. After that, <kbd>Ctrl</kbd> + <kbd>S</kbd> saves the same file again. "
                "For a file in OneDrive, the menu says <strong>Save a Copy</strong> in place of Save As."}
AUTO = {"mouse": "look for the <strong>AutoSave</strong> switch at the top left of the window.",
        "note": "AutoSave needs a Microsoft 365 subscription and a file kept in OneDrive or SharePoint."}

GARDEN = [first("Our School Garden", "By Class 8"), slide("What we grow", "Beans", "Tomatoes", "Mint"), slide("How to help", "Water the plants", "Pull out weeds")]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "what-a-presentation-is", "title": "What a Presentation Is",
        "summary": "Find out what slides are for, who the audience is, and why the speaker matters more than the slides.",
        "steps": [
            {"type": "learn", "title": "You talk, the slides help",
             "html": "<p>Think about telling your class about a trip. It is easier to follow if people can see a few words or a picture while you talk.</p>"
                     "<p>A <strong>presentation</strong> does that. You make it in a program such as <strong>Microsoft PowerPoint</strong>.</p><!--term-->"
                     "<p>Each page is called a <strong>slide</strong>. You show one slide at a time.</p><!--term-->"
                     "<p>The people in front of you are your <strong>audience</strong>.</p><!--term-->",
             "terms": [term("Presentation"), term("Slide"), term("Audience")], "image": img("what-a-presentation-is"),
             "after": "<p>People use PowerPoint for many things:</p><ul><li>a student tells the class about a book</li><li>a club asks for new members</li><li>a shop shows its staff how to use a new till</li><li>a family shows photos at a party</li></ul>"},
            {"type": "quiz", "ask": "What are slides for?",
             "options": ["Helping people follow your talk", "Holding every word that you will say", "Adding up long lists of numbers", "Taking the place of the speaker"],
             "answer": 0, "explain": "Slides show the main points and pictures. You explain them. If every word is on the slide, people read it and stop listening to you."},
            {"type": "learn", "title": "Look around a presentation",
             "html": "<p>Here is a small presentation to try. It has three slides. The small pictures show all of them.</p>"
                     "<p>Click the small pictures one by one. Each slide has one idea and only a few words.</p>",
             "deck": deck(*GARDEN, tools=[]),
             "after": "<p>What would you say for the slide <strong>How to help</strong>? You might say when to water the plants, and where the watering can is. Those words are yours. They do not need to be on the slide.</p>",
             "cheat": [{"code": "Slide", "say": "One page of a presentation"}, {"code": "Audience", "say": "The people who watch and listen"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Maya puts her whole talk on this slide and reads it out. What will the audience most likely do?",
             "deck": deck(slide("My bike trip", "On Saturday morning we got up very early and we put the bikes on the train and then we rode along the river for three hours", "After that we stopped at a small cafe because it was raining and my brother had lost his left glove somewhere near the bridge")),
             "options": ["Read the slide and stop listening to her", "Listen better, as there are more words", "Ask her to add more text", "Remember every word she says"],
             "answer": 0, "explain": "People can read faster than she can speak, so they read ahead and stop listening. A few short points work better."},
            {"type": "fill", "ask": "Complete the sentences about presentations.",
             "code": ["One page is called a [[slide]].", "The people who watch are", "the [[audience]]."],
             "extra": ["speaker", "ribbon"],
             "explain": "A presentation is a set of slides. The audience is the people who watch and listen."},
            {"type": "code", "title": "Find the mistake: the wrong title",
             "html": "<p>This talk is about <strong>cats</strong>, but the title says dogs. The audience would wait for dogs all through the talk.</p>"
                     "<p>Change the title to <strong>All about cats</strong>, then click <strong>Submit</strong>.</p>",
             "deck": deck(first("All about dogs", "By Omar"), slide("What cats eat", "Meat", "Fish", lock=True), tools=[]),
             "hint": "Click just after the s in dogs. Press Backspace until the word has gone, then type cats. On a phone, tap the title first.",
             "checks": [chk("text", "The title says All about cats", "The title of slide 1 should be: All about cats. It is {got}.", slide=1, box="title", is_="All about cats"),
                        chk("text", "The line By Omar is still there", "The subtitle should still be: By Omar. It is {got}.", slide=1, box="subtitle", is_="By Omar")],
             "solution": ["Slide 1", "Title: All about cats", "Subtitle: By Omar", "Slide 2", "Title: What cats eat", "- Meat", "- Fish"]},
            {"type": "code", "title": "Your turn: one more point",
             "html": "<p>Lena is giving a talk about the school library. Add one more point to her slide.</p>"
                     "<ul><li>Click at the end of the word <strong>Comics</strong>.</li><li>Press <kbd>Enter</kbd> once.</li><li>Type <strong>Magazines</strong>.</li></ul>",
             "deck": deck(slide("Things you can borrow", "Books", "Comics", lock=["title"]), tools=[]),
             "hint": "The cursor must be after the s in Comics before you press Enter. The dot at the start of the new line comes by itself.",
             "checks": [chk("text", "Comics is still the second point", "The second point should be Comics. It is {got}.", slide=1, box="body", line=2, is_="Comics"),
                        chk("text", "Magazines is the third point", "The third point should be Magazines. It is {got}.", slide=1, box="body", line=3, is_="Magazines")],
             "solution": ["Slide 1", "Title: Things you can borrow", "- Books", "- Comics", "- Magazines"]},
        ]})

    # ---------- Lesson 2 ----------
    trip = [first("Trip to the Zoo", "By Class 7"), slide("What to bring", "Lunch", "Water", "A raincoat"), slide("When we leave", "The bus leaves at nine"), slide("Questions?", "Ask Mr Tan")]
    out.append({
        "id": "the-powerpoint-window", "title": "The PowerPoint Window",
        "summary": "Find the ribbon, the thumbnails, the slide and the notes pane, and learn what each one is for.",
        "steps": [
            {"type": "learn", "title": "Around the PowerPoint window",
             "html": "<p>When you open PowerPoint and choose a blank presentation, you see one big slide with tools around it.</p>"
                     "<p>At the top is the <strong>ribbon</strong>. It has tabs such as Home, Insert and Design. Click a tab to see its buttons.</p><!--term-->"
                     "<p>On the left are the <strong>thumbnails</strong>. There is one for each slide, in order.</p><!--term-->",
             "terms": [term("Ribbon"), term("Thumbnail")], "image": img("powerpoint-window"), "powerpoint": NEW},
            {"type": "quiz", "ask": "Where do you look to see all your slides in order?",
             "options": ["The thumbnails", "The ribbon", "The notes pane", "The title slide"],
             "answer": 0, "explain": "The thumbnails on the left show every slide, in order. The big slide in the middle is the one you are working on."},
            {"type": "learn", "title": "Notes for you, not for them",
             "html": "<p>The <strong>notes pane</strong> is under the slide. Type words there that help you speak, such as a name you often forget.</p><!--term-->"
                     "<p>Your notes are not on the slide, so the audience does not see them in the slide show. You will use notes in Section 9.</p>"
                     "<p>Try it: click the thumbnails here and watch the big slide change. The bar at the bottom shows which slide is open.</p>",
             "terms": [term("Notes pane")], "deck": deck(*trip, tools=[]),
             "powerpoint": NOTES,
             "cheat": [{"code": "Thumbnail", "say": "A small picture of a slide. Click it to go there"}, {"code": "Notes pane", "say": "The space under the slide for your own notes"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This presentation is open in PowerPoint. You click the third thumbnail. What do you see in the middle of the window?",
             "deck": deck(*trip[:3]),
             "options": ["When we leave", "Trip to the Zoo", "What to bring", "All three slides together"],
             "answer": 0, "explain": "The third thumbnail is the slide called When we leave, so that slide opens in the middle."},
            {"type": "fill", "ask": "Complete the sentences about the window.",
             "code": ["The [[ribbon]] has the buttons.", "Type words to help you speak", "in the [[notes pane]]."],
             "extra": ["thumbnail", "title slide"],
             "explain": "The ribbon across the top holds the tools. The notes pane under the slide is for the speaker."},
            {"type": "code", "title": "Find the mistake: notes on the slide",
             "html": "<p>Someone typed a note for the speaker on the slide itself, so the whole audience would see it.</p>"
                     "<p>Find that slide, and delete the line <strong>Remember to smile and speak slowly</strong>.</p>",
             "deck": deck(first("Trip to the Zoo", "By Class 7", lock=True), slide("What to bring", "Lunch", "Water", "Remember to smile and speak slowly"), slide("When we leave", "The bus leaves at nine", lock=True), tools=[]),
             "hint": "It is on slide 2. Click at the end of the line, then press Backspace until the whole line has gone.",
             "checks": [chk("text", "The note is not on a slide", "The line Remember to smile and speak slowly is still on a slide. Delete all of it.", lacks="smile"),
                        chk("text", "Lunch is still the first point on slide 2", "The first point on slide 2 should be Lunch. It is {got}.", slide=2, box="body", line=1, is_="Lunch"),
                        chk("lines", "Slide 2 has two points", "Slide 2 should have two points: Lunch and Water. It has {got}.", slide=2, box="body", is_=2)],
             "solution": ["Slide 1", "Title: Trip to the Zoo", "Subtitle: By Class 7", "Slide 2", "Title: What to bring", "- Lunch", "- Water", "Slide 3", "Title: When we leave", "- The bus leaves at nine"]},
            {"type": "code", "title": "Your turn: go to the right slide",
             "html": "<p>The bus now leaves at <strong>ten</strong>, not nine.</p>"
                     "<ul><li>Use the thumbnails to find the slide about the time.</li><li>Change <strong>nine</strong> to <strong>ten</strong>.</li><li>Leave that slide open when you click Submit.</li></ul>",
             "deck": deck(*trip, tools=[]),
             "hint": "It is slide 3. Click its thumbnail, then click just after the e in nine. Press Backspace four times and type ten.",
             "checks": [chk("text", "Slide 3 says The bus leaves at ten", "The point on slide 3 should be: The bus leaves at ten. It is {got}.", slide=3, box="body", is_="The bus leaves at ten"),
                        chk("current", "Slide 3 is open", "Slide 3 should be open. Slide {got} is open now. Click the third thumbnail.", slide=3)],
             "solution": ["Slide 1", "Title: Trip to the Zoo", "Subtitle: By Class 7", "Slide 2", "Title: What to bring", "- Lunch", "- Water", "- A raincoat", "Slide 3", "Title: When we leave", "- The bus leaves at ten",
                          "Slide 4", "Title: Questions?", "- Ask Mr Tan", "[Go to slide 3]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "typing-in-placeholders", "title": "Typing in Placeholders",
        "summary": "Type a title and a list of points on a slide, and take back a mistake with Undo.",
        "steps": [
            {"type": "learn", "title": "Boxes that wait for your words",
             "html": "<p>A new presentation is not empty. The first slide has two boxes that say <strong>Click to add title</strong> and <strong>Click to add subtitle</strong>. Each box is a <strong>placeholder</strong>.</p><!--term-->"
                     "<p>This first slide is the <strong>title slide</strong>.</p><!--term-->"
                     "<p>Try it: click the top box and type <strong>My Best Friend</strong>. Then click the lower box and type your name.</p>",
             "terms": [term("Placeholder"), term("Title slide")], "image": img("placeholders"), "deck": deck(first(), tools=[]),
             "after": "<p>You did not choose a size or a place for the words. The placeholder did that for you. If you leave one empty, its grey words do not show in the slide show.</p>",
             "powerpoint": TYPE, "cheat": [{"code": "Click to add title", "say": "A placeholder. Click it, then type"}]},
            {"type": "quiz", "ask": "What should you do with the words Click to add title?",
             "options": ["Click them and type your title", "Delete them with Backspace first", "Leave them for the audience to click", "Type your title under them"],
             "answer": 0, "explain": "Click the box and type. The grey words go away by themselves."},
            {"type": "learn", "title": "Undo and Redo",
             "html": "<p>Everyone makes mistakes. <strong>Undo</strong> takes a step back, and <strong>Redo</strong> puts back what you just undid.</p><!--term-->"
                     "<p>Try it: click at the end of <strong>Dogs</strong>, press <kbd>Enter</kbd> and type another animal. Then press <kbd>Ctrl</kbd> + <kbd>Z</kbd>, and after that <kbd>Ctrl</kbd> + <kbd>Y</kbd>. You can also use the <strong>Undo</strong> and <strong>Redo</strong> buttons.</p>",
             "terms": [term("Undo")], "image": img("undo-and-redo-slides"), "deck": deck(slide("Pets", "Cats", "Dogs"), tools=[]),
             "after": "<p>On these slides, Undo takes back your typing one word at a time. PowerPoint may take back more words in one step.</p>",
             "powerpoint": UNDO, "cheat": [{"code": "Ctrl + Z", "say": "Undo: takes back the last thing you did (Mac: Command + Z)"}, {"code": "Ctrl + Y", "say": "Redo: puts back what you undid (Mac: Command + Y)"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Your slide has the points Red and Blue. You add Green. You press Ctrl + Z once, and then Ctrl + Y once. Which points are on the slide?",
             "options": ["Red, Blue and Green", "Red and Blue", "Only Green", "No points at all"],
             "answer": 0, "explain": "Ctrl + Z took Green away. Ctrl + Y put it back, so all three points are there."},
            {"type": "fill", "ask": "Complete the sentences about typing on a slide.",
             "code": ["Click a [[placeholder]], then", "type your words.", "Press Ctrl + [[Z]] to undo."],
             "extra": ["thumbnail", "M"],
             "explain": "A placeholder is a box that is ready for your words. Ctrl + Z takes back the last thing you did."},
            {"type": "code", "title": "Find the mistake: the title in the wrong box",
             "html": "<p>Someone typed the title in the box for the points and left the title box empty. PowerPoint does not know this slide has a title.</p>"
                     "<ul><li>Type <strong>Rules for the pool</strong> in the title box.</li><li>Delete that line from the points.</li></ul>",
             "deck": deck(slide("", "Rules for the pool", "Walk, do not run", "Shower first"), tools=[]),
             "hint": "Type the title first. Then click at the end of the first point and press Backspace until the line has gone. If an empty line is left, press Delete.",
             "checks": [chk("text", "The title box says Rules for the pool", "The title should be: Rules for the pool. It is {got}.", slide=1, box="title", is_="Rules for the pool"),
                        chk("text", "The first point is Walk, do not run", "The first point should be: Walk, do not run. It is {got}.", slide=1, box="body", line=1, is_="Walk, do not run"),
                        chk("lines", "There are two points", "The slide should have two points. It has {got}.", slide=1, box="body", is_=2)],
             "solution": ["Slide 1", "Title: Rules for the pool", "- Walk, do not run", "- Shower first"]},
            {"type": "code", "title": "Your turn: make a title slide",
             "html": "<p>Make the first slide of a talk about recycling.</p><ul><li>Title: <strong>Why We Recycle</strong></li><li>Subtitle: <strong>By the Green Team</strong></li></ul>",
             "deck": deck(first(), tools=[]),
             "hint": "Click the top box and type the title. Then click the lower box and type the subtitle. Did something go wrong? Press Ctrl + Z.",
             "checks": [chk("text", "The title is Why We Recycle", "The title should be: Why We Recycle. It is {got}.", slide=1, box="title", is_="Why We Recycle"),
                        chk("text", "The subtitle is By the Green Team", "The subtitle should be: By the Green Team. It is {got}.", slide=1, box="subtitle", is_="By the Green Team")],
             "solution": ["Slide 1", "Title: Why We Recycle", "Subtitle: By the Green Team"]},
        ]})

    # ---------- Lesson 4 ----------
    tea = [first("How to Make Tea", "By Noor"), slide("What you need", "A cup", "A tea bag", "Hot water")]
    out.append({
        "id": "adding-slides", "title": "Adding Slides and Moving Between Them",
        "summary": "Add a new slide in the right place and go from slide to slide with the mouse or the keyboard.",
        "steps": [
            {"type": "learn", "title": "A new slide for each idea",
             "html": "<p>When you start a new idea, start a new slide. Press <kbd>Ctrl</kbd> + <kbd>M</kbd> or click <strong>New Slide</strong>.</p>"
                     "<p>The new slide goes <strong>after</strong> the slide that is open.</p>"
                     "<p>Try it: open slide 2, add a slide and type <strong>What to do</strong> in its title.</p>",
             "image": img("where-a-new-slide-goes"), "deck": deck(*tea, tools=["new"]),
             "after": "<p>The new slide has a box for a title and a box for points. In Section 2 you will choose other kinds of slide. Press <kbd>Ctrl</kbd> + <kbd>Z</kbd> to take a new slide away again.</p>",
             "powerpoint": ADD, "cheat": [{"code": "Ctrl + M", "say": "New slide, after the one that is open (Mac: Command + Shift + N)"}]},
            {"type": "quiz", "ask": "You have 5 slides and slide 2 is open. You press Ctrl + M. Where does the new slide go?",
             "options": ["It becomes slide 3", "It becomes slide 6", "It becomes slide 1", "It takes the place of slide 2"],
             "answer": 0, "explain": "A new slide goes after the slide that is open. So it is slide 3, and the old slide 3 becomes slide 4."},
            {"type": "learn", "title": "Move from slide to slide",
             "html": "<p>There are two ways to go to another slide:</p><ul><li>Click its thumbnail.</li><li>Click the slide, then press <kbd>Page Down</kbd> for the next slide or <kbd>Page Up</kbd> for the one before.</li></ul>"
                     "<p>Try both ways here.</p>",
             "deck": deck(*tea, slide("What to do", "Pour the water", "Wait three minutes"), slide("Enjoy!", "Add milk if you like it"), tools=["new"]),
             "after": "<p>Look at the slide number at the bottom. It tells you where you are.</p>",
             "powerpoint": MOVE, "cheat": [{"code": "Page Down", "say": "Next slide"}, {"code": "Page Up", "say": "The slide before"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 1 of this presentation is open. You press Ctrl + M and type Meet the band as the title. What is the order of the slides now?",
             "deck": deck(first("Our Band", "By Ivo"), slide("Come and listen", "Friday at six")),
             "options": ["Our Band, Meet the band, Come and listen", "Our Band, Come and listen, Meet the band", "Meet the band, Our Band, Come and listen", "Meet the band, Come and listen"],
             "answer": 0, "explain": "Slide 1 was open, so the new slide goes after it. Come and listen moves down to slide 3."},
            {"type": "fill", "ask": "Complete the sentences about slides.",
             "code": ["Press Ctrl + [[M]] to add", "a new slide.", "Click a [[thumbnail]] to go", "to a slide."],
             "extra": ["S", "placeholder"],
             "explain": "Ctrl + M adds a slide after the one that is open. A thumbnail takes you to its slide."},
            {"type": "code", "title": "Find the mistake: two ideas on one slide",
             "html": "<p>This slide has two ideas on it: what rabbits eat, and where they sleep. Give the second idea its own slide.</p>"
                     "<ul><li>Delete the last two lines on slide 2.</li><li>Add a slide after it with the title <strong>Where they sleep</strong> and the point <strong>In a warm hutch</strong>.</li></ul>",
             "deck": deck(first("My Rabbits", "By Zara", lock=True), slide("What they eat", "Hay", "Fresh leaves", "Where they sleep", "In a warm hutch"), tools=["new"]),
             "hint": "Open slide 2. Click at the end of the last line and press Backspace until only Hay and Fresh leaves are left. Then press Ctrl + M and type on the new slide.",
             "checks": [chk("lines", "Slide 2 has only two points", "Slide 2 should have two points: Hay and Fresh leaves. It has {got}.", slide=2, box="body", is_=2),
                        chk("text", "Fresh leaves is still on slide 2", "The second point on slide 2 should be Fresh leaves. It is {got}.", slide=2, box="body", line=2, is_="Fresh leaves"),
                        chk("text", "Slide 3 has the title Where they sleep", "The title of slide 3 should be: Where they sleep. It is {got}.", slide=3, box="title", is_="Where they sleep"),
                        chk("text", "Slide 3 has the point In a warm hutch", "The point on slide 3 should be: In a warm hutch. It is {got}.", slide=3, box="body", is_="In a warm hutch")],
             "solution": ["Slide 1", "Title: My Rabbits", "Subtitle: By Zara", "Slide 2", "Title: What they eat", "- Hay", "- Fresh leaves", "Slide 3", "Title: Where they sleep", "- In a warm hutch"]},
            {"type": "code", "title": "Your turn: a slide in the middle",
             "html": "<p>This talk goes from the start to the end with nothing in the middle. Add a slide <strong>between</strong> the two slides.</p>"
                     "<ul><li>Title: <strong>What to wear</strong></li><li>First point: <strong>Strong shoes</strong></li><li>Second point: <strong>A warm coat</strong></li></ul>",
             "deck": deck(first("Winter Walk", "By Ken", lock=True), slide("See you there!", "Meet at the gate at two", lock=True), tools=["new"]),
             "hint": "Slide 1 must be open before you add the slide. If the new slide is in the wrong place, press Ctrl + Z and try again.",
             "checks": [chk("slides", "There are three slides", "Your presentation has {got} slides. It should have three.", is_=3),
                        chk("text", "Slide 2 has the title What to wear", "The title of slide 2 should be: What to wear. It is {got}.", slide=2, box="title", is_="What to wear"),
                        chk("text", "The first point is Strong shoes", "The first point on slide 2 should be: Strong shoes. It is {got}.", slide=2, box="body", line=1, is_="Strong shoes"),
                        chk("text", "The second point is A warm coat", "The second point on slide 2 should be: A warm coat. It is {got}.", slide=2, box="body", line=2, is_="A warm coat"),
                        chk("text", "See you there! is the last slide", "The title of slide 3 should be: See you there! It is {got}.", slide=3, box="title", is_="See you there!")],
             "solution": ["Slide 1", "Title: Winter Walk", "Subtitle: By Ken", "Slide 2", "Title: What to wear", "- Strong shoes", "- A warm coat", "Slide 3", "Title: See you there!", "- Meet at the gate at two"]},
        ]})

    # ---------- Lesson 5 ----------
    film = [first("Film Club", "By Ana"), slide("When we meet", "Every Friday", "After school"), slide("What we watch", "Funny films", "Old films"), slide("Join us!", "Room 12")]
    out.append({
        "id": "running-the-slide-show", "title": "Running the Slide Show",
        "summary": "Show your slides on the full screen, go forward and back, and end the show.",
        "steps": [
            {"type": "learn", "title": "Fill the screen",
             "html": "<p>Your audience should not see the ribbon and the thumbnails. In a <strong>slide show</strong>, only the slide is on the screen.</p><!--term-->"
                     "<p>Try it: click the slide, then press <kbd>F5</kbd> or click <strong>From Beginning</strong>. Go to the next slide with a click, the <kbd>Right arrow</kbd> or the space bar. Press <kbd>Esc</kbd> to end the show.</p>",
             "terms": [term("Slide show")], "image": img("slide-show"), "deck": deck(*film),
             "after": "<p>After the last slide, the screen goes black. One more click ends the show.</p><p>In a web browser, <kbd>F5</kbd> normally loads the page again. It starts the show here only after you click the slide. The button always works.</p>",
             "powerpoint": RUN,
             "cheat": [{"code": "F5", "say": "Starts the show from the first slide (Mac: Command + Shift + Return)"}, {"code": "Right arrow", "say": "Next slide in the show"}, {"code": "Left arrow", "say": "Back one slide in the show"}, {"code": "Esc", "say": "Ends the show"}]},
            {"type": "quiz", "ask": "In the slide show, which key goes back to the slide before?",
             "options": ["Left arrow", "Right arrow", "Space bar", "F5"],
             "answer": 0, "explain": "The Left arrow goes back. The Right arrow and the space bar go forward."},
            {"type": "learn", "title": "Start from the slide that is open",
             "html": "<p>You have just changed slide 3 and want to see it on the full screen. You do not need to start at slide 1.</p>"
                     "<p>Press <kbd>Shift</kbd> + <kbd>F5</kbd> or click <strong>From Current Slide</strong>.</p>"
                     "<p>Try it: open slide 3, then start the show from there.</p>",
             "deck": deck(*film),
             "after": "<p>For the real talk, start from the first slide. Run the whole show at least once before the day, so you know that it works.</p>",
             "powerpoint": HERE, "cheat": [{"code": "Shift + F5", "say": "Starts the show from the slide that is open (Mac: Command + Return)"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "This presentation has four slides, and slide 4 is open. You press F5. What does the audience see first?",
             "deck": deck(*film),
             "options": ["Film Club", "Join us!", "A black screen", "When we meet"],
             "answer": 0, "explain": "F5 always starts from the first slide, Film Club. Shift + F5 starts from the slide that is open."},
            {"type": "fill", "ask": "Complete the sentences about the slide show.",
             "code": ["[[F5]] starts the show from", "the first slide.", "[[Esc]] ends the show."],
             "extra": ["Ctrl + M", "Enter"],
             "explain": "F5 starts from the beginning. Esc takes you back to your slides."},
            {"type": "code", "title": "Find the mistake: an empty slide in the show",
             "html": "<p>Someone added a slide and forgot about it. In the show, the audience would look at an empty white screen.</p>"
                     "<ul><li>Run the slide show and find the empty slide.</li><li>Give it the title <strong>What we play</strong> and the point <strong>Football and chess</strong>.</li><li>Run the show again from slide 1 to the last slide.</li></ul>",
             "deck": deck(first("Games Club", "By Tim", lock=True), slide("Who can come", "Everyone in Class 7", lock=True), slide(), slide("Join us!", "Mondays at three", lock=True)),
             "hint": "The empty slide is slide 3. Type on it, then click From Beginning. Click Next until you have seen the last slide.",
             "checks": [chk("no_empty", "No slide is empty", "There is nothing on slide {got}. Type its title and its point."),
                        chk("text", "Slide 3 has the title What we play", "The title of slide 3 should be: What we play. It is {got}.", slide=3, box="title", is_="What we play"),
                        chk("text", "Slide 3 has the point Football and chess", "The point on slide 3 should be: Football and chess. It is {got}.", slide=3, box="body", is_="Football and chess"), SHOW],
             "solution": ["Slide 1", "Title: Games Club", "Subtitle: By Tim", "Slide 2", "Title: Who can come", "- Everyone in Class 7", "Slide 3", "Title: What we play", "- Football and chess", "Slide 4", "Title: Join us!", "- Mondays at three",
                          "[Run the slide show from slide 1]"]},
            {"type": "code", "title": "Your turn: finish it, then show it",
             "html": "<p>Finish this talk about a class pet.</p><ul><li>Add a slide at the <strong>end</strong> with the title <strong>Thank you</strong> and the point <strong>Any questions?</strong></li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li></ul>",
             "deck": deck(first("Our Class Hamster", "By Mia", lock=True), slide("What he likes", "Seeds", "Running in his wheel", lock=True)),
             "hint": "Open slide 2 before you add the new slide, so that it goes at the end. Run the show after that, not before.",
             "checks": [chk("slides", "There are three slides", "Your presentation has {got} slides. It should have three.", is_=3),
                        chk("text", "Slide 3 has the title Thank you", "The title of slide 3 should be: Thank you. It is {got}.", slide=3, box="title", is_="Thank you"),
                        chk("text", "Slide 3 has the point Any questions?", "The point on slide 3 should be: Any questions? It is {got}.", slide=3, box="body", is_=["Any questions?", "Any questions"]), SHOW],
             "solution": ["Slide 1", "Title: Our Class Hamster", "Subtitle: By Mia", "Slide 2", "Title: What he likes", "- Seeds", "- Running in his wheel", "Slide 3", "Title: Thank you", "- Any questions?", "[Run the slide show from slide 1]"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "saving-a-presentation", "title": "Saving a Presentation",
        "summary": "Save your slides with a clear name in the right folder, and find out what AutoSave does.",
        "steps": [
            {"type": "learn", "title": "A good name in the right folder",
             "html": "<p>Until you save, your slides can be lost if the computer turns off. Save early and save often.</p><p>The first time you save, PowerPoint asks two things:</p>"
                     "<ul><li><strong>File name:</strong> what is it called? Pick a name that says what is inside, such as garden-talk.</li><li><strong>Folder:</strong> where does it go? A folder keeps files that belong together.</li></ul>"
                     "<p>PowerPoint adds <strong>.pptx</strong> to the end of the name for you.</p><!--term-->",
             "terms": [term(".pptx")], "image": img("pptx-file-name"), "powerpoint": SAVE,
             "after": "<p>On Windows, a file name cannot have any of these: <code>\\ / : * ? \" &lt; &gt; |</code></p>",
             "cheat": [{"code": "Ctrl + S", "say": "Save (Mac: Command + S)"}, {"code": ".pptx", "say": "The ending of a PowerPoint file name"}]},
            {"type": "quiz", "ask": "Which is the best name for a talk about sharks?",
             "options": ["shark-talk", "Presentation1", "my slides", "new new final 2"],
             "answer": 0, "explain": "shark-talk says what is in the file, so you can find it next month. The other names could be anything."},
            {"type": "learn", "title": "AutoSave",
             "html": "<p>OneDrive is a place to keep your files online. When a PowerPoint file is kept there, <strong>AutoSave</strong> can save your changes for you every few seconds.</p><!--term-->"
                     "<p>Try it: click <strong>Save</strong>, type a file name and choose the OneDrive folder. Then change the title and look at the red bar at the top.</p>"
                     "<p>This Save box is for practice. It does not put a file on your device.</p>",
             "terms": [term("AutoSave")], "image": img("autosave-slides"),
             "deck": deck(first("Sharks", "By Leo"), save={"folders": ["Documents", "OneDrive - Schoolwork"], "name": "Presentation1"}),
             "after": "<p>Be careful: when AutoSave is on, your changes go into the file straight away. If you want to keep the old version, make a copy <strong>before</strong> you change it.</p>",
             "powerpoint": AUTO, "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Your presentation is on your computer, not in OneDrive. You press Ctrl + S, add one more slide, and then the power goes off. What is in the file you saved?",
             "options": ["Everything except the new slide", "Everything, with the new slide", "Only the new slide", "Nothing at all"],
             "answer": 0, "explain": "The file has everything up to the last time you saved. PowerPoint may be able to recover the new slide, but do not count on that."},
            {"type": "fill", "ask": "Complete the sentences about saving.",
             "code": ["Press Ctrl + [[S]] to save.", "A PowerPoint file name ends", "with [[.pptx]]"],
             "extra": ["M", ".docx"],
             "explain": "Ctrl + S saves. PowerPoint files end with .pptx. Files that end with .docx are Word files."},
            {"type": "code", "title": "Find the mistake: a file nobody can find",
             "html": "<p>This talk was saved as <strong>Presentation1</strong> in the <strong>Downloads</strong> folder. Next week, nobody will know what it is.</p>"
                     "<p>Click <strong>Save As</strong>. Call the file <strong>volcano-talk</strong> and save it in the <strong>Science</strong> folder.</p>",
             "deck": deck(first("Volcanoes", "By Rosa"), slide("What is a volcano?", "An opening in the ground", "Hot melted rock can come out"),
                          save={"folders": ["Documents", "Downloads", "Science"], "name": "Presentation1", "saved": {"name": "Presentation1", "folder": "Downloads"}}),
             "hint": "Click Save As, not Save. Change the file name, choose Science from the Folder list, then click Save.",
             "checks": [chk("saved", "The file is called volcano-talk", "The file should be called volcano-talk. Now it {got}.", name="volcano-talk"),
                        chk("saved", "It is in the Science folder", "The file should be in the Science folder. Now it {got}.", folder="Science")],
             "solution": ["Slide 1", "Title: Volcanoes", "Subtitle: By Rosa", "Slide 2", "Title: What is a volcano?", "- An opening in the ground", "- Hot melted rock can come out", "[Save as volcano-talk in Science]"]},
            {"type": "code", "title": "Your turn: change it, then save it",
             "html": "<p>Finish this title slide for the art club and save it.</p><ul><li>Type <strong>By Sofia</strong> in the subtitle box.</li><li>Save the presentation as <strong>art-club-talk</strong> in the <strong>Clubs</strong> folder.</li></ul>",
             "deck": deck(first("Join the Art Club"), save={"folders": ["Documents", "Homework", "Clubs"], "name": "Presentation1"}),
             "hint": "Type first. Then press Ctrl + S or click Save. If you change a slide after saving, save it again.",
             "checks": [chk("text", "The subtitle is By Sofia", "The subtitle should be: By Sofia. It is {got}.", slide=1, box="subtitle", is_="By Sofia"),
                        chk("saved", "The file is called art-club-talk, in the Clubs folder", "Save the presentation as art-club-talk in the Clubs folder. Now the file {got}.", name="art-club-talk", folder="Clubs")],
             "solution": ["Slide 1", "Title: Join the Art Club", "Subtitle: By Sofia", "[Save as art-club-talk in Clubs]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
        "summary": "Check what you know, then make a three-slide talk about your favourite hobby, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons. Now you can:</p><ul><li>say what slides are for and who the audience is</li><li>find the ribbon, the thumbnails, the slide and the notes pane</li>"
                     "<li>type in placeholders, and use Undo and Redo</li><li>add slides and move between them</li><li>run the slide show</li><li>save with a clear name in the right folder</li></ul>"
                     "<p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "What are the thumbnails for?",
             "options": ["Seeing all your slides and going to one of them", "Typing notes that help you speak", "Choosing a colour for the text", "Saving the file with a new name"],
             "answer": 0, "explain": "There is one thumbnail for each slide, in order. Click one to go to that slide."},
            {"type": "quiz", "ask": "Your slides should have every word that you are going to say.", "options": ["True", "False"], "answer": 1,
             "explain": "False. Slides help people follow your talk. You are the one who explains it."},
            {"type": "quiz", "ask": "Which box do you type in to help you remember what to say?",
             "options": ["The notes pane", "The title placeholder", "The file name box", "The ribbon"],
             "answer": 0, "explain": "The notes pane is under the slide. The audience does not see it in the slide show."},
            {"type": "quiz", "ask": "Slide 3 is open. You press Ctrl + M by accident. What is the quickest way to take the new slide away?",
             "options": ["Press Ctrl + Z", "Press Ctrl + M again", "Press F5", "Close PowerPoint"],
             "answer": 0, "explain": "Ctrl + Z undoes the last thing you did, so the new slide goes away."},
            {"type": "quiz", "ask": "You are giving your talk today. Which key starts the show from the first slide?",
             "options": ["F5", "Esc", "Page Down", "Ctrl + S"],
             "answer": 0, "explain": "F5 starts the show from the first slide. Shift + F5 starts it from the slide that is open."},
            {"type": "quiz", "ask": "A placeholder that you leave empty still shows its grey words to the audience in the slide show.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The words Click to add title are only there while you work on the slide."},
            {"type": "quiz", "ask": "What does the ending .pptx tell you about a file?",
             "options": ["It is a PowerPoint presentation", "It is a Word document", "It is a picture", "It is kept online"],
             "answer": 0, "explain": ".pptx is the ending of a normal PowerPoint file name."},
            {"type": "fill", "ask": "Complete the sentences about giving a talk.",
             "code": ["The [[title slide]] says what", "the talk is about.", "Press [[Esc]] to end the show."],
             "extra": ["notes pane", "F5"],
             "explain": "The title slide is the first slide. Esc ends the slide show."},
            {"type": "code", "project": True, "title": "Project: My favourite hobby",
             "html": "<p>Make a talk with three slides about something you love to do. The words on slides 2 and 3 are your choice.</p>"
                     "<ol><li><strong>Slide 1:</strong> the title has a typing slip. Change <strong>favourit</strong> to <strong>favourite</strong>. Then type your name in the subtitle box.</li>"
                     "<li><strong>Slide 2:</strong> add a slide with the title <strong>What I do</strong> and two or three short points.</li>"
                     "<li><strong>Slide 3:</strong> add a slide with the title <strong>Why I like it</strong> and two or three short points.</li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li><li>Save it as <strong>my-hobby</strong> in the <strong>Talks</strong> folder.</li></ol>",
             "deck": deck(first("My favourit hobby"), save={"folders": ["Documents", "Homework", "Talks"], "name": "Presentation1"}),
             "hint": "Click just after the t in favourit and type e. Press Ctrl + M for each new slide. Save last: if you change a slide after saving, save it again.",
             "checks": [chk("text", "The title is My favourite hobby", "The title of slide 1 should be: My favourite hobby. It is {got}.", slide=1, box="title", is_=["My favourite hobby", "My favorite hobby"]),
                        chk("lines", "Your name is under the title", "The subtitle box on slide 1 is empty. Type your name there.", slide=1, box="subtitle", min=1),
                        chk("slides", "There are three slides", "Your presentation has {got} slide(s). It should have three.", is_=3),
                        chk("text", "Slide 2 has the title What I do", "The title of slide 2 should be: What I do. It is {got}.", slide=2, box="title", is_="What I do"),
                        chk("lines", "Slide 2 has two or three points", "Slide 2 should have two or three points. It has {got}. Press Enter after each point.", slide=2, box="body", min=2, max=3),
                        chk("text", "Slide 3 has the title Why I like it", "The title of slide 3 should be: Why I like it. It is {got}.", slide=3, box="title", is_="Why I like it"),
                        chk("lines", "Slide 3 has two or three points", "Slide 3 should have two or three points. It has {got}. Press Enter after each point.", slide=3, box="body", min=2, max=3),
                        SHOW,
                        chk("saved", "It is saved as my-hobby in the Talks folder", "Save the presentation as my-hobby in the Talks folder. Now the file {got}.", name="my-hobby", folder="Talks")],
             "solution": ["Slide 1", "Title: My favourite hobby", "Subtitle: By Sam", "Slide 2", "Title: What I do", "- I bake bread every Sunday", "- I try a new shape each week", "Slide 3", "Title: Why I like it", "- The kitchen smells great", "- I can share it with my family",
                          "[Run the slide show from slide 1]", "[Save as my-hobby in Talks]"]},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Open PowerPoint and do the same project in the real program. The practice file has the same unfinished title slide.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Fix <strong>favourit</strong> and type your name.</li><li>Add the slides <strong>What I do</strong> and <strong>Why I like it</strong>, with your own points.</li>"
                     "<li>Press <kbd>F5</kbd> and go through the whole show.</li>"
                     "<li>Save it with a new name, <strong>my-hobby</strong>, using <strong>File</strong> &gt; <strong>Save As</strong> (or <strong>Save a Copy</strong>).</li></ol>"
                     "<p>PowerPoint may open a pane with design ideas at the side. You can close it. You will learn about themes in Section 4.</p><p>Then open the model answer to compare. Your points will be different, and that is fine.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 1, 2, 0, 3]   # where the right answer goes (0 = A) in each question with four options, so no letter is favoured


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-1.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-1.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
