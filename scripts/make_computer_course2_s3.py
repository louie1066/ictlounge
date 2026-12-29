"""Computer Essentials Intermediate, Section 3: File Care. See computer_course2_lib.py."""
from computer_course2_lib import *


def tool(title, icon, variables, pages, buttons=None, want=None, **more):
    """A step's "win" for the tool activity."""
    w = {"lab": "tool", "title": title, "icon": icon, "vars": variables, "pages": pages, **more}
    if buttons is not None:
        w["buttons"] = buttons
    if want is not None:
        w["want"] = want
    return w


def press(button, label, primary=False, when=None):
    part = {"button": button, "label": label, "primary": primary}
    if when is not None:
        part["when"] = when
    return part


# ---------------------------------------------------------------- 1. Names that sort themselves
CLUB = "Documents/Club papers"
NEW_NAMES = [("notes", "2026-10-02 Meeting notes"), ("new stuff", "2026-10-09 Stall plan"), ("list FINAL", "2026-09-28 Seed list")]
NAME_TABLE = table(["Old name", "What it is", "Date written"], ["notes", "Meeting notes", "2 October 2026"],
                   ["new stuff", "Stall plan", "9 October 2026"], ["list FINAL", "Seed list", "28 September 2026"])

names = lesson("names-that-sort", "Names That Sort Themselves", "Name files with the date first, so that the list puts itself in order.",
    learn("A name is a label", "<p>Tess's garden folder holds files called <em>notes</em>, <em>new stuff</em> and <em>list FINAL</em>. A month later, "
          "nobody knows which is which. A good name says what is inside before you open it.</p>"
          "<p>Try a date, then a few words: <strong>2026-10-09 Stall plan</strong>. The words also help when you type in the "
          "<strong>search box</strong> of File Explorer.</p>"),
    learn("Put the year first", "<p>Write the date as year, month, day, with two figures for the month and the day. The 9th of October 2026 "
          "becomes <code>2026-10-09</code>.</p><!--term-->"
          "<p>A list sorted by name compares names from left to right. With the year first, then the month, then the day, name order is also "
          "date order. A name starting <code>09-10-2026</code> would be sorted by the day instead.</p>",
          terms=[term("Sort", "To put things into order, such as A to Z or oldest to newest.", "2026-09-28 comes before 2026-10-02")],
          image=pic("names-sort.svg", "A muddled list of file names beside a tidy list where the dates put the files in order.")),
    learn("Signs you cannot use", "<p>Windows will not accept these signs in a name:</p><p><code>&lt; &gt; : \" / \\ | ? *</code></p>"
          "<p>That is why the date uses hyphens and not slashes. Do not end a name with a space or a full stop. Capital letters do not make a "
          "new name: <em>Plan</em> and <em>plan</em> count as the same one. Keep names and folder paths short, because some apps cannot "
          "cope with very long ones.</p>"),
    quiz("Which file name will sort by date and is allowed in Windows?",
         ["2026-03-05 Watering rota", "05/03/2026 Watering rota", "Watering rota: March 2026", "5th of March Watering rota"],
         "The year comes first and there are no banned signs. Slashes and colons are not allowed."),
    task("Your turn: rename the club papers", "<p>The practice PC shows the folder <strong>Club papers</strong>. Click, or tap, a file, then choose "
         "<strong>Rename</strong>. Type the date (year, month, day), a space and what the file is, then press Enter.</p>" + NAME_TABLE,
         {"files": {f"{CLUB}/notes.txt": "Meeting notes\nWater butts and the open day.\n", f"{CLUB}/new stuff.txt": "Stall plan\nCakes, seeds and tea.\n",
                    f"{CLUB}/list FINAL.txt": "Seed list\nBeans, peas and carrots.\n"},
          "open": [["explorer", {"path": CLUB}]]},
         [("rename", {"path": f"{CLUB}/{old}.txt", "to": new}) for old, new in NEW_NAMES],
         [check("file", f"{old} now has a dated name", f"Rename {old} to {new}. Check the date and spelling.", path=f"{CLUB}/{new}.txt")
          for old, new in NEW_NAMES],
         [f"Select {old}, choose Rename and type {new}." for old, new in NEW_NAMES],
         "Year, month, day. Use hyphens between them."),
    fill("Finish Tess's naming rules.",
         ["Write the [[year]] first, then the month, then the day.", "Use [[hyphens]] in a date, because slashes are not allowed.",
          "Say what is [[inside]] after the date."],
         ["price", "colons", "weather"],
         "Year first keeps the order right. Words after the date tell you what the file is."),
    learn("What you know now", "<p>You can give files names that make sense later and line up by date. Start with new files, then rename old "
          "ones when you use them.</p>",
          remember=["Put the date first, as year-month-day.", "Add a few words that say what is inside.", "Some signs are not allowed in names."]),
)

