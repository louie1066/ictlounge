"""Builds content/css-course/notes-5.json (CSS Basic Section 5 notes; key word cards, alt text and Remember points come from
make_css_section5.py). Run: python3 scripts/make_css_notes5.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section5 import T5, ALT5, REM5, CC, CSS   # noqa: E402
from make_css_section2 import page   # noqa: E402
from make_css_section1 import css   # noqa: E402
from make_css_notes1 import task   # noqa: E402


def concept(cid, title, intro, words, steps, diagram, key, ex, mistakes, rem, practice):
    return {"id": cid, "lesson": cid, "title": title, "intro": f"<p>{intro}</p>",
            "terms": [{"term": T5[n]["word"], "say": T5[n]["say"]} for n in words], "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT5[key]}], "example": ex,
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM5[rem], "practice": practice}


def example(title, intro, code, rules, explain):
    return {"title": title, "intro": f"<p>Click <strong>Try it</strong>, {intro}</p>", "code": code, "files": css(*rules), "explain": explain}


def practise(level, title, html, pg, start, solved, hint):
    return task(level, title, f"<p>{html}</p>", (pg, pg), css(*start), css(*solved), [hint])


PARK = page(["<h1>City Park</h1>", "<p>Open all day.</p>"])
CAFE = page(["<h1>Cafe</h1>", "<p>Hot soup today.</p>"])
BUS = page(['<p class="a">Bus 4</p>', '<p class="b">Bus 9</p>'])
SHOW = page(['<p class="a">Talent Show</p>'])
BOX = ["p {", "  border: 3px solid teal;", "}"]
FILL = ["p {", "  background-color: gold;", "}"]


def r(sel, *decls):
    return [sel + " {"] + ["  " + d for d in decls] + ["}"]


concepts = [
 concept("every-element-is-a-box", "Every element is a box",
  "The browser draws every element as a box. From the inside out, a box has <strong>content</strong>, <code>padding</code>, <code>border</code> and <code>margin</code>. Give a box a background colour to see how big it is.",
  ["Box model", "Content"],
  ["Pick an element, such as <code>p</code>.", "Give it a <code>background-color</code>.", "Press Run and look at how wide the box is."],
  "css-box-model", "model",
  example("a park sign", "then change <code>gold</code> to <code>pink</code> and press Run.", PARK,
          r("h1", "background-color: gold;") + r("p", "background-color: aqua;"),
          ["Each box is as wide as the page.", "The colours show where one box ends and the next begins."]),
  [("p { background-colour: gold; }", "CSS uses the spelling <code>color</code>.", "p { background-color: gold; }")],
  1,
  [practise("Easy", "Show a box", "Give the heading a <code>gold</code> background.", PARK, [""], r("h1", "background-color: gold;"), "Use background-color."),
   practise("Medium", "Two boxes", "Make the heading box <code>pink</code> and the paragraph box <code>aqua</code>.", PARK, [""],
            r("h1", "background-color: pink;") + r("p", "background-color: aqua;"), "Write one rule for each."),
   practise("Challenge", "Fix the boxes", "Both boxes should be coloured. Fix both mistakes.", PARK,
            r("h1", "background-colour: pink;") + r("p", "background: color aqua;"),
            r("h1", "background-color: pink;") + r("p", "background-color: aqua;"), "Check both property names.")]),
 concept("borders", "Borders",
  "<code>border</code> draws a line around a box. Write the width, the style and the colour, with spaces between them. The style can be <code>solid</code>, <code>dashed</code> or <code>dotted</code>.",
  ["border", "Border style"],
  ["Write <code>border:</code>.", "Add the width, such as <code>3px</code>.", "Add the style, such as <code>solid</code>.", "Add the colour and a <code>;</code>."],
  "css-borders", "border",
  example("a cafe sign", "then change <code>dotted</code> to <code>solid</code> and press Run.", CAFE,
          r("h1", "border: 4px solid brown;") + r("p", "border: 3px dotted gray;"),
          ["The heading has a solid brown line.", "The paragraph has a dotted grey line."]),
  [("p { border: 3px red; }", "Without a style, no border shows.", "p { border: 3px solid red; }"),
   ("p { border: 3px, solid, red; }", "Use spaces, not commas.", "p { border: 3px solid red; }")],
  2,
  [practise("Easy", "A red frame", "Give the heading a solid red border, <code>3px</code> thick.", CAFE, [""], r("h1", "border: 3px solid red;"), "Width, style, colour."),
   practise("Medium", "Dashes", "Give the paragraph a dashed green border, <code>5px</code> thick.", CAFE, [""], r("p", "border: 5px dashed green;"), "The style is dashed."),
   practise("Challenge", "Fix the frames", "Both boxes should have a line. Fix both mistakes.", CAFE,
            r("h1", "border: 4px navy;") + r("p", "border: 2px, dotted, red;"),
            r("h1", "border: 4px solid navy;") + r("p", "border: 2px dotted red;"), "Check for a missing style and for commas.")]),
 concept("padding", "Padding",
  "<code>padding</code> is the space inside the border, around the content. One value sets all four sides. Two values set top and bottom, then left and right. Four values go clockwise from the top.",
  ["padding", "Four values"],
  ["Choose a box with a border or a background.", "Write <code>padding:</code> and a size.", "To set sides differently, give two or four values.", "Press Run and check the words have room."],
  "css-padding", "padding",
  example("a cafe menu", "then change <code>30px</code> to <code>5px</code> and press Run.", CAFE,
          r("p", "border: 3px solid teal;", "padding: 10px 30px;"),
          ["There is 10px of space above and below.", "There is 30px of space left and right."]),
  [("p { padding: 20; }", "A size needs a unit.", "p { padding: 20px; }"),
   ("p { padding: 5px, 10px; }", "Use spaces, not commas.", "p { padding: 5px 10px; }")],
  3,
  [practise("Easy", "Make room", "Give the paragraph <code>20px</code> of padding.", CAFE, BOX, BOX + r("p", "padding: 20px;"), "Use padding."),
   practise("Medium", "Sides", "Use <code>5px</code> at the top and bottom, and <code>40px</code> at the sides.", CAFE, BOX, BOX + r("p", "padding: 5px 40px;"), "Two values."),
   practise("Challenge", "Fix the padding", "The paragraph should have <code>15px</code> inside. Fix both mistakes.", CAFE,
            BOX + r("p", "pading: 15;"), BOX + r("p", "padding: 15px;"), "Check the spelling and the unit.")]),
 concept("margin", "Margin and centring",
  "<code>margin</code> is the space outside the border. It pushes other boxes away. <code>margin: 0 auto</code> shares the spare space at the sides, which puts a box with a width in the middle.",
  ["margin", "margin: auto"],
  ["For space around a box, write <code>margin</code>.", "To centre a box, first give it a <code>width</code>.", "Then write <code>margin: 0 auto;</code>."],
  "css-margin", "margin",
  example("two bus signs", "then delete the <code>width</code> line and press Run.", BUS,
          r("p", "background-color: gold;", "width: 150px;", "margin: 20px auto;"),
          ["Both boxes are 150px wide and in the middle.", "The margin keeps them apart."]),
  [(".a { margin: 0 center; }", "The value is <code>auto</code>.", ".a { margin: 0 auto; }"),
   ("p { margin: auto; }\n(with no width)", "A box that fills the line cannot move.", "p { width: 200px;\n  margin: auto; }")],
  4,
  [practise("Easy", "Push away", "Give the paragraphs a margin of <code>30px</code>.", BUS, FILL, FILL + r("p", "margin: 30px;"), "Use margin."),
   practise("Medium", "In the middle", "Make <code>.a</code> <code>200px</code> wide and centre it.", BUS, FILL,
            FILL + r(".a", "width: 200px;", "margin: 10px auto;"), "Use width and auto."),
   practise("Challenge", "Fix the centring", "<code>.a</code> should be in the middle. Fix both mistakes.", BUS,
            FILL + r(".a", "widht: 200px;", "margin: 0 middle;"), FILL + r(".a", "width: 200px;", "margin: 0 auto;"), "Check a spelling and a value.")]),
 concept("width-and-height", "Width and height",
  "<code>width</code> and <code>height</code> set the size of the content. Padding and border are added on top. <code>max-width</code> sets the widest a box may be, so it can still shrink on a phone.",
  ["width", "height", "max-width"],
  ["Choose the box to size.", "Use <code>max-width</code> for the width, so phones are happy.", "Use <code>height</code> only when you need a fixed height."],
  "css-width-height", "size",
  example("a show poster", "then change the preview width to a phone.", SHOW,
          r(".a", "background-color: aqua;", "max-width: 500px;", "height: 100px;"),
          ["The box is never wider than 500px.", "It is 100px tall."]),
  [(".a { width: 200; }", "A size needs a unit.", ".a { width: 200px; }"),
   (".a { max width: 300px; }", "The property has a hyphen.", ".a { max-width: 300px; }")],
  5,
  [practise("Easy", "Set a width", "Make the box <code>250px</code> wide.", SHOW, r(".a", "background-color: aqua;"),
            r(".a", "background-color: aqua;", "width: 250px;"), "Use width."),
   practise("Medium", "Phone friendly", "Give the box a <code>max-width</code> of <code>400px</code> and a <code>height</code> of <code>80px</code>.", SHOW,
            r(".a", "background-color: aqua;"), r(".a", "background-color: aqua;", "max-width: 400px;", "height: 80px;"), "Two declarations."),
   practise("Challenge", "Fix the sizes", "Fix both mistakes so the box has a size.", SHOW,
            r(".a", "background-color: aqua;", "max width: 300px;", "height: 90;"),
            r(".a", "background-color: aqua;", "max-width: 300px;", "height: 90px;"), "Check a hyphen and a unit.")]),
 concept("box-sizing", "box-sizing",
  "By default, padding and border are added to the <code>width</code>. With <code>box-sizing: border-box</code> they fit inside it, so the box is the width you write. Margin is still outside.",
  ["box-sizing", "border-box"],
  ["Set a <code>width</code> on the box.", "Add <code>padding</code> and <code>border</code>.", "Add <code>box-sizing: border-box;</code>."],
  "css-box-sizing", "sizing",
  example("two bus signs", "then delete the <code>box-sizing</code> line and press Run.", BUS,
          r("p", "width: 200px;", "padding: 30px;", "border: 4px solid navy;", "box-sizing: border-box;"),
          ["Each box is exactly 200px wide.", "Without the last line, each would be 268px."]),
  [("p { box-sizing: border; }", "The value is <code>border-box</code>.", "p {\n  box-sizing: border-box; }"),
   ("p { boxsizing:\n  border-box; }", "The property has a hyphen.", "p {\n  box-sizing: border-box; }")],
  6,
  [practise("Easy", "Keep the width", "Make the padding fit inside the width.", BUS, r("p", "width: 180px;", "padding: 25px;") + FILL,
            r("p", "width: 180px;", "padding: 25px;", "box-sizing: border-box;") + FILL, "Add box-sizing."),
   practise("Medium", "Every element", "Use <code>*</code> to give every element <code>border-box</code>.", BUS, r("p", "width: 180px;", "padding: 25px;"),
            r("*", "box-sizing: border-box;") + r("p", "width: 180px;", "padding: 25px;"), "The selector is *."),
   practise("Challenge", "Fix the rule", "The boxes should be 200px wide in total. Fix both mistakes.", BUS,
            r("p", "width: 200px;", "padding: 20px;", "box-sizing: borderbox;") + r("p", "border: 2px red;"),
            r("p", "width: 200px;", "padding: 20px;", "box-sizing: border-box;") + r("p", "border: 2px solid red;"), "Check a value and a border style.")]),
 concept("corners-and-shadows", "Corners and shadows",
  "<code>border-radius</code> rounds corners, and <code>50%</code> turns a square box into a circle. <code>box-shadow</code> takes how far right, how far down, the blur and the colour.",
  ["border-radius", "box-shadow"],
  ["Give the box a background or border so you can see it.", "Round it with <code>border-radius</code>.", "Lift it with <code>box-shadow</code>."],
  "css-corners-shadows", "corners",
  example("a show badge", "then change <code>20px</code> to <code>50px</code> and press Run.", SHOW,
          r(".a", "background-color: gold;", "padding: 30px;", "border-radius: 20px;", "box-shadow:", "  5px 5px 10px gray;"),
          ["The corners are round.", "A soft grey shadow sits to the right and below."]),
  [(".a { corner-radius: 9px; }", "The property is <code>border-radius</code>.", ".a { border-radius: 9px; }"),
   ("box-shadow: 4px, 4px, gray;", "Use spaces, not commas.", "box-shadow: 4px 4px gray;")],
  7,
  [practise("Easy", "Soft corners", "Round the corners by <code>15px</code>.", SHOW, r(".a", "background-color: gold;", "padding: 30px;"),
            r(".a", "background-color: gold;", "padding: 30px;", "border-radius: 15px;"), "Use border-radius."),
   practise("Medium", "Floating box", "Add a shadow <code>6px</code> right and down, with <code>8px</code> blur, in gray.", SHOW,
            r(".a", "background-color: gold;", "padding: 30px;"),
            r(".a", "background-color: gold;", "padding: 30px;", "box-shadow:", "  6px 6px 8px gray;"), "Use box-shadow."),
   practise("Challenge", "Fix the style", "The box should have round corners and a shadow. Fix both mistakes.", SHOW,
            r(".a", "background-color: gold;", "border-radius: 15;", "box-shadow:", "  4px, 4px gray;"),
            r(".a", "background-color: gold;", "border-radius: 15px;", "box-shadow:", "  4px 4px gray;"), "Check a unit and a comma.")]),
]

notes = {"title": "Section 5 Notes: The Box Model",
         "summary": "Detailed notes for Section 5 of CSS Basic: the box model, borders, padding, margin and centring, width, height and max-width, box-sizing, rounded corners and box shadows, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-5.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-5.json", "a").write("\n")
    print("concepts", len(concepts))
