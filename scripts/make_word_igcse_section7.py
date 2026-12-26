"""Builds content/word-igcse/section-7.json (Word for IGCSE ICT, Section 7 Links and Proofing). Run: python3 scripts/make_word_igcse_section7.py
Word commands used here, for Microsoft 365: Home > Replace (Match case, Find whole words only), Insert > Bookmark, Insert > Link (Existing File or Web Page, Place in This Document, E-mail Address), Ctrl + click,
right-click > Edit Hyperlink, Remove Hyperlink, Paragraph box > Line and Page Breaks (Widow/Orphan control, Keep with next, Keep lines together), Home > Show/Hide."""
from make_word_igcse_section1 import FOLDERS, TIP_NAME
from make_word_igcse_section2 import LCS, LCT
from make_word_igcse_section3 import LCB2
from word_igcse_lib import *

T = {
    "Replacements message": "The box that tells you how many words were changed.",
    "Bookmark": "A name for a place in a document, so that a link can go there.",
    "Hyperlink": "Words or a picture that you click to go to another place.",
    "Text to display": "The words of a link that the reader sees.",
    "Address (of a link)": "Where the link goes: a file, a web page or an email address.",
    "Widow": "The last line of a paragraph, alone at the top of a page.",
    "Orphan": "The first line of a paragraph, alone at the bottom of a page.",
    "Widow/Orphan control": "The setting that never leaves one line of a paragraph alone.",
    "Keep with next": "Keeps a paragraph on the same page as the next one.",
    "Keep lines together": "Keeps all the lines of a paragraph on one page.",
    "Source document": "The paper or file with the right data, to compare with yours.",
}
REM = {
    1: ["Tick Match case and Find whole words only, if the task needs an exact word.", "Take the screenshot when the number of changes shows."],
    2: ["Select the words first, then add the bookmark.", "A bookmark name has no spaces."],
    3: ["Select the exact words, then click Link.", "A web address starts with https://"],
    4: ["Test every link before you save.", "Edit changes the address. Remove keeps the words but takes the link away."],
    5: ["A widow is the last line alone. An orphan is the first line alone.", "Widow/Orphan control repairs both."],
    6: ["Use Keep with next for headings, and for the rows of a small table.", "Find an empty page with the \u00b6 button, and delete what makes it."],
    7: ["The spelling check does not find a right word in the wrong place.", "Compare names, dates and numbers with the source, letter by letter."],
}
term = cards(T)
REPW = {"path": "Home > Replace", "win": "Ctrl + H", "mac": "Edit > Find > Replace", "note": "Click <strong>More &gt;&gt;</strong> for <strong>Match case</strong> and <strong>Find whole words only</strong>. After <strong>Replace All</strong>, a message shows the number."}
MARKW = {"path": "Insert > Bookmark", "note": "In the exam, take a screenshot of the Bookmark box, if the task asks for evidence. To see bookmarks on the page: <strong>File</strong> &gt; <strong>Options</strong> &gt; <strong>Advanced</strong> &gt; <strong>Show bookmarks</strong>."}
LINKW = {"path": "Insert > Link", "win": "Ctrl + K", "mac": "Command + K", "mouse": "Right-click the selected words, then click Link", "note": "Choose on the left: <strong>Existing File or Web Page</strong>, <strong>Place in This Document</strong> or <strong>E-mail Address</strong>."}
TESTW = {"path": "Ctrl + click on the link", "mouse": "Right-click the link, then click Edit Hyperlink, Open Hyperlink or Remove Hyperlink", "note": "On a Mac, one click opens the link."}
KEEPW = {"path": "Home > Paragraph (small arrow) > Line and Page Breaks", "note": "For a table, select all the rows but the last one, then tick <strong>Keep with next</strong>. Also useful: <strong>Table Layout</strong> &gt; <strong>Properties</strong> &gt; <strong>Row</strong>, and clear <strong>Allow row to break across pages</strong>."}
SHOWW = {"path": "Home > \u00b6 (Show/Hide)", "win": "Ctrl + Shift + 8", "note": "An empty page often comes from an extra page break, a section break or some empty paragraphs."}
PROOFW = {"path": "Review > Spelling & Grammar", "win": "F7", "note": "Then read the whole page yourself. Word does not know your names, dates and prices."}
TIP_COUNT = tip("evidence of the replace", "Some tasks ask: <em>show how many replacements were made</em>. The screenshot must show the message with the number.")
TIP_BM = tip("exact names", "The name of a bookmark is marked letter by letter. <strong>Prices</strong> and <strong>prices</strong> are not the same for the examiner.")
TIP_TEXT = tip("only the named words", "If the task says: make the words <em>ticket page</em> a link, do not include the space or the full stop after them.")
TIP_TEST = tip("test it", "A link with a typing mistake looks fine on paper. Only a test shows that it works.")
TIP_WO = tip("the instruction in one line", "Papers often end with: <em>there are no widows or orphans, no blank pages, and lists and tables are not split over two pages</em>. That is a checklist for this section.")
TIP_SPLIT = tip("look at every page", "Zoom out and look at the bottom of each page. Is there a heading alone, or half of a list?")
TIP_PROOF = tip("mistakes that somebody put there", "Source files can have mistakes on purpose, often three or four. The task says: spell check and proofread.")
A5 = {"size": "a5", "margins": [2, 2, 2, 2]}
ST = style_defs(LCT, LCS, LCB2)
t_, s_, b_ = (lambda w: styled(w, LCT)), (lambda w: styled(w, LCS)), (lambda w: styled(w, LCB2))
WEB = "https://larkmere-clocks.example/tickets"
MAIL = "info@larkmere-clocks.example"


def marked(q, words, l):
    """A paragraph with a look (a link or a bookmark) on some words."""
    t, ls = words_of(q), looks(q)
    i = t.index(words)
    for k in range(i, i + len(words)):
        ls[k] = look_add(ls[k], l)
    return pack(t, ls, "" if isinstance(q, str) else q.get("f", ""))

