"""Builds content/css-course/section-4.json (CSS Basic, Section 4 Text and Fonts). Run: python3 scripts/make_css_section4.py
Diagrams come from scripts/make_css_diagrams.py (section_4). Notes: scripts/make_css_notes4.py reuses T4, ALT4, REM4.
Same data model and line width as Section 3 (see make_css_section3.py).

Quiz options: each quiz gives its right answer and five wrong ones. spread() picks three wrong ones so the right answer's
shuffled position (the md5 order used by generate.py) is spread over A-D with no three in a row."""
import hashlib
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, VALID, L, css, img, readable, rule, shows   # noqa: E402
from make_css_section2 import page, pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402


def quiz(ask, right, wrong, explain, **extra):
    return {"type": "quiz", "ask": ask, "pool": [right, wrong], "explain": explain, **extra}


def predict(body, rules, right, wrong, explain, title="Guess"):
    return quiz("Predict what this page shows. Choose your answer, then run it to check.", right, wrong, explain,
                predict=True, code=page(body, title), files=css(*rules))


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": L(*code), "extra": extra, "explain": explain}


def task(title, html, body, rules, solved, hint, checks, **extra):
    p = page(body)
    return {"type": "code", "title": title, "html": html, "starter": p, "files": css(*rules), "hint": hint,
            "checks": checks + [VALID], "solution": p, "solution_files": css(*solved), **extra}


def learn(title, html, body, rules, after, cheat, **extra):
    after = "<ul>" + "".join(f"<li>{a}</li>" for a in after) + "</ul>"
    cheat = [{"code": c, "say": s} for c, s in cheat]
    return {"type": "learn", "title": title, "html": html, "code": page(body), "files": css(*rules),
            "after": after, "cheat": cheat, **extra}


def card(word, say, eg, mark):
    return {"word": word, "say": say, "eg": eg, "mark": mark}


T4 = {c["word"]: c for c in [
    card("Font", "The design of the letters.", "Arial", "Arial"),
    card("font-family", "The property that chooses the font.", "font-family: Arial;", "font-family"),
    card("Back-up font", "The next font to try if the first one is missing.", "Verdana, sans-serif", "sans-serif"),
    card("serif", "Letters with small \"feet\" at the ends.", "font-family: serif;", "serif"),
    card("sans-serif", "Letters without \"feet\".", "font-family: sans-serif;", "sans-serif"),
    card("font-size", "The property that sets how big the text is.", "font-size: 24px;", "font-size"),
    card("px", "Pixels: a fixed size.", "16px", "px"),
    card("em", "Times the text size of the element around it.", "1.5em", "em"),
    card("rem", "Times the text size of the whole page.", "2rem", "rem"),
    card("%", "A share of the text size around it.", "150%", "%"),
    card("font-weight", "How thick the letters are.", "font-weight: bold;", "bold"),
    card("font-style", "Makes text slanted (italic) or upright.", "font-style: italic;", "italic"),
    card("text-align", "Puts text on the left, centre or right.", "text-align: center;", "center"),
    card("line-height", "The height of each line of text.", "line-height: 1.5;", "1.5"),
    card("letter-spacing", "The space between letters.", "letter-spacing: 2px;", "2px"),
    card("text-transform", "Changes capital and small letters on screen.", "text-transform: uppercase;", "uppercase"),
    card("text-decoration", "Adds or removes lines on text.", "text-decoration: none;", "none"),
    card("text-shadow", "Adds a shadow behind text.", "text-shadow: 2px 2px gray;", "2px 2px gray"),
    card("Blur", "How soft the edge of the shadow is.", "2px 2px 4px gray", "4px"),
    card("Text hierarchy", "Using size and weight to show what to read first.", "headline, then intro, then story", "headline"),
]}

REM4 = {
    1: ["List your favourite font first, with commas between the fonts.",
        "End the list with <code>serif</code>, <code>sans-serif</code> or <code>monospace</code>.",
        "Put quotes around a font name with spaces, like <code>\"Times New Roman\"</code>."],
    2: ["Write the unit right after the number, with no space: <code>20px</code>.",
        "Normal page text is usually 16px, so <code>2rem</code> is usually 32px.",
        "For <code>font-size</code>, <code>1.5em</code> and <code>150%</code> give the same result."],
    3: ["<code>normal</code> is the same as 400 and <code>bold</code> is the same as 700.",
        "Use <code>font-weight</code> for thickness and <code>font-style</code> for slant."],
    4: ["CSS uses the American spelling <code>center</code>.",
        "A <code>line-height</code> of about 1.5 makes paragraphs easy to read."],
    5: ["<code>text-transform</code> changes how the text looks, not the words in your HTML.",
        "<code>capitalize</code> gives each word a capital first letter (spelled with a z).",
        "Remove link underlines only when links are still easy to spot, like in a menu."],
    6: ["The first number moves the shadow right and the second moves it down.",
        "A third number blurs the shadow.",
        "Keep shadows small so the words stay easy to read."],
    7: ["Make the headline the biggest text on the page.",
        "Use one or two fonts, not lots of them."],
}

