"""Builds section-9.json and notes-9.json of PowerPoint Expert (Section 9 Macros and VBA). Run: python3 scripts/make_powerpoint_expert_section9.py
The code runs on the page with js/powerpoint-vba.js. It also writes the code of the project as text files. The companies, people and all data are made up."""
from powerpoint_expert_lib import ROOT, SAVE_IN, Section, box, chk, code, code_line, deck, ex, fill, first, form, learn, note, practice, q, real, run_line, save_line, saved, shape, slide, sol, task, text, tip

T = {
    "Macro": "A small program inside a file. It does several steps for you.", "VBA": "The language of macros in Word, Excel, PowerPoint and Access. It means Visual Basic for Applications.",
    "Visual Basic Editor": "The window where you read and write macros. Alt + F11 opens it.", "Module": "A page for code inside your file.", "Sub": "The first word of a macro. The macro ends with End Sub.",
    "Object": "A thing that code can work with, such as a slide or a shape.", "Property": "Something that an object has, such as its text or its size.", "Variable": "A name that keeps a value or an object for later.",
    "Loop": "A part of the code that runs again and again.", "For Each": "A loop that takes every thing in a group, one after the other.",
    "Condition": "A question in the code. The answer is True or False.", "If": "Runs some lines only when a condition is true.",
    "Compile": "To check the whole code for mistakes before you run it.", "Option Explicit": "The first line of a module. With it, VBA finds names that you spelled wrong.",
    "Array": "A list of values in the code.", "Index": "The number of a thing in a group, such as slide 3.",
    "Action": "What an object does in the slide show when you click it.", "Module variable": "A variable at the top of the module. All macros can use it, and it keeps its value.",
}
REM = {
    1: ["A macro can help you, and it can also hurt you.", "Run only code that you can read, or that you trust."],
    2: ["Alt + F11 opens the editor. F5 runs the macro.", "A file with macros is saved as .pptm."],
    3: ["Go from the big thing to the small thing: presentation, slide, shape, text.", "An object needs the word Set."],
    4: ["For Each does the same with every slide.", "Inside the loop, use s and not a number."],
    5: ["If asks a question. The lines inside run only when the answer is True.", "Every If block needs End If."],
    6: ["Compile first. Then run it on a copy.", "You cannot always undo what a macro did."],
    7: ["One line in the list makes one slide.", "Slides.Count + 1 is the place after the last slide."],
    8: ["Insert > Action > Run macro makes a button.", "A variable at the top of the module keeps the score."],
}
S = Section(9, "Macros and VBA", "Detailed notes for PowerPoint Expert Section 9: safe macros, the Visual Basic Editor, slides and shapes in code, loops, conditions, new slides from a list, and buttons that run a macro.", T, REM)
EDB = box("View > Macros > Create", "Type a name and click <strong>Create</strong>. Or press <strong>Alt + F11</strong> and choose <strong>Insert</strong> &gt; <strong>Module</strong>. On a Mac: <strong>Tools</strong> &gt; <strong>Macro</strong> &gt; <strong>Visual Basic Editor</strong>. PowerPoint for the web cannot run macros.")
SAFE = box("File > Options > Trust Center > Trust Center Settings > Macro Settings", "Leave it on <strong>Disable all macros with notification</strong>. Then PowerPoint asks you first. Never choose to enable all macros: then every file can run its code on your computer.")
OBJ = box("Visual Basic Editor > View > Object Browser", "Here you find all objects and what they can do. For help, put the cursor on a word such as <strong>Slides</strong> and press <strong>F1</strong>.")
CMP = box("Visual Basic Editor > Debug > Compile VBAProject", "If nothing happens, the code has no mistakes of this kind. If there is one, the editor marks it.")
ACT = box("Insert > Action > Run macro", "First select the button. On the tab <strong>Mouse Click</strong>, choose <strong>Run macro</strong> and the name of the macro. It works only in the slide show.")
RUNB = box("View > Macros > Run", "You can also press <strong>Alt + F8</strong>, choose a macro and click <strong>Run</strong>. In the editor, click inside the macro and press <strong>F5</strong>.")


def sub(name, *rows):   # a macro: every line four spaces in
    return [f"Sub {name}()", *["    " + r if r else "" for r in rows], "End Sub"]


def vb(*slides, src="", **kw):   # slides with the Visual Basic pane
    more = kw.pop("ad", {})
    return deck(*slides, tools=[], adv=kw.pop("adv", ["vba"]), ad={"vbc": code(src), **more}, **kw)


def own(k, x, y, w, h, alt=""):
    return {"pic": k, "x": x, "y": y, "w": w, "h": h, "alt": alt}


def big(t, z, *l):   # a title in its own size
    return {"layout": "content", "title": [{"t": t, "look": f"s:{z}"}], "body": list(l)}


def ran(name):
    return ex("ran", f"{name} ran without a mistake", sub=name)


NEED = learn("What you need for this section", "<p>PowerPoint can also follow <strong>code</strong>. You do not need to know programming. The code is short, and this page runs it for you on the practice slides.</p><p>The page knows only a small part of the language. In PowerPoint for Windows or Mac, you can do much more.</p>")
D3 = [first("Coffee for your office", "Thimble Hill Coffee Roasters"), slide("What you get", "Fresh beans every week", "A machine and a grinder"), slide("Prices", "Small office: 45 a week", "Big office: 90 a week"), slide("Call us", "Ask for Nadia")]
COUNT = sub("CountSlides", "Dim n", "n = ActivePresentation.Slides.Count", 'MsgBox "Slides: " & n')
UP = ["Yes, run it", "Ask first", "No"]
SF = lambda items, v=None: {"fm": {"safe": {"title": "Do you run this macro?", "label": "Decide", "f": [[k, t, UP] for k, t in items]}}, **({"fv": {"safe": v}} if v else {})}   # noqa: E731
IT1 = [("a", "You wrote it yourself this morning."), ("b", "An email says: turn on macros to see your invoice."), ("c", "A template from a colleague. You did not expect it.")]
IT2 = [("a", "A free template from a website that you do not know."), ("b", "Tom from your team made it. He showed you the code."), ("c", "A file in the shared folder. Nobody knows who made it.")]
IT3 = [("a", "You typed the code from this course into your own file."), ("b", "A message on the slide says: click Enable Content now!"), ("c", "A client sends a .pptm file. You asked for a .pptx."), ("d", "A prize! Open the presentation and turn on macros.")]
S.lesson("what-a-macro-is", "What a Macro Is, and Staying Safe", "See what a macro does, and decide which macros you may run.", [
    NEED,
    learn("Forty slides, one click", "<p>Your boss wants all titles in another size. By hand, that is boring, and you will miss one. A <strong>macro</strong> is a list of steps. PowerPoint follows it, very fast, on every slide.</p>", terms=["Macro", "VBA"], img="what-a-macro-is", box=SAFE,
          cheat=[("Disable all macros with notification", "PowerPoint asks before a macro runs"), (".pptm", "A presentation that can have macros inside")]),
    q("Why can a macro be dangerous?", ["It is a program, so it can also delete files", "It makes the slides too bright", "It costs money each time that you run it", "It works only at night"], "A macro can do almost everything that you can do on your computer."),
    learn("Run your first macro", "<p>This macro is safe: we wrote it, and you can read it. It counts the slides and shows a message.</p><p>Try it: open <strong>Visual Basic</strong> and click <strong>Run</strong>. Then find the message under the code.</p>", deck=vb(*D3, src=COUNT),
          after="<p>You do not have to understand every word yet. Can you guess what <strong>MsgBox</strong> does?</p>", rem=True),
    q("PowerPoint shows a red bar: \u201cMicrosoft has blocked macros from running because the source of this file is untrusted.\u201d What do you do?", ["Leave it blocked, and ask the sender in another way", "Turn off all the protection", "Click all the buttons until the macro works", "Send the file to a friend"], "Windows blocks macros in files from the internet and from emails. For most files, this is exactly right.", title="Predict the result"),
    fill("Complete the safe rules.", ["Run code that you can [[read]].", "From an email? [[Ask]] first.", "Settings: with [[notification]]", "Never enable [[all]] macros."], ["music", "paint"], "These four rules also work in Word, Excel and Access."),
    task("Find the mistake: too trusting", "<p>Emil decided about three files. One answer is dangerous, and one is too careful.</p><ol><li>Open <strong>Decide</strong> and correct the two answers.</li></ol>", deck(slide("Do you run this macro?"), tools=[], adv=["form:safe"], ad=SF(IT2, {"a": "Yes, run it", "b": "No", "c": "Ask first"})),
         [form("The template from the unknown website: No", "safe", want={"a": "No"}, why={"a": "you do not know who made it, and you cannot ask"}), form("The macro from Tom may run", "safe", want={"b": "Yes, run it"}, why={"b": "you know Tom, and you have read the code"}), form("For the file in the shared folder, you ask first", "safe", want={"c": "Ask first"}, why={"c": "somebody in the company may know it"})],
         sol([slide("Do you run this macro?")], "[Form safe: a = No; b = Yes, run it]"), "Do you know the person? Have you seen the code?"),
    task("Your turn: four files", "<ol><li>Open <strong>Decide</strong> and choose an answer for each file.</li><li>Then open <strong>Visual Basic</strong>. This code is from our course. Read it and <strong>run</strong> it.</li><li>Save as <strong>safe</strong> in the <strong>Work</strong> folder.</li></ol>", deck(slide("Do you run this macro?"), slide("Our rule", "Read it, or trust it"), tools=[], adv=["form:safe", "vba"], ad={"vbc": code(COUNT), **SF(IT3)}, save=SAVE_IN),
         [form("Your own code may run", "safe", want={"a": "Yes, run it"}), form("The two tricks: No", "safe", want={"b": "No", "d": "No"}, why={"b": "a slide that pushes you is a trick", "d": "you did not take part in anything"}), form("For the file from the client, you ask first", "safe", want={"c": "Ask first"}, why={"c": "it may be a mistake, so call the client"}), ran("CountSlides"), ex("said", "The message shows the number of slides", has=["Slides: 2"]), saved("safe")],
         sol([slide("Do you run this macro?"), slide("Our rule", "Read it, or trust it")], "[Form safe: a = Yes, run it; b = No; c = Ask first; d = No]", run_line("CountSlides", COUNT), save_line("safe")), "Honest people do not hurry you. Tricks do.",
         tip=tip("send .pptx to clients", "Many companies block .pptm files in emails. Send your client the .pptx file without macros.")),
], note("A macro is a small program inside a file. Good macros save time. Bad macros can do damage.", ["Ask: do I know who made this file?", "Read the code, or ask the person.", "Leave the setting on <strong>Disable all macros with notification</strong>.", "If a file from the internet is blocked, leave it blocked.", "Never let a message on a slide hurry you."], SAFE, "what-a-macro-is",
        ("A macro that counts", "<p>Open <strong>Visual Basic</strong> and click <strong>Run</strong>.</p>", vb(*D3, src=COUNT), ["The macro is only five lines long.", "It reads the number of slides.", "It changes nothing."]),
        ("Turning on all macros to get rid of the question", "Then bad files can run too.", "Keep the question"),
        [practice("Easy", "Count again", "<p>Change the word <strong>Slides</strong> between the quotation marks to <strong>Number of slides</strong>, and run the macro.</p>", vb(*D3[:3], src=COUNT), vb(*D3[:3], src=[r.replace('"Slides: "', '"Number of slides: "') for r in COUNT]), "<p>The line is now <code>MsgBox \"Number of slides: \" &amp; n</code>. The message says <strong>Number of slides: 3</strong>.</p>")]))

