"""Builds content/word-expert/section-11.json and notes-11.json (Word Expert, Section 11 Macros and VBA). Run: python3 scripts/make_word_expert_section11.py
Checked on 26 Dec 2026 (plan, part 10, and Microsoft's VBA reference): View > Macros > Record Macro (name, Button or Keyboard, Store macro in, Description); the mouse cannot select text while recording; macros in files from the internet are blocked; Organizer > Macro Project Items;
Selection.HomeKey, EndKey, TypeText, Font, Find; ActiveDocument.Paragraphs, Range, InsertAfter. The page writes shorter code than the real recorder, and lesson 4 says so."""
from word_expert_lib import *

T = {
    "Macro": "A list of steps that Word does with one click.",
    "VBA": "The language of macros in Word, Excel and PowerPoint.",
    "Enable Content": "The button that lets the macros of a file work.",
    "Record Macro": "Word writes down everything that you do.",
    "Stop Recording": "The end of the list of steps.",
    "Store macro in": "The file that keeps the macro.",
    "Shortcut key": "Keys that start a macro, such as Ctrl + Alt + R.",
    "Module": "A page in the code editor with one or more macros.",
    "Selection": "In code: the cursor, or the selected text.",
    "Comment": "A note in the code for people. It starts with an apostrophe (').",
    "Visual Basic Editor": "The window where you read and change the code.",
    "Organiser (macros)": "Copies modules from one file to another.",
    "ActiveDocument": "In code: the document that is open in front of you.",
    "Range": "In code: a piece of the document, without selecting it.",
    "For Each": "Does the same steps with every thing in a group.",
    "If": "Does the steps only when something is true.",
}
REM = {
    1: ["A macro can do everything that you can do, good and bad.", "Not sure? Do not enable it. Ask the person who sent it."],
    2: ["Plan first, then record, then stop.", "Begin with Ctrl + Home or Ctrl + End, so that the macro always starts in the same place."],
    3: ["A macro name has no spaces and starts with a letter.", "Normal.dotm: all your documents. A document: only this one."],
    4: ["Every line is one of your steps.", "Selection is the place where you are."],
    5: ["Test a changed macro on a copy of the document.", "Word marks the line with the mistake."],
    6: ["The Organiser copies whole modules, not single macros.", "Rename NewMacros before you copy it."],
    7: ["ActiveDocument, then Paragraphs, then Range.", "With a Range, the cursor can stay where it is."],
    8: ["For Each goes through all paragraphs. If decides.", "Every For Each needs a Next. Every If block needs an End If."],
}
term = cards(T)
MAW = {"path": "File > Options > Trust Centre > Trust Centre Settings > Macro Settings", "note": "Leave the setting <strong>Disable VBA macros with notification</strong>. Files with macros end with <strong>.docm</strong> or <strong>.dotm</strong>. Word blocks macros in files from the internet, and there is no button Enable."}
RMW = {"path": "View > Macros > Record Macro", "note": "The button is also on the tab <strong>Developer</strong>. While you record, the pointer has a small cassette. You can click buttons with the mouse, but you must select text with the keys."}
NAW = {"path": "View > Macros > Record Macro", "note": "<strong>Button</strong> opens the Quick Access Toolbar settings: choose the macro and click <strong>Add</strong>. <strong>Keyboard</strong> opens a box: press the new keys and click <strong>Assign</strong>. You can also do both later in <strong>File &gt; Options</strong>."}
RCW = {"path": "View > Macros > View Macros > Edit", "win": "Alt + F11", "mac": "Fn + Option + F11", "note": "Real recorders write much more than you did. A simple change of the font can have 30 lines, because Word writes down every setting in the box. Our page writes the short version."}
EDW = {"path": "Developer > Visual Basic", "win": "Alt + F11, then F5", "note": "<kbd>F5</kbd> runs the macro with the cursor in it. <kbd>F8</kbd> runs one line at a time. Word saves the code together with the file: a document must be a <strong>.docm</strong> file."}
COW = {"path": "View > Macros > View Macros > Organiser", "note": "The tab is <strong>Macro Project Items</strong>. Use <strong>Close File</strong> and <strong>Open File</strong> under a list to choose another file."}
OBW = {"path": "Developer > Visual Basic > Insert > Module", "note": "Type <strong>Sub</strong> and a name, and press <kbd>Enter</kbd>. Word writes <strong>End Sub</strong>. Select a word such as Paragraphs and press <kbd>F1</kbd> for help."}
LOW = {"path": "Developer > Visual Basic", "note": "<strong>Option Explicit</strong> at the top of the module helps: Word tells you when a name has a typing mistake. The macro does not end? Press <kbd>Ctrl</kbd> + <kbd>Break</kbd>."}
N_, D_ = "Normal.dotm", "Document1.docm"


