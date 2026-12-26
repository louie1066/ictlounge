"""Builds content/word-advanced/section-1.json (Word for A-Level IT, Section 1 Your First Mail Merge). Run: python3 scripts/make_word_advanced_section1.py
Diagrams: scripts/make_word_advanced_diagrams.py. Notes: scripts/make_word_advanced_notes1.py. Practice files: scripts/make_word_advanced_practice.py 1.
Checked on 26 Dec 2026 against Microsoft support: Mail merge using an Excel spreadsheet, Use mail merge for bulk email, letters, labels, and envelopes, Data sources you can use for a mail merge."""
from word_advanced_lib import *

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Mail merge": "Makes many copies of one document and puts different data in each copy.",
    "Master document": "The document with the words that stay the same. Word calls it the main document.",
    "Data source": "The file with the list of data, such as an Excel workbook.",
    "Record": "All the data about one person or thing. In a list, it is one row.",
    "Field": "One kind of data, such as the town. In a list, it is one column.",
    "Field name": "The heading at the top of a column, such as First_Name.",
    "Recipient": "A person in the list who gets a letter.",
    "Select Recipients": "The button that links your letter to its data source.",
    "Merge field": "A place in the letter where Word puts data from the list.",
    "Chevrons": "The signs \u00ab and \u00bb around a merge field. Word adds them. You cannot type them yourself.",
    "Preview Results": "The button that shows the real data in place of the merge fields.",
    "Finish &amp; Merge": "The button that makes the finished letters.",
    "Edit Individual Documents": "Puts all the finished letters in one new document, so that you can check and save them.",
    "Merged document": "The new document with one letter for each recipient.",
}
REM = {
    1: ["Use mail merge when many people get almost the same letter.", "You type the letter once, and the list does the rest."],
    2: ["Put field names in the first row, one record in each row, and one kind of data in each column."],
    3: ["Choose Mailings &gt; Select Recipients &gt; Use an Existing List.", "Do not move or rename the list after that."],
    4: ["Type the spaces and commas between the fields yourself.", "Word does not add them."],
    5: ["Look at every letter, not only the first one.", "Check spaces, empty lines, dates and money."],
    6: ["Save two files: the master document with its fields, and the merged document with the finished letters."],
}
term = cards(T)

SELECT = {"path": "Mailings > Select Recipients > Use an Existing List", "note": "Find the workbook and click <strong>Open</strong>. Then choose the sheet in the <strong>Select Table</strong> box and click <strong>OK</strong>. Leave the tick at <strong>First row of data contains column headers</strong>."}
INSERT = {"path": "Mailings > Insert Merge Field", "note": "Click the arrow under the button for a list of the fields. If you click the top half, a box opens: choose the field, then <strong>Insert</strong> and <strong>Close</strong>."}
PREVIEW = {"path": "Mailings > Preview Results", "note": "The arrows beside the button go to the next and the last record. Click <strong>Preview Results</strong> again to see the fields."}
FINISH = {"path": "Mailings > Finish & Merge > Edit Individual Documents", "win": "Alt + Shift + N", "note": "Choose <strong>All</strong> and click <strong>OK</strong>. The new document is called <strong>Letters1</strong>, until you save it."}
OPENED = {"path": "File > Open", "note": "When you open a linked letter again, Word asks if it may run a command to get the data. Click <strong>Yes</strong> if you know the file. If you click <strong>No</strong>, the letter is not linked any more."}
TIP_TWICE = tip("save the master document first", "Save the letter with its fields before you click <strong>Finish &amp; Merge</strong>. A mark scheme can ask for both documents.")
TIP_NAME = tip("exact field names", "If a field is not in the list, look at the names in the first row. One wrong letter in a field name, and Word cannot find the data.")
TIP_LAST = tip("look at the last letter too", "One person often has something unusual, such as no first name. Use the arrows until you have seen everybody.")

MEM = {"members.xlsx": pick("Title", "First_Name", "Last_Name", "Town", "Course", "Fee")}
KEYS = ["Ana", "Ben", "Chloe", "Dina", "Eli", "Fay"]
SIX = [("Ana", "Ms Silva"), ("Ben", "Mr Cole")]
LET = ["Dear TITLE LASTNAME,", "Your place on the course COURSE is ready.", "Please pay \u00a3FEE before the first day.", "Mina Okoro, Otter Bay Sailing School"]
DONE = ["Dear [[Title]] [[Last_Name]],", "Your place on the course [[Course]] is ready.", "Please pay \u00a3[[Fee]] before the first day.", "Mina Okoro, Otter Bay Sailing School"]