ALT4 = {
    "fonts": "Three kinds of font. Serif letters have small feet, sans-serif letters have none, and monospace letters are all the same width. Below, font-family: Verdana, Arial, sans-serif. The browser tries Verdana first, then Arial, then any sans-serif font.",
    "sizes": "Four font sizes of the word Hello. The text around it is 20 pixels and the whole page is 16 pixels. 24px is always 24 pixels. 1.5em is 1.5 times 20, which is 30. 150% of 20 is also 30. 1.5rem is 1.5 times 16, which is 24.",
    "weight": "font-weight and font-style. The word Cat is shown normal, which is 400, and bold, which is 700. It is also shown upright and italic, which is slanted.",
    "align": "Alignment and spacing. A short poem lined up on the left, in the centre and on the right. Three lines with line-height 1 are close together and with line-height 2 are far apart. The word SPACE with and without extra letter spacing.",
    "transform": "text-transform shows the words big news as BIG NEWS with uppercase, big news with lowercase and Big News with capitalize, while the HTML stays the same. text-decoration shows the word Home underlined, with a line through it, and with no line.",
    "shadow": "The parts of text-shadow: 4px 4px 3px gray. The first number moves the shadow right, the second moves it down, the third blurs it and the last is its colour. A shadow with no blur has a sharp edge and one with a blur of 5px is soft.",
    "hierarchy": "A magazine page. 1, a big bold headline, SPACE NEWS. 2, a smaller italic intro, A new trip to the Moon. 3, small story text. Size and weight show the order to read them.",
}


lessons = []

# ---------- Lesson 1: font-family ----------
CLUB = ["<h1>Chess Club</h1>", "<p>Mondays at 3.</p>"]
lessons.append({"id": "fonts", "title": "Fonts and Back-up Fonts",
 "summary": "Choose a font with font-family, and list back-up fonts in case the first one is missing.",
 "steps": [
  learn("Choose a font",
        "<p>A <strong>font</strong> is the design of the letters. The property <code>font-family</code> chooses it.</p><!--term--><!--term-->"
        "<p>There are three families you can always use. <strong>serif</strong> letters have small \"feet\". <strong>sans-serif</strong> letters do not. In <code>monospace</code>, every letter is the same width.</p><!--term--><!--term-->",
        CLUB, ["h1 { font-family: serif; }", "p {", "  font-family: sans-serif;", "}"],
        ["Try it. The heading has feet on its letters. The paragraph does not.",
         "Change <code>serif</code> to <code>monospace</code> and press Run. The heading looks typed."],
        [("font-family: serif;", "Letters with small feet."), ("font-family: sans-serif;", "Letters without feet.")],
        terms=[T4["Font"], T4["font-family"], T4["serif"], T4["sans-serif"]],
        image=img("css-font-families", ALT4["fonts"])),
  quiz("Which kind of font has small \"feet\" on its letters?", "serif",
       ["sans-serif", "monospace", "no-serif", "flat", "feet"],
       "serif letters have small feet at the ends. sans means \"without\", so sans-serif letters have none."),
  learn("Back-up fonts",
        "<p>Not every computer or phone has every font. So you can give a list, with commas. The browser uses the first font it has.</p>"
        "<p>Each spare font is a <strong>back-up font</strong>. End the list with a family name, such as <code>sans-serif</code>, so there is always one that works.</p><!--term-->"
        "<p>Put quotes around a name with spaces, like <code>\"Times New Roman\"</code>.</p>",
        ["<h1>Film Night</h1>", "<p>Popcorn is free.</p>"],
        ["h1 {", "  font-family:", "    Georgia, serif;", "}", "p {", "  font-family:", "    Verdana, sans-serif;", "}"],
        ["Try it. If your device has no Verdana, you still see a font without feet.",
         "Change <code>Georgia</code> to <code>\"Courier New\"</code> and press Run."],
        [("Verdana, sans-serif", "Try Verdana, or any font without feet.")],
        terms=[T4["Back-up font"]], remember=REM4[1]),
  quiz("In <code>font-family: Verdana, Arial, sans-serif;</code>, when is Arial used?",
       ["When the device does not have Verdana", "Only when Verdana is missing", "When Verdana is not on the device", "If the device has no Verdana"],
       ["Always, for every second letter", "When the text is too long", "Only on headings", "When Verdana is also used", "Never, it is ignored"],
       "The browser reads the list from the left and uses the first font it has. Arial is the back-up for Verdana."),
  predict(["<h1>Recipe</h1>", "<p>Mix the eggs.</p>"], ["h1 { font-family: serif; }", "body {", "  font-family: monospace;", "}"],
          "A heading with feet and a typed-looking paragraph",
          ["A typed-looking heading and a paragraph with feet", "Everything has feet on its letters", "Everything looks typed",
           "A plain heading without feet and a typed paragraph", "Nothing changes"],
          "The body rule makes the text monospace, but the h1 has its own rule, so the heading is serif."),
  fill("Complete the rule: use Arial, or any font without feet.",
       ["p {", "  [[font-family]]:", "    Arial[[,]] [[sans-serif]];", "}"], ["font", ";", "serif"],
       "font-family takes a list with commas. sans-serif is the family without feet."),
  task("Spot the bug: a missing comma",
       "<p>The heading should look typed (monospace), but it does not. Look at the list of fonts, then fix it.</p>",
       ["<h1>Secret Code</h1>", "<p>Read this.</p>"], ["h1 {", "  font-family:", "    Courier monospace;", "}"],
       ["h1 {", "  font-family:", "    Courier, monospace;", "}"], "Put a comma between Courier and monospace.",
       [rule("h1", "font-family", contains=", monospace", label="The h1 font list ends with , monospace")]),
  task("Your turn: two fonts",
       "<p>Give the page two fonts:</p><ul><li><code>h1</code>: a list that ends with <code>serif</code></li><li><code>p</code>: a list that ends with <code>sans-serif</code></li></ul><p>Put at least one font name before the family name in each list.</p>",
       ["<h1>Art Show</h1>", "<p>Come and see.</p>", "<p>Room 12.</p>"], [""],
       ["h1 {", "  font-family:", "    Georgia, serif;", "}", "p {", "  font-family:", "    Arial, sans-serif;", "}"],
       "Try h1 { font-family: Georgia, serif; } and p { font-family: Arial, sans-serif; }, each on its own lines.",
       [rule("h1", "font-family", contains=", serif", label="The h1 list has a font, then serif"),
        rule("p", "font-family", contains=", sans-serif", label="The p list has a font, then sans-serif")]),
 ]})