HELLO = sub("SayHello", 'MsgBox "Hello!"')
BADH = ["Sub SayHello()", '    MsgBox "Good morning, Rosa!', "End Sub"]
OKH = sub("SayHello", 'MsgBox "Good morning, Rosa!"')
WEL = ["' Says hello to new staff", *sub("Welcome", 'MsgBox "Welcome to Thimble Hill"', 'MsgBox "The coffee is free"')]
ONE = slide("Good morning", "Today: a training for new staff")
S.lesson("your-first-macro", "The Visual Basic Editor and Your First Macro", "Open the editor, write three lines of code and run them.", [
    learn("Where does the code live?", "<p>Code has its own window: the <strong>Visual Basic Editor</strong>. On the left, you see your file. On the right, you write. PowerPoint cannot record a macro as Excel can, so you type the code yourself.</p>", terms=["Visual Basic Editor", "Module", "Sub"], img="the-visual-basic-editor", box=EDB,
          cheat=[("Alt + F11", "Open the Visual Basic Editor"), ("F5", "Run the macro"), ("' words", "A comment. VBA does not read it")]),
    q("Which words are always at the end of a macro?", ["End Sub", "The End", "Stop Macro", "Good Bye"], "Sub begins the macro, and End Sub ends it."),
    learn("Three lines", "<p>The name of a macro has <strong>no spaces</strong>. Words that people will read stand between <strong>quotation marks</strong>.</p>", vba=HELLO),
    learn("Say something else", "<p>Try it: open <strong>Visual Basic</strong> and run <strong>SayHello</strong>. Then change the words between the quotation marks, and run it again.</p><p>What happens when you delete one quotation mark? Try that too!</p>", deck=vb(ONE, src=HELLO),
          after="<p>An error is not a problem. It only tells you which line to look at.</p>", rem=True),
    q("You save the file as .pptx. What happens to the macro?", ["It is gone: a .pptx cannot keep macros", "It runs faster", "It stays, but only you can see it", "It becomes a picture"], "PowerPoint warns you first. Choose PowerPoint Macro-Enabled Presentation, .pptm.", title="Predict the result"),
    fill("Complete the macro.", ["[[Sub]] Coffee()", '    [[MsgBox]] "Coffee is ready!"', "[[End]] Sub", "' This is a [[comment]]"], ["Say", "Close"], "Three words of VBA, and one line for people."),
    task("Find the mistake: Rosa gets no message", "<p>This macro does not run.</p><ol><li>Open <strong>Visual Basic</strong> and click <strong>Run</strong>. Read the error.</li><li>Correct the line.</li><li>Run the macro again.</li></ol>", vb(ONE, src=BADH), [ex("code", "The code has no mistakes", compile=True, has=["Good morning, Rosa!"]), ran("SayHello"), ex("said", "The message appears", has=["Good morning, Rosa!"])], sol([ONE], run_line("SayHello", OKH)), "Text needs a quotation mark at the start and at the end."),
    task("Your turn: a macro with two messages", "<ol><li>Line 1: write a comment. It starts with an apostrophe: <strong>' Says hello to new staff</strong></li><li>Write a macro with the name <strong>Welcome</strong>. It shows two messages: <strong>Welcome to Thimble Hill</strong>, and then <strong>The coffee is free</strong>.</li><li>Run it.</li><li>Save as <strong>welcome</strong> in the <strong>Work</strong> folder.</li></ol>", vb(ONE, save=SAVE_IN),
         [ex("code", "The code has no mistakes", compile=True, has=["Sub Welcome", "MsgBox"]), ran("Welcome"), ex("said", "The first message is right", has=["Welcome to Thimble Hill"]), ex("said", "The second message is right", has=["The coffee is free"]), saved("welcome")],
         sol([ONE], run_line("Welcome", WEL), save_line("welcome")), "Start with Sub Welcome(). Then two lines with MsgBox. Then End Sub.",
         tip=tip("the rest goes to the add-in", "Do you need your macros in every presentation? PowerPoint can save them as an add-in, a .ppam file. Ask your IT team first.")),
    real("<p>You need PowerPoint for Windows or Mac.</p><ol><li>Open a new, empty presentation.</li><li>Press <strong>Alt + F11</strong>. On a Mac, choose <strong>Tools</strong> &gt; <strong>Macro</strong> &gt; <strong>Visual Basic Editor</strong>.</li><li>Choose <strong>Insert</strong> &gt; <strong>Module</strong>. An empty white page opens.</li><li>Type the three lines of <strong>SayHello</strong>.</li><li>Click inside the code and press <strong>F5</strong>. Click <strong>OK</strong> in the message.</li>"
         "<li>Go back to PowerPoint. Choose <strong>File</strong> &gt; <strong>Save As</strong> and the type <strong>PowerPoint Macro-Enabled Presentation (*.pptm)</strong>.</li></ol>", "a small box with the word Hello! and an OK button. When you open the file again, PowerPoint may ask about macros. This one is your own, so you may say yes."),
], note("Macros are written in the Visual Basic Editor. A macro starts with Sub and a name, and it ends with End Sub.", ["Press <strong>Alt + F11</strong>.", "Choose <strong>Insert</strong> &gt; <strong>Module</strong>.", "Type <strong>Sub</strong>, a name without spaces, and brackets.", "Write your lines, and end with <strong>End Sub</strong>.", "Press <strong>F5</strong>.", "Save the file as <strong>.pptm</strong>."], EDB, "the-visual-basic-editor",
        ("A comment and a message", "<p>Run it. Which line do you not see?</p>", vb(ONE, src=["' My first macro", *HELLO]), ["Line 1 is a comment, only for people.", "MsgBox shows the words.", "End Sub ends the macro."]),
        ("Sub Say Hello()", "A name cannot have a space.", "Sub SayHello()"),
        [practice("Easy", "Good night", "<p>Change the message to <strong>Good night!</strong> and run it.</p>", vb(ONE, src=HELLO), vb(ONE, src=sub("SayHello", 'MsgBox "Good night!"')), "<p>The line is now <code>MsgBox \"Good night!\"</code>. Only the words between the quotation marks change.</p>")]))

