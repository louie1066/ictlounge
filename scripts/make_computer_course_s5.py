"""Computer Basics (Beginner), Section 5: Files and Folders. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-5" is the brief for the 480x340 section picture.
PICTURES = {
    "file-name-and-place.svg": "One large sheet of paper with a folded corner and a few plain lines of writing on it, standing inside an open folder. "
        "A luggage label hangs from the sheet and reads 'Seed notes'. A second label beside the folder reads 'Documents'. Two short captions outside "
        "the drawing, joined by short straight lines that cross nothing: 'Its name' and 'Its place'.",
    "save-or-save-as.svg": "Two panels side by side. Left panel, heading 'Save': one sheet with a small pencil mark and a circle arrow back to itself, "
        "caption 'Same file'. Right panel, heading 'Save as': the first sheet stays as it was and a second sheet appears beside it with a different "
        "coloured label, captions 'Old file stays' and 'New file'.",
    "folders-inside-folders.svg": "A tidy tree of folder shapes. At the top one folder 'Documents'. Under it two folders, 'Garden' and 'Letters'. "
        "Under 'Garden' two sheets labelled 'Plant list' and 'Open day'. Under 'Letters' one sheet labelled 'Thank you'. Lines join them without "
        "crossing any text.",
    "move-or-copy.svg": "Two rows. Top row, heading 'Move': an empty dotted outline in the left folder and the sheet now in the right folder, caption "
        "'One file'. Bottom row, heading 'Copy': a sheet in the left folder and a matching sheet in the right folder, caption 'Two files'. A curved "
        "arrow goes above each pair of folders.",
    "bin-and-back.svg": "A folder on the left and a waste bin on the right. A curved arrow above goes from the folder to the bin, labelled 'Delete'. "
        "A curved arrow below goes from the bin back to the folder, labelled 'Restore'. Separately, at the far right, a torn-up sheet with a short "
        "label 'Emptied: gone'.",
    "phone-to-pc.svg": "A phone showing a photo of a sunflower on the left and a laptop on the right, with two clear routes between them. The top "
        "route goes through a cloud shape, labelled 'Cloud'. The bottom route is a cable joining the two devices, labelled 'Cable'. An open padlock "
        "beside the phone, labelled 'Unlock it'.",
    "section-5": "Section picture, 480x340: an open drawer of neat coloured folders on a potting bench, with a photo of a sunflower, a seed packet "
        "and a sheet of notes being filed. A small waste bin stands beside it. No words needed.",
}

CAMERA = {f"OneDrive/Camera/IMG_300{n}.jpg": {"kb": kb} for n, kb in [(1, 2100), (2, 2600), (3, 1900)]}
NOTE = "Seed notes\nSow beans in May\n"
PLANTS = "Planted this year\nTomatoes\nBeans\nSunflowers\nCarrots\n"

L = [
    lesson("make-and-save-a-file", "Make and Save a File", "Learn what a file is, then save your work with a name and a place.",
        learn("What is a file?", "<p>A <strong>file</strong> is one saved thing on a computer. A note is a file. So is a photo, or a song.</p><!--term-->"
              "<p>Every file has two things that help you find it again:</p>"
              + bullets("a <strong>name</strong>, such as Seed notes", "a <strong>place</strong>, such as Documents")
              + "<p>Tess wants to keep notes about her seeds. If she does not save them as a file, they can be lost when the window closes.</p>",
              terms=[term("File", "One saved thing on a computer, with a name and a place.", "A note or a photo")],
              image=pic("file-name-and-place.svg", "A sheet of notes with a name label, standing in a folder with a place label.")),
        learn("Save your work", warn("Save before you close. On the practice PC, closing Notepad throws away words that were not saved.")
              + "<p><strong>Save</strong> means keep this work as a file. The first time, the PC asks two questions: what <strong>name</strong>, "
              "and which <strong>place</strong>.</p><!--term-->"
              "<p>In Notepad, open <strong>File</strong> and choose <strong>Save</strong>. On a keyboard, you can hold <strong>Ctrl</strong> and press "
              "<strong>S</strong>. Some real versions of Notepad bring unsaved writing back next time. That is <strong>not</strong> the same as saving "
              "a file.</p>",
              terms=[term("Save", "Keep your work as a file, so it is there next time.", "Ctrl and S")]),
        task("Your turn: save the seed notes", "<p>Use <strong>Notepad</strong> on the practice PC. Click, or tap, in the empty page and type these two lines:</p>"
             "<p><strong>Seed notes<br>Sow beans in May</strong></p>"
             "<p>Open <strong>File</strong>, then choose <strong>Save as</strong>. Pick <strong>Documents</strong> in the list. "
             "Name the file <strong>Seed notes</strong>, then choose <strong>Save</strong>.</p>",
             {"open": ["notepad"]},
             [("note_type", {"text": NOTE}), ("note_save_as", {"path": "Documents/Seed notes.txt"})],
             [check("file", "A file named Seed notes is in Documents", "Use Save as. Choose Documents and type the name Seed notes.",
                    path="Documents/Seed notes.txt", is_="file"),
              check("file", "The note says when to sow the beans", "Type the line about beans, then save again.",
                    path="Documents/Seed notes.txt", has="beans")],
             ["Type the two lines in Notepad.", "Open File and choose Save as.", "Pick Documents.", "Type Seed notes as the name.", "Choose Save."],
             "Save as asks for both the name and the place."),
        learn("Save or Save as?", "<p>Both keep your work, but they do different jobs.</p>"
              + table(["Choice", "What happens", "Use it when"],
                      ["Save", "Changes go into the same file", "You are updating it"],
                      ["Save as", "A new file is made. The old one stays as it was", "You want both"])
              + "<p><strong>Save as</strong> is useful when last month's list is a good start for this month's. Give the new file a different name, "
              "or save it in a different place.</p><!--term-->",
              terms=[term("Save as", "Save your work as a new file, with a new name or place.")],
              image=pic("save-or-save-as.svg", "Save updates the same file. Save as keeps the old file and makes a new one.")),
        task("Your turn: a list for next year", "<p>Tess's <strong>Plant list</strong> is open in <strong>Notepad</strong>. She wants a list for next year, "
             "and wants this year's list left as it is. Click, or tap, after the last word, start a new line and type <strong>Carrots</strong>.</p>"
             "<p>Then open <strong>File</strong>, choose <strong>Save as</strong>, keep the <strong>Garden</strong> folder and use the name "
             "<strong>Plant list next year</strong>. Do not choose Save first.</p>",
             {"open": [["notepad", {"path": "Documents/Garden/Plant list.txt"}]]},
             [("note_type", {"text": PLANTS}), ("note_save_as", {"path": "Documents/Garden/Plant list next year.txt"})],
             [check("file", "The new list is in the Garden folder, with carrots", "Add Carrots, then use Save as with the name Plant list next year.",
                    path="Documents/Garden/Plant list next year.txt", has="Carrots"),
              check("file", "This year's list has not changed", "Close without saving, or choose Start again, then use Save as and not Save.",
                    path="Documents/Garden/Plant list.txt", lacks="Carrots", given=True)],
             ["Add Carrots on a new line.", "Open File and choose Save as.", "Keep the Garden folder.", "Name it Plant list next year.", "Choose Save."],
             "Save would change the old list. Save as makes a second one."),
        quiz("Ivan opens a letter, changes the name in it and wants to keep both letters. What should Ivan choose?",
             ["Save as, then give the new letter another name", "Save, then close the letter and open it again", "Close, then pick the choice that does not save", "Save, then type the old name into the letter"],
             "Save as makes a second file and leaves the first one as it was. Save would write over the first letter."),
        quiz("Which two things does a computer ask for the first time you save a new note?",
             ["A name for the file and a place to keep it", "A password for the file and a colour for it", "A size for the file and a date to remove it", "A printer for the file and how many copies"],
             "The name and the place are how you find the file again."),
        learn("What you know now", "<p>You can turn your typing into a file that stays on the PC, and make a second file from a first one. Next, you will sort files into folders so that they are easy to find.</p>",
              remember=["A file has a name and a place.", "Save before you close.", "Save updates a file. Save as makes a new one."]),
    ),
    lesson("folders-keep-order", "Folders Keep Order", "Use File Explorer to make folders and find files again.",
        learn("What is a folder?", "<p>A <strong>folder</strong> holds files, like a paper wallet holds sheets. A folder can hold other folders too.</p><!--term-->"
              "<p>Tess keeps garden things in a folder named <strong>Garden</strong>, inside <strong>Documents</strong>. Letters go in another folder. "
              "A few well named folders save a lot of hunting later.</p>",
              terms=[term("Folder", "A holder for files and other folders.", "Documents")],
              image=pic("folders-inside-folders.svg", "The Documents folder holding a Garden folder and a Letters folder, each with files inside.")),
        learn("Folders you already have", "<p><strong>File Explorer</strong> is the app that shows your files and folders. Open it from the "
              "<strong>taskbar</strong>. You can also right click, or press and hold, <strong>Start</strong>, or hold the Windows key and press "
              "<strong>E</strong>.</p><!--term-->"
              + table(["Folder", "What usually goes there"],
                      ["Documents", "Letters, lists and notes"],
                      ["Pictures", "Photos and drawings"],
                      ["Downloads", "Things you got from the internet"]),
              terms=[term("File Explorer", "The app for looking through files and folders.")]),
        learn("Try it: look around", "<p>This practice PC is safe to explore.</p>"
              + steps("Open <strong>File Explorer</strong> from the taskbar.",
                      "Choose <strong>Documents</strong> in the side list. On a small screen, first press the list button at the top.",
                      "Open <strong>Garden</strong> (double click, or tap twice).",
                      "Press <strong>Back</strong> to return to Documents."),
              win={}),
        task("Your turn: a folder for seeds", "<p>Tess has lots of seed lists coming. Use <strong>File Explorer</strong> on the practice PC to make a folder for them.</p>"
             "<p>Click, or tap, <strong>Documents</strong> in the side list. On a small screen, press the list button first. "
             "Choose <strong>New</strong>, then <strong>Folder</strong>. "
             "Type <strong>Seeds</strong> as its name and press Enter.</p>",
             {"open": ["explorer"]},
             [("go", {"path": "Documents"}), ("mkdir", {"path": "Documents/Seeds"})],
             [check("file", "There is a folder named Seeds inside Documents",
                    "Open Documents, make a new folder and name it Seeds. If it has another name, choose Rename.", path="Documents/Seeds", is_="dir")],
             ["Open Documents.", "Choose New, then Folder.", "Type Seeds.", "Press Enter."],
             "Open Documents before you make the folder."),
        learn("Find a file again", "<p>Forgot where something is? Search for it by name.</p>"
              + steps("Open <strong>File Explorer</strong>.", "Choose the folder to look in, such as Documents.",
                      "Type part of the name in the <strong>search box</strong> at the top.", "Open the file from the results.")
              + "<p>You can also use the search box on the taskbar of a real PC. One clear word from the name is often enough.</p>"),
        task("Your turn: where is that letter?", "<p>Ivan asks to see the <strong>thank you</strong> letter about the garden gate, and Tess cannot remember "
             "which folder it is in.</p>"
             "<p>Click, or tap, <strong>Documents</strong> in the side list of <strong>File Explorer</strong>. On a small screen, press the list button first. Type <strong>thank</strong> in the search box, "
             "then open the letter so that it shows in <strong>Notepad</strong>.</p>",
             {"open": ["explorer"]},
             [("go", {"path": "Documents"}), ("search", {"text": "thank", "where": "files"}),
              ("open", {"app": "notepad", "path": "Documents/Letters/Thank you.txt"})],
             [check("window", "The thank you letter is open in Notepad", "Search Documents for thank, then open the file in the results.",
                    app="notepad", path="Documents/Letters/Thank you.txt")],
             ["Open Documents.", "Type thank in the search box.", "Open Thank you from the results."],
             "The search box looks inside the folders in Documents too."),
        quiz("Tess got a seed leaflet from the internet. Which folder should she look in first?",
             ["Downloads, where things from the internet go", "Pictures, where photos and drawings are kept", "Music, where songs and other sounds are kept", "Videos, where films and recordings are kept"],
             "Files from the internet normally arrive in Downloads."),
        quiz("What is a folder for?",
             ["Holding files and other folders together", "Keeping the computer safe from any virus", "Making the writing inside a file larger", "Sending a file to another person's phone"],
             "A folder is a holder. It keeps related things in one place."),
        learn("What you know now", "<p>You can give files a home and track them down when they hide. File Explorer is the place to go whenever you want to see what you have saved and where it is.</p>",
              remember=["File Explorer shows files and folders.", "Make a folder with New, then Folder.", "Lost a file? Search for part of its name."]),
    ),
    lesson("move-copy-and-rename", "Move, Copy and Rename", "Take files where they belong and give them names that make sense.",
        learn("Move or copy?", "<p>These two look alike, so take a moment here.</p>"
              + bullets("<strong>Move</strong>: one file goes to a new place. It leaves the old place.",
                        "<strong>Copy</strong>: a second file is made. The first one stays where it was.")
              + "<p>After a copy there are <strong>two separate files</strong>. If you change one, the other does not change.</p><!--term--><!--term-->",
              terms=[term("Move", "Take a file from one place to another."), term("Copy", "Make a second file that matches the first.")],
              image=pic("move-or-copy.svg", "Moving leaves one file in the new folder. Copying leaves a file in both folders.")),
        learn("How to do it", "<p>Choose a file first. Right click it, or press and hold, to see its menu.</p>"
              + table(["To do this", "Choose"],
                      ["Move", "Cut, open the new folder, Paste"],
                      ["Copy", "Copy, open the new folder, Paste"],
                      ["Rename", "Rename, type, press Enter"])
              + "<p>Keyboard keys do the same: <strong>Ctrl+X</strong> cuts, <strong>Ctrl+C</strong> copies and <strong>Ctrl+V</strong> pastes. "
              "The practice PC also offers <strong>Move to</strong> and <strong>Copy to</strong> in the menu, which is handy on a touch screen.</p>"),
        learn("Good names", "<p>A good name tells you what is inside before you open it. <strong>Seed order May</strong> is better than "
              "<strong>Document 3</strong>.</p>"
              "<p>A name cannot contain any of these: <strong>\\ / : * ? \" &lt; &gt; |</strong></p>"
              "<p>Some names end in a dot and a few letters, such as <strong>.jpg</strong> for a photo or <strong>.txt</strong> for plain writing. "
              "This ending tells the PC what kind of file it is. If you can see it, leave it as it is.</p><!--term-->",
              terms=[term("File ending", "The dot and letters at the end of a file name.", ".jpg or .txt")]),
        task("Your turn: name the seedling photo", "<p>A photo called <strong>IMG_2041</strong> is in <strong>Downloads</strong>. It shows Tess's tomato seedlings.</p>"
             "<p>In the side list of <strong>File Explorer</strong>, click, or tap, <strong>Downloads</strong>. On a small screen, press the list button first. Right click the photo, or press and hold it, "
             "and choose <strong>Rename</strong>. Call it <strong>Tomato seedlings</strong> and press Enter.</p>",
             {"open": ["explorer"]},
             [("go", {"path": "Downloads"}), ("rename", {"path": "Downloads/IMG_2041.jpg", "to": "Tomato seedlings"})],
             [check("file", "The photo is named Tomato seedlings", "Rename IMG_2041 in Downloads. Check the spelling of the new name.",
                    path="Downloads/Tomato seedlings.jpg", is_="file")],
             ["Open Downloads.", "Open the photo's menu.", "Choose Rename.", "Type Tomato seedlings.", "Press Enter."],
             "Open the menu of the file, not of the empty space."),
        task("Your turn: move the shopping list", "<p>Tess's <strong>Shopping list</strong> is loose in <strong>Documents</strong>. It is all for the garden, "
             "so it belongs in the <strong>Garden</strong> folder.</p>"
             "<p>In <strong>File Explorer</strong>, click, or tap, <strong>Documents</strong>. Open the list's menu, then use "
             "<strong>Cut</strong> and <strong>Paste</strong> in Garden, or choose <strong>Move to</strong>.</p>",
             {"open": [["explorer", {"path": "Documents"}]]},
             [("file_cut", {"paths": ["Documents/Shopping list.txt"]}), ("file_paste", {"to": "Documents/Garden"})],
             [check("file", "The shopping list is in the Garden folder", "Move the list into Documents, then Garden.",
                    path="Documents/Garden/Shopping list.txt", is_="file"),
              check("gone", "No list is left loose in Documents", "You made a copy. Delete the one in Documents, or choose Start again and move it.",
                    path="Documents/Shopping list.txt")],
             ["Open Documents.", "Open the menu of Shopping list.", "Choose Cut.", "Open Garden.", "Paste."],
             "Move, not copy: only one list should be left."),
        task("Your turn: a picture for the poster", "<p>Ivan is making a poster and needs the <strong>Sunflowers</strong> photo in the <strong>Garden</strong> "
             "folder. Tess wants to keep it in <strong>Pictures</strong> too.</p>"
             "<p>In <strong>File Explorer</strong>, click, or tap, <strong>Pictures</strong>. Put a <strong>copy</strong> of the photo in "
             "Documents, then Garden.</p>",
             {"open": [["explorer", {"path": "Pictures"}]]},
             [("file_copy", {"paths": ["Pictures/Sunflowers.jpg"]}), ("file_paste", {"to": "Documents/Garden"})],
             [check("file", "The Garden folder has the sunflower photo", "Copy the photo and paste it in Documents, then Garden.",
                    path="Documents/Garden/Sunflowers.jpg", is_="file"),
              check("file", "The photo is still in Pictures", "You moved it. Copy it back into Pictures.", path="Pictures/Sunflowers.jpg", given=True)],
             ["Open Pictures.", "Open the menu of Sunflowers.", "Choose Copy.", "Open Documents, then Garden.", "Paste."],
             "You should end with two photos, one in each place."),
        fill("Choose the word for each job.",
             ["To make a second file and keep the first, use [[Copy]].",
              "To send the only file to a new folder, use [[Move]].",
              "To change what a file is called, use [[Rename]]."],
             ["Print", "Search"], "Copy gives you two files. Move keeps one, in a new place. Rename changes the name only."),
        quiz("Which is the most useful name for a list of plants bought in spring?",
             ["Plants bought spring", "New Text Document two", "List of some things", "Important do not lose"],
             "It says what is in the file, so you can spot it in a long list."),
        learn("What you know now", "<p>You can put each file where it belongs, under a name you will recognise. Before you press Paste, check which folder is open, so that the file lands where you meant it to.</p>",
              remember=["Move leaves one file. Copy makes two.", "Name a file after what is in it.", "Keep the file ending as it is."]),
    ),
    lesson("delete-and-get-back", "Something Went Wrong? Delete and Get Back", "Delete safely, rescue a file and track down a lost one.",
        learn("The Recycle Bin", "<p>When you delete a file from your PC, it normally goes to the <strong>Recycle Bin</strong> first. "
              "It waits there, so you can change your mind.</p><!--term-->"
              "<p>To rescue it, open the Recycle Bin on the desktop, choose the file, then choose <strong>Restore</strong>. "
              "It goes back to the folder it came from.</p>"
              "<p>Not every delete goes to the bin, as you will see soon.</p>",
              terms=[term("Recycle Bin", "Where deleted files from the PC normally wait, so you can get them back.")],
              image=pic("bin-and-back.svg", "Delete sends a file to the bin, Restore brings it back, and emptying the bin removes it.")),
        task("Your turn: clear out an old price list", warn("Read the file name before you delete it, so that you remove the right one.")
             + "<p>Last year's <strong>Old price list</strong> is in <strong>Downloads</strong> and Tess no longer wants it. "
             "In <strong>File Explorer</strong>, click, or tap, the file once to choose it, then choose <strong>Delete</strong>. "
             "Do not empty the Recycle Bin.</p>",
             {"open": [["explorer", {"path": "Downloads"}]], "files": {"Downloads/Old price list.txt": "Last year's prices\n"}},
             [("delete", {"paths": ["Downloads/Old price list.txt"]})],
             [check("in_bin", "The old price list is in the Recycle Bin", "Choose Old price list in Downloads, then Delete.", name="Old price list.txt")],
             ["Choose Old price list.", "Choose Delete."], "The Delete button has a bin picture. It is also in the file's menu."),
        task("Problem 1: the letter has gone", "<p>Ivan was tidying and deleted the <strong>Thank you</strong> letter by mistake. It has not been sent yet.</p>"
             "<p>On the practice PC desktop, open the <strong>Recycle Bin</strong> (double click, or tap twice). Choose the letter, "
             "then choose <strong>Restore</strong>.</p>",
             {"before": [["delete", {"paths": ["Documents/Letters/Thank you.txt"]}]]},
             [("open", {"app": "bin"}), ("bin_restore", {"path": "Documents/Letters/Thank you.txt"})],
             [check("file", "The thank you letter is back in Letters", "Open the Recycle Bin, choose Thank you and then Restore.",
                    path="Documents/Letters/Thank you.txt", is_="file")],
             ["Open the Recycle Bin.", "Choose Thank you.", "Choose Restore."],
             "The Recycle Bin is an icon on the desktop."),
        learn("Problem 2: I cannot find my file", "<p>A missing file is often saved somewhere you did not expect. Work through this list, one step at a time.</p>"
              + steps("Search for part of its name.", "Look in <strong>Downloads</strong> and <strong>Documents</strong>.",
                      "Look in the <strong>Recycle Bin</strong>.", "If you use OneDrive (Microsoft's online storage), look there too.")
              + "<p>When you find it, move it to where you expect it to be.</p>"),
        task("Problem 2: the lost bean plan", "<p>Tess saved a file called <strong>Bean plan</strong>, but it is not in the <strong>Garden</strong> folder "
             "where she expected it.</p>"
             "<p>Use <strong>File Explorer</strong> on the practice PC. Click, or tap, <strong>Downloads</strong> in the side list and look for the file there. On a small screen, press the list button first. "
             "Then move it into Documents, then Garden.</p>",
             {"open": ["explorer"], "files": {"Downloads/Bean plan.txt": "Bean plan\nTwo rows by the gate\n"}},
             [("go", {"path": "Downloads"}), ("move", {"paths": ["Downloads/Bean plan.txt"], "to": "Documents/Garden"})],
             [check("file", "Bean plan is now in the Garden folder", "Find the file in Downloads, then move it to Documents, then Garden.",
                    path="Documents/Garden/Bean plan.txt", is_="file"),
              check("gone", "It is no longer in Downloads", "You made a copy. Delete the one left in Downloads.", path="Downloads/Bean plan.txt")],
             ["Open Downloads.", "Open the menu of Bean plan.", "Choose Move to.", "Pick Garden, then choose Move here."],
             "Downloads is a common hiding place."),
        learn("Problem 3: the bin was emptied", warn("Emptying the Recycle Bin removes its files from it for good. Look through it before you choose Yes.")
              + "<p>After emptying, do not count on getting a file back. Special tools or a <strong>backup</strong> (a spare copy kept somewhere else) "
              "might help, but there is no promise.</p>"
              "<p>If it has happened, stop and ask someone you trust for help. Check any other place where you may have a copy, "
              "such as an email or a phone.</p>"),
        learn("Problem 4: it was on a memory stick", warn("A <strong>memory stick</strong> or memory card has no Recycle Bin. Delete a file there and it is gone at once.")
              + "<p>A memory stick is a small store that plugs into a USB port. Before you delete anything on one, check that you have a copy "
              "on the PC, and open that copy to make sure it works.</p>"
              "<p>If something important was deleted from a stick, stop using the stick and ask for help.</p>"),
        task("Can it come back?", "<p>Sort these for Tess. Click, or tap, a card, then the box it belongs in.</p>",
             {"lab": "match",
              "boxes": [{"id": "yes", "label": "Look in the Recycle Bin"}, {"id": "no", "label": "Not in the Recycle Bin"}],
              "cards": [{"id": "doc", "label": "Letter deleted from Documents", "box": "yes", "why": "Files deleted from the PC normally wait in the bin."},
                        {"id": "photo", "label": "Photo deleted from Pictures", "box": "yes", "why": "It was on the PC, so it normally goes to the bin."},
                        {"id": "stick", "label": "File deleted from a memory stick", "box": "no", "why": "A memory stick has no Recycle Bin."},
                        {"id": "card", "label": "Photo deleted from a memory card", "box": "no", "why": "A memory card has no Recycle Bin."},
                        {"id": "emptied", "label": "File in a bin that was then emptied", "box": "no", "why": "Emptying removes the files from the bin."}]},
             [("put", {"card": c, "box": b}) for c, b in [("doc", "yes"), ("photo", "yes"), ("stick", "no"), ("card", "no"), ("emptied", "no")]],
             [check("is", "Every card is in the right box", "Think about where the file was, and whether the bin has been emptied.", what="done", is_=True)],
             ["Put the letter and the Pictures photo in Look in the Recycle Bin.", "Put the other three cards in Not in the Recycle Bin."],
             "Sticks and cards are different from the PC."),
        quiz("You deleted a photo from your PC a minute ago by mistake. What is the best first move?",
             ["Open the Recycle Bin and restore the photo", "Empty the Recycle Bin and then search again", "Turn the PC off and wait until tomorrow", "Make a new folder with the same name as it"],
             "A file deleted from the PC is normally waiting in the bin. Emptying it would remove the photo."),
        quiz("Where does a file go when you delete it from a memory stick?",
             ["It is removed at once, with no bin to check", "It waits in the Recycle Bin on the desktop", "It moves by itself to the Downloads folder", "It stays hidden on the stick for one week"],
             "Memory sticks have no Recycle Bin, so check before you delete."),
        learn("What you know now", "<p>You can delete with care, restore from the bin and hunt for a file that has wandered. If something goes missing, stay calm. Search first, then check the Recycle Bin.</p>",
              remember=["Restore brings a file back from the Recycle Bin.", "Emptying the bin is for good.", "Memory sticks and cards have no bin."]),
    ),
    lesson("photos-from-your-phone", "Photos From Your Phone", "Bring photos to the PC by cable or through the cloud.",
        learn("Two ways across", "<p>Ivan took photos of the sunflowers on a phone. Tess wants them on the PC. There are two common ways.</p>"
              + bullets("A <strong>USB cable</strong> joins the phone to the PC.",
                        "The <strong>cloud</strong> passes them over the internet.")
              + "<p>Either way, the aim is the same: a copy of each photo in a folder you know, such as <strong>Pictures</strong>.</p>",
              image=pic("phone-to-pc.svg", "Photos going from a phone to a laptop either through the cloud or along a cable.")),
        learn("By cable: get the phone ready", "<p>Use a USB cable that can carry files. Some cables only charge.</p>"
              + steps("Plug the phone into the PC.", "<strong>Unlock</strong> the phone. A locked phone is not found.",
                      "If an iPhone asks whether to trust this computer, choose <strong>Trust</strong> or <strong>Allow</strong>.",
                      "On an Android phone, tap the message about USB charging and choose <strong>File transfer</strong>. The words can differ.")
              + "<p>Only allow this on a computer you know.</p>"),
        learn("By cable: bring them in", "<p>With the phone ready, use the <strong>Photos</strong> app on a real PC.</p>"
              + steps("Open <strong>Photos</strong>.", "Choose <strong>Import</strong>, which means bring in.", "Choose your phone.",
                      "Follow the steps on the screen.")
              + "<p>When it finishes, open a few of the photos on the PC to check that they arrived. Do that <strong>before</strong> "
              "you delete anything from the phone. The practice PC cannot connect a phone, so you will practise the cloud way.</p>"),
        learn("What is the cloud?", "<p>The <strong>cloud</strong> means files kept on a company's computers, which you reach over the internet. "
              "<strong>OneDrive</strong> is Microsoft's. It is not switched on for everyone.</p><!--term-->"
              "<p>A phone can be set to send photos there, and the PC can then show them when both use the same account.</p>"
              "<p>A Microsoft account comes with 5 GB of free space, shared with files attached to Outlook.com email. A GB is a measure of space. "
              "When it is full, you cannot add new files.</p>",
              terms=[term("Cloud", "Storage on a company's computers that you reach over the internet.", "OneDrive")]),
        learn("Delete with care", warn("Deleting a file from a synced OneDrive folder also removes it from the cloud and your other devices.")
              + "<p><strong>Synced</strong> means kept the same in each place. So it is not a spare copy that protects you from deleting.</p><!--term-->"
              "<p>If it happens, look in the Recycle Bin on the PC. Personal OneDrive also has its own recycle bin on its website, "
              "which keeps deleted files for up to 30 days.</p>",
              terms=[term("Sync", "Keep files the same in more than one place.")]),
        task("Your turn: save the garden photos", "<p>Three photos from Tess's phone are in <strong>OneDrive</strong>, in a folder called <strong>Camera</strong>. "
             "She wants copies in <strong>Pictures</strong>.</p>"
             "<p>Click, or tap, <strong>OneDrive</strong> in <strong>File Explorer</strong> and open <strong>Camera</strong> "
             "(double click, or tap twice). On a small screen, press the list button to see OneDrive, and swipe the row of buttons to the left to find <strong>See more</strong>. Choose all three with <strong>See more</strong>, then <strong>Select all</strong>. In See more again, choose "
             "<strong>Copy to</strong>, pick <strong>Pictures</strong>, then <strong>Copy here</strong>.</p>",
             {"open": ["explorer"], "files": CAMERA},
             [("go", {"path": "OneDrive/Camera"}), ("copy", {"paths": list(CAMERA), "to": "Pictures"})],
             [check("file", "The first photo is in Pictures", "Copy IMG_3001 into Pictures.", path="Pictures/IMG_3001.jpg"),
              check("file", "The second photo is in Pictures", "Copy IMG_3002 into Pictures.", path="Pictures/IMG_3002.jpg"),
              check("file", "The third photo is in Pictures", "Copy IMG_3003 into Pictures.", path="Pictures/IMG_3003.jpg"),
              check("count", "All three are still in the Camera folder", "Copy, do not move. Choose Start again if the folder is empty.",
                    path="OneDrive/Camera", n=3, given=True)],
             ["Open OneDrive, then Camera.", "Choose See more, then Select all.", "Choose See more, then Copy to.", "Pick Pictures.", "Choose Copy here."],
             "Copy keeps the photos in both places."),
        learn("If the photos do not show", "<p>Check the simple things in this order.</p>"
              + wrong("The phone is not found by cable: unlock it, and look on it for a question to allow.",
                      "Still nothing: try a cable that carries files, not one that only charges.",
                      "New photos are not in OneDrive: check that both devices are online and use the same account.",
                      "OneDrive says it is full: nothing new can be added until there is room.")),
        quiz("A phone is plugged in with a cable, but the PC cannot find it. What should you check first?",
             ["That the phone is unlocked and you allowed it", "That the PC has its Recycle Bin fully emptied", "That every photo on it has been given a name", "That the screen on the PC is turned up bright"],
             "A locked phone is not found, and the phone may be waiting for your permission."),
        quiz("You delete a photo from a synced OneDrive folder on your PC. What happens to it in the cloud?",
             ["It is removed there and on your other devices", "It stays there safely as a spare copy for ever", "It moves to the Pictures folder on your phone", "It is made smaller so that it takes less space"],
             "A synced folder keeps every place the same, and that includes deleting."),
        learn("What you know now", "<p>You can get photos from a phone and keep copies where you can find them. Open a few on the PC to check they are there before you remove anything from the phone.</p>",
              remember=["By cable: unlock the phone and allow the PC.", "The cloud keeps files on a company's computers.",
                        "Deleting a synced file removes it everywhere."]),
    ),
    lesson("computer-section-5-quiz-and-project", "Section 5 Quiz and Project", "Check what you know, then tidy the files for Tess's seed swap.",
        quiz("Which of these gives a file its two clues for finding it again?",
             ["Its name and the folder that it is kept in", "Its colour and the size of the screen used", "Its printer and the number of copies made", "Its sound and the speed of the computer"],
             "A file has a name and a place."),
        quiz("You changed a list and want to keep the old one too. What do you choose?",
             ["Save as, with a different name", "Save, then close it straight away", "Delete, then type it out again", "Close it and choose not to save"],
             "Save as makes a new file and leaves the old one alone."),
        quiz("After moving a file from Downloads to Documents, how many of it do you have?",
             ["One, and it is now in Documents", "Two, with one in each of the folders", "None, until you restart the computer", "One, and it is still in Downloads"],
             "Move takes the file to its new place. Copy would have made two."),
        quiz("What should you do before choosing Yes to empty the Recycle Bin?",
             ["Look inside for anything you still need", "Unplug the keyboard and the mouse first", "Rename all of your folders in Documents", "Save a new note with the date and the time"],
             "Emptying removes those files from the bin for good."),
        quiz("A saved file is not where you expected. What is a good first step?",
             ["Search for part of the file's name", "Make a new file with the same words", "Empty the Recycle Bin to make room", "Delete the folder and make another"],
             "Searching by name checks many folders at once."),
        task("Project: get ready for the seed swap", "<p>Tess is holding a seed swap. Use <strong>File Explorer</strong> and <strong>Notepad</strong> on the "
             "practice PC. To begin, click, or tap, <strong>Documents</strong>.</p>"
             + steps("Make a folder in Documents called <strong>Seed swap</strong>.",
                     "In Notepad, type a note with the word <strong>Sunday</strong> in it. Save it in Seed swap with the name <strong>Swap day</strong>.",
                     "Copy <strong>Sunflowers</strong> from Pictures into Seed swap.",
                     "Rename that copy <strong>Swap poster</strong>.",
                     "Delete <strong>Old swap list</strong> from Documents."),
             {"open": [["explorer", {"path": "Documents"}]], "files": {"Documents/Old swap list.txt": "Last year's seed swap\n"}},
             [("mkdir", {"path": "Documents/Seed swap"}), ("open", {"app": "notepad"}), ("note_type", {"text": "Seed swap on Sunday\n"}),
              ("note_save_as", {"path": "Documents/Seed swap/Swap day.txt"}), ("copy", {"paths": ["Pictures/Sunflowers.jpg"], "to": "Documents/Seed swap"}),
              ("rename", {"path": "Documents/Seed swap/Sunflowers.jpg", "to": "Swap poster"}), ("delete", {"paths": ["Documents/Old swap list.txt"]})],
             [check("file", "There is a Seed swap folder in Documents", "Open Documents and make a folder named Seed swap.",
                    path="Documents/Seed swap", is_="dir"),
              check("file", "The note Swap day is in the folder and mentions Sunday", "Save the note in Seed swap as Swap day, with Sunday in it.",
                    path="Documents/Seed swap/Swap day.txt", has="Sunday"),
              check("file", "The folder holds a picture named Swap poster", "Copy Sunflowers into Seed swap, then rename the copy.",
                    path="Documents/Seed swap/Swap poster.jpg", is_="file"),
              check("file", "The first photo is still in Pictures", "Copy the photo back into Pictures.", path="Pictures/Sunflowers.jpg", given=True),
              check("in_bin", "The old swap list is in the Recycle Bin", "Choose Old swap list in Documents, then Delete.", name="Old swap list.txt")],
             ["Make the folder Seed swap in Documents.", "Type the note in Notepad.", "Save it in Seed swap as Swap day.",
              "Copy Sunflowers into Seed swap.", "Rename the copy Swap poster.", "Delete Old swap list."],
             "Make the folder first, so there is somewhere to save and copy to.", project=True),
        learn("What you know now", "<p>You can make files, keep them in folders, move, copy and rename them, rescue deleted ones and bring photos across "
              "from a phone.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with files, including zip files and OneDrive.</p>",
              remember=["Name it well and know where you put it.", "Check before you delete, especially on a memory stick.",
                        "Keep copies of photos you care about."]),
    ),
]

if __name__ == "__main__":
    write(5, L)
