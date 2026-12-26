"""Builds content/word-expert/section-7.json and notes-7.json (Word Expert, Section 7 Captions, Figures and an Index). Run: python3 scripts/make_word_expert_section7.py
Checked on 26 Dec 2026: References > Insert Caption (Label, Position, New Label, Numbering > Include chapter number, Use separator); Insert Table of Figures (Caption label), Update Table; Mark Entry (Main entry, Subentry, Cross-reference, Current page, Page range with a
bookmark, Mark, Mark All: the first time in each paragraph with the same capital letters); Insert Index (1 to 4 columns, Right align page numbers), Update Index; {XE "main:sub"}, \\t and \\r."""
from word_expert_lib import *

T = {
    "Caption": "A line with a label, a number and your words, for a picture or a table.",
    "Label": "The first word of a caption: Figure, Table or your own word.",
    "Position": "Where the caption stands: above or below the item.",
    "Chapter number": "The number of the heading, as a part of the caption: Figure 2-1.",
    "Separator": "The sign between the chapter number and the number: 2-1 or 2.1.",
    "Table of figures": "A list of all captions with one label, and their pages.",
    "Update entire table": "Makes the list again, with new words and new page numbers.",
    "Index": "A list of important words at the end of a book, with page numbers.",
    "Index entry": "A hidden field in the text. It says: put this word in the index.",
    "Mark All": "Marks the first place of a word in every paragraph.",
    "Subentry": "An entry under another entry, such as dogs under pets.",
    "Cross-reference in an index": "An entry that sends the reader to another word: cat, See pets.",
    "Page range": "Pages from one to another, such as 5\u20138. It needs a bookmark.",
    "Update Index": "Makes the index again from the entries in the text.",
}
REM = {
    1: ["Insert the caption with the button. A typed number never changes.", "Below a picture, above a table."],
    2: ["Chapter numbers need numbered headings.", "Figure 2-1 is the first figure in chapter 2."],
    3: ["One list for one label.", "Only real captions come into the list."],
    4: ["First F9 for the numbers, then Update entire table.", "Never type in the list itself."],
    5: ["Mark: this place. Mark All: every paragraph.", "Mark All looks for the same capital letters."],
    6: ["Subentry: under a word. See: go to another word.", "A page range needs a bookmark."],
    7: ["Correct the entry in the text, not the index.", "Hide the entries before you update the index."],
}
term = cards(T)
CAW = {"path": "References > Insert Caption", "note": "Click the picture or the table first. The button <strong>New Label</strong> is in the same box."}
CHW = {"path": "References > Insert Caption > Numbering", "note": "The headings must have the style Heading 1 and a number from <strong>Home &gt; Multilevel List</strong>."}
TFW = {"path": "References > Insert Table of Figures", "note": "Choose the <strong>Caption label</strong> at the bottom of the box. Word writes no heading over the list, so type one."}
UPW = {"path": "References > Update Table", "win": "Ctrl + A, then F9", "mac": "Command + A, then Fn + F9", "note": "F9 updates all fields in the text. Our page has the button <strong>Update Fields (F9)</strong>."}
XEW = {"path": "References > Mark Entry", "win": "Alt + Shift + X", "note": "In Word the box stays open, so that you can mark the next word. Word also turns on the paragraph marks (\u00b6), and you see the entries."}
SUW = {"path": "References > Mark Entry", "note": "For a page range, first select the pages and make a bookmark: <strong>Insert &gt; Bookmark</strong>. In our tasks the bookmark is there already."}
IXW = {"path": "References > Insert Index", "note": "The index can have 1 to 4 columns. Our page shows one column. Turn off \u00b6 before you insert or update it."}
CK = "i s:9 c:darkblue"


def CAP(label, no, t):
    return {"t": f"{label} {no} {t}", "f": f"st:caption ls:1 sa:10 cp:{label.replace(' ', '_')}", "look": CK}


def d7(*lines, tools=("captions",), num=None, labels=None, jobs=None, numbered=False, js="", page=A5, **more):
    j = {**(jobs or {}), **({"num": num} if num else {}), **({"labels": labels} if labels else {})}
    return text_doc(*lines, tools=tools, page=page, js=("p=M_.numbered(p,true);" if numbered else "") + js or "p=p;", **({"jobs": j} if j else {}), **more)


def PIC(name, alt=""):
    w, h = {"tree": (3, 3.5), "boat": (4.5, 3), "bicycle": (4.5, 3), "lighthouse": (3, 4)}[name]
    return with_pics("", picture(name, w, h, alt=alt or f"A drawing of a {name}"))


NTH = "const nth=n=>p.map((q,i)=>q.t.indexOf('\\ufffc')>=0||(q.c&&/^0,0/.test(q.c))?i:-1).filter(i=>i>=0)[n];"


def ADD(n, label, t, above=False):   # a caption for the picture or table number n of the page
    return "{" + NTH + f"go(X.addCap(p,nth({n}),{json.dumps({'l': label, 't': t, 'above': above})},j.num));j.lastcap={json.dumps(label)};}}"


def DEL(line):
    return f"p.splice(at({json.dumps(line)}),1);"


