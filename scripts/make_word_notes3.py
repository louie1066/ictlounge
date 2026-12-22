"""Builds content/word-course/notes-3.json (Word Basic, Section 3 notes). Run: python3 scripts/make_word_notes3.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section3 import BIU, CASE, CLEAR, COLOUR, FONT, HIGH, PAINT, REM, SCRIPT, SIZE, T, rt


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


def look(t, f):
    return {"t": t, "look": f}


B, F, K, A, P = ["select", "biu"], ["select", "font"], ["select", "colour"], ["select", "case"], ["select", "paint"]
C = []
C.append({
    "id": "bold-italic-and-underline", "lesson": "bold-italic-and-underline", "title": "Bold, italic and underline",
    "intro": "<p>These three formats change how a word looks, not what it says.</p><ul><li><strong>Bold</strong> is for words people must not miss.</li><li><strong>Italic</strong> is often for titles of books, films and games.</li><li><strong>Underline</strong> can look like a link on a screen, so use it with care.</li></ul>",
    "terms": terms("Bold", "Italic", "Underline"),
    "steps": ["Select the words you want to change.", "Press <kbd>Ctrl</kbd> + <kbd>B</kbd>, <kbd>Ctrl</kbd> + <kbd>I</kbd> or <kbd>Ctrl</kbd> + <kbd>U</kbd>, or click the button.", "To turn it off, select the words and press the same keys again."],
    "word": BIU, "images": [img("bold-italic-underline")],
    "example": {"title": "One word that matters", "intro": "<p>Make <strong>not</strong> bold, so nobody misses it.</p>",
                "doc": doc("Please do not feed the ducks.", tools=B),
                "explain": ["Double-click the word not.", "Click <strong>B</strong>. The button gets a blue border to show that bold is on.", "Click <strong>B</strong> again to turn it off."]},
    "mistakes": [{"wrong": "Making a whole page bold", "why": "If everything is bold, nothing stands out.", "right": "Make only a few important words bold"},
                 {"wrong": "Clicking B before you select the text", "why": "Then bold is on for the next words you type, not for the words already there.", "right": "Select first, then click B"}],
    "practice": [
        task("Easy", "Do not be late", "<p>Make <strong>nine</strong> bold.</p>", doc("The exam starts at nine.", tools=B), [rt("The exam starts at ", ("nine", "b"), ".")],
             "<p>Double-click nine and press Ctrl + B.</p>"),
        task("Medium", "Fix the formats", "<p>Put the game title <strong>Star Garden</strong> in italics and take the underline off <strong>best</strong>.</p>", doc(rt("The ", ("best", "u"), " game I have played is Star Garden."), tools=B), [rt("The best game I have played is ", ("Star Garden", "i"), ".")],
             "<p>Drag across Star Garden and press Ctrl + I. Double-click best and press Ctrl + U to turn the underline off.</p>")],
    "remember": REM[1]})
C.append({
    "id": "font-and-size", "lesson": "font-and-size", "title": "Font and size",
    "intro": "<p>The <strong>font</strong> is the design of the letters. The <strong>font size</strong> is how big they are, measured in points (pt).</p><p>Use one font and one size for all your main text. Give the title a bigger size, so people read it first.</p>",
    "terms": terms("Font", "Font size", "Point (pt)"),
    "steps": ["Select the text. Press <kbd>Ctrl</kbd> + <kbd>A</kbd> if you want to change everything.", "Click the arrow beside the font name and choose a font.", "Click the arrow beside the size and choose a number.", "Select the title and make it bigger, such as 20 to 28 pt."],
    "word": FONT, "images": [img("same-words-different-fonts"), img("sizes-in-points")],
    "example": {"title": "From plain to clear", "intro": "<p>Give the title a bigger size, and see how the page changes.</p>",
                "doc": doc("Pet show", "Bring your pet to the field on Sunday.", "Prizes for every animal.", tools=F),
                "explain": ["Click three times in <strong>Pet show</strong>.", "Click <strong>12</strong> and choose <strong>28</strong>.", "Now you can see at once what the page is about."]},
    "mistakes": [{"wrong": "Making text bigger to fill the page", "why": "A long text at 18 pt is tiring to read.", "right": "Keep main text at 11 or 12 pt and add more facts if you need them"},
                 {"wrong": "Changing the size of one line at a time", "why": "It is easy to miss a line, and then the sizes do not match.", "right": "Select all the main text first, then choose one size"}],
    "practice": [
        task("Easy", "A bigger title", "<p>Make the title <strong>24 pt</strong>.</p>", doc("Our school garden", "We grow beans, carrots and mint.", tools=F), [look("Our school garden", "s:24"), "We grow beans, carrots and mint."],
             "<p>Click three times in the title, click the size and choose 24.</p>"),
        task("Medium", "One look for the text", "<p>Make all the text <strong>Verdana</strong>. Then make the title <strong>20 pt</strong> and the other lines <strong>12 pt</strong>.</p>",
             doc(look("Computer club", "f:times s:11"), look("Learn to make a game.", "f:comic s:16"), look("No experience needed.", "s:9"), tools=F), [look("Computer club", "f:verdana s:20"), look("Learn to make a game.", "f:verdana"), look("No experience needed.", "f:verdana")],
             "<p>Press Ctrl + A, then choose Verdana and 12. Select only the title and choose 20.</p>")],
    "remember": REM[2]})
C[-1]["word"] = {**FONT, "path": "Home > Font or Font Size", "win": SIZE["win"]}
C.append({
    "id": "text-colour-and-highlight", "lesson": "text-colour-and-highlight", "title": "Text colour and highlight",
    "intro": "<p><strong>Font colour</strong> changes the letters. A <strong>highlight</strong> colours the space behind them.</p><p>Some people cannot tell some colours apart, and a black printer shows no colour at all. If a colour means something, say it in another way too.</p>",
    "terms": terms("Font colour", "Highlight"),
    "steps": ["Select the text.", "Click the arrow beside <strong>Font Color</strong> or <strong>Text Highlight Color</strong>.", "Choose a colour.", "To remove a highlight, select the text and choose <strong>No Color</strong>. For black letters, choose <strong>Automatic</strong>."],
    "word": {**HIGH, "path": "Home > Font Color or Text Highlight Color"}, "images": [img("colour-or-highlight")],
    "example": {"title": "Notes for yourself", "intro": "<p>Highlight the part you still have to check.</p>",
                "doc": doc("The castle was built in 1290.", "Ask the guide about the bridge.", tools=K),
                "explain": ["Click three times in the second line.", "Click <strong>Highlight</strong> and choose <strong>Yellow</strong>.", "When you have finished, choose <strong>No Color</strong> to remove it."]},
    "mistakes": [{"wrong": "Writing: the red words are important", "why": "Some readers cannot see which words are red.", "right": "Make the words bold as well, or add the word Important"},
                 {"wrong": "Choosing a white font colour to hide a highlight", "why": "The highlight is still there, and now nobody can read the words.", "right": "Choose No Color for the highlight"}],
    "practice": [
        task("Easy", "A blue title", "<p>Make the title <strong>Dark Blue</strong>.</p>", doc(look("Ocean animals", "b s:20"), "A blue whale is longer than a bus.", tools=K), [look("Ocean animals", "b s:20 c:darkblue"), "A blue whale is longer than a bus."],
             "<p>Click three times in the title, click the A button and choose Dark Blue.</p>"),
        task("Medium", "Clean up the highlights", "<p>Leave a yellow highlight only on <strong>Tuesday</strong>. Remove the others.</p>", doc(rt(("Homework", "h:pink"), " is for ", ("Tuesday", "h:yellow"), "."), rt("Read ", ("page 14", "h:turquoise"), " first."), tools=K), [rt("Homework is for ", ("Tuesday", "h:yellow"), "."), "Read page 14 first."],
             "<p>Select Homework and choose No Color. Do the same with page 14.</p>")],
    "remember": REM[3]})
C.append({
    "id": "case-superscript-and-subscript", "lesson": "case-superscript-and-subscript", "title": "Case, superscript and subscript",
    "intro": "<p><strong>Change Case</strong> switches between small and capital letters for you.</p><p><strong>Superscript</strong> puts small text above the line, as in m\u00b2. <strong>Subscript</strong> puts it below the line, as in H\u2082O.</p>",
    "terms": terms("Change Case", "Superscript", "Subscript"),
    "steps": ["To change the case, select the text, click <strong>Aa</strong> and choose a case. You can also press <kbd>Shift</kbd> + <kbd>F3</kbd>.", "Check names yourself. They need a capital letter.", "For a small number, select <strong>only</strong> that number.", "Click <strong>x\u00b2</strong> to move it up or <strong>x\u2082</strong> to move it down."],
    "word": {**SCRIPT, "path": "Home > Change Case, Superscript or Subscript", "win": CASE["win"] + " (changes the case)", "mac": CASE["mac"] + " (changes the case)"}, "images": [img("change-case"), img("superscript-and-subscript")],
    "example": {"title": "A title and a unit", "intro": "<p>Change the title to <strong>UPPERCASE</strong> and move the 2 up.</p>",
                "doc": doc("room for rent", "The room is 14 m2.", tools=A),
                "explain": ["Click three times in the title, click <strong>Aa</strong> and choose <strong>UPPERCASE</strong>.", "Click just after the 2, hold <kbd>Shift</kbd> and press the left arrow once.", "Click <strong>x\u00b2</strong>."]},
    "mistakes": [{"wrong": "Selecting all of m2 before you click x\u00b2", "why": "Then the m goes up too.", "right": "Select only the 2"},
                 {"wrong": "Writing long texts in UPPERCASE", "why": "Whole sentences in capitals are slow to read, and they can look like shouting.", "right": "Use sentence case, and bold for a word that matters"}],
    "practice": [
        task("Easy", "Caps Lock again", "<p>Change this to sentence case.</p>", doc("wE ARE CLOSED TODAY. pLEASE COME BACK TOMORROW.", tools=A), ["We are closed today. Please come back tomorrow."],
             "<p>Press Ctrl + A, click Aa and choose Sentence case. If there were a name in the text, you would have to give it a capital letter yourself.</p>"),
        task("Medium", "Air", "<p>Make the <strong>2</strong> in O2 and the <strong>2</strong> in CO2 subscripts.</p>", doc("We breathe in O2 and breathe out CO2.", tools=A), [rt("We breathe in O", ("2", "sub"), " and breathe out CO", ("2", "sub"), ".")],
             "<p>Select one 2 at a time and click x\u2082. O\u2082 is oxygen and CO\u2082 is carbon dioxide.</p>"),
        task("Challenge", "A maths rule", "<p>Make both small numbers superscripts, so the line says 3 squared plus 4 squared equals 25.</p>", doc("32 + 42 = 25", tools=A), [rt("3", ("2", "sup"), " + 4", ("2", "sup"), " = 25")],
             "<p>Select the 2 after the 3 and click x\u00b2. Do the same with the 2 after the 4. Leave the 2 in 25 alone. Now it is right: 9 + 16 = 25.</p>")],
    "remember": REM[4]})
C.append({
    "id": "format-painter-and-clear-formatting", "lesson": "format-painter-and-clear-formatting", "title": "Format Painter and Clear All Formatting",
    "intro": "<p>The <strong>Format Painter</strong> copies the look of some text and puts it on other text. The words stay the same.</p><p><strong>Clear All Formatting</strong> does the opposite: it takes the formats away. Only a highlight stays.</p>",
    "terms": terms("Format Painter", "Clear All Formatting"),
    "steps": ["Select text that has the look you want.", "Click <strong>Format Painter</strong> once, or double-click it to paint many times.", "Select the text you want to change.", "If you double-clicked, press <kbd>Esc</kbd> when you have finished.", "To start again, select the text and click <strong>Clear All Formatting</strong>."],
    "word": {**PAINT, "path": "Home > Format Painter, or Home > Clear All Formatting"}, "images": [img("format-painter"), img("clear-all-formatting")],
    "example": {"title": "Three matching names", "intro": "<p>Give <strong>Yuki</strong> and <strong>Rosa</strong> the look of <strong>Omar</strong>.</p>",
                "doc": doc(rt(("Omar", "b c:darkred"), " brings the drinks."), "Yuki brings the plates.", "Rosa brings the music.", tools=P),
                "explain": ["Double-click the word Omar.", "Double-click <strong>Format Painter</strong>.", "Double-click Yuki, then Rosa.", "Press <kbd>Esc</kbd>."]},
    "mistakes": [{"wrong": "Copy and paste to get the same look", "why": "That brings the words too.", "right": "Use the Format Painter, which copies only the look"},
                 {"wrong": "Thinking Clear All Formatting did not work", "why": "The highlight is still there, but the other formats have gone.", "right": "Choose No Color to remove the highlight as well"}],
    "practice": [
        task("Easy", "Paint one heading", "<p>Give <strong>Afternoon</strong> the same look as <strong>Morning</strong>.</p>", doc(look("Morning", "b s:16 c:purple"), "We visit the farm.", "Afternoon", "We walk by the river.", tools=P), [look("Morning", "b s:16 c:purple"), "We visit the farm.", look("Afternoon", "b s:16 c:purple"), "We walk by the river."],
             "<p>Double-click Morning, click Format Painter, then double-click Afternoon.</p>"),
        task("Medium", "Start again", "<p>Take both lines back to the normal look. Remove the highlight too.</p>", doc(look("The lift is broken.", "b i s:22 c:red"), look("Please use the stairs.", "f:comic h:brightgreen"), tools=["select", "paint", "colour"]), ["The lift is broken.", "Please use the stairs."],
             "<p>Press Ctrl + A and click Clear All Formatting. Then click Highlight and choose No Color.</p>")],
    "remember": REM[5]})
C.append({
    "id": "readable-text", "lesson": "readable-text", "title": "Readable text",
    "intro": "<p>A good page is easy to read for everybody. Check three things:</p><ul><li><strong>Contrast:</strong> is the text very different from the paper?</li><li><strong>Fonts:</strong> are there only one or two, and are they plain?</li><li><strong>Size:</strong> is the main text 11 or 12 pt?</li></ul>",
    "terms": terms("Contrast", "Sans serif font"),
    "steps": ["Look at your page from one big step away. Can you still read it?", "Change pale text to <strong>Automatic</strong> or another dark colour.", "Choose one plain font for the main text.", "Set the main text to 11 or 12 pt.", "Make only the title and the headings bigger."],
    "word": COLOUR, "images": [img("weak-and-strong-contrast"), img("serif-and-sans-serif")],
    "example": {"title": "Find the weak spots", "intro": "<p>Two lines on this page are hard to read. Can you see why?</p>",
                "doc": doc(look("Fire exit", "b s:24"), look("Turn left at the end.", "c:lightgreen"), look("Do not use the lift.", "s:8"), tools=["select", "font", "colour"]),
                "explain": ["The second line is light green on white, so the contrast is weak. Choose <strong>Automatic</strong>.", "The third line is only 8 pt. Choose <strong>12</strong>.", "The title is big, bold and dark, so it is fine."]},
    "mistakes": [{"wrong": "Yellow or light grey letters on white paper", "why": "The two colours are too close, so the words almost disappear.", "right": "Use black, dark blue or another dark colour"},
                 {"wrong": "A new font for every line", "why": "The reader looks at the fonts, not at the message.", "right": "Use one font for the text, and one more for the title if you like"}],
    "practice": [
        task("Easy", "Stronger colours", "<p>Give both lines the normal black colour.</p>", doc(look("Quiet, please", "c:orange"), look("People are working.", "c:lightblue"), tools=K), ["Quiet, please", "People are working."],
             "<p>Press Ctrl + A, click the A button and choose Automatic.</p>"),
        task("Medium", "Easy to read", "<p>Make all the text <strong>Arial</strong> and <strong>12 pt</strong>. Then make the title <strong>24 pt</strong>.</p>", doc(look("Chess evening", "f:impact s:10"), look("Bring your own board if you have one.", "f:comic s:9"), look("We finish at eight.", "f:times s:16"), tools=F), [look("Chess evening", "f:arial s:24"), look("Bring your own board if you have one.", "f:arial"), look("We finish at eight.", "f:arial")],
             "<p>Press Ctrl + A, then choose Arial and 12. Select the title and choose 24.</p>")],
    "remember": REM[6]})

(WC / "notes-3.json").write_text(json.dumps({
    "title": "Section 3 Notes: Making Text Look Good",
    "summary": "Detailed notes for Word Basic Section 3: bold, italic and underline, fonts and sizes, colour and highlight, Change Case, superscript and subscript, the Format Painter, Clear All Formatting and readable text, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-3.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
