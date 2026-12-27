"""Windows 11 course, Section 2: Windows and Text. See win_course_lib.py."""
from win_course_lib import *

# The diagrams of this section: file name in images/windows-course/ -> drawing brief. Own drawings only, 640x480,
# text 17px or more, no Microsoft logos, icons or wallpapers.
PICTURES = {
    "window-move-resize.svg": "One window on a plain desktop. A hand-shaped pointer holds its title bar, with a four-way arrow beside it labelled 'Drag the title bar to move'. "
        "A double-headed diagonal arrow on the bottom right corner labelled 'Drag an edge or corner to resize'. A dashed outline shows where the window was.",
    "switch-windows.svg": "Three overlapping windows named 'Rota', 'Calculator' and 'Mail', Rota in front with a thick border and the label 'Window in front'. Below, a taskbar with three app buttons, "
        "each with a small mark under it, labelled 'One click brings a window forward'.",
    "notepad-save.svg": "Two steps side by side joined by an arrow. Left: a Notepad window with a star before the name 'Untitled' and the caption 'Not saved yet'. Right: a small 'Save as' box with a folder list "
        "(Desktop, Documents picked, Downloads), a 'File name' box holding 'Foyer notice' and a 'Save' button, captioned 'Choose a folder and a name'.",
    "clipboard-journey.svg": "Left: a page with one highlighted line. Middle: a clipboard shape holding that line, labelled 'Clipboard'. Right: a second page with the line arriving. "
        "First arrow labelled 'Copy (Ctrl+C) or Cut (Ctrl+X)', second labelled 'Paste (Ctrl+V)'. Under the pages: 'Copy keeps the line' and 'Cut takes it away'.",
    "right-click-menu.svg": "A mouse with its right button shaded, and a hand with one finger held down labelled 'Press and hold'. Both point to a short menu beside a file icon with the items "
        "Open, Cut, Copy, Rename, Delete.",
}

TIMES = {"Documents/Show times.txt": "Tonight at Moonlight\nThe Paper Boat starts at 6 pm.\n"}
NOTICE, OFFERS = "Documents/Foyer notice.txt", "Documents/Offers.txt"
OFFER = "Free popcorn refill tonight."
RULES = "Rules for the foyer\nNo drinks near the ticket machine.\nKeep the doors clear."
NOTES = {"Documents/Note A.txt": "Order 200 paper cups.\n", "Documents/Note B.txt": "The trailer starts at 7.45 pm.\n", "Documents/Note C.txt": "Omar is bringing the lemons.\n"}
THREE = {"files": NOTES, "open": [["notepad", {"path": "Documents/Note B.txt"}], ["notepad", {"path": "Documents/Note A.txt"}], ["notepad", {"path": "Documents/Note C.txt"}]]}
NOOR_NOTES = "Documents/Noor notes.txt"
REFILL = "Free popcorn refill after 8 pm."

