"""Builds content/word-course/section-2.json (Word Basic, Section 2 Selecting and Editing). Run: python3 scripts/make_word_section2.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes2.py. Practice files: scripts/make_word_practice.py 2.

Checked on 22 Dec 2026 against Microsoft support: Select text, Add and edit text (double-click, click left of a line), Keyboard shortcuts in
Word (Ctrl + A, X, C, V, H, Ctrl + Shift + V, Ctrl + Shift + 8, F7; Mac: Command + X and Command + Shift + V, Control + H), Common Office for
Mac keyboard shortcuts (Command + A), Control the formatting when you paste text, Word Options (Display), Find and replace text, Design and
edit in Word (red wavy line, blue double line). Not found on a Microsoft page for Word on Windows: three clicks select a paragraph."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img, lock

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Select": "To mark text so that the next thing you do changes only that text.",
    "Cut": "Takes the selected text off the page, ready to paste somewhere else.",
    "Copy": "Makes a second copy of the selected text and leaves the first where it is.",
    "Paste": "Puts the text you cut or copied at the cursor.",
    "Clipboard": "The place where your computer keeps text you cut or copy.",
    "Formatting": "How text looks, such as its font, size and colour.",
    "Keep Text Only": "A paste option that brings in the words but not their old look.",
    "Show/Hide (\u00b6)": "The button that shows or hides marks for spaces, tabs and paragraphs.",
    "Paragraph mark (\u00b6)": "The sign that shows where a paragraph ends.",
    "Find and Replace": "Looks for a word and changes it to another.",
    "Replace All": "Changes every match in one go.",
    "Match case": "Finds only words with the same capital and small letters.",
    "Find whole words only": "Finds \"art\" but not the \"art\" inside \"party\".",
    "Spelling mark": "A wavy red line under a word that Word thinks is spelled wrong.",
}
REM = {
    1: ["Select the text first, then choose what to do with it.", "Press Ctrl + A to select everything."],
    2: ["Cut moves text. Copy repeats it.", "Press Ctrl + X to cut, Ctrl + C to copy and Ctrl + V to paste."],
    3: ["Press Ctrl + Shift + V to paste the words without their old look."],
    4: ["A dot is a space and \u00b6 is the end of a paragraph.", "The marks do not print."],
    5: ["Press Ctrl + H to open Find and Replace.", "Check each match before you use Replace All."],
    6: ["The checker can miss a real word used in the wrong place, such as \"form\" for \"from\".", "Always read your work yourself."],
}


def term(word):
    return {"word": word, "say": T[word]}


NO_EXTRA = chk("no_extra_spaces", "There are no extra spaces", "Your page still has {got} extra space(s). Turn on the \u00b6 marks to find them.")
PLAIN = chk("plain_look", "All the text has the same look", "This text still has its old look: {got}. Paste it with Keep Text Only.")

# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
SELECT = {"path": "Home > Select > Select All", "win": "Ctrl + A", "mac": "Command + A",
          "mouse": "double-click a word, click to the left of a line, or click three times in a paragraph.",
          "note": "With the keyboard, hold <kbd>Shift</kbd> and press the arrow keys to select a little at a time. In Word on a tablet, tap a word twice to select it."}
CLIP = {"path": "Home > Cut, Copy or Paste", "win": "Ctrl + X (cut), Ctrl + C (copy), Ctrl + V (paste)", "mac": "Command + X (cut), Command + C (copy), Command + V (paste)",
        "note": "These keys work in most other programs too."}
TEXT = {"win": "Ctrl + Shift + V", "mac": "Command + Shift + V",
        "mouse": "after a normal paste, click the small <strong>Paste Options</strong> button beside the text and choose <strong>Keep Text Only</strong>.",
        "note": "On this page, use the <strong>Keep Text Only</strong> button if the keys do nothing in your browser."}
MARKS = {"path": "Home > Show/Hide \u00b6", "win": "Ctrl + Shift + 8", "note": "The button is in the Paragraph group. Click it again to hide the marks."}
FIND = {"path": "Home > Replace", "win": "Ctrl + H", "mac": "Control + H",
        "note": "<kbd>Ctrl</kbd> + <kbd>F</kbd> only finds words. It does not change them."}
MORE = {"path": "Home > Replace > More", "note": "Click <strong>More</strong> in the box to see <strong>Match case</strong> and <strong>Find whole words only</strong>."}
SPELL = {"path": "Home > Editor", "win": "F7", "mac": "Option + Command + L", "mouse": "right-click a word with a red line and choose the right spelling.",
         "note": "If a name is spelled right but has a red line, choose <strong>Ignore</strong> or add it to the dictionary."}


def lessons():
    out = []
    sel, clip, paste, find = ["select"], ["select", "clip"], ["select", "clip", "text"], ["select", "find"]

    # ---------- Lesson 1 ----------
    out.append({
        "id": "selecting-text", "title": "Selecting Text",
        "summary": "Select a word, a line, a paragraph or the whole page, so that you can change just that part.",
        "steps": [
            {"type": "learn", "title": "Mark it first, then change it",
             "html": "<p>In Section 1 you removed one letter at a time. To remove a whole sentence, that is slow.</p>"
                     "<p>There is a faster way: <strong>select</strong> the text first. Selected text has a coloured background.</p><!--term-->"
                     "<p>Try it: double-click the word <strong>green</strong>, then type <strong>red</strong>. Your word takes the place of the selected word.</p>",
             "terms": [term("Select")], "image": img("ways-to-select"),
             "doc": doc("My green bag is under the table.", "It has my lunch in it.", tools=sel),
             "after": "<p>You did not need Backspace. When text is selected, the next key you press replaces it.</p>"
                      "<p>On a phone, tap a word and then use the <strong>Select word</strong> or <strong>Select paragraph</strong> button under the page.</p>",
             "cheat": [{"code": "Double-click", "say": "Selects one word"}, {"code": "Click left of a line", "say": "Selects that line"}, {"code": "Click 3 times", "say": "Selects the paragraph"}]},
            {"type": "quiz", "ask": "You want to remove one long word. What is the quickest way?",
             "options": ["Double-click the word, then press Delete", "Click the word once, then press Delete", "Press Enter before and after the word", "Press Undo until the word has gone"],
             "answer": 0, "explain": "A double-click selects the whole word, and Delete removes everything that is selected. One click only moves the cursor."},
            {"type": "learn", "title": "Select more, or select everything",
             "html": "<p>To select any part you like, hold the mouse button down and drag across the text.</p>"
                     "<p>With the keyboard, hold <kbd>Shift</kbd> and press an arrow key. To select the whole page, press <kbd>Ctrl</kbd> + <kbd>A</kbd> or click <strong>Select All</strong>.</p>"
                     "<p>Try each one and watch the status bar. It counts the words you have selected.</p>",
             "doc": doc("The museum opens at ten.", "Tickets are free for children.", "Please leave big bags at the desk.", tools=sel),
             "after": "<p>Be careful: if everything is selected and you press a letter, the whole page is replaced by that letter. If that happens, press <kbd>Ctrl</kbd> + <kbd>Z</kbd>.</p>",
             "word": SELECT, "cheat": [{"code": "Shift + arrows", "say": "Selects a little at a time"}, {"code": "Ctrl + A", "say": "Selects everything (Mac: Command + A)"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select the word cold on this page and type the word hot. What does the page say?",
             "doc": doc("The soup is cold today."),
             "options": ["The soup is hot today.", "The soup is cold hot today.", "The soup is hotcold today.", "hot"],
             "answer": 0, "explain": "What you type takes the place of the selected word. The rest of the sentence stays."},
            {"type": "fill", "ask": "Complete the sentences about selecting.",
             "code": ["Double-click selects a [[word]].", "Ctrl + A selects", "[[everything]]."],
             "extra": ["letter", "nothing"],
             "explain": "A double-click selects one word. Ctrl + A selects the whole document."},
            {"type": "code", "title": "Find the mistake: words typed twice",
             "html": "<p>Two words on this page were typed twice. Find them. Select the extra word each time and press <kbd>Delete</kbd>.</p>",
             "doc": doc("We are going to the the beach on Sunday.", "Please bring a hat and and a towel.", tools=sel),
             "hint": "Look at the words the and and. Double-click one of the two and press Delete.",
             "checks": [chk("text", "The first line is right", "The first line should be: We are going to the beach on Sunday. It is {got}.", para=1, is_="We are going to the beach on Sunday."),
                        chk("text", "The second line is right", "The second line should be: Please bring a hat and a towel. It is {got}.", para=2, is_="Please bring a hat and a towel.")],
             "solution": ["We are going to the beach on Sunday.", "Please bring a hat and a towel."]},
            {"type": "code", "title": "Your turn: select one paragraph",
             "html": "<p>Select the whole paragraph about the <strong>shop</strong>, and nothing else. Do not change any words.</p><p>While it is selected, click <strong>Submit</strong>.</p>",
             "doc": doc("The park has a small lake with ducks and a wooden bridge.", "The shop sells ice cream, cold drinks and bird food. It closes at five.", "The gate is locked at sunset.", tools=sel),
             "hint": "Click three times quickly in the paragraph about the shop. On a phone, tap the paragraph and then tap Select paragraph.",
             "checks": [chk("selected", "The paragraph about the shop is selected", "Select all of the second paragraph and nothing else. Now {got}.", is_="The shop sells ice cream, cold drinks and bird food. It closes at five."),
                        chk("text", "The words have not changed", "Some words have changed. Click Undo to bring them back.", para=2, is_="The shop sells ice cream, cold drinks and bird food. It closes at five.")],
             "solution": ["The park has a small lake with ducks and a wooden bridge.", "The shop sells ice cream, cold drinks and bird food. It closes at five.", "The gate is locked at sunset.",
                          "[Select The shop sells ice cream, cold drinks and bird food. It closes at five.]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "cut-copy-and-paste", "title": "Cut, Copy and Paste",
        "summary": "Move text to a new place with Cut and Paste, or use it again with Copy and Paste.",
        "steps": [
            {"type": "learn", "title": "Move it or repeat it",
             "html": "<p>You do not need to type something again to put it in another place. Select it, then choose:</p>"
                     "<p><strong>Cut</strong>, if you want to move it.</p><!--term--><p><strong>Copy</strong>, if you want it in both places.</p><!--term-->"
                     "<p>Then click where it should go and choose <strong>Paste</strong>.</p><!--term-->"
                     "<p>Try it: select the line <strong>Put on your shoes.</strong> and cut it. Click at the start of <strong>Go outside.</strong> and paste.</p>",
             "terms": [term("Cut"), term("Copy"), term("Paste")], "image": img("cut-or-copy"),
             "doc": doc("Put on your shoes.", "Put on your socks.", "Go outside.", tools=clip),
             "after": "<p>Now the steps are in the right order: socks, then shoes, then outside.</p>",
             "cheat": [{"code": "Ctrl + X", "say": "Cut (Mac: Command + X)"}, {"code": "Ctrl + C", "say": "Copy (Mac: Command + C)"}, {"code": "Ctrl + V", "say": "Paste (Mac: Command + V)"}]},
            {"type": "quiz", "ask": "You want the same address at the top and at the bottom of a letter. What should you do?",
             "options": ["Copy the address, then paste it", "Cut the address, then paste it", "Delete the address, then paste it", "Select the address, then press Enter"],
             "answer": 0, "explain": "Copy leaves the first address where it is, so you end up with two. Cut would take the first one away."},
            {"type": "learn", "title": "Where the text waits",
             "html": "<p>After you cut or copy, the text waits on the <strong>clipboard</strong>. You cannot see it, but it is there until you cut or copy something else.</p><!--term-->"
                     "<p>This means you can paste the same text many times. Try it: copy <strong>Well done!</strong> and paste it after each name.</p>",
             "terms": [term("Clipboard")], "image": img("the-clipboard"), "doc": doc("Well done!", "Omar:", "Yuki:", "Rosa:", tools=clip),
             "after": "<p>If you choose Cut or Delete by mistake, press <kbd>Ctrl</kbd> + <kbd>Z</kbd> and the text comes back.</p>",
             "word": CLIP, "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You copy the word tea. Then you copy the word milk. You click at the end of the page and paste once. What appears?",
             "options": ["milk", "tea", "tea milk", "Nothing"],
             "answer": 0, "explain": "A new copy takes the place of the old one, so Paste gives you the last thing you copied: milk."},
            {"type": "fill", "ask": "Which keys do these jobs?",
             "code": ["Move text: Ctrl + [[X]],", "then Ctrl + V.", "Repeat text: Ctrl + [[C]],", "then Ctrl + V."],
             "extra": ["Z", "S"],
             "explain": "Ctrl + X cuts and Ctrl + C copies. Ctrl + V pastes both times."},
            {"type": "code", "title": "Find the mistake: steps in the wrong order",
             "html": "<p>These steps for planting a bean are in the wrong order. You should push the bean into the soil <strong>before</strong> you water it.</p>"
                     "<p>Move the step about pushing the bean, so it comes before the step about water.</p>",
             "doc": doc(lock("How to plant a bean"), "Fill a small pot with soil.", "Water the pot every day.", "Push the bean into the soil.", tools=clip),
             "hint": "Click three times in the last line to select it, and cut it. Click just before the W in Water, then paste.",
             "checks": [chk("text", "Step 2 is about pushing the bean", "The line after the soil step should be: Push the bean into the soil. It is {got}.", para=3, is_="Push the bean into the soil."),
                        chk("text", "Step 3 is about water", "The last line should be: Water the pot every day. It is {got}.", para=4, is_="Water the pot every day."),
                        chk("paragraphs", "There are still four lines", "The page should have 4 lines with words on them. It has {got}.", is_=4), NO_BLANK],
             "solution": ["How to plant a bean", "Fill a small pot with soil.", "Push the bean into the soil.", "Water the pot every day."]},
            {"type": "code", "title": "Your turn: repeat a line",
             "html": "<p>This is a cheer for a school team. The line <strong>Clap your hands!</strong> should come at the end too.</p>"
                     "<ul><li>Copy the line <strong>Clap your hands!</strong></li><li>Click at the end of the last line and press <kbd>Enter</kbd>.</li><li>Paste.</li></ul>",
             "doc": doc("One, two, three!", "Clap your hands!", "Four, five, six!", tools=clip),
             "hint": "Use Copy, not Cut, so the second line stays. Press Enter before you paste, so the new line starts on its own.",
             "checks": [chk("text", "Line 2 is still there", "The second line should still be: Clap your hands! It is {got}.", para=2, is_="Clap your hands!"),
                        chk("text", "Line 3 has not changed", "The third line should be: Four, five, six! It is {got}. Press Enter before you paste.", para=3, is_="Four, five, six!"),
                        chk("text", "The last line is Clap your hands!", "The fourth line should be: Clap your hands! It is {got}.", para=4, is_="Clap your hands!"), NO_BLANK],
             "solution": ["One, two, three!", "Clap your hands!", "Four, five, six!", "Clap your hands!"]},
        ]})

    # ---------- Lesson 3 ----------
    panda = {"title": "Web page: Red panda facts", "t": "Red pandas eat mostly bamboo."}
    out.append({
        "id": "paste-text-only", "title": "Paste Text Only",
        "summary": "Paste words from a website without their old font, size and colour, so your page looks tidy.",
        "steps": [
            {"type": "learn", "title": "Pasted text can bring its old look",
             "html": "<p>Text on a website has its own font, size and colours. This is called <strong>formatting</strong>.</p><!--term-->"
                     "<p>When you copy from a website and paste, the formatting often comes too. Then one line does not match the rest of your page.</p>"
                     "<p>Try it: click <strong>Copy this text</strong>. Then click at the end of the page, press <kbd>Enter</kbd> and click <strong>Paste</strong>.</p>",
             "terms": [term("Formatting")], "doc": doc("My notes about red pandas", "They live in mountain forests.", tools=clip, web=panda),
             "after": "<p>The new line is blue and big, with a yellow background. It looks like the website, not like your notes.</p>"},
            {"type": "quiz", "ask": "Why does text from a website often look different when you paste it?",
             "options": ["Its formatting is pasted with the words", "Word changes the words to blue", "The clipboard is full", "Websites cannot be copied"],
             "answer": 0, "explain": "A normal paste brings the words and their formatting: the font, the size and the colour."},
            {"type": "learn", "title": "Keep the words, leave the look",
             "html": "<p>Choose <strong>Keep Text Only</strong> when you want just the words. They take the look of the text on your page.</p><!--term-->"
                     "<p>Try it: copy the text from the web page again. Click at the end of the page, press <kbd>Enter</kbd> and click <strong>Keep Text Only</strong>.</p>",
             "terms": [term("Keep Text Only")], "image": img("paste-or-text-only"), "doc": doc("My notes about red pandas", "They live in mountain forests.", tools=paste, web=panda),
             "after": "<p>Be fair: if you use somebody else's words, say where they came from. For schoolwork, write the facts in your own words.</p>",
             "word": TEXT, "cheat": [{"code": "Ctrl + Shift + V", "say": "Pastes the words only (Mac: Command + Shift + V)"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "A website has big red text. You copy it and use Keep Text Only on a page with small black text. How does the new text look?",
             "options": ["Small and black", "Big and red", "Big and black", "Small and red"],
             "answer": 0, "explain": "Keep Text Only leaves the old look behind, so the words match the text on your page."},
            {"type": "fill", "ask": "Complete the sentences about pasting.",
             "code": ["Paste: words and", "[[formatting]].", "Keep Text Only: just", "the [[words]]."],
             "extra": ["pictures", "colours"],
             "explain": "A normal paste brings the words with their formatting. Keep Text Only brings just the words."},
            {"type": "code", "title": "Find the mistake: a line that does not match",
             "html": "<p>The last line of these notes was pasted from a website the normal way. It does not match.</p>"
                     "<ul><li>Select the last line and delete it.</li><li>Copy the text from the web page again.</li><li>Put it back as the last line with <strong>Keep Text Only</strong>.</li></ul>",
             "doc": doc("My notes about owls", "Most owls hunt at night.", {"t": "Owls can turn their heads a long way round.", "look": "web"}, tools=paste,
                        web={"title": "Web page: All about owls", "t": "Owls can turn their heads a long way round."}),
             "hint": "Click three times in the last line and press Delete. Leave the cursor there. Click Copy this text, then click Keep Text Only.",
             "checks": [chk("text", "The last line has the fact about owls' heads", "The third line should be: Owls can turn their heads a long way round. It is {got}.", para=3, is_="Owls can turn their heads a long way round."),
                        PLAIN, chk("paragraphs", "There are three lines", "The page should have 3 lines with words on them. It has {got}.", is_=3)],
             "solution": ["My notes about owls", "Most owls hunt at night.", "Owls can turn their heads a long way round."]},
            {"type": "code", "title": "Your turn: add a fact",
             "html": "<p>Add the fact from the web page as a new line at the end of these notes. It should look the same as the other lines.</p>",
             "doc": doc("Facts about honey bees", "Bees visit flowers to collect food.", tools=paste, web={"title": "Web page: Honey bees", "t": "A honey bee has four wings."}),
             "hint": "Click Copy this text. Click at the end of the last line, press Enter, then click Keep Text Only.",
             "checks": [chk("text", "The second line has not changed", "The second line should be: Bees visit flowers to collect food. It is {got}.", para=2, is_="Bees visit flowers to collect food."),
                        chk("text", "The new fact is on its own line", "The third line should be: A honey bee has four wings. It is {got}.", para=3, is_="A honey bee has four wings."), PLAIN, NO_BLANK],
             "solution": ["Facts about honey bees", "Bees visit flowers to collect food.", "A honey bee has four wings."]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "show-hide-marks", "title": "Show/Hide Marks",
        "summary": "See the spaces and paragraph marks on a page, and use them to find extra spaces and empty lines.",
        "steps": [
            {"type": "learn", "title": "See what is hidden",
             "html": "<p>Some keys leave nothing you can see on the page: the space bar, <kbd>Tab</kbd> and <kbd>Enter</kbd>. This can hide mistakes.</p>"
                     "<p>The <strong>\u00b6</strong> button shows them. In Word it is called <strong>Show/Hide</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>\u00b6</strong> above the page. Can you see where there are two spaces together?</p>",
             "terms": [term("Show/Hide (\u00b6)")], "doc": doc("The bus was late.", "We got  to school at nine."),
             "after": "<p>There are two dots between <strong>got</strong> and <strong>to</strong>, so the space bar was pressed twice.</p>",
             "word": MARKS, "cheat": [{"code": "\u00b6", "say": "Shows or hides the marks"}]},
            {"type": "quiz", "ask": "What does a dot between two words mean?",
             "options": ["A space", "A full stop", "A new paragraph", "A spelling mistake"],
             "answer": 0, "explain": "With the marks showing, each space is a dot in the middle of the line. A full stop sits at the bottom of the line."},
            {"type": "learn", "title": "The end of a paragraph",
             "html": "<p>Every time you press <kbd>Enter</kbd>, Word adds a <strong>paragraph mark</strong>.</p><!--term-->"
                     "<p>A \u00b6 on a line by itself is an empty line. You do not need empty lines to make a gap, because Word already leaves a small gap after each paragraph.</p>"
                     "<p>Try it: remove the empty line. Click on it and press <kbd>Backspace</kbd>.</p>",
             "terms": [term("Paragraph mark (\u00b6)")], "image": img("marks-on-a-page"), "doc": doc("Lost: one blue scarf.", "", "Please give it to Miss Hall.", marks=True),
             "after": "<p>In Section 4 you will learn how to make the gap bigger or smaller the right way.</p>",
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You turn the marks on and see three \u00b6 signs on the whole page. How many times was Enter pressed?",
             "doc": doc("Homework", "Read page 12.", "Learn the new words."),
             "options": ["2 times", "3 times", "1 time", "6 times"],
             "answer": 0, "explain": "There are three paragraphs, and each one ends with \u00b6. The last one has its mark without pressing Enter, so Enter was pressed twice."},
            {"type": "fill", "ask": "What do the marks mean?",
             "code": ["A dot is a [[space]].", "\u00b6 is the end of a", "[[paragraph]]."],
             "extra": ["word", "page"],
             "explain": "Each dot is one space. Each \u00b6 ends a paragraph."},
            {"type": "code", "title": "Find the mistake: gaps in the notice",
             "html": "<p>This notice has extra spaces and an empty line. Click <strong>\u00b6</strong> to see them.</p>"
                     "<ul><li>Leave only one space between words.</li><li>Remove the empty line.</li></ul>",
             "doc": doc("The  school play starts at six.", "", "Please sit   down by ten to six."),
             "hint": "Click beside the extra dots and press Backspace until one dot is left. Click on the empty line and press Backspace.",
             "checks": [NO_EXTRA, NO_BLANK, chk("text", "The words have not changed", "The page should say: The school play starts at six. Please sit down by ten to six. It says {got}.", is_="The school play starts at six. Please sit down by ten to six.")],
             "solution": ["The school play starts at six.", "Please sit down by ten to six."]},
            {"type": "code", "title": "Your turn: tidy the poster",
             "html": "<p>Someone pushed the heading along with the space bar and made gaps with <kbd>Enter</kbd>.</p>"
                     "<ul><li>Remove the spaces before <strong>Lost cat</strong>.</li><li>Remove both empty lines.</li><li>Remove the extra space beside <strong>Misty</strong>.</li></ul>",
             "doc": doc("        Lost cat", "Our cat Misty  is missing.", "", "", "She has a white tail.", marks=True, tools=sel),
             "hint": "You can drag across all the dots before Lost cat and press Delete once. You will learn the right way to centre a heading in Section 4.",
             "checks": [NO_EXTRA, NO_BLANK, chk("text", "The heading says Lost cat", "The first line should be: Lost cat. It is {got}.", para=1, is_="Lost cat"),
                        chk("text", "The other lines are still there", "The page should say: Our cat Misty is missing. She has a white tail. It says {got}.", has="Our cat Misty is missing. She has a white tail.")],
             "solution": ["Lost cat", "Our cat Misty is missing.", "She has a white tail."]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "find-and-replace", "title": "Find and Replace",
        "summary": "Change a word everywhere in a document, and make sure you change only the right words.",
        "steps": [
            {"type": "learn", "title": "Change a word everywhere",
             "html": "<p>A club moves from Tuesday to Friday. The word Tuesday is on the page many times. If you change each one by hand, you may miss one.</p>"
                     "<p><strong>Find and Replace</strong> looks for you.</p><!--term--><p><strong>Replace All</strong> is the fastest button in the box.</p><!--term-->"
                     "<p>Try it: click <strong>Replace</strong> above the page. Type <strong>Tuesday</strong> in the first box and <strong>Friday</strong> in the second, then click <strong>Replace All</strong>.</p>",
             "terms": [term("Find and Replace"), term("Replace All")], "image": img("find-and-replace"),
             "doc": doc("Chess club is on Tuesday at four.", "Bring a snack on Tuesday.", "If it is a holiday, there is no club that Tuesday.", tools=find),
             "after": "<p>Three changes with one click. If it goes wrong, <strong>Undo</strong> takes them all back.</p>",
             "word": FIND, "cheat": [{"code": "Ctrl + H", "say": "Find and Replace (Mac: Control + H)"}, {"code": "Ctrl + F", "say": "Find (Mac: Command + F)"}]},
            {"type": "quiz", "ask": "What is the difference between Replace and Replace All?",
             "options": ["Replace changes one match at a time", "Replace only looks and never changes anything", "Replace All also saves the file", "Replace All changes only the first match"],
             "answer": 0, "explain": "Replace changes one match and moves to the next, so you can check each one. Replace All changes every match at once."},
            {"type": "learn", "title": "Change only the right words",
             "html": "<p>Word looks for letters, not meaning. If you search for <strong>art</strong>, it also finds the letters art inside p<strong>art</strong>y.</p>"
                     "<p>Two boxes help you. <strong>Match case</strong> looks at capital letters.</p><!--term--><p><strong>Find whole words only</strong> leaves longer words alone.</p><!--term-->"
                     "<p>Try it: open Replace and type <strong>art</strong>. See how many matches there are. Then tick <strong>Find whole words only</strong>.</p>",
             "terms": [term("Match case"), term("Find whole words only")], "image": img("whole-words-and-match-case"),
             "doc": doc("The art room is open after the party.", "Our art teacher will start at two.", tools=find),
             "after": "<p>The number of matches goes down from 4 to 2. Party and start are safe.</p>",
             "word": MORE, "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You replace cat with dog and click Replace All. No boxes are ticked. What does the page say?",
             "doc": doc("My cat sat on the catalogue."),
             "options": ["My dog sat on the dogalogue.", "My dog sat on the catalogue.", "My cat sat on the dogalogue.", "My cat sat on the catalogue."],
             "answer": 0, "explain": "The letters cat are also at the start of catalogue, so they change too. Find whole words only would stop this."},
            {"type": "fill", "ask": "Complete the sentences about Find and Replace.",
             "code": ["Ctrl + [[H]] opens the box.", "Find [[whole]] words only", "leaves party alone."],
             "extra": ["V", "long"],
             "explain": "Ctrl + H opens Find and Replace. Find whole words only finds art as a word, not inside other words."},
            {"type": "code", "title": "Find the mistake: Replace All went wrong",
             "html": "<p>Someone wanted to change <strong>art</strong> to <strong>music</strong>. They used Replace All without ticking a box, and now some words are very strange.</p>"
                     "<ul><li>Click <strong>Undo</strong> once to go back.</li><li>Open <strong>Replace</strong>. Change <strong>art</strong> to <strong>music</strong>, with <strong>Find whole words only</strong> ticked.</li></ul>",
             "doc": doc("The music club is having a pmusicy.", "The music teacher will stmusic at six.", history=[["The art club is having a party.", "The art teacher will start at six."]], tools=find),
             "hint": "After Undo, the page says art again. Tick Find whole words only before you click Replace All.",
             "checks": [chk("text", "Line 1 has music club and party", "The first line should be: The music club is having a party. It is {got}.", para=1, is_="The music club is having a party."),
                        chk("text", "Line 2 has music teacher and start", "The second line should be: The music teacher will start at six. It is {got}.", para=2, is_="The music teacher will start at six.")],
             "solution": ["The music club is having a party.", "The music teacher will start at six."]},
            {"type": "code", "title": "Your turn: move the fair to June",
             "html": "<p>The school fair has moved from the month of <strong>May</strong> to <strong>June</strong>. Change the month everywhere, but leave the word <strong>may</strong> alone.</p>"
                     "<p>Use Find and Replace with <strong>Match case</strong> ticked.</p>",
             "doc": doc("The school fair is in May.", "You may bring a friend, and your friend may bring a dog.", "The weather in May is often warm.", "Tell us by 1 May if you want a stall.", tools=find),
             "hint": "Type May with a capital M in the first box and June in the second. Tick Match case, then check there are 3 matches.",
             "checks": [chk("text", "Line 1 says June", "The first line should be: The school fair is in June. It is {got}.", para=1, is_="The school fair is in June."),
                        chk("text", "Line 2 still says may, two times", "The second line should be: You may bring a friend, and your friend may bring a dog. It is {got}.", para=2, is_="You may bring a friend, and your friend may bring a dog."),
                        chk("text", "Lines 3 and 4 say June", "The last two lines should be: The weather in June is often warm. Tell us by 1 June if you want a stall. The page says {got}.", has="The weather in June is often warm. Tell us by 1 June if you want a stall.")],
             "solution": ["The school fair is in June.", "You may bring a friend, and your friend may bring a dog.", "The weather in June is often warm.", "Tell us by 1 June if you want a stall."]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "spelling-and-grammar", "title": "Spelling and Grammar",
        "summary": "Fix words with a red line under them, and find the mistakes that a checker can miss.",
        "steps": [
            {"type": "learn", "title": "Lines under your words",
             "html": "<p>Word checks your spelling while you type. A red wavy line under a word is a <strong>spelling mark</strong>.</p><!--term-->"
                     "<p>A blue double line means the grammar may be wrong, such as <strong>the dogs is</strong> for <strong>the dogs are</strong>.</p>"
                     "<p>Try it: right-click a word with a red line and pick the right spelling. On a phone, tap the word. You can also click <strong>Check spelling</strong> to go through them all.</p>",
             "terms": [term("Spelling mark")], "image": img("spelling-marks"),
             "doc": doc("I recieve a letter every week.", "The dogs is in the gardin.", tools=sel, spell={"recieve": ["receive", "relieve"], "gardin": ["garden", "gardens"]}, grammar={"dogs is": ["dogs are", "dog is"]}),
             "after": "<p>Our page only marks words from a short list for each lesson. Word checks far more words than this.</p>",
             "word": SPELL, "cheat": [{"code": "F7", "say": "Checks spelling and grammar (Mac: Option + Command + L)"}]},
            {"type": "quiz", "ask": "What does a wavy red line under a word tell you?",
             "options": ["The word may be spelled wrong", "The word is too long", "The word is a link to a website", "The word will not print"],
             "answer": 0, "explain": "It means the word is not in Word's dictionary. It may be wrong, or it may be a name that Word does not know."},
            {"type": "learn", "title": "What the checker can miss",
             "html": "<p>Read this: <strong>I got a letter form my aunt.</strong> Can you see the mistake? It should say <strong>from</strong>.</p>"
                     "<p>There may be no red line, because <strong>form</strong> is a real word. It is just the wrong word here.</p>"
                     "<p>Try it: click <strong>Check spelling</strong> and fix the marked word. Then read the page yourself and fix the two mistakes it missed.</p>",
             "image": img("what-the-checker-misses"),
             "doc": doc("We went to the see on Saturday. It was to cold to swim, but we made a big sandcassle.", tools=sel, spell={"sandcassle": ["sandcastle", "sandcastles"]}),
             "after": "<p>The checker found <strong>sandcassle</strong>. You had to find <strong>see</strong> (sea) and <strong>to cold</strong> (too cold) yourself. Reading aloud helps.</p>",
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Which word on this page will most likely have a red line under it?",
             "doc": doc("There coats are wet becuase it rained."),
             "options": ["becuase", "There", "coats", "rained"],
             "answer": 0, "explain": "becuase is not a real word, so it gets a red line. There should be Their, but There is a real word, so the spelling check can miss it."},
            {"type": "fill", "ask": "Complete the sentences about checking.",
             "code": ["Red line: check the", "[[spelling]].", "Blue double line: check", "the [[grammar]]."],
             "extra": ["colour", "page number"],
             "explain": "A red wavy line is about spelling. A blue double line is about grammar."},
            {"type": "code", "title": "Find the mistake: no red lines",
             "html": "<p>There are no red lines on this page, but <strong>three</strong> words are wrong. They are all real words in the wrong place.</p><p>Read each sentence slowly and fix them.</p>",
             "doc": doc("We walked form the station to the beach.", "It was to hot for a coat.", "I found a shell buy the rocks.", tools=sel, spell={"beech": ["beach"]}),
             "hint": "There is one wrong word in each line. Think about: where we started, very hot, and next to the rocks.",
             "checks": [chk("text", "Line 1 is right", "The first line should tell us where they walked from. It is {got}.", para=1, is_="We walked from the station to the beach."),
                        chk("text", "Line 2 is right", "Look at the word before hot in the second line. It is {got}.", para=2, is_="It was too hot for a coat."),
                        chk("text", "Line 3 is right", "Look at the word after shell in the third line. It is {got}.", para=3, is_="I found a shell by the rocks.")],
             "solution": ["We walked from the station to the beach.", "It was too hot for a coat.", "I found a shell by the rocks."]},
            {"type": "code", "title": "Your turn: check the message",
             "html": "<p>Check this message before Ben sends it.</p><ul><li>Fix the two words with a red line.</li><li>Find and fix one real word in the wrong place.</li></ul>",
             "doc": doc("Please come to my party on Wensday.", "You can bring a freind.", "My sisters will bring there games.", tools=sel, spell={"wensday": ["Wednesday", "Wednesdays"], "freind": ["friend", "fried"]}),
             "hint": "The word there is about a place. The games belong to the sisters, so use the word that ends in eir.",
             "checks": [chk("text", "Wednesday is spelled right", "The first line should be: Please come to my party on Wednesday. It is {got}.", para=1, is_="Please come to my party on Wednesday."),
                        chk("text", "friend is spelled right", "The second line should be: You can bring a friend. It is {got}.", para=2, is_="You can bring a friend."),
                        chk("text", "The last line has the right word before games", "The games belong to the sisters. Look at the word before games. The line is {got}.", para=3, is_="My sisters will bring their games.")],
             "solution": ["Please come to my party on Wednesday.", "You can bring a friend.", "My sisters will bring their games."]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-2-quiz-and-project", "title": "Quiz and Project: Fix the Trip Letter",
        "summary": "Check what you learned in Section 2, then fix a letter about a school trip, first here on the page and then in Word.",
        "steps": [
            {"type": "learn", "title": "Section 2 in a nutshell",
             "html": "<ul><li><strong>Select</strong> text first, then change it. <kbd>Ctrl</kbd> + <kbd>A</kbd> selects everything.</li><li><strong>Cut</strong> moves text and <strong>Copy</strong> repeats it. <strong>Paste</strong> puts it at the cursor.</li>"
                     "<li><strong>Keep Text Only</strong> pastes the words without their old look.</li><li>The <strong>\u00b6</strong> button shows spaces and the ends of paragraphs.</li>"
                     "<li><strong>Find and Replace</strong> changes a word everywhere. Check each match first.</li><li>A red line means check the spelling, but always read your work yourself too.</li></ul><p>Answer the questions below, then do the project.</p>"},
            {"type": "quiz", "ask": "Which keys select the whole document?",
             "options": ["Ctrl + A", "Ctrl + C", "Ctrl + S", "Ctrl + H"],
             "answer": 0, "explain": "Ctrl + A selects all. Ctrl + C copies, Ctrl + S saves and Ctrl + H opens Find and Replace."},
            {"type": "quiz", "ask": "You want to move a paragraph to the end of a letter. What do you do after you select it?",
             "options": ["Cut it, click at the end, then paste", "Copy it, click at the end, then cut", "Paste it, click at the end, then cut", "Delete it, click at the end, then copy"],
             "answer": 0, "explain": "Cut takes it off the page and keeps it on the clipboard. Then you click in the new place and paste."},
            {"type": "quiz", "ask": "A spelling check finds every mistake, so you do not need to read your work.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The checker can miss a real word in the wrong place, such as form for from."},
            {"type": "quiz", "ask": "You paste text from a website and it is big and blue. How do you paste only the words?",
             "options": ["Use Keep Text Only", "Use Select All", "Use Show/Hide", "Use Match case"],
             "answer": 0, "explain": "Keep Text Only leaves the font, size and colour behind."},
            {"type": "quiz", "ask": "With the marks showing, you see \u00b6 on a line by itself. What is it?",
             "options": ["An empty paragraph", "A spelling mistake", "A row of spaces", "The end of the document"],
             "answer": 0, "explain": "Someone pressed Enter one time too many. Click on the line and press Backspace to remove it."},
            {"type": "quiz", "ask": "You want to change the name Will to Sam, but not the word will. What should you tick?",
             "options": ["Match case", "Replace All", "Find Next", "Keep Text Only"],
             "answer": 0, "explain": "Match case finds Will with a capital W and leaves will alone. Check each match, because a sentence can start with Will too."},
            {"type": "fill", "ask": "Complete the sentences about moving text.",
             "code": ["[[Cut]] moves text.", "[[Copy]] repeats it."],
             "extra": ["Find", "Undo"],
             "explain": "Cut takes the text away from the first place. Copy leaves it there."},
            {"type": "code", "project": True, "title": "Project: Fix the trip letter",
             "html": "<p>Mrs Silva wrote this letter in a hurry. Fix it before it goes to the parents.</p>"
                     "<ol><li>Move the paragraph that starts <strong>Please send</strong>, so it comes just before the paragraph that starts <strong>The bus</strong>.</li>"
                     "<li>The trip is to <strong>Silver Lake</strong>, not Green Lake. Change the name everywhere.</li>"
                     "<li>Remove the empty line and the extra spaces.</li>"
                     "<li>Fix the word with the red line. Then find and fix one real word in the wrong place.</li></ol>",
             "doc": doc("Dear parents,", "Please send a packed lunch and a bottle of water.", "Class 7 is going to Green Lake on Friday 12 June. Green Lake is an hour away by bus.", "",
                        "The bus  leaves Green Lake at three,  so we will be back form the trip by four.", "Pupils must bring a warm jaket.", "Mrs Silva",
                        tools=["select", "clip", "text", "find"], spell={"jaket": ["jacket", "jackets"]}),
             "hint": "To move the paragraph, click three times in it, cut it, click just before The bus and paste. Use \u00b6 to see the spaces. The hidden mistake is in the paragraph about the bus.",
             "checks": [chk("text", "The paragraph about Class 7 comes second", "The second paragraph should be: Class 7 is going to Silver Lake on Friday 12 June. Silver Lake is an hour away by bus. It is {got}.", para=2, is_="Class 7 is going to Silver Lake on Friday 12 June. Silver Lake is an hour away by bus."),
                        chk("text", "The paragraph about lunch comes third", "The third paragraph should be: Please send a packed lunch and a bottle of water. It is {got}.", para=3, is_="Please send a packed lunch and a bottle of water."),
                        chk("text", "Green Lake has gone from the whole letter", "Green Lake is still in the letter. Use Find and Replace to change every one.", lacks="Green Lake"),
                        chk("text", "The paragraph about the bus is right", "Read the paragraph about the bus again. One real word is wrong. It is {got}.", para=4, is_="The bus leaves Silver Lake at three, so we will be back from the trip by four."),
                        chk("text", "jacket is spelled right", "The fifth paragraph should be: Pupils must bring a warm jacket. It is {got}.", para=5, is_="Pupils must bring a warm jacket."),
                        NO_EXTRA, NO_BLANK],
             "solution": ["Dear parents,", "Class 7 is going to Silver Lake on Friday 12 June. Silver Lake is an hour away by bus.", "Please send a packed lunch and a bottle of water.",
                          "The bus leaves Silver Lake at three, so we will be back from the trip by four.", "Pupils must bring a warm jacket.", "Mrs Silva"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and fix the same letter in the real program. The practice file has the same mistakes as the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>Home</strong> &gt; <strong>Show/Hide \u00b6</strong> to see the spaces and the empty line.</li>"
                     "<li>Move the <strong>Please send</strong> paragraph with <kbd>Ctrl</kbd> + <kbd>X</kbd> and <kbd>Ctrl</kbd> + <kbd>V</kbd>.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>H</kbd> and change <strong>Green Lake</strong> to <strong>Silver Lake</strong>.</li>"
                     "<li>Fix the spelling, then read the letter yourself.</li><li>Save it as <strong>trip-letter</strong>.</li></ol>"
                     "<p>Then open the model answer to compare.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3, 2, 0, 3, 1, 0, 2, 3, 1, 0, 2, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-2.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-2.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
