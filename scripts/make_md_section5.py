"""Builds content/markdown-course/section-5.json (Markdown Basic, Section 5 Extras and Different Apps). Run: python3 scripts/make_md_section5.py
Pattern and helpers: scripts/make_md_section4.py. Diagrams: make_md_diagrams.py (section_5). Notes: make_md_notes5.py reuses T, ALT,
REM and TABLE. Key words, Remember boxes, the project and the app table: claude/markdown-course-section5-proposal.md.
TABLE was checked against each app's help page on 23 Dec 2026; "–" means that page does not list it."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import img, L, count, has, typed, lacks, quiz, true_false, VALID, ONE_TITLE, save   # noqa: E402
from make_md_section3 import part   # noqa: E402

ALT = {
    "tasks": "A task list. You type - [x] Maths, - [ ] Science and - [ ] Art. The page shows three tick boxes beside the jobs. Only the box beside Maths is ticked.",
    "taskbox": "Four ways to type a task box. - [ ] gives an empty box and - [x] gives a ticked box. - [] and -[ ] are wrong, and no box shows.",
    "footnote": "A footnote. You type The Nile is long.[^1] and, at the bottom, [^1]: From my atlas. The page shows a small number 1 after the sentence, and the note From my atlas at the bottom, under a line.",
    "footorder": "Footnote numbers follow the order in the text. The text uses [^bee] first and [^ant] second. The page numbers the bee note 1 and the ant note 2, whatever the labels say.",
    "alert": "An alert box. You type > [!TIP] on the first line and > Start early. on the second. The page shows a green box with the word Tip and the words Start early.",
    "kinds": "Three kinds of alert box. NOTE makes a blue box for something useful to know. TIP makes a green box for a good idea. WARNING makes an orange box for a danger.",
    "html": "Two pieces of HTML in Markdown. Maths<br>Art in a table cell shows Maths and Art on two lines. A comment, <!-- check this -->, does not show on the page at all.",
    "fold": "A fold-out box. The Markdown has <details>, then <summary>Answer</summary>, a blank line, It is **7**., a blank line and </details>. The page shows only the title Answer until you click it. Then it shows It is 7, with 7 in bold.",
    "bold": "Bold in different apps. In GitHub, Google Docs and Discord, two stars at each end make bold. In WhatsApp, one star at each end makes bold.",
    "test": "Three steps before you send a message with marks. 1, check the app's help page. 2, send a short test to yourself. 3, send the real message.",
    "plan": "The plan for the homework planner. A title, then ## This week with a task list, ## Timetable with a table of days, subjects and due dates, and ## Notes with a fold-out box and a hidden comment. A footnote and an alert box go where you like.",
}

COMMENT = "<!-- check this -->"
FOLD = "<details>\n<summary>Answer</summary>\n\nIt is 7.\n\n</details>"
NOTE = "The Nile is long.[^1]\n\n[^1]: From my atlas."
ALERT = "> [!TIP]\n> Start early."
T = {
    "Task list": {"word": "Task list", "say": "A list with a box for each job. Start each line with - [ ] and a space.", "eg": "- [ ] Maths", "mark": "- [ ] "},
    "Ticked box": {"word": "Ticked box", "say": "A box that shows a job is done. Type x between the brackets.", "eg": "- [x] Science", "mark": "[x]"},
    "Footnote": {"word": "Footnote", "say": "An extra note that shows at the bottom of the page.", "eg": NOTE, "mark": ["[^1]", "[^1]: From my atlas."]},
    "Note line": {"word": "Note line", "say": "The line that holds the words of a footnote.", "eg": NOTE, "mark": "[^1]: From my atlas."},
    "Alert box": {"word": "Alert box", "say": "A coloured box that makes an important point stand out.", "eg": ALERT, "mark": ["> [!TIP]", "> Start early."]},
    "Alert type": {"word": "Alert type", "say": "The word in capitals that sets the kind of box, such as NOTE, TIP or WARNING.", "eg": ALERT, "mark": "TIP"},
    "HTML tag": {"word": "HTML tag", "say": "A word in angle brackets that tells a web page what to do.", "eg": "Maths<br>Art", "mark": "<br>"},
    "Comment": {"word": "Comment", "say": "Words for the writer. They do not show on the page.", "eg": COMMENT, "mark": COMMENT},
    "Fold-out box": {"word": "Fold-out box", "say": "A box that opens when you click its title.", "eg": FOLD, "mark": ["<details>", "</details>"]},
    "Flavour": {"word": "Flavour", "say": "One app's own version of Markdown.", "eg": "GitHub: **bold**\nWhatsApp: *bold*", "mark": ["**bold**", "*bold*"]},
}

REM = {
    1: ["Type <code>- [ ]</code> with a space between the brackets.", "Type <code>- [x]</code> for a job that is done.", "Not every app has task lists."],
    2: ["Use the same label in the text and in the note line.", "Put a colon after the label in the note line.", "The page numbers footnotes in the order you use them."],
    3: ["Put <code>[!NOTE]</code>, <code>[!TIP]</code> or <code>[!WARNING]</code> alone on the first line of a quote.", "Start every line of the box with <code>&gt;</code>.", "Keep alert boxes for points that matter."],
    4: ["Use <code>&lt;br&gt;</code> for a new line inside a table cell.", "A comment is hidden on the page, but people who open your file can read it.", "Leave a blank line under <code>&lt;/summary&gt;</code> and above <code>&lt;/details&gt;</code>."],
    5: ["Apps do not all use the same marks.", "Send a short test first.", "Check the app's help page."],
    6: ["Use a task list for jobs and a table for times.", "If a mark shows on the page, check its spaces."],
}


def c(*marks):
    return " or ".join(f"<code>{m}</code>" for m in marks)


ROWS = [("Format", "GitHub", "Google Docs", "Discord", "WhatsApp"),
        ("Bold", c("**a**", "__a__"), c("**a**", "__a__"), c("**a**"), c("*a*")),
        ("Italic", c("*a*", "_a_"), c("*a*", "_a_"), c("*a*", "_a_"), c("_a_")),
        ("Crossed out", c("~~a~~", "~a~"), c("~a~"), c("~~a~~"), c("~a~")),
        ("Headings", c("#") + " to " + c("######"), c("#") + " to " + c("######"), c("#") + " to " + c("###"), "–"),
        ("Bullet list", "Yes", "–", "Yes", "Yes"),
        ("Numbered list", "Yes", "–", "Yes", "Yes"),
        ("Link with words", "Yes", "Yes", "Yes", "–"),
        ("Code in backticks", "Yes", "–", "Yes", "Yes"),
        ("Quote with &gt;", "Yes", "–", "Yes", "Yes"),
        ("Tables", "Yes", "–", "–", "–"),
        ("Task lists", "Yes", "–", "–", "–"),
        ("Footnotes", "Yes, not in wikis", "–", "–", "–"),
        ("Alert boxes", "Yes", "–", "–", "–")]
TABLE = ('<div class="table-wrap"><table class="lesson-table md-apps"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in ROWS[0]) + "</tr></thead><tbody>"
         + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in ROWS[1:])
         + "</tbody></table></div><p><strong>–</strong> means that the app's Markdown help page did not list it when we checked (December 2026). "
           "The app may still do it in another way, such as with a button. Apps change, so check again.</p>")

PREDICT = "Predict what this page shows. Choose your answer, then run it to check."
TICK = "li.task-list-item"
DONE = "li.task-list-item input[checked]"
FOOT = ".footnotes li"
ALERTBOX = ".md-alert-tip, .md-alert-warning"
HIDDEN = r"<!--[\s\S]+?-->"

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "task-lists", "title": "Task Lists",
 "summary": "Make a list of jobs with tick boxes, and tick the ones that are done.",
 "steps": [
  {"type": "learn", "title": "A list with boxes",
   "html": "<p>A <strong>task list</strong> is a list of jobs, with a box beside each one.</p><!--term-->"
           "<p>Type a dash, a space, then <code>[ ]</code> with one space inside. Type another space, then the job.</p>"
           "<p>For a <strong>ticked box</strong>, type <code>x</code> between the brackets.</p><!--term-->",
   "terms": [T["Task list"], T["Ticked box"]],
   "image": img("md-task-list", ALT["tasks"]),
   "code": L("# To Do", "", "- [x] Feed the cat", "- [ ] Pack my bag", "- [ ] Read a chapter"),
   "after": "<ul><li>Try it. One box is ticked and two are empty.</li><li>Tick <strong>Pack my bag</strong> and press Run.</li></ul>"
            "<p>The boxes in the preview do not change when you click them. To tick a job, change your Markdown.</p>",
   "cheat": [{"code": "- [ ] Job\n- [x] Done", "say": "A task list: empty box and ticked box."}]},
  quiz("Which line makes a ticked box?", ["- [x] Swim", "- [ x ] Swim", "- x Swim", "[x]- Swim"], 1, "A dash, a space, then x between square brackets with no spaces inside."),
  {"type": "learn", "title": "Watch the spaces",
   "html": "<p>A task box breaks easily. Check three things:</p><ul><li>There is a space after the dash.</li><li>An empty box has <strong>one space</strong> inside: <code>[ ]</code>.</li><li>There is a space after the <code>]</code>.</li></ul>",
   "image": img("md-task-box", ALT["taskbox"]),
   "code": L("- [] Water the plants", "- [ x ] Tidy my desk", "- [x]Call Gran"),
   "after": "<ul><li>Try it. No boxes show.</li><li>Read the yellow box, fix all three lines and press Run.</li></ul>",
   "cheat": [{"code": "- [ ] Job", "say": "One space inside the box, one space after it."}],
   "remember": REM[1]},
  quiz(PREDICT, ["A ticked box and an empty box", "Two empty boxes", "A ticked box, and [] as text", "Two lines of text with no boxes"], 2, "The first box is correct. The second has nothing inside, so it stays as text.", predict=True, code=L("- [x] Sing", "- [] Dance")),
  {"type": "fill", "ask": "Complete the list. The first job is done and the second is not.",
   "code": L("- [[[x]]] Make my bed", "- [[[ ]]] Wash up"),
   "extra": ["[]", "( )", "{x}"],
   "explain": "A ticked box is [x]. An empty box is [ ] with a space inside."},
  true_false("Every app that uses Markdown has task lists.", False, "Task lists are an extra. GitHub has them, but many apps do not."),
  {"type": "code", "title": "Spot the bug: missing boxes",
   "html": "<p>This list should have three boxes, and only <strong>Charge the tablet</strong> should be ticked. Fix it.</p>",
   "starter": L("# Before School", "", "- [] Charge the tablet", "-[ ] Find my PE kit", "- [ ]Eat breakfast"),
   "hint": "Line 3 needs an x. Line 4 needs a space after the dash. Line 5 needs a space after the ].",
   "checks": [count(TICK, "Has three tick boxes", "Each line needs a dash, a space, a box and a space.", 3, 3),
              count(DONE, "One box is ticked", "Type <code>x</code> inside the first box only.", 1, 1),
              typed(r"^- \[[xX]\] Charge", "Charge the tablet is the ticked job", "Write <code>- [x] Charge the tablet</code>."), VALID],
   "solution": L("# Before School", "", "- [x] Charge the tablet", "- [ ] Find my PE kit", "- [ ] Eat breakfast")},
  {"type": "code", "title": "Your turn: my list",
   "html": "<p>Make a task list for your day:</p><ul><li>At least <strong>three</strong> jobs.</li><li>At least <strong>one</strong> ticked box and <strong>one</strong> empty box.</li></ul>",
   "starter": L("# My Day", ""),
   "hint": "Type - [ ] and a job on each line. Put x in the box of a job you have done.",
   "checks": [ONE_TITLE, count(TICK, "Has at least three jobs with boxes", "Write three lines that start with <code>- [ ]</code> or <code>- [x]</code>.", 3),
              count(DONE, "Has a ticked job", "Change one <code>[ ]</code> to <code>[x]</code>.", 1),
              typed(r"^\s*(?:[-*+]|\d+[.)]) \[ \] \S", "Has a job still to do", "Keep one box empty: <code>[ ]</code>."), VALID],
   "solution": L("# My Day", "", "- [x] Get up", "- [ ] Go to club", "- [ ] Draw a map")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "footnotes", "title": "Footnotes",
 "summary": "Add an extra note that shows at the bottom of the page, without breaking up your sentence.",
 "steps": [
  {"type": "learn", "title": "A note at the bottom",
   "html": "<p>A <strong>footnote</strong> gives extra facts, such as where you found something. A small number shows in the text, and the note goes to the bottom of the page.</p><!--term-->"
           "<p>After the words, type <code>[^1]</code>. Then, on a new line at the bottom, type the <strong>note line</strong>: <code>[^1]:</code>, a space and your note.</p><!--term-->",
   "terms": [T["Footnote"], T["Note line"]],
   "image": img("md-footnote", ALT["footnote"]),
   "code": L("# Rivers", "", "The Nile is very long.[^1]", "", "[^1]: From my school atlas."),
   "after": "<ul><li>Try it. Click the small number to go to the note.</li><li>Change the words of the note and press Run.</li></ul>",
   "cheat": [{"code": "Fact.[^1]\n\n[^1]: The note.", "say": "A footnote: a mark in the text and a note line."}]},
  quiz("Which line holds the words of footnote 1?", ["[^1]: From a book.", "[1]: From a book.", "[^1] From a book.", "^1: From a book."], 3, "A note line starts with [^1] and a colon."),
  {"type": "learn", "title": "Labels and numbers",
   "html": "<p>The word after <code>^</code> is a label. It can be a number or a word with no spaces, such as <code>[^atlas]</code>. Use the <strong>same label</strong> in the text and in the note line.</p>"
           "<p>The page numbers the notes in the order you use them in the text, so your labels do not show.</p>",
   "image": img("md-footnote-order", ALT["footorder"]),
   "code": L("Bees can see colours.[^bee]", "", "Ants are strong.[^ant]", "", "[^ant]: From a film.", "[^bee]: From a library book."),
   "after": "<ul><li>Try it. The bee note is number 1, although its line is last.</li><li>Change one <code>[^bee]</code> to <code>[^bees]</code> and press Run. Read the yellow box.</li></ul>",
   "cheat": [{"code": "[^atlas]", "say": "A label can be a word with no spaces."}],
   "remember": REM[2]},
  quiz(PREDICT, ["Tea[1] and a note at the bottom", "Tea[^tea] and no note", "Tea[^tea] and a note at the bottom", "Tea and no number"], 0, "The labels match, so the label becomes the number 1.", predict=True, code=L("Tea[^tea]", "", "[^tea]: A hot drink.")),
  {"type": "fill", "ask": "Complete the footnote.",
   "code": L("Our hall is old.[[[^1]]]", "", "[[[^1]:]] A made-up fact."),
   "extra": ["[1]", "(^1)", "^1"],
   "explain": "The mark in the text is [^1]. The note line starts with [^1] and a colon."},
  true_false("A note line shows on the page even if nothing in the text points to it.", False, "A note with no mark in the text does not show at all."),
  {"type": "code", "title": "Spot the bug: lost notes",
   "html": "<p>This page should show <strong>two</strong> footnotes. Fix it.</p>",
   "starter": L("# Our Trip", "", "We went by bus.[^bus]", "", "We saw ten ducks.[^duck]", "", "[^bus] The number 12 bus.", "[^ducks]: I counted them."),
   "hint": "One note line has no colon. The other has a label that is spelled differently.",
   "checks": [count(FOOT, "Shows two footnotes", "Each mark needs a note line with the same label and a colon.", 2, 2),
              has(".footnotes li", "12 bus", "The bus note shows", "Put a colon after <code>[^bus]</code> in the note line."),
              has(".footnotes li", "counted", "The duck note shows", "Make both duck labels the same."), VALID],
   "solution": L("# Our Trip", "", "We went by bus.[^bus]", "", "We saw ten ducks.[^duck]", "", "[^bus]: The number 12 bus.", "[^duck]: I counted them.")},
  {"type": "code", "title": "Your turn: where I found it",
   "html": "<p>Write a sentence with a fact, then add a footnote that says where the fact came from. You can make both up.</p>",
   "starter": L("# My Fact", ""),
   "hint": "Put [^1] straight after your sentence. Leave a blank line, then type [^1]: and your note.",
   "checks": [ONE_TITLE, count("sup.footnote-ref", "Has a footnote number in the text", "Put <code>[^1]</code> after your sentence.", 1),
              count(FOOT, "Has a note at the bottom", "Add a line such as <code>[^1]: From a library book.</code>", 1), VALID],
   "solution": L("# My Fact", "", "A snail is slow.[^1]", "", "[^1]: I watched one.")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "alert-boxes", "title": "Alert Boxes",
 "summary": "Make an important point stand out in a coloured box.",
 "steps": [
  {"type": "learn", "title": "A quote with a kind",
   "html": "<p>An <strong>alert box</strong> is a quote with one extra line at the top. It makes an important point stand out.</p><!--term-->"
           "<p>On the first line, type <code>&gt; [!TIP]</code> and nothing else. The word is the <strong>alert type</strong>. Write your words on the next line, after another <code>&gt;</code>.</p><!--term-->",
   "terms": [T["Alert box"], T["Alert type"]],
   "image": img("md-alert", ALT["alert"]),
   "code": L("> [!TIP]", "> Pack your bag at night."),
   "after": "<ul><li>Try it. A green box shows, with the word Tip.</li><li>Change <code>TIP</code> to <code>WARNING</code> and press Run.</li></ul>",
   "cheat": [{"code": "> [!TIP]\n> Your words.", "say": "An alert box. Also NOTE and WARNING."}]},
  quiz("Which first line makes a warning box?", ["> [!WARNING]", "> !WARNING", "[!WARNING]", "> (WARNING)"], 1, "It starts like a quote, then has ! and the type inside square brackets."),
  {"type": "learn", "title": "Three kinds to start with",
   "html": "<ul><li><code>[!NOTE]</code>: something useful to know.</li><li><code>[!TIP]</code>: a good idea.</li><li><code>[!WARNING]</code>: a danger, or a mistake to avoid.</li></ul>"
           "<p>GitHub has two more: <code>[!IMPORTANT]</code> and <code>[!CAUTION]</code>. In apps without alert boxes, you see a normal quote with <code>[!TIP]</code> in it.</p>"
           "<p>Use only one or two on a page. If everything stands out, nothing does.</p>",
   "image": img("md-alert-types", ALT["kinds"]),
   "code": L("> [!NOTE] The hall is closed.", "", "> [! WARNING]", "> The floor is wet."),
   "after": "<ul><li>Try it. Both show as plain quotes.</li><li>Fix both and press Run.</li></ul>",
   "cheat": [{"code": "> [!NOTE]\n> [!TIP]\n> [!WARNING]", "say": "Alert types, in capitals, alone on the first line."}],
   "remember": REM[3]},
  quiz(PREDICT, ["A blue box with the word Note", "A green box with the word Tip", "A normal quote that shows [!NOTE]", "The words with no box"], 0, "The type is NOTE, so the box is blue and says Note.", predict=True, code=L("> [!NOTE]", "> Lunch is at one.")),
  {"type": "fill", "ask": "Complete the alert box.",
   "code": L("> [[[!TIP]]]", "[[>]] Save your work often."),
   "extra": ["[TIP]", "!TIP", "-"],
   "explain": "The first line holds [!TIP]. Each line of the box starts with >."},
  true_false("You can type your words on the same line as [!TIP].", False, "The type goes alone on the first line. The words go on the next line."),
  {"type": "code", "title": "Spot the bug: boxes that are not boxes",
   "html": "<p>This page should have a <strong>tip</strong> box and a <strong>warning</strong> box. Fix it.</p>",
   "starter": L("# Baking Day", "", "> [!TIP] Read the steps first.", "", "[!WARNING]", "Hot oven! Ask an adult."),
   "hint": "Move the words of the tip to a new line that starts with >. Both lines of the warning need > at the start.",
   "checks": [count(".md-alert-tip", "Has a tip box", "Put <code>[!TIP]</code> alone on its line.", 1, 1),
              has(".md-alert-tip", "Read the steps", "The tip words are in the box", "Start the next line with <code>&gt;</code>."),
              count(".md-alert-warning", "Has a warning box", "Start the line with <code>&gt; [!WARNING]</code>.", 1, 1),
              has(".md-alert-warning", "oven", "The warning words are in the box", "Start the line about the oven with <code>&gt;</code>."), VALID],
   "solution": L("# Baking Day", "", "> [!TIP]", "> Read the steps first.", "", "> [!WARNING]", "> Hot oven! Ask an adult.")},
  {"type": "code", "title": "Your turn: one helpful box",
   "html": "<p>Write a short guide to anything you like. Add <strong>one</strong> alert box: a note, a tip or a warning.</p>",
   "starter": L("# My Guide", ""),
   "hint": "For example: type > [!TIP] on one line, then > and your tip on the next.",
   "checks": [ONE_TITLE, count(".md-alert", "Has one alert box", "Start a quote with <code>&gt; [!TIP]</code>.", 1, 1),
              count(".md-alert p:not(.md-alert-title)", "The box has words in it", "Add a line that starts with <code>&gt;</code> under the type.", 1), VALID],
   "solution": L("# My Guide", "", "Ride your bike to the park.", "", "> [!TIP]", "> Check your brakes first.")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "a-little-html", "title": "A Little HTML",
 "summary": "Add a new line in a table cell, a hidden comment and a fold-out box with a few HTML tags.",
 "steps": [
  {"type": "learn", "title": "A new line and a hidden note",
   "html": "<p>Markdown cannot do everything. You can add a few <strong>HTML tags</strong> to it.</p><!--term-->"
           "<p><code>&lt;br&gt;</code> starts a new line. It is useful in a table, where each row must stay on one line.</p>"
           "<p>A <strong>comment</strong> starts with <code>&lt;!--</code> and ends with <code>--&gt;</code>. It does not show on the page.</p><!--term-->",
   "terms": [T["HTML tag"], T["Comment"]],
   "image": img("md-br-comment", ALT["html"]),
   "code": L("| Day | Clubs |", "|---|---|", "| Monday | Art<br>Chess |", "", "<!-- Ask about Friday -->"),
   "after": "<ul><li>Try it. Art and Chess are on two lines in one cell, and the comment is missing.</li><li>Press <strong>See the HTML</strong>. The comment is still there.</li></ul>",
   "cheat": [{"code": "Art<br>Chess", "say": "A new line inside a table cell."}, {"code": "<!-- note -->", "say": "A comment does not show on the page."}]},
  quiz("Where can people still read your comment?", ["In your Markdown file", "On the finished page", "Nowhere at all", "At the bottom of the page"], 2, "A comment is hidden on the page, but it stays in the file. Do not put secrets in it."),
  {"type": "learn", "title": "Fold it away",
   "html": "<p>A <strong>fold-out box</strong> hides words until the reader clicks its title. It is good for quiz answers.</p><!--term-->"
           "<p>Put the title between <code>&lt;summary&gt;</code> and <code>&lt;/summary&gt;</code>. Leave a <strong>blank line</strong> before your Markdown, or the marks are not read.</p>",
   "terms": [T["Fold-out box"]],
   "image": img("md-fold-out", ALT["fold"]),
   "code": L("What is 3 + 4?", "", "<details>", "<summary>Answer</summary>", "", "It is **7**.", "", "</details>"),
   "after": "<ul><li>Try it. Click <strong>Answer</strong> in the preview.</li><li>Delete the blank line under <code>&lt;/summary&gt;</code> and press Run. Open the box. Now the stars show.</li></ul>",
   "cheat": [{"code": "<details>\n<summary>Title</summary>\n\nHidden words.\n\n</details>", "say": "A fold-out box."}],
   "remember": REM[4]},
  quiz(PREDICT, ["The word Hello", "Nothing at all", "<!-- Hello --> as text", "Hello in grey"], 1, "The whole line is a comment, so the page is empty.", predict=True, code=L("<!-- Hello -->")),
  {"type": "fill", "ask": "Complete the fold-out box.",
   "code": L("<[[details]]>", "<[[summary]]>Clue</summary>", "", "Look up.", "", "</details>"),
   "extra": ["fold", "title", "br"],
   "explain": "The box is details. Its title is summary."},
  true_false("<br> can start a new line inside a table cell.", True, "A table row must stay on one line, so <br> is the way to do it."),
  {"type": "code", "title": "Spot the bug: the box and the note",
   "html": "<p>The answer should be <strong>bold</strong> inside a closed fold-out box. The words <em>check the date</em> should be hidden. Fix it.</p>",
   "starter": L("# Quiz", "", "<details>", "<summary>Answer</summary>", "It is **May**.", "</details>", "", "<! check the date >"),
   "hint": "Add a blank line under </summary>. A comment starts with <!-- and ends with -->.",
   "checks": [has("details strong", "May", "May is bold inside the box", "Leave a blank line under <code>&lt;/summary&gt;</code>."),
              typed(r"<!--[\s\S]*check the date[\s\S]*?-->", "The note is a comment", "Write <code>&lt;!-- check the date --&gt;</code>."), VALID],
   "solution": L("# Quiz", "", "<details>", "<summary>Answer</summary>", "", "It is **May**.", "", "</details>", "", "<!-- check the date -->")},
  {"type": "code", "title": "Your turn: a riddle",
   "html": "<p>Write a riddle or a question. Hide the answer in a fold-out box with a title.</p>",
   "starter": L("# My Riddle", ""),
   "hint": "Write the question. Then type <details>, <summary>Answer</summary>, a blank line, the answer, a blank line and </details>.",
   "checks": [ONE_TITLE, count("details > summary", "Has a fold-out box with a title", "Add <code>&lt;details&gt;</code> and a <code>&lt;summary&gt;</code> line.", 1),
              count("details > p", "The box holds the answer", "Leave a blank line under <code>&lt;/summary&gt;</code>, then write the answer.", 1), VALID],
   "solution": L("# My Riddle", "", "What has hands, no arms?", "", "<details>", "<summary>Answer</summary>", "", "A clock.", "", "</details>")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "different-apps", "title": "Same Idea, Different App",
 "summary": "See what works in GitHub, Google Docs, Discord and WhatsApp.",
 "steps": [
  {"type": "learn", "title": "Apps have their own ways",
   "html": "<p>Many apps understand some Markdown, but not all in the same way. One app's own version is called a <strong>flavour</strong>.</p><!--term-->"
           "<p>For example, <code>**bold**</code> works in GitHub and Discord. WhatsApp uses one star: <code>*bold*</code>.</p>"
           "<p>In Google Docs, first turn Markdown on: <strong>Tools</strong>, then <strong>Preferences</strong>.</p>",
   "terms": [T["Flavour"]],
   "image": img("md-app-bold", ALT["bold"])},
  quiz("In WhatsApp, which makes bold text?", ["*Stop*", "**Stop**", "_Stop_", "# Stop"], 2, "WhatsApp uses one star at each end for bold."),
  {"type": "learn", "title": "What works where",
   "html": TABLE + "<p>In Discord, <code>__a__</code> does not make bold. It <strong>underlines</strong> the text.</p>"},
  {"type": "learn", "title": "Test before you send",
   "html": "<p>Before you send something important:</p><ul><li>Check the app's help page.</li><li>Send a short test to yourself.</li><li>If a mark shows, try the app's buttons.</li></ul>",
   "image": img("md-app-test", ALT["test"]),
   "remember": REM[5]},
  quiz("Which of these did only GitHub's help page list?", ["Tables", "Bold text", "Italic text", "Crossed-out text"], 3, "All four apps have some way to make bold, italic and crossed-out text."),
  {"type": "fill", "ask": "Complete each line for the app it is for.",
   "code": L("WhatsApp bold: [[*]]Go*", "GitHub bold: [[**]]Go**", "WhatsApp italic: [[_]]Go_"),
   "extra": ["#", "`", ">"],
   "explain": "WhatsApp uses one star for bold and _ for italic. GitHub uses two stars for bold."},
  true_false("In Discord, two underscores at each end underline the text.", True, "This is different from GitHub, where they make bold."),
  {"type": "code", "title": "Spot the bug: a message from a chat app",
   "html": "<p>Kit copied a message from WhatsApp into a GitHub page. Fix it: <strong>Friday</strong> should be bold and <strong>Monday</strong> crossed out.</p>",
   "starter": L("# Club News", "", "Match: ~Monday~ *Friday*."),
   "hint": "On this page, bold needs two stars at each end, and crossed-out text needs two ~ signs.",
   "checks": [has("strong", "Friday", "Friday is bold", "Write <code>**Friday**</code>."), has("s", "Monday", "Monday is crossed out", "Write <code>~~Monday~~</code>."), VALID],
   "solution": L("# Club News", "", "Match: ~~Monday~~ **Friday**.")},
  {"type": "code", "title": "Your turn: a safe message",
   "html": "<p>Write a message using marks that many chat apps share:</p><ul><li>One <strong>italic</strong> phrase with <code>_</code>.</li><li>At least two bullets with <code>-</code>.</li><li>One quote with <code>&gt;</code>.</li></ul>",
   "starter": L("# Picnic Plan", ""),
   "hint": "For example: _Saturday_ for italic, - Apples for a bullet, > See you there! for a quote.",
   "checks": [ONE_TITLE, typed(r"(?<![\w_])_[^_\s][^_\n]*_(?![\w_])", "Has italic text with _", "Put <code>_</code> at both ends of a phrase."),
              count("ul > li", "Has at least two bullets", "Start two lines with <code>-</code> and a space.", 2),
              count("blockquote", "Has a quote", "Start a line with <code>&gt;</code>.", 1), VALID],
   "solution": L("# Picnic Plan", "", "We meet on _Saturday_ morning.", "", "- Apples", "- Water", "", "> See you there!")},
 ]})

# ---------- Lesson 6 ----------
JOB = r"[ \t]*[-*+] \[[ xX]\] \S.*(?:\n|$)"
ROW3 = r"[ \t]*\|?[^|\n]*[^|\s][^|\n]*\|[^|\n]*[^|\s][^|\n]*\|[^|\n]*[^|\s].*(?:\n|$)"
HEADS = r"[ \t]*\|?[ \t]*Day[ \t]*\|[ \t]*Subject[ \t]*\|[ \t]*Due[ \t]*\|?[ \t]*\n[ \t]*\|?(?:[ \t]*:?-+:?[ \t]*\|){2}[ \t]*:?-+:?[ \t]*\|?[ \t]*\n"

lessons.append({"id": "section-5-quiz-and-project", "title": "Quiz and Project: Homework Planner",
 "summary": "Check what you know about the extras, then make a homework planner.",
 "steps": [
  quiz("Which line makes an empty tick box?", ["- [ ] Maths", "- [] Maths", "-[ ] Maths", "- [ ]Maths"], 1, "A space after the dash, one inside the box and one after it."),
  quiz("Where do footnotes show?", ["At the bottom of the page", "Beside the word", "At the top of the page", "In a pop-up box"], 3, "The note moves to the bottom, under a line."),
  quiz("Which first line makes a tip box?", ["> [!TIP]", "> TIP:", "[TIP]", "> [TIP!]"], 0, "A quote mark, then ! and TIP in square brackets."),
  quiz("Which one is hidden on the page?", ["<!-- Hi -->", "<br>", "<summary>Hi</summary>", "> Hi"], 2, "A comment does not show on the page."),
  quiz("How can you find out if a mark works in an app?", ["Send a short test", "Count the stars", "Use capital letters", "Add more spaces"], 1, "Test it, and check the app's help page."),
  true_false("All apps use the same Markdown marks.", False, "Each app has its own flavour."),
  {"type": "learn", "title": "Plan your homework planner",
   "html": "<p>Your project is a <strong>homework planner</strong>. The homework can be real or made up. It uses a task list, a table, a footnote, an alert box, a fold-out box and a comment.</p>"
           "<p><strong>Stay safe:</strong> do not type your full name, school name or any password.</p>",
   "image": img("md-homework-plan", ALT["plan"]),
   "remember": REM[6]},
  {"type": "code", "title": "Project: Homework planner", "project": True,
   "html": "<p>Make the planner. Do one job at a time, and press Run after each one.</p>"
           "<ol><li>Write a title and three sections, in this order: <strong>This week</strong>, <strong>Timetable</strong> and <strong>Notes</strong>.</li>"
           "<li>In This week, make a task list of at least <strong>three</strong> jobs. Tick at least one.</li>"
           "<li>In Timetable, make a table with the headings <strong>Day</strong>, <strong>Subject</strong> and <strong>Due</strong>, and at least <strong>two</strong> rows.</li>"
           "<li>Add <strong>one</strong> footnote.</li>"
           "<li>Add <strong>one</strong> TIP or WARNING alert box.</li>"
           "<li>Under Notes, add a fold-out box and a hidden comment.</li></ol>",
   "starter": L("My planner"),
   "hint": "Table: | Day | Subject | Due | then |---|---|---| then your rows. Put the footnote line at the very bottom.",
   "checks": [ONE_TITLE | {"label": "Job 1: Has one title"}]
             + [has("h2", s, f"Job 1: Has a section called {s}", f"Add the line <code>## {s}</code>.") for s in ("This week", "Timetable", "Notes")]
             + [typed(part("This week", JOB + r"(?:(?! {0,3}##[ \t]).*\n)*?" + JOB + r"(?:(?! {0,3}##[ \t]).*\n)*?" + JOB), "Job 2: This week has at least three jobs with boxes", "Under <code>## This week</code>, write three lines that start with <code>- [ ]</code>."),
                count(DONE, "Job 2: A job is ticked", "Change one <code>[ ]</code> to <code>[x]</code>.", 1),
                typed(part("Timetable", HEADS + ROW3 * 2), "Job 3: Timetable has a Day, Subject and Due table with two rows", "Under <code>## Timetable</code>, write the headings, the dash row and two full rows."),
                count("sup.footnote-ref", "Job 4: Has one footnote", "Put <code>[^1]</code> after some words.", 1, 1),
                count(FOOT, "Job 4: The footnote has a note", "Add a line such as <code>[^1]: Check the date.</code>", 1, 1),
                count(ALERTBOX, "Job 5: Has a tip or warning box", "Start a quote with <code>&gt; [!TIP]</code> or <code>&gt; [!WARNING]</code>.", 1),
                count("h2 ~ details > summary", "Job 6: Has a fold-out box", "Add <code>&lt;details&gt;</code> and <code>&lt;summary&gt;</code> under Notes.", 1),
                typed(part("Notes", r"[ \t]*<details"), "Job 6: The fold-out box is under Notes", "Move the box under <code>## Notes</code>."),
                typed(HIDDEN, "Job 6: Has a hidden comment", "Add a line such as <code>&lt;!-- ask Sam --&gt;</code>.", "i"), VALID],
   "solution": L("# Homework Planner", "", "## This week", "", "- [x] Read chapter 2", "- [ ] Maths sheet", "- [ ] Art sketch", "",
                 "## Timetable", "", "| Day | Subject | Due |", "|---|---|---|", "| Monday | Maths | Friday |", "| Tuesday | Art | Monday |", "",
                 "> [!TIP]", "> Start the longest job first.", "", "## Notes", "", "Sketch in pencil.[^1]", "",
                 "<details>", "<summary>Ideas</summary>", "", "Draw a tree or a boat.", "", "</details>", "", "<!-- ask about paints -->", "",
                 "[^1]: Or use charcoal.")},
 ]})
if __name__ == "__main__":
    save(5, lessons)