# ---------- Lesson 2: sizes ----------
lessons.append({"id": "text-sizes", "title": "Text Sizes",
 "summary": "Set text size with font-size, using px, em, rem and %.",
 "steps": [
  learn("Pixels",
        "<p><code>font-size</code> sets how big text is. The easiest unit is <strong>px</strong>, or pixels. <code>20px</code> is the same size wherever you use it.</p><!--term--><!--term-->"
        "<p>Normal page text is usually <strong>16px</strong>.</p>",
        ["<h1>Big News</h1>", "<p>Read all about it.</p>"], ["h1 { font-size: 40px; }", "p { font-size: 20px; }"],
        ["Try it. Change <code>40px</code> to <code>60px</code> and press Run.", "Change <code>20px</code> to <code>12px</code>. Small text is hard to read."],
        [("font-size: 20px;", "Text 20 pixels high.")],
        terms=[T4["font-size"], T4["px"]], image=img("css-size-units", ALT4["sizes"])),
  learn("em, rem and %",
        "<p>Other units depend on another size. <strong>em</strong> means times the size of the text around the element. <strong>%</strong> works the same way: <code>150%</code> is <code>1.5em</code>.</p><!--term--><!--term-->"
        "<p><strong>rem</strong> means times the size of the <strong>whole page's</strong> text, usually 16px. So <code>2rem</code> is usually 32px.</p><!--term-->",
        ['<div class="box">', '  <p class="a">1.5em</p>', '  <p class="b">150%</p>', '  <p class="c">1.5rem</p>', "</div>"],
        [".box { font-size: 24px; }", ".a { font-size: 1.5em; }", ".b { font-size: 150%; }", ".c { font-size: 1.5rem; }"],
        ["Try it. The first two are 36px: 1.5 times the box's 24px. The last is 24px: 1.5 times the page's 16px.",
         "Change <code>24px</code> to <code>12px</code> and press Run. Only the first two shrink."],
        [("1.5em  or  150%", "1.5 times the text size around it."), ("2rem", "2 times the page's text size.")],
        terms=[T4["em"], T4["%"], T4["rem"]], remember=REM4[2]),
  quiz("The text around an element is <code>20px</code>. How big is <code>2em</code> text?", "40px",
       ["20px", "22px", "32px", "2px", "200px"], "em means times the size around it: 2 times 20px is 40px."),
  quiz("The page text is 16px. A box has <code>font-size: 30px</code>. Inside it, how big is <code>2rem</code>?", "32px",
       ["60px", "30px", "16px", "46px", "2px"], "rem ignores the box. It always uses the page size: 2 times 16px is 32px."),
  predict(['<p class="a">Ant</p>', '<p class="b">Bee</p>'], [".a { font-size: 3em; }", ".b { font-size: 50%; }"],
          "A big word Ant and a small word Bee",
          ["A small word Ant and a big word Bee", "Both words are the same size", "Both words are very big", "Ant is big and Bee is missing", "Both words are very small"],
          "3em is three times the normal size. 50% is half of it."),
  fill("Complete the rules: the heading is 2 times the page size, and the note is 80% of the size around it.",
       ["h1 { font-size: 2[[rem]]; }", ".note {", "  [[font-size]]: 80[[%]];", "}"], ["px", "size", "em"],
       "rem uses the page's text size. % is a share of the size around the element."),
  task("Spot the bug: no unit",
       "<p>The heading should be 48px, but it does not change. Look at the value, then fix it.</p>",
       ["<h1>Sports Day</h1>", "<p>Run and jump.</p>"], ["h1 { font-size: 48; }"], ["h1 { font-size: 48px; }"],
       "A size needs a unit. Write 48px, with no space.",
       [shows("h1", "font-size", "48px", "The heading is 48px", "The heading is not 48px yet. Add the unit <code>px</code>.")]),
  task("Your turn: three sizes",
       "<p>Make the sizes show what is most important:</p><ul><li><code>h1</code>: use <strong>rem</strong>, at least <code>2.5rem</code></li><li><code>p</code>: use <strong>px</strong>, between 18px and 22px</li><li><code>.small</code>: use <strong>em</strong> or <strong>%</strong>, smaller than normal</li></ul>",
       ["<h1>Book Fair</h1>", "<p>Friday in the hall.</p>", '<p class="small">Bring money.</p>'], [""],
       ["h1 { font-size: 3rem; }", "p { font-size: 20px; }", ".small { font-size: 0.8em; }"],
       "Try h1 { font-size: 3rem; }, p { font-size: 20px; } and .small { font-size: 0.8em; }.",
       [rule("h1", "font-size", contains="rem", label="The h1 size uses rem"), between("h1", "font-size", 40, 200, "The heading is at least 2.5rem", "Use at least <code>2.5rem</code>."),
        rule("p", "font-size", contains="px", label="The p size uses px"), between("p:not(.small)", "font-size", 18, 22, "The paragraph is 18px to 22px", "Choose a size from 18px to 22px."),
        pattern("\\.small[^{}]*\\{[^}]*font-size\\s*:\\s*[\\d.]+(em|%)", ".small uses em or %", "In <code>.small</code>, set font-size with <code>em</code> or <code>%</code>."),
        between(".small", "font-size", 8, 15.9, "The .small text is smaller than normal", "Make <code>.small</code> smaller, such as <code>0.8em</code>.")]),
 ]})

