"""Builds content/powerpoint-igcse/notes-3.json (PowerPoint for IGCSE ICT, Section 3 notes). Run: python3 scripts/make_powerpoint_igcse_notes3.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. The objects: part 3 at the top of js/powerpoint-igcse.js."""
import json

from make_powerpoint_igcse_section3 import (ALTP, CALL, LINES, PC, PLACE, REM, SYMBOL, T, TIP_CALL, TIP_DATA, TIP_EXACT, TIP_LOOK, TIP_MASTER, TIP_TYPE, deck, img, only, pic, shape, slide, table, words)


def terms(*w):
    return [{"term": x, "say": T[x]} for x in w]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


FROG, SAIL = "A green frog on a leaf", "A sailing boat on the sea"
black = {"ts": 20, "tc": "black"}
MERGE_TRY = {"title": "Practice task in PowerPoint: merge cells", "path": "Table Layout > Merge Cells", "note": "1. Insert a table with <strong>3 columns</strong> and <strong>3 rows</strong>. 2. Drag over the three cells of the <strong>top row</strong>. 3. Click <strong>Table Layout</strong> &gt; <strong>Merge Cells</strong>. 4. Type <strong>Opening times</strong> in the new wide cell and center it. "
             "5. Click <strong>Split Cells</strong> to see how you can go back. Merge cells only when a task asks for it, because they are harder to follow with a screen reader."}
CLUBS = [["Club", "Room"], ["Chess", "12"], ["Drama", "Hall"]]

C = []
C.append({
    "id": "exact-size-and-position", "lesson": "exact-size-and-position", "title": "Exact size and position",
    "intro": "<p>You type four numbers in the Format pane: height, width, horizontal position and vertical position.</p><ul><li><strong>Horizontal position:</strong> from the left side of the slide.</li><li><strong>Vertical position:</strong> from the top of the slide.</li></ul><p>With <strong>Lock aspect ratio</strong> on, you type one side and the other side follows.</p>",
    "terms": terms("Format pane", "Lock aspect ratio", "Distorted"),
    "steps": ["Click the object.", "Open the Format pane: the small arrow in the corner of the <strong>Size</strong> group.", "For a picture, check that <strong>Lock aspect ratio</strong> is on.", "Type the height or the width and press <kbd>Enter</kbd>.", "Open <strong>Position</strong> and type both positions.", "Look at the numbers again."],
    "powerpoint": PLACE, "excel": TIP_TYPE, "images": [img("format-pane"), img("lock-aspect-ratio")],
    "example": {"title": "Half as high", "intro": "<p>The frog is 9 cm high and 12 cm wide. Click it, open <strong>Size &amp; Position</strong> and type the height <strong>4.5</strong>.</p>", "deck": deck(only("The pond", pic("frog", 4, 6, 12, 9, FROG)), tools=["exact"]),
                "explain": ["The width is now 6 cm: half of 12.", "The frog looks the same, only smaller.", "Its top left corner did not move."]},
    "mistakes": [{"wrong": "Taking the lock away to type a height and a width that do not fit together", "why": "The picture gets distorted.", "right": "Keep the lock on. Take it away only when the task gives you both numbers and they do not fit"}],
    "practice": [
        task("Easy", "To the left", "<p>Put the frog <strong>3 cm</strong> from the left. Do not change anything else.</p>", deck(only("The pond", pic("frog", 15, 6, 12, 9, FROG)), tools=["exact"]), deck(only("The pond", pic("frog", 3, 6, 12, 9, FROG))), "<p>From the left is the horizontal position.</p>"),
        task("Medium", "Save the frog", "<p>This frog is distorted. Make it <strong>9 cm</strong> high with its right proportions, <strong>10 cm</strong> from the left and <strong>6 cm</strong> from the top.</p>", deck(only("The pond", pic("frog", 5, 5, 20, 6, FROG, lk=False)), tools=["exact"]), deck(only("The pond", pic("frog", 10, 6, 12, 9, FROG))), "<p>First Reset Picture &amp; Size, then turn the lock on and type the height. The width becomes 12 cm.</p>")],
    "remember": REM[1]})
