"""The words and the code changes of the guide "Build Your First Website" (HTML, CSS and JavaScript Editor). Every step is data: its sentence, and
what it changes. shots.py does the same changes in the real tool and takes the pictures; build.py makes the web pages and the PDF. So the code in
the text, the code in the pictures and the code in the tool are always the same.

step(text, note, ...):
  sub=(old, new)   changes the open code box: old must be in it exactly once. new=None: old is deleted
  tab="css"        opens that tab first        run=True    presses Run and shows the code and the preview side by side
  see="..."        what the preview picture shows (alt text)      look="css selector"   the part of the page to frame
  act, pics        other actions and pictures: see do() in shots.py"""

import difflib

TOOL = "../tools/html-css-js-editor.html"
HTML, CSS = "../html-course/", "../css-course/"
PHOTO = "../images/guides/build-your-first-website/garden.jpg"
MAP = "https://www.openstreetmap.org/"
WIKI = "https://en.wikipedia.org/wiki/Community_garden"
BLANK = {"html": "<!DOCTYPE html>\n<html>\n<body>\n\n</body>\n</html>", "css": "/* CSS goes here */"}
# Web page only: how to use the Copy buttons of the complete code
COPY_NOTE = (f"**To use our code:** Press **Copy** above a box. In the [editor]({TOOL}), open the same tab, select all the old code with `Ctrl` and `A`, and paste with `Ctrl` and `V` (`Cmd` on a Mac). This replaces your own code, so press **Download ZIP** first if you want to keep it. "
             f"The photo is not in the code: save [garden.jpg]({PHOTO}) and add it with **Choose files**.")

GUIDE = {
    "demo": "garden-site",          # the finished website: files/guides/<demo>/, linked from the first and last page
    "id": "build-your-first-website", "title": "Build Your First Website", "pdf": "Build_Your_First_Website.pdf",
    "doc_title": "Build Your First Website: a step-by-step HTML guide for beginners", "cover": "Make a web page that works on phones, tablets and computers, one step at a time",
    "for": "For absolute beginners of any age", "page_title": "Free HTML Guide for Beginners", "category": "web-design", "menu_blurb": "HTML for beginners, step by step",
    "intro": "Build a small website for a community garden in our free HTML editor. You start with one line and finish with a page that fits phones, tablets and computers. No experience needed, at any age.",
    "summary": "Build a small website from start to finish with HTML and a little CSS. Every step has the code and a real screenshot. Read it online or download the PDF.",
    "related": "Want to practise more? Our free courses [HTML Basic](../html-course/index.html) and [CSS Basic](../css-course/index.html) go deeper. Ready to build? Open the [HTML, CSS and JavaScript Editor](../tools/html-css-js-editor.html). Finished it? Carry on with the next guide, [Make Your Website Interactive](make-your-website-interactive.html).",
    "contents_note": "You build one website all the way through, so work in order. Each section adds to the page from the section before.",
    "terms": "You may print it and share it with your students or family. Please do not sell it or publish it as your own work.",
    "edition": "First edition, January 2027",
}


def step(text, note=None, **do):
    return {"text": text, "note": note, **do}


def run(see, look=None, note=None, text="Press **Run**.", **do):
    return step(text, note, run=True, see=see, look=look, **do)


START = [
    ("p", "**HTML** is the code that every web page is made of. In this guide you will type HTML yourself and build a small website for a community garden. You will also use a little **CSS**, the code for colours and layout. "
          "You will use our free **HTML, CSS and JavaScript Editor**. It runs in your web browser, so there is nothing to install."),
    ("wide", "tool-parts", "The HTML, CSS and JavaScript Editor with seven numbered parts: the Run button, the tabs, the code box, the preview, the bar between them, the ZIP buttons and the Full screen button."),
    ("labels", ["**Run**: press it to see your page", "**Tabs**: HTML and CSS have their own boxes. You will not need JavaScript", "**Code box**: type your code here. Each line has a number",
                "**Preview**: your web page appears here", "**Bar**: drag it left or right to change the width of the preview. It appears on wide screens only", "**Download ZIP** and **Open ZIP**: save your website and open it again", "**Full screen**: more room to work, on a computer"]),
    ("p", "**Your pictures**, where you add a photo, is further down, under the code box. You will use it in Section 4."),
    ("h2", "How to use this guide"),
    ("ul", [f"Open the [editor]({TOOL}) on a laptop or desktop computer if you can. A tablet works too: turn it sideways to see the bar. On a phone, the preview is under the code and there is no bar, so skip the steps that use it.",
            "Do one numbered step at a time. Type the **highlighted** lines. The other lines are there to show you the right place.",
            "An orange frame in a picture shows what to press, what you typed or what changed.",
            "Press `Enter` to start a new line. To add a line between two others, click at the end of the upper one and press `Enter`.",
            "Type the code exactly as you see it, with every `<`, `>` and `\"`. Line numbers are not part of the code.",
            "Our pictures use larger text. Press **A+** to make yours larger too.",
            "Made a mistake? Press `Ctrl` and `Z` together (`Cmd` and `Z` on a Mac) to go back."]),
    ("tip", "**Keep your work.** The editor remembers your code in this browser, but it forgets your pictures when you close or reload the page. Press **Download ZIP** at the end of each visit. It saves one file that holds your whole website. Next time, press **Open ZIP** and choose that file."),
]

