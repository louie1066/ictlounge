"""Builds content/word-expert/section-3.json and notes-3.json (Word Expert, Section 3 Find, Replace and Paste). Run: python3 scripts/make_word_expert_section3.py
Checked on 26 Dec 2026: Microsoft's list of wildcards (? * [ ] [!x-z] { } @ < > \\ ( ) \\n), ^p does not work with wildcards (use ^13), wildcard searches always look at capitals and find the shortest text; Control the formatting when you paste text
(Keep Source Formatting, Merge Formatting, Use Destination Styles, Keep Text Only, the four default settings)."""
from word_expert_lib import *

T = {
    "Special character": "A code for a character that you cannot type in the box, such as ^p for Enter.",
    "Paragraph mark": "The sign at the end of a paragraph. Its code is ^p.",
    "Wildcard": "A sign that stands for other characters, such as ? for one character.",
    "Use wildcards": "The tick box that turns the wildcards on. Then Word also looks at capital letters.",
    "Set": "Characters in [ ]. Word finds one of them.",
    "Range": "A set from one character to another, such as [0-9].",
    "Count": "A number in { }. It says how many times the character before it comes.",
    "Group": "A part of the pattern in ( ). Word remembers it.",
    "\\1 and \\2": "The first and the second group. You use them in Replace with.",
    "Format to find": "Word looks for a look or a style, with or without words.",
    "Keep Source Formatting": "The text keeps the look that it had where you copied it.",
    "Merge Formatting": "The text gets the look of your document. Bold and italic words stay so.",
    "Use Destination Styles": "The text keeps its style names, but they look as in your document.",
    "Keep Text Only": "Only the letters come. All formats and pictures are gone.",
    "Default paste": "What Ctrl + V does when you do not choose.",
}
REM = {
    1: ["^p is Enter and ^t is Tab.", "To delete empty lines, replace ^p^p with ^p. Do it again until nothing is found."],
    2: ["Tick Use wildcards first.", "? is one character. * is any number of characters, so test it with Find All."],
    3: ["[ ] says which characters. { } says how many.", "With wildcards, write ^13 and not ^p in Find what."],
    4: ["Put ( ) around each part that you want to keep.", "Use \\1 and \\2 in Replace with. Text without brackets is gone."],
    5: ["You can find a format without any words.", "Give text a style, not only a look. Then you can change it later in one place."],
    6: ["For text from a website, Merge Formatting or Keep Text Only is best.", "Set your default paste once, and Ctrl + V does it for you."],
}
term = cards(T)
FXW = {"path": "Home > Editing > Replace > More > Special", "win": "Ctrl + H", "mac": "Control + H", "note": "The menu <strong>Special</strong> has all the codes. Click <strong>Find In &gt; Main Document</strong> on the tab Find to see all the places at once."}
WLW = {"path": "Home > Editing > Replace > More > Use wildcards", "win": "Ctrl + H", "mac": "Control + H", "note": "Under the box Find what, you see \u201cOptions: Use Wildcards\u201d. Word keeps this tick for the next search, so take it away when you are done."}
FMW = {"path": "Home > Editing > Replace > More > Format > Font or Style", "note": "First click in the box, then choose the format. It is under the box. <strong>No Formatting</strong> takes it away again."}
PAW = {"path": "Home > Paste (the small arrow)", "win": "Ctrl + V, then Ctrl", "mac": "Command + V", "note": "The defaults: <strong>File &gt; Options &gt; Advanced &gt; Cut, copy, and paste</strong>. On a Mac: <strong>Word &gt; Preferences &gt; Edit</strong>."}
FX = ("findx",)


def d3(*lines, tools=FX, **more):
    return text_doc(*lines, tools=tools, page=None, **more)


