"""Section 10 of PowerPoint Advanced (Share, Check and Protect): section-10.json and notes-10.json. Run: python3 scripts/make_powerpoint_advanced_section10.py"""
from powerpoint_advanced_lib import SAVE_IN, Section, adv, box, chk, deck, fill, first, learn, only, practice, q, saved, sol, task, tip

T = {
    "Comment": "A note for the people who work on the file. It is not in the slide show.", "Reply": "An answer under a comment.",
    "Thread": "A comment with all its replies.", "Resolve": "Marks a thread as done. You can still read it.",
    "Properties": "Facts about the file, such as the title and the author.", "Document Inspector": "Looks for hidden information in your file.",
    "Password to open": "Without it, nobody can see the file.", "Password to modify": "Without it, people can read the file, but not change it.",
    "Mark as Final": "A sign that says: this file is finished.", "Read-only": "You can read it, but you cannot save changes in it.",
    "PowerPoint Show": "A file that opens as a slide show. It ends in .ppsx.", "Outline/RTF": "A file with only the words of your slides.",
}
REM = {
    1: ["Write one question in each comment.", "Comments never show in the slide show."],
    2: ["Resolve a thread when the job is done.", "Delete all comments before you share the file."],
    3: ["Save a copy before you inspect.", "Check for comments, notes and your name."],
    4: ["If you forget the password, nobody can open the file.", "Never send the password in the same email as the file."],
    5: ["Mark as Final is a sign, not a lock.", "Only a password really protects the file."],
    6: ["Use .ppsx for a show, .mp4 for a video and .pdf for paper.", "Always keep the .pptx file too."],
}
CM = box("Review > New Comment", "Click the object or the word first. Then type and click the arrow to post it. With <strong>@</strong> and a name, the person gets an email, if the file is in the cloud.", win="Ctrl + Alt + M")
RS = box("Review > Comments", "The three dots next to a comment have <strong>Resolve thread</strong> and <strong>Delete thread</strong>. <strong>Previous</strong> and <strong>Next</strong> jump from comment to comment. The small arrow under <strong>Delete</strong> can delete all comments in the presentation.")
IN = box("File > Info > Check for Issues > Inspect Document", "Save first. Tick what it should look for and click <strong>Inspect</strong>. Then click <strong>Remove All</strong> next to each result. The properties are on the right side of the page <strong>Info</strong>.")
PW = box("File > Info > Protect Presentation > Encrypt with Password", "This is the password to open. For both passwords: <strong>File</strong> &gt; <strong>Save As</strong>, then <strong>Tools</strong> next to the button Save, and <strong>General Options</strong>. To take a password away, empty the box.")
PR = box("File > Info > Protect Presentation", "Choose <strong>Mark as Final</strong> or <strong>Always Open Read-Only</strong>. Click it again to turn it off.")
FT = box("File > Save As > Save as type", "For a video, <strong>File</strong> &gt; <strong>Export</strong> &gt; <strong>Create a Video</strong> has more choices. When you save as .png or .jpg, PowerPoint asks: <strong>All Slides</strong> or <strong>Just This One</strong>.")
S = Section(10, "Share, Check and Protect", "Detailed notes for PowerPoint Advanced Section 10: comments and replies, the Document Inspector, passwords, Mark as Final and other file types.", T, REM)


def ct(title, *body, **kw):
    return {"layout": "content", "title": title, "body": list(body), **kw}


def cm(a, t, *r, **k):   # a comment: author, words, replies as (author, words), done=True
    return {"a": a, "t": t, **({"r": [{"a": x, "t": y} for x, y in r]} if r else {}), **k}


def com(label, n=None, **kw):
    return chk("comment", label, "{got}.", **({"slide": n} if n else {}), **kw)


TOUR = [first("A night at the aquarium", "For families"), ct("What to bring", "A sleeping bag", "A torch"), ct("When we start", "Friday at 6 in the evening"), ct("What it costs", "30 for adults, 15 for children")]
Q2 = cm("Mia", "Do people need food too?")
Q4 = cm("Omar", "Is breakfast in the price?")


def tour(two=None, three=None, four=None):
    return [s if not c else {**s, "ad": {"cm": c}} for s, c in zip(TOUR, (None, two, three, four))]