F9 = "go(X.renumber(p,j.num));"
TOF = lambda label, i="p.length-1": f"go(X.tofHere(p,{i},{json.dumps(label)}));"   # noqa: E731
CAPS = lambda label, *l, name=None: C("captions", name or f"The captions with the label {label} are right", "Compare them with the task, letter by letter.", cap=label, is_=list(l))   # noqa: E731
PLACE = lambda label, where: C("cap_place", f"{label}: {where} the item", "Delete the caption and insert it again, with the other position.", cap=label, is_=where)   # noqa: E731
TOK = lambda label, name=None: C("tof_ok", name or f"The list for {label} is up to date", "Update the entire table.", cap=label)   # noqa: E731
E_ = lambda main, sub="", see="", range="", n=None: {"main": main, **({"sub": sub} if sub else {}), **({"see": see} if see else {}), **({"range": range} if range else {}), **({"n": n} if n else {})}   # noqa: E731
ENT = lambda label, *has, lacks=(), fail="Use Mark Entry.": C("entries", label, fail, has=list(has), **({"lacks": list(lacks)} if lacks else {}))   # noqa: E731
MARK = lambda line, words, **e: f"go(X.markIn(p,{json.dumps(line)},{json.dumps(words)},{json.dumps({'main': words, **e})}));"   # noqa: E731
ALL = lambda words, **e: f"go(X.markAll(p,{json.dumps(words)},{json.dumps({'main': words, **e})}).paras);"   # noqa: E731
IX = lambda cols=2, right=False, i="p.length-1": f"j.ix={json.dumps({'cols': cols, 'right': right})};go(X.indexHere(p,{i},j.ix));"   # noqa: E731
IOK = lambda **k: C("index_ok", "The index is there and up to date", "Use Insert Index or Update Index.", **k)   # noqa: E731


