"""Builds content/css-course/section-9.json (CSS Basic, Section 9 Final Project: Page Makeover). Run: python3 scripts/make_css_section9.py
Diagrams come from scripts/make_css_diagrams.py (section_9). Notes: scripts/make_css_notes9.py reuses T9, ALT9, REM9.
Same data model, helpers and quiz spread as Section 8. The last lesson has the certificate ("certificate": true)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section1 import CC, CSS, comment_check, img, rule, shows   # noqa: E402
from make_css_section2 import pattern   # noqa: E402
from make_css_section3 import between, easy   # noqa: E402
import make_css_section4 as s4   # noqa: E402
from make_css_section4 import predict, quiz, fill, task, learn, card   # noqa: E402
from make_css_section7 import hover, r, terms, times   # noqa: E402

T9 = {c["word"]: c for c in [
    card("Style guide", "A short list of the colours, fonts and spacing you will use on a page.", "navy, gold, Verdana, 20px", "navy, gold, Verdana, 20px"),
    card("Palette", "The small set of colours used on a page.", "navy, white and gold", "navy, white and gold"),
    card("Accent colour", "A bright colour used in a few places, such as buttons.", "button { background-color: gold; }", "gold"),
    card("Base styles", "The first rules you write. They set the look of the whole page.", "body { font-family: Verdana; }", "body"),
    card("Inherit", "To take a style from the parent element.", "body { color: navy; }", "color: navy"),
    card("Redesign", "Giving a page a new look. The content stays the same.", "same index.html, new styles.css", "new styles.css"),
    card("Accessible", "Easy for everyone to use, including people who use a keyboard.", "a:focus { outline: 3px solid; }", ":focus"),
    card("Responsive", "Works well on any screen, from a phone to a computer.", "flex-wrap: wrap;", "wrap"),
]}

REM9 = {
    1: ["Plan before you code: choose your colours, fonts and spacing first.",
        "Use two or three main colours and one or two fonts."],
    2: ["Start with <code>body</code>, then style the big parts, then the small details.",
        "Text inherits its colour and font from <code>body</code>. Links keep their own colour, and buttons keep their own colour and font, until you style them."],
    3: ["To give a page a new look, change styles.css. The HTML can stay the same.",
        "When you change a background colour, check the text colour too."],
    4: ["Normal-size text needs a contrast ratio of at least 4.5:1.",
        "Check the page at phone width. Nothing should be cut off or squashed.",
        "Test every link and button with the mouse and with the Tab key."],
    5: ["HTML is what is on the page. CSS is how it looks.",
        "Plan, style, check, then fix one thing at a time."],
}

ALT9 = {
    "guide": "A style guide for the Pet Club page. Colours: azure for the page, navy for the text and header, and gold as the accent for buttons. Font: Verdana. Spacing: 20px. An arrow leads to a small page that uses exactly these choices.",
    "inherit": "The rule body color navy and font-family Verdana. The heading, the paragraph and the list text inside body take the navy colour and the font. A link keeps its own blue colour, and a button keeps its own colour and font, until you style them.",
    "order": "The order for styling a page. Step 1, base styles: body sets the font, text colour and page colour. Step 2, big parts: the header and the row of cards. Step 3, small details: links, buttons and corners. The same small page gets closer to finished at each step.",
    "two": "One index.html and two stylesheets. With the first styles.css the Pet Club page is bright: a pale blue page, a navy header, white cards and a gold button. With the second styles.css the same page is dark: a black page, an indigo header, dark grey cards and a pink button. The words are the same.",
    "checks": "Four checks for a page. 1, contrast: the text is easy to read. 2, phone width: the cards move to new lines and nothing is cut off. 3, hover: the button changes under the mouse. 4, focus: the Tab key shows a clear outline.",
    "loop": "The makeover steps in a loop: plan, style, check and fix. After fix, an arrow goes back to check. Change one thing at a time.",
}

lessons = []

def lesson(lid, title, summary, *steps, **extra):
    lessons.append({"id": lid, "title": title, "summary": summary, **extra, "steps": list(steps)})

def lacks(word, label, fail):
    """styles.css no longer uses the word (CSS comments are ignored)."""
    return {"type": "code_lacks", "file": CSS, "pattern": "\\b" + word + "\\b", "flags": "i", "label": label, "fail": fail}

# "nav a", "header a" or just "a" all give the menu links a colour
LINKCOLOUR = pattern("(^|[\\s},>])a\\s*[{,][^}]*[\\s;{]color\\s*:", "The links have their own colour", "Add <code>color: gold;</code> to a <code>nav a</code> rule.")


# ---------- The page for the makeovers. The same HTML is used in lessons 2, 3 and 4 ----------
def pet(name, day):
    return ['  <div class="card">', f"    <h2>{name}</h2>", f"    <p>{day}</p>", "  </div>"]

CLUB = (["<header>", "  <h1>Pet Club</h1>", "  <nav>", '    <a href="#">Home</a>', '    <a href="#">Pets</a>', "  </nav>", "</header>", '<div class="cards">']
        + pet("Dogs", "Every Monday") + pet("Cats", "Every Tuesday") + pet("Fish", "Every Friday") + ["</div>", "<button>Join now</button>"])
VERDANA = ["font-family:", "  Verdana, sans-serif;"]
BODY = r("body", *VERDANA, "color: navy;", "background-color: azure;")
HEAD = r("header", "padding: 20px;", "color: white;", "background-color: navy;")
LINKS = r("nav a", "margin-right: 15px;", "color: gold;")
ROW = r(".cards", "display: flex;", "flex-wrap: wrap;", "gap: 15px;", "margin: 20px 0;")
CARD = r(".card", "width: 110px;", "padding: 15px;", "border-radius: 12px;", "background-color: white;")
PRESS = ["padding: 12px 24px;", "font-size: 18px;"]
BTN = r("button", *PRESS, "color: navy;", "background-color: gold;")
BRIGHT = BODY + HEAD + LINKS + ROW + CARD + BTN
DARK = (r("body", "font-family: monospace;", "color: white;", "background-color: black;")
        + r("header", "padding: 20px;", "background-color: indigo;") + r("nav a", "margin-right: 15px;", "color: hotpink;") + ROW
        + r(".card", "width: 110px;", "padding: 15px;", "border: 2px solid hotpink;", "background-color: #222222;")
        + r("button", *PRESS, "color: black;", "background-color: hotpink;"))
RING = "outline: 3px solid orange;"

# ---------- Lesson 1: plan ----------
SHOP = ["<h1>Book Shop</h1>", "<p>Open until 6 today.</p>", "<button>See books</button>"]
GUIDE = ["/* Style guide", "   Page: ivory", "   Text: maroon", "   Accent: gold", "   Font: Georgia", "   Space: 20px */"]
GEORGIA = ["font-family: Georgia, serif;"]
SHOPCSS = r("body", *GEORGIA, "color: maroon;", "background-color: ivory;", "padding: 20px;")
CAFE = ["<h1>Smoothie Bar</h1>", "<p>Fresh fruit every day.</p>", "<button>Order</button>"]
PLAN = ["/* Style guide", "   Text: darkgreen", "   Accent: gold", "   Font: Verdana */"]
lesson("plan-a-style", "Plan a Style",
  "Choose the colours, fonts and spacing for a page before you write any CSS.",
  learn("Write a style guide",
        "<p>In this section you will give a whole page a new look. First, make a plan.</p>"
        "<p>A <strong>style guide</strong> lists your choices: the colours, the fonts and the spacing. The colours together are called the <strong>palette</strong>.</p>" + terms(2) +
        "<p>You can keep the plan in a CSS comment at the top of styles.css.</p>",
        SHOP, GUIDE + SHOPCSS,
        ["Try it. The page follows the plan: ivory page, maroon text and the Georgia font.", "Change <code>ivory</code> to <code>white</code> in the <code>body</code> rule and press Run. Does the page still match the plan?"],
        [("/* Style guide ... */", "Your plan, in a comment.")], terms=[T9["Style guide"], T9["Palette"]], image=img("css-style-guide", ALT9["guide"])),
  learn("Add an accent colour",
        "<p>An <strong>accent colour</strong> is a bright colour for the parts you want people to notice, such as a button.</p>" + terms(1) +
        "<p>Use it in only a few places. If everything is bright, nothing stands out.</p>",
        SHOP, SHOPCSS + r("button", "padding: 10px 20px;", "background-color: gold;"),
        ["Try it. Your eye goes to the gold button.", "Add <code>background-color: gold;</code> to an <code>h1</code> rule and a <code>p</code> rule, then press Run. Now the button does not stand out."],
        [("button { background-color: gold; }", "An accent colour on a button.")], terms=[T9["Accent colour"]], remember=REM9[1]),
  quiz("What should you do first when you restyle a page?", ["Choose the colours and fonts", "Plan the colours and fonts", "Pick your colours and fonts"], ["Add a hover effect", "Style the smallest button", "Delete the HTML", "Print the page", "Add ten more pictures"],
       "A plan helps the parts of the page look good together."),
  quiz("Where does an accent colour work best?", ["On one button", "On a button", "On the main button"], ["On every paragraph", "On the whole page", "On all the text", "On every box and heading", "On nothing at all"],
       "An accent stands out because it is used in only a few places."),
  predict(["<h1>Zoo</h1>", "<p>Open today.</p>", "<button>Tickets</button>"], r("body", "color: green;") + r("button", "background-color: gold;"),
          "Green heading, green text and a gold button", ["Green heading, black text and a gold button", "Black text on a gold page", "Everything is gold", "A green button on a gold page", "Green heading, gold text and a grey button"],
          "The heading and the paragraph take their colour from body. The gold accent is only on the button."),
  fill("Complete the CSS to match the plan: teal text, Verdana font, orange accent.",
       ["body {", "  [[color]]: teal;", "  [[font-family]]: Verdana;", "}", "button {", "  background-color: [[orange]];", "}"], ["teal", "font-size", "background"],
       "The text colour and the font go on body. The accent goes on the button."),
  task("Spot the bug: off the plan",
       "<p>Read the style guide in the comment. Two values in the CSS do not match it. Fix them.</p>",
       CAFE, PLAN + r("body", *VERDANA, "color: purple;") + r("button", "background-color: silver;"),
       PLAN + r("body", *VERDANA, "color: darkgreen;") + r("button", "background-color: gold;"),
       "Check the Text line and the Accent line of the plan.",
       [shows("p", "color", "darkgreen", "The text is darkgreen", "The plan says <code>Text: darkgreen</code>. Change the <code>color</code> in the <code>body</code> rule."),
        shows("button", "background-color", "gold", "The button is gold", "The plan says <code>Accent: gold</code>. Change the button's <code>background-color</code>.")]),
  task("Your turn: plan it, then do it",
       "<p>Choose a look for the Smoothie Bar. The Goal shows one idea. Yours can be different.</p><ul><li>Write your <strong>style guide</strong> in a CSS comment</li>"
       "<li><code>body</code>: <code>font-family</code>, <code>color</code> and <code>background-color</code></li><li><code>button</code>: your accent colour as the <code>background-color</code></li></ul>"
       "<p>Make sure the text is easy to read.</p>",
       CAFE, [""],
       ["/* Style guide", "   Page: honeydew", "   Text: darkgreen", "   Accent: gold", "   Font: Verdana */"] + r("body", *VERDANA, "color: darkgreen;", "background-color: honeydew;") + r("button", "padding: 10px 20px;", "background-color: gold;"),
       "Start with /* Style guide */. Then write a body rule and a button rule.",
       [comment_check(), rule("body", "font-family", label="The body rule sets the font"), rule("body", "color", label="The body rule sets the text colour"),
        rule("body", "background-color", label="The body rule sets the page colour"), rule("button", "background-color", label="The button has an accent colour"),
        easy("p", "The text is easy to read (4.5:1)"), easy("button", "The button text is easy to read (4.5:1)")]))

# ---------- Lesson 2: makeover 1 ----------
MIX = ["<h1>Book Club</h1>", "<p>We read every week.</p>", '<p>', '  <a href="#">Join</a>', '</p>', "<button>Sign up</button>"]
lesson("makeover-1", "Makeover 1: Bright and Friendly",
  "Style a plain page from top to bottom, starting with the body rule.",
  learn("Start with body",
        "<p>Write the <code>body</code> rule first. These <strong>base styles</strong> set the look of the whole page.</p>"
        "<p>Most text inside <code>body</code> takes the same colour and font. We say it <strong>inherits</strong> them.</p>" + terms(2),
        MIX, r("body", "font-family: monospace;", "color: green;"),
        ["Try it. The heading and the paragraph are green, and they use the new font.", "Look at the link. It has the new font but not the green colour.", "Look at the button. It keeps its own font and colour.",
         "Add the rule <code>a { color: green; }</code> and press Run."],
        [("body { color: green; }", "Text on the page inherits green.")], terms=[T9["Base styles"], T9["Inherit"]], image=img("css-inherit", ALT9["inherit"])),
  learn("Big parts, then details",
        "<p>Next, style the big parts: the header and the cards. Do the small details last: links, buttons and corners.</p>"
        "<p>Press Run after every rule. If something looks wrong, you know which rule did it.</p>",
        CLUB, BODY + HEAD + ROW,
        ["Try it. The base styles and the big parts are done. The links, the cards and the button are not.", "Add <code>nav a { color: gold; }</code> and press Run. Now you can read the links."],
        [("body, then header, then button", "A good order for a makeover.")], image=img("css-makeover-order", ALT9["order"]), remember=REM9[2]),
  quiz("Which rule is best to write first?", ["The rule for body", "The body rule"], ["The rule for the button", "The rule for button:hover", "The rule for nav a", "The rule for .card", "The rule for .badge", "The rule for the footer"],
       "body sets the font and colours that the rest of the page inherits."),
  quiz("The body rule says <code>color: red</code>. Which element is not red?", ["A link", "A link in a paragraph", "A link to another page"], ["A heading", "A paragraph", "A list item", "A span in a paragraph", "A heading in a div"],
       "The browser gives links their own colour, so they need their own rule."),
  predict(["<h1>Farm</h1>", "<p>Fresh eggs.</p>"], r("body", "color: brown;") + r("p", "color: green;"), ["Brown heading and green paragraph", "The heading is brown and the paragraph is green", "A green paragraph under a brown heading"],
          ["Brown heading and brown paragraph", "Green heading and green paragraph", "Green heading and brown paragraph", "Black heading and green paragraph", "Black heading and brown paragraph"],
          "The heading inherits brown from body. The paragraph has its own rule, so it is green."),
  fill("Complete the CSS: base styles first, then the header.", ["[[body]] {", "  color: navy;", "}", "[[header]] {", "  color: white;", "  [[background-color]]: navy;", "}"], ["head", "color", "page"],
       "The tag is header. The head tag holds the title and is not shown on the page."),
  task("Spot the bug: the old button font",
       "<p>The whole page should use the <code>monospace</code> font, but the button does not. Add the font to the <code>button</code> rule.</p>",
       MIX, r("body", "font-family: monospace;") + r("button", "color: green;"), r("body", "font-family: monospace;") + r("button", "color: green;", "font-family: monospace;"),
       "Buttons do not inherit the font from body.",
       [shows("p", "font-family", "monospace", "The page text uses monospace", "Keep <code>font-family: monospace;</code> in the <code>body</code> rule."),
        shows("button", "font-family", "monospace", "The button uses monospace", "Add <code>font-family: monospace;</code> to the <code>button</code> rule.")]),
  task("Makeover 1, part 1: base and header",
       "<p>The Pet Club page has no CSS yet. Start with these rules:</p><ul><li><code>body</code>: a <code>font-family</code>, <code>color</code> and <code>background-color</code></li>"
       "<li><code>header</code>: <strong>padding</strong> of <code>10px</code> or more, a <code>background-color</code> and a <code>color</code></li><li><code>nav a</code>: a <code>color</code> that is easy to read</li></ul><p>Use the colours in the Goal, or choose your own.</p>",
       CLUB, [""], BODY + HEAD + LINKS,
       "Write the body rule first, press Run, then write the header rule.",
       [rule("body", "font-family", label="The body rule sets the font"), rule("body", "color", label="The body rule sets the text colour"), rule("body", "background-color", label="The body rule sets the page colour"),
        rule("header", "background-color", label="The header has a background colour"), between("header", "padding-top", 10, 200, "The header has 10px of padding or more", "Add <code>padding: 20px;</code> to the <code>header</code> rule."),
        LINKCOLOUR,
        easy("h1", "The heading is easy to read (4.5:1)"), times(easy("nav a", "The links are easy to read (4.5:1)"), 2)]),
  task("Makeover 1, part 2: cards and button",
       "<p>The base and the header are ready. Finish the page:</p><ul><li><code>.cards</code>: a <strong>flex</strong> row that <strong>wraps</strong>, with a <strong>gap</strong> of <code>10px</code> or more</li>"
       "<li><code>.card</code>: <strong>padding</strong> of <code>10px</code> or more, a <code>background-color</code> and rounded corners</li><li><code>button</code>: your accent colour as the <code>background-color</code></li></ul>",
       CLUB, BODY + HEAD + LINKS, BRIGHT,
       "Do .cards first, then .card, then button.",
       [shows(".cards", "display", "flex", "The cards are in a row", "Add <code>display: flex;</code> to a <code>.cards</code> rule."),
        shows(".cards", "flex-wrap", "wrap", "The cards wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.cards</code> rule."),
        between(".cards", "column-gap", 10, 200, "The gap is 10px or more", "Add <code>gap: 15px;</code> to the <code>.cards</code> rule."),
        times(between(".card", "padding-top", 10, 200, "Each card has 10px of padding or more", "Add <code>padding: 15px;</code> to a <code>.card</code> rule."), 3),
        rule(".card", "background-color", label="The cards have a background colour"),
        times(between(".card", "border-top-left-radius", 1, 500, "The cards have rounded corners", "Add <code>border-radius: 12px;</code> to the <code>.card</code> rule."), 3),
        rule("button", "background-color", label="The button has an accent colour"),
        times(easy(".card p", "The text on the cards is easy to read (4.5:1)"), 3), easy("button", "The button text is easy to read (4.5:1)")]))

# ---------- Lesson 3: makeover 2 ----------
GAME = ["<h1>Game Night</h1>", '<div class="card">', "  <h2>Friday</h2>", "  <p>Bring a friend.</p>", "</div>"]
lesson("makeover-2", "Makeover 2: Dark and Bold",
  "Give the same page a completely different look by changing only the CSS.",
  learn("Same HTML, new CSS",
        "<p>The words on the Pet Club page are fine. Only the look will change. This is a <strong>redesign</strong>.</p>" + terms(1) +
        "<p>You do not touch index.html. You only write a new styles.css.</p>",
        CLUB, DARK,
        ["Try it. It is the same page as Makeover 1, but it looks very different.", "Open the index.html tab. The HTML has not changed.", "Change <code>hotpink</code> to <code>lime</code> in all three places and press Run."],
        [("same index.html, new styles.css", "A new look for the same page.")], terms=[T9["Redesign"]], image=img("css-two-makeovers", ALT9["two"])),
  learn("Colours work in pairs",
        "<p>Text and background colours are a pair. If you make the background dark, dark text gets hard to read.</p>",
        GAME, r("body", "color: navy;", "background-color: black;"),
        ["Try it. The text is there, but you can hardly see it.", "Change <code>color: navy;</code> to <code>color: white;</code> and press Run."],
        [("color: white; background-color: black;", "A pair that is easy to read.")], remember=REM9[3]),
  quiz("You want a new look for a page. Which file do you change?", "styles.css", ["index.html", "Both files", "The picture files", "A new HTML file", "None of them"],
       "The HTML holds the words. The CSS holds the look."),
  quiz("You change a white page to black. What must you check next?", "The text colour", ["The page title", "The file name", "The number of cards", "The words in the links", "The size of the screen"],
       "Dark text on a dark page is hard to read."),
  predict(GAME, r("body", "color: white;", "background-color: black;") + r(".card", "color: black;", "background-color: gold;"), ["A white heading, and a gold card with black text", "A gold card with black text, under a white heading"],
          ["A black heading, and a gold card with white text", "A gold page with black text", "A white heading, and a gold card with white text", "A black page with no text you can see", "A white page with a black card"],
          "The card has its own pair of colours. The heading outside it inherits white from body."),
  fill("Complete the CSS: a dark page with a light card.", ["body {", "  color: [[white]];", "  background-color: [[black]];", "}", "[[.card]] {", "  color: black;", "  background-color: silver;", "}"], ["card", "navy", "#card"],
       "Each background colour has a text colour that stands out from it."),
  task("Spot the bug: lost text",
       "<p>The card was changed to a dark colour. Now nobody can read it. Give the <code>.card</code> rule a light text colour.</p>",
       GAME, r("body", "color: black;", "background-color: white;") + r(".card", "padding: 15px;", "background-color: indigo;"),
       r("body", "color: black;", "background-color: white;") + r(".card", "padding: 15px;", "background-color: indigo;", "color: white;"),
       "The card inherits black from body.",
       [shows(".card", "background-color", "indigo", "The card is still indigo", "Keep <code>background-color: indigo;</code> in the <code>.card</code> rule."),
        easy(".card h2", "The card heading is easy to read (4.5:1)"), easy(".card p", "The card text is easy to read (4.5:1)"), easy("h1", "The page heading is easy to read (4.5:1)")]),
  task("Makeover 2: a new look",
       "<p>Here is the bright Pet Club page. Redesign it. The Goal shows a dark look, but you can choose any style.</p><ul>"
       "<li>Change <strong>every</strong> <code>azure</code>, <code>navy</code> and <code>gold</code> to colours from a new palette</li><li><code>body</code>: change the <code>font-family</code></li><li>Check that all the text is easy to read</li></ul>"
       "<p><strong>Extra challenge:</strong> change the corners of the cards or give them a border.</p>",
       CLUB, BRIGHT, DARK,
       "Choose the page colour first. Then choose a text colour that stands out from it.",
       [lacks("azure", "There is no azure left", "Look for <code>azure</code> in styles.css and change it."), lacks("navy", "There is no navy left", "Look for <code>navy</code> in styles.css. It is used more than once."),
        lacks("gold", "There is no gold left", "Look for <code>gold</code> in styles.css. It is used more than once."), lacks("verdana", "The font is not Verdana", "Choose a new <code>font-family</code> in the <code>body</code> rule."),
        rule("body", "font-family", label="The body rule sets the font"), rule("body", "background-color", label="The body rule sets the page colour"),
        easy("h1", "The heading is easy to read (4.5:1)"), times(easy("nav a", "The links are easy to read (4.5:1)"), 2),
        times(easy(".card p", "The text on the cards is easy to read (4.5:1)"), 3), easy("button", "The button text is easy to read (4.5:1)")]))

# ---------- Lesson 4: check it ----------
NOWRAP = r(".cards", "display: flex;", "gap: 15px;", "margin: 20px 0;")
FAINT = r(".card", "width: 110px;", "padding: 15px;", "color: silver;", "background-color: white;")
GOODCARD = r(".card", "width: 110px;", "padding: 15px;", "color: navy;", "background-color: white;")
lesson("check-your-page", "Check Your Page",
  "Test a page for contrast, phone width, hover and keyboard focus, then fix what you find.",
  learn("Check the colours and the width",
        "<p>A page is not finished until you test it. Start with two checks:</p><ul><li><strong>Contrast:</strong> is all the text easy to read?</li><li><strong>Phone width:</strong> does the page still fit?</li></ul>"
        "<p>A page that works well on every screen is <strong>responsive</strong>.</p>" + terms(1),
        CLUB, BODY + HEAD + LINKS + ROW + CARD,
        ["Try it. Press the <strong>Phone</strong> button above the preview. The cards move to a new line.", "Delete the <code>flex-wrap: wrap;</code> line and press Run. On a phone, the cards get squashed."],
        [("flex-wrap: wrap;", "Lets the cards fit a phone.")], terms=[T9["Responsive"]], image=img("css-page-checks", ALT9["checks"])),
  learn("Check the mouse and the keyboard",
        "<p>Now test the links and buttons:</p><ul><li><strong>Hover:</strong> move the mouse over each one. Does it change?</li><li><strong>Focus:</strong> press <strong>Tab</strong>. Can you see which one is selected?</li></ul>"
        "<p>A page that everyone can use is <strong>accessible</strong>.</p>" + terms(1),
        CLUB, BRIGHT + r("button:hover", "background-color: orange;") + r("a:focus, button:focus", RING),
        ["Try it. Move your mouse over the button (on a phone, tap it).", "Click the words Pet Club in the preview, then press <strong>Tab</strong> a few times. An orange outline shows where you are."],
        [("a:focus, button:focus { }", "One rule for links and buttons.")], terms=[T9["Accessible"]], remember=REM9[4]),
  quiz("Which contrast ratio is high enough for normal-size text?", ["5:1", "7:1"], ["1:1", "2:1", "3:1", "4:1", "1.5:1"], "Normal-size text needs at least 4.5:1."),
  quiz("How can you test a page without a mouse?", "Press the Tab key", ["Press the Print key", "Make the text bigger", "Close the browser", "Turn off the sound", "Rename the file"],
       "Tab moves from one link or button to the next. A focus style shows where you are."),
  predict(['<div class="row">', "  <p>One</p>", "  <p>Two</p>", "  <p>Three</p>", "</div>"], r(".row", "display: flex;", "flex-wrap: wrap;") + r("p", "width: 800px;", "background-color: gold;"),
          "Each gold box is on its own line", ["All three boxes are in one row", "The boxes are squashed side by side", "Only the first box shows", "Two boxes share a line", "The boxes are on top of each other"],
          "The boxes are too wide to share a line, so each one wraps to a new line."),
  fill("Complete the rules: hover and focus styles for a button.", ["button:[[hover]] {", "  background-color: orange;", "}", "button:[[focus]] {", "  [[outline]]: 3px solid blue;", "}"], ["tab", "mouse", "underline"],
       "hover is for the mouse and focus is for the keyboard."),
  task("Fix it: contrast and phone width",
       "<p>This page fails two checks. The text on the cards is too pale, and the cards are squashed on a phone. Press <strong>Phone</strong> to see it. Fix both.</p>",
       CLUB, BODY + HEAD + LINKS + NOWRAP + FAINT + BTN, BODY + HEAD + LINKS + ROW + GOODCARD + BTN,
       "Change one line in .card and add one line to .cards.",
       [times(easy(".card h2", "The card headings are easy to read (4.5:1)"), 3), times(easy(".card p", "The text on the cards is easy to read (4.5:1)"), 3),
        shows(".cards", "display", "flex", "The cards are still in a row", "Keep <code>display: flex;</code> in the <code>.cards</code> rule."),
        shows(".cards", "flex-wrap", "wrap", "The cards wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.cards</code> rule."),
        {"type": "at_width", "width": 320, "selector": ".card", "prop": "width", "min": 100, "count": 3, "label": "The cards are not squashed on a phone",
         "fail": "On a phone the cards are too thin. Let them wrap and keep their <code>width</code>."}]),
  task("Your turn: mouse and keyboard",
       "<p>The links and the button work, but they do not show it. Add:</p><ul><li><code>button:hover</code>: a new <code>background-color</code></li><li><code>button:focus</code>: an <strong>outline</strong></li><li><code>nav a:focus</code>: an <strong>outline</strong></li></ul>",
       CLUB, BRIGHT, BRIGHT + r("button:hover", "background-color: orange;") + r("button:focus", RING) + r("nav a:focus", RING),
       "An outline needs a width, a style and a colour: outline: 3px solid orange;",
       [hover("button", "background-color", "the button", "Add <code>background-color: orange;</code> to a <code>button:hover</code> rule.", label="The button changes colour (button:hover)"),
        rule("button:focus", "outline", contains="px", label="The selected button has an outline (button:focus)"),
        rule("nav a:focus", "outline", contains="px", label="The selected link has an outline (nav a:focus)")]))

# ---------- Lesson 5: final quiz, project and certificate ----------
def stall(name, alt, title, text):
    return ['  <div class="card">', f'    <img src="{name}"', f'      alt="{alt}">', f"    <h2>{title}</h2>", f"    <p>{text}</p>", "  </div>"]

FAIR = (["<header>", "  <h1>Science Fair</h1>", "  <nav>", '    <a href="#">Home</a>', '    <a href="#">Map</a>', "  </nav>", "</header>", '<div class="cards">']
        + stall("rocket.png", "A rocket", "Space", "Launch at 2pm") + stall("robot.png", "A robot", "Robots", "Meet Robo") + stall("tree.png", "A tree", "Nature", "Plant a seed")
        + ["</div>", "<button>Get a ticket</button>"])
PIC = r("img", "width: 100px;")
lesson("section-9-quiz-and-project", "Final Quiz and Project",
  "Check what you learned in all nine sections, give a page your own makeover, then print your certificate.",
  {"type": "learn", "title": "Final review",
   "html": "<p>You have reached the last lesson of CSS Basic.</p><ol><li>Answer eight quiz questions about the whole course.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the final project: your own page makeover.</li></ol>"
           "<p>For the project, use the same steps as before: plan, style, check and fix.</p>",
   "image": img("css-makeover-loop", ALT9["loop"]), "remember": REM9[5]},
  quiz("In <code>h1 { color: red; }</code>, which part is the property?", "color", ["h1", "red", "{ }", ";", "color: red;"], "The property is what you change. The value, red, is its setting."),
  quiz("Which selector picks every element with <code>class=\"note\"</code>?", ".note", ["#note", "note", "*note", "note.", "@note"], "A class selector starts with a dot. An id selector starts with #."),
  quiz("The page text is 16px. How big is <code>2rem</code>?", "32px", ["2px", "16px", "18px", "162px", "8px"], "rem means times the size of the page text. 2 x 16px is 32px."),
  quiz("Which property adds space inside a box, between the border and the text?", "padding", ["margin", "gap", "width", "border", "line-height"], "Padding is inside the border. Margin is outside it."),
  quiz("True or false? Pale yellow text on a white page has good contrast.", "False", ["True"], "Both colours are very light, so the text is hard to read."),
  quiz("Which value makes a background picture fill the whole box?", "cover", ["contain", "repeat", "center", "none", "full"], "background-size: cover fills the box. Parts of the picture may be cut off."),
  quiz("Which line makes a colour change smooth?", "transition: 0.3s;", ["transform: 0.3s;", "smooth: 0.3s;", "cursor: 0.3s;", "hover: 0.3s;", "display: 0.3s;"], "transition sets how long the change takes."),
  quiz("Which line puts the children of a box in a row?", "display: flex;", ["display: block;", "text-align: center;", "position: row;", "display: none;", "flex: row;"], "display: flex goes on the parent. Its children line up side by side."),
  fill("Complete the base styles and the accent.", ["[[body]] {", "  [[font-family]]: Verdana;", "}", "button {", "  [[background-color]]: gold;", "}"], ["header", "font-size", "color"],
       "The font goes on body. The accent is the background colour of the button."),
  fill("Complete the rule for a row of cards that works on a phone.", [".cards {", "  display: [[flex]];", "  [[flex-wrap]]: wrap;", "  [[gap]]: 15px;", "}"], ["block", "wrap", "space"],
       "The cards move to a new line when the row is full."),
  task("Final project: your own makeover",
       "<p>Give the Science Fair page a makeover. The Goal shows one idea. Choose your own colours and fonts.</p><ul>"
       "<li>Write your <strong>style guide</strong> in a CSS comment</li><li><code>body</code>: <code>font-family</code>, <code>color</code> and <code>background-color</code></li>"
       "<li><code>header</code>: <strong>padding</strong> of <code>10px</code> or more and a <code>background-color</code></li><li><code>nav a</code>: a <code>color</code></li>"
       "<li><code>.cards</code>: a <strong>flex</strong> row that <strong>wraps</strong>, with a <strong>gap</strong> of <code>10px</code> or more</li>"
       "<li><code>.card</code>: <strong>padding</strong> of <code>10px</code> or more, and rounded corners</li><li><code>button</code>: a <code>background-color</code>, a new one for <code>:hover</code>, and an <strong>outline</strong> for <code>:focus</code></li></ul>"
       "<p>All the text must be easy to read. Test it with the Phone button.</p><p><strong>Extra challenge:</strong> add a gradient, a shadow or a transition.</p>",
       FAIR, PIC,
       ["/* Style guide", "   Page: lavender", "   Text: indigo", "   Accent: orange", "   Font: Verdana */"]
       + r("body", *VERDANA, "color: indigo;", "background-color: lavender;") + r("header", "padding: 20px;", "border-radius: 12px;", "color: white;", "background-color: indigo;")
       + r("nav a", "margin-right: 15px;", "color: orange;") + ROW + r(".card", "padding: 15px;", "border-radius: 12px;", "background-color: white;", "text-align: center;") + PIC
       + r("button", *PRESS, "color: black;", "background-color: orange;", "transition: 0.3s;") + r("button:hover", "background-color: gold;") + r("button:focus", "outline: 3px solid indigo;"),
       "Do one rule at a time, in this order: body, header, nav a, .cards, .card, button.",
       [{**comment_check(), "label": "Your style guide is in a CSS comment"}, rule("body", "font-family", label="The body rule sets the font"), rule("body", "color", label="The body rule sets the text colour"), rule("body", "background-color", label="The body rule sets the page colour"),
        rule("header", "background-color", label="The header has a background colour"), between("header", "padding-top", 10, 200, "The header has 10px of padding or more", "Add <code>padding: 20px;</code> to the <code>header</code> rule."),
        LINKCOLOUR,
        shows(".cards", "display", "flex", "The cards are in a row", "Add <code>display: flex;</code> to a <code>.cards</code> rule."), shows(".cards", "flex-wrap", "wrap", "The cards wrap", "Add <code>flex-wrap: wrap;</code> to the <code>.cards</code> rule."),
        between(".cards", "column-gap", 10, 200, "The gap is 10px or more", "Add <code>gap: 15px;</code> to the <code>.cards</code> rule."),
        times(between(".card", "padding-top", 10, 200, "Each card has 10px of padding or more", "Add <code>padding: 15px;</code> to a <code>.card</code> rule."), 3),
        times(between(".card", "border-top-left-radius", 1, 500, "The cards have rounded corners", "Add <code>border-radius: 12px;</code> to the <code>.card</code> rule."), 3),
        rule("button", "background-color", label="The button has a background colour"),
        hover("button", "background-color", "the button", "Add <code>background-color: gold;</code> to a <code>button:hover</code> rule.", label="The button changes colour (button:hover)"),
        rule("button:focus", "outline", contains="px", label="The selected button has an outline (button:focus)"),
        easy("h1", "The heading is easy to read (4.5:1)"), times(easy("nav a", "The links are easy to read (4.5:1)"), 2), times(easy(".card p", "The text on the cards is easy to read (4.5:1)"), 3), easy("button", "The button text is easy to read (4.5:1)")], project=True),
  {"type": "learn", "title": "What next?",
   "html": "<p>Well done! You finished CSS Basic. You can now take a plain page and give it any look you like.</p><ul>"
           "<li>Go on to <a href=\"../html-course-2/index.html\">HTML and CSS Advanced</a> to build a whole website.</li>"
           "<li>Use the <a href=\"../tools/html-css-js-editor.html\">HTML, CSS and JavaScript Editor</a> to make your own pages.</li></ul>"
           "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"},
  certificate=True, certificate_text="and gave a whole web page a makeover using only CSS.")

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
    json.dump({"lessons": lessons}, open(CC / "section-9.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "section-9.json", "a").write("\n")
    print("lessons", len(lessons))
