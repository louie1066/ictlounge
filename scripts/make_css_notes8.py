"""Builds content/css-course/notes-8.json (CSS Basic Section 8 notes; key word cards, alt text and Remember points come from
make_css_section8.py). Run: python3 scripts/make_css_notes8.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section8 import T8, ALT8, REM8, CC, CSS, PIN, SPREAD, r   # noqa: E402
from make_css_section2 import page   # noqa: E402
from make_css_notes5 import example, practise   # noqa: E402


def concept(cid, title, intro, words, steps, diagram, key, ex, mistakes, rem, practice):
    return {"id": cid, "lesson": cid, "title": title, "intro": f"<p>{intro}</p>",
            "terms": [{"term": T8[n]["word"], "say": T8[n]["say"]} for n in words], "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT8[key]}], "example": ex,
            "mistakes": [{"wrong": w, "why": y, "right": g} for w, y, g in mistakes], "remember": REM8[rem], "practice": practice}


def kids(cls, *words):
    return page([f'<div class="{cls}">'] + [f"  <p>{w}</p>" for w in words] + ["</div>"])


WORDS = page(["<h2>Fruit</h2>", "<span>Apple</span>", "<span>Pear</span>", '<p class="ad">Sale!</p>', "<p>Eat well.</p>"])
CLUB = page(["<h1>Art Club</h1>", '<img src="star.svg"', '  alt="A star">', '<p class="box">Room 5</p>'])
DAYS = kids("days", "Mon", "Tue", "Wed")
SIZES = kids("sizes", "S", "M", "L", "XL", "2XL", "3XL")
CARD = page(['<div class="card">', '  <img src="robot.png"', '    alt="A robot">', "  <span>Sale</span>", "</div>"])
BLUE, GOLD, GREY = "background-color: skyblue;", "background-color: gold;", "background-color: silver;"
P = r("p", "padding: 15px;", "border: 1px solid;", GOLD)
WIDE = r("p", "width: 120px;", "margin: 0;", GOLD)
PIC = r("img", "width: 200px;")
TAG = ["padding: 5px;", GOLD]

concepts = [
 concept("display-types", "Display types",
  "Every element has a <code>display</code> value. <strong>Block</strong> elements fill a whole line. <strong>Inline</strong> elements sit side by side in a line of text. You can change the value, or use <code>none</code> to hide an element.",
  ["display", "block", "inline", "inline-block", "display: none"],
  ["Decide how the element should sit: on its own line, or side by side.", "For its own line, use <code>block</code>.", "For side by side with a width, use <code>inline-block</code>.", "To hide it, use <code>none</code>."],
  "css-display-types", "display",
  example("two boxes side by side", "then change <code>inline-block</code> to <code>block</code> and press Run.", WORDS, r("span", "display: inline-block;", "width: 90px;", BLUE),
          ["Apple and Pear are side by side, and each one is 90px wide.", "With <code>block</code>, each one starts on a new line."]),
  [("span { width: 90px; }", "A span is inline, so it ignores the width.", "span {\n  display: inline-block;\n  width: 90px;\n}"), ("display: hidden;", "The value that hides an element is <code>none</code>.", "display: none;")],
  1,
  [practise("Easy", "Hide the advert", "Hide the element with the class <code>ad</code>.", WORDS, r("span", BLUE), r("span", BLUE) + r(".ad", "display: none;"), "Use display: none in an .ad rule."),
   practise("Medium", "Same size", "Make both spans <code>120px</code> wide and keep them side by side.", WORDS, r("span", BLUE), r("span", BLUE, "display: inline-block;", "width: 120px;"), "Change the display value, then add the width."),
   practise("Challenge", "Fix the page", "The spans should fill a line each and the advert should be hidden. Fix both mistakes.", WORDS, r("span", "display: inline;", BLUE) + r(".ad", "display: hide;"), r("span", "display: block;", BLUE) + r(".ad", "display: none;"), "Both mistakes are display values.")]),
 concept("centring-things", "Centring things",
  "To centre <strong>text</strong>, use <code>text-align: center</code>. To centre a <strong>box</strong>, give it a width and use <code>margin: 0 auto</code>. A <strong>picture</strong> must be a block first.",
  ["Centring"],
  ["Ask: am I centring text, a box or a picture?", "Text: add <code>text-align: center</code>.", "Box: add a <code>width</code> and <code>margin: 0 auto</code>.", "Picture: add <code>display: block</code> and <code>margin: 0 auto</code>."],
  "css-centring-ways", "centre",
  example("a centred club page", "then delete <code>display: block;</code> and press Run.", CLUB, r("h1", "text-align: center;") + r("img", "display: block;", "width: 100px;", "margin: 0 auto;"),
          ["The heading text and the star are in the middle.", "Without <code>display: block</code>, the star moves to the left."]),
  [("margin: center;", "The value for margin is <code>auto</code>.", "margin: 0 auto;"), ("img { text-align: center; }", "text-align works on what is inside an element. A picture has no text inside.", "img {\n  display: block;\n  margin: 0 auto;\n}")],
  2,
  [practise("Easy", "Centre the heading", "Put the heading text in the middle.", CLUB, r("img", "width: 100px;"), r("img", "width: 100px;") + r("h1", "text-align: center;"), "Use text-align."),
   practise("Medium", "Centre the box", "Make the box <code>200px</code> wide and put it in the middle. Centre its text too.", CLUB, r("img", "width: 100px;") + r(".box", GOLD), r("img", "width: 100px;") + r(".box", GOLD, "width: 200px;", "margin: 0 auto;", "text-align: center;"), "The box needs a width before auto can work."),
   practise("Challenge", "Fix the picture", "The star should be in the middle. Fix both mistakes.", CLUB, r("img", "width: 100px;", "display: inline;", "margin: auto 0;"), r("img", "width: 100px;", "display: block;", "margin: 0 auto;"), "Check the display value and the order of the margin values.")]),
 concept("a-row-of-boxes", "A row of boxes",
  "<strong>Flexbox</strong> puts boxes side by side. Write <code>display: flex</code> on the parent, and its children become flex items in a row. Add <code>gap</code> for space between them.",
  ["display: flex", "Flex container", "Flex item", "gap"],
  ["Find the parent of the boxes.", "Add <code>display: flex</code> to the parent.", "Add <code>gap</code> to the parent for space between the boxes.", "Style the boxes in their own rule."],
  "css-flex-row", "flex",
  example("three days in a row", "then change the <code>gap</code> and press Run.", DAYS, r(".days", "display: flex;", "gap: 20px;") + P,
          ["Mon, Tue and Wed are side by side.", "There are 20px between them, but not before Mon."]),
  [("p { display: flex; }", "Flex goes on the parent of the boxes.", ".days { display: flex; }"), ("display: row;", "The value is <code>flex</code>.", "display: flex;")],
  3,
  [practise("Easy", "Make a row", "Put the three days in a row.", DAYS, P, P + r(".days", "display: flex;"), "Start a .days rule."),
   practise("Medium", "Add space", "Put the days in a row with <code>30px</code> between them.", DAYS, P, P + r(".days", "display: flex;", "gap: 30px;"), "Use gap on the parent."),
   practise("Challenge", "Fix the row", "The days should be in a row with 10px between them. Fix both mistakes.", DAYS, r(".day", "display: flex;", "gap: 10;") + P, r(".days", "display: flex;", "gap: 10px;") + P, "Check the class name in the HTML and the unit.")]),
 concept("lining-up-boxes", "Lining up boxes",
  "<code>justify-content</code> places the items along the row, from left to right. <code>align-items</code> lines them up from top to bottom. Use both with <code>center</code> to put something in the exact middle.",
  ["justify-content", "space-between", "align-items"],
  ["Start with <code>display: flex</code> on the parent.", "Choose left to right with <code>justify-content</code>.", "Choose top to bottom with <code>align-items</code>.", "To see the top to bottom change, give the parent a <code>height</code>."],
  "css-flex-align", "align",
  example("boxes in the exact middle", "then change <code>center</code> to <code>flex-end</code> in one line and press Run.", DAYS,
          r(".days", "display: flex;", "height: 200px;", "justify-content: center;", "align-items: center;", GREY) + P,
          ["The boxes are in the middle of the grey area.", "<code>justify-content: flex-end</code> moves them right.", "<code>align-items: flex-end</code> moves them down."]),
  [("align-item: center;", "The property ends with an s.", "align-items: center;"), ("justify-content: right;\nalign-items: bottom;", "Use <code>flex-end</code> for the end of the row and for the bottom.", "justify-content: flex-end;\nalign-items: flex-end;")],
  4,
  [practise("Easy", "In the middle", "Move the boxes to the middle, from left to right.", DAYS, r(".days", "display: flex;", GREY) + P, r(".days", "display: flex;", GREY, "justify-content: center;") + P, "Use justify-content."),
   practise("Medium", "End to end", "Spread the days from one end to the other.", DAYS, r(".days", "display: flex;", GREY) + P, r(".days", "display: flex;", GREY, *SPREAD) + P, "The value has a hyphen: space-between."),
   practise("Challenge", "Exact middle", "The boxes should be in the exact middle of the grey area. Fix both mistakes.", DAYS, r(".days", "display: flex;", "height: 200px;", "justify-content: middle;", "align-item: center;", GREY) + P,
            r(".days", "display: flex;", "height: 200px;", "justify-content: center;", "align-items: center;", GREY) + P, "One value is wrong and one property is spelled wrong.")]),
 concept("boxes-that-wrap", "Boxes that wrap",
  "A flex row keeps its items on one line, even if they get squashed. <code>flex-wrap: wrap</code> lets them keep their width and move to a new line. This makes one page work on phones and wide screens.",
  ["flex-wrap"],
  ["Make a flex row on the parent.", "Add <code>flex-wrap: wrap</code> to the same rule.", "Give the items a <code>width</code>.", "Test it with the Phone, Tablet and Desktop buttons."],
  "css-flex-wrap", "wrap",
  example("sizes that wrap", "then press <strong>Phone</strong> above the preview.", SIZES, r(".sizes", "display: flex;", "flex-wrap: wrap;", "gap: 10px;") + WIDE,
          ["Each box stays 120px wide.", "A narrow screen fits fewer boxes on each line."]),
  [("wrap: flex;", "The property is <code>flex-wrap</code> and the value is <code>wrap</code>.", "flex-wrap: wrap;"), ("p { flex-wrap: wrap; }", "It goes on the parent, with <code>display: flex</code>.", ".sizes { flex-wrap: wrap; }")],
  5,
  [practise("Easy", "Let them wrap", "Let the boxes move to a new line.", SIZES, r(".sizes", "display: flex;", "gap: 10px;") + WIDE, r(".sizes", "display: flex;", "gap: 10px;", "flex-wrap: wrap;") + WIDE, "Add one line to the .sizes rule."),
   practise("Medium", "Build the rule", "Make a flex row that wraps, with <code>15px</code> between the boxes.", SIZES, WIDE, r(".sizes", "display: flex;", "flex-wrap: wrap;", "gap: 15px;") + WIDE, "You need three lines in a .sizes rule."),
   practise("Challenge", "Fix the wrap", "The boxes should wrap and be in the middle. Fix both mistakes.", SIZES, r(".sizes", "display: flex;", "flex-wrap: yes;", "text-align: center;") + WIDE, r(".sizes", "display: flex;", "flex-wrap: wrap;", "justify-content: center;") + WIDE, "One value is wrong. One line needs a flexbox property.")]),
 concept("position-and-badges", "Position and badges",
  "<code>position</code> lets you move an element with <code>top</code>, <code>right</code>, <code>bottom</code> and <code>left</code>. <code>relative</code> moves it from its normal place, <code>absolute</code> puts it at an exact spot and <code>sticky</code> keeps it on the screen.",
  ["position", "relative", "absolute", "sticky"],
  ["For a badge, add <code>position: relative</code> to the parent.", "Add <code>position: absolute</code> to the badge.", "Choose a corner, such as <code>top: 0</code> and <code>right: 0</code>.", "For a menu that stays, use <code>position: sticky</code> and <code>top: 0</code>."],
  "css-position-types", "position",
  example("a sale badge", "then change <code>top</code> to <code>bottom</code> and press Run.", CARD, r(".card", "position: relative;", "width: 200px;") + PIC + r("span", *PIN, *TAG),
          ["The badge is 10px from the top and 10px from the right of the card.", "With <code>bottom</code>, it moves to the bottom corner."]),
  [(".card { position: absolute; }", "The parent should be relative. The badge is absolute.", ".card { position: relative; }"), ("nav { position: sticky; }", "Sticky needs a place to stick.", "nav {\n  position: sticky;\n  top: 0;\n}")],
  6,
  [practise("Easy", "Another corner", "Move the badge to the top <strong>left</strong> corner.", CARD, r(".card", "position: relative;", "width: 200px;") + PIC + r("span", *PIN, *TAG),
            r(".card", "position: relative;", "width: 200px;") + PIC + r("span", "position: absolute;", "top: 10px;", "left: 10px;", *TAG), "Change one word."),
   practise("Medium", "Add the badge", "Put the word Sale in the top right corner of the picture.", CARD, r(".card", "width: 200px;") + PIC + r("span", *TAG),
            r(".card", "width: 200px;", "position: relative;") + PIC + r("span", *TAG, *PIN), "Start with position: relative on the card."),
   practise("Challenge", "Fix the badge", "The badge should be in the bottom right corner of the picture. Fix both mistakes.", CARD, r(".card", "width: 200px;") + PIC + r("span", "position: absolute;", "bottom: 10;", "right: 10px;", *TAG),
            r(".card", "width: 200px;", "position: relative;") + PIC + r("span", "position: absolute;", "bottom: 10px;", "right: 10px;", *TAG), "Check the unit, then look at the parent.")]),
]

notes = {"title": "Section 8 Notes: Simple Layout",
         "summary": "Detailed notes for Section 8 of CSS Basic: display types, centring, flexbox rows, lining up boxes, wrapping and position, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-8.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-8.json", "a").write("\n")
    print("concepts", len(concepts))