def lessons():
    out = []
    RENT = lambda: table([["Flat", "Rent"], ["A7", "\u00a3450"], ["B2", "\u00a3470"]], [4, 4], head=False)   # noqa: E731
    BINS = lambda: table([["Day", "Bin"], ["Monday", "blue"]], [4, 4], head=False)   # noqa: E731
    a2 = d7("# Our street", PIC("lighthouse"), "", *RENT(), "", PIC("tree"), "")
    a5 = d7("# Our street", PIC("bicycle"), CAP("Figure", 1, "The bicycle room"), "", *RENT(), CAP("Figure", 2, "Rents in May"), "", PIC("tree"), {"t": "Figure 2 The garden", "look": CK, "f": "sa:10"}, "")
    a6 = d7("# For new tenants", PIC("boat"), "", *BINS(), "", PIC("bicycle"), "")
    out.append(lesson("caption-labels", "Caption Labels: Figure, Table and Your Own", "Give pictures and tables a label and a number that Word counts.",
        intro("\u201cSee the picture above\u201d", "<p>The residents\u2019 handbook has 30 pictures. \u201cSee the picture above\u201d is not clear. \u201cSee Figure 7\u201d is. A real <strong>caption</strong> has a number that Word counts. If you add a picture, all the numbers after it change.</p>", [term("Caption"), term("Label"), term("Position")], "caption-labels", CAW),
        quiz("Where does the caption of a table usually stand?", ["Above the table", "Below the table", "Inside the first cell", "In the header"], "For pictures it is below. For tables it is above, because people read a table from the top."),
        learn("Three captions", ol("Click the first picture. Click <strong>Insert Caption</strong>. Label <strong>Figure</strong>, caption <strong>The lighthouse</strong>. Click <strong>OK</strong>.", "Click in the table. Label <strong>Table</strong>, position <strong>above</strong>, caption <strong>Rents</strong>.", "Click the tree. Open the box and click <strong>New Label</strong>. Type <strong>Photo</strong>. Then insert the caption <strong>The garden</strong> with this label."), doc=a2, cheat=cheat(("Label", "Figure, Table or your own word"), ("New Label", "Make your own word"), ("Position", "Above or below the item")), remember=REM[1]),
        predict("A document has Figure 1, 2 and 3. You insert a new figure between 1 and 2. What are the numbers now?", ["1, 2, 3, 4 from top to bottom", "1, 4, 2, 3", "1, 1, 2, 3", "Word asks you"], "Word counts from the top each time."),
        fill("Complete the sentences.", ["Figure is the [[label]] of the caption.", "A table has its caption [[above]].", "Your own word: [[New]] Label"], ["footer", "inside"], "Each label has its own numbers: Figure 1, Table 1."),
        task("Find the mistake: a table that is a figure", "<p>Two captions are wrong.</p>" + ol("The caption of the <strong>table</strong> has the label Figure and is below. Delete it. Insert <strong>Table 1 Rents in May</strong> above the table.", "The caption of the tree was <strong>typed by hand</strong>. Delete it. Insert a real one: <strong>Figure 2 The garden</strong>."), a5, "Select the whole wrong line and press Delete. Then click the item and use Insert Caption.", [CAPS("Figure", "Figure 1 The bicycle room", "Figure 2 The garden"), CAPS("Table", "Table 1 Rents in May"), PLACE("Table", "above"), PLACE("Figure", "below")],
             Exp(a5).js(DEL("Figure 2 Rents") + ADD(1, "Table", "Rents in May", True), "Delete the line under the table. Click in the table. Click Insert Caption. Label: Table. Caption: Rents in May. Position: Above. Click OK.").js(DEL("Figure 2 The garden") + ADD(2, "Figure", "The garden"), "Delete the typed line under the tree. Click the tree. Click Insert Caption. Label: Figure. Caption: The garden. Position: Below. Click OK.")),
        task("Your turn: photos and a table", ol("Make the new label <strong>Photo</strong>.", "Boat: <strong>Photo 1 Our harbour</strong>, below. Bicycle: <strong>Photo 2 The bicycle room</strong>, below.", "Table: <strong>Table 1 Bin days</strong>, above."), a6, "Type only the words. Word writes the label and the number.", [CAPS("Photo", "Photo 1 Our harbour", "Photo 2 The bicycle room"), PLACE("Photo", "below"), CAPS("Table", "Table 1 Bin days"), PLACE("Table", "above")],
             Exp(a6).set("Click the boat. Click Insert Caption > New Label: Photo.", labels=["Photo"]).js(ADD(0, "Photo", "Our harbour"), "Click Insert Caption. Label: Photo. Caption: Our harbour. Click OK.").js(ADD(2, "Photo", "The bicycle room"), "Click the bicycle. Click Insert Caption. Label: Photo. Caption: The bicycle room. Click OK.").js(ADD(1, "Table", "Bin days", True), "Click in the table. Click Insert Caption. Label: Table. Caption: Bin days. Position: Above. Click OK."))))

    CH = {"Figure": {"ch": True, "sep": "-"}}
    H2 = ["# Houses", PIC("lighthouse"), CAP("Figure", 1, "House A"), PIC("bicycle"), CAP("Figure", 2, "House B"), "# Gardens", PIC("tree"), CAP("Figure", 3, "The old tree"), ""]
    b2 = d7(*H2, numbered=True)
    b5 = d7(*H2, tools=("captions", "multi"), num=CH, js=F9)
    b6 = d7("# Rents", CAP("Table", 1, "Rents in House A"), *RENT(), "", "# Bins", CAP("Table", 2, "Bin days"), *BINS(), "", PIC("bicycle"), "", numbered=True)
    out.append(lesson("chapter-numbers-in-captions", "Chapter Numbers in Captions", "Make numbers such as Figure 2-1.",
        intro("Which chapter?", "<p>In a long book, Figure 38 says nothing about the place. <strong>Figure 4-2</strong> says: chapter 4, second figure. Word takes the first number from the heading.</p>", [term("Chapter number"), term("Separator")], "chapter-numbers", CHW),
        quiz("What must the headings have, before a caption can show a chapter number?", ["A number from Multilevel List", "A picture", "The colour blue", "A bookmark"], "Without numbered headings, Word writes 0 or an error."),
        learn("Turn on chapter numbers", ol("The headings have numbers already. Click under a picture. Click <strong>Insert Caption</strong> &gt; <strong>Numbering</strong>.", "Tick <strong>Include chapter number</strong>. Separator: <strong>- (hyphen)</strong>. Click <strong>OK</strong>.", "Look at the three captions. Then try the separator <strong>. (period)</strong>."), doc=b2, cheat=cheat(("Include chapter number", "Figure 2-1"), ("Use separator", "The sign between the numbers")), remember=REM[2]),
        predict("Chapter 1 has two figures. Which number has the first figure in chapter 2?", ["2-1", "2-3", "1-3", "3-1"], "In each chapter, Word starts with 1 again."),
        fill("Complete the sentences.", ["Insert Caption > [[Numbering]]", "Tick Include [[chapter]] number.", "The sign between the numbers is the [[separator]]."], ["footer", "page"], "The style of the headings must be Heading 1."),
        task("Find the mistake: Figure 0-1", "<p>All the captions start with 0. The headings have no numbers!</p>" + ol("Number the headings: <strong>Multilevel List &gt; 1 Heading 1</strong>.", "Click <strong>Update Fields (F9)</strong>."), b5, "Multilevel List first, then F9.", [CAPS("Figure", "Figure 1-1 House A", "Figure 1-2 House B", "Figure 2-1 The old tree"), C("heading_nos", "The headings have numbers", "Use Multilevel List.")],
             Exp(b5).js("p=M_.numbered(p,true);", "Click Multilevel List > 1 Heading 1, 1.1 Heading 2.").js(F9, "Click Update Fields (F9).")),
        task("Your turn: tables with a point", ol("Captions with the label <strong>Table</strong> get the chapter number. Separator: <strong>. (period)</strong>.", "The bicycle gets the caption <strong>Figure 1 Bicycle room</strong>, below, without a chapter number."), b6, "Choose the label Table in the box before you click Numbering.", [CAPS("Table", "Table 1.1 Rents in House A", "Table 2.1 Bin days"), CAPS("Figure", "Figure 1 Bicycle room"), PLACE("Figure", "below")],
             Exp(b6).set("Click Insert Caption. Label: Table. Click Numbering. Tick Include chapter number. Separator: . (period). Click OK.", num={"Table": {"ch": True, "sep": "."}}).js(F9).js(ADD(2, "Figure", "Bicycle room"), "Click the bicycle. Click Insert Caption. Label: Figure. Caption: Bicycle room. Click OK."))))

    BOOK = ["# Houses", PIC("lighthouse"), CAP("Figure", 1, "House A"), CAP("Table", 1, "Rents"), *RENT(), "---", "# Gardens", PIC("tree"), CAP("Figure", 2, "The old tree"), "---", "# Yard", PIC("bicycle"), CAP("Figure", 3, "The bicycle room"), CAP("Table", 2, "Bin days"), *BINS(), "---"]
    TWO = ["# Houses", PIC("lighthouse"), CAP("Figure", 1, "House A"), "---", "# Gardens", PIC("tree"), CAP("Figure", 2, "The old tree")]
    c2 = d7(*BOOK, "List of figures", "", "List of tables", "", tools=("tof",))
    c5 = d7(*TWO, "---", "# Yard", PIC("bicycle"), {"t": "Figure 3 The bicycle room", "look": CK}, "---", "List of figures", "", tools=("captions", "tof"), js=TOF("Figure"))
    c6 = d7(*BOOK, "List of tables", "", tools=("tof",))
    out.append(lesson("a-table-of-figures", "A Table of Figures", "Let Word collect all the captions.",
        intro("Where was the picture of the garden?", "<p>A contents list shows the headings. A <strong>table of figures</strong> shows the captions. Word knows them all, because they are real captions.</p>", [term("Table of figures")], "table-of-figures", TFW),
        quiz("You want a list of all your tables. Which caption label do you choose in the box?", ["Table", "Figure", "Heading 1", "All"], "One list is for one label."),
        learn("Two lists", ol("Go to page 4. Click in the empty line under <strong>List of figures</strong>.", "Click <strong>Insert Table of Figures</strong>. Caption label: <strong>Figure</strong>. Click <strong>OK</strong>.", "Click in the empty line under <strong>List of tables</strong>. Do the same with the label <strong>Table</strong>."), doc=c2, cheat=cheat(("Insert Table of Figures", "A list of captions with pages"), ("Caption label", "Which captions you want")), remember=REM[3]),
        predict("You typed \u201cFigure 4 The roof\u201d under a picture by hand. Is it in the table of figures?", ["No, it is not a real caption", "Yes, it starts with Figure", "Yes, but without a page", "Only after F9"], "Word looks for the field and the label, not for the word."),
        fill("Complete the sentences.", ["The list shows all [[captions]] with one label.", "The menu is on the tab [[References]].", "You choose the caption [[label]]."], ["Insert", "headings"], "Most books have the list after the contents page."),
        task("Find the mistake: only two figures", "<p>The handbook has three figures, but the list shows two. The caption of the bicycle was <strong>typed by hand</strong>.</p>" + ol("Delete the typed line. Insert a real caption: <strong>Figure 3 The bicycle room</strong>.", "Click <strong>Update Table &gt; Update entire table</strong>."), c5, "The bicycle is on page 3.", [CAPS("Figure", "Figure 1 House A", "Figure 2 The old tree", "Figure 3 The bicycle room"), TOK("Figure", "The list has all three figures")],
             Exp(c5).js("{const i=p.findIndex(q=>q.t.indexOf('Figure 3')===0);p.splice(i,1);}" + "{const i=p.map((q,k)=>q.t.indexOf('\\ufffc')>=0?k:-1).filter(k=>k>=0)[2];go(X.addCap(p,i,{l:'Figure',t:'The bicycle room'},j.num));}", "Delete the typed line on page 3. Click the bicycle. Click Insert Caption. Label: Figure. Caption: The bicycle room. Click OK.").js(TOF("Figure", 0), "Click Update Table > Update entire table.")),
        task("Your turn: a list of tables", "<p>The last page has the words <strong>List of tables</strong>. Insert the list of all the captions with the label <strong>Table</strong> in the empty line under them.</p>", c6, "The box shows Figure first. Change it.", [TOK("Table", "The list has both tables, with the right pages"), C("no_tof", "There is no list for Figure", "Undo it, and choose the label Table.", cap="Figure")],
             Exp(c6).js(TOF("Table"), "Click in the last line. Click Insert Table of Figures. Caption label: Table. Click OK."))))

    L4 = [*TWO, "---", "# Yard", PIC("bicycle"), CAP("Figure", 3, "The bicycle room"), "---", "List of figures", ""]
    e2 = d7(*L4, tools=("captions", "tof"), js=TOF("Figure"))
    e5 = d7(*L4, tools=("captions", "tof"), js=TOF("Figure") + "{const i=p.findIndex((q,k)=>q.t==='Figure 2 The old tree');p[i].t='Figure 2 The apple tree';delete p[i].m;p[i].m=[[p[i].t.length," + json.dumps(CK) + "]];}")
    e6 = d7(*L4, tools=("captions", "tof"), js=TOF("Figure"))
    out.append(lesson("change-it-and-update-it", "Change It and Update It", "Keep numbers and lists right after a change.",
        intro("The list is old", "<p>Lena deletes Figure 1 and writes a better caption for Figure 2. The text is new, but the list at the end is still old. Fields change only when you tell them.</p>", [term("Update entire table")], "update-the-list", UPW),
        quiz("You changed the words of a caption. Which update do you choose?", ["Update entire table", "Update page numbers only", "No update", "Save"], "The other choice keeps the old words."),
        learn("Break it and repair it", ol("On page 1, select the caption <strong>Figure 1 House A</strong> and delete it.", "Click <strong>Update Fields (F9)</strong>. Now the tree is Figure 1.", "Look at the list on the last page. It is still old!", "Click <strong>Update Table</strong> &gt; <strong>Update entire table</strong>."), doc=e2, cheat=cheat(("Ctrl + A, F9", "Update all fields"), ("Update entire table", "New words and pages"), ("Update page numbers only", "The words stay")), remember=REM[4]),
        predict("You correct a word in the table of figures itself. Later you update the entire table. What happens to your correction?", ["It is gone", "It stays", "It goes into the caption", "It is bold"], "Correct the caption, not the list."),
        fill("Complete the sentences.", ["Select all: Ctrl + [[A]]", "Update all fields: [[F9]]", "New words in the list: Update [[entire]] table"], ["F3", "page"], "Do it before you print, every time."),
        task("Find the mistake: two different trees", "<p>The caption on page 2 says <strong>The apple tree</strong>. The list still says The old tree. Do not type in the list.</p>", e5, "Which update brings new words?", [TOK("Figure", "The list has the same words as the captions"), CAPS("Figure", "Figure 1 House A", "Figure 2 The apple tree", "Figure 3 The bicycle room")],
             Exp(e5).js(TOF("Figure", 0), "Click Update Table > Update entire table.")),
        task("Your turn: a change in the book", ol("Delete the first caption, <strong>Figure 1 House A</strong>.", "Change the caption of the bicycle to <strong>The new bicycle room</strong>.", "Make all numbers right, and then the list."), e6, "Three steps: change, F9, Update entire table.", [CAPS("Figure", "Figure 1 The old tree", "Figure 2 The new bicycle room"), TOK("Figure")],
             Exp(e6).js(DEL("Figure 1 House"), "Select the line Figure 1 House A on page 1. Press Delete.").js("txt('Figure 3','Figure 3 The new bicycle room');", "On page 3, change the caption: The new bicycle room.").js(F9, "Click Update Fields (F9).").js(TOF("Figure", 0), "Click Update Table > Update entire table."))))

    X1 = ["# The lift", "The lift stops at every floor. The lift is new.", "Call us if the lift stops. Lift keys are in the office.", "# Rent", "The rent day is the first day of the month."]
    f2 = d7(*X1, tools=("index",))
    f5 = d7(*X1, tools=("index",), js=ALL("Lift").replace('"main": "Lift"', '"main": "lift"') + MARK("The rent day", "rent", main="rnet"))
    f6 = d7("# Pets", "One cat is allowed. A cat stays in the flat.", "Each cat needs a chip. Ask the office for the form.", "# Keys", "You get two keys. A new key costs \u00a315.", tools=("index",))
    out.append(lesson("mark-index-entries", "Mark Index Entries", "Tell Word which words belong in the index.",
        intro("The last pages of a good book", "<p>You want to know something about the lift. You open the last page: <strong>lift, 4, 17</strong>. Word can make such an index. But first, you mark the words. Word cannot know which words are important.</p>", [term("Index"), term("Index entry"), term("Mark All")], "index-entries", XEW),
        quiz("Which word is good for an index of a residents\u2019 handbook?", ["lift", "the", "please", "new"], "A reader looks for things and topics."),
        learn("Mark the lift", ol("Select the word <strong>lift</strong> in the first sentence. Click <strong>Mark Entry</strong>, and then <strong>Mark</strong>. Look at the code after the word.", "Click <strong>Undo</strong>. Select <strong>lift</strong> again. Now click <strong>Mark All</strong>. How many entries are there?", "Click <strong>Show/Hide \u00b6 entries</strong>. The codes are hidden."), doc=f2, cheat=cheat(("Mark", "An entry at this place"), ("Mark All", "One entry in every paragraph with the word"), ('{XE "lift"}', "The entry, a hidden field")), remember=REM[5]),
        predict("A paragraph has the word \u201clift\u201d four times. You click Mark All. How many entries does this paragraph get?", ["One", "Four", "Two", "None"], "The page number is the same, so one is enough."),
        fill("Complete the sentences.", ["One place only: [[Mark]]", "Every paragraph with the word: Mark [[All]]", "The code of an entry starts with { [[XE]]"], ["Page", "F9"], "The codes are visible only when \u00b6 is on."),
        task("Find the mistake: Lift is not lift", "<p>Tom marked \u201cLift\u201d with Mark All. So Word found only one paragraph. And one entry has a typing mistake.</p>" + ol("Mark all paragraphs with <strong>lift</strong> (small letters). The last paragraph then has two entries, and that is fine.", 'Correct the entry <strong>rnet</strong> to <strong>rent</strong>. Click into the code and change it.'), f5, 'Select lift in the first paragraph and use Mark All. You can type inside { }.', [ENT("lift is marked in every paragraph", E_("lift", n=4), fail="Select lift and use Mark All one time."), ENT("The entry rent is right", E_("rent", n=1), lacks=["rnet"], fail="Change the letters inside the code.")],
             Exp(f5).js(ALL("lift"), "Select lift in the first paragraph. Click Mark Entry > Mark All.").js("p.forEach(q=>{q.t=q.t.replace('rnet','rent');});", "Click into the code after rent. Change rnet to rent.")),
        task("Your turn: entries for pets and keys", ol("Mark <strong>cat</strong> in every paragraph.", "Mark <strong>keys</strong> one time.", "The word <strong>chip</strong> gets the entry <strong>chip for cats</strong>. Change the main entry in the box."), f6, "The main entry can have other words than the text.", [ENT("cat is marked in two paragraphs", E_("cat", n=2), fail="Use Mark All."), ENT("keys is marked once", E_("keys", n=1), fail="Use Mark."), ENT("There is the entry chip for cats", E_("chip for cats", n=1), fail="Change the main entry in the box.")],
             Exp(f6).js(ALL("cat"), "Select cat. Click Mark Entry > Mark All.").js(MARK("You get", "keys"), "Select keys. Click Mark Entry > Mark.").js(MARK("Each cat", "chip", main="chip for cats"), "Select chip. Click Mark Entry. Main entry: chip for cats. Click Mark."))))

    BMJS = "p.forEach(q=>{if(/^(Call|Never|Wait)/.test(q.t))q.m=[[q.t.length,'bm:LiftHelp']];});"
    X2 = ["# Pets", "One dog is allowed.", "A cat needs a chip.", "---", "# Help in the lift", "Call us when the lift stops.", "---", "Never open the door yourself.", "Wait for the engineer."]
    g2 = d7(*X2, tools=("index",), js=BMJS)
    g5 = d7(*X2, tools=("index",), js=BMJS + MARK("One dog", "dog") + MARK("A cat", "cat", main="pets", sub="cats"))
    g6 = d7("# Parking", "Cars have a place in the yard. Bicycles have a room.", "---", "# Rubbish", "Put your rubbish out on Monday.", "---", "Call the office for a sofa or a bed.", tools=("index",), js="p.forEach(q=>{if(/^(Put|Call)/.test(q.t))q.m=[[q.t.length,'bm:RubbishPages']];});")
    out.append(lesson("subentries-see-and-page-ranges", "Subentries, \u201cSee\u201d and Page Ranges", "Make an index that helps in every way.",
        intro("Cat, dog, pets?", "<p>One reader looks for <strong>pets</strong>, another for <strong>cat</strong>. A good index helps both. You put dogs and cats <strong>under</strong> pets, and at cat you write: <strong>See pets</strong>.</p>", [term("Subentry"), term("Cross-reference in an index"), term("Page range")], "subentries-see-ranges", SUW),
        quiz("What does the reader see at \u201ccat, See pets\u201d?", ["The advice to look at the word pets", "Two page numbers", "A picture of a cat", "A link to a web page"], "There is no page number at this entry."),
        learn("Three special entries", ol("Select <strong>dog</strong>. Click <strong>Mark Entry</strong>. Main entry: <strong>pets</strong>. Subentry: <strong>dogs</strong>. Click <strong>Mark</strong>.", "Select <strong>cat</strong>. Main entry: cat. Options: <strong>Cross-reference</strong>, <strong>See pets</strong>. Click <strong>Mark</strong>.", "Click after <strong>Help in the lift</strong>. Main entry: <strong>lift</strong>. Options: <strong>Page range</strong>, bookmark <strong>LiftHelp</strong>. Click <strong>Mark</strong>."), doc=g2, cheat=cheat(('{XE "pets:dogs"}', "Subentry dogs under pets"), ('\\t "See pets"', "Cross-reference"), ('\\r "LiftHelp"', "Pages of a bookmark")), remember=REM[6]),
        predict("A text about the lift goes from page 5 to page 8. You use a page range. What does the index show?", ["lift, 5\u20138", "lift, 5, 6, 7, 8", "lift, 5", "lift, 8"], "The bookmark must cover all these pages."),
        fill("Which option is it?", ["dogs under pets: [[Subentry]]", "cat, See pets: [[Cross-reference]]", "lift, 5\u20138: Page [[range]]"], ["number", "Caption"], "In the code, a colon stands between the entry and the subentry."),
        task("Find the mistake: dog is alone", "<p>Cats are under pets, but <strong>dog</strong> is an entry of its own.</p>" + ol("Delete the code of the entry <strong>dog</strong>.", "Mark dog again: main entry <strong>pets</strong>, subentry <strong>dogs</strong>."), g5, "Select the whole code, from { to }, and press Delete. Or change the letters in the code to pets:dogs.", [ENT("dogs is under pets", E_("pets", "dogs", n=1), lacks=["dog"], fail="Main entry pets, subentry dogs."), ENT("cats is still under pets", E_("pets", "cats", n=1), fail="Click Undo until it is back.")],
             Exp(g5).js("p.forEach(q=>{const i=q.t.indexOf('{XE \"dog\"}');if(i>=0){q.t=q.t.replace('{XE \"dog\"}','');delete q.m;}});" + MARK("One dog", "dog", main="pets", sub="dogs"), "Select the code {XE \"dog\"} and press Delete. Select dog. Click Mark Entry. Main entry: pets. Subentry: dogs. Click Mark.")),
        task("Your turn: parking and rubbish", ol("<strong>Cars</strong>: main entry <strong>parking</strong>, subentry <strong>cars</strong>.", "<strong>Bicycles</strong>: main entry <strong>bicycles</strong>, cross-reference <strong>See parking</strong>.", "After the heading <strong>Rubbish</strong>: main entry <strong>rubbish</strong>, page range with the bookmark <strong>RubbishPages</strong>."), g6, "The box takes the word from the page. Change it to small letters.", [ENT("cars is under parking", E_("parking", "cars", n=1)), ENT("bicycles sends the reader to parking", E_("bicycles", see="See parking", n=1)), ENT("rubbish has a page range", E_("rubbish", range="RubbishPages", n=1))],
             Exp(g6).js(MARK("Cars", "Cars", main="parking", sub="cars"), "Select Cars. Click Mark Entry. Main entry: parking. Subentry: cars. Click Mark.").js(MARK("Cars", "Bicycles", main="bicycles", see="See parking"), "Select Bicycles. Click Mark Entry. Main entry: bicycles. Cross-reference: See parking. Click Mark.").js(MARK("Rubbish", "Rubbish", main="rubbish", range="RubbishPages"), "Click after the heading Rubbish. Click Mark Entry. Main entry: rubbish. Page range: RubbishPages. Click Mark."))))

    X3 = ["# Pets", "One dog is allowed.", "---", "# Keys", "You get two keys. Your dog gets no key.", "---", "# Rent", "The rent day is the first day of the month.", "---", "Index", ""]
    MK = ALL("dog", main="pets", sub="dogs") + MARK("You get", "keys") + MARK("The rent", "rent")
    h2 = d7(*X3, tools=("index",), js=MK)
    h5 = d7(*X3, tools=("index",), js=MK.replace('"main": "rent"', '"main": "retn"') + IX())
    h6 = d7(*X3, tools=("index",), js=MARK("You get", "keys") + MARK("The rent", "rent"))
    out.append(lesson("make-the-index-and-update-it", "Make the Index and Update It", "Build the index from the entries, and keep it right.",
        intro("Now the easy part", "<p>The entries are in the text. Word sorts them from A to Z, finds the pages, and writes the index. It takes one click. After each change in the text, it takes one more.</p>", [term("Update Index")], "make-the-index", IXW),
        quiz("You see a typing mistake in the index. Where do you correct it?", ["In the entry in the text", "In the index", "In the header", "In the contents list"], "Then click Update Index."),
        learn("Make the index", ol("Click <strong>Show/Hide \u00b6 entries</strong>, so that the codes are hidden.", "Go to the last page. Click in the empty line under <strong>Index</strong>.", "Click <strong>Insert Index</strong>. Columns: <strong>1</strong>. Tick <strong>Right align page numbers</strong>. Click <strong>OK</strong>.", "Show the entries again. Change <strong>rent</strong> in the code to <strong>rent day</strong>. Click <strong>Update Index</strong>."), doc=h2, cheat=cheat(("Insert Index", "Make the index at the cursor"), ("Columns", "1 to 4"), ("Update Index", "Make it again")), remember=REM[7]),
        predict("You delete a paragraph with an entry and then update the index. What happens?", ["Its page number is not in the index any more", "The index shows an error", "The index keeps it", "Word asks for a new page"], "The entry was in the paragraph, so it is gone too."),
        fill("Complete the sentences.", ["The index comes from the [[entries]] in the text.", "After a change: [[Update]] Index", "Before that, hide the codes with [[\u00b6]]."], ["F3", "headings"], "Visible codes make the text longer, and pages can move."),
        task("Find the mistake: retn", "<p>The index says <strong>retn, 3</strong>. Correct it in the right place, and make the index again.</p>", h5, "The mistake is in the code on page 3.", [ENT("The entry in the text is rent", E_("rent", n=1), lacks=["retn"], fail="Correct the code on page 3."), IOK()],
             Exp(h5).js("p.forEach(q=>{if(q.t.indexOf('XE')>=0)q.t=q.t.replace('retn','rent');});", "On page 3, click into the code and change retn to rent.").js("go(X.indexHere(p,0,j.ix));", "Click Update Index.")),
        task("Your turn: the last entries and the index", ol("Mark all paragraphs with <strong>dog</strong>: main entry <strong>pets</strong>, subentry <strong>dogs</strong>.", "Insert the index in the last line: <strong>1</strong> column, right-aligned page numbers."), h6, "First the entries, then the index.", [ENT("dogs is under pets, in both paragraphs", E_("pets", "dogs", n=2), fail="Use Mark All with the subentry."), IOK(cols=1, right=True)],
             Exp(h6).js(ALL("dog", main="pets", sub="dogs"), "Select dog. Click Mark Entry. Main entry: pets. Subentry: dogs. Click Mark All.").js(IX(1, True), "Click in the last line. Click Insert Index. Columns: 1. Tick Right align page numbers. Click OK."))))

    BATS = lambda: table([["Cave", "Bats"], ["Long Hall", "64"], ["Blue Lake", "12"]], [5, 4], head=False)   # noqa: E731
    pj = d7("# The Long Hall", "The hall is 80 metres long. We saw many bats here.", PIC("tree", "A drawing of a tree at the entrance"), "", "---", "# The Blue Lake", "The water is very cold. Some bats sleep over the lake.", PIC("boat", "A drawing of a boat on the lake"), "", *BATS(), "", "---", "Figures", "", "Index", "", tools=("captions", "tof", "index"), save=sv("Caves"), numbered=True)
    LASTF, LASTI = "p.findIndex(q=>q.t==='Figures')+1", "p.length-1"
    sol = Exp(pj).set("Click the tree. Click Insert Caption. Label: Figure. Click Numbering. Tick Include chapter number, separator - (hyphen). Click OK.", num=CH).js(ADD(0, "Figure", "The entrance"), "Click Insert Caption. Caption: The entrance. Position: Below. Click OK.").js(ADD(1, "Figure", "Our boat"), "Click the boat. Insert the caption Our boat, below.").js(ADD(2, "Table", "Bats in May", True), "Click in the table. Click Insert Caption. Label: Table. Caption: Bats in May. Position: Above. Click OK.") \
        .js(ALL("bats"), "Select bats on page 1. Click Mark Entry > Mark All.").js(MARK("The water", "lake", main="water", sub="lake"), "Select lake. Click Mark Entry. Main entry: water. Subentry: lake. Click Mark.").js(MARK("The hall", "hall", see="See Long Hall"), "Select hall. Click Mark Entry. Cross-reference: See Long Hall. Click Mark.").js(TOF("Figure", LASTF), "Click in the empty line under Figures. Click Insert Table of Figures. Label: Figure. Click OK.").js(IX(2, False, LASTI), "Click in the empty line under Index. Click Insert Index. Columns: 2. Click OK.").save("CAVE SURVEY", folder="Shared")
    out.append(lesson("section-7-quiz-and-project", "Quiz and Project: Slate Valley Cave Survey", "Six quick questions, then you finish a report with captions, a list and an index.",
        quiz("Why is a real caption better than a typed one?", ["Word counts it and puts it in the list", "It is always blue", "It is shorter", "It prints faster"], "A typed number never changes."),
        true_false("One table of figures shows figures and tables together.", False, "It shows the captions with one label."),
        quiz("What do you need for Figure 3-2?", ["Numbered headings", "A bookmark", "An index", "Three columns"], "The 3 is the number of the heading."),
        true_false("Mark All marks every single place of a word.", False, "It marks the first place in each paragraph."),
        quiz('What does {XE "pets:dogs"} do?', ["It puts dogs under pets in the index", "It shows a picture of a dog", "It writes See pets", "It makes a page range"], "The part after the colon is the subentry."),
        quiz("The words of a caption are new, but the list is old. What do you click?", ["Update entire table", "Update page numbers only", "Mark All", "New Label"], "Only this choice brings new words."),
        {**task("Project: a report about two caves", "<p><strong>16 marks.</strong> The report for Slate Valley has pictures, a table and an empty last page.</p>" + ol("Label <strong>Figure</strong>: with chapter number and hyphen. (2)", "Tree: caption <strong>The entrance</strong>. Boat: caption <strong>Our boat</strong>. Both below. (4)", "Table: label <strong>Table</strong>, caption <strong>Bats in May</strong>, above. (2)", "Mark <strong>bats</strong> in every paragraph. (1)", "Mark <strong>lake</strong> in the text on page 2: main entry <strong>water</strong>, subentry <strong>lake</strong>. Mark <strong>hall</strong> in the text on page 1: cross-reference <strong>See Long Hall</strong>. (3)", "Last page: a table of figures for <strong>Figure</strong>, and an index with <strong>2</strong> columns. (3)", "Save as <strong>CAVE SURVEY</strong> in <strong>Shared</strong>. (1)"),
             pj, "Captions first, then the entries, then the two lists.", [CAPS("Figure", "Figure 1-1 The entrance", "Figure 2-1 Our boat"), PLACE("Figure", "below"), CAPS("Table", "Table 1 Bats in May"), PLACE("Table", "above"), ENT("bats is marked in both paragraphs", E_("bats", n=2), fail="Use Mark All."), ENT("lake is under water", E_("water", "lake", n=1)), ENT("hall sends the reader to Long Hall", E_("hall", see="See Long Hall", n=1)), TOK("Figure"), IOK(cols=2), SAVED("CAVE SURVEY", folder="Shared")], sol)},
        learn("What you can do now", "<p>You give long documents real captions, lists and an index, and you keep them right.</p><p>Next: sources. You say where your facts come from, and Word writes the bibliography.</p>", word=tip("a list or an index", "Do all the other tasks first, and insert or update the lists at the end. If you add a caption later, update again. An old list costs marks."))))
    return out


