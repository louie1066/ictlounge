"""Builds section-2.json and notes-2.json of PowerPoint Expert (Section 2 A Brand Template). Run: python3 scripts/make_powerpoint_expert_section2.py   The company and all data are made up."""
from powerpoint_expert_lib import ALLS, SAVE_IN, Section, adv, box, chk, deck, ex, fill, first, form, learn, note, only, order, practice, q, real, same, save_line, saved, says, shape, slide, sol, task, text, tip, titles_of, two

T = {
    "Brand": "The look and the voice that people connect with a company.", "Brand guide": "The rules for the logo, the colours, the fonts and the words of a company.", "Clear space": "The empty space around a logo. Nothing may stand in it.",
    "Colour code": "A colour written with # and six signs, such as #5b3216. It is the same colour on every computer.", "Contrast ratio": "A number that says how different two colours are. More is easier to read.", "Eyedropper": "The tool that picks a colour from a picture, such as a logo.",
    "Replace Fonts": "The command that changes one font to another on every slide.", "Embed fonts": "To save the font inside the file, so that other computers can show it.",
    "Lock": "The setting that stops an object from being moved, resized or deleted.", "Selection Pane": "A list of all the objects on a slide. You can name, hide and lock them there.",
    "Prompt text": "The words in an empty placeholder. They tell people what to write.",
    "Sample slide": "A finished slide in a template that people copy and change.", "Do and do not": "Two examples side by side: the right way and the wrong way.",
    "On brand": "It follows the brand guide.", "Reset": "The command that brings a slide back to the look of its layout.",
}
REM = {
    1: ["The brand guide decides, not your taste.", "Never stretch, recolour or cover a logo."],
    2: ["Normal text needs a contrast of 4.5 : 1 or more.", "A brand colour that is too pale is for decoration, not for words."],
    3: ["Use fonts that everybody has.", "If you need a special font, embed it and test the file on another computer."],
    4: ["Put a logo on the slide master when it belongs on every slide.", "Lock an object when it belongs on one slide."],
    5: ["Say in the prompt what belongs in the box and how long it may be.", "Prompts do not show in the slide show."],
    6: ["Show people how to use the template inside the template.", "Give them slides to copy, not only rules."],
    7: ["Theme first, then Reset, then Replace Fonts.", "At the end, look at every slide yourself."],
}
MAST = box("View > Slide Master", "Insert the logo on the <strong>top</strong> slide in the list. Then choose <strong>Close Master View</strong>. It is now on every slide in the same place.")
COL = box("Design > Variants > More > Colors > Customize Colors", "Choose <strong>More Colors</strong> &gt; <strong>Custom</strong> and type the code in <strong>Hex</strong>. For the <strong>Eyedropper</strong>, open <strong>Shape Fill</strong> or <strong>Font Color</strong>, choose it, and click the logo.")
FONTB = box("Home > Replace > Replace Fonts", "To embed: <strong>File</strong> &gt; <strong>Options</strong> &gt; <strong>Save</strong> &gt; <strong>Embed fonts in the file</strong>. Some fonts do not allow it. <strong>On a Mac:</strong> PowerPoint &gt; Settings &gt; Save.")
LOCKB = box("Home > Select > Selection Pane", "Click the small padlock beside the name of the object. You can also right-click the object and choose <strong>Lock</strong>. Click the padlock again to unlock it.")
PROM = box("View > Slide Master", "Click the layout, click in the box and type over <strong>Click to edit Master text styles</strong>. Then close the master view. On old slides, choose <strong>Home</strong> &gt; <strong>Layout</strong> again to see the new words.")
TEMP = box("File > Save As > PowerPoint Template (*.potx)", "Many companies keep the template in one shared folder or library. Then everybody starts from the newest version.")
RESB = box("Home > Reset", "It works on the selected slides. Select all of them in the list with <kbd>Ctrl</kbd> + <kbd>A</kbd>. Words and pictures stay. Fonts, sizes, colours and places go back to the layout.")
S = Section(2, "A Brand Template", "Detailed notes for PowerPoint Expert Section 2: brand rules, contrast, fonts, locks, prompt text and repair, with diagrams, slides to try and practice tasks.", T, REM)

FO = "fo:georgia"
AT = [29.3, 0.6]
PAL = [["Bean", "#5b3216"], ["Leaf", "#1f6b4a"], ["Foam", "#d9a066"]]
RULES = {"fo": "georgia", "f": ["georgia", "arial"], "logo": "thlogo", "at": AT, "min": 18, "fills": ["teal", "white"]}
BRAND = {"bt": "#5b3216", "bs": "#1f6b4a", "pal": PAL, "brd": RULES}


def lg(x=AT[0], y=AT[1], w=4, h=4, **ad):
    return {"pic": "thlogo", "x": x, "y": y, "w": w, "h": h, "alt": "Thimble Hill logo", **({"ad": ad} if ad else {})}


def b(s, *pics):   # a slide with the fonts of the brand
    return {**s, "skin": FO, **({"pics": [*s.get("pics", []), *pics]} if pics or s.get("pics") else {})}


def tiles(*names, fill="teal", y=8, n=1):
    return [shape("round", n + k, 2.33 + k * 9.9, y, 9, 5, w, fill, "deep") for k, w in enumerate(names)]


HOME = b(first("Our coffee this year", "Thimble Hill Coffee Roasters"))
ROASTS = b(only("Three roasts", *tiles("Morning", "Noon", "Evening")))
FARMS = b(slide("Where it comes from", "Two farms in Peru", "One farm in Rwanda"))

