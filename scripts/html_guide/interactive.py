"""The words and the code changes of the guide "Make Your Website Interactive". It carries on from the finished page of sections.py (Build Your First
Website), so a change to that page changes the start of this guide too. See sections.py for what each step() can hold. New here:
  sub=("$", new)   adds new at the end of the open code box
  then=[...]       things to do in the preview after Run, before the picture: ("tap", selector), ("write", selector, text), ("key", key)
  act + pics=["page"]   the same things without Run, then a picture of the preview
  error=True       this Run must give an error message, and the picture shows it      plain=True    a step with no picture
  after=[("middle",)]   puts the bar back in the middle when the picture is done"""

import pathlib
import zipfile

import sections as base
from sections import run, step

TOOL = "../tools/html-css-js-editor.html"
JS, HTML2 = "../js-course/", "../html-course-2/"
STARTER = "../files/guides/garden-starter.zip"
FIRST = "build-your-first-website.html"
PHOTOS = ["harvest.jpg", "strawberries.jpg", "sunflower.jpg"]
NOW = (2027, 1, 13, 10, 15, 20)          # the pictures are taken "on" Wednesday 13 January 2027, so the dates in the words match them
BLANK = {**base.states(), "js": "// JavaScript goes here"}
COPY_NOTE = (f"**To use our code:** Press **Copy** above a box. In the [editor]({TOOL}), open the same tab, select all the old code with `Ctrl` and `A`, and paste with `Ctrl` and `V` (`Cmd` on a Mac). This replaces your own code, so press **Download ZIP** first if you want to keep it. "
             f"The photos are not in the code. They are in [garden-starter.zip]({STARTER}): open it first with **Open ZIP**, then paste the code.")

GUIDE = {
    "demo": "garden-site-interactive",          # the finished website: files/guides/<demo>/, linked from the first and last page
    "id": "make-your-website-interactive", "title": "Make Your Website Interactive", "pdf": "Make_Your_Website_Interactive.pdf",
    "doc_title": "Make Your Website Interactive: a step-by-step JavaScript guide", "cover": "Add a menu, a photo gallery, a search box and more with JavaScript, one step at a time",
    "for": "For anyone who knows a little HTML and CSS", "page_title": "Free JavaScript Guide", "category": "web-design", "menu_blurb": "JavaScript for real web pages",
    "level": "Intermediate", "cover_alt": "The HTML, CSS and JavaScript Editor with the garden website in its preview.",
    "image": "photo-gallery-finished.webp", "image_alt": "A web page with the heading Photos above a photo of a harvest basket, with Previous and Next buttons.",
    "intro": "Take a finished web page and bring it to life with JavaScript. You add a button, a phone menu, a photo gallery, a search box, a countdown and a form, one small step at a time.",
    "summary": "Use JavaScript to add a phone menu, a photo gallery, a search box, a countdown and a form to a website. The code is explained in plain words, with real screenshots. Read it online or download the PDF.",
    "related": f"New to HTML? Start with the beginner guide, [Build Your First Website]({FIRST}). Want to practise more? Our free course [JavaScript Basic]({JS}index.html) explains each idea slowly. Ready to build? Open the [HTML, CSS and JavaScript Editor]({TOOL}).",
    "contents_note": "You build one website all the way through, so work in order. Each section adds to the page from the section before.",
    "terms": "You may print it and share it with your students or family. Please do not sell it or publish it as your own work.",
    "edition": "First edition, January 2027",
}

START = [
    ("p", "**HTML** says what is on a page and **CSS** says how it looks. **JavaScript** makes the page **do** things: open a menu, change a photo or answer a question. "
          f"In this guide you add JavaScript to the website of a community garden, the page from [Build Your First Website]({FIRST}). You do not need to have made it yourself. We give you the finished page to start from."),
    ("p", "You should know what a tag and a CSS rule are. You do not need to know any JavaScript."),
    ("wide", "tool-parts", "The HTML, CSS and JavaScript Editor with seven numbered parts: the Run button, the tabs, the code box, the preview, the bar between them, the ZIP buttons and the Full screen button."),
    ("labels", ["**Run**: press it to see your page and start your JavaScript", "**Tabs**: HTML, CSS and JavaScript have their own boxes. Each step says which one to use", "**Code box**: type your code here. Each line has a number",
                "**Preview**: your web page appears here. You can click and type in it", "**Bar**: drag it left or right to change the width of the preview. It appears on wide screens only", "**Open ZIP** and **Download ZIP**: open a saved website, and save your own", "**Full screen**: more room to work, on a computer"]),
    ("h2", "How to use this guide"),
    ("ul", [f"Open the [editor]({TOOL}) on a laptop or desktop computer if you can. A tablet works too. On a phone, the preview is under the code and there is no bar, so skip the steps that use it.",
            "Do one numbered step at a time. Type the **highlighted** lines. The other lines are there to show you the right place.",
            "An orange frame in a picture shows what to press, what you typed or what changed.",
            "JavaScript is strict. `moreButton` and `morebutton` are two different names. Copy every capital letter, bracket and quotation mark.",
            "A line that starts with `//` is a **comment**. The computer ignores it. It tells people what the code is for.",
            "If you make a mistake, a red message appears under the preview. It tells you which line to check. Section 9 shows you how to read it.",
            "Our pictures use larger text. Press **A+** to make yours larger too."]),
    ("tip", "**Keep your work.** The editor remembers your code in this browser, but it forgets your photos when you close or reload the page. Press **Download ZIP** at the end of each visit. Next time, press **Open ZIP** and choose that file."),
]

MORE = '<p id="more-text" hidden>We started in 2015 with one raised bed. Now we have twelve beds, a shed and a small pond.</p>\n'
FIG = '  <figure{}>\n    <img src="{}" alt="{}">\n    <figcaption>{}</figcaption>\n  </figure>\n'
ALT = ["A wooden basket of tomatoes, onions and other vegetables", "A red strawberry and two green ones on a plant", "A bee flying to an orange sunflower"]
PLANTS = ["Beans: bed 1", "Carrots: bed 2", "Courgettes: bed 3", "Garlic: bed 2", "Lettuce: bed 4", "Onions: bed 2", "Strawberries: bed 5", "Tomatoes: bed 1"]
OPEN_LINE = "We are open on Saturdays from 9 am to 1 pm. Entry is free.</p>\n"

