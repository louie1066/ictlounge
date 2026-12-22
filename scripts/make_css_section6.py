"""Builds content/css-course/section-6.json (CSS Basic, Section 6 Backgrounds). Run: python3 scripts/make_css_section6.py
Diagrams come from scripts/make_css_diagrams.py (section_6). Notes: scripts/make_css_notes6.py reuses T6, ALT6, REM6.
Same data model, helpers and quiz spread as Section 5 (see make_css_section4.py). Pictures are the course sample pictures
(images/html-course/samples), which the editor finds by their short name inside url()."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, img, rule, shows   # noqa: E402
from make_css_section2 import pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402
import make_css_section4 as s4   # noqa: E402
from make_css_section4 import quiz, predict, fill, task, learn, card   # noqa: E402

T6 = {c["word"]: c for c in [
    card("background-image", "Puts a picture behind the content of a box.", 'background-image: url("star.svg");', "background-image"),
    card("url()", "Holds the file name of the picture.", 'url("star.svg")', 'url("star.svg")'),
    card("background-repeat", "Chooses if a small picture is repeated to fill the box.", "background-repeat: no-repeat;", "no-repeat"),
    card("background-size", "Sets how big the background picture is.", "background-size: 80px;", "background-size"),
    card("cover", "Fills the whole box. Parts of the picture may be cut off.", "background-size: cover;", "cover"),
    card("contain", "Shows the whole picture. There may be gaps.", "background-size: contain;", "contain"),
    card("background-position", "Sets where the picture sits in the box.", "background-position: center;", "center"),
    card("Gradient", "A smooth change from one colour to another.", "linear-gradient(red, gold)", "gradient"),
    card("linear-gradient()", "A gradient that goes in a straight line.", "linear-gradient(blue, green)", "linear-gradient"),
    card("Direction", "Tells the gradient which way to go.", "linear-gradient(to right, red, blue)", "to right"),
    card("radial-gradient()", "A gradient that spreads out from the middle.", "radial-gradient(gold, red)", "radial-gradient"),
    card("Colour stop", "Where a colour sits in a gradient.", "radial-gradient(gold 30%, red)", "30%"),
    card("Overlay", "A see-through layer of colour between a picture and its text.", "rgba(0, 0, 0, 0.6)", "rgba(0, 0, 0, 0.6)"),
    card("Banner", "A wide box at the top of a page with a big message.", "Summer Fair, Saturday 10am", "Summer Fair"),
]}

REM6 = {
    1: ["The box needs a height or some content, or the picture does not show.",
        "The file name must match exactly, including capital letters.",
        "A background picture has no alt text, so use <code>&lt;img&gt;</code> for a picture that gives information."],
    2: ["A small background picture repeats unless you write <code>no-repeat</code>.",
        "<code>cover</code> fills the box and may cut off parts. <code>contain</code> shows the whole picture and may leave gaps."],
    3: ["A gradient goes in <code>background-image</code>, not <code>background-color</code>.",
        "With no direction, a linear gradient goes from top to bottom."],
    4: ["The first colour is in the middle and the last colour is at the edge.",
        "Write <code>circle</code> first to make the gradient perfectly round."],
    5: ["Put a dark overlay on the picture, then use white text.",
        "The first layer in the list is on top, so write the overlay before the picture.",
        "Set a <code>background-color</code> too, in case the picture does not load."],
    6: ["Check that the text is easy to read on every part of the picture."],
}

ALT6 = {
    "image": "A background picture. On the left, a box with only the word Hello. In the middle, a picture of a sun over hills. On the right, the word Hello with the picture behind it. The code is background-image: url and the file name.",
    "size": "Four boxes with the same picture. With no other rule a small picture repeats. With no-repeat it shows once. With cover it fills the box, and the top and bottom are cut off. With contain the whole picture shows, with gaps at the sides.",
    "linear": "Three linear gradients from red to gold. With no direction red is at the top and gold at the bottom. With to right red is on the left. With to bottom right red is in the top left corner.",
    "radial": "Three radial gradients from gold to red. In a wide box the shape is an oval. With circle it is perfectly round. With gold 50% the gold part in the middle is bigger.",
    "overlay": "Three layers: a sunset picture at the bottom, a see-through dark overlay on it and white text on top. Below, white text is hard to read on the bright picture and easy to read when the overlay is added.",
    "banner": "An event banner. The words Summer Fair and Saturday 10am are white on a darkened picture. Labels point to the overlay, the picture and the white text. Below is an information box with a pale yellow gradient.",
}

lessons = []


def lesson(lid, title, summary, *steps):
    lessons.append({"id": lid, "title": title, "summary": summary, "steps": list(steps)})


def terms(n):
    return "<!--term-->" * n


def pic(name):
    """background-image on two lines, so it fits a phone."""
    return ["  background-image:", f'    url("{name}");']


def grad(kind, *args):
    """A gradient on short lines: grad("linear", "to right", "red, gold")."""
    return ["  background-image:", f"    {kind}-gradient("] + [f"      {a}," for a in args[:-1]] + [f"      {args[-1]});"]


def has(sel, word, label, fail):
    """The browser really uses it: the computed background-image includes the word (a value with a mistake is thrown away)."""
    return {"type": "computed", "selector": sel, "prop": "background-image", "contains": word, "label": label, "fail": fail}


ONCE = ["  background-repeat:", "    no-repeat;"]
DARK = ["  background-image:", "    linear-gradient(", "      rgba(0, 0, 0, 0.6),", "      rgba(0, 0, 0, 0.6)),", '    url("sunset.jpg");']
OVERLAY = "linear-gradient\\(\\s*rgba\\(\\s*0\\s*,\\s*0\\s*,\\s*0\\s*,\\s*0?\\.[5-9]\\d*\\s*\\)[\\s\\S]*url\\("

# ---------- Lesson 1: background pictures ----------
STARS = ['<h1 class="a">Star Club</h1>']
EMPTY = ['<div class="a"></div>', "<p>My photo box</p>"]
lesson("background-pictures", "Background Pictures",
  "Put a picture behind the content of a box with background-image.",
  learn("A picture behind the text",
        "<p><code>background-image</code> puts a picture <strong>behind</strong> the content of a box. Write the file name inside <code>url()</code>.</p>" + terms(2) +
        "<p>This course has some pictures ready for you: <code>star.svg</code>, <code>sunset.jpg</code>, <code>robot.png</code>, <code>tree.png</code> and <code>rocket.png</code>.</p>",
        STARS, [".a {", "  height: 200px;"] + pic("star.svg") + ["}"],
        ["Try it. The stars are behind the words.", "Change <code>star.svg</code> to <code>robot.png</code> and press Run."],
        [('background-image: url("star.svg");', "Puts the picture behind the content.")],
        terms=[T6["background-image"], T6["url()"]], image=img("css-background-image", ALT6["image"])),
  learn("The box needs a size",
        "<p>A background picture does not make its box any bigger. An empty box has no height, so you see nothing. Give the box a <code>height</code>.</p>",
        EMPTY, [".a {", "  height: 150px;"] + pic("sunset.jpg") + ["}"],
        ["Try it. The empty box is 150px tall, so the picture shows.", "Delete the <code>height</code> line and press Run. The picture is gone."],
        [("height: 150px;", "Gives an empty box room to show its picture.")], remember=REM6[1]),
  quiz("Which declaration puts <code>tree.png</code> behind a box?", 'background-image: url("tree.png");',
       ['background-image: "tree.png";', 'background-color: url("tree.png");', 'image: url("tree.png");', 'background-image: src("tree.png");', 'picture: url("tree.png");'],
       "The property is background-image and the file name goes inside url()."),
  quiz("An empty <code>div</code> has a background picture, but you see nothing. Why?", ["The box has no height", "The box is 0px tall"],
       ["The picture is too big", "A div cannot have a picture", "The picture needs alt text", "The box needs a border", "Pictures only work on body"],
       "An empty box has no height. Give it a height and the picture shows."),
  predict(['<h2 class="a">Robots</h2>'], [".a {", "  color: red;", "  height: 150px;"] + pic("robot.png") + ["}"],
          "The word Robots on top of a robot picture",
          ["A robot picture under the word Robots", "A robot picture that hides the word", "Red robots and no word", "The word Robots only", "A robot beside the word Robots"],
          "A background is always behind the content, so the word stays on top."),
  fill("Complete the rule to put the rocket behind the box.",
       [".space {", "  height: 200px;", "  [[background]]-[[image]]:", '    [[url]]("rocket.png");', "}"], ["src", "picture", "color"],
       "background-image takes url() with the file name."),
  task("Spot the bug: no picture",
       "<p>The box should show a sunset, but it is empty. Fix the value.</p>",
       EMPTY, [".a {", "  height: 150px;", "  background-image:", '    "sunset.jpg";', "}"], [".a {", "  height: 150px;"] + pic("sunset.jpg") + ["}"],
       "The file name goes inside url( and ).",
       [has(".a", "sunset.jpg", "The box shows sunset.jpg", 'No picture yet. Write <code>url("sunset.jpg")</code>.')]),
  task("Your turn: a picture box",
       "<p>Make <code>.a</code> into a picture box:</p><ul><li>a <strong>height</strong> of at least <code>150px</code></li><li>a <strong>background-image</strong>: choose <code>sunset.jpg</code>, <code>star.svg</code>, <code>robot.png</code>, <code>tree.png</code> or <code>rocket.png</code></li></ul>",
       EMPTY, [""], [".a {", "  height: 200px;"] + pic("sunset.jpg") + ["}"],
       'Write height: 200px; and background-image: url("sunset.jpg");.',
       [between(".a", "height", 150, 1000, "The box is at least 150px tall", "Give <code>.a</code> a height of <code>150px</code> or more."),
        has(".a", "url(", "The box has a background picture", "Add <code>background-image</code> with <code>url()</code> to <code>.a</code>."),
        pattern("url\\(\\s*[\"']?(sunset\\.jpg|star\\.svg|robot\\.png|tree\\.png|rocket\\.png)", "The file name is one from the list", "Copy the file name exactly, such as <code>sunset.jpg</code>.")]))

# ---------- Lesson 2: repeat, size and position ----------
BOX = ['<div class="a"></div>']
FRAME = [".a {", "  height: 200px;", "  border: 3px solid navy;"]
SMALL = "  background-size: 60px;"
lesson("repeat-size-and-position", "Repeat, Size and Position",
  "Stop a picture repeating, make it fit the box and choose where it sits.",
  learn("Repeat and size",
        "<p>A small picture is repeated like tiles until the box is full. <code>background-size</code> sets how wide each picture is.</p>"
        "<p>To show it <strong>once</strong>, use <code>background-repeat: no-repeat</code>.</p>" + terms(2),
        BOX, FRAME + pic("star.svg") + [SMALL, "}"],
        ["Try it. Small stars fill the box.", "Add <code>background-repeat: no-repeat;</code> and press Run. Now there is one star."],
        [("background-size: 60px;", "Makes the picture 60px wide."), ("background-repeat: no-repeat;", "Shows the picture once.")],
        terms=[T6["background-repeat"], T6["background-size"]], image=img("css-background-size", ALT6["size"])),
  learn("Fill the box or show it all",
        "<p>Two words fit a big picture to any box:</p>" + terms(2) +
        "<p><code>cover</code> is best for photos behind text. <code>contain</code> is best when you must see the whole picture.</p>",
        BOX, FRAME + pic("sunset.jpg") + ONCE + ["  background-size: cover;", "}"],
        ["Try it. The photo fills the box.", "Change <code>cover</code> to <code>contain</code> and press Run. The whole photo shows, with a gap."],
        [("background-size: cover;", "Fills the box. May cut off parts."), ("background-size: contain;", "Shows it all. May leave gaps.")],
        terms=[T6["cover"], T6["contain"]]),
  learn("Choose the place",
        "<p><code>background-position</code> sets where the picture sits. Use words such as <code>center</code>, <code>top</code>, <code>right</code> or <code>bottom right</code>.</p>" + terms(1) +
        "<p>With no position, the picture starts in the top left corner.</p>",
        BOX, FRAME + pic("star.svg") + [SMALL] + ONCE + ["  background-position: center;", "}"],
        ["Try it. The star is in the middle.", "Change <code>center</code> to <code>bottom right</code> and press Run."],
        [("background-position: center;", "Puts the picture in the middle.")],
        terms=[T6["background-position"]], remember=REM6[2]),
  quiz("Which value fills the whole box, even if parts are cut off?", "cover", ["contain", "center", "no-repeat", "100px", "repeat"],
       "cover fills the box. contain shows the whole picture."),
  quiz("What happens to a small background picture if you do not write <code>background-repeat</code>?", ["It is repeated to fill the box", "It repeats across the box"],
       ["It shows once in the middle", "It is stretched to fill the box", "It does not show", "It shows once at the bottom", "It makes the box smaller"],
       "Repeating is what the browser does unless you write no-repeat."),
  predict(BOX, FRAME + pic("star.svg") + [SMALL] + ONCE + ["  background-position: right;", "}"],
          "One small star at the right side",
          ["Small stars all over the box", "One small star at the left side", "A line of stars at the right side", "One big star that fills the box", "An empty box"],
          "no-repeat gives one star, and right moves it to the right side."),
  fill("Complete the rule: one photo that fills the box, centred.",
       [".photo {", "  background-size: [[cover]];", "  background-repeat:", "    [[no-repeat]];", "  background-position:", "    [[center]];", "}"], ["contain", "middle", "once"],
       "cover fills the box. The word for the middle is center."),
  task("Spot the bug: too many stars",
       "<p>There should be only <strong>one</strong> star, but the box is full of them. Fix the value.</p>",
       BOX, FRAME + pic("star.svg") + [SMALL, "  background-repeat: none;", "}"], FRAME + pic("star.svg") + [SMALL] + ONCE + ["}"],
       "The value is two words joined with a hyphen.",
       [shows(".a", "background-repeat", "no-repeat", "The star shows once", "The star still repeats. Write <code>no-repeat</code>.")]),
  task("Your turn: a photo frame",
       "<p>The photo is too big, so you see only one corner of it. Fix the frame:</p><ul><li><strong>background-size</strong>: fill the whole box</li><li><strong>background-position</strong>: the middle</li></ul>",
       BOX, FRAME + pic("sunset.jpg") + ["}"], FRAME + pic("sunset.jpg") + ["  background-size: cover;", "  background-position: center;", "}"],
       "Add background-size: cover; and background-position: center;.",
       [shows(".a", "background-size", "cover", "The photo fills the box", "Use <code>background-size: cover;</code>."),
        shows(".a", "background-position", "center", "The photo is centred", "Use <code>background-position: center;</code>."),
        has(".a", "sunset.jpg", "The box still shows sunset.jpg", "Keep the <code>background-image</code> line.")]))

# ---------- Lesson 3: linear gradients ----------
SKY = ['<h1 class="a">Sunrise</h1>']
TALL = [".a {", "  height: 200px;"]
lesson("colour-gradients", "Colour Gradients",
  "Blend colours in a straight line with linear-gradient.",
  learn("Blend two colours",
        "<p>A <strong>gradient</strong> changes smoothly from one colour to another. The browser draws it, so you do not need a picture file.</p>" + terms(2) +
        "<p>It goes in <code>background-image</code>, just like a picture.</p>",
        SKY, TALL + grad("linear", "orange, yellow") + ["}"],
        ["Try it. Orange at the top changes to yellow at the bottom.", "Add a third colour: <code>orange, yellow, pink</code>. Press Run."],
        [("linear-gradient(red, gold)", "background-image: red at the top, gold at the bottom.")],
        terms=[T6["Gradient"], T6["linear-gradient()"]], image=img("css-linear-gradient", ALT6["linear"])),
  learn("Change the direction",
        "<p>Write the <strong>direction</strong> first, then a comma, then the colours.</p>" + terms(1) +
        "<p>Try <code>to right</code>, <code>to top</code> or <code>to bottom right</code>. You can also use an angle, such as <code>45deg</code>.</p>",
        SKY, TALL + grad("linear", "to right", "orange, yellow") + ["}"],
        ["Try it. The colours now go from left to right.", "Change <code>to right</code> to <code>45deg</code> and press Run."],
        [("linear-gradient(to right, red, gold)", "background-image: red on the left, gold on the right.")],
        terms=[T6["Direction"]], remember=REM6[3]),
  quiz("Which property do you use for a gradient?", "background-image", ["background-color", "color", "gradient", "background-size", "border-image-color"],
       "The browser draws a gradient as a picture, so it goes in background-image."),
  quiz("In <code>linear-gradient(blue, white)</code>, where is blue?", "At the top", ["At the bottom", "On the left", "On the right", "In the middle", "In every corner"],
       "With no direction, a linear gradient goes from top to bottom."),
  predict(BOX, TALL + grad("linear", "to right", "black, white") + ["}"],
          "Black on the left, fading to white on the right",
          ["Black at the top, fading to white at the bottom", "White on the left, fading to black on the right", "Half black and half white with a sharp line", "A plain grey box", "Black in the middle, white at the edges"],
          "to right starts with the first colour on the left."),
  fill("Complete the rule: green on the left, aqua on the right.",
       [".sea {", "  background-[[image]]:", "    [[linear-gradient]](", "      [[to right]],", "      green, aqua);", "}"], ["color", "to left", "gradient-line"],
       "The direction comes first, then the colours."),
  task("Spot the bug: no gradient",
       "<p>The box should change from pink to purple, but it has no colour at all. Fix the property.</p>",
       BOX, TALL + ["  background-color:", "    linear-gradient(", "      pink, purple);", "}"], TALL + grad("linear", "pink, purple") + ["}"],
       "A gradient is a picture, not a colour.",
       [has(".a", "linear-gradient", "The box shows a gradient", "No gradient yet. Use <code>background-image</code>.")]),
  task("Your turn: a sky",
       "<p>Paint a sky on <code>.a</code>:</p><ul><li>a <strong>linear-gradient</strong> with two or more colours</li><li>the direction <code>to top</code> or <code>to right</code></li></ul>",
       SKY, TALL + ["}"], TALL + grad("linear", "to top", "gold, skyblue") + ["}"],
       "Try background-image: linear-gradient(to top, gold, skyblue);.",
       [has(".a", "linear-gradient", "The box shows a linear gradient", "Add <code>background-image</code> with <code>linear-gradient()</code>. Check the commas and brackets."),
        pattern("linear-gradient\\(\\s*to\\s+(top|right)\\s*,", "The direction is to top or to right", "Write <code>to top,</code> or <code>to right,</code> before the colours.")]))

# ---------- Lesson 4: radial gradients ----------
SUN = ['<div class="a"></div>', "<p>Sunny today</p>"]
lesson("round-gradients", "Round Gradients",
  "Spread colours out from the middle with radial-gradient.",
  learn("From the middle",
        "<p><code>radial-gradient</code> starts in the <strong>middle</strong> of the box and spreads out to the edges.</p>" + terms(1),
        SUN, TALL + grad("radial", "yellow, orange") + ["}"],
        ["Try it. Yellow is in the middle and orange is at the edges.", "Swap the two colours and press Run."],
        [("radial-gradient(gold, red)", "background-image: gold in the middle, red at the edge.")],
        terms=[T6["radial-gradient()"]], image=img("css-radial-gradient", ALT6["radial"])),
  learn("Circles and colour stops",
        "<p>In a wide box the shape is an oval. Write <code>circle</code> first to make it round.</p>"
        "<p>A percentage after a colour is a <strong>colour stop</strong>. <code>yellow 30%</code> keeps the middle yellow, and the change starts 30% of the way out.</p>" + terms(1),
        SUN, TALL + grad("radial", "circle", "yellow 30%, skyblue") + ["}"],
        ["Try it. It looks like a sun in the sky.", "Change <code>skyblue</code> to <code>skyblue 40%</code> and press Run. The edge gets sharper."],
        [("radial-gradient(circle, gold, red)", "background-image: a perfectly round gradient."), ("yellow 30%", "The colour stop: yellow up to 30%.")],
        terms=[T6["Colour stop"]], remember=REM6[4]),
  quiz("In <code>radial-gradient(white, blue)</code>, where is white?", "In the middle", ["At the edges", "At the top", "On the left", "At the bottom", "In one corner"],
       "The first colour is in the middle of a radial gradient."),
  quiz("Which word makes a radial gradient perfectly round?", "circle", ["round", "ball", "ring", "oval", "radius"],
       "Write circle first, then a comma, then the colours."),
  predict(BOX, TALL + grad("radial", "circle", "red 30%, white 30%") + ["}"],
          "A red circle with a sharp edge on white",
          ["A red circle that fades slowly to white", "A white circle on red", "Red at the top and white below", "A red square on white", "A plain pink box"],
          "Both colours stop at 30%, so there is no room to blend. The edge is sharp."),
  fill("Complete the rule: a round gradient with a big gold middle.",
       [".sun {", "  background-image:", "    [[radial]]-gradient(", "      [[circle]],", "      gold [[60%]], red);", "}"], ["linear", "round", "60px-wide"],
       "radial-gradient spreads from the middle, and circle makes it round."),
  task("Spot the bug: missing sun",
       "<p>There should be a round sun in the sky, but the box is empty. Fix the value.</p>",
       SUN, TALL + ["  background-image:", "    radial-gradient(", "      circle", "      yellow, skyblue);", "}"], TALL + grad("radial", "circle", "yellow, skyblue") + ["}"],
       "Look at the end of the circle line. Something is missing.",
       [has(".a", "radial-gradient", "The box shows a radial gradient", "No gradient yet. Put a comma after <code>circle</code>.")]),
  task("Your turn: a spotlight",
       "<p>Make a spotlight on <code>.a</code>:</p><ul><li>a <strong>radial-gradient</strong></li><li>the word <code>circle</code></li><li>a light colour with a <strong>colour stop</strong>, such as <code>white 20%</code>, then a dark colour</li></ul>",
       SUN, TALL + ["}"], TALL + grad("radial", "circle", "white 20%, black") + ["}"],
       "Try background-image: radial-gradient(circle, white 20%, black);.",
       [has(".a", "radial-gradient", "The box shows a radial gradient", "Add <code>background-image</code> with <code>radial-gradient()</code>. Check the commas and brackets."),
        pattern("radial-gradient\\(\\s*circle\\b", "The gradient is a circle", "Write <code>circle,</code> before the colours."),
        pattern("radial-gradient\\([^;}]*\\d%", "A colour has a colour stop", "Add a percentage after the first colour, such as <code>20%</code>.")]))

# ---------- Lesson 5: text on a picture ----------
HERO = ['<div class="hero">', "  <h1>Beach Day</h1>", "</div>"]
ROOM = [".hero {", "  color: white;", "  text-align: center;", "  padding: 40px;"]
COVER = ["  background-size: cover;", "  background-position: center;"]   # the sun is behind the heading, so the text is hard to read without an overlay
lesson("text-on-a-picture", "Text on a Picture",
  "Keep text easy to read on a picture with a dark overlay and a safe background colour.",
  learn("Add a dark layer",
        "<p>Photos have light and dark parts, so text on them can be hard to read. Put a see-through dark layer between the picture and the text.</p>" + terms(1) +
        "<p>Use a gradient with the <strong>same</strong> colour twice. Then add a comma and the picture. The first layer in the list is on top.</p>",
        HERO, ROOM + DARK + COVER + ["}"],
        ["Try it. The white heading is easy to read.", "Change both <code>0.6</code> to <code>0</code> and press Run. The text is hard to read on the bright sun."],
        [("rgba(0, 0, 0, 0.6)", "Black that you can see through, for an overlay.")],
        terms=[T6["Overlay"]], image=img("css-text-on-picture", ALT6["overlay"])),
  learn("A safe colour",
        "<p>Sometimes a picture does not load. White text on a white page is then <strong>invisible</strong>.</p>"
        "<p>Add a dark <code>background-color</code> as well. The picture covers it, so you only see the colour if the picture is missing.</p>",
        HERO, ROOM + ["  background-color: navy;"] + pic("sunset.jpg") + COVER + ["}"],
        ["Try it. You see the picture.", "Change <code>sunset.jpg</code> to <code>oops.jpg</code> and press Run. The box is navy, so you can still read the text."],
        [("background-color: navy;", "Shows if the picture does not load.")], remember=REM6[5]),
  quiz("What does a dark overlay do?", ["It makes white text easier to read", "It helps white text stand out"],
       ["It makes the picture load faster", "It makes the picture bigger", "It hides the text", "It adds a shadow to the box", "It makes the text darker"],
       "The dark layer makes the whole picture darker, so white text stands out."),
  quiz("The overlay and the picture are in one list. Which one do you write first?", "The overlay", ["The picture", "The text", "The background colour", "It does not matter"],
       "The first layer is on top. The overlay must be on top of the picture."),
  predict(HERO, ROOM + ["  background-color: green;"] + pic("missing.jpg") + ["}"],
          "White text on a green box",
          ["White text on a white page", "Green text on a white page", "A picture with white text", "Nothing at all", "Black text on a green box"],
          "There is no picture called missing.jpg, so the background colour shows."),
  fill("Complete the list: a dark overlay on top of a picture.",
       [".top {", "  background-image:", "    linear-gradient(", "      [[rgba]](0, 0, 0, [[0.5]]),", "      rgba(0, 0, 0, 0.5)),", '    [[url]]("tree.png");', "}"], ["rgb", "5", "src"],
       "rgba has a fourth number for how solid the colour is, from 0 to 1."),
  task("Spot the bug: the hidden overlay",
       "<p>The overlay is there, but the picture is still bright. The two layers are in the wrong order. Fix the list.</p>",
       HERO, ROOM + ["  background-image:", '    url("sunset.jpg"),', "    linear-gradient(", "      rgba(0, 0, 0, 0.6),", "      rgba(0, 0, 0, 0.6));"] + COVER + ["}"],
       ROOM + DARK + COVER + ["}"],
       "Write the gradient first, then a comma, then url(\"sunset.jpg\").",
       [has(".hero", "sunset.jpg", "The box still shows sunset.jpg", 'Keep <code>url("sunset.jpg")</code> in the list. Check the commas and brackets.'),
        pattern(OVERLAY, "The overlay comes before the picture", "Move the <code>linear-gradient(...)</code> above the <code>url(...)</code>, with a comma between them.")]),
  task("Your turn: readable text",
       "<p>The heading is hard to read. Fix <code>.hero</code>:</p><ul><li>white text</li><li>a black <strong>overlay</strong> of <code>0.5</code> or more, before the picture</li><li>a dark <strong>background-color</strong></li></ul>",
       HERO, [".hero {", "  text-align: center;", "  padding: 40px;"] + pic("sunset.jpg") + COVER + ["}"],
       [".hero {", "  text-align: center;", "  padding: 40px;", "  color: white;", "  background-color: navy;"] + DARK + COVER + ["}"],
       "Put linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), before url(\"sunset.jpg\").",
       [shows(".hero h1", "color", "white", "The heading is white", "Add <code>color: white;</code> to <code>.hero</code>."),
        has(".hero", "sunset.jpg", "The box still shows sunset.jpg", 'Keep <code>url("sunset.jpg")</code> in the list. Check the commas and brackets.'),
        pattern(OVERLAY, "A black overlay of 0.5 or more comes before the picture", "Write <code>linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)),</code> before the <code>url()</code>."),
        rule(".hero", "background-color"),
        easy(".hero h1", "The text is easy to read on the background-color (4.5:1)")]))

# ---------- Lesson 6: quiz and project ----------
FAIR = ['<div class="banner">', "  <h1>Summer Fair</h1>", "  <p>Saturday 10am</p>", "</div>", '<div class="info">', "  <p>Games and food</p>", "</div>"]
BASE = ["body {", "  font-family:", "    Arial, sans-serif;", "  text-align: center;", "}", ".banner, .info {", "  padding: 30px;", "}"]
lesson("section-6-quiz-and-project", "Section 6 Quiz and Project",
  "Check what you know about backgrounds, then build an event banner.",
  {"type": "learn", "title": "Section 6 review",
   "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: an event banner.</li></ol>"
           "<p>Many websites start with a <strong>banner</strong>: a picture with a few big words on it.</p><!--term-->",
   "terms": [T6["Banner"]], "image": img("css-event-banner", ALT6["banner"]), "remember": REM6[6]},
  quiz("Where does the file name of a background picture go?", "Inside url()", ["Inside src()", "Inside alt", "After background-color", "Inside rgba()", "Inside image()"],
       "Write background-image: url(\"star.svg\");."),
  quiz("True or false? With <code>contain</code>, parts of the picture may be cut off.", "False", ["True"],
       "contain shows the whole picture. It is cover that may cut off parts."),
  quiz("Which value shows a small picture only once?", "no-repeat", ["repeat", "once", "single", "cover", "none"], "background-repeat: no-repeat; stops the tiles."),
  quiz("Which gradient spreads out from the middle?", "radial-gradient", ["linear-gradient", "middle-gradient", "circle-gradient", "center-gradient", "round-gradient"],
       "radial-gradient starts in the middle. linear-gradient goes in a straight line."),
  quiz("Why add a <code>background-color</code> under a picture?", ["The text can be read if the picture fails", "In case the picture does not load"],
       ["The picture needs a colour to show", "It makes the picture brighter", "It stops the picture repeating", "It makes the picture fit the box", "It gives the box a border"],
       "If the picture does not load, the colour shows and the text is still readable."),
  predict(BOX, TALL + grad("linear", "to right", "red, gold, green") + ["}"],
          "Red, then gold, then green, from left to right",
          ["Red, then gold, then green, from top to bottom", "Green, then gold, then red, from left to right", "Red in the middle and green at the edges", "Three stripes with sharp edges", "Only red and green"],
          "You can use three colours. to right goes from left to right."),
  fill("Complete the photo rule so the picture fills the box.",
       [".photo {", "  background-[[size]]: [[cover]];", "  background-[[position]]:", "    center;", "}"], ["contain", "width", "place"],
       "background-size: cover fills the box and background-position places the picture."),
  fill("Complete the gradient.",
       [".sky {", "  background-image:", "    [[linear]]-gradient(", "      [[to top]],", "      gold, skyblue);", "}"], ["radial", "up", "straight"],
       "to top starts with the first colour at the bottom."),
  task("Project: event banner",
       "<p>Turn this plain page into an event banner. Look at the Goal for one idea. Yours can be different.</p><ul>"
       "<li><code>.banner</code>: a <strong>picture</strong> with a black <strong>overlay</strong> of <code>0.5</code> or more</li>"
       "<li><code>.banner</code>: the picture <strong>fills</strong> the box and is <strong>centred</strong></li>"
       "<li><code>.banner</code>: light text and a dark <strong>background-color</strong></li>"
       "<li><code>.info</code>: a <strong>gradient</strong> in light colours, so the text is easy to read</li></ul>"
       "<p><strong>Extra challenge:</strong> give the heading a <code>text-shadow</code>.</p>",
       FAIR, BASE,
       BASE + [".banner {", "  color: white;", "  background-color: navy;"] + DARK + ["  background-size: cover;", "  background-position: center;", "}",
               ".info {"] + grad("linear", "lightyellow, gold") + ["}"],
       "Start with the picture, then add the overlay before it. Press Run after each change.",
       [has(".banner", "url(", "The banner has a picture", "Add <code>background-image</code> with <code>url()</code> to <code>.banner</code>. Check the commas and brackets."),
        pattern(OVERLAY, "A black overlay of 0.5 or more comes before the picture", "Write <code>linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)),</code> before the <code>url()</code>."),
        shows(".banner", "background-size", "cover", "The picture fills the banner", "Use <code>background-size: cover;</code>."),
        shows(".banner", "background-position", "center", "The picture is centred", "Use <code>background-position: center;</code>."),
        rule(".banner", "background-color"),
        easy(".banner h1", "The heading is easy to read on the background-color (4.5:1)"),
        has(".info", "gradient(", "The info box has a gradient", "Give <code>.info</code> a <code>linear-gradient</code> or <code>radial-gradient</code>.")], project=True))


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
    json.dump({"lessons": lessons}, open(CC / "section-6.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-6.json", "a").write("\n")
    print("lessons", len(lessons))