# ---------------------------------------------------------------- 2. Find duplicates
DUP = {"sel": "", "looked_pics": False, "looked_down": False, "shows": "Choose a file, then Open.", "gone": False}
ROWS = [
    {"id": "pics", "icon": "picture", "cells": ["Beans.jpg", "10/10/2026", "2,400 KB", "Pictures, Garden"]},
    {"id": "down", "icon": "picture", "cells": ["Beans (1).jpg", "10/10/2026", "2,400 KB", "Downloads"], "when": {"gone": False}},
    {"id": "old", "icon": "picture", "cells": ["Beans.jpg", "14/06/2025", "1,100 KB", "Pictures, Last year"]},
]
DUP_TOOL = tool("File Explorer: search for Beans", "folder", DUP,
    {"main": {"title": "Search results for Beans", "body": [
        {"table": ["Name", "Date modified", "Size", "Folder"], "rows": ROWS, "pick": "sel"},
        press("open", "Open"), press("delete", "Delete", True), press("shift", "Shift+Delete"),
        {"facts": [["Picture shows", "{shows}"]]},
        {"note": "The copy of Beans (1).jpg is in the Recycle Bin. You can still restore it.", "when": {"gone": True}},
    ]}},
    {"open": [
        {"if": {"sel": "pics"}, "set": {"looked_pics": True, "shows": "Tall bean plants on canes, with red flowers"}},
        {"if": {"sel": "down"}, "set": {"looked_down": True, "shows": "Tall bean plants on canes, with red flowers"}},
        {"if": {"sel": "old"}, "set": {"shows": "A tray of tiny seedlings"}},
        {"no": "Click a file in the list first."}],
     "delete": [
        {"if": {"sel": ""}, "no": "Click a file in the list first."},
        {"if": {"sel": "old"}, "no": "Same name, but another date and size. It is a different photo, so keep it."},
        {"if": {"sel": "pics"}, "no": "Keep this one. It is filed in the Garden folder. Look for the spare copy."},
        {"if": {"looked_down": False}, "no": "Open this file first and check what it shows."},
        {"if": {"looked_pics": False}, "no": "Open the other file of the same size too, and compare the two."},
        {"set": {"gone": True, "sel": "", "shows": "Choose a file, then Open."}, "say": "Sent to the Recycle Bin."}],
     "shift": [{"no": "Shift+Delete skips the Recycle Bin. You might not get the file back."}]},
    want={"gone": True})

dupes = lesson("find-duplicates", "Find Duplicates", "Compare files with care, keep one and send the spare to the Recycle Bin.",
    learn("What a duplicate is", "<p>A <strong>duplicate</strong> is a second copy of a file that you do not need. Copies often appear when a "
          "file is downloaded twice, copied instead of moved, saved again from an email or brought in from a phone a second time.</p><!--term-->"
          "<p>A spare copy wastes space. Worse, you may change one copy and later open the other. A backup copy is different: it is "
          "kept somewhere else on purpose.</p>",
          terms=[term("Duplicate", "An extra copy of the same file that you do not need.")]),
    learn("Same name is not proof", "<p>Two files can share a name and hold different things. Two files with different names can be exactly the "
          "same. So look closer. In File Explorer, use <strong>View</strong>, <strong>Details</strong>, then sort by <strong>Name</strong> or "
          "<strong>Size</strong>.</p><p>Compare the size, the date modified and the folder. Then open both files and look. Matching numbers "
          "are a clue. Your own eyes finish the check.</p>",
          image=pic("same-name.svg", "Two photos both called Beans that show different things, with different sizes.")),
    learn("Keep one, bin the spare", warn("Delete only copies that you have opened and compared. Do not use Shift+Delete for tidying.")
          + "<p>Keep the copy in the folder where you would look for it. Send the other to the <strong>Recycle Bin</strong> and leave it there "
          "for a while.</p><p>Take care with OneDrive folders. Deleting a file there also removes it from the cloud and from your other "
          "devices.</p>"),
    task("Your turn: which Beans can go?", "<p>Tess searched for <strong>Beans</strong> and found three files. Click, or tap, a file in the list "
         "and choose <strong>Open</strong> to see it. Compare them, then select the spare copy and choose <strong>Delete</strong>.</p>",
         DUP_TOOL,
         [("pick", {"var": "sel", "to": "pics"}), ("press", {"id": "open"}), ("pick", {"var": "sel", "to": "down"}), ("press", {"id": "open"}),
          ("press", {"id": "delete"})],
         [check("is", "The spare copy is in the Recycle Bin", "Open the two files of the same size, then delete the one in Downloads.", what="v.gone", is_=True)],
         ["Click Beans.jpg in Pictures, Garden, then choose Open.", "Click Beans (1).jpg, then choose Open.", "With Beans (1).jpg selected, choose Delete."],
         "Look for two files with the same size and date."),
    quiz("Two files are both called Plan.docx. One is 20 KB and one is 85 KB. What should you do?",
         ["Open both and compare them before deciding", "Delete the smaller one, as it must be older", "Delete the larger one, as it wastes space",
          "Treat them as copies because the names match"],
         "A shared name proves nothing. Different sizes suggest that the contents differ."),
    quiz("A photo in a OneDrive folder is deleted on Tess's PC. What else happens?",
         ["It is removed from the cloud and other devices", "It stays safe on every device except this PC", "It moves to a USB drive that keeps a spare",
          "It is locked so that nobody else can open it"],
         "OneDrive keeps your devices matching, so a delete travels too."),
    learn("What you know now", "<p>You can track down spare copies without throwing away the wrong file.</p>",
          remember=["A matching name is not proof.", "Compare size, date and folder, then open both.", "Delete to the Recycle Bin and wait before emptying it."]),
)

