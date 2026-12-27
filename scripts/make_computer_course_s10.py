"""Computer Basics (Beginner), Section 10: Print, Scan and Create. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 22px or more,
# no real logos, no arrows through boxes, no text on lines. "section-10" is the brief for the 480x340 section picture.
PICTURES = {
    "inkjet-and-laser.svg": "Two panels side by side. Left: a small inkjet printer with a cut-away showing a print head spraying tiny coloured drops onto paper, "
        "with two words under it: 'Inkjet' and 'Liquid ink'. Right: a boxier laser printer with a cut-away showing a toner cartridge of fine black powder and a "
        "warm roller, with 'Laser' and 'Toner powder'.",
    "print-window-parts.svg": "A large drawn print window on a Windows-like screen. On the left, four boxes to set, labelled 'Printer', 'Copies', 'Pages' and "
        "'Orientation'. On the right, a sheet of paper showing a short garden notice, labelled 'Preview'. A button at the bottom says 'Print'.",
    "page-on-the-glass.svg": "Tess (red hair) lays a paper form printed side down on the glass of a flatbed scanner with its lid open. The page sits against "
        "the corner mark, which glows. Labels in empty space: 'Face down' and 'Corner mark'.",
    "phone-scanning-a-page.svg": "Seen from a little to the side: two hands hold a phone flat above a sheet of paper lying on a wooden table by a window. The "
        "phone screen shows the whole page inside a bright frame. Labels in empty space: 'Good light', 'Hold it flat', 'Whole page'.",
    "parts-of-a-letter.svg": "One sheet of paper with a short letter drawn as grey lines, and a label beside each part, from top to bottom: 'Your address', "
        "'Date', 'Greeting', 'Message', 'Closing', 'Your name'. The greeting reads 'Dear Sam,' and the closing reads 'Kind regards'.",
    "printer-first-checks.svg": "A home printer in the middle with four round close-ups around it, each with one word: 'Power' (plug with a lit light), "
        "'Paper' (a neat stack in the tray), 'Ink' (cartridges) and 'Cable' (a USB cable and a Wi-Fi fan).",
    "bigger-and-clearer.svg": "Ivan (grey hair) smiles at a desktop PC. The screen shows large clear words 'Seed list', with a round magnifying glass "
        "enlarging one line. A speaker symbol with sound waves sits beside the screen. No other words.",
    "section-10": "Section picture, 480x340: a garden shed office desk with a printer sending out a page that shows a sunflower, a flatbed scanner with its lid "
        "open, a laptop showing a letter, and a seed tray on a shelf. No words.",
}

PLANTS = "Documents/Garden/Plant list.txt"
NOTICE = "Documents/Garden/Open day.txt"
SHOPPING = "Documents/Shopping list.txt"
LIBRARY = "Documents/Letters/Library letter.txt"
LIBRARY_WRONG = ("12 Green Lane\n9 October 2026\n\nDear City Libary,\n\nPlease can I keep the seed book form your shelf for one more week?\n"
                 "I am using thsi book to plan our beds.\n\nKind regards,\nTess\n")
LIBRARY_RIGHT = LIBRARY_WRONG.replace("Libary", "Library").replace("form your", "from your").replace("thsi", "this")
SEEDS = "Documents/Letters/Seed request.txt"
SEEDS_TEXT = ("12 Green Lane\n12 October 2026\n\nDear Sam,\n\nDo you have any spare bean seeds for our garden?\nWe would love to grow some this year.\n\n"
              "Kind regards,\nTess\n")
INVITE = "Documents/Letters/Invitation.txt"
INVITE_TEXT = ("12 Green Lane\n12 October 2026\n\nDear Mr Lee,\n\nPlease come to our open day on Sunday at 2 pm.\nThere will be tea, cake and seeds.\n\n"
               "Kind regards,\nTess\n")


def scan_do(colour, dpi, name, preview=False):
    out = [("lid", {"open": True}), ("place", {"way": "down"}), ("lid", {"open": False}), ("settings", {"colour": colour, "dpi": dpi})]
    if preview:
        out.append(("preview", {}))
    return out + [("scan", {}), ("save", {"name": name, "as": "pdf"})]


L = [
    lesson("print-a-page", "Print a Page", "Check the preview, choose how many copies and print only what you need.",
        learn("From screen to paper", "<p>Tess wants a notice on the shed door. A <strong>printer</strong> is a machine that puts what is on your screen "
              "onto paper.</p><!--term--><p>A printer joins your PC with a cable or over Wi-Fi. It needs power, paper and something to print with. "
              "Once it is set up, most apps can send pages to it.</p>",
              terms=[term("Printer", "A machine that puts words and pictures from a computer onto paper.")]),
        learn("Inkjet and laser", "<p>Homes and offices often use one of two kinds.</p>"
              "<p>An <strong>inkjet</strong> sprays tiny drops of liquid <strong>ink</strong>. It is usually better for colour photos, "
              "but its ink can dry out if it is rarely used.</p><!--term-->"
              "<p>A <strong>laser</strong> printer uses a laser and <strong>toner</strong>, a dry powder that heat fixes to the paper. "
              "It is usually faster, with crisp text. Toner does not dry out.</p><!--term-->",
              terms=[term("Inkjet printer", "A printer that sprays tiny drops of liquid ink."),
                     term("Toner", "The dry powder that a laser printer prints with.")],
              image=pic("inkjet-and-laser.svg", "An inkjet printer spraying drops of ink beside a laser printer that uses toner powder.")),
        learn("The print window", "<p>To print, open your work. Choose <strong>File</strong> or the app's menu, then <strong>Print</strong>. "
              "With a keyboard, <strong>Ctrl + P</strong> does this in most apps.</p>"
              "<p>A window opens. Check four things before you choose the Print button: the <strong>printer name</strong>, the number of "
              "<strong>copies</strong>, which <strong>pages</strong>, and the <strong>preview</strong>, a picture of how the paper will look.</p><!--term-->",
              terms=[term("Preview", "A picture on screen of how the page will look before you print it.")],
              image=pic("print-window-parts.svg", "A print window with printer, copies, pages and orientation choices beside a preview of the page.")),
        learn("Save paper and ink", "<p>A minute of checking can save a pile of wasted paper.</p>"
              + bullets("Look at the preview for cut off words or an almost empty last page.", "Print only the pages you need.",
                        "If your printer can print on both sides, choose that.", "Print one copy first, then the rest.")
              + "<p><strong>Orientation</strong> means which way up the paper is used. <strong>Portrait</strong> is tall. "
              "<strong>Landscape</strong> is wide and often suits a wide photo.</p>"),
        task("Your turn: two notices", "<p>Tess needs a notice for the gate and one for the shed. The practice PC has Notepad open with "
             "<strong>Open day</strong>. Click, or tap, <strong>File</strong>, then choose <strong>Print</strong>. Ask for 2 copies and print.</p>",
             {"open": [["notepad", {"path": NOTICE}]]},
             [("print", {"file": NOTICE, "copies": 2, "pages": "all", "orient": "portrait", "printer": "Home printer"})],
             [check("did", "Two copies of the Open day notice are sent to print",
                    "Open the Print window from the File menu, change Copies to 2 and choose Print.", act="print", args={"file": NOTICE, "copies": 2})],
             ["Open the File menu.", "Choose Print.", "Change Copies to 2.", "Choose the Print button."],
             "The Copies box starts at 1."),
        task("Your turn: a wide photo", "<p>Ivan would like the sunflower photo for the noticeboard. It is open in the Photos app. "
             "Click, or tap, <strong>Print</strong>. Choose <strong>Landscape</strong>, keep 1 copy, check the preview and print.</p>",
             {"open": [["photos", {"path": "Pictures/Sunflowers.jpg"}]]},
             [("print", {"file": "Pictures/Sunflowers.jpg", "copies": 1, "pages": "all", "orient": "landscape", "printer": "Home printer"})],
             [check("did", "One wide copy of the sunflower photo is sent to print",
                    "Choose Print in Photos, set Orientation to Landscape with 1 copy, then print.", act="print",
                    args={"file": "Pictures/Sunflowers.jpg", "orient": "landscape", "copies": 1})],
             ["Choose Print at the top of Photos.", "Change Orientation to Landscape.", "Look at the preview.", "Choose the Print button."],
             "Orientation is the box that says Portrait."),
        task("Your turn: which printer?", "<p>Tess is choosing a printer for the garden. Click, or tap, each card below, then the box it belongs to.</p>",
             {"lab": "match",
              "boxes": [{"id": "ink", "label": "Inkjet"}, {"id": "laser", "label": "Laser"}],
              "cards": [{"id": "liquid", "label": "Sprays liquid ink", "box": "ink", "why": "An inkjet sprays tiny drops of liquid ink."},
                        {"id": "powder", "label": "Uses toner powder", "box": "laser", "why": "A laser printer prints with a dry powder called toner."},
                        {"id": "photos", "label": "Usually better for photos", "box": "ink", "why": "Inkjets are usually better for colour photos."},
                        {"id": "fast", "label": "Usually faster for text", "box": "laser", "why": "Laser printers are usually faster and give crisp text."},
                        {"id": "dry", "label": "Ink may dry out", "box": "ink", "why": "Liquid ink can dry out if the printer is rarely used."},
                        {"id": "heat", "label": "Heat fixes the print", "box": "laser", "why": "A laser printer uses heat to fix the toner to the paper."}]},
             [("put", {"card": c, "box": b}) for c, b in [("liquid", "ink"), ("powder", "laser"), ("photos", "ink"), ("fast", "laser"),
                                                         ("dry", "ink"), ("heat", "laser")]],
             [check("is", "Every card is with the right printer", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put Sprays liquid ink in Inkjet.", "Put Uses toner powder in Laser.", "Put Usually better for photos in Inkjet.",
              "Put Usually faster for text in Laser.", "Put Ink may dry out in Inkjet.", "Put Heat fixes the print in Laser."],
             "Ink is wet. Toner is a dry powder."),
        fill("Put each word in its place.",
             ["Choose your [[printer]] by its name.", "Set how many [[copies]] you want.", "Check the [[preview]] to see how the page will look."],
             ["toner", "paper"], "Name, number and preview: check all three before you print."),
        quiz("Why look at the preview before you print?",
             ["To spot mistakes before they use paper", "To make the printer work much faster", "To save the file in your Documents", "To fill the printer with more ink"],
             "The preview shows the page as it should come out, so you can fix problems first."),
        learn("What you know now", "<p>You can send a notice or a photo to a printer and choose how it comes out. Tess has her notices ready for the open day. Next time something needs to go on paper, look at the preview first and choose only the pages you need.</p>",
              remember=["Check printer, copies, pages and preview.", "Print only what you need.", "Inkjet uses liquid ink. Laser uses toner powder."]),
    ),
    lesson("scan-a-page", "Scan a Page", "Turn a paper page into a file with a scanner or a phone.",
        learn("Paper into a file", "<p>Ivan has a paper form that must be sent by email. To <strong>scan</strong> it means to take a copy of it "
              "that a computer can keep.</p><!--term-->"
              "<p>A <strong>flatbed scanner</strong> has a flat glass plate and a lid. Many printers have one built in. Such a machine is called "
              "an <strong>all-in-one</strong>. Not every printer can scan.</p><!--term-->",
              terms=[term("Scan", "To copy a paper page into a file on a computer."),
                     term("Flatbed scanner", "A scanner with a glass plate that the page lies on.")]),
        learn("Lay the page down", "<p>Follow this order.</p>"
              + steps("Lift the lid.", "Put the page <strong>face down</strong> on the glass.", "Line it up with the corner mark.",
                      "Close the lid gently.", "Choose <strong>Preview</strong> or <strong>Scan</strong> in the scanning program.")
              + "<p>A <strong>preview</strong> is a quick look first. If the page is crooked or cut off, move it and preview again.</p>",
              image=pic("page-on-the-glass.svg", "Tess putting a form face down on the scanner glass, against the corner mark.")),
        learn("PDF or JPG?", "<p>A scan is saved as a file. Two kinds are common.</p>"
              + table(["Kind", "Good for"], ["PDF", "Forms and letters. Several pages can stay in one file."], ["JPG", "A single photo or picture."])
              + "<p>A scan is usually a <strong>picture</strong> of the page. You cannot change its words unless a program can read the text "
              "from the picture. Give each file a clear name, such as <em>Seed order</em>.</p><!--term-->",
              terms=[term("PDF", "A kind of file that keeps pages looking the same on different devices.")]),
        learn("How much detail?", "<p>Scanners ask for a <strong>resolution</strong>. This is how much detail they pick up, measured in "
              "<strong>dpi</strong>, or dots per inch.</p><!--term--><p>More dots keep more detail, but they also make a bigger file. "
              "About <strong>300 dpi</strong> is usually enough for documents. Use <strong>600 or more</strong> for a photo you want to make larger. "
              "<strong>Grey</strong> is often fine for plain black print.</p>",
              terms=[term("dpi", "Dots per inch: a measure of how much detail a scan has.")]),
        learn("No scanner? Use a phone", "<p>A phone camera can scan too, using a scanning app or a scan option in an app you already have.</p>"
              + bullets("Lay the page on a plain table in good light.", "Hold the phone flat above it.", "Get all four corners in.",
                        "Check that you can read the small print.")
              + "<p>Some forms show private details. Send them only to people who need them.</p>",
              image=pic("phone-scanning-a-page.svg", "Two hands holding a phone flat above a page on a table, with the whole page on its screen.")),
        task("Your turn: the seed order", "<p>Use the practice scanner to copy Tess's seed order form. Click or tap to open the lid, put the page face down and close the lid. "
             "Choose 300 dpi, scan, then save it as a <strong>PDF</strong> called <strong>Seed order</strong>.</p>",
             {"lab": "scan", "page": "Seed order form"},
             scan_do("colour", 300, "Seed order"),
             [check("is", "The scan has 300 dpi", "Choose 300 under Detail, then scan again.", what="dpi", is_=300),
              check("is", "It is saved as a PDF", "Scan the page, choose PDF and save.", what="saved.as", is_="pdf"),
              check("is", "The file is called Seed order", "Type Seed order as the file name, then save.", what="saved.name", is_="Seed order")],
             ["Open the lid.", "Choose Page face down.", "Close the lid.", "Choose 300.", "Choose Scan.",
              "Type Seed order as the file name.", "Choose PDF, then Save."],
             "The page goes on the glass before the lid closes."),
        task("Your turn: a small grey copy", "<p>Ivan wants a small file of the sign-up sheet, to read on screen. Click or tap to get the page "
             "onto the glass. The practice "
             "scanner is set to 600 dpi. Choose <strong>Grey</strong> and 150 dpi. Preview, scan and save it as a PDF called <strong>Sign up</strong>.</p>",
             {"lab": "scan", "page": "Open day sign-up sheet", "dpi": 600},
             scan_do("grey", 150, "Sign up", preview=True),
             [check("did", "You previewed the page", "With the page on the glass and the lid closed, choose Preview.", act="preview"),
              check("is", "The scan is grey", "Choose Grey, then scan again.", what="colour", is_="grey"),
              check("is", "The scan has 150 dpi", "Choose 150 under Detail, then scan again.", what="dpi", is_=150),
              check("is", "It is saved as a PDF called Sign up", "Scan, type Sign up, choose PDF and save.", what="saved", is_={"name": "Sign up", "as": "pdf"})],
             ["Open the lid.", "Choose Page face down.", "Close the lid.", "Choose Grey and 150.", "Choose Preview.", "Choose Scan.",
              "Type Sign up, choose PDF, then Save."],
             "Preview works only when the lid is closed over the page."),
        quiz("Which way does a page go on a flatbed scanner?",
             ["Printed side down, so the glass sees it", "Printed side up, so the lid can see it", "Standing on edge against the raised lid", "Folded in half with the print inside"],
             "The scanner looks up through the glass, so the printed side must touch it."),
        quiz("Tess has a form of three pages to send. Which is the best way to save it?",
             ["One PDF that holds all three pages", "Three JPG photos with no clear names", "One JPG that shows only page one", "A new text file typed from memory"],
             "A PDF keeps several pages together in order, in one file."),
        learn("What you know now", "<p>You can turn paper into a file that is ready to keep or send. Ivan's forms no longer need to sit in a damp shed. Use a flatbed scanner if you have one, or a phone camera in good light if you do not.</p>",
              remember=["Page face down, lined up, lid closed.", "PDF for forms and letters, JPG for a photo.", "About 300 dpi suits most documents."]),
    ),
    lesson("write-a-short-letter", "Write a Short Letter", "Set out a friendly letter, check it, save it and print it.",
        learn("Letters still matter", "<p>Tess writes to neighbours, the library and people who help in the garden. A letter is useful when someone "
              "has no email, or when you want them to have something on paper.</p>"
              "<p>You can write one in <strong>Notepad</strong>, the plain writing app you met earlier. Decide first: who is it for, and what do "
              "you want them to know or do? One clear purpose makes a letter short and easy to answer.</p>"),
        learn("The parts of a letter", "<p>Many letters follow this order. The layout differs a little between countries.</p>"
              + steps("Your address.", "The date.", "A <strong>greeting</strong>, such as <em>Dear Sam,</em>", "Your message.",
                      "A <strong>closing</strong>, such as <em>Kind regards,</em> or <em>Yours sincerely,</em>", "Your name.")
              + "<!--term--><!--term--><p>Leave an empty line between parts so each one is easy to find.</p>",
              terms=[term("Greeting", "The words that begin a letter, such as Dear Sam."),
                     term("Closing", "The polite words just before your name, such as Kind regards.")],
              image=pic("parts-of-a-letter.svg", "A letter with its parts labelled: address, date, greeting, message, closing and name.")),
        learn("Check before you print", "<p>Read your letter slowly, or say it aloud. Check names, dates and times.</p>"
              "<p>A <strong>spell check</strong> may underline a word that looks wrong. Not every PC or app has it, and it misses mistakes. "
              "For example, <em>form</em> typed instead of <em>from</em> is a real word, so it can slip through. The practice PC does not check spelling.</p>"
              "<!--term--><p>Then <strong>save</strong> the letter with a clear name before you print it.</p>",
              terms=[term("Spell check", "A tool that marks words that may be spelled wrongly.")]),
        task("Your turn: find three mistakes", "<p>Tess's letter to the library has three wrong words. It is open in Notepad. Click, or tap, in "
             "the text and fix all three. Then choose <strong>Save</strong>.</p>",
             {"files": {LIBRARY: LIBRARY_WRONG}, "open": [["notepad", {"path": LIBRARY}]]},
             [("note_type", {"text": LIBRARY_RIGHT}), ("note_save", {})],
             [check("file", "The library is spelled correctly and saved", "Look at the greeting. Fix the word, then save.",
                    path=LIBRARY, has="Dear City Library", lacks="Libary"),
              check("file", "The book is from the shelf, and saved", "Look for a real word in the wrong place, then save.",
                    path=LIBRARY, has="from your shelf"),
              check("file", "The last mistake is fixed and saved", "Read the line about planning the beds, then save.",
                    path=LIBRARY, has="using this book", lacks="thsi")],
             ["Change Libary to Library.", "Change form to from.", "Change thsi to this.", "Choose Save."],
             "One mistake is a real word, so read each line carefully."),
        task("Your turn: ask for seeds", "<p>Sam may have spare seeds. Click, or tap, in the empty Notepad and write Tess's letter. Include "
             "<strong>Dear Sam,</strong> a line asking for <strong>bean</strong> seeds, <strong>Kind regards,</strong> and <strong>Tess</strong>. "
             "Save it in Documents, Letters as <strong>Seed request</strong>, then print one copy.</p>",
             {"open": [["notepad", {}]]},
             [("note_type", {"text": SEEDS_TEXT}), ("note_save_as", {"path": SEEDS}),
              ("print", {"file": SEEDS, "copies": 1, "pages": "all", "orient": "portrait", "printer": "Home printer"})],
             [check("file", "Seed request is saved in Letters with all its parts",
                    "Save in Documents, Letters as Seed request, with Dear Sam, beans, Kind regards and Tess.",
                    path=SEEDS, has=["Dear Sam", "bean", "Kind regards", "Tess"]),
              check("did", "The saved letter is sent to print", "After saving, open the File menu, choose Print, then Print.",
                    act="print", args={"file": SEEDS})],
             ["Type the greeting, Dear Sam,", "Type a line asking for bean seeds.", "Type Kind regards, then Tess on a new line.",
              "Choose File, then Save as.", "Open Documents, then Letters.", "Name it Seed request and save.", "Choose File, Print, then Print."],
             "Save first, then print, so the printed page has a name."),
        learn("Word processors", "<p>Notepad is good for plain text. A <strong>word processor</strong>, such as Microsoft Word, offers many more "
              "layout choices, such as headings, bold words and pictures.</p><!--term-->"
              "<p>You do not need one for a short note. When you want a poster or a smart report, try the free "
              "<a href=\"../word-course/index.html\">Word course</a> on this site.</p>",
              terms=[term("Word processor", "An app for writing documents and setting out how they look.")]),
        fill("Complete these letter tips.",
             ["Put the [[date]] near the top.", "Begin with a [[greeting]], such as Dear Sam.", "End with a [[closing]], such as Kind regards, and your name."],
             ["password", "preview"], "Date, greeting and closing help the reader follow your letter."),
        quiz("Why should you still read a letter after a spell check?",
             ["It can miss a real word used wrongly", "It deletes the date from each letter", "It only works after you have printed", "It changes every name to a new one"],
             "A word such as form in place of from is spelled correctly, so a checker may not mark it."),
        learn("What you know now", "<p>You can write a clear letter, mend mistakes, save it and put it on paper. Sam will know just what Tess is asking for. When you need more layout choices than Notepad gives, a word processor is the next tool to try.</p>",
              remember=["Greeting, message, closing and name.", "Read it through yourself.", "Save, then print."]),
    ),
    lesson("make-the-pc-easier-to-use", "Something Went Wrong? Printing and Comfort",
        "Fix common printer trouble and make the screen easier to see and hear.",
        learn("Nothing comes out", warn("Parts inside a laser printer can be very hot. For a paper jam, switch off, let it cool and follow the maker's guide.")
              + "<p>Check the calm, simple things first.</p>"
              + bullets("Is the printer switched on?", "Is there paper, and is any stuck?", "Is there ink or toner?",
                        "Is the cable in, or is the Wi-Fi working?", "Does the print window show <strong>your</strong> printer?")
              + "<p>If it says <strong>offline</strong>, the PC cannot reach it. Turn the printer off and on, and restart the PC.</p>",
              image=pic("printer-first-checks.svg", "A printer with four things to check: power, paper, ink and cable.")),
        learn("The waiting line", "<p>Pages waiting to print stand in a line called the <strong>print queue</strong>. One stuck or paused job can "
              "hold up all the rest.</p><!--term--><p>On most Windows 11 PCs, open <strong>Settings</strong>, then <strong>Bluetooth &amp; devices</strong>, "
              "then <strong>Printers &amp; scanners</strong>. Choose your printer and <strong>Open print queue</strong>. There you can resume or "
              "cancel a job. Windows also has a printer troubleshooter in the <strong>Get Help</strong> app.</p>",
              terms=[term("Print queue", "The list of pages waiting to be printed.")]),
        task("Problem 1: the queue is stuck", "<p>Nothing is printing. Tess no longer needs the <strong>Shopping list</strong>, but the <strong>Plant list</strong> "
             "must still print. Both jobs are paused. Click, or tap, <strong>Home printer</strong>, then open its print queue. Cancel one job and "
             "resume the other.</p>",
             {"open": [["settings", {"page": "bluetooth/printers"}]],
              "state": {"dev": {"queue": [{"id": 1, "file": SHOPPING, "printer": "Home printer", "state": "paused"},
                                          {"id": 2, "file": PLANTS, "printer": "Home printer", "state": "paused"}]}}},
             [("queue_cancel", {"id": 1}), ("queue_resume", {"id": 2})],
             [check("is", "Only one job is left in the queue", "Cancel the Shopping list job.", what="dev.queue", len=1),
              check("is", "The Plant list is printing", "Choose Resume beside the Plant list.", what=f"dev.queue[file={PLANTS}].state", is_="printing")],
             ["Choose Home printer.", "Choose Open print queue.", "Cancel the Shopping list.", "Resume the Plant list."],
             "Read the file name before you press a button."),
        task("Problem 2: the wrong printer", "<p>Tess's pages are going to the library's printer. Click, or tap, <strong>Home printer</strong>. "
             "Make it the <strong>default</strong>, the one the PC picks first. Then print a test page on it.</p>",
             {"open": [["settings", {"page": "bluetooth/printers"}]],
              "state": {"dev": {"printers": [{"name": "Home printer", "def": False}, {"name": "Library printer", "def": True}]}}},
             [("printer_default", {"name": "Home printer"}), ("print", {"file": "Test page", "printer": "Home printer"})],
             [check("is", "Home printer is the default", "Open Home printer and choose Set as default.", what="dev.printers[name=Home printer].def", is_=True),
              check("did", "A test page went to Home printer", "On the Home printer page, choose Print test page.",
                    act="print", args={"file": "Test page", "printer": "Home printer"})],
             ["Choose Home printer.", "Choose Set as default.", "Choose Print test page."],
             "Both buttons are on the Home printer page."),
        learn("Words too small?", "<p>You can change the screen to suit your eyes. These choices are under <strong>Accessibility</strong> in "
              "Settings, which means help for seeing, hearing and using the PC.</p><!--term-->"
              "<p><strong>Text size</strong> makes only the words bigger: move the slider, then choose Apply. To make everything bigger, "
              "open <strong>System</strong>, <strong>Display</strong> and change <strong>Scale</strong>. With a keyboard, "
              "<strong>Windows key + U</strong> opens Accessibility.</p>",
              terms=[term("Accessibility", "Settings and tools that help people to see, hear and use a computer.")]),
        task("Problem 3: Ivan cannot read it", "<p>Ivan says the words are too small. The practice PC has <strong>Text size</strong> open. "
             "Click, or tap, the slider and set it to 125 or more. Then choose <strong>Apply</strong>.</p>",
             {"open": [["settings", {"page": "accessibility/textsize"}]]},
             [("set", {"key": "text_size", "value": 150})],
             [check("is", "Text size is 125 or more", "Move the slider to the right, then choose Apply.", what="set.text_size", min=125)],
             ["Move the Text size slider to 125 or more.", "Choose Apply."],
             "The sample words grow before you apply the change."),
        learn("Zoom and read aloud", warn("Narrator starts talking as soon as it is on. Its switch, or the same keys again, stops it.")
              + "<p><strong>Magnifier</strong> zooms in on part of the screen. <strong>Narrator</strong> is a <strong>screen reader</strong>: "
              "it reads the screen aloud. Turn either on in Accessibility settings.</p><!--term--><!--term-->"
              "<p>With a keyboard, <strong>Windows key + Plus</strong> starts Magnifier and <strong>Windows key + Esc</strong> closes it. "
              "<strong>Windows key + Ctrl + Enter</strong> turns Narrator on and off.</p>",
              terms=[term("Magnifier", "A Windows tool that makes part of the screen bigger."),
                     term("Screen reader", "A tool that reads what is on the screen aloud.")],
              image=pic("bigger-and-clearer.svg", "Ivan at a PC with large words, a magnifying glass over one line and a sound symbol.")),
        task("Problem 4: it zooms and talks", "<p>Something was pressed by mistake. The screen is zoomed in and Narrator is on. Click, or tap, "
             "the off button on each bar at the "
             "edge of the practice screen. It shows words or a cross. Turn both off. "
             "The practice Narrator shows words and makes no sound.</p>",
             {"set": {"narrator": True, "magnifier": True}},
             [("set", {"key": "narrator", "value": False}), ("magnify", {"to": "off"})],
             [check("is", "Narrator is off", "Find the Narrator bar and turn it off.", what="set.narrator", is_=False),
              check("is", "Magnifier is off", "Find the Magnifier bar and choose the way to exit it.", what="set.magnifier", is_=False)],
             ["Turn off Narrator with the button on its bar.", "Choose Exit Magnifier on its bar."],
             "Each tool has its own bar with a way to close it."),
        learn("Stronger contrast", "<p><strong>Contrast</strong> is how much one colour stands out from another. A <strong>contrast theme</strong> "
              "uses a few strong colours so words and buttons are easier to pick out. "
              "You find these under <strong>Accessibility</strong>, <strong>Contrast themes</strong>.</p>"
              "<p>Try it on the practice PC below. Choose <strong>Night sky</strong> or <strong>Desert</strong> and look around, then choose "
              "<strong>None</strong> to go back. On most Windows 11 PCs, you also choose <strong>Apply</strong>.</p><!--term-->",
              win={"open": [["settings", {"page": "accessibility/contrast"}]]},
              terms=[term("Contrast theme", "A set of strong colours that makes the screen easier to see.")]),
        quiz("Tess sends a page, but it waits and never prints. What is a good thing to check?",
             ["The print queue for a paused or stuck job", "The Recycle Bin for a copy of the printer", "The clock to see if it shows the right day", "The wallpaper to see if it has changed"],
             "A paused or stuck job can block the pages behind it. Cancel or resume it, and check the printer too."),
        learn("What you know now", "<p>You can deal with common printer trouble and set the screen up so that it is comfortable to use. "
              "If the printer still refuses, ask for help and say what you have tried. A clear message about what you saw helps them to help you.</p>",
              remember=["Check power, paper, ink, cable and printer name.", "Look in the print queue.", "Accessibility holds text size, Magnifier and Narrator."]),
    ),
    lesson("computer-section-10-quiz-and-project", "Section 10 Quiz and Project", "Check what you know, then get papers ready for the open day.",
        quiz("Which printer uses a dry powder called toner?",
             ["A laser printer, which fixes it with heat", "An inkjet printer, which sprays it in drops", "A flatbed scanner, which has a glass plate", "A screen reader, which speaks the words"],
             "Laser printers print with toner. Inkjets use liquid ink."),
        quiz("You need only the first page of a long list. What should you do in the print window?",
             ["Choose that one page under Pages", "Change the number of copies to one", "Turn the paper round to Landscape", "Set a new printer as the default"],
             "Copies says how many of each. Pages says which parts to print."),
        quiz("What does a higher dpi do to a scan?",
             ["Keeps more detail and makes a bigger file", "Loses some detail and makes a small file", "Turns the picture into words you can edit", "Sends the page straight to your printer"],
             "More dots mean more detail and more data to store. Choose what the job needs."),
        quiz("Which of these is a closing for a letter?",
             ["Kind regards, followed by your name", "Dear Sam, followed by a short comma", "The date, written near the top of it", "Your address, written on its own lines"],
             "A closing comes after the message and before your name."),
        quiz("Narrator has started talking by mistake. Which keys turn it off on a Windows keyboard?",
             ["Windows key, Ctrl and Enter together", "Windows key and the Plus key together", "Windows key and the letter P together", "Ctrl key and the letter S together"],
             "The same keys turn Narrator on and off. You can also use its switch in Accessibility settings."),
        task("Project 1: the tool loan form", "<p>A neighbour has signed a form to borrow the garden tools. Click or tap to scan it on the practice "
             "scanner, in "
             "<strong>colour</strong> at 300 dpi. Save it as a PDF called <strong>Tool loan</strong>.</p>",
             {"lab": "scan", "page": "Tool loan form"},
             scan_do("colour", 300, "Tool loan"),
             [check("is", "The scan has 300 dpi", "Choose 300, then scan again.", what="dpi", is_=300),
              check("did", "The page was scanned", "Put the page face down, close the lid and choose Scan.", act="scan"),
              check("is", "The scan is in colour and complete", "Keep Colour chosen, scan and save.", what="done", is_=True),
              check("is", "It is saved as a PDF called Tool loan", "Type Tool loan, choose PDF and save.", what="saved", is_={"name": "Tool loan", "as": "pdf"})],
             ["Open the lid.", "Put the page face down.", "Close the lid.", "Choose 300.", "Choose Scan.", "Type Tool loan, choose PDF, then Save."],
             "Colour is already chosen. Look at the Detail buttons.", project=True),
        task("Project 2: invite Mr Lee", "<p>Click, or tap, in Notepad and write an invitation. Include <strong>Dear Mr Lee,</strong> the words "
             "<strong>open day</strong> and <strong>Sunday</strong>, then <strong>Kind regards,</strong> and <strong>Tess</strong>. Save it in "
             "Documents, Letters as <strong>Invitation</strong>. Print 2 copies.</p>",
             {"open": [["notepad", {}]]},
             [("note_type", {"text": INVITE_TEXT}), ("note_save_as", {"path": INVITE}),
              ("print", {"file": INVITE, "copies": 2, "pages": "all", "orient": "portrait", "printer": "Home printer"})],
             [check("file", "Invitation is saved with its greeting and closing",
                    "Save in Documents, Letters as Invitation, with Dear Mr Lee, Kind regards and Tess.",
                    path=INVITE, has=["Dear Mr Lee", "Kind regards", "Tess"]),
              check("file", "The letter says what and when", "Add the words open day and Sunday, then save again.", path=INVITE, has=["open day", "Sunday"]),
              check("did", "Two copies are sent to print", "Open the Print window, set Copies to 2 and print.", act="print",
                    args={"file": INVITE, "copies": 2})],
             ["Type the letter with all its parts.", "Choose File, then Save as.", "Open Documents, then Letters.",
              "Name it Invitation and save.", "Choose File, then Print.", "Set Copies to 2 and print."],
             "Save first, then open Print and change the Copies box.", project=True),
        learn("What you know now", "<p>You can print, scan, write a letter and change the screen to suit the person using it. "
              "Tess's papers are ready for the open day.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with printers and with tools for seeing and hearing.</p>",
              remember=["Check the preview before you print.", "Scan face down and name the file.", "Accessibility settings can make a PC comfortable."]),
    ),
]

if __name__ == "__main__":
    write(10, L)