# The space under the title in points: it decides where the pages end (see scripts/test_word_igcse_tasks.js: the start must have the mistake, and the solution must not)
SA_W, SA_O, SA_H, SA_T, SA_X = 22, 22, 24, 16, 10
G = ["Rules for Guests", "Every guest gets a map. A guest with a big bag leaves it at the door. Guests under eight come with an adult.", "The night guest book is in the long hall. Please write your name in it, guest or not. The guesthouse next door has free rooms."]
G2 = ["Rules for Guests", "Every visitor gets a map. A visitor with a big bag leaves it at the door. Guests under eight come with an adult.", "The night visitor book is in the long hall. Please write your name in it, visitor or not. The guesthouse next door has free rooms."]
V = [t_("Visitor Guide"), b_("Welcome to Larkmere Clock Museum. On this page you find the opening times, the prices and the way to the cafe. If you are hungry, start at the end."), s_("Opening times"), b_("We are open from ten to five, but not on Tuesdays. On Fridays you can stay until nine."), s_("Prices"), b_("A day ticket is 6.50. The night tour is 12.00. Children under five and clocks are free."), s_("Clock Cafe"), b_("The cafe is behind the long hall. The hot chocolate is famous, and the cake is gone by three.")]
LK = ["bookmark", "link", "select"]
LF = {"linkfiles": ["map.docx", "menu.docx", "prices.xlsx"]}
VB = [V[0], V[1], marked(V[2], "Opening times", "bm:Times"), V[3], marked(V[4], "Prices", "bm:Prices"), V[5], marked(V[6], "Clock Cafe", "bm:Cafe"), V[7]]
END = [b_("Print our map before you come."), b_("Buy your ticket on our web page."), b_("Questions? Write to the museum.")]


def guide(a=("the prices", link("b", "Prices")), c=link("f", "map.docx"), w=link("w", WEB), m=link("m", MAIL)):
    return [V[0], marked(V[1], *a) if a else V[1], *VB[2:], marked(END[0], "our map", c) if c else END[0], marked(END[1], "web page", w) if w else END[1], marked(END[2], "the museum", m) if m else END[2]]
FL = ["para", "select", "print", "flow"]
L1 = "In the winter of 1911, the river froze and the trams stopped. For nine days nobody could come to the station, so the clock keeper wound all the clocks alone. He slept in the ticket office with a hot brick at his feet. On the last night he heard a clock strike that he did not know."
L2 = "He took his lamp and went to look for it. It was not in the long hall, and it was not in the tower. He found it at last in the cellar, behind a wall of old boxes. It was a small wooden clock with a painted moon, and it was going. Nobody knows who wound it. We still have the moon clock, and it still goes. Once a year, on the same night, somebody has to sleep in the ticket office and listen. So far, nobody has heard anything, but one visitor found a warm brick in the morning."
L3 = "If you want to be the next listener, write your name in the book at the front desk. Bring your own pillow. We have the brick."
L0 = "Every clock in this museum has a story, but only one of them has a ghost. The old station was built in 1788, and for a hundred years it was the busiest place in the valley. Farmers came with cheese, soldiers came with letters, and once a circus came with an elephant who was afraid of trains. All of them looked at the same clock on the wall. When the last train left, the people of the town could not let the clocks stop. They took turns to wind them, one family for each week. That is how the museum started, without a plan and without any money, and with forty clocks that all showed another time."
NW = LCB2[2] + " nw"
A53 = {**A5, "margins": [3, 3, 2, 2]}



def story(f=NW, sa=12, intro=True):
    return [styled("The Moon Clock", (LCT[0], LCT[1], f"al:center ls:1 sa:{sa}")), *([styled(L0, (LCB2[0], LCB2[1], f))] if intro else []), styled(L1, (LCB2[0], LCB2[1], f)), styled(L2, (LCB2[0], LCB2[1], f)), styled(L3, (LCB2[0], LCB2[1], f))]
TT = [["Clock", "Room", "Year"], ["Dragon clock", "Tower", "1788"], ["Moon clock", "Cellar", "1650"], ["Water clock", "Garden", "1130"], ["Cuckoo clock", "Cafe", "1902"]]
TBL = lambda kn="": table(TT, [3.6, 3.6, 3.6], f=lambda r, c: "ls:1 sa:0" + (" kn" if kn and r < len(TT) - 1 else ""))   # noqa: E731



def keep(kn="", sa=12, extra=(), tkn=""):
    head = lambda w: styled(w, (LCS[0], LCS[1], LCS[2] + kn))   # noqa: E731
    return [styled("A Walk Through Time", (LCT[0], LCT[1], f"al:center ls:1 sa:{sa}")), styled(L0, LCB2), styled(L1, LCB2), styled(L2, LCB2), *extra, head("The five oldest clocks"), *TBL(tkn), styled(L3, (LCB2[0], LCB2[1], LCB2[2] + " sb:8"))]
EYE = "The clock repair workshop is open on Saturday. Bring you're clock form ten to four. Our experts will look at it for free. The the workshop is in the cellar.Please do not wind the clock before you come."
EYE2 = "The clock repair workshop is open on Saturday. Bring your clock from ten to four. Our experts will look at it for free. The workshop is in the cellar. Please do not wind the clock before you come."
SRC = "<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Ticket</th><th scope=\"col\">Price</th><th scope=\"col\">Day</th></tr></thead><tbody><tr><th scope=\"row\">Day ticket</th><td>6.50</td><td>every day but Tuesday</td></tr><tr><th scope=\"row\">Night tour</th><td>12.00</td><td>Friday</td></tr><tr><th scope=\"row\">Family ticket</th><td>15.00</td><td>every day but Tuesday</td></tr></tbody></table>"


