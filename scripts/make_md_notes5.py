"""Builds content/markdown-course/notes-5.json (Markdown Basic Section 5 notes; key word cards, alt text, Remember points and the app
table come from make_md_section5.py). Run: python3 scripts/make_md_notes5.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_md_notes1 as base   # noqa: E402
from make_md_notes1 import terms, im, task, save_notes   # noqa: E402
from make_md_section5 import T, ALT, REM, TABLE, L   # noqa: E402

base.T.update(T)       # terms() and im() look up their words and alt text here
base.ALT.update(ALT)

concepts = [
 {"id": "task-lists", "lesson": "task-lists", "title": "Task lists",
  "intro": "<p>A <strong>task list</strong> shows a tick box beside each job. Type a dash, a space, <code>[ ]</code>, another space and the job. An <code>x</code> between the brackets gives a <strong>ticked box</strong>. Not every app has task lists.</p>",
  "terms": terms("Task list", "Ticked box"),
  "steps": ["Type a dash and a space.", "Type <code>[ ]</code> with one space inside.", "Type a space, then the job.", "When the job is done, change <code>[ ]</code> to <code>[x]</code>."],
  "images": [im("md-task-list", "tasks"), im("md-task-box", "taskbox")],
  "example": {"title": "a packing list", "intro": "<p>Click <strong>Try it</strong>. Add one more thing to pack.</p>",
              "code": L("## Pack", "", "- [x] Water bottle", "- [ ] Sun hat", "- [ ] Map"),
              "explain": ["The water bottle is packed, so its box is ticked.", "The other two boxes are empty."]},
  "mistakes": [{"wrong": "- [] Sun hat", "why": "There is no space inside the box.", "right": "- [ ] Sun hat"},
               {"wrong": "- [x]Sun hat", "why": "There is no space after the box.", "right": "- [x] Sun hat"},
               {"wrong": "[ ] Sun hat", "why": "There is no dash before the box.", "right": "- [ ] Sun hat"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Tick it", "Tick the box for <strong>Sleep early</strong>.", L("- [ ] Sleep early"), L("- [x] Sleep early"), "Put x in place of the space."),
    task("Medium", "Fix the boxes", "Make both lines into empty boxes.", L("- [] Walk", "-[ ] Swim"), L("- [ ] Walk", "- [ ] Swim"), "One space goes inside the box, and one after the dash."),
    task("Challenge", "Boxes inside boxes", "Put <strong>Flour</strong> inside <strong>Shop</strong>, as a smaller job with its own box.", L("- [ ] Shop", "Flour"), L("- [ ] Shop", "  - [ ] Flour"), "Two spaces put the second item inside the first.")]},
 {"id": "footnotes", "lesson": "footnotes", "title": "Footnotes",
  "intro": "<p>A <strong>footnote</strong> gives an extra fact without breaking up a sentence. Put a mark such as <code>[^1]</code> after the words, and a <strong>note line</strong> with the same label at the bottom.</p>",
  "terms": terms("Footnote", "Note line"),
  "steps": ["Straight after the words, type <code>[^1]</code>.", "Leave a blank line at the bottom of the page.", "Type <code>[^1]:</code>, a space and the note.", "Press Run and click the small number."],
  "images": [im("md-footnote", "footnote"), im("md-footnote-order", "footorder")],
  "example": {"title": "two notes", "intro": "<p>Click <strong>Try it</strong>. Swap the two sentences and see the numbers change.</p>",
              "code": L("Our club is new.[^new]", "", "It meets in the hall.[^hall]", "", "[^new]: It began in May.", "[^hall]: Use the side door."),
              "explain": ["Each label matches its note line.", "The page shows numbers in place of the words."]},
  "mistakes": [{"wrong": "A fact.[^1]\n\n[^1] From a book.", "why": "The colon is missing.", "right": "A fact.[^1]\n\n[^1]: From a book."},
               {"wrong": "A fact.[^my note]\n\n[^my note]: From a book.", "why": "A label cannot have a space.", "right": "A fact.[^my-note]\n\n[^my-note]: From a book."},
               {"wrong": "A fact.\n\n[^1]: From a book.", "why": "Nothing in the text points to the note, so it does not show.", "right": "A fact.[^1]\n\n[^1]: From a book."}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Add the mark", "Add the mark so that the note shows.", L("Owls turn their heads.", "", "[^1]: From a bird book."), L("Owls turn their heads.[^1]", "", "[^1]: From a bird book."), "The mark goes straight after the sentence."),
    task("Medium", "Match the labels", "Fix the page so that the note shows.", L("We won.[^game]", "", "[^match]: It was in June."), L("We won.[^game]", "", "[^game]: It was in June."), "Both labels must be the same."),
    task("Challenge", "One note, two places", "Make both sentences point to the same note.", L("Red is warm.[^art]", "", "Blue is cool.", "", "[^art]: From art class."), L("Red is warm.[^art]", "", "Blue is cool.[^art]", "", "[^art]: From art class."), "You can use a label more than once.")]},
 {"id": "alert-boxes", "lesson": "alert-boxes", "title": "Alert boxes",
  "intro": "<p>An <strong>alert box</strong> is a quote with the <strong>alert type</strong> alone on its first line. It makes a point stand out. GitHub has five types: NOTE, TIP, IMPORTANT, WARNING and CAUTION.</p>",
  "terms": terms("Alert box", "Alert type"),
  "steps": ["Leave a blank line.", "Type <code>&gt; [!TIP]</code> and press Enter.", "Type <code>&gt;</code>, a space and your words.", "Press Run and check the colour of the box."],
  "images": [im("md-alert", "alert"), im("md-alert-types", "kinds")],
  "example": {"title": "a note and a warning", "intro": "<p>Click <strong>Try it</strong>. Change the NOTE to a TIP.</p>",
              "code": L("> [!NOTE]", "> Club starts at four.", "", "> [!WARNING]", "> Do not run indoors."),
              "explain": ["The blank line keeps the two boxes apart.", "Each type has its own colour and title."]},
  "mistakes": [{"wrong": "> [!TIP] Drink water.", "why": "The words are on the same line as the type.", "right": "> [!TIP]\n> Drink water."},
               {"wrong": "[!TIP]\nDrink water.", "why": "There is no > at the start of the lines.", "right": "> [!TIP]\n> Drink water."},
               {"wrong": "> [! TIP]\n> Drink water.", "why": "There is a space inside the brackets.", "right": "> [!TIP]\n> Drink water."}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Make it a tip", "Turn this quote into a tip box.", L("> Label your bag."), L("> [!TIP]", "> Label your bag."), "Add the type on a new first line."),
    task("Medium", "Fix the warning", "Make this into a warning box.", L("> [!WARNING] Wet paint."), L("> [!WARNING]", "> Wet paint."), "The words move to the next line."),
    task("Challenge", "A list in a box", "Put both items in one note box, as bullets.", L("- Pens", "- Ruler"), L("> [!NOTE]", "> - Pens", "> - Ruler"), "Every line of the box starts with &gt;.")]},
 {"id": "a-little-html", "lesson": "a-little-html", "title": "A little HTML",
  "intro": "<p>A few <strong>HTML tags</strong> work inside Markdown on many websites, such as GitHub. <code>&lt;br&gt;</code> makes a new line, a <strong>comment</strong> is hidden, and a <strong>fold-out box</strong> hides words until you click.</p>",
  "terms": terms("HTML tag", "Comment", "Fold-out box"),
  "steps": ["For a new line in a table cell, type <code>&lt;br&gt;</code>.", "For a hidden note, type <code>&lt;!--</code>, your words and <code>--&gt;</code>.", "For a fold-out box, type <code>&lt;details&gt;</code> and a <code>&lt;summary&gt;</code> title.", "Leave a blank line, add your Markdown, leave a blank line and close with <code>&lt;/details&gt;</code>."],
  "images": [im("md-br-comment", "html"), im("md-fold-out", "fold")],
  "example": {"title": "a hint to open", "intro": "<p>Click <strong>Try it</strong>. Open the hint in the preview.</p>",
              "code": L("<details>", "<summary>Hint</summary>", "", "- It is a bird.", "- It cannot fly.", "", "</details>"),
              "explain": ["Only the word Hint shows at first.", "The blank lines let Markdown make the bullets."]},
  "mistakes": [{"wrong": "<details>\n<summary>Hint</summary>\n**Look up.**\n</details>", "why": "There is no blank line, so the stars show.", "right": "<details>\n<summary>Hint</summary>\n\n**Look up.**\n\n</details>"},
               {"wrong": "<! remember >", "why": "A comment needs two dashes at each end.", "right": "<!-- remember -->"},
               {"wrong": "Red\\\n| A | B<br |", "why": "The br tag is not closed with >.", "right": "Red\\\n| A | B |"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Hide a note", "Hide the words <strong>check this</strong>.", L("Home time.", "", "check this"), L("Home time.", "", "<!-- check this -->"), "Put &lt;!-- before and --&gt; after."),
    task("Medium", "Two lines in a cell", "Show Red and Blue on two lines in one cell.", L("| Colours |", "|---|", "| Red Blue |"), L("| Colours |", "|---|", "| Red<br>Blue |"), "The tag goes between the two words."),
    task("Challenge", "Build a fold-out box", "Put the answer in a box with the title <strong>Answer</strong>.", L("Paris"), L("<details>", "<summary>Answer</summary>", "", "Paris", "", "</details>"), "The title goes in summary, inside details.")]},
 {"id": "different-apps", "lesson": "different-apps", "title": "Same idea, different app",
  "intro": "<p>Each app has its own <strong>flavour</strong> of Markdown. This table shows what each app's help page listed.</p>" + TABLE,
  "terms": terms("Flavour"),
  "steps": ["Find out which app will show your words.", "Check its help page.", "Send a short test to yourself.", "Send the real message."],
  "images": [im("md-app-bold", "bold"), im("md-app-test", "test")],
  "example": {"title": "a message that travels well", "intro": "<p>Click <strong>Try it</strong>. These marks are in many apps. Still, test before you send.</p>",
              "code": L("_Sports day_ is soon.", "", "- Bring water", "- Wear trainers", "", "> See you there!"),
              "explain": ["<code>_</code> at both ends makes italic text in all four apps.", "Check bullets and quotes in the app that you use."]},
  "mistakes": [{"wrong": "Come at *noon*.", "why": "In GitHub, one star makes italic, not bold.", "right": "Come at **noon**."},
               {"wrong": "~old~ new", "why": "This preview needs two ~ signs, although some apps use one.", "right": "~~old~~ new"},
               {"wrong": "__Stop__ here", "why": "This is bold on GitHub but underlined in Discord. Stars are safer there.", "right": "Stop here"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "GitHub bold", "Make <strong>now</strong> bold for GitHub.", L("Go *now*."), L("Go **now**."), "GitHub uses two stars."),
    task("Medium", "Cross it out", "Cross out <strong>Room 2</strong> for this page.", L("Room 2 Room 5"), L("~~Room 2~~ Room 5"), "Use two ~ signs at each end."),
    task("Challenge", "A plan with a table", "GitHub listed tables. Turn these lines into a table.", L("Day: Friday", "", "Time: 4 pm"), L("| Day | Time |", "|---|---|", "| Friday | 4 pm |"), "Start with the headings, then the dash row.")]},
]

if __name__ == "__main__":
    save_notes(5, "Section 5 Notes: Extras and Different Apps",
               "Detailed notes for Section 5 of Markdown Basic: task lists, footnotes, alert boxes, a little HTML and how Markdown differs between apps, with diagrams, examples, common mistakes and practice tasks.", concepts)
