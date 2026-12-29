"""Computer Essentials Intermediate, Section 7: Beat Malware. See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section are drawn by computer_diagrams2_s7.py.


def check_v(label, var, value, fail):
    return check("is", label, fail, what="v." + var, is_=value)


def press(*ids):
    return [("press", {"id": i}) for i in ids]


def go(page):
    return ("go", {"page": page})


def tool(vars_, pages, buttons, want, **more):
    """A step's "win" for the tool activity: the Windows Security look unless more says otherwise."""
    return {"lab": "tool", "title": "Windows Security", "icon": "shield", **more, "vars": vars_, "pages": pages, "buttons": buttons, "want": want}


ARROW_BACK = {"link": "Back to Virus & threat protection", "go": "main"}

# ---------------------------------------------------------------- 1. How malware gets in
HUMAN_CHECK = {
    "lab": "spot", "kind": "page", "from": "Cheap Seeds Shop", "address": "cheap-seeds.example.net/check",
    "from_why": "Any page can give itself a friendly name.", "address_why": "An address alone does not settle it. Read what the page asks.",
    "lines": [
        {"id": "head", "text": "Checking that you are human", "clue": False, "look": "heading", "why": "Real sites do sometimes check this."},
        {"id": "keys", "text": "Step 1: hold the Windows key and press R.", "clue": True,
         "why": "This opens the Run box. A real check never asks you to leave the web page."},
        {"id": "paste", "text": "Step 2: press Ctrl and V to paste.", "clue": True,
         "why": "The page has secretly copied a command, and wants you to paste it."},
        {"id": "enter", "text": "Step 3: press Enter to finish.", "clue": True, "why": "Enter would run the command on your PC."},
        {"id": "help", "text": "Need help? Read our help page.", "clue": False, "why": "A help link is common on many sites."},
    ],
    "verdict": "scam",
    "after": "Close the tab. Do not press the keys. If you already ran it, disconnect the PC and follow the clean-up steps in this section.",
}

