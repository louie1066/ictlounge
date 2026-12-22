"""Builds content/powerpoint-course/notes-6.json (PowerPoint Basic, Section 6 notes). Run: python3 scripts/make_powerpoint_notes6.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, img, slide
from make_powerpoint_section2 import only
from make_powerpoint_section5 import pic
from make_powerpoint_section6 import ALIGN, FILL, FRONT, GROUP, OUTLINE, PANE, REM, SHAPES, SHIFT, SPACE, T, TEXTBOX, UNGROUP, sh


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


C = []
C.append({
    "id": "text-box-or-placeholder", "lesson": "text-box-or-placeholder", "title": "Text box or placeholder?",
    "intro": "<p>A <strong>placeholder</strong> comes with the layout. Use it for the title and the main text.</p><p>A <strong>text box</strong> is a box that you add yourself. Use it for something small, such as a label beside a picture.</p>",
    "terms": terms("Text box", "Label"),
    "steps": ["Click <strong>Insert</strong>, then <strong>Text Box</strong>.", "Drag on the slide to draw the box.", "Type one or two words.", "Press <kbd>Esc</kbd>. Drag the box close to the part that it names.", "Are the words 18 pt or bigger? If not, make them bigger."],
    "powerpoint": TEXTBOX, "images": [img("text-box-or-placeholder"), img("label-a-picture")],
    "example": {"title": "One text box, two layouts", "intro": "<p>Change the layout to Section Header. Watch which words move.</p>",
                "deck": deck(slide("Chess club", "Every Friday", "Room 12", pics=[sh("text", 23, 15, 8, text="Beginners welcome", ts=20)]), tools=["layout"]),
                "explain": ["The title and the text go to the places of the new layout.", "The text box stays where it is.", "That is good for a label, but not for your main text."]},
    "mistakes": [{"wrong": "A title in a text box", "why": "PowerPoint and screen readers do not know that it is the title.", "right": "Type the title in the title placeholder"}, {"wrong": "A label far away from the picture", "why": "People do not know what it belongs to.", "right": "Put the label close to the part"}],
    "practice": [
        task("Easy", "Name the animal", "<p>Add a text box that says <strong>Barn owl</strong> under or beside the picture.</p>", deck(only("Who is this?", pics=[pic("owl", x=9, y=5.4, w=15, alt="A brown owl on a branch at night")]), tools=["textbox", "place", "look"]),
             [only("Who is this?", pics=[pic("owl", x=9, y=5.4, w=15, alt="A brown owl on a branch at night"), sh("text", 14.5, 16, 6, text="Barn owl", ts=24)])], "<p>The label is close to the picture and does not cover it.</p>"),
        task("Medium", "A real title", "<p>The words <strong>Our new pond</strong> are in a text box. Delete the text box and type the title in its placeholder.</p>", deck(slide("", "Fish", "Frogs", "Water plants", pics=[sh("text", 3, 1.8, 14, text="Our new pond", ts=36)]), tools=["textbox", "place"]),
             [slide("Our new pond", "Fish", "Frogs", "Water plants")], "<p>It looks almost the same, but now the slide has a real title.</p>")],
    "remember": REM[1]})
C.append({
    "id": "insert-a-shape", "lesson": "insert-a-shape", "title": "Insert a shape and type in it",
    "intro": "<p>Shapes help you show things that are hard to say in words: what comes first, what belongs together, where to go.</p><p>Type the words <strong>in</strong> the shape. Then they always move with it.</p>",
    "terms": terms("Shape", "Shape Format tab"),
    "steps": ["Click <strong>Insert</strong>, then <strong>Shapes</strong>.", "Choose a shape and drag on the slide to draw it.", "Type your words while the shape is selected.", "Press <kbd>Esc</kbd> when you are ready.", "Drag a corner to resize it. Hold <kbd>Shift</kbd> to keep a circle round."],
    "powerpoint": {**SHAPES, "note": SHAPES["note"] + " " + SHIFT["note"]}, "images": [img("eight-shapes"), img("words-inside-a-shape"), img("shift-keeps-the-shape")],
    "example": {"title": "Words that travel", "intro": "<p>Move both boxes to the right. Which words come with their box?</p>",
                "deck": deck(only("Two boxes", pics=[sh("rect", 3, 5.6, 9, 4, text="I am inside", ts=24), sh("rect", 3, 11.6, 9, 4, fill="purple"), sh("text", 4.2, 12.9, 7, text="I am on top", ts=24, tc="white")]), tools=["shape", "place"]),
                "explain": ["The words in the first box are part of the shape.", "The words on the second box are in a text box of their own.", "So the second box leaves its words behind."]},
    "mistakes": [{"wrong": "A text box on top of a shape", "why": "The words stay behind when the shape moves.", "right": "Click the shape and type"}, {"wrong": "A long sentence in a small shape", "why": "The words do not fit, or they are too small to read.", "right": "Two or three words, or a bigger shape"}],
    "practice": [
        task("Easy", "Well done!", "<p>Insert a <strong>Star</strong> and type <strong>Well done</strong> in it. Make it big enough for the words.</p>", deck(only("Prize day"), tools=["shape", "size", "place"]), [only("Prize day", pics=[sh("star", 11, 5.2, 12, 12, text="Well done")])], "<p>A star has little space for words, so it must be big.</p>"),
        task("Medium", "What does Mia say?", "<p>Insert a <strong>Speech Bubble</strong> next to the penguin. Type <strong>It is cold here!</strong> in it.</p>", deck(only("At the South Pole", pics=[pic("penguin", x=4, y=6, w=8, alt="A penguin with a red scarf")]), tools=["shape", "size", "place", "fill", "look"]),
             [only("At the South Pole", pics=[pic("penguin", x=4, y=6, w=8, alt="A penguin with a red scarf"), sh("bubble", 13.5, 6, 12, 4.5, text="It is cold here!", ts=24)])], "<p>The point of the bubble is near the penguin, so people know who is speaking.</p>")],
    "remember": REM[2]})
C.append({
    "id": "fill-and-outline", "lesson": "fill-and-outline", "title": "Fill and outline",
    "intro": "<p>The <strong>fill</strong> is the colour inside. The <strong>outline</strong> is the line around the shape.</p><p>Use the same colour for things that belong together, and another colour for the one thing that is special.</p>",
    "terms": terms("Fill", "Outline", "Weight"),
    "steps": ["Click the shape.", "Click <strong>Shape Fill</strong> and choose a colour.", "Click <strong>Shape Outline</strong> for the colour of the line, or for <strong>No Outline</strong>.", "Click <strong>Shape Outline</strong>, then <strong>Weight</strong>, for a thicker line.", "Look at the words. Can people read them on the new colour?"],
    "powerpoint": {**OUTLINE, "note": "<strong>Shape Fill</strong> is the button above it. " + FILL["note"]}, "images": [img("fill-outline-weight"), img("readable-words-in-shapes")],
    "example": {"title": "One is special", "intro": "<p>Three of these boxes have the same look. Which one do you see first? Give another box the special colour.</p>",
                "deck": deck(only("Opening hours", pics=[sh("rect", 2.5 + 7.4 * k, 7.5, 6.6, 5, text=t, fill="orange" if t == "Sunday" else "paleblue", tc="black", line="", ts=24) for k, t in enumerate(("Thursday", "Friday", "Saturday", "Sunday"))]), tools=["fill", "outline", "look"]),
                "explain": ["Sunday has a strong colour, so people look there first.", "The other boxes have a quiet colour.", "The words are dark on every box, so everybody can read them."]},
    "mistakes": [{"wrong": "Every shape has another colour", "why": "People look for a meaning that is not there.", "right": "One colour for things that belong together"}, {"wrong": "White words on a yellow fill", "why": "The words are too pale to read.", "right": "Light fill, dark words"}],
    "practice": [
        task("Easy", "Stop!", "<p>Give this circle the fill <strong>Dark Red</strong> and <strong>No Outline</strong>.</p>", deck(only("At the crossing", pics=[sh("oval", 12.5, 6.5, 9, 9, text="STOP", ts=48, b=True)]), tools=["fill", "outline"]), [only("At the crossing", pics=[sh("oval", 12.5, 6.5, 9, 9, text="STOP", ts=48, b=True, fill="darkred", line="")])], "<p>White words on dark red are easy to read.</p>"),
        task("Medium", "A light box", "<p>Give this box the fill <strong>Pale Green</strong> and a <strong>Dark Green</strong> outline of <strong>3 pt</strong>. Then make the words easy to read.</p>", deck(only("Recycling", pics=[sh("round", 9, 6.5, 16, 7, text="Paper goes here", ts=32)]), tools=["fill", "outline", "look"]),
             [only("Recycling", pics=[sh("round", 9, 6.5, 16, 7, text="Paper goes here", ts=32, fill="palegreen", line="darkgreen", wt=3, tc="black")])], "<p>The words were white. On a pale fill they need a dark colour.</p>")],
    "remember": REM[3]})
C.append({
    "id": "front-and-back", "lesson": "front-and-back", "title": "Front and back",
    "intro": "<p>Objects lie on a slide like sheets of paper on a table. The newest one is on top.</p><p>Does something cover your words? Change the order. You do not have to delete anything.</p>",
    "terms": terms("Overlap", "Bring to Front", "Send to Back", "Selection Pane"),
    "steps": ["Right-click the object.", "Choose <strong>Bring to Front</strong> or <strong>Send to Back</strong>.", "Can you not see the object? Open the <strong>Selection Pane</strong> and click its name."],
    "powerpoint": {**FRONT, "note": FRONT["note"] + " The Selection Pane is at <strong>Home</strong>, <strong>Select</strong>, <strong>Selection Pane</strong> (Alt + F10). " + PANE["note"].split(". ")[0] + "."}, "images": [img("front-and-back"), img("selection-pane")],
    "example": {"title": "Three sheets of paper", "intro": "<p>Open the Selection Pane. Bring the first sheet to the front, then the second one. Watch the list change.</p>",
                "deck": deck(only("On my desk", pics=[sh("rect", 6 + 5 * k, 5.6 + 2 * k, 11, 7, text=t, fill=f, tc="black", ts=28) for k, (t, f) in enumerate((("First", "paleyellow"), ("Second", "paleblue"), ("Third", "palegreen")))]), tools=["order", "pane"]),
                "explain": ["The sheet at the top of the list is in front.", "Bring to Front moves its name to the top of the list.", "The places on the slide do not change."]},
    "mistakes": [{"wrong": "Making a shape again because it is hidden", "why": "The old one is still there, behind the other object.", "right": "Look for it in the Selection Pane"}, {"wrong": "A shape that covers a part of the text", "why": "People cannot read the words behind it.", "right": "Move it, or send it to the back and check the words"}],
    "practice": [
        task("Easy", "The moon", "<p>The cloud should cover a part of the moon. Bring the <strong>cloud</strong> (the grey oval) to the front.</p>", deck(only("A cloudy night", pics=[sh("oval", 8, 9, 14, 5, fill="grey", line=""), sh("oval", 15, 5.5, 7, 7, fill="paleyellow", line="")], skin="bg:darkblue"), tools=["order"]),
             [only("A cloudy night", pics=[sh("oval", 15, 5.5, 7, 7, fill="paleyellow", line="", id=2), sh("oval", 8, 9, 14, 5, fill="grey", line="", id=1)], skin="bg:darkblue")], "<p>Sending the moon to the back gives the same result.</p>"),
        task("Medium", "Two hidden words", "<p>Behind the big box there are <strong>two</strong> text boxes. Send the big box to the back so that people can read both.</p>", deck(only("A secret", pics=[sh("text", 11, 7.5, 11, text="Hello", ts=40, b=True), sh("text", 11, 11, 11, text="Can you see me?", ts=28), sh("round", 9, 6, 16, 9, fill="paleyellow")]), tools=["order", "pane"]),
             [only("A secret", pics=[sh("round", 9, 6, 16, 9, fill="paleyellow", id=3), sh("text", 11, 7.5, 11, text="Hello", ts=40, b=True, id=1), sh("text", 11, 11, 11, text="Can you see me?", ts=28, id=2)])], "<p>One click on Send to Back is faster than bringing two objects to the front.</p>")],
    "remember": REM[4]})
C.append({
    "id": "align-and-space-out", "lesson": "align-and-space-out", "title": "Align and space out shapes",
    "intro": "<p>A diagram looks clear when its shapes are in a straight line and the gaps are equal. You do not need to do that by eye.</p><p><strong>Align</strong> makes the line. <strong>Distribute</strong> makes the gaps equal.</p>",
    "terms": terms("Align", "Distribute"),
    "steps": ["Put the first and the last object in the right place.", "Click one object. Hold <kbd>Shift</kbd> and click the others.", "Click <strong>Align</strong>, then <strong>Align Middle</strong> (side by side) or <strong>Align Center</strong> (one above the other).", "Click <strong>Align</strong> again, then <strong>Distribute Horizontally</strong> or <strong>Distribute Vertically</strong>."],
    "powerpoint": {**ALIGN, "note": ALIGN["note"] + " Distribute is in the same list."}, "images": [img("align-objects"), img("distribute-objects")],
    "example": {"title": "From top to bottom", "intro": "<p>Select all three boxes. Use <strong>Align Center</strong>, then <strong>Distribute Vertically</strong>.</p>",
                "deck": deck(only("A morning", pics=[sh("round", 12, 5.2, 9, 2.6, text="Wake up", ts=20), sh("round", 14.5, 8.4, 9, 2.6, text="Eat breakfast", ts=20), sh("round", 10.5, 14.4, 9, 2.6, text="Go to school", ts=20)]), tools=["lineup", "pane"]),
                "explain": ["Align Center puts the middles of the boxes under each other.", "Distribute Vertically makes the gaps from top to bottom equal.", "The first and the last box keep their height on the slide."]},
    "mistakes": [{"wrong": "Align Left for boxes that stand side by side", "why": "They all jump to the same place, on top of each other.", "right": "Align Top, Middle or Bottom. Undo helps if it goes wrong"}, {"wrong": "Moving every box by hand", "why": "The row is almost straight, and that looks like a mistake.", "right": "Select them all and use Align"}],
    "practice": [
        task("Easy", "In one row", "<p>Put the three stars in one straight row. Use <strong>Align Middle</strong>.</p>", deck(only("Three stars for you", pics=[sh("star", 4, 6, 6, 6, fill="orange"), sh("star", 14, 9, 6, 6, fill="orange"), sh("star", 24, 7, 6, 6, fill="orange")]), tools=["lineup", "pane"]),
             [only("Three stars for you", pics=[sh("star", x, 7.5, 6, 6, fill="orange") for x in (4, 14, 24)])], "<p>All three stars have the same middle now.</p>"),
        task("Medium", "Equal gaps", "<p>Make the gaps between the four boxes equal. Do not move the first and the last box.</p>", deck(only("The seasons", pics=[sh("rect", x, 8, 6, 5, text=t, ts=20) for x, t in ((2, "Spring"), (8.6, "Summer"), (16, "Autumn"), (25.8, "Winter"))]), tools=["lineup", "pane"]),
             [only("The seasons", pics=[sh("rect", round(2 + 7.933 * k, 2), 8, 6, 5, text=t, ts=20) for k, t in enumerate(("Spring", "Summer", "Autumn", "Winter"))])], "<p>Select all four, then use Distribute Horizontally.</p>")],
    "remember": REM[5]})
C.append({
    "id": "group-shapes", "lesson": "group-shapes", "title": "Group shapes",
    "intro": "<p>When a drawing is ready, <strong>group</strong> its parts. Then you can move it, copy it or change its size, and nothing gets lost.</p><p>To change one part, <strong>ungroup</strong> it first.</p>",
    "terms": terms("Group", "Ungroup"),
    "steps": ["Select all the parts with <kbd>Shift</kbd> + click.", "Press <kbd>Ctrl</kbd> + <kbd>G</kbd>.", "Move the group, or drag a corner to change its size.", "To split it, click it and press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>G</kbd>."],
    "powerpoint": {**GROUP, "note": "To split the group, use <strong>Ungroup</strong> in the same list. " + UNGROUP["note"]}, "images": [img("group-and-ungroup")],
    "example": {"title": "A robot", "intro": "<p>This robot is one group. Move it. Then ungroup it, and give the head another colour.</p>",
                "deck": deck(only("Our robot", pics=[sh("round", 12, 9.6, 9, 6.4, fill="teal", grp=1), sh("round", 13.8, 5, 5.4, 4.2, fill="grey", grp=1), sh("oval", 14.8, 6.3, 1.2, 1.2, fill="yellow", grp=1), sh("oval", 17, 6.3, 1.2, 1.2, fill="yellow", grp=1)]), tools=["group", "fill", "place", "size", "pane"]),
                "explain": ["One click selects all four parts, because they are a group.", "After Ungroup, you can click one part.", "Group the parts again when you are ready."]},
    "mistakes": [{"wrong": "Moving a drawing one part at a time", "why": "The parts do not fit together any more.", "right": "Group first, then move"}, {"wrong": "Trying to group a shape with the slide title", "why": "The title is a placeholder, so the Group button is grey.", "right": "Group only shapes, text boxes and pictures"}],
    "practice": [
        task("Easy", "Make a snowman", "<p>Group the three circles of the snowman.</p>", deck(only("Winter fun", pics=[sh("oval", 13.4, 11.4, 6, 6, fill="white"), sh("oval", 14.2, 7.9, 4.4, 4.4, fill="white"), sh("oval", 14.9, 5.1, 3, 3, fill="white")], skin="bg:paleblue"), tools=["group", "pane", "place"]),
             [only("Winter fun", pics=[sh("oval", 13.4, 11.4, 6, 6, fill="white", grp=1), sh("oval", 14.2, 7.9, 4.4, 4.4, fill="white", grp=1), sh("oval", 14.9, 5.1, 3, 3, fill="white", grp=1)], skin="bg:paleblue")], "<p>Now one click selects the whole snowman.</p>"),
        task("Medium", "Move the label too", "<p>Group the sun and its label. Then move the group to the <strong>left side</strong>.</p>", deck(only("The weather today", pics=[pic("sun", x=21, y=6, w=8, alt="A smiling sun"), sh("text", 22.4, 14.6, 6, text="30 degrees", ts=24)]), tools=["group", "pane", "place"]),
             [only("The weather today", pics=[{**pic("sun", x=5, y=6, w=8, alt="A smiling sun"), "grp": 1}, sh("text", 6.4, 14.6, 6, text="30 degrees", ts=24, grp=1)])], "<p>The label stays under the sun, because both are in one group.</p>")],
    "remember": REM[6]})

(PC / "notes-6.json").write_text(json.dumps({
    "title": "Section 6 Notes: Shapes and Text Boxes",
    "summary": "Detailed notes for PowerPoint Basic Section 6: text boxes and placeholders, inserting shapes and typing in them, fill and outline, front and back, align and distribute, and groups, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-6.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
