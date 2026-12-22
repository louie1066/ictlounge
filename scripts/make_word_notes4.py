"""Builds content/word-course/notes-4.json (Word Basic, Section 4 notes). Run: python3 scripts/make_word_notes4.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section4 import ALIGN, BULLETS, INDENT, LINE, NUMBERS, REM, SPACE, SUB, T, TABS, pf


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


A, L, S, I, B, N = (["select", x] for x in ("align", "line", "space", "indent", "list", "list"))
TB, N = ["select", "tab"], N + ["indent"]
BU, NU, N1 = "li:bullet", "li:number", "li:number lv:1"
C = []
C.append({
    "id": "align-text", "lesson": "align-text", "title": "Align text",
    "intro": "<p>To <strong>align</strong> text means to line it up. There are four ways:</p><ul><li><strong>Left</strong> is the normal choice, and the easiest to read.</li><li><strong>Center</strong> is good for titles and invitations.</li><li><strong>Right</strong> is sometimes used for a date or a name.</li><li><strong>Justify</strong> is common in newspapers and books.</li></ul>",
    "terms": terms("Align left", "Center", "Align right", "Justify"),
    "steps": ["Click anywhere in the paragraph. To change more than one, select them.", "Click one of the four align buttons, or press the keys.", "To go back to normal, press <kbd>Ctrl</kbd> + <kbd>L</kbd>."],
    "word": ALIGN, "images": [img("four-ways-to-align"), img("how-justify-works")],
    "example": {"title": "An invitation", "intro": "<p>Put all three lines in the middle.</p>",
                "doc": doc({"t": "Come to our play", "look": "b s:20"}, "Main hall, Thursday at seven", "Free popcorn", tools=A),
                "explain": ["Press <kbd>Ctrl</kbd> + <kbd>A</kbd> to select everything.", "Click <strong>Center</strong>. All three lines move.", "Click it again to go back to the left."]},
    "mistakes": [{"wrong": "Pressing the space bar to move a title to the middle", "why": "If you change the font or the paper, the title is no longer in the middle.", "right": "Click Center"},
                 {"wrong": "Centring a long text", "why": "Every line starts in a different place, so it is hard to read.", "right": "Align long text to the left, and centre only the title"}],
    "practice": [
        task("Easy", "A title in the middle", "<p>Centre the title. Leave the other line alone.</p>", doc({"t": "Quiz night", "look": "b s:20"}, "Teams of four, please.", tools=A), [pf("Quiz night", "al:center", "b s:20"), "Teams of four, please."],
             "<p>Click in the title and press Ctrl + E.</p>"),
        task("Medium", "The date on the right", "<p>Move the date to the right, and put the long paragraph back on the left.</p>", doc("4 March", pf("Thank you for the book about whales. I read it in two days and then gave it to my brother.", "al:center"), tools=A), [pf("4 March", "al:right"), "Thank you for the book about whales. I read it in two days and then gave it to my brother."],
             "<p>Click in the date and press Ctrl + R. Click in the long paragraph and press Ctrl + L.</p>")],
    "remember": REM[1]})
C.append({
    "id": "line-spacing", "lesson": "line-spacing", "title": "Line spacing",
    "intro": "<p><strong>Line spacing</strong> is the room between the lines of a paragraph.</p><ul><li><strong>1.0</strong> is single spacing.</li><li><strong>1.5</strong> is easy to read.</li><li><strong>2.0</strong> is double spacing. It leaves room for notes.</li></ul>",
    "terms": terms("Line spacing"),
    "steps": ["Click in a paragraph, or press <kbd>Ctrl</kbd> + <kbd>A</kbd> to select them all.", "Click <strong>Line and Paragraph Spacing</strong>.", "Choose a number. A bigger number means more space."],
    "word": LINE, "images": [img("line-spacing")],
    "example": {"title": "Easier to read", "intro": "<p>The lines of this text are very close together. Give them more room.</p>",
                "doc": doc(pf("Bees tell each other where to find flowers. They do a small dance, and the dance shows the way and how far it is.", "ls:1"), tools=L),
                "explain": ["Click in the paragraph.", "Click the button and choose <strong>1.5</strong>.", "Now try <strong>3.0</strong>. Too much space is hard to read as well."]},
    "mistakes": [{"wrong": "Pressing Enter at the end of every line to spread the text out", "why": "Each line becomes a new paragraph, and the text breaks when you add a word.", "right": "Choose a bigger line spacing"},
                 {"wrong": "Changing one paragraph and forgetting the others", "why": "The page looks untidy.", "right": "Press Ctrl + A first"}],
    "practice": [
        task("Easy", "Double spacing", "<p>Give the paragraph line spacing <strong>2.0</strong>.</p>", doc("Write your comments between the lines and give the page back to Lena.", tools=L), [pf("Write your comments between the lines and give the page back to Lena.", "ls:2")],
             "<p>Click in the paragraph, click the button and choose 2.0.</p>"),
        task("Medium", "Make them match", "<p>Give both paragraphs line spacing <strong>1.5</strong>.</p>", doc(pf("The night train has beds and a small kitchen.", "ls:3"), pf("Breakfast is ready when the sun comes up.", "ls:1"), tools=L), [pf("The night train has beds and a small kitchen.", "ls:1.5"), pf("Breakfast is ready when the sun comes up.", "ls:1.5")],
             "<p>Press Ctrl + A and choose 1.5. One change is enough for both.</p>")],
    "remember": REM[2]})
C.append({
    "id": "space-before-and-after", "lesson": "space-before-and-after", "title": "Space before and after",
    "intro": "<p>Every paragraph can have a gap above it (<strong>space before</strong>) and a gap below it (<strong>space after</strong>).</p><p>Use these gaps, not empty lines. Give a heading more space before than after, so it sits close to its own text.</p>",
    "terms": terms("Space before", "Space after"),
    "steps": ["Delete any empty lines between your paragraphs.", "Select the paragraphs you want to change.", "On the <strong>Layout</strong> tab, find <strong>Spacing</strong>.", "Set <strong>Before</strong> and <strong>After</strong> in points (pt)."],
    "word": SPACE, "images": [img("empty-lines-or-space-after"), img("space-before-and-after")],
    "example": {"title": "A heading with room above it", "intro": "<p>At the moment, this heading has the same gap above and below.</p>",
                "doc": doc("The pool is open every day.", {"t": "Lockers", "look": "b s:16"}, "You need a coin for the locker. You get it back.", tools=S),
                "explain": ["Click in <strong>Lockers</strong>.", "Click <strong>Before</strong> and choose <strong>18 pt</strong>.", "Click <strong>After</strong> and choose <strong>6 pt</strong>."]},
    "mistakes": [{"wrong": "Pressing Enter twice after every paragraph", "why": "The empty lines are hard to change later, and one may end up at the top of a new page.", "right": "Press Enter once and set the space after"},
                 {"wrong": "A big gap below a heading", "why": "The heading looks as if it belongs to the text above it.", "right": "Use more space before the heading than after it"}],
    "practice": [
        task("Easy", "More room below", "<p>Give both paragraphs a space after of <strong>18 pt</strong>.</p>", doc("Please leave your boots outside.", "The floor is new.", tools=S), [pf("Please leave your boots outside.", "sa:18"), pf("The floor is new.", "sa:18")],
             "<p>Press Ctrl + A, click After and choose 18 pt.</p>"),
        task("Medium", "No empty lines", "<p>Delete the empty lines. Then give all the paragraphs a space after of <strong>12 pt</strong>.</p>", doc("The library van comes on Tuesdays.", "", "It stops by the church.", "", "", "You can keep books for three weeks.", tools=S), [pf(t, "sa:12") for t in ("The library van comes on Tuesdays.", "It stops by the church.", "You can keep books for three weeks.")],
             "<p>Click on each empty line and press Backspace. Then press Ctrl + A, click After and choose 12 pt.</p>")],
    "remember": REM[3]})
C.append({
    "id": "indents-and-tabs", "lesson": "indents-and-tabs", "title": "Indents and tabs",
    "intro": "<p>An <strong>indent</strong> moves a whole paragraph in. A <strong>first line indent</strong> moves only its first line, as in a story book.</p><p>The <kbd>Tab</kbd> key makes text jump to the next <strong>tab stop</strong>. Use it to line up a column.</p>",
    "terms": terms("Indent", "First line indent", "Tab stop"),
    "steps": ["For an indent, click in the paragraph and click <strong>Increase Indent</strong>.", "For a first line indent, click in front of the first word and press <kbd>Tab</kbd>.", "For a column, press <kbd>Tab</kbd> once between the two parts of each line.", "Select all the lines and set the same tab stop."],
    "word": INDENT, "images": [img("indent-and-first-line-indent"), img("tab-stops")],
    "example": {"title": "Phone numbers in a column", "intro": "<p>Each line has one tab. Move the whole column with one change.</p>",
                "doc": doc("Office\t2201", "Library\t2214", "Gym\t2230", tools=TB, marks=True),
                "explain": ["Press <kbd>Ctrl</kbd> + <kbd>A</kbd>.", "Click <strong>Tab stop</strong> and choose <strong>8 cm</strong>.", "Choose <strong>6 cm</strong>. All the numbers move together."]},
    "mistakes": [{"wrong": "Using rows of spaces to line up a column", "why": "Letters have different widths, so the column is never quite straight.", "right": "Press Tab once and set a tab stop"},
                 {"wrong": "Pressing Tab three or four times in one line", "why": "When a word changes, that line jumps to a different place.", "right": "Use one tab, and move the tab stop"}],
    "practice": [
        task("Easy", "What the captain said", "<p>Indent the second paragraph by <strong>one</strong> step.</p>", doc("The captain spoke to the crew.", "\u201cWe leave when the wind changes, and not before.\u201d", tools=I), ["The captain spoke to the crew.", pf("\u201cWe leave when the wind changes, and not before.\u201d", "in:1")],
             "<p>Click in the second paragraph and click Increase Indent once, or press Ctrl + M.</p>"),
        task("Medium", "Opening times", "<p>Replace the spaces in each line with <strong>one</strong> tab. Then give both lines a tab stop at <strong>6 cm</strong>.</p>", doc("Bakery      7:00", "Bank        9:30", tools=TB), [pf("Bakery\t7:00", "ts:6"), pf("Bank\t9:30", "ts:6")],
             "<p>Click in front of each time, press Backspace until the spaces have gone, and press Tab once. Then press Ctrl + A and choose 6 cm.</p>")],
    "remember": REM[4]})
C[-1]["word"] = {**INDENT, "note": INDENT["note"] + " For a tab stop, open <strong>" + TABS["path"].replace(">", "&gt;") + "</strong>."}
C.append({
    "id": "bulleted-lists", "lesson": "bulleted-lists", "title": "Bulleted lists",
    "intro": "<p>A <strong>bulleted list</strong> shows things that belong together, one on each line. The order does not matter.</p>",
    "terms": terms("Bulleted list"),
    "steps": ["To change lines into a list, select them and click <strong>Bullets</strong>.", "To type a new list, type <strong>*</strong> and a space at the start of a line.", "Press <kbd>Enter</kbd> after each item.", "Press <kbd>Enter</kbd> twice after the last item to end the list."],
    "word": BULLETS, "images": [img("sentence-or-bulleted-list")],
    "example": {"title": "Pets in the shelter", "intro": "<p>Make a list from the last three lines.</p>",
                "doc": doc("These animals need a home:", "two black kittens", "an old dog called Biscuit", "a rabbit", tools=B),
                "explain": ["Drag from <strong>two</strong> to <strong>rabbit</strong>.", "Click <strong>Bullets</strong>.", "Click after <strong>rabbit</strong> and press <kbd>Enter</kbd>. A new bullet is ready."]},
    "mistakes": [{"wrong": "Typing a hyphen in front of every line", "why": "When an item is longer than one line, the second line starts under the hyphen.", "right": "Use the Bullets button"},
                 {"wrong": "Using bullets for steps", "why": "Readers cannot see that the order matters.", "right": "Use a numbered list for steps"}],
    "practice": [
        task("Easy", "Things for a picnic", "<p>Put the three foods in a bulleted list.</p>", doc("We still need:", "bread", "grapes", "juice", tools=B), ["We still need:", pf("bread", BU), pf("grapes", BU), pf("juice", BU)],
             "<p>Drag across bread, grapes and juice. Click Bullets.</p>"),
        task("Medium", "Real bullets", "<p>Delete the typed stars and spaces. Then give both sports real bullets.</p>", doc("New sports this term:", "* fencing", "* water polo", tools=B), ["New sports this term:", pf("fencing", BU), pf("water polo", BU)],
             "<p>Click in front of each sport and press Backspace twice. Then select both lines and click Bullets.</p>")],
    "remember": REM[5]})
C.append({
    "id": "numbered-lists-and-sub-lists", "lesson": "numbered-lists-and-sub-lists", "title": "Numbered lists and sub-lists",
    "intro": "<p>Use a <strong>numbered list</strong> when the order matters, such as steps or winners. Word counts for you, even when you add or delete an item.</p><p>A <strong>sub-list</strong> shows the smaller parts of one item.</p>",
    "terms": terms("Numbered list", "Sub-list"),
    "steps": ["Select the steps and click <strong>Numbering</strong>.", "To start a sub-list, click in front of the first letter of an item and press <kbd>Tab</kbd>.", "To move an item back out, press <kbd>Shift</kbd> + <kbd>Tab</kbd>.", "Read the list again. Is every step in the right place?"],
    "word": NUMBERS, "images": [img("numbered-list-counts"), img("sub-lists")],
    "example": {"title": "A missing step", "intro": "<p>Add a step and watch the numbers.</p>",
                "doc": doc(pf("Put a tea bag in the cup.", NU), pf("Wait for three minutes.", NU), pf("Take out the tea bag.", NU), tools=N),
                "explain": ["Click after <strong>cup.</strong> and press <kbd>Enter</kbd>.", "Type <strong>Pour in hot water.</strong>", "The old step 2 is now step 3. You did not type any numbers."]},
    "mistakes": [{"wrong": "Typing 1, 2 and 3 yourself in a finished text", "why": "If you add a step, you must change all the numbers below it.", "right": "Use the Numbering button"},
                 {"wrong": "Pressing Tab at the end of an item", "why": "That puts an empty gap in the text. The item does not move.", "right": "Click in front of the first letter, then press Tab"}],
    "practice": [
        task("Easy", "Three steps", "<p>Put the three steps in a numbered list.</p>", doc("Choose a book.", "Show your card.", "Take the book home.", tools=N), [pf("Choose a book.", NU), pf("Show your card.", NU), pf("Take the book home.", NU)],
             "<p>Press Ctrl + A and click Numbering.</p>"),
        task("Medium", "Two parts of one step", "<p>Move <strong>Tie the red rope.</strong> and <strong>Tie the blue rope.</strong> into a sub-list.</p>", doc(pf("Put up the tent.", NU), pf("Tie the red rope.", NU), pf("Tie the blue rope.", NU), pf("Unroll your sleeping bag.", NU), tools=N), [pf("Put up the tent.", NU), pf("Tie the red rope.", N1), pf("Tie the blue rope.", N1), pf("Unroll your sleeping bag.", NU)],
             "<p>Click in front of each Tie and press Tab. Unroll your sleeping bag is now step 2.</p>"),
        task("Challenge", "Bullets or numbers?", "<p>The tools can be in any order, but the steps cannot. Give each group the right kind of list. Leave the two headings alone.</p>",
             doc({"t": "Tools", "look": "b"}, "a brush", "a bucket", {"t": "Steps", "look": "b"}, "Clean the wall.", "Paint it blue.", tools=N), [{"t": "Tools", "look": "b"}, pf("a brush", BU), pf("a bucket", BU), {"t": "Steps", "look": "b"}, pf("Clean the wall.", NU), pf("Paint it blue.", NU)],
             "<p>Use bullets for the tools and numbers for the steps. You cannot paint the wall before you clean it.</p>")],
    "remember": REM[6]})
C[-1]["word"] = {**SUB, "path": "Home > Numbering"}

(WC / "notes-4.json").write_text(json.dumps({
    "title": "Section 4 Notes: Paragraphs and Lists",
    "summary": "Detailed notes for Word Basic Section 4: align text, line spacing, space before and after, indents and tab stops, bulleted lists, numbered lists and sub-lists, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-4.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
