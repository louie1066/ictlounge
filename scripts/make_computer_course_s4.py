"""Computer Basics (Beginner), Section 4: Your Desktop. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-4" is the brief for the 480x340 section picture.
PICTURES = {
    "desktop-parts.svg": "A screen with a plain garden-green background picture. Three small icons in a column at the top left (a bin, a folder, a page). "
        "A bar along the bottom with a few app squares in the middle and small symbols at the right end. Three labels with leader lines: "
        "'Background picture', 'Icons', 'Taskbar'.",
    "taskbar-corner.svg": "A large close up of the right end of a bar at the bottom of a screen: a signal fan, a speaker and a battery grouped "
        "together, then a time over a date. Labels above with leader lines: 'Wi-Fi', 'Sound', 'Battery', 'Time and date'.",
    "start-menu-areas.svg": "A panel opened above a taskbar with our own Start button of four round dots. Inside, from top to bottom: a long box with "
        "a magnifying glass, a grid of six plain app squares, a longer list of rows, and a small person symbol and a power symbol along the bottom. "
        "Labels beside the panel with leader lines: 'Search box', 'Pinned apps', 'All apps', 'Your account', 'Power'.",
    "window-buttons.svg": "One large window with an empty white page. Its top strip has a name on the left and three big buttons on the right: a short "
        "line, a square and a cross. Labels with leader lines: 'Title bar', 'Minimise', 'Maximise', 'Close'.",
    "front-and-back.svg": "Two overlapping windows on a plain background. The front one, fully seen, has a thick border and a plant drawing inside. "
        "The one behind shows only its top and side. A bar below has two app squares, one lit. Labels: 'In front', 'Behind'.",
    "show-desktop-icons.svg": "An empty desktop with a finger pressing on a blank space. A small menu is open with the word 'View', and beside it "
        "a second menu with a ticked line 'Show desktop icons'.",
    "section-4": "Section picture, 480x340: a monitor on a wooden table in a garden shed. The screen shows a background of hills and sunflowers, "
        "a few small icons, two overlapping windows and a bar along the bottom. A mug of tea stands well away from the computer. No words needed.",
}

THANKS = "Documents/Letters/Thank you.txt"
PLANTS = "Documents/Garden/Plant list.txt"
SHOPPING = "Documents/Shopping list.txt"


def running(name, app=None, cpu=1, mem=100, stuck=False):
    return {"name": name, "app": app, "cpu": cpu, "mem": mem, "stuck": stuck}


STUCK_CALC = {"state": {"run": [running("System", mem=900), running("Antimalware Service", cpu=2, mem=260), running("OneDrive", mem=140),
                                running("Calculator", "calc", cpu=0, mem=40, stuck=True)]},
              "open": ["calc"]}

L = [
    lesson("look-around-the-desktop", "Look Around the Desktop", "Get to know the background, icons, taskbar, clock and corner icons.",
        learn("Your starting place", "<p>Tess has signed in. The large screen in front of her is called the <strong>desktop</strong>. "
              "It is where you begin, and where you come back to.</p><!--term-->"
              "<p>The picture behind everything is the <strong>background</strong>, also called wallpaper. It is there to look nice. "
              "Choosing a different picture does not change your files.</p>",
              terms=[term("Desktop", "The main screen you see after signing in, with icons and the taskbar.")],
              image=pic("desktop-parts.svg", "A desktop with its background picture, small icons at one side and the taskbar along the bottom.")),
        learn("Icons on the desktop", "<p>The small pictures with names are <strong>icons</strong>. Each one stands for something you can open: "
              "an app, a folder or a file.</p><!--term-->"
              "<p>To open a desktop icon, <strong>double click</strong> it, or tap it twice. Most desktops have the <strong>Recycle Bin</strong>, "
              "where deleted files wait. Section 5 shows how to use it.</p>"
              "<p>On the practice PC you will also see File Explorer and a note called Welcome.</p>",
              terms=[term("Icon", "A small picture that stands for an app, a folder or a file.", "Recycle Bin")]),
        learn("The taskbar", "<p>The strip along the bottom is the <strong>taskbar</strong>. It usually stays in view while you work.</p><!--term-->"
              + bullets("The <strong>Start</strong> button opens your apps. It is in the middle unless someone has moved it.",
                        "The other icons there open apps you use a lot.",
                        "A small line under an icon shows that the app is open.")
              + wrong("The <strong>desktop</strong> is the whole working area.", "The <strong>taskbar</strong> is only the strip at its edge.",
                      title="Easy to mix up"),
              terms=[term("Taskbar", "The strip, usually at the bottom, with Start, your apps, the corner icons and the clock.")]),
        learn("The corner and the clock", "<p>At the far end of the taskbar are a few small icons. They show <strong>Wi-Fi</strong> (or other network), "
              "<strong>sound</strong> and, on a laptop or tablet, the <strong>battery</strong>.</p>"
              "<p>Choose them to open <strong>Quick Settings</strong>, a small panel for things such as volume and brightness.</p><!--term-->"
              "<p>Beside them is the <strong>clock</strong> with the date.</p>"
              + steps("On the practice PC, choose the small icons next to the clock.", "Look at the panel, then choose them again to close it.",
                      "Choose the clock and see what opens."),
              win={}, terms=[term("Quick Settings", "A small panel for everyday controls, such as sound, brightness and Wi-Fi.")],
              image=pic("taskbar-corner.svg", "The end of the taskbar with icons for Wi-Fi, sound and battery, then the time and date.")),
        task("Your turn: what does each part do?", "<p>Ivan is learning the screen too. Click, or tap, a card, then choose the box it belongs to. "
             "Do this in the sorting game below.</p>",
             {"lab": "match",
              "boxes": [{"id": "desk", "label": "On the desktop"}, {"id": "bar", "label": "Start and open apps"}, {"id": "corner", "label": "The corner of the taskbar"}],
              "cards": [{"id": "wall", "label": "Background picture", "box": "desk", "why": "The background fills the desktop behind everything."},
                        {"id": "bin", "label": "Recycle Bin icon", "box": "desk", "why": "The Recycle Bin is usually an icon on the desktop."},
                        {"id": "start", "label": "Start button", "box": "bar", "why": "Start sits on the taskbar and opens your apps."},
                        {"id": "line", "label": "A line under an app icon", "box": "bar", "why": "The line under a taskbar icon shows that the app is open."},
                        {"id": "sound", "label": "Speaker symbol", "box": "corner", "why": "The sound symbol is with the small icons in the corner."},
                        {"id": "clock", "label": "Time and date", "box": "corner", "why": "The clock sits at the far end of the taskbar."}]},
             [("put", {"card": c, "box": b}) for c, b in [("wall", "desk"), ("bin", "desk"), ("start", "bar"), ("line", "bar"),
                                                         ("sound", "corner"), ("clock", "corner")]],
             [check("is", "Every card is in its place", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put Background picture in On the desktop.", "Put Recycle Bin icon in On the desktop.", "Put Start button in Start and open apps.",
              "Put the line under an icon in Start and open apps.", "Put Speaker symbol in the corner box.", "Put Time and date in the corner box."],
             "Think about where on the screen you would look for it."),
        task("Your turn: Tess's welcome note", "<p>Someone has left a note for Tess on the practice PC. Find the <strong>Welcome</strong> icon on its "
             "desktop. Click, or tap, it twice and read the note.</p>",
             {}, [("open", {"app": "notepad", "path": "Desktop/Welcome.txt"})],
             [check("window", "The Welcome note is open", "Look for the icon named Welcome on the desktop, and open it.",
                    app="notepad", path="Desktop/Welcome.txt")],
             ["Find the Welcome icon on the desktop.", "Open it with a double click, or two taps."], "The icons are at the side of the screen."),
        fill("Choose the right word for each gap.",
             ["The strip with the Start button is the [[taskbar]].", "A small picture that opens something is an [[icon]].",
              "The picture behind everything is the [[background]]."],
             ["clock", "keyboard"], "The taskbar holds Start, icons open things and the background is the picture behind them."),
        quiz("Where would you look to see the time and date on most PCs?",
             ["At the far end of the taskbar", "In the middle of the background", "Inside the Recycle Bin icon", "On top of the Start button"],
             "The clock sits in the corner at the end of the taskbar, next to the small icons."),
        learn("What you know now", "<p>You can name the parts of the screen. When someone says \"look on the taskbar\", you know where to look. "
              "Next, you will open the Start menu and find your apps.</p>",
              remember=["The desktop is your starting place.", "Icons open apps, folders and files.",
                        "The taskbar has Start, open apps, corner icons and the clock."]),
    ),
    lesson("the-start-menu-first-steps", "The Start Menu", "Open Start, find an app, search for one and close the menu again.",
        learn("The door to your apps", "<p>An <strong>app</strong> is a program that does a job, such as a calculator. The <strong>Start menu</strong> "
              "is where you find your apps.</p><!--term-->"
              "<p>To open it, choose the <strong>Start</strong> button on the taskbar. On a keyboard, the <strong>Windows key</strong> does the same.</p>"
              "<p>On the practice PC, Start is the button with four round dots.</p>",
              terms=[term("Start menu", "The panel with your apps, a search box and the power button.")]),
        learn("What is inside", "<p>Your PC may look a little different, because updates change the layout. Look for these:</p>"
              + bullets("<strong>Pinned</strong> apps: favourites kept near the top.", "<strong>Recent</strong> or recommended things you may want again.",
                        "<strong>All</strong>: the apps on the PC. Some PCs have an <strong>All apps</strong> button instead.",
                        "Your <strong>account</strong> name.", "The <strong>power</strong> button, which you met in Section 2.")
              + "<p>If you cannot see something, scroll down inside the menu.</p><!--term-->",
              terms=[term("Pinned app", "An app fixed in a handy place so you can find it quickly.")],
              image=pic("start-menu-areas.svg", "The Start menu with a search box, pinned apps, a list of all apps, the account and the power button.")),
        learn("Search instead of hunting", "<p>A long list takes time to read. The <strong>search box</strong> is quicker.</p><!--term-->"
              + steps("Open Start.", "Choose the search box.", "Type the first few letters of what you want, such as <strong>calc</strong>.",
                      "Choose the right result.")
              + "<p>If nothing is found, check your spelling. On a tablet or phone, a keyboard appears on the screen when you choose the box.</p>",
              terms=[term("Search box", "A space where you type a word to find something.")]),
        learn("Try it: open and close", "<p>You do not have to open anything to look round. To close Start, choose the Start button again, "
              "press <strong>Esc</strong>, or click or tap an empty part of the desktop.</p>"
              + steps("Choose <strong>Start</strong> and look from top to bottom.", "Close it with the Start button.",
                      "Open it again.", "Close it by choosing an empty part of the desktop."),
              win={}),
        task("Your turn: seed sums", "<p>Tess needs to add up what the seeds will cost. Click, or tap, <strong>Start</strong> on the practice PC, "
             "then open <strong>Calculator</strong> from the pinned apps.</p>",
             {}, [("open", {"app": "calc"})],
             [check("window", "Calculator is open", "Open Start and look for Calculator under Pinned.", app="calc")],
             ["Choose Start.", "Choose Calculator under Pinned."], "Pinned apps are near the top of the menu."),
        task("Your turn: find the music player", "<p>Tess has a recording of birdsong and wants the app that plays it. It is not pinned. "
             "Click, or tap, <strong>Start</strong> on the practice PC, then type <strong>media</strong> in the search box and open "
             "<strong>Media Player</strong>.</p>",
             {}, [("search", {"text": "media", "where": "start"}), ("open", {"app": "player"})],
             [check("did", "You searched from Start", "Open Start, choose the search box and type the word media.", act="search", args={"where": "start"}),
              check("window", "Media Player is open", "Choose Media Player from the search results.", app="player")],
             ["Choose Start.", "Choose the search box.", "Type media.", "Choose Media Player."], "Type in the box at the top of the menu."),
        fill("Choose the right word for each gap.",
             ["An app kept near the top of Start is [[pinned]].", "To find an app by typing its name, use the [[search]] box."],
             ["power", "clock"], "Pinned apps are kept handy, and the search box finds things from the letters you type."),
        quiz("You opened the Start menu by mistake. How can you close it again?",
             ["Choose the Start button once more", "Turn the whole computer off and on", "Delete the pinned apps inside it", "Wait until the battery runs out"],
             "The Start button opens and closes the menu. Esc, or a click or tap on an empty part of the desktop, also works."),
        learn("What you know now", "<p>You can find an app on Tess's PC, even one that is not on show. You can also close the menu when you have finished. "
              "Next, you will work with the windows that apps open in.</p>",
              remember=["Start holds your apps, search and power.", "Type a few letters to find something.", "Choose Start again to close it."]),
    ),
    lesson("work-with-windows", "Work With Windows", "Open, hide, enlarge, move and close windows, and bring the one you want to the front.",
        learn("Apps open in windows", "<p>When you open an app, it appears in a box on the screen called a <strong>window</strong>. "
              "The strip across the top is the <strong>title bar</strong>. It shows the name of the app or file.</p><!--term--><!--term-->"
              "<p>At the right end of the title bar are three buttons. They work the same way in most windows, so you only need to learn them once.</p>",
              terms=[term("Window", "A box on the screen that holds one open app or folder."),
                     term("Title bar", "The strip along the top of a window, with its name and buttons.")],
              image=pic("window-buttons.svg", "A window with its title bar and the minimise, maximise and close buttons at the top right.")),
        learn("Three buttons", table(["Button", "Picture", "What it does"],
                    ["Minimise", "A short line", "Hides the window. The app stays open."],
                    ["Maximise", "A square", "Makes the window fill the screen."],
                    ["Close", "A cross", "Shuts the window."])
              + "<p>When a window is full size, the square changes to two squares. This is <strong>Restore</strong>, which brings back the smaller size.</p>"
              + wrong("<strong>Minimise</strong> puts a window out of sight. Choose its taskbar icon to get it back.",
                      "<strong>Close</strong> ends your visit. Save your work first.", title="Easy to mix up")),
        learn("Try it: move a window", "<p>On a mouse or touchpad, point at the title bar, hold the button down, move, then let go. This is "
              "<strong>dragging</strong>. On a touch screen, drag with a finger. A maximised window must be restored first.</p>"
              "<p>A narrow screen, such as a phone, has no room, so the practice windows stay put there. You can still use the three buttons.</p>"
              + steps("Move the <strong>Calculator</strong> by its title bar, if your screen is wide enough.",
                      "Try the square button, then try it again.", "Try the short line, then choose Calculator on the taskbar."),
              win={"open": ["calc"]}),
        task("Your turn: a big view of the photos", "<p>Tess wants to show Ivan her sunflowers. Click, or tap, <strong>Start</strong> on the practice "
             "PC and open <strong>Photos</strong>. Then make its window fill the screen.</p>"
             "<p>On a phone it already looks full. Press the square button all the same.</p>",
             {}, [("open", {"app": "photos"}), ("max", {"app": "photos"})],
             [check("window", "Photos is maximised", "Open Photos, then use the square button on its title bar.", app="photos", state="max")],
             ["Choose Start.", "Choose Photos.", "Choose the square Maximise button."], "The middle button of the three is the one."),
        task("Your turn: a sum on hold", "<p>Ivan interrupts Tess in the middle of a sum. Click, or tap, the button that hides the "
             "<strong>Calculator</strong> window on the practice PC without closing it.</p>",
             {"open": ["calc"]}, [("min", {"app": "calc"})],
             [check("window", "Calculator is hidden but still open", "Use the short line button. If you closed it, choose the Start again button below the PC.", app="calc", state="min")],
             ["Choose the Minimise button on Calculator."], "Look for the short line."),
        learn("Two windows at once", "<p>You can have several apps open. The window you chose last sits <strong>in front</strong>, and your typing goes there.</p>"
              "<p>To bring another forward, choose any part of it that you can see, or choose its icon on the taskbar. If an app has two windows open, "
              "a list may appear for you to pick from.</p>"
              "<p>On many touchpads and touch screens, a swipe up with <strong>three fingers</strong> shows all your open windows.</p>",
              image=pic("front-and-back.svg", "Two overlapping windows: one in front, fully seen, and one partly hidden behind it.")),
        task("Your turn: check the shopping list", "<p>Tess has her shopping list open behind a File Explorer window. Click, or tap, the "
             "<strong>Notepad</strong> icon on the practice PC's taskbar to bring the list to the front.</p>",
             {"open": [["notepad", {"path": SHOPPING}], "explorer"]}, [("front", {"app": "notepad"})],
             [check("window", "The shopping list is in front", "Choose Notepad on the taskbar.", app="notepad", path=SHOPPING, front=True)],
             ["Choose Notepad on the taskbar."], "The list is in Notepad."),
        task("Your turn: tidy away", "<p>Tess has finished her sums and read her email, but is still using the plant list. Click, or tap, the "
             "cross on <strong>Calculator</strong> and on <strong>Mail</strong>. Leave the plant list open.</p>",
             {"open": [["notepad", {"path": PLANTS}], "mail", "calc"]}, [("close", {"app": "calc"}), ("close", {"app": "mail"})],
             [check("closed", "Calculator is closed", "Use the cross on the Calculator window.", app="calc"),
              check("closed", "Mail is closed", "Bring Mail to the front, then use its cross.", app="mail"),
              check("window", "The plant list is still open", "Choose the Start again button below the PC, and leave the Notepad window open.", app="notepad", path=PLANTS, given=True)],
             ["Choose the cross on Calculator.", "Choose the cross on Mail."], "Use the taskbar if a window is hidden behind another."),
        quiz("You want a window out of the way for a moment, without closing it. Which button helps?",
             ["Minimise, the one with a short line", "Close, the one that has a cross on it", "Maximise, the one with a single square", "Power, the one found in the Start menu"],
             "Minimise hides the window and keeps the app open. Choose its taskbar icon to bring it back."),
        learn("What you know now", "<p>You are in charge of the windows on the screen. You can open an app, make it bigger, hide it, bring it back "
              "and close it when the job is done.</p>",
              remember=["Line hides, square fills the screen, cross closes.", "Drag the title bar to move a window.", "The window in front gets your typing."]),
    ),
    lesson("desktop-trouble", "Something Went Wrong?", "Get back a lost window, sound and light, and deal with an app that will not answer.",
        learn("Look before you worry", "<p>Screens change in surprising ways when a button is pressed by accident. Most changes can be undone.</p>"
              + steps("Look at the <strong>taskbar</strong>. Is the app still there?", "Look at the <strong>buttons</strong> at the top of the window.",
                      "Open <strong>Quick Settings</strong> to check sound and brightness.", "Change one thing, then look again.")
              + "<p>Tess has five problems below. Try each one on the practice PC.</p>"),
        task("Fault 1: the letter has vanished", "<p>Tess says: \"My thank you letter was here a moment ago!\" It has not been closed. Click, or tap, "
             "the right icon on the practice PC's <strong>taskbar</strong> to bring it back.</p>",
             {"open": [["notepad", {"path": THANKS}]], "before": [["min", {"app": "notepad"}]]}, [("front", {"app": "notepad"})],
             [check("window", "The letter is back on the screen", "Look on the taskbar for Notepad and choose it.",
                    app="notepad", path=THANKS, state="normal", front=True)],
             ["Choose Notepad on the taskbar."], "A minimised window waits on the taskbar."),
        task("Fault 2: one window covers everything", "<p>File Explorer fills the screen and Tess cannot see her desktop icons. Click, or tap, the "
             "<strong>Restore</strong> button, beside the cross, to make it smaller.</p><p>On a phone the window still looks full, "
             "because the screen is narrow.</p>",
             {"open": ["explorer"], "before": [["max", {"app": "explorer"}]]}, [("restore", {"app": "explorer"})],
             [check("window", "File Explorer is its smaller size", "Use the middle button of the three, not the cross.", app="explorer", state="normal")],
             ["Choose the Restore button on File Explorer."], "The two squares button is the one."),
        task("Fault 3: no sound at all", "<p>Ivan wants to play the open day video, but the PC is silent. Click, or tap, the small icons next to the "
             "clock. Turn <strong>Mute</strong> off and move the <strong>Volume</strong> slider to 30 or more.</p>"
             "<p>On a real PC, also check that speakers or headphones are connected and turned up.</p>",
             {"set": {"mute": True, "volume": 10}}, [("set", {"key": "mute", "value": False}), ("set", {"key": "volume", "value": 50})],
             [check("is", "Mute is off", "Open Quick Settings and choose the speaker button beside the volume slider.", what="set.mute", is_=False),
              check("is", "The volume is 30 or more", "Move the volume slider further along.", what="set.volume", min=30)],
             ["Choose the icons next to the clock.", "Choose the speaker button to turn Mute off.", "Move Volume to 50."],
             "Sound has two controls: mute and volume."),
        task("Fault 4: the screen is very dim", "<p>Tess can hardly read the screen. Click, or tap, the small icons next to the clock and move the "
             "<strong>Brightness</strong> slider to 60 or more.</p>"
             "<p>Not every PC has this slider. Many separate monitors have their own buttons, and some keyboards have brightness keys. "
             "The same steps turn a screen down if it is too bright.</p>",
             {"set": {"brightness": 15}}, [("set", {"key": "brightness", "value": 70})],
             [check("is", "The brightness is 60 or more", "Open Quick Settings and move the Brightness slider along.", what="set.brightness", min=60)],
             ["Choose the icons next to the clock.", "Move Brightness to 70."], "Look in the same panel as the volume."),
        learn("Where did my icons go?", "<p>If <strong>every</strong> desktop icon has gone, they may only be hidden. Right click, or press and hold, "
              "an empty part of the desktop. Choose <strong>View</strong>, then tick <strong>Show desktop icons</strong>.</p>"
              "<p>If only the <strong>Recycle Bin</strong> is missing, open <strong>Settings</strong>, then <strong>Personalisation</strong>, "
              "<strong>Themes</strong> and <strong>Desktop icon settings</strong>.</p>"
              "<p>The practice PC cannot hide its icons, so try this only if it happens to you.</p>",
              image=pic("show-desktop-icons.svg", "An empty desktop with a menu open at View and Show desktop icons ticked.")),
        learn("An app that does not answer", "<p>Sometimes one app stops reacting. <strong>Wait</strong> a little first. It may catch up.</p>"
              "<p>If it stays stuck, <strong>Task Manager</strong> can close it. On your own PC, right click, or press and hold, the Start button, "
              "then choose Task Manager.</p><!--term-->"
              + warn("Ending a task throws away work in that app that was not saved. Wait first, and end only the app that is stuck."),
              terms=[term("Task Manager", "A Windows tool that lists what is running and can close an app that is stuck.")]),
        task("Fault 5: the stuck calculator", warn("Ending a task loses unsaved work in that app.")
             + "<p>Tess has waited, and Calculator still will not answer. Click, or tap, <strong>Start</strong> on the practice PC and open "
             "<strong>Task Manager</strong>, found under All. Select <strong>Calculator</strong> in the list, then press <strong>End task</strong>.</p>",
             STUCK_CALC, [("open", {"app": "taskmgr"}), ("end_task", {"name": "Calculator"})],
             [check("closed", "The stuck Calculator has gone", "In Task Manager, select Calculator and press End task.", app="calc"),
              check("did", "You used End task on Calculator", "Open Task Manager from Start, select Calculator and press End task.",
                    act="end_task", args={"name": "Calculator"})],
             ["Choose Start.", "Choose Task Manager under All.", "Select Calculator.", "Press End task."],
             "You can also type task in the search box."),
        quiz("A window you were using has disappeared, but you did not close it. Where should you look first?",
             ["On the taskbar, for the app's icon", "In the Recycle Bin, for a deleted copy", "Behind the computer, at its cables", "In Settings, under the date and time"],
             "A window that vanishes has often been minimised. Its icon on the taskbar brings it back."),
        learn("What you know now", "<p>Most desktop surprises have a calm answer. If you are still stuck, save your work if you can, then restart the PC "
              "or ask someone you trust. Tell them what you saw.</p>",
              remember=["Lost window: look on the taskbar.", "Sound and light: check Quick Settings.", "Stuck app: wait, then Task Manager."]),
    ),
    lesson("computer-section-4-quiz-and-project", "Section 4 Quiz and Project", "Check what you know, then get Tess's screen ready for the day.",
        quiz("What is the desktop?",
             ["The main screen you work from after signing in", "The wooden table that the computer stands on", "The list of apps inside the Start menu", "The strip of buttons at the top of a window"],
             "The desktop is the starting screen, with its background picture, icons and taskbar."),
        quiz("Which part of the screen holds the Start button?",
             ["The taskbar", "The title bar", "The Recycle Bin", "The background"],
             "Start is on the taskbar, together with app icons, corner icons and the clock."),
        quiz("Tess cannot see Media Player among the pinned apps. What is a quick way to find it?",
             ["Type its name in the search box", "Restart the PC until it shows up", "Move the desktop icons around", "Make the screen much brighter"],
             "Search finds apps that are not pinned. A few letters are often enough."),
        quiz("A window is maximised. What does the middle button at the top now do?",
             ["Puts the window back to a smaller size", "Shuts the window and ends the app", "Hides the window away on the taskbar", "Opens a second copy of the same app"],
             "The middle button becomes Restore when a window fills the screen."),
        quiz("The PC is silent. Where can you check the volume and mute?",
             ["In Quick Settings, by the clock", "In the Recycle Bin on the desktop", "In the title bar of any window", "In the list of pinned apps"],
             "The small icons next to the clock open Quick Settings, with the volume slider and mute."),
        quiz("Why should you wait before ending a task that seems stuck?",
             ["It may recover, and ending it loses work", "It stops the screen from getting too bright", "It moves the window in front of the others", "It saves the file into the Recycle Bin"],
             "A slow app can catch up. Ending it throws away anything that was not saved."),
        task("Project: ready for the garden day", "<p>Tess is starting work. Click, or tap, on the practice PC to do these jobs.</p>"
             + steps("Close the File Explorer window left open from yesterday.", "Turn the volume up to 30 or more, in Quick Settings.",
                     "Open <strong>Calculator</strong>, then minimise it for later.", "Open <strong>Mail</strong> and maximise it."),
             {"open": ["explorer"], "set": {"volume": 0}},
             [("close", {"app": "explorer"}), ("set", {"key": "volume", "value": 40}), ("open", {"app": "calc"}), ("min", {"app": "calc"}),
              ("open", {"app": "mail"}), ("max", {"app": "mail"})],
             [check("closed", "File Explorer is closed", "Use the cross on File Explorer.", app="explorer"),
              check("is", "The volume is 30 or more", "Choose the icons next to the clock and move Volume along.", what="set.volume", min=30),
              check("window", "Calculator is open but hidden", "Open Calculator from Start, then use the short line button.", app="calc", state="min"),
              check("window", "Mail is maximised and in front", "Open Mail from the taskbar, then use the square button.", app="mail", state="max", front=True)],
             ["Choose the cross on File Explorer.", "Choose the icons by the clock and set Volume to 40.", "Choose Start, then Calculator.",
              "Choose Minimise.", "Choose Mail on the taskbar.", "Choose Maximise."],
             "Take one job at a time, in the order given.", project=True),
        learn("What you know now", "<p>You can find your way around the desktop, use Start, manage windows and put right common surprises. "
              "Tess's PC feels friendlier already.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with windows, Start and the taskbar.</p>",
              remember=["Desktop, taskbar and Start are your landmarks.", "Minimise hides, maximise enlarges, close shuts.",
                        "Check the taskbar and Quick Settings when something seems wrong."]),
    ),
]

if __name__ == "__main__":
    write(4, L)
