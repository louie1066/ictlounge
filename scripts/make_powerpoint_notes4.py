"""Builds content/powerpoint-course/notes-4.json (PowerPoint Basic, Section 4 notes). Run: python3 scripts/make_powerpoint_notes4.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section3 import f
from make_powerpoint_section4 import ALL, BACK, REM, RESET, T, THEME, VARIANT, dress


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


C = []
C.append({
    "id": "what-a-theme-is", "lesson": "what-a-theme-is", "title": "What a theme is",
    "intro": "<p>A theme is a ready-made look for your slides. It has three parts:</p><ul><li><strong>Fonts:</strong> one for titles and one for the rest.</li><li><strong>Colours:</strong> a set that looks good together.</li><li><strong>A background:</strong> the colour behind everything.</li></ul><p>You choose it once, and every slide changes.</p>",
    "terms": terms("Theme", "Theme fonts", "Theme colours"),
    "steps": ["Write your slides first, or choose the theme first. Both ways work.", "Choose a theme.", "Look at every slide. Do the titles still fit on one or two lines?", "Add new slides. They have the theme already."],
    "images": [img("one-theme-every-slide"), img("what-is-in-a-theme")],
    "example": {"title": "One talk in four looks", "intro": "<p>Choose each theme for this talk. Watch the title font as well as the colours.</p>",
                "deck": deck(first("Pizza Night", "By Luca"), slide("Choose your topping", "Mushrooms", "Olives", "Extra cheese"), tools=["theme"]),
                "explain": ["Each theme changes both slides.", "The words and the bullets stay where they are.", "Harbour uses Georgia for titles, and Meadow uses Verdana."]},
    "mistakes": [{"wrong": "Changing the colour of every title by hand", "why": "It takes a long time, and it is easy to miss one.", "right": "Choose a theme"},
                 {"wrong": "A theme first, and no time left for the words", "why": "A pretty slide with nothing to say does not help your audience.", "right": "Plan what you want to say, then choose the look"}],
    "practice": [
        task("Easy", "A blue talk", "<p>Give both slides the theme <strong>Harbour</strong>.</p>", deck(first("Our Boat", "By Freya"), slide("On board", "A red sail", "Two oars"), tools=["theme"]), dress("th:harbour", first("Our Boat", "By Freya"), slide("On board", "A red sail", "Two oars")),
             "<p>Click Themes, then Harbour. You do not have to select anything first.</p>"),
        task("Medium", "Two talks in one", "<p>These slides come from two different talks. Give them all the theme <strong>Meadow</strong>.</p>", deck(*dress("th:sunset", first("Pond Life", "By Aiko")), *dress("th:harbour v:3", slide("In the water", "Frogs", "Newts")), tools=["theme"]),
             dress("th:meadow", first("Pond Life", "By Aiko"), slide("In the water", "Frogs", "Newts")), "<p>The theme goes on every slide, whichever slide is open.</p>")],
    "remember": REM[1]})
C.append({
    "id": "choose-a-theme", "lesson": "choose-a-theme", "title": "Choose a theme",
    "intro": "<p>The themes are on the <strong>Design</strong> tab. Try a few before you decide.</p><p>A good theme suits what you talk about and the people who watch. If you are not sure, a plain one is always safe.</p>",
    "terms": terms("Design tab", "Office Theme"),
    "steps": ["Click the <strong>Design</strong> tab.", "Point at a theme and wait. Your slide shows how it will look.", "Click the theme that you want.", "Too much colour? Choose <strong>Office Theme</strong> to make the slides plain again."],
    "powerpoint": THEME, "images": [img("the-design-tab")],
    "example": {"title": "Which one suits the talk?", "intro": "<p>This talk helps new pupils on their first day. Try the themes. Which one looks friendly and is easy to read?</p>",
                "deck": deck(first("Welcome to Our School", "For new pupils"), slide("Your first morning", "Go to the main hall", "Find your class name", "Ask us anything"), tools=["theme"]),
                "explain": ["All four themes here are easy to read.", "Sunset looks warm and friendly. Harbour looks calm.", "Your own choice can be different. Think about the people who watch."]},
    "mistakes": [{"wrong": "Taking the first theme you see", "why": "It may not suit your talk.", "right": "Try three or four, then choose"}, {"wrong": "A party look for a serious talk", "why": "People may think that you are joking.", "right": "Calm colours for a serious topic"}],
    "practice": [
        task("Easy", "Plain again", "<p>Make these slides plain and white. Choose the theme <strong>Plain</strong>.</p>", deck(*dress("th:sunset v:4", first("Test Rules", "Please read"), slide("In the room", "Phones off", "No talking")), tools=["theme"]), [first("Test Rules", "Please read"), slide("In the room", "Phones off", "No talking")],
             "<p>In PowerPoint, the plain theme is called Office Theme.</p>"),
        task("Medium", "A theme and a title", "<p>Type the title <strong>Let's Go Camping</strong> on slide 1. Then choose the theme <strong>Meadow</strong>.</p>", deck(first("", "By the outdoor club"), slide("What to pack", "A tent", "A torch"), tools=["theme"]),
             dress("th:meadow", first("Let's Go Camping", "By the outdoor club"), slide("What to pack", "A tent", "A torch")), "<p>Green goes well with the outdoors.</p>")],
    "remember": REM[2]})
C.append({
    "id": "variants", "lesson": "variants", "title": "Variants, colours and fonts",
    "intro": "<p>A variant keeps the theme and changes its colours. Most themes have light ones and dark ones.</p><p>You can also give the theme other fonts. Then every title and every point changes together.</p>",
    "terms": terms("Variant"),
    "steps": ["Choose the theme first.", "Look at the <strong>Variants</strong> on the Design tab and click one.", "For other fonts, click the small arrow in Variants, then <strong>Fonts</strong>.", "Look at every slide. Is all the text still easy to read?"],
    "powerpoint": {**VARIANT, "note": "For other fonts or colours, click the small arrow in Variants, then <strong>Fonts</strong> or <strong>Colors</strong>. " + VARIANT["note"]}, "images": [img("theme-variants"), img("light-or-dark-slides")],
    "example": {"title": "From light to dark", "intro": "<p>Choose variant 3, then variant 4. Look at the colour of the title and of the points.</p>",
                "deck": deck(*dress("th:sunset", first("Shadow Puppets", "By Leila"), slide("You need", "A lamp", "A white sheet", "Your hands")), tools=["variant", "fonts"]),
                "explain": ["When the background gets dark, the text gets light by itself.", "The edge at the top shows that it is still the theme Sunset.", "This talk will be in a dark room, so a dark variant is a good choice."]},
    "mistakes": [{"wrong": "Changing the font on every slide by hand", "why": "You need many clicks, and new slides still have the old font.", "right": "Change the theme fonts once"}, {"wrong": "Choosing a variant and not checking the slides", "why": "Text that you coloured by hand does not change, so it can disappear.", "right": "Look at every slide after the change"}],
    "practice": [
        task("Easy", "Make it dark", "<p>Choose variant <strong>4</strong> of the theme Harbour.</p>", deck(*dress("th:harbour", first("Deep Sea", "By Marco"), slide("Down there", "No light", "Strange fish")), tools=["variant"]), dress("th:harbour v:4", first("Deep Sea", "By Marco"), slide("Down there", "No light", "Strange fish")),
             "<p>The theme stays the same. Only its colours change.</p>"),
        task("Medium", "Colours and fonts", "<p>Choose variant <strong>2</strong> of this theme. Then change the theme fonts to <strong>Verdana and Calibri</strong>.</p>", deck(*dress("th:sunset", first("Spice Market", "By Amira"), slide("What you smell", "Cumin", "Ginger")), tools=["variant", "fonts"]),
             dress("th:sunset v:2 fo:verdana", first("Spice Market", "By Amira"), slide("What you smell", "Cumin", "Ginger")), "<p>Both slides changed, because theme fonts are for the whole talk.</p>")],
    "remember": REM[3]})
C.append({
    "id": "backgrounds-that-keep-text-clear", "lesson": "backgrounds-that-keep-text-clear", "title": "Backgrounds that keep text clear",
    "intro": "<p>You can change the background of one slide, or of all the slides.</p><p>The words must stay easy to read. One plain colour is the safest choice. A photo behind the text is the hardest one.</p>",
    "terms": terms("Background", "Solid fill", "Apply to All", "Transparency"),
    "steps": ["Click <strong>Format Background</strong> on the Design tab.", "Choose <strong>Solid fill</strong> and a colour. Only the open slide changes.", "Click <strong>Apply to All</strong> if every slide should have it.", "Check the text: dark on light, or light on dark."],
    "powerpoint": {**BACK, "note": BACK["note"] + " " + ALL["note"]}, "images": [img("apply-to-all"), img("text-on-a-background"), img("background-picture-transparency")],
    "example": {"title": "Good and bad backgrounds", "intro": "<p>Look at the three slides. Which one is hard to read? Give it a better background.</p>",
                "deck": deck(*dress("bg:paleblue", slide("Pale blue", "Dark text is clear")), *dress("bg:purple", slide("Purple", "Dark text is hard to see")), *dress("bg:darkblue", {**slide("", f("Light text is clear", "c:white")), "title": f("Dark blue", "c:white")}), tools=["back"]),
                "explain": ["Slide 1 has dark text on a light colour.", "Slide 2 has dark text on a dark colour, so the contrast is weak.", "Slide 3 is dark too, but its text is white."]},
    "mistakes": [{"wrong": "Bright red or bright yellow behind the text", "why": "The colour is so strong that people look at it and not at your words.", "right": "A pale colour or a dark, calm one"}, {"wrong": "A photo behind a list", "why": "Some words are on a light part and some on a dark part.", "right": "Put the photo beside the text"}],
    "practice": [
        task("Easy", "One soft colour", "<p>Give this slide the background <strong>Pale Yellow</strong>.</p>", deck(slide("Bake with us", "Every Thursday", "Bring an apron"), tools=["back"]), dress("bg:paleyellow", slide("Bake with us", "Every Thursday", "Bring an apron")), "<p>The text is dark and the background is light, so the contrast is strong.</p>"),
        task("Medium", "Dark, but clear", "<p>Give this slide the background <strong>Dark Green</strong>. Then make the title and both points <strong>White</strong>.</p>", deck(slide("Owl walk", "Meet at nine", "Bring a red torch"), tools=["back", "colour"]),
             dress("bg:darkgreen", {**slide("", f("Meet at nine", "c:white"), f("Bring a red torch", "c:white")), "title": f("Owl walk", "c:white")}), "<p>The text does not change by itself. Press Ctrl + A in each box before you choose White.</p>")],
    "remember": REM[4]})
C.append({
    "id": "the-same-look-on-every-slide", "lesson": "the-same-look-on-every-slide", "title": "The same look on every slide",
    "intro": "<p>When every slide has the same look, people know that they are still in the same talk. They can think about your ideas.</p><p>What you change by hand does not follow the theme. If a slide has too many changes, click <strong>Reset</strong>.</p>",
    "terms": terms("Consistent", "Standard colours", "Reset"),
    "steps": ["Choose one theme for the whole talk.", "Look at the thumbnails. Does one slide look different?", "Open that slide and click <strong>Reset</strong> on the Home tab.", "Is the background still different? Click <strong>Format Background</strong>, then <strong>Reset Background</strong>.", "Need a colour? Take one from <strong>Theme Colors</strong>, so that it changes with the theme."],
    "powerpoint": RESET, "images": [img("one-talk-one-look"), img("theme-and-standard-colours"), img("reset-a-slide")],
    "example": {"title": "Before and after Reset", "intro": "<p>Both slides had the same words and the same theme at the start. Then somebody changed slide 2 by hand. Open it and click Reset.</p>",
                "deck": deck(*dress("th:harbour v:2", slide("Lost and found", "One blue scarf", "Two gloves"), {"layout": "content", "title": f("Lost and found", "f:impact s:36 c:red"), "body": [f("One blue scarf", "f:comic s:40"), f("Two gloves", "s:18 c:purple", "al:center")]}), tools=["reset"]),
                "explain": ["After Reset, slide 2 looks just like slide 1.", "The words are the same as before.", "Reset did not change the theme or the background."]},
    "mistakes": [{"wrong": "A new theme for every part of the talk", "why": "It looks like several talks in one file.", "right": "One theme, and clear titles for each part"}, {"wrong": "Fixing a messy slide piece by piece", "why": "You can easily miss a word that still has an old size or colour.", "right": "Click Reset"}],
    "practice": [
        task("Easy", "Click once", "<p>This slide has colours and sizes of its own. Clean it up with <strong>one</strong> click.</p>", deck(*dress("th:meadow", {"layout": "content", "title": f("Snack bar", "s:60 c:purple"), "body": [f("Fruit salad", "c:red"), f("Cheese rolls", "s:16")]}), tools=["reset"]), dress("th:meadow", slide("Snack bar", "Fruit salad", "Cheese rolls")), "<p>The button is Reset.</p>"),
        task("Medium", "Two kinds of reset", "<p>Slide 1 has text that was changed by hand. Slide 2 has a background of its own. Make both slides look like the theme again.</p>",
             deck(*dress("th:harbour", {"layout": "title", "title": f("Our Band", "f:comic c:orange"), "subtitle": f("By Theo", "s:44")}), *dress("th:harbour bg:grey", slide("Who plays what", "Zara: drums", "Theo: guitar")), tools=["reset", "back"]),
             dress("th:harbour", first("Our Band", "By Theo"), slide("Who plays what", "Zara: drums", "Theo: guitar")), "<p>Slide 1 needs Reset. Slide 2 needs Format Background, then Reset Background.</p>")],
    "remember": REM[5]})

(PC / "notes-4.json").write_text(json.dumps({
    "title": "Section 4 Notes: Themes and Backgrounds",
    "summary": "Detailed notes for PowerPoint Basic Section 4: what a theme is, choosing a theme, variants, theme fonts, backgrounds that keep text clear, and the same look on every slide, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-4.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