SECTIONS = [
    {"slug": "first-javascript", "title": "Your first JavaScript", "kind": "One line of code", "minutes": 15, "colour": "#0b6570",
     "summary": "Open the garden website, change its heading with one line of JavaScript, and add a year that is always right.",
     "description": "Free JavaScript guide, section 1: open a finished web page, write your first line of JavaScript and change the page with querySelector and textContent.",
     "add": ["Your first line of JavaScript", "A footer that always shows the current year"],
     "lessons": [("Finding an Element", JS + "finding-an-element"), ("Changing Text", JS + "changing-text")],
     "view": (0, "h2:nth-of-type(2)"),
     "steps": [
         ("h2", "Open the website"),
         step(f"Save [garden-starter.zip]({STARTER}) on your computer. Do not unzip it.", f"It holds the finished garden page and all the photos that you need. If you want to use the page that you made in the first guide, open your own ZIP in step 2. Then add the three photos from our ZIP with **Choose files**.", plain=True),
         step(f"Open the [HTML, CSS and JavaScript Editor]({TOOL}). Press **Open ZIP** and choose `garden-starter.zip`.", "If the editor asks, press **Yes, open the ZIP**. This replaces any code that is in the editor now.", act=[("open",)], pics=["opened"], see="The buttons above the code box with Open ZIP framed. The message says: Opened garden-starter.zip: 1 page and 4 pictures."),
         run("The garden website: a dark green heading bar, Green Corner Garden, above a photo of raised beds.", None),
         ("h2", "Write one line"),
         step("Press the **JavaScript** tab.", "Your HTML and CSS are safe in their own tabs.", tab="js", pics=["code"], tabs=True, see="The JavaScript tab is open. Line 1 has a note in grey: JavaScript goes here."),
         step("Delete the line `// JavaScript goes here`.", sub=("*", ""), pics=["code"], see="The JavaScript code box is empty."),
         step("Type this line.", sub=("", 'document.querySelector("h1").textContent = "Hello from JavaScript!";')),
         run("The heading in the dark green bar now says Hello from JavaScript!", "h1"),
         step("Press the **HTML** tab and find the `<h1>` line.", "It still says Green Corner Garden. JavaScript changed the page in the browser. It did not change your HTML.", tab="html", pics=["code"], lines=[11], see="The HTML code box. The h1 line is framed. It still says Green Corner Garden."),
         ("h2", "Make something useful"),
         step("Above the last `</div>`, type a footer.", "`&copy;` shows the sign ©. The `<span>` is empty. JavaScript will fill it.", sub=("Find us on the map</a></p>\n", 'Find us on the map</a></p>\n<footer>&copy; <span id="year"></span> Green Corner Garden</footer>\n')),
         step("Press the **CSS** tab. At the end, type a rule for the footer.", tab="css", sub=("$", "\nfooter {\n  text-align: center;\n  padding: 20px;\n}")),
         step("Press the **JavaScript** tab. Select all the code and delete it.", "Press `Ctrl` and `A` together (`Cmd` and `A` on a Mac), then press `Delete`. The heading goes back to normal.", tab="js", sub=("*", ""), pics=["code"], see="The JavaScript code box is empty again."),
         step("Type these two lines.", sub=("", '// Year in the footer\ndocument.querySelector("#year").textContent = new Date().getFullYear();')),
         run("The footer at the bottom of the page: © 2027 Green Corner Garden.", "footer", text="Press **Run** and scroll down to the footer.", note="You see the current year. In January it changes by itself.")],
     "explain": ["`document` is the web page. `querySelector` finds the first element that matches, in the same way as a CSS selector.",
                 "`\"h1\"` finds the first `<h1>`. `\"#year\"` finds the element with `id=\"year\"`. In CSS and JavaScript, `#` means **id**.",
                 "An **id** is a name for one element. Use each id only once on a page.",
                 "`textContent` is the text inside the element. The `=` puts new text in it.",
                 "Words go inside quotation marks. Each instruction ends with a `;`.",
                 "`new Date()` is the date and time on the visitor's computer. `getFullYear()` takes the year from it."],
     "wrong": [["Nothing changes", "Press **Run** after each change. Check the capital `S` in `querySelector` and the capital `C` in `textContent`."],
               ["A red message says that it cannot set properties of null", "**Null** means “nothing found”. Check that the `id` in the HTML and the name after `#` are the same."], ["The photos are missing", "The editor forgets photos when you reload the page. Open your ZIP again."]]},

    {"slug": "show-and-hide", "title": "Show and hide", "kind": "A Read more button", "minutes": 15, "colour": "#7a3e9d",
     "summary": "Hide some text behind a button, and let visitors open and close it.",
     "description": "Free JavaScript guide, section 2: make a Read more button that shows and hides text with addEventListener, the hidden attribute and if and else.",
     "add": ["A **Read more** button", "Text that opens and closes"],
     "lessons": [("Listening for Clicks", JS + "listening-for-clicks"), ("if ... else", JS + "if-else")],
     "view": (0, "#more-button"), "finish": [("tap", "#more-button")],
     "before": "An **event** is something that happens on the page, such as a click. Your code can wait for an event and then do something.",
     "steps": [
         ("h2", "Make the button"),
         step("Press the **HTML** tab. Under the line that starts with `<p>Welcome!`, type a button.", tab="html", sub=("vegetables together.</p>\n", 'vegetables together.</p>\n<button type="button" id="more-button">Read more</button>\n')),
         step("Under the button, type a paragraph with the word `hidden` in its start tag.", sub=("Read more</button>\n", "Read more</button>\n" + MORE)),
         step("Press the **CSS** tab. At the end, type a rule for all the buttons.", tab="css", sub=("$", "\nbutton {\n  background-color: #2e7d32;\n  color: white;\n  border: none;\n  border-radius: 6px;\n  padding: 12px 20px;\n  font-size: 16px;\n  cursor: pointer;\n}")),
         run("A green button, Read more, under the welcome text. The new paragraph is not on the page.", "#more-button", note="The button does nothing yet. The new paragraph is hidden."),
         ("h2", "Make it work"),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type these three lines.", tab="js", sub=("$", '\n\n// Read more button\nconst moreButton = document.querySelector("#more-button");\nconst moreText = document.querySelector("#more-text");')),
         step("Under them, type the code for a click.", sub=("$", '\nmoreButton.addEventListener("click", function () {\n  moreText.hidden = false;\n});')),
         run("The hidden paragraph has appeared under the button. It starts: We started in 2015 with one raised bed.", "#more-text", text="Press **Run**. Then click **Read more** in the preview.", note="Click it again. The text stays, because your code can only show it.", then=[("tap", "#more-button")]),
         step("Change `false` to `!moreText.hidden`.", "The `!` means **not**. Now each click changes hidden to not hidden, and back again.", sub=("moreText.hidden = false;", "moreText.hidden = !moreText.hidden;")),
         run("The paragraph is hidden again. Only the Read more button is there.", "#more-button", text="Press **Run**. Click the button twice. The text opens and closes.", then=[("tap", "#more-button"), ("tap", "#more-button")]),
         ("h2", "Change the words on the button"),
         step("Inside the function, under the line that you just changed, type an `if` and an `else`.", sub=("!moreText.hidden;\n", '!moreText.hidden;\n  if (moreText.hidden) {\n    moreButton.textContent = "Read more";\n  } else {\n    moreButton.textContent = "Show less";\n  }\n')),
         run("The text is open and the button now says Show less.", "#more-button", text="Press **Run** and click the button.", then=[("tap", "#more-button")])],
     "explain": ["`const` gives a name to something, so that you can use it again. Here, `moreButton` is the button and `moreText` is the paragraph.",
                 "`addEventListener(\"click\", …)` waits for a click. It works for a mouse, a finger and the `Enter` key.",
                 "A **function** is a set of instructions. The browser runs the lines between `{` and `}` each time someone clicks.",
                 "`hidden` can be `true` or `false`. A hidden element takes no space on the page, and screen readers skip it.",
                 "`if` asks a question. If the answer is yes, the first part runs. If not, the part after `else` runs."],
     "wrong": [["The button does nothing", "Look for a red message under the preview. Check that `more-button` and `more-text` are spelled the same in the HTML and the JavaScript."],
               ["A red message says “Unexpected end of input”", "A bracket is missing. The click code ends with `});` and each `{` needs its own `}`."],
               ["A name “has already been declared”", "You typed the same `const` line twice. Delete one of them."]]},

    {"slug": "phone-menu", "title": "A phone menu", "kind": "A menu that opens and closes", "minutes": 20, "colour": "#a8481c",
     "summary": "Add a menu that jumps to each part of the page, and fold it behind a button on small screens.",
     "description": "Free JavaScript guide, section 3: build a responsive phone menu that opens and closes with a button, using classList.toggle and aria-expanded.",
     "add": ["A menu with links to parts of the page", "A **Menu** button on small screens"],
     "lessons": [("Switching Classes", JS + "switching-classes"), ("Listening for Clicks", JS + "listening-for-clicks")],
     "view": (0, 0), "finish": [("tap", "#menu-button")],
     "steps": [
         ("h2", "Make the menu"),
         step("Press the **HTML** tab. Give the heading **What we do** an id.", "A link can jump to a heading that has an id. **Visit us** already has one, `id=\"visit\"`. The link **Plan your visit** uses it.", tab="html", sub=("<h2>What we do</h2>", '<h2 id="what">What we do</h2>')),
         step("Under the `<h1>` line, type a menu with two jump links.", "You will add more links in the next sections.", sub=("Green Corner Garden</h1>\n", 'Green Corner Garden</h1>\n<nav id="menu">\n  <a href="#what">What we do</a>\n  <a href="#visit">Visit us</a>\n</nav>\n')),
         step("Press the **CSS** tab. At the end, type a rule for the menu.", tab="css", sub=("$", "\n#menu {\n  display: flex;\n  justify-content: center;\n  gap: 20px;\n  padding: 15px;\n  background-color: #c8e6c9;\n}")),
         run("A pale green menu under the heading bar with two links, What we do and Visit us.", "#menu"),
         step("In the preview, click **Visit us**.", "The page jumps to that heading.", act=[("tap", "#menu a[href='#visit']")], pics=["page"], look="#visit", still=True, see="The page has moved down to the heading Visit us."),
         ("h2", "Fold it away on small screens"),
         step("Press the **HTML** tab. Above the `<nav>` line, type a button.", tab="html", sub=('<nav id="menu">\n', '<button type="button" id="menu-button" aria-expanded="false">Menu</button>\n<nav id="menu">\n')),
         step("Press the **CSS** tab. At the end, type a rule that hides the button on wide screens.", tab="css", sub=("$", "\n#menu-button {\n  display: none;\n}")),
         step("Under it, type the rules for small screens.", "Your CSS now has two media queries. That is fine.", sub=("$", "\n@media (max-width: 600px) {\n  #menu-button {\n    display: block;\n    width: 100%;\n    margin-top: 10px;\n  }\n  #menu {\n    display: none;\n    flex-direction: column;\n  }\n  #menu.open {\n    display: flex;\n  }\n}")),
         run("A wide green Menu button under the heading bar. The links are not on the page.", "#menu-button", note="If you still see the links, your preview is wider than 600 pixels. Drag the bar to the right."),
         ("h2", "Open and close it"),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type this code.", tab="js", sub=("$", '\n\n// Phone menu\nconst menuButton = document.querySelector("#menu-button");\nconst menu = document.querySelector("#menu");\nmenuButton.addEventListener("click", function () {\n  const isOpen = menu.classList.toggle("open");\n  menuButton.setAttribute("aria-expanded", isOpen);\n});')),
         run("The menu is open under the Menu button. Its links are one under the other.", "#menu", text="Press **Run** and click **Menu**.", then=[("tap", "#menu-button")]),
         step("At the end, type code that closes the menu when someone clicks a link.", sub=("$", '\nmenu.addEventListener("click", function () {\n  menu.classList.remove("open");\n  menuButton.setAttribute("aria-expanded", false);\n});')),
         run("The page is at the heading Visit us.", "#visit", text="Press **Run**. Click **Menu**, then **Visit us**. Scroll back up: the menu is closed.", still=True, then=[("tap", "#menu-button"), ("tap", "#menu a[href='#visit']")]),
         step("Drag the bar to the left to make the preview wide.", "The button goes away and the links are in a row. To put the bar back in the middle, double-click it.", act=[("drag", 640)], pics=["preview"], frame="#menu", after=[("middle",)], see="The preview is wide. The links What we do and Visit us are side by side in the menu, and there is no Menu button.")],
     "explain": ["`href=\"#visit\"` is a **jump link**. It goes to the element with `id=\"visit\"` on the same page. The menu and **Plan your visit** both use this id. An id belongs to one element, but many links can go to it.",
                 "`#menu.open` in the CSS means: the menu, when it also has the class `open`. Your JavaScript adds and removes that class. The CSS does the rest.",
                 "`classList.toggle(\"open\")` adds the class if it is not there, and removes it if it is. It also answers `true` or `false`, so your code knows if the menu is open.",
                 "`aria-expanded` tells screen readers if the menu is open. People who cannot see the page hear “Menu, collapsed” or “Menu, expanded”."],
     "wrong": [["The menu never opens", "Check the word `open`. It must be the same in the CSS and the JavaScript. In the CSS there is no space in `#menu.open`."],
               ["The Menu button is always there", "The `#menu-button` rule with `display: none;` must be above the media query."], ["A link does not jump", "The word after `#` must match the `id` of a heading. Check that the headings have `id=\"what\"` and `id=\"visit\"`."]]},

    {"slug": "photo-gallery", "title": "A photo gallery", "kind": "Next and previous buttons", "minutes": 25, "colour": "#3b6b2a",
     "summary": "Show one photo at a time, with buttons that go forwards, backwards and round again.",
     "description": "Free JavaScript guide, section 4: build an image gallery with next and previous buttons, a photo counter and a loop back to the first picture.",
     "add": ["Three photos in one place", "**Previous** and **Next** buttons", "A counter, such as “Photo 2 of 3”"],
     "lessons": [("What an Array Is", JS + "what-is-an-array"), ("Parameters", JS + "parameters")],
     "view": (0, "#photos", 135),
     "steps": [
         ("h2", "Put the photos on the page"),
         step("Press the **HTML** tab. Add a link to the menu, above the link to **Visit us**.", tab="html", sub=('  <a href="#visit">', '  <a href="#photos">Photos</a>\n  <a href="#visit">')),
         step("Above the heading **Visit us**, type a new heading and a gallery with one photo.", sub=('<h2 id="visit">', '<h2 id="photos">Photos</h2>\n<div id="gallery">\n' + FIG.format("", PHOTOS[0], ALT[0], "Our harvest in August") + '</div>\n<h2 id="visit">')),
         step("Under the first `</figure>`, type two more photos.", "These two have `hidden` in the start tag. Only the first photo is on the page at the start.", sub=("  </figure>\n</div>", "  </figure>\n" + FIG.format(" hidden", PHOTOS[1], ALT[1], "Strawberries in June") + FIG.format(" hidden", PHOTOS[2], ALT[2], "A visitor in July") + "</div>")),
         step("Under the `</div>` of the gallery, type the buttons and the counter.", sub=('  </figure>\n</div>\n', '  </figure>\n</div>\n<div class="gallery-buttons">\n  <button type="button" id="previous">Previous</button>\n  <span id="photo-number" aria-live="polite">Photo 1 of 3</span>\n  <button type="button" id="next">Next</button>\n</div>\n')),
         step("Press the **CSS** tab. At the end, type two rules.", tab="css", sub=("$", "\nfigure {\n  margin: 0;\n  text-align: center;\n}\n.gallery-buttons {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n  gap: 15px;\n  margin: 15px 0;\n}")),
         run("The harvest photo with its caption. Under it are a Previous button, the words Photo 1 of 3 and a Next button.", ".gallery-buttons", text="Press **Run** and scroll down to **Photos**.", note="The buttons do nothing yet."),
         ("h2", "Make the buttons work"),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type these lines.", tab="js", sub=("$", '\n\n// Photo gallery\nconst photos = document.querySelectorAll("#gallery figure");\nconst photoNumber = document.querySelector("#photo-number");\nlet current = 0;')),
         step("Under them, type a function that changes the photo.", sub=("$", '\nfunction showPhoto(number) {\n  photos[current].hidden = true;\n  current = number;\n  photos[current].hidden = false;\n  photoNumber.textContent = "Photo " + (current + 1) + " of " + photos.length;\n}')),
         step("Under the function, type the code for the two buttons.", sub=("$", '\ndocument.querySelector("#next").addEventListener("click", function () {\n  showPhoto(current + 1);\n});\ndocument.querySelector("#previous").addEventListener("click", function () {\n  showPhoto(current - 1);\n});')),
         run("The second photo, a strawberry. The counter says Photo 2 of 3.", ".gallery-buttons", text="Press **Run** and click **Next**.", then=[("tap", "#next")]),
         ("h2", "Fix the ends"),
         step("Click **Next** two more times.", "The photo disappears and a red message comes up. There is no fourth photo, so your code stops.", act=[("tap", "#next"), ("tap", "#next")], pics=["error"], see="The counter still says Photo 3 of 3. A red message under the preview says: JavaScript error on line 35: Uncaught TypeError: Cannot set properties of undefined (setting 'hidden')."),
         step("At the start of the function, type two tests.", sub=("function showPhoto(number) {\n", "function showPhoto(number) {\n  if (number === photos.length) {\n    number = 0;\n  }\n  if (number < 0) {\n    number = photos.length - 1;\n  }\n")),
         run("The first photo is back. The counter says Photo 1 of 3.", ".gallery-buttons", text="Press **Run**. Click **Next** three times.", note="After the last photo comes the first one. Try **Previous** too: it goes from the first photo to the last.", then=[("tap", "#next"), ("tap", "#next"), ("tap", "#next")])],
     "explain": ["`querySelectorAll` finds **all** the elements that match and puts them in a list.",
                 "The computer counts from 0. `photos[0]` is the first photo, `photos[1]` is the second and `photos[2]` is the third. That is why the counter shows `current + 1`.",
                 "`photos.length` is how many photos there are. If you add a fourth photo to the HTML, the JavaScript still works.",
                 "`let` is like `const`, but the value can change. `current` changes with every click.",
                 "`number` is a **parameter**: information that you give to a function. `showPhoto(2)` shows the third photo.",
                 "`===` asks “are these the same?”. One `=` puts a value into a name.",
                 "`+` joins pieces of text together. `aria-live=\"polite\"` asks screen readers to read the counter aloud when it changes."],
     "wrong": [["You see all three photos", "Two of the `<figure>` tags need the word `hidden`."], ["A warning says that no picture has that name", "Open the starter ZIP again, or add the photos with **Choose files**. Check the file names."],
               ["The counter says “Photo 01 of 3”", "Put brackets round `(current + 1)`. Without them, JavaScript joins the numbers as text."]]},

    {"slug": "plant-finder", "title": "A plant finder", "kind": "Search while you type", "minutes": 25, "colour": "#4a4aa8",
     "summary": "Add a list of plants and a search box that makes the list shorter with every letter.",
     "description": "Free JavaScript guide, section 5: build a live search box that filters a list while you type, ignores capital letters and counts the results.",
     "add": ["A list that shows where each plant grows", "A search box that works while you type", "A message with the number of results"],
     "lessons": [("Reading an Input Box", JS + "reading-an-input-box"), ("Looping Through an Array", JS + "looping-through-an-array")],
     "view": (0, "#plants"), "finish": [("write", "#search", "bed 2")],
     "steps": [
         ("h2", "Make the list"),
         step("Press the **HTML** tab. Add a link to the menu, above the link to **Visit us**.", tab="html", sub=('  <a href="#visit">', '  <a href="#plants">Plants</a>\n  <a href="#visit">')),
         step("Above the heading **Visit us**, type a heading, a search box and an empty paragraph.", sub=('<h2 id="visit">', '<h2 id="plants">Plant finder</h2>\n<label for="search">Type the name of a plant</label>\n<input type="text" id="search">\n<p id="result" aria-live="polite"></p>\n<h2 id="visit">')),
         step("Under the empty paragraph, type the list.", sub=('aria-live="polite"></p>\n', 'aria-live="polite"></p>\n<ul id="plant-list">\n' + "".join(f"  <li>{p}</li>\n" for p in PLANTS) + "</ul>\n")),
         step("Press the **CSS** tab. At the end, type a rule for labels and a rule for boxes.", tab="css", sub=("$", "\nlabel {\n  display: block;\n  margin: 15px 0 5px;\n  font-weight: bold;\n}\ninput {\n  width: 100%;\n  box-sizing: border-box;\n  padding: 12px;\n  font-size: 16px;\n  border: 2px solid #2e7d32;\n}")),
         run("The heading Plant finder, a search box and a list of eight plants. Each plant has the number of its bed.", "#plant-list", text="Press **Run** and scroll down to **Plant finder**."),
         ("h2", "Search the list"),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type these lines.", tab="js", sub=("$", '\n\n// Plant finder\nconst search = document.querySelector("#search");\nconst plants = document.querySelectorAll("#plant-list li");\nconst result = document.querySelector("#result");')),
         step("Under them, type the code that runs each time someone types.", sub=("$", '\nsearch.addEventListener("input", function () {\n  const word = search.value;\n  for (const plant of plants) {\n    plant.hidden = !plant.textContent.includes(word);\n  }\n});')),
         run("The search box has the letters Car. The list has one plant: Carrots, bed 2.", "#plant-list", text="Press **Run**. Type `Car` in the search box.", then=[("write", "#search", "Car")]),
         step("Delete the letters and type `car`, with a small c.", "The list is empty. For the computer, `C` and `c` are different letters. People do not expect that.", act=[("write", "#search", "car")], pics=["page"], look="#search", see="The search box has the letters car. There are no plants under it."),
         ("h2", "Make it friendlier"),
         step("Change the line that makes `word`.", sub=("const word = search.value;", "const word = search.value.trim().toLowerCase();")),
         step("In the line with `includes`, add `.toLowerCase()` after `textContent`.", sub=("plant.textContent.includes(word)", "plant.textContent.toLowerCase().includes(word)")),
         run("The search box has the letters car and the list shows Carrots, bed 2.", "#plant-list", text="Press **Run** and type `car` again.", then=[("write", "#search", "car")]),
         ("h2", "Count the results"),
         step("Above the line that starts with `for`, type a counter.", sub=("toLowerCase();\n", "toLowerCase();\n  let found = 0;\n")),
         step("Under the line with `includes`, type an `if` that counts.", sub=("includes(word);\n", "includes(word);\n    if (!plant.hidden) {\n      found = found + 1;\n    }\n")),
         step("Under the `}` that closes the `for` loop, show the result.", sub=("found + 1;\n    }\n  }\n", 'found + 1;\n    }\n  }\n  if (found === 0) {\n    result.textContent = "No plants found. Try a different word.";\n  } else {\n    result.textContent = "Plants found: " + found;\n  }\n')),
         run("The search box has the words bed 2. The message says Plants found: 3, above Carrots, Garlic and Onions.", "#result", text="Press **Run** and type `bed 2`.", then=[("write", "#search", "bed 2")]),
         step("Type `pizza`.", "A clear message is better than an empty list.", act=[("write", "#search", "pizza")], pics=["page"], look="#result", see="The search box has the word pizza. The message says: No plants found. Try a different word.")],
     "explain": ["The `input` event happens each time the text in the box changes.",
                 "`search.value` is the text in the box. `trim()` removes spaces from both ends. `toLowerCase()` makes every letter small.",
                 "`for (const plant of plants)` is a **loop**. It does the same job for each plant in the list, one after another.",
                 "`includes(word)` answers `true` if the word is in the text. The `!` turns the answer round, so plants that do **not** match are hidden.",
                 "Every text includes an empty word. So when the box is empty, all the plants come back.",
                 "`<label for=\"search\">` belongs to the box with `id=\"search\"`. Click the label and the cursor goes to the box."],
     "wrong": [["Nothing happens when you type", "Look for a red message. Check the word `\"input\"` and the `#` in `\"#plant-list li\"`."], ["The message always says 0 or 1", "`let found = 0;` must be above the loop, not inside it."],
               ["The list is always empty", "Check that there is a `!` in front of `plant.textContent`."]]},

    {"slug": "open-today", "title": "Are we open today?", "kind": "The day of the week", "minutes": 15, "colour": "#0b6570",
     "summary": "Check which day it is, and tell visitors if the garden is open.",
     "description": "Free JavaScript guide, section 6: use new Date and getDay with if and else to show visitors whether you are open today, and test every answer.",
     "add": ["A message that says if the garden is open today", "The name of the day"],
     "lessons": [("if ... else", JS + "if-else"), ("Reading Items and .length", JS + "reading-items")],
     "view": (0, "#visit"),
     "before": "Our pictures were made on a Wednesday. Your page shows the day that it is now, so yours may look different.",
     "steps": [
         ("h2", "Find out which day it is"),
         step("Press the **HTML** tab. Under the paragraph with the opening times, type an empty paragraph.", tab="html", sub=(OPEN_LINE, OPEN_LINE + '<p id="open-today"></p>\n')),
         step("Press the **CSS** tab. At the end, type a rule that makes the message stand out.", tab="css", sub=("$", "\n#open-today {\n  background-color: white;\n  border-left: 6px solid #2e7d32;\n  padding: 15px;\n  font-weight: bold;\n}")),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type this code.", tab="js", sub=("$", '\n\n// Are we open today?\nconst openToday = document.querySelector("#open-today");\nconst today = new Date().getDay();\nopenToday.textContent = today;')),
         run("A white box under the opening times with the number 3 in it.", "#open-today", text="Press **Run** and scroll down to **Visit us**.", note="You see a number from 0 to 6. Sunday is 0, Monday is 1 and Saturday is 6. In our picture, 3 is Wednesday."),
         ("h2", "Turn the number into words"),
         step("Delete the line `openToday.textContent = today;` and type an `if` and an `else` in its place.", sub=("openToday.textContent = today;", 'if (today === 6) {\n  openToday.textContent = "We are open today, from 9 am to 1 pm.";\n} else {\n  openToday.textContent = "We are closed today. See you on Saturday!";\n}')),
         run("The white box says: We are closed today. See you on Saturday!", "#open-today"),
         ("h2", "Test the other answer"),
         step("Change `new Date().getDay()` to `6`.", "You do not have to wait until Saturday. This tells your code that it is Saturday now. If today **is** Saturday, use `3`.", sub=("new Date().getDay()", "6")),
         run("The white box says: We are open today, from 9 am to 1 pm.", "#open-today"),
         step("Change `6` back to `new Date().getDay()`.", "Do not forget this step, or the garden is open every day.", sub=("const today = 6;", "const today = new Date().getDay();")),
         ("h2", "Add the name of the day"),
         step("Under the line with `getDay()`, type a list of names.", "Sunday must come first, because its number is 0.", sub=("getDay();\n", 'getDay();\nconst dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];\n')),
         step("In the `else` part, change the message.", sub=('"We are closed today. See you on Saturday!"', '"Today is " + dayNames[today] + ". We are closed. See you on Saturday!"')),
         run("The white box says: Today is Wednesday. We are closed. See you on Saturday!", "#open-today")],
     "explain": ["`getDay()` gives the day of the week as a number, from 0 to 6.",
                 "`[\"Sunday\", \"Monday\", …]` is an **array**: a list with an order. `dayNames[3]` is Wednesday, because the computer counts from 0.",
                 "The code checks the day when the page opens. It does not change at midnight if the page stays open.",
                 "The date comes from the visitor's own computer. If their clock is wrong, the message is wrong too. A visitor in another country may already have a different day."],
     "wrong": [["The box is empty", "Look for a red message. Check the spelling of `getDay`, with a capital `D`."], ["The day is wrong by one", "Check that `\"Sunday\"` is the first name in the list."], ["It always says that you are open", "Change `const today = 6;` back to `const today = new Date().getDay();`"]]},

    {"slug": "countdown", "title": "A countdown", "kind": "A timer that ticks", "minutes": 20, "colour": "#a8481c",
     "summary": "Count the days, hours, minutes and seconds until the next garden day.",
     "description": "Free JavaScript guide, section 7: build a countdown timer with dates, Math.floor, the remainder operator and setInterval. Works every week of the year.",
     "add": ["A countdown to next Saturday at 9 am", "A timer that runs once a second"],
     "lessons": [("Timers", JS + "timers"), ("return: Getting an Answer Back", JS + "return-values")],
     "view": (0, "#visit"),
     "steps": [
         ("h2", "Find the next garden day"),
         step("Press the **HTML** tab. Under the line with `id=\"open-today\"`, type another empty paragraph.", tab="html", sub=('<p id="open-today"></p>\n', '<p id="open-today"></p>\n<p id="countdown"></p>\n')),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type this code.", tab="js", sub=("$", '\n\n// Countdown\nconst countdown = document.querySelector("#countdown");\nfunction nextGardenDay() {\n  const date = new Date();\n  date.setDate(date.getDate() + 6 - date.getDay());\n  date.setHours(9, 0, 0, 0);\n  return date;\n}')),
         step("Under the function, type a line to test it.", sub=("$", "\ncountdown.textContent = nextGardenDay();")),
         run("Under the white box is a long date that starts with Sat Jan 16 2027 09:00:00.", "#countdown", text="Press **Run** and scroll down to **Visit us**.", note="You see the date of the next Saturday, at 9 o'clock. It is not pretty, but it shows that the function works."),
         step("On a Saturday after 9 am, this date is already in the past. Above the `return` line, type a test for that.", sub=("  return date;\n", "  if (date < new Date()) {\n    date.setDate(date.getDate() + 7);\n  }\n  return date;\n")),
         ("h2", "Work out the time that is left"),
         step("Delete the test line `countdown.textContent = nextGardenDay();` and type a new function in its place.", sub=("countdown.textContent = nextGardenDay();", "function showCountdown() {\n  const left = Math.floor((nextGardenDay() - new Date()) / 1000);\n  const days = Math.floor(left / 86400);\n  const hours = Math.floor(left / 3600) % 24;\n  const minutes = Math.floor(left / 60) % 60;\n  const seconds = left % 60;\n}")),
         step("Above the last `}`, type the message.", sub=("  const seconds = left % 60;\n", '  const seconds = left % 60;\n  countdown.textContent = "Next garden day in " + days + " d " + hours + " h " + minutes + " min " + seconds + " s";\n')),
         step("Under the function, type a line that starts it.", sub=("$", "\nshowCountdown();")),
         run("The line under the white box says: Next garden day in 2 d 22 h 44 min, and some seconds.", "#countdown", note="The time is right, but it does not move. The function ran only once."),
         ("h2", "Make it tick"),
         step("At the end, type one more line.", sub=("$", "\nsetInterval(showCountdown, 1000);")),
         run("The countdown shows fewer seconds than before.", "#countdown", text="Press **Run** and watch the seconds.", then=[("wait", 3000)])],
     "explain": ["`date.getDate() + 6 - date.getDay()` moves the date forward to Saturday. On Wednesday, `6 - 3` is 3 days. If the month ends, JavaScript goes on to the next month by itself.",
                 "`setHours(9, 0, 0, 0)` sets the time to 9 o'clock exactly: hours, minutes, seconds and thousandths of a second.",
                 "`return` gives the answer back to the line that asked for it.",
                 "When you take one date away from another, you get **milliseconds**. There are 1000 in a second, so the code divides by 1000.",
                 "A day has 86,400 seconds and an hour has 3600. `Math.floor` rounds down to a whole number.",
                 "`%` gives what is left after a division. `70 % 60` is 10, because 70 seconds is 1 minute and 10 seconds.",
                 "`setInterval(showCountdown, 1000)` runs the function again every 1000 milliseconds. There are no brackets after the name, because the timer starts it, not you."],
     "wrong": [["You see `NaN`", "It is short for “not a number”. Check the names and the brackets in the first line of `showCountdown`."], ["The countdown does not move", "Write `setInterval(showCountdown, 1000)`, not `setInterval(showCountdown(), 1000)`."],
               ["The time is a little different from ours", "That is correct. Yours counts from now."]]},

    {"slug": "visit-form", "title": "A visit form", "kind": "Check what people type", "minutes": 25, "colour": "#7a3e9d",
     "summary": "Make a form that checks each answer and shows a clear, helpful message.",
     "description": "Free JavaScript guide, section 8: check a form with JavaScript, stop it with preventDefault, show clear messages and move the cursor to the mistake.",
     "add": ["A form with two boxes and a button", "A check for each box", "Messages that say what to fix"],
     "lessons": [("Checking Input", JS + "checking-input"), ("else if Chains", JS + "else-if-chains")],
     "view": (0, "#visit-form"), "finish": [("write", "#visitor", "Sam"), ("write", "#people", "4"), ("tap", "#visit-form button")],
     "before": "**This form is for practice. It does not send or save anything.** A real form sends its answers to a **server**, a computer that stores them. The checks that you write here are the same on a real website.",
     "steps": [
         ("h2", "Make the form"),
         step("Press the **HTML** tab. Add a link at the end of the menu, under the link to **Visit us**.", tab="html", sub=('  <a href="#visit">Visit us</a>\n', '  <a href="#visit">Visit us</a>\n  <a href="#book">Book</a>\n')),
         step("Above the `<footer>` line, type a heading and a form.", sub=("<footer>", '<h2 id="book">Book a visit</h2>\n<form id="visit-form" novalidate>\n  <label for="visitor">Your name</label>\n  <input type="text" id="visitor" autocomplete="name">\n  <label for="people">How many people? (1 to 10)</label>\n  <input type="number" id="people">\n  <button>Check my booking</button>\n  <p id="form-message" role="status"></p>\n</form>\n<footer>')),
         step("Press the **CSS** tab. At the end, type two rules.", tab="css", sub=("$", "\n#visit-form button {\n  margin-top: 15px;\n}\n#form-message {\n  font-weight: bold;\n}")),
         run("The heading Book a visit, two boxes with labels and a green button, Check my booking.", "#visit-form", text="Press **Run** and scroll down to the form."),
         ("h2", "Check the name"),
         step("Press the **JavaScript** tab. At the end, leave one empty line and type these lines.", tab="js", sub=("$", '\n\n// Visit form\nconst form = document.querySelector("#visit-form");\nconst visitorBox = document.querySelector("#visitor");\nconst peopleBox = document.querySelector("#people");\nconst formMessage = document.querySelector("#form-message");')),
         step("Under them, type the first check.", sub=("$", '\nform.addEventListener("submit", function (event) {\n  event.preventDefault();\n  const visitor = visitorBox.value.trim();\n  if (visitor === "") {\n    formMessage.textContent = "Please type your name.";\n    visitorBox.focus();\n  }\n});')),
         run("The message under the button says: Please type your name. The cursor is in the name box.", "#form-message", text="Press **Run**. Leave the boxes empty and press **Check my booking**.", then=[("tap", "#visit-form button")]),
         ("h2", "Check the number of people"),
         step("Under the line that makes `visitor`, type a line for the number.", sub=("visitorBox.value.trim();\n", "visitorBox.value.trim();\n  const people = Number(peopleBox.value);\n")),
         step("After the `}` that closes the `if`, type an `else if` and an `else`.", sub=("    visitorBox.focus();\n  }\n", '    visitorBox.focus();\n  } else if (people < 1 || people > 10) {\n    formMessage.textContent = "Please type a number from 1 to 10.";\n    peopleBox.focus();\n  } else {\n    formMessage.textContent = "Thank you, " + visitor + "! Number of visitors: " + people + ". This is a practice form, so nothing was sent.";\n  }\n')),
         run("The boxes have Sam and 50. The message says: Please type a number from 1 to 10.", "#form-message", text="Press **Run**. Type the name `Sam` and the number `50`. Press the button.", then=[("write", "#visitor", "Sam"), ("write", "#people", "50"), ("tap", "#visit-form button")]),
         step("Change `50` to `4` and press the button again.", act=[("write", "#people", "4"), ("tap", "#visit-form button")], pics=["page"], look="#form-message", see="The message says: Thank you, Sam! Number of visitors: 4. This is a practice form, so nothing was sent.")],
     "explain": ["The `submit` event happens when someone presses the button, or presses `Enter` in a box.",
                 "A browser normally loads a new page when a form is sent. `event.preventDefault()` stops that, so the visitor stays on your page.",
                 "`novalidate` turns off the browser's own messages, so that visitors see yours.",
                 "`\"\"` is an empty text. `trim()` removes spaces, so a name made only of spaces is empty too.",
                 "A box always gives you text. `Number(…)` turns it into a number. An empty box becomes 0.",
                 "`||` means **or**. The test is true if the number is too small or too big.",
                 "`focus()` puts the cursor in the box with the mistake. `role=\"status\"` asks screen readers to read the message aloud.",
                 "On a real website, the server must check the answers again. Anyone can switch off JavaScript in their browser."],
     "wrong": [["The message appears for a moment, or the page starts again", "`event.preventDefault();` is missing, or the word `event` is missing in `function (event)`."], ["A red message says “Unexpected token 'else'”", "A `}` is missing or there is one too many. Compare your code with ours, line by line."],
               ["The same message stays", "Press the button again after each change. The check runs only when you press it."]]},

    {"slug": "test-and-fix", "title": "Test and fix", "kind": "Find mistakes before visitors do", "minutes": 25, "colour": "#3b6b2a",
     "summary": "Read an error message, test strange answers, and use the page on a small screen and without a mouse.",
     "description": "Free JavaScript guide, section 9: read JavaScript error messages, test a form with strange values, check a phone screen and use a website with only a keyboard.",
     "add": ["A better check in the form", "A clear outline for people who use a keyboard"],
     "lessons": [("And, Or, Not", JS + "and-or-not"), ("Checking Input", JS + "checking-input")],
     "view": (0, 0), "finish": [("focus", "#menu-button")],
     "steps": [
         ("h2", "Read an error message"),
         step("In the **JavaScript** tab, find the line that starts with `moreButton.addEventListener`. Change the capital `B` to a small `b`.", "You are making a mistake on purpose, to see what happens.", tab="js", sub=("moreButton.addEventListener", "morebutton.addEventListener")),
         run("A red message under the preview says: JavaScript error on line 7, Uncaught ReferenceError: morebutton is not defined.", None, note="The message gives the line number and the name that the computer does not know. Now click **Menu**. It does not work either. JavaScript stops at the first mistake, so the code below it never runs.", error=True),
         step("Change the small `b` back to a capital `B`.", sub=("morebutton.addEventListener", "moreButton.addEventListener")),
         run("The page works again and there is no red message.", None, text="Press **Run**. The red message is gone."),
         ("h2", "Try strange answers"),
         step("In the form, type the name `Sam` and the number `2.5`. Press the button.", "The form says thank you. Half a person cannot visit a garden, so this is a mistake in your code. There is no red message, because the computer does not know what you want.", act=[("write", "#visitor", "Sam"), ("write", "#people", "2.5"), ("tap", "#visit-form button")], pics=["page"], look="#form-message", see="The message says: Thank you, Sam! Number of visitors: 2.5. This is a practice form, so nothing was sent."),
         step("In the line with `else if`, add a third test.", sub=("people > 10)", "people > 10 || !Number.isInteger(people))")),
         step("In the line under it, change the message.", sub=("Please type a number from 1 to 10.", "Please type a whole number from 1 to 10.")),
         run("The number is 2.5 and the message says: Please type a whole number from 1 to 10.", "#form-message", text="Press **Run** and type the same answers again.", then=[("write", "#visitor", "Sam"), ("write", "#people", "2.5"), ("tap", "#visit-form button")]),
         ("h2", "Use it on a small screen"),
         step("Drag the bar to the right until the preview is as narrow as a phone. Open the menu and use every part of the page.", "Can you read everything? Can you press each button with a finger? Double-click the bar when you finish.", act=[("drag", 375), ("home",), ("tap", "#menu-button")], pics=["preview"], frame=None, after=[("middle",)], see="The preview is as narrow as a phone. The Menu button is as wide as the page and the menu is open with five links."),
         ("h2", "Use it without a mouse"),
         step("Press the **CSS** tab. At the end, type a rule for the keyboard.", "Some people cannot use a mouse. They press `Tab` to move through the page, and they must see where they are.", tab="css", sub=("$", "\na:focus-visible, button:focus-visible, input:focus-visible {\n  outline: 4px solid #d84315;\n  outline-offset: 3px;\n}")),
         run("The Menu button has a thick dark orange outline.", None, text="Press **Run**. Click the heading at the top of the page. Then press `Tab`.", then=[("tap", "h1"), ("key", "Tab")]),
         step("Press `Enter` to open the menu. Go through the whole page with `Tab` and `Enter`.", "`Shift` and `Tab` together go back. Can you reach every link, button and box?", act=[("key", "Enter"), ("key", "Tab")], pics=["page"], look=None, see="The menu is open. The first link, What we do, has a thick dark orange outline.")],
     "explain": ["`ReferenceError` means that the computer does not know a name. The cause is usually a spelling mistake or a wrong capital letter.",
                 "`TypeError` often means that an element was not found. Check the `id`.",
                 "`SyntaxError` means that a bracket, a quotation mark or a comma is missing or in the wrong place.",
                 "Start with the line in the message. If that line is correct, look at the line above it.",
                 "`Number.isInteger(people)` is `true` for a whole number. The `!` turns it round.",
                 "`:focus-visible` is for the element that the keyboard is on.",
                 "Good testers try empty boxes, very big numbers, strange letters and quick double clicks."],
     "wrong": [["`Tab` adds spaces to your code", "The cursor is in the code box. Click the heading in the preview first."], ["`Tab` skips the links on a Mac", "Safari skips links at first. In its settings, open **Advanced** and turn on **Press Tab to highlight each item on a webpage**."],
               ["You cannot find the mistake", "Press `Ctrl` and `Z` to go back step by step, or compare your code with the code in this guide."]]},

    {"slug": "finish-and-challenges", "title": "Finish and challenges", "kind": "Check it, keep it, change it", "minutes": 30, "colour": "#4a4aa8",
     "summary": "Compare your code with ours, test the page at three sizes, save it and try five challenges.",
     "description": "Free JavaScript guide, section 10: the complete HTML, CSS and JavaScript of an interactive website, checked at three screen sizes, plus five challenges.",
     "add": ["Nothing new. You check your code, test the page and save it. Then you build something without steps"],
     "lessons": None, "final": True, "view": (3, 0),
     "steps": [
         step("Press **Full screen**.", "On a phone or tablet, skip to step 6.", act=[("full", 1440, 900)], pics=["fullbar"], see="The editor fills the screen. The Full screen button now says Exit full screen."),
         step("Press **Run**. Then drag the bar to the right for the **phone** size.", "The menu is behind a button. Scroll down and try every part.", act=[("run",), ("size", 375, 1440, 1735)], pics=["phone"], see="The finished site in a preview 375 pixels wide, like a phone, with the Menu button under the heading."),
         step("Drag the bar to the left for the **tablet** size.", "The menu is in a row. On a small screen, hold `Ctrl` and press `-` (`Cmd` and `-` on a Mac) to zoom out and get more room. Press `Ctrl` and `0` to go back.", act=[("size", 768, 1440, 1270)], pics=["device"], see="The finished site in a preview 768 pixels wide, like a tablet. The five links of the menu are in a row."),
         step("Drag the bar as far to the left as it goes for the **desktop** size.", "The page stops at 800 pixels and stays in the centre.", act=[("size", 926, 1920, 1435)], pics=["device"], see="The finished site in a wide preview, like a desktop screen. The page is in the centre, with pale green space on both sides."),
         step("Press **Exit full screen**.", act=[("exit",)], pics=["exit"], see="The buttons above the code box. The Full screen button has its first name again."),
         step("Press **Download ZIP** to save the finished website.", "Unzip the file on your computer and double-click `index.html`. Your website works there too, without the editor.", act=[("zip",)], pics=["saved"], see="The buttons above the code box with Download ZIP framed. The message says: Your ZIP file is ready: my-web-page.zip.")],
     "end": [
         ("h2", "Five challenges"), ("p", "There are no steps here. Save your ZIP first, so that you can always go back. Make one small change at a time and press **Run** after each one."),
         ("table", ["Challenge", "It works when", "A hint"], [
             ["**1. One more photo.** Add a fourth photo to the gallery.", "The counter says “of 4” when you click **Next**", "Change only the HTML. The first counter text is in the HTML too"],
             ["**2. Escape.** Close the phone menu with the `Esc` key.", "The menu closes and the keyboard is on the **Menu** button", "Listen for `\"keydown\"` on `document` and check `event.key === \"Escape\"`"],
             ["**3. Open right now?** Show a different message on Saturday before 9 am, during opening time and after 1 pm.", "You have tested all three, without waiting for Saturday", "`new Date().getHours()` gives the hour, from 0 to 23"],
             ["**4. Email.** Add an email box to the form.", "An address without `@` gets a clear message", "Use `includes(\"@\")` with the text in the box"],
             ["**5. Your own site.** Use these parts on a page about something that you care about.", "A friend can use it on a phone without your help", "Start with one part, such as the gallery"]]),
         ("play", "No answers here", "If a challenge does not work, that is normal. Read the red message, test one line at a time and look back at the section with the same idea."),
         ("h2", "Where to go next"), ("ul", [f"Learn each idea properly in our free course [JavaScript Basic]({JS}index.html). Its last project is a quiz game.", f"Make bigger websites with [HTML and CSS Advanced]({HTML2}index.html)."]),
         ("p", "To put a website on the internet, you upload its files to a **web host**, a company that keeps websites online. Before you publish, check that you may use every photo. Do not share private details, such as a home address. If your real form collects names or email addresses, find out which privacy rules you must follow.")],
     "explain": None, "wrong": None},
]


