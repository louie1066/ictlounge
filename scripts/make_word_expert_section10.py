"""Builds content/word-expert/section-10.json and notes-10.json (Word Expert, Section 10 Mail Merge for Work). Run: python3 scripts/make_word_expert_section10.py
All people and addresses are made up. Checked on 26 Dec 2026: Start Mail Merge > Envelopes > Envelope Options; Edit Recipient List > Find duplicates, Find recipient; Check for Errors with its three choices and the box Invalid Merge Field; Finish & Merge > Send Email Messages
(To, Subject line, Mail format). Word gives the messages to classic Outlook; the new Outlook could not do this reliably (Microsoft's own forum answers up to 2026)."""
from word_expert_lib import *

T = {
    "Return address": "The address of the sender, at the top left of an envelope.",
    "Delivery address": "The address of the person who gets the letter.",
    "Envelope size": "The size of the paper envelope, such as DL or C5.",
    "Duplicate": "The same person two times in one list.",
    "Find Recipient": "Looks for a word in a long list and shows the record.",
    "Check for Errors": "Tests a merge before you print it.",
    "Invalid merge field": "A field in the letter that is not in the list.",
    "Merge to email": "Every person gets an e-mail and not a paper letter.",
    "Subject line": "The title of an e-mail.",
    "Mail format": "HTML keeps the look. Plain text has only the words.",
}
REM = {
    1: ["Choose the same size as your real envelope.", "The Address Block comes in the lower place, not at the top left."],
    2: ["Take the tick away from one of the two records.", "Then repair the list itself, or the duplicate comes back."],
    3: ["Check for Errors finds wrong fields, not wrong data.", "Check, then preview, then print."],
    4: ["Send one message to yourself first.", "Write a subject line. Never send an e-mail without one."],
}
term = cards(T)
ENW = {"path": "Mailings > Start Mail Merge > Envelopes", "note": "Word takes the return address from <strong>File &gt; Options &gt; Advanced &gt; General &gt; Mailing address</strong>. You can also type it on the envelope. For one single envelope, use <strong>Mailings &gt; Envelopes</strong>."}
DUW = {"path": "Mailings > Edit Recipient List > Find duplicates", "note": "<strong>Find recipient</strong> is in the same box, under <strong>Refine recipient list</strong>. On our page they are two buttons."}
CEW = {"path": "Mailings > Check for Errors", "win": "Alt + Shift + K", "note": "The first choice, Simulate the merge, prints nothing. It is the safest one."}
EMW = {"path": "Mailings > Finish & Merge > Send Email Messages", "note": "This needs <strong>classic Outlook</strong> on Windows. When we checked in December 2026, the new Outlook and the web version could not do it reliably. Word for Mac has <strong>Merge to E-Mail</strong> with Outlook for Mac."}
FF = ["Title", "First_Name", "Last_Name", "Address", "Town", "Postcode", "Email"]
RR = [["Ms", "Yuki", "Ito", "Flat A7, 3 Harbour Road", "Harbour Town", "HT1 3HR", "yuki.ito@mail.example"],
      ["Mr", "David", "Ng", "Flat B12, 3 Harbour Road", "Harbour Town", "HT1 3HR", "d.ng@mail.example"],
      ["Mrs", "Amina", "Reed", "Flat C3, 5 Harbour Road", "Harbour Town", "HT1 5HR", "amina.reed@mail.example"],
      ["Mr", "Tom", "Moss", "9 Station Street", "Harbour Town", "HT2 9SS", "tom@moss.example"]]
import copy   # noqa: E402


def L(*more, name="tenants.xlsx", rows=None, edit=()):
    r = copy.deepcopy(rows or RR) + [list(x) for x in more]
    for i, k, v in edit:
        r[i][FF.index(k)] = v
    return {name: {"f": FF[:], "r": r}}


