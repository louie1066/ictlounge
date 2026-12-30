"""Builds content/css-course/section-7.json (CSS Basic, Section 7 Hover and Simple Effects). Run: python3 scripts/make_css_section7.py
Diagrams come from scripts/make_css_diagrams.py (section_7). Notes: scripts/make_css_notes7.py reuses T7, ALT7, REM7.
Same data model, helpers and quiz spread as Section 6. First section to use the hover check: hover() below."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, img, rule, shows   # noqa: E402
from make_css_section2 import page, pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402
import make_css_section4 as s4   # noqa: E402
from make_css_section4 import css, quiz, fill, task, learn, card   # noqa: E402

T7 = {c["word"]: c for c in [
    card(":hover", "Styles an element while the mouse is over it.", "button:hover { color: red; }", ":hover"),
    card("Pseudo-class", "A word after a colon that says when or where a style is used.", "a:hover", ":hover"),
    card(":focus", "Styles the element that is selected, for example with the Tab key.", "button:focus", ":focus"),
    card("outline", "A line around the outside of an element. It takes up no space.", "outline: 3px solid orange;", "outline"),
    card(":first-child", "Picks an element that comes first inside its parent.", "li:first-child", ":first-child"),
    card(":nth-child()", "Picks elements by their place in the parent.", "li:nth-child(3)", ":nth-child(3)"),
    card("even and odd", "Pick every second element. Even is 2, 4, 6 and odd is 1, 3, 5.", "li:nth-child(even)", "even"),
    card("cursor", "Sets how the mouse pointer looks over an element.", "cursor: help;", "cursor"),
    card("pointer", "The hand shape that shows you can click.", "cursor: pointer;", "pointer"),
    card("transition", "Makes a style change smoothly, not all at once.", "transition: color 0.3s;", "transition"),
    card("Duration", "How long the change takes, in seconds.", "0.3s", "0.3s"),
    card("transform", "Changes the size, angle or place of an element.", "transform: scale(1.1);", "transform"),
    card("scale()", "Makes an element bigger or smaller. 1 is the normal size.", "scale(1.2)", "scale"),
    card("rotate()", "Turns an element. The angle is in degrees.", "rotate(10deg)", "rotate"),
    card("translate()", "Moves an element across, then down.", "translate(0, -5px)", "translate"),
    card("Feedback", "A change that shows the page has noticed what you did.", "button:hover", ":hover"),
]}

REM7 = {
    1: ["Do not put a space before or after the colon: <code>button:hover</code>.",
        "Phones have no mouse, so never hide important information behind a hover."],
    2: ["Some people use the Tab key, not a mouse. They need to see where they are on the page.",
        "Never remove the outline unless you add another clear focus style."],
    3: ["<code>:nth-child()</code> counts every element in the parent, not only one kind of tag.",
        "<code>p:first-child</code> only works if the <code>p</code> is the very first element in its parent."],
    4: ["<code>cursor</code> only changes how the pointer looks. It does not make an element clickable.",
        "Use <code>pointer</code> only on things people can click."],
    5: ["Write <code>transition</code> in the normal rule, not the <code>:hover</code> rule, so the change is smooth both ways.",
        "The time needs a unit: <code>0.3s</code>, not <code>0.3</code>."],
    6: ["A transform does not push other elements away.",
        "Put all the changes in one <code>transform</code> line. A second <code>transform</code> line replaces the first."],
    7: ["Give every button a <code>:hover</code> style and a <code>:focus</code> style.",
        "Keep effects small and quick, so they do not distract the reader."],
}

ALT7 = {
    "hover": "The same button twice. On the left, the normal state: a navy Play button. On the right, the hover state: a mouse pointer is over the button and it is now orange. The code is button:hover with background-color: orange.",
    "focus": "Three buttons, Home, Games and Help. The Tab key moves from one button to the next. The Games button has a thick orange outline, so you can see it is selected. The code is button:focus with outline: 3px solid orange.",
    "nth": "Three lists of six rows. With first-child only row 1 is coloured. With nth-child(3) only row 3 is coloured. With nth-child(even) rows 2, 4 and 6 are coloured.",
    "cursor": "Four cursor shapes. default is an arrow. pointer is a hand, for things you can click. help is an arrow with a question mark. not-allowed is a circle with a line through it.",
    "transition": "A button that changes from navy to orange. With no transition it jumps from navy to orange at once. With transition 0.3s it goes through the colours in between, from 0 seconds to 0.3 seconds.",
    "transform": "Four boxes. The first is normal. scale(1.3) makes the box bigger. rotate(20deg) turns it. translate(20px, 20px) moves it right and down. A dashed line shows where each box started.",
    "buttons": "Five buttons, each shown in its normal state and with the mouse over it. Play changes colour, Grow gets bigger, Tilt turns, Jump moves up and Glow gets a shadow.",
}

lessons = []


def lesson(lid, title, summary, *steps):
    lessons.append({"id": lid, "title": title, "summary": summary, "steps": list(steps)})


def terms(n):
    return "<!--term-->" * n


def r(sel, *lines):
    """One rule: r("button", "color: red;"). Lines get the 2-space indent."""
    return [sel + " {"] + ["  " + x for x in lines] + ["}"]


def predict(ask, body, rules, right, wrong, explain):
    """A Predict step with its own question, because a hover or focus style needs an action."""
    return quiz(ask, right, wrong, explain, predict=True, code=page(body, "Guess"), files=css(*rules))


def hover(sel, prop, over, fail, contains=None, label=None):
    """hover_rule check: the selector has a :hover rule with the property. over names the part in the hint under the preview."""
    c = {"type": "hover_rule", "file": CSS, "selector": sel, "prop": prop, "over": over,
         "label": label or f"{sel}:hover sets {prop}", "fail": fail}
    if contains:
        c["contains"] = contains
    return c


def times(check, n):
    return {**check, "count": n}


BTN = ["<button>Play</button>"]
LOOK = ["font-size: 24px;", "padding: 12px 24px;", "color: white;", "background-color: navy;"]
BASE = r("button", *LOOK)
TINT = ["transition:", "  background-color 0.3s;"]
SEE = "Move your mouse over the button (on a phone, tap it)."

# ---------- Lesson 1: hover ----------
lesson("hover-styles", "Hover Styles",
  "Change how something looks while the mouse is over it.",
  learn("Change on hover",
        "<p>Many buttons change when your mouse moves over them. This is called <strong>hover</strong>. It shows that the button works.</p>"
        "<p>Write the selector, then <code>:hover</code>. This second rule is only used while the mouse is over the element.</p>" + terms(2),
        BTN, BASE + r("button:hover", "background-color: orange;", "color: black;"),
        ["Try it. " + SEE + " It turns orange.", "Move the mouse away. The button is navy again.", "Change <code>orange</code> to <code>gold</code> and press Run."],
        [("button:hover { color: red; }", "Red text while the mouse is over the button.")],
        terms=[T7[":hover"], T7["Pseudo-class"]], image=img("css-hover-state", ALT7["hover"])),
  learn("Hover on anything",
        "<p>You can use <code>:hover</code> with any selector, such as a class. Only the element under the mouse changes.</p>"
        "<p>You only write what is <strong>different</strong>. All the other styles stay the same.</p>",
        ['<p class="card">Cats</p>', '<p class="card">Dogs</p>'],
        r(".card", "padding: 20px;", "border: 3px solid teal;") + r(".card:hover", "background-color: gold;"),
        ["Try it. Move the mouse over each card. Only one card is gold at a time.", "The border and padding do not change.",
         "Add <code>border-color: red;</code> to the hover rule and press Run."],
        [(".card:hover { ... }", "Styles for a card while the mouse is over it.")], remember=REM7[1]),
  quiz("Which selector styles a link while the mouse is over it?", "a:hover", ["a.hover", "a :hover", "hover:a", "a#hover", "a-hover"],
       "Write the tag, a colon and hover, with no spaces."),
  quiz("When is the <code>button:hover</code> rule used?", ["While the mouse is over the button", "Only when the mouse is over the button"],
       ["When the page opens", "After the button is clicked", "All the time", "When the mouse leaves the button", "Only on phones"],
       "The hover rule stops as soon as the mouse moves away."),
  predict("Predict what happens when the mouse is over the button. Choose your answer, then run it and try.", BTN,
          BASE + r("button:hover", "color: gold;"), "The text turns gold and the button stays navy",
          ["The whole button turns gold", "The text turns gold and the button turns white", "The button disappears", "Nothing changes", "The text gets bigger"],
          "The hover rule only changes the text colour. The background stays the same."),
  fill("Complete the rule: a card turns pink while the mouse is over it.",
       [".card[[:hover]] {", "  [[background-color]]: pink;", "}"], [".hover", "color", "#hover"], "Use :hover after the class, and background-color for the box."),
  task("Spot the bug: no change",
       "<p>The button should turn green when the mouse is over it, but nothing happens. Look closely at the second selector.</p>",
       BTN, BASE + r("button :hover", "background-color: green;"), BASE + r("button:hover", "background-color: green;"),
       "There is one space too many.",
       [hover("button", "background-color", "the button", "There must be no space before the colon. Write <code>button:hover</code>.")]),
  task("Your turn: a hover button",
       "<p>Add a <code>button:hover</code> rule:</p><ul><li>a new <strong>background-color</strong></li><li>a new text <strong>color</strong></li></ul><p>Run it, then move your mouse over your button and over the Goal.</p>",
       BTN, BASE, BASE + r("button:hover", "background-color: gold;", "color: black;"),
       "Start a new rule under the first one: button:hover { }.",
       [hover("button", "background-color", "the button", "Add <code>background-color</code> to a <code>button:hover</code> rule."),
        hover("button", "color", "the button", "Add <code>color</code> to the <code>button:hover</code> rule.")]))

# ---------- Lesson 2: focus ----------
MENU = ["<h2>Menu</h2>", "<button>Home</button>", "<button>Games</button>"]
FORM = ["<h2>Join us</h2>", '<input aria-label="Name">', "<button>Send</button>"]
SMALL = r("button", "font-size: 20px;", "padding: 10px;")
RING = "outline: 3px solid orange;"
lesson("keyboard-focus", "Keyboard Focus",
  "Show keyboard users which button or box is selected.",
  learn("Where am I?",
        "<p>Not everyone uses a mouse. Some people press the <strong>Tab</strong> key to move from one button or link to the next. The selected one has the <strong>focus</strong>.</p>"
        "<p>Use <code>:focus</code> to make it easy to see. An <code>outline</code> works well.</p>" + terms(2),
        MENU, SMALL + r("button:focus", RING),
        ["Try it. Click the word Menu in the preview, then press <strong>Tab</strong>. The first button gets an orange outline.", "Press Tab again. The outline moves to the next button.",
         "Change <code>3px</code> to <code>6px</code> and press Run."],
        [("button:focus { ... }", "Styles for the selected button."), ("outline: 3px solid orange;", "A line around the outside.")],
        terms=[T7[":focus"], T7["outline"]], image=img("css-focus-outline", ALT7["focus"])),
  learn("One rule for both",
        "<p>Use a comma to give hover and focus the same style. Then mouse users and keyboard users both see the change.</p>"
        "<p>Text boxes can have a focus style too.</p>",
        FORM, SMALL + r("button:hover, button:focus", "background-color: gold;") + r("input:focus", RING),
        ["Try it. Click or tap the text box. It gets an outline.", "Press Tab to go to the button. It turns gold.", "Move the mouse over the button. It turns gold too."],
        [("button:hover, button:focus { }", "One rule for mouse and keyboard.")], remember=REM7[2]),
  quiz("Which key moves the focus to the next button?", "Tab", ["Shift", "Escape", "Caps Lock", "Delete", "Alt"],
       "Tab goes forward. Shift and Tab together go back."),
  quiz("Why is <code>button:focus { outline: none; }</code> a bad idea on its own?", ["Keyboard users cannot see where they are", "Keyboard users get lost on the page"],
       ["The button can no longer be clicked", "Mouse users cannot see the button text", "Keyboard users cannot press Enter on it", "The mouse stops working", "The text disappears"],
       "Without the outline, nothing shows which button is selected."),
  predict("You click the word Menu, then press Tab once. Predict what you see. Choose your answer, then run it and try.", MENU,
          SMALL + r("button:focus", "background-color: gold;"), "Only the Home button is gold",
          ["Both buttons are gold", "Only the Games button is gold", "The word Menu is gold", "Nothing changes", "The whole page is gold"],
          "The first Tab selects the first button. Only one element can have the focus."),
  fill("Complete the rule: a blue line around the selected link.",
       ["a[[:focus]] {", "  [[outline]]: [[3px]] solid blue;", "}"], [":hover", "underline", "3"], "Use :focus for the keyboard, and give the outline a size with a unit."),
  task("Spot the bug: the lost outline",
       "<p>Keyboard users cannot see which button is selected. Fix the <code>outline</code>: make it a <code>3px</code> solid line in any colour.</p>",
       MENU, SMALL + r("button:focus", "outline: none;"), SMALL + r("button:focus", RING),
       "Write a size, solid and a colour, as you do for a border.",
       [rule("button:focus", "outline", contains="3px solid", label="The button:focus rule has a 3px solid outline")]),
  task("Your turn: mouse and keyboard",
       "<p>Help everyone who uses this menu:</p><ul><li><code>button:hover</code>: a new <strong>background-color</strong></li><li><code>button:focus</code>: an <strong>outline</strong> of <code>3px</code> or more</li></ul>"
       "<p>Test it with the mouse, then with the Tab key.</p>",
       MENU, SMALL, SMALL + r("button:hover", "background-color: gold;") + r("button:focus", RING),
       "You need two rules: button:hover { } and button:focus { }.",
       [hover("button", "background-color", "a button", "Add <code>background-color</code> to a <code>button:hover</code> rule."),
        pattern("button:focus\\b[^{}]*\\{[^}]*outline\\s*:[^;}]*\\b([3-9]|\\d\\d)px", "button:focus has an outline of 3px or more", "Add <code>outline: 3px solid orange;</code> to a <code>button:focus</code> rule."),
        pattern("button:focus\\b[^{}]*\\{[^}]*outline\\s*:[^;}]*\\b(solid|dashed|dotted|double)\\b", "The outline has a line style, such as solid", "An outline needs a style. Write <code>solid</code> after the size.")]))

# ---------- Lesson 3: first-child and nth-child ----------
LIST = ["<ul>", "  <li>Ann</li>", "  <li>Ben</li>", "  <li>Cal</li>", "  <li>Dee</li>", "</ul>"]
ROW = r("li", "padding: 8px;")
lesson("first-and-nth-child", "First and Nth Child",
  "Style elements by their place, and make a striped list.",
  learn("The first one",
        "<p>A list is a <strong>parent</strong>. The items inside it are its <strong>children</strong>.</p>"
        "<p><code>li:first-child</code> picks an <code>li</code> that comes first in its list. You do not need to add a class to the HTML.</p>" + terms(1),
        LIST, ROW + r("li:first-child", "font-weight: bold;", "background-color: gold;"),
        ["Try it. Only Ann is bold and gold.", "Change <code>first-child</code> to <code>last-child</code> and press Run. Now it is Dee."],
        [("li:first-child", "The first item in its list."), ("li:last-child", "The last item in its list.")],
        terms=[T7[":first-child"]], image=img("css-nth-child", ALT7["nth"])),
  learn("Stripes",
        "<p>Put a number inside <code>:nth-child()</code> to pick one place. Put <code>even</code> or <code>odd</code> inside to pick every second one.</p>" + terms(2) +
        "<p>Striped rows are easier to follow in long lists and tables.</p>",
        LIST, ROW + r("li:nth-child(even)", "background-color: skyblue;"),
        ["Try it. Ben (2) and Dee (4) are blue.", "Change <code>even</code> to <code>odd</code> and press Run.", "Change it to <code>3</code> and press Run. Only Cal is blue."],
        [("li:nth-child(3)", "The third item."), ("li:nth-child(even)", "Items 2, 4, 6 and so on.")],
        terms=[T7[":nth-child()"], T7["even and odd"]], remember=REM7[3]),
  quiz("A list has six items. Which ones does <code>li:nth-child(odd)</code> pick?", "1, 3 and 5", ["2, 4 and 6", "Only 1", "1, 2 and 3", "4, 5 and 6", "All six"],
       "Odd numbers are 1, 3 and 5. Counting starts at 1."),
  quiz("Which selector picks only the second item in a list?", "li:nth-child(2)", ["li:nth-child(even)", "li:second-child", "li(2)", "li:first-child(2)", "li.2"],
       "A number inside nth-child picks one place."),
  predict("Predict which words are red. Choose your answer, then run it to check.", ["<div>", "  <h2>Pets</h2>", "  <p>Cat</p>", "  <p>Dog</p>", "</div>"],
          r("p:first-child", "color: red;"), "No words are red",
          ["Only Cat is red", "Only Pets is red", "Cat and Dog are red", "Only Dog is red", "All the words are red"],
          "The first child of the div is the h2. No p comes first, so the rule picks nothing."),
  fill("Complete the rules: a bold first item and grey stripes.",
       ["li:[[first-child]] {", "  font-weight: bold;", "}", "li:[[nth-child]]([[even]]) {", "  background-color: silver;", "}"], ["first", "second", "child"],
       "first-child picks item 1. nth-child(even) picks items 2, 4, 6 and so on."),
  task("Spot the bug: no stripes",
       "<p>Every <strong>even</strong> row should be pink, but there are no stripes. Fix the selector.</p>",
       LIST, ROW + r("li nth-child(even)", "background-color: pink;"), ROW + r("li:nth-child(even)", "background-color: pink;"),
       "Something is missing between li and nth-child.",
       [rule("li:nth-child(even)", "background-color", label="The even rows have a background colour")]),
  task("Your turn: a team list",
       "<p>Style the list with two rules:</p><ul><li>the <strong>first</strong> item: bold</li><li>the <strong>even</strong> items: a <strong>background-color</strong></li></ul><p>Do not change the HTML.</p>",
       LIST, ROW, ROW + r("li:first-child", "font-weight: bold;") + r("li:nth-child(even)", "background-color: skyblue;"),
       "Use li:first-child and li:nth-child(even).",
       [shows("li:first-child", "font-weight", "bold", "The first item is bold", "Add <code>font-weight: bold;</code> to an <code>li:first-child</code> rule."),
        {"type": "computed", "selector": "li:last-child", "prop": "font-weight", "is": "normal", "label": "The other items are not bold", "fail": "Only the first item should be bold. Use <code>li:first-child</code>."},
        rule("li:nth-child(even)", "background-color", label="The even items have a background colour")]))

# ---------- Lesson 4: cursor ----------
HAND = ["<button>Buy</button>", '<p class="info">What is this?</p>']
lesson("the-cursor", "The Cursor",
  "Change the shape of the mouse pointer to show what people can do.",
  learn("Change the pointer",
        "<p>The mouse pointer is also called the <strong>cursor</strong>. Its shape gives people a clue. A hand means you can click.</p>"
        "<p>Links have a hand already. Buttons do not, so many websites add it.</p>" + terms(2),
        HAND, r("button", "cursor: pointer;"),
        ["Try it. Move the mouse over the button to see the hand. You need a mouse for this. A phone has no pointer.", "Delete the <code>cursor</code> line and press Run. The hand is gone."],
        [("cursor: pointer;", "Shows a hand, for things you can click.")],
        terms=[T7["cursor"], T7["pointer"]], image=img("css-cursor-shapes", ALT7["cursor"])),
  learn("Other shapes",
        "<p>Here are some more values:</p><ul><li><code>help</code>: there is extra information</li><li><code>not-allowed</code>: you cannot use this now</li><li><code>wait</code>: the page is busy</li><li><code>zoom-in</code>: click to make it bigger</li></ul>",
        HAND, r("button", "cursor: not-allowed;") + r(".info", "cursor: help;"),
        ["Try it. Move the mouse over the button, then over the question.", "Change <code>help</code> to <code>zoom-in</code> and press Run."],
        [("cursor: help;", "Shows a question mark."), ("cursor: not-allowed;", "Shows that you cannot click.")], remember=REM7[4]),
  quiz("Which value shows a hand?", "pointer", ["hand", "click", "finger", "link", "arrow"], "The value is pointer, even though the picture is a hand."),
  quiz("A button is switched off for now. Which cursor fits best?", "not-allowed", ["pointer", "zoom-in", "help", "wait", "text"],
       "not-allowed tells people that they cannot use the button."),
  predict("Predict what happens when you move the mouse over the words and click. Choose your answer, then run it and try.", ['<p class="a">Hello</p>'],
          r(".a", "font-size: 30px;", "cursor: pointer;"), "A hand shows, but the click does nothing",
          ["A new page opens", "The arrow stays and nothing happens", "The words turn into a button", "The words disappear", "The words turn blue"],
          "cursor only changes the shape of the pointer. It does not make the words a link."),
  fill("Complete the rules: a hand on buttons and a question mark on tips.",
       ["button {", "  [[cursor]]: [[pointer]];", "}", ".tip {", "  cursor: [[help]];", "}"], ["mouse", "hand", "question"], "The property is cursor. pointer is the hand and help is the question mark."),
  task("Spot the bug: no hand",
       "<p>The button should show a hand, but it shows the arrow. Fix the value.</p>",
       HAND, r("button", "cursor: hand;"), r("button", "cursor: pointer;"), "The value is not called hand.",
       [shows("button", "cursor", "pointer", "The button shows a hand", "No hand yet. The value is <code>pointer</code>.")]),
  task("Your turn: useful cursors",
       "<p>Choose the right cursor for each part:</p><ul><li><code>button</code>: the hand</li><li><code>.info</code>: the question mark</li></ul>",
       HAND, [""], r("button", "cursor: pointer;") + r(".info", "cursor: help;"), "You need two rules, with the values pointer and help.",
       [shows("button", "cursor", "pointer", "The button shows a hand", "Add <code>cursor: pointer;</code> to a <code>button</code> rule."),
        shows(".info", "cursor", "help", "The question shows a question mark", "Add <code>cursor: help;</code> to an <code>.info</code> rule.")]))

# ---------- Lesson 5: transition ----------
GOLD = r("button:hover", "background-color: orange;")
lesson("smooth-changes", "Smooth Changes",
  "Make hover effects change smoothly with transition.",
  learn("Slow it down",
        "<p>A hover style normally changes at once. <code>transition</code> makes it change <strong>smoothly</strong>.</p>"
        "<p>Write the property to change, then the time in seconds. The <code>s</code> means seconds.</p>" + terms(2),
        BTN, r("button", *LOOK, "transition:", "  background-color 1s;") + GOLD,
        ["Try it. " + SEE + " The colour changes slowly.", "Change <code>1s</code> to <code>0.3s</code> and press Run. It is quicker, but still smooth."],
        [("transition: color 0.3s;", "The text colour takes 0.3 seconds to change.")],
        terms=[T7["transition"], T7["Duration"]], image=img("css-transition-time", ALT7["transition"])),
  learn("Change everything",
        "<p>If you write only a time, <strong>every</strong> style that can change smoothly will do so.</p>"
        "<p>Put <code>transition</code> in the normal rule. Then it works when the mouse arrives <strong>and</strong> when it leaves.</p>",
        BTN, r("button", *LOOK, "transition: 0.5s;") + r("button:hover", "background-color: orange;", "color: black;", "padding: 12px 48px;"),
        ["Try it. " + SEE + " The colours and the size change together.", "Move the <code>transition</code> line into the hover rule and press Run. Now the button jumps back when the mouse leaves."],
        [("transition: 0.5s;", "Every change takes half a second.")], remember=REM7[5]),
  quiz("What does the <code>0.3s</code> in <code>transition: color 0.3s;</code> mean?", ["The change takes 0.3 seconds", "The colour takes 0.3 seconds to change"],
       ["The change starts after 0.3 seconds", "The text is 0.3 times as big", "The change happens three times", "The colour is 30% see-through", "The colour stays for 0.3 seconds"],
       "This time is the duration: how long the change takes."),
  quiz("Where should you write <code>transition</code>?", ["In the normal rule", "In the button rule"], ["In the hover rule only", "In index.html", "In the body rule", "In a comment", "In the focus rule only"],
       "In the normal rule, it works when the mouse arrives and when it leaves."),
  predict("Predict what happens when the mouse is over the button. Choose your answer, then run it and try.", BTN,
          r("button", *LOOK, "transition: color 2s;") + r("button:hover", "background-color: green;", "color: yellow;"),
          "Green at once, then the text slowly turns yellow",
          ["Everything changes slowly", "Everything changes at once", "The text is yellow at once, then slowly green behind", "Nothing changes for 2 seconds", "The button disappears after 2 seconds"],
          "The transition only names color, so only the text changes slowly. The background jumps."),
  fill("Complete the rule: the text colour changes in half a second.",
       ["a {", "  color: navy;", "  [[transition]]: [[color]] [[0.5s]];", "}", "a:hover {", "  color: red;", "}"], ["transform", "0.5", "hover"],
       "Write the property that changes, then the time with its unit."),
  task("Spot the bug: still jumping",
       "<p>The colour should change smoothly in half a second, but it jumps. Fix the <code>transition</code> value.</p>",
       BTN, r("button", *LOOK, "transition: 0.5;") + GOLD, r("button", *LOOK, "transition: 0.5s;") + GOLD, "A time needs a unit.",
       [between("button", "transition-duration", 0.5, 0.5, "The change takes 0.5 seconds", "Add the unit for seconds: <code>0.5s</code>.")]),
  task("Your turn: a smooth button",
       "<p>Make this button feel smooth:</p><ul><li><code>button:hover</code>: a new <strong>background-color</strong></li><li><code>button</code>: a <strong>transition</strong> that takes between <code>0.2s</code> and <code>1s</code></li></ul>",
       BTN, BASE, r("button", *LOOK, *TINT) + GOLD, "Put transition: 0.3s; in the button rule, and add a button:hover rule.",
       [hover("button", "background-color", "the button", "Add <code>background-color</code> to a <code>button:hover</code> rule."),
        between("button", "transition-duration", 0.2, 1, "The button rule has a transition of 0.2s to 1s", "Add <code>transition: 0.3s;</code> to the <code>button</code> rule, not the hover rule.")]))

# ---------- Lesson 6: transform ----------
TILE = ['<div class="a">Hi</div>', "<p>I stay here.</p>"]
SQ = ["width: 100px;", "margin: 40px;", "padding: 20px;", "background-color: gold;"]
NUDGE = ["transform:", "  translate(0, -5px);"]
lesson("transforms", "Transforms",
  "Make things bigger, turn them and move them with transform.",
  learn("Bigger and smaller",
        "<p><code>transform</code> changes the size, angle or place of an element. Start with <code>scale()</code>, which changes the size.</p>" + terms(2) +
        "<p><code>scale(2)</code> is twice as big and <code>scale(0.5)</code> is half as big.</p>",
        TILE, r(".a", *SQ, "transition: 0.3s;") + r(".a:hover", "transform: scale(1.3);"),
        ["Try it. Move your mouse over the box (on a phone, tap it). It grows.", "The words under the box do not move.", "Change <code>1.3</code> to <code>0.5</code> and press Run."],
        [("transform: scale(1.1);", "A little bigger than normal.")],
        terms=[T7["transform"], T7["scale()"]], image=img("css-transform-types", ALT7["transform"])),
  learn("Turn and move",
        "<p><code>rotate()</code> turns an element. <code>deg</code> means degrees, and a full turn is <code>360deg</code>.</p>"
        "<p><code>translate()</code> moves an element. The first number moves it right and the second moves it down. Use a minus sign to go left or up.</p>" + terms(2),
        TILE, r(".a", *SQ, "transition: 0.3s;") + r(".a:hover", "transform:", "  translate(0, -10px)", "  rotate(10deg);"),
        ["Try it. The box moves up and turns.", "Two changes go in <strong>one</strong> <code>transform</code>, with a space between them.", "Change <code>10deg</code> to <code>-10deg</code> and press Run. It turns the other way."],
        [("transform: rotate(10deg);", "Turns to the right (clockwise)."), ("transform: translate(0, -5px);", "Moves up 5px.")],
        terms=[T7["rotate()"], T7["translate()"]], remember=REM7[6]),
  quiz("Which value makes an element twice as big?", "scale(2)", ["scale(200)", "size(2)", "rotate(2)", "translate(2)", "scale(0.5)"],
       "1 is the normal size, so 2 is twice as big."),
  quiz("What does <code>translate(0, -10px)</code> do?", "It moves the element up", ["It moves the element down", "It moves the element left", "It makes the element smaller", "It turns the element", "It moves the element right"],
       "The second number moves down, so a minus number moves up."),
  predict("Predict how the gold box looks. Choose your answer, then run it to check.", TILE, r(".a", *SQ, "transform: scale(2);", "transform: rotate(10deg);"),
          "Turned a little, at its normal size", ["Twice as big and turned", "Twice as big and not turned", "Not changed at all", "Hidden", "Half as big and turned"],
          "The second transform line replaces the first one, so the box is only turned."),
  fill("Complete the rule: the picture turns a little and grows a little.",
       ["img:hover {", "  [[transform]]:", "    [[rotate]](5deg)", "    [[scale]](1.1);", "}"], ["transition", "turn", "size"], "Both changes go in one transform property."),
  task("Spot the bug: only half works",
       "<p>The box should be bigger <strong>and</strong> turned when the mouse is over it, but it only turns. Fix the hover rule.</p>",
       TILE, r(".a", *SQ) + r(".a:hover", "transform: scale(1.3);", "transform: rotate(10deg);"), r(".a", *SQ) + r(".a:hover", "transform:", "  scale(1.3)", "  rotate(10deg);"),
       "Put both changes in one transform, with a space between them.",
       [hover(".a", "transform", "the box", "Put <code>scale(1.3)</code> in the last <code>transform</code> line.", "scale(1.3)", "The box grows"),
        hover(".a", "transform", "the box", "Put <code>rotate(10deg)</code> in the last <code>transform</code> line.", "rotate(10deg)", "The box turns")]),
  task("Your turn: a lift button",
       "<p>Make the button lift up when the mouse is over it:</p><ul><li><code>button:hover</code>: use <code>translate</code> to move it <strong>up</strong> by any number of <code>px</code></li><li><code>button</code>: a <strong>transition</strong> of <code>0.1s</code> to <code>1s</code></li></ul>",
       BTN, r("button", *LOOK, "margin: 20px;"), r("button", *LOOK, "margin: 20px;", "transition: 0.3s;") + r("button:hover", *NUDGE),
       "Up needs a minus sign on the second number: translate(0, -5px).",
       [hover("button", "transform", "the button", "Add <code>transform</code> to a <code>button:hover</code> rule."),
        pattern("button:hover\\b[^{}]*\\{[^}]*transform\\s*:[^;}]*(translate\\(\\s*-?[\\d.]+(px)?\\s*,\\s*-[\\d.]+px\\s*\\)|translateY\\(\\s*-[\\d.]+px\\s*\\))", "The button moves up", "Write <code>translate(0, -5px)</code>. Check the minus sign, the comma and the <code>px</code>."),
        between("button", "transition-duration", 0.1, 1, "The button rule has a transition of 0.1s to 1s", "Add <code>transition: 0.3s;</code> to the <code>button</code> rule.")]))

# ---------- Lesson 7: quiz and project ----------
FIVE = [f'<button class="{c}">{w}</button>' for c, w in zip("abcde", ["Play", "Grow", "Tilt", "Jump", "Glow"])]
SHOP = ["font-size: 20px;", "padding: 12px 20px;", "margin: 10px;", "color: white;", "background-color: navy;"]


def move(cls, value, label, fail):
    return pattern("\\." + cls + ":hover\\b[^{}]*\\{[^}]*transform\\s*:[^;}]*" + value, label, fail)


lesson("section-7-quiz-and-project", "Section 7 Quiz and Project",
  "Check what you know about hover and effects, then build a button collection.",
  {"type": "learn", "title": "Section 7 review",
   "html": "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a button collection.</li></ol>"
           "<p>Good buttons give <strong>feedback</strong>. When the mouse or the Tab key reaches them, something changes.</p><!--term-->",
   "terms": [T7["Feedback"]], "image": img("css-button-collection", ALT7["buttons"]), "remember": REM7[7]},
  quiz("Which selector helps people who use the Tab key?", "button:focus", ["button:hover", "button:tab", "button:first-child", "button:key", "button:select"],
       "The Tab key moves the focus, so use :focus."),
  quiz("True or false? <code>cursor: pointer</code> turns a paragraph into a link.", "False", ["True"], "It only changes the shape of the pointer."),
  quiz("Which selector gives a list stripes?", "li:nth-child(even)", ["li:first-child", "li:nth-child(1)", "li:hover", "li:even-child", "li:stripes"],
       "even picks items 2, 4, 6 and so on."),
  quiz("Which line makes a change take a quarter of a second?", "transition: 0.25s;", ["transform: 0.25s;", "transition: 25s;", "transition: 0.25;", "duration: 0.25s;", "transition: 4s;"],
       "The property is transition, and the time needs the unit s."),
  quiz("Which value turns an element?", "rotate(15deg)", ["scale(15)", "translate(15px, 0)", "turn(15)", "rotate(15px)", "spin(15deg)"], "rotate uses degrees: deg."),
  predict("Predict what happens when the mouse is over Play. Choose your answer, then run it and try.", ["<button>Play</button>", "<button>Stop</button>"],
          r("button", "font-size: 24px;", "margin: 20px;", "transition: 1s;") + r("button:hover", "transform: scale(1.5);"),
          "Play grows slowly and Stop does not move", ["Both buttons grow slowly", "Play grows at once and Stop does not move", "Play grows and pushes Stop away", "Play turns slowly", "Nothing changes"],
          "Only the button under the mouse changes, and a transform does not push other elements away."),
  fill("Complete the rules for a smooth link.", ["a {", "  color: navy;", "  [[transition]]: color [[0.3s]];", "}", "a[[:hover]] {", "  color: crimson;", "}"], ["transform", "0.3", ".hover"],
       "The transition goes in the normal rule, and the new colour goes in the hover rule."),
  fill("Complete the rules for a table with stripes and a clear focus.", ["tr:[[nth-child]](odd) {", "  background-color: silver;", "}", "a:[[focus]] {", "  [[outline]]: 3px solid blue;", "}"], ["first-child", "tab", "underline"],
       "nth-child(odd) makes stripes. An outline shows the selected link."),
  task("Project: button collection",
       "<p>Give each button its own hover effect. Move your mouse over the Goal to see one idea. Yours can be different.</p><ul>"
       "<li><code>.a:hover</code>: a new <strong>background-color</strong></li><li><code>.b:hover</code>: gets bigger or smaller (<code>scale</code>)</li><li><code>.c:hover</code>: turns (<code>rotate</code>)</li>"
       "<li><code>.d:hover</code>: moves (<code>translate</code>)</li><li><code>.e:hover</code>: a <strong>box-shadow</strong></li>"
       "<li><code>button</code>: a hand <strong>cursor</strong> and a <strong>transition</strong> of <code>0.1s</code> to <code>1s</code></li><li><code>button:focus</code>: an <strong>outline</strong></li></ul>"
       "<p><strong>Extra challenge:</strong> give one button two effects at the same time.</p>",
       FIVE, r("button", *SHOP),
       r("button", *SHOP, "cursor: pointer;", "transition: 0.3s;") + r("button:focus", RING) + r(".a:hover", "background-color: crimson;") + r(".b:hover", "transform: scale(1.2);")
       + r(".c:hover", "transform: rotate(-8deg);") + r(".d:hover", *NUDGE) + r(".e:hover", "box-shadow:", "  0 0 16px orange;"),
       "Do one button at a time. Press Run and test it before you start the next one.",
       [hover(".a", "background-color", "each button", "Add <code>background-color</code> to an <code>.a:hover</code> rule.", label="Play changes colour (.a:hover)"),
        move("b", "scale\\(\\s*[\\d.]+\\s*\\)", "Grow changes size (.b:hover)", "Add <code>transform: scale(1.2);</code> to a <code>.b:hover</code> rule."),
        move("c", "rotate\\(\\s*-?[\\d.]+(deg|turn)\\s*\\)", "Tilt turns (.c:hover)", "Add <code>transform: rotate(8deg);</code> to a <code>.c:hover</code> rule. Remember <code>deg</code>."),
        move("d", "translate[XY]?\\([^)]*\\d(px|em|rem|%)", "Jump moves (.d:hover)", "Add <code>transform: translate(0, -5px);</code> to a <code>.d:hover</code> rule."),
        hover(".e", "box-shadow", "each button", "Add <code>box-shadow: 0 0 16px orange;</code> to an <code>.e:hover</code> rule.", "px", "Glow gets a shadow (.e:hover)"),
        times(shows("button", "cursor", "pointer", "All five buttons show a hand", "Add <code>cursor: pointer;</code> to the <code>button</code> rule."), 5),
        times(between("button", "transition-duration", 0.1, 1, "All five buttons change smoothly (0.1s to 1s)", "Add <code>transition: 0.3s;</code> to the <code>button</code> rule."), 5),
        rule("button:focus", "outline", contains="px", label="The selected button has an outline (button:focus)"),
        times(easy("button", "The text on the buttons is easy to read (4.5:1)"), 5)], project=True))


if __name__ == "__main__":
    s4.lessons[:] = lessons   # reuse Section 4's quiz spread
    s4.spread()
    for l in lessons:   # keep code lines to about 30 characters (phone width)
        for s in l["steps"]:
            blocks = [s.get(k) for k in ("code", "starter", "solution")] + [(s.get(k) or {}).get(CSS) for k in ("files", "solution_files")]
            for line in (x for b in blocks if b for x in b):
                if len(line.replace("[[", "").replace("]]", "")) > 30:
                    print("LONG", l["id"], repr(line))
            n = s.get("html", "").count("<!--term-->")
            if n != len(s.get("terms", [])):
                print("TERM MARKERS", l["id"], s.get("title"), n, len(s.get("terms", [])))
    json.dump({"lessons": lessons}, open(CC / "section-7.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-7.json", "a").write("\n")
    print("lessons", len(lessons))