# ---------- Lesson 3: weight and style ----------
lessons.append({"id": "weight-and-style", "title": "Bold and Italic",
 "summary": "Make text thick with font-weight and slanted with font-style.",
 "steps": [
  learn("Thick and slanted",
        "<p><code>font-weight</code> sets how thick letters are. <code>bold</code> is thick and <code>normal</code> is not. You can use numbers too, from 100 to 900.</p><!--term-->"
        "<p><code>font-style: italic;</code> slants the letters. <code>normal</code> stands them up again.</p><!--term-->",
        ["<h1>Quiz Night</h1>", '<p class="a">Big prizes!</p>', '<p class="b">Doors open at 6.</p>'],
        ["h1 {", "  font-weight: normal;", "}", ".a { font-weight: bold; }", ".b { font-style: italic; }"],
        ["Try it. The heading is no longer bold. Headings are bold until you change them.",
         "Change the heading's <code>normal</code> to <code>900</code> and press Run."],
        [("font-weight: bold;", "Thick letters, the same as 700."), ("font-style: italic;", "Slanted letters.")],
        terms=[T4["font-weight"], T4["font-style"]], image=img("css-weight-style", ALT4["weight"]), remember=REM4[3]),
  quiz("Which number is the same as <code>bold</code>?", "700", ["400", "100", "500", "1", "7", "900", "200", "300", "70"],
       "bold is the same as 700. normal is the same as 400."),
  quiz("Which declaration makes text slanted?", "font-style: italic;",
       ["font-weight: italic;", "font-style: slant;", "text-style: italic;", "font-type: italic;", "italic: yes;"],
       "font-style controls slant. font-weight only controls thickness."),
  predict(["<h2>Menu</h2>", "<p>Soup of the day.</p>"], ["h2 {", "  font-weight: normal;", "  font-style: italic;", "}", "p { font-weight: bold; }"],
          ["A slanted thin heading and a bold paragraph", "A thin slanted heading and a bold paragraph", "An italic heading that is not bold, and a bold paragraph", "A slanted heading without bold, and bold text below"],
          ["A bold heading and a slanted paragraph", "A bold slanted heading and a normal paragraph", "Both are bold", "Both are slanted", "Nothing changes"],
          "The h2 loses its bold and becomes italic. The paragraph becomes bold."),
  fill("Complete the rules: a bold price and a slanted note.",
       [".price {", "  [[font-weight]]: bold;", "}", ".note {", "  font-style: [[italic]];", "}"], ["font-style", "bold", "font-thick"],
       "font-weight sets thickness. font-style: italic slants the letters."),
  task("Spot the bug: wrong property",
       "<p>The warning should be slanted, but it stays upright. Look at the property, then fix it.</p>",
       ["<h1>Pool</h1>", '<p class="warn">No running.</p>'], [".warn {", "  font-weight: italic;", "}"], [".warn {", "  font-style: italic;", "}"],
       "Slant is set by font-style. Change font-weight to font-style.",
       [shows(".warn", "font-style", "italic", "The warning is italic", "The warning is not slanted yet. Use <code>font-style</code>.")]),
  task("Your turn: weight and style",
       "<p>Style this poster:</p><ul><li><code>h1</code>: turn the bold <strong>off</strong></li><li><code>.date</code>: make it <strong>bold</strong></li><li><code>.tip</code>: make it <strong>italic</strong></li></ul>",
       ["<h1>Picnic</h1>", '<p class="date">Sunday</p>', '<p class="tip">Bring a hat.</p>'], [""],
       ["h1 {", "  font-weight: normal;", "}", ".date { font-weight: bold; }", ".tip { font-style: italic; }"],
       "font-weight: normal; turns bold off. Use font-weight: bold; and font-style: italic; for the others.",
       [shows("h1", "font-weight", "normal", "The heading is not bold", "Set <code>font-weight: normal;</code> on the h1."),
        shows(".date", "font-weight", "bold", "The date is bold", "Make <code>.date</code> bold."),
        shows(".tip", "font-style", "italic", "The tip is italic", "Make <code>.tip</code> italic.")]),
 ]})