A0 = ["Dim a As Presentation", "Set a = ActivePresentation"]
FST = sub("ReadTitle", *A0, "Dim s As Slide", "Dim t As TextRange", "Set s = a.Slides(1)", "Set t = s.Shapes.Title _", "    .TextFrame.TextRange", "MsgBox t.Text")
NOSET = sub("ReadTitle", *A0, "Dim s As Slide", "s = a.Slides(3)", "MsgBox s.Shapes.Count")
SETOK = sub("ReadTitle", *A0, "Dim s As Slide", "Set s = a.Slides(3)", "MsgBox s.Shapes.Count")
NEWT0 = sub("NewTitle", *A0, "Dim s As Slide", "Dim t As TextRange", "Set s = a.Slides(1)", "Set t = s.Shapes.Title _", "    .TextFrame.TextRange", 't.Text = "Our coffee"')
NEWT = sub("NewTitle", *A0, "Dim s As Slide", "Dim t As TextRange", "Set s = a.Slides(4)", "Set t = s.Shapes.Title _", "    .TextFrame.TextRange", 't.Text = "Call Nadia: 0555 118"', "MsgBox a.Slides.Count")
S.lesson("presentation-slides-shapes", "Presentation, Slides, Shapes", "Tell the code which slide and which object you mean.", [
    learn("An address for everything", "<p>\u201cChange the title!\u201d Which title? On which slide? Code needs an address, like a letter. It goes from the big thing to the small thing, with <strong>dots</strong> between them.</p>", terms=["Object", "Property", "Variable"], img="presentation-slides-shapes", box=OBJ,
          cheat=[("ActivePresentation", "The file that is open now"), ("Slides(1)", "The first slide"), ("Shapes.Title", "The title of a slide"), ("TextFrame.TextRange.Text", "The words inside")]),
    q("What does a.Slides(3).Shapes.Count tell you?", ["How many objects are on slide 3", "How many slides there are", "The third object", "The title of slide 3"], "Read it from left to right: this file, slide 3, its objects, how many?"),
    learn("Short names save space", "<p>Long addresses are hard to read. So we give short names: <strong>a</strong> for the presentation, <strong>s</strong> for a slide, <strong>t</strong> for the text.</p><p><strong>Dim</strong> makes the name. <strong>Set</strong> puts an object behind it. The sign <strong>_</strong> at the end means: this line goes on below.</p>", vba=FST),
    learn("Read a title", "<p>Try it: run <strong>ReadTitle</strong>. Then change <strong>Slides(1)</strong> to another number, and run it again.</p><p>There are four slides. What happens with <strong>Slides(9)</strong>?</p>", deck=vb(*D3, src=FST),
          after="<p>\u201cOut of range\u201d means: there is no slide with this number.</p>", rem=True),
    q("What does this line do? t.Text = \"Our coffee\"", ["It writes new words in the title", "It reads the title aloud", "It asks if the title is right", "It deletes the slide"], "The new value on the right goes into the thing on the left.", title="Predict the result"),
    fill("Complete the address.", ["Set a = [[ActivePresentation]]", "[[Set]] s = a.Slides(2)", "MsgBox s.Shapes.[[Count]]", "t.[[Text]] = \"Prices\""], ["Paper", "Let"], "An object gets its short name with Set."),
    task("Find the mistake: one word is missing", "<p>This macro should say how many objects are on slide 3. It stops with error 91.</p><ol><li>Run it and look at the line with the error.</li><li>Add the missing word.</li><li>Run it again.</li></ol>", vb(*D3, src=NOSET), [ex("code", "The slide gets its name in the right way", has=["Set s = a.Slides(3)"]), ran("ReadTitle"), ex("said", "The message shows the number of objects", has=["2"])], sol(D3, run_line("ReadTitle", SETOK)), "A slide is an object. Look how the line with ActivePresentation begins."),
    task("Your turn: a better last slide", "<p>The macro writes a new title on slide 1. That is the wrong slide.</p><ol><li>Change the code: it should write on slide <strong>4</strong>.</li><li>The new title is <strong>Call Nadia: 0555 118</strong>.</li><li>Before End Sub, add a line: a message with the number of all slides, <strong>a.Slides.Count</strong>.</li><li>Run it, and look at slide 4.</li><li>Save as <strong>office-coffee</strong> in the <strong>Work</strong> folder.</li></ol>", vb(*D3, src=NEWT0, save=SAVE_IN),
         [ran("NewTitle"), text("Slide 4 has the new title", 4, "title", "Call Nadia: 0555 118"), text("Slide 1 still has its old title", 1, "title", "Coffee for your office"), ex("said", "The message shows how many slides there are", has=["4"]), ex("code", "The code counts the slides", has=[".Slides.Count"]), saved("office-coffee")],
         sol(D3, run_line("NewTitle", NEWT), save_line("office-coffee")), "Did slide 1 change? Click Undo or Reset slides, correct the number, and run it again.",
         tip=tip("give objects a name", "Shapes(3) can change when you move things. In the Selection Pane, give an object a good name. Then use Shapes(\"Logo\").")),
], note("Code finds things from the big to the small: presentation, slides, shapes, text. Short names make the lines easy to read.", ["Give the presentation a short name: <strong>Set a = ActivePresentation</strong>.", "Take a slide: <strong>Set s = a.Slides(2)</strong>.", "Take its title: <strong>s.Shapes.Title</strong>.", "Read or write the words with <strong>.TextFrame.TextRange.Text</strong>."], OBJ, "presentation-slides-shapes",
        ("Read the title of slide 1", "<p>Read the lines from top to bottom. Then run it.</p>", vb(*D3, src=FST), ["Dim makes three names.", "Set puts an object behind a name.", "MsgBox shows the words."]),
        ("s = a.Slides(1)", "Error 91: a slide is an object.", "Set s = a.Slides(1)"),
        [practice("Easy", "The title of slide 3", "<p>Change one number, so that the message shows <strong>Prices</strong>.</p>", vb(*D3, src=FST), vb(*D3, src=[r.replace("Slides(1)", "Slides(3)") for r in FST]), "<p>The line is now <code>Set s = a.Slides(3)</code>. Slides(3) is the third slide.</p>")]))

