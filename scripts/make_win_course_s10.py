"""Windows 11 course, Section 10: Fix It Yourself. See win_course_lib.py."""
from win_course_lib import *

PICTURES = {
    "task-manager-parts.svg": "A window titled 'Task Manager'. Tabs 'Processes', 'Startup apps', 'Performance'. A button 'End task'. A table with columns 'Name', 'CPU', 'Memory' and four rows; one row 'Browser' is highlighted with the words 'Not responding'. Labels with leader lines: 'Select the stuck app' and 'Then End task'.",
    "storage-space.svg": "One long bar showing a drive, partly filled in two shades, labelled 'Used' and 'Free'. Below, four small cards with our own symbols: 'Temporary files', 'Recycle Bin', 'Downloads (check first!)', 'Thumbnails'.",
    "internet-path.svg": "A chain from left to right: a PC, a Wi-Fi symbol, a router box, a cloud labelled 'Internet'. Under each link a numbered check: '1 Airplane mode off', '2 Wi-Fi on', '3 Right network', '4 Router working'.",
    "backup-copies.svg": "A PC in the middle with three files. Arrows go to a cloud ('Online copy') and to a USB stick ('Copy on a drive'). Caption: 'Two places are safer than one'.",
    "recovery-ladder.svg": "A staircase of five steps from low to high, labelled: 'Restart', 'Undo the last change', 'Restore an earlier point', 'Reset, keep my files', 'Reset, remove everything'. An arrow beside it reads 'Try the lowest step first'.",
}

SIGN_IN = [("unlock", {}), ("signin", {"pin": "2580"})]


def run(*rows):
    """The list of running programs: (name, app, cpu, memory, stuck)."""
    base = [("System", None, 1, 900, False), ("Antimalware Service", None, 2, 260, False), ("OneDrive", None, 1, 140, False)]
    return [{"name": n, "app": a, "cpu": c, "mem": m, "stuck": s} for n, a, c, m, s in base + list(rows)]


STUCK_BROWSER = {"state": {"run": run(("Browser", "browser", 88, 2400, True), ("Notepad", "notepad", 0, 90, False))},
                 "open": [["notepad", {"path": "Documents/Snack list.txt"}], "browser"]}
HUNGRY = {"state": {"run": run(("Calculator", "calc", 1, 40, False), ("Media Player", "player", 3, 120, False), ("Browser", "browser", 12, 2900, False), ("Notepad", "notepad", 0, 90, False))},
          "open": ["calc", "player", "browser", "notepad"]}
FULL = {"state": {"store": {"free": 12, "temp": {"downloads": 4, "recycle": 2, "temp": 3, "thumbs": 1}}},
        "before": [["new_file", {"path": "Documents/Season passes.txt"}], ["delete", {"paths": ["Documents/Season passes.txt"]}]]}
LOST = {"before": [["backup_run", {"folders": ["Documents"]}], ["delete_forever", {"paths": ["Documents/Rota.txt"]}]]}
# A restore point, then an unwanted app that arrived after it.
BAD_APP = {"before": [["point_make", {"name": "Monday morning"}], ["set", {"key": "smartscreen", "value": False}],
                      ["install", {"app": "free-codec-pack", "from": "web"}], ["set", {"key": "smartscreen", "value": True}]]}
PREMIERE = {"power": "lock", "set": {"airplane": True},
            "state": {"store": {"free": 12, "temp": {"downloads": 4, "recycle": 2, "temp": 3, "thumbs": 1}},
                      "run": run(("Media Player", "player", 90, 2100, True))},
            "open": ["player"]}
SHOW = {"files": {"Documents/Premiere/Programme.txt": "Premiere night\n19:00 Doors open\n19:30 Star Harbour\n"}}
ZIPPED = "Documents/Premiere pack.zip"