def notes():
    a = d7("# Our street", PIC("lighthouse"), "")
    b = d7("# Houses", PIC("lighthouse"), CAP("Figure", 1, "House A"), "", numbered=True)
    c = d7("# Houses", PIC("lighthouse"), CAP("Figure", 1, "House A"), PIC("tree"), CAP("Figure", 2, "The tree"), "Figures", "", tools=("tof",))
    e = d7(PIC("lighthouse"), CAP("Figure", 1, "The big house"), "Figures", "", tools=("captions", "tof"), js=TOF("Figure") + "{const i=p.findIndex(q=>/cp:/.test(q.f||''));p[i].t='Figure 1 House A';p[i].m=[[p[i].t.length," + json.dumps(CK) + "]];}")
    f = d7("The lift is new.", "Call us if the lift stops.", tools=("index",))
    g = d7("One dog is allowed.", tools=("index",))
    h = d7("The rent is \u00a3450.", "Index", "", tools=("index",), js=MARK("The rent", "rent"))
    return [
        note("caption-labels", "Captions", "<p>A label, a number that Word counts, and your words.</p>", [term("Caption"), term("Label"), term("Position")], ["Click the picture or table.", "Click <strong>Insert Caption</strong>.", "Choose the label and type the words."], CAW, ["caption-labels"], ("A figure", "<p>Give the picture the caption <strong>Figure 1 The lighthouse</strong>.</p>", a, ["You type only the words."]), [("Typing the number", "It never changes.", "Use Insert Caption")], ("Insert it", "<p>Do the example.</p>", a, Exp(a).js(ADD(0, "Figure", "The lighthouse"), "Click the picture. Insert Caption > Figure > The lighthouse > OK.")), REM[1]),
        note("chapter-numbers-in-captions", "Chapter numbers", "<p>Figure 2-1: chapter 2, figure 1.</p>", [term("Chapter number"), term("Separator")], ["Number the headings.", "Click <strong>Insert Caption &gt; Numbering</strong>.", "Tick <strong>Include chapter number</strong>."], CHW, ["chapter-numbers"], ("Figure 1-1", "<p>Turn on chapter numbers for Figure.</p>", b, ["The caption changes at once."]), [("Headings without numbers", "The captions start with 0.", "Use Multilevel List")], ("Turn it on", "<p>Do the example.</p>", b, Exp(b).set("Insert Caption > Numbering > Include chapter number.", num=CH_).js(F9)), REM[2]),
        note("a-table-of-figures", "A table of figures", "<p>All captions with one label, with their pages.</p>", [term("Table of figures")], ["Click where the list should be.", "Click <strong>Insert Table of Figures</strong>.", "Choose the caption label."], TFW, ["table-of-figures"], ("Two figures", "<p>Insert the list in the last line.</p>", c, ["Each line has a page number."]), [("Captions typed by hand", "They are not in the list.", "Use Insert Caption")], ("Insert the list", "<p>Do the example.</p>", c, Exp(c).js(TOF("Figure"), "Click in the last line. Insert Table of Figures > Figure > OK.")), REM[3]),
        note("change-it-and-update-it", "Update", "<p>First the numbers, then the list.</p>", [term("Update entire table")], ["Press <kbd>Ctrl</kbd> + <kbd>A</kbd>, then <kbd>F9</kbd>.", "Click <strong>Update Table &gt; Update entire table</strong>."], UPW, ["update-the-list"], ("New words", "<p>The caption is new. Update the list.</p>", e, ["The list has the words of the caption."]), [("Typing in the list", "The next update deletes it.", "Change the caption")], ("Update it", "<p>Do the example.</p>", e, Exp(e).js(TOF("Figure", 0), "Update Table > Update entire table.")), REM[4]),
        note("mark-index-entries", "Index entries", "<p>A hidden field after an important word.</p>", [term("Index"), term("Index entry"), term("Mark All")], ["Select the word.", "Click <strong>Mark Entry</strong>.", "Click <strong>Mark</strong> or <strong>Mark All</strong>."], XEW, ["index-entries"], ("Every lift", "<p>Mark all paragraphs with <strong>lift</strong>.</p>", f, ["Each paragraph has one entry."]), [("Marking Lift and lift together", "Mark All looks at capital letters.", "Mark both")], ("Mark it", "<p>Do the example.</p>", f, Exp(f).js(ALL("lift"), "Select lift. Mark Entry > Mark All.")), REM[5]),
        note("subentries-see-and-page-ranges", "Special entries", "<p>Subentry, cross-reference and page range.</p>", [term("Subentry"), term("Cross-reference in an index"), term("Page range")], ["Type the main entry and the subentry.", "Or choose <strong>Cross-reference</strong>.", "Or choose <strong>Page range</strong> and a bookmark."], SUW, ["subentries-see-ranges"], ("Dogs under pets", "<p>Mark <strong>dog</strong> as pets, subentry dogs.</p>", g, ["The code has a colon."]), [("See with a page number", "The reader goes to the wrong place.", "A See entry has no page")], ("Mark it", "<p>Do the example.</p>", g, Exp(g).js(MARK("One dog", "dog", main="pets", sub="dogs"), "Select dog. Mark Entry: pets, dogs. Mark.")), REM[6]),
        note("make-the-index-and-update-it", "The index", "<p>Word makes it from the entries.</p>", [term("Update Index")], ["Hide the codes with \u00b6.", "Click <strong>Insert Index</strong>.", "After changes, click <strong>Update Index</strong>."], IXW, ["make-the-index"], ("A small index", "<p>Insert the index in the last line.</p>", h, ["It is sorted from A to Z."]), [("Correcting the index", "The next update brings the mistake back.", "Correct the entry")], ("Insert it", "<p>Do the example.</p>", h, Exp(h).js(IX(), "Click in the last line. Insert Index > OK.")), REM[7]),
    ]


CH_ = {"Figure": {"ch": True, "sep": "-"}}

if __name__ == "__main__":
    write_section(7, lessons())
    write_notes(7, "Section 7 Notes: Captions, Figures and an Index", "Notes for Word Expert Section 7: captions, chapter numbers, tables of figures, index entries and the index, with practice tasks.", notes())
