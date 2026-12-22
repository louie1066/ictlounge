"""Builds content/markdown-course/section-2.json (Markdown Basic, Section 2 Text and Lists). Run: python3 scripts/make_md_section2.py
Pattern and helpers: scripts/make_md_section1.py. Diagrams: make_md_diagrams.py (section_2). Notes: make_md_notes2.py reuses T, ALT and REM.
Key words, Remember boxes and the project: claude/markdown-course-plan.md, section 8."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import img, L, count, has, typed, lacks, quiz, true_false, VALID, ONE_TITLE, save   # noqa: E402

NB = "\u00a0"

ALT = {
    "bold": "Three ways to mark text. Two stars at each end, **Stop!**, make bold text. One star at each end, *Moon Cat*, makes italic text. Three stars at each end, ***Very hot***, make text that is both bold and italic.",
    "ends": "Marks go at both ends and touch the words. **Stop!** works and shows Stop! in bold. ** Stop!** has a space just inside the first marks, and **Stop! has no marks at the end. Both of these show the stars on the page.",
    "strike": "A price that has changed. You type ~~£10~~ £8. The page shows £10 with a line through it, then £8.",
    "escape": "What a backslash does before a mark. # is called hash makes a big heading that says is called hash. With a backslash before the #, the page shows # is called hash as normal text. The backslash is not on the page.",
    "bullets": "A bullet list. You type - Eggs, - Milk and - Bread on three lines. The page shows the three words with a round dot before each one. A label points to the space after the first dash.",
    "numbers": "Markdown counts for you. On the left, a list typed as 1, 1, 1 shows on the page as 1, 2, 3. On the right, a list typed as 5, 6, 9 shows on the page as 5, 6, 7. The first number sets the start.",
    "nested": "A list inside a list. You type - Fruit, then - Apples and - Pears with two spaces before each dash, then - Bread. The page shows Apples and Pears moved to the right, under Fruit. Bread is back at the left.",
    "lineup": "How far to indent. Under - Fruit, the inner dash needs two spaces, so it lines up with the F of Fruit. Under 1. Mix, the inner dash needs three spaces, so it lines up with the M of Mix.",
    "quote": "A quote. You type a > sign, a space, then Well done, team! The page shows the words moved in a little, with a grey bar on the left.",
    "line": "Why the blank line matters. On the left, there is a blank line between Part one and ---, so the page shows Part one with a line under it. On the right, --- is straight under Part one, so Part one becomes a big heading and there is no dividing line.",
    "recipe": "The plan for the recipe card. At the top is the title, with a line that has bold and italic text. Next is ## You need, a bullet list with a list inside it. Then ## Steps, a numbered list. At the end are a dividing line and a quote.",
}

T = {
    "Bold": {"word": "Bold", "say": "Thick, dark text for important words. Put ** at both ends.", "eg": "**Stop!**", "mark": "**Stop!**"},
    "Italic": {"word": "Italic", "say": "Sloping text, often used for titles of books and films. Put * at both ends.", "eg": "*Moon Cat*", "mark": "*Moon Cat*"},
    "Crossed-out text": {"word": "Crossed-out text", "say": "Text with a line through it, to show it has changed. Put ~~ at both ends.", "eg": "~~£10~~ £8", "mark": "~~£10~~"},
    "Escape": {"word": "Escape", "say": "To type \\ before a mark, so the mark shows on the page.", "eg": "\\# is called hash", "mark": "\\#"},
    "Bullet list": {"word": "Bullet list", "say": "A list where the order does not matter. Start each line with - and a space.", "eg": "- Eggs\n- Milk", "mark": "- "},
    "List item": {"word": "List item", "say": "One thing in a list. Each item has its own line.", "eg": "- Eggs\n- Milk", "mark": "- Eggs"},
    "Numbered list": {"word": "Numbered list", "say": "A list where the order matters, such as steps. Start each line with a number, a full stop and a space.", "eg": "1. Mix\n2. Bake", "mark": "1. "},
    "Nested list": {"word": "Nested list", "say": "A list inside another list.", "eg": "- Fruit\n  - Apples", "mark": "  - Apples"},
    "Indent": {"word": "Indent", "say": "To put spaces at the start of a line, which moves the text to the right.", "eg": f"- Fruit\n{NB}{NB}- Apples", "mark": NB * 2},
    "Quote": {"word": "Quote", "say": "Words that someone said or wrote, set apart from your own. Start the line with &gt;.", "eg": "> Well done, team!", "mark": ">"},
    "Dividing line": {"word": "Dividing line", "say": "A line across the page between two parts. Type --- on its own line.", "eg": "Part one\n\n---\n\nPart two", "mark": "---"},
}

REM = {
    1: ["Use <code>**</code> for bold, <code>*</code> for italic and <code>***</code> for both.", "Put the same marks at both ends, with no space just inside them."],
    2: ["Put <code>~~</code> at both ends to cross out text.", "Type <code>\\</code> before a mark to show the mark on the page."],
    3: ["Start each item with <code>-</code>, then a space.", "Use the same mark for the whole list."],
    4: ["Use numbers when the order matters.", "The first number sets the start. Markdown counts up from there."],
    5: ["Line up the inner mark with the first letter of the item above.", "That is two spaces under <code>-</code> and three spaces under <code>1.</code>"],
    6: ["Start a quote with <code>&gt;</code>.", "Leave a blank line above <code>---</code>, or the text above it becomes a heading."],
    7: ["Use bullets for things and numbers for steps.", "If a list looks wrong, press <strong>Show spaces</strong> and check the start of each line."],
}

PREDICT = "Predict what this page shows. Choose your answer, then run it to check."
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "bold-and-italic", "title": "Bold and Italic",
 "summary": "Make words bold, italic or both by putting stars at both ends of them.",
 "steps": [
  {"type": "learn", "title": "Stars at both ends",
   "html": "<p><strong>Bold</strong> text is thick and dark. Use it for a few important words. Put two stars, <code>**</code>, at both ends of the words.</p><!--term-->"
           "<p><strong>Italic</strong> text slopes to the right. It is often used for the titles of books and films. Put one star, <code>*</code>, at both ends.</p><!--term-->"
           "<p>For text that is bold and italic, use three stars, <code>***</code>.</p>",
   "terms": [T["Bold"], T["Italic"]],
   "image": img("md-bold-italic", ALT["bold"]),
   "code": L("**Stop!** Look at the road.", "", "I am reading *Moon Cat*.", "", "This soup is ***very hot***."),
   "after": "<ul><li>Try it. The stars are gone, and the words between them have changed.</li><li>Make the word <code>road</code> bold and press Run.</li></ul>",
   "cheat": [{"code": "**bold**", "say": "Two stars at both ends: bold."}, {"code": "*italic*", "say": "One star at both ends: italic."}, {"code": "***both***", "say": "Three stars at both ends: bold and italic."}]},
  quiz("Which one makes the word fire bold?", ["**fire**", "*fire*", "##fire##", "**fire"], 2, "Bold text has two stars at both ends. One star at each end makes italic text."),
  {"type": "learn", "title": "Marks must touch the words",
   "html": "<p>There are two common mistakes with bold and italic text:</p><ul><li>a <strong>space</strong> just inside the marks</li><li>marks at only <strong>one end</strong></li></ul>"
           "<p>If you make one of these mistakes, the stars show on the page.</p>"
           "<p>You can also use the underscore key: <code>__bold__</code> and <code>_italic_</code>. They look the same on the page. This course uses stars.</p>",
   "image": img("md-bold-ends", ALT["ends"]),
   "code": L("** Stop!** Look left.", "", "**Go! The road is clear."),
   "after": "<ul><li>Try it. You can see the stars on the page.</li><li>Read the yellow box, then fix both lines and press Run.</li></ul>",
   "cheat": [{"code": "**Stop!**   not   ** Stop! **", "say": "No space just inside the marks."}],
   "remember": REM[1]},
  quiz(PREDICT, ["Only the word cold is bold", "The whole sentence is bold", "The word cold is in italics", "**cold** with the stars still showing"], 0,
       "Two stars at both ends make bold text. Only the words between the marks change.", predict=True, code=L("The sea is **cold** today.")),
  {"type": "fill", "ask": "Complete the Markdown so that Danger is bold and Star Boy is in italics.",
   "code": L("[[**]]Danger[[**]] Deep water.", "", "I like *Star Boy[[*]]."),
   "extra": ["#", "***"],
   "explain": "Bold needs two stars at both ends. Italic needs one star at both ends."},
  true_false("**hello* makes bold text, because it has stars at both ends.", False, "The marks at both ends must be the same. Bold needs two stars at the start and two at the end."),
  {"type": "code", "title": "Spot the bug: stars on the page",
   "html": "<p><strong>Free</strong> should be bold and <strong>Sea Dogs</strong> should be in italics, but you can see stars on the page. Fix both lines.</p>",
   "starter": L("# Film Night", "", "Popcorn is ** free**.", "", "The film is *Sea Dogs."),
   "hint": "On line 3, delete the space after the first two stars. On line 5, add one star after Dogs.",
   "checks": [has("strong", "free", "The word free is bold", "Delete the space between <code>**</code> and <code>free</code>."),
              has("em", "Sea Dogs", "Sea Dogs is in italics", "Put a <code>*</code> straight after <code>Dogs</code>, before the full stop."), VALID],
   "solution": L("# Film Night", "", "Popcorn is **free**.", "", "The film is *Sea Dogs*.")},
  {"type": "code", "title": "Your turn: my favourite book",
   "html": "<p>Write about a book, real or made up:</p><ul><li>Write one sentence with the title of the book in <strong>italics</strong>.</li><li>Write one sentence with an important word in <strong>bold</strong>.</li></ul>",
   "starter": L("# My Favourite Book", "", "I like the book"),
   "hint": "For example: I like the book *Moon Cat*. Then leave a blank line and write: It is **very** funny.",
   "checks": [ONE_TITLE, count("p em", "Has words in italics", "Put one <code>*</code> at both ends of the book title."),
              count("p strong", "Has a word in bold", "Put <code>**</code> at both ends of an important word."), VALID],
   "solution": L("# My Favourite Book", "", "I like the book *Moon Cat*.", "", "It is **very** funny.")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "crossed-out-and-escape", "title": "Crossed-Out Text and Showing Marks",
 "summary": "Cross out old text with ~~, and use a backslash when you want a mark to show on the page.",
 "steps": [
  {"type": "learn", "title": "Cross it out",
   "html": "<p><strong>Crossed-out text</strong> has a line through it. It shows that something has changed, such as an old price, but people can still read it.</p><!--term-->"
           "<p>The <code>~</code> sign is called a <strong>tilde</strong>. Type two of them at both ends.</p>"
           "<p>On a UK keyboard, <code>~</code> is often next to Enter. On a US keyboard, it is at the top left. Hold Shift to type it. On a phone, look on the symbols page.</p>",
   "terms": [T["Crossed-out text"]],
   "image": img("md-crossed-out", ALT["strike"]),
   "code": L("# Sale", "", "Cap: ~~£10~~ £8"),
   "after": "<ul><li>Try it. The old price has a line through it.</li><li>Add a new paragraph with another old price and new price, then press Run.</li></ul>",
   "cheat": [{"code": "~~old~~", "say": "Two ~ signs at both ends cross out text."}]},
  quiz("When is crossed-out text useful?", ["To show an old price beside the new one", "To make a word stand out as important", "To write the title of a film", "To start a new paragraph"], 3,
       "Crossed-out text shows that something has changed. For an important word, use bold."),
  {"type": "learn", "title": "Show the mark itself",
   "html": "<p>Sometimes you want a mark to <strong>show</strong> on the page. For example, you may want to write about the <code>#</code> key.</p>"
           "<p>Type a backslash, <code>\\</code>, straight before the mark. This is called an <strong>escape</strong>. The mark shows, and the backslash does not.</p><!--term-->"
           "<p>You have used <code>\\</code> before, at the <strong>end</strong> of a line, to make a line break. <strong>Before a mark</strong>, it does a different job.</p>",
   "terms": [T["Escape"]],
   "image": img("md-escape", ALT["escape"]),
   "code": L("# is called hash", "", "\\# is called hash"),
   "after": "<ul><li>Try it. The first line is a heading and has lost its <code>#</code>. The second line shows the <code>#</code>.</li>"
            "<li>Add a new paragraph, <code>\\*wow\\*</code>, and press Run. Each star needs its own backslash.</li></ul>",
   "cheat": [{"code": "\\*   \\#   \\~", "say": "\\ before a mark shows the mark on the page."}],
   "remember": REM[2]},
  quiz(PREDICT, ["*wow* with the stars showing", "wow in italics", "\\*wow\\* with the backslashes showing", "wow in bold"], 1,
       "Each star has a backslash before it, so the stars show as normal text. The backslashes do not show.", predict=True, code=L("\\*wow\\*")),
  {"type": "fill", "ask": "Complete the Markdown. Cross out Monday, and make the # show on the page.",
   "code": L("Club: [[~~]]Monday[[~~]] Friday", "", "[[\\]]# goes before a tag."),
   "extra": ["**", "/"],
   "explain": "Two ~ signs at both ends cross out Monday. The backslash goes straight before the #."},
  true_false("~old~ with one ~ at each end is the best way to cross out text.", False, "Some apps accept one, but not all of them do. Two at each end works in more places, and it is what this editor needs."),
  {"type": "code", "title": "Spot the bug: a missing end",
   "html": "<p>Only the old time, <strong>4 pm</strong>, should be crossed out. The last line should show a <code>#</code> as normal text, but it is a big heading. Fix both.</p>",
   "starter": L("Chess is at ~~4 pm 5 pm.", "", "# is our club sign."),
   "hint": "Put ~~ straight after 4 pm. Type a backslash before the # on line 3.",
   "checks": [has("s", "4 pm", "4 pm is crossed out", "Put <code>~~</code> straight after <code>4 pm</code>."),
              count("s", "5 pm is not crossed out", "Put the second <code>~~</code> after 4 pm, not after 5 pm.", 0, 0, "5 pm"),
              has("p", "# is our club sign", "The last line shows the #", "Type <code>\\</code> straight before the <code>#</code>."), VALID],
   "solution": L("Chess is at ~~4 pm~~ 5 pm.", "", "\\# is our club sign.")},
  {"type": "code", "title": "Your turn: a shop sign",
   "html": "<p>Finish the sign for a shop:</p><ul><li>Cross out the old price, <strong>£20</strong>. Leave £15 as it is.</li><li>Make the last line show the stars around <strong>new</strong>, instead of italics.</li></ul>",
   "starter": L("# Bag Shop", "", "Red bag: £20 £15", "", "*new* means it came today."),
   "hint": "Put ~~ at both ends of £20. Type a backslash before each star.",
   "checks": [has("s", "£20", "£20 is crossed out", "Put <code>~~</code> at both ends of <code>£20</code>."),
              count("s", "£15 is not crossed out", "Only cross out the old price, <code>£20</code>.", 0, 0, "£15"),
              has("p", "*new*", "The stars show around new", "Type <code>\\</code> before each star: <code>\\*new\\*</code>."), VALID],
   "solution": L("# Bag Shop", "", "Red bag: ~~£20~~ £15", "", "\\*new\\* means it came today.")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "bullet-lists", "title": "Bullet Lists",
 "summary": "Make a list with a dash and a space at the start of each line.",
 "steps": [
  {"type": "learn", "title": "A dash and a space",
   "html": "<p>A <strong>bullet list</strong> is good for things that can go in any order, such as a shopping list.</p><!--term-->"
           "<p>Each thing in the list is a <strong>list item</strong>. Type <code>-</code>, a space, then the words. Press Enter once for the next item.</p><!--term-->",
   "terms": [T["Bullet list"], T["List item"]],
   "image": img("md-bullet-list", ALT["bullets"]),
   "code": L("# Shopping", "", "- Eggs", "- Milk", "- Bread"),
   "after": "<ul><li>Try it. Each dash is now a round dot.</li><li>Add one more item to the list and press Run.</li></ul>",
   "cheat": [{"code": "- Eggs\n- Milk", "say": "A dash and a space start each item."}]},
  quiz("Which list is best with bullets?", ["Things to take on a trip", "Steps to make a cake", "The top three in a race", "How to tie a shoe"], 1, "The things for a trip can go in any order. The other lists need to be in order, so numbers are better."),
  {"type": "learn", "title": "Keep the list tidy",
   "html": "<p>Three things can go wrong with a list:</p>"
           "<ul><li><strong>No space</strong> after the dash. The line stays as normal text.</li>"
           "<li><strong>No blank line</strong> after the list. The next sentence joins the last item.</li>"
           "<li><strong>Different marks.</strong> You can use <code>*</code> or <code>+</code> instead of <code>-</code>, but if you change the mark, a new list starts.</li></ul>",
   "code": L("- Tent", "- Torch", "We leave at 9."),
   "after": "<ul><li>Try it. <code>We leave at 9.</code> has joined the Torch item.</li><li>Add a blank line above it and press Run.</li></ul>",
   "cheat": [{"code": "- Last item\n\nNext text", "say": "Leave a blank line after a list."}],
   "remember": REM[3]},
  quiz(PREDICT, ["One bullet, Red, with -Blue as text beside it", "Two bullets, Red and Blue", "Two lines of normal text with no bullets", "One bullet with the word Blue"], 3,
       "The second line has no space after the dash, so it is not a new item. It joins the item above it.", predict=True, code=L("- Red", "-Blue")),
  {"type": "fill", "ask": "Complete the list so that it has three bullets.",
   "code": L("[[-]] Cats", "[[-]] Dogs", "[[-]] Fish"),
   "extra": ["#", "~~", "."],
   "explain": "Every item starts with the same mark, a dash, and then a space."},
  true_false("You must leave a blank line between the items in a bullet list.", False, "Press Enter once after each item. A blank line between items still makes a list, but with bigger gaps."),
  {"type": "code", "title": "Spot the bug: where are the bullets?",
   "html": "<p>This page should have <strong>three</strong> bullets, then a separate sentence. Press Run to see what is wrong, then fix it.</p>",
   "starter": L("# Art Bag", "", "-Paint", "-Brush", "-Paper", "Bring it on Friday."),
   "hint": "Put a space after each dash. Then add a blank line above the last sentence.",
   "checks": [count("ul:only-of-type > li:nth-child(3)", "Has one list with three bullets", "Put a space after each <code>-</code>."),
              count("li", "Bring it on Friday. is not in the list", "Add a blank line above <code>Bring it on Friday.</code>", 0, 0, "Friday"),
              has("p", "Bring it on Friday", "Bring it on Friday. is a paragraph", "Keep the last sentence, with a blank line above it."), VALID],
   "solution": L("# Art Bag", "", "- Paint", "- Brush", "- Paper", "", "Bring it on Friday.")},
  {"type": "code", "title": "Your turn: pack a bag",
   "html": "<p>Write a list of things to pack for a trip:</p><ul><li>Use a bullet list with at least <strong>four</strong> items.</li><li>Make one of the items <strong>bold</strong>, because you must not forget it.</li></ul>",
   "starter": L("# My Bag", ""),
   "hint": "Start each line with a dash and a space. For the bold item, write for example: - **Water**",
   "checks": [ONE_TITLE, count("ul > li:nth-child(4)", "Has a list with at least four items", "Write four lines that each start with <code>- </code>. Use the same mark for all of them."),
              count("li strong", "One item has bold text", "Put <code>**</code> at both ends of the words in one item."), VALID],
   "solution": L("# My Bag", "", "- **Water**", "- Lunch", "- Coat", "- Map")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "numbered-lists", "title": "Numbered Lists",
 "summary": "Put steps in order with numbers, and see how Markdown counts for you.",
 "steps": [
  {"type": "learn", "title": "Steps in order",
   "html": "<p>Use a <strong>numbered list</strong> when the order matters, as in steps or a top ten.</p><!--term-->"
           "<p>Type a number, a full stop and a space, then the words.</p>",
   "terms": [T["Numbered list"]],
   "code": L("# Make Toast", "", "1. Toast the bread.", "2. Add butter.", "3. Eat it."),
   "after": "<ul><li>Try it. The page shows a numbered list.</li><li>Add a step 4 and press Run.</li></ul>",
   "cheat": [{"code": "1. First\n2. Next", "say": "A number, a full stop and a space start each item."}]},
  quiz("Which list needs numbers?", ["How to plant a seed", "Animals at the zoo", "Colours of paint", "Things in a pencil case"], 2, "Planting a seed has steps, and they must be done in order. The other lists can be in any order."),
  {"type": "learn", "title": "Markdown counts for you",
   "html": "<p>Markdown reads only the <strong>first</strong> number. That number sets the start. After that, it counts up by one, whatever you type.</p>"
           "<p>This helps when you add or move a step, because the page still counts correctly. It is still good to type the right numbers, so your text is easy to read.</p>",
   "image": img("md-numbered-start", ALT["numbers"]),
   "code": L("1. Wake up", "1. Get dressed", "1. Eat breakfast"),
   "after": "<ul><li>Try it. You typed 1 three times, but the page shows 1, 2, 3.</li><li>Change the first number to 5 and press Run. The list now starts at 5.</li></ul>",
   "cheat": [{"code": "5. Start here\n6. Then this", "say": "The first number sets the start."}],
   "remember": REM[4]},
  quiz(PREDICT, ["3, 4, 5", "3, 7, 1", "1, 2, 3", "1, 3, 7"], 0, "The first number is 3, so the list starts at 3. Then Markdown counts up by one.", predict=True, code=L("3. Red", "7. Blue", "1. Green")),
  {"type": "fill", "ask": "Complete the list so that it starts at 1 and has three steps.",
   "code": L("[[1.]] Wash the apple.", "[[2.]] Cut it.", "[[3.]] Eat it."),
   "extra": ["-", "#"],
   "explain": "Each item has a number, a full stop and then a space."},
  true_false("If you type 1. at the start of every line, the page shows 1 on every line.", False, "Only the first number matters. The page counts 1, 2, 3 and so on."),
  {"type": "code", "title": "Spot the bug: no list",
   "html": "<p>This should be a numbered list with three steps, starting at 1. Press Run to see what is wrong, then fix it.</p>",
   "starter": L("# Brush Your Teeth", "", "1.Wet the brush.", "2.Add toothpaste.", "3.Brush for 2 minutes."),
   "hint": "Look at what comes after each full stop. Is there a space?",
   "checks": [count("ol:not([start]) > li:nth-child(3)", "Has one numbered list with three steps, starting at 1", "Put a space after the full stop in <code>1.</code>, <code>2.</code> and <code>3.</code>"), VALID],
   "solution": L("# Brush Your Teeth", "", "1. Wet the brush.", "2. Add toothpaste.", "3. Brush for 2 minutes.")},
  {"type": "code", "title": "Your turn: how to do it",
   "html": "<p>Explain how to do something you are good at, such as a dance move or a card trick:</p><ul><li>Change the title.</li><li>Write a numbered list with at least <strong>three</strong> steps, starting at 1.</li></ul>",
   "starter": L("# How to ...", ""),
   "hint": "For example: # How to Draw a Cat, then 1. Draw a circle. Put each step on its own line.",
   "checks": [ONE_TITLE, lacks("^#[ \\t]*how to[ \\t.]*$", "The title is finished", "Finish the title. Say what you will explain, such as <code># How to Draw a Cat</code>."),
              count("ol:not([start]) > li:nth-child(3)", "Has at least three steps, starting at 1", "Write lines that start with <code>1. </code>, <code>2. </code> and <code>3. </code>"), VALID],
   "solution": L("# How to Draw a Cat", "", "1. Draw a big circle.", "2. Add two ears.", "3. Draw the face.")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "lists-inside-lists", "title": "Lists Inside Lists",
 "summary": "Put a smaller list inside a list item by adding the right number of spaces.",
 "steps": [
  {"type": "learn", "title": "Move it to the right",
   "html": "<p>A <strong>nested list</strong> is a list inside another list. Use it to split one item into smaller parts.</p><!--term-->"
           "<p>To make one, <strong>indent</strong> the smaller items. Under a bullet, type <strong>two spaces</strong> before the dash.</p><!--term-->",
   "terms": [T["Nested list"], T["Indent"]],
   "image": img("md-nested-list", ALT["nested"]),
   "code": L("- Fruit", "  - Apples", "  - Pears", "- Bread"),
   "after": "<ul><li>Try it. Apples and Pears are inside Fruit. Bread is not.</li><li>Press <strong>Show spaces</strong> to see the two spaces as dots.</li><li>Add <code>Rolls</code> inside Bread and press Run.</li></ul>",
   "cheat": [{"code": "- Fruit\n  - Apples", "say": "Two spaces put a bullet inside the bullet above."}]},
  quiz("How many spaces go before the dash of a list inside a - bullet?", ["2", "0", "1", "10"], 3, "Two spaces line up the inner dash with the first letter of the item above it."),
  {"type": "learn", "title": "Three spaces under a number",
   "html": "<p>A list inside a numbered list needs <strong>three</strong> spaces, because <code>1.</code> and its space take up more room than <code>-</code> and its space.</p>"
           "<p>You do not have to learn the numbers. <strong>Line up</strong> the inner mark with the first letter of the item above it.</p>"
           "<p>For step 10 and above, that is four spaces, because <code>10.</code> is one character longer.</p>",
   "image": img("md-indent-line-up", ALT["lineup"]),
   "code": L("1. Mix these:", "   - flour", "   - milk", "2. Bake it."),
   "after": "<ul><li>Try it. The bullets are inside step 1.</li><li>Delete one space before <code>- flour</code> and one before <code>- milk</code>, then press Run. The bullets move out of step 1, and the yellow box gives you a tip.</li></ul>",
   "cheat": [{"code": "1. Mix these:\n   - flour", "say": "Three spaces put a bullet inside step 1."}],
   "remember": REM[5]},
  quiz(PREDICT, ["Three bullets at the same level", "Cats and Dogs inside Pets", "Dogs inside Cats, and Cats inside Pets", "One bullet and two lines of text"], 1,
       "One space is not enough to put an item inside another. All three items stay at the same level.", predict=True, code=L("- Pets", " - Cats", " - Dogs")),
  true_false("Under 1. you need three spaces to put a bullet inside the step.", True, "Three spaces line up the dash with the first letter after 1. and its space."),
  {"type": "fill", "ask": "Tigers and Lions are inside Cats. Which marks are missing?",
   "code": L("[[-]] Cats", "  [[-]] Tigers", "  [[-]] Lions", "[[-]] Birds"),
   "extra": ["##", "~~"],
   "explain": "Every item needs a dash. The two spaces put Tigers and Lions inside Cats."},
  {"type": "code", "title": "Spot the bug: outside the step",
   "html": "<p>Eggs and sugar should be <strong>inside</strong> step 1. Press Run and look at the page, then fix the spaces.</p>",
   "starter": L("# Cake", "", "1. Mix these:", "  - eggs", "  - sugar", "2. Bake the cake."),
   "hint": "Press Show spaces. There are two dots before each dash, but a list under 1. needs three.",
   "checks": [count("ol > li > ul > li:nth-child(2)", "Eggs and sugar are inside step 1", "Put three spaces before <code>- eggs</code> and before <code>- sugar</code>."),
              count("ol", "There is one numbered list", "The numbered list is split in two. Check the spaces before each dash.", 1, 1), VALID],
   "solution": L("# Cake", "", "1. Mix these:", "   - eggs", "   - sugar", "2. Bake the cake.")},
  {"type": "code", "title": "Your turn: school subjects",
   "html": "<p>Make a list of two or more school subjects. <strong>Inside</strong> one of them, add a list of two or more things you learn.</p>",
   "starter": L("# My Subjects", "", "- Science", "- Art"),
   "hint": "Go to the end of the Science line and press Enter. Type two spaces, a dash, a space and the first thing you learn.",
   "checks": [count("ul:not(li ul) > li:nth-child(2)", "Has at least two subjects", "Keep two or more subjects that start with <code>- </code>, with no spaces before the dash."),
              count("ul > li > ul > li:nth-child(2)", "One subject has a list of two or more things inside it", "Under a subject, add two lines that each start with two spaces, then <code>- </code>."), VALID],
   "solution": L("# My Subjects", "", "- Science", "  - Space", "  - Plants", "- Art")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "quotes-and-lines", "title": "Quotes and Dividing Lines",
 "summary": "Show someone's words as a quote, and split a page with a line.",
 "steps": [
  {"type": "learn", "title": "Show someone's words",
   "html": "<p>A <strong>quote</strong> is something that another person said or wrote. Start the line with <code>&gt;</code>.</p><!--term-->"
           "<p>The page moves the quote in a little and puts a bar beside it, so readers can see that the words are not yours. Say who the words are from.</p>"
           "<p>If the quote has more than one line, start each line with <code>&gt;</code>.</p>",
   "terms": [T["Quote"]],
   "image": img("md-quote", ALT["quote"]),
   "code": L("Our coach said:", "", "> Well done, team!", "", "We won 3 to 1."),
   "after": "<ul><li>Try it. The quote has a bar on its left.</li><li>Change the quote to something your friend might say, and press Run.</li></ul>",
   "cheat": [{"code": "> Well done, team!", "say": "> at the start of a line makes a quote."}]},
  quiz("Which mark starts a quote?", [">", "<", "-", "\""], 2, "The > sign at the start of a line makes a quote. The point of the sign faces the words."),
  {"type": "learn", "title": "Draw a line across the page",
   "html": "<p>A <strong>dividing line</strong> shows that one part has ended and a new part starts. Type three dashes, <code>---</code>, on their own line.</p><!--term-->"
           "<p>Leave a <strong>blank line above</strong> the dashes. If they are straight under some text, Markdown thinks that you want a heading, and the text gets big.</p>",
   "terms": [T["Dividing line"]],
   "image": img("md-dividing-line", ALT["line"]),
   "code": L("Part one", "", "---", "", "Part two"),
   "after": "<ul><li>Try it. There is a line between the two parts.</li><li>Delete the blank line above <code>---</code> and press Run. Part one turns into a heading, and the line is gone.</li></ul>",
   "cheat": [{"code": "Part one\n\n---\n\nPart two", "say": "A blank line, then ---, makes a dividing line."}],
   "remember": REM[6]},
  quiz(PREDICT, ["Hello as a heading, with no line under it", "Hello as normal text, with a line under it", "Hello, then three dashes as text", "Hello as a quote, with a line under it"], 0,
       "The dashes are straight under Hello, so they turn it into a heading. A blank line above --- makes a line.", predict=True, code=L("Hello", "---", "Bye")),
  true_false("A quote shows words that someone else said or wrote.", True, "The bar beside a quote tells readers that the words come from another person."),
  {"type": "fill", "ask": "Complete the Markdown to make a quote, then a dividing line.",
   "code": L("[[>]] I love this song.", "", "[[---]]", "", "Next week: jazz."),
   "extra": ["<", "##", "~~"],
   "explain": "> starts the quote. --- with a blank line above it draws the line."},
  {"type": "code", "title": "Spot the bug: a surprise heading",
   "html": "<p>There should be a <strong>line</strong> between the two sentences, and the first sentence should be normal text. Press Run to see what is wrong, then fix it.</p>",
   "starter": L("# News", "", "The pool is open.", "---", "The gym is closed."),
   "hint": "Put the cursor at the end of the first sentence and press Enter to add a blank line.",
   "checks": [count("hr", "There is a dividing line", "Add a blank line above <code>---</code>.", 1, 1),
              has("p", "The pool is open", "The pool is open. is normal text", "Leave a blank line between this sentence and <code>---</code>."), VALID],
   "solution": L("# News", "", "The pool is open.", "", "---", "", "The gym is closed.")},
  {"type": "code", "title": "Your turn: a film review",
   "html": "<p>Finish this film review:</p><ul><li>After the sentence, add a <strong>dividing line</strong>.</li><li>Under the line, add a <strong>quote</strong> from someone who saw the film. You can make it up.</li></ul>",
   "starter": L("# Space Dogs", "", "This film is very funny."),
   "hint": "Leave a blank line and type ---. Leave another blank line, then type > and the quote.",
   "checks": [ONE_TITLE, has("p", "This film is very funny", "The sentence is still normal text", "Leave a blank line between the sentence and <code>---</code>."),
              count("hr", "Has a dividing line", "Leave a blank line, then type <code>---</code> on its own line."),
              count("hr ~ blockquote p", "Has a quote under the line", "Under the line, start a new line with <code>&gt;</code> and write the quote."), VALID],
   "solution": L("# Space Dogs", "", "This film is very funny.", "", "---", "", "> I laughed all day!")},
 ]})

# ---------- Lesson 7 ----------
NEED = r"^ {0,3}##[ \t]+You need.*\n" + r"(?:(?! {0,3}##[ \t]).*\n)*? {0,1}[-*+][ \t]+\S.*\n" * 3
STEPS = r"^ {0,3}##[ \t]+Steps.*\n(?:(?! {0,3}##[ \t]).*\n)*? {0,3}\d+[.)][ \t]+\S"

lessons.append({"id": "section-2-quiz-and-project", "title": "Quiz and Project: Recipe Card",
 "summary": "Check what you know about text, lists, quotes and lines, then write a recipe card.",
 "steps": [
  quiz("Which one makes the word hot bold?", ["**hot**", "*hot*", "~~hot~~", "** hot **"], 1, "Bold needs two stars at both ends, with no space just inside them."),
  quiz("How do you show a # at the start of a line, without making a heading?", ["Type \\ before it", "Type ~~ before it", "Type a space before it", "Type it two times"], 3, "A backslash straight before a mark shows the mark as normal text."),
  quiz("Your page shows -Milk as normal text. What is wrong?", ["There is no space after the dash", "There is no number", "There is no full stop", "The dash should be a star"], 0, "A bullet needs a mark and then a space, as in - Milk."),
  quiz("You type a list with the numbers 1, 1 and 1. What does the page show?", ["1, 2, 3", "1, 1, 1", "Three bullets", "Normal text"], 2, "The first number sets the start. After that, Markdown counts up by one."),
  quiz("How many spaces put a bullet inside step 1. of a numbered list?", ["3", "1", "2", "0"], 1, "Three spaces line up the dash with the first letter of the step."),
  true_false("--- straight under a line of text makes a dividing line.", False, "It turns the text into a heading. Leave a blank line above --- to get a dividing line."),
  {"type": "learn", "title": "Plan your recipe card",
   "html": "<p>Your project is a <strong>recipe card</strong> for any food you like. A recipe needs both kinds of list: bullets for the food you need, and numbers for the steps.</p>"
           "<p><strong>Stay safe:</strong> if you make the food, ask an adult before you use a hot pan, an oven or a sharp knife.</p>",
   "image": img("md-recipe-plan", ALT["recipe"]),
   "remember": REM[7]},
  {"type": "code", "title": "Project: Recipe card", "project": True,
   "html": "<p>Write the card. Do one job at a time, and press Run after each one.</p>"
           "<ol><li>Make the name of your food the title. Add two sections, in this order: <strong>You need</strong> and <strong>Steps</strong>.</li>"
           "<li>Under the title, write a line with one <strong>bold</strong> part and one <em>italic</em> part.</li>"
           "<li>In You need, write a bullet list with at least <strong>three</strong> items.</li>"
           "<li>Inside one of the bullets, add a list of <strong>two</strong> or more smaller items.</li>"
           "<li>In Steps, write a numbered list with at least <strong>three</strong> steps.</li>"
           "<li>At the end, add a <strong>dividing line</strong>, then a <strong>quote</strong> about the food.</li></ol>",
   "starter": L("Name of my food"),
   "hint": "Use # for the title and ## for You need and Steps. A line such as **Makes 4** and *very easy* does job 2. Put two spaces before the dash of each smaller item. Leave a blank line above ---.",
   "checks": [ONE_TITLE | {"label": "Job 1: Has one title"},
              lacks("name of my food", "Job 1: The title is the name of your food", "Change <code>Name of my food</code> to a real food, such as <code># Fruit Pancakes</code>."),
              has("h2", "You need", "Job 1: Has a section called You need", "Add the line <code>## You need</code>."),
              has("h2", "Steps", "Job 1: Has a section called Steps", "Add the line <code>## Steps</code>."),
              count("h1 ~ p strong", "Job 2: Has bold text", "Under the title, put <code>**</code> at both ends of some words."),
              count("h1 ~ p em", "Job 2: Has italic text", "Under the title, put one <code>*</code> at both ends of some words."),
              typed(NEED, "Job 3: Has at least three bullets under You need", "Under <code>## You need</code>, write three lines that start with <code>- </code>, with no spaces before the dash."),
              count("ul > li > ul > li:nth-child(2)", "Job 4: Has a list of two or more items inside a bullet", "Under one bullet, add two lines that start with two spaces, then <code>- </code>."),
              typed(STEPS, "Job 5: Has a numbered list under Steps", "Under <code>## Steps</code>, start a line with <code>1. </code>"),
              count("ol > li:nth-child(3)", "Job 5: The numbered list has at least three steps", "Write at least three steps, one on each line, with a number, a full stop and a space."),
              count("hr ~ blockquote p", "Job 6: Has a dividing line, then a quote", "At the end, leave a blank line, type <code>---</code>, leave another blank line, then start a line with <code>&gt;</code>."),
              VALID],
   "solution": L("# Fruit Pancakes", "", "**Makes 4** and *very easy*", "", "## You need", "", "- 1 banana", "- 2 eggs", "- Toppings", "  - honey", "  - berries", "",
                 "## Steps", "", "1. Mash the banana.", "2. Mix in the eggs.", "3. Ask an adult to fry it.", "", "---", "", "> Best breakfast ever!")},
 ]})

if __name__ == "__main__":
    save(2, lessons)