def make_starter(root):
    """Writes files/guides/garden-starter.zip: the finished page of the first guide and the photos, as Download ZIP in the editor writes them."""
    page = BLANK["html"].replace("</head>", '<link rel="stylesheet" href="style.css">\n</head>').replace("</body>", '<script src="script.js"></script>\n</body>')
    out = root / "files/guides/garden-starter.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        add = lambda name, data: z.writestr(zipfile.ZipInfo(name, (2027, 1, 2, 12, 0, 0)), data, zipfile.ZIP_DEFLATED)
        add("index.html", page)
        add("style.css", BLANK["css"] + "\n")
        add("script.js", BLANK["js"] + "\n")
        for photo in photo_files(root):
            add(photo.name, pathlib.Path(photo).read_bytes())
    return out


def photo_files(root):
    return [root / "images/guides/build-your-first-website/garden.jpg"] + [root / "images/guides" / GUIDE["id"] / p for p in PHOTOS]


def site(root):
    base.make_site(root, GUIDE["demo"], states(), photo_files(root))


def states():
    return base.states(SECTIONS, BLANK)


if __name__ == "__main__":
    final = states()
    for lang in final:
        print(f"===== {lang}\n{final[lang]}\n")
    print(sum(1 for s in SECTIONS for x in s["steps"] if not isinstance(x, tuple)), "steps")