def pre(*lines):
    return '<pre class="pc-code"><code>' + "\n".join(x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;") for x in lines) + "</code></pre>"


def d11(*lines, tools=(), mods=None, macs=None, js="", **more):
    j = {**({"mods": mods} if mods else {}), **({"macs": macs} if macs else {}), **more.pop("jobs", {})}
    return text_doc(*lines, tools=tools, js=js or "p=p;", **({"jobs": j} if j else {}), **more)


def code(*l):
    return "\n".join(l) + "\n"


class VExp(Exp):
    def write(self, src, file=N_, mod="NewMacros", line="Click Visual Basic. Change the code. It should be:"):
        """New code in a module. Each line of it is a line of the solution."""
        self.say(line, *[x for x in src.split("\n") if x.strip()])
        self.d_code = src
        return self.js(f"X.vbs.setCode(j,{json.dumps(file)},{json.dumps(mod)},{json.dumps(src)});")

    def record(self, name, steps, file=N_, key="", btn=False, d="", says=()):
        """Record Macro: the steps are lines of VBA. They run on the page, and they are the macro."""
        s = "\n".join(steps)
        self.js(f"{{const r=X.vba.run('Sub M()\\n'+{json.dumps(s)}+'\\nEnd Sub','M',{{paras:p,sel:{{a:0,b:0}}}});if(!r.ok)throw Error(r.err);p=r.paras;X.vbs.putSub(j,{json.dumps(file)},'NewMacros',{json.dumps(name)},{json.dumps(s)}.split('\\n'),{json.dumps(d)});j.macs={{...j.macs,{json.dumps(name)}:{{in:{json.dumps(file)},key:{json.dumps(key)},btn:{json.dumps(btn)},d:{json.dumps(d)}}}}};}}")
        return self.say(*says, "Click Stop Recording.")

    def play(self, name, file=N_, ans=(), line=None):
        return self.js(f"{{const r=X.vbaRun(p,j,{json.dumps(file)},{json.dumps(name)},{json.dumps(list(ans))});p=r.paras;}}", line or f"Click View Macros. Choose {name}. Click Run.")

    def drop(self, name, file=N_):
        return self.js(f"{{const c=X.vbs.dropSub(j.mods[{json.dumps(file)}].NewMacros,{json.dumps(name)});X.vbs.setCode(j,{json.dumps(file)},'NewMacros',c.trim()?c:null);}}", f"Click View Macros. Choose {name}. Click Delete.")


MC = lambda label, name, **is_: C("macro", label, "Click View Macros and look at the list.", name=name, is_={k.rstrip("_"): v for k, v in is_.items()})   # noqa: E731
VC = lambda label, sub, fail="Open Visual Basic and compare your code.", **kw: C("vcode", label, fail, sub=sub, **kw)   # noqa: E731
RAN = lambda name, n=None: C("ran", f"The macro {name} ran", "Click View Macros > Run.", name=name, **({"n": n} if n else {}))   # noqa: E731
VT = lambda label, sub, lines, then=(), said=(), ans=(), fail="Look at the steps again.", **kw: C("vtest", label, fail, sub=sub, doc={"paras": lines}, then=list(then), **({"said": list(said)} if said else {}), **({"ans": list(ans)} if ans else {}), **kw)   # noqa: E731
SAID9 = lambda *w: C("said9", "The message is right", "Run the macro again.", has=list(w))   # noqa: E731


def lines_(*l):
    return {"type": "lines", "is": list(l)}


def looks_(words, every=False, **is_):
    return {"type": "looks", "words": words, "is": is_, **({"every": True} if every else {})}


HOME, END, SHEND = "Selection.HomeKey Unit:=wdStory", "Selection.EndKey Unit:=wdStory", "Selection.EndKey Unit:=wdLine, Extend:=wdExtend"
TYPE = lambda t: f'Selection.TypeText Text:="{t}"'   # noqa: E731
PARA = "Selection.TypeParagraph"
BOLD = "Selection.Font.Bold = wdToggle"
SIZE = lambda n: f"Selection.Font.Size = {n}"   # noqa: E731
STYLE = lambda n: f'Selection.Style = ActiveDocument.Styles("{n}")'   # noqa: E731


def lessons():
    out = []
    FILES = [["bins.docm", "From Lena in your office. You asked her for it this morning."], ["invoice.docm", "From an address that you do not know: \u201cPay today!\u201d"], ["prize.docm", "\u201cYou won a phone. Enable the macros to see it.\u201d"], ["report.docm", "From Mr Ng. He did not say that he would send a file."]]
    a2 = d11("# My mail this morning", "Four files with macros came today.", tools=("trust",), files=FILES)
    a5 = d11("# My mail this morning", "Tom decided too fast.", tools=("trust",), files=FILES[:3], jobs={"trust": {"bins.docm": "no", "invoice.docm": "yes", "prize.docm": "yes"}})
    TR = lambda **is_: C("trusted", "Every decision is safe", "Who sent it? Why does it need a macro? Did you expect it?", is_=is_)   # noqa: E731
    out.append(lesson("what-a-macro-is", "What a Macro Is, and When It Is Safe to Enable One", "One click for ten steps, and three questions before you trust a file.",
        intro("The same ten clicks, every Friday", "<p>Every Friday, Lena gets a list. She makes the title big, deletes empty lines, and adds the date. Ten clicks each time. A <strong>macro</strong> remembers the clicks and does them alone. But a macro can also do bad things. So Word asks you before it runs a macro from another person.</p>", [term("Macro"), term("VBA"), term("Enable Content")], "what-a-macro-is", MAW),
        quiz("A stranger sends you a file. A yellow bar says that macros are disabled. What do you do?", ["Leave them disabled", "Click Enable Content", "Turn off all warnings", "Send the file to a friend"], "You can read most files without their macros."),
        learn("Four files", ol("Click <strong>Open the files</strong>. Read who sent each file.", "Decide for each file: enable, do not enable, or ask the sender first.", "Ask the sender in a <strong>new</strong> message or by phone. Do not answer the strange mail."), doc=a2, cheat=cheat((".docm", "A document that can have macros"), ("Yellow bar", "Macros are off. You decide"), ("Red bar", "Word blocked them. Leave it so")), remember=REM[1]),
        predict("Word blocks the macros of a file from the internet. The bar is red. Is there a button Enable Content?", ["No", "Yes", "Yes, after one minute", "Only for pictures"], "Microsoft took it away, because many people clicked it without thinking."),
        fill("Complete the sentences.", ["A document with macros ends with .[[docm]]", "The language of macros is [[VBA]].", "Not sure? [[Ask]] the sender."], ["docx", "Print"], "A .docx file can never have macros."),
        task("Find the mistake: Tom enabled the wrong files", "<p>Tom enabled two dangerous files, and he did not trust Lena, who works next to him. Correct his three decisions.</p>", a5, "Lena is in your office, and you asked for the file.", [TR(**{"bins.docm": ["yes"], "invoice.docm": ["no"], "prize.docm": ["no"]})],
             Exp(a5).set("Click Open the files. bins.docm: Enable Content. invoice.docm and prize.docm: Do not enable the macros. Click OK.", trust={"bins.docm": "yes", "invoice.docm": "no", "prize.docm": "no"})),
        task("Your turn: decide", "<p>Decide for all four files. One of them needs a question first.</p>", a2, "You know Mr Ng, but you did not expect a file.", [TR(**{"bins.docm": ["yes"], "invoice.docm": ["no"], "prize.docm": ["no"], "report.docm": ["ask"]})],
             Exp(a2).set("Click Open the files. bins.docm: Enable Content. invoice.docm and prize.docm: Do not enable. report.docm: Ask the sender first. Click OK.", trust={"bins.docm": "yes", "invoice.docm": "no", "prize.docm": "no", "report.docm": "ask"}))))

    R_ = ("macros", "recorder")
    SIGN = [END, PARA, TYPE("Lena Berg, Gannet Row Homes")]
    b2 = d11("Dear Ms Ito", "Your key is ready.", tools=R_)
    b5 = d11("Dear Mr Ng", "The lift works again.", tools=R_, mods={N_: {"NewMacros": code("Sub Sign()", "  " + TYPE("Lena Berg, Gannet Row Homes"), "End Sub")}}, macs={"Sign": {"in": N_, "key": "", "btn": False, "d": ""}})
    b6 = d11("Rent day", "The rent day is the first day of the month.", tools=R_)
    out.append(lesson("record-your-first-macro", "Record Your First Macro", "Do it once, and Word does it again and again.",
        intro("Lena signs every letter", "<p>At the end of each letter, Lena types the same line. She turns on the <strong>recorder</strong>, does it once, and stops. From now on, one click is enough.</p>", [term("Record Macro"), term("Stop Recording")], "record-a-macro", RMW),
        quiz("Why does Lena press Ctrl + End first, after she starts the recorder?", ["So that the macro always goes to the end", "To save the letter", "To stop the recorder", "To select everything"], "Without it, the macro types at the place of the cursor."),
        learn("Record Sign", ol("Click <strong>Record Macro</strong>. Name: <strong>Sign</strong>. Click <strong>OK</strong>. The page has a red frame now.", "Click <strong>Keys</strong> &gt; <strong>Ctrl + End</strong>. Then <strong>Keys</strong> &gt; <strong>Enter</strong>. (On a computer, press the real keys.)", "Type <strong>Lena Berg</strong>, or use the button <strong>Type Text</strong>.", "Click <strong>Stop Recording</strong>.", "Click <strong>View Macros</strong> &gt; <strong>Run</strong>. The line comes again."), doc=b2, cheat=cheat(("Record Macro", "Start"), ("Stop Recording", "End"), ("View Macros > Run", "Do it again"), ("Ctrl + Home, Ctrl + End", "Start and end of the document")), remember=REM[2]),
        inword("In Word: record it", "<p>Use a new document with two or three lines.</p>", ["Click <strong>View &gt; Macros</strong> (the arrow) <strong>&gt; Record Macro</strong>. Name: <strong>Sign</strong>. Store macro in: <strong>All Documents (Normal.dotm)</strong>. Click <strong>OK</strong>.", "Press <kbd>Ctrl</kbd> + <kbd>End</kbd>, then <kbd>Enter</kbd>. Type your name.", "Click <strong>View &gt; Macros &gt; Stop Recording</strong>.", "Click <strong>View &gt; Macros &gt; View Macros</strong>. Choose <strong>Sign</strong> and click <strong>Run</strong>."], "your name two times at the end of the document."),
        real("Did you try it in Word? How does the pointer of the mouse look while you record?", ["It has a small cassette", "It is red", "It is a hand", "I did not try it, and I read the steps"], "The cassette tells you that the recorder is on. If you did not try it, that is fine."),
        predict("You forget to click Stop Recording and work for ten minutes. What is in the macro?", ["Everything that you did in ten minutes", "Only the first step", "Nothing", "Only the text"], "Delete the macro and record it again."),
        fill("Complete the sentences.", ["Start: [[Record]] Macro", "End: [[Stop]] Recording", "To select text, use the [[keys]]."], ["mouse", "Print"], "A macro name cannot have a space."),
        task("Find the mistake: the name comes at the top", "<p>Run the macro <strong>Sign</strong>. The name is at the start of the letter! Somebody forgot to go to the end.</p>" + ol("Click <strong>Undo</strong>, and delete the macro.", "Record it again with the same name: <strong>Ctrl + End</strong>, <strong>Enter</strong>, <strong>Lena Berg, Gannet Row Homes</strong>. Stop."), b5, "After you record it, the line is in the letter already. You do not need to run it.", [VC("The macro goes to the end first", "Sign", "Begin with Ctrl + End.", has=["EndKey Unit:=wdStory", "TypeText"]), VT("The macro works on another letter", "Sign", ["Dear Ms Reed", "Thank you."], [lines_("Dear Ms Reed", "Thank you.", "Lena Berg, Gannet Row Homes")]), LINES("Dear Mr Ng", "The lift works again.", "Lena Berg, Gannet Row Homes", label="The letter is right", fail="Click Undo until the letter is clean, and record again.")],
             VExp(b5).drop("Sign").record("Sign", SIGN, says=["Click Record Macro. Name: Sign. Click OK.", "Press Ctrl + End. Press Enter. Type Lena Berg, Gannet Row Homes."])),
        task("Your turn: a big title", ol("Record a macro with the name <strong>BigTitle</strong>.", "It goes to the start (<strong>Ctrl + Home</strong>), selects the first line (<strong>Shift + End</strong>), and makes it <strong>bold</strong> and size <strong>18</strong>.", "Stop the recorder."), b6, "Practice the steps once in your head. Then record.", [MC("There is a macro BigTitle", "BigTitle"), VC("The macro starts at the top", "BigTitle", "Begin with Ctrl + Home.", has=["HomeKey Unit:=wdStory", "wdExtend"]), VT("The macro works on another page", "BigTitle", ["Bins", "Put the bins out on Monday."], [looks_(["Bins"], b=True, s=18), looks_(["Put the bins"], b=False)]), C("looks", "The title is bold and has size 18", "Record it again.", words=["Rent day"], is_={"b": True, "s": 18})],
             VExp(b6).record("BigTitle", [HOME, SHEND, BOLD, SIZE(18)], says=["Click Record Macro. Name: BigTitle. Click OK.", "Press Ctrl + Home. Press Shift + End. Click Bold. Click Font Size > 18."]))))

    c2 = d11("Notice", "The gate closes at 23:00.", tools=R_, mfiles=[N_, D_, "company.dotm"])
    HL = [HOME, STYLE("Heading 1")]
    c5 = d11("Notice", "The gate closes at 23:00.", tools=R_, mfiles=[N_, D_, "company.dotm"], mods={D_: {"NewMacros": code("Sub Head()", *["  " + x for x in HL], "End Sub")}}, macs={"Head": {"in": D_, "key": "", "btn": False, "d": ""}})
    c6 = d11("Rules for the pool", "No glass near the pool.", tools=R_, mfiles=[N_, D_, "company.dotm"])
    out.append(lesson("name-shortcut-button-place", "A Name, a Shortcut, a Button and a Place", "Start your macro with a key, and keep it in the right file.",
        intro("Where is my macro?", "<p>Tom recorded a useful macro. The next day he opens another document, and the macro is not there. He stored it in <strong>one document</strong>. In the box Record Macro you decide four things: the name, the button or the keys, the place, and a description.</p>", [term("Store macro in"), term("Shortcut key")], "where-a-macro-lives", NAW),
        quiz("You need a macro in all your documents. Where do you store it?", ["In All Documents (Normal.dotm)", "In this document", "In the header", "In a .docx file"], "Word opens Normal.dotm every time it starts."),
        learn("Three starts for one macro", ol("Click <strong>Record Macro</strong>. Name: <strong>Head</strong>. Assign to: <strong>Keyboard</strong>. Shortcut: <strong>Ctrl+Alt+H</strong>. Store in: <strong>Normal.dotm</strong>. Click <strong>OK</strong>.", "Keys: <strong>Ctrl + Home</strong>. Styles: <strong>Heading 1</strong>. Click <strong>Stop Recording</strong>.", "Look at the row <strong>Your macros</strong>. Your macro is there. Click it, or press the keys."), doc=c2, cheat=cheat(("Button", "On the Quick Access Toolbar"), ("Keyboard", "A shortcut such as Ctrl + Alt + H"), ("Normal.dotm", "For all your documents"), ("Description", "A note: what does it do?")), remember=REM[3]),
        inword("In Word: give it a shortcut", "<p>You need the macro <strong>Sign</strong> from the last lesson, or any other macro.</p>", ["Click <strong>File &gt; Options &gt; Customise Ribbon</strong>. At the bottom, next to <strong>Keyboard shortcuts</strong>, click <strong>Customise</strong>.", "Categories: <strong>Macros</strong>. Choose your macro on the right.", "Click in <strong>Press new shortcut key</strong>. Press <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>S</kbd> or other free keys.", "Click <strong>Assign</strong>, then <strong>Close</strong>. Press the keys in your document."], "the macro runs when you press the keys."),
        real("Did you try it in Word? What does the box show under the shortcut before you click Assign?", ["If the keys are used already", "The code of the macro", "The name of your computer", "I did not try it, and I read the steps"], "Look for the words Currently assigned to. If you did not try it, that is fine."),
        predict("You give a macro the shortcut Ctrl + C. What happens to Copy?", ["Ctrl + C runs the macro, and does not copy any more", "Both work", "Word shows an error and closes", "Nothing"], "So choose Ctrl + Alt and a letter. Look if the keys are free."),
        fill("Which place is it?", ["All my documents: [[Normal]].dotm", "All documents of the company: the company [[template]]", "Only this one: this [[document]]"], ["header", "printer"], "A document with a macro must be saved as .docm."),
        task("Find the mistake: only in one document", "<p>The macro <strong>Head</strong> is stored in Document1.docm. Lena needs it in <strong>all</strong> her documents, with a shortcut.</p>" + ol("Delete the macro.", "Record it again: name <strong>Head</strong>, shortcut <strong>Ctrl+Alt+H</strong>, in <strong>Normal.dotm</strong>. Steps: <strong>Ctrl + Home</strong>, style <strong>Heading 1</strong>."), c5, "The place is in the list Store macro in.", [MC("Head is in Normal.dotm, with the shortcut", "Head", in_=N_, key="Ctrl+Alt+H"), VT("The macro works in another document", "Head", ["Pets", "One cat is allowed."], [{"type": "used9", "at": "Pets", "style": "Heading 1"}, {"type": "used9", "at": "One cat", "style": "Normal"}])],
             VExp(c5).drop("Head", D_).record("Head", HL, key="Ctrl+Alt+H", says=["Click Record Macro. Name: Head. Assign macro to: Keyboard. Shortcut: Ctrl+Alt+H. Store macro in: All Documents (Normal.dotm). Click OK.", "Press Ctrl + Home. Click Styles > Heading 1."])),
        task("Your turn: a button for the company", ol("Record the macro <strong>Footer1</strong>. It has a <strong>button</strong>, and it is stored in <strong>company.dotm</strong>. Description: <strong>Adds the address</strong>.", "Steps: Ctrl + End, Enter, type <strong>Gannet Row Homes, 3 Harbour Road</strong>.", "Stop. Then click the new button one time."), c6, "After recording, the line is there one time. After the button, two times.", [MC("Footer1 is in company.dotm and has a button", "Footer1", in_="company.dotm", btn=True, d="Adds the address"), RAN("Footer1"), VT("The macro works in another document", "Footer1", ["Pets"], [lines_("Pets", "Gannet Row Homes, 3 Harbour Road")])],
             VExp(c6).record("Footer1", [END, PARA, TYPE("Gannet Row Homes, 3 Harbour Road")], file="company.dotm", btn=True, d="Adds the address", says=["Click Record Macro. Name: Footer1. Assign macro to: Button. Store macro in: company.dotm. Description: Adds the address. Click OK.", "Press Ctrl + End. Press Enter. Type Gannet Row Homes, 3 Harbour Road."]).play("Footer1", "company.dotm", line="Click the button Footer1 in the row Your macros."))))

    V_ = ("macros", "vbe")
    READ = code("Sub M1()", "  " + HOME, "  " + SHEND, "  Selection.Font.Color = wdColorRed", "End Sub", "", "Sub M2()", "  " + HOME, "  " + STYLE("Heading 1"), "End Sub", "", "Sub M3()", "  Selection.WholeStory", "  Selection.TypeBackspace", "End Sub")
    e2 = d11("Notice", "The gate closes at 23:00.", tools=V_, mods={N_: {"NewMacros": READ}})
    e5 = d11("Important list", "Keys: 60", "Do not lose this text!", tools=V_, mods={N_: {"NewMacros": READ}})
    READ6 = code("Sub Alpha()", "  " + END, "  " + PARA, "  " + TYPE("Thank you"), "End Sub", "", "Sub Beta()", "  " + HOME, "  " + TYPE("Dear tenant"), "  " + PARA, "End Sub", "", "Sub Gamma()", "  " + HOME, "  " + SHEND, "  " + BOLD, "End Sub")
    e6 = d11("The water is off on Monday.", tools=V_, mods={N_: {"NewMacros": READ6}})
    out.append(lesson("read-the-code", "Read the Code That Word Wrote", "See your own clicks as words.",
        intro("What did the recorder write?", "<p>The recorder wrote a text in the language <strong>VBA</strong>. You do not need to write it. But you should be able to <strong>read</strong> it: then you know what a macro does before you run it.</p>" + pre("Sub BigTitle()", "  " + HOME, "  " + SHEND, "  Selection.Font.Size = 18", "End Sub") + "<p>Line 2 is <kbd>Ctrl</kbd> + <kbd>Home</kbd>. Line 3 is <kbd>Shift</kbd> + <kbd>End</kbd>. Line 4 is the font size.</p>", [term("Selection"), term("Module"), term("Comment")], "read-the-code", RCW),
        quiz("What does the line Selection.EndKey Unit:=wdStory do?", ["It goes to the end of the document", "It ends the macro", "It deletes a story", "It goes to the end of the line"], "In VBA, the word for the whole text is wdStory. The end of a line is wdLine."),
        learn("Three macros with bad names", ol("Click <strong>Visual Basic</strong>. Read the three macros M1, M2 and M3.", "One of them deletes everything! Which one?", "Click <strong>Close</strong>. Click <strong>View Macros</strong> and run <strong>M1</strong>, then <strong>M2</strong>."), doc=e2, cheat=cheat(("Sub ... End Sub", "The start and the end of a macro"), ("HomeKey, EndKey", "Go to the start or the end"), ("wdStory, wdLine", "The document, the line"), ("TypeText", "Type these words"), ("' text", "A comment, Word does not run it")), remember=REM[4]),
        quiz("A macro has two lines: Selection.HomeKey Unit:=wdStory and Selection.TypeText Text:=\"Hello\". What does it do?", ["It types Hello at the start of the document", "It types Hello at the end", "It deletes Hello", "It makes Hello bold"], "HomeKey with wdStory goes to the start."),
        fill("Complete the code.", ["The first line: [[Sub]] Sign()", "Go to the end: Selection.[[EndKey]] Unit:=wdStory", "Type words: Selection.[[TypeText]] Text:=\"Lena\""], ["Stop", "Font"], "The last line is always End Sub."),
        task("Find the mistake: a dangerous macro", "<p>One of the three macros deletes the whole text. Do <strong>not</strong> run it.</p>" + ol("Read the code in Visual Basic. Find the dangerous macro and <strong>delete</strong> it in View Macros.", "Run the macro that makes the first line <strong>red</strong>."), e5, "WholeStory selects everything. What comes in the next line?", [C("macro", "The dangerous macro is gone", "Click View Macros > Delete.", name="M3", gone=True), MC("The other macros are still there", "M2"), RAN("M1"), LINES("Important list", "Keys: 60", "Do not lose this text!", label="The text is still there", fail="Click Undo.")],
             VExp(e5).drop("M3").play("M1")),
        task("Your turn: find the right two", "<p>Alpha, Beta and Gamma: the names say nothing. The notice needs <strong>Dear tenant</strong> at the top and <strong>Thank you</strong> at the end. Nothing must be bold.</p><p>Read the code. Run only the two macros that you need.</p>", e6, "Look at the words between the quotation marks.", [LINES("Dear tenant", "The water is off on Monday.", "Thank you"), C("looks", "Nothing is bold", "One of the macros makes the first line bold. Click Undo.", words="*", is_={"b": False})],
             VExp(e6).play("Alpha").play("Beta"))))

    F2C = code("Sub Title()", "  ' The first line of a notice", "  " + HOME, "  " + SHEND, "  Selection.Font.Size = 14", "  Selection.Font.Color = wdColorRed", "End Sub")
    f2 = d11("Notice", "The gate closes at 23:00.", tools=V_, mods={N_: {"NewMacros": F2C}})
    F5C = code("Sub Thanks()", "  " + END, "  Selection.TypeParagraf", "  " + TYPE("Thank you"), "  Selecton.Font.Bold = True", "End Sub")
    f5 = d11("The lift works again.", tools=V_, mods={N_: {"NewMacros": F5C}})
    F5S = code("Sub Thanks()", "  " + END, "  " + PARA, "  " + TYPE("Thank you"), "End Sub")
    f6 = d11("Rent day", "The rent day is the first day of the month.", tools=V_, mods={N_: {"NewMacros": F2C}})
    F6S = code("Sub Title()", "  ' Title in the company look", "  " + HOME, "  " + SHEND, "  Selection.Font.Size = 24", "  Selection.Font.Color = wdColorDarkBlue", "  Selection.Font.Bold = True", "End Sub")
    out.append(lesson("edit-a-macro", "Edit a Macro", "Change one word in the code instead of recording again.",
        intro("14 is too small", "<p>The macro makes the title 14 points. Lena wants 24. Must she record it again? No. She opens the code, changes <strong>14</strong> to <strong>24</strong>, and it is done.</p>", [term("Visual Basic Editor")], "edit-a-macro", EDW),
        quiz("You want size 24. Which line do you change?", ["Selection.Font.Size = 14", "Selection.HomeKey Unit:=wdStory", "Sub Title()", "End Sub"], "Change only the number. Leave the dots and the = sign."),
        learn("Three small changes", ol("Click <strong>Visual Basic</strong>. Change <strong>14</strong> to <strong>24</strong>.", "Change <strong>wdColorRed</strong> to <strong>wdColorDarkBlue</strong>.", "Click <strong>Run (F5)</strong> and look at the page.", "Now delete a dot, for example in <strong>Selection.Font</strong>. Click <strong>Run</strong>. Read the error, and put the dot back."), doc=f2, cheat=cheat(("F5", "Run the macro with the cursor in it"), ("Compile", "Look for mistakes in the writing"), ("= True, = False", "On and off, for example Bold"), ("wdColorDarkBlue", "A colour name")), remember=REM[5]),
        inword("In Word: change your macro", "<p>You need the macro <strong>Sign</strong>.</p>", ["Click <strong>View &gt; Macros &gt; View Macros</strong>. Choose <strong>Sign</strong> and click <strong>Edit</strong>.", "Change the words between the quotation marks.", "Click in the macro and press <kbd>F5</kbd>.", "Close the window. Your document has the new words."], "the new words at the end of your document."),
        real("Did you try it in Word? What is the title of the code window?", ["Microsoft Visual Basic for Applications", "Microsoft Word Code", "Macro Recorder", "I did not try it, and I read the steps"], "It is a program inside Word. If you did not try it, that is fine."),
        predict("You write Selecton and not Selection. What does Word do?", ["It stops with an error at this line", "It repairs the word", "It skips the line", "It deletes the macro"], "The computer reads letter by letter."),
        fill("Complete the code.", ["Selection.Font.[[Size]] = 24", "Selection.Font.Bold = [[True]]", "Selection.Font.Color = [[wdColorRed]]"], ["Yes", "Big"], "Bold can be True or False."),
        task("Find the mistake: two typing mistakes", "<p>The macro <strong>Thanks</strong> stops with an error. It should go to the end, start a new paragraph and type <strong>Thank you</strong>.</p>" + ol("Run it and read the error. Repair the line.", "Run it again. The last line has a mistake too, and nobody needs it: delete this line.", "Run it until it works. (Use Undo if the text comes twice.)"), f5, "In English, paragraph ends with ph.", [VC("The code has no mistakes", "Thanks", compile=True, has=["TypeParagraph", "TypeText"], lacks=["Selecton"]), RAN("Thanks"), LINES("The lift works again.", "Thank you", fail="Click Undo until the page is clean, and run the macro one time.")],
             VExp(f5).write(F5S).play("Thanks", line="Click Run (F5).")),
        task("Your turn: the company look", "<p>Change the macro <strong>Title</strong>:</p>" + ol("Size <strong>24</strong>, colour <strong>wdColorDarkBlue</strong>.", "A new line: bold is <strong>True</strong>.", "The comment says: <strong>Title in the company look</strong>.", "Run it."), f6, "Write the new line like the others: Selection.Font.Bold = True", [VC("The code has the new settings", "Title", compile=True, has=["Font.Size = 24", "wdColorDarkBlue", "Font.Bold = True"], lacks=["wdColorRed"]), C("comment9", "The comment is new", "A comment starts with an apostrophe.", sub="Title", has="Title in the company look"), RAN("Title"), C("looks", "The title has the company look", "Click Run.", words=["Rent day"], is_={"b": True, "s": 24, "c": "darkblue"})],
             VExp(f6).write(F6S).play("Title", line="Click Run (F5)."))))

    MA, MB = code("Sub Sign()", "  " + END, "  " + PARA, "  " + TYPE("Lena Berg"), "End Sub"), code("Sub Title()", "  " + HOME, "  " + STYLE("Title"), "End Sub")
    G_ = ("macros", "macorg", "vbe")
    MF = [N_, D_, "company.dotm"]
    g2 = d11("Letter", tools=G_, mfiles=MF, mods={N_: {"NewMacros": MA}})
    g5 = d11("Letter", tools=G_, mfiles=MF, mods={N_: {"NewMacros": MA}, "company.dotm": {"NewMacros": MB}})
    g6 = d11("Letter", tools=G_, mfiles=MF, mods={D_: {"NewMacros": MA, "OldTests": code("Sub Test1()", "  " + TYPE("abc"), "End Sub")}})
    MODS = lambda label, **is_: C("modules", label, "Open the Organiser and look at both lists.", is_=is_)   # noqa: E731
    CP = lambda a, m, b: f"X.vbs.setCode(j,{json.dumps(b)},{json.dumps(m)},j.mods[{json.dumps(a)}][{json.dumps(m)}]);"   # noqa: E731
    RN = lambda f, a, b: f"{{const c=j.mods[{json.dumps(f)}][{json.dumps(a)}];X.vbs.setCode(j,{json.dumps(f)},{json.dumps(a)},null);X.vbs.setCode(j,{json.dumps(f)},{json.dumps(b)},c);}}"   # noqa: E731
    DL = lambda f, m: f"X.vbs.setCode(j,{json.dumps(f)},{json.dumps(m)},null);"   # noqa: E731
    out.append(lesson("copy-a-macro", "Copy a Macro to Another Document or Template", "Give your macro to the whole office.",
        intro("Everybody wants Lena\u2019s macro", "<p>The macro is in Lena\u2019s Normal.dotm, on her computer. For the others, it must be in the company template. The <strong>Organiser</strong> copies it. You know this box: in Section 4 it copied styles.</p>", [term("Organiser (macros)")], "copy-a-macro", COW),
        quiz("What does the Organiser copy?", ["A module with all its macros", "One line of code", "Only the name", "The document"], "If the module has five macros, all five come."),
        learn("From Normal to company", ol("Click <strong>Organiser</strong>. In: <strong>Normal.dotm</strong>. To: <strong>company.dotm</strong>.", "Choose <strong>NewMacros</strong> on the first list. Click <strong>Rename</strong>: <strong>LetterMacros</strong>.", "Open the Organiser again. Choose <strong>LetterMacros</strong> and click <strong>Copy -&gt;</strong>.", "Click <strong>View Macros</strong>. How many times is Sign there?"), doc=g2, cheat=cheat(("Copy", "The module is in both files"), ("Rename", "A better name for the module"), ("Delete", "The module goes, with all its macros")), remember=REM[6]),
        inword("In Word: copy a module", "<p>You need the macro <strong>Sign</strong> in Normal.dotm. Open a new document and save it as <strong>Test.docm</strong> (Word Macro-Enabled Document).</p>", ["Click <strong>View &gt; Macros &gt; View Macros &gt; Organiser</strong>.", "On one side you see Test.docm, on the other side Normal.dotm. Choose <strong>NewMacros</strong> under Normal.dotm.", "Click <strong>Copy</strong>, then <strong>Close</strong>.", "Save the document. When you do not need it any more, delete the file Test.docm."], "NewMacros in both lists."),
        real("Did you try it in Word? On which tab of the Organiser are the macros?", ["Macro Project Items", "Styles", "AutoText", "I did not try it, and I read the steps"], "The other tab is for styles. If you did not try it, that is fine."),
        predict("Both files have a module with the name NewMacros. You click Copy. What happens?", ["Word says no: the name is there already", "Word joins both modules", "The old one is deleted", "Word makes NewMacros2"], "Rename one of them first."),
        fill("Complete the sentences.", ["A page with macros is a [[module]].", "Every first module has the name [[NewMacros]].", "Before you copy it, [[rename]] it."], ["print", "style"], "A clear name helps the others, too."),
        task("Find the mistake: the same name", "<p>Tom cannot copy <strong>NewMacros</strong> from Normal.dotm to company.dotm, because company.dotm has a module with this name already. Both must stay.</p>" + ol("Rename the module in <strong>Normal.dotm</strong> to <strong>LetterMacros</strong>.", "Copy it to <strong>company.dotm</strong>."), g5, "Choose the module in the first list before you click Rename.", [MODS("company.dotm has both modules", **{"company.dotm": ["LetterMacros", "NewMacros"], N_: ["LetterMacros"]}), C("macro", "The macro Title is still there", "Reset the page. Do not delete it.", name="Title")],
             VExp(g5).js(RN(N_, "NewMacros", "LetterMacros"), "Click Organiser. In: Normal.dotm. Choose NewMacros. Click Rename. New name: LetterMacros. Click OK.").js(CP(N_, "LetterMacros", "company.dotm"), "Click Organiser. In: Normal.dotm. To: company.dotm. Choose LetterMacros. Click Copy ->. Click Close.")),
        task("Your turn: clean and copy", "<p>Document1.docm has two modules.</p>" + ol("Delete the module <strong>OldTests</strong>.", "Rename <strong>NewMacros</strong> to <strong>Letters</strong>.", "Copy <strong>Letters</strong> to <strong>Normal.dotm</strong>."), g6, "In: Document1.docm. To: Normal.dotm.", [MODS("The modules are in the right files", **{D_: ["Letters"], N_: ["Letters"]})],
             VExp(g6).js(DL(D_, "OldTests"), "Click Organiser. In: Document1.docm. Choose OldTests. Click Delete.").js(RN(D_, "NewMacros", "Letters"), "Choose NewMacros. Click Rename: Letters. Click OK.").js(CP(D_, "Letters", N_), "Click Organiser. In: Document1.docm. To: Normal.dotm. Choose Letters. Click Copy ->. Click Close."))))

    H2C = code("Sub Info()", "  Dim d As Document", "  Set d = ActiveDocument", "  MsgBox d.Paragraphs.Count", "End Sub")
    h2 = d11("House rules", "Quiet hours start at 22:00.", "Lock the door.", tools=V_, mods={N_: {"NewMacros": H2C}})
    H5C = code("Sub SecondBold()", "  Dim d As Document", "  Set d = ActiveDocument", "  d.Paragraphs(1).Range.Font.Bold = True", "End Sub")
    h5 = d11("House rules", "Quiet hours start at 22:00.", "Lock the door.", tools=V_, mods={N_: {"NewMacros": H5C}})
    h6 = d11("Agreement", "The rent is \u00a3450.", "The deposit is \u00a3500.", tools=V_, mods={N_: {"NewMacros": code("Sub Finish()", "  Dim d As Document", "  Set d = ActiveDocument", "", "End Sub")}})
    H6S = code("Sub Finish()", "  Dim d As Document", "  Set d = ActiveDocument", '  d.Paragraphs(1).Style = "Title"', '  d.Content.InsertAfter " Thank you."', "  MsgBox d.Paragraphs.Count", "End Sub")
    out.append(lesson("beyond-recording", "Beyond Recording: Documents, Paragraphs, Ranges *", "Write code that does not need the cursor.",
        intro("The recorder has only one finger", BEYOND + "<p>A recorded macro works like you: it moves the cursor and selects. Code can do more. It can say: take paragraph 2 and make it bold. The cursor stays where it is.</p>" + pre("Sub SecondBold()", "  Dim d As Document", "  Set d = ActiveDocument", "  d.Paragraphs(2).Range.Font.Bold = True", "End Sub") + "<p><strong>Dim</strong> gives a name to a box in the memory. <strong>Set</strong> puts the document into it. Now <strong>d</strong> is a short name for the document.</p>", [term("ActiveDocument"), term("Range")], "document-objects", OBW),
        quiz("What is d.Paragraphs(3)?", ["The third paragraph of the document", "Three paragraphs", "Page 3", "The number 3"], "Word counts from 1, from the top."),
        learn("Ask the document", ol("Click <strong>Visual Basic</strong> and then <strong>Run</strong>. The message says how many paragraphs there are.", "Change <strong>Paragraphs</strong> to <strong>Words</strong>. Run it again.", "Add a line before MsgBox: <strong>d.Paragraphs(2).Range.Font.Bold = True</strong>. Run it."), doc=h2, cheat=cheat(("Dim d As Document", "A box with the name d"), ("Set d = ActiveDocument", "Put the open document into it"), ("Paragraphs(2).Range", "The second paragraph"), ("Paragraphs.Count", "How many?"), ("InsertAfter \"text\"", "Add words at the end"), ("MsgBox", "Show a message")), remember=REM[7]),
        predict("A document has 3 paragraphs. The code says d.Paragraphs(5).Range.Font.Bold = True. What happens?", ["An error: there is no paragraph 5", "Paragraph 3 is bold", "Word adds two paragraphs", "Nothing"], "The message is: The requested member of the collection does not exist."),
        fill("Complete the code.", ["Set d = [[ActiveDocument]]", "d.[[Paragraphs]](1).Style = \"Title\"", "MsgBox d.Paragraphs.[[Count]]"], ["Printer", "Selection"], "The dot goes from the big thing to the small one."),
        task("Find the mistake: the wrong paragraph", "<p>The macro <strong>SecondBold</strong> should make the <strong>second</strong> paragraph bold. It makes the first one bold.</p>" + ol("Change one number.", "Run it. Only the second paragraph must be bold."), h5, "If you ran the wrong version before, click Undo first.", [VC("The code takes paragraph 2", "SecondBold", compile=True, has=["Paragraphs(2)"], lacks=["Paragraphs(1)"]), RAN("SecondBold"), C("looks", "The second paragraph is bold", "Click Run.", words=["Quiet hours start"], is_={"b": True}), C("looks", "The first paragraph is not bold", "Click Undo, and run the new version.", words=["House rules"], is_={"b": False})],
             VExp(h5).write(H5C.replace("(1)", "(2)")).play("SecondBold", line="Click Run (F5).")),
        task("Your turn: three lines of code", "<p>The macro <strong>Finish</strong> has an empty line. Write three lines there:</p>" + ol("Paragraph 1 gets the style <strong>Title</strong>.", "At the end of the document, add <strong>&nbsp;Thank you.</strong> (with a space before it). Use <strong>d.Content.InsertAfter</strong>.", "A message shows the number of paragraphs.") + "<p>Then run it.</p>", h6, "Look at the box Cheat sheet: every line is there.", [VC("The code has no mistakes", "Finish", compile=True, has=["Paragraphs(1).Style", "InsertAfter", "Paragraphs.Count"]), RAN("Finish"), SAID9("3"), LINES("Agreement", "The rent is \u00a3450.", "The deposit is \u00a3500. Thank you.", fail="Click Undo, and run it one time."), VT("It works in another document", "Finish", ["Pets", "One cat."], [lines_("Pets", "One cat. Thank you."), {"type": "used9", "at": "Pets", "style": "Title"}], said=["2"])],
             VExp(h6).write(H6S).play("Finish", line="Click Run (F5)."))))

    LP = ["Pets", "One cat or one small dog is allowed in each flat.", "Rent", "The rent day is the first day of the month.", "Keys", "You get two keys. A new key costs \u00a315."]
    LOOP = lambda n, cond, *do: code(f"Sub {n}()", "  Dim d As Document", "  Dim p As Paragraph", "  Set d = ActiveDocument", "  For Each p In d.Paragraphs", f"    If {cond} Then", *["      " + x for x in do], "    End If", "  Next p", "End Sub")   # noqa: E731
    K2C = LOOP("ShortBold", "Len(p.Range.Text) < 20", "p.Range.Font.Bold = True")
    i2 = d11(*LP, tools=V_, mods={N_: {"NewMacros": K2C}})
    K5C = K2C.replace("ShortBold", "Heads").replace("< 20", "> 20").replace("p.Range.Font.Bold = True", 'p.Style = "Heading 1"').replace("  Next p\n", "")
    K5S = LOOP("Heads", "Len(p.Range.Text) < 20", 'p.Style = "Heading 1"')
    i5 = d11(*LP, tools=V_, mods={N_: {"NewMacros": K5C}})
    MONEY = ["The rent is \u00a3450.", "The flat has two rooms.", "The deposit is \u00a3500.", "One cat is allowed.", "A new key costs \u00a315."]
    i6 = d11(*MONEY, tools=V_, mods={N_: {"NewMacros": LOOP("Money", "False", "")}})
    K6S = LOOP("Money", 'InStr(p.Range.Text, "\u00a3") > 0', "p.Range.Font.Bold = True", "n = n + 1").replace("  Dim p As Paragraph\n", "  Dim p As Paragraph\n  Dim n As Long\n").replace("  Next p\n", "  Next p\n  MsgBox n\n")
    i6["jobs"]["mods"][N_]["NewMacros"] = code("Sub Money()", "  Dim d As Document", "  Dim p As Paragraph", "  Dim n As Long", "  Set d = ActiveDocument", "  For Each p In d.Paragraphs", "    ' Write the If block here", "  Next p", "  MsgBox n", "End Sub")
    out.append(lesson("for-each-and-if", "Repeat and Decide: For Each and If *", "Let the code go through 500 paragraphs and choose.",
        intro("500 paragraphs, 60 headings", BEYOND + "<p>Somebody typed a book without styles. All short lines are headings. You could click 60 times. Or you say: take every paragraph. <strong>If</strong> it is short, make it bold.</p>" + pre("For Each p In d.Paragraphs", "  If Len(p.Range.Text) < 20 Then", "    p.Range.Font.Bold = True", "  End If", "Next p") + "<p><strong>Len</strong> counts the letters. The paragraph mark at the end is one letter too.</p>", [term("For Each"), term("If")], "for-each-and-if", LOW),
        quiz("The document has 500 paragraphs. How many times does the code between For Each and Next run?", ["500 times", "One time", "20 times", "Two times"], "Each time, p is the next paragraph."),
        learn("Change the question", ol("Click <strong>Visual Basic</strong> and <strong>Run</strong>. Which lines are bold?", "Click <strong>Undo</strong>. Change <strong>&lt; 20</strong> to <strong>&gt; 20</strong>. Run it again. What is different?", "Change it back. Replace the line with Bold by <strong>p.Style = \"Heading 1\"</strong>. Run it."), doc=i2, cheat=cheat(("For Each p In d.Paragraphs", "Take every paragraph"), ("Next p", "Go to the next one"), ("If ... Then", "Only when this is true"), ("End If", "The end of the If block"), ("Len(text)", "How many letters"), ("InStr(text, \"\u00a3\") > 0", "Is this sign in the text?")), remember=REM[8]),
        predict("The code has For Each, but no Next. What does Word do when you click Run?", ["It shows an error and does nothing", "It runs one time", "It runs for ever", "It adds Next"], "The message is: For without Next."),
        fill("Complete the code.", ["[[For]] Each p In d.Paragraphs", "[[If]] Len(p.Range.Text) < 20 Then", "[[End]] If"], ["Stop", "Set"], "Move the lines inside to the right. Then you see what belongs together."),
        task("Find the mistake: the wrong lines are headings", "<p>The macro <strong>Heads</strong> should give the style Heading 1 to the <strong>short</strong> lines (fewer than 20 letters).</p>" + ol("One line is missing at the end of the loop. Write it.", "The question is the wrong way round. Correct it.", "Run it."), i5, "The error message tells you what is missing. Then look at the sign > or <.", [VC("The code has no mistakes", "Heads", compile=True, has=["Next", "< 20"]), RAN("Heads"), C("used9", "Pets is a heading", "Click Undo, and run the new version.", at="Pets", style="Heading 1"), C("used9", "The long lines are normal", "Click Undo, and run the new version.", at="One cat", style="Normal"), VT("It works on another page", "Heads", ["Bins", "Put the bins out on Monday morning.", "Lift"], [{"type": "used9", "at": "Bins", "style": "Heading 1"}, {"type": "used9", "at": "Lift", "style": "Heading 1"}, {"type": "used9", "at": "Put the", "style": "Normal"}])],
             VExp(i5).write(K5S).play("Heads", line="Click Run (F5).")),
        task("Your turn: find the money", "<p>In an agreement, every sentence with a price must be bold. Write the <strong>If</strong> block:</p>" + ol("The question: is the sign <strong>\u00a3</strong> in the text of the paragraph? <strong>InStr(p.Range.Text, \"\u00a3\") &gt; 0</strong>", "Then the paragraph is bold, and the counter goes up: <strong>n = n + 1</strong>.", "Do not forget <strong>End If</strong>. Run the macro. The message says how many there are."), i6, "Four lines: If, bold, counter, End If.", [VC("The code has no mistakes", "Money", compile=True, has=["If", "InStr", "End If", "n = n + 1"]), RAN("Money"), SAID9("3"), C("looks", "The sentences with a price are bold", "Click Undo, and run it again.", words=["The rent is", "The deposit is", "A new key"], is_={"b": True}), C("looks", "The others are not bold", "Click Undo, and look at the question.", words=["The flat has", "One cat is"], is_={"b": False}), VT("It works on another page", "Money", ["A lamp costs \u00a38.", "It is new."], [looks_(["A lamp costs"], b=True), looks_(["It is new"], b=False)], said=["1"])],
             VExp(i6).write(K6S).play("Money", line="Click Run (F5)."))))

    PL = ["Spring list", "Fern, 9 cm pot, \u00a34.50", "", "Ivy, 9 cm pot, sold out", "", "Moss rose, 12 cm pot, \u00a37.00", "Old apple tree, sold out", "", "Come and see us!"]
    BASEC = code("Sub ListLook()", "  " + HOME, "  " + SHEND, "  Selection.Font.Size = 14", "  Selection.Font.Color = wdColorGren", "End Sub", "", "Sub SoldOut()", "  Dim d As Document", "  Dim p As Paragraph", "  Set d = ActiveDocument", "  For Each p In d.Paragraphs", "    If InStr(p.Range.Text, \"sold\") > 0 Then", "      ' Write your line here", "    End If", "  Next p", "End Sub")
    k = d11(*PL, tools=("macros", "recorder", "vbe"), mods={N_: {"NewMacros": code("Option Explicit", "") + BASEC}}, save=sv("Plants"))
    FIN = code("Option Explicit", "") + BASEC.replace("Size = 14", "Size = 20").replace("wdColorGren", "wdColorGreen").replace("' Write your line here", "p.Range.Font.Color = wdColorRed")
    BYE = [END, PARA, TYPE("Fern Hollow, open every day")]
    sol = VExp(k).write(FIN, line="Click Visual Basic. Correct wdColorGren to wdColorGreen, change 14 to 20, and write the line in SoldOut. The code is now:").play("ListLook", line="Click in the macro ListLook. Click Run (F5).").play("SoldOut", line="Click in the macro SoldOut. Click Run (F5). Click Close.") \
        .js('for(let i=p.length-1;i>=0;i--)if(!p[i].t)p.splice(i,1);', "Click in each empty line and press Backspace.").record("Bye", BYE, key="Ctrl+Alt+B", says=["Click Record Macro. Name: Bye. Assign macro to: Keyboard. Shortcut: Ctrl+Alt+B. Click OK.", "Press Ctrl + End. Press Enter. Type Fern Hollow, open every day."]).save("SPRING LIST", folder="Shared")
    out.append(lesson("section-11-quiz-and-project", "Quiz and Project: Fern Hollow Plant Nursery", "Six quick questions, then you finish the macros of a plant shop.",
        quiz("A stranger sends a .docm file and asks you to enable the macros. What do you do?", ["I do not enable them", "I enable them quickly", "I turn off the warning for all files", "I print the file"], "If you do not know the person, leave the macros off."),
        true_false("While you record, you can select text with the mouse.", False, "Use the keys: Shift + End, Ctrl + A and so on."),
        quiz("Where do you store a macro for all your documents?", ["In Normal.dotm", "In the first document", "In the printer", "In a .docx file"], "In the box Record Macro, it is called All Documents."),
        true_false("The Organiser can copy one single macro out of a module.", False, "It copies the whole module."),
        quiz("What does For Each p In d.Paragraphs do?", ["It takes every paragraph, one after the other", "It deletes all paragraphs", "It counts the pages", "It takes only the first paragraph"], "The lines up to Next run for every paragraph."),
        quiz("Which line makes the selected text bold?", ["Selection.Font.Bold = True", "Selection.Bold.Font = Yes", "Bold.Selection", "Font = Bold"], "From the big thing to the small one, with dots."),
        {**task("Project: a list for a plant nursery", "<p><strong>15 marks.</strong> Fern Hollow makes a new plant list every week. The macros are almost ready.</p>" + ol("<strong>ListLook</strong> stops with an error: a colour name has a typing mistake. Repair it. Change the size from 14 to <strong>20</strong>. (3)", "<strong>SoldOut</strong> finds the lines with \u201csold\u201d. Write the line that makes the paragraph <strong>red</strong> (wdColorRed). (3)", "Run both macros. (2)", "Delete the three empty lines in the list. (1)", "Record the macro <strong>Bye</strong>, shortcut <strong>Ctrl+Alt+B</strong>, in <strong>Normal.dotm</strong>: Ctrl + End, Enter, type <strong>Fern Hollow, open every day</strong>. (4)", "Save as <strong>SPRING LIST</strong> in <strong>Shared</strong>. (2)"),
             k, "For the red line, use p.Range.Font.Color.", [VC("ListLook has no mistakes and the size 20", "ListLook", compile=True, has=["Font.Size = 20", "wdColorGreen"]), VC("SoldOut makes the paragraph red", "SoldOut", has=["p.Range.Font.Color = wdColorRed"]), VT("SoldOut works on another list", "SoldOut", ["Rose, \u00a35", "Lily, sold out"], [looks_(["Lily"], c="red"), looks_(["Rose"], c="auto")]), RAN("ListLook"), RAN("SoldOut"), MC("Bye has the shortcut and is in Normal.dotm", "Bye", in_=N_, key="Ctrl+Alt+B"), VT("Bye works on another list", "Bye", ["Rose"], [lines_("Rose", "Fern Hollow, open every day")]),
             LINES("Spring list", "Fern, 9 cm pot, \u00a34.50", "Ivy, 9 cm pot, sold out", "Moss rose, 12 cm pot, \u00a37.00", "Old apple tree, sold out", "Come and see us!", "Fern Hollow, open every day", label="The list is right, without empty lines", fail="Look at the last lines."), C("looks", "The sold plants are red", "Run SoldOut.", words=["Ivy", "Old apple"], is_={"c": "red"}), SAVED("SPRING LIST", folder="Shared")], sol)},
        learn("What you can do now", "<p>You record macros, read and change their code, and you know when a macro is safe.</p><p>Next: the last section. Two practice exams, one big work project, and your certificate.</p>", word=tip("a macro", "First do the steps once without the recorder. Then record them in one go. If you make a mistake, do not repair it while you record: stop, delete the macro, and start again."))))
    return out


def notes():
    a = d11("Letter", tools=("trust",), files=[["free-gift.docm", "From an address that you do not know."]])
    b = d11("Dear Ms Ito", tools=("macros", "recorder"))
    c = d11("Notice", "Text", tools=("macros", "recorder"))
    M = {N_: {"NewMacros": code("Sub Red()", "  " + HOME, "  " + SHEND, "  Selection.Font.Color = wdColorRed", "End Sub")}}
    e = d11("Notice", "The gate closes at 23:00.", tools=("macros", "vbe"), mods=M)
    g = d11("Letter", tools=("macros", "macorg"), mods={N_: {"Letters": M[N_]["NewMacros"]}}, mfiles=[N_, "company.dotm"])
    h = d11("House rules", "Lock the door.", tools=("macros", "vbe"), mods={N_: {"NewMacros": code("Sub LastBold()", "  Dim d As Document", "  Set d = ActiveDocument", "  d.Paragraphs(2).Range.Font.Bold = True", "End Sub")}})
    i = d11("Pets", "One cat or one small dog is allowed.", "Rent", tools=("macros", "vbe"), mods={N_: {"NewMacros": code("Sub ShortBold()", "  Dim p As Paragraph", "  For Each p In _", "    ActiveDocument.Paragraphs", "    If Len(p.Range.Text) < 20 Then", "      p.Range.Font.Bold = True", "    End If", "  Next p", "End Sub")}})
    return [
        note("what-a-macro-is", "Macros and safety", "<p>A macro can do everything that you can do.</p>", [term("Macro"), term("VBA"), term("Enable Content")], ["Who sent it?", "Why does it need a macro?", "Did I expect it?"], MAW, ["what-a-macro-is"], ("A gift", "<p>Decide what to do with the file.</p>", a, ["You do not know the sender."]), [("Enable Content without thinking", "The macro can delete or steal files.", "Leave it off")], ("Decide", "<p>Do the example.</p>", a, Exp(a).set("Open the files > Do not enable the macros > OK.", trust={"free-gift.docm": "no"})), REM[1]),
        note("record-your-first-macro", "Record a macro", "<p>Plan, record, do, stop.</p>", [term("Record Macro"), term("Stop Recording")], ["Click <strong>View &gt; Macros &gt; Record Macro</strong>.", "Do the steps with the keys.", "Click <strong>Stop Recording</strong>."], RMW, ["record-a-macro"], ("Sign a letter", "<p>Record <strong>Sign</strong>: Ctrl + End, Enter, Lena Berg.</p>", b, ["Then run it in another letter."]), [("Starting where the cursor is", "The text comes in the wrong place.", "Begin with Ctrl + Home or Ctrl + End")], ("Record it", "<p>Do the example.</p>", b, VExp(b).record("Sign", [END, PARA, TYPE("Lena Berg")], says=["Record Macro > Sign > OK. Ctrl + End. Enter. Type Lena Berg."])), REM[2]),
        note("name-shortcut-button-place", "Name, start, place", "<p>A good name, a key or a button, and the right file.</p>", [term("Store macro in"), term("Shortcut key")], ["Name: no spaces.", "Keyboard: Ctrl + Alt + a letter.", "Store in: Normal.dotm for all documents."], NAW, ["where-a-macro-lives"], ("Head", "<p>Record <strong>Head</strong> with Ctrl+Alt+H: Ctrl + Home, Heading 1.</p>", c, ["The keys start it."]), [("Ctrl + C as a shortcut", "Copy does not work any more.", "Take free keys")], ("Record it", "<p>Do the example.</p>", c, VExp(c).record("Head", [HOME, STYLE("Heading 1")], key="Ctrl+Alt+H", says=["Record Macro > Head > Keyboard > Ctrl+Alt+H > OK. Ctrl + Home. Styles > Heading 1."])), REM[3]),
        note("read-the-code", "Read the code", "<p>Every line is one step.</p>" + pre("Selection.HomeKey Unit:=wdStory", "Selection.Font.Bold = True"), [term("Selection"), term("Module"), term("Comment")], ["Click <strong>View Macros &gt; Edit</strong>.", "Read it line by line."], RCW, ["read-the-code"], ("Red", "<p>Read the macro <strong>Red</strong>. Then run it.</p>", e, ["It makes the first line red."]), [("Running code that you did not read", "It can delete the text.", "Read first")], ("Run it", "<p>Do the example.</p>", e, VExp(e).play("Red")), REM[4]),
        note("edit-a-macro", "Edit a macro", "<p>Change a word or a number in the code.</p>", [term("Visual Basic Editor")], ["Click <strong>Visual Basic</strong>.", "Change the code.", "Press <kbd>F5</kbd>."], EDW, ["edit-a-macro"], ("Dark blue", "<p>Change the colour to <strong>wdColorDarkBlue</strong>. Run it.</p>", e, ["Only one word is new."]), [("A missing dot", "Word stops at this line.", "Compare letter by letter")], ("Change it", "<p>Do the example.</p>", e, VExp(e).write(M[N_]["NewMacros"].replace("wdColorRed", "wdColorDarkBlue")).play("Red", line="Click Run (F5).")), REM[5]),
        note("copy-a-macro", "Copy a macro", "<p>The Organiser copies modules.</p>", [term("Organiser (macros)")], ["Click <strong>View Macros &gt; Organiser</strong>.", "Choose the module.", "Click <strong>Copy</strong>."], COW, ["copy-a-macro"], ("To the company", "<p>Copy <strong>Letters</strong> to company.dotm.</p>", g, ["It is in both files now."]), [("Two modules with the same name", "Word does not copy.", "Rename one first")], ("Copy it", "<p>Do the example.</p>", g, VExp(g).js("X.vbs.setCode(j,'company.dotm','Letters',j.mods['Normal.dotm'].Letters);", "Organiser > Letters > Copy > Close.")), REM[6]),
        note("beyond-recording", "Objects *", "<p>ActiveDocument, Paragraphs, Range.</p>", [term("ActiveDocument"), term("Range")], ["Put the document into <strong>d</strong>.", "Take a paragraph: <strong>d.Paragraphs(2)</strong>.", "Change its range."], OBW, ["document-objects"], ("The second line", "<p>Run <strong>LastBold</strong>.</p>", h, ["The cursor does not move."]), [("Paragraph 5 of 3", "Word stops with an error.", "Ask for Count first")], ("Run it", "<p>Do the example.</p>", h, VExp(h).play("LastBold")), REM[7]),
        note("for-each-and-if", "For Each and If *", "<p>Every paragraph, one question.</p>", [term("For Each"), term("If")], ["<strong>For Each</strong> takes every paragraph.", "<strong>If</strong> asks a question.", "<strong>End If</strong> and <strong>Next</strong> close the blocks."], LOW, ["for-each-and-if"], ("Short lines", "<p>Run <strong>ShortBold</strong>.</p>", i, ["Pets and Rent are bold."]), [("No Next", "Word does not start.", "Every For Each needs a Next")], ("Run it", "<p>Do the example.</p>", i, VExp(i).play("ShortBold")), REM[8]),
    ]


if __name__ == "__main__":
    write_section(11, lessons())
    write_notes(11, "Section 11 Notes: Macros and VBA", "Notes for Word Expert Section 11: safe macros, the recorder, shortcuts and places, reading and editing code, the Organiser, ranges, For Each and If, with practice tasks.", notes())
