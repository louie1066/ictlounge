"""Computer Essentials Intermediate, Section 4: A Faster PC. See computer_course2_lib.py. Section 2 gave the short list of free fixes;
this section goes deeper into each one."""
from computer_course2_lib import *

# The pictures of this section (drawn by computer_diagrams2_s4.py): file name in images/computer-course-2/ -> what it shows.
PICTURES = {
    "three-busy-meters.svg": "CPU, Memory and Disk as three bars, one nearly full.",
    "startup-queue.svg": "Apps queuing at a PC as it starts.",
    "downloads-trap.svg": "A Downloads folder holding files that matter.",
    "scary-popup.svg": "An alarming pop-up that asks you to click.",
    "scattered-and-tidy.svg": "A file in scattered blocks on a hard disk, then in one tidy run.",
    "failing-drive-back-up.svg": "A drive with a warning, to be backed up at once.",
    "section-4": "Section picture, 480x340.",
}


def tool(title, pages, vars, icon="gear", buttons=None, **more):
    """A step's "win" for the system tool activity."""
    return {"lab": "tool", "title": title, "icon": icon, "vars": vars, "pages": pages, **({"buttons": buttons} if buttons else {}), **more}


def is_(label, fail, what, value):
    return check("is", label, fail, what="v." + what, is_=value)


def press(i):
    return ("press", {"id": i})


def pick(var, to):
    return ("pick", {"var": var, "to": to})


def go(page):
    return ("go", {"page": page})


def on(var, value=True):
    return ("turn", {"var": var, "on": value})


def choose(var, to):
    return ("choose", {"var": var, "to": to})