TL = sol(TOUR)
CO = ["comments"]
S.lesson("comment-on-a-presentation", "Comment on a Presentation", "Ask questions and answer them right on the slide.", [
    learn("Talk about the slide", "<p>Mia reads your slides and has a question. She could write a long email: on slide 2, on the left, under the title. Or she puts a comment right there. You see at once what she means.</p>", terms=["Comment", "Reply"], img="comment-and-reply", box=CM),
    q("You start the slide show. What do people see of the comments?", ["Nothing", "Small yellow signs", "All the words", "Only the names"], "Comments are for the people who work on the file."),
    learn("Answer Mia", "<p>Try it: open slide 2 and click <strong>Comments</strong>. Write a reply to Mia. Then open slide 3 and post a new comment.</p>", deck=deck(*tour([Q2]), adv=CO, at=2), after="<p>On this page, your name is <strong>You</strong>. In PowerPoint, it is the name of your account.</p>", rem=True),
    q("Which comment helps the most?", ["Friday or Saturday? The poster says Saturday.", "Wrong!", "I do not like it.", "Please make it better."], "It says what the problem is, and where you found it. Then it is easy to repair."),
    fill("Complete the sentences.", ["A note for the team: a [[comment]]", "An answer to it: a [[reply]]", "The tab is called [[Review]].", "In the show, they are [[hidden]]."], ["Design", "printed"], "One comment, one question. Then nobody forgets the second one."),
    task("Find the mistake: a question with no answer", "<p>Omar asked something on slide 4 three days ago. Nobody answered.</p><ol><li>Reply to Omar. Your answer must have the word <strong>breakfast</strong>.</li></ol>", deck(*tour(None, None, [Q4]), adv=CO), [com("Omar has an answer with the word breakfast", 4, by="Omar", reply=["breakfast"])], [*TL, "[Reply to comment 1, slide 4: Yes, breakfast is in the price]"], "Open slide 4. Type in the box Reply under the comment of Omar."),
    task("Your turn: check the slides of a friend", "<ol><li>Slide 3: post a comment. Ask when the night ends. Use the word <strong>end</strong>.</li><li>Slide 2: reply to Mia. Use the word <strong>food</strong>.</li><li>Save as <strong>family-night</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*tour([Q2]), adv=CO, save=SAVE_IN), [com("Slide 3 has your question", 3, by="You", has=["end"]), com("Mia has an answer with the word food", 2, by="Mia", reply=["food"]), saved("family-night")],
         [*TL, "[Comment, slide 3: When does the night end?]", "[Reply to comment 1, slide 2: No, we have food for everybody]", "[Save as family-night in Level 3]"], "A comment goes on the slide that is open. So open slide 3 first.", tip=tip("comment or note?", "The <strong>notes</strong> are for the speaker. <strong>Comments</strong> are for the team. A task that says comment does not mean the box under the slide.")),
], {"intro": "<p>A comment is a question or an idea about one place on a slide. Others can reply to it.</p>", "steps": ["Click the word or the object.", "Choose <strong>Review</strong> &gt; <strong>New Comment</strong>.", "Type one clear question and post it.", "To answer, click <strong>Reply</strong>."], "box": CM, "img": "comment-and-reply",
    "example": ("Two comments", "<p>Read them and write a reply.</p>", deck(*tour([cm("Mia", "Do people need food too?", ("Omar", "I think we have soup."))], None, [Q4]), adv=CO, at=2), ["The yellow sign shows how many there are.", "Omar has answered Mia.", "Slide 4 has one more question."]),
    "wrong": ("Typing questions in red on the slide", "They can stay there, and then everybody sees them in the show.", "Use a comment"),
    "practice": [practice("Easy", "Do what Mia says", "<p>Mia writes: <em>Add food to the list.</em> Add the bullet <strong>Food for the evening</strong> at the end of slide 2.</p>", deck(*tour([cm("Mia", "Add food to the list.")]), adv=CO, tools=["text"], at=2), deck(TOUR[0], {**ct("What to bring", "A sleeping bag", "A torch", "Food for the evening"), "ad": {"cm": [cm("Mia", "Add food to the list.")]}}, *TOUR[2:]), "<p>In the next lesson you learn how to close her comment.</p>"),
                 practice("Medium", "Friday or Saturday?", "<p>Omar writes: <em>The poster says Saturday.</em> Correct slide 3: <strong>Saturday at 6 in the evening</strong>.</p>", deck(*tour(None, [cm("Omar", "The poster says Saturday.")]), adv=CO, tools=["text"], at=3), deck(*TOUR[:2], {**ct("When we start", "Saturday at 6 in the evening"), "ad": {"cm": [cm("Omar", "The poster says Saturday.")]}}, TOUR[3]), "<p>A good comment tells you where the right answer is.</p>")]})

