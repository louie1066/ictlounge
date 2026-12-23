"""Builds content/markdown-course/section-6.json (Markdown Basic, Section 6 Final Project: Write a README). Run: python3 scripts/make_md_section6.py
Pattern and helpers: scripts/make_md_section5.py. Diagrams: make_md_diagrams.py (section_6). Notes: make_md_notes6.py reuses T, ALT and REM.
Key words, Remember boxes and the project: claude/markdown-course-section6-proposal.md (approved 23 Dec 2026).
Every code task saves as README.md ("save_as")."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import img, L, count, has, typed, lacks, quiz, true_false, VALID, ONE_TITLE, save   # noqa: E402
from make_md_section3 import part   # noqa: E402

ALT = {
    "parts": "A labelled README. The title is Dice Quest. Under it is a short description, A board game for two players. Then a heading, How to play, with two numbered steps, and a heading, Help, with a link. Labels name the title, description, heading, steps and link.",
    "reader": "A reader has two questions. What is it? The title and description answer this. How do I use it? The steps answer this.",
    "outline": "The outline of a README. The title, # Dice Quest, has two sections under it, ## How to play and ## Help. How to play has one smaller part, ### Winning.",
    "questions": "Three questions turned into headings. What do I need? becomes ## What you need. How do I start? becomes ## Getting started. Where can I get help? becomes ## Help.",
    "top": "The top of a README. A title, # Dice Quest, a blank line, then one sentence that says what the project is, A board game for two players.",
    "choose": "Three ways to show facts. Use a numbered list for steps in order, a table for facts in rows, and a picture with alt text to show what something looks like.",
    "checks": "Four checks before you share a README. Headings go down one level at a time. Pictures have alt text. Every link goes to the right place. The spelling is correct.",
    "broken": "A broken jump link. The link [Rules](#rule) points to #rule, but the heading ## Rules has the address #rules. Adding the s fixes the link.",
    "plan": "The plan for your README. A title and a description, a picture and a contents list, then ## Getting started with numbered steps, ## Features with a table and ## Help with a link.",
}

TOP = "# Dice Quest\n\nA board game for two players."
T = {
    "README": {"word": "README", "say": "A page that tells people what a project is and how to use it.", "eg": "README.md", "mark": "README"},
    "Project": {"word": "Project", "say": "Something you make, such as a game, an app or a club.", "eg": "# Dice Quest", "mark": "# Dice Quest"},
    "Reader": {"word": "Reader", "say": "The person who uses your README. They may know nothing about your project.", "eg": "A game for two players.", "mark": "A game for two players."},
    "Outline": {"word": "Outline", "say": "The list of headings, in order. It is the plan of your page.", "eg": "# Dice Quest\n## How to play\n## Rules", "mark": ["# Dice Quest", "## How to play", "## Rules"]},
    "Section": {"word": "Section", "say": "A part of the page that starts with a ## heading.", "eg": "## How to play", "mark": "## How to play"},
    "Description": {"word": "Description", "say": "One or two sentences under the title that say what the project is.", "eg": "A board game for two players.", "mark": "A board game for two players."},
    "Steps": {"word": "Steps", "say": "Instructions in order. Use a numbered list.", "eg": "1. Set up the board.", "mark": "1. "},
    "Credit": {"word": "Credit", "say": "Words that say who made something you used.", "eg": "Dice picture by Sam.", "mark": "by Sam"},
    "Proofread": {"word": "Proofread", "say": "To read your work slowly to find mistakes.", "eg": "Roll the dice too start.", "mark": "too"},
    "Broken link": {"word": "Broken link", "say": "A link that goes nowhere, or to the wrong place.", "eg": "[Rules](#rule)\n\n## Rules", "mark": "#rule"},
    "Test reader": {"word": "Test reader", "say": "A person who tries your steps to see if they work.", "eg": "1. Set up the board.", "mark": "1. Set up the board."},
}

REM = {
    1: ["A README says what your project is and how to use it.", "Write for someone who has never seen it.", "The file is usually called README.md."],
    2: ["Start with one <code>#</code> title.", "Use <code>##</code> for sections and <code>###</code> for parts inside them.", "Plan the headings before you write."],
    3: ["Say what the project is straight under the title.", "Use numbers for steps and a table for facts.", "Give every picture alt text.", "Use link words that say where the link goes."],
    4: ["Check heading order, alt text and every link.", "Ask a friend to follow your steps.", "The yellow box does not find spelling mistakes."],
    5: ["Plan, write, then check.", "Ask: could a new person use my project from this page?"],
}

PREDICT = "Predict what this page shows. Choose your answer, then run it to check."
# headings in order: no sub-heading without the level above it, and no section above the title
SKIPPED = "h3:not(h2 ~ h3), h4:not(h3 ~ h4), h5:not(h4 ~ h5), h6:not(h5 ~ h6), h2 ~ h1"
IN_ORDER = lambda label: count(SKIPPED, label, "Go down one level at a time: <code>#</code>, then <code>##</code>, then <code>###</code>.", 0, 0)
# a line of at least three words under the title: not a heading, list, quote, table, picture or link
DESCRIBED = r"^ {0,3}#[ \t]+.*\n\s*(?![#>|!\[]|[-+*][ \t]|\d+[.)][ \t])\S+[ \t]+\S+[ \t]+\S+"


def task(title, html, starter, hint, checks, solution, **more):
    return {"type": "code", "title": title, "html": html, "starter": starter, "hint": hint, "checks": checks + [VALID], "solution": solution, "save_as": "README.md", **more}


lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "what-a-readme-is", "title": "What a README Is",
 "summary": "Find out what a README is for and who reads it.",
 "steps": [
  {"type": "learn", "title": "The front page of a project",
   "html": "<p>A <strong>project</strong> is something you make, such as a game or an app.</p><!--term-->"
           "<p>A <strong>README</strong> is the page that says what the project is and how to use it. It is usually a file called <code>README.md</code>.</p><!--term-->"
           "<p>On websites such as GitHub, the README shows on the project's front page.</p>",
   "terms": [T["Project"], T["README"]],
   "image": img("md-readme-parts", ALT["parts"]),
   "code": L("# Dice Quest", "", "A board game for two players.", "", "## How to play", "", "1. Roll the dice.", "2. Move your counter."),
   "after": "<ul><li>Try it. This is a small README.</li><li>Add step 3 and press Run.</li></ul>",
   "cheat": [{"code": "# Name\n\nWhat it is.", "say": "The top of a README."}]},
  quiz("What is a README for?", ["To say what a project is and how to use it", "To hide the project's secrets", "To save passwords", "To make the project run faster"], 1, "A README helps a new person understand and use the project."),
  {"type": "learn", "title": "Think of your reader",
   "html": "<p>Your <strong>reader</strong> may know nothing about your project.</p><!--term-->"
           "<p>Answer two questions first: <strong>What is it?</strong> and <strong>How do I use it?</strong></p>",
   "terms": [T["Reader"]],
   "image": img("md-readme-reader", ALT["reader"]),
   "code": L("# Quest", "", "It is the one from last week."),
   "after": "<ul><li>Try it. A new reader cannot tell what Quest is.</li><li>Change the sentence so that it says what Quest is.</li></ul>",
   "remember": REM[1]},
  quiz("Who should you write a README for?", ["Someone who has never seen the project", "Only yourself", "Only your teacher", "Someone who made it with you"], 2, "A new reader needs the most help."),
  {"type": "fill", "ask": "Complete the top of the README.",
   "code": L("[[#]] Star Map", "", "An app that helps you find [[stars]]."),
   "extra": ["##", "-", "passwords"],
   "explain": "The title starts with one #. The sentence under it says what the app does."},
  true_false("A README is usually a file called README.md.", True, "Websites such as GitHub look for that name and show the page."),
  task("Spot the bug: the top of the page",
       "<p>The name should be the <strong>title</strong>, and the sentence should be normal text. Fix it.</p>",
       L("Chess Club", "", "# We play chess on Fridays."),
       "The # is on the wrong line.",
       [has("h1", "Chess Club", "Chess Club is the title", "Put <code>#</code> and a space before Chess Club."),
        has("p", "We play chess", "The sentence is normal text", "Delete the <code>#</code> before the sentence."), ONE_TITLE],
       L("# Chess Club", "", "We play chess on Fridays.")),
  task("Your turn: what is it?",
       "<p>Think of a game, app or club. You can make it up. Write its <strong>title</strong> and <strong>one sentence</strong> that says what it is.</p>",
       L(""),
       "Type # and the name. Leave a blank line, then write your sentence.",
       [ONE_TITLE, typed(DESCRIBED, "Has a sentence under the title", "Leave a blank line under the title, then write a sentence of at least three words.")],
       L("# Moon Garden", "", "A game about growing plants.")),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "plan-the-headings", "title": "Plan the Headings",
 "summary": "Choose your headings before you write the words.",
 "steps": [
  {"type": "learn", "title": "Make an outline",
   "html": "<p>An <strong>outline</strong> is the list of your headings, in order. It is your plan.</p><!--term-->"
           "<p>Each <strong>section</strong> starts with <code>##</code>. A smaller part inside it starts with <code>###</code>.</p><!--term-->",
   "terms": [T["Outline"], T["Section"]],
   "image": img("md-readme-outline", ALT["outline"]),
   "code": L("# Dice Quest", "", "## How to play", "", "### Winning", "", "## Help"),
   "after": "<ul><li>Try it. You see the plan with no words yet.</li><li>Add a section called <strong>Rules</strong>.</li></ul>",
   "cheat": [{"code": "# Name\n## Section\n### Part", "say": "A README outline."}]},
  quiz("Which line starts a new section?", ["## Setup", "# Setup", "### Setup", "Setup:"], 1, "## starts a section. # is only for the title."),
  {"type": "learn", "title": "Turn questions into headings",
   "html": "<p>Think about what your reader will ask. Each question can become a section, such as <strong>Getting started</strong> or <strong>Help</strong>.</p>",
   "image": img("md-readme-questions", ALT["questions"]),
   "code": L("# Star Map", "", "### Getting started", "", "### Help"),
   "after": "<ul><li>Try it. Read the yellow box. The page jumps a level.</li><li>Fix both headings and press Run.</li></ul>",
   "remember": REM[2]},
  quiz(PREDICT, ["A big title and a smaller heading", "Two titles of the same size", "Two lines of normal text", "A title and the marks ##"], 3, "# makes the title and ## makes a smaller section heading.", predict=True, code=L("# Robot Club", "", "## Meetings")),
  {"type": "fill", "ask": "Complete the outline.",
   "code": L("[[#]] Star Map", "", "[[##]] Getting started", "", "[[###]] On a phone"),
   "extra": ["####", "-", ">"],
   "explain": "One title, then a section, then a smaller part inside the section."},
  true_false("It helps to plan the headings before you write.", True, "A plan stops you from missing something."),
  task("Spot the bug: the outline",
       "<p>This page should have one title, <strong>Pet Diary</strong>, and two sections: <strong>Getting started</strong> and <strong>Help</strong>. Fix it.</p>",
       L("# Pet Diary", "", "#### Getting started", "", "# Help"),
       "Both sections need exactly two # signs.",
       [ONE_TITLE, has("h2", "Getting started", "Getting started is a section", "Use <code>##</code>."), has("h2", "Help", "Help is a section", "Use <code>##</code>.")],
       L("# Pet Diary", "", "## Getting started", "", "## Help")),
  task("Your turn: plan it",
       "<p>Plan a README for your idea: a <strong>title</strong> and at least <strong>three</strong> sections. No other words yet.</p>",
       L(""),
       "Type # and the name, then three lines that start with ##.",
       [ONE_TITLE, count("h2", "Has at least three sections", "Write three lines that start with <code>##</code> and a space.", 3), IN_ORDER("The headings are in order")],
       L("# Moon Garden", "", "## Getting started", "", "## Features", "", "## Help")),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "write-it", "title": "Write It",
 "summary": "Add a description, steps, facts, a picture and a link.",
 "steps": [
  {"type": "learn", "title": "Description and steps",
   "html": "<p>Put the <strong>description</strong> straight under the title. It says what the project is.</p><!--term-->"
           "<p>Write <strong>steps</strong> as a numbered list, one action on each line.</p><!--term-->",
   "terms": [T["Description"], T["Steps"]],
   "image": img("md-readme-top", ALT["top"]),
   "code": L("# Dice Quest", "", "A board game for two players.", "", "## Getting started", "", "1. Set up the board.", "2. Roll to go first."),
   "after": "<ul><li>Try it. Then add step 3.</li></ul>",
   "cheat": [{"code": "## Getting started\n\n1. First step.", "say": "Steps in a numbered list."}]},
  quiz("What is the best way to show steps?", ["A numbered list", "One long paragraph", "A dividing line", "A very big heading"], 2, "Numbers show the order."),
  {"type": "learn", "title": "Facts, pictures and links",
   "html": "<p>Use a table for facts and a picture to show what something looks like. Give the picture alt text.</p>"
           "<p>If you did not make the picture, give <strong>credit</strong>. Only use pictures that you are allowed to use.</p><!--term-->",
   "terms": [T["Credit"]],
   "image": img("md-readme-choose", ALT["choose"]),
   "code": L("![A rocket flying up](rocket.png)", "", "| Part | Number |", "|---|---|", "| Dice | 2 |", "", "[Read the rules](https://example.com/rules)"),
   "after": "<ul><li>Try it. Add one more row to the table.</li></ul>",
   "cheat": [{"code": "![Words](rocket.png)\n[Words](https://example.com)", "say": "A picture and a link."}],
   "remember": REM[3]},
  quiz(PREDICT, ["A numbered list: 1 and 2", "Two bullets", "One paragraph of text", "A table with two rows"], 0, "Lines that start with a number, a full stop and a space make a numbered list.", predict=True, code=L("1. Open the app.", "2. Tap Start.")),
  {"type": "fill", "ask": "Complete the picture and the link.",
   "code": L("[[!]][A silver robot](robot.png)", "", "[Read the guide][[(]]https://example.com)"),
   "extra": ["#", "[", "{"],
   "explain": "A picture starts with !. A link's address goes in round brackets."},
  true_false("You can copy any picture from the web into your README.", False, "Use your own pictures, or ones you are allowed to use, and give credit."),
  task("Spot the bug: hard to follow",
       "<p>Make the two actions a <strong>numbered list</strong>, and make <strong>this guide</strong> a working link.</p>",
       L("# Kite Kit", "", "Open the box. Tie the string.", "", "(this guide)[https://example.com]"),
       "Put each action on its own numbered line. Link words go in square brackets.",
       [count("ol > li", "Has two numbered steps", "Start each action with <code>1.</code> or <code>2.</code> on its own line.", 2),
        count('a[href="https://example.com"]', "The link works", "Write <code>[this guide](https://example.com)</code>.", 1)],
       L("# Kite Kit", "", "1. Open the box.", "2. Tie the string.", "", "[this guide](https://example.com)")),
  task("Your turn: how to start",
       "<p>Add a section called <strong>Getting started</strong> with at least <strong>three</strong> numbered steps, then <strong>one picture</strong> with alt text.</p>",
       L("# Moon Garden", "", "A game about growing plants.", ""),
       "Use ## Getting started, then 1. 2. 3. A picture looks like ![A red flower](star.svg).",
       [has("h2", "Getting started", "Has a Getting started section", "Add the line <code>## Getting started</code>."),
        count("ol > li", "Has at least three steps", "Write lines that start with <code>1.</code>, <code>2.</code> and <code>3.</code>", 3),
        count("img[alt]:not([alt=''])", "Has a picture with alt text", "Write <code>![words](star.svg)</code>.", 1)],
       L("# Moon Garden", "", "A game about growing plants.", "", "## Getting started", "", "1. Pick a seed.", "2. Plant it.", "3. Water it.", "", "![A gold star](star.svg)"),
       pictures=True),
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "check-it", "title": "Check It",
 "summary": "Find spelling mistakes, broken links and other problems before you share.",
 "steps": [
  {"type": "learn", "title": "Read it slowly",
   "html": "<p>To <strong>proofread</strong> is to read your work slowly to find mistakes.</p><!--term-->"
           "<p>The yellow box finds marks that did not work. It does <strong>not</strong> find spelling mistakes.</p>",
   "terms": [T["Proofread"]],
   "image": img("md-readme-checks", ALT["checks"]),
   "code": L("Role the dice too start."),
   "after": "<ul><li>Try it. No yellow box shows, but two words are wrong.</li><li>Fix both words.</li></ul>",
   "cheat": [{"code": "Check:\nheadings, alt text,\nlinks, spelling", "say": "Check before you share."}]},
  quiz("What can the yellow box NOT find?", ["A spelling mistake", "A jump link with no heading", "A picture with no alt text", "A table with no dash row"], 3, "Spelling is your job. Read slowly."),
  {"type": "learn", "title": "Click and test",
   "html": "<p>A <strong>broken link</strong> goes nowhere or to the wrong place. Click every link.</p><!--term-->"
           "<p>Then ask a <strong>test reader</strong> to follow your steps. Watch where they get stuck.</p><!--term-->",
   "terms": [T["Broken link"], T["Test reader"]],
   "image": img("md-readme-broken", ALT["broken"]),
   "code": L("[Rules](#rule)", "", "## Rules", "", "Take turns."),
   "after": "<ul><li>Try it. Read the yellow box.</li><li>Fix the link and press Run.</li></ul>",
   "remember": REM[4]},
  quiz("How can you find out if your steps work?", ["Ask someone to follow them", "Count the words", "Make the title bigger", "Add more pictures"], 1, "A test reader finds missing or unclear steps."),
  {"type": "fill", "ask": "Complete the jump link to the heading.",
   "code": L("[Get help]([[#get-help]])", "", "## Get help"),
   "extra": ["#Get help", "get-help", "#gethelp"],
   "explain": "A heading address is # then small letters, with - for each space."},
  true_false("If there is no yellow box, the page has no mistakes at all.", False, "Spelling, facts and missing steps need your own check."),
  task("Spot the bug: check the page",
       "<p>Fix <strong>three</strong> problems: a spelling mistake, a broken jump link and a heading at the wrong level.</p>",
       L("# Card Game", "", "[Rules](#rule)", "", "### Rules", "", "Shufle the cards."),
       "Read each line slowly. Check the address, the number of # signs and the spelling.",
       [count('a[href="#rules"]', "The jump link works", "The address is <code>#rules</code>.", 1), has("h2", "Rules", "Rules is a section", "Use <code>##</code>."),
        has("p", "Shuffle", "Shuffle is spelled correctly", "Shuffle has two f letters.")],
       L("# Card Game", "", "[Rules](#rules)", "", "## Rules", "", "Shuffle the cards.")),
  task("Spot the bug: before you share",
       "<p>Give the picture <strong>alt text</strong>, and change <strong>click here</strong> to words that say where the link goes.</p>",
       L("![](robot.png)", "", "[click here](https://example.com/help)"),
       "Write what the picture shows in the square brackets. Use link words such as Robot help page.",
       [count("img[alt]:not([alt=''])", "The picture has alt text", "Describe the picture between the square brackets.", 1),
        count('a[href="https://example.com/help"]', "The link is still there", "Keep the address.", 1),
        lacks(r"\[[ \t]*(click here|here)[ \t]*\]", "The link words say where it goes", "Change <code>click here</code> to words such as <code>Robot help page</code>.")],
       L("![A friendly robot](robot.png)", "", "[Robot help page](https://example.com/help)"), pictures=True),
 ]})

# ---------- Lesson 5 ----------
JOB = r"[ \t]*\d+[.)][ \t]+\S.*(?:\n|$)"
MORE = r"(?:(?! {0,3}##[ \t]).*\n)*?"
ROW = r"[ \t]*\|?[^|\n]*[^|\s][^|\n]*\|[^|\n]*[^|\s].*(?:\n|$)"
HEADS = r"[ \t]*\|?[ \t]*Feature[ \t]*\|[ \t]*What it does[ \t]*\|?[ \t]*\n[ \t]*\|?[ \t]*:?-+:?[ \t]*\|[ \t]*:?-+:?[ \t]*\|?[ \t]*\n"
SECTIONS = (("Getting started", "getting-started"), ("Features", "features"), ("Help", "help"))

lessons.append({"id": "section-6-quiz-and-project", "title": "Final Quiz and Project: Your README",
 "summary": "Answer questions from the whole course, write a README and print your certificate.",
 "certificate": True, "certificate_text": "and wrote a README in Markdown.",
 "steps": [
  quiz("Which line is a title?", ["# Star Map", "#Star Map", "Star Map #", "- Star Map"], 2, "One #, a space, then the words."),
  quiz("Which makes bold text on this site?", ["**Stop**", "*Stop*", "~~Stop~~", "`Stop`"], 1, "Two stars at each end."),
  quiz("Which one is a link?", ["[Help](https://example.com)", "(Help)[https://example.com]", "![Help](help.png)", "[Help] https://example.com"], 3, "Words in square brackets, then the address in round brackets."),
  quiz("What makes a table work?", ["A row of dashes under the headings", "A blank line between rows", "A # before each row", "Two stars in each cell"], 0, "The dash row turns the text into a table."),
  quiz("Which line makes a ticked box?", ["- [x] Done", "- [] Done", "[x] Done", "-[x]Done"], 2, "A dash, a space, [x], a space."),
  quiz("How do you start a new paragraph?", ["Leave a blank line", "Press the space bar twice", "Type a # sign", "Type a dash"], 1, "A blank line ends one paragraph."),
  quiz("Where does the description go?", ["Straight under the title", "At the very bottom", "Inside a table", "In a hidden comment"], 3, "The reader needs it first."),
  true_false("A code block starts and ends with three backticks.", True, "Those lines are the fences."),
  {"type": "fill", "ask": "Complete the README lines.",
   "code": L("[[##]] Help", "", "[[[Email the club]]](mailto:club@example.com)"),
   "extra": ["#", "(Email the club)", "###"],
   "explain": "A section starts with ##. Link words go in square brackets."},
  {"type": "fill", "ask": "Complete the table and the picture.",
   "code": L("| Key | Action |", "|[[---]]|---|", "| Up | Jump |", "", "![[[A gold star]]](star.svg)"),
   "extra": ["___", "===", "star.svg"],
   "explain": "Use dashes under the headings, and alt text in the square brackets."},
  {"type": "learn", "title": "Plan your README",
   "html": "<p>Your project is a <strong>README</strong> for a game, app or club. You can make it up.</p>"
           "<p><strong>Stay safe:</strong> do not type your real full name, address, email or any password.</p>",
   "image": img("md-readme-project", ALT["plan"]),
   "remember": REM[5]},
  task("Project: README for my project",
       "<p>Write your README. Do one job at a time, and press Run after each one.</p>"
       "<ol><li>Change the title to your project's name, and write one sentence under it.</li>"
       "<li>Add three sections: <strong>Getting started</strong>, <strong>Features</strong> and <strong>Help</strong>. Above them, add a contents list with a jump link to each.</li>"
       "<li>Add a <strong>picture</strong> with alt text of at least two words. Use <code>rocket.png</code>, <code>robot.png</code>, <code>star.svg</code> or your own.</li>"
       "<li>In Getting started, write at least <strong>three</strong> numbered steps.</li>"
       "<li>In Features, make a table with the headings <strong>Feature</strong> and <strong>What it does</strong>, and at least <strong>two</strong> rows.</li>"
       "<li>In Help, add a link with words that say where it goes.</li></ol>",
       L("# Name of my project"),
       "A jump link is - [Help](#help). A table needs | Feature | What it does | then |---|---| then your rows.",
       [ONE_TITLE | {"label": "Job 1: Has one title"},
        lacks("name of my project", "Job 1: The title has your project's name", "Change <code>Name of my project</code>."),
        typed(DESCRIBED, "Job 1: Has a description under the title", "Under the title, write a sentence of at least three words.")]
       + [has("h2", s, f"Job 2: Has a section called {s}", f"Add the line <code>## {s}</code>.") for s, _ in SECTIONS]
       + [count(f'h1 ~ :is(ul, ol) a[href="#{a}"]', f"Job 2: The contents list has a jump link to {s}", f"In a list under the title, add <code>- [{s}](#{a})</code>.", 1) for s, a in SECTIONS]
       + [typed(r"!\[\s*[^\[\]\s]+\s+[^\[\]\s][^\[\]]*\][(\[]", "Job 3: Has a picture with alt text", "Write <code>!</code>, at least two words in square brackets, then the file name in round brackets."),
          typed(part("Getting started", JOB + MORE + JOB + MORE + JOB), "Job 4: Getting started has three numbered steps", "Under <code>## Getting started</code>, write three numbered lines."),
          typed(part("Features", HEADS + ROW + ROW), "Job 5: Features has a table with two rows", "Under <code>## Features</code>, write the headings, the dash row and two full rows."),
          typed(part("Help", r".*(?<!!)\[[^\[\]]*[^\[\]\s][^\[\]]*\][(\[]"), "Job 6: Help has a link", "Under <code>## Help</code>, write <code>[words](https://example.com)</code>."),
          lacks(r"\[[ \t]*(click here|here)[ \t]*\]", "Job 6: The link words say where it goes", "Use words such as <code>Read the guide</code>, not <code>click here</code>."),
          IN_ORDER("The headings are in order")],
       L("# Star Map", "", "An app that helps you find stars.", "", "![A rocket in the sky](rocket.png)", "",
         "- [Getting started](#getting-started)", "- [Features](#features)", "- [Help](#help)", "",
         "## Getting started", "", "1. Open the app.", "2. Point it at the sky.", "3. Tap a star.", "",
         "## Features", "", "| Feature | What it does |", "|---|---|", "| Search | Finds a star |", "| Night | Dims the screen |", "",
         "## Help", "", "[Read the star guide](https://example.com/guide)"),
       project=True, pictures=True),
  {"type": "learn", "title": "What next?",
   "html": "<p>Well done! You finished Markdown Basic. You can now write a README that helps other people.</p>"
           "<ul><li>Go on to <a href=\"../html-course/index.html\">HTML Basic</a> to build web pages.</li>"
           "<li>Try <a href=\"../python-course/index.html\">Python Basic</a> to start coding.</li>"
           "<li>Write your own notes and README files in the <a href=\"../tools/markdown-editor.html\">Markdown Editor</a>.</li>"
           "<li>Use the <a href=\"../tools/html-css-js-editor.html\">HTML, CSS and JavaScript Editor</a> to make your own pages.</li></ul>"
           "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"},
 ]})

if __name__ == "__main__":
    save(6, lessons)