S.lesson("what-is-in-a-brand-guide", "What Is in a Brand Guide?", "Follow the rules for the logo, the colours, the fonts and the words.", [
    learn("One company, one look", "<p>A big company has many people who make slides. The brand guide makes sure that all of them look and sound like one company.</p>", terms=["Brand", "Brand guide", "Clear space"], img="the-brand-guide", box=MAST,
          cheat=[("Logo, colours, fonts, voice", "The four parts of a brand guide"), ("Clear space", "Keep words and pictures away from the logo")]),
    q("You think that the logo looks better in blue. The brand guide has no blue logo. What do you do?", ["Use the logo as it is", "Make it blue on your slides only", "Make it blue and tell nobody", "Leave the logo out"], "The guide is a decision of the company. If you disagree, talk to the brand team. Do not change it yourself."),
    learn("Put the logo in its place", "<p>The guide says: 4 x 4 cm, top right.</p><p>Try it: open <strong>Logo</strong> and insert it. Drag it somewhere else. Then click <strong>Put It in Its Place</strong>. On a dark slide, try the version <strong>White</strong>.</p>", deck=deck(b(slide("Our coffee")), {**b(slide("Good morning")), "skin": "bg:darkgreen fo:georgia"}, tools=["pic"], adv=["logo"], ad={"brd": RULES}),
          after="<p>In real work, you do this once on the slide master. Then you never have to do it again.</p>", rem=True),
    q("Which sentence follows the voice of Thimble Hill?", ["Try our new coffee", "TRY OUR NEW HOT BEVERAGE!!!", "Our beverage portfolio was optimised", "Consumption of coffee is recommended"], "The guide says: friendly and short, \u201ccoffee\u201d and not \u201chot beverage\u201d, no capitals.", title="Predict the result"),
    fill("Complete the brand guide.", ["Logo: never [[stretch]] it.", "Leaf green is for [[shapes]].", "Titles use [[Georgia]].", "Text: [[18]] pt or bigger."], ["8", "Impact"], "Look at the picture of the brand guide if you are not sure."),
    task("Find the mistake: the poor logo", "<p>Somebody pulled the logo wide and put it in the wrong corner.</p><ol><li>Give it the right size, 4 x 4 cm, and the right place: <strong>29.3 cm</strong> from the left and <strong>0.6 cm</strong> from the top.</li></ol>", deck(b(FARMS, lg(2, 13.5, 9, 3)), tools=["size", "place", "exact"], adv=["logo"], ad={"brd": RULES}),
         [chk("exact", "The logo has its size and its place", "The logo {got}.", slide=1, of={"pic": "thlogo"}, w=4, h=4, x=AT[0], y=AT[1])], sol([FARMS], "[Place Logo, slide 1: 29.3, 0.6]"), "Open Logo. One button does it. Or type the four numbers in the Format pane."),
    task("Your turn: a dark slide", "<ol><li>Insert the logo on both slides.</li><li>Slide 2 is dark. Choose the version <strong>White</strong> there.</li><li>Slide 2: change the title to <strong>Try our new coffee</strong>, because the old one breaks the rules for the voice.</li><li>Save as <strong>new-coffee</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(b(slide("Our coffee", "Roasted on Monday")), {**slide("TRY OUR NEW HOT BEVERAGE"), "skin": "bg:darkgreen fo:georgia"}, tools=["pic"], adv=["logo"], ad={"brd": RULES}, save=SAVE_IN),
         [chk("exact", "The logo is on slide 1, in its place", "The logo {got}.", slide=1, of={"pic": "thlogo"}, w=4, h=4, x=AT[0], y=AT[1]), chk("exact", "The logo is on slide 2, in its place", "The logo {got}.", slide=2, of={"pic": "thlogo"}, w=4, h=4, x=AT[0], y=AT[1]), adv("The logo on slide 2 is white", key="lc", is_="white", slide=2, of={"pic": "thlogo"}), text("The title of slide 2 follows the voice", 2, "title", "Try our new coffee"), saved("new-coffee")],
         sol([b(slide("Our coffee", "Roasted on Monday")), slide("Try our new coffee")], "[Insert Logo, slide 1: 29.3, 0.6]", "[Insert Logo, slide 2: 29.3, 0.6]", "[Set Thimble Hill logo, slide 2: Version White]", save_line("new-coffee")), "Open each slide first, then click Logo.",
         tip=tip("ask for the files", "Ask for the logo as an .svg or .png file. Do not copy it from a website: it is often too small, or an old version.")),
], note("A brand guide has rules for the logo, the colours, the fonts and the voice. Read it before you design.", ["Ask the client for the brand guide and the logo files.", "Put the logo on the slide master.", "Set the colours and the fonts of the theme.", "Read your words aloud: is this the voice of the company?"], MAST, "the-brand-guide",
        ("On a light and on a dark slide", "<p>Compare the two logos.</p>", deck(b(slide("Our coffee"), lg()), {**slide("Good morning"), "skin": "bg:darkgreen fo:georgia", "pics": [lg(lc="white")]}, tools=["show"]), ["The place and the size are the same.", "The white version is made for dark slides.", "Both versions come from the brand guide."]),
        ("Pulling a logo until it fits", "It looks cheap, and it is no longer the logo of the company.", "Keep the shape, and drag only a corner"),
        [practice("Easy", "Back to its place", "<p>Move the logo to the place in the brand guide.</p>", deck(b(FARMS, lg(20, 12)), tools=["place"], adv=["logo"], ad={"brd": RULES}), deck(b(FARMS, lg())), "<p>Open Logo and click the button.</p>"),
         practice("Medium", "The voice", "<p>Change the title to <strong>Come in and warm up</strong>.</p>", deck(b(slide("UTILISE OUR SEATING AREA")), tools=[]), deck(b(slide("Come in and warm up"))), "<p>Friendly, short, no capitals.</p>")]))

