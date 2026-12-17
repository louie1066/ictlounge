# Source of content/html-course/notes-5.json. Edit the JSON directly for small changes.
"""Writes content/html-course/notes-5.json: the Section 5 notes page of HTML Course 1 (Images).

Five concepts, one for each of the first five lessons. The key word cards and the lesson diagrams (with their lesson alt text)
are copied from section-5.json, so the notes use the lesson words exactly. The five new diagrams come from notes_5() in
scripts/make_html_diagrams.py.
Run:  python3 scripts/make_html_notes5.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "html-course"
lessons = {l["id"]: l for l in json.loads((ROOT / "section-5.json").read_text(encoding="utf-8"))["lessons"]}

# The picture folder of the course's sample pictures, as written in the lessons
BASE = "https://computelounge.com/images/html-course/samples/"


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

# 1. Adding a picture
concepts.append({
    "id": "adding-pictures", "lesson": "adding-images", "title": "Adding a picture",
    "intro": "<p>A picture makes a page more interesting. You add one with the <strong>img</strong> tag. It needs two attributes. <code>src</code> says <strong>which</strong> picture to show. <code>alt</code> describes the picture in words.</p>",
    "terms": lesson_terms("adding-images", "img", "src"),
    "steps": [
        "Pick a picture. The course has six to try: <code>robot.png</code>, <code>sunset.jpg</code>, <code>tree.png</code>, <code>rocket.png</code>, <code>fish.gif</code> and <code>star.svg</code>.",
        "Type <code>&lt;img</code> where you want the picture to appear on the page.",
        "Add a space, then <code>src=\"</code>, the picture's file name and a closing quote mark.",
        "Add a space, then <code>alt=\"</code>, a few words that describe the picture and a closing quote mark.",
        "Finish with <code>&gt;</code>. Do not write a closing tag, because img is an empty tag.",
        "Check the file name. It must match the real file letter for letter, with the same capitals and the same file type.",
    ],
    "images": [
        {"src": "html-course/html-img-build.svg", "alt": "An img tag built in four steps. First the tag name, img. Then src=\"robot.png\", which says which picture to show. Then alt=\"A smiling robot\", which says what the picture shows. Last, the greater than sign. A note says there is no closing tag, because img is an empty tag."},
        lesson_image("adding-images", "html-same-folder.svg"),
        lesson_image("adding-images", "html-exact-name.svg"),
    ],
    "example": {
        "title": "a page with a picture",
        "intro": "<p>The picture sits in the same folder as the page, so <code>src</code> is just its file name. Click <strong>Try it</strong>, then change the picture to <code>star.svg</code> and write new alt text.</p>",
        "code": ["<h1>My Pet Fish</h1>", "<img src=\"fish.gif\" alt=\"An orange fish\">", "<p>This is Goldie. She loves her food.</p>"],
        "explain": [
            "The picture shows where the img tag is written, so it comes after the heading and before the paragraph.",
            "<code>src=\"fish.gif\"</code> is the file name, with its file type.",
            "<code>alt</code> describes the fish in a few words.",
            "There is no closing tag. The tag ends with <code>&gt;</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "<img src=\"robot.png\" alt=\"A robot\"></img>", "why": "img is an empty tag, so it has no closing tag. The extra <strong>&lt;/img&gt;</strong> is not needed.", "right": "<img src=\"robot.png\" alt=\"A robot\">"},
        {"wrong": "<img src=\"Robot.png\" alt=\"A robot\">", "why": "The real file name starts with a small r. A capital letter makes a different name, so the picture is missing.", "right": "<img src=\"robot.png\" alt=\"A robot\">"},
        {"wrong": "<img robot.png alt=\"A robot\">", "why": "The word <strong>src</strong> and the equals sign are missing. The browser does not know that robot.png is the picture.", "right": "<img src=\"robot.png\" alt=\"A robot\">"},
    ],
    "practice": [
        {"level": "Easy", "title": "Show the rocket",
         "task": "<p>Show the rocket picture under the heading. Give it alt text.</p>",
         "starter": ["<h1>Blast Off</h1>"],
         "solution": ["<h1>Blast Off</h1>", "<img src=\"rocket.png\" alt=\"A red and white rocket\">"],
         "explain": points("The file name is <code>rocket.png</code>, all in small letters.", "Your alt text can use different words. That is fine.")},
        {"level": "Medium", "title": "Fix the pictures",
         "task": "<p>Each line has one mistake. Find the three mistakes and fix them.</p>",
         "starter": ["<img src=\"tree.png\" alt=\"A tree with red apples\"></img>", "<img sorce=\"star.svg\" alt=\"A yellow star\">", "<img src=\"Fish.gif\" alt=\"An orange fish\">"],
         "solution": ["<img src=\"tree.png\" alt=\"A tree with red apples\">", "<img src=\"star.svg\" alt=\"A yellow star\">", "<img src=\"fish.gif\" alt=\"An orange fish\">"],
         "explain": points("img has no closing tag, so <code>&lt;/img&gt;</code> goes.", "The attribute is spelt <code>src</code>, short for source.", "The file is <code>fish.gif</code>, with a small f.")},
        {"level": "Challenge", "title": "My favourite things",
         "task": "<p>Add two pictures to the page, each with alt text, and a short paragraph under each one.</p>",
         "starter": ["<h1>My Favourite Things</h1>"],
         "solution": ["<h1>My Favourite Things</h1>", "<img src=\"robot.png\" alt=\"A smiling blue robot\">", "<p>I like robots because they are clever.</p>", "<img src=\"sunset.jpg\" alt=\"The sun setting over the sea\">", "<p>I like sunsets because the sky is so colourful.</p>"],
         "explain": points("Your pictures and words can be different. That is fine.", "Each picture has its own img tag, with its own src and alt.")},
    ],
})

# 2. Pictures from the internet
concepts.append({
    "id": "pictures-from-the-internet", "lesson": "images-from-the-internet", "title": "Pictures from the internet",
    "intro": "<p>A picture does not have to be a file next to your page. It can live on another website. To show it, you put its full <strong>web address</strong> in <code>src</code>, instead of a file name. But most pictures on the internet have an owner, so think before you use one.</p>",
    "terms": lesson_terms("images-from-the-internet", "Web address", "Online picture", "Copyright"),
    "steps": [
        "Find the picture on a website.",
        "Check who owns it. Use it only if you made it, or the website says it is free to use.",
        "Right-click the picture and choose <strong>Copy image address</strong>. On a phone or tablet, press and hold the picture and look for a choice to copy its address.",
        "In your code, type <code>&lt;img src=\"</code> and paste the address.",
        "Type the closing quote mark, then add the <code>alt</code> text and the closing <code>&gt;</code>.",
        "Check that the address starts with <code>https://</code> and is all there. One missing letter and the picture will not load.",
    ],
    "images": [
        lesson_image("images-from-the-internet", "html-web-address.svg"),
        {"src": "html-course/html-copy-address.svg", "alt": "Three steps to use a picture from another website. Step 1: right-click the picture. Step 2: choose Copy image address from the menu. Step 3: paste the address into src, between the quote marks. A reminder says to ask who owns the picture first."},
        lesson_image("images-from-the-internet", "html-picture-rights.svg"),
    ],
    "example": {
        "title": "an online picture",
        "intro": "<p>The picture comes from a web address, one of this course's own sample pictures. Click <strong>Try it</strong> and change <code>rocket.png</code> at the end of the address to <code>star.svg</code>.</p>",
        "code": ["<h1>Space Mail</h1>", f"<img src=\"{BASE}rocket.png\" alt=\"A red and white rocket\">", "<p>Sent from the launch pad.</p>"],
        "explain": [
            "<code>src</code> holds a full web address, so the browser fetches the picture from the internet.",
            "The address starts with <code>https://</code>, then the website, then the folder, then the file name.",
            "A web address has no spaces in it.",
            "If the picture cannot load, the alt text shows instead.",
        ],
    },
    "mistakes": [
        {"wrong": f"<img src=\"computelounge.com/images/html-course/samples/tree.png\" alt=\"A tree\">", "why": "The address does not start with <strong>https://</strong>. The browser thinks it is a folder next to your page, so it cannot find the picture.", "right": f"<img src=\"{BASE}tree.png\" alt=\"A tree\">"},
        {"wrong": f"<img src=\"{BASE}tree.png alt=\"A tree\">", "why": "The closing quote mark after the address is missing, so the browser reads the rest of the line as part of the address.", "right": f"<img src=\"{BASE}tree.png\" alt=\"A tree\">"},
        {"wrong": f"<img src=\"{BASE}Tree.PNG\" alt=\"A tree\">", "why": "Capital letters count. The file is called <strong>tree.png</strong>, all in small letters.", "right": f"<img src=\"{BASE}tree.png\" alt=\"A tree\">"},
    ],
    "practice": [
        {"level": "Easy", "title": "Show the tree from its address",
         "task": f"<p>Show the tree picture using its full web address: <code>{BASE}tree.png</code></p>",
         "starter": ["<h1>Our Tree</h1>"],
         "solution": ["<h1>Our Tree</h1>", f"<img src=\"{BASE}tree.png\" alt=\"A tree with red apples\">"],
         "explain": points("Paste the whole address between the quote marks of <code>src</code>.", "The address starts with <code>https://</code> and ends with the file name.")},
        {"level": "Medium", "title": "Fix the addresses",
         "task": "<p>Each line has one mistake in its web address. Find the three mistakes and fix them.</p>",
         "starter": [f"<img src=\"computelounge.com/images/html-course/samples/star.svg\" alt=\"A yellow star\">", f"<img src=\"{BASE}sunset.JPG\" alt=\"A sunset\">", f"<img src=\"{BASE}fish.gif alt=\"An orange fish\">"],
         "solution": [f"<img src=\"{BASE}star.svg\" alt=\"A yellow star\">", f"<img src=\"{BASE}sunset.jpg\" alt=\"A sunset\">", f"<img src=\"{BASE}fish.gif\" alt=\"An orange fish\">"],
         "explain": points("The first address was missing <code>https://</code> at the start.", "The file is <code>sunset.jpg</code>, in small letters.", "The last line was missing the closing quote mark after the address.")},
        {"level": "Challenge", "title": "Two ways to show a picture",
         "task": "<p>Show the robot using its file name. Show the tree using its web address. Give both pictures alt text.</p>",
         "starter": ["<h1>Two Ways</h1>", "<p>A picture from a file name:</p>", "<p>A picture from a web address:</p>"],
         "solution": ["<h1>Two Ways</h1>", "<p>A picture from a file name:</p>", "<img src=\"robot.png\" alt=\"A smiling blue robot\">", "<p>A picture from a web address:</p>", f"<img src=\"{BASE}tree.png\" alt=\"A tree with red apples\">"],
         "explain": points("A file name works when the picture is next to your page.", "A web address works for a picture on another website.")},
    ],
})

# 3. Your own pictures
concepts.append({
    "id": "your-own-pictures", "lesson": "your-own-images", "title": "Your own pictures",
    "intro": "<p>The best pictures for your page are your own: a photo you took or a drawing you made. On a real website you save the picture in the same folder as your page, then write its file name in <code>src</code>. In this editor you press <strong>Add picture</strong> instead. Either way, the name in your code must match the file.</p>",
    "terms": lesson_terms("your-own-images", "File type"),
    "steps": [
        "Choose a picture file. The common types are <code>.jpg</code> for photos, <code>.png</code> for graphics, <code>.gif</code> for simple pictures and <code>.svg</code> for drawings.",
        "Give it a clean name: small letters, no spaces and a hyphen between words, like <code>my-cat.jpg</code>.",
        "In the editor, press <strong>Add picture</strong> and choose the file from your device.",
        "Write <code>&lt;img src=\"my-cat.jpg\" alt=\"...\"&gt;</code>, using your own file name and alt text.",
        "Look at the preview. If you see the alt text instead of the picture, the name in <code>src</code> does not match the file.",
        "Remember that added pictures stay only while the page is open. Add them again next time.",
    ],
    "images": [
        lesson_image("your-own-images", "html-file-types.svg"),
        {"src": "html-course/html-add-picture.svg", "alt": "Four steps to use your own picture. Step 1: rename it with small letters and a hyphen, so My Cat.JPG becomes my-cat.jpg. Step 2: press the Add picture button in the editor. Step 3: write its name in src. Step 4: check that the picture shows in the preview. The name in src must be the name of the file."},
    ],
    "example": {
        "title": "a picture from a file",
        "intro": "<p>Until you add a picture of your own, this page uses the sample picture <code>fish.gif</code>. Click <strong>Try it</strong>, press <strong>Add picture</strong> and choose a picture. Then change <code>fish.gif</code> to its name.</p>",
        "code": ["<h1>My Pet</h1>", "<img src=\"fish.gif\" alt=\"An orange fish\">", "<p>Change the picture and the alt text to your own.</p>"],
        "explain": [
            "<code>fish.gif</code> is the file name. The file type, <code>.gif</code>, is part of the name.",
            "When you add your own picture, change <code>fish.gif</code> to its exact file name.",
            "Change the alt text too, so it describes your picture.",
        ],
    },
    "mistakes": [
        {"wrong": "<img src=\"My Cat.JPG\" alt=\"My cat\">", "why": "A space and capital letters are easy to get wrong. Rename the file with small letters and a hyphen, then use the new name.", "right": "<img src=\"my-cat.jpg\" alt=\"My cat\">"},
        {"wrong": "<img src=\"fish\" alt=\"A fish\">", "why": "The file type is missing. The name must end with <strong>.gif</strong>.", "right": "<img src=\"fish.gif\" alt=\"A fish\">"},
        {"wrong": "<img src=\"fish.png\" alt=\"A fish\">", "why": "The fish is a .gif file, not a .png file. The file type must match too.", "right": "<img src=\"fish.gif\" alt=\"A fish\">"},
    ],
    "practice": [
        {"level": "Easy", "title": "Add a picture of your own",
         "task": "<p>Press <strong>Add picture</strong> and choose any picture from your device. Show it on the page with its exact file name and alt text.</p>",
         "starter": ["<h1>My Picture</h1>"],
         "solution": ["<h1>My Picture</h1>", "<img src=\"my-picture.jpg\" alt=\"A picture I added\">"],
         "explain": points("Your file name will be different. Write the name of the file you added, exactly.", "The picture shows only when the name in <code>src</code> matches the file.")},
        {"level": "Medium", "title": "Fix the file names",
         "task": "<p>Each line has one mistake in the file name. Find the three mistakes and fix them.</p>",
         "starter": ["<img src=\"Fish.gif\" alt=\"An orange fish\">", "<img src=\"rocket\" alt=\"A red and white rocket\">", "<img src=\"star.png\" alt=\"A yellow star\">"],
         "solution": ["<img src=\"fish.gif\" alt=\"An orange fish\">", "<img src=\"rocket.png\" alt=\"A red and white rocket\">", "<img src=\"star.svg\" alt=\"A yellow star\">"],
         "explain": points("A capital F makes a different name: it is <code>fish.gif</code>.", "The rocket's file type was missing: <code>.png</code>.", "The star is an .svg drawing, not a .png.")},
        {"level": "Challenge", "title": "A small gallery",
         "task": "<p>Show three of the sample pictures. Put an h2 heading above each one and give each picture alt text.</p>",
         "starter": ["<h1>My Gallery</h1>"],
         "solution": ["<h1>My Gallery</h1>", "<h2>A tree</h2>", "<img src=\"tree.png\" alt=\"A tree with red apples\">", "<h2>A star</h2>", "<img src=\"star.svg\" alt=\"A yellow star\">", "<h2>A rocket</h2>", "<img src=\"rocket.png\" alt=\"A red and white rocket\">"],
         "explain": points("You can choose any three pictures. That is fine.", "Check every file name and file type in the sample list.")},
    ],
})

# 4. Alt text
concepts.append({
    "id": "alt-text", "lesson": "alt-text", "title": "Alt text",
    "intro": "<p>The <strong>alt</strong> attribute holds words that describe a picture. Alt is short for alternative, because the words stand in for the picture. They show if the picture cannot load, they are read aloud to people who cannot see it, and they help search engines understand your page.</p>",
    "terms": lesson_terms("alt-text", "Alt text", "Screen reader", "Decorative picture"),
    "steps": [
        "Look at the picture and ask: what does it show?",
        "Imagine you are describing it to a friend on the phone. Use a few words.",
        "Write them in <code>alt=\"...\"</code>, inside the img tag.",
        "Do not use the file name. Do not start with \"picture of\", because a screen reader already says that it is a picture.",
        "If the picture is only for looks and adds nothing new, write <code>alt=\"\"</code> so screen readers skip it.",
        "Test it: if the picture vanished, would the alt text still tell the reader what they missed?",
    ],
    "images": [
        lesson_image("alt-text", "html-alt-text.svg"),
        lesson_image("alt-text", "html-alt-good-bad.svg"),
        {"src": "html-course/html-alt-decision.svg", "alt": "A guide to choosing alt text. If the picture tells the reader something new, describe it in a few clear words, like A red and white rocket. If the picture is only for looks, leave the alt empty, written as alt equals two quote marks, and screen readers will skip it. Do not use a file name, and do not start with picture of."},
    ],
    "example": {
        "title": "describing and skipping",
        "intro": "<p>The fish is part of the story, so it gets a description. The star is only a decoration, so its alt is empty. Click <strong>Try it</strong> and change the fish's alt text.</p>",
        "code": ["<h1>Ocean Facts</h1>", "<img src=\"fish.gif\" alt=\"An orange fish\">", "<img src=\"star.svg\" alt=\"\">", "<p>Fish breathe through gills.</p>"],
        "explain": [
            "The fish tells the reader something, so its alt text says what it shows.",
            "The star adds nothing new, so <code>alt=\"\"</code> tells a screen reader to skip it.",
            "Both pictures still have an alt attribute. An empty alt is a choice, not a mistake.",
        ],
    },
    "mistakes": [
        {"wrong": "<img src=\"tree.png\">", "why": "There is no alt attribute at all, so nobody who cannot see the picture knows what it shows.", "right": "<img src=\"tree.png\" alt=\"A tree with red apples\">"},
        {"wrong": "<img src=\"tree.png\" alt=\"tree.png\">", "why": "A file name means nothing to a listener. Describe the picture instead.", "right": "<img src=\"tree.png\" alt=\"A tree with red apples\">"},
        {"wrong": "<img src=\"rocket.png\" alt=\"Picture of a rocket\">", "why": "A screen reader already says that it is a picture. Start with what you can see.", "right": "<img src=\"rocket.png\" alt=\"A red and white rocket taking off\">"},
    ],
    "practice": [
        {"level": "Easy", "title": "Describe the tree",
         "task": "<p>This picture has no alt text. Add alt text that describes it.</p>",
         "starter": ["<h1>Apple Tree</h1>", "<img src=\"tree.png\">"],
         "solution": ["<h1>Apple Tree</h1>", "<img src=\"tree.png\" alt=\"A tree with red apples\">"],
         "explain": points("Look at the picture in the preview, then say what you see.", "Your words can be different. That is fine.")},
        {"level": "Medium", "title": "Fix the alt text",
         "task": "<p>Each picture has a problem with its alt text. Find the three problems and fix them.</p>",
         "starter": ["<img src=\"robot.png\" alt=\"robot.png\">", "<img src=\"fish.gif\" alt=\"Picture of a fish\">", "<img src=\"rocket.png\">"],
         "solution": ["<img src=\"robot.png\" alt=\"A smiling blue robot\">", "<img src=\"fish.gif\" alt=\"An orange fish\">", "<img src=\"rocket.png\" alt=\"A red and white rocket\">"],
         "explain": points("The first alt text was a file name. Describe the picture instead.", "The second started with \"Picture of\". Start with what you see.", "The third had no alt at all.")},
        {"level": "Challenge", "title": "Describe it or skip it",
         "task": "<p>The rocket is the point of this page, so describe it. The two stars are only decoration, so give them an empty alt.</p>",
         "starter": ["<img src=\"star.svg\" alt=\"A star\">", "<h1>Rocket Launch Day</h1>", "<img src=\"rocket.png\" alt=\"rocket\">", "<img src=\"star.svg\" alt=\"A star\">"],
         "solution": ["<img src=\"star.svg\" alt=\"\">", "<h1>Rocket Launch Day</h1>", "<img src=\"rocket.png\" alt=\"A red and white rocket taking off\">", "<img src=\"star.svg\" alt=\"\">"],
         "explain": points("A picture that tells the reader nothing new gets <code>alt=\"\"</code>.", "A picture that matters gets a short, clear description.")},
    ],
})

# 5. Picture size
concepts.append({
    "id": "picture-size", "lesson": "image-size", "title": "Picture size",
    "intro": "<p>Pictures come in many sizes, and some are far too big for a page. The <strong>width</strong> attribute sets how wide a picture shows. The number is counted in pixels. If you set only the width, the browser works out the height, so the picture keeps its shape.</p>",
    "terms": lesson_terms("image-size", "width", "Pixel", "Stretched picture"),
    "steps": [
        "Choose how wide the picture should be. On most screens, 100 is small, 200 is medium and 300 is big.",
        "In the img tag, after the alt text, type a space and <code>width=\"</code>.",
        "Type the number and a closing quote mark, like <code>width=\"200\"</code>.",
        "Write just the number. In this attribute the unit is always pixels, so <code>px</code> is not allowed.",
        "Leave out the height. The browser works it out, so the picture keeps its shape.",
        "To make a picture half as wide, divide its width by two. A picture 400 pixels wide becomes <code>width=\"200\"</code>.",
    ],
    "images": [
        lesson_image("image-size", "html-img-size.svg"),
        {"src": "html-course/html-keep-shape.svg", "alt": "A picture that is really 400 pixels wide and 300 high. With width=\"200\" only, the browser works out the height as 150, and the picture keeps its shape. With width=\"200\" and height=\"100\", the picture is squashed flat and stretched out of shape. A note says to set only the width."},
    ],
    "example": {
        "title": "two sizes of one picture",
        "intro": "<p>The same file shows twice, at two widths. Click <strong>Try it</strong> and change the widths.</p>",
        "code": ["<h1>Rocket Sizes</h1>", "<img src=\"rocket.png\" alt=\"A small rocket\" width=\"80\">", "<img src=\"rocket.png\" alt=\"A big rocket\" width=\"240\">"],
        "explain": [
            "One picture file can be shown as many times as you like.",
            "240 is three times 80, so the second rocket is three times as wide, and three times as tall.",
            "No height is set, so neither rocket is stretched.",
        ],
    },
    "mistakes": [
        {"wrong": "<img src=\"fish.gif\" alt=\"A fish\" width=\"200px\">", "why": "The unit is already pixels, so <strong>px</strong> is not allowed here. Write just the number.", "right": "<img src=\"fish.gif\" alt=\"A fish\" width=\"200\">"},
        {"wrong": "<img src=\"fish.gif\" alt=\"A fish\" width=\"200\" height=\"60\">", "why": "Setting both can stretch the picture out of shape. Set only the width.", "right": "<img src=\"fish.gif\" alt=\"A fish\" width=\"200\">"},
        {"wrong": "<img src=\"fish.gif\" alt=\"A fish\" wide=\"200\">", "why": "The attribute is called <strong>width</strong>, not wide. The browser skips a word it does not know.", "right": "<img src=\"fish.gif\" alt=\"A fish\" width=\"200\">"},
    ],
    "practice": [
        {"level": "Easy", "title": "A smaller tree",
         "task": "<p>Make the tree 150 pixels wide.</p>",
         "starter": ["<h1>Small Tree</h1>", "<img src=\"tree.png\" alt=\"A tree with red apples\">"],
         "solution": ["<h1>Small Tree</h1>", "<img src=\"tree.png\" alt=\"A tree with red apples\" width=\"150\">"],
         "explain": points("Add <code>width=\"150\"</code> inside the img tag.", "Do not set a height. The browser works it out.")},
        {"level": "Medium", "title": "Fix the sizes",
         "task": "<p>Each picture has one mistake with its size. Find the three mistakes and fix them. Keep each picture 200 pixels wide.</p>",
         "starter": ["<img src=\"rocket.png\" alt=\"A red and white rocket\" width=\"200px\">", "<img src=\"fish.gif\" alt=\"An orange fish\" width=\"200\" height=\"40\">", "<img src=\"star.svg\" alt=\"A yellow star\" wide=\"200\">"],
         "solution": ["<img src=\"rocket.png\" alt=\"A red and white rocket\" width=\"200\">", "<img src=\"fish.gif\" alt=\"An orange fish\" width=\"200\">", "<img src=\"star.svg\" alt=\"A yellow star\" width=\"200\">"],
         "explain": points("<code>px</code> is not allowed in the width attribute.", "The height squashed the fish. Take it out.", "The attribute is spelt <code>width</code>.")},
        {"level": "Challenge", "title": "Small, medium and large",
         "task": "<p>Show the star three times: 50, 100 and 200 pixels wide. Give each one alt text and set only the width.</p>",
         "starter": ["<h1>Three Stars</h1>"],
         "solution": ["<h1>Three Stars</h1>", "<img src=\"star.svg\" alt=\"A small yellow star\" width=\"50\">", "<img src=\"star.svg\" alt=\"A medium yellow star\" width=\"100\">", "<img src=\"star.svg\" alt=\"A large yellow star\" width=\"200\">"],
         "explain": points("The same file is used three times, each with its own width.", "Because only the width is set, the stars keep their shape.")},
    ],
})

notes = {
    "title": "Section 5 Notes: Images",
    "summary": "Detailed notes for Section 5 of the HTML Course: adding a picture with the img tag, using a picture from the internet, using your own pictures, writing alt text and setting a picture's width, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": concepts,
}
(ROOT / "notes-5.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