# ---------------------------------------------------------------- 3. What is eating my space?
SPACE = {"used": 231, "talk": False, "openday": False, "setup": False, "temp": False, "down": False,
         "talk_gone": False, "setup_gone": False, "temp_gone": False}


def tick(var, label, sub, gone=None):
    part = {"switch": label, "var": var, "sub": sub}
    if gone:
        part["when"] = {gone: False}
    return part


SPACE_TOOL = tool("Settings", "gear", SPACE,
    {"main": {"title": "System > Storage", "nav": "Storage", "body": [
        {"meter": "Used space", "var": "used", "max": 238, "unit": "GB"},
        {"facts": [["Videos", "Largest folder"], ["Goal", "206 GB used, or less"]]},
        {"link": "Cleanup recommendations", "go": "clean"}]},
     "clean": {"title": "Cleanup recommendations", "body": [
        {"link": "Large or unused files", "go": "large"}, {"link": "Temporary files", "go": "temp"}, {"link": "Back to Storage", "go": "main"}]},
     "large": {"title": "Large or unused files", "body": [
        {"p": "Tick only what Tess can afford to lose."},
        tick("talk", "Garden talk.mp4, 18 GB", "A checked copy is on the club's USB drive", "talk_gone"),
        tick("openday", "Open day film.mp4, 12 GB", "The only copy"),
        tick("setup", "Camera app setup.exe, 4 GB", "Already installed. Can be downloaded again", "setup_gone"),
        press("large", "Clean up", True), {"link": "Back to Cleanup recommendations", "go": "clean"}]},
     "temp": {"title": "Temporary files", "body": [
        tick("temp", "Temporary files, 3 GB", "Left over from apps and Windows", "temp_gone"),
        tick("down", "Downloads, 9 GB", "Forms and photos that Tess has not sorted"),
        press("temp", "Clean up", True), {"link": "Back to Cleanup recommendations", "go": "clean"}]}},
    {"large": [
        {"if": {"openday": True}, "no": "The Open day film is the only copy. Untick it."},
        {"if": {"talk": True, "setup": True}, "set": {"talk_gone": True, "setup_gone": True, "talk": False, "setup": False}, "add": {"used": -22}, "say": "22 GB removed."},
        {"if": {"talk": True}, "set": {"talk_gone": True, "talk": False}, "add": {"used": -18}, "say": "18 GB removed."},
        {"if": {"setup": True}, "set": {"setup_gone": True, "setup": False}, "add": {"used": -4}, "say": "4 GB removed."},
        {"no": "Tick at least one file first."}],
     "temp": [
        {"if": {"down": True}, "no": "Downloads holds things Tess has not checked. Untick it."},
        {"if": {"temp": True}, "set": {"temp_gone": True, "temp": False}, "add": {"used": -3}, "say": "3 GB removed."},
        {"no": "Tick Temporary files first."}]},
    want={"used": {"max": 206}})

