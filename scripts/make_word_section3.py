"""Builds content/word-course/section-3.json (Word Basic, Section 3 Making Text Look Good). Run: python3 scripts/make_word_section3.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes3.py. Practice files: scripts/make_word_practice.py 3.

Checked on 22 Dec 2026 against Microsoft support: Keyboard shortcuts in Word (Ctrl + B, I, U, Shift + F3, Ctrl + Shift + > and <, Ctrl + Spacebar,
Ctrl + Alt + C and V), Change the capitalization or case of text (names of the choices), Use the Format Painter (double-click, Esc), Clear all text
formatting (Home > Clear All Formatting), Format text as superscript or subscript in Word. Microsoft's pages do not agree about the subscript keys,
so the lesson teaches the buttons. Not on a Microsoft support page: Clear All Formatting leaves the highlight (University of Pennsylvania guide)."""
import json

from make_word_section1 import WC, chk, doc, img

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Bold": "Makes text thicker and darker so that it stands out.",
    "Italic": "Makes text lean to the right, often for the title of a book or film.",
    "Underline": "Puts a line under text.",
    "Font": "The design of the letters, such as Arial or Times New Roman.",
    "Font size": "How big the letters are.",
    "Point (pt)": "The unit for font size. A bigger number means bigger letters.",
    "Font colour": "The colour of the letters.",
    "Highlight": "Puts a bright colour behind text, like a highlighter pen.",
    "Change Case": "Switches text between small letters and capital letters without typing it again.",
    "Superscript": "Small text that sits above the normal line, such as the 2 in 10\u00b2.",
    "Subscript": "Small text that sits below the normal line, such as the 2 in H\u2082O.",
    "Format Painter": "Copies the look of some text and puts it on other text.",
    "Clear All Formatting": "Takes the selected text back to its normal look.",
    "Contrast": "How different the text colour is from the colour behind it.",
    "Sans serif font": "A font with no small lines at the ends of its letters, such as Arial.",
}
REM = {
    1: ["Select the text first, then press Ctrl + B, Ctrl + I or Ctrl + U.", "Press the same keys again to turn it off."],
    2: ["Use one size for all your main text and a bigger size for the title."],
    3: ["Choose No Color to remove a highlight.", "Do not use colour as the only way to show that something is important."],
    4: ["Press Shift + F3 to change the case.", "Superscript goes up and subscript goes down."],
    5: ["Click Format Painter once to use it once.", "Double-click it to use it many times, then press Esc to stop."],
    6: ["Use dark text on a light background.", "Use one or two fonts, and make your main text 11 or 12 pt."],
}


def term(word):
    return {"word": word, "say": T[word]}


def rt(*parts):
    """A paragraph with formats: rt("The ", ("cat", "b c:red"), " sat."). The formats are listed at the top of js/word-course.js."""
    t, m = "", []
    for p in parts:
        s, look = (p, "") if isinstance(p, str) else p
        t += s
        m.append([len(s), look])
    return {"t": t, "m": m}


def fmt(label, fail, words=None, **kw):
    """A format check. words: what to look at (or para=2, or nothing for the whole page). The formats go in is_={...}."""
    return chk("format", label, fail, **({"words": words} if words else {}), **kw)


CONTRAST = chk("contrast", "All the text has strong contrast with the paper", "This part is hard to read: {got}. Choose a darker font colour.")

# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
BIU = {"path": "Home > Bold, Italic or Underline", "win": "Ctrl + B (bold), Ctrl + I (italic), Ctrl + U (underline)", "mac": "Command + B (bold), Command + I (italic), Command + U (underline)",
       "note": "The buttons are in the Font group. If the cursor is inside a word, Word changes the whole word, so you do not have to select it."}
FONT = {"path": "Home > Font", "note": "Click the small arrow beside the name to see the list. Word can show more fonts than our page. A font can only show on a computer that has it, so your page may look a little different on another computer."}
SIZE = {"path": "Home > Font Size", "win": "Ctrl + Shift + > (bigger), Ctrl + Shift + < (smaller)",
        "note": "You can also click in the Font Size box, type a number and press <kbd>Enter</kbd>."}
COLOUR = {"path": "Home > Font Color", "note": "Click the small arrow beside the button to choose a colour. Choose <strong>Automatic</strong> to go back to black."}
HIGH = {"path": "Home > Text Highlight Color", "note": "Click the small arrow beside the button to choose a colour, or <strong>No Color</strong> to remove the highlight."}
CASE = {"path": "Home > Change Case", "win": "Shift + F3", "mac": "Fn + Shift + F3", "note": "The button shows <strong>Aa</strong>. Press the keys again until you see the case you want."}
SCRIPT = {"path": "Home > Superscript or Subscript", "note": "The buttons show <strong>x\u00b2</strong> and <strong>x\u2082</strong>. Click the same button again to go back to normal."}
PAINT = {"path": "Home > Format Painter", "win": "Ctrl + Alt + C (copy the look), Ctrl + Alt + V (paste the look)", "note": "The button is a paintbrush in the Clipboard group."}
CLEAR = {"path": "Home > Clear All Formatting", "win": "Ctrl + Space (font formats only)", "note": "The button is in the Font group and shows a letter A with an eraser."}


