"""Windows 11 course, Section 3: Files and Folders. See win_course_lib.py."""
from win_course_lib import *

# The diagrams of this section: file name in images/windows-course/ -> drawing brief. Own drawings only, 640x480,
# text 17px or more, no Microsoft logos, icons or wallpapers.
PICTURES = {
    "explorer-parts.svg": "A simple file window. Labels with leader lines: 'Address bar' on a path strip reading 'Documents > Cabinet'; 'Back and Up' on two arrow buttons; 'Buttons: New, Rename, Delete' on a toolbar; "
        "'Navigation pane' on a left list (Home, Desktop, Documents, Pictures); 'Folders and files' on a list with two folder shapes and two page shapes.",
    "folder-tree.svg": "A tree drawn top down with our own folder and page shapes: 'Documents' holds 'Cabinet'; 'Cabinet' holds two folders 'Orders' and 'Photos'; each holds two named files "
        "('Cups order', 'Popcorn order'; 'Foyer', 'Snack bar'). A side note: 'A folder inside a folder is a subfolder'.",
    "move-and-copy.svg": "Two rows. Top row 'Move': a file leaves folder A and appears in folder B, folder A is left empty. Bottom row 'Copy': the file stays in folder A and a twin appears in folder B. "
        "Small key labels 'Ctrl+X then Ctrl+V' and 'Ctrl+C then Ctrl+V'.",
    "file-name-parts.svg": "A large file name 'Price list.txt' split in two by a bracket under each part: 'Name (yours to choose)' and 'Ending (tells Windows the type)'. Below, three small page shapes: "
        "'.txt text', '.jpg picture', '.mp3 sound'.",
    "recycle-bin-journey.svg": "A file, an arrow labelled 'Delete' to a bin of our own drawing, an arrow labelled 'Restore' back to the folder. A second arrow from the file labelled 'Shift + Delete' goes to "
        "a crossed-out empty space captioned 'Gone for good'.",
}

C = "Documents/Cabinet"


def cab(files):
    """Omar's cabinet: names inside Documents/Cabinet -> text (None = a folder, {"kb": n} = a picture)."""
    return {f"{C}/{k}": v for k, v in files.items()}


def explorer(at=C):
    return [["explorer", {"path": at}]]


DELIVERIES = cab({"Deliveries/Week 1.txt": "Popcorn kernels arrive on Tuesday.\n", "Deliveries/Week 2.txt": "Lemonade arrives on Thursday.\n",
                  "Deliveries/Week 3.txt": "Paper cups arrive on Friday.\n", "Photos": None, "Photos/Foyer.jpg": {"kb": 900}})
LOOSE = cab({"Cups order.txt": "200 paper cups\n", "Popcorn order.txt": "5 sacks of kernels\n", "Foyer photo.jpg": {"kb": 900}, "Orders": None})
PRICES = cab({"Price list.txt": "Small popcorn: 3 pounds\nLarge popcorn: 5 pounds\n", "Backup": None})
BADNAMES = cab({"untitled.txt": "Lemonade order: 24 bottles\n", "IMG_0771.jpg": {"kb": 1400}})
MYSTERY = cab({"Note 1.txt": "Monday: sweep the foyer. Friday: clean the screen room.\n", "Note 2.txt": "Staff phone numbers. Noor: 100. Omar: 101.\n"})
OLD = cab({"Old menu.txt": "Last year's snacks\n", "Old photo.jpg": {"kb": 700}, "Price list.txt": "Small popcorn: 3 pounds\n"})
PHONE = cab({"Phone list.txt": "Popcorn man: 204. Cup shop: 318.\n", "Price list.txt": "Small popcorn: 3 pounds\n"})
MESS = cab({"Popcorn order.txt": "5 sacks of kernels\n", "Cups order.txt": "200 paper cups\n", "Foyer photo.jpg": {"kb": 900}, "Snack bar photo.jpg": {"kb": 1100},
            "untitled.txt": "Suppliers: Popcorn man 204, Cup shop 318.\n", "Old menu.txt": "Last year's snacks\n", "Cleaning rota.txt": "Monday: Riley. Friday: Omar.\n"})

