"""Builds content/html-course-2/section-4.json (HTML and CSS Advanced, Section 4 The Box Model). Run: python3 scripts/make_html2_section4.py
Diagrams come from scripts/make_html2_diagrams.py (section_4). Notes: scripts/make_html2_notes4.py reuses T, ALT, REM, C2 and L from here.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402
from make_html2_section3 import cnt, attr, lacks, has, changed, NO_STYLE_ATTR   # noqa: E402,F401

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


def atleast(selector, prop, n, label, fail, count=1):
    """computed check: the page really shows at least n pixels."""
    return {"type": "computed", "selector": selector, "prop": prop, "min": n, "count": count, "label": label, "fail": fail}


def atmost(selector, prop, n, label, fail, count=1):
    return {"type": "computed", "selector": selector, "prop": prop, "max": n, "count": count, "label": label, "fail": fail}


ALT = {"border": alt_of("html2-border"), "padding": alt_of("html2-padding"), "margin": alt_of("html2-margin"),
       "width": alt_of("html2-width"), "boxmodel": alt_of("html2-box-model"), "boxsizing": alt_of("html2-box-sizing")}

T = {
    "border": {"word": "border", "say": "A line drawn around the edge of a tag. You set its width, style and colour.", "eg": "border: 3px solid navy;", "mark": "3px solid navy"},
    "border-radius": {"word": "border-radius", "say": "Rounds the corners of a box. A bigger number gives rounder corners.", "eg": "border-radius: 12px;", "mark": "12px"},
    "padding": {"word": "padding", "say": "Empty space inside the border, between the border and the content.", "eg": "padding: 20px;", "mark": "20px"},
    "Four values": {"word": "Four values", "say": "Four numbers go clockwise: top, right, bottom, left.", "eg": "padding: 10px 20px 30px 40px;", "mark": "10px 20px 30px 40px"},
    "margin": {"word": "margin", "say": "Empty space outside the border. It pushes other boxes away.", "eg": "margin: 20px;", "mark": "20px"},
    "margin: auto": {"word": "margin: auto", "say": "Centres a box from left to right. The box needs a width.", "eg": "margin: 0 auto;", "mark": "auto"},
    "width and height": {"word": "width and height", "say": "Set the size of the content area.", "eg": "width: 300px;", "mark": "300px"},
    "max-width": {"word": "max-width", "say": "The widest a box may be. On a small screen it can still shrink.", "eg": "max-width: 600px;", "mark": "600px"},
    "Percentage size": {"word": "Percentage size", "say": "A size as a share of the space around the box, such as half of it.", "eg": "width: 50%;", "mark": "50%"},
    "Box model": {"word": "Box model", "say": "Every tag is a box made of four layers, from the inside out: content, padding, border, margin.", "eg": "content, padding, border, margin", "mark": "content"},
    "box-sizing": {"word": "box-sizing", "say": "<code>border-box</code> makes the width include the padding and border, so the box stays the size you set.", "eg": "box-sizing: border-box;", "mark": "border-box"},
}

REM = {
    1: ["A border needs a width, a style and a colour, like <code>border: 3px solid navy;</code>. Without a style, nothing shows.",
        "<code>border-radius</code> rounds the corners."],
    2: ["Padding is the space inside the border. The background colour fills it.",
        "Four values go clockwise: top, right, bottom, left."],
    3: ["Margin is the space outside the border. The background colour does not fill it.",
        "<code>margin: 0 auto;</code> centres a box that has a width."],
    4: ["<code>width</code> sets the size of the content only. Padding and border are added on top.",
        "Use <code>max-width</code> so a box can shrink on a small screen.",
        "A percentage is a share of the space around the box."],
    5: ["Every tag is a box. The layers from the inside out are content, padding, border, margin.",
        "<code>box-sizing: border-box</code> makes the width include the padding and border, so the box stays the size you set."],
    6: ["A box has four layers: content, padding, border and margin. Padding is inside the border and margin is outside it.",
        "Write <code>box-sizing: border-box;</code> so the width you write is the width you get."],
}

lessons = []

# ---------- Lesson 1: Borders ----------
lessons.append({"id": "borders", "title": "Borders: A Line Around a Box",
 "summary": "Draw a border with a width, a style and a colour, choose solid, dashed, dotted or double, and round the corners.",
 "steps": [
  {"type": "learn", "title": "A line around the edge",
   "html": "<p>Every tag sits in an invisible box. With CSS you can draw a line around that box. The line is called a <strong>border</strong>.</p>"
           "<p>The <code>border</code> property has three parts, written in one line: a <strong>width</strong>, a <strong>style</strong> and a <strong>colour</strong>. Look at the picture.</p><!--term-->",
   "terms": [T["border"]],
   "image": img("html2-border", ALT["border"]),
   "code": page([".box {", "  border: 3px solid navy;", "}"],
                ["<h1>My club</h1>", "<p class=\"box\">Meet every Friday in room 12.</p>", "<p>Bring a pen.</p>"], "My club"),
   "after": "<ul><li>Try it. The first paragraph has a navy border, 3 pixels thick. The second paragraph has no class, so it has no border.</li><li>Change <code>3px</code> to <code>10px</code> and press Run. The line gets thicker.</li><li>Change <code>navy</code> to <code>crimson</code> and press Run.</li></ul>",
   "cheat": [{"code": ".box {\n  border: 3px solid navy;\n}", "say": "A border is width, style and colour."}]},
  {"type": "quiz", "ask": "Which line gives a tag a 2 pixel dashed red border?",
   "options": ["border: 2px dashed red;", "border: dashed 2 red;", "border-style: 2px red;", "border: red;"], "answer": 0,
   "explain": "A border is a width, a style and a colour. The width needs a unit, such as px. <code>border: red;</code> has no style, so nothing would show."},
  {"type": "learn", "title": "The border style",
   "html": "<p>The <strong>style</strong> is the shape of the line. You can choose:</p>"
           "<ul><li><code>solid</code>: one unbroken line.</li><li><code>dashed</code>: a line made of dashes.</li><li><code>dotted</code>: a line made of dots.</li><li><code>double</code>: two thin lines.</li></ul>"
           "<p>The style is <strong>not optional</strong>. If you leave it out, the style is <code>none</code> and you see no border at all.</p>",
   "code": page([".a { border: 4px solid teal; }", ".b { border: 4px dashed teal; }", ".c { border: 4px dotted teal; }", ".d { border: 6px double teal; }"],
                ["<p class=\"a\">solid</p>", "<p class=\"b\">dashed</p>", "<p class=\"c\">dotted</p>", "<p class=\"d\">double</p>"], "Styles"),
   "after": "<ul><li>Try it. Each paragraph has a different border style.</li><li>Take the word <code>solid</code> out of the first rule and press Run. The border disappears.</li><li>A double border needs a width of at least 3 pixels, or the two lines join into one.</li></ul>",
   "cheat": [{"code": "border: 4px dashed teal;", "say": "Styles: solid, dashed, dotted, double."}]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .a { border: 4px dotted green; }", "  .b { border: 4px green; }", "</style>", "<p class=\"a\">One</p>", "<p class=\"b\">Two</p>"),
   "options": ["One has a green dotted border and Two has no border", "Both have a green border", "One has a solid border and Two has a dotted border", "Neither has a border"], "answer": 0,
   "explain": "Two has no style, so its style is none and nothing is drawn. One has a width, a style and a colour."},
  {"type": "learn", "title": "Rounded corners",
   "html": "<p>Borders have square corners by default. The <strong>border-radius</strong> property rounds them. The bigger the number, the rounder the corner.</p><!--term-->"
           "<p>You can use it on a box with no border too. If the box has a background colour, the colour gets rounded corners.</p>",
   "terms": [T["border-radius"]],
   "code": page([".card {", "  border: 3px solid purple;", "  border-radius: 15px;", "  background-color: lavender;", "}"],
                ["<h1>Rounded</h1>", "<p class=\"card\">This box has rounded corners.</p>"], "Rounded"),
   "after": "<ul><li>Try it. The corners are rounded.</li><li>Change <code>15px</code> to <code>40px</code> and press Run. The corners get rounder.</li><li>Change it to <code>0</code>. The corners are square again.</li></ul>",
   "cheat": [{"code": "border-radius: 15px;", "say": "A bigger number rounds the corners more."}],
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the rule so the box has a 2 pixel solid black border.",
   "code": L(".box {", "  [[border]]: [[2px]] [[solid]] black;", "}"),
   "extra": ["boarder", "solid;", "2"],
   "explain": "The property is border. The width is a number with a unit, 2px. The style is solid."},
  {"type": "code", "title": "Spot the bug: no border shows",
   "html": "<p>The paragraph should have a red border, but there is no border at all. The style is missing. Fix the rule.</p>",
   "starter": page([".note {", "  border: 3px red;", "}"], ["<p class=\"note\">Remember your PE kit.</p>"], "Notes"),
   "hint": "A border needs a width, a style and a colour. Write border: 3px solid red;",
   "checks": [shows(".note", "border-top-style", "solid", "The border has the solid style", "There is still no border. Add a style, such as <code>solid</code>, between the width and the colour."),
              atleast(".note", "border-top-width", 3, "The border is 3 pixels thick", "Keep the width as <code>3px</code>."),
              shows(".note", "border-top-color", "red", "The border is red", "Keep the colour as <code>red</code>."), VALID],
   "solution": page([".note {", "  border: 3px solid red;", "}"], ["<p class=\"note\">Remember your PE kit.</p>"], "Notes")},
  {"type": "code", "title": "Your turn: a badge",
   "html": "<p>Give the paragraph with the class <code>badge</code> a <strong>3 pixel solid border</strong> in a colour you choose, and <strong>rounded corners</strong>.</p>",
   "starter": page([""], ["<h1>Club badges</h1>", "<p class=\"badge\">Chess club</p>"], "Badges"),
   "hint": "Write .badge { border: 3px solid ...; border-radius: 10px; } with a colour of your own.",
   "checks": [shows(".badge", "border-top-style", "solid", "The badge has a solid border", "Add <code>border: 3px solid</code> and a colour to the <code>.badge</code> rule."),
              atleast(".badge", "border-top-width", 3, "The border is at least 3 pixels thick", "Make the border width <code>3px</code>."),
              changed(".badge", "border-top-color", "The border has a colour you chose", "The border is still the default colour. Choose a colour."),
              atleast(".badge", "border-top-left-radius", 1, "The corners are rounded", "Add <code>border-radius</code> with a number, such as <code>10px</code>."), VALID],
   "solution": page([".badge {", "  border: 3px solid darkgreen;", "  border-radius: 10px;", "}"], ["<h1>Club badges</h1>", "<p class=\"badge\">Chess club</p>"], "Badges")},
 ]})

# ---------- Lesson 2: Padding ----------
lessons.append({"id": "padding", "title": "Padding: Space Inside the Border",
 "summary": "Add padding so text does not touch the border, and give each side its own amount with four values.",
 "steps": [
  {"type": "learn", "title": "Room to breathe",
   "html": "<p>Without padding, text touches its border and looks squashed. <strong>Padding</strong> adds empty space <strong>inside</strong> the border, between the border and the words.</p><!--term-->"
           "<p>The background colour of a box fills the padding too. Look at the picture.</p>",
   "terms": [T["padding"]],
   "image": img("html2-padding", ALT["padding"]),
   "code": page([".tight {", "  border: 3px solid navy;", "  background-color: lightyellow;", "}", ".roomy {", "  border: 3px solid navy;", "  background-color: lightyellow;", "  padding: 20px;", "}"],
                ["<p class=\"tight\">No padding</p>", "<p class=\"roomy\">With padding</p>"], "Padding"),
   "after": "<ul><li>Try it. The words in the first box touch the border. The words in the second box have room.</li><li>Change <code>20px</code> to <code>40px</code> and press Run. The box grows.</li><li>Notice that the yellow background fills the padding.</li></ul>",
   "cheat": [{"code": "padding: 20px;", "say": "Space inside the border, on all four sides."}]},
  {"type": "quiz", "ask": "Where is the padding of a box?",
   "options": ["Inside the border, around the content", "Outside the border", "On the border itself", "Only above the text"], "answer": 0,
   "explain": "Padding is the space between the content and the border. The space outside the border is called margin, and you meet it in the next lesson."},
  {"type": "learn", "title": "A different amount on each side",
   "html": "<p><code>padding: 20px;</code> gives all four sides 20 pixels. To give each side its own amount, write <strong>four values</strong>. They go <strong>clockwise</strong>, starting at the top: top, right, bottom, left.</p><!--term-->"
           "<p>You can also set one side at a time with <code>padding-top</code>, <code>padding-right</code>, <code>padding-bottom</code> and <code>padding-left</code>.</p>",
   "terms": [T["Four values"]],
   "code": page([".all {", "  border: 3px solid teal;", "  padding: 15px;", "}", ".four {", "  border: 3px solid teal;", "  padding: 5px 60px 20px 10px;", "}", ".one {", "  border: 3px solid teal;", "  padding-left: 80px;", "}"],
                ["<p class=\"all\">All sides 15px</p>", "<p class=\"four\">Four values</p>", "<p class=\"one\">Left only</p>"], "Four values"),
   "after": "<ul><li>Try it. The second box has 5px on top, 60px on the right, 20px at the bottom and 10px on the left.</li><li>The words in the second box sit near the left and far from the right edge.</li><li>Change the first number in the second rule to <code>40px</code> and press Run. The words move down.</li></ul>",
   "cheat": [{"code": "padding: 10px 20px 30px 40px;\n/* top right bottom left */", "say": "Four values go clockwise from the top."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .box {", "    border: 3px solid black;", "    padding: 0 0 0 50px;", "  }", "</style>", "<p class=\"box\">Hello</p>"),
   "options": ["The word Hello is far from the left border and touches the other three", "The word Hello is far from every side", "The word Hello is far from the top border", "The word Hello is far from the right border"], "answer": 0,
   "explain": "The four values are top 0, right 0, bottom 0, left 50px. Only the left side has padding."},
  {"type": "fill", "ask": "Give the box 5px at the top, 10px on the right, 15px at the bottom and 20px on the left.",
   "code": L("padding: [[5px]] [[10px]] [[15px]] [[20px]];"),
   "extra": ["15", "20", "5,"],
   "explain": "Clockwise from the top: top, right, bottom, left. Each number needs a unit."},
  {"type": "code", "title": "Spot the bug: no unit",
   "html": "<p>The box should have 25 pixels of padding, but the words still touch the border. A number needs a unit. Fix the rule.</p>",
   "starter": page([".box {", "  border: 3px solid navy;", "  padding: 25;", "}"], ["<p class=\"box\">Hello</p>"], "Hello"),
   "hint": "Write the unit after the number: 25px.",
   "checks": [atleast(".box", "padding-top", 25, "The box has 25 pixels of padding at the top", "There is still no padding. Write <code>padding: 25px;</code> with the unit <code>px</code>."),
              atleast(".box", "padding-left", 25, "The box has 25 pixels of padding on the left", "All four sides need padding. Write <code>padding: 25px;</code>."), VALID],
   "solution": page([".box {", "  border: 3px solid navy;", "  padding: 25px;", "}"], ["<p class=\"box\">Hello</p>"], "Hello")},
  {"type": "code", "title": "Your turn: a notice",
   "html": "<p>The notice has a border and a background, but the words touch the border. Add <strong>at least 15 pixels</strong> of padding on all four sides.</p>",
   "starter": page([".notice {", "  border: 3px solid darkred;", "  background-color: mistyrose;", "}"], ["<h1>School notice</h1>", "<p class=\"notice\">The gate closes at four o'clock.</p>"], "Notice"),
   "hint": "Add padding: 15px; to the .notice rule.",
   "checks": [atleast(".notice", "padding-top", 15, "At least 15 pixels at the top", "Add padding to the <code>.notice</code> rule, for example <code>padding: 15px;</code>."),
              atleast(".notice", "padding-right", 15, "At least 15 pixels on the right", "Give all four sides padding."),
              atleast(".notice", "padding-bottom", 15, "At least 15 pixels at the bottom", "Give all four sides padding."),
              atleast(".notice", "padding-left", 15, "At least 15 pixels on the left", "Give all four sides padding."),
              rule(".notice", "padding"), VALID],
   "solution": page([".notice {", "  border: 3px solid darkred;", "  background-color: mistyrose;", "  padding: 15px;", "}"], ["<h1>School notice</h1>", "<p class=\"notice\">The gate closes at four o'clock.</p>"], "Notice")},
 ]})

# ---------- Lesson 3: Margin ----------
lessons.append({"id": "margin", "title": "Margin: Space Outside the Border",
 "summary": "Add margin to push boxes apart, tell margin from padding, and centre a box with margin auto.",
 "steps": [
  {"type": "learn", "title": "Space around a box",
   "html": "<p>Padding is inside the border. <strong>Margin</strong> is the empty space <strong>outside</strong> the border. It pushes other boxes away.</p><!--term-->"
           "<p>Margin has no colour. A background colour fills the padding but never the margin. Look at the picture.</p>",
   "terms": [T["margin"]],
   "image": img("html2-margin", ALT["margin"]),
   "code": page([".box {", "  border: 3px solid navy;", "  background-color: lightyellow;", "  padding: 10px;", "  margin: 30px;", "}"],
                ["<p class=\"box\">I have a margin.</p>", "<p class=\"box\">So do I.</p>"], "Margin"),
   "after": "<ul><li>Try it. The yellow boxes have space around them, and the white space is the margin.</li><li>Change <code>30px</code> to <code>5px</code> and press Run. The boxes move closer to the edge and to each other.</li><li>Margin takes the same four values as padding: top, right, bottom, left.</li></ul>",
   "cheat": [{"code": "margin: 30px;", "say": "Space outside the border."}]},
  {"type": "quiz", "ask": "Which part of a box does a background colour fill?",
   "options": ["The content and the padding", "The content, the padding and the margin", "Only the margin", "Only the border"], "answer": 0,
   "explain": "A background colour fills the content and the padding. The margin is outside the border, so it stays empty."},
  {"type": "learn", "title": "Centring a box",
   "html": "<p>To put a box in the middle of the page, give it a <strong>width</strong> and set the left and right margins to <strong>auto</strong>. The browser shares the empty space equally between the two sides.</p><!--term-->"
           "<p>The rule <code>margin: 0 auto;</code> means: no margin at the top and bottom, and auto on the left and right. This centres the box from left to right. It does not centre the words inside the box.</p>",
   "terms": [T["margin: auto"]],
   "code": page([".box {", "  width: 300px;", "  border: 3px solid purple;", "  background-color: lavender;", "  padding: 10px;", "  margin: 0 auto;", "}"],
                ["<h1>Centred</h1>", "<p class=\"box\">I am in the middle of the page.</p>"], "Centred"),
   "after": "<ul><li>Try it. The box is in the middle of the page.</li><li>Delete the line <code>margin: 0 auto;</code> and press Run. The box moves to the left.</li><li>Change <code>300px</code> to <code>200px</code> and press Run. It stays in the middle.</li></ul>",
   "cheat": [{"code": ".box {\n  width: 300px;\n  margin: 0 auto;\n}", "say": "A width and auto margins centre a box."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .box {", "    border: 3px solid black;", "    margin: 0 auto;", "  }", "</style>", "<p class=\"box\">Hello</p>"),
   "options": ["The box fills the whole line, like any paragraph with a border", "The box is a small box in the middle of the page", "The box moves to the right edge", "The box disappears"], "answer": 0,
   "explain": "Without a width, a box already fills the whole line, so there is no empty space for auto to share. Auto margins work when the box has a width."},
  {"type": "fill", "ask": "Complete the rule so the box is centred.",
   "code": L(".box {", "  [[width]]: 300px;", "  margin: [[0]] [[auto]];", "}"),
   "extra": ["center", "padding", "100%"],
   "explain": "The box needs a width. Then <code>margin: 0 auto;</code> has no margin at the top and bottom and auto on the left and right."},
  {"type": "code", "title": "Spot the bug: it will not centre",
   "html": "<p>The box should be in the middle of the page, but it fills the whole line. The rule is missing something that auto margins need. Fix it.</p>",
   "starter": page([".box {", "  border: 3px solid navy;", "  margin: 0 auto;", "}"], ["<p class=\"box\">Centre me</p>"], "Centre"),
   "hint": "Add a width to the .box rule, such as width: 300px;",
   "checks": [atmost(".box", "width", 600, "The box has a width of its own", "The box still fills the whole line. Add a <code>width</code>, such as <code>300px</code>."),
              atleast(".box", "margin-left", 1, "The box is centred", "The box is not centred yet. Keep <code>margin: 0 auto;</code> and add a width."),
              rule(".box", "margin", contains="auto"), VALID],
   "solution": page([".box {", "  width: 300px;", "  border: 3px solid navy;", "  margin: 0 auto;", "}"], ["<p class=\"box\">Centre me</p>"], "Centre")},
  {"type": "code", "title": "Your turn: a centred card",
   "html": "<p>Make the card <strong>300 pixels wide</strong> and <strong>centred</strong> on the page. Give it a <strong>border</strong> and at least <strong>10 pixels of padding</strong>.</p>",
   "starter": page([".card {", "}"], ["<h1>My card</h1>", "<p class=\"card\">Hello from the middle of the page.</p>"], "Card"),
   "hint": "In the .card rule write width: 300px; margin: 0 auto; border: 3px solid ...; padding: 10px;",
   "checks": [shows(".card", "width", "300px", "The card is 300 pixels wide", "Add <code>width: 300px;</code> to the <code>.card</code> rule."),
              rule(".card", "margin", contains="auto"),
              atleast(".card", "margin-left", 1, "The card is centred", "Use <code>margin: 0 auto;</code> to centre the card."),
              changed(".card", "border-top-style", "The card has a border", "Add a border, such as <code>border: 3px solid navy;</code>."),
              atleast(".card", "padding-top", 10, "The card has padding", "Add <code>padding: 10px;</code> or more."), VALID],
   "solution": page([".card {", "  width: 300px;", "  margin: 0 auto;", "  border: 3px solid navy;", "  padding: 10px;", "}"], ["<h1>My card</h1>", "<p class=\"card\">Hello from the middle of the page.</p>"], "Card")},
 ]})

# ---------- Lesson 4: Width and height ----------
lessons.append({"id": "width-and-height", "title": "Width, Height and max-width",
 "summary": "Set the size of a box in pixels or percent, see how padding and border add to the width, and use max-width so a box can shrink on a phone.",
 "steps": [
  {"type": "learn", "title": "Setting a size",
   "html": "<p>A block tag, such as a paragraph or a div, is as wide as the page unless you say otherwise. The <strong>width</strong> and <strong>height</strong> properties set the size of the box.</p><!--term-->"
           "<p>Usually you set only the width. Leave the height alone, and the box grows to fit its content. If you set a height that is too small, the text spills out of the box.</p>"
           "<p>Remember that <code>width</code> sets the <strong>content</strong> only. The padding and the border are added on top.</p>",
   "terms": [T["width and height"]],
   "code": page([".box {", "  width: 250px;", "  border: 3px solid navy;", "  background-color: lightcyan;", "}"],
                ["<h1>Sizes</h1>", "<p class=\"box\">This box is 250 pixels wide.</p>"], "Sizes"),
   "after": "<ul><li>Try it. The box is much narrower than the page.</li><li>Change <code>250px</code> to <code>400px</code> and press Run.</li><li>Add <code>height: 30px;</code> and press Run. The box gets a fixed height. Then make the height much smaller and watch what the text does.</li></ul>",
   "cheat": [{"code": "width: 250px;\nheight: 100px;", "say": "The size of the content area."}]},
  {"type": "quiz", "ask": "A box has <code>width: 200px;</code>, <code>padding: 20px;</code> and a border of <code>5px</code>. How wide is the whole box on the page?",
   "options": ["250px", "200px", "225px", "245px"], "answer": 0,
   "explain": "The content is 200px. Padding adds 20px on each side, so 40px. The border adds 5px on each side, so 10px. 200 + 40 + 10 = 250px."},
  {"type": "learn", "title": "Sizes in percent",
   "html": "<p>A size does not have to be in pixels. A <strong>percentage</strong> is a share of the space around the box, so <code>width: 50%;</code> makes the box half as wide as the space it sits in.</p><!--term-->"
           "<p>A percentage changes when the window changes size. Make the window narrower and the box shrinks with it. A pixel size never changes.</p>",
   "terms": [T["Percentage size"]],
   "code": page([".half {", "  width: 50%;", "  border: 3px solid teal;", "  background-color: honeydew;", "}", ".full {", "  width: 100%;", "  border: 3px solid teal;", "  background-color: honeydew;", "}"],
                ["<p class=\"half\">Half the width</p>", "<p class=\"full\">All of the width</p>"], "Percent"),
   "after": "<ul><li>Try it. The first box is half as wide as the second.</li><li>Change <code>50%</code> to <code>25%</code> and press Run.</li><li>Press the Phone, Tablet and Desktop buttons above the preview. A percentage box changes size, and a pixel box stays the same.</li></ul>",
   "cheat": [{"code": "width: 50%;", "say": "Half of the space around the box."}]},
  {"type": "learn", "title": "A box that can shrink",
   "html": "<p>A box with <code>width: 600px;</code> is 600 pixels wide on every screen. On a small phone that is too wide, and the page needs sideways scrolling.</p>"
           "<p>The <strong>max-width</strong> property sets the <strong>widest</strong> a box may be. On a wide screen the box stops at that width. On a narrow screen it shrinks to fit. Look at the picture.</p><!--term-->",
   "terms": [T["max-width"]],
   "image": img("html2-width", ALT["width"]),
   "code": page([".wide {", "  width: 900px;", "  border: 3px solid crimson;", "}", ".fits {", "  max-width: 900px;", "  border: 3px solid green;", "}"],
                ["<p class=\"wide\">I am always 900 pixels wide.</p>", "<p class=\"fits\">I am at most 900 pixels wide.</p>"], "Max width"),
   "after": "<ul><li>Try it. If the preview is narrower than 900 pixels, the red box sticks out and the green box fits.</li><li>Press the Phone button above the preview. The red box is cut off. The green box shrinks.</li><li>For a page that works on a phone, <code>max-width</code> is usually better than <code>width</code>.</li></ul>",
   "cheat": [{"code": "max-width: 600px;", "say": "At most 600 pixels, and smaller if the screen is smaller."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows on a phone that is 360 pixels wide. Choose your answer, then run it to check.",
   "code": L("<style>", "  .box {", "    max-width: 500px;", "    border: 3px solid black;", "  }", "</style>", "<p class=\"box\">Hello</p>"),
   "options": ["The box shrinks to fit the phone, because 500px is only the largest it may be", "The box is exactly 500 pixels wide and runs off the screen", "The box is cut in half", "The box does not show"], "answer": 0,
   "explain": "max-width is a limit, not a fixed size. The box can be narrower than 500px but never wider."},
  {"type": "fill", "ask": "Complete the rule so the box is half as wide as the page, but never wider than 400 pixels.",
   "code": L(".box {", "  width: [[50%]];", "  [[max-width]]: [[400px]];", "}"),
   "extra": ["50", "min-width", "400"],
   "explain": "A percentage is a share of the space around the box. max-width sets the largest the box may be."},
  {"type": "code", "title": "Spot the bug: the box sticks out",
   "html": "<p>The box is 900 pixels wide, so it sticks out of a small screen. Change the rule so the box can be <strong>up to</strong> 900 pixels wide but can also shrink.</p>",
   "starter": page([".box {", "  width: 900px;", "  border: 3px solid navy;", "  background-color: lightcyan;", "}"], ["<p class=\"box\">A wide box</p>"], "Wide"),
   "hint": "Change width to max-width.",
   "checks": [rule(".box", "max-width", "900px"),
              lacks("(^|[^-])width\\s*:\\s*900px", "The fixed width of 900px is gone", "Take out <code>width: 900px;</code> and use <code>max-width: 900px;</code> instead."),
              atmost(".box", "width", 790, "The box fits in a narrow window", "The box is still wider than a small window. Use <code>max-width</code>."), VALID],
   "solution": page([".box {", "  max-width: 900px;", "  border: 3px solid navy;", "  background-color: lightcyan;", "}"], ["<p class=\"box\">A wide box</p>"], "Wide")},
  {"type": "code", "title": "Your turn: a message box",
   "html": "<p>Give the box a width of <strong>80%</strong> and a <code>max-width</code> of <strong>500px</strong>. Centre it with auto margins and add a border.</p>",
   "starter": page([".message {", "}"], ["<h1>Messages</h1>", "<p class=\"message\">The school trip is on Friday.</p>"], "Messages"),
   "hint": "Write width: 80%; max-width: 500px; margin: 0 auto; border: 3px solid ...;",
   "checks": [rule(".message", "width", "80%"), rule(".message", "max-width", "500px"), rule(".message", "margin", contains="auto"),
              atmost(".message", "width", 500, "The box is not wider than 500 pixels", "The box is wider than 500 pixels. Check the <code>max-width</code> rule."),
              changed(".message", "border-top-style", "The box has a border", "Add a border, such as <code>border: 3px solid navy;</code>."), VALID],
   "solution": page([".message {", "  width: 80%;", "  max-width: 500px;", "  margin: 0 auto;", "  border: 3px solid navy;", "}"], ["<h1>Messages</h1>", "<p class=\"message\">The school trip is on Friday.</p>"], "Messages")},
 ]})

# ---------- Lesson 5: The box model ----------
lessons.append({"id": "box-model", "title": "The Box Model and box-sizing",
 "summary": "See every tag as a box with four layers, work out the total width, and use box-sizing: border-box so the width you write is the width you get.",
 "steps": [
  {"type": "learn", "title": "Four layers",
   "html": "<p>You now know all four layers. Together they are called the <strong>box model</strong>. Every tag on a page is a box, and it is made of four layers. From the inside out, they are:</p>"
           "<ol><li><strong>Content</strong>: the words or the picture.</li><li><strong>Padding</strong>: empty space inside the border.</li><li><strong>Border</strong>: the line around the padding.</li><li><strong>Margin</strong>: empty space outside the border.</li></ol><!--term-->"
           "<p>Look at the picture. The same four layers are on every tag, even if some of them are zero.</p>",
   "terms": [T["Box model"]],
   "image": img("html2-box-model", ALT["boxmodel"]),
   "code": page([".box {", "  width: 200px;", "  padding: 20px;", "  border: 5px solid navy;", "  margin: 30px;", "  background-color: lightyellow;", "}"],
                ["<p class=\"box\">All four layers</p>"], "Box model"),
   "after": "<ul><li>Try it. The yellow area is the content and the padding. The navy line is the border. The white space around it is the margin.</li><li>Change <code>padding</code> to <code>5px</code> and press Run. Only the yellow area changes.</li><li>Change <code>margin</code> to <code>5px</code>. Only the space outside the border changes.</li></ul>",
   "cheat": [{"code": "/* inside to outside */\ncontent -> padding -> border -> margin", "say": "The four layers of a box."}]},
  {"type": "quiz", "ask": "Which is the correct order of the box layers, from the inside to the outside?",
   "options": ["Content, padding, border, margin", "Content, border, padding, margin", "Margin, border, padding, content", "Padding, content, margin, border"], "answer": 0,
   "explain": "The content is in the middle. The padding is around it, then the border, and the margin is the space outside the border."},
  {"type": "learn", "title": "The total width",
   "html": "<p>By default, <code>width</code> sets the content only. The padding and the border are <strong>added</strong> to it. So a box with <code>width: 300px</code>, <code>padding: 20px</code> and a <code>5px</code> border is really <strong>350px</strong> wide: 300 + 20 + 20 + 5 + 5.</p>"
           "<p>That is confusing. You write 300 and you get 350. If you add more padding later, the box gets wider again. Look at the picture.</p>",
   "image": img("html2-box-sizing", ALT["boxsizing"]),
   "code": page([".a {", "  width: 300px;", "  padding: 20px;", "  border: 5px solid navy;", "  background-color: lightcyan;", "}"],
                ["<p class=\"a\">Width 300, padding 20, border 5.</p>"], "Total width"),
   "after": "<ul><li>Try it. The box is 350 pixels wide, not 300.</li><li>Change the padding to <code>0</code> and press Run. The box gets narrower, because the padding no longer adds to the width.</li><li>The next step fixes this problem.</li></ul>",
   "cheat": [{"code": "300 + 20 + 20 + 5 + 5 = 350", "say": "Content, padding on both sides, border on both sides."}]},
  {"type": "learn", "title": "box-sizing: border-box",
   "html": "<p>The <strong>box-sizing</strong> property changes what <code>width</code> means. With <code>box-sizing: border-box;</code>, the width includes the padding and the border. The box stays exactly the size you write, and the content shrinks to make room.</p><!--term-->"
           "<p>Most web designers use <code>border-box</code> on every box, because the sums are much easier. The two boxes below have the same width, padding and border. Only <code>box-sizing</code> is different.</p>",
   "terms": [T["box-sizing"]],
   "code": page([".a, .b {", "  width: 300px;", "  padding: 20px;", "  border: 5px solid navy;", "  background-color: lightcyan;", "}", ".b {", "  box-sizing: border-box;", "}"],
                ["<p class=\"a\">Box A: 350px wide</p>", "<p class=\"b\">Box B: 300px wide</p>"], "Box sizing"),
   "after": "<ul><li>Try it. Box B is narrower than box A, although both have <code>width: 300px;</code>.</li><li>Box B is exactly 300 pixels wide in total, with the padding and border inside.</li><li>Take the <code>box-sizing</code> rule away and press Run. The two boxes match again.</li></ul>",
   "cheat": [{"code": "box-sizing: border-box;", "say": "The width includes the padding and border."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict how wide the box is in total. Choose your answer, then run it to check.",
   "code": L("<style>", "  .box {", "    box-sizing: border-box;", "    width: 200px;", "    padding: 20px;", "    border: 5px solid black;", "  }", "</style>", "<p class=\"box\">Hello</p>"),
   "options": ["200px", "250px", "245px", "225px"], "answer": 0,
   "explain": "With border-box, the width already includes the padding and the border. The content area is 200 - 40 - 10 = 150px, and the whole box is 200px."},
  {"type": "fill", "ask": "Complete the rule so the width includes the padding and border.",
   "code": L(".box {", "  [[box-sizing]]: [[border-box]];", "  width: 300px;", "}"),
   "extra": ["content-box", "box-size", "border"],
   "explain": "The property is box-sizing. The value border-box makes the width include the padding and the border."},
  {"type": "code", "title": "Spot the bug: the box is too wide",
   "html": "<p>The box should be exactly <strong>300 pixels wide</strong> in total, but it is wider because of the padding and the border. Add one line to the rule so the width includes them.</p>",
   "starter": page([".box {", "  width: 300px;", "  padding: 20px;", "  border: 5px solid navy;", "}"], ["<p class=\"box\">Exactly 300 pixels</p>"], "Exact"),
   "hint": "Add box-sizing: border-box; to the .box rule.",
   "checks": [shows(".box", "box-sizing", "border-box", "The width includes the padding and border", "Add <code>box-sizing: border-box;</code> to the <code>.box</code> rule."),
              shows(".box", "width", "300px", "The box is 300 pixels wide in total", "Keep <code>width: 300px;</code>."),
              atleast(".box", "padding-top", 20, "The padding is still there", "Keep the padding."), VALID],
   "solution": page([".box {", "  box-sizing: border-box;", "  width: 300px;", "  padding: 20px;", "  border: 5px solid navy;", "}"], ["<p class=\"box\">Exactly 300 pixels</p>"], "Exact")},
  {"type": "code", "title": "Your turn: a button box",
   "html": "<p>Make a box that is exactly <strong>200 pixels wide</strong> in total. Give it at least <strong>10 pixels of padding</strong>, a <strong>border</strong>, and a <strong>margin</strong> of at least 10 pixels. Use <code>border-box</code>.</p>",
   "starter": page([".btn {", "}"], ["<p class=\"btn\">Click me</p>"], "Button"),
   "hint": "Write box-sizing: border-box; width: 200px; padding: 10px; border: 2px solid ...; margin: 10px;",
   "checks": [shows(".btn", "box-sizing", "border-box", "The box uses border-box", "Add <code>box-sizing: border-box;</code>."),
              shows(".btn", "width", "200px", "The box is 200 pixels wide", "Add <code>width: 200px;</code>."),
              atleast(".btn", "padding-top", 10, "At least 10 pixels of padding", "Add <code>padding: 10px;</code> or more."),
              changed(".btn", "border-top-style", "The box has a border", "Add a border, such as <code>border: 2px solid navy;</code>."),
              atleast(".btn", "margin-top", 10, "At least 10 pixels of margin", "Add <code>margin: 10px;</code> or more."), VALID],
   "solution": page([".btn {", "  box-sizing: border-box;", "  width: 200px;", "  padding: 10px;", "  border: 2px solid navy;", "  margin: 10px;", "}"], ["<p class=\"btn\">Click me</p>"], "Button")},
 ]})

# ---------- Lesson 6: Quiz and project ----------
lessons.append({"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
 "summary": "Check what you know about the box model, then build a centred poster box.",
 "certificate": False,
 "steps": [
  {"type": "learn", "title": "Section 4 review",
   "html": "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a poster box.</li></ol><p>Look at the picture to remember the four layers of a box.</p>",
   "image": img("html2-box-model", ALT["boxmodel"]),
   "remember": REM[6]},
  {"type": "quiz", "ask": "Which property adds empty space <strong>inside</strong> the border?",
   "options": ["padding", "margin", "border-radius", "max-width"], "answer": 0,
   "explain": "Padding is inside the border. Margin is outside the border."},
  {"type": "quiz", "ask": "True or false? The rule <code>border: 3px red;</code> draws a red border.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A border needs a style. Without one, the style is none and nothing shows. Write <code>border: 3px solid red;</code>."},
  {"type": "quiz", "ask": "Which rule centres a box that has a width?",
   "options": ["margin: 0 auto;", "padding: auto;", "text-align: box;", "border: center;"], "answer": 0,
   "explain": "Auto margins on the left and right share the empty space equally, so the box sits in the middle."},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": L("<style>", "  .box {", "    border: 4px solid black;", "    padding: 0 0 0 40px;", "    margin-left: 60px;", "  }", "</style>", "<p class=\"box\">Hello</p>"),
   "options": ["The box is moved to the right, and the word is far from the left border", "The box touches the left edge of the page and the word touches the border", "The word is far from every side of the border", "The box is centred"], "answer": 0,
   "explain": "The margin-left of 60px pushes the whole box away from the left edge. The padding-left of 40px puts space between the border and the word."},
  {"type": "quiz", "ask": "A box has <code>width: 100px;</code>, <code>padding: 10px;</code>, a <code>2px</code> border and the default box-sizing. How wide is the box in total?",
   "options": ["124px", "100px", "112px", "122px"], "answer": 0,
   "explain": "100 + 10 + 10 + 2 + 2 = 124px. With <code>box-sizing: border-box</code> it would be 100px."},
  {"type": "quiz", "ask": "Why is <code>max-width</code> often better than <code>width</code> for a page?",
   "options": ["The box can shrink on a small screen", "It makes the box load faster", "It adds a border", "It centres the box"], "answer": 0,
   "explain": "A width is fixed. A max-width is only a limit, so the box can be narrower on a phone."},
  {"type": "fill", "ask": "Complete the rule so the box is centred and has rounded corners.",
   "code": L(".box {", "  width: 300px;", "  margin: 0 [[auto]];", "  [[border-radius]]: [[10px]];", "}"),
   "extra": ["center", "round", "10"],
   "explain": "Auto margins centre a box that has a width. border-radius rounds the corners."},
  {"type": "fill", "ask": "Complete the rule so the width includes the padding and border.",
   "code": L(".box {", "  [[box-sizing]]: [[border-box]];", "  width: 250px;", "  padding: 15px[[;]]", "}"),
   "extra": ["content-box", "box-size", ":"],
   "explain": "box-sizing: border-box makes the width include the padding and border. Each declaration ends with a semicolon."},
  {"type": "code", "title": "Project: poster box", "project": True,
   "html": "<p>Turn this plain page into a <strong>poster</strong>. Put the heading and the two paragraphs inside a <code>div</code> with the class <code>poster</code>. Then write a <code>.poster</code> rule:</p>"
           "<ul><li>A <strong>border</strong> at least 3 pixels thick, with <strong>rounded corners</strong>.</li><li>At least <strong>15 pixels of padding</strong>.</li><li>A <strong>background colour</strong>.</li><li>A <code>max-width</code> of 500 pixels, and <strong>centred</strong> with auto margins.</li><li><code>box-sizing: border-box</code>.</li></ul>",
   "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Poster</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
               "    <h1>Science Fair</h1>", "    <p>Friday at two o'clock in the school hall.</p>", "    <p>Everyone is welcome.</p>", "  </body>", "</html>"],
   "hint": "Wrap the h1 and both paragraphs in <div class=\"poster\"> ... </div>. Write .poster { border: 4px solid ...; border-radius: 15px; padding: 20px; background-color: ...; max-width: 500px; margin: 0 auto; box-sizing: border-box; }",
   "checks": [NO_STYLE_ATTR,
              cnt("div.poster", "There is a div with the class poster", "Make a <code>div</code> with <code>class=\"poster\"</code>.", min=1),
              cnt("div.poster h1", "The heading is inside the poster", "Put the h1 inside the poster div.", min=1),
              cnt("div.poster p", "Both paragraphs are inside the poster", "Put both paragraphs inside the poster div.", min=2),
              atleast(".poster", "border-top-width", 3, "The border is at least 3 pixels thick", "Add a border, such as <code>border: 4px solid navy;</code>."),
              changed(".poster", "border-top-style", "The poster has a border style", "The border needs a style, such as <code>solid</code>."),
              atleast(".poster", "border-top-left-radius", 1, "The corners are rounded", "Add <code>border-radius</code>, such as <code>15px</code>."),
              atleast(".poster", "padding-top", 15, "At least 15 pixels of padding", "Add <code>padding: 20px;</code> or similar."),
              changed(".poster", "background-color", "The poster has a background colour", "Add a <code>background-color</code>."),
              rule(".poster", "max-width", "500px"),
              rule(".poster", "margin", contains="auto"),
              atleast(".poster", "margin-left", 1, "The poster is centred", "The poster is not centred yet. Use auto margins."),
              shows(".poster", "box-sizing", "border-box", "The poster uses border-box", "Add <code>box-sizing: border-box;</code>."),
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Poster</title>", "    <style>", "      .poster {", "        max-width: 500px;", "        margin: 0 auto;", "        box-sizing: border-box;",
                "        border: 4px solid darkblue;", "        border-radius: 15px;", "        padding: 20px;", "        background-color: lightcyan;", "      }", "    </style>", "  </head>", "  <body>",
                "    <div class=\"poster\">", "      <h1>Science Fair</h1>", "      <p>Friday at two o'clock in the school hall.</p>", "      <p>Everyone is welcome.</p>", "    </div>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)
if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-4.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-4.json", "a").write("\n")
    print("lessons", len(lessons))