space = lesson("what-is-eating-my-space", "What Is Eating My Space?", "Find the big things on a drive and decide what may safely go.",
    learn("Look before you clean", "<p>To see how much room is left, open File Explorer and choose <strong>This PC</strong>. To see what takes "
          "it, choose Start, <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>. Then open "
          "<strong>Cleanup recommendations</strong>.</p><p>It can suggest temporary files, large or unused files, files already synced to "
          "the cloud and apps you do not use. Videos, Pictures, Music and Downloads are often the largest folders.</p>",
          image=pic("storage-bar.svg", "A nearly full drive shown as one bar split into videos, pictures, apps and other files, with a little free space.")),
    learn("Three questions", "<p>Ask these about each big file. Do I still need it? Is there another copy that I have checked? Could I get it "
          "again?</p><p>An installer you have already used can usually be downloaded again. A family video with no other copy cannot be "
          "made again. A big file is not a bad file.</p>"),
    learn("Online-only files", "<p>OneDrive can keep a file in the cloud and show only its name on the PC. This is an <strong>online-only</strong> "
          "file. It usually has a blue cloud beside it, takes no space on the drive and needs the internet to open.</p><!--term-->"
          "<p>Right click a file and choose <strong>Free up space</strong> to make it online-only. Choose <strong>Always keep on this "
          "device</strong> for files you need without the internet.</p>",
          terms=[term("Online-only", "A file kept in the cloud, with only its name and icon on the PC.")]),
    learn("Squash what you keep", "<p>A <strong>ZIP file</strong> packs files into one, often smaller, file. In File Explorer, right click a "
          "folder and choose <strong>Compress to ZIP file</strong>. Photos and videos hardly shrink, but text files can shrink a lot.</p><!--term-->"
          "<p>The first folder stays where it was. So zipping saves space only if you later remove it, after opening the ZIP to check.</p>",
          terms=[term("ZIP file", "One file that holds other files, packed to take less room.")]),
    task("Your turn: make room on Tess's PC", warn("Cleaning up removes files. Check what each tick means before you choose Clean up.")
         + "<p>Get the used space down to 206 GB or less. Click, or tap, <strong>Cleanup recommendations</strong>, then "
         "<strong>Large or unused files</strong>. Switch on what may go and choose <strong>Clean up</strong>. Look at "
         "<strong>Temporary files</strong> too.</p>",
         SPACE_TOOL,
         [("go", {"page": "clean"}), ("go", {"page": "large"}), ("turn", {"var": "talk", "on": True}), ("turn", {"var": "setup", "on": True}),
          ("press", {"id": "large"}), ("go", {"page": "clean"}), ("go", {"page": "temp"}), ("turn", {"var": "temp", "on": True}), ("press", {"id": "temp"})],
         [check("is", "Used space is 206 GB or less", "Clean up the files that have another copy or can be fetched again.", what="v.used", max=206)],
         ["Choose Cleanup recommendations.", "Choose Large or unused files.", "Switch on Garden talk.mp4 and Camera app setup.exe.", "Choose Clean up.",
          "Choose Back to Cleanup recommendations, then Temporary files.", "Switch on Temporary files only, then choose Clean up."],
         "Leave anything with only one copy, and anything not yet checked."),
    learn("The bin and Storage Sense", warn("Emptying the Recycle Bin cannot be undone in the usual way. Look inside first.")
          + "<p>Deleted files that wait in the bin still use space until it is emptied.</p><p><strong>Storage Sense</strong>, under Storage, "
          "can remove temporary files by itself and can be set to delete old items in the bin. Read its settings before you switch it on. "
          "It works only on drive C:.</p>"),
    quiz("Which large file is the safest to delete?",
         ["An installer for an app that is already set up", "The only copy of a film from last open day", "A folder of forms nobody has looked at",
          "A video that someone else asked Tess to keep"],
         "The installer can be downloaded again. The others may be lost for good."),
    learn("What you know now", "<p>You can find what fills a drive and choose with care.</p>",
          remember=["Cleanup recommendations shows likely things to remove.", "Check for another copy before deleting.",
                    "Online-only files need the internet."]),
)

# ---------------------------------------------------------------- 4. The 3-2-1 backup
FH = {"drive": "None", "on": False, "usb": True, "last": "Never", "copy": False, "opened": False}
FH_TOOL = tool("File History", "undo", FH,
    {"main": {"title": "Back up your files with File History", "body": [
        {"facts": [["Drive", "{drive}"], ["Last backup", "{last}"]]},
        {"warn": "The USB drive is unplugged.", "when": {"usb": False}},
        press("select", "Select drive"), press("on", "Turn on", when={"on": False}), press("run", "Run now", True, {"on": True}),
        press("previous", "Restore previous versions"),
        press("eject", "Eject and unplug", when={"usb": True}), press("plug", "Plug in the USB drive", when={"usb": False})]},
     "drives": {"title": "Select drive", "body": [
        press("cdrive", "Local Disk (C:), this PC's own drive"), press("edrive", "USB Drive (E:)", when={"usb": True}),
        {"link": "Back", "go": "main"}]},
     "prev": {"title": "Previous Versions of Documents", "body": [
        {"facts": [["File", "Plant list.docx"], ["Saved copy from", "{last}"]]},
        press("over", "Restore"), press("restoreto", "Restore to...", True),
        press("openit", "Open the restored copy", when={"copy": True}), {"note": "The copy opens and lists tomatoes, beans and sunflowers.", "when": {"opened": True}},
        {"link": "Back to File History", "go": "main"}]}},
    {"select": [{"go": "drives"}],
     "cdrive": [{"no": "A backup on the same drive is lost if that drive fails."}],
     "edrive": [{"set": {"drive": "USB Drive (E:)"}, "go": "main"}],
     "on": [{"if": {"drive": "None"}, "no": "Choose a drive first with Select drive."}, {"if": {"usb": False}, "no": "Plug in the USB drive first."},
            {"set": {"on": True}, "say": "File History is on."}],
     "run": [{"if": {"usb": False}, "no": "Plug in the USB drive first."}, {"set": {"last": "Today, 10:15"}, "busy": "Saving copies of your files...", "say": "Backup finished."}],
     "previous": [{"if": {"last": "Never"}, "no": "There are no earlier versions yet. Run a backup first."},
                  {"if": {"usb": False}, "no": "The backup is on the USB drive. Plug it in first."}, {"go": "prev"}],
     "over": [{"no": "Restore would replace the file you have now, and that cannot be undone. Use Restore to..."}],
     "restoreto": [{"set": {"copy": True}, "say": "A copy was saved in a new folder, Restore test."}],
     "openit": [{"set": {"opened": True}}],
     "eject": [{"if": {"last": "Never"}, "no": "Nothing is on the drive yet. Back up first."},
               {"set": {"usb": False}, "say": "You can now keep the drive somewhere else."}],
     "plug": [{"set": {"usb": True}}]},
    want={"last": {"not": "Never"}, "opened": True, "usb": False})

