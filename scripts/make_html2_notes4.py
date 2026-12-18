"""Builds content/html-course-2/notes-4.json (Section 4 notes; key word cards and alt text come from make_html2_section4.py).
Run: python3 scripts/make_html2_notes4.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section4 import T, ALT, C2, L, page   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-border": "border", "html2-padding": "padding", "html2-margin": "margin", "html2-width": "width",
                                                           "html2-box-model": "boxmodel", "html2-box-sizing": "boxsizing"}[name]]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


concepts = [
 {"id": "borders", "lesson": "borders", "title": "Borders",
  "intro": "<p>A <strong>border</strong> is a line around the edge of a box. You write it with the <code>border</code> property, and it has three parts: a <strong>width</strong>, a <strong>style</strong> and a <strong>colour</strong>. The style is the shape of the line: <code>solid</code>, <code>dashed</code>, <code>dotted</code> or <code>double</code>. If you leave the style out, the style is <code>none</code> and no border shows. The <strong>border-radius</strong> property rounds the corners.</p>",
  "terms": terms("border", "border-radius"),
  "steps": ["Choose the tag or the class that needs a border and write a rule for it.",
            "Write <code>border:</code> and then a width with a unit, such as <code>3px</code>.",
            "Choose a style: <code>solid</code>, <code>dashed</code>, <code>dotted</code> or <code>double</code>.",
            "Choose a colour, such as <code>navy</code>. The whole line is <code>border: 3px solid navy;</code>.",
            "For rounded corners add <code>border-radius</code> with a number, such as <code>12px</code>.",
            "Press Run. If you see no border, check that you wrote a style."],
  "images": [im("html2-border")],
  "example": {"title": "a name badge", "intro": "<p>Click <strong>Try it</strong>. Then change <code>solid</code> to <code>dashed</code> and press Run.</p>",
              "code": page([".badge {", "  border: 4px solid darkgreen;", "  border-radius: 12px;", "  background-color: honeydew;", "}"],
                           ["<h1>Name badges</h1>", "<p class=\"badge\">Hello, my name is Sam</p>"], "Badges"),
              "explain": ["The border is 4 pixels wide, solid and dark green.", "The corners are rounded by 12 pixels.", "The background colour fills the whole box, so the rounded corners show."]},
  "mistakes": [
    {"wrong": "border: 3px red;", "why": "There is no style, so the style is none and nothing shows.", "right": "border: 3px solid red;"},
    {"wrong": "border: 3 solid red;", "why": "A width needs a unit. Without px the border is not drawn.", "right": "border: 3px solid red;"},
    {"wrong": "boarder: 3px solid red;", "why": "The property is spelled border. A wrong name is ignored.", "right": "border: 3px solid red;"}],
  "practice": [
    {"level": "Easy", "title": "Frame the heading", "task": "<p>Give the h1 a 5 pixel solid border in any colour.</p>",
     "starter": page([""], ["<h1>My scrapbook</h1>", "<p>Photos from the summer.</p>"], "Scrapbook"),
     "solution": page(["h1 {", "  border: 5px solid purple;", "}"], ["<h1>My scrapbook</h1>", "<p>Photos from the summer.</p>"], "Scrapbook"),
     "explain": pts("A tag name works as a selector too.", "Width, style and colour are all in the one line.")},
    {"level": "Medium", "title": "Fix the missing border", "task": "<p>The box should have a dashed blue border, but nothing shows. Fix the rule.</p>",
     "starter": page([".box {", "  border: 2px blue;", "}"], ["<p class=\"box\">Look at my border.</p>"], "Box"),
     "solution": page([".box {", "  border: 2px dashed blue;", "}"], ["<p class=\"box\">Look at my border.</p>"], "Box"),
     "explain": pts("The style was missing.", "Any style would show a border: solid, dashed, dotted or double.")},
    {"level": "Challenge", "title": "A round button shape", "task": "<p>Give the paragraph a 3 pixel solid border, rounded corners of 30 pixels, and a background colour.</p>",
     "starter": page([".pill {", "}"], ["<p class=\"pill\">Press me</p>"], "Pill"),
     "solution": page([".pill {", "  border: 3px solid navy;", "  border-radius: 30px;", "  background-color: lightcyan;", "}"], ["<p class=\"pill\">Press me</p>"], "Pill"),
     "explain": pts("A big radius gives very round ends.", "The background colour follows the rounded shape.")}]},
 {"id": "padding-margin", "lesson": "padding", "title": "Padding and margin",
  "intro": "<p><strong>Padding</strong> is empty space <strong>inside</strong> the border, between the border and the content. The background colour fills it. <strong>Margin</strong> is empty space <strong>outside</strong> the border. It pushes other boxes away and has no colour. Both take <strong>four values</strong> that go clockwise from the top: top, right, bottom, left. You can centre a box that has a width with <code>margin: 0 auto;</code>.</p>",
  "terms": terms("padding", "Four values", "margin", "margin: auto"),
  "steps": ["Decide what the space is for. Room around the words inside a box is padding. Room between boxes is margin.",
            "Write <code>padding: 20px;</code> to give all four sides the same space.",
            "For different sides write four values: top, right, bottom, left. Or use <code>padding-left</code> and the others.",
            "Write <code>margin: 20px;</code> for space outside the border. It takes the same four values.",
            "To centre a box, give it a width and write <code>margin: 0 auto;</code>.",
            "Press Run and look at where the colour stops. The colour fills the padding but not the margin."],
  "images": [im("html2-padding"), im("html2-margin")],
  "example": {"title": "a centred notice", "intro": "<p>Click <strong>Try it</strong>. Then change the padding to <code>5px</code> and press Run. Then take away the width and press Run.</p>",
              "code": page([".notice {", "  width: 320px;", "  margin: 20px auto;", "  padding: 20px;", "  border: 3px solid darkred;", "  background-color: mistyrose;", "}"],
                           ["<p class=\"notice\">The gate closes at four o'clock.</p>"], "Notice"),
              "explain": ["The padding keeps the words away from the border. The pink colour fills it.", "The margin of 20px at the top and bottom, and auto on the left and right, centres the box.", "Without a width, the box fills the line and there is nothing to centre."]},
  "mistakes": [
    {"wrong": "padding: 20;", "why": "A number needs a unit. Without px the rule is ignored.", "right": "padding: 20px;"},
    {"wrong": ".box {\n  margin: 0 auto;\n}", "why": "There is no width, so the box already fills the line. Auto margins have nothing to share.", "right": ".box {\n  width: 300px;\n  margin: 0 auto;\n}"},
    {"wrong": "padding: 10px, 20px, 30px, 40px;", "why": "Do not put commas between the values. Use spaces.", "right": "padding: 10px 20px 30px 40px;"}],
  "practice": [
    {"level": "Easy", "title": "Room for the words", "task": "<p>The words touch the border. Add 15 pixels of padding.</p>",
     "starter": page([".tag {", "  border: 2px solid teal;", "  background-color: honeydew;", "}"], ["<p class=\"tag\">Recycle</p>"], "Tag"),
     "solution": page([".tag {", "  border: 2px solid teal;", "  background-color: honeydew;", "  padding: 15px;", "}"], ["<p class=\"tag\">Recycle</p>"], "Tag"),
     "explain": pts("Padding is inside the border.", "The green background grows with the padding.")},
    {"level": "Medium", "title": "Centre the card", "task": "<p>Give the card a width of 280 pixels and centre it on the page.</p>",
     "starter": page([".card {", "  border: 3px solid navy;", "  padding: 10px;", "}"], ["<p class=\"card\">I should be in the middle.</p>"], "Card"),
     "solution": page([".card {", "  width: 280px;", "  margin: 0 auto;", "  border: 3px solid navy;", "  padding: 10px;", "}"], ["<p class=\"card\">I should be in the middle.</p>"], "Card"),
     "explain": pts("A width gives auto margins something to share.", "The words inside the card stay on the left.")},
    {"level": "Challenge", "title": "Different on each side", "task": "<p>Give the box 5 pixels of padding at the top, 40 pixels on the left, and 5 pixels on the other two sides. Use four values.</p>",
     "starter": page([".box {", "  border: 3px solid purple;", "}"], ["<p class=\"box\">Indented text</p>"], "Indent"),
     "solution": page([".box {", "  border: 3px solid purple;", "  padding: 5px 5px 5px 40px;", "}"], ["<p class=\"box\">Indented text</p>"], "Indent"),
     "explain": pts("Clockwise: top 5px, right 5px, bottom 5px, left 40px.", "You could also write padding: 5px; and then padding-left: 40px;.")}]},
 {"id": "width-height", "lesson": "width-and-height", "title": "Width, height and max-width",
  "intro": "<p>The <strong>width</strong> and <strong>height</strong> properties set the size of the <strong>content</strong>. Padding and border are added on top. A size can be in pixels, which never change, or in <strong>percent</strong>, which is a share of the space around the box. Usually you set only the width and let the height grow with the content. <strong>max-width</strong> is the widest a box may be, so on a small screen the box can still shrink.</p>",
  "terms": terms("width and height", "Percentage size", "max-width"),
  "steps": ["Decide how wide the box should be. A fixed width is in pixels, such as <code>300px</code>.",
            "For a box that follows the window, use a percentage, such as <code>50%</code>.",
            "To stop a box getting too wide, add <code>max-width</code>, such as <code>600px</code>.",
            "Leave out the height. The box grows to fit its words.",
            "Remember that padding and border make the box wider than its width, unless you use border-box (see the next notes).",
            "Press Run, then press the Phone button above the preview to see the box on a small screen."],
  "images": [im("html2-width")],
  "example": {"title": "a page column", "intro": "<p>Click <strong>Try it</strong>. Press the Phone, Tablet and Desktop buttons above the preview and watch the box.</p>",
              "code": page([".column {", "  width: 90%;", "  max-width: 500px;", "  margin: 0 auto;", "  border: 3px solid navy;", "  padding: 10px;", "}"],
                           ["<h1>Column</h1>", "<p class=\"column\">This box is 90% of the window, but never wider than 500 pixels.</p>"], "Column"),
              "explain": ["On a phone the box is 90% of the window.", "On a big screen it stops growing at 500 pixels, plus its padding and border.", "The auto margins keep it in the middle."]},
  "mistakes": [
    {"wrong": "width: 300;", "why": "A width needs a unit, such as px or %.", "right": "width: 300px;"},
    {"wrong": "width: 700px;", "why": "A fixed width is too wide for a small phone. The page then needs sideways scrolling.", "right": "max-width: 700px;"},
    {"wrong": "height: 20px;\n\n<p class=\"box\">A long paragraph that needs several lines to fit.</p>", "why": "A height that is too small makes the text spill out of the box. Let the height grow with the content.", "right": "/* no height at all */\n\n<p class=\"box\">A long paragraph that needs several lines to fit.</p>"}],
  "practice": [
    {"level": "Easy", "title": "Half the page", "task": "<p>Make the box half as wide as the page.</p>",
     "starter": page([".box {", "  border: 3px solid teal;", "}"], ["<p class=\"box\">Half</p>"], "Half"),
     "solution": page([".box {", "  width: 50%;", "  border: 3px solid teal;", "}"], ["<p class=\"box\">Half</p>"], "Half"),
     "explain": pts("A percentage is a share of the space around the box.")},
    {"level": "Medium", "title": "Make it fit a phone", "task": "<p>The box is 800 pixels wide, so it will not fit on a phone. Change it so it can be up to 800 pixels wide but can also shrink.</p>",
     "starter": page([".box {", "  width: 800px;", "  border: 3px solid crimson;", "}"], ["<p class=\"box\">A wide box</p>"], "Wide"),
     "solution": page([".box {", "  max-width: 800px;", "  border: 3px solid crimson;", "}"], ["<p class=\"box\">A wide box</p>"], "Wide"),
     "explain": pts("max-width is a limit, not a fixed size.")},
    {"level": "Challenge", "title": "A centred column", "task": "<p>Make a column that is 90% wide, never wider than 450 pixels, and centred.</p>",
     "starter": page([".column {", "  border: 3px solid purple;", "}"], ["<p class=\"column\">My column</p>"], "Column"),
     "solution": page([".column {", "  width: 90%;", "  max-width: 450px;", "  margin: 0 auto;", "  border: 3px solid purple;", "}"], ["<p class=\"column\">My column</p>"], "Column"),
     "explain": pts("The width follows the window.", "The max-width stops it growing on a big screen.", "Auto margins centre it.")}]},
 {"id": "box-model", "lesson": "box-model", "title": "The box model and box-sizing",
  "intro": "<p>Every tag is a box made of four layers. From the inside out they are the <strong>content</strong>, the <strong>padding</strong>, the <strong>border</strong> and the <strong>margin</strong>. This is the <strong>box model</strong>. By default, <code>width</code> sets the content only, so padding and border make the box wider: 300 + 20 + 20 + 5 + 5 = 350 pixels. With <code>box-sizing: border-box;</code> the width includes the padding and border, so the box stays the size you write.</p>",
  "terms": terms("Box model", "box-sizing"),
  "steps": ["Picture the four layers: content, padding, border, margin.",
            "Write the size you want in <code>width</code>, for example <code>300px</code>.",
            "Add the padding and border you need.",
            "Work out the total width: with the default, add the padding and border to the width.",
            "Or write <code>box-sizing: border-box;</code>, and the total width is the width you wrote.",
            "Press Run and compare two boxes to see the difference."],
  "images": [im("html2-box-model"), im("html2-box-sizing")],
  "example": {"title": "two boxes, one difference", "intro": "<p>Click <strong>Try it</strong>. Both boxes have the same width, padding and border. Take the <code>box-sizing</code> line away and press Run.</p>",
              "code": page([".a, .b {", "  width: 240px;", "  padding: 20px;", "  border: 4px solid navy;", "  background-color: lightcyan;", "}", ".b {", "  box-sizing: border-box;", "}"],
                           ["<p class=\"a\">Box A is 288px wide.</p>", "<p class=\"b\">Box B is 240px wide.</p>"], "Sizing"),
              "explain": ["Box A: 240 + 20 + 20 + 4 + 4 = 288 pixels.", "Box B has border-box, so the 240 pixels include the padding and the border.", "Without the box-sizing line, the two boxes are the same size."]},
  "mistakes": [
    {"wrong": ".box {\n  width: 300px;\n  padding: 20px;\n}\n\n/* expecting 300px in total */", "why": "With the default, the box is 340 pixels wide in total, because the padding is added to the width.", "right": ".box {\n  box-sizing: border-box;\n  width: 300px;\n  padding: 20px;\n}"},
    {"wrong": "box-sizing: border;", "why": "The value is border-box, with the word box. A wrong value is ignored.", "right": "box-sizing: border-box;"},
    {"wrong": "margin-size: 20px;", "why": "There is no margin-size property. The property is margin.", "right": "margin: 20px;"}],
  "practice": [
    {"level": "Easy", "title": "Total width", "task": "<p>A box has width 200px, padding 10px and a 2px border, with the default box-sizing. Make it show the sum by writing the total in the paragraph: 200 + 10 + 10 + 2 + 2.</p>",
     "starter": page([".box {", "  width: 200px;", "  padding: 10px;", "  border: 2px solid black;", "}"], ["<p class=\"box\">The box is ___ pixels wide.</p>"], "Sum"),
     "solution": page([".box {", "  width: 200px;", "  padding: 10px;", "  border: 2px solid black;", "}"], ["<p class=\"box\">The box is 224 pixels wide.</p>"], "Sum"),
     "explain": pts("200 + 10 + 10 + 2 + 2 = 224.", "Padding and border are added on both sides.")},
    {"level": "Medium", "title": "Exactly 250", "task": "<p>Make the box exactly 250 pixels wide in total, with the padding and border inside.</p>",
     "starter": page([".box {", "  width: 250px;", "  padding: 15px;", "  border: 5px solid green;", "}"], ["<p class=\"box\">Exactly 250</p>"], "Exact"),
     "solution": page([".box {", "  box-sizing: border-box;", "  width: 250px;", "  padding: 15px;", "  border: 5px solid green;", "}"], ["<p class=\"box\">Exactly 250</p>"], "Exact"),
     "explain": pts("border-box puts the padding and border inside the width.")},
    {"level": "Challenge", "title": "A card with all four layers", "task": "<p>Build a card that is 300 pixels wide in total, with padding of 20px, a 3px border and a margin of 30px. Use border-box.</p>",
     "starter": page([".card {", "}"], ["<p class=\"card\">All four layers</p>"], "Card"),
     "solution": page([".card {", "  box-sizing: border-box;", "  width: 300px;", "  padding: 20px;", "  border: 3px solid navy;", "  margin: 30px;", "}"], ["<p class=\"card\">All four layers</p>"], "Card"),
     "explain": pts("The margin is outside the 300 pixels.", "The padding and border are inside it.")}]},
]
notes = {"title": "Section 4 Notes: The Box Model",
         "summary": "Detailed notes for Section 4 of HTML and CSS Advanced: borders and rounded corners, padding and margin, width, height and max-width, and the box model with box-sizing, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-4.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-4.json", "a").write("\n")
print("concepts", len(concepts))
