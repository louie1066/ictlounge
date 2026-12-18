"""Builds content/html-course-2/notes-8.json (Section 8 notes; key word cards and alt text come from make_html2_section8.py).
Run: python3 scripts/make_html2_notes8.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section8 import T, ALT, C2, page   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(key):
    return {"src": f"html-course-2/html2-form-{key}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


concepts = [
 {"id": "form-and-names", "lesson": "what-forms-are-for", "title": "Forms and names",
  "intro": "<p>A <strong>form</strong> asks the visitor questions and sends the answers. The <code>form</code> tag holds every box and the button. Each box needs a <strong>name attribute</strong>, because the name is the label its answer is sent under. A box with no name is not sent. A <strong>submit button</strong> sends the form.</p>",
  "terms": terms("form", "name attribute", "submit button"),
  "steps": ["Write <code>&lt;form&gt;</code> and, at the end, <code>&lt;/form&gt;</code>.",
            "Inside, add a box for each answer with <code>&lt;input name=\"...\"&gt;</code>.",
            "Give every box a short name with no spaces, such as <code>age</code>.",
            "Add <code>&lt;button&gt;Send&lt;/button&gt;</code> before the closing form tag.",
            "Press Run, fill the boxes in and press Send to see what the form would send."],
  "images": [im("parts")],
  "example": {"title": "a two-box form", "intro": "<p>Click <strong>Try it</strong>, fill in the boxes and press <strong>Send</strong>. Then delete <code>name=\"age\"</code> and send again.</p>",
              "code": ["<form>", "  <p>Your name: <input name=\"name\"></p>", "  <p>Your age: <input name=\"age\"></p>", "  <button>Send</button>", "</form>"],
              "explain": ["The form sends name=... and age=....", "The word before the equals sign is the name attribute.", "Without a name, the age is not sent."]},
  "mistakes": [
    {"wrong": "<p>Age: <input></p>", "why": "A box with no name is not sent, so the answer is lost.", "right": "<p>Age: <input name=\"age\"></p>"},
    {"wrong": "<input name=\"first name\">", "why": "Names should be one word with no spaces. Use first or first_name.", "right": "<input name=\"first_name\">"},
    {"wrong": "<input name=\"age\">\n<button>Send</button>", "why": "The boxes and the button are not inside a form tag, so nothing can be sent.", "right": "<form>\n  <input name=\"age\">\n  <button>Send</button>\n</form>"}],
  "practice": [
    {"level": "Easy", "title": "Add the button", "task": "<p>Add a button that says <code>Send</code> so the form can be sent.</p>",
     "starter": ["<form>", "  <p>City: <input name=\"city\"></p>", "</form>"],
     "solution": ["<form>", "  <p>City: <input name=\"city\"></p>", "  <button>Send</button>", "</form>"],
     "explain": pts("The button goes inside the form.")},
    {"level": "Medium", "title": "Find the missing name", "task": "<p>Only two of the three answers are sent. Fix the form so all three are sent.</p>",
     "starter": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Pet: <input></p>", "  <p>Town: <input name=\"town\"></p>", "  <button>Send</button>", "</form>"],
     "solution": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Pet: <input name=\"pet\"></p>", "  <p>Town: <input name=\"town\"></p>", "  <button>Send</button>", "</form>"],
     "explain": pts("The pet box had no name, so it was not sent.")},
    {"level": "Challenge", "title": "A search form", "task": "<p>Build a form with one box named <code>q</code> and a button that says <code>Search</code>.</p>",
     "starter": ["<!-- Write your form here -->"],
     "solution": ["<form>", "  <input name=\"q\">", "  <button>Search</button>", "</form>"],
     "explain": pts("Search boxes are small forms with one box and one button.")}]},
 {"id": "labels-and-types", "lesson": "text-boxes-and-labels", "title": "Labels and input types",
  "intro": "<p>The <strong>input</strong> tag makes a box. Every box needs a <strong>label</strong> that says what to type. Join them with <strong>for and id</strong>: the label's <code>for</code> and the box's <code>id</code> hold the same word, so clicking the label selects the box. The <strong>type attribute</strong> changes the kind of box. <strong>email and number</strong> check the answer, and <strong>password</strong> shows dots.</p>",
  "terms": terms("input", "label", "for and id", "type attribute", "email and number", "password"),
  "steps": ["Write the label: <code>&lt;label for=\"mail\"&gt;Email&lt;/label&gt;</code>.",
            "Write the box with the same word as its id: <code>&lt;input id=\"mail\" name=\"mail\"&gt;</code>.",
            "Add a type, such as <code>type=\"email\"</code>.",
            "Check that the for and the id match exactly, including capital letters.",
            "Click the label in the preview to test the join."],
  "images": [im("label"), im("types")],
  "example": {"title": "a labelled email box", "intro": "<p>Click <strong>Try it</strong>. Click the word <strong>Email</strong>. Then type <code>hello</code> and press Send.</p>",
              "code": ["<form>", "  <label for=\"mail\">Email</label>", "  <input type=\"email\" id=\"mail\" name=\"mail\">", "  <button>Send</button>", "</form>"],
              "explain": ["The for and the id both say mail.", "type=\"email\" makes the browser check for an address.", "The name is what the answer is sent under."]},
  "mistakes": [
    {"wrong": "<label for=\"mail\">Email</label>\n<input id=\"email\" name=\"mail\">", "why": "The for says mail but the id says email, so the label is not joined to the box.", "right": "<label for=\"mail\">Email</label>\n<input id=\"mail\" name=\"mail\">"},
    {"wrong": "<input type=\"mail\" name=\"mail\">", "why": "There is no type called mail. The type is email.", "right": "<input type=\"email\" name=\"mail\">"},
    {"wrong": "<input type=\"password\" name=\"pass\">  <!-- keeps it secret -->", "why": "The dots only hide the letters on the screen. A form on an ordinary page is not secure. Real websites use https and careful servers.", "right": "<input type=\"password\" name=\"pass\">"}],
  "practice": [
    {"level": "Easy", "title": "Join the label", "task": "<p>Add the missing <code>id</code> so clicking <strong>City</strong> selects the box.</p>",
     "starter": ["<form>", "  <label for=\"city\">City</label>", "  <input name=\"city\">", "</form>"],
     "solution": ["<form>", "  <label for=\"city\">City</label>", "  <input id=\"city\" name=\"city\">", "</form>"],
     "explain": pts("The id must match the label's for.")},
    {"level": "Medium", "title": "Choose the types", "task": "<p>Make the second box accept only numbers, and the third box show dots.</p>",
     "starter": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Age: <input name=\"age\"></p>", "  <p>Secret: <input name=\"secret\"></p>", "</form>"],
     "solution": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <p>Age: <input type=\"number\" name=\"age\"></p>", "  <p>Secret: <input type=\"password\" name=\"secret\"></p>", "</form>"],
     "explain": pts("number only allows numbers.", "password shows dots.")},
    {"level": "Challenge", "title": "A booking form", "task": "<p>Build a form with a labelled email box and a labelled date box. Join each label with for and id.</p>",
     "starter": ["<!-- Write your form here -->"],
     "solution": ["<form>", "  <p><label for=\"mail\">Email</label> <input type=\"email\" id=\"mail\" name=\"mail\"></p>", "  <p><label for=\"day\">Date</label> <input type=\"date\" id=\"day\" name=\"day\"></p>", "  <button>Book</button>", "</form>"],
     "explain": pts("Each box has a label, an id and a name.", "The date type opens a calendar.")}]},
 {"id": "choices", "lesson": "choices", "title": "Radio buttons, checkboxes and select",
  "intro": "<p>When you want the visitor to choose, not type, use a <strong>radio button</strong> to pick one choice, a <strong>checkbox</strong> to tick as many as they like, or a <strong>select</strong> with an <strong>option</strong> for each choice in a drop-down list. All the radio buttons of one group share the same name.</p>",
  "terms": terms("radio button", "checkbox", "select", "option"),
  "steps": ["Decide: one choice from a few (radio), many choices (checkbox), or one from a long list (select).",
            "For radio buttons, use <code>type=\"radio\"</code> and give every button of the group the same <code>name</code>.",
            "Give each choice its own <code>value</code>, the answer that is sent.",
            "For a drop-down list, write <code>&lt;select name=\"...\"&gt;</code> and one <code>&lt;option&gt;</code> per choice.",
            "Wrap each radio button or checkbox in a label so the words are clickable."],
  "images": [im("choices")],
  "example": {"title": "one radio group and a drop-down list", "intro": "<p>Click <strong>Try it</strong>. Pick a size, then a class, then press Send.</p>",
              "code": ["<form>", "  <p>Size:", "    <label><input type=\"radio\" name=\"size\" value=\"small\"> Small</label>", "    <label><input type=\"radio\" name=\"size\" value=\"large\"> Large</label>", "  </p>", "  <p>Class:", "    <select name=\"class\">", "      <option>Class 9A</option>", "      <option>Class 9B</option>", "    </select>", "  </p>", "  <button>Send</button>", "</form>"],
              "explain": ["Both radio buttons share the name size, so only one can be picked.", "The name goes on the select, not on each option.", "A radio button that is not picked sends nothing."]},
  "mistakes": [
    {"wrong": "<input type=\"radio\" name=\"a\">\n<input type=\"radio\" name=\"b\">", "why": "Different names mean different groups, so both can be picked.", "right": "<input type=\"radio\" name=\"size\">\n<input type=\"radio\" name=\"size\">"},
    {"wrong": "<select>\n  <option name=\"class\">9A</option>\n</select>", "why": "The name belongs on the select. Without it, nothing is sent.", "right": "<select name=\"class\">\n  <option>9A</option>\n</select>"},
    {"wrong": "<input type=\"checkbox\" name=\"club\"> Chess", "why": "A box with no value sends the word on, which is not a useful answer. Give the choice a value.", "right": "<input type=\"checkbox\" name=\"club\" value=\"chess\"> Chess"}],
  "practice": [
    {"level": "Easy", "title": "Group the buttons", "task": "<p>The two buttons are not in one group. Fix it.</p>",
     "starter": ["<form>", "  <label><input type=\"radio\" name=\"x\" value=\"yes\"> Yes</label>", "  <label><input type=\"radio\" name=\"y\" value=\"no\"> No</label>", "</form>"],
     "solution": ["<form>", "  <label><input type=\"radio\" name=\"answer\" value=\"yes\"> Yes</label>", "  <label><input type=\"radio\" name=\"answer\" value=\"no\"> No</label>", "</form>"],
     "explain": pts("Radio buttons of one group share one name.")},
    {"level": "Medium", "title": "Turn buttons into a list", "task": "<p>Change the three radio buttons into a drop-down list named <code>colour</code> with three options.</p>",
     "starter": ["<form>", "  <label><input type=\"radio\" name=\"colour\" value=\"red\"> Red</label>", "  <label><input type=\"radio\" name=\"colour\" value=\"green\"> Green</label>", "  <label><input type=\"radio\" name=\"colour\" value=\"blue\"> Blue</label>", "</form>"],
     "solution": ["<form>", "  <select name=\"colour\">", "    <option>Red</option>", "    <option>Green</option>", "    <option>Blue</option>", "  </select>", "</form>"],
     "explain": pts("A select saves space when there are many choices.")},
    {"level": "Challenge", "title": "A lunch order", "task": "<p>Build a form with radio buttons for a main (two choices), checkboxes for sides (three choices) and a button.</p>",
     "starter": ["<!-- Write your form here -->"],
     "solution": ["<form>", "  <p>Main:", "    <label><input type=\"radio\" name=\"main\" value=\"pasta\"> Pasta</label>", "    <label><input type=\"radio\" name=\"main\" value=\"rice\"> Rice</label>", "  </p>", "  <p>Sides:", "    <label><input type=\"checkbox\" name=\"side\" value=\"salad\"> Salad</label>", "    <label><input type=\"checkbox\" name=\"side\" value=\"fruit\"> Fruit</label>", "    <label><input type=\"checkbox\" name=\"side\" value=\"bread\"> Bread</label>", "  </p>", "  <button>Order</button>", "</form>"],
     "explain": pts("One name for the radio group.", "Checkboxes can each have their own name or share one.")}]},
 {"id": "long-answers-and-checks", "lesson": "checking-answers", "title": "Long answers and checking answers",
  "intro": "<p>Use a <strong>textarea</strong> for answers with many lines. It has a start tag and an end tag, and its starting text goes between them. The <strong>value attribute</strong> gives an input its starting text. A <strong>button</strong> sends the form. <strong>Validation</strong> checks answers before they are sent: <strong>required</strong> stops an empty box, a <strong>placeholder</strong> shows a hint, and <strong>min and max</strong> set a range.</p>",
  "terms": terms("textarea", "value attribute", "button", "validation", "required", "placeholder", "min and max"),
  "steps": ["Use <code>textarea</code> for messages, with <code>rows</code> to set the height.",
            "Add <code>required</code> to every box the visitor must fill in.",
            "Add a <code>placeholder</code> to show an example of a good answer.",
            "Add <code>min</code> and <code>max</code> to number and date boxes.",
            "Test by pressing Send with a box empty, and with an answer that is too big.",
            "Remember that a real website must check the answers again on its server."],
  "images": [im("textarea"), im("validation")],
  "example": {"title": "a form that checks itself", "intro": "<p>Click <strong>Try it</strong>. Press Send with the boxes empty, then with an age of 25.</p>",
              "code": ["<form>", "  <p>Email: <input type=\"email\" name=\"mail\" required placeholder=\"you@school.com\"></p>", "  <p>Age (10 to 18): <input type=\"number\" name=\"age\" min=\"10\" max=\"18\"></p>", "  <p><textarea name=\"note\" rows=\"3\"></textarea></p>", "  <button>Send</button>", "</form>"],
              "explain": ["required stops the empty email.", "type=\"email\" checks that it looks like an address.", "min and max stop an age of 25."]},
  "mistakes": [
    {"wrong": "<textarea name=\"note\" value=\"Hello\"></textarea>", "why": "A textarea does not use value. The starting text goes between the tags.", "right": "<textarea name=\"note\">Hello</textarea>"},
    {"wrong": "<input type=\"number\" name=\"age\" placeholder=\"10 to 18\">", "why": "A placeholder is only a hint. It does not stop a wrong answer. Use min and max.", "right": "<input type=\"number\" name=\"age\" min=\"10\" max=\"18\">"},
    {"wrong": "<input name=\"town\" required=\"no\">", "why": "required has no yes or no. If the word is there, the box is compulsory. Delete it to make the box optional.", "right": "<input name=\"town\">"}],
  "practice": [
    {"level": "Easy", "title": "Make it compulsory", "task": "<p>Make the name box compulsory.</p>",
     "starter": ["<form>", "  <p>Name: <input name=\"name\"></p>", "  <button>Send</button>", "</form>"],
     "solution": ["<form>", "  <p>Name: <input name=\"name\" required></p>", "  <button>Send</button>", "</form>"],
     "explain": pts("required goes inside the start tag.")},
    {"level": "Medium", "title": "Limit the score", "task": "<p>Only allow a score from 0 to 10, and add a hint that says <code>0 to 10</code>.</p>",
     "starter": ["<form>", "  <p>Score: <input type=\"number\" name=\"score\"></p>", "  <button>Send</button>", "</form>"],
     "solution": ["<form>", "  <p>Score: <input type=\"number\" name=\"score\" min=\"0\" max=\"10\" placeholder=\"0 to 10\"></p>", "  <button>Send</button>", "</form>"],
     "explain": pts("min and max set the range.", "The placeholder tells the visitor what is allowed.")},
    {"level": "Challenge", "title": "A comment form", "task": "<p>Build a form with a required name, a textarea with 4 rows that starts with the words <code>I think...</code>, and a button.</p>",
     "starter": ["<!-- Write your form here -->"],
     "solution": ["<form>", "  <p>Name: <input name=\"name\" required></p>", "  <textarea name=\"comment\" rows=\"4\">I think...</textarea>", "  <p><button type=\"submit\">Send</button></p>", "</form>"],
     "explain": pts("The starting text goes between the textarea tags.", "required is on the name box.")}]},
 {"id": "styling-forms", "lesson": "styling-forms", "title": "Styling forms",
  "intro": "<p>A form is styled with CSS like any other page. An <strong>attribute selector</strong> picks tags by an attribute, so <code>input[type=\"text\"]</code> styles only the text boxes. The <strong>:focus</strong> selector styles the box the visitor is typing in, which helps them see where they are.</p>",
  "terms": terms("attribute selector", ":focus"),
  "steps": ["Write a rule for the text boxes with <code>input[type=\"text\"]</code>.",
            "Add padding, a border and rounded corners.",
            "Give each label <code>display: block</code> so it sits above its box.",
            "Add an <code>input:focus</code> rule with a different border or background.",
            "Click in each box to test the focus style."],
  "images": [im("style")],
  "example": {"title": "a styled form", "intro": "<p>Click <strong>Try it</strong> and click in the boxes.</p>",
              "code": page(["label {", "  display: block;", "  margin-top: 10px;", "}", "input[type=\"text\"] {", "  padding: 10px;", "  border: 2px solid gray;", "  border-radius: 6px;", "}", "input:focus {", "  border-color: blue;", "  background: #eff6ff;", "}"],
                           ["<form>", "  <label for=\"nm\">Name</label>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <label for=\"cty\">City</label>", "  <input type=\"text\" id=\"cty\" name=\"city\">", "  <p><button>Send</button></p>", "</form>"], "Styled form"),
              "explain": ["The label rule puts each label above its box.", "The attribute selector styles only text boxes.", "input:focus changes the box that is in use."]},
  "mistakes": [
    {"wrong": "input.focus {\n  border-color: blue;\n}", "why": "A dot picks a class called focus. A state uses a colon.", "right": "input:focus {\n  border-color: blue;\n}"},
    {"wrong": "input[type=text {\n  padding: 10px;\n}", "why": "The square bracket is not closed, so the rule is ignored.", "right": "input[type=\"text\"] {\n  padding: 10px;\n}"},
    {"wrong": "input:focus {\n  outline: none;\n}", "why": "This removes the only sign of where the visitor is typing. Replace the outline with another style, do not just remove it.", "right": "input:focus {\n  outline: none;\n  border-color: blue;\n}"}],
  "practice": [
    {"level": "Easy", "title": "Add space inside", "task": "<p>Give the text boxes 10 pixels of padding.</p>",
     "starter": page(["/* Write your rule here */"], ["<form>", "  <input type=\"text\" name=\"a\">", "  <input type=\"text\" name=\"b\">", "</form>"], "Padding"),
     "solution": page(["input[type=\"text\"] {", "  padding: 10px;", "}"], ["<form>", "  <input type=\"text\" name=\"a\">", "  <input type=\"text\" name=\"b\">", "</form>"], "Padding"),
     "explain": pts("The attribute selector picks only the text boxes.")},
    {"level": "Medium", "title": "Show the box in use", "task": "<p>Make the box you click in turn light yellow.</p>",
     "starter": page(["input {", "  padding: 8px;", "}"], ["<form>", "  <input name=\"a\">", "</form>"], "Focus"),
     "solution": page(["input {", "  padding: 8px;", "}", "input:focus {", "  background: lightyellow;", "}"], ["<form>", "  <input name=\"a\">", "</form>"], "Focus"),
     "explain": pts(":focus picks the box that is being used.")},
    {"level": "Challenge", "title": "A tidy sign-up form", "task": "<p>Put each label above its box, give the text boxes a border and padding, and make the box in use get a blue border.</p>",
     "starter": page(["/* Write your rules here */"], ["<form>", "  <label for=\"nm\">Name</label>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <label for=\"em\">Email</label>", "  <input type=\"email\" id=\"em\" name=\"mail\">", "</form>"], "Tidy"),
     "solution": page(["label {", "  display: block;", "  margin-top: 10px;", "}", "input {", "  padding: 8px;", "  border: 2px solid gray;", "}", "input:focus {", "  border-color: blue;", "}"], ["<form>", "  <label for=\"nm\">Name</label>", "  <input type=\"text\" id=\"nm\" name=\"name\">", "  <label for=\"em\">Email</label>", "  <input type=\"email\" id=\"em\" name=\"mail\">", "</form>"], "Tidy"),
     "explain": pts("display: block puts the label on its own line.", "input:focus changes the border when the box is used.")}]},
]
notes = {"title": "Section 8 Notes: Forms",
         "summary": "Detailed notes for Section 8 of HTML and CSS Advanced: the form tag and name attribute, input boxes with labels, for and id, input types, radio buttons, checkboxes and select, textarea, validation with required, placeholder, min and max, and styling forms with attribute selectors and :focus.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-8.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-8.json", "a").write("\n")
print("concepts", len(concepts))
