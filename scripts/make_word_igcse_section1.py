"""Builds content/word-igcse/section-1.json (Word for IGCSE ICT, Section 1 Set Up the Document). Run: python3 scripts/make_word_igcse_section1.py
Diagrams: scripts/make_word_igcse_diagrams.py. Notes: scripts/make_word_igcse_notes1.py. Practice files: scripts/make_word_igcse_practice.py 1.
Checked on 26 Dec 2026 against Microsoft support: Insert, edit, and view fields (Alt + F9), Update fields (F9), Insert today's date (Insert > Date & Time, Update automatically),
Insert Page X of Y and Add page numbers to a header or footer (Page Number > Current Position; Top or Bottom of Page replaces what is there: Microsoft Q&A)."""
from word_igcse_lib import *

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Source file": "A file you are given to use in a task.",
    "Evidence Document": "A document where you put screenshots that prove what you did.",
    "Default": "The setting that Word uses until you change it.",
    "File type": "The kind of file. The end of the file name shows it, such as .docx.",
    "Rich text (.rtf)": "A file type that keeps text and its formatting. Many word processors can open it.",
    "Save as type": "The list in the Save As box where you choose the file type.",
    "Alignment tab": "Moves text in a header or footer to the left, center or right, and keeps it lined up with the margins.",
    "Document Info": "The button that adds facts about the file, such as its name, to a header or footer.",
    "File path": "The list of folders that leads to a file, followed by the file name.",
    "Field code": "The instruction behind a field. FILENAME is the code for the file name.",
    "Update automatically": "The tick box that lets Word change a date or time to the current one.",
    "Page X of Y": "The page number and the total number of pages, such as Page 2 of 5.",
    "Current Position": "Adds a page number where your cursor is, and keeps the other text in the header or footer.",
}
REM = {
    1: ["Read the whole task first.", "Do the steps in order, and save after each one."],
    2: ["Select the text first, then format it.", "Do not use spaces or empty lines to move text."],
    3: ["Choose File &gt; Save As, and set the type to Word Document (*.docx).", "Type the file name exactly as the task shows it."],
    4: ["Line up each part with the left margin, the center or the right margin.", "Do not use spaces."],
    5: ["Do not type the file name or the date. Add a field.", "If you rename the file, click the field and press F9."],
    6: ["If the footer already has text, use Page Number &gt; Current Position.", "The other choices can replace your text."],
}
term = cards(T)

# "In Word" boxes
OPEN = {"path": "File > Open > Browse", "win": "Ctrl + O", "mac": "Command + O", "note": "If you cannot see an .rtf file in the list, choose <strong>All Files</strong> beside the File name box."}
SAVEAS = {"path": "File > Save As > Browse", "win": "F12", "note": "<strong>Save as type</strong> is under the File name box. For a file in OneDrive, the menu says <strong>Save a Copy</strong>. If Word says that your document will use the newest file format, click <strong>OK</strong>."}
HFBOX = {"path": "Insert > Header > Edit Header", "mouse": "Double-click the top or bottom of a page", "note": "Then use <strong>Header &amp; Footer</strong> &gt; <strong>Insert Alignment Tab</strong> and choose <strong>Center</strong> or <strong>Right</strong>, aligned to the <strong>Margin</strong>."}
INFO = {"path": "Header & Footer > Document Info > File Name", "note": "You can also use <strong>Quick Parts</strong> &gt; <strong>Field</strong> &gt; <strong>FileName</strong>. On a Mac, use <strong>Insert</strong> &gt; <strong>Field</strong>."}
DATE = {"path": "Header & Footer > Date & Time", "note": "Choose the format that the task shows. Then tick <strong>Update automatically</strong>."}
CODES = {"win": "Alt + F9 (show the codes), F9 (update the field you clicked)", "mac": "Option + F9, and F9", "note": "On many laptops you also have to hold the <kbd>Fn</kbd> key. Press <kbd>Alt</kbd> + <kbd>F9</kbd> again to go back to the results."}
NUMBER = {"path": "Header & Footer > Page Number > Current Position > Page X of Y", "note": "Click where the number should go first. <strong>Bottom of Page</strong> is fine when the footer is still empty."}
MARGINS = {"path": "Layout > Margins > Custom Margins", "note": "Type the number in each box. Word adds <strong>cm</strong> for you."}
REPLACE = {"path": "Home > Replace", "win": "Ctrl + H", "mac": "Control + H"}
TIP_ORDER = tip("save often", "Save at the start, and again after every step. If something goes wrong, you lose only one step.")
TIP_NAME = tip("exact names", "File names are checked letter by letter. If the task shows capital letters, type capital letters.")
TIP_MINE = tip("use your own details", "In the exam, type your own name, center number and candidate number. In this course, use the made-up ones: <strong>Sam Reed, ZZ999, 0001</strong>.")
TIP_CODE = tip("show the field code", "If a task asks for evidence of an automatic file name, press <kbd>Alt</kbd> + <kbd>F9</kbd> and take a screenshot of the code.")
TIP_ALL = tip("look at every page", "Before you finish, look at the header and footer on every page, not only on page 1.")

