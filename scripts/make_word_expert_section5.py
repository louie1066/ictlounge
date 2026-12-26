"""Builds content/word-expert/section-5.json and notes-5.json (Word Expert, Section 5 One Look for Every Document). Run: python3 scripts/make_word_expert_section5.py
Checked on 26 Dec 2026: Design > Themes (Browse for Themes, Save Current Theme, .thmx), Colors > Customize Colors, Fonts > Customize Fonts, Style Set gallery (Document Formatting) with Save as a New Style Set; Developer > Document Template > Attach and
Automatically update document styles, which writes over styles with the same name, adds the missing ones, and does not bring the theme. On a Mac, own colors and fonts are made in PowerPoint. The page has three accents, Word has six; "Green" and "Blue" are close to Word's sets."""
from word_expert_lib import *

T = {
    "Theme": "A set of colours, fonts and effects for a whole document.",
    "Theme colour": "A colour with a job, such as Accent 1. The theme decides which colour it is.",
    "Colour set": "All the colours of a theme, saved with one name.",
    "Contrast": "How different two colours are. Text needs 4.5 or more.",
    "Hex code": "Six signs that name one exact colour, such as #1F4E79.",
    "Heading font": "The font of the theme for titles and headings.",
    "Body font": "The font of the theme for all the other text.",
    "Theme file": "A file (.thmx) with the colours and fonts. Word, Excel and PowerPoint can use it.",
    "Browse for Themes": "Takes the theme out of another document.",
    "Style set": "A saved look for all the styles of a document.",
    "Attached template": "The template that a document belongs to.",
    "Automatically update document styles": "A tick box: the document takes the styles of its template when you open it.",
}
REM = {
    1: ["Theme colours change with the theme. Standard colours do not.", "Choose colours from the top part of the menu, and fonts with (Headings) or (Body)."],
    2: ["Text needs a contrast of 4.5 or more.", "Give the colour set the name of the company."],
    3: ["One font for headings, one for the text.", "The body font must be easy to read when it is small."],
    4: ["A theme keeps the colours and the fonts together.", "Browse for Themes takes the theme from any document."],
    5: ["A style set changes styles, not words.", "A line without a style does not change."],
    6: ["Attach the template, tick the box, and the styles are new.", "The theme does not come with the template. Take it with Browse for Themes."],
}
term = cards(T)
THW = {"path": "Design > Themes", "note": "Point at a theme, and Word shows it on your page before you click. In the menu <strong>Font Colour</strong>, theme colours are at the top and standard colours are at the bottom."}
COW = {"path": "Design > Colours > Customise Colours", "note": "For an exact colour: click a colour, then <strong>More Colours &gt; Custom</strong>, and type the code in the box <strong>Hex</strong>. Word has six accents, our page has three. On a Mac, make the colours in PowerPoint and save them as a theme."}
FOW = {"path": "Design > Fonts > Customise Fonts", "note": "On a Mac, make the font set in PowerPoint: <strong>View &gt; Slide Master &gt; Fonts &gt; Customise Fonts</strong>. Then save the theme."}
SAW = {"path": "Design > Themes > Save Current Theme", "note": "Leave the folder as it is (Document Themes). Then the theme is in the menu, at the top, under <strong>Custom</strong>. The button <strong>Set as Default</strong> uses the look for all new documents."}
SSW = {"path": "Design > Document Formatting", "note": "Click the small arrow at the end of the row to see all style sets and <strong>Save as a New Style Set</strong>."}
ATW = {"path": "Developer > Document Template > Attach", "note": "Word updates the styles each time you open the document. After the first time, take the tick away. On a Mac: <strong>Tools &gt; Templates and Add-ins</strong>."}
GRC = {"d2": "1B365D", "a1": "1F4E79", "a2": "B45309", "a3": "2E7D32", "hl": "1F4E79"}
GRF = {"h": "georgia", "b": "verdana"}
BASE_ = "p=X.useSet(p,X.SSETS.Default);"
HEADROW = 'p.forEach(q=>{if(q.c&&/^0,/.test(q.c)){q.f=W.changePara(q.f||"",{tz:"a1"});q.m=[[q.t.length,"b c:white"]];}});'
FIX = lambda line: f'{{const i=at({json.dumps(line)});p[i].m=[[p[i].t.length,"s:20 f:arial c:red"]];}}'   # noqa: E731
FOLLOW = lambda line: f'{{const i=at({json.dumps(line)});p[i].m=[[p[i].t.length,"s:20 tc:a1 tf:h"]];}}'   # noqa: E731
th = lambda c="Office", f="Office", name=None: {"name": name or (c if c in ("Office", "Office 2013 - 2022") else "Office"), "c": c, "f": f}   # noqa: E731


def d5(*lines, tools=(), js="", jobs=None, **more):
    return text_doc(*lines, tools=tools, jobs={"th": th(), **(jobs or {})}, js=BASE_ + js, **more)


def TH(**kw):
    out = []
    for k, v in kw.items():
        out.append(ST("th." + k, {"c": f"The colours are {v}", "f": f"The fonts are {v}", "name": f"The theme is {v}"}[k], {"c": "Use Design > Colours.", "f": "Use Design > Fonts.", "name": "Use Design > Themes."}[k], is_=v))
    return out


