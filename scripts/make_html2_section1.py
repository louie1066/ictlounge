"""Builds content/html-course-2/section-1.json (HTML Course 2, Section 1 Lists). Run: python3 scripts/make_html2_section1.py"""
import json
from pathlib import Path

C2 = Path(__file__).resolve().parent.parent / "content" / "html-course-2"
VALID = {"type": "valid", "label": "Has no mistakes for Check your code to point out",
         "fail": "Check your code found a problem. Read the yellow box under your code to fix it."}


def img(name, alt):
    return {"src": f"html-course-2/{name}.svg", "alt": alt, "width": 640, "height": 480}


ALT = {
    "ul": "The code ul with three li items Pizza, Pasta and Salad, and the page it makes: three items, each with a bullet in front. ul starts and ends the list, and each li is one item.",
    "types": "Two lists side by side. ul, an unordered list, shows Football, Chess and Art club with bullets: the order does not matter. ol, an ordered list, shows Crack eggs, Whisk and Cook numbered 1, 2 and 3: the order matters. Both lists use li for every item.",
    "start": "Two numbered lists. ol start=\"5\" numbers Lion, Tiger and Bear as 5, 6 and 7: it starts at 5. ol reversed numbers Bronze, Silver and Gold as 3, 2 and 1: it counts down. reversed needs no value, and start needs a number.",
    "nested": "A tree of a nested list: a ul holds two li items, Fruit and Vegetables. Inside the Fruit item there is another ul with Apple and Pear. In the browser, Apple and Pear are indented under Fruit, then Vegetables follows. The inner list sits inside the Fruit item, so the browser moves it to the right.",
    "nestedcode": "The code of a nested list. Inside the li for Fruit, after the word Fruit, a second ul holds Apple and Pear. Then the inner ul is closed, and after it the closing li ends the Fruit item. Close the inner list before you close the item it sits in.",
    "dl": "A description list. dl holds pairs: dt is the word, such as Browser, and dd is its meaning, such as Shows web pages. The page shows each word with its meaning under it, moved to the right.",
    "choose": "A flowchart for choosing a list. Words and their meanings? Yes: use dl, for a glossary. No: does the order matter? Yes: use ol, for steps or rankings. No: use ul, for shopping or hobbies. ol and ul both hold li items.",
}

T = {
    "List": {"word": "List", "say": "Items written one under another. HTML has bulleted, numbered and description lists.", "eg": "<ul><li>Pizza</li></ul>", "mark": "<ul><li>Pizza</li></ul>"},
    "ul": {"word": "ul", "say": "Starts a bulleted list. The letters stand for unordered list. It needs a closing tag.", "eg": "<ul><li>Pizza</li></ul>", "mark": "<ul>"},
    "li": {"word": "li", "say": "One item in a list. The letters stand for list item. Every li goes inside a ul or an ol.", "eg": "<ul><li>Pizza</li></ul>", "mark": "<li>Pizza</li>"},
    "Bullet": {"word": "Bullet", "say": "The small dot in front of each item in a bulleted list. The browser draws it for you."},
    "ol": {"word": "ol", "say": "Starts a numbered list. The letters stand for ordered list. The browser adds the numbers.", "eg": "<ol><li>Crack the eggs</li></ol>", "mark": "<ol>"},
    "start": {"word": "start", "say": "An attribute of ol that sets the first number, such as <code>start=\"5\"</code>.", "eg": "<ol start=\"5\">", "mark": "start=\"5\""},
    "reversed": {"word": "reversed", "say": "An attribute of ol that makes the list count down. It needs no value.", "eg": "<ol reversed>", "mark": "reversed"},
    "Nested list": {"word": "Nested list", "say": "A list placed inside one item of another list. The browser moves it to the right.", "eg": "<li>Fruit<ul><li>Apple</li></ul></li>", "mark": "<ul><li>Apple</li></ul>"},
    "Indent": {"word": "Indent", "say": "Spaces at the start of a line. Indenting the inner list makes your code easy to read.", "eg": "    <li>Apple</li>", "mark": "    "},
    "dl": {"word": "dl", "say": "Starts a description list: words with what they mean, like a glossary.", "eg": "<dl><dt>Browser</dt><dd>Shows web pages.</dd></dl>", "mark": "<dl>"},
    "dt": {"word": "dt", "say": "The word being described. The letters stand for description term.", "eg": "<dt>Browser</dt>", "mark": "<dt>Browser</dt>"},
    "dd": {"word": "dd", "say": "The meaning of the word above it. The letters stand for description details. The browser moves it to the right.", "eg": "<dd>Shows web pages.</dd>", "mark": "<dd>Shows web pages.</dd>"},
    "Glossary": {"word": "Glossary", "say": "A list of words and their meanings, often at the end of a book."},
}

