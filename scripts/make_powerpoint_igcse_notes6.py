"""Builds content/powerpoint-igcse/notes-6.json (PowerPoint for IGCSE ICT, Section 6 notes). Run: python3 scripts/make_powerpoint_igcse_notes6.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. Links: part 6 at the top of js/powerpoint-igcse.js."""
import json

from make_powerpoint_igcse_section6 import (BEES, BOATS, BUTTON, EDIT, FILE, FOLD, LESSONS, MAIL, NIGHT, PARK, PC, PLACE, PLANTS, REM, ROUTE, RULES, SHOW, T, TIP_FILE, TIP_MAIL, TIP_NAMED, TIP_SHAPE, TIP_TEST, TIP_WORDS, TIPBOX, WALK,
                                            deck, img, ln, pic, shape, slide)


def terms(*w):
    return [{"term": x, "say": T[x]} for x in w]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


ACT = [*SHOW, "action", "shape", "exact", "fill"]
OBJ = [*SHOW, "alt", "exact"]
DOCS = ["entry-form.docx", "race-rules.pdf"]
CAT = lambda **kw: pic("sun", 25, 9, 5, 5, alt="A yellow sun", **kw)   # noqa: E731

C = []
C.append({
    "id": "link-to-a-slide", "lesson": "link-text-to-another-slide", "title": "A link to a slide",
    "intro": "<p>A link lets people jump. For a slide in the same presentation, the choice is <strong>Place in This Document</strong>.</p><p>Select only the words that the task names. After <strong>OK</strong>, they are blue and have a line under them.</p>",
    "terms": terms("Hyperlink", "Place in This Document"),
    "steps": ["Select the words from the task.", "Choose <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Insert Link</strong>.", "Click <strong>Place in This Document</strong>.", "Click the slide with the right title.", "Click <strong>OK</strong>."],
    "powerpoint": PLACE, "excel": TIP_WORDS, "images": [img("four-places-for-a-link")],
    "example": {"title": "To the route", "intro": "<p>Run the show from slide 1. On slide 2, click the blue words.</p>", "deck": deck(WALK, slide("Plan your evening", ln("the route", "s4", "See ", " before you go")), slide("What to bring", "A light", "Warm shoes"), ROUTE, tools=SHOW),
                "explain": ["Only the words the route are blue.", "The link jumps over slide 3.", "A click beside the link goes to slide 3."]},
    "mistakes": [{"wrong": "Linking the whole line", "why": "The task named only some of its words.", "right": "Select exactly these words, with no space before or after"}],
    "practice": [
        task("Easy", "One word", "<p>Link the word <strong>Lavender</strong> to the slide <strong>Help the bees</strong>.</p>", deck(BEES, PLANTS, slide("Help the bees", "They need flowers"), tools=SHOW, at=2), deck(BEES, slide("What to plant", ln("Lavender", "s3"), "Sunflowers", "Clover"), slide("Help the bees", "They need flowers")), "<p>A double-click selects one word.</p>"),
        task("Medium", "The right slide", "<p>The words <strong>the route</strong> go to the wrong slide. They must go to <strong>The route</strong>.</p>", deck(WALK, slide("Plan your evening", ln("the route", "s4", "See ")), ROUTE, slide("Thank you"), tools=SHOW, at=2), deck(WALK, slide("Plan your evening", ln("the route", "s3", "See ")), ROUTE, slide("Thank you")), "<p>Click in the link, then Link, and choose slide 3.</p>")],
    "remember": REM[1]})
C.append({
    "id": "link-to-a-file-notes", "lesson": "link-to-a-file", "title": "A link to a file",
    "intro": "<p>For a document, a spreadsheet or a website, choose <strong>Existing File or Web Page</strong>. PowerPoint stores only the name and the place of the file. If one of them changes, the link is broken.</p>",
    "terms": terms("External file", "Existing File or Web Page", "Broken link"),
    "steps": ["Save the presentation in the same folder as the file.", "Select the words.", "Choose <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Insert Link</strong>.", "Click <strong>Existing File or Web Page</strong> and choose the file.", "Click <strong>OK</strong> and test the link."],
    "powerpoint": FILE, "excel": TIP_FILE, "images": [img("why-a-link-breaks")],
    "example": {"title": "One good link, one broken link", "intro": "<p>Run the show from slide 2 and click both links. Read the messages.</p>", "deck": deck(BOATS, slide("Enter the race", ln("entry form", "f.entry-form.docx", "Fill in the "), ln("rules", "f.old-rules.pdf", "Read the ")), tools=SHOW, docs=DOCS, at=2),
                "explain": ["The entry form is in the folder, so its link works.", "There is no file old-rules.pdf, so this link is broken.", "Both links look the same on the slide."]},
    "mistakes": [{"wrong": "Giving the file a new name after making the link", "why": "The link still looks for the old name.", "right": "Rename first, then make the link"}],
    "practice": [
        task("Easy", "The form", "<p>Link the words <strong>entry form</strong> to the file <strong>entry-form.docx</strong>.</p>", deck(slide("Enter the race", "Fill in the entry form"), tools=SHOW, docs=DOCS), deck(slide("Enter the race", ln("entry form", "f.entry-form.docx", "Fill in the "))), "<p>Choose the file in the list.</p>"),
        task("Medium", "Repair it", "<p>The link on <strong>rules</strong> is broken. The file is called <strong>race-rules.pdf</strong> now.</p>", deck(BOATS, slide("Enter the race", ln("rules", "f.old-rules.pdf", "Read the ")), FOLD, tools=SHOW, docs=DOCS, at=2), deck(BOATS, slide("Enter the race", ln("rules", "f.race-rules.pdf", "Read the ")), FOLD), "<p>Edit the link and choose the new name.</p>")],
    "remember": REM[2]})