L = [
    lesson("move-and-resize-a-window", "Move and Resize a Window", "Put a window where you want it, at the size you want.",
        learn("Move it by the top", "<p>Noor wants a <strong>notice for the foyer</strong>, so you will be working in windows all afternoon. First, learn to push them around.</p>"
              "<p>To move a window, point at its title bar, hold the mouse button, move, then let go. That is called <strong>dragging</strong>. On a tablet, drag with your finger.</p><!--term-->"
              "<p>A phone screen is too small for this, so there every window fills the screen. The other buttons still work.</p>",
              terms=[term("Drag", "Hold the button (or your finger) on something, move it, then let go.", "Drag a window by its title bar")],
              image=pic("window-move-resize.svg", "A window being dragged by its title bar, and resized by its bottom right corner.")),
        learn("Pull an edge to resize", "<p>Move the pointer to an edge or a corner of a window until it becomes a double arrow. Now drag. A corner changes the width and the height together.</p>"
              "<p>Without a mouse, on this practice PC click the small app picture at the left of the title bar. Choose <strong>Move</strong> or <strong>Size</strong>, use the arrow keys and press Enter. On your own PC, Alt + Space opens this menu in many apps.</p>",
              cheat=cheat(("Drag the title bar", "Moves a window"), ("Drag an edge or corner", "Changes the size"))),
        learn("Full screen and back", "<p>The square button, <strong>Maximize</strong> (maximise), makes a window fill the screen. The same button then says <strong>Restore</strong> and puts the old size back.</p><!--term--><!--term-->"
              "<p>Double-clicking the title bar does the same. <strong>Win + Up</strong> maximises too. On the practice PC, find it under the <strong>Keys</strong> button.</p>",
              terms=[term("Maximise", "Make a window fill the screen.", "The square button"), term("Minimise", "Hide a window on the taskbar without closing it.", "The short line button")],
              cheat=cheat(("Double-click the title bar", "Maximise or restore"), ("Win + Up", "Maximise the window"))),
        learn("Try it: push a window about", "<p>Calculator and Notepad are open.</p>"
              + steps("Drag <strong>Notepad</strong> by its title bar.", "Drag its bottom right corner to make it bigger.", "Press its <strong>Maximize</strong> button, then <strong>Restore</strong>.", "Right-click the title bar and look at the list."),
              win={"open": ["calc", "notepad"]}),
        quiz("A window fills the whole screen. Which button gives you back the smaller window?",
             ["Restore, the middle button at the top", "Close, the cross button at the far end", "Minimise, the button with a short line", "Start, the button at the middle below"],
             "When a window is maximised, the middle button changes to Restore. It puts the window back to its old size."),
        task("Your turn: room to write", "<p>Noor wants a long notice. Make <strong>Notepad</strong> fill the screen. You will need <strong>Calculator</strong> later, so hide it without closing it.</p>",
             {"open": ["calc", "notepad"]}, [("max", {"app": "notepad"}), ("min", {"app": "calc"})],
             [check("window", "Notepad fills the screen", "Use the square button at the top of the Notepad window.", app="notepad", state="max"),
              check("window", "Calculator is hidden but still open", "Bring Calculator to the front and use the button that hides it. Do not use the cross.", app="calc", state="min")],
             ["Click Maximize on Notepad.", "Click Calculator on the taskbar if it is hidden.", "Click Minimize on Calculator."], "Three buttons: one hides, one fills the screen, one closes."),
        task("Fix it: the giant window", "<p>Omar left File Explorer filling the whole screen. Put it back to its <strong>smaller size</strong>. Then bring the <strong>Notepad</strong> window to the front.</p>",
             {"open": [["notepad", {"path": "Documents/Snack list.txt"}], "explorer"], "before": [["max", {"app": "explorer"}]]},
             [("restore", {"app": "explorer"}), ("front", {"app": "notepad"})],
             [check("window", "File Explorer is its smaller size again", "Look at the top right of File Explorer. The middle button now has a different job.", app="explorer", state="normal"),
              check("window", "Notepad is in front", "Click the Notepad button on the taskbar.", app="notepad", front=True)],
             ["Click Restore on File Explorer.", "Click Notepad on the taskbar."], "The square button can also undo what it did."),
        learn("What you know now", "<p>Windows go where you put them.</p>",
              remember=["Drag the title bar to move, an edge to resize.", "Maximise fills the screen. Restore puts it back.", "Minimise hides but keeps your work."]),
    ),
    lesson("switch-between-windows", "Switch Between Windows", "Jump from one window to another and clear the screen in one go.",
        learn("The one in front", "<p>You can have lots of windows open, but you type into only one: the <strong>active window</strong>. It sits on top of the others.</p><!--term-->"
              "<p>Click any part of a window to bring it forward. If it is completely covered, click its app button on the taskbar. When an app has two or more windows, a list appears: pick one.</p>",
              terms=[term("Active window", "The window in front. Your typing goes into it.")],
              image=pic("switch-windows.svg", "Three overlapping windows with one in front, above a taskbar with a button for each app."),
              cheat=cheat(("Taskbar button", "Brings that app to the front"))),
        learn("Two quick switchers", table(["Way", "How", "Good for"],
              ["Task View", "Click its taskbar button, or Win + Tab", "Seeing every window as a small picture"],
              ["Alt + Tab", "Hold Alt and press Tab", "Jumping back to the last window"],
              ["Show desktop", "Win + D", "Hiding everything at once"])
              + "<!--term--><p>Your own PC takes these keys, so on the practice PC press <strong>Keys</strong> and choose from the list.</p>",
              terms=[term("Task View", "A screen that shows your open windows side by side so you can pick one.", "Win + Tab")],
              cheat=cheat(("Win + Tab", "Opens Task View"), ("Alt + Tab", "Switches to another window"), ("Win + D", "Shows the desktop"))),
        learn("Try it: jump around", "<p>Three apps are open.</p>"
              + steps("Click each taskbar button in turn.", "Click the <strong>Task View</strong> button and pick a window.", "Press <strong>Keys</strong>, then <strong>Alt+Tab</strong>.", "Press <strong>Win+D</strong> from the Keys list, then press it again."),
              win={"open": ["calc", "explorer", "mail"]}),
        quiz("You want to see all your open windows together and choose one. What should you use?",
             ["Task View, from the taskbar or Win + Tab", "The Start menu, from the Windows key", "The Close button on the front window", "The clock at the right end of the taskbar"],
             "Task View lays out your open windows as small pictures. Click the one you want."),
        task("Find out: the trailer time", "<p>Three notes are open. One of them says when the <strong>trailer</strong> starts. Find it and leave that window in front. Keep the other two open.</p>",
             THREE, [("open", {"app": "notepad", "path": "Documents/Note B.txt"})],
             [check("window", "The note about the trailer is in front", "Look through the notes one at a time. Stop on the one that talks about the trailer.", app="notepad", path="Documents/Note B.txt", front=True),
              check("window", "The cups note is still open", "Do not close any note. Press Start again and only switch.", app="notepad", path="Documents/Note A.txt", given=True),
              check("window", "The lemons note is still open", "Do not close any note. Press Start again and only switch.", app="notepad", path="Documents/Note C.txt", given=True)],
             ["Click Notepad on the taskbar.", "Pick a note from the list and read it.", "Stop on the note about the trailer."], "Notepad has one taskbar button for all three windows."),
        task("Your turn: a clear desk", "<p>Noor wants to see the desktop. <strong>Hide all the windows</strong>, but close none of them.</p>",
             {"open": ["calc", "explorer", "mail"]}, [("show_desktop", {})],
             [check("window", "Calculator is hidden, not closed", "Minimise Calculator, or use one key press that hides everything.", app="calc", state="min"),
              check("window", "File Explorer is hidden, not closed", "File Explorer still needs hiding.", app="explorer", state="min"),
              check("window", "Mail is hidden, not closed", "Mail still needs hiding.", app="mail", state="min")],
             ["Press the Keys button.", "Choose Win+D."], "There is a shortcut with D for desktop. Minimising one by one works too."),
        learn("What you know now", "<p>No window can hide from you now.</p>",
              remember=["The window in front gets your typing.", "Taskbar, Task View and Alt + Tab all switch windows.", "Win + D shows the desktop."]),
    ),
    lesson("type-and-save-in-notepad", "Type and Save in Notepad", "Write a note, give it a name and find a place to keep it.",
        learn("Plain words, nothing fancy", "<p><strong>Notepad</strong> is for simple text. It suits lists, short notes and the first draft of our foyer notice.</p><!--term--><!--term-->"
              "<p>The blinking line is the <strong>cursor</strong>. Letters appear where it is. Click to move it. Press Enter for a new line and Backspace to rub out.</p>",
              terms=[term("Notepad", "A simple app for writing plain text."), term("Cursor", "The blinking line that shows where your typing will go.")],
              cheat=cheat(("Enter", "Starts a new line"), ("Backspace", "Deletes the letter before the cursor"))),
        learn("Save it, or lose it", "<p>Until you <strong>save</strong> it, your writing is not a file yet. The practice Notepad loses unsaved text when you close it. Notepad on your own PC may bring it back next time, but do not rely on that. A star before the name in the title bar means there are unsaved changes. Notepad on your own PC may show a small dot on the tab instead.</p><!--term--><!--term-->"
              + steps("Open the <strong>File</strong> menu and choose <strong>Save as</strong>.", "Pick a folder, such as <strong>Documents</strong>.", "Type a name in <strong>File name</strong>.", "Press <strong>Save</strong>.")
              + "<p>After that, <strong>File</strong> then <strong>Save</strong> (or <strong>Ctrl + S</strong>) keeps your newest changes.</p>",
              terms=[term("Save", "Keep your work on the PC so you can open it again."), term("File name", "What you call a saved file so you can find it.", "Foyer notice")],
              image=pic("notepad-save.svg", "An unsaved note with a star in its title, and the Save as box with a folder and a file name."),
              cheat=cheat(("File > Save as", "Saves with a new name"), ("Ctrl + S", "Saves changes"))),
        learn("Try it: your first save", "<p>Practise on a spare note.</p>"
              + steps("Open <strong>Notepad</strong> from Start.", "Type your favourite film.", "Use <strong>File</strong>, then <strong>Save as</strong>, and name it <strong>My film</strong>.", "Watch the title change."),
              win={}),
        quiz("On the practice PC, the title of a Notepad window starts with a star. What does that tell you?",
             ["Some changes have not been saved yet", "The file is a favourite of the staff", "The window has been set to fill up", "The note can be read but not changed"],
             "The star warns you about unsaved changes. Save and it goes away."),
        task("Your turn: tonight's notice", "<p>Write a notice with the film <strong>The Paper Boat</strong> and the words <strong>Doors open at 7 pm</strong>. Save it in <strong>Documents</strong> with the name <strong>Foyer notice</strong>.</p>",
             {}, [("open", {"app": "notepad"}), ("note_type", {"text": "Tonight: The Paper Boat\nDoors open at 7 pm\n"}), ("note_save_as", {"path": NOTICE})],
             [check("file", "Foyer notice is saved in Documents", "Use File, then Save as. Choose Documents and type the name exactly.", path=NOTICE, **{"is": "file"}),
              check("file", "The notice has the film and the time", "Type both The Paper Boat and 7 pm, then save again.", path=NOTICE, has=["The Paper Boat", "7 pm"])],
             ["Open Start and click Notepad.", "Type the two lines.", "Open File and choose Save as.", "Click Documents.", "Type Foyer notice and press Save."], "Type first, then look in the File menu."),
        task("Fix it: the wrong time", "<p>Omar typed <strong>6 pm</strong> by mistake. The film starts at <strong>8 pm</strong>. Correct the open note and save it.</p>",
             {"files": TIMES, "open": [["notepad", {"path": "Documents/Show times.txt"}]]},
             [("note_type", {"text": "Tonight at Moonlight\nThe Paper Boat starts at 8 pm.\n"}), ("note_save", {})],
             [check("file", "The saved note says 8 pm", "Change the time, then use File and Save.", path="Documents/Show times.txt", has="8 pm"),
              check("file", "The wrong time is gone", "The saved file still says 6 pm. Remove it and save.", path="Documents/Show times.txt", lacks="6 pm")],
             ["Click just after the 6.", "Press Backspace and type 8.", "Open File and choose Save."], "Changing the words is only half the job."),
        learn("What you know now", "<p>You can write something and keep it for later.</p>",
              remember=["Save as gives a file its name and folder.", "A star (or a dot) by the name means unsaved.", "Ctrl + S saves often and fast."]),
    ),
    lesson("copy-cut-paste-undo", "Copy, Cut, Paste, Undo", "Reuse words instead of typing them again, and take back mistakes.",
        learn("Select first", "<p>Before you can copy anything, you must <strong>select</strong> it. Drag across the words so they are highlighted. On a touch screen, press and hold a word, then move the handles.</p><!--term-->"
              "<p><strong>Ctrl + A</strong> selects everything in the note.</p>",
              terms=[term("Select", "Highlight something so the next command works on it.")],
              cheat=cheat(("Ctrl + A", "Selects everything"))),
        learn("Copy or cut, then paste", "<p>Both put a copy on the <strong>clipboard</strong>, a hidden holding place. The difference is what stays behind.</p><!--term--><!--term--><!--term-->"
              + table(["Command", "Keys", "What happens"], ["Copy", "Ctrl + C", "The words stay where they were."], ["Cut", "Ctrl + X", "The words leave."], ["Paste", "Ctrl + V", "The words appear at the cursor."])
              + "<p>No keyboard? The same commands are in Notepad's <strong>Edit</strong> menu.</p>",
              terms=[term("Clipboard", "Where Windows holds what you copied or cut."), term("Cut", "Take something away, ready to paste it elsewhere."), term("Paste", "Put in what is on the clipboard.")],
              image=pic("clipboard-journey.svg", "A line is copied to the clipboard from one page and pasted into another."),
              cheat=cheat(("Ctrl + C", "Copy"), ("Ctrl + X", "Cut"), ("Ctrl + V", "Paste"))),
        learn("The take-back button", "<p><strong>Undo</strong> reverses your last change. Press it again to go back further. It is in the <strong>Edit</strong> menu, or press <strong>Ctrl + Z</strong>.</p><!--term-->",
              terms=[term("Undo", "Take back the last thing you did.", "Ctrl + Z")],
              cheat=cheat(("Ctrl + Z", "Undo"))),
        learn("Try it: copy and undo", "<p>Play with the snack list.</p>"
              + steps("Select one snack. Choose <strong>Edit</strong>, then <strong>Copy</strong>.", "Click at the end and choose <strong>Paste</strong>.", "Cut another snack.", "Choose <strong>Undo</strong> until the list is as before."),
              win={"open": [["notepad", {"path": "Documents/Snack list.txt"}]]}),
        quiz("You want the same line in two places. Which pair of commands do you use?",
             ["Copy the line, then paste it", "Cut the line, then undo it", "Select the line, then close it", "Save the line, then delete it"],
             "Copy leaves the line where it is and lets you paste it somewhere else."),
        task("Your turn: move an offer", "<p>The popcorn offer is in the wrong note. <strong>Cut</strong> the line <strong>" + OFFER + "</strong> from <strong>Offers</strong>, paste it into <strong>Foyer notice</strong> and save <strong>both</strong>.</p>",
             {"files": {NOTICE: "Tonight: The Paper Boat\nDoors open at 7 pm.\n", OFFERS: "Offers\nHalf price lemonade on Friday.\n" + OFFER + "\n"},
              "open": [["notepad", {"path": NOTICE}], ["notepad", {"path": OFFERS}]]},
             [("cut_text", {"text": OFFER}), ("note_save", {}), ("open", {"app": "notepad", "path": NOTICE}), ("paste_text", {}), ("note_save", {})],
             [check("file", "The notice now has the offer", "Paste the line into Foyer notice and save that window.", path=NOTICE, has=OFFER),
              check("file", "The offer has left Offers", "Cut the line in Offers, do not copy it, and save that window too.", path=OFFERS, lacks=OFFER),
              check("file", "The rest of the notice is still there", "Keep the film line. Use Undo, or press Start again.", path=NOTICE, has="The Paper Boat", given=True)],
             ["Select the popcorn line in Offers.", "Press Ctrl + X.", "Press Ctrl + S.", "Switch to Foyer notice with the taskbar.", "Click at the end and press Ctrl + V.", "Press Ctrl + S."],
             "Each window needs its own save."),
        task("Fix it: a cat on the keys", "<p>The cinema cat walked across the keyboard and the foyer rules vanished. Get them back. There is no need to type them again.</p>",
             {"files": {"Documents/Foyer rules.txt": RULES}, "open": [["notepad", {"path": "Documents/Foyer rules.txt"}]],
              "before": [["note_type", {"text": "Rules for the foyer\njjjjjjkkkk"}], ["note_type", {"text": "jjjjjjkkkkkkkkppp"}]]},
             [("undo", {}), ("undo", {})],
             [check("is", "The three rules are back as they were", "Use Undo more than once, until all the rules show.", what="wins[app=notepad].data.text", is_=RULES)],
             ["Open the Edit menu and choose Undo.", "Choose Undo again."], "One step back may not be enough."),
        learn("What you know now", "<p>Less typing, fewer mistakes.</p>",
              remember=["Select, then copy or cut, then paste.", "Cut moves. Copy repeats.", "Ctrl + Z takes back a mistake."]),
    ),
    lesson("the-right-click-menu", "The Right-Click Menu", "Open the short list of things you can do with whatever you point at.",
        learn("A menu that fits the thing", "<p>Point at something and press the <strong>right</strong> mouse button. A small <strong>menu</strong> appears with choices for that thing only.</p><!--term--><!--term-->"
              "<p>On a touch screen, press and hold. With a keyboard, press <strong>Shift + F10</strong>. Press <strong>Esc</strong> to shut the menu without choosing.</p>",
              terms=[term("Right-click", "Press the right mouse button to see choices.", "Press and hold on touch"), term("Menu", "A list of choices you can pick from.")],
              image=pic("right-click-menu.svg", "A right mouse button, or a long press, opens a menu with Open, Cut, Copy, Rename and Delete."),
              cheat=cheat(("Shift + F10", "Opens the right-click menu"), ("Esc", "Closes a menu"))),
        learn("On a file, or on empty space", "<p>The list changes with where you click.</p>"
              + table(["Right-click on", "You find"], ["A file", "Open, Cut, Copy, Rename, Delete"], ["Empty desktop", "View, Sort by, Paste, New, Display settings, Personalize"], ["A taskbar button", "Pin and close choices"])
              + "<p>On your own PC the menu may show a few of these as small picture buttons at the top.</p>"),
        learn("Try it: look before you pick", "<p>Explore the menus. Esc closes any of them.</p>"
              + steps("Right-click an empty part of the desktop and open <strong>View</strong>.", "Try <strong>Large icons</strong>.", "Right-click the <strong>Welcome</strong> file.", "Right-click the <strong>Recycle Bin</strong>."),
              win={}),
        quiz("You are using a tablet with no mouse. How do you open the right-click menu for a file?",
             ["Press on it and keep your finger still", "Tap it twice as fast as you possibly can", "Drag it down to the bottom of the screen", "Tap the clock and then tap on the file"],
             "A long press does the job of the right mouse button."),
        task("Your turn: a new note", "<p>Omar wants a shopping list right on the desktop. Use the right-click menu to make a <strong>new text document</strong> called <strong>Shopping</strong>.</p>",
             {}, [("new_file", {"path": "Desktop/Shopping.txt"})],
             [check("file", "Shopping is on the desktop", "Right-click empty desktop, choose New, then Text Document, and type the name Shopping before pressing Enter.", path="Desktop/Shopping.txt", **{"is": "file"})],
             ["Right-click an empty part of the desktop.", "Choose New, then Text Document.", "Type Shopping and press Enter."], "Look under New."),
        task("Fix it: messy desktop", "<p>Two files need attention. <strong>asdf</strong> is empty rubbish: delete it. <strong>posterz</strong> is badly named: rename it <strong>Poster ideas</strong>.</p>",
             {"files": {"Desktop/asdf.txt": "", "Desktop/posterz.txt": "A big moon over the title.\n"}},
             [("delete", {"paths": ["Desktop/asdf.txt"]}), ("rename", {"path": "Desktop/posterz.txt", "to": "Poster ideas"})],
             [check("gone", "asdf has gone", "Right-click asdf and choose Delete.", path="Desktop/asdf.txt"),
              check("file", "Poster ideas is on the desktop", "Right-click posterz, choose Rename and type Poster ideas.", path="Desktop/Poster ideas.txt", has="moon"),
              check("gone", "The old name has gone", "Rename the old file rather than making a new one.", path="Desktop/posterz.txt")],
             ["Right-click asdf and choose Delete.", "Right-click posterz and choose Rename.", "Type Poster ideas and press Enter."], "Both jobs start on the right mouse button."),
        learn("What you know now", "<p>When you wonder what you can do with something, ask it.</p>",
              remember=["Right-click, or press and hold, for choices.", "The menu depends on what you point at.", "Esc closes a menu safely."]),
    ),
    lesson("windows-section-2-quiz-and-project", "Section 2 Quiz and Project", "Check what you know, then finish the foyer notice.",
        quiz("How do you move a window with a mouse?",
             ["Drag it by its title bar", "Drag it by its close button", "Double-click its title bar", "Right-click its taskbar button"],
             "Hold the button on the title bar, move and let go. Double-clicking the title bar maximises instead."),
        quiz("Which key press hides every window so you can see the desktop?",
             ["Win + D", "Alt + F4", "Ctrl + S", "Ctrl + A"],
             "D stands for desktop. Alt + F4 closes a window, Ctrl + S saves and Ctrl + A selects everything."),
        quiz("What is the clipboard?",
             ["The place that holds what you cut or copied", "The list of files that you saved most recently", "The strip that shows your open apps and clock", "The folder where deleted files wait for you"],
             "Copy and cut put things on the clipboard. Paste takes them from there."),
        quiz("You deleted a paragraph by mistake. What is the quickest fix?",
             ["Press Ctrl + Z", "Press Ctrl + V", "Press Ctrl + A", "Press Ctrl + X"],
             "Ctrl + Z is Undo. It brings back what you just removed."),
        quiz("When do you use Save as instead of Save?",
             ["When you want to choose a name or place", "When you want to close without any change", "When you want to paste words into a note", "When you want to make the window bigger"],
             "Save as asks for a name and a folder. Save just keeps the changes in the same file."),
        quiz("How do you see the choices for one particular file?",
             ["Right-click the file", "Minimise the window", "Click the clock once", "Drag the title bar"],
             "The right-click menu belongs to the thing you point at."),
        task("Project: the foyer notice", "<p>Noor has left the offer in a note. Make the finished notice.</p>"
             + steps("Open a second Notepad window with <strong>File</strong>, then <strong>New window</strong>.", "Type <strong>Tonight at Moonlight</strong> and <strong>The Paper Boat, 8 pm</strong>.",
                     "Copy the offer line from <strong>Noor notes</strong> and paste it under your words.", "Save it in <strong>Documents</strong> as <strong>Tonight</strong>.", "Close Noor's notes. Make your notice fill the screen."),
             {"files": {NOOR_NOTES: "For the foyer notice:\n" + REFILL + "\n"}, "open": [["notepad", {"path": NOOR_NOTES}]]},
             [("open", {"app": "notepad"}), ("note_type", {"text": "Tonight at Moonlight\nThe Paper Boat, 8 pm\n"}), ("copy_text", {"text": REFILL}), ("paste_text", {}),
              ("note_save_as", {"path": "Documents/Tonight.txt"}), ("open", {"app": "notepad", "path": NOOR_NOTES}), ("close", {"app": "notepad"}),
              ("open", {"app": "notepad", "path": "Documents/Tonight.txt"}), ("max", {"app": "notepad"})],
             [check("file", "Tonight has your heading and the film", "Type both lines and save the file in Documents as Tonight.", path="Documents/Tonight.txt", has=["Tonight at Moonlight", "The Paper Boat", "8 pm"]),
              check("file", "The offer is in your notice", "Copy the whole offer line from Noor notes, paste it into your notice and save again.", path="Documents/Tonight.txt", has=REFILL),
              check("file", "Noor's notes still hold the offer", "Copy the line, do not cut it.", path=NOOR_NOTES, has=REFILL, given=True),
              check("window", "Noor's notes are closed", "Switch to Noor notes and close that window.", app="notepad", path=NOOR_NOTES, open=False),
              check("window", "The notice fills the screen", "Maximise the window that holds Tonight.", app="notepad", path="Documents/Tonight.txt", state="max")],
             ["Choose File, then New window.", "Type the two lines and press Enter.", "Switch to Noor notes, select the offer and press Ctrl + C.", "Switch back and press Ctrl + V.",
              "Choose File, Save as, Documents, name it Tonight and save.", "Close Noor notes.", "Click Maximize on your notice."],
             "Take the steps in order, and save after you paste.", project=True),
        learn("Section 2 done", "<p>The foyer has its notice, and you handled windows and words like a pro. In Section 3 you will sort out Omar's files.</p>"
              "<p>On your own PC, try making a shopping list in Notepad and saving it.</p>",
              remember=["Move, resize, switch and tidy your windows.", "Copy, cut, paste and undo save typing.", "Save your work with a clear name."]),
    ),
]
if __name__ == "__main__":
    write(2, L)
