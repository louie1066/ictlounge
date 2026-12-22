"""Builds content/css-course/notes-6.json (CSS Basic Section 6 notes; key word cards, alt text and Remember points come from
make_css_section6.py). Run: python3 scripts/make_css_notes6.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section6 import T6, ALT6, REM6, CC, CSS, ONCE, DARK, pic, grad   # noqa: E402
from make_css_section2 import page   # noqa: E402
from make_css_notes5 import example, practise   # noqa: E402


def concept(cid, title, intro, words, steps, diagram, key, ex, mistakes, rem, practice):
    return {"id": cid, "lesson": cid, "title": title, "intro": f"<p>{intro}</p>",
            "terms": [{"term": T6[n]["word"], "say": T6[n]["say"]} for n in words], "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT6[key]}], "example": ex,
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM6[rem], "practice": practice}


def r(sel, *lines):
    """One rule. Lines are already indented (pic() and grad() give lists, so unpack them with *)."""
    return [sel + " {"] + list(lines) + ["}"]


ZOO = page(['<h1 class="a">Tree Zoo</h1>'])
PLAIN = page(['<div class="a"></div>', "<p>Art room</p>"])
TRIP = page(['<div class="hero">', "  <h1>Boat Trip</h1>", "</div>"])
H = "  height: 200px;"
EDGE = "  border: 2px solid gray;"
P = "  padding: 40px;"
W = "  color: white;"
C = "  background-size: cover;"
P2 = ["  text-align: center;", P]
C2 = [C, "  background-position: center;"]   # keeps the sun behind the heading

concepts = [
 concept("background-pictures", "Background pictures",
  "<code>background-image</code> puts a picture behind the content of a box. The file name goes inside <code>url()</code>. The picture does not make the box bigger, so an empty box needs a <code>height</code>.",
  ["background-image", "url()"],
  ["Choose a box and check that it has a height or some content.", "Write <code>background-image:</code>.", "Write <code>url()</code> with the file name in quotes inside it."],
  "css-background-image", "image",
  example("a zoo sign", "then change <code>tree.png</code> to <code>star.svg</code> and press Run.", ZOO, r(".a", H, *pic("tree.png")),
          ["The trees are behind the heading.", "The box is 200px tall, so there is room for the picture."]),
  [('background-image: "a.png";', "The file name goes inside <code>url()</code>.", 'background-image:\n  url("a.png");'),
   ('url("Star.SVG")', "The file is called <code>star.svg</code>, with small letters.", 'url("star.svg")')],
  1,
  [practise("Easy", "Add a picture", "Put <code>star.svg</code> behind the heading.", ZOO, r(".a", H), r(".a", H, *pic("star.svg")), "Use background-image and url()."),
   practise("Medium", "An empty box", "Make the empty box <code>150px</code> tall and show <code>sunset.jpg</code> in it.", PLAIN, [""],
            r(".a", "  height: 150px;", *pic("sunset.jpg")), "Two declarations: height and background-image."),
   practise("Challenge", "Fix the picture", "The box should show the robot. Fix both mistakes.", PLAIN,
            r(".a", H, "  backgroundimage:", '    url("robot.jpg");'), r(".a", H, *pic("robot.png")), "Check a hyphen and the end of the file name.")]),
 concept("repeat-size-and-position", "Repeat, size and position",
  "A small picture repeats like tiles. <code>no-repeat</code> shows it once. <code>background-size</code> sets how big it is: use a size, <code>cover</code> or <code>contain</code>. <code>background-position</code> sets where it sits.",
  ["background-repeat", "background-size", "cover", "contain", "background-position"],
  ["Add the picture with <code>background-image</code>.", "For a photo that fills the box, use <code>cover</code>.", "To see the whole picture, use <code>contain</code> with <code>no-repeat</code>.",
   "Use <code>background-position: center</code> to keep the middle in view."],
  "css-background-size", "size",
  example("a photo box", "then change <code>cover</code> to <code>contain</code> and press Run.", PLAIN,
          r(".a", H, *pic("sunset.jpg"), C, "  background-position: center;"),
          ["The photo fills the box from side to side.", "The middle of the photo stays in view.", "With <code>contain</code>, the photo repeats in the gap until you add <code>no-repeat</code>."]),
  [("background-repeat: none;", "The value is <code>no-repeat</code>.", "background-repeat:\n  no-repeat;"),
   ("background-position: middle;", "The word is <code>center</code>.", "background-position: center;")],
  2,
  [practise("Easy", "Small tiles", "Make each star <code>40px</code> wide.", PLAIN, r(".a", H, *pic("star.svg")), r(".a", H, *pic("star.svg"), "  background-size: 40px;"), "Use background-size."),
   practise("Medium", "One star", "Show one <code>80px</code> star in the middle of the box.", PLAIN, r(".a", H, EDGE, *pic("star.svg")),
            r(".a", H, EDGE, *pic("star.svg"), "  background-size: 80px;", *ONCE, "  background-position: center;"), "You need size, repeat and position."),
   practise("Challenge", "Fix the photo", "The photo should fill the box and be centred. Fix both mistakes.", PLAIN,
            r(".a", H, *pic("sunset.jpg"), "  background-size: covers;", "  background-position: centre;"),
            r(".a", H, *pic("sunset.jpg"), C, "  background-position: center;"), "Check the spelling of both values.")]),
 concept("colour-gradients", "Colour gradients",
  "<code>linear-gradient</code> blends colours in a straight line. It goes in <code>background-image</code>. With no direction it goes from top to bottom. To change that, write a direction first, such as <code>to right</code>.",
  ["Gradient", "linear-gradient()", "Direction"],
  ["Write <code>background-image:</code>.", "Write <code>linear-gradient()</code>.", "Inside the brackets, write a direction if you need one, then a comma.", "Add two or more colours with commas between them."],
  "css-linear-gradient", "linear",
  example("a soft sky", "then change <code>to right</code> to <code>to top</code> and press Run.", PLAIN, r(".a", H, *grad("linear", "to right", "pink, skyblue")),
          ["Pink is on the left and sky blue is on the right.", "The browser blends all the colours in between."]),
  [("background-color:\n  linear-gradient(red, blue);", "A gradient is a picture, not a colour.", "background-image:\n  linear-gradient(red, blue);"),
   ("linear-gradient(\n  right, red, tan)", "Write <code>to</code> before the side.", "linear-gradient(\n  to right, red, tan)")],
  3,
  [practise("Easy", "Two colours", "Blend from <code>gold</code> at the top to <code>red</code> at the bottom.", PLAIN, r(".a", H), r(".a", H, *grad("linear", "gold, red")), "No direction is needed."),
   practise("Medium", "Sideways", "Blend <code>red</code>, <code>gold</code> and <code>green</code> from left to right.", PLAIN, r(".a", H), r(".a", H, *grad("linear", "to right", "red, gold, green")), "Start with to right."),
   practise("Challenge", "Fix the gradient", "The box should go from navy to aqua, left to right. Fix both mistakes.", PLAIN,
            r(".a", H, "  background-color:", "    linear-gradient(", "      right,", "      navy, aqua);"), r(".a", H, *grad("linear", "to right", "navy, aqua")), "Check the property and the direction.")]),
 concept("round-gradients", "Round gradients",
  "<code>radial-gradient</code> starts in the middle and spreads out. Write <code>circle</code> first for a perfectly round shape. A colour stop, such as <code>30%</code>, says where a colour sits between the middle and the edge.",
  ["radial-gradient()", "Colour stop"],
  ["Write <code>background-image: radial-gradient()</code>.", "Write <code>circle,</code> if you want a round shape.", "Write the middle colour, then the edge colour.", "Add percentages to make a part bigger or smaller."],
  "css-radial-gradient", "radial",
  example("a moon at night", "then change <code>20%</code> to <code>50%</code> and press Run.", PLAIN, r(".a", H, *grad("radial", "circle", "white 20%, navy")),
          ["White is in the middle.", "The change to navy starts 20% of the way out."]),
  [("radial-gradient(\n  circle gold, red)", "A comma is missing after <code>circle</code>.", "radial-gradient(\n  circle, gold, red)"),
   ("radial-gradient(\n  gold, 30%, red)", "The colour stop goes after its colour, with no comma.", "radial-gradient(\n  gold 30%, red)")],
  4,
  [practise("Easy", "A glow", "Put <code>yellow</code> in the middle and <code>orange</code> at the edge.", PLAIN, r(".a", H), r(".a", H, *grad("radial", "yellow, orange")), "Use radial-gradient."),
   practise("Medium", "A round sun", "Make a circle: <code>gold</code> up to 40%, then <code>skyblue</code>.", PLAIN, r(".a", H), r(".a", H, *grad("radial", "circle", "gold 40%, skyblue")), "Use circle and a colour stop."),
   practise("Challenge", "Fix the light", "There should be a round light on black. Fix both mistakes.", PLAIN,
            r(".a", H, "  background-image:", "    radial-gradient(", "      circle", "      white, 25%, black);"), r(".a", H, *grad("radial", "circle", "white 25%, black")), "One comma is missing and one is not needed.")]),
 concept("text-on-a-picture", "Text on a picture",
  "Text on a photo can be hard to read. Add a dark <strong>overlay</strong>: a gradient with the same see-through black twice, written before the picture. Add a dark <code>background-color</code> in case the picture does not load.",
  ["Overlay"],
  ["Make the text white.", "Write the overlay first in <code>background-image</code>, then a comma, then the picture.", "Add a dark <code>background-color</code>.", "Look at the text over the brightest part of the picture. If it is hard to read, make the overlay darker."],
  "css-text-on-picture", "overlay",
  example("a boat trip", "then change both <code>0.6</code> to <code>0.2</code> and press Run.", TRIP, r(".hero", W, *P2, "  background-color: navy;", *DARK, *C2),
          ["The picture is darker, so the white text stands out.", "If the picture is missing, the box is navy and the text can still be read."]),
  [('url("a.jpg"),\nlinear-gradient(...)', "The first layer is on top, so the picture hides the overlay.", 'linear-gradient(...),\nurl("a.jpg")'),
   ("background-image:\n  rgba(0, 0, 0, 0.6),\n  ...", "A plain colour cannot be a layer above a picture. Use a gradient.", "background-image:\n  linear-gradient(\n    rgba(0, 0, 0, 0.6),\n    rgba(0, 0, 0, 0.6)),\n  ...")],
  5,
  [practise("Easy", "A safe colour", "Add a <code>background-color</code> of <code>navy</code> behind the picture.", TRIP, r(".hero", W, *P2, *DARK, *C2), r(".hero", W, *P2, "  background-color: navy;", *DARK, *C2), "Use background-color."),
   practise("Medium", "Add the overlay", "Add a black overlay of <code>0.6</code> on the picture.", TRIP, r(".hero", W, *P2, "  background-color: navy;", *pic("sunset.jpg"), *C2),
            r(".hero", W, *P2, "  background-color: navy;", *DARK, *C2), "Write linear-gradient() before url(), with a comma between them."),
   practise("Challenge", "Fix the banner", "The text should be white on a dark picture. Fix both mistakes.", TRIP,
            r(".hero", "  color: black;", *P2, "  background-color: navy;", "  background-image:", '    url("sunset.jpg"),', "    linear-gradient(", "      rgba(0, 0, 0, 0.6),", "      rgba(0, 0, 0, 0.6));", *C2),
            r(".hero", W, *P2, "  background-color: navy;", *DARK, *C2), "Check the text colour and the order of the layers.")]),
]

notes = {"title": "Section 6 Notes: Backgrounds",
         "summary": "Detailed notes for Section 6 of CSS Basic: background pictures, repeat, size and position, cover and contain, linear and radial gradients, and readable text on a picture, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-6.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-6.json", "a").write("\n")
    print("concepts", len(concepts))