def lessons():
    out = []
    a2 = ["Ana Silva\t12A", "", "Ben Cole\t14C", "", "", "Dina Haddad\t9B"]
    a5 = ["Bring your key,\u000byour papers\u000band a pen.", "The office is in house A."]
    a6 = ["Bins", "", "Put the blue bin out on Monday.", "", "Put the green bin out on Friday.", "Glass\tMonday", "Paper\tFriday"]
    out.append(lesson("special-characters", "Special Characters: ^p, ^t and Friends", "Find what you cannot see: Enter, Tab and line breaks.",
        intro("Press Delete two hundred times?", "<p>Lena copied a list of residents from an e-mail. There is an empty line after each name. She could delete them one by one. Or she asks Word to find two Enters and replace them with one.</p>", [term("Special character"), term("Paragraph mark")], "special-characters", FXW),
        quiz("What does the code ^p^p find?", ["Two paragraph marks: an empty line", "The letters pp", "Two pages", "Two tabs"], "One ends the line with text, and the other one is the empty line."),
        learn("Clean the list", ol("Click \u00b6 to see the marks.", "Click <strong>Find and Replace</strong>. Find what: <code>^p^p</code>. Replace with: <code>^p</code>. Click <strong>Replace All</strong>.", "There is still an empty line. Click <strong>Replace All</strong> again.", "Now replace <code>^t</code> with <code>, flat </code> (with a space at the end)."), doc=d3(*a2), cheat=cheat(("^p", "Enter"), ("^t", "Tab"), ("^l", "Line break"), ("^&", "What was found")), remember=REM[1]),
        predict("You replace ^p with nothing in the whole document. What happens?", ["All the text is one long paragraph", "The text is gone", "Only the empty lines go", "Nothing"], "Without paragraph marks there are no paragraphs. Click Undo!"),
        fill("Which code is it?", ["Enter: [[^p]]", "Tab: [[^t]]", "Any digit: [[^#]]"], ["^x", "^2"], "You can click the codes under Special."),
        task("Find the mistake: lines that are not lines", "<p>Somebody pressed Shift + Enter to make lines. In a wide letter, the text stops in the middle. Make one normal sentence: replace every <strong>line break</strong> with a <strong>space</strong>.</p>", d3(*a5), "The code of a line break is ^l, with a small L.", [LINES("Bring your key, your papers and a pen.", a5[1])],
             Exp(d3(*a5)).fx("^l", " ", note="Type one space in the box Replace with.")),
        task("Your turn: a neat notice", ol("Delete the empty lines.", "Replace each <strong>tab</strong> with a colon and a space: <code>: </code>"), d3(*a6), "Two searches. The first one is ^p^p.", [LINES("Bins", a6[2], a6[4], "Glass: Monday", "Paper: Friday"), C("replaced", "You used Replace All", "Use Find and Replace, not the Delete key.")],
             Exp(d3(*a6)).fx("^p^p", "^p").fx("^t", ": "))))

    b2 = ["The grey door is for house A.", "The grey door is for house B.", "The rent (see page 4) is \u00a3450.", "The deposit (see page 6) is \u00a3300.", "You can rent a parking place."]
    b5 = ["Pay the rent on the first day.", "Our parents live here too.", "The rent is \u00a3450."]
    b6 = ["Flat 1A [free] has two rooms.", "Flat 2C [let] has one room.", "Flat 3B [free] has three rooms.", "Send an email or an e mail to us."]
    out.append(lesson("wildcards", "Wildcards: ? * @ < >", "Find words that are almost the same.",
        intro("gray or grey?", "<p>Two people wrote the house rules. One writes gray, the other one grey. A wildcard finds both with one search: <code>gr?y</code>.</p>", [term("Wildcard"), term("Use wildcards")], "wildcards", WLW),
        quiz("Which words does c?t find?", ["cat and cut, but not coat", "cat, cut and coat", "only c?t", "every word with c"], "? is exactly one character."),
        learn("Try four patterns", ol("Tick <strong>Use wildcards</strong>. Find what: <code>gr?y</code>. Click <strong>Find All</strong>. How many?", "Find <code>\\(*\\) </code> with a space at the end. The \\ says: a real bracket, please. What is yellow now?", "Leave Replace with empty and click <strong>Replace All</strong>.", "Find <code>&lt;rent&gt;</code>. It finds only the whole word."), doc=d3(*b2), cheat=cheat(("?", "One character"), ("*", "Any number of characters"), ("@", "One or more of the character before it"), ("<  >", "Start and end of a word"), ("\\", "The next sign is a normal character")), remember=REM[2]),
        predict("Your text has one ( and no ) in this paragraph. The next ) is on page 9. You search for \\(*\\). What is found?", ["Everything up to page 9", "Nothing", "Only the bracket", "One word"], "A * goes on over paragraphs until it finds the next part. So click Find All first."),
        fill("Complete the patterns.", ["organise and organize: organi[[?]]e", "words that start with un: [[<]]un", "words that end in ing: ing[[>]]"], ["#", "&"], "These signs work only with Use wildcards."),
        task("Find the mistake: parents and prices", "<p>Tom wanted to change the word <strong>rent</strong> to <strong>price</strong>. His first try gave \u201cpapricess\u201d instead of parents! Do it right: only the whole word.</p>", d3(*b5), "Put < and > around the word, and tick Use wildcards.", [LINES("Pay the price on the first day.", "Our parents live here too.", "The price is \u00a3450."), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)],
             Exp(d3(*b5)).fx("<rent>", "price", w=True)),
        task("Your turn: tidy up the flat list", ol("Take away every note in square brackets, such as <strong>[free]</strong>, with the space before it. One Replace All is enough.", "Write <strong>email</strong> in both places: <code>e?mail</code> finds only one of them."), d3(*b6), "In the first pattern, write \\[ and \\] for real brackets, and * between them. Start with a space.", [LINES("Flat 1A has two rooms.", "Flat 2C has one room.", "Flat 3B has three rooms.", "Send an email or an email to us."), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)],
             Exp(d3(*b6)).fx(" \\[*\\]", "", w=True).fx("e?mail", "email", w=True))))

    c2 = ["Flat 7 costs \u00a3450 since 2026.", "Flat 12 costs \u00a31200 since 2027.", "Phone: 555 0134", "", "", "", "Code: GR-204"]
    c5 = ["Read page 4 and page 12.", "The house was built in 1987.", "Call 555 0134 after 9:00."]
    c6 = ["The  keys   are in the office.", "Ask    for   Lena.", "", "", "", "Flat A7 and flat B12 are free.", "Flat C3 is not free."]
    out.append(lesson("sets-and-counts", "Sets and Counts: [0-9] and {2,4}", "Say which characters you want, and how many.",
        intro("Find a year, any year", "<p>How do you find all the years in a text? You do not know which years are there. But you know what a year looks like: four digits. <code>[0-9]{4}</code> finds each of them.</p>", [term("Set"), term("Range"), term("Count")], "sets-and-counts", WLW),
        quiz("What does [A-C][0-9]{2} find?", ["B12", "D12", "B1", "b12"], "One capital from A to C, and then two digits. With wildcards, capitals matter."),
        learn("Sets and counts", ol("Tick <strong>Use wildcards</strong>. Find <code>[0-9]{4}</code> and click <strong>Find All</strong>. \u00a31200 and 0134 have four digits too!", "Find <code>&lt;20[0-9]{2}&gt;</code>. Now there are only the years.", "Find <code>^p^p</code>. Read the message.", "Find <code>^13{2,}</code> and replace it with <code>^p</code>. All the empty lines go at once."), doc=d3(*c2), cheat=cheat(("[abc]", "a, b or c"), ("[0-9]", "One digit"), ("[!0-9]", "No digit"), ("{3}", "Exactly 3"), ("{2,}", "2 or more"), ("^13", "Enter, with wildcards")), remember=REM[3]),
        predict("The text says \u201cflat 7, flat 12\u201d. What does <[0-9]{1}> find?", ["Only 7", "7 and 12", "7, 1 and 2", "Only 12"], "< and > say that the number starts and ends there. 12 has two digits."),
        fill("Complete the patterns.", ["Two or more spaces: a space and [[{2,}]]", "A small letter: [[[a-z]]]", "Everything but a digit: [[[!0-9]]]"], ["{,2}", "[9-0]"], "A range goes up: [0-9], not [9-0]."),
        task("Find the mistake: only the page numbers", "<p>We want <strong>bold</strong> page numbers: page <strong>4</strong> and page <strong>12</strong>. Lena\u2019s pattern was <code>[0-9]{1,}</code>. It also changed the year and the phone number! Make only the words <strong>page 4</strong> and <strong>page 12</strong> bold.</p>", d3(*c5), "Put the word page and a space in front of the digits. New format: Bold.", [C("looks", "page 4 and page 12 are bold", "Choose Bold under New format.", words=["page 4", "page 12"], is_={"b": True}), C("looks", "The other numbers are not bold", "Click Undo and make the pattern stricter.", words=["1987", "555 0134", "9:00", "Read", "and"], is_={"b": False}), LINES(*c5, label="The words did not change"), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)],
             Exp(d3(*c5)).fx("page [0-9]{1,}", "", w=True, rf="b")),
        task("Your turn: spaces, lines and flats", "<p>Three jobs, three patterns:</p>" + ol("Two or more spaces become <strong>one</strong> space.", "The empty lines go away.", "Every flat number, such as A7 or B12, is <strong>bold</strong>."), d3(*c6), "The flats: a set [A-C], then [0-9] with a count.", [LINES("The keys are in the office.", "Ask for Lena.", c6[5], c6[6]), C("looks", "The flat numbers are bold", "Find [A-C][0-9]{1,} and choose Bold.", words=["A7", "B12", "C3"], is_={"b": True}), C("looks", "The other words are not bold", "Click Undo.", words=["Flat", "Lena", "free"], is_={"b": False}), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)],
             Exp(d3(*c6)).fx(" {2,}", " ", w=True).fx("^13{2,}", "^p", w=True).fx("[A-C][0-9]{1,}", "", w=True, rf="b"))))

    e2 = ["Silva, Ana", "Cole, Ben", "Haddad, Dina"]
    e5 = ["Okafor, Fay", "Reuter, Hans", "Costa, Ines"]
    e6 = ["Rent day: 05/03/2027", "Repair: 17/04/2027", "Flat 12-A", "Flat 7-C"]
    NM = "(<[A-Za-z]@>), (<[A-Za-z]@>)"
    out.append(lesson("swap-the-parts", "Swap the Parts: ( ) and \\1", "Turn \u201cHaddad, Dina\u201d into \u201cDina Haddad\u201d.",
        intro("Sixty names the wrong way round", "<p>The bank sends a list: last name, comma, first name. Our labels need the first name first. With groups, Word remembers each part, and you put them back in a new order.</p>", [term("Group"), term("\\1 and \\2")], "swap-the-parts", {**WLW, "note": "Word can keep up to nine groups: \\1 to \\9."}),
        quiz("Find what: (a)(b)(c). Replace with: \\3\\1. What do you get from abc?", ["ca", "abc", "31", "cba"], "\\3 is c and \\1 is a. The second group is not used, so b is gone."),
        learn("Turn the names around", ol("Tick <strong>Use wildcards</strong>. Find what: <code>" + NM.replace("<", "&lt;").replace(">", "&gt;") + "</code>", "<code>&lt;[A-Za-z]@&gt;</code> is one whole word. The brackets make it a group.", "Replace with: <code>\\2 \\1</code>, with a space between them. Click <strong>Replace All</strong>.", "Click <strong>Undo</strong>. Now try <code>\\2 X \\1</code>."), doc=d3(*e2, tools=("findx",), jobs={"box": {"f": "(<[A-Za-z]@>), (<[A-Za-z]@>)", "r": "", "w": True}}), cheat=cheat(("( )", "Keep this part"), ("\\1", "The first part"), ("\\2 \\1", "Second, a space, first"), ("^&", "All that was found")), remember=REM[4]),
        predict("Find what: ([0-9]{2}):([0-9]{2}). Replace with: \\1.\\2. The text is 14:30. What is the result?", ["14.30", "30.14", "\\1.\\2", "14:30"], "The colon has no brackets. You type a full stop in its place."),
        fill("Complete the job.", ["Find: [[(]]<*>), (<*>)", "Replace with: \\2 [[\\1]]", "Haddad, Dina becomes [[Dina]] Haddad"], ["[", "Haddad,"], "Each ( needs a )."),
        task("Find the mistake: no space between the names", "<p>Tom used <code>\\2\\1</code>. The result was \u201cFayOkafor\u201d. Turn the names around with <strong>one space</strong> between them.</p>", d3(*e5), "The pattern is ready in the lesson step before. Look at Replace with.", [LINES("Fay Okafor", "Hans Reuter", "Ines Costa"), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True, max=2)],
             Exp(d3(*e5)).fx(NM, "\\2 \\1", w=True)),
        task("Your turn: dates and doors", ol("Our computer needs dates with the year first: 05/03/2027 becomes <strong>2027-03-05</strong>.", "The doors have new signs: 12-A becomes <strong>A12</strong>."), d3(*e6), "For the date you need three groups: two digits, two digits, four digits. The / has no brackets.", [LINES("Rent day: 2027-03-05", "Repair: 2027-04-17", "Flat A12", "Flat C7"), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)],
             Exp(d3(*e6)).fx("([0-9]{2})/([0-9]{2})/([0-9]{4})", "\\3-\\2-\\1", w=True).fx("([0-9]{1,})-([A-C])", "\\2\\1", w=True))))

    H = lambda t, l="b c:red": p(t, "", l)   # noqa: E731
    f2 = d3(H("Parking"), "Each flat has one place.", H("Bicycles"), "Bikes stay in the yard.", H("Bins"), "Put the bins out on Monday.")
    f5 = d3("Office hours", "We are open on weekdays.", "Emergency", "Call at any time.", js='lk("Office","Office hours",{b:true});lk("Emergency","Emergency",{b:true});lk("We are","weekdays",{i:true});lk("Call","any time",{i:true});')
    f6 = d3("# Moving in", "Bring your papers.", "# Moving out", "Give all the keys back.", "The deposit comes back in 14 days.", js='lk("Bring","papers",{u:true});lk("Give","keys",{u:true});lk("The deposit","14 days",{u:true});')
    out.append(lesson("replace-formatting-and-styles", "Replace Formatting and Styles", "Change every red heading in one click, without a single word in the box.",
        intro("Headings without a style", "<p>An old handbook has red, bold headings. Nobody used a style, so there is no contents list and no way to change them all. Word can search for a <strong>look</strong>. Leave the box empty and choose the format.</p>", [term("Format to find")], "replace-a-format", FMW),
        quiz("Find what is empty, and the format is Bold. What does Word find?", ["All bold text", "Nothing", "All text", "The word bold"], "The format alone is enough."),
        learn("Red becomes Heading 2", ol("Click <strong>Find and Replace</strong>. Leave both boxes empty.", "Format to find: <strong>Font colour: Red</strong>. New format: <strong>Style: Heading 2</strong>.", "Click <strong>Replace All</strong>. The three headings have a real style now."), doc=f2, cheat=cheat(("Format to find", "Look for a format or a style"), ("New format", "Give what was found a new one"), ("No Formatting", "In Word: start again without a format")), remember=REM[5]),
        predict("You replace the style Heading 2 with Heading 1. What happens to the words of the headings?", ["They stay the same", "They are deleted", "They become bold only", "They move up"], "The boxes are empty, so the words stay. Only the style changes."),
        fill("Complete the sentences.", ["Leave the box Find what [[empty]].", "Choose the [[format]] to find.", "A [[style]] is better than a look."], ["full", "page"], "You can also find a word only where it is bold."),
        task("Find the mistake: too much bold", "<p>The two headings should be <strong>Heading 2</strong>. Lena changed all <em>italic</em> text by mistake and clicked Undo. Which format must she find? The words in italics stay as they are.</p>", f5, "Look at the headings: what is special about them?", [OUTLINE("The two headings are Heading 2", "## Office hours", "## Emergency", fail="Find the format Bold and choose Style: Heading 2."), C("looks", "The italic words are still italic", "Click Undo and find Bold, not Italic.", words=["weekdays", "any time"], is_={"i": True})],
             Exp(f5).fx("", "", ff="b", rf="st:h2")),
        task("Your turn: modern looks", ol("Change every <strong>Heading 1</strong> to <strong>Heading 2</strong>.", "Underlined words look like links. Change <strong>Underline</strong> to <strong>Bold</strong>, then take the underline away."), f6, "Find Underline and choose Bold. Then find Underline again and choose No underline.", [OUTLINE("Both headings are Heading 2", "## Moving in", "## Moving out", fail="Find Style: Heading 1."), C("looks", "The three places are bold", "Find Underline, New format: Bold.", words=["papers", "keys", "14 days"], is_={"b": True}), C("looks", "Nothing is underlined", "Find Underline, New format: No underline.", words="*", is_={"u": False})],
             Exp(f6).fx("", "", ff="st:h1", rf="st:h2").fx("", "", ff="u", rf="b").fx("", "", ff="u", rf="nu"))))

    WEB = {"from": "a website", "paras": [{"t": "Save water at home", "look": "web b"}, {"t": "A shower needs less water than a bath.", "m": [[15, "web"], [10, "web b"], [13, "web"]]}]}
    OLD = d3("# Fire safety", "Do not use the lift in a fire.", styles={"h1": {"l": "f:impact s:26 c:purple", "f": "sb:0 sa:0"}, "normal": {"l": "f:times s:14", "f": "sa:0"}})
    WORDD = {"from": "an old Word document", "word": True, "paras": OLD["paras"], "styles": {"h1": {"l": "f:impact s:26 c:purple", "f": "sb:0 sa:0"}, "normal": {"l": "f:times s:14", "f": "sa:0"}}}
    WORDD["paras"] = [{"t": "Fire safety", "look": "f:impact s:26 c:purple", "f": "st:h1 sb:0 sa:0"}, {"t": "Do not use the lift in a fire.", "look": "f:times s:14", "f": "sa:0"}]
    PO = ("pasteopts",)
    g2 = d3("! Tips for our tenants", "Here is a tip from the water company:", "", tools=PO, clip=WEB)
    g5 = {**d3("! Tips for our tenants", "Here is a tip from the water company:", "", tools=PO), "clip": WEB}
    g6 = d3("# Rubbish", "Put the bins out on Monday.", "", tools=PO, clip=WORDD)
    bad5 = Exp(g5).js("go(X.pasteAs(p,2," + json.dumps(WEB) + ',"keep"));').set("", pasted="keep")
    g5x = {**g5, "paras": bad5.d["paras"], "jobs": {"pasted": "keep"}}
    out.append(lesson("paste-options", "Paste Options, and Your Default Paste", "Four ways to paste, and one that is always right for you.",
        intro("Blue letters in your letter", "<p>You copy two lines from a website. In your document they are big, blue and yellow. The text is right, but the look is wrong. Choose how to paste it.</p>", [term("Keep Source Formatting"), term("Merge Formatting"), term("Use Destination Styles"), term("Keep Text Only"), term("Default paste")], "paste-options", PAW),
        quiz("You want the look of your document, but the bold words must stay bold. Which one do you choose?", ["Merge Formatting", "Keep Source Formatting", "Keep Text Only", "Print Layout"], "Keep Text Only takes the bold away too."),
        learn("Four times the same text", ol("Look at the text from the website above the page.", "Click in the empty line. Click <strong>Paste</strong> and choose <strong>Keep Source Formatting</strong>. Then click <strong>Undo</strong>.", "Try <strong>Merge Formatting</strong>. Look at the bold words. Click <strong>Undo</strong>.", "Try <strong>Keep Text Only</strong>. What is different?", "Click <strong>Set Default Paste</strong>. For <strong>other programs</strong>, choose Merge Formatting. Now try <strong>Ctrl + V</strong>."), doc=g2, cheat=cheat(("Keep Source", "The old look"), ("Merge", "Your look, bold stays"), ("Destination Styles", "Same style names, your look"), ("Text Only", "Just the letters")), remember=REM[6]),
        predict("You set Keep Text Only as the default for other programs. Then you copy a picture and text from a website and press Ctrl + V. What do you get?", ["Only the text", "The text and the picture", "Only the picture", "An error"], "Keep Text Only leaves pictures out."),
        fill("Which paste option?", ["All formats go: Keep [[Text]] Only", "It looks as before: Keep [[Source]] Formatting", "Your look, bold stays: [[Merge]] Formatting"], ["Print", "Link"], "Press Ctrl after Ctrl + V to see the options."),
        task("Find the mistake: a tip in the wrong colours", "<p>This tip was pasted with the look of the website.</p>" + ol("Click <strong>Undo</strong>, or delete the two lines from the website. Leave one empty line.", "Paste the text with <strong>Merge Formatting</strong>."), {**g5x, "history": [g5["paras"]]}, "Undo takes the paste back. Then click in the empty line.", [C("pasted", "The text is pasted with Merge Formatting", "Click Paste > Merge Formatting.", is_="merge"), C("looks", "The words less water are still bold", "Merge Formatting keeps them bold.", words=["less water"], is_={"b": True}), C("lines", "The tip is there one time", "Delete the first try.", is_=["Tips for our tenants", "Here is a tip from the water company:", "Save water at home", "A shower needs less water than a bath."])],
             Exp({**g5, "jobs": {}}).say("Click Undo. The two lines are gone.").js("go(X.pasteAs(p,2," + json.dumps(WEB) + ',"merge"));', "Click in the empty line. Click Paste > Merge Formatting.").set("", pasted="merge")),
        task("Your turn: one handbook, one look", "<p>A chapter comes from an old Word document. Its heading is purple. In our handbook, headings are dark teal.</p>" + ol("Paste it into the empty line, so that the heading keeps its style <strong>Heading 1</strong> but gets <strong>our</strong> look.", "For the next chapters: set <strong>Pasting between documents</strong> to <strong>Merge Formatting</strong>."), g6, "Same style name, our look: this is Use Destination Styles.", [C("pasted", "The chapter is pasted with Use Destination Styles", "Click Undo, then Paste > Use Destination Styles.", is_="dest"), OUTLINE("Fire safety is a Heading 1", "# Rubbish", "# Fire safety", fail="Use Destination Styles keeps the style names."), C("looks", "The heading has the colour of our headings", "Click Undo and choose another paste option.", words=["Fire safety"], is_={"c": "teal", "s": 20}), ST("pdef.docs", "The default between documents is Merge Formatting", "Use Set Default Paste.", is_="merge", says={"keep": "Keep Source Formatting", "text": "Keep Text Only"})],
             Exp(g6).js("go(X.pasteAs(p,2," + json.dumps(WORDD) + ',"dest"));', "Click in the empty line. Click Paste > Use Destination Styles.").set("Click Set Default Paste. Pasting between documents: Merge Formatting. Click OK.", pasted="dest", pdef={"same": "keep", "docs": "merge", "conf": "dest", "prog": "keep"}))))
    for l in out:   # Exp.set("") adds an empty line of text
        for s in l["steps"]:
            if s["type"] == "code":
                s["solution"] = [x for x in s["solution"] if x]

    M = ["Members of the Old Station Model Railway", "", "", "Brandt,  Eli\t12/01/2025", "", "Vuk,   Goran\t03/09/2024", "", "", "Sato, Hana\t27/11/2026", "", "The  track is open on Saturday (see the plan).", "Bring your own trains   (no batteries)."]
    d = d3(*M, tools=("findx",), js='lk("Members",p[0].t,{b:true,c:"red"});', save=sv("Members"))
    sol = Exp(d).fx("^13{2,}", "^p", w=True).fx(" {2,}", " ", w=True).fx(" \\(*\\)", "", w=True, note="Start with a space.").fx(NM, "\\2 \\1", w=True).fx("([0-9]{2})/([0-9]{2})/([0-9]{4})", "\\3-\\2-\\1", w=True).fx("^t", ", since ").fx("", "", ff="c:red", rf="st:h1").save("MEMBERS", folder="Shared")
    out.append(lesson("section-3-quiz-and-project", "Quiz and Project: Old Station Model Railway", "Six quick questions, then you clean a very messy list.",
        quiz("Which pattern finds 2026 and 2027, but not 1999?", ["20[0-9]{2}", "[0-9]{4}", "2?", "20*"], "20* would go on to the end of the next match, and [0-9]{4} finds every number with four digits."),
        true_false("With wildcards, Word looks at capital letters.", True, "[a-z] finds only small letters."),
        quiz("How do you write a real bracket in a pattern?", ["\\(", "((", "^(", "[()"], "The \\ makes the next sign a normal character."),
        true_false("You can use ^p in Find what when wildcards are on.", False, "Use ^13 in Find what. In Replace with, use ^p."),
        quiz("The box Find what is empty and the format is Italic. What does Replace All change?", ["All the italic text", "Nothing", "Only the first italic word", "All the text"], "A format alone is a search."),
        quiz("Which paste option brings no bold, no colour and no picture?", ["Keep Text Only", "Merge Formatting", "Keep Source Formatting", "Use Destination Styles"], "Only the letters come."),
        {**task("Project: the member list of a railway club", "<p><strong>14 marks.</strong> The list came from an old program. Clean it with Find and Replace. For real lists with 500 names, you cannot do it by hand.</p>" + ol("Delete all the empty lines. (2)", "Two or more spaces become one space. (2)", "Delete the notes in round brackets, with the space before them. (2)", "Names: first name first, without a comma: <strong>Eli Brandt</strong>. (2)", "Dates: year first: <strong>2025-01-12</strong>. (2)", "Replace the tab with <code>, since </code> so that the line says: <strong>Eli Brandt, since 2025-01-12</strong>. (2)", "The red line gets the style <strong>Heading 1</strong>. (1)", "Save as <strong>MEMBERS</strong> in <strong>Shared</strong>. (1)"),
             d, "Do the jobs in this order. The tab is not a wildcard job, but it works with ^t in both ways.", [LINES("Members of the Old Station Model Railway", "Eli Brandt, since 2025-01-12", "Goran Vuk, since 2024-09-03", "Hana Sato, since 2026-11-27", "The track is open on Saturday.", "Bring your own trains.", label="Every line of the list is right"), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True), OUTLINE("The title is a Heading 1", "# Members of the Old Station Model Railway", fail="Find Font colour: Red and choose Style: Heading 1."), SAVED("MEMBERS", folder="Shared")], sol)},
        learn("What you can do now", "<p>You describe what a text looks like, and Word finds it. This saves hours.</p><p>Next: styles. You build your own style family, a table style, and pages that break in the right places.</p>", word=tip("wildcards", "Tasks often say exactly what to find and what to put in its place. Use Find All first and look at the number. After Replace All, look at one place in the middle of the document, not only at the first one."))))
    return out


