"""Builds content/html-course-2/notes-1.json (Section 1 notes; key word cards and alt text come from make_html2_section1.py). Run: python3 scripts/make_html2_notes1.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section1 import T, ALT, C2, L   # noqa: E402  (also rewrites section-1.json, which is the same)


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-list-ul": "ul", "html2-list-types": "types", "html2-list-start-reversed": "start",
                                                           "html2-list-nested": "nested", "html2-list-nested-code": "nestedcode", "html2-list-dl": "dl",
                                                           "html2-list-choose": "choose"}[name]]}


concepts = [
 {"id": "bulleted-lists", "lesson": "bulleted-lists", "title": "Bulleted lists",
  "intro": "<p>A <strong>list</strong> shows items one under another. A bulleted list is for items where the order does not matter, such as hobbies, rules or a shopping list. It starts with the <strong>ul</strong> tag, and each item goes in an <strong>li</strong> tag. The browser draws a <strong>bullet</strong> in front of every item.</p>",
  "terms": terms("List", "ul", "li", "Bullet"),
  "steps": ["Type <code>&lt;ul&gt;</code> where the list should start.",
            "On the next line, type <code>&lt;li&gt;</code>, the first item, then <code>&lt;/li&gt;</code>.",
            "Add one li for every other item. Indent each li with two spaces so the code is easy to read.",
            "End the list with <code>&lt;/ul&gt;</code>.",
            "Press Run. Check that every item has its own bullet."],
  "images": [im("html2-list-ul")],
  "example": {"title": "class rules", "intro": "<p>Click <strong>Try it</strong>, then add a rule of your own and press Run.</p>",
              "code": L("<h1>Class Rules</h1>", "<p>In our class we:</p>", "<ul>", "  <li>listen when others talk</li>", "  <li>put our hand up</li>", "  <li>look after the computers</li>", "</ul>"),
              "explain": ["The paragraph comes before the list, so it has no bullet.", "Each rule is one li, so each rule gets one bullet.", "The ul goes around all three items."]},
  "mistakes": [
    {"wrong": "<ul>Pizza Pasta Salad</ul>", "why": "Words straight inside a ul are not items. Each item needs its own li.", "right": "<ul><li>Pizza</li><li>Pasta</li><li>Salad</li></ul>"},
    {"wrong": "<li>Pizza</li>\n<li>Pasta</li>", "why": "Items need a list around them. Check your code says an li must go inside a ul or an ol.", "right": "<ul>\n  <li>Pizza</li>\n  <li>Pasta</li>\n</ul>"},
    {"wrong": "<ul>\n  <li>Pizza</li>\n</ol>", "why": "The closing tag must match the opening tag.", "right": "<ul>\n  <li>Pizza</li>\n</ul>"}],
  "practice": [
    {"level": "Easy", "title": "Three colours", "task": "<p>Make a bulleted list of your three favourite colours.</p>",
     "starter": L("<h1>My Colours</h1>", "<ul>", "", "</ul>"),
     "solution": L("<h1>My Colours</h1>", "<ul>", "  <li>Blue</li>", "  <li>Green</li>", "  <li>Orange</li>", "</ul>"),
     "explain": "<ul class=\"pc-points\"><li>Your colours will be different. That is fine.</li><li>Each colour is in its own li.</li></ul>"},
    {"level": "Medium", "title": "Fix the shopping list", "task": "<p>This list shows all its items on one line with one bullet. Give each item its own li.</p>",
     "starter": L("<h1>Shopping</h1>", "<ul>", "  <li>Milk Bread Eggs Rice</li>", "</ul>"),
     "solution": L("<h1>Shopping</h1>", "<ul>", "  <li>Milk</li>", "  <li>Bread</li>", "  <li>Eggs</li>", "  <li>Rice</li>", "</ul>"),
     "explain": "<ul class=\"pc-points\"><li>One li makes one bullet, so four items need four li tags.</li></ul>"},
    {"level": "Challenge", "title": "Two lists on one page", "task": "<p>Make a page about a holiday with two headings. Under the first, list three things to pack. Under the second, list three things to do there.</p>",
     "starter": L("<h1>Beach Holiday</h1>", "<h2>To pack</h2>", "<h2>To do</h2>"),
     "solution": L("<h1>Beach Holiday</h1>", "<h2>To pack</h2>", "<ul>", "  <li>Swimsuit</li>", "  <li>Towel</li>", "  <li>Sun cream</li>", "</ul>", "<h2>To do</h2>", "<ul>", "  <li>Swim</li>", "  <li>Build a sandcastle</li>", "  <li>Look for shells</li>", "</ul>"),
     "explain": "<ul class=\"pc-points\"><li>Each list goes under its own heading.</li><li>A page can have as many lists as you need.</li></ul>"}]},
 {"id": "numbered-lists", "lesson": "numbered-lists", "title": "Numbered lists",
  "intro": "<p>Use a numbered list when the order matters: the steps of a recipe, directions, or a ranking. It starts with the <strong>ol</strong> tag. The items are still li, and the browser writes the numbers. The <strong>start</strong> attribute picks the first number, and <strong>reversed</strong> makes the list count down.</p>",
  "terms": terms("ol", "start", "reversed"),
  "steps": ["Ask: does the order of the items matter? If yes, use ol.",
            "Type <code>&lt;ol&gt;</code>, one li for each step in the right order, then <code>&lt;/ol&gt;</code>.",
            "Do not type numbers in the items. The browser adds them.",
            "To begin at another number, write <code>start=\"5\"</code> in the opening tag.",
            "To count down, write <code>reversed</code> in the opening tag. It needs no value."],
  "images": [im("html2-list-types"), im("html2-list-start-reversed")],
  "example": {"title": "a race result", "intro": "<p>Click <strong>Try it</strong>. Then add <code>reversed</code> to the ol and press Run to see the order of the numbers change.</p>",
              "code": L("<h1>Sports Day: 100 metres</h1>", "<ol>", "  <li>Amira</li>", "  <li>Leo</li>", "  <li>Sofia</li>", "</ol>", "<p>Results from part 2:</p>", "<ol start=\"4\">", "  <li>Ben</li>", "  <li>Chen</li>", "</ol>"),
              "explain": ["The first list goes 1, 2, 3.", "start=\"4\" makes the second list carry on from 4.", "reversed makes a list count down, so the last item gets number 1."]},
  "mistakes": [
    {"wrong": "<ol>\n  <li>1. Wake up</li>\n</ol>", "why": "The browser numbers the items too, so the number shows twice.", "right": "<ol>\n  <li>Wake up</li>\n</ol>"},
    {"wrong": "<ol start=\"five\">", "why": "start needs a number written with digits.", "right": "<ol start=\"5\">"},
    {"wrong": "<ul reversed>", "why": "Bullets have no numbers, so reversed only works on an ol.", "right": "<ol reversed>"}],
  "practice": [
    {"level": "Easy", "title": "Brush your teeth", "task": "<p>Write the steps to brush your teeth as a numbered list with at least three steps.</p>",
     "starter": L("<h1>Brushing Teeth</h1>", "<ol>", "  <li>Put toothpaste on the brush.</li>", "</ol>"),
     "solution": L("<h1>Brushing Teeth</h1>", "<ol>", "  <li>Put toothpaste on the brush.</li>", "  <li>Brush every tooth for two minutes.</li>", "  <li>Rinse your mouth.</li>", "</ol>"),
     "explain": "<ul class=\"pc-points\"><li>The steps must be done in order, so ol is the right list.</li></ul>"},
    {"level": "Medium", "title": "Carry on counting", "task": "<p>The second list is part 2 of the same instructions, but it starts at 1 again. Make it start at 4.</p>",
     "starter": L("<h2>Part 1</h2>", "<ol>", "  <li>Open the box.</li>", "  <li>Take out the parts.</li>", "  <li>Read the guide.</li>", "</ol>", "<h2>Part 2</h2>", "<ol>", "  <li>Build the frame.</li>", "  <li>Add the wheels.</li>", "</ol>"),
     "solution": L("<h2>Part 1</h2>", "<ol>", "  <li>Open the box.</li>", "  <li>Take out the parts.</li>", "  <li>Read the guide.</li>", "</ol>", "<h2>Part 2</h2>", "<ol start=\"4\">", "  <li>Build the frame.</li>", "  <li>Add the wheels.</li>", "</ol>"),
     "explain": "<ul class=\"pc-points\"><li>Part 1 ends at 3, so part 2 starts at 4.</li></ul>"},
    {"level": "Challenge", "title": "Countdown to the Sun", "task": "<p>Make a countdown of the five planets nearest the Sun, so number 1, Mercury, is last. In order from the Sun they are: Mercury, Venus, Earth, Mars, Jupiter.</p>",
     "starter": L("<h1>Nearest Planets to the Sun</h1>"),
     "solution": L("<h1>Nearest Planets to the Sun</h1>", "<ol reversed>", "  <li>Jupiter</li>", "  <li>Mars</li>", "  <li>Earth</li>", "  <li>Venus</li>", "  <li>Mercury</li>", "</ol>"),
     "explain": "<ul class=\"pc-points\"><li>reversed counts down, so the planets are written furthest first.</li><li>Mercury is last and gets number 1.</li></ul>"}]},
 {"id": "nested-lists", "lesson": "nested-lists", "title": "Lists inside lists",
  "intro": "<p>A <strong>nested list</strong> is a list inside one item of another list. Use one when an item has smaller items of its own, like Fruit with Apple and Pear. The inner list goes inside the li, before its closing tag. Indent the inner list so you can see where it belongs.</p>",
  "terms": terms("Nested list", "Indent"),
  "steps": ["Write the outer list as usual.",
            "Find the item that needs smaller items. Delete its <code>&lt;/li&gt;</code> for now.",
            "After the item's words, write the inner list: <code>&lt;ul&gt;</code>, its li items, then <code>&lt;/ul&gt;</code>.",
            "Now close the item with <code>&lt;/li&gt;</code>, after the inner list.",
            "Indent the inner list two more spaces than the outer items, then press Run."],
  "images": [im("html2-list-nested"), im("html2-list-nested-code")],
  "example": {"title": "a school club timetable", "intro": "<p>Click <strong>Try it</strong>. Then add a club on Wednesday with a list of its own.</p>",
              "code": L("<h1>After-school Clubs</h1>", "<ul>", "  <li>Monday", "    <ul>", "      <li>Chess</li>", "      <li>Coding</li>", "    </ul>", "  </li>", "  <li>Tuesday", "    <ul>", "      <li>Football</li>", "    </ul>", "  </li>", "</ul>"),
              "explain": ["Each day is an item of the outer list.", "Each day's clubs are an inner list inside that day's li.", "The inner list closes before the day's </li>."]},
  "mistakes": [
    {"wrong": "<li>Fruit</li>\n<ul>\n  <li>Apple</li>\n</ul>", "why": "The inner list is after </li>, so it is not inside any item.", "right": "<li>Fruit\n  <ul>\n    <li>Apple</li>\n  </ul>\n</li>"},
    {"wrong": "<li>Fruit\n  <ul>\n    <li>Apple</li>\n</li>\n  </ul>", "why": "Close the inner list before you close the item it sits in.", "right": "<li>Fruit\n  <ul>\n    <li>Apple</li>\n  </ul>\n</li>"}],
  "practice": [
    {"level": "Easy", "title": "Sub-items for Sport", "task": "<p>Put a list of two sports inside the Sport item.</p>",
     "starter": L("<ul>", "  <li>Sport</li>", "  <li>Music</li>", "</ul>"),
     "solution": L("<ul>", "  <li>Sport", "    <ul>", "      <li>Tennis</li>", "      <li>Basketball</li>", "    </ul>", "  </li>", "  <li>Music</li>", "</ul>"),
     "explain": "<ul class=\"pc-points\"><li>The </li> after Sport moves to after the inner list.</li></ul>"},
    {"level": "Medium", "title": "Fix the menu", "task": "<p>The list of desserts sits outside its item. Move it inside the Desserts item.</p>",
     "starter": L("<ul>", "  <li>Mains</li>", "  <li>Desserts</li>", "  <ul>", "    <li>Ice cream</li>", "    <li>Fruit salad</li>", "  </ul>", "</ul>"),
     "solution": L("<ul>", "  <li>Mains</li>", "  <li>Desserts", "    <ul>", "      <li>Ice cream</li>", "      <li>Fruit salad</li>", "    </ul>", "  </li>", "</ul>"),
     "explain": "<ul class=\"pc-points\"><li>Check your code shows the mistake: a list inside a list must go inside an li.</li></ul>"},
    {"level": "Challenge", "title": "Steps with choices", "task": "<p>Write 3 numbered steps to make a smoothie. Inside step 2, add a bulleted list of at least three fruits to choose from.</p>",
     "starter": L("<h1>Smoothie</h1>"),
     "solution": L("<h1>Smoothie</h1>", "<ol>", "  <li>Pour milk into the blender.</li>", "  <li>Add some fruit:", "    <ul>", "      <li>banana</li>", "      <li>strawberries</li>", "      <li>mango</li>", "    </ul>", "  </li>", "  <li>Blend until smooth.</li>", "</ol>"),
     "explain": "<ul class=\"pc-points\"><li>A numbered list can hold a bulleted list.</li><li>The numbers carry on to 3 after the inner list.</li></ul>"}]},
 {"id": "description-lists", "lesson": "description-lists", "title": "Description lists",
  "intro": "<p>A description list shows words with their meanings, like a <strong>glossary</strong>. It starts with <strong>dl</strong>. Each word goes in a <strong>dt</strong>, and its meaning goes in a <strong>dd</strong> straight after it. There are no bullets or numbers: the browser moves each meaning to the right instead.</p>",
  "terms": terms("Glossary", "dl", "dt", "dd"),
  "steps": ["Type <code>&lt;dl&gt;</code> where the glossary should start.",
            "Write the first word between <code>&lt;dt&gt;</code> and <code>&lt;/dt&gt;</code>.",
            "Straight after it, write its meaning between <code>&lt;dd&gt;</code> and <code>&lt;/dd&gt;</code>.",
            "Add a dt and dd pair for every other word. A word with two meanings gets two dd tags.",
            "End with <code>&lt;/dl&gt;</code> and press Run."],
  "images": [im("html2-list-dl")],
  "example": {"title": "a space glossary", "intro": "<p>Click <strong>Try it</strong>, then add the word Comet with its meaning.</p>",
              "code": L("<h1>Space Words</h1>", "<dl>", "  <dt>Planet</dt>", "  <dd>A large ball of rock or gas that goes around a star.</dd>", "  <dt>Orbit</dt>", "  <dd>The path one object takes around another.</dd>", "</dl>"),
              "explain": ["Each word is in a dt.", "Each meaning is in the dd straight after its word.", "The meanings are moved to the right, so the words stand out."]},
  "mistakes": [
    {"wrong": "<dl>\n  <li>Planet</li>\n</dl>", "why": "A dl holds dt and dd tags, not li.", "right": "<dl>\n  <dt>Planet</dt>\n  <dd>A large ball of rock or gas.</dd>\n</dl>"},
    {"wrong": "<dt>Orbit</dd>", "why": "The closing tag must match the opening tag.", "right": "<dt>Orbit</dt>"},
    {"wrong": "<dt>Orbit</dt>\n<dd>The path around a star.</dd>", "why": "dt and dd must sit inside a dl.", "right": "<dl>\n  <dt>Orbit</dt>\n  <dd>The path around a star.</dd>\n</dl>"}],
  "practice": [
    {"level": "Easy", "title": "Two computer words", "task": "<p>Add a meaning for each word.</p>",
     "starter": L("<dl>", "  <dt>Monitor</dt>", "  <dt>Printer</dt>", "</dl>"),
     "solution": L("<dl>", "  <dt>Monitor</dt>", "  <dd>A screen that shows what the computer is doing.</dd>", "  <dt>Printer</dt>", "  <dd>A device that puts words and pictures on paper.</dd>", "</dl>"),
     "explain": "<ul class=\"pc-points\"><li>Each dd goes straight after its own dt.</li></ul>"},
    {"level": "Medium", "title": "Two meanings", "task": "<p>The word Bat has two meanings. Add a second dd.</p>",
     "starter": L("<dl>", "  <dt>Bat</dt>", "  <dd>An animal that flies at night.</dd>", "</dl>"),
     "solution": L("<dl>", "  <dt>Bat</dt>", "  <dd>An animal that flies at night.</dd>", "  <dd>A piece of wood used to hit a ball.</dd>", "</dl>"),
     "explain": "<ul class=\"pc-points\"><li>One dt can have more than one dd.</li></ul>"},
    {"level": "Challenge", "title": "A glossary page", "task": "<p>Make a page with a main heading and a glossary of at least four words from a school subject you like.</p>",
     "starter": L("<h1></h1>"),
     "solution": L("<h1>Science Words</h1>", "<dl>", "  <dt>Atom</dt>", "  <dd>A tiny part that everything is made of.</dd>", "  <dt>Gravity</dt>", "  <dd>The force that pulls things towards each other.</dd>", "  <dt>Energy</dt>", "  <dd>What makes things move, heat up or light up.</dd>", "  <dt>Cell</dt>", "  <dd>The smallest living part of a plant or animal.</dd>", "</dl>"),
     "explain": "<ul class=\"pc-points\"><li>Your subject and words will be different. That is fine.</li></ul>"}]},
]
notes = {"title": "Section 1 Notes: Lists",
         "summary": "Detailed notes for Section 1 of HTML and CSS Advanced: bulleted lists with ul and li, numbered lists with ol, start and reversed, lists inside lists, and description lists with dl, dt and dd, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-1.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-1.json", "a").write("\n")
print("concepts", len(concepts))
