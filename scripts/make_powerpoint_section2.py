"""Builds content/powerpoint-course/section-2.json (PowerPoint Basic, Section 2 Working with Slides). Run: python3 scripts/make_powerpoint_section2.py
Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes2.py. Practice files: scripts/make_powerpoint_practice.py 2.

Checked on 22 Dec 2026 against Microsoft support: Apply a slide layout, What is a slide layout (Home > Layout), Add, rearrange, duplicate, and delete slides
(New Slide arrow, right-click > Duplicate Slide and Delete Slide, drag a thumbnail), Use keyboard shortcuts to create PowerPoint presentations (Ctrl + Up and Down
arrow, Ctrl + Shift + Up and Down arrow), Choose the right view for the task (View > Slide Sorter, View > Normal, buttons at the bottom right of the window).
Not found on a Microsoft page, so in claude/powerpoint-course-checks-for-mark.md: a box with words stays when the new layout has fewer boxes, and double-click in Slide Sorter."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Layout": "The way the placeholders are arranged on a slide.",
    "Title and Content": "A layout with a title and one big box under it. You will use this one most.",
    "Two Content": "A layout with a title and two boxes side by side. It is good for comparing two things.",
    "Section Header": "A layout that tells people a new part of the talk is starting.",
    "Title Only": "A layout with a title and an empty space under it, ready for a picture or a chart.",
    "Duplicate": "Makes a copy of a slide. The copy goes just after the first one.",
    "Delete": "Takes a slide out of your presentation.",
    "Drag": "Hold down the mouse button, move the mouse, then let go.",
    "Slide Sorter": "A view that shows all your slides at once as small pictures.",
    "Normal view": "The view with one big slide, where you type and make changes.",
    "Plan": "A short list of what each slide will be about. Write it before you make the slides.",
    "Introduction": "The start of a talk. It tells people what the talk is about.",
    "Conclusion": "The end of a talk. It reminds people of the main points.",
}
REM = {
    1: ["A layout decides where the placeholders go.", "Pick the one that fits what you want to show."],
    2: ["Click Home > Layout to change the layout of a slide.", "Your words stay on the slide."],
    3: ["Right-click a thumbnail to duplicate or delete its slide.", "Press Ctrl + Z if you delete the wrong one."],
    4: ["Drag a thumbnail up or down to move its slide.", "You can also click it and press Ctrl + Up arrow or Ctrl + Down arrow."],
    5: ["Use Slide Sorter to check the order of your whole talk.", "Double-click a slide to open it in Normal view."],
    6: ["Put one idea on each slide.", "Give every talk a start, a middle and an end."],
}

# "In PowerPoint" boxes
NEWAS = {"path": "Home > New Slide (the small arrow)", "note": "Click the arrow on the New Slide button, not the picture on it. Then click the layout you want. "
         "PowerPoint has more layouts than the five here, such as Comparison and Blank. A Blank slide has no title box, so use it only when you really need it."}
LAYOUT = {"path": "Home > Layout", "note": "Click the thumbnail of the slide first, so that you change the right one."}
DUP = {"mouse": "right-click the thumbnail, then click <strong>Duplicate Slide</strong>.", "note": "On a Mac, hold <kbd>Control</kbd> and click if your mouse has only one button."}
DEL = {"mouse": "right-click the thumbnail, then click <strong>Delete Slide</strong>.", "note": "To delete more than one slide, hold <kbd>Ctrl</kbd> and click each thumbnail. Then right-click one of them."}
MOVE = {"mouse": "drag the thumbnail to its new place.", "win": "Ctrl + Up arrow (or Ctrl + Down arrow)", "note": "Click the thumbnail before you use the keys. If the cursor is in some text, the keys do not move the slide."}
SORTER = {"path": "View > Slide Sorter", "note": "To go back, click <strong>View</strong>, then <strong>Normal</strong>. There are also small buttons for the views at the bottom right of the window."}


def term(word):
    return {"word": word, "say": T[word]}


def two(title="", left=(), right=(), **kw):   # a Two Content slide
    return {"layout": "two", "title": title, "body": list(left), "body2": list(right), **kw}


def header(title="", text="", **kw):   # a Section Header
    return {"layout": "section", "title": title, "body": text, **kw}


def only(title="", **kw):
    return {"layout": "only", "title": title, **kw}


def txt(n, box, words, label=None, where=None, **kw):   # a text check, with its usual sentence
    name = {"title": "title", "subtitle": "subtitle", "body": "box under the title", "body2": "right box"}[box]
    where = where or name
    return chk("text", label or f"Slide {n}: the {where} says {words}", f"On slide {n}, the {where} should say: {words}. It is {{got}}.", slide=n, box=box, is_=words, **kw)


def order(*titles, label="The slides are in the right order", **kw):
    return chk("order", label, "The order is not right yet. {got}.", is_=list(titles), **kw)


def lines(slides, *done):   # a finished presentation as solution lines
    out = []
    for n, s in enumerate(slides, 1):
        out += [f"Slide {n}"]
        if s["layout"] in ("two", "section", "only"):
            out.append("Layout: " + {"two": "Two Content", "section": "Section Header", "only": "Title Only"}[s["layout"]])
        elif s["layout"] == "content":
            out.append("Layout: Title and Content")
        out.append("Title: " + s["title"])
        if s.get("subtitle"):
            out.append("Subtitle: " + s["subtitle"])
        if s["layout"] == "section":
            out += ["Text: " + s["body"]] if s["body"] else []
        else:
            out += ["- " + x for x in s.get("body", [])]
        if s.get("body2"):
            out += ["Right box:"] + ["- " + x for x in s["body2"]]
    return out + list(done)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "slide-layouts", "title": "Slide Layouts",
        "summary": "Meet five slide layouts, find out what each one is for, and add a new slide with the layout you want.",
        "steps": [
            {"type": "learn", "title": "Boxes in the right places",
             "html": "<p>In Section 1, each new slide had a title and one big box. That is only one way to set out a slide.</p>"
                     "<p>A <strong>layout</strong> tells PowerPoint which boxes a slide has and where they go.</p><!--term-->"
                     "<p>The layout you know already is <strong>Title and Content</strong>. The first slide of a talk has the layout <strong>Title Slide</strong>.</p><!--term-->",
             "terms": [term("Layout"), term("Title and Content")], "image": img("slide-layouts"),
             "after": "<p>You do not have to learn all the names today. Look at the shapes: how many boxes are there, and where are they?</p>",
             "cheat": [{"code": "Layout", "say": "Which boxes a slide has, and where they go"}, {"code": "Title and Content", "say": "A title and one big box"}]},
            {"type": "quiz", "ask": "What does a layout decide?",
             "options": ["Where the boxes go on a slide", "How many slides you have", "What the file is called", "How fast the slide show runs"],
             "answer": 0, "explain": "A layout is about the boxes: which ones a slide has, and where they are."},
            {"type": "learn", "title": "Two boxes to compare two things",
             "html": "<p>Do you want to compare a bus and a bike? One long list is hard to follow. Two short lists, side by side, are easy.</p>"
                     "<p>The layout <strong>Two Content</strong> has a box on the left and a box on the right.</p><!--term-->"
                     "<p>Try it: click the small arrow next to <strong>New Slide</strong> and choose <strong>Two Content</strong>. Then type in both boxes.</p>",
             "terms": [term("Two Content")],
             "deck": deck(first("Getting to School", "By Mina"), two("Bus or bike?", ["Dry in the rain", "You can read a book"], ["You keep fit", "No waiting"]), tools=["new", "layout"], at=2),
             "after": "<p>If you click <strong>New Slide</strong> itself, the new slide has the same layout as the slide that is open. After a Title Slide, you get Title and Content.</p>",
             "powerpoint": NEWAS, "cheat": [{"code": "New Slide arrow", "say": "Add a slide and choose its layout"}, {"code": "Two Content", "say": "A title and two boxes, side by side"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "This slide is open. You click New Slide, but not its arrow. What does the new slide look like?",
             "deck": deck(two("Town or village?", ["More shops"], ["Less noise"])),
             "options": ["A title and two boxes side by side", "A title and one big box", "A title in the middle, with a small box under it", "No boxes at all"],
             "answer": 0, "explain": "The new slide has the same layout as the slide that is open. This one is Two Content."},
            {"type": "fill", "ask": "Complete the sentences about layouts.",
             "code": ["To compare two things, use", "[[Two Content]].", "For a title and one big box,", "use [[Title and Content]]."],
             "extra": ["Title Slide", "Slide show"],
             "explain": "Two Content has two boxes side by side. Title and Content has one."},
            {"type": "code", "title": "Find the mistake: a point on the wrong side",
             "html": "<p>The left box is about <strong>summer</strong> and the right box is about <strong>winter</strong>. One point is on the wrong side.</p>"
                     "<ul><li>Delete <strong>Snow</strong> from the left box.</li><li>Type <strong>Snow</strong> as the second point in the right box.</li></ul>",
             "deck": deck(two("Summer and winter", ["Long days", "Snow"], ["Long nights"], lock=["title"]), tools=[]),
             "hint": "Click after the w in Snow and press Backspace until the line has gone. Then click at the end of Long nights, press Enter and type Snow.",
             "checks": [chk("lines", "The left box has one point", "The left box should have only one point: Long days. It has {got}.", slide=1, box="body", is_=1),
                        txt(1, "body", "Long days", "Long days is still on the left", "left box"),
                        chk("text", "Snow is the second point on the right", "The second point in the right box should be Snow. It is {got}.", slide=1, box="body2", line=2, is_="Snow"),
                        chk("text", "Long nights is still on the right", "The first point in the right box should be Long nights. It is {got}.", slide=1, box="body2", line=1, is_="Long nights")],
             "solution": lines([two("Summer and winter", ["Long days"], ["Long nights", "Snow"])])},
            {"type": "code", "title": "Your turn: tea or juice?",
             "html": "<p>Add a slide to this talk that compares two drinks.</p><ul><li>Add slide 2 with the layout <strong>Two Content</strong>.</li><li>Title: <strong>Tea or juice?</strong></li>"
                     "<li>Left box: <strong>Tea is hot</strong></li><li>Right box: <strong>Juice is sweet</strong></li></ul>",
             "deck": deck(first("Drinks for the Party", "By Omar", lock=True), tools=["new", "layout"]),
             "hint": "Click the small arrow beside New Slide, then click Two Content. If the new slide has the wrong layout, press Ctrl + Z and try again.",
             "checks": [chk("slides", "There are two slides", "Your presentation should have two slides. It has {got}.", is_=2),
                        chk("layout", "Slide 2 has the layout Two Content", "Slide 2 should have the layout Two Content. It has {got}.", slide=2, is_="two"),
                        txt(2, "title", "Tea or juice?"), txt(2, "body", "Tea is hot", where="left box"), txt(2, "body2", "Juice is sweet")],
             "solution": lines([first("Drinks for the Party", "By Omar"), two("Tea or juice?", ["Tea is hot"], ["Juice is sweet"])])},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "changing-the-layout", "title": "Changing the Layout of a Slide",
        "summary": "Give a finished slide another layout without typing it again, and meet Section Header and Title Only.",
        "steps": [
            {"type": "learn", "title": "You can change your mind",
             "html": "<p>You have typed a slide, and now you see that it needs two boxes. Do not start again. Click <strong>Layout</strong> and choose another one.</p>"
                     "<p>Try it: change slide 1 to <strong>Two Content</strong>. The points about cats stay. Then type a point about dogs in the new box.</p>",
             "image": img("change-the-layout"), "deck": deck(slide("Cats or dogs?", "Quiet cats", "Clean cats"), tools=["layout"]),
             "after": "<p>You can go through all five layouts. Your title is always there.</p>",
             "powerpoint": LAYOUT, "cheat": [{"code": "Home > Layout", "say": "Give this slide another layout"}]},
            {"type": "quiz", "ask": "You change a slide from Title and Content to Two Content. What happens to the points you typed?",
             "options": ["They stay on the slide", "They are deleted", "They move to a new slide", "They go into the notes"],
             "answer": 0, "explain": "Your words stay. The slide gets one more box, and it is empty."},
            {"type": "learn", "title": "Two more layouts",
             "html": "<p>A long talk can have parts, like the chapters of a book. A <strong>Section Header</strong> slide has large words that say which part comes next.</p><!--term-->"
                     "<p><strong>Title Only</strong> has just a title. Use it when a picture or a chart will fill the rest of the slide.</p><!--term-->"
                     "<p>Try it: look at the slides here. Then change slide 2 to <strong>Title and Content</strong> and see what happens.</p>",
             "terms": [term("Section Header"), term("Title Only")],
             "deck": deck(first("Our Town", "By Class 7"), header("Part 1: Long ago", "How the town began"), slide("The first houses", "Made of wood", "Close to the river"), only("A map of the old town"), tools=["layout"], at=2),
             "powerpoint": {"path": "Home > Layout > Section Header"},
             "cheat": [{"code": "Section Header", "say": "Starts a new part of the talk"}, {"code": "Title Only", "say": "A title, and space for a picture or a chart"}]},
            {"type": "learn", "title": "What if the new layout has fewer boxes?",
             "html": "<p>Two Content has two boxes. Title Only has none under the title. Are your words lost?</p><p>No. A box with words <strong>stays on the slide</strong>. An empty box goes away.</p>"
                     "<p>Try it: change this slide to <strong>Title Only</strong>.</p>",
             "image": img("a-box-that-stays"), "deck": deck(two("Tea or juice?", ["Hot"], ["Cold"]), tools=["layout"]),
             "after": "<p>This keeps your work safe. But a box that stays can sit on top of another one. If that happens, choose a layout with more boxes, or delete the words you do not need before you change the layout.</p>",
             "powerpoint": LAYOUT, "cheat": [{"code": "Fewer boxes", "say": "A box with words stays on the slide"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You give this slide the layout Two Content. What is in the box on the right?",
             "deck": deck(slide("My two pets", "Coco is a rabbit", "Rex is a dog")),
             "options": ["Nothing yet", "Rex is a dog", "Coco is a rabbit", "My two pets"],
             "answer": 0, "explain": "All the points stay together in the left box. PowerPoint does not share them out for you. You type in the right box, or move a point there."},
            {"type": "fill", "ask": "Complete the sentences about changing a layout.",
             "code": ["Click Home, then [[Layout]].", "To start a new part, choose", "[[Section Header]]."],
             "extra": ["New Slide", "Title Only"],
             "explain": "Layout is on the Home tab. A Section Header tells people that a new part is starting."},
            {"type": "code", "title": "Find the mistake: the wrong layout",
             "html": "<p>Slide 2 has the layout <strong>Title Slide</strong>, so its points look like a line under a title. Slide 2 is not the first slide of the talk.</p>"
                     "<p>Give slide 2 the layout <strong>Title and Content</strong>. You do not need to type anything.</p>",
             "deck": deck(first("Beach Clean-Up", "By Lin", lock=True), first("What to bring", "Gloves\nA big bag\nA hat", lock=True), slide("Where to meet", "At the red boat", lock=True), tools=["layout"]),
             "hint": "Click the thumbnail of slide 2 first. Then click Layout and choose Title and Content.",
             "checks": [chk("layout", "Slide 2 has the layout Title and Content", "Slide 2 should have the layout Title and Content. It has {got}.", slide=2, is_="content"),
                        chk("layout", "Slide 1 still has the layout Title Slide", "Slide 1 should keep the layout Title Slide. It has {got}. Press Ctrl + Z.", slide=1, is_="title"),
                        chk("layout", "Slide 3 still has the layout Title and Content", "Slide 3 should keep the layout Title and Content. It has {got}. Press Ctrl + Z.", slide=3, is_="content")],
             "solution": lines([first("Beach Clean-Up", "By Lin"), slide("What to bring", "Gloves", "A big bag", "A hat"), slide("Where to meet", "At the red boat")])},
            {"type": "code", "title": "Your turn: two layouts to change",
             "html": "<p>Make this talk about a school play easier to follow.</p><ul><li>Give slide 2 the layout <strong>Section Header</strong>. It starts part 1 of the talk.</li>"
                     "<li>Give slide 3 the layout <strong>Two Content</strong>. Then type <strong>Paint the sets</strong> in the right box.</li></ul>",
             "deck": deck(first("The School Play", "By Ines", lock=True), slide("Part 1: Getting ready", lock=["title"]), slide("Actors or helpers?", "Learn your lines", lock=True), tools=["layout"]),
             "hint": "Open slide 2 and click Layout. Then open slide 3 and click Layout again. The right box is empty until you type in it.",
             "checks": [chk("layout", "Slide 2 has the layout Section Header", "Slide 2 should have the layout Section Header. It has {got}.", slide=2, is_="section"),
                        chk("layout", "Slide 3 has the layout Two Content", "Slide 3 should have the layout Two Content. It has {got}.", slide=3, is_="two"),
                        txt(3, "body2", "Paint the sets")],
             "solution": lines([first("The School Play", "By Ines"), header("Part 1: Getting ready"), two("Actors or helpers?", ["Learn your lines"], ["Paint the sets"])])},
        ]})

    # ---------- Lesson 3 ----------
    club = [first("After-School Clubs", "By Tom"), slide("Chess club", "Room 4", "Mondays"), slide("Come along!", "All clubs are free")]
    out.append({
        "id": "duplicating-and-deleting-slides", "title": "Duplicating and Deleting Slides",
        "summary": "Copy a slide to save time, take out a slide you do not need, and get it back if you change your mind.",
        "steps": [
            {"type": "learn", "title": "Copy a slide to save time",
             "html": "<p>You have a good slide about the chess club. The slide about the art club will look the same, with other words. So <strong>duplicate</strong> it and change the words in the copy.</p><!--term-->"
                     "<p>Try it: <strong>right-click</strong> the thumbnail of slide 2. That means pressing the right mouse button. Click <strong>Duplicate Slide</strong>, then change the copy to <strong>Art club</strong>.</p>"
                     "<p>On a phone or tablet, use the <strong>Duplicate</strong> button above the slides.</p>",
             "terms": [term("Duplicate")], "deck": deck(*club, tools=["duplicate"], at=2),
             "after": "<p>The copy is a slide of its own. When you change it, the first slide stays as it was.</p>",
             "powerpoint": DUP, "cheat": [{"code": "Duplicate Slide", "say": "Right-click a thumbnail to copy its slide"}]},
            {"type": "quiz", "ask": "Slide 2 of 5 is open and you duplicate it. Where is the copy?",
             "options": ["It is slide 3", "It is slide 6", "It is slide 1", "It is in a new file"],
             "answer": 0, "explain": "The copy goes just after the first one. The slides under it all move down by one."},
            {"type": "learn", "title": "Take a slide out",
             "html": "<p>A slide that does not help your audience only makes the talk longer. You can <strong>delete</strong> it.</p><!--term-->"
                     "<p>Try it: right-click slide 3, then click <strong>Delete Slide</strong>. Press <kbd>Ctrl</kbd> + <kbd>Z</kbd> to bring it back.</p>",
             "terms": [term("Delete")], "image": img("duplicate-and-delete"),
             "deck": deck(first("My Kite", "By Aya"), slide("How I made it", "Paper", "Two sticks", "String"), slide("My lunch today", "Rice", "An apple"), slide("Where I fly it", "On the hill"), tools=["duplicate", "delete"], at=3),
             "after": "<p>Look at the slide numbers when a slide goes. The slides after it move up, so slide 4 becomes slide 3.</p>",
             "powerpoint": DEL, "cheat": [{"code": "Delete Slide", "say": "Right-click a thumbnail to take its slide out"}, {"code": "Ctrl + Z", "say": "Brings back a slide you deleted"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You delete slide 2 of this presentation. Then you press Ctrl + Z. How many slides are there?",
             "deck": deck(first("Snails", "By Jon"), slide("What they eat", "Leaves"), slide("How they move", "On one foot")),
             "options": ["3", "2", "4", "1"],
             "answer": 0, "explain": "After you delete one, there are two. Undo brings it back, so there are three again."},
            {"type": "fill", "ask": "Complete the sentences about copying and deleting.",
             "code": ["[[Duplicate]] copies a slide.", "[[Delete]] takes it out.", "Ctrl + [[Z]] brings it back."],
             "extra": ["Layout", "M"],
             "explain": "Duplicate makes a copy. Delete takes a slide out, and Undo brings it back."},
            {"type": "code", "title": "Find the mistake: the same slide twice",
             "html": "<p>Run through the slides. One of them is there <strong>twice</strong>, so the audience would hear the same thing two times.</p><p>Delete one of the two. There should be four slides left.</p>",
             "deck": deck(first("How We Make Honey Cakes", "By Dara"), slide("What we need", "Honey", "Flour", "Eggs"), slide("Mix and bake", "Mix it well", "Bake until it is gold"), slide("What we need", "Honey", "Flour", "Eggs"), slide("Try one!", "Free after the talk"), tools=["duplicate", "delete"]),
             "hint": "Look for two slides with the same title. The one in the wrong place comes after Mix and bake. Right-click its thumbnail, or open it and click Delete.",
             "checks": [chk("slides", "There are four slides", "There should be four slides. There are {got}.", is_=4),
                        order("How We Make Honey Cakes", "What we need", "Mix and bake", "Try one!", label="The four different slides are still there, in order")],
             "solution": lines([first("How We Make Honey Cakes", "By Dara"), slide("What we need", "Honey", "Flour", "Eggs"), slide("Mix and bake", "Mix it well", "Bake until it is gold"), slide("Try one!", "Free after the talk")])},
            {"type": "code", "title": "Your turn: copy, then change",
             "html": "<p>Make a slide for Tuesday from the slide for Monday.</p><ol><li>Duplicate slide 2.</li><li>On the copy, change the title to <strong>Tuesday lunch</strong>.</li><li>Change <strong>Soup</strong> to <strong>Pasta</strong>. Leave the other points as they are.</li></ol>",
             "deck": deck(first("School Lunches", "This week", lock=True), slide("Monday lunch", "Soup", "Fresh fruit", "Served at noon", lock=True), tools=["duplicate", "delete"]),
             "hint": "Open slide 2 before you duplicate it. The copy is slide 3. You can type on the copy, but the slides that came with the question are locked.",
             "checks": [chk("slides", "There are three slides", "There should be three slides. There are {got}.", is_=3),
                        txt(2, "title", "Monday lunch", "Slide 2 is still Monday lunch"), txt(3, "title", "Tuesday lunch", "Slide 3 is Tuesday lunch"),
                        chk("text", "The first point on slide 3 is Pasta", "The first point on slide 3 should be Pasta. It is {got}.", slide=3, box="body", line=1, is_="Pasta"),
                        chk("text", "The third point on slide 3 is still Served at noon", "The third point on slide 3 should be Served at noon. It is {got}. Duplicate the slide so that you do not have to type it.", slide=3, box="body", line=3, is_="Served at noon")],
             "solution": lines([first("School Lunches", "This week"), slide("Monday lunch", "Soup", "Fresh fruit", "Served at noon"), slide("Tuesday lunch", "Pasta", "Fresh fruit", "Served at noon")])},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "moving-a-slide", "title": "Moving a Slide",
        "summary": "Put your slides in a better order with the mouse, the keyboard or the Move buttons.",
        "steps": [
            {"type": "learn", "title": "Drag it to a new place",
             "html": "<p>You eat a cake after you bake it. So the slide <strong>Eat</strong> should come last. You can move it. There is no need to type it again.</p>"
                     "<p><strong>Drag</strong> its thumbnail to the new place.</p><!--term-->"
                     "<p>Try it: drag slide 1 to the end. A coloured line shows where the slide will go when you let go.</p>"
                     "<p>On a phone or tablet, open the slide and tap <strong>Move down</strong> or <strong>Move up</strong>.</p>",
             "terms": [term("Drag")], "image": img("move-a-slide"),
             "deck": deck(slide("Eat", "Cut a big slice"), slide("Mix", "Flour, eggs and sugar"), slide("Bake", "Thirty minutes"), tools=["move"]),
             "powerpoint": {k: v for k, v in MOVE.items() if k == "mouse"},
             "cheat": [{"code": "Drag a thumbnail", "say": "Moves its slide"}]},
            {"type": "quiz", "ask": "You drag slide 4 and let go between slide 1 and slide 2. What number does it have now?",
             "options": ["2", "1", "3", "4"],
             "answer": 0, "explain": "It comes just after slide 1, so it is slide 2. The old slides 2 and 3 move down."},
            {"type": "learn", "title": "Move it with the keys",
             "html": "<p>When a slide has to move only one or two places, the keys are quick and exact.</p><ul><li><kbd>Ctrl</kbd> + <kbd>Up arrow</kbd> moves the slide up one place.</li><li><kbd>Ctrl</kbd> + <kbd>Down arrow</kbd> moves it down one place.</li></ul>"
                     "<p>Try it: click the thumbnail of <strong>Breakfast</strong>, then press <kbd>Ctrl</kbd> + <kbd>Up arrow</kbd> until it is slide 2.</p>",
             "deck": deck(first("My Saturday", "By Nils"), slide("Lunch", "Noodles"), slide("Football", "With my cousins"), slide("Breakfast", "Eggs and toast"), tools=["move"], at=4),
             "after": "<p>Breakfast, lunch, football: now the talk goes from morning to afternoon. Slides that tell a story should follow the order in which things happened.</p>",
             "powerpoint": MOVE, "cheat": [{"code": "Ctrl + Up arrow", "say": "Moves the slide up one place"}, {"code": "Ctrl + Down arrow", "say": "Moves the slide down one place"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click the thumbnail of slide 1 and press Ctrl + Down arrow two times. What is the order now?",
             "deck": deck(slide("Red"), slide("Blue"), slide("Green")),
             "options": ["Blue, Green, Red", "Blue, Red, Green", "Green, Blue, Red", "Red, Blue, Green"],
             "answer": 0, "explain": "The first press puts Red after Blue. The second press puts Red after Green."},
            {"type": "fill", "ask": "Complete the sentences about moving slides.",
             "code": ["[[Drag]] a thumbnail to move", "its slide.", "Ctrl + [[Up arrow]] moves", "the slide up one place."],
             "extra": ["Double-click", "Page Up"],
             "explain": "Page Up only opens the slide before. With Ctrl and an arrow key, the slide itself moves."},
            {"type": "code", "title": "Find the mistake: too early",
             "html": "<p>This talk tells people how to grow a bean. One slide comes too early: you cannot water a seed before you plant it.</p><p>Move <strong>one</strong> slide so that the steps are in order.</p>",
             "deck": deck(first("Grow a Bean", "By Kim", lock=True), slide("What you need", "A pot", "Soil", "A bean", lock=True), slide("Water it", "A little each day", lock=True), slide("Plant it", "Push it into the soil", lock=True), slide("Watch it grow", "Keep it in the light", lock=True), tools=["move"]),
             "hint": "Water it should come just after Plant it. Click its thumbnail and press Ctrl + Down arrow once.",
             "checks": [order("Grow a Bean", "What you need", "Plant it", "Water it", "Watch it grow", label="The steps are in order")],
             "solution": lines([first("Grow a Bean", "By Kim"), slide("What you need", "A pot", "Soil", "A bean"), slide("Plant it", "Push it into the soil"), slide("Water it", "A little each day"), slide("Watch it grow", "Keep it in the light")])},
            {"type": "code", "title": "Your turn: put the day in order",
             "html": "<p>This talk is about one day at the zoo. Each title starts with a time. Put the slides in order, from the <strong>earliest</strong> time to the latest.</p><p>The title slide stays first.</p>",
             "deck": deck(first("Our Day at the Zoo", "By Class 6", lock=True), slide("2:00 Feeding the seals", "Bring a towel", lock=True), slide("9:00 Meet at the gate", "Do not be late", lock=True), slide("12:00 Lunch", "By the lake", lock=True), slide("10:30 The monkey house", "Stay together", lock=True), tools=["move"]),
             "hint": "2:00 is in the afternoon, so it is the last one. Move it to the end first. Then look at 12:00 and 10:30.",
             "checks": [order("Our Day at the Zoo", "9:00 Meet at the gate", "10:30 The monkey house", "12:00 Lunch", "2:00 Feeding the seals", label="The slides go from the earliest time to the latest")],
             "solution": lines([first("Our Day at the Zoo", "By Class 6"), slide("9:00 Meet at the gate", "Do not be late"), slide("10:30 The monkey house", "Stay together"), slide("12:00 Lunch", "By the lake"), slide("2:00 Feeding the seals", "Bring a towel")])},
        ]})

    # ---------- Lesson 5 ----------
    PLANETS = [("Mercury", "The closest to the Sun"), ("Venus", "The hottest planet"), ("Earth", "Our home"), ("Mars", "The red planet"), ("Jupiter", "The biggest planet"), ("Saturn", "Famous for its rings"), ("Uranus", "Spins on its side"), ("Neptune", "The farthest from the Sun")]
    P = [first("The Planets", "From the Sun outwards")] + [slide(a, b) for a, b in PLANETS]
    band = [first("Our School Band", "By Pia"), slide("How we began", "Three friends", "One old drum"), slide("Who plays now", "Twelve of us"), slide("Our first show", "In the hall", "We were so nervous!"), slide("New songs", "We write our own"), slide("The next show", "On Friday the tenth"), slide("Join us", "No lessons needed"), slide("Thank you", "Any questions?")]
    out.append({
        "id": "slide-sorter", "title": "Slide Sorter: See All Your Slides at Once",
        "summary": "Look at your whole talk in one view, check the order and move slides that are far apart.",
        "steps": [
            {"type": "learn", "title": "A view for the whole talk",
             "html": "<p>With twenty slides, you cannot see all the thumbnails at the same time. It is hard to check the order.</p>"
                     "<p><strong>Slide Sorter</strong> shows the slides in rows, like photos on a table.</p><!--term-->"
                     "<p>The view you have used until now is <strong>Normal view</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Slide Sorter</strong>, then click <strong>Normal</strong> to go back.</p>",
             "terms": [term("Slide Sorter"), term("Normal view")], "image": img("normal-view-and-slide-sorter"), "deck": deck(*band, tools=["sorter"]),
             "after": "<p>Changing the view does not change your slides. It is only another way to look at them.</p>",
             "powerpoint": SORTER, "cheat": [{"code": "View > Slide Sorter", "say": "All your slides at once"}, {"code": "View > Normal", "say": "One big slide, for typing"}]},
            {"type": "quiz", "ask": "You want to fix a spelling slip in a title. Which view do you need?",
             "options": ["Normal view", "Slide Sorter", "The slide show", "The Save As box"],
             "answer": 0, "explain": "You type and make changes in Normal view. In Slide Sorter you can see the slides and move them, but you cannot type on them."},
            {"type": "learn", "title": "Move and open slides",
             "html": "<p>In Slide Sorter you can drag a slide a long way, because all the places are on the screen.</p>"
                     "<p>Try it: open Slide Sorter. The slide <strong>Our first show</strong> should come before <strong>Who plays now</strong>, so drag it there. Then <strong>double-click</strong> a slide. That means two quick clicks. It opens in Normal view.</p>",
             "deck": deck(*band, tools=["move", "delete", "duplicate", "sorter"]),
             "after": "<p>You can duplicate and delete here too. Read the titles in order, from left to right and then the next row. Do they tell the story of your talk?</p>",
             "powerpoint": {"mouse": "drag a slide to move it. Double-click a slide to open it in Normal view."},
             "cheat": [{"code": "Double-click", "say": "Opens a slide from Slide Sorter in Normal view"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You are in Slide Sorter and you double-click slide 3. What happens?",
             "options": ["Slide 3 opens in Normal view", "Slide 3 is deleted", "Slide 3 moves to the start", "The slide show starts"],
             "answer": 0, "explain": "A double-click opens the slide in Normal view, so that you can work on it."},
            {"type": "fill", "ask": "Complete the sentences about the views.",
             "code": ["[[Slide Sorter]] shows all", "your slides at once.", "[[Normal]] view shows one", "big slide."],
             "extra": ["Slide show", "Layout"],
             "explain": "Check the order in Slide Sorter. Type and make changes in Normal view."},
            {"type": "code", "title": "Find the mistake: a planet out of place",
             "html": "<p>These slides go through the planets, from the closest to the Sun to the farthest. <strong>One</strong> planet is a long way from its place.</p>"
                     "<p>The right order is: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.</p><p>Open <strong>Slide Sorter</strong>, find the planet and move it.</p>",
             "deck": deck(*[{**s, "lock": True} for s in [P[0], P[8]] + P[1:8]], tools=["move", "sorter"]),
             "hint": "Read the titles in Slide Sorter. Neptune comes first, but it is the farthest from the Sun. Drag it to the end, or use Move down.",
             "checks": [order(*[s["title"] for s in P], label="The planets are in the right order")],
             "solution": lines(P)},
            {"type": "code", "title": "Your turn: check, tidy up and open",
             "html": "<p>Use Slide Sorter to finish this talk about the band.</p><ol><li><strong>Thank you</strong> is in the middle. Move it to the end.</li><li><strong>New songs</strong> is there twice. Delete one of the two.</li>"
                     "<li>Double-click <strong>The next show</strong> to open it in Normal view. Change <strong>Friday</strong> to <strong>Saturday</strong>.</li></ol>",
             "deck": deck(band[0], band[1], band[7], band[2], band[4], band[4], band[5], band[6], tools=["move", "delete", "duplicate", "sorter"]),
             "hint": "Do the steps one at a time. If a slide goes to the wrong place, press Ctrl + Z. On a phone, use the Move, Delete and Normal buttons.",
             "checks": [order("Our School Band", "How we began", "Who plays now", "New songs", "The next show", "Join us", "Thank you", label="There are seven slides, in the right order"),
                        chk("text", "The next show is on Saturday the tenth", "The slide The next show should say: On Saturday the tenth. Slide 5 says {got}.", slide=5, box="body", is_="On Saturday the tenth")],
             "solution": lines([band[0], band[1], band[2], band[4], slide("The next show", "On Saturday the tenth"), band[6], band[7]])},
        ]})

    # ---------- Lesson 6 ----------
    pond = [first("Save Our Pond", "By the Nature Club"), slide("What this talk is about", "Our pond needs help"), slide("What lives there", "Frogs", "Ducks", "Tiny fish"), slide("What went wrong", "Rubbish in the water"), slide("What you can do", "Come on Sunday", "Bring gloves"), slide("Remember", "The pond is their home", "One hour can help")]
    out.append({
        "id": "planning-a-talk", "title": "Planning a Talk",
        "summary": "Plan before you open PowerPoint: one idea on each slide, with a start, a middle and an end.",
        "steps": [
            {"type": "learn", "title": "Start with a plan, not with slides",
             "html": "<p>If you make slides first, it is easy to forget something or to say it twice. Write a <strong>plan</strong> first. A piece of paper is fine.</p><!--term-->"
                     "<ul><li>Who is your audience?</li><li>What is the one thing they should remember?</li><li>What do they need to hear first, next and last?</li></ul>"
                     "<p>Then write one line for each slide. If a line has two ideas in it, make it two slides.</p>",
             "terms": [term("Plan")],
             "after": "<p>Here is a plan for a talk about a pond:</p><ol><li>Title: Save Our Pond</li><li>What this talk is about</li><li>What lives there</li><li>What went wrong</li><li>What you can do</li><li>Remember</li></ol>",
             "cheat": [{"code": "Plan", "say": "One line for each slide, before you make the slides"}]},
            {"type": "quiz", "ask": "One line of your plan says: What frogs eat, and how to clean the pond. What should you do?",
             "options": ["Make it two slides", "Make it one slide with tiny text", "Take both ideas out", "Put it on the title slide"],
             "answer": 0, "explain": "These are two ideas, so each one needs its own slide."},
            {"type": "learn", "title": "Start, middle and end",
             "html": "<p>Good talks have three parts.</p><ul><li><strong>Start:</strong> the <strong>introduction</strong>. Say what you will talk about.</li><li><strong>Middle:</strong> the main part. Take one idea at a time.</li><li><strong>End:</strong> the <strong>conclusion</strong>. Say the main points once more.</li></ul><!--term--><!--term-->"
                     "<p>Try it: look at the pond talk in Slide Sorter. Which slides are the start, the middle and the end?</p>",
             "terms": [term("Introduction"), term("Conclusion")], "image": img("start-middle-end"), "deck": deck(*pond, tools=["show", "sorter"]),
             "after": "<p>Slides 1 and 2 are the start. Slides 3, 4 and 5 are the middle. Slide 6 is the end. Do not put new ideas in the conclusion. People should hear the main points again.</p>",
             "cheat": [{"code": "Introduction", "say": "The start: what the talk is about"}, {"code": "Conclusion", "say": "The end: the main points once more"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "This talk has no conclusion. What will the audience most likely think at the end?",
             "deck": deck(first("Learn to Skate", "By Ada"), slide("What you will learn", "How to start and stop"), slide("How to start", "Bend your knees"), slide("How to stop", "Turn one foot")),
             "options": ["Is that the end?", "That was too long", "I know the main points well", "The title was wrong"],
             "answer": 0, "explain": "The talk just stops. A last slide that repeats the main points tells people that the talk is ending, and helps them remember."},
            {"type": "fill", "ask": "Complete the sentences about the parts of a talk.",
             "code": ["The [[introduction]] says what", "the talk is about.", "The [[conclusion]] repeats", "the main points."],
             "extra": ["layout", "thumbnail"],
             "explain": "The introduction is the start and the conclusion is the end. The middle has one idea on each slide."},
            {"type": "code", "title": "Find the mistake: the end is not at the end",
             "html": "<p>This talk about a bake sale has all its slides, but the order is wrong. The introduction and the conclusion have changed places.</p>"
                     "<p>Move them so that the talk has a start, a middle and an end. The two middle slides should be in this order: <strong>What we will sell</strong>, then <strong>How you can help</strong>.</p>",
             "deck": deck(first("The Big Bake Sale", "By Class 9", lock=True), slide("Remember", "Friday at three", "Bring a friend", lock=True), slide("What we will sell", "Cakes", "Bread", lock=True), slide("How you can help", "Bake something", "Run a table", lock=True), slide("What this talk is about", "Our plan for Friday", lock=True), tools=["move", "sorter"]),
             "hint": "Slide 2 should be What this talk is about. The last slide should be Remember. Slide Sorter makes this easier.",
             "checks": [order("The Big Bake Sale", "What this talk is about", "What we will sell", "How you can help", "Remember", label="The talk has a start, a middle and an end")],
             "solution": lines([first("The Big Bake Sale", "By Class 9"), slide("What this talk is about", "Our plan for Friday"), slide("What we will sell", "Cakes", "Bread"), slide("How you can help", "Bake something", "Run a table"), slide("Remember", "Friday at three", "Bring a friend")])},
            {"type": "code", "title": "Your turn: from a plan to slides",
             "html": "<p>Here is a plan for a short talk. Slide 1 is ready. Make the other three slides. Use these titles, and write <strong>one or two points</strong> of your own on each slide.</p>"
                     "<ol><li>Walk to School Week</li><li><strong>What this talk is about</strong></li><li><strong>Why walking is good</strong></li><li><strong>Remember</strong></li></ol>",
             "deck": deck(first("Walk to School Week", "By the School Council", lock=True), tools="all"),
             "hint": "Open the last slide and press Ctrl + M for each new slide. Type short points, such as You wake up on the way. The words are your choice.",
             "checks": [order("Walk to School Week", "What this talk is about", "Why walking is good", "Remember", label="There are four slides, with the titles from the plan")]
                       + [chk("lines", f"Slide {n} has one or two points", f"Slide {n} should have one or two points. It has {{got}}.", slide=n, box="body", min=1, max=2) for n in (2, 3, 4)],
             "solution": lines([first("Walk to School Week", "By the School Council"), slide("What this talk is about", "A week without cars"), slide("Why walking is good", "You wake up on the way", "You can talk to friends"), slide("Remember", "It starts on Monday")])},
        ]})

    # ---------- Lesson 7 ----------
    START = [slide("What to pack", "A warm coat", "Strong shoes"), first("Our Class Camping Trip", "By Class 8"), slide("Remember", "Be at school at eight", "Bring your form"), slide("What we will do", "Walk in the woods", "Cook on a fire"),
             slide("What this talk is about", "Three days at Green Hill Farm"), slide("What we will do", "Walk in the woods", "Cook on a fire")]
    out.append({
        "id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
        "summary": "Check what you know, then put a mixed-up talk in order, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>choose a layout for a new slide, and change it later</li><li>duplicate and delete slides</li><li>move a slide with the mouse, the keys or the buttons</li>"
                     "<li>see your whole talk in Slide Sorter</li><li>plan a talk with a start, a middle and an end</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which layout is best for comparing city life with life on a farm?",
             "options": ["Two Content", "Title Slide", "Section Header", "Title Only"],
             "answer": 0, "explain": "Two Content has two boxes side by side, one for the city and one for the farm."},
            {"type": "quiz", "ask": "When you change the layout of a slide, you have to type your words again.", "options": ["True", "False"], "answer": 1,
             "explain": "False. Your words stay on the slide."},
            {"type": "quiz", "ask": "Your slides for Monday and Tuesday are almost the same. What is the quickest way to make the one for Tuesday?",
             "options": ["Duplicate the Monday slide and change the words", "Add an empty slide and type everything again", "Change the Monday slide to Tuesday", "Start a new presentation"],
             "answer": 0, "explain": "The copy already has the right layout and most of the words. You only change what is different."},
            {"type": "quiz", "ask": "You deleted the wrong slide. What should you do first?",
             "options": ["Press Ctrl + Z", "Type the slide again", "Close PowerPoint", "Press Ctrl + S"],
             "answer": 0, "explain": "Ctrl + Z brings the slide back, with all its words."},
            {"type": "quiz", "ask": "Slide 6 should be slide 2. Where can you see all the slides at once while you drag it?",
             "options": ["In Slide Sorter", "In the slide show", "In the notes pane", "In the Layout list"],
             "answer": 0, "explain": "Slide Sorter shows the slides in rows, so both places are on the screen."},
            {"type": "quiz", "ask": "A conclusion reminds people of the main points.", "options": ["True", "False"], "answer": 0,
             "explain": "True. It comes at the end, and it has no new ideas."},
            {"type": "quiz", "ask": "What do you do before you make the first slide?",
             "options": ["Write a plan", "Run the slide show", "Choose a file name", "Delete the title slide"],
             "answer": 0, "explain": "With a plan, you know what each slide is for before you start."},
            {"type": "fill", "ask": "Complete the sentences about slides.",
             "code": ["Ctrl + [[Down arrow]] moves", "a slide down one place.", "Put one [[idea]] on each", "slide."],
             "extra": ["Page Down", "layout"],
             "explain": "Click the thumbnail first, then use the keys. One idea on each slide keeps a talk clear."},
            {"type": "code", "project": True, "title": "Project: Put the talk in order",
             "html": "<p>Someone mixed up the slides for a talk about a class camping trip. Here is the plan:</p>"
                     "<ol><li>Our Class Camping Trip</li><li>What this talk is about</li><li>What to pack</li><li>What we will do</li><li>Remember</li></ol><p>Your jobs:</p>"
                     "<ol><li>One slide is there <strong>twice</strong>. Delete one of the two.</li><li>Put the slides in the order of the plan.</li>"
                     "<li>Give <strong>What to pack</strong> the layout <strong>Two Content</strong>. Type <strong>A torch</strong> and <strong>A water bottle</strong> in the right box.</li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li><li>Save it as <strong>camping-trip</strong> in the <strong>Talks</strong> folder.</li></ol>",
             "deck": deck(*START, tools="all", save={"folders": ["Documents", "Homework", "Talks"], "name": "Presentation1"}),
             "hint": "Slide Sorter helps with the first two jobs. Then double-click What to pack, or open it and click Normal. Save last: if you change a slide after saving, save it again.",
             "checks": [chk("slides", "There are five slides", "There should be five slides. There are {got}.", is_=5),
                        order("Our Class Camping Trip", "What this talk is about", "What to pack", "What we will do", "Remember", label="The slides are in the order of the plan"),
                        chk("layout", "Slide 3 has the layout Two Content", "Slide 3 should be What to pack, with the layout Two Content. Slide 3 has {got}.", slide=3, is_="two"),
                        chk("text", "A warm coat is still in the left box", "The left box on slide 3 should still have: A warm coat. It is {got}.", slide=3, box="body", has="A warm coat"),
                        chk("text", "A torch is in the right box", "The first point in the right box on slide 3 should be: A torch. It is {got}.", slide=3, box="body2", line=1, is_=["A torch", "A flashlight"]),
                        chk("text", "A water bottle is in the right box", "The second point in the right box on slide 3 should be: A water bottle. It is {got}.", slide=3, box="body2", line=2, is_="A water bottle"),
                        SHOW, chk("saved", "It is saved as camping-trip in the Talks folder", "Save the presentation as camping-trip in the Talks folder. Now the file {got}.", name="camping-trip", folder="Talks")],
             "solution": lines([START[1], START[4], two("What to pack", ["A warm coat", "Strong shoes"], ["A torch", "A water bottle"]), START[3], START[2]], "[Run the slide show from slide 1]", "[Save as camping-trip in Talks]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file has another mixed-up talk. It is about starting a book club.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>View</strong>, then <strong>Slide Sorter</strong>. Read all the titles.</li><li>One slide is there twice. Right-click one of the two and click <strong>Delete Slide</strong>.</li>"
                     "<li>Put the slides in this order: Start a Book Club, What this talk is about, Why read together?, Paper books or e-books?, Our first meeting, Remember.</li>"
                     "<li>Double-click <strong>Paper books or e-books?</strong> and give it the layout <strong>Two Content</strong>. In the right box, type two good things about e-books.</li>"
                     "<li>Press <kbd>F5</kbd> and go through the whole show. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your points about e-books can be different.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3, 2, 1, 0, 3, 2, 0, 3, 1, 2, 3]   # where the right answer goes (0 = A) in each question with four options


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