def lessons():
    out = []
    TB = table([["Day", "Bin"], ["Monday", "blue"], ["Friday", "green"]], [5, 5], head=False)
    A = ["! Welcome", "# The bins", "Put your bins out before 7:00.", *TB, "", "# The lift", "Ten people can use the lift."]
    a2 = d5(*A, tools=("themes",), js=HEADROW)
    a5 = d5(*A, tools=("themes", "tlook"), js=HEADROW + FIX("The lift"), jobs={"th": th("Green")})
    a6 = d5("! Open day", "# When", "Saturday, from 10:00 to 16:00.", "# Where", "House B, flat 12.", tools=("themes", "tlook"), js=FIX("Where"))
    out.append(lesson("what-a-theme-is", "What a Theme Is", "Change all colours and fonts of a document with one click.",
        intro("One click, a new look", "<p>Click on a theme, and the title, the headings, the table and the text change together. How does Word know? The colours in the document have jobs, such as <strong>Accent 1</strong>. The theme says which colour does the job.</p>", [term("Theme"), term("Theme colour")], "what-a-theme-is", THW),
        quiz("What are the three parts of a theme?", ["Colours, fonts and effects", "Text, pictures and tables", "Header, footer and margins", "Bold, italic and underline"], "Effects are the shadows and lines of shapes."),
        learn("Try three themes", ol("Click <strong>Themes</strong> &gt; <strong>Office 2013 - 2022</strong>. What changed?", "Click <strong>Colours</strong> &gt; <strong>Green</strong>. The fonts stay.", "Click <strong>Fonts</strong> &gt; <strong>Georgia</strong>. The colours stay.", "Click <strong>Themes</strong> &gt; <strong>Office</strong>. Both are back."), doc=a2, cheat=cheat(("Themes", "Colours, fonts and effects together"), ("Colours", "Only the colours"), ("Fonts", "Only the fonts")), remember=REM[1]),
        predict("A word has the standard colour Red. You choose another theme. Which colour does the word have?", ["Red", "The new Accent 1", "Black", "No colour"], "Standard colours do not listen to the theme."),
        fill("Complete the sentences.", ["The colours, fonts and effects of a document are its [[theme]].", "A colour that changes with the theme: a [[theme]] colour.", "A colour that never changes: a [[standard]] colour."], ["footer", "header"], "The menu Font Colour has both kinds."),
        task("Find the mistake: one heading does not listen", "<p>The document has the colour set Green. But one heading is red and in Arial.</p>" + ol("Give this heading the theme colour <strong>Accent 1</strong>.", "Give it the theme font <strong>(Headings)</strong>."), a5, "Select the whole heading. Then use Font Colour and Font.", [C("themed", "The heading has the theme colour Accent 1", "Select it and use Font Colour > Theme Colours.", on=["The lift"], tc="a1"), C("themed", "The heading has the heading font of the theme", "Select it and use Font > Theme Fonts.", on=["The lift"], tf="h"), *TH(c="Green")],
             Exp(a5).js(FOLLOW("The lift"), "Select The lift. Click Font Colour > Theme Colours: Accent 1. Click Font > Theme Fonts: (Headings).")),
        task("Your turn: a poster for the open day", ol("Choose the theme <strong>Office 2013 - 2022</strong>.", "Then choose the colours <strong>Green</strong>.", "The heading <strong>Where</strong> does not listen. Repair it as before: Accent 1 and (Headings)."), a6, "First the theme, then the colours. The other way round, the theme changes the colours again.", [*TH(f="Office 2013 - 2022", c="Green"), C("themed", "Where has the theme colour Accent 1", "Select it and use Font Colour.", on=["Where"], tc="a1"), C("themed", "Where has the heading font of the theme", "Select it and use Font.", on=["Where"], tf="h")],
             Exp(a6).set("Click Themes > Office 2013 - 2022. Then click Colours > Green.", th=th("Green", "Office 2013 - 2022", "Office 2013 - 2022")).js(FOLLOW("Where"), "Select Where. Click Font Colour > Theme Colours: Accent 1. Click Font > Theme Fonts: (Headings)."))))

    B = ["! Rent day", "# Dates", "The rent day is the first day of the month.", "# Questions", "Come to the office."]
    LIGHT = {**GRC, "a1": "F4B183"}
    b2 = d5(*B, tools=("themes",))
    b5 = d5(*B, tools=("themes",), jobs={"cset": {"GR Colours": LIGHT}, "th": th("GR Colours")})
    b6 = d5(*B, tools=("themes",))
    out.append(lesson("your-own-color-set", "Your Own Colour Set, with Contrast That Passes", "Save the colours of your company, and check that everybody can read them.",
        intro("Our blue is not Word\u2019s blue", "<p>The logo of Gannet Row Homes has its own blue: <strong>#1F4E79</strong>. We make a colour set, and then every document can have it. But a beautiful colour can be too light for text. So we check the contrast.</p>", [term("Colour set"), term("Hex code"), term("Contrast")], "color-contrast", COW),
        quiz("Which contrast is good enough for normal text?", ["8.6", "1.8", "3.0", "4.0"], "The rule for web pages and good documents is 4.5 or more."),
        learn("Make GR Colours", ol("Click <strong>Colours</strong> &gt; <strong>Customise Colours</strong>.", "Accent 1: type <strong>#FFCC66</strong>. Look at the contrast. It is too light!", "Now type <strong>#1F4E79</strong>. That is good.", "Name: <strong>GR Colours</strong>. Click <strong>Save</strong>. Look at the headings."), doc=b2, cheat=cheat(("Customise Colours", "Make a colour set"), ("#1F4E79", "The code of one colour"), ("4.5", "The smallest contrast for text")), remember=REM[2]),
        predict("You make Accent 1 lighter and lighter. What happens to the contrast with the white page?", ["It goes down", "It goes up", "It stays the same", "It is always 4.5"], "White on white has the contrast 1."),
        fill("Complete the sentences.", ["#1F4E79 is a [[hex]] code.", "Text needs a contrast of [[4.5]] or more.", "Your own colours: Colours > [[Customise]] Colours"], ["1.5", "Delete"], "A hex code has six signs after the #."),
        task("Find the mistake: orange headings", "<p>Tom made the colour set GR Colours. The headings are light orange, and people with weak eyes cannot read them. Change <strong>Accent 1</strong> in GR Colours to <strong>#1F4E79</strong>.</p>", b5, "Colours > Edit GR Colours. (In Word: right-click the set > Edit.)", [C("color_set", "Accent 1 is #1F4E79", "Use Colours > Edit GR Colours.", name="GR Colours", is_={"a1": "1F4E79"}), C("color_set", "All accents are dark enough", "Look at the contrast in the box.", name="GR Colours", pass_=["d2", "a1", "a2", "a3"]), *TH(c="GR Colours")],
             Exp(b5).set("Click Colours > Edit GR Colours. Accent 1: #1F4E79. Click Save.", cset={"GR Colours": GRC})),
        task("Your turn: three colours for the company", ol("Make a colour set with the name <strong>GR Colours</strong>.", "Text/Background - Dark 2: <strong>#1B365D</strong>. Accent 1: <strong>#1F4E79</strong>.", "Accent 2: choose between <strong>#F4B183</strong> and <strong>#B45309</strong>. Take the one that people can read. Accent 3: <strong>#2E7D32</strong>."), b6, "Type both codes for Accent 2 and look at the contrast.", [C("color_set", "Dark 2, Accent 1 and Accent 3 are right", "Compare the codes with the task.", name="GR Colours", is_={"d2": "1B365D", "a1": "1F4E79", "a3": "2E7D32"}), C("color_set", "Accent 2 is the readable one", "One of the two has a contrast under 4.5.", name="GR Colours", is_={"a2": "B45309"}), *TH(c="GR Colours")],
             Exp(b6).set("Click Colours > Customise Colours. Dark 2: #1B365D. Accent 1: #1F4E79. Accent 2: #B45309. Accent 3: #2E7D32. Name: GR Colours. Click Save.", cset={"GR Colours": {**GRC, "hl": "467886"}}, th=th("GR Colours")))))

    CJ = {"cset": {"GR Colours": GRC}, "th": th("GR Colours")}
    c2 = d5(*B, tools=("themes",), jobs=CJ)
    c5 = d5(*B, tools=("themes",), jobs={**CJ, "fset": {"GR Fonts": {"h": "verdana", "b": "impact"}}, "th": th("GR Colours", "GR Fonts")})
    c6 = d5("! House rules", "# At night", "Quiet hours start at 22:00.", "# In the yard", "Please lock your bicycle.", tools=("themes",), jobs=CJ)
    out.append(lesson("your-own-font-set", "Your Own Font Set", "Choose one font for headings and one for the text.",
        intro("Two fonts are enough", "<p>A letter with five fonts looks like an advertisement. A company uses two: one for headings and one for the text. A font set keeps the pair.</p>", [term("Heading font"), term("Body font")], "font-set", FOW),
        quiz("Which part of the document uses the body font?", ["The normal text", "The title", "The headings", "The pictures"], "Titles and headings use the heading font."),
        learn("Make GR Fonts", ol("Click <strong>Fonts</strong> &gt; <strong>Customise Fonts</strong>.", "Heading font: <strong>Georgia</strong>. Body font: <strong>Verdana</strong>. Name: <strong>GR Fonts</strong>. Click <strong>Save</strong>.", "Click <strong>Fonts</strong> &gt; <strong>Arial</strong>, and then <strong>GR Fonts</strong> again. Look at the page each time."), doc=c2, cheat=cheat(("Customise Fonts", "Make a font set"), ("(Headings)", "The heading font of the theme"), ("(Body)", "The body font of the theme")), remember=REM[3]),
        predict("A paragraph has the font \u201cArial\u201d, not \u201c(Body)\u201d. You choose another font set. What happens to it?", ["It stays in Arial", "It gets the new body font", "It gets the heading font", "It is bold"], "A fixed font does not listen to the theme."),
        fill("Complete the sentences.", ["Fonts > [[Customise]] Fonts", "The font for titles: [[heading]] font", "The font for the text: [[body]] font"], ["footer", "colours"], "The names (Headings) and (Body) are at the top of the font menu."),
        task("Find the mistake: a text that shouts", "<p>In GR Fonts the text is in <strong>Impact</strong>. This font is for posters, and it is hard to read. Change the set: heading font <strong>Georgia</strong>, body font <strong>Verdana</strong>.</p>", c5, "Fonts > Edit GR Fonts.", [ST("fset.GR Fonts.h", "The heading font is Georgia", "Use Fonts > Edit GR Fonts.", is_="georgia", says=FN), ST("fset.GR Fonts.b", "The body font is Verdana", "Use Fonts > Edit GR Fonts.", is_="verdana", says=FN), *TH(f="GR Fonts")],
             Exp(c5).set("Click Fonts > Edit GR Fonts. Heading font: Georgia. Body font: Verdana. Click Save.", fset={"GR Fonts": GRF})),
        task("Your turn: fonts for a notice", ol("Make a font set with the name <strong>GR Notice</strong>: headings <strong>Arial</strong>, body <strong>Calibri</strong>.", "The document must use it. The colours stay GR Colours."), c6, "Word uses a new font set at once.", [ST("fset.GR Notice.h", "The heading font is Arial", "Use Fonts > Edit GR Notice.", is_="arial", says=FN), ST("fset.GR Notice.b", "The body font is Calibri", "Use Fonts > Edit GR Notice.", is_="calibri", says=FN), *TH(f="GR Notice", c="GR Colours")],
             Exp(c6).set("Click Fonts > Customise Fonts. Heading font: Arial. Body font: Calibri. Name: GR Notice. Click Save.", fset={"GR Notice": {"h": "arial", "b": "calibri"}}, th=th("GR Colours", "GR Notice")))))

    SETS = {"cset": {"GR Colours": GRC}, "fset": {"GR Fonts": GRF}}
    FROM = {"company.docx": {"theme": {"name": "GR Theme", "c": "GR Colours", "f": "GR Fonts", "cset": GRC, "fset": GRF}}}
    e2 = d5(*B, tools=("themes",), jobs={**SETS, "th": th("GR Colours", "GR Fonts")})
    e5 = d5(*B, tools=("themes",), jobs={**SETS, "thms": {"GR Theme": {"c": "GR Colours", "f": "Office"}}, "th": th("GR Colours", "Office", "GR Theme")})
    e6 = {**d5("! Garden party", "# Food", "Everybody brings a salad.", tools=("themes",)), "from": FROM}
    out.append(lesson("save-a-theme", "Save a Theme and Use It Again", "Keep colours and fonts in one file, for Word, Excel and PowerPoint.",
        intro("The slides look different", "<p>Our letters are blue, but the slides of Mr Ng are orange. He uses PowerPoint. If we save colours and fonts as a <strong>theme file</strong>, he can use the same look with one click.</p>", [term("Theme file"), term("Browse for Themes")], "save-a-theme", SAW),
        quiz("Which programs can use a theme file (.thmx)?", ["Word, Excel and PowerPoint", "Only Word", "Only PowerPoint", "Any web browser"], "That is why a company needs only one."),
        learn("Save GR Theme", ol("This document has GR Colours and GR Fonts. Click <strong>Themes</strong> &gt; <strong>Save Current Theme</strong>.", "File name: <strong>GR Theme</strong>. Click <strong>OK</strong>.", "Choose the theme <strong>Office</strong>. Then open the menu again and choose <strong>GR Theme</strong>."), doc=e2, cheat=cheat(("Save Current Theme", "Make a theme file (.thmx)"), ("Browse for Themes", "Take the theme from another file"), ("Set as Default", "Use this look for all new documents")), remember=REM[4]),
        predict("You save a theme. Then you choose other fonts in your document. Does the theme file change?", ["No, you must save it again", "Yes, at once", "Yes, after you close Word", "Only the colours"], "A saved theme is like a saved file."),
        fill("Complete the sentences.", ["A theme file ends with .[[thmx]]", "Themes > Save [[Current]] Theme", "The theme of another document: [[Browse]] for Themes"], ["docx", "Delete"], "Save with the same name to write over the old one."),
        task("Find the mistake: a theme with the wrong fonts", "<p>Lena saved GR Theme too early. It has GR Colours, but still the Office fonts.</p>" + ol("Choose the fonts <strong>GR Fonts</strong>.", "Save the theme again with the same name, <strong>GR Theme</strong>."), e5, "First the fonts, then Save Current Theme.", [ST("thms.GR Theme.f", "The saved theme has GR Fonts", "Choose the fonts first, and then save the theme again.", is_="GR Fonts"), ST("thms.GR Theme.c", "The saved theme has GR Colours", "Choose the colours first, and then save the theme again.", is_="GR Colours"), *TH(name="GR Theme")],
             Exp(e5).set("Click Fonts > GR Fonts.", th=th("GR Colours", "GR Fonts", "GR Theme")).set("Click Themes > Save Current Theme. File name: GR Theme. Click OK.", thms={"GR Theme": {"c": "GR Colours", "f": "GR Fonts"}})),
        task("Your turn: a summer theme", ol("Take the theme from the file <strong>company.docx</strong>.", "Change only the fonts: <strong>Arial</strong>.", "Save this look as a new theme: <strong>GR Summer</strong>."), e6, "Themes > Browse for Themes.", [ST("thms.GR Summer.c", "GR Summer has GR Colours", "Take the theme from company.docx first.", is_="GR Colours"), ST("thms.GR Summer.f", "GR Summer has the fonts Arial", "Change the fonts before you save.", is_="Arial"), *TH(name="GR Summer")],
             Exp(e6).set("Click Themes > Browse for Themes. Choose company.docx. Click Open.", **SETS, th=th("GR Colours", "GR Fonts", "GR Theme")).set("Click Fonts > Arial.", th=th("GR Colours", "Arial", "GR Theme")).set("Click Themes > Save Current Theme. File name: GR Summer. Click OK.", thms={"GR Summer": {"c": "GR Colours", "f": "Arial"}}, th=th("GR Colours", "Arial", "GR Summer")))))

    R = ["! Report", "# Bins", "We need two more bins.", "# Lift", "The lift is slow.", "## Costs", "A repair costs \u00a3900."]
    f2 = d5(*R, tools=("ssets",))
    f5 = d5("! Report", "# Bins", "We need two more bins.", {"t": "Lift", "look": "b s:16"}, "The lift is slow.", tools=("ssets", "xstyles"), js="p=X.useSet(p,X.SSETS.Centred);", jobs={"sset": "Centred"})
    f6 = d5(*R, tools=("themes", "ssets"), jobs={"cset": {"GR Colours": GRC}})
    out.append(lesson("style-sets", "Style Sets", "Change how all headings look, and keep the words.",
        intro("The theme is right, but the headings are boring", "<p>A theme changes colours and fonts. A <strong>style set</strong> changes more: the size, the space, the place and the background of every style. You see all style sets in the row <strong>Document Formatting</strong>.</p>", [term("Style set")], "style-sets", SSW),
        quiz("What does a style set change?", ["The settings of all the styles", "The words in the headings", "The number of pages in a book", "Only the colours"], "Your words stay the same."),
        learn("Look at four style sets", ol("Click <strong>Style Set</strong> &gt; <strong>Basic (Simple)</strong>.", "Then <strong>Centred</strong>, then <strong>Shaded</strong>.", "Which one is best for a long report? Which one for an invitation?", "Click <strong>Default</strong> to go back."), doc=f2, cheat=cheat(("Style Set", "A look for all styles"), ("Save as a New Style Set", "Keep the look that you have now")), remember=REM[5]),
        predict("One heading is only big and bold. It has the style Normal. You choose the style set Centred. What happens to this heading?", ["It does not become a centred heading", "It is centred", "It gets the style Heading 1", "It is deleted"], "The style set changes Heading 1, and this line does not have it."),
        fill("Complete the sentences.", ["A style set changes the settings of all [[styles]].", "It does not change your [[words]].", "The style sets are on the tab [[Design]]."], ["Home", "pages"], "Themes and style sets work together."),
        task("Find the mistake: one heading stays small", "<p>The report has the style set <strong>Centred</strong>. For a report we want <strong>Basic (Simple)</strong>. And <strong>Lift</strong> is not a real heading.</p>" + ol("Give <strong>Lift</strong> the style <strong>Heading 1</strong>.", "Choose the style set <strong>Basic (Simple)</strong>."), f5, "Click in Lift. Use Styles > Heading 1.", [USED(("Heading 1",), "Lift has the style Heading 1", "Lift", free=True), ST("sset", "The style set is Basic (Simple)", "Use the menu Style Set.", is_="Basic (Simple)")],
             Exp(f5).js('{const i=at("Lift");p=W.giveStyle(p,[p[i]],"h1");}', "Click in Lift. Click Styles > Heading 1.").js("p=X.useSet(p,X.SSETS['Basic (Simple)']);", "Click Style Set > Basic (Simple).").set(None, sset="Basic (Simple)")),
        task("Your turn: a look for reports", ol("Choose the colours <strong>GR Colours</strong>.", "Choose the style set <strong>Shaded</strong>.", "Save it as a new style set: <strong>GR Report</strong>."), f6, "Colours first. Then the headings have the blue of the company.", [*TH(c="GR Colours"), ST("ss.GR Report", "The style set GR Report is saved", "Use Save as a New Style Set."), C("set_like", "GR Report is made from Shaded", "Choose Shaded, and then save the style set again.", name="GR Report", like="Shaded")],
             Exp(f6).set("Click Colours > GR Colours.", th=th("GR Colours")).js("p=X.useSet(p,X.SSETS.Shaded);j.ss={'GR Report':X.setNow(p)};", "Click Style Set > Shaded.").set("Click Style Set > Save as a New Style Set. File name: GR Report. Click OK.", sset="GR Report"))))

    OLD = 'p=X.useSet(p,{title:["b s:24 f:comic c:red","ls:1 sa:4"],h1:["b s:16 f:comic c:red","sb:12 sa:4"]});'
    TPLS = {"title": {"l": "s:28 tc:d2 tf:h", "f": "ls:1 sa:6"}, "h1": {"l": "b s:18 tc:a1 tf:h", "f": "sb:14 sa:4"}}
    AT = {"company.dotx": {"styles": TPLS, "theme": {"name": "GR Theme", "c": "GR Colours", "f": "GR Fonts", "cset": GRC, "fset": GRF}}}
    copyt = "go(X.copyStyles(p," + json.dumps(TPLS) + ',["title","h1"]));'
    OL = ["! Rules for the yard", "# Bicycles", "Lock your bicycle.", "# Playing", "Children can play here until 20:00."]
    g2 = {**d5(*OL, tools=("attach", "themes"), js=OLD), "from": AT}
    g5 = {**d5(*OL, tools=("attach",), js=OLD, jobs={"tpl": {"f": "company.dotx", "auto": False}}), "from": AT}
    g6 = {**d5("! Swimming pool", "# Opening hours", "The pool is open from 8:00 to 20:00.", "# Rules", "No glass near the pool.", tools=("attach", "themes"), js=OLD), "from": AT}
    out.append(lesson("attach-the-company-template", "Attach the Company Template to an Old Document", "Give an old document the styles of a template.",
        intro("A document from 2019", "<p>A template is good for new documents. But we have 200 old ones, with red headings in Comic Sans. We <strong>attach</strong> the template company.dotx to an old document. Then it takes the styles.</p>", [term("Attached template"), term("Automatically update document styles")], "attach-a-template", ATW),
        quiz("You attach a template but do not tick the box. What happens to the styles in the document?", ["Nothing", "They are new", "They are deleted", "They are all Normal"], "The document belongs to the template now, but it keeps its old styles."),
        learn("An old document gets new styles", ol("Click <strong>Document Template</strong>. Choose <strong>company.dotx</strong>.", "Tick <strong>Automatically update document styles</strong>. Click <strong>OK</strong>.", "The headings are better, but the blue is not our blue. The theme did not come.", "Click <strong>Themes</strong> &gt; <strong>Browse for Themes</strong> &gt; company.dotx. Now it is right."), doc=g2, cheat=cheat(("Document Template", "Attach a template"), ("Automatically update", "Take the styles of the template"), ("Browse for Themes", "Take the theme too")), remember=REM[6]),
        predict("The tick stays in the box. You change Heading 1 in this document only, save and close it. Tomorrow you open it. Which Heading 1 do you see?", ["The one from the template", "Your own one", "No heading", "Both"], "Word updates the styles each time. So take the tick away after the first time."),
        fill("Complete the path.", ["[[Developer]] tab > Document Template", "> [[Attach]] > choose the file", "> tick Automatically [[update]] document styles"], ["Delete", "Mailings"], "You switched on the tab Developer in Section 1."),
        task("Find the mistake: attached, but still red", "<p>Tom attached company.dotx. The document is still red and in Comic Sans. What did he forget?</p>", g5, "Open Document Template and look at the tick box.", [ST("tpl", "The template is attached, and the box has a tick", "Open Document Template and tick the box.", is_={"f": "company.dotx", "auto": True}), ST("tplup", "The styles are updated", "Tick the box and click OK.", is_="company.dotx"), C("themed", "The headings have the colour of the theme", "The styles are not updated yet.", on=["Bicycles", "Playing"], tc="a1")],
             Exp(g5).js(copyt, "Click Document Template. Tick Automatically update document styles. Click OK.").set(None, tpl={"f": "company.dotx", "auto": True}, tplup="company.dotx")),
        task("Your turn: the notice at the pool", ol("Attach <strong>company.dotx</strong> and update the styles.", "Take the theme from company.dotx too."), g6, "Two steps: Document Template, then Browse for Themes.", [ST("tplup", "The styles come from company.dotx", "Attach the template and tick the box.", is_="company.dotx"), *TH(name="GR Theme"), C("themed", "The headings have the colour of the theme", "The styles are not updated yet.", on=["Opening", "Rules"], tc="a1")],
             Exp(g6).js(copyt, "Click Document Template. Choose company.dotx. Tick Automatically update document styles. Click OK.").set(None, tpl={"f": "company.dotx", "auto": True}, tplup="company.dotx").set("Click Themes > Browse for Themes. Choose company.dotx. Click Open.", **SETS, th=th("GR Colours", "GR Fonts", "GR Theme")))))

    IC = {"d2": "3B2A1E", "a1": "7A3E1D", "a2": "4A6B3A", "a3": "8A4B14", "hl": "467886"}
    IF = {"h": "times", "b": "calibri"}
    I = ["! Furniture repairs", "# What we do", "We repair chairs, tables and old cupboards. Bring a photo or the piece itself.", "# Prices", *table([["Work", "Price"], ["New chair leg", "\u00a325"], ["New table top", "\u00a3140"]], [6, 4], head=False), "", "# Where we are", "Behind the old mill. Free parking."]
    h = d5(*I, tools=("themes", "tlook", "ssets"), save=sv("Repairs"), js=HEADROW + FIX("Prices"))
    sol = Exp(h).set("Click Colours > Customise Colours. Dark 2: #3B2A1E. Accent 1: #7A3E1D. Accent 2: #4A6B3A. Accent 3: #8A4B14. Name: Ironbark Colours. Click Save.", cset={"Ironbark Colours": IC}, th=th("Ironbark Colours")).set("Click Fonts > Customise Fonts. Heading font: Times New Roman. Body font: Calibri. Name: Ironbark Fonts. Click Save.", fset={"Ironbark Fonts": IF}, th=th("Ironbark Colours", "Ironbark Fonts")) \
        .set("Click Themes > Save Current Theme. File name: Ironbark. Click OK.", thms={"Ironbark": {"c": "Ironbark Colours", "f": "Ironbark Fonts"}}, th=th("Ironbark Colours", "Ironbark Fonts", "Ironbark")).js(FOLLOW("Prices"), "Select Prices. Click Font Colour > Theme Colours: Accent 1. Click Font > Theme Fonts: (Headings).").js("p=X.useSet(p,X.SSETS['Basic (Simple)']);", "Click Style Set > Basic (Simple).").set(None, sset="Basic (Simple)").save("IRONBARK LOOK", folder="Shared")
    out.append(lesson("section-5-quiz-and-project", "Quiz and Project: Ironbark Furniture Repairs", "Six quick questions, then you make the look of a small company.",
        quiz("You want new colours, but the same fonts. Where do you click?", ["Design > Colours", "Design > Themes", "Design > Fonts", "Home > Styles"], "Themes changes both."),
        true_false("A standard colour changes when you change the theme.", False, "Only theme colours change."),
        quiz("Which contrast is too low for text?", ["2.3", "5.0", "8.6", "12.1"], "Text needs 4.5 or more."),
        true_false("PowerPoint can use a theme that you saved in Word.", True, "A .thmx file works in Word, Excel and PowerPoint."),
        quiz("A document has a new template, but its colours are still wrong. What did not come with the template?", ["The theme", "The styles", "The text", "The Developer tab"], "Use Browse for Themes."),
        quiz("What does a style set change?", ["The settings of the styles", "The words", "The language", "The file name"], "It is a look for all styles at once."),
        {**task("Project: a look for Ironbark", "<p><strong>14 marks.</strong> Ironbark Furniture Repairs wants its own look.</p>" + ol("Colour set <strong>Ironbark Colours</strong>: Dark 2 <strong>#3B2A1E</strong>, Accent 1 <strong>#7A3E1D</strong>, Accent 3 <strong>#8A4B14</strong>. For Accent 2, choose the readable one: <strong>#C9A66B</strong> or <strong>#4A6B3A</strong>. (4)", "Font set <strong>Ironbark Fonts</strong>: headings <strong>Times New Roman</strong>, body <strong>Calibri</strong>. (2)", "Save the theme: <strong>Ironbark</strong>. (2)", "The heading <strong>Prices</strong> does not listen to the theme. Repair it: Accent 1 and (Headings). (2)", "Style set <strong>Basic (Simple)</strong>. (2)", "Save as <strong>IRONBARK LOOK</strong> in <strong>Shared</strong>. (2)"),
             h, "Colours and fonts first, then the theme. Repair Prices before you choose the style set.", [C("color_set", "Ironbark Colours has the right codes", "Compare the codes with the task.", name="Ironbark Colours", is_={"d2": "3B2A1E", "a1": "7A3E1D", "a3": "8A4B14"}), C("color_set", "All its colours can be read", "Look at the contrast of Accent 2.", name="Ironbark Colours", pass_=["d2", "a1", "a2", "a3"]), ST("fset.Ironbark Fonts.h", "The heading font is Times New Roman", "Use Fonts > Edit.", is_="times", says=FN), ST("fset.Ironbark Fonts.b", "The body font is Calibri", "Use Fonts > Edit.", is_="calibri", says=FN),
             ST("thms.Ironbark", "The theme Ironbark has both", "Choose the colours and fonts, and then save the theme again.", is_={"c": "Ironbark Colours", "f": "Ironbark Fonts"}), C("themed", "Prices listens to the theme", "Give it a theme colour and a theme font.", on=["Prices"], tc="any", tf="h"), ST("sset", "The style set is Basic (Simple)", "Use the menu Style Set.", is_="Basic (Simple)"), SAVED("IRONBARK LOOK", folder="Shared")], sol)},
        learn("What you can do now", "<p>You make colour sets, font sets, themes and style sets, and you give old documents the look of the company.</p><p>Next: building blocks. You write a text once and use it again with one key.</p>", word=tip("a theme", "Read the order in the task. If you save the theme before you change the fonts, the saved theme is wrong. Change everything first, and save last."))))
    return out