# ---------- Lesson 4: align and spacing ----------
POEM = ["<h1>My Cat</h1>", "<p>My cat sleeps all day.", "At night she runs and", "jumps on every bed.</p>"]
lessons.append({"id": "align-and-spacing", "title": "Alignment and Spacing",
 "summary": "Line text up with text-align, and space it out with line-height and letter-spacing.",
 "steps": [
  learn("Left, centre or right",
        "<p><code>text-align</code> puts text on the <code>left</code>, in the middle or on the <code>right</code>. The middle value is spelled <code>center</code>.</p><!--term-->",
        POEM, ["h1 { text-align: center; }", "p { text-align: right; }"],
        ["Try it. The heading is in the middle and the poem is on the right.", "Change <code>right</code> to <code>center</code> and press Run."],
        [("text-align: center;", "Puts text in the middle.")],
        terms=[T4["text-align"]], image=img("css-align-spacing", ALT4["align"])),
  learn("Room to read",
        "<p><code>line-height</code> sets the height of each line. A number like <code>1.5</code> means 1.5 times the text size.</p><!--term-->"
        "<p><code>letter-spacing</code> adds space between letters. It looks good on headings.</p><!--term-->",
        POEM, ["h1 {", "  letter-spacing: 6px;", "}", "p { line-height: 2; }"],
        ["Try it. The title is spread out and the poem has more room.", "Change <code>2</code> to <code>1</code> and press Run. The lines squash together."],
        [("line-height: 1.5;", "Lines 1.5 times the text size high."), ("letter-spacing: 2px;", "2px extra between letters.")],
        terms=[T4["line-height"], T4["letter-spacing"]], remember=REM4[4]),
  quiz("Which declaration puts text in the middle?", "text-align: center;",
       ["text-align: centre;", "text-align: middle;", "align: center;", "text: center;", "font-align: center;"],
       "The property is text-align and the value is center, with the American spelling."),
  quiz("What does <code>line-height</code> change?", ["The height of each line of text", "How tall each line of text is", "The room each line of text takes up", "How high every line of text is"],
       ["The space between letters", "The thickness of the letters", "The width of the page", "The colour of the lines", "The number of lines"],
       "A bigger line-height gives more room between lines. letter-spacing is for letters."),
  predict(["<h1>Sale</h1>", "<p>Today only.</p>"], ["h1 {", "  letter-spacing: 12px;", "}", "p { text-align: right; }"],
          ["A spread-out heading on the left and text on the right", "A heading with wide gaps on the left, and text on the right", "Wide letters in the heading, and the text moved right", "The heading spread out, the paragraph on the right"],
          ["A heading in the middle and text on the left", "A squashed heading and text in the middle", "Both the heading and text on the right",
           "A spread-out paragraph and a normal heading", "Nothing changes"],
          "letter-spacing spreads the heading's letters. It stays on the left. The paragraph moves to the right."),
  fill("Complete the rules: a centred heading and easy-to-read paragraphs.",
       ["h1 {", "  text-align: [[center]];", "}", "p {", "  [[line-height]]: 1.5;", "}"], ["centre", "letter-spacing", "height"],
       "CSS spells it center. line-height 1.5 gives the lines room."),
  task("Spot the bug: a spelling mistake",
       "<p>The heading should be in the middle, but it stays on the left. Fix the value.</p>",
       ["<h1>Welcome</h1>", "<p>Come in.</p>"], ["h1 { text-align: centre; }"], ["h1 { text-align: center; }"],
       "CSS uses the American spelling: center.",
       [shows("h1", "text-align", "center", "The heading is in the middle", "The heading is not in the middle yet. Check the spelling of the value.")]),
  task("Your turn: tidy a poem",
       "<p>Make the poem easy to read:</p><ul><li><code>h1</code>: centre it and add <strong>letter-spacing</strong></li><li><code>p</code>: centre it, with a <strong>line-height</strong> of 1.5 or more</li></ul>",
       POEM, [""], ["h1 {", "  text-align: center;", "  letter-spacing: 3px;", "}", "p {", "  text-align: center;", "  line-height: 1.6;", "}"],
       "Put text-align: center; in both rules. Add letter-spacing: 3px; to h1 and line-height: 1.6; to p.",
       [shows("h1", "text-align", "center", "The heading is centred", "Centre the h1."), shows("p", "text-align", "center", "The poem is centred", "Centre the p."),
        rule("h1", "letter-spacing"), rule("p", "line-height"),
        pattern("line-height\\s*:\\s*(1\\.[5-9]|2|[2-9]\\dpx|1[5-9]\\d%|2\\d\\d%)", "line-height is 1.5 or more", "Use a line-height of <code>1.5</code> or more.")]),
 ]})

