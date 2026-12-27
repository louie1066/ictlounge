"""Windows 11 course, Section 1: Meet the Desktop. See win_course_lib.py."""
from win_course_lib import *

# The diagrams of this section: file name in images/windows-course/ -> drawing brief. Own drawings only, 640x480,
# text 17px or more, no Microsoft logos, icons or wallpapers. The Start button is a 2x2 of round dots.
PICTURES = {
    "three-screens.svg": "Three small screens in a row (stacked in two rows if needed), joined by arrows. 1 labelled 'Lock screen': a dark blue picture with a large 15:40 and 'Monday 12 October'. "
        "2 labelled 'Sign in': a round person shape, the name Riley and a PIN box showing four dots. 3 labelled 'Desktop': a plain background with two simple icons and a bar along the bottom. "
        "Under the arrows: 'click or press a key' and 'type your PIN'.",
    "desktop-parts.svg": "One large screen, a desktop with a moon background, a Recycle Bin icon and a text file icon called Welcome at the top left, and a taskbar along the bottom. "
        "In the middle of the taskbar: a Start button (2x2 round dots), a search box, three simple app icons. At the right end: network, speaker and battery symbols, then 15:40 over 12/10/2026. "
        "Four labels with leader lines: 'Desktop', 'Icon', 'Taskbar', 'System tray'.",
    "start-menu-parts.svg": "A Start menu panel open above a taskbar. From top: a search box; a heading 'Pinned' with two rows of five simple app squares with short names; a heading 'Recent' with two file lines; "
        "a heading 'All' with a short alphabetical list; at the bottom a person shape with 'Riley' on the left and a power symbol on the right. Numbered labels beside the panel: 'Search', 'Pinned', 'Recent', 'All', 'Power'.",
    "window-buttons.svg": "One app window called Notepad with a few lines of pretend text. The title bar is large. The three buttons at the top right are drawn big: a short line, a square and a cross. "
        "Labels with leader lines: 'Title bar', 'Minimise (hide)', 'Maximise (fill the screen)', 'Close'.",
    "power-choices.svg": "Four equal cards in a 2x2 grid, each with our own simple symbol, a heading and two short lines. 'Lock' (padlock): 'Apps stay open' and 'Short break'. "
        "'Sleep' (crescent): 'Uses little power' and 'Back in seconds'. 'Shut down' (power symbol): 'Closes everything' and 'End of the day'. 'Restart' (circle arrow): 'Closes, then starts' and 'Fix a problem'.",
}

ROTA_UPDATE = "Security update, October 2026"
NOOR = {"notes": [{"id": 1, "app": "mail", "title": "Noor", "text": "Welcome! Please open the Welcome file on your desktop."},
                  {"id": 2, "app": "store", "title": "Updates ready", "text": "Some apps have updates."}]}
# Notepad has stopped answering.
FROZEN = {"state": {"run": [{"name": "System", "app": None, "cpu": 1, "mem": 900, "stuck": False},
                            {"name": "Antimalware Service", "app": None, "cpu": 2, "mem": 260, "stuck": False},
                            {"name": "OneDrive", "app": None, "cpu": 1, "mem": 140, "stuck": False},
                            {"name": "Notepad", "app": "notepad", "cpu": 0, "mem": 90, "stuck": True}],
                    "upd": {"list": [{"name": ROTA_UPDATE, "state": "restart"}]}},
          "open": [["notepad", {"path": "Documents/Snack list.txt"}]]}
SIGN_IN = [("power_on", {}), ("unlock", {}), ("signin", {"pin": "2580"})]