def lessons():
    out = []
    biu, font, colour, case, paint = ["select", "biu"], ["select", "font"], ["select", "colour"], ["select", "case"], ["select", "paint"]
    HEAD = "b s:16 c:blue"

    # ---------- Lesson 1 ----------
    out.append({
        "id": "bold-italic-and-underline", "title": "Bold, Italic and Underline",
        "summary": "Make words stand out with bold, show titles in italics, and learn when to leave text alone.",
        "steps": [
            {"type": "learn", "title": "Make a word stand out",
             "html": "<p>Some words matter more than others, such as a date or a warning. <strong>Bold</strong> helps people see them.</p><!--term-->"
                     "<p>Use <strong>italic</strong> for the title of a book, film or game.</p><!--term-->"
                     "<p>Try it: double-click <strong>Friday</strong> and click <strong>B</strong>. Then drag across <strong>The Lost Key</strong> and click <strong>I</strong>.</p>",
             "terms": [term("Bold"), term("Italic")], "image": img("bold-italic-underline"),
             "doc": doc("Book club meets on Friday.", "We are reading The Lost Key.", tools=biu),
             "after": "<p>The words are the same, but now your eyes go to <strong>Friday</strong> first.</p>",
             "word": BIU, "cheat": [{"code": "Ctrl + B", "say": "Bold (Mac: Command + B)"}, {"code": "Ctrl + I", "say": "Italic (Mac: Command + I)"}]},
            {"type": "quiz", "ask": "You are writing about a film. How should its title look?",
             "options": ["In italics", "Underlined twice", "In capital letters", "In a bigger size"],
             "answer": 0, "explain": "Titles of books, films and games are often in italics, so readers can see where the title starts and ends."},
            {"type": "learn", "title": "Underline, and turning it off",
             "html": "<p>You can also <strong>underline</strong> text.</p><!--term-->"
                     "<p>Be careful with it. On a screen, underlined words can look like a link, so bold is often a better choice.</p>"
                     "<p>To turn a format off, select the text and click the same button again.</p>"
                     "<p>Try it: someone underlined <strong>pencil</strong>. Take the line away and make the word bold.</p>",
             "terms": [term("Underline")],
             "doc": doc(rt("Please bring a ", ("pencil", "u"), " to the test."), tools=biu),
             "after": "<p>Look at the buttons when a word is selected. A button with a blue border is on.</p>",
             "cheat": [{"code": "Ctrl + U", "say": "Underline (Mac: Command + U)"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The word hot is bold. You select it and press Ctrl + B once. How does it look now?",
             "doc": doc(rt("Careful, the plate is ", ("hot", "b"), ".")),
             "options": ["Normal, not bold", "Twice as bold", "Bold and italic", "Bold and underlined"],
             "answer": 0, "explain": "The same keys turn bold on and off. The word was bold, so now it is normal."},
            {"type": "fill", "ask": "Which keys do these jobs?",
             "code": ["Thicker text: Ctrl + [[B]]", "Text that leans: Ctrl + [[I]]"],
             "extra": ["C", "Z"],
             "explain": "B is for bold and I is for italic. Ctrl + C copies and Ctrl + Z undoes."},
            {"type": "code", "title": "Find the mistake: everything is bold",
             "html": "<p>All of this message is bold, so nothing stands out. Only the time <strong>8:15</strong> should be bold.</p>",
             "doc": doc({"t": "The bus to the museum leaves at 8:15.", "look": "b"}, {"t": "Please meet at the main gate.", "look": "b"}, tools=biu),
             "hint": "Press Ctrl + A and click B to turn bold off everywhere. Then select 8:15 and click B again.",
             "checks": [fmt("The time 8:15 is bold", "8:15 should be bold. It is {got}.", "8:15", is_={"bold": True}),
                        chk("only", "Nothing else is bold", "{got} is still bold. Select it and click B.", key="bold", words=["8:15"]),
                        chk("text", "The words have not changed", "The page should say: The bus to the museum leaves at 8:15. Please meet at the main gate. It says {got}.", is_="The bus to the museum leaves at 8:15. Please meet at the main gate.")],
             "solution": ["The bus to the museum leaves at 8:15.", "Please meet at the main gate.", "[Format everything: Not bold]", "[Format 8:15: Bold]"]},
            {"type": "code", "title": "Your turn: a book review",
             "html": "<p>Make this review easier to read.</p><ul><li>Make the whole first line bold.</li><li>Put the title <strong>The Paper Boat</strong> in italics in the second line.</li><li>Take the underline off <strong>very</strong>.</li></ul>",
             "doc": doc("My book review", "I have just finished The Paper Boat.", rt("It is a ", ("very", "u"), " funny story."), tools=biu),
             "hint": "Click three times in the first line to select all of it. For The Paper Boat, hold the mouse button down and drag across the three words.",
             "checks": [fmt("The first line is bold", "All of the first line should be bold. Part of it is {got}.", para=1, is_={"bold": True}),
                        fmt("The Paper Boat is in italics", "The Paper Boat should be in italics. It is {got}.", "The Paper Boat", is_={"italic": True}),
                        chk("only", "Nothing else is in italics", "{got} should not be in italics.", key="italic", words=["The Paper Boat"]),
                        chk("only", "Nothing is underlined", "{got} is still underlined. Select it and click U.", key="underline", words=[])],
             "solution": ["My book review", "I have just finished The Paper Boat.", "It is a very funny story.", "[Format line 1: Bold]", "[Format The Paper Boat: Italic]", "[Format very: Not underline]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "font-and-size", "title": "Font and Size",
        "summary": "Choose a font, set the size in points, and make the title bigger than the main text.",
        "steps": [
            {"type": "learn", "title": "Choose a font",
             "html": "<p>The same words can look serious or fun. It depends on the <strong>font</strong>.</p><!--term-->"
                     "<p>Try it: press <kbd>Ctrl</kbd> + <kbd>A</kbd> to select everything. Click <strong>Aptos</strong> above the page and choose another font. Try three or four.</p>",
             "terms": [term("Font")], "image": img("same-words-different-fonts"),
             "doc": doc("Music night", "Come and sing with us on Saturday.", tools=font),
             "after": "<p><strong>Aptos</strong> is the font Word starts with. If your device does not have a font, you see one that is close to it.</p>",
             "word": FONT, "cheat": [{"code": "Home > Font", "say": "Changes the design of the letters"}]},
            {"type": "quiz", "ask": "What changes when you choose a different font?",
             "options": ["The design of the letters", "The words on the page", "The size of the paper", "The language of the text"],
             "answer": 0, "explain": "A font changes how the letters are drawn. The words stay the same."},
            {"type": "learn", "title": "Choose a size",
             "html": "<p>The <strong>font size</strong> tells Word how big to make the letters.</p><!--term--><p>It is measured in <strong>points</strong>.</p><!--term-->"
                     "<p>Main text is often 11 or 12 pt. A title should be bigger, such as 24 pt, so people see it first.</p>"
                     "<p>Try it: click three times in <strong>Music night</strong>. Click <strong>12</strong> above the page and choose <strong>24</strong>.</p>",
             "terms": [term("Font size"), term("Point (pt)")], "image": img("sizes-in-points"),
             "doc": doc("Music night", "Come and sing with us on Saturday.", tools=font),
             "after": "<p>If you select text with two different sizes, the size box is empty. Word cannot show two numbers at once.</p>",
             "word": SIZE, "cheat": [{"code": "Home > Font Size", "say": "Changes how big the letters are"}, {"code": "Ctrl + Shift + >", "say": "One size bigger"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The title is 24 pt and the rest is 12 pt. You press Ctrl + A and choose 14. What happens to the title?",
             "doc": doc({"t": "Bake sale", "look": "s:24"}, "All cakes cost one coin."),
             "options": ["It gets smaller", "It gets bigger", "It stays the same size", "It disappears"],
             "answer": 0, "explain": "Everything was selected, so all the text is now 14 pt. The title was 24 pt, so it got smaller."},
            {"type": "fill", "ask": "Complete the sentences about size.",
             "code": ["Size is measured in", "[[points]].", "Make the [[title]] bigger", "than the main text."],
             "extra": ["words", "margin"],
             "explain": "The unit is the point (pt). A bigger title is the first thing people see."},
            {"type": "code", "title": "Find the mistake: the wrong thing is big",
             "html": "<p>The title of this notice is tiny and the main text is huge.</p><ul><li>Make the title <strong>24 pt</strong>.</li><li>Make the two lines of main text <strong>12 pt</strong>.</li></ul>",
             "doc": doc({"t": "Lost property", "look": "s:9"}, {"t": "We have three umbrellas and a blue hat.", "look": "s:22"}, {"t": "Come to the office to collect them.", "look": "s:22"}, tools=font),
             "hint": "Click three times in the title and choose 24. Then drag across the other two lines and choose 12.",
             "checks": [fmt("The title is 24 pt", "The title should be 24 pt. It is {got}.", para=1, is_={"size": 24}),
                        fmt("The second line is 12 pt", "The second line should be 12 pt. It is {got}.", para=2, is_={"size": 12}),
                        fmt("The third line is 12 pt", "The third line should be 12 pt. It is {got}.", para=3, is_={"size": 12})],
             "solution": ["Lost property", "We have three umbrellas and a blue hat.", "Come to the office to collect them.", "[Format everything: 12 pt]", "[Format line 1: 24 pt]"]},
            {"type": "code", "title": "Your turn: a poster for a play",
             "html": "<p>Set the fonts and sizes.</p><ul><li>Title: <strong>Georgia</strong>, <strong>28 pt</strong>.</li><li>The other two lines: <strong>Arial</strong>, <strong>14 pt</strong>.</li></ul>",
             "doc": doc("The Moon Garden", "A play by Class 8", "Main hall, Tuesday at six", tools=font),
             "hint": "First press Ctrl + A and set Arial and 14 for everything. Then select only the title and change it.",
             "checks": [fmt("The title is in Georgia", "The title should be in Georgia. It is {got}.", para=1, is_={"font": "Georgia"}), fmt("The title is 28 pt", "The title should be 28 pt. It is {got}.", para=1, is_={"size": 28}),
                        fmt("The second line is Arial, 14 pt", "The second line should be Arial, 14 pt. It is {got}.", para=2, is_={"font": "Arial", "size": 14}),
                        fmt("The third line is Arial, 14 pt", "The third line should be Arial, 14 pt. It is {got}.", para=3, is_={"font": "Arial", "size": 14})],
             "solution": ["The Moon Garden", "A play by Class 8", "Main hall, Tuesday at six", "[Format everything: Arial, 14 pt]", "[Format line 1: Georgia, 28 pt]"]},
        ]})

    # ---------- Lesson 3 ----------
    out.append({
        "id": "text-colour-and-highlight", "title": "Text Colour and Highlight",
        "summary": "Colour the letters or the space behind them, remove a highlight, and help people who cannot see the colours.",
        "steps": [
            {"type": "learn", "title": "Colour the letters",
             "html": "<p>The <strong>font colour</strong> changes the letters. In Word the button is called <strong>Font Color</strong>, with the American spelling.</p><!--term-->"
                     "<p>Try it: click three times in the title. Click the <strong>A</strong> with a coloured line under it and choose <strong>Dark Blue</strong>.</p>",
             "terms": [term("Font colour")], "doc": doc({"t": "Sports day", "look": "b s:24"}, "Bring a hat and sun cream.", tools=colour),
             "after": "<p>One colour for the title is enough. Too many colours make a page hard to read.</p>",
             "word": COLOUR, "cheat": [{"code": "Home > Font Color", "say": "Colours the letters"}]},
            {"type": "quiz", "ask": "Which choice takes coloured text back to normal black?",
             "options": ["Automatic", "Bold", "Undo All", "Light Grey"],
             "answer": 0, "explain": "Automatic is the normal font colour. On a white page it is black."},
            {"type": "learn", "title": "Colour behind the letters",
             "html": "<p>A <strong>highlight</strong> is good for something you want to check or remember.</p><!--term-->"
                     "<p>Try it: highlight <strong>Monday</strong> in yellow. Then remove the highlight from <strong>library</strong>: select the word, click <strong>Highlight</strong> and choose <strong>No Color</strong>.</p>",
             "terms": [term("Highlight")], "image": img("colour-or-highlight"),
             "doc": doc(rt("Return the book to the ", ("library", "h:brightgreen"), " by Monday."), tools=colour),
             "after": "<p>Some people cannot see the difference between red and green, and many printers use only black. If a colour means something, show it in another way too, such as with bold or a word.</p>",
             "word": HIGH, "cheat": [{"code": "Home > Text Highlight Color", "say": "Colours the space behind the letters"}, {"code": "No Color", "say": "Removes a highlight"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "The word late has a yellow highlight. You select it and choose Dark Red as the font colour. How does it look?",
             "doc": doc(rt("Do not be ", ("late", "h:yellow"), ".")),
             "options": ["Dark red letters on yellow", "Black letters on dark red", "Yellow letters on dark red", "Dark red letters on white"],
             "answer": 0, "explain": "The font colour changes only the letters. The highlight stays behind them."},
            {"type": "fill", "ask": "Complete the sentences about colour.",
             "code": ["Font colour changes", "the [[letters]].", "A highlight goes", "[[behind]] them."],
             "extra": ["paper", "above"],
             "explain": "Font colour is for the letters. A highlight is like a highlighter pen: it colours the space behind them."},
            {"type": "code", "title": "Find the mistake: only the colour tells you",
             "html": "<p>The note says that the red things are the most important. If you print it in black, nobody can tell which ones they are.</p>"
                     "<ul><li>Make the two <strong>dark red</strong> lines bold as well. Keep their colour.</li><li>Do not make the other lines bold.</li></ul>",
             "doc": doc("Camping list: pack the bold things first", {"t": "Tent", "look": "c:darkred"}, "Playing cards", {"t": "Torch", "look": "c:darkred"}, "Camera", tools=["select", "biu", "colour"]),
             "hint": "Double-click Tent and click B. Do the same for Torch.",
             "checks": [fmt("Tent is bold and dark red", "Tent should be bold and dark red. It is {got}.", "Tent", is_={"bold": True, "colour": "Dark Red"}),
                        fmt("Torch is bold and dark red", "Torch should be bold and dark red. It is {got}.", "Torch", is_={"bold": True, "colour": "Dark Red"}),
                        chk("only", "Nothing else is bold", "{got} should not be bold.", key="bold", words=["Tent", "Torch"])],
             "solution": ["Camping list: pack the bold things first", "Tent", "Playing cards", "Torch", "Camera", "[Format Tent: Bold]", "[Format Torch: Bold]"]},
            {"type": "code", "title": "Your turn: a changed time",
             "html": "<p>Swimming starts at a new time. Make sure people notice.</p><ul><li>Make the title <strong>Dark Blue</strong>.</li><li>Highlight <strong>half past five</strong> in <strong>Yellow</strong>.</li><li>Remove the highlight from <strong>five lanes</strong>.</li></ul>",
             "doc": doc({"t": "Swimming lessons", "look": "b s:20"}, "The new time is half past five.", rt("The pool has ", ("five lanes", "h:pink"), "."), tools=colour),
             "hint": "Drag across half past five before you click Highlight. To remove a highlight, select the words and choose No Color.",
             "checks": [fmt("The title is Dark Blue", "The title should be Dark Blue. It is {got}.", para=1, is_={"colour": "Dark Blue"}),
                        fmt("half past five has a yellow highlight", "half past five should have a yellow highlight. It is {got}.", "half past five", is_={"highlight": "Yellow"}),
                        chk("only", "Nothing else is highlighted", "{got} is still highlighted. Select it and choose No Color.", key="highlight", words=["half past five"])],
             "solution": ["Swimming lessons", "The new time is half past five.", "The pool has five lanes.", "[Format line 1: Dark Blue]", "[Format half past five: Yellow highlight]", "[Format five lanes: No highlight]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "case-superscript-and-subscript", "title": "Case, Superscript and Subscript",
        "summary": "Fix text typed with Caps Lock on, and write m\u00b2 and H\u2082O the right way.",
        "steps": [
            {"type": "learn", "title": "Change the case",
             "html": "<p>Capital letters are called uppercase and small letters are called lowercase. If you type with <kbd>Caps Lock</kbd> on by mistake, you do not have to start again.</p><!--term-->"
                     "<p>Try it: press <kbd>Ctrl</kbd> + <kbd>A</kbd>. Click <strong>Aa</strong> above the page and choose <strong>Sentence case.</strong> Then try the other choices.</p>",
             "terms": [term("Change Case")], "image": img("change-case"),
             "doc": doc("wELCOME TO OUR SCHOOL. tHE OFFICE IS ON THE LEFT.", tools=case),
             "after": "<p><strong>Sentence case.</strong> gives a capital letter only to the start of each sentence. It does not know names, so check words such as <strong>Ana</strong> and <strong>Rome</strong> yourself.</p>",
             "word": CASE, "cheat": [{"code": "Shift + F3", "say": "Changes the case (Mac: Fn + Shift + F3)"}]},
            {"type": "quiz", "ask": "Which choice changes red paper kite to Red Paper Kite?",
             "options": ["Capitalize Each Word", "Sentence case.", "UPPERCASE", "tOGGLE cASE"],
             "answer": 0, "explain": "Capitalize Each Word starts every word with a capital letter. Sentence case would give Red paper kite."},
            {"type": "learn", "title": "Small numbers, up or down",
             "html": "<p>Some numbers and letters are small and do not sit on the normal line.</p>"
                     "<p>A <strong>superscript</strong> goes up. You see it in units, such as m\u00b2 for square metres.</p><!--term--><p>A <strong>subscript</strong> goes down. You see it in chemical formulas, such as H\u2082O for water.</p><!--term-->"
                     "<p>Try it: select only the <strong>2</strong> in m2 and click <strong>x\u00b2</strong>. Then select only the <strong>2</strong> in H2O and click <strong>x\u2082</strong>.</p>",
             "terms": [term("Superscript"), term("Subscript")], "image": img("superscript-and-subscript"),
             "doc": doc("The hall is 300 m2.", "Water is H2O.", tools=case),
             "after": "<p>To select one small character, click beside it, hold <kbd>Shift</kbd> and press an arrow key once.</p><p>On a phone, press and hold the word, then move the two handles until only the 2 is selected.</p>",
             "word": SCRIPT, "cheat": [{"code": "x\u00b2", "say": "Superscript: small and higher"}, {"code": "x\u2082", "say": "Subscript: small and lower"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select this sentence and choose Sentence case. What do you get?",
             "doc": doc("MY FRIEND ANA LIVES IN ROME."),
             "options": ["My friend ana lives in rome.", "My friend Ana lives in Rome.", "My Friend Ana Lives In Rome.", "my friend ana lives in rome."],
             "answer": 0, "explain": "Only the first letter gets a capital. Word does not know that Ana and Rome are names, so you must fix them yourself."},
            {"type": "fill", "ask": "Superscript or subscript?",
             "code": ["The 2 in m\u00b2 is a", "[[superscript]].", "The 2 in CO\u2082 is a", "[[subscript]]."],
             "extra": ["highlight", "capital"],
             "explain": "Superscript goes up, as in m\u00b2. Subscript goes down, as in CO\u2082."},
            {"type": "code", "title": "Find the mistake: Caps Lock was on",
             "html": "<p>Somebody typed this sign with <kbd>Caps Lock</kbd> on. Do not type it again. Change the case so that only the first letter of each sentence is a capital.</p>",
             "doc": doc("pLEASE CLOSE THE GATE. oUR SHEEP LIKE TO EXPLORE.", tools=case),
             "hint": "Select everything with Ctrl + A, click Aa and choose Sentence case.",
             "checks": [chk("text", "Each sentence starts with a capital and the rest is lowercase", "The sign should say: Please close the gate. Our sheep like to explore. It says {got}.", is_="Please close the gate. Our sheep like to explore.", exact=True)],
             "solution": ["Please close the gate. Our sheep like to explore."]},
            {"type": "code", "title": "Your turn: science notes",
             "html": "<p>Tidy these notes about water.</p><ul><li>Change the title to <strong>Water Facts</strong> with Change Case.</li><li>Make the <strong>2</strong> in H2O a subscript.</li><li>Make the <strong>3</strong> in m3 a superscript.</li></ul>",
             "doc": doc({"t": "water facts", "look": "b s:20"}, "The formula for water is H2O.", "A big fish tank can hold 1 m3 of water.", tools=case),
             "hint": "Click just before the 2, hold Shift and press the right arrow once. Now only the 2 is selected, so click x\u2082.",
             "checks": [chk("text", "The title is Water Facts, with two capital letters", "The title should be: Water Facts. It is {got}.", para=1, is_="Water Facts", exact=True),
                        fmt("The 2 in H2O is a subscript", "The 2 in H2O should be a subscript. It is {got}.", "H2O", part="2", is_={"script": "sub"}),
                        fmt("The H and the O are normal letters", "Only the 2 should be small. The H is {got}.", "H2O", part="H", is_={"script": ""}),
                        fmt("The 3 in m3 is a superscript", "The 3 in m3 should be a superscript. It is {got}.", "m3", part="3", is_={"script": "sup"}),
                        fmt("The m is a normal letter", "Only the 3 should be small. The m is {got}.", "m3", part="m", is_={"script": ""})],
             "solution": ["Water Facts", "The formula for water is H2O.", "A big fish tank can hold 1 m3 of water.", "[Format the 2 in H2O: Subscript]", "[Format the 3 in m3: Superscript]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "format-painter-and-clear-formatting", "title": "Format Painter and Clear All Formatting",
        "summary": "Copy the look of one heading to all the others, and take messy text back to normal in one click.",
        "steps": [
            {"type": "learn", "title": "Copy a look",
             "html": "<p>You made one heading bold, blue and 16 pt. Now the next heading should match. You could click all those buttons again, or you could use the <strong>Format Painter</strong>.</p><!--term-->"
                     "<p>Try it: double-click <strong>Monday</strong>. Click <strong>Format Painter</strong>. Then double-click <strong>Tuesday</strong>.</p>",
             "terms": [term("Format Painter")], "image": img("format-painter"),
             "doc": doc({"t": "Monday", "look": HEAD}, "Bring your sports shoes.", "Tuesday", "Bring a book to read.", "Wednesday", "Bring your lunch.", tools=paint),
             "after": "<p>The Format Painter copies only the look. The word <strong>Tuesday</strong> is still there. Now paint <strong>Wednesday</strong> as well.</p>",
             "word": PAINT, "cheat": [{"code": "Format Painter", "say": "Click once: paints one time"}, {"code": "Double-click it", "say": "Paints many times. Esc stops"}]},
            {"type": "quiz", "ask": "You want to give five headings the look of the first one. What is the quickest way to use the Format Painter?",
             "options": ["Double-click it, then select each heading", "Click it once, then select all the text", "Copy the first heading and paste it five times", "Click it five times before you start"],
             "answer": 0, "explain": "A double-click keeps the Format Painter on until you press Esc. One click paints only one time."},
            {"type": "learn", "title": "Back to normal",
             "html": "<p>Sometimes text has so many formats that it is easier to start again. <strong>Clear All Formatting</strong> takes them away in one click.</p><!--term-->"
                     "<p>Try it: click three times in the second line and click <strong>Clear All Formatting</strong>. Then do the same with the third line.</p>",
             "terms": [term("Clear All Formatting")], "image": img("clear-all-formatting"),
             "doc": doc("The zoo has a new baby giraffe.", {"t": "She is already taller than her keeper.", "look": "b i f:comic s:20 c:purple"}, {"t": "You can see her every morning.", "look": "b s:16 h:yellow"}, tools=["select", "paint", "colour"]),
             "after": "<p>The third line still has its yellow highlight. A highlight does not go away with this button. Use <strong>Highlight</strong> and <strong>No Color</strong> for that.</p>",
             "word": CLEAR, "cheat": [{"code": "Clear All Formatting", "say": "Takes text back to its normal look"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select the word Tickets, click Format Painter once and then select the word Snacks. What do you see?",
             "doc": doc({"t": "Tickets", "look": "b s:20 c:darkred"}, "Snacks"),
             "options": ["Snacks is big, bold and dark red", "Snacks has changed to Tickets", "Tickets has lost its colour", "Both words are plain"],
             "answer": 0, "explain": "The painter puts the look of Tickets on Snacks. The words do not change, and Tickets keeps its look."},
            {"type": "fill", "ask": "Complete the sentences about the Format Painter.",
             "code": ["It copies the [[look]],", "not the words.", "Press [[Esc]] to stop."],
             "extra": ["page", "Enter"],
             "explain": "The Format Painter copies formats such as bold, size and colour. After a double-click, Esc turns it off."},
            {"type": "code", "title": "Find the mistake: every line is different",
             "html": "<p>Each line of this message was made to look special. Now it is hard to read.</p><p>Take <strong>all</strong> the lines back to the normal look. Remove the highlight too.</p>",
             "doc": doc({"t": "The library has new chairs.", "look": "b f:impact s:18 c:purple"}, {"t": "Come and try them after school.", "look": "i u f:georgia c:darkred"}, {"t": "We close at five.", "look": "s:22 h:turquoise"}, tools=["select", "paint", "colour"]),
             "hint": "Press Ctrl + A and click Clear All Formatting. Then click Highlight and choose No Color.",
             "checks": [chk("plain_look", "All the text has the normal look", "This line does not have the normal look yet: {got}. Clear it, and look for a highlight.")],
             "solution": ["The library has new chairs.", "Come and try them after school.", "We close at five.", "[Clear everything]", "[Format everything: No highlight]"]},
            {"type": "code", "title": "Your turn: matching headings",
             "html": "<p>Make this recipe page match.</p><ul><li>Give <strong>Steps</strong> and <strong>Tips</strong> the same look as the heading <strong>Ingredients</strong>.</li><li>Take the last line back to the normal look.</li></ul>",
             "doc": doc({"t": "Ingredients", "look": "b f:georgia s:18 c:darkblue"}, "Two bananas and a cup of milk", "Steps", "Put everything in the blender.", "Tips", {"t": "Use very cold milk.", "look": "i f:comic s:20 c:purple"}, tools=paint),
             "hint": "Double-click the word Ingredients, then double-click Format Painter. Now double-click Steps and Tips, and press Esc.",
             "checks": [fmt("Ingredients still has its look", "Ingredients should be bold, Georgia, 18 pt and Dark Blue. It is {got}.", para=1, is_={"bold": True, "font": "Georgia", "size": 18, "colour": "Dark Blue"}),
                        fmt("Steps has the same look as Ingredients", "Steps should be bold, Georgia, 18 pt and Dark Blue. It is {got}.", para=3, is_={"bold": True, "font": "Georgia", "size": 18, "colour": "Dark Blue"}),
                        fmt("Tips has the same look as Ingredients", "Tips should be bold, Georgia, 18 pt and Dark Blue. It is {got}.", para=5, is_={"bold": True, "font": "Georgia", "size": 18, "colour": "Dark Blue"}),
                        *[fmt(f"The {n} line has the normal look", f"The {n} line should have the normal look. It is {{got}}.", para=k, is_={"bold": False, "italic": False, "font": "Aptos", "size": 12, "colour": "Automatic"}) for n, k in (("second", 2), ("fourth", 4), ("last", 6))]],
             "solution": ["Ingredients", "Two bananas and a cup of milk", "Steps", "Put everything in the blender.", "Tips", "Use very cold milk.", "[Format Steps: Bold, Georgia, 18 pt, Dark Blue]", "[Format Tips: Bold, Georgia, 18 pt, Dark Blue]", "[Clear line 6]"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "readable-text", "title": "Readable Text",
        "summary": "Choose colours, fonts and sizes that everybody can read, on screen and on paper.",
        "steps": [
            {"type": "learn", "title": "Strong contrast",
             "html": "<p>Text is easy to read when it is very different from the paper. This difference is called <strong>contrast</strong>.</p><!--term-->"
                     "<p>Try it: the second and third lines are hard to read. Select each one and choose <strong>Automatic</strong> or <strong>Dark Blue</strong>.</p>",
             "terms": [term("Contrast")], "image": img("weak-and-strong-contrast"),
             "doc": doc("The show starts at seven.", {"t": "Use the side door.", "look": "c:lightgrey"}, {"t": "Seats are free.", "look": "c:yellow"}, tools=colour),
             "after": "<p>Good contrast helps everybody: people with weak eyesight, people in bright sunlight and people who read a poster from far away.</p>",
             "word": COLOUR, "cheat": [{"code": "Dark on light", "say": "Strong contrast is easy to read"}]},
            {"type": "quiz", "ask": "Which colours are the easiest to read?",
             "options": ["Dark blue text on white paper", "Yellow text on white paper", "Light grey text on white paper", "Dark blue text on black paper"],
             "answer": 0, "explain": "Dark blue and white are very different, so the contrast is strong. In the other pairs the two colours are too close."},
            {"type": "learn", "title": "Simple fonts, a good size",
             "html": "<p>Some fonts have small lines at the ends of the letters. They are called serif fonts. A <strong>sans serif</strong> font has none.</p><!--term-->"
                     "<p>Both kinds are fine, but choose a plain one. Fancy fonts are hard to read in long text.</p>"
                     "<p>Try it: this page has four fonts and tiny text. Press <kbd>Ctrl</kbd> + <kbd>A</kbd>, then choose <strong>Arial</strong> and <strong>12</strong>.</p>",
             "terms": [term("Sans serif font")], "image": img("serif-and-sans-serif"),
             "doc": doc({"t": "Garden club news", "look": "f:impact s:14"}, {"t": "Our tomatoes are red at last.", "look": "f:times s:8"}, {"t": "The beans need more water.", "look": "f:comic s:9"}, {"t": "Can you help on Sunday?", "look": "f:georgia s:8"}, tools=font),
             "after": "<p>Now it looks like one page, not four. You could make the title bigger again.</p>",
             "word": FONT, "cheat": [{"code": "11 or 12 pt", "say": "A good size for main text"}, {"code": "1 or 2 fonts", "say": "Enough for one document"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "This notice is on a wall. Which line will be the hardest to read?",
             "doc": doc({"t": "Pottery class", "look": "b s:24"}, "Room 3, every Wednesday", {"t": "Bring an apron", "look": "s:8 c:lightgrey"}, {"t": "Beginners welcome", "look": "b c:darkblue"}),
             "options": ["Bring an apron", "Pottery class", "Room 3, every Wednesday", "Beginners welcome"],
             "answer": 0, "explain": "It is only 8 pt and light grey, so it is small and has weak contrast."},
            {"type": "fill", "ask": "Complete the advice.",
             "code": ["Use [[dark]] text on", "light paper.", "Use one or two", "[[fonts]]."],
             "extra": ["tiny", "colours"],
             "explain": "Dark text on light paper has strong contrast. One or two fonts keep the page calm."},
            {"type": "code", "title": "Find the mistake: a sign nobody can read",
             "html": "<p>Nobody reads this sign, because the text is pale and too small.</p><ul><li>Give all the text strong contrast.</li><li>Make all the text <strong>12 pt</strong> or bigger.</li></ul>",
             "doc": doc({"t": "Wet floor", "look": "c:lightgrey s:10"}, {"t": "Please walk slowly.", "look": "c:yellow s:8"}, {"t": "Use the other stairs until noon.", "look": "c:lightgreen s:8"}, tools=["select", "font", "colour"]),
             "hint": "Press Ctrl + A. Choose Automatic for the font colour, then 12 for the size.",
             "checks": [CONTRAST, fmt("All the text is 12 pt or bigger", "Some text is too small. It is {got}.", is_={"size_min": 12})],
             "solution": ["Wet floor", "Please walk slowly.", "Use the other stairs until noon.", "[Format everything: Automatic, 12 pt]"]},
            {"type": "code", "title": "Your turn: calm the poster down",
             "html": "<p>This poster has five fonts and weak colours. Make it easy to read.</p><ul><li>Use no more than <strong>two</strong> fonts.</li><li>Make the title <strong>20 pt or bigger</strong>.</li><li>Make every other line <strong>12 pt</strong>.</li><li>Use only colours with strong contrast.</li></ul>",
             "doc": doc({"t": "Kite festival", "look": "f:comic s:12 c:orange"}, {"t": "Saturday on Windy Hill", "look": "f:impact s:16 c:lightblue"}, {"t": "Make your own kite for free", "look": "f:times s:9"}, {"t": "Hot drinks and soup", "look": "f:georgia s:18 c:green"}, {"t": "Bring a warm coat", "look": "s:10"}, tools=["select", "biu", "font", "colour", "paint"]),
             "hint": "Clear all the formatting first: press Ctrl + A, then click Clear All Formatting. Now only the title needs a new size.",
             "checks": [chk("fonts", "There are no more than two fonts", "Your page still has {got}. Use one or two.", max=2), fmt("The title is 20 pt or bigger", "The title should be 20 pt or bigger. It is {got}.", para=1, is_={"size_min": 20}),
                        *[fmt(f"Line {k} is 12 pt", f"Line {k} should be 12 pt. It is {{got}}.", para=k, is_={"size": 12}) for k in (2, 3, 4, 5)], CONTRAST],
             "solution": ["Kite festival", "Saturday on Windy Hill", "Make your own kite for free", "Hot drinks and soup", "Bring a warm coat", "[Clear everything]", "[Format line 1: Bold, 24 pt, Dark Blue]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-3-quiz-and-project", "title": "Quiz and Project: Club Notice",
        "summary": "Check what you learned in Section 3, then make a clear notice for a film club, first here on the page and then in Word.",
        "steps": [
            {"type": "learn", "title": "Section 3 in a nutshell",
             "html": "<ul><li><strong>Select</strong> the text first, then change how it looks.</li><li><strong>Bold</strong> makes words stand out. <strong>Italic</strong> is often for titles of books and films.</li><li>A <strong>font</strong> is the design of the letters. Size is measured in <strong>points</strong>.</li>"
                     "<li><strong>Font colour</strong> changes the letters. A <strong>highlight</strong> goes behind them.</li><li><strong>Superscript</strong> goes up and <strong>subscript</strong> goes down.</li>"
                     "<li>The <strong>Format Painter</strong> copies a look. <strong>Clear All Formatting</strong> takes text back to normal.</li><li>Use strong contrast, one or two fonts, and 11 or 12 pt for main text.</li></ul><p>Answer the questions below, then do the project.</p>"},
            {"type": "quiz", "ask": "What do you do first when you want to make three words bold?",
             "options": ["Select the three words", "Press Enter after the words", "Save the document", "Choose a new font"],
             "answer": 0, "explain": "Word changes the text you have selected, so always select it first."},
            {"type": "quiz", "ask": "Which size is a good choice for the main text of a letter?",
             "options": ["12 pt", "6 pt", "24 pt", "48 pt"],
             "answer": 0, "explain": "11 or 12 pt suits main text. 6 pt is too small to read, and 24 or 48 pt is for titles."},
            {"type": "quiz", "ask": "Clear All Formatting also removes a yellow highlight.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The highlight stays. Select the text and choose No Color to remove it."},
            {"type": "quiz", "ask": "How should the 2 look when you write CO2, the formula for carbon dioxide?",
             "options": ["As a subscript", "As a superscript", "In italics", "In uppercase"],
             "answer": 0, "explain": "In chemical formulas the small number sits below the line, so it is a subscript: CO\u2082."},
            {"type": "quiz", "ask": "A list says: do the green jobs first. Why is this a problem?",
             "options": ["Some people cannot tell which jobs are green", "Green text cannot be printed on paper", "Word has no green font colour", "Green letters are always bigger"],
             "answer": 0, "explain": "Some people do not see the difference between green and other colours, and a black printer shows none. Use bold or a word as well."},
            {"type": "quiz", "ask": "You typed a title in lowercase. How do you make every word start with a capital, without typing it again?",
             "options": ["Change Case, then Capitalize Each Word", "Format Painter, then Bold", "Font Size, then a bigger number", "Find and Replace, then Match case"],
             "answer": 0, "explain": "Change Case has a choice called Capitalize Each Word. It changes the letters for you."},
            {"type": "fill", "ask": "Complete the sentences about tools.",
             "code": ["Format [[Painter]] copies", "a look.", "[[Contrast]] makes text easy", "to read."],
             "extra": ["Ribbon", "Clipboard"],
             "explain": "The Format Painter copies formats. Strong contrast means the text is very different from the paper."},
            {"type": "code", "project": True, "title": "Project: Club notice",
             "html": "<p>The film club needs a clear notice for the wall. Follow the steps.</p>"
                     "<ol><li>Change the title to <strong>Film Club</strong> with Change Case. Make it <strong>bold</strong>, <strong>28 pt</strong> and <strong>Dark Blue</strong>.</li>"
                     "<li>Make <strong>Thursday at 4 pm</strong> bold.</li><li>Put the film title <strong>The Last Penguin</strong> in italics.</li>"
                     "<li>Give <strong>Where we meet</strong> the same look as <strong>What to bring</strong>. Use the Format Painter.</li>"
                     "<li>Make the <strong>2</strong> in m2 a superscript.</li><li>Take the last line back to the normal look.</li></ol>",
             "doc": doc("film club", "We meet every Thursday at 4 pm.", "This week we are watching The Last Penguin.", {"t": "What to bring", "look": "b s:16"}, "Bring a cushion and a bottle of water.", "Where we meet",
                        "We meet in Room 12. It is 60 m2, so there is space for everybody.", {"t": "Ask Mr Lopes if you have a question.", "look": "i f:comic s:9 c:lightgrey"}, tools=["select", "biu", "font", "colour", "case", "paint"]),
             "hint": "For the headings, click three times in What to bring, click Format Painter, then select Where we meet. For the last line, use Clear All Formatting.",
             "checks": [chk("text", "The title is Film Club, with two capital letters", "The title should be: Film Club. It is {got}.", para=1, is_="Film Club", exact=True),
                        fmt("The title is bold, 28 pt and Dark Blue", "The title should be bold, 28 pt and Dark Blue. It is {got}.", para=1, is_={"bold": True, "size": 28, "colour": "Dark Blue"}),
                        fmt("Thursday at 4 pm is bold", "Thursday at 4 pm should be bold. It is {got}.", "Thursday at 4 pm", is_={"bold": True}),
                        fmt("The Last Penguin is in italics", "The Last Penguin should be in italics. It is {got}.", "The Last Penguin", is_={"italic": True}),
                        fmt("What to bring is still bold and 16 pt", "What to bring should be bold and 16 pt. It is {got}.", para=4, is_={"bold": True, "size": 16}),
                        fmt("Where we meet has the same look", "Where we meet should be bold and 16 pt. It is {got}.", para=6, is_={"bold": True, "size": 16}),
                        fmt("The 2 in m2 is a superscript", "The 2 in m2 should be a superscript. It is {got}.", "m2", part="2", is_={"script": "sup"}),
                        fmt("The m is a normal letter", "Only the 2 should be small. The m is {got}.", "m2", part="m", is_={"script": ""}),
                        fmt("The last line has the normal look", "The last line should have the normal look. It is {got}.", para=8, is_={"bold": False, "italic": False, "font": "Aptos", "size": 12, "colour": "Automatic"}),
                        chk("only", "No other words are bold", "{got} should not be bold.", key="bold", words=["Film Club", "Thursday at 4 pm", "What to bring", "Where we meet"]),
                        chk("only", "No other words are in italics", "{got} should not be in italics.", key="italic", words=["The Last Penguin"])],
             "solution": ["Film Club", "We meet every Thursday at 4 pm.", "This week we are watching The Last Penguin.", "What to bring", "Bring a cushion and a bottle of water.", "Where we meet",
                          "We meet in Room 12. It is 60 m2, so there is space for everybody.", "Ask Mr Lopes if you have a question.",
                          "[Format line 1: Bold, 28 pt, Dark Blue]", "[Format Thursday at 4 pm: Bold]", "[Format The Last Penguin: Italic]", "[Format line 6: Bold, 16 pt]", "[Format the 2 in m2: Superscript]", "[Clear line 8]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and make the same notice in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click three times in the title. On the <strong>Home</strong> tab, click <strong>Change Case</strong> (Aa) and choose <strong>Capitalize Each Word</strong>.</li>"
                     "<li>Make the title bold, 28 pt and Dark Blue. Dark Blue is in the row of <strong>Standard Colors</strong>.</li>"
                     "<li>Make <strong>Thursday at 4 pm</strong> bold and <strong>The Last Penguin</strong> italic.</li>"
                     "<li>Use the <strong>Format Painter</strong> to make <strong>Where we meet</strong> match <strong>What to bring</strong>.</li>"
                     "<li>Make the 2 in m2 a superscript, and clear the formatting of the last line.</li><li>Save it as <strong>film-club-notice</strong>.</li></ol>"
                     "<p>Then open the model answer to compare.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 1, 3, 2, 0, 3, 1, 0, 2, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-3.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-3.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
