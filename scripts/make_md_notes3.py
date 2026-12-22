"""Builds content/markdown-course/notes-3.json (Markdown Basic Section 3 notes; key word cards, alt text and Remember points come from
make_md_section3.py). Run: python3 scripts/make_md_notes3.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_md_notes1 as base   # noqa: E402
from make_md_notes1 import terms, im, task, save_notes   # noqa: E402
from make_md_section3 import T, ALT, REM, L, EX   # noqa: E402

base.T.update(T)       # terms() and im() look up their words and alt text here
base.ALT.update(ALT)

concepts = [
 {"id": "links", "lesson": "links", "title": "Links",
  "intro": "<p>A <strong>link</strong> opens another page when you click it. Put the words people click in square brackets, then the <strong>web address</strong> in round brackets, with no space between them. The page shows only the words. Start the address with <code>https://</code>, or the link goes to the wrong place.</p>",
  "terms": terms("Link", "Web address"),
  "steps": ["Type the words in square brackets, such as <code>[Bus times]</code>.", "Straight after <code>]</code>, type <code>(</code>.", "Paste the full address, then type <code>)</code>.", "Press Run and click the link to see where it goes."],
  "images": [im("md-link-parts", "link"), im("md-link-brackets", "brackets")],
  "example": {"title": "a link in a sentence", "intro": "<p>Click <strong>Try it</strong>. Add a second link after the sentence.</p>",
              "code": L(f"Look at the [map]({EX}/map)."),
              "explain": ["<code>[map]</code> holds the word people click.", "The round brackets hold the address, which does not show on the page."]},
  "mistakes": [{"wrong": f"(Map)[{EX}]", "why": "The brackets are the wrong way round.", "right": f"[Map]({EX})"},
               {"wrong": f"[Map] ({EX})", "why": "There is a space between the two brackets, so there is no link on the word Map.", "right": f"[Map]({EX})"},
               {"wrong": "[Map](www.example.com)", "why": "There is no https:// at the start, so the link goes to the wrong place.", "right": "[Map](https://www.example.com)"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Make a link", f"Make the word <strong>Shop</strong> a link to <code>{EX}/shop</code>.", L("Shop"), L(f"[Shop]({EX}/shop)"), "The words go in square brackets and the address goes in round brackets."),
    task("Medium", "Fix two links", "Both links are broken. Fix them.", L(f"(Songs)[{EX}/songs]", "", f"[Films] ({EX}/films)"), L(f"[Songs]({EX}/songs)", "", f"[Films]({EX}/films)"),
         "The first link had its brackets the wrong way round.", "The second link had a space between the brackets."),
    task("Challenge", "A bold link", f"Make <strong>Sale</strong> a link to <code>{EX}/sale</code>. Make it bold too.", L("Sale"), L(f"**[Sale]({EX}/sale)**"), "The stars go around the whole link, at both ends.")]},
 {"id": "good-link-words", "lesson": "good-link-words", "title": "Good link words",
  "intro": "<p>Good <strong>link words</strong> say where the link goes, even when you read only the link. This helps everyone, and it helps people who use a screen reader, an app that reads the page out loud. A full address with no brackets becomes an <strong>automatic link</strong>. Use one when people need to see the address.</p>",
  "terms": terms("Link words", "Automatic link"),
  "steps": ["Ask what people will find when they click.", "Use those words as the link, such as <code>[Bus times]</code>.", "Read only the link. If it does not make sense, change the words.", "To show a full address, type it with <code>https://</code> and no brackets."],
  "images": [im("md-link-words", "words")],
  "example": {"title": "good words and a full address", "intro": "<p>Click <strong>Try it</strong>. Delete <code>https://</code> from the last line and press Run to see what changes.</p>",
              "code": L(f"See the [match dates]({EX}/dates).", "", f"Our website: {EX}"),
              "explain": ["The words match dates say what the page is about.", "The last address starts with <code>https://</code>, so it is a link by itself."]},
  "mistakes": [{"wrong": f"[Click here]({EX}/bus)", "why": "The words do not say where the link goes.", "right": f"[Bus times]({EX}/bus)"},
               {"wrong": "Visit example.com", "why": "The address has no https://, so it stays as normal text in this course.", "right": f"Visit {EX}"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Better words", "This link goes to a page of pizza recipes. Change the link words.", L(f"[Click here]({EX}/pizza)"), L(f"[Pizza recipes]({EX}/pizza)"), "Your words can be different, but they must say what is on the page."),
    task("Medium", "Show the address", "Make the address on this poster a link by itself.", L("# Bake Sale", "", "example.com/cakes"), L("# Bake Sale", "", f"{EX}/cakes"), "A full address starts with <code>https://</code>."),
    task("Challenge", "Move the link", "Write this again as one short sentence. Make the words <strong>swimming times</strong> the link.", L("For swimming times,", f"[click here]({EX}/swim)."), L(f"Check the [swimming times]({EX}/swim)."), "The link words now make sense without the rest of the sentence.")]},
 {"id": "pictures", "lesson": "pictures", "title": "Pictures and alt text",
  "intro": "<p>A <strong>picture</strong> is written like a link, with <code>!</code> in front. The square brackets hold the <strong>alt text</strong>, which describes the picture for people who cannot see it. The round brackets hold the <strong>file name</strong>. Type the file name exactly, with the same capital letters and the same ending.</p>",
  "terms": terms("Picture", "Alt text", "File name"),
  "steps": ["Type <code>!</code>, then <code>[</code>.", "Say what is in the picture, then type <code>]</code>.", "Type the file name in round brackets, such as <code>(sunset.jpg)</code>.", "Press Run. If you see words and no picture, check the file name."],
  "images": [im("md-picture-parts", "picture"), im("md-alt-text", "alt")],
  "example": {"title": "a picture with a sentence", "intro": "<p>Click <strong>Try it</strong>. Change the picture to <code>rocket.png</code>, and change the alt text to match.</p>",
              "code": L("![Smiling blue robot](robot.png)", "", "My robot can dance."),
              "explain": ["The <code>!</code> shows the picture instead of a link.", "The alt text says what the robot looks like.", "The blank line starts a new paragraph under the picture."]},
  "mistakes": [{"wrong": "[Blue robot](robot.png)", "why": "There is no ! at the start, so you get a link to the file.", "right": "![Blue robot](robot.png)"},
               {"wrong": "![](robot.png)", "why": "There is no alt text, so some people will not know what the picture shows.", "right": "![Blue robot](robot.png)"},
               {"wrong": "![Blue robot](my robot.png)", "why": "There is a space in the file name. Rename the file with a dash, and use the new name.", "right": "![Blue robot](my-robot.png)"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Show the picture", "Change this link into a picture.", L("[Tall green tree](tree.png)"), L("![Tall green tree](tree.png)"), "The <code>!</code> goes straight before the first square bracket."),
    task("Medium", "Describe it", "Run this to see the picture. Then write better alt text.", L("![picture](sunset.jpg)"), L("![Sunset with a small boat](sunset.jpg)"), "Your words can be different. Say what is in the picture."),
    task("Challenge", "A picture that is a link", f"Make the rocket picture a link to <code>{EX}/space</code>.", L("![Red rocket](rocket.png)"), L(f"[![Red rocket](rocket.png)]({EX}/space)"), "The whole picture goes where the link words usually go, inside the square brackets.")]},
 {"id": "reference-links", "lesson": "reference-links", "title": "Reference links",
  "intro": "<p>A <strong>reference link</strong> keeps a long address out of your sentence. It has a short <strong>label</strong> in a second pair of square brackets. The <strong>address line</strong> has the same label, a colon and the address. It does not show on the page, so you can keep all of them at the bottom.</p>",
  "terms": terms("Reference link", "Label", "Address line"),
  "steps": ["Type the words in square brackets.", "Straight after them, type a label in square brackets, such as <code>[train]</code>.", "At the bottom, leave a blank line.", "Type the same label, a colon, a space and the address."],
  "images": [im("md-reference-link", "reference")],
  "example": {"title": "two links, one label", "intro": "<p>Click <strong>Try it</strong>. Change the address at the bottom and press Run. Click both links: they both change.</p>",
              "code": L("Visit the [zoo][zoo].", "", "Book your [zoo tickets][zoo].", "", f"[zoo]: {EX}/zoo"),
              "explain": ["Both links have the label <code>zoo</code>.", "The address is in one place, so it is easy to change."]},
  "mistakes": [{"wrong": f"[Zoo map][maps]\n\n[map]: {EX}", "why": "The labels are different: maps and map.", "right": f"[Zoo map][map]\n\n[map]: {EX}"},
               {"wrong": f"[Zoo map][map]\n\n[map] {EX}", "why": "There is no colon after the label in the address line.", "right": f"[Zoo map][map]\n\n[map]: {EX}"},
               {"wrong": f"[Zoo map][map]\n[map]: {EX}", "why": "There is no blank line above the address line, so it shows on the page.", "right": f"[Zoo map][map]\n\n[map]: {EX}"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add the address line", f"Add an address line for the label <strong>menu</strong>. The address is <code>{EX}/menu</code>.", L("Read the [menu][menu]."), L("Read the [menu][menu].", "", f"[menu]: {EX}/menu"), "Leave a blank line, then type the label, a colon and the address."),
    task("Medium", "Fix the address line", "The brackets show on the page. Find the two mistakes in the last line.", L("See the [boat times][boat].", "", f"[boats] {EX}/boat"), L("See the [boat times][boat].", "", f"[boat]: {EX}/boat"), "The label must be <code>boat</code> in both places.", "A colon goes after the label."),
    task("Challenge", "A picture with a label", "Pictures can use labels too. Add the address line, so that the picture shows. The file is <code>tree.png</code>.", L("![Tall green tree][tree]"), L("![Tall green tree][tree]", "", "[tree]: tree.png"), "The address line holds the file name instead of a web address.")]},
 {"id": "jump-links", "lesson": "jump-links", "title": "Jump links",
  "intro": "<p>A <strong>jump link</strong> goes to a heading on the same page. Its address is the <strong>heading address</strong>: <code>#</code>, then the heading in small letters, with <code>-</code> for each space and no marks such as <code>?</code>. A <strong>contents list</strong> is a list of jump links near the top. Jump links work in many apps, but not in all of them.</p>",
  "terms": terms("Jump link", "Heading address", "Contents list"),
  "steps": ["Find the heading, such as <code>## Where to eat?</code>", "Write its words in small letters, with no <code>?</code>.", "Change each space to <code>-</code> and put <code>#</code> at the start.", "Put this in the round brackets: <code>[Where to eat](#where-to-eat)</code>."],
  "images": [im("md-heading-address", "heading"), im("md-jump-link", "jump")],
  "example": {"title": "a short contents list", "intro": "<p>Click <strong>Try it</strong>. Add a section called <code>## How to play</code>, and add its jump link to the list.</p>",
              "code": L("# Card Games", "", "- [What you need](#what-you-need)", "", "## What you need", "", "A pack of cards."),
              "explain": ["The heading What you need has the address <code>#what-you-need</code>.", "The address has one <code>#</code>, even when the heading has two."]},
  "mistakes": [{"wrong": "[Eat](#Where-To-Eat)\n\n## Where to eat", "why": "The address has capital letters. Use small ones.", "right": "[Eat](#where-to-eat)\n\n## Where to eat"},
               {"wrong": "[Eat](#where to eat)\n\n## Where to eat", "why": "The address has spaces, so the brackets show on the page.", "right": "[Eat](#where-to-eat)\n\n## Where to eat"},
               {"wrong": "[Eat](##where-to-eat)\n\n## Where to eat", "why": "The address has two # signs. Use only one.", "right": "[Eat](#where-to-eat)\n\n## Where to eat"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Jump to Food", "Make the first line a jump link to the heading.", L("Food", "", "## Food"), L("[Food](#food)", "", "## Food"), "The address has a small f."),
    task("Medium", "The heading changed", "The heading has new words, so the link does not work. Fix the link.", L("[Prices](#prices)", "", "## How much is it?"), L("[Prices](#how-much-is-it)", "", "## How much is it?"), "The address must match the heading. The link words can stay the same."),
    task("Challenge", "Make a contents list", "Add a contents list with a link to each heading.", L("# My Club", "", "## When we meet", "", "## What we do"), L("# My Club", "", "- [When we meet](#when-we-meet)", "- [What we do](#what-we-do)", "", "## When we meet", "", "## What we do"), "Each bullet holds one jump link.")]},
]

if __name__ == "__main__":
    save_notes(3, "Section 3 Notes: Links and Pictures",
               "Detailed notes for Section 3 of Markdown Basic: links, good link words, automatic links, pictures and alt text, reference links, jump links and contents lists, with diagrams, examples, common mistakes and practice tasks.", concepts)
