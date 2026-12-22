"""Builds content/css-course/section-5.json (CSS Basic, Section 5 The Box Model). Run: python3 scripts/make_css_section5.py
Diagrams come from scripts/make_css_diagrams.py (section_5). Notes: scripts/make_css_notes5.py reuses T5, ALT5, REM5.
Same data model, helpers and quiz spread as Section 4 (see make_css_section4.py)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, img, rule, shows   # noqa: E402
from make_css_section2 import pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402
import make_css_section4 as s4   # noqa: E402
from make_css_section4 import quiz, predict, fill, task, learn, card   # noqa: E402

T5 = {c["word"]: c for c in [
    card("Box model", "Every element is a box with four layers.", "content, padding, border, margin", "padding"),
    card("Content", "The text or picture inside the box.", "<p>Hello</p>", "Hello"),
    card("border", "A line around the edge of a box.", "border: 3px solid navy;", "border"),
    card("Border style", "The kind of line: solid, dashed or dotted.", "border-style: dashed;", "dashed"),
    card("padding", "Space inside the border, around the content.", "padding: 20px;", "padding"),
    card("Four values", "Sizes for the top, right, bottom and left.", "padding: 5px 10px 5px 10px;", "5px 10px 5px 10px"),
    card("margin", "Space outside the border that pushes other boxes away.", "margin: 20px;", "margin"),
    card("margin: auto", "Shares the spare space on both sides to centre a box.", "margin: 0 auto;", "auto"),
    card("width", "How wide the content of a box is.", "width: 200px;", "width"),
    card("height", "How tall the content of a box is.", "height: 100px;", "height"),
    card("max-width", "The widest a box is allowed to be.", "max-width: 300px;", "max-width"),
    card("box-sizing", "Chooses what the width includes.", "box-sizing: border-box;", "box-sizing"),
    card("border-box", "The width includes the padding and border.", "width: 200px; stays 200px", "200px"),
    card("border-radius", "Rounds the corners of a box.", "border-radius: 12px;", "12px"),
    card("box-shadow", "Adds a shadow to a box.", "box-shadow: 4px 4px 8px gray;", "box-shadow"),
    card("Card", "A box that groups things about one topic.", "photo, name, short text", "name"),
]}

REM5 = {
    1: ["Every element on a page is a box.",
        "From the inside out, the layers are content, padding, border and margin."],
    2: ["Write a border as width, style, colour: <code>3px solid navy</code>.",
        "A border needs a style, such as <code>solid</code>, or it does not show."],
    3: ["Padding is inside the border, so the background colour fills it.",
        "Four values go clockwise: top, right, bottom, left.",
        "With two values, the first is top and bottom, and the second is left and right."],
    4: ["Margin is outside the border, so the background colour does not fill it.",
        "To centre a box with <code>margin: 0 auto</code>, give it a width."],
    5: ["Padding and border are added on top of the <code>width</code>.",
        "Use <code>max-width</code> so a box can shrink on a small screen."],
    6: ["With <code>border-box</code>, the padding and border fit inside the width.",
        "Margin is never part of the width."],
    7: ["<code>border-radius: 50%</code> turns a square box into a circle.",
        "The <code>box-shadow</code> numbers are right, down, then blur."],
    8: ["Use padding for space inside a card and margin for space around it."],
}

ALT5 = {
    "model": "The box model. Four boxes inside each other. From the inside out they are content, the word Hello, then padding, then the border, then margin around the outside.",
    "border": "The parts of border: 6px solid navy. 6px is the width, solid is the style and navy is the colour. Three boxes show the styles solid, dashed and dotted.",
    "padding": "Padding is the space between the content and the border. One box has no padding, so its text touches the edge. Another has padding, so there is room around the text. Four values go clockwise: top, right, bottom, left.",
    "margin": "Margin is the space outside the border. Two boxes are pushed apart by margin. Below, margin: 0 auto puts a box with a width in the middle, with equal space on both sides.",
    "size": "Width and max-width. width: 200px sets how wide the content is. A box with width 500px is wider than a small phone screen. A box with max-width 500px shrinks to fit the screen.",
    "sizing": "box-sizing. Both boxes have width 200px, padding 20px and border 5px. By default the box is 250px wide in total. With border-box it is 200px wide in total.",
    "corners": "border-radius and box-shadow. Three boxes have corners of 0, 16px and 50 percent, which makes a circle. A box with a shadow shows the numbers in box-shadow: 8px right, 8px down, 10px blur, then the colour.",
    "card": "A profile card: a round photo, the name Sam Lee and two lines of text in one box with rounded corners. Padding is the space inside the card and margin is the space around it.",
}

lessons = []


def lesson(lid, title, summary, *steps):
    lessons.append({"id": lid, "title": title, "summary": summary, "steps": list(steps)})


def terms(n):
    return "<!--term-->" * n


# ---------- Lesson 1: the box model ----------
PETS = ["<h1>Pet Show</h1>", "<p>Bring your pet.</p>"]
lesson("every-element-is-a-box", "Every Element is a Box",
  "See the box around each element, and learn the four layers of the box model.",
  learn("Boxes everywhere",
        "<p>The browser draws every element as a <strong>box</strong>. You do not see it until you give it a background or a border.</p>"
        "<p>This is the <strong>box model</strong>. In the middle is the <strong>content</strong>. Around it are padding, then the border, then margin.</p>" + terms(2),
        PETS, ["h1 {", "  background-color: gold;", "}", "p {", "  background-color: aqua;", "}"],
        ["Try it. Each box is as wide as the page, not just as wide as the words.",
         "Change <code>gold</code> to <code>pink</code> and press Run."],
        [("background-color: gold;", "Colours the box, so you can see it.")],
        terms=[T5["Box model"], T5["Content"]], image=img("css-box-model", ALT5["model"]), remember=REM5[1]),
  quiz("Which layer of a box is in the middle?", "Content", ["Padding", "Border", "Margin", "Background", "Shadow"],
       "The content is the text or picture. The other layers go around it."),
  quiz("Which order is right, from the inside out?", "content, padding, border, margin",
       ["content, border, padding, margin", "content, margin, border, padding", "padding, content, border, margin",
        "margin, border, padding, content", "content, padding, margin, border"],
       "Padding is inside the border and margin is outside it."),
  predict(["<h2>News</h2>", "<p>Hi.</p>"], ["p {", "  background-color: gold;", "}"],
          "A gold strip as wide as the page behind Hi.",
          ["Gold behind the letters of Hi. only", "A small gold square around Hi.", "The whole page turns gold", "Gold behind News and Hi.", "Nothing changes"],
          "A paragraph is a box that is as wide as the space it is in."),
  fill("Complete the rule to show the box of every paragraph.",
       ["p {", "  [[background]]-color:", "    [[aqua]];", "}"], ["border", "text", "box"],
       "background-color fills the box of the element."),
  task("Spot the bug: the hidden box",
       "<p>The heading should have a gold box, but it does not. Look at the property, then fix it.</p>",
       PETS, ["h1 {", "  background-colour: gold;", "}"], ["h1 {", "  background-color: gold;", "}"],
       "CSS uses the spelling color.",
       [shows("h1", "background-color", "gold", "The heading has a gold box", "The heading has no gold box yet. Check the spelling of the property.")]),
  task("Your turn: show the boxes",
       "<p>Show two boxes:</p><ul><li><code>h1</code>: give it a <strong>background-color</strong></li><li><code>p</code>: give it a different background colour</li></ul>",
       PETS, [""], ["h1 {", "  background-color: gold;", "}", "p {", "  background-color: aqua;", "}"],
       "Write one rule for h1 and one for p, each with background-color.",
       [rule("h1", "background-color"), rule("p", "background-color")]))

# ---------- Lesson 2: borders ----------
SIGN = ["<h1>Keep Out</h1>", "<p>Staff only.</p>"]
lesson("borders", "Borders",
  "Draw lines around boxes with border, and choose the width, style and colour.",
  learn("Draw a line around a box",
        "<p><code>border</code> draws a line around a box. Write three things: how thick, what <strong>style</strong>, and what colour.</p>" + terms(2) +
        "<p>Common styles are <code>solid</code>, <code>dashed</code> and <code>dotted</code>.</p>",
        SIGN, ["h1 {", "  border: 4px solid red;", "}", "p {", "  border: 2px dashed blue;", "}"],
        ["Try it. The heading has a solid line and the paragraph a dashed one.",
         "Change <code>dashed</code> to <code>dotted</code> and press Run."],
        [("border: 3px solid navy;", "Width, style and colour of the line.")],
        terms=[T5["border"], T5["Border style"]], image=img("css-borders", ALT5["border"]), remember=REM5[2]),
  quiz("Which declaration draws a solid red line 3 pixels thick?", "border: 3px solid red;",
       ["border: 3px red line;", "line: 3px solid red;", "border: solid 3 red;", "outline-box: 3px red;", "border-line: 3px red;"],
       "The property is border, then the width, the style and the colour."),
  quiz("What happens with <code>border: 5px red;</code>?", ["No border shows", "You see no border", "No line appears"],
       ["A solid red border shows", "A dashed red border shows", "A thin black border shows", "The text turns red", "The box turns red"],
       "A border needs a style such as solid. Without one, nothing is drawn."),
  predict(["<h2>Menu</h2>"], ["h2 {", "  border: 6px dotted green;", "}"],
          "A dotted green line around Menu's box",
          ["A solid green line around Menu", "A dotted line under Menu only", "Green dotted letters", "A green box with no line", "Nothing changes"],
          "border draws the line on all four sides of the box, here with dots."),
  fill("Complete the rule: a thick dashed border.",
       [".sale {", "  [[border]]:", "    6px [[dashed]] orange;", "}"], ["outline", "dash", "line"],
       "The order is width, style, colour. The style is spelled dashed."),
  task("Spot the bug: no line",
       "<p>The sign should have a red line around the heading, but no line shows. Fix the rule.</p>",
       SIGN, ["h1 {", "  border: 4px red;", "}"], ["h1 {", "  border: 4px solid red;", "}"],
       "A border needs a style. Add solid.",
       [shows("h1", "border-top-style", "solid", "The heading has a solid border", "No line yet. Add the style <code>solid</code>.")]),
  task("Your turn: two borders",
       "<p>Frame the sign:</p><ul><li><code>h1</code>: a <strong>solid</strong> border, at least <code>3px</code></li><li><code>p</code>: a <strong>dashed</strong> or <strong>dotted</strong> border</li></ul>",
       SIGN, [""], ["h1 {", "  border: 4px solid navy;", "}", "p {", "  border: 2px dashed gray;", "}"],
       "Try border: 4px solid navy; for h1 and border: 2px dashed gray; for p.",
       [shows("h1", "border-top-style", "solid", "The h1 border is solid", "Give the h1 a <code>solid</code> border."),
        between("h1", "border-top-width", 3, 40, "The h1 border is at least 3px", "Use at least <code>3px</code>."),
        pattern("(^|[\\s}])p\\s*\\{[^}]*border[^;}]*(dashed|dotted)", "The p border is dashed or dotted", "Give the <code>p</code> a <code>dashed</code> or <code>dotted</code> border.")]))

# ---------- Lesson 3: padding ----------
TICKET = ["<h1>Ticket</h1>", "<p>Seat 12.</p>"]
BOXED = ["p {", "  border: 3px solid teal;"]
lesson("padding", "Padding",
  "Add space inside a box with padding, on all sides or one side at a time.",
  learn("Room inside the box",
        "<p><code>padding</code> is the space between the content and the border. Without it, words can touch the line.</p>" + terms(1),
        TICKET, BOXED + ["  padding: 20px;", "}"],
        ["Try it. The words have room on every side.", "Change <code>20px</code> to <code>0px</code> and press Run."],
        [("padding: 20px;", "20px of space inside, on every side.")],
        terms=[T5["padding"]], image=img("css-padding", ALT5["padding"])),
  learn("Different sides",
        "<p>Give <strong>four values</strong> to set each side. They go clockwise: top, right, bottom, left.</p>" + terms(1) +
        "<p>Two values also work: <code>10px 40px</code> means 10px at the top and bottom, and 40px at the left and right.</p>",
        TICKET, BOXED + ["  padding:", "    5px 10px 30px 60px;", "}"],
        ["Try it. There is most space on the left.", "Change it to <code>10px 40px</code> and press Run."],
        [("padding: 10px 40px;", "Top and bottom, then left and right."), ("padding-left: 30px;", "Space on one side only.")],
        terms=[T5["Four values"]], remember=REM5[3]),
  quiz("In <code>padding: 1px 2px 3px 4px;</code>, which side gets <code>2px</code>?", "right", ["top", "bottom", "left", "all sides", "no side"],
       "The values go clockwise: top, right, bottom, left."),
  quiz("Where is padding?", "Inside the border",
       ["Outside the border", "Between two boxes", "Only under the text", "Around the whole page", "Inside each letter"],
       "Padding is between the content and the border."),
  predict(['<p>Go</p>'], ["p {", "  background-color: gold;", "  padding: 40px;", "}"],
          "A tall gold strip with space around Go",
          ["A thin gold strip around Go", "Gold space outside, white around Go", "Go gets much bigger", "A gap with no colour above Go", "Nothing changes"],
          "The background colour fills the padding, so the gold box grows. The text stays the same size."),
  fill("Complete the rule: 10px top and bottom, 30px left and right.",
       [".tag {", "  [[padding]]:", "    [[10px]] [[30px]];", "}"], ["margin", "border", "40px"],
       "With two values, the first is top and bottom, and the second is left and right."),
  task("Spot the bug: wrong space",
       "<p>The words should have 20px of space <strong>inside</strong> the line, but they touch it. Fix the property.</p>",
       TICKET, BOXED + ["  margin: 20px;", "}"], BOXED + ["  padding: 20px;", "}"],
       "Space inside the border is padding.",
       [between("p", "padding-left", 20, 20, "The paragraph has 20px of padding", "The space inside is not 20px yet. Use <code>padding</code>.")]),
  task("Your turn: a roomy ticket",
       "<p>Give the ticket room:</p><ul><li><code>h1</code>: <strong>padding</strong> of at least <code>10px</code> all round</li><li><code>p</code>: more padding on the <strong>left</strong> than on the top</li></ul>",
       TICKET, ["h1, p {", "  border: 2px solid teal;", "}"],
       ["h1, p {", "  border: 2px solid teal;", "}", "h1 { padding: 15px; }", "p {", "  padding: 5px 10px 5px 40px;", "}"],
       "Try h1 { padding: 15px; } and p { padding: 5px 10px 5px 40px; }.",
       [between("h1", "padding-left", 10, 200, "The heading has padding on the sides", "Give h1 at least <code>10px</code> of padding."),
        between("h1", "padding-top", 10, 200, "The heading has padding at the top", "Give h1 at least <code>10px</code> of padding."),
        pattern("padding(-left)?\\s*:", "styles.css uses padding", "Use <code>padding</code>."),
        {"type": "computed", "selector": "p", "prop": "padding-left", "min": 20, "label": "The paragraph has 20px or more on the left",
         "fail": "Give the p at least <code>20px</code> on the left, and less at the top."},
        between("p", "padding-top", 0, 19, "The paragraph has less than 20px at the top", "Keep the top padding of p under <code>20px</code>.")]))

# ---------- Lesson 4: margin ----------
NOTES = ['<p class="a">One</p>', '<p class="b">Two</p>']
lesson("margin", "Margin and Centring",
  "Push boxes apart with margin, and centre a box with margin: auto.",
  learn("Room outside the box",
        "<p><code>margin</code> is the space <strong>outside</strong> the border. It pushes other boxes away.</p>" + terms(1) +
        "<p>Like padding, it takes one, two or four values.</p>",
        NOTES, ["p {", "  background-color: gold;", "  margin: 30px;", "}"],
        ["Try it. The two boxes are pushed away from each other and from the sides.", "Change <code>30px</code> to <code>0px</code> and press Run."],
        [("margin: 30px;", "30px of space outside, on every side.")],
        terms=[T5["margin"]], image=img("css-margin", ALT5["margin"])),
  learn("Centre a box",
        "<p><code>margin: 0 auto;</code> means no margin at the top and bottom, and <strong>auto</strong> at the sides. The spare space is shared, so the box sits in the middle.</p>" + terms(1) +
        "<p>The box needs a <code>width</code>. Without one, it already fills the whole line.</p>",
        ['<p class="a">Middle</p>'], [".a {", "  background-color: aqua;", "  width: 150px;", "  margin: 0 auto;", "}"],
        ["Try it. The box is in the middle of the page.", "Delete the <code>width</code> line and press Run. The box fills the line."],
        [("margin: 0 auto;", "Centres a box that has a width.")],
        terms=[T5["margin: auto"]], remember=REM5[4]),
  quiz("Which space is <strong>outside</strong> the border?", "margin", ["padding", "content", "width", "height", "font-size"],
       "margin is outside the border. padding is inside it."),
  quiz("What does a box need before <code>margin: 0 auto</code> can centre it?", "A width",
       ["A border", "A background colour", "Padding", "A height", "A class"],
       "Without a width the box fills the line, so there is no spare space to share."),
  predict(NOTES, [".a, .b {", "  border: 2px solid black;", "}", ".b { margin-left: 100px; }"],
          "Box Two starts further right than box One",
          ["Box One starts further right", "The word Two moves, but its box stays", "Both boxes move right", "There is a gap inside box Two", "Nothing changes"],
          "margin-left adds space outside the left side, so the whole box starts later."),
  fill("Complete the rule to centre the box.",
       [".menu {", "  [[width]]: 200px;", "  [[margin]]: 0 [[auto]];", "}"], ["padding", "center", "middle"],
       "A width and margin: 0 auto centre a box."),
  task("Spot the bug: not in the middle",
       "<p>The box should be in the middle of the page, but it stays on the left. Fix the rule.</p>",
       ['<p class="a">Win!</p>'], [".a {", "  border: 2px solid red;", "  width: 200px;", "  margin: 0 center;", "}"],
       [".a {", "  border: 2px solid red;", "  width: 200px;", "  margin: 0 auto;", "}"],
       "margin uses auto, not center.",
       [between(".a", "margin-left", 100, 800, "The box is in the middle", "The box is not centred yet. Use <code>auto</code>.")]),
  task("Your turn: space and centre",
       "<p>Lay out the two notes:</p><ul><li><code>.a</code>: a <strong>width</strong> of 200px, centred with <code>margin</code></li><li><code>.b</code>: a <strong>margin</strong> of at least <code>30px</code> on the left</li></ul>",
       NOTES, ["p {", "  border: 2px solid gray;", "}"],
       ["p {", "  border: 2px solid gray;", "}", ".a {", "  width: 200px;", "  margin: 10px auto;", "}", ".b { margin-left: 40px; }"],
       "In .a write width: 200px; and margin: 10px auto;. In .b write margin-left: 40px;.",
       [between(".a", "width", 200, 200, ".a is 200px wide", "Give <code>.a</code> a width of <code>200px</code>."),
        pattern("\\.a[^{}]*\\{[^}]*margin[^;}]*auto", ".a is centred with auto", "In <code>.a</code>, use margin with <code>auto</code>."),
        between(".a", "margin-left", 100, 800, ".a sits in the middle", "Use <code>auto</code> for the left and right margins."),
        between(".b", "margin-left", 30, 400, ".b has 30px or more on the left", "Give <code>.b</code> a left margin of <code>30px</code> or more.")]))

# ---------- Lesson 5: width and height ----------
FAIR = ['<p class="a">Fun Fair</p>']
AQUA = [".a {", "  background-color: aqua;"]
lesson("width-and-height", "Width and Height",
  "Set the size of a box with width, height and max-width.",
  learn("How wide and how tall",
        "<p><code>width</code> sets how wide the content is and <code>height</code> sets how tall it is.</p>" + terms(2) +
        "<p>Padding and border are added on top. So a 200px box with 20px padding takes 240px.</p>",
        FAIR, AQUA + ["  width: 200px;", "  height: 100px;", "}"],
        ["Try it. The box keeps its size, however short the words are.", "Add <code>padding: 20px;</code> and press Run. The box grows."],
        [("width: 200px;", "Content 200px wide."), ("height: 100px;", "Content 100px tall.")],
        terms=[T5["width"], T5["height"]], image=img("css-width-height", ALT5["size"])),
  learn("Never too wide",
        "<p><code>max-width</code> is the widest a box may be. On a small screen the box can still shrink to fit.</p>" + terms(1),
        FAIR, AQUA + ["  max-width: 500px;", "}"],
        ["Try it. Then use the preview width buttons. On a phone, the box shrinks.",
         "Change <code>max-width</code> to <code>width</code> and press Run. Check the phone width again."],
        [("max-width: 500px;", "Up to 500px, smaller if needed.")],
        terms=[T5["max-width"]], remember=REM5[5]),
  quiz("A box has <code>width: 100px</code> and <code>padding: 10px</code>. How wide is it in total?", "120px",
       ["100px", "110px", "80px", "90px", "200px"], "Padding is added on the left and the right: 100 + 10 + 10."),
  quiz("Which property lets a box shrink on a small screen?", "max-width", ["width", "height", "min-width", "size", "font-size"],
       "max-width sets the widest size only. The box can be narrower."),
  predict(FAIR, AQUA + ["  width: 80px;", "  height: 150px;", "}"],
          "A tall, narrow aqua box",
          ["A wide, short aqua box", "An aqua strip across the page", "A small square around the words", "Very tall letters", "Nothing changes"],
          "The box is 80px wide and 150px tall."),
  fill("Complete the rule: a picture frame that is never wider than 300px.",
       [".frame {", "  [[max]]-[[width]]: 300px;", "}"], ["min", "height", "size"],
       "max-width sets the widest the box may be."),
  task("Spot the bug: too wide",
       "<p>On a phone, this box is too wide for the screen. Change one property so it can shrink.</p>",
       FAIR, AQUA + ["  width: 600px;", "}"], AQUA + ["  max-width: 600px;", "}"],
       "Use max-width in place of width.",
       [rule(".a", "max-width"),
        {"type": "at_width", "width": 320, "selector": ".a", "prop": "width", "max": 320, "label": "The box fits a phone screen",
         "fail": "The box is still too wide on a phone. Use <code>max-width</code>."}]),
  task("Your turn: size two boxes",
       "<p>Size the boxes:</p><ul><li><code>.a</code>: <strong>width</strong> 150px and <strong>height</strong> 80px</li><li><code>.b</code>: a <strong>max-width</strong> of 300px</li></ul>",
       NOTES, ["p {", "  background-color: gold;", "}"],
       ["p {", "  background-color: gold;", "}", ".a {", "  width: 150px;", "  height: 80px;", "}", ".b { max-width: 300px; }"],
       "In .a write width: 150px; and height: 80px;. In .b write max-width: 300px;.",
       [between(".a", "width", 150, 150, ".a is 150px wide", "Set <code>width: 150px;</code> on .a."),
        between(".a", "height", 80, 80, ".a is 80px tall", "Set <code>height: 80px;</code> on .a."),
        rule(".b", "max-width", value="300px")]))

# ---------- Lesson 6: box-sizing ----------
TWO = ['<p class="a">Old way</p>', '<p class="b">New way</p>']
SAME = ["p {", "  width: 200px;", "  padding: 20px;", "  border: 5px solid navy;", "}"]
FIT = [".b {", "  box-sizing: border-box;", "}"]
lesson("box-sizing", "box-sizing",
  "Use box-sizing: border-box so a box stays the width you write.",
  learn("The width you write",
        "<p>Padding and border make a box wider than its <code>width</code>. <code>box-sizing</code> can change that.</p>" + terms(1) +
        "<p>With <code>border-box</code>, the padding and border fit <strong>inside</strong> the width.</p>" + terms(1),
        TWO, SAME + FIT,
        ["Try it. Both have <code>width: 200px</code>. The first is 250px wide in total, the second is 200px.",
         "Change <code>20px</code> to <code>40px</code> and press Run. Only the first box grows."],
        [("box-sizing: border-box;", "Padding and border fit inside the width.")],
        terms=[T5["box-sizing"], T5["border-box"]], image=img("css-box-sizing", ALT5["sizing"]), remember=REM5[6]),
  quiz("<code>width: 200px; padding: 20px; box-sizing: border-box;</code> How wide is the box?", "200px",
       ["240px", "220px", "160px", "180px", "20px"], "With border-box the padding is inside the width."),
  quiz("Which is <strong>not</strong> part of the width, even with <code>border-box</code>?", "margin",
       ["padding", "border", "content", "the text", "the background"], "Margin is outside the box, so it is never part of the width."),
  predict(['<p class="a">A</p>', '<p class="b">B</p>'], ["p {", "  width: 150px;", "  padding: 30px;", "  background-color: gold;", "}", ".b {", "  box-sizing: border-box;", "}"],
          "Box A is wider than box B",
          ["Box B is wider than box A", "Both boxes are the same width", "Box B has no padding", "Box A is missing", "Nothing changes"],
          "A is 150 + 30 + 30 = 210px wide. B stays 150px."),
  fill("Complete the rule so the padding fits inside the width.",
       ["* {", "  [[box-sizing]]:", "    [[border-box]];", "}"], ["content-box", "box-model", "padding-box"],
       "Many websites use this rule on every element with *."),
  task("Spot the bug: still too wide",
       "<p>The box should be 200px wide in total, but it is wider. Look at the value, then fix it.</p>",
       ['<p class="a">Menu</p>'],
       [".a {", "  width: 200px;", "  padding: 20px;", "  border: 2px solid red;", "  box-sizing: border;", "}"],
       [".a {", "  width: 200px;", "  padding: 20px;", "  border: 2px solid red;", "  box-sizing: border-box;", "}"],
       "The value is border-box.",
       [shows(".a", "box-sizing", "border-box", "The box uses border-box", "The value is not right yet. Write <code>border-box</code>.")]),
  task("Your turn: two equal boxes",
       "<p>The boxes have different padding, so they have different widths. Make both <strong>exactly 240px</strong> wide in total.</p>",
       ['<p class="a">Cats</p>', '<p class="b">Dogs</p>'],
       ["p {", "  width: 240px;", "  border: 3px solid teal;", "}", ".a { padding: 10px; }", ".b { padding: 30px; }"],
       ["p {", "  width: 240px;", "  border: 3px solid teal;", "  box-sizing: border-box;", "}", ".a { padding: 10px; }", ".b { padding: 30px; }"],
       "Add box-sizing: border-box; to the p rule.",
       [shows("p", "box-sizing", "border-box", "The boxes use border-box", "Add <code>box-sizing: border-box;</code> to the p rule."),
        between(".a", "width", 240, 240, "Cats is 240px wide", "Keep <code>width: 240px;</code>."),
        between(".b", "width", 240, 240, "Dogs is 240px wide", "Keep <code>width: 240px;</code>.")]))
lessons[-1]["steps"][-1]["checks"][0]["count"] = 2

# ---------- Lesson 7: corners and shadows ----------
BADGE = ['<p class="a">New!</p>']
GOLD = [".a {", "  background-color: gold;", "  padding: 20px;"]
lesson("corners-and-shadows", "Corners and Shadows",
  "Round corners with border-radius and lift a box with box-shadow.",
  learn("Round the corners",
        "<p><code>border-radius</code> rounds the corners of a box. A bigger number gives a rounder corner.</p>" + terms(1) +
        "<p>Use <code>50%</code> on a square box to make a circle.</p>",
        BADGE, [".a {", "  background-color: gold;", "  width: 100px;", "  height: 100px;", "  border-radius: 20px;", "}"],
        ["Try it. The square has soft corners.", "Change <code>20px</code> to <code>50%</code> and press Run."],
        [("border-radius: 12px;", "Rounded corners."), ("border-radius: 50%;", "A circle, if the box is square.")],
        terms=[T5["border-radius"]], image=img("css-corners-shadows", ALT5["corners"])),
  learn("Lift a box",
        "<p><code>box-shadow</code> adds a shadow to a box. Write how far right, how far down, the blur, then the colour.</p>" + terms(1),
        BADGE, GOLD + ["  box-shadow:", "    6px 6px 10px gray;", "}"],
        ["Try it. The box seems to float above the page.", "Change <code>10px</code> to <code>0px</code> and press Run. The edge turns sharp."],
        [("4px 4px 8px gray", "box-shadow: right, down, blur, colour.")],
        terms=[T5["box-shadow"]], remember=REM5[7]),
  quiz("Which declaration rounds the corners?", "border-radius: 10px;",
       ["corner-radius: 10px;", "border-round: 10px;", "box-radius: 10px;", "border: round 10px;", "radius: 10px;"],
       "The property is border-radius."),
  quiz("In <code>box-shadow: 2px 8px 4px gray;</code>, how far <strong>down</strong> does the shadow move?", "8px",
       ["2px", "4px", "10px", "12px", "0px", "6px"], "The second number is how far down."),
  predict(BADGE, [".a {", "  background-color: aqua;", "  width: 120px;", "  height: 120px;", "  border-radius: 50%;", "}"],
          "An aqua circle",
          ["An aqua square", "A square with a few round corners", "An aqua strip across the page", "A circle with no colour", "Nothing changes"],
          "The box is square and the radius is 50%, so it becomes a circle."),
  fill("Complete the rule: round corners and a soft shadow.",
       [".box {", "  [[border-radius]]: 12px;", "  [[box-shadow]]:", "    3px 3px 6px gray;", "}"], ["text-shadow", "border-round", "shadow"],
       "border-radius rounds corners. box-shadow adds a shadow to the box."),
  task("Spot the bug: the wrong shadow",
       "<p>The <strong>box</strong> should have a shadow, but only the letters have one. Fix the property.</p>",
       BADGE, GOLD + ["  text-shadow:", "    5px 5px gray;", "}"], GOLD + ["  box-shadow:", "    5px 5px gray;", "}"],
       "The shadow of a box is box-shadow.",
       [rule(".a", "box-shadow")]),
  task("Your turn: a badge",
       "<p>Make a round badge from <code>.a</code>:</p><ul><li>a <strong>width</strong> and <strong>height</strong> of 120px</li><li>a <strong>border-radius</strong> of 50%</li><li>a <strong>box-shadow</strong></li></ul>",
       BADGE, [".a {", "  background-color: gold;", "}"],
       [".a {", "  background-color: gold;", "  width: 120px;", "  height: 120px;", "  border-radius: 50%;", "  box-shadow:", "    4px 4px 8px gray;", "}"],
       "Add width, height, border-radius: 50%; and box-shadow: 4px 4px 8px gray;.",
       [between(".a", "width", 120, 120, "The badge is 120px wide", "Set <code>width: 120px;</code>."),
        between(".a", "height", 120, 120, "The badge is 120px tall", "Set <code>height: 120px;</code>."),
        shows(".a", "border-top-left-radius", "50%", "The badge is a circle", "Set <code>border-radius: 50%;</code>."),
        rule(".a", "box-shadow")]))

# ---------- Lesson 8: quiz and project ----------
PROFILE = ['<div class="card">', '  <div class="photo">', "  </div>", "  <h1>Sam Lee</h1>", "  <p>I like to draw.</p>", "</div>"]
BASE = ["body {", "  font-family:", "    Arial, sans-serif;", "  text-align: center;", "}", ".photo {", "  background-color: teal;", "}"]
lesson("section-5-quiz-and-project", "Section 5 Quiz and Project",
  "Check what you know about the box model, then build a profile card.",
  {"type": "learn", "title": "Section 5 review",
   "html": "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a profile card.</li></ol>"
           "<p>Websites often use a <strong>card</strong>: one box that holds things about one topic.</p><!--term-->",
   "terms": [T5["Card"]], "image": img("css-profile-card", ALT5["card"]), "remember": REM5[8]},
  quiz("Which property adds space inside the border?", "padding", ["margin", "width", "border", "height", "box-shadow"],
       "padding is inside the border."),
  quiz("True or false? The background colour fills the padding.", "True", ["False"],
       "The background fills the content and padding, not the margin."),
  quiz("Which value draws a line made of short dashes?", "dashed", ["solid", "dotted", "double", "dash", "broken"],
       "dashed is made of short lines. dotted is made of dots."),
  quiz("Which declaration centres a box that has a width?", "margin: 0 auto;",
       ["margin: center;", "padding: 0 auto;", "text-align: box;", "border: auto;", "width: auto;"], "auto shares the spare space on both sides."),
  quiz("Which value makes padding and border fit inside the width?", "border-box",
       ["content-box", "padding-box", "box-border", "auto", "inside"], "box-sizing: border-box does this."),
  predict(['<p class="a">Hi</p>'], [".a {", "  border: 4px solid red;", "  width: 100px;", "  padding: 20px;", "  margin: 0 auto;", "}"],
          "A small red-framed box in the middle",
          ["A red frame across the whole page", "A small red-framed box on the left", "Red letters in the middle", "A red box with no space inside", "Nothing changes"],
          "The box has a width and auto side margins, so it is centred."),
  fill("Complete the card rule.",
       [".card {", "  [[padding]]: 20px;", "  border-[[radius]]: 12px;", "}"], ["margin", "round", "shadow"],
       "padding gives room inside. border-radius rounds the corners."),
  fill("Complete the photo rule to make a circle.",
       [".photo {", "  width: 100px;", "  [[height]]: 100px;", "  border-radius: [[50%]];", "}"], ["size", "5px", "tall"],
       "A square box with a 50% radius is a circle."),
  task("Project: profile card",
       "<p>Turn this plain page into a profile card. Look at the Goal for one idea. Yours can be different.</p><ul>"
       "<li><code>.card</code>: a <strong>max-width</strong>, centred with <code>margin</code></li>"
       "<li><code>.card</code>: <strong>padding</strong>, a <strong>border</strong>, rounded corners and a <strong>box-shadow</strong></li>"
       "<li><code>.card</code>: <code>box-sizing: border-box</code></li>"
       "<li><code>.photo</code>: the same <strong>width</strong> and <strong>height</strong>, made into a circle and centred</li></ul>"
       "<p><strong>Extra challenge:</strong> give the photo a thick border.</p>",
       PROFILE, BASE,
       BASE + [".photo {", "  width: 100px;", "  height: 100px;", "  border-radius: 50%;", "  margin: 0 auto;", "}",
               ".card {", "  max-width: 300px;", "  margin: 20px auto;", "  padding: 20px;", "  border: 2px solid teal;", "  border-radius: 16px;",
               "  box-shadow:", "    4px 4px 10px gray;", "  box-sizing: border-box;", "}"],
       "Work from the top of the list, one property at a time, and press Run after each one.",
       [rule(".card", "max-width"), pattern("\\.card[^{}]*\\{[^}]*margin[^;}]*auto", "The card is centred with auto", "In <code>.card</code>, use margin with <code>auto</code>."),
        between(".card", "padding-left", 10, 100, "The card has 10px or more of padding", "Give the card some <code>padding</code>."),
        {"type": "computed", "selector": ".card", "prop": "border-top-width", "min": 1, "label": "The card has a border", "fail": "Give the card a <code>border</code> with a style."},
        between(".card", "border-top-left-radius", 1, 200, "The card has rounded corners", "Add <code>border-radius</code> to the card."),
        rule(".card", "box-shadow"), shows(".card", "box-sizing", "border-box", "The card uses border-box", "Add <code>box-sizing: border-box;</code>."),
        between(".photo", "width", 40, 250, "The photo has a width", "Give <code>.photo</code> a <code>width</code> such as <code>100px</code>."),
        between(".photo", "height", 40, 250, "The photo has a height", "Give <code>.photo</code> a <code>height</code> such as <code>100px</code>."),
        shows(".photo", "border-top-left-radius", "50%", "The photo is a circle", "Set <code>border-radius: 50%;</code> on the photo."),
        between(".photo", "margin-left", 1, 800, "The photo is centred", "Centre the photo with <code>margin: 0 auto;</code>."),
        easy("h1", "The name is easy to read (4.5:1)")], project=True))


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
    json.dump({"lessons": lessons}, open(CC / "section-5.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-5.json", "a").write("\n")
    print("lessons", len(lessons))