RATIO = {"fm": {"contrast": {"title": "Contrast checker", "label": "Contrast", "hint": "Choose a colour for the text and one for the background.", "view": "ratio", "f": [["t", "Text", ["Bean #5b3216", "Leaf #1f6b4a", "Foam #d9a066", "White #ffffff"]], ["b", "Background", ["White #ffffff", "Cream #fff6e5", "Foam #d9a066", "Leaf #1f6b4a", "Bean #5b3216"]]]}}}
S.lesson("colour-pairs-that-pass", "Colour Pairs That Pass", "Use colour codes, and check that everybody can read the words.", [
    learn("Nice is not enough", "<p>A brand has beautiful colours. But some of them are too pale for words. The contrast ratio tells you which ones.</p>", terms=["Colour code", "Contrast ratio", "Eyedropper"], img="contrast-ratio", box=COL,
          cheat=[("4.5 : 1", "The smallest contrast for normal text"), ("3 : 1", "For big text, from 24 pt, or 18.5 pt in bold"), ("#5b3216", "A colour code: the same colour everywhere")]),
    q("Two colours have a contrast of 1 : 1. What do you see?", ["Nothing: they are the same colour", "Black on white", "Very clear words", "Two very different colours"], "1 : 1 is no difference at all. Black on white is 21 : 1, the biggest one."),
    learn("Test some pairs", "<p>Try it: open <strong>Contrast</strong>. Test <strong>Foam</strong> on white. Then find a background on which you can write in <strong>Bean</strong>. Is <strong>White</strong> on Leaf good enough?</p>", deck=deck(HOME, tools=[], adv=["form:contrast"], ad=RATIO),
          after="<p>Foam is fine as a background with dark words, or for a line. It is not a colour for words on white.</p>", rem=True),
    q("The company loves Foam and wants titles in this colour on white. What do you say?", ["Many people cannot read it. Use Bean, and Foam for a line", "Yes, the company decides everything", "Make the titles in capitals", "Use Foam, but add a shadow"], "Show the number, 2.2 : 1. Then offer something that works and still uses the colour.", title="Predict the result"),
    fill("Complete the rules.", ["Normal text: [[4.5]] : 1", "Big text: [[3]] : 1", "A code starts with [[#]]", "Pick a colour: [[Eyedropper]]"], ["1", "Ruler"], "The numbers come from the international rules for accessible content (WCAG)."),
    task("Find the mistake: pale titles", "<p>The titles have the colour Foam. Nobody can read them from the back.</p><ol><li>Open <strong>Brand Colors</strong>.</li><li>Choose a brand colour for the titles that has a contrast of <strong>4.5 : 1 or more</strong> on white.</li></ol>", deck(HOME, FARMS, tools=[], adv=["brandcolours"], ad={"bt": "#d9a066", "bs": "#1f6b4a", "pal": PAL}),
         [ex("pairs", "The titles pass on white", bt=4.5), adv("The titles have a brand colour", key="bt", is_=["#5b3216", "#1f6b4a"])], sol([HOME, FARMS], "[Set presentation: Titles #5b3216]"), "Click the button Bean and read the number under it."),
    task("Your turn: set the brand colours", "<p>This file has the usual Office colours.</p><ol><li>Give the titles the colour <strong>Bean</strong>. Its code is <strong>#5b3216</strong>.</li><li>Give the shapes the colour <strong>Leaf</strong>. Its code is <strong>#1f6b4a</strong>.</li><li>Look at slide 2. All three shapes have changed.</li><li>Save as <strong>brand-colours</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(HOME, ROASTS, FARMS, tools=[], adv=["brandcolours"], ad={"pal": PAL}, save=SAVE_IN), [adv("The titles are Bean", key="bt", is_="#5b3216"), adv("The shapes are Leaf", key="bs", is_="#1f6b4a"), saved("brand-colours")],
         sol([HOME, ROASTS, FARMS], "[Set presentation: Titles #5b3216; Shapes #1f6b4a]", save_line("brand-colours")), "Type the code with the # sign, or click the colour to pick it.", tip=tip("write the codes down", "Put the codes on a slide in the template. \u201cOur brown\u201d is a different brown for every person. <strong>#5b3216</strong> is not.")),
], note("A colour code gives the exact brand colour. The contrast ratio shows if people can read words in this colour.", ["Find the codes in the brand guide.", "Test each pair of text and background.", "Normal text needs 4.5 : 1, big text 3 : 1.", "Set the colours that pass as theme colours.", "Use pale colours only for lines and areas."], COL, "contrast-ratio",
        ("The brand colours at work", "<p>Open <strong>Brand Colors</strong>. The numbers are under the boxes.</p>", deck(ROASTS, tools=[], adv=["brandcolours"], ad=BRAND), ["The title is Bean: 10.9 : 1.", "White words on Leaf: 6.4 : 1.", "All the shapes follow one setting."]),
        ("Trusting your own eyes only", "Your screen is bright and close. A projector in a sunny room is not.", "Check the number"),
        [practice("Easy", "Pick the colour", "<p>Give the titles the colour <strong>Leaf</strong>.</p>", deck(FARMS, tools=[], adv=["brandcolours"], ad={"pal": PAL}, save=SAVE_IN), deck(FARMS), "<p>Click the button Leaf beside Titles. The title is now green. This picture still shows the old colour.</p>"),
         practice("Medium", "Too pale", "<p>The shapes are Foam with white words: only 2.2 : 1. Choose <strong>Bean</strong> for the shapes.</p>", deck(ROASTS, tools=[], adv=["brandcolours"], ad={"bs": "#d9a066", "pal": PAL}, save=SAVE_IN), deck(ROASTS), "<p>White on Bean is 10.9 : 1. This picture still shows the old colour.</p>")], tip("two numbers in your head", "Remember 4.5 for normal text and 3 for big text. With these two numbers you can win many discussions about colours.")))


def odd(s, f):   # every line of a slide in a font of its own
    out = dict(s)
    if isinstance(s["title"], str):
        out["title"] = [{"t": s["title"], "look": f"f:{f}"}]
    if s.get("body"):
        out["body"] = [{"t": x, "look": f"f:{f}"} for x in s["body"]]
    return out


def ttl(s, f):   # only the title
    return {**s, "title": [{"t": s["title"], "look": f"f:{f}"}]}