def d10(*lines, tools=(), lists=None, linked=True, save=False, jobs=None, page=None, **more):
    lists = lists or L()
    return {"paras": [x if isinstance(x, dict) else mm(x) for x in lines], "tools": ["select", "alt", "mail", *tools, *(["save"] if save else [])], "lists": lists, "jobs": {**({"src": next(iter(lists))} if linked else {}), **(jobs or {})}, **({"save": save} if save else {}), **({"page": page} if page else {}), **more}


RET = "Gannet Row Homes\n3 Harbour Road\nHarbour Town"
ENV = lambda size, ret, omit=False: f"j.envl={json.dumps({'size': size, 'ret': ret, 'omit': omit})};go(X.envelope(p,{json.dumps(size)},{json.dumps(ret)},{json.dumps(omit)}));"   # noqa: E731
ABLOCK = lambda: "{const i=p.length-1;go(X.putAddress(p,i));}"   # noqa: E731
EC = lambda label, **is_: C("envelope", label, "Click Envelopes and look at the box.", is_=is_)   # noqa: E731
OFF = lambda *n: {"off": list(n)}   # noqa: E731
BAD = lambda **kw: C("no_bad_fields", "All the fields are in the list" + (", and you checked it" if kw.get("checked") else ""), "Click Check for Errors.", **kw)   # noqa: E731
SWAP = lambda a, b: f"go(X.swapField(p,{json.dumps(a)},{json.dumps(b)}));"   # noqa: E731


