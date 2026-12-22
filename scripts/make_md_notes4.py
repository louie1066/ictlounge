"""Builds content/markdown-course/notes-4.json (Markdown Basic Section 4 notes; key word cards, alt text and Remember points come from
make_md_section4.py). Run: python3 scripts/make_md_notes4.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_md_notes1 as base   # noqa: E402
from make_md_notes1 import terms, im, task, save_notes   # noqa: E402
from make_md_section4 import T, ALT, REM, L, F   # noqa: E402

base.T.update(T)       # terms() and im() look up their words and alt text here
base.ALT.update(ALT)
BT = "three backticks"

concepts = [
 {"id": "code-in-a-sentence", "lesson": "code-in-a-sentence", "title": "Code in a sentence",
  "intro": "<p><strong>Inline code</strong> shows a key, a file name or a small piece of code inside a sentence. Put a <strong>backtick</strong> at both ends. The page shows the words in a typewriter-style font, exactly as you type them. Marks such as <code>**</code> do nothing inside code, so you can use code to talk about the marks.</p>",
  "terms": terms("Inline code", "Backtick"),
  "steps": ["Find the backtick key. On many keyboards, it is under Esc.", "Type one backtick, then the code, such as <code>Esc</code>.", "Type another backtick straight after it.", "Press Run. If you see a backtick on the page, one of the two is missing."],
  "images": [im("md-inline-code", "inline"), im("md-backtick-key", "key")],
  "example": {"title": "a key and a file name", "intro": "<p>Click <strong>Try it</strong>. Add a sentence with another key, and show the key as code.</p>",
              "code": L("Open `notes.md` first.", "", "Press `F5` to load it."),
              "explain": ["The file name and the key are easy to see in the sentence.", "The full stop is after the second backtick, so it is not code."]},
  "mistakes": [{"wrong": "Press 'Esc' to stop.", "why": "These are apostrophes, so Esc is normal text.", "right": "Press `Esc` to stop."},
               {"wrong": "Press `Esc to stop.", "why": "The second backtick is missing, so the first one shows on the page.", "right": "Press `Esc` to stop."},
               {"wrong": "Press `Esc to stop.`", "why": "The second backtick is in the wrong place, so the whole end of the sentence is code.", "right": "Press `Esc` to stop."}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Show the key", "Show <strong>Home</strong> as code.", L("Press Home to go back."), L("Press `Home` to go back."), "One backtick goes before Home and one goes after it."),
    task("Medium", "Fix two keys", "Show <strong>Up</strong> and <strong>Down</strong> as code. Fix the mistakes.", L("Press 'Up' to climb.", "", "Press Down` to duck."), L("Press `Up` to climb.", "", "Press `Down` to duck."), "The first line had apostrophes.", "The second line had only one backtick."),
    task("Challenge", "Show the stars", "Make the page show the stars. The word <strong>loud</strong> should not be bold.", L("Type **loud** for bold."), L("Type `**loud**` for bold."), "Markdown does not read the stars inside code, so they stay on the page.")]},
 {"id": "code-blocks", "lesson": "code-blocks", "title": "Code blocks",
  "intro": f"<p>A <strong>code block</strong> shows lines of code in a box of their own. It keeps every space and every new line. Type {BT} on a line above the code and on a line below it. Each of these lines is called a <strong>fence</strong>. If you forget the closing one, the rest of the page goes into the box.</p>",
  "terms": terms("Code block", "Fence"),
  "steps": [f"Type {BT} on a line of their own.", "Type the code on the next lines.", f"Under the code, type {BT} on a line of their own.", "Press Run. Check that the text after the block is not in the box."],
  "images": [im("md-code-block", "block"), im("md-open-block", "unclosed")],
  "example": {"title": "a map made of letters", "intro": "<p>Click <strong>Try it</strong>. Add one more line to the map and press Run.</p>",
              "code": L("## Map", "", F, "HOME", "  |", "SHOP -- PARK", F, "", "Start at HOME."),
              "explain": ["The spaces before <code>|</code> stay, so the map lines up.", "The last sentence is after the closing fence, so it is normal text."]},
  "mistakes": [{"wrong": f"{F}\nJUMP\n\nHave fun!", "why": "There is no closing fence, so Have fun! is in the box too.", "right": f"{F}\nJUMP\n{F}\n\nHave fun!"},
               {"wrong": "'''\nJUMP\n'''", "why": "These are apostrophes. Use backticks.", "right": f"{F}\nJUMP\n{F}"},
               {"wrong": f"{F}\nJUMP\n{F} Have fun!", "why": "There is text after the closing backticks, so the block does not close.", "right": f"{F}\nJUMP\n{F}\n\nHave fun!"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Make a box", "Put both lines into one code block.", L("LEFT", "RIGHT"), L(F, "LEFT", "RIGHT", F), f"{BT.capitalize()} go on a line above the code and on a line below it."),
    task("Medium", "Close the block", "The heading <strong>Tips</strong> should not be in the box. Fix the page.", L(F, "FLY", "", "## Tips"), L(F, "FLY", F, "", "## Tips"), "The closing fence goes straight under FLY."),
    task("Challenge", "Show a code block", "Can you show the backticks of a code block on the page? Try four backticks above and below these lines.", L(F, "JUMP", F), L("`" + F, F, "JUMP", F, "`" + F), "A block that opens with four backticks closes with four, so the lines of three stay on the page as text.")]},
 {"id": "name-the-language", "lesson": "name-the-language", "title": "Naming the language",
  "intro": "<p>Type a <strong>language name</strong>, such as <code>python</code> or <code>html</code>, straight after the opening backticks. Some apps use it to add <strong>code colours</strong>, which make code easier to read. The name does not show in the code. The preview in this course does not add colours.</p>",
  "terms": terms("Language name", "Code colours"),
  "steps": [f"Type {BT}.", "Straight after them, type the language name in small letters.", "Type the code on the next line.", f"Close the block with {BT}. Do not add the name here."],
  "images": [im("md-language-name", "language")],
  "example": {"title": "two lines of Python", "intro": "<p>Click <strong>Try it</strong>. Press <strong>See the HTML</strong> to find the language name.</p>",
              "code": L(f"{F}python", 'name = "Kit"', "print(name)", F),
              "explain": ["The box shows only the two lines of code.", "In the HTML, the name is <code>language-python</code>. An app can use it to choose the colours."]},
  "mistakes": [{"wrong": f"{F}\npython\nprint(5)\n{F}", "why": "The name is on the next line, so it shows as part of the code.", "right": f"{F}python\nprint(5)\n{F}"},
               {"wrong": f"{F}print(5)\n{F}", "why": "The code is beside the opening backticks, so it does not show.", "right": f"{F}python\nprint(5)\n{F}"},
               {"wrong": f"{F}python\nprint(5)\n{F}python", "why": "The name is on the closing line too, so the block does not close.", "right": f"{F}python\nprint(5)\n{F}"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Name the block", "This is Python code. Name the language.", L(F, "print(7)", F), L(f"{F}python", "print(7)", F), "The name goes straight after the opening backticks."),
    task("Medium", "Where is the code?", "The HTML code does not show. Fix the block and name the language.", L(f"{F}<b>Sale</b>", F), L(f"{F}html", "<b>Sale</b>", F), "The code moves to its own line, and the name takes its place."),
    task("Challenge", "Python, then HTML", "Put the first line in a block named <strong>python</strong> and the second line in a block named <strong>html</strong>.", L("print(3)", "", "<i>Three</i>"), L(f"{F}python", "print(3)", F, "", f"{F}html", "<i>Three</i>", F), "Close the first block before you open the second one.")]},
 {"id": "tables", "lesson": "tables", "title": "Tables",
  "intro": "<p>A <strong>table</strong> sets out facts in rows and columns. Put a <strong>pipe</strong> between the columns. The first row holds the headings, and the <strong>dash row</strong> goes straight under it. With no dash row, there is no table. Each box is a <strong>cell</strong>. You can use bold text, links and inline code in a cell.</p>",
  "terms": terms("Table", "Pipe", "Dash row", "Cell"),
  "steps": ["Leave a blank line, then type the headings with a pipe between them and at both ends.", "On the next line, type three dashes for each column, such as <code>|---|---|</code>.", "Type the other rows, one on each line.", "Leave a blank line under the table."],
  "images": [im("md-table-parts", "table"), im("md-table-mistakes", "tablefix")],
  "example": {"title": "a table with code and bold text", "intro": "<p>Click <strong>Try it</strong>. Add a third column called Used, with a cell for each row.</p>",
              "code": L("| Key | Action |", "|---|---|", "| `A` | Jump |", "| `P` | **Pause** |"),
              "explain": ["The first row holds the headings, so it is bold.", "The keys are inline code, and Pause is bold."]},
  "mistakes": [{"wrong": "| Key | Action |\n| A | Jump |", "why": "There is no dash row, so the pipes show on the page.", "right": "| Key | Action |\n|---|---|\n| A | Jump |"},
               {"wrong": "| Key | Action |\n|---|\n| A | Jump |", "why": "The dash row has one column, but there are two headings.", "right": "| Key | Action |\n|---|---|\n| A | Jump |"},
               {"wrong": "| Key | Action |\n|---|---|\n| A | Jump |\nHave fun!", "why": "There is no blank line under the table, so Have fun! becomes a row.", "right": "| Key | Action |\n|---|---|\n| A | Jump |\n\nHave fun!"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add the dash row", "Make this text into a table.", L("| Pet | Legs |", "| Bird | 2 |", "| Cat | 4 |"), L("| Pet | Legs |", "|---|---|", "| Bird | 2 |", "| Cat | 4 |"), "Two headings need two sets of dashes."),
    task("Medium", "One table, not two", "Both days should be in the table, and the last sentence should be under it. Fix the page.", L("| Day | Club |", "|---|---|", "| Monday | Art |", "", "| Friday | Chess |", "Clubs start at 3:30."), L("| Day | Club |", "|---|---|", "| Monday | Art |", "| Friday | Chess |", "", "Clubs start at 3:30."), "A blank line ends a table, so it goes after the last row."),
    task("Challenge", "A pipe in a cell", "The second row should show <strong>|</strong> under Mark. Type <code>\\</code> before the pipe that you want to show.", L("| Mark | Name |", "|---|---|", "| | | Pipe |"), L("| Mark | Name |", "|---|---|", "| \\| | Pipe |"), "The backslash tells Markdown to show the pipe, not to start a new cell.")]},
 {"id": "line-up-columns", "lesson": "line-up-columns", "title": "Lining up columns",
  "intro": "<p>To <strong>align</strong> a column, add a colon to its dashes. The colon shows the side: <code>:---</code> is left and <code>---:</code> is right. A colon at both ends, <code>:---:</code>, makes the column <strong>centred</strong>. Make columns of numbers <strong>right-aligned</strong>, so that the digits line up. You only change the dash row.</p>",
  "terms": terms("Align", "Centred", "Right-aligned"),
  "steps": ["Find the dash row, under the headings.", "Choose a side for each column: words on the left, numbers on the right.", "Add a colon at that end of the dashes, with no space.", "Press Run and check each column."],
  "images": [im("md-align", "align"), im("md-align-numbers", "numbers")],
  "example": {"title": "all three sides", "intro": "<p>Click <strong>Try it</strong>. Move the Size column to the left and press Run.</p>",
              "code": L("| Drink | Size | Price |", "|:---|:---:|---:|", "| Water | M | 80 |", "| Juice | L | 150 |"),
              "explain": ["Drink is on the left, because it holds words.", "Size is centred.", "Price is on the right, so 80 and 150 line up."]},
  "mistakes": [{"wrong": "| Name | Score |\n|---|---;|\n| Kit | 90 |", "why": "There is a ; in the dash row, so there is no table.", "right": "| Name | Score |\n|---|---:|\n| Kit | 90 |"},
               {"wrong": "| Name | Score |\n|---|--- :|\n| Kit | 90 |", "why": "There is a space before the colon, so there is no table.", "right": "| Name | Score |\n|---|---:|\n| Kit | 90 |"},
               {"wrong": "| Name | Score |\n|---|:---|\n| Kit | 90 |", "why": "The colon is on the left, so the numbers are on the left too.", "right": "| Name | Score |\n|---|---:|\n| Kit | 90 |"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Numbers on the right", "Put the <strong>Steps</strong> column on the right.", L("| Day | Steps |", "|---|---|", "| Monday | 950 |", "| Tuesday | 8200 |"), L("| Day | Steps |", "|---|---:|", "| Monday | 950 |", "| Tuesday | 8200 |"), "The colon goes at the right end of the second set of dashes."),
    task("Medium", "Swap the sides", "The words are on the right and the numbers are on the left. Swap them.", L("| City | Buses |", "|---:|:---|", "| Oakby | 12 |", "| Milton | 105 |"), L("| City | Buses |", "|:---|---:|", "| Oakby | 12 |", "| Milton | 105 |"), "You only need to change the dash row."),
    task("Challenge", "Three columns", "Add a dash row. Put Name on the left, Group in the centre and Points on the right.", L("| Name | Group | Points |", "| Zed | A | 90 |", "| Kit | B | 1100 |"), L("| Name | Group | Points |", "|:---|:---:|---:|", "| Zed | A | 90 |", "| Kit | B | 1100 |"), "Each column has its own set of dashes, so each one can have its own side.")]},
]

if __name__ == "__main__":
    save_notes(4, "Section 4 Notes: Code and Tables",
               "Detailed notes for Section 4 of Markdown Basic: inline code, code blocks, naming the language, tables and lining up columns, with diagrams, examples, common mistakes and practice tasks.", concepts)