def lessons():
    out = []
    FT7 = ["find", "snip", "select"]
    out.append(lesson(
        "replace-and-show-how-many", "Replace Exactly and Show How Many", "Replace only the right words, and prove how many there were.",
        learn("Not every match is right",
              "<p>Replace <strong>guest</strong> with <strong>visitor</strong>. But look at the last word in the text: guesthouse.</p><!--term-->"
              "<ol><li>Click <strong>Replace</strong>. Find what: <strong>guest</strong>. Replace with: <strong>visitor</strong>.</li><li>Tick <strong>Match case</strong> and <strong>Find whole words only</strong>.</li><li>Click <strong>Replace All</strong> and read the message.</li><li>Click <strong>Screenshot</strong> while the message shows.</li></ol>",
              terms=[term("Replacements message")], image=img("replace-and-count"), doc=doc(*G, tools=FT7), after="<p>Four words changed. <strong>Guests</strong> has a capital letter and an s, and <strong>guesthouse</strong> is another word.</p>", word=REPW, cheat=cheat(("Find whole words only", "guest, but not guesthouse"), ("Match case", "guest, but not Guest"))),
        quiz("You replace art with craft, and nothing is ticked. What happens to the word start?", ["It becomes stcraft", "Nothing", "It becomes craft", "It is deleted"], "The letters art are in start. Find whole words only stops this."),
        learn("Count first",
              "<p>Do you want to know the number before you change anything? The box counts for you.</p><ol><li>Open <strong>Replace</strong> and type <strong>clock</strong> at <strong>Find what</strong>.</li><li>Read how many matches there are.</li><li>Tick <strong>Find whole words only</strong>. Is the number the same?</li></ol>",
              doc=doc("The clock cafe has one clock on each wall. The clocks do not agree. If you want to know the time, ask the clockmaker.", tools=FT7), after="<p>Without the tick, <strong>clocks</strong> and <strong>clockmaker</strong> count too.</p>", word=TIP_COUNT, remember=REM[1]),
        predict("A page has: Tour, tour, tours and detour. You replace tour, with Match case and whole words only. How many changes are there?", ["1", "2", "3", "4"], "Only tour matches. Tour has a capital, and tours and detour are other words."),
        fill("Complete the sentences.", ["To leave guesthouse as it is,", "tick Find [[whole words]] only.", "The number of changes is in the", "[[message]]."], ["Match case", "header"], "It shows right after Replace All."),
        task("Find the mistake: too many changes",
             "<p>Somebody replaced <strong>cat</strong> with <strong>dog</strong>, with nothing ticked. Two words are wrong now.</p><p>Repair the two words. Do not change the word <strong>dog</strong> where it is right.</p>",
             (d := doc("The museum dog sleeps on the ticket machine. Please do not wake the dog. You find the dogalogue of all clocks at the front desk, and a guide shows you the lodogion of the oldest one.", tools=["find", "select"])), "Read the last sentence. There were a catalogue and a location in it.", [HAS("the catalogue of all clocks", "The word catalogue is right", "Look at dogalogue."), HAS("the location of the oldest one", "The word location is right", "Look at lodogion."), HAS("The museum dog sleeps", "The dog is still there", "Click Undo and change only the two words."), HAS("do not wake the dog", "The second dog is still there", "Click Undo and change only the two words.")],
             Sol(d).replace("dogalogue", "catalogue").replace("lodogion", "location")),
        task("Your turn: replace and prove it",
             "<ol><li>Replace every <strong>train</strong> with <strong>tram</strong>. Do not change <strong>Trains</strong> or <strong>training</strong>.</li><li>Take a <strong>screenshot</strong> that shows the number of changes.</li></ol>",
             (d := doc("Trains in Larkmere", "The train stops at the museum. If you miss the train, wait twenty minutes for the next train.", "Imani is training to drive the night train. The first train leaves at six.", tools=FT7)), "Tick both boxes, click Replace All and then Screenshot.", [HAS("The tram stops at the museum. If you miss the tram, wait twenty minutes for the next tram.", "The second paragraph is right", "Use Replace All."), HAS("Imani is training to drive the night tram. The first tram", "The last paragraph is right", "Tick Find whole words only."), HAS("Trains in Larkmere", "The title did not change", "Tick Match case."), SNIP("Find and Replace: 5", "A screenshot shows the 5 changes")],
             (lambda s: (s.d.__setitem__("paras", ["Trains in Larkmere", "The tram stops at the museum. If you miss the tram, wait twenty minutes for the next tram.", "Imani is training to drive the night tram. The first tram leaves at six."]), s.say("Replace: train with tram. Tick Match case and Find whole words only. Click Replace All."), s.snip("Find and Replace: 5 changes", "Click Screenshot while the message shows 5 changes."))[-1])(Sol(d))),
    ))

    out.append(lesson(
        "add-bookmarks", "Add Bookmarks", "Give a name to a place in your document.",
        learn("Name a place",
              "<p>A long document needs places that you can jump to. You mark them with bookmarks.</p><!--term-->"
              "<ol><li>Select the heading <strong>Prices</strong>.</li><li>Click <strong>Bookmark</strong>, type <strong>Prices</strong> and click <strong>Add</strong>.</li><li>Click <strong>\u00b6</strong>. The bookmark shows in grey brackets.</li></ol>",
              terms=[term("Bookmark")], image=img("bookmark-and-link"), doc=doc(*V, tools=LK, styles=ST, **LF), after="<p>A reader does not see a bookmark. It only helps links to find the place.</p>", word=MARKW, cheat=cheat(("Insert > Bookmark", "A name for a place"))),
        quiz("Which of these is a good bookmark name?", ["Opening_times", "Opening times", "1st_page", "Prices!"], "No spaces and no signs, and the first character is a letter."),
        learn("Go there, or take it away",
              "<p>This guide has two bookmarks. One of them is not needed any more.</p><ol><li>Click <strong>Bookmark</strong>. Click <strong>Cafe</strong> in the list, then <strong>Go To</strong>.</li><li>Open the box again. Click <strong>Old_times</strong> and <strong>Delete</strong>.</li></ol>",
              doc=doc(*V[:2], marked(V[2], "Opening times", "bm:Old_times"), *V[3:6], marked(V[6], "Clock Cafe", "bm:Cafe"), V[7], tools=LK, styles=ST, **LF), after="<p>The words of the heading are still there. Only the name is gone.</p>", word=TIP_BM, remember=REM[2]),
        predict("You add a bookmark called Prices at a heading. Later you add Prices again, at another heading. What happens?", ["The name moves to the new place", "There are two bookmarks called Prices", "The first heading is deleted", "Word closes"], "A name can stand for only one place."),
        fill("Complete the sentences.", ["First [[select]] the words,", "then click Bookmark.", "A bookmark name has no", "[[spaces]]."], ["delete", "letters"], "Use an underscore, as in Night_tour."),
        task("Find the mistake: a name in the wrong place",
             "<p>The bookmark <strong>Prices</strong> is at the heading <strong>Opening times</strong>. It should be at the heading <strong>Prices</strong>.</p>",
             (d := doc(*V[:2], marked(V[2], "Opening times", "bm:Prices"), *V[3:], tools=LK, styles=ST, **LF)), "Select the heading Prices and add the same name again. The name moves.", [MARK("Prices", "Prices")],
             (lambda s: (s.d["paras"].__setitem__(2, V[2]), s.d["paras"].__setitem__(4, marked(V[4], "Prices", "bm:Prices")), s.say("Select the heading Prices. Bookmark: type Prices and click Add."))[-1])(Sol(d))),
        task("Your turn: three bookmarks",
             "<p>Add these bookmarks at the three headings:</p><ul><li><strong>Times</strong> at the heading Opening times</li><li><strong>Prices</strong> at the heading Prices</li><li><strong>Cafe</strong> at the heading Clock Cafe</li></ul>",
             (d := doc(*V, tools=LK, styles=ST, **LF)), "Select each heading before you open the box.", [MARK("Times", "Opening times"), MARK("Prices", "Prices"), MARK("Cafe", "Clock Cafe")],
             (lambda s: ([s.d["paras"].__setitem__(k, marked(V[k], w, f"bm:{n}")) for k, w, n in ((2, "Opening times", "Times"), (4, "Prices", "Prices"), (6, "Clock Cafe", "Cafe"))], s.say("Select Opening times. Bookmark: Times, Add.", "Select Prices. Bookmark: Prices, Add.", "Select Clock Cafe. Bookmark: Cafe, Add."))[-1])(Sol(d))),
    ))

    out.append(lesson(
        "add-links", "Links to a Place, a File, a Web Page and an Email", "Turn words into links that go to four kinds of places.",
        learn("A link in the document",
              "<p>The bookmarks are there. Now the reader can jump to them.</p><!--term-->"
              "<ol><li>In the first paragraph, select the words <strong>the prices</strong>.</li><li>Click <strong>Link</strong>. Link to: <strong>Place in This Document</strong>. Bookmark: <strong>Prices</strong>. Click <strong>OK</strong>.</li><li>Click in the blue words and click <strong>Open Link</strong>.</li></ol>",
              terms=[term("Hyperlink")], image=img("four-links"), doc=doc(*VB, *END, tools=LK, styles=ST, **LF), after="<p>The page jumps to the heading Prices. In Word, hold <kbd>Ctrl</kbd> and click the link.</p>", word=LINKW, cheat=cheat(("Insert > Link", "Makes words into a link"), ("Place in This Document", "A link to a bookmark"))),
        quiz("You want to link to a place in the same document. What do you need first?", ["A bookmark", "A web page", "A second file", "An email address"], "Headings with a heading style work too, but exam tasks usually name a bookmark."),
        learn("Three other places",
              "<p>The words that you see and the address behind them are two things.</p><!--term--><!--term-->"
              f"<ol><li>Select <strong>our map</strong>. Link to: <strong>Existing File</strong>, <strong>map.docx</strong>.</li><li>Select <strong>our web page</strong>. Link to: <strong>Web Page</strong>, <strong>{WEB}</strong></li><li>Select <strong>the museum</strong> in the last line. Link to: <strong>E-mail Address</strong>, <strong>{MAIL}</strong></li></ol>",
              terms=[term("Text to display"), term("Address (of a link)")], doc=doc(*VB, *END, tools=LK, styles=ST, **LF), after="<p>In Word, an email address gets the word <strong>mailto:</strong> in front of it by itself.</p>", word=TIP_TEXT, cheat=cheat(("Existing File or Web Page", "A link to a file or an address"), ("E-mail Address", "Opens a new message")), remember=REM[3]),
        predict("You link the words our map to map.docx. Then you send only your document to a friend, without the other file. What happens when he clicks the link?", ["It does not work", "The map opens", "A new message opens", "The words change"], "A link to a file is only the way to it. The file must be there too."),
        fill("Complete the sentences.", ["The words that a reader sees are", "the text to [[display]].", "A web address starts with", "[[https://]]."], ["print", "www@"], "Copy an address if you can. Then there is no typing mistake."),
        task("Find the mistake: too many words",
             f"<p>The task said: make the words <strong>web page</strong> a link to <strong>{WEB}</strong>. Somebody made the whole sentence a link.</p>",
             (d := doc(marked(END[1], "Buy your ticket on our web page.", link("w", WEB)), tools=LK, styles=ST, **LF)), "Click in the link and click Remove Link. Then select only the two words.", [LINK("web page", "w", WEB)],
             (lambda s: (s.d["paras"].__setitem__(0, marked(END[1], "web page", link("w", WEB))), s.say("Click in the link. Remove Link.", f"Select web page. Link to: Web Page, {WEB}"))[-1])(Sol(d))),
        task("Your turn: four links",
             f"<ol><li>In the first paragraph: <strong>the opening times</strong> to the bookmark <strong>Times</strong>.</li><li>In the first paragraph: <strong>the cafe</strong> to the bookmark <strong>Cafe</strong>.</li><li>In the last lines: <strong>our map</strong> to the file <strong>map.docx</strong>.</li><li>In the last lines: <strong>the museum</strong> to the email address <strong>{MAIL}</strong></li></ol>",
             (d := doc(*VB, *END, tools=LK, styles=ST, **LF)), "Select exactly these words, without the comma or the full stop.", [LINK("the opening times", "b", "Times"), LINK("the cafe", "b", "Cafe", in_="Welcome"), LINK("our map", "f", "map.docx"), LINK("the museum", "m", MAIL, in_="Questions")],
             (lambda s: (s.d["paras"].__setitem__(1, marked(marked(V[1], "the opening times", link("b", "Times")), "the cafe", link("b", "Cafe"))), s.d["paras"].__setitem__(8, marked(END[0], "our map", link("f", "map.docx"))), s.d["paras"].__setitem__(10, marked(END[2], "the museum", link("m", MAIL))),
                         s.say("Select the opening times. Link to: Place in This Document, Times.", "Select the cafe. Link to: Place in This Document, Cafe.", "Select our map. Link to: Existing File, map.docx.", f"Select the museum. Link to: E-mail Address, {MAIL}"))[-1])(Sol(d))),
    ))

    out.append(lesson(
        "test-edit-and-remove-links", "Test, Edit and Remove Links", "Check that every link works, and repair or remove the others.",
        learn("Click them all",
              "<p>Every link looks the same: blue with a line. You must test it to know if it works.</p>"
              "<ol><li>Click in <strong>the prices</strong> and click <strong>Open Link</strong>.</li><li>Do the same with <strong>our map</strong>, <strong>web page</strong> and <strong>the museum</strong>.</li><li>Which one does not work?</li></ol>",
              image=img("parts-of-a-link"), doc=doc(*guide(c=link("f", "mpa.docx")), tools=LK, styles=ST, **LF), after="<p>The file name of the map has a typing mistake: <strong>mpa.docx</strong>.</p>", word=TESTW, cheat=cheat(("Ctrl + click", "Opens a link to test it"))),
        quiz("A link goes to the wrong web page. The words are right. What do you do?", ["Edit the link and change the address", "Type the words again in blue", "Delete the sentence", "Make the words bold"], "The words and the address are two things. Change only the wrong one."),
        learn("Repair one, remove one",
              "<p>The museum has a new email address, and the map is no longer a link.</p>"
              "<ol><li>Click in <strong>the museum</strong> in the last line. Click <strong>Link</strong>. Change <strong>info</strong> to <strong>hello</strong> and click <strong>OK</strong>.</li><li>Click in <strong>our map</strong> and click <strong>Remove Link</strong>.</li></ol>",
              doc=doc(*guide(), tools=LK, styles=ST, **LF), after="<p>After Remove Link, the words are normal text again.</p>", word=TIP_TEST, cheat=cheat(("Edit Hyperlink", "Changes the address"), ("Remove Hyperlink", "The words stay, the link goes")), remember=REM[4]),
        predict("You delete the bookmark Prices. What happens to a link that goes to it?", ["It is still blue, but it does not work", "It goes to the next heading", "Its words are deleted", "It turns black"], "Word does not tell you. You find it only when you test."),
        fill("Complete the sentences.", ["To test a link in Word, hold", "[[Ctrl]] and click it.", "To keep the words but not the", "link, use [[Remove]] Hyperlink."], ["Shift", "Edit"], "Both are on the right-click menu too."),
        task("Find the mistake: which link is wrong?",
             "<p>Test the four links. <strong>One</strong> of them does not go to the right place. Repair it. The words of the links are right.</p><ul><li><strong>the prices</strong>: the bookmark Prices</li><li><strong>our map</strong>: the file map.docx</li>" + f"<li><strong>web page</strong>: {WEB}</li><li><strong>the museum</strong>: {MAIL}</li></ul>",
             (d := doc(*guide(a=("the prices", link("b", "Cafe"))), tools=LK, styles=ST, **LF)), "Click in each link and use Open Link. Compare with the list.", [LINK("the prices", "b", "Prices"), LINK("our map", "f", "map.docx"), LINK("web page", "w", WEB), LINK("the museum", "m", MAIL, in_="Questions")], (lambda s: (s.d.__setitem__("paras", guide()), s.say("Open Link shows that the prices goes to the cafe.", "Click in the prices. Link: choose the bookmark Prices."))[-1])(Sol(d))),
        task("Your turn: edit, remove, add",
             f"<ol><li><strong>Edit</strong> the link <strong>web page</strong>: the new address is <strong>https://larkmere-clocks.example/shop</strong></li><li><strong>Remove</strong> the link from <strong>the museum</strong>. The words stay.</li><li><strong>Add</strong> a link: <strong>the cafe</strong>, in the first paragraph, to the bookmark <strong>Cafe</strong>.</li><li><strong>Test</strong> your new link with Open Link.</li></ol>",
             (d := doc(*guide(), tools=LK, styles=ST, **LF)), "Click in a link before you edit or remove it. Select the words for a new one.", [LINK("web page", "w", "https://larkmere-clocks.example/shop"), chk("link", "\u201cthe museum\u201d is not a link any more", "\u201cthe museum\u201d {got}. Click in it and use Remove Link.", words="the museum", in_="Questions", none=True, is_={}), HAS("Write to the museum.", "The words \u201cthe museum\u201d are still there", "Click Undo. Use Remove Link, not Delete."), LINK("the cafe", "b", "Cafe", in_="Welcome"), LINK("the prices", "b", "Prices"), chk("tried", "You tested the link \u201cthe cafe\u201d", "This link is not tested yet: {got}. Click in it and use Open Link.", is_=["the cafe"])],
             (lambda s: (s.d.__setitem__("paras", guide(w=link("w", "https://larkmere-clocks.example/shop"), m=None)), s.d["paras"].__setitem__(1, marked(s.d["paras"][1], "the cafe", link("b", "Cafe"))), s.jobs.__setitem__("tried", ["the cafe"]), s.say("Click in web page. Link: change tickets to shop.", "Click in the museum. Remove Link.", "Select the cafe. Link to: Place in This Document, Cafe.", "Click in the cafe. Open Link."))[-1])(Sol(d))),
    ))

    out.append(lesson(
        "widows-and-orphans", "Widows and Orphans", "Never leave one line of a paragraph alone on a page.",
        learn("A line without its friends",
              "<p>Look at the top of page 2. One short line is alone there.</p><!--term--><!--term-->"
              "<ol><li>Scroll to page 2. Do you see the line? It is a widow.</li><li>Click in that paragraph and open the <strong>Paragraph box</strong>.</li><li>Tick <strong>Widow/Orphan control</strong> and click <strong>OK</strong>.</li></ol>",
              terms=[term("Widow"), term("Orphan")], image=img("widow-and-orphan"), doc=paper(*story(sa=SA_W), page=A53, tools=FL, styles=ST), after="<p>Word moved one more line to page 2, so now there are two lines together.</p>", word=KEEPW, cheat=cheat(("Widow", "Last line alone at the top"), ("Orphan", "First line alone at the bottom"))),
        quiz("The first line of a paragraph is alone at the bottom of page 3. What is it called?", ["An orphan", "A widow", "A header", "A column break"], "An orphan is left behind at the start. A widow is left over at the end."),
        learn("Turn it on for the whole document",
              "<p>One setting looks after all the pages.</p><!--term-->"
              "<ol><li>Click <strong>Select All</strong>.</li><li>Open the <strong>Paragraph box</strong> and tick <strong>Widow/Orphan control</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Widow/Orphan control")], doc=paper(*story(sa=SA_O), page=A53, tools=FL, styles=ST), after="<p>In a new Word document, it is on already. A source file can have it off, so look at every page.</p>", word=TIP_WO, cheat=cheat(("Widow/Orphan control", "At least two lines together")), remember=REM[5]),
        predict("A paragraph has three lines, and only one line fits at the bottom of page 1. Widow/Orphan control is on. What does Word do?", ["The whole paragraph goes to page 2", "One line stays and two go to page 2", "The letters get smaller", "The first line is deleted"], "One line may not stay alone. Two lines on page 1 would leave one alone on page 2."),
        fill("Complete the sentences.", ["The last line alone at the top of", "a page is a [[widow]].", "The first line alone at the bottom", "is an [[orphan]]."], ["footer", "bookmark"], "Think: an orphan is alone at the start."),
        task("Find the mistake: a widow, repaired with Enter",
             "<p>Somebody saw a widow and pressed <kbd>Enter</kbd> above the paragraph that starts with <strong>He took</strong>, until it looked better. Now there are empty lines, and the next change will make it wrong again.</p><ol><li>Delete the empty lines.</li><li>Turn on <strong>Widow/Orphan control</strong> for all the paragraphs.</li></ol>",
             (d := paper(*(lambda q: [*q[:3], *[styled("", (LCB2[0], LCB2[1], NW))] * 2, *q[3:]])(story(sa=SA_W)), page=A53, tools=FL, styles=ST)), "Click on an empty line and press Delete. Then use Select All and the Paragraph box.", [NO_BLANK, PARA("Widow/Orphan control is on for all the text", "Select All. Paragraph box, Widow/Orphan control.", "Every clock", "In the winter", "He took", "If you want", widow=True)],
             (lambda s: (s.d.__setitem__("paras", story(LCB2[2], SA_W)), s.say("Click on each empty line and press Delete.", "Select All. Paragraph box: tick Widow/Orphan control."))[-1])(Sol(d))),
        task("Your turn: in columns too",
             "<p>Widows and orphans can also happen in columns. In this page, the text goes from column 1 to column 2 with <strong>one line alone</strong>.</p><ol><li>Turn on <strong>Widow/Orphan control</strong> for the three paragraphs under the title.</li><li>Set the space after these three paragraphs to <strong>8 pt</strong>.</li></ol>",
             (d := paper(*story(sa=21, intro=False), page={"cols": 2, "gap": 1, "margins": [2, 2, 2, 2], "size": "a5", "orient": "landscape"}, tools=FL, styles=ST)), "Select the three paragraphs first. Both settings are in the same box.", [PARA("Widow/Orphan control is on", "Paragraph box, Widow/Orphan control.", "In the winter", "He took", "If you want", widow=True), PARA("There are 8 pt after each paragraph", "Paragraph box, After 8.", "In the winter", "He took", "If you want", after=8)],
             Sol(d).form(["In the winter", "He took", "If you want"], "Select the three paragraphs. Paragraph box: After 8, tick Widow/Orphan control.", nw=None, sa="8")),
    ))

    out.append(lesson(
        "keep-things-together", "Keep Things Together and Remove Blank Pages", "Keep headings, lists and tables whole, and take away empty pages.",
        learn("A heading alone",
              "<p>The heading <strong>The five oldest clocks</strong> is at the bottom of page 1. Its table is on page 2.</p><!--term--><!--term-->"
              "<ol><li>Click in the heading and open the <strong>Paragraph box</strong>.</li><li>Tick <strong>Keep with next</strong> and click <strong>OK</strong>.</li></ol>",
              terms=[term("Keep with next"), term("Keep lines together")], image=img("keep-together"), doc=paper(*keep(sa=SA_H), page=A5, tools=FL, styles=ST), after="<p>The heading goes to page 2, to its table. Do not use a page break here: if the text gets shorter, a page break stays in the wrong place.</p>", word=KEEPW, cheat=cheat(("Keep with next", "On the same page as the next paragraph"), ("Keep lines together", "One paragraph is not split"))),
        quiz("A paragraph of five lines is split over two pages, and the task wants it whole. Which setting do you use?", ["Keep lines together", "Keep with next", "Widow/Orphan control", "Justify"], "Keep with next is for two paragraphs. Keep lines together is for the lines of one paragraph."),
        learn("Where does the empty page come from?",
              "<p>Page 2 is empty. Something invisible makes it.</p>"
              "<ol><li>Click <strong>\u00b6</strong>. Now you see <strong>two</strong> page breaks.</li><li>Click on the second one and press <kbd>Delete</kbd>.</li><li>Look at the small pages: there are only two now.</li></ol>",
              doc=paper(t_("Clock News"), b_(L3), "\f", "\f", s_("Next month"), b_("We open the cellar. Bring a lamp."), page=A5, tools=["select", "print", "breaks"], styles=ST), after="<p>An empty page can also come from many empty lines, or from a <strong>Next Page</strong> section break after a page break.</p>", word=SHOWW, cheat=cheat(("\u00b6 (Show/Hide)", "Shows breaks and empty lines")), remember=REM[6]),
        predict("A small table is split over two pages. You tick Keep with next for all the rows but the last. What happens?", ["The whole table goes to the next page", "The last row is deleted", "The table gets smaller", "Only the first row moves"], "Each row stays with the next one, so all of them stay together."),
        fill("Complete the sentences.", ["For a heading, tick Keep with", "[[next]].", "To see page breaks, click the", "button [[\u00b6]]."], ["above", "AutoFit"], "Then select the break and delete it."),
        task("Find the mistake: a table in two parts",
             "<p>The first rows of the table are on page 1, and the others are on page 2. The heading must be with the table, too.</p><p>Use <strong>Keep with next</strong> for the heading and for all the rows but the last. Do not add a page break.</p>",
             (d := paper(*keep(sa=SA_T), page={**A5, "margins": [1.4, 1.4, 2, 2]}, tools=FL, styles=ST)), "Select from the heading to the row Water clock. You can also select the whole table first, and then do the heading.", [FLOWS("The heading and the whole table are on one page", "Use Keep with next for the heading and the rows.", together=[["The five oldest clocks", "Dragon clock"], ["Dragon clock", "Cuckoo clock"]]), chk("breaks", "There is no page break", "Your document has {got}. Delete the page break and use Keep with next.", brk="page", is_=0)],
             (lambda s: (s.d.__setitem__("paras", keep(" kn", SA_T, tkn="kn")), s.say("Select the heading and the rows of the table, but not the last row. Paragraph box: Keep with next."))[-1])(Sol(d))),
        task("Your turn: one document, three problems",
             "<ol><li>Delete what makes the <strong>empty page</strong>.</li><li>Delete the <strong>empty lines</strong>.</li><li>Keep the heading <strong>Next month</strong> with the text under it.</li></ol><p>At the end, the document has <strong>2</strong> pages.</p>",
             (d := paper(t_("Clock News"), b_(L1), "\f", "\f", b_(L2), "", "", b_(L3), s_("Next month"), b_("We open the cellar. Bring a lamp, and do not be afraid of the spider. She was here first."), page=A5, tools=[*FL, "breaks"], styles=ST)), "Click the \u00b6 button. Delete one of the two page breaks and both empty lines.", [FLOWS("There is no empty page", "Delete one page break.", blank=0, pages=2), NO_BLANK, PARA("The heading is kept with its text", "Paragraph box, Keep with next.", "Next month", keep_next=True), HAS("Bring a lamp", "The text is still there", "Click Undo.")],
             (lambda s: (s.d.__setitem__("paras", [t_("Clock News"), b_(L1), "\f", b_(L2), b_(L3), styled("Next month", (LCS[0], LCS[1], LCS[2] + " kn")), b_("We open the cellar. Bring a lamp, and do not be afraid of the spider. She was here first.")]), s.say("Click \u00b6. Delete one of the two page breaks.", "Delete the two empty lines.", "Click in Next month. Paragraph box: Keep with next."))[-1])(Sol(d))),
    ))

    BADT = [["Ticket", "Price", "Day"], ["Day ticket", "6.50", "every day but Thursday"], ["Night tour", "21.00", "Friday"], ["Familly ticket", "15.00", "every day but Tuesday"]]
    GOODT = [["Ticket", "Price", "Day"], ["Day ticket", "6.50", "every day but Tuesday"], ["Night tour", "12.00", "Friday"], ["Family ticket", "15.00", "every day but Tuesday"]]
    out.append(lesson(
        "check-the-document-by-eye", "Check the Document by Eye", "Find the mistakes that the spelling check does not see.",
        learn("Right words, wrong place",
              "<p>The spelling check finds no mistake in this text. But there are four. Can you see them?</p>"
              "<ol><li>Read slowly, one word at a time.</li><li>Look for: a word that sounds the same, two letters that changed places, a word that is there twice, and a missing space.</li><li>Repair them.</li></ol>",
              image=img("proof-checklist"), doc=doc(EYE, tools=["select"]), after="<p><strong>you're</strong>: your. <strong>form</strong>: from. <strong>The the</strong>: The. <strong>cellar.Please</strong>: a space after the full stop.</p>", word=PROOFW, cheat=cheat(("F7", "Spelling and grammar"), ("Read it yourself", "Finds the wrong word in the right spelling"))),
        quiz("Which mistake does a spelling check usually miss?", ["Meet us at the see.", "Meet us at the seee.", "Meet us at hte sea.", "Meat uss at the sea."], "See is a real word. Only a reader knows that it should be sea."),
        learn("Compare with the source",
              "<p>Spelling is not enough. The data must be right, too.</p><!--term-->" + SRC +
              "<ol><li>This is the source. Compare each cell with the page below.</li><li>Find the three mistakes and repair them.</li></ol>",
              terms=[term("Source document")], doc=doc(*table(BADT, [5, 4, 7]), "", tools=["select"]), after="<p>Thursday: Tuesday. 21.00: 12.00. Familly: Family.</p>", word=TIP_PROOF, remember=REM[7]),
        predict("You proofread a document twice, right after you typed it. What often happens?", ["You read what you think is there", "You find all the mistakes", "Word deletes the mistakes", "The page gets longer"], "Your head repairs mistakes while you read. Read aloud, or backwards, one sentence at a time."),
        fill("Complete the sentences.", ["Compare your data with the", "[[source]] document.", "The spelling check does not know", "if a [[real]] word is wrong here."], ["header", "long"], "So read every line yourself."),
        task("Find the mistake: five in one notice",
             "<p>The spelling check found nothing here. There are <strong>five</strong> mistakes. The tour is on <strong>Friday</strong>, starts at <strong>19:30</strong> and costs <strong>12.00</strong>.</p>",
             (d := doc("Night Tour", "Come and hear the clocks in the dark. The tour is on Friday and starts at 19:03. Pleas bring warm shoes. Every one gets hot chocolate, and and the guide carries the lamp. A ticket is 12.00, and children cost 6.00.The tour ends a the front door.", tools=["select"])), "Look at: the time, Pleas, and and, the missing space, and a small word near the end.", [HAS("starts at 19:30.", "The time is right", "Compare the time with the task."), HAS("Please bring", "\u201cPlease\u201d is right", "Read the third sentence."), LACKS("and and", "No word is there twice", "Look at the sentence about hot chocolate."), HAS("6.00. The tour", "There is a space after the full stop", "Look behind 6.00."), HAS("ends at the front door", "The last sentence is right", "A letter is missing in a small word.")],
             (lambda s: (s.d["paras"].__setitem__(1, "Come and hear the clocks in the dark. The tour is on Friday and starts at 19:30. Please bring warm shoes. Every one gets hot chocolate, and the guide carries the lamp. A ticket is 12.00, and children cost 6.00. The tour ends at the front door."), s.say("19:03: change to 19:30.", "Pleas: change to Please.", "and and: delete one.", "6.00.The: type a space after the full stop.", "ends a the: change to at."))[-1])(Sol(d))),
        task("Your turn: text and data",
             "<p>Compare the table with this source and repair it. Then repair the <strong>two</strong> mistakes in the sentence under the table.</p>" + SRC,
             (d := doc("Tickets", *table([["Ticket", "Price", "Day"], ["Day ticket", "6.50", "every day but Tuesday"], ["Nite tour", "12.00", "Monday"], ["Family ticket", "51.00", "every day but Tuesday"]], [5, 4, 7]), "There tickets are at the front desk, wear you also get the map.", tools=["select"])), "There are three wrong cells. In the sentence, look at the words There and wear.", [TAB("The table matches the source", "Compare every cell.", cells=GOODT), HAS("The tickets are at the front desk", "The start of the sentence is right", "Look at the word There."), HAS("where you also get the map", "The end of the sentence is right", "Look at the word wear.")],
             (lambda s: (s.d.__setitem__("paras", ["Tickets", *table(GOODT, [5, 4, 7]), "The tickets are at the front desk, where you also get the map."]), s.say("Nite: Night. Monday: Friday. 51.00: 15.00.", "There: The. wear: where."))[-1])(Sol(d))),
    ))

    GH, GS, GB = ("MG-Head", "b f:georgia s:22", "al:center ls:1 sa:10"), ("MG-Sub", "b f:arial s:14", "ls:1 sb:10 sa:4"), ("MG-Text", "f:calibri s:12", "al:justify ls:1.15 sa:6")
    MG = {"open": "The moss garden at Fern Hall is the quietest place in the valley. You walk on wooden steps, because moss does not like shoes. A walk takes forty minutes, or two hours if you stop for every frog. Moss is very old. It was here before the flowers, and before the frogs. It has no roots, and it drinks the rain with its leaves. On a wet day, one m2 of moss can hold a bucket of water.",
          "walk": "Start at the green gate and go down to the pond. After the pond, the path goes left to the stone bridge. Do not walk on the bridge when it is wet. It is slippery, and the frogs laugh at you. Behind the bridge there is a bench with a view of the hole garden. Many visiters fall asleep there. At the end of the path you see the glass house, where the smallest moss in the valley grows under a big lens.",
          "rules": ["Stay on the wooden steps", "Leave your dog at the gate", "Do not feed the frogs", "Speak softly"], "end": "The garden is open form April to October. For groups, please write to us. More about moss is on our web page."}
    mfix = {"walk": MG["walk"].replace("hole garden", "whole garden").replace("visiters", "visitors"), "end": MG["end"].replace("form April", "from April")}
    MWEB, MMAIL = "https://fern-hall.example/moss", "garden@fern-hall.example"

    def moss(done=False):
        o = MG["open"].replace("wooden steps", "wooden steps")
        first, walk, end = styled(o, GB), styled(mfix["walk"] if done else MG["walk"], GB), styled(mfix["end"] if done else MG["end"], GB)
        head = styled("Garden Rules", (GS[0], GS[1], GS[2] + (" kn" if done else "")))
        rules = [styled(x, (GB[0], GB[1], "ls:1.15 li:bullet" + (" kn" if done and k < 3 else ""))) for k, x in enumerate(MG["rules"])]
        if done:
            walk = marked(walk, "Start", "bm:Walk") if False else walk
            first = marked(first, "m2", "")
            head = marked(head, "Garden Rules", "bm:Rules")
            end = marked(marked(end, "write to us", link("m", MMAIL)), "web page", link("w", MWEB))
        return [styled("Fern Hall Moss Garden", (GH[0], GH[1], f"al:center ls:1 sa:{SA_X}")), first, styled("The Walk", GS), walk, head, *rules, end]
    out.append(lesson(
        "section-7-quiz-and-exam-task", "Section 7 Quiz and Exam Task", "Check what you know, then finish the guide to a moss garden.",
        learn("What you can do now", "<p>You have finished the first seven lessons. Now you can:</p><ul><li>replace only the right words, and show how many</li><li>add, move and delete bookmarks</li><li>link to a place, a file, a web page and an email address</li><li>test, edit and remove links</li><li>find widows and orphans</li><li>keep headings, lists and tables together</li><li>remove empty pages</li><li>proofread by eye</li></ul><p>This lesson has a short quiz and an exam-style task.</p>"),
        quiz("You want to replace sun, but not Sunday. What do you tick?", ["Match case and Find whole words only", "Only Match case, never whole words", "Widow/Orphan control", "Nothing"], "Whole words only keeps Sunday and sunny as they are."),
        true_false("A bookmark name can be Opening times.", False, "False. It has a space. Use Opening_times."),
        quiz("What do you need before you can link to a place in the same document?", ["A bookmark at that place", "A second document", "A web address", "A table"], "Then choose Place in This Document."),
        quiz("The last line of a paragraph is alone at the top of page 2. What is it?", ["A widow", "An orphan", "A header", "An extract"], "The first line alone at the bottom is an orphan."),
        true_false("Remove Hyperlink deletes the words of the link.", False, "False. The words stay as normal text."),
        quiz("A heading is at the bottom of a page, and its text is on the next page. What do you do?", ["Tick Keep with next for the heading", "Press Enter until it moves", "Make the heading smaller", "Delete the heading"], "The setting still works when the text changes."),
        quiz("Which mistake does the spelling check miss?", ["We are open form ten to five.", "We are opn from ten to five.", "We are open from tenn to five.", "We ar open from ten to five."], "Form is a real word, but here it should be from."),
        fill("Complete the sentences.", ["To see what makes an empty page,", "click the button [[\u00b6]].", "To test a link in Word, hold", "[[Ctrl]] and click it."], ["Tab", "Bold"], "Do both before you save the document."),
        task("Exam task: Fern Hall Moss Garden",
             f"<p>Finish this guide to a moss garden.</p><ol><li>Repair the <strong>three</strong> spelling mistakes: two in <strong>The Walk</strong>, one in the last paragraph. The spelling check finds only one of them. <em>(3 marks)</em></li><li>Replace every <strong>frog</strong> with <strong>toad</strong>, also in <strong>frogs</strong>. Take a <strong>screenshot</strong> that shows the number of changes. <em>(2 marks)</em></li><li>Make the <strong>2</strong> in <strong>m2</strong> a superscript. <em>(1 mark)</em></li>"
             f"<li>Add a bookmark called <strong>Rules</strong> at the heading <strong>Garden Rules</strong>. <em>(1 mark)</em></li><li>In the first paragraph, make the words <strong>wooden steps</strong> a link to this bookmark. <em>(1 mark)</em></li><li>In the last paragraph: <strong>write to us</strong> is a link to the email address <strong>{MMAIL}</strong>, and <strong>web page</strong> is a link to <strong>{MWEB}</strong> <em>(2 marks)</em></li>"
             "<li>The heading <strong>Garden Rules</strong> and its list of four rules must be on the same page. Use <strong>Keep with next</strong> for the heading and the first three rules. <em>(1 mark)</em></li><li>Save the document as <strong>MOSS</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := paper(*moss(), page={**A5, "margins": [3.7, 3.7, 2, 2]}, styles=style_defs(GH, GS, GB), tools=["find", "case", "bookmark", "link", "para", "flow", "snip", "select", "save"], linkfiles=[], save={"folders": FOLDERS, "name": "Document1"})),
             "Do the replace after the spelling. Tick only Match case, or nothing: frogs should change too.",
             [HAS("a view of the whole garden", "The first mistake in The Walk is repaired", "Read the sentence about the bench."), HAS("Many visitors fall asleep", "The second mistake in The Walk is repaired", "Read the sentence after the bench."), HAS("open from April to October", "The mistake in the last paragraph is repaired", "Read the first sentence."), LACKS("frog", "Every frog is a toad", "Use Replace All."), SNIP("Find and Replace: 4", "A screenshot shows the 4 changes"), chk("format", "The 2 in m2 is a superscript", "The 2 is {got}.", words="m2", part="2", is_={"script": "sup"}),
              MARK("Rules", "Garden Rules"), LINK("wooden steps", "b", "Rules", in_="The moss"), LINK("write to us", "m", MMAIL), LINK("web page", "w", MWEB), FLOWS("The heading and the four rules are on one page", "Use Keep with next.", together=[["Garden Rules", "Stay on"], ["Stay on", "Speak softly"]]), PARA("Keep with next is on for the heading and three rules", "Paragraph box, Keep with next.", "Garden Rules", "Stay on", "Leave your", "Do not feed", keep_next=True), SAVED("MOSS")],
             (lambda s: (s.d.__setitem__("paras", moss(True)), s.say("Change hole to whole, visiters to visitors and form April to from April."), s.replace("frog", "toad"), s.snip("Find and Replace: 4 changes", "Click Screenshot while the message shows the number."), s.look("m2", "sup", "Select the 2 in m2. Click Superscript.", part="2"), s.look("wooden steps", link("b", "Rules"), "Select Garden Rules. Bookmark: Rules, Add.", inside="The moss"), s.say("Select wooden steps in the first paragraph. Link to: Place in This Document, Rules.", f"Select write to us. Link to: E-mail Address, {MMAIL}", f"Select web page. Link to: Web Page, {MWEB}", "Select the heading Garden Rules and the first three rules. Paragraph box: Keep with next."), s.save("MOSS"))[-1])(Sol(d)), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the eight steps of the exam task above.</li><li>Hold <kbd>Ctrl</kbd> and click your bookmark link. The two addresses are examples, so no web page opens.</li></ol>", practice=True, after="<p>Compare your document with the model answer. Open its Bookmark box and look at the name.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(7, lessons())