H1 = "sb:18 sa:4"
MUSEUM = [p("Larkmere Clock Museum", "st:h1 " + H1, "s:20 c:teal"), "The museum is in an old station by the river. It has more than three hundred clocks, and most of them still work.",
          p("The long hall", "st:h2 sb:8 sa:4", "s:16 c:teal"), "Forty tall clocks stand in two rows in the long hall. At twelve every day they strike together, and visitors stop to listen.",
          p("The workshop", "st:h2 sb:8 sa:4", "s:16 c:teal"), "In the workshop you can watch Imani Bello repair clocks that are older than the station. She keeps the smallest wheels in a tea cup."]
TWO = [*MUSEUM[:4], PAGEB, *MUSEUM[4:]]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append(lesson(
        "the-document-task", "The Document Task in Paper 2", "See the five parts of the task, and learn how to start it safely.",
        learn("One document, many small steps",
              "<p>In the document task, you get a file with plain text. You turn it into a finished document, one small step at a time. Each step earns marks.</p><!--term--><!--term-->"
              "<p>The task nearly always has the same five parts:</p>",
              terms=[term("Source file"), term("Evidence Document")], image=img("document-task-steps"),
              after="<p>This course follows the same order. In this section you do parts 1 and 2: open the file and set up the page.</p><p>Not taking the exam? These are the skills that people use for reports, guides and newsletters at work.</p>"),
        quiz("What is a source file?", ["A file you are given to use in a task", "The document you hand in at the end", "A list of the marks for each step", "A copy of the exam paper"], "You open the source file, work on it and save it with a new name."),
        learn("Read first, then click",
              "<p>Here is the kind of page you start with. The words are all there, but it does not look finished.</p><p>Read this short task before you touch the page:</p><ol><li>Make the title <strong>bold</strong>.</li><li>Change <strong>every</strong> <strong>hall</strong> to <strong>gallery</strong>.</li><li>Save the document as <strong>MUSEUM1</strong>.</li></ol><p>Now do the three steps in order.</p>",
              doc=doc("Larkmere Clock Museum", "The long hall has forty tall clocks. The small hall has watches and alarm clocks.", tools=["select", "biu", "find", "save"], save={"folders": FOLDERS, "name": "Document1"}),
              after="<p>You saved last, so the file has all your changes. In the exam, save after <strong>every</strong> step.</p>", word=TIP_ORDER,
              cheat=cheat(("Ctrl + S", "Save. Do it after every step"), ("Evidence Document", "Screenshots that prove your steps")), remember=REM[1]),
        predict("A task says: replace a word everywhere, then save. You save first and then replace the word. What is in the saved file?", ["The old word", "The new word", "Both words", "No words at all"], "The file on the disk is the one from before the change. Save again after the last step."),
        fill("Complete the sentences.", ["Read the whole [[task]] first.", "Do the steps in [[order]].", "[[Save]] after each step."], ["Print", "font"], "Later steps often need the earlier ones."),
        task("Find the mistake: a step was missed",
             "<p>This was the task: make the title <strong>bold</strong> and <strong>18 pt</strong>, and change <strong>Mondays</strong> to <strong>Tuesdays</strong>. Somebody did only one of these steps.</p><p>Do the rest.</p>",
             (d := doc(p("Opening hours", "", "b"), "The museum is open from 10:00 to 16:00.", "It is closed on Mondays.", tools=["select", "biu", "font", "find"])),
             "The title is bold already. Select it and choose 18 in the size list. Then change the day.",
             [chk("format", "The title is bold and 18 pt", "The title is {got}.", para=1, is_={"bold": True, "size": 18}), HAS("closed on Tuesdays", "The museum is closed on Tuesdays", "Change Mondays to Tuesdays in the last line.")],
             Sol(d).look("Opening hours", "s:18", "Select the title and choose the size 18.").replace("Mondays", "Tuesdays")),
        task("Your turn: a small task in order",
             "<p>Do these steps in order.</p><ol><li>Make the title <strong>bold</strong>.</li><li>Replace every <strong>clock</strong> with <strong>watch</strong>.</li><li>Take a screenshot of the <strong>Find and Replace</strong> box as evidence, before you close it.</li><li>Save the document as <strong>WATCHES</strong> in the folder <strong>Paper 2</strong>.</li></ol>",
             (d := doc("The small room", "Each clock in this room fits in your hand.", "One clock was made for a queen. Another clock went to the South Pole.", tools=["select", "biu", "find", "snip", "save"], save={"folders": FOLDERS, "name": "Document1"})),
             "Click Replace, type both words and click Replace All. While the box is still open, click Screenshot. Save last.",
             [chk("format", "The title is bold", "The title is {got}.", para=1, is_={"bold": True}), LACKS("clock", "There is no \u201cclock\u201d left", "The word \u201cclock\u201d is still on your page. Use Replace All."), HAS("One watch was made for a queen", "The word \u201cwatch\u201d is there instead", "Replace clock with watch. Undo if you changed something else."), SNIP("Find and Replace"), SAVED("WATCHES")],
             Sol(d).look("The small room", "b", "Select the title and click B.").replace("clock", "watch").snip("Find and Replace", "While the box Find and Replace is open, click Screenshot. Then close the box.").save("WATCHES")),
    ))

    # ---------- Lesson 2 ----------
    CAVE_AIR = "The clocks need dry air. A machine takes H2O out of the air in the long hall."
    out.append(lesson(
        "quick-recap-in-exam-words", "Quick Recap in Exam Words", "Fonts, emphasis, superscript and subscript, find and replace, and margins, as exam tasks ask for them.",
        learn("The same skills, in exam words",
              "<p>You know these tools already. In an exam, the words are short and exact, so you have to know which tool they mean.</p><!--term-->",
              terms=[term("Default")], image=img("exam-words"),
              after="<p>If a task does not name a setting, leave it at its default. Do not change things that nobody asked for.</p>"),
        quiz("A task says: format the 2 in H2O as a subscript. What do you select?", ["Only the 2", "The whole word H2O", "The letter O", "The whole paragraph"], "Select only the character that the task names. Then click Subscript."),
        learn("One of each",
              "<p>Try the five skills on this page.</p><ol><li>Set the title to <strong>Arial</strong>, <strong>16 pt</strong>, <strong>bold</strong>.</li><li>Make the <strong>2</strong> in <strong>H2O</strong> a <strong>subscript</strong>.</li><li>Replace <strong>hall</strong> with <strong>gallery</strong>.</li><li>Open <strong>Margins</strong> &gt; <strong>Custom Margins</strong> and set <strong>Left</strong> to <strong>3</strong>.</li></ol>",
              doc=paper("Looking after the clocks", CAVE_AIR, "Nobody may open a window in the hall.", tools=["select", "biu", "font", "case", "find", "setup"]),
              after="<p>Word uses centimeters here. If your Word shows inches, you can still type <strong>3 cm</strong>.</p>", word=MARGINS,
              cheat=cheat(("Layout > Margins > Custom Margins", "Exact margins, such as 3 cm"), ("Ctrl + H", "Find and Replace")), remember=REM[2]),
        predict("You type km2 and format the 2 as a superscript. How does it look?", ["km\u00b2", "km\u2082", "KM2", "k\u00b2m"], "Superscript is small and high. Subscript is small and low."),
        fill("Complete the sentences.", ["[[Bold]], italic and underline", "are kinds of emphasis.", "The small 2 in H\u2082O is", "a [[subscript]]."], ["superscript", "margin"], "Emphasis makes a word stand out."),
        task("Find the mistake: moved with spaces",
             "<p>The title should be in the <strong>center</strong>. Somebody used spaces, and pressed <kbd>Enter</kbd> to make a gap.</p><ol><li>Delete the spaces in front of the title and use <strong>Center</strong>.</li><li>Delete the empty line.</li></ol>",
             (d := doc("                    Clock Fair", "", "Bring your old clock on Sunday. We will tell you how old it is.", tools=["select", "align"], marks=True)),
             "Click \u00b6 to see the spaces as dots. Select them and press Delete. Then click Center.",
             [chk("no_space_padding", "No spaces are used to move text", "{got} line(s) still have a row of spaces. Delete them."), chk("paragraph", "The title is in the center", "The title is {got}. Click it, then click Center.", para=1, is_={"align": "center"}), NO_BLANK],
             (lambda s: (s.d.__setitem__("paras", [p("Clock Fair", "al:center"), s.d["paras"][2]]), s.say("Delete the spaces in front of the title.", "Click the title, then click Center.", "Click the empty line and press Backspace."))[1])(Sol(d))),
        task("Your turn: exam-style recap",
             "<p>Do each step exactly.</p><ol><li>Set the title to <strong>Georgia</strong>, <strong>20 pt</strong>.</li><li>Make the word <strong>free</strong> <strong>bold</strong> and <strong>underlined</strong>.</li><li>Format the <strong>2</strong> in <strong>m2</strong> as a <strong>superscript</strong>.</li><li>Replace every <strong>guest</strong> with <strong>visitor</strong>.</li><li>Set the top and bottom margins to <strong>2 cm</strong>, and the left and right margins to <strong>3 cm</strong>.</li></ol>",
             (d := paper("Museum Garden", "The garden is free for every guest. It covers 900 m2 behind the station.", "Each guest gets a small map. A guest with a dog can use the river gate.", tools=["select", "biu", "font", "case", "find", "setup"])),
             "Select only the words that each step names. The margins are in Margins, Custom Margins.",
             [chk("format", "The title is in Georgia, 20 pt", "The title is {got}.", para=1, is_={"font": "Georgia", "size": 20}), chk("format", "\u201cfree\u201d is bold and underlined", "\u201cfree\u201d is {got}.", words="free", is_={"bold": True, "underline": True}),
              chk("format", "The 2 in m2 is a superscript", "The 2 is {got}. Select only the 2.", words="m2", part="2", is_={"script": "sup"}), LACKS("guest", "There is no \u201cguest\u201d left", "Use Replace All to change guest to visitor."), HAS("free for every visitor", "The word is \u201cvisitor\u201d now", "Replace guest with visitor."),
              chk("margins_are", "The margins are 2, 2, 3 and 3 cm", "Your page {got}. Open Custom Margins.", is_=[2, 2, 3, 3])],
             Sol(d).look("Museum Garden", "f:georgia s:20", "Select the title. Choose Georgia and 20.").look("free", "b u", "Select free. Click B and U.").look("m2", "sup", "Select the 2 in m2 and click Superscript.", part="2").replace("guest", "visitor").margins(2, 2, 3, 3)),
    ))

    # ---------- Lesson 3 ----------
    FILES = [{"name": "museum-notes.rtf", "paras": MUSEUM}, {"name": "shopping.rtf", "paras": ["Milk", "Bread", "Lamp oil"]}]
    SAVEBOX = {"folders": FOLDERS, "name": ""}
    out.append(lesson(
        "open-an-rtf-file", "Open an .rtf File and Save It as .docx", "Open the source file, choose the right file type and copy the file name exactly.",
        learn("Files have types",
              "<p>The end of a file name tells you what kind of file it is.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Open</strong> and choose <strong>museum-notes.rtf</strong>.</li><li>Look at the title bar. It says <strong>Compatibility Mode</strong>, because an .rtf file cannot keep all of Word's features.</li></ol>",
              terms=[term("File type"), term("Rich text (.rtf)")], doc=paper("", tools=["open", "save"], files=FILES, save=SAVEBOX),
              after="<p>So the first job in the task is to save the document as a Word file.</p>", word=OPEN, cheat=cheat(("Ctrl + O", "Open a file"), (".rtf", "Rich text: many programs can open it"))),
        quiz("Which file name is a normal Word document?", ["plan.docx", "plan.rtf", "plan.txt", "plan.pdf"], "The ending .docx is Word's own file type."),
        learn("Save it as a Word document",
              "<p>If you only press Save, the file stays an .rtf file. Use <strong>Save As</strong> to change the type.</p><!--term-->"
              "<ol><li>Open <strong>museum-notes.rtf</strong> again.</li><li>Click <strong>Save As</strong>.</li><li>Type the name <strong>MUSEUM GUIDE</strong>.</li><li>In <strong>Save as type</strong>, choose <strong>Word Document (*.docx)</strong>. Click <strong>Save</strong>.</li></ol>",
              terms=[term("Save as type")], image=img("open-rtf-save-docx"), doc=paper("", tools=["open", "save"], files=FILES, save=SAVEBOX),
              after="<p>The title bar has the new name, and <strong>Compatibility Mode</strong> has gone.</p>", word=SAVEAS, cheat=cheat(("F12", "Save As: a new name, folder or file type")), remember=REM[3]),
        predict("You open notes.rtf, make changes and press Ctrl + S. What kind of file do you have?", ["Still an .rtf file", "A .docx file", "A .pdf file", "Both an .rtf and a .docx file"], "Save keeps the same name and type. Only Save As lets you choose another type."),
        fill("Complete the sentences.", ["To change the file type, use", "[[Save As]].", "A Word file ends in [[.docx]]."], ["Print", ".rtf"], "The type is in the list Save as type."),
        task("Find the mistake: the wrong type and the wrong name",
             "<p>The task said: save the document as <strong>RIVER WALK</strong>. This file is called <strong>river walk.rtf</strong>.</p><p>Save it again with the right name and as a <strong>Word Document</strong> in the folder <strong>Paper 2</strong>.</p>",
             (d := paper("River Walk", "The path starts behind the museum and follows the river for two kilometers.", tools=["save"], save={"folders": FOLDERS, "name": "river walk", "saved": {"name": "river walk", "folder": "Documents", "type": "rtf"}})),
             "Click Save As. All the letters of the name are capital letters.", [SAVED("RIVER WALK")], Sol(d).save("RIVER WALK")),
        task("Your turn: start the task",
             "<p>Start an exam task in the right way.</p><ol><li>Open the source file <strong>workshop.rtf</strong>.</li><li>Save it as a <strong>Word Document</strong> with the name <strong>WORKSHOP PLAN</strong> in the folder <strong>Paper 2</strong>.</li><li>Do not change any of the words.</li></ol>",
             (d := paper("", tools=["open", "save"], save=SAVEBOX, files=[{"name": "workshop.rtf", "paras": ["Workshop day", "Groups of eight people can visit the workshop.", "Each person repairs a small clock and takes it home."]}, {"name": "workers.rtf", "paras": ["Imani", "Theo", "Lucas"]}])),
             "Look carefully at the two file names in the Open box.",
             [chk("opened", "The source file is workshop.rtf", "The file {got}. Click Open and choose workshop.rtf.", is_="workshop.rtf"), HAS("Each person repairs a small clock and takes it home.", "The words are the same", "Some words are missing. Open the file again."), SAVED("WORKSHOP PLAN")],
             Sol(d).open("workshop.rtf").save("WORKSHOP PLAN")),
    ))

    # ---------- Lesson 4 ----------
    HFT = ["hf", "snip"]
    out.append(lesson(
        "headers-and-footers-in-three-places", "Headers and Footers in Three Places", "Line up text with the left margin, the center and the right margin.",
        learn("Left, center and right",
              "<p>Exam tasks often want two or three things in one header: your name on the left, for example, and your numbers on the right.</p><!--term-->"
              "<ol><li>Click <strong>Header</strong> &gt; <strong>Edit Header</strong>. Our page has a box for each place.</li><li>Type <strong>Sam Reed</strong> on the left.</li><li>Click <strong>Insert Alignment Tab</strong> &gt; <strong>Right</strong> and type <strong>ZZ999</strong>.</li><li>Click <strong>Close Header and Footer</strong>.</li></ol>",
              terms=[term("Alignment tab")], image=img("three-places"), doc=paper(*TWO, tools=["hf"]),
              after="<p>Both pages have the same header. The number touches the right margin exactly.</p>", word=HFBOX, cheat=cheat(("Insert Alignment Tab", "Moves to the center or the right of a header or footer"))),
        quiz("Why is an alignment tab better than a row of spaces?", ["The text stays lined up with the margin", "It uses a smaller font", "It works only on page 1", "It makes the header shorter"], "If you change the margins or the text, an alignment tab still lines up. Spaces do not."),
        learn("When the margins change",
              "<p>This footer has text in all three places. What happens if you make the margins wider?</p><ol><li>Click <strong>Margins</strong> &gt; <strong>Wide</strong>.</li><li>Look at the footer. Then try <strong>Narrow</strong>.</li></ol>",
              doc=paper(*MUSEUM, tools=["hf", "setup"], page={"footer": "Larkmere\tVisitor guide\tFree"}),
              after="<p>The three parts move with the margins. In Word, the <kbd>Tab</kbd> key also works in a header or footer, but its places are fixed for the normal margins. After you change the margins, use an alignment tab.</p>", word=TIP_MINE, remember=REM[4]),
        predict("The header has Sam Reed on the left and ZZ999 on the right. You make the left margin bigger. What moves?", ["Sam Reed", "ZZ999", "Both of them", "Nothing"], "Each part keeps to its own margin. Only the left margin changed, so only the left part moves."),
        fill("Complete the sentences.", ["Text on the right lines up", "with the right [[margin]].", "Use an [[alignment tab]],", "not a row of spaces."], ["page number", "footer"], "Header and footer have the same three places."),
        task("Find the mistake: spaces in the footer",
             "<p>Somebody used spaces to push <strong>ZZ999</strong> to the right. It does not reach the margin.</p><p>Correct the footer: <strong>Sam Reed</strong> on the left and <strong>ZZ999</strong> on the right.</p>",
             (d := paper(*MUSEUM[:4], tools=HFT, page={"footer": "Sam Reed                    ZZ999"})),
             "Click Footer, Edit Footer. Delete the spaces and ZZ999 in the left box. Then type ZZ999 in the right box.",
             [HF("footer", "The left part says only Sam Reed", "Delete the spaces and the number from the left box.", left="Sam Reed"), HF("footer", "ZZ999 is on the right", "Use Insert Alignment Tab, Right.", right="ZZ999")],
             Sol(d).say("Click Footer, then Edit Footer.").hf("footer", "Sam Reed", "", "ZZ999", "Left: only Sam Reed. Right: ZZ999.")),
        task("Your turn: your exam details",
             "<p>Add these details to the document.</p><ol><li>Header: <strong>Sam Reed</strong> on the left, <strong>ZZ999</strong> in the center and <strong>0001</strong> on the right.</li><li>Footer: <strong>Clock Museum</strong> in the center. The left and the right stay empty.</li></ol>",
             (d := paper(*TWO, tools=HFT)), "The button Go to Footer takes you from the header to the footer.",
             [HF("header", "The header has the three details", "Check each of the three boxes.", left="Sam Reed", center="ZZ999", right="0001"), HF("footer", "The footer has Clock Museum in the center only", "Use the center box, and leave the others empty.", left="", center="Clock Museum", right="")],
             Sol(d).hf("header", "Sam Reed", "ZZ999", "0001").hf("footer", "", "Clock Museum", "")),
    ))

    # ---------- Lesson 5 ----------
    S5 = {"folders": FOLDERS, "name": "museum1"}
    out.append(lesson(
        "automatic-file-name-date-and-time", "Automatic File Name, Date and Time", "Add fields that Word fills in, and show the code as evidence.",
        learn("Let Word fill it in",
              "<p>An <strong>automated</strong> file name is not typed. Word reads the name from the file.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Footer</strong> &gt; <strong>Edit Footer</strong>.</li><li>Click <strong>Document Info</strong> &gt; <strong>File Name</strong>. You see the code <strong>{FILENAME}</strong>.</li><li>Click <strong>Close Header and Footer</strong>. Now you see the name.</li><li>Click <strong>Save As</strong> and save it as <strong>museum2</strong>. Look at the footer again.</li></ol>",
              terms=[term("Document Info"), term("File path")], doc=paper(*MUSEUM[:4], tools=["hf", "save"], save=S5),
              after="<p>On our page the new name shows at once. In Word, click the field and press <kbd>F9</kbd>.</p>", word=INFO, cheat=cheat(("Document Info > File Name", "Adds the file name as a field"), ("F9", "Updates the field you clicked"))),
        quiz("A task asks for the file name and the file path. What will the footer show?", ["The folders and the file name", "The date and the file name", "Only the name of the folder", "The number of pages"], "The path is the list of folders, such as C:\\Users\\Sam\\Documents\\, and then the name."),
        learn("The code behind the field",
              "<p>How can you prove that you did not type the name? Show the code.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Footer</strong> &gt; <strong>Edit Footer</strong> and click the box on the <strong>right</strong>.</li><li>Click <strong>Date &amp; Time</strong>. Tick <strong>Update automatically</strong> and click <strong>OK</strong>.</li><li>Click <strong>Field codes</strong> to show the codes on every page. Click it again to hide them.</li></ol>",
              terms=[term("Field code"), term("Update automatically")], image=img("field-and-code"), doc=paper(*TWO, tools=["hf", "snip"], page={"footer": "{FILENAME}"}),
              after="<p>Without the tick, Word types today's date as normal text. Tomorrow it would be wrong.</p>", word={**CODES}, cheat=cheat(("Alt + F9", "Shows or hides the field codes"), ("Update automatically", "The date changes to today's date")), remember=REM[5]),
        predict("You add the date with no tick at Update automatically. You open the file next week. What does it show?", ["The day you added it", "The new date", "An empty space", "The code {DATE}"], "Without the tick it is normal text, so it never changes."),
        fill("Complete the sentences.", ["[[FILENAME]] is a field code.", "Press Alt + [[F9]] to see codes.", "Press F9 to [[update]] a field."], ["F5", "delete"], "In exam tasks, automated means: use a field."),
        task("Find the mistake: a typed file name",
             "<p>The task asked for an <strong>automated</strong> file name on the left of the footer and an <strong>automated</strong> date on the right. Somebody typed them, and now the name is wrong.</p><p>Put fields in their place.</p>",
             (d := paper(*MUSEUM[:4], tools=["hf", "save"], page={"footer": "museum1.docx\t\t24/12/2026"}, save={"folders": FOLDERS, "name": "museum7"})),
             "Click Footer, Edit Footer. Delete the typed name, then use Document Info. Delete the typed date, then use Date & Time with the tick.",
             [HF("footer", "The left has the file name as a field", "Delete the typed name and use Document Info, File Name.", left="{FILENAME}"), HF("footer", "The right has the date as a field", "Delete the typed date. Use Date & Time and tick Update automatically.", right="{DATE}")],
             Sol(d).hf("footer", "{FILENAME}", "", "{DATE}", "Footer. Left: Document Info, File Name. Right: Date & Time with the tick at Update automatically.")),
        task("Your turn: fields and evidence",
             "<p>Finish the header and the footer.</p><ol><li>Header: the <strong>automated file name</strong> on the left and the <strong>automated time</strong> on the right.</li><li>Footer: the <strong>automated date</strong> in the center.</li><li>Click <strong>Field codes</strong>, so that the codes show, and take a <strong>Screenshot</strong>.</li></ol>",
             (d := paper(*MUSEUM[:4], tools=["hf", "snip", "save"], save=S5)), "The time is the second format in the Date and Time box. Tick Update automatically for the date and for the time.",
             [HF("header", "The header has the file name on the left", "Use Document Info, File Name.", left="{FILENAME}"), HF("header", "The header has the time as a field on the right", "Use Date & Time, choose the time and tick Update automatically.", right="{TIME}"),
              HF("footer", "The footer has the date as a field in the center", "Use Date & Time and tick Update automatically.", center="{DATE}"), SNIP("Field codes", "A screenshot shows the field codes")],
             Sol(d).hf("header", "{FILENAME}", "", "{TIME}", "Header. Left: Document Info, File Name. Right: Date & Time, choose the time, tick Update automatically.").hf("footer", "", "{DATE}", "", "Go to Footer. Center: Date & Time, tick Update automatically.").snip("Field codes", "Click Field codes, then Screenshot.")),
    ))

    # ---------- Lesson 6 ----------
    THREE = [*MUSEUM[:2], PAGEB, *MUSEUM[2:4], PAGEB, *MUSEUM[4:]]
    out.append(lesson(
        "page-x-of-y", "Page Numbers and the Total Number of Pages", "Add Page X of Y, and keep the text that is already there.",
        learn("Page 2 of 5",
              "<p>With <strong>Page 2 of 5</strong>, a reader knows at once if a page is missing.</p><!--term-->"
              "<ol><li>Click <strong>Footer</strong> &gt; <strong>Edit Footer</strong>, then click the box on the <strong>right</strong>.</li><li>Click <strong>Page Number</strong> &gt; <strong>Current Position: Page X of Y</strong>.</li><li>Click <strong>Close Header and Footer</strong> and look at the three pages.</li></ol>",
              terms=[term("Page X of Y")], doc=paper(*THREE, tools=["hf", "break"]),
              after="<p>Two fields do this job: one for the page number and one for the number of pages. Add a page break, and both change by themselves.</p>", word=NUMBER, cheat=cheat(("Page Number > Current Position", "Adds a number where the cursor is"))),
        quiz("What does Page 3 of 8 tell you?", ["This is page 3, and there are 8 pages", "This is page 8, and there are 3 pages", "There are 11 pages", "Pages 3 to 8 are missing"], "X is the number of the page. Y is the total."),
        learn("Do not lose your text",
              "<p>This footer has a name on the left already.</p><!--term-->"
              "<ol><li>Click <strong>Footer</strong> &gt; <strong>Edit Footer</strong>. Click <strong>Page Number</strong> &gt; <strong>Bottom of Page: Plain Number 2</strong>. What happens to the name?</li><li>Press <strong>Undo</strong>.</li><li>Click the box on the right and choose <strong>Current Position: Plain Number</strong>.</li></ol>",
              terms=[term("Current Position")], image=img("current-position"), doc=paper(*THREE, tools=["hf"], page={"footer": "Sam Reed"}),
              after="<p><strong>Bottom of Page</strong> puts a new footer in place of the old one. <strong>Current Position</strong> keeps your text.</p>", word=TIP_ALL, cheat=cheat(("Page X of Y", "The page number and the total")), remember=REM[6]),
        predict("The footer says Sam Reed on the left. You choose Page Number, Bottom of Page, Plain Number 2. What is in the footer?", ["Only a page number", "Sam Reed and a page number", "Only Sam Reed", "Nothing at all"], "Bottom of Page puts a ready-made footer there, and your text goes. Click Undo and use Current Position."),
        fill("Complete the sentences.", ["The footer has text already?", "Use [[Current Position]].", "In Page 2 of 6, the total", "is [[6]]."], ["Bottom of Page", "2"], "Click the right place first. Then add the number."),
        task("Find the mistake: a number that never changes",
             "<p>Somebody typed <strong>Page 1 of 3</strong> in the footer. Look at pages 2 and 3: they say the same.</p><p>Put a real <strong>Page X of Y</strong> on the right. Keep the name on the left.</p>",
             (d := paper(*THREE, tools=["hf"], page={"footer": "Sam Reed\t\tPage 1 of 3"})), "Click the right box, delete the typed words, then use Page Number, Current Position: Page X of Y.",
             [HF("footer", "The right has a real Page X of Y", "Delete the typed words and use Page Number, Current Position.", right="Page {PAGE} of {NUMPAGES}"), HF("footer", "Sam Reed is still on the left", "Click Undo, then use Current Position.", left="Sam Reed")],
             Sol(d).hf("footer", "Sam Reed", "", "Page {PAGE} of {NUMPAGES}", "In the right box, delete the typed words. Click Page Number, Current Position: Page X of Y.")),
        task("Your turn: a full footer",
             "<p>Set up this footer. Do not type anything that Word can fill in.</p><ul><li>Left: the <strong>automated file name</strong></li><li>Center: <strong>Page X of Y</strong></li><li>Right: the <strong>automated date</strong></li></ul><p>The header already has text. Leave it as it is.</p>",
             (d := paper(*THREE, tools=["hf", "save"], page={"header": "Sam Reed\t\tZZ999"}, save=S5)), "Click each box in the footer first, then the button for it: Document Info, Page Number, Date & Time.",
             [HF("footer", "Left: the file name as a field", "Use Document Info, File Name.", left="{FILENAME}"), HF("footer", "Center: Page X of Y", "Use Page Number, Current Position: Page X of Y.", center="Page {PAGE} of {NUMPAGES}"), HF("footer", "Right: the date as a field", "Use Date & Time with the tick.", right="{DATE}"), HF("header", "The header is the same as before", "Click Undo to bring it back.", left="Sam Reed", right="ZZ999")],
             Sol(d).hf("footer", "{FILENAME}", "Page {PAGE} of {NUMPAGES}", "{DATE}", "Footer. Left: Document Info, File Name. Center: Page Number, Current Position: Page X of Y. Right: Date & Time with the tick.")),
    ))

    # ---------- Lesson 7 ----------
    CAVE = ["Echo Cave Visitor Guide", "Echo Cave is under Harrow Hill. A tour takes one hour, and every tour has its own leader.", "Before you go in", "Wear strong shoes and a warm coat. The cave is 9 oC all year, even in summer. Your leader will give you a helmet and a lamp.",
            "Inside the cave", "The path is wet, so walk slowly. In the Great Dome, your leader will clap once. Count the echoes: most people hear seven.", "The bats", "About four hundred bats sleep near the lake. Please do not shine your lamp at them. If a bat flies near you, stand still, and it will fly past."]
    out.append(lesson(
        "section-1-quiz-and-exam-task", "Section 1 Quiz and Exam Task", "Check what you know, then set up a visitor guide for Echo Cave.",
        learn("What you can do now", "<p>You have finished the first six lessons. Now you can:</p><ul><li>name the five parts of the document task</li><li>open an .rtf file and save it as .docx with an exact name</li><li>set exact margins and replace a word everywhere</li><li>put text in three places in a header or footer</li><li>add the file name, date and Page X of Y as fields</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"),
        quiz("You open a .rtf file. Which button lets you turn it into a .docx file?", ["Save As", "Save", "Print", "Undo"], "Save keeps the old type. Save As has the list Save as type."),
        true_false("The file names GUIDE and Guide are the same in an exam task.", False, "False. Names are checked with their capital letters."),
        quiz("What does an alignment tab line up with?", ["The margins of the page", "The last word of the text", "The middle of a table", "The edge of the screen"], "So the text stays in place when the margins change."),
        quiz("A task asks for an automated file name. What do you use?", ["Document Info, File Name", "The keyboard, to type the name", "A text box with the name", "Find and Replace"], "Automated means that Word fills it in with a field."),
        quiz("Which keys show the field codes?", ["Alt + F9", "Ctrl + H", "Ctrl + S", "Shift + F3"], "Press the same keys again to see the results."),
        true_false("If you do not tick Update automatically, the date stays the same for ever.", True, "True. Without the tick, the date is normal text."),
        quiz("The footer has your name in it. How do you add a page number and keep the name?", ["Page Number, Current Position", "Page Number, Bottom of Page", "Page Number, Top of Page", "Delete the name first"], "Bottom of Page would put a new footer in place of yours."),
        fill("Complete the sentences.", ["Keep proof of your steps in an", "[[Evidence Document]].", "Page [[X]] of Y shows the", "page and the total."], ["source file", "Z"], "The source file is the one you are given at the start."),
        task("Exam task: Echo Cave Visitor Guide",
             "<p>You work for a small company that shows visitors around a cave. Set up its new guide.</p><ol><li>Open the source file <strong>cave.rtf</strong>. Save it as a <strong>Word Document</strong> with the name <strong>CAVE GUIDE</strong> in the folder <strong>Paper 2</strong>. <em>(2 marks)</em></li><li>Set the <strong>top</strong> and <strong>bottom</strong> margins to <strong>2 cm</strong>, and the <strong>left</strong> and <strong>right</strong> margins to <strong>2.5 cm</strong>. <em>(1 mark)</em></li>"
             "<li>Replace <strong>every</strong> <strong>leader</strong> with <strong>guide</strong>. <em>(1 mark)</em></li><li>In <strong>9 oC</strong>, format the letter <strong>o</strong> as a <strong>superscript</strong>. <em>(1 mark)</em></li><li>Header: <strong>Sam Reed</strong> on the left, <strong>ZZ999</strong> in the center and <strong>0001</strong> on the right. <em>(2 marks)</em></li>"
             "<li>Footer: the <strong>automated file name</strong> on the left, <strong>Page X of Y</strong> in the center and the <strong>automated date</strong> on the right. <em>(3 marks)</em></li><li><strong>Save</strong> the finished document again. <em>(1 mark)</em></li></ol>",
             (d := paper("", tools=["open", "save", "select", "find", "case", "biu", "setup", "hf", "print"], save=SAVEBOX, files=[{"name": "cave.rtf", "paras": CAVE}, {"name": "cafe.rtf", "paras": ["Menu", "Soup of the day", "Cheese roll"]}])),
             "Save the file first. For step 4, select only the letter o. When everything is done, click Save one more time.",
             [chk("opened", "The source file is cave.rtf", "The file {got}. Click Open and choose cave.rtf.", is_="cave.rtf"), chk("margins_are", "The margins are 2, 2, 2.5 and 2.5 cm", "Your page {got}. Open Custom Margins.", is_=[2, 2, 2.5, 2.5]), LACKS("leader", "There is no \u201cleader\u201d left", "The word \u201cleader\u201d is still in the text. Use Replace All."),
              HAS("every tour has its own guide", "The word \u201cguide\u201d is there instead", "Replace leader with guide."), chk("format", "The o in 9 oC is a superscript", "The o is {got}. Select only the letter o.", words="oC", part="o", is_={"script": "sup"}),
              HF("header", "The header has the three details", "Check each box in the header.", left="Sam Reed", center="ZZ999", right="0001"), HF("footer", "Footer, left: the file name as a field", "Use Document Info, File Name.", left="{FILENAME}"), HF("footer", "Footer, center: Page X of Y", "Use Page Number, Current Position.", center="Page {PAGE} of {NUMPAGES}"),
              HF("footer", "Footer, right: the date as a field", "Use Date & Time with the tick.", right="{DATE}"), SAVED("CAVE GUIDE")],
             Sol(d).open("cave.rtf").save("CAVE GUIDE").margins(2, 2, 2.5, 2.5).replace("leader", "guide").look("oC", "sup", "Select the letter o in 9 oC and click Superscript.", part="o").hf("header", "Sam Reed", "ZZ999", "0001").hf("footer", "{FILENAME}", "Page {PAGE} of {NUMPAGES}", "{DATE}", "Footer. Left: Document Info, File Name. Center: Page Number, Current Position: Page X of Y. Right: Date & Time with the tick.").say("Click Save."), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file <strong>cave.rtf</strong> and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do steps 1 to 7 of the exam task above.</li><li>Press <kbd>Alt</kbd> + <kbd>F9</kbd> and take a screenshot of the field codes. Paste it into a new document: this is your Evidence Document.</li><li>Press <kbd>Alt</kbd> + <kbd>F9</kbd> again and save.</li></ol>",
              practice=True, after="<p>Compare your document with the model answer. Look at the header and the footer on every page.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(1, lessons())
