"""Builds content/css-course/notes-9.json (CSS Basic Section 9 notes; key word cards, alt text and Remember points come from
make_css_section9.py). Run: python3 scripts/make_css_notes9.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section9 import T9, ALT9, REM9, CC, CSS, RING, r   # noqa: E402
from make_css_section2 import page   # noqa: E402
from make_css_notes5 import example, practise   # noqa: E402


def concept(cid, title, intro, words, steps, diagram, key, ex, mistakes, rem, practice):
    return {"id": cid, "lesson": cid, "title": title, "intro": f"<p>{intro}</p>",
            "terms": [{"term": T9[n]["word"], "say": T9[n]["say"]} for n in words], "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT9[key]}], "example": ex,
            "mistakes": [{"wrong": w, "why": y, "right": g} for w, y, g in mistakes], "remember": REM9[rem], "practice": practice}


SWIM = page(["<h1>Swim Club</h1>", "<p>Lessons for all ages.</p>", "<button>Book now</button>"])
MUSIC = page(["<header>", "  <h1>Music Room</h1>", '  <a href="#">Songs</a>', "</header>", "<p>Learn the drums.</p>", "<button>Start</button>"])
FILM = page(["<h1>Film Night</h1>", '<div class="card">', "  <h2>Space Race</h2>", "  <p>Starts at 7.</p>", "</div>"])
MENU = page(['<div class="cards">', "  <p>Soup</p>", "  <p>Pasta</p>", "  <p>Salad</p>", "  <p>Cake</p>", "</div>", "<button>Order</button>"])

SEA = ["/* Style guide", "   Page: azure", "   Text: navy", "   Accent: orange */"]
SEABODY = r("body", "color: navy;", "background-color: azure;")
ORANGE = r("button", "background-color: orange;")
BASE = r("body", "font-family: monospace;", "color: maroon;", "background-color: seashell;")
TOP = r("header", "padding: 20px;", "color: white;", "background-color: maroon;")
LINK = r("a", "color: gold;")
GO = r("button", "font-family: monospace;", "background-color: gold;")
LIGHT = r("body", "color: navy;", "background-color: white;")
NIGHT = r("body", "color: white;", "background-color: black;")
PAD = "padding: 15px;"
ROW = r(".cards", "display: flex;", "gap: 10px;")
WRAP = r(".cards", "display: flex;", "gap: 10px;", "flex-wrap: wrap;")
FOOD = ["width: 90px;", PAD, "background-color: skyblue;"]

concepts = [
 concept("plan-a-style", "Plan a style",
  "Before you write CSS, choose how the page should look. A <strong>style guide</strong> lists the colours, fonts and spacing. Keep the <strong>palette</strong> small, and use one <strong>accent colour</strong> for the parts people should notice.",
  ["Style guide", "Palette", "Accent colour"],
  ["Choose a page colour and a text colour that are easy to read together.", "Choose one bright accent colour for buttons.", "Choose one or two fonts, and one size for the spacing.", "Write the plan in a CSS comment at the top of styles.css."],
  "css-style-guide", "guide",
  example("a page that follows its plan", "then change the accent in the plan and in the button rule, and press Run.", SWIM, SEA + SEABODY + ORANGE,
          ["The comment is only for people. The browser skips it.", "Each value in the plan is used in a rule."]),
  [("// Style guide", "CSS comments go between slash star and star slash.", "/* Style guide */"), ("p, h1, button {\n  background-color: orange;\n}", "The accent is everywhere, so nothing stands out.", "button {\n  background-color: orange;\n}")],
  1,
  [practise("Easy", "Add the accent", "The plan says the accent is orange. Give the button that background colour.", SWIM, SEA + SEABODY, SEA + SEABODY + ORANGE, "Start a button rule."),
   practise("Medium", "Follow the plan", "The plan is ready. Write the <code>body</code> rule and the <code>button</code> rule.", SWIM, SEA, SEA + SEABODY + ORANGE, "Page is the background-color of body. Text is its color."),
   practise("Challenge", "Match the plan", "Two values do not match the plan. Fix them.", SWIM, SEA + r("body", "color: navy;", "background-color: pink;") + r("button", "background-color: silver;"), SEA + SEABODY + ORANGE, "Compare each line of the plan with the rules.")]),
 concept("makeover-1", "Makeover 1: start with body",
  "Write the <strong>base styles</strong> first, in the <code>body</code> rule. Most text <strong>inherits</strong> them. Then style the big parts, such as the header. Do links, buttons and other details last.",
  ["Base styles", "Inherit"],
  ["Write the <code>body</code> rule: font, text colour and page colour.", "Style the big parts, such as <code>header</code> and the cards.", "Give links and buttons their own rules.", "Press Run after every rule."],
  "css-makeover-order", "order",
  example("a page built in order", "then delete the <code>a</code> rule and press Run.", MUSIC, BASE + TOP + LINK + GO,
          ["The paragraph inherits its colour and font from <code>body</code>.", "Without the <code>a</code> rule, the link goes back to its own colour and is hard to read."]),
  [("head {\n  background-color: navy;\n}", "The head tag is not shown on the page. The tag for the top part is <code>header</code>.", "header {\n  background-color: navy;\n}"), ("body { color: gold; }", "This does not change links. They keep their own colour.", "a { color: gold; }")],
  2,
  [practise("Easy", "Base styles", "Make the page text <code>maroon</code> and the page colour <code>seashell</code>. Use one rule.", MUSIC, [""], r("body", "color: maroon;", "background-color: seashell;"), "Both lines go in the body rule."),
   practise("Medium", "Style the header", "Give the header <code>20px</code> of padding, a <code>maroon</code> background and <code>white</code> text. Make the link <code>gold</code>.", MUSIC, BASE, BASE + TOP + LINK, "You need a header rule and an a rule."),
   practise("Challenge", "Fix the header", "The header should be maroon with a gold link. Fix both mistakes.", MUSIC, BASE + r("head", "padding: 20px;", "color: white;", "background-color: maroon;") + r("link", "color: gold;"), BASE + TOP + LINK, "Both mistakes are in the selectors.")]),
 concept("makeover-2", "Makeover 2: a new look",
  "In a <strong>redesign</strong>, the words stay the same and the look changes. You only change styles.css. Text and background colours work in pairs, so change them together.",
  ["Redesign"],
  ["Leave index.html as it is.", "Choose a new palette and font.", "Change the page colour, then its text colour.", "Check the text on every card, link and button."],
  "css-two-makeovers", "two",
  example("a dark film page", "then change <code>black</code> to <code>white</code> and press Run. Which text is lost?", FILM, NIGHT + r(".card", PAD, "color: black;", "background-color: gold;"),
          ["The page has one pair of colours: white on black.", "The card has its own pair: black on gold.", "If the page turns white, the white heading is lost."]),
  [("body {\n  background-color: black;\n}", "The text is still black, so it is lost.", "body {\n  color: white;\n  background-color: black;\n}"), ('<h1 style="color: white;">', "This changes the HTML. Keep the look in styles.css.", "h1 { color: white; }")],
  3,
  [practise("Easy", "Go dark", "Change the page to <code>white</code> text on a <code>black</code> background.", FILM, LIGHT, NIGHT, "Change the two values in the body rule."),
   practise("Medium", "A card with its own pair", "The page is dark. Give the card a <code>gold</code> background and <code>black</code> text.", FILM, NIGHT, NIGHT + r(".card", "color: black;", "background-color: gold;"), "Write both colours in one .card rule."),
   practise("Challenge", "Find the lost text", "The heading and the card text are both hard to read. Fix two colours.", FILM, r("body", "color: navy;", "background-color: black;") + r(".card", PAD, "color: yellow;", "background-color: white;"),
            NIGHT + r(".card", PAD, "color: navy;", "background-color: white;"), "Change the text colours and keep the backgrounds.")]),
 concept("check-your-page", "Check your page",
  "Test every page before you finish. A <strong>responsive</strong> page fits every screen. An <strong>accessible</strong> page can be used by everyone, with a mouse or a keyboard.",
  ["Responsive", "Accessible"],
  ["Contrast: read all the text. Normal-size text needs at least 4.5:1.", "Phone width: press the Phone button and look for squashed boxes.", "Hover: move the mouse over every link and button.", "Focus: press Tab and look for a clear outline."],
  "css-page-checks", "checks",
  example("a menu that passes the checks", "then press <strong>Phone</strong> above the preview.", MENU, WRAP + r("p", *FOOD) + r("button:hover", "background-color: gold;") + r("button:focus", RING),
          ["The boxes keep their width and move to a new line.", "The button turns gold under the mouse and gets an outline with the Tab key."]),
  [("button:focus {\n  outline: none;\n}", "Now keyboard users cannot see where they are.", "button:focus {\n  outline: 3px solid orange;\n}"), ("button: hover { color: red; }", "There is no space after the colon.", "button:hover { color: red; }")],
  4,
  [practise("Easy", "Fit the phone", "The boxes get squashed on a phone. Let them wrap.", MENU, ROW + r("p", *FOOD), WRAP + r("p", *FOOD), "Add one line to the .cards rule."),
   practise("Medium", "Hover and focus", "Make the button <code>gold</code> on hover, and give it an <code>orange</code> outline on focus.", MENU, WRAP + r("p", *FOOD), WRAP + r("p", *FOOD) + r("button:hover", "background-color: gold;") + r("button:focus", RING), "You need two rules, one for hover and one for focus."),
   practise("Challenge", "Pass the checks", "The food names are too pale, the boxes do not wrap, and the outline is missing. Fix all three.", MENU, ROW + r("p", *FOOD, "color: silver;") + r("button:focus", "outline: none;"),
            WRAP + r("p", *FOOD, "color: navy;") + r("button:focus", RING), "Do one check at a time: contrast, phone, then Tab.")]),
]

notes = {"title": "Section 9 Notes: Page Makeover",
         "summary": "Detailed notes for Section 9 of CSS Basic: planning a style, base styles and inheritance, giving the same page a new look, and checking contrast, phone width, hover and focus, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        for b in [c["example"]] + c["practice"]:
            blocks = [b.get(k) for k in ("code", "starter", "solution")] + [(b.get(k) or {}).get(CSS) for k in ("files", "solution_files")]
            for line in (x for bl in blocks if bl for x in bl):
                if len(line) > 30:
                    print("LONG", c["id"], repr(line))
        for m in c["mistakes"]:
            for line in (m["wrong"] + "\n" + m["right"]).split("\n"):
                if len(line) > 30:
                    print("LONG mistake", c["id"], repr(line))
    json.dump(notes, open(CC / "notes-9.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-9.json", "a").write("\n")
    print("concepts", len(concepts))
