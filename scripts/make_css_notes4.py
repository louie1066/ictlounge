"""Builds content/css-course/notes-4.json (CSS Basic Section 4 notes; key word cards, alt text and Remember points come from
make_css_section4.py). Run: python3 scripts/make_css_notes4.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section4 import T4, ALT4, REM4, CC, CSS, page, css   # noqa: E402
from make_css_notes1 import task   # noqa: E402


def terms(*names):
    return [{"term": T4[n]["word"], "say": T4[n]["say"]} for n in names]


def concept(cid, lesson, title, intro, words, steps, diagram, key, example, mistakes, rem, practice):
    return {"id": cid, "lesson": lesson, "title": title, "intro": f"<p>{intro}</p>", "terms": terms(*words), "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT4[key]}], "example": example,
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM4[rem], "practice": practice}


def example(title, intro, code, rules, explain):
    return {"title": title, "intro": f"<p>Click <strong>Try it</strong>, {intro}</p>", "code": code, "files": css(*rules), "explain": explain}


def practise(level, title, html, pg, rules, solved, hint):
    return task(level, title, f"<p>{html}</p>", (pg, pg), css(*rules), css(*solved), [hint])


FARM = page(["<h1>Farm Shop</h1>", "<p>Fresh eggs daily.</p>"])
GIG = page(["<h1>Live Music</h1>", "<p>Saturday night.</p>", '<p class="small">Free entry.</p>'])
ZOO = page(["<h1>Night Zoo</h1>", '<p class="date">Friday</p>', '<p class="tip">Bring a torch.</p>'])
RAIN = page(["<h1>Rain</h1>", "<p>Drip, drop on the roof,", "drip, drop on the street,", "drip, drop on my hat.</p>"])
SHOP = page(["<h1>toy shop</h1>", '<a href="#">See toys</a>', '<p class="old">$8</p>'])
STAR = page(["<h1>Star Party</h1>", "<p>Look up!</p>"])
DARK = ["body {", "  background-color: #111827;", "}", "p { color: white; }"]

concepts = [
 concept("fonts", "fonts", "Fonts and back-up fonts",
  "<code>font-family</code> chooses the font, which is the design of the letters. Not every device has every font, so write a list with commas. The browser uses the first one it has. End the list with a family name: <code>serif</code> (letters with feet), <code>sans-serif</code> (no feet) or <code>monospace</code> (all the same width).",
  ["Font", "font-family", "Back-up font", "serif", "sans-serif"],
  ["Write <code>font-family:</code> in a rule.", "Add your favourite font first.", "Add a comma and a back-up font.", "Finish with <code>serif</code>, <code>sans-serif</code> or <code>monospace</code>."],
  "css-font-families", "fonts",
  example("a farm sign", "then change <code>Georgia</code> to <code>Verdana</code> and press Run.", FARM,
          ["h1 {", "  font-family:", "    Georgia, serif;", "}", "p {", "  font-family:", "    Arial, sans-serif;", "}"],
          ["The heading uses Georgia, or another font with feet.", "The paragraph uses Arial, or another font without feet."]),
  [("p { font-family:\n  Arial sans-serif; }", "Without a comma the browser looks for one font with that whole name.", "p { font-family:\n  Arial, sans-serif; }"),
   ("p { font: Arial; }", "The property is <code>font-family</code>. <code>font</code> on its own also needs a size.", "p { font-family: Arial; }")],
  1,
  [practise("Easy", "Feet on letters", "Give the whole page a serif font.", FARM, [""], ["body { font-family: serif; }"], "Put font-family on the body."),
   practise("Medium", "A back-up", "Give the heading <code>Verdana</code>, with a <code>sans-serif</code> back-up.", FARM, [""],
            ["h1 {", "  font-family:", "    Verdana, sans-serif;", "}"], "Put a comma between the two."),
   practise("Challenge", "Fix the list", "The paragraph should use Times New Roman, or any serif font. Fix the list.", FARM,
            ["p {", "  font-family:", "    \"Times New Roman\" serif;", "}"], ["p {", "  font-family:", "    \"Times New Roman\", serif;", "}"], "Something is missing between the two names.")]),
 concept("text-sizes", "text-sizes", "Text sizes",
  "<code>font-size</code> sets how big text is. <code>px</code> (pixels) is a fixed size. <code>em</code> and <code>%</code> depend on the size of the text around the element, so <code>1.5em</code> and <code>150%</code> match. <code>rem</code> depends on the whole page's text size, which is usually 16px.",
  ["font-size", "px", "em", "rem", "%"],
  ["Pick the element to resize.", "Write <code>font-size:</code> and a number.", "Add the unit with no space: <code>px</code>, <code>em</code>, <code>rem</code> or <code>%</code>.", "Press Run and check it is easy to read."],
  "css-size-units", "sizes",
  example("a gig poster", "then change <code>3rem</code> to <code>4rem</code> and press Run.", GIG,
          ["h1 { font-size: 3rem; }", "p { font-size: 20px; }", ".small { font-size: 80%; }"],
          ["The heading is 3 times the page size.", "The paragraphs are 20px.", ".small is 80% of the size around it, which is the body's size."]),
  [("h1 { font-size: 40; }", "A size needs a unit.", "h1 { font-size: 40px; }"),
   ("h1 { font-size: 40 px; }", "No space between the number and the unit.", "h1 { font-size: 40px; }")],
  2,
  [practise("Easy", "Big heading", "Make the heading <code>48px</code>.", GIG, [""], ["h1 { font-size: 48px; }"], "Use px."),
   practise("Medium", "Use rem and %", "Make the heading <code>2.5rem</code> and <code>.small</code> <code>75%</code>.", GIG, [""],
            ["h1 { font-size: 2.5rem; }", ".small { font-size: 75%; }"], "Write one rule for each."),
   practise("Challenge", "Fix the units", "The heading should be 3rem and the paragraphs 18px. Fix both mistakes.", GIG,
            ["h1 { font-size: 3 rem; }", "p { font-size: 18; }"], ["h1 { font-size: 3rem; }", "p { font-size: 18px; }"], "Check for a space and a missing unit.")]),
 concept("weight-and-style", "weight-and-style", "Bold and italic",
  "<code>font-weight</code> sets how thick letters are. <code>normal</code> (400) is ordinary and <code>bold</code> (700) is thick. <code>font-style: italic</code> slants letters. Headings are bold until you change them.",
  ["font-weight", "font-style"],
  ["Choose the words to change.", "For thickness, write <code>font-weight</code>.", "For slant, write <code>font-style</code>.", "Use them on a few words, so they stand out."],
  "css-weight-style", "weight",
  example("a night zoo", "then change <code>italic</code> to <code>normal</code> and press Run.", ZOO,
          [".date { font-weight: bold; }", ".tip { font-style: italic; }"],
          ["The date is thick.", "The tip is slanted."]),
  [(".tip { font-weight: italic; }", "Italic is a style, not a weight.", ".tip { font-style: italic; }"),
   (".date { text-weight: bold; }", "The property starts with <code>font</code>.", ".date { font-weight: bold; }")],
  3,
  [practise("Easy", "Bold date", "Make <code>.date</code> bold.", ZOO, [""], [".date { font-weight: bold; }"], "Use font-weight."),
   practise("Medium", "Thin and slanted", "Turn the heading's bold off and make it italic.", ZOO, [""],
            ["h1 {", "  font-weight: normal;", "  font-style: italic;", "}"], "Use font-weight: normal and font-style: italic."),
   practise("Challenge", "Fix the rules", "The date should be bold and the tip italic. Fix both mistakes.", ZOO,
            [".date { font-style: bold; }", ".tip { font-style: italics; }"], [".date { font-weight: bold; }", ".tip { font-style: italic; }"],
            "Check the property in one rule and the value in the other.")]),
 concept("align-and-spacing", "align-and-spacing", "Alignment and spacing",
  "<code>text-align</code> puts text on the <code>left</code>, <code>center</code> or <code>right</code>. <code>line-height</code> sets the height of each line, and <code>letter-spacing</code> adds space between letters. Good spacing makes text easier to read.",
  ["text-align", "line-height", "letter-spacing"],
  ["Line the text up with <code>text-align</code>.", "Give paragraphs a <code>line-height</code> of about 1.5.", "Add a little <code>letter-spacing</code> to a heading if you like.", "Press Run and read it: is it comfortable?"],
  "css-align-spacing", "align",
  example("a rain poem", "then change <code>1.8</code> to <code>1</code> and press Run.", RAIN,
          ["h1 {", "  text-align: center;", "  letter-spacing: 8px;", "}", "p {", "  text-align: center;", "  line-height: 1.8;", "}"],
          ["Both the title and the poem are in the middle.", "The title's letters are spread out.", "The lines of the poem have room."]),
  [("h1 { text-align: centre; }", "CSS uses the spelling <code>center</code>.", "h1 { text-align: center; }"),
   ("p { line-spacing: 2; }", "The property is <code>line-height</code>.", "p { line-height: 2; }")],
  4,
  [practise("Easy", "Middle title", "Put the heading in the middle.", RAIN, [""], ["h1 { text-align: center; }"], "Use text-align."),
   practise("Medium", "Room to read", "Give the paragraph a line-height of <code>2</code> and put it on the right.", RAIN, [""],
            ["p {", "  line-height: 2;", "  text-align: right;", "}"], "Both declarations go in the p rule."),
   practise("Challenge", "Fix the spacing", "The title should be centred and spread out. Fix both mistakes.", RAIN,
            ["h1 {", "  text-align: middle;", "  letter-space: 5px;", "}"], ["h1 {", "  text-align: center;", "  letter-spacing: 5px;", "}"],
            "Check the value of one line and the property of the other.")]),
 concept("transform-and-decoration", "transform-and-decoration", "Capitals and underlines",
  "<code>text-transform</code> changes how capitals look: <code>uppercase</code>, <code>lowercase</code> or <code>capitalize</code>. The words in the HTML stay the same. <code>text-decoration</code> adds lines with <code>underline</code> or <code>line-through</code>, and removes them with <code>none</code>.",
  ["text-transform", "text-decoration"],
  ["For capitals, write <code>text-transform</code>.", "For lines, write <code>text-decoration</code>.", "Only remove link underlines where links are still easy to spot."],
  "css-transform-decoration", "transform",
  example("a toy shop", "then change <code>uppercase</code> to <code>capitalize</code> and press Run.", SHOP,
          ["h1 {", "  text-transform: uppercase;", "}", "a { text-decoration: none; }", ".old {", "  text-decoration:", "    line-through;", "}"],
          ["The heading shows in capitals.", "The link has no underline.", "The old price is crossed out."]),
  [("h1 { text-transform:\n  capitalise; }", "CSS spells it with a z.", "h1 { text-transform:\n  capitalize; }"),
   ("a { text-transform: none; }\n(to remove underline)", "Lines belong to <code>text-decoration</code>.", "a { text-decoration: none; }")],
  5,
  [practise("Easy", "Capital letters", "Show the heading in capitals.", SHOP, [""], ["h1 {", "  text-transform: uppercase;", "}"], "Use uppercase."),
   practise("Medium", "Old price", "Cross out <code>.old</code> and give each heading word a capital.", SHOP, [""],
            [".old {", "  text-decoration:", "    line-through;", "}", "h1 {", "  text-transform: capitalize;", "}"], "Use line-through and capitalize."),
   practise("Challenge", "Fix the lines", "The link should have no underline and the price should be crossed out. Fix both mistakes.", SHOP,
            ["a { text-decoration: off; }", ".old {", "  text-decoration:", "    linethrough;", "}"],
            ["a { text-decoration: none; }", ".old {", "  text-decoration:", "    line-through;", "}"], "Check both values.")]),
 concept("text-shadows", "text-shadows", "Text shadows",
  "<code>text-shadow</code> draws a copy of the text behind it. Write how far right, how far down, an optional blur, then the colour. Minus numbers move the shadow left or up. A blurred bright shadow on a dark page looks like a glow.",
  ["text-shadow", "Blur"],
  ["Write <code>text-shadow:</code>.", "Add the move to the right, then the move down.", "Add a third number for blur if you want a soft edge.", "Finish with a colour. Use spaces, not commas."],
  "css-text-shadow", "shadow",
  example("a star party", "then change <code>8px</code> to <code>20px</code> and press Run.", STAR,
          DARK + ["h1 {", "  color: white;", "  text-shadow:", "    0px 0px 8px gold;", "}"],
          ["The page is very dark and the text is white.", "The shadow has no move, only blur, so the title glows."]),
  [("text-shadow: 2px, 2px, red;", "Use spaces between the parts, not commas.", "text-shadow: 2px 2px red;"),
   ("text-shadow: 2 2 red;", "Each size needs a unit.", "text-shadow: 2px 2px red;")],
  6,
  [practise("Easy", "A grey shadow", "Give the heading a shadow <code>3px</code> right and <code>3px</code> down, in gray.", STAR, DARK,
            DARK + ["h1 {", "  color: white;", "  text-shadow:", "    3px 3px gray;", "}"], "Also make the heading white so you can read it."),
   practise("Medium", "Neon glow", "Make a white heading with an <code>aqua</code> glow (blur <code>10px</code>).", STAR, DARK,
            DARK + ["h1 {", "  color: white;", "  text-shadow:", "    0px 0px 10px aqua;", "}"], "Use 0px 0px 10px aqua."),
   practise("Challenge", "Fix the shadow", "The heading should be white with a red shadow. Fix the two mistakes.", STAR,
            DARK + ["h1 {", "  colour: white;", "  text-shadow:", "    4px, 4px, red;", "}"],
            DARK + ["h1 {", "  color: white;", "  text-shadow:", "    4px 4px red;", "}"], "Check the spelling and the commas.")]),
]

notes = {"title": "Section 4 Notes: Text and Fonts",
         "summary": "Detailed notes for Section 4 of CSS Basic: font-family and back-up fonts, font sizes in px, em, rem and %, bold and italic, text alignment and spacing, capitals and underlines, and text shadows, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-4.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-4.json", "a").write("\n")
    print("concepts", len(concepts))
