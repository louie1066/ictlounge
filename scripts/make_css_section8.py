"""Builds content/css-course/section-8.json (CSS Basic, Section 8 Simple Layout). Run: python3 scripts/make_css_section8.py
Diagrams come from scripts/make_css_diagrams.py (section_8). Notes: scripts/make_css_notes8.py reuses T8, ALT8, REM8.
Same data model, helpers and quiz spread as Section 7."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, img, rule, shows   # noqa: E402
from make_css_section2 import pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402
import make_css_section4 as s4   # noqa: E402
from make_css_section4 import predict, quiz, fill, task, learn, card   # noqa: E402
from make_css_section7 import r, terms, times   # noqa: E402

T8 = {c["word"]: c for c in [
    card("display", "Sets how an element sits on the page.", "display: block;", "display"),
    card("block", "Starts on a new line and fills the whole width.", "h1, p, div", "div"),
    card("inline", "Sits in a line of text and is only as wide as its content.", "a, span, strong", "span"),
    card("inline-block", "Sits in a line, but can have a width and height.", "display: inline-block;", "inline-block"),
    card("display: none", "Hides an element and takes away its space.", ".ad { display: none; }", "none"),
    card("Centring", "Putting something in the middle of the space around it.", "margin: 0 auto;", "auto"),
    card("display: flex", "Puts the children of a box side by side in a row.", ".row { display: flex; }", "display: flex"),
    card("Flex container", "The parent box that has display: flex.", '<div class="row">', 'class="row"'),
    card("Flex item", "Each child directly inside a flex container.", "<p>A</p><p>B</p>", "<p>A</p>"),
    card("gap", "The space between the items.", "gap: 20px;", "20px"),
    card("justify-content", "Places the items along the row.", "justify-content: center;", "justify-content"),
    card("space-between", "Puts the first and last items at the ends and shares the space between the items.", "justify-content: space-between;", "space-between"),
    card("align-items", "Lines the items up from top to bottom.", "align-items: center;", "align-items"),
    card("flex-wrap", "Lets items move to a new line when the row is full.", "flex-wrap: wrap;", "wrap"),
    card("position", "Chooses how an element is placed on the page.", "position: relative;", "position"),
    card("relative", "Moves an element from its normal place. Its old space stays.", "position: relative; top: 10px;", "relative"),
    card("absolute", "Places an element at an exact spot. It takes up no space.", "position: absolute; top: 0;", "absolute"),
    card("sticky", "Scrolls with the page, then sticks when it reaches a set place.", "position: sticky; top: 0;", "sticky"),
    card("Gallery", "A set of pictures shown together on a page.", '<div class="gallery">', "gallery"),
]}

REM8 = {
    1: ["An <code>inline</code> element ignores <code>width</code> and <code>height</code>. Use <code>inline-block</code> if you need them.",
        "<code>display: none</code> leaves no gap. The next element moves into the space."],
    2: ["Text: use <code>text-align: center</code>. A box: give it a width and use <code>margin: 0 auto</code>.",
        "A picture is inline, so add <code>display: block</code> before <code>margin: 0 auto</code> can centre it."],
    3: ["Write <code>display: flex</code> on the parent, not on the boxes inside it.",
        "<code>gap</code> only adds space between the items, not around the outside."],
    4: ["In a row, <code>justify-content</code> works from left to right and <code>align-items</code> works from top to bottom.",
        "To centre items from top to bottom, the container must be taller than the items."],
    5: ["Without <code>flex-wrap: wrap</code>, the items stay in one row and get squashed."],
    6: ["To put a badge on a picture, use <code>position: relative</code> on the parent and <code>position: absolute</code> on the badge.",
        "<code>sticky</code> needs a place to stick, such as <code>top: 0</code>."],
    7: ["Use flexbox for rows of boxes. Use <code>position</code> for small things that sit on top, such as a badge.",
        "Check your page at phone width as well as on a wide screen."],
}

ALT8 = {
    "display": "Four display values. With block, boxes A and B each fill a whole line. With inline, A and B sit in a line of text and are only as wide as their letters. With inline-block, A and B sit side by side and have a set width and height. With none, B is hidden and C moves up into its space.",
    "centre": "Three ways to centre. Text: text-align center puts the words in the middle of the line. A box: a width and margin 0 auto give equal space on the left and right. A picture: display block, then margin 0 auto.",
    "flex": "Before and after display: flex. Before, boxes A, B and C are under each other. After, the parent box is the flex container and A, B and C are flex items side by side, with a gap of 20 pixels between them.",
    "align": "justify-content places three boxes along the row: flex-start puts them on the left, center in the middle, flex-end on the right, and space-between spreads them from end to end. align-items works from top to bottom: flex-start at the top, center in the middle, flex-end at the bottom.",
    "wrap": "Six boxes in a flex row. With no wrap, all six are squashed into one thin row. With flex-wrap: wrap, A, B and C keep their width on the first line and D, E and F move to a second line.",
    "position": "Three position values. relative: a box moves right and down from its normal place, and its old space stays empty. absolute: a New badge sits in the top right corner of a picture. sticky: a menu stays at the top while the page scrolls under it.",
    "gallery": "A photo gallery at two widths. On a wide screen four photos sit in one row. On a phone they wrap into two rows of two. The first photo has a New badge in its corner.",
}

lessons = []


def lesson(lid, title, summary, *steps):
    lessons.append({"id": lid, "title": title, "summary": summary, "steps": list(steps)})


def auto(sel, label, fail):
    """Centred by auto margins: the checks draw the page 800px wide, so a centred box has wide equal margins."""
    return between(sel, "margin-left", 100, 395, label, fail)


SPREAD = ["justify-content:", "  space-between;"]

# ---------- Lesson 1: display ----------
PETS = ["<h2>Pets</h2>", "<span>Cat</span>", "<span>Dog</span>", "<p>Fish</p>"]
TINTS = r("h2, p", "background-color: gold;") + r("span", "background-color: skyblue;")
MENU = ['<a href="#">Home</a>', '<a href="#">Games</a>', '<p class="ad">Buy now!</p>', "<p>Welcome!</p>"]
LINK = ["padding: 10px;", "color: white;", "background-color: navy;"]
lesson("display-types", "Display Types",
  "Find out why some elements fill a line and others sit side by side, and how to change it.",
  learn("Block and inline",
        "<p>Every element has a <strong>display</strong> value. It decides how the element sits on the page.</p>"
        "<p>Headings and paragraphs are <strong>block</strong>. Links and spans are <strong>inline</strong>.</p>" + terms(3),
        PETS, TINTS,
        ["Try it. The gold elements are block. Each one fills a whole line.", "The blue elements are inline. They sit side by side and are only as wide as the word.",
         "Add <code>display: block;</code> to the span rule and press Run. Now each span fills a line too."],
        [("display: block;", "Starts on a new line and fills the width."), ("display: inline;", "Sits in a line of text.")],
        terms=[T8["display"], T8["block"], T8["inline"]], image=img("css-display-types", ALT8["display"])),
  learn("A mix of both",
        "<p><code>inline-block</code> elements sit side by side, like words. But you can also give them a <code>width</code> and a <code>height</code>.</p>" + terms(1) +
        "<p>It is useful for turning links into buttons.</p>",
        PETS, r("span", "display: inline-block;", "width: 100px;", "height: 50px;", "background-color: skyblue;"),
        ["Try it. Cat and Dog are the same size, side by side.", "Change <code>inline-block</code> to <code>inline</code> and press Run. The width and height stop working."],
        [("display: inline-block;", "Side by side, with a width and height.")], terms=[T8["inline-block"]]),
  learn("Hide something",
        "<p><code>display: none</code> hides an element. The page looks as if the element is not there, but it is still in the HTML.</p>" + terms(1),
        PETS, TINTS + r("h2", "display: none;"),
        ["Try it. The heading is gone, and there is no gap.", "Delete the <code>display: none;</code> line and press Run. The heading comes back."],
        [("display: none;", "Hides the element and its space.")], terms=[T8["display: none"]], remember=REM8[1]),
  quiz("Which value lets elements sit side by side and have a width?", "inline-block", ["inline", "block", "none", "side", "width-block"],
       "inline ignores the width and block starts a new line. inline-block does both jobs."),
  quiz("You add <code>display: none</code> to a paragraph. What happens to its space?", ["The next element moves into it", "It goes, and the next element moves up"],
       ["It stays as an empty gap", "It turns white", "It gets twice as big", "It shows a grey box", "It moves to the bottom of the page"],
       "The element takes up no space at all."),
  predict(["<span>One</span>", "<span>Two</span>"], r("span", "display: block;", "margin: 5px;", "background-color: pink;"),
          "Two pink bars, one under the other", ["Two pink words side by side", "One pink bar with both words", "Nothing, because both are hidden", "Two pink squares side by side", "Two words with no colour"],
          "display: block makes each span start on a new line and fill the width."),
  fill("Complete the rules: links that look like buttons, and a hidden note.",
       ["a {", "  [[display]]: [[inline-block]];", "  width: 120px;", "}", ".note {", "  display: [[none]];", "}"], ["position", "inline", "hidden"],
       "inline-block lets the links have a width. none hides the note."),
  task("Spot the bug: the width does nothing",
       "<p>Both words should be <code>120px</code> wide and still sit side by side. The width does not work. Fix the <code>display</code> value.</p>",
       PETS, r("span", "display: inline;", "width: 120px;", "background-color: skyblue;"), r("span", "display: inline-block;", "width: 120px;", "background-color: skyblue;"),
       "An inline element ignores width.",
       [times(shows("span", "display", "inline-block", "Both words are inline-block", "Change <code>inline</code> to <code>inline-block</code>."), 2),
        times(shows("span", "width", "120px", "Both words are 120px wide", "Keep <code>width: 120px;</code> in the span rule."), 2)]),
  task("Your turn: tidy the menu",
       "<p>Make this page better:</p><ul><li><code>a</code>: show the links as <code>inline-block</code> with a <strong>width</strong> of <code>80px</code> or more</li><li><code>.ad</code>: hide the advert</li></ul>",
       MENU, r("a", *LINK), r("a", *LINK, "display: inline-block;", "width: 100px;") + r(".ad", "display: none;"),
       "Add two lines to the a rule, then start a new rule: .ad { }.",
       [times(shows("a", "display", "inline-block", "The links are inline-block", "Add <code>display: inline-block;</code> to the <code>a</code> rule."), 2),
        times(between("a", "width", 80, 400, "Each link is 80px wide or more", "Add <code>width: 100px;</code> to the <code>a</code> rule."), 2),
        shows(".ad", "display", "none", "The advert is hidden", "Add <code>display: none;</code> to an <code>.ad</code> rule.")]))

# ---------- Lesson 2: centring ----------
SIGN = ["<h1>Library</h1>", '<p class="box">Open today</p>']
TREE = ["<h1>My Tree</h1>", '<img src="tree.png"', '  alt="A green tree">']
POSTER = ["<h1>Rocket Day</h1>", '<img src="rocket.png"', '  alt="A rocket">', '<p class="box">Friday 2pm</p>']
GOLD = "background-color: gold;"
lesson("centring-things", "Centring Things",
  "Put text, boxes and pictures in the middle of the page.",
  learn("Text and boxes",
        "<p>There are two ways to put things in the middle. The right one depends on <strong>what</strong> you are centring.</p>" + terms(1) +
        "<ul><li><strong>Text</strong> inside an element: <code>text-align: center</code></li><li><strong>A box</strong>: give it a <code>width</code>, then use <code>margin: 0 auto</code></li></ul>",
        SIGN, r("h1", "text-align: center;") + r(".box", "width: 150px;", "margin: 0 auto;", GOLD),
        ["Try it. The heading text and the gold box are both in the middle.", "The words in the gold box are still on the left. Add <code>text-align: center;</code> to <code>.box</code> and press Run.",
         "Delete the <code>width</code> line and press Run. Now the box fills the whole width."],
        [("text-align: center;", "Centres the text inside an element."), ("margin: 0 auto;", "Centres a box that has a width.")],
        terms=[T8["Centring"]], image=img("css-centring-ways", ALT8["centre"])),
  learn("Pictures",
        "<p>A picture is an inline element, so <code>margin: 0 auto</code> does not move it. Change it to a block first.</p>",
        TREE, r("h1", "text-align: center;") + r("img", "display: block;", "width: 120px;", "margin: 0 auto;"),
        ["Try it. The tree is in the middle.", "Delete the <code>display: block;</code> line and press Run. The tree jumps to the left."],
        [("img { display: block; margin: 0 auto; }", "Centres a picture.")], remember=REM8[2]),
  quiz("Which line puts the words of a heading in the middle?", "text-align: center;", ["margin: center;", "align: middle;", "display: center;", "text-align: middle;", "font-align: center;"],
       "text-align moves the text inside an element."),
  quiz("Why does a box need a width before <code>margin: 0 auto</code> can centre it?", ["Without one, it fills the whole line", "Without one, it is already full width"],
       ["Without one, it is hidden", "Without one, it has no colour", "Without one, the text is too big", "Without one, it turns inline", "Without one, the page stops loading"],
       "A block fills the whole width, so there is no spare space to share."),
  predict(['<p class="a">Hello</p>'], r(".a", "width: 200px;", "margin: 0 auto;", "background-color: pink;"),
          "The pink box is in the middle, with Hello on its left side",
          ["The box and the word are both in the middle", "The pink box is on the left of the page", "The pink box fills the whole width", "Only the word is in the middle of the page", "The pink box is on the right of the page"],
          "margin: 0 auto moves the box. The text inside it needs text-align."),
  fill("Complete the rule: a picture in the middle.",
       ["img {", "  display: [[block]];", "  [[margin]]: 0 [[auto]];", "}"], ["inline", "padding", "center"], "Make the picture a block, then let auto share the space."),
  task("Spot the bug: stuck on the left",
       "<p>The gold box should be in the middle, but it stays on the left. Fix the <code>margin</code> value.</p>",
       SIGN, r(".box", "width: 150px;", "margin: auto 0;", GOLD), r(".box", "width: 150px;", "margin: 0 auto;", GOLD),
       "The first value is top and bottom. The second is left and right.",
       [auto(".box", "The gold box is in the middle", "Swap the two values: <code>margin: 0 auto;</code>.")]),
  task("Your turn: a centred poster",
       "<p>Put all three parts in the middle:</p><ul><li><code>h1</code>: centre the text</li><li><code>img</code>: centre the picture</li><li><code>.box</code>: centre the box <strong>and</strong> the text inside it</li></ul>",
       POSTER, r("img", "width: 120px;") + r(".box", "width: 200px;", GOLD),
       r("h1", "text-align: center;") + r("img", "width: 120px;", "display: block;", "margin: 0 auto;") + r(".box", "width: 200px;", GOLD, "margin: 0 auto;", "text-align: center;"),
       "Text needs text-align. The picture and the box need margin: 0 auto.",
       [shows("h1", "text-align", "center", "The heading text is in the middle", "Add <code>text-align: center;</code> to an <code>h1</code> rule."),
        shows("img", "display", "block", "The picture is a block", "Add <code>display: block;</code> to the <code>img</code> rule."),
        auto("img", "The picture is in the middle", "Add <code>margin: 0 auto;</code> to the <code>img</code> rule."),
        auto(".box", "The box is in the middle", "Add <code>margin: 0 auto;</code> to the <code>.box</code> rule."),
        shows(".box", "text-align", "center", "The text in the box is in the middle", "Add <code>text-align: center;</code> to the <code>.box</code> rule.")]))

# ---------- Lesson 3: flexbox ----------
ROW = ['<div class="row">', "  <p>A</p>", "  <p>B</p>", "  <p>C</p>", "</div>"]
P = r("p", "padding: 20px;", "border: 1px solid;", GOLD)   # the border shows where each box ends
TEAM = ['<div class="team">', "  <p>Ann</p>", "  <p>Ben</p>", "  <p>Cal</p>", "</div>"]
lesson("a-row-of-boxes", "A Row of Boxes",
  "Put boxes side by side with flexbox, and add space between them.",
  learn("Side by side",
        "<p>Paragraphs and divs are block elements, so they sit under each other. <strong>Flexbox</strong> puts them in a row.</p>"
        "<p>Write <code>display: flex</code> on the <strong>parent</strong>. Its children line up side by side.</p>" + terms(3),
        ROW, r(".row", "display: flex;") + P,
        ["Try it. A, B and C are in a row.", "Delete the <code>display: flex;</code> line and press Run. The boxes go back under each other."],
        [(".row { display: flex; }", "Puts the children of .row in a row.")],
        terms=[T8["display: flex"], T8["Flex container"], T8["Flex item"]], image=img("css-flex-row", ALT8["flex"])),
  learn("Space between the boxes",
        "<p><code>gap</code> adds the same space between all the items. Write it on the parent too.</p>" + terms(1),
        ROW, r(".row", "display: flex;", "gap: 20px;", "background-color: silver;") + P,
        ["Try it. There are 20px between the boxes.", "Look at the grey parent. There is no gap before A.", "Change <code>20px</code> to <code>60px</code> and press Run."],
        [("gap: 20px;", "20px between the flex items.")], terms=[T8["gap"]], remember=REM8[3]),
  quiz("You want three cards in a row. Where does <code>display: flex</code> go?", ["On the box around the cards", "On the parent of the cards"],
       ["On every card", "On the first card", "On the text in the cards", "On the last card", "On the html tag only"],
       "display: flex goes on the parent. The cards become flex items."),
  quiz("A row has four items and <code>gap: 10px</code>. How much gap space is there in total?", "30px", ["40px", "10px", "50px", "20px", "4px"],
       "Four items have three gaps between them. 3 x 10px is 30px."),
  predict(ROW, r("p", "display: flex;", GOLD), "A, B and C are under each other",
          ["A, B and C are side by side", "Only A shows", "A and B are side by side, with C below", "The letters are hidden", "C comes first in a row"],
          "display: flex is on the paragraphs, not on their parent, so the paragraphs do not make a row."),
  fill("Complete the rule: a row of photos with 15px between them.",
       [".photos {", "  [[display]]: [[flex]];", "  [[gap]]: 15px;", "}"], ["row", "margin", "inline"], "display: flex makes the row and gap adds the space."),
  task("Spot the bug: not in a row",
       "<p>A, B and C should be side by side. The <code>display</code> line is in the wrong rule. Move it.</p>",
       ROW, r(".row", "gap: 10px;") + r("p", "display: flex;", "padding: 20px;", "border: 1px solid;", GOLD), r(".row", "display: flex;", "gap: 10px;") + P,
       "Flex goes on the parent.",
       [shows(".row", "display", "flex", "The parent (.row) is a flex container", "Move <code>display: flex;</code> to the <code>.row</code> rule.")]),
  task("Your turn: a team row",
       "<p>Put the team in a row:</p><ul><li><code>.team</code>: a flex row with a <strong>gap</strong> of <code>10px</code> or more</li><li><code>p</code>: a <strong>background-color</strong> and some <strong>padding</strong></li></ul>",
       TEAM, [""], r(".team", "display: flex;", "gap: 20px;") + r("p", "padding: 20px;", "background-color: skyblue;"),
       "You need two rules: .team { } and p { }.",
       [shows(".team", "display", "flex", "The team is in a row", "Add <code>display: flex;</code> to a <code>.team</code> rule."),
        between(".team", "column-gap", 10, 200, "The gap is 10px or more", "Add <code>gap: 20px;</code> to the <code>.team</code> rule."),
        rule("p", "background-color", label="Each name has a background colour"),
        times(between(".team p", "padding-left", 1, 200, "Each name has padding", "Add <code>padding: 20px;</code> to the <code>p</code> rule."), 3)]))

# ---------- Lesson 4: justify-content and align-items ----------
BAR = ["display: flex;", "background-color: silver;"]
TOP = ['<div class="top">', "  <h2>Zoo</h2>", "  <button>Join</button>", "</div>"]
lesson("lining-up-boxes", "Lining Up Boxes",
  "Choose where the boxes sit in a row, from left to right and from top to bottom.",
  learn("Left to right",
        "<p>A flex row often has spare space. <code>justify-content</code> decides where the items go along the row.</p>"
        "<ul><li><code>flex-start</code>: at the start (this is normal)</li><li><code>center</code>: in the middle</li><li><code>flex-end</code>: at the end</li><li><code>space-between</code>: spread from end to end</li></ul>" + terms(2),
        ROW, r(".row", *BAR, "justify-content: center;") + P,
        ["Try it. The boxes are in the middle of the grey bar.", "Change <code>center</code> to <code>flex-end</code> and press Run.", "Change it to <code>space-between</code> and press Run. A and C go to the ends."],
        [("justify-content: center;", "Puts the items in the middle of the row."), ("justify-content: space-between;", "Spreads the items from end to end.")],
        terms=[T8["justify-content"], T8["space-between"]], image=img("css-flex-align", ALT8["align"])),
  learn("Top to bottom",
        "<p><code>align-items</code> lines the items up from top to bottom. It uses <code>flex-start</code>, <code>center</code> and <code>flex-end</code> too.</p>" + terms(1) +
        "<p>If you do not set it, the items stretch to the height of the row.</p>",
        ROW, r(".row", *BAR, "height: 200px;", "align-items: center;") + P,
        ["Try it. The boxes are half way down the grey bar.", "Delete the <code>align-items</code> line and press Run. The boxes stretch and look taller.",
         "Put it back and add <code>justify-content: center;</code>. Now the boxes are in the exact middle."],
        [("align-items: center;", "Half way between the top and the bottom.")], terms=[T8["align-items"]], remember=REM8[4]),
  quiz("Which value puts the first and last items at the two ends of the row?", "space-between", ["center", "flex-end", "flex-start", "stretch", "space-ends"],
       "space-between shares all the spare space between the items."),
  quiz("What does <code>align-items: flex-end</code> do in a row?", ["Moves the items to the bottom", "Puts the items at the bottom"],
       ["Moves the items to the right", "Hides the last item", "Moves the items to the top", "Makes the items wider", "Puts the last item first"],
       "In a row, align-items works from top to bottom, so the end is the bottom."),
  predict(ROW, r(".row", *BAR, "justify-content: flex-end;") + r("p", "padding: 10px;"), "A, B and C are together on the right",
          ["A, B and C are together on the left", "A, B and C are in the middle", "A is on the left and C is on the right", "C, B and A are under each other", "A, B and C are at the bottom of the page"],
          "flex-end moves the whole group to the end of the row. The order stays the same."),
  fill("Complete the rule: one box in the exact middle.",
       [".hero {", "  display: flex;", "  height: 200px;", "  [[justify-content]]: center;", "  [[align-items]]: [[center]];", "}"], ["text-align", "middle", "gap"],
       "One property works from left to right and the other from top to bottom."),
  task("Spot the bug: wrong direction",
       "<p>The boxes should be in the middle from <strong>left to right</strong>. They are still on the left. Change the property.</p>",
       ROW, r(".row", *BAR, "align-items: center;") + P, r(".row", *BAR, "justify-content: center;") + P,
       "align-items works from top to bottom. Which property works from left to right?",
       [shows(".row", "justify-content", "center", "The boxes are in the middle from left to right", "Use <code>justify-content: center;</code> in the <code>.row</code> rule.")]),
  task("Your turn: a page header",
       "<p>Finish the top of this website. In the <code>.top</code> rule:</p><ul><li>make a flex row</li><li>put the name at one end and the button at the <strong>other end</strong></li><li>line them up in the <strong>middle</strong> from top to bottom</li></ul>",
       TOP, r(".top", "padding: 10px;", GOLD), r(".top", "padding: 10px;", GOLD, "display: flex;", *SPREAD, "align-items: center;"),
       "You need display, justify-content and align-items.",
       [shows(".top", "display", "flex", "The header is a flex row", "Add <code>display: flex;</code> to the <code>.top</code> rule."),
        shows(".top", "justify-content", "space-between", "The name and the button are at the two ends", "Add <code>justify-content: space-between;</code> to the <code>.top</code> rule."),
        shows(".top", "align-items", "center", "They line up in the middle from top to bottom", "Add <code>align-items: center;</code> to the <code>.top</code> rule.")]))

# ---------- Lesson 5: flex-wrap ----------
SIX = ['<div class="row">'] + [f"  <p>{x}</p>" for x in "ABCDEF"] + ["</div>"]
WIDE = r("p", "width: 120px;", "margin: 0;", GOLD)   # two on each line in a narrow preview, so wrapping is easy to see
FOUR = ['<div class="row">'] + [f"  <p>{x}</p>" for x in "ABCD"] + ["</div>"]
lesson("boxes-that-wrap", "Boxes that Wrap",
  "Let boxes move to a new line, so your page works on a phone.",
  learn("When the row is full",
        "<p>A flex row keeps all its items on <strong>one</strong> line. If there are too many, they get squashed.</p>"
        "<p><code>flex-wrap: wrap</code> lets the items keep their width. The ones that do not fit move to a new line.</p>" + terms(1),
        SIX, r(".row", "display: flex;", "gap: 10px;", "flex-wrap: wrap;") + WIDE,
        ["Try it. Each box is 120px wide, and some boxes are on a new line.", "Delete the <code>flex-wrap</code> line and press Run. All six boxes are squashed into one row."],
        [("flex-wrap: wrap;", "Items move to a new line when the row is full.")],
        terms=[T8["flex-wrap"]], image=img("css-flex-wrap", ALT8["wrap"])),
  learn("Test it like a phone",
        "<p>A phone screen is narrow, so wrapping is very useful there. Use the <strong>Phone</strong>, <strong>Tablet</strong> and <strong>Desktop</strong> buttons above the preview to test your page.</p>"
        "<p>The <code>gap</code> works between the lines too, not only from left to right.</p>",
        SIX, r(".row", "display: flex;", "gap: 20px;", "flex-wrap: wrap;") + r("p", "width: 140px;", "margin: 0;", GOLD),
        ["Try it. Press <strong>Phone</strong>, then <strong>Tablet</strong>. Count the boxes on each line.", "You write the CSS once and it works on every screen."],
        [("gap: 20px;", "Space between the items and between the lines.")], remember=REM8[5]),
  quiz("A flex row has ten wide boxes and no <code>flex-wrap</code>. What happens on a phone?", ["The boxes get squashed", "They squash into one row"],
       ["The boxes move to new lines", "The last boxes are deleted", "The boxes go under each other", "The text gets smaller", "The page does not load"],
       "Without wrap, all the items stay on one line."),
  quiz("Which rule lets items move to a new line?", ".row { flex-wrap: wrap; }", [".row { wrap: flex; }", ".row { flex-wrap: yes; }", ".row { flex: new-line; }", ".row { gap: wrap; }", ".row { display: wrap; }"],
       "The property is flex-wrap and the value is wrap."),
  predict(FOUR, r(".row", "display: flex;", "flex-wrap: wrap;", "gap: 10px;", "width: 220px;") + r("p", "width: 100px;", "margin: 0;", GOLD),
          "A and B on the first line, C and D on the second", ["All four boxes on one line", "Each box on its own line", "A, B and C on the first line, D on the second", "Only A and B, with C and D hidden", "D and C on the first line, B and A on the second"],
          "The row is 220px wide, so two boxes of 100px and one gap fit on each line."),
  fill("Complete the rule: cards that wrap on a phone.",
       [".cards {", "  display: [[flex]];", "  [[flex-wrap]]: [[wrap]];", "  gap: 10px;", "}"], ["block", "new-line", "text-wrap"], "Start with display: flex, then let the items wrap."),
  task("Spot the bug: no row at all",
       "<p>The boxes should sit side by side and wrap, but each one is on its own line. One line is missing from the <code>.row</code> rule.</p>",
       SIX, r(".row", "flex-wrap: wrap;", "gap: 10px;") + WIDE, r(".row", "display: flex;", "flex-wrap: wrap;", "gap: 10px;") + WIDE,
       "flex-wrap only works in a flex container.",
       [shows(".row", "display", "flex", "The .row box is a flex container", "Add <code>display: flex;</code> to the <code>.row</code> rule."),
        shows(".row", "flex-wrap", "wrap", "The boxes can wrap", "Keep <code>flex-wrap: wrap;</code> in the <code>.row</code> rule.")]),
  task("Your turn: cards for every screen",
       "<p>Make six cards that work on every screen:</p><ul><li><code>.row</code>: a flex row that <strong>wraps</strong>, with a <strong>gap</strong> of <code>10px</code> or more</li><li><code>p</code>: a <strong>width</strong> from <code>100px</code> to <code>200px</code></li></ul>"
       "<p>Run it, then test it with the Phone button.</p>",
       SIX, r("p", "padding: 10px;", GOLD), r(".row", "display: flex;", "flex-wrap: wrap;", "gap: 10px;") + r("p", "padding: 10px;", GOLD, "width: 140px;"),
       "The .row rule needs three lines. The p rule needs a width.",
       [shows(".row", "display", "flex", "The cards are in a row", "Add <code>display: flex;</code> to a <code>.row</code> rule."),
        shows(".row", "flex-wrap", "wrap", "The cards wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.row</code> rule."),
        between(".row", "column-gap", 10, 200, "The gap is 10px or more", "Add <code>gap: 10px;</code> to the <code>.row</code> rule."),
        times(between("p", "width", 100, 200, "Each card is 100px to 200px wide", "Add <code>width: 140px;</code> to the <code>p</code> rule."), 6)]))

# ---------- Lesson 6: position ----------
ABC = ["<p>A</p>", '<p class="b">B</p>', "<p>C</p>"]
PHOTO = ['<div class="photo">', '  <img src="sunset.jpg"', '    alt="A sunset">', "  <span>New</span>", "</div>"]
TAG = ["padding: 5px;", "color: white;", "background-color: crimson;"]
PIN = ["position: absolute;", "top: 10px;", "right: 10px;"]
SHOT = r("img", "width: 200px;")
LONG = ["<nav>Menu</nav>", "<h2>Our trip</h2>"] + [f'<p class="tall">Day {n}</p>' for n in range(1, 6)]
TALL = r(".tall", "height: 100px;")
NAV = ["padding: 10px;", GOLD]


def place(sides, label, fail):
    """The span rule sets one of two sides, such as top or bottom, to a number."""
    return pattern("(^|[\\s}])span\\s*\\{([^}]*;)?\\s*(" + sides + ")\\s*:\\s*-?\\d", label, fail)


lesson("position-and-badges", "Position and Badges",
  "Move an element, put a badge on a picture, and make a menu that stays on the screen.",
  learn("Move from the normal place",
        "<p><code>position: relative</code> lets you move an element. Use <code>top</code>, <code>right</code>, <code>bottom</code> or <code>left</code> to say how far.</p>"
        "<p><code>top: 20px</code> means 20px <strong>away from</strong> the top, so the element moves down.</p>" + terms(2),
        ABC, r(".b", "position: relative;", "top: 20px;", "left: 40px;", "width: 80px;", GOLD),
        ["Try it. B moves down and to the right.", "A and C do not move. The old space of B is still there.", "Change <code>20px</code> to <code>-20px</code> and press Run. B moves up."],
        [("position: relative;", "Moves from the normal place, with top and left.")],
        terms=[T8["position"], T8["relative"]], image=img("css-position-types", ALT8["position"])),
  learn("A badge on a picture",
        "<p><code>position: absolute</code> puts an element at an exact spot, on top of other things.</p>" + terms(1) +
        "<p>The spot is measured from the nearest parent that has a <code>position</code>. So give the parent <code>position: relative</code>.</p>",
        PHOTO, r(".photo", "position: relative;", "width: 200px;") + SHOT + r("span", *PIN, *TAG),
        ["Try it. The badge is in the top right corner of the picture.", "Change <code>right</code> to <code>left</code> and press Run.", "Delete <code>position: relative;</code> and press Run. The badge now uses the whole page, not the picture."],
        [("position: absolute; top: 0; right: 0;", "The top right corner of the parent.")], terms=[T8["absolute"]]),
  learn("A menu that stays",
        "<p>A <code>sticky</code> element scrolls with the page. When it reaches the place you set, it stays there.</p>" + terms(1),
        LONG, r("nav", "position: sticky;", "top: 0;", *NAV) + TALL,
        ["Try it. Scroll down inside the preview. The menu stays at the top.", "Delete <code>top: 0;</code> and press Run. Now the menu scrolls away."],
        [("position: sticky; top: 0;", "Stays at the top when you scroll.")], terms=[T8["sticky"]], remember=REM8[6]),
  quiz("Which value keeps a menu on the screen while the page scrolls?", "sticky", ["relative", "inline", "flex", "scroll", "center"],
       "sticky scrolls first, then stays when it reaches the place you set."),
  quiz("A badge should sit in the corner of a card. What does the card need?", "position: relative", ["position: absolute", "position: sticky", "display: none", "text-align: center", "display: inline"],
       "The card is the parent. With position: relative, the badge is measured from the card."),
  predict(ABC, r(".b", "position: absolute;", "top: 0;", "right: 0;"), "B is in the top right corner and C moves up",
          ["B is in the top right corner and leaves a gap", "B is hidden and C moves up", "A, B and C are on the right", "B stays between A and C", "B is in the bottom right corner"],
          "An absolute element takes up no space, so C moves into the old place of B."),
  fill("Complete the rules: a badge in the corner of a card.",
       [".card {", "  position: [[relative]];", "}", ".badge {", "  position: [[absolute]];", "  [[top]]: 0;", "  right: 0;", "}"], ["sticky", "flex", "margin"],
       "relative goes on the parent and absolute goes on the badge."),
  task("Spot the bug: the menu scrolls away",
       "<p>The menu should stay at the top when you scroll down in the preview. One line is missing from the <code>nav</code> rule.</p>",
       LONG, r("nav", "position: sticky;", *NAV) + TALL, r("nav", "position: sticky;", "top: 0;", *NAV) + TALL,
       "Sticky needs to know where to stick.",
       [shows("nav", "position", "sticky", "The menu is sticky", "Keep <code>position: sticky;</code> in the <code>nav</code> rule."),
        between("nav", "top", 0, 50, "The menu has a place to stick", "Add <code>top: 0;</code> to the <code>nav</code> rule.")]),
  task("Your turn: add the badge",
       "<p>Put the word New in a corner of the picture. You choose the corner.</p><ul><li><code>.photo</code>: <code>position: relative</code></li><li><code>span</code>: <code>position: absolute</code></li>"
       "<li><code>span</code>: <code>top</code> or <code>bottom</code>, and <code>left</code> or <code>right</code></li></ul>",
       PHOTO, r(".photo", "width: 200px;") + SHOT + r("span", *TAG),
       r(".photo", "width: 200px;", "position: relative;") + SHOT + r("span", *TAG, *PIN),
       "The parent is relative and the badge is absolute.",
       [shows(".photo", "position", "relative", "The photo box is relative", "Add <code>position: relative;</code> to the <code>.photo</code> rule."),
        shows("span", "position", "absolute", "The badge is absolute", "Add <code>position: absolute;</code> to the <code>span</code> rule."),
        place("top|bottom", "The badge has a top or bottom", "Add <code>top: 10px;</code> to the <code>span</code> rule."),
        place("left|right", "The badge has a left or right", "Add <code>right: 10px;</code> to the <code>span</code> rule.")]))

# ---------- Lesson 7: quiz and project ----------


def photo(name, alt, *more):
    return ['  <div class="photo">', f'    <img src="{name}"', f'      alt="{alt}">', *more, "  </div>"]


SHOW = (["<h1>My Photos</h1>", '<div class="gallery">'] + photo("sunset.jpg", "A sunset", "    <span>New</span>") + photo("robot.png", "A robot")
        + photo("tree.png", "A tree") + photo("rocket.png", "A rocket") + ["</div>"])
CROP = r("img", "display: block;", "width: 140px;", "height: 140px;", "object-fit: cover;")
BADGE = ["padding: 5px 10px;", "background-color: gold;"]
lesson("section-8-quiz-and-project", "Section 8 Quiz and Project",
  "Check what you know about layout, then build a photo gallery.",
  {"type": "learn", "title": "Section 8 review",
   "html": "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a photo gallery.</li></ol>"
           "<p>Your gallery will use most of this section: centring, a flex row, wrapping and a badge.</p><!--term-->",
   "terms": [T8["Gallery"]], "image": img("css-photo-gallery", ALT8["gallery"]), "remember": REM8[7]},
  quiz("Which of these is an inline element?", "span", ["h1", "p", "div", "h2"], "span and a are inline. Headings, paragraphs and divs are block."),
  quiz("True or false? <code>display: flex</code> goes on each box in the row.", "False", ["True"], "It goes on the parent of the boxes."),
  quiz("Which line centres a box that is 300px wide?", "margin: 0 auto;", ["text-align: center;", "margin: auto 0;", "padding: 0 auto;", "align: center;", "position: center;"],
       "auto shares the spare space on the left and right."),
  quiz("Which property moves flex items up and down in a row?", "align-items", ["justify-content", "text-align", "gap", "flex-wrap", "line-up"],
       "align-items works from top to bottom. justify-content works from left to right."),
  quiz("The boxes in a row are too thin on a phone. Which line helps?", "flex-wrap: wrap;", ["display: none;", "gap: 0;", "position: sticky;", "justify-content: center;", "display: inline;"],
       "With wrap, the boxes keep their width and move to a new line."),
  predict(ROW, r(".row", "display: flex;", *SPREAD) + r("p", "width: 50px;", GOLD), "A on the left, B in the middle and C on the right",
          ["A, B and C together in the middle", "A, B and C under each other", "A, B and C together on the left", "C on the left, B in the middle and A on the right", "Three wide boxes that fill the row"],
          "space-between puts the first and last items at the ends and shares the space between."),
  fill("Complete the rule for a row of cards in the middle of the page.", [".cards {", "  display: [[flex]];", "  [[justify-content]]: center;", "  [[gap]]: 20px;", "}"], ["block", "align-items", "space"],
       "justify-content places the cards along the row and gap adds the space between them."),
  fill("Complete the rules: a sticky menu and a hidden advert.", ["nav {", "  position: [[sticky]];", "  [[top]]: 0;", "}", ".ad {", "  [[display]]: none;", "}"], ["absolute", "margin", "position"],
       "sticky needs a place to stick. display: none hides the advert."),
  task("Project: photo gallery",
       "<p>Turn this list of pictures into a gallery. The <code>img</code> rule is ready. In it, <code>object-fit: cover</code> stops the pictures from being stretched.</p><ul>"
       "<li><code>h1</code>: centre the text</li><li><code>.gallery</code>: a flex row that <strong>wraps</strong>, with a <strong>gap</strong> of <code>10px</code> or more</li>"
       "<li><code>.gallery</code>: put the photos in the <strong>middle</strong> with <code>justify-content</code></li>"
       "<li><code>.photo</code> and <code>span</code>: put the badge in a corner of the first photo</li></ul>"
       "<p>Test it with the Phone button.</p><p><strong>Extra challenge:</strong> make the photos grow a little when the mouse is over them.</p>",
       SHOW, CROP + r("span", *BADGE),
       r("h1", "text-align: center;") + r(".gallery", "display: flex;", "flex-wrap: wrap;", "justify-content: center;", "gap: 15px;") + r(".photo", "position: relative;") + CROP + r("span", *BADGE, *PIN),
       "Do one rule at a time: h1, then .gallery, then .photo, then span.",
       [shows("h1", "text-align", "center", "The heading is in the middle", "Add <code>text-align: center;</code> to an <code>h1</code> rule."),
        shows(".gallery", "display", "flex", "The photos are in a row", "Add <code>display: flex;</code> to a <code>.gallery</code> rule."),
        shows(".gallery", "flex-wrap", "wrap", "The photos wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.gallery</code> rule."),
        between(".gallery", "column-gap", 10, 200, "The gap is 10px or more", "Add <code>gap: 15px;</code> to the <code>.gallery</code> rule."),
        shows(".gallery", "justify-content", "center", "The photos are in the middle", "Add <code>justify-content: center;</code> to the <code>.gallery</code> rule."),
        shows(".photo", "position", "relative", "The photo boxes are relative", "Add <code>position: relative;</code> to a <code>.photo</code> rule."),
        shows("span", "position", "absolute", "The badge is absolute", "Add <code>position: absolute;</code> to the <code>span</code> rule."),
        place("top|bottom", "The badge has a top or bottom", "Add <code>top: 10px;</code> to the <code>span</code> rule."),
        place("left|right", "The badge has a left or right", "Add <code>right: 10px;</code> to the <code>span</code> rule."),
        easy("span", "The badge is easy to read (4.5:1)")], project=True))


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
            for t in s.get("terms", []):
                if t["mark"] not in t["eg"]:
                    print("MARK", t["word"])
    json.dump({"lessons": lessons}, open(CC / "section-8.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-8.json", "a").write("\n")
    print("lessons", len(lessons))