VISIT = b(slide("Visit the roastery", "Every Friday at three", "Children are welcome"))
S.lesson("fonts-that-do-not-break", "Fonts That Do Not Break", "Clean up the fonts of a file, and make sure that they work on every computer.", [
    learn("A font is not always there", "<p>A file only says the name of the font. If the font is not on the other computer, PowerPoint takes a different one. Then lines break and words fall out of their boxes.</p>", terms=["Replace Fonts", "Embed fonts"], img="a-missing-font", box=FONTB,
          cheat=[("Home > Replace > Replace Fonts", "One font becomes another on every slide"), ("Embed fonts in the file", "File > Options > Save")]),
    q("Your slides look perfect. At the client, the title has two lines and covers the picture. What is the most likely reason?", ["Your font is not on that computer", "The projector is broken", "The file is too old", "Somebody changed the title"], "Another font took its place, and it is wider."),
    learn("How many fonts are there?", "<p>Three people worked on this file.</p><p>Try it: open <strong>Replace Fonts</strong>. Which fonts are in the list, and on which slides? Replace <strong>Comic Sans MS</strong> with <strong>Arial</strong>.</p>", deck=deck(HOME, odd(FARMS, "comic"), ttl(VISIT, "impact"), tools=["show"], adv=["fonts"], ad=BRAND),
          after="<p>Text that uses the theme fonts is not in the list. That is good: it follows the theme.</p>", rem=True),
    real("<p>You need PowerPoint for Windows or Mac. You can also do this later.</p><ol><li>Open any presentation of your own.</li><li>Choose <strong>Home</strong> &gt; <strong>Replace</strong> &gt; <strong>Replace Fonts</strong>. Read the list, then close the box.</li><li>Choose <strong>File</strong> &gt; <strong>Options</strong> &gt; <strong>Save</strong>. Tick <strong>Embed fonts in the file</strong> and click <strong>OK</strong>.</li><li>Save a copy, and compare the size of the two files.</li></ol>", "The copy is usually bigger. If a font does not allow embedding, PowerPoint tells you when you save."),
    q("You embed a font and send the file. What is true?", ["The file gets bigger, and the font travels with it", "The file gets smaller", "All fonts can be embedded", "The other person must buy the font first"], "Some fonts do not allow it because of their licence. So test the file on another computer.", title="Predict the result"),
    fill("Complete the plan for safe fonts.", ["Use [[theme]] fonts.", "Clean up with [[Replace Fonts]].", "Special font? [[Embed]] it.", "[[Test]] on another computer."], ["Print", "colour"], "Two fonts in a file are enough: one for titles and one for text."),
    task("Find the mistake: a font for a comic", "<p>The brand guide says Georgia for titles and Arial for text. One font is from somebody\u2019s birthday card.</p><ol><li>Replace <strong>Comic Sans MS</strong> with <strong>Arial</strong> on all the slides.</li></ol>", deck(HOME, {**FARMS, "body": [{"t": x, "look": "f:comic"} for x in FARMS["body"]]}, {**VISIT, "body": [{"t": VISIT["body"][0], "look": "f:comic"}, VISIT["body"][1]]}, tools=[], adv=["fonts"], ad=BRAND),
         [ex("fonts", "Comic Sans MS is gone", only=["arial", "georgia"])], sol([HOME, FARMS, VISIT], "[Replace Fonts: Comic Sans MS with Arial]"), "Open Replace Fonts. Choose the old font, then the new one, then click Replace."),
    task("Your turn: ready for another computer", "<ol><li>Replace <strong>Impact</strong> with <strong>Georgia</strong>. It is only in titles.</li><li>Replace <strong>Verdana</strong> with <strong>Arial</strong>.</li><li>Turn on <strong>Embed fonts in the file</strong>.</li><li>Save as <strong>safe-fonts</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(ttl(HOME, "impact"), {**ttl(FARMS, "impact"), "body": [{"t": x, "look": "f:verdana"} for x in FARMS["body"]]}, VISIT, tools=[], adv=["fonts"], ad=BRAND, save=SAVE_IN), [ex("fonts", "Only Georgia and Arial are left", only=["arial", "georgia"]), adv("The fonts are embedded", key="ef", is_=True), saved("safe-fonts")],
         sol([HOME, FARMS, VISIT], "[Replace Fonts: Impact with Georgia]", "[Replace Fonts: Verdana with Arial]", "[Set presentation: Embed fonts in the file on]", save_line("safe-fonts")), "Do one font at a time. The tick for embedding is under the list.", tip=tip("send a PDF too", "If you do not know the other computer, send a PDF with the slides. In a PDF, the fonts are nearly always inside.")),
], note("A presentation stores only the names of its fonts. Use fonts that everybody has, or embed them.", ["Open <strong>Replace Fonts</strong> and look at the list.", "Replace each font that is not in the brand guide.", "Use theme fonts for new text.", "Embed a special font if its licence allows it.", "Open the file on another computer."], FONTB, "a-missing-font",
        ("Three fonts too many", "<p>Open <strong>Replace Fonts</strong> and read the list.</p>", deck(odd(FARMS, "comic"), ttl(VISIT, "impact"), tools=["show"], adv=["fonts"], ad=BRAND), ["Comic Sans MS is on slide 1.", "Impact is in the title of slide 2.", "The other text follows the theme."]),
        ("Changing fonts by hand on each slide", "It takes long, and you miss some of them.", "Use Replace Fonts once"),
        [practice("Easy", "One command", "<p>Replace <strong>Times New Roman</strong> with <strong>Arial</strong>.</p>", deck({**VISIT, "body": [{"t": x, "look": "f:times"} for x in VISIT["body"]]}, tools=[], adv=["fonts"]), deck({**VISIT, "body": [{"t": x, "look": "f:arial"} for x in VISIT["body"]]}), "<p>The words stay the same.</p>"),
         practice("Medium", "Take it with you", "<p>Turn on <strong>Embed fonts in the file</strong>.</p>", deck(HOME, tools=[], adv=["fonts"], save=SAVE_IN), deck(HOME, save=SAVE_IN, ad={"ef": True}), "<p>In PowerPoint it is in File &gt; Options &gt; Save.</p>")]))

STAMP = shape("star", 4, 26, 12, 6, 6, "New", "yellow", "deep", tc="black")
S.lesson("lock-the-logo", "Lock the Logo and Other Objects", "Stop people from moving things by accident.", [
    learn("Oops, I moved it", "<p>You want to click a text box, and you drag the logo by accident. A lock prevents this.</p>", terms=["Lock", "Selection Pane"], img="two-ways-to-keep-a-logo-safe", box=LOCKB,
          cheat=[("Selection Pane > padlock", "Locks or unlocks one object"), ("Slide master", "For things that belong on every slide")]),
    q("The logo must be on all 40 slides. Where do you put it?", ["On the slide master", "On slide 1, and lock it", "On each slide, 40 times", "In the notes"], "One logo on the master is on every slide, and nobody can click it on a normal slide."),
    learn("Try to move it", "<p>Try it: drag the logo. It moves. Click <strong>Undo</strong>. Now open <strong>Lock</strong>, choose the logo and tick <strong>Lock</strong>. Drag it again. Can you delete it?</p>", deck=deck(b(FARMS, lg()), tools=["place", "size"], adv=["lock"], ad=BRAND),
          after="<p>A small padlock shows that it is locked. It is a help against accidents. Everybody can unlock it.</p>", rem=True),
    q("A lock is the same as a password.", False, "Anybody can click the padlock and unlock the object. Use a password when people must not change the file.", title="Predict the result"),
    fill("Complete the sentences.", ["Every slide: use the [[master]].", "One slide: [[lock]] it.", "The list: [[Selection]] Pane", "To change it, [[unlock]] first."], ["print", "delete"], "Locked objects also help you: you can select everything else more easily."),
    task("Find the mistake: the wrong thing is locked", "<p>Your colleagues must change the star on each slide, but not the logo. Somebody mixed them up.</p><ol><li>Unlock the <strong>star</strong>.</li><li>Lock the <strong>logo</strong>.</li></ol>", deck(b(FARMS, lg(), {**STAMP, "ad": {"lk": True}}), tools=["place", "look"], adv=["lock"], ad=BRAND),
         [adv("The star is not locked", key="lk", is_=False, slide=1, of={"kind": "star"}), adv("The logo is locked", key="lk", is_=True, slide=1, of={"pic": "thlogo"})], sol([FARMS], "[Set Star 4, slide 1: Lock off]", "[Set Thimble Hill logo, slide 1: Lock on]"), "Open Lock. Choose the object in the list, then click the tick."),
    task("Your turn: a safe slide", "<p>This slide goes to all six caf\u00e9s. They may only change the text.</p><ol><li>Insert the logo in its place.</li><li>Lock the logo.</li><li>Lock the three rounded rectangles too.</li><li>Save as <strong>safe-slide</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(ROASTS, tools=["place", "size"], adv=["logo", "lock"], ad=BRAND, save=SAVE_IN),
         [chk("exact", "The logo is in its place", "The logo {got}.", slide=1, of={"pic": "thlogo"}, w=4, h=4, x=AT[0], y=AT[1]), adv("The logo is locked", key="lk", is_=True, slide=1, of={"pic": "thlogo"}), *[adv(f"The rectangle {w} is locked", key="lk", is_=True, slide=1, of={"id": k}) for k, w in enumerate(["Morning", "Noon", "Evening"], 1)], saved("safe-slide")],
         sol([ROASTS], "[Insert Logo, slide 1: 29.3, 0.6]", "[Set Thimble Hill logo, slide 1: Lock on]", *[f"[Set Rounded Rectangle {k}, slide 1: Lock on]" for k in (1, 2, 3)], save_line("safe-slide")), "Put the logo in its place before you lock it.",
         tip=tip("give objects names", "In the Selection Pane, double-click a name and write something clear, such as <strong>Logo</strong> or <strong>Price</strong>. Then everybody finds the right object.")),
], note("Put things that belong on every slide on the slide master. Lock things that belong on one slide.", ["Open <strong>Home</strong> &gt; <strong>Select</strong> &gt; <strong>Selection Pane</strong>.", "Find the object in the list.", "Click the padlock beside its name.", "Click it again to unlock."], LOCKB, "two-ways-to-keep-a-logo-safe",
        ("A locked logo", "<p>Try to drag the logo. Then try the star.</p>", deck(b(FARMS, lg(lk=True), STAMP), tools=["place", "size"], adv=["lock"], ad=BRAND), ["The logo has a padlock and stays.", "The star moves.", "Open Lock to change this."]),
        ("Locking everything", "Your colleagues cannot work, so they unlock it all.", "Lock only what must not move"),
        [practice("Easy", "Lock it", "<p>Lock the logo.</p>", deck(b(FARMS, lg()), tools=["place"], adv=["lock"], ad=BRAND), deck(b(FARMS, lg(lk=True))), "<p>Open Lock and click the tick.</p>"),
         practice("Medium", "Unlock, move, lock", "<p>The locked star covers a line. Unlock it, move it to <strong>26 cm</strong> from the left and <strong>12 cm</strong> from the top, and lock it again.</p>", deck(b(FARMS, {**STAMP, "x": 8, "y": 6, "ad": {"lk": True}}), tools=["place", "exact"], adv=["lock"]), deck(b(FARMS, {**STAMP, "ad": {"lk": True}})), "<p>A locked object does not move, so unlock it first.</p>")]))