L = [
    lesson("stuck-apps-and-task-manager", "Stuck Apps and Task Manager", "End an app that has stopped answering, and see what is using the PC.",
        learn("Premiere night is coming", "<p>Tonight is the big premiere, and everything seems to be going wrong at once. Stay calm. Most problems have a simple first step.</p>"
              "<p>A window that will not move or close is often marked <strong>Not responding</strong>. Wait a moment first, because it may just be busy.</p><!--term-->",
              terms=[term("Not responding", "An app that has stopped answering you.")]),
        learn("Task Manager", "<p><strong>Task Manager</strong> lists what is running. Press <strong>Ctrl + Shift + Esc</strong>, or search Start for it.</p><!--term--><!--term-->"
              + steps("On <strong>Processes</strong>, select the stuck app.", "Select <strong>End task</strong>.", "Open the app again.")
              + "<p>Ending a task throws away unsaved work in that app. Do not end things you do not recognise.</p>",
              terms=[term("Task Manager", "A tool that shows and ends running programs."), term("Process", "A program that is running now.")],
              image=pic("task-manager-parts.svg", "Task Manager lists running programs; select the stuck one and choose End task."),
              cheat=cheat(("Ctrl + Shift + Esc", "Opens Task Manager"), ("End task", "Forces a stuck app to close"))),
        learn("Try it: look inside", "<p>Have a look at a healthy PC.</p>"
              + steps("Open a couple of apps.", "Press <strong>Keys</strong>, then <strong>Ctrl + Shift + Esc</strong>.", "Sort by <strong>Memory</strong> and by <strong>CPU</strong>.", "Open the <strong>Performance</strong> page."),
              win={}),
        quiz("An app has frozen and you have not saved your notes in it. What should you try first?",
             ["Wait a moment to see whether it recovers", "End the task at once without waiting", "Reset the PC and remove all your files", "Pull out the power cable and plug it back"],
             "A busy app often comes back. Ending it loses unsaved work, so try patience first."),
        task("Fix it: the browser is frozen", "<p>The browser has stopped answering while the seating plan loads. Close it with Task Manager. Keep <strong>Notepad</strong> open.</p>",
             STUCK_BROWSER, [("end_task", {"name": "Browser"})],
             [check("closed", "The frozen Browser is closed", "Open Task Manager, select the app marked Not responding and end it.", app="browser"),
              check("window", "Notepad is still open", "Notepad was fine. Press Start again and end only the stuck app.", app="notepad", given=True)],
             ["Press Keys, then Ctrl + Shift + Esc.", "Select Browser.", "Select End task."], "The stuck app is marked. End only that one."),
        task("Find out: what is using the memory?", "<p>The PC feels slow. Use Task Manager to find which app uses the most <strong>memory</strong>. Type the app's name in Notepad and save it in Documents as <strong>Slow app</strong>.</p>",
             HUNGRY, [("open", {"app": "taskmgr"}), ("note_type", {"text": "Browser"}), ("note_save_as", {"path": "Documents/Slow app.txt"})],
             [check("file", "Slow app holds the right name", "Sort the Memory column in Task Manager and type the top app into a note saved as Slow app in Documents.", path="Documents/Slow app.txt", has="Browser")],
             ["Open Task Manager.", "Select Memory to sort.", "Read the name at the top.", "Type its name in Notepad.", "Save it in Documents as Slow app."],
             "Click the column heading to sort from biggest to smallest."),
        learn("What you know now", "<p>A frozen app no longer means a frozen evening.</p>",
              remember=["Wait, then Ctrl + Shift + Esc.", "Select the stuck app and End task.", "Save often, so there is less to lose."]),
    ),
    lesson("free-up-space", "Free Up Space", "See what fills the drive and clear it without losing anything you need.",
        learn("A full drive", "<p>A drive with little free room makes the PC slow and can stop updates. Look at <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>.</p><!--term--><!--term-->"
              + bullets("<strong>Temporary files</strong> are leftovers that are safe to remove in most cases.", "<strong>Downloads</strong> may hold things you still need. Check first.", "Emptying the <strong>Recycle Bin</strong> deletes for good."),
              terms=[term("Storage", "The space on the drive where files are kept."), term("Temporary files", "Leftovers that apps no longer need.")],
              image=pic("storage-space.svg", "A drive bar showing used and free space, with the kinds of file you can clear."),
              cheat=cheat(("Settings > System > Storage", "See space and clean up"))),
        learn("Let Windows help", "<p><strong>Storage Sense</strong> can tidy temporary files and old Recycle Bin items for you. By default it leaves Downloads and OneDrive alone.</p><!--term-->"
              "<p>On the Storage page you can also open <strong>Temporary files</strong>, tick what to remove and remove it yourself. Read each tick box.</p>",
              terms=[term("Storage Sense", "Windows tidying temporary files for you.")]),
        learn("Try it: look at storage", "<p>Look before you remove.</p>"
              + steps("Open <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>.", "Turn <strong>Storage Sense</strong> on.", "Open <strong>Temporary files</strong> and read each line."),
              win={}),
        quiz("The drive is nearly full. Which item should you check carefully before removing it?",
             ["The Downloads folder, which may hold needed files", "The thumbnails, which are small preview pictures", "The temporary files, which apps left behind", "The free space, which is shown on the bar"],
             "Downloads is where many real files land, such as tickets and forms."),
        task("Choose well: make room", "<p>The drive needs at least <strong>18 GB</strong> free for tonight's video files. But Noor wants <strong>Season passes</strong>, which is sitting in the Recycle Bin, and the files in Downloads must stay.</p>"
             + steps("<strong>Restore</strong> Season passes first.", "Free up space without touching Downloads."),
             FULL,
             [("bin_restore", {"path": "Documents/Season passes.txt"}), ("cleanup", {"items": ["temp", "thumbs", "recycle"]})],
             [check("file", "Season passes is back in Documents", "Restore it from the Recycle Bin before you empty anything. Press Start again if it is gone.", path="Documents/Season passes.txt"),
              check("is", "At least 18 GB is free", "Tick Recycle Bin, Temporary files and Thumbnails. Leave Downloads unticked.", what="store.free", min=18),
              check("file", "The film times are still in Downloads", "Downloads had to stay. Press Start again and leave it unticked.", path="Downloads/film-times.txt", given=True)],
             ["Open the Recycle Bin and restore Season passes.", "Open Settings, System, Storage.", "Open Temporary files.", "Tick Recycle Bin, Temporary files and Thumbnails only.", "Select Remove files, then Continue."],
             "Order matters: rescue what you need, then clear."),
        learn("What you know now", "<p>You can make room without throwing away the wrong thing.</p>",
              remember=["Check Downloads before you delete.", "Rescue files from the bin before emptying it.", "Storage Sense can tidy for you."]),
    ),
    lesson("no-internet", "No Internet?", "Check the simple causes one by one and get back online.",
        learn("Work along the chain", "<p>The internet reaches your PC through a chain: your PC, Wi-Fi, the router, then the internet. Check one link at a time.</p><!--term-->"
              + steps("Is <strong>airplane mode</strong> off?", "Is <strong>Wi-Fi</strong> on?", "Are you joined to the <strong>right network</strong>?", "Does the <strong>router</strong> need turning off and on?"),
              terms=[term("Router", "The box that shares the internet around a building.")],
              image=pic("internet-path.svg", "PC, Wi-Fi, router and internet in a chain, with a check for each link.")),
        learn("Help built in", "<p>A <strong>troubleshooter</strong> runs checks and fixes common faults. On the practice PC, find it at <strong>Settings</strong>, <strong>System</strong>, <strong>Troubleshoot</strong>. Real PCs often use the <strong>Get Help</strong> app.</p><!--term-->"
              "<p><strong>Network reset</strong>, under Advanced network settings, is the last resort. You will have to join Wi-Fi again and type the password.</p>",
              terms=[term("Troubleshooter", "A tool that checks for faults and tries to fix them.")],
              cheat=cheat(("System > Troubleshoot", "Run a checker"), ("Network & internet > Advanced network settings", "Network reset, last resort"))),
        learn("Try it: break it and mend it", "<p>Cut the connection yourself and bring it back.</p>"
              + steps("Open <strong>quick settings</strong> with <strong>Win + A</strong>.", "Turn on <strong>Airplane mode</strong> and look at the system tray.", "Turn it off again."),
              win={}),
        quiz("Other people in the building have internet, but your PC does not. What is the best first check?",
             ["Look at airplane mode and Wi-Fi on your PC", "Reset your PC and remove every single file", "Buy a new router for the whole building", "Empty the Recycle Bin and restart it twice"],
             "Start small and close to you. If others are online, the router is probably fine."),
        task("Fix it: nothing loads", "<p>The ticket page will not load. Get back online. Two things are wrong, one at the PC and one at the router. This practice PC has a <strong>Restart router</strong> button. In real life you turn the router off and on yourself, after asking its owner. Then open the browser to check.</p>",
             {"set": {"airplane": True}, "state": {"net": {"router": "stuck"}}},
             [("set", {"key": "airplane", "value": False}), ("router_restart", {}), ("open", {"app": "browser"})],
             [check("is", "Airplane mode is off", "Look in quick settings or the Network page.", what="set.airplane", is_=False),
              check("is", "The internet is working", "Open the Wi-Fi page and look for a button for the router.", what="net.online", is_=True),
              check("window", "The browser is open", "Open the Browser to see the page load.", app="browser")],
             ["Press Win + A and turn Airplane mode off.", "Open Settings, Network & internet, Wi-Fi.", "Select Restart router.", "Open the Browser."],
             "Fix the nearest link first, then read what the Wi-Fi page says."),
        task("Choose the right network", "<p>The PC has joined <strong>Cafe-Free</strong>, an open network that anyone nearby can use. Join <strong>Moonlight-Staff</strong> instead. Noor's password is <strong>popcorn2026</strong>.</p>",
             {"state": {"net": {"wifi": "Cafe-Free", "last": "Cafe-Free"}}},
             [("wifi_join", {"name": "Moonlight-Staff", "pass": "popcorn2026"})],
             [check("is", "You are on Moonlight-Staff", "Open the Wi-Fi list, choose the staff network and type the password.", what="net.wifi", is_="Moonlight-Staff")],
             ["Press Win + A.", "Open the Wi-Fi list.", "Select Moonlight-Staff.", "Type popcorn2026 and select Connect."], "An open network has no password, so it is the less private choice."),
        learn("What you know now", "<p>You can find the broken link instead of guessing.</p>",
              remember=["Airplane mode, Wi-Fi, network, router.", "Troubleshooters can help.", "Network reset is the last step."]),
    ),
    lesson("back-up-your-pc", "Back Up Your PC", "Keep a second copy of your work and get a lost file back.",
        learn("A second copy", "<p>Drives fail and people delete things. A <strong>backup</strong> is a spare copy kept somewhere else.</p><!--term-->"
              + bullets("<strong>Online</strong>: Windows Backup or OneDrive folder backup. You need a Microsoft account and the internet.", "<strong>On a drive</strong>: copy files to a USB stick or external drive.")
              + "<p>OneDrive is not the whole story: if you delete a synced file, it goes from your other devices too.</p>",
              terms=[term("Backup", "A spare copy of your files, kept somewhere else.")],
              image=pic("backup-copies.svg", "Files on a PC copied to an online store and to a USB drive."),
              cheat=cheat(("Windows Backup", "Saves copies of chosen folders"))),
        learn("Back up and restore", "<p>On the practice PC, open <strong>Windows Backup</strong>. Choose the folders and select <strong>Back up</strong>. The <strong>Restore files</strong> page brings them back. That page is only on the practice PC.</p>"
              "<p>On your own PC, Windows Backup keeps the folders you choose in OneDrive, and it needs a personal Microsoft account. You get files back by signing in to OneDrive.</p>"),
        learn("Try it: make a backup", "<p>Back up and look at what is there.</p>"
              + steps("Open <strong>Windows Backup</strong> from Start.", "Choose the folders and select <strong>Back up</strong>.", "Open <strong>Restore files</strong> and read the list."),
              win={}),
        quiz("Your only copy of the season passes is on one PC. Which plan keeps it safest?",
             ["Back it up to another place as well", "Keep it on the desktop so you can see it", "Rename it so that nobody can find it", "Make a second copy in the same folder"],
             "A copy in the same folder is lost with the drive. Keep one somewhere else."),
        task("Your turn: back up the cinema", "<p>Before the premiere, back up <strong>Documents</strong>, <strong>Desktop</strong> and <strong>Pictures</strong>.</p>",
             {}, [("backup_run", {"folders": ["Desktop", "Documents", "Pictures"]})],
             [check("is", "Documents is backed up", "Open Windows Backup, include Documents and select Back up.", what="backup.folders", has="Documents"),
              check("is", "Desktop is backed up", "Include the Desktop folder too.", what="backup.folders", has="Desktop"),
              check("is", "Pictures is backed up", "Include the Pictures folder too.", what="backup.folders", has="Pictures")],
             ["Open Windows Backup.", "Check that Desktop, Documents and Pictures are on.", "Select Back up."], "Check every switch before you press the button."),
        task("Fix it: the rota is gone", "<p>The rota was deleted for good, so it is not in the Recycle Bin. A backup was made earlier. Get the <strong>Rota</strong> file back. (The Restore files page is a practice PC shortcut.)</p>",
             LOST, [("restore_file", {"path": "Documents/Rota.txt", "from": "cloud"})],
             [check("file", "The rota is back in Documents", "Open Windows Backup and use the Restore files page.", path="Documents/Rota.txt", has="Monday")],
             ["Open Windows Backup.", "Select Restore files.", "Select Restore next to Rota."], "The Recycle Bin cannot help here. Which app keeps the spare copy?"),
        learn("What you know now", "<p>With a backup, a lost file is an annoyance, not a disaster.</p>",
              remember=["Two places are safer than one.", "Check that your backup is up to date.", "Practise restoring before you need it."]),
    ),
    lesson("recovery-options", "Recovery Options", "Try the mildest fix first and know what each reset removes.",
        learn("Start small", "<p>When Windows misbehaves, climb the ladder one step at a time.</p>"
              + steps("<strong>Restart</strong> the PC.", "<strong>Undo the last change</strong>, such as removing an app you just added.", "Go back to an <strong>earlier restore point</strong>.", "<strong>Reset</strong> the PC.")
              + "<p>Back up first, and ask a trusted adult or the PC's owner before any restore or reset.</p>",
              image=pic("recovery-ladder.svg", "A ladder of fixes from restart to removing everything, mildest first.")),
        learn("Going back in time", "<p>Open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>. Newer PCs may offer <strong>Point-in-time restore</strong>, which takes the whole PC, your files too, back to a recent automatic point.</p><p>On your own PC it starts from the recovery screens: <strong>Troubleshoot</strong>, then <strong>Point-in-time restore</strong>. Windows makes the points by itself. The Restore buttons in this course are a practice PC shortcut.</p><!--term-->"
              "<p>Work done since then is lost, and points are only kept for a few days. An older tool, <strong>System Restore</strong>, rolls back system files and settings but leaves your own files alone.</p><!--term-->"
              "<p>On the practice PC you make a restore point yourself, and restoring it puts back the apps.</p>",
              terms=[term("Point-in-time restore", "Takes the whole PC, files too, back to an earlier time."), term("System Restore", "Rolls back system files and settings, not your files.")],
              cheat=cheat(("System > Recovery", "Restore and reset choices"))),
        learn("Reset this PC", table(["Choice", "Your files", "Your apps and settings"], ["Keep my files", "Stay", "Removed"], ["Remove everything", "Deleted", "Removed"])
              + "<!--term--><p><strong>Remove everything</strong> is for giving a PC away, or when nothing else works. Some PCs ask for a BitLocker recovery key, so keep it safe.</p><p>Only practise a reset on the practice PC.</p>",
              terms=[term("Reset this PC", "Sets Windows up afresh, with or without your files.")],
              cheat=cheat(("Keep my files", "Apps and settings go, files stay"), ("Remove everything", "Files go too"))),
        quiz("A new app has made the PC act strangely since this morning. What should you try before anything bigger?",
             ["Uninstall the app and restart the PC", "Reset the PC and remove everything on it", "Reset the PC and keep only your files", "Delete the files in your Documents folder"],
             "Undo the last change first. It is quick and it loses nothing else."),
        task("Fix it: go back to Monday morning", "<p>A strange app arrived after this morning's restore point. Noor, the owner, says to go back to <strong>Monday morning</strong>. Restore it and sign in again.</p>",
             BAD_APP, [("point_use", {"name": "Monday morning"}), ("unlock", {}), ("signin", {"pin": "2580"})],
             [check("did", "You restored the Monday morning point", "Look on the Recovery page under System.", act="point_use"),
              check("is", "The strange app is gone", "Restoring the point removes apps added after it.", what="apps.free-codec-pack.on", is_=False),
              check("is", "You are signed in again", "The PC restarts. Sign in with your PIN.", what="power", is_="on", given=True)],
             ["Open Settings, System, Recovery.", "Select Restore next to Monday morning.", "Confirm with Restore.", "Sign in with 2580."], "Restore points are listed lower on the Recovery page."),
        task("Practise the big one: reset and keep files", "<p>Nothing else has worked, and Noor agrees to a reset. <strong>Back up Documents</strong> first, then reset the PC, keeping your files. Sign in again.</p>",
             {}, [("backup_run", {"folders": ["Documents"]}), ("reset_pc", {"keep": True}), ("unlock", {}), ("signin", {"pin": "2580"})],
             [check("is", "Documents was backed up first", "Use Windows Backup and include Documents before the reset.", what="backup.folders", has="Documents"),
              check("did", "You reset the PC and kept your files", "On the Recovery page choose Reset PC, then the choice that keeps your files.", act="reset_pc", args={"keep": True}),
              check("file", "The rota is still there", "Press Start again and choose Keep my files.", path="Documents/Rota.txt", given=True),
              check("is", "You are signed in again", "Sign in after the PC restarts.", what="power", is_="on", given=True)],
             ["Open Windows Backup and back up Documents.", "Open Settings, System, Recovery.", "Select Reset PC.", "Choose Keep my files, then Next.", "Select Reset.", "Sign in with 2580."],
             "Read each screen before you agree. One choice deletes your files."),
        learn("What you know now", "<p>You know the order to try things, and what each step costs.</p>",
              remember=["Mildest first: restart, undo, restore, reset.", "Keep my files still removes apps.", "Back up and ask the owner before a reset."]),
    ),
    lesson("windows-final-project", "Final Project", "Rescue premiere night with skills from all ten sections.",
        learn("Premiere night", "<p>It is 15:40. The premiere is tonight, and the front desk PC is locked, offline and grumpy. Noor trusts you to sort it out.</p>"
              "<p>The project has two parts. <strong>Part one</strong> fixes what is broken. <strong>Part two</strong> gets the show ready. Each starts fresh, so finish one, then move on.</p>"
              "<p>Read each list twice. Tick off jobs as you go.</p>"),
        learn("Plan before you click", "<p>Good helpers fix things in a sensible order.</p>"
              + steps("Get in.", "Stop anything frozen.", "Get online.", "Check safety.", "Tidy up and back up.")
              + "<p>Choose the smallest fix that works, and look before you delete.</p>"),
        quiz("A PC is offline with a frozen app and a scam email waiting. Which job would you leave until last?",
             ["Locking the PC when everything else is done", "Signing in with your PIN at the start", "Ending the app that is not responding", "Turning off airplane mode to get online"],
             "Locking comes last, or you will only have to sign in again."),
        task("Final project, part one: rescue the desk", "<p>The PC is locked.</p>"
             + steps("Sign in.", "Media Player is frozen. End it.", "Get back online.", "Report the scam email.", "Make at least <strong>16 GB</strong> free. Do not remove Downloads."),
             PREMIERE,
             SIGN_IN + [("end_task", {"name": "Media Player"}), ("set", {"key": "airplane", "value": False}), ("mail_report", {"id": "m4"}), ("cleanup", {"items": ["temp", "thumbs"]})],
             [check("did", "You signed in", "Open the lock screen and type your PIN.", act="signin"),
              check("closed", "The frozen Media Player is closed", "Open Task Manager and end the app that is not responding.", app="player"),
              check("is", "The PC is online", "Check the wireless switches in quick settings.", what="net.online", is_=True),
              check("is", "The scam email is reported", "Open Mail and find the message that rushes you for a password.", what="mail[id=m4].state", is_="reported"),
              check("is", "At least 16 GB is free", "Clean up temporary files in Storage.", what="store.free", min=16),
              check("file", "The downloaded film times are still there", "Press Start again and leave Downloads unticked.", path="Downloads/film-times.txt", given=True)],
             ["Click the lock screen.", "Type 2580 and press Enter.", "Press Ctrl + Shift + Esc, select Media Player and select End task.", "Press Win + A and turn Airplane mode off.",
              "Open Mail and report the pay office email.", "Open Settings, System, Storage, Temporary files.", "Tick Temporary files and Thumbnails, then remove them."],
             "Follow the order in the list. Read what each screen says.", project=True),
        task("Final project, part two: show time", "<p>Finish getting ready.</p>"
             + steps("In <strong>Documents</strong>, the folder <strong>Premiere</strong> holds the Programme. Add a line <strong>Snacks by Omar</strong> and save it.", "Make a <strong>ZIP</strong> of the Premiere folder, called <strong>Premiere pack</strong>, in Documents.",
                     "Print <strong>1 copy</strong> of the Programme on the Box office printer.", "Turn on <strong>live captions</strong> and set the volume between <strong>20 and 40</strong>.", "Back up Documents, then <strong>lock</strong> the PC."),
             SHOW,
             [("open", {"app": "notepad", "path": "Documents/Premiere/Programme.txt"}), ("note_type", {"text": "Premiere night\n19:00 Doors open\n19:30 Star Harbour\nSnacks by Omar\n"}), ("note_save", {}),
              ("zip", {"paths": ["Documents/Premiere"], "to": ZIPPED}), ("print", {"file": "Documents/Premiere/Programme.txt", "copies": 1, "printer": "Box office printer"}),
              ("set", {"key": "captions", "value": True}), ("set", {"key": "volume", "value": 30}), ("backup_run", {"folders": ["Documents"]}), ("lock", {})],
             [check("file", "The programme has the snack line", "Open the Programme in the Premiere folder, add the line and save.", path="Documents/Premiere/Programme.txt", has="Snacks by Omar"),
              check("file", "Premiere pack is in Documents", "Right-click the Premiere folder, compress it to ZIP and name it Premiere pack.", path=ZIPPED),
              check("did", "The programme was sent to print", "Open the Programme and print it from the File menu.", act="print"),
              check("is", "Live captions are on", "Use quick settings.", what="set.captions", is_=True),
              check("is", "Volume is between 20 and 40", "Move the volume slider in quick settings.", what="set.volume", min=20, max=40),
              check("is", "Documents is backed up", "Use Windows Backup and include Documents.", what="backup.folders", has="Documents"),
              check("is", "The PC is locked", "Finish with Win + L.", what="power", is_="lock")],
             ["Open File Explorer, Documents, Premiere and double-click Programme.", "Add the line Snacks by Omar and save with Ctrl + S.", "Choose File, then Print, and print 1 copy.", "In Documents, right-click Premiere and choose Compress to ZIP file.",
              "Name it Premiere pack.", "Press Win + A, turn on Live captions and set the volume to 30.", "Open Windows Backup and back up Documents.", "Press Win + L."],
             "Do the file jobs first. Lock last.", project=True),
        learn("The show goes on", "<p>The lights are down and the film is rolling. You fixed, tidied, protected and prepared a real day's worth of problems.</p>"
              "<p>One quiz remains, and then your certificate.</p>",
              remember=["Smallest fix first.", "Look before you delete.", "Back up, then lock."]),
    ),
    lesson("windows-final-quiz-and-certificate", "Final Quiz and Certificate", "Twelve questions about the whole course, your certificate and what to learn next.",
        quiz("Which keys lock the PC at once?", ["Win + L", "Win + E", "Win + A", "Alt + F4"], "L is for lock."),
        quiz("You want a window to fill exactly half of the screen. What is the feature called?",
             ["Snap", "Scale", "Sleep", "Search"], "Snap fits windows into parts of the screen."),
        quiz("You delete a file with the Delete key in File Explorer. Where does it usually go?",
             ["To the Recycle Bin", "Straight to nowhere", "Into your Downloads", "Onto the taskbar"], "From the Recycle Bin you can restore it."),
        quiz("Which app do you use to look through folders and files?",
             ["File Explorer", "Task Manager", "Media Player", "Snipping Tool"], "File Explorer shows your folders."),
        quiz("What does a ZIP file do?",
             ["Packs several files into one", "Locks a file with a password", "Prints a file on two sides", "Turns a picture into text"],
             "A ZIP file holds other files, often using less space."),
        quiz("Which keys open clipboard history?", ["Win + V", "Win + H", "Win + N", "Win + Tab"], "Win + V shows things you copied, once history is on."),
        quiz("Where is the safest place to get a new app from?",
             ["The Microsoft Store or the maker's own site", "A pop-up that says your PC needs it now", "A link in an email from someone unknown", "A free download page covered in adverts"],
             "Trusted sources lower the chance of getting harmful software."),
        quiz("A visitor cannot hear a video. Which feature shows the speech as words?",
             ["Live captions", "Night light", "Sticky keys", "Dark mode"], "Live captions write out speech."),
        quiz("What is phishing?",
             ["A fake message that tries to get your secrets", "A way of finding files by typing their names", "A tool that tidies temporary files for you", "A second desktop for your open windows"],
             "Phishing pretends to be someone you trust."),
        quiz("One app has stopped answering. Which tool can end just that app?",
             ["Task Manager", "Windows Backup", "Disk Storage", "Calculator"], "Select the app and choose End task."),
        quiz("What does Reset this PC with Keep my files remove?",
             ["Your apps and settings", "Your documents only", "Your pictures only", "Nothing at all"],
             "Your own files stay, but apps and settings go."),
        quiz("Why keep a backup somewhere other than your PC?",
             ["The copy survives if the PC fails or is lost", "The PC starts faster when files are copied", "The screen looks clearer with a second copy", "The internet stops working without one"],
             "A copy on the same drive can be lost with the drive."),
        learn("Where next", "<p>Well done, Riley. You started by signing in and ended by rescuing premiere night.</p>"
              + table(["Next", "What it is"], ["Command Prompt", "Do jobs by typing commands. It has its own course here."], ["Office apps", "Documents, spreadsheets and slides."], ["Your own PC", "Try the safe skills: shortcuts, Snap, backup and updates."])
              + "<p>A real PC may look a little different, and a school or work PC may block some settings. That is normal.</p>"
              "<p>Practise once more below, if you like.</p>",
              win={}, remember=["Mildest fix first.", "Stop and check before you click.", "Keep a backup."]),
        certificate=True, certificate_text="and can use and look after a Windows 11 PC.",
        certificate_note="This is a certificate of Compute Lounge. It is not an exam certificate, and it is not from Microsoft."),
]
if __name__ == "__main__":
    write(10, L)