FN = {"aptos": "Aptos", "arial": "Arial", "calibri": "Calibri", "georgia": "Georgia", "impact": "Impact", "times": "Times New Roman", "verdana": "Verdana", "comic": "Comic Sans MS"}


def notes():
    N = ["! Notice", "# The yard", "The yard is closed today."]
    a, b, c, e, f = (d5(*N, tools=(t,)) for t in ("themes", "themes", "themes", "themes", "ssets"))
    TPLS = {"h1": {"l": "b s:18 tc:a1 tf:h", "f": "sb:14 sa:4"}}
    g = {**d5(*N, tools=("attach",)), "from": {"company.dotx": {"styles": TPLS}}}
    return [
        note("what-a-theme-is", "Themes", "<p>Colours, fonts and effects for a whole document.</p>", [term("Theme"), term("Theme colour")], ["Click <strong>Design &gt; Themes</strong>.", "Choose one. The page changes."], THW, ["what-a-theme-is"], ("Another theme", "<p>Choose <strong>Office 2013 - 2022</strong>.</p>", a, ["Colours and fonts change together."]), [("Standard colours for headings", "They do not change with the theme.", "Choose theme colours")], ("Change the theme", "<p>Do the example.</p>", a, Exp(a).set("Themes > Office 2013 - 2022.", th=th("Office 2013 - 2022", "Office 2013 - 2022"))), REM[1]),
        note("your-own-color-set", "A colour set", "<p>The colours of your company, with a contrast of 4.5 or more.</p>", [term("Colour set"), term("Hex code"), term("Contrast")], ["Click <strong>Colours &gt; Customise Colours</strong>.", "Type the codes.", "Give the set a name."], COW, ["color-contrast"], ("GR Colours", "<p>Make <strong>GR Colours</strong> with Accent 1 <strong>#1F4E79</strong>.</p>", b, ["The headings use Accent 1."]), [("Light colours for text", "Many people cannot read them.", "Check the contrast")], ("Make the set", "<p>Do the example.</p>", b, Exp(b).set("Colours > Customise Colours. Accent 1: #1F4E79. Name: GR Colours.", cset={"GR Colours": {**GRC}}, th=th("GR Colours"))), REM[2]),
        note("your-own-font-set", "A font set", "<p>One font for headings, one for the text.</p>", [term("Heading font"), term("Body font")], ["Click <strong>Fonts &gt; Customise Fonts</strong>.", "Choose two fonts.", "Give the set a name."], FOW, ["font-set"], ("GR Fonts", "<p>Headings Georgia, body Verdana.</p>", c, ["The page uses it at once."]), [("Five fonts on a page", "It looks like an advertisement.", "Two fonts are enough")], ("Make the set", "<p>Do the example.</p>", c, Exp(c).set("Fonts > Customise Fonts. Georgia, Verdana. Name: GR Fonts.", fset={"GR Fonts": GRF}, th=th("Office", "GR Fonts"))), REM[3]),
        note("save-a-theme", "Save a theme", "<p>A .thmx file for Word, Excel and PowerPoint.</p>", [term("Theme file"), term("Browse for Themes")], ["Choose the colours and the fonts.", "Click <strong>Themes &gt; Save Current Theme</strong>."], SAW, ["save-a-theme"], ("A green theme", "<p>Colours Green, then save the theme as <strong>Garden</strong>.</p>", e, ["It is in the menu Themes now."]), [("Saving before the fonts are right", "The file keeps the old fonts.", "Change first, save last")], ("Save it", "<p>Do the example.</p>", e, Exp(e).set("Colours > Green. Themes > Save Current Theme: Garden.", th=th("Green", "Office", "Garden"), thms={"Garden": {"c": "Green", "f": "Office"}})), REM[4]),
        note("style-sets", "Style sets", "<p>A look for all the styles.</p>", [term("Style set")], ["Click <strong>Design</strong>.", "Choose a style set in the row <strong>Document Formatting</strong>."], SSW, ["style-sets"], ("Shaded headings", "<p>Choose <strong>Shaded</strong>.</p>", f, ["The words stay the same."]), [("A heading without a style", "It does not change.", "Give it Heading 1 first")], ("Change the set", "<p>Do the example.</p>", f, Exp(f).js("p=X.useSet(p,X.SSETS.Shaded);", "Style Set > Shaded.").set(None, sset="Shaded")), REM[5]),
        note("attach-the-company-template", "Attach a template", "<p>An old document takes the styles of a template.</p>", [term("Attached template"), term("Automatically update document styles")], ["Click <strong>Developer &gt; Document Template &gt; Attach</strong>.", "Tick the box.", "Click <strong>OK</strong>.", "Take the tick away when the styles are right."], ATW, ["attach-a-template"], ("New headings", "<p>Attach <strong>company.dotx</strong> and update the styles.</p>", g, ["The theme does not come with it."]), [("No tick in the box", "The styles stay old.", "Tick it once")], ("Attach it", "<p>Do the example.</p>", g, Exp(g).js("go(X.copyStyles(p," + json.dumps(TPLS) + ',["h1"]));', "Document Template > company.dotx > tick the box > OK.").set(None, tpl={"f": "company.dotx", "auto": True})), REM[6]),
    ]


if __name__ == "__main__":
    write_section(5, lessons())
    write_notes(5, "Section 5 Notes: One Look for Every Document", "Notes for Word Expert Section 5: themes, colour sets with good contrast, font sets, theme files, style sets and attached templates, with practice tasks.", notes())