S.lesson("resolve-and-delete-comments", "Resolve and Delete Comments", "Close the questions that are done, and clean the file.", [
    learn("Done, but not gone", "<p>You added the food to the list. Mia should see that her question is closed. Resolve the thread. It turns grey, but everybody can still read it. Before you send the file to other people, delete all the comments.</p>", terms=["Thread", "Resolve"], img="reply-resolve-delete", box=RS),
    q("The job is done, but the team may want to read the talk again next week. What do you do?", ["Resolve the thread", "Delete the thread", "Delete the slide", "Write a new comment"], "A resolved thread is closed, but you can open it again."),
    learn("From comment to comment", "<p>Try it: click <strong>Next</strong> to jump to a slide with a comment. Resolve one thread and delete another one. What happens to the yellow sign?</p>", deck=deck(*tour([Q2], [cm("Omar", "The poster says Saturday.", ("Mia", "The poster was wrong."))], [Q4]), adv=CO), rem=True),
    q("You resolve all the comments and send the file to a newspaper. Can they read the comments?", ["Yes, because resolved is not deleted", "No, they are gone", "Only the names", "Only with a password"], "Resolved threads stay in the file. Delete them before you share it.", title="Predict the result"),
    fill("Which one?", ["Closed, not gone: [[resolve]]", "Gone: [[delete]]", "Jump to another one: [[Next]]", "Comment and replies: a [[thread]]"], ["Print", "Crop"], "While you work together, resolve. At the end, delete."),
    task("Find the mistake: the wrong one is closed", "<p>The question of <strong>Mia</strong> has no answer yet, but her thread is done with. The question of <strong>Omar</strong> has an answer, and it is still open.</p><ol><li>Reopen the thread of <strong>Mia</strong> on slide 2.</li><li>Resolve the thread of <strong>Omar</strong> on slide 4.</li></ol>", deck(*tour([{**Q2, "done": True}], None, [cm("Omar", "Is breakfast in the price?", ("Mia", "Yes, it is."))]), adv=CO), [com("The thread of Mia is open", 2, by="Mia", done=False), com("The thread of Omar is resolved", 4, by="Omar", done=True)],
         [*TL, "[Reopen comment 1, slide 2]", "[Resolve comment 1, slide 4]"], "A resolved thread has the button Reopen."),
    task("Your turn: close and clean", "<ol><li>Slide 2: <strong>resolve</strong> the thread of Mia.</li><li>Slide 3: <strong>delete</strong> the thread of Omar. It is only a joke.</li><li>Leave slide 4 as it is.</li><li>Save as <strong>checked-night</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*tour([cm("Mia", "Do people need food too?", ("You", "No, we have soup."))], [cm("Omar", "I will bring my shark!")], [cm("Ana", "Can we have a price for groups?")]), adv=CO, save=SAVE_IN), [com("The thread of Mia is resolved", 2, by="Mia", done=True), com("Slide 3 has no comments", 3, count=0), com("The question of Ana is still open", 4, by="Ana", done=False), saved("checked-night")],
         [*TL, "[Resolve comment 1, slide 2]", "[Delete comment 1, slide 3]", "[Save as checked-night in Level 3]"], "Use Next to go to the slides with comments.", tip=tip("one or all", "Delete has a list: <strong>Delete</strong>, <strong>Delete All Comments on This Slide</strong> and <strong>Delete All Comments in This Presentation</strong>. Read the task before you choose.")),
], {"intro": "<p>Resolve closes a thread. Delete takes it away for ever.</p>", "steps": ["Choose <strong>Review</strong> &gt; <strong>Next</strong> to find a comment.", "Do the job, or write a reply.", "Choose <strong>Resolve thread</strong>.", "Before you share the file, delete all the comments."], "box": RS, "img": "reply-resolve-delete",
    "example": ("Open and closed", "<p>Use Next. Which thread is still open?</p>", deck(*tour([{**Q2, "done": True}], None, [Q4]), adv=CO, at=2), ["Slide 2 has a resolved thread.", "Slide 4 has an open question.", "You can reopen a resolved thread."]),
    "wrong": ("Deleting a comment before the job is done", "Nobody remembers the question.", "Do the job first, then resolve it"),
    "practice": [practice("Easy", "The price for groups", "<p>Ana asks for a price for groups. Add the bullet <strong>Groups of ten: 200</strong> to slide 4.</p>", deck(*tour(None, None, [cm("Ana", "Can we have a price for groups? It is 200 for ten people.")]), adv=CO, tools=["text"], at=4), deck(*TOUR[:3], {**ct("What it costs", "30 for adults, 15 for children", "Groups of ten: 200"), "ad": {"cm": [cm("Ana", "Can we have a price for groups? It is 200 for ten people.")]}}), "<p>Now you can resolve her thread.</p>"),
                 practice("Medium", "All of them", "<p>Delete <strong>all</strong> the comments in the presentation.</p>", deck(*tour([Q2], None, [Q4]), adv=CO), deck(*TOUR), "<p>One button is enough: Delete All Comments in This Presentation.</p>")]})

COST = [first("Our money in spring", "For the bank"), ct("What we pay", "Food: 900", "Glass: 340"), ct("What we need", "A new pump for the river tank")]


def cost(cms=True, notes=True):
    return [COST[0], {**COST[1], **({"notes": "Do not tell them about the broken window."} if notes else {}), **({"ad": {"cm": [cm("Omar", "Can we hide the glass?")]}} if cms else {})}, COST[2]]