C.append({
    "id": "email-links", "lesson": "link-to-an-email-address", "title": "A link to an email address",
    "intro": "<p>This link starts a new email. Fill in the address and the subject. Both must be exact.</p>",
    "terms": terms("E-mail Address", "Subject"),
    "steps": ["Select the words.", "Choose <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Insert Link</strong>.", "Click <strong>E-mail Address</strong>.", "Type the address, and leave <strong>mailto:</strong> in front of it.", "Type the subject.", "Compare every letter with the task."],
    "powerpoint": MAIL, "excel": TIP_MAIL, "images": [img("a-link-to-an-email")],
    "example": {"title": "Who gets the email?", "intro": "<p>Click in the blue words, then <strong>Link</strong>. Look at both boxes. Then test the link in the slide show.</p>", "deck": deck(slide("Ask us", ln("Write to the garden team", "m.team%40beegarden.example!My%20question")), tools=SHOW),
                "explain": ["The address has one @.", "The subject saves people some typing.", "Nothing is sent until they click Send."]},
    "mistakes": [{"wrong": "Typing the address from memory", "why": "One wrong letter, and the email never arrives.", "right": "Copy it from the task"}],
    "practice": [
        task("Easy", "Ask the driver", "<p>Link <strong>Ask us</strong> to <strong>help@nightbus.example</strong>. No subject.</p>", deck(NIGHT, slide("Questions?", "Ask us at any time"), tools=SHOW, at=2), deck(NIGHT, slide("Questions?", ln("Ask us", "m.help%40nightbus.example", "", " at any time"))), "<p>Leave the subject empty.</p>"),
        task("Medium", "Add a subject", "<p>The address is right. Add the subject <strong>Lost bag</strong>.</p>", deck(slide("Lost something?", ln("Send us an email", "m.lost%40nightbus.example")), tools=SHOW), deck(slide("Lost something?", ln("Send us an email", "m.lost%40nightbus.example!Lost%20bag"))), "<p>Click in the link, then Link.</p>")],
    "remember": REM[3]})
C.append({
    "id": "objects-and-screentips", "lesson": "link-from-a-picture-or-shape", "title": "Pictures, shapes and ScreenTips",
    "intro": "<p>Select the picture or the edge of the shape, then add the link. A ScreenTip shows when the mouse rests on it, so people know where it goes.</p>",
    "terms": terms("ScreenTip"),
    "steps": ["Click the edge of the object. There must be no cursor in it.", "Choose <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Insert Link</strong>.", "Choose where the link goes.", "Click <strong>ScreenTip</strong> and type the words.", "Click <strong>OK</strong>, and then <strong>OK</strong> again."],
    "powerpoint": TIPBOX, "excel": TIP_SHAPE, "images": [img("a-screentip")],
    "example": {"title": "Rest the mouse on the sun", "intro": "<p>Run the show. Rest the mouse on the sun and wait. Then click it.</p>", "deck": deck(slide("Help the bees", "They need flowers", pics=[CAT(ln="s2~See%20the%20plants")]), PLANTS, tools=OBJ),
                "explain": ["The label See the plants shows.", "The click goes to slide 2.", "The small sign on the sun is only there while you edit."]},
    "mistakes": [{"wrong": "Adding the link while the cursor is in the words of the shape", "why": "Only the words get the link.", "right": "Click the edge, so that the whole shape is selected"}],
    "practice": [
        task("Easy", "A sunny link", "<p>Link the sun to the slide <strong>What to plant</strong>.</p>", deck(slide("Help the bees", "They need flowers", pics=[CAT()]), PLANTS, tools=OBJ), deck(slide("Help the bees", "They need flowers", pics=[CAT(ln="s2")]), PLANTS), "<p>Click the sun, then Link.</p>"),
        task("Medium", "Add the tip", "<p>The link is right. Give it the ScreenTip <strong>What to plant</strong>.</p>", deck(slide("Help the bees", "They need flowers", pics=[CAT(ln="s2")]), PLANTS, tools=OBJ), deck(slide("Help the bees", "They need flowers", pics=[CAT(ln="s2~What%20to%20plant")]), PLANTS), "<p>Open the box again with Link and fill in the ScreenTip.</p>")],
    "remember": REM[4]})