backup = lesson("the-3-2-1-backup", "The 3-2-1 Backup", "Keep three copies, check the date and prove that a file comes back.",
    learn("Three, two, one", "<p>You met backups in the beginner course. A strong plan is called <strong>3-2-1</strong>. Keep "
          "<strong>3</strong> copies: the one you work on and two more. Use <strong>2</strong> kinds of storage, such as the PC's drive and "
          "a USB drive. Keep <strong>1</strong> copy somewhere else.</p><!--term-->"
          "<p>Then one broken part, one theft or one fire is unlikely to take everything.</p>",
          terms=[term("3-2-1 backup", "Three copies, on two kinds of storage, with one kept elsewhere.")],
          image=pic("three-two-one.svg", "Three copies of a folder on a PC, on a USB drive and in another building.")),
    learn("Sync is not backup", "<p>Folders in OneDrive <strong>sync</strong>, so they match on each device. That is handy, but a mistake syncs "
          "too. Delete or spoil a file in one place and the change reaches the others.</p><p>A cloud recycle bin can rescue it, but only "
          "for a limited time. <strong>Windows Backup</strong> is also cloud based and does not copy the whole PC. Keep one copy that "
          "syncing cannot touch.</p>"),
    learn("Keep one copy unplugged", "<p>A drive that stays plugged in can be harmed along with the PC, for example by a harmful program. Keep at "
          "least one backup <strong>offline</strong>, which means not connected.</p><!--term-->"
          "<p>After a backup, right click the drive, choose <strong>Eject</strong> and put it away. Plug it in again regularly. Online-only "
          "files may not be on the PC at all, so download the important ones before you copy.</p>",
          terms=[term("Offline", "Not connected to a PC or to the internet.")],
          image=pic("unplugged-drive.svg", "A USB drive unplugged from a PC and put away in a drawer.")),
    task("Your turn: does it pass 3-2-1?", "<p>Click, or tap, a plan, then tap the box where it belongs.</p>",
         {"lab": "match",
          "boxes": [{"id": "yes", "label": "Meets 3-2-1"}, {"id": "no", "label": "Not yet"}],
          "cards": [{"id": "good", "label": "PC, USB drive at home, copy in the cloud", "box": "yes", "why": "Three copies, different storage, and the cloud is elsewhere."},
                    {"id": "same", "label": "Two folders on the same PC", "box": "no", "why": "Both copies are lost if that drive fails."},
                    {"id": "one", "label": "PC and one USB drive left plugged in", "box": "no", "why": "Only two copies, and neither is elsewhere."},
                    {"id": "drives", "label": "PC, a drive at home, a drive at a friend's", "box": "yes", "why": "Three copies, and one is kept somewhere else."},
                    {"id": "room", "label": "PC and two USB sticks in one drawer", "box": "no", "why": "Nothing is kept anywhere else."}]},
         [("put", {"card": c, "box": b}) for c, b in [("good", "yes"), ("same", "no"), ("one", "no"), ("drives", "yes"), ("room", "no")]],
         [check("is", "Every plan is in the right box", "Count the copies and ask where each one is kept.", what="done", is_=True)],
         ["Put the PC, USB drive and cloud plan in Meets 3-2-1.", "Put the two folders plan in Not yet.", "Put the plugged in USB plan in Not yet.",
          "Put the friend's drive plan in Meets 3-2-1.", "Put the one drawer plan in Not yet."],
         "Count 3, then 2, then 1."),
    learn("File History", "<p><strong>File History</strong> copies Documents, Pictures, Videos, Music and Desktop to an external drive or network "
          "place. Downloads is not on that list. In <strong>Control Panel</strong>, choose <strong>System and Security</strong>, then "
          "<strong>Save backup copies of your files with File History</strong>.</p><p>Check the last backup time there now and then. "
          "Backups can stop without a warning, for example when the drive is unplugged or something goes wrong in Windows.</p>"),
    task("Your turn: back up and prove it", warn("The Restore button replaces the file you have now. When testing, use Restore to...")
         + "<p>A USB drive is plugged in. Choose <strong>Select drive</strong> and pick the drive, then <strong>Turn on</strong> and "
         "<strong>Run now</strong>. Check the last backup. Choose <strong>Restore previous versions</strong>, then <strong>Restore to...</strong> "
         "and <strong>Open the restored copy</strong>. Go <strong>Back to File History</strong> and choose <strong>Eject and unplug</strong>.</p>",
         FH_TOOL,
         [("press", {"id": "select"}), ("press", {"id": "edrive"}), ("press", {"id": "on"}), ("press", {"id": "run"}), ("press", {"id": "previous"}),
          ("press", {"id": "restoreto"}), ("press", {"id": "openit"}), ("go", {"page": "main"}), ("press", {"id": "eject"})],
         [check("is", "A backup has been made", "Select the USB drive, turn File History on and choose Run now.", what="v.last", is_="Today, 10:15"),
          check("is", "A restored file has been opened", "Use Restore to..., then open the restored copy.", what="v.opened", is_=True),
          check("is", "The backup drive is unplugged", "Go back to File History and choose Eject and unplug.", what="v.usb", is_=False)],
         ["Choose Select drive.", "Choose USB Drive (E:).", "Choose Turn on, then Run now.", "Choose Restore previous versions.", "Choose Restore to...",
          "Choose Open the restored copy.", "Choose Back to File History.", "Choose Eject and unplug."],
         "Back up, test one file, then unplug."),
    quiz("Why should you restore one file now and then?",
         ["To find out whether the backup really works", "To make the backup drive hold more files", "To remove harmful programs from the drive",
          "To stop OneDrive from syncing your folders"],
         "A backup that cannot give a file back is no use. A test shows this early."),
    learn("What you know now", "<p>You can judge a backup plan, save copies with File History and test them.</p>",
          remember=["3 copies, 2 kinds of storage, 1 elsewhere.", "Sync alone is not a backup.", "Check the date, test a file, then unplug."]),
)