L = [
    lesson("windows-start-and-sign-in", "Start Up and Sign In", "Switch the PC on, get past the lock screen and sign in with a PIN.",
        learn("Your first day", "<p>Today you start work as <strong>Riley</strong>, the new helper at <strong>Moonlight Cinema</strong>. The cinema has one computer at the front desk. It sells the tickets, keeps the staff rota and prints the posters.</p>"
              "<p>It runs <strong>Windows 11</strong>. Windows is the program that starts first and runs everything else.</p><!--term-->"
              "<p>You will learn on a <strong>practice PC</strong> on this page. It cannot see or change your own computer, so click anything you like. Where we say click, tap if you have a touch screen.</p>",
              terms=[term("Windows", "The main program of a PC. It starts the computer and runs your apps.", "Windows 11")]),
        learn("Three screens on the way in", "<p>A PC that is off shows nothing. Press its <strong>power button</strong> and wait. Then you pass through three screens.</p>"
              + steps("The <strong>lock screen</strong> shows a picture, the time and the date. Click it, or press any key. On a real touch screen, swipe up.",
                      "The <strong>sign-in screen</strong> asks who you are.",
                      "The <strong>desktop</strong> appears. You are in.")
              + "<!--term--><!--term--><p>Why lock a PC at all? So that a visitor at the front desk cannot read your files.</p>",
              terms=[term("Lock screen", "The screen with the time that covers the PC until you sign in."),
                     term("Sign in", "Show the PC who you are, so it opens your own files.")],
              image=pic("three-screens.svg", "Three screens in order: the lock screen with the time, the sign-in screen with a PIN box, and the desktop.")),
        learn("Your PIN", "<p>Most people sign in with a <strong>PIN</strong>: a short secret number for that one PC. Some PCs can also use your face or a finger.</p><!--term-->"
              "<p>Riley's practice PIN is <strong>2580</strong>. A real PIN should be harder to guess, and nobody else should know it.</p>"
              "<p>If you forget a real PIN, look for <strong>I forgot my PIN</strong> under the PIN box.</p>",
              terms=[term("PIN", "A secret number that signs you in on one PC.")],
              cheat=cheat(("PIN", "Your secret sign-in number for one PC"), ("I forgot my PIN", "The link under the PIN box if you cannot remember it"))),
        quiz("A visitor asks for your PIN so they can quickly check the film times. What should you do?",
             ["Keep it secret and look up the times for them", "Tell them, then change it some time next week", "Write it on a note and stick it on the screen", "Say it quietly so that only they can hear it"],
             "A PIN opens your files and everything you can do. Help the visitor yourself and keep the PIN to yourself."),
        learn("Try it: get to the desktop", "<p>This practice PC is switched off. Bring it to life.</p>"
              + steps("Press the <strong>power button</strong> on the dark screen.", "Click the lock screen.", "Type <strong>2580</strong> and press Enter.", "Curious about a wrong PIN? Press <strong>Start again</strong> and type 1111 first. Nothing bad happens."),
              win={"power": "off"}),
        task("Your turn: open up the front desk", "<p>It is 15:40 and the first film starts soon. The front desk PC is off. Get to the desktop.</p>",
             {"power": "off"}, SIGN_IN,
             [check("is", "You are signed in and the desktop shows", "Switch the PC on, open the lock screen, then type Riley's PIN.", what="power", is_="on")],
             ["Press the power button.", "Click the lock screen.", "Type 2580 in the PIN box.", "Press Enter."], "The PIN is in this lesson. There are three screens to pass."),
        learn("What you know now", "<p>You can get into a Windows PC. Next, you will learn what you are looking at.</p>",
              remember=["Power button, lock screen, sign in, desktop.", "A PIN is secret. Do not share it or write it on the PC.", "<strong>I forgot my PIN</strong> is under the PIN box."]),
    ),
    lesson("the-desktop-and-taskbar", "The Desktop and Taskbar", "Name the parts of the screen, and read messages beside the clock.",
        learn("The desktop", "<p>The big area you see after signing in is the <strong>desktop</strong>. Think of a real desk: you keep a few things on it that you use a lot.</p><!--term-->"
              "<p>The small pictures with names are <strong>icons</strong>. An icon can be a file, a folder or an app. <strong>Double-click</strong> an icon to open it. On a touch screen, double-tap.</p><!--term-->"
              "<p>One icon is the <strong>Recycle Bin</strong>. Deleted files wait there.</p>",
              terms=[term("Desktop", "The main screen of Windows, behind all your windows."), term("Icon", "A small picture that stands for a file, folder or app.")],
              image=pic("desktop-parts.svg", "A Windows desktop with icons at the top left, a taskbar along the bottom and the system tray at its right end."),
              cheat=cheat(("Double-click", "Opens an icon on the desktop"))),
        learn("The taskbar", "<p>The strip along the bottom is the <strong>taskbar</strong>. It stays there while you work, so you can always reach your apps.</p><!--term-->"
              "<p>From the middle you will usually find <strong>Start</strong>, <strong>Search</strong> and a few app buttons. One click on an app button opens it. A small mark under a button means that the app is open.</p>"
              "<p>The taskbar can be moved and changed, so another PC may look different.</p>"
              + steps("Rest the mouse pointer on each taskbar button to see its name.", "Double-click the <strong>Welcome</strong> file on the desktop.", "Look for the small mark under a new button on the taskbar."),
              win={}, terms=[term("Taskbar", "The strip with Start, your apps and the clock.")]),
        learn("The right end of the taskbar", "<p>At the right end is the <strong>system tray</strong>. It shows the network, the sound, the battery (on a laptop) and the clock.</p><!--term--><!--term-->"
              + table(["Click this", "You get", "Keys"], ["The network and sound symbols", "Quick settings, such as Wi-Fi and volume", "Win + A"], ["The clock and date", "Your notifications and a calendar", "Win + N"])
              + "<p><strong>Win</strong> is the Windows key on a keyboard. Your own PC grabs that key, so on the practice PC press the <strong>Keys</strong> button under the screen and choose from there.</p>",
              terms=[term("System tray", "The right end of the taskbar, with small status symbols and the clock."), term("Notification", "A short message from an app or from Windows.")],
              cheat=cheat(("Win + A", "Opens quick settings"), ("Win + N", "Opens notifications and the calendar"))),
        quiz("You want to know today's date. Which part of the screen do you look at first?",
             ["The right end of the taskbar", "The icon of the Recycle Bin", "The Start button on its own", "The top edge of the desktop"],
             "The clock and date sit in the system tray at the right end of the taskbar. Click them to see a whole calendar."),
        task("Your turn: a message from Noor", "<p>Noor has sent you a notification. Find it, do what it asks, and then clear Noor's message so the list stays tidy.</p>",
             {"state": NOOR}, [("open", {"app": "notepad", "path": "Desktop/Welcome.txt"}), ("note_clear", {"id": 1})],
             [check("window", "The file Noor asked for is open", "Read Noor's message again. The file it names is on the desktop. Double-click it.", app="notepad", path="Desktop/Welcome.txt"),
              check("is", "Noor's notification is cleared", "Open the notifications again and close Noor's message with its X.", what="notes", lacks={"title": "Noor"})],
             ["Click the clock on the taskbar.", "Read the message from Noor.", "Double-click Welcome on the desktop.", "Open the notifications again.", "Click the X on Noor's message."],
             "Messages are behind the clock. Win + N does the same."),
        learn("What you know now", "<p>You can name the parts of the screen, so when someone says \"look in the system tray\" you know where to go.</p>",
              remember=["Desktop: the main screen. Icons: the small pictures on it.", "Taskbar: Start, Search and your apps.", "System tray: status symbols and the clock. Click the clock for notifications."]),
    ),
    lesson("the-start-menu", "The Start Menu", "Find any app, and keep your favourites where one click reaches them.",
        learn("The door to everything", "<p>The <strong>Start</strong> button opens the <strong>Start menu</strong>. On the practice PC it is drawn as four round dots. You can also press the Windows key.</p><!--term--><!--term-->"
              + table(["Part", "What it is for"], ["Search", "Type a name to find it."], ["Pinned", "Apps you want close at hand."], ["Recent", "Things you used or added lately. Older PCs call it Recommended."], ["All", "Every app on the PC. Scroll down to reach it."], ["Power", "Lock, sleep, shut down or restart."])
              + "<p>A big screen shows more at once, and you can switch some parts off.</p>",
              terms=[term("Start menu", "The panel that lists your apps and the power choices."), term("App", "A program that does one kind of job.", "Calculator")],
              image=pic("start-menu-parts.svg", "The Start menu with its parts labelled: Search, Pinned, Recent, All and Power."),
              cheat=cheat(("Windows key", "Opens or closes Start"))),
        learn("The fastest way: type its name", "<p>You do not need to hunt through lists. Open Start, type the first letters, and click the app that appears.</p>"
              + steps("Open <strong>Start</strong>.", "Type <strong>calc</strong>.", "Click <strong>Calculator</strong>, or press Enter.", "Open Start again and scroll to <strong>All</strong> to see the whole list."),
              win={}, cheat=cheat(("Start, then type", "Finds an app by name"))),
        quiz("You need an app but you cannot see it under Pinned. What is the quickest way to find it?",
             ["Open Start and type the first letters of its name", "Restart the PC and wait for the app to appear", "Open each icon on the desktop until you see it", "Ask somebody to install the same app once more"],
             "Start searches as you type. An app does not have to be pinned to be on the PC."),
        task("Your turn: music for the foyer", "<p>Noor wants quiet music in the foyer. The PC has an app for playing music, but it is not under Pinned. Find it and open it.</p>",
             {}, [("open", {"app": "player"})],
             [check("window", "The music app is open", "Open Start and look under All, or search for the word media.", app="player")],
             ["Open Start.", "Type media.", "Click Media Player."], "Look through All. Its name has the word Player in it."),
        learn("Pin and unpin", "<p>To <strong>pin</strong> an app is to give it a fixed place. <strong>Right-click</strong> the app (on a touch screen, press and hold) and choose:</p><!--term-->"
              + bullets("<strong>Pin to Start</strong> or <strong>Unpin from Start</strong>", "<strong>Pin to taskbar</strong> or <strong>Unpin from taskbar</strong>")
              + "<p>Unpinning does <strong>not</strong> delete the app. It only takes away the shortcut.</p>",
              terms=[term("Pin", "Fix an app to Start or the taskbar so you can reach it fast.", "Pin to Start")],
              cheat=cheat(("Right-click > Pin to Start", "Keeps an app in Start"), ("Right-click > Pin to taskbar", "Keeps an app on the taskbar"))),
        task("Fix it: Omar's Start menu", "<p>Omar used the PC at lunch and changed the pinned apps. Put things right:</p>"
             + steps("Staff write notes all day, so <strong>Notepad</strong> must be pinned to Start again.", "Nobody at the desk uses the <strong>Clock</strong> app. Unpin it from Start.", "Sales need sums. Pin <strong>Calculator</strong> to the taskbar."),
             {"state": {"start": ["explorer", "browser", "mail", "store", "photos", "settings", "calc", "clock", "snip"]}},
             [("pin", {"app": "notepad", "to": "start"}), ("unpin", {"app": "clock", "from": "start"}), ("pin", {"app": "calc", "to": "taskbar"})],
             [check("is", "Notepad is pinned to Start", "Find Notepad under All or by search, then right-click it and choose Pin to Start.", what="start", has="notepad"),
              check("is", "Clock is not pinned to Start", "Right-click Clock under Pinned and choose Unpin from Start.", what="start", lacks="clock"),
              check("is", "Calculator is on the taskbar", "Right-click Calculator and choose Pin to taskbar.", what="taskbar", has="calc")],
             ["Open Start.", "Right-click Notepad under All and choose Pin to Start.", "Right-click Clock under Pinned and choose Unpin from Start.", "Right-click Calculator and choose Pin to taskbar."],
             "All three jobs start with a right-click on the app."),
        learn("What you know now", "<p>Any app is now a few seconds away.</p>",
              remember=["Open Start and type to find an app.", "<strong>All</strong> lists every app.", "Pin your favourites. Unpinning does not delete anything."]),
    ),
    lesson("open-and-close-apps", "Open and Close Apps", "Start apps three ways, use the buttons on a window and close what you finish.",
        learn("Three ways to open an app", table(["From", "Do this", "Good for"], ["Desktop icon", "Double-click", "Files and apps you left there"], ["Taskbar", "One click", "Apps you use all day"], ["Start menu", "One click", "Every other app"])
              + "<p>An open app appears in a <strong>window</strong>. You can have many windows open at once, such as the rota and a calculator side by side.</p><!--term-->",
              terms=[term("Window", "The box on the screen that an open app works in.")]),
        learn("Three buttons, top right", "<p>The strip at the top of a window is the <strong>title bar</strong>. At its right end are three buttons.</p><!--term-->"
              + table(["Button", "Name", "What happens"], ["A short line", "Minimise", "Hides the window. Click its taskbar button to bring it back."], ["A square", "Maximise", "Makes the window fill the screen."], ["A cross (X)", "Close", "Ends your work in that window."])
              + "<p>On a small screen, such as a phone, windows always fill the practice screen.</p>",
              terms=[term("Title bar", "The top strip of a window, with its name and buttons.")],
              image=pic("window-buttons.svg", "A Notepad window with its title bar and the three buttons: minimise, maximise and close."),
              cheat=cheat(("X", "Closes a window"), ("Alt + F4", "Closes the window in front"))),
        learn("Try it: open, hide, close", "<p>Practise the three buttons.</p>"
              + steps("Open <strong>Calculator</strong> from Start.", "Minimise it. Then click its taskbar button to bring it back.", "Maximise it, then click the same button again to make it smaller.", "Close it with the <strong>X</strong>."),
              win={}),
        quiz("You are halfway through a sum and want to see the desktop for a moment. Which button keeps the sum?",
             ["Minimise, the button with a short line", "Close, the button with the cross on it", "Power, the button inside the Start menu", "Unpin, the choice in the right-click list"],
             "Minimise only hides the window. The app keeps running, and your sum is still there when you bring it back."),
        task("Your turn: ticket desk ready", "<p>Before the doors open you need two apps: <strong>Calculator</strong> for change, and <strong>Notepad</strong> for quick notes. Have both open.</p>",
             {}, [("open", {"app": "calc"}), ("open", {"app": "notepad"})],
             [check("window", "Calculator is open", "Open Calculator from Start. Do not close it.", app="calc"),
              check("window", "Notepad is open", "Open Notepad from Start. Do not close it.", app="notepad")],
             ["Open Start.", "Click Calculator.", "Open Start.", "Click Notepad."], "Open one, then go back to Start for the other."),
        task("Fix it: too many windows", "<p>Omar left the PC full of windows. Close <strong>Calculator</strong>, <strong>Mail</strong> and <strong>Media Player</strong>. Keep <strong>Notepad</strong> open, because Omar's note is in it.</p>",
             {"files": {"Documents/Omar note.txt": "Riley, please order more cups. Omar"}, "open": [["notepad", {"path": "Documents/Omar note.txt"}], "mail", "player", "calc"]},
             [("close", {"app": "calc"}), ("close", {"app": "player"}), ("close", {"app": "mail"})],
             [check("closed", "Calculator is closed", "Find the Calculator window and use its X.", app="calc"),
              check("closed", "Mail is closed", "Mail is still open. Click its taskbar button, then use its X.", app="mail"),
              check("closed", "Media Player is closed", "Media Player may be behind another window. Its taskbar button brings it to the front.", app="player"),
              check("window", "Notepad is still open", "Notepad had to stay. Press Start again and leave it open.", app="notepad", given=True)],
             ["Click the X on Calculator.", "Click the X on Media Player.", "Click the X on Mail."], "Minimise is not the same as close. Look for the X."),
        learn("What you know now", "<p>A tidy screen helps you find the window you need, and closed apps leave the PC more room to work.</p>",
              remember=["Open from the desktop, the taskbar or Start.", "Minimise hides. Close ends.", "Alt + F4 closes the window in front."]),
    ),
    lesson("sleep-restart-shut-down", "Sleep, Restart or Shut Down?", "Choose the right way to leave the PC, and use a restart to fix trouble.",
        learn("Four ways to step away", "<p>Open <strong>Start</strong> and select the <strong>Power</strong> button. All four choices are there.</p><!--term--><!--term--><!--term--><!--term-->"
              + table(["Choice", "Your open apps", "Use it when"], ["Lock", "Stay open", "You walk away for a few minutes."], ["Sleep", "Wait for you", "You stop for a while and want to carry on fast."], ["Shut down", "Close", "You finish for the day."], ["Restart", "Close, then the PC starts again", "Something is stuck or an update is waiting."])
              + "<p>Save your work before you shut down or restart.</p>",
              terms=[term("Lock", "Cover the screen until somebody signs in. Nothing closes."), term("Sleep", "Rest the PC on very little power and keep your work ready."),
                     term("Shut down", "Close everything and turn the PC off."), term("Restart", "Turn the PC off and straight back on.")],
              image=pic("power-choices.svg", "Four choices: Lock keeps apps open, Sleep uses little power, Shut down closes everything and Restart starts the PC again.")),
        learn("Lock it with two keys", "<p><strong>Win + L</strong> locks the PC at once. Make it a habit: stand up, lock up.</p>"
              + steps("Open an app, such as Calculator.", "Press <strong>Keys</strong> under the screen, then <strong>Win + L</strong>.", "Sign in again with <strong>2580</strong>. Your app is still there."),
              win={}, cheat=cheat(("Win + L", "Locks the PC"), ("Start > Power", "Lock, sleep, shut down and restart"))),
        task("Your turn: popcorn break", "<p>You are going to help Omar at the snack bar for ten minutes. The rota is open and you want it there when you get back. Protect the PC.</p>",
             {"open": [["notepad", {"path": "Documents/Rota.txt"}]]}, [("lock", {})],
             [check("is", "The PC is locked", "Choose the way that hides your work but closes nothing. Win + L does it.", what="power", is_="lock"),
              check("window", "The rota is still open", "Shutting down or restarting closes the rota. Press Start again and lock instead.", app="notepad", path="Documents/Rota.txt", given=True)],
             ["Press Win + L."], "You will be back soon, so keep everything open."),
        task("Fix it: Notepad will not answer", "<p>Omar says: \"Notepad is stuck. It does nothing when I click it.\" An update is waiting too. One choice fixes both. Use it, then sign in again.</p>",
             FROZEN, [("restart", {}), ("unlock", {}), ("signin", {"pin": "2580"})],
             [check("did", "The PC restarted", "Open Start, select Power and choose the option that turns the PC off and on again.", act="restart"),
              check("closed", "The stuck Notepad is gone", "A restart closes the stuck app.", app="notepad"),
              check("is", "You are signed in again", "After the restart, click the lock screen and type the PIN.", what="power", is_="on", given=True)],
             ["Open Start.", "Select Power.", "Choose Restart.", "Click the lock screen.", "Type 2580 and press Enter."], "Which choice closes everything and then starts again by itself?"),
        quiz("The last film is over and nobody will use the PC until tomorrow. What is the best choice?",
             ["Shut down, after saving your work", "Lock, and leave your files all open", "Minimise all of the open windows", "Restart, and then walk straight out"],
             "Shut down closes everything and turns the PC off. A restart would turn it on again with nobody there."),
        learn("Under the lid", "<p>Updates are fixes and improvements that Windows downloads. Some of them finish only during a restart, so a restart is often the first thing a helper tries.</p>"
              "<p>A laptop may also go to sleep when you close its lid. You can change that, so check what yours does.</p><!--term-->",
              terms=[term("Update", "A newer piece of Windows or of an app that fixes or improves it.")],
              remember=["Short break: lock with Win + L.", "End of the day: shut down.", "Something stuck or an update waiting: restart."]),
    ),
    lesson("windows-section-1-quiz-and-project", "Section 1 Quiz and Project", "Check what you know, then open the front desk on your own.",
        quiz("In what order do you reach your files on a PC that is off?",
             ["Power button, lock screen, PIN, desktop", "PIN, power button, desktop, lock screen", "Lock screen, desktop, PIN, power button", "Power button, desktop, PIN, lock screen"],
             "Switch on, open the lock screen, sign in, and the desktop appears."),
        quiz("What is the taskbar?",
             ["The strip with Start, apps and the clock", "The box that an open app does its work in", "The picture that covers the whole screen", "The place where deleted files are waiting"],
             "The taskbar stays at the edge of the screen, usually the bottom, so your apps are always in reach."),
        quiz("You unpin an app from Start. What happens to the app?",
             ["It stays on the PC and you can still find it", "It is deleted and you must download it again", "It moves to the Recycle Bin on the desktop", "It closes and will not open until tomorrow"],
             "Pinning and unpinning only change shortcuts. The app is still under All, and search still finds it."),
        quiz("Which keys lock the PC?", ["Win + L", "Win + A", "Win + N", "Alt + F4"], "L is for lock. Win + A is quick settings, Win + N is notifications and Alt + F4 closes a window."),
        quiz("A window is hidden but its app still has a mark on the taskbar. What happened?",
             ["It was minimised", "It was deleted", "It was closed", "It was unpinned"],
             "A minimised app keeps running. Click its taskbar button to show it again."),
        quiz("An app is frozen and will not close. Which power choice clears it?",
             ["Restart", "Lock", "Sleep", "Minimise"],
             "A restart closes everything and starts Windows again. Lock and sleep keep the stuck app just as it is."),
        task("Project: open the front desk", "<p>Noor is running late. Get the desk ready by yourself. The PC is off.</p>"
             + steps("Switch on and sign in.", "Read Noor's message, do what it asks and clear the message.", "Pin <strong>Calculator</strong> to the taskbar.", "Open <strong>Calculator</strong>.", "Noor is at the door. Leave your work open and <strong>lock</strong> the PC while you let Noor in."),
             {"power": "off", "state": NOOR},
             SIGN_IN + [("open", {"app": "notepad", "path": "Desktop/Welcome.txt"}), ("note_clear", {"id": 1}), ("pin", {"app": "calc", "to": "taskbar"}), ("open", {"app": "calc"}), ("lock", {})],
             [check("did", "You signed in", "Switch the PC on, open the lock screen and type the PIN.", act="signin"),
              check("window", "The file from Noor's message is open", "Read the message behind the clock. Open the file it names and leave it open.", app="notepad", path="Desktop/Welcome.txt"),
              check("is", "Noor's message is cleared", "Open the notifications and close Noor's message.", what="notes", lacks={"title": "Noor"}),
              check("is", "Calculator is on the taskbar", "Right-click Calculator in Start and pin it to the taskbar.", what="taskbar", has="calc"),
              check("window", "Calculator is open", "Open Calculator and leave it open.", app="calc"),
              check("did", "You locked the PC yourself", "When the rest is done, lock the PC with Win + L.", act="lock"),
              check("is", "The PC is locked at the end", "Finish by locking the PC, and leave it locked.", what="power", is_="lock")],
             ["Press the power button and click the lock screen.", "Type 2580 and press Enter.", "Click the clock and read Noor's message.", "Double-click Welcome on the desktop.", "Clear Noor's message.",
              "Right-click Calculator in Start and choose Pin to taskbar.", "Click Calculator on the taskbar.", "Press Win + L."],
             "Do the jobs in the order of the list. Locking comes last.", project=True),
        learn("Section 1 done", "<p>You can sign in, find your way round, open and close apps and leave the PC safely. In Section 2 you will move windows about and write your first notes.</p>"
              "<p>If you have a Windows PC of your own, try Start, typing an app name and Win + L there. It may look a little different, but the ideas are the same.</p>",
              remember=["Sign in with a secret PIN.", "Start finds every app.", "Lock when you step away."]),
    ),
]
if __name__ == "__main__":
    write(1, L)
