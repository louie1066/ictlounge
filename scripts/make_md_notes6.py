"""Builds content/markdown-course/notes-6.json (Markdown Basic Section 6 notes; key word cards, alt text and Remember points come from
make_md_section6.py). Run: python3 scripts/make_md_notes6.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_md_notes1 as base   # noqa: E402
from make_md_notes1 import terms, im, task, save_notes   # noqa: E402
from make_md_section6 import T, ALT, REM, L   # noqa: E402

base.T.update(T)       # terms() and im() look up their words and alt text here
base.ALT.update(ALT)

concepts = [
 {"id": "what-a-readme-is", "lesson": "what-a-readme-is", "title": "What a README is",
  "intro": "<p>A <strong>README</strong> is the page that says what a <strong>project</strong> is and how to use it. Your <strong>reader</strong> may be seeing the project for the first time.</p>",
  "terms": terms("README", "Project", "Reader"),
  "steps": ["Think about who will read it.", "Type <code>#</code> and the project's name.", "Under it, say what the project is.", "Save the file as <code>README.md</code>."],
  "images": [im("md-readme-parts", "parts"), im("md-readme-reader", "reader")],
  "example": {"title": "a small README", "intro": "<p>Click <strong>Try it</strong>. Change it so that it is about your own game.</p>",
              "code": L("# Word Hunt", "", "A word game for four.", "", "## How to play", "", "1. Pick a letter.", "2. Write a word."),
              "explain": ["The title is the game's name.", "The first sentence says what it is.", "The steps say how to play."]},
  "mistakes": [{"wrong": "#Word Hunt", "why": "There is no space after the #.", "right": "# Word Hunt"},
               {"wrong": "Word Hunt\nA word game.", "why": "There is no title, and the two lines run together.", "right": "# Word Hunt\nA word game."},
               {"wrong": "# Word Hunt\n# A word game.", "why": "The sentence is not a title.", "right": "# Word Hunt\nA word game."}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Make the title", "Make the name the title.", L("Bike Club"), L("# Bike Club"), "Add # and a space."),
    task("Medium", "Say what it is", "Make the second line normal text.", L("# Bike Club", "## We ride on Sunday."), L("# Bike Club", "We ride on Sunday."), "Delete the # signs."),
    task("Challenge", "Answer two questions", "Put the last two lines under a section called <strong>How to join</strong>, as steps.", L("# Bike Club", "Bring a bike.", "Meet at the gate."), L("# Bike Club", "## How to join", "1. Bring a bike.", "2. Meet at the gate."), "Add a ## heading and number the lines.")]},
 {"id": "plan-the-headings", "lesson": "plan-the-headings", "title": "Plan the headings",
  "intro": "<p>Write an <strong>outline</strong> before the words. Each <strong>section</strong> answers one of your reader's questions.</p>",
  "terms": terms("Outline", "Section"),
  "steps": ["Write the title with <code>#</code>.", "List your reader's questions.", "Turn each question into a <code>##</code> heading.", "Use <code>###</code> only inside a section."],
  "images": [im("md-readme-outline", "outline"), im("md-readme-questions", "questions")],
  "example": {"title": "an outline", "intro": "<p>Click <strong>Try it</strong>. Add one more section.</p>",
              "code": L("# Plant Pal", "", "## What you need", "", "## Getting started", "", "## Help"),
              "explain": ["There is one title.", "Each section uses two # signs."]},
  "mistakes": [{"wrong": "# Plant Pal\n### Help", "why": "The heading jumps a level.", "right": "# Plant Pal\n## Help"},
               {"wrong": "# Plant Pal\n# Help", "why": "A page has one title.", "right": "# Plant Pal\n## Help"},
               {"wrong": "# Plant Pal\n##Help", "why": "There is no space after ##.", "right": "# Plant Pal\n## Help"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Make a section", "Make <strong>Help</strong> a section.", L("# Robot", "Help"), L("# Robot", "## Help"), "Add ## and a space."),
    task("Medium", "Fix the levels", "Fix both headings.", L("# Robot", "#### Parts", "# Help"), L("# Robot", "## Parts", "## Help"), "Both are sections."),
    task("Challenge", "A part inside", "Make <strong>Wheels</strong> a smaller part inside <strong>Parts</strong>.", L("# Robot", "## Parts", "Wheels"), L("# Robot", "## Parts", "### Wheels"), "Use three # signs.")]},
 {"id": "write-it", "lesson": "write-it", "title": "Write it",
  "intro": "<p>Start with the <strong>description</strong>. Then add <strong>steps</strong>, a table, a picture and links where they help. Give <strong>credit</strong> for things that other people made.</p>",
  "terms": terms("Description", "Steps", "Credit"),
  "steps": ["Write the description under the title.", "Write the steps as a numbered list.", "Put facts in a table.", "Add a picture with alt text.", "Add links with clear words."],
  "images": [im("md-readme-top", "top"), im("md-readme-choose", "choose")],
  "example": {"title": "steps and a table", "intro": "<p>Click <strong>Try it</strong>. Add a row to the table.</p>",
              "code": L("## Getting started", "", "1. Open the app.", "2. Tap Start.", "", "## Features", "", "| Button | Job |", "|---|---|", "| Start | Begins |"),
              "explain": ["The numbers show the order.", "The table gives the facts at a glance."]},
  "mistakes": [{"wrong": "Open it. Tap Start.", "why": "Steps in one line are hard to follow.", "right": "1. Open it.\n2. Tap Start."},
               {"wrong": "![](star.svg)", "why": "There is no alt text.", "right": "![A gold star](star.svg)"},
               {"wrong": "(Guide)[https://a.com]", "why": "The brackets are the wrong way round.", "right": "[Guide](https://a.com)"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Number the steps", "Make a numbered list.", L("Sit down.", "Log in."), L("1. Sit down.", "2. Log in."), "Start each line with a number and a full stop."),
    task("Medium", "Give credit", "Under the picture, add the credit <strong>Picture by Ana.</strong> as its own paragraph.", L("![A star](star.svg)"), L("![A star](star.svg)", "", "Picture by Ana."), "Leave a blank line first."),
    task("Challenge", "Make a table", "Turn these two facts into a table.", L("Players: 2", "Time: 10"), L("| Players | Time |", "|---|---|", "| 2 | 10 |"), "Headings, dash row, then the facts.")]},
 {"id": "check-it", "lesson": "check-it", "title": "Check it",
  "intro": "<p><strong>Proofread</strong> your page, look for a <strong>broken link</strong> and ask a <strong>test reader</strong> to try your steps. The yellow box does not find spelling mistakes.</p>",
  "terms": terms("Proofread", "Broken link", "Test reader"),
  "steps": ["Read the page slowly, one line at a time.", "Check that the headings go down one level at a time.", "Check that each picture has alt text.", "Click every link.", "Ask a friend to follow your steps."],
  "images": [im("md-readme-checks", "checks"), im("md-readme-broken", "broken")],
  "example": {"title": "a checked page", "intro": "<p>Click <strong>Try it</strong>. Click the jump link.</p>",
              "code": L("# Quiz Night", "", "[Rules](#rules)", "", "## Rules", "", "No phones."),
              "explain": ["The link address matches the heading.", "The heading is one level below the title."]},
  "mistakes": [{"wrong": "[Rules](#Rules)\n\n## Rules", "why": "A heading address uses small letters.", "right": "[Rules](#rules)\n\n## Rules"},
               {"wrong": "Bring you're own pen.", "why": "The spelling is wrong: it should be your.", "right": "Bring your own pen."},
               {"wrong": "[here](https://a.com)", "why": "The words do not say where the link goes.", "right": "[Club page](https://a.com)"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Proofread", "Fix the spelling.", L("Shake the dise."), L("Shake the dice."), "Read one word at a time."),
    task("Medium", "Mend the link", "Make the jump link work.", L("[Map](#maps)", "", "## Map"), L("[Map](#map)", "", "## Map"), "The address must match the heading."),
    task("Challenge", "Three problems", "Fix the level, the link words and the spelling.", L("# Fair", "### Stals", "[here](https://a.com)"), L("# Fair", "## Stalls", "[Fair map](https://a.com)"), "Check headings, links, then words.")]},
]

if __name__ == "__main__":
    save_notes(6, "Section 6 Notes: Write a README",
               "Detailed notes for Section 6 of Markdown Basic: what a README is, planning headings, writing it and checking it, with diagrams, examples, common mistakes and practice tasks.", concepts)