C.append({
    "id": "lines-and-arrows", "lesson": "lines-and-arrows", "title": "Lines and arrows",
    "intro": "<p>A line can divide a slide or go under a heading. An arrow goes from a word to the thing that it is about.</p><ul><li>A straight horizontal line is <strong>0 cm</strong> high.</li><li>A straight vertical line is <strong>0 cm</strong> wide.</li><li>The thickness is the <strong>weight</strong>, in points.</li></ul>",
    "terms": terms("Arrowhead", "Horizontal line", "Vertical line"),
    "steps": ["Choose <strong>Insert</strong>, then <strong>Shapes</strong>, then a line or an arrow.", "Hold <kbd>Shift</kbd> and drag on the slide.", "Choose the colour in <strong>Shape Outline</strong>.", "Choose <strong>Weight</strong> there too.", "Check which end has the arrowhead.", "Type the exact size and position, if the task gives them."],
    "powerpoint": LINES, "excel": TIP_MASTER, "images": [img("lines-and-arrows")],
    "example": {"title": "Which way?", "intro": "<p>Click the arrow. Then click <strong>Flip</strong> and choose <strong>Flip Horizontal</strong>.</p>", "deck": deck(only("On the water", words(1, 3, 10, 5, "Our boat", ts=24), shape("arrow", 2, 9, 10.7, 6, 0, line="darkred", wt=4.5, fx=True), pic("sailboat", 16, 6.5, 13.5, 9, SAIL)), tools=["exact", "outline", "arrows"]),
                "explain": ["Before, the arrowhead was next to the words.", "Now it is at the boat.", "The size and the place of the arrow did not change."]},
    "mistakes": [{"wrong": "Drawing the line without <kbd>Shift</kbd> and not looking at its height", "why": "The line can go up or down a little. On a big screen everybody sees it.", "right": "Hold <kbd>Shift</kbd>, or type the height 0"}],
    "practice": [
        task("Easy", "A thicker line", "<p>Make the line under the heading <strong>dark red</strong> and <strong>4.5 pt</strong>.</p>", deck(only("On the water", shape("line", 1, 2.33, 4.85, 29.21, 0, line="blue", wt=1), pic("sailboat", 10, 6.5, 13.5, 9, SAIL)), tools=["exact", "outline", "arrows"]),
             deck(only("On the water", shape("line", 1, 2.33, 4.85, 29.21, 0, line="darkred", wt=4.5), pic("sailboat", 10, 6.5, 13.5, 9, SAIL))), "<p>Both are in Shape Outline.</p>"),
        task("Medium", "A new arrow", "<p>Draw an arrow from the words to the boat: <strong>blue</strong>, <strong>3 pt</strong>, <strong>7 cm</strong> wide, <strong>9 cm</strong> from the left, <strong>10.7 cm</strong> from the top.</p>", deck(only("On the water", words(1, 3, 10, 5, "Our boat", ts=24), pic("sailboat", 16, 6.5, 13.5, 9, SAIL)), tools=["exact", "shape", "outline", "arrows"], shapes=["line", "arrow"]),
             deck(only("On the water", words(1, 3, 10, 5, "Our boat", ts=24), pic("sailboat", 16, 6.5, 13.5, 9, SAIL), shape("arrow", 2, 9, 10.7, 7, 0, line="blue", wt=3))), "<p>The height is 0, so the arrow is straight. Its arrowhead is on the boat.</p>")],
    "remember": REM[2]})
C.append({
    "id": "callout-boxes", "lesson": "callout-boxes", "title": "Callout boxes",
    "intro": "<p>A callout is a box of words with a tip. The tip shows what the words are about. When you move the box, the tip moves with it. When you drag the yellow handle, only the tip moves.</p>",
    "terms": terms("Callout", "Yellow handle"),
    "steps": ["Choose <strong>Insert</strong>, then <strong>Shapes</strong>, and look under <strong>Callouts</strong>.", "Drag on the slide and type the words.", "Choose the fill, and a text colour that is easy to read on it.", "Put the box in its place.", "Drag the <strong>yellow handle</strong> to the right thing.", "Check that the box covers nothing."],
    "powerpoint": CALL, "excel": TIP_CALL, "images": [img("callout-box-then-tip")],
    "example": {"title": "Point at the frog", "intro": "<p>The tip points at nothing. Click the callout and drag the yellow handle to the frog.</p>", "deck": deck(only("The pond", pic("frog", 18, 6, 12, 9, FROG), shape("cround", 1, 3, 6, 10, 3, "I live in the pond", "paleyellow", **black)), tools=["exact", "fill", "look"]),
                "explain": ["The box did not move.", "Now everybody knows who is talking.", "If you move the box later, move the tip again."]},
    "mistakes": [{"wrong": "White words on a pale fill", "why": "A new shape has white words. On pale yellow you can hardly see them.", "right": "Choose black or another dark colour for the words"}],
    "practice": [
        task("Easy", "Easy to read", "<p>Make the words in the callout <strong>black</strong>.</p>", deck(only("The pond", pic("frog", 18, 6, 12, 9, FROG), shape("cround", 1, 3, 6, 10, 3, "I live in the pond", "paleyellow", ts=20, tx=1.7, ty=1)), tools=["exact", "fill", "look"]),
             deck(only("The pond", pic("frog", 18, 6, 12, 9, FROG), shape("cround", 1, 3, 6, 10, 3, "I live in the pond", "paleyellow", tx=1.7, ty=1, **black))), "<p>Here the button is Text. In PowerPoint, it is Font Color on the Home tab.</p>"),
        task("Medium", "The boat is talking", "<p>Add a <strong>rectangular callout</strong> with the words <strong>Come on board!</strong> Size: <strong>3 cm</strong> high and <strong>9 cm</strong> wide. Place: <strong>3 cm</strong> from the left, <strong>6 cm</strong> from the top. Its tip points at the boat.</p>", deck(only("On the water", pic("sailboat", 16, 6.5, 13.5, 9, SAIL)), tools=["exact", "shape", "fill", "look"], shapes=["crect", "cround", "coval"]),
             deck(only("On the water", pic("sailboat", 16, 6.5, 13.5, 9, SAIL), shape("crect", 1, 3, 6, 9, 3, "Come on board!", "teal", tx=2.05, ty=1.5))), "<p>White words on dark teal are easy to read, so you can leave the colours as they are.</p>")],
    "remember": REM[3]})