DS = ["Dim s As Slide", "Dim t As TextRange"]
TT = ["    Set t = s.Shapes.Title _", "        .TextFrame.TextRange"]
LIST = sub("ListTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    Debug.Print t.Text", "Next s")
NUMB = sub("NumberTitles", *A0, *DS, "For Each s In a.Slides", "    Set t = a.Slides(1).Shapes.Title _", "        .TextFrame.TextRange", '    t.Text = s.SlideIndex & ". " & t.Text', "Next s")
NUMOK = sub("NumberTitles", *A0, *DS, "For Each s In a.Slides", *TT, '    t.Text = s.SlideIndex & ". " & t.Text', "Next s")
YEAR0 = sub("AddMonth", *A0, *DS, "", "")
YEAR = sub("AddMonth", *A0, *DS, "For Each s In a.Slides", *TT, '    t.Text = t.Text & " (June)"', "Next s")
D4 = [slide("Coffee", "Sold: 410 kg"), slide("Tea", "Sold: 60 kg"), slide("Cakes", "Sold: 900 pieces")]
OTH = [slide("One", "a"), slide("Two", "b"), slide("Three", "c"), slide("Four", "d")]
S.lesson("for-each-slide", "Repeat: For Each Slide", "Do the same thing on every slide with a loop.", [
    learn("Next, please!", "<p>Think of a doctor. \u201cNext, please!\u201d One person comes in, then the next, until nobody is waiting. A <strong>loop</strong> works in the same way, with slides.</p>", terms=["Loop", "For Each"], img="for-each-slide", box=RUNB,
          cheat=[("For Each s In a.Slides", "Begin: take the first slide"), ("Next s", "Take the next slide"), ("s.SlideIndex", "The number of the slide")]),
    q("A presentation has 30 slides. How often do the lines inside the loop run?", ["30 times", "Once", "Twice", "29 times"], "Once for each slide. Later you have 50 slides? Then it runs 50 times, with the same code."),
    learn("Read it slowly", "<p><strong>Debug.Print</strong> writes in the Immediate window of the editor. That is better than MsgBox in a loop: nobody wants to click OK 30 times.</p>", vba=LIST),
    learn("A list of all titles", "<p>Try it: run <strong>ListTitles</strong> and look at the list under the code. Then write <strong>s.SlideIndex</strong> in place of <strong>t.Text</strong>, and run it again.</p>", deck=vb(*D3, src=LIST),
          after="<p>This list is your storyline from Section 1. Does it tell the whole story?</p>", rem=True),
    q("A title is \u201cTea\u201d. Then this line runs: t.Text = t.Text & \"!\". What is the title now?", ["Tea!", "!", "Tea", "t.Text!"], "The sign & joins two texts: the old words and the new sign.", title="Predict the result"),
    fill("Complete the loop.", ["For [[Each]] s In a.[[Slides]]", "    Debug.[[Print]] s.SlideIndex", "[[Next]] s"], ["Every", "Again"], "One slide after the other, until the last one."),
    task("Find the mistake: slide 1 gets all the numbers", "<p>Each title should get its number: \u201c1. Coffee\u201d, \u201c2. Tea\u201d, \u201c3. Cakes\u201d.</p><ol><li>Run <strong>NumberTitles</strong> and look at slide 1. Oh no!</li><li>Click <strong>Undo</strong>.</li><li>One line always takes the same slide. Correct it.</li><li>Run the macro once.</li></ol>", vb(*D4, src=NUMB),
         [ran("NumberTitles"), text("Slide 1 has its number", 1, "title", "1. Coffee"), text("Slide 2 has its number", 2, "title", "2. Tea"), text("Slide 3 has its number", 3, "title", "3. Cakes"), ex("vbtest", "It works with other slides too", sub="NumberTitles", slides=OTH, want=[[4, "title", "4. Four"]])],
         sol(D4, run_line("NumberTitles", NUMOK)), "a.Slides(1) is always slide 1. Which name has the slide of this round?"),
    task("Your turn: add the month", "<ol><li>Write a loop in <strong>AddMonth</strong>. At the end of every title, it adds a space and <strong>(June)</strong>. So \u201cCoffee\u201d becomes \u201cCoffee (June)\u201d.</li><li>Run it <strong>once</strong>, and look at all the slides.</li><li>Save as <strong>june</strong> in the <strong>Work</strong> folder.</li></ol>", vb(*D4, src=YEAR0, save=SAVE_IN),
         [ex("code", "The code has a loop", compile=True, has=["For Each"]), ran("AddMonth"), text("Slide 1 is right", 1, "title", "Coffee (June)"), text("Slide 3 is right", 3, "title", "Cakes (June)"), ex("vbtest", "It works with other slides too", sub="AddMonth", slides=OTH, want=[[1, "title", "One (June)"], [4, "title", "Four (June)"]]), saved("june")],
         sol(D4, run_line("AddMonth", YEAR), save_line("june")), "Take the loop from the lesson. The new line is: t.Text = t.Text & \" (June)\"",
         tip=tip("run it once", "Some macros give a new result each time that they run. Run it twice, and the title says \u201c(June) (June)\u201d. Test on a copy.")),
], note("For Each takes every slide, one after the other. You write the steps only once.", ["Write <strong>For Each s In a.Slides</strong>.", "Write the steps for one slide. Use <strong>s</strong>.", "Write <strong>Next s</strong>.", "Test it with a list first: <strong>Debug.Print</strong>.", "Then let it change something."], RUNB, "for-each-slide",
        ("List the titles", "<p>Run it. The list shows every title.</p>", vb(*D3, src=LIST), ["s is a different slide each time.", "t is the text of its title.", "Debug.Print writes one line for each slide."]),
        ("Slides(1) inside the loop", "The loop runs, but it always takes slide 1.", "Use s"),
        [practice("Medium", "Numbers, please", "<p>Change the code: the list shows the number of each slide and not its title.</p>", vb(*D3, src=LIST), vb(*D3, src=[r.replace("t.Text", "s.SlideIndex") for r in LIST]), "<p>The line is now <code>Debug.Print s.SlideIndex</code>. It prints 1, 2, 3 and 4.</p>")]))

