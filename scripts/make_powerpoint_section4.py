"""Builds content/powerpoint-course/section-4.json (PowerPoint Basic, Section 4 Themes and Backgrounds). Run: python3 scripts/make_powerpoint_section4.py
Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes4.py. Practice files: scripts/make_powerpoint_practice.py 4.

Checked on 23 Dec 2026 against Microsoft support: Add color and design to your slides with Themes (Design > Themes; Variants; its More arrow has Colors, Fonts, Effects
and Background Styles; no variants with an older or custom theme), Understand the difference between PowerPoint templates and themes (point at a theme for a preview),
Remove or change the current theme (you cannot remove a theme; Office Theme is the plain one), Change the background of slides (Format Background, Solid fill, one slide
until you click Apply to All), Add a background picture to slides (Picture or texture fill, Transparency), Change or remove a theme in Office for Mac (formatting by hand
overrides the theme). Not from a Microsoft page: what Reset does, and that standard colours stay the same (both are in the list of checks for Mark).
The themes of the practice slides are our own (THEMES in js/powerpoint-course.js), so the lessons say that PowerPoint has other names."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import txt
from make_powerpoint_section3 import COLOUR, f, sol

# Key word cards and Remember boxes, as Mark approved them (23 Dec 2026)
T = {
    "Theme": "A ready-made set of colours, fonts and backgrounds for all your slides.",
    "Theme fonts": "The two fonts a theme uses: one for titles and one for the rest of the text.",
    "Theme colours": "A set of colours in a theme that look good together.",
    "Design tab": "The part of the ribbon where you choose a theme and change the background.",
    "Office Theme": "The plain white theme that a new presentation starts with.",
    "Variant": "Another version of the same theme, with different colours.",
    "Background": "The colour or picture behind everything on a slide.",
    "Solid fill": "One plain colour that covers the whole background.",
    "Apply to All": "A button that gives every slide the same background.",
    "Transparency": "How see-through something is. A background picture with more transparency looks paler.",
    "Consistent": "The same all the way through. Consistent slides have matching fonts, colours and backgrounds.",
    "Standard colours": "Colours that stay the same when you change the theme.",
    "Reset": "A button that gives the text boxes on a slide their usual place, size and look again.",
}
REM = {
    1: ["A theme changes the look of every slide at once.", "It does not change your words."],
    2: ["Choose the theme on the Design tab.", "Pick a theme that suits your topic and your audience."],
    3: ["Choose the theme first, then the variant.", "Look at every slide after you change the colours or fonts."],
    4: ["Use a plain background behind text.", "When you make the background dark, check that the text is light."],
    5: ["Use one theme for the whole talk.", "Let the theme choose the fonts and colours. Change them by hand only when you have a good reason."],
}

# "In PowerPoint" boxes
THEME = {"path": "Design > Themes", "note": "Click the small arrow beside the pictures to see more themes. Point at a theme and wait: your slide shows how it will look. PowerPoint's themes have other names, such as Feather and Slice."}
OFFICE = {"path": "Design > Themes > Office Theme", "note": "You cannot take a theme away. Office Theme gives you plain white slides again."}
VARIANT = {"path": "Design > Variants", "note": "Do you see no variants? Then the file has an older theme, or a theme that somebody made. Choose one of PowerPoint's own themes first."}
PARTS = {"path": "Design > Variants > More (the small arrow) > Fonts", "note": "In the same menu, <strong>Colors</strong> has more sets of colours."}
BACK = {"path": "Design > Format Background > Solid fill", "note": "A list opens on the right side of the window. Click <strong>Color</strong> to choose a colour."}
ALL = {"path": "Design > Format Background > Apply to All", "note": "The button is at the bottom of the Format Background list. Do you want the old background back on one slide? Click <strong>Reset Background</strong>."}
PICTURE = {"path": "Design > Format Background > Picture or texture fill", "note": "Click <strong>Insert</strong> and choose a picture. Then drag the <strong>Transparency</strong> slider to the right until the text is easy to read."}
SETS = {"path": "Home > Font Color (the arrow beside the letter A)", "note": "The colours under <strong>Theme Colors</strong> change with the theme. The colours under <strong>Standard Colors</strong> do not."}
RESET = {"path": "Home > Reset", "note": "The button is near New Slide and Layout. Reset works on the slide that is open. It keeps your words."}


def term(word):
    return {"word": word, "say": T[word]}


def dress(skin, *slides):   # slides with a theme or a background: "th:harbour v:3 bg:red" (see js/powerpoint-course.js)
    return [{**s, "skin": skin} for s in slides]


def theme(label, fail="{got}.", **kw):
    return chk("theme", label, fail, **kw)


CONTRAST = chk("contrast", "All the text is easy to read", "Some text is hard to read: {got}.", min=4.5)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    ZOO = [first("Our Zoo Visit", "By Class 7"), slide("The lions", "They sleep most of the day", "They eat meat"), slide("The owls", "They hunt at night", "They fly without a sound")]
    out.append({
        "id": "what-a-theme-is", "title": "What a Theme Is",
        "summary": "Change the look of a whole talk with one click, and find out what a theme is made of.",
        "steps": [
            {"type": "learn", "title": "One click, a new look",
             "html": "<p>Black words on white slides are clear, but they look plain. You could change the colour and font of every title, one by one. That takes a long time.</p>"
                     "<p>A <strong>theme</strong> does the job for you, on all the slides at once.</p><!--term-->"
                     "<p>Try it: click <strong>Themes</strong> and choose <strong>Harbour</strong>. Look at the small pictures of the slides too. Then try the other themes.</p>",
             "terms": [term("Theme")], "image": img("one-theme-every-slide"), "deck": deck(*ZOO, tools=["theme"]),
             "after": "<p>Did you see it? All three slides changed, but the words are still the same.</p>",
             "cheat": [{"code": "Theme", "say": "Changes the look of all your slides at once"}]},
            {"type": "quiz", "ask": "What does a theme change?",
             "options": ["The look of all your slides", "The words on your slides", "The order of your slides", "The name of your file"],
             "answer": 0, "explain": "A theme is only about the look: colours, fonts and backgrounds."},
            {"type": "learn", "title": "What is in a theme?",
             "html": "<p>A theme brings three things: fonts, colours and a background. Somebody chose them so that they look good together.</p><!--term--><!--term-->"
                     "<p>Try it: click in the title and look at the font button. Then click in a point. This theme has <strong>Georgia</strong> for titles and <strong>Arial</strong> for the rest.</p>",
             "terms": [term("Theme fonts"), term("Theme colours")], "image": img("what-is-in-a-theme"), "deck": deck(*dress("th:harbour", *ZOO), at=2, tools=["theme", "font"]),
             "after": "<p>Choose the theme <strong>Meadow</strong> and look at the font button again. New theme, new fonts.</p>",
             "cheat": [{"code": "Theme fonts", "say": "One font for titles and one for the rest"}, {"code": "Theme colours", "say": "Colours that look good together"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You choose the theme Meadow for this talk. What happens to the words on slide 2?",
             "deck": deck(first("Bread", "By Ivo"), slide("What you need", "Flour", "Water", "Salt")),
             "options": ["They stay, but they look different", "They are deleted", "They move to slide 1", "They change to words about a meadow"],
             "answer": 0, "explain": "A theme changes fonts and colours. It never changes what you wrote."},
            {"type": "fill", "ask": "Complete the sentences about themes.",
             "code": ["A theme changes the [[look]] of", "[[every]] slide.", "It does not change your words."],
             "extra": ["order", "one"],
             "explain": "One theme is for the whole talk, so you do not have to change the slides one by one."},
            {"type": "code", "title": "Find the mistake: one slide does not belong",
             "html": "<p>Two slides in this talk have the theme Harbour. One slide came from another talk, and it still has its old look.</p><p>Give <strong>every</strong> slide the theme <strong>Harbour</strong>.</p>",
             "deck": deck(*dress("th:harbour", first("Our River", "By Lena")), *dress("th:sunset v:4", slide("Fish in the river", "Trout", "Eels")), *dress("th:harbour", slide("Keep it clean", "Take your bottles home")), tools=["theme"]),
             "hint": "Click Themes and choose Harbour. It does not matter which slide is open.",
             "checks": [theme("Every slide has the theme Harbour", "{got}. It should be Harbour, like the others.", is_="harbour")],
             "solution": sol([first("Our River", "By Lena"), slide("Fish in the river", "Trout", "Eels"), slide("Keep it clean", "Take your bottles home")], "[Theme: Harbour]")},
            {"type": "code", "title": "Your turn: dress up a talk",
             "html": "<p>Give this plain talk a new look.</p><ol><li>Choose the theme <strong>Sunset</strong>.</li><li>Add one more slide at the <strong>end</strong>. Its title is <strong>See you there</strong></li></ol><p>Look at the new slide. It has the theme already.</p>",
             "deck": deck(first("Beach Party", "By the music club"), slide("When and where", "Saturday at six", "By the pier"), tools=["theme", "new"]),
             "hint": "Click the last thumbnail before you click New Slide. Then type the title.",
             "checks": [theme("Every slide has the theme Sunset", "{got}. It should be Sunset.", is_="sunset"), chk("slides", "There are three slides", "There should be three slides. There are {got}.", is_=3), txt(3, "title", "See you there")],
             "solution": sol([first("Beach Party", "By the music club"), slide("When and where", "Saturday at six", "By the pier"), slide("See you there")], "[Theme: Sunset]")},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "choose-a-theme", "title": "Choose a Theme",
        "summary": "Find the Design tab, try some themes, and choose one that suits your talk.",
        "steps": [
            {"type": "learn", "title": "The Design tab",
             "html": "<p>In PowerPoint, the buttons for the look of your slides are together on one tab.</p><!--term-->"
                     "<p>You see small pictures of the themes there. You do not have to choose the first one. Try a few and look at your slides each time.</p>"
                     "<p>Try it: our practice slides have four themes. Which one do you like best for this talk?</p>",
             "terms": [term("Design tab")], "image": img("the-design-tab"), "deck": deck(first("Stars and Planets", "By Noor"), slide("Look up tonight", "Find a dark place", "Wait ten minutes", "Use a star map"), tools=["theme"]),
             "powerpoint": THEME, "cheat": [{"code": "Design > Themes", "say": "Shows the themes"}]},
            {"type": "quiz", "ask": "Where do you find the themes in PowerPoint?",
             "options": ["On the Design tab", "On the Slide Show tab", "In the notes pane", "On the Review tab"],
             "answer": 0, "explain": "The Design tab has themes, variants and Format Background."},
            {"type": "learn", "title": "Back to plain slides",
             "html": "<p>Every presentation has a theme, even a white one. In a new presentation it is the <strong>Office Theme</strong>.</p><!--term-->"
                     "<p>Is your talk too colourful? You cannot take a theme away, but you can choose the plain one again. On our practice slides it is called <strong>Plain</strong>.</p>"
                     "<p>Try it: choose <strong>Plain</strong> for this talk.</p>",
             "terms": [term("Office Theme")], "deck": deck(*dress("th:sunset v:3", first("Moving House", "By Tariq"), slide("Boxes to pack", "Books", "Plates", "Toys")), tools=["theme"]),
             "powerpoint": OFFICE, "cheat": [{"code": "Office Theme", "say": "Makes the slides plain and white again"}]},
            {"type": "learn", "title": "Does it suit the talk?",
             "html": "<p>A theme says something before you speak. Ask two questions:</p>"
                     "<ul><li><strong>What is it about?</strong> Blue goes well with the sea. Green goes well with plants.</li><li><strong>Who will watch?</strong> Bright colours are fun for a party. For a talk about safety, a calm look is better.</li></ul>"
                     "<p>Try it: this talk is for visitors to a hospital. Choose a calm theme.</p>",
             "deck": deck(*dress("th:sunset v:3", first("Visiting the Ward", "Information for families"), slide("Please remember", "Wash your hands", "Speak quietly")), tools=["theme"]),
             "after": "<p>There is no single right answer. Plain, Harbour and Meadow are all calm here.</p>", "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 1 is open and you choose the theme Harbour. Which slides change?",
             "deck": deck(first("Chess Club", "By Anton"), slide("When we meet", "Tuesday at four"), slide("What to bring", "Only yourself")),
             "options": ["All three slides", "Only slide 1", "Only slides 2 and 3", "None, because no text is selected"],
             "answer": 0, "explain": "A theme is for the whole presentation. You do not need to select anything first."},
            {"type": "fill", "ask": "Complete the sentences about choosing a theme.",
             "code": ["Themes are on the [[Design]] tab.", "Think about your topic and", "your [[audience]]."],
             "extra": ["Insert", "printer"],
             "explain": "Your audience is the people who watch. A theme that is right for a party may be wrong for a talk about safety."},
            {"type": "code", "title": "Find the mistake: an orange sea",
             "html": "<p>This talk is about a quiet walk by the sea. Its theme is dark and orange, so the slides do not suit the topic.</p><p>Choose the <strong>blue</strong> theme for it: <strong>Harbour</strong>.</p>",
             "deck": deck(*dress("th:sunset v:4", first("A Walk by the Sea", "By Greta"), slide("What you will hear", "Waves", "Gulls", "The wind")), tools=["theme"]),
             "hint": "Click Themes. The names are under the pictures.",
             "checks": [theme("Every slide has the theme Harbour", "{got}. It should be Harbour.", is_="harbour")],
             "solution": sol([first("A Walk by the Sea", "By Greta"), slide("What you will hear", "Waves", "Gulls", "The wind")], "[Theme: Harbour]")},
            {"type": "code", "title": "Your turn: a green talk",
             "html": "<p>Get this talk about plants ready.</p><ol><li>Choose the theme <strong>Meadow</strong>.</li><li>Type the title of slide 1: <strong>Plants in Our Class</strong></li><li>Add a third point to slide 2: <strong>Turn the pot once a week</strong></li></ol>",
             "deck": deck(first("", "By Class 6"), slide("How to look after them", "Give them light", "Water them on Mondays"), tools=["theme"]),
             "hint": "You can type first and choose the theme later, or the other way round.",
             "checks": [theme("Every slide has the theme Meadow", "{got}. It should be Meadow.", is_="meadow"), txt(1, "title", "Plants in Our Class"),
                        chk("text", "Slide 2 has the third point", "The third point should be: Turn the pot once a week. It is {got}.", slide=2, box="body", line=3, is_="Turn the pot once a week")],
             "solution": sol([first("Plants in Our Class", "By Class 6"), slide("How to look after them", "Give them light", "Water them on Mondays", "Turn the pot once a week")], "[Theme: Meadow]")},
        ]})

    # ---------- Lesson 3 ----------
    TEA = [first("A Cup of Tea", "By Mei"), slide("Three kinds", "Green tea", "Black tea", "Mint tea")]
    out.append({
        "id": "variants", "title": "Variants: Change the Colours and Fonts",
        "summary": "Keep the theme you like, but choose other colours and other fonts for it.",
        "steps": [
            {"type": "learn", "title": "The same theme in other colours",
             "html": "<p>You like a theme, but not its colours? Look at its <strong>variants</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Variants</strong> and choose number <strong>3</strong>. Then try the other three. The blue edge and the fonts stay, so it is still the same theme.</p>",
             "terms": [term("Variant")], "image": img("theme-variants"), "deck": deck(*dress("th:harbour", *TEA), tools=["theme", "variant"]),
             "after": "<p>Look at the title when the slide gets dark. The title and the points become light by themselves. The theme takes care of that.</p>",
             "powerpoint": VARIANT, "cheat": [{"code": "Design > Variants", "say": "Shows other colours for the same theme"}]},
            {"type": "quiz", "ask": "What is a variant?",
             "options": ["The same theme with other colours", "A slide with two boxes", "A copy of your file", "A new kind of bullet point"],
             "answer": 0, "explain": "Each theme has a few variants. They belong together, so the fonts stay the same."},
            {"type": "learn", "title": "Light or dark?",
             "html": "<p>Some variants are light and some are dark. Which one is better? Think about the <strong>room</strong>.</p>"
                     "<p>In a bright room, light slides are often easier to see. In a dark hall, a big white slide can shine in people's eyes, so a dark variant is more pleasant.</p>"
                     "<p>Try it: choose a variant for a bright classroom. Then choose one for a dark hall.</p>",
             "image": img("light-or-dark-slides"), "deck": deck(*dress("th:meadow", *TEA), tools=["variant"]),
             "after": "<p>If you can, try your slides in the real room before the talk.</p>", "cheat": [{"code": "Bright room", "say": "Light slides are often easier to see"}, {"code": "Dark room", "say": "Dark slides do not shine in people's eyes"}]},
            {"type": "learn", "title": "Other fonts for every slide",
             "html": "<p>You can change the fonts of a theme too. Then <strong>all</strong> the titles and points change together.</p>"
                     "<p>Try it: click <strong>Fonts</strong> and choose <strong>Arial</strong>. Look at both slides. Then choose <strong>Impact and Arial</strong>.</p>",
             "deck": deck(*dress("th:harbour v:2", *TEA), tools=["variant", "fonts"]),
             "after": "<p>This is much faster than changing the font on each slide. New slides will have the same fonts too.</p>",
             "powerpoint": PARTS, "cheat": [{"code": "Design > Variants > Fonts", "say": "Changes the fonts on every slide"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "This talk has the theme Harbour. You choose variant 4, which is navy. What changes?",
             "deck": deck(*dress("th:harbour", slide("Our boat trip", "Bring a hat", "Bring some lunch"))),
             "options": ["The colours", "The theme and the fonts", "The words", "The number of slides"],
             "answer": 0, "explain": "The slide gets a dark blue background and light text. The theme is still Harbour, with the same fonts."},
            {"type": "fill", "ask": "Complete the sentences about variants.",
             "code": ["Choose the [[theme]] first.", "Then choose the [[variant]]."],
             "extra": ["title", "layout"],
             "explain": "The variants belong to the theme, so a new theme brings new variants."},
            {"type": "code", "title": "Find the mistake: a title that disappeared",
             "html": "<p>Somebody chose the dark variant of Harbour for this talk. Now nobody can read the title of <strong>slide 2</strong>. Its colour was changed by hand to Dark Blue, so the theme cannot make it light.</p>"
                     "<p>Give that title a colour that people can read. <strong>Automatic</strong> lets the theme choose. Keep the variant.</p>",
             "deck": deck(*dress("th:harbour v:4", first("Night Animals", "By Pavel"), {**slide("", "Bats", "Hedgehogs", "Foxes"), "title": f("Who is awake?", "c:darkblue")}), at=2, tools=["variant", "colour"]),
             "hint": "Click in the title and press Ctrl + A. Then click the button with the A and choose Automatic.",
             "checks": [CONTRAST, theme("The slides still have the navy variant of Harbour", "{got}. Keep the theme Harbour with variant 4.", is_="harbour", variant=4)],
             "solution": sol([first("Night Animals", "By Pavel"), slide("Who is awake?", "Bats", "Hedgehogs", "Foxes")], "[Format slide 2, title: Automatic]")},
            {"type": "code", "title": "Your turn: a talk for a dark hall",
             "html": "<p>This talk will be in a dark hall.</p><ol><li>Choose the theme <strong>Meadow</strong>.</li><li>Choose variant <strong>3</strong> (green).</li><li>Change the theme fonts to <strong>Arial</strong>.</li></ol>",
             "deck": deck(first("Trees of Our Town", "By the nature club"), slide("Look for these", "Oak", "Birch", "Plane tree"), slide("How you can help", "Water young trees", "Do not break branches"), tools=["theme", "variant", "fonts"]),
             "hint": "Do the steps in this order. When you choose a new theme, it brings its own fonts and starts with variant 1.",
             "checks": [theme("Every slide has the theme Meadow", "{got}. It should be Meadow.", is_="meadow"), theme("Every slide has variant 3", "{got}. It should be variant 3.", variant=3), theme("The theme fonts are Arial", "{got}. It should be Arial.", fonts="arial")],
             "solution": sol([first("Trees of Our Town", "By the nature club"), slide("Look for these", "Oak", "Birch", "Plane tree"), slide("How you can help", "Water young trees", "Do not break branches")], "[Theme: Meadow, variant 3]", "[Fonts: Arial]")},
        ]})

    # ---------- Lesson 4 ----------
    BAKE = [first("Cake Sale", "By Class 9"), slide("What we sell", "Lemon cake", "Oat biscuits"), slide("Where the money goes", "New books", "A new football")]
    out.append({
        "id": "backgrounds-that-keep-text-clear", "title": "Backgrounds That Keep Text Clear",
        "summary": "Put a colour behind your text, on one slide or on all of them, and keep the words easy to read.",
        "steps": [
            {"type": "learn", "title": "A colour behind the text",
             "html": "<p>The theme gives every slide a <strong>background</strong>. You can also choose one yourself.</p><!--term-->"
                     "<p>The best background for text is a <strong>solid fill</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Format Background</strong> and choose <strong>Pale Yellow</strong>. Look at the thumbnails. Which slides changed?</p>",
             "terms": [term("Background"), term("Solid fill")], "deck": deck(*BAKE, at=2, tools=["back"]),
             "after": "<p>Only the slide that is open changed.</p>",
             "powerpoint": BACK, "cheat": [{"code": "Design > Format Background", "say": "Puts a colour or a picture behind the text"}, {"code": "Solid fill", "say": "One plain colour"}]},
            {"type": "learn", "title": "One slide, or all of them",
             "html": "<p>Do you want the same colour everywhere? You do not have to do it slide by slide.</p><!--term-->"
                     "<p>Try it: click <strong>Format Background</strong> and choose <strong>Pale Blue</strong>. Then click <strong>Apply to All</strong>. Now go to slide 3 and click <strong>Reset Background</strong>: that slide has the background of its theme again.</p>",
             "terms": [term("Apply to All")], "image": img("apply-to-all"), "deck": deck(*BAKE, tools=["back"]),
             "powerpoint": ALL, "cheat": [{"code": "Apply to All", "say": "Gives every slide this background"}, {"code": "Reset Background", "say": "Brings back the background of the theme"}]},
            {"type": "quiz", "ask": "You choose a new background colour. You do not click Apply to All. What changes?",
             "options": ["Only the slide that is open", "Every slide", "Only the title", "Nothing, until you save"],
             "answer": 0, "explain": "A background is for one slide until you click Apply to All."},
            {"type": "learn", "title": "Can people still read it?",
             "html": "<p>A new background does <strong>not</strong> change the colour of your text. Dark words on a dark background are hard to see.</p>"
                     "<p>Try it: choose the background <strong>Dark Blue</strong>. The words almost disappear. Now select the title and make it <strong>White</strong>. Do the same with the points.</p>",
             "image": img("text-on-a-background"), "deck": deck(slide("Quiz night", "Friday at seven", "Teams of four"), tools=["back", "colour"]),
             "after": "<p>That was a lot of work for one slide. For a whole talk, a dark <strong>variant</strong> is easier, because the text becomes light by itself.</p>",
             "powerpoint": COLOUR, "cheat": [{"code": "Dark background", "say": "Needs light text"}, {"code": "Light background", "say": "Needs dark text"}], "remember": REM[4]},
            {"type": "learn", "title": "A picture as the background",
             "html": "<p>PowerPoint can put a photo behind your text. Be careful: a photo has light parts and dark parts, so some words are always hard to read.</p>"
                     "<p>You can make the photo paler with <strong>transparency</strong>.</p><!--term--><p>The practice slides here have only plain colours. You can try a picture in PowerPoint. You will learn more about pictures in Section 5.</p>",
             "terms": [term("Transparency")], "image": img("background-picture-transparency"),
             "after": "<p>Still not sure? Leave the picture out, or put it <strong>beside</strong> the text and not behind it.</p>",
             "powerpoint": PICTURE, "cheat": [{"code": "Transparency", "say": "Makes a background picture paler"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The text on this slide is black. You choose the background Dark Green. What happens?",
             "deck": deck(slide("Our camp", "Tents in the forest", "A fire in the evening")),
             "options": ["The text is hard to read", "The text turns white by itself", "The text is bigger", "The text moves to another slide"],
             "answer": 0, "explain": "The background changes and the text does not. Black on dark green has weak contrast, so you have to make the text light."},
            {"type": "fill", "ask": "Complete the sentences about backgrounds.",
             "code": ["[[Apply to All]] gives every", "slide this background.", "A dark one needs [[light]] text."],
             "extra": ["New Slide", "black"],
             "explain": "Without Apply to All, only one slide changes. Light text on a dark background has strong contrast."},
            {"type": "code", "title": "Find the mistake: words in the dark",
             "html": "<p>Slide 2 has a dark red background. Its text is still dark, so nobody can read it.</p><p>Keep the background. Make the <strong>title</strong> and <strong>both points</strong> of slide 2 <strong>White</strong>.</p>",
             "deck": deck(first("Fire Safety", "By Mr Okoro"), *dress("bg:darkred", slide("If you hear the bell", "Leave the building", "Meet at the gate")), at=2, tools=["back", "colour"]),
             "hint": "Click in the title, press Ctrl + A and choose White. Then do the same in the box with the points.",
             "checks": [chk("format", "The title of slide 2 is White", "All of the title should be White. Some of it is {got}.", slide=2, box="title", colour="White"),
                        chk("format", "Both points on slide 2 are White", "Both points should be White. Some of the text is {got}.", slide=2, box="body", colour="White"),
                        chk("background", "The background of slide 2 is still Dark Red", "{got}. Keep the colour Dark Red.", slide=2, is_="darkred"), CONTRAST],
             "solution": sol([first("Fire Safety", "By Mr Okoro"), slide("If you hear the bell", "Leave the building", "Meet at the gate")], "[Format slide 2, title: White]", "[Format slide 2, text: White]")},
            {"type": "code", "title": "Your turn: the same colour everywhere",
             "html": "<p>Give <strong>all three</strong> slides the background <strong>Pale Green</strong>. Slide 3 has a red background now, and it is hard to look at.</p>",
             "deck": deck(first("Our Vegetable Box", "By Dina"), slide("This week", "Carrots", "Leeks", "Spinach"), *dress("bg:red", slide("How to order", "Send us a message", "Collect it on Friday")), tools=["back"]),
             "hint": "Click Format Background, choose Pale Green, then click Apply to All.",
             "checks": [chk("background", "Every slide has the background Pale Green", "{got}. It should be Pale Green.", is_="palegreen"), CONTRAST],
             "solution": sol([first("Our Vegetable Box", "By Dina"), slide("This week", "Carrots", "Leeks", "Spinach"), slide("How to order", "Send us a message", "Collect it on Friday")], "[Background of all slides: Pale Green]")},
        ]})

    # ---------- Lesson 5 ----------
    def messy(title, *body):   # a slide with fonts and colours of its own. body: (words, look, line)
        return {"layout": "content", "title": title, "body": [f(*b) for b in body]}

    CHOIR = messy(f("Our choir", "f:comic s:54 c:purple", "al:center"), ("We sing on Mondays", "f:times s:20 c:green"), ("Come along", "b s:40 c:red", "al:right"))
    out.append({
        "id": "the-same-look-on-every-slide", "title": "The Same Look on Every Slide",
        "summary": "Keep one look for the whole talk, and clean up a slide that has too many fonts and colours.",
        "steps": [
            {"type": "learn", "title": "One talk, one look",
             "html": "<p>Each slide here looks fine alone. Together they look like three different talks, and your audience wonders if a new topic has started.</p>"
                     "<p>Good slides are <strong>consistent</strong>.</p><!--term--><p>Try it: run the slide show and see how it feels. Then choose <strong>one</strong> theme and run it again.</p>",
             "terms": [term("Consistent")], "image": img("one-talk-one-look"),
             "deck": deck(*dress("th:sunset v:2", first("Our Street Library", "By Hugo")), *dress("th:harbour v:4", slide("How it works", "Take a book", "Leave a book")), *dress("th:meadow", slide("Where to find it", "Next to the bakery")), tools=["theme", "show"]),
             "cheat": [{"code": "Consistent", "say": "The same look on every slide"}]},
            {"type": "quiz", "ask": "Why should all your slides have the same look?",
             "options": ["People can see that they belong to one talk", "The file is safer", "PowerPoint allows only one theme", "You can speak faster"],
             "answer": 0, "explain": "When the look stays the same, people think about your ideas and not about the slides. PowerPoint does allow more than one theme, but a talk does not need it."},
            {"type": "learn", "title": "Colours that do not follow the theme",
             "html": "<p>When you choose a font colour, PowerPoint shows two groups. The theme colours change when the theme changes. The <strong>standard colours</strong> do not.</p><!--term-->"
                     "<p>Try it: the title of this slide is in the standard colour <strong>Dark Red</strong>. Choose a few themes. The points change, but the title stays dark red. Now choose the theme <strong>Sunset</strong> and variant <strong>3</strong>. Can you still read the title?</p>",
             "terms": [term("Standard colours")], "image": img("theme-and-standard-colours"), "deck": deck(*dress("th:harbour", {**slide("", "Paint the fence", "Fix the swing"), "title": f("Jobs for Sunday", "c:darkred")}), tools=["theme", "variant", "colour"]),
             "after": "<p>Everything you change by hand stays as you made it: colours, fonts and sizes. So change only what you really need.</p>",
             "powerpoint": SETS, "cheat": [{"code": "Theme Colors", "say": "Change when you choose a new theme"}, {"code": "Standard Colors", "say": "Stay the same in every theme"}]},
            {"type": "learn", "title": "Clean up with one button",
             "html": "<p>Somebody changed everything on this slide by hand: three fonts, three sizes and three colours. You could fix it all, piece by piece. Or you can click <strong>Reset</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>Reset</strong> and watch the slide.</p>",
             "terms": [term("Reset")], "image": img("reset-a-slide"), "deck": deck(*dress("th:harbour", CHOIR), tools=["reset", "theme"]),
             "after": "<p>The words are still there. Reset does not change the background. For that, use <strong>Format Background</strong>, then <strong>Reset Background</strong>.</p>",
             "powerpoint": RESET, "cheat": [{"code": "Home > Reset", "say": "Gives the boxes on a slide their usual look again"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The title of this slide is red and very big. You click Reset. What happens?",
             "deck": deck(*dress("th:meadow", messy(f("Lost cat!", "f:impact s:60 c:red"), ("Grey with white feet", "")))),
             "options": ["The title gets the font, size and colour of the theme", "The title is deleted", "The slide moves to the end", "The theme is deleted"],
             "answer": 0, "explain": "Reset takes away what somebody changed by hand. The words and the theme stay."},
            {"type": "fill", "ask": "Complete the sentences about the look of a talk.",
             "code": ["Use [[one]] theme for the talk.", "[[Reset]] cleans up a slide."],
             "extra": ["five", "Save"],
             "explain": "One theme keeps the talk together, and Reset takes away changes that somebody made by hand."},
            {"type": "code", "title": "Find the mistake: the odd one out",
             "html": "<p>One of these three slides has fonts, sizes and colours of its own. Find it, open it and click <strong>Reset</strong>.</p>",
             "deck": deck(*dress("th:harbour v:2", first("Learn to Skate", "By Ines"), slide("What to wear", "A helmet", "Knee pads"), messy(f("First steps", "f:comic s:36 c:red"), ("Bend your knees", "f:times s:40"), ("Look forward", "s:20 c:purple"))), tools=["reset", "theme"]),
             "hint": "Look at the thumbnails. Which slide has red and purple words? Click it first, because Reset works on the slide that is open.",
             "checks": [chk("clean", "No text has a font, size or colour of its own", "{got}.", ), theme("The theme is still Harbour", "{got}. Keep the theme Harbour.", is_="harbour"),
                        chk("lines", "Slide 3 still has two points", "Slide 3 should have two points. It has {got}.", slide=3, box="body", is_=2)],
             "solution": sol([first("Learn to Skate", "By Ines"), slide("What to wear", "A helmet", "Knee pads"), slide("First steps", "Bend your knees", "Look forward")], "[Reset slide 3]")},
            {"type": "code", "title": "Your turn: three slides that match",
             "html": "<p>Make this talk consistent. It has the theme Meadow.</p><ol><li><strong>Slide 2</strong> has text that was changed by hand. Reset it.</li><li><strong>Slide 3</strong> has a yellow background. Give it the background of the theme again.</li></ol>",
             "deck": deck(*dress("th:meadow v:2", first("Bee Hotel", "By Kofi"), messy(f("What you need", "f:impact c:orange"), ("An old wooden box", "f:comic s:36"), ("Some hollow sticks", "s:14"))), *dress("th:meadow v:2 bg:yellow", slide("Where to put it", "In the sun", "Away from the wind")), tools=["reset", "back"]),
             "hint": "Reset is for the text boxes. For slide 3, click Format Background, then Reset Background.",
             "checks": [chk("clean", "No text has a font, size or colour of its own", "{got}."), chk("background", "Every slide has the background of the theme", "{got}. Use Reset Background there.", is_="theme"), theme("The theme is still Meadow", "{got}. Keep the theme Meadow.", is_="meadow")],
             "solution": sol([first("Bee Hotel", "By Kofi"), slide("What you need", "An old wooden box", "Some hollow sticks"), slide("Where to put it", "In the sun", "Away from the wind")], "[Reset slide 2]", "[Background of slide 3: the theme]")},
        ]})

    # ---------- Lesson 6 ----------
    RADIO = [first("Our School Radio Station", "By the media club"), slide("What we do", "Play music at lunch", "Read the school news"), slide("Who can join", "Everyone in Class 7 and up", "No experience needed"),
             slide("What you will learn", "How to use a microphone", "How to ask good questions"), slide("Come and try", "Room 12, Wednesday at three")]
    out.append({
        "id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
        "summary": "Check what you know, then give a mixed-up talk one clear look, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first five lessons of this section. Now you can:</p><ul><li>say what a theme is</li><li>choose a theme that suits your talk</li><li>change its colours with a variant, and its fonts</li>"
                     "<li>put a clear background behind your text</li><li>keep the same look on every slide, and clean up a slide with Reset</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which of these is part of a theme?",
             "options": ["A set of colours", "Your notes", "The slide show", "The spelling checker"],
             "answer": 0, "explain": "A theme has colours, fonts and backgrounds."},
            {"type": "quiz", "ask": "When you choose a theme, your words are deleted.", "options": ["True", "False"], "answer": 1,
             "explain": "False. A theme changes only the look of your slides."},
            {"type": "quiz", "ask": "You like the theme, but you want a dark slide. What do you try first?",
             "options": ["A dark variant", "A new presentation", "A smaller font", "Another layout"],
             "answer": 0, "explain": "In a dark variant, the background and the text change together, so the text stays easy to read."},
            {"type": "quiz", "ask": "Which button gives every slide the same background?",
             "options": ["Apply to All", "Select All", "New Slide", "Reset Background"],
             "answer": 0, "explain": "Reset Background brings back the background of the theme. Select All selects the text in a box."},
            {"type": "quiz", "ask": "The background is dark blue. Which text colour is the easiest to read?",
             "options": ["White", "Black", "Purple", "Dark red"],
             "answer": 0, "explain": "On a dark background you need light text. The other three colours are dark too."},
            {"type": "quiz", "ask": "A title in a standard colour stays the same when you change the theme.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Theme colours change with the theme. Standard colours do not."},
            {"type": "quiz", "ask": "What does Reset do?",
             "options": ["Gives the boxes on a slide their usual look", "Deletes all the text and pictures on a slide", "Takes the show back to the very first slide", "Undoes the last change that you made to a slide"],
             "answer": 0, "explain": "Reset takes away the fonts, sizes and colours that somebody chose by hand. The words stay."},
            {"type": "fill", "ask": "Complete the sentences about themes and backgrounds.",
             "code": ["The [[Design]] tab has themes.", "Use a [[plain]] background", "behind text."],
             "extra": ["Home", "busy"],
             "explain": "A busy picture behind the words makes them hard to read. A plain colour does not."},
            {"type": "code", "project": True, "title": "Project: One talk, one look",
             "html": "<p>Four people made this talk about a school radio station. Every slide looks different. Make it one talk.</p>"
                     "<ol><li>Choose <strong>one theme</strong> for all the slides. Take Harbour, Meadow or Sunset, not Plain. You can choose a variant too.</li>"
                     "<li><strong>Slide 3</strong> has a background of its own. Give it the background of the theme.</li>"
                     "<li><strong>Two slides</strong> have text with fonts, sizes or colours of their own. Find them and <strong>Reset</strong> them.</li>"
                     "<li>Look at every slide. All the text must be easy to read.</li><li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*dress("th:harbour v:4", RADIO[0]), *dress("th:sunset v:2", messy(f("What we do", "f:comic s:36 c:lightgreen"), ("Play music at lunch", "f:times s:40"), ("Read the school news", "c:yellow"))), *dress("bg:red", RADIO[2]),
                          *dress("th:meadow v:3", messy(f("What you will learn", "c:darkblue"), ("How to use a microphone", "s:16"), ("How to ask good questions", "f:impact c:purple"))), *dress("", RADIO[4]), tools=["design", "reset", "show"]),
             "hint": "Start with the theme. Then the slides that still look different are easy to find. Look at the thumbnails of slides 2, 3 and 4.",
             "checks": [theme("Every slide has the same theme, and it is not Plain", "{got}. Choose one theme for all the slides: Harbour, Meadow or Sunset.", not_="plain"),
                        chk("background", "Every slide has the background of the theme", "{got}. Use Reset Background there.", is_="theme"),
                        chk("clean", "No text has a font, size or colour of its own", "{got}. Reset that slide."), CONTRAST,
                        chk("slides", "There are still five slides", "There should be five slides. There are {got}.", is_=5), SHOW],
             "solution": sol(RADIO, "[Theme: Harbour, variant 3]", "[Background of slide 3: the theme]", "[Reset slide 2]", "[Reset slide 4]", "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a talk about looking after a bike.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click the <strong>Design</strong> tab and try some themes. Choose one that you like. The names are different from the names on our practice slides.</li>"
                     "<li>Choose a <strong>variant</strong> of your theme.</li><li><strong>Slide 3</strong> is bright yellow. Click <strong>Format Background</strong>, then <strong>Reset Background</strong>.</li>"
                     "<li><strong>Slides 2 and 4</strong> have fonts and colours of their own. Open each one and click <strong>Home</strong>, then <strong>Reset</strong>.</li>"
                     "<li>Press <kbd>F5</kbd> and look at every slide. Can you read all the text? Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your theme can be different. What matters is that all five slides match and the text is clear.</p>"},
        ]})
    return out


POS = [2, 0, 1, 3, 0, 2, 3, 1, 0, 3, 1, 2, 0, 3, 2, 1, 3, 0]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-4.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-4.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