H_INTRO = "<p>Welcome! We are neighbours who grow fruit and vegetables together.</p>"
CARD = '  <div class="card">\n    <h3>{}</h3>\n    <p>{}</p>\n  </div>\n'

SECTIONS = [
    {"slug": "getting-started", "title": "Getting started", "kind": "Your first tag", "minutes": 10, "colour": "#0b6570",
     "summary": "Open the editor, type your first line of HTML and see it turn into a web page.",
     "description": "Free HTML guide for beginners, section 1: open the online editor, learn what a tag is and make your first web page. With real screenshots.",
     "add": ["Your first line of text", "One word in bold"],
     "lessons": [("What is HTML?", HTML + "what-is-html"), ("Tags and Elements", HTML + "tags-and-elements")],
     "steps": [
         step(f"Open the [HTML, CSS and JavaScript Editor]({TOOL}).", "If you see other code in the box, press **Clear** and then **Yes, clear**.", pics=["tool"], see="The editor with an empty page. The code box on the left has six lines of code and the preview on the right is empty."),
         step("Click the empty line 4, between `<body>` and `</body>`.", "The editor starts with the code for an empty page. You will learn what these lines do in Section 2.", act=[("line", 4)], pics=["code"], lines=[4], see="The code box with the empty line 4 framed."),
         step("Type this line.", sub=("<body>\n\n", "<body>\n<p>Hello!</p>\n")),
         step("Press **Run**.", "The button turns orange when your code has changed. Press it every time you want to see your page.", run=True, see="The word Hello! on a white page.", look="p", button=True),
         step("Change `Hello!` to `My first web page!`", sub=("<p>Hello!</p>", "<p>My first web page!</p>")),
         step("Put `<strong>` before the word `first` and `</strong>` after it.", sub=("My first web", "My <strong>first</strong> web")),
         run("The text My first web page! The word first is bold.", "strong")],
     "explain": ["**HTML** is short for HyperText Markup Language. It tells the browser what each part of a page is: a heading, a paragraph, a picture and so on.",
                 "A **tag** is a word inside `<` and `>`. Most tags come in pairs. `<p>` starts a paragraph and `</p>` ends it. The end tag has a `/`.",
                 "The two tags and everything between them are called an **element**.",
                 "`<strong>` marks important words. Browsers show them in bold.",
                 "Tags can go inside other tags. Close the inside one first: `<p><strong>` … `</strong></p>`."],
     "wrong": [["Nothing changes", "Press **Run** again after each change."], ["All the text after one word is bold", "Check that the end tag is `</strong>`, with the `/`."], ["You see part of a tag on the page", "A `<` or `>` is missing. Compare your line with the picture."]]},

    {"slug": "page-structure", "title": "Page structure", "kind": "The skeleton of a page", "minutes": 10, "colour": "#7a3e9d",
     "summary": "Type the lines that every web page needs, and find out what each one is for.",
     "description": "Free HTML guide for beginners, section 2: type the doctype, html, head and body tags that every web page needs, and learn what they do.",
     "add": ["The doctype", "The `html`, `head` and `body` elements"],
     "lessons": [("The Structure of a Web Page", HTML + "page-structure")],
     "steps": [
         step("Click in the code box. Press `Ctrl` and `A` together to select all the code, then press `Delete`.", "On a Mac, press `Cmd` and `A`. You are going to type the whole page yourself.", sub=("*", ""), pics=["code"], see="The HTML code box is empty. Only line number 1 is left."),
         step("Type the doctype.", sub=("", "<!DOCTYPE html>")),
         step("Click at the end of line 1 and press `Enter`. Type the `html` start tag and end tag on two new lines.", sub=("<!DOCTYPE html>", '<!DOCTYPE html>\n<html lang="en">\n</html>')),
         step("Click at the end of `<html lang=\"en\">` and press `Enter`. Type the `head` tags.", sub=('<html lang="en">\n', '<html lang="en">\n<head>\n</head>\n')),
         step("Click at the end of `</head>` and press `Enter`. Type the `body` tags.", sub=("</head>\n", "</head>\n<body>\n</body>\n")),
         step("Click at the end of `<body>` and press `Enter`. Type a paragraph.", sub=("<body>\n", "<body>\n<p>Welcome to our garden.</p>\n")),
         run("The sentence Welcome to our garden. on a white page.", "p")],
     "explain": ["`<!DOCTYPE html>` is always the first line. It tells the browser to use the modern rules for web pages.",
                 "`<html>` holds the whole page. `lang=\"en\"` says that the page is in English, so screen readers pronounce it correctly.",
                 "`<head>` holds information **about** the page. Visitors do not see it on the page itself.",
                 "`<body>` holds everything that visitors **do** see.",
                 "`lang=\"en\"` is an **attribute**: extra information inside a start tag. It has a name, an `=` and a value in quotation marks."],
     "wrong": [["The page is empty", "Make sure that the paragraph is between `<body>` and `</body>`."], ["You are not sure about the order", "Close tags in the opposite order: `</body>` comes before `</html>`."]]},

    {"slug": "title-headings-and-text", "title": "Title, headings and text", "kind": "Words on the page", "minutes": 10, "colour": "#a8481c",
     "summary": "Give your page a title, a main heading, two smaller headings and some text.",
     "description": "Free HTML guide for beginners, section 3: add a page title, headings and paragraphs to your first website. Code and real screenshots at every step.",
     "add": ["A page title", "One main heading and two smaller headings", "Three paragraphs"],
     "lessons": [("Headings", HTML + "headings"), ("Paragraphs", HTML + "paragraphs")],
     "steps": [
         step("Between `<head>` and `</head>`, type the title of your page.", "The title appears on the browser tab and in search results. It does not appear in the preview.", sub=("<head>\n", "<head>\n<title>Green Corner Garden</title>\n")),
         step("Under `<body>`, type the main heading.", sub=("<body>\n", "<body>\n<h1>Green Corner Garden</h1>\n")),
         run("A large bold heading, Green Corner Garden, above the sentence Welcome to our garden.", "h1"),
         step("Change the paragraph to this longer text.", "A long line continues on the next row. It is still one line of code, so it has one number.", sub=("<p>Welcome to our garden.</p>", H_INTRO)),
         step("Under it, add a smaller heading and a paragraph.", sub=(H_INTRO + "\n", H_INTRO + "\n<h2>What we do</h2>\n<p>Every Saturday we dig, plant and share.</p>\n")),
         step("Add one more heading and paragraph above `</body>`.", sub=("plant and share.</p>\n", "plant and share.</p>\n<h2>Visit us</h2>\n<p>We are open on Saturdays from 9 am to 1 pm. Entry is free.</p>\n")),
         run("The main heading, the welcome text, and two smaller headings, What we do and Visit us, each with a paragraph.", "h2")],
     "explain": ["`<title>` names the page. Keep it short and clear, because search engines show it.",
                 "`<h1>` is the main heading. Use it once on each page.",
                 "`<h2>` is a heading for one part of the page. HTML has six levels of heading, from `<h1>` to `<h6>`.",
                 "`<p>` is a **paragraph**. The browser starts each one on a new line, with a gap around it.",
                 "Choose a heading for its meaning, not for its size. You can change the size later with CSS."],
     "wrong": [["Everything below a heading is large and bold", "The end tag is missing or wrong. `<h1>` needs `</h1>`."], ["The title is on the page", "Move the `<title>` line between `<head>` and `</head>`."]]},

    {"slug": "images", "title": "Images", "kind": "A picture with alt text", "minutes": 15, "colour": "#3b6b2a",
     "summary": "Add a photo to the page, describe it for people who cannot see it, and save your work.",
     "description": "Free HTML guide for beginners, section 4: add a picture to your web page, write good alt text, set its width and save your website as a ZIP file.",
     "add": ["A photo of the garden", "A description of the photo", "A width that fits the page"],
     "lessons": [("Your Own Pictures", HTML + "your-own-images"), ("Alt Text", HTML + "alt-text"), ("Picture Size", HTML + "image-size")],
     "steps": [
         step(f"Save [the garden photo]({PHOTO}) on your computer. Keep the name `garden.jpg`.", "Open the link, right-click the photo and choose **Save image as**. On a tablet or phone, press and hold the photo.", photo=True, see="The photo to save: wooden raised beds full of plants beside a path, with a small red shed and trees behind them."),
         step("In the editor, scroll down to **Your pictures** and press **Choose files**.", "Some browsers call this button **Browse**.", act=[("show", ".ce-images")], pics=["files"], see="The Your pictures area under the code box, with the Choose files button framed."),
         step("Choose `garden.jpg`. It appears in the list.", act=[("file", "garden.jpg")], pics=["picked"], see="The Your pictures area. The list now shows garden.jpg with a small copy of the photo."),
         step("Under the `<h1>` line, type the image tag.", sub=("Green Corner Garden</h1>\n", 'Green Corner Garden</h1>\n<img src="garden.jpg" alt="Raised beds full of plants, with a red shed behind them">\n')),
         run("The photo is much wider than the preview. Only its left side fits.", "img", still=True, note="The photo is too wide for the page. You will fix that now."),
         step("Before the `>` at the end of the image tag, type a space and `width=\"400\"`.", sub=('behind them">', 'behind them" width="400">')),
         run("The whole photo fits under the heading.", "img"),
         step("Press **Download ZIP** to save your website.", "A ZIP is one file that holds all the others. Your pictures are inside it too.", act=[("zip",)], pics=["saved"], see="The buttons above the code box with Download ZIP framed. The message says: Your ZIP file is ready: my-web-page.zip.")],
     "explain": ["`<img>` puts a picture on the page. It has no end tag, because there is no text to put inside it.",
                 "`src` is short for **source**. It is the exact file name of the picture.",
                 "`alt` is the **alternative text**. Screen readers read it aloud for people who cannot see the picture. It also appears if the picture does not load. Say what is important in the picture, in one short sentence.",
                 "`width=\"400\"` sets the width to 400 **pixels**. A pixel is one of the tiny dots on a screen. The height changes by itself, so the photo keeps its shape."],
     "wrong": [["A warning says that no picture has that name", "The name in `src` must match exactly. `Garden.jpg` and `garden.jpg` are different."], ["The picture is gone after you reload the page", "The editor does not keep pictures. Press **Choose files** and add it again, or open your ZIP."],
               ["The photo is too big to add", "Each picture can be up to 2 MB. Use ours, or make yours smaller with the [Image Converter](../tools/image-converter.html)."]]},

    {"slug": "hyperlinks", "title": "Hyperlinks", "kind": "Links that work", "minutes": 15, "colour": "#4a4aa8",
     "summary": "Link your page to two other websites, then add a link that jumps to a part of your own page.",
     "description": "Free HTML guide for beginners, section 5: link to other websites, add a jump link to a part of your own page and test them. With real screenshots.",
     "add": ["A link to a page about community gardens", "A link to a map", "A link that jumps down to **Visit us**"],
     "lessons": [("Your First Link", HTML + "adding-links"), ("Jump to a Part of the Same Page", HTML + "jump-links")],
     "steps": [
         step("Under the line `<p>Every Saturday we dig, plant and share.</p>`, type a paragraph with a link.", "The address is long. On the web page of this guide, you can copy it.", sub=("plant and share.</p>\n", f'plant and share.</p>\n<p><a href="{WIKI}">Read about community gardens</a></p>\n')),
         run("The link Read about community gardens, in blue and underlined.", "a"),
         step("Click the link in the preview.", "The website opens in a new tab. Close that tab to come back to the editor.", act=[("link", "a")], pics=["status"], see="The message above the code box says that the link goes to en.wikipedia.org and opens in a new tab."),
         step("Under the paragraph about opening times, type a second link.", sub=("Entry is free.</p>\n", f'Entry is free.</p>\n<p><a href="{MAP}">Find us on the map</a></p>\n')),
         run("The new link, Find us on the map, at the bottom of the page.", f"a[href='{MAP}']"),
         step("In the heading `Visit us`, type a space and `id=\"visit\"` after `<h2`.", "This gives the heading a name, so that a link can find it.", sub=("<h2>Visit us</h2>", '<h2 id="visit">Visit us</h2>')),
         step("Under the welcome text, type a link to that name.", "Do not forget the `#` before `visit`.", sub=(H_INTRO + "\n", H_INTRO + '\n<p><a href="#visit">Plan your visit</a></p>\n')),
         run("The new link, Plan your visit, under the welcome text.", "a[href='#visit']"),
         step("Click **Plan your visit** in the preview.", "The page moves down to show **Visit us**. Your page is still short, so it may move only a little, or not at all. You will try the link again in Section 12, when the page is longer.", act=[("jump", "a[href='#visit']")], pics=["preview"], frame="#visit", see="The page has moved down, so that the heading Visit us and the text under it are in view.")],
     "explain": ["`<a>` makes a link. The letter stands for **anchor**.",
                 "`href` is the address that the link goes to. For another website, type the full address, starting with `https://`.",
                 "`id=\"visit\"` gives one element a name. Use each name only once on a page. `href=\"#visit\"` is a **jump link**: it goes to the element with that name. Visitors can find what they need without scrolling.",
                 "The words between `<a>` and `</a>` are what people click. Use words that say where the link goes, not “click here”.",
                 "The garden is not a real place, so the map link opens the front page of OpenStreetMap, a free map of the world. On your own website, link to your real address."],
     "wrong": [["The link goes to the wrong place", "Compare every character of the address with the guide."], ["Half of the page has become a link", "The end tag `</a>` is missing."], ["Nothing opens", "Your browser may have blocked the new tab. Look for a message near the address bar."],
               ["**Plan your visit** does not jump", "The two names must match: `href=\"#visit\"` in the link and `id=\"visit\"` in the heading. Only the link has a `#`."]]},

    {"slug": "alignment", "title": "Alignment", "kind": "Your first CSS", "minutes": 10, "colour": "#a8481c",
     "summary": "Meet CSS, the code that changes how a page looks, and put your headings in the centre.",
     "description": "Free HTML guide for beginners, section 6: write your first CSS rule and align headings to the centre, left or right. Explained in plain words.",
     "add": ["Your first CSS rule", "Headings in the centre of the page"],
     "lessons": [("Your First Rule", CSS + "your-first-rule"), ("Alignment and Spacing", CSS + "align-and-spacing")],
     "before": "HTML says **what** is on the page. **CSS** says **how it looks**. CSS is short for Cascading Style Sheets. In the editor it has its own tab.",
     "steps": [
         step("Press the **CSS** tab.", "Your HTML is safe. Press the **HTML** tab to see it again.", tab="css", pics=["code"], tabs=True, see="The CSS tab is open. Line 1 has a note in grey: CSS goes here."),
         step("Delete the line `/* CSS goes here */`.", "It is only a note. Anything between `/*` and `*/` is ignored.", sub=("*", ""), pics=["code"], see="The CSS code box is empty."),
         step("Type this rule for the main heading.", "CSS uses the American spelling, `center`.", sub=("", "h1 {\n  text-align: center;\n}")),
         run("The main heading is in the centre of the page. The other text is still on the left.", "h1"),
         step("Change `center` to `right`.", sub=("center", "right")),
         run("The main heading is on the right side of the page.", "h1"),
         step("Change `right` back to `center`.", sub=("right", "center")),
         step("Change `h1` to `h1, h2`. Now the rule is for both kinds of heading.", sub=("h1 {", "h1, h2 {")),
         run("The main heading and the heading What we do are in the centre.", "h2")],
     "explain": ["`h1, h2` is the **selector**. It says which elements to change. A comma means “and”.",
                 "The rule goes between `{` and `}`.",
                 "`text-align` is a **property**: the thing to change. `center` is its **value**. Put a `:` between them and a `;` at the end.",
                 "`text-align` can be `left`, `center` or `right`. Text starts on the left if you do not choose.",
                 "Keep long paragraphs on the left. They are easier to read, because every line starts in the same place."],
     "wrong": [["Nothing changes", "Check the spelling of `center`, the `:` and the `;`. Make sure that you typed in the **CSS** tab."], ["The CSS appears as text on the page", "You typed it in the **HTML** tab. Move it to the **CSS** tab."]]},

    {"slug": "colour", "title": "Colour", "kind": "Text and background colours", "minutes": 10, "colour": "#0b6570",
     "summary": "Choose colours for the page, the text, the main heading and the links.",
     "description": "Free HTML guide for beginners, section 7: change text and background colours with CSS, and learn how colour codes work. With real screenshots.",
     "add": ["A pale green background", "A dark green bar behind the main heading", "Dark green links"],
     "lessons": [("Hex Codes", CSS + "hex-codes"), ("Easy to Read", CSS + "easy-to-read")],
     "steps": [
         step("In the **CSS** tab, type a rule for the whole page under your first rule.", sub=("center;\n}", "center;\n}\nbody {\n  background-color: #f1f8e9;\n}")),
         run("The whole page has a pale green background.", "body", still=True),
         step("In the same rule, add a text colour.", sub=("#f1f8e9;\n", "#f1f8e9;\n  color: #263238;\n")),
         step("Type a rule for the main heading under the last `}`.", sub=("#263238;\n}", "#263238;\n}\nh1 {\n  background-color: #2e7d32;\n  color: white;\n}")),
         run("The main heading has white text on a dark green bar. The rest of the text is dark grey.", "h1"),
         step("At the end of the CSS, type a rule for the links.", sub=("white;\n}", "white;\n}\na {\n  color: #1b5e20;\n}")),
         run("The links are dark green instead of blue.", "a")],
     "explain": ["`color` is the colour of the text. `background-color` is the colour behind it. CSS uses the American spelling, without a `u`.",
                 "Some colours have names, such as `white`, `green` and `orange`.",
                 "`#2e7d32` is a **hex code**. It starts with `#`. The six characters after it say how much red, green and blue to mix, two for each colour.",
                 "An element can have more than one rule. Your `h1` is in two: one puts it in the centre and one colours it.",
                 "Text must be easy to read. Use dark text on a light background, or light text on a dark one. The [Accessible Colour Finder](../tools/accessible-colour-finder.html) can check your colours."],
     "wrong": [["A colour does not change", "Check that the code starts with `#` and has six characters after it."], ["Every rule after one point stops working", "A `}` is missing. Each `{` needs its own `}`."]]},

    {"slug": "margins", "view": (2, 0), "title": "Margins", "kind": "Space around things", "minutes": 15, "colour": "#7a3e9d",
     "summary": "Add and remove space, so that the page looks tidy and the photo sits in the centre.",
     "description": "Free HTML guide for beginners, section 8: control the space on your web page with CSS margins and padding, and centre a picture.",
     "add": ["Space at the sides of the page", "A heading bar that touches the top", "A photo in the centre"],
     "lessons": [("Margin and Centring", CSS + "margin"), ("Padding", CSS + "padding")],
     "steps": [
         step("In the `body` rule, add a margin.", sub=("#263238;\n", "#263238;\n  margin: 0 20px;\n")),
         step("In the rule with the dark green background, add a margin of 0.", sub=("white;\n", "white;\n  margin: 0;\n")),
         run("The dark green bar now touches the top of the page. There is a wider space at each side.", "h1"),
         step("Under that margin, add some padding.", sub=("white;\n  margin: 0;\n", "white;\n  margin: 0;\n  padding: 20px;\n")),
         run("The dark green bar is taller, because there is space around the words inside it.", "h1"),
         step("At the end, type a rule for the photo.", sub=("#1b5e20;\n}", "#1b5e20;\n}\nimg {\n  display: block;\n  margin: 20px auto;\n}")),
         run("The photo has more space above it and below it.", "img"),
         step("Drag the bar to the left to make the preview wider. Now you can see that the photo is in the centre.", "You can also click the bar and press the left arrow key.", act=[("drag", 545)], pics=["bar"], see="The editor with the bar framed. The code box is narrower and the preview is wider. The photo is in the centre, with the same space on its left and right."),
         step("At the end of the CSS, type a rule for the smaller headings.", sub=("20px auto;\n}", "20px auto;\n}\nh2 {\n  margin: 30px 0 10px;\n}")),
         run("There is more space above the heading What we do and less space below it.", "h2")],
     "explain": ["**Margin** is the space **outside** an element. **Padding** is the space **inside** it, around its content.",
                 "`px` is short for pixels.",
                 "One value, `margin: 0`, is for all four sides.",
                 "Two values, `margin: 0 20px`, are for top and bottom, then left and right.",
                 "Three values, `margin: 30px 0 10px`, are for top, then left and right, then bottom.",
                 "`auto` shares the free space equally between left and right, so the photo moves to the centre. It needs `display: block`, which gives the photo a line of its own."],
     "wrong": [["There is still a pale strip above the green bar", "Put `margin: 0;` in the rule with the dark green background, not in the `h1, h2` rule."], ["A space does not change", "Do not put a space between the number and `px`. Write `20px`, not `20 px`."]]},

    {"slug": "divs", "view": (3, 224), "title": "Divs", "kind": "Groups and layout", "minutes": 20, "colour": "#3b6b2a",
     "summary": "Put parts of the page into boxes, then line up three boxes side by side.",
     "description": "Free HTML guide for beginners, section 9: group parts of a web page with divs and classes, then make three cards side by side with CSS flexbox.",
     "add": ["A box around the whole page", "Three cards: **Grow**, **Share** and **Learn**", "A layout with the cards in a row"],
     "lessons": [("Classes", CSS + "classes"), ("A Row of Boxes", CSS + "a-row-of-boxes")],
     "before": "A **div** is a plain box. You cannot see it, but you can put other elements inside it and style them together.",
     "steps": [
         ("h2", "Put the page in a box"),
         step("Press the **HTML** tab. Under `<body>`, type the start tag of a div.", tab="html", sub=("<body>\n", '<body>\n<div class="page">\n')),
         step("Above `</body>`, type its end tag.", sub=("</body>", "</div>\n</body>")),
         step("Press the **CSS** tab. At the end, type a rule for the box.", "Do not forget the dot before `page`.", tab="css", sub=("30px 0 10px;\n}", "30px 0 10px;\n}\n.page {\n  width: 500px;\n  margin: 0 auto;\n}")),
         run("The heading bar, the photo and the text are all inside one box, 500 pixels wide.", ".page", still=True, note="If the page does not fit in your preview, drag the bar a little further to the left."),
         ("h2", "Add three cards"),
         step("Press the **HTML** tab. Above the paragraph with the link to community gardens, type a div for the row of cards.", tab="html", sub=("plant and share.</p>\n", 'plant and share.</p>\n<div class="cards">\n</div>\n')),
         step("Inside it, type the first card.", "The spaces at the start of a line are only there to make the code easier to read.", sub=('<div class="cards">\n', '<div class="cards">\n' + CARD.format("Grow", "Plant seeds and watch them grow."))),
         step("Under the first card, type the second one.", sub=("watch them grow.</p>\n  </div>\n", "watch them grow.</p>\n  </div>\n" + CARD.format("Share", "Take home fresh vegetables."))),
         step("Under the second card, type the third one.", sub=("fresh vegetables.</p>\n  </div>\n", "fresh vegetables.</p>\n  </div>\n" + CARD.format("Learn", "Get tips from our gardeners."))),
         run("Three headings, Grow, Share and Learn, one under the other, each with a short text.", ".cards"),
         ("h2", "Make the cards look like cards"),
         step("Press the **CSS** tab. At the end, type a rule for the cards.", tab="css", sub=("0 auto;\n}", "0 auto;\n}\n.card {\n  background-color: white;\n  padding: 15px;\n}")),
         run("The three cards now have a white background.", ".cards"),
         step("At the end of the CSS, type a rule for the row.", sub=("15px;\n}", "15px;\n}\n.cards {\n  display: flex;\n  gap: 20px;\n}")),
         run("The three cards are side by side, with a space between them.", ".cards"),
         step("In the `.card` rule, add a line to make the cards equal.", sub=("15px;\n", "15px;\n  flex: 1;\n")),
         run("The three cards have the same width and fill the row.", ".cards")],
     "explain": ["`<div>` groups elements. Everything between `<div>` and `</div>` is in the same box.",
                 "`class` gives elements a name for CSS. You can use the same class many times. All three cards have `class=\"card\"`.",
                 "In CSS, a class starts with a **dot**: `.card`.",
                 "`width: 500px` sets how wide the box is. `margin: 0 auto` puts it in the centre.",
                 "`display: flex` puts the boxes inside an element in a row. `gap` is the space between them.",
                 "`flex: 1` gives each card an equal share of the row."],
     "wrong": [["The cards do not change", "Check the dots. The CSS needs `.card` and the HTML needs `class=\"card\"` without a dot."], ["`.card` and `.cards` are mixed up", "`.cards` is the row. `.card` is one box inside it."], ["The cards are not in a row", "Count your `</div>` tags. Each `<div>` needs one."]]},

    {"slug": "metadata", "view": (3, 0), "title": "Metadata", "kind": "Information for browsers", "minutes": 10, "colour": "#4a4aa8",
     "summary": "Add three lines that visitors never see, but that browsers, phones and search engines use.",
     "description": "Free HTML guide for beginners, section 10: add charset, description and viewport meta tags to the head of your web page, and learn what they do.",
     "add": ["The character set", "A description for search engines", "A setting for phone screens"],
     "lessons": None,
     "before": "**Metadata** is information about the page. It goes in the `<head>`.",
     "steps": [
         step("Press the **HTML** tab. Under `<head>`, type the character set.", tab="html", sub=("<head>\n", '<head>\n<meta charset="utf-8">\n')),
         step("Under it, type a description of the page.", sub=('"utf-8">\n', '"utf-8">\n<meta name="description" content="A friendly community garden, open to everyone on Saturdays.">\n')),
         step("Under that, type the viewport line.", "Type this one with care. It makes your page work on phones.", sub=('Saturdays.">\n', 'Saturdays.">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n')),
         run("The page looks the same as before, with the heading bar and the photo.", None, note="Nothing looks different, and that is correct. Metadata works behind the scenes.")],
     "explain": ["`<meta>` holds one piece of information. Like `<img>`, it has no end tag.",
                 "`charset=\"utf-8\"` tells the browser which set of characters to use. UTF-8 has the letters of nearly every language, and emoji too. Put it first.",
                 "`description` is a short summary. Search engines often show it under the title of your page.",
                 "`viewport` tells a phone to use its real screen width. Without this line, a phone pretends to be a wide screen and makes everything tiny."],
     "wrong": [["You see some of the text at the top of the page", "A `>` or a quotation mark is missing. Each line needs a `\"` before and after each value."], ["You are not sure about the place", "All three lines go between `<head>` and `</head>`, above the title."]]},

    {"slug": "responsive-design", "view": (-7, 364), "title": "Responsive design", "kind": "One page for every screen", "minutes": 15, "colour": "#a8481c",
     "summary": "Make the page change its shape, so that it is easy to use on a phone, a tablet and a computer.",
     "description": "Free HTML guide for beginners, section 11: make your website responsive with flexible widths, scalable images and a simple media query.",
     "add": ["A page width that can shrink", "A photo that fits every screen", "Cards that stack on a phone"],
     "lessons": [("Width and Height", CSS + "width-and-height"), ("A Row of Boxes", CSS + "a-row-of-boxes")],
     "before": "People will visit your website on many kinds of screen. A **responsive** page changes to fit each one.",
     "steps": [
         ("h2", "Find the problem"),
         step("Drag the bar to the right until the preview is as narrow as a phone.", "The page does not fit. You have to scroll sideways to see the rest. Phone users do not like that.", act=[("drag", 375)], pics=["preview"], frame=None, see="The preview is as narrow as a phone. The heading and the photo are cut off on the right."),
         ("h2", "Make the width flexible"),
         step("Press the **CSS** tab. In the `.page` rule, change `width: 500px;` to `max-width: 800px;`", tab="css", sub=("width: 500px;", "max-width: 800px;")),
         run("The heading bar now fits the narrow preview. The photo is still too wide and sticks out on the right.", "img"),
         ("h2", "Make the photo flexible"),
         step("In the `img` rule, add two lines.", sub=("20px auto;\n", "20px auto;\n  width: 100%;\n  height: auto;\n")),
         run("The whole photo fits inside the narrow page.", "img"),
         ("h2", "Stack the cards on small screens"),
         run("The three cards are squeezed into narrow columns.", ".cards", text="Scroll down in the preview and look at the cards.", note="Three cards in a row are too narrow on a phone.", norun=True),
         step("At the end of your CSS, type this media query.", "It has two `{` and two `}`. Check that you close both.", sub=("gap: 20px;\n}", "gap: 20px;\n}\n@media (max-width: 600px) {\n  .cards {\n    flex-direction: column;\n  }\n}")),
         run("The three cards are now one under the other, and each one is as wide as the page.", ".cards"),
         step("Drag the bar to the left to make the preview wide again.", "The cards go back into a row as soon as the page is wider than 600 pixels. On a small screen, hold `Ctrl` and press `-` (`Cmd` and `-` on a Mac) to zoom out and get more room. Press `Ctrl` and `0` to go back.", act=[("drag", 640)], pics=["preview"], frame=".cards", see="The preview is wide again and the three cards are side by side.")],
     "explain": ["`max-width: 800px` means “never wider than 800 pixels”. On a smaller screen the page shrinks to fit. A plain `width` cannot do that.",
                 "`width: 100%` makes the photo as wide as the box that it is in. `height: auto` keeps its shape. This CSS is used instead of the `width=\"400\"` in your HTML.",
                 "`@media (max-width: 600px)` is a **media query**. It is a test. The rules inside it work only when the page is 600 pixels wide or less.",
                 "`flex-direction: column` puts the cards one under the other instead of in a row."],
     "wrong": [["The cards never stack", "The media query must be at the very end of the CSS. Check that it closes with two `}`."], ["The cards are always stacked", "Your preview is 600 pixels wide or less. Drag the bar further to the left, press **Full screen**, or zoom out with `Ctrl` and `-`."], ["The page is still cut off", "Check that `.page` has `max-width`, and that you deleted `width: 500px;`."]]},

    {"slug": "final-website", "view": (3, 0), "title": "Your final website", "kind": "Check it and keep it", "minutes": 15, "colour": "#0b6570",
     "summary": "Compare your code with the complete website, test it at three screen sizes and save it.",
     "description": "Free HTML guide for beginners, section 12: the complete HTML and CSS code of a responsive website, checked at phone, tablet and desktop widths.",
     "add": ["Nothing new. You check your code, test the page and save it"],
     "lessons": None, "final": True,
     "steps": [
         step("Press **Full screen**.", "There is more room, and the page in the preview looks bigger. On a phone or tablet, skip to step 6.", act=[("full", 1440, 900)], pics=["fullbar"], see="The editor fills the screen. The Full screen button now says Exit full screen."),
         step("Press **Run**. Then drag the bar to the right for the **phone** size.", "The cards are one under the other. Scroll down to check the whole page. Then scroll back up and click **Plan your visit** to test your jump link.", act=[("run",), ("size", 375, 1440, 1600)], pics=["phone"], see="The finished site in a preview 375 pixels wide, like a phone. The heading bar, photo and text fill the width, and the cards are one under the other."),
         step("Drag the bar to the left for the **tablet** size.", "The cards are in a row and the photo fills the page. On a small screen, hold `Ctrl` and press `-` (`Cmd` and `-` on a Mac) to zoom out and get more room. Press `Ctrl` and `0` to go back.", act=[("size", 768, 1440, 1200)], pics=["device"], see="The finished site in a preview 768 pixels wide, like a tablet. The photo is wide and the three cards are in a row."),
         step("Drag the bar as far to the left as it goes for the **desktop** size.", "The page stops at 800 pixels and stays in the centre. Zoom out again if you need more room.", act=[("size", 926, 1920, 1440)], pics=["device"], see="The finished site in a wide preview, like a desktop screen. The page is in the centre, with pale green space on both sides."),
         step("Press **Exit full screen**.", act=[("exit",)], pics=["exit"], see="The buttons above the code box. The Full screen button has its first name again."),
         step("Press **Download ZIP** to save the finished website.", act=[("zip",)], pics=["saved"], see="The buttons above the code box with Download ZIP framed. The message says: Your ZIP file is ready: my-web-page.zip.")],
     "explain": None, "wrong": None},
]

