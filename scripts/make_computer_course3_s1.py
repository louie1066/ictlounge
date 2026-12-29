"""Computer Essentials Advanced, Section 1: System Tools. See computer_course3_lib.py. Event Viewer, Services, Disk Management,
UEFI settings and the registry. Every task is on a pretend PC (the "tool" activity, js/pc-lab-tool.js, and the sorting board)."""
from computer_course3_lib import *

# The pictures of this section (drawn by computer_diagrams3_s1.py): file name in images/computer-course-3/ -> what it shows.
PICTURES = {
    "event-log-times.svg": "A list of logged events with the one at the time of the fault picked out.",
    "scam-caller.svg": "A caller on the phone talking about errors, and a hang up sign.",
    "quiet-helpers.svg": "Services working behind the screen of a PC.",
    "shrink-then-new.svg": "A disk bar before and after making room for a new volume.",
    "power-firmware-windows.svg": "Power button, then firmware, then Windows.",
    "registry-tree.svg": "The registry drawn as folders inside folders.",
    "section-1": "Section picture, 480x340.",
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


def typed(var, text):
    return ("type", {"var": var, "text": text})


def board(boxes, cards):
    """A sorting board. boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]}


def puts(cards):
    return [("put", {"card": c, "box": b}) for c, b in cards]


def sorted_(fail="Place the cards that are left. A wrong box tells you why."):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


# ---------------------------------------------------------------- the parts that the project uses again
def system_log(rows, notes, extra=None):
    """The System page of Event Viewer: a table, the words of the picked event, and Clear Log (which is refused)."""
    body = [{"table": ["Level", "Date and Time", "Event"], "pick": "ev",
             "rows": [{"id": i, "cells": [level, when, short], "icon": {"Error": "warn", "Warning": "warn"}.get(level, "file")}
                      for i, level, when, short in rows]}]
    body += [{"note": words, "when": {"ev": i}} for i, words in notes]
    body += [{"button": "clear", "label": "Clear Log"}]
    return {"title": "System", "nav": "System", "body": body + (extra or [])}


CLEAR = [{"no": "Do not clear a log. It holds the records that you need to find the fault."}]

SERVICE_COLS = ["Name", "Status", "Startup Type"]


def services_page(nav=None):
    page = {"title": "Services (Local)", "body": [
        {"table": SERVICE_COLS, "pick": "svc", "rows": [
            {"id": "bfe", "cells": ["Base Filtering Engine", "Running", "Automatic"], "icon": "shield"},
            {"id": "spool", "cells": ["Print Spooler", "{spool}", "Automatic"], "icon": "printer"},
            {"id": "snap", "cells": ["Volume Shadow Copy", "Stopped", "Manual"], "icon": "clock"},
            {"id": "audio", "cells": ["Windows Audio", "Running", "Automatic"], "icon": "gear"}]},
        {"button": "start", "label": "Start", "primary": True},
        {"button": "stop", "label": "Stop"},
        {"button": "props", "label": "Properties"}]}
    if nav:
        page["nav"] = nav
    return page


SERVICE_BUTTONS = {
    "start": [{"if": {"svc": ""}, "no": "Choose a service in the list first."},
              {"if": {"svc": "spool", "spool": "Running"}, "no": "Print Spooler is already running."},
              {"if": {"svc": "spool"}, "busy": "Starting...", "set": {"spool": "Running"}, "say": "Print Spooler is running."},
              {"if": {"svc": "snap"}, "no": "That one is Manual. Windows starts it when it is needed, so leave it."},
              {"no": "That service is already running."}],
    "stop": [{"if": {"svc": "bfe"}, "no": "The firewall relies on this service. Stopping it would badly weaken the PC."},
             {"no": "Printing is the problem. Stopping a service will not fix it."}],
    "props": [{"if": {"svc": ""}, "no": "Choose a service in the list first."}, {"go": "general"}]}

# The General tab of a service's Properties. Nothing needs changing here, so every change is refused.
GENERAL = {"title": "Properties: General", "body": [
    {"choice": "Startup type", "var": "stype", "options": [["a", "Automatic"], ["m", "Manual"], ["d", "Disabled"]],
     "cases": [{"if": {"to": "d"}, "no": "Do not disable it. It could not run, and other services may depend on it."},
               {"no": "The Startup type is not the problem. Leave it as it was."}]},
    {"link": "Back to services", "go": "main"}]}


def disk_page(nav=None):
    page = {"title": "Disk Management", "body": [
        {"disk": "Disk 0", "sub": "238 GB", "pick": "part", "parts": [
            {"id": "efi", "label": "EFI", "sub": "100 MB", "grow": 1, "tone": "grey"},
            {"id": "c", "label": "(C:)", "sub": "237 GB NTFS", "grow": 5}]},
        {"disk": "Disk 1", "sub": "931 GB", "pick": "part", "parts": [
            {"id": "d", "label": "Photos (D:)", "sub": "{dsize} GB NTFS", "grow": 5},
            {"id": "free", "label": "Unallocated", "sub": "100 GB", "grow": 2, "tone": "black", "when": {"space": True}},
            {"id": "new", "label": "({letter}:)", "sub": "100 GB NTFS", "grow": 2, "tone": "green", "when": {"made": True}}]},
        {"button": "shrink", "label": "Shrink Volume"},
        {"button": "newvol", "label": "New Simple Volume"},
        {"button": "format", "label": "Format"}]}
    if nav:
        page["nav"] = nav
    return page


DISK_PAGES = {
    "shrink": {"title": "Shrink D:", "body": [
        {"p": "Free space on D: 700 GB."},
        {"choice": "Amount to shrink", "var": "amount", "options": [["10", "10 GB"], ["100", "100 GB"], ["700", "700 GB"]]},
        {"button": "doshrink", "label": "Shrink", "primary": True}]},
    "wizard": {"title": "New Simple Volume Wizard", "body": [
        {"p": "Volume size: 100 GB"},
        {"choice": "Drive letter", "var": "letter", "options": [["C", "C"], ["D", "D"], ["E", "E"]],
         "cases": [{"if": {"to": "C"}, "no": "C is already the Windows drive."}, {"if": {"to": "D"}, "no": "D is already Photos."}, {}]},
        {"choice": "Format Partition", "var": "fs", "options": [["ntfs", "Format with NTFS"], ["none", "Do not format"]]},
        {"button": "finish", "label": "Finish", "primary": True}]}}

DISK_BUTTONS = {
    "shrink": [{"if": {"part": ""}, "no": "Choose a volume in the picture of the disks first."},
               {"if": {"part": "c"}, "no": "Wrong disk. The new space should come from Disk 1, not the Windows drive."},
               {"if": {"part": "d", "made": True}, "no": "The new volume is there already."},
               {"if": {"part": "d", "space": True}, "no": "You have the space already. Choose Unallocated."},
               {"if": {"part": "d"}, "go": "shrink"},
               {"no": "Choose the volume that has room to give: Photos (D:)."}],
    "doshrink": [{"if": {"amount": "100"}, "busy": "Shrinking...", "set": {"space": True, "dsize": 831, "part": ""}, "go": "disks",
                  "say": "100 GB is now unallocated at the end of Disk 1."},
                 {"if": {"amount": ""}, "no": "Choose an amount first."},
                 {"no": "Tess asked for 100 GB. Choose that amount."}],
    "newvol": [{"if": {"part": "free"}, "go": "wizard"},
               {"no": "A new volume needs unallocated space. Choose the Unallocated block."}],
    "format": [{"if": {"part": ""}, "no": "Choose a volume first."},
               {"if": {"part": "d"}, "no": "Stop. Formatting D: would destroy every photo on it."},
               {"if": {"part": "c"}, "no": "Windows will not format the drive it runs from."},
               {"if": {"part": "efi"}, "no": "The PC needs that small partition to start. Leave it."},
               {"no": "Nothing needs formatting here. The wizard does that for a new volume."}],
    "finish": [{"if": {"letter": ""}, "no": "Choose a drive letter first."},
               {"if": {"fs": "ntfs"}, "busy": "Formatting...", "set": {"made": True, "space": False, "part": ""}, "go": "disks",
                "say": "The new volume is ready."},
               {"no": "A volume with no format cannot hold files yet. Choose Format with NTFS."}]}

DISK_VARS = {"part": "", "dsize": 931, "space": False, "made": False, "amount": "", "letter": "", "fs": ""}


def disk_checks(letter_fail="In the wizard, choose a free drive letter, then press Finish."):
    return [is_("Photos (D:) has given up 100 GB", "Choose Photos (D:), press Shrink Volume and shrink by 100 GB.", "dsize", 831),
            is_("A new formatted volume is there", letter_fail, "made", True)]


DISK_DO = [pick("part", "d"), press("shrink"), choose("amount", "100"), press("doshrink"), pick("part", "free"), press("newvol"),
           choose("letter", "E"), choose("fs", "ntfs"), press("finish")]
DISK_SAY = ["Choose Photos (D:).", "Press Shrink Volume.", "Choose 100 GB.", "Press Shrink.", "Choose Unallocated.",
            "Press New Simple Volume.", "Choose letter E.", "Choose Format with NTFS.", "Press Finish."]


def reg_page(nav=None):
    page = {"title": "Registry Editor", "body": [
        {"table": ["Key"], "pick": "key", "rows": [
            {"id": "hkcu", "cells": ["HKEY_CURRENT_USER"], "icon": "folder"},
            {"id": "soft", "cells": ["Software"], "icon": "folder", "indent": 1},
            {"id": "clock", "cells": ["GardenClock"], "icon": "folder", "indent": 2},
            {"id": "prac", "cells": ["PracticeKey"], "icon": "folder", "indent": 2, "when": {"there": True}},
            {"id": "hklm", "cells": ["HKEY_LOCAL_MACHINE"], "icon": "folder"},
            {"id": "system", "cells": ["SYSTEM"], "icon": "folder", "indent": 1}]},
        {"button": "newkey", "label": "New Key", "primary": True},
        {"button": "export", "label": "Export"},
        {"button": "delete", "label": "Delete"},
        {"button": "import", "label": "Import"}]}
    if nav:
        page["nav"] = nav
    return page


def reg_pages(nav=None):
    return {
        "protect": {"title": "System Protection", "body": [
            {"switch": "Turn on system protection", "var": "protect"},
            {"input": "Description of the restore point", "var": "desc", "save": "Create",
             "cases": [{"if": {"protect": False}, "no": "Turn on system protection first."},
                       {"set": {"point": True}, "say": "Restore point created."}]}]},
        "name": {"title": "New Key", "body": [
            {"input": "Name of the new key", "var": "keyname",
             "cases": [{"if": {"to": {"in": ["PracticeKey", "practicekey", "Practicekey", "Practice Key", "practice key"]}},
                        "set": {"there": True, "key": "prac"}, "go": "reg", "say": "PracticeKey is made."},
                       {"no": "For this task, call it PracticeKey."}]}]},
        "export": {"title": "Export Registry File", "body": [
            {"p": "Saving the selected key: PracticeKey"},
            {"input": "File name", "var": "fname",
             "cases": [{"set": {"saved": True}, "go": "reg", "say": "{fname}.reg is saved."}]}]},
        "import": {"title": "Import Registry File", "body": [
            {"table": ["File name"], "pick": "file", "rows": [
                {"id": "mine", "cells": ["{fname}.reg"], "icon": "file", "when": {"saved": True}},
                {"id": "web", "cells": ["speed-up-fix.reg (from a web page)"], "icon": "globe"}]},
            {"button": "open", "label": "Open", "primary": True},
            {"link": "Cancel", "go": "reg"}]}}


REG_BUTTONS = {
    "newkey": [{"if": {"point": False}, "no": "Make a restore point first. Open System Protection in the side list."},
               {"if": {"key": {"in": ["hklm", "system"]}}, "no": "That part affects the whole computer. Choose Software under HKEY_CURRENT_USER."},
               {"if": {"there": True}, "no": "PracticeKey is there already."},
               {"if": {"key": "soft"}, "go": "name"},
               {"no": "Choose Software first, so the new key goes inside it."}],
    "export": [{"if": {"key": "prac", "there": True}, "go": "export"},
               {"if": {"key": ""}, "no": "Choose a key first."},
               {"no": "That would save much more than you need. Choose PracticeKey."}],
    "delete": [{"if": {"key": "prac", "there": True, "saved": False}, "no": "Export it first, so that you can bring it back."},
               {"if": {"key": "prac", "there": True}, "set": {"there": False, "key": ""}, "say": "PracticeKey is deleted."},
               {"if": {"key": ""}, "no": "Choose a key first."},
               {"no": "Stop. Windows or an app may need that key. Only delete your own PracticeKey."}],
    "import": [{"go": "import", "set": {"file": ""}}],
    "open": [{"if": {"file": "mine"}, "set": {"there": True}, "go": "reg", "say": "The key is back."},
             {"if": {"file": "web"}, "no": "Never import a .reg file from a stranger. It can change any setting it likes."},
             {"no": "Choose a file first."}]}

REG_VARS = {"key": "", "there": False, "protect": False, "desc": "", "point": False, "keyname": "", "fname": "", "saved": False, "file": ""}

# ---------------------------------------------------------------- 1. Event Viewer
EV_ROWS = [("a", "Information", "08:02", "Windows started"), ("b", "Warning", "08:03", "A network name was slow"),
           ("c", "Error", "10:15", "A service stopped"), ("d", "Error", "11:40", "An update check failed")]
EV_NOTES = [("a", "Windows started as normal."), ("b", "A network name took a long time to answer. It worked later."),
            ("c", "The Print Spooler service stopped unexpectedly."), ("d", "An update check failed. It was tried again later.")]

events = lesson("event-viewer", "Event Viewer", "Read the Windows logs, find the event at the time of a fault and spot a scam.",
    learn("A diary inside Windows", "<p>Welcome to the Advanced course, where you meet the tools that repair shops use. All your practice "
          "is on a pretend PC on this page, so your own computer is safe.</p>"
          "<p><strong>Event Viewer</strong> shows the <strong>logs</strong> of Windows. A log is a list of things that happened, with the "
          "time of each one. Windows and apps write in it all day.</p><!--term-->",
          terms=[term("Log", "A list of things that happened, with their times.")]),
    learn("Where to look", "<p>Search for <strong>Event Viewer</strong> from Start. Open <strong>Windows Logs</strong>. The "
          "<strong>System</strong> log holds events from Windows and its services. <strong>Application</strong> holds events from apps.</p>"
          "<p>Each entry is marked <strong>Information</strong>, <strong>Warning</strong> or <strong>Error</strong>. Reading changes "
          "nothing, so you can look safely. Do not clear a log.</p>",
          image=pic("event-log-times.svg", "A list of logged events, with the event at 10:15 picked out as the time of the fault.")),
    learn("Time is your clue", "<p>A healthy PC often has many warnings and errors. A long red list does not mean that it is broken.</p>"
          "<p>First ask: <strong>when</strong> did the fault happen? Then look for events at that time. An error from last week probably has "
          "nothing to do with a problem you had ten minutes ago.</p>"),
    task("Your turn: why did printing stop?", "<p>Ivan tried to print at <strong>10:15</strong> and nothing came out. Choose "
         "<strong>System</strong>, then the event at that time, and read its words. Choose <strong>Note for Tess</strong> and pick what "
         "stopped.</p>",
         tool("Event Viewer", {
             "main": {"title": "Windows Logs", "nav": "Windows Logs", "body": [{"p": "Choose a log in the side list."}]},
             "system": system_log(EV_ROWS, EV_NOTES),
             "apps": {"title": "Application", "nav": "Application", "body": [
                 {"table": ["Level", "Date and Time", "Event"], "rows": [
                     {"id": "x", "cells": ["Error", "09:05", "A game closed"], "icon": "warn"},
                     {"id": "y", "cells": ["Information", "09:30", "A backup finished"], "icon": "file"}]}]},
             "note": {"title": "Note for Tess", "nav": "Note for Tess", "body": [
                 {"choice": "What stopped at 10:15?", "var": "cause",
                  "options": [["game", "A game"], ["spool", "Print Spooler"], ["update", "Update check"]],
                  "cases": [{"if": {"to": "spool"}, "set": {}, "say": "Noted."},
                            {"no": "That did not happen at 10:15. Read the System log event for that time."}]}]}},
             {"ev": "", "cause": ""}, icon="file", buttons={"clear": CLEAR}),
         [go("system"), pick("ev", "c"), go("note"), choose("cause", "spool")],
         [is_("The event at 10:15 is selected", "In System, choose the row with the time 10:15.", "ev", "c"),
          is_("The note names what stopped", "Open Note for Tess and choose what the 10:15 event names.", "cause", "spool")],
         ["Choose System.", "Choose the 10:15 event.", "Choose Note for Tess.", "Choose Print Spooler."],
         "Match the time first, then read the words."),
    learn("The scam call", warn("Hang up on anyone who phones out of the blue about errors on your PC. Never let them control it.")
          + "<p>Some criminals ask people to open Event Viewer, point at the errors and say the PC is in danger. Then they ask for money, "
          "passwords or remote control.</p><!--term-->"
          "<p>A real Microsoft error or warning message never contains a phone number. You can report a scam at "
          "<strong>microsoft.com/reportascam</strong>.</p>",
          terms=[term("Scam", "A trick to take your money, details or control.")],
          image=pic("scam-caller.svg", "A stranger on the phone saying your PC has errors, with a sign that says hang up.")),
    task("Your turn: real or scam?", "<p>Sort each clue. Click, or tap, a card, then the box where it belongs.</p>",
         board([("ok", "Normal"), ("scam", "Scam sign")], [
             ("a", "One old warning in a PC that works well", "ok", "Healthy PCs often have warnings."),
             ("b", "A caller says your errors prove a virus", "scam", "Errors in a log do not prove that. Hang up."),
             ("c", "A pop-up error with a phone number", "scam", "Real Microsoft error messages have no phone number."),
             ("d", "An error from last week, now all works", "ok", "It caused no lasting trouble."),
             ("e", "A stranger asks to control your PC", "scam", "Never give remote access to an unexpected caller.")]),
         puts([("a", "ok"), ("b", "scam"), ("c", "scam"), ("d", "ok"), ("e", "scam")]),
         sorted_(),
         ["Put the old warning card in Normal.", "Put the caller card in Scam sign.", "Put the phone number card in Scam sign.",
          "Put the last week card in Normal.", "Put the control card in Scam sign."],
         "Ask who started the contact, and what they want."),
    quiz("Ivan's screen froze at 3:20. Which events should you read first?",
         ["The ones logged at about 3:20", "The very oldest ones in the whole log", "Every error from the last twelve months",
          "Only the entries marked Information"],
         "The time of the fault leads you to the events that may explain it."),
    learn("What you know now", "<p>You can open the Windows logs, match an event to a fault and see through a common trick.</p>",
          remember=["Windows Logs, then System.", "Match the time of the fault.", "Errors are often harmless.",
                    "Hang up on callers who talk about errors."]),
)

# ---------------------------------------------------------------- 2. Services
services = lesson("services", "Services", "See the programs that work in the background, and start one that has stopped.",
    learn("Helpers you never see", "<p>A <strong>service</strong> is a program that works in the background, with no window. One looks after "
          "sound. Another, the <strong>Print Spooler</strong>, takes your print jobs and passes them to the printer.</p><!--term-->"
          "<p>If a service stops, the job it does may stop too.</p>",
          terms=[term("Service", "A program that works in the background, with no window of its own.")],
          image=pic("quiet-helpers.svg", "A PC screen, with services for sound, printing and the firewall working behind it.")),
    learn("The Services list", "<p>Press <strong>Windows</strong> and <strong>R</strong>, type <code>services.msc</code> and press "
          "<strong>Enter</strong>. You see each service, whether it is running, and its <strong>Startup type</strong>.</p>"
          "<p>To change the Startup type, open a service's <strong>Properties</strong> and look on the <strong>General</strong> tab. Write "
          "down the old setting first, so you can put it back.</p>"),
    learn("Startup types", "<p>The Startup type says when a service should begin.</p><!--term-->"
          + table(["Startup type", "Meaning"], ["Automatic", "Starts when the PC starts"],
                  ["Automatic (Delayed Start)", "Starts by itself, a little later"], ["Manual", "Starts when it is needed"],
                  ["Disabled", "Switched off"])
          + "<p>So a stopped Manual service is often fine. It is waiting to be called.</p>",
          terms=[term("Startup type", "The setting that says when a service starts.")]),
    learn("Look, do not switch off", warn("Never disable a service that you do not know. Parts of Windows may stop working.")
          + "<p>Some services <strong>depend</strong> on others: one cannot start if another is off. For example, the firewall needs the "
          "<strong>Base Filtering Engine</strong>. Turning that off badly weakens the PC.</p>"
          "<p>Lists on the web that tell you to disable many services to gain speed are a risk.</p>"),
    task("Your turn: wake the printer helper", "<p>Ivan still cannot print. Event Viewer showed that the Print Spooler stopped. Choose "
         "<strong>Print Spooler</strong> and press <strong>Start</strong>. Leave the other services as they are.</p>",
         tool("Services", {"main": services_page(), "general": GENERAL}, {"svc": "", "spool": "Stopped", "stype": ""}, icon="gear", buttons=SERVICE_BUTTONS),
         [pick("svc", "spool"), press("start")],
         [is_("Print Spooler is running", "Select the Print Spooler row, then press Start.", "spool", "Running")],
         ["Choose Print Spooler.", "Press Start."],
         "Look for the service that has to do with printing."),
    fill("Finish the sentences.",
         ["A [[service]] works in the background.", "A [[Manual]] service starts when it is needed.",
          "Printing needs the Print [[Spooler]]."],
         ["window", "Disabled", "Scanner"],
         "Services do quiet jobs, and each has a Startup type."),
    quiz("A service is stopped and its Startup type is Manual. What does that usually mean?",
         ["It is waiting until Windows or an app needs it", "It is broken and Windows must be installed again",
          "It is a virus that you should delete at once", "It will never be able to run on this PC"],
         "Manual services start on demand, so being stopped is often normal."),
    learn("What you know now", "<p>You can read the Services list and start a service that should be running.</p>",
          remember=["Run services.msc to see services.", "Manual means on demand.", "Never disable what you do not know."]),
)

# ---------------------------------------------------------------- 3. Disk Management
disks = lesson("disk-management", "Disk Management", "Make room on a disk, create a new volume and avoid the two big traps.",
    learn("Disks and volumes", "<p><strong>Disk Management</strong> draws each disk as a bar, split into blocks. A <strong>volume</strong> is "
          "a block that Windows can use to store files, often with a letter such as C:. Space in no volume is "
          "<strong>unallocated</strong>.</p><!--term-->"
          "<p>To open it, right-click <strong>Start</strong> and choose <strong>Disk Management</strong>. You need an administrator "
          "account.</p>",
          terms=[term("Volume", "A part of a disk that Windows can store files on."),]),
    learn("Shrink to make room", warn("Back up your files before you change a disk. If the PC is not yours, work with an adult.")
          + "<p><strong>Shrink Volume</strong> makes a volume smaller and leaves unallocated space after it. Right-click the volume to find "
          "it. It works on volumes that use <strong>NTFS</strong>, the usual Windows format.</p>"
          "<p>Some files cannot be moved, so you may get less space than you hoped.</p>",
          image=pic("shrink-then-new.svg", "A disk bar with one large volume, then the same disk with a smaller volume and a new one.")),
    learn("A new volume", "<p>Right-click the unallocated space and choose <strong>New Simple Volume</strong>. A <strong>wizard</strong>, "
          "a set of simple screens, asks for the size, a <strong>drive letter</strong> and how to format it. Then press "
          "<strong>Finish</strong>.</p><!--term-->"
          "<p>Pick a letter that no other drive is using.</p>",
          terms=[term("Drive letter", "The letter Windows uses to name a volume, such as E:.")]),
    learn("The two traps", warn("Format destroys the files on a volume. Check the disk number, the name and the size before you click.")
          + "<p><strong>Format</strong> prepares a volume to be used, and empties it. A quick format is not a secure erase, but do not count "
          "on getting files back.</p><!--term-->"
          "<p>The other trap is the <strong>wrong disk</strong>. Two disks can look alike, so read before you act.</p>",
          terms=[term("Format", "To prepare a volume for files, which removes what was there.")]),
    task("Your turn: a place for seed records", "<p>Tess wants a new 100 GB volume on <strong>Disk 1</strong>. The photos on D: are backed up "
         "and must stay. Choose <strong>Photos (D:)</strong>, press <strong>Shrink Volume</strong>, choose <strong>100 GB</strong> and press "
         "<strong>Shrink</strong>. Choose <strong>Unallocated</strong>, press <strong>New Simple Volume</strong>, choose <strong>E</strong> "
         "and <strong>Format with NTFS</strong>, then <strong>Finish</strong>.</p>",
         tool("Disk Management", {"disks": disk_page(), **DISK_PAGES}, dict(DISK_VARS), icon="drive", buttons=DISK_BUTTONS),
         DISK_DO, disk_checks(), DISK_SAY,
         "The space has to come from Disk 1."),
    learn("Making one bigger", "<p><strong>Extend Volume</strong> makes a volume larger. It only works if the unallocated space is on the "
          "same disk, <strong>straight after</strong> the volume. If not, the choice is greyed out.</p>"
          "<p>So a small partition sitting between C: and the free space can stop you extending C:. Do not delete it to get round this. The "
          "PC may need it.</p>"),
    quiz("You want to add 50 GB to D:. When can Extend Volume do it?",
         ["The unallocated space is right after D: on that disk", "The unallocated space is on any other disk in the PC",
          "The unallocated space sits before the D: volume", "The D: volume has been formatted again first"],
         "Extend needs free space directly after the volume, on the same disk."),
    learn("What you know now", "<p>You can read a disk's layout, shrink a volume and make a new one.</p>",
          remember=["Back up before changing a disk.", "Shrink first, then New Simple Volume.", "Format empties a volume.",
                    "Check the disk before you click."]),
)

# ---------------------------------------------------------------- 4. UEFI settings
FIRM_PAGES = {
    "main": {"title": "Boot Sequence", "nav": "Boot", "body": [
        {"choice": "First in the boot order", "var": "boot",
         "options": [["net", "Network"], ["usb", "USB drive"], ["win", "Windows Boot Manager"]]},
        {"choice": "Boot mode", "var": "mode", "options": [["uefi", "UEFI"], ["legacy", "Legacy"]],
         "cases": [{"if": {"to": "legacy"}, "no": "Do not switch this. The Windows on this PC may stop starting."}, {}]}]},
    "security": {"title": "Security", "nav": "Security", "body": [
        {"switch": "Secure Boot", "var": "secure"},
        {"switch": "Intel PTT (TPM)", "var": "tpm"}]},
    "exit": {"title": "Exit", "nav": "Exit", "body": [
        {"button": "save", "label": "Save and exit", "primary": True},
        {"button": "discard", "label": "Exit without saving"}]},
    "done": {"title": "Restarting", "body": [
        {"facts": [["First to boot", "{bootword}"], ["Secure Boot", "{secword}"], ["TPM", "{tpmword}"]]},
        {"link": "Go back into the settings", "go": "main"}]}}

FIRM_BUTTONS = {
    "save": [{"if": {"boot": "win", "secure": True, "tpm": True},
              "set": {"s_boot": "win", "s_secure": True, "s_tpm": True, "bootword": "Windows Boot Manager", "secword": "On", "tpmword": "On"},
              "go": "done", "say": "Saved. The PC starts Windows."},
             {"no": "Not ready to save. Check the first boot item, Secure Boot and the TPM."}],
    "discard": [{"copy": {"boot": "s_boot", "secure": "s_secure", "tpm": "s_tpm"}, "go": "done", "say": "Nothing was changed."}]}

FIRM_VARS = {"boot": "net", "mode": "uefi", "secure": False, "tpm": False, "s_boot": "net", "s_secure": False, "s_tpm": False,
             "bootword": "Network", "secword": "Off", "tpmword": "Off"}

uefi = lesson("uefi-settings", "UEFI Settings", "Look at the settings that work before Windows starts: boot order, Secure Boot and TPM.",
    learn("Before Windows", "<p>When you press the power button, a small program on the main circuit board runs first. It is the "
          "<strong>firmware</strong>, called <strong>UEFI</strong>, and often still called BIOS. It checks the hardware, then starts "
          "Windows.</p><!--term-->"
          "<p>Its settings are stored on the board, not in your files.</p>",
          terms=[term("Firmware", "Software built into a device, which runs before Windows.")],
          image=pic("power-firmware-windows.svg", "Three steps in order: the power button, then the UEFI firmware, then Windows.")),
    learn("Getting in", "<p>Save your work. In Windows, open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>. "
          "Next to <strong>Advanced startup</strong>, choose <strong>Restart now</strong>. Then choose <strong>Troubleshoot</strong>, "
          "<strong>Advanced options</strong>, <strong>UEFI Firmware Settings</strong> and <strong>Restart</strong>.</p>"
          "<p>Many PCs also accept a key at power on. On Dell PCs it is <strong>F2</strong>. Other makes differ.</p>"),
    learn("Protect yourself first", warn("If your drive is encrypted, find the 48-digit recovery key and back up your files before you change "
                                         "anything here. A change can lock you out.")
          + "<p><strong>Encrypted</strong> means scrambled, so that others cannot read it. The <strong>recovery key</strong> is a spare way "
          "back in. It may be saved in your Microsoft account. If the PC uses <strong>BitLocker</strong>, a Windows tool that encrypts drives, suspend it first.</p><!--term-->",
          terms=[term("Recovery key", "A long number that unlocks an encrypted drive.")]),
    learn("Three settings to know", "<p>The <strong>boot order</strong> is the list of places the PC tries to start from, in turn.</p>"
          "<p><strong>Secure Boot</strong> helps to stop untrusted software from running at start-up. A <strong>TPM</strong> is a security "
          "chip, or a part of the processor, that guards keys. It may be listed as Intel PTT or AMD fTPM.</p><!--term-->"
          "<p>Names and menus differ between makers.</p>",
          terms=[term("Boot order", "The order of places a PC tries to start from.")]),
    task("Your turn: set Ivan's PC straight", "<p>Ivan's PC tries the network first, and two safety settings are off. His files are backed up. "
         "Choose <strong>Windows Boot Manager</strong>. Choose <strong>Security</strong>, and switch on <strong>Secure Boot</strong> and "
         "<strong>Intel PTT (TPM)</strong>. Choose <strong>Exit</strong>, then <strong>Save and exit</strong>.</p>",
         tool("UEFI Firmware Settings", FIRM_PAGES, dict(FIRM_VARS), icon="chip", buttons=FIRM_BUTTONS, look="firmware"),
         [choose("boot", "win"), go("security"), on("secure"), on("tpm"), go("exit"), press("save")],
         [is_("Windows starts first, and it is saved", "Choose Windows Boot Manager, then press Save and exit.", "s_boot", "win"),
          is_("Secure Boot is saved as On", "Switch Secure Boot on, then press Save and exit.", "s_secure", True),
          is_("The TPM is saved as On", "Switch Intel PTT (TPM) on, then press Save and exit.", "s_tpm", True)],
         ["Choose Windows Boot Manager.", "Choose Security.", "Switch on Secure Boot.", "Switch on Intel PTT (TPM).", "Choose Exit.",
          "Press Save and exit."],
         "Changes count only after you save them."),
    quiz("What should you have ready before changing firmware settings on an encrypted PC?",
         ["The recovery key and a backup of your files", "A new keyboard and a spare mouse for the PC",
          "A list of every app that is on the Start menu", "The printer switched on and loaded with paper"],
         "A change can make the PC ask for the recovery key, and a backup protects your files."),
    learn("What you know now", "<p>You know how to reach the firmware and what its main settings do.</p>",
          remember=["UEFI runs before Windows.", "Find the recovery key first.", "Leave Secure Boot and TPM on.",
                    "Save and exit to keep changes."]),
)

# ---------------------------------------------------------------- 5. The registry
registry = lesson("the-registry", "Something Went Wrong? The Registry", "Learn what the registry is, save a copy of a key and bring it back.",
    learn("A giant settings store", "<p>The <strong>registry</strong> is a store of settings that Windows and apps rely on. It is shaped like "
          "folders inside folders. The folders are called <strong>keys</strong>, and keys hold <strong>values</strong>, which are the "
          "settings.</p><!--term--><p><strong>HKEY_CURRENT_USER</strong> holds your own settings. <strong>HKEY_LOCAL_MACHINE</strong> "
          "holds settings for the whole computer.</p>",
          terms=[term("Key", "A folder in the registry.")],
          image=pic("registry-tree.svg", "Registry keys drawn as folders inside folders, with a value inside one of them.")),
    learn("Make a way back", warn("A wrong change can stop apps or Windows from working. Back up first, and do not edit a PC that is not yours "
                                  "without an adult.")
          + "<p>Before an edit, make a <strong>restore point</strong>. Search for <strong>Create a restore point</strong>, choose "
          "<strong>Configure</strong> on the <strong>System Protection</strong> tab to check that protection is on, then <strong>Create</strong>. It does not copy your personal files.</p>"),
    learn("Export and Import", "<p>To open the editor, type <code>regedit.exe</code> in Start and press <strong>Enter</strong>. Select a key, "
          "then choose <strong>File</strong>, <strong>Export</strong>. This saves a <strong>.reg file</strong>, a copy of the key.</p><!--term-->"
          "<p><strong>File</strong>, <strong>Import</strong> puts it back. Import does not remove things that were added after the copy.</p>",
          terms=[term(".reg file", "A file holding registry keys and values, ready to import.")]),
    task("Your turn: delete and rescue", "<p>Open <strong>System Protection</strong>, switch it on, type a description and press "
         "<strong>Create</strong>. In <strong>Registry Editor</strong>, choose <strong>Software</strong>, press <strong>New Key</strong> and "
         "name it <strong>PracticeKey</strong> and press <strong>Save</strong>. Press <strong>Export</strong>, type a file name and press "
         "<strong>Save</strong>. Press <strong>Delete</strong>, then "
         "<strong>Import</strong>, choose your file and press <strong>Open</strong>.</p>",
         tool("Practice PC", {"reg": reg_page("Registry Editor"), **reg_pages(),
                              "protect": {**reg_pages()["protect"], "nav": "System Protection"}},
              dict(REG_VARS), icon="tools", buttons=REG_BUTTONS),
         [go("protect"), on("protect"), typed("desc", "Before registry practice"), go("reg"), pick("key", "soft"), press("newkey"),
          typed("keyname", "PracticeKey"), press("export"), typed("fname", "practice"), press("delete"), press("import"),
          pick("file", "mine"), press("open")],
         [is_("A restore point is made", "In System Protection, switch protection on, type a description and press Create.", "point", True),
          is_("You exported the practice key", "Select PracticeKey, press Export and give a file name.", "saved", True),
          check("did", "You deleted the practice key", "Select PracticeKey and press Delete.", act="press", args={"id": "delete"}),
          is_("PracticeKey is back", "Press Import, choose your file and press Open.", "there", True)],
         ["Choose System Protection.", "Switch on Turn on system protection.", "Type a description and press Create.",
          "Choose Registry Editor, then Software.", "Press New Key.", "Type PracticeKey and save.", "Press Export.",
          "Type a file name and save.", "Press Delete.", "Press Import.", "Choose your file.", "Press Open."],
         "The new key stays selected after you make it."),
    learn("If something goes wrong", "<p>Work in this order. Each step undoes more than the one before.</p>"
          + wrong("You added something by mistake: delete only what you added.",
                  "You changed or deleted a key: import the copy you exported.",
                  "Windows still misbehaves: use System Restore to go back to your restore point.")
          + "<p>Never import a .reg file from a stranger or a web page you do not trust.</p>"),
    quiz("You exported a key, then added a new value to it. What does Import of the old file do with the new value?",
         ["It leaves it there, so you delete it by hand", "It removes it, so the key matches the old copy",
          "It moves it into HKEY_LOCAL_MACHINE for safety", "It turns it into a restore point for later"],
         "Import adds and replaces what is in the file. It does not take away extra things."),
    learn("What you know now", "<p>You know what the registry holds, and how to keep a way back before any change.</p>",
          remember=["Make a restore point first.", "Export a key before you change it.", "Import does not remove extras.",
                    "Edit only what you understand."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
PROJECT_ROWS = [("a", "Information", "08:00", "Windows started"), ("b", "Warning", "08:01", "A network name was slow"),
                ("c", "Error", "09:30", "A service stopped"), ("d", "Error", "12:00", "An update check failed")]
PROJECT_NOTES = EV_NOTES

PROJECT_PAGES = {
    "system": system_log(PROJECT_ROWS, PROJECT_NOTES),
    "services": services_page("Services"),
    "general": {"title": GENERAL["title"], "body": GENERAL["body"][:1] + [{"link": "Back to services", "go": "services"}]},
    "disks": disk_page("Disk Management"), **DISK_PAGES,
    "reg": reg_page("Registry Editor"), **reg_pages(),
    "firm": {"title": "UEFI: Security", "nav": "UEFI (after restart)", "body": [
        {"note": "The PC has restarted into the firmware. Secure Boot is {secword}."},
        {"switch": "Secure Boot", "var": "secure"},
        {"button": "fsave", "label": "Save and exit", "primary": True}]},
}
# The project starts with a restore point made and PracticeKey already there, so the job is to export it.
PROJECT_VARS = {"ev": "", "svc": "", "spool": "Stopped", "stype": "", **DISK_VARS, **REG_VARS, "there": True, "point": True, "protect": True,
                "secure": False, "secword": "Off", "s_secure": False}

final = lesson("computer-3-section-1-quiz-and-project", "Section 1 Quiz and Project", "Test what you know, then sort out Tess's morning.",
    quiz("Where in Event Viewer do you find events from Windows services?",
         ["Windows Logs, then System", "Windows Logs, then Forwarded Events", "The Services list, then Manual",
          "Disk Management, then Disk 0"],
         "The System log holds events from Windows and its services."),
    quiz("A caller says the errors in your Event Viewer mean you must pay today. What do you do?",
         ["Hang up and give no access to your PC", "Read the errors aloud so they can check", "Pay a small amount to see if it helps",
          "Install the remote tool that they suggest"],
         "An unexpected call like this is a known scam."),
    quiz("Which action destroys the files on a volume?",
         ["Format, chosen on that volume", "Shrink Volume on an NTFS volume", "Opening Disk Management to look",
          "Extend Volume into free space"],
         "Format prepares a volume again and removes what was on it."),
    quiz("What does Secure Boot help to do?",
         ["Stop untrusted software running at start-up", "Make the battery of a laptop last far longer",
          "Copy your files to a second drive each night", "Choose the order of icons on the desktop"],
         "Secure Boot checks what is allowed to start."),
    quiz("What should you do before you change a registry key?",
         ["Export the key and have a restore point", "Delete the key and then restart the PC", "Download a .reg file made by a stranger",
          "Clear the System log in Event Viewer"],
         "A copy and a restore point give you two ways back."),
    task("Project: Tess's busy morning", "<p>Printing failed at <strong>09:30</strong>. Use the side list.</p>"
         + steps("<strong>System</strong>: select that event.",
                 "<strong>Services</strong>: start what stopped.",
                 "<strong>Disk Management</strong>: shrink D: by 100 GB. Make volume E: in NTFS. Photos are backed up.",
                 "<strong>Registry Editor</strong>: export PracticeKey.",
                 "<strong>UEFI</strong>: switch on Secure Boot, then save."),
         tool("Practice PC", PROJECT_PAGES, PROJECT_VARS, icon="tools",
              buttons={"clear": CLEAR, **SERVICE_BUTTONS, **DISK_BUTTONS, **REG_BUTTONS,
                       "fsave": [{"if": {"secure": True}, "set": {"s_secure": True, "secword": "On"}, "say": "Saved."},
                                 {"no": "Switch Secure Boot on first."}]}),
         [pick("ev", "c"), go("services"), pick("svc", "spool"), press("start"), go("disks")] + DISK_DO
         + [go("reg"), pick("key", "prac"), press("export"), typed("fname", "practice"), go("firm"), on("secure"), press("fsave")],
         [is_("The 09:30 event is selected", "In System, choose the row with the time 09:30.", "ev", "c"),
          is_("Print Spooler is running", "In Services, select Print Spooler and press Start.", "spool", "Running")]
         + disk_checks()
         + [is_("PracticeKey is exported", "In Registry Editor, select PracticeKey, press Export and give a file name.", "saved", True),
            is_("Secure Boot is saved as On", "In UEFI, switch Secure Boot on and press Save and exit.", "s_secure", True)],
         ["Choose the 09:30 event.", "Choose Services, Print Spooler, Start.", "Choose Disk Management."] + DISK_SAY
         + ["Choose Registry Editor, PracticeKey, Export.", "Type a file name and save.", "Choose UEFI (after restart).",
            "Switch on Secure Boot.", "Press Save and exit."],
         "Take one job at a time, and read each note before you press.", project=True),
    learn("What you know now", "<p>You can use five system tools with care. To practise commands next, the "
          "<a href=\"../cmd-course/index.html\">Command Prompt Basic course</a> helps.</p>",
          remember=["Look before you change.", "Back up first.", "Only change what you understand."]),
)

L = [events, services, disks, uefi, registry, final]

if __name__ == "__main__":
    write(1, L)