# ---------------------------------------------------------------- 5. Get a file back
LOOK = {"bin": False, "cloud": False, "prev": False, "back": False, "found": "Nothing checked yet."}
LOOK_TOOL = tool("Where is Watering plan.docx?", "file", LOOK,
    {"main": {"title": "Where will you look?", "body": [
        {"p": "Ivan cannot find the file. It was in Documents, and File History has been on for a month."},
        {"tiles": [{"button": "recover", "label": "Windows File Recovery", "icon": "tools"}, {"button": "prev", "label": "Previous Versions", "icon": "undo"},
                   {"button": "cloud", "label": "OneDrive recycle bin", "icon": "globe"}, {"button": "bin", "label": "Recycle Bin", "icon": "folder"}]},
        {"facts": [["Result", "{found}"]]},
        press("restoreto", "Restore to...", True, {"prev": True}), press("over", "Restore", when={"prev": True})]}},
    {"bin": [{"set": {"bin": True, "found": "Not in the Recycle Bin."}}],
     "cloud": [{"if": {"bin": False}, "no": "There is a quicker place to try first. Look on this PC."},
               {"set": {"cloud": True, "found": "Not in the OneDrive recycle bin."}}],
     "prev": [{"if": {"cloud": False}, "no": "Try the two recycle bins first. They are quicker to check."},
              {"set": {"prev": True, "found": "Found: a copy of Watering plan.docx from last week."}}],
     "recover": [{"if": {"prev": False}, "no": "Keep this for last. Try the quicker places first."},
                 {"no": "You have found a saved copy, so you do not need this."}],
     "restoreto": [{"set": {"back": True, "found": "Watering plan.docx is back, in the folder you chose."}}],
     "over": [{"no": "Restore can write over a file, and that cannot be undone. Use Restore to..."}]},
    want={"back": True})

OLD = {"ver": "", "back": False, "act": "", "cmd": ""}
VERSIONS = [{"id": "now", "cells": ["Today, 09:10", "Only the title"]},
            {"id": "mon", "cells": ["Monday, 16:00", "All the stalls, with times"]},
            {"id": "first", "cells": ["3 weeks ago", "First notes, no stalls yet"]}]
OLD_TOOL = tool("Recover files", "undo", OLD,
    {"main": {"title": "Version history: Open day plan.docx", "body": [
        {"p": "Tess saved over the plan this morning. Bring back the one that has the stalls."},
        {"table": ["Saved", "What is inside"], "rows": VERSIONS, "pick": "ver"},
        press("restore", "Restore", True)]},
     "stick": {"title": "Photos gone from USB stick E:", "body": [
        {"p": "Ivan's photos vanished from stick E:. They are in no recycle bin and no backup. The stick is exFAT."},
        {"choice": "What should Ivan do now?", "var": "act", "options": [["save", "Save the new photos to E:"], ["stop", "Stop writing to E:"]],
         "cases": [{"if": {"to": "save"}, "no": "New files can be written over the lost ones."}, {"say": "Good. Nothing new goes on the stick."}]},
        {"choice": "Which command?", "var": "cmd", "when": {"act": "stop"},
         "options": [["same", "winfr E: E: /extensive"], ["right", "winfr E: C: /extensive"], ["wrong", "winfr C: E: /extensive"]],
         "cases": [{"if": {"to": "same"}, "no": "The source and the destination must be different drives."},
                   {"if": {"to": "wrong"}, "no": "That searches C: and writes to the stick. The stick is the source."},
                   {"say": "Right: look on E:, save what is found on C:."}]}]}},
    {"restore": [{"if": {"ver": ""}, "no": "Choose a version first."}, {"if": {"ver": "now"}, "no": "That is the spoiled version you have now."},
                 {"if": {"ver": "first"}, "no": "That one is too old. It has no stalls."}, {"set": {"back": True}, "go": "stick", "say": "The Monday version is back."}]},
    want={"back": True, "cmd": "right"})

