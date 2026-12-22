"""Builds content/markdown-course/section-3.json (Markdown Basic, Section 3 Links and Pictures). Run: python3 scripts/make_md_section3.py
Pattern and helpers: scripts/make_md_section1.py. Diagrams: make_md_diagrams.py (section_3). Notes: make_md_notes3.py reuses T, ALT and REM.
Key words, Remember boxes and the project: claude/markdown-course-plan.md, section 9.
Lines with an address are longer than 30 characters. That is fine here: the Markdown editor and examples wrap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_md_section1 import img, L, count, has, typed, lacks, quiz, true_false, VALID, ONE_TITLE, save   # noqa: E402

ALT = {
    "link": "The two parts of a link. In [Bus times](https://example.com/bus), the link words Bus times are in square brackets and the web address is in round brackets. The page shows only Bus times, in blue with a line under it.",
    "brackets": "Three links. [BBC](https://www.bbc.co.uk) works. (BBC)[https://www.bbc.co.uk] has the brackets the wrong way round. [BBC] (https://www.bbc.co.uk) has a space between the two pairs of brackets. The last two show the brackets on the page.",
    "words": "Two ways to write a link. For bus times, click here has a link on the words click here, which do not say where the link goes. Check the bus times has a link on the words bus times, which do.",
    "picture": "The three parts of a picture. In ![Sun setting over the sea](sunset.jpg), the ! means show a picture, the words in square brackets are the alt text and the name in round brackets is the file name. The page shows a picture of the sun setting over the sea, with a small boat.",
    "alt": "Two times when alt text helps. A screen reader reads the words Sun setting over the sea out loud to a person who cannot see the picture. When the picture file is missing, the page shows the same words in its place.",
    "reference": "How a reference link works. Take the [night train][train]. has the label train in its second pair of square brackets. An arrow goes from it to the address line at the bottom, [train]: https://example.com/train. The page shows Take the night train. with night train as a link. The address line is not on the page.",
    "heading": "How to make a heading address from ## Where to eat? in three steps. 1, use small letters: where to eat? 2, leave out marks such as the question mark: where to eat. 3, change each space to a dash and put # at the start: #where-to-eat.",
    "jump": "A contents list with two jump links, What to see and Where to eat, at the top of a page. An arrow goes from the Where to eat link down to the heading Where to eat, lower on the same page.",
    "travel": "The plan for the travel guide. At the top are the title and a contents list with three jump links. Then ## What to see, with a picture and three or more bullets. Then ## Where to eat, with a link. Then ## How to get there, with a reference link. The address line is at the bottom.",
}

T = {
    "Link": {"word": "Link", "say": "Words you can click to open another page.", "eg": "[BBC](https://www.bbc.co.uk)", "mark": "[BBC](https://www.bbc.co.uk)"},
    "Web address": {"word": "Web address", "say": "Tells the browser which page to open. Put it in round brackets.", "eg": "[BBC](https://www.bbc.co.uk)", "mark": "https://www.bbc.co.uk"},
    "Link words": {"word": "Link words", "say": "The words people click. They should say where the link goes.", "eg": "[Bus times](https://example.com/bus)", "mark": "Bus times"},
    "Automatic link": {"word": "Automatic link", "say": "A full web address that becomes a link by itself.", "eg": "https://example.com", "mark": "https://example.com"},
    "Picture": {"word": "Picture", "say": "An image on the page. Type ! and then write it like a link.", "eg": "![Sun setting over the sea](sunset.jpg)", "mark": "!"},
    "Alt text": {"word": "Alt text", "say": "Words that describe a picture for people who cannot see it.", "eg": "![Sun setting over the sea](sunset.jpg)", "mark": "Sun setting over the sea"},
    "File name": {"word": "File name", "say": "The name of the picture file. Type it exactly, with its ending, such as .jpg.", "eg": "![Sun setting over the sea](sunset.jpg)", "mark": "sunset.jpg"},
    "Reference link": {"word": "Reference link", "say": "A link that uses a short label instead of the full address.", "eg": "Take the [night train][train].", "mark": "[night train][train]"},
    "Label": {"word": "Label", "say": "A short name that joins a link to its address.", "eg": "Take the [night train][train].", "mark": "[train]"},
    "Address line": {"word": "Address line", "say": "Holds the address for a label. It does not show on the page.", "eg": "[train]: https://example.com/train", "mark": "[train]: https://example.com/train"},
    "Jump link": {"word": "Jump link", "say": "A link that goes to a heading on the same page.", "eg": "[Where to eat](#where-to-eat)", "mark": "[Where to eat](#where-to-eat)"},
    "Heading address": {"word": "Heading address", "say": "A # and then the heading in small letters, with - for each space.", "eg": "[Where to eat](#where-to-eat)", "mark": "#where-to-eat"},
    "Contents list": {"word": "Contents list", "say": "A list of jump links near the top of a page.", "eg": "- [What to see](#what-to-see)\n- [Where to eat](#where-to-eat)"},
}

REM = {
    1: ["Put the words in square brackets, then the address in round brackets.", "Leave no space between the two brackets.", "Start the address with <code>https://</code>."],
    2: ["Use words that say where the link goes, not \"click here\".", "A full address that starts with <code>https://</code> becomes a link by itself."],
    3: ["Start a picture with <code>!</code>. Without it, you get a link.", "Describe what the picture shows in a few words.", "Type the file name exactly, including capital letters."],
    4: ["Use the same label in the link and in the address line.", "Put a colon after the label in the address line.", "Leave a blank line above the address lines."],
    5: ["Use small letters, and <code>-</code> for each space.", "Leave out marks such as <code>?</code> and <code>!</code>.", "If you change a heading, change its jump link too."],
    6: ["Click every link to check where it goes.", "If the brackets show on the page, check for a space or a missing bracket."],
}

PREDICT = "Predict what this page shows. Choose your answer, then run it to check."
EX = "https://example.com"
WEB = 'a[href^="http"]'   # a link to another website
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "links", "title": "Links",
 "summary": "Turn words into a link to another page, with square brackets and round brackets.",
 "steps": [
  {"type": "learn", "title": "Words, then address",
   "html": "<p>A <strong>link</strong> takes the reader to another page. In Markdown, a link has two parts:</p><!--term-->"
           "<ul><li>the words people click, in square brackets: <code>[Bus times]</code></li><li>the <strong>web address</strong>, in round brackets: <code>(https://example.com/bus)</code></li></ul><!--term-->"
           "<p>The page shows only the words. The brackets and the address do not show.</p>",
   "terms": [T["Link"], T["Web address"]],
   "image": img("md-link-parts", ALT["link"]),
   "code": L("# Useful Links", "", f"[Bus times]({EX}/bus)", "", "Watch the [BBC](https://www.bbc.co.uk)."),
   "after": "<ul><li>Try it, then click a link. In this editor, links do not leave your page. A blue note tells you where the link goes.</li>"
            "<li>Change <code>Bus times</code> to other words and press Run. The address stays the same.</li></ul>",
   "cheat": [{"code": "[words](address)", "say": "A link: square brackets, then round brackets."}]},
  quiz("Which one is a link?", ["[Maps](https://example.com)", "(Maps)[https://example.com]", "[Maps] [https://example.com]", "(Maps)(https://example.com)"], 1, "The words go in square brackets first. Then the address goes in round brackets."),
  {"type": "learn", "title": "When a link does not work",
   "html": "<p>Three small mistakes stop a link from working:</p>"
           "<ul><li>The brackets are the <strong>wrong way round</strong>.</li><li>There is a <strong>space</strong> between <code>]</code> and <code>(</code>.</li>"
           "<li>The address does not start with <code>https://</code>. The words look like a link, but it goes to the wrong place.</li></ul>"
           "<p>The easy way to get an address right is to open the page in your browser, copy the address from the bar at the top, and paste it.</p>",
   "image": img("md-link-brackets", ALT["brackets"]),
   "code": L("(BBC)[https://www.bbc.co.uk]", "", "[BBC] (https://www.bbc.co.uk)", "", "[BBC](www.bbc.co.uk)"),
   "after": "<ul><li>Try it. In the first two lines, the brackets show on the page.</li><li>Read the yellow box, then fix all three links and press Run.</li></ul>",
   "cheat": [{"code": "[BBC](https://www.bbc.co.uk)", "say": "No space between the brackets. Start with https://"}],
   "remember": REM[1]},
  quiz(PREDICT, ["The word Shop as a link, then the word today", "The whole line as a link", "[Shop] and (https://example.com) as text", "The address as a link, then the word today"], 2,
       "Only the words in the square brackets become the link. The address is hidden.", predict=True, code=L(f"[Shop]({EX}) today")),
  {"type": "fill", "ask": "Complete the link so that the word Zoo opens the zoo's page.",
   "code": L(f"[Zoo][[(]]{EX}/zoo[[)]]"),
   "extra": ["[", "]"],
   "explain": "The words go in square brackets and the address goes in round brackets, with no space between them."},
  true_false("The web address in a link shows on the finished page.", False, "The page shows only the link words. The address tells the browser where to go."),
  {"type": "code", "title": "Spot the bug: links that do not work",
   "html": "<p><strong>Pool times</strong> and <strong>Gym times</strong> should both be links. Press Run to see what is wrong, then fix both lines.</p>",
   "starter": L("# Sports Centre", "", f"(Pool times)[{EX}/pool]", "", f"[Gym times] ({EX}/gym)"),
   "hint": "On line 3, swap the two kinds of bracket. On line 5, delete the space between ] and (.",
   "checks": [count(f'a[href="{EX}/pool"]', "Pool times is a link", "Put <code>Pool times</code> in square brackets and its address in round brackets.", text="Pool times"),
              count(f'a[href="{EX}/gym"]', "Gym times is a link", "Delete the space between <code>]</code> and <code>(</code>.", text="Gym times"), VALID],
   "solution": L("# Sports Centre", "", f"[Pool times]({EX}/pool)", "", f"[Gym times]({EX}/gym)")},
  {"type": "code", "title": "Your turn: two websites",
   "html": f"<p>Finish this page:</p><ul><li>Write <strong>two</strong> links to websites you like.</li><li>Leave a blank line between them.</li></ul><p>If you do not know an address, use a made-up one, such as <code>{EX}/games</code>.</p>",
   "starter": L("# My Favourite Websites", ""),
   "hint": f"For example: [Space games]({EX}/games). Then leave a blank line and write the next link.",
   "checks": [ONE_TITLE, count(WEB, "Has two links to websites", "Write two links like <code>[Space games](https://example.com/games)</code>. Start each address with <code>https://</code>.", 2),
              typed(r"\[[^\[\]]*\S[^\[\]]*\]\(\s*<?https?://[^\n]*\n(?:.*\n)*?.*\[[^\[\]]*\S[^\[\]]*\]\(\s*<?https?://", "Each link has its own words", "Put words in square brackets before each address, and put each link on its own line."), VALID],
   "solution": L("# My Favourite Websites", "", f"[Space games]({EX}/games)", "", f"[Drawing club]({EX}/draw)")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "good-link-words", "title": "Good Link Words",
 "summary": "Choose words that tell people where a link goes, and see how a full address becomes a link by itself.",
 "steps": [
  {"type": "learn", "title": "Say where the link goes",
   "html": "<p>The <strong>link words</strong> are the words people click. Good link words tell people what they will find, so they can choose the right link quickly.</p><!--term-->"
           "<p>Do not use words such as <strong>click here</strong>. Some people who cannot see the page use a <strong>screen reader</strong>, an app that reads the page out loud. It can read out a list of all the links. A list that says \"click here, click here, click here\" does not help anyone.</p>",
   "terms": [T["Link words"]],
   "image": img("md-link-words", ALT["words"]),
   "code": L(f"For bus times, [click here]({EX}/bus).", "", f"Check the [bus times]({EX}/bus)."),
   "after": "<ul><li>Try it. Both links go to the same page. Read only the blue words. Which link tells you more?</li><li>Change the first sentence so that its link words are good too, then press Run.</li></ul>",
   "cheat": [{"code": f"[Bus times]({EX}/bus)", "say": "The words say where the link goes."}]},
  quiz("Which link words are best for a page of cake recipes?", ["Easy cake recipes", "Click here", "This page", "Read more"], 3, "Easy cake recipes tells people what they will find. The other words could be about anything."),
  {"type": "learn", "title": "Links that make themselves",
   "html": "<p>If you type a full web address with no brackets, many apps turn it into a link. This is an <strong>automatic link</strong>. The page shows the whole address.</p><!--term-->"
           "<p>Start the address with <code>https://</code>. A short one, such as <code>example.com</code>, stays as normal text here.</p>"
           "<p>Automatic links are quick, but long addresses are hard to read. Use them when people need to see the address, such as on a poster.</p>",
   "terms": [T["Automatic link"]],
   "code": L(f"Find us at {EX}", "", "Find us at example.com"),
   "after": "<ul><li>Try it. Only the first address is a link.</li><li>Add <code>https://</code> to the second address and press Run.</li></ul>",
   "cheat": [{"code": EX, "say": "A full address becomes a link by itself."}],
   "remember": REM[2]},
  quiz(PREDICT, ["https://example.com as a link", "The word Site as a link", "https://example.com as normal text", "All the words as one link"], 0,
       "The address starts with https://, so it becomes a link. The word Site is just text, because it has no brackets.", predict=True, code=L(f"Site: {EX}")),
  {"type": "fill", "ask": "Complete the sentence with good link words.",
   "code": L(f"See the [Science [[Club times]]]({EX})."),
   "extra": ["here", "link", "page"],
   "explain": "Science Club times tells people what the page is about, even if they read only the link."},
  true_false("Good link words make sense even when you read only the link.", True, "People often look only at the links on a page, so the words must make sense without the rest of the sentence."),
  {"type": "code", "title": "Spot the bug: click here",
   "html": "<p>These links work, but the words do not say where they go. Make the words <strong>school menu</strong> and <strong>homework list</strong> the links. Keep the same addresses.</p>",
   "starter": L("# School Links", "", "For the school menu,", f"[click here]({EX}/menu).", "", "For the homework list,", f"[click here]({EX}/work)."),
   "hint": f"You can write each one again as a short sentence, such as: See the [school menu]({EX}/menu).",
   "checks": [count(f'a[href="{EX}/menu"]', "The words school menu are a link", "Put <code>school menu</code> in the square brackets before <code>(https://example.com/menu)</code>.", text="school menu"),
              count(f'a[href="{EX}/work"]', "The words homework list are a link", "Put <code>homework list</code> in the square brackets before <code>(https://example.com/work)</code>.", text="homework list"),
              count("a", "No link says click here", "Take out both <code>click here</code> links.", 0, 0, "click here"), VALID],
   "solution": L("# School Links", "", f"See the [school menu]({EX}/menu).", "", f"See the [homework list]({EX}/work).")},
  {"type": "code", "title": "Your turn: club poster",
   "html": f"<p>Finish the poster for a club:</p><ul><li>Write a sentence with a link inside it. Use good link words.</li><li>On the last line, write the club's full address, <code>{EX}/club</code>, so that it becomes a link by itself.</li></ul>",
   "starter": L("# Chess Club", "", "We meet on Fridays."),
   "hint": f"For example: See our [list of games]({EX}/games). Then leave a blank line and type {EX}/club with no brackets.",
   "checks": [ONE_TITLE, typed(r"(?<!!)\[[^\[\]]*\S[^\[\]]*\]\(\s*<?https?://", "Has a link with its own words", "Write a link like <code>[list of games](https://example.com/games)</code>."),
              lacks(r"\[\s*(?:please\s+)?(?:click(?:\s+(?:here|this|me))?|here|link|this|this link|this page|read more|more)\s*\]\(", "The link words say where the link goes", "Change the link words. Say what people will find, not <code>click here</code>."),
              count(f'a[href="{EX}/club"]', "The full address is a link by itself", f"Type <code>{EX}/club</code> on its own line, with no brackets.", text=f"{EX}/club"), VALID],
   "solution": L("# Chess Club", "", "We meet on Fridays.", "", f"See our [list of games]({EX}/games).", "", f"{EX}/club")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "pictures", "title": "Pictures and Alt Text",
 "summary": "Add a picture to your page, and describe it for people who cannot see it.",
 "steps": [
  {"type": "learn", "title": "A link with a ! in front",
   "html": "<p>A <strong>picture</strong> looks like a link with <code>!</code> in front.</p><!--term-->"
           "<ul><li>Square brackets hold the <strong>alt text</strong>, a short description of the picture.</li><li>Round brackets hold the <strong>file name</strong> of the picture.</li></ul><!--term--><!--term-->",
   "terms": [T["Picture"], T["Alt text"], T["File name"]],
   "image": img("md-picture-parts", ALT["picture"]),
   "code": L("# My Trip", "", "![Sun setting over the sea](sunset.jpg)"),
   "after": "<ul><li>Try it. The page shows the picture. You can use <code>sunset.jpg</code>, <code>tree.png</code>, <code>robot.png</code> and <code>rocket.png</code> in this course.</li>"
            "<li>Delete the <code>!</code> and press Run. The picture turns into a link.</li></ul>",
   "cheat": [{"code": "![alt text](file name)", "say": "A picture: ! and then the same brackets as a link."}]},
  quiz("Which one shows a picture on the page?", ["![A red kite](kite.png)", "[A red kite](kite.png)", "!(A red kite)[kite.png]", "! [A red kite](kite.png)"], 0, "A picture starts with !, straight before the square brackets. Without the !, you get a link."),
  {"type": "learn", "title": "Write good alt text",
   "html": "<p>Alt text helps in two ways:</p><ul><li>A screen reader reads it out loud to people who cannot see the picture.</li><li>If the picture does not load, the page can show the words in its place.</li></ul>"
           "<p>Say what is <strong>in</strong> the picture, in a few words. You do not need to start with \"picture of\".</p>"
           "<p>The file name must match <strong>exactly</strong>. On many websites, <code>Sunset.jpg</code> and <code>sunset.jpg</code> are two different files.</p>",
   "image": img("md-alt-text", ALT["alt"]),
   "code": L("![Green tree with red apples](Tree.png)"),
   "after": "<ul><li>Try it. The file is called <code>tree.png</code>, with a small t, so the picture does not load.</li><li>Fix the file name and press Run.</li></ul>",
   "cheat": [{"code": "![Green tree with red apples](tree.png)", "say": "Alt text says what is in the picture."}],
   "remember": REM[3]},
  quiz("Which alt text is best for a photo of a dog catching a ball?", ["Brown dog catching a ball", "dog1.jpg", "Picture", "My favourite photo"], 2, "It says what is in the picture. A person who cannot see it knows what it shows."),
  quiz(PREDICT, ["A link with the words Blue robot", "A picture of a blue robot", "[Blue robot](robot.png) as normal text", "Nothing at all"], 1,
       "There is no ! at the start, so this is a link to the file, not a picture.", predict=True, code=L("[Blue robot](robot.png)")),
  {"type": "fill", "ask": "Complete the Markdown to show the picture. The file is called rocket.png.",
   "code": L("[[!]][Red and white rocket]([[rocket.png]])"),
   "extra": ["#", "rocket", "Rocket.png"],
   "explain": "The ! comes first. Then the alt text says what is in the picture, and the round brackets hold the file name with its ending."},
  true_false("Alt text is only for people with a slow internet connection.", False, "It also helps people who cannot see the picture, because a screen reader reads it out loud."),
  {"type": "code", "title": "Spot the bug: where are the pictures?", "pictures": True,
   "html": "<p>This page should show <strong>two</strong> pictures: the robot and the tree. Both should have alt text. Press Run to see what is wrong, then fix both lines.</p>",
   "starter": L("# My Drawings", "", "[Smiling blue robot](robot.png)", "", "![](tree.png)"),
   "hint": "Line 3 needs one mark at the start. On line 5, write a few words between the square brackets to say what the tree looks like.",
   "checks": [count('img[src="robot.png"][alt*="robot" i]', "The robot picture shows", "Put <code>!</code> straight before <code>[Smiling blue robot]</code>."),
              count('img[src="tree.png"][alt*=" "]', "The tree picture has alt text", "Write at least two words in the square brackets, such as <code>Green tree with red apples</code>."), VALID],
   "solution": L("# My Drawings", "", "![Smiling blue robot](robot.png)", "", "![Green tree with red apples](tree.png)")},
  {"type": "code", "title": "Your turn: picture of the day", "pictures": True,
   "html": "<p>Finish this page:</p><ul><li>Add one picture. Use <code>sunset.jpg</code>, <code>tree.png</code>, <code>robot.png</code> or <code>rocket.png</code>, or press <strong>Add picture</strong> to use your own.</li>"
           "<li>Describe it in the alt text, in at least <strong>three</strong> words.</li><li>Under it, write one sentence about it.</li></ul><p>Do not use a photo of yourself or your friends.</p>",
   "starter": L("# Picture of the Day", ""),
   "hint": "For example: ![Orange sun over a dark sea](sunset.jpg). Then leave a blank line and write your sentence.",
   "checks": [ONE_TITLE, count("img[src]", "Has a picture", "Write <code>!</code>, then the alt text in square brackets, then the file name in round brackets."),
              typed(r"!\[\s*[^\[\]\s]+\s+[^\[\]\s]+\s+[^\[\]\s]+", "The alt text has at least three words", "Say what is in the picture, in three words or more."),
              typed(r"!\[[^\[\]]*\](?:\([^()\n]*\)|\[[^\[\]\n]*\]).*\n(?:[ \t]*\n)*[ \t]*[^\s!\[#]", "Has a sentence under the picture", "Leave a blank line under the picture, then write a sentence."), VALID],
   "solution": L("# Picture of the Day", "", "![Orange sun over a dark sea](sunset.jpg)", "", "A small boat sails home.")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "reference-links", "title": "Reference Links",
 "summary": "Keep long web addresses at the bottom of your text, so the sentences are easy to read.",
 "steps": [
  {"type": "learn", "title": "Move the address out of the way",
   "html": "<p>A long address in the middle of a sentence makes your Markdown hard to read. A <strong>reference link</strong> uses a short <strong>label</strong> instead.</p><!--term--><!--term-->"
           "<p>The address goes on its own line, called an <strong>address line</strong>. Most people put these lines at the bottom.</p><!--term-->"
           "<p>Look closely: the label is in <strong>square</strong> brackets, not round ones.</p>",
   "terms": [T["Reference link"], T["Label"], T["Address line"]],
   "image": img("md-reference-link", ALT["reference"]),
   "code": L("Take the [night train][train].", "", f"[train]: {EX}/train"),
   "after": "<ul><li>Try it. The page shows a normal link, and the address line does not show.</li>"
            "<li>Add <code>Book the [train][train] early.</code> after the first sentence and press Run. Two links can use the same label.</li></ul>",
   "cheat": [{"code": f"[words][label]\n\n[label]: {EX}", "say": "The link uses a label. The address line holds the address."}]},
  quiz("In [city map][map], which part is the label?", ["map", "city map", "city", "[city map][map]"], 1, "The label is in the second pair of square brackets. The first pair holds the words people click."),
  {"type": "learn", "title": "Make the label match",
   "html": "<p>A reference link only works if Markdown can find the address line. Check three things:</p>"
           "<ul><li>The label is spelled the <strong>same</strong> in both places.</li><li>There is a <strong>colon</strong>, <code>:</code>, after the label in the address line.</li>"
           "<li>There is a <strong>blank line</strong> above the address lines.</li></ul>"
           "<p>If one of these is wrong, the brackets show on the page.</p>",
   "code": L("Read the [city map][maps].", "", f"[map]: {EX}/map"),
   "after": "<ul><li>Try it. The link says <code>maps</code>, but the address line says <code>map</code>.</li><li>Make the two labels match and press Run.</li></ul>",
   "cheat": [{"code": f"[map]: {EX}/map", "say": "Same label, a colon, a space, then the address."}],
   "remember": REM[4]},
  quiz(PREDICT, ["The words boat trip as a link, and no address", "The words boat trip as a link, with the address under them", "[boat trip][boat] with its brackets showing", "The word boat as a link"], 3,
       "The label boat matches the address line, so the link works. The address line does not show on the page.", predict=True, code=L("[boat trip][boat]", "", f"[boat]: {EX}")),
  {"type": "fill", "ask": "Complete the address line, so that the link works.",
   "code": L("See the [tide times][tide].", "", "[tide][[:]] [[https://]]example.com/tide"),
   "extra": ["!", ";", "#"],
   "explain": "The address line has the label, a colon, a space and then the full address."},
  true_false("You can use the same label for more than one link.", True, "All the links with that label go to the same address. If the address changes, you change it in one place."),
  {"type": "code", "title": "Spot the bug: two broken labels",
   "html": "<p><strong>hotel list</strong> and <strong>beach map</strong> should be links, but you can see their brackets. Fix the two address lines at the bottom.</p>",
   "starter": L("# Sandy Bay", "", "See the [hotel list][hotel].", "", "Print the [beach map][beach].", "", f"[hotels]: {EX}/hotel", "", f"[beach] {EX}/beach"),
   "hint": "Is the word hotel spelled the same in both places? What is missing after [beach] on the last line?",
   "checks": [count(f'a[href="{EX}/hotel"]', "hotel list is a link", "Make the label the same in both places: <code>[hotel]</code>.", text="hotel list"),
              count(f'a[href="{EX}/beach"]', "beach map is a link", "Put a colon after <code>[beach]</code> on the last line.", text="beach map"), VALID],
   "solution": L("# Sandy Bay", "", "See the [hotel list][hotel].", "", "Print the [beach map][beach].", "", f"[hotel]: {EX}/hotel", "", f"[beach]: {EX}/beach")},
  {"type": "code", "title": "Your turn: tidy the text",
   "html": "<p>The addresses make this text hard to read. Change <strong>both</strong> links to reference links:</p><ul><li>Give each link a short label.</li><li>Put the two address lines at the bottom.</li><li>Keep the words and addresses the same.</li></ul>",
   "starter": L("# Day Out", "", f"Visit the [castle]({EX}/old-castle).", "", f"Then eat at the [cafe]({EX}/lake-cafe)."),
   "hint": f"The first link can be [castle][castle]. Its address line is [castle]: {EX}/old-castle",
   "checks": [count(f'a[href="{EX}/old-castle"]', "castle is a link to the right page", f"Its address line needs <code>{EX}/old-castle</code>.", text="castle"),
              count(f'a[href="{EX}/lake-cafe"]', "cafe is a link to the right page", f"Its address line needs <code>{EX}/lake-cafe</code>.", text="cafe"),
              lacks(r"\]\(", "No address is inside a sentence", "Change each <code>(address)</code> to a label in square brackets."),
              typed(r"^ {0,3}\[[^\[\]^][^\[\]]*\]:[ \t]*\S", "Has two address lines", "At the bottom, write one line for each label, like <code>[cafe]: https://example.com/lake-cafe</code>.") | {"min": 2}, VALID],
   "solution": L("# Day Out", "", "Visit the [castle][castle].", "", "Then eat at the [cafe][cafe].", "", f"[castle]: {EX}/old-castle", f"[cafe]: {EX}/lake-cafe")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "jump-links", "title": "Jump Links",
 "summary": "Make links that jump to a heading on the same page, and build a contents list.",
 "steps": [
  {"type": "learn", "title": "Jump to a heading",
   "html": "<p>On a long page, a <strong>jump link</strong> takes the reader straight to a heading. It is a normal link, but the address starts with <code>#</code>.</p><!--term-->"
           "<p>To make the <strong>heading address</strong>, take the words of the heading:</p>"
           "<ol><li>Use small letters.</li><li>Leave out marks such as <code>?</code> and <code>!</code>.</li><li>Change each space to <code>-</code> and put <code>#</code> at the start.</li></ol><!--term-->",
   "terms": [T["Jump link"], T["Heading address"]],
   "image": img("md-heading-address", ALT["heading"]),
   "code": L("[Where to eat](#where-to-eat)", "", "## What to see", "", "The sea and the old castle.", "", "The museum is free.", "", "## Where to eat", "", "Try the fish cafe."),
   "after": "<ul><li>Try it, then click the link in the page. If the page is short, it may not move much.</li><li>Add a jump link to <code>What to see</code> at the top and press Run.</li></ul>",
   "cheat": [{"code": "[Where to eat](#where-to-eat)", "say": "A jump link to the heading Where to eat."}]},
  quiz("What is the heading address for ## My Best Photos!", ["#my-best-photos", "#My-Best-Photos!", "#my best photos", "##my-best-photos"], 2, "Use small letters, a dash for each space, no ! and only one # at the start."),
  {"type": "learn", "title": "Build a contents list",
   "html": "<p>A <strong>contents list</strong> is a bullet list of jump links near the top of a page. Readers can see what is on the page and go straight to the part they need.</p><!--term-->"
           "<p>If you change the words of a heading, its address changes too. Remember to fix the jump link.</p>"
           "<p>Jump links work on GitHub and in many other apps, but not in all of them. Test your links in the app you use.</p>",
   "terms": [T["Contents list"]],
   "image": img("md-jump-link", ALT["jump"]),
   "code": L("# Oakby", "", "- [What to see](#what-to-see)", "- [Where to eat](#food)", "", "## What to see", "", "The old mill.", "", "## Where to eat", "", "The lake cafe."),
   "after": "<ul><li>Try it. The yellow box says that no heading has the address <code>#food</code>.</li><li>Fix the second jump link and press Run.</li></ul>",
   "cheat": [{"code": "- [Shops](#shops)\n- [Parks](#parks)", "say": "A contents list: one jump link in each bullet."}],
   "remember": REM[5]},
  quiz("You change the heading ## Food to ## Where to eat. What else must you change?", ["The jump link's address", "The title of the page", "The size of the heading", "Nothing"], 0, "The heading address is now #where-to-eat, so a link to #food does not work."),
  quiz(PREDICT, ["One link and a heading, both saying Is it far?", "The words #is-it-far as a link", "[Is it far?](#is-it-far) as normal text", "Two headings that say Is it far?"], 1,
       "The link shows its words, and the heading is under it. The ? is not in the address.", predict=True, code=L("[Is it far?](#is-it-far)", "", "## Is it far?")),
  {"type": "fill", "ask": "Complete the jump link to the heading.",
   "code": L("[Get there]([[#]]how[[-]]to[[-]]get[[-]]there)", "", "## How to get there"),
   "extra": ["##", "_", "/"],
   "explain": "The address starts with one #. Each space in the heading becomes a dash."},
  true_false("The words of a jump link must be the same as the heading.", False, "The words can be different. Only the address must match the heading. It still helps readers if the words are close."),
  {"type": "code", "title": "Spot the bug: links that do not jump",
   "html": "<p>This contents list has <strong>two</strong> links that do not jump. Fix the links. Do not change the headings.</p>",
   "starter": L("# Pet Guide", "", "- [What to buy](#what to buy)", "- [Is it easy?](#Is-it-easy?)", "", "## What to buy", "", "Food and a bed.", "", "## Is it easy?", "", "No, but it is fun!"),
   "hint": "On line 3, change the spaces in the address to dashes. On line 4, use a small letter i and take the ? out of the address.",
   "checks": [count('li a[href="#what-to-buy"]', "What to buy jumps to its heading", "Write the address as <code>#what-to-buy</code>."),
              count('li a[href="#is-it-easy"]', "Is it easy? jumps to its heading", "Write the address as <code>#is-it-easy</code>, with no capital letter and no <code>?</code>."),
              has("h2", "What to buy", "The first heading is the same", "Keep the heading <code>## What to buy</code>."),
              has("h2", "Is it easy?", "The second heading is the same", "Keep the heading <code>## Is it easy?</code>"), VALID],
   "solution": L("# Pet Guide", "", "- [What to buy](#what-to-buy)", "- [Is it easy?](#is-it-easy)", "", "## What to buy", "", "Food and a bed.", "", "## Is it easy?", "", "No, but it is fun!")},
  {"type": "code", "title": "Your turn: add a contents list",
   "html": "<p>Under the title, add a contents list with a jump link to each of the <strong>three</strong> sections.</p>",
   "starter": L("# How to Camp", "", "## What to pack", "", "A tent and a torch.", "", "## Where to sleep", "", "Find flat ground.", "", "## Stay safe", "", "Tell an adult where you are."),
   "hint": "Start each line with a dash and a space. The first one is: - [What to pack](#what-to-pack)",
   "checks": [ONE_TITLE, count('h1 ~ * a[href="#what-to-pack"]', "Has a jump link to What to pack", "Write a link with the address <code>#what-to-pack</code>."),
              count('h1 ~ * a[href="#where-to-sleep"]', "Has a jump link to Where to sleep", "Write a link with the address <code>#where-to-sleep</code>."),
              count('h1 ~ * a[href="#stay-safe"]', "Has a jump link to Stay safe", "Write a link with the address <code>#stay-safe</code>."),
              count("h1 + ul > li:nth-child(3) a, h1 + p + ul > li:nth-child(3) a", "The links are in a bullet list under the title", "Put the three links in one list straight under the title. Start each line with <code>- </code>."),
              count("h2", "All three sections are still there", "Keep the three headings that start with <code>##</code>.", 3), VALID],
   "solution": L("# How to Camp", "", "- [What to pack](#what-to-pack)", "- [Where to sleep](#where-to-sleep)", "- [Stay safe](#stay-safe)", "", "## What to pack", "", "A tent and a torch.", "", "## Where to sleep", "", "Find flat ground.", "", "## Stay safe", "", "Tell an adult where you are.")},
 ]})

# ---------- Lesson 6 ----------
def part(name, rest):
    """A pattern for something inside one ## section of the text."""
    return r"^ {0,3}##[ \t]+" + name + r".*\n(?:(?! {0,3}##[ \t]).*\n)*?" + rest