FIND = sub("FindEmpty", *A0, *DS, "For Each s In a.Slides", *TT, '    If t.Text = "" Then', '        Debug.Print "Slide " & s.SlideIndex', "    End If", "Next s")
FIND0 = sub("FindEmpty", *A0, *DS, "For Each s In a.Slides", *TT, '    If t.Text <> "" Then', '        Debug.Print "Slide " & s.SlideIndex', "    End If", "Next s")
DP = ["Dim s As Slide", "Dim p As Shape"]
ALTX = sub("FindNoAlt", *A0, *DP, "For Each s In a.Slides", "    For Each p In s.Shapes", "        If p.Type = msoPicture Then", '            If p.AlternativeText = "" Then', "                Debug.Print s.SlideIndex, p.Name", "            End If", "        End If", "    Next p", "Next s")
FULL = sub("FindFull", *A0, "Dim s As Slide", "For Each s In a.Slides", "    ' your If block", "", "Next s")
FULLOK = sub("FindFull", *A0, "Dim s As Slide", "For Each s In a.Slides", "    If s.Shapes.Count > 3 Then", '        Debug.Print "Slide " & s.SlideIndex', "    End If", "Next s")
D5 = [slide("Our farms", "Two farms in Peru", pics=[own("beanphoto", 22, 6, 9, 10)]), slide("", "Coffee, tea and cake"), slide("Our cup", "It is red", pics=[own("cupphoto", 18, 6, 14, 10, "A red cup of coffee")]), slide("", "Thank you")]
bx = lambda n, t, x: shape("rect", n, x, 10, 7, 4, t, "teal", "deep", ts=18)   # noqa: E731
D5F = [slide("Prices", "In euros"), slide("How we work", "Three steps", pics=[bx(1, "Buy", 3), bx(2, "Roast", 12), bx(3, "Sell", 21)]), slide("Team", "Six people", pics=[bx(1, "Rosa", 3)]), slide("Year plan", "Four parts", pics=[bx(1, "Spring", 1), bx(2, "Summer", 9), bx(3, "Autumn", 17), bx(4, "Winter", 25)])]
OTHF = [slide("A", "x", pics=[bx(1, "1", 3), bx(2, "2", 12)]), slide("B", "x"), slide("C", "x")]
S.lesson("if-find-problems", "Decide: If", "Let a macro find slides with no title and pictures with no alt text.", [
    learn("A question in the code", "<p>\u201cIf it rains, take an umbrella.\u201d You do this every day: you ask a question, and then you decide. <strong>If</strong> gives the same power to a macro.</p>", terms=["Condition", "If"], img="if-then", box=RUNB,
          cheat=[("If ... Then", "The question"), ("End If", "The end of the lines that belong to it"), ('= ""', "Is empty"), ("<>", "Is not equal to"), ("msoPicture", "The type of a picture")]),
    q("What does this question mean? If t.Text = \"\" Then", ["Is the text empty?", "Is the text long?", "Has the text quotation marks?", "Is the text bold?"], "Two quotation marks with nothing between them mean: no text."),
    learn("Slides with no title", "<p>A slide without a title is a problem: people who use a screen reader find slides by their titles. This macro looks for them.</p>", vba=FIND),
    learn("Find the empty titles", "<p>Try it: run <strong>FindEmpty</strong>. It says 2 and 4. Go to slide 2, write a title, and run it again. What changes?</p><p>The code knows only titles that are empty. If the title <strong>box</strong> is deleted too, ask first: <strong>If s.Shapes.HasTitle Then</strong>.</p>", deck=vb(*D5, src=FIND), rem=True),
    learn("A loop in a loop", "<p>For pictures, we need two loops: every slide, and on it every object. Then two questions: is it a picture? Is its alt text empty?</p><p>Try it: run <strong>FindNoAlt</strong>.</p>", deck=vb(*D5, src=ALTX),
          after="<p>It finds the coffee beans on slide 1. The red cup already has alt text. In PowerPoint, a picture that sits in a placeholder has another type, so this short macro does not see it. The Accessibility Checker in Section 10 finds them all.</p>"),
    q("A presentation has no problems. What does FindEmpty show?", ["Nothing at all", "An error", "The number 0", "All the slides"], "The question is never true, so the line inside never runs.", title="Predict the result"),
    fill("Complete the question.", ["[[If]] p.AlternativeText = \"\" [[Then]]", "    Debug.Print p.[[Name]]", "[[End]] If"], ["When", "Stop"], "If, Then, End If: three parts, and the last one is easy to forget."),
    task("Find the mistake: the wrong slides", "<p>The macro should find slides with an <strong>empty</strong> title. It finds all the other slides.</p><ol><li>Run it: it says 1 and 3.</li><li>Look at the sign in the question, and correct it.</li><li>Run it again.</li></ol>", vb(*D5, src=FIND0),
         [ran("FindEmpty"), ex("said", "It finds slides 2 and 4", has=["Slide 2", "Slide 4"]), ex("vbtest", "It works with other slides too", sub="FindEmpty", slides=[slide("", "a"), slide("B", "b"), slide("C", "c")], said=["Slide 1"], lacks=["Slide 2", "Slide 3"])], sol(D5, run_line("FindEmpty", FIND)), "<> means \u201cis not\u201d. We want \u201cis\u201d."),
    task("Your turn: find full slides", "<p>Which slides have too many objects?</p><ol><li>Write an If block in the loop. The question: is <strong>s.Shapes.Count</strong> bigger than <strong>3</strong>?</li><li>If yes, the macro prints the word <strong>Slide</strong>, a space, and the number of the slide.</li><li>Run it. It should find slides 2 and 4.</li><li>Save as <strong>full-slides</strong> in the <strong>Work</strong> folder.</li></ol>", vb(*D5F, src=FULL, save=SAVE_IN),
         [ex("code", "The code has an If block", compile=True, has=["If ", "End If"]), ran("FindFull"), ex("said", "It finds slides 2 and 4", has=["Slide 2", "Slide 4"]), ex("vbtest", "It works with other slides too", sub="FindFull", slides=OTHF, said=["Slide 1"], lacks=["Slide 2", "Slide 3"]), saved("full-slides")],
         sol(D5F, run_line("FindFull", FULLOK), save_line("full-slides")), "The sign for \u201cbigger than\u201d is >. Three lines: If ... Then, Debug.Print ..., End If.",
         tip=tip("find first, change later", "A macro that only finds things can break nothing. Write this macro first. When its list is right, let another macro change the slides.")),
], note("If runs some lines only when a condition is true. In a loop, it finds the slides that have a problem.", ["Write the loop first.", "Write the question: <strong>If ... Then</strong>.", "Write what happens when it is true.", "End with <strong>End If</strong>.", "Run it, and check one slide by hand."], RUNB, "if-then",
        ("Slides with no title", "<p>Run it. Then give slide 2 a title and run it again.</p>", vb(*D5, src=FIND), ["The loop takes every slide.", "The question is: is the title empty?", "Only then, the number is printed."]),
        ("If without End If", "The code does not start: Block If without End If.", "One End If for each If block"),
        [practice("Medium", "Pictures with no alt text", "<p>Run <strong>FindNoAlt</strong>. Then select the picture, write alt text, and run it again.</p>", {**vb(*D5, src=ALTX), "tools": ["alt"]}, vb({**D5[0], "pics": [own("beanphoto", 22, 6, 9, 10, "Green coffee beans")]}, *D5[1:], src=ALTX), "<p>Now the list is empty.</p>")]))

D6 = [big("Our coffee", 28, "Six kinds"), big("Our farms", 60, "Peru and Rwanda"), big("Our shops", 36, "Six caf\u00e9s"), big("Contact", 20, "Ask for Tom")]
SIZE = ["Option Explicit", "", *sub("SameTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    t.Font.Size = 40", "    t.Font.Bold = True", "Next s")]
TYPO = ["Option Explicit", "", *sub("SameTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    tt.Font.Size = 40", "Next s")]
TYPOK = ["Option Explicit", "", *sub("SameTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    t.Font.Size = 40", "Next s")]
FONT0 = ["Option Explicit", "", *sub("BrandTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    With t.Font", "        ' your lines", "    End With", "Next s")]
FONT = ["Option Explicit", "", *sub("BrandTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    With t.Font", "        .Size = 36", '        .Name = "Georgia"', "        .Bold = True", "    End With", "Next s")]
WITHC = sub("Example", "' ...", "With t.Font", "    .Size = 36", '    .Name = "Georgia"', "    .Color.RGB = RGB(192, 0, 0)", "End With")[2:-1]
S.lesson("change-many-slides", "Change Many Slides, Then Compile", "Give all titles the same font and size, and find mistakes before you run the code.", [
    learn("Every slide looks different", "<p>Four people made four slides. The titles have four sizes. With the Slide Master, you can repair this only if nobody changed the titles by hand. A macro repairs them all.</p>", terms=["Compile", "Option Explicit"], img="change-many-slides", box=CMP,
          cheat=[("t.Font.Size = 40", "The size of the letters"), ('t.Font.Name = "Arial"', "The font"), ("t.Font.Bold = True", "Bold"), ("With ... End With", "Several changes to one object")]),
    q("Why do we write Option Explicit in the first line?", ["VBA then finds names with a spelling mistake", "The code runs in colour", "The file becomes smaller", "The macro then starts without a click"], "Without it, VBA thinks that a wrong name is a new variable. The macro fails later, in a strange way."),
    learn("Four sizes, one click", "<p>Try it: look at the four slides. Then click <strong>Compile</strong> and after that <strong>Run</strong>. Look at the titles again.</p>", deck=vb(*D6, src=SIZE), after="<p>Now change 40 to another size, and run it again.</p>", rem=True),
    learn("With: say it once", "<p>Do you want to change the size, the font and the colour? Then <strong>With</strong> saves work. Each line inside starts with a dot. It means: of this thing.</p><p>RGB mixes a colour from red, green and blue, each from 0 to 255.</p>", vba=[r[4:] for r in WITHC]),
    q("Compile finds no mistakes. Is the result sure to be right?", ["No, you must still look at the slides", "Yes, Compile also checks the design", "Yes, on Mondays", "No, the code never runs"], "Compile checks the words. It does not know that you wanted size 40 and wrote 400.", title="Predict the result"),
    fill("Complete the code.", ["[[Option]] Explicit", "t.[[Font]].Size = 40", "[[With]] t.Font", "    .[[Bold]] = True"], ["Strong", "Size"], "End With comes after the last line with a dot."),
    task("Find the mistake: Compile helps", "<p>Somebody typed too fast. One name is wrong.</p><ol><li>Open <strong>Visual Basic</strong> and click <strong>Compile</strong>. Which line is it?</li><li>Correct the name, and compile again.</li><li>Run it: all titles have size 40.</li></ol>", vb(*D6, src=TYPO), [ex("code", "Compile finds no mistakes", compile=True, has=["Option Explicit"]), ran("SameTitles"), ex("looks", "All titles have size 40", slides=[1, 2, 3, 4], size=40)], sol(D6, run_line("SameTitles", TYPOK)), "Compare the name with the line that starts with Dim."),
    task("Your turn: titles for the brand", "<p>The brand guide says: titles are <strong>Georgia</strong>, <strong>36</strong> points and <strong>bold</strong>.</p><ol><li>Write the three lines inside <strong>With t.Font</strong>. Each line starts with a dot.</li><li>Compile, and correct your mistakes.</li><li>Run it, and look at all the slides.</li><li>Save as <strong>brand-titles</strong> in the <strong>Work</strong> folder.</li></ol>", vb(*D6, src=FONT0, save=SAVE_IN),
         [ex("code", "Compile finds no mistakes", compile=True, has=["For Each", "Option Explicit"]), ran("BrandTitles"), ex("looks", "All titles have size 36", slides=[1, 2, 3, 4], size=36), ex("looks", "All titles are Georgia", slides=[1, 2, 3, 4], font="georgia"), ex("looks", "All titles are bold", slides=[1, 2, 3, 4], bold=True), saved("brand-titles")],
         sol(D6, run_line("BrandTitles", FONT), save_line("brand-titles")), "The first line is .Size = 36. The name of a font needs quotation marks.",
         tip=tip("make a copy first", "Before a macro changes slides, save a copy of the file. Undo does not always bring everything back.")),
    real("<p>You need PowerPoint for Windows or Mac. Use a <strong>copy</strong> of an old presentation.</p><ol><li>Open the copy. Press <strong>Alt + F11</strong> and choose <strong>Insert</strong> &gt; <strong>Module</strong>.</li><li>Type the code of <strong>SameTitles</strong> from this lesson. Every slide in your copy needs a title.</li><li>Choose <strong>Debug</strong> &gt; <strong>Compile VBAProject</strong>.</li><li>Click inside the macro and press <strong>F5</strong>.</li><li>Close the file without saving, if you do not like it.</li></ol>", "all titles in size 40 and bold. If a slide has no title box, the macro stops at the line with Shapes.Title."),
], note("A macro can give all titles the same look. Compile finds spelling mistakes before the code runs.", ["Write <strong>Option Explicit</strong> in line 1.", "Loop through the slides.", "Change the font inside <strong>With</strong> and <strong>End With</strong>.", "Choose <strong>Debug</strong> &gt; <strong>Compile</strong>.", "Save a copy of your file.", "Run it, and look at the slides."], CMP, "change-many-slides",
        ("From four sizes to one", "<p>Compile first, then run it.</p>", vb(*D6, src=SIZE), ["Option Explicit is in line 1.", "Every title gets size 40.", "Every title is bold."]),
        ("t.Size = 40", "The text has no size. Its font has one.", "t.Font.Size = 40"),
        [practice("Easy", "Smaller", "<p>All titles should have size <strong>32</strong>.</p>", vb(*D6, src=TYPOK), vb(*[big(d["title"][0]["t"], 32, *d["body"]) for d in D6], src=[r.replace("= 40", "= 32") for r in TYPOK]), "<p>The line is now <code>t.Font.Size = 32</code>. You change only one number.</p>")]))

