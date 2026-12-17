# Source of content/html-course/notes-7.json. Edit the JSON directly for small changes.
"""Writes content/html-course/notes-7.json: the Section 7 notes page of HTML Course 1 (Final Project).

Four concepts, one for each content lesson (plan, tidy code, test and fix, build in stages). The key word cards and the lesson
diagrams (with their lesson alt text) are copied from section-7.json, so the notes use the lesson words exactly. The four new
diagrams come from notes_7() in scripts/make_html_diagrams.py.
Run:  python3 scripts/make_html_notes7.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "html-course"
lessons = {l["id"]: l for l in json.loads((ROOT / "section-7.json").read_text(encoding="utf-8"))["lessons"]}

NASA = "https://www.nasa.gov"
CL = "https://computelounge.com"


def lesson_terms(lesson_id, *words):
    """The lesson's key word cards for these words, as notes terms: {term, say}."""
    found = {}
    for step in lessons[lesson_id]["steps"]:
        for t in step.get("terms", []):
            found[t["word"]] = t["say"]
    return [{"term": w, "say": found[w]} for w in words]


def lesson_image(lesson_id, src):
    """A lesson diagram with its lesson alt text."""
    for step in lessons[lesson_id]["steps"]:
        img = step.get("image")
        if img and img["src"] == "html-course/" + src:
            return {"src": img["src"], "alt": img["alt"]}
    raise KeyError(src)


