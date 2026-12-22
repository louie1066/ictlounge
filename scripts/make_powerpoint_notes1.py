"""Builds content/powerpoint-course/notes-1.json (PowerPoint Basic, Section 1 notes). Run: python3 scripts/make_powerpoint_notes1.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_section1 import ADD, NOTES, PC, REM, RUN, SAVE, T, UNDO, deck, first, img, slide


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": deck(*solution), "explain": explain}


C = []
C.append({
    "id": "what-a-presentation-is", "lesson": "what-a-presentation-is", "title": "What a presentation is",
    "intro": "<p>A presentation is a talk with slides. The slides show the main points and pictures. The speaker explains them.</p><p>Microsoft PowerPoint is a program for making slides and showing them on a big screen.</p>",
    "terms": terms("Presentation", "Slide", "Audience"),
    "steps": ["Think about who will watch. What do they need to know?", "Choose a few main ideas.", "Give each idea its own slide, with only a few words.", "Practise what you will say for each slide."],
    "images": [img("what-a-presentation-is")],
    "example": {"title": "Words on the slide, words you say", "intro": "<p>Look at both slides. Then add one more short point to slide 2.</p>",
                "deck": deck(first("Our Street Party", "By Elif"), slide("What we need", "Tables", "Music"), tools=[]),
                "explain": ["Slide 2 has single words, not long sentences.", "Elif can say who will bring the tables. She does not need to write it.", "The audience can read the slide in a few seconds and then listen to her."]},
    "mistakes": [{"wrong": "The whole talk typed on the slides", "why": "People read ahead and stop listening to you.", "right": "A few short points on each slide"},
                 {"wrong": "Reading the slide out word for word", "why": "The audience can read it without you.", "right": "Say more than the slide says"}],
    "practice": [
        task("Easy", "Change the animal", "<p>The talk is about parrots. Change <strong>hamsters</strong> to <strong>parrots</strong> in the title.</p>", deck(first("All about hamsters", "By Ravi"), tools=[]), [first("All about parrots", "By Ravi")],
             "<p>Click after the last s in hamsters, press Backspace eight times and type parrots.</p>"),
        task("Medium", "Shorter points", "<p>The first point is too long. Change it to <strong>Bring a torch</strong>.</p>", deck(slide("Night walk", "Please do not forget that everyone should bring a torch", "Wear warm socks"), tools=[]), [slide("Night walk", "Bring a torch", "Wear warm socks")],
             "<p>Three words are enough for the slide. You can say the rest.</p>")],
    "remember": REM[1]})
C.append({
    "id": "the-powerpoint-window", "lesson": "the-powerpoint-window", "title": "The PowerPoint window",
    "intro": "<p>You work on one slide at a time, in the middle of the window.</p><ul><li>The <strong>ribbon</strong> at the top holds buttons, sorted into tabs such as Home and Insert.</li><li>The <strong>thumbnails</strong> on the left show all your slides in order.</li>"
             "<li>The <strong>notes pane</strong> under the slide is for words that help the speaker.</li></ul>",
    "terms": terms("Ribbon", "Thumbnail", "Notes pane"),
    "steps": ["Find the tabs at the top. Home has the tools you use most.", "Look at the thumbnails. The open slide has a coloured line around it.", "Click another thumbnail to open that slide.", "Click Notes at the bottom if you cannot see the notes pane."],
    "powerpoint": NOTES, "images": [img("powerpoint-window")],
    "example": {"title": "Find a slide", "intro": "<p>Use the thumbnails to find the slide about food. Then look at the bottom bar to see its number.</p>",
                "deck": deck(first("Sports Day", "Class 9"), slide("Races", "Sack race", "Long run"), slide("Food", "Fruit", "Sandwiches"), slide("Prizes", "A cup for the winners"), tools=[]),
                "explain": ["Food is slide 3.", "The big slide changed when you clicked, but nothing on the slides changed.", "Clicking a thumbnail is safe. It only opens the slide."]},
    "mistakes": [{"wrong": "Notes for yourself typed on the slide", "why": "Everyone in the room will read them.", "right": "Notes for yourself typed in the notes pane"}],
    "practice": [
        task("Easy", "Fix the last slide", "<p>The last slide should say <strong>Friday</strong>, not Thursday. Find it and change it.</p>", deck(first("Book Swap", "By Hana"), slide("What to bring", "Two books"), slide("When", "Thursday at noon"), tools=[]),
             [first("Book Swap", "By Hana"), slide("What to bring", "Two books"), slide("When", "Friday at noon")], "<p>It is slide 3. Click its thumbnail first, then change the word.</p>"),
        task("Medium", "Clean up the slides", "<p>Two slides have a note that is only for the speaker. Find both notes and delete them.</p>", deck(slide("My town", "A river", "Wait for quiet first"), slide("My street", "Ten houses", "Show them the photo now"), tools=[]),
             [slide("My town", "A river"), slide("My street", "Ten houses")], "<p>The notes are <strong>Wait for quiet first</strong> and <strong>Show them the photo now</strong>. In PowerPoint they belong in the notes pane.</p>")],
    "remember": REM[2]})
C.append({
    "id": "typing-in-placeholders", "lesson": "typing-in-placeholders", "title": "Placeholders, Undo and Redo",
    "intro": "<p>A new slide has boxes with grey words such as <strong>Click to add title</strong>. These boxes are <strong>placeholders</strong>. Each one already has a good size and place for its text.</p><p>If something goes wrong, <strong>Undo</strong> takes you one step back.</p>",
    "terms": terms("Placeholder", "Title slide", "Undo"),
    "steps": ["Click a placeholder. The grey words go away.", "Type your text.", "In the box for points, press <kbd>Enter</kbd> after each point.", "Made a mistake? Press <kbd>Ctrl</kbd> + <kbd>Z</kbd>.", "Went back too far? Press <kbd>Ctrl</kbd> + <kbd>Y</kbd>."],
    "powerpoint": UNDO, "images": [img("placeholders"), img("undo-and-redo-slides")],
    "example": {"title": "Title and points", "intro": "<p>Type a title. Then add a third point, undo it and redo it.</p>",
                "deck": deck(slide("", "Pack your bag", "Set the alarm"), tools=[]),
                "explain": ["The title box is the wide one at the top.", "Each time you press Enter in the lower box, a new point starts with its own dot.", "One Undo works for the title and for the points."]},
    "mistakes": [{"wrong": "The title typed in the box for the points", "why": "PowerPoint then thinks that the slide has no title. A screen reader, which reads slides aloud for people who cannot see them, needs the title too.", "right": "The title typed in the title placeholder"}],
    "practice": [
        task("Easy", "A title slide", "<p>Type the title <strong>Life in a Pond</strong> and the subtitle <strong>By Kofi</strong>.</p>", deck(first(), tools=[]), [first("Life in a Pond", "By Kofi")],
             "<p>Click each box and type. The grey words go away by themselves.</p>"),
        task("Medium", "Undo to the right place", "<p>Someone deleted a point and then changed the title. Click <strong>Undo</strong> until the slide has the title <strong>Fruit salad</strong> and three points.</p>",
             deck(slide("Salad", "Apples", "Grapes"), tools=[], history=[[slide("Fruit salad", "Apples", "Grapes", "Pears")], [slide("Fruit salad", "Apples", "Grapes")]]), [slide("Fruit salad", "Apples", "Grapes", "Pears")],
             "<p>Click Undo twice. The first click brings back the title, and the second click brings back Pears.</p>")],
    "remember": REM[3]})
C.append({
    "id": "adding-slides", "lesson": "adding-slides", "title": "Adding slides and moving between them",
    "intro": "<p>Give each idea its own slide. A new slide goes after the slide that is open, so open the right slide first.</p>",
    "terms": [],
    "steps": ["Click the thumbnail of the slide that should come before the new one.", "Press <kbd>Ctrl</kbd> + <kbd>M</kbd>.", "Type the title and the points.", "Click a thumbnail, or press <kbd>Page Up</kbd> and <kbd>Page Down</kbd>, to go to other slides."],
    "powerpoint": ADD, "images": [img("where-a-new-slide-goes")],
    "example": {"title": "Before the last slide", "intro": "<p>Open slide 2 and add a slide. It should come before <strong>The end</strong>.</p>",
                "deck": deck(first("A Day at Sea", "By Finn"), slide("Morning", "We saw dolphins"), slide("The end", "Thank you"), tools=["new"]),
                "explain": ["Slide 2 was open, so the new slide is slide 3.", "The end has moved down to slide 4.", "If the slide is in the wrong place, press <kbd>Ctrl</kbd> + <kbd>Z</kbd> and try again."]},
    "mistakes": [{"wrong": "Adding a slide without looking which one is open", "why": "The new slide can land in the wrong place.", "right": "Click the slide that comes before it, then add"}],
    "practice": [
        task("Easy", "One more at the end", "<p>Add a slide at the end with the title <strong>Thank you</strong>.</p>", deck(first("My New Bike", "By Lea"), slide("What it is like", "Blue", "Fast"), tools=["new"]),
             [first("My New Bike", "By Lea"), slide("What it is like", "Blue", "Fast"), slide("Thank you")], "<p>Open slide 2 first, then press Ctrl + M. Slide 3 has only a title, and that is fine.</p>"),
        task("Medium", "Split the slide", "<p>Slide 1 has two ideas. Give <strong>What it drinks</strong> its own slide, with the point <strong>Clean water</strong>.</p>", deck(slide("What it eats", "Seeds", "What it drinks", "Clean water"), tools=["new"]),
             [slide("What it eats", "Seeds"), slide("What it drinks", "Clean water")], "<p>Delete the last two lines, add a slide and type them there. The first line becomes the title.</p>")],
    "remember": REM[4]})
C.append({
    "id": "running-the-slide-show", "lesson": "running-the-slide-show", "title": "Running the slide show",
    "intro": "<p>The slide show is what your audience sees. The slide fills the screen, and the ribbon and thumbnails are hidden.</p>",
    "terms": terms("Slide show"),
    "steps": ["Press <kbd>F5</kbd> to start from the first slide, or <kbd>Shift</kbd> + <kbd>F5</kbd> to start from the slide that is open.", "Click, or press the <kbd>Right arrow</kbd> or the space bar, for the next slide.", "Press the <kbd>Left arrow</kbd> to go back.", "Press <kbd>Esc</kbd> to end the show."],
    "powerpoint": RUN, "images": [img("slide-show")],
    "example": {"title": "Try all the keys", "intro": "<p>Click the slide and press <kbd>F5</kbd>. Go forward, go back and end the show. Then open slide 3 and press <kbd>Shift</kbd> + <kbd>F5</kbd>.</p>",
                "deck": deck(first("Lost Umbrellas", "A short talk"), slide("Where we find them", "On the bus", "In the hall"), slide("What to do", "Ask at the office")),
                "explain": ["F5 started with Lost Umbrellas.", "Shift + F5 started with slide 3.", "After the last slide there is a black screen. One more click ends the show."]},
    "mistakes": [{"wrong": "Giving a talk while the ribbon and thumbnails are showing", "why": "The slide is small, and everyone can see what comes next.", "right": "Start the slide show before you begin"},
                 {"wrong": "Running the show for the first time in front of the audience", "why": "You may find an empty slide or a slip when it is too late to fix it.", "right": "Run the whole show before the day"}],
    "practice": [
        task("Easy", "Spot the slip", "<p>Run the show and look for a spelling slip. End the show and fix it.</p>", deck(first("Our Trip to the Lake", "By Yuki"), slide("What we saw", "Ducks", "A sailing baot")),
             [first("Our Trip to the Lake", "By Yuki"), slide("What we saw", "Ducks", "A sailing boat")], "<p>On slide 2, <strong>baot</strong> should be <strong>boat</strong>. Big slides make slips easy to see.</p>"),
        task("Medium", "The empty slide", "<p>Run the show and find the empty slide. Give it the title <strong>What it costs</strong> and the point <strong>It is free</strong>. Then run the show again.</p>", deck(first("Chess Club", "By Eli"), slide(), slide("When", "Tuesdays at four")),
             [first("Chess Club", "By Eli"), slide("What it costs", "It is free"), slide("When", "Tuesdays at four")], "<p>The empty slide was slide 2.</p>")],
    "remember": REM[5]})
C.append({
    "id": "saving-a-presentation", "lesson": "saving-a-presentation", "title": "Saving a presentation",
    "intro": "<p>Saving keeps your slides so you can open them again. Choose a clear name and a sensible folder the first time. After that, save often.</p><p>For a file kept in OneDrive, AutoSave can do this for you.</p>",
    "terms": terms(".pptx", "AutoSave"),
    "steps": ["Press <kbd>Ctrl</kbd> + <kbd>S</kbd>.", "Type a name that says what is in the file.", "Choose the folder it belongs in.", "Click Save. PowerPoint adds .pptx for you.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd> again after each bit of work."],
    "powerpoint": SAVE, "images": [img("pptx-file-name"), img("autosave-slides")],
    "example": {"title": "Save, change, save again", "intro": "<p>Save these slides in Documents. Then add a word and look at the red bar at the top. Save again.</p>",
                "deck": deck(first("Picnic Plan", "Saturday"), save={"folders": ["Documents", "OneDrive - Home"], "name": "Presentation1"}),
                "explain": ["After the first save, the bar shows the file name.", "When you type, it says <strong>Changes not saved</strong> until you save again.", "Use <strong>Save As</strong> to choose the OneDrive folder. Then your changes are saved for you."]},
    "mistakes": [{"wrong": "Presentation1", "why": "This name does not say what is in the file.", "right": "picnic-plan"}, {"wrong": "talk 3/4", "why": "A file name on Windows cannot have a / in it.", "right": "talk-3-april"}],
    "practice": [
        task("Easy", "A clear name", "<p>Save this presentation with a name that says what is in it, in the <strong>Science</strong> folder.</p>", deck(first("How Magnets Work", "By Tara"), save={"folders": ["Documents", "Science"], "name": "Presentation1"}), [first("How Magnets Work", "By Tara")],
             "<p>The slide stays the same. A good name is <strong>magnets-talk</strong>. The red bar should say <strong>Saved to Science</strong>.</p>"),
        task("Medium", "Change it and save again", "<p>Save the presentation as <strong>bus-trip</strong> in Documents. Then change <strong>8:10</strong> to <strong>8:25</strong> and save again.</p>", deck(slide("Bus trip", "We leave at 8:10"), save={"folders": ["Documents", "School"], "name": "Presentation1"}), [slide("Bus trip", "We leave at 8:25")],
             "<p>The second time, Ctrl + S saves straight away and does not ask for a name. The red bar should not say <strong>Changes not saved</strong>.</p>")],
    "remember": REM[6]})

(PC / "notes-1.json").write_text(json.dumps({
    "title": "Section 1 Notes: Meet PowerPoint",
    "summary": "Detailed notes for PowerPoint Basic Section 1: what a presentation is, the PowerPoint window, placeholders, undo and redo, adding slides, the slide show, and saving, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
