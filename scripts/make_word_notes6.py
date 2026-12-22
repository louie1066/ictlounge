"""Builds content/word-course/notes-6.json (Word Basic, Section 6 notes). Run: python3 scripts/make_word_notes6.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section5 import styled
from make_word_section6 import ALTBOX, BIN, CROP, INSERT, MOVE, ONLINE, REM, RESET, T, pic


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


def cap(n, t, f=""):
    return {"t": f"Figure {n} {t}", "look": "i s:9 c:darkblue", "f": f"st:caption {f}ls:1 sa:10"}


C = []
C.append({
    "id": "insert-a-picture", "lesson": "insert-a-picture", "title": "Insert a picture",
    "intro": "<p>A picture goes where the cursor is, like the next letter you type. So click the right place first.</p><p>Click a picture to select it. Then you can move it, change it or delete it.</p>",
    "terms": terms("Insert", "Picture Format tab"),
    "steps": ["Click where you want the picture.", "Click <strong>Insert</strong> &gt; <strong>Pictures</strong>.", "Choose where the picture is, such as <strong>This Device</strong>.", "Choose the picture and click <strong>Insert</strong>."],
    "word": INSERT, "images": [img("insert-a-picture"), img("picture-format-tab")],
    "example": {"title": "A picture under a heading", "intro": "<p>Add a picture of a tree to this page.</p>",
                "doc": doc(styled("Our oldest tree", "h1"), "", "It was here before the school.", tools=["pic"]),
                "explain": ["Click the empty line under the heading.", "Click <strong>Pictures</strong> and choose <strong>Tree</strong>.", "To take it away again, click the tree and press <kbd>Delete</kbd>."]},
    "mistakes": [{"wrong": "Inserting a picture without looking at the cursor", "why": "The picture can land in the middle of a word or at the wrong end of the page.", "right": "Click the right place first"},
                 {"wrong": "Looking for the Picture Format tab with no picture selected", "why": "The tab is hidden until you select a picture.", "right": "Click the picture, and the tab comes up"}],
    "practice": [
        task("Easy", "Good morning", "<p>Insert the <strong>Sun</strong> on the empty line.</p>", doc("Good morning!", "", "Breakfast is at eight.", tools=["pic"]), ["Good morning!", pic("sun", alt="A smiling yellow sun"), "Breakfast is at eight."],
             "<p>Click the empty line. Click Pictures, then Sun.</p>"),
        task("Medium", "The right picture", "<p>This page is about bicycles. Delete the wrong picture and insert the <strong>Bicycle</strong> in its place.</p>", doc(pic("apple", w=4, alt="A red apple"), "Check your brakes before every ride.", tools=["pic"]), [pic("bicycle", alt="An orange bicycle"), "Check your brakes before every ride."],
             "<p>Click the apple and press Delete. The cursor is now in the right place, so click Pictures and then Bicycle.</p>")],
    "remember": REM[1]})
C.append({
    "id": "resize-a-picture", "lesson": "resize-a-picture", "title": "Resize from a corner",
    "intro": "<p>A selected picture has eight <strong>sizing handles</strong>. The four at the corners change the width and the height together. The four at the sides change only one of them, so the picture stretches.</p>",
    "terms": terms("Sizing handle", "Proportions"),
    "steps": ["Click the picture.", "Drag a handle at a <strong>corner</strong>, or type a number in the <strong>Width</strong> box.", "If the picture looks stretched, click <strong>Reset Picture &amp; Size</strong> and start again."],
    "word": RESET, "images": [img("corner-or-side-handles"), img("keep-the-proportions")],
    "example": {"title": "Smaller, with the same shape", "intro": "<p>Make this cat smaller in two ways.</p>",
                "doc": doc(pic("cat", w=6, alt="A grey cat"), "Smoky likes boxes.", tools=["size"]),
                "explain": ["Drag a <strong>corner</strong> handle towards the middle. The cat gets smaller and keeps its shape.", "Type <strong>3</strong> in the <strong>Width</strong> box and press <kbd>Enter</kbd>. The height changes too.", "Drag a <strong>side</strong> handle. Now the cat is stretched. Press <kbd>Ctrl</kbd> + <kbd>Z</kbd>."]},
    "mistakes": [{"wrong": "Dragging a side handle to make a picture fit", "why": "People and animals look too thin or too wide.", "right": "Drag a corner. If the picture still does not fit, crop it"},
                 {"wrong": "Making a very small picture very big", "why": "A small photo can look blurred when you make it bigger.", "right": "Use a bigger photo"}],
    "practice": [
        task("Easy", "Make it smaller", "<p>Make the sun <strong>3 cm</strong> wide.</p>", doc(pic("sun", w=8, h=8, alt="A smiling yellow sun"), "Drink a lot of water today.", tools=["size"]), [pic("sun", w=3, alt="A smiling yellow sun"), "Drink a lot of water today."],
             "<p>Click the sun, type 3 in the Width box and press Enter.</p>"),
        task("Medium", "The thin tree", "<p>This tree is stretched. Give it its shape back, then make it <strong>4 cm</strong> wide.</p>", doc(pic("tree", w=2, h=9, alt="A tree with red apples"), "Trees make shade in summer.", tools=["size"]), [pic("tree", w=4, alt="A tree with red apples"), "Trees make shade in summer."],
             "<p>Click the tree and click Reset Picture &amp; Size. Then type 4 in the Width box and press Enter.</p>")],
    "remember": REM[2]})
RIVER = "The harbour is small, but it is busy all year. Fishing boats leave before the sun comes up. In summer there are visitors, music and a lot of ice cream."
C.append({
    "id": "wrap-text-around-a-picture", "lesson": "wrap-text-around-a-picture", "title": "Wrap text around a picture",
    "intro": "<p><strong>Wrap Text</strong> sets how words and a picture share the page.</p><ul><li><strong>In Line with Text:</strong> the picture is part of a line, like one very big letter.</li><li><strong>Square:</strong> words go beside the picture.</li><li><strong>Top and Bottom:</strong> words go only above and below it.</li></ul>",
    "terms": terms("Wrap Text", "In Line with Text", "Square", "Top and Bottom"),
    "steps": ["Click the picture.", "On the <strong>Picture Format</strong> tab, click <strong>Wrap Text</strong>.", "Choose <strong>Square</strong> for a small picture with words beside it.", "Choose <strong>Top and Bottom</strong> for a wide picture."],
    "word": MOVE, "images": [img("in-line-with-text"), img("square-or-top-and-bottom")],
    "example": {"title": "Three ways to place a lighthouse", "intro": "<p>Try each choice and watch the words.</p>",
                "doc": doc(pic("lighthouse", RIVER, w=3.6, alt="A red and white lighthouse"), tools=["wrap"]),
                "explain": ["Click the lighthouse and click <strong>Wrap Text</strong>.", "Choose <strong>Square, picture on the left</strong>. The words move beside the picture.", "Choose <strong>Top and Bottom</strong>. The words are now only under it."]},
    "mistakes": [{"wrong": "Leaving a big picture In Line with Text inside a paragraph", "why": "The line becomes as tall as the picture and leaves a hole in the text.", "right": "Choose Square"},
                 {"wrong": "Pressing Enter or the space bar to move words around a picture", "why": "Everything moves again as soon as you change a word.", "right": "Use Wrap Text"}],
    "practice": [
        task("Easy", "Words beside the flower", "<p>Choose <strong>Square</strong>, with the picture on the <strong>left</strong>.</p>", doc(pic("flower", "This flower opens in the morning and closes at night. Bees visit it all day long.", w=3, alt="A pink flower"), tools=["wrap"]), [pic("flower", "This flower opens in the morning and closes at night. Bees visit it all day long.", w=3, wrap="left", alt="A pink flower")],
             "<p>Click the flower. Click Wrap Text, then Square, picture on the left.</p>"),
        task("Medium", "A wide picture", "<p>The boat is too wide to have words beside it. Choose <strong>Top and Bottom</strong>.</p>", doc(pic("boat", RIVER, w=9, crop=BIN, alt="A sailing boat"), tools=["wrap"]), [pic("boat", RIVER, w=9, crop=BIN, wrap="top", alt="A sailing boat")],
             "<p>Click the boat. Click Wrap Text, then Top and Bottom.</p>")],
    "remember": REM[3]})
C.append({
    "id": "crop-a-picture", "lesson": "crop-a-picture", "title": "Crop a picture",
    "intro": "<p><strong>Crop</strong> hides parts at the edges of a picture. The rest does not change its size or its shape.</p><p>The hidden parts stay in the file. That is useful if you change your mind, but be careful with private things.</p>",
    "terms": terms("Crop"),
    "steps": ["Click the picture.", "On the <strong>Picture Format</strong> tab, click <strong>Crop</strong>.", "Drag the black handles inwards. The faint part will be hidden.", "Click <strong>Crop</strong> again, or press <kbd>Esc</kbd>."],
    "word": {**CROP, "note": CROP["note"] + " To delete the hidden parts for good, click <strong>Compress Pictures</strong> and tick <strong>Delete cropped areas of pictures</strong>."}, "images": [img("crop-a-picture"), img("hidden-not-gone")],
    "example": {"title": "Only the boat", "intro": "<p>Hide the rubbish bin at the left.</p>",
                "doc": doc(pic("boat", w=10, alt="A sailing boat, with a rubbish bin on a pier at the left"), "The Swallow is 60 years old.", tools=["crop"]),
                "explain": ["Click the picture and click <strong>Crop</strong>.", "Drag the black handle on the left side past the bin.", "Click <strong>Crop</strong> again. To see the bin again, click <strong>Reset Picture &amp; Size</strong>."]},
    "mistakes": [{"wrong": "Dragging a round handle to hide a part", "why": "Round handles change the size. Nothing is hidden.", "right": "Click Crop first. Then drag a black handle"},
                 {"wrong": "Cropping out private things and sharing the file", "why": "Other people can bring the hidden part back.", "right": "Use Compress Pictures to delete the cropped parts first"}],
    "practice": [
        task("Easy", "Bring it back", "<p>Something is hidden in this picture. Bring it back.</p>", doc(pic("boat", w=7, crop=BIN, alt="A sailing boat"), "What is on the pier?", tools=["crop"]), [pic("boat", w=12, alt="A sailing boat"), "What is on the pier?"],
             "<p>Click the picture and click Reset Picture &amp; Size. You can also click Crop and drag the left handle out again.</p>"),
        task("Medium", "Close to the face", "<p>Crop the picture so that you see only the <strong>head</strong> of the cat.</p>", doc(pic("cat", w=6, alt="A grey cat"), "Have you seen Smoky?", tools=["crop"]), [pic("cat", w=4.2, h=3.4, crop=(15, 6, 15, 38), alt="The face of a grey cat"), "Have you seen Smoky?"],
             "<p>Click Crop. Drag the bottom handle up, under the chin. Then drag the left and right handles in a little. Your result can be a bit different.</p>")],
    "remember": REM[4]})
C.append({
    "id": "alt-text-and-captions", "lesson": "alt-text-and-captions", "title": "Alt text and captions",
    "intro": "<p>A picture often needs two texts:</p><ul><li><strong>Alt text</strong> says what the picture shows. It is hidden, and a screen reader reads it aloud.</li><li>A <strong>caption</strong> is on the page, and everyone can read it.</li></ul>",
    "terms": terms("Alt text", "Caption"),
    "steps": ["Click the picture and click <strong>Alt Text</strong>.", "Write one or two short sentences. Say what matters in the picture.", "Do not start with \u201cpicture of\u201d.", "For a caption, click the picture and then <strong>References</strong> &gt; <strong>Insert Caption</strong>.", "Type your words after <strong>Figure 1</strong>."],
    "word": {**ALTBOX, "note": ALTBOX["note"] + " Captions are on another tab: <strong>References</strong> &gt; <strong>Insert Caption</strong>."}, "images": [img("what-alt-text-does"), img("alt-text-or-caption")],
    "example": {"title": "Both texts for one picture", "intro": "<p>Give this kite alt text and a caption.</p>",
                "doc": doc(pic("kite", w=3.6), "We made ten kites in one afternoon.", tools=["alt", "caption"]),
                "explain": ["Click the kite and click <strong>Alt Text</strong>. Type <strong>A red, yellow and blue kite in the sky</strong>.", "Click <strong>Insert Caption</strong>. Type <strong>The first kite we made</strong>.", "The alt text says what you see. The caption says something you cannot see."]},
    "mistakes": [{"wrong": "Writing the file name as alt text", "why": "\u201cIMG_2041\u201d tells a listener nothing.", "right": "Say what the picture shows"},
                 {"wrong": "Typing \u201cFigure 1\u201d by hand", "why": "The numbers do not change when you add a picture.", "right": "Use Insert Caption, and Word counts for you"}],
    "practice": [
        task("Easy", "Describe the cat", "<p>Write alt text for this picture.</p>", doc(pic("cat", w=4), "Smoky is home again!", tools=["alt"]), [pic("cat", w=4, alt="A grey cat with yellow eyes"), "Smoky is home again!"],
             "<p>Click the cat, click Alt Text and write what you see, such as: A grey cat with yellow eyes. The text does not show on the page.</p>"),
        task("Medium", "Two captions", "<p>Insert a caption for each picture. What do you see in front of your words?</p>", doc(pic("apple", w=3, alt="A red apple"), pic("flower", w=3, alt="A pink flower"), "Both grow in our garden.", tools=["caption"]), [pic("apple", w=3, alt="A red apple"), cap(1, "An apple from our tree"), pic("flower", w=3, alt="A pink flower"), cap(2, "A flower by the gate"), "Both grow in our garden."],
             "<p>Click a picture, click Insert Caption, type your words and click OK. Do the same for the other one. Word writes Figure 1 and Figure 2.</p>")],
    "remember": REM[5]})
C.append({
    "id": "pictures-you-may-use", "lesson": "pictures-you-may-use", "title": "Pictures you are allowed to use",
    "intro": "<p>The maker of a picture decides who may use it. This is <strong>copyright</strong>. It is there even without a \u00a9 sign.</p><p>You may use your own pictures, pictures with a <strong>licence</strong> that allows it, and pictures from a maker who says yes to you.</p>",
    "terms": terms("Copyright", "Licence", "Credit"),
    "steps": ["Can you use your own photo or drawing? That is the safest choice.", "If not, look for the licence of the picture.", "<strong>CC0:</strong> you may use it, and no credit is needed.", "<strong>CC BY:</strong> you may use it, and you must give credit.", "No licence? Ask the maker, or choose another picture.", "Write a credit line: name, maker, licence."],
    "word": ONLINE, "images": [img("who-decides-about-a-picture"), img("may-i-use-this-picture")],
    "example": {"title": "A good credit line", "intro": "<p>Look at the last line of this page. It has three parts.</p>",
                "doc": doc(pic("tree", w=4, alt="A tree with red apples"), "We plant trees every spring.", "Apple tree by Rosa Lind, CC BY 4.0", tools=["pic"]),
                "explain": ["<strong>Apple tree</strong> is the name of the picture.", "<strong>Rosa Lind</strong> made it.", "<strong>CC BY 4.0</strong> is the licence. BY means that you must name the maker."]},
    "mistakes": [{"wrong": "Writing \u201cPicture from the internet\u201d", "why": "It does not say who made the picture or if you may use it.", "right": "Name the picture, the maker and the licence"},
                 {"wrong": "Using a picture because it has no \u00a9 sign", "why": "In most countries copyright starts when the picture is made. No sign is needed.", "right": "Look for a licence, or ask"}],
    "practice": [
        task("Easy", "Add the credit", "<p>The picture is called <strong>Frog</strong>. <strong>Tomas Reyle</strong> made it, and the licence is <strong>CC BY 4.0</strong>. Add a credit line at the end.</p>", doc(pic("frog", w=5, alt="A green frog on a leaf"), "Frogs need clean water.", tools=["pic"]), [pic("frog", w=5, alt="A green frog on a leaf"), "Frogs need clean water.", "Frog by Tomas Reyle, CC BY 4.0"],
             "<p>Click at the end of the last line, press Enter and type the credit line.</p>"),
        task("Challenge", "A page that is ready to share", "<p>Finish this page. Insert the <strong>Sun</strong> on the empty line and write alt text for it. Then add a credit line: the maker is <strong>Rosa Lind</strong> and the licence is <strong>CC BY 4.0</strong>.</p>", doc(styled("Summer Party", "h1"), "", "Bring something to eat and a friend.", tools=["pic", "size", "alt"]),
             [styled("Summer Party", "h1"), pic("sun", alt="A smiling yellow sun"), "Bring something to eat and a friend.", "Sun by Rosa Lind, CC BY 4.0"],
             "<p>Insert the sun first. While it is selected, click Alt Text. Then go to the last line, press Enter and type: Sun by Rosa Lind, CC BY 4.0</p>")],
    "remember": REM[6]})

(WC / "notes-6.json").write_text(json.dumps({
    "title": "Section 6 Notes: Pictures",
    "summary": "Detailed notes for Word Basic Section 6: insert a picture, resize it from a corner, wrap text around it, crop it, write alt text and captions, and use only pictures you are allowed to use, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-6.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