CL = sol(COST)
META = {"pt": "Spring money, first try", "pa": "Bruno Hill", "po": "Tidewater Aquarium"}
CLEAN = lambda label, *of: chk("inspected", label, "{got}.", of=list(of))   # noqa: E731
S.lesson("check-a-presentation-before-you-share-it", "Check a Presentation Before You Share It", "Find your name, notes and comments, and remove them.", [
    learn("The slide looks clean", "<p>You send your slides to the bank. In the notes it says: do not tell them about the broken window. The bank can read that. Every file has more in it than you see on the slides. PowerPoint can look for it.</p>", terms=["Properties", "Document Inspector"], img="hidden-information", box=IN),
    q("Who can read the notes of your slides?", ["Everybody who gets the .pptx file", "Only you", "Only people with your password", "Nobody after you save"], "The notes are part of the file. In the show they are hidden, but not in the file."),
    learn("Inspect the file", "<p>Try it: click <strong>Properties</strong> and read what is there. Then click <strong>Inspect</strong>, and <strong>Inspect</strong> again in the box. What did it find? Remove one thing and click <strong>Reinspect</strong>.</p>", deck=deck(*cost(), adv=["props", "inspect"], ad=META), rem=True),
    q("You removed the notes with the inspector and saved the file. Can you get them back tomorrow?", ["Only from a copy", "Yes, with Undo", "Yes, with Reset", "Yes, from the slide show"], "That is why you save a copy first and inspect the copy.", title="Predict the result"),
    fill("Complete the steps.", ["1. Save a [[copy]].", "2. Check for [[Issues]]", "3. [[Inspect]] Document", "4. [[Remove]] All"], ["Print", "Morph"], "The inspector does not know what is private. You decide what to remove."),
    task("Find the mistake: a note for your own eyes", "<p>The bank gets this file today.</p><ol><li>Use the <strong>Document Inspector</strong> and remove the <strong>comments</strong>.</li><li>Remove the <strong>presentation notes</strong> too.</li><li>Leave the author. The bank should know who wrote it.</li></ol>", deck(*cost(), adv=["inspect"], ad=META), [CLEAN("The comments are gone", "comments"), CLEAN("The notes are gone", "notes"), adv("The author is still there", key="pa", **{"is": "Bruno Hill"})],
         [*sol(cost()), "[Document Inspector: Comments]", "[Document Inspector: Presentation Notes]"], "Click Inspect in the box. Two results have the button Remove All that you need."),
    task("Your turn: a clean file with a good name", "<ol><li>Remove the comments with the inspector.</li><li>Remove <strong>Document Properties and Author</strong>.</li><li>Then type the title <strong>Money in spring</strong> in the box Properties.</li><li>Save as <strong>for-the-bank</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*cost(notes=False), adv=["inspect", "props"], ad=META, save=SAVE_IN), [CLEAN("The comments are gone", "comments"), adv("There is no author and no company", want={"pa": None, "po": None}), adv("The title is Money in spring", key="pt", **{"is": "Money in spring"}), saved("for-the-bank")],
         [*CL, "[Document Inspector: Comments]", "[Document Inspector: Document Properties and Author]", "[Set presentation: Title Money in spring]", "[Save as for-the-bank in Level 3]"], "Do it in this order. If you type the title first, the inspector removes it too.", tip=tip("properties or slide?", "A task that says: set the <strong>Title property</strong>, does not mean the title of slide 1. It is on the page <strong>File</strong> &gt; <strong>Info</strong>.")),
], {"intro": "<p>A file can have your name, notes and comments in it. The Document Inspector finds them.</p>", "steps": ["Save a copy of the file.", "Choose <strong>File</strong> &gt; <strong>Info</strong> &gt; <strong>Check for Issues</strong> &gt; <strong>Inspect Document</strong>.", "Click <strong>Inspect</strong> and read the results.", "Click <strong>Remove All</strong> only where you want it.", "Click <strong>Reinspect</strong>."], "box": IN, "img": "hidden-information",
    "example": ("Three results", "<p>Click Inspect, and then Inspect in the box.</p>", deck(*cost(), adv=["inspect", "props"], ad=META), ["One comment.", "Three facts about the file.", "One slide with notes."]),
    "wrong": ("Covering private words with a white box", "Anybody can move the box and read them.", "Delete the words"),
    "practice": [practice("Easy", "Notes away", "<p>Use the inspector to remove the <strong>presentation notes</strong>.</p>", deck(*cost(cms=False), adv=["inspect"]), deck(*COST), "<p>The slides look the same as before.</p>"),
                 practice("Medium", "Under the box", "<p>Somebody typed a secret in the last bullet of slide 3. Delete this bullet.</p>", deck(COST[0], COST[1], ct("What we need", "A new pump for the river tank", "The window is broken"), adv=["inspect"], tools=["text"], at=3), deck(*COST), "<p>The inspector does not find this. You must read your slides too.</p>")]})