# ---------- Lesson 5: transform and decoration ----------
MENU = ["<nav>", '  <a href="#">Home</a>', '  <a href="#">Games</a>', "</nav>", "<h1>the fun club</h1>"]
lessons.append({"id": "transform-and-decoration", "title": "Capitals and Underlines",
 "summary": "Change capital letters with text-transform, and add or remove lines with text-decoration.",
 "steps": [
  learn("Capitals without retyping",
        "<p><code>text-transform</code> changes how letters look. <code>uppercase</code> shows capitals, <code>lowercase</code> shows small letters, and <code>capitalize</code> gives each word a capital first letter.</p><!--term-->",
        MENU, ["h1 {", "  text-transform: capitalize;", "}", "a {", "  text-transform: uppercase;", "}"],
        ["Try it. The HTML still says <code>Home</code>, but you see HOME.", "Change <code>capitalize</code> to <code>uppercase</code> and press Run."],
        [("text-transform: uppercase;", "Shows all letters as capitals.")],
        terms=[T4["text-transform"]], image=img("css-transform-decoration", ALT4["transform"])),
  learn("Lines on text",
        "<p><code>text-decoration</code> adds or removes lines. <code>underline</code> draws a line under, <code>line-through</code> crosses words out, and <code>none</code> removes lines.</p><!--term-->"
        "<p>Links have an underline until you set <code>none</code>.</p>",
        ["<nav>", '  <a href="#">Home</a>', '  <a href="#">Games</a>', "</nav>", '<p class="old">Was $10</p>'],
        ["a {", "  text-decoration: none;", "}", ".old {", "  text-decoration:", "    line-through;", "}"],
        ["Try it. The menu links have no underline and the old price is crossed out.", "Change <code>none</code> to <code>underline</code> and press Run."],
        [("text-decoration: none;", "Removes the underline."), ("text-decoration: line-through;", "Crosses text out.")],
        terms=[T4["text-decoration"]], remember=REM4[5]),
  quiz("Which declaration removes the underline from a link?", "text-decoration: none;",
       ["text-decoration: off;", "text-transform: none;", "underline: none;", "link-style: none;", "text-decoration: hide;", "underline: off;", "text-line: none;", "decoration: none;", "link: plain;"],
       "text-decoration controls lines on text, and none removes them."),
  quiz("The HTML says <code>red fox</code>. What does <code>capitalize</code> show?", "Red Fox",
       ["RED FOX", "Red fox", "red fox", "red Fox", "rED fOX", "Redfox", "Red FOX", "RED fox"], "capitalize gives each word a capital first letter."),
  predict(['<p class="a">Hello</p>', '<p class="b">World</p>'], [".a {", "  text-transform: lowercase;", "}", ".b {", "  text-decoration: underline;", "}"],
          ["hello in small letters and World underlined", "hello all in lower case, and World with a line under it", "A small-letter hello and an underlined World", "hello with no capital, and World underlined"],
          ["HELLO in capitals and World underlined", "Hello underlined and world in small letters", "hello crossed out and World normal",
           "Both words underlined", "Nothing changes"],
          "lowercase turns the H into h. The second word gets a line under it."),
  fill("Complete the rules: capital headings and links with no underline.",
       ["h2 {", "  text-transform: [[uppercase]];", "}", "a {", "  [[text-decoration]]: none;", "}"], ["capitals", "underline", "font-style"],
       "uppercase shows capitals. text-decoration: none removes the underline."),
  task("Spot the bug: a British spelling",
       "<p>Each word of the heading should start with a capital. Nothing changes. Fix the value.</p>",
       ["<h1>the school play</h1>", "<p>Tickets on sale.</p>"], ["h1 {", "  text-transform: capitalise;", "}"], ["h1 {", "  text-transform: capitalize;", "}"],
       "CSS spells it capitalize, with a z.",
       [shows("h1", "text-transform", "capitalize", "Each word starts with a capital", "Check the spelling of the value: CSS uses a z.")]),
  task("Your turn: a tidy menu",
       "<p>Style this menu:</p><ul><li><code>nav a</code>: remove the underline and show <strong>capitals</strong></li><li><code>.sold</code>: cross it out</li></ul>",
       ["<nav>", '  <a href="#">Shop</a>', '  <a href="#">Help</a>', "</nav>", '<p class="sold">Red kite</p>'], [""],
       ["nav a {", "  text-decoration: none;", "  text-transform: uppercase;", "}", ".sold {", "  text-decoration:", "    line-through;", "}"],
       "In nav a use text-decoration: none; and text-transform: uppercase;. In .sold use text-decoration: line-through;.",
       [shows("nav a", "text-decoration-line", "none", "The menu links have no underline", "Remove the underline with <code>text-decoration: none;</code>."),
        shows("nav a", "text-transform", "uppercase", "The menu links show capitals", "Use <code>text-transform: uppercase;</code>."),
        shows(".sold", "text-decoration-line", "line-through", ".sold is crossed out", "Use <code>line-through</code>.")]),
 ]})

