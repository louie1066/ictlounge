# Source of content/html-course/notes-6.json. Edit the JSON directly for small changes.
"""Writes content/html-course/notes-6.json: the Section 6 notes page of HTML Course 1 (Hyperlinks).

Five concepts, one for each of the first five lessons. The key word cards and the lesson diagrams (with their lesson alt text)
are copied from section-6.json, so the notes use the lesson words exactly. The five new diagrams come from notes_6() in
scripts/make_html_diagrams.py.
Run:  python3 scripts/make_html_notes6.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "html-course"
lessons = {l["id"]: l for l in json.loads((ROOT / "section-6.json").read_text(encoding="utf-8"))["lessons"]}

NASA = "https://www.nasa.gov"
WIKI = "https://en.wikipedia.org/wiki/History_of_the_World_Wide_Web"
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


concepts = []

# 1. Your first link
concepts.append({
    "id": "your-first-link", "lesson": "adding-links", "title": "Your first link",
    "intro": "<p>A <strong>hyperlink</strong>, or link, takes a visitor to another page when they click it. You make one with the <strong>a</strong> tag. It needs an <code>href</code> attribute, which holds the address, and some <strong>link text</strong>, which is the words the visitor clicks.</p>",
    "terms": lesson_terms("adding-links", "Hyperlink", "a", "href", "Link text"),
    "steps": [
        "Decide where the link will go, and which words the visitor will click.",
        "Type <code>&lt;a</code> to start the tag.",
        "Add a space, then <code>href=\"</code>, the address and a closing quote mark.",
        "Type <code>&gt;</code> to finish the opening tag.",
        "Write the link text. Use words that say where the link goes, like <code>Visit NASA</code>.",
        "Close the link straight away with <code>&lt;/a&gt;</code>. If you forget, everything after it becomes part of the link.",
    ],
    "images": [
        {"src": "html-course/html-link-build.svg", "alt": "A link built in four steps. First the a tag. Then href=\"https://www.nasa.gov\", which says where the link goes. Then the greater than sign and the link text Visit NASA. Last, the closing a tag. A note says the link text goes between the two tags."},
        lesson_image("adding-links", "html-link-parts.svg"),
        lesson_image("adding-links", "html-link-close.svg"),
    ],
    "example": {
        "title": "a page with two links",
        "intro": "<p>Click <strong>Try it</strong>, then click each link in the preview. Change the link text of the first link to your own words.</p>",
        "code": ["<h1>Space Links</h1>", f"<p><a href=\"{NASA}\">Visit NASA</a></p>", f"<p>My favourite site is <a href=\"{CL}\">ComputeLounge</a> because I learn new things.</p>"],
        "explain": [
            "A browser draws link text in blue with an underline. That is how visitors know it is a link.",
            "In the second paragraph only the word ComputeLounge is a link, because the closing tag comes straight after it.",
            "A link can sit inside a sentence, with plain words before and after it.",
        ],
    },
    "mistakes": [
        {"wrong": f"<a href=\"{NASA}\">Visit NASA", "why": "The closing tag is missing. The link never stops, so everything after it becomes part of the link.", "right": f"<a href=\"{NASA}\">Visit NASA</a>"},
        {"wrong": f"<a \"{NASA}\">Visit NASA</a>", "why": "The word <strong>href=</strong> is missing. The browser does not know that the address is where the link goes.", "right": f"<a href=\"{NASA}\">Visit NASA</a>"},
        {"wrong": f"<a href=\"{NASA}\">Visit NASA<a>", "why": "The closing tag needs a slash: <strong>&lt;/a&gt;</strong>. Without it, the browser thinks you have started a new link.", "right": f"<a href=\"{NASA}\">Visit NASA</a>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Link to ComputeLounge",
         "task": f"<p>Add a link to <code>{CL}</code> under the heading. The link text should be ComputeLounge.</p>",
         "starter": ["<h1>My Favourite Site</h1>"],
         "solution": ["<h1>My Favourite Site</h1>", f"<p><a href=\"{CL}\">ComputeLounge</a></p>"],
         "explain": points("The address goes inside the quote marks of <code>href</code>.", "The link text goes between <code>&lt;a ...&gt;</code> and <code>&lt;/a&gt;</code>.")},
        {"level": "Medium", "title": "Fix the links",
         "task": "<p>Each link has one mistake. Find the three mistakes and fix them.</p>",
         "starter": [f"<p><a href=\"{NASA}\">Visit NASA</p>", f"<p><a \"{CL}\">Visit ComputeLounge</a></p>", f"<p><a href=\"{WIKI}\">Visit Wikipedia<a></p>"],
         "solution": [f"<p><a href=\"{NASA}\">Visit NASA</a></p>", f"<p><a href=\"{CL}\">Visit ComputeLounge</a></p>", f"<p><a href=\"{WIKI}\">Visit Wikipedia</a></p>"],
         "explain": points("The first link was not closed. Add <code>&lt;/a&gt;</code>.", "The second link had no <code>href=</code> before its address.", "The third link ended with <code>&lt;a&gt;</code>. The closing tag needs a slash.")},
        {"level": "Challenge", "title": "Links inside sentences",
         "task": "<p>Write two sentences. Each sentence has one link in the middle of it. Only the most important word should be the link.</p>",
         "starter": ["<h1>My Favourite Places</h1>"],
         "solution": ["<h1>My Favourite Places</h1>", f"<p>I love learning about <a href=\"{NASA}\">space</a> every day.</p>", f"<p>I also learn to code at <a href=\"{CL}\">ComputeLounge</a> after school.</p>"],
         "explain": points("Your sentences and links can be different. That is fine.", "Put the closing tag straight after the link text, so the rest of the sentence is plain text.")},
    ],
})

# 2. Links to other pages
concepts.append({
    "id": "links-to-other-pages", "lesson": "links-to-other-pages", "title": "Links to other pages",
    "intro": "<p>A link can go to a page on <strong>another website</strong>, or to another page in <strong>your own folder</strong>. For another website, <code>href</code> needs the full web address. For your own page, it needs only the file name. The words the visitor clicks matter too: they should say where the link goes.</p>",
    "terms": lesson_terms("links-to-other-pages", "Address bar", "Broken link"),
    "steps": [
        "Open the page you want to link to in a browser.",
        "Look at the <strong>address bar</strong>. Select the whole address and copy it.",
        "In your code, type <code>&lt;a href=\"</code> and paste the address.",
        "Check that the address starts with <code>https://</code> and is all there.",
        "For a page of your own, write just its file name instead, like <code>about.html</code>.",
        "Write link text that says where the link goes, then click the link to test it.",
    ],
    "images": [
        {"src": "html-course/html-address-choice.svg", "alt": "A guide to choosing the address in href. If the page is on another website, write the full web address, which starts with https://, like href=\"https://www.nasa.gov\". If the page is in your own folder, write just its file name, like href=\"about.html\". Before you save, check that the address starts with https:// for another website, and that it is copied in full and spelt right."},
        lesson_image("links-to-other-pages", "html-copy-link-address.svg"),
        lesson_image("links-to-other-pages", "html-link-text.svg"),
        lesson_image("links-to-other-pages", "html-broken-links.svg"),
    ],
    "example": {
        "title": "a page of links",
        "intro": "<p>Click <strong>Try it</strong>, then click each link. A message under the preview shows where each link would go. The <code>about.html</code> page is not in this editor, but the message still shows the file name.</p>",
        "code": ["<h1>My Website</h1>", "<p><a href=\"about.html\">About me</a></p>", f"<p><a href=\"{NASA}\">Visit the NASA website</a></p>", f"<p><a href=\"{CL}\">Visit ComputeLounge</a></p>"],
        "explain": [
            "<code>about.html</code> is a file name, so the link goes to a page in the same folder.",
            "The other two links use full web addresses that start with <code>https://</code>.",
            "Each link text says where the link goes.",
        ],
    },
    "mistakes": [
        {"wrong": "<a href=\"www.nasa.gov\">Visit NASA</a>", "why": "There is no <strong>https://</strong> at the start. The browser thinks www.nasa.gov is a file in your own folder, so the link is broken.", "right": f"<a href=\"{NASA}\">Visit NASA</a>"},
        {"wrong": "<a href=\"https//www.nasa.gov\">Visit NASA</a>", "why": "The colon is missing after https. One small mark can break a link.", "right": f"<a href=\"{NASA}\">Visit NASA</a>"},
        {"wrong": f"<a href=\"{NASA}\">click here</a>", "why": "Click here does not say where the link goes. Screen readers and search engines read link text too.", "right": f"<a href=\"{NASA}\">Visit the NASA website</a>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Link to NASA",
         "task": f"<p>Add a link to <code>{NASA}</code> under the heading. The link text should be Visit NASA.</p>",
         "starter": ["<h1>Space Websites</h1>"],
         "solution": ["<h1>Space Websites</h1>", f"<p><a href=\"{NASA}\">Visit NASA</a></p>"],
         "explain": points("Copy the whole address into <code>href</code>, starting with <code>https://</code>.", "Your link text can use different words. That is fine.")},
        {"level": "Medium", "title": "Fix the broken links",
         "task": "<p>Each link has one mistake in its address. Find the three mistakes and fix them.</p>",
         "starter": ["<p><a href=\"www.nasa.gov\">Visit NASA</a></p>", f"<p><a href=\"https//computelounge.com\">Visit ComputeLounge</a></p>", "<p><a href=\"https://www.nasa.go\">Visit NASA again</a></p>"],
         "solution": [f"<p><a href=\"{NASA}\">Visit NASA</a></p>", f"<p><a href=\"{CL}\">Visit ComputeLounge</a></p>", f"<p><a href=\"{NASA}\">Visit NASA again</a></p>"],
         "explain": points("The first address had no <code>https://</code>.", "The second address had no colon after https.", "The third address was missing the last letter: it ends in <code>.gov</code>.")},
        {"level": "Challenge", "title": "My favourite websites",
         "task": "<p>Add three links under the heading: two to other websites, using full web addresses, and one to the page <code>about.html</code>. Each link text must say where the link goes.</p>",
         "starter": ["<h1>My Favourite Websites</h1>"],
         "solution": ["<h1>My Favourite Websites</h1>", f"<p><a href=\"{NASA}\">Visit NASA</a></p>", f"<p><a href=\"{WIKI}\">Read Wikipedia</a></p>", "<p><a href=\"about.html\">About me</a></p>"],
         "explain": points("Your websites can be different. Both need full addresses that start with <code>https://</code>.", "Use just the file name for <code>about.html</code>.", "Do not write click here as link text.")},
    ],
})

# 3. Open a link in a new tab
concepts.append({
    "id": "open-in-a-new-tab", "lesson": "open-in-new-tab", "title": "Open a link in a new tab",
    "intro": "<p>By default, a link opens in the <strong>same tab</strong>, so your page is replaced. To keep your page open, add the <code>target</code> attribute with the value <code>_blank</code>. Then the link opens in a <strong>new tab</strong>.</p>",
    "terms": lesson_terms("open-in-new-tab", "Tab", "target"),
    "steps": [
        "Write your link as normal, with <code>href</code> and link text.",
        "Inside the opening <code>&lt;a</code> tag, after the address, type a space.",
        "Type <code>target=\"_blank\"</code>. Do not forget the underscore.",
        "Check that the opening tag still ends with <code>&gt;</code>.",
        "Ask: is this a link to another website? Then a new tab is a good idea. A link to your own page does not need one.",
        "Tell the visitor in the link text, like <code>Visit NASA (opens in a new tab)</code>.",
    ],
    "images": [
        {"src": "html-course/html-target-build.svg", "alt": "How to open a link in a new tab. Add target=\"_blank\" inside the opening a tag, after the href. The underscore is part of the word. Writing target=\"blank\" with no underscore is wrong, because it is not the special word. Tell visitors in the link text that the link opens in a new tab, for example Visit NASA (opens in a new tab)."},
        lesson_image("open-in-new-tab", "html-new-tab.svg"),
        lesson_image("open-in-new-tab", "html-new-tab-when.svg"),
    ],
    "example": {
        "title": "two links, two kinds of tab",
        "intro": "<p>Click <strong>Try it</strong>, then click each link. A message under the preview says whether the link would open in a new tab or in the same tab.</p>",
        "code": ["<h1>Two Links</h1>", f"<p><a href=\"{NASA}\" target=\"_blank\">Visit NASA (opens in a new tab)</a></p>", f"<p><a href=\"{WIKI}\">Visit Wikipedia</a></p>"],
        "explain": [
            "The first link has <code>target=\"_blank\"</code>, so it opens in a new tab.",
            "The second link has no <code>target</code>, so it opens in the same tab.",
            "The first link text tells the visitor that a new tab will open.",
        ],
    },
    "mistakes": [
        {"wrong": f"<a href=\"{NASA}\" target=\"blank\">Visit NASA</a>", "why": "The underscore is missing. <strong>blank</strong> is not the special word, so the link will not open in a new tab the way you want.", "right": f"<a href=\"{NASA}\" target=\"_blank\">Visit NASA</a>"},
        {"wrong": f"<a href=\"{NASA}\" _blank>Visit NASA</a>", "why": "The word <strong>target=</strong> is missing. The browser skips a word it does not know.", "right": f"<a href=\"{NASA}\" target=\"_blank\">Visit NASA</a>"},
        {"wrong": "<a href=\"about.html\" target=\"_blank\">About me</a>", "why": "This link goes to your own page, so it does not need a new tab. Too many tabs can annoy visitors.", "right": "<a href=\"about.html\">About me</a>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Open NASA in a new tab",
         "task": "<p>Make the NASA link open in a new tab.</p>",
         "starter": ["<h1>Space</h1>", f"<p><a href=\"{NASA}\">Visit NASA</a></p>"],
         "solution": ["<h1>Space</h1>", f"<p><a href=\"{NASA}\" target=\"_blank\">Visit NASA</a></p>"],
         "explain": points("Add <code>target=\"_blank\"</code> inside the opening a tag, after the address.", "Type the underscore.")},
        {"level": "Medium", "title": "Fix the new tab links",
         "task": "<p>Each link should open in a new tab, but each one has a mistake. Find the three mistakes and fix them.</p>",
         "starter": [f"<p><a href=\"{NASA}\" target=\"blank\">Visit NASA</a></p>", f"<p><a href=\"{WIKI}\" _blank>Visit Wikipedia</a></p>", f"<p><a href=\"{CL}\" targt=\"_blank\">Visit ComputeLounge</a></p>"],
         "solution": [f"<p><a href=\"{NASA}\" target=\"_blank\">Visit NASA</a></p>", f"<p><a href=\"{WIKI}\" target=\"_blank\">Visit Wikipedia</a></p>", f"<p><a href=\"{CL}\" target=\"_blank\">Visit ComputeLounge</a></p>"],
         "explain": points("The first link had no underscore in <code>_blank</code>.", "The second link had no <code>target=</code> before <code>_blank</code>.", "The third link spelt <code>target</code> wrongly.")},
        {"level": "Challenge", "title": "A new tab, and the same tab",
         "task": "<p>Add a link to another website that opens in a new tab and says so in its link text. Then add a link to your own page <code>about.html</code> that opens in the same tab.</p>",
         "starter": ["<h1>My Links</h1>"],
         "solution": ["<h1>My Links</h1>", f"<p><a href=\"{NASA}\" target=\"_blank\">Visit NASA (opens in a new tab)</a></p>", "<p><a href=\"about.html\">About me</a></p>"],
         "explain": points("The link to another website uses <code>target=\"_blank\"</code>.", "The link to your own page leaves <code>target</code> out.")},
    ],
})

# 4. Jump links
SPACE_PAGE = ["<p>The Sun is a star.</p>", "<p>Mercury is the closest planet to the Sun.</p>", "<p>Venus is the hottest planet.</p>", "<p>Earth is the only planet known to have life.</p>",
              "<p>Mars is called the red planet.</p>", "<p>Jupiter is the biggest planet.</p>", "<p>Saturn has bright rings.</p>"]
concepts.append({
    "id": "jump-links", "lesson": "jump-links", "title": "Jump links",
    "intro": "<p>On a long page, a <strong>jump link</strong> takes the visitor to another part of the <strong>same page</strong>. You need two things. An <code>id</code> gives the place a name. A link with <code>href</code> starting with <code>#</code>, then that name, jumps to it.</p>",
    "terms": lesson_terms("jump-links", "id", "Jump link"),
    "steps": [
        "Choose the place to jump to, such as a heading.",
        "Give it a name with <code>id</code>, like <code>&lt;h2 id=\"facts\"&gt;</code>.",
        "Write the link where the visitor will click it: <code>&lt;a href=\"#facts\"&gt;</code>.",
        "Make the name after the <code>#</code> match the id exactly, capital letters and all.",
        "Give your top heading an id too, like <code>id=\"top\"</code>.",
        "At the bottom, add <code>&lt;a href=\"#top\"&gt;Back to the top&lt;/a&gt;</code> so visitors can go back up.",
    ],
    "images": [
        {"src": "html-course/html-jump-steps.svg", "alt": "Three steps to make a jump link. Step 1: give the place a name with an id, like <h2 id=\"facts\">. Step 2: link to that name with href=\"#facts\". Step 3: add a way back, an id=\"top\" on the heading and a link with href=\"#top\" that says Back to the top. The name after the # must match the id exactly. Use small letters and no spaces."},
        lesson_image("jump-links", "html-id-name.svg"),
        lesson_image("jump-links", "html-jump-link.svg"),
        lesson_image("jump-links", "html-id-match.svg"),
    ],
    "example": {
        "title": "a page that jumps",
        "intro": "<p>Click <strong>Try it</strong>, then click the jump link. The page scrolls down to the heading. Click Back to the top to come back.</p>",
        "code": ["<h1 id=\"top\">Space</h1>", "<p><a href=\"#facts\">Jump to the fun facts</a></p>", *SPACE_PAGE, "<h2 id=\"facts\">Fun facts</h2>", "<p>A day on Venus is longer than its year.</p>", "<p><a href=\"#top\">Back to the top</a></p>"],
        "explain": [
            "<code>id=\"facts\"</code> is the name of the Fun facts heading.",
            "<code>href=\"#facts\"</code> jumps to that name. The <code>#</code> means look on this page.",
            "<code>id=\"top\"</code> and <code>href=\"#top\"</code> make the way back.",
        ],
    },
    "mistakes": [
        {"wrong": "<a href=\"#Facts\">Jump to the fun facts</a>", "why": "The heading is <code>id=\"facts\"</code>, with a small f. A capital F makes a different name, so the link does not jump.", "right": "<a href=\"#facts\">Jump to the fun facts</a>"},
        {"wrong": "<a href=\"facts\">Jump to the fun facts</a>", "why": "The <strong>#</strong> is missing. The browser looks for a page called facts, not a place on this page.", "right": "<a href=\"#facts\">Jump to the fun facts</a>"},
        {"wrong": "<h2 id=\"Fun facts\">Fun facts</h2>", "why": "A capital letter and a space make a name that is hard to match. Use small letters and no spaces.", "right": "<h2 id=\"facts\">Fun facts</h2>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Name the heading",
         "task": "<p>The jump link is ready, but the Fun facts heading has no name. Give the heading an id so the link works.</p>",
         "starter": ["<h1>Space</h1>", "<p><a href=\"#facts\">Jump to the fun facts</a></p>", *SPACE_PAGE, "<h2>Fun facts</h2>", "<p>A day on Venus is longer than its year.</p>"],
         "solution": ["<h1>Space</h1>", "<p><a href=\"#facts\">Jump to the fun facts</a></p>", *SPACE_PAGE, "<h2 id=\"facts\">Fun facts</h2>", "<p>A day on Venus is longer than its year.</p>"],
         "explain": points("The link says <code>#facts</code>, so the heading needs <code>id=\"facts\"</code>.", "Add the id inside the opening h2 tag.")},
        {"level": "Medium", "title": "Fix the jump links",
         "task": "<p>The three links at the top and bottom do not jump. Each has one mistake. Find the three mistakes and fix them.</p>",
         "starter": ["<h1 id=\"top\">Space Page</h1>", "<p><a href=\"#Planets\">Planets</a> | <a href=\"moons\">Moons</a></p>", "<h2 id=\"planets\">Planets</h2>", "<p>Jupiter is the biggest planet.</p>", "<h2 id=\"moons\">Moons</h2>", "<p>Earth has one moon.</p>", "<p><a href=\"top\">Back to the top</a></p>"],
         "solution": ["<h1 id=\"top\">Space Page</h1>", "<p><a href=\"#planets\">Planets</a> | <a href=\"#moons\">Moons</a></p>", "<h2 id=\"planets\">Planets</h2>", "<p>Jupiter is the biggest planet.</p>", "<h2 id=\"moons\">Moons</h2>", "<p>Earth has one moon.</p>", "<p><a href=\"#top\">Back to the top</a></p>"],
         "explain": points("<code>#Planets</code> had a capital P. The id is <code>planets</code>.", "<code>moons</code> had no <code>#</code>.", "<code>top</code> had no <code>#</code> either.")},
        {"level": "Challenge", "title": "A page that jumps",
         "task": "<p>Give both h2 headings an id. Add a jump link to each heading near the top. Add a Back to the top link at the bottom.</p>",
         "starter": ["<h1 id=\"top\">My Hobbies</h1>", "<h2>Drawing</h2>", "<p>Write about drawing.</p>", "<h2>Games</h2>", "<p>Write about games.</p>"],
         "solution": ["<h1 id=\"top\">My Hobbies</h1>", "<p><a href=\"#drawing\">Drawing</a> | <a href=\"#games\">Games</a></p>", "<h2 id=\"drawing\">Drawing</h2>", "<p>Write about drawing.</p>", "<h2 id=\"games\">Games</h2>", "<p>Write about games.</p>", "<p><a href=\"#top\">Back to the top</a></p>"],
         "explain": points("Each id and the matching <code>#</code> name must be the same, in small letters.", "Your names can be different. That is fine.", "The top heading already has <code>id=\"top\"</code>.")},
    ],
})

# 5. Picture links
concepts.append({
    "id": "picture-links", "lesson": "picture-links", "title": "Picture links",
    "intro": "<p>A picture can be a link too. Put the <code>img</code> tag between the opening and closing <code>a</code> tags. Then the visitor clicks the picture instead of words. A picture link needs both parts: <code>src</code> and <code>alt</code> for the picture, and <code>href</code> for the link.</p>",
    "terms": lesson_terms("picture-links", "Picture link"),
    "steps": [
        "Write the picture as normal: <code>&lt;img src=\"rocket.png\" alt=\"...\"&gt;</code>.",
        "Write the opening a tag <strong>before</strong> the picture: <code>&lt;a href=\"https://www.nasa.gov\"&gt;</code>.",
        "Write the closing <code>&lt;/a&gt;</code> <strong>after</strong> the picture.",
        "Make the alt text say where the link goes, like <code>Visit the NASA website</code>.",
        "Do not put <code>href</code> on the img tag. It belongs on the a tag.",
        "Click the picture in the preview to test the link.",
    ],
    "images": [
        {"src": "html-course/html-picture-link-build.svg", "alt": "A picture link made in three steps. Step 1: an img tag with src=\"rocket.png\" and alt=\"Visit the NASA website\". Step 2: wrap the img tag in an a tag, between the opening a tag with href=\"https://www.nasa.gov\" and the closing a tag. Step 3: the visitor clicks the picture and the NASA website opens. A note says the picture needs alt and the link needs href."},
        lesson_image("picture-links", "html-picture-link.svg"),
        lesson_image("picture-links", "html-link-alt.svg"),
    ],
    "example": {
        "title": "a picture menu",
        "intro": "<p>Click <strong>Try it</strong>, then click each picture. A message under the preview shows where it would go.</p>",
        "code": ["<h1>Picture Menu</h1>", f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit the NASA website\"></a>", f"<a href=\"{WIKI}\"><img src=\"star.svg\" alt=\"Read Wikipedia\"></a>"],
        "explain": [
            "Each img tag sits between an opening and a closing a tag.",
            "The alt text of each picture says where its link goes.",
            "The picture is the link, so there is no link text.",
        ],
    },
    "mistakes": [
        {"wrong": f"<img src=\"rocket.png\" alt=\"Visit NASA\" href=\"{NASA}\">", "why": "<strong>href</strong> belongs on the a tag, not on img. The picture is not a link.", "right": f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit NASA\"></a>"},
        {"wrong": f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit NASA\">", "why": "The closing tag is missing. Everything after the picture becomes part of the link.", "right": f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit NASA\"></a>"},
        {"wrong": f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"A red rocket\"></a>", "why": "The alt text describes the picture, but it does not say where the link goes. A screen reader says link, A red rocket.", "right": f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit the NASA website\"></a>"},
    ],
    "practice": [
        {"level": "Easy", "title": "Make the rocket a link",
         "task": f"<p>Turn the rocket into a picture link to <code>{NASA}</code>.</p>",
         "starter": ["<h1>Go to NASA</h1>", "<img src=\"rocket.png\" alt=\"Visit the NASA website\">"],
         "solution": ["<h1>Go to NASA</h1>", f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit the NASA website\"></a>"],
         "explain": points("Put <code>&lt;a href=\"...\"&gt;</code> before the picture and <code>&lt;/a&gt;</code> after it.", "The img tag stays the same.")},
        {"level": "Medium", "title": "Fix the picture links",
         "task": "<p>Each picture link has one mistake. Find the three mistakes and fix them.</p>",
         "starter": [f"<img src=\"rocket.png\" alt=\"Visit NASA\" href=\"{NASA}\">", f"<a href=\"{CL}\"><img src=\"star.svg\" alt=\"Visit ComputeLounge\">", f"<a href=\"{NASA}\"><img src=\"fish.gif\" alt=\"An orange fish\"></a>"],
         "solution": [f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit NASA\"></a>", f"<a href=\"{CL}\"><img src=\"star.svg\" alt=\"Visit ComputeLounge\"></a>", f"<a href=\"{NASA}\"><img src=\"fish.gif\" alt=\"Visit the NASA website\"></a>"],
         "explain": points("The first link had href on the img tag. Move it to a new a tag.", "The second link was not closed. Add <code>&lt;/a&gt;</code>.", "The third alt text described the fish, but not where the link goes.")},
        {"level": "Challenge", "title": "A picture menu",
         "task": f"<p>Make two picture links. The rocket goes to <code>{NASA}</code> and the star goes to <code>{CL}</code>. Give each picture alt text that says where it goes.</p>",
         "starter": ["<h1>Picture Menu</h1>"],
         "solution": ["<h1>Picture Menu</h1>", f"<a href=\"{NASA}\"><img src=\"rocket.png\" alt=\"Visit the NASA website\"></a>", f"<a href=\"{CL}\"><img src=\"star.svg\" alt=\"Visit ComputeLounge\"></a>"],
         "explain": points("Each picture needs its own a tag around it.", "Your alt text can use different words, as long as it says where the link goes.")},
    ],
})

notes = {
    "title": "Section 6 Notes: Hyperlinks",
    "summary": "Detailed notes for Section 6 of the HTML Course: making a link with the a tag, linking to other websites and your own pages, opening a link in a new tab, jump links with id, and picture links, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": concepts,
}
(ROOT / "notes-6.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-6.json:", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