C.append({
    "id": "action-buttons-notes", "lesson": "action-buttons", "title": "Action buttons",
    "intro": "<p>There are two ways to a button:</p><ul><li>draw a ready-made one from <strong>Shapes</strong> &gt; <strong>Action Buttons</strong></li><li>draw any other shape, then choose <strong>Insert</strong> &gt; <strong>Action</strong></li></ul><p>In <strong>Action Settings</strong>, the list <strong>Hyperlink to</strong> says where it goes.</p>",
    "terms": terms("Action button", "Action Settings", "Hyperlink to"),
    "steps": ["Draw the shape that the task names.", "Type its size and put it in its place.", "Leave it selected and choose <strong>Insert</strong> &gt; <strong>Action</strong>.", "Choose <strong>Hyperlink to</strong>, then the slide.", "Click <strong>OK</strong> and test the button."],
    "powerpoint": BUTTON, "excel": TIP_NAMED, "images": [img("action-buttons-and-shapes")],
    "example": {"title": "What does it do?", "intro": "<p>Click the home button, then <strong>Action</strong>. Choose <strong>Last Slide</strong> and test it.</p>", "deck": deck(PARK, {**RULES, "pics": [shape("abhome", 1, 28, 14, 3, 3, ln="first")]}, LESSONS, tools=ACT, at=2),
                "explain": ["The house is only a drawing.", "The setting decides where the button goes.", "So choose a sign that fits."]},
    "mistakes": [{"wrong": "Choosing Next Slide because the named slide comes next today", "why": "When a slide moves, the button goes to another one.", "right": "Choose Slide\u2026 and the title"}],
    "practice": [
        task("Easy", "Back home", "<p>The star must go to the <strong>first slide</strong>.</p>", deck(PARK, {**RULES, "pics": [shape("star", 1, 28, 14, 4, 4)]}, tools=ACT, at=2), deck(PARK, {**RULES, "pics": [shape("star", 1, 28, 14, 4, 4, ln="first")]}), "<p>Click the star, then Action.</p>"),
        task("Medium", "By its title", "<p>The button must go to the slide <strong>Learn to skate</strong>, also when slides move.</p>", deck(PARK, {**RULES, "pics": [shape("abnext", 1, 28, 14, 3, 3, ln="next")]}, LESSONS, tools=ACT, at=2), deck(PARK, {**RULES, "pics": [shape("abnext", 1, 28, 14, 3, 3, ln="s3")]}, LESSONS), "<p>Choose Slide\u2026, then the title.</p>")],
    "remember": REM[5]})
C.append({
    "id": "test-and-repair", "lesson": "test-edit-and-remove-links", "title": "Test, edit and remove",
    "intro": "<p>Run the slide show and click every link once. Repair a wrong link with <strong>Edit Link</strong>. Take away a link that you do not need with <strong>Remove Link</strong>.</p>",
    "terms": terms("Test", "Edit Link", "Remove Link"),
    "steps": ["Start the slide show.", "Click the first link. Is it the right place?", "Go back and click the next one.", "Right-click a wrong link and choose <strong>Edit Link</strong>.", "Test the links that you changed again."],
    "powerpoint": EDIT, "excel": TIP_TEST, "images": [img("test-every-link")],
    "example": {"title": "Find the wrong one", "intro": "<p>Run the show from slide 2 and click both links. Then repair the wrong one.</p>", "deck": deck(PARK, slide("Find what you need", ln("park rules", "s3", "Read the "), ln("Book a lesson", "first")), RULES, LESSONS, tools=SHOW, at=2),
                "explain": ["Park rules goes to the right slide.", "Book a lesson goes back to the start.", "It should go to Learn to skate."]},
    "mistakes": [{"wrong": "Deleting the words to get rid of a link", "why": "The words are part of the task.", "right": "Use Remove Link: the words stay"}],
    "practice": [
        task("Easy", "No link, please", "<p>The word <strong>helmet</strong> needs no link. Remove it. The word stays.</p>", deck(PARK, slide("Park rules", ln("helmet", "first", "Wear a "), "One rider on the ramp"), tools=SHOW, at=2), deck(PARK, slide("Park rules", "Wear a helmet", "One rider on the ramp")), "<p>Click in the link, then Remove Link.</p>"),
        task("Medium", "One of two", "<p><strong>Book a lesson</strong> must go to <strong>Learn to skate</strong>. Leave the other link.</p>", deck(PARK, slide("Find what you need", ln("park rules", "s3", "Read the "), ln("Book a lesson", "s3")), RULES, LESSONS, tools=SHOW, at=2), deck(PARK, slide("Find what you need", ln("park rules", "s3", "Read the "), ln("Book a lesson", "s4")), RULES, LESSONS), "<p>Edit only the second link.</p>")],
    "remember": REM[6]})

(PC / "notes-6.json").write_text(json.dumps({
    "title": "Section 6 Notes: Links and Buttons",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 6: links to slides, files and email addresses, links on pictures and shapes, ScreenTips, action buttons, and testing links, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-6.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