DL = ["Dim s As Slide", "Dim lay As CustomLayout", "Dim n As Long", "Dim w As Variant"]


def maker(name, items, place="n = a.Slides.Count + 1"):
    return sub(name, *A0, *DL, "Set lay = a.SlideMaster _", "    .CustomLayouts(2)", "For Each w In Array( _", *[f'        "{t}"' + (", _" if k < len(items) - 1 else ")") for k, t in enumerate(items)], f"    {place}", "    Set s = a.Slides.AddSlide(n, lay)", "    s.Shapes(1).TextFrame _", "        .TextRange.Text = w", "Next w")


D7 = [first("Our coffee", "Thimble Hill Coffee Roasters")]
CO = ["House blend", "Peru", "Rwanda"]
MK, MKBAD, MKOK = maker("NewSlides", CO), maker("NewSlides", ["Monday", "Tuesday", "Wednesday"], "n = 1"), maker("NewSlides", ["Monday", "Tuesday", "Wednesday"])
CAKES = ["Carrot cake", "Lemon cake", "Plum cake", "Nut cake"]
S.lesson("slides-from-a-list", "Make Slides from a List", "Write a list in the code, and get one slide for each line.", [
    learn("Twelve products, twelve slides", "<p>You have a list of products. Each one needs a slide with its name as the title. New Slide, click, type, New Slide, click, type ... or one macro.</p>", terms=["Array", "Index"], img="slides-from-a-list", box=RUNB,
          cheat=[("Array(\"A\", \"B\")", "A list in the code"), ("Slides.AddSlide(n, lay)", "A new slide at place n, with a layout"), ("CustomLayouts(2)", "The second layout: Title and Content")]),
    q("A presentation has 5 slides. Where should a new slide go, if it is the last one?", ["Place 6: Slides.Count + 1", "Place 5: Slides.Count", "Place 1", "Place 0"], "At place 5, the new slide would stand before the old last slide."),
    learn("The parts of the macro", "<p><strong>w</strong> is one word from the list, and then the next one. <strong>n</strong> is the place for the new slide. <strong>AddSlide</strong> makes it, and gives it back to us as <strong>s</strong>.</p>", vba=MK),
    learn("Three new slides", "<p>Try it: run <strong>NewSlides</strong>. Then click <strong>Undo</strong>, write one more kind of coffee in the list, and run it again.</p>", deck=vb(*D7, src=MK), after="<p>Did you forget a comma between two names? Compile tells you the line.</p>", rem=True),
    q("What happens if you run NewSlides twice?", ["You get six new slides, each name two times", "Nothing, the slides are already there", "The slides are deleted", "PowerPoint closes"], "The macro does not look at the old slides. It always adds new ones.", title="Predict the result"),
    fill("Complete the code.", ["For Each w In [[Array]](\"A\", \"B\")", "n = a.Slides.Count [[+]] 1", "a.Slides.[[AddSlide]](n, lay)", "[[Next]] w"], ["-", "NewPage"], "A list, a place, a new slide, and the next word."),
    task("Find the mistake: the week runs backwards", "<p>The macro makes a slide for each day. But Wednesday comes first!</p><ol><li>Run it, and look at the order of the slides. Then click <strong>Undo</strong>.</li><li>Every new slide goes to place 1. Correct this line: each new slide should be the <strong>last</strong> one.</li><li>Run it once.</li></ol>", vb(first("Our week", "Thimble Hill"), src=MKBAD),
         [ran("NewSlides"), chk("order", "The title slide is first, then Monday, Tuesday and Wednesday", "The slides are not in the right order.", is_=["Our week", "Monday", "Tuesday", "Wednesday"]), ex("vbtest", "It works with other slides too", sub="NewSlides", slides=D3, count=7, want=[[1, "title", "Coffee for your office"], [7, "title", "Wednesday"]])],
         sol([first("Our week", "Thimble Hill")], run_line("NewSlides", MKOK)), "The place after the last slide is a.Slides.Count + 1."),
    task("Your turn: four cakes", "<ol><li>Change the list. It should have four cakes: <strong>Carrot cake</strong>, <strong>Lemon cake</strong>, <strong>Plum cake</strong> and <strong>Nut cake</strong>.</li><li>Change the name of the macro to <strong>CakeSlides</strong>.</li><li>Compile, and run it once.</li><li>Save as <strong>cakes</strong> in the <strong>Work</strong> folder.</li></ol>", vb(first("Our cakes", "Fresh every morning"), src=MK, save=SAVE_IN),
         [ex("code", "Compile finds no mistakes", compile=True, has=["Sub CakeSlides", "Array"]), ran("CakeSlides"), chk("order", "The four cakes come after the title slide", "The slides are not the ones from the list.", is_=["Our cakes", *CAKES]), saved("cakes")],
         sol([first("Our cakes", "Fresh every morning")], run_line("CakeSlides", maker("CakeSlides", CAKES)), save_line("cakes")), "Between two names, there is a comma, a space and the sign _ at the end of the line. After the last name, there is only the bracket.",
         tip=tip("a long list from Excel", "For 100 names, do not type them. Copy the column from Excel into Outline View, or let a macro read a text file.")),
], note("A macro can make a new slide for every line in a list.", ["Write the list with <strong>Array</strong>.", "Take a layout: <strong>a.SlideMaster.CustomLayouts(2)</strong>.", "Loop through the list.", "Add a slide at <strong>a.Slides.Count + 1</strong>.", "Write the word in the title.", "Run it once."], RUNB, "slides-from-a-list",
        ("Three kinds of coffee", "<p>Run it once, and look at the new slides.</p>", vb(*D7, src=MK), ["The list has three names.", "Each round makes one slide.", "Shapes(1) is the title of the new slide."]),
        ("AddSlide(a.Slides.Count, lay)", "The new slide stands before the last one.", "AddSlide(a.Slides.Count + 1, lay)"),
        [practice("Medium", "Two caf\u00e9s", "<p>Change the list to <strong>Harbour</strong> and <strong>Mill Lane</strong>. Run it once.</p>", vb(*D7, src=MK), vb(*D7, slide("Harbour"), slide("Mill Lane"), src=maker("NewSlides", ["Harbour", "Mill Lane"])), "<p>Two names, two slides.</p>")]))