def lessons():
    out = []
    # ---------- Lesson 1 ----------
    out.append(lesson(
        "what-mail-merge-is", "What Mail Merge Is", "One letter and one list make a letter for everybody. See when it saves you time.",
        learn("One letter for a hundred people",
              "<p>A sailing school writes to 100 members. Every letter says the same, but the names and the prices are different. Nobody wants to type 100 letters.</p><!--term--><!--term-->",
              terms=[term("Mail merge"), term("Master document")], image=img("mail-merge-idea"),
              after="<p>Mina at Otter Bay Sailing School types the letter once. The names come from a list. You will help her in this course.</p>"),
        quiz("Which job is best for a mail merge?", ["Telling 200 parents the date of their own meeting", "Writing one long report about sailing", "Making one poster for the clubhouse", "Sending one birthday card to a friend"], "Many people get nearly the same letter, and one detail is different for each of them."),
        learn("See the finished letters",
              "<p>This letter is ready. The grey words are places for data.</p><ol><li>Click <strong>Preview Results</strong>. Now it is a letter to Ana.</li><li>Click \u25b6 to see the letter to Ben, and then the others.</li><li>Click <strong>Preview Results</strong> again to go back.</li></ol>",
              doc=letters(DONE, lists=MEM, linked="members.xlsx", save=False),
              after="<p>The words of Mina stay the same. Only the grey places change.</p>", word=PREVIEW, cheat=cheat(("Mail merge", "One letter + one list = many letters"), ("Preview Results", "Shows the real data in the letter")), remember=REM[1]),
        predict("The list has 40 people. How many letters does Mina type?", ["1", "40", "41", "2"], "She types one master document. Word makes the 40 letters."),
        fill("Complete the sentences.", ["The words that stay the same are", "in the [[master]] document.", "The [[list]] has the names."], ["poster", "last"], "Letter and list are two different files."),
        task("Find the mistake: a name that never changes",
             "<p>Somebody typed <strong>Ana</strong> into the master document. Now every letter says <strong>Hello Ana!</strong>, also the one to Ben.</p><p>Put the merge field <strong>First_Name</strong> in the place of the word <strong>Ana</strong>.</p>",
             (d := letters(["Hello Ana!", "The next sailing day is on Sunday. Bring a warm hat."], lists=MEM, linked="members.xlsx", save=False)),
             "Double-click the word Ana. Then click Insert Merge Field and choose First_Name.",
             [LETTER("Ben", "Hello Ben!"), LETTER("Ana", "Hello Ana!")], Merge(d).field("Ana", "First_Name")),
        task("Your turn: change the words for everybody",
             "<p>This letter is ready, but Mina has more to say. The change must be in every letter.</p><ol><li>In the master document, change <strong>Sunday</strong> to <strong>Saturday</strong>.</li><li>Put the merge field <strong>Course</strong> in the place of the word <strong>COURSE</strong>.</li><li>Click <strong>Preview Results</strong> and look at all six letters.</li></ol>",
             (d := letters(["Hello [[First_Name]]!", "Your course COURSE starts again on Sunday at ten."], lists=MEM, linked="members.xlsx", save=False)),
             "You cannot type in the preview. Click Preview Results again to go back to the letter.",
             [LETTER("Eli", "Your course Knots and Ropes starts again on Saturday at ten."), LETTER("Fay", "Hello Fay!", "Windsurfing starts again on Saturday"), SEEN(6)],
             Merge(d).replace("Sunday", "Saturday").field("COURSE", "Course").look_at_all(6)),
    ))

    # ---------- Lesson 2 ----------
    BAD = {"list.xlsx": {"f": ["Name", "Place"], "r": [["Ms Ana Silva", "Otter Bay"], ["Mr Ben Cole", "Westhaven"], ["Dr Chloe Adeyemi", "Otter Bay"]]}}
    out.append(lesson(
        "the-data-source", "The Data Source", "Records, fields and field names: how a list must look before Word can use it.",
        learn("Rows and columns with a job",
              "<p>The list is often an Excel workbook. Word can also use a table from a database, a .csv file or a table in another Word document.</p><!--term--><!--term--><!--term-->",
              terms=[term("Data source"), term("Record"), term("Field")], image=img("record-and-field")),
        quiz("A list has 25 people and 6 columns. How many records does it have?", ["25", "6", "31", "150"], "One record is one row, and each person has one row."),
        learn("Good field names",
              "<!--term--><p>Open the list and look at it.</p><ol><li>Click <strong>Edit Recipient List</strong>.</li><li>Read the field names in the first row. Scroll to the right to see them all.</li><li>Click <strong>Cancel</strong>.</li></ol>",
              terms=[term("Field name")], doc=letters(["Nothing to type here. Just look at the list."], "recip", lists=MEM, linked="members.xlsx", save=False),
              after="<ul><li>Every column has a name, and no name is there twice.</li><li>A name is short and clear. Use _ and not a space: Word changes a space to _ anyway.</li><li>There is no title or empty row above the names.</li><li>First name and last name have their own columns. Then you can write \u201cDear Ana\u201d or \u201cDear Ms Silva\u201d.</li></ul>",
              word={"path": "Mailings > Edit Recipient List", "note": "Here you can look at the data. To change an Excel list, open the workbook in Excel, save it and close it."}, cheat=cheat(("Record", "One row: one person"), ("Field", "One column: one kind of data"), ("First row", "The field names, and nothing above them")), remember=REM[2]),
        predict("A list has one column Name with \u201cMs Ana Silva\u201d. Can Mina write \u201cDear Ms Silva\u201d with it?", ["No, the parts of the name are not separate", "Yes, with the field Name", "Yes, if she makes the text bold", "Yes, but only for Ana"], "The field gives all of it: Dear Ms Ana Silva. For parts of a name you need separate fields."),
        fill("Complete the sentences.", ["One row is one [[record]].", "One column is one [[field]].", "The names are in the [[first]] row."], ["last", "letter"], "Word reads the names of the fields from the first row."),
        task("Find the mistake: the field name",
             "<p>The letter needs the field <strong>Town</strong>. But in the list, somebody typed <strong>Twon</strong> at the top of the column.</p><ol><li>Click <strong>Edit Recipient List</strong>, then <strong>Edit...</strong>.</li><li>Correct the field name in the first row and click <strong>OK</strong>.</li></ol>",
             (d := letters(["We send your boat bag to [[Town]]."], "recip", "editlist", lists={"members.xlsx": {"f": ["First_Name", "Last_Name", "Twon"], "r": [[r[1], r[2], r[4]] for r in R9[:4]]}}, linked="members.xlsx", save=False)),
             "The field name is the first box of the third column.",
             [LIST("The field names are First_Name, Last_Name and Town", "Click Edit Recipient List, Edit.", fields=["First_Name", "Last_Name", "Town"]), LETTER("Ben", "We send your boat bag to Westhaven.")], Merge(d).rename("Twon", "Town")),
        task("Your turn: a better list",
             "<p>This list has the names <strong>Name</strong> and <strong>Place</strong>, and one town is wrong.</p><ol><li>Open the list to change it.</li><li>Change the field name <strong>Name</strong> to <strong>Full_Name</strong> and <strong>Place</strong> to <strong>Town</strong>.</li><li>Dr Chloe Adeyemi has moved. Her town is now <strong>Westhaven</strong>.</li></ol>",
             (d := letters(["To: [[Full_Name]], [[Town]]"], "recip", "editlist", lists=BAD, linked="list.xlsx", save=False)),
             "Click Edit Recipient List, then Edit. You can change the names in the first row and the data below them. Click OK at the end.",
             [LIST("The field names are Full_Name and Town", "Look at the first row, letter by letter.", fields=["Full_Name", "Town"]), LETTER("Dr Chloe Adeyemi", "To: Dr Chloe Adeyemi, Westhaven", key="Full_Name")],
             Merge(d).rename("Name", "Full_Name").rename("Place", "Town", "In the same box, change Place to Town.").cell(2, "Town", "Westhaven", "Change the town in the row of Dr Chloe Adeyemi to Westhaven. Click OK.")),
    ))

    # ---------- Lesson 3 ----------
    TWO = {"members.xlsx": MEM["members.xlsx"], "boats.xlsx": {"f": ["Boat", "Colour", "Length"], "r": [["Petrel", "white", 4.2], ["Curlew", "blue", 3.7]]}}
    out.append(lesson(
        "link-the-letter-to-its-list", "Link the Letter to Its List", "Use Select Recipients, choose the right file, and keep the link working.",
        learn("Tell Word where the list is",
              "<p>A letter knows nothing about your list until you link them.</p><!--term--><!--term-->",
              terms=[term("Recipient"), term("Select Recipients")], image=img("link-letter-and-list"), word=SELECT),
        quiz("What can you do only after the letter is linked to a list?", ["Insert merge fields", "Type the letter", "Make text bold", "Save the letter"], "Word gets the names of the fields from the list."),
        learn("Make the link",
              "<ol><li>Click <strong>Insert Merge Field</strong>. The menu has no fields yet.</li><li>Click <strong>Select Recipients</strong> and choose <strong>members.xlsx</strong>.</li><li>Click <strong>Insert Merge Field</strong> again. Now you see six field names.</li></ol>",
              doc=letters(["Dear member,", "The clubhouse has a new door."], "recip", lists=TWO, save=False),
              after="<p>The file name of the list is kept in the letter. If you open the letter tomorrow, Word looks for the list in the same place.</p>", word=OPENED, cheat=cheat(("Mailings > Select Recipients", "Links the letter to a list"), ("Use an Existing List", "Choose a file that you have already")), remember=REM[3]),
        predict("Mina renames members.xlsx to members-old.xlsx. What happens when she opens the letter?", ["Word cannot find the list", "Word renames the letter too", "The letter is deleted", "Nothing changes"], "The letter still looks for members.xlsx. She has to choose the list again."),
        fill("Complete the sentences.", ["Click Select [[Recipients]].", "Use an [[Existing]] List opens", "a file that you have.", "Keep the list in the same [[place]]."], ["Rules", "colour"], "The link is the place and the name of the file."),
        task("Find the mistake: the wrong list",
             "<p>This letter is for the members, but it is linked to the list of <strong>boats</strong>. So the preview shows an error.</p><p>Link the letter to the right list.</p>",
             (d := letters(["Dear [[First_Name]],", "The harbour party is on Friday."], "recip", lists=TWO, linked="boats.xlsx", save=False)),
             "Click Select Recipients. Which file has people in it?", [LINKED("members.xlsx"), LETTER("Dina", "Dear Dina,")], Merge(d).link("members.xlsx")),
        task("Your turn: link and check",
             "<p>There are three lists. The letter is for the <strong>helpers</strong> of the summer party.</p><ol><li>Link the letter to the list of the helpers.</li><li>Put the merge field <strong>Job</strong> in the place of the word <strong>JOB</strong>.</li><li>Save the letter as <strong>HELPERS</strong> in the folder <strong>Paper 4</strong>.</li></ol>",
             (d := letters(["Thank you for helping at the summer party.", "Your job is: JOB"], "recip", lists={**TWO, "helpers.xlsx": {"f": ["First_Name", "Job"], "r": [["Omar", "music"], ["Lina", "cake table"], ["Tess", "boat rides"]]}})),
             "Link the list first. Then select JOB and insert the field.", [LINKED("helpers.xlsx"), LETTER("Lina", "Your job is: cake table"), MASTER("HELPERS")],
             Merge(d).link("helpers.xlsx").field("JOB", "Job").master("HELPERS")),
    ))

    # ---------- Lesson 4 ----------
    out.append(lesson(
        "insert-merge-fields", "Insert Merge Fields", "Put each field in the right place, with the right spaces and commas.",
        learn("A place for the data",
              "<!--term--><!--term--><ol><li>Double-click the word <strong>TITLE</strong>. On a phone, tap it and use <strong>Select word</strong>.</li><li>Click <strong>Insert Merge Field</strong> and choose <strong>Title</strong>.</li><li>Do the same for <strong>LASTNAME</strong> and <strong>COURSE</strong>.</li><li>Click <strong>Preview Results</strong>.</li></ol>",
              terms=[term("Merge field"), term("Chevrons")], doc=letters([LET[0], LET[1]], lists=MEM, linked="members.xlsx", save=False),
              after="<p>In our letters, a word in CAPITALS shows where a field goes. In an exam, the place can also be shown with &lt; and &gt;, or in a picture of the letter.</p>", word=INSERT),
        quiz("Can you type \u00abTown\u00bb on the keyboard to make a merge field?", ["No, Word has to insert it", "Yes, with the signs &lt; and &gt;", "Yes, if the name is right", "Yes, but only in Word for Mac"], "Typed signs are only text. A real merge field comes from the button."),
        learn("Spaces, commas and the £ sign",
              "<p>Word puts in only what is in the list. Everything else is your job.</p><ol><li>Click <strong>Preview Results</strong>. What is wrong?</li><li>Go back and correct the first line: type a space after <strong>Dear</strong> and a space between the two fields.</li><li>Type a comma at the end of the line, and look again.</li></ol>",
              image=img("spaces-between-fields"), doc=letters(["Dear[[Title]][[Last_Name]]", "You live in [[Town]]. Your fee is \u00a3[[Fee]]."], lists=MEM, linked="members.xlsx", save=False),
              word=TIP_NAME, cheat=cheat(("Insert Merge Field", "Puts a field at the cursor"), ("\u00abFirst_Name\u00bb \u00abLast_Name\u00bb", "Type the space between them")), remember=REM[4]),
        predict("The letter has \u00abTown\u00bb\u00abPostcode\u00bb with nothing between them. What does Ana's letter show?", ["Otter BayOB1 4QS", "Otter Bay OB1 4QS", "Otter Bay, OB1 4QS", "Town Postcode"], "The two results stand side by side. Word adds nothing."),
        fill("Complete the sentences.", ["Word puts data in the place", "of a merge [[field]].", "You type the [[spaces]] and", "the [[commas]] yourself."], ["chevrons", "record"], "Preview the letter to see if you missed one."),
        task("Find the mistake: the wrong field and no comma",
             "<p>The first line should be a greeting like <strong>Dear Mr Cole,</strong> but it uses the first name and has no comma. The last line has no space between the two names.</p><p>Correct both lines.</p>",
             (d := letters(["Dear [[Title]] [[First_Name]]", "Your sailing card is ready.", "Card holder: [[First_Name]][[Last_Name]]"], lists=MEM, linked="members.xlsx", save=False)),
             "Click the field First_Name in the first line, then choose Last_Name: the new field goes after it. Delete the old one. Then type the comma.",
             [LETTER("Ben", "Dear Mr Cole,"), LETTER("Chloe", "Card holder: Chloe Adeyemi"), NEAT],
             Merge(d).to("Dear", "Dear [[Title]] [[Last_Name]],", "In the first line, delete the field First_Name and insert Last_Name. Type a comma after it.").to("Card", "Card holder: [[First_Name]] [[Last_Name]]", "In the last line, click between the two fields and type a space.")),
        task("Your turn: the fee letter",
             "<p>Put the four fields in the letter. Every word in CAPITALS becomes a field.</p><ol><li>The greeting is like this: <strong>Dear Ms Silva,</strong></li><li>The other two are the name of the course and the fee. Keep the <strong>£</strong>.</li><li>Look at the letters. Is every space right?</li></ol>",
             (d := letters(LET, lists=MEM, linked="members.xlsx", save=False)), "Start with TITLE. The field names are Title, Last_Name, Course and Fee.",
             [LETTER("Ana", "Dear Ms Silva,"), LETTER("Eli", "Your place on the course Knots and Ropes is ready."), LETTER("Chloe", "Please pay \u00a3120 before"), NEAT],
             Merge(d).field("TITLE", "Title").field("LASTNAME", "Last_Name").field("COURSE", "Course").field("FEE", "Fee")),
    ))

    # ---------- Lesson 5 ----------
    GAP = {"members.xlsx": {"f": ["Title", "First_Name", "Last_Name", "Town", "Course"], "r": [["Ms", "Ana", "Silva", "Otter Bay", "Dinghy Sailing"], ["Mr", "Ben", "Cole", "Westhaven", "Windsurfing"], ["", "Noor", "Aziz", "Otter Bay", "Windsurfing"], ["Dr", "Chloe", "Adeyemi", "", "Night Sailing"]]}}
    out.append(lesson(
        "preview-the-letters", "Preview the Letters", "Look at each letter before you make them all, and find what is wrong.",
        learn("Read it as Ana, as Ben and as Chloe",
              "<!--term--><p>The preview costs nothing. Two hundred wrong letters cost paper, stamps and trust.</p>",
              terms=[term("Preview Results")], image=img("preview-checklist"), word=PREVIEW),
        quiz("The first letter looks perfect. What should you do next?", ["Look at the other letters too", "Print all of them", "Delete the list", "Close Word"], "Other people can have a long name, a missing title or an empty field."),
        learn("One person is different",
              "<p>Four people are in this list. One of them has a problem.</p><ol><li>Click <strong>Preview Results</strong>.</li><li>Use \u25b6 to look at all four letters. Read every line.</li></ol>",
              doc=letters(["Dear [[Title]] [[Last_Name]],", "You live in [[Town]], so the bus is free for you."], "recip", lists=GAP, linked="members.xlsx", save=False),
              after="<p>Noor has no title, so there are two spaces in \u201cDear  Aziz\u201d. Chloe has no town. The letter is right, but the <strong>list</strong> has gaps. In Section 4 you learn how a letter can deal with empty fields.</p>", word=TIP_LAST, cheat=cheat(("Preview: \u25c0 \u25b6", "Goes to the record before or after")), remember=REM[5]),
        predict("The preview shows \u201cWe will see you in  .\u201d for one person. What is the reason?", ["The town of this person is empty in the list", "The letter is not saved", "The font is too small", "The person has a long name"], "The field is there, but it has no data for this record."),
        fill("Complete the sentences.", ["[[Preview Results]] shows", "the data in the letter.", "Look at [[every]] record.", "A gap means the field is [[empty]]."], ["one", "bold"], "Look for spaces, gaps and data in the wrong place."),
        task("Find the mistake: two fields have changed places",
             "<p>Look at the preview. The letter says that Ben lives in <strong>Windsurfing</strong>.</p><p>Correct the second line, so that it says: <strong>You live in Westhaven and your course is Windsurfing.</strong></p>",
             (d := letters(["Dear [[First_Name]],", "You live in [[Course]] and your course is [[Town]]."], lists=MEM, linked="members.xlsx", save=False)),
             "Delete both fields and insert them again in the right order. Click just after a field and press Backspace to delete it.",
             [LETTER("Ben", "You live in Westhaven and your course is Windsurfing."), LETTER("Ana", "You live in Otter Bay and your course is Dinghy Sailing.")],
             Merge(d).to("You live", "You live in [[Town]] and your course is [[Course]].", "Delete both fields. Insert Town after \u201clive in\u201d and Course after \u201ccourse is\u201d.")),
        task("Your turn: repair the list and the letter",
             "<p>Look at all four letters. Then repair what is wrong.</p><ol><li>Noor's title is <strong>Mrs</strong> and Chloe's town is <strong>Otter Bay</strong>. Add them to the list.</li><li>In the letter, a space is missing after the comma in the last line.</li><li>Look at all four letters again.</li></ol>",
             (d := letters(["Dear [[Title]] [[Last_Name]],", "Your course is [[Course]].", "Sent to: [[First_Name]] [[Last_Name]],[[Town]]"], "recip", "editlist", lists=GAP, linked="members.xlsx", save=False)),
             "The list is in Edit Recipient List, Edit. In the letter, click between the comma and the field Town and press the space bar.",
             [LETTER("Noor", "Dear Mrs Aziz,"), LETTER("Chloe", "Sent to: Chloe Adeyemi, Otter Bay"), NEAT, SEEN(4)],
             Merge(d).cell(2, "Title", "Mrs", "Click Edit Recipient List, then Edit. Type Mrs as the title of Noor.").cell(3, "Town", "Otter Bay", "Type Otter Bay as the town of Chloe. Click OK.").to("Sent", "Sent to: [[First_Name]] [[Last_Name]], [[Town]]", "In the last line, type a space after the comma.").look_at_all(4)),
    ))

    # ---------- Lesson 6 ----------
    out.append(lesson(
        "finish-the-merge", "Finish the Merge", "Make the finished letters, check them, and save the right two files.",
        learn("From one letter to many",
              "<!--term--><!--term--><!--term-->",
              terms=[term("Finish &amp; Merge"), term("Edit Individual Documents"), term("Merged document")], image=img("two-files-to-save"),
              after="<p><strong>Print Documents</strong> sends the letters to the printer at once. <strong>Edit Individual Documents</strong> is safer: you can look at the letters first.</p>", word=FINISH),
        quiz("Why is Edit Individual Documents safer than Print Documents?", ["You can check the letters before they are printed", "It makes the letters shorter", "It deletes the wrong letters", "It works without a list"], "The letters go into a new document. You can read them, correct one and save them."),
        learn("Make the letters",
              "<ol><li>Click <strong>Finish &amp; Merge</strong> &gt; <strong>Edit Individual Documents</strong>. Leave <strong>All</strong> and click <strong>OK</strong>.</li><li>A second document opens: <strong>Letters1</strong>. Look at the letters with the arrows.</li><li>Click <strong>Save As</strong> and save the finished letters as <strong>COURSE LETTERS</strong>.</li><li>Click the name of the letter at the top to go back to it. Click <strong>Save As</strong> and save it as <strong>COURSE MASTER</strong>.</li></ol>",
              doc=letters(DONE, "recip", lists=MEM, linked="members.xlsx"), after="<p>If you change the letter after the merge, the finished letters do not change. Merge again.</p>", word=TIP_TWICE, cheat=cheat(("Finish & Merge", "Makes the finished letters"), ("Alt + Shift + N", "Edit Individual Documents")), remember=REM[6]),
        predict("You merge the letters. Then you find a spelling mistake in the master document and correct it. What about the merged document?", ["It still has the mistake", "It is corrected too", "It is deleted", "It is empty"], "The merged document is only text. Correct the master document, then merge again."),
        fill("Complete the sentences.", ["The [[master]] document has fields.", "The [[merged]] document has the", "finished letters. Save [[both]]."], ["printed", "one"], "Give the two files different names."),
        task("Find the mistake: merged too early",
             "<p>Mina made the letters, and then she saw that the time was wrong. The finished letters are old now.</p><ol><li>In the master document, change <strong>nine</strong> to <strong>ten</strong>.</li><li>Make the finished letters again.</li></ol>",
             (d := {**letters(["Dear [[First_Name]],", "Your first lesson is at nine."], lists=MEM, linked="members.xlsx", save=False), "jobs": {"src": "members.xlsx", "merged": {"sign": "old", "answers": {}}}}),
             "Change the word first. Then use Finish & Merge.", [LETTER("Dina", "Your first lesson is at ten."), MERGED()], Merge(d).replace("nine", "ten").merge()),
        task("Your turn: merge and save both files",
             "<p>Finish this job.</p><ol><li>Save the letter as <strong>PARTY MASTER</strong> in the folder <strong>Paper 4</strong>.</li><li>Make the finished letters for everybody.</li><li>Save the finished letters as <strong>PARTY LETTERS</strong> in the folder <strong>Paper 4</strong>.</li></ol>",
             (d := letters(["Dear [[First_Name]] [[Last_Name]],", "Please come to the harbour party on Friday.", "We hope the weather in [[Town]] is good too."], lists=MEM, linked="members.xlsx")),
             "Save As saves the document that is in front. The names of the two documents are at the top.",
             [MASTER("PARTY MASTER"), MERGED("PARTY LETTERS")], Merge(d).master("PARTY MASTER").merge("PARTY LETTERS")),
    ))

    # ---------- Lesson 7 ----------
    STAR = {"stargazers.xlsx": {"f": ["Title", "First_Name", "Last_Name", "Address", "Twon", "Postcode", "Telescope"], "r": [
        ["Mr", "Hugo", "Lind", "3 Mast Road", "Beaconfield", "BF1 3MR", "Small"], ["Ms", "Priya", "Nair", "28 Top Lane", "Upper Hill", "BF4 8TL", "Large"], ["Mrs", "Olive", "Marsh", "5 Old Green", "Beaconfield", "BF1 5OG", "Small"], ["Dr", "Kofi", "Mensah", "61 High Street", "Beaconfield", "BF2 6HS", "Radio"],
        ["Miss", "Ivy", "Chan", "9 Owl Close", "Upper Hill", "BF4 9OC", "Large"], ["Mr", "Tom", "Beck", "14 River Walk", "Lowford", "BF7 1RW", "Small"], ["Ms", "Zara", "Amin", "2 Church Row", "Lowford", "BF7 2CR", "Radio"], ["Mr", "Leo", "Fox", "40 Long Drive", "Beaconfield", "BF2 4LD", "Large"]]}}
    BRIEF = ["TITLE FIRSTNAME LASTNAME", "ADDRESS", "TOWN", "POSTCODE", "Dear FIRSTNAME,", "Come to Beacon Hill on the night of the shooting stars. We have booked the TELESCOPE telescope for you.", "Beacon Hill Stargazers"]
    WHY = written("Explain why a club would use mail merge, and not type a letter for each member.", 3, ["The letter is typed only once, so it takes less time.", "The names and addresses come from the list, so there are fewer typing mistakes.", "The same list can be used again for the next letter.", "Every member still gets a letter with their own name and details."])
    out.append(lesson(
        "section-1-quiz-and-exam-task", "Quiz and Exam Task: Beacon Hill Stargazers", "Six quick questions, then a mail merge in the style of the exam.",
        quiz("What does the data source have?", ["The data for each person", "The words that stay the same", "The finished letters", "The rules of the exam"], "The words that stay the same are in the master document."),
        quiz("In a list, what is one column?", ["A field", "A record", "A letter", "A sheet"], "Each column has one kind of data, such as the town."),
        true_false("Word adds a space between two merge fields by itself.", False, "You type spaces and commas yourself."),
        quiz("Which button links a letter to its list?", ["Select Recipients", "Preview Results", "Finish &amp; Merge", "Insert Merge Field"], "After that, Word knows the names of the fields."),
        true_false("The merged document has no fields any more.", True, "It has the finished text, one letter for each recipient."),
        quiz("A letter shows \u201cDear Mr ,\u201d for one person. What is wrong?", ["The last name is empty in the list", "The letter was saved twice", "The comma should not be there", "The person is a doctor"], "The comma is right, but there is no data for the field Last_Name."),
        {**task("Exam task: Beacon Hill Stargazers",
             "<p>A club invites its members to a night with telescopes. <strong>12 marks.</strong></p><ol><li>Link the letter to <strong>stargazers.xlsx</strong>. (1)</li><li>One field name in the list is spelled wrong. It should be <strong>Town</strong>. Correct it. (1)</li><li>Put the seven fields in the place of the words in CAPITALS. <strong>First_Name</strong> is used twice. (6)</li>"
             "<li>Look at all eight letters. (1)</li><li>Save the letter with its fields as <strong>STARS MASTER</strong> in <strong>Paper 4</strong>. (1)</li><li>Make the finished letters for all the members and save them as <strong>STARS LETTERS</strong> in <strong>Paper 4</strong>. (2)</li></ol>",
             (d := letters(BRIEF, "recip", "editlist", lists=STAR)), "Do the steps in order. The word FIRSTNAME is there twice.",
             [LINKED("stargazers.xlsx"), LIST("The field name Town is right", "Click Edit Recipient List, Edit.", fields=["Title", "First_Name", "Last_Name", "Address", "Town", "Postcode", "Telescope"]), LETTER("Priya", "Ms Priya Nair\n28 Top Lane\nUpper Hill\nBF4 8TL", label="The name and address are right, each on its own line"), LETTER("Kofi", "Dear Kofi,"), LETTER("Ivy", "We have booked the Large telescope for you."), NEAT, SEEN(8), MASTER("STARS MASTER"), MERGED("STARS LETTERS")],
             Merge(d).link("stargazers.xlsx").rename("Twon", "Town").field("TITLE", "Title").field("FIRSTNAME", "First_Name").field("LASTNAME", "Last_Name").field("ADDRESS", "Address").field("TOWN", "Town").field("POSTCODE", "Postcode").field("FIRSTNAME", "First_Name", "Select the second FIRSTNAME and choose First_Name again.").field("TELESCOPE", "Telescope").look_at_all(8).master("STARS MASTER").merge("STARS LETTERS")), "word": TIP_TWICE},
        learn("Think like an examiner", "<p>Mail merge can also be a question in the theory paper.</p>" + WHY + "<p>Next section: dates, money and addresses that look right in every letter.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(1, lessons())