PH = {"n": "Photo Report", "ph": [["Picture", "Left"], ["Text", "Right"]]}
NU = {"n": "One Number", "ph": [["Text", "Full"]]}


def lay(s, l_):
    ph = {a: c[0].lower() for a, c in l_["ph"]}
    return {**s, "ad": {**s.get("ad", {}), "lay": l_["n"], "lt": ph["Text"], **({"lp": ph["Picture"]} if "Picture" in ph else {})}}


EMPTY = b(slide(""))
S.lesson("prompt-text", "Prompt Text: Layouts That Explain Themselves", "Tell people inside each box what to write there.", [
    learn("Click to add \u2026 what?", "<p>\u201cClick to add text\u201d does not help anybody. In your own layouts, these words can say exactly what you need.</p>", terms=["Prompt text"], img="prompt-text", box=PROM,
          cheat=[("Slide Master > click a layout > type in the box", "Changes the prompt text"), ("Home > Layout", "Choose the layout again on old slides")]),
    q("Which prompt helps most?", ["One sentence: what do we see here?", "Click to add text", "Text", "Please write something good"], "It says what to write and how long it may be."),
    learn("Write your own prompts", "<p>Slide 1 uses the layout <strong>Photo Report</strong>.</p><p>Try it: open <strong>Prompt Text</strong>. For the title, write <strong>What do we see?</strong> For the text, write <strong>Who, where and when? 3 short lines</strong>. Look at the empty slide.</p>", deck=deck(lay(EMPTY, PH), tools=[], adv=["prompt"], ad={**BRAND, "lays": [PH]}),
          after="<p>Click in the box and type: the prompt words go away. Run the show with an empty box: the prompt words do not show.</p>", rem=True),
    q("A colleague leaves one box empty. What does the audience see there in the slide show?", ["Nothing", "The prompt text", "A red line", "The word Empty"], "Prompts show only while you edit. But delete empty boxes anyway, because a screen reader can find them.", title="Predict the result"),
    fill("Complete the checklist for a good prompt.", ["Say [[what]] to write.", "Say how [[long]] it may be.", "Use [[easy]] words.", "Ask a [[question]]."], ["hard", "song"], "A question is the best prompt: people want to answer it."),
    task("Find the mistake: a prompt for nobody", "<p>In the layout <strong>One Number</strong>, the prompt of the title says <strong>Insert KPI headline copy</strong>. New staff do not understand it.</p><ol><li>Change it to a question with at least <strong>4 words</strong>. Use the word <strong>number</strong>.</li></ol>", deck(lay(EMPTY, NU), tools=[], adv=["prompt"], ad={**BRAND, "lays": [NU], "pr": {"One Number": {"Title": "Insert KPI headline copy"}}}),
         [ex("prompt", "The prompt asks about the number in easy words", lay="One Number", has=["number", "?"], min=4, **{"in": "Title"})], sol([{**EMPTY, "title": ""}], "[Prompt text, One Number: Title = What does this number mean?]"), "What should the person write in the title? Ask exactly that."),
    task("Your turn: explain two layouts", "<ol><li><strong>Photo Report</strong>: write a prompt for the title with the word <strong>photo</strong>, and one for the text with the word <strong>lines</strong>. Each has at least 3 words.</li><li><strong>One Number</strong>: write a prompt for the text with the word <strong>number</strong>, at least 3 words.</li><li>Save as <strong>clear-layouts</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(lay(EMPTY, PH), lay(EMPTY, NU), tools=[], adv=["prompt"], ad={**BRAND, "lays": [PH, NU]}, save=SAVE_IN),
         [ex("prompt", "Photo Report, title: about the photo", lay="Photo Report", has=["photo"], min=3, **{"in": "Title"}), ex("prompt", "Photo Report, text: how many lines", lay="Photo Report", has=["lines"], min=3, **{"in": "Text"}), ex("prompt", "One Number, text: about the number", lay="One Number", has=["number"], min=3, **{"in": "Text"}), saved("clear-layouts")],
         sol([EMPTY, EMPTY], "[Prompt text, Photo Report: Title = What does the photo show?]", "[Prompt text, Photo Report: Text = Who, where and when? 3 short lines]", "[Prompt text, One Number: Text = Write one big number and its unit]", save_line("clear-layouts")), "Choose the layout at the top of the box first.",
         tip=tip("watch a new colleague", "Give the template to somebody who has never seen it. Say nothing. Where do they stop and think? There, a prompt is missing.")),
], note("Prompt text is the text in an empty box. In your own layouts it can say what to write, and how long.", ["Open <strong>View</strong> &gt; <strong>Slide Master</strong>.", "Click the layout.", "Type your question in each box.", "Close the master view and choose the layout on a slide.", "Ask a colleague to try it."], PROM, "prompt-text",
        ("A layout with questions", "<p>Click in the boxes. The questions go away when you type.</p>", deck(lay(EMPTY, PH), tools=[], adv=["prompt"], ad={**BRAND, "lays": [PH], "pr": {"Photo Report": {"Title": "What do we see?", "Text": "Who, where and when? 3 short lines"}}}), ["The title asks a question.", "The text box says how long.", "The left box waits for a picture."]),
        ("Writing the help as normal text", "People forget to delete it, and the audience sees it.", "Use prompt text"),
        [practice("Easy", "Answer the prompt", "<p>The title asks: <strong>Which month was best?</strong> Type <strong>May was our best month</strong>.</p>", deck(lay(EMPTY, NU), tools=[], ad={**BRAND, "lays": [NU], "pr": {"One Number": {"Title": "Which month was best?"}}}), deck(lay(b(slide("May was our best month")), NU)), "<p>The prompt words are gone.</p>"),
         practice("Medium", "A new prompt", "<p>Give the text box of <strong>One Number</strong> the prompt <strong>One number and its unit</strong>.</p>", deck(lay(EMPTY, NU), tools=[], adv=["prompt"], ad={**BRAND, "lays": [NU]}, save=SAVE_IN), deck(lay(EMPTY, NU), save=SAVE_IN), "<p>Open Prompt Text and write in the second box.</p>")]))


