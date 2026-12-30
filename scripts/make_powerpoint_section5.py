"""Builds content/powerpoint-course/section-5.json (PowerPoint Basic, Section 5 Pictures). Run: python3 scripts/make_powerpoint_section5.py
Drawings: scripts/make_powerpoint_pics.py. Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes5.py. Practice files: scripts/make_powerpoint_practice.py 5.

Checked on 23 Dec 2026 against Microsoft support: Insert a picture (Insert > Pictures > This Device, Stock Images, Online Pictures with a Creative Commons choice; Mac: Picture from File),
resize (a corner sizing handle keeps the proportions), Guides for arranging things on a slide (smart guides are red dashed lines; View > Guides, View > Gridlines), Crop a picture (Picture
Format > Crop, Esc to finish, cropped parts stay in the file, Compress Pictures > Delete cropped areas of pictures), Reset a picture, alt text (Picture Format > Alt Text, or right-click >
View Alt Text, one or two sentences, Mark as decorative), What am I allowed to use premium creative content for (Stock Images: in Microsoft 365 apps only).
Not from a Microsoft page: a picture goes into an empty content box (rdpslides.com, Indezine), Reset Picture & Size brings back cropped parts (TechRepublic). Both are in the checks for Mark.
Animal facts: octopus (Natural History Museum; National Aquarium), giraffe (San Diego Zoo; Australian Museum), penguin (NOAA; National Geographic)."""
import json

from make_powerpoint_pics import SIZES as NEW
from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import lines, only, two, txt
from make_word_pics import SIZES as OLD

SIZES = {**OLD, **NEW}
BOX = {("content", "body"): (2.33, 5.07, 29.21, 12.09), ("two", "body"): (2.33, 5.07, 14.39, 12.09), ("two", "body2"): (17.14, 5.07, 14.39, 12.09)}   # as AREAS in js/powerpoint-course.js

# Key word cards and Remember boxes, as Mark approved them (23 Dec 2026)
T = {
    "Insert tab": "The part of the ribbon where you add things to a slide, such as pictures.",
    "Picture Format tab": "A tab of picture tools. It shows only when a picture is selected.",
    "Sizing handle": "A small circle on the edge of a selected picture. Drag it to change the size.",
    "Proportions": "How wide a picture is compared with how tall it is.",
    "Object": "Anything on a slide that you can select and move, such as a picture or a text box.",
    "Smart guides": "Dashed lines that appear when the object you are moving lines up with something else.",
    "Nudge": "To move an object a tiny bit with the arrow keys.",
    "Crop": "To hide the parts of a picture that you do not want to show.",
    "Compress Pictures": "A tool that makes picture files smaller. It can also delete the cropped parts.",
    "Alt text": "A short description of a picture. A screen reader reads it aloud.",
    "Screen reader": "A program that reads out what is on the screen for people who cannot see it well.",
    "Decorative": "Only there to look nice. A decorative picture gives no information.",
    "Copyright": "The law that lets the maker of a picture decide who may copy and use it.",
    "Licence": "Permission that says how you may use someone\u2019s work.",
    "Creative Commons": "A set of licences that let you use someone\u2019s work for free if you follow the rules.",
    "Stock Images": "A library of pictures inside PowerPoint that you can add to your slides.",
    "Credit": "To say who made something that you use.",
}
REM = {
    1: ["To add a picture, choose Insert, then Pictures.", "If the slide has an empty content box, the picture goes into it."],
    2: ["Drag a corner handle to resize a picture. Dragging a side handle can stretch it.", "Make the picture big enough for people at the back to see."],
    3: ["Drag a picture to move it. Let the smart guides help you line it up.", "Use the arrow keys for tiny moves."],
    4: ["Crop a picture to show only the part that matters.", "Cropped parts are hidden, not gone. They can stay in the file until you delete them with Compress Pictures."],
    5: ["Alt text is for people who cannot see the picture. Say what matters in one or two sentences.", "Mark a picture as decorative only when it gives no information."],
    6: ["A picture you find online usually belongs to someone.", "Check that you may use it, and credit the maker if the licence asks."],
}

# "In PowerPoint" boxes
INSERT = {"path": "Insert > Pictures > This Device", "note": "<strong>This Device</strong> means your own computer. On a Mac it is called <strong>Picture from File</strong>. Our practice slides have drawings to choose from, so you do not need a file here."}
SELECT = {"mouse": "click the picture once to select it", "win": "Delete", "mac": "Delete", "note": "The Delete key takes away the selected picture. <strong>Undo</strong> brings it back."}
SIZE = {"path": "Picture Format > Size", "note": "The <strong>Height</strong> and <strong>Width</strong> boxes are at the right end of the tab. When you change one of them, PowerPoint changes the other to match."}
RESET = {"path": "Picture Format > Reset Picture > Reset Picture & Size", "note": "Click the small arrow beside <strong>Reset Picture</strong> to find it. It takes away other changes too, such as cropping."}
GUIDES = {"path": "View > Guides", "note": "Smart guides show by themselves while you drag. <strong>Guides</strong> and <strong>Gridlines</strong> on the View tab are other lines that can help. Your audience never sees any of them."}
CROP = {"path": "Picture Format > Crop", "win": "Esc (to finish)", "note": "Click the picture part of the Crop button. The arrow below it has more choices, such as cropping to the shape of a circle."}
COMPRESS = {"path": "Picture Format > Compress Pictures", "note": "Check that <strong>Delete cropped areas of pictures</strong> has a tick. Click OK, then save the file. After that you cannot bring the hidden parts back. Our practice slides do not have this button."}
ALTBOX = {"path": "Picture Format > Alt Text", "mouse": "right-click the picture, then click View Alt Text", "note": "PowerPoint may write alt text for you. Always read it, because it can be wrong."}
DECO = {"path": "Picture Format > Alt Text > Mark as decorative", "note": "The box for the words turns grey, because a decorative picture needs no words."}
ONLINE = {"path": "Insert > Pictures > Online Pictures", "note": "The search can show only pictures with a <strong>Creative Commons</strong> licence. You still have to read the licence of each picture yourself."}
STOCK = {"path": "Insert > Pictures > Stock Images", "note": "You may use these pictures on your slides and in other Microsoft 365 files. You may not take them out to use somewhere else, such as on your own website."}


