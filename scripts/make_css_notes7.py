"""Builds content/css-course/notes-7.json (CSS Basic Section 7 notes; key word cards, alt text and Remember points come from
make_css_section7.py). Run: python3 scripts/make_css_notes7.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_css_section7 import T7, ALT7, REM7, CC, CSS, LOOK, RING, NUDGE, r   # noqa: E402
from make_css_section2 import page   # noqa: E402
from make_css_notes5 import example, practise   # noqa: E402


def concept(cid, title, intro, words, steps, diagram, key, ex, mistakes, rem, practice):
    return {"id": cid, "lesson": cid, "title": title, "intro": f"<p>{intro}</p>",
            "terms": [{"term": T7[n]["word"], "say": T7[n]["say"]} for n in words], "steps": steps,
            "images": [{"src": f"css-course/{diagram}.svg", "alt": ALT7[key]}], "example": ex,
            "mistakes": [{"wrong": w, "why": y, "right": g} for w, y, g in mistakes], "remember": REM7[rem], "practice": practice}


SHOP = page(["<h2>Shop</h2>", "<button>Buy</button>", "<button>Sell</button>"])
DAYS = page(["<ul>"] + [f"  <li>{d}</li>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]] + ["</ul>"])
TIP = page(["<button>Save</button>", '<p class="tip">What is this?</p>'])
TILE = page(['<div class="a">Hi</div>', "<p>I stay here.</p>"])
BIG = r("button", *LOOK)
SMOOTH = r("button", *LOOK, "transition: 0.3s;")
SQ = ["width: 100px;", "margin: 40px;", "background-color: gold;"]
BOX = r(".a", *SQ, "transition: 0.3s;")
HOT = r("button:hover", "background-color: crimson;")
PAD = r("li", "padding: 6px;")

concepts = [
 concept("hover-styles", "Hover styles",
  "<code>:hover</code> styles an element while the mouse is over it. Write a normal rule first, then a second rule with <code>:hover</code> after the selector. Only write the styles that are different.",
  [":hover", "Pseudo-class"],
  ["Write the normal rule, such as <code>button { }</code>.", "Start a second rule: <code>button:hover { }</code>.", "Add only the styles that change.", "Run it and move the mouse over the button. On a phone, tap it."],
  "css-hover-state", "hover",
  example("two shop buttons", "then move your mouse over each button.", SHOP, BIG + HOT,
          ["Both buttons are navy.", "The button under the mouse turns crimson.", "The text stays white, because the hover rule does not change it."]),
  [("button :hover {", "The space makes it mean anything inside the button.", "button:hover {"), ("button.hover {", "A dot looks for a class called hover.", "button:hover {")],
  1,
  [practise("Easy", "A new colour", "Make the buttons <code>green</code> when the mouse is over them.", SHOP, BIG, BIG + r("button:hover", "background-color: green;"), "Add a button:hover rule."),
   practise("Medium", "Two changes", "On hover, make the background <code>gold</code> and the text <code>black</code>.", SHOP, BIG, BIG + r("button:hover", "background-color: gold;", "color: black;"), "Put two declarations in one hover rule."),
   practise("Challenge", "Fix the hover", "The buttons should turn teal on hover. Fix both mistakes.", SHOP, BIG + r("button: hover", "background-colour: teal;"), BIG + r("button:hover", "background-color: teal;"), "Check the space in the selector and the spelling of the property.")]),
 concept("keyboard-focus", "Keyboard focus",
  "Some people move around a page with the <strong>Tab</strong> key. <code>:focus</code> styles the element that is selected, so they can see where they are. A thick <code>outline</code> is easy to see.",
  [":focus", "outline"],
  ["Write a rule such as <code>button:focus { }</code>.", "Add an <code>outline</code> with a size, a style and a colour.", "Click in the preview, then press Tab to test it.", "To share a style, write <code>button:hover, button:focus { }</code>."],
  "css-focus-outline", "focus",
  example("a clear outline", "then click the word Shop and press Tab twice.", SHOP, BIG + r("button:focus", RING),
          ["The first Tab selects Buy and the second selects Sell.", "The outline does not move the buttons, because it takes up no space."]),
  [("outline: none;", "Keyboard users cannot see where they are.", "outline: 3px solid orange;"), ("button:tab {", "Tab is the key. The CSS word is <code>focus</code>.", "button:focus {")],
  2,
  [practise("Easy", "Add an outline", "Give the selected button an outline: <code>4px solid red</code>.", SHOP, BIG, BIG + r("button:focus", "outline: 4px solid red;"), "Use button:focus."),
   practise("Medium", "One rule for both", "Use one rule to turn the buttons <code>crimson</code> on hover and on focus.", SHOP, BIG, BIG + r("button:hover, button:focus", "background-color: crimson;"), "Put a comma between the two selectors."),
   practise("Challenge", "Fix the focus", "The selected button should have a 3px solid orange outline. Fix both mistakes.", SHOP, BIG + r("button:focused", "outline: 3 solid orange;"), BIG + r("button:focus", RING), "Check the word after the colon and the unit.")]),
 concept("first-and-nth-child", "First and nth child",
  "Pick elements by their <strong>place</strong> in the parent, with no class in the HTML. <code>:first-child</code> picks the first one. <code>:nth-child()</code> takes a number, <code>even</code> or <code>odd</code>.",
  [":first-child", ":nth-child()", "even and odd"],
  ["Find the parent, such as a list, and count its children from 1.", "For the first one, write <code>li:first-child</code>.", "For one place, write a number: <code>li:nth-child(3)</code>.", "For stripes, write <code>li:nth-child(even)</code>."],
  "css-nth-child", "nth",
  example("a striped list of days", "then change <code>even</code> to <code>odd</code> and press Run.", DAYS, PAD + r("li:nth-child(even)", "background-color: skyblue;"),
          ["Tue, Thu and Sat are items 2, 4 and 6, so they are blue.", "With <code>odd</code>, Mon, Wed and Fri are blue."]),
  [("li:nth-child even {", "The word goes inside brackets.", "li:nth-child(even) {"), ("li:nth-child(0) {", "Counting starts at 1, so 0 picks nothing.", "li:nth-child(1) {")],
  3,
  [practise("Easy", "The first day", "Make the first day <code>red</code>.", DAYS, PAD, PAD + r("li:first-child", "color: red;"), "Use li:first-child."),
   practise("Medium", "Stripes", "Give the odd days a <code>pink</code> background, and make day 6 bold.", DAYS, PAD, PAD + r("li:nth-child(odd)", "background-color: pink;") + r("li:nth-child(6)", "font-weight: bold;"), "You need two nth-child rules."),
   practise("Challenge", "Fix the stripes", "The even days should be gold and the last day bold. Fix both mistakes.", DAYS, PAD + r("li:nth-child(evens)", "background-color: gold;") + r("li:last", "font-weight: bold;"),
            PAD + r("li:nth-child(even)", "background-color: gold;") + r("li:last-child", "font-weight: bold;"), "Check the word in the brackets and the end of the last selector.")]),
 concept("the-cursor", "The cursor",
  "<code>cursor</code> changes the shape of the mouse pointer. Use <code>pointer</code> (a hand) for things people can click, <code>help</code> for extra information and <code>not-allowed</code> for things they cannot use now.",
  ["cursor", "pointer"],
  ["Decide what people can do with the element.", "Choose the shape that matches.", "Add <code>cursor</code> to the normal rule. You do not need <code>:hover</code>.", "Test it with a mouse. A phone has no pointer."],
  "css-cursor-shapes", "cursor",
  example("two useful cursors", "then move your mouse over the button and the question.", TIP, r("button", "cursor: pointer;") + r(".tip", "cursor: help;"),
          ["The button shows a hand.", "The question shows a question mark."]),
  [("cursor: hand;", "The value is called <code>pointer</code>.", "cursor: pointer;"), ("p { cursor: pointer; }", "A hand on plain text makes people think they can click it.", "button { cursor: pointer; }")],
  4,
  [practise("Easy", "Show a hand", "Show a hand on the button.", TIP, r("button", "padding: 10px;"), r("button", "padding: 10px;", "cursor: pointer;"), "Use cursor: pointer."),
   practise("Medium", "Switched off", "The button cannot be used. Give it the <code>not-allowed</code> cursor and make its text <code>gray</code>.", TIP, [""], r("button", "cursor: not-allowed;", "color: gray;"), "Two declarations in one button rule."),
   practise("Challenge", "Fix the cursors", "The button needs a hand and the tip needs a question mark. Fix both mistakes.", TIP, r("button", "cursor: click;") + r(".tip", "curser: help;"), r("button", "cursor: pointer;") + r(".tip", "cursor: help;"), "One value is wrong and one property is spelled wrong.")]),
 concept("smooth-changes", "Smooth changes",
  "<code>transition</code> makes a style change smoothly. Write the property and the time: <code>transition: color 0.3s;</code>. If you write only the time, every style that can change smoothly will do so.",
  ["transition", "Duration"],
  ["Write the normal rule and the hover rule.", "Add <code>transition</code> to the <strong>normal</strong> rule.", "Give it a time in seconds, such as <code>0.3s</code>.", "Test it. The change should be smooth when the mouse arrives and when it leaves."],
  "css-transition-time", "transition",
  example("a smooth button", "then change <code>0.3s</code> to <code>2s</code> and press Run.", SHOP, SMOOTH + HOT,
          ["The colour takes 0.3 seconds to change.", "2 seconds feels slow. Short times work best for buttons."]),
  [("transition: 0.3;", "The time needs a unit.", "transition: 0.3s;"), ("transition: 0.3s color red;", "Write only the property and the time. The new colour goes in the hover rule.", "transition: color 0.3s;")],
  5,
  [practise("Easy", "Make it smooth", "Make every change on the buttons take <code>0.5s</code>.", SHOP, BIG + HOT, r("button", *LOOK, "transition: 0.5s;") + HOT, "Add transition to the button rule."),
   practise("Medium", "Only the background", "On hover, make the background <code>teal</code> smoothly in <code>0.4s</code>. Name the property in the transition.", SHOP, BIG,
            r("button", *LOOK, "transition:", "  background-color 0.4s;") + r("button:hover", "background-color: teal;"), "Write the property name before the time."),
   practise("Challenge", "Smooth both ways", "The change should be smooth when the mouse arrives and when it leaves. Fix both mistakes.", SHOP, BIG + r("button:hover", "background-color: crimson;", "transition: 0.3;"), SMOOTH + HOT, "Check the unit, then move the line to the other rule.")]),
 concept("transforms", "Transforms",
  "<code>transform</code> changes how an element is drawn. <code>scale()</code> changes its size, <code>rotate()</code> turns it and <code>translate()</code> moves it. Other elements stay where they are.",
  ["transform", "scale()", "rotate()", "translate()"],
  ["Write <code>transform:</code> in the hover rule.", "Add <code>scale(1.1)</code>, <code>rotate(10deg)</code> or <code>translate(0, -5px)</code>.", "For two changes, put both in the same line with a space between them.", "Add a <code>transition</code> to the normal rule to make it smooth."],
  "css-transform-types", "transform",
  example("a box that turns", "then change <code>rotate(15deg)</code> to <code>scale(1.5)</code> and press Run.", TILE, BOX + r(".a:hover", "transform: rotate(15deg);"),
          ["The box turns 15 degrees while the mouse is over it.", "The words under it do not move."]),
  [("transform: rotate(10);", "An angle needs <code>deg</code>.", "transform: rotate(10deg);"), ("transform: scale(2);\ntransform: rotate(5deg);", "The second line replaces the first.", "transform:\n  scale(2) rotate(5deg);")],
  6,
  [practise("Easy", "Grow", "Make the box grow to <code>1.2</code> times its size on hover.", TILE, BOX, BOX + r(".a:hover", "transform: scale(1.2);"), "Use scale in a .a:hover rule."),
   practise("Medium", "Lift up", "Move the box <code>5px</code> up on hover.", TILE, BOX, BOX + r(".a:hover", *NUDGE), "Use translate with 0 first, then a minus number."),
   practise("Challenge", "Fix the box", "On hover the box should grow to 1.2 and turn 10 degrees. Fix both mistakes.", TILE, BOX + r(".a:hover", "transform: scale(1.2);", "transform: rotate(10);"),
            BOX + r(".a:hover", "transform:", "  scale(1.2)", "  rotate(10deg);"), "Use one transform, and check the unit.")]),
]

notes = {"title": "Section 7 Notes: Hover and Simple Effects",
         "summary": "Detailed notes for Section 7 of CSS Basic: hover styles, keyboard focus, first and nth child, cursors, smooth transitions and transforms, with diagrams, worked examples, common mistakes and practice tasks.",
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
    json.dump(notes, open(CC / "notes-7.json", "w"), indent=1, ensure_ascii=False)
    open(CC / "notes-7.json", "a").write("\n")
    print("concepts", len(concepts))