def sec(s, name):
    return {**s, "ad": {**s.get("ad", {}), "sec": name}}


TPL = [b(first("Your title here", "Your name and the date")), b(slide("Your first slide")), b(two("Do and do not", ["Short titles", "One idea on a slide"], ["CAPITALS", "Six fonts"])), b(only("A big number", shape("round", 1, 9, 6, 15, 8, "45", "teal", "deep", ts=60))), b(slide("Thank you", "Your email"))]
S.lesson("a-guide-inside-the-template", "A Guide inside the Template", "Add rules, examples and slides to copy, so that people use the template well.", [
    learn("Nobody reads the PDF", "<p>Many companies have a guide of 60 pages that nobody opens. Put the most important rules inside the template. People see them when they need them.</p>", terms=["Sample slide", "Do and do not"], img="the-guide-inside-the-template", box=TEMP,
          cheat=[("How to use this file", "The first section of a good template"), ("Slides to copy", "Finished examples to duplicate")]),
    q("Why are sample slides better than a list of rules?", ["People can copy them and only change the words", "They make the file bigger", "They need no logo", "Nobody has to save the file"], "Most people copy. So give them something good to copy."),
    learn("Look inside", "<p>This template has three sections.</p><p>Try it: click <strong>Section</strong> and look at the list. Which slides do you delete before you give your talk?</p>", deck=deck(sec(TPL[2], "How to use this file"), sec(TPL[3], "Slides to copy"), TPL[4], sec(TPL[0], "Your slides"), tools=ALLS, adv=["sections"], ad=BRAND),
          after="<p>All of them, except those in <strong>Your slides</strong>. With sections, this takes two clicks.</p>", rem=True),
    q("The template changes twice a year. How do people get the newest version?", ["It is in one shared place, and has a version date", "Everybody keeps an old copy", "You print it", "You tell nobody"], "One place, one file. A date such as \u201cVersion: March\u201d shows if a copy is old.", title="Predict the result"),
    fill("Complete the parts of a good template.", ["1. How to [[use]] it", "2. Slides to [[copy]]", "3. An empty [[start]]", "The [[version]] date"], ["song", "delete"], "Put the version date on the first slide of the guide."),
    task("Find the mistake: the guide is in the wrong place", "<p>People open the template and see <strong>Do and do not</strong> at the very end. By then, it is too late.</p><ol><li>Move <strong>Do and do not</strong> to slide 1.</li><li>Leave the other slides in their order.</li></ol>", deck(*TPL[:2], TPL[3], TPL[4], TPL[2], tools=ALLS, ad=BRAND),
         [order("The guide comes first", "Do and do not", "Your title here", "Your first slide", "A big number", "Thank you")], sol([TPL[2], *TPL[:2], TPL[3], TPL[4]]), "Click the last slide and move it up."),
    task("Your turn: build the template", "<ol><li>Make three sections: <strong>How to use this file</strong> at slide 1, <strong>Slides to copy</strong> at <strong>A big number</strong>, and <strong>Your slides</strong> at <strong>Your title here</strong>.</li><li>On slide 1, add one more point on the right, under \u201cSix fonts\u201d: <strong>A stretched logo</strong>.</li><li>Click <strong>Save as Type</strong> and save it as a <strong>PowerPoint Template</strong> with the name <strong>thimble-hill</strong>.</li></ol>",
         deck(TPL[2], TPL[3], TPL[4], TPL[0], TPL[1], tools=ALLS, adv=["sections", "saveas"], ad=BRAND, types=["potx", "thmx", "pptx"], at=1),
         [chk("sections", "There are three sections in the right places", "{got}.", is_=[["How to use this file", 1], ["Slides to copy", 2], ["Your slides", 4]]), chk("text", "The new point is there", "The point is {got}.", slide=1, box="body2", line=3, is_="A stretched logo"), chk("savedas", "It is saved as a template called thimble-hill", "{got}.", t="potx", n="thimble-hill")],
         sol([{**TPL[2], "body2": ["CAPITALS", "Six fonts", "A stretched logo"]}, TPL[3], TPL[4], TPL[0], TPL[1]], "[Set slide 1: Section How to use this file]", "[Set slide 2: Section Slides to copy]", "[Set slide 4: Section Your slides]", "[Save as PowerPoint Template: thimble-hill]"), "Do the sections first, then the words, then save.",
         tip=tip("three examples are enough", "A text slide, a photo slide and a number slide help in most talks. Fifty sample slides are as bad as sixty pages.")),
], note("A good template has three parts: how to use it, slides to copy and an empty start.", ["Make the section <strong>How to use this file</strong> with a few rules.", "Show right and wrong side by side.", "Add about three sample slides.", "Write the version date on the first slide.", "Save it as .potx in one shared place."], TEMP, "the-guide-inside-the-template",
        ("Right and wrong", "<p>One slide says more than a page of rules.</p>", deck(TPL[2], TPL[3], tools=["show"], ad=BRAND), ["Left: do this.", "Right: do not do this.", "Slide 2 is ready to copy."]),
        ("Sending the template by email", "In a year there are ten versions.", "Keep one file in a shared place"),
        [practice("Easy", "A slide to copy", "<p>Duplicate the slide <strong>A big number</strong>. Change the title of the copy to <strong>Bags sold today</strong>.</p>", deck(TPL[3], tools=ALLS, ad=BRAND), deck(TPL[3], {**TPL[3], "title": "Bags sold today"}), "<p>This is how people use sample slides.</p>"),
         practice("Medium", "Only your slides", "<p>Your talk is ready. Delete the slide of the guide.</p>", deck(TPL[2], b(first("Coffee in May", "Rosa Lind")), b(slide("We sold 900 bags")), tools=ALLS, ad=BRAND), deck(b(first("Coffee in May", "Rosa Lind")), b(slide("We sold 900 bags"))), "<p>The guide is for you, not for the audience.</p>")]))