def points(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def page(title, *body, head_attr="", extra_head=()):
    """A whole page, written one element per line and indented, as the notes teach."""
    return ["<!DOCTYPE html>", "<html>", "  <head>", f"    <title>{title}</title>", "  </head>", f"  <body{head_attr}>", *["    " + b for b in body], "  </body>", "</html>"]


concepts = []

# 1. Plan your page
concepts.append({
    "id": "plan-your-page", "lesson": "plan-your-page", "title": "Plan your page",
    "intro": "<p>A good page starts with a <strong>plan</strong>, not with code. First answer three questions about your page. Then <strong>sketch</strong> it on paper. Then start the code with a <strong>placeholder comment</strong> for each part, and replace the comments one at a time.</p>",
    "terms": lesson_terms("plan-your-page", "Audience", "Sketch", "Placeholder comment"),
    "steps": [
        "Choose your topic. Pick something you know well, like a club, a hobby or a pet.",
        "Decide who will read the page. They are your audience.",
        "Decide what your audience wants to know or do, like finding out when a club meets.",
        "Sketch the page on paper. Draw a box for each part and write what goes in it.",
        "In the editor, write the page frame first: <code>DOCTYPE</code>, <code>html</code>, <code>head</code> with a <code>title</code>, and <code>body</code>.",
        "Inside the body, add a placeholder comment for each box on your sketch, in the same order.",
        "Replace the comments one at a time with real HTML. Run the page after each one.",
    ],
    "images": [
        {"src": "html-course/html-plan-questions.svg", "alt": "Plan with three questions. Question 1: what is my page about? For example, a school chess club. Question 2: who will read it? For example, new students. Question 3: what should they know or do? For example, when we meet, and how to join. Then you have a plan, and the next step is to sketch the page on paper."},
        lesson_image("plan-your-page", "html-plan-steps.svg"),
        lesson_image("plan-your-page", "html-page-sketch.svg"),
        lesson_image("plan-your-page", "html-placeholders.svg"),
    ],
    "example": {
        "title": "a page of placeholders",
        "intro": "<p>Click <strong>Try it</strong>. Only the heading shows, because the browser does not show comments. Then replace the comment on line 9 with <code>&lt;p&gt;We meet on Fridays in the library.&lt;/p&gt;</code> and run the page again.</p>",
        "code": page("Book Club", "<h1>Book Club</h1>", "<!-- Picture of a book -->", "<!-- When and where we meet -->", "<!-- How to join -->"),
        "explain": [
            "The heading is real HTML. The three comments are placeholders, so the browser does not show them.",
            "The comments follow the order of the sketch, from the top of the page to the bottom.",
            "Replace one comment at a time, then run the page. You always have a page that works.",
        ],
    },
    "mistakes": [
        {"wrong": "<!-- Picture of a book ->", "why": "A comment ends with <strong>--&gt;</strong>, with two dashes. This one has only one, so the comment never ends and everything after it is hidden.", "right": "<!-- Picture of a book -->"},
        {"wrong": "<!-- here -->", "why": "This comment does not say what goes here. Next week you will not remember. Name the part, like the picture, or the words about when we meet.", "right": "<!-- Picture of a book -->"},
        {"wrong": "</body>\n<!-- Picture of a book -->\n</html>", "why": "The comment is after the closing body tag. The picture you add later would end up outside the body. Keep every placeholder inside the body.", "right": "<!-- Picture of a book -->\n</body>\n</html>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Add placeholder comments",
         "task": "<p>Add three placeholder comments under the heading, inside the body: <code>Picture of my pet</code>, <code>About my pet</code> and <code>What my pet likes</code>.</p>",
         "starter": page("My Pet", "<h1>My Pet</h1>"),
         "solution": page("My Pet", "<h1>My Pet</h1>", "<!-- Picture of my pet -->", "<!-- About my pet -->", "<!-- What my pet likes -->"),
         "explain": points("Each comment starts with <code>&lt;!--</code> and ends with <code>--&gt;</code>.", "Keep the comments inside the body.", "Your comment words can be different. That is fine.")},
        {"level": "Medium", "title": "Replace the placeholders",
         "task": "<p>Replace each comment with real HTML, from top to bottom: the picture <code>fish.gif</code> with alt text and width 150, then two paragraphs about your fish. Run the page after each change.</p>",
         "starter": page("My Fish", "<h1>My Fish</h1>", "<!-- Picture of my fish -->", "<!-- What my fish is called -->", "<!-- What my fish eats -->"),
         "solution": page("My Fish", "<h1>My Fish</h1>", '<img src="fish.gif" alt="An orange fish" width="150">', "<p>My fish is called Goldie.</p>", "<p>Goldie eats flakes every morning.</p>"),
         "explain": points("The picture needs <code>src</code> and <code>alt</code>.", "Your words can be different. That is fine.", "Running the page after each change tells you at once if something goes wrong.")},
        {"level": "Challenge", "title": "Plan a page about a hobby",
         "task": "<p>Plan a page about your hobby with three parts: some words, a picture and a link. Write the words for real under the heading. For the picture and the link, add a placeholder comment each.</p>",
         "starter": page("My Hobby", "<h1>My Hobby</h1>"),
         "solution": page("My Hobby", "<h1>My Hobby</h1>", "<p>I love drawing because it helps me relax.</p>", "<!-- Picture of my drawing -->", "<!-- Link to my favourite art website -->"),
         "explain": points("Your hobby and your words can be different. That is fine.", "Only the paragraph is real HTML. The picture and the link are still placeholders.", "A sketch of this page has three boxes. The code has one real part and two comments.")},
    ],
})

# 2. Keep your code tidy
concepts.append({
    "id": "keep-your-code-tidy", "lesson": "tidy-code", "title": "Keep your code tidy",
    "intro": "<p>The browser does not mind messy code, but <strong>you</strong> do when you have to find a mistake. Tidy code has four habits. Put each element on its own line. <strong>Indent</strong> the lines inside another element, which means starting them a few spaces further in. Write tags in small letters. Put quote marks round every attribute value.</p>",
    "terms": [],
    "steps": [
        "Put each element on its own line. Start a new line for every opening tag.",
        "Indent the lines that sit inside another element by two spaces. In the editor, press <strong>Tab</strong>.",
        "Line up each closing tag with its opening tag.",
        "Write every tag name in small letters.",
        "Put quote marks round every attribute value, like <code>alt=\"A robot\"</code>.",
        "Add a comment to label each part of a long page.",
        "Run the page. Tidy code makes exactly the same page as messy code.",
    ],
    "images": [
        {"src": "html-course/html-tidy-habits.svg", "alt": "Four tidy habits. One: put each element on its own line. Two: indent the lines inside an element by two spaces. Three: write tags in small letters, like h1. A capital H1 also works, but small letters are the normal way. Four: always put quote marks round attribute values, like alt=\"A robot\"."},
        lesson_image("tidy-code", "html-messy-tidy.svg"),
        lesson_image("tidy-code", "html-quotes.svg"),
    ],
    "example": {
        "title": "a tidy page",
        "intro": "<p>Click <strong>Try it</strong>. Look at the code before you run it. Every element is on its own line, and the lines inside <code>body</code> are indented. Then change some of the words and run it again.</p>",
        "code": page("Garden Club", "<!-- Heading -->", '<h1 style="color: #15803d">Garden Club</h1>', "<!-- Words -->", "<p>We grow vegetables on Mondays.</p>"),
        "explain": [
            "<code>head</code> and <code>body</code> are inside <code>html</code>, so they start two spaces in.",
            "<code>title</code> is inside <code>head</code>, so it starts four spaces in.",
            "The comments label each part. The browser does not show them.",
            "The style value has quote marks round it: <code>style=\"color: #15803d\"</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "<H1>Garden Club</H1>", "why": "Capital letters in a tag name still work, but almost everyone writes tags in small letters. Mixing the two makes mistakes harder to spot.", "right": "<h1>Garden Club</h1>"},
        {"wrong": "<p style=color: green>We grow vegetables.</p>", "why": "There are no quote marks round the value. It stops at the first space, so the browser reads only <strong>color:</strong> and the text stays black.", "right": "<p style=\"color: green\">We grow vegetables.</p>"},
        {"wrong": "<body><h1>Garden Club</h1><p>We grow vegetables.</p></body>", "why": "Everything is on one line, so it is hard to see what is inside what. Put each element on its own line and indent the lines inside the body.", "right": "<body>\n  <h1>Garden Club</h1>\n  <p>We grow vegetables.</p>\n</body>"},
    ],
    "practice": [
        {"level": "Easy", "title": "One element on each line",
         "task": "<p>This page works, but it is squashed onto three lines. Rewrite it with one element on each line. Indent the lines inside <code>head</code> and <code>body</code> by two spaces.</p>",
         "starter": ["<!DOCTYPE html>", "<html><head><title>My Dog</title></head>", "<body><h1>My Dog</h1><p>Max is brown.</p></body></html>"],
         "solution": page("My Dog", "<h1>My Dog</h1>", "<p>Max is brown.</p>"),
         "explain": points("Every opening tag starts a new line.", "<code>title</code> is inside <code>head</code>, so it is indented again.", "The page looks exactly the same as before.")},
        {"level": "Medium", "title": "Small letters and quote marks",
         "task": "<p>This page uses the right lines and indents, but it breaks two habits. Write the tags in small letters, and add the missing quote marks.</p>",
         "starter": ["<!DOCTYPE html>", "<html>", "  <head>", "    <TITLE>My Fish</TITLE>", "  </head>", "  <body>", "    <H1>My Fish</H1>", "    <p style=color: orange>Goldie is orange.</p>", '    <img src="fish.gif" alt=An orange fish>', "  </body>", "</html>"],
         "solution": page("My Fish", "<h1>My Fish</h1>", '<p style="color: orange">Goldie is orange.</p>', '<img src="fish.gif" alt="An orange fish">'),
         "explain": points("<code>TITLE</code> and <code>H1</code> became small letters, in the opening and the closing tags.", "The style value needs quote marks: <code>style=\"color: orange\"</code>.", "The alt text needs quote marks too. Without them, the browser reads only the first word.")},
        {"level": "Challenge", "title": "A tidy page with labels",
         "task": "<p>Under the heading, add a paragraph, a picture with alt text and a link. Write each one on its own line, indented, and put a comment above each part to label it.</p>",
         "starter": page("My Page", "<h1>My Page</h1>"),
         "solution": page("My Page", "<!-- Heading -->", "<h1>My Page</h1>", "<!-- Words -->", "<p>I love building robots.</p>", "<!-- Picture -->", '<img src="robot.png" alt="A friendly blue robot" width="150">', "<!-- Link -->", f'<p><a href="{CL}">Visit ComputeLounge</a></p>'),
         "explain": points("Your words, picture and link can be different. The habits stay the same.", "Every line inside <code>body</code> starts four spaces in, because <code>body</code> is inside <code>html</code>.", "The comments make a long page easy to find your way around.")},
    ],
})

# 3. Test and fix your page
concepts.append({
    "id": "test-and-fix-your-page", "lesson": "test-and-fix", "title": "Test and fix your page",
    "intro": "<p>A page can look fine and still hide mistakes. <strong>Testing</strong> means checking every part with a checklist. When you find a <strong>bug</strong>, stay calm and follow the same steps every time: read the message, find the line, fix one thing, then run the page again.</p>",
    "terms": lesson_terms("test-and-fix", "Testing", "Bug"),
    "steps": [
        "Look at your sketch. Does the page match it?",
        "Read all the words. Check the spelling and the order of the headings.",
        "Check that every picture shows, and has alt text.",
        "Click every link in the preview. Check where each one goes.",
        "Check that the text is easy to read on its background.",
        "Press <strong>Check your code</strong> and read the yellow box.",
        "Found a bug? Read the message, find the line, fix <strong>one</strong> thing, run the page, and test that part again.",
    ],
    "images": [
        {"src": "html-course/html-bug-places.svg", "alt": "Four places a bug hides. One: a tag that is not closed, like a strong tag with no closing tag. Two: a web address with no https:// at the start. Three: an attribute value with no quote marks, like style=color: red. Four: a name that is spelt wrong, like the picture file robt.png. Check these four places first."},
        lesson_image("test-and-fix", "html-test-checklist.svg"),
        lesson_image("test-and-fix", "html-fix-loop.svg"),
    ],
    "example": {
        "title": "a page with two hidden bugs",
        "intro": "<p>Click <strong>Try it</strong>, then click each link in the preview. The page looks fine, but it has two bugs. Press <strong>Check your code</strong> to see them, and fix them one at a time.</p>",
        "code": ['<h1 id="top">Garden Club</h1>', '<p><a href="#visit">When can I visit?</a></p>', '<p><a href="www.nasa.gov">Growing plants in space</a></p>', '<h2 id="visit">When can I visit?</h2>', "<p>Come on <strong>Mondays.</p>"],
        "explain": [
            "The second link has no <code>https://</code>, so it is broken. Testing finds it, because you click the link.",
            "The <code>strong</code> tag is never closed, so the bold never stops.",
            "The yellow box under the code names both mistakes and the lines they are on.",
        ],
    },
    "mistakes": [
        {"wrong": "<p>We meet on <strong>Mondays.</p>", "why": "The strong tag is never closed. The bold does not stop, and the mistake is easy to miss when the words look fine.", "right": "<p>We meet on <strong>Mondays.</strong></p>"},
        {"wrong": '<a href="www.nasa.gov">Visit NASA</a>', "why": "There is no <strong>https://</strong> at the start, so the browser looks for a file called www.nasa.gov in your own folder.", "right": f'<a href="{NASA}">Visit NASA</a>'},
        {"wrong": '<img src="robt.png" alt="A friendly blue robot">', "why": "The file name is spelt wrong, so the picture does not show. You find this by looking at every picture.", "right": '<img src="robot.png" alt="A friendly blue robot">'},
    ],
    "practice": [
        {"level": "Easy", "title": "Fix the bug",
         "task": "<p>Run the page and press <strong>Check your code</strong>. Fix the bug that the yellow box names.</p>",
         "starter": ["<h1>Garden Club</h1>", "<p>We grow vegetables on <strong>Mondays.</p>", "<p>Come and join us!</p>"],
         "solution": ["<h1>Garden Club</h1>", "<p>We grow vegetables on <strong>Mondays.</strong></p>", "<p>Come and join us!</p>"],
         "explain": points("The <code>strong</code> tag was never closed, so the bold carried on.", "Add <code>&lt;/strong&gt;</code> straight after the word it should stop at.")},
        {"level": "Medium", "title": "Find the three bugs",
         "task": "<p>This page has three bugs: a tag that is not closed, a broken link and a picture with no alt text. Find and fix them, one at a time. Run the page after each fix.</p>",
         "starter": ["<h1>Space Club</h1>", "<p>We love <strong>rockets.</p>", '<p><a href="www.nasa.gov">Visit NASA</a></p>', '<img src="rocket.png">'],
         "solution": ["<h1>Space Club</h1>", "<p>We love <strong>rockets.</strong></p>", f'<p><a href="{NASA}">Visit NASA</a></p>', '<img src="rocket.png" alt="A red rocket">'],
         "explain": points("The <code>strong</code> tag needed <code>&lt;/strong&gt;</code>.", "The web address needed <code>https://</code> at the start.", "The picture needed alt text, like <code>alt=\"A red rocket\"</code>.")},
        {"level": "Challenge", "title": "Four bugs of four kinds",
         "task": "<p>This page has four bugs of different kinds: a jump link that does not jump, a web address with a missing colon, a style with no quote marks, and a picture with no alt text. Fix one at a time, and run the page after each fix.</p>",
         "starter": ['<h1 id="top">Garden Club</h1>', '<p><a href="#Join">How to join</a></p>', "<p style=color: green>We grow vegetables on Mondays.</p>", '<p><a href="https//www.nasa.gov">Growing plants in space</a></p>', '<img src="rocket.png">', '<h2 id="join">How to join</h2>', "<p>Come to the garden at 4 pm.</p>", '<p><a href="#top">Back to the top</a></p>'],
         "solution": ['<h1 id="top">Garden Club</h1>', '<p><a href="#join">How to join</a></p>', '<p style="color: green">We grow vegetables on Mondays.</p>', f'<p><a href="{NASA}">Growing plants in space</a></p>', '<img src="rocket.png" alt="A red rocket">', '<h2 id="join">How to join</h2>', "<p>Come to the garden at 4 pm.</p>", '<p><a href="#top">Back to the top</a></p>'],
         "explain": points("The jump link said <code>#Join</code> with a capital J. The id is <code>join</code>.", "The web address had no colon after <code>https</code>.", "The style value needed quote marks.", "The picture needed alt text.")},
    ],
})

# 4. Build a page in stages
concepts.append({
    "id": "build-a-page-in-stages", "lesson": "build-in-stages", "title": "Build a page in stages",
    "intro": "<p>A big page is easier to build in <strong>stages</strong>. Each stage adds a few things. After every stage you run the page, test the new part and save your work. Then, if a bug appears, you know it is in the lines you just added.</p>",
    "terms": [],
    "steps": [
        "Stage 1: write the frame, the headings and the paragraphs. Run the page and check the words.",
        "Click <strong>Save</strong> to keep a copy of your work.",
        "Stage 2: add the colours and the font. Change only the lines that need it.",
        "Run the page. Is the text still easy to read? Save again.",
        "Stage 3: add the pictures and the links.",
        "Run the page. Click every link and check every picture. Save again.",
        "If a bug appears, look at the lines you added in this stage first.",
    ],
    "images": [
        {"src": "html-course/html-stage-test.svg", "alt": "Why test after every stage. Stage 1, the words, and stage 2, the colours, are tested and have no bugs. Stage 3, pictures and links, is new and not tested yet. A bug shows up, so the bug must be in the new stage 3 lines. After every stage: add a few lines and run the page, test the new part, then save your work and go on."},
        lesson_image("build-in-stages", "html-build-stages.svg"),
    ],
    "example": {
        "title": "a page after stage 2",
        "intro": "<p>This Space Club page has finished stage 1 (the words) and stage 2 (the colours). Click <strong>Try it</strong>. Then do stage 3 yourself: add a picture and a link, and run the page after each one.</p>",
        "code": page("Space Club", "<h1 style=\"color: #312e81\">Space Club</h1>", "<p>We watch rockets and learn about space.</p>", "<h2 style=\"color: #312e81\">When we meet</h2>", "<p>Fridays after school in Room 4.</p>", head_attr=' style="background-color: #e0e7ff"'),
        "explain": [
            "Stage 1 was the frame, the headings and the paragraphs.",
            "Stage 2 changed only the <code>body</code> line and the two headings. Every other line stayed the same.",
            "If a bug showed up now, it would be in the lines that changed in stage 2.",
        ],
    },
    "mistakes": [
        {"wrong": '<body style="background-color: e0e7ff">', "why": "The <strong>#</strong> is missing from the colour code, so the browser cannot read it. Test straight after stage 2 and you see it at once.", "right": '<body style="background-color: #e0e7ff">'},
        {"wrong": '<h1 style="color: #312e81>Space Club</h1>', "why": "The closing quote mark is missing. The tag swallows the words after it, so part of the page vanishes.", "right": '<h1 style="color: #312e81">Space Club</h1>'},
        {"wrong": '<a href="#meet">When do we meet?</a>\n<h2 id="Meet">When we meet</h2>', "why": "The id has a capital M, but the link says <strong>#meet</strong>. The two names must match exactly. Click every link after stage 3.", "right": '<a href="#meet">When do we meet?</a>\n<h2 id="meet">When we meet</h2>'},
    ],
    "practice": [
        {"level": "Easy", "title": "Do stage 2",
         "task": "<p>Stage 1 is ready. Do stage 2: give the body the pale background <code>#e0e7ff</code> and the heading the dark colour <code>#312e81</code>. Change only those two lines.</p>",
         "starter": page("Space Club", "<h1>Space Club</h1>", "<p>We watch rockets and learn about space.</p>"),
         "solution": page("Space Club", '<h1 style="color: #312e81">Space Club</h1>', "<p>We watch rockets and learn about space.</p>", head_attr=' style="background-color: #e0e7ff"'),
         "explain": points("Only the <code>body</code> line and the <code>h1</code> line changed. Every other line stayed the same.", "Each colour code starts with <code>#</code>.", "Dark blue text on a pale background is easy to read.")},
        {"level": "Medium", "title": "Do stage 3",
         "task": f"<p>Stage 2 is ready. Do stage 3: add the picture <code>rocket.png</code> with alt text and width 150 under the first paragraph, and a paragraph with a link to <code>{NASA}</code> at the bottom.</p>",
         "starter": page("Space Club", '<h1 style="color: #312e81">Space Club</h1>', "<p>We watch rockets and learn about space.</p>", '<h2 style="color: #312e81">When we meet</h2>', "<p>Fridays after school in Room 4.</p>", head_attr=' style="background-color: #e0e7ff"'),
         "solution": page("Space Club", '<h1 style="color: #312e81">Space Club</h1>', "<p>We watch rockets and learn about space.</p>", '<img src="rocket.png" alt="A red rocket" width="150">', '<h2 style="color: #312e81">When we meet</h2>', "<p>Fridays after school in Room 4.</p>", f'<p><a href="{NASA}">See real rockets at NASA</a></p>', head_attr=' style="background-color: #e0e7ff"'),
         "explain": points("The picture needs <code>src</code> and <code>alt</code>.", "The link needs <code>href</code> with the full address.", "Add the picture first and run the page. Then add the link and run it again.")},
        {"level": "Challenge", "title": "Build a page in three stages",
         "task": f"<p>Build a page about your favourite animal in three stages. Stage 1: add a paragraph, a smaller heading and another paragraph. Stage 2: colour the background and the two headings. Stage 3: add the picture <code>fish.gif</code> with alt text and a link to <code>{CL}</code>. Run and test the page after each stage.</p>",
         "starter": page("My Favourite Animal", "<h1>My Favourite Animal</h1>"),
         "solution": page("My Favourite Animal", '<h1 style="color: #7c2d12">My Favourite Animal</h1>', "<p>My favourite animal is the goldfish.</p>", '<h2 style="color: #7c2d12">Why I like it</h2>', "<p>Goldfish are calm and colourful.</p>", '<img src="fish.gif" alt="An orange fish" width="150">', f'<p><a href="{CL}">Find out more at ComputeLounge</a></p>', head_attr=' style="background-color: #ffedd5"'),
         "explain": points("Your animal, words and colours can be different. That is fine.", "Stage 1 was the words. Stage 2 was the colour lines. Stage 3 was the picture and the link.", "Testing after each stage means a bug can only be in the lines you just added.")},
    ],
})

notes = {
    "title": "Section 7 Notes: Final Project",
    "summary": "Detailed notes for Section 7 of the HTML Course: planning a page, keeping your code tidy, testing and fixing bugs, and building a page in stages, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": concepts,
}
(ROOT / "notes-7.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-7.json:", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
