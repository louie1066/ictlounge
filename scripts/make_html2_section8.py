"""Builds content/html-course-2/section-8.json (HTML and CSS Advanced, Section 8 Forms).
Run: python3 scripts/make_html2_section8.py
Diagrams come from scripts/make_html2_diagrams.py (section_8). Notes: scripts/make_html2_notes8.py reuses T, ALT, REM, C2, L and page from here.
The form catcher (first used here) shows what a form would send, so every lesson can use real forms.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402
from make_html2_section3 import cnt, has, lacks, NO_STYLE_ATTR   # noqa: E402
from make_html2_section4 import atleast   # noqa: E402

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {k: alt_of(f"html2-form-{k}") for k in ["parts", "label", "types", "choices", "textarea", "validation", "style"]}


def hasattr_(selector, name, label, fail, value=None):
    """attr check: some element matching the selector has the attribute (and the value, when given)."""
    c = {"type": "attr", "selector": selector, "name": name, "label": label, "fail": fail}
    if value is not None:
        c["value"] = value
    return c


T = {
    "form": {"word": "form", "say": "Holds all the boxes of one form, and sends their answers.", "eg": "<form> ... </form>", "mark": "<form>"},
    "name attribute": {"word": "name attribute", "say": "The label an answer is sent under. A box with no name is not sent.", "eg": "<input name=\"age\">", "mark": "name=\"age\""},
    "submit button": {"word": "submit button", "say": "The button that sends the form.", "eg": "<button>Send</button>", "mark": "<button>"},
    "input": {"word": "input", "say": "A box where the visitor types or picks an answer.", "eg": "<input name=\"city\">", "mark": "<input"},
    "label": {"word": "label", "say": "The words that say what a box is for.", "eg": "<label for=\"nm\">Name</label>", "mark": "<label"},
    "for and id": {"word": "for and id", "say": "The for of a label matches the id of its box. Then clicking the label selects the box.", "eg": "for=\"nm\" ... id=\"nm\"", "mark": "id=\"nm\""},
    "type attribute": {"word": "type attribute", "say": "Decides what kind of box an input is.", "eg": "<input type=\"date\">", "mark": "type=\"date\""},
    "email and number": {"word": "email and number", "say": "Types that check the answer looks like an email address, or is a number.", "eg": "type=\"email\"  type=\"number\"", "mark": "type=\"email\""},
    "password": {"word": "password", "say": "A type that shows dots instead of the letters typed.", "eg": "<input type=\"password\">", "mark": "type=\"password\""},
    "radio button": {"word": "radio button", "say": "A round button for picking one choice. Buttons with the same name belong together.", "eg": "<input type=\"radio\" name=\"size\">", "mark": "type=\"radio\""},
    "checkbox": {"word": "checkbox", "say": "A square box you can tick. Tick as many as you like.", "eg": "<input type=\"checkbox\" name=\"club\">", "mark": "type=\"checkbox\""},
    "select": {"word": "select", "say": "A drop-down list of choices.", "eg": "<select name=\"class\"> ... </select>", "mark": "<select"},
    "option": {"word": "option", "say": "One choice inside a select.", "eg": "<option>Class 9A</option>", "mark": "<option>"},
    "textarea": {"word": "textarea", "say": "A big box for answers with several lines.", "eg": "<textarea name=\"about\"></textarea>", "mark": "<textarea"},
    "value attribute": {"word": "value attribute", "say": "The text a box starts with, or the answer a choice sends.", "eg": "<input name=\"city\" value=\"Paris\">", "mark": "value=\"Paris\""},
    "button": {"word": "button", "say": "A button you can click. In a form it sends the answers.", "eg": "<button type=\"submit\">Send</button>", "mark": "type=\"submit\""},
    "required": {"word": "required", "say": "The form will not send while this box is empty.", "eg": "<input name=\"mail\" required>", "mark": "required"},
    "placeholder": {"word": "placeholder", "say": "Grey hint text inside an empty box.", "eg": "placeholder=\"you@school.com\"", "mark": "placeholder"},
    "min and max": {"word": "min and max", "say": "The smallest and the largest number or date the box allows.", "eg": "<input type=\"number\" min=\"10\" max=\"18\">", "mark": "min=\"10\" max=\"18\""},
    "validation": {"word": "validation", "say": "Checking answers before they are sent.", "eg": "required  min  max  type=\"email\"", "mark": "required"},
    ":focus": {"word": ":focus", "say": "Styles the box the visitor is typing in.", "eg": "input:focus { border-color: blue; }", "mark": "input:focus"},
    "attribute selector": {"word": "attribute selector", "say": "Picks tags by one of their attributes.", "eg": "input[type=\"text\"] { padding: 10px; }", "mark": "[type=\"text\"]"},
}

REM = {
    1: ["A form needs a <code>form</code> tag, and every box needs a <code>name</code>.", "A box with no name is not sent."],
    2: ["Give every box a <code>label</code>.", "Match the label's <code>for</code> to the box's <code>id</code>, and clicking the label selects the box."],
    3: ["The <code>type</code> changes the box: <code>email</code>, <code>number</code>, <code>date</code>, <code>password</code>, <code>color</code> and <code>range</code>.", "One tag, <code>input</code>, makes all of them."],
    4: ["Radio buttons share one <code>name</code> and send one answer.", "Checkboxes send every box that is ticked.", "A <code>select</code> holds <code>option</code> tags."],
    5: ["Use <code>textarea</code> for long answers. It has a start tag and an end tag.", "The <code>button</code> sends the form."],
    6: ["<code>required</code>, <code>min</code>, <code>max</code> and <code>placeholder</code> help visitors fill the form in correctly.", "A real website must check the answers again on the server."],
    7: ["Style boxes with tag and attribute selectors, such as <code>input[type=\"text\"]</code>.", "Use <code>:focus</code> to show where the visitor is typing."],
    8: ["A form needs <code>form</code>, a <code>name</code> on every box and a button.", "Use <code>label</code>, the right <code>type</code>, <code>required</code> and <code>min</code> and <code>max</code> to help visitors, and <code>:focus</code> to style the box in use."],
}

lessons = []

# ---------- Lesson 1: what forms are for ----------
F1 = ["<form>", "  <p>Your name: <input name=\"name\"></p>", "  <p>Your age: <input name=\"age\"></p>", "  <button>Send</button>", "</form>"]
lessons.append({"id": "what-forms-are-for", "title": "What Forms Are For",
 "summary": "Build your first form with a form tag, boxes that have names, and a button, and see what the form would send.",
 "steps": [
  {"type": "learn", "title": "Asking questions",
   "html": "<p>Web pages do not only show things. They also ask questions. A sign-up page asks for your name. A search box asks what you want to find. A feedback page asks what you think. All of these are <strong>forms</strong>.</p>"
           "<p>The <strong>form</strong> tag holds all the boxes of one form. When the visitor sends it, the answers from every box inside are sent together.</p><!--term-->"
           "<p>Each box needs a <strong>name attribute</strong>. The name is the label the answer is sent under. A box with no name is not sent at all.</p><!--term-->"
           "<p>A <strong>submit button</strong> sends the form. Inside a form, the <code>button</code> tag is a submit button. Look at the picture.</p><!--term-->",
   "terms": [T["form"], T["name attribute"], T["submit button"]],
   "image": img("html2-form-parts", ALT["parts"]),
   "code": F1,
   "after": "<ul><li>Try it. Type a name and an age, then press <strong>Send</strong>.</li><li>A box appears under the preview. It shows what the form would send: <code>name=Sam</code> and <code>age=13</code>.</li><li>On a real website the answers go to a server. Here, the page keeps them so you can see them.</li><li>The <code>input</code> tag makes a box. You will learn more about it in the next lesson.</li></ul>",
   "cheat": [{"code": "<form> ... </form>", "say": "Holds the boxes and the button of one form."}, {"code": "<input name=\"age\">", "say": "A box. The name is the label its answer is sent under."}, {"code": "<button>Send</button>", "say": "Sends the form."}]},
  {"type": "quiz", "ask": "Which tag holds all the boxes of one form?",
   "options": ["form", "box", "input", "button"], "answer": 0,
   "explain": "The form tag holds the boxes and the button. Without it, nothing is sent."},
  {"type": "quiz", "ask": "True or false? A box with no <code>name</code> attribute is still sent with the form.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Only boxes with a name are sent. The name is the label the answer travels under."},
  {"type": "quiz", "predict": True, "ask": "Predict what the form sends. Choose your answer, then run it to check.",
   "code": ["<form>", "  <input name=\"colour\" value=\"blue\">", "  <input value=\"red\">", "  <button>Send</button>", "</form>"],
   "options": ["Only colour=blue", "colour=blue and red=red", "Nothing", "colour=red"], "answer": 0,
   "explain": "The value attribute is the text already in the box. The second box has no name, so it is not sent. Only colour=blue goes.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the form so it sends an email address.",
   "code": L("<[[form]]>", "  <p>Email: <input [[name]]=\"email\"></p>", "  <[[button]]>Send</button>", "</form>"),
   "extra": ["div", "id", "link"],
   "explain": "The form tag holds the box and the button. The name attribute gives the answer its label, and the button sends the form."},
  {"type": "code", "title": "Spot the bug: the age is not sent",
   "html": "<p>Press <strong>Send</strong> and look at the box under the preview. Only the name is sent. Fix the form so the age is sent too.</p>",
   "starter": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Age: <input></p>", "  <button>Send</button>", "</form>"],
   "hint": "The age box has no name. Add name=\"age\" to it.",
   "checks": [cnt("input[name]", "Both boxes have a name", "Give the age box a name, such as <code>name=\"age\"</code>.", min=2), VALID],
   "solution": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Age: <input name=\"age\"></p>", "  <button>Send</button>", "</form>"]},
  {"type": "code", "title": "Your turn: a sign-up form",
   "html": "<p>Build a sign-up form for a chess club with:</p><ul><li>A <strong>form</strong> tag.</li><li>Three boxes, for the name, the age and the favourite colour. Give each box a <strong>name</strong>.</li><li>A <strong>button</strong> to send it.</li></ul><p>Press <strong>Send</strong> to see what it would send.</p>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "<form>, then three <p> lines such as <p>Name: <input name=\"name\"></p>, then <button>Send</button>, then </form>.",
   "checks": [cnt("form", "The page has a form", "Add a <code>&lt;form&gt;</code> tag, and close it with <code>&lt;/form&gt;</code>."),
              cnt("form input[name]", "The form has three boxes with a name", "Add three <code>&lt;input&gt;</code> boxes inside the form. Give each one a <code>name</code>.", min=3),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> inside the form to send it."), VALID],
   "solution": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Age: <input name=\"age\"></p>", "  <p>Favourite colour: <input name=\"colour\"></p>", "  <button>Send</button>", "</form>"]},
 ]})

# ---------- Lesson 2: text boxes and labels ----------
F2 = ["<form>", "  <label for=\"nm\">Your name</label>", "  <input id=\"nm\" name=\"name\">", "  <button>Send</button>", "</form>"]
LABEL_PAIR = "<label[^>]*\\sfor\\s*=\\s*[\"'](\\w+)[\"'][^>]*>[\\s\\S]*?<input[^>]*\\sid\\s*=\\s*[\"']\\1[\"']"
lessons.append({"id": "text-boxes-and-labels", "title": "Text Boxes and Labels",
 "summary": "Make text boxes with input, and add a label to each one so visitors know what to type.",
 "steps": [
  {"type": "learn", "title": "A box and its words",
   "html": "<p>The <strong>input</strong> tag makes a box where the visitor types or picks an answer. It has no end tag. A plain input is a text box.</p><!--term-->"
           "<p>A box needs words that say what to type. The <strong>label</strong> tag holds those words. Screen readers read the label out loud when the visitor reaches the box.</p><!--term-->"
           "<p>To join a label to its box, give the box an <code>id</code>, and write the same word in the label's <code>for</code>. Together they are <strong>for and id</strong>. Now clicking the words puts the cursor in the box. Look at the picture.</p><!--term-->",
   "terms": [T["input"], T["label"], T["for and id"]],
   "image": img("html2-form-label", ALT["label"]),
   "code": F2,
   "after": "<ul><li>Try it. Click the words <strong>Your name</strong>. The cursor jumps into the box.</li><li>Change <code>for=\"nm\"</code> to <code>for=\"xx\"</code> and press Run. Clicking the words does nothing now, because the two words no longer match.</li><li>The <code>id</code> joins the label to the box. The <code>name</code> is for the answer that is sent. They are different jobs.</li></ul>",
   "cheat": [{"code": "<label for=\"nm\">Name</label>", "say": "The words for a box. The for matches the box's id."}, {"code": "<input id=\"nm\" name=\"name\">", "say": "The box. The id joins it to its label."}]},
  {"type": "quiz", "ask": "Which tag makes a box where the visitor can type?",
   "options": ["input", "label", "form", "text"], "answer": 0,
   "explain": "input makes the box. label only holds the words beside it, and there is no text tag."},
  {"type": "quiz", "ask": "True or false? A label is joined to its box when the label's <code>for</code> matches the box's <code>id</code>.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The two words must be the same. Then clicking the label selects the box."},
  {"type": "quiz", "predict": True, "ask": "Predict what happens when you click the words <strong>City</strong>. Choose your answer, then run it to check.",
   "code": ["<form>", "  <label for=\"town\">City</label>", "  <input id=\"city\" name=\"city\">", "</form>"],
   "options": ["Nothing, because for and id do not match", "The cursor jumps into the box", "The form is sent", "The words turn blue"], "answer": 0,
   "explain": "The label says town but the box is called city. The words do not match, so the label is not joined to the box.",
   "remember": REM[2]},
  {"type": "fill", "ask": "Complete the label and the box so they are joined.",
   "code": L("<label [[for]]=\"email\">Email</label>", "<input [[id]]=\"email\" name=\"email\">"),
   "extra": ["class", "type", "href"],
   "explain": "The label uses for and the box uses id. Both hold the same word, email."},
  {"type": "code", "title": "Spot the bug: the label is not joined",
   "html": "<p>Click the words <strong>Favourite food</strong>. Nothing happens. Fix the words so the label is joined to its box.</p>",
   "starter": ["<form>", "  <label for=\"fruit\">Favourite food</label>", "  <input id=\"food\" name=\"food\">", "</form>"],
   "hint": "The for and the id must hold the same word. Change fruit to food, or food to fruit.",
   "checks": [has(LABEL_PAIR, "The label's for matches the box's id", "Make the label's <code>for</code> and the box's <code>id</code> the same word."), VALID],
   "solution": ["<form>", "  <label for=\"food\">Favourite food</label>", "  <input id=\"food\" name=\"food\">", "</form>"]},
  {"type": "code", "title": "Your turn: a labelled form",
   "html": "<p>Build a form with two boxes. Give each box a <strong>label</strong>. Join each label to its box with <strong>for</strong> and <strong>id</strong>, and give each box a <strong>name</strong>. Ask for a first name and a last name. Add a button.</p>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "<label for=\"first\">First name</label> <input id=\"first\" name=\"first\"> then the same again for the last name, then a <button>.",
   "checks": [cnt("form label[for]", "Both boxes have a label with a for", "Add a <code>&lt;label for=\"...\"&gt;</code> for each box.", min=2),
              cnt("form input[id][name]", "Both boxes have an id and a name", "Give each box an <code>id</code> and a <code>name</code>.", min=2),
              has(LABEL_PAIR, "Each label's for matches a box's id", "Make each label's <code>for</code> the same word as its box's <code>id</code>.", min=2),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> to send the form."), VALID],
   "solution": ["<form>", "  <p><label for=\"first\">First name</label> <input id=\"first\" name=\"first\"></p>", "  <p><label for=\"last\">Last name</label> <input id=\"last\" name=\"last\"></p>", "  <button>Send</button>", "</form>"]},
 ]})

# ---------- Lesson 3: input types ----------
F3 = ["<form>", "  <p>Email: <input type=\"email\" name=\"mail\"></p>", "  <p>Age: <input type=\"number\" name=\"age\"></p>", "  <p>Birthday: <input type=\"date\" name=\"birthday\"></p>",
      "  <p>Password: <input type=\"password\" name=\"pass\"></p>", "  <p>Colour: <input type=\"color\" name=\"colour\"></p>", "  <p>Volume: <input type=\"range\" name=\"volume\"></p>", "  <button>Send</button>", "</form>"]
lessons.append({"id": "input-types", "title": "Input Types",
 "summary": "Change an input into an email box, a number box, a date picker, a password box, a colour picker or a slider with the type attribute.",
 "steps": [
  {"type": "learn", "title": "One tag, many boxes",
   "html": "<p>The <code>input</code> tag can make many kinds of box. The <strong>type attribute</strong> decides which one. With no type, you get a plain text box.</p><!--term-->"
           "<p>Two types check the answer. <strong>email</strong> checks that the answer looks like an email address, and <strong>number</strong> only allows numbers. On a phone, they also show a keyboard made for the job.</p><!--term-->"
           "<p>The <strong>password</strong> type shows dots instead of the letters, so someone looking over your shoulder cannot read it.</p><!--term-->"
           "<p>Other types are <code>date</code> (a calendar), <code>color</code> (a colour picker) and <code>range</code> (a slider). Look at the picture.</p>",
   "terms": [T["type attribute"], T["email and number"], T["password"]],
   "image": img("html2-form-types", ALT["types"]),
   "code": F3,
   "after": "<ul><li>Try it. Click each box and see what it does.</li><li>Type letters into the age box. It only takes numbers.</li><li>Press <strong>Send</strong>. The password box still sends what you typed. The dots only hide it on the screen.</li></ul>",
   "cheat": [{"code": "type=\"email\"", "say": "A box for an email address."}, {"code": "type=\"number\"", "say": "A box for numbers only."}, {"code": "type=\"password\"", "say": "A box that shows dots."}, {"code": "type=\"date\"  type=\"color\"  type=\"range\"", "say": "A calendar, a colour picker and a slider."}]},
  {"type": "quiz", "ask": "Which input type shows dots instead of the letters typed?",
   "options": ["password", "secret", "hidden", "dots"], "answer": 0,
   "explain": "type=\"password\" shows dots. There are no secret or dots types, and hidden makes no box at all."},
  {"type": "quiz", "ask": "True or false? You need a different tag for an email box and a number box.",
   "options": ["True", "False"], "answer": 1,
   "explain": "It is always the input tag. Only the type attribute changes."},
  {"type": "quiz", "predict": True, "ask": "Predict what this box looks like. Choose your answer, then run it to check.",
   "code": ["<form>", "  <p>Pick one: <input type=\"color\" name=\"c\"></p>", "</form>"],
   "options": ["A plain text box", "A colour box you click to pick a colour", "A slider", "A calendar"], "answer": 1,
   "explain": "type=\"color\" makes a colour picker. The browser shows a coloured box, and clicking it opens the colour choices.",
   "remember": REM[3]},
  {"type": "fill", "ask": "Complete the form so the browser checks each answer.",
   "code": L("<form>", "  <p>Email: <input type=\"[[email]]\" name=\"mail\"></p>", "  <p>Age: <input type=\"[[number]]\" name=\"age\"></p>", "  <p>Password: <input type=\"[[password]]\" name=\"pass\"></p>", "</form>"),
   "extra": ["date", "range"],
   "explain": "email checks for an address, number allows only numbers, and password hides the letters."},
  {"type": "code", "title": "Spot the bug: no email check",
   "html": "<p>Type <code>hello</code> in the box and press <strong>Send</strong>. It is sent, because there is no type that checks it. Fix the type so the browser checks for an email address.</p>",
   "starter": ["<form>", "  <p>Email: <input type=\"mail\" name=\"mail\"></p>", "  <button>Send</button>", "</form>"],
   "hint": "There is no type called mail. The type is email.",
   "checks": [hasattr_("input", "type", "The box has type email", "Change <code>type=\"mail\"</code> to <code>type=\"email\"</code>.", "email"),
              lacks("type\\s*=\\s*[\"']mail[\"']", "There is no type mail", "There is no <code>mail</code> type. Use <code>email</code>."), VALID],
   "solution": ["<form>", "  <p>Email: <input type=\"email\" name=\"mail\"></p>", "  <button>Send</button>", "</form>"]},
  {"type": "code", "title": "Your turn: a profile form",
   "html": "<p>Build a profile form with a box for each of these. Give each box a <strong>name</strong>:</p><ul><li>An <strong>email</strong> address.</li><li>An <strong>age</strong> (numbers only).</li><li>A <strong>birthday</strong> (a date).</li><li>A <strong>password</strong>.</li></ul><p>Add a button.</p>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "Use <input type=\"email\" name=\"mail\">, then type=\"number\", type=\"date\" and type=\"password\". End with <button>Send</button>.",
   "checks": [cnt("input[type=\"email\"][name]", "There is an email box with a name", "Add <code>&lt;input type=\"email\" name=\"mail\"&gt;</code>."),
              cnt("input[type=\"number\"][name]", "There is a number box with a name", "Add <code>&lt;input type=\"number\" name=\"age\"&gt;</code>."),
              cnt("input[type=\"date\"][name]", "There is a date box with a name", "Add <code>&lt;input type=\"date\" name=\"birthday\"&gt;</code>."),
              cnt("input[type=\"password\"][name]", "There is a password box with a name", "Add <code>&lt;input type=\"password\" name=\"pass\"&gt;</code>."),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> to send the form."), VALID],
   "solution": ["<form>", "  <p>Email: <input type=\"email\" name=\"mail\"></p>", "  <p>Age: <input type=\"number\" name=\"age\"></p>", "  <p>Birthday: <input type=\"date\" name=\"birthday\"></p>", "  <p>Password: <input type=\"password\" name=\"pass\"></p>", "  <button>Send</button>", "</form>"]},
 ]})

# ---------- Lesson 4: choices ----------
F4 = ["<form>", "  <p>Size:", "    <label><input type=\"radio\" name=\"size\" value=\"small\"> Small</label>", "    <label><input type=\"radio\" name=\"size\" value=\"large\"> Large</label>", "  </p>",
      "  <p>Clubs:", "    <label><input type=\"checkbox\" name=\"club\" value=\"chess\"> Chess</label>", "    <label><input type=\"checkbox\" name=\"club\" value=\"art\"> Art</label>", "  </p>",
      "  <p>Class:", "    <select name=\"class\">", "      <option>Class 9A</option>", "      <option>Class 9B</option>", "    </select>", "  </p>", "  <button>Send</button>", "</form>"]
lessons.append({"id": "choices", "title": "Choices: Radio Buttons, Checkboxes and Select",
 "summary": "Let visitors pick one choice with radio buttons, many with checkboxes, or one from a drop-down list with select.",
 "steps": [
  {"type": "learn", "title": "Pick one, or pick many",
   "html": "<p>Sometimes you do not want the visitor to type. You want them to choose.</p>"
           "<p>A <strong>radio button</strong> is a round button for picking one choice. Give every button of one group the same <code>name</code>. Picking one switches the others off.</p><!--term-->"
           "<p>A <strong>checkbox</strong> is a square box you tick. Tick as many as you like. Each ticked box is sent.</p><!--term-->",
   "terms": [T["radio button"], T["checkbox"]],
   "image": img("html2-form-choices", ALT["choices"]),
   "code": F4[:9] + ["  <button>Send</button>", "</form>"],
   "after": "<ul><li>Try it. Pick a size. Picking Large switches Small off.</li><li>Tick both clubs. The form sends two answers, <code>club=chess</code> and <code>club=art</code>.</li><li>Each choice has a <code>value</code>. The value is the answer that is sent when the choice is picked.</li></ul>",
   "cheat": [{"code": "<input type=\"radio\" name=\"size\" value=\"small\">", "say": "One choice. All the buttons of one group share the name."}, {"code": "<input type=\"checkbox\" name=\"club\" value=\"art\">", "say": "A box to tick. Tick as many as you like."}]},
  {"type": "learn", "title": "A drop-down list",
   "html": "<p>A <strong>select</strong> is a drop-down list. It saves space when there are many choices, such as a list of classes.</p><!--term-->"
           "<p>Each choice in the list is an <strong>option</strong> tag, inside the select. The words between the option tags are what the visitor sees and what is sent.</p><!--term-->",
   "terms": [T["select"], T["option"]],
   "code": F4[:1] + F4[9:],
   "after": "<ul><li>Try it. Click the list and pick a class.</li><li>The name goes on the <code>select</code>, not on each option.</li><li>Use radio buttons for a few choices that you want to see. Use a select for a long list.</li></ul>",
   "cheat": [{"code": "<select name=\"class\"> <option>9A</option> </select>", "say": "A drop-down list. Each option is one choice."}]},
  {"type": "quiz", "ask": "Which lets the visitor pick only one choice from a few?",
   "options": ["Radio buttons", "Checkboxes", "A textarea", "A password box"], "answer": 0,
   "explain": "Radio buttons of one group allow one choice. Checkboxes allow any number."},
  {"type": "quiz", "ask": "True or false? Radio buttons that belong together share the same <code>name</code>.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The shared name is what puts them in one group, so picking one switches the others off."},
  {"type": "quiz", "predict": True, "ask": "Predict what you can do with these two buttons. Choose your answer, then run it to check.",
   "code": ["<form>", "  <label><input type=\"radio\" name=\"a\"> Cats</label>", "  <label><input type=\"radio\" name=\"b\"> Dogs</label>", "</form>"],
   "options": ["Pick Cats and Dogs at the same time", "Pick only one of them", "Pick neither", "Pick Dogs only"], "answer": 0,
   "explain": "The two buttons have different names, so they are not in the same group. Both can be picked. They need the same name.",
   "remember": REM[4]},
  {"type": "fill", "ask": "Complete the form with a radio button, a checkbox and a drop-down list.",
   "code": L("<input type=\"[[radio]]\" name=\"pet\" value=\"cat\"> Cat", "<input type=\"[[checkbox]]\" name=\"club\" value=\"chess\"> Chess", "<[[select]] name=\"class\">", "  <[[option]]>Class 9A</option>", "</select>"),
   "extra": ["text", "list"],
   "explain": "radio picks one, checkbox ticks many, and a select holds option tags."},
  {"type": "code", "title": "Spot the bug: two answers at once",
   "html": "<p>Pick <strong>Small</strong>, then pick <strong>Large</strong>. Both stay picked. The three buttons are meant to be one group. Give all three the same name, <code>size</code>.</p>",
   "starter": ["<form>", "  <label><input type=\"radio\" name=\"a\" value=\"small\"> Small</label>", "  <label><input type=\"radio\" name=\"b\" value=\"medium\"> Medium</label>", "  <label><input type=\"radio\" name=\"c\" value=\"large\"> Large</label>", "</form>"],
   "hint": "Change name=\"a\", name=\"b\" and name=\"c\" to name=\"size\".",
   "checks": [cnt("input[type=\"radio\"][name=\"size\"]", "All three buttons share the name size", "Give all three radio buttons the same name: <code>name=\"size\"</code>.", min=3), VALID],
   "solution": ["<form>", "  <label><input type=\"radio\" name=\"size\" value=\"small\"> Small</label>", "  <label><input type=\"radio\" name=\"size\" value=\"medium\"> Medium</label>", "  <label><input type=\"radio\" name=\"size\" value=\"large\"> Large</label>", "</form>"]},
  {"type": "code", "title": "Your turn: a pizza order",
   "html": "<p>Build a pizza order form with:</p><ul><li>Three <strong>radio buttons</strong> for the size. Use the name <code>size</code> for all three.</li><li>Three <strong>checkboxes</strong> for the toppings.</li><li>A <strong>select</strong> with three <strong>options</strong>, for the drink.</li><li>A button.</li></ul>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "Radio: <label><input type=\"radio\" name=\"size\" value=\"small\"> Small</label> three times. Checkbox: type=\"checkbox\" name=\"topping\". Then <select name=\"drink\"> with three <option> tags.",
   "checks": [cnt("input[type=\"radio\"][name=\"size\"]", "There are three radio buttons with the name size", "Add three radio buttons that all use <code>name=\"size\"</code>.", min=3),
              cnt("input[type=\"checkbox\"][name]", "There are three checkboxes with a name", "Add three checkboxes, each with a <code>name</code>.", min=3),
              cnt("select[name] option", "The select has three options", "Add a <code>&lt;select name=\"drink\"&gt;</code> with three <code>&lt;option&gt;</code> tags.", min=3),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> to send the form."), VALID],
   "solution": ["<form>", "  <p>Size:", "    <label><input type=\"radio\" name=\"size\" value=\"small\"> Small</label>", "    <label><input type=\"radio\" name=\"size\" value=\"medium\"> Medium</label>", "    <label><input type=\"radio\" name=\"size\" value=\"large\"> Large</label>", "  </p>",
                "  <p>Toppings:", "    <label><input type=\"checkbox\" name=\"topping\" value=\"cheese\"> Cheese</label>", "    <label><input type=\"checkbox\" name=\"topping\" value=\"ham\"> Ham</label>", "    <label><input type=\"checkbox\" name=\"topping\" value=\"olives\"> Olives</label>", "  </p>",
                "  <p>Drink:", "    <select name=\"drink\">", "      <option>Water</option>", "      <option>Juice</option>", "      <option>Milk</option>", "    </select>", "  </p>", "  <button>Order</button>", "</form>"]},
 ]})

# ---------- Lesson 5: textarea and button ----------
F5 = ["<form>", "  <p><label for=\"nm\">Name</label> <input id=\"nm\" name=\"name\" value=\"Sam\"></p>", "  <p><label for=\"about\">About you</label></p>", "  <textarea id=\"about\" name=\"about\" rows=\"4\" cols=\"30\">I like chess.</textarea>",
      "  <p><button type=\"submit\">Send</button></p>", "</form>"]
lessons.append({"id": "textarea-and-button", "title": "Longer Answers and the Button",
 "summary": "Use a textarea for answers with many lines, set starting text with value, and send the form with a button.",
 "steps": [
  {"type": "learn", "title": "A big box",
   "html": "<p>A text box holds one line. For a longer answer, such as a message or a comment, use a <strong>textarea</strong>. It is a big box, and the visitor can type many lines.</p><!--term-->"
           "<p>A textarea has a start tag and an end tag. Any words between the tags are the text the box starts with. Use <code>rows</code> to set how tall it is.</p>"
           "<p>For an input, the starting text goes in the <strong>value attribute</strong>. The value is also the answer that a radio button or checkbox sends.</p><!--term-->"
           "<p>Last, the <strong>button</strong> tag. Inside a form, <code>type=\"submit\"</code> makes it send the form. This is the default, but writing it makes your code clearer.</p><!--term-->",
   "terms": [T["textarea"], T["value attribute"], T["button"]],
   "image": img("html2-form-textarea", ALT["textarea"]),
   "code": F5,
   "after": "<ul><li>Try it. Change the text in the big box and press <strong>Send</strong>.</li><li>The name box starts with <code>Sam</code>, from its <code>value</code>.</li><li>The textarea starts with <code>I like chess.</code>, from the words between its tags.</li></ul>",
   "cheat": [{"code": "<textarea name=\"about\" rows=\"4\"></textarea>", "say": "A big box for many lines."}, {"code": "<input name=\"city\" value=\"Paris\">", "say": "A box that starts with the word Paris."}, {"code": "<button type=\"submit\">Send</button>", "say": "Sends the form."}]},
  {"type": "quiz", "ask": "Which tag is best for a long message with many lines?",
   "options": ["textarea", "input", "select", "label"], "answer": 0,
   "explain": "A textarea is a big box for many lines. An input is one line."},
  {"type": "quiz", "ask": "True or false? The starting text of a textarea goes in its <code>value</code> attribute.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A textarea is different from an input. Its starting text goes between the start tag and the end tag."},
  {"type": "quiz", "predict": True, "ask": "Predict what the form sends when you press Send straight away. Choose your answer, then run it to check.",
   "code": ["<form>", "  <textarea name=\"note\">Hello</textarea>", "  <button>Send</button>", "</form>"],
   "options": ["note=", "Nothing", "note=Hello", "Hello=note"], "answer": 2,
   "explain": "The words between the tags are the starting text. The name is note, so the form sends note=Hello.",
   "remember": REM[5]},
  {"type": "fill", "ask": "Complete the form so the visitor can write a message.",
   "code": L("<form>", "  <[[textarea]] name=\"message\" rows=\"5\"></[[textarea]]>", "  <[[button]] type=\"submit\">Send</button>", "  <input name=\"city\" [[value]]=\"Paris\">", "</form>"),
   "extra": ["input", "text"],
   "explain": "A textarea has a start tag and an end tag. The button sends the form, and value gives a box its starting text."},
  {"type": "code", "title": "Spot the bug: the text does not show",
   "html": "<p>The box should start with the words <code>Hello</code>. But it starts empty, because a textarea does not use value. Move the words between the tags.</p>",
   "starter": ["<form>", "  <textarea name=\"about\" value=\"Hello\"></textarea>", "  <button>Send</button>", "</form>"],
   "hint": "Delete value=\"Hello\" and write Hello between <textarea ...> and </textarea>.",
   "checks": [has("<textarea[^>]*>\\s*Hello\\s*</textarea>", "The words Hello are between the textarea tags", "Write <code>Hello</code> between <code>&lt;textarea ...&gt;</code> and <code>&lt;/textarea&gt;</code>."),
              lacks("<textarea[^>]*\\svalue\\s*=", "The textarea has no value attribute", "Delete <code>value=\"Hello\"</code>. A textarea does not use it."), VALID],
   "solution": ["<form>", "  <textarea name=\"about\">Hello</textarea>", "  <button>Send</button>", "</form>"]},
  {"type": "code", "title": "Your turn: a feedback form",
   "html": "<p>Build a feedback form with:</p><ul><li>A text box for the visitor's <strong>name</strong>.</li><li>A <strong>textarea</strong> for the message, with <code>rows=\"5\"</code>.</li><li>A <strong>button</strong> with <code>type=\"submit\"</code>.</li></ul><p>Give each box a <strong>name</strong>.</p>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "<form>, <input name=\"name\">, <textarea name=\"message\" rows=\"5\"></textarea>, <button type=\"submit\">Send</button>, </form>.",
   "checks": [cnt("form input[name]", "The form has a text box with a name", "Add an <code>&lt;input name=\"name\"&gt;</code> for the visitor's name."),
              cnt("form textarea[name]", "The form has a textarea with a name", "Add a <code>&lt;textarea name=\"message\"&gt;&lt;/textarea&gt;</code>."),
              hasattr_("textarea", "rows", "The textarea has rows", "Add <code>rows=\"5\"</code> to the textarea.", "5"),
              hasattr_("button", "type", "The button has type submit", "Add <code>type=\"submit\"</code> to the button.", "submit"), VALID],
   "solution": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Message:</p>", "  <textarea name=\"message\" rows=\"5\"></textarea>", "  <p><button type=\"submit\">Send</button></p>", "</form>"]},
 ]})

# ---------- Lesson 6: checking answers ----------
F6 = ["<form>", "  <p>Email: <input type=\"email\" name=\"mail\" required placeholder=\"you@school.com\"></p>", "  <p>Age (10 to 18): <input type=\"number\" name=\"age\" min=\"10\" max=\"18\"></p>", "  <button>Send</button>", "</form>"]
lessons.append({"id": "checking-answers", "title": "Checking Answers Before Sending",
 "summary": "Make the browser check answers before the form is sent, with required, placeholder, min and max.",
 "steps": [
  {"type": "learn", "title": "Stop mistakes early",
   "html": "<p>Visitors forget boxes and type the wrong things. HTML can help. <strong>Validation</strong> means checking answers before they are sent. The browser does it for you, and shows a message when something is wrong.</p><!--term-->"
           "<p>Add <strong>required</strong> to a box. The form will not send while the box is empty.</p><!--term-->"
           "<p>Add a <strong>placeholder</strong> to show a hint in grey inside an empty box. It disappears when the visitor starts to type.</p><!--term-->"
           "<p>For numbers and dates, add <strong>min and max</strong>. They set the smallest and the largest answer allowed. Look at the picture.</p><!--term-->",
   "terms": [T["validation"], T["required"], T["placeholder"], T["min and max"]],
   "image": img("html2-form-validation", ALT["validation"]),
   "code": F6,
   "after": "<ul><li>Try it. Press <strong>Send</strong> with the boxes empty. The browser stops you.</li><li>Type <code>25</code> as the age and press <strong>Send</strong>. The browser says the age must be 18 or less.</li><li>A placeholder is only a hint. It is not an answer, so it is never sent.</li><li>A real website must also check the answers on its server, because a clever visitor can switch these checks off.</li></ul>",
   "cheat": [{"code": "required", "say": "The box must be filled in before the form is sent."}, {"code": "placeholder=\"you@school.com\"", "say": "A grey hint inside an empty box."}, {"code": "min=\"10\" max=\"18\"", "say": "The smallest and largest number allowed."}]},
  {"type": "quiz", "ask": "Which attribute stops a form from being sent while a box is empty?",
   "options": ["required", "placeholder", "value", "name"], "answer": 0,
   "explain": "required makes the box compulsory. A placeholder is only a grey hint."},
  {"type": "quiz", "ask": "True or false? The words in a <code>placeholder</code> are sent with the form.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A placeholder is only a hint. It is not an answer, so it is never sent."},
  {"type": "quiz", "predict": True, "ask": "Predict what happens when you press Send with the box empty. Choose your answer, then run it to check.",
   "code": ["<form>", "  <input name=\"town\" required>", "  <button>Send</button>", "</form>"],
   "options": ["The form is sent with town=", "The browser shows a message and does not send the form", "The page goes blank", "The box fills itself in"], "answer": 1,
   "explain": "required stops the form. The browser points at the empty box and says it must be filled in.",
   "remember": REM[6]},
  {"type": "fill", "ask": "Complete the boxes so the email is compulsory and the age is from 10 to 18.",
   "code": L("<input type=\"email\" name=\"mail\" [[required]]>", "<input type=\"number\" name=\"age\" [[min]]=\"10\" [[max]]=\"18\">", "<input name=\"town\" [[placeholder]]=\"Your town\">"),
   "extra": ["value", "maxlength"],
   "explain": "required makes a box compulsory, min and max set the range, and placeholder shows a hint."},
  {"type": "code", "title": "Spot the bug: any age is allowed",
   "html": "<p>Type <code>5</code> and press <strong>Send</strong>. It is sent. Only ages from 10 to 18 should be allowed. Add the two attributes that stop other ages.</p>",
   "starter": ["<form>", "  <p>Age: <input type=\"number\" name=\"age\"></p>", "  <button>Send</button>", "</form>"],
   "hint": "Add min=\"10\" and max=\"18\" to the input.",
   "checks": [hasattr_("input", "min", "The smallest age is 10", "Add <code>min=\"10\"</code> to the box.", "10"),
              hasattr_("input", "max", "The largest age is 18", "Add <code>max=\"18\"</code> to the box.", "18"), VALID],
   "solution": ["<form>", "  <p>Age: <input type=\"number\" name=\"age\" min=\"10\" max=\"18\"></p>", "  <button>Send</button>", "</form>"]},
  {"type": "code", "title": "Your turn: a careful sign-up form",
   "html": "<p>Build a sign-up form with:</p><ul><li>A <strong>name</strong> box that is <strong>required</strong>.</li><li>An <strong>email</strong> box with a <strong>placeholder</strong>.</li><li>A <strong>number</strong> box for the age, with <strong>min</strong> and <strong>max</strong>.</li><li>A button.</li></ul><p>Give each box a <strong>name</strong>. Press <strong>Send</strong> with a box empty to test it.</p>",
   "starter": ["<!-- Write your form here -->"],
   "hint": "<input name=\"name\" required>, <input type=\"email\" name=\"mail\" placeholder=\"you@school.com\">, <input type=\"number\" name=\"age\" min=\"10\" max=\"18\">, then a <button>.",
   "checks": [cnt("form input[name][required]", "The name box is required", "Add <code>required</code> to the name box."),
              cnt("input[type=\"email\"][placeholder]", "The email box has a placeholder", "Add a <code>placeholder</code> to the email box, such as <code>placeholder=\"you@school.com\"</code>."),
              cnt("input[type=\"number\"][min][max]", "The number box has a min and a max", "Add <code>min</code> and <code>max</code> to the number box."),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> to send the form."), VALID],
   "solution": ["<form>", "  <p>Name: <input name=\"name\" required></p>", "  <p>Email: <input type=\"email\" name=\"mail\" placeholder=\"you@school.com\"></p>", "  <p>Age: <input type=\"number\" name=\"age\" min=\"10\" max=\"18\"></p>", "  <button>Send</button>", "</form>"]},
 ]})

# ---------- Lesson 7: styling a form ----------
F_FORM = ["<form>", "  <p><label for=\"nm\">Name</label></p>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <p><label for=\"em\">Email</label></p>", "  <input type=\"email\" id=\"em\" name=\"mail\">", "  <p><button>Send</button></p>", "</form>"]
S_CSS = ["input[type=\"text\"],", "input[type=\"email\"] {", "  padding: 10px;", "  border: 2px solid gray;", "  border-radius: 6px;", "}", "input:focus {", "  border-color: blue;", "  background: #eff6ff;", "}"]
lessons.append({"id": "styling-forms", "title": "Styling a Form",
 "summary": "Make form boxes look good with attribute selectors, and show which box is in use with :focus.",
 "steps": [
  {"type": "learn", "title": "Pick boxes by their type",
   "html": "<p>A form is a page like any other, so you style it with CSS. But every box is an <code>input</code> tag, and you do not want the same style for a text box, a checkbox and a button.</p>"
           "<p>An <strong>attribute selector</strong> picks tags by one of their attributes. Put the attribute in square brackets after the tag. <code>input[type=\"text\"]</code> picks only the text boxes.</p><!--term-->"
           "<p>The <strong>:focus</strong> selector picks the box the visitor is typing in. Use it to show where they are, for example with a blue border. Look at the picture.</p><!--term-->",
   "terms": [T["attribute selector"], T[":focus"]],
   "image": img("html2-form-style", ALT["style"]),
   "code": page(S_CSS, F_FORM, "Style a form"),
   "after": "<ul><li>Try it. Click in a box. Its border turns blue and its background turns pale blue.</li><li>The rule with <code>[type=\"text\"]</code> styles both boxes. A comma between two selectors means \"and\".</li><li>Do not remove the focus style without putting another one in its place. People who use the keyboard need it to see where they are.</li></ul>",
   "cheat": [{"code": "input[type=\"text\"] { padding: 10px; }", "say": "Styles only the text boxes."}, {"code": "input:focus { border-color: blue; }", "say": "Styles the box that is being used."}]},
  {"type": "quiz", "ask": "Which selector picks only the text boxes?",
   "options": ["input[type=\"text\"]", "input.text", "#text", "text"], "answer": 0,
   "explain": "Square brackets pick a tag by one of its attributes. input.text would pick inputs with the class text."},
  {"type": "quiz", "ask": "True or false? <code>input:focus</code> styles the box the visitor is typing in.",
   "options": ["True", "False"], "answer": 0,
   "explain": "A box has focus when it is ready for typing, after a click or after pressing Tab."},
  {"type": "quiz", "predict": True, "ask": "Predict when the box turns yellow. Choose your answer, then run it to check.",
   "code": page(["input:focus {", "  background: yellow;", "}"], ["<form>", "  <input name=\"a\">", "  <input name=\"b\">", "</form>"], "Predict"),
   "options": ["Always", "Never", "Only the box you click in, while you use it", "Both boxes when you click one"], "answer": 2,
   "explain": "input:focus picks only the box that has focus. When you click away, it goes back to normal.",
   "remember": REM[7]},
  {"type": "fill", "ask": "Complete the rules so the text boxes have space inside, and the box in use gets a blue border.",
   "code": L("input[type=\"[[text]]\"] {", "  [[padding]]: 10px;", "}", "input:[[focus]] {", "  border-color: blue;", "}"),
   "extra": ["hover", "margin"],
   "explain": "The attribute selector picks the text boxes, padding adds space inside them, and :focus picks the box in use."},
  {"type": "code", "title": "Spot the bug: no change when typing",
   "html": "<p>The box should get a blue border while you type in it. It does not. The selector is wrong: a dot picks a class. Fix the selector.</p>",
   "starter": page(["input.focus {", "  border-color: blue;", "  border-width: 3px;", "}"], ["<form>", "  <input name=\"a\">", "</form>"], "Bug"),
   "hint": "A colon picks a state. Change input.focus to input:focus.",
   "checks": [rule("input:focus", "border-color", "blue"), lacks("input\\.focus", "The selector does not use a dot", "Change <code>input.focus</code> to <code>input:focus</code>."), VALID],
   "solution": page(["input:focus {", "  border-color: blue;", "  border-width: 3px;", "}"], ["<form>", "  <input name=\"a\">", "</form>"], "Bug")},
  {"type": "code", "title": "Your turn: a neat form",
   "html": "<p>Style the form. Write these rules in the style block:</p><ul><li>Text boxes (<code>input[type=\"text\"]</code>) with <strong>10 pixels of padding</strong> and a <strong>border</strong>.</li><li>Every <code>label</code> on its own line (<code>display: block</code>).</li><li>The box in use (<code>input:focus</code>) with a <strong>background colour</strong>.</li></ul>",
   "starter": page(["/* Write your rules here */"], ["<form>", "  <label for=\"nm\">Name</label>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <label for=\"cty\">City</label>", "  <input type=\"text\" id=\"cty\" name=\"city\">", "  <button>Send</button>", "</form>"], "Neat form"),
   "hint": "input[type=\"text\"] { padding: 10px; border: 2px solid gray; }  label { display: block; }  input:focus { background: lightyellow; }",
   "checks": [rule("input[type=\"text\"]", "padding"), rule("input[type=\"text\"]", "border"),
              shows("label", "display", "block", "Each label is on its own line", "Add <code>display: block;</code> to a <code>label</code> rule.") | {"count": 2},
              rule("input:focus", "background"), VALID],
   "solution": page(["input[type=\"text\"] {", "  padding: 10px;", "  border: 2px solid gray;", "}", "label {", "  display: block;", "  margin-top: 10px;", "}", "input:focus {", "  background: lightyellow;", "}"],
                    ["<form>", "  <label for=\"nm\">Name</label>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <label for=\"cty\">City</label>", "  <input type=\"text\" id=\"cty\" name=\"city\">", "  <button>Send</button>", "</form>"], "Neat form")},
 ]})

# ---------- Lesson 8: quiz and project ----------
STARTER8 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Club sign-up</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
            "    <!-- Build your form here -->", "  </body>", "</html>"]
lessons.append({"id": "section-8-quiz-and-project", "title": "Section 8 Quiz and Project",
 "summary": "Check what you know about forms, then build a club sign-up form.",
 "steps": [
  {"type": "learn", "title": "Section 8 review",
   "html": "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a club sign-up form.</li></ol><p>Look at the picture to remember what a form sends.</p>",
   "image": img("html2-form-parts", ALT["parts"]),
   "remember": REM[8]},
  {"type": "quiz", "ask": "Which attribute gives an answer its label when the form is sent?",
   "options": ["name", "id", "for", "placeholder"], "answer": 0,
   "explain": "The name is the label the answer is sent under. The id and for join a label to its box."},
  {"type": "quiz", "ask": "True or false? Checkboxes let the visitor tick as many choices as they like.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Each ticked checkbox is sent. Radio buttons are the ones that allow only one choice."},
  {"type": "quiz", "ask": "Which tag makes a drop-down list?",
   "options": ["select", "option", "list", "dropdown"], "answer": 0,
   "explain": "select is the list, and each option inside it is one choice."},
  {"type": "quiz", "predict": True, "ask": "Predict what the form sends when you press Send. Choose your answer, then run it to check.",
   "code": ["<form>", "  <input name=\"pet\" value=\"cat\">", "  <input type=\"checkbox\" name=\"club\" value=\"chess\">", "  <button>Send</button>", "</form>"],
   "options": ["pet=cat and club=chess", "pet=cat and club=", "Only pet=cat, because the checkbox is not ticked", "Nothing"], "answer": 2,
   "explain": "A checkbox that is not ticked is not sent. Only pet=cat goes."},
  {"type": "quiz", "ask": "Which attribute stops a form from being sent while a box is empty?",
   "options": ["required", "min", "placeholder", "value"], "answer": 0,
   "explain": "required makes a box compulsory. min and max only set a range, and placeholder is a hint."},
  {"type": "quiz", "ask": "Why must a real website check answers on its server too?",
   "options": ["Because a visitor can switch the browser checks off", "Because the browser never checks anything", "Because required does not work on phones", "Because servers are faster"], "answer": 0,
   "explain": "Browser checks help honest visitors. They can be switched off, so the server must check again."},
  {"type": "fill", "ask": "Complete the form so every box is labelled and has a name.",
   "code": L("<[[form]]>", "  <label [[for]]=\"mail\">Email</label>", "  <input type=\"email\" [[id]]=\"mail\" [[name]]=\"mail\">", "  <button>Send</button>", "</form>"),
   "extra": ["div", "class", "href"],
   "explain": "form holds the boxes. The label's for matches the box's id, and name labels the answer."},
  {"type": "fill", "ask": "Complete the rules so the text boxes have space inside, and the box in use stands out.",
   "code": L("input[type=\"text\"] {", "  [[padding]]: 10px;", "}", "input:[[focus]] {", "  [[border-color]]: blue;", "}"),
   "extra": ["margin", "hover", "color"],
   "explain": "padding adds space inside the box. :focus picks the box in use, and border-color changes its border."},
  {"type": "code", "title": "Project: club sign-up form", "project": True,
   "html": "<p>Build a <strong>sign-up form</strong> for a school club. Write the form in the body and the CSS in the style block. Your form needs:</p>"
           "<ul><li>A <strong>name</strong> box that is <strong>required</strong>, and an <strong>email</strong> box. Give each a <strong>label</strong> joined with <strong>for</strong> and <strong>id</strong>.</li><li>A <strong>number</strong> box for the age, with <strong>min</strong> and <strong>max</strong>.</li><li>Three <strong>radio buttons</strong> with the name <code>level</code>, for beginner, medium or expert.</li><li>Two or more <strong>checkboxes</strong> for the days the visitor can come.</li><li>A <strong>select</strong> with three options.</li><li>A <strong>textarea</strong> for a message, and a <strong>button</strong>.</li></ul>"
           "<p>Then style it: space and a border inside the text boxes, each label on its own line, and a background colour on the box in use.</p>",
   "starter": STARTER8,
   "hint": "Body: <form>, then label and input pairs, three radio buttons with name=\"level\", checkboxes, <select> with three <option> tags, <textarea>, <button>. Style: input[type=\"text\"] { padding: 10px; } label { display: block; } input:focus { background: lightyellow; }",
   "checks": [NO_STYLE_ATTR,
              cnt("form", "The page has a form", "Wrap your boxes in a <code>&lt;form&gt;</code> tag."),
              cnt("form label[for]", "There are at least three labels with a for", "Give your boxes labels, each with a <code>for</code>.", min=3),
              cnt("form input[id][name]", "There are at least three boxes with an id and a name", "Give the name, email and age boxes an <code>id</code> and a <code>name</code>.", min=3),
              has(LABEL_PAIR, "The labels match their boxes", "Make each label's <code>for</code> the same word as its box's <code>id</code>.", min=3),
              cnt("input[name][required]", "The name box is required", "Add <code>required</code> to the name box."),
              cnt("input[type=\"email\"]", "There is an email box", "Add an <code>&lt;input type=\"email\"&gt;</code>."),
              cnt("input[type=\"number\"][min][max]", "The number box has a min and a max", "Add <code>min</code> and <code>max</code> to the age box."),
              cnt("input[type=\"radio\"][name=\"level\"]", "There are three radio buttons with the name level", "Add three radio buttons that all use <code>name=\"level\"</code>.", min=3),
              cnt("input[type=\"checkbox\"][name]", "There are two checkboxes", "Add two or more checkboxes, each with a <code>name</code>.", min=2),
              cnt("select option", "The select has three options", "Add a <code>select</code> with three <code>option</code> tags.", min=3),
              cnt("form textarea[name]", "The form has a textarea", "Add a <code>&lt;textarea name=\"message\"&gt;&lt;/textarea&gt;</code>."),
              cnt("form button", "The form has a button", "Add a <code>&lt;button&gt;</code> to send the form."),
              rule("input[type=\"text\"]", "padding"),
              shows("label", "display", "block", "Each label is on its own line", "Add <code>display: block;</code> to a <code>label</code> rule.") | {"count": 3},
              rule("input:focus", "background"), VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Club sign-up</title>", "    <style>",
                "      input[type=\"text\"],", "      input[type=\"email\"],", "      input[type=\"number\"],", "      textarea {", "        padding: 10px;", "        border: 2px solid gray;", "        border-radius: 6px;", "      }",
                "      label {", "        display: block;", "        margin-top: 12px;", "      }", "      .inline {", "        display: inline;", "      }",
                "      input:focus,", "      textarea:focus {", "        background: lightyellow;", "      }", "    </style>", "  </head>", "  <body>", "    <h1>Join the chess club</h1>",
                "    <form>", "      <label for=\"nm\">Name</label>", "      <input type=\"text\" id=\"nm\" name=\"name\" required>",
                "      <label for=\"em\">Email</label>", "      <input type=\"email\" id=\"em\" name=\"mail\" placeholder=\"you@school.com\">",
                "      <label for=\"ag\">Age</label>", "      <input type=\"number\" id=\"ag\" name=\"age\" min=\"10\" max=\"18\">",
                "      <p>Level:", "        <label class=\"inline\"><input type=\"radio\" name=\"level\" value=\"beginner\"> Beginner</label>", "        <label class=\"inline\"><input type=\"radio\" name=\"level\" value=\"medium\"> Medium</label>", "        <label class=\"inline\"><input type=\"radio\" name=\"level\" value=\"expert\"> Expert</label>", "      </p>",
                "      <p>Days I can come:", "        <label class=\"inline\"><input type=\"checkbox\" name=\"day\" value=\"mon\"> Monday</label>", "        <label class=\"inline\"><input type=\"checkbox\" name=\"day\" value=\"thu\"> Thursday</label>", "      </p>",
                "      <label for=\"gr\">My class</label>", "      <select id=\"gr\" name=\"class\">", "        <option>Class 9A</option>", "        <option>Class 9B</option>", "        <option>Class 9C</option>", "      </select>",
                "      <label for=\"ms\">Message</label>", "      <textarea id=\"ms\" name=\"message\" rows=\"4\"></textarea>", "      <p><button type=\"submit\">Join</button></p>", "    </form>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-8.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-8.json", "a").write("\n")
    print("lessons", len(lessons))