GA = sub("GoodAnswer", "score = score + 1", 'MsgBox "Yes!"', "ActivePresentation.SlideShowWindow _", "    .View.Next")
WA = sub("WrongAnswer", 'MsgBox "No, sorry."', "ActivePresentation.SlideShowWindow _", "    .View.Next")
SH = sub("ShowScore", 'MsgBox "Your score: " & score')
QUIZ = ["Dim score As Long", "", *GA, "", *WA, "", *SH]
LOCAL = ["", *["Sub GoodAnswer()", "    Dim score As Long", *GA[1:]], "", *WA, "", *SH][1:]
bt = lambda n, t, x, fl="teal": shape("round", n, x, 10, 9, 3, t, fl, "deep", ts=20, b=True)   # noqa: E731


def mac(d, *names):   # the macro of each button
    return {**d, "pics": [{**p, "ad": {"mac": m}} if m else p for p, m in zip(d["pics"], names)]}


def quiz_slides(*rows):
    return [{"layout": "only", "title": t, "pics": [bt(k + 1, b, 2 + k * 11) for k, b in enumerate(bs)]} for t, bs in rows]


Q8 = quiz_slides(("Where does coffee grow?", ["On trees", "Under the sea"]), ("How hot is good coffee water?", ["20 degrees", "93 degrees"]), ("The end", ["My score"]))
Q8M = [mac(Q8[0], "GoodAnswer", "WrongAnswer"), mac(Q8[1], "WrongAnswer", "GoodAnswer"), mac(Q8[2], "ShowScore")]
Q8B = [Q8M[0], mac(Q8[1], "GoodAnswer", "WrongAnswer"), Q8M[2]]
BTN = lambda n, k: f"Rounded Rectangle {k}"   # noqa: E731


def macs(rows):   # checks: (slide, button number, words, macro)
    return [ex("macro", f"Slide {s}: \u201c{w}\u201d runs {m}", slide=s, of=BTN(s, k), is_=m) for s, k, w, m in rows]


R8 = quiz_slides(("Which bean is roasted?", ["The green one", "The brown one"]), ("The end", ["My score"]))
S.lesson("a-button-that-runs-a-macro", "A Button That Runs a Macro", "Make a quiz that counts the right answers.", [
    learn("A quiz with a memory", "<p>In Section 5, your quiz could say right or wrong. But it forgot everything at once. A macro can count. At the end, it shows how many answers were right.</p>", terms=["Action", "Module variable"], img="a-button-runs-a-macro", box=ACT,
          cheat=[("Dim score As Long", "A number for the score, at the top of the module"), ("score = score + 1", "One point more"), (".View.Next", "Go to the next slide in the show")]),
    q("Where do you write Dim score As Long, so that the score is not lost?", ["At the top of the module, before the first Sub", "Inside every Sub that uses the score", "On the last slide", "After End Sub"], "A variable inside a Sub is new every time. A variable at the top keeps its number."),
    learn("Three small macros", "<p>One for a good answer, one for a wrong answer, and one for the end.</p>", vba=QUIZ),
    learn("Play the quiz", "<p>Try it: start the <strong>slide show</strong> and click an answer on each slide. On the last slide, click <strong>My score</strong>. The message is in the line under the slide.</p><p>Then click a button on the slide, open <strong>Action</strong> and look: which macro does it run?</p>", deck={**vb(*Q8M, src=QUIZ, adv=["vba", "macroaction"]), "tools": ["show"]}, rem=True,
          after="<p>In PowerPoint, each message is a small box with an OK button.</p>"),
    q("You end the slide show and close the file. Tomorrow you open it again. What is the score?", ["0, it starts again", "The same as today", "100", "The score of another person"], "A variable lives only while the program remembers it. It is not saved in the file.", title="Predict the result"),
    fill("Complete the macro.", ["[[Dim]] score As Long", "[[Sub]] GoodAnswer()", "    score = [[score]] + 1", "    [[MsgBox]] \"Yes!\""], ["Slide", "Print"], "The old score and one more give the new score."),
    task("Find the mistake: hot or cold?", "<p>Slide 2 of the quiz says \u201cYes!\u201d when people click <strong>20 degrees</strong>. Good coffee needs 93 degrees.</p><ol><li>Go to slide 2. Click each button, open <strong>Action</strong>, and choose the right macro.</li><li>Play the slide show, and test both answers.</li></ol>", {**vb(*Q8B, src=QUIZ, adv=["vba", "macroaction"]), "tools": ["show"]}, macs([(2, 1, "20 degrees", "WrongAnswer"), (2, 2, "93 degrees", "GoodAnswer")]),
         sol(Q8, "[Run macro of Rounded Rectangle 1, slide 2: WrongAnswer]", "[Run macro of Rounded Rectangle 2, slide 2: GoodAnswer]"), "The two macros are in the wrong places. Change both."),
    task("Your turn: repair the score", "<p>In this quiz, the score is always empty at the end. And the buttons do nothing yet.</p><ol><li>In the code, <strong>Dim score As Long</strong> is inside a Sub. Move it to <strong>line 1</strong>, before the first Sub.</li><li>Slide 1: \u201cThe green one\u201d runs <strong>WrongAnswer</strong>, and \u201cThe brown one\u201d runs <strong>GoodAnswer</strong>.</li><li>Slide 2: \u201cMy score\u201d runs <strong>ShowScore</strong>.</li><li>Play the show.</li><li>Save as <strong>bean-quiz</strong> in the <strong>Work</strong> folder.</li></ol>", {**vb(*R8, src=LOCAL, adv=["vba", "macroaction"], save=SAVE_IN), "tools": ["show"]},
         [ex("code", "The score is at the top of the module", compile=True, has=["Dim score As Long\nSub"], lacks=["Sub GoodAnswer()\nDim"]), *macs([(1, 1, "The green one", "WrongAnswer"), (1, 2, "The brown one", "GoodAnswer"), (2, 1, "My score", "ShowScore")]), saved("bean-quiz")],
         sol(R8, code_line(QUIZ), "[Run macro of Rounded Rectangle 1, slide 1: WrongAnswer]", "[Run macro of Rounded Rectangle 2, slide 1: GoodAnswer]", "[Run macro of Rounded Rectangle 1, slide 2: ShowScore]", save_line("bean-quiz")), "Cut the line with Dim, and paste it over the first Sub. Then click each button and open Action.",
         tip=tip("a plan without macros", "On a computer where macros are blocked, these buttons do nothing. For guests and clients, use the links and triggers from Section 5.")),
    real("<p>You need PowerPoint for Windows or Mac.</p><ol><li>Make a slide with a question and two shapes for the answers. Make a last slide with one shape.</li><li>Press <strong>Alt + F11</strong>, choose <strong>Insert</strong> &gt; <strong>Module</strong>, and type the code from this lesson.</li><li>Back in PowerPoint, click the right answer. Choose <strong>Insert</strong> &gt; <strong>Action</strong> &gt; <strong>Run macro</strong> &gt; <strong>GoodAnswer</strong>. Give the other shapes WrongAnswer and ShowScore.</li><li>Save as <strong>.pptm</strong>. Start the slide show with <strong>F5</strong>, and click the answers.</li></ol>", "the message Yes! and then the next slide. On the last slide, the button shows Your score: 1."),
], note("In the slide show, a click on a shape can run a macro. A variable at the top of the module keeps the score.", ["Write <strong>Dim score As Long</strong> in line 1.", "Write a macro for the good answer: <strong>score = score + 1</strong>.", "Write one for the wrong answer, and one that shows the score.", "Select a button. Choose <strong>Insert</strong> &gt; <strong>Action</strong> &gt; <strong>Run macro</strong>.", "Test every button in the slide show."], ACT, "a-button-runs-a-macro",
        ("A short coffee quiz", "<p>Start the slide show and play.</p>", {**vb(*Q8M, src=QUIZ, adv=["vba", "macroaction"]), "tools": ["show"]}, ["Each button runs a macro.", "GoodAnswer adds one point.", "ShowScore reads the same variable."]),
        ("Dim score inside each Sub", "Every macro has its own new score, so the points are lost.", "Dim score at the top"),
        [practice("Easy", "One button", "<p>The button <strong>My score</strong> should run <strong>ShowScore</strong>.</p>", {**vb(Q8[2], src=QUIZ, adv=["vba", "macroaction"]), "tools": ["show"]}, vb(Q8M[2], src=QUIZ, adv=["vba", "macroaction"]), "<p>Select the button, and then open Action.</p>")]))