# ---------- Lesson 6: text-shadow ----------
DARK = ["body {", "  background-color: #1e293b;", "}"]
lessons.append({"id": "text-shadows", "title": "Text Shadows",
 "summary": "Add a shadow behind text with text-shadow, and soften it with blur.",
 "steps": [
  learn("Make a shadow",
        "<p><code>text-shadow</code> draws a copy of the text behind it. Write two sizes and a colour. The first moves the shadow <strong>right</strong>, the second moves it <strong>down</strong>.</p><!--term-->"
        "<p>A minus number moves it left or up.</p>",
        ["<h1>Wow!</h1>"], ["h1 {", "  font-size: 64px;", "  text-shadow:", "    4px 4px silver;", "}"],
        ["Try it. A grey copy sits below and to the right.", "Change the first <code>4px</code> to <code>-4px</code> and press Run."],
        [("text-shadow: 4px 4px gray;", "Right, down, then colour.")],
        terms=[T4["text-shadow"]], image=img("css-text-shadow", ALT4["shadow"])),
  learn("Soft shadows",
        "<p>A third number is the <strong>blur</strong>: how soft the edge is. <code>0px</code> is sharp. A bigger number is softer.</p><!--term-->"
        "<p>On a dark page, a bright blurred shadow looks like a glow.</p>",
        ["<h1>Glow</h1>"], DARK + ["h1 {", "  color: white;", "  font-size: 64px;", "  text-shadow:", "    0px 0px 12px aqua;", "}"],
        ["Try it. The shadow is right behind the letters, so it glows.", "Change <code>12px</code> to <code>2px</code> and press Run. The glow gets sharper."],
        [("2px 2px 4px gray", "Right, down, blur, colour.")],
        terms=[T4["Blur"]], remember=REM4[6]),
  quiz("In <code>text-shadow: 2px 6px red;</code>, what does <code>6px</code> do?", ["Moves the shadow down", "Moves the shadow downwards", "Shifts the shadow down", "Pushes the shadow down"],
       ["Moves the shadow right", "Blurs the shadow", "Makes the text bigger", "Moves the shadow up", "Sets the shadow's colour"],
       "The first number is across and the second is down."),
  quiz("Which shadow has a soft, blurred edge?", "2px 2px 8px gray",
       ["2px 2px gray", "8px 2px gray", "2px 8px gray", "8px 8px gray", "2px gray"],
       "Only a third number blurs the shadow."),
  predict(["<h1>Echo</h1>"], ["h1 {", "  font-size: 60px;", "  text-shadow:", "    -6px 0px silver;", "}"],
          ["A grey copy just to the left of the word", "A grey shadow a little to the left", "A silver copy showing on the left side", "A grey copy shifted left"],
          ["A grey copy just to the right of the word", "A grey copy under the word", "A grey copy above the word", "A blurred grey glow all round", "No shadow at all"],
          "-6px across moves the shadow left. 0px down keeps it level."),
  fill("Complete the rule: a shadow 3px right, 3px down and 5px blur.",
       ["h1 {", "  [[text-shadow]]:", "    3px 3px [[5px]] gray;", "}"], ["shadow", "gray", "3"],
       "The property is text-shadow and the third number is the blur."),
  task("Spot the bug: commas in the wrong place",
       "<p>The heading should have a shadow, but it has none. Look at the value, then fix it.</p>",
       ["<h1>Space</h1>"], ["h1 {", "  text-shadow:", "    3px, 3px, gray;", "}"], ["h1 {", "  text-shadow:", "    3px 3px gray;", "}"],
       "Use spaces, not commas, between the parts of one shadow.",
       [shows("h1", "text-shadow", "3px 3px gray", "The heading has the shadow", "The shadow is not there yet. Use spaces between the parts.")]),
  task("Your turn: a glowing title",
       "<p>On this dark page:</p><ul><li>give the <code>h1</code> a light text <strong>color</strong></li><li>give it a <strong>text-shadow</strong> with a blur (three numbers and a colour)</li></ul>",
       ["<h1>Night Run</h1>", "<p>Friday at 8.</p>"], DARK + ["p { color: white; }"],
       DARK + ["p { color: white; }", "h1 {", "  color: white;", "  text-shadow:", "    0px 0px 10px gold;", "}"],
       "Try h1 { color: white; text-shadow: 0px 0px 10px gold; }, on separate lines.",
       [rule("h1", "color"), readable("h1", "The title is easy to read"),
        pattern("text-shadow\\s*:\\s*(-?\\d+(px|em)?\\s+){2}[1-9]\\d*(px|em)", "The text-shadow has a blur", "Write three numbers, such as <code>0px 0px 10px</code>, then a colour.")]),
 ]})

# ---------- Lesson 7: quiz and project ----------
MAG = ["<h1>Space News</h1>", '<p class="intro">A trip to the Moon.</p>', '<p class="story">Then they came home.</p>',
       '<a href="#">Read more</a>']
