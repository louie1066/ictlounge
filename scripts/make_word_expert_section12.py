"""Builds content/word-expert/section-12.json and notes-12.json (Word Expert, Section 12 Practice Exams and Certificate). Run: python3 scripts/make_word_expert_section12.py
Checked on 26 Dec 2026: Microsoft (MO-111: 50 minutes, four parts with 20-25, 20-25, 20-25 and 25-30 %; Office exams are scored from 1 to 1,000 and the pass score depends on the exam). The words of the cards are the ones of Excel Expert and Access Expert.
All data and tasks are original (Nightjar Community Radio, Quayside Bike Repairs: both made up). A task never names the tool, because the real exam does not. Engine: js/excel-exam.js (timer, task list, marks).
Each task has its own small document. The five parts of the work project are one document: each part starts with the finished page of the part before."""
from word_expert_lib import *
import make_word_expert_section2 as S2
import make_word_expert_section4 as S4
import make_word_expert_section5 as S5
import make_word_expert_section6 as S6
import make_word_expert_section7 as S7
import make_word_expert_section8 as S8
import make_word_expert_section9 as S9
import make_word_expert_section10 as S10
import make_word_expert_section11 as S11

T = {
    "Performance-based exam": "You do real jobs in Word. You do not only choose answers.",
    "Project": "A document with a short story and some tasks.",
    "Task": "One job inside a project.",
    "Exam area": "A group of skills. Each area is a part of the whole exam.",
    "Mark for review": "A flag on a task that you want to look at again.",
    "Restart project": "Puts the project back to the start. All your work in that project is lost.",
    "Scaled score": "A score from 1 to 1,000. It is not the same as a percentage.",
    "Practice exam": "A test for learning. It shows what to study next.",
}
REM = {
    1: ["Read the whole task first. Look for the place, the name and the exact text.", "The task says what you need, not which tool to use. Choose the tool yourself.", "If a task takes more than two minutes, leave it and come back."],
    2: ["Do not look for the answer. Use the exam to find your weak areas."],
    3: ["Do Exam B on another day, with the timer on."],
    4: ["A long document has an order: clean, style, number, sources, and the lists at the end."],
    5: ["Our certificate shows that you finished this course. It is not a Microsoft certificate."],
}
term = cards(T)
AREAS = [{"id": "options", "name": "Document options and settings"}, {"id": "editing", "name": "Editing and formatting"}, {"id": "elements", "name": "Custom document elements"}, {"id": "features", "name": "Advanced Word features"}]
STUDY = {x["id"]: x["title"].rstrip(" *") for n in range(1, 12) for x in json.loads((WC / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]}
EXW = {"path": "Exam > Mark for Review", "note": "The screen of the real exam can look a little different. At the start, you can try the buttons before the time begins."}


def exam(i, title, summary, projects, tasks, start, result):
    steps, seen = [], {}
    for p_, area, study, name, html, d, checks, sol in tasks:
        seen[p_] = seen.get(p_, 0) + 1
        steps.append({**task(f"Project {p_}, task {seen[p_]}: {name}", html, d, f"Look at the lesson {STUDY[study]} again.", checks, sol), "exam": {"project": p_, "task": seen[p_], "area": area, "study": study, "study_title": STUDY[study]}})
    assert len(steps) == 20 and set(seen.values()) == {4}
    n = {a["id"]: sum(t[1] == a["id"] for t in tasks) for a in AREAS}
    assert n == {"options": 5, "editing": 5, "elements": 4, "features": 6}, n
    return {"id": i, "title": title, "summary": summary, "exam": {"minutes": 50, "goal": 14, "areas": AREAS, "projects": projects}, "steps": [start, *steps, result]}


def P(t):
    return f"<p>{t}</p>"


def b(*w):
    return " and ".join(f"<strong>{x}</strong>" for x in w)


S = S4.S
CP = lambda a, m, z: f"X.vbs.setCode(j,{json.dumps(z)},{json.dumps(m)},j.mods[{json.dumps(a)}][{json.dumps(m)}]);"   # noqa: E731
REPT = lambda a, z, t: f"go(X.repeat(p,at({json.dumps(a)}),at({json.dumps(z)})));j.rep={{t:{json.dumps(t)}}};"   # noqa: E731
FILLI = lambda n, t, v: f"go(X.fillItem(p,{n},{json.dumps(t)},{json.dumps(v)}));"   # noqa: E731
FN, th = S5.FN, S5.th


# ---------- Practice Exam A: Nightjar Community Radio ----------
def tasks_a():
    G = ["! Nightjar Community Radio", "We are on air every night from 20:00."]
    q1 = text_doc(*G, tools=("qat",))
    q2 = text_doc(*G, tools=("normfont",))
    e2 = Exp(q2).set("Click Font box. Choose Verdana and 12. Click Set As Default.", norm={"l": "f:verdana s:12", "to": "all"})
    e2.say("Choose All documents based on the Normal template? and click OK.", "Click New blank document.")
    e2.jobs["fresh"] = True
    e2.d["paras"], e2.d["styles"] = [""], {"normal": {"l": "f:verdana s:12", "f": ""}}
    e2.js('p[0].t="Night news";p[0].m=[[10,"f:verdana s:12"]];', "Type: Night news")
    q3 = text_doc("! At the door", "Please ring the bell.", "Por favor, toque el timbre.", "The studio is on the top floor.", tools=("proof",), words={"es": "por favor toque el timbre"})
    q4 = text_doc("! Phone list", "Zoe Hart: 555 0711", "Studio: 555 0700", tools=("encrypt",))
    docs = S2.files(studio_rules_old=(["! Studio rules", "No drinks near the desk.", "Close the door when the red light is on.", "Two guests can sit in the studio."], "Zoe"), studio_rules_new=(["! Studio rules", "No food or drinks near the desk.", "Close the door when the red light is on.", "Three guests can sit in the studio."], "Milo"))
    q5 = S2.d2(S2.EMPTY, tools=("compare", *S2.REV), docs=docs)
    songs = ["20:00\tNews", "", "20:10\tLocal bands", "", "", "21:00\tQuiz night", "", "22:00\tQuiet songs"]
    q6 = text_doc(*songs, tools=("findx",), page=None)
    times = ["News: 9.30", "Farm report: 11.05", "Children: 16.45", "The tickets are at desk 2."]
    q7 = text_doc(*times, tools=("findx",), page=None)
    q8 = text_doc("Our band plays Paper Boats and Slow Train.", "The guest sings Cold Tea.", tools=("findx",), page=None, js='lk("Our band","Paper Boats",{u:true});lk("Our band","Slow Train",{u:true});lk("The guest","Cold Tea",{u:true});')
    SH = S("b f:georgia s:16 c:darkblue", "sb:12 sa:4 kn", nx="normal")
    q9 = text_doc("Morning Owls", "Music and talk from 6:00 to 9:00.", "Late Letters", "Zoe reads your letters after 23:00.", tools=("xstyles",))
    q10 = text_doc("! The Empty Lighthouse", "NARRATOR: It is a cold night in March. The wind is strong, and nobody is on the road to the lighthouse.", "ANNA: Do you see the light? It was dark for ten years, and now it is on again.", "BEN: Then somebody is up there. Take the torch, and stay behind me.", tools=("linenos",), page=A5)
    NC = {"d2": "2A2A4A", "a1": "3B3B98", "a2": "9A3412", "a3": "166534", "hl": "467886"}
    q11 = S5.d5("! Programme guide", "# Friday", "The quiz begins at 21:00.", "# Saturday", "Local bands play live.", tools=("themes",))
    q12 = S6.d6("Do you want to talk to us?", "Call 555 0700 after 20:00.", "Dear Mr Falk", "You are the guest on Friday.")
    q13 = S7.d7("# Our year", S7.PIC("lighthouse", "A drawing of a lighthouse with a radio mast"), "The mast is on the old lighthouse.", S7.PIC("tree", "A drawing of an old tree"), "The tree behind the studio.")
    q14 = S7.d7("# Shows", "The jingle comes at the start of each show.", "---", "# Adverts", "A jingle for an advert is 20 seconds long.", "---", "Index", "", tools=("index",))
    q15 = S9.d9("# Letter to the town", "Licence number: ", "We ask for one more year on air.", tools=("cprops", "fieldbox", "fieldkeys"))
    q16 = S9.d9("# Offer for an advert", "Price for 20 seconds: ", "Offer number: ", "File: ", tools=("cprops", "fieldkeys"), props={"Price": "\u00a335", "Offer": "A-19"}, jobs={"fname": "advert-a19.docx"}, js=S9.FLD("Price for", "DOCPROPERTY Price") + S9.FLD("Offer number", "DOCPROPERTY Offer") + S9.FLD("File", "FILENAME"))
    q17 = S9.d9("# Be our guest", "Name: ", "Evening: ", tools=("controls", "cc"), ctls=["text", "drop"], js=S9.CTL("Name", S9.Q("text", "Name")))
    LST = [["Ms", "Ada", "Falk", "2 Mast Lane", "Owlford", "OW1 2ML", "ada.falk@mail.example"], ["Mr", "Leo", "Brand", "Flat 6, 9 Mill Road", "Owlford", "OW3 9MR", "leo.brand@mail.example"], ["Mrs", "Ines", "Costa", "14 High Street", "Eastmoor", "EM2 4HS", "ines@costa.example"], ["Mr", "Leo", "Brand", "Flat 6, 9 Mill Road", "Owlford", "OW3 9MR", "leo.brand@mail.example"], ["Ms", "Hana", "Sato", "1 Quay Street", "Eastmoor", "EM1 1QS", "hana.sato@mail.example"]]
    RA = "Nightjar Community Radio\n1 Lighthouse Road\nOwlford"
    q18 = S10.d10("", tools=("recip", "blocks", "envelope"), lists=S10.L(name="listeners.xlsx", rows=LST))
    q19 = S10.d10("Dear [[First_Name]],", "Thank you for your letter.", tools=("recip", "refine"), lists=S10.L(name="listeners.xlsx", rows=LST))
    M0 = S11.code("Sub OnAir()", "  " + S11.HOME, "  " + S11.SHEND, "  Selection.Font.Size = 14", "  Selection.Font.Color = wdColorRed", "End Sub")
    M1 = M0.replace("Size = 14", "Size = 22").replace("wdColorRed", "wdColorDarkBlue")
    q20 = S11.d11("Tonight", "Zoe plays quiet songs.", tools=("macros", "vbe"), mods={S11.N_: {"NewMacros": M0}})
    return [
        (1, "options", "your-own-quick-access-toolbar", "Three commands at the top", P(f"The presenters want {b('Quick Print', 'Email')} at the top of the screen, on every tab. {b('Redo')} must not be there."), q1,
         [ST("qat", "Quick Print and Email are at the top", "Add both.", has=["Quick Print", "Email"]), ST("qat", "Redo is not there", "Take it away.", lacks=["Redo"])],
         Exp(q1).set("Click Customise Quick Access Toolbar. Choose Quick Print, then Email. Choose Redo to take it away.", qat=["Save", "Undo", "Quick Print", "Email"])),
        (1, "options", "the-normal-template-and-your-default-font", "The font of the station", P(f"All new documents must start with {b('Verdana')}, size {b('12')}. Then begin a new document, and type {b('Night news')} in it."), q2,
         [C("default_font", "New documents start with Verdana, 12 pt", "Set the default for all documents. Then click New blank document.", font="Verdana", size=12, to="all", fresh=True), KEEPS("Night news", label="Your text is in the new document", fail="Type it on the new page.")], e2),
        (1, "options", "three-language-settings", "A Spanish line", P("Word marks correct Spanish words in the third line. Make Word check this line in Spanish. The other lines stay in English."), q3,
         [C("proofing", "The Spanish line is checked in Spanish", "Select the whole line first.", words="Por favor, toque el timbre", is_="es"), C("proofing", "The other lines are in English", "Click Undo and select only the Spanish line.", words="Please ring the bell", is_="en")],
         Exp(q3).js('lk("Por favor","Por favor, toque el timbre.",{la:"es"});', "Select the Spanish line. Click Set Proofing Language > Spanish > OK.")),
        (1, "options", "passwords-to-open-and-to-change", "Read, but do not change", P(f"Everybody can read the phone list. Only people with the practice password {b('owl-tower-68')} can save changes."), q4,
         [ST("enc.mod", "The password for changes is right", "Compare it letter by letter.", is_="owl-tower-68"), ST("enc.open", "Everybody can open the list", "There must be no password to open.", is_="")],
         Exp(q4).set("Click Protect Document > Save As > Tools > General Options. Password to modify: owl-tower-68. Click OK.", enc={"open": "", "mod": "owl-tower-68"})),
        (2, "options", "compare-two-versions", "What did Milo change?", P(f"Milo changed the studio rules and told nobody. Make a new document that shows the differences between {b('studio-rules-old.docx')} (the original) and {b('studio-rules-new.docx')}. The changes have the name {b('Milo')}. Then accept them all."), q5,
         [C("compared", "The old file is the original", "Reset the page and look at the two boxes.", kind="compare", o="studio-rules-old.docx", r="studio-rules-new.docx"), KEEPS("No food or drinks near the desk.", "Three guests can sit in the studio.", label="Both changes are in the text", fail="Accept all the changes."), CLEAN("No change is waiting", "Accept all the changes.", changes=True)],
         S2.Cmp(q5).compare("studio-rules-old.docx", "studio-rules-new.docx", "Milo").js("judgeAll(true);", "Click Accept > Accept All Changes.")),
        (2, "editing", "special-characters", "A tidy list", P(f"Take away all the empty lines. Between the time and the show, put a comma and a space in place of the tab: {b('20:00, News')}. Let Word do it, not the Delete key."), q6,
         [LINES("20:00, News", "20:10, Local bands", "21:00, Quiz night", "22:00, Quiet songs"), C("replaced", "Word made the changes", "Do not type each change by hand.")],
         Exp(q6).fx("^13{2,}", "^p", w=True).fx("^t", ", ")),
        (2, "editing", "swap-the-parts", "Times with a colon", P(f"Write every time with a colon, such as {b('9:30')}. Use one Replace All for all three. The last line does not change."), q7,
         [LINES("News: 9:30", "Farm report: 11:05", "Children: 16:45", "The tickets are at desk 2."), C("replaced", "One pattern found all the times", "Use wildcards.", wild=True)],
         Exp(q7).fx("([0-9]{1,}).([0-9]{2})", "\\1:\\2", w=True)),
        (2, "editing", "replace-formatting-and-styles", "Song titles", P(f"The song titles are underlined. In our guide they must be {b('italic')}, with {b('no underline')}. The words do not change."), q8,
         [C("looks", "The three titles are italic", "Find the underlined text and give it a new look.", words=["Paper Boats", "Slow Train", "Cold Tea"], is_={"i": True}), C("looks", "Nothing is underlined", "Take the underline away too.", words="*", is_={"u": False}), C("looks", "The other words are not italic", "Click Undo.", words=["Our band plays", "The guest sings"], is_={"i": False})],
         Exp(q8).fx("", "", ff="u", rf="i").fx("", "", ff="u", rf="nu")),
        (3, "editing", "style-families", "A style for shows", P(f"Make the paragraph style {b('Show Title')}: Georgia, 16, bold, Dark Blue. It stays on the same page as the next paragraph, and after it comes {b('Normal')}. Use it for {b('Morning Owls', 'Late Letters')}."), q9,
         [C("style_has", "Show Title has the right look", "Compare every setting with the task.", style="Show Title", is_={"font": "Georgia", "size": 16, "bold": True, "colour": "Dark Blue"}), C("style_has", "Show Title has the right rules", "Look at the next paragraph and at the page breaks.", style="Show Title", is_={"next": "Normal", "kn": True}), USED(("Show Title",), "Both names have the style", "Morning", "Late", free=True)],
         Exp(q9).js(S4.setst("Show Title", SH) + S4.give("Show Title", "Morning"), "Click in Morning Owls. Click New Style. Name: Show Title. Style for following paragraph: Normal. Georgia, 16, Bold, Dark Blue. Tick Keep with next. Click OK.").js(S4.give("Show Title", "Late"), "Click in Late Letters. Click Styles > Show Title.")),
        (3, "editing", "line-numbers", "A radio play", P("The actors say \u201clook at line 4\u201d. Give every line a number. The numbers go on from page to page. The title has no number."), q10,
         [ST("ln.m", "The numbers go on from page to page", "Look at the choices for line numbers.", is_="cont", says={"page": "Restart Each Page", "none": "None", "sec": "Restart Each Section"}), C("flags", "Only the title has no number", "Click in the title first.", on=["The Empty"], is_={"sl": True}, only=True)],
         Exp(q10).set("Click Line Numbers > Continuous.", ln={"m": "cont", "from": 1, "by": 1}).js('pf("The Empty",{sl:true});', "Click in the title. Click Line Numbers > Suppress for Current Paragraph.")),
        (3, "elements", "your-own-color-set", "Night colours", P("Make our own colour set for all documents, and use it:") + ul(f"Name: {b('Nightjar')}", f"Text/Background - Dark 2: {b('#2A2A4A')}", f"Accent 1: {b('#3B3B98')}", f"Accent 2: {b('#9A3412')}", f"Accent 3: {b('#166534')}"), q11,
         [C("color_set", "The four codes are right", "Compare the codes with the task.", name="Nightjar", is_={k: v for k, v in NC.items() if k != "hl"}), *S5.TH(c="Nightjar")],
         Exp(q11).set("Click Colours > Customise Colours. Dark 2: #2A2A4A. Accent 1: #3B3B98. Accent 2: #9A3412. Accent 3: #166534. Name: Nightjar. Click Save.", cset={"Nightjar": NC}, th=th("Nightjar"))),
        (3, "elements", "make-a-quick-part", "Two lines for every letter", P(f"We need the first two lines in many letters. Save them together as a building block with the name {b('Call us')}, in the gallery Quick Parts and the category {b('Letters')}. Then put it at the end of the letter to Mr Falk."), q12,
         [C("block", "The block Call us is right", "Look at the name, the category and the text.", name="Call us", is_={"g": "Quick Parts", "c": "Letters"}, says=["Do you want", "555 0700"]), LINES("Do you want to talk to us?", "Call 555 0700 after 20:00.", "Dear Mr Falk", "You are the guest on Friday.", "Do you want to talk to us?", "Call 555 0700 after 20:00.", label="The block is at the end of the letter", fail="Click at the end of the last line first.")],
         Exp(q12).js(S6.SAVE("Call us", "Do you want", "Call 555", c="Letters", o="para"), "Select the first two lines. Save them as a Quick Part: Call us, category Letters, Insert content in its own paragraph.").js(S6.PUT("Call us", "You are"), "Click at the end of the last line. Click Quick Parts > Call us.")),
        (4, "elements", "caption-labels", "Two pictures", P(f"Word must number the pictures. Under each picture, write the caption with the label Figure: {b('Our mast')} for the lighthouse, and {b('Our tree')} for the tree."), q13,
         [S7.CAPS("Figure", "Figure 1 Our mast", "Figure 2 Our tree"), S7.PLACE("Figure", "below")],
         Exp(q13).js(S7.ADD(0, "Figure", "Our mast"), "Click the lighthouse. Click Insert Caption. Label: Figure. Caption: Our mast. Position: Below. Click OK.").js(S7.ADD(1, "Figure", "Our tree"), "Click the tree. Click Insert Caption. Caption: Our tree. Click OK.")),
        (4, "elements", "make-the-index-and-update-it", "Where is the jingle?", P(f"The word {b('jingle')} is in two paragraphs. Mark both for the index. Then put an index with {b('1')} column under the word Index, on the last page."), q14,
         [S7.ENT("jingle is marked in both paragraphs", S7.E_("jingle", n=2)), S7.IOK(cols=1)],
         Exp(q14).js(S7.ALL("jingle"), "Select jingle. Click Mark Entry > Mark All.").js(S7.IX(1), "Click in the last line. Click Insert Index. Columns: 1. Click OK.")),
        (4, "features", "styleref-and-custom-properties", "One number for all letters", P(f"Our licence number must be stored in the document, not typed in the text. Make a custom property with the name {b('Licence')} and the value {b('NR-58')}. Show it with a field after {b('Licence number:')}"), q15,
         [ST("props.Licence", "The property Licence is NR-58", "Look at the name and the value.", is_="NR-58"), S9.FC("The line shows the property", "Licence number", "DOCPROPERTY Licence", val="NR-58")],
         Exp(q15).js(S9.PROPS(Licence="NR-58"), "Click Advanced Properties. Name: Licence. Value: NR-58. Click Add / Modify. Click OK.").js(S9.FLD("Licence number", "DOCPROPERTY Licence"), "Click after Licence number:. Click Quick Parts: Field. Field name: DocProperty. Property: Licence. Click OK.")),
        (4, "features", "update-lock-and-unlink", "Safe fields", P(f"The {b('price')} must stay as it is until you allow a change, but it must be a field. The {b('offer number')} must become normal text. The file name does not change."), q16,
         [S9.FC("The price is a field that does not change", "Price for", "DOCPROPERTY Price", lock=True), C("field9", "The offer number is normal text", "Click after it first.", at="Offer number", code="DOCPROPERTY Offer", gone=True), READS("The offer number is still A-19", "Click Undo and try again.", "Offer number: A-19"), S9.FC("The file name is an open field", "File", "FILENAME", lock=False)],
         Exp(q16).js(S9.LOCK("Price for"), "Click after the price. Click Lock (Ctrl + F11).").js(S9.UNL("Offer number"), "Click after the offer number. Click Unlink (Ctrl + Shift + F9).")),
        (5, "features", "control-settings", "Choose an evening", P(f"After {b('Evening:')} the guest chooses one of three answers, and cannot type another one: {b('Friday', 'Saturday', 'Sunday')}. The title of the control is {b('Evening')}. Nobody can delete the control."), q17,
         [S9.CC_("Evening has a list with three answers", "Evening", "drop", at="Evening", items=["Friday", "Saturday", "Sunday"]), S9.CT("Nobody can delete the control", "Evening", d=True, e=False)],
         Exp(q17).js(S9.CTL("Evening", S9.Q("drop", "Evening", "Friday|Saturday|Sunday", d=1)), "Click after Evening:. Click Drop-Down List. Click Properties. Title: Evening. Tick Content control cannot be deleted. Items: Friday, Saturday, Sunday. Click OK.")),
        (5, "features", "envelopes", "Envelopes for listeners", P(f"The list listeners.xlsx is linked. Set up envelopes of the size {b('DL')}. The return address has three lines: {b('Nightjar Community Radio')}, {b('1 Lighthouse Road')}, {b('Owlford')}. In the lower place, put one field for the whole address of the listener."), q18,
         [S10.EC("The envelope has the right size and return address", size="dl", ret=RA), CODE("One field shows the whole address", "Click in the lower place first.", "ADDRESSBLOCK")],
         Exp(q18).js(S10.ENV("dl", RA), "Click Envelopes. Size: DL. Return address: Nightjar Community Radio, 1 Lighthouse Road, Owlford. Click OK.").js(S10.ABLOCK(), "Click in the lower place. Click Address Block.")),
        (5, "features", "long-lists-duplicates-and-find", "One letter for each person", P("One person is in the list two times. Do not delete anything, but make sure that every listener gets only one letter."), q19,
         [C("who", "Four people get one letter each", "Look for the same person in two records.", is_=["Ada", "Leo", "Ines", "Hana"])],
         Exp(q19).rec("Click Find Duplicates. Take the tick away from one of the two records of Leo Brand. Click OK.", off=[3])),
        (5, "features", "edit-a-macro", "A bigger title", P(f"The macro {b('OnAir')} makes the first line red and small. Change its code: size {b('22')} and the colour {b('wdColorDarkBlue')}. Then use it on this page."), q20,
         [S11.VC("The code has the new size and colour", "OnAir", compile=True, has=["Font.Size = 22", "wdColorDarkBlue"], lacks=["wdColorRed"]), C("looks", "Tonight is big and dark blue", "Run the macro.", words=["Tonight"], is_={"s": 22, "c": "darkblue"}), S11.VT("The macro works on another page", "OnAir", ["News", "Rain."], [S11.looks_(["News"], s=22, c="darkblue"), S11.looks_(["Rain."], c="auto")])],
         S11.VExp(q20).write(M1).play("OnAir", line="Click Run (F5). Click Close.")),
    ]


# ---------- Practice Exam B: Quayside Bike Repairs ----------
def tasks_b():
    ALLT = ["Home", "Insert", "Draw", "Design", "Layout", "References", "Mailings", "Review", "View"]
    q1 = text_doc("! Quayside Bike Repairs", "We repair your bike while you wait.", tools=("opttabs",))
    HS = {"shop-hours.docx": ["Monday to Friday: 8:00 to 18:00", "Saturday: 9:00 to 13:00"]}
    H2 = ["Monday to Friday: 8:00 to 18:00", "Saturday: 9:00 to 15:00"]
    q2 = S2.d2("! Summer service", "Our hours", "Bring your bike before noon.", tools=("textfile",), src=HS)
    q3 = S2.d2("! Work order", "The work begins when the customer signs.", "Name of the customer: write here", "We keep a bike for 30 days.", tools=("cc", "protect", "except"))
    q4 = S2.d2("! Prices of our suppliers", "Brake pads: \u00a34.10", "Chain: \u00a39.80", tools=("encrypt",))
    PR_ = ["! Price list", "New tyre: \u00a328", "New chain: \u00a322", "Clean and oil: \u00a315"]
    docs = S2.files(prices_carla=(PR_, "Carla", 'edit("New tyre","tyre: ","\u00a328","\u00a330","Carla");'), prices_joe=(PR_, "Joe", 'edit("Clean","oil: ","\u00a315","\u00a318","Joe");'))
    q5 = S2.d2(S2.EMPTY, tools=("compare", *S2.REV), docs=docs)
    q6 = text_doc("The front light is broken (see photo 3).", "The bell is new (Joe).", "The back wheel is not straight (see photo 11).", tools=("findx",), page=None)
    q7 = text_doc("Order QB-104 is ready.", "Order QB-7 waits for a part.", "Please pay for QB-2210 today.", tools=("findx",), page=None)
    CLIP = {"from": "an old Word document", "word": True, "paras": [{"t": "Winter tips", "f": "st:h1 sb:0 sa:0", "m": [[11, "f:impact s:26 c:purple"]]}, {"t": "Oil the chain every two weeks.", "m": [[30, "f:times s:14"]]}], "styles": {"h1": {"l": "f:impact s:26 c:purple", "f": "sb:0 sa:0"}, "normal": {"l": "f:times s:14", "f": "sa:0"}}}
    q8 = text_doc("# Summer tips", "Check your brakes before a long ride.", "", tools=("pasteopts",), page=None, clip=CLIP)
    QH, QT = S("b f:verdana s:16 c:darkgreen", "sb:12 sa:4"), S("f:verdana s:11", "sa:6")
    q9 = {**S4.d4("Lost keys", "Give us the number of your lock. We make a new key in one day.", tools=("xstyles", "organizer")), "from": {"quayside.docx": {"styles": {"x-QB_Heading": QH, "x-QB_Text": QT, "x-QB_Old": S("f:impact s:20 c:red", "")}}}}
    q10 = S4.d4("! Maintenance contract", "The maintenance of a bicycle is the responsibility of the owner. We give information about the documentation of every repair immediately after the work.", "Quayside Bike Repairs", tools=("hyph", "suppress"), hy=S4.HY, slim=True, page=A5)
    QC = {"d2": "12343B", "a1": "0F5C6E", "a2": "8A3B12", "a3": "3F6212", "hl": "467886"}
    q11 = S5.d5("! Summer service", "# What we do", "We check brakes, lights and wheels.", tools=("themes",), jobs={"cset": {"Quayside": QC}, "fset": {"Quayside": {"h": "verdana", "b": "calibri"}}})
    q12 = S6.d6("Dear Ms Orr", "Your bike is ready.", bb=[S6.BB("Goodbye", "Ride safely!", "Carla and Joe, Quayside Bike Repairs"), S6.BB("Goodbye 2020", "Yours truly", "The bike shop")])
    TW = ["# Tools", S7.PIC("bicycle"), S7.CAP("Figure", 1, "The stand"), "---", "# Boats", S7.PIC("boat"), S7.CAP("Figure", 2, "The bike boat"), "---", "Pictures", ""]
    q13 = S7.d7(*TW, tools=("captions", "tof"))
    q14 = S7.d7("# Brakes", "Disc brakes need new pads each year.", "---", "# Tyres", "A flat tyre is a puncture.", tools=("index",))
    q15 = S9.d9("# Repair report", "The bike has a new chain and new brakes.", "File: ", tools=("fieldbox", "fieldkeys", "hfbox"), jobs={"fname": "report-qb104.docx"}, page=A5)
    q16 = S9.d9("# Bring your bike", "Name: ", "Kind of bike: ", tools=("controls", "cc"), ctls=["text", "drop", "combo"], js=S9.CTL("Name", S9.Q("text", "Name")))
    q17 = S9.d9("# Order for parts", "Part: ", "How many: ", "Signature", tools=("controls", "cc", "repeat"), ctls=["text", "drop"], js=S9.CTL("Part", S9.Q("drop", "Part", "Chain|Tyre|Light")) + S9.CTL("How many", S9.Q("text", "How many")))
    CU = [["Ms", "Nell", "Orr", "5 Dock Street", "Quayport", "QP1 5DS", "nell.orr@mail.example"], ["Mr", "Ravi", "Shah", "12 Rope Walk", "Quayport", "", "ravi@shah.example"], ["Mrs", "Eva", "Lund", "3 Sand Lane", "Northbeach", "NB4 3SL", "eva.lund@mail.example"]]
    q18 = S10.d10("Dear [[Name_First]],", "Your bike is ready.", "Your postcode: [[Postcode]]", tools=("recip", "editlist", "mmcheck"), lists=S10.L(name="customers.xlsx", rows=CU))
    q19 = S11.d11("Work order QB-104", "New brakes, front and back.", tools=("macros", "recorder"))
    MT = S11.code("Sub Paid()", "  " + S11.END, "  " + S11.PARA, "  " + S11.TYPE("Paid. Thank you!"), "End Sub")
    q20 = S11.d11("Bill for Ms Orr", "New chain: \u00a322", tools=("macros", "macorg"), mfiles=["Normal.dotm", "Document1.docm"], mods={"Document1.docm": {"Bills": MT, "OldTests": S11.code("Sub Test1()", "  " + S11.TYPE("abc"), "End Sub")}})
    BYE = ["Ride safely!", "Carla and Joe, Quayside Bike Repairs"]
    return [
        (1, "options", "show-hidden-tabs", "The right tabs", P(f"Carla makes forms, so she needs the tab {b('Developer')}. Nobody in the shop uses {b('References')}. Show the first tab and hide the second one."), q1,
         [ST("tabs", "Developer is there, and the other tabs too", "Look at the list of Main Tabs.", has=["Developer", "Home", "Insert", "Mailings"]), ST("tabs", "References is hidden", "Take its tick away.", lacks=["References"])],
         Exp(q1).set("Click Customise Ribbon. Put a tick beside Developer and take the tick away from References. Click OK.", tabs=[t for t in ALLT if t != "References"] + ["Developer"])),
        (1, "options", "text-from-another-document", "Hours from another file", P(f"Under {b('Our hours')}, show the text of {b('shop-hours.docx')}, so that it can follow changes in that file. Then the shop opens longer on Saturday: change {b('13:00')} to {b('15:00')} in the source file, and bring your page up to date."), q2,
         [C("linked_text", "The text is linked and up to date", "Insert the file with a link, change the source and update.", file="shop-hours.docx", link=True, lines=HS["shop-hours.docx"], changed="15:00"), LINES("Summer service", "Our hours", *H2, "Bring your bike before noon.", label="The hours are in the right place", fail="They belong under Our hours.")],
         Exp(q2).js(f'go(X.putFile(p,at("Our hours"),{json.dumps(HS["shop-hours.docx"])},"1"));j.links={{1:"shop-hours.docx"}};', "Click at the end of Our hours. Click Object: Text from File, choose shop-hours.docx and Insert as Text (link). Click OK.").js(f'j.files={{"shop-hours.docx":{json.dumps(H2)}}};go(X.updateFile(p,"1",j.files["shop-hours.docx"]));', "Click Open the source file > shop-hours.docx. Change 13:00 to 15:00. Click Save and close.", "Click Update Link.")),
        (1, "options", "protect-all-but-one-part", "One open place", P(f"Customers fill in their name, and nothing else. Everybody can change the words {b('write here')}. The rest of the work order is read-only. Use no password."), q3,
         [PROT("read", "The work order is read-only", password=""), C("exceptions", "Only write here is open", "Stop the protection, and look at the brackets.", is_=["write here"])],
         Exp(q3).js('lk("Name of","write here",{ev:true});', "Select write here. Click Everyone.").set("Click Restrict Editing > No changes (Read only) > Yes, Start Enforcing Protection. Leave the password empty.", prot={"k": "read", "pw": ""})),
        (1, "options", "passwords-to-open-and-to-change", "A secret price list", P(f"Nobody can read the prices of our suppliers without a password. Use the practice password {b('spoke-and-chain-12')}."), q4,
         [ST("enc.open", "The file opens only with the password", "Use the password that locks the whole file.", is_="spoke-and-chain-12")],
         Exp(q4).set("Click Protect Document > Encrypt with Password. Type spoke-and-chain-12 two times. Click OK.", enc={"open": "spoke-and-chain-12", "mod": ""})),
        (2, "options", "combine-changes-from-two-people", "Two people, one price list", P(f"Carla and Joe changed two copies of the price list. Put all their changes into one document: {b('prices-carla.docx', 'prices-joe.docx')}. Accept the change of Joe. {b('Reject')} the change of Carla: the tyre stays at \u00a328."), q5,
         [C("compared", "Both copies are in one document", "Reset the page and choose both files.", kind="combine", o="prices-carla.docx", r="prices-joe.docx"), KEEPS("New tyre: \u00a328", "Clean and oil: \u00a318", label="The two prices are right", fail="Reject both parts of the change of Carla."), CLEAN("No change is waiting", "Decide about every change.", changes=True)],
         S2.Cmp(q5).combine("prices-carla.docx", "prices-joe.docx").js('judge("\\u00a328",false);judge("\\u00a330",false);', "Reject both parts of the change of Carla: \u00a328 and \u00a330.").js("judgeAll(true);", "Accept the other changes: \u00a318.")),
        (2, "editing", "wildcards", "Notes in brackets", P("The customer does not need our notes. Take away every note in round brackets, with the space before it. Use one Replace All."), q6,
         [LINES("The front light is broken.", "The bell is new.", "The back wheel is not straight."), C("replaced", "One pattern found all the notes", "Use wildcards.", wild=True)],
         Exp(q6).fx(" \\(*\\)", "", w=True)),
        (2, "editing", "sets-and-counts", "Order numbers", P(f"Every order number, such as QB-104, must be {b('bold')}. The numbers have one to four digits. Use one Replace All."), q7,
         [C("looks", "The order numbers are bold", "Look at the last digit too.", words=["QB-104", "QB-7", "QB-2210"], is_={"b": True}), C("looks", "The other words are not bold", "Click Undo.", words=["Order", "Please pay for", "today."], is_={"b": False}), C("replaced", "One pattern found all the numbers", "Use wildcards.", wild=True)],
         Exp(q7).fx("QB-[0-9]{1,}", "", w=True, rf="b")),
        (2, "editing", "paste-options", "Old text, our look", P("You copied two lines from an old Word document. Put them into the empty line. The heading must stay a Heading 1, but with the look of this page."), q8,
         [C("pasted", "The text came in the right way", "Click Undo, and choose another way to paste.", is_="dest"), OUTLINE("Winter tips is a Heading 1", "# Summer tips", "# Winter tips", fail="The style must come with the text.")],
         Exp(q8).js("go(X.pasteAs(p,2," + json.dumps(CLIP) + ',"dest"));', "Click in the empty line. Click Paste > Use Destination Styles.").set(None, pasted="dest")),
        (3, "editing", "copy-styles-to-another-document", "Styles from another file", P(f"The file quayside.docx has our styles. Bring {b('QB Heading', 'QB Text')} into this document, but not QB Old. Use QB Heading for {b('Lost keys')} and QB Text for the paragraph under it."), q9,
         [USED(("QB Heading",), "Lost keys has the style QB Heading", "Lost keys", free=True), USED(("QB Text",), "The text has the style QB Text", "Give us", free=True), C("style_has", "QB Heading has the look from the file", "Copy the style. Do not make a new one.", style="QB Heading", is_={"font": "Verdana", "size": 16, "bold": True}), C("no_style", "QB Old is not in the document", "Reset the page, and copy only two styles.", style="QB Old")],
         Exp(q9).js("".join(f"p=X.setStyle(p,{json.dumps(k)},{json.dumps(v)});" for k, v in (("x-QB_Heading", QH), ("x-QB_Text", QT))), "Click Organiser. In: quayside.docx. Choose QB Heading and click Copy. Choose QB Text and click Copy. Click Close.").js(S4.give("QB Heading", "Lost keys") + S4.give("QB Text", "Give us"), "Click in Lost keys. Click Styles > QB Heading. Click in the text. Click Styles > QB Text.")),
        (3, "editing", "hyphenation", "Long words", P(f"The columns have big gaps. Let Word divide long words by itself, but not in more than {b('2')} lines one after the other. The title must never be divided."), q10,
         [ST("hy.m", "Word divides long words by itself", "Look at the choices for hyphenation.", is_="auto", says={"none": "None", "manual": "Manual"}), ST("hy.limit", "Not more than 2 lines in a row", "Look at the options.", is_=2), C("flags", "The title is never divided", "Click in the title first.", on=["Maintenance"], is_={"dh": True}, only=True)],
         Exp(q10).set("Click Hyphenation > Hyphenation Options. Tick Automatically hyphenate document. Limit consecutive hyphens to: 2. Click OK.", hy={"m": "auto", "zone": 0.75, "limit": 2}).js('pf("Maintenance",{dh:true});', "Click in the title. Click Don\u2019t hyphenate.")),
        (3, "elements", "save-a-theme", "One look for all programs", P(f"The colours and the fonts of the shop are ready. Both have the name {b('Quayside')}. Use both, and save this look with the name {b('Quayside')}, so that Excel and PowerPoint can use it too."), q11,
         [*S5.TH(c="Quayside", f="Quayside"), ST("thms.Quayside", "The saved look has both", "Choose the colours and the fonts first. Then save.", is_={"c": "Quayside", "f": "Quayside"})],
         Exp(q11).set("Click Colours > Quayside. Click Fonts > Quayside.", th=th("Quayside", "Quayside")).set("Click Themes > Save Current Theme. File name: Quayside. Click OK.", thms={"Quayside": {"c": "Quayside", "f": "Quayside"}}, th=th("Quayside", "Quayside", "Quayside"))),
        (3, "elements", "the-building-blocks-organizer", "Tidy the blocks", P(f"Nobody needs the building block {b('Goodbye 2020')}: delete it. Move {b('Goodbye')} to the category {b('Letters')}. Then put Goodbye at the end of the letter."), q12,
         [C("block", "Goodbye 2020 is deleted", "Look at the list of all blocks.", name="Goodbye 2020", gone=True), C("block", "Goodbye is in the category Letters", "Change its properties.", name="Goodbye", is_={"c": "Letters", "g": "Quick Parts"}), LINES("Dear Ms Orr", "Your bike is ready.", *BYE, label="Goodbye is at the end of the letter", fail="Click at the end of the last line first.")],
         Exp(q12).js(S6.GONE("Goodbye 2020"), "Open the Organiser. Choose Goodbye 2020. Click Delete two times.").js(S6.PROP("Goodbye", c="Letters"), "Choose Goodbye. Click Edit Properties. Category: Letters. Click OK.").js(S6.PUT("Goodbye", "Your bike"), "Click at the end of the last line. Click Quick Parts > Goodbye.")),
        (4, "elements", "a-table-of-figures", "A list of pictures", P(f"Correct the caption on page 1: {b('The repair stand')}, not The stand. Then put a list of all the pictures, with their page numbers, under the word Pictures."), q13,
         [S7.CAPS("Figure", "Figure 1 The repair stand", "Figure 2 The bike boat"), S7.TOK("Figure", "The list is there and up to date")],
         Exp(q13).js("txt('Figure 1','Figure 1 The repair stand');", "On page 1, change the caption to The repair stand.").js(S7.TOF("Figure"), "Click in the last line. Click Insert Table of Figures. Caption label: Figure. Click OK.")),
        (4, "elements", "subentries-see-and-page-ranges", "Words for the index", P(f"Mark {b('Disc brakes')} so that the index shows {b('disc')} under {b('brakes')}. Mark {b('puncture')} so that the index sends people to another word: {b('See Tyres')}. You do not need to make the index."), q14,
         [S7.ENT("disc is under brakes", S7.E_("brakes", "disc", n=1)), S7.ENT("puncture sends people to Tyres", S7.E_("puncture", see="See Tyres", n=1))],
         Exp(q14).js(S7.MARK("Disc brakes", "Disc brakes", main="brakes", sub="disc"), "Select Disc brakes. Click Mark Entry. Main entry: brakes. Subentry: disc. Click Mark.").js(S7.MARK("A flat", "puncture", see="See Tyres"), "Select puncture. Click Mark Entry. Cross-reference: See Tyres. Click Mark.")),
        (4, "features", "the-field-box", "The name of the file", P(f"After {b('File:')} show the name of this file in {b('capital letters')}. Use a field. In the header, show the heading of the page. It must change when the heading changes."), q15,
         [S9.FC("The file name is a field in capital letters", "File", "FILENAME \\* Upper"), S9.HEAD("The header shows the heading of the page", "{STYLEREF Heading 1}")],
         Exp(q15).js(S9.FLD("File", "FILENAME \\* Upper"), "Click after File:. Click Quick Parts: Field. Field name: FileName. Format: UPPERCASE. Click OK.").js(S9.HFSET("{STYLEREF Heading 1}"), "Click Field in the Header. Field name: StyleRef. Style name: Heading 1. Click OK.")),
        (4, "features", "more-controls", "Choose, or type your own", P(f"After {b('Kind of bike:')} people choose {b('City', 'Racing', 'Cargo')}, or type another word. The title of the control is {b('Kind')}. When it is empty, people read: {b('Choose or type a kind')}"), q16,
         [S9.CC_("Kind has a list, and people can type too", "Kind", "combo", at="Kind of", items=["City", "Racing", "Cargo"]), S9.CT("The empty control has the right words", "Kind", p="Choose or type a kind")],
         Exp(q16).js(S9.CTL("Kind of", S9.Q("combo", "Kind", "City|Racing|Cargo", p="Choose or type a kind")), "Click after Kind of bike:. Click Combo Box. Click Properties. Title: Kind. Items: City, Racing, Cargo. Click OK.", "Click Design Mode, click the control and type: Choose or type a kind. Click OK. Click Design Mode again.")),
        (5, "features", "a-section-that-repeats", "More than one part", P(f"An order can have many parts. The two lines {b('Part')} and {b('How many')} must come again when somebody clicks one button. Fill in two items: {b('Chain, 2')}, then {b('Light, 5')}."), q17,
         [C("items", "Two lines come again each time", "Select both lines before you begin.", lines=2, n=2), C("items", "Both items have the right answers", "Fill in the controls.", is_=[{"Part": "Chain", "How many": "2"}, {"Part": "Light", "How many": "5"}])],
         Exp(q17).js(REPT("Part", "How many", "Part"), "Select the lines Part and How many. Click Repeating Section Control. Title: Part. Click OK.").js(FILLI(1, "Part", "Chain") + FILLI(1, "How many", "2"), "In item 1, choose Chain and type 2.").js("go(X.addItem(p));" + FILLI(2, "Part", "Light") + FILLI(2, "How many", "5"), "Click + Add an item. Choose Light and type 5.")),
        (5, "features", "check-for-errors", "Find the mistakes before you print", P(f"One field in the letter is not in the list. Let Word find it, and choose the field with the first name. Ravi Shah has no postcode: it is {b('QP2 2RW')}. Write it in the list."), q18,
         [S10.BAD(), LIST("The postcode of Ravi Shah is right", "Change the list, not the letter.", at=[["Ravi", "Postcode", "QP2 2RW"]])],
         Exp(q18).js(S10.SWAP("Name_First", "First_Name"), "Click Check for Errors. Click OK. Choose First_Name. Click OK.").cell(1, "Postcode", "QP2 2RW", "Click Edit Recipient List > Edit. Type the postcode QP2 2RW for Ravi Shah. Click OK.")),
        (5, "features", "record-your-first-macro", "The end of a work order", P(f"Record a macro with the name {b('Ready')} for all documents. It goes to the end of the document, begins a new line and types {b('Your bike is ready.')}. The shortcut is {b('Ctrl+Alt+R')}."), q19,
         [S11.MC("Ready has the shortcut and is for all documents", "Ready", in_="Normal.dotm", key="Ctrl+Alt+R"), S11.VT("Ready works on another page", "Ready", ["Work order", "New bell."], [S11.lines_("Work order", "New bell.", "Your bike is ready.")]), LINES("Work order QB-104", "New brakes, front and back.", "Your bike is ready.", label="The new line is on your page", fail="Do the steps while you record.")],
         S11.VExp(q19).record("Ready", [S11.END, S11.PARA, S11.TYPE("Your bike is ready.")], key="Ctrl+Alt+R", says=["Click Record Macro. Name: Ready. Assign macro to: Keyboard. Shortcut: Ctrl+Alt+R. Store macro in: Normal.dotm. Click OK.", "Press Ctrl + End. Press Enter. Type Your bike is ready."])),
        (5, "features", "copy-a-macro", "A macro for every bill", P(f"The macro for bills is only in this document, in the module {b('Bills')}. Copy the module to {b('Normal.dotm')}, so that all documents can use it. Do not copy OldTests, and do not change this document."), q20,
         [C("modules", "Normal.dotm has the module Bills only", "Look at both lists.", is_={"Normal.dotm": ["Bills"], "Document1.docm": ["Bills", "OldTests"]})],
         S11.VExp(q20).js(CP("Document1.docm", "Bills", "Normal.dotm"), "Click Organiser. In: Document1.docm. To: Normal.dotm. Choose Bills. Click Copy ->. Click Close.")),
    ]


# ---------- The work project: one document, five parts ----------
DAMP = {"k": "web", "corp": "Damp Watch", "ti": "Dry Air, Healthy Rooms", "site": "Damp Watch", "y": "2025", "url": "https://dampwatch.example/dry"}
BOOKC = {"cset": {"GR Colours": {**S5.GRC, "hl": "467886"}}, "fset": {"GR Fonts": S5.GRF}, "th": th()}


def parts():
    """[(start, solution), ...] of the five parts. Each part starts with the finished page of the part before."""
    PH = table([["Problem", "Phone"], ["No water", "555 0144"], ["The lift stops", "555 0150"]], [6, 4], head=False)
    RAW = ["! Residents\u2019 Handbook", "Edition: ", "", "### Your flat", "Every flat  has a smoke alarm.   Test it on the first day of the month.", "", "", "Open the windows for ten minutes every morning, so that the walls stay dry.", with_pics("", picture("lighthouse", 2.6, 3.4, alt="A drawing of House A")), "---",
           "### Living together", "Quiet hours start at 22:00  and end at 7:00.", "", "One cat or one small dog is allowed. Please ask the office first.", with_pics("", picture("bicycle", 4.2, 2.8, alt="A drawing of a bicycle in the bicycle room")), "---", "### Rubbish and repairs", "Glass\tMonday", "Paper\tFriday", "", "These numbers help you.", *[x for x in PH if x != "" and x != {"t": ""}], "Call us at any time, also at night.", "---", "Pictures in this book", "Where our facts come from", "Index"]
    d1 = text_doc(*RAW, tools=("findx",), jobs=BOOKC, js=S5.BASE_)
    s1 = Exp(d1).fx(" {2,}", " ", w=True).fx("^13{2,}", "^p", w=True).fx("^t", ": ").fx("", "", ff="st:h3", rf="st:h1")

    def nxt(s, tools, **more):
        f = s.finish()
        f.pop("saved", None)
        jobs = {k: v for k, v in f.get("jobs", {}).items() if k != "fx"}
        sv_ = more.pop("save", None)
        return {**{k: f[k] for k in ("paras", "page", "styles") if k in f}, "tools": ["select", "alt", *tools, *(["save"] if sv_ else [])], "jobs": {**jobs, **more.pop("jobs", {})}, **({"save": sv_} if sv_ else {}), **more}
    RULE = S("i", "sa:8 kl")
    d2 = nxt(s1, ("themes", "xstyles"))
    s2 = Exp(d2).set("Click Colours > GR Colours. Click Fonts > GR Fonts.", th=th("GR Colours", "GR Fonts")).set("Click Themes > Save Current Theme. File name: GR Book. Click OK.", thms={"GR Book": {"c": "GR Colours", "f": "GR Fonts"}}, th=th("GR Colours", "GR Fonts", "GR Book")).js(S4.setst("House Rule", RULE) + S4.give("House Rule", "Quiet hours"), "Click in the line Quiet hours. Click New Style. Name: House Rule. Italic. Tick Keep lines together. Click OK.").js(S4.give("House Rule", "One cat"), "Click in the line One cat. Click Styles > House Rule.")
    d3 = nxt(s2, ("captions", "index"))
    s3 = Exp(d3).js(S7.ADD(0, "Figure", "House A"), "Click the first picture. Click Insert Caption. Label: Figure. Caption: House A. Position: Below. Click OK.").js(S7.ADD(1, "Figure", "The bicycle room"), "Click the bicycle. Insert the caption The bicycle room, below.").js(S7.ADD(2, "Table", "Who to call", True), "Click in the table. Click Insert Caption. Label: Table. Caption: Who to call. Position: Above. Click OK.") \
        .js(S7.MARK("Quiet hours", "Quiet hours", main="noise"), "Select Quiet hours. Click Mark Entry. Main entry: noise. Click Mark.").js(S7.MARK("One cat", "small dog", main="pets", sub="dogs"), "Select small dog. Click Mark Entry. Main entry: pets. Subentry: dogs. Click Mark.").js(S7.MARK("Every flat", "smoke alarm"), "Select smoke alarm. Click Mark Entry. Click Mark.")
    d4 = nxt(s3, ("cite",), jobs={"refs": {}, "master": {}})
    s4 = Exp(d4).set("Click Style > APA (Sixth Edition).", cst="apa").js(S8.NEW(DAMP) + S8.CITE("Open the windows", "stay dry", "Dam25"), "On page 1, click before the full stop after stay dry. Click Insert Citation > Add New Source. Type of Source: Web site. Fill in the boxes. Click OK.").js(S8.BIB("", 'at("Where our facts")'), "Click at the end of the line Where our facts come from. Click Bibliography > Insert Bibliography.")
    d5 = nxt(s4, ("cprops", "fieldbox", "hfbox", "tof", "index", "encrypt"), save=sv("Handbook"))
    s5 = Exp(d5).js(S9.PROPS(Edition="Spring 2027") + S9.FLD("Edition", "DOCPROPERTY Edition"), "Click Advanced Properties. Name: Edition. Value: Spring 2027. Click Add / Modify. Click OK. Click after Edition:. Insert the field DocProperty > Edition.").js(S9.HFSET("{STYLEREF Heading 1}"), "Click Field in the Header. Field name: StyleRef. Style name: Heading 1. Click OK.") \
        .js(S7.TOF("Figure", 'at("Pictures in this book")'), "Click at the end of the line Pictures in this book. Click Insert Table of Figures. Caption label: Figure. Click OK.").js(S7.IX(2, False, 'at("Index")'), "Click at the end of the line Index. Click Insert Index. Columns: 2. Click OK.") \
        .set("Click Protect Document > Save As > Tools > General Options. Password to modify: gannet-page-31. Click OK.", enc={"open": "", "mod": "gannet-page-31"}).save("RESIDENTS HANDBOOK", folder="Shared")
    return [(d1, s1), (d2, s2), (d3, s3), (d4, s4), (d5, s5)]


def work_project():
    (d1, s1), (d2, s2), (d3, s3), (d4, s4), (d5, s5) = parts()
    return lesson("work-project", "Work Project: the Gannet Row Residents\u2019 Handbook", "From a messy text to a finished book, in five parts.",
        learn("Five parts, one book", "<p>Lena Berg wrote a handbook for the people in the 60 flats. The text is ready, but it is messy: double spaces, empty lines, wrong styles, and no lists.</p><p>You finish it in five parts. Each part starts with the finished page of the part before, so one mistake does not spoil the rest.</p>", image=img("handbook-in-five-parts"), remember=REM[4]),
        quiz("Why do the lists (pictures, index) come last?", ["Later changes move pages and words", "They are the least important part", "Word cannot make them earlier", "They need a password first"], "If you make them early, you must update them again and again."),
        task("Part 1: clean the text", "<p>Let Word do the work. Four times Replace All:</p>" + ol("Two or more spaces become <strong>one</strong> space.", "The empty lines go away.", "Each tab becomes a colon and a space: <strong>Glass: Monday</strong>", "The headings have the style Heading 3. They must be <strong>Heading 1</strong>."), d1, "Use wildcards for the spaces ( {2,}) and the lines (^13{2,}). For the headings, leave Find what empty and choose the formats.",
             [KEEPS("Every flat has a smoke alarm. Test it on", "Quiet hours start at 22:00 and end at 7:00.", label="There is one space between the words", fail="Find two or more spaces."), NO_BLANK, KEEPS("Glass: Monday", "Paper: Friday", label="The bin days have a colon", fail="Find the tab: ^t"), OUTLINE("The three headings are Heading 1", "# Your flat", "# Living together", "# Rubbish and repairs", fail="Find Style: Heading 3."), C("replaced", "You used wildcards", "Tick Use wildcards.", wild=True)], s1),
        task("Part 2: give it the look of the company", ol("Use the colours <strong>GR Colours</strong> and the fonts <strong>GR Fonts</strong>. Save the theme: <strong>GR Book</strong>.", "Make the paragraph style <strong>House Rule</strong>: italic, Keep lines together. Use it for the two rules on page 2: <strong>Quiet hours</strong> and <strong>One cat</strong>."), d2, "Colours, fonts, then save the theme. For the style, click in the first rule and use New Style.",
             [ST("thms.GR Book", "The theme GR Book has the colours and the fonts", "Choose both first, and then save.", is_={"c": "GR Colours", "f": "GR Fonts"}), C("style_has", "House Rule is right", "Compare every setting with the task.", style="House Rule", is_={"italic": True, "kl": True}), USED(("House Rule",), "Both rules have the style", "Quiet hours", "One cat", free=True)], s2),
        task("Part 3: captions and index entries", ol("Label <strong>Figure</strong>, below: <strong>House A</strong> and <strong>The bicycle room</strong>.", "Label <strong>Table</strong>, above: <strong>Who to call</strong>.", "Mark <strong>smoke alarm</strong> on page 1.", "Mark <strong>Quiet hours</strong> on page 2 with the main entry <strong>noise</strong>.", "Mark <strong>small dog</strong>: main entry <strong>pets</strong>, subentry <strong>dogs</strong>."), d3, "Click the picture or the table before you insert the caption.",
             [S7.CAPS("Figure", "Figure 1 House A", "Figure 2 The bicycle room"), S7.PLACE("Figure", "below"), S7.CAPS("Table", "Table 1 Who to call"), S7.PLACE("Table", "above"), S7.ENT("The three entries are marked", S7.E_("smoke alarm", n=1), S7.E_("noise", n=1), S7.E_("pets", "dogs", n=1))], s3),
        task("Part 4: where the facts come from", "<p>The sentence about the windows comes from a web page. The style is <strong>APA</strong>.</p>" + ol("Add this source, with the citation before the full stop after <strong>stay dry</strong>:") + S8.info(DAMP) + "<p>2. Put the bibliography under <strong>Where our facts come from</strong>.</p>", d4, "The author is a group, so use Corporate author. For the list, choose Insert Bibliography: the heading is there already.",
             [ST("cst", "The style is APA", "Use the menu Style.", is_="apa", says={"mla": "MLA"}), S8.SRC("Dry Air, Healthy Rooms", **DAMP), S8.CITED("The citation is before the full stop", "Open the windows", "Dry Air, Healthy Rooms"), S8.BOK()], s4),
        {**task("Part 5: finish the book", ol("Property <strong>Edition</strong>, value <strong>Spring 2027</strong>. Show it after <strong>Edition:</strong> on page 1.", "The header shows the heading of each page (StyleRef, Heading 1).", "A table of figures for <strong>Figure</strong> under <strong>Pictures in this book</strong>.", "An index with <strong>2</strong> columns under <strong>Index</strong>.", "Only the office can save changes. Practice password: <strong>gannet-page-31</strong>", "Save as <strong>RESIDENTS HANDBOOK</strong> in <strong>Shared</strong>."), d5, "The lists come at the end. For the password, use General Options: everybody can still read the book.",
             [ST("props.Edition", "The property Edition is Spring 2027", "Use Advanced Properties.", is_="Spring 2027"), S9.FC("Page 1 shows the edition", "Edition", "DOCPROPERTY Edition", val="Spring 2027"), S9.HEAD("The header shows the heading", "{STYLEREF Heading 1}"), S7.TOK("Figure"), S7.IOK(cols=2), ST("enc.mod", "Only the office can save changes", "Use Password to modify.", is_="gannet-page-31"), ST("enc.open", "Everybody can read the book", "Leave Password to open empty.", is_=""), SAVED("RESIDENTS HANDBOOK", folder="Shared")], s5)},
        learn("Look at what you made", "<p>A messy text is a book now. When Lena changes something next year, the numbers, the lists and the edition follow with a few clicks.</p><p>Do you have Word? Download the text on the section page and do all five parts again, without the steps.</p>", word=tip("a long document", "Make a short list like ours before you start: clean, style, number, sources, lists. Tick each part when it is ready.")))


def result(p_=None):
    return {"type": "learn", "title": "Your exam", "exam_part": "result", "html": "", "remember": REM[2] if p_ == 1 else []}


def lessons():
    r1 = text_doc("! Work order", "The bike is ready on Friday.", "Phone: 555 0190", tools=("biu",))
    return [
        lesson("how-the-exam-works", "How the Exam Works", "Projects, tasks, time and marks: know the exam before you sit down.",
            learn("Real jobs, not only answers", "<p>In the MO-111 exam you work in Word. You see a document, and under it a task. You have <strong>50 minutes</strong>.</p><!--term--><!--term--><!--term-->", terms=[term("Performance-based exam"), term("Project"), term("Task")], image=img("exam-screen")),
            quiz("A task says: Make sure that nobody can delete the control. What does it not tell you?", ["Which button to click", "What the result must be", "Which control it is", "Who writes the document"], "The task says what you need. You choose the tool."),
            learn("The four areas", "<!--term--><p>The numbers show how big each area is. All four are important, and the last one is the biggest.</p>", terms=[term("Exam area")], image=img("exam-four-parts")),
            quiz("You have one evening left. Forms, macros and mail merge are new to you. Which area is this?", ["Advanced Word features", "Document options and settings", "Editing and formatting", "Custom document elements"], "It is 25 to 30 % of the exam, so begin there."),
            learn("Read before you click", "<p>A small mistake can cost a mark: the wrong line, or one wrong letter in a name. The task tells you all you need.</p><p>Text that you must type is in <strong>bold</strong> here. Do only what the task asks. Extra changes can break another task.</p>", image=img("read-the-task")),
            task("Your turn: read the task", "<p>This is a task as in the exam. It does not say which tool you need.</p><p>People must see <strong>Phone:</strong> at once. Make only this word bold, with its colon. Do not change the number.</p>", r1, "Select only Phone and the colon.", [C("looks", "Phone: is bold", "Select the word and the colon.", words=["Phone:"], is_={"b": True}), C("looks", "Nothing else is bold", "The task says: only this word.", words=["555 0190", "The bike is ready on Friday."], is_={"b": False})],
                 Exp(r1).js('lk("Phone","Phone:",{b:true});', "Select Phone: and click Bold.")),
            learn("Skip, mark and come back", "<p>50 minutes go fast. Do not lose ten of them on one hard task.</p><!--term--><!--term-->", terms=[term("Mark for review"), term("Restart project")], image=img("skip-and-come-back"), remember=REM[1]),
            quiz("You are at task 6, and you do not know what to do. 30 minutes are left. What is best?", ["Mark it, and go to the next task", "Try buttons until something works", "Restart the project from the start", "Finish the exam and go home"], "The other tasks may be easy. Restart project would also delete your good answers in this project."),
            learn("Your score", "<!--term--><p>You see your score on the screen when you finish. Many test centres say that you need 700 to pass. Microsoft says that the pass score depends on the exam, so read the newest rules before you book.</p>", terms=[term("Scaled score")]),
            quiz("A friend got a score of 700. What do you know?", ["The score is 700 on a scale of 1 to 1,000", "Exactly 70% of the answers were right", "700 of the tasks were right in the exam", "Exactly 30% of the tasks were wrong"], "A scaled score is not a percentage."),
            learn("How our practice exams work", "<!--term-->" + ul("There are 20 tasks. Each one gives 1 mark. Our goal is 14 of 20.", "Press <strong>Submit</strong> when a task is ready. The page does not say if it is right.", "Open <strong>All tasks</strong> to jump to any task.", "The timer stops when you close the page. You can also turn it off.", "At the end, press <strong>Finish the exam</strong>. Then you see your marks and what to study.") + "<p>Our practice exams are not real exam questions, and 14 of 20 is our own goal. It does not promise that you pass the real exam. Each task here has its own small document, so one mistake does not spoil the next task.</p>", terms=[term("Practice exam")])),
        exam("practice-exam-a", "Practice Exam A: Nightjar Community Radio", "Do 20 tasks for a small radio station, with a timer if you like. Then see your marks for each exam area.", ["Set up the office", "The studio papers", "The programme guide", "The yearly report", "Letters and guests"], tasks_a(),
             {"type": "learn", "title": "Before you start", "exam_part": "start", "html": "<p>This exam has 5 projects with 4 tasks each. You need about 50 minutes and a quiet place.</p>" + ul("Press <strong>Submit</strong> after each task. You see your marks at the end.", "Press <strong>Mark for review</strong> if you want to look at a task again.", "Do not know a task? Press <strong>Continue</strong> and come back later.") + "<p>The passwords are for practice only. The station, the people and the numbers are made up.</p>"}, result(1)),
        exam("practice-exam-b", "Practice Exam B: Quayside Bike Repairs", "Do 20 new tasks for a bike shop, with the timer on. Then compare your marks with Practice Exam A.", ["Settings and safe files", "Prices and notes", "The look of the shop", "Reports and forms", "Orders and macros"], tasks_b(),
             {"type": "learn", "title": "Before you start", "exam_part": "start", "html": "<p>This exam works like Practice Exam A: 5 projects with 4 tasks each, and 50 minutes. The tasks are new.</p>" + ul("Did you do your wrong tasks from Exam A again? Do that first.", "Leave the timer on this time, so that it feels like the real exam.", "Our goal is 14 of 20.") + "<p>The passwords are for practice only. The shop, the people and the numbers are made up.</p>", "remember": REM[3]}, result(2)),
        work_project(),
        {**lesson("final-quiz-and-certificate", "Final Quiz and Certificate", "Ten questions about the whole course, your certificate and what to learn next.",
            quiz("Two people changed two copies of one file. Nobody used Track Changes. How do you bring the changes together?", ["Combine the two copies", "Copy one text over the other", "Encrypt both copies", "Print them and read"], "Combine shows the changes of both people in one document."),
            quiz("Everybody can read the file, but only you can save changes. What do you set?", ["A password to modify", "A password to open", "A read-only printer", "A new theme"], "A password to open also stops the readers."),
            quiz("Which pattern finds two or more spaces, with wildcards on?", ["A space and {2,}", "A space and *", "Two question marks", "^p^p"], "{2,} means two or more of the sign before it."),
            quiz("GR Heading is based on GR Base. You change the font of GR Base. What happens to GR Heading?", ["It gets the new font too, if it has no font of its own", "It never changes", "It is deleted", "It becomes a table style"], "The child takes everything that it does not set itself."),
            quiz("Your headings must follow a new theme. Which colour do they need?", ["A theme colour, such as Accent 1", "A standard colour, such as Red", "No colour", "The colour of the printer"], "Standard colours stay as they are."),
            quiz("You use the same three sentences in every letter. What saves the most time?", ["A Quick Part", "A caption", "A bookmark", "A table of figures"], "Write it once, and insert it with a few clicks."),
            quiz("You deleted a picture with its caption. The next caption still says Figure 3. What do you do?", ["Press Ctrl + A, then F9", "Type the number 2", "Delete all captions", "Close the file"], "Captions are fields. F9 counts again."),
            quiz("Which control lets people choose an answer or type their own?", ["Combo box", "Drop-down list", "Picture control", "Repeating section"], "In a drop-down list they can only choose."),
            quiz("You want to send 200 letters. What do you check first?", ["Duplicates, empty boxes and wrong fields", "The colour of the paper only", "The name of the printer", "The language of the menus"], "Find Duplicates, Preview Results and Check for Errors take two minutes."),
            quiz("A file from a stranger asks you to click Enable Content. What do you do?", ["I do not click it", "I click it quickly", "I send the file to a friend", "I change my security settings"], "Macros can do harm. Enable them only when you know who made the file and why."),
            learn("What next?", "<p>Well done! You have finished <strong>Word Expert</strong>, the last of our four Word courses. Good next steps:</p>" + ul("<strong>Do an exam again</strong> in a week: <a href=\"practice-exam-a.html\">Practice Exam A</a> or <a href=\"practice-exam-b.html\">Practice Exam B</a>. Try the tasks in real Word too.", "<a href=\"../excel-expert/index.html\"><strong>Excel Expert</strong></a>: pivot tables, dynamic arrays and macros in Excel.", "<a href=\"../access-expert/index.html\"><strong>Access Expert</strong></a>: databases, SQL and safe shared files.", "<a href=\"../powerpoint-expert/index.html\"><strong>PowerPoint Expert</strong></a>: company templates, motion and VBA for slides.") + "<p>Click <strong>Finish lesson</strong> to get your certificate.</p>", remember=REM[5])),
         "certificate": True, "certificate_text": "and completed Word Expert: safe files, wildcards, styles and themes, building blocks, indexes and sources, forms, mail merge and macros.", "certificate_note": "This is a ComputeLounge course certificate, not a Microsoft certificate."},
    ]


def notes():
    a = text_doc("Order QB-104 (see page 2)", "Order QB-7 (see page 9)", tools=("findx",), page=None)
    c = S9.d9("# Offer", "Price: ", tools=("fieldkeys",), props={"Price": "\u00a340"}, js=S9.FLD("Price", "DOCPROPERTY Price"))
    e = text_doc("! Notice", "The studio is closed today.", tools=("encrypt",))
    f = text_doc("### Bins", "Glass:  Monday", tools=("findx",), page=None)
    return [
        note("how-the-exam-works", "The exam", "<p>MO-111: <strong>50 minutes</strong>, projects and tasks in four areas.</p>", [term(k) for k in T], ["Read the whole task.", "Find the place, the name and the exact text.", "Do the task, and nothing more.", "Mark hard tasks, and come back."], EXW, ["exam-screen", "read-the-task", "skip-and-come-back"], ("A task in the style of the exam", "<p>Take away the notes in brackets, with the space before them. Use one Replace All.</p>", a, ["The task does not say wildcards.", "The pattern is \\(*\\) with a space before it."]), [("Ten minutes on one task", "The other tasks give the same marks.", "Mark it, and go on")], ("Do the task", "<p>Take away both notes with one Replace All.</p>", a, Exp(a).fx(" \\(*\\)", "", w=True)), REM[1]),
        note("practice-exam-a", "Practice Exam A", "<p>It finds your weak areas.</p>", [], ["Do all 20 tasks with no help.", "Finish the exam, and look at the marks of each area.", "Open the lessons that the result page names.", "Do the wrong tasks again."], EXW, ["exam-four-parts"], ("Words that give a hint", "<p>\u201cIt must stay a field, but it must not change.\u201d Which tool is this?</p>", c, ["Lock keeps the field and stops the update.", "Unlink would make it normal text."]), [("Looking up each answer during the exam", "You do not see what you must study.", "Look it up after the exam")], ("Do it", "<p>Lock the price.</p>", c, Exp(c).js(S9.LOCK("Price"), "Click after the price. Click Lock (Ctrl + F11).")), REM[2]),
        note("practice-exam-b", "Practice Exam B", "<p>It checks that you are ready.</p>", [], ["Wait a few days after Exam A.", "Leave the timer on.", "Compare the marks of the four areas."], EXW, ["skip-and-come-back"], ("Who can do what?", "<p>\u201cNobody can read it without a password\u201d is a password to <strong>open</strong>. \u201cOnly we can save changes\u201d is a password to <strong>modify</strong>.</p>", e, ["Read this sentence two times in the exam."]), [("Doing Exam B right after Exam A", "You remember the clicks, but not the ideas.", "Wait a few days")], ("Do it", "<p>Nobody can read this notice without the practice password <strong>red-light-20</strong>.</p>", e, Exp(e).set("Click Protect Document > Encrypt with Password. Type red-light-20 two times. Click OK.", enc={"open": "red-light-20", "mod": ""})), REM[3]),
        note("work-project", "The work project", "<p>The order of a long document.</p>", [], ["Clean the text with Replace All.", "Give it a theme and styles.", "Add captions and index entries.", "Add the sources.", "Make the lists, the header and the protection. Save."], {"path": "Ctrl + A, then F9", "note": "Update all fields before you send the file. Then look at every page one time."}, ["handbook-in-five-parts"], ("The first five minutes", "<p>Two spaces and a wrong heading style: both go away with Replace All.</p>", f, ["Clean first. Later work is easier."]), [("The index first, the text later", "The page numbers are old at once.", "Make the lists at the end")], ("Clean it", "<p>One space, and Heading 1 for the heading.</p>", f, Exp(f).fx(" {2,}", " ", w=True).fx("", "", ff="st:h3", rf="st:h1")), REM[4]),
    ]


if __name__ == "__main__":
    write_section(12, lessons())
    write_notes(12, "Section 12 Notes: Practice Exams and Certificate", "Notes for Word Expert Section 12: how the MO-111 exam works, how to use the two practice exams, and the order of a long document, with practice tasks.", notes())