REM = {
    1: ["A bulleted list starts with <code>&lt;ul&gt;</code> and ends with <code>&lt;/ul&gt;</code>.",
        "Each item goes between <code>&lt;li&gt;</code> and <code>&lt;/li&gt;</code>.",
        "Use a bulleted list when the order of the items does not matter."],
    2: ["A numbered list uses <code>&lt;ol&gt;</code> instead of <code>&lt;ul&gt;</code>. The items are still <code>&lt;li&gt;</code>.",
        "Use a numbered list when the order matters, like the steps of a recipe.",
        "<code>start=\"5\"</code> begins the count at 5. <code>reversed</code> counts down."],
    3: ["Put the inner list inside an <code>&lt;li&gt;</code>, before its <code>&lt;/li&gt;</code>.",
        "Close the inner list before you close the item it sits in.",
        "Indent the inner list so you can see which item it belongs to."],
    4: ["A description list goes between <code>&lt;dl&gt;</code> and <code>&lt;/dl&gt;</code>.",
        "Each word goes in a <code>&lt;dt&gt;</code>, and its meaning goes in the <code>&lt;dd&gt;</code> straight after it.",
        "One <code>&lt;dt&gt;</code> can have more than one <code>&lt;dd&gt;</code>."],
    5: ["Use <code>ul</code> when the order does not matter, <code>ol</code> when it does, and <code>dl</code> for words and their meanings.",
        "Every <code>&lt;li&gt;</code> goes inside a <code>&lt;ul&gt;</code> or an <code>&lt;ol&gt;</code>."],
}


def L(*lines):
    return list(lines)


lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "bulleted-lists", "title": "Bulleted Lists",
 "summary": "Make a bulleted list with the ul and li tags, for items where the order does not matter.",
 "steps": [
  {"type": "learn", "title": "Make a bulleted list",
   "html": "<p>A <strong>list</strong> shows items one under another. Shopping lists, rules and hobbies are all lists.</p><!--term-->"
           "<p>A bulleted list starts with the <strong>ul</strong> tag and ends with <code>&lt;/ul&gt;</code>.</p><!--term-->"
           "<p>Each item goes inside its own <strong>li</strong> tag.</p><!--term-->"
           "<p>The browser puts a <strong>bullet</strong> in front of every item. You do not type it.</p><!--term-->",
   "terms": [T["List"], T["ul"], T["li"], T["Bullet"]],
   "image": img("html2-list-ul", ALT["ul"]),
   "code": L("<h1>School Lunch</h1>", "<ul>", "  <li>Pizza</li>", "  <li>Pasta</li>", "  <li>Salad</li>", "</ul>"),
   "after": "<ul><li>Try it. Each li becomes one line with a bullet in front.</li><li>Add a fourth item, such as <code>&lt;li&gt;Soup&lt;/li&gt;</code>, before <code>&lt;/ul&gt;</code>, then press Run.</li><li>The two spaces before each li are only there to make the code easy to read.</li></ul>",
   "cheat": [{"code": "<ul>\n  <li>Pizza</li>\n</ul>", "say": "A bulleted list. ul goes around the whole list. Each li is one item."}]},
  {"type": "quiz", "ask": "Which tag goes around the whole bulleted list?",
   "options": ["<ul>", "<li>", "<list>", "<bl>"], "answer": 0,
   "explain": "<ul> starts the list and </ul> ends it. <li> is one item inside the list. <list> and <bl> are not HTML tags."},
  {"type": "learn", "title": "One li for every item",
   "html": "<p>Every item needs its own <code>&lt;li&gt;</code> and <code>&lt;/li&gt;</code>.</p><p>If you put two items in one li, the browser shows them on one line with one bullet.</p><p>A list can sit between paragraphs. The browser leaves a gap above and below it.</p>",
   "code": L("<h1>Pool Rules</h1>", "<p>Please follow these rules:</p>", "<ul>", "  <li>Walk, do not run.</li>", "  <li>Shower first.</li>", "  <li>Listen to the lifeguard.</li>", "</ul>", "<p>Have fun!</p>"),
   "after": "<ul><li>Try it. The list sits between the two paragraphs.</li><li>Now join two items into one li and press Run. Both rules share one bullet.</li></ul>",
   "cheat": [{"code": "<li>Shower first.</li>", "say": "One item. Close it with </li> before the next item starts."}],
   "remember": REM[1]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": L("<ul>", "  <li>Red</li>", "  <li>Blue</li>", "</ul>", "<p>Green</p>"),
   "options": ["Red and Blue with bullets, then Green with no bullet", "Red, Blue and Green, all with bullets", "Red, Blue and Green on one line", "Only Green, because it is a paragraph"],
   "answer": 0, "explain": "Only the items inside the ul get bullets. Green is a paragraph after the list, so it has no bullet."},
  {"type": "fill", "ask": "Complete the bulleted list of pets.",
   "code": L("[[<ul>]]", "  <li>Cat[[</li>]]", "  [[<li>]]Dog</li>", "[[</ul>]]"),
   "extra": ["<ol>", "<list>", "</li >"],
   "explain": "The list starts with <ul> and ends with </ul>. Each item starts with <li> and ends with </li>."},
  {"type": "code", "title": "Spot the bug: the wrong closing tag",
   "html": "<p>This list should end with the right closing tag, but Check your code says the list is never closed. Look at the last line and fix it.</p>",
   "starter": L("<h1>Things to Pack</h1>", "<ul>", "  <li>Sun hat</li>", "  <li>Water bottle</li>", "  <li>Snacks</li>", "</ol>"),
   "hint": "A list that starts with <ul> must end with </ul>. Change </ol> to </ul>.",
   "checks": [
     {"type": "code_lacks", "pattern": "</ol>", "label": "The list ends with </ul>", "fail": "The list starts with <ul>, so it must end with </ul>, not </ol>."},
     {"type": "count", "selector": "ul > li", "min": 3, "label": "Keeps all three items", "fail": "Keep the three items: Sun hat, Water bottle and Snacks."},
     VALID],
   "solution": L("<h1>Things to Pack</h1>", "<ul>", "  <li>Sun hat</li>", "  <li>Water bottle</li>", "  <li>Snacks</li>", "</ul>")},
  {"type": "code", "title": "Your turn: my hobbies",
   "html": "<p>Make a page about your hobbies. Your page needs:</p><ul><li>a main heading</li><li>a bulleted list with at least <strong>four</strong> hobbies</li></ul>",
   "starter": L("<h1>My Hobbies</h1>", "<ul>", "  <li>Football</li>", "</ul>"),
   "hint": "Add three more items before </ul>. Each one starts with <li> and ends with </li>.",
   "checks": [
     {"type": "has", "selector": "h1", "label": "Has a main heading (h1)", "fail": "Add a main heading with <h1> and </h1>."},
     {"type": "count", "selector": "ul > li", "min": 4, "label": "Has a bulleted list with at least four items", "fail": "Your ul needs at least four <li> items."},
     VALID],
   "solution": L("<h1>My Hobbies</h1>", "<ul>", "  <li>Football</li>", "  <li>Drawing</li>", "  <li>Chess</li>", "  <li>Swimming</li>", "</ul>")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "numbered-lists", "title": "Numbered Lists",
 "summary": "Make a numbered list with ol when the order matters, and change the numbers with start and reversed.",
 "steps": [
  {"type": "learn", "title": "Make a numbered list",
   "html": "<p>Some lists have an order: the steps of a recipe, or the top 3 in a race. For these, use a numbered list.</p>"
           "<p>A numbered list starts with the <strong>ol</strong> tag. The items are still <code>&lt;li&gt;</code>, just like in a bulleted list.</p><!--term-->"
           "<p>The browser writes the numbers for you. If you move an item, the numbers change by themselves.</p>",
   "terms": [T["ol"]],
   "image": img("html2-list-types", ALT["types"]),
   "code": L("<h1>Scrambled Eggs</h1>", "<ol>", "  <li>Crack the eggs into a bowl.</li>", "  <li>Whisk them with a fork.</li>", "  <li>Cook them in a pan.</li>", "</ol>"),
   "after": "<ul><li>Try it. The browser numbers the steps 1, 2 and 3.</li><li>Move the last step to the top and press Run. The numbers stay in order.</li><li>Change <code>ol</code> to <code>ul</code> in both tags. The numbers turn into bullets.</li></ul>",
   "cheat": [{"code": "<ol>\n  <li>Crack the eggs.</li>\n</ol>", "say": "A numbered list. The browser adds the numbers."}]},
  {"type": "quiz", "ask": "When should you use a numbered list instead of a bulleted list?",
   "options": ["When the order of the items matters", "When the list has more than five items", "When the items are long sentences", "When the list is at the top of the page"],
   "answer": 0, "explain": "Use ol when the order matters, like steps or a ranking. The number of items, how long they are and where the list sits do not matter."},
  {"type": "learn", "title": "Start at another number",
   "html": "<p>An ol starts at 1. The <strong>start</strong> attribute gives it a different first number.</p><!--term-->"
           "<p>The <strong>reversed</strong> attribute makes the list count down, which is handy for a countdown or a top 3.</p><!--term-->"
           "<p>reversed has no value. You just write the word inside the opening tag.</p>",
   "terms": [T["start"], T["reversed"]],
   "image": img("html2-list-start-reversed", ALT["start"]),
   "code": L("<h2>Part 2 of the story</h2>", "<ol start=\"4\">", "  <li>The rocket lands.</li>", "  <li>The door opens.</li>", "</ol>", "<h2>Medals</h2>", "<ol reversed>", "  <li>Bronze</li>", "  <li>Silver</li>", "  <li>Gold</li>", "</ol>"),
   "after": "<ul><li>Try it. The first list goes 4, 5. The second list goes 3, 2, 1.</li><li>Change start to 10 and press Run.</li></ul>",
   "cheat": [{"code": "<ol start=\"4\">", "say": "A numbered list that starts at 4."}, {"code": "<ol reversed>", "say": "A numbered list that counts down."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict the numbers this list shows. Choose your answer, then run it to check.",
   "code": L("<ol start=\"7\">", "  <li>Monday</li>", "  <li>Tuesday</li>", "</ol>"),
   "options": ["7 and 8", "1 and 2", "7 and 7", "6 and 7"],
   "answer": 0, "explain": "start=\"7\" makes the first number 7. The next item is one more, so it is 8."},
  {"type": "fill", "ask": "Make a countdown list that goes 3, 2, 1.",
   "code": L("<[[ol]] [[reversed]]>", "  <li>Ready</li>", "  <li>Steady</li>", "  <li>Go!</li>", "</[[ol]]>"),
   "extra": ["ul", "start", "down"],
   "explain": "A countdown is a numbered list, so it uses ol. The reversed attribute makes it count down. The closing tag must match: </ol>."},
  {"type": "code", "title": "Spot the bug: numbers twice",
   "html": "<p>This list shows every number twice, like <strong>1. 1. Wake up</strong>. The browser already numbers an ol. Delete the numbers typed at the start of each item.</p>",
   "starter": L("<h1>My Morning</h1>", "<ol>", "  <li>1. Wake up</li>", "  <li>2. Get dressed</li>", "  <li>3. Eat breakfast</li>", "</ol>"),
   "hint": "Change <li>1. Wake up</li> to <li>Wake up</li>, and do the same for the other two items.",
   "checks": [
     {"type": "code_lacks", "pattern": "<li>\\s*\\d+\\s*[.)]", "label": "No item starts with a typed number", "fail": "Delete the number and dot at the start of each item. The browser adds the numbers."},
     {"type": "count", "selector": "ol > li", "min": 3, "label": "Keeps all three steps", "fail": "Keep the three steps in the ol."},
     VALID],
   "solution": L("<h1>My Morning</h1>", "<ol>", "  <li>Wake up</li>", "  <li>Get dressed</li>", "  <li>Eat breakfast</li>", "</ol>")},
  {"type": "code", "title": "Your turn: a top 3 countdown",
   "html": "<p>Make a countdown of your top 3 films, books or games. Your page needs:</p><ul><li>a main heading</li><li>a numbered list with <strong>three</strong> items</li><li>the list counting down 3, 2, 1, with your favourite last</li></ul>",
   "starter": L("<h1>My Top 3 Games</h1>", "<ol>", "  <li></li>", "</ol>"),
   "hint": "Add reversed inside the opening tag: <ol reversed>. Then write three items, each in its own li.",
   "checks": [
     {"type": "has", "selector": "h1", "label": "Has a main heading (h1)", "fail": "Add a main heading with <h1> and </h1>."},
     {"type": "count", "selector": "ol > li", "min": 3, "max": 3, "text": "", "label": "Has a numbered list with three items", "fail": "Your ol needs exactly three <li> items."},
     {"type": "attr", "selector": "ol", "name": "reversed", "label": "The list counts down (reversed)", "fail": "Add reversed to the opening tag: <ol reversed>."},
     {"type": "code_lacks", "pattern": "<li>\\s*</li>", "label": "Every item has words in it", "fail": "Write a name in every item. An empty <li></li> shows a number with nothing next to it."},
     VALID],
   "solution": L("<h1>My Top 3 Games</h1>", "<ol reversed>", "  <li>Chess</li>", "  <li>Minecraft</li>", "  <li>Mario Kart</li>", "</ol>")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "nested-lists", "title": "Lists Inside Lists",
 "summary": "Put a list inside an item of another list to show smaller items under a bigger one.",
 "steps": [
  {"type": "learn", "title": "A list inside a list",
   "html": "<p>Sometimes an item has smaller items of its own. A shopping list can have <strong>Fruit</strong>, with Apple and Pear under it.</p>"
           "<p>To do this, put a whole new list inside the Fruit item. This is a <strong>nested list</strong>.</p><!--term-->"
           "<p>The browser moves the inner list to the right and gives it a different bullet, so you can see where it belongs.</p>",
   "terms": [T["Nested list"]],
   "image": img("html2-list-nested", ALT["nested"]),
   "code": L("<h1>Shopping</h1>", "<ul>", "  <li>Fruit", "    <ul>", "      <li>Apple</li>", "      <li>Pear</li>", "    </ul>", "  </li>", "  <li>Vegetables</li>", "</ul>"),
   "after": "<ul><li>Try it. Apple and Pear sit under Fruit, moved to the right.</li><li>The inner list has a hollow bullet, so it looks different from the outer list.</li></ul>",
   "cheat": [{"code": "<li>Fruit\n  <ul>\n    <li>Apple</li>\n  </ul>\n</li>", "say": "A nested list: the inner ul goes inside the li, before </li>."}]},
  {"type": "quiz", "ask": "Where does the inner list go?",
   "options": ["Inside an li, before its </li>", "After the </ul> of the outer list", "Between two li items, outside both", "Inside the <head>"],
   "answer": 0, "explain": "The inner list belongs to one item, so it goes inside that item's li, before </li>. A list between two li items is not inside any item."},
  {"type": "learn", "title": "Close the inner list first",
   "html": "<p>Close tags in the opposite order to the one you opened them. The inner list closes with <code>&lt;/ul&gt;</code> first, then the item closes with <code>&lt;/li&gt;</code>.</p>"
           "<p>Indent the inner list with extra spaces. The browser ignores the spaces, but they show you which item the list belongs to.</p><!--term-->"
           "<p>You can mix lists: a numbered list of steps can have a bulleted list inside one step.</p>",
   "terms": [T["Indent"]],
   "image": img("html2-list-nested-code", ALT["nestedcode"]),
   "code": L("<h1>Make a Sandwich</h1>", "<ol>", "  <li>Get the bread.</li>", "  <li>Add the filling:", "    <ul>", "      <li>cheese</li>", "      <li>tomato</li>", "    </ul>", "  </li>", "  <li>Cut it in half.</li>", "</ol>"),
   "after": "<ul><li>Try it. Step 2 has a bulleted list inside it.</li><li>The numbers carry on to 3 after the inner list.</li></ul>",
   "cheat": [{"code": "    </ul>\n  </li>", "say": "Close the inner list, then close the item it sits in."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict which items are moved to the right. Choose your answer, then run it to check.",
   "code": L("<ul>", "  <li>Pets", "    <ul>", "      <li>Cat</li>", "      <li>Dog</li>", "    </ul>", "  </li>", "  <li>Farm animals</li>", "</ul>"),
   "options": ["Cat and Dog", "Pets and Farm animals", "Only Farm animals", "All four items"],
   "answer": 0, "explain": "Cat and Dog are in the inner list inside the Pets item, so they are moved to the right. Pets and Farm animals are in the outer list."},
  {"type": "fill", "ask": "Put Rain and Snow in a list inside the Weather item.",
   "code": L("<ul>", "  <li>Weather", "    [[<ul>]]", "      <li>Rain</li>", "      <li>Snow</li>", "    [[</ul>]]", "  [[</li>]]", "  <li>Seasons</li>", "</ul>"),
   "extra": ["<li>", "</ol>"],
   "explain": "The inner list starts with <ul> and ends with </ul>. Then </li> closes the Weather item, after the inner list."},
  {"type": "code", "title": "Spot the bug: a list outside its item",
   "html": "<p>The inner list should belong to the Drinks item, but it sits after <code>&lt;/li&gt;</code>, outside every item. Check your code points to it. Move it inside the Drinks item.</p>",
   "starter": L("<h1>Cafe Menu</h1>", "<ul>", "  <li>Drinks</li>", "  <ul>", "    <li>Juice</li>", "    <li>Milk</li>", "  </ul>", "  <li>Cakes</li>", "</ul>"),
   "hint": "Delete the </li> after Drinks. Put </li> after the inner </ul> instead.",
   "checks": [
     {"type": "has", "selector": "ul > li > ul", "label": "The inner list is inside an item", "fail": "Move the inner ul inside the Drinks li, before its </li>."},
     {"type": "count", "selector": "li li", "min": 2, "label": "The inner list keeps Juice and Milk", "fail": "Keep Juice and Milk in the inner list."},
     VALID],
   "solution": L("<h1>Cafe Menu</h1>", "<ul>", "  <li>Drinks", "    <ul>", "      <li>Juice</li>", "      <li>Milk</li>", "    </ul>", "  </li>", "  <li>Cakes</li>", "</ul>")},
  {"type": "code", "title": "Your turn: a packing list",
   "html": "<p>Make a packing list for a trip. Your page needs:</p><ul><li>a main heading</li><li>a bulleted list with at least <strong>two</strong> items, such as Clothes and Games</li><li>a list inside <strong>each</strong> of those items, with at least two things in it</li></ul>",
   "starter": L("<h1>Packing for Camp</h1>", "<ul>", "  <li>Clothes</li>", "  <li>Games</li>", "</ul>"),
   "hint": "Delete </li> after Clothes. Write <ul>, two li items and </ul>, then </li>. Do the same for Games.",
   "checks": [
     {"type": "has", "selector": "h1", "label": "Has a main heading (h1)", "fail": "Add a main heading with <h1> and </h1>."},
     {"type": "count", "selector": "body > ul > li > ul", "min": 2, "label": "Two items each have a list inside", "fail": "Put an inner list inside at least two items of the outer list."},
     {"type": "count", "selector": "li li", "min": 4, "label": "The inner lists have at least four things in all", "fail": "Give each inner list at least two li items."},
     VALID],
   "solution": L("<h1>Packing for Camp</h1>", "<ul>", "  <li>Clothes", "    <ul>", "      <li>Jumper</li>", "      <li>Socks</li>", "    </ul>", "  </li>", "  <li>Games", "    <ul>", "      <li>Cards</li>", "      <li>Frisbee</li>", "    </ul>", "  </li>", "</ul>")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "description-lists", "title": "Description Lists",
 "summary": "Write words and their meanings with dl, dt and dd, to make a mini glossary.",
 "steps": [
  {"type": "learn", "title": "Words and their meanings",
   "html": "<p>A <strong>glossary</strong> is a list of words with what they mean.</p><!--term-->"
           "<p>HTML has a list just for this, the description list. It starts with the <strong>dl</strong> tag.</p><!--term-->"
           "<p>Inside it, each word goes in a <strong>dt</strong> tag.</p><!--term-->"
           "<p>The meaning goes in a <strong>dd</strong> tag straight after the word. There are no bullets or numbers.</p><!--term-->",
   "terms": [T["Glossary"], T["dl"], T["dt"], T["dd"]],
   "image": img("html2-list-dl", ALT["dl"]),
   "code": L("<h1>Web Words</h1>", "<dl>", "  <dt>Browser</dt>", "  <dd>A program that shows web pages.</dd>", "  <dt>Tag</dt>", "  <dd>A word in angle brackets that tells the browser what to do.</dd>", "</dl>"),
   "after": "<ul><li>Try it. Each word is on its own line, and its meaning sits under it, moved to the right.</li><li>Add a third pair for <strong>Hyperlink</strong>, with a dt and a dd, then press Run.</li></ul>",
   "cheat": [{"code": "<dl>\n  <dt>Browser</dt>\n  <dd>Shows web pages.</dd>\n</dl>", "say": "A description list: dt is the word, dd is its meaning."}]},
  {"type": "quiz", "ask": "In a description list, which tag holds the meaning of a word?",
   "options": ["<dd>", "<dt>", "<dl>", "<li>"],
   "answer": 0, "explain": "<dd> holds the meaning. <dt> holds the word, <dl> goes around the whole list, and <li> is only used in ul and ol."},
  {"type": "learn", "title": "One word, two meanings",
   "html": "<p>Some words have more than one meaning. A dt can have two dd tags after it, one for each meaning.</p><p>Keep the pairs in order: a word, then its meaning, then the next word.</p>",
   "code": L("<h1>Tricky Words</h1>", "<dl>", "  <dt>Mouse</dt>", "  <dd>A small animal with a long tail.</dd>", "  <dd>A device you move to point at things on a screen.</dd>", "  <dt>Bug</dt>", "  <dd>A mistake in a program.</dd>", "</dl>"),
   "after": "<ul><li>Try it. Mouse has two meanings, each in its own dd.</li><li>Give Bug a second meaning: a small insect.</li></ul>",
   "cheat": [{"code": "<dt>Mouse</dt>\n<dd>An animal.</dd>\n<dd>A device.</dd>", "say": "One word with two meanings: one dt, then two dd."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict how this page looks. Choose your answer, then run it to check.",
   "code": L("<dl>", "  <dt>Pixel</dt>", "  <dd>A tiny dot of colour on a screen.</dd>", "</dl>"),
   "options": ["Pixel, then its meaning on the next line, moved to the right", "Pixel and its meaning on one line", "Pixel with a bullet in front", "1. Pixel, then 2. its meaning"],
   "answer": 0, "explain": "A description list puts the meaning on its own line under the word, moved to the right. It has no bullets or numbers."},
  {"type": "fill", "ask": "Complete the description list.",
   "code": L("<[[dl]]>", "  <[[dt]]>Byte</dt>", "  <dd>Eight bits.</[[dd]]>", "</dl>"),
   "extra": ["ul", "li", "dx"],
   "explain": "The list is dl. The word goes in dt and its meaning in dd. Each closing tag matches its opening tag."},
  {"type": "code", "title": "Spot the bug: a word closed the wrong way",
   "html": "<p>Check your code says something is wrong in this glossary. Look at how the word <strong>Mouse</strong> is closed, and fix it.</p>",
   "starter": L("<h1>Computer Words</h1>", "<dl>", "  <dt>Mouse</dd>", "  <dd>A device you move to point at the screen.</dd>", "  <dt>Keyboard</dt>", "  <dd>Keys you press to type.</dd>", "</dl>"),
   "hint": "A word opened with <dt> must close with </dt>.",
   "checks": [
     {"type": "count", "selector": "dl > dt", "min": 2, "label": "Has two words in dt tags", "fail": "Keep the two words, Mouse and Keyboard, each in its own dt."},
     {"type": "count", "selector": "dl > dd", "min": 2, "label": "Has two meanings in dd tags", "fail": "Keep a dd with a meaning after each word."},
     VALID],
   "solution": L("<h1>Computer Words</h1>", "<dl>", "  <dt>Mouse</dt>", "  <dd>A device you move to point at the screen.</dd>", "  <dt>Keyboard</dt>", "  <dd>Keys you press to type.</dd>", "</dl>")},
  {"type": "code", "title": "Your turn: a sports glossary",
   "html": "<p>Make a glossary for a sport you know. Your page needs:</p><ul><li>a main heading</li><li>a description list with at least <strong>three</strong> words</li><li>a meaning in a dd for each word</li></ul>",
   "starter": L("<h1>Football Words</h1>", "<dl>", "  <dt>Goal</dt>", "</dl>"),
   "hint": "Write the meaning of Goal in a dd straight after its dt. Then add two more dt and dd pairs.",
   "checks": [
     {"type": "has", "selector": "h1", "label": "Has a main heading (h1)", "fail": "Add a main heading with <h1> and </h1>."},
     {"type": "count", "selector": "dl > dt", "min": 3, "label": "Has at least three words (dt)", "fail": "Write at least three words, each in its own <dt>."},
     {"type": "count", "selector": "dl > dd", "min": 3, "label": "Has at least three meanings (dd)", "fail": "Write a meaning in a <dd> after each word."},
     VALID],
   "solution": L("<h1>Football Words</h1>", "<dl>", "  <dt>Goal</dt>", "  <dd>When the ball goes into the net.</dd>", "  <dt>Corner</dt>", "  <dd>A kick taken from a corner of the pitch.</dd>", "  <dt>Offside</dt>", "  <dd>When a player is too far forward as the ball is passed to them.</dd>", "</dl>")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about lists, then build a top 5 page and try an exam-style task.",
 "certificate": False,
 "steps": [
  {"type": "learn", "title": "Section 1 review",
   "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a top 5 page.</li><li>Try the Exam corner: a task worded like an IGCSE ICT exam question.</li></ol><p>Use the flowchart to choose the right list.</p>",
   "image": img("html2-list-choose", ALT["choose"]),
   "remember": REM[5]},
  {"type": "quiz", "ask": "Which tag starts a numbered list?", "options": ["<ol>", "<ul>", "<nl>", "<li>"], "answer": 0,
   "explain": "ol stands for ordered list, and the browser numbers its items. ul makes bullets, li is one item, and nl is not an HTML tag."},
  {"type": "quiz", "ask": "True or false? You must type the numbers in a numbered list yourself.", "options": ["True", "False"], "answer": 1,
   "explain": "The browser adds the numbers. If you type them as well, each number shows twice."},
  {"type": "quiz", "ask": "Which list is best for the steps to plant a seed?", "options": ["A numbered list (ol)", "A bulleted list (ul)", "A description list (dl)", "One long paragraph"], "answer": 0,
   "explain": "The steps must be done in order, so a numbered list fits best."},
  {"type": "quiz", "predict": True, "ask": "Predict the numbers this list shows. Choose your answer, then run it to check.",
   "code": L("<ol reversed>", "  <li>Pack</li>", "  <li>Lock</li>", "</ol>"),
   "options": ["2, then 1", "1, then 2", "0, then 1", "Bullets, no numbers"], "answer": 0,
   "explain": "reversed makes the list count down. It has two items, so it goes 2, then 1."},
  {"type": "quiz", "ask": "In a description list, what comes straight after a <dt>?", "options": ["A <dd> with the meaning", "An <li> with the meaning", "A <dl> with the meaning", "Nothing: a dt is on its own"], "answer": 0,
   "explain": "Each word in a dt is followed by its meaning in a dd."},
  {"type": "quiz", "ask": "Where must the inner list of a nested list go?", "options": ["Inside an li, before its </li>", "Straight after <ul>, before the first li", "After </ul>", "In its own dl"], "answer": 0,
   "explain": "The inner list belongs to one item, so it goes inside that li, before </li>."},
  {"type": "fill", "ask": "Make a numbered list that starts at 3.",
   "code": L("<ol [[start]]=\"3\">", "  <[[li]]>Bake</li>", "  <li>Cool</li>", "</[[ol]]>"),
   "extra": ["ul", "begin", "reversed"],
   "explain": "start=\"3\" sets the first number. Each item is an li, and the closing tag matches the opening one: </ol>."},
  {"type": "fill", "ask": "Put Paris inside the France item as a nested list.",
   "code": L("<ul>", "  <li>France", "    <[[ul]]>", "      <li>Paris</li>", "    </ul>", "  </[[li]]>", "  <li>Spain</li>", "</ul>"),
   "extra": ["dl", "ol", "dd"],
   "explain": "The inner list starts with <ul> inside the France item. After the inner list closes, </li> closes the France item."},
  {"type": "code", "title": "Project: my top 5", "project": True,
   "html": "<p>Make a page about your top 5 of something you like: animals, songs, places, foods or games. Your page must have:</p><ul><li>a main heading</li><li>a <strong>numbered list</strong> with your <strong>five</strong> favourites</li><li>a <strong>nested list</strong> inside at least one item, with two facts about it</li><li>a short paragraph</li><li>a <strong>description list</strong> that explains at least <strong>two</strong> words from your page</li></ul><p><strong>Extra challenge:</strong> make the list count down with <code>reversed</code>, so your number 1 is last.</p>",
   "starter": L("<h1>My Top 5</h1>", "<!-- Numbered list of five favourites -->", "<!-- A nested list of two facts inside one item -->", "<!-- A short paragraph -->", "<!-- A description list: two words and their meanings -->"),
   "hint": "Build one part at a time and press Run after each part. Put the nested list inside an li, before its </li>.",
   "checks": [
     {"type": "has", "selector": "h1", "label": "Has a main heading (h1)", "fail": "Add a main heading with <h1> and </h1>."},
     {"type": "count", "selector": "body > ol > li", "min": 5, "max": 5, "label": "Has a numbered list with five items", "fail": "Your numbered list (ol) needs exactly five <li> items."},
     {"type": "count", "selector": "ol > li > ul > li, ol > li > ol > li", "min": 2, "label": "One item has a nested list with two facts", "fail": "Put a list with two li items inside one of your five items, before its </li>."},
     {"type": "has", "selector": "p", "label": "Has a paragraph", "fail": "Add a short paragraph with <p> and </p>."},
     {"type": "count", "selector": "dl > dt", "min": 2, "label": "The description list has at least two words", "fail": "Write at least two words, each in a <dt> inside a <dl>."},
     {"type": "count", "selector": "dl > dd", "min": 2, "label": "Each word has a meaning", "fail": "Write a meaning in a <dd> after each word."},
     VALID],
   "solution": L("<h1>My Top 5 Animals</h1>", "<ol reversed>", "  <li>Penguin</li>", "  <li>Dolphin</li>", "  <li>Owl", "    <ul>", "      <li>It can turn its head a long way.</li>", "      <li>It hunts at night.</li>", "    </ul>", "  </li>", "  <li>Tiger</li>", "  <li>Elephant</li>", "</ol>", "<p>I like animals that are clever or strong.</p>", "<dl>", "  <dt>Nocturnal</dt>", "  <dd>Awake and active at night.</dd>", "  <dt>Mammal</dt>", "  <dd>An animal that feeds its babies milk.</dd>", "</dl>")},
  {"type": "code", "title": "Exam corner: the mountains page", "exam": True,
   "html": "<p>The webpage <strong>MOUNTAINS.HTML</strong> is open in the editor.</p><ol><li>Replace the text <strong>list here</strong> with the five mountains below, in this order, as a <strong>numbered list</strong>:<br>Mount Everest, K2, Kangchenjunga, Lhotse, Makalu</li><li>Inside the item <strong>Mount Everest</strong>, add a <strong>bulleted list</strong> with these two items:<br>8,849 metres high<br>On the border of Nepal and China</li><li>After the numbered list, add a <strong>description list</strong>. Use the term <strong>Summit</strong> with the description <strong>The highest point of a mountain.</strong></li><li>Save the webpage.</li></ol>",
   "starter": L("<!DOCTYPE html>", "<html>", "  <head>", "    <title>The highest mountains</title>", "  </head>", "  <body>", "    <h1>The five highest mountains</h1>", "    <p>list here</p>", "  </body>", "</html>"),
   "hint": "Delete the paragraph <p>list here</p> and write <ol> with five li items in its place. The bulleted list goes inside the first li, before its </li>.",
   "checks": [
     {"type": "code_lacks", "pattern": "list here", "label": "The text \"list here\" is replaced", "fail": "Delete the text list here and its paragraph."},
     {"type": "count", "selector": "body > ol > li", "min": 5, "max": 5, "label": "A numbered list has the five mountains", "fail": "Write the five mountains as five li items inside one <ol>."},
     {"type": "has", "selector": "ol > li:first-child", "text": "Mount Everest", "label": "Mount Everest is first", "fail": "Keep the mountains in the order given: Mount Everest first."},
     {"type": "has", "selector": "ol > li:last-child", "text": "Makalu", "label": "Makalu is last", "fail": "Keep the mountains in the order given: Makalu last."},
     {"type": "count", "selector": "ol > li:first-child > ul > li", "min": 2, "max": 2, "label": "Mount Everest has a bulleted list with two items", "fail": "Inside the Mount Everest item, add a <ul> with the two facts, each in its own li."},
     {"type": "has", "selector": "ol > li:first-child li", "text": "8,849 metres high", "label": "The height is written exactly", "fail": "Write the first fact exactly as given: 8,849 metres high."},
     {"type": "has", "selector": "dl > dt", "text": "Summit", "label": "The description list has the term Summit", "fail": "Add <dl> with <dt>Summit</dt> after the numbered list."},
     {"type": "has", "selector": "dl > dd", "text": "The highest point of a mountain.", "label": "Summit has its description", "fail": "Add <dd>The highest point of a mountain.</dd> straight after the dt."},
     VALID],
   "solution": L("<!DOCTYPE html>", "<html>", "  <head>", "    <title>The highest mountains</title>", "  </head>", "  <body>", "    <h1>The five highest mountains</h1>", "    <ol>", "      <li>Mount Everest", "        <ul>", "          <li>8,849 metres high</li>", "          <li>On the border of Nepal and China</li>", "        </ul>", "      </li>", "      <li>K2</li>", "      <li>Kangchenjunga</li>", "      <li>Lhotse</li>", "      <li>Makalu</li>", "    </ol>", "    <dl>", "      <dt>Summit</dt>", "      <dd>The highest point of a mountain.</dd>", "    </dl>", "  </body>", "</html>")},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)
json.dump({"lessons": lessons}, open(C2 / "section-1.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "section-1.json", "a").write("\n")
print("lessons", len(lessons))