gets_in = lesson("how-malware-gets-in", "How Malware Gets In", "Know the tricks that carry harmful software onto a PC.",
    learn("A way in is needed", "<p>You met <strong>malware</strong>, or harmful software, in the Beginner course. Most of it needs help to get "
          "in. Someone opens a file, runs a program or follows an instruction. A <strong>trick</strong> that pushes you to do that is called "
          "<strong>social engineering</strong>.</p><!--term-->"
          "<p>Tess looks after the garden PCs. If you know the tricks, you can stop most trouble before it starts.</p>",
          terms=[term("Social engineering", "Tricking a person into doing something that helps an attacker.")]),
    learn("Files, links and updates", "<p>Be careful with attachments and links that you did not expect, even from people you know. Their account "
          "may have been taken over.</p>"
          "<p>A web page or email that says <q>your player is out of date</q> may offer a <strong>fake update</strong>. Get updates from "
          "Windows Update, the app itself or an official store. Keep them up to date, and let your browser block pop-ups.</p><!--term-->",
          terms=[term("Fake update", "Harmful software dressed up as an update that you are told to install.")]),
    learn("Cracked software, macros and USB sticks", "<p><strong>Cracked</strong> software is a paid program changed so that nobody pays. It, and "
          "its key generators, often carry malware.</p><!--term-->"
          "<p>A <strong>macro</strong> is a small set of steps stored in an Office file. Office often blocks macros in files from the internet, "
          "with a red <strong>SECURITY RISK</strong> banner. Do not unblock a file you did not expect.</p><!--term-->"
          "<p>Never plug in a USB stick that you found or do not know.</p>",
          terms=[term("Cracked software", "A paid program altered so that it can be used without paying."),
                 term("Macro", "A set of steps saved inside a document, which the app can run.")]),
    learn("The paste trap", warn("Never paste a command into Run, Terminal or PowerShell because a web page told you to.")
          + "<p>Some pages show a fake <q>I am human</q> box or a <q>fix this error</q> message. The page quietly copies a command, then asks "
          "you to paste it and press Enter. It can install software that steals your passwords. This trick is often called "
          "<strong>ClickFix</strong>.</p><!--term--><p>A real human check never asks you to run a command. Close the tab.</p>",
          terms=[term("ClickFix", "A trick that gets you to paste and run a harmful command yourself.")],
          image=pic("fake-human-check.svg", "A fake human check box that asks you to press Win and R, paste and press Enter, marked with a red cross.")),
    task("Your turn: a strange human check", "<p>Ivan visits a seed shop and sees this page. Click, or tap, each warning sign, then decide.</p>",
         HUMAN_CHECK,
         [("tap", {"id": "keys"}), ("tap", {"id": "paste"}), ("tap", {"id": "enter"}), ("verdict", {"is": "scam"})],
         [check("is", "You found the warning signs and decided", "Find all three signs, then choose This is a scam or This is fine.", what="done", is_=True)],
         ["Tap Step 1.", "Tap Step 2.", "Tap Step 3.", "Choose This is a scam."],
         "Which lines ask you to do something outside the web page?"),
    task("Your turn: safe or risky?", "<p>Tess hears these plans at the garden. Put each card in a box.</p>",
         {"lab": "match",
          "boxes": [{"id": "safe", "label": "Safe"}, {"id": "risky", "label": "Risky"}],
          "cards": [{"id": "winup", "label": "Update Windows from Settings", "box": "safe", "why": "This is the system's own updater."},
                    {"id": "pop", "label": "Install the update a pop-up offers", "box": "risky", "why": "A pop-up update may be fake."},
                    {"id": "crack", "label": "Get a free crack for a paid game", "box": "risky", "why": "Cracks often carry malware."},
                    {"id": "stick", "label": "Try a USB stick found in the car park", "box": "risky", "why": "Nobody knows what is on it."},
                    {"id": "store", "label": "Get an app from the official store", "box": "safe", "why": "The store is a place you can trust more."},
                    {"id": "run", "label": "Paste a fix from a web page into Run", "box": "risky", "why": "This runs whatever the page copied."}]},
         [("put", {"card": c, "box": b}) for c, b in [("winup", "safe"), ("pop", "risky"), ("crack", "risky"), ("stick", "risky"), ("store", "safe"), ("run", "risky")]],
         [check("is", "Every plan is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put Windows update in Safe.", "Put the pop-up update in Risky.", "Put the crack in Risky.", "Put the found USB stick in Risky.",
          "Put the official store in Safe.", "Put the pasted fix in Risky."],
         "Ask who made it and where it came from."),
    quiz("A web page says you must press Win+R, paste and press Enter to prove that you are human. What should you do?",
         ["Close the tab, because real checks never ask this", "Do it once, but only if the site looks tidy and new", "Paste it into Terminal instead of the Run box",
          "Press the keys, then run a scan when you have time"],
         "Running the pasted text would run a command chosen by the page."),
    fill("Complete the advice.",
         ["Get updates from the app or an official [[store]].", "Do not [[unblock]] an Office file you did not expect.", "A found USB [[stick]] stays out of the PC."],
         ["pop-up", "forward", "password"],
         "Trusted sources, no unblocking and no unknown drives."),
    learn("What you know now", "<p>You can spot the common ways in, including the paste trap.</p>",
          remember=["Do not run what you did not expect.", "Update only from trusted places.", "Never paste a command because a web page asks.",
                    "Unknown USB sticks stay unplugged."]),
)

# ---------------------------------------------------------------- 2. Scan your PC
def scan_main(extra=()):
    return {"title": "Virus & threat protection", "body": [
        {"h": "Current threats"}, *extra,
        {"button": "quick", "label": "Quick scan"},
        {"link": "Scan options", "go": "options"},
        {"link": "Protection history", "go": "history"},
        {"h": "Virus & threat protection updates"},
        {"link": "Protection updates", "go": "updates"},
    ]}


SCAN_OPTIONS = {"title": "Scan options", "body": [
    {"choice": "Choose a scan", "var": "kind", "options": [["quick", "Quick scan"], ["full", "Full scan"], ["custom", "Custom scan"],
                                                          ["offline", "Microsoft Defender Antivirus (offline scan)"]]},
    {"button": "now", "label": "Scan now", "primary": True}, ARROW_BACK]}

UPDATES_PAGE = {"title": "Protection updates", "body": [
    {"facts": [["Last update check", "{checked}"]]}, {"button": "update", "label": "Check for updates", "primary": True}, ARROW_BACK]}
UPDATE_CASES = [{"set": {"updated": True, "checked": "A moment ago"}, "say": "The protection is up to date.", "busy": "Checking..."}]
QUICK_CASES = [{"set": {"quick": True}, "say": "Quick scan finished. A full scan is more thorough.", "busy": "Scanning..."}]

SCAN1 = tool({"updated": False, "checked": "9 days ago", "kind": "", "quick": False, "full": False},
    {"main": scan_main(), "options": SCAN_OPTIONS, "updates": UPDATES_PAGE,
     "history": {"title": "Protection history", "body": [{"p": "No recent actions."}, ARROW_BACK]}},
    {"update": UPDATE_CASES, "quick": QUICK_CASES,
     "now": [{"if": {"kind": ""}, "no": "Choose a scan first."},
             {"if": {"updated": False}, "no": "Check for updates first, so the scan knows about newer threats."},
             {"if": {"kind": "full"}, "set": {"full": True}, "say": "Full scan finished. No current threats.", "busy": "Scanning..."},
             {"if": {"kind": "offline"}, "no": "Tess does not need the offline scan today. Choose Full scan."},
             {"no": "Tess wants a more thorough check. Choose Full scan."}]},
    {"full": True, "updated": True})

GAME_PAGES = {
    "main": {"title": "Virus & threat protection", "body": [
        {"h": "Current threats"},
        {"warn": "A threat was found in free-game.exe.", "when": {"status": "Active"}},
        {"note": "The game's read-me says: add an exclusion for the Games folder, or it will not play."},
        {"link": "Protection history", "go": "history"},
        {"link": "Manage settings", "go": "settings"}]},
    "history": {"title": "Protection history", "body": [
        {"table": ["Threat", "Status"], "pick": "sel", "rows": [{"id": "game", "cells": ["free-game.exe", "{status}"], "icon": "warn"}]},
        {"button": "quarantine", "label": "Quarantine", "when": {"sel": "game"}},
        {"button": "remove", "label": "Remove", "when": {"sel": "game"}},
        {"button": "allow", "label": "Allow on device", "when": {"sel": "game"}},
        ARROW_BACK]},
    "settings": {"title": "Virus & threat protection settings", "body": [
        {"p": "Exclusions are files and folders that are not checked."},
        {"link": "Add or remove exclusions", "go": "excl"}, ARROW_BACK]},
    "excl": {"title": "Exclusions", "body": [
        {"button": "exclude", "label": "Add an exclusion"}, {"p": "No exclusions."}, ARROW_BACK]},
}
GAME_BUTTONS = {
    "quarantine": [{"if": {"status": "Active"}, "set": {"status": "Quarantined"}, "say": "Locked away. Now choose Remove."},
                   {"no": "It is already dealt with."}],
    "remove": [{"if": {"status": "Removed"}, "no": "It has already been removed."}, {"set": {"status": "Removed"}, "say": "Removed."}],
    "allow": [{"no": "Do not allow it. That would let a harmful file run."}],
    "exclude": [{"no": "A trap. Defender would stop checking that folder, so the harm could hide there."}],
}
SCAN2 = tool({"status": "Active", "sel": ""}, GAME_PAGES, GAME_BUTTONS, {"status": "Removed"})

SCAN3 = tool({"saved": False, "kind": "", "done": False},
    {"main": {"title": "Virus & threat protection", "body": [
         {"note": "Ivan has a letter open and not saved. The same harmful file keeps coming back after a restart."},
         {"button": "save", "label": "Save the letter and close apps"},
         {"link": "Scan options", "go": "options"},
         {"link": "Protection history", "go": "history"}]},
     "options": SCAN_OPTIONS,
     "history": {"title": "Protection history", "body": [
         {"p": "No new items yet.", "when": {"done": False}},
         {"facts": [["free-game.exe", "Removed by the offline scan"]], "when": {"done": True}}, ARROW_BACK]}},
    {"save": [{"set": {"saved": True}, "say": "Saved and closed."}],
     "now": [{"if": {"kind": ""}, "no": "Choose a scan first."},
             {"if": {"kind": {"not": "offline"}}, "no": "This threat comes back. Choose the offline scan."},
             {"if": {"saved": False}, "no": "The PC will restart. Save the letter and close apps first."},
             {"set": {"done": True}, "say": "The PC restarted, scanned and restarted again.", "busy": "Restarting to scan..."}]},
    {"done": True, "saved": True})

scan = lesson("scan-your-pc", "Scan Your PC", "Update, scan and deal with what Windows Security finds.",
    learn("Where the scans are", "<p>Open <strong>Windows Security</strong>, then <strong>Virus &amp; threat protection</strong>. Under "
          "<strong>Current threats</strong> you will find <strong>Scan options</strong>. You can choose a quick scan, a full scan, a custom "
          "scan of chosen files or folders, or the offline scan.</p>"
          "<p>A scanner learns about new threats from <strong>definitions</strong>, a list that is updated often. Keep it up to date.</p><!--term-->",
          terms=[term("Definitions", "The list of known threats that the antivirus checks your files against.")],
          image=pic("three-scans.svg", "Three kinds of scan: a quick scan, a full scan and an offline scan that restarts the PC.")),
    task("Your turn: a full check for Tess", "<p>Choose <strong>Protection updates</strong>, then <strong>Check for updates</strong>. Go back with "
         "<strong>Back to Virus &amp; threat protection</strong>. Then choose <strong>Scan options</strong>, <strong>Full scan</strong> and "
         "<strong>Scan now</strong>.</p>",
         SCAN1,
         [go("updates"), ("press", {"id": "update"}), go("main"), go("options"), ("choose", {"var": "kind", "to": "full"}), ("press", {"id": "now"})],
         [check_v("The protection was updated", "updated", True, "Open Protection updates and choose Check for updates."),
          check_v("A full scan has finished", "full", True, "Open Scan options, choose Full scan, then Scan now.")],
         ["Choose Protection updates.", "Choose Check for updates.", "Choose Back to Virus & threat protection.", "Choose Scan options.",
          "Choose Full scan.", "Choose Scan now."],
         "Update first, then scan."),
    learn("Quarantine and remove", "<p>When a threat is found, look in <strong>Protection history</strong>. To <strong>quarantine</strong> a file "
          "is to lock it away where it cannot run. You can then remove it.</p><!--term-->"
          "<p>Allowed items are listed under <strong>Allowed threats</strong>, where <strong>Don't allow</strong> takes the permission back. "
          "Allow something only if you are sure it is safe.</p>",
          terms=[term("Quarantine", "Locking a suspect file away so that it cannot run.")],
          image=pic("quarantine-box.svg", "A suspect file locked inside a box, separate from the other files, with the word Quarantine.")),
    learn("Exclusions cut protection", warn("Do not add an exclusion because a download or a stranger asks you to.")
          + "<p>An <strong>exclusion</strong> tells the antivirus not to check a file, folder, file type or process. It makes a blind spot. "
          "Cracked games often ask for one, and that is a trap.</p><!--term-->",
          terms=[term("Exclusion", "A file or folder that the antivirus is told not to check.")]),
    task("Your turn: the free game", "<p>Ivan's download was flagged. Read the warning, then choose <strong>Protection history</strong> and "
         "<strong>free-game.exe</strong>. Choose <strong>Quarantine</strong>, then <strong>Remove</strong>.</p>",
         SCAN2,
         [go("history"), ("pick", {"var": "sel", "to": "game"}), ("press", {"id": "quarantine"}), ("press", {"id": "remove"})],
         [check_v("The harmful file is removed", "status", "Removed", "Open Protection history, choose free-game.exe, then Quarantine and Remove.")],
         ["Choose Protection history.", "Choose free-game.exe.", "Choose Quarantine.", "Choose Remove."],
         "Do not do what the read-me asks."),
    learn("The offline scan", warn("Save your work first, because the PC restarts. Find the recovery key too.")
          + "<p>The <strong>offline scan</strong> restarts the PC and checks it from outside normal Windows. It takes about 15 minutes. "
          "It helps when malware keeps coming back.</p><!--term-->"
          "<p>It needs an administrator account and Microsoft Defender as the main antivirus. It is not for ARM PCs. If your PC uses "
          "BitLocker (drive locking), Microsoft advises suspending it first, and turning it back on afterwards.</p>",
          terms=[term("Offline scan", "A scan that runs after a restart, before normal Windows has started.")]),
    task("Your turn: it keeps coming back", "<p>Choose <strong>Save the letter and close apps</strong>. Then choose <strong>Scan options</strong>, "
         "<strong>Microsoft Defender Antivirus (offline scan)</strong> and <strong>Scan now</strong>.</p>",
         SCAN3,
         [("press", {"id": "save"}), go("options"), ("choose", {"var": "kind", "to": "offline"}), ("press", {"id": "now"})],
         [check_v("Ivan's letter was saved", "saved", True, "Choose Save the letter and close apps."),
          check_v("The offline scan has finished", "done", True, "In Scan options, choose the offline scan, then Scan now.")],
         ["Choose Save the letter and close apps.", "Choose Scan options.", "Choose Microsoft Defender Antivirus (offline scan).", "Choose Scan now."],
         "Protect the letter before the restart."),
    quiz("A game's instructions say to add an exclusion for its folder. What is the wise choice?",
         ["Refuse, because that folder would go unchecked", "Agree, because games often need a little space", "Agree, then scan the other folders twice",
          "Exclude the whole drive so the game runs well"],
         "An exclusion hides files from the antivirus, which is what malware wants."),
    learn("What you know now", "<p>You can update, scan, deal with a threat and use the offline scan. One real-time antivirus is enough, "
          "because two can slow a PC and cause errors.</p>",
          remember=["Update before you scan.", "Quarantine or remove what is found.", "Do not add exclusions on request.",
                    "Use the offline scan if malware keeps returning."]),
)

# ---------------------------------------------------------------- 3. Ransomware
CFA_APPS = [{"id": "planner", "cells": ["Garden Planner", "Bought from the official store"], "icon": "app"},
            {"id": "unlock", "cells": ["Free Photo Unlocker", "From an unknown web page"], "icon": "warn"}]


def cfa_pages(note):
    return {
        "main": {"title": "Virus & threat protection", "body": [
            {"note": note}, {"link": "Manage ransomware protection", "go": "ransom"}]},
        "ransom": {"title": "Ransomware protection", "body": [
            {"switch": "Controlled folder access", "var": "cfa", "sub": "Stops apps that are not trusted from changing protected folders."},
            {"link": "Protected folders", "go": "folders"},
            {"link": "Allow an app through Controlled folder access", "go": "apps", "when": {"cfa": True}},
            ARROW_BACK]},
        "folders": {"title": "Protected folders", "body": [{"facts": [["Documents", "Protected"], ["Pictures", "Protected"]]},
                                                           {"link": "Back to Ransomware protection", "go": "ransom"}]},
        "apps": {"title": "Allow an app", "body": [
            {"p": "Choose an app, then add it.", "when": {"allowed": False}},
            {"p": "Garden Planner is allowed.", "when": {"allowed": True}},
            {"table": ["App", "Where it came from"], "pick": "app", "rows": CFA_APPS},
            {"button": "add", "label": "Add an allowed app", "primary": True},
            {"link": "Back to Ransomware protection", "go": "ransom"}]},
    }


ADD_CASES = [{"if": {"app": ""}, "no": "Choose an app in the list first."},
             {"if": {"app": "unlock"}, "no": "Do not trust this one. Nobody knows who made it. Choose the app you know."},
             {"if": {"allowed": True}, "no": "Garden Planner is already allowed."},
             {"set": {"allowed": True}, "say": "Garden Planner may now save to protected folders."}]

RANSOM1 = tool({"cfa": False, "app": "", "allowed": False},
    cfa_pages("Tess's Garden Planner saves plans into Documents."), {"add": ADD_CASES}, {"cfa": True, "allowed": True})

RANSOM2 = tool({"copied": False, "ejected": False, "out": False},
    {"main": {"title": "Backup drive", "body": [
        {"facts": [["Drive", "Garden backup (E:)"]], "when": {"out": False}},
        {"p": "The drive is unplugged and stored away.", "when": {"out": True}},
        {"button": "copy", "label": "Back up now", "primary": True, "when": {"out": False}},
        {"button": "eject", "label": "Eject", "when": {"out": False}},
        {"button": "pull", "label": "Unplug the drive", "when": {"out": False}}]}},
    {"copy": [{"if": {"ejected": True}, "no": "The drive is ejected, so it cannot be written to."},
              {"set": {"copied": True}, "say": "The files are copied to the drive.", "busy": "Copying..."}],
     "eject": [{"if": {"copied": False}, "no": "Back up first. The drive has no new copy yet."},
               {"set": {"ejected": True}, "say": "It is now safe to unplug the drive."}],
     "pull": [{"if": {"ejected": False}, "no": "Eject the drive first, so that no file is damaged."},
              {"set": {"out": True}, "say": "Unplugged."}]},
    {"copied": True, "out": True}, title="File Explorer", icon="usb")

ransom = lesson("ransomware", "Ransomware", "Guard your files before trouble and know what not to do after it.",
    learn("Locked files", "<p><strong>Ransomware</strong> makes files or a whole PC unusable, often by <strong>encrypting</strong> them "
          "(scrambling them so they cannot be read). Then it demands money.</p><!--term--><!--term-->"
          "<p>The UK's cyber security centre and police do not encourage paying. You may not get your files back, the money supports criminals, "
          "and you may be targeted again.</p>",
          terms=[term("Ransomware", "Malware that locks files or a PC and asks for payment."),
                 term("Encrypt", "To scramble data so that it cannot be read without a key.")]),
    learn("Controlled folder access", "<p>In Windows Security, <strong>Controlled folder access</strong> lets only trusted apps change the "
          "files in protected folders. Find it under <strong>Virus &amp; threat protection</strong>, then <strong>Manage ransomware "
          "protection</strong>. Windows may ask for an administrator's permission.</p><!--term-->"
          "<p>Sometimes a good app is blocked from saving. You can then allow that one app.</p>",
          terms=[term("Controlled folder access", "A setting that stops untrusted apps from changing protected folders.")]),
    task("Your turn: guard Tess's plans", "<p>Choose <strong>Manage ransomware protection</strong> and switch on <strong>Controlled folder "
         "access</strong>. Choose <strong>Allow an app through Controlled folder access</strong>. Choose <strong>Garden Planner</strong>, then "
         "<strong>Add an allowed app</strong>.</p>",
         RANSOM1,
         [go("ransom"), ("turn", {"var": "cfa", "on": True}), go("apps"), ("pick", {"var": "app", "to": "planner"}), ("press", {"id": "add"})],
         [check_v("Controlled folder access is on", "cfa", True, "Open Manage ransomware protection and switch it on."),
          check_v("Garden Planner can save its plans", "allowed", True, "Choose Garden Planner, then Add an allowed app.")],
         ["Choose Manage ransomware protection.", "Switch on Controlled folder access.", "Choose Allow an app through Controlled folder access.",
          "Choose Garden Planner.", "Choose Add an allowed app."],
         "Allow only an app you know and trust."),
    learn("A backup that is unplugged", "<p>Keep two kinds of copy: one in the <strong>cloud</strong> (online storage) that backs up by itself, and "
          "one on a drive that you unplug afterwards. Attackers go after backup drives that stay connected.</p>"
          "<p>If one copy is harmed or lost, you still have the other to restore from.</p><!--term-->",
          terms=[term("Cloud", "Storage on another company's computers that you reach over the internet.")],
          image=pic("two-backup-copies.svg", "A PC with one copy of its files in the cloud and another on a drive that has been unplugged.")),
    task("Your turn: copy, eject, unplug", "<p>Tess backs up to a USB drive. Choose <strong>Back up now</strong>, then <strong>Eject</strong>, "
         "then <strong>Unplug the drive</strong>.</p>",
         RANSOM2, press("copy", "eject", "pull"),
         [check_v("A new copy is on the drive", "copied", True, "Choose Back up now."),
          check_v("The drive is unplugged", "out", True, "Eject the drive, then choose Unplug the drive.")],
         ["Choose Back up now.", "Choose Eject.", "Choose Unplug the drive."],
         "Copy first, then make the drive safe to remove."),
    learn("If ransomware strikes", warn("Disconnect the PC from all networks at once: pull the cable and turn Wi-Fi off. Get an adult.")
          + "<p>Take a photo of the <strong>ransom note</strong>, the message that asks for money, and report it to the police.</p><!--term-->"
          "<p>The website <strong>nomoreransom.org</strong> has free unlocking tools for some kinds only. Removing the ransomware does not "
          "unlock the files. Clean the PC, then restore them from your backup.</p>",
          terms=[term("Ransom note", "The message that says your files are locked and asks for money.")]),
    quiz("A note says your files are locked until you pay. What should happen first?",
         ["Disconnect the PC from all the networks", "Pay at once before the price goes up", "Plug in the backup drive to copy files",
          "Delete the note and carry on working"],
         "Cutting the connection helps stop the harm spreading. A plugged in backup drive could be locked too."),
    fill("Complete the rules.",
         ["Keep one copy in the [[cloud]].", "Keep one copy on a drive that you [[unplug]].", "Removing the ransomware does not [[unlock]] the files."],
         ["pay", "exclude", "forward"],
         "Two copies, and restore after cleaning."),
    learn("What you know now", "<p>You can guard folders, keep a safe backup and take the first steps if ransomware strikes.</p>",
          remember=["Turn on Controlled folder access and allow only trusted apps.", "Unplug the backup drive after copying.",
                    "Disconnect, photograph the note and report it.", "Do not rely on paying."]),
)

# ---------------------------------------------------------------- 4. Something went wrong: clean an infected PC
CLEAN = tool({"offline_net": False, "key": False, "scanned": False, "read": False, "pw": False, "mfa": False, "bank": False},
    {"main": {"title": "Ivan's infected PC", "nav": "Infected PC", "body": [
         {"facts": [["Wi-Fi and cable", "Connected"]], "when": {"offline_net": False}},
         {"facts": [["Wi-Fi and cable", "Disconnected"]], "when": {"offline_net": True}},
         {"button": "cut", "label": "Disconnect from the internet", "primary": True},
         {"button": "key", "label": "Check the recovery key"},
         {"button": "scan", "label": "Run the offline scan"},
         {"button": "history", "label": "Open Protection history"},
         {"button": "here", "label": "Change the email password on this PC"},
         {"note": "Offline scan finished. free-game.exe was removed.", "when": {"read": True}}]},
     "phone": {"title": "Ivan's clean phone", "nav": "Clean phone", "body": [
         {"note": "Ivan typed a bank card number into a page on the PC."},
         {"button": "pw", "label": "Change the email and bank passwords"},
         {"button": "mfa", "label": "Turn on multi-factor sign-in"},
         {"button": "bank", "label": "Tell the bank about the card"}]}},
    {"cut": [{"set": {"offline_net": True}, "say": "Disconnected."}],
     "key": [{"if": {"offline_net": False}, "no": "Disconnect from the internet first."},
             {"set": {"key": True}, "say": "Ivan has the recovery key on paper."}],
     "scan": [{"if": {"offline_net": False}, "no": "Disconnect from the internet first."},
              {"if": {"key": False}, "no": "Check the recovery key first. The restart may ask for it."},
              {"set": {"scanned": True}, "say": "The PC restarted, scanned and restarted again.", "busy": "Restarting to scan..."}],
     "history": [{"if": {"scanned": False}, "no": "Run the offline scan first."}, {"set": {"read": True}, "say": "The threat was removed."}],
     "here": [{"no": "Never type a password on the infected PC. Use a clean device."}],
     "pw": [{"if": {"read": False}, "no": "First disconnect, scan the PC and check Protection history."},
            {"set": {"pw": True}, "say": "New, different passwords, email first. Reused ones are changed too."}],
     "mfa": [{"if": {"pw": False}, "no": "Change the passwords first."}, {"set": {"mfa": True}, "say": "Sign-in now needs a second check."}],
     "bank": [{"if": {"read": False}, "no": "First disconnect, scan the PC and check Protection history."},
              {"set": {"bank": True}, "say": "The bank will watch the card. Ivan will check the statements."}]},
    {"read": True, "pw": True, "mfa": True, "bank": True}, title="Clean-up checklist", icon="tools")

RESET = tool({"copied": False, "how": "", "where": "", "done": False},
    {"main": {"title": "Recovery", "body": [
         {"warn": "The PC is still infected after the scans.", "when": {"done": False}},
         {"button": "backup", "label": "Back up personal files"},
         {"button": "start", "label": "Reset PC", "primary": True, "when": {"done": False}},
         {"note": "The reset is finished. Ivan's personal files were kept. Apps need installing again.", "when": {"done": True}}]},
     "how": {"title": "Reset this PC", "body": [
         {"choice": "Choose an option", "var": "how", "options": [["keep", "Keep my files"], ["all", "Remove everything"]]},
         {"choice": "How to reinstall Windows", "var": "where", "options": [["cloud", "Cloud download"], ["local", "Local reinstall"]]},
         {"button": "go", "label": "Reset", "primary": True}, {"link": "Cancel", "go": "main"}]}},
    {"backup": [{"set": {"copied": True}, "say": "Copied. Only files Ivan trusts were saved."}],
     "start": [{"if": {"copied": False}, "no": "Back up personal files first, in case something goes wrong."}, {"go": "how"}],
     "go": [{"if": {"how": ""}, "no": "Choose what to keep first."},
            {"if": {"where": ""}, "no": "Choose how to reinstall Windows."},
            {"if": {"how": "all"}, "no": "That removes files, apps and settings. Ivan wants to keep files."},
            {"set": {"done": True}, "go": "main", "say": "Reset finished.", "busy": "Resetting. Do not switch off."}]},
    {"done": True}, title="Settings", icon="gear")

CLEAN_DO = press("cut", "key", "scan", "history") + [go("phone")] + press("pw", "mfa", "bank")

clean = lesson("clean-an-infected-pc", "Something Went Wrong? Clean an Infected PC", "Work through a calm, ordered clean-up after malware.",
    learn("Signs and a calm start", "<p>You may see a warning from Windows Security, a ransom note, or accounts doing things you did not do. "
          "Stay calm and get an adult. Work in order.</p>"
          "<p>Cut the connection first, so the malware cannot send your data away or reach other devices. The scan then uses the newest "
          "definitions that are already on the PC. That is one more reason to keep them up to date.</p>"),
    learn("Disconnect, scan, check", warn("Find the recovery key before the offline scan. An encrypted drive may ask for it, and without it files can be lost.")
          + steps("Disconnect from the internet.", "Find the recovery key.", "Run the offline scan.", "Look in Protection history.")
          + "<p>The <strong>recovery key</strong> is a long number that unlocks an encrypted drive.</p><!--term-->",
          terms=[term("Recovery key", "A long number that unlocks an encrypted drive if Windows asks for it.")],
          image=pic("clean-up-order.svg", "Four clean-up steps in order: disconnect, find the key, scan offline and check the history.")),
    learn("Passwords and money", "<p>Use a different, clean device to change passwords, starting with email and bank. Turn on "
          "<strong>multi-factor sign-in</strong>, which asks for a second check as well as a password. Change every account that shared a "
          "reused password.</p><!--term-->"
          "<p>If bank or card details went into the PC, or money is missing, tell the bank straight away and check the statements.</p>",
          terms=[term("Multi-factor sign-in", "Signing in with a second proof, such as a code, as well as a password.")],
          image=pic("clean-device-passwords.svg", "A clean phone used to change passwords, beside an infected PC that is crossed out.")),
    task("Your turn: rescue Ivan's PC", "<p>Choose <strong>Disconnect from the internet</strong>, <strong>Check the recovery key</strong>, "
         "<strong>Run the offline scan</strong> and <strong>Open Protection history</strong>. Then choose <strong>Clean phone</strong>, "
         "<strong>Change the email and bank passwords</strong>, <strong>Turn on multi-factor sign-in</strong> and <strong>Tell the bank about "
         "the card</strong>.</p>",
         CLEAN, CLEAN_DO,
         [check_v("The PC is scanned and the result is checked", "read", True, "Disconnect, check the key, run the scan, then open the history."),
          check_v("The passwords are changed on the phone", "pw", True, "On the Clean phone page, change the passwords."),
          check_v("Multi-factor sign-in is on", "mfa", True, "Turn it on after changing the passwords."),
          check_v("The bank knows about the card", "bank", True, "Choose Tell the bank about the card.")],
         ["Choose Disconnect from the internet.", "Choose Check the recovery key.", "Choose Run the offline scan.", "Choose Open Protection history.",
          "Choose Clean phone.", "Choose Change the email and bank passwords.", "Choose Turn on multi-factor sign-in.",
          "Choose Tell the bank about the card."],
         "Cut off, clean, then protect accounts from somewhere safe."),
    learn("Reset the browser", "<p>If only the web browser acts oddly, reset it. In <strong>Edge</strong>, choose <strong>Settings and more</strong> "
          "(...), <strong>Settings</strong>, <strong>Reset settings</strong>, <strong>Restore settings to their default values</strong>, then "
          "<strong>Reset</strong>.</p>"
          "<p>This changes the start page and search engine back, turns off extensions and clears cookies (small files that sites save). "
          "Favourites, history and saved passwords stay. Then remove <strong>extensions</strong> you do not know.</p><!--term-->",
          terms=[term("Extension", "A small add-on that gives a web browser an extra feature.")]),
    learn("Reset Windows as a last step", warn("Back up personal files first. Remove everything deletes files for good unless they are backed up. "
          "Have the recovery key ready, and work with an adult.")
          + "<p>If the PC is still infected, choose <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>, "
          "<strong>Reset PC</strong>. <strong>Keep my files</strong> keeps personal files but removes apps. Then pick "
          "<strong>Cloud download</strong> (a fresh copy) or <strong>Local reinstall</strong>. The screen may stay black for 15 minutes or "
          "more. Do not switch off.</p><!--term-->",
          terms=[term("Reset this PC", "A Windows tool that reinstalls Windows, with or without your files.")]),
    task("Your turn: still infected", warn("A reset removes apps. On a real PC, back up first and work with an adult.")
         + "<p>Choose <strong>Back up personal files</strong>, then <strong>Reset PC</strong>. Choose <strong>Keep my "
         "files</strong>, <strong>Cloud download</strong> and <strong>Reset</strong>.</p>",
         RESET,
         press("backup", "start") + [("choose", {"var": "how", "to": "keep"}), ("choose", {"var": "where", "to": "cloud"}), ("press", {"id": "go"})],
         [check_v("Personal files were backed up", "copied", True, "Choose Back up personal files."),
          check_v("Windows is reset and files were kept", "done", True, "Choose Reset PC, Keep my files, Cloud download, then Reset.")],
         ["Choose Back up personal files.", "Choose Reset PC.", "Choose Keep my files.", "Choose Cloud download.", "Choose Reset."],
         "Back up first, then keep the files."),
    quiz("Malware was on a PC where you typed your email password. Where should you change it?",
         ["On a different device that you know is clean", "On the same PC, before you disconnect it", "On the same PC, in a private browser window",
          "Nowhere, because the scan will change it"],
         "Malware on the PC could record the new password too."),
    learn("What you know now", "<p>You can clean up in a safe order, protect accounts and reset Windows if nothing else works.</p>",
          remember=["Disconnect first.", "Find the recovery key, then scan offline.", "Change passwords on a clean device.",
                    "Tell the bank quickly if money or card details are involved."]),
)

# ---------------------------------------------------------------- 5. Quiz and project
PROJECT = tool({"updated": False, "checked": "20 days ago", "kind": "", "quick": False, "full": False, "status": "", "sel": "",
                "cfa": False, "app": "", "allowed": False, "copied": False, "out": False},
    {"main": {"title": "Virus & threat protection", "body": [
         {"h": "Current threats"},
         {"warn": "A threat was found in free-game.exe.", "when": {"status": "Active"}},
         {"link": "Protection updates", "go": "updates"},
         {"link": "Scan options", "go": "options"},
         {"link": "Protection history", "go": "history"},
         {"link": "Manage ransomware protection", "go": "ransom"},
         {"link": "Backup drive", "go": "drive"}]},
     "updates": UPDATES_PAGE, "options": SCAN_OPTIONS,
     "history": {"title": "Protection history", "body": [
         {"p": "No recent actions.", "when": {"status": ""}},
         {"table": ["Threat", "Status"], "pick": "sel", "rows": [{"id": "game", "cells": ["free-game.exe", "{status}"], "icon": "warn", "when": {"status": {"not": ""}}}]},
         {"button": "quarantine", "label": "Quarantine", "when": {"sel": "game"}},
         {"button": "remove", "label": "Remove", "when": {"sel": "game"}},
         {"button": "allow", "label": "Allow on device", "when": {"sel": "game"}},
         ARROW_BACK]},
     "ransom": cfa_pages("")["ransom"], "folders": cfa_pages("")["folders"], "apps": cfa_pages("")["apps"],
     "drive": {"title": "Garden backup (E:)", "body": [
         {"p": "The drive is unplugged and stored away.", "when": {"out": True}},
         {"button": "copy", "label": "Back up now", "when": {"out": False}},
         {"button": "eject", "label": "Eject and unplug", "when": {"out": False}},
         ARROW_BACK]}},
    {"update": UPDATE_CASES,
     "now": [{"if": {"kind": ""}, "no": "Choose a scan first."},
             {"if": {"updated": False}, "no": "Check for updates first."},
             {"if": {"kind": {"not": "full"}}, "no": "Ivan's PC needs a more thorough check. Choose Full scan."},
             {"if": {"status": ""}, "set": {"full": True, "status": "Active"}, "say": "A threat was found. Look in Protection history.", "busy": "Scanning..."},
             {"no": "The full scan is already done."}],
     **{k: GAME_BUTTONS[k] for k in ("quarantine", "remove", "allow")},
     "add": ADD_CASES,
     "copy": [{"if": {"status": {"not": "Removed"}}, "no": "Remove the threat first, so that the copy is clean."},
              {"set": {"copied": True}, "say": "The files are copied to the drive.", "busy": "Copying..."}],
     "eject": [{"if": {"copied": False}, "no": "Back up first."}, {"set": {"out": True}, "say": "Ejected and unplugged."}]},
    {"full": True, "status": "Removed", "cfa": True, "allowed": True, "out": True})

PROJECT_DO = ([go("updates"), ("press", {"id": "update"}), go("main"), go("options"), ("choose", {"var": "kind", "to": "full"}), ("press", {"id": "now"}),
               go("main"), go("history"), ("pick", {"var": "sel", "to": "game"}), ("press", {"id": "quarantine"}), ("press", {"id": "remove"}),
               go("main"), go("ransom"), ("turn", {"var": "cfa", "on": True}), go("apps"), ("pick", {"var": "app", "to": "planner"}), ("press", {"id": "add"}),
               go("ransom"), go("main"), go("drive")] + press("copy", "eject"))

final = lesson("computer-2-section-7-quiz-and-project", "Section 7 Quiz and Project", "Test what you know, then make Ivan's PC safer.",
    quiz("Which request from a web page is a sure sign of a trick?",
         ["Paste a command into Run and press Enter", "Choose which cookies the site may save", "Type a word to search the site's pages",
          "Pick the language you would like to read"],
         "A real page never needs you to run a command."),
    quiz("What does quarantine do to a suspect file?",
         ["Locks it away so that it cannot run", "Sends it to a friend to check it", "Copies it to every folder on the PC", "Tells the antivirus to stop checking it"],
         "A quarantined file is kept apart, where it cannot do harm."),
    quiz("Why is an exclusion for a cracked game risky?",
         ["The antivirus will not check that place", "The game will use more of the memory", "The scan will delete the whole drive", "The PC will forget its recovery key"],
         "An exclusion is a blind spot, where malware can hide."),
    quiz("What does Controlled folder access do?",
         ["Lets only trusted apps change protected folders", "Makes a copy of every folder in the cloud", "Unlocks files that ransomware has scrambled",
          "Hides your folders from other people at home"],
         "It blocks untrusted apps from changing files. It is not a backup."),
    quiz("Which backup is safest against ransomware?",
         ["A drive that is unplugged after copying", "A drive that stays plugged in all week", "A second folder on the same disk", "A copy on the PC's desktop"],
         "Ransomware cannot reach a drive that is not connected."),
    quiz("Your bank card number was typed on an infected PC. What should you do?",
         ["Tell the bank straight away and check statements", "Wait to see whether any money goes missing", "Type the number again on the same infected PC",
          "Delete the browser history and forget about it"],
         "Quick action gives the bank a chance to stop misuse."),
    task("Project: make Ivan's PC safer", warn("Do not allow or exclude a file that Windows Security has flagged.")
         + "<p>Choose <strong>Protection updates</strong>, <strong>Check for updates</strong>, then <strong>Back to Virus &amp; threat "
         "protection</strong>. Choose <strong>Scan options</strong>, <strong>Full scan</strong> and <strong>Scan now</strong>, then go back the "
         "same way. In <strong>Protection history</strong>, choose <strong>free-game.exe</strong>, then <strong>Remove</strong>, and go back. In "
         "<strong>Manage ransomware protection</strong>, switch on <strong>Controlled folder access</strong>. Choose <strong>Allow an app "
         "through Controlled folder access</strong>, <strong>Garden Planner</strong> and <strong>Add an allowed app</strong>. Choose "
         "<strong>Back to Ransomware protection</strong>, then go back again. In <strong>Backup drive</strong>, choose <strong>Back up now</strong>, "
         "then <strong>Eject and unplug</strong>.</p>",
         PROJECT, PROJECT_DO,
         [check_v("A full scan has finished", "full", True, "Update first, then run a Full scan."),
          check_v("The threat is removed", "status", "Removed", "In Protection history, choose free-game.exe, then Remove."),
          check_v("Controlled folder access is on", "cfa", True, "Switch it on under Manage ransomware protection."),
          check_v("Garden Planner is allowed", "allowed", True, "Allow Garden Planner, not the unknown app."),
          check_v("A clean backup is made and unplugged", "out", True, "In Backup drive, back up, then eject and unplug.")],
         ["Choose Protection updates.", "Choose Check for updates, then go back.", "Choose Scan options.", "Choose Full scan, then Scan now.",
          "Go back and choose Protection history.", "Choose free-game.exe, then Remove.", "Go back and choose Manage ransomware protection.",
          "Switch on Controlled folder access.", "Choose Allow an app through Controlled folder access.", "Choose Garden Planner, then Add an allowed app.",
          "Choose Back to Ransomware protection, then Back to Virus & threat protection.", "Choose Backup drive, Back up now, then Eject and unplug."],
         "Update, scan, remove, guard, then back up.", project=True),
    learn("What you know now", "<p>You can notice the tricks, scan and clean a PC, guard files against ransomware and act calmly if something "
          "gets in. To go further, try the <a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
          remember=["Think before you run anything.", "Update, scan and remove.", "Keep a backup that is unplugged.", "Ask for help early."]),
)

L = [gets_in, scan, ransom, clean, final]

if __name__ == "__main__":
    write(7, L)
