"""Builds content/word-igcse/section-2.json (Word for IGCSE ICT, Section 2 House Styles). Run: python3 scripts/make_word_igcse_section2.py
Checked on 26 Dec 2026 against Microsoft support: Customize or create new styles (Create a Style, Create New Style from Formatting, right-click a style > Modify, Format), and for the Styles pane (New Style
button, Style based on, Manage Styles): Michigan Tech, Dummies and MathWorks help pages."""
from make_word_igcse_section1 import MUSEUM, TIP_NAME, FOLDERS
from word_igcse_lib import *

T = {
    "House style": "A set of rules for how all the documents of a company look.",
    "Consistent": "The same everywhere, so that the parts of a document match.",
    "Style specification": "The list of settings that a style must have, such as its font and size.",
    "Serif font": "A font with small feet at the ends of its letters, such as Times New Roman.",
    "Enhancement": "A change that makes text stand out, such as bold, italic or underline.",
    "New Style": "The button that makes a style with a name of your own.",
    "Style based on": "The style that a new style gets its first settings from.",
    "Multiple": "A kind of line spacing where you type the number yourself, such as 1.5 or 1.25.",
    "Paragraph box": "The box with exact alignment, indents and spacing. In a style, open it with Format &gt; Paragraph.",
    "Modify Style": "The box that changes a style. All text with that style changes too.",
    "All caps": "Shows every letter as a capital letter, and keeps the words you typed.",
    "Apply a style": "To give a style to a paragraph.",
    "Formatting by hand": "A look that you give to text yourself, without changing its style.",
    "Styles pane": "The list of styles at the side of the Word window.",
    "Manage Styles": "The box that shows every setting of a style. It is good for evidence.",
}
REM = {
    1: ["A house style makes every document of a company look the same.", "Use styles, not formatting by hand."],
    2: ["Read every column of the style table.", "The word none means that you must turn bold, italic and underline off."],
    3: ["Base the new style on Normal, and type its name exactly.", "Then set everything in the table, one column at a time."],
    4: ["Set alignment and spacing inside the style, with Format &gt; Paragraph.", "Type the numbers from the table. Do not choose the nearest one in the list."],
    5: ["Modify the style, not the text.", "Take away every setting that is not in the table."],
    6: ["Click in the paragraph, then choose the style.", "Check every heading and every paragraph from the first page to the last."],
    7: ["Open the box first, then take the screenshot.", "The name and the settings of the style must be easy to read."],
}
term = cards(T)
LCT = ("LC-Title", "b f:georgia s:24", "al:center ls:1 sb:0 sa:12")
LCS = ("LC-Subhead", "b i f:arial s:14", "ls:1 sb:12 sa:6")
LCB = ("LC-Body", "f:calibri s:11", "al:justify ls:1.5 sa:6")
STY = ["styles", "select"]
RAW = ["Larkmere Clock Museum", *[words_of(q) for q in MUSEUM[1:]]]
NEW = {"path": "Home > Styles (small arrow) > New Style", "win": "Ctrl + Shift + Alt + S (opens the Styles pane)", "note": "The <strong>New Style</strong> button is at the bottom of the Styles pane. Type the name, then set <strong>Style based on</strong> to <strong>Normal</strong>. On a Mac, use <strong>Home</strong> &gt; <strong>Styles Pane</strong> &gt; <strong>New Style</strong>."}
PARA = {"path": "Modify Style > Format > Paragraph", "note": "Set <strong>Line spacing</strong> to <strong>Multiple</strong> and type the number at <strong>At</strong>. Our page shows the same settings in one box."}
MODIFY = {"mouse": "Right-click the style in the Styles gallery, then click <strong>Modify</strong>", "note": "For All caps, choose <strong>Format</strong> &gt; <strong>Font</strong>."}
APPLY = {"path": "Home > Styles", "note": "Click anywhere in the paragraph first. You do not have to select all of it."}
MANAGE = {"path": "Styles pane > Manage Styles > Edit", "note": "Choose the style in the list. The box shows all its settings in words."}
TIP_ALL = tip("every setting counts", "One wrong setting can cost the mark for the style. Go through the table from left to right, and check the box again before you click OK.")
TIP_BASE = tip("click in Normal text first", "Before you make a new style, put your cursor in normal text. Then the box does not start with the look of a heading.")
TIP_LOOK = tip("check at the end", "Click in each heading and each paragraph, and read the style name on the Home tab. One missed paragraph can cost the mark.")
TIP_SHOT = tip("a screenshot that earns the mark", "Show the whole box, with the name of the style and its settings. If the box hides part of the list, move it first.")


def apply_lines(s, style, *starts):
    return s.style(list(starts), style, f"Click in {', '.join('\u201c' + (w if len(w) < 34 else w[:30] + '...') + '\u201d' for w in starts)}. Choose the style {style[0]}.")