RESC = [first("Plan for a storm", "Only for the team"), ct("Who does what", "Mia closes the gates", "Omar calls the boats"), ct("Where we meet", "At the red door")]
RL = sol(RESC)
A1, A2 = "Practice-Lamp-27", "Practice-Crab-Tea-9"
PS = {"ps": [A1, A2]}
PASS = ["password"]
S.lesson("protect-a-presentation-with-a-password", "Protect a Presentation with a Password", "Decide who can open the file and who can change it.", [
    learn("Two locks", "<p>The storm plan is only for the team. So the file needs a password to open. The price list is for everybody, but only one person may change it. So it needs a password to modify.</p>", terms=["Password to open", "Password to modify"], img="two-passwords", box=PW),
    q("Everybody may read your slides, but nobody should change them without asking you. Which password?", ["Password to modify", "Password to open", "Both", "None"], "People without the password can still read the file."),
    learn("Set a practice password", "<p>Try it: click <strong>Password</strong>. Type the first practice password in one box and the second one in the other box. Click <strong>OK</strong>. Then empty both boxes and click OK again.</p>", deck=deck(*RESC, adv=PASS, ad=PS), after="<p><strong>Never type a real password on this page.</strong> It keeps only the practice passwords.</p>", rem=True),
    q("You forgot the password to open. Who can help you?", ["Nobody", "Microsoft", "The author of the theme", "Anybody with PowerPoint"], "PowerPoint cannot find a lost password. Keep it in a safe place, such as a password manager.", title="Predict the result"),
    fill("Complete the rules.", ["Long is [[strong]].", "Capital letters [[count]].", "Keep it in a [[safe]] place.", "Not in the same [[email]]"], ["short", "slide"], "Four words that have nothing to do with each other make a good password."),
    task("Find the mistake: the wrong lock", "<p>The storm plan is secret, but it has only a password to <strong>modify</strong>. Everybody can read it.</p><ol><li>Give it the password to <strong>open</strong>: <strong>Practice-Lamp-27</strong>.</li><li>Take the password to modify away.</li></ol>", deck(*RESC, adv=PASS, ad={**PS, "pm": A2}), [adv("The password to open is right", key="pw", **{"is": A1}), adv("There is no password to modify", key="pm", **{"is": None})], [*RL, f"[Set presentation: Password to open {A1}; Password to modify none]"], "Empty the second box. Then click OK."),
    task("Your turn: both passwords", "<ol><li>Password to open: <strong>Practice-Lamp-27</strong>.</li><li>Password to modify: <strong>Practice-Crab-Tea-9</strong>.</li><li>Save as <strong>storm-plan</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*RESC, adv=PASS, ad=PS, save=SAVE_IN), [adv("The password to open is right", key="pw", **{"is": A1}), adv("The password to modify is right", key="pm", **{"is": A2}), saved("storm-plan")], [*RL, f"[Set presentation: Password to open {A1}; Password to modify {A2}]", "[Save as storm-plan in Level 3]"],
         "Type them exactly as they are here, with the capital letters.", tip=tip("type it exactly", "In a test, type the password that the task gives you, letter by letter. A small letter in place of a capital letter is wrong.")),
], {"intro": "<p>One password opens the file. The other one lets people change it.</p>", "steps": ["Choose a long password and write it in a safe place.", "Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Tools</strong> &gt; <strong>General Options</strong>.", "Type the password to open, to modify, or both.", "Click <strong>OK</strong> and type it again.", "Save the file, close it, and test it."], "box": PW, "img": "two-passwords",
    "example": ("A file with one lock", "<p>Look at the box Password. Which lock does the file have?</p>", deck(*RESC, adv=PASS, ad={**PS, "pw": A1}), ["It has a password to open.", "It has no password to modify.", "People with the password can change it too."]),
    "wrong": ("Your birthday as a password", "Other people know it.", "Use four words that do not belong together"),
    "practice": [practice("Easy", "A sign on the first slide", "<p>People should see that the plan is not for everybody. Change the subtitle to <strong>Private: only for the team</strong>.</p>", deck(*RESC, adv=PASS, ad=PS, tools=["text"]), deck(first("Plan for a storm", "Private: only for the team"), *RESC[1:]), "<p>A sign helps, but the password is the lock.</p>"),
                 practice("Medium", "No secrets on the slide", "<p>Somebody wrote the code of the door on slide 3. Delete this bullet.</p>", deck(*RESC[:2], ct("Where we meet", "At the red door", "The code is 4711"), adv=PASS, ad=PS, tools=["text"], at=3), deck(*RESC), "<p>What is not in the file cannot get lost.</p>")]})

