"""Builds content/markdown-course/notes-1.json (Markdown Basic Section 1 notes; key word cards, alt text and Remember points come from
make_md_section1.py). Run: python3 scripts/make_md_notes1.py
Later sections: from make_md_notes1 import terms, im, task, save_notes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import T, ALT, REM, MC, L   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"markdown-course/{name}.svg", "alt": ALT[key]}


def task(level, title, text, start, end, *explain):
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": start, "solution": end,
            "explain": '<ul class="pc-points">' + "".join(f"<li>{e}</li>" for e in explain) + "</ul>"}


concepts = [
 {"id": "what-markdown-is", "lesson": "what-markdown-is", "title": "What Markdown is",
  "intro": "<p><strong>Markdown</strong> is a simple way to format text. You type plain text and add small marks, and the marks turn it into a finished page. The file ends in <strong>.md</strong> and holds only letters, numbers and symbols, so almost any app can open it. The marks do not show on the finished page.</p>",
  "terms": terms("Markdown", "Plain text", "Mark", "Preview", ".md file"),
  "steps": ["Type your text in the editor.", "Add a mark where you want formatting, such as <code>#</code> and a space for a heading.",
            "Press <strong>Run</strong>. The preview shows the finished page.", "Look for marks that still show on the page. They are the ones to fix."],
  "images": [im("md-text-to-page", "page")],
  "example": {"title": "a heading and a sentence", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the words.</p>",
              "code": L("# Chess Club", "", "We play on Fridays."),
              "explain": ["The <code>#</code> makes Chess Club a heading.", "The sentence has no mark, so it is normal text."]},
  "mistakes": [{"wrong": "Chess Club", "why": "There is no mark, so this is normal text and not a heading.", "right": "# Chess Club"},
               {"wrong": "notes.txt", "why": "A Markdown file has a name that ends in .md, so apps know what is inside.", "right": "notes.md"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Make a heading", "Make <strong>Robots</strong> a heading.", L("Robots", "", "Robots can help people."), L("# Robots", "", "Robots can help people."),
         "Type <code>#</code> and a space at the start of the line."),
    task("Medium", "Add a sentence", "Write a sentence under the heading. Leave an empty line first.", L("# The Sea"), L("# The Sea", "", "Whales live in the sea."), "Your sentence can be different."),
    task("Challenge", "A page from nothing", "Write a page about a film, with a heading and one sentence.", L(""), L("# Space Cats", "", "The cats fly to Mars."), "Your film can be real or made up.")]},
 {"id": "headings", "lesson": "headings", "title": "Headings",
  "intro": "<p>A <strong>heading</strong> names the part below it. Start the line with one to six <code>#</code> signs, then a <strong>space</strong>, then the words. The number of signs is the <strong>heading level</strong>. Level 1 is the biggest and level 6 is the smallest.</p>",
  "terms": terms("Heading", "Heading level"),
  "steps": ["Go to the start of a new line.", "Type <code>#</code> for the biggest heading, or more signs for a smaller one.", "Type a space.", "Type the heading and press Enter."],
  "images": [im("md-heading-levels", "levels"), im("md-heading-space", "space")],
  "example": {"title": "two levels", "intro": "<p>Click <strong>Try it</strong>. Add one more <code>#</code> to the second heading and press Run.</p>",
              "code": L("# Animals", "", "## Birds", "", "Most birds can fly."),
              "explain": ["Animals has one <code>#</code>, so it is level 1.", "Birds has two, so it is level 2 and a bit smaller."]},
  "mistakes": [{"wrong": "#Animals", "why": "There is no space after the #, so the # shows on the page.", "right": "# Animals"},
               {"wrong": "####### Birds", "why": "Seven signs are too many. There are only six levels.", "right": "###### Birds"},
               {"wrong": "Animals #", "why": "The mark goes at the start of the line, not at the end.", "right": "# Animals"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Fix the space", "The <code>#</code> shows on the page. Fix it.", L("#Weather"), L("# Weather"), "A heading needs a space after the <code>#</code>."),
    task("Medium", "Make it smaller", "Change <strong>Rain</strong> to a level 2 heading.", L("# Weather", "", "# Rain"), L("# Weather", "", "## Rain"), "Level 2 has two <code>#</code> signs."),
    task("Challenge", "All six", "Write six headings, one for each level, from the biggest to the smallest.", L("# One"), L("# One", "## Two", "### Three", "#### Four", "##### Five", "###### Six"),
         "Each line has one more <code>#</code> than the line above it.")]},
 {"id": "headings-in-order", "lesson": "headings-in-order", "title": "Headings in order",
  "intro": "<p>Headings show how a page is built. Use one <strong>title</strong> with <code>#</code>. Start each section with <code>##</code>, and each <strong>sub-section</strong> inside it with <code>###</code>. Go down one level at a time. This helps every reader, and people who use a screen reader, a program that reads the page aloud, can find their way by the headings.</p>",
  "terms": terms("Title", "Sub-section"),
  "steps": ["Write the title with one <code>#</code>.", "List the main parts of the page. Give each one <code>##</code>.", "If a part is big, split it. Give each smaller part <code>###</code>.",
            "Read only the headings. They should tell you what the page is about."],
  "images": [im("md-heading-outline", "outline"), im("md-heading-skip", "skip")],
  "example": {"title": "a plan for a page", "intro": "<p>Click <strong>Try it</strong>. Add a new section called Winter at the end.</p>",
              "code": L("# The Year", "", "## Spring", "", "### March", "", "### April", "", "## Summer"),
              "explain": ["The Year is the title.", "March and April are sub-sections of Spring.", "Summer goes back up to <code>##</code>, because it is a new section."]},
  "mistakes": [{"wrong": "# The Year\n# Spring", "why": "A page has only one title. Spring is a section.", "right": "# The Year\n## Spring"},
               {"wrong": "# The Year\n### March", "why": "This jumps over ##. Go down one level at a time.", "right": "# The Year\n## Spring\n### March"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "One title", "This page has two titles. Make <strong>Rules</strong> a section.", L("# Chess", "", "# Rules"), L("# Chess", "", "## Rules"), "Only the first heading has one <code>#</code>."),
    task("Medium", "Fix the jump", "Make <strong>Dogs</strong> a section, and keep <strong>Puppies</strong> as a sub-section inside it.", L("# Pets", "", "##### Dogs", "", "### Puppies"),
         L("# Pets", "", "## Dogs", "", "### Puppies"), "The levels now go 1, 2, 3."),
    task("Challenge", "Plan a school page", "Plan the headings for a page about a school: a title, three sections, and two sub-sections inside one of them.", L("# Hill School"),
         L("# Hill School", "", "## Lessons", "", "### Maths", "", "### Art", "", "## Clubs", "", "## Lunch"), "Your sections can be different.")]},
 {"id": "paragraphs", "lesson": "paragraphs", "title": "Paragraphs",
  "intro": "<p>A <strong>paragraph</strong> is one or more sentences about the same idea. It needs no mark. Leave a <strong>blank line</strong> to start a new one. If you press Enter only once, Markdown joins the two lines, and there is no error message to warn you.</p>",
  "terms": terms("Paragraph", "Blank line"),
  "steps": ["Type your first paragraph.", "Press Enter <strong>twice</strong>, so there is an empty line.", "Type the next paragraph.", "Press Run and look for a gap between them."],
  "images": [im("md-blank-line", "blank")],
  "example": {"title": "two ideas", "intro": "<p>Click <strong>Try it</strong>. Delete the blank line and press Run to see the lines join up.</p>",
              "code": L("The sun is a star.", "", "The moon goes round Earth."),
              "explain": ["The blank line makes two paragraphs.", "More blank lines do not make a bigger gap."]},
  "mistakes": [{"wrong": "The sun is hot.\nThe moon is cold.", "why": "There is no blank line, so the page shows one paragraph.", "right": "The sun is hot.\n\nThe moon is cold."},
               {"wrong": "    The sun is hot.", "why": "Four spaces at the start of a line make a box of code. Do not indent a paragraph.", "right": "The sun is hot."}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Split it", "Make two paragraphs.", L("Tea is hot.", "Ice is cold."), L("Tea is hot.", "", "Ice is cold."), "The blank line goes between the two sentences."),
    task("Medium", "Two and one", "Keep the first two sentences together, and put the last one in a new paragraph.", L("Rex is a dog.", "He is brown.", "Mia is a cat."),
         L("Rex is a dog.", "He is brown.", "", "Mia is a cat."), "The first two lines join up, because they have no blank line between them."),
    task("Challenge", "A short story", "Write a title and three short paragraphs: a start, a middle and an end.", L("# The Lost Key"),
         L("# The Lost Key", "", "Ana lost her key.", "", "She looked in the park.", "", "It was in her shoe."), "There is a blank line before every paragraph.")]},
 {"id": "line-breaks", "lesson": "line-breaks", "title": "Line breaks",
  "intro": "<p>A <strong>line break</strong> starts a new line in the same paragraph, with no gap. Use it for an address, opening times or a poem. Type a <strong>backslash</strong> <code>\\</code> at the very end of the line, or two spaces. The backslash is easier, because you can see it.</p>",
  "terms": terms("Line break", "Backslash"),
  "steps": ["Type the first line.", "Type <code>\\</code> straight after the last letter or full stop.", "Press Enter once and type the next line.",
            "Leave out the <code>\\</code> on the last line, because nothing comes after it."],
  "images": [im("md-line-break", "break"), im("md-two-spaces", "spaces")],
  "example": {"title": "an address", "intro": "<p>Click <strong>Try it</strong>. Add a third line to the address. Remember the <code>\\</code> after Oakby.</p>",
              "code": L("The Toy Shop\\", "8 Lake Road\\", "Oakby"),
              "explain": ["The first two lines end with <code>\\</code>.", "The page shows three lines with no gaps."]},
  "mistakes": [{"wrong": "8 Lake Road/\nOakby", "why": "This is a forward slash. It shows on the page and the lines join up.", "right": "8 Lake Road\\\nOakby"},
               {"wrong": "8 Lake Road\\\n\nOakby", "why": "The blank line starts a new paragraph, so the \\ has nothing to do and shows on the page.", "right": "8 Lake Road\\\nOakby"},
               {"wrong": "8 Lake Road\nOakby", "why": "There is nothing at the end of the line, so the two lines join up.", "right": "8 Lake Road\\\nOakby"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Two lines", "Put the two parts on two lines, with no gap.", L("Name: Sam", "Age: 13"), L("Name: Sam\\", "Age: 13"), "Only the first line needs a <code>\\</code>."),
    task("Medium", "Use two spaces", "Make the same line break with two spaces. Press <strong>Show spaces</strong> to check them.", L("Name: Sam", "Age: 13"), L("Name: Sam  ", "Age: 13"),
         "You cannot see the spaces in the solution, but they are there. Press Try it, then Show spaces."),
    task("Challenge", "A letter", "Write the start of a letter: a made-up address on three lines, then Dear Ana in a new paragraph.", L("4 Star Street", "Oakby", "Green County", "Dear Ana,"),
         L("4 Star Street\\", "Oakby\\", "Green County", "", "Dear Ana,"), "Line breaks keep the address together.", "The blank line starts a new paragraph.")]},
]


def save_notes(number, title, summary, data):
    for c in data:
        blocks = [c["example"]] + c["practice"]
        lines = [l for b in blocks for k in ("code", "starter", "solution") for l in b.get(k) or []]
        lines += [l for m in c["mistakes"] for l in (m["wrong"] + "\n" + m["right"]).split("\n")]
        for l in lines:
            if len(l) > 30:
                print("LONG", c["id"], repr(l))
    with open(MC / f"notes-{number}.json", "w", encoding="utf-8") as f:
        json.dump({"title": title, "summary": summary, "concepts": data}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"notes {number}: {len(data)} concepts, {sum(len(c['practice']) for c in data)} practice tasks")


if __name__ == "__main__":
    save_notes(1, "Section 1 Notes: Meet Markdown",
               "Detailed notes for Section 1 of Markdown Basic: what Markdown is, headings, heading order, paragraphs and line breaks, with diagrams, examples, common mistakes and practice tasks.", concepts)