OFF = [HOME, {**b(slide([{"t": "Where it comes from", "look": "f:comic c:red"}], {"t": "Two farms in Peru", "look": "f:times s:14"}, {"t": "One farm in Rwanda", "look": "f:times s:14"}), lg(2, 14, 8, 3))}, b(only("Three roasts", *tiles("Morning", "Noon"), shape("round", 3, 22.13, 8, 9, 5, "Evening", "purple", "deep")), lg())]
OFFX = [HOME, FARMS, ROASTS]
S.lesson("repair-a-file", "Repair a File That Breaks the Rules", "Bring an old file back on brand, step by step.", [
    learn("Do not start again", "<p>You get a file with six fonts, pink titles and a stretched logo. You do not have to make it new. In the right order, the repair takes ten minutes.</p>", terms=["On brand", "Reset"], img="repair-in-five-steps", box=RESB,
          cheat=[("Home > Reset", "Takes away formats that people made by hand"), ("Theme, Reset, Fonts, Logo, Look", "The order of the repair")]),
    q("What does Reset do with your words?", ["Nothing, they stay", "It deletes them", "It makes them shorter", "It translates them"], "Only the formats go back to the layout: font, size, colour and place."),
    learn("What is wrong here?", "<p>Our <strong>Brand Check</strong> compares the slides with the guide. PowerPoint has no button like this, so there you do it with your eyes.</p><p>Try it: open <strong>Brand Check</strong> and read the list. Then click <strong>Reset</strong> on slide 2 and open it again. What is left?</p>", deck=deck(*OFF, tools=["reset", "font", "fill", "pic"], adv=["brandcheck", "logo"], ad=BRAND, at=2),
          after="<p>Reset repaired the title and the text. The logo and the colour of a shape are objects: you repair them yourself.</p>", rem=True),
    q("You paste a slide from an old file. It should get the look of your file. Which paste option do you choose?", ["Use Destination Theme", "Keep Source Formatting", "Picture", "Keep Text Only"], "The destination is the file where you paste. The slide takes its colours and fonts.", title="Predict the result"),
    fill("Complete the repair.", ["1. Give it the [[theme]].", "2. [[Reset]] the slides.", "3. Replace the [[fonts]].", "4. Repair the [[logo]].", "5. [[Look]] at each slide."], ["song", "Print"], "Theme and Reset do most of the work, so do them first."),
    task("Find the mistake: a purple title", "<p>Slide 2 has formats that somebody made by hand.</p><ol><li>Use <strong>Reset</strong> on slide 2.</li><li>Open <strong>Brand Check</strong>. The list must be empty.</li></ol>", deck(b(HOME, lg()), b(slide([{"t": "Visit the roastery", "look": "f:impact c:purple"}], {"t": "Every Friday at three", "look": "s:12"}), lg()), tools=["reset"], adv=["brandcheck"], ad=BRAND, at=2),
         [ex("brand", "Everything follows the brand guide")], sol([HOME, b(slide("Visit the roastery", "Every Friday at three"))], "[Reset slide 2]"), "Open slide 2. Reset is on the Home tab."),
    task("Your turn: repair the whole file", "<p>Bring this file back on brand. Use <strong>Brand Check</strong> to see what is left.</p><ol><li>Slide 1: insert the logo.</li><li>Slide 2: reset the text, and repair the logo.</li><li>Slide 3: give <strong>Evening</strong> the fill <strong>Dark Teal</strong>, the theme colour of the shapes. It becomes Leaf green.</li><li>Save as <strong>on-brand</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(*OFF, tools=["reset", "font", "fill", "pic"], adv=["brandcheck", "logo"], ad=BRAND, save=SAVE_IN), [ex("brand", "The Brand Check finds nothing more"), order("All the slides are still there", *titles_of(OFFX)), saved("on-brand")],
         sol(OFFX, "[Reset slide 2]", "[Insert Logo, slide 1: 29.3, 0.6]", "[Place Logo, slide 2: 29.3, 0.6]", "[Shape Rounded Rectangle 3, slide 3: Fill Dark Teal]", save_line("on-brand")), "Work from slide 1 to slide 3. Read the list again after each step.",
         tip=tip("show before and after", "Clients do not see how much you repaired. Send one page with an old slide and the new one side by side.")),
], note("Repair a file in this order: theme, Reset, Replace Fonts, logo, and then your own eyes.", ["Apply the company theme: <strong>Design</strong> &gt; <strong>Themes</strong> &gt; <strong>More</strong> &gt; <strong>Browse for Themes</strong>.", "Select all the slides and click <strong>Reset</strong>.", "Use <strong>Replace Fonts</strong> for text boxes.", "Repair the logo and the colours of the shapes.", "Compare each slide with the brand guide."], RESB, "repair-in-five-steps",
        ("Before the repair", "<p>Open <strong>Brand Check</strong>. How many problems does it find?</p>", deck(*OFF, tools=["reset", "font", "fill", "pic"], adv=["brandcheck", "logo"], ad=BRAND), ["The list has a slide number for each problem.", "Reset repairs four of them at once.", "The others are objects."]),
        ("Formatting each word by hand", "The next change of the brand takes days again.", "Use the theme and Reset"),
        [practice("Easy", "One click", "<p>Reset the slide.</p>", deck(b(slide([{"t": "Tea time", "look": "f:comic c:green"}], "At four o\u2019clock")), tools=["reset"], ad=BRAND), deck(b(slide("Tea time", "At four o\u2019clock"))), "<p>The words are still there.</p>"),
         practice("Medium", "The wrong green", "<p>Give the shape the theme colour <strong>Dark Teal</strong>, so that it follows the brand.</p>", deck(b(only("Open today", shape("round", 1, 12, 7, 10, 6, "Yes", "green", "deep"))), tools=["fill"], ad=BRAND), deck(b(only("Open today", shape("round", 1, 12, 7, 10, 6, "Yes", "teal", "deep")))), "<p>On this slide it shows as Leaf green.</p>")], tip("keep the old file", "Save a copy before you begin. If somebody asks for an old picture or a number, you still have it.")))