PRICE = [first("Our prices", "From January to June"), ct("Tickets", "Adults 12", "Children 6")]
PRL = sol(PRICE)
PRO = ["protect"]
S.lesson("mark-as-final-and-read-only", "Mark as Final and Read-Only", "Tell people that the file is finished.", [
    learn("Please do not change it", "<p>The prices are ready, and everybody agreed. You do not need a password. You only want to stop changes by accident. PowerPoint has two soft ways to say it.</p>", terms=["Mark as Final", "Read-only"], img="levels-of-protection", box=PR),
    q("A file is marked as final. Can a person still change it?", ["Yes, after a click on Edit Anyway", "No, never", "Only with a password", "Only on another computer"], "It is a sign, not a lock."),
    learn("Turn it on and off", "<p>Try it: click <strong>Protect</strong> and tick <strong>Mark as Final</strong>. Read the yellow line. Then click <strong>Edit Anyway</strong>.</p>", deck=deck(*PRICE, adv=PRO), rem=True),
    q("You mark a file as final. Then you find a mistake, click Edit Anyway, and correct it. Is the file still marked as final?", ["No, you must mark it again", "Yes", "Only on slide 1", "Only for other people"], "Edit Anyway takes the mark away. After the correction, mark it again.", title="Predict the result"),
    fill("How strong is it?", ["A sign: Mark as [[Final]]", "A question: Read-[[Only]]", "A real lock: a [[password]]", "Take the sign away: Edit [[Anyway]]"], ["Print", "Theme"], "Choose the weakest one that is enough. A lost password makes more trouble than a small change."),
    task("Find the mistake: finished too early", "<p>The file is marked as final, but the price for children is wrong.</p><ol><li>Take the mark away.</li><li>Slide 2: change <strong>Children 6</strong> to <strong>Children 5</strong>.</li><li>Mark the file as final again.</li></ol>", deck(*PRICE, adv=PRO, tools=["text"], ad={"mf": True}), [chk("text", "The price for children is 5", "The text box {got}.", slide=2, box="body", **{"is": "Adults 12\nChildren 5"}), adv("The file is marked as final again", key="mf", **{"is": True})], [*sol([PRICE[0], ct("Tickets", "Adults 12", "Children 5")]), "[Set presentation: Mark as Final on]"], "Click Protect, then Edit Anyway. At the end, tick the box again."),
    task("Your turn: a question at the start", "<p>The team should open this file only to read it, but they may change it if they need to.</p><ol><li>Turn on <strong>Always Open Read-Only</strong>.</li><li>Do not mark it as final.</li><li>Save as <strong>price-list</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*PRICE, adv=PRO, ad={"mf": True}, save=SAVE_IN), [adv("It always opens read-only", key="ro", **{"is": True}), adv("It is not marked as final", key="mf", **{"is": False}), saved("price-list")], [*PRL, "[Set presentation: Always Open Read-Only on; Mark as Final off]", "[Save as price-list in Level 3]"], "Both ticks are in the box Protect.",
         tip=tip("do it last", "Mark as Final saves the file and turns off most of the buttons. So make it the last step of a task.")),
], {"intro": "<p>Mark as Final and Read-Only are friendly signs. They do not lock the file.</p>", "steps": ["Finish everything first.", "Choose <strong>File</strong> &gt; <strong>Info</strong> &gt; <strong>Protect Presentation</strong>.", "Choose <strong>Mark as Final</strong> or <strong>Always Open Read-Only</strong>.", "To change the file again, click <strong>Edit Anyway</strong>."], "box": PR, "img": "levels-of-protection",
    "example": ("A finished file", "<p>Click Protect and read the line.</p>", deck(*PRICE, adv=PRO, ad={"mf": True}), ["The yellow line says that it is final.", "Edit Anyway takes the mark away.", "There is no password."]),
    "wrong": ("Mark as Final for a secret file", "Everybody can open it and change it.", "Use a password to open"),
    "practice": [practice("Easy", "Check before the mark", "<p>There is a typing mistake on slide 2: <strong>Adlts 12</strong>. Correct it to <strong>Adults 12</strong>.</p>", deck(PRICE[0], ct("Tickets", "Adlts 12", "Children 6"), adv=PRO, tools=["text"], at=2), deck(*PRICE), "<p>Now you can mark it as final.</p>"),
                 practice("Medium", "Until when?", "<p>A finished price list needs a date. Change the subtitle of slide 1 to <strong>From July to December</strong>.</p>", deck(*PRICE, adv=PRO, tools=["text"]), deck(first("Our prices", "From July to December"), PRICE[1]), "<p>Then people do not use an old list.</p>")]})

FERN = [first("How to plant a fern", "In five minutes"), ct("What you need", "A pot", "Wet earth"), ct("Now plant it", "Put it in the shade")]
FL = sol(FERN)
SA = ["saveas"]
KINDS = ["pptx", "ppsx", "pdf", "mp4", "png", "rtf"]


def sv(label, t, n):
    return chk("savedas", label, "{got}.", t=t, n=n)