C.append({
    "id": "symbols", "lesson": "symbols", "title": "Symbols",
    "intro": "<p>Signs such as \u00b0, \u20ac and \u00a9 are in the Symbol box. The symbol goes in at the cursor.</p><p>These codes are useful: <strong>00B0</strong> is \u00b0, <strong>20AC</strong> is \u20ac, <strong>00A9</strong> is \u00a9, <strong>00A3</strong> is \u00a3, <strong>00BD</strong> is \u00bd.</p>",
    "terms": terms("Symbol", "Subset", "Character code"),
    "steps": ["Click in the words, exactly where the symbol goes.", "Choose <strong>Insert</strong>, then <strong>Symbol</strong>.", "Choose a subset and click the symbol, or type its code.", "Click <strong>Insert</strong>, then <strong>Close</strong>.", "Check the spaces before and after it."],
    "powerpoint": SYMBOL, "excel": TIP_EXACT, "images": [img("symbol-box")],
    "example": {"title": "Half a litre", "intro": "<p>Click just before the word <strong>litre</strong>. Insert <strong>\u00bd</strong> and type a space after it.</p>", "deck": deck(slide("Hot chocolate", "You need litre of milk", "Heat it to 70 \u00b0C"), tools=["symbol"]),
                "explain": ["The line says: You need \u00bd litre of milk.", "\u00bd is one symbol, not a 1, a / and a 2.", "It is in the subset Latin-1 Supplement."]},
    "mistakes": [{"wrong": "Typing (c) or a small o", "why": "It only looks like the sign. PowerPoint sometimes changes (c) for you, but not always.", "right": "Insert the real symbol and look at the line again"}],
    "practice": [
        task("Easy", "How cold?", "<p>Make line 1 say: <strong>The freezer is at -18 \u00b0C</strong></p>", deck(slide("In the kitchen", "The freezer is at -18 C", "Close the door"), tools=["symbol"]), deck(slide("In the kitchen", "The freezer is at -18 \u00b0C", "Close the door")), "<p>Click just before the C, then insert the symbol.</p>"),
        task("Medium", "Three signs", "<p>Make the lines say: <strong>Pizza \u20ac9</strong>, <strong>\u00bd pizza \u20ac5</strong> and <strong>\u00a9 Corner Pizza</strong></p>", deck(slide("Our menu", "Pizza 9", " pizza 5", " Corner Pizza"), tools=["symbol"]), deck(slide("Our menu", "Pizza \u20ac9", "\u00bd pizza \u20ac5", "\u00a9 Corner Pizza")), "<p>There is no space between \u20ac and the number.</p>")],
    "remember": REM[4]})
