"""Builds content/powerpoint-igcse/notes-1.json (PowerPoint for IGCSE ICT, Section 1 notes). Run: python3 scripts/make_powerpoint_igcse_notes1.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_igcse_section1 import (DEL, LAYOUT, LEVELS, OUTLINE, PC, REM, RESET, SAVE, T, TIDES, TIP_ORDER, TIP_PROOF, TIP_WORDS, deck, first, img, made, rtf, slide, tf)


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": deck(*solution), "explain": explain}


def sub(t):
    return {"t": t, "f": "lv:1"}


BLANK = first()
zoo = tf("zoo-visit.txt", "Zoo Visit", ">Friday 12 June", "Before we go", ">Hand in your form", ">Pack a lunch")
tea = tf("tea-room.txt", "Tea Room", ">Run by Year 10", "On the menu", ">Mint tea", ">Lemon cake", "Opening times", ">Mondays from 3 to 4")
hens = tf("hens.txt", "Our Hens", ">Six of them", "Every day", ">Fresh water", ">Clean straw")
choir = rtf("choir.rtf", "# School Choir", "## Everyone can join", "# When we sing", "## Tuesdays at lunch", "## Room 5")
map_ = tf("map-reading.txt", "Map Reading", ">For beginners", "Symbols", ">Blue is for water", ">Green is for trees")

C = []
C.append({
    "id": "the-presentation-task", "lesson": "the-presentation-task", "title": "The presentation task",
    "intro": "<p>The presentation task is part of Paper 2. You get source files and a list of numbered steps. The steps belong to four parts:</p><ul><li><strong>Import:</strong> turn a text file into slides.</li><li><strong>Master slide:</strong> give every slide the same look.</li>"
             "<li><strong>Objects:</strong> add charts, pictures, notes and links.</li><li><strong>Output:</strong> save, print and show your evidence.</li></ul>",
    "terms": terms("Source file"),
    "steps": ["Read the whole task.", "Find the source files and check that you have them all.", "Do step 1, then save the file with the name in the task.", "Do the other steps in order. Press <kbd>Ctrl</kbd> + <kbd>S</kbd> after each one.", "At the end, compare every slide with the task."],
    "powerpoint": TIP_ORDER, "images": [img("presentation-task")],
    "example": {"title": "Why the order matters", "intro": "<p>The task says: delete slide 2, then add the bullet <strong>Ask Mr Lund</strong> on slide 3. Do it in that order. Then start again and do it the other way round.</p>",
                "deck": deck(first("Drama Club", "New term"), slide("Old timetable", "Not needed"), slide("What we do", "Act and sing"), slide("How to join", "Come on Monday"), tools=["delete"]),
                "explain": ["In the right order, the bullet goes on How to join.", "The other way round, it goes on What we do, and that is wrong.", "When a slide goes, every slide after it gets a new number."]},
    "mistakes": [{"wrong": "Typing welcome to drama club for Welcome to Drama Club", "why": "The words are right but the capital letters are not, so it is not an exact copy.", "right": "Copy each capital letter, space and full stop"}],
    "practice": [
        task("Easy", "An exact title", "<p>Change the title to exactly <strong>Fun Run 2026</strong>.</p>", deck(first("Fun run", "Saturday at 9"), tools=[]), [first("Fun Run 2026", "Saturday at 9")], "<p>There are two capital letters and a year. Check all of them.</p>"),
        task("Medium", "Two steps in order", "<ol><li>Delete slide 1.</li><li>On slide 1, add the subtitle <strong>Room 9</strong>.</li></ol>", deck(slide("Notes for me", "Do not show"), first("Chess Finals"), tools=["delete"]), [first("Chess Finals", "Room 9")], "<p>After step 1, Chess Finals is slide 1.</p>")],
    "remember": REM[1]})
C.append({
    "id": "recap-layouts-bullets-and-saving", "lesson": "recap-layouts-bullets-and-saving", "title": "Recap: layouts, bullets and saving",
    "intro": "<p>These are the PowerPoint Basic skills that you use in almost every step of a task.</p><ul><li><strong>Layout:</strong> which boxes a slide has.</li><li><strong>Enter:</strong> starts a new bullet.</li><li><strong>Ctrl + Z:</strong> takes back your last change.</li><li><strong>Ctrl + S:</strong> saves your work.</li></ul>",
    "steps": ["Click the thumbnail of the slide.", "Click <strong>Home</strong>, then <strong>Layout</strong>, and choose the layout in the task.", "Type in the boxes.", "Save with the exact file name."],
    "powerpoint": {**LAYOUT, "win": "Ctrl + S (to save)", "note": LAYOUT["note"] + " " + SAVE["note"]}, "images": [img("four-layouts")],
    "example": {"title": "One slide, four layouts", "intro": "<p>Give this slide each layout in the picture. Watch the boxes. Then press <kbd>Ctrl</kbd> + <kbd>Z</kbd> until it looks as it did at the start.</p>",
                "deck": deck(slide("Our river", "It starts in the hills", "It ends at the sea"), tools=["layout"]),
                "explain": ["The title is always the title.", "In Two Content, the bullets are on the left and the right box is empty.", "In Title Only, the bullets stay because they have words in them."]},
    "mistakes": [{"wrong": "A text box drawn on the slide in place of a title", "why": "It looks like a title, but PowerPoint does not know that it is one.", "right": "Choose a layout that has a title"}],
    "practice": [
        task("Easy", "The right first slide", "<p>Give slide 1 the layout <strong>Title Slide</strong>.</p>", deck(slide("Plant a Tree", "By the Green Team"), tools=["layout"]), [first("Plant a Tree", "By the Green Team")], "<p>The bullet becomes the subtitle.</p>"),
        task("Medium", "Two lists", "<p>Give the slide the layout <strong>Two Content</strong>. In the right box, type two bullets: <strong>Swim</strong> and <strong>Sail</strong>.</p>", deck(slide("Land or water?", "Run", "Cycle"), tools=["layout"]),
             [{"layout": "two", "title": "Land or water?", "body": ["Run", "Cycle"], "body2": ["Swim", "Sail"]}], "<p>The first two bullets stay on the left.</p>")],
    "remember": REM[2]})
C.append({
    "id": "how-a-text-file-becomes-slides", "lesson": "how-a-text-file-becomes-slides", "title": "How a text file becomes slides",
    "intro": "<p>PowerPoint reads a file line by line and decides what each line is.</p><ul><li>In a <strong>.txt</strong> file, it counts the tabs. No tab is a title, one tab is a bullet, two tabs is a sub-bullet.</li><li>In an <strong>.rtf</strong> or Word file, it looks at the styles. Heading 1 is a title and Heading 2 is a bullet.</li></ul>",
    "terms": terms("Text file", ".rtf", "Outline", "Indent"),
    "steps": ["Open the source file and look at it, but do not change it.", "In a .txt file, count the lines with no tab. That is the number of slides.", "In an .rtf file, count the lines with the style Heading 1.", "Close the file before you import it."],
    "images": [img("text-file-to-slides"), img("rtf-heading-styles")], "file": TIDES,
    "example": {"title": "The slides from tides.txt", "intro": "<p>Compare these slides with the file above. Which line became a sub-bullet?</p>", "deck": deck(*made(TIDES), tools=[]),
                "explain": ["The sea and The Moon have no tab, so they are titles.", "Twice a day has two tabs, so it is a sub-bullet.", "The colours and the font come from the presentation. A .txt file has none."]},
    "mistakes": [{"wrong": "Every line of the file has become a slide", "why": "The .rtf or Word file has no heading styles, or the tabs in the .txt file are missing.", "right": "Check that you chose the right file"}],
    "practice": [
        task("Easy", "Be the computer", "<p>Make the slides that this file would make: <strong>Snow</strong> (no tab), then <strong>It is cold</strong> (one tab).</p>", deck(slide(), tools=[]), [slide("Snow", "It is cold")], "<p>One line has no tab, so there is one slide.</p>"),
        task("Medium", "Two titles", "<p>These four lines are from a file: <strong>Cats</strong> (no tab), <strong>They purr</strong> (one tab), <strong>Dogs</strong> (no tab), <strong>They bark</strong> (one tab). Make the slides.</p>", deck(slide(), tools=["new"]),
             [slide("Cats", "They purr"), slide("Dogs", "They bark")], "<p>Two lines have no tab, so there are two slides.</p>")],
    "remember": REM[3]})
C.append({
    "id": "slides-from-outline", "lesson": "slides-from-outline", "title": "Import with Slides from Outline",
    "intro": "<p>Slides from Outline turns a whole file into slides. The new slides come after the slide that is open. The slides that were there already stay.</p>",
    "terms": terms("Import", "Slides from Outline"),
    "steps": ["Click the slide that should come before the new ones.", "Click <strong>Home</strong>, then the small arrow on <strong>New Slide</strong>.", "Click <strong>Slides from Outline</strong>, under the layouts.", "Click the file, then <strong>Insert</strong>."],
    "powerpoint": OUTLINE, "images": [img("slides-from-outline-menu")],
    "example": {"title": "A .txt file and an .rtf file", "intro": "<p>Import <strong>zoo-visit.txt</strong>. Then click the last slide and import <strong>choir.rtf</strong>.</p>",
                "deck": deck(BLANK, tools=["new", "layout"], files=[zoo, choir]),
                "explain": ["Each file made two slides.", "The second file went after the slide that was open.", "The empty first slide is still there."]},
    "mistakes": [{"wrong": "Copying the text and pasting it all on one slide", "why": "Then the titles are not titles, and you have to make every slide by hand.", "right": "Home > New Slide > Slides from Outline"},
                 {"wrong": "The new slides are at the wrong place", "why": "Another slide was open when you clicked Insert.", "right": "Press Ctrl + Z, click the right slide and import again"}],
    "practice": [
        task("Easy", "After the first slide", "<p>Import <strong>hens.txt</strong> after slide 1.</p>", deck(first("Farm Week", "By Class 8"), tools=["new", "layout"], files=[hens, zoo]), [first("Farm Week", "By Class 8"), *made(hens)], "<p>The file makes two slides, so there are three now.</p>"),
        task("Medium", "In the middle", "<p>Import <strong>map-reading.txt</strong> between the two slides.</p>", deck(first("Outdoor Skills", "Day 1"), slide("Tomorrow", "Tie a knot"), tools=["new", "layout"], files=[zoo, map_], at=2), [first("Outdoor Skills", "Day 1"), *made(map_), slide("Tomorrow", "Tie a knot")],
             "<p>Slide 2 is open at the start, so click slide 1 first.</p>")],
    "remember": REM[4]})
C.append({
    "id": "check-the-import", "lesson": "check-the-import", "title": "Check the import",
    "intro": "<p>Three checks find almost every problem with an import: count the slides, delete the blank ones, and compare the words with the file.</p>",
    "terms": terms("Evidence"),
    "steps": ["Count the titles in the source file.", "Count the slides. If there is one too many, look for a blank slide.", "Right-click the blank slide and click <strong>Delete Slide</strong>.", "Read each slide next to the file. Do not change any words.", "If the task asks for evidence, take a screenshot now."],
    "powerpoint": {**DEL, "note": "If you delete the wrong slide, press <kbd>Ctrl</kbd> + <kbd>Z</kbd>."}, "excel": TIP_PROOF, "images": [img("check-the-import")],
    "example": {"title": "One too many", "intro": "<p>Import <strong>tea-room.txt</strong>. The file has three titles. How many slides are there? Delete the one that is blank.</p>",
                "deck": deck(BLANK, tools=["new", "layout", "delete"], files=[tea]),
                "explain": ["There were four slides after the import.", "Slide 1 was blank, because it was there before.", "Now there is one slide for each title."]},
    "mistakes": [{"wrong": "Correcting the words of the source file", "why": "The task is to use the text as it was given. A change can cost a mark.", "right": "Leave the words alone, unless the task tells you to change them"}],
    "practice": [
        task("Easy", "Find the blank slide", "<p>Delete the slide that is blank.</p>", deck(slide("Our Hens", "Six of them"), slide(), slide("Every day", "Fresh water"), tools=["delete"]), [slide("Our Hens", "Six of them"), slide("Every day", "Fresh water")], "<p>It was slide 2.</p>"),
        task("Medium", "Import and check", "<p>Import <strong>zoo-visit.txt</strong>. Then delete the blank slide.</p>", deck(BLANK, tools=["new", "layout", "delete"], files=[tea, zoo]), made(zoo), "<p>The file has two titles, so two slides are left.</p>")],
    "remember": REM[5]})
C.append({
    "id": "fix-layouts-and-bullet-levels", "lesson": "fix-layouts-and-bullet-levels", "title": "Fix layouts and bullet levels",
    "intro": "<p>After an import, the words are right, but the slides may still need work. The first slide often needs the layout Title Slide. Some bullets may have to move in or out.</p><p>Headings from an .rtf or Word file can bring their own colour and font. <strong>Reset</strong> takes these away.</p>",
    "terms": terms("Demote", "Promote"),
    "steps": ["Give each slide the layout in the task.", "Click at the start of the bullet, before the first letter.", "Press <kbd>Tab</kbd> to demote it, or <kbd>Shift</kbd> + <kbd>Tab</kbd> to promote it.", "If a slide has a different colour or font, click <strong>Home</strong>, then <strong>Reset</strong>."],
    "powerpoint": {**LEVELS, "note": LEVELS["note"] + " For Reset, click <strong>" + RESET["path"].replace(" > ", "</strong> &gt; <strong>") + "</strong>."}, "excel": TIP_WORDS, "images": [img("demote-and-promote")],
    "example": {"title": "In and out", "intro": "<p>Make <strong>Oats</strong> and <strong>Hay</strong> sub-bullets of <strong>Feed the horses</strong>. Then promote Hay again.</p>",
                "deck": deck(slide("Morning jobs", "Feed the horses", "Oats", "Hay", "Sweep the yard"), tools=["list"]),
                "explain": ["Tab moved each line in one level.", "Shift + Tab moved Hay out again.", "The words did not change. Only their level did."]},
    "mistakes": [{"wrong": "Typing spaces in front of a bullet to move it in", "why": "It only looks like a sub-bullet. PowerPoint still has it at level 1.", "right": "Press Tab at the start of the line"}],
    "practice": [
        task("Easy", "One level in", "<p>Make <strong>Bring a pen</strong> a sub-bullet.</p>", deck(slide("The test", "It is in Room 3", "Bring a pen"), tools=["list"]), [slide("The test", "It is in Room 3", sub("Bring a pen"))], "<p>Click before the B, then press Tab.</p>"),
        task("Medium", "Layout and levels", "<ol><li>Give slide 1 the layout <strong>Title Slide</strong>.</li><li>On slide 2, promote <strong>Ropes</strong>.</li></ol>", deck(slide("Climbing Club", "For all ages"), slide("What we have", "Helmets", sub("Ropes")), tools=["layout", "list"]),
             [first("Climbing Club", "For all ages"), slide("What we have", "Helmets", "Ropes")], "<p>Ropes was one level too low. Shift + Tab moves it out.</p>")],
    "remember": REM[6]})

(PC / "notes-1.json").write_text(json.dumps({
    "title": "Section 1 Notes: Slides from a Text File",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 1: the presentation task, layouts, text files and outlines, Slides from Outline, checking an import, and bullet levels, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
