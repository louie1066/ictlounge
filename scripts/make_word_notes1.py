"""Builds content/word-course/notes-1.json (Word Basic, Section 1 notes). Run: python3 scripts/make_word_notes1.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import ENTER, MOVE, REM, SAVE, T, UNDO, WC, COUNT, doc, img, lock


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


C = []
C.append({
    "id": "what-a-word-processor-is", "lesson": "what-a-word-processor-is", "title": "What a word processor is",
    "intro": "<p>A word processor is a program for writing. You type on a page on the screen, and you can change anything you wrote without starting again.</p>"
             "<p>Microsoft Word is a word processor. Each letter, report or notice you make with it is a document.</p>",
    "terms": terms("Word processor", "Document"),
    "steps": ["Open Word and choose a blank document.", "Type your words. Do not worry about mistakes yet.", "Read what you wrote and change anything you like.", "Save the document, then print it or share it."],
    "images": [img("handwritten-vs-word")],
    "example": {"title": "Change one word", "intro": "<p>The match is on Sunday, not Saturday. Change the day and watch the rest of the line move.</p>",
                "doc": doc("The match is on Saturday at the big field. Bring a hat and some water."),
                "explain": ["Click just after the word Saturday and press <kbd>Backspace</kbd> until it has gone.", "Type <strong>Sunday</strong>.", "The words after it move to fit, so there is no gap."]},
    "mistakes": [{"wrong": "Typing a whole letter again to fix one word", "why": "A document can be changed as often as you like. Fix the word and keep the rest.", "right": "Click beside the word and change it"}],
    "practice": [
        task("Easy", "Change the animal", "<p>Change <strong>rabbit</strong> to <strong>hamster</strong>.</p>", doc("My pet is a rabbit called Pepper."), ["My pet is a hamster called Pepper."],
             "<p>Click after the t in rabbit, press Backspace six times and type hamster.</p>"),
        task("Medium", "New time, new place", "<p>The chess club has moved. It now meets at <strong>four</strong> in the <strong>library</strong>.</p>", doc(lock("Chess club"), "We meet at three in the hall."), ["Chess club", "We meet at four in the library."],
             "<p>Change <strong>three</strong> to four and <strong>hall</strong> to library. The other words stay.</p>")],
    "remember": REM[1]})
C.append({
    "id": "the-word-window", "lesson": "the-word-window", "title": "The Word window",
    "intro": "<p>The white page is where you write. The tools sit around it.</p><ul><li>The <strong>ribbon</strong> at the top holds buttons, sorted into tabs such as Home and Insert.</li><li>The <strong>cursor</strong> on the page shows where your typing will go.</li><li>The <strong>status bar</strong> at the bottom can show the page number and the word count.</li></ul>",
    "terms": terms("Ribbon", "Cursor", "Status bar"),
    "steps": ["Look for the tabs at the top. Home has the tools you use most.", "Click the page to put the cursor there.", "Type a few words.", "Look at the status bar to see how many words you have."],
    "word": COUNT, "images": [img("word-window")],
    "example": {"title": "Watch the word count", "intro": "<p>The page has 5 words. Add three more words and look at the status bar.</p>",
                "doc": doc("The sky is very blue"), "explain": ["Click at the end of the line, type a space, and then your words.", "The status bar counts up as you finish each word.", "It counts words, not letters."]},
    "mistakes": [{"wrong": "Typing without looking at the cursor", "why": "Your words can land in the middle of another word.", "right": "Click the right place first, then type"}],
    "practice": [
        task("Easy", "In the right place", "<p>Type <strong>Tom</strong> after the word <strong>brother</strong>, with a space before it.</p>", doc("My brother plays the drums."), ["My brother Tom plays the drums."],
             "<p>Click just after the r in brother, then type a space and Tom.</p>"),
        task("Medium", "Exactly ten words", "<p>Add words to the end so the status bar shows <strong>10 words</strong>.</p>", doc("On Sunday we went to the"), ["On Sunday we went to the beach with our friends."],
             "<p>The page starts with 6 words, so you need 4 more. Your words can be different from these.</p>")],
    "remember": REM[2]})
C.append({
    "id": "typing-and-word-wrap", "lesson": "typing-and-word-wrap", "title": "Typing, word wrap and Enter",
    "intro": "<p>When a line is full, Word moves the next word down by itself. This is <strong>word wrap</strong>.</p><p>You press <kbd>Enter</kbd> only when you want a new <strong>paragraph</strong>. If you press it at the end of every line, the text looks broken as soon as the page or the words change.</p>",
    "terms": terms("Word wrap", "Paragraph"),
    "steps": ["Type your first idea without pressing Enter. Let the lines wrap.", "At the end of the idea, press <kbd>Enter</kbd> once.", "Type your next idea. It is now a new paragraph."],
    "word": ENTER, "images": [img("word-wrap"), img("enter-starts-a-paragraph")],
    "example": {"title": "Good and bad line endings", "intro": "<p>Click <strong>Narrow page</strong>. Then click <strong>\u00b6</strong> to see where Enter was pressed.</p>",
                "doc": doc("This paragraph was typed without pressing Enter, so it fits the page at any width.", "This one was typed", "with Enter on each line,", "so it stays in short pieces.", resize=True),
                "explain": ["The first paragraph wraps to fit the page.", "The last three lines are three separate paragraphs, so they never join up.", "The sign \u00b6 marks the end of each paragraph. It does not print."]},
    "mistakes": [{"wrong": "Enter at the end of every line", "why": "Each line becomes its own paragraph, with gaps in the wrong places.", "right": "Enter at the end of each paragraph"},
                 {"wrong": "Enter twice between paragraphs", "why": "Word usually leaves a small gap by itself, so the empty line is not needed.", "right": "Enter once between paragraphs"}],
    "practice": [
        task("Easy", "Join two lines", "<p>These two lines should be one sentence. Join them.</p>", doc("The museum is closed", "on Mondays."), ["The museum is closed on Mondays."],
             "<p>Click before the o in on, press Backspace, then type a space.</p>"),
        task("Medium", "Split into two", "<p>This text has two ideas. Start a new paragraph before the word <strong>Dogs</strong>.</p>", doc("Cats sleep for much of the day. Dogs like a long walk."), ["Cats sleep for much of the day.", "Dogs like a long walk."],
             "<p>Click just before the D in Dogs and press Enter. If a space is left at the end of the first paragraph, it does no harm.</p>"),
        task("Challenge", "Tidy the notice", "<p>Fix this notice so it has two paragraphs and no empty lines: one about the sale, one about the money.</p>", doc("Our cake sale is", "on Thursday at noon.", "", "The money goes to the animal", "shelter."), ["Our cake sale is on Thursday at noon.", "The money goes to the animal shelter."],
             "<p>Join lines 1 and 2, delete the empty line, then join the last two lines.</p>")],
    "remember": REM[3]})
C.append({
    "id": "moving-the-cursor-and-fixing-mistakes", "lesson": "moving-the-cursor-and-fixing-mistakes", "title": "Moving the cursor, Backspace and Delete",
    "intro": "<p>To fix something, first move the cursor next to it. Then choose the right key: <kbd>Backspace</kbd> removes what is before the cursor and <kbd>Delete</kbd> removes what is after it.</p>",
    "terms": terms("Backspace", "Delete"),
    "steps": ["Find the wrong letter.", "Click next to it, or use the arrow keys to get there.", "If the letter is on the left of the cursor, press <kbd>Backspace</kbd>.", "If it is on the right, press <kbd>Delete</kbd>.", "Type the right letter if one is missing."],
    "word": MOVE, "images": [img("moving-the-cursor"), img("backspace-and-delete")],
    "example": {"title": "Two ways to fix one letter", "intro": "<p>Fix <strong>rainn</strong> with Backspace and <strong>ssnow</strong> with Delete.</p>",
                "doc": doc("We had rainn on Monday and ssnow on Tuesday."),
                "explain": ["Click after the second n in rainn and press <kbd>Backspace</kbd>.", "Click before the first s in ssnow and press <kbd>Delete</kbd>.", "On a phone, use the Delete button under the page."]},
    "mistakes": [{"wrong": "Holding Backspace to go back to an old mistake", "why": "It deletes all the good words on the way.", "right": "Click next to the mistake, then fix it"}],
    "practice": [
        task("Easy", "One letter too many", "<p>Fix the two words with an extra letter.</p>", doc("I like orangge juice and tooast."), ["I like orange juice and toast."],
             "<p>Take one g out of orangge and one o out of tooast.</p>"),
        task("Medium", "Start and end", "<p>Type <strong>Hello!</strong> as a new line at the top, and <strong>Goodbye!</strong> as a new line at the end.</p>", doc("My name is Kofi."), ["Hello!", "My name is Kofi.", "Goodbye!"],
             "<p>Press Ctrl + Home, type Hello! and press Enter. Then press Ctrl + End, press Enter and type Goodbye!</p>")],
    "remember": REM[4]})
C.append({
    "id": "undo-and-redo", "lesson": "undo-and-redo", "title": "Undo and Redo",
    "intro": "<p>Undo takes back the last thing you did. You can press it again and again to go back more steps. If you go back too far, Redo steps forward again.</p>",
    "terms": terms("Undo"),
    "steps": ["Something went wrong? Stop typing.", "Press <kbd>Ctrl</kbd> + <kbd>Z</kbd>. Look at the page.", "Not back far enough? Press it again.", "Too far? Press <kbd>Ctrl</kbd> + <kbd>Y</kbd>."],
    "word": {**UNDO, "note": UNDO["note"] + " To redo, press <kbd>Ctrl</kbd> + <kbd>Y</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>Y</kbd>)."}, "images": [img("undo-and-redo")],
    "example": {"title": "Back and forward", "intro": "<p>Three lines were typed one after the other. Click <strong>Undo</strong> twice, then <strong>Redo</strong> twice.</p>",
                "doc": doc("Pack the tent", "Pack the food", "Pack the map", history=[["Pack the tent"], ["Pack the tent", "Pack the food"]]),
                "explain": ["Each Undo takes away the last line that is left.", "Each Redo brings one line back.", "Type something new after an Undo and the Redo button turns off."]},
    "mistakes": [{"wrong": "Undo, then type, then Redo", "why": "Once you type something new, there is nothing left to redo.", "right": "Undo, then Redo straight away"}],
    "practice": [
        task("Easy", "Bring back the line", "<p>Someone just deleted the last line. Undo it.</p>", doc("Feed the fish", history=[["Feed the fish", "Water the plants"]]), ["Feed the fish", "Water the plants"],
             "<p>Click Undo once, or press Ctrl + Z.</p>"),
        task("Medium", "One step too far", "<p>Click <strong>Undo</strong> until the page stops changing. Then use <strong>Redo</strong> to get back to <strong>two</strong> lines.</p>", doc("Red", "Yellow", "Purple", history=[["Red"], ["Red", "Yellow"]]), ["Red", "Yellow"],
             "<p>Undo twice leaves only Red. Redo once brings back Yellow.</p>")],
    "remember": REM[5]})
C.append({
    "id": "saving-your-work", "lesson": "saving-your-work", "title": "Saving your work",
    "intro": "<p>Saving keeps your document so you can open it again. Choose a clear name and a sensible folder the first time. After that, save often.</p><p>For a file kept in OneDrive, AutoSave can do this for you.</p>",
    "terms": terms(".docx", "AutoSave"),
    "steps": ["Press <kbd>Ctrl</kbd> + <kbd>S</kbd>.", "Type a name that says what is in the file.", "Choose the folder it belongs in.", "Click Save. Word adds .docx for you.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd> again after each bit of work."],
    "word": SAVE, "images": [img("file-name-and-folder"), img("autosave")],
    "example": {"title": "Save, change, save again", "intro": "<p>Save this page in Documents. Then type a word and look at the blue bar at the top. Save again.</p>",
                "doc": doc("Shopping for the picnic: bread, cheese and grapes.", save={"folders": ["Documents", "OneDrive - Home"], "name": "Document1"}),
                "explain": ["After the first save, the bar shows the file name.", "When you type, it says <strong>Changes not saved</strong> until you save again.", "Use <strong>Save As</strong> to choose the OneDrive folder. Then your changes are saved for you."]},
    "mistakes": [{"wrong": "Document1", "why": "This name does not say what is in the file.", "right": "picnic-shopping-list"}, {"wrong": "homework 3/4", "why": "A file name on Windows cannot have a / in it.", "right": "homework-3-april"}],
    "practice": [
        task("Easy", "A clear name", "<p>Save this page with a name that says what is in it, in the <strong>Recipes</strong> folder.</p>", doc("Pancakes: mix flour, eggs and milk.", save={"folders": ["Documents", "Recipes"], "name": "Document1"}), ["Pancakes: mix flour, eggs and milk."],
             "<p>The words on the page stay the same. A good name is <strong>pancake-recipe</strong>. The blue bar should say <strong>Saved to Recipes</strong>.</p>"),
        task("Medium", "Change it and save again", "<p>Save the page as <strong>bus-times</strong> in Documents. Then change <strong>8:10</strong> to <strong>8:25</strong> and save again.</p>", doc("The first bus is at 8:10.", save={"folders": ["Documents", "School"], "name": "Document1"}), ["The first bus is at 8:25."],
             "<p>The second time, Ctrl + S saves straight away and does not ask for a name. The blue bar should not say <strong>Changes not saved</strong>.</p>")],
    "remember": REM[6]})

(WC / "notes-1.json").write_text(json.dumps({
    "title": "Section 1 Notes: Meet Word",
    "summary": "Detailed notes for Word Basic Section 1: what a word processor is, the Word window, typing and word wrap, moving the cursor, fixing mistakes, undo and redo, and saving, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