def notes():
    a, b = d3("Ana", "", "Ben", "", "Dina"), d3("The grey cat", "The grey cat")
    c, e = d3("Open in 2026 and 2027.", "Call 555 0134."), d3("Cole, Ben", "Silva, Ana")
    f = d3(p("Keys", "", "b"), "Ask in the office.")
    CL = {"from": "a website", "paras": [{"t": "Free tools for you", "m": [[4, "web b"], [14, "web"]]}]}
    g = d3("! Links", "", tools=("pasteopts",), clip=CL)
    return [
        note("special-characters", "Special characters", "<p>Codes for Enter, Tab and other signs that you cannot type in the box.</p>", [term("Special character"), term("Paragraph mark")], ["Click \u00b6 to see what is there.", "Press <kbd>Ctrl</kbd> + <kbd>H</kbd>.", "Type the code, or choose it from <strong>Special</strong>."], FXW, ["special-characters"], ("Empty lines", "<p>Delete the empty lines.</p>", a, ["Two marks become one."]), [("Replacing ^p with nothing", "All paragraphs run together.", "Replace ^p^p with ^p")], ("Clean it", "<p>Do the example.</p>", a, Exp(a).fx("^p^p", "^p")), REM[1]),
        note("wildcards", "Wildcards", "<p>One sign for many characters.</p>", [term("Wildcard"), term("Use wildcards")], ["Tick <strong>Use wildcards</strong>.", "Type the pattern.", "Click <strong>Find All</strong> before you replace."], WLW, ["wildcards"], ("gray and grey", "<p>Write <strong>grey</strong> in both lines.</p>", b, ["gr?y finds both words."]), [("Forgetting < and >", "rent is also in parents.", "&lt;rent&gt;")], ("One spelling", "<p>Do the example.</p>", b, Exp(b).fx("gr?y", "gray", w=True)), REM[2]),
        note("sets-and-counts", "Sets and counts", "<p>[ ] says which characters. { } says how many.</p>", [term("Set"), term("Range"), term("Count")], ["Choose the set: <code>[0-9]</code>.", "Add the count: <code>{4}</code>.", "Add &lt; and &gt; if it must be the whole number."], WLW, ["sets-and-counts"], ("Bold years", "<p>Make both years bold.</p>", c, ["20[0-9]{2} does not find 0134."]), [("^p with wildcards", "Word shows an error.", "Use ^13")], ("Years", "<p>Do the example.</p>", c, Exp(c).fx("20[0-9]{2}", "", w=True, rf="b")), REM[3]),
        note("swap-the-parts", "Groups", "<p>( ) remembers a part. \\1 puts it back.</p>", [term("Group"), term("\\1 and \\2")], ["Put ( ) around each part.", "Leave out what you do not need.", "Write the numbers in the new order."], WLW, ["swap-the-parts"], ("Names", "<p>First name first.</p>", e, ["The comma has no brackets, so it goes."]), [("\\2\\1 without a space", "The names touch.", "\\2 \\1")], ("Turn them around", "<p>Do the example.</p>", e, Exp(e).fx("(<[A-Za-z]@>), (<[A-Za-z]@>)", "\\2 \\1", w=True)), REM[4]),
        note("replace-formatting-and-styles", "Formats and styles", "<p>Search for a look, and give it a style.</p>", [term("Format to find")], ["Leave the boxes empty.", "Choose the format to find.", "Choose the new format or style."], FMW, ["replace-a-format"], ("A real heading", "<p>The bold line gets the style Heading 1.</p>", f, ["Now it can be in a contents list."]), [("Only changing the colour", "The heading still has no style.", "Choose a style")], ("Bold to Heading 1", "<p>Do the example.</p>", f, Exp(f).fx("", "", ff="b", rf="st:h1")), REM[5]),
        note("paste-options", "Paste options", "<p>The same text, four looks.</p>", [term("Keep Source Formatting"), term("Merge Formatting"), term("Use Destination Styles"), term("Keep Text Only"), term("Default paste")], ["Click where the text goes.", "Click the arrow under <strong>Paste</strong>.", "Choose, or set your default."], PAW, ["paste-options"], ("From a website", "<p>Paste the text into the empty line with <strong>Merge Formatting</strong>.</p>", g, ["Free is still bold. The blue is gone."]), [("Ctrl + V and then changing every format by hand", "It takes long, and you forget one.", "Choose a paste option")], ("Merge", "<p>Do the example.</p>", g, Exp(g).js("go(X.pasteAs(p,1," + json.dumps(CL) + ',"merge"));', "Click in the empty line. Paste > Merge Formatting.")), REM[6]),
    ]


if __name__ == "__main__":
    write_section(3, lessons())
    write_notes(3, "Section 3 Notes: Find, Replace and Paste", "Notes for Word Expert Section 3: special characters, wildcards, sets and counts, groups, replacing formats and styles, and paste options, with practice tasks.", notes())