S.lesson("save-in-other-file-types", "Save in Other File Types", "Choose a show, a video, a PDF, pictures or only the words.", [
    learn("Who gets it, and what for?", "<p>Your aunt has no PowerPoint. The speaker wants a file that starts at once. A teacher needs only the words. One presentation, many file types. Think about the person first.</p>", terms=["PowerPoint Show", "Outline/RTF"], img="file-types-to-share", box=FT),
    q("The slides should run on a television in a shop. It has no PowerPoint. Which file type?", ["MPEG-4 Video (.mp4)", "PowerPoint Show (.ppsx)", "Outline/RTF (.rtf)", "PowerPoint Template (.potx)"], "Almost every television can play a video. A .ppsx file needs PowerPoint."),
    learn("One show, four files", "<p>Try it: click <strong>Save as Type</strong>. Save the slides as a show, a video, a PDF and an outline. Look at the list of files.</p>", deck=deck(*FERN, adv=SA, types=KINDS), rem=True),
    q("You save a slide with a chart as Outline/RTF and open it in Word. What do you see?", ["The title and the bullets, but no chart", "The whole slide", "Only the chart", "An empty page"], "An outline has only the words in the titles and the text boxes of the layout.", title="Predict the result"),
    fill("Which ending?", ["Starts as a show: [[.ppsx]]", "A video: [[.mp4]]", "For paper: [[.pdf]]", "Only the words: [[.rtf]]"], [".xlsx", ".zip"], "To work on it later, you still need the .pptx file."),
    task("Find the mistake: a file that anybody can change", "<p>The speaker wants to click the file and start at once. But it is a normal .pptx file.</p><ol><li>Save it as a <strong>PowerPoint Show</strong> with the name <strong>fern-show</strong>.</li></ol>", deck(*FERN, adv=SA, types=KINDS, ad={"sv": [["pptx", "fern-show"]]}), [sv("There is a PowerPoint Show called fern-show", "ppsx", "fern-show")], [*FL, "[Save as PowerPoint Show: fern-show]"], "Choose the file type first. The ending is .ppsx."),
    task("Your turn: for three people", "<ol><li>For your aunt, who has only a telephone: a <strong>video</strong> with the name <strong>fern-video</strong>.</li><li>For the notice board: a <strong>PDF</strong> with the name <strong>fern-paper</strong>.</li><li>For the teacher, who needs only the words: an <strong>outline</strong> with the name <strong>fern-words</strong>.</li></ol>", deck(*FERN, adv=SA, types=KINDS), [sv("There is a video called fern-video", "mp4", "fern-video"), sv("There is a PDF called fern-paper", "pdf", "fern-paper"), sv("There is an outline called fern-words", "rtf", "fern-words")],
         [*FL, "[Save as MPEG-4 Video: fern-video]", "[Save as PDF: fern-paper]", "[Save as Outline/RTF: fern-words]"], "Three times: type, name, Save.", tip=tip("all slides or one", "When you save as PNG or JPEG, PowerPoint asks if you want all the slides or only this one. With all the slides, you get a folder with one picture for each slide.")),
], {"intro": "<p>The best file type depends on the person and on what they do with it.</p>", "steps": ["Save the .pptx file first.", "Choose <strong>File</strong> &gt; <strong>Save As</strong>.", "Choose the file type.", "Type a clear name and save.", "Open the new file and check it."], "box": FT, "img": "file-types-to-share",
    "example": ("Save it in many ways", "<p>Try the file types in the list.</p>", deck(*FERN, adv=SA, types=KINDS), [".ppsx starts the show at once.", ".mp4 works without PowerPoint.", ".pdf has no animations and no sound."]),
    "wrong": ("Deleting the .pptx after you made a video", "You cannot change a video later.", "Keep the .pptx file"),
    "practice": [practice("Easy", "Words that count", "<p>An outline shows only words. Slide 3 has no title. Type <strong>Now plant it</strong>.</p>", deck(*FERN[:2], ct("", "Put it in the shade"), adv=SA, types=KINDS, tools=["text"], at=3), deck(*FERN), "<p>In Word, each title is a heading.</p>"),
                 practice("Medium", "One paper, one slide less", "<p>The notice board has no space for the first slide. Delete slide 1. Then you can save a PDF.</p>", deck(*FERN, adv=SA, types=KINDS, tools=["delete"]), deck(*FERN[1:]), "<p>Save it with a new name, so that you keep the first file too.</p>")]})

