"""Builds content/powerpoint-course/notes-5.json (PowerPoint Basic, Section 5 notes). Run: python3 scripts/make_powerpoint_notes5.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section2 import only, two
from make_powerpoint_section5 import ALTBOX, COMPRESS, CROP, GUIDES, INSERT, ONLINE, REM, RESET, T, pic


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


C = []
C.append({
    "id": "insert-a-picture", "lesson": "insert-a-picture", "title": "Insert a picture",
    "intro": "<p>A picture can show in one second what takes many words to explain. Use one that helps people understand your talk.</p><p>The easiest way is a layout with an empty content box, such as <strong>Two Content</strong>. The picture goes into that box and has the right size at once.</p>",
    "terms": terms("Insert tab", "Picture Format tab"),
    "steps": ["Open the slide.", "Click <strong>Insert</strong>, then <strong>Pictures</strong>.", "Choose where the picture is, for example <strong>This Device</strong>.", "Choose the picture and click <strong>Insert</strong>.", "Wrong picture? Click it once and press <kbd>Delete</kbd>."],
    "powerpoint": INSERT, "images": [img("insert-a-picture"), img("picture-format-tab")],
    "example": {"title": "With and without an empty box", "intro": "<p>Insert the Tree on slide 1 and the Sun on slide 2. Look at where they land.</p>",
                "deck": deck(two("Our old tree", ["It is a hundred years old", "Birds live in it"]), only("A sunny week"), tools=["pic"]),
                "explain": ["Slide 1 has an empty box on the right, so the tree goes there.", "Slide 2 has only a title, so the sun is in the middle of the slide.", "After you insert a picture, it is selected."]},
    "mistakes": [{"wrong": "A picture that has nothing to do with the topic", "why": "People think about the picture and not about what you say.", "right": "A picture that shows what you talk about"}, {"wrong": "Five small pictures on one slide", "why": "Nobody knows where to look first.", "right": "One good picture on each slide"}],
    "practice": [
        task("Easy", "A picture for the cat", "<p>Insert the <strong>Cat</strong> on this slide.</p>", deck(two("Lost cat", ["Her name is Luna", "Call us, please"]), tools=["pic"]), [two("Lost cat", ["Her name is Luna", "Call us, please"], pics=[pic("cat", "body2")])], "<p>The box on the right was empty, so the cat went into it.</p>"),
        task("Medium", "Swap the pictures", "<p>This slide is about apples. Delete the wrong picture and insert the <strong>Apple</strong>.</p>", deck(two("Apple pie", ["Six apples", "Some sugar"], pics=[pic("frog", "body2")]), tools=["pic"]), [two("Apple pie", ["Six apples", "Some sugar"], pics=[pic("apple", "body2")])], "<p>When you delete a picture in a content box, the empty box comes back. The next picture goes into it.</p>")],
    "remember": REM[1]})
C.append({
    "id": "resize-from-a-corner", "lesson": "resize-from-a-corner", "title": "Resize from a corner",
    "intro": "<p>A stretched picture looks wrong, and people notice it at once. A picture that is too small does not help either.</p><p>Drag a <strong>corner</strong> handle, or type a size in the <strong>Height</strong> or <strong>Width</strong> box. Both ways keep the proportions.</p>",
    "terms": terms("Sizing handle", "Proportions"),
    "steps": ["Click the picture.", "Drag a <strong>corner</strong> handle inwards or outwards.", "Is it stretched already? Use <strong>Reset Picture &amp; Size</strong>, then resize it again.", "Stand a few steps back. Can you see what it shows?"],
    "powerpoint": RESET, "images": [img("corner-or-side-handles"), img("stretched-and-correct"), img("big-enough-to-see")],
    "example": {"title": "Corner and side", "intro": "<p>Drag a corner of the cat first. Then drag a side. Which one keeps the cat's shape? Reset it at the end.</p>",
                "deck": deck(only("Try the handles", pics=[pic("cat", w=8, alt="A grey cat")]), tools=["size"]),
                "explain": ["A corner changes the width and the height together.", "A side changes only one of them, so the cat gets too thin or too wide.", "Reset Picture & Size brings back the first shape."]},
    "mistakes": [{"wrong": "Dragging a side handle to fill an empty space", "why": "The picture is stretched.", "right": "Drag a corner, then crop what is too much"}, {"wrong": "A tiny picture in the corner of the slide", "why": "People at the back cannot see it.", "right": "Let the picture fill about half of the slide"}],
    "practice": [
        task("Easy", "Repair the frog", "<p>This frog is too flat. Give it its own shape again.</p>", deck(only("A flat frog", pics=[pic("frog", x=9, y=8, w=16, h=5)]), tools=["size"]), [only("A flat frog", pics=[pic("frog", x=13, y=7.5)])], "<p>Click the frog, then Reset Picture &amp; Size. The new size can be different from ours.</p>"),
        task("Medium", "Bigger, please", "<p>Make the flower about <strong>9 cm</strong> wide. Keep its proportions and keep it on the slide.</p>", deck(two("Our garden", ["Red roses", "Pink daisies"], pics=[pic("flower", "body2", x=22, y=9, w=4)]), tools=["size", "place"]), [two("Our garden", ["Red roses", "Pink daisies"], pics=[pic("flower", "body2", x=19.5, y=6, w=9)])],
             "<p>Type 9 in the Width box. The height becomes 10.8 cm by itself.</p>")],
    "remember": REM[2]})
C.append({
    "id": "move-and-line-up", "lesson": "move-and-line-up", "title": "Move a picture and line it up",
    "intro": "<p>Drag the <strong>middle</strong> of a picture to move it. PowerPoint helps you with red dashed lines, the smart guides.</p><p>A slide looks tidy when things have the same top, the same middle or the same edge.</p>",
    "terms": terms("Object", "Smart guides", "Nudge"),
    "steps": ["Point at the middle of the picture, not at a circle.", "Drag it to its new place.", "Watch for a red dashed line, then let go.", "Use the arrow keys for the last tiny bit."],
    "powerpoint": GUIDES, "images": [img("smart-guides"), img("nudge-with-the-arrow-keys")],
    "example": {"title": "Three in a row", "intro": "<p>Put the three pictures in one straight row. Use the red lines.</p>",
                "deck": deck(only("Things we see in the park", pics=[pic("tree", x=2.5, y=7, w=7.5, alt="A tree"), pic("bicycle", x=11.5, y=10.4, w=11, alt="A bicycle"), pic("apple", x=24.5, y=5.6, w=7, alt="A red apple")]), tools=["place"]),
                "explain": ["The pictures have different heights, so line up their middles or their bottoms.", "The line jumps from picture to picture. Choose one and use it for all three.", "The space between them looks best when it is about the same."]},
    "mistakes": [{"wrong": "A picture on top of the words", "why": "Nobody can read the text behind it.", "right": "Put the picture beside the text"}, {"wrong": "Two pictures that are almost level", "why": "It looks like a mistake.", "right": "Use a smart guide to make them exactly level"}],
    "practice": [
        task("Easy", "Free the words", "<p>The cat sits on the text. Move it to the right side.</p>", deck(slide("Cat care", "Fresh water", "A quiet bed", pics=[pic("cat", x=3, y=6, w=8)]), tools=["place"]), [slide("Cat care", "Fresh water", "A quiet bed", pics=[pic("cat", x=21, y=6, w=8)])], "<p>All the words are free now, and all of the cat is on the slide.</p>"),
        task("Medium", "Side by side", "<p>Make the sun <strong>level</strong> with the kite.</p>", deck(only("Good kite weather", pics=[pic("kite", x=5, y=6, w=8), pic("sun", x=20, y=8.5, w=8)]), tools=["place"]), [only("Good kite weather", pics=[pic("kite", x=5, y=6, w=8), pic("sun", x=20, y=7.33, w=8)])],
             "<p>Drag the sun until a red line goes through both pictures. The same top or the same bottom is right too.</p>")],
    "remember": REM[3]})
C.append({
    "id": "crop-a-picture", "lesson": "crop-a-picture", "title": "Crop a picture",
    "intro": "<p>Crop when a photo shows too much. People then see the important part first.</p><p>The hidden part is still in the file. If it is private, delete it with <strong>Compress Pictures</strong> before you share the file.</p>",
    "terms": terms("Crop", "Compress Pictures"),
    "steps": ["Click the picture, then <strong>Crop</strong>.", "Drag the black handles inwards.", "Click <strong>Crop</strong> again, or press <kbd>Esc</kbd>.", "Now there is space. Make the picture bigger with a corner handle.", "Is the hidden part private? Use Compress Pictures and save."],
    "powerpoint": {**CROP, "note": CROP["note"] + " To delete the hidden parts, click <strong>Compress Pictures</strong>. " + COMPRESS["note"].split(" Our practice")[0]}, "images": [img("crop-a-picture"), img("cropped-parts-stay-in-the-file")],
    "example": {"title": "What do people see first?", "intro": "<p>Crop this picture so that people look at the owl. Then make it bigger.</p>",
                "deck": deck(only("Who is awake?", pics=[pic("owl", alt="A brown owl on a branch at night")]), tools=["crop", "size", "place"]),
                "explain": ["More than half of the picture is dark sky.", "After you crop the left side, the owl is the first thing you see.", "Reset Picture & Size brings the sky back, so nothing is lost here."]},
    "mistakes": [{"wrong": "Cropping off a part of a face", "why": "The photo looks strange, and it is not kind to the person.", "right": "Leave a little space around the head"}, {"wrong": "Cropping a photo to hide a private address, and nothing more", "why": "The address can still be in the file.", "right": "Crop, then delete the hidden part with Compress Pictures"}],
    "practice": [
        task("Easy", "No rubbish", "<p>Crop the rubbish bin away. Keep all of the dog.</p>", deck(only("A walk with Rex", pics=[pic("dog", y=5.6)]), tools=["crop"]), [only("A walk with Rex", pics=[pic("dog", crop=(40, 0, 0, 0), x=15.5, y=5.6)])], "<p>Hide between 24% and 49% at the left.</p>"),
        task("Medium", "Only the kite", "<p>Crop the tail of the kite away at the bottom. Then make the picture <strong>10 cm</strong> wide.</p>", deck(two("A new kite", ["Red, yellow and blue", "It flies very high"], pics=[pic("kite", "body2", x=21, y=7, w=6)]), tools=["crop", "size", "place"]),
             [two("A new kite", ["Red, yellow and blue", "It flies very high"], pics=[pic("kite", "body2", x=19.3, y=6, w=10, crop=(0, 0, 0, 37))])], "<p>The kite is much bigger than before, and it still fits beside the words.</p>")],
    "remember": REM[4]})
C.append({
    "id": "alt-text", "lesson": "alt-text", "title": "Alt text",
    "intro": "<p>Alt text is a short description behind a picture. People who cannot see the picture can listen to it.</p><p>Every picture needs one of two things: <strong>alt text</strong>, or a tick at <strong>Mark as decorative</strong>.</p>",
    "terms": terms("Alt text", "Screen reader", "Decorative"),
    "steps": ["Click the picture, then <strong>Alt Text</strong>.", "Did PowerPoint write something for you? Read it and correct it.", "Say what matters in one or two sentences.", "Does the picture give no information? Tick <strong>Mark as decorative</strong>."],
    "powerpoint": ALTBOX, "images": [img("alt-text-read-aloud"), img("good-and-weak-alt-text")],
    "example": {"title": "The same picture in two talks", "intro": "<p>Open the alt text of both boats. It is different because the talks are different.</p>",
                "deck": deck(slide("Our holiday", pics=[pic("sailboat", "body", lay="content", alt="We sailed across the lake in a small boat.")]), slide("Parts of a boat", pics=[pic("sailboat", "body", lay="content", alt="A sailing boat with one tall mast and two sails: a white one and an orange one.")]), tools=["alt"]),
                "explain": ["The first talk is about a holiday, so the alt text says what the family did.", "The second talk is about boats, so it names the parts.", "Ask yourself: why is this picture on the slide?"]},
    "mistakes": [{"wrong": "\u201cPicture of a cat\u201d", "why": "The screen reader says already that it is a picture.", "right": "\u201cA grey cat sleeps on a chair\u201d"}, {"wrong": "Marking every picture as decorative to save time", "why": "People who use a screen reader miss important information.", "right": "Only pictures that give no information"}],
    "practice": [
        task("Easy", "Describe the bicycle", "<p>Write alt text for this bicycle.</p>", deck(only("For sale", pics=[pic("bicycle", w=14)]), tools=["alt"]), [only("For sale", pics=[pic("bicycle", w=14, alt="An orange bicycle with black tyres")])], "<p>Your words can be different. A buyer wants to know the kind of bicycle and its colour.</p>"),
        task("Medium", "Two pictures, two answers", "<p>Mark the waves as decorative. Write alt text for the boat.</p>", deck(two("Learn to sail", ["Starts in May", "No experience needed"], pics=[pic("sailboat", "body2"), pic("waves", x=3, y=16.2, w=11)]), tools=["alt"]),
             [two("Learn to sail", ["Starts in May", "No experience needed"], pics=[pic("sailboat", "body2", alt="A small sailing boat on a lake"), pic("waves", x=3, y=16.2, w=11, deco=True)])], "<p>The boat shows what people will learn. The waves only look nice.</p>")],
    "remember": REM[5]})
C.append({
    "id": "pictures-you-are-allowed-to-use", "lesson": "pictures-you-are-allowed-to-use", "title": "Pictures you are allowed to use",
    "intro": "<p>Most pictures on the web belong to somebody. You need permission to use them.</p><p>There are easy ways to stay safe: use your own pictures, use Stock Images, or use a picture with a Creative Commons licence and give credit.</p>",
    "terms": terms("Copyright", "Licence", "Creative Commons", "Stock Images", "Credit"),
    "steps": ["Can you take the photo yourself? Then do that first.", "If not, look in <strong>Stock Images</strong>, or search for Creative Commons pictures.", "Read the licence. What does it let you do?", "Write down what it is, who made it and the licence.", "Put the credit near the picture or on the last slide."],
    "powerpoint": ONLINE, "images": [img("who-owns-a-picture"), img("where-to-find-pictures"), img("credit-a-picture")],
    "example": {"title": "A slide with credits", "intro": "<p>Look at the last slide of this talk. Each line says what it is, who made it and the licence. (The names are made up.)</p>",
                "deck": deck(two("Birds at night", ["Owls hunt in the dark"], pics=[pic("owl", "body2", alt="A brown owl on a branch at night")]), slide("Picture credits", "Owl: photo by Lucas Meyer, CC BY 4.0", "Map: drawn by our class"), at=2, tools=["show"]),
                "explain": ["The owl has a Creative Commons licence, so the maker is named.", "The class drew the map, so it is their own work.", "All credits are together on one slide, so the other slides stay clean."]},
    "mistakes": [{"wrong": "\u201cSource: the internet\u201d", "why": "It does not name the maker or the licence.", "right": "What it is, who made it, and the licence"}, {"wrong": "Cutting a maker's name off a photo", "why": "It hides whose work it is, and the licence may not allow it.", "right": "Leave the name on, or choose another picture"}],
    "practice": [
        task("Easy", "Write the credit", "<p>The tree is a photo by <strong>Omar Haddad</strong> with the licence <strong>CC BY 4.0</strong>. Type this credit on slide 2: <strong>Tree: photo by Omar Haddad, CC BY 4.0</strong></p>",
             deck(two("Trees give shade", ["Sit under one in summer"], pics=[pic("tree", "body2", alt="A tree with red fruit")]), slide("Picture credits"), at=2, tools=["new"]), [two("Trees give shade", ["Sit under one in summer"], pics=[pic("tree", "body2", alt="A tree with red fruit")]), slide("Picture credits", "Tree: photo by Omar Haddad, CC BY 4.0")], "<p>It has all three parts: what, who and the licence.</p>"),
        task("Medium", "Choose a safe picture", "<p>The maker of this frog photo said <strong>no</strong>. Delete it. Then insert the <strong>Flower</strong>, which is a drawing that you may use.</p>", deck(two("By the pond", ["Plants", "Insects"], pics=[pic("frog", "body2")]), tools=["pic"]), [two("By the pond", ["Plants", "Insects"], pics=[pic("flower", "body2")])],
             "<p>When the answer is no, choose another picture. There is always one.</p>")],
    "remember": REM[6]})

(PC / "notes-5.json").write_text(json.dumps({
    "title": "Section 5 Notes: Pictures",
    "summary": "Detailed notes for PowerPoint Basic Section 5: inserting a picture, resizing it from a corner, moving and lining up, cropping, alt text, and pictures you are allowed to use, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