def lessons():
    out = []
    B1, B2, B3 = RAW[1], RAW[3], RAW[5]
    made = lambda *st: style_defs(*st)   # noqa: E731

    out.append(lesson(
        "what-a-house-style-is", "What a House Style Is", "Find out why companies use one look for everything, and how styles make it easy.",
        learn("One look for everything",
              "<p>Look at two letters from your school, or two leaflets from a shop. The fonts, the colors and the spacing are probably the same. That is no accident.</p><!--term--><!--term-->",
              terms=[term("House style"), term("Consistent")], image=img("house-style-documents"),
              after="<p>The Larkmere Clock Museum has a house style too. All its style names start with <strong>LC</strong>: LC-Title, LC-Subhead and LC-Body.</p>"),
        quiz("Why does a company use a house style?", ["All its documents look the same", "Its documents have more pages", "Nobody else can open its files", "It makes the text shorter"], "A house style keeps documents consistent, and it saves time."),
        learn("Styles do the work",
              "<p>This page uses the museum's styles.</p><ol><li>Click in <strong>The long hall</strong>. The button <strong>Style</strong> shows its name.</li><li>Click <strong>Modify Style</strong> &gt; <strong>LC-Subhead</strong>. Change the color to <strong>Dark Red</strong> and click <strong>OK</strong>.</li></ol>",
              doc=doc(styled(RAW[0], LCT), styled(B1, LCB), styled(RAW[2], LCS), styled(B2, LCB), styled(RAW[4], LCS), styled(B3, LCB), tools=STY, styles=made(LCT, LCS, LCB)),
              after="<p>Both subheadings changed at once. In a document with fifty subheadings, it would be just as fast.</p>", word=tip("know the reasons", "Theory papers can ask why companies use a house style. Good answers: documents look consistent, people recognize the company, it saves time, and mistakes in the layout are less likely."),
              cheat=cheat(("House style", "The rules for how a company's documents look")), remember=REM[1]),
        predict("The text The long hall has the style LC-Subhead. You change LC-Subhead to 16 pt. What happens?", ["All text with that style is 16 pt", "Only The long hall is 16 pt", "Nothing changes on the page", "All the text on the page is 16 pt"], "A style changes every paragraph that uses it."),
        fill("Complete the sentences.", ["A [[house style]] is a set", "of rules for the look.", "It keeps documents", "[[consistent]]."], ["font size", "longer"], "Styles make it easy to follow the rules."),
        task("Find the mistake: one heading is different",
             "<p>Two subheadings follow the house style. Somebody formatted the third one by hand, and it does not match.</p><p>Give it the style <strong>LC-Subhead</strong>.</p>",
             (d := doc(styled(RAW[2], LCS), styled(B2, LCB), styled(RAW[4], LCS), styled(B3, LCB), p("The garden", "", "b u s:18 c:green"), styled("The garden has a sundial, and entry is free.", LCB), tools=STY, styles=made(LCT, LCS, LCB))),
             "Click in The garden. Open Styles and choose LC-Subhead.", [USED(LCS, "All three subheadings have the style LC-Subhead", RAW[2], RAW[4], "The garden", only=True)], apply_lines(Sol(d), LCS, "The garden")),
        task("Your turn: follow the house style",
             "<p>The styles are ready. Use them on this page.</p><ul><li>First line: <strong>LC-Title</strong></li><li>The two short lines: <strong>LC-Subhead</strong></li><li>The two long paragraphs: <strong>LC-Body</strong></li></ul>",
             (d := doc("Winter Opening", "When we open", "In winter the museum opens at eleven, because the river road is dark in the morning.", "How to find us", "Follow the river from the bridge. The old station is the building with the green clock.", tools=STY, styles=made(LCT, LCS, LCB))),
             "Click in a paragraph, open Styles and choose. You can select two paragraphs at once.",
             [USED(LCT, "The title has LC-Title", "Winter Opening", only=True), USED(LCS, "Both subheadings have LC-Subhead", "When we open", "How to find us", only=True), USED(LCB, "Both paragraphs have LC-Body", "In winter", "Follow the river", only=True)],
             (lambda s: apply_lines(apply_lines(apply_lines(s, LCT, "Winter Opening"), LCS, "When we open", "How to find us"), LCB, "In winter", "Follow the river"))(Sol(d))),
    ))

    out.append(lesson(
        "read-a-style-table", "Read a Style Table", "Turn the words in a style table into settings in Word.",
        learn("Every column is a setting",
              "<p>An exam task gives you the house style in a table. Here is the one for the museum:</p>" + style_table(LCT, LCS, LCB) + "<!--term-->"
              "<p>Read it one row at a time. Each row is one style, and each column is one setting.</p>", terms=[term("Style specification")],
              after="<p>LC-Title, for example, is Georgia, 24 pt, centered and bold, with single line spacing and 12 pt after it.</p>", word=TIP_ALL),
        quiz("Look at a row that says: sans serif, 14 pt, left, bold and italic. Which setting is off?", ["Underline", "Bold", "Italic", "The font size"], "The table does not name underline, so it must be off."),
        learn("Serif, sans serif and none",
              "<p>Some tasks do not name the font. They say <strong>serif</strong> or <strong>sans serif</strong>, and you choose.</p><!--term--><!--term-->",
              terms=[term("Serif font"), term("Enhancement")], image=img("read-a-style-table"),
              doc=doc(p("Georgia is a serif font.", "", "f:georgia s:16"), p("Times New Roman is a serif font too.", "", "f:times s:16"), p("Arial is a sans serif font.", "", "f:arial s:16"), p("Calibri is a sans serif font.", "", "f:calibri s:16"), tools=["select", "font", "biu"]),
              after="<p>Safe choices: <strong>Times New Roman</strong> or <strong>Georgia</strong> for serif, <strong>Arial</strong> or <strong>Calibri</strong> for sans serif.</p>",
              cheat=cheat(("Serif", "Small feet: Times New Roman, Georgia"), ("Sans serif", "No feet: Arial, Calibri"), ("Enhancement: none", "Bold, italic and underline are off")), remember=REM[2]),
        predict("The table says: serif, 12 pt, justified, no enhancement. Which of these is right?", ["Georgia, 12 pt, justified", "Arial, 12 pt, justified", "Georgia, 12 pt, bold, justified", "Georgia, 12 pt, centered"], "Georgia is a serif font. No enhancement means no bold, no italic and no underline."),
        fill("Complete the sentences.", ["Times New Roman is a", "[[serif]] font.", "Bold is an [[enhancement]]."], ["sans serif", "alignment"], "Arial is a sans serif font."),
        task("Find the mistake: check against the table",
             "<p>The style for this line should be: <strong>serif (Georgia), 20 pt, enhancement: italic</strong>. Three settings are wrong.</p><p>Select the line and correct it.</p>",
             (d := doc(p("The Clock Keeper's Diary", "", "b f:arial s:18"), tools=["select", "font", "biu"])), "Look at the font, the size, and at both B and I.",
             [chk("format", "The font is Georgia", "The text is {got}.", para=1, is_={"font": "Georgia"}), chk("format", "The size is 20 pt", "The text is {got}.", para=1, is_={"size": 20}), chk("format", "Italic is on, bold and underline are off", "The text is {got}.", para=1, is_={"italic": True, "bold": False, "underline": False})],
             (lambda s: (s.setp(0, look="i f:georgia s:20"), s.say("Select the line. Choose Georgia and 20.", "Click B to turn bold off. Click I to turn italic on."))[1])(Sol(d))),
        task("Your turn: format from a table",
             "<p>Format these two lines by hand, to practise reading the table. In the next lesson you will do it with styles.</p>" + style_table(("Line 1", "b u f:times s:22", "al:center"), ("Line 2", "f:arial s:13", "al:right")).replace("1.15", "leave it").replace("0 pt", "leave it").replace("8 pt", "leave it"),
             (d := doc("Night at the Museum", p("One Friday every month, from seven to ten", "", "b"), tools=["select", "font", "biu", "align", "styles"])), "Line 2 starts bold, but its table row says none. For a size that is not in the list, click Styles, or choose Modify Style. Here you can use Normal for 13 pt: Modify Style, Normal, Size 13.",
             [chk("format", "Line 1 is Times New Roman, 22 pt, bold and underlined", "Line 1 is {got}.", para=1, is_={"font": "Times New Roman", "size": 22, "bold": True, "underline": True, "italic": False}), chk("paragraph", "Line 1 is centered", "Line 1 is {got}.", para=1, is_={"align": "center"}),
              chk("format", "Line 2 is Arial with no enhancement", "Line 2 is {got}.", para=2, is_={"font": "Arial", "bold": False, "italic": False, "underline": False}), chk("paragraph", "Line 2 is on the right", "Line 2 is {got}.", para=2, is_={"align": "right"})],
             (lambda s: (s.setp(0, t="Night at the Museum", look="b u f:times s:22", f="al:center"), s.setp(1, look="f:arial", f="al:right"), s.say("Select line 1: Times New Roman, 22, B, U, Center.", "Select line 2: Arial, turn B off, Align Right."))[2])(Sol(d))),
    ))
    # Line 2 of the last task: only sizes that are in the list
    out[-1]["steps"][-1]["html"] = out[-1]["steps"][-1]["html"].replace("13 pt", "12 pt")
    out[-1]["steps"][-1]["hint"] = "Line 2 starts bold, but its row in the table says none. So turn Bold off."
    out[-1]["steps"][-1]["doc"]["tools"].remove("styles")

    out.append(lesson(
        "create-a-style", "Create a Style Based on Normal", "Make a new style with the exact name and the settings from the table.",
        learn("The New Style box",
              "<p>Word does not have a style called LC-Title. You make it.</p><!--term--><!--term-->"
              "<ol><li>Click in the first line and click <strong>New Style</strong>.</li><li>Type the name <strong>LC-Title</strong>.</li><li>Leave <strong>Style based on</strong> at <strong>Normal</strong>.</li><li>Choose <strong>Georgia</strong>, <strong>24</strong> and <strong>Bold</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("New Style"), term("Style based on")], image=img("new-style-box"), doc=doc(RAW[0], B1, tools=STY),
              after="<p>The title has the new style now, and the name LC-Title is in the list of styles.</p>", word=NEW, cheat=cheat(("New Style", "Makes a style with a name of your own"), ("Style based on: Normal", "Starts from the plain look"))),
        quiz("The task says: create a style called LC-Body. Which name is right?", ["LC-Body", "LC Body", "Lc-body", "LCBody"], "The name must be the same letter by letter, with the capital letters and the hyphen."),
        learn("What comes from Normal",
              "<p>A new style starts with every setting of the style it is based on. What you do not change, stays.</p>"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>Normal</strong> and change the color to <strong>Blue</strong>. Click <strong>OK</strong>.</li><li>Look at the paragraph. It has the style LC-Body, and LC-Body is based on Normal.</li></ol>",
              image=img("based-on-normal"), doc=doc(B2, p(B3, "st:x-LC-Body sa:6", "f:calibri s:11"), tools=STY, styles={"x-LC-Body": {"l": "f:calibri s:11", "f": "sa:6", "base": "normal"}}),
              after="<p>LC-Body took the new color from Normal, but it kept its own font and size.</p>", word=TIP_BASE, remember=REM[3]),
        predict("Normal has 8 pt after. You make a style based on Normal and change only the font. How much space does it have after it?", ["8 pt", "0 pt", "6 pt", "12 pt"], "The spacing comes from Normal, because you did not change it."),
        fill("Complete the sentences.", ["To make your own style, click", "[[New Style]].", "Set Style based on to", "[[Normal]]."], ["Heading 1", "Replace"], "Type the name exactly as the task shows it."),
        task("Find the mistake: the wrong name",
             "<p>The task asked for a style called <strong>LC-Subhead</strong>: Arial, 14 pt, bold and italic. Somebody made <strong>Lc subhead</strong>.</p><p>Make a style with the right name and settings, and use it for both subheadings.</p>",
             (d := doc(p(RAW[2], "st:x-Lc_subhead", "b i f:arial s:14"), B2, p(RAW[4], "st:x-Lc_subhead", "b i f:arial s:14"), B3, tools=STY, styles={"x-Lc_subhead": {"l": "b i f:arial s:14", "f": ""}})),
             "Click in The long hall first. Then the New Style box starts with the right look, and you only have to correct the name. Set Style based on to Normal.",
             [chk("style_def", "There is a style LC-Subhead with the right look", "The style LC-Subhead {got}.", style="LC-Subhead", is_={"font": "Arial", "size": 14, "bold": True, "italic": True, "underline": False}, base="Normal"), USED(("LC-Subhead", "", ""), "Both subheadings have the style LC-Subhead", RAW[2], RAW[4])],
             (lambda st: apply_lines(Sol(d).say("Click in The long hall. Click New Style.", "Name: LC-Subhead. Style based on: Normal. Check: Arial, 14, Bold, Italic. Click OK."), st, RAW[2], RAW[4]))(("LC-Subhead", "b i f:arial s:14", ""))),
        task("Your turn: two new styles",
             "<p>Create these two styles. Base both on <strong>Normal</strong>.</p><ul><li><strong>TR-Head</strong>: Times New Roman, 18 pt, bold</li><li><strong>TR-Text</strong>: Calibri, 11 pt, no enhancement</li></ul><p>Use <strong>TR-Head</strong> for the first line and <strong>TR-Text</strong> for the paragraph.</p>",
             (d := doc("The river tram", "An electric tram ran beside the river until 1951. One of its bells is now in the museum.", tools=STY)), "Click in the first line, then New Style. Then click in the paragraph and make the second style.",
             [chk("style_def", "TR-Head is Times New Roman, 18 pt, bold", "The style TR-Head {got}.", style="TR-Head", is_={"font": "Times New Roman", "size": 18, "bold": True, "italic": False, "underline": False}, base="Normal"), chk("style_def", "TR-Text is Calibri, 11 pt, no enhancement", "The style TR-Text {got}.", style="TR-Text", is_={"font": "Calibri", "size": 11, "bold": False, "italic": False, "underline": False}, base="Normal"),
              USED(("TR-Head", "", ""), "The first line has TR-Head", "The river tram", only=True), USED(("TR-Text", "", ""), "The paragraph has TR-Text", "An electric tram", only=True)],
             Sol(d).style("The river tram", ("TR-Head", "b f:times s:18", ""), "Click in the first line. New Style: TR-Head, based on Normal, Times New Roman, 18, Bold.").style("An electric tram", ("TR-Text", "f:calibri s:11", ""), "Click in the paragraph. New Style: TR-Text, based on Normal, Calibri, 11.")),
    ))

    out.append(lesson(
        "alignment-and-spacing-in-a-style", "Alignment and Spacing in a Style", "Put the paragraph settings into the style, with exact numbers.",
        learn("More than fonts",
              "<p>A style also knows where the text goes and how much space it has.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>LC-Body</strong>.</li><li>Set <strong>Alignment</strong> to <strong>Justified</strong>, <strong>Line spacing</strong> to <strong>1.5</strong> and <strong>After</strong> to <strong>6</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Paragraph box"), term("Multiple")], image=img("line-spacing-in-points"), doc=doc(p(B1, "st:x-LC-Body", "f:calibri s:11"), p(B2, "st:x-LC-Body", "f:calibri s:11"), tools=STY, styles={"x-LC-Body": {"l": "f:calibri s:11", "f": ""}}),
              after="<p>Both paragraphs changed. You did not have to select anything.</p>", word=PARA, cheat=cheat(("Format > Paragraph", "Alignment and spacing inside a style"), ("Multiple 1.5", "One and a half lines"))),
        quiz("The table says: single line spacing. Which number is that?", ["1", "0", "1.15", "2"], "Single is 1. Word's Normal style often has another number, such as 1.15 or 1.16, so you have to change it."),
        learn("Before and after",
              "<p>The space <strong>before</strong> a subheading is often bigger than the space <strong>after</strong> it. Then the subheading stays close to its own text.</p>"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>LC-Subhead</strong>.</li><li>Set <strong>Before</strong> to <strong>12</strong> and <strong>After</strong> to <strong>6</strong>.</li></ol>",
              doc=doc(styled(B1, LCB), p(RAW[2], "st:x-LC-Subhead sa:12", "b i f:arial s:14"), styled(B2, LCB), p(RAW[4], "st:x-LC-Subhead sa:12", "b i f:arial s:14"), styled(B3, LCB), tools=STY, styles={**made(LCB), "x-LC-Subhead": {"l": "b i f:arial s:14", "f": "sa:12"}}),
              after="<p>Now it is easy to see which text belongs to which subheading.</p>", word=TIP_ALL, remember=REM[4]),
        predict("A style has 0 pt before and 0 pt after. You press Enter between two paragraphs. How much space is between them?", ["No extra space", "One empty line", "8 pt", "One and a half lines"], "Enter starts a new paragraph. The space between paragraphs comes only from Before and After."),
        fill("Complete the sentences.", ["In a style, open Format and", "then [[Paragraph]].", "Double line spacing is", "Multiple [[2]]."], ["Border", "1"], "Single is 1, and one and a half is 1.5."),
        task("Find the mistake: spacing by hand",
             "<p>LC-Body should have <strong>6 pt after</strong> and line spacing <strong>1.5</strong>. Somebody pressed <kbd>Enter</kbd> to make gaps instead.</p><ol><li>Change the style <strong>LC-Body</strong>.</li><li>Delete the empty lines.</li></ol>",
             (d := doc(p(B1, "st:x-LC-Body ls:1 sa:0", "f:calibri s:11"), p("", "st:x-LC-Body ls:1 sa:0"), p(B2, "st:x-LC-Body ls:1 sa:0", "f:calibri s:11"), p("", "st:x-LC-Body ls:1 sa:0"), p(B3, "st:x-LC-Body ls:1 sa:0", "f:calibri s:11"), tools=STY, styles={"x-LC-Body": {"l": "f:calibri s:11", "f": "ls:1 sa:0"}}, marks=True)),
             "Click Modify Style, LC-Body. Then click on each empty line and press Backspace.",
             [chk("style_def", "LC-Body has line spacing 1.5 and 6 pt after", "The style LC-Body {got}.", style="LC-Body", is_={"line": 1.5, "after": 6, "before": 0}), NO_BLANK],
             (lambda s, st: (s.d.__setitem__("paras", [q for q in s.d["paras"] if words_of(q)]), s.say("Click Modify Style, LC-Body. Line spacing 1.5, After 6. Click OK."), s.style([B1, B2, B3], st), s.say("Click on each empty line and press Backspace."))[-1])(Sol(d), ("LC-Body", "f:calibri s:11", "ls:1.5 sa:6"))),
        task("Your turn: finish three styles",
             "<p>The fonts are right already. Add the paragraph settings from the table to the three styles.</p>" + style_table(LCT, LCS, LCB),
             (d := doc(p(RAW[0], "st:x-LC-Title", LCT[1]), p(B1, "st:x-LC-Body", LCB[1]), p(RAW[2], "st:x-LC-Subhead", LCS[1]), p(B2, "st:x-LC-Body", LCB[1]), tools=STY, styles={f"x-{n}": {"l": l, "f": ""} for n, l, _ in (LCT, LCS, LCB)})),
             "Click Modify Style and choose the first style. Go through the table from left to right. Then do the next style.", [DEF(LCT), DEF(LCS), DEF(LCB)],
             Sol(d).style(RAW[0], LCT, "Modify Style, LC-Title: Centered, line spacing 1, After 12.").style(RAW[2], LCS, "Modify Style, LC-Subhead: Left, line spacing 1, Before 12, After 6.").style([B1, B2], LCB, "Modify Style, LC-Body: Justified, line spacing 1.5, After 6.")),
    ))

    WRONG = ("HS-Head", "b u f:times s:16 c:red", "al:right sa:0")
    RIGHT = ("HS-Head", "b ac f:times s:16", "sa:6")
    out.append(lesson(
        "modify-a-style", "Modify a Style to Match the Table", "Change a style so that it has everything in the table, and nothing more.",
        learn("Change the style, not the text",
              "<p>Sometimes the document has a style already, but its settings are wrong. Do not touch the text. Change the style.</p><!--term-->"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>HS-Head</strong>.</li><li>The table says: 16 pt, bold, left. Turn off <strong>Underline</strong>, set the color to <strong>Automatic</strong> and the alignment to <strong>Left</strong>.</li></ol>",
              terms=[term("Modify Style")], doc=doc(styled("Tickets", WRONG), "Adults pay six pounds.", styled("Food", WRONG), "The station cafe opens at noon.", tools=STY, styles=made(WRONG)),
              after="<p>Both headings changed together, because they have the same style.</p>", word=MODIFY, cheat=cheat(("Right-click a style > Modify", "Changes the style everywhere"))),
        quiz("The table does not say anything about color. The style is red. What do you do?", ["Set the color to Automatic", "Leave it red", "Make the text bold", "Delete the style"], "The style should have only what the table says. If the task does not name a color, use Automatic (black)."),
        learn("All caps is a setting",
              "<p>Some tables ask for <strong>all capitals</strong>. Do not type the text again.</p><!--term-->"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>HS-Head</strong> and tick <strong>All caps</strong>.</li><li>Click <strong>OK</strong>. Then open the box again and take the tick away.</li></ol>",
              terms=[term("All caps")], doc=doc(styled("Tickets", ("HS-Head", "b f:times s:16", "sa:6")), "Adults pay six pounds.", tools=STY, styles=made(("HS-Head", "b f:times s:16", "sa:6"))),
              after="<p>The word was always <strong>Tickets</strong>. Only its look changed, so nothing can be typed wrong.</p>", word=tip("compare before you click OK", "Put the task beside the box. Read the table and the box together, setting by setting, and look for something extra."), cheat=cheat(("Format > Font > All caps", "Capital letters as part of the style")), remember=REM[5]),
        predict("A style is bold and italic. The table says: enhancement bold. What must you change?", ["Turn italic off", "Turn bold off", "Turn underline on", "Nothing"], "Bold is right. Italic is not in the table, so it has to go."),
        fill("Complete the sentences.", ["[[Modify]] the style, not the text.", "A setting that is not in the", "table must be [[off]]."], ["Copy", "red"], "Check the enhancement and the color every time."),
        task("Find the mistake: too many settings",
             "<p>Correct the style <strong>HS-Head</strong>, so that it matches this row exactly:</p>" + style_table(RIGHT),
             (d := doc(styled("Tickets", WRONG), "Adults pay six pounds.", styled("Opening times", WRONG), "The museum opens at ten.", tools=STY, styles=made(WRONG))), "Five settings are wrong: underline, all caps, the color, the alignment and the space after.",
             [DEF(RIGHT), chk("style_def", "The color is Automatic", "The style HS-Head {got}.", style="HS-Head", is_={"colour": "Automatic"}), USED(RIGHT, "Both headings still have the style", "Tickets", "Opening times")],
             Sol(d).style(["Tickets", "Opening times"], RIGHT, "Modify Style, HS-Head. Underline off, All caps on, Color Automatic, Alignment Left, After 6. Click OK.")),
        task("Your turn: two styles to correct",
             "<p>Change the two styles so that they match the table. Do not format any text by hand.</p>" + style_table(LCT, ("LC-Body", "f:calibri s:11", "al:justify ls:1.25 sa:6")),
             (d := doc(styled("A Day at the Museum", ("LC-Title", "i f:arial s:24", "sa:12")), styled(B1, ("LC-Body", "i f:calibri s:12", "al:center ls:1 sa:6")), styled(B2, ("LC-Body", "i f:calibri s:12", "al:center ls:1 sa:6")), tools=STY, styles=made(("LC-Title", "i f:arial s:24", "sa:12"), ("LC-Body", "i f:calibri s:12", "al:center ls:1 sa:6")))),
             "Multiple can have two decimals: type 1.25.", [DEF(LCT), DEF(("LC-Body", "f:calibri s:11", "al:justify ls:1.25 sa:6")), USED(LCT, "The title still has LC-Title", "A Day")],
             Sol(d).style("A Day", LCT, "Modify Style, LC-Title: Georgia, Bold on, Italic off, Centered, line spacing 1.").style([B1, B2], ("LC-Body", "f:calibri s:11", "al:justify ls:1.25 sa:6"), "Modify Style, LC-Body: size 11, Italic off, Justified, line spacing 1.25.")),
    ))

    LONG = [styled(RAW[0], LCT), styled(B1, LCB), styled(RAW[2], LCS), styled(B2, LCB), p(RAW[4], "sb:12 sa:6 ls:1", LCS[1]), styled(B3, LCB), "The garden", "The garden has a sundial. On a clear day it is only four minutes wrong."]
    out.append(lesson(
        "apply-styles", "Apply Styles and Find the Wrong Ones", "Give every paragraph its style, and find text that only looks right.",
        learn("Click, then choose",
              "<p>The styles are ready. Now every paragraph needs the right one.</p><!--term-->"
              "<ol><li>Click in the title. Click <strong>Styles</strong> &gt; <strong>LC-Title</strong>.</li><li>Do the same for the rest: <strong>LC-Subhead</strong> for the short line, <strong>LC-Body</strong> for the paragraphs.</li></ol>",
              terms=[term("Apply a style")], doc=doc(RAW[0], B1, RAW[2], B2, tools=STY, styles=made(LCT, LCS, LCB)), after="<p>You do not have to select the whole paragraph. One click in it is enough.</p>", word=APPLY, cheat=cheat(("Click, then choose a style", "The whole paragraph gets it"))),
        quiz("How much text do you have to select before you apply a paragraph style?", ["Nothing: click in the paragraph", "The first word", "Every line of the paragraph", "The whole document"], "A paragraph style always works on the whole paragraph."),
        learn("It only looks right",
              "<p>Two headings can look the same, although only one has the style.</p><!--term-->"
              "<ol><li>Click in <strong>The long hall</strong> and read the button <strong>Style</strong>.</li><li>Click in <strong>The workshop</strong>. What does the button say now?</li></ol>",
              terms=[term("Formatting by hand")], image=img("style-or-by-hand"), doc=doc(*LONG[2:6], tools=STY, styles=made(LCT, LCS, LCB)),
              after="<p>The workshop is <strong>Normal</strong>. If the style changes later, this heading stays as it was.</p>", word=TIP_LOOK, remember=REM[6]),
        predict("A heading was made bold and 14 pt by hand. LC-Subhead changes from 14 pt to 16 pt. What size is the heading?", ["14 pt", "16 pt", "12 pt", "30 pt"], "It does not have the style, so the style cannot change it."),
        fill("Complete the sentences.", ["To see the style, click in the", "paragraph and look at the", "[[Home]] tab.", "Text made bold by hand is still", "[[Normal]]."], ["Insert", "LC-Title"], "Check every paragraph, not only the first page."),
        task("Find the mistake: wrong styles",
             "<p>Three paragraphs have the wrong style, or no style at all. Find them and correct them.</p><p>Subheadings: <strong>LC-Subhead</strong>. Long paragraphs: <strong>LC-Body</strong>.</p>",
             (d := doc(*LONG, tools=STY, styles=made(LCT, LCS, LCB))), "Click in each line and look at the button Style. The workshop looks right, but is it?",
             [USED(LCT, "Only the title has LC-Title", RAW[0], only=True), USED(LCS, "All three subheadings have LC-Subhead", RAW[2], RAW[4], "The garden", only=True), USED(LCB, "All four paragraphs have LC-Body", B1, B2, B3, "The garden has", only=True)],
             (lambda s: (s.setp(7, t="The garden has a sundial. On a clear day it is only four minutes wrong.", look=LCB[1], f="st:x-LC-Body " + LCB[2]), apply_lines(s, LCS, RAW[4], "The garden"), s.say("Click in the last paragraph. Choose the style LC-Body."))[-1])(Sol(d))),
        task("Your turn: style the whole page",
             "<p>Apply the styles to every paragraph.</p><ul><li>Title: <strong>LC-Title</strong></li><li>Three subheadings: <strong>LC-Subhead</strong></li><li>All other text: <strong>LC-Body</strong></li></ul>",
             (d := doc("Clock Repair Day", "Bring your clock", "You can bring one clock or watch. Please do not bring clocks that are taller than you are.", "What it costs", "Looking at your clock is free. If we repair it, you pay only for the new parts.", "Where to go", "Go to the blue door behind the station. There is a bell, and it works.", tools=STY, styles=made(LCT, LCS, LCB))),
             "Tip: press Ctrl + A, give everything LC-Body, and then change the four short lines.",
             [USED(LCT, "The title has LC-Title", "Clock Repair Day", only=True), USED(LCS, "The subheadings have LC-Subhead", "Bring your clock", "What it costs", "Where to go", only=True), USED(LCB, "The paragraphs have LC-Body", "You can bring", "Looking at", "Go to the blue", only=True)],
             (lambda s: apply_lines(apply_lines(apply_lines(s, LCB, "You can bring", "Looking at", "Go to the blue"), LCS, "Bring your clock", "What it costs", "Where to go"), LCT, "Clock Repair Day"))(Sol(d))),
    ))

    out.append(lesson(
        "show-your-styles", "Evidence: Show Your Styles", "Take the screenshots that prove your styles are there and are right.",
        learn("The list of styles",
              "<p>The examiner cannot click in your document. So the task can ask you to show your styles in a <strong>list</strong>, or to show the <strong>settings</strong> of one style.</p><!--term-->"
              "<ol><li>Click the button <strong>Style</strong> to open the list. Do not choose anything.</li><li>Click <strong>Screenshot</strong>.</li></ol>",
              terms=[term("Styles pane")], doc=doc(styled(RAW[0], LCT), styled(B1, LCB), tools=[*STY, "snip"], styles=made(LCT, LCS, LCB)),
              after="<p>In Word, open the Styles pane with the small arrow in the corner of the Styles group.</p>", word={"path": "Home > Styles (small arrow)", "win": "Ctrl + Shift + Alt + S", "note": "Then take the screenshot with <kbd>Windows</kbd> + <kbd>Shift</kbd> + <kbd>S</kbd> and paste it into your Evidence Document."}, cheat=cheat(("Styles pane", "Shows the names of all your styles"))),
        quiz("What does a screenshot of the Styles pane prove?", ["The styles are there, with the right names", "The text has no spelling mistakes", "The file was saved as .docx", "The page has two columns"], "It shows the names. To prove the settings, show the Modify Style box."),
        learn("The settings of one style",
              "<p>To prove the settings, open the box of the style.</p><!--term-->"
              "<ol><li>Click <strong>Modify Style</strong> &gt; <strong>LC-Title</strong>.</li><li>Click <strong>Screenshot</strong> while the box is open.</li><li>Click <strong>Cancel</strong>, because you do not want to change anything.</li></ol>",
              terms=[term("Manage Styles")], doc=doc(styled(RAW[0], LCT), styled(B1, LCB), tools=[*STY, "snip"], styles=made(LCT, LCS, LCB)), after="<p>Some tasks tell you to show the <strong>Manage Styles</strong> box. It has all the settings in one text.</p>", word=MANAGE, cheat=cheat(("Manage Styles", "Shows all the settings of a style")), remember=REM[7]),
        predict("You close the Modify Style box and then take the screenshot. What is missing?", ["The settings of the style", "The text of the document", "The name of the file", "The page number"], "The box must be open. Otherwise the screenshot shows only the page."),
        fill("Complete the sentences.", ["Open the [[box]] first, then take", "the [[screenshot]].", "Paste it into your Evidence", "Document."], ["file", "margin"], "Put a short label under each screenshot."),
        task("Find the mistake: evidence too early",
             "<p>The screenshot was taken before the style was finished: <strong>LC-Subhead</strong> is not italic yet.</p><ol><li>Change <strong>LC-Subhead</strong>: Arial, 14 pt, bold <strong>and italic</strong>.</li><li>Then open its box again and take a <strong>Screenshot</strong>.</li></ol>",
             (d := doc(p(RAW[2], "st:x-LC-Subhead ls:1 sb:12 sa:6", "b f:arial s:14"), B2, tools=[*STY, "snip"], styles={"x-LC-Subhead": {"l": "b f:arial s:14", "f": LCS[2]}})), "Click OK to keep the change. Then open Modify Style once more for the screenshot.",
             [DEF(LCS), SNIP("Modify Style: LC-Subhead", "A screenshot shows the box of LC-Subhead")], Sol(d).style(RAW[2], LCS, "Modify Style, LC-Subhead: turn Italic on. Click OK.").snip("Modify Style: LC-Subhead", "Open Modify Style, LC-Subhead again. Click Screenshot, then Cancel.")),
        task("Your turn: make it and prove it",
             "<ol><li>Create the style <strong>LC-Table</strong>, based on <strong>Normal</strong>: Calibri, 10 pt, left, no enhancement, line spacing 1, 0 pt before and 0 pt after.</li><li>Take a screenshot of its settings: open <strong>Modify Style</strong> &gt; <strong>LC-Table</strong>.</li><li>Take a screenshot of the list <strong>Styles</strong>.</li></ol>",
             (d := doc("Ticket prices", "Adult 6.00", "Child free", tools=[*STY, "snip"], styles=made(LCT, LCS, LCB))), "Click in the line Adult 6.00 and make the style. The space after is 8 in Normal, so type 0.",
             [DEF(("LC-Table", "f:calibri s:10", "ls:1 sa:0"), base="Normal"), SNIP("Modify Style: LC-Table", "A screenshot shows the settings of LC-Table"), SNIP("Styles", "A screenshot shows the list Styles")],
             Sol(d).style("Adult", ("LC-Table", "f:calibri s:10", "ls:1 sa:0"), "New Style: LC-Table, based on Normal, Calibri, 10, Left, line spacing 1, Before 0, After 0.").snip("Modify Style: LC-Table", "Open Modify Style, LC-Table. Click Screenshot, then Cancel.").snip("Styles", "Open Styles. Click Screenshot.")),
    ))

    THT, THH, THB = ("TH-Title", "b f:times s:26", "al:center ls:1 sa:18"), ("TH-Head", "i u f:arial s:15", "ls:1 sb:10 sa:4"), ("TH-Text", "f:calibri s:11", "al:justify ls:1.2 sa:7")
    TREE = ["Sleep in the Trees", "Pinewood has five treehouses in an old forest. Each one is six meters above the ground, and no two are the same.", "Getting up there", "Three houses have stairs, one has a ladder and one has a rope bridge. Tell us if you do not like high places.",
            "What to bring", "Bring a warm sleeping bag and a torch. We give you lamps, water and a basket with breakfast.", "Our neighbors", "Owls, squirrels and one very old badger live near the houses. Please keep food inside, and close your door at night."]
    OLD = ("TH-Head", "b f:times s:18 c:green", "al:center sa:0")
    start = [TREE[0], TREE[1], styled(TREE[2], OLD), TREE[3], styled(TREE[4], OLD), TREE[5], p(TREE[6], "", "b s:18"), TREE[7]]
    out.append(lesson(
        "section-2-quiz-and-exam-task", "Section 2 Quiz and Exam Task", "Check what you know, then set up the house style for Pinewood Treehouses.",
        learn("What you can do now", "<p>You have finished the first seven lessons. Now you can:</p><ul><li>say why companies use a house style</li><li>read a style table: serif, sans serif, points and enhancement</li><li>create a style based on Normal with the exact name</li><li>modify a style so that it has only what the table says</li><li>find text with the wrong style, and show evidence of your styles</li></ul><p>This lesson has a short quiz and an exam-style task.</p>"),
        quiz("What is a house style?", ["Rules for how a company's documents look", "A drawing of a building", "A font with no feet", "A file type for documents"], "It covers things such as fonts, sizes, colors and spacing."),
        quiz("Which font is a serif font?", ["Times New Roman", "Arial", "Calibri", "Verdana"], "Its letters have small feet."),
        true_false("If the table says that the enhancement is none, bold must be off.", True, "True. Italic and underline must be off too."),
        quiz("You make a new style and do not change the spacing. Where does the spacing come from?", ["The style it is based on", "The last document you opened", "The printer", "The size of the page"], "That is why you check every setting, also the ones you did not touch."),
        true_false("A heading that was made bold by hand changes when you modify the heading style.", False, "False. Only text that has the style changes."),
        quiz("Line spacing one and a half lines is ...", ["Multiple 1.5", "Multiple 1", "Multiple 2", "6 pt after"], "Single is 1 and double is 2."),
        quiz("The task wants evidence of the settings of a style. What do you show?", ["The open Modify Style box", "The first page of the document", "The Save As box", "The ruler"], "The box shows the name and the settings together."),
        fill("Complete the sentences.", ["Create the style with", "[[New Style]]. Change it later", "with [[Modify]]."], ["Replace All", "Print"], "Never format the headings by hand."),
        task("Exam task: Pinewood Treehouses",
             "<p>Pinewood is a small company with five treehouses. Its house style is in this table:</p>" + style_table(THT, THH, THB) +
             "<ol><li>Create the styles <strong>TH-Title</strong> and <strong>TH-Text</strong>, based on <strong>Normal</strong>. <em>(4 marks)</em></li><li>The style <strong>TH-Head</strong> is in the document already, but it is wrong. Modify it to match the table. <em>(2 marks)</em></li><li>Apply <strong>TH-Title</strong> to the title, <strong>TH-Head</strong> to the three subheadings and <strong>TH-Text</strong> to all other text. <em>(3 marks)</em></li>"
             "<li>Take a screenshot of the settings of <strong>TH-Text</strong>. <em>(1 mark)</em></li><li>Save the document as <strong>TREEHOUSE</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := doc(*start, tools=[*STY, "snip", "save"], styles=made(OLD), save={"folders": FOLDERS, "name": "Document1"})), "Click in normal text before you click New Style. One subheading only looks like the others: click in each one and read its style. Save last.",
             [DEF(THT, base="Normal"), DEF(THB, base="Normal"), DEF(THH), chk("style_def", "TH-Head has the color Automatic", "The style TH-Head {got}.", style="TH-Head", is_={"colour": "Automatic"}), USED(THT, "The title has TH-Title", TREE[0], only=True), USED(THH, "The three subheadings have TH-Head", *TREE[2::2], only=True), USED(THB, "All other text has TH-Text", *[x[:20] for x in TREE[1::2]], only=True), SNIP("Modify Style: TH-Text", "A screenshot shows the settings of TH-Text"), SAVED("TREEHOUSE")],
             Sol(d).style(TREE[0], THT, f"Click in the title. New Style: TH-Title, based on Normal. {style_steps(THT)}.").style([x[:20] for x in TREE[1::2]], THB, f"Click in the first paragraph. New Style: TH-Text, based on Normal. {style_steps(THB)}. Give the other paragraphs the same style.").style(list(TREE[2::2]), THH, f"Modify Style, TH-Head: {style_steps(THH)}, color Automatic. Click in Our neighbors and choose TH-Head.").snip("Modify Style: TH-Text", "Open Modify Style, TH-Text. Click Screenshot, then Cancel.").save("TREEHOUSE"), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the five steps of the exam task above.</li><li>Open the Styles pane and look for your three styles in the list.</li></ol>", practice=True, after="<p>Compare your document with the model answer. Click in its headings and paragraphs, and look at the styles.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(2, lessons())