C.append({
    "id": "tables-from-given-data", "lesson": "tables-from-given-data", "title": "Tables from given data",
    "intro": "<p>Count the rows and columns on the question paper first. The headings are a row too. Then insert the table, type the words and check every cell.</p><p>Select cells before you change them: <strong>Table Layout</strong> &gt; <strong>Select</strong>. Shading is in <strong>Table Design</strong>, and alignment is in <strong>Table Layout</strong>.</p>",
    "terms": terms("Cell shading", "Vertical alignment", "Merge cells"),
    "steps": ["Count the columns and the rows, with the headings.", "Choose <strong>Insert</strong>, then <strong>Table</strong>.", "Type the words. Press <kbd>Tab</kbd> for the next cell.", "Select the cells and set shading and alignment.", "Set the width and the position of the table.", "Check each cell against the data."],
    "powerpoint": MERGE_TRY, "excel": TIP_DATA, "images": [img("from-data-to-table")],
    "example": {"title": "One column", "intro": "<p>Click in the column <strong>Room</strong>. Choose <strong>Select</strong> &gt; <strong>Select Column</strong>, then <strong>Shading</strong> &gt; <strong>Pale Blue</strong>.</p>", "deck": deck(only("After school", table(1, CLUBS, 6, 6, 20, rh=2, ts=20)), tools=["cells", "exact", "talign", "tshade", "tvalign"]),
                "explain": ["The whole column changed, with its heading.", "Here the words turned dark, so that you can read them.", "In PowerPoint you may have to change the font colour yourself."]},
    "mistakes": [{"wrong": "Forgetting the headings when you count", "why": "The table is one row too short.", "right": "Count the headings as the first row"}],
    "practice": [
        task("Easy", "In the middle", "<p>Put all the words in the <strong>middle</strong> of their cells (vertical alignment).</p>", deck(only("After school", table(1, CLUBS, 6, 6, 20, rh=2, ts=20)), tools=["cells", "exact", "talign", "tshade", "tvalign"]), deck(only("After school", table(1, CLUBS, 6, 6, 20, rh=2, ts=20, va=[["m", "m"]] * 3))), "<p>Choose Select Table first, then Align Middle.</p>"),
        task("Medium", "One more club", "<p>Add a row at the end: <strong>Judo</strong>, <strong>Gym</strong>. Shade only this row in <strong>pale yellow</strong>.</p>", deck(only("After school", table(1, CLUBS, 6, 6, 20, ts=20)), tools=["cells", "rows", "exact", "tshade"]), deck(only("After school", table(1, [*CLUBS, ["Judo", "Gym"]], 6, 6, 20, ts=20, sh=[["", ""]] * 3 + [["paleyellow"] * 2]))), "<p>Press Tab in the last cell to make a new row.</p>")],
    "remember": REM[5]})
C.append({
    "id": "check-every-object", "lesson": "check-every-object", "title": "Check every object",
    "intro": "<p>Before you save, ask three questions about every slide:</p><ul><li><strong>Overlap:</strong> does an object cover words or another object?</li><li><strong>Edges:</strong> is a part of an object off the slide?</li><li><strong>Alt text:</strong> does every object that gives information have it?</li></ul>",
    "terms": terms("Off the slide", "Alt Text pane"),
    "steps": ["Start at slide 1.", "Look for objects that cover something. Move them.", "Look at the four edges. Move or resize what hangs over.", "Right-click each picture, arrow, callout and table, and choose <strong>View Alt Text</strong>.", "Mark lines that are only there to look nice as <strong>decorative</strong>.", "Go to the next slide."],
    "powerpoint": ALTP, "excel": TIP_LOOK, "images": [img("three-checks")],
    "example": {"title": "Find two problems", "intro": "<p>Look at this slide. One object is off the slide, and one covers a bullet. Drag both to a good place.</p>", "deck": deck({**slide("Our garden", "We grow apples", "Come and pick some"), "pics": [pic("apple", 30.5, 9, 6, 6, "A red apple"), shape("round", 1, 6, 6.4, 8, 3, "Free on Friday", "paleyellow", **black)]}, tools=["exact", "place", "alt"]),
                "explain": ["The apple hangs off the right side.", "The yellow shape covers the second bullet.", "There is a lot of free space under the bullets."]},
    "mistakes": [{"wrong": "Checking only the slide that you changed last", "why": "An object on another slide can still cover something.", "right": "Look at every slide, from the first to the last"}],
    "practice": [
        task("Easy", "Say what it shows", "<p>Give the apple the alt text <strong>A red apple</strong>.</p>", deck(only("Our garden", pic("apple", 13, 7, 7, 7)), tools=["exact", "alt"]), deck(only("Our garden", pic("apple", 13, 7, 7, 7, "A red apple"))), "<p>One short sentence or a few words are enough.</p>"),
        task("Medium", "Only for show", "<p>The green line is too long: a part is off the slide. Make it <strong>29.21 cm</strong> wide. Then mark it as <strong>decorative</strong>.</p>", deck(only("Our garden", shape("line", 1, 2.33, 4.85, 40, 0, line="darkgreen", wt=3), pic("apple", 13, 7, 7, 7, "A red apple")), tools=["exact", "alt", "outline"]),
             deck(only("Our garden", shape("line", 1, 2.33, 4.85, 29.21, 0, line="darkgreen", wt=3, deco=True), pic("apple", 13, 7, 7, 7, "A red apple"))), "<p>The line gives no information, so a screen reader can skip it.</p>")],
    "remember": REM[6]})

(PC / "notes-3.json").write_text(json.dumps({
    "title": "Section 3 Notes: Objects on a Slide",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 3: exact size and position, lines and arrows, callout boxes, symbols, tables from given data, and checking every object, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-3.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