def lessons():
    out = []
    E = ("envelope", "blocks")
    a2 = d10("", tools=E)
    a5 = {**d10("", tools=E), **{}}
    a5 = engine(a5, ENV("c6", "", True) + ABLOCK())
    a6 = d10("", tools=E, linked=False, save=sv("Envelopes"))
    out.append(lesson("envelopes", "Envelopes", "Print the address of every person on an envelope.",
        intro("200 letters, and now?", "<p>The letters are printed. Now somebody writes 200 addresses by hand? No. The list is there already. Word can use it for <strong>envelopes</strong>, too.</p>", [term("Return address"), term("Delivery address"), term("Envelope size")], "envelope-parts", ENW),
        quiz("Where is the delivery address on an envelope?", ["In the lower half, right of the middle", "At the top left", "On the back", "Under the stamp"], "At the top left is the address of the sender."),
        learn("Four envelopes", ol("Click <strong>Envelopes</strong>. Size: <strong>DL</strong>. Return address: Gannet Row Homes, 3 Harbour Road, Harbour Town (three lines). Click <strong>OK</strong>.", "The cursor is in the lower place. Click <strong>Address Block</strong>.", "Click <strong>Preview Results</strong> and look at all the envelopes."), doc=a2, cheat=cheat(("DL", "11 x 22 cm, for a letter folded two times"), ("C5", "16.2 x 22.9 cm, for A4 folded one time"), ("Omit", "No return address")), remember=REM[1]),
        predict("Your envelopes have the name of the company printed at the top left already. What do you do?", ["Tick Omit", "Type it again", "Use another list", "Choose C6"], "Then Word leaves this place empty."),
        fill("Complete the sentences.", ["The sender: the [[return]] address", "The person who gets it: the [[delivery]] address", "One field for the whole address: Address [[Block]]"], ["footer", "Line"], "You know the Address Block from letters."),
        task("Find the mistake: the envelope is too small", "<p>The real envelopes are <strong>DL</strong>. Tom chose C6, and there is no return address.</p>" + ol("Click <strong>Envelopes</strong> again. Size: <strong>DL</strong>.", "Take the tick away from <strong>Omit</strong>. Return address, in three lines: <strong>Gannet Row Homes</strong>, <strong>3 Harbour Road</strong>, <strong>Harbour Town</strong>.") , a5, "The Address Block stays when you change the size.", [EC("The envelope is DL, with the return address", size="dl", ret=RET), CODE("The Address Block is still there", "Click in the lower place, then Address Block.", "ADDRESSBLOCK")],
             Exp(a5).js(ENV("dl", RET), "Click Envelopes. Size: DL. Take the tick away from Omit. Return address: Gannet Row Homes, 3 Harbour Road, Harbour Town. Click OK.")),
        task("Your turn: envelopes for the tenants", ol("Select the list <strong>tenants.xlsx</strong>.", "Envelope <strong>C5</strong>, with the same return address of Gannet Row Homes.", "Address Block in the lower place.", "Make the finished envelopes. Save them as <strong>ENVELOPES</strong> in <strong>Shared</strong>."), a6, "Finish & Merge > Edit Individual Documents. Then Save As, with the envelopes in front.", [LINKED("tenants.xlsx"), EC("The envelope is C5, with the return address", size="c5", ret=RET), CODE("The Address Block is there", "Click in the lower place, then Address Block.", "ADDRESSBLOCK"), MERGED("ENVELOPES", "Shared")],
             Exp(a6).link("tenants.xlsx").js(ENV("c5", RET), "Click Envelopes. Size: C5. Return address: Gannet Row Homes, 3 Harbour Road, Harbour Town. Click OK.").js(ABLOCK(), "Click Address Block.").merge("ENVELOPES", "Shared"))))

    LET = ["Dear [[First_Name]],", "The water is off on Monday, from 9:00 to 12:00.", "Gannet Row Homes"]
    TWICE = L(["", "Yuki", "Ito", "Flat 7, Harbour Road", "Harbour Town", "", "yuki.ito@mail.example"], ["Mr", "Tom", "Moss", "12 Mill Lane", "Harbour Town", "HT3 1ML", "t.moss@office.example"], ["Ms", "Sara", "Lind", "Flat D4, 5 Harbour Road", "Harbour Town", "HT1 5HR", "sara@lind.example"])
    R_ = ("recip", "editlist", "refine")
    b2, b5, b6 = d10(*LET, tools=R_, lists=TWICE), d10(*LET, tools=R_, lists=TWICE), d10(*LET, tools=R_, lists=L(["Mrs", "Amina", "Reed", "Flat C3, 5 Harbour Road", "Harbour Town", "HT1 5HR", "amina.reed@mail.example"], ["Ms", "Sara", "Lind", "Flat D4, 5 Harbour Road", "Harbour Town", "HT1 5HR", "sara@lind.example"]))
    out.append(lesson("long-lists-duplicates-and-find", "Long Lists: Find Duplicates and Find a Recipient", "Send one letter to each person, and find anybody in a second.",
        intro("Ms Ito gets everything twice", "<p>Our list has 600 names. Ms Ito is in it two times: once with \u201cFlat A7\u201d and once with \u201cFlat 7\u201d. She gets two letters and thinks: they do not know who I am. <strong>Find Duplicates</strong> shows such pairs.</p>", [term("Duplicate"), term("Find Recipient")], "find-duplicates", DUW),
        quiz("Two records are both \u201cTom Moss\u201d, but the addresses are different. What do you do first?", ["Find out if they are two people", "Delete both", "Delete the second one", "Nothing"], "A father and a son can have the same name."),
        learn("Look for pairs", ol("Click <strong>Find Duplicates</strong>. There are two groups.", "Group 1: Yuki Ito is one person. Take the tick away from the record without a postcode. Leave the two Tom Mosses. Click <strong>OK</strong>.", "Click <strong>Find Recipient</strong>. Type <strong>Lind</strong>. Click <strong>Find Next</strong>."), doc=b2, cheat=cheat(("Find Duplicates", "The same person two times"), ("Find Recipient", "Look for a word in the list"), ("Tick", "This person gets a letter")), remember=REM[2]),
        predict("You take away the tick from a duplicate. Next month you use the same Excel file for another letter. Is the duplicate back?", ["Yes, the file did not change", "No, it is deleted", "Only in Excel", "Only on Mondays"], "The tick belongs to this letter. The file has both records."),
        fill("Complete the sentences.", ["The same person two times: a [[duplicate]]", "Look for one name: Find [[Recipient]]", "No letter for this record: take away the [[tick]]"], ["field", "Merge"], "Both buttons are for long lists."),
        task("Find the mistake: too many ticks gone", "<p>The two <strong>Tom Moss</strong> records are two people: father and son. <strong>Yuki Ito</strong> is one person.</p>" + ol("Leave only one record of Yuki Ito: the one <strong>with the postcode</strong>.", "Both Tom Mosses get a letter."), {**b5, "jobs": {**b5["jobs"], "rec": {"off": [3]}}}, "Somebody took the tick away from the wrong person.", [C("who", "Six people get a letter, and Yuki Ito gets only one", "Click Find Duplicates and look at the ticks.", key="Postcode", is_=["HT1 3HR", "HT1 3HR", "HT1 5HR", "HT2 9SS", "HT3 1ML", "HT1 5HR"])],
             Exp({**b5, "jobs": {**b5["jobs"], "rec": {"off": [3]}}}).rec("Click Find Duplicates. Yuki Ito: take the tick away from the record without a postcode. Tom Moss: tick both. Click OK.", off=[4])),
        task("Your turn: clean the list", ol("Find the duplicate. Only <strong>one</strong> of the two records gets a letter.", "Use <strong>Find Recipient</strong> to find the word <strong>Lind</strong>. Which flat does she live in? Then correct her flat in the list: it is <strong>Flat D5, 5 Harbour Road</strong>."), b6, "To change the list: Edit Recipient List > Edit.", [C("who", "Five people get a letter, and Amina Reed gets only one", "Click Find Duplicates and take away one tick.", is_=["Yuki", "David", "Amina", "Tom", "Sara"]), ST("found", "You looked for Lind", "Use Find Recipient.", has=["lind"]), LIST("Sara Lind lives in Flat D5", "Click Edit Recipient List > Edit.", at=[["Sara", "Address", "Flat D5, 5 Harbour Road"]])],
             Exp(b6).cell(5, "Address", "Flat D5, 5 Harbour Road", "Click Find Recipient. Type Lind. Click Find Next: it is record 6. Click Edit Recipient List > Edit. Change her address to Flat D5, 5 Harbour Road. Click OK.").set(None, found=["lind"]).rec("Click Find Duplicates. Take the tick away from one of the two records of Amina Reed. Click OK.", off=[4]))))

    K_ = ("recip", "editlist", "mmcheck")
    W1 = ["Dear [[First_Name]],", "Your flat: [[Address]]", "Postcode: [[Postcode]]", "We come on Monday."]
    c2 = d10("Dear [[Fristname]],", *W1[1:], tools=K_)
    c5 = d10("Dear [[Title]] [[Surname]],", *W1[1:], tools=K_)
    c6 = d10("Dear [[First_Name]],", "Your flat: [[Adress]]", W1[2], W1[3], tools=K_, lists=L(edit=[(3, "Postcode", "")]))
    out.append(lesson("check-for-errors", "Check for Errors before You Print", "Find the mistake on the screen, and not on 200 sheets of paper.",
        intro("\u201cDear \u00abFristname\u00bb\u201d", "<p>Somebody changed a field name in the Excel file. The letter still has the old name. Word stops in the middle of the merge, or it prints nonsense. <strong>Check for Errors</strong> makes a test first. Nothing is printed.</p>", [term("Check for Errors"), term("Invalid merge field")], "check-for-errors", CEW),
        quiz("Which mistake does Check for Errors <strong>not</strong> find?".replace("<strong>", "").replace("</strong>", ""), ["An empty postcode", "A field that is not in the list", "A field with an old name", "A wrong field name"], "For Word, an empty cell is not an error. You must look at the letters."),
        learn("Test it", ol("Click <strong>Check for Errors</strong>. Choose <strong>Simulate the merge</strong>. Click <strong>OK</strong>.", "Word shows the field <strong>Fristname</strong>. Choose <strong>First_Name</strong> from the list. Click <strong>OK</strong>.", "Click <strong>Check for Errors</strong> again. Now there is no error.", "Click <strong>Preview Results</strong> and look at each letter."), doc=c2, cheat=cheat(("Simulate the merge", "A test, without printing"), ("Invalid Merge Field", "Choose the right field, or remove it"), ("Preview Results", "For mistakes in the data")), remember=REM[3]),
        predict("Check for Errors says: No mail merge errors have been found. Can you print now?", ["First preview the letters", "Yes, everything is right", "No, never", "Only in black"], "The data can still be wrong or empty."),
        fill("Complete the sentences.", ["The safest choice: [[Simulate]] the merge", "The field is not in the list: [[Invalid]] Merge Field", "For wrong data: [[Preview]] Results"], ["Delete", "Print"], "Both checks together take two minutes."),
        task("Find the mistake: a field with an old name", "<p>In the list, the field <strong>Surname</strong> has the name <strong>Last_Name</strong> now. Repair the letter with Check for Errors. Then check again.</p>", c5, "Two times: once to repair, once to be sure.", [BAD(checked=True), CODE("The letter has the field Last_Name", "Choose Last_Name in the box.", "MERGEFIELD Last_Name"), LETTER("Yuki", "Dear Ms Ito,")],
             Exp(c5).js(SWAP("Surname", "Last_Name"), "Click Check for Errors. Click OK. Choose Last_Name. Click OK.").set("Click Check for Errors again. Click OK. There is no error.", chkok=True)),
        task("Your turn: two kinds of mistakes", ol("Repair the wrong field with <strong>Check for Errors</strong>, and check again.", "One person has an <strong>empty postcode</strong>. Find it with Preview Results. The right postcode is <strong>HT2 9SS</strong>. Correct the list."), c6, "Edit Recipient List > Edit changes the list.", [BAD(checked=True), LIST("The postcode of Tom Moss is right", "Click Edit Recipient List > Edit.", at=[["Tom", "Postcode", "HT2 9SS"]]), LETTER("Tom", "Your flat: 9 Station Street", "Postcode: HT2 9SS")],
             Exp(c6).js(SWAP("Adress", "Address"), "Click Check for Errors. Click OK. Choose Address. Click OK.").set("Click Check for Errors again. Click OK. There is no error.", chkok=True).cell(3, "Postcode", "HT2 9SS", "Click Preview Results and look at each letter. Click Edit Recipient List > Edit. Type the postcode HT2 9SS for Tom Moss. Click OK."))))

    M_ = ("recip", "editlist", "mmmail")
    e2, e5, e6 = d10(*LET, tools=M_), d10(*LET, tools=M_, jobs={"mail": {"to": "First_Name", "sub": "", "fmt": "text"}}), d10(*LET, tools=M_, lists=L(edit=[(1, "Email", "d.ng.mail.example")]))
    ML = lambda label, n=None, **is_: C("mailed", label, "Click Send Email Messages.", is_=is_, **({"n": n} if n else {}))   # noqa: E731
    out.append(lesson("merge-to-email", "Merge to Email *", "Send a personal e-mail to everybody in the list.",
        intro("No paper, no stamps", BEYOND + "<p>The water is off tomorrow. A paper letter is too slow. Word can send the same letter as an <strong>e-mail</strong>: every person gets a message with the right name. The list needs a field with the e-mail addresses.</p>", [term("Merge to email"), term("Subject line"), term("Mail format")], "merge-to-email", EMW),
        quiz("Which field do you choose in the box <strong>To</strong>?".replace("<strong>", "").replace("</strong>", ""), ["The field with the e-mail addresses", "The first name", "The town", "The subject"], "In our list, its name is Email."),
        learn("Fill the Outbox", ol("Click <strong>Send Email Messages</strong>. To: <strong>Email</strong>.", "Subject line: <strong>No water on Monday</strong>. Mail format: <strong>HTML</strong>. Click <strong>OK</strong>.", "Look at the messages in the Outbox. On our page, nothing is sent."), doc=e2, cheat=cheat(("To", "The field with the e-mail addresses"), ("Subject line", "The title of the message"), ("HTML", "Keeps colours, bold and tables")), remember=REM[4]),
        inword("In Word: one message to yourself", "<p>This needs classic Outlook on Windows.</p>", ["Make a new list with <strong>one</strong> record: your own name and your own e-mail address.", "Write a short letter with your first name as a merge field.", "Click <strong>Finish &amp; Merge &gt; Send Email Messages</strong>. Choose the field, type a subject line, and click <strong>OK</strong>.", "Open Outlook. Look at the message in your Inbox."], "one message with your own name in it."),
        real("Did you try it in Word? What was in the message?", ["My name, not the name of the field", "The code { MERGEFIELD }", "The names of all the people", "I did not try it, and I read the steps"], "Word puts in the data before it gives the message to Outlook. If you did not try it, that is fine."),
        predict("You send 300 messages with a mistake in the time. Can you take them back with Undo?", ["No", "Yes", "Yes, for one hour", "Only in Word"], "Sent is sent. So make a test first."),
        fill("Complete the sentences.", ["Finish & Merge > Send [[Email]] Messages", "The title of the message: the [[subject]] line", "The format that keeps the look: [[HTML]]"], ["Print", "Plain"], "Plain text loses bold and colours."),
        task("Find the mistake: a message to \u201cYuki\u201d", "<p>Tom merged to e-mail. The messages go to the <strong>first names</strong>, the subject line is empty, and the format is plain text. Do it again:</p>" + ol("To: the field with the addresses.", "Subject line: <strong>No water on Monday</strong>", "Mail format: <strong>HTML</strong>"), e5, "Click Send Email Messages. The box shows the old settings.", [ML("The messages are right", to="Email", sub="No water on Monday", fmt="html")],
             Exp(e5).set("Click Send Email Messages. To: Email. Subject line: No water on Monday. Mail format: HTML. Click OK.", mail={"to": "Email", "sub": "No water on Monday", "fmt": "html"})),
        task("Your turn: one address is wrong", ol("Send the messages: field <strong>Email</strong>, subject line <strong>Water</strong>, HTML. Word (on our page) finds a problem.", "Find the wrong address and correct it: <strong>d.ng@mail.example</strong>.", "Send again."), e6, "Every e-mail address has one @.", [LIST("The address of Mr Ng is right", "Click Edit Recipient List > Edit.", at=[["David", "Email", "d.ng@mail.example"]]), ML("All four messages can go out", n=4, to="Email", sub="Water", fmt="html")],
             Exp(e6).cell(1, "Email", "d.ng@mail.example", "Click Edit Recipient List > Edit. The e-mail address of David Ng has no @. Type d.ng@mail.example. Click OK.").set("Click Send Email Messages. To: Email. Subject line: Water. Mail format: HTML. Click OK.", mail={"to": "Email", "sub": "Water", "fmt": "html"}))))

    PR = [["Ms", "Olga", "Lind", "8 Mill Lane", "Little Marrow", "LM5 8ML", "olga@lind.example"], ["Mr", "Kenji", "Sato", "14 Bridge Street", "Little Marrow", "LM5 1BS", "kenji@sato.example"], ["Mrs", "Rosa", "Pinto", "2 Church Row", "Westhaven", "WH2 2CR", "rosa.pinto@mail.example"],
          ["", "Kenji", "Sato", "14 Bridge St", "", "", ""], ["Dr", "Ivan", "Hart", "21 Quay Street", "Westhaven", "", "ivan.hart@mail.example"]]
    P_ = ("recip", "editlist", "blocks", "refine", "mmcheck", "envelope")
    PRET = "Old Mill Puppet Theatre\n1 Mill Lane\nLittle Marrow"
    h = d10("Dear [[Firstname]] [[Last_Name]],", tools=P_, lists=L(name="puppet-theatre-friends.xlsx", rows=PR), save=sv("Envelopes"))
    sol = Exp(h).js(SWAP("Firstname", "First_Name"), "Click Check for Errors. Click OK. Choose First_Name. Click OK.").set("Click Check for Errors again. Click OK. There is no error.", chkok=True).cell(4, "Postcode", "WH2 1QS", "Click Edit Recipient List > Edit. Type the postcode WH2 1QS for Ivan Hart. Click OK.").rec("Click Find Duplicates. Take the tick away from the second record of Kenji Sato. Click OK.", off=[3]) \
        .js("{" + ENV("dl", PRET) + "p=W.startParas({paras:p.slice(0,-1).concat([{t:'',f:p[p.length-1].f}]),styles:p.styles});}" + ABLOCK(), "Click Envelopes. Size: DL. Return address: Old Mill Puppet Theatre, 1 Mill Lane, Little Marrow. Click OK. Delete the two old fields in the lower place. Click Address Block.").merge("THEATRE ENVELOPES", "Shared")
    out.append(lesson("section-10-quiz-and-project", "Quiz and Project: Old Mill Puppet Theatre", "Six quick questions, then you prepare envelopes for the friends of a theatre.",
        quiz("What stands at the top left of an envelope?", ["The return address", "The delivery address", "The stamp", "The subject line"], "If the letter cannot be delivered, it comes back to this address."),
        true_false("Taking away a tick deletes the record in the Excel file.", False, "It only leaves this person out of this merge."),
        quiz("The letter shows \u00abFristname\u00bb. What is wrong?", ["The field is not in the list", "The printer is empty", "The list is not sorted", "The postcode is missing"], "Check for Errors finds it."),
        true_false("Check for Errors finds an empty postcode.", False, "Look at the letters with Preview Results."),
        quiz("You need one name in a list of 600. What do you use?", ["Find Recipient", "Find Duplicates", "Check for Errors", "Address Block"], "Type a word, and Word shows the record."),
        quiz("What do you do before you send 300 e-mails?", ["Send one to yourself", "Print them", "Delete the list", "Turn off Outlook"], "There is no Undo for sent messages."),
        {**task("Project: envelopes for the friends of the theatre", "<p><strong>14 marks.</strong> The page has the first line of a letter. You test the list with it, and then you make envelopes.</p>" + ol("Click <strong>Check for Errors</strong>, repair the field, and check again. (2)", "Ivan Hart has no postcode. It is <strong>WH2 1QS</strong>. Correct the list. (2)", "<strong>Kenji Sato</strong> is one person. Leave only the complete record. (2)", "Make the page an envelope: <strong>DL</strong>, return address in three lines: <strong>Old Mill Puppet Theatre</strong>, <strong>1 Mill Lane</strong>, <strong>Little Marrow</strong>. (3)", "The lower place has the two old fields. Delete them and put in the <strong>Address Block</strong>. (2)", "Make the finished envelopes and save them as <strong>THEATRE ENVELOPES</strong> in <strong>Shared</strong>. (3)"),
             h, "First the list, then the envelope. Click behind the old fields and press Backspace.", [LIST("Ivan Hart has the right postcode", "Click Edit Recipient List > Edit.", at=[["Ivan", "Postcode", "WH2 1QS"]]), WHO(["Olga", "Kenji", "Rosa", "Ivan"], "Four people get an envelope", "Click Find Duplicates."), C("who", "It is the complete record of Kenji Sato", "Take the tick away from the record without a town.", key="Postcode", is_=["LM5 8ML", "LM5 1BS", "WH2 2CR", "WH2 1QS"]), BAD(checked=True), EC("The envelope is DL, with the return address", size="dl", ret=PRET), CODE("The Address Block is there", "Click in the lower place, then Address Block.", "ADDRESSBLOCK"), C("code", "The old fields are gone", "Click behind them and press Backspace.", has=["Last_Name"], none=True), MERGED("THEATRE ENVELOPES", "Shared")], sol)},
        learn("What you can do now", "<p>You print envelopes, clean long lists, and test a merge before it costs paper.</p><p>Next: macros. Word does the boring steps for you.</p>", word=tip("a list", "Look at the list before you look at the letter. Duplicates and empty cells are hidden there on purpose."))))
    return out