SNOW = [first("Snowdrop Valley Rescue Team", "Winter plan"), {**ct("Our winter", "31 calls", "12 people", "4 dogs"), "ad": {"cm": [cm("Ivo", "It was 34 calls, not 31.")]}}, {**ct("When the phone rings", "Two people go at once", "The others get the sledge"), "notes": "Ivo is always late. Tell him again.", "ad": {"cm": [cm("Lena", "Who takes the dogs?")]}}, ct("Thank you", "Stay safe in the snow")]
SP = {"ps": ["Practice-Snow-Dog-5"], "pa": "Lena Frost", "po": "Snowdrop Valley"}
FIX = [SNOW[0], ct("Our winter", "34 calls", "12 people", "4 dogs"), ct("When the phone rings", "Two people go at once", "The others get the sledge"), SNOW[3]]
S.lesson("section-10-quiz-and-project", "Section 10 Quiz and Project", "Test yourself, then get a rescue plan ready to share.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>write and answer comments</li><li>resolve and delete threads</li><li>find hidden information in a file</li><li>set a password to open or to modify</li><li>mark a file as final</li><li>choose the best file type</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("What happens to a thread when you resolve it?", ["It is closed, but you can still read it", "It is deleted", "It is printed", "It goes to another slide"], "To take it out of the file, delete it."),
    q("The Document Inspector can find comments and notes.", True, "It also finds the author and other properties."),
    q("Which password stops people from reading the file?", ["Password to open", "Password to modify", "Mark as Final", "Read-only"], "With a password to modify, everybody can still read it."),
    q("Which file starts as a slide show at once?", [".ppsx", ".rtf", ".potx", ".pdf"], "It is a PowerPoint Show."),
    q("Mark as Final is as safe as a password.", False, "One click on Edit Anyway takes the mark away."),
    q("What do you do before you use the Document Inspector?", ["Save a copy", "Delete the slides", "Add a password", "Print everything"], "What it removes may not come back."),
    fill("Complete the words.", ["An answer: a [[reply]]", "Closed: [[resolved]]", "Your name is in the [[properties]].", "Finished: marked as [[final]]"], ["theme", "zoom"], "These words are on the cards of this section."),
    task("Project: Snowdrop Valley Rescue Team", "<p>The team has checked the plan. Now you make it ready for the people in the valley.</p><ol><li>Slide 2: do what Ivo asks. Change <strong>31 calls</strong> to <strong>34 calls</strong>. [1]</li><li>Remove all the <strong>comments</strong> [1], the <strong>presentation notes</strong> [1], and the <strong>document properties and author</strong> [1] with the inspector.</li>"
         "<li>Set the title property <strong>Winter plan</strong>. [1]</li><li>Set the password to <strong>modify</strong>: <strong>Practice-Snow-Dog-5</strong>. Set no password to open. [2]</li><li>Save it as a <strong>PDF</strong> with the name <strong>winter-plan</strong> for the notice board. [1]</li><li><strong>Mark</strong> the presentation <strong>as final</strong>. [1]</li><li>Save as <strong>rescue-plan</strong> in the <strong>Level 3</strong> folder. [1]</li></ol><p>10 marks.</p>",
         deck(*SNOW, adv=["comments", "inspect", "props", "password", "saveas", "protect"], tools=["text", "show"], types=["pptx", "ppsx", "pdf", "mp4"], ad=SP, save=SAVE_IN),
         [chk("text", "Slide 2 says 34 calls", "The text box {got}.", slide=2, box="body", **{"is": "34 calls\n12 people\n4 dogs"}), CLEAN("The comments are gone", "comments"), CLEAN("The notes are gone", "notes"), adv("There is no author and no company", want={"pa": None, "po": None}), adv("The title property is Winter plan", key="pt", **{"is": "Winter plan"}), adv("The password to modify is right, and there is none to open", want={"pm": "Practice-Snow-Dog-5", "pw": None}), sv("There is a PDF called winter-plan", "pdf", "winter-plan"), adv("It is marked as final", key="mf", **{"is": True}), saved("rescue-plan")],
         sol(FIX, "[Document Inspector: Comments]", "[Document Inspector: Presentation Notes]", "[Document Inspector: Document Properties and Author]", "[Set presentation: Title Winter plan; Password to modify Practice-Snow-Dog-5]", "[Save as PDF: winter-plan]", "[Set presentation: Mark as Final on]", "[Save as rescue-plan in Level 3]"),
         "Work from top to bottom. First the text, then the inspector, then the title.", tip=tip("the last step", "Mark as Final comes last. After it, most of the buttons in PowerPoint are grey."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it. Save a copy.</li><li>Read the comments with <strong>Review</strong> &gt; <strong>Next</strong>.</li><li>Use <strong>File</strong> &gt; <strong>Info</strong> &gt; <strong>Check for Issues</strong> &gt; <strong>Inspect Document</strong>.</li><li>Set the password with <strong>Save As</strong> &gt; <strong>Tools</strong> &gt; <strong>General Options</strong>.</li><li>Close the file and open it again. What does PowerPoint ask?</li></ol>", practice=True, after="<p>Compare your work with the model answer. It has no password, so that everybody can open it and look at it.</p>"),
])
if __name__ == "__main__":
    S.write()