BULLET = r" {0,1}[-*+][ \t]+\S.*\n"
MORE = r"(?:(?! {0,3}##[ \t]).*\n)*?"

lessons.append({"id": "section-3-quiz-and-project", "title": "Quiz and Project: Travel Guide",
 "summary": "Check what you know about links and pictures, then write a travel guide with a contents list.",
 "steps": [
  quiz("Which one is a link that works?", ["[Park](https://example.com)", "[Park] (https://example.com)", "(Park)[https://example.com]", "[Park](example.com)"], 2, "The words are in square brackets, the address is in round brackets with no space between them, and it starts with https://"),
  quiz("Which link words are best?", ["Train tickets", "Click here", "Here", "More"], 0, "Train tickets tells people where the link goes."),
  quiz("What does ! do in ![Snowy hill](hill.jpg)?", ["It shows the picture", "It makes the words bold", "It makes the picture bigger", "It opens a new page"], 1, "The ! turns a link into a picture. Without it, people see a link to the file."),
  quiz("Your page shows [map][city] with its brackets. What is wrong?", ["No address line has the label city", "The label needs a !", "The words need to be bold", "The link needs round brackets at both ends"], 3, "Markdown looks for an address line that starts with [city]: and does not find one."),
  quiz("What is the heading address for ## When to go?", ["#when-to-go", "#When-to-go?", "#when to go", "when-to-go"], 2, "Use small letters, a dash for each space, no ? and a # at the start."),
  true_false("Alt text should say what is in the picture.", True, "People who cannot see the picture hear these words, so they need to know what it shows."),
  {"type": "learn", "title": "Plan your travel guide",
   "html": "<p>Your project is a <strong>travel guide</strong> for a place you like. It can be real or made up. It needs links of three kinds: jump links, a normal link and a reference link.</p>"
           f"<p>You can use made-up addresses, such as <code>{EX}/menu</code>.</p>"
           "<p><strong>Stay safe:</strong> do not share your home address or a photo of yourself.</p>",
   "image": img("md-travel-plan", ALT["travel"]),
   "remember": REM[6]},
  {"type": "code", "title": "Project: Travel guide", "project": True, "pictures": True,
   "html": "<p>Write the guide. Do one job at a time, and press Run after each one.</p>"
           "<ol><li>Make the name of your place part of the title. Add three sections, in this order: <strong>What to see</strong>, <strong>Where to eat</strong> and <strong>How to get there</strong>.</li>"
           "<li>Under the title, add a contents list with a jump link to each section.</li>"
           "<li>In What to see, add a <strong>picture</strong> with alt text of at least two words. Use <code>sunset.jpg</code> or <code>tree.png</code>, or press <strong>Add picture</strong> to use your own.</li>"
           "<li>In What to see, write at least <strong>three</strong> bullets. Make part of one bullet <strong>bold</strong>.</li>"
           "<li>In Where to eat, add a link with good link words.</li>"
           "<li>In How to get there, add a <strong>reference link</strong>. Put its address line at the bottom of the page.</li></ol>",
   "starter": L("Name of my place"),
   "hint": f"The first jump link is - [What to see](#what-to-see). A picture is ![Sun setting over the sea](sunset.jpg). A reference link is [night train][train], with [train]: {EX}/train at the bottom.",
   "checks": [ONE_TITLE | {"label": "Job 1: Has one title"},
              lacks("name of my place", "Job 1: The title has the name of your place", "Change <code>Name of my place</code> to a title such as <code># Oakby Travel Guide</code>."),
              has("h2", "What to see", "Job 1: Has a section called What to see", "Add the line <code>## What to see</code>."),
              has("h2", "Where to eat", "Job 1: Has a section called Where to eat", "Add the line <code>## Where to eat</code>."),
              has("h2", "How to get there", "Job 1: Has a section called How to get there", "Add the line <code>## How to get there</code>."),
              count('h1 ~ :is(ul, ol) a[href="#what-to-see"]', "Job 2: The contents list has a jump link to What to see", "In a list under the title, add <code>- [What to see](#what-to-see)</code>."),
              count('h1 ~ :is(ul, ol) a[href="#where-to-eat"]', "Job 2: The contents list has a jump link to Where to eat", "In the same list, add a link with the address <code>#where-to-eat</code>."),
              count('h1 ~ :is(ul, ol) a[href="#how-to-get-there"]', "Job 2: The contents list has a jump link to How to get there", "In the same list, add a link with the address <code>#how-to-get-there</code>."),
              typed(part("What to see", r".*!\[\s*[^\[\]\s]+\s+[^\[\]\s]"), "Job 3: Has a picture with alt text in What to see", "Under <code>## What to see</code>, write <code>!</code>, then at least two words in square brackets, then the file name in round brackets."),
              typed(part("What to see", BULLET + (MORE + BULLET) * 2), "Job 4: Has at least three bullets in What to see", "Under <code>## What to see</code>, write three lines that start with <code>- </code>"),
              count("h2 ~ ul strong", "Job 4: Part of a bullet is bold", "Put <code>**</code> at both ends of some words in one bullet."),
              typed(part("Where to eat", r".*(?:^|[^!])\[[^\[\]]*\S[^\[\]]*\]\(\s*<?https?://"), "Job 5: Has a link in Where to eat", "Under <code>## Where to eat</code>, add a link like <code>[Fish Cafe menu](https://example.com/menu)</code>."),
              lacks(r"\[\s*(?:please\s+)?(?:click(?:\s+(?:here|this|me))?|here|link|this|this link|this page|read more|more)\s*\][(\[]", "Job 5: The link words say where the link goes", "Change the link words. Say what people will find, not <code>click here</code>."),
              typed(part("How to get there", r".*\[[^\[\]]*\S[^\[\]]*\]\[[^\[\]]+\]"), "Job 6: Has a reference link in How to get there", "Under <code>## How to get there</code>, add a link with a label, like <code>[night train][train]</code>."),
              typed(r"^ {0,3}\[[^\[\]^][^\[\]]*\]:[ \t]*\S", "Job 6: Has an address line", "At the bottom, leave a blank line, then add a line like <code>[train]: https://example.com/train</code>."),
              VALID],
   "solution": L("# Oakby Travel Guide", "", "- [What to see](#what-to-see)", "- [Where to eat](#where-to-eat)", "- [How to get there](#how-to-get-there)", "",
                 "## What to see", "", "![Sun setting over the sea](sunset.jpg)", "", "- **The beach**", "- The old mill", "- The park", "",
                 "## Where to eat", "", f"Read the [Fish Cafe menu]({EX}/menu).", "", "## How to get there", "", "Take the [night train][train].", "", f"[train]: {EX}/train")},
 ]})

if __name__ == "__main__":
    save(3, lessons)