def term(word):
    return {"word": word, "say": T[word]}


def pic(name, box="", x=None, y=None, w=None, h=None, crop=(0, 0, 0, 0), alt="", deco=False, lay="two"):
    """A picture on a slide. With a box and no size it fills that box (lay: the layout of the slide). Without h it keeps its proportions."""
    a, b = SIZES[name][0] * (1 - (crop[0] + crop[2]) / 100), SIZES[name][1] * (1 - (crop[1] + crop[3]) / 100)
    if box and w is None:
        bx, by, bw, bh = BOX[lay, box]
        k = min(bw / a, bh / b)
        x, y, w, h = bx + (bw - a * k) / 2, by + (bh - b * k) / 2, a * k, b * k
    w = w or a
    h = h or w * b / a
    p = {"pic": name, **{k: round(v, 2) for k, v in (("x", (33.87 - w) / 2 if x is None else x), ("y", (19.05 - h) / 2 if y is None else y), ("w", w), ("h", h))}}
    return {**p, **({"crop": list(crop)} if any(crop) else {}), **({"alt": alt} if alt else {}), **({"deco": True} if deco else {}), **({"box": box} if box else {})}


def P(n, name, label, fail, **kw):   # the picture is on slide n, and is as in kw (PPT_PIC_KEYS in generate.py)
    return chk("picture", label, f"The {fail}", slide=n, pic=name, **kw)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    CAT = two("Smoky, our cat", ["Grey and white", "Loves warm places"])
    BOATS = two("Boats on our lake", ["Free rides on Sunday", "Life jackets for everyone"], pics=[pic("bicycle", "body2", alt="An orange bicycle")])
    STALL = [first("Our Market Stall", "By Class 8"), two("Fruit", ["From the tree behind the hall", "Picked this morning"]), two("Flowers", ["From the school garden", "Three colours"])]
    out.append({
        "id": "insert-a-picture", "title": "Insert a Picture",
        "summary": "Add a picture to a slide, find out where it goes, select it and take it away again.",
        "steps": [
            {"type": "learn", "title": "Add a picture",
             "html": "<p>You can tell people about your cat. But it is quicker to <strong>show</strong> her. For that, you need the Insert tab.</p><!--term-->"
                     "<p>This slide has the layout Two Content. The text is on the left, and the box on the right is empty.</p><p>Try it: click <strong>Pictures</strong>, then <strong>Cat</strong>.</p>",
             "terms": [term("Insert tab")], "image": img("insert-a-picture"), "deck": deck(CAT, tools=["pic"]),
             "after": "<p>The cat went into the empty box by itself, and it has the right size for the box.</p>",
             "powerpoint": INSERT, "cheat": [{"code": "Insert > Pictures", "say": "Adds a picture to the slide"}]},
            {"type": "quiz", "ask": "A slide has text on the left and an empty box on the right. You insert a picture. Where does it go?",
             "options": ["Into the empty box", "Into the title", "Behind the text", "Onto a new slide"],
             "answer": 0, "explain": "An empty content box is ready for text or a picture. The picture takes its place."},
            {"type": "learn", "title": "Select it, or take it away",
             "html": "<p>Click a picture to <strong>select</strong> it. You see a line and eight small circles around it, and one more tab with tools.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Insert the <strong>Apple</strong>. This slide has no empty box, so the picture is in the middle of the slide.</li><li>Click beside the apple. The Picture Format buttons go away.</li>"
                     "<li>Click the apple. They are back.</li><li>Press <kbd>Delete</kbd>, or click the <strong>Delete</strong> button.</li></ol>",
             "terms": [term("Picture Format tab")], "image": img("picture-format-tab"), "deck": deck(only("Our apple tree"), tools=["pic", "size"]),
             "after": "<p>Did you delete the wrong picture? <strong>Undo</strong> brings it back.</p>",
             "powerpoint": SELECT, "cheat": [{"code": "Click a picture", "say": "Selects it and shows the Picture Format tab"}, {"code": "Delete", "say": "Takes away the selected picture"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You insert a picture of a kite on this slide. What happens?",
             "deck": deck(only("Kite day")),
             "options": ["It lands on the slide, and you choose its place", "PowerPoint says that there is no room", "It takes the place of the title", "It goes to the next slide"],
             "answer": 0, "explain": "The layout Title Only has no empty content box. The picture still goes on the slide, and then you move it to a good place."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click the [[Insert]] tab.", "2. Click [[Pictures]].", "3. Choose a picture."],
             "extra": ["Design", "Layout"],
             "explain": "The Insert tab has everything that you can add to a slide."},
            {"type": "code", "title": "Find the mistake: the wrong picture",
             "html": "<p>This slide is about boats, but it shows a bicycle.</p><ul><li>Delete the bicycle.</li><li>Insert the <strong>Sailing boat</strong>.</li></ul>",
             "deck": deck(BOATS, tools=["pic"]),
             "hint": "Click the bicycle and press Delete. The box on the right is empty again. Then click Pictures and choose Sailing boat.",
             "checks": [P(1, "bicycle", "The bicycle is gone", "bicycle {got}. Click it and press Delete.", gone=True), P(1, "sailboat", "The sailing boat is in the right box", "sailing boat {got}. Delete the bicycle first, then insert the boat.", box="body2")],
             "solution": lines([BOATS], "[Delete Bicycle from slide 1]", "[Insert Sailing boat on slide 1]")},
            {"type": "code", "title": "Your turn: pictures for a stall",
             "html": "<p>Two slides in this talk have an empty box.</p><ul><li>Slide 2: insert the <strong>Apple</strong>.</li><li>Slide 3: insert the <strong>Flower</strong>.</li></ul>",
             "deck": deck(*STALL, tools=["pic"]),
             "hint": "Click the thumbnail of slide 2 before you insert the apple. Then go to slide 3 for the flower.",
             "checks": [P(2, "apple", "Slide 2 has the apple in the right box", "apple {got}. It should be in the empty box.", box="body2"), P(3, "flower", "Slide 3 has the flower in the right box", "flower {got}. It should be in the empty box.", box="body2"),
                        chk("pictures", "There are two pictures in the talk", "{got}. There should be two.", is_=2)],
             "solution": lines(STALL, "[Insert Apple on slide 2]", "[Insert Flower on slide 3]")},
        ]})

    # ---------- Lesson 2 ----------
    THIN = two("Meet the penguin", ["It is a bird", "It cannot fly"], pics=[pic("penguin", "body2", x=17.5, y=8.5, w=14, h=5, alt="A penguin with a red scarf")])
    TINY = two("Lighthouses", ["They warn ships", "They stand by the sea"], pics=[pic("lighthouse", "body2", x=22.8, y=9.1, w=3, alt="A red and white lighthouse")])
    out.append({
        "id": "resize-from-a-corner", "title": "Resize from a Corner",
        "summary": "Make a picture bigger or smaller, repair a stretched one, and make sure that everybody can see it.",
        "steps": [
            {"type": "learn", "title": "Drag a corner",
             "html": "<p>Click a picture and look at the small circles around it.</p><!--term-->"
                     "<p>Try it: click the frog. Drag a circle at a <strong>corner</strong> away from the picture. Then drag it back in. You can also use the buttons <strong>Bigger</strong> and <strong>Smaller</strong>.</p>",
             "terms": [term("Sizing handle")], "image": img("corner-or-side-handles"), "deck": deck(only("Tree frogs have sticky feet", pics=[pic("frog", alt="A green frog on a leaf")]), tools=["size"]),
             "after": "<p>The frog changed its size, but it still looks like the same frog.</p>",
             "powerpoint": SIZE, "cheat": [{"code": "Drag a corner handle", "say": "Changes the size and keeps the shape"}]},
            {"type": "quiz", "ask": "You want to make a photo of your friend smaller. Which handle do you drag?",
             "options": ["One at a corner", "The one at the top", "The one on the left", "The one at the bottom"],
             "answer": 0, "explain": "A corner changes the width and the height together. A side handle would make your friend look too thin or too wide."},
            {"type": "learn", "title": "Repair a stretched picture",
             "html": "<p>Every picture has its own <strong>proportions</strong>.</p><!--term-->"
                     "<p>If only the width changes, the proportions are wrong. The picture looks stretched.</p>"
                     "<p>Try it: click the penguin and drag the circle in the middle of the <strong>right side</strong>. Poor penguin! Now click <strong>Reset Picture &amp; Size</strong>.</p>",
             "terms": [term("Proportions")], "image": img("stretched-and-correct"), "deck": deck(only("A penguin", pics=[pic("penguin", alt="A penguin with a red scarf")]), tools=["size"]),
             "after": "<p>Now type <strong>9</strong> in the <strong>Width</strong> box and press <kbd>Enter</kbd>. The height changes too, so the size boxes keep the proportions.</p>",
             "powerpoint": RESET, "cheat": [{"code": "Reset Picture & Size", "say": "Gives a picture its first size and shape again"}, {"code": "Height and Width", "say": "Set an exact size. The proportions stay"}]},
            {"type": "learn", "title": "Can people see it?",
             "html": "<p>On your own screen, a small picture is easy to see. In a big room it is not.</p><p>A picture beside text can fill about <strong>half</strong> of the slide. Leave a little space around it, so that it does not touch the words or the edge.</p>"
                     "<p>Try it: make this sailing boat bigger until it fills most of the right half.</p>",
             "image": img("big-enough-to-see"), "deck": deck(two("A day on the lake", ["Bring a hat", "Bring a sandwich"], pics=[pic("sailboat", "body2", x=22, y=9.5, w=4.5, alt="A sailing boat on a lake")]), tools=["size", "place"]),
             "after": "<p>Run your slide show and take a few steps back. Can you still see what the picture shows?</p>", "cheat": [{"code": "About half the slide", "say": "A good size for a picture beside text"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This picture is 8 cm wide and 6 cm high. You type 16 in the Width box. How high is it now?",
             "deck": deck(only("A frog", pics=[pic("frog", alt="A green frog on a leaf")])),
             "options": ["12 cm", "6 cm", "16 cm", "14 cm"],
             "answer": 0, "explain": "The width is two times as big, so the height is two times as big too: 6 \u00d7 2 = 12."},
            {"type": "fill", "ask": "Complete the sentences about size.",
             "code": ["Drag a [[corner]] handle.", "Then the picture keeps", "its [[proportions]]."],
             "extra": ["side", "colours"],
             "explain": "A side handle changes only the width or only the height."},
            {"type": "code", "title": "Find the mistake: a flat penguin",
             "html": "<p>Somebody dragged a side handle, and now this penguin looks flat. Give it its own shape again. It must stay on the slide and not cover the words.</p>",
             "deck": deck(THIN, tools=["size", "place"]),
             "hint": "Click the penguin, then click Reset Picture & Size.",
             "checks": [P(1, "penguin", "The penguin is not stretched", "penguin {got}. Try Reset Picture & Size.", whole=True), P(1, "penguin", "All of the penguin is on the slide, beside the words", "penguin {got}.", inside=True, clear=True)],
             "solution": lines([THIN], "[Picture Penguin, slide 1: Reset]")},
            {"type": "code", "title": "Your turn: for the people at the back",
             "html": "<p>This lighthouse is only 3 cm wide. Nobody at the back can see it.</p><ul><li>Make it about <strong>9 cm</strong> wide (from 8.5 to 10 cm).</li><li>Keep its proportions.</li><li>Keep it on the slide, beside the words.</li></ul>",
             "deck": deck(TINY, tools=["size", "place"]),
             "hint": "Click the lighthouse and type 9 in the Width box, or drag a corner. If a part is off the slide, drag the picture back.",
             "checks": [P(1, "lighthouse", "The lighthouse is from 8.5 to 10 cm wide", "lighthouse {got}. It should be from 8.5 to 10 cm wide.", min_w=8.5, max_w=10), P(1, "lighthouse", "It is not stretched", "lighthouse {got}. Drag a corner, not a side.", whole=True),
                        P(1, "lighthouse", "All of it is on the slide, beside the words", "lighthouse {got}.", inside=True, clear=True)],
             "solution": lines([TINY], "[Picture Lighthouse, slide 1: 9 cm wide]")},
        ]})

    # ---------- Lesson 3 ----------
    OVER = slide("Our boat trip", "Leave at nine", "Bring a hat", "Bring some lunch", pics=[pic("sailboat", x=3.5, y=6, w=12, alt="A sailing boat on a lake")])
    PAIR = only("At the market", pics=[pic("apple", x=5, y=7, w=8, alt="A red apple"), pic("flower", x=20, y=9.4, w=6.4, alt="A pink flower")])
    out.append({
        "id": "move-and-line-up", "title": "Move a Picture and Line It Up",
        "summary": "Drag a picture to a good place, use smart guides to line it up, and make tiny moves with the arrow keys.",
        "steps": [
            {"type": "learn", "title": "Drag it to a new place",
             "html": "<p>In PowerPoint, each thing on a slide is an <strong>object</strong>. You can move one without moving the others.</p><!--term-->"
                     "<p>Try it: point at the middle of the kite and drag it to the <strong>right</strong> side of the slide. Do not use the circles, because they change the size.</p>",
             "terms": [term("Object")], "deck": deck(slide("Kite day", "Sunday at ten", "At Hill Park", pics=[pic("kite", x=13, y=8, alt="A colourful kite")]), tools=["place"]),
             "after": "<p>On a phone or with a keyboard, click the arrow buttons.</p>", "cheat": [{"code": "Drag the middle of a picture", "say": "Moves it"}]},
            {"type": "quiz", "ask": "You want to move a picture and keep its size. Where do you start to drag?",
             "options": ["In the middle of the picture", "On a corner handle", "On a side handle", "Beside the picture"],
             "answer": 0, "explain": "The handles change the size. The middle of the picture moves it."},
            {"type": "learn", "title": "Smart guides",
             "html": "<p>Two pictures side by side look tidy when they are level. You do not need a ruler for that.</p><!--term-->"
                     "<p>Try it: drag the sun slowly up and down beside the flower. Do you see the red lines? When a line shows, let go.</p>",
             "terms": [term("Smart guides")], "image": img("smart-guides"), "deck": deck(only("Sun and flower", pics=[pic("flower", x=6, y=7.5, w=7, alt="A pink flower"), pic("sun", x=20, y=5.2, w=8.4, alt="A smiling sun")]), tools=["place"]),
             "after": "<p>The lines also show the middle of the slide. They are only for you. Nobody sees them in the slide show.</p>",
             "powerpoint": GUIDES, "cheat": [{"code": "Red dashed lines", "say": "Your picture lines up with something else"}]},
            {"type": "learn", "title": "Just a tiny bit",
             "html": "<p>Sometimes a picture is almost in the right place. Then dragging is too much.</p><!--term-->"
                     "<p>Try it: click the apple and press the <strong>right arrow</strong> key a few times. For even smaller moves, hold down <kbd>Ctrl</kbd> and press an arrow key.</p>",
             "terms": [term("Nudge")], "image": img("nudge-with-the-arrow-keys"), "deck": deck(only("An apple a day", pics=[pic("apple", w=8, y=6.5, x=8, alt="A red apple")]), tools=["place"]),
             "powerpoint": {"mouse": "click the picture to select it", "win": "Arrow keys", "mac": "Arrow keys", "note": "If the cursor is in a text box, the arrow keys move the cursor. Click the picture first."},
             "cheat": [{"code": "Arrow keys", "say": "Move the selected picture a tiny bit"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cat is selected. You press the up arrow key once. What happens?",
             "deck": deck(only("Our cat", pics=[pic("cat", alt="A grey cat")])),
             "options": ["The cat moves up a tiny bit", "The cat gets taller", "The slide before this one opens", "The title moves up"],
             "answer": 0, "explain": "The arrow keys move the object that is selected. One press is one small step."},
            {"type": "fill", "ask": "Complete the sentences about moving.",
             "code": ["[[Smart guides]] are red lines.", "They show when things [[line up]].", "Arrow keys [[nudge]] a picture."],
             "extra": ["Bullets", "print"],
             "explain": "Use the mouse for big moves and the arrow keys for tiny ones."},
            {"type": "code", "title": "Find the mistake: a boat on the words",
             "html": "<p>The boat covers the points, so nobody can read them. Move the boat to the <strong>right side</strong>. All of it must stay on the slide.</p>",
             "deck": deck(OVER, tools=["place", "size"]),
             "hint": "Drag the middle of the boat to the right until all the points are free.",
             "checks": [P(1, "sailboat", "The boat is on the right side", "boat {got}.", side="right"), P(1, "sailboat", "The boat does not cover the words", "boat {got}. Move it further to the right.", clear=True), P(1, "sailboat", "All of the boat is on the slide", "boat {got}. Move it back a little.", inside=True, whole=True)],
             "solution": lines([OVER], "[Picture Sailing boat, slide 1: 18.5 cm from the left, 7 cm from the top]")},
            {"type": "code", "title": "Your turn: make them level",
             "html": "<p>The flower hangs lower than the apple. Move the flower so that the two pictures are <strong>level</strong>: the same top, the same middle or the same bottom. Do not move the apple.</p>",
             "deck": deck(PAIR, tools=["place"]),
             "hint": "Drag the flower up slowly. Let go when a red line goes through both pictures. The arrow buttons jump to the line too.",
             "checks": [P(1, "flower", "The flower is level with the apple", "flower {got}. Wait for a red line, then let go.", level="apple"), P(1, "flower", "The flower is on the right side of the slide", "flower {got}.", side="right", inside=True, clear=True),
                        P(1, "apple", "The apple is still on the left", "apple {got}.", side="left")],
             "solution": lines([PAIR], "[Picture Flower, slide 1: level with Apple]")},
        ]})

    # ---------- Lesson 4 ----------
    HEADLESS = two("Rex needs a walk", ["Every day at four", "He loves the park"], pics=[pic("dog", "body2", crop=(62, 0, 0, 0), alt="A brown dog in the park")])
    NIGHT = two("Owls at night", ["They see well in the dark", "They fly without a sound"], pics=[pic("owl", "body2", alt="A brown owl on a branch at night")])
    out.append({
        "id": "crop-a-picture", "title": "Crop a Picture",
        "summary": "Hide the parts of a picture that you do not need, and find out what happens to the hidden parts.",
        "steps": [
            {"type": "learn", "title": "Hide what you do not need",
             "html": "<p>This is a nice photo of a dog. But what do you see first? The rubbish bin!</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the picture, then click <strong>Crop</strong>.</li><li>Drag the black handle on the <strong>left</strong> side inwards, until the bin is gone. The button <strong>Crop left</strong> does the same job.</li><li>Click <strong>Crop</strong> again.</li></ol>",
             "terms": [term("Crop")], "image": img("crop-a-picture"), "deck": deck(only("This is Rex", pics=[pic("dog", y=5.6, alt="A brown dog in the park")]), tools=["crop"]),
             "after": "<p>The dog did not change its size. There is only less around it.</p>",
             "powerpoint": CROP, "cheat": [{"code": "Picture Format > Crop", "say": "Hides parts of a picture"}]},
            {"type": "quiz", "ask": "What is the difference between Crop and Resize?",
             "options": ["Crop hides a part. Resize changes all of the picture", "Crop makes a copy. Resize does not", "Crop is for photos. Resize is for drawings", "Crop deletes the picture. Resize moves it"],
             "answer": 0, "explain": "After Resize you still see everything, but bigger or smaller. After Crop you see less of the picture."},
            {"type": "learn", "title": "Crop first, then make it bigger",
             "html": "<p>Is the important thing small in a big photo? Crop away the empty space. Then there is room to make the rest bigger.</p>"
                     "<p>Try it: crop the kite picture from the <strong>bottom</strong>, so that you see only the kite and not its tail. Click <strong>Crop</strong> again. Then make it bigger.</p>",
             "deck": deck(two("The best kite", ["Made by Mia", "From an old raincoat"], pics=[pic("kite", "body2", x=21, y=7, w=6, alt="A colourful kite")]), tools=["crop", "size", "place"]),
             "after": "<p>Now people look at the kite straight away.</p>", "cheat": [{"code": "Crop, then resize", "say": "Makes the important part bigger"}]},
            {"type": "learn", "title": "Hidden, but not gone",
             "html": "<p>Crop only <strong>hides</strong> a part of the picture. The hidden part can stay in your file. Somebody who gets the file can bring it back.</p>"
                     "<p>Most of the time that is useful, because you can change your mind. But what if the hidden part shows your address, or a person who does not want to be seen? Then delete it.</p><!--term-->"
                     "<p>Try it: this picture was cropped. Click it, then click <strong>Reset Picture &amp; Size</strong>. What was hidden?</p>",
             "terms": [term("Compress Pictures")], "image": img("cropped-parts-stay-in-the-file"), "deck": deck(only("Who is a good dog?", pics=[pic("dog", crop=(40, 0, 0, 0), alt="A brown dog in the park")]), tools=["crop"]),
             "powerpoint": COMPRESS, "cheat": [{"code": "Compress Pictures", "say": "Can delete the cropped parts from the file"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "This picture is 14 cm wide. You crop half of it at the left. How wide is it now?",
             "deck": deck(only("Rex", pics=[pic("dog", y=5.6, alt="A brown dog in the park")])),
             "options": ["7 cm", "14 cm", "28 cm", "0 cm"],
             "answer": 0, "explain": "Half of the picture is hidden, so you see the other half: 7 cm. The height is the same as before."},
            {"type": "fill", "ask": "Complete the sentences about cropping.",
             "code": ["Crop [[hides]] a part.", "To delete the hidden part, use", "[[Compress Pictures]]."],
             "extra": ["copies", "Alt Text"],
             "explain": "Tick Delete cropped areas of pictures, click OK and save the file."},
            {"type": "code", "title": "Find the mistake: where is the face?",
             "html": "<p>Somebody cropped too much at the left, and half of the dog's face is missing. Crop the picture again. You should see <strong>all of the dog</strong>, but <strong>not the rubbish bin</strong>.</p>",
             "deck": deck(HEADLESS, tools=["crop", "size", "place"]),
             "hint": "Click the picture, click Crop and drag the left handle outwards. Or click Reset Picture & Size and start again.",
             "checks": [P(1, "dog", "You see all of the dog, but not the bin", "picture of the dog {got}.", crop={"left": [24, 49]}), P(1, "dog", "The other sides are not cropped", "picture of the dog {got}.", crop={"top": [0, 5], "right": [0, 5], "bottom": [0, 5]}),
                        P(1, "dog", "The picture is on the slide, beside the words", "picture of the dog {got}.", inside=True, clear=True, whole=True)],
             "solution": lines([HEADLESS], "[Picture Dog, slide 1: Crop left 40%, 13 cm wide, 18 cm from the left]")},
            {"type": "code", "title": "Your turn: bring the owl closer",
             "html": "<p>The owl is small, and most of this picture is dark sky.</p><ol><li>Crop the picture at the <strong>left</strong>. Hide from 30% to 64% of it, so that the moon is gone and all of the owl is still there.</li><li>Then make the picture at least <strong>8 cm</strong> wide.</li><li>Keep it on the slide, beside the words.</li></ol>",
             "deck": deck(NIGHT, tools=["crop", "size", "place"]),
             "hint": "Each click on Crop left hides 5%. Ten clicks hide half of the picture. Then type 8.5 in the Width box.",
             "checks": [P(1, "owl", "The moon is hidden, and you see all of the owl", "picture of the owl {got}.", crop={"left": [30, 64], "right": [0, 5], "top": [0, 15], "bottom": [0, 10]}), P(1, "owl", "The picture is at least 8 cm wide", "picture of the owl {got}. Make it bigger.", min_w=8),
                        P(1, "owl", "It is on the slide, beside the words, and not stretched", "picture of the owl {got}.", inside=True, clear=True, whole=True)],
             "solution": lines([NIGHT], "[Picture Owl, slide 1: Crop left 50%, 8.5 cm wide]")},
        ]})

    # ---------- Lesson 5 ----------
    BADALT = two("The tallest animal", ["Giraffes live in Africa", "They eat leaves from high trees"], pics=[pic("giraffe", "body2", alt="IMG_0042.png")])
    SEA = two("Keeping ships safe", ["The light warns ships", "Sailors see it from far away"], pics=[pic("lighthouse", "body2", w=8, x=20.3, y=4.9), pic("waves", x=3, y=16.3, w=11)])
    out.append({
        "id": "alt-text", "title": "Alt Text",
        "summary": "Describe your pictures for people who cannot see them, and know when a picture needs no description.",
        "steps": [
            {"type": "learn", "title": "Pictures in words",
             "html": "<p>Some people cannot see your pictures, or cannot see them well. They may listen to your slides instead.</p><!--term-->"
                     "<p>A screen reader can read text. It does not always know what a picture shows. So you tell it.</p><!--term-->"
                     "<p>Try it: click the giraffe, then <strong>Alt Text</strong>. Read the words and click <strong>Cancel</strong>.</p>",
             "terms": [term("Screen reader"), term("Alt text")], "image": img("alt-text-read-aloud"), "deck": deck(only("The giraffe", pics=[pic("giraffe", y=5.4, w=8, alt="A giraffe stands on green grass in the sun, beside a small tree.")]), tools=["alt"]),
             "after": "<p>You do not see alt text on the slide. It is behind the picture, for the people who need it.</p>",
             "powerpoint": ALTBOX, "cheat": [{"code": "Picture Format > Alt Text", "say": "Opens the box for the description"}]},
            {"type": "quiz", "ask": "Who needs alt text the most?",
             "options": ["People who use a screen reader", "People who print the slides", "People who sit at the back", "People who make the slides"],
             "answer": 0, "explain": "The screen reader reads the alt text aloud, so the picture is not a secret for people who cannot see it."},
            {"type": "learn", "title": "Write good alt text",
             "html": "<p>Think of a friend on the phone. What would you say about the picture?</p>"
                     "<ul><li>Say what <strong>matters</strong> for your talk.</li><li>Write one or two sentences. Often a few good words are enough.</li><li>Do not start with \u201cPicture of\u201d. The screen reader says that already.</li><li>Do not use a file name.</li></ul>"
                     "<p>Try it: click the penguin and write alt text for it.</p>",
             "image": img("good-and-weak-alt-text"), "deck": deck(only("A cold place to live", pics=[pic("penguin", y=5.2, w=9)]), tools=["alt"]),
             "after": "<p>One good answer is: <strong>A penguin with a red scarf stands on the ice.</strong> Your words can be different.</p>", "cheat": [{"code": "Good alt text", "say": "One or two sentences about what matters"}]},
            {"type": "learn", "title": "When a picture says nothing",
             "html": "<p>Some pictures are only decoration, such as a line of waves at the bottom of a slide.</p><!--term-->"
                     "<p>Nobody needs to hear \u201cblue waves\u201d on every slide. So tell PowerPoint that the picture is decorative.</p>"
                     "<p>Try it: click the waves, click <strong>Alt Text</strong>, tick <strong>Mark as decorative</strong> and click <strong>Done</strong>.</p>",
             "terms": [term("Decorative")], "deck": deck(first("Summer by the Sea", "By Noah", pics=[pic("waves", x=2, y=15.6, w=29.8)]), tools=["alt"]),
             "after": "<p>Be honest. If the picture helps people to understand your talk, it is not decorative. Then it needs words.</p>",
             "powerpoint": DECO, "cheat": [{"code": "Mark as decorative", "say": "For pictures that give no information"}], "remember": REM[5]},
            {"type": "quiz", "ask": "Which alt text is best for a photo of a boy who waters beans in the school garden?",
             "options": ["A boy waters the bean plants in our school garden", "Image of a boy", "garden-photo-final-2.jpg", "This is a very nice photo that my friend took on Tuesday"],
             "answer": 0, "explain": "It says who, what and where in a few words. The others do not tell you what is in the photo."},
            {"type": "fill", "ask": "Complete the sentences about alt text.",
             "code": ["A [[screen reader]] says it aloud.", "One or two [[sentences]]", "are enough."],
             "extra": ["printer", "pages"],
             "explain": "Short alt text is easier to listen to."},
            {"type": "code", "title": "Find the mistake: a file name",
             "html": "<p>Click the giraffe and open <strong>Alt Text</strong>. It says <strong>IMG_0042.png</strong>. That helps nobody.</p><p>Write what the picture shows. Use the word <strong>giraffe</strong> and at least two other words.</p>",
             "deck": deck(BADALT, tools=["alt"]),
             "hint": "For example: A giraffe stands beside a small tree.",
             "checks": [P(1, "giraffe", "The alt text describes the giraffe", "giraffe {got}. Use the word giraffe and say a little more about it.", alt=["giraffe"])],
             "solution": lines([BADALT], "[Alt text Giraffe, slide 1: A giraffe stands beside a small tree]")},
            {"type": "code", "title": "Your turn: words or no words?",
             "html": "<p>This slide has two pictures. Neither has alt text.</p><ul><li>The <strong>lighthouse</strong> is important. Write alt text with the word <strong>lighthouse</strong> and at least two other words.</li><li>The <strong>waves</strong> only look nice. Mark them as <strong>decorative</strong>.</li></ul>",
             "deck": deck(SEA, tools=["alt"]),
             "hint": "Click one picture, click Alt Text, change it and click Done. Then do the other one.",
             "checks": [P(1, "lighthouse", "The lighthouse has good alt text", "lighthouse {got}. Use the word lighthouse and say a little more about it.", alt=["lighthouse"]), P(1, "waves", "The waves are decorative", "picture of the waves {got}. Tick Mark as decorative.", deco=True)],
             "solution": lines([SEA], "[Alt text Lighthouse, slide 1: A red and white lighthouse on a rock by the sea]", "[Alt text Waves, slide 1: decorative]")},
        ]})

    # ---------- Lesson 6 ----------
    KITES = [first("Kites Around the World", "By Tomas"), two("How a kite flies", ["The wind pushes it up", "The string holds it"], pics=[pic("kite", "body2", alt="A colourful kite in a blue sky")]), slide("Picture credits", "Kite: from the internet")]
    TREES = [first("Life in a Tree", "By Hana"), two("A home for birds", ["Leaves hide the nest", "Fruit is food"], pics=[pic("tree", "body2", alt="A tree with red fruit")]), two("At night", ["Owls hunt for mice", "They sleep in the day"], pics=[pic("owl", "body2", alt="An owl on a branch at night")]), slide("Picture credits")]
    out.append({
        "id": "pictures-you-are-allowed-to-use", "title": "Pictures You Are Allowed to Use",
        "summary": "Find out who owns a picture, where to find pictures that you may use, and how to give credit.",
        "steps": [
            {"type": "learn", "title": "Whose picture is it?",
             "html": "<p>You find a great photo with a search. Two clicks, and it is on your slide. But may you use it?</p><!--term-->"
                     "<p>In most countries, a photo or a drawing has copyright as soon as somebody makes it. There does not have to be a \u00a9 sign.</p><p>Schools often have special rules for work in class. Ask your teacher. When you share your slides outside the class, be extra careful.</p>",
             "terms": [term("Copyright")], "image": img("who-owns-a-picture"),
             "cheat": [{"code": "Copyright", "say": "The maker decides who may use the picture"}]},
            {"type": "quiz", "ask": "You find a photo on a website. There is no \u00a9 sign. What does that mean?",
             "options": ["It can still have copyright", "It is free for everyone", "It is very old", "Nobody made it"],
             "answer": 0, "explain": "A picture does not need a sign to have copyright. If you do not know, ask the maker or choose another picture."},
            {"type": "learn", "title": "Good places to look",
             "html": "<p>The safest picture is one that <strong>you</strong> made. Take a photo, or draw something. If people are in your photo, ask them first.</p>"
                     "<p>PowerPoint has a library too.</p><!--term-->"
                     "<p>And many makers on the web share their work with a licence.</p><!--term--><!--term-->",
             "terms": [term("Stock Images"), term("Licence"), term("Creative Commons")], "image": img("where-to-find-pictures"),
             "powerpoint": STOCK, "cheat": [{"code": "Insert > Pictures > Stock Images", "say": "Pictures that you may use on your slides"}, {"code": "Creative Commons", "say": "Free to use, if you follow the rules of the licence"}]},
            {"type": "learn", "title": "Give credit",
             "html": "<p>Most Creative Commons licences ask you to name the maker.</p><!--term-->"
                     "<p>A good credit has three parts: <strong>what</strong> it is, <strong>who</strong> made it, and the <strong>licence</strong>. If you can, add a link to the web page.</p>"
                     "<p>Put the credit in small text near the picture, or make a last slide with all the credits.</p><p>Try it: add a second line to the credits: <strong>Tree: photo by Omar Haddad, CC BY 4.0</strong></p>",
             "terms": [term("Credit")], "image": img("credit-a-picture"), "deck": deck(slide("Picture credits", "Kite: photo by Ana Ruiz, CC BY 4.0"), tools=["new"]),
             "after": "<p><strong>CC BY</strong> is one of the Creative Commons licences. It means: you may use this work, but you must name the maker. (Ana and Omar are made-up names.)</p>",
             "powerpoint": ONLINE, "cheat": [{"code": "What, who, licence", "say": "The three parts of a good credit"}], "remember": REM[6]},
            {"type": "quiz", "ask": "Every picture that a web search finds is free to use.", "options": ["True", "False"], "answer": 1,
             "explain": "False. A search shows pictures from other people's websites. Most of them have copyright."},
            {"type": "quiz", "title": "Predict the result", "ask": "A photo has the licence CC BY. You put it on your slide, and you do not name the maker. What have you done?",
             "options": ["Broken a rule of the licence", "Nothing wrong, because it is free", "Deleted the photo from the web", "Made the photo your own"],
             "answer": 0, "explain": "CC BY pictures cost no money, but the licence has a rule: name the maker."},
            {"type": "fill", "ask": "Complete the sentences about using pictures.",
             "code": ["A [[licence]] tells you how you", "may use a picture. Give", "[[credit]] to the maker."],
             "extra": ["layout", "money"],
             "explain": "Read the licence first. Then write who made the picture."},
            {"type": "code", "title": "Find the mistake: \u201cfrom the internet\u201d",
             "html": "<p>Look at slide 3. \u201cFrom the internet\u201d is not a credit. It does not say who made the picture.</p><p>Change that point to: <strong>Kite: photo by Ana Ruiz, CC BY 4.0</strong></p>",
             "deck": deck(*KITES, at=3, tools=["new"]),
             "hint": "Click in the point on slide 3. Take away the words from the internet and type the rest.",
             "checks": [txt(3, "body", "Kite: photo by Ana Ruiz, CC BY 4.0", label="Slide 3 has a real credit")],
             "solution": lines([KITES[0], KITES[1], slide("Picture credits", "Kite: photo by Ana Ruiz, CC BY 4.0")])},
            {"type": "code", "title": "Your turn: may Hana use these?",
             "html": "<p>Hana found two pictures on the web:</p><ul><li><strong>Tree:</strong> photo by Omar Haddad, licence CC BY 4.0</li><li><strong>Owl:</strong> photo by Nora Lind, all rights reserved. (That means: you may not use it without asking.)</li></ul>"
                     "<ol><li>Delete the picture that she may <strong>not</strong> use.</li><li>On slide 4, type this credit: <strong>Tree: photo by Omar Haddad, CC BY 4.0</strong></li></ol>",
             "deck": deck(*TREES, tools=["pic"]),
             "hint": "The owl on slide 3 has no licence for Hana. Click it and press Delete. Then go to slide 4 and click under the title.",
             "checks": [P(3, "owl", "The picture that she may not use is gone", "owl {got}. Click it and press Delete.", gone=True), P(2, "tree", "The tree is still on slide 2", "tree {got}. She may use this one."),
                        txt(4, "body", "Tree: photo by Omar Haddad, CC BY 4.0", label="Slide 4 has the credit for the tree")],
             "solution": lines([*TREES[:3], slide("Picture credits", "Tree: photo by Omar Haddad, CC BY 4.0")], "[Delete Owl from slide 3]")},
        ]})

    # ---------- Lesson 7 ----------
    ANIMALS = [first("Amazing Animals", "By the nature club"), two("The octopus", ["It has eight arms", "It has three hearts", "Its blood is blue"]),
               two("The giraffe", ["The tallest animal on land", "Seven neck bones, the same as you"], pics=[pic("giraffe", "body2", x=18, y=8, w=12.5, h=6)]),
               slide("The penguin", "A bird that cannot fly", "A very good swimmer", pics=[pic("penguin", x=4, y=5.6, w=8)]), slide("Picture credits")]
    out.append({
        "id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
        "summary": "Check what you know, then make a talk with animal facts and good pictures, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>insert a picture and select it</li><li>resize it without stretching it</li><li>move it and line it up</li><li>crop it</li><li>write alt text</li>"
                     "<li>choose pictures that you may use, and give credit</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which tab do you click to add a picture?",
             "options": ["Insert", "Design", "View", "Slide Show"],
             "answer": 0, "explain": "Click Insert, then Pictures."},
            {"type": "quiz", "ask": "What does a corner handle do?",
             "options": ["Changes the size and keeps the proportions", "Changes the width and keeps the same height", "Turns the picture round about its centre point", "Cuts off the edges and keeps the middle part"],
             "answer": 0, "explain": "The width and the height change together, so the picture is not stretched."},
            {"type": "quiz", "ask": "The parts that you crop can still be in the file.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Crop hides them. Compress Pictures can delete them."},
            {"type": "quiz", "ask": "You drag a picture and a red dashed line shows. What does it tell you?",
             "options": ["The picture lines up with something else", "The picture is too big", "The picture has no alt text", "You may not use the picture"],
             "answer": 0, "explain": "It is a smart guide. Let go, and the two things are level."},
            {"type": "quiz", "ask": "Which picture can you mark as decorative?",
             "options": ["A coloured line under the title", "A map of the way to the park", "A photo of the person you talk about", "A diagram of a flower"],
             "answer": 0, "explain": "The line gives no information. The other three do, so they need alt text."},
            {"type": "quiz", "ask": "A Creative Commons picture never needs a credit.", "options": ["True", "False"], "answer": 1,
             "explain": "False. Most of these licences ask you to name the maker."},
            {"type": "quiz", "ask": "You want to show only the face in a photo. Which tool do you use?",
             "options": ["Crop", "Nudge", "Reset", "Themes"],
             "answer": 0, "explain": "Crop hides everything around the face. Then you can make the rest bigger."},
            {"type": "fill", "ask": "Complete the sentences about pictures.",
             "code": ["[[Alt text]] describes a picture.", "[[Crop]] hides a part of it.", "A [[credit]] names the maker."],
             "extra": ["Bullets", "theme"],
             "explain": "Good pictures are easy to see, have a description, and are yours to use."},
            {"type": "code", "project": True, "title": "Project: Animal fact slides",
             "html": "<p>The nature club has the facts for its talk. The pictures need your help.</p>"
                     "<ol><li><strong>Slide 2:</strong> insert the <strong>Octopus</strong> in the empty box.</li>"
                     "<li><strong>Slide 3:</strong> the giraffe is stretched. Repair it. Then crop the small tree away at the <strong>left</strong> (from 15% to 29%) and make the picture at least <strong>7 cm</strong> wide.</li>"
                     "<li><strong>Slide 4:</strong> the penguin covers the words. Move it to the <strong>right side</strong>.</li>"
                     "<li>Write <strong>alt text</strong> for all three animals. Use the name of the animal and at least two other words.</li>"
                     "<li><strong>Slide 5:</strong> type this credit: <strong>Drawings by ComputeLounge</strong></li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*ANIMALS, tools=["picture", "show"]),
             "hint": "For the giraffe, click Reset Picture & Size first. Then click Crop, and click Crop left four or five times. Do the slide show last.",
             "checks": [P(2, "octopus", "Slide 2: the octopus is in the empty box", "octopus {got}.", box="body2"), P(3, "giraffe", "Slide 3: the giraffe is not stretched, and is at least 7 cm wide", "giraffe {got}.", whole=True, min_w=7),
                        P(3, "giraffe", "Slide 3: the small tree is cropped away", "giraffe {got}. Hide from 15% to 29% at the left.", crop={"left": [15, 29], "right": [0, 5], "top": [0, 5], "bottom": [0, 5]}), P(4, "penguin", "Slide 4: the penguin is on the right side", "penguin {got}.", side="right"),
                        chk("pictures", "No picture covers words, is stretched or goes over the edge", "{got}.", clear=True, inside=True, whole=True),
                        P(2, "octopus", "The octopus has alt text", "octopus {got}.", alt=["octopus"]), P(3, "giraffe", "The giraffe has alt text", "giraffe {got}.", alt=["giraffe"]), P(4, "penguin", "The penguin has alt text", "penguin {got}.", alt=["penguin"]),
                        txt(5, "body", "Drawings by ComputeLounge"), SHOW],
             "solution": lines([*ANIMALS[:4], slide("Picture credits", "Drawings by ComputeLounge")], "[Insert Octopus on slide 2]", "[Alt text Octopus, slide 2: An orange octopus with eight arms on the sand]",
                               "[Picture Giraffe, slide 3: Reset, Crop left 25%, 7.5 cm wide]", "[Alt text Giraffe, slide 3: A giraffe with a long neck stands in the sun]",
                               "[Picture Penguin, slide 4: 21 cm from the left, 5.6 cm from the top]", "[Alt text Penguin, slide 4: A penguin with a red scarf stands on the ice]", "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a talk about a walk around a lake.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Save our picture of a boat on your computer: <a href=\"../files/powerpoint-course/boat-picture.png\" download>download the boat</a>.</li>"
                     "<li><strong>Slide 2:</strong> click <strong>Insert</strong>, <strong>Pictures</strong>, <strong>This Device</strong>, and choose the boat.</li>"
                     "<li><strong>Slide 3:</strong> the frog is stretched. Click <strong>Picture Format</strong>, the arrow beside <strong>Reset Picture</strong>, then <strong>Reset Picture &amp; Size</strong>. Drag it to the right half and make it a good size.</li>"
                     "<li><strong>Slide 4:</strong> <strong>crop</strong> the rubbish bin away.</li><li><strong>Slide 5:</strong> the owl covers the words. Move it to the right side.</li>"
                     "<li>Write <strong>alt text</strong> for all four pictures.</li><li>Press <kbd>F5</kbd> and look at every slide. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. The places and sizes can be a little different. What matters is that every picture is clear, has its own shape and does not cover any words.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 1, 0, 3, 2, 0, 1, 2, 3, 1, 0, 2, 3, 0, 2, 1, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-5.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-5.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
