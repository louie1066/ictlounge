"""Builds content/word-course/section-1.json (Word Basic, Section 1 Meet Word). Run: python3 scripts/make_word_section1.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes1.py. Practice files: scripts/make_word_practice.py.

Tasks: "doc" is the starting page ({"paras": [...]}), "solution" the finished page, one line for each paragraph (see js/word-course.js).
Checked on 22 Dec 2026 against Microsoft support: Keyboard shortcuts in Word (Ctrl + S, Z, Y, N, Home, End), Common Office for Mac keyboard
shortcuts (Command + S, Z, Y), Undo, redo, or repeat an action, What is AutoSave, Show word count. Forward delete on a Mac (Fn + Delete):
Apple support, Mac keyboard shortcuts."""
import json
from pathlib import Path

from make_word_diagrams import ALT

WC = Path(__file__).resolve().parent.parent / "content" / "word-course"


def img(name):
    return {"src": f"word-course/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def doc(*paras, **kw):
    return {"paras": list(paras), **kw}


def lock(t):
    return {"t": t, "lock": True}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}   # is_ -> "is"


NO_BLANK = chk("no_blank_lines", "There are no empty lines between the paragraphs", "Your page has {got} empty line(s). Click on the empty line and press Backspace.")


# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Word processor": "A program for typing, changing and printing documents.",
    "Document": "A file you make in Word, such as a letter or a report.",
    "Ribbon": "The strip of tabs and buttons across the top of Word.",
    "Cursor": "The blinking line that shows where your typing will appear.",
    "Status bar": "The bar at the bottom that can show the page number and word count.",
    "Word wrap": "Word moves to the next line by itself when a line is full.",
    "Paragraph": "A block of text that ends when you press Enter.",
    "Backspace": "The key that removes the character before the cursor.",
    "Delete": "The key that removes the character after the cursor.",
    "Undo": "Takes back the last thing you did.",
    "AutoSave": "Saves your changes for you while you work on a file kept online in OneDrive.",
    ".docx": "The ending of a normal Word file name.",
}
REM = {
    1: ["You can change a document as many times as you like before you print or share it."],
    2: ["The ribbon holds the tools.", "The cursor shows where your typing will go."],
    3: ["Let Word start new lines for you.", "Press Enter only to start a new paragraph."],
    4: ["Backspace removes the character before the cursor.", "Delete removes the character after it."],
    5: ["Press Ctrl + Z to undo.", "Press Ctrl + Y to redo."],
    6: ["Press Ctrl + S to save.", "Give each file a name that says what is in it."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
NEW = {"path": "File > New > Blank document", "win": "Ctrl + N", "mac": "Command + N",
       "note": "Use the keys in Word itself. In a web browser, <kbd>Ctrl</kbd> + <kbd>N</kbd> opens a new browser window instead."}
COUNT = {"mouse": "click the word count on the status bar to see more, such as the number of paragraphs.",
         "note": "If you select some words first, the status bar counts only those words and shows the total too."}
ENTER = {"win": "Enter", "mac": "Return",
         "note": "Word usually leaves a small gap after each paragraph, so you do not need an empty line between them."}
MOVE = {"win": "Ctrl + Home (start of the document)", "mac": "Command + Home (on a MacBook, Command + Fn + Left arrow)",
        "note": "For the end of the document, use <kbd>End</kbd> in place of <kbd>Home</kbd>. On a MacBook that is <kbd>Command</kbd> + <kbd>Fn</kbd> + <kbd>Right arrow</kbd>."}
BACK = {"win": "Backspace (before the cursor)",
        "mac": "Delete (before the cursor)",
        "note": "On Windows, <kbd>Delete</kbd> removes the character after the cursor. On a Mac, press <kbd>Fn</kbd> + <kbd>Delete</kbd> for that."}
UNDO = {"win": "Ctrl + Z", "mac": "Command + Z", "mouse": "click <strong>Undo</strong>, the curved arrow near the top of the window.",
        "note": "Press it again to go back more steps. Undo cannot take back saving a file."}
REDO = {"win": "Ctrl + Y", "mac": "Command + Y", "mouse": "click <strong>Redo</strong>, the arrow beside Undo. It appears after you have undone something."}
SAVE = {"path": "File > Save As", "win": "Ctrl + S", "mac": "Command + S",
        "note": "The first time you save, Word asks for a name and a place. After that, <kbd>Ctrl</kbd> + <kbd>S</kbd> saves the same file again. "
                "For a file in OneDrive, the menu says <strong>Save a Copy</strong> in place of Save As."}
AUTO = {"mouse": "look for the <strong>AutoSave</strong> switch at the top left of the window.",
        "note": "AutoSave needs a Microsoft 365 subscription and a file kept in OneDrive or SharePoint."}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    trip = doc("The school trip is on Monday. Bring a packed lunch and a bottle of water.")
    out.append({
        "id": "what-a-word-processor-is", "title": "What a Word Processor Is",
        "summary": "Find out what a word processor does, what people make with one, and why changing a word is so easy.",
        "steps": [
            {"type": "learn", "title": "Writing that is easy to change",
             "html": "<p>Think about writing a letter by hand. If you get a word wrong, you cross it out or start again on a new sheet.</p>"
                     "<p>A <strong>word processor</strong> lets you write on a computer, tablet or phone. You can change any word and the page still looks clean.</p><!--term-->"
                     "<p><strong>Microsoft Word</strong> is a word processor used in many schools and offices. A file you make with it is called a <strong>document</strong>.</p><!--term-->",
             "terms": [term("Word processor"), term("Document")], "image": img("handwritten-vs-word"),
             "after": "<p>People use Word to make many things:</p><ul><li>a student writes a science report</li><li>a club makes a notice for the wall</li><li>a shop writes a letter to a customer</li><li>a family makes an invitation to a party</li></ul>"},
            {"type": "quiz", "ask": "What is a word processor for?",
             "options": ["Typing, changing and printing documents", "Adding up long lists of numbers", "Taking and editing photos", "Looking up words in another language"],
             "answer": 0, "explain": "A word processor is a program for typing, changing and printing documents, such as letters and reports."},
            {"type": "learn", "title": "Change a word, the page stays tidy",
             "html": "<p>Here is a page to try. It works like a page in Word.</p>"
                     "<p>The trip has moved to <strong>Friday</strong>. Click just after the word <strong>Monday</strong>, press <kbd>Backspace</kbd> until the word has gone, then type <strong>Friday</strong>.</p>",
             "doc": trip,
             "after": "<p>The rest of the sentence moved along to fit your new word. On paper you would need to write it all again.</p>",
             "cheat": [{"code": "Click", "say": "Puts the cursor where you want to type"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You click before the word match and type the word football and a space. What happens to the words after it?",
             "doc": doc("The match starts at three. Please bring your boots."),
             "options": ["They move along to make room", "They are covered by the new word", "They are deleted", "They jump to a new page"],
             "answer": 0, "explain": "Word makes room for what you type. The page will say: The football match starts at three. Please bring your boots."},
            {"type": "fill", "ask": "Complete the sentences about Word.",
             "code": ["Word is a [[word processor]].", "A file you make in Word", "is a [[document]]."],
             "extra": ["photo", "web browser"],
             "explain": "Word is a word processor, and the files you make with it are documents."},
            {"type": "code", "title": "Find the mistake: the wrong day",
             "html": "<p>This club notice has the wrong day. The art club meets on <strong>Thursday</strong>, not Tuesday.</p><p>Change the day, then click <strong>Submit</strong>.</p>",
             "doc": doc(lock("Club news"), "The art club meets on Tuesday in Room 4."),
             "hint": "Click just after the y in Tuesday. Press Backspace until the word has gone, then type Thursday. Leave the rest of the sentence as it is.",
             "checks": [chk("text", "The notice says Thursday", "The notice should say Thursday. It says {got}.", para=2, has="Thursday"),
                        chk("text", "The word Tuesday has gone", "Tuesday is still on the page. Delete it.", lacks="Tuesday"),
                        chk("text", "The rest of the sentence is still there", "The sentence should be: The art club meets on Thursday in Room 4. It says {got}.", para=2, is_="The art club meets on Thursday in Room 4.")],
             "solution": ["Club news", "The art club meets on Thursday in Room 4."]},
            {"type": "code", "title": "Your turn: add to a list",
             "html": "<p>Add one more thing to this packing list.</p><ul><li>Click at the end of the word <strong>Paper</strong>.</li><li>Press <kbd>Enter</kbd> once to start a new line.</li><li>Type <strong>Pencils</strong>.</li></ul>",
             "doc": doc(lock("Things to bring to art club"), "An apron", "Paper"),
             "hint": "The cursor must be after the r in Paper before you press Enter. On a phone, use the Enter key on your keyboard.",
             "checks": [chk("text", "Paper is still in the list", "The third line should be Paper. It is {got}.", para=3, is_="Paper"),
                        chk("text", "Pencils is on its own line at the end", "The fourth line should be Pencils. It is {got}.", para=4, is_="Pencils"), NO_BLANK],
             "solution": ["Things to bring to art club", "An apron", "Paper", "Pencils"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "the-word-window", "title": "The Word Window",
        "summary": "Find the ribbon, the page, the cursor and the status bar, and learn what each one is for.",
        "steps": [
            {"type": "learn", "title": "Around the Word window",
             "html": "<p>When you open Word and choose a blank document, you see a white page with tools around it.</p>"
                     "<p>At the top is the <strong>ribbon</strong>. It has tabs such as Home, Insert and Layout. Click a tab to see its buttons.</p><!--term-->"
                     "<p>On the page is the <strong>cursor</strong>. Click the page to put the cursor there, then type.</p><!--term-->",
             "terms": [term("Ribbon"), term("Cursor")], "image": img("word-window"), "word": NEW},
            {"type": "quiz", "ask": "What does the cursor show you?",
             "options": ["Where your typing will appear", "How many pages you have", "Which words are spelled wrong", "When the file was last saved"],
             "answer": 0, "explain": "The cursor is the blinking line on the page. What you type appears there."},
            {"type": "learn", "title": "The status bar counts for you",
             "html": "<p>At the bottom of the window is the <strong>status bar</strong>. It can show which page you are on and how many words you have typed.</p><!--term-->"
                     "<p>Try it: type more words about the park and watch the number at the bottom of the page.</p>",
             "terms": [term("Status bar")], "doc": doc("Our park has a pond."),
             "after": "<p>The word count is useful when a teacher asks for, say, 200 words.</p>",
             "word": COUNT, "cheat": [{"code": "Ribbon", "say": "Tabs and buttons across the top of Word"}, {"code": "Status bar", "say": "Page number and word count at the bottom"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This is the whole page. What will the status bar show?",
             "doc": doc("Good luck in the race today!"),
             "options": ["6 words", "5 words", "7 words", "23 words"],
             "answer": 0, "explain": "Good, luck, in, the, race, today: that is 6 words. Word counts words, not letters."},
            {"type": "fill", "ask": "Complete the sentences about the Word window.",
             "code": ["The [[ribbon]] has the buttons.", "The [[cursor]] shows where", "you will type."],
             "extra": ["status bar", "page number"],
             "explain": "The ribbon across the top holds the tools. The cursor on the page shows where your typing will go."},
            {"type": "code", "title": "Find the mistake: typing in the wrong place",
             "html": "<p>Someone did not look at the cursor before typing. The name <strong>Sam</strong> landed in the middle of the word <strong>food</strong>.</p>"
                     "<ul><li>Take <strong>Sam</strong> out of the second line, so it says <strong>food</strong>.</li><li>Type <strong>Sam</strong> in the first line, before the full stop.</li></ul>",
             "doc": doc("My name is .", "My favourite foSamod is rice."),
             "hint": "Click after the m in foSamod and press Backspace three times. Then click just before the full stop in the first line and type Sam.",
             "checks": [chk("text", "The first line says My name is Sam.", "The first line should be: My name is Sam. It is {got}.", para=1, is_="My name is Sam."),
                        chk("text", "The second line says My favourite food is rice.", "The second line should be: My favourite food is rice. It is {got}.", para=2, is_="My favourite food is rice.")],
             "solution": ["My name is Sam.", "My favourite food is rice."]},
            {"type": "code", "title": "Your turn: reach 15 words",
             "html": "<p>Write about something you like to do. Keep typing until the status bar shows <strong>15 words</strong> or more.</p>",
             "doc": doc(""),
             "hint": "Say what you like to do, when you do it and who you do it with. Watch the word count at the bottom of the page.",
             "checks": [chk("words", "The page has 15 words or more", "Your page has {got} words. Keep going until it has 15.", min=15)],
             "solution": ["I like to ride my bike by the river every Sunday morning with my cousin and our dog."]},
        ]})

    # ---------- Lesson 3 ----------
    fair = "The village fair opens at ten on Saturday. There will be music, games and a cake stall. Children can paint a clay pot and take it home with them."
    out.append({
        "id": "typing-and-word-wrap", "title": "Typing and Word Wrap",
        "summary": "Keep typing and let Word start new lines for you. Learn when to press Enter and when not to.",
        "steps": [
            {"type": "learn", "title": "Word starts new lines for you",
             "html": "<p>What do you do when you reach the end of a line? Nothing! Just keep typing. When a word does not fit, Word moves it down to the next line. This is called <strong>word wrap</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Narrow page</strong> and watch the words move. Then click <strong>Wide page</strong>.</p>",
             "terms": [term("Word wrap")], "image": img("word-wrap"), "doc": doc(fair, resize=True),
             "after": "<p>Because nobody pressed Enter in the middle of the text, it always fits the page.</p>"},
            {"type": "quiz", "ask": "You are typing a long sentence and you reach the end of the line. What should you do?",
             "options": ["Keep typing", "Press Enter", "Press the space bar until you reach the next line", "Click on the next line"],
             "answer": 0, "explain": "Keep typing. Word wrap moves the next word down for you."},
            {"type": "learn", "title": "Enter starts a new paragraph",
             "html": "<p>A <strong>paragraph</strong> is a group of sentences about one idea. A heading or a name on its own line is a paragraph too.</p><!--term-->"
                     "<p>Press <kbd>Enter</kbd> when you want to start a new paragraph. Do not press it at the end of every line.</p>"
                     "<p>Try it: click at the end of the text, press <kbd>Enter</kbd> and type a new paragraph about the beans.</p>",
             "terms": [term("Paragraph")], "image": img("enter-starts-a-paragraph"), "doc": doc("We are growing beans in pots by the window. They need water every day."),
             "word": ENTER, "cheat": [{"code": "Enter", "say": "Starts a new paragraph (Mac: Return)"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "How many times was Enter pressed to type this page?",
             "doc": doc("Dear Aunt Mei,", "Thank you for the kite. We flew it on the beach all afternoon, and it went higher than the trees.", "Love from Leo"),
             "options": ["2 times", "1 time", "4 times", "Never"],
             "answer": 0, "explain": "There are three paragraphs, so Enter was pressed twice: after the first and after the second. The long paragraph wrapped by itself."},
            {"type": "fill", "ask": "Complete the sentences about new lines.",
             "code": ["[[Word wrap]] starts new lines.", "[[Enter]] starts a new", "paragraph."],
             "extra": ["Space bar", "Delete"],
             "explain": "Word wrap moves words to the next line for you. You press Enter only for a new paragraph."},
            {"type": "code", "title": "Find the mistake: Enter on every line",
             "html": "<p>Someone pressed <kbd>Enter</kbd> at the end of every line. This should be <strong>one</strong> paragraph.</p>"
                     "<p>Join the three lines. Click at the <strong>start</strong> of the second line, press <kbd>Backspace</kbd> to join it to the line above, then type a space. Do the same with the last line.</p>",
             "doc": doc("Our class is making", "a small garden behind", "the school library."),
             "hint": "You can press Home to go to the start of a line. After each Backspace, check there is a space between the two words.",
             "checks": [chk("paragraphs", "The page has one paragraph", "Your page has {got} paragraphs. Join them into one.", is_=1),
                        chk("text", "It says: Our class is making a small garden behind the school library.", "Check the words and the spaces between them. The page says {got}.", is_="Our class is making a small garden behind the school library.")],
             "solution": ["Our class is making a small garden behind the school library."]},
            {"type": "code", "title": "Your turn: two paragraphs",
             "html": "<p>Type these two paragraphs. Press <kbd>Enter</kbd> only once, after the first one.</p>"
                     "<ul><li>The library is open from nine to five. You can borrow six books at a time.</li><li>Please bring your library card with you.</li></ul>",
             "doc": doc(""),
             "hint": "Type the first two sentences without pressing Enter. Then press Enter once and type the last sentence.",
             "checks": [chk("paragraphs", "The page has two paragraphs", "Your page has {got} paragraph(s). It should have two.", is_=2),
                        chk("text", "The first paragraph is right", "The first paragraph should be: The library is open from nine to five. You can borrow six books at a time. It is {got}.", para=1, is_="The library is open from nine to five. You can borrow six books at a time."),
                        chk("text", "The second paragraph is right", "The second paragraph should be: Please bring your library card with you. It is {got}.", para=2, is_="Please bring your library card with you."), NO_BLANK],
             "solution": ["The library is open from nine to five. You can borrow six books at a time.", "Please bring your library card with you."]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "moving-the-cursor-and-fixing-mistakes", "title": "Moving the Cursor and Fixing Mistakes",
        "summary": "Move the cursor with the mouse or the keyboard, and fix mistakes with Backspace and Delete.",
        "steps": [
            {"type": "learn", "title": "Move to the right place first",
             "html": "<p>To change something, put the cursor next to it first. You can click with the mouse, or use the keys in the picture.</p>"
                     "<p>Try it: click the page. Press <kbd>Home</kbd> and <kbd>End</kbd>, then the arrow keys. Press <kbd>Ctrl</kbd> + <kbd>Home</kbd> to go to the start of the page.</p>",
             "image": img("moving-the-cursor"), "doc": doc("The bus leaves at eight.", "Please be at the gate by ten to eight.", "Wear your blue cap."),
             "after": "<p>On a phone, tap the page to move the cursor, or use the arrow buttons under the page.</p>",
             "word": MOVE,
             "cheat": [{"code": "Home / End", "say": "Start or end of the line"}, {"code": "Ctrl + Home", "say": "Start of the document"}, {"code": "Ctrl + End", "say": "End of the document"}]},
            {"type": "quiz", "ask": "Which key takes the cursor to the start of the line it is on?",
             "options": ["Home", "End", "Enter", "Backspace"],
             "answer": 0, "explain": "Home goes to the start of the line and End goes to the end of it. With Ctrl held down, they go to the start and end of the whole document."},
            {"type": "learn", "title": "Backspace or Delete?",
             "html": "<p>Two keys remove letters. The difference is the side they work on.</p>"
                     "<p><kbd>Backspace</kbd> works backwards, like a rubber that moves left.</p><!--term--><p><kbd>Delete</kbd> works on what comes next.</p><!--term-->"
                     "<p>Try it: fix <strong>satt</strong> with Backspace and <strong>mmat</strong> with Delete.</p>",
             "terms": [term("Backspace"), term("Delete")], "image": img("backspace-and-delete"), "doc": doc("The cat satt on the mmat."),
             "after": "<p>Phone keyboards have no Delete key, so there is a <strong>Delete</strong> button under the page on touch screens.</p>",
             "word": BACK,
             "cheat": [{"code": "Backspace", "say": "Removes the character before the cursor (Mac: Delete)"}, {"code": "Delete", "say": "Removes the character after the cursor (Mac: Fn + Delete)"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "The | mark shows the cursor: sun|flower. You press Delete once. What is left?",
             "options": ["sunlower", "suflower", "sunflowe", "unflower"],
             "answer": 0, "explain": "Delete removes the character after the cursor. That is the f, so you get sunlower. Backspace would remove the n."},
            {"type": "fill", "ask": "The | mark shows the cursor. Which key fixes each word?",
             "code": ["hous|se to house: [[Delete]]", "treee| to tree: [[Backspace]]"],
             "extra": ["Enter", "Home"],
             "explain": "In hous|se the extra s is after the cursor, so press Delete. In treee| the extra e is before the cursor, so press Backspace."},
            {"type": "code", "title": "Find the mistake: three typing slips",
             "html": "<p>There are three wrong words in this message. Find and fix them.</p><p>The message should say: <strong>Please bring your swimming kit and a towel on Friday.</strong></p>",
             "doc": doc("Plese bring your swimming kkit and a towwel on Friday."),
             "hint": "Look at the first word, the word after swimming and the word before on. Put the cursor beside the wrong letter, then use Backspace or Delete.",
             "checks": [chk("text", "The first word is Please", "The first word should be Please, with an a. The message says {got}.", has="Please"),
                        chk("text", "kkit is now kit", "Take one k out of kkit.", lacks="kkit"), chk("text", "towwel is now towel", "Take one w out of towwel.", lacks="towwel"),
                        chk("text", "The whole message is right", "The message should be: Please bring your swimming kit and a towel on Friday. It says {got}.", is_="Please bring your swimming kit and a towel on Friday.")],
             "solution": ["Please bring your swimming kit and a towel on Friday."]},
            {"type": "code", "title": "Your turn: update the party message",
             "html": "<p>The party plans have changed.</p><ul><li>It starts at <strong>5</strong> pm, not 4 pm.</li><li>It is in the <strong>big</strong> hall, not the small one.</li><li>Add a new last paragraph: <strong>See you there!</strong></li></ul>",
             "doc": doc("The party is at 4 pm in the small hall.", "There will be games and pizza."),
             "hint": "Fix the first line with Backspace or Delete. Then press Ctrl + End to jump to the end, press Enter and type the new line.",
             "checks": [chk("text", "The first line has the new time and hall", "The first line should be: The party is at 5 pm in the big hall. It is {got}.", para=1, is_="The party is at 5 pm in the big hall."),
                        chk("text", "The second line has not changed", "The second line should be: There will be games and pizza. It is {got}.", para=2, is_="There will be games and pizza."),
                        chk("text", "The last line says See you there!", "The third line should be: See you there! It is {got}.", para=3, has="See you there"), NO_BLANK],
             "solution": ["The party is at 5 pm in the big hall.", "There will be games and pizza.", "See you there!"]},
        ]})

    # ---------- Lesson 5 ----------
    visit = ["Our visit to the farm", "We fed the goats and held a baby chick.", "Then we had lunch in the barn."]
    sale = ["Toy sale on Sunday", "It starts at ten.", "All toys cost two dollars."]
    out.append({
        "id": "undo-and-redo", "title": "Undo and Redo",
        "summary": "Take back a mistake with Undo, and bring it back again with Redo.",
        "steps": [
            {"type": "learn", "title": "Undo takes a step back",
             "html": "<p>Everyone makes mistakes. Perhaps you deleted a whole line by accident. <strong>Undo</strong> takes back the last thing you did.</p><!--term-->"
                     "<p>Try it: add a few words to the page, then press <kbd>Ctrl</kbd> + <kbd>Z</kbd> or click <strong>Undo</strong>. Press it again to go back one more step.</p>",
             "terms": [term("Undo")], "image": img("undo-and-redo"), "doc": doc("Milk", "Eggs"),
             "after": "<p>On this page, Undo takes back your typing one word at a time. Word may take back more words in one step.</p>",
             "word": UNDO, "cheat": [{"code": "Ctrl + Z", "say": "Undo: takes back the last thing you did (Mac: Command + Z)"}]},
            {"type": "quiz", "ask": "You delete a paragraph by accident. What is the quickest way to get it back?",
             "options": ["Press Ctrl + Z straight away", "Type it all again", "Close Word without saving", "Press Delete again"],
             "answer": 0, "explain": "Ctrl + Z undoes the last thing you did, so the paragraph comes straight back."},
            {"type": "learn", "title": "Redo takes a step forward",
             "html": "<p>What if you undo too much? <strong>Redo</strong> puts back what you just undid.</p>"
                     "<p>Try it: type a word, undo it, then press <kbd>Ctrl</kbd> + <kbd>Y</kbd> or click <strong>Redo</strong>.</p>",
             "doc": doc("Milk", "Eggs", "Rice"),
             "after": "<p>Redo only works straight after Undo. If you type something new, there is nothing left to redo.</p>",
             "word": REDO, "cheat": [{"code": "Ctrl + Y", "say": "Redo: puts back what you undid (Mac: Command + Y)"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You type three lines: One, then Two, then Three. Each line is one step. You press Undo twice, then Redo once. Which lines are on the page?",
             "options": ["One and Two", "Only One", "One, Two and Three", "Two and Three"],
             "answer": 0, "explain": "Undo twice takes away Three and then Two. Redo once brings back Two. So One and Two are on the page."},
            {"type": "fill", "ask": "Which keys do you press?",
             "code": ["Take a step back:", "Ctrl + [[Z]]", "Put it back again:", "Ctrl + [[Y]]"],
             "extra": ["S", "N"],
             "explain": "Ctrl + Z is Undo and Ctrl + Y is Redo. On a Mac, use Command in place of Ctrl."},
            {"type": "code", "title": "Find the mistake: a missing line",
             "html": "<p>A moment ago, someone deleted the middle line of this page by accident. It said what the class did at the farm.</p><p>Use <strong>Undo</strong> to bring the line back. You do not need to type anything.</p>",
             "doc": doc(visit[0], visit[2], history=[visit]),
             "hint": "Press Ctrl + Z or click Undo once. If you have typed something since, press it a few more times, or click Reset page and start again.",
             "checks": [chk("text", "The line about the goats is back", "The line about the goats is still missing. Click Undo.", has=visit[1]),
                        chk("paragraphs", "The page has three lines", "The page should have three lines. It has {got}.", is_=3)],
             "solution": visit},
            {"type": "code", "title": "Your turn: two steps back",
             "html": "<p>The last <strong>two</strong> steps on this page were mistakes: someone deleted two lines, one after the other.</p><ul><li>Undo both steps, so the notice has three lines again.</li><li>Then add a new last line: <strong>Bring a bag!</strong></li></ul>",
             "doc": doc(sale[0], history=[sale, sale[:2]]),
             "hint": "Click Undo twice. Then press Ctrl + End to go to the end, press Enter and type the new line.",
             "checks": [chk("text", "The second line is back", "The second line should be: It starts at ten. It is {got}.", para=2, is_=sale[1]),
                        chk("text", "The third line is back", "The third line should be: All toys cost two dollars. It is {got}.", para=3, is_=sale[2]),
                        chk("text", "The new last line says Bring a bag!", "The fourth line should be: Bring a bag! It is {got}.", para=4, has="Bring a bag"), NO_BLANK],
             "solution": sale + ["Bring a bag!"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "saving-your-work", "title": "Saving Your Work",
        "summary": "Save a document with a clear name in the right folder, and find out what AutoSave does.",
        "steps": [
            {"type": "learn", "title": "A good name in the right folder",
             "html": "<p>Until you save, your work can be lost if the computer turns off. Save early and save often.</p>"
                     "<p>The first time you save, Word asks two things:</p><ul><li><strong>File name:</strong> what is it called? Pick a name that says what is inside, such as volcano-report.</li>"
                     "<li><strong>Folder:</strong> where does it go? A folder keeps files that belong together.</li></ul>"
                     "<p>Word adds <strong>.docx</strong> to the end of the name for you.</p><!--term-->",
             "terms": [term(".docx")], "image": img("file-name-and-folder"), "word": SAVE,
             "after": "<p>On Windows, a file name cannot have any of these: <code>\\ / : * ? \" &lt; &gt; |</code></p>",
             "cheat": [{"code": "Ctrl + S", "say": "Save (Mac: Command + S)"}, {"code": ".docx", "say": "The ending of a Word file name"}]},
            {"type": "quiz", "ask": "Which is the best name for a report about whales?",
             "options": ["whale-report", "Document1", "my work", "new new final 2"],
             "answer": 0, "explain": "whale-report says what is in the file, so you can find it next month. The other names could be anything."},
            {"type": "learn", "title": "AutoSave",
             "html": "<p>OneDrive is a place to keep your files online. When a Word file is kept there, <strong>AutoSave</strong> can save your changes for you every few seconds.</p><!--term-->"
                     "<p>Try it: click <strong>Save</strong>, type a file name and choose the OneDrive folder. Then type some more words and look at the blue bar at the top.</p>"
                     "<p>This Save box is for practice. It does not put a file on your device.</p>",
             "terms": [term("AutoSave")], "image": img("autosave"), "doc": doc("Whales are not fish. They come up to the surface to breathe.", save={"folders": ["Documents", "OneDrive - Schoolwork"], "name": "Document1"}),
             "after": "<p>Be careful: when AutoSave is on, your changes go into the file straight away. If you want to keep the old version, make a copy <strong>before</strong> you change it.</p>",
             "word": AUTO, "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Your file is on your computer, not in OneDrive. You press Ctrl + S, type one more sentence, and then the power goes off. What is in the file you saved?",
             "options": ["Everything except the last sentence", "Everything, with the last sentence", "Only the last sentence", "Nothing at all"],
             "answer": 0, "explain": "The file has everything up to the last time you saved. The new sentence was not saved. Word may be able to recover it, but do not count on that."},
            {"type": "fill", "ask": "Complete the sentences about saving.",
             "code": ["Press Ctrl + [[S]] to save.", "A Word file name ends", "with [[.docx]]"],
             "extra": ["Z", ".xlsx"],
             "explain": "Ctrl + S saves. Word files end with .docx. Files that end with .xlsx are Excel files."},
            {"type": "code", "title": "Find the mistake: a file nobody can find",
             "html": "<p>This science report was saved as <strong>Document1</strong> in the <strong>Downloads</strong> folder. Next week, nobody will know what it is.</p>"
                     "<p>Click <strong>Save As</strong>. Call the file <strong>volcano-report</strong> and save it in the <strong>Science</strong> folder.</p>",
             "doc": doc("A volcano is an opening in the ground where hot melted rock can come out.", save={"folders": ["Documents", "Downloads", "Science"], "name": "Document1", "saved": {"name": "Document1", "folder": "Downloads"}}),
             "hint": "Click Save As, not Save. Change the file name, choose Science from the Folder list, then click Save.",
             "checks": [chk("saved", "The file is called volcano-report", "The file should be called volcano-report. Now it {got}.", name="volcano-report"),
                        chk("saved", "It is in the Science folder", "The file should be in the Science folder. Now it {got}.", folder="Science")],
             "solution": ["A volcano is an opening in the ground where hot melted rock can come out.", "[Save as volcano-report in Science]"]},
            {"type": "code", "title": "Your turn: type it, then save it",
             "html": "<p>Make a notice for the swimming club.</p><ul><li>Under the heading, type: <strong>We meet at the pool every Tuesday at four.</strong></li><li>Save the page as <strong>swimming-notice</strong> in the <strong>Clubs</strong> folder.</li></ul>",
             "doc": doc("Swimming club", save={"folders": ["Documents", "Homework", "Clubs"], "name": "Document1"}),
             "hint": "Press Enter after Swimming club and type the sentence. Then press Ctrl + S or click Save. If you change the page after saving, save it again.",
             "checks": [chk("text", "The second line has the sentence", "The second line should be: We meet at the pool every Tuesday at four. It is {got}.", para=2, is_="We meet at the pool every Tuesday at four."),
                        chk("saved", "The file is called swimming-notice, in the Clubs folder", "Save the page as swimming-notice in the Clubs folder. Now the file {got}.", name="swimming-notice", folder="Clubs")],
             "solution": ["Swimming club", "We meet at the pool every Tuesday at four.", "[Save as swimming-notice in Clubs]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-1-quiz-and-project", "title": "Quiz and Project: Thank You Note",
        "summary": "Check what you learned in Section 1, then finish a thank you note, first here on the page and then in Word.",
        "steps": [
            {"type": "learn", "title": "Section 1 in a nutshell",
             "html": "<ul><li>Word is a <strong>word processor</strong>. The files you make with it are <strong>documents</strong>.</li><li>The <strong>ribbon</strong> has the tools. The <strong>cursor</strong> shows where you will type. The <strong>status bar</strong> counts your words.</li>"
                     "<li><strong>Word wrap</strong> starts new lines. <kbd>Enter</kbd> starts a new paragraph.</li><li><kbd>Backspace</kbd> removes the character before the cursor, <kbd>Delete</kbd> the one after it.</li>"
                     "<li><kbd>Ctrl</kbd> + <kbd>Z</kbd> undoes, <kbd>Ctrl</kbd> + <kbd>Y</kbd> redoes and <kbd>Ctrl</kbd> + <kbd>S</kbd> saves.</li></ul><p>Answer the questions below, then do the project.</p>"},
            {"type": "quiz", "ask": "Which part of the Word window can show how many words you have typed?",
             "options": ["The status bar", "The ribbon", "The cursor", "The Home tab"],
             "answer": 0, "explain": "The status bar at the bottom of the window can show the page number and the word count."},
            {"type": "quiz", "ask": "You should press Enter at the end of every line.", "options": ["True", "False"], "answer": 1,
             "explain": "False. Word wrap starts new lines for you. Press Enter only to start a new paragraph."},
            {"type": "quiz", "ask": "The cursor is just after a wrong letter. Which key removes that letter?",
             "options": ["Backspace", "Delete", "Home", "Enter"],
             "answer": 0, "explain": "The letter is before the cursor, so press Backspace. Delete removes the character after the cursor."},
            {"type": "quiz", "ask": "You press Ctrl + Z once too often. Which keys put your work back?",
             "options": ["Ctrl + Y", "Ctrl + S", "Ctrl + Home", "Ctrl + N"],
             "answer": 0, "explain": "Ctrl + Y is Redo. It puts back what you just undid."},
            {"type": "quiz", "ask": "What does the ending .docx tell you about a file?",
             "options": ["It is a Word document", "It is a picture", "It is kept online", "It has been printed"],
             "answer": 0, "explain": ".docx is the ending of a normal Word file name."},
            {"type": "quiz", "ask": "When can AutoSave save your changes for you?",
             "options": ["When the file is kept in OneDrive", "When the file has a long name", "When you press Enter", "When the page is full"],
             "answer": 0, "explain": "AutoSave works on files kept online, such as in OneDrive. For a file on your computer, press Ctrl + S."},
            {"type": "fill", "ask": "Complete the sentences about typing.",
             "code": ["Word wrap starts new [[lines]].", "Enter starts a new", "[[paragraph]]."],
             "extra": ["files", "folder"],
             "explain": "Let word wrap start the lines, and use Enter for paragraphs."},
            {"type": "code", "project": True, "title": "Project: Thank you note",
             "html": "<p>Lina is writing to Mr Okoro, who helped her mend her bike. Finish her note.</p>"
                     "<ol><li>Join lines 2 and 3 into one paragraph. Someone pressed Enter in the middle of the sentence.</li>"
                     "<li>Fix two typing slips in the next line: <strong>realy</strong> should be <strong>really</strong> and <strong>strait</strong> should be <strong>straight</strong>.</li>"
                     "<li>Add two more lines at the end: <strong>Best wishes,</strong> and then <strong>Lina</strong>.</li>"
                     "<li>Save it as <strong>thank-you-note</strong> in the <strong>Letters</strong> folder.</li></ol>",
             "doc": doc("Dear Mr Okoro,", "Thank you for helping me", "to mend my bike on Saturday.", "The brakes work realy well now, and the front wheel is strait again.",
                        save={"folders": ["Documents", "Homework", "Letters"], "name": "Document1"}),
             "hint": "Click at the start of the third line, press Backspace and type a space. Save last. If you change the page after saving, save it again.",
             "checks": [chk("text", "Line 2 is one whole sentence", "The second paragraph should be: Thank you for helping me to mend my bike on Saturday. It is {got}.", para=2, is_="Thank you for helping me to mend my bike on Saturday."),
                        chk("text", "really and straight are spelled right", "The third paragraph should be: The brakes work really well now, and the front wheel is straight again. It is {got}.", para=3, is_="The brakes work really well now, and the front wheel is straight again."),
                        chk("text", "The note ends with Best wishes,", "The fourth paragraph should be: Best wishes, It is {got}.", para=4, has="Best wishes"),
                        chk("text", "Lina's name is on the last line", "The last paragraph should be: Lina. It is {got}.", para=5, has="Lina"), NO_BLANK,
                        chk("saved", "It is saved as thank-you-note in the Letters folder", "Save the note as thank-you-note in the Letters folder. Now the file {got}.", name="thank-you-note", folder="Letters")],
             "solution": ["Dear Mr Okoro,", "Thank you for helping me to mend my bike on Saturday.", "The brakes work really well now, and the front wheel is straight again.", "Best wishes,", "Lina", "[Save as thank-you-note in Letters]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and do the same project in the real program. The practice file has the same unfinished note as the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Join the second and third lines, and fix <strong>realy</strong> and <strong>strait</strong>.</li><li>Add <strong>Best wishes,</strong> and <strong>Lina</strong> at the end.</li>"
                     "<li>Save it with a new name, <strong>thank-you-note</strong>, using <strong>File</strong> &gt; <strong>Save As</strong> (or <strong>Save a Copy</strong>).</li></ol>"
                     "<p>Word may put a red line under a word it does not know. You will learn about spelling in Section 2.</p><p>Then open the model answer to compare.</p>"},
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
    (WC / "section-1.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-1.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
