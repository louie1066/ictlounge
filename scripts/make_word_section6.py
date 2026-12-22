"""Builds content/word-course/section-6.json (Word Basic, Section 6 Pictures). Run: python3 scripts/make_word_section6.py
Diagrams: scripts/make_word_diagrams.py. Pictures to insert: scripts/make_word_pics.py. Notes: scripts/make_word_notes6.py. Practice files: scripts/make_word_practice.py 6.

Checked on 22 Dec 2026 against Microsoft support: Insert pictures (Insert > Pictures > This Device, Stock Images, Online Pictures), Change the size of a
picture, Wrap text around a picture in Word (Picture Format > Wrap Text; Layout Options), Crop a picture in Office (black handles, Esc, cropped areas stay in the
file, Compress Pictures > Delete cropped areas of pictures), Add alternative text (Picture Format > Alt Text; right-click > View Alt Text; 1 to 2 sentences; Mark as
decorative), Insert a caption for a picture (References > Insert Caption). CC0 needs no credit and all other Creative Commons licences do: University of North
Texas and University of Melbourne copyright guides. Reset Picture & Size also takes a crop away: Microsoft Q&A."""
import json
from urllib.parse import quote

from make_word_pics import SIZES
from make_word_section1 import NO_BLANK, WC, chk, doc, img
from make_word_section4 import par, same_words
from make_word_section5 import styled

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Insert": "To add something, such as a picture, to your document.",
    "Picture Format tab": "A tab of picture tools. It shows only when a picture is selected.",
    "Sizing handle": "A small circle on the edge of a selected picture. Drag it to change the size.",
    "Proportions": "How wide a picture is compared with how tall it is.",
    "Wrap Text": "The button that sets how words fit around a picture.",
    "In Line with Text": "The picture sits in a line of text, like one very big letter.",
    "Square": "The words go around a box that fits around the picture.",
    "Top and Bottom": "The words go above and below the picture, not beside it.",
    "Crop": "To hide the parts of a picture that you do not want to show.",
    "Alt text": "A short description of a picture. A screen reader reads it aloud.",
    "Caption": "A short line of text by a picture that tells the reader about it.",
    "Copyright": "The law that lets the maker of a picture decide who may copy and use it.",
    "Licence": "Permission that says how you may use someone\u2019s work.",
    "Credit": "To say who made something that you use.",
}
REM = {
    1: ["Put the cursor where you want the picture before you insert it."],
    2: ["Drag a corner handle to resize a picture.", "Dragging a side handle can stretch it."],
    3: ["A new picture is usually In Line with Text.", "Choose Square to put words beside it."],
    4: ["Cropped parts are hidden, not gone.", "They can stay in the file until you delete them with Compress Pictures."],
    5: ["Alt text is for people who cannot see the picture.", "A caption is for everyone."],
    6: ["A picture you find online usually belongs to someone.", "Check that you may use it, and credit the maker if the licence asks."],
}


def term(word):
    return {"word": word, "say": T[word]}


def pic(name, t="", w=None, h=None, wrap="line", crop=(0, 0, 0, 0), alt="", look="", f=""):
    """A paragraph that starts with a picture. w and h are in cm; without h the picture keeps its proportions. crop: percent hidden at the left, top, right and bottom."""
    a, b = SIZES[name][0] * (1 - (crop[0] + crop[2]) / 100), SIZES[name][1] * (1 - (crop[1] + crop[3]) / 100)
    w = w or a
    h = h or w * b / a
    p = {"t": "\ufffc" + t, "m": [[1, f"p:{name};{w:g};{round(h, 1):g};{wrap};{','.join(str(c) for c in crop)};{quote(alt, safe='')}"], [len(t), look]]}
    return {**p, "f": f} if f else p


def P(name, label, fail, **is_):   # the picture is on the page and is as in is_ (WORD_PIC_KEYS in generate.py)
    return chk("picture", label, f"The {fail}", name=name, is_=is_)


def count(n):
    return chk("pictures", "There is 1 picture on the page" if n == 1 else f"There are {n} pictures on the page", f"The page should have {n} picture{'' if n == 1 else 's'}. Yours has {{got}}.", is_=n)


def says(n, words, label):
    return chk("text", label, f"This line should say: {words} It says {{got}}.", para=n, is_=words)


# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
INSERT = {"path": "Insert > Pictures", "note": "In Word for Windows you then choose where the picture is. <strong>This Device</strong> means your own computer. <strong>Stock Images</strong> are pictures from Microsoft. <strong>Online Pictures</strong> searches the web. "
          "On our page, the <strong>Pictures</strong> button has ten drawings to choose from."}
DELETE = {"mouse": "click the picture to select it", "win": "Delete", "mac": "Delete", "note": "You can cut and paste a picture too, like text."}
SIZE = {"path": "Picture Format > Size", "note": "The <strong>Height</strong> and <strong>Width</strong> boxes are at the right end of the tab. When you change one, Word changes the other to match."}
RESET = {"path": "Picture Format > Reset Picture > Reset Picture & Size", "note": "Click the small arrow beside <strong>Reset Picture</strong> to find it. It also takes away other changes, such as cropping."}
WRAP = {"path": "Picture Format > Wrap Text", "note": "You can also click the small <strong>Layout Options</strong> button beside a selected picture."}
MOVE = {"path": "Picture Format > Wrap Text > Square", "note": "In Word, you can drag a picture with Square to any place on the page, and the words move out of its way. On our page, you choose left or right."}
CROP = {"path": "Picture Format > Crop", "win": "Esc (to finish)", "note": "Click the picture part of the Crop button. The arrow below it has more choices, such as cropping to the shape of a circle."}
COMPRESS = {"path": "Picture Format > Compress Pictures", "note": "Check that <strong>Delete cropped areas of pictures</strong> has a tick. Then click OK and save the file. After that, you cannot bring the hidden parts back. Our page does not have this button."}
ALTBOX = {"path": "Picture Format > Alt Text", "mouse": "Right-click the picture, then click View Alt Text", "note": "Word may write alt text for you. Always read it, because it can be wrong. For a picture that is only decoration, such as a border, tick <strong>Mark as decorative</strong>."}
CAPTION = {"path": "References > Insert Caption", "mouse": "Right-click the picture, then click Insert Caption", "note": "Word writes <strong>Figure 1</strong> for you and counts on by itself. If a number is wrong after you move things, select everything with <kbd>Ctrl</kbd> + <kbd>A</kbd> and press <kbd>F9</kbd>."}
ONLINE = {"path": "Insert > Pictures > Online Pictures", "note": "This search can show only pictures with a Creative Commons licence. You still have to check the licence of each picture yourself."}