def make_site(root, folder, code, photos):
    """Writes the finished website to files/guides/<folder>/, the page that the guide links to: the files that Download ZIP writes, plus noindex
    so that search engines do not list this sample page."""
    out = root / "files/guides" / folder
    out.mkdir(parents=True, exist_ok=True)
    page = code["html"].replace("</head>", '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="style.css">\n</head>')
    if "js" in code:
        page = page.replace("</body>", '<script src="script.js"></script>\n</body>')
        (out / "script.js").write_text(code["js"] + "\n", encoding="utf-8")
    (out / "index.html").write_text(page + "\n", encoding="utf-8")
    (out / "style.css").write_text(code["css"] + "\n", encoding="utf-8")
    for photo in photos:
        (out / photo.name).write_bytes(photo.read_bytes())


def site(root):
    make_site(root, GUIDE["demo"], states(), [root / "images/guides/build-your-first-website/garden.jpg"])


def changed(before, after):
    """Numbers of the lines in after that are new or different."""
    if not after:
        return []
    diff = difflib.SequenceMatcher(None, before.split("\n"), after.split("\n"), autojunk=False).get_opcodes()
    return [j + 1 for tag, _, _, j1, j2 in diff if tag in ("replace", "insert") for j in range(j1, j2)]


def states(sections=None, blank=None):
    """Plays every step on the code. Adds to each step: n (its number), lang (the open box), new (its new lines), since (the lines that are new since the
    last Run) and code (both boxes after it); and to each section its final code (after) and its new lines. Stops if a change does not fit."""
    code, lang, ran = dict(blank or BLANK), "html", dict(blank or BLANK)
    for s in sections or SECTIONS:
        n, first = 0, dict(code)
        for st in s["steps"]:
            if isinstance(st, tuple):
                continue
            n += 1
            lang = st.get("tab", lang)
            st.update(n=n, lang=lang, before=code[lang])
            if "sub" in st:
                old, new = st["sub"]
                if old == "$":                # add at the end
                    code[lang] += new
                elif old in ("*", ""):        # "*": select all and delete. "": type in the empty box
                    assert old or not code[lang], (s["slug"], n)
                    code[lang] = new
                else:
                    assert code[lang].count(old) == 1, (s["slug"], n, code[lang].count(old), old)
                    code[lang] = code[lang].replace(old, new)
                st["new"] = changed(st["before"], code[lang])
            st["since"] = changed(ran[lang], code[lang])
            st["code"] = dict(code)
            if st.get("run"):
                ran = dict(code)
        s["after"], s["new"] = dict(code), {k: changed(first[k], code[k]) for k in code if first[k] != code[k]}
    return code


if __name__ == "__main__":
    final = states()
    print(final["html"], "\n\n" + final["css"])
    print(sum(1 for s in SECTIONS for x in s["steps"] if not isinstance(x, tuple)), "steps")
