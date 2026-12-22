"""Builds content/markdown-course/section-1.json (Markdown Basic, Section 1 Meet Markdown). Run: python3 scripts/make_md_section1.py
Diagrams come from scripts/make_md_diagrams.py (section_1). Notes: scripts/make_md_notes1.py reuses T, ALT, REM and the helpers here.

Later sections: from make_md_section1 import img, L, count, has, typed, lacks, VALID, save.
Quiz options list the right answer first; "pos" (0 = A) sets the letter it is shown at. ask, options, explain, hint and label are plain text;
html, after and fail may hold <code>. Key words, Remember boxes and the project: claude/markdown-course-plan.md, section 7."""
import json
from pathlib import Path

MC = Path(__file__).resolve().parent.parent / "content" / "markdown-course"
VALID = {"type": "valid", "label": "Has no mistakes for Check your Markdown to point out",
         "fail": "Check your Markdown found a mark that did not work. Read the yellow box to fix it."}


def img(name, alt):
    return {"src": f"markdown-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


def count(selector, label, fail, least=1, most=None, text=None):
    """The finished page has this many of an element (CSS selector); text: words it must contain."""
    c = {"type": "count", "selector": selector, "min": least, "label": label, "fail": fail}
    if most is not None:
        c["max"] = most
    if text:
        c["text"] = text
    return c


def has(selector, text, label, fail):
    return {"type": "has", "selector": selector, "text": text, "label": label, "fail": fail}


def typed(pattern, label, fail, flags="im"):
    return {"type": "code_has", "pattern": pattern, "flags": flags, "label": label, "fail": fail}


def lacks(pattern, label, fail, flags="im"):
    return {"type": "code_lacks", "pattern": pattern, "flags": flags, "label": label, "fail": fail}


def quiz(ask, options, pos, explain, **more):
    q = {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **more}
    if len(options) == 4:
        q["pos"] = pos
    return q


def true_false(ask, right, explain):
    return {"type": "quiz", "ask": ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain}


GAP = "\u00a0" * 14   # the empty line in the Blank line card, wide enough to see its highlight

ALT = {
    "page": "How Markdown works, in three steps. 1, you type plain text with small marks: # My Page, an empty line, then I like cats. 2, Markdown reads the marks. 3, the finished page shows My Page as a big heading with I like cats. under it. The # is not on the page.",
    "levels": "The six heading levels. One # makes level 1, the biggest heading. Two make level 2, three make level 3, four make level 4, five make level 5 and six make level 6, the smallest. More # signs make a smaller heading.",
    "space": "The space after the #. On the left, # then a space then My Page makes a big heading. On the right, #My Page with no space stays as plain text, and the # shows on the page.",
    "outline": "Headings in order, like folders inside folders. The title is # My Page. Inside it are two sections, ## My hobbies and ## My pets. Inside My hobbies are two sub-sections, ### Football and ### Drawing.",
    "skip": "Two heading plans for a page about a town. The wrong one jumps from # My Town straight to #### Shops. The right one goes down one level at a time: # My Town, ## Shops, ### Bakery.",
    "blank": "Two ways to type two sentences. On the left, I like cats. and I like dogs. have an empty line between them, so the page shows two paragraphs. On the right, Enter was pressed only once, so the page shows both sentences on one line, as one paragraph.",
    "break": "A backslash at the end of a line. 12 Sun Lane has a backslash at the end and Oakby is on the next line. The page shows 12 Sun Lane and Oakby on two lines, close together, in the same paragraph. The backslash is not on the page.",
    "spaces": "Two ways to make the same line break. The first line ends with a backslash, which you can see. The second line ends with two spaces, shown here as orange dots, which you cannot normally see. Both make the same page: 12 Sun Lane, then Oakby on a new line.",
    "plan": "The plan for the All about me page. At the top, # for the title. Then ## About me with two paragraphs, ## My hobbies with a ### sub-section inside it, and ## My favourite places with an address on three lines.",
}

T = {
    "Markdown": {"word": "Markdown", "say": "A simple way to format text by typing small marks.", "eg": "# My Page", "mark": "#"},
    "Plain text": {"word": "Plain text", "say": "Letters, numbers and symbols only, with no colours or sizes saved in the file.", "eg": "# My Page", "mark": "# My Page"},
    "Mark": {"word": "Mark", "say": "A symbol that tells Markdown how to format the text.", "eg": "# My Page", "mark": "#"},
    "Preview": {"word": "Preview", "say": "Shows how your Markdown looks as a finished page.", "eg": "Press Run to see it"},
    ".md file": {"word": ".md file", "say": "A file of Markdown. The name ends in .md.", "eg": "notes.md", "mark": ".md"},
    "Heading": {"word": "Heading", "say": "A line that names the part below it. It starts with # and a space.", "eg": "# My Page", "mark": "# "},
    "Heading level": {"word": "Heading level", "say": "How important a heading is. Level 1 has one #. Level 6 has six.", "eg": "## My hobbies", "mark": "##"},
    "Title": {"word": "Title", "say": "The main heading of the page. Use one #, only once.", "eg": "# My Page", "mark": "# My Page"},
    "Sub-section": {"word": "Sub-section", "say": "A smaller part inside a section. Use three #.", "eg": "### Football", "mark": "###"},
    "Paragraph": {"word": "Paragraph", "say": "One or more sentences about the same idea.", "eg": "I like cats.", "mark": "I like cats."},
    "Blank line": {"word": "Blank line", "say": "An empty line. It ends one paragraph so the next can start.", "eg": f"I like cats.\n{GAP}\nI like dogs.", "mark": GAP},
    "Line break": {"word": "Line break", "say": "Starts a new line in the same paragraph.", "eg": "12 Sun Lane\\\nOakby", "mark": "\\"},
    "Backslash": {"word": "Backslash", "say": "The \\ key. At the end of a line, it makes a line break.", "eg": "12 Sun Lane\\", "mark": "\\"},
}

REM = {
    1: ["Markdown is plain text with small marks.", "The marks format the page. They do not show on it.", "Press Run to see your page."],
    2: ["Start a heading with <code>#</code>, then a space.", "More <code>#</code> signs make a smaller heading. There are six levels."],
    3: ["Use one title for each page.", "Go down one level at a time: <code>#</code>, then <code>##</code>, then <code>###</code>.",
        "Choose a level for its place in the page, not for its size."],
    4: ["Leave a blank line between paragraphs.", "Pressing Enter once does not start a new paragraph."],
    5: ["End a line with <code>\\</code> or two spaces to make a line break.",
        "Use a blank line for a new paragraph and a line break for a new line, as in an address."],
    6: ["Plan your headings first, then add the text.", "If a mark shows on the page, check its spaces."],
}

ONE_TITLE = count("h1", "Has one title, made with one #", "Make one title. Type <code>#</code>, a space, then the words. Use one <code>#</code> only once.", 1, 1)
NO_SKIP = count("h4, h5, h6", "Uses only #, ## and ###", "Go down one level at a time. After <code>##</code> comes <code>###</code>, not <code>####</code>.", 0, 0)

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "what-markdown-is", "title": "What Markdown Is",
 "summary": "See how plain text with a few small marks becomes a finished page, and make your first page.",
 "steps": [
  {"type": "learn", "title": "Type a mark, get a page",
   "html": "<p>In Word, you click a button to make a heading. In <strong>Markdown</strong>, you type a small mark instead.</p><!--term-->"
           "<p>What you type is <strong>plain text</strong>, so you can open it on any computer or phone, in almost any app.</p><!--term-->"
           "<p>The symbols that format the text are called <strong>marks</strong>. The first one you will use is <code>#</code>, which makes a heading.</p><!--term-->"
           "<p>GitHub, Discord and many note-taking apps use Markdown, so you can use it in lots of places.</p>",
   "terms": [T["Markdown"], T["Plain text"], T["Mark"]],
   "image": img("md-text-to-page", ALT["page"]),
   "code": L("# My Page", "", "I like cats."),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>. My Page is a big heading, and the <code>#</code> is gone.</li>"
            "<li>Change <code>cats</code> to an animal you like and press Run again.</li></ul>",
   "cheat": [{"code": "# My Page", "say": "The # mark makes a heading."}]},
  quiz("What is Markdown?", ["A way to format text by typing small marks", "A program for editing photos", "A kind of computer", "A website for sharing videos"], 2,
       "You type plain text with small marks, and Markdown turns it into a formatted page."),
  {"type": "learn", "title": "Look at your page",
   "html": "<p>Your text is on one side and the finished page is on the other. The finished page is called the <strong>preview</strong>.</p><!--term-->"
           "<p>When you save Markdown, you get a <strong>.md file</strong>. The letters md are short for Markdown.</p><!--term-->"
           "<p>You may notice a tab called <strong>See the HTML</strong>. HTML is the code that web pages are made of, and Markdown writes it for you. You can look at it, but you do not need to.</p>",
   "terms": [T["Preview"], T[".md file"]],
   "code": L("# Pet Club", "", "We meet on Mondays."),
   "after": "<ul><li>Try it. Press Run to see the page.</li>"
            "<li>Delete the <code>#</code> and press Run. Pet Club is now normal text, because the mark is gone.</li>"
            "<li>Put the <code># </code> back and press Run.</li></ul>",
   "cheat": [{"code": "notes.md", "say": "A Markdown file. Its name ends in .md."}],
   "remember": REM[1]},
  quiz("Predict what this page shows. Choose your answer, then run it to check.",
       ["Zoo as a big heading, with Open every day. under it", "# Zoo as normal text, with the # still there", "Zoo and Open every day. as two big headings", "An error message"], 0,
       "The # makes Zoo a heading, and the # does not show on the page. The second line has no mark, so it is normal text.",
       predict=True, code=L("# Zoo", "", "Open every day.")),
  {"type": "fill", "ask": "Complete the Markdown so that My Dog is a heading.",
   "code": L("[[#]] My Dog", "", "Rex is brown."),
   "extra": [".md", "Run", "="],
   "explain": "The # mark at the start of the line, then a space, makes a heading."},
  true_false("The marks you type show on the finished page.", False,
             "The marks tell Markdown what to do. When they work, they do not show on the page. If you can see a mark, something went wrong."),
  {"type": "code", "title": "Spot the bug: no heading",
   "html": "<p>Art Club should be a big heading, but it shows as normal text. Markdown does not tell you that something is wrong. You have to look at the page. Find what is missing and fix it.</p>",
   "starter": L("Art Club", "", "Paint and draw."),
   "hint": "A heading starts with # and then a space. Type them before Art Club.",
   "checks": [has("h1", "Art Club", "Art Club is a big heading", "Type <code># </code> at the start of the Art Club line. Remember the space."),
              has("p", "Paint and draw", "Paint and draw. is normal text", "Leave the words <code>Paint and draw.</code> on their own line with no mark."), VALID],
   "solution": L("# Art Club", "", "Paint and draw.")},
  {"type": "code", "title": "Your turn: my first page",
   "html": "<p>Make a page about anything you like:</p><ul><li>Change the first line to a heading of your own.</li><li>Change the last line to a sentence of your own.</li></ul>"
           "<p>Keep the empty line between them.</p>",
   "starter": L("My heading", "", "My sentence."),
   "hint": "Type # and a space, then your heading. Under the empty line, type a sentence. For example: # Robots",
   "checks": [ONE_TITLE, lacks("^\\s*#*\\s*my heading\\s*$", "The heading is in your own words", "Change the words <code>My heading</code> to a heading of your own."),
              lacks("my sentence\\.", "The sentence is in your own words", "Change the words <code>My sentence.</code> to a sentence of your own."),
              count("p", "Has a sentence under the heading", "Write a sentence under the heading, with an empty line between them."), VALID],
   "solution": L("# Robots", "", "Robots can build cars.")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "headings", "title": "Headings",
 "summary": "Make headings in six sizes with # signs, and see why the space after the # matters.",
 "steps": [
  {"type": "learn", "title": "Six sizes of heading",
   "html": "<p>A <strong>heading</strong> tells the reader what comes next. Type <code>#</code>, a space, then the words.</p><!--term-->"
           "<p>You can use one to six <code>#</code> signs. The number of signs is the <strong>heading level</strong>. One <code>#</code> makes the biggest heading.</p><!--term-->",
   "terms": [T["Heading"], T["Heading level"]],
   "image": img("md-heading-levels", ALT["levels"]),
   "code": L("# Level 1", "## Level 2", "### Level 3", "#### Level 4", "##### Level 5", "###### Level 6"),
   "after": "<ul><li>Try it. Each heading is smaller than the one above it.</li><li>Add one more <code>#</code> to the last line and press Run. Seven is too many, so it is not a heading any more.</li></ul>",
   "cheat": [{"code": "# Big heading", "say": "Level 1, the biggest."}, {"code": "## Smaller heading", "say": "Level 2. Add more # signs, up to six."}]},
  quiz("How many heading levels does Markdown have?", ["6", "3", "2", "10"], 1, "You can use one to six # signs, so there are six levels."),
  true_false("### makes a bigger heading than #.", False, "More # signs make a smaller heading. One # is the biggest."),
  {"type": "learn", "title": "The space matters",
   "html": "<p>There must be a <strong>space</strong> after the last <code>#</code>. Without it, Markdown does not see a heading. It shows the <code>#</code> as normal text.</p>"
           "<p>This is the most common mistake with headings. If you see a <code>#</code> on your page, look for a missing space.</p>",
   "image": img("md-heading-space", ALT["space"]),
   "code": L("# My Page", "", "#My Page"),
   "after": "<ul><li>Try it. The first line is a heading. The second line still has its <code>#</code>.</li>"
            "<li>Read the yellow box. It tells you which line to fix.</li><li>Add the space and press Run.</li></ul>",
   "cheat": [{"code": "# Title   not   #Title", "say": "Always put a space after the #."}],
   "remember": REM[2]},
  quiz("Predict what this page shows. Choose your answer, then run it to check.",
       ["#Games as normal text, then Board games as a heading", "Two headings, Games and Board games", "Games as a heading, then ## Board games as normal text", "Two lines of normal text"], 3,
       "The first line has no space after the #, so it stays as normal text. The second line has the space, so it is a heading.",
       predict=True, code=L("#Games", "", "## Board games")),
  {"type": "fill", "ask": "Complete the Markdown so that Pets is a level 1 heading and Food is a level 2 heading.",
   "code": L("[[#]] Pets", "", "[[##]] Food"),
   "extra": ["###", "1", "2"],
   "explain": "Level 1 has one # and level 2 has two. Each one needs a space before the words."},
  {"type": "code", "title": "Spot the bug: signs on the page",
   "html": "<p>This page should have two headings, but the <code>#</code> signs show on the page. Press Run to see it, then fix both lines.</p>",
   "starter": L("#Space Facts", "", "Mars is red.", "", "##Moons", "", "Mars has two moons."),
   "hint": "Put a space after the last # on line 1 and on line 5.",
   "checks": [has("h1", "Space Facts", "Space Facts is a level 1 heading", "Put a space after the <code>#</code> on line 1."),
              has("h2", "Moons", "Moons is a level 2 heading", "Put a space after <code>##</code>, before the word Moons."), VALID],
   "solution": L("# Space Facts", "", "Mars is red.", "", "## Moons", "", "Mars has two moons.")},
  {"type": "code", "title": "Your turn: a sports page",
   "html": "<p>Make a page about sport:</p><ul><li>one level 1 heading</li><li>two level 2 headings under it, each with a sport</li></ul>",
   "starter": L("Sport"),
   "hint": "Start with # Sport. Then write ## and a space before each of your two sports.",
   "checks": [ONE_TITLE, count("h2", "Has two level 2 headings", "Add two headings that start with <code>##</code> and a space.", 2), VALID],
   "solution": L("# Sport", "", "## Tennis", "", "## Swimming")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "headings-in-order", "title": "Headings in Order",
 "summary": "Plan a page with one title, sections and sub-sections, so that it is easy to follow.",
 "steps": [
  {"type": "learn", "title": "Title, section, sub-section",
   "html": "<p>Headings show how a page is built. The first heading is the <strong>title</strong>. It names the whole page.</p><!--term-->"
           "<p>Under the title are the <strong>sections</strong>. Each section starts with <code>##</code>.</p>"
           "<p>A big section can be split into <strong>sub-sections</strong>, which start with <code>###</code>.</p><!--term-->",
   "terms": [T["Title"], T["Sub-section"]],
   "image": img("md-heading-outline", ALT["outline"]),
   "code": L("# My Page", "", "## My hobbies", "", "### Football", "", "### Drawing", "", "## My pets"),
   "after": "<ul><li>Try it. Football and Drawing belong to My hobbies.</li><li>Add a sub-section under My pets, such as <code>### Rex</code>, and press Run.</li></ul>",
   "cheat": [{"code": "# Title", "say": "Names the whole page. Use it once."}, {"code": "## Section", "say": "A main part of the page."},
             {"code": "### Sub-section", "say": "A smaller part inside a section."}]},
  quiz("How many titles, made with one #, should a page have?", ["1", "2", "One for each section", "6"], 0, "The title names the whole page, so you need only one. Use ## for the sections."),
  {"type": "learn", "title": "Do not jump a level",
   "html": "<p>Go down <strong>one level at a time</strong>. After <code>#</code> comes <code>##</code>, and after <code>##</code> comes <code>###</code>.</p>"
           "<p>You can go back up as many levels as you like. After a <code>###</code> you can start a new section with <code>##</code>.</p>"
           "<p>Do not pick a level because you like its size. Some people cannot see the page and use a screen reader, a program that reads it aloud. They use the headings to find their way, so a missing level is confusing.</p>",
   "image": img("md-heading-skip", ALT["skip"]),
   "code": L("# My Town", "", "#### Shops", "", "## Parks"),
   "after": "<ul><li>Try it. Shops is smaller than Parks, but both are sections of the page.</li><li>The yellow box gives you a tip. Change <code>####</code> to <code>##</code> and press Run.</li></ul>",
   "cheat": [{"code": "#  then  ##  then  ###", "say": "Go down one level at a time."}],
   "remember": REM[3]},
  quiz("Which heading comes next if you want a smaller part inside a ## section?", ["###", "#", "####", "##"], 2, "Go down one level at a time, so a sub-section inside ## uses ###."),
  quiz("Predict which headings are the smallest on this page. Choose your answer, then run it to check.",
       ["Lions and Tigers", "Zoo", "Cats", "They are all the same size"], 1,
       "Lions and Tigers have three # signs, the most on this page, so they are the smallest. They are sub-sections of Cats.",
       predict=True, code=L("# Zoo", "", "## Cats", "", "### Lions", "", "### Tigers")),
  {"type": "fill", "ask": "Complete the plan: School is the title, Clubs is a section and Chess is a sub-section.",
   "code": L("[[#]] School", "", "[[##]] Clubs", "", "[[###]] Chess"),
   "extra": ["####", "*"],
   "explain": "The title has one #, a section has two and a sub-section has three."},
  {"type": "code", "title": "Spot the bug: mixed-up levels",
   "html": "<p>This page has two titles and a jump. Songs should be a <strong>section</strong>, and Pop should be a <strong>sub-section</strong> inside it. Fix the levels.</p>",
   "starter": L("# Music Club", "", "# Songs", "", "#### Pop"),
   "hint": "Songs needs two # signs. Pop needs three.",
   "checks": [ONE_TITLE, has("h2", "Songs", "Songs is a section", "Give Songs two <code>#</code> signs."),
              has("h3", "Pop", "Pop is a sub-section", "Give Pop three <code>#</code> signs."), VALID],
   "solution": L("# Music Club", "", "## Songs", "", "### Pop")},
  {"type": "code", "title": "Your turn: plan a food page",
   "html": "<p>Plan the headings for a page about food. You do not need any other text yet.</p><ul><li>Keep the title.</li><li>Add two sections.</li><li>Add at least one sub-section inside a section.</li></ul>",
   "starter": L("# Food"),
   "hint": "For example: ## Fruit, then ### Apples, then ## Vegetables. Put each heading on its own line.",
   "checks": [ONE_TITLE, count("h2", "Has two sections", "Add two headings that start with <code>##</code> and a space.", 2),
              count("h2 ~ h3", "Has a sub-section inside a section", "Under one of your <code>##</code> headings, add a heading that starts with <code>###</code> and a space."), NO_SKIP, VALID],
   "solution": L("# Food", "", "## Fruit", "", "### Apples", "", "## Vegetables")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "paragraphs", "title": "Paragraphs",
 "summary": "Use a blank line to start a new paragraph, and see what happens when you forget it.",
 "steps": [
  {"type": "learn", "title": "Leave a blank line",
   "html": "<p>Normal text needs no mark at all. Just type it. Sentences about the same idea make a <strong>paragraph</strong>.</p><!--term-->"
           "<p>To start a new paragraph, press Enter <strong>twice</strong>. This leaves a <strong>blank line</strong> between them.</p><!--term-->",
   "terms": [T["Paragraph"], T["Blank line"]],
   "code": L("I like cats.", "", "I like dogs."),
   "after": "<ul><li>Try it. There is a gap between the two paragraphs.</li><li>Add two more blank lines between them and press Run. The gap stays the same size.</li></ul>",
   "cheat": [{"code": "One idea.\n\nNext idea.", "say": "A blank line starts a new paragraph."}]},
  quiz("How do you start a new paragraph in Markdown?", ["Leave a blank line", "Type a # sign", "Press Enter once", "Type a full stop"], 3, "A blank line ends one paragraph, so the next one can start."),
  {"type": "learn", "title": "One Enter is not enough",
   "html": "<p>If you press Enter only <strong>once</strong>, Markdown joins the two lines into one paragraph. Your text looks right in the editor, but the page looks different.</p>"
           "<p>There is no error message, so check the preview. If two lines have joined up, add a blank line.</p>",
   "image": img("md-blank-line", ALT["blank"]),
   "code": L("I like cats.", "I like dogs."),
   "after": "<ul><li>Try it. Both sentences are on the same line.</li><li>Put a blank line between them and press Run. Now there are two paragraphs.</li></ul>",
   "cheat": [{"code": "Line one\nLine two", "say": "One Enter: the lines join up on the page."}],
   "remember": REM[4]},
  quiz("Predict what this page shows. Choose your answer, then run it to check.",
       ["Red Blue on one line, then Green under it", "Red, Blue and Green on three lines", "Red Blue Green, all on one line", "Red, then Blue Green on one line"], 2,
       "Red and Blue have no blank line between them, so they join up. The blank line before Green starts a new paragraph.",
       predict=True, code=L("Red", "Blue", "", "Green")),
  {"type": "fill", "ask": "What goes in the gap to make two paragraphs?",
   "code": L("I have a cat.", "[[blank line]]", "She is called Mia."),
   "extra": ["# sign", "full stop"],
   "explain": "A blank line between the two sentences makes two paragraphs."},
  {"type": "code", "title": "Spot the bug: joined-up text",
   "html": "<p>The page should have a heading and <strong>two</strong> paragraphs. Press Run to see what is wrong, then fix it.</p>",
   "starter": L("# My Cat", "", "Mia is two years old.", "She likes fish."),
   "hint": "Put the cursor at the end of line 3 and press Enter to add a blank line.",
   "checks": [has("h1", "My Cat", "Has the heading My Cat", "Keep the heading <code># My Cat</code> at the top."),
              count("p", "Has two paragraphs", "Add a blank line between the two sentences.", 2, 2), VALID],
   "solution": L("# My Cat", "", "Mia is two years old.", "", "She likes fish.")},
  {"type": "code", "title": "Your turn: my weekend",
   "html": "<p>Write about a weekend, real or made up. Saturday is done for you. Add a <strong>new paragraph</strong> about Sunday.</p>",
   "starter": L("# My Weekend", "", "On Saturday I read a book."),
   "hint": "Go to the end of the last line, press Enter twice, then type your sentence about Sunday.",
   "checks": [ONE_TITLE, count("h1 ~ p", "Has two paragraphs under the title", "Add a blank line after the Saturday sentence, then write a new sentence.", 2),
              has("p", "Sunday", "Has a sentence about Sunday", "Use the word Sunday in your new paragraph."), VALID],
   "solution": L("# My Weekend", "", "On Saturday I read a book.", "", "On Sunday I rode my bike.")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "line-breaks", "title": "Line Breaks",
 "summary": "Start a new line in the same paragraph, as in an address, with a backslash or two spaces.",
 "steps": [
  {"type": "learn", "title": "End the line with \\",
   "html": "<p>In an address, each part goes on a new line, but there is no gap between the lines. A blank line would make a gap, so you need a <strong>line break</strong>.</p><!--term-->"
           "<p>To make one, type a <strong>backslash</strong> at the very end of the line, then press Enter.</p><!--term-->"
           "<p>On many keyboards the <code>\\</code> key is above Enter. On a UK keyboard it is next to the left Shift key. On a phone, look on the symbols page. Do not mix it up with <code>/</code>, which leans the other way.</p>",
   "terms": [T["Line break"], T["Backslash"]],
   "image": img("md-line-break", ALT["break"]),
   "code": L("12 Sun Lane\\", "Oakby"),
   "after": "<ul><li>Try it. The address is on two lines, with no gap.</li><li>Delete the <code>\\</code> and press Run. The two lines join up.</li></ul>",
   "cheat": [{"code": "12 Sun Lane\\\nOakby", "say": "\\ at the end of a line makes a line break."}]},
  quiz("When do you need a line break and not a new paragraph?", ["For the lines of an address", "To start a new idea", "To make a heading", "To make the text bigger"], 1,
       "A line break starts a new line with no gap, which is right for an address. A new idea needs a blank line."),
  {"type": "learn", "title": "Two spaces also work",
   "html": "<p>There is a second way to make a line break. Type <strong>two spaces</strong> at the end of the line, then press Enter. You will see this in other people's Markdown.</p>"
           "<p>The problem is that you cannot see spaces. Press <strong>Show spaces</strong> above the editor to see each one as a dot.</p>"
           "<p>On some phones, typing two spaces makes a full stop. Use <code>\\</code> on a phone.</p>",
   "image": img("md-two-spaces", ALT["spaces"]),
   "code": L("12 Sun Lane  ", "Oakby"),
   "after": "<ul><li>Try it. Press <strong>Show spaces</strong> and look at the end of line 1. There are two dots.</li><li>Delete one of the two spaces and press Run. One space is not enough, so the lines join up.</li></ul>",
   "cheat": [{"code": "two spaces, then Enter", "say": "Also makes a line break, but you cannot see it."}],
   "remember": REM[5]},
  quiz("Predict what this page shows. Choose your answer, then run it to check.",
       ["Roses, then Tulips Daisies on the next line", "Roses, Tulips and Daisies on three lines", "Roses Tulips Daisies, all on one line", "Roses\\ with the backslash still showing"], 3,
       "Roses has a backslash, so there is a line break after it. Tulips has nothing at the end, so it joins up with Daisies.",
       predict=True, code=L("Roses\\", "Tulips", "Daisies")),
  true_false("One space at the end of a line makes a line break.", False, "You need two spaces, or one backslash. One space does nothing."),
  {"type": "fill", "ask": "Complete the address so that it shows on three lines.",
   "code": L("10 Hill Road[[\\]]", "Oakby[[\\]]", "Green County"),
   "extra": ["/", "#", "|"],
   "explain": "The first two lines each end with a backslash. The last line does not need one, because nothing comes after it."},
  {"type": "code", "title": "Spot the bug: the wrong slash",
   "html": "<p>This address should be on three lines with no gaps. Press Run to see what went wrong, then fix it.</p>",
   "starter": L("Mr Lee/", "5 Park Street/", "Oakby"),
   "hint": "Change each / at the end of a line to a backslash, \\.",
   "checks": [count("br ~ br", "The address is on three lines in one paragraph", "End the first two lines with a backslash <code>\\</code>, and leave no blank lines."),
              lacks("/[ \\t]*$", "No line ends with /", "Change each <code>/</code> at the end of a line to a backslash <code>\\</code>."), VALID],
   "solution": L("Mr Lee\\", "5 Park Street\\", "Oakby")},
  {"type": "code", "title": "Your turn: opening times",
   "html": "<p>Fix this page for a shop:</p><ul><li>Put the three opening times on three lines, with <strong>no gaps</strong> between them.</li><li>Put See you soon! in a <strong>new paragraph</strong>.</li></ul>",
   "starter": L("# Opening Times", "", "Monday: 9 to 5", "Tuesday: 9 to 5", "Sunday: closed", "See you soon!"),
   "hint": "End the Monday and Tuesday lines with a backslash. Add a blank line before See you soon!",
   "checks": [count("br ~ br", "The three times are on three lines in one paragraph", "End the Monday line and the Tuesday line with a backslash <code>\\</code>."),
              typed("\\n[ \\t]*\\n[ \\t]*See you soon", "See you soon! is a new paragraph", "Add a blank line before <code>See you soon!</code>"), VALID],
   "solution": L("# Opening Times", "", "Monday: 9 to 5\\", "Tuesday: 9 to 5\\", "Sunday: closed", "", "See you soon!")},
 ]})

# ---------- Lesson 6 ----------
HOBBY = r"^ {0,3}##[ \t]+My hobbies.*\n(?:(?! {0,3}##[ \t]).*\n)*? {0,3}###[ \t]+\S"
TWO_PARAS = r"^ {0,3}##[ \t]+About me.*\n(?:(?! {0,3}#).*\n)*?(?! {0,3}#).*\S.*\n(?:[ \t]*\n)+(?! {0,3}#)[ \t]*\S"


def section_check(name):
    return has("h2", name, f"Job 2: Has a section called {name}", f"Add the line <code>## {name}</code>.")


lessons.append({"id": "section-1-quiz-and-project", "title": "Quiz and Project: All About Me",
 "summary": "Check what you know about headings, paragraphs and line breaks, then build a page called All about me.",
 "steps": [
  quiz("What does a # at the start of a line, followed by a space, make?", ["A heading", "A comment", "A new paragraph", "A line break"], 1, "One # and a space make a level 1 heading."),
  quiz("Your page shows ##Food with the signs still there. What is wrong?", ["There is no space after ##", "There are too many # signs", "There is no blank line under it", "The word Food needs a small f"], 3,
       "Markdown needs a space after the last #. Without it, the line stays as normal text."),
  true_false("A Markdown file is plain text.", True, "A .md file holds only letters, numbers and symbols, so almost any app can open it."),
  quiz("Which list of headings goes down one level at a time?", ["#, ##, ###", "#, ###, ##", "##, ####, #", "###, #, ####"], 0, "Start with the title, #. Then use ## for a section and ### for a sub-section."),
  quiz("You type two lines and press Enter once between them. What does the page show?", ["Both lines joined into one", "Two paragraphs with a gap", "Two lines with no gap", "Only the first line"], 2,
       "One Enter is not enough. You need a blank line for a new paragraph, or a line break for a new line."),
  quiz("Which line ends with the right mark for a line break?", ["12 Sun Lane\\", "12 Sun Lane/", "12 Sun Lane#", "12 Sun Lane."], 1, "A backslash, \\, at the end of a line makes a line break. Two spaces work too."),
  {"type": "learn", "title": "Plan your page",
   "html": "<p>Your project is a page called <strong>All about me</strong>. Good writers plan the headings first. Look at the plan, then build the page in the next step.</p>"
           "<p><strong>Stay safe:</strong> use a made-up name and a made-up address. Never put your real address on a page that other people can see.</p>",
   "image": img("md-project-plan", ALT["plan"]),
   "remember": REM[6]},
  {"type": "code", "title": "Project: All about me", "project": True,
   "html": "<p>Build the page. Do one job at a time, and press Run after each one.</p>"
           "<ol><li>Make <strong>All about me</strong> the title.</li>"
           "<li>Add three sections, in this order: <strong>About me</strong>, <strong>My hobbies</strong> and <strong>My favourite places</strong>.</li>"
           "<li>Inside My hobbies, add a <strong>sub-section</strong> for one hobby.</li>"
           "<li>Under About me, write <strong>two paragraphs</strong>. Use a made-up name.</li>"
           "<li>Under My favourite places, write a <strong>made-up address</strong> on three lines, with no gaps.</li></ol>",
   "starter": L("All about me"),
   "hint": "Use # for the title, ## for each section and ### for the hobby. Put a blank line between paragraphs. End the first two lines of the address with a backslash.",
   "checks": [has("h1", "All about me", "Job 1: All about me is the title", "Type <code># </code> at the start of the first line."),
              count("h1", "Job 1: There is only one title", "Use one <code>#</code> only once. Sections start with <code>##</code>.", 1, 1),
              section_check("About me"),
              section_check("My hobbies"),
              section_check("My favourite places"),
              typed(HOBBY, "Job 3: Has a sub-section inside My hobbies", "Under <code>## My hobbies</code>, add a line such as <code>### Chess</code>, before the next section."),
              typed(TWO_PARAS, "Job 4: Has two paragraphs under About me", "Under <code>## About me</code>, write two paragraphs with a blank line between them."),
              count("br ~ br", "Job 5: Has an address on three lines", "End the first two lines of the address with a backslash <code>\\</code>, and leave no blank lines inside it."),
              VALID],
   "solution": L("# All about me", "", "## About me", "", "My name is Sam Star.", "", "I am good at maths.", "", "## My hobbies", "", "### Chess", "", "I play every Friday.", "",
                 "## My favourite places", "", "Moon Cafe\\", "12 Sun Lane\\", "Oakby")},
 ]})


def save(number, data):
    """Writes section-N.json, after checking line lengths (30 characters fits a phone) and the letters of the right answers."""
    for les in data:
        for n, st in enumerate(les["steps"], 1):
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > 30:
                        print("LONG", les["id"], n, key, repr(line))
        letters = ["ABCD"[s["pos"]] for s in les["steps"] if "pos" in s]
        if any(a == b == c for a, b, c in zip(letters, letters[1:], letters[2:])):
            print("THREE IN A ROW", les["id"], letters)
    with open(MC / f"section-{number}.json", "w", encoding="utf-8") as f:
        json.dump({"lessons": data}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"section {number}: {len(data)} lessons, {sum(s['type'] == 'code' for l in data for s in l['steps'])} tasks, "
          f"{sum(len(s.get('terms', [])) for l in data for s in l['steps'])} key words")


if __name__ == "__main__":
    save(1, lessons)