rescue = lesson("get-a-file-back", "Something Went Wrong? Get a File Back", "Look in the right places, in the right order, without making things worse.",
    learn("Stop and think", "<p>A missing file is often only moved or renamed, so search for it first. If it was deleted, look in this order:</p>"
          + steps("The Recycle Bin.", "The OneDrive recycle bin.", "Previous Versions.", "Windows File Recovery, as a last try.")
          + "<p>The quick places come first. Saving or installing things meanwhile can make the last one fail.</p>",
          image=pic("four-places.svg", "Four places to look for a lost file, numbered in order.")),
    learn("The two bins", "<p>On the PC, open the <strong>Recycle Bin</strong>, right click the file and choose <strong>Restore</strong>. "
          "Shift+Delete skips the bin, and files removed from USB or network drives often skip it too.</p>"
          "<p>For OneDrive files, go to onedrive.com, open <strong>Recycle bin</strong>, select the file and choose <strong>Restore</strong>. "
          "Personal accounts keep them for 30 days. Work and school accounts usually keep them for 93 days.</p>"),
    learn("Older versions", "<p>A file that was saved over is not in any bin. For a OneDrive file, right click it and choose "
          "<strong>Version history</strong>. A <strong>version</strong> is how the file was at an earlier time.</p><!--term-->"
          "<p>With File History, right click the folder, choose <strong>Restore previous versions</strong> and use the <strong>Previous "
          "Versions</strong> tab. Choose <strong>Restore to...</strong> to be safe. Without a backup, this list is usually empty.</p>",
          terms=[term("Version", "A file as it was saved at one moment in the past.")]),
    task("Your turn: find the lost plan", "<p>Click, or tap, the places in a sensible order. When a copy turns up, bring it back the safe way.</p>",
         LOOK_TOOL,
         [("press", {"id": "bin"}), ("press", {"id": "cloud"}), ("press", {"id": "prev"}), ("press", {"id": "restoreto"})],
         [check("is", "The plan has been brought back safely", "Check the places from quickest to slowest, then choose Restore to...", what="v.back", is_=True)],
         ["Choose Recycle Bin.", "Choose OneDrive recycle bin.", "Choose Previous Versions.", "Choose Restore to..."],
         "Start where checking is quickest."),
    learn("The last try", warn("Stop using the drive that lost the file. Anything new written there can destroy it. Work with an adult.")
          + "<p><strong>Windows File Recovery</strong> is a free app from the Microsoft Store. You type commands and it needs an administrator "
          "to agree. The <strong>source</strong> drive is searched, and finds go to a different <strong>destination</strong> drive.</p><!--term-->"
          "<p><code>winfr C: E: /regular</code> suits a recent delete on a usual Windows drive. <code>/extensive</code> suits older losses and "
          "most USB sticks. It may find nothing.</p>",
          terms=[term("Source and destination", "The drive you search, and the other drive where found files are saved.")],
          image=pic("new-over-old.svg", "A new file being written into the space where a deleted file still lies.")),
    task("Your turn: an old version and a lost stick", "<p>First, select the right version and choose <strong>Restore</strong>. Then help "
         "Ivan: answer <strong>What should Ivan do now?</strong> and choose a command.</p>",
         OLD_TOOL,
         [("pick", {"var": "ver", "to": "mon"}), ("press", {"id": "restore"}), ("choose", {"var": "act", "to": "stop"}), ("choose", {"var": "cmd", "to": "right"})],
         [check("is", "The plan with the stalls is back", "Choose the Monday version, then Restore.", what="v.back", is_=True),
          check("is", "The recovery saves to a different drive", "Stop writing to E:, then pick the command that reads E: and saves to C:.", what="v.cmd", is_="right")],
         ["Choose Monday, 16:00.", "Choose Restore.", "Choose Stop writing to E:.", "Choose winfr E: C: /extensive."],
         "In a winfr command, the source comes first."),
    quiz("Tess has deleted a file with Shift+Delete and has no backup or OneDrive copy. What is best now?",
         ["Stop using that drive and get help to recover it", "Save lots of new files to make the drive busy", "Empty the Recycle Bin and then look inside it",
          "Turn on File History to bring the old file back"],
         "New data can cover the lost file. File History cannot bring back what it never copied."),
    quiz("Why is Restore to... often safer than Restore in Previous Versions?",
         ["It saves the old copy without replacing your file", "It finds files that were never backed up at all", "It deletes every other version to save space",
          "It sends a spare copy to OneDrive for you to keep"],
         "Restore writes over the current file and cannot be undone. Restore to... lets you choose another place."),
    learn("What you know now", "<p>You can stay calm and search in a sensible order.</p>",
          remember=["Recycle Bin, OneDrive, Previous Versions, then recovery.", "Use Restore to... to keep the current file.",
                    "Stop using a drive that has lost a file."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
PAP = "Documents/Open day papers"
STALL = "Stall list\nTea\nCake\nSeeds\n"
final = lesson("computer-2-section-3-quiz-and-project", "Section 3 Quiz and Project", "Test what you know, then tidy and back up a folder.",
    quiz("Which name keeps files in date order?",
         ["2026-11-04 Committee notes", "04-11-2026 Committee notes", "November 4 Committee notes", "Committee notes 4 Nov 26"],
         "Year, then month, then day, at the start of the name."),
    quiz("What shows that two files are very likely the same?",
         ["Equal size and date, and they look alike when open", "They have one name but sit in different folders",
          "They have the same type of icon next to the name", "They were both downloaded from the same website"],
         "Compare the facts, then open both to be sure."),
    quiz("An online-only file in OneDrive is shown on Tess's PC. What is true?",
         ["It needs the internet before it can be opened", "It takes up the most room of any file there", "It is already safe on an unplugged drive",
          "It has been deleted and waits in a recycle bin"],
         "Only its name is on the PC. The contents are in the cloud."),
    quiz("Which plan follows 3-2-1?",
         ["PC, a USB drive and a copy kept in another house", "PC and two folders on that PC with new names", "PC and a USB drive that always stays plugged in",
          "PC, its Recycle Bin and a shortcut on the desktop"],
         "There are three copies, more than one kind of storage, and one is elsewhere."),
    quiz("Where do you look first for a file deleted a minute ago?",
         ["In the Recycle Bin on the PC", "In Windows File Recovery", "On a new USB drive", "In the Storage Sense settings"],
         "It is the quickest place, and restoring from it takes one step."),
    task("Project: tidy and save the open day papers", warn("Delete only the spare copy. Compare the name, date and size first.")
         + "<p>File Explorer shows Tess's folder <strong>Open day papers</strong>. Click, or tap, to do these jobs.</p>"
         + steps("Rename <strong>posters</strong> to <strong>2026-10-03 Poster ideas</strong>.",
                 "<strong>Stall list - Copy</strong> is an exact spare. Delete it. Keep the other two lists.",
                 "Go up to <strong>Documents</strong>. Compress the folder <strong>Open day papers</strong> to a ZIP file and keep its name.",
                 "Copy the ZIP file to the <strong>USB Drive</strong>, then choose the USB button on the taskbar and <strong>Eject USB stick</strong>."),
         {"files": {f"{PAP}/posters.txt": "Poster ideas\nSunflowers and a big date.\n",
                    f"{PAP}/Stall list.txt": {"t": STALL, "date": "2026-10-05 10:00"},
                    f"{PAP}/Stall list - Copy.txt": {"t": STALL, "date": "2026-10-05 10:00"},
                    f"{PAP}/Stall list old.txt": {"t": "Stall list from last year\nPlants only\n", "date": "2025-09-20 11:00"}},
          "state": {"dev": {"usb": True}}, "open": [["explorer", {"path": PAP}]]},
         [("rename", {"path": f"{PAP}/posters.txt", "to": "2026-10-03 Poster ideas"}), ("delete", {"path": f"{PAP}/Stall list - Copy.txt"}),
          ("go", {"path": "Documents"}), ("zip", {"paths": [PAP]}), ("copy", {"paths": ["Documents/Open day papers.zip"], "to": "USB"}), ("usb_eject", {})],
         [check("file", "The poster file has a dated name", "Rename posters to 2026-10-03 Poster ideas.", path=f"{PAP}/2026-10-03 Poster ideas.txt"),
          check("in_bin", "The spare copy is in the Recycle Bin", "Delete Stall list - Copy.", name="Stall list - Copy.txt"),
          check("file", "The other stall lists are still there", "Restore the list you still need from the Recycle Bin.", path=f"{PAP}/Stall list.txt", given=True),
          check("file", "Last year's list is still there", "It is not a duplicate. Restore it from the Recycle Bin.", path=f"{PAP}/Stall list old.txt", given=True),
          check("is", "The ZIP file is on the ejected USB drive", "Make the ZIP in Documents, copy it to the USB Drive, then choose Eject.",
                what="stick", is_={"USB/Open day papers.zip": {}})],
         ["Select posters, choose Rename and type 2026-10-03 Poster ideas.", "Select Stall list - Copy and choose Delete.", "Choose Up to go to Documents.",
          "Right click Open day papers, or press and hold it. Choose Compress to ZIP file, then press Enter.",
          "Right click the ZIP file, or press and hold it. Choose Copy to..., pick USB Drive (E:) and choose Copy here.",
          "Choose the USB button on the taskbar, then Eject USB stick."],
         "Name, tidy, pack, copy, eject."),
    learn("What you know now", "<p>You can look after files from the day you name them to the day one goes missing. To practise more, try the "
          "<a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
          remember=["Date first in file names.", "Compare before you delete.", "Keep 3 copies and test them.", "Stop and check the quick places first."]),
)

L = [names, dupes, space, backup, rescue, final]

if __name__ == "__main__":
    write(3, L)
