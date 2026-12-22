"""Builds content/powerpoint-course/notes-2.json (PowerPoint Basic, Section 2 notes). Run: python3 scripts/make_powerpoint_notes2.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section2 import DEL, DUP, LAYOUT, MOVE, NEWAS, REM, SORTER, T, header, only, two


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": deck(*solution), "explain": explain}


C = []
C.append({
    "id": "slide-layouts", "lesson": "slide-layouts", "title": "Slide layouts",
    "intro": "<p>A layout sets out the boxes on a slide. Each box already has a good size and place, so you only type.</p><ul><li><strong>Title Slide:</strong> the first slide of a talk.</li><li><strong>Title and Content:</strong> most of your slides.</li>"
             "<li><strong>Two Content:</strong> two lists side by side.</li><li><strong>Section Header:</strong> the start of a new part.</li><li><strong>Title Only:</strong> a title, and space for a picture or a chart.</li></ul>",
    "terms": terms("Layout", "Title and Content", "Two Content"),
    "steps": ["Open the slide that should come before the new one.", "Click the small arrow on the New Slide button.", "Click the layout you want.", "Type in the boxes."],
    "powerpoint": NEWAS, "images": [img("slide-layouts")],
    "example": {"title": "Find the layouts", "intro": "<p>Look at each slide. Then click the small arrow by New Slide and add a Two Content slide at the end.</p>",
                "deck": deck(first("My New School", "By Theo"), slide("My class", "Twenty pupils", "Room 8"), two("Old school or new?", ["Close to home"], ["Bigger library"]), tools=["new", "layout"]),
                "explain": ["Slide 1 is a Title Slide, slide 2 is Title and Content, and slide 3 is Two Content.", "The comparison is easy to read because each side has its own box.", "New Slide without the arrow gives you the same layout as the slide that is open."]},
    "mistakes": [{"wrong": "One long list with two things mixed in it", "why": "People cannot see which point is about which thing.", "right": "Two Content, with one thing on each side"}],
    "practice": [
        task("Easy", "Fill the right box", "<p>Type <strong>Slow but cheap</strong> in the box on the right.</p>", deck(two("Train or bus?", ["Fast"], []), tools=[]), [two("Train or bus?", ["Fast"], ["Slow but cheap"])],
             "<p>Click in the right box and type. The grey words go away.</p>"),
        task("Medium", "Add a comparison", "<p>Add slide 2 with the layout <strong>Two Content</strong>. Title: <strong>Pen or pencil?</strong> Left box: <strong>A pen is neat</strong>. Right box: <strong>You can rub out pencil</strong>.</p>", deck(first("Writing Tools", "By Asha"), tools=["new", "layout"]),
             [first("Writing Tools", "By Asha"), two("Pen or pencil?", ["A pen is neat"], ["You can rub out pencil"])], "<p>Use the small arrow by New Slide. If you clicked New Slide by mistake, press Ctrl + Z.</p>")],
    "remember": REM[1]})
C.append({
    "id": "changing-the-layout", "lesson": "changing-the-layout", "title": "Changing the layout of a slide",
    "intro": "<p>You can give a slide another layout at any time. The words you typed stay on the slide.</p><p>If the new layout has fewer boxes, a box with words stays where it was. An empty box goes away.</p>",
    "terms": terms("Section Header", "Title Only"),
    "steps": ["Click the thumbnail of the slide.", "Click <strong>Home</strong>, then <strong>Layout</strong>.", "Click the layout you want.", "Look at the slide. Type in any new box, or press <kbd>Ctrl</kbd> + <kbd>Z</kbd> to go back."],
    "powerpoint": LAYOUT, "images": [img("change-the-layout"), img("a-box-that-stays")],
    "example": {"title": "One slide, five layouts", "intro": "<p>Give this slide each of the five layouts. Watch where the title and the points go.</p>",
                "deck": deck(slide("Our trees", "Six apple trees", "One very old oak"), tools=["layout"]),
                "explain": ["The title is always the title.", "In Two Content, both points are on the left and the right box is empty.", "In Title Only, the box with the points stays, because it has words in it."]},
    "mistakes": [{"wrong": "Title Slide used for a slide in the middle", "why": "The points look like a small line under a title, and people think a new talk is starting.", "right": "Title and Content, or Section Header for a new part"}],
    "practice": [
        task("Easy", "Start a new part", "<p>Slide 2 starts part 2 of the talk. Give it the layout <strong>Section Header</strong>.</p>", deck(slide("The old bridge", "Built of wood"), slide("Part 2: The new bridge"), slide("How they built it", "It took two years"), tools=["layout"], at=2),
             [slide("The old bridge", "Built of wood"), header("Part 2: The new bridge"), slide("How they built it", "It took two years")], "<p>The words are larger and lower on the slide now, so it looks different from the slides around it.</p>"),
        task("Medium", "Make room for a map", "<p>A map will go on slide 2. Its point is not needed. Delete the point first, then give the slide the layout <strong>Title Only</strong>.</p>", deck(first("Finding Our Camp", "By Jo"), slide("The way there", "See the map"), tools=["layout"], at=2),
             [first("Finding Our Camp", "By Jo"), only("The way there")], "<p>If you change the layout first, the box with the point stays on the slide. An empty box goes away.</p>")],
    "remember": REM[2]})
C.append({
    "id": "duplicating-and-deleting-slides", "lesson": "duplicating-and-deleting-slides", "title": "Duplicating and deleting slides",
    "intro": "<p>Duplicate a slide when the next one will look almost the same. Delete a slide when your audience does not need it.</p>",
    "terms": terms("Duplicate", "Delete"),
    "steps": ["Right-click the thumbnail of the slide. On a phone, open the slide.", "Click <strong>Duplicate Slide</strong> or <strong>Delete Slide</strong>.", "After you duplicate, change the words on the copy.", "Deleted the wrong slide? Press <kbd>Ctrl</kbd> + <kbd>Z</kbd>."],
    "powerpoint": {**DUP, "note": "Delete Slide is in the same menu. " + DEL["note"]}, "images": [img("duplicate-and-delete")],
    "example": {"title": "Copy, change, delete, undo", "intro": "<p>Duplicate slide 1 and change the copy to <strong>Sunday</strong>. Then delete the copy, and press <kbd>Ctrl</kbd> + <kbd>Z</kbd> to get it back.</p>",
                "deck": deck(slide("Saturday", "Doors open at ten", "Free entry"), tools=["duplicate", "delete"]),
                "explain": ["The copy came just after the first slide.", "Changing the copy did not change slide 1.", "Undo brought back the slide with all its words."]},
    "mistakes": [{"wrong": "A copy that still has the old words", "why": "It is easy to forget one line, and then the slide says something that is not true.", "right": "Read every line of the copy"}],
    "practice": [
        task("Easy", "One slide too many", "<p>One slide has nothing to do with this talk. Delete it.</p>", deck(first("All About Owls", "By Sana"), slide("What owls eat", "Mice"), slide("My shopping list", "Milk", "Bread"), slide("When they hunt", "At night"), tools=["duplicate", "delete"]),
             [first("All About Owls", "By Sana"), slide("What owls eat", "Mice"), slide("When they hunt", "At night")], "<p>Slide 3 was the shopping list. The slide after it moved up.</p>"),
        task("Medium", "Two teams", "<p>Duplicate the slide. On the copy, change the title to <strong>Blue team</strong> and <strong>Mr Reed</strong> to <strong>Ms Costa</strong>.</p>", deck(slide("Red team", "Coach: Mr Reed", "Training on Tuesday", "Bring your own water"), tools=["duplicate", "delete"]),
             [slide("Red team", "Coach: Mr Reed", "Training on Tuesday", "Bring your own water"), slide("Blue team", "Coach: Ms Costa", "Training on Tuesday", "Bring your own water")], "<p>The other two points are the same for both teams, so you did not have to type them.</p>")],
    "remember": REM[3]})
C.append({
    "id": "moving-a-slide", "lesson": "moving-a-slide", "title": "Moving a slide",
    "intro": "<p>The order of your slides is the order of your talk. If one slide is in the wrong place, move it.</p>",
    "terms": terms("Drag"),
    "steps": ["Point at the thumbnail and hold down the mouse button.", "Move the mouse up or down. A line shows the new place.", "Let go of the button.", "To use the keys, click the thumbnail and press <kbd>Ctrl</kbd> + <kbd>Up arrow</kbd> or <kbd>Ctrl</kbd> + <kbd>Down arrow</kbd>."],
    "powerpoint": MOVE, "images": [img("move-a-slide")],
    "example": {"title": "Seed, plant, flower", "intro": "<p>Put the slides in the order in which they happen. Try the mouse for one move and the keys for another.</p>",
                "deck": deck(slide("Flower", "It opens in June"), slide("Seed", "Very small"), slide("Plant", "Two green leaves"), tools=["move"]),
                "explain": ["One move is enough: Flower goes to the end.", "When one slide moves, the others move up or down to make room.", "Undo takes back a move too."]},
    "mistakes": [{"wrong": "Typing a slide again in another place, then deleting the old one", "why": "It takes longer, and you can make new slips.", "right": "Move the slide"},
                 {"wrong": "Pressing Ctrl + Up arrow while the cursor is in some text", "why": "The keys work on the text, so the slide stays where it is.", "right": "Click the thumbnail first"}],
    "practice": [
        task("Easy", "Last things last", "<p>Move <strong>Goodbye</strong> to the end.</p>", deck(slide("Goodbye", "See you next week"), slide("Hello", "My name is Ben"), slide("My trick", "Pick a card"), tools=["move"]),
             [slide("Hello", "My name is Ben"), slide("My trick", "Pick a card"), slide("Goodbye", "See you next week")], "<p>Drag slide 1 to the end, or press Ctrl + Down arrow twice.</p>"),
        task("Medium", "The four seasons", "<p>Put the seasons in this order: <strong>Spring, Summer, Autumn, Winter</strong>.</p>", deck(slide("Winter", "Cold"), slide("Summer", "Hot"), slide("Autumn", "Windy"), slide("Spring", "New leaves"), tools=["move"]),
             [slide("Spring", "New leaves"), slide("Summer", "Hot"), slide("Autumn", "Windy"), slide("Winter", "Cold")], "<p>Two moves are enough: Winter goes to the end and Spring goes to the start.</p>")],
    "remember": REM[4]})
C.append({
    "id": "slide-sorter", "lesson": "slide-sorter", "title": "Slide Sorter and Normal view",
    "intro": "<p>PowerPoint can show the same slides in different ways, called <strong>views</strong>.</p><ul><li><strong>Normal view</strong> is for working on one slide.</li><li><strong>Slide Sorter</strong> is for looking at the whole talk.</li></ul>",
    "terms": terms("Slide Sorter", "Normal view"),
    "steps": ["Click <strong>View</strong>, then <strong>Slide Sorter</strong>.", "Read the titles in order, row by row.", "Drag a slide that is in the wrong place.", "Double-click a slide to open it in Normal view."],
    "powerpoint": SORTER, "images": [img("normal-view-and-slide-sorter")],
    "example": {"title": "Look at the whole talk", "intro": "<p>Open Slide Sorter and read the titles. Which slide is in the wrong place? Move it, then double-click slide 1.</p>",
                "deck": deck(first("The Lost Dog", "A true story"), slide("We looked everywhere", "The park", "The market"), slide("A phone call", "Someone had found him"), slide("Home again", "He slept all day"), slide("The gate was open", "It was a windy night"), slide("What we learned", "Close the gate"), tools=["move", "sorter"]),
                "explain": ["The gate was open should be slide 2, because it happened first.", "In Slide Sorter, both places are on the screen, so it is one short drag.", "The double-click took you back to Normal view."]},
    "mistakes": [{"wrong": "Trying to type on a slide in Slide Sorter", "why": "In this view you can only move, copy and delete slides.", "right": "Double-click the slide, then type"}],
    "practice": [
        task("Easy", "Count to six", "<p>One number is in the wrong place. Find it in Slide Sorter and move it.</p>", deck(*[slide(x) for x in ("One", "Two", "Five", "Three", "Four", "Six")], tools=["move", "sorter"]),
             [slide(x) for x in ("One", "Two", "Three", "Four", "Five", "Six")], "<p>Five was slide 3. It should be slide 5, after Four.</p>"),
        task("Medium", "Tidy the talk", "<p>Use Slide Sorter. Delete the slide that is there twice, and move <strong>Thank you</strong> to the end.</p>", deck(first("Our New Library", "By Mo"), slide("Thank you", "Any questions?"), slide("More books", "Two thousand"), slide("Quiet corners", "For reading"), slide("More books", "Two thousand"), tools=["move", "delete", "sorter"]),
             [first("Our New Library", "By Mo"), slide("More books", "Two thousand"), slide("Quiet corners", "For reading"), slide("Thank you", "Any questions?")], "<p>Delete the second More books slide. Then Thank you is the only slide in the wrong place.</p>")],
    "remember": REM[5]})
C.append({
    "id": "planning-a-talk", "lesson": "planning-a-talk", "title": "Planning a talk",
    "intro": "<p>A plan saves time. Write one line for each slide before you open PowerPoint. Then check three things:</p><ul><li>Does each line have only one idea?</li><li>Is there a start, a middle and an end?</li><li>Will your audience understand it in this order?</li></ul>",
    "terms": terms("Plan", "Introduction", "Conclusion"),
    "steps": ["Write down who your audience is.", "Write the one thing they should remember.", "Write one line for each slide.", "Check that the first lines say what the talk is about, and that the last line repeats the main points.", "Now make the slides."],
    "images": [img("start-middle-end")],
    "example": {"title": "The three parts", "intro": "<p>Look at this talk in Slide Sorter and find the start, the middle and the end.</p>",
                "deck": deck(first("Why Bees Matter", "By Hugo"), slide("What this talk is about", "Small insects with a big job"), slide("What bees do", "Carry pollen between flowers"), slide("Why we need them", "Many fruits need bees"), slide("Remember", "Plant flowers for bees"), tools=["show", "sorter"]),
                "explain": ["The start is slides 1 and 2.", "The middle is slides 3 and 4, with one idea on each.", "The end is slide 5. It tells people what to remember."]},
    "mistakes": [{"wrong": "A new idea on the last slide", "why": "People expect the end, and there is no time to explain it.", "right": "The main points once more"}, {"wrong": "Three ideas on one slide", "why": "People do not know which one you are talking about.", "right": "Three slides"}],
    "practice": [
        task("Easy", "Where does it start?", "<p>The introduction is in the wrong place. Move <strong>What this talk is about</strong> so that it is slide 2.</p>", deck(first("Learn to Juggle", "By Vera"), slide("Start with one ball", "Throw it to eye height"), slide("Then use two", "Throw, throw, catch, catch"), slide("What this talk is about", "Two steps to juggling"), slide("Remember", "Practise every day"), tools=["move", "sorter"]),
             [first("Learn to Juggle", "By Vera"), slide("What this talk is about", "Two steps to juggling"), slide("Start with one ball", "Throw it to eye height"), slide("Then use two", "Throw, throw, catch, catch"), slide("Remember", "Practise every day")], "<p>People can follow the steps better when they know what is coming.</p>"),
        task("Medium", "Add an ending", "<p>This talk just stops. Add a slide at the end with the title <strong>Remember</strong> and the two main points: <strong>Turn off the lights</strong> and <strong>Close the windows</strong>.</p>",
             deck(first("Save Energy at School", "By the Eco Team"), slide("What this talk is about", "Two easy things to do"), slide("Lights", "Turn them off at lunch"), slide("Windows", "Close them when the heating is on"), tools=["new", "sorter"]),
             [first("Save Energy at School", "By the Eco Team"), slide("What this talk is about", "Two easy things to do"), slide("Lights", "Turn them off at lunch"), slide("Windows", "Close them when the heating is on"), slide("Remember", "Turn off the lights", "Close the windows")], "<p>The last slide has nothing new on it. It says the two main points again.</p>")],
    "remember": REM[6]})

(PC / "notes-2.json").write_text(json.dumps({
    "title": "Section 2 Notes: Working with Slides",
    "summary": "Detailed notes for PowerPoint Basic Section 2: slide layouts, changing a layout, duplicating, deleting and moving slides, Slide Sorter, and planning a talk, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-2.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