lessons.append({"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
 "summary": "Check what you know about text and fonts, then style a magazine headline.",
 "steps": [
  {"type": "learn", "title": "Section 4 review",
   "html": "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a magazine headline.</li></ol>"
           "<p>Magazines use <strong>text hierarchy</strong>: the most important words are the biggest, so you read them first.</p><!--term-->",
   "terms": [T4["Text hierarchy"]], "image": img("css-text-hierarchy", ALT4["hierarchy"]), "remember": REM4[7]},
  quiz("Which should end a list of fonts?", "A family name, such as sans-serif",
       ["A semicolon inside quotes", "The word default", "A font size", "A comma", "The word end"],
       "A family name such as serif or sans-serif always works on every device."),
  quiz("True or false? <code>rem</code> uses the text size of the whole page.", "True", ["False"],
       "rem always uses the page's text size. em uses the size around the element."),
  quiz("Which property makes letters thicker?", "font-weight",
       ["font-style", "font-size", "font-family", "letter-spacing", "text-decoration"], "font-weight sets thickness."),
  quiz("Which value shows all letters as capitals?", "uppercase",
       ["capitalize", "capitals", "upper", "bold", "big"], "uppercase shows every letter as a capital. capitalize only changes first letters."),
  quiz("How many pixels right does <code>text-shadow: 5px 2px 1px red;</code> move the shadow?", "5px",
       ["2px", "1px", "7px", "8px", "0px", "3px", "10px", "4px", "6px"], "The first number is how far right."),
  predict(["<h1>Zoo</h1>"], ["h1 {", "  font-style: italic;", "  text-align: center;", "  text-transform: uppercase;", "}"],
          "ZOO slanted, in the middle",
          ["Zoo slanted, on the left", "ZOO upright, in the middle", "zoo slanted, in the middle", "ZOO slanted, on the right", "Zoo bold and underlined"],
          "All three declarations work together: slanted, centred and in capitals."),
  fill("Complete the rules for a headline.",
       ["h1 {", "  font-[[size]]: 3rem;", "  text-[[align]]: center;", "}"], ["weight", "shadow", "style"],
       "font-size sets how big it is. text-align puts it in the middle."),
  fill("Complete the rules for the story text.",
       [".story {", "  [[font-family]]:", "    Georgia, serif;", "  line-[[height]]: 1.6;", "}"], ["font", "space", "size"],
       "font-family chooses the font and line-height gives the lines room."),
  task("Project: magazine headline",
       "<p>Turn this plain page into a magazine page. Look at the Goal for one idea. Yours can be different.</p><ul>"
       "<li><code>body</code>: a <strong>font-family</strong> list that ends with a family name</li>"
       "<li><code>h1</code>: at least <code>2.5rem</code>, in <strong>capitals</strong>, centred, with a <strong>text-shadow</strong></li>"
       "<li><code>.intro</code>: <strong>italic</strong> and bigger than the story</li>"
       "<li><code>.story</code>: a <strong>line-height</strong></li>"
       "<li><code>a</code>: <strong>bold</strong> with no underline</li></ul>"
       "<p><strong>Extra challenge:</strong> add <code>letter-spacing</code> to the headline and a second font for it.</p>",
       MAG, [""],
       ["body {", "  font-family:", "    Georgia, serif;", "}", "h1 {", "  font-size: 3rem;", "  text-align: center;", "  text-transform: uppercase;",
        "  text-shadow:", "    3px 3px silver;", "}", ".intro {", "  font-size: 24px;", "  font-style: italic;", "}",
        ".story { line-height: 1.6; }", "a {", "  font-weight: bold;", "  text-decoration: none;", "}"],
       "Work from the top of the list, one rule at a time, and press Run after each one.",
       [pattern("font-family\\s*:[^;}]*,\\s*(sans-serif|serif|monospace)", "A font list ends with a family name", "Give the body a list such as <code>Georgia, serif</code>."),
        between("h1", "font-size", 40, 200, "The headline is at least 2.5rem", "Use at least <code>2.5rem</code>."),
        shows("h1", "text-transform", "uppercase", "The headline is in capitals", "Use <code>text-transform: uppercase;</code>."),
        shows("h1", "text-align", "center", "The headline is centred", "Use <code>text-align: center;</code>."),
        rule("h1", "text-shadow"), shows(".intro", "font-style", "italic", "The intro is italic", "Make <code>.intro</code> italic."),
        between(".intro", "font-size", 18, 39, "The intro is bigger than the story, smaller than the headline", "Give <code>.intro</code> a size such as <code>24px</code>."),
        rule(".story", "line-height"), shows("a", "font-weight", "bold", "The link is bold", "Make the link bold."),
        shows("a", "text-decoration-line", "none", "The link has no underline", "Use <code>text-decoration: none;</code>."),
        easy("h1", "The headline is easy to read (4.5:1)")], project=True),
 ]})


def position(sid, options):
    """Where generate.py puts options[0] after its shuffle (0 = A)."""
    if options == ["True", "False"]:
        return 0
    return sorted(range(len(options)), key=lambda k: hashlib.md5((sid + options[k]).encode()).hexdigest()).index(0)


def spread():
    """Picks three of each quiz's wrong options so right answers are spread over A-D, never three the same in a row."""
    counts, done = [0, 0, 0, 0], []
    for lesson in lessons:
        for n, step in enumerate(lesson["steps"], 1):
            if "pool" not in step:
                continue
            right, wrong = step.pop("pool")
            rights = right if isinstance(right, list) else [right]   # spare wordings of the right answer
            sets = [[r, *c] for r in rights for c in itertools.combinations(wrong, min(3, len(wrong)))]
            found = [(position(f"{lesson['id']}-{n}", o), o) for o in sets]
            found = [f for f in found if done[-2:] != [f[0]] * 2]
            pos, options = min(found, key=lambda f: (counts[f[0]], f[0] in done[-1:]))
            counts[pos] += 1
            done.append(pos)
            step["options"], step["answer"] = options, 0
    print("quiz answers A-D", counts, "".join("ABCD"[p] for p in done))


if __name__ == "__main__":
    spread()
    for l in lessons:   # keep code lines to about 30 characters (phone width)
        for s in l["steps"]:
            blocks = [s.get(k) for k in ("code", "starter", "solution")] + [(s.get(k) or {}).get(CSS) for k in ("files", "solution_files")]
            for line in (x for b in blocks if b for x in b):
                if len(line.replace("[[", "").replace("]]", "")) > 30:
                    print("LONG", l["id"], repr(line))
            n = s.get("html", "").count("<!--term-->")
            if n != len(s.get("terms", [])):
                print("TERM MARKERS", l["id"], s.get("title"), n, len(s.get("terms", [])))
    json.dump({"lessons": lessons}, open(CC / "section-4.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-4.json", "a").write("\n")
    print("lessons", len(lessons))
