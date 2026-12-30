"""Builds content/css-course/section-3.json (CSS Basic, Section 3 Colours). Run: python3 scripts/make_css_section3.py
Diagrams come from scripts/make_css_diagrams.py (section_3). Notes: scripts/make_css_notes3.py reuses T3, ALT3, REM3 and the helpers here.

Same data model as Sections 1 and 2: "starter" / "code" / "solution" is index.html (locked unless "unlock": true) and
"files" / "solution_files" hold styles.css. Code lines stay at about 30 characters (phone width), so a long colour value
goes on the line under its property (taught in the see-through lesson)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, VALID, L, css, img, readable, rule, shows   # noqa: E402
from make_css_section2 import page, pattern   # noqa: E402


def easy(sel, label):
    """Contrast of at least 4.5:1 (the level for normal text), for the contrast lesson and the project."""
    return {"type": "computed", "selector": sel, "prop": "color", "contrast": 4.5, "label": label,
            "fail": "The contrast is below 4.5:1. Make the text darker or the background lighter (or the other way round)."}


def between(sel, prop, lo, hi, label, fail):
    return {"type": "computed", "selector": sel, "prop": prop, "min": lo, "max": hi, "label": label, "fail": fail}


def uses(pat, n, label, fail):
    """code_has on styles.css that must match at least n times."""
    c = pattern(pat, label, fail)
    c["min"] = n
    return c


ALT3 = {
    "names": "Two colour properties. The rule h1 with color white and background-color navy makes a heading with white letters on a navy band. color sets the colour of the text. background-color sets the colour behind it. Below, a few of the 148 colour names CSS knows: crimson, navy, teal, gold and darkgreen, each written as one word.",
    "hex": "The hex code #ff8000 split into three pairs. The first pair, ff, is red at full strength. The second pair, 80, is green at about half. The third pair, 00, is blue at none. Together they make orange. Each pair goes from 00, none, to ff, all. #000000 is black and #ffffff is white.",
    "rgb": "Mixing light with rgb. Three circles of red, green and blue light overlap. Red and green make yellow, green and blue make cyan, red and blue make magenta, and all three make white. Below, rgb(255, 255, 0) is yellow: full red, full green and no blue. Each number goes from 0 to 255.",
    "hsl": "The hsl colour wheel. Hue is a place on the wheel from 0 to 360: 0 is red, 60 yellow, 120 green, 180 cyan, 240 blue and 300 magenta. Below, a strip for saturation goes from grey at 0% to strong colour at 100%, and a strip for lightness goes from black at 0%, through the full colour at 50%, to white at 100%.",
    "see": "Two ways to make something see-through. On the left, opacity 0.5 fades the whole box, so the words fade too. On the right, background-color rgba(0, 0, 255, 0.3) fades only the blue background, so the words stay solid and dark. Below, a scale from 0, fully see-through, to 1, fully solid.",
    "contrast": "Good and bad contrast. Navy text on white has a contrast ratio of about 16 to 1 and is easy to read. Yellow text on white is about 1.1 to 1 and is very hard to read. Grey text on silver is also hard to read. Normal text needs a contrast ratio of at least 4.5 to 1.",
    "themes": "Three colour themes for the same card. Day: dark blue text on a pale yellow background. Night: gold and white text on a dark navy background. Sea: dark teal text on a light aqua background. A colour theme is a small set of colours chosen to work well together, and every text colour must be easy to read on its background.",
}

T3 = {
    "Colour name": {"word": "Colour name", "say": "A word CSS knows as a colour. There are 148.", "eg": "color: crimson;", "mark": "crimson"},
    "background-color": {"word": "background-color", "say": "The property for the colour behind an element.", "eg": "background-color: ivory;", "mark": "background-color"},
    "Hex code": {"word": "Hex code", "say": "A hash sign and six digits or letters that make a colour.", "eg": "color: #ff0000;", "mark": "#ff0000"},
    "Hexadecimal": {"word": "Hexadecimal", "say": "Counting in 16s. It uses 0 to 9, then a to f.", "eg": "ff = 255", "mark": "ff"},
    "rgb()": {"word": "rgb()", "say": "Mixes red, green and blue light. Each number is 0 to 255.", "eg": "color: rgb(255, 0, 0);", "mark": "rgb(255, 0, 0)"},
    "Channel": {"word": "Channel", "say": "One of the three lights: red, green or blue.", "eg": "rgb(255, 0, 0)", "mark": "255"},
    "hsl()": {"word": "hsl()", "say": "Picks a colour by hue, saturation and lightness.", "eg": "hsl(120, 100%, 50%)", "mark": "hsl"},
    "Hue": {"word": "Hue", "say": "Where the colour sits on the colour wheel, from 0 to 360.", "eg": "hsl(120, 100%, 50%)", "mark": "120"},
    "Saturation": {"word": "Saturation", "say": "How strong the colour is. 0% is grey.", "eg": "hsl(0, 0%, 50%)", "mark": "0%"},
    "Lightness": {"word": "Lightness", "say": "How light the colour is. 0% is black and 100% is white.", "eg": "hsl(0, 100%, 25%)", "mark": "25%"},
    "opacity": {"word": "opacity", "say": "How see-through a whole element is, from 0 (invisible) to 1 (solid).", "eg": "opacity: 0.5;", "mark": "0.5"},
    "rgba()": {"word": "rgba()", "say": "An rgb colour with a fourth number for how see-through it is.", "eg": "rgba(0, 0, 255, 0.5)", "mark": "0.5"},
    "Contrast": {"word": "Contrast", "say": "How different the text colour is from the background colour.", "eg": "color: navy; background-color: white;", "mark": "navy"},
    "Contrast ratio": {"word": "Contrast ratio", "say": "A number for contrast. It goes from 1:1 (none) to 21:1 (black on white).", "eg": "at least 4.5:1", "mark": "4.5:1"},
    "Colour theme": {"word": "Colour theme", "say": "A small set of colours chosen to work well together on a page.", "eg": "navy, white, gold", "mark": "navy, white, gold"},
}

REM3 = {
    1: ["<code>color</code> changes the text. <code>background-color</code> changes the colour behind it.",
        "A colour name is one word with no spaces, like <code>darkgreen</code>."],
    2: ["A hex code has three pairs: red, then green, then blue.",
        "<code>00</code> means none of that colour and <code>ff</code> means all of it.",
        "<code>#000000</code> is black and <code>#ffffff</code> is white."],
    3: ["Write <code>rgb(red, green, blue)</code>, with each number from 0 to 255.",
        "<code>rgb(255, 0, 0)</code> and <code>#ff0000</code> are the same red.",
        "Light does not mix like paint: red and green light make yellow."],
    4: ["Hue is a place on the colour wheel: 0 is red, 120 is green and 240 is blue.",
        "Keep the same hue and change the lightness to make lighter and darker shades."],
    5: ["<code>opacity</code> fades the whole element, including its text.",
        "<code>rgba()</code> fades only one colour, so the text can stay solid.",
        "0 is fully see-through and 1 is fully solid."],
    6: ["Use dark text on a light background, or light text on a dark one.",
        "Normal text needs a contrast ratio of at least 4.5:1.",
        "Some people cannot tell red from green, so never use colour alone to show meaning."],
    7: ["Pick a few colours and use them across the whole page.",
        "Check every text colour against its background before you finish."],
}

lessons = []

# ---------- Lesson 1: colour names ----------
CLUB = page(["<h1>Book Club</h1>", "<p>We meet on Tuesdays.</p>"], "Book Club")
lessons.append({"id": "colour-names", "title": "Colour Names",
 "summary": "Use colour names, and find out the difference between color and background-color.",
 "steps": [
  {"type": "learn", "title": "Text colour and background colour",
   "html": "<p>You already know <code>color</code>. It sets the colour of the <strong>text</strong>.</p>"
           "<p>To colour the space <strong>behind</strong> the text, use <code>background-color</code>. Both are spelled the US way, with no u.</p><!--term-->"
           "<p>The values here are <strong>colour names</strong>, like <code>navy</code> and <code>crimson</code>. CSS knows 148 of them.</p><!--term-->",
   "terms": [T3["background-color"], T3["Colour name"]],
   "image": img("css-color-vs-background", ALT3["names"]),
   "code": CLUB,
   "files": css("h1 {", "  color: white;", "  background-color: navy;", "}", "p { color: crimson; }"),
   "after": "<ul><li>Try it. The heading has white letters on a navy band.</li>"
            "<li>Change <code>navy</code> to <code>teal</code> and press Run. Only the band changes.</li>"
            "<li>Click a colour name in the code to see a swatch of it.</li></ul>",
   "cheat": [{"code": "background-color: navy;", "say": "Colours the space behind an element."},
             {"code": "color: crimson;", "say": "A colour name. It colours the text."}]},
  {"type": "quiz", "ask": "Which property colours the space behind the text?",
   "options": ["background-color", "color", "background-colour", "back-color"], "answer": 0,
   "explain": "background-color colours the space behind an element. color is for the text. CSS spells color with no u, so background-colour does not work."},
  {"type": "learn", "title": "Many colour names",
   "html": "<p>A colour name is always <strong>one word</strong>. Names like <code>darkgreen</code> and <code>lightblue</code> have no space in the middle.</p>"
           "<p>Capitals do not matter, so <code>Navy</code> and <code>navy</code> are the same. Most people write them in lower case.</p>"
           "<p>Put <code>background-color</code> on the <code>body</code> to colour the whole page.</p>",
   "code": page(["<h1>Garden</h1>", "<p>Roses are out.</p>", "<p>Plant seeds now.</p>"], "Garden"),
   "files": css("body {", "  background-color: ivory;", "}", "h1 { color: darkgreen; }", "p { color: saddlebrown; }"),
   "after": "<ul><li>Try it. The whole page is ivory, a very pale yellow.</li>"
            "<li>Change <code>ivory</code> to <code>lavender</code> and press Run.</li></ul>",
   "cheat": [{"code": "body { background-color: ivory; }", "say": "Colours the whole page."}],
   "remember": REM3[1]},
  {"type": "learn", "title": "Common colour names",
   "html": "<p>Here are 36 colour names that are easy to use. Each has a swatch, its name and its hex code. You will learn hex codes soon, so just look at them for now.</p>"
           "<p>CSS knows 148 colour names. See them all on the <a href=\"https://developer.mozilla.org/en-US/docs/Web/CSS/named-color\" target=\"_blank\" rel=\"noopener\">MDN list of CSS colour names</a>.</p>",
   "image": img("css-named-colours", "Thirty-six CSS colour names, each beside a square of its colour and its hex code. They are red, orange, gold, yellow, lime, green, darkgreen, teal, aqua, turquoise, skyblue, blue, navy, indigo, purple, violet, orchid, pink, hotpink, crimson, coral, salmon, maroon, brown, saddlebrown, tan, beige, ivory, honeydew, lavender, white, silver, darkgray, gray, darkslategray and black."),
   "code": page(["<h1>Garden</h1>", "<p>Roses are out.</p>"], "Garden"),
   "files": css("h1 { color: coral; }", "p { color: indigo; }"),
   "after": "<ul><li>Try it. Change <code>coral</code> to <code>hotpink</code> and press Run.</li><li>Pick any name from the picture.</li></ul>"},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Beach</h1>", "<p>Bring a hat.</p>"], "Beach"),
   "files": css("h1 {", "  background-color: gold;", "}", "p { color: navy; }"),
   "options": ["A black heading on a gold band, and a navy paragraph", "A gold heading and a navy paragraph",
               "A navy heading on a gold band", "A gold page with black writing"], "answer": 0,
   "explain": "background-color: gold colours the space behind the heading, but its text stays black. The p rule sets the paragraph text to navy."},
  {"type": "fill", "ask": "Complete the rule so the heading has white text on a teal band.",
   "code": L("h1 {", "  [[color]]: white;", "  [[background-color]]: teal;", "}"),
   "extra": ["colour", "background", "bg-color"],
   "explain": "color sets the text colour. background-color sets the colour behind it. Both use the US spelling."},
  {"type": "code", "title": "Spot the bug: a space in the name",
   "html": "<p>The heading should be dark green, but it stays black. Look at the colour name, then fix it.</p>",
   "starter": page(["<h1>Forest</h1>", "<p>Trees are tall.</p>"], "Forest"),
   "files": css("h1 { color: dark green; }"),
   "hint": "A colour name is one word. Change dark green to darkgreen.",
   "checks": [shows("h1", "color", "darkgreen", "The heading is dark green", "The heading is not dark green yet. Write the colour name as one word."),
              rule("h1", "color", "darkgreen"), VALID],
   "solution": page(["<h1>Forest</h1>", "<p>Trees are tall.</p>"], "Forest"),
   "solution_files": css("h1 { color: darkgreen; }")},
  {"type": "code", "title": "Your turn: colour a page",
   "html": "<p>Use colour names to style this page. Write three rules in styles.css:</p><ul>"
           "<li><code>body</code>: a <strong>background-color</strong> for the whole page</li>"
           "<li><code>h1</code>: a text <strong>color</strong></li>"
           "<li><code>p</code>: a text <strong>color</strong></li></ul><p>Make sure all the text is easy to read.</p>",
   "starter": page(["<h1>Pizza Night</h1>", "<p>Friday at 7.</p>", "<p>Bring a friend!</p>"], "Pizza Night"),
   "files": css(""),
   "hint": "Try body { background-color: ivory; }, then h1 { color: firebrick; } and p { color: saddlebrown; }. Pick your own colours.",
   "checks": [rule("body", "background-color"), rule("h1", "color"), rule("p", "color"),
              readable("h1", "The heading is easy to read"), readable("p", "The paragraphs are easy to read"), VALID],
   "solution": page(["<h1>Pizza Night</h1>", "<p>Friday at 7.</p>", "<p>Bring a friend!</p>"], "Pizza Night"),
   "solution_files": css("body {", "  background-color: ivory;", "}", "h1 { color: firebrick; }", "p { color: saddlebrown; }")},
 ]})

# ---------- Lesson 2: hex codes ----------
lessons.append({"id": "hex-codes", "title": "Hex Codes",
 "summary": "Make any colour with a hex code: a hash sign and three pairs for red, green and blue.",
 "steps": [
  {"type": "learn", "title": "Three pairs: red, green, blue",
   "html": "<p>148 names is not many. A <strong>hex code</strong> can make over 16 million colours. You met hex codes in HTML Basic.</p><!--term-->"
           "<p>A hex code is a <code>#</code> and six digits or letters. They are in three pairs: the first pair is <strong>red</strong>, the second is <strong>green</strong> and the third is <strong>blue</strong>.</p>"
           "<p>Each pair is written in <strong>hexadecimal</strong>, which counts in 16s. It goes from <code>00</code> (none) to <code>ff</code> (all).</p><!--term-->",
   "terms": [T3["Hex code"], T3["Hexadecimal"]],
   "image": img("css-hex-code", ALT3["hex"]),
   "code": page(["<h1>Hex Codes</h1>", "<p>Red is #ff0000.</p>", "<p>Blue is #0000ff.</p>"], "Hex"),
   "files": css("h1 { color: #008000; }", "p { color: #0000ff; }"),
   "after": "<ul><li>Try it. <code>#008000</code> has no red, some green and no blue, so the heading is green.</li>"
            "<li>Change <code>#0000ff</code> to <code>#ff0000</code> and press Run. The paragraphs turn red.</li>"
            "<li>Click a hex code in the code to see its colour.</li></ul>",
   "cheat": [{"code": "color: #ff0000;", "say": "A hex code: pairs for red, green, blue."}]},
  {"type": "quiz", "ask": "In the hex code <code>#00ff00</code>, which colour is at full strength?",
   "options": ["Green", "Red", "Blue", "White"], "answer": 0,
   "explain": "The pairs are red, green, blue. Here red is 00, green is ff and blue is 00, so only green is full."},
  {"type": "learn", "title": "Mixing with hex",
   "html": "<p>Mix the pairs to get other colours. <code>#ffff00</code> is full red and full green, which makes yellow.</p>"
           "<p>All pairs at <code>00</code> gives <code>#000000</code>, black. All at <code>ff</code> gives <code>#ffffff</code>, white. When all three pairs are the same, you get a grey.</p>"
           "<p>Capitals do not matter: <code>#FF0000</code> and <code>#ff0000</code> are the same.</p>",
   "code": page(["<h1>Night Sky</h1>", "<p>The stars are out.</p>", "<p>The moon is full.</p>"], "Night Sky"),
   "files": css("body {", "  background-color: #000000;", "}", "h1 { color: #ffff00; }", "p { color: #cccccc; }"),
   "after": "<ul><li>Try it. The page is black, the heading yellow and the paragraphs light grey.</li>"
            "<li>Change <code>#cccccc</code> to <code>#ffffff</code> and press Run. The paragraphs turn white.</li></ul>",
   "cheat": [{"code": "#000000  #ffffff", "say": "Black and white as hex codes."}],
   "remember": REM3[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Mystery</h1>", "<p>What colour am I?</p>"], "Mystery"),
   "files": css("p { color: #ff0000; }"),
   "options": ["A black heading and a red paragraph", "A black heading and a blue paragraph",
               "A red heading and a red paragraph", "A black heading and a green paragraph"], "answer": 0,
   "explain": "The first pair is red, and it is ff, full. Green and blue are 00. So the paragraph is red. The heading has no rule, so it stays black."},
  {"type": "fill", "ask": "Complete the rules so the heading is red and the page is white.",
   "code": L("h1 { color: [[#]]ff0000; }", "body {", "  background-color:", "    #[[ffffff]];", "}"),
   "extra": ["*", "000000", "."],
   "explain": "A hex code starts with #. White is all three pairs at ff: #ffffff. #000000 would be black."},
  {"type": "code", "title": "Spot the bug: a missing hash sign",
   "html": "<p>The paragraph should be blue, but it stays black. Press <strong>Check your code</strong> to see why, then fix it.</p>",
   "starter": page(["<h1>Ocean</h1>", "<p>Waves crash.</p>"], "Ocean"),
   "files": css("p { color: 0000ff; }"),
   "hint": "Every hex code starts with a hash sign. Change 0000ff to #0000ff.",
   "checks": [shows("p", "color", "#0000ff", "The paragraph is blue", "The paragraph is not blue yet. Put # before the six digits."),
              pattern("#0000ff", "styles.css uses the hex code #0000ff", "Write the colour as <code>#0000ff</code>."), VALID],
   "solution": page(["<h1>Ocean</h1>", "<p>Waves crash.</p>"], "Ocean"),
   "solution_files": css("p { color: #0000ff; }")},
  {"type": "code", "title": "Your turn: hex colours only",
   "html": "<p>Style this page using <strong>hex codes only</strong>, no colour names:</p><ul>"
           "<li><code>body</code>: a <strong>background-color</strong></li>"
           "<li><code>h1</code> and <code>p</code>: a text <strong>color</strong> each</li></ul>"
           "<p>Make sure all the text is easy to read. Tip: a hex code close to <code>#ffffff</code> is a pale colour.</p>",
   "starter": page(["<h1>Music Day</h1>", "<p>Bands play all day.</p>"], "Music Day"),
   "files": css(""),
   "hint": "Try body { background-color: #fff8e7; }, h1 { color: #800080; } and p { color: #333333; }.",
   "checks": [rule("body", "background-color"), rule("h1", "color"), rule("p", "color"),
              uses("#[0-9a-f]{6}\\b", 3, "styles.css uses at least three hex codes", "Write each colour as a <code>#</code> and six digits or letters."),
              readable("h1", "The heading is easy to read"), readable("p", "The paragraph is easy to read"), VALID],
   "solution": page(["<h1>Music Day</h1>", "<p>Bands play all day.</p>"], "Music Day"),
   "solution_files": css("body {", "  background-color: #fff8e7;", "}", "h1 { color: #800080; }", "p { color: #333333; }")},
 ]})

# ---------- Lesson 3: rgb() ----------
lessons.append({"id": "rgb-colours", "title": "rgb() Colours",
 "summary": "Mix red, green and blue light with rgb(), using numbers from 0 to 255.",
 "steps": [
  {"type": "learn", "title": "Three numbers for three lights",
   "html": "<p>A screen makes every colour by mixing red, green and blue light. <code>rgb()</code> lets you set each light with a number from 0 (off) to 255 (full).</p><!--term-->"
           "<p>Each of the three lights is called a <strong>channel</strong>. The numbers go in order: red, then green, then blue.</p><!--term-->",
   "terms": [T3["rgb()"], T3["Channel"]],
   "image": img("css-rgb-mixing", ALT3["rgb"]),
   "code": page(["<h1>Lights</h1>", "<p>Red light.</p>", "<p>Blue light.</p>"], "Lights"),
   "files": css("h1 {", "  color: rgb(0, 128, 0);", "}"),
   "after": "<ul><li>Try it. The heading is green: no red, half green, no blue.</li>"
            "<li>Add a rule <code>p { color: rgb(0, 0, 255); }</code> and press Run. The paragraphs turn blue.</li></ul>",
   "cheat": [{"code": "color: rgb(255, 0, 0);", "say": "Red, green and blue, each 0 to 255."}]},
  {"type": "quiz", "ask": "What is the biggest number one channel in <code>rgb()</code> can have?",
   "options": ["255", "100", "256", "999"], "answer": 0,
   "explain": "Each channel goes from 0 to 255. That is 256 steps, the same as a hex pair from 00 to ff."},
  {"type": "learn", "title": "Light is not paint",
   "html": "<p>Mixing light is not like mixing paint. Red and green paint make brown, but red and green <strong>light</strong> make yellow: <code>rgb(255, 255, 0)</code>.</p>"
           "<p>All three at 0 is black. All three at 255 is white. rgb and hex make the same colours: <code>rgb(255, 0, 0)</code> is <code>#ff0000</code>.</p>",
   "code": page(["<h1>Party</h1>", "<p>Lights on!</p>"], "Party"),
   "files": css("body {", "  background-color: black;", "}", "h1 {", "  color: rgb(255, 255, 0);", "}", "p {", "  color: rgb(0, 255, 255);", "}"),
   "after": "<ul><li>Try it. Full red and green make a yellow heading. Full green and blue make a cyan paragraph.</li>"
            "<li>Change the heading to <code>rgb(255, 0, 255)</code> and press Run. Red and blue make magenta.</li></ul>",
   "cheat": [{"code": "rgb(255, 255, 0)", "say": "Red and green light make yellow."}],
   "remember": REM3[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Guess</h1>", "<p>Which colour?</p>"], "Guess"),
   "files": css("p {", "  color: rgb(0, 0, 0);", "}", "h1 {", "  color: rgb(0, 0, 255);", "}"),
   "options": ["A blue heading and a black paragraph", "A red heading and a black paragraph", "A blue heading with a white paragraph", "A black heading with a blue paragraph"], "answer": 0,
   "explain": "rgb(0, 0, 255) has only the blue light on, so the heading is blue. rgb(0, 0, 0) has every light off, which is black."},
  {"type": "fill", "ask": "Complete the rules so the heading is red and the paragraph is green.",
   "code": L("h1 {", "  color: [[rgb]](255, 0, 0);", "}", "p {", "  color: rgb(0, [[255]], 0);", "}"),
   "extra": ["#", "0", "hex"],
   "explain": "rgb() takes red, then green, then blue. Green is the middle number, and full is 255."},
  {"type": "code", "title": "Spot the bug: only two numbers",
   "html": "<p>The heading should be purple, which is <code>rgb(128, 0, 128)</code>. It stays black. Press <strong>Check your code</strong>, then fix it.</p>",
   "starter": page(["<h1>Plums</h1>", "<p>Sweet and juicy.</p>"], "Plums"),
   "files": css("h1 {", "  color: rgb(128, 0);", "}"),
   "hint": "rgb() needs three numbers: red, green and blue. Write rgb(128, 0, 128).",
   "checks": [shows("h1", "color", "rgb(128, 0, 128)", "The heading is purple", "The heading is not purple yet. rgb() needs three numbers."),
              pattern("rgb\\(", "styles.css uses rgb()", "Write the colour with <code>rgb()</code>."), VALID],
   "solution": page(["<h1>Plums</h1>", "<p>Sweet and juicy.</p>"], "Plums"),
   "solution_files": css("h1 {", "  color: rgb(128, 0, 128);", "}")},
  {"type": "code", "title": "Your turn: rgb colours",
   "html": "<p>Use <code>rgb()</code> to give the heading and the paragraphs their own text colours.</p>"
           "<ul><li>Write one rule for <code>h1</code> and one for <code>p</code>.</li><li>Use <code>rgb()</code> in both.</li></ul>"
           "<p>Keep the colours dark enough to read on the white page. Tip: small numbers make dark colours.</p>",
   "starter": page(["<h1>Robots</h1>", "<p>They beep.</p>", "<p>They build.</p>"], "Robots"),
   "files": css(""),
   "hint": "Try h1 { color: rgb(0, 0, 128); } and p { color: rgb(0, 100, 0); }, each on its own lines.",
   "checks": [rule("h1", "color", contains="rgb(", label="The h1 colour uses rgb()"), rule("p", "color", contains="rgb(", label="The p colour uses rgb()"),
              readable("h1", "The heading is easy to read"), readable("p", "The paragraphs are easy to read"), VALID],
   "solution": page(["<h1>Robots</h1>", "<p>They beep.</p>", "<p>They build.</p>"], "Robots"),
   "solution_files": css("h1 {", "  color: rgb(0, 0, 128);", "}", "p {", "  color: rgb(0, 100, 0);", "}")},
 ]})

# ---------- Lesson 4: hsl() ----------
lessons.append({"id": "hsl-colours", "title": "hsl() Colours",
 "summary": "Pick a colour by hue, saturation and lightness, and make lighter and darker shades.",
 "steps": [
  {"type": "learn", "title": "Hue, saturation and lightness",
   "html": "<p>With rgb it is hard to guess the numbers for a colour. <code>hsl()</code> is easier for people. It sets three things.</p><!--term-->"
           "<p><strong>Hue</strong> is a place on the colour wheel, from 0 to 360. 0 is red, 120 is green and 240 is blue.</p><!--term-->"
           "<p><strong>Saturation</strong> is how strong the colour is, as a %. 0% is grey and 100% is full colour.</p><!--term-->"
           "<p><strong>Lightness</strong> is how light it is, as a %. 0% is black, 50% is the normal colour and 100% is white.</p><!--term-->",
   "terms": [T3["hsl()"], T3["Hue"], T3["Saturation"], T3["Lightness"]],
   "image": img("css-hsl-wheel", ALT3["hsl"]),
   "code": page(["<h1>Wheel</h1>", "<h2>Green</h2>", "<p>Blue text.</p>"], "Wheel"),
   "files": css("h1 {", "  color: hsl(0, 100%, 40%);", "}", "h2 {", "  color: hsl(120, 100%, 25%);", "}", "p {", "  color: hsl(240, 100%, 50%);", "}"),
   "after": "<ul><li>Try it. Only the hue changes the colour: 0 red, 120 green, 240 blue.</li>"
            "<li>Change the h1 hue from <code>0</code> to <code>300</code> and press Run. The heading turns magenta.</li></ul>",
   "cheat": [{"code": "hsl(120, 100%, 25%)", "say": "Hue 0-360, then saturation and lightness."}]},
  {"type": "quiz", "ask": "Which hue is blue on the colour wheel?",
   "options": ["240", "60", "120", "360"], "answer": 0,
   "explain": "0 is red, 120 is green and 240 is blue. 360 goes all the way round, back to red."},
  {"type": "learn", "title": "Shades of one colour",
   "html": "<p>Keep the hue the same and change only the <strong>lightness</strong>. You get darker and lighter shades of one colour. They always look good together.</p>"
           "<p>Lower the <strong>saturation</strong> to make a colour softer and greyer.</p>",
   "code": page(['<p class="a">Dark blue</p>', '<p class="b">Mid blue</p>', '<p class="c">Soft blue</p>'], "Shades"),
   "files": css(".a {", "  color: hsl(210, 100%, 20%);", "}", ".b {", "  color: hsl(210, 100%, 40%);", "}", ".c {", "  color: hsl(210, 30%, 40%);", "}"),
   "after": "<ul><li>Try it. All three have the hue 210. The first is darker. The last is greyer.</li>"
            "<li>Change every <code>210</code> to <code>20</code> and press Run. Now they are three shades of brown.</li></ul>",
   "cheat": [{"code": "hsl(210, 100%, 20%)", "say": "Same hue, lower lightness: a darker shade."}],
   "remember": REM3[4]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Clouds</h1>", "<p>Rain later.</p>"], "Clouds"),
   "files": css("h1 {", "  color: hsl(0, 0%, 50%);", "}"),
   "options": ["A grey heading", "A red heading", "A black heading", "A white heading, which you cannot see"], "answer": 0,
   "explain": "The saturation is 0%, so there is no colour at all, whatever the hue. Lightness 50% gives a middle grey."},
  {"type": "fill", "ask": "Complete the rule so the heading is green.",
   "code": L("h1 {", "  color: [[hsl]]([[120]], 100%, 25%);", "}"),
   "extra": ["rgb", "240", "0"],
   "explain": "hsl() starts with the hue. On the colour wheel, 120 is green."},
  {"type": "code", "title": "Spot the bug: missing % signs",
   "html": "<p>The heading should be dark blue, but it stays black. Look at the saturation and lightness, then fix them.</p>",
   "starter": page(["<h1>Deep Sea</h1>", "<p>Whales swim here.</p>"], "Deep Sea"),
   "files": css("h1 {", "  color: hsl(240, 100, 30);", "}"),
   "hint": "Saturation and lightness need a % sign: hsl(240, 100%, 30%).",
   "checks": [shows("h1", "color", "hsl(240, 100%, 30%)", "The heading is dark blue", "The heading is not dark blue yet. Add a % sign after 100 and after 30."),
              pattern("hsl\\(", "styles.css uses hsl()", "Write the colour with <code>hsl()</code>."), VALID],
   "solution": page(["<h1>Deep Sea</h1>", "<p>Whales swim here.</p>"], "Deep Sea"),
   "solution_files": css("h1 {", "  color: hsl(240, 100%, 30%);", "}")},
  {"type": "code", "title": "Your turn: two shades",
   "html": "<p>Use <code>hsl()</code> for both rules, with the <strong>same hue</strong>:</p><ul>"
           "<li><code>h1</code>: a dark shade (low lightness, like 20%)</li>"
           "<li><code>p</code>: a slightly lighter shade (like 35%)</li></ul><p>Both must be easy to read on the white page.</p>",
   "starter": page(["<h1>Leaves</h1>", "<p>Green in spring.</p>", "<p>Gold in autumn.</p>"], "Leaves"),
   "files": css(""),
   "hint": "Try h1 { color: hsl(120, 60%, 20%); } and p { color: hsl(120, 60%, 35%); }, each on its own lines.",
   "checks": [rule("h1", "color", contains="hsl(", label="The h1 colour uses hsl()"), rule("p", "color", contains="hsl(", label="The p colour uses hsl()"),
              readable("h1", "The heading is easy to read"), readable("p", "The paragraphs are easy to read"), VALID],
   "solution": page(["<h1>Leaves</h1>", "<p>Green in spring.</p>", "<p>Gold in autumn.</p>"], "Leaves"),
   "solution_files": css("h1 {", "  color: hsl(120, 60%, 20%);", "}", "p {", "  color: hsl(120, 60%, 35%);", "}")},
 ]})

# ---------- Lesson 5: opacity and rgba() ----------
BOXES = page(['<p class="box">Faded box</p>', '<p class="solid">Solid box</p>'], "Boxes")
lessons.append({"id": "see-through-colours", "title": "See-through Colours",
 "summary": "Fade a whole element with opacity, or just one colour with rgba().",
 "steps": [
  {"type": "learn", "title": "Fade a whole element",
   "html": "<p><code>opacity</code> sets how see-through an element is. It is a number from <strong>0</strong> (invisible) to <strong>1</strong> (solid). 0.5 is half see-through.</p><!--term-->"
           "<p>opacity fades <strong>everything</strong> in the element: its background and its text.</p>",
   "terms": [T3["opacity"]],
   "image": img("css-opacity-rgba", ALT3["see"]),
   "code": BOXES,
   "files": css("p {", "  color: white;", "  background-color: navy;", "}", ".box { opacity: 0.5; }"),
   "after": "<ul><li>Try it. The top box is faded, and so are its words.</li>"
            "<li>Change <code>0.5</code> to <code>0.2</code> and press Run. It is almost gone.</li></ul>",
   "cheat": [{"code": "opacity: 0.5;", "say": "Half see-through: 0 is invisible, 1 is solid."}]},
  {"type": "quiz", "ask": "What does <code>opacity: 0;</code> do to an element?",
   "options": ["Makes it fully see-through, so you cannot see it", "Makes it fully solid", "Makes it turn black", "Makes only its background see-through"], "answer": 0,
   "explain": "0 is fully see-through and 1 is fully solid. The element still takes up space on the page, but you cannot see it."},
  {"type": "learn", "title": "Fade only the background",
   "html": "<p>Often you want only the background to be see-through, with solid, easy-to-read text. Use <code>rgba()</code>: an rgb colour with a fourth number from 0 to 1.</p><!--term-->"
           "<p>A long value can go on the line under its property, as here. The browser reads it the same way.</p>",
   "terms": [T3["rgba()"]],
   "code": BOXES,
   "files": css(".box {", "  background-color:", "    rgba(0, 0, 255, 0.3);", "}", ".solid {", "  background-color:", "    rgb(0, 0, 255);",
                "  color: white;", "}"),
   "after": "<ul><li>Try it. The top box is pale blue, because the white page shows through. Its words are still solid black.</li>"
            "<li>Change <code>0.3</code> to <code>0.6</code> and press Run. The blue gets stronger.</li></ul>",
   "cheat": [{"code": "rgba(0, 0, 255, 0.3)", "say": "Blue, and 0.3 solid: only this colour fades."}],
   "remember": REM3[5]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Ghost</h1>", "<p>Boo!</p>"], "Ghost"),
   "files": css("h1 { opacity: 0.2; }"),
   "options": ["A very faint heading and a normal paragraph", "A normal heading and a faint paragraph", "No heading at all", "Both the heading and the paragraph are very faint"], "answer": 0,
   "explain": "opacity: 0.2 makes the heading mostly see-through, so it is very faint. The paragraph has no rule, so it stays normal."},
  {"type": "fill", "ask": "Complete the rules: fade the whole .old box to half, and give the .new box a see-through red background.",
   "code": L(".old {", "  [[opacity]]: 0.5;", "}", ".new {", "  background-color:", "    [[rgba]](255, 0, 0, 0.3);", "}"),
   "extra": ["hsl", "alpha", "fade"],
   "explain": "opacity fades the whole element. rgba() needs four numbers: red, green, blue, and how solid it is."},
  {"type": "code", "title": "Spot the bug: too big a number",
   "html": "<p>The note should be half see-through, but it is fully solid. Look at the opacity value and fix it.</p>",
   "starter": page(["<h1>Notes</h1>", '<p class="note">Old news.</p>'], "Notes"),
   "files": css(".note {", "  color: white;", "  background-color: navy;", "  opacity: 5;", "}"),
   "hint": "opacity goes from 0 to 1. Half see-through is 0.5, not 5.",
   "checks": [shows(".note", "opacity", "0.5", "The note is half see-through", "The note is not half see-through yet. opacity goes from 0 to 1."), VALID],
   "solution": page(["<h1>Notes</h1>", '<p class="note">Old news.</p>'], "Notes"),
   "solution_files": css(".note {", "  color: white;", "  background-color: navy;", "  opacity: 0.5;", "}")},
  {"type": "code", "title": "Your turn: two ways to fade",
   "html": "<p>Write two rules:</p><ul>"
           "<li><code>.old</code>: give it an <code>opacity</code> between 0.2 and 0.8.</li>"
           "<li><code>.tip</code>: give it a see-through <code>background-color</code> using <code>rgba()</code>. Its text must stay easy to read.</li></ul>",
   "starter": page(["<h1>Club News</h1>", '<p class="old">Last week.</p>', '<p class="tip">Bring a drink.</p>'], "Club News"),
   "files": css(""),
   "hint": "Try .old { opacity: 0.4; } and .tip { background-color: rgba(255, 215, 0, 0.4); }, with the rgba value on the line under background-color.",
   "checks": [between(".old", "opacity", 0.2, 0.8, "The .old paragraph is faded (opacity 0.2 to 0.8)", "Give <code>.old</code> an opacity between 0.2 and 0.8."),
              rule(".tip", "background-color", contains="rgba(", label="The .tip background uses rgba()"), readable(".tip", "The tip is easy to read"), VALID],
   "solution": page(["<h1>Club News</h1>", '<p class="old">Last week.</p>', '<p class="tip">Bring a drink.</p>'], "Club News"),
   "solution_files": css(".old { opacity: 0.4; }", ".tip {", "  background-color:", "    rgba(255, 215, 0, 0.4);", "}")},
 ]})

# ---------- Lesson 6: contrast ----------
lessons.append({"id": "easy-to-read", "title": "Easy to Read",
 "summary": "Choose text and background colours with enough contrast, so everyone can read your page.",
 "steps": [
  {"type": "learn", "title": "Contrast",
   "html": "<p><strong>Contrast</strong> is how different the text colour is from the background colour. Good contrast makes text easy to read. Poor contrast makes it hard, or even impossible.</p><!--term-->"
           "<p>Here the first paragraph has good contrast. The second has very poor contrast.</p>",
   "terms": [T3["Contrast"]],
   "image": img("css-contrast", ALT3["contrast"]),
   "code": page(['<p class="good">Easy to read.</p>', '<p class="bad">Hard to read.</p>'], "Contrast"),
   "files": css(".good { color: navy; }", ".bad { color: yellow; }"),
   "after": "<ul><li>Try it. The yellow words almost vanish on the white page.</li>"
            "<li>Change <code>yellow</code> to <code>darkgreen</code> and press Run. Now both are easy to read.</li></ul>",
   "cheat": [{"code": "color: navy;", "say": "Dark text on a light page: good contrast."}]},
  {"type": "quiz", "ask": "Which of these is easiest to read?",
   "options": ["Navy text on a white background", "Yellow text on white", "Grey text on a silver background", "Red text on a green background"], "answer": 0,
   "explain": "Navy and white are very different, so the contrast is high. The others are too alike, or hard to tell apart."},
  {"type": "learn", "title": "Measure it: the contrast ratio",
   "html": "<p>Contrast can be measured. The <strong>contrast ratio</strong> goes from 1:1 (no contrast) to 21:1 (black on white).</p><!--term-->"
           "<p>Normal text needs at least <strong>4.5:1</strong>. Navy on white is about 16:1. Yellow on white is about 1:1.</p>"
           "<p>Some people cannot tell red from green. So do not show meaning with colour alone. Add a word too, like <strong>Error:</strong>.</p>",
   "terms": [T3["Contrast ratio"]],
   "code": page(["<h1>Sign up</h1>", '<p class="error">', "  Error: name missing.", "</p>"], "Sign up"),
   "files": css("body {", "  background-color: #1e293b;", "}", "h1 { color: white; }", ".error {", "  color: #fca5a5;", "}"),
   "after": "<ul><li>Try it. Light text on a dark page has good contrast too.</li>"
            "<li>The word <strong>Error:</strong> tells everyone what is wrong, even if they cannot see red.</li></ul>",
   "cheat": [{"code": "4.5:1", "say": "The smallest contrast ratio for normal text."}],
   "remember": REM3[6]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(["<h1>Shop</h1>", "<p>Open today.</p>"], "Shop"),
   "files": css("body {", "  background-color: black;", "}", "h1 { color: navy; }", "p { color: white; }"),
   "options": ["The heading is very hard to see, but the paragraph is easy to read", "Both are easy to read on black", "The paragraph is hard to see, but the heading is easy to read", "Neither can be seen"], "answer": 0,
   "explain": "Navy on black is two dark colours, so the contrast is very low. White on black has the highest contrast of all."},
  {"type": "fill", "ask": "The page is white. Complete the rule with the colour that is easy to read.",
   "code": L("p {", "  color: [[navy]];", "}"),
   "extra": ["yellow", "lightgray", "white"],
   "explain": "Navy is dark, so it has high contrast on white. Yellow, light grey and white are all too pale."},
  {"type": "code", "title": "Spot the bug: too pale",
   "html": "<p>People say the tip is hard to read on the white page. Change its colour so the contrast ratio is at least 4.5:1.</p>",
   "starter": page(["<h1>Cooking</h1>", '<p class="tip">Taste as you go.</p>'], "Cooking"),
   "files": css(".tip { color: lightgray; }"),
   "hint": "Choose a dark colour, such as darkslategray or navy.",
   "checks": [rule(".tip", "color"), easy(".tip", "The tip has a contrast ratio of at least 4.5:1"), VALID],
   "solution": page(["<h1>Cooking</h1>", '<p class="tip">Taste as you go.</p>'], "Cooking"),
   "solution_files": css(".tip { color: darkslategray; }")},
  {"type": "code", "title": "Your turn: a dark page",
   "html": "<p>Make a dark page that is still easy to read:</p><ul>"
           "<li><code>body</code>: a dark <strong>background-color</strong></li>"
           "<li><code>h1</code> and <code>p</code>: light text colours</li></ul>"
           "<p>Every piece of text needs a contrast ratio of at least 4.5:1.</p>",
   "starter": page(["<h1>Star Gazing</h1>", "<p>Look up tonight.</p>", "<p>Mars is bright.</p>"], "Star Gazing"),
   "files": css(""),
   "hint": "Try body { background-color: #0b1d3a; }, h1 { color: gold; } and p { color: white; }.",
   "checks": [rule("body", "background-color"), rule("h1", "color"), rule("p", "color"),
              easy("h1", "The heading has a contrast ratio of at least 4.5:1"),
              easy("p", "Both paragraphs have a contrast ratio of at least 4.5:1") | {"count": 2},
              VALID],
   "solution": page(["<h1>Star Gazing</h1>", "<p>Look up tonight.</p>", "<p>Mars is bright.</p>"], "Star Gazing"),
   "solution_files": css("body {", "  background-color: #0b1d3a;", "}", "h1 { color: gold; }", "p { color: white; }")},
 ]})

# ---------- Lesson 7: quiz and project ----------
CARDS = page(['<section class="day">', "  <h2>Day</h2>", "  <p>Bright and clear.</p>", "</section>",
              '<section class="night">', "  <h2>Night</h2>", "  <p>Calm and dark.</p>", "</section>",
              '<section class="sea">', "  <h2>Sea</h2>", "  <p>Cool and fresh.</p>", "</section>"], "Themes")
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
 "summary": "Check what you know about colours, then make three colour themes for the same page.",
 "steps": [
  {"type": "learn", "title": "Section 3 review",
   "html": "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: three colour themes.</li></ol>"
           "<p>A <strong>colour theme</strong> is a small set of colours that work well together. Designers pick one and use it across a whole website.</p><!--term-->",
   "terms": [T3["Colour theme"]],
   "image": img("css-colour-themes", ALT3["themes"]),
   "remember": REM3[7]},
  {"type": "quiz", "ask": "Which hex code is white?",
   "options": ["#ffffff", "#000000", "#ff0000", "#fffff"], "answer": 0,
   "explain": "White is every pair at full: ff, ff, ff. #000000 is black, and #fffff has only five digits, so it does not work."},
  {"type": "quiz", "ask": "True or false? <code>rgb(255, 0, 0)</code> and <code>#ff0000</code> are the same red.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Both are full red, no green and no blue. ff in hexadecimal is 255."},
  {"type": "quiz", "ask": "In <code>hsl(240, 100%, 50%)</code>, what does 240 set?",
   "options": ["The hue, a place on the colour wheel", "The brightness, from dark to light", "The strength of the colour, or saturation", "The amount of blue mixed into the colour"], "answer": 0,
   "explain": "The first number in hsl() is the hue. 240 is blue on the colour wheel."},
  {"type": "quiz", "ask": "What is the difference between <code>opacity: 0.5</code> and a background of <code>rgba(0, 0, 255, 0.5)</code>?",
   "options": ["opacity fades the text too, rgba fades only the background", "rgba fades the text too, opacity fades only the background",
               "There is no difference", "opacity only works on pictures"], "answer": 0,
   "explain": "opacity fades the whole element. rgba() is one see-through colour, so only the thing it colours is faded."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(['<p class="a">One</p>', '<p class="b">Two</p>'], "Two"),
   "files": css(".a {", "  color: white;", "  background-color: #000000;", "}", ".b {", "  color: hsl(0, 0%, 0%);", "}"),
   "options": ["One is white on black, Two is black on white", "Both are white on black", "One is black on white, Two is white on black", "Both are grey"], "answer": 0,
   "explain": "#000000 is black, so One is white on black. hsl(0, 0%, 0%) has 0% lightness, which is black, so Two is black text on the white page."},
  {"type": "quiz", "ask": "What is the smallest contrast ratio normal text should have?",
   "options": ["4.5:1", "1:1", "21:1", "2:1"], "answer": 0,
   "explain": "Normal text needs at least 4.5:1. 21:1 is the most there can be, black on white."},
  {"type": "fill", "ask": "Complete the rules so the heading is red and the paragraph is blue.",
   "code": L("h1 { color: [[#]]ff0000; }", "p {", "  color: rgb(0, 0, [[255]]);", "}"),
   "extra": ["*", "0", "."],
   "explain": "A hex code starts with #. In rgb(), blue is the third number, and full is 255."},
  {"type": "fill", "ask": "Complete the rules: a green heading with hsl, and a half see-through note.",
   "code": L("h1 {", "  color: hsl([[120]], 100%, 25%);", "}", ".note { [[opacity]]: 0.5; }"),
   "extra": ["240", "rgba", "fade"],
   "explain": "120 is green on the colour wheel. opacity fades a whole element."},
  {"type": "code", "title": "Project: three colour themes", "project": True,
   "html": "<p>The page has three cards: <code>.day</code>, <code>.night</code> and <code>.sea</code>. Give each card its own colour theme. Look at the Goal for one idea. Your colours can be different.</p><ul>"
           "<li>Give each card a <strong>background-color</strong>.</li>"
           "<li>Give the <strong>h2</strong> and <strong>p</strong> in each card text colours. Use descendant selectors like <code>.day h2</code>.</li>"
           "<li>Use a <strong>hex code</strong>, an <strong>rgb()</strong> colour and an <strong>hsl()</strong> colour somewhere in your CSS.</li>"
           "<li>Every piece of text needs a contrast ratio of at least <strong>4.5:1</strong>.</li></ul>"
           "<p><strong>Extra challenge:</strong> give the page a background with <code>rgba()</code>, or use <code>opacity</code> on one paragraph and keep it readable.</p>",
   "starter": CARDS,
   "files": css(""),
   "hint": "Start with .day { background-color: #fff8dc; } and .day h2 { color: navy; }. Do the same for .night and .sea. Press Run and compare with the Goal.",
   "checks": [rule(".day", "background-color"), rule(".night", "background-color"), rule(".sea", "background-color"),
              pattern("#[0-9a-f]{3,6}\\b", "styles.css uses a hex code", "Use a hex code, such as <code>#fff8dc</code>, for one colour."),
              pattern("rgba?\\(", "styles.css uses rgb()", "Use <code>rgb()</code> for one colour."),
              pattern("hsla?\\(", "styles.css uses hsl()", "Use <code>hsl()</code> for one colour."),
              easy(".day h2", "The Day heading is easy to read (4.5:1)"), easy(".day p", "The Day text is easy to read (4.5:1)"),
              easy(".night h2", "The Night heading is easy to read (4.5:1)"), easy(".night p", "The Night text is easy to read (4.5:1)"),
              easy(".sea h2", "The Sea heading is easy to read (4.5:1)"), easy(".sea p", "The Sea text is easy to read (4.5:1)"), VALID],
   "solution": CARDS,
   "solution_files": css(".day {", "  background-color: #fff8dc;", "}", ".day h2 { color: navy; }", ".day p { color: #333333; }",
                         ".night {", "  background-color:", "    rgb(15, 23, 60);", "}", ".night h2 { color: gold; }", ".night p { color: white; }",
                         ".sea {", "  background-color:", "    hsl(180, 60%, 85%);", "}", ".sea h2 {", "  color: hsl(180, 100%, 15%);", "}",
                         ".sea p { color: #134e4a; }")},
 ]})

if __name__ == "__main__":
    for l in lessons:   # keep code lines to about 30 characters (phone width)
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line) > 30:
                        print("LONG", l["id"], key, repr(line))
            for key in ("files", "solution_files"):
                for line in (s.get(key) or {}).get(CSS, []):
                    if len(line) > 30:
                        print("LONG", l["id"], key, repr(line))
            n = s.get("html", "").count("<!--term-->")
            if n != len(s.get("terms", [])):
                print("TERM MARKERS", l["id"], s.get("title"), n, len(s.get("terms", [])))
    json.dump({"lessons": lessons}, open(CC / "section-3.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-3.json", "a").write("\n")
    print("lessons", len(lessons))
