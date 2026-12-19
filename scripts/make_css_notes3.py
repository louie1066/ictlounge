"""Builds content/css-course/notes-3.json (CSS Basic Section 3 notes; key word cards, alt text and Remember points come from
make_css_section3.py). Run: python3 scripts/make_css_notes3.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section3 import T3, ALT3, REM3, CC, CSS, page, css   # noqa: E402
from make_css_notes1 import task   # noqa: E402


def terms(*names):
    return [{"term": T3[n]["word"], "say": T3[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"css-course/{name}.svg", "alt": ALT3[key]}


CAFE = page(["<h1>Corner Cafe</h1>", "<p>Hot drinks all day.</p>"], "Cafe")
PARK = page(["<h1>City Park</h1>", "<p>Open from 8.</p>", "<p>Dogs welcome.</p>"], "Park")
LAB = page(["<h1>Colour Lab</h1>", "<p>Mix the lights.</p>"], "Lab")
NEWS = page(["<h1>News</h1>", '<p class="old">Old story.</p>', '<p class="note">Read me.</p>'], "News")
TIPS = page(["<h1>Tips</h1>", '<p class="tip">Drink water.</p>', '<p class="tip">Sleep well.</p>'], "Tips")

concepts = [
 {"id": "colour-names", "lesson": "colour-names", "title": "Colour names",
  "intro": "<p>Two properties set colours. <code>color</code> sets the colour of the <strong>text</strong>. <code>background-color</code> sets the colour of the space <strong>behind</strong> an element. Put background-color on the <code>body</code> to colour the whole page. The easiest values are <strong>colour names</strong>: CSS knows about 140 of them, such as <code>navy</code>, <code>crimson</code> and <code>darkgreen</code>.</p>",
  "terms": terms("background-color", "Colour name"),
  "steps": ["Decide what to colour: the text, or the space behind it.",
            "For the text, write <code>color</code>. For the space behind, write <code>background-color</code>.",
            "Add a colour name as the value, such as <code>navy</code>. Write it as one word.",
            "Press <strong>Run</strong>. Click the colour name in the code to see a swatch of it."],
  "images": [im("css-color-vs-background", "names")],
  "example": {"title": "a cafe sign", "intro": "<p>Click <strong>Try it</strong>, then change <code>maroon</code> to <code>darkgreen</code> and press Run.</p>",
              "code": CAFE, "files": css("body {", "  background-color: ivory;", "}", "h1 {", "  color: white;", "  background-color: maroon;", "}", "p { color: maroon; }"),
              "explain": ["The body rule colours the whole page ivory.", "The h1 has white text on a maroon band.", "The paragraph text is maroon too, so the colours match."]},
  "mistakes": [
    {"wrong": "h1 { color: dark green; }", "why": "A colour name is one word. With a space, the browser does not know the colour and skips it.", "right": "h1 { color: darkgreen; }"},
    {"wrong": "p { background: red; }\n(wanted red text)", "why": "A background colour goes behind the text. To colour the letters, use <code>color</code>.", "right": "p { color: red; }"}],
  "remember": REM3[1],
  "practice": [
    task("Easy", "A coloured page", "<p>Give the whole page a <code>lavender</code> background.</p>", (PARK, PARK), css(""),
         css("body {", "  background-color: lavender;", "}"), ["Put background-color on the body."]),
    task("Medium", "A heading band", "<p>Give the heading white text on a <code>darkgreen</code> band.</p>", (PARK, PARK), css(""),
         css("h1 {", "  color: white;", "  background-color: darkgreen;", "}"), ["color sets the text, background-color the band behind it."]),
    task("Challenge", "Fix the names", "<p>The heading should be dark blue and the paragraphs light grey on black. Fix the two mistakes.</p>", (PARK, PARK),
         css("body {", "  background-color: black;", "}", "h1 { color: dark blue; }", "p { colour: lightgray; }"),
         css("body {", "  background-color: black;", "}", "h1 { color: darkblue; }", "p { color: lightgray; }"),
         ["Colour names are one word: darkblue.", "The property is spelled color, with no u."])]},
 {"id": "hex-codes", "lesson": "hex-codes", "title": "Hex codes",
  "intro": "<p>A <strong>hex code</strong> is a <code>#</code> and six digits or letters. It is three pairs: red, then green, then blue. Each pair is in <strong>hexadecimal</strong>, which counts in 16s using 0 to 9 and a to f. A pair goes from <code>00</code> (none of that colour) to <code>ff</code> (all of it). So <code>#ff0000</code> is red, <code>#000000</code> is black and <code>#ffffff</code> is white. Hex codes can make over 16 million colours.</p>",
  "terms": terms("Hex code", "Hexadecimal"),
  "steps": ["Start with a <code>#</code>.",
            "Write the red pair, then the green pair, then the blue pair.",
            "Use <code>00</code> for none, <code>ff</code> for all, and numbers in between for some, like <code>80</code> for about half.",
            "Press Run, then click the hex code to check its colour in the swatch."],
  "images": [im("css-hex-code", "hex")],
  "example": {"title": "a dark lab", "intro": "<p>Click <strong>Try it</strong>, then change <code>#00ff00</code> to <code>#ff8000</code> and press Run.</p>",
              "code": LAB, "files": css("body {", "  background-color: #000000;", "}", "h1 { color: #00ff00; }", "p { color: #ffffff; }"),
              "explain": ["#000000 has every pair at 00, so the page is black.", "#00ff00 has only green at full, so the heading is bright green.", "#ffffff is white."]},
  "mistakes": [
    {"wrong": "p { color: ff0000; }", "why": "A hex code must start with <code>#</code>. Without it, the browser skips the colour.", "right": "p { color: #ff0000; }"},
    {"wrong": "p { color: #ff000; }", "why": "A hex code has six digits after the <code>#</code>. This one has five.", "right": "p { color: #ff0000; }"}],
  "remember": REM3[2],
  "practice": [
    task("Easy", "Blue paragraphs", "<p>Make both paragraphs blue with the hex code <code>#0000ff</code>.</p>", (PARK, PARK), css(""),
         css("p { color: #0000ff; }"), ["Blue is the last pair, so #0000ff."]),
    task("Medium", "Black and white", "<p>Make the page black and the heading white, using hex codes only.</p>", (PARK, PARK), css(""),
         css("body {", "  background-color: #000000;", "}", "h1 { color: #ffffff; }"), ["Black is #000000.", "White is #ffffff."]),
    task("Challenge", "Fix the codes", "<p>The heading should be red (<code>#ff0000</code>) and the paragraphs green (<code>#008000</code>). Fix both mistakes.</p>", (PARK, PARK),
         css("h1 { color: ff0000; }", "p { color: #00800; }"), css("h1 { color: #ff0000; }", "p { color: #008000; }"),
         ["Every hex code starts with #.", "Count six digits after the #."])]},
 {"id": "rgb-colours", "lesson": "rgb-colours", "title": "rgb() colours",
  "intro": "<p>A screen mixes red, green and blue light. <code>rgb()</code> sets each light, or <strong>channel</strong>, with a number from 0 (off) to 255 (full), in the order red, green, blue. Light does not mix like paint: red and green light make yellow, and all three at 255 make white. rgb and hex make the same colours, so <code>rgb(255, 0, 0)</code> is <code>#ff0000</code>.</p>",
  "terms": terms("rgb()", "Channel"),
  "steps": ["Write <code>rgb(</code>.",
            "Add three numbers from 0 to 255, with commas between: red, then green, then blue.",
            "Close the bracket and end the line with a semicolon: <code>color: rgb(0, 128, 0);</code>.",
            "Press Run. Small numbers make dark colours, big numbers make bright ones."],
  "images": [im("css-rgb-mixing", "rgb")],
  "example": {"title": "mixing lights", "intro": "<p>Click <strong>Try it</strong>, then change the heading to <code>rgb(255, 0, 255)</code> and press Run.</p>",
              "code": LAB, "files": css("body {", "  background-color: black;", "}", "h1 {", "  color: rgb(255, 255, 0);", "}", "p {", "  color: rgb(0, 255, 255);", "}"),
              "explain": ["Full red and full green light make a yellow heading.", "Full green and full blue light make cyan."]},
  "mistakes": [
    {"wrong": "color: rgb(255, 0);", "why": "rgb() needs three numbers: red, green and blue.", "right": "color: rgb(255, 0, 0);"},
    {"wrong": "color: rgb(300, 0, 0);", "why": "Each number goes up to 255. Bigger numbers are treated as 255.", "right": "color: rgb(255, 0, 0);"}],
  "remember": REM3[3],
  "practice": [
    task("Easy", "Red heading", "<p>Make the heading red using <code>rgb()</code>.</p>", (PARK, PARK), css(""),
         css("h1 {", "  color: rgb(255, 0, 0);", "}"), ["Red is the first number."]),
    task("Medium", "Two dark colours", "<p>Make the heading dark blue, <code>rgb(0, 0, 128)</code>, and the paragraphs dark green, <code>rgb(0, 100, 0)</code>.</p>", (PARK, PARK), css(""),
         css("h1 {", "  color: rgb(0, 0, 128);", "}", "p {", "  color: rgb(0, 100, 0);", "}"), ["Small numbers make dark colours."]),
    task("Challenge", "Yellow on black", "<p>Make the page black and the heading yellow, using <code>rgb()</code> for both. Also fix the paragraph rule.</p>", (PARK, PARK),
         css("p {", "  color: rgb(255, 255);", "}"),
         css("body {", "  background-color:", "    rgb(0, 0, 0);", "}", "h1 {", "  color: rgb(255, 255, 0);", "}", "p {", "  color: rgb(255, 255, 255);", "}"),
         ["Black is rgb(0, 0, 0).", "Red and green light make yellow.", "rgb() always needs three numbers."])]},
 {"id": "hsl-colours", "lesson": "hsl-colours", "title": "hsl() colours",
  "intro": "<p><code>hsl()</code> picks a colour the way people think about it. The <strong>hue</strong> is a place on the colour wheel from 0 to 360: 0 is red, 120 is green and 240 is blue. The <strong>saturation</strong> is how strong the colour is, from 0% (grey) to 100%. The <strong>lightness</strong> goes from 0% (black), through 50% (the normal colour), to 100% (white). Keep the hue the same and change the lightness to get shades that match.</p>",
  "terms": terms("hsl()", "Hue", "Saturation", "Lightness"),
  "steps": ["Pick a hue from the colour wheel, such as 120 for green.",
            "Choose the saturation as a %. Use 100% for a strong colour.",
            "Choose the lightness as a %. Low numbers are dark, high numbers are pale.",
            "Write them in order: <code>hsl(120, 100%, 25%)</code>. Remember the % signs.",
            "For a matching shade, copy the rule and change only the lightness."],
  "images": [im("css-hsl-wheel", "hsl")],
  "example": {"title": "shades of purple", "intro": "<p>Click <strong>Try it</strong>, then change both <code>280</code> values to <code>20</code> and press Run.</p>",
              "code": PARK, "files": css("h1 {", "  color: hsl(280, 80%, 25%);", "}", "p {", "  color: hsl(280, 80%, 40%);", "}"),
              "explain": ["Both rules use the hue 280, a purple.", "The heading has a lower lightness, so it is a darker shade."]},
  "mistakes": [
    {"wrong": "color: hsl(240, 100, 30);", "why": "Saturation and lightness need a % sign. Without them the colour is skipped.", "right": "color: hsl(240, 100%, 30%);"},
    {"wrong": "color: hsl(120, 0%, 30%);", "why": "0% saturation always gives grey, whatever the hue.", "right": "color: hsl(120, 80%, 30%);"}],
  "remember": REM3[4],
  "practice": [
    task("Easy", "Green heading", "<p>Make the heading green with <code>hsl(120, 100%, 25%)</code>.</p>", (PARK, PARK), css(""),
         css("h1 {", "  color: hsl(120, 100%, 25%);", "}"), ["120 is green on the colour wheel."]),
    task("Medium", "Matching shades", "<p>Use the hue 200 for both rules. Give the heading lightness 20% and the paragraphs lightness 35%.</p>", (PARK, PARK), css(""),
         css("h1 {", "  color: hsl(200, 90%, 20%);", "}", "p {", "  color: hsl(200, 90%, 35%);", "}"), ["Only the lightness changes."]),
    task("Challenge", "Fix the hsl", "<p>The heading should be dark red and the paragraphs dark blue. Fix both rules.</p>", (PARK, PARK),
         css("h1 {", "  color: hsl(0, 100, 30);", "}", "p {", "  color: hsl(240, 0%, 30%);", "}"),
         css("h1 {", "  color: hsl(0, 100%, 30%);", "}", "p {", "  color: hsl(240, 100%, 30%);", "}"),
         ["Add the % signs.", "0% saturation is grey: use 100% for a strong blue."])]},
 {"id": "see-through-colours", "lesson": "see-through-colours", "title": "See-through colours",
  "intro": "<p>There are two ways to make something see-through. <code>opacity</code> fades a whole element, its background and its text, with a number from 0 (invisible) to 1 (solid). <code>rgba()</code> is an rgb colour with a fourth number from 0 to 1. It fades only that one colour, so you can have a see-through background behind solid, easy-to-read text. A long value can go on the line under its property.</p>",
  "terms": terms("opacity", "rgba()"),
  "steps": ["Decide what should fade: the whole element, or only its background.",
            "To fade the whole element, write <code>opacity: 0.5;</code> (any number from 0 to 1).",
            "To fade only a colour, use <code>rgba()</code>: red, green, blue, then how solid it is.",
            "If the line gets long, put the value on the next line, under <code>background-color:</code>.",
            "Press Run and check the text is still easy to read."],
  "images": [im("css-opacity-rgba", "see")],
  "example": {"title": "two ways to fade", "intro": "<p>Click <strong>Try it</strong>, then change <code>0.3</code> to <code>0.8</code> in both rules and press Run.</p>",
              "code": NEWS, "files": css(".old { opacity: 0.3; }", ".note {", "  background-color:", "    rgba(255, 0, 0, 0.3);", "}"),
              "explain": ["opacity fades the whole old story.", "rgba() fades only the red background of the note. Its text stays solid."]},
  "mistakes": [
    {"wrong": "opacity: 50;", "why": "opacity goes from 0 to 1. Anything above 1 counts as 1, fully solid.", "right": "opacity: 0.5;"},
    {"wrong": "background-color:\n  rgba(255, 0, 0);", "why": "rgba() needs a fourth number for how solid the colour is.", "right": "background-color:\n  rgba(255, 0, 0, 0.3);"}],
  "remember": REM3[5],
  "practice": [
    task("Easy", "Fade the old story", "<p>Give the <code>.old</code> paragraph an opacity of 0.4.</p>", (NEWS, NEWS), css(""),
         css(".old { opacity: 0.4; }"), ["0.4 is less than half solid."]),
    task("Medium", "A see-through note", "<p>Give <code>.note</code> a see-through yellow background: <code>rgba(255, 215, 0, 0.4)</code>.</p>", (NEWS, NEWS), css(""),
         css(".note {", "  background-color:", "    rgba(255, 215, 0, 0.4);", "}"), ["The value can go on the line under the property."]),
    task("Challenge", "Fix the fading", "<p>The old story should be half see-through, and the note should have a see-through blue background. Fix both rules.</p>", (NEWS, NEWS),
         css(".old { opacity: 5; }", ".note {", "  background-color:", "    rgba(0, 0, 255);", "}"),
         css(".old { opacity: 0.5; }", ".note {", "  background-color:", "    rgba(0, 0, 255, 0.3);", "}"),
         ["Half see-through is 0.5.", "rgba() needs four numbers."])]},
 {"id": "easy-to-read", "lesson": "easy-to-read", "title": "Easy to read",
  "intro": "<p><strong>Contrast</strong> is how different the text colour is from the background. The <strong>contrast ratio</strong> measures it, from 1:1 (no difference) to 21:1 (black on white). Normal text needs at least <strong>4.5:1</strong>, so use dark text on a light background or light text on a dark one. Some people cannot tell red from green, so never show meaning with colour alone: add a word such as <strong>Error:</strong> too.</p>",
  "terms": terms("Contrast", "Contrast ratio"),
  "steps": ["Look at the background colour behind your text.",
            "If the background is light, choose a dark text colour. If it is dark, choose a light one.",
            "Avoid pairs that are too alike, like yellow on white or grey on silver.",
            "Aim for a contrast ratio of at least 4.5:1. The course checks this for you in tasks that ask for it.",
            "If colour shows meaning, add a word as well."],
  "images": [im("css-contrast", "contrast")],
  "example": {"title": "a dark page that is easy to read", "intro": "<p>Click <strong>Try it</strong>, then change <code>white</code> to <code>navy</code> and press Run. The paragraphs almost vanish.</p>",
              "code": TIPS, "files": css("body {", "  background-color: #1e293b;", "}", "h1 { color: gold; }", "p { color: white; }"),
              "explain": ["Light text on a very dark page gives high contrast.", "Navy on the dark page is too alike, so the contrast is very low."]},
  "mistakes": [
    {"wrong": "p { color: yellow; }\n(on a white page)", "why": "Yellow and white are both very light. The contrast ratio is about 1:1.", "right": "p { color: navy; }"},
    {"wrong": "Only red text shows\nan error", "why": "Some people cannot see red. Add a word so everyone knows what it means.", "right": "Error: name missing."}],
  "remember": REM3[6],
  "practice": [
    task("Easy", "Make it readable", "<p>The tips are hard to read. Change their colour to a dark one, such as <code>darkslategray</code>.</p>", (TIPS, TIPS),
         css(".tip { color: lightgray; }"), css(".tip { color: darkslategray; }"), ["Dark text on a white page has high contrast."]),
    task("Medium", "A dark page", "<p>Make the page dark navy (<code>#0b1d3a</code>) and all the text white.</p>", (TIPS, TIPS), css(""),
         css("body {", "  background-color: #0b1d3a;", "}", "h1, p { color: white; }"), ["Light text on a dark page has high contrast."]),
    task("Challenge", "Fix the contrast", "<p>Every pair here is too alike. Fix both rules so all the text is easy to read.</p>", (TIPS, TIPS),
         css("h1 {", "  color: silver;", "  background-color: gray;", "}", ".tip { color: khaki; }"),
         css("h1 {", "  color: white;", "  background-color: #333333;", "}", ".tip { color: darkgreen; }"),
         ["Make one colour of each pair much darker than the other."])]},
]

notes = {"title": "Section 3 Notes: Colours",
         "summary": "Detailed notes for Section 3 of CSS Basic: colour names, color and background-color, hex codes, rgb(), hsl(), see-through colours with opacity and rgba(), and choosing colours with good contrast, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        blocks = [c["example"]] + c["practice"]
        for b in blocks:
            for key in ("code", "starter", "solution"):
                for line in b.get(key) or []:
                    if len(line) > 30:
                        print("LONG", c["id"], key, repr(line))
            for key in ("files", "solution_files"):
                for line in (b.get(key) or {}).get(CSS, []):
                    if len(line) > 30:
                        print("LONG", c["id"], key, repr(line))
        for m in c["mistakes"]:
            for line in (m["wrong"] + "\n" + m["right"]).split("\n"):
                if len(line) > 30:
                    print("LONG mistake", c["id"], repr(line))
    json.dump(notes, open(CC / "notes-3.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-3.json", "a").write("\n")
    print("concepts", len(concepts))