BM = [first("Barley Mill Bread", "Baked at night, on your table in the morning"), big("Our bread", 24, "Made with four things: flour, water, salt and time"), big("", 44, "Open from 6 to 14", "Closed on Monday"),
      {**big("Order online", 54, "Write to orders@barleymill.example"), "pics": [shape("round", 1, 20, 12, 10, 3, "What is new?", "teal", "deep", ts=20, b=True)]}]
P1 = sub("SameTitles", *A0, *DS, "For Each s In a.Slides", *TT, "    t.Font.Size = 40", "Next s")
P2 = sub("FindEmpty", *A0, *DS, "For Each s In a.Slides", *TT, '    If t.Text = "" Then', '        Debug.Print "Slide " & s.SlideIndex', "    End If", "Next s")
P3 = maker("NewBread", ["Rye bread", "Olive bread", "Nut bread"])
P4 = sub("SayNew", 'MsgBox "Three new kinds of bread"')
ST = ["Option Explicit", "", *[r.replace("In a.Slides", "In a.Slide").replace("t.Font.Size = 40", "tx.Font.Size = 40") for r in P1], "", *[r for r in P2 if "If" not in r and "Debug" not in r], "", *P4]
ST = [r.replace("In a.Slide", "In a.Slides") if r.endswith("In a.Slide") else r for r in ST]
ST[ST.index("Sub FindEmpty()") + 9:ST.index("Sub FindEmpty()") + 9] = ["    ' your If block"]
MID = ["Option Explicit", "", *P1, "", *P2, "", *P4]
FULLC = ["Option Explicit", "", *P1, "", *P2, "", *P3, "", *P4]
S.lesson("section-9-quiz-and-project", "Section 9 Quiz and Project", "Test yourself, then let macros check and finish the slides of a bakery.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>decide which macros are safe</li><li>write a macro and run it</li><li>use loops and questions on slides</li><li>make new slides from a list</li><li>put a macro behind a button</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("An email from a stranger has a presentation. A slide says: \u201cClick Enable Content.\u201d What do you do?", ["Close it, and do not turn it on", "Click it quickly", "Turn on all macros", "Click it, but only one time"], "This is the oldest trick with macros."),
    q("A presentation with macros is saved as .pptm.", True, "A .pptx file cannot keep macros."),
    q("Which line is right?", ["Set s = a.Slides(2)", "s = a.Slides(2)", "Let s be slide 2", "Slide 2 = s"], "A slide is an object, and an object needs Set."),
    q("What does the loop do? For Each s In a.Slides", ["It takes every slide, one after the other", "It makes a new slide for every title", "It counts to 10", "It deletes all the slides"], "The lines up to Next s run once for each slide."),
    q("How do you find a name with a spelling mistake before you run the code?", ["Option Explicit and Compile", "Run it 10 times", "Debug.Print and Alt + F8", "Ask the audience"], "Compile marks every name that has no Dim."),
    q("A variable keeps its value between two clicks. Where is its Dim line?", ["At the top of the module", "Inside the second Sub", "In the notes", "On the slide"], "All macros in the module can use it."),
    fill("Complete the code.", ["[[For]] Each s In a.Slides", "  [[If]] s.Shapes.Count > 5 [[Then]]", "  End If", "[[Next]] s"], ["Again", "Maybe"], "A question inside a loop: with this, you can check any presentation."),
    task("Project: Barley Mill Bread", "<p>A small bakery has four slides. The titles have different sizes, and one is missing. You have some code from a colleague.</p><ol><li>Click <strong>Compile</strong>. One name in <strong>SameTitles</strong> is wrong. Correct it, and run <strong>SameTitles</strong>. [3]</li><li>In <strong>FindEmpty</strong>, write an If block in place of the comment. If the title is empty, print <strong>Slide</strong>, a space and the number. Run it. [3]</li><li>Give the slide that it finds the title <strong>Opening hours</strong>. Type it on the slide. [1]</li>"
         "<li>Copy the macro below into the code. In its list, write <strong>Rye bread</strong>, <strong>Olive bread</strong> and <strong>Nut bread</strong>. Run it <strong>once</strong>. [2]</li><li>On slide 4, the button \u201cWhat is new?\u201d should run <strong>SayNew</strong>. [2]</li><li>Save as <strong>barley-mill</strong> in the <strong>Work</strong> folder. [1]</li></ol><p>12 marks. This is the macro for step 4:</p>"
         + '<pre class="pc-code"><code>' + "\n".join(maker("NewBread", ["Bread 1", "Bread 2", "Bread 3"])).replace('"', "&quot;") + "</code></pre>",
         vb(*BM, src=ST, adv=["vba", "macroaction"], save=SAVE_IN),
         [ex("code", "Compile finds no mistakes", compile=True, has=["Option Explicit", "Sub SameTitles", "Sub FindEmpty", "Sub NewBread", "Sub SayNew"]), ex("looks", "Titles 1, 2 and 4 have size 40", slides=[1, 2, 4], size=40), ex("vbtest", "FindEmpty finds slides with an empty title", sub="FindEmpty", slides=[slide("", "a"), slide("B", "b"), slide("", "c")], said=["Slide 1", "Slide 3"], lacks=["Slide 2"]),
          chk("order", "Slide 3 has its title, and the three new slides come last", "The titles of the slides are not right yet.", is_=["Barley Mill Bread", "Our bread", "Opening hours", "Order online", "Rye bread", "Olive bread", "Nut bread"]), *macs([(4, 1, "What is new?", "SayNew")]), saved("barley-mill")],
         sol([*BM[:2], big("Opening hours", 44, *BM[2]["body"]), BM[3]], run_line("SameTitles", MID), run_line("NewBread", FULLC), "[Run macro of Rounded Rectangle 1, slide 4: SayNew]", save_line("barley-mill")),
         "Did a macro run two times? Click Undo until the extra slides are gone. Your If block has three lines, as in Lesson 5.", tip=tip("write what it does", "Write a comment above each macro: what it does, who made it and when. In one year, you will be happy about it."), project=True),
    learn("Now try it in PowerPoint", "<p>This step is optional. You need PowerPoint for Windows or Mac.</p><ol><li>Download the practice file and the text file with the code. No file has a macro inside, so nothing is blocked.</li><li>Open the presentation. Press <strong>Alt + F11</strong> and choose <strong>Insert</strong> &gt; <strong>Module</strong>.</li><li>Open the text file, copy the code, and paste it into the module.</li><li>Do the steps of the project.</li><li>Save as <strong>PowerPoint Macro-Enabled Presentation (*.pptm)</strong>.</li></ol>", practice=True,
          after="<p>Compare your slides with the model answer. The finished code is a text file too.</p>"),
])


def crlf(rows):
    return ("\r\n".join(rows) + "\r\n").encode("utf-8")


if __name__ == "__main__":
    S.write()
    out = ROOT / "files" / "powerpoint-expert"
    (out / "section-9-project-code.txt").write_bytes(crlf(["' Barley Mill Bread: the code before any change", *ST, "", "' For step 4: change the list, then run it once", *maker("NewBread", ["Bread 1", "Bread 2", "Bread 3"])]))
    (out / "section-9-finished-code.txt").write_bytes(crlf(["' Barley Mill Bread: the finished code", *FULLC]))
    (out / "section-9-all-macros.txt").write_bytes(crlf(["' PowerPoint Expert, Section 9: the macros of the lessons. Put each part into its own module.", "", "' Lesson 1", *COUNT, "", "' Lesson 2", *HELLO, "", "' Lesson 3", *FST, "", "' Lesson 4", *LIST, "", *NUMOK, "", "' Lesson 5", *FIND, "", *ALTX, "", "' Lesson 6", *P1, "", "' Lesson 7", *MK]))
