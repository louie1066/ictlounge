"""Builds content/markdown-course/section-4.json (Markdown Basic, Section 4 Code and Tables). Run: python3 scripts/make_md_section4.py
Pattern and helpers: scripts/make_md_section1.py and make_md_section3.py. Diagrams: make_md_diagrams.py (section_4). Notes: make_md_notes4.py
reuses T, ALT and REM. Key words, Remember boxes and the project: claude/markdown-course-plan.md, section 10.
"mark" in a key word card can be a list, to highlight several parts of the example in order (generate.py, pc_term_marks)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import img, L, count, has, typed, lacks, quiz, true_false, VALID, ONE_TITLE, save   # noqa: E402
from make_md_section3 import part   # noqa: E402

ALT = {
    "inline": "Inline code. You type: Press `Esc` to stop. The two backticks around Esc are yellow. The page shows Press Esc to stop. with Esc in a typewriter-style font on a grey background. The backticks do not show.",
    "key": "The top left corner of a keyboard. The backtick key is under Esc and to the left of 1. Below it, a backtick, which slopes down to the right, is marked right for code. An apostrophe, which is straight, is marked wrong for code.",
    "block": "A code block. You type three backticks, then JUMP, then two spaces and RUN, then # FLY, then three backticks. The first line of backticks is labelled open and the last is labelled close. The page shows the three lines in a grey box, with the spaces and the # just as you typed them.",
    "unclosed": "Two code blocks. On the left, the block has no closing backticks, so the page shows JUMP, ## Rules and Play fair. all in one grey box. On the right, the block is closed after JUMP, so the page shows JUMP in a grey box, then Rules as a heading and Play fair. as normal text.",
    "language": "Two code blocks in an app that adds colours. The first has no language name, and its code, print(\"Hi\"), is all one colour. The second starts with three backticks and the word python, and its code has print in blue and \"Hi\" in green.",
    "table": "The parts of a table. The first row, Key and Action, holds the headings. The second row, |---|---|, is the dash row. Then come the rows A, Jump and D, Duck. A pipe goes between columns. The page shows a table with Key and Action as bold headings and two rows under them. The box with Jump is labelled cell.",
    "tablefix": "Three mistakes in tables. 1, no dash row under the headings: the table stays as text with pipes. 2, a blank line inside the table: the rows under it are left out. 3, no blank line under the table: the next sentence becomes a row.",
    "align": "The three ways to line up a column. A colon before the dashes, :---, puts the text on the left. A colon at both ends, :---:, puts it in the centre. A colon after the dashes, ---:, puts it on the right.",
    "numbers": "The scores 950, 1200 and 85 in two columns. On the left side of the column, the digits do not line up. On the right side, the ones, tens and hundreds line up, so the biggest number is easy to see.",
    "game": "The plan for the game guide. At the top is the title. Then ## Controls, with a table of keys and actions. Then ## Cheat codes, with a sentence and a code block. Then ## High scores, with a table that has scores on the right. Then ## Code it, with a python code block.",
}

F = "```"
KEYS = "| Key | Action |\n|---|---|\n| A | Jump |"
PY = f'{F}python\nprint("Hi")\n{F}'
T = {
    "Inline code": {"word": "Inline code", "say": "Code inside a sentence. It shows exactly as you type it.", "eg": "Press `Esc` to stop.", "mark": "`Esc`"},
    "Backtick": {"word": "Backtick", "say": "The mark at both ends of inline code. On many keyboards, it is under Esc.", "eg": "Press `Esc` to stop.", "mark": ["`", "`"]},
    "Code block": {"word": "Code block", "say": "One or more lines of code in their own box. Spaces and new lines stay as you type them.", "eg": f"{F}\nJUMP\nRUN\n{F}", "mark": [F, "JUMP", "RUN", F]},
    "Fence": {"word": "Fence", "say": "A line of three backticks. One opens the code block and one closes it.", "eg": f"{F}\nJUMP\nRUN\n{F}", "mark": [F, F]},
    "Language name": {"word": "Language name", "say": "A word after the opening fence. It says which language the code is in.", "eg": PY, "mark": "python"},
    "Code colours": {"word": "Code colours", "say": "Colours that some apps add to make code easier to read.", "eg": PY, "mark": 'print("Hi")'},
    "Table": {"word": "Table", "say": "Facts set out in rows and columns.", "eg": KEYS, "mark": KEYS.split("\n")},
    "Pipe": {"word": "Pipe", "say": "The | mark. It goes between columns.", "eg": "| Key | Action |", "mark": ["|", "|", "|"]},
    "Dash row": {"word": "Dash row", "say": "The row under the headings. It turns the text into a table.", "eg": KEYS, "mark": "|---|---|"},
    "Cell": {"word": "Cell", "say": "One box in a table.", "eg": "| A | Jump |", "mark": "Jump"},
    "Align": {"word": "Align", "say": "To line up the text in a column: left, centre or right.", "eg": "|:---|:---:|---:|", "mark": "|:---|:---:|---:|"},
    "Centred": {"word": "Centred", "say": "In the middle of the column. Put a colon at both ends of the dashes.", "eg": "|---|:---:|", "mark": ":---:"},
    "Right-aligned": {"word": "Right-aligned", "say": "Lined up on the right, which is good for numbers. Put a colon after the dashes.", "eg": "|---|---:|", "mark": "---:"},
}

REM = {
    1: ["Put one backtick at both ends.", "Marks such as <code>**</code> do nothing inside code.", "A backtick is not the same as an apostrophe."],
    2: ["Put three backticks on their own line above and below the code.", "If you forget to close the block, the rest of the page shows as code."],
    3: ["Type the language name straight after the opening backticks, in small letters.", "The name does not show in the code.", "Not every app adds colours."],
    4: ["Put the dash row straight under the headings.", "Give every row the same number of cells.", "Leave a blank line above and below the table."],
    5: ["The colon shows the side: <code>:---</code> left, <code>---:</code> right, <code>:---:</code> centre.", "Line up numbers on the right."],
    6: ["Use a table for facts and a code block for code.", "If a table does not appear, check the dash row first."],
}

PREDICT = "Predict what this page shows. Choose your answer, then run it to check."
INLINE = ":not(pre) > code"   # code in a sentence, not a code block
END = r"[ \t]*(?:\n|$)"
FENCE = r" {0,3}(?:`{3,}|~{3,})"


def block(least, lang=""):
    """A pattern for a closed code block with at least this many lines."""
    return FENCE + r"[ \t]*" + (lang or r"[^`\n]*") + r"[ \t]*\n(?:(?!" + FENCE + r").*\n){" + str(least) + ",}" + FENCE + END


lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "code-in-a-sentence", "title": "Code in a Sentence",
 "summary": "Use backticks to show a key, a command or a piece of code exactly as you type it.",
 "steps": [
  {"type": "learn", "title": "Show it as typed",
   "html": "<p>Sometimes a sentence needs a key to press, a file name or a small piece of code. <strong>Inline code</strong> makes it stand out from the other words.</p><!--term-->"
           "<p>Put a <strong>backtick</strong> at both ends. The backticks do not show on the page.</p><!--term-->"
           "<p>Markdown does not read marks inside code. So you can use code to show people a mark, such as <code>**</code>.</p>",
   "terms": [T["Inline code"], T["Backtick"]],
   "image": img("md-inline-code", ALT["inline"]),
   "code": L("# Game Keys", "", "Press `Esc` to stop.", "", "Type `**bold**` for bold."),
   "after": "<ul><li>Try it. Code has its own font and a grey background. The stars stay on the page.</li><li>Take out the backticks around <code>**bold**</code> and press Run. Now the stars make bold text.</li></ul>",
   "cheat": [{"code": "Press `Esc` to stop.", "say": "Code in a sentence: one backtick at both ends."}]},
  quiz("Which one shows Esc as code?", ["`Esc`", "'Esc'", "**Esc**", "(Esc)"], 1, "Code has a backtick at both ends. The other marks are apostrophes, stars and round brackets."),
  {"type": "learn", "title": "Backtick or apostrophe?",
   "html": "<p>A backtick looks like an apostrophe, but it is a different key. An apostrophe does not make code.</p>"
           "<ul><li>On many keyboards, the backtick is under <strong>Esc</strong>, next to 1.</li><li>On a phone, look on the symbols keyboard, or hold down the apostrophe key.</li></ul>"
           "<p>If you forget one of the two backticks, the other one shows on the page.</p>",
   "image": img("md-backtick-key", ALT["key"]),
   "code": L("Press 'Tab' for the map.", "", "Press `Enter to start."),
   "after": "<ul><li>Try it. The first line has apostrophes, so <strong>Tab</strong> is normal text. The second line has only one backtick.</li><li>Fix both lines and press Run.</li></ul>",
   "cheat": [{"code": "`Tab` not 'Tab'", "say": "Use backticks, not apostrophes."}],
   "remember": REM[1]},
  quiz(PREDICT, ["*hi* as code, with its stars showing", "hi as code, in italic text", "hi in italic text, with no code", "`*hi*` with its backticks showing"], 2, "Marks do nothing inside code, so the stars stay on the page.", predict=True, code=L("Type `*hi*` to begin.")),
  {"type": "fill", "ask": "Complete the sentence so that Space shows as code.",
   "code": L("Press [[`]]Space[[`]] to jump."),
   "extra": ["'", "*", "\""],
   "explain": "One backtick goes before Space and one goes after it."},
  true_false("You can use ** inside backticks to make code bold.", False, "Marks do nothing inside code. The stars would show on the page."),
  {"type": "code", "title": "Spot the bug: keys that are not code",
   "html": "<p><strong>Tab</strong> and <strong>Enter</strong> should both show as code. Press Run to see what is wrong, then fix both lines.</p>",
   "starter": L("# Robot Race", "", "Press 'Tab' for the map.", "", "Press `Enter to start."),
   "hint": "On line 3, change both apostrophes to backticks. On line 5, add a backtick straight after Enter.",
   "checks": [count(INLINE, "Tab shows as code", "Put a backtick at both ends of Tab, in place of the apostrophes.", text="Tab"),
              count(INLINE, "Enter shows as code", "Put a backtick straight after Enter.", text="Enter"),
              has("p", "to start.", "The words to start. are not code", "Put the second backtick straight after Enter, not at the end of the line."),
              count(INLINE, "Only the two keys are code", "Put backticks around Tab and Enter only.", 2, 2), VALID],
   "solution": L("# Robot Race", "", "Press `Tab` for the map.", "", "Press `Enter` to start.")},
  {"type": "code", "title": "Your turn: my shortcuts",
   "html": "<p>Finish this page:</p><ul><li>Write two sentences about keys that save you time. You can use Ctrl+C (copy) and Ctrl+V (paste), or your own.</li><li>Show the keys as code in both sentences.</li><li>Leave a blank line between the sentences.</li></ul>",
   "starter": L("# My Shortcuts", ""),
   "hint": "For example: Press `Ctrl+C` to copy. Then leave a blank line and write the next sentence.",
   "checks": [ONE_TITLE, count("p", "Has two sentences with a blank line between them", "Write two sentences and leave a blank line between them.", 2),
              count("p:has(> code)", "Both sentences have code", "Put a backtick at both ends of the keys in each sentence.", 2), VALID],
   "solution": L("# My Shortcuts", "", "Press `Ctrl+C` to copy.", "", "Press `Ctrl+V` to paste.")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "code-blocks", "title": "Code Blocks",
 "summary": "Put lines of code in a box of their own, and learn what happens when you forget to close it.",
 "steps": [
  {"type": "learn", "title": "A box for code",
   "html": "<p>For more than a few words of code, use a <strong>code block</strong>. It keeps every space and every new line.</p><!--term-->"
           "<p>Type three backticks on a line of their own above the code, and three more below it. Each of these lines is called a <strong>fence</strong>.</p><!--term-->"
           "<p>Markdown does not read marks inside the block, so a <code>#</code> stays a <code>#</code>.</p>",
   "terms": [T["Code block"], T["Fence"]],
   "image": img("md-code-block", ALT["block"]),
   "code": L("# Cheat Codes", "", F, "JUMP", "  RUN", "# FLY", F),
   "after": "<ul><li>Try it. The two spaces before <code>RUN</code> stay, and <code># FLY</code> is not a heading.</li><li>Add another code on a new line inside the block and press Run.</li></ul>",
   "cheat": [{"code": f"{F}\nJUMP\nRUN\n{F}", "say": "A code block: three backticks above and below."}]},
  quiz("Which line closes a code block?", [F, "'''", "---", "``"], 2, "The closing line has three backticks, just like the opening line. Two are not enough."),
  {"type": "learn", "title": "Close the block",
   "html": "<p>If you forget the closing fence, Markdown thinks that <strong>everything</strong> after it is code. Headings and paragraphs all go into the box.</p>"
           "<p>The closing fence needs its own line. Do not type anything after it.</p>",
   "image": img("md-open-block", ALT["unclosed"]),
   "code": L(F, "JUMP", "", "## Rules", "", "Play fair."),
   "after": "<ul><li>Try it. The heading and the sentence are in the box too.</li><li>Type three backticks on a new line under <code>JUMP</code> and press Run.</li></ul>",
   "cheat": [{"code": F, "say": "Close the block, or the rest of the page is code."}],
   "remember": REM[2]},
  quiz(PREDICT, ["**GO** in a box, with its stars showing", "GO in a box, in bold text", "GO in bold text, with no box", "The backticks and **GO** as normal text"], 0, "A code block shows its text as you type it, so the stars stay.", predict=True, code=L(F, "**GO**", F)),
  {"type": "fill", "ask": "Complete the code block.",
   "code": L(f"[[{F}]]", "UP UP DOWN", f"[[{F}]]"),
   "extra": ["'''", "---", "``"],
   "explain": "A line of three backticks opens the block, and the same line closes it."},
  true_false("In a code block, each line you type stays on its own line.", True, "A code block keeps every new line and every space. In a normal paragraph, you need a line break."),
  {"type": "code", "title": "Spot the bug: two broken blocks",
   "html": "<p>This page should have <strong>two</strong> code blocks, then a section called Rules. Press Run to see what is wrong, then fix it.</p>",
   "starter": L("# Secret Codes", "", "'''", "STAR", "MOON", "'''", "", F, "COMET", "", "## Rules", "", "Play fair."),
   "hint": "Lines 3 and 6 have the wrong marks. The second block needs three backticks on a line of their own under COMET.",
   "checks": [count("pre", "STAR is in a code block", "Change both lines of quote marks to three backticks.", text="STAR"),
              count("pre", "COMET is in a code block", "Keep the three backticks above COMET.", text="COMET"),
              count("pre", "Has two code blocks", "Close the first block before you open the second one.", 2, 2),
              has("h2", "Rules", "Rules is a heading", "Type three backticks on a new line under COMET."), VALID],
   "solution": L("# Secret Codes", "", F, "STAR", "MOON", F, "", F, "COMET", F, "", "## Rules", "", "Play fair.")},
  {"type": "code", "title": "Your turn: draw with letters",
   "html": "<p>Code blocks keep every space, so you can draw with letters and symbols. Finish this page:</p><ul><li>Add a code block.</li><li>Inside it, draw something small, such as a house or a robot. Use at least <strong>three</strong> lines.</li><li>Under the block, write one sentence about your drawing.</li></ul>",
   "starter": L("# My Drawing", ""),
   "hint": "Open the block with three backticks. Draw on the next lines, then close the block with three more. Leave a blank line and write your sentence.",
   "checks": [ONE_TITLE, count("pre", "Has a code block", "Type three backticks on a line of their own above and below your drawing."),
              typed("^" + block(3), "The block has at least three lines and is closed", "Draw on three lines or more, then type three backticks on a line of their own."),
              count("pre ~ p", "Has a sentence under the block", "Leave a blank line under the closing backticks, then write a sentence."), VALID],
   "solution": L("# My Drawing", "", F, "   /\\", "  /__\\", "  |__|", F, "", "This is my tiny house.")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "name-the-language", "title": "Name the Language",
 "summary": "Tell the app which language your code is in, so that it can add colours.",
 "steps": [
  {"type": "learn", "title": "One word after the backticks",
   "html": "<p>Python and HTML are two languages for writing code. You can tell the app which one you used. Type the <strong>language name</strong> straight after the opening fence.</p><!--term-->"
           "<p>Some apps, such as GitHub, use the name to add <strong>code colours</strong>.</p><!--term-->"
           "<p>The preview in this course does not add colours. The picture shows what you see in an app that does.</p>",
   "terms": [T["Language name"], T["Code colours"]],
   "image": img("md-language-name", ALT["language"]),
   "code": L(f"{F}python", 'print("Hi")', F),
   "after": "<ul><li>Try it. The word <code>python</code> does not show in the box.</li><li>Change the name to <code>html</code> and the code to <code>&lt;h1&gt;Zoo&lt;/h1&gt;</code>, then press Run.</li></ul>",
   "cheat": [{"code": f'{F}python\nprint("Hi")\n{F}', "say": "The language name goes after the opening backticks."}]},
  quiz("Which line opens a block of Python code?", [f"{F}python", f"python{F}", "'''python", f"{F}, python"], 3, "The three backticks come first. The name follows straight after them, with no other marks."),
  {"type": "learn", "title": "The right line for the name",
   "html": "<p>Two mistakes are easy to make:</p><ul><li>If the name is on the <strong>next</strong> line, it shows as part of the code.</li><li>If the code is on the <strong>same</strong> line as the backticks, it does not show at all.</li></ul>"
           "<p>Only the language name goes beside the opening backticks. The code starts on the next line.</p>",
   "code": L(F, "html", "<h1>Zoo</h1>", F, "", f'{F}print("Hi")', F),
   "after": "<ul><li>Try it. The word <code>html</code> is in the first box, and the second box is empty.</li><li>Fix both blocks. Give the second one the name <code>python</code>, then press Run.</li></ul>",
   "cheat": [{"code": f"{F}html\n<h1>Zoo</h1>\n{F}", "say": "Name on the first line, code on the next."}],
   "remember": REM[3]},
  quiz(PREDICT, ["<b>Hi</b> in a box, with its tags showing", "Hi in a box, in bold text", "The word html, then Hi in bold text", "An empty box"], 1, "Code shows as you type it, so the HTML tags stay on the page. The language name does not show.", predict=True, code=L(f"{F}html", "<b>Hi</b>", F)),
  {"type": "fill", "ask": "Complete the block of HTML code.",
   "code": L(f"{F}[[html]]", "<p>I like cats.</p>", f"[[{F}]]"),
   "extra": ["python", "'''", "code"],
   "explain": "The code has HTML tags, so the name is html. Three backticks close the block."},
  true_false("Every app adds colours to your code.", False, "Some apps add colours and some do not. The code still shows in a box, so the name does no harm."),
  {"type": "code", "title": "Spot the bug: names and code mixed up",
   "html": "<p>The first block should be named <code>python</code>. The second block should be named <code>html</code> and show its code. Fix both blocks.</p>",
   "starter": L("# My Code", "", F, "python", 'print("Hi")', F, "", f"{F}<h1>Zoo</h1>", F),
   "hint": "Move python up, so that it is straight after the first three backticks. In the second block, move the code to a new line and type html in its place.",
   "checks": [count('pre > code[class="language-python" i]', "The first block is named python", "Type <code>python</code> straight after the opening backticks.", text="print"),
              lacks(r"^python\s*$", "The word python is not part of the code", "Delete the line that says only <code>python</code>."),
              count('pre > code[class="language-html" i]', "The second block is named html and shows its code", "Type <code>html</code> after the backticks, and put the code on the next line.", text="Zoo"), VALID],
   "solution": L("# My Code", "", f"{F}python", 'print("Hi")', F, "", f"{F}html", "<h1>Zoo</h1>", F)},
  {"type": "code", "title": "Your turn: two languages",
   "html": "<p>This page has one line of Python and one line of HTML. Put each line in its own code block, and name the language of each block.</p><p>The Python line starts with <code>print</code>. The HTML line has tags.</p>",
   "starter": L("# Two Languages", "", 'print("Go!")', "", "<h2>Go!</h2>"),
   "hint": "Above the first line of code, type three backticks and python. Below it, type three backticks. Do the same for the other line, with the name html.",
   "checks": [ONE_TITLE, count('pre > code[class="language-python" i]', "The Python line is in a block named python", "Open the block with three backticks and <code>python</code>.", text='print("Go!")'),
              count('pre > code[class="language-html" i]', "The HTML line is in a block named html", "Open the block with three backticks and <code>html</code>.", text="<h2>Go!</h2>"),
              count("pre", "Has two code blocks", "Close the first block before you open the second one.", 2, 2), VALID],
   "solution": L("# Two Languages", "", f"{F}python", 'print("Go!")', F, "", f"{F}html", "<h2>Go!</h2>", F)},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "tables", "title": "Tables",
 "summary": "Set out facts in rows and columns with pipes and a row of dashes.",
 "steps": [
  {"type": "learn", "title": "Pipes and dashes",
   "html": "<p>A <strong>table</strong> makes facts easy to find.</p><!--term--><p>Type each row on its own line. Put a <strong>pipe</strong> between the columns, and one at each end.</p><!--term-->"
           "<p>The first row holds the headings. Straight under it comes the <strong>dash row</strong>, with three dashes for each column.</p><!--term--><p>Each box in the table is a <strong>cell</strong>.</p><!--term-->",
   "terms": [T["Table"], T["Pipe"], T["Dash row"], T["Cell"]],
   "image": img("md-table-parts", ALT["table"]),
   "code": L("# Controls", "", "| Key | Action |", "|---|---|", "| A | Jump |", "| D | Duck |"),
   "after": "<ul><li>Try it. The headings are bold, and the dashes do not show.</li><li>Add a row for the key <code>S</code> with the action <code>Slide</code>, then press Run.</li></ul>",
   "cheat": [{"code": "| Key | Action |\n|---|---|\n| A | Jump |", "say": "A table: headings, dash row, then the other rows."}]},
  quiz("Which row goes straight under the headings of a table with two columns?", ["|---|---|", "|---|", "|===|===|", "| | |"], 0, "The dash row has three dashes for each column. Two columns need two sets of dashes."),
  {"type": "learn", "title": "When a table goes wrong",
   "html": "<p>Check three things:</p><ul><li>Is the <strong>dash row</strong> straight under the headings?</li><li>Is there a <strong>blank line</strong> inside the table? If so, delete it.</li><li>Is there a blank line <strong>above and below</strong> the table? Without one below, the next sentence becomes a row. Without one above, some apps do not show the table.</li></ul>"
           "<p>The pipes do not have to line up neatly. The table looks the same on the page.</p>",
   "image": img("md-table-mistakes", ALT["tablefix"]),
   "code": L("| Pet | Food |", "| Cat | Fish |", "", "| Day | Club |", "|---|---|", "| Monday | Chess |", "Bring a snack."),
   "after": "<ul><li>Try it. The first table shows its pipes. In the second one, the last sentence is a row.</li><li>Read the yellow box, then fix both and press Run.</li></ul>",
   "cheat": [{"code": "|---|---|", "say": "One set of dashes for each column."}],
   "remember": REM[4]},
  quiz(PREDICT, ["A table with two headings and one row under them", "A table with two headings and two rows under them", "Three lines of text with their pipes showing", "A table with one heading and three rows under it"], 3, "Pet and Food are the headings. The dash row does not show, so there is one more row: Dog and Meat.", predict=True, code=L("| Pet | Food |", "|---|---|", "| Dog | Meat |")),
  {"type": "fill", "ask": "Complete the table.",
   "code": L("| Day | Club |", "[[|---|---|]]", "| Monday [[|]] Chess |"),
   "extra": ["|---|", "/", "***"],
   "explain": "The dash row has one set of dashes for each of the two columns. A pipe goes between the cells."},
  true_false("The pipes must line up neatly, or the table does not work.", False, "Neat pipes are easier for you to read, but the table looks the same on the page."),
  {"type": "code", "title": "Spot the bug: two broken tables",
   "html": "<p>This page should have <strong>two</strong> tables: bus times and prices. Press Run to see what is wrong, then fix both.</p>",
   "starter": L("# Town Bus", "", "| Bus | Time |", "| 12 | 8:05 |", "| 14 | 8:20 |", "", "| Day | Price |", "|---|---|", "", "| Saturday | £1 |"),
   "hint": "The first table needs a dash row under Bus and Time. The second table has a blank line that should not be there.",
   "checks": [count("table", "Has two tables", "Add the row <code>|---|---|</code> under Bus and Time.", 2, 2), has("th", "Bus", "Bus is a heading in a table", "Put the dash row straight under Bus and Time."),
              has("td", "14", "Both buses are in the table", "Keep the rows for bus 12 and bus 14."),
              has("td", "£1", "The price is in the table", "Delete the blank line above Saturday."), VALID],
   "solution": L("# Town Bus", "", "| Bus | Time |", "|---|---|", "| 12 | 8:05 |", "| 14 | 8:20 |", "", "| Day | Price |", "|---|---|", "| Saturday | £1 |")},
  {"type": "code", "title": "Your turn: my week",
   "html": "<p>Make a table of your week:</p><ul><li>Use the headings <strong>Day</strong> and <strong>Plan</strong>.</li><li>Under them, add at least <strong>three</strong> rows.</li><li>Put something in every cell.</li></ul>",
   "starter": L("# My Week", ""),
   "hint": "Start with | Day | Plan | and put |---|---| on the next line. Then add a row such as | Monday | Swimming |",
   "checks": [ONE_TITLE, has("th", "Day", "Has the heading Day", "Make the first row <code>| Day | Plan |</code>, with a dash row under it."), has("th", "Plan", "Has the heading Plan", "Make the first row <code>| Day | Plan |</code>, with a dash row under it."),
              count("tbody tr", "Has at least three rows under the headings", "Add more rows, such as <code>| Monday | Swimming |</code>.", 3),
              count("td:empty", "Every cell has something in it", "Fill in the empty cells.", 0, 0), VALID],
   "solution": L("# My Week", "", "| Day | Plan |", "|---|---|", "| Monday | Swimming |", "| Wednesday | Art club |", "| Saturday | See Gran |")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "line-up-columns", "title": "Line Up Columns",
 "summary": "Use a colon in the dash row to put a column on the left, in the centre or on the right.",
 "steps": [
  {"type": "learn", "title": "Add a colon",
   "html": "<p>To <strong>align</strong> a column, add a colon to its dashes. You only change the dash row.</p><!--term-->"
           "<ul><li><code>:---</code> puts the text on the left.</li><li><code>:---:</code> puts it in the centre.</li><li><code>---:</code> puts it on the right.</li></ul><!--term--><!--term-->"
           "<p>With no colon, the app chooses. In this course, headings are then in the centre and the other cells are on the left.</p>",
   "terms": [T["Align"], T["Centred"], T["Right-aligned"]],
   "image": img("md-align", ALT["align"]),
   "code": L("| Player | Lives | Score |", "|:---|:---:|---:|", "| Zed | 3 | 950 |", "| Kit | 1 | 1200 |"),
   "after": "<ul><li>Try it. Look at where the text sits in each column.</li><li>Change <code>:---:</code> to <code>---:</code> and press Run. The Lives column moves to the right.</li></ul>",
   "cheat": [{"code": "|:---|:---:|---:|", "say": "Left, centre, right."}]},
  quiz("Which dashes put a column on the right?", ["---:", ":---", ":---:", "---"], 2, "The colon is on the right, so the text goes to the right."),
  {"type": "learn", "title": "Choose the best side",
   "html": "<p>Numbers are easiest to compare on the <strong>right</strong>, because the ones, tens and hundreds line up. Words are easiest to read on the left.</p>"
           "<p>Put the colon only at the <strong>end</strong> of the dashes, with no space. If the dash row has a mistake, such as <code>---;</code>, you get no table.</p>",
   "image": img("md-align-numbers", ALT["numbers"]),
   "code": L("| Game | Points |", "|:---|---|", "| Chess | 85 |", "| Darts | 1200 |"),
   "after": "<ul><li>Try it. The points are on the left, so they are hard to compare.</li><li>Put the Points column on the right and press Run.</li></ul>",
   "cheat": [{"code": "|:---|---:|", "say": "Words on the left, numbers on the right."}],
   "remember": REM[5]},
  quiz(PREDICT, ["Only the Lives column is centred", "Only the Name column is centred", "Both columns are on the right", "Only the Lives column is on the right"], 1, "The second set of dashes has a colon at both ends, so the second column is centred.", predict=True, code=L("| Name | Lives |", "|:---|:---:|", "| Kit | 3 |")),
  {"type": "fill", "ask": "Put Item on the left and Price on the right.",
   "code": L("| Item | Price |", "|[[:---]]|[[---:]]|", "| Pen | 40 |", "| Bag | 1500 |"),
   "extra": [":---:", "---;", "::"],
   "explain": "The colon is on the side where you want the text."},
  true_false("Lining up numbers on the right makes them easier to compare.", True, "The ones, tens and hundreds are under each other, so you can see which number is bigger."),
  {"type": "code", "title": "Spot the bug: colons",
   "html": "<p>Fix both tables:</p><ul><li>In the first table, the <strong>Price</strong> column should be on the right.</li><li>In the second table, the <strong>Wins</strong> column should be in the centre.</li></ul>",
   "starter": L("# School Fair", "", "| Snack | Price |", "|---|---;|", "| Apple | 40 |", "| Cake | 120 |", "", "| Team | Wins |", "|---|-:-|", "| Red | 3 |"),
   "hint": "On line 4, one mark is not a colon. On line 9, the colon is in the middle. For the centre, put a colon at both ends of the dashes.",
   "checks": [count('th[style*="right"]', "The Price column is on the right", "Write <code>---:</code> in the dash row under Price.", text="Price"),
              count('th[style*="center"]', "The Wins column is in the centre", "Write <code>:---:</code> in the dash row under Wins.", text="Wins"),
              has("td", "120", "Both snacks are still there", "Keep the rows for Apple and Cake."), VALID],
   "solution": L("# School Fair", "", "| Snack | Price |", "|---|---:|", "| Apple | 40 |", "| Cake | 120 |", "", "| Team | Wins |", "|---|:---:|", "| Red | 3 |")},
  {"type": "code", "title": "Your turn: match results",
   "html": "<p>Finish this table:</p><ul><li>Put <strong>Team</strong> on the left, <strong>Day</strong> in the centre and <strong>Goals</strong> on the right.</li><li>Add one more team, with a day and a number of goals.</li></ul>",
   "starter": L("# Match Results", "", "| Team | Day | Goals |", "|---|---|---|", "| Foxes | Monday | 9 |", "| Bears | Friday | 12 |"),
   "hint": "Change only the dash row to line up the columns. Then add a row at the bottom, such as | Owls | Sunday | 7 |",
   "checks": [ONE_TITLE, count('th[style*="left"]', "Team is on the left", "Write <code>:---</code> under Team.", text="Team"), count('th[style*="center"]', "Day is in the centre", "Write <code>:---:</code> under Day.", text="Day"),
              count('th[style*="right"]', "Goals is on the right", "Write <code>---:</code> under Goals.", text="Goals"),
              count("tbody tr", "Has at least three teams", "Add a row for one more team.", 3), count("td:empty", "Every cell has something in it", "Fill in the empty cells.", 0, 0), VALID],
   "solution": L("# Match Results", "", "| Team | Day | Goals |", "|:---|:---:|---:|", "| Foxes | Monday | 9 |", "| Bears | Friday | 12 |", "| Owls | Sunday | 7 |")},
 ]})

# ---------- Lesson 6 ----------
ROW = r"[ \t]*\|?[^|\n]*[^|\s][^|\n]*\|[^|\n]*[^|\s].*(?:\n|$)"
KEYROW = r"[ \t]*\|?[ \t]*`+[^`\n]+`+[^|\n]*\|[^|\n]*[^|\s].*(?:\n|$)"
DASHES = r"[ \t]*\|?[ \t]*:?-+:?[ \t]*\|[ \t]*:?-+:?[ \t]*\|?[ \t]*\n"


def heads(a, b):
    return r"[ \t]*\|?[ \t]*" + a + r"[ \t]*\|[ \t]*" + b + r"[ \t]*\|?[ \t]*\n"


lessons.append({"id": "section-4-quiz-and-project", "title": "Quiz and Project: Game Guide",
 "summary": "Check what you know about code and tables, then write a guide to a game.",
 "steps": [
  quiz("Which one shows Tab as code in a sentence?", ["Press `Tab` now.", "Press 'Tab' now.", "Press `Tab now.", "Press (Tab) now."], 1, "Code in a sentence has a backtick at both ends."),
  quiz("Everything after your code block is in the grey box. What is wrong?", ["The block has no closing fence", "The block has no language name", "The code has too many lines", "There is no blank line above the block"], 3, "Type three backticks on a line of their own where the code ends."),
  quiz("Where does the language name go?", ["Straight after the opening backticks", "On the line under the opening backticks", "Straight after the closing backticks", "On the line above the opening backticks"], 0, "The name goes on the same line as the opening backticks, such as ```python"),
  quiz("Your table shows as text with its pipes. What do you check first?", ["The dash row under the headings", "The number of rows in the table", "The spaces between the words", "The spelling of the headings"], 2, "With no dash row straight under the headings, Markdown does not make a table."),
  quiz("Which dash row puts the second column on the right?", ["|---|---:|", "|---:|---|", "|---|:---|", "|---|:---:|"], 1, "The second set of dashes has its colon on the right."),
  true_false("Stars inside a code block make the text bold.", False, "Marks do nothing inside code. The stars show on the page."),
  {"type": "learn", "title": "Plan your game guide",
   "html": "<p>Your project is a <strong>guide to a game</strong>. The game can be real or made up. The guide needs two tables and two code blocks.</p>"
           "<p>The last section has one line of Python. You do not need to know Python: just copy the line.</p>"
           "<p><strong>Stay safe:</strong> use made-up player names, not real full names.</p>",
   "image": img("md-game-plan", ALT["game"]),
   "remember": REM[6]},
  {"type": "code", "title": "Project: Game guide", "project": True,
   "html": "<p>Write the guide. Do one job at a time, and press Run after each one.</p>"
           "<ol><li>Make the name of your game part of the title. Add four sections, in this order: <strong>Controls</strong>, <strong>Cheat codes</strong>, <strong>High scores</strong> and <strong>Code it</strong>.</li>"
           "<li>In Controls, make a table with the headings <strong>Key</strong> and <strong>Action</strong>. Add at least <strong>three</strong> rows under them.</li>"
           "<li>Show each key in that table as code, such as <code>`Space`</code>.</li>"
           "<li>In Cheat codes, write a sentence with one code in backticks. Under it, add a code block with at least <strong>two</strong> codes, each on its own line.</li>"
           "<li>In High scores, make a table with the headings <strong>Player</strong> and <strong>Score</strong>, and at least <strong>two</strong> players. Put the scores on the right.</li>"
           "<li>In Code it, add a code block named <code>python</code> that holds this line: <code>print(\"Game over\")</code></li></ol>",
   "starter": L("Name of my game"),
   "hint": "Copy the shape of a table: | Key | Action | then |---|---| then | `A` | Jump |. For scores on the right, the dash row is |---|---:|. Open the last block with three backticks and python.",
   "checks": [ONE_TITLE | {"label": "Job 1: Has one title"},
              lacks("name of my game", "Job 1: The title has the name of your game", "Change <code>Name of my game</code> to a title such as <code># Star Jump Guide</code>.")]
             + [has("h2", s, f"Job 1: Has a section called {s}", f"Add the line <code>## {s}</code>.") for s in ("Controls", "Cheat codes", "High scores", "Code it")]
             + [typed(part("Controls", heads("Key", "Action") + DASHES + ROW * 3), "Job 2: Controls has a Key and Action table with at least three rows", "Under <code>## Controls</code>, write <code>| Key | Action |</code>, then <code>|---|---|</code>, then three rows."),
                typed(part("Controls", heads("Key", "Action") + DASHES + KEYROW * 3), "Job 3: The keys in the table are code", "Put a backtick at both ends of each key, like <code>| `A` | Jump |</code>."),
                typed(part("Cheat codes", r"(?!" + FENCE + r")(?:.*[^`\n])?`[^`\n]+`(?!`)"), "Job 4: A sentence in Cheat codes has code in it", "Write a sentence such as <code>Type `BIGJUMP` to jump higher.</code>"),
                typed(part("Cheat codes", block(2)), "Job 4: Cheat codes has a code block with at least two lines", "Type three backticks on a line of their own above and below your codes."),
                typed(part("High scores", heads("Player", "Score") + DASHES + ROW * 2), "Job 5: High scores has a Player and Score table with at least two players", "Under <code>## High scores</code>, write <code>| Player | Score |</code>, then the dash row, then two rows."),
                count('th[style*="right"]', "Job 5: The scores are on the right", "In the dash row, write <code>---:</code> under Score.", text="Score"),
                count('h2 ~ pre > code[class="language-python" i]', "Job 6: Has a code block named python with the line print(\"Game over\")", "Open the block with three backticks and <code>python</code>, then copy the line exactly.", text='print("Game over")'),
                typed(part("Code it", FENCE + r"[ \t]*python"), "Job 6: The python block is in Code it", "Put the block under <code>## Code it</code>."), VALID],
   "solution": L("# Star Jump Guide", "", "## Controls", "", "| Key | Action |", "|---|---|", "| `A` | Move left |", "| `D` | Move right |", "| `Space` | Jump |", "",
                 "## Cheat codes", "", "Type `BIGJUMP` to jump higher.", "", F, "BIGJUMP", "MOONWALK", F, "",
                 "## High scores", "", "| Player | Score |", "|:---|---:|", "| Zed | 950 |", "| Kit | 1200 |", "", "## Code it", "", f"{F}python", 'print("Game over")', F)},
 ]})
if __name__ == "__main__":
    save(4, lessons)