def notes():
    a = d10("", tools=("envelope", "blocks"))
    b = d10("Dear [[First_Name]],", tools=("recip", "refine"), lists=L(["", "Yuki", "Ito", "Flat 7", "", "", ""]))
    c = d10("Dear [[Fristname]],", tools=("mmcheck",))
    e = d10("Dear [[First_Name]],", "No water on Monday.", tools=("mmmail",))
    return [
        note("envelopes", "Envelopes", "<p>The same list, on another paper.</p>", [term("Return address"), term("Delivery address"), term("Envelope size")], ["Click <strong>Start Mail Merge &gt; Envelopes</strong>.", "Choose the size and type the return address.", "Click <strong>Address Block</strong> in the lower place."], ENW, ["envelope-parts"], ("DL envelopes", "<p>Size DL, return address: <strong>Gannet Row Homes</strong>. Then the Address Block.</p>", a, ["Each person gets one envelope."]), [("The wrong size", "The address is in the wrong place.", "Measure the real envelope")], ("Make them", "<p>Do the example.</p>", a, Exp(a).js(ENV("dl", "Gannet Row Homes") + ABLOCK(), "Envelopes > DL > Gannet Row Homes > OK. Address Block.")), REM[1]),
        note("long-lists-duplicates-and-find", "Duplicates", "<p>The same person two times.</p>", [term("Duplicate"), term("Find Recipient")], ["Click <strong>Edit Recipient List &gt; Find duplicates</strong>.", "Take the tick away from one record."], DUW, ["find-duplicates"], ("Yuki Ito", "<p>Take away the record without a postcode.</p>", b, ["Four people get a letter."]), [("Deleting too fast", "Two people can have the same name.", "Look at the address")], ("Clean it", "<p>Do the example.</p>", b, Exp(b).rec("Find Duplicates > take away the second tick > OK.", off=[4])), REM[2]),
        note("check-for-errors", "Check for Errors", "<p>A test before you print.</p>", [term("Check for Errors"), term("Invalid merge field")], ["Click <strong>Check for Errors</strong>.", "Choose <strong>Simulate the merge</strong>.", "Repair the field. Check again."], CEW, ["check-for-errors"], ("Fristname", "<p>Repair the field.</p>", c, ["Then preview the letters."]), [("Printing at once", "200 wrong letters.", "Check, preview, print")], ("Repair it", "<p>Do the example.</p>", c, Exp(c).js(SWAP("Fristname", "First_Name"), "Check for Errors > First_Name > OK.").set(None, chkok=True)), REM[3]),
        note("merge-to-email", "Merge to email *", "<p>A personal message for everybody.</p>", [term("Merge to email"), term("Subject line"), term("Mail format")], ["Click <strong>Finish &amp; Merge &gt; Send Email Messages</strong>.", "Choose the field with the addresses.", "Type a subject line."], EMW, ["merge-to-email"], ("No water", "<p>To: Email. Subject line: <strong>Water</strong>. HTML.</p>", e, ["On our page nothing is sent."]), [("No subject line", "People think it is spam.", "Write a clear one")], ("Fill the Outbox", "<p>Do the example.</p>", e, Exp(e).set("Send Email Messages > Email > Water > HTML > OK.", mail={"to": "Email", "sub": "Water", "fmt": "html"})), REM[4]),
    ]


if __name__ == "__main__":
    write_section(10, lessons())
    write_notes(10, "Section 10 Notes: Mail Merge for Work", "Notes for Word Expert Section 10: envelopes, duplicates, finding a recipient, checking for errors and merging to e-mail, with practice tasks.", notes())