L = [
    lesson("look-around-file-explorer", "Look Around File Explorer", "Open the app that shows your files and move between folders.",
        learn("Omar's cabinet", "<p>Omar, who runs the snack bar, keeps everything in one folder called <strong>Cabinet</strong>. He cannot find anything. You are going to sort it out.</p>"
              "<p>A <strong>file</strong> is one saved thing, such as a note or a photo. A <strong>folder</strong> is a box that holds files and other folders.</p><!--term--><!--term-->",
              terms=[term("File", "One saved thing on a PC, with its own name.", "Price list"), term("Folder", "A named box for files and other folders.", "Documents")]),
        learn("The file window", "<p><strong>File Explorer</strong> shows what is in your folders. Open it from the taskbar, or with <strong>Win + E</strong> (under <strong>Keys</strong> on the practice PC).</p><!--term--><!--term--><!--term-->"
              "<p>The list on the left takes you to main places. The strip at the top shows where you are now. On a phone, the left list hides behind a button.</p>",
              terms=[term("File Explorer", "The app for looking at and tidying your files.", "Win + E"), term("Navigation pane", "The list of places at the left of File Explorer."),
                     term("Address bar", "The strip that shows which folder you are in.", "Documents > Cabinet")],
              image=pic("explorer-parts.svg", "A File Explorer window with its address bar, buttons, navigation pane and file list labelled."),
              cheat=cheat(("Win + E", "Opens File Explorer"))),
        learn("In and out of folders", "<p>Double-click a folder to go inside. On a touch screen, tap it once to select it and tap it again.</p>"
              + table(["Button", "Takes you"], ["Back", "To where you were before"], ["Up", "To the folder that holds this one"], ["A name in the address bar", "Straight to that folder"])
              + "<p>A file opens in its own app when you double-click it.</p>",
              cheat=cheat(("Double-click a folder", "Goes inside"), ("Alt + Up", "Up one folder"))),
        learn("Try it: go for a walk", "<p>Explore. You cannot break anything here.</p>"
              + steps("Open <strong>File Explorer</strong> from the taskbar.", "Choose <strong>Documents</strong>, then open <strong>Cabinet</strong>.", "Open <strong>Deliveries</strong>.", "Use <strong>Up</strong>, then <strong>Back</strong>."),
              win={"files": DELIVERIES}),
        quiz("You are inside a folder and want the folder that holds it. Which button do you press?",
             ["The Up arrow", "The New button", "The Delete bin", "The Sort button"],
             "Up goes one level out. Back returns to the last place you looked at, which may be somewhere else."),
        task("Find out: when is the lemonade?", "<p>Omar asks which day the <strong>lemonade</strong> arrives. The answer is in the <strong>Deliveries</strong> folder inside Cabinet. Open the right file.</p>",
             {"files": DELIVERIES}, [("open", {"app": "explorer", "path": C + "/Deliveries"}), ("open", {"app": "notepad", "path": C + "/Deliveries/Week 2.txt"})],
             [check("window", "The file about lemonade is open", "Open each file in Deliveries and read it. Stop at the one that mentions lemonade.", app="notepad", path=C + "/Deliveries/Week 2.txt")],
             ["Open File Explorer.", "Click Documents, then open Cabinet.", "Open Deliveries.", "Double-click the file that mentions lemonade."], "Documents first, then two folders deeper."),
        task("Your turn: show Omar the photos", "<p>Omar is looking over your shoulder. Show him the <strong>Photos</strong> folder inside Cabinet.</p>",
             {"files": DELIVERIES}, [("open", {"app": "explorer", "path": C + "/Photos"})],
             [check("window", "File Explorer shows the Photos folder in Cabinet", "Go to Documents, then Cabinet, then Photos. The Pictures place on the left is a different folder.", app="explorer", path=C + "/Photos")],
             ["Open File Explorer.", "Click Documents.", "Open Cabinet.", "Open Photos."], "The folder you want is inside Cabinet, not Pictures. Read the address bar."),
        learn("What you know now", "<p>You can get to any folder.</p>",
              remember=["Files hold things. Folders hold files.", "Double-click to go in, Up to go out.", "The address bar tells you where you are."]),
    ),
    lesson("make-and-name-folders", "Make and Name Folders", "Create new folders, and give them names that make sense later.",
        learn("A home for each kind of thing", "<p>Before you move anything, make the boxes. Think which groups of files Omar has: orders, photos, rotas. Give each its own folder.</p>"
              "<p>A folder inside another folder is a <strong>subfolder</strong>.</p><!--term-->",
              terms=[term("Subfolder", "A folder that sits inside another folder.", "Orders inside Cabinet")],
              image=pic("folder-tree.svg", "Cabinet holds the subfolders Orders and Photos, each with files inside.")),
        learn("Make one", steps("Go to the place where the folder should live.", "Press <strong>New</strong> and choose <strong>Folder</strong>.", "Type the name while it is highlighted.", "Press Enter.")
              + "<p>On a keyboard, <strong>Ctrl + Shift + N</strong> does it in one go.</p>",
              cheat=cheat(("New > Folder", "Makes a folder"), ("Ctrl + Shift + N", "New folder"))),
        learn("Names Windows will not take", "<p>Some signs are banned in names: <strong>\\ / : * ? \" &lt; &gt; |</strong>. Dates with slashes are a common trap, so use dashes: <strong>16-10</strong>.</p>"
              "<p>Two things in the same folder cannot share a name. A good name says what is inside: <strong>Orders</strong> beats <strong>Stuff</strong>.</p>",
              cheat=cheat(("\\ / : * ? \" < > |", "Signs you cannot use in a name"))),
        learn("Try it: make a folder", "<p>Experiment in Documents.</p>"
              + steps("Open File Explorer and go to <strong>Documents</strong>.", "Make a folder called <strong>Test</strong>.", "Try to make another one called <strong>16/10</strong> and read the message.", "Delete Test when you are done."),
              win={"open": explorer("Documents")}),
        quiz("Which of these names will Windows accept for a folder?",
             ["Film night 16-10", "Film night 16/10", "Film night: Friday", "Film night? Friday"],
             "The slash, the colon and the question mark are not allowed. A dash is fine."),
        task("Your turn: two new boxes", "<p>Inside <strong>Documents > Cabinet</strong>, make two folders called <strong>Orders</strong> and <strong>Photos</strong>.</p>",
             {"files": cab({"Cups order.txt": "200 paper cups\n", "Foyer photo.jpg": {"kb": 900}}), "open": explorer()},
             [("mkdir", {"path": C + "/Orders"}), ("mkdir", {"path": C + "/Photos"})],
             [check("file", "There is an Orders folder in Cabinet", "In Cabinet, press New, choose Folder and name it Orders.", path=C + "/Orders", **{"is": "dir"}),
              check("file", "There is a Photos folder in Cabinet", "Make the second folder in Cabinet and name it Photos.", path=C + "/Photos", **{"is": "dir"})],
             ["Press New and choose Folder.", "Type Orders and press Enter.", "Press New and choose Folder again.", "Type Photos and press Enter."], "Make sure the address bar says Cabinet first."),
        task("Your turn: film night", "<p>Noor is planning a film night on <strong>16 October</strong>. In <strong>Documents</strong>, make a folder called <strong>Film night 16-10</strong>.</p>",
             {"open": explorer("Documents")}, [("mkdir", {"path": "Documents/Film night 16-10"})],
             [check("file", "The film night folder is in Documents", "Make it in Documents and type the name with a dash between the numbers.", path="Documents/Film night 16-10", **{"is": "dir"})],
             ["Press New and choose Folder.", "Type Film night 16-10.", "Press Enter."], "A slash is not allowed. What can stand in for it?"),
        learn("What you know now", "<p>The cabinet has drawers now.</p>",
              remember=["New > Folder makes a box.", "Choose names that say what is inside.", "Signs such as / : ? are not allowed."]),
    ),
    lesson("move-and-copy-files", "Move and Copy Files", "Put files where they belong, or make a spare copy to keep safe.",
        learn("Move or copy?", "<p><strong>Moving</strong> takes a file to a new place. <strong>Copying</strong> makes a twin and leaves the first one alone.</p><!--term--><!--term-->"
              "<p>Move a file when it is in the wrong folder. Copy it when you want a spare, or want to change one and keep the other.</p>",
              terms=[term("Move", "Send a file to another folder. It leaves the old one."), term("Copy", "Make a second file just like the first.")],
              image=pic("move-and-copy.svg", "Moving a file empties the old folder; copying leaves a file in both folders.")),
        learn("The buttons and the keys", table(["To", "Steps", "Keys"], ["Move", "Select, Cut, open the other folder, Paste", "Ctrl + X, Ctrl + V"], ["Copy", "Select, Copy, open the other folder, Paste", "Ctrl + C, Ctrl + V"])
              + "<p>Cut and Copy are the small buttons at the top of File Explorer, and in the right-click menu. Select several files with Ctrl and click, or by ticking the small boxes.</p>",
              cheat=cheat(("Ctrl + X then Ctrl + V", "Move files"), ("Ctrl + C then Ctrl + V", "Copy files"))),
        learn("Drag, or choose from a list", "<p>With a mouse you can drag a file onto a folder. On a touch screen, press and hold the file and choose <strong>Move to... (for touch)</strong> or <strong>Copy to... (for touch)</strong>. "
              "Those two belong to this practice PC.</p>"),
        learn("Try it: shuffle some files", "<p>Cabinet is open, with an empty Orders folder.</p>"
              + steps("Drag one order onto <strong>Orders</strong>, or cut and paste it.", "Press <strong>Undo</strong> in the three-dot <strong>See more</strong> menu, or Ctrl + Z.", "Copy the photo and paste it in the same folder."),
              win={"files": LOOSE, "open": explorer()}),
        quiz("You want to change a price list but keep the old one as well. What do you do first?",
             ["Copy it and change the copy", "Move it to another folder", "Cut it and do not paste it", "Delete it and start again"],
             "A copy gives you two files. You can change one and the old one stays as it was."),
        task("Your turn: file the orders", "<p>Move <strong>Cups order</strong> and <strong>Popcorn order</strong> into the <strong>Orders</strong> folder. Leave the photo where it is.</p>",
             {"files": LOOSE, "open": explorer()}, [("move", {"paths": [C + "/Cups order.txt", C + "/Popcorn order.txt"], "to": C + "/Orders"})],
             [check("file", "Cups order is in Orders", "Select Cups order and move it into Orders.", path=C + "/Orders/Cups order.txt"),
              check("file", "Popcorn order is in Orders", "Popcorn order still needs to go into Orders.", path=C + "/Orders/Popcorn order.txt"),
              check("gone", "No cups order is left lying loose", "Use Cut or drag, so the file does not stay behind.", path=C + "/Cups order.txt"),
              check("gone", "No popcorn order is left lying loose", "Use Cut or drag, so the file does not stay behind.", path=C + "/Popcorn order.txt"),
              check("file", "The photo has stayed in Cabinet", "Only the two orders go. Put the photo back.", path=C + "/Foyer photo.jpg", given=True)],
             ["Click Cups order.", "Hold Ctrl and click Popcorn order.", "Press Cut.", "Open Orders.", "Press Paste."], "Two files can travel together if you select both."),
        task("Your turn: a spare price list", "<p>Noor wants a safe spare. Put a <strong>copy</strong> of <strong>Price list</strong> in the <strong>Backup</strong> folder. The first one must stay.</p>",
             {"files": PRICES, "open": explorer()}, [("copy", {"paths": [C + "/Price list.txt"], "to": C + "/Backup"})],
             [check("file", "Backup has a price list", "Copy Price list, open Backup and paste.", path=C + "/Backup/Price list.txt", has="popcorn"),
              check("file", "The first price list is still in Cabinet", "You moved it. Press Start again and use Copy, not Cut.", path=C + "/Price list.txt", given=True)],
             ["Click Price list.", "Press Copy.", "Open Backup.", "Press Paste."], "Which of Cut and Copy leaves the file behind?"),
        learn("What you know now", "<p>Files go where they should.</p>",
              remember=["Cut and paste moves a file.", "Copy and paste makes a twin.", "Ctrl + Z undoes a move made by mistake."]),
    ),
    lesson("windows-rename-files", "Rename Files", "Give files clear names, so you know what is inside at a glance.",
        learn("Why names matter", "<p>Omar has files called <strong>untitled</strong> and <strong>IMG_0771</strong>. Which holds the lemonade order? Nobody knows without opening them.</p>"
              "<p>To <strong>rename</strong> a file is to give it a new name. What is inside does not change.</p><!--term-->",
              terms=[term("Rename", "Give a file or folder a new name.", "F2")]),
        learn("Three ways to rename", bullets("Select the file and press <strong>F2</strong>.", "Select it and press the <strong>Rename</strong> button.", "Right-click it (or press and hold) and choose <strong>Rename</strong>.")
              + "<p>Type the new name and press Enter. Press Esc to keep the old one.</p>",
              cheat=cheat(("F2", "Rename the selected file"), ("Esc", "Cancel a rename"))),
        learn("The part after the dot", "<p>Many names end with a dot and a few letters, such as <strong>.txt</strong> or <strong>.jpg</strong>. This <strong>file extension</strong> tells Windows which app should open it.</p><!--term-->"
              "<p>Windows often hides it. If you can see it, leave it alone when you rename.</p>",
              terms=[term("File extension", "The letters after the last dot that show the type of file.", ".jpg is a picture")],
              image=pic("file-name-parts.svg", "A file name split into the name and the ending, with examples of endings.")),
        learn("Try it: play with names", "<p>Rename these two however you like.</p>"
              + steps("Select <strong>untitled</strong> and press <strong>Rename</strong>.", "Type a silly name and press Enter.", "Try to give the second file the same name and read what happens."),
              win={"files": BADNAMES, "open": explorer()}),
        quiz("What does the ending .jpg on a file name tell you?",
             ["It is a picture file", "It is a very old file", "It is locked to one user", "It is kept on a stick"],
             "The ending shows the type of file. Windows uses it to pick an app."),
        task("Your turn: clear names", "<p>Rename <strong>untitled</strong> to <strong>Lemonade order</strong>, and <strong>IMG_0771</strong> to <strong>Poster photo</strong>.</p>",
             {"files": BADNAMES, "open": explorer()}, [("rename", {"path": C + "/untitled.txt", "to": "Lemonade order"}), ("rename", {"path": C + "/IMG_0771.jpg", "to": "Poster photo"})],
             [check("file", "Lemonade order is there", "Select untitled, press F2 and type Lemonade order.", path=C + "/Lemonade order.txt", has="Lemonade"),
              check("file", "Poster photo is there", "Rename the photo to Poster photo.", path=C + "/Poster photo.jpg"),
              check("gone", "untitled has gone", "Rename the old file, do not make a new one.", path=C + "/untitled.txt"),
              check("gone", "IMG_0771 has gone", "Rename the old photo, do not copy it.", path=C + "/IMG_0771.jpg")],
             ["Click untitled and press F2.", "Type Lemonade order and press Enter.", "Click IMG_0771 and press F2.", "Type Poster photo and press Enter."], "Spell the names as shown."),
        task("Find out, then name", "<p><strong>Note 1</strong> and <strong>Note 2</strong> say nothing about themselves. Open each one. Then rename the cleaning one <strong>Cleaning rota</strong> and the one with numbers <strong>Phone list</strong>.</p>",
             {"files": MYSTERY, "open": explorer()}, [("rename", {"path": C + "/Note 1.txt", "to": "Cleaning rota"}), ("rename", {"path": C + "/Note 2.txt", "to": "Phone list"})],
             [check("file", "Cleaning rota holds the cleaning jobs", "Read both notes. Give the one about sweeping the name Cleaning rota.", path=C + "/Cleaning rota.txt", has="sweep"),
              check("file", "Phone list holds the numbers", "Give the note with phone numbers the name Phone list.", path=C + "/Phone list.txt", has="numbers")],
             ["Double-click Note 1 and read it.", "Double-click Note 2 and read it.", "Rename Note 1 to Cleaning rota.", "Rename Note 2 to Phone list."], "Read before you name."),
        learn("What you know now", "<p>Good names save you from opening file after file.</p>",
              remember=["F2 or Rename changes a name.", "Leave the ending after the dot alone.", "Name files after what is inside."]),
    ),
    lesson("delete-and-get-back", "Delete and Get Back", "Clear out old files, and rescue one that went by mistake.",
        learn("Into the bin first", "<p>Select a file and press the <strong>Delete</strong> key, or the bin button in File Explorer. The file goes to the <strong>Recycle Bin</strong>, not away for good.</p><!--term-->"
              "<p>That gives you a second chance.</p>",
              terms=[term("Recycle Bin", "Where deleted files wait until the bin is emptied.")],
              image=pic("recycle-bin-journey.svg", "Delete sends a file to the Recycle Bin, Restore brings it back, and Shift plus Delete removes it for good."),
              cheat=cheat(("Delete", "Sends a file to the Recycle Bin"))),
        learn("Bringing it back", steps("Double-click the <strong>Recycle Bin</strong> on the desktop.", "Select the file.", "Press <strong>Restore</strong>.")
              + "<p>It returns to the folder it came from. <!--term-->Pressing <strong>Ctrl + Z</strong> straight after deleting works too.</p>",
              terms=[term("Restore", "Put a deleted file back where it was.")],
              cheat=cheat(("Restore", "Returns a file from the Recycle Bin"))),
        learn("When there is no way back", "<p><strong>Shift + Delete</strong> skips the bin. So does <strong>Empty Recycle Bin</strong> for everything inside it. Windows asks first: read before you say yes.</p>"
              "<p>Files deleted from a USB stick usually skip the bin as well.</p>",
              cheat=cheat(("Shift + Delete", "Deletes for good"), ("Empty Recycle Bin", "Removes everything in the bin"))),
        learn("Try it: delete and rescue", "<p>Practise on old junk.</p>"
              + steps("Delete <strong>Old menu</strong>.", "Open the <strong>Recycle Bin</strong> and restore it.", "Delete it again, then press Ctrl + Z in File Explorer."),
              win={"files": OLD, "open": explorer()}),
        quiz("Which of these removes a file without stopping in the Recycle Bin?",
             ["Shift + Delete", "The Delete key", "Ctrl + Z", "The F2 key"],
             "Shift + Delete deletes for good. The Delete key alone uses the bin."),
        task("Your turn: clear the old stuff", "<p>Delete <strong>Old menu</strong> and <strong>Old photo</strong> so they wait in the Recycle Bin. Keep the price list.</p>",
             {"files": OLD, "open": explorer()}, [("delete", {"paths": [C + "/Old menu.txt", C + "/Old photo.jpg"]})],
             [check("in_bin", "Old menu is in the Recycle Bin", "Select Old menu and press Delete. Do not use Shift.", name="Old menu.txt"),
              check("in_bin", "Old photo is in the Recycle Bin", "Old photo needs deleting too.", name="Old photo.jpg"),
              check("file", "The price list is safe", "Restore Price list from the Recycle Bin.", path=C + "/Price list.txt", given=True)],
             ["Click Old menu.", "Hold Ctrl and click Old photo.", "Press Delete."], "Leave the bin full this time."),
        task("Fix it: Omar's lost numbers", "<p>Omar deleted <strong>Phone list</strong> this morning and now needs it. Bring it back to Cabinet.</p>",
             {"files": PHONE, "before": [["delete", {"paths": [C + "/Phone list.txt"]}]]}, [("bin_restore", {"path": C + "/Phone list.txt"})],
             [check("file", "Phone list is back in Cabinet", "Open the Recycle Bin, select Phone list and press Restore.", path=C + "/Phone list.txt", has="318")],
             ["Double-click the Recycle Bin.", "Click Phone list.", "Press Restore."], "Where do deleted files wait?"),
        learn("What you know now", "<p>You can tidy without fear, as long as you know which deletes can be undone.</p>",
              remember=["Delete goes to the Recycle Bin.", "Restore puts a file back.", "Shift + Delete and emptying the bin are for good."]),
    ),
    lesson("windows-section-3-quiz-and-project", "Section 3 Quiz and Project", "Check what you know, then sort out Omar's cabinet.",
        quiz("What is a folder?",
             ["A named box that holds files and folders", "A single saved note, photo or music clip", "A list of the windows that are open now", "A place where copied words are being held"],
             "Folders group things. A file is one saved item."),
        quiz("Which keys open File Explorer?", ["Win + E", "Win + D", "Win + L", "Win + A"], "E is for Explorer. D shows the desktop, L locks and A opens quick settings."),
        quiz("You cut a file and paste it into another folder. What happens to it?",
             ["It moves to the new folder", "It stays in both folders", "It goes to the Recycle Bin", "It gets a new file ending"],
             "Cut and paste is a move. Copy and paste would leave it in both."),
        quiz("Which key starts renaming the file you have selected?", ["F2", "F4", "Esc", "Tab"], "F2 lets you type a new name. Enter keeps it."),
        quiz("You deleted a file an hour ago by mistake. Where do you look first?",
             ["In the Recycle Bin", "In the Start menu", "In quick settings", "In the clipboard"],
             "Deleted files wait in the Recycle Bin, where you can restore them."),
        quiz("Why is 'Orders' a better folder name than 'New folder'?",
             ["It tells you what is kept inside", "It takes up less room on the drive", "It makes the folder open much faster", "It stops anyone from deleting it"],
             "A name that describes the contents helps you find things later."),
        task("Project: tidy the cabinet", "<p>Time to finish Omar's Cabinet.</p>"
             + steps("Make folders called <strong>Orders</strong> and <strong>Photos</strong>.", "Move both orders into Orders and both photos into Photos.",
                     "<strong>untitled</strong> is a list of suppliers. Rename it <strong>Supplier list</strong>.", "Delete <strong>Old menu</strong>.", "Omar binned <strong>Cleaning rota</strong> by mistake. Bring it back."),
             {"files": MESS, "open": explorer(), "before": [["delete", {"paths": [C + "/Cleaning rota.txt"]}]]},
             [("mkdir", {"path": C + "/Orders"}), ("mkdir", {"path": C + "/Photos"}),
              ("move", {"paths": [C + "/Popcorn order.txt", C + "/Cups order.txt"], "to": C + "/Orders"}),
              ("move", {"paths": [C + "/Foyer photo.jpg", C + "/Snack bar photo.jpg"], "to": C + "/Photos"}),
              ("rename", {"path": C + "/untitled.txt", "to": "Supplier list"}), ("delete", {"paths": [C + "/Old menu.txt"]}), ("bin_restore", {"path": C + "/Cleaning rota.txt"})],
             [check("count", "Orders holds the two orders", "Make Orders in Cabinet and move both order files into it.", path=C + "/Orders", n=2),
              check("file", "The popcorn order is in Orders", "Move Popcorn order into Orders.", path=C + "/Orders/Popcorn order.txt"),
              check("file", "The cups order is in Orders", "Move Cups order into Orders.", path=C + "/Orders/Cups order.txt"),
              check("file", "The foyer photo is in Photos", "Make Photos in Cabinet and move both photos into it.", path=C + "/Photos/Foyer photo.jpg"),
              check("file", "The snack bar photo is in Photos", "Move Snack bar photo into Photos.", path=C + "/Photos/Snack bar photo.jpg"),
              check("file", "Supplier list has a clear name", "Rename untitled to Supplier list, and keep it in Cabinet.", path=C + "/Supplier list.txt", has="Suppliers"),
              check("in_bin", "Old menu is in the Recycle Bin", "Delete Old menu with the Delete key.", name="Old menu.txt"),
              check("file", "Cleaning rota is back", "Open the Recycle Bin and restore Cleaning rota.", path=C + "/Cleaning rota.txt")],
             ["Make the Orders and Photos folders.", "Select the two orders, Cut, open Orders and Paste.", "Go Up, select the two photos, Cut, open Photos and Paste.", "Go Up and rename untitled to Supplier list.",
              "Delete Old menu.", "Open the Recycle Bin and restore Cleaning rota."],
             "Folders first, then fill them.", project=True),
        learn("Section 3 done", "<p>Omar can find everything again. In Section 4 you will change settings to get the PC ready for the evening show.</p>"
              "<p>On your own PC, try one folder in Documents for schoolwork or a hobby.</p>",
              remember=["Make folders, then move files into them.", "Name things so you can find them.", "Check the Recycle Bin before you panic."]),
    ),
]
if __name__ == "__main__":
    write(3, L)