def board(boxes, cards):
    """A sorting board. boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]}


def puts(cards):
    return [("put", {"card": c[0], "box": c[2]}) for c in cards]


def sorted_(fail="Place the cards that are left. A wrong box tells you why."):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


# ---------------------------------------------------------------- 1. What is slowing it down?
ALBUM = "Photo Album"


def processes(extra_nav=None):
    """The Processes page: a table with CPU, Memory and Disk, and End task."""
    cols = ["Name", "CPU", "Memory", "Disk"]
    return {"title": "Processes", "nav": "Task Manager", "body": [
        {"facts": [["CPU in use", "{cpu}%"], ["Memory in use", "{mem}%"], ["Disk in use", "{disk}%"]]},
        {"table": cols, "pick": "sel", "rows": [
            {"id": "album", "cells": [ALBUM, "88%", "2,900 MB", "2%"], "icon": "picture", "when": {"ended": False}},
            {"id": "web", "cells": ["Web browser", "3%", "850 MB", "1%"], "icon": "globe"},
            {"id": "notes", "cells": ["Notepad", "0%", "40 MB", "0%"], "icon": "file"},
            {"id": "av", "cells": ["Antivirus service", "2%", "230 MB", "1%"], "icon": "shield"},
            {"id": "explorer", "cells": ["Windows Explorer", "1%", "160 MB", "0%"], "icon": "folder"},
            {"id": "system", "cells": ["System", "1%", "20 MB", "1%"], "icon": "gear"}]},
        {"button": "end", "label": "End task", "primary": True}]}


END_CASES = [
    {"if": {"sel": ""}, "no": "Choose a row in the table first."},
    {"if": {"sel": "system"}, "no": "System is part of Windows. Leave Windows processes alone."},
    {"if": {"sel": "explorer"}, "no": "Windows Explorer runs your taskbar and folders. It is using very little. Leave it."},
    {"if": {"sel": "av"}, "no": "That protects the PC, and it is using very little. Leave it running."},
    {"if": {"sel": {"in": ["web", "notes"]}}, "no": "That app is using very little CPU. Ending it would not speed things up."},
    {"if": {"ended": True}, "no": "Choose a row in the table first."},
    {"if": {"saved": False}, "no": "Stop. Photo Album has a caption that is not saved. Open its window and save first."},
    {"set": {"ended": True, "sel": "", "cpu": 7, "mem": 34, "disk": 4}, "say": "Photo Album has closed. Look at the CPU now."}]

slow = lesson("what-slows-it-down", "What Is Slowing It Down?", "Use Task Manager to find the real cause, then close the right app safely.",
    learn("Ask Task Manager", "<p>A slow PC is busy with something, or short of something. <strong>Task Manager</strong> shows which. Press "
          "<strong>Ctrl</strong>, <strong>Shift</strong> and <strong>Esc</strong> together, then open the <strong>Processes</strong> page. "
          "A <strong>process</strong> is a program, or part of one, that is running now.</p><!--term-->",
          terms=[term("Process", "A program, or a part of one, that is running now.")]),
    learn("Three columns to watch", "<p>The <strong>CPU</strong> is the processor, which does the work. <strong>Memory</strong> holds what is "
          "open right now. <strong>Disk</strong> shows how busy the drive is.</p><!--term-->"
          "<p>Click a column name to put the biggest users at the top. Watch for a while. A short jump is normal. A number that stays very high "
          "while the PC feels slow is your clue.</p>",
          terms=[term("CPU", "The processor: the chip that does the PC's thinking.")],
          image=pic("three-busy-meters.svg", "Three bars for CPU, memory and disk, with the CPU bar nearly full.")),
    task("Your turn: which column is the clue?", "<p>Read what Task Manager showed each time. On the sorting board, click, or tap, a card, "
         "then the box for the part that is under strain.</p>",
         board([("cpu", "CPU"), ("ram", "Memory"), ("disk", "Disk")], [
             ("a", "Video app at 95% CPU", "cpu", "The number that stands out is in the CPU column."),
             ("b", "Memory 96%, fifty tabs open", "ram", "The open tabs are filling the memory."),
             ("c", "Disk stays at 100%, files open slowly", "disk", "The drive cannot keep up."),
             ("d", "Fans loud, one app at 90% CPU", "cpu", "The processor is working very hard, so it gets warm."),
             ("e", "Memory full, swapping apps is slow", "ram", "There is not enough room for all the open apps.")]),
         puts([("a", "", "cpu"), ("b", "", "ram"), ("c", "", "disk"), ("d", "", "cpu"), ("e", "", "ram")]),
         sorted_(),
         ["Put the video app card in CPU.", "Put the fifty tabs card in Memory.", "Put the 100% disk card in Disk.",
          "Put the loud fans card in CPU.", "Put the swapping apps card in Memory."],
         "Look for the number or word that stands out."),
    learn("Close it kindly first", "<p>Found the busy app? Save your work, then close it with its own <strong>X</strong> button. If it will "
          "not close, select it in Task Manager and choose <strong>End task</strong>.</p><!--term-->"
          + warn("End task stops a program at once. Work that is not saved can be lost.")
          + "<p>Do not end things you do not recognise. Many belong to Windows, and the PC may need them.</p>",
          terms=[term("End task", "A Task Manager button that forces a program to stop.")]),
    task("Your turn: stop the right one", "<p>Tess's PC is crawling. In <strong>Task Manager</strong>, find the process that is using the most "
         "CPU. Its window has a caption that Tess has not saved. Choose <strong>Photo Album</strong> in the side list, press <strong>Save</strong>, "
         "and try <strong>Close window</strong>. Go back to <strong>Task Manager</strong>, choose the right row and press <strong>End task</strong>.</p>",
         tool("Practice PC", {
             "main": processes(),
             "album": {"title": "Photo Album", "nav": "Photo Album", "when": {"ended": False}, "body": [
                 {"p": "Caption: Sunflower day at Green Lane"},
                 {"note": "Saved: {savedword}"},
                 {"button": "save", "label": "Save", "primary": True},
                 {"button": "close", "label": "Close window"}]}},
             {"sel": "", "saved": False, "savedword": "No", "ended": False, "cpu": 95, "mem": 61, "disk": 5}, icon="app",
             buttons={"end": END_CASES,
                      "save": [{"set": {"saved": True, "savedword": "Yes"}, "say": "Caption saved."}],
                      "close": [{"no": "The window does not close. The app is stuck, so use End task in Task Manager."}]}),
         [go("album"), press("save"), go("main"), pick("sel", "album"), press("end")],
         [is_("The caption is saved", "Open Photo Album from the side list and press Save.", "saved", True),
          is_("The busy app has been stopped", "In Task Manager, choose the row with the most CPU, then press End task.", "ended", True)],
         ["Choose Photo Album in the side list.", "Press Save.", "Choose Task Manager.", "Choose the Photo Album row.", "Press End task."],
         "Save before you stop anything."),
    learn("A gentler choice", "<p><strong>Efficiency mode</strong> turns down the priority of a process, so it may run more slowly and use less "
          "power. Other apps get a better turn. Open the arrow beside an app, select a process and choose <strong>Efficiency mode</strong>.</p>"
          "<p>It is greyed out for core Windows processes. A leaf symbol beside a web browser is often normal, because some browsers switch it "
          "on themselves.</p>"),
    quiz("Disk is at 100% for a minute and files open slowly. What should you do first?",
         ["Look in the Disk column to see which app is busy", "End every process in the list, one at a time", "Delete the Windows folder to free the drive",
          "Buy a new monitor so that files open faster"],
         "Find the cause before you act. The Disk column points to the app that is using the drive."),
    learn("What you know now", "<p>You can read the three busy columns, and close the right app without losing work.</p>",
          remember=["Watch CPU, Memory and Disk.", "A short jump is normal.", "Save first, then close. End task is the last choice.",
                    "Leave Windows processes alone."]),
)

# ---------------------------------------------------------------- 2. Startup apps
def startup_page(rows, nav=None, note=None):
    page = {"title": "Startup apps", "body": ([{"note": note}] if note else []) + [
        {"table": ["Name", "Status", "Startup impact"], "pick": "row", "rows": rows},
        {"button": "disable", "label": "Disable", "primary": True},
        {"button": "enable", "label": "Enable"}]}
    if nav:
        page["nav"] = nav
    return page


START_ROWS = [
    {"id": "av", "cells": ["Antivirus", "{av}", "High"], "icon": "shield"},
    {"id": "game", "cells": ["Game Launcher", "{game}", "High"], "icon": "app"},
    {"id": "call", "cells": ["Video Call", "{call}", "Medium"], "icon": "video"},
    {"id": "music", "cells": ["Music Player", "{music}", "Medium"], "icon": "app"},
    {"id": "sync", "cells": ["Cloud Backup", "{sync}", "Medium"], "icon": "folder"},
    {"id": "xq", "cells": ["xq-helper", "{xq}", "Low"], "icon": "gear"}]


def disable_cases(wanted, keep):
    """wanted: rows that may be switched off. keep: row -> why it stays."""
    cases = [{"if": {"row": ""}, "no": "Choose an app in the list first."}]
    cases += [{"if": {"row": r}, "no": why} for r, why in keep.items()]
    for r in wanted:
        cases += [{"if": {"row": r, r: "Disabled"}, "no": "That one is already disabled."},
                  {"if": {"row": r}, "set": {r: "Disabled"}, "say": "It will not start by itself now. You can still open it."}]
    return cases


def enable_cases(names):
    return ([{"if": {"row": ""}, "no": "Choose an app in the list first."}]
            + [c for r in names for c in ({"if": {"row": r, r: "Enabled"}, "no": "That one is already enabled."},
                                          {"if": {"row": r}, "set": {r: "Enabled"}, "say": "It will start with the PC again."})])


ROWS_ALL = ["av", "game", "call", "music", "sync", "xq"]
STATUS = {r: "Enabled" for r in ROWS_ALL}
KEEP = {"av": "Keep security software starting. It protects the PC from the moment it is on.",
        "sync": "Tess needs her files copied to the cloud. Keep this one.",
        "call": "Tess joins a call as soon as the PC starts. She wants this one.",
        "xq": "You do not know what this is yet. Look it up before you change it."}

startup = lesson("startup-apps", "Apps That Start by Themselves", "Choose which apps open with the PC, and keep the important ones.",
    learn("The morning queue", "<p>Some apps start by themselves when you sign in. These are <strong>startup apps</strong>. Each one uses some "
          "of the processor, drive and memory, so a long queue can make the PC slow to get going.</p><!--term-->",
          terms=[term("Startup app", "An app that opens by itself when you sign in.")],
          image=pic("startup-queue.svg", "A row of apps waiting in a queue for a PC that is starting.")),
    learn("Where to look", "<p>Open <strong>Task Manager</strong> and choose <strong>Startup apps</strong>. Or go to <strong>Settings</strong>, "
          "<strong>Apps</strong>, <strong>Startup</strong>, where each app has an <strong>On</strong> and <strong>Off</strong> switch.</p>"
          "<p>Task Manager also shows <strong>Startup impact</strong>: High, Medium or Low. It is judged from how much processor and drive "
          "time the app takes while the PC starts.</p><!--term-->",
          terms=[term("Startup impact", "How much an app slows the start of the PC.")]),
    learn("Off is not removed", "<p>To stop one, select it and choose <strong>Disable</strong>. The app stays on the PC and you can still open "
          "it. <strong>Enable</strong> usually puts things back.</p>"
          "<p>Some apps have their own setting to start with Windows, and may turn themselves on again. Check inside the app's settings.</p>"),
    task("Your turn: shorten Tess's queue", "<p>Tess needs her antivirus, her cloud backup and a video call as soon as the PC starts. She does "
         "not need games or music then. Select an app that she does not need and press <strong>Disable</strong>. Do the same for the other one. "
         "Leave anything you do not know.</p>",
         tool("Task Manager", {"main": startup_page(START_ROWS)}, {"row": "", **STATUS}, icon="power",
              buttons={"disable": disable_cases(["game", "music"], KEEP), "enable": enable_cases(ROWS_ALL)}),
         [pick("row", "game"), press("disable"), pick("row", "music"), press("disable")],
         [is_("Game Launcher no longer starts by itself", "Select Game Launcher, then press Disable.", "game", "Disabled"),
          is_("Music Player no longer starts by itself", "Select Music Player, then press Disable.", "music", "Disabled")],
         ["Select Game Launcher.", "Press Disable.", "Select Music Player.", "Press Disable."],
         "Ask of each app: does Tess need it the moment the PC starts?"),
    learn("What to leave alone", "<p>Keep security software switched on. Keep anything that copies or backs up your files.</p>"
          "<p>If you do not know a name, do not guess. Search for it on the web, or ask someone who knows. A high impact does not mean an app "
          "is bad. It only means that it takes more time to start.</p>"),
    task("Your turn: on, off or check first?", "<p>On Ivan's PC, what should each startup app get? Click, or tap, a card, then a box.</p>",
         board([("keep", "Leave on"), ("off", "Disable"), ("check", "Check first")], [
             ("a", "His antivirus", "keep", "Security should start with the PC."),
             ("b", "A game shop he opens once a month", "off", "He can open it by hand when he wants it."),
             ("c", "A name made of random letters", "check", "Find out what it is before you change it."),
             ("d", "The backup of his garden photos", "keep", "If it stops, new photos may not be copied."),
             ("e", "A chat app he never uses", "off", "It takes time at every start for nothing.")]),
         puts([("a", "", "keep"), ("b", "", "off"), ("c", "", "check"), ("d", "", "keep"), ("e", "", "off")]),
         sorted_(),
         ["Put the antivirus card in Leave on.", "Put the game shop card in Disable.", "Put the random letters card in Check first.",
          "Put the backup card in Leave on.", "Put the chat app card in Disable."],
         "Protect, back up, or unknown: do not switch those off in a hurry."),
    fill("Finish the sentences.",
         ["A [[startup]] app opens by itself when you sign in.", "Choosing [[Disable]] does not remove the app.",
          "Leave your [[security]] software switched on."],
         ["Delete", "game", "printer"],
         "Disable changes when an app starts, not whether you have it."),
    quiz("Tess disables Music Player at startup. What happens to it?",
         ["It stays installed and opens when she asks", "It is removed and must be installed again", "Its music files are moved to the Recycle Bin",
          "It can never be opened on that PC again"],
         "Disable only stops the app from starting by itself."),
    learn("What you know now", "<p>You can find the startup apps, read their impact and switch off the right ones.</p>",
          remember=["Task Manager and Settings both list startup apps.", "Disable is not the same as uninstall.",
                    "Keep security and backup on.", "Look up names you do not know."]),
)

# ---------------------------------------------------------------- 3. Clean up safely
TEMP_PAGE = {"title": "Temporary files", "body": [
    {"note": "Tick what to remove. Downloads holds: seed order form.pdf, bench photo.jpg. The Recycle Bin holds a photo that Tess wants back."},
    {"switch": "Temporary files (3.1 GB)", "var": "t_temp"},
    {"switch": "Thumbnails (0.4 GB)", "var": "t_thumbs"},
    {"switch": "Downloads (2.6 GB)", "var": "t_down"},
    {"switch": "Recycle Bin (1.2 GB)", "var": "t_bin"},
    {"button": "remove", "label": "Remove files", "primary": True}]}

REMOVE_CASES = [
    {"if": {"t_down": True}, "no": "Downloads holds files that Tess needs, such as the seed order form. Switch that tick off."},
    {"if": {"t_bin": True}, "no": "Tess wants a photo back from the Recycle Bin. Emptying it is for good. Switch that tick off."},
    {"if": {"removed": True}, "no": "Those files have gone already."},
    {"if": {"t_temp": True, "t_thumbs": True}, "set": {"removed": True, "used": 228.5, "t_temp": False, "t_thumbs": False}, "say": "3.5 GB freed."},
    {"no": "Switch on both Temporary files and Thumbnails first."}]

SENSE_PAGE = {"title": "Storage Sense", "body": [
    {"p": "Storage Sense can tidy drive C: for you."},
    {"switch": "Storage Sense", "var": "sense"},
    {"choice": "Delete files in my Downloads folder", "var": "downkeep", "options": [["never", "Never"], ["d30", "After 30 days"]],
     "cases": [{"if": {"to": "d30"}, "no": "That would delete real files from Downloads. Keep Never for Tess."}, {}]}]}

STORE_VARS = {"used": 232.0, "removed": False, "t_temp": False, "t_thumbs": False, "t_down": False, "t_bin": False, "sense": False, "downkeep": "never"}


def storage_page(nav=None):
    page = {"title": "Storage", "body": [
        {"meter": "Local Disk (C:)", "var": "used", "max": 238, "unit": "GB"},
        {"h": "Cleanup recommendations"},
        {"link": "Temporary files", "go": "temp"},
        {"link": "Storage Sense", "go": "sense"}]}
    if nav:
        page["nav"] = nav
    return page


clean = lesson("clean-up-safely", "Clean Up Safely", "Free space without losing files, and say no to scary cleaner apps.",
    learn("Why space matters", "<p>A drive that is nearly full can slow the PC and stop updates. Open <strong>Settings</strong>, "
          "<strong>System</strong>, <strong>Storage</strong>. The bar at the top shows how full the drive is, and turns red when space is low.</p>"
          "<p>Under <strong>Cleanup recommendations</strong>, Windows groups things you might remove: temporary files, large or unused files, "
          "files already in the cloud, and unused apps.</p><!--term-->",
          terms=[term("Temporary files", "Leftover files that Windows and apps made for a short job.")]),
    learn("The Downloads trap", warn("Check before you delete. Once the Recycle Bin is emptied, those files are gone for good.")
          + "<p><strong>Downloads</strong> sounds like a place for rubbish. It often holds forms, tickets and photos that you still need. Open "
          "the folder and look first. Move the keepers somewhere else.</p>"
          "<p>Space from deleted files is not freed until the <strong>Recycle Bin</strong> is emptied.</p>",
          image=pic("downloads-trap.svg", "A Downloads folder holding a seed order and a photo, with a warning to look first.")),
    learn("Let Windows help", "<p><strong>Storage Sense</strong> can tidy for you. It is found on the Storage page, and works on the C: drive. "
          "It can empty old things from the Recycle Bin, so check what is in there.</p><!--term-->"
          "<p>It leaves Downloads alone unless you choose a time under <strong>Delete files in my Downloads folder</strong>. That choice deletes "
          "real files. <strong>Run Storage Sense now</strong> starts it at once.</p>",
          terms=[term("Storage Sense", "A Windows setting that clears some unneeded files by itself.")]),
    task("Your turn: make room on Tess's PC", "<p>Choose <strong>Temporary files</strong>. Switch on <strong>Temporary files</strong> and "
         "<strong>Thumbnails</strong> only, then press <strong>Remove files</strong>. Choose <strong>Storage</strong> in the side list, open "
         "<strong>Storage Sense</strong> and switch it on. Leave Downloads safe.</p>",
         tool("Settings", {"main": storage_page("Storage"), "temp": TEMP_PAGE, "sense": SENSE_PAGE}, dict(STORE_VARS), icon="drive",
              buttons={"remove": REMOVE_CASES}),
         [go("temp"), on("t_temp"), on("t_thumbs"), press("remove"), go("main"), go("sense"), on("sense")],
         [is_("The leftover files are gone", "Tick Temporary files and Thumbnails only, then press Remove files.", "removed", True),
          is_("Storage Sense is on", "Open Storage Sense from the Storage page and switch it on.", "sense", True)],
         ["Choose Temporary files.", "Switch on Temporary files.", "Switch on Thumbnails.", "Press Remove files.", "Choose Storage.",
          "Choose Storage Sense.", "Switch Storage Sense on."],
         "Thumbnails are small preview pictures. Windows makes them again when needed."),
    learn("Apps that shout", "<p>Be wary of a \"PC booster\" that fills the screen with alarms and asks for money to fix them. Microsoft treats "
          "software that exaggerates problems to get payment as unwanted software.</p>"
          "<p>Avoid <strong>registry cleaners</strong> too. The <strong>registry</strong> is where Windows keeps its settings. Microsoft does "
          "not support these cleaners, and a wrong change can stop Windows working.</p><!--term-->",
          terms=[term("Registry", "A large store of settings that Windows and apps rely on.")],
          image=pic("scary-popup.svg", "An alarming pop-up asking for money, marked as something not to trust.")),
    task("Your turn: help or harm?", "<p>Sort each idea for freeing space or speeding up. Click, or tap, a card, then a box.</p>",
         board([("yes", "Sensible"), ("no", "Avoid")], [
             ("a", "Uninstall a game nobody plays", "yes", "It frees space, and you can install it again."),
             ("b", "Pay a pop-up that found 999 problems", "no", "Alarms that ask for money are a warning sign."),
             ("c", "Run a registry cleaner", "no", "A wrong registry change can break Windows."),
             ("d", "Move old videos to another drive", "yes", "The files are kept and space is freed."),
             ("e", "Empty Downloads without looking", "no", "It may hold files you still need.")]),
         puts([("a", "", "yes"), ("b", "", "no"), ("c", "", "no"), ("d", "", "yes"), ("e", "", "no")]),
         sorted_(),
         ["Put the game card in Sensible.", "Put the pop-up card in Avoid.", "Put the registry card in Avoid.",
          "Put the videos card in Sensible.", "Put the Downloads card in Avoid."],
         "Sensible steps are ones you understand and can check."),
    quiz("Which folder should you open and check before removing anything from it?",
         ["Downloads, as it may hold files you need", "Temporary files, as photos are stored there", "Thumbnails, as they are your only pictures",
          "Storage Sense, as it is where letters are saved"],
         "Downloads often holds forms, tickets and photos that matter."),
    learn("What you know now", "<p>You can free space with Windows' own tools and keep the files that matter.</p>",
          remember=["Use Settings, System, Storage.", "Check Downloads and the Recycle Bin first.", "Storage Sense can tidy drive C: for you.",
                    "Avoid scary boosters and registry cleaners."]),
)

# ---------------------------------------------------------------- 4. Defrag or TRIM?
DRIVE_PAGE_BODY = [
    {"table": ["Drive", "Media type", "Current status"], "pick": "drv", "rows": [
        {"id": "c", "cells": ["Windows (C:)", "Solid state drive", "{cst}"], "icon": "chip"},
        {"id": "d", "cells": ["Photos (D:)", "Hard disk drive", "{dst}"], "icon": "disk"}]},
    {"button": "analyse", "label": "Analyse"},
    {"button": "optimise", "label": "Optimise", "primary": True},
    {"h": "Scheduled optimisation"},
    {"facts": [["Schedule", "{schedword}"]]},
    {"link": "Change settings", "go": "sched"}]

DRIVE_BUTTONS = {
    "analyse": [{"if": {"drv": ""}, "no": "Choose a drive in the list first."},
                {"if": {"drv": "c"}, "no": "Analyse is for hard disks. For the SSD, use Optimise."},
                {"if": {"dst": "OK (0% fragmented)"}, "say": "This drive is already tidy."},
                {"busy": "Analysing...", "set": {"analysed": True, "dst": "Needs optimising (23% fragmented)"}}],
    "optimise": [{"if": {"drv": ""}, "no": "Choose a drive in the list first."},
                 {"if": {"drv": "c"}, "busy": "Trimming...", "set": {"cst": "OK (trimmed today)"}, "say": "TRIM has run on the SSD."},
                 {"if": {"analysed": False}, "no": "For this task, press Analyse first, to see whether the hard disk needs it."},
                 {"busy": "Defragmenting...", "set": {"dst": "OK (0% fragmented)"}, "say": "The pieces are back together."}]}

SCHED_PAGE = {"title": "Optimisation schedule", "body": [
    {"switch": "Run on a schedule", "var": "sched", "cases": [{"if": {"to": True}, "set": {"schedword": "On"}},
                                                              {"set": {"schedword": "Off"}}]},
    {"choice": "Frequency", "var": "every", "options": [["Daily", "Daily"], ["Weekly", "Weekly"], ["Monthly", "Monthly"]]},
    {"link": "Back to drives", "go": "main"}]}

DRIVE_VARS = {"drv": "", "cst": "Needs optimising", "dst": "Not analysed", "analysed": False, "sched": False, "schedword": "Off", "every": "Monthly"}

defrag = lesson("defrag-or-trim", "Defrag or TRIM?", "Care for a hard disk and an SSD the right way, with one Windows tool.",
    learn("Pieces all over", "<p>On a hard disk, one file can end up in pieces in different places. This is called "
          "<strong>fragmentation</strong>. The disk has to move about to collect the pieces, which takes time.</p><!--term-->"
          "<p><strong>Defragmenting</strong> puts the pieces of each file together, so reading it is easier.</p>",
          terms=[term("Fragmentation", "When a file is stored in scattered pieces.")],
          image=pic("scattered-and-tidy.svg", "A disk with one file in scattered blocks, and the same file with its blocks together.")),
    learn("An SSD is different", "<p>A solid state drive, or <strong>SSD</strong>, has no moving parts. Windows cares for it with "
          "<strong>TRIM</strong>, which tells the drive which space it can clear when it is not busy.</p><!--term-->"
          "<p>Windows calls both jobs <strong>optimising</strong> and picks the right one. Let Windows do it. You often need no other tool.</p>",
          terms=[term("TRIM", "A message to an SSD about space it can clear.")]),
    learn("Find the window", "<p>Search for <strong>defrag</strong> and open <strong>Defragment and Optimise Drives</strong>. Some PCs spell "
          "it Optimize. It lists each drive, its media type and its status.</p>"
          "<p>For a hard disk, <strong>Analyse</strong> checks how scattered it is. <strong>Optimise</strong> does the work. It can take a "
          "long time on a full hard disk.</p>"),
    task("Your turn: two drives", "<p>Choose <strong>Photos (D:)</strong>, press <strong>Analyse</strong>, then <strong>Optimise</strong>. "
         "Choose <strong>Windows (C:)</strong> and press <strong>Optimise</strong>. Open <strong>Change settings</strong>, switch on "
         "<strong>Run on a schedule</strong> and choose <strong>Weekly</strong>.</p>",
         tool("Optimise Drives", {"main": {"title": "Your drives", "body": DRIVE_PAGE_BODY}, "sched": SCHED_PAGE}, dict(DRIVE_VARS), icon="drive",
              buttons=DRIVE_BUTTONS),
         [pick("drv", "d"), press("analyse"), press("optimise"), pick("drv", "c"), press("optimise"), go("sched"), on("sched"), choose("every", "Weekly")],
         [is_("The hard disk is tidy", "Choose Photos (D:), press Analyse, then Optimise.", "dst", "OK (0% fragmented)"),
          is_("The SSD has been optimised", "Choose Windows (C:) and press Optimise.", "cst", "OK (trimmed today)"),
          is_("The schedule is on", "Open Change settings and switch on Run on a schedule.", "sched", True),
          is_("It runs every week", "In Change settings, choose Weekly.", "every", "Weekly")],
         ["Choose Photos (D:).", "Press Analyse.", "Press Optimise.", "Choose Windows (C:).", "Press Optimise.", "Choose Change settings.",
          "Switch on Run on a schedule.", "Choose Weekly."],
         "Analyse is only for the hard disk."),
    learn("Set it and leave it", "<p>Windows normally optimises drives every week by itself. Under <strong>Change settings</strong> you can "
          "choose Daily, Weekly or Monthly, or switch it off.</p>"
          "<p>Leave the schedule on. If a few runs are missed, for example because the PC was off, Windows runs it more often to catch up.</p>"),
    fill("Choose the right words.",
         ["Defragmenting helps a [[hard disk]].", "An SSD is cared for with [[TRIM]].", "Windows runs the job on a [[schedule]]."],
         ["monitor", "Recycle Bin", "password"],
         "Hard disk and SSD need different care, and Windows handles both."),
    quiz("What should you usually do about optimising an SSD?",
         ["Leave the Windows schedule switched on", "Install a tool that defragments it daily", "Delete half of the files to keep it fast",
          "Turn the PC off so the drive can rest"],
         "Windows sends TRIM to an SSD on its schedule, so you do not need to do anything extra."),
    learn("What you know now", "<p>You know the difference between defragmenting and TRIM, and where to check both.</p>",
          remember=["Hard disks can get fragmented.", "SSDs use TRIM.", "Windows chooses the right job.", "Keep the schedule on."]),
)

# ---------------------------------------------------------------- 5. Still slow
STUCK_PAGES = {
    "main": {"title": "Windows Update", "nav": "Windows Update", "body": [
        {"note": "{upd}"},
        {"button": "check", "label": "Check for updates", "primary": True}]},
    "scan": {"title": "Virus & threat protection", "nav": "Windows Security", "body": [
        {"note": "{scanword}"},
        {"button": "quick", "label": "Quick scan", "primary": True}]},
    "power": {"title": "Power & battery", "nav": "Power & battery", "body": [
        {"p": "Ivan's PC is plugged in."},
        {"choice": "Power mode", "var": "mode", "options": [["eff", "Best power efficiency"], ["bal", "Balanced"], ["best", "Best performance"]]}]}}

still = lesson("still-slow", "Something Went Wrong? Still Slow", "Check updates, malware, power, effects, heat and the health of the drive.",
    learn("Updates and malware", "<p>Still slow? In <strong>Settings</strong>, open <strong>Windows Update</strong> and choose <strong>Check for "
          "updates</strong>. Extra ones, often for drivers, are under <strong>Advanced options</strong>, <strong>Optional updates</strong>.</p>"
          "<p><strong>Malware</strong> is harmful software, and it can use up your PC. Open <strong>Windows Security</strong>, <strong>Virus &amp; "
          "threat protection</strong> and run a <strong>Quick scan</strong>.</p><!--term-->",
          terms=[term("Malware", "Software made to harm a PC or the person using it.")]),
    learn("Power and effects", "<p>Under <strong>Settings</strong>, <strong>System</strong>, <strong>Power &amp; battery</strong>, the "
          "<strong>Power mode</strong> can be set to <strong>Best performance</strong>. It uses more power, drains a laptop battery sooner and "
          "may make the PC warmer.</p>"
          "<p>For an older PC, search for <strong>Adjust the appearance and performance of Windows</strong> and choose <strong>Adjust for best "
          "performance</strong>. Windows looks plainer.</p>"),
    learn("Heat", "<p>A PC that is too hot often slows itself down. Keep the air vents clear. Stand a laptop on a hard, flat surface, not on a "
          "bed or a cushion.</p>"
          "<p>If it smells of burning, or shuts off again and again, stop using it and ask for expert help.</p>"),
    task("Your turn: three more checks for Ivan", "<p>Press <strong>Check for updates</strong>. Choose <strong>Windows Security</strong> in the "
         "side list and press <strong>Quick scan</strong>. Then choose <strong>Power &amp; battery</strong> and pick <strong>Best "
         "performance</strong>.</p>",
         tool("Settings", STUCK_PAGES, {"upd": "Last checked: three weeks ago", "updated": False, "scanword": "No recent scan", "scanned": False,
                                        "mode": "eff"},
              buttons={"check": [{"busy": "Checking...", "set": {"updated": True, "upd": "You're up to date."}}],
                       "quick": [{"busy": "Scanning...", "set": {"scanned": True, "scanword": "No current threats."}}]}),
         [press("check"), go("scan"), press("quick"), go("power"), choose("mode", "best")],
         [is_("Updates have been checked", "Press Check for updates on the Windows Update page.", "updated", True),
          is_("A quick scan has run", "Choose Windows Security and press Quick scan.", "scanned", True),
          is_("Power mode is Best performance", "Choose Power & battery, then Best performance.", "mode", "best")],
         ["Press Check for updates.", "Choose Windows Security.", "Press Quick scan.", "Choose Power & battery.", "Choose Best performance."],
         "Ivan's PC is a desktop that stays plugged in, so battery life is not a worry."),
    learn("A drive that is failing", warn("If Windows warns about a drive, back up your important files at once. Then get help.")
          + "<p>A failing drive can cause slowness, freezing, long start-ups or update trouble. You can look under <strong>Settings</strong>, "
          "<strong>System</strong>, <strong>Storage</strong>, <strong>Advanced storage settings</strong>, <strong>Disks &amp; volumes</strong>. "
          "Open the disk's <strong>Properties</strong> to see its health.</p><!--term-->",
          terms=[term("Back up", "To keep a second copy of files somewhere else.")],
          image=pic("failing-drive-back-up.svg", "A drive with a warning sign beside a second drive for the backup.")),
    task("Your turn: symptom and cause", "<p>Match each clue to the most likely cause. Click, or tap, a card, then a box.</p>",
         board([("heat", "Too hot"), ("drive", "Failing drive"), ("space", "Drive nearly full"), ("mal", "Possible malware")], [
             ("a", "Laptop on a duvet, fans roaring", "heat", "The soft cover can block the air vents."),
             ("b", "Windows warns about a drive, files freeze", "drive", "Back up at once and get help."),
             ("c", "Storage bar is red, updates fail", "space", "Updates need free room on the drive."),
             ("d", "Unknown pop-ups and a new toolbar", "mal", "Run a scan in Windows Security.")]),
         puts([("a", "", "heat"), ("b", "", "drive"), ("c", "", "space"), ("d", "", "mal")]),
         sorted_(),
         ["Put the duvet card in Too hot.", "Put the drive warning card in Failing drive.", "Put the red bar card in Drive nearly full.",
          "Put the pop-ups card in Possible malware."],
         "Look for the strongest clue on each card."),
    learn("When the PC is old", "<p>Some old PCs gain very little from settings and tidying. If it is slow after all these checks, more "
          "memory or an SSD, as in Section 2, may be the answer. A newer PC may be another.</p>"
          "<p>A repair shop can tell you which is worth it.</p>"),
    quiz("Windows shows a warning about your drive. What comes first?",
         ["Back up your important files at once", "Defragment the drive several times", "Change the power mode to Best performance",
          "Install a booster app to repair it"],
         "A warning can mean the drive is failing, so protect the files before anything else."),
    learn("What you know now", "<p>You have more places to look when a PC stays slow, and you know when files are at risk.</p>",
          remember=["Check updates and scan for malware.", "Power mode and visual effects can help.", "Keep the vents clear.",
                    "A drive warning means back up now."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
PROJECT_PAGES = {
    "main": processes(),
    "startup": startup_page(START_ROWS, nav="Startup apps",
                            note="Ivan needs antivirus, cloud backup and video calls at start. He does not need games or music."),
    "store": storage_page("Storage"),
    "temp": {"title": "Temporary files", "body": [
        {"note": "Downloads holds Ivan's seed receipts. The Recycle Bin holds a photo he wants back."}] + TEMP_PAGE["body"][1:]},
    "sense": SENSE_PAGE,
    "drives": {"title": "Optimise Drives", "nav": "Optimise Drives", "body": DRIVE_PAGE_BODY},
    "sched": {"title": SCHED_PAGE["title"], "body": SCHED_PAGE["body"][:2] + [{"link": "Back to drives", "go": "drives"}]},
}
PROJECT_REMOVE = [{"if": {"t_down": True}, "no": "Downloads holds Ivan's seed receipts. Switch that tick off."},
                  {"if": {"t_bin": True}, "no": "Ivan wants a photo back from the Recycle Bin. Switch that tick off."}] + REMOVE_CASES[2:]
PROJECT_END = [dict(c) for c in END_CASES]
PROJECT_END[-2] = {"if": {"saved": False}, "no": "Stop. Photo Album has work that is not saved. Open its window and save first."}
PROJECT_PAGES["album"] = {"title": "Photo Album", "nav": "Photo Album", "when": {"ended": False}, "body": [
    {"p": "Caption: Ivan's pumpkins"}, {"note": "Saved: {savedword}"}, {"button": "save", "label": "Save", "primary": True}]}

PROJECT_VARS = {"sel": "", "saved": False, "savedword": "No", "ended": False, "cpu": 95, "mem": 61, "disk": 5, "row": "", **STATUS,
                **STORE_VARS, **DRIVE_VARS}

final = lesson("computer-2-section-4-quiz-and-project", "Section 4 Quiz and Project", "Test what you know, then give Ivan's PC a full speed check.",
    quiz("A PC feels slow. Where can you see which app is using the most processor?",
         ["The Processes page of Task Manager", "The Recycle Bin on the desktop", "The Storage Sense page in Settings",
          "The list of fonts in Settings"],
         "Processes shows what each running program uses."),
    quiz("Which startup app should usually stay on?",
         ["The security software that guards the PC", "A game shop that is used once a month", "A music player that is rarely opened",
          "A chat app that nobody has ever used"],
         "Security should be running from the start."),
    quiz("What can happen when you press End task?",
         ["Unsaved work in that program can be lost", "The program is uninstalled from the PC", "Your files are moved into the Downloads folder",
          "Windows installs its updates straight away"],
         "End task forces the program to stop, so save first."),
    quiz("Which sentence about drives is true?",
         ["A hard disk is defragmented and an SSD is trimmed", "An SSD is defragmented and a hard disk is trimmed", "Both drives must be defragmented every hour",
          "Neither drive is ever looked after by Windows"],
         "Windows calls both jobs optimising and picks the right one."),
    quiz("A pop-up says your PC has 2,000 errors and asks you to pay. What should you do?",
         ["Do not pay, close it and scan with Windows Security", "Pay quickly so that the errors are cleared", "Run a registry cleaner to check what it found",
          "Type your card number to see the full list"],
         "Alarming messages that ask for money are a warning sign."),
    quiz("Which file place needs a careful look before you empty it?",
         ["The Recycle Bin, because emptying it is final", "Temporary files, because they are your photos", "The Start menu, because it stores your work",
          "Task Manager, because it keeps deleted files"],
         "Once the Recycle Bin is emptied, its files are gone."),
    task("Project: Ivan's speed check", "<p>Ivan's PC is slow. Use the side list to work through it.</p>"
         + steps("<strong>Photo Album</strong>: save. <strong>Task Manager</strong>: end the busy app.",
                 "<strong>Startup apps</strong>: disable what Ivan does not need.",
                 "<strong>Storage</strong>: remove only the safe files and switch on Storage Sense.",
                 "<strong>Optimise Drives</strong>: analyse and optimise D:, optimise C:, then set a weekly schedule."),
         tool("Practice PC", PROJECT_PAGES, PROJECT_VARS, icon="tools",
              buttons={"end": PROJECT_END, "save": [{"set": {"saved": True, "savedword": "Yes"}, "say": "Saved."}],
                       "disable": disable_cases(["game", "music"], {
                           "av": "Keep security software starting.", "sync": "Ivan needs his files backed up. Keep this one.",
                           "call": "Ivan needs video calls at start.", "xq": "You do not know what this is yet. Look it up first."}),
                       "enable": enable_cases(ROWS_ALL), "remove": PROJECT_REMOVE, **DRIVE_BUTTONS}),
         [go("album"), press("save"), go("main"), pick("sel", "album"), press("end"),
          go("startup"), pick("row", "game"), press("disable"), pick("row", "music"), press("disable"),
          go("store"), go("temp"), on("t_temp"), on("t_thumbs"), press("remove"), go("store"), go("sense"), on("sense"),
          go("drives"), pick("drv", "d"), press("analyse"), press("optimise"), pick("drv", "c"), press("optimise"),
          go("sched"), on("sched"), choose("every", "Weekly")],
         [is_("The busy app has been stopped safely", "Save in Photo Album, then end it in Task Manager.", "ended", True),
          is_("Game Launcher is off at startup", "On Startup apps, select Game Launcher and press Disable.", "game", "Disabled"),
          is_("Music Player is off at startup", "On Startup apps, select Music Player and press Disable.", "music", "Disabled"),
          is_("The leftover files are gone", "In Temporary files, tick Temporary files and Thumbnails only, then remove them.", "removed", True),
          is_("Storage Sense is on", "Open Storage Sense and switch it on.", "sense", True),
          is_("The hard disk is tidy", "On Optimise Drives, analyse and optimise Photos (D:).", "dst", "OK (0% fragmented)"),
          is_("The SSD has been optimised", "Choose Windows (C:) and press Optimise.", "cst", "OK (trimmed today)"),
          is_("The drives are optimised every week", "Open Change settings, switch the schedule on and choose Weekly.", "every", "Weekly"),
          is_("The schedule is on", "Open Change settings and switch on Run on a schedule.", "sched", True)],
         ["Choose Photo Album and press Save.", "Choose Task Manager, the Photo Album row, then End task.",
          "Choose Startup apps and disable Game Launcher and Music Player.",
          "Choose Storage, then Temporary files. Tick Temporary files and Thumbnails, then Remove files.",
          "Choose Storage, then Storage Sense, and switch it on.", "Choose Optimise Drives. Analyse and optimise Photos (D:).",
          "Choose Windows (C:) and press Optimise.", "Choose Change settings, switch on the schedule and choose Weekly."],
         "Work down the list, one tool at a time.", project=True),
    learn("What you know now", "<p>You can find what slows a PC, shorten its startup, free space safely and care for its drives. You also know "
          "where to look when it stays slow. To learn more about Windows, try the <a href=\"../windows-course/index.html\">Windows 11 "
          "course</a>.</p>",
          remember=["Find the real cause first.", "Save before you close or end anything.", "Delete only what you have checked.",
                    "Back up when a drive warns you."]),
)

L = [slow, startup, clean, defrag, still, final]

if __name__ == "__main__":
    write(4, L)