KR = {"fo": "arial", "f": ["arial"], "logo": "kflogo", "at": AT, "min": 18, "fills": ["teal", "white"]}
KPAL = [["River", "#0b4f6c"], ["Orange", "#c2410c"], ["Sun", "#f2b84b"]]
KBAD = {"pal": KPAL, "brd": KR, "bt": "#f2b84b", "lays": [{**PH, "n": "Before and After"}], "pr": {}}
KA = "fo:arial"
KF = [{**first("We clean your office at night", "Kingfisher Cleaning Company"), "skin": KA}, {**slide([{"t": "What we do", "look": "f:comic"}], {"t": "Floors, windows and kitchens", "look": "f:comic s:14"}, {"t": "Five nights a week", "look": "f:comic s:14"}), "skin": KA, "pics": [{"pic": "kflogo", "x": 3, "y": 13, "w": 10, "h": 4, "alt": "Kingfisher logo"}]},
      {**only("Our three teams", *tiles("North", "Centre"), shape("round", 3, 22.13, 8, 9, 5, "South", "red", "deep")), "skin": KA, "pics": [*tiles("North", "Centre"), shape("round", 3, 22.13, 8, 9, 5, "South", "red", "deep"), {"pic": "kflogo", "x": AT[0], "y": AT[1], "w": 4, "h": 4, "alt": "Kingfisher logo"}]}, lay({**slide(""), "skin": KA, "pics": [{"pic": "kflogo", "x": AT[0], "y": AT[1], "w": 4, "h": 4, "alt": "Kingfisher logo"}]}, {**PH, "n": "Before and After"})]
KFX = [KF[0], {**slide("What we do", "Floors, windows and kitchens", "Five nights a week"), "skin": KA}, only("Our three teams"), slide("")]
S.lesson("section-2-quiz-and-project", "Section 2 Quiz and Project", "Test yourself, then bring the slides of a cleaning company on brand.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>follow a brand guide</li><li>choose colours that people can read</li><li>clean up and embed fonts</li><li>lock objects and write prompts</li><li>build a template and repair old files</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("What is the clear space of a logo?", ["Empty space around it", "The space on the hard disk", "A white logo", "The last slide"], "Nothing may stand in it: no words, no pictures, no edges."),
    q("A colour has a contrast of 3.2 : 1 with white. What is it good for?", ["Big titles, but not normal text", "All text", "Nothing at all", "Only for notes"], "Big text needs 3 : 1. Normal text needs 4.5 : 1."),
    q("Prompt text shows in the slide show when the box is empty.", False, "It shows only while you edit."),
    q("Which command takes away formats that people made by hand?", ["Reset", "Undo", "Lock", "Embed fonts"], "The slide gets the look of its layout again, and the words stay."),
    q("You type with a font that the client does not have. What helps?", ["Embed the font in the file", "Lock the text", "Use capitals", "Save it two times"], "Then the font travels inside the file, if its licence allows it."),
    q("Where does a logo belong that is on every slide?", ["On the slide master", "In the prompt text", "In the Selection Pane", "In the notes master"], "You place it once, and it is everywhere."),
    fill("Complete the repair in the right order.", ["1. [[Theme]]", "2. [[Reset]]", "3. Replace [[Fonts]]", "4. [[Logo]]", "5. Look at every [[slide]]"], ["Print", "video"], "The first two steps do most of the work."),
    task("Project: Kingfisher Cleaning Company", "<p>A cleaning company has new rules: titles in <strong>River #0b4f6c</strong>, shapes in <strong>Orange #c2410c</strong>, the font <strong>Arial</strong>, and the logo <strong>4 x 4 cm, top right</strong> on every slide.</p><ol><li>Set the two brand colours. [2]</li><li>Bring slides 1 to 4 on brand: the logo on slides 1 and 2, the text of slide 2, and the fill of <strong>South</strong> on slide 3 (Dark Teal is the theme colour). [4]</li><li>Lock the logo on slide 3. [1]</li><li>Layout <strong>Before and After</strong>: write a prompt for the title with the word <strong>clean</strong>, and one for the text with the word <strong>lines</strong>. At least 3 words each. [2]</li>"
         "<li>Turn on <strong>Embed fonts in the file</strong>. [1]</li><li>Click <strong>Save as Type</strong> and save it as a <strong>PowerPoint Template</strong> with the name <strong>kingfisher</strong>. [2]</li></ol><p>12 marks.</p>",
         deck(*KF, tools=["reset", "font", "fill", "pic"], adv=["brandcolours", "brandcheck", "logo", "lock", "prompt", "fonts", "saveas"], ad=KBAD, types=["potx", "thmx", "pptx"]),
         [adv("The titles are River", key="bt", is_="#0b4f6c"), adv("The shapes are Orange", key="bs", is_="#c2410c"), ex("brand", "The Brand Check finds nothing more"), adv("The logo on slide 3 is locked", key="lk", is_=True, slide=3, of={"pic": "kflogo"}), ex("prompt", "The title has a prompt with the word clean", lay="Before and After", has=["clean"], min=3, **{"in": "Title"}), ex("prompt", "The text has a prompt with the word lines", lay="Before and After", has=["lines"], min=3, **{"in": "Text"}),
          adv("The fonts are embedded", key="ef", is_=True), chk("savedas", "It is saved as a template called kingfisher", "{got}.", t="potx", n="kingfisher")],
         sol(KFX, "[Reset slide 2]", "[Insert Logo, slide 1: 29.3, 0.6]", "[Place Logo, slide 2: 29.3, 0.6]", "[Shape Rounded Rectangle 3, slide 3: Fill Dark Teal]", "[Set Kingfisher logo, slide 3: Lock on]", "[Set presentation: Titles #0b4f6c; Shapes #c2410c; Embed fonts in the file on]", "[Prompt text, Before and After: Title = What did we clean?]", "[Prompt text, Before and After: Text = Where and when? 3 short lines]", "[Save as PowerPoint Template: kingfisher]"),
         "Start with the colours. Then use Brand Check and work through its list.", tip=tip("save last", "Save the template at the very end. A template with one mistake makes a hundred files with this mistake."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Set the colours: <strong>Design</strong> &gt; <strong>Variants</strong> &gt; <strong>More</strong> &gt; <strong>Colors</strong> &gt; <strong>Customize Colors</strong>.</li><li>Put the logo on the slide master and delete it from the slides.</li><li>Use <strong>Reset</strong> and <strong>Replace Fonts</strong>.</li><li>Type the prompts in <strong>View</strong> &gt; <strong>Slide Master</strong>.</li><li>Save the file as a <strong>PowerPoint Template (*.potx)</strong>.</li></ol>", practice=True,
          after="<p>Compare your work with the model answer. It is a .pptx file, so that it opens easily. Fonts are not embedded in it, and the logo is on each slide.</p>"),
])
if __name__ == "__main__":
    S.write()