KITE = ["Kite Day at the Park", "On Sunday, more than fifty people came to Hill Park with their kites. The wind was strong, the sky was blue, and nobody wanted to go home.",
        "Mia Duarte won the prize for the best home-made kite. She made it from an old raincoat and two thin sticks.", "Down on the lake, the sailing club gave free rides all afternoon."]
BIN = (30, 0, 0, 0)     # the boat without the rubbish bin
NOBIN = [23, 46]        # percent to crop at the left: the bin ends at 23, the sail starts at 46


def lessons():
    out = []
    I, R = ["pic"], ["size"]

    # ---------- Lesson 1 ----------
    CAT = ["Missing Cat", "Smoky is grey and white. She has yellow eyes and a long tail.", "If you see her, please call at 12 Mill Road."]
    out.append({
        "id": "insert-a-picture", "title": "Insert a Picture",
        "summary": "Put a picture in the right place on the page, select it, and take it away again.",
        "steps": [
            {"type": "learn", "title": "Click first, then insert",
             "html": "<p>A poster for a missing cat needs a picture of the cat. To add one, you <strong>insert</strong> it.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the empty line under <strong>Missing Cat</strong>.</li><li>Click the <strong>Pictures</strong> button.</li><li>Click <strong>Cat</strong>.</li></ol>",
             "terms": [term("Insert")], "image": img("insert-a-picture"),
             "doc": doc(styled(CAT[0], "h1"), "", *CAT[1:], tools=I),
             "after": "<p>The picture went to the place of the cursor, and the text moved down to make room for it.</p>",
             "word": INSERT, "cheat": [{"code": "Insert > Pictures", "say": "Puts a picture at the cursor"}]},
            {"type": "quiz", "ask": "You click Insert, then Pictures, and choose a photo. Where does it go?",
             "options": ["To the place of the cursor", "To the top of the page", "To the end of the document", "To a new page"],
             "answer": 0, "explain": "A picture goes where the cursor is, like the next letter you type. So click the right place first."},
            {"type": "learn", "title": "Select a picture",
             "html": "<p>Click a picture to select it. A line and small circles show around it, and Word shows one more tab.</p><!--term-->"
                     "<p>Try it: click the apple. Look at the row <strong>Picture Format</strong> that comes up above the page. Then click in the text, and the row goes away. Click the apple again and press <kbd>Delete</kbd>.</p>",
             "terms": [term("Picture Format tab")], "image": img("picture-format-tab"),
             "doc": doc(pic("apple", w=4), "An apple a day is a good idea.", tools=["size", "wrap"]),
             "after": "<p>The picture is gone. If that was a mistake, <strong>Undo</strong> brings it back.</p>",
             "word": DELETE, "cheat": [{"code": "Click a picture", "say": "Selects it and shows the Picture Format tab"}, {"code": "Delete", "say": "Takes away the selected picture"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is after the word garden. You insert a picture of a flower. Where will it be?",
             "doc": doc("Our garden", "It is behind the school.", "Come and see it."),
             "options": ["Straight after Our garden", "Above Our garden", "Under the last line", "Between lines two and three"],
             "answer": 0, "explain": "The cursor is at the end of the first line, so the picture goes there. The other two lines move down."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. [[Click]] the right place.", "2. Click the [[Insert]] tab.", "3. Click [[Pictures]] and choose."],
             "extra": ["Home", "Delete"],
             "explain": "The cursor comes first. Word puts the picture where the cursor is."},
            {"type": "code", "title": "Find the mistake: the wrong animal",
             "html": "<p>This poster is about a cat, but it shows a frog, and the frog is at the bottom.</p><ul><li>Delete the frog.</li><li>Insert the <strong>Cat</strong> under <strong>Missing Cat</strong>.</li></ul>",
             "doc": doc(styled(CAT[0], "h1"), "", *CAT[1:], pic("frog", w=5), tools=I),
             "hint": "Click the frog and press Delete. Then click the empty line under the heading, click Pictures and click Cat.",
             "checks": [P("cat", "The cat is under the heading", "cat {got}. Click the empty line under Missing Cat, then insert it.", after=1), count(1), same_words(" ".join(CAT))],
             "solution": [*CAT, "[Insert Cat under line 1]"]},
            {"type": "code", "title": "Your turn: a sign for a stall",
             "html": "<p>Add two pictures to this sign.</p><ul><li>Put the <strong>Apple</strong> under <strong>Fruit</strong>.</li><li>Put the <strong>Flower</strong> under <strong>Flowers</strong>.</li></ul>",
             "doc": doc(styled("Fruit", "h1"), "", "Our apples come from the tree behind the hall.", styled("Flowers", "h1"), "", "We pick them on Saturday morning.", tools=I),
             "hint": "Click the first empty line and insert the Apple. Then click the second empty line and insert the Flower.",
             "checks": [P("apple", "The apple is under Fruit", "apple {got}. It should be right under Fruit.", after=1), P("flower", "The flower is under Flowers", "flower {got}. It should be right under Flowers.", after=3), count(2),
                        same_words("Fruit Our apples come from the tree behind the hall. Flowers We pick them on Saturday morning.")],
             "solution": ["Fruit", "Our apples come from the tree behind the hall.", "Flowers", "We pick them on Saturday morning.", "[Insert Apple under line 1]", "[Insert Flower under line 3]"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "resize-a-picture", "title": "Resize From a Corner",
        "summary": "Make a picture bigger or smaller without stretching it, and repair a picture that is stretched.",
        "steps": [
            {"type": "learn", "title": "Drag a corner",
             "html": "<p>A new picture is often too big. Click it, and you see eight small circles.</p><!--term-->"
                     "<p>Try it: click the frog. Drag a circle at a <strong>corner</strong> towards the middle of the picture. Then drag it out again.</p>",
             "terms": [term("Sizing handle")], "image": img("corner-or-side-handles"),
             "doc": doc(pic("frog", w=8), "Tree frogs have sticky feet.", tools=R),
             "after": "<p>The frog got smaller and bigger, but it still looked like the same frog.</p>",
             "word": SIZE, "cheat": [{"code": "Drag a corner handle", "say": "Changes the size and keeps the shape"}]},
            {"type": "quiz", "ask": "Which handle do you drag to make a photo of a friend smaller?",
             "options": ["One at a corner", "The one at the top", "The one at the left", "The one at the bottom"],
             "answer": 0, "explain": "A corner handle changes the width and the height together. A side handle would make your friend look too thin or too wide."},
            {"type": "learn", "title": "Stretched pictures",
             "html": "<p>Every picture has its own <strong>proportions</strong>.</p><!--term-->"
                     "<p>If you change only the width, the proportions are wrong, and the picture looks stretched.</p>"
                     "<p>Try it: click the frog and drag the circle in the middle of the <strong>right side</strong>. Then click <strong>Reset Picture &amp; Size</strong>. Next, type <strong>4</strong> in the <strong>Width</strong> box and press <kbd>Enter</kbd>.</p>",
             "terms": [term("Proportions")], "image": img("keep-the-proportions"),
             "doc": doc(pic("frog", w=8), "Tree frogs have sticky feet.", tools=R),
             "after": "<p>When you typed the width, the height changed too. So the size boxes keep the proportions, as a corner does.</p>",
             "word": RESET, "cheat": [{"code": "Reset Picture & Size", "say": "Gives a picture its first size and shape again"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This picture is 8 cm wide and 6 cm high. You type 4 in the Width box. How high is it now?",
             "doc": doc(pic("frog", w=8, alt="A green frog on a leaf")),
             "options": ["3 cm", "6 cm", "4 cm", "2 cm"],
             "answer": 0, "explain": "4 is half of 8, so the height becomes half of 6. That is 3 cm, and the frog keeps its shape."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Drag a [[corner]] handle to", "keep the [[proportions]].", "A [[side]] handle can stretch", "the picture."],
             "extra": ["colour", "middle"],
             "explain": "Corners change the width and the height together. Sides change only one of them."},
            {"type": "code", "title": "Find the mistake: the flat frog",
             "html": "<p>Somebody dragged a side handle, and now the frog looks flat.</p><ul><li>Give the picture its proportions back.</li><li>Then make it about <strong>5 cm</strong> wide.</li></ul>",
             "doc": doc(styled("Tree Frogs", "h1"), pic("frog", w=11, h=2.5), "Tree frogs sleep in the day and hunt at night.", tools=R),
             "hint": "Click the frog and click Reset Picture & Size. Then type 5 in the Width box and press Enter, or drag a corner.",
             "checks": [P("frog", "The frog is not stretched", "frog {got}. Click it, then click Reset Picture & Size.", stretched=False), P("frog", "The frog is about 5 cm wide", "frog {got}. Make it between 4.5 and 5.5 cm wide.", width_min=4.5, width_max=5.5)],
             "solution": ["Tree Frogs", "[Frog picture]", "Tree frogs sleep in the day and hunt at night.", "[Picture Frog: Not stretched, 5 cm wide]"]},
            {"type": "code", "title": "Your turn: two pictures that match",
             "html": "<p>These two pictures have different sizes. Make both about <strong>4 cm</strong> wide, and do not stretch them.</p>",
             "doc": doc(pic("cat", w=7), "Cats sleep for a large part of the day.", pic("bicycle", w=2.5), "Look under your bicycle before you ride. A cat may be sleeping there.", tools=R),
             "hint": "Click the cat, type 4 in the Width box and press Enter. Do the same with the bicycle. You can also drag a corner.",
             "checks": [P("cat", "The cat is about 4 cm wide", "cat {got}. Make it between 3.7 and 4.3 cm wide.", width_min=3.7, width_max=4.3), P("cat", "The cat is not stretched", "cat {got}. Drag a corner, not a side.", stretched=False),
                        P("bicycle", "The bicycle is about 4 cm wide", "bicycle {got}. Make it between 3.7 and 4.3 cm wide.", width_min=3.7, width_max=4.3), P("bicycle", "The bicycle is not stretched", "bicycle {got}. Drag a corner, not a side.", stretched=False)],
             "solution": ["[Cat picture]", "Cats sleep for a large part of the day.", "[Bicycle picture]", "Look under your bicycle before you ride. A cat may be sleeping there.", "[Picture Cat: 4 cm wide]", "[Picture Bicycle: 4 cm wide]"]},
        ]})

    # ---------- Lesson 3 ----------
    LIGHT = "The lighthouse at Gull Point was built in 1874. It has 112 steps, and there is no lift. From the top you can see three islands. The light still turns every night, but now a computer looks after it."
    out.append({
        "id": "wrap-text-around-a-picture", "title": "Wrap Text Around a Picture",
        "summary": "Choose how words and a picture share the page: in a line, beside each other, or one above the other.",
        "steps": [
            {"type": "learn", "title": "A picture in a line of text",
             "html": "<p>A new picture in Word is part of a line of text.</p><!--term--><p>That is fine for a picture on its own line. In the middle of a sentence it leaves a big gap. One button changes this.</p><!--term-->"
                     "<p>Try it: click the lighthouse. Click <strong>Wrap Text</strong> and choose <strong>Square, picture on the right</strong>.</p>",
             "terms": [term("In Line with Text"), term("Wrap Text")], "image": img("in-line-with-text"),
             "doc": doc(pic("lighthouse", LIGHT, w=4), tools=["wrap"]),
             "after": "<p>The gap is gone. The words now fill the space beside the picture.</p>",
             "word": WRAP, "cheat": [{"code": "Picture Format > Wrap Text", "say": "Sets how words fit around a picture"}]},
            {"type": "quiz", "ask": "You insert a new picture. Which setting does it usually have?",
             "options": ["In Line with Text", "Square", "Top and Bottom", "Behind Text"],
             "answer": 0, "explain": "Word starts with In Line with Text. If you want words beside the picture, you change it with Wrap Text."},
            {"type": "learn", "title": "Square, or Top and Bottom",
             "html": "<p>These two are the most useful for a page with a story.</p><!--term--><!--term-->"
                     "<p>Try it: click the lighthouse and try each choice of <strong>Wrap Text</strong>. Watch the words, not the picture.</p>",
             "terms": [term("Square"), term("Top and Bottom")], "image": img("square-or-top-and-bottom"),
             "doc": doc(pic("lighthouse", LIGHT, w=4, wrap="left"), "Tours start at 10:00 and at 14:00.", tools=["wrap"]),
             "after": "<p>Square is good for a small picture. Top and Bottom is good for a wide one, because there is little space left beside it.</p>",
             "word": MOVE, "cheat": [{"code": "Square", "say": "Words go beside the picture"}, {"code": "Top and Bottom", "say": "Words go only above and below"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You choose Square, with the picture on the right. Where will the words go?",
             "doc": doc(pic("sun", "Take a hat and a bottle of water. The path has no trees, so it gets very hot at noon.", w=3, alt="A smiling yellow sun")),
             "options": ["To the left of the picture", "To the right of the picture", "Only under the picture", "On top of the picture"],
             "answer": 0, "explain": "The picture moves to the right side of the page. The words fill the free space at its left."},
            {"type": "fill", "ask": "Which setting is it?",
             "code": ["Words beside the picture:", "[[Square]]", "Words above and below only:", "[[Top and Bottom]]", "Like one very big letter:", "[[In Line with Text]]"],
             "extra": ["Crop"],
             "explain": "All three are in the Wrap Text menu on the Picture Format tab."},
            {"type": "code", "title": "Find the mistake: a hole in the text",
             "html": "<p>Somebody put the picture in the middle of a sentence. It is <strong>In Line with Text</strong>, so there is a big hole in the paragraph.</p><p>Choose <strong>Square</strong>, on the left or on the right.</p>",
             "doc": doc({"t": "The keeper of the lighthouse lived here with his family. \ufffc They kept two goats and grew beans behind the wall. A boat came once a week with bread, letters and oil for the lamp.",
                         "m": [[57, ""], [1, "p:lighthouse;3.6;4.8;line;0,0,0,0;"], [118, ""]]}, tools=["wrap"]),
             "hint": "Click the lighthouse. Click Wrap Text, then click one of the two Square choices.",
             "checks": [P("lighthouse", "The lighthouse is Square", "lighthouse {got}. Click it, click Wrap Text and choose Square.", wrap="square"),
                        same_words("The keeper of the lighthouse lived here with his family. They kept two goats and grew beans behind the wall. A boat came once a week with bread, letters and oil for the lamp.")],
             "solution": ["The keeper of the lighthouse lived here with his family.  They kept two goats and grew beans behind the wall. A boat came once a week with bread, letters and oil for the lamp.", "[Picture Lighthouse: Square right]"]},
            {"type": "code", "title": "Your turn: two pictures, two settings",
             "html": "<p>Set up this page about Gull Point.</p><ul><li>The <strong>lighthouse</strong>: Square, on the <strong>right</strong>.</li><li>The <strong>sailing boat</strong>: Top and Bottom.</li></ul>",
             "doc": doc(pic("lighthouse", LIGHT, w=3.6), pic("boat", "You can also see the lighthouse from the water. Boats leave from the harbour every hour in summer.", w=8, crop=BIN), tools=["wrap"]),
             "hint": "Click the lighthouse, click Wrap Text and choose Square, picture on the right. Then click the boat and choose Top and Bottom.",
             "checks": [P("lighthouse", "The lighthouse is Square, on the right", "lighthouse {got}. Choose Square, picture on the right.", side="right"), P("boat", "The boat is Top and Bottom", "boat {got}. Choose Top and Bottom.", wrap="top"), count(2)],
             "solution": [LIGHT, "You can also see the lighthouse from the water. Boats leave from the harbour every hour in summer.", "[Picture Lighthouse: Square right]", "[Picture Sailing boat: Top and Bottom]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "crop-a-picture", "title": "Crop a Picture",
        "summary": "Hide the parts of a picture you do not want, bring them back, and know what stays in the file.",
        "steps": [
            {"type": "learn", "title": "Hide the bin",
             "html": "<p>This is a good picture of a boat, but nobody wants to see the rubbish bin. You can <strong>crop</strong> the picture.</p><!--term-->"
                     "<ol><li>Click the picture and click <strong>Crop</strong>. Black handles show.</li><li>Drag the black handle on the <strong>left side</strong> to the right, past the bin.</li><li>Click <strong>Crop</strong> again.</li></ol>",
             "terms": [term("Crop")], "image": img("crop-a-picture"),
             "doc": doc(pic("boat", w=12), "The Swallow sails every day at noon.", tools=["crop"]),
             "after": "<p>The bin is hidden. The boat has the same size and shape as before.</p>",
             "word": CROP, "cheat": [{"code": "Picture Format > Crop", "say": "Drag the black handles inwards to hide parts"}, {"code": "Esc", "say": "Finishes cropping"}]},
            {"type": "quiz", "ask": "What is the difference between cropping and resizing?",
             "options": ["Cropping hides parts of the picture", "Cropping makes everything smaller", "Cropping changes the colours", "Cropping moves the picture"],
             "answer": 0, "explain": "When you resize, you still see the whole picture. When you crop, you see only a part of it."},
            {"type": "learn", "title": "Hidden, not gone",
             "html": "<p>Word keeps the parts you cropped, so you can change your mind.</p>"
                     "<p>Try it: click the picture and click <strong>Reset Picture &amp; Size</strong>. What was hidden at the left?</p>",
             "image": img("hidden-not-gone"),
             "doc": doc(pic("boat", w=7, crop=BIN), "The Swallow sails every day at noon.", tools=["crop"]),
             "after": "<p>The bin came back. Other people can do the same with your file. So if you hide something private, such as an address or a face, take it out of the file for good before you share it.</p>",
             "word": COMPRESS, "cheat": [{"code": "Picture Format > Compress Pictures", "say": "Can delete cropped parts for good"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You crop the left part of this picture to hide the bin. What happens to the boat?",
             "doc": doc(pic("boat", w=9, alt="A sailing boat, with a rubbish bin on a wooden pier at the left")),
             "options": ["It stays the same size", "It gets smaller", "It gets wider", "It gets taller"],
             "answer": 0, "explain": "Cropping hides parts at the edges. What is left does not change its size or its shape."},
            {"type": "quiz", "ask": "After you crop a face out of a photo, nobody who gets the file can see the face.",
             "options": ["True", "False"], "answer": 1, "explain": "False. The hidden part usually stays in the file. Delete it with Compress Pictures before you share the file."},
            {"type": "fill", "ask": "Complete the sentences about cropping.",
             "code": ["Crop [[hides]] a part of the", "picture. Drag the [[black]]", "handles inwards. [[Reset]]", "brings the hidden part back."],
             "extra": ["deletes", "Print"],
             "explain": "The hidden part is still there until you delete it with Compress Pictures."},
            {"type": "code", "title": "Find the mistake: cropped too much",
             "html": "<p>Somebody hid the bin, but cropped the top as well. Now the top of the sail is missing.</p><ul><li>Bring back the <strong>top</strong> of the picture, so that you see the whole sail.</li><li>Keep the bin hidden.</li></ul>",
             "doc": doc(styled("Boat Trips", "h1"), pic("boat", w=8.4, crop=(30, 45, 0, 0)), "The Swallow sails every day at noon.", tools=["crop"]),
             "hint": "Click the picture and click Crop. Drag the black handle at the top up, as far as it goes. You can also click Reset Picture & Size and crop only the left side.",
             "checks": [P("boat", "The whole sail shows", "boat {got}. Click Crop and drag the top handle up.", crop_top=[0, 13]), P("boat", "The bin is still hidden", "boat {got}. The bin should be hidden and the boat should not be cut.", crop_left=NOBIN), P("boat", "The right side of the boat shows", "boat {got}. Drag the right handle back.", crop_right=[0, 14])],
             "solution": ["Boat Trips", "[Sailing boat picture]", "The Swallow sails every day at noon.", "[Picture Sailing boat: Crop top 0%]"]},
            {"type": "code", "title": "Your turn: a notice for a boat trip",
             "html": "<p>Make this picture ready for the notice.</p><ol><li>Crop the <strong>left</strong> side to hide the bin and the pier it stands on.</li><li>Then make the picture about <strong>6 cm</strong> wide. Do not stretch it.</li></ol>",
             "doc": doc(styled("Boat Trips", "h1"), pic("boat", w=12), "Trips take one hour. Bring a warm coat, even in summer.", tools=["crop", "size"]),
             "hint": "Click Crop and drag the left black handle past the wooden pier. Click Crop again. Then type 6 in the Width box and press Enter.",
             "checks": [P("boat", "The bin and the pier are hidden", "boat {got}. The bin and the pier should be hidden, but the sail should not be cut.", crop_left=[27, 46]), P("boat", "The rest of the boat shows", "boat {got}. Crop only the left side.", crop_top=[0, 13], crop_right=[0, 14], crop_bottom=[0, 17]),
                        P("boat", "The picture is about 6 cm wide", "boat {got}. Make it between 5.5 and 6.5 cm wide.", width_min=5.5, width_max=6.5), P("boat", "The boat is not stretched", "boat {got}. Drag a corner, or use the Width box.", stretched=False)],
             "solution": ["Boat Trips", "[Sailing boat picture]", "Trips take one hour. Bring a warm coat, even in summer.", "[Picture Sailing boat: Crop left 30%, 6 cm wide]"]},
        ]})

    # ---------- Lesson 5 ----------
    out.append({
        "id": "alt-text-and-captions", "title": "Alt Text and Captions",
        "summary": "Describe a picture for people who cannot see it, and add a numbered caption for everyone.",
        "steps": [
            {"type": "learn", "title": "Describe the picture",
             "html": "<p>Some people cannot see the pictures in your document. They need words instead.</p><!--term-->"
                     "<p>Try it: click the tree and click <strong>Alt Text</strong>. Type <strong>A tree with red apples on a hill</strong> and click <strong>Done</strong>.</p>",
             "terms": [term("Alt text")], "image": img("what-alt-text-does"),
             "doc": doc(pic("tree", w=5), "The oldest tree in our garden.", tools=["alt"]),
             "after": "<p>Nothing changed on the page. Alt text is hidden, but a screen reader finds it.</p><p>Good alt text is one or two short sentences. Say what matters in the picture. Do not start with \u201cpicture of\u201d, because the screen reader says that already.</p>",
             "word": ALTBOX, "cheat": [{"code": "Picture Format > Alt Text", "say": "Describes a picture for people who cannot see it"}]},
            {"type": "quiz", "ask": "Which is the best alt text for this picture?",
             "doc": doc(pic("flower", w=3, alt="The picture for this question: a pink flower with two green leaves")),
             "options": ["A pink flower with two green leaves", "The best picture on the whole page", "IMG_2041.jpg", "A picture of something in the garden"],
             "answer": 0, "explain": "It says what the picture shows, in a few words. Somebody who cannot see it now knows what is there."},
            {"type": "learn", "title": "Add a caption",
             "html": "<p>A caption is different. Everybody can see it.</p><!--term-->"
                     "<p>Try it: click the sun and click <strong>Insert Caption</strong>. Type <strong>The weather on open day</strong> and click <strong>OK</strong>.</p>",
             "terms": [term("Caption")], "image": img("alt-text-or-caption"),
             "doc": doc("Our open day was in June.", pic("sun", w=3.5, alt="A smiling yellow sun"), "More than eighty people came.", tools=["caption"]),
             "after": "<p>Word wrote <strong>Figure 1</strong> for you. The next caption gets number 2, so you can write \u201cLook at Figure 2\u201d in your text.</p>",
             "word": CAPTION, "cheat": [{"code": "References > Insert Caption", "say": "Adds a numbered line under a picture"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You give the flower at the top a caption too. What happens to the caption of the tree?",
             "doc": doc(pic("flower", w=2.5, alt="A pink flower"), pic("tree", w=2.5, alt="A tree with red apples"), {"t": "Figure 1 The apple tree", "look": "i s:9 c:darkblue", "f": "st:caption ls:1 sa:10"}),
             "options": ["It becomes Figure 2", "It stays Figure 1", "It goes away", "It becomes Figure 0"],
             "answer": 0, "explain": "The flower comes first on the page, so its caption is Figure 1. Word gives the tree the next number."},
            {"type": "quiz", "ask": "A caption is only for people who use a screen reader.",
             "options": ["True", "False"], "answer": 1, "explain": "False. A caption is on the page, so everyone can read it. Alt text is the one for people who cannot see the picture."},
            {"type": "fill", "ask": "Which one is it?",
             "code": ["[[Alt text]] is hidden. A", "screen reader reads it aloud.", "A [[caption]] is on the page", "and starts with a [[number]]", "such as Figure 1."],
             "extra": ["title", "colour"],
             "explain": "Alt text says what the picture shows. A caption tells every reader more about it."},
            {"type": "code", "title": "Find the mistake: alt text that does not help",
             "html": "<p>Click the flower and click <strong>Alt Text</strong>. Somebody wrote the name of the file. That does not help a listener.</p><p>Write alt text that says what the picture shows.</p>",
             "doc": doc(styled("The School Garden", "h1"), pic("flower", w=4, alt="Image of IMG_2041.jpg"), "We planted it in March.", tools=["alt"]),
             "hint": "What do you see? You could write: A pink flower with two green leaves. Then click Done.",
             "checks": [P("flower", "The alt text says that it is a flower", "flower {got}. Say what the picture shows, with the word flower in it.", alt=["flower"])],
             "solution": ["The School Garden", "[Flower picture]", "We planted it in March.", "[Alt text Flower: A pink flower with two green leaves.]"]},
            {"type": "code", "title": "Your turn: a page for everyone",
             "html": "<p>Make this page ready for every reader.</p><ul><li>Write alt text for the <strong>tree</strong>. Use the word <strong>tree</strong>.</li><li>Write alt text for the <strong>apple</strong>. Use the word <strong>apple</strong>.</li><li>Insert a caption for the <strong>tree</strong> that says how old it is: <strong>Our tree is 40 years old</strong>.</li></ul>",
             "doc": doc(styled("Apple Day", "h1"), pic("tree", w=4), "We pick the apples together in October.", pic("apple", w=3), "Last year we made 60 bottles of juice.", tools=["alt", "caption"]),
             "hint": "Click the tree, then Alt Text. Click the apple, then Alt Text. Last, click the tree again, click Insert Caption and type the words after Figure 1.",
             "checks": [P("tree", "The tree has good alt text", "tree {got}. Say what the picture shows, with the word tree in it.", alt=["tree"]), P("apple", "The apple has good alt text", "apple {got}. Say what the picture shows, with the word apple in it.", alt=["apple"]),
                        chk("caption", "The tree has a caption that says how old it is", "The tree {got}. Click it, click Insert Caption and type: Our tree is 40 years old.", name="tree", has=["40", "forty"])],
             "solution": ["Apple Day", "[Tree picture]", "We pick the apples together in October.", "[Apple picture]", "Last year we made 60 bottles of juice.",
                          "[Alt text Tree: An apple tree with red apples on a green hill.]", "[Alt text Apple: A red apple with a green leaf.]", "[Caption Tree: Our tree is 40 years old]"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "pictures-you-may-use", "title": "Pictures You Are Allowed to Use",
        "summary": "Find out who decides about a picture, what a licence says, and how to write a credit line.",
        "steps": [
            {"type": "learn", "title": "Who decides?",
             "html": "<p>It is easy to copy a picture from a website. That does not mean you may use it.</p><!--term-->"
                     "<p>The safest pictures are your own photos and drawings. You can also ask the maker. If they say yes, keep the message.</p>",
             "terms": [term("Copyright")], "image": img("who-decides-about-a-picture"),
             "after": "<p>The exact rules are not the same in every country. Many countries have special rules for work at school. If you are not sure, ask a teacher or choose another picture.</p>",
             "cheat": [{"code": "Your own photo or drawing", "say": "The safest picture to use"}]},
            {"type": "quiz", "ask": "You find a great photo with a web search. May you put it on a poster for your club?",
             "options": ["Only if the maker or a licence allows it", "Yes, everything online is free to use", "Yes, if you make it smaller first", "Yes, if the poster is in colour"],
             "answer": 0, "explain": "Somebody made that photo and has the copyright. Look for a licence, or ask the maker."},
            {"type": "learn", "title": "Licences and credit",
             "html": "<p>Some makers say in advance what you may do with their pictures.</p><!--term-->"
                     "<p><strong>Creative Commons</strong> (CC) licences are well known:</p><ul><li><strong>CC0:</strong> you may use the picture, and you do not have to say who made it.</li><li><strong>CC BY:</strong> you may use it, and you must give credit.</li><li><strong>NC</strong> in the name means that you may not use it to make money.</li></ul><!--term-->"
                     "<p>Try it: click after the full stop, press <kbd>Enter</kbd> and type this credit line: <strong>Bicycle by Rosa Lind, CC BY 4.0</strong></p>",
             "terms": [term("Licence"), term("Credit")], "image": img("may-i-use-this-picture"),
             "doc": doc(pic("bicycle", w=5, alt="An orange bicycle on grass"), "We ride every Sunday.", tools=I),
             "after": "<p>The credit line names the picture, the maker and the licence. Put it near the picture or at the end of the document. Add a link to the picture if you can.</p>",
             "word": ONLINE, "cheat": [{"code": "Name, maker, licence", "say": "What goes in a credit line"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Somebody reads the last line of this page. What does it tell them?",
             "doc": doc(pic("sun", w=2.5, alt="A smiling yellow sun"), "Summer school starts on 6 July.", "Sun by Tomas Reyle, CC BY 4.0"),
             "options": ["Who made the picture, and its licence", "Who teaches at the summer school", "How big the picture is", "What the picture cost"],
             "answer": 0, "explain": "Tomas Reyle made the picture. CC BY 4.0 is the licence, and BY means that you must name him."},
            {"type": "quiz", "ask": "A picture without a \u00a9 sign is free for everyone to use.",
             "options": ["True", "False"], "answer": 1, "explain": "False. In most countries, copyright starts when the picture is made. A \u00a9 sign is not needed."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["CC BY: use it, and give", "[[credit]] to the maker.", "[[CC0]]: no credit needed.", "No licence? [[Ask]] first."],
             "extra": ["money", "Print"],
             "explain": "Always look for the licence before you use a picture you did not make."},
            {"type": "code", "title": "Find the mistake: found on the internet",
             "html": "<p>The last line of this poster does not say who made the picture. The page with the picture says: <em>Kite, by Tomas Reyle. Licence: CC BY 4.0.</em></p><p>Change the last line to a real credit line.</p>",
             "doc": doc(styled("Kite Club", "h1"), pic("kite", w=3, alt="A red, yellow and blue kite in the sky"), "We meet on the hill every Saturday.", "Picture from the internet", tools=["select"]),
             "hint": "Select the last line and type: Kite by Tomas Reyle, CC BY 4.0",
             "checks": [chk("text", "The maker is named", "The last line should name Tomas Reyle. It says {got}.", para=3, has="Tomas Reyle"), chk("text", "The licence is there", "The last line should have the licence, CC BY 4.0. It says {got}.", para=3, has="CC BY 4.0"),
                        chk("text", "\u201cfrom the internet\u201d is gone", "Take the words from the internet away.", lacks="from the internet"), says(2, "We meet on the hill every Saturday.", "The other line has not changed")],
             "solution": ["Kite Club", "[Kite picture]", "We meet on the hill every Saturday.", "Kite by Tomas Reyle, CC BY 4.0"]},
            {"type": "code", "title": "Your turn: a poster for the bike club",
             "html": "<p>Finish this poster. The drawing <strong>Bicycle</strong> was made by <strong>Rosa Lind</strong>. Its licence is <strong>CC BY 4.0</strong>.</p>"
                     "<ol><li>Insert the <strong>Bicycle</strong> under <strong>Bike Club</strong>.</li><li>Write alt text for it.</li><li>Add a credit line at the end.</li></ol>",
             "doc": doc(styled("Bike Club", "h1"), "", "Ride with us on Sunday at ten. Bring a helmet and some water.", tools=["pic", "alt"]),
             "hint": "Click the empty line and insert the Bicycle. While it is selected, click Alt Text. Then click at the end of the last line, press Enter and type: Bicycle by Rosa Lind, CC BY 4.0",
             "checks": [P("bicycle", "The bicycle is under the heading", "bicycle {got}. Click the empty line under Bike Club, then insert it.", after=1), P("bicycle", "It has good alt text", "bicycle {got}. Say what the picture shows, with the word bicycle or bike in it.", alt=["bicycle", "bike"]),
                        chk("text", "The maker is named at the end", "The credit line at the end should name Rosa Lind. It says {got}.", para=3, has="Rosa Lind"), chk("text", "The licence is there", "The credit line should have the licence, CC BY 4.0. It says {got}.", para=3, has="CC BY 4.0"), count(1)],
             "solution": ["Bike Club", "Ride with us on Sunday at ten. Bring a helmet and some water.", "Bicycle by Rosa Lind, CC BY 4.0", "[Insert Bicycle under line 1]", "[Alt text Bicycle: An orange bicycle on green grass.]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-6-quiz-and-project", "title": "Quiz and Project: Newsletter Story",
        "summary": "Check what you know about pictures, then put two pictures in a story for a newsletter.",
        "steps": [
            {"type": "learn", "title": "Section 6 in a nutshell",
             "html": "<ul><li>Click the right place first. Then <strong>Insert</strong> &gt; <strong>Pictures</strong>.</li><li>Click a picture to see the <strong>Picture Format</strong> tab.</li><li>Drag a <strong>corner</strong> to resize it.</li>"
                     "<li><strong>Square</strong> puts words beside a picture.</li><li><strong>Crop</strong> hides parts. They can stay in the file.</li><li><strong>Alt text</strong> is for people who cannot see the picture. A <strong>caption</strong> is for everyone.</li><li>Use only pictures you are allowed to use.</li></ul>"},
            {"type": "quiz", "ask": "Your photo is too wide for the page. How do you make it fit without changing its shape?",
             "options": ["Drag a corner handle", "Drag a side handle", "Press Enter above it", "Give it a caption"],
             "answer": 0, "explain": "A corner handle makes the photo smaller and keeps its proportions."},
            {"type": "quiz", "ask": "The Picture Format tab is missing. What do you do?",
             "options": ["Click a picture", "Save the document", "Start Word again", "Click the Home tab"],
             "answer": 0, "explain": "The tab shows only when a picture is selected. Click a picture and it comes back."},
            {"type": "quiz", "ask": "You want a small photo with the words of your story beside it. What do you choose?",
             "options": ["Square", "In Line with Text", "Top and Bottom", "Crop"],
             "answer": 0, "explain": "With Square, the words go around the picture. Top and Bottom keeps the space beside it empty."},
            {"type": "quiz", "ask": "A stranger stands at the edge of your photo. How do you hide them?",
             "options": ["Crop the picture", "Write alt text", "Choose Square", "Drag a side handle"],
             "answer": 0, "explain": "Crop hides the edge of the picture. Before you share the file, delete the hidden part with Compress Pictures."},
            {"type": "quiz", "ask": "A screen reader reads the alt text of a picture aloud.",
             "options": ["True", "False"], "answer": 0, "explain": "True. That is how people who cannot see the picture find out what it shows."},
            {"type": "quiz", "ask": "A picture has the licence CC BY. What do you have to do?",
             "options": ["Name the maker", "Pay the maker", "Print it in colour", "Make it smaller"],
             "answer": 0, "explain": "BY means that you must say who made the picture. A short credit line is enough."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A new picture goes where the", "[[cursor]] is. [[Crop]] hides a", "part of it. A [[caption]] tells", "every reader more about it."],
             "extra": ["ribbon", "Undo"],
             "explain": "Insert, crop and explain: three jobs for nearly every picture."},
            {"type": "code", "project": True, "title": "Project: Newsletter story",
             "html": "<p>This story needs two good pictures. Follow the steps.</p>"
                     "<ol><li>Click at the start of <strong>On Sunday, more than fifty</strong> and insert the <strong>Kite</strong>.</li><li>Make the kite about <strong>4 cm</strong> wide.</li><li>Wrap the text: <strong>Square, picture on the right</strong>.</li><li>Write <strong>alt text</strong> for the kite.</li>"
                     "<li>Crop the picture of the <strong>boat</strong> so that the bin is hidden.</li><li>Insert a <strong>caption</strong> for the boat, such as <strong>Free rides on the lake</strong>.</li></ol>",
             "doc": doc(styled(KITE[0], "h1"), *KITE[1:], pic("boat", w=9, alt="A sailing boat on blue water"), tools=["pic", "size", "crop", "wrap", "alt", "caption"]),
             "hint": "Work on the kite first, while it is selected: Width 4, Wrap Text, Alt Text. Then click the boat, click Crop and drag the left handle past the bin. Click Crop again, then Insert Caption.",
             "checks": [P("kite", "The kite is in the first paragraph of the story", "kite {got}. Put the cursor before On Sunday, then insert it.", after=1), P("kite", "The kite is about 4 cm wide", "kite {got}. Make it between 3.5 and 4.5 cm wide.", width_min=3.5, width_max=4.5),
                        P("kite", "The kite is not stretched", "kite {got}. Click Reset Picture & Size, then drag a corner.", stretched=False), P("kite", "The words go around the kite, which is on the right", "kite {got}. Choose Square, picture on the right.", side="right"),
                        P("kite", "The kite has good alt text", "kite {got}. Say what the picture shows, with the word kite in it.", alt=["kite"]), P("boat", "The bin is hidden, and the whole boat shows", "boat {got}. The bin should be hidden, but not the sails.", crop_left=NOBIN, crop_top=[0, 13], crop_right=[0, 14], crop_bottom=[0, 17]),
                        P("boat", "The boat is not stretched", "boat {got}. Click Reset Picture & Size, then crop again.", stretched=False), chk("caption", "The boat has a caption", "The boat {got}. Click it, click Insert Caption and write about the boat, the lake or the rides.", name="boat", has=["boat", "sail", "lake", "ride"]),
                        *[says(n, KITE[n - 1], f"Line {n} of the text has not changed") for n in (1, 2, 3, 4)], NO_BLANK],
             "solution": [*KITE, "[Sailing boat picture]", "[Insert Kite at the start of line 2]", "[Picture Kite: 4 cm wide, Square right]", "[Alt text Kite: A red, yellow and blue kite high in the sky.]", "[Picture Sailing boat: Crop left 30%]", "[Caption Sailing boat: Free rides on the lake]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and finish the same story in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Save our picture of a kite on your computer: <a href=\"../files/word-course/kite-picture.png\" download>download the kite</a>.</li>"
                     "<li>Click before <strong>On Sunday</strong>. Click <strong>Insert</strong> &gt; <strong>Pictures</strong> &gt; <strong>This Device</strong> and choose the kite.</li>"
                     "<li>On the <strong>Picture Format</strong> tab, set the width to 4 cm. Click <strong>Wrap Text</strong> &gt; <strong>Square</strong>, then drag the kite to the right.</li><li>Click <strong>Alt Text</strong> and describe the kite.</li>"
                     "<li>Click the boat, click <strong>Crop</strong> and hide the bin. Press <kbd>Esc</kbd>.</li><li>Click <strong>References</strong> &gt; <strong>Insert Caption</strong> and write a caption for the boat.</li><li>Save the file as <strong>kite-day-story</strong>.</li></ol>"
                     "<p>Then open the model answer to compare. Next, write a short story about a day of your own, with a photo you took yourself.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 1, 2, 3, 0, 2, 1, 0, 3, 1, 2]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-6.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-6.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
