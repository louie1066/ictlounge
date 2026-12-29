"""Computer Essentials Advanced, Section 3: Lock It Down. See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section (drawn by computer_diagrams3_s3.py): file name in images/computer-course-3/ -> what it shows.
PICTURES = {
    "two-account-keys.svg": "A standard account and an administrator account side by side.",
    "scrambled-drive.svg": "A drive that reads as nonsense to a thief and as files to its owner.",
    "recovery-key-places.svg": "Safe and unsafe places for a recovery key.",
    "firewall-wall.svg": "A wall between the internet and a PC that lets one app through.",
    "inherited-permissions.svg": "A folder passing its permissions down to what is inside it.",
    "who-called-whom.svg": "A phone call you made, and a phone call from a stranger.",
    "section-3": "Section picture, 480x340.",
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


def button(i, label, primary=False, **more):
    return {"button": i, "label": label, **({"primary": True} if primary else {}), **more}


def board(boxes, cards):
    """A sorting board. boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]}


def puts(cards):
    return [("put", {"card": c[0], "box": c[1]}) for c in cards]


def sorted_(fail="Place the cards that are left. A wrong box tells you why."):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


# ---------------------------------------------------------------- 1. Standard and Administrator
ACCOUNT_PAGES = {
    "main": {"title": "Other users", "nav": "Accounts", "body": [
        {"note": "Signed in now: {who}"},
        {"table": ["Account", "Type"], "pick": "row", "rows": [
            {"id": "helper", "cells": ["Garden Admin", "{helper}"], "icon": "user", "when": {"who": "Tess"}},
            {"id": "tess", "cells": ["Tess", "{tess}"], "icon": "user", "when": {"who": "Garden Admin"}}]},
        button("change", "Change account type", True),
        button("swap", "Sign in as Garden Admin", when={"who": "Tess"})]},
    "type": {"title": "Change account type", "body": [
        {"choice": "Account type", "var": "kind", "options": [["Administrator", "Administrator"], ["Standard User", "Standard User"]]},
        button("ok", "OK", True)]}}

ACCOUNT_BUTTONS = {
    "change": [{"if": {"row": ""}, "no": "Choose an account in the list first."}, {"set": {"kind": ""}, "go": "type"}],
    "ok": [{"if": {"kind": ""}, "no": "Choose an account type first."},
           {"if": {"row": "helper", "kind": "Standard User"}, "no": "It is a standard account already. The PC needs a spare administrator."},
           {"if": {"row": "helper"}, "set": {"helper": "Administrator", "row": ""}, "go": "main", "say": "Garden Admin is now an administrator."},
           {"if": {"kind": "Administrator"}, "no": "That account is an administrator now. Tess wants it to be a standard one."},
           {"set": {"tess": "Standard User", "row": ""}, "go": "main", "say": "Tess's daily account is now a standard account."}],
    "swap": [{"if": {"helper": "Standard User"}, "no": "Garden Admin is still a standard account, so it could not change anything. Make it an administrator first."},
             {"set": {"who": "Garden Admin", "row": ""}, "go": "main", "say": "Signed in as Garden Admin."}]}

UAC_PAGES = {
    "first": {"title": "User Account Control", "body": [
        {"p": "An app wants to make changes to this PC. Allow it?"},
        {"facts": [["Program", "Speed Booster"], ["Publisher", "Unknown"]]},
        {"note": "You were reading a web page. You did not start an install."},
        button("yes1", "Yes"), button("no1", "No")]},
    "desk": {"title": "Your desktop", "body": [
        {"p": "Now install the planner that you chose for the garden."},
        button("install", "Install Garden Planner", True)]},
    "second": {"title": "User Account Control", "body": [
        {"p": "An app wants to make changes to this PC. Allow it?"},
        {"facts": [["Program", "Garden Planner setup"], ["Publisher", "Garden Tools Group"]]},
        {"note": "You pressed Install a moment ago."},
        button("yes2", "Yes"), button("no2", "No")]},
    "end": {"title": "Your desktop", "body": [
        {"facts": [["Speed Booster", "Refused"], ["Garden Planner", "Installing"]]}]}}

UAC_BUTTONS = {
    "yes1": [{"no": "You did not start this and you do not know the program. Choose No."}],
    "no1": [{"set": {"first": "No"}, "go": "desk", "say": "Refused. Nothing was changed."}],
    "install": [{"go": "second"}],
    "yes2": [{"set": {"second": "Yes"}, "go": "end", "say": "Allowed."}],
    "no2": [{"no": "Then nothing is installed. You started this one and you know what it is."}]}

accounts = lesson("standard-and-administrator", "Standard and Administrator Accounts",
                  "Use a standard account every day, and keep an administrator for changes.",
    learn("Two kinds of account", "<p>Windows has two main kinds of account. An <strong>administrator</strong> can change settings for the "
          "whole PC, install many programs and manage other accounts. A <strong>standard user</strong> can do everyday work, but needs an "
          "administrator for big changes.</p><!--term--><!--term-->"
          "<p>Microsoft advises using a standard account every day. If something bad gets in while you use it, it has less power.</p>",
          terms=[term("Administrator", "An account that may change the whole PC."),
                 term("Standard user", "An account for everyday work, with less power.")],
          image=pic("two-account-keys.svg", "A standard account with one small key and an administrator account with a bunch of keys.")),
    learn("The question before a change", "<p>Before a big change, Windows usually stops and asks. This is <strong>User Account Control"
          "</strong>, or <strong>UAC</strong>. An administrator is asked to approve. A standard user has to get an administrator to enter "
          "their sign-in details.</p><!--term-->"
          "<p>Even an administrator works with ordinary rights until a task needs more. So read each question before you answer it.</p>",
          terms=[term("User Account Control", "The Windows question that appears before a big change.")]),
    learn("Keep a spare administrator", warn("Make sure that a second administrator account works before you change your daily account to "
          "standard. Without one, you may have no way to approve changes.")
          + "<p>Give the spare account a strong password of its own. To change another account, open <strong>Settings</strong>, "
          "<strong>Accounts</strong>, <strong>Other users</strong> and open that account. The choice is often called <strong>Change account "
          "type</strong>. On a PC that is not yours, work with an adult.</p>"),
    task("Your turn: a safer account for Tess", "<p>Tess uses an administrator account every day. Select <strong>Garden Admin</strong>, press "
         "<strong>Change account type</strong>, choose <strong>Administrator</strong> and press <strong>OK</strong>. Then press <strong>Sign in "
         "as Garden Admin</strong>. Select <strong>Tess</strong>, press <strong>Change account type</strong>, choose <strong>Standard User"
         "</strong> and press <strong>OK</strong>.</p>",
         tool("Settings", ACCOUNT_PAGES, {"who": "Tess", "helper": "Standard User", "tess": "Administrator", "row": "", "kind": ""},
              icon="user", buttons=ACCOUNT_BUTTONS),
         [pick("row", "helper"), press("change"), choose("kind", "Administrator"), press("ok"), press("swap"),
          pick("row", "tess"), press("change"), choose("kind", "Standard User"), press("ok")],
         [is_("Garden Admin is the spare administrator", "Select Garden Admin and change its type to Administrator.", "helper", "Administrator"),
          is_("Tess's daily account is a standard one", "Sign in as Garden Admin, then change Tess to Standard User.", "tess", "Standard User")],
         ["Select Garden Admin.", "Press Change account type, choose Administrator and press OK.", "Press Sign in as Garden Admin.",
          "Select Tess.", "Press Change account type, choose Standard User and press OK."],
         "Make the spare administrator first. Only then change the daily account."),
    learn("A question you did not ask for", "<p>Ask two things when the UAC question appears. Did you start something a moment ago? Do you know the "
          "program named in the question?</p>"
          "<p>If you did not start it, choose <strong>No</strong>. You can always open the program again yourself. A web page or an email "
          "can push you to click <strong>Yes</strong> in a hurry. Choosing No costs you very little.</p>"),
    task("Your turn: Yes or No?", "<p>Two questions will appear. Answer the first with <strong>Yes</strong> or <strong>No</strong>. Then press "
         "<strong>Install Garden Planner</strong> and answer the next one.</p>",
         tool("Practice PC", UAC_PAGES, {"first": "", "second": ""}, icon="shield", buttons=UAC_BUTTONS),
         [press("no1"), press("install"), press("yes2")],
         [is_("The surprise question was refused", "For the program you did not start, choose No.", "first", "No"),
          is_("The planner you chose was allowed", "Press Install Garden Planner, then answer Yes.", "second", "Yes")],
         ["Press No.", "Press Install Garden Planner.", "Press Yes."],
         "Did you start it? That is the question to ask."),
    learn("Passkeys: sign in without a password", "<p>A <strong>passkey</strong> can take the place of a password on a website or app that "
          "offers it. You sign in with your face, a fingerprint or your PIN.</p><!--term-->"
          "<p>A passkey works only with the site it was made for, so a copycat page cannot use it. To see or delete the passkeys saved in "
          "Windows, open <strong>Settings</strong>, <strong>Accounts</strong>, <strong>Passkeys</strong>.</p>",
          terms=[term("Passkey", "A sign-in that uses your face, fingerprint or PIN in place of a password.")]),
    quiz("A permission question appears while you are only reading a web page. What should you do?",
         ["Choose No, because you did not start anything", "Choose Yes, so that the page loads properly", "Restart the PC and then choose Yes",
          "Leave the question open and carry on typing"],
         "A change that you did not start should not be allowed."),
    quiz("What should you check before making your daily account a standard one?",
         ["That another administrator account works", "That the desktop picture has been saved", "That the web browser is the newest one",
          "That the Recycle Bin has been emptied"],
         "Without a working administrator, you may have no way to approve changes."),
    learn("What you know now", "<p>You know the two kinds of account, what the permission question means and how to keep a spare "
          "administrator.</p>",
          remember=["Use a standard account every day.", "Keep a working spare administrator.", "Did not start it? Choose No.",
                    "A passkey works only with its own site."]),
)

# ---------------------------------------------------------------- 2. Encrypt the drive
BL_PAGES = {
    "main": {"title": "BitLocker Drive Encryption", "nav": "Drives", "body": [
        {"table": ["Drive", "BitLocker"], "rows": [
            {"id": "c", "cells": ["Windows (C:)", "{cstate}"], "icon": "drive"},
            {"id": "d", "cells": ["USB stick (D:)", "Off"], "icon": "usb"}]},
        button("turnon", "Turn on BitLocker", True)]},
    "backup": {"title": "Back up your recovery key", "body": [
        {"p": "Where do you want to keep a copy? Choose at least one."},
        {"tiles": [{"button": "account", "label": "Save to your Microsoft account", "icon": "globe"},
                   {"button": "tofile", "label": "Save to a file", "icon": "file"},
                   {"button": "printkey", "label": "Print the recovery key", "icon": "printer"}]},
        button("next", "Next", True)]},
    "where": {"title": "Save the key as a file", "body": [
        {"tiles": [{"button": "onc", "label": "Documents", "sub": "on Windows (C:)", "icon": "folder"},
                   {"button": "ond", "label": "USB stick (D:)", "sub": "a separate drive", "icon": "usb"}]}]},
    "ready": {"title": "Ready to encrypt drive C:", "body": [
        {"facts": [["Recovery key", "Saved"]]},
        button("start", "Start encrypting", True)]}}

KEY_SAVED = {"saved": True}
BL_BUTTONS = {
    "turnon": [{"if": {"bl": True}, "no": "BitLocker is on for drive C: already."}, {"go": "backup"}],
    "account": [{"set": KEY_SAVED, "say": "A copy of the key is now in the Microsoft account."}],
    "printkey": [{"set": KEY_SAVED, "say": "Printed. Keep the paper away from the computer."}],
    "tofile": [{"go": "where"}],
    "onc": [{"no": "You cannot keep the key on the drive that it unlocks. It would be locked inside. Choose another place."}],
    "ond": [{"set": KEY_SAVED, "go": "backup", "say": "Saved to the USB stick. Keep the stick away from the computer."}],
    "next": [{"if": {"saved": False}, "no": "Save the recovery key first. Without it, you could lose every file."}, {"go": "ready"}],
    "start": [{"set": {"bl": True, "cstate": "On"}, "go": "main", "say": "BitLocker is on."}]}

KEY_CARDS = [
    ("a", "Printout in a drawer at home", "good", "It is away from the laptop and does not need the PC to read it."),
    ("b", "A file on the drive you encrypt", "bad", "The key would be locked inside the drive that it opens."),
    ("c", "Your own Microsoft account", "good", "You can sign in from another device to read it."),
    ("d", "Paper tucked in the laptop bag", "bad", "A thief who takes the bag gets the laptop and the key."),
    ("e", "Note stuck to the screen", "bad", "Anyone near the PC can read it."),
    ("f", "USB stick locked in a cupboard", "good", "It is separate from the PC and kept safe.")]

encrypt = lesson("encrypt-the-drive", "Encrypt the Drive", "Save the recovery key, then lock the drive so that a thief cannot read it.",
    learn("A locked drive", "<p>A Windows password guards the sign-in screen. On its own, it may not protect the files if someone takes the "
          "drive out. <strong>Encryption</strong> scrambles everything on the drive, so that only the right key can turn it back.</p><!--term-->"
          "<p>You met it in Computer Essentials Intermediate, when a hardware change needed a recovery key. Now you will switch it on in the "
          "right order.</p>",
          terms=[term("Encryption", "Scrambling data so that only someone with the key can read it.")],
          image=pic("scrambled-drive.svg", "A drive shows scrambled symbols to a thief and readable files to its owner.")),
    learn("Two names", "<p><strong>Device encryption</strong> is on many PCs, including ones with Windows 11 Home. It often switches itself "
          "on when you set up with a Microsoft, work or school account, and saves the key to that account. With a local account, it does not "
          "start by itself.</p><!--term-->"
          "<p><strong>BitLocker Drive Encryption</strong> lets you choose drives yourself. It is in the Pro, Enterprise and Education "
          "editions, not in Home.</p><!--term-->",
          terms=[term("Device encryption", "A simple form of drive encryption that many PCs have."),
                 term("BitLocker", "The Windows tool that encrypts drives. Its full controls need Pro or higher.")]),
    learn("Where to look", "<p>Sign in as an administrator. Open <strong>Settings</strong>, <strong>Privacy &amp; security</strong>, "
          "<strong>Device encryption</strong>. If there is no such entry, the PC may not support it, or your account is a standard one.</p>"
          "<p>To find out which, open Start, type <strong>System Information</strong>, right-click it and choose <strong>Run as "
          "administrator</strong>. Read the line about <strong>Device Encryption Support</strong>. <strong>Meets prerequisites</strong> "
          "means the PC is ready.</p>"),
    learn("The key comes first", warn("If Windows asks for the recovery key and you do not have it, you cannot get into the drive. The files "
          "are lost for good. Microsoft Support cannot find or remake the key.")
          + "<p>Back up your files. Then save the 48-digit key somewhere separate from the drive. If you use BitLocker, you can make another copy later: open <strong>"
          "Manage BitLocker</strong> and choose <strong>Back up your recovery key</strong>.</p>",
          image=pic("recovery-key-places.svg", "A recovery key kept in a drawer and an online account, but not on the laptop it unlocks.")),
    task("Your turn: encrypt the office PC", "<p>The office PC runs Windows 11 Pro. Press <strong>Turn on BitLocker</strong>. Choose <strong>Save "
         "to a file</strong> and try <strong>Documents</strong> to see what happens. Then choose <strong>USB stick (D:)</strong>. Press "
         "<strong>Next</strong>, then <strong>Start encrypting</strong>.</p>",
         tool("Manage BitLocker", BL_PAGES, {"saved": False, "bl": False, "cstate": "Off"}, icon="lock", buttons=BL_BUTTONS),
         [press("turnon"), press("tofile"), press("ond"), press("next"), press("start")],
         [is_("The recovery key is saved off the drive", "Save the key to the USB stick, the account or paper.", "saved", True),
          is_("BitLocker is on for drive C:", "Press Next, then Start encrypting.", "bl", True)],
         ["Press Turn on BitLocker.", "Choose Save to a file, then USB stick (D:).", "Press Next.", "Press Start encrypting."],
         "Key first, encryption second."),
    task("Your turn: a good place for the key?", "<p>On the sorting board, click, or tap, a card, then a box.</p>",
         board([("good", "A good place"), ("bad", "A bad place")], KEY_CARDS),
         puts([("a", "good"), ("b", "bad"), ("c", "good"), ("d", "bad"), ("e", "bad"), ("f", "good")]),
         sorted_("Ask: could you still read the key if the PC broke or was stolen?"),
         ["Put the drawer printout in A good place.", "Put the file on the drive in A bad place.", "Put the Microsoft account in A good place.",
          "Put the laptop bag paper in A bad place.", "Put the screen note in A bad place.", "Put the cupboard USB stick in A good place."],
         "The key must be safe from thieves and readable without the PC."),
    fill("Finish the sentences.",
         ["[[Encryption]] scrambles the files on a drive.", "Save the recovery [[key]] before you turn it on.",
          "BitLocker Drive Encryption is not in Windows 11 [[Home]]."],
         ["password", "Pro", "Deleting"],
         "Encryption protects the files. The key is your way back in."),
    quiz("There is no Device encryption entry in Settings. What could be the reason?",
         ["You are on a standard account or the PC lacks support", "The drive is too full for Windows to show the entry",
          "The web browser has not been updated for a while", "The screen is too small to list every one of them"],
         "Check your account type, then look in System Information."),
    learn("What you know now", "<p>You can tell the two kinds of encryption apart, find the setting and switch it on in a safe order.</p>",
          remember=["Save the recovery key first.", "Keep it away from the drive.", "No key can mean no files, for good."]),
)

# ---------------------------------------------------------------- 3. The firewall
def profile(title, var):
    return {"title": title, "body": [{"switch": "Microsoft Defender Firewall", "var": var, "cases": (
        [{"if": {"to": False}, "no": "Leave the firewall on. If one app is blocked, allow that app."}]
        + ([{"set": {"pubword": "on"}, "say": "The firewall is on for public networks."}] if var == "pub" else []))},
        {"link": "Back to all networks", "go": "main"}]}


NEEDS = {"if": {"edit": False}, "no": "Press Change settings first."}
FW_PAGES = {
    "main": {"title": "Firewall & network protection", "nav": "Firewall", "body": [
        {"tiles": [{"button": "dom", "label": "Domain network", "sub": "Firewall is on", "icon": "shield"},
                   {"button": "pri", "label": "Private network", "sub": "Firewall is on", "icon": "shield"},
                   {"button": "publ", "label": "Public network (in use)", "sub": "Firewall is {pubword}", "icon": "shield"}]},
        {"link": "Allow an app through firewall", "go": "apps"}]},
    "domp": profile("Domain network", "dom"),
    "prip": profile("Private network", "pri"),
    "pubp": profile("Public network", "pub"),
    "apps": {"title": "Allowed apps", "body": [
        {"p": "Seed Share is a garden app that Tess installed. Ivan reaches it from the sofa, on the home network."},
        button("change", "Change settings"),
        {"switch": "Seed Share: Private", "var": "appp", "cases": [NEEDS, {"set": {"saved": False}}]},
        {"switch": "Seed Share: Public", "var": "appu", "cases": [NEEDS, {"if": {"to": True}, "no": "Public covers places like a café. Strangers there could reach the app. Tick Private only."}]},
        button("ok", "OK", True)]}}
FW_BUTTONS = {
    "dom": [{"go": "domp"}], "pri": [{"go": "prip"}], "publ": [{"go": "pubp"}],
    "change": [{"set": {"edit": True}, "say": "You can change the ticks now."}],
    "ok": [NEEDS, {"if": {"appp": False}, "no": "Seed Share has no tick yet. Switch on Private."},
           {"set": {"saved": True, "edit": False}, "go": "main", "say": "Saved. Seed Share is allowed on private networks."}]}
FW_VARS = {"dom": True, "pri": True, "pub": False, "pubword": "off", "edit": False, "appp": False, "appu": False, "saved": False}

ASK_PAGES = {
    "one": {"title": "The firewall is blocking an app", "body": [
        {"facts": [["App", "Seed Share"], ["Publisher", "Garden Tools Group"]]},
        {"note": "You opened this app yourself a moment ago. You need it at home only."},
        {"switch": "Private networks", "var": "p"},
        {"switch": "Public networks", "var": "u"},
        button("allow", "Allow access", True), button("cancel", "Cancel")]},
    "two": {"title": "The firewall is blocking an app", "body": [
        {"facts": [["App", "qz-service.exe"], ["Publisher", "Unknown"]]},
        {"note": "You did not open anything, and you do not know this name."},
        button("allow2", "Allow access", True), button("cancel2", "Cancel")]},
    "end": {"title": "Done", "body": [{"facts": [["Seed Share", "Allowed on private networks"], ["qz-service.exe", "Still blocked"]]}]}}
ASK_BUTTONS = {
    "allow": [{"if": {"p": False}, "no": "Switch on Private networks, or the app cannot work at home."},
              {"if": {"u": True}, "no": "Switch off Public networks. You only need this app at home."},
              {"set": {"first": "allowed"}, "go": "two", "say": "Allowed at home. Another question has appeared."}],
    "cancel": [{"no": "Seed Share would stay blocked. You know this app and need it at home."}],
    "allow2": [{"no": "You do not know this app, so do not let it in. Choose Cancel."}],
    "cancel2": [{"set": {"second": "cancelled"}, "go": "end", "say": "It stays blocked. Scan the PC with Windows Security next."}]}

firewall = lesson("the-firewall", "The Firewall", "Keep the firewall on, and let through only the apps that you know.",
    learn("A guard at the door", "<p>A <strong>firewall</strong> watches the network connections of your PC and blocks the ones that it has "
          "not been told to allow. It helps to stop other computers from reaching yours without permission.</p><!--term-->"
          "<p>Windows has one built in, called <strong>Microsoft Defender Firewall</strong>. It works beside your antivirus. It does not "
          "replace it, and it cannot stop you from opening a bad file.</p>",
          terms=[term("Firewall", "Software that blocks network connections that are not allowed.")],
          image=pic("firewall-wall.svg", "A wall between the internet and a PC, with one gate open for one app.")),
    learn("Three network types", "<p>Open <strong>Windows Security</strong>, then <strong>Firewall &amp; network protection</strong>. You will "
          "see <strong>Domain network</strong>, <strong>Private network</strong> and <strong>Public network</strong>. A domain is a network "
          "run by a work or school. The page shows which one is in use.</p>"
          "<p>Each one has its own on and off switch. A ticked box called <strong>Incoming connections</strong> blocks everything coming in, "
          "even for allowed apps.</p>"),
    learn("Allow one app, keep the wall", warn("Never switch the firewall off to make an app work. Your PC would be much easier to attack.")
          + "<p>Choose <strong>Allow an app through firewall</strong>, then <strong>Change settings</strong>, tick the app and press <strong>OK"
          "</strong>. Tick <strong>Private</strong> only, if you need it at home. When you no longer need it, take the tick off.</p>"
          "<p>Opening a <strong>port</strong>, a numbered doorway, is riskier, because it stays open until you close it.</p><!--term-->",
          terms=[term("Port", "A numbered doorway that network traffic uses.")]),
    task("Your turn: put the wall back", "<p>Someone switched off the firewall for public networks. Press <strong>Public network</strong> and "
         "switch on <strong>Microsoft Defender Firewall</strong>. Choose <strong>Back to all networks</strong>, then <strong>Allow an app "
         "through firewall</strong>. Press <strong>Change settings</strong>, switch on <strong>Seed Share: Private</strong> and press <strong>OK</strong>.</p>",
         tool("Windows Security", FW_PAGES, FW_VARS, icon="shield", buttons=FW_BUTTONS),
         [press("publ"), on("pub"), go("main"), go("apps"), press("change"), on("appp"), press("ok")],
         [is_("The public network firewall is on", "Press Public network and switch the firewall on.", "pub", True),
          is_("Seed Share is allowed on private networks", "Press Change settings, then switch on Seed Share: Private.", "appp", True),
          is_("The change is saved", "Press OK on the Allowed apps page.", "saved", True)],
         ["Press Public network.", "Switch on Microsoft Defender Firewall.", "Choose Back to all networks.",
          "Choose Allow an app through firewall.", "Press Change settings.", "Switch on Seed Share: Private.", "Press OK."],
         "Fix the switch first, then allow the one app."),
    task("Your turn: two apps at the door", "<p>Windows may ask you when an app is first blocked. For the first question, set <strong>Private "
         "networks</strong> and <strong>Public networks</strong> as you need them, then press <strong>Allow access</strong>. For the second, "
         "choose <strong>Allow access</strong> or <strong>Cancel</strong>.</p>",
         tool("Windows Security", ASK_PAGES, {"p": False, "u": True, "first": "", "second": ""}, icon="shield", buttons=ASK_BUTTONS),
         [on("p"), on("u", False), press("allow"), press("cancel2")],
         [is_("Seed Share is allowed at home only", "Private on, Public off, then Allow access.", "first", "allowed"),
          is_("The unknown app stays blocked", "For the app you do not know, press Cancel.", "second", "cancelled")],
         ["Switch on Private networks.", "Switch off Public networks.", "Press Allow access.", "Press Cancel."],
         "Do you know the app, and did you start it?"),
    quiz("An app cannot connect and you think the firewall is blocking it. What should you do?",
         ["Allow that one app, if you know and trust it", "Turn the whole firewall off until you finish", "Open every port so that nothing gets blocked",
          "Switch your network to Public and try again"],
         "Change as little as you can. The rest of the PC stays guarded."),
    quiz("Why is opening a port riskier than allowing one app?",
         ["The doorway stays open until somebody closes it", "The port deletes files whenever it is in use", "The app can no longer be updated after that",
          "The port turns the antivirus off without asking"],
         "An open port waits for traffic all the time. Close it when the job is done."),
    learn("What you know now", "<p>You can find the three network types, keep the firewall on and let one trusted app through.</p>",
          remember=["Never switch the firewall off.", "Allow only apps that you know.", "Choose Private unless you truly need Public."]),
)

# ---------------------------------------------------------------- 4. File permissions
def folder_page(folder, me, friend, prefix=""):
    """The Security tab of a folder: me keeps Full control, Everyone goes, friend gets Read."""
    row, edit = prefix + "row", prefix + "edit"
    who = {row: "friend", edit: True}
    return {"title": "Security: " + folder, "body": [
        {"table": ["Group or user names", "Allowed"], "pick": row, "rows": [
            {"id": "me", "cells": [me, "Full control"], "icon": "user"},
            {"id": "system", "cells": ["SYSTEM", "Full control"], "icon": "gear"},
            {"id": "all", "cells": ["Everyone", "Full control"], "icon": "globe", "when": {prefix + "all": True}},
            {"id": "friend", "cells": [friend, "{" + prefix + "rights}"], "icon": "user", "when": {prefix + "added": True}}]},
        button(prefix + "editb", "Edit", True),
        button(prefix + "add", "Add", when={edit: True}),
        button(prefix + "remove", "Remove", when={edit: True}),
        {"switch": friend + ": Full control", "var": prefix + "ff", "when": who, "cases": [
            {"if": {"to": True}, "no": f"Full control would let {friend} change who gets in. {friend} only needs to read."}]},
        {"switch": friend + ": Modify", "var": prefix + "fm", "when": who, "cases": [
            {"if": {"to": True}, "no": f"Modify would let {friend} change and delete files. {friend} only needs to read."}]},
        {"switch": friend + ": Read", "var": prefix + "fr", "when": who, "cases": [
            {"if": {"to": True}, "set": {prefix + "rights": "Read", prefix + "done": False}},
            {"set": {prefix + "rights": "Nothing yet", prefix + "done": False}}]},
        button(prefix + "apply", "Apply", True, when={edit: True})]}


def folder_buttons(me, friend, prefix="", page="main", addpage="addp"):
    row = prefix + "row"
    return {
        prefix + "editb": [{"set": {prefix + "edit": True}, "say": "You can change the list now."}],
        prefix + "add": [{"if": {prefix + "added": True}, "no": f"{friend} is in the list already."}, {"go": addpage}],
        prefix + "addme": [{"set": {prefix + "added": True, row: "friend"}, "go": page, "say": f"{friend} is in the list. Now choose what {friend} may do."}],
        prefix + "remove": [{"if": {row: ""}, "no": "Select a name in the list first."},
                            {"if": {row: "me"}, "no": f"Removing {me} could lock {me} out of the folder."},
                            {"if": {row: "system"}, "no": "SYSTEM is Windows itself. Leave it."},
                            {"if": {row: "friend"}, "no": f"{friend} is meant to read this folder."},
                            {"set": {prefix + "all": False, row: "", prefix + "done": False}, "say": "Everyone has been removed."}],
        prefix + "apply": [{"if": {prefix + "all": True}, "no": "Everyone still has Full control. Select it and press Remove."},
                           {"if": {prefix + "fr": False}, "no": f"{friend} cannot read the folder yet. Add {friend} and switch on Read."},
                           {"set": {prefix + "done": True, prefix + "edit": False, row: ""}, "say": "The new permissions are saved."}]}


def folder_vars(prefix=""):
    return {prefix + k: v for k, v in {"row": "", "edit": False, "all": True, "added": False, "rights": "Nothing yet",
                                       "ff": False, "fm": False, "fr": False, "done": False}.items()}


def add_page(friend, prefix=""):
    return {"title": "Add a user", "body": [{"tiles": [{"button": prefix + "addme", "label": friend, "icon": "user"}]}]}


RIGHT_CARDS = [
    ("a", "Has Read. Tries to open a file", "yes", "Read lets you see what is in it."),
    ("b", "Has Read. Tries to delete a file", "no", "Read does not include deleting."),
    ("c", "Has Modify. Tries to edit a file", "yes", "Modify allows reading, writing and deleting."),
    ("d", "Has Modify. Tries to change permissions", "no", "Changing permissions needs Full control, or being the owner."),
    ("e", "Own Deny and own Allow to read", "no", "A Deny set on the item itself beats an Allow set there."),
    ("f", "Inherited Deny, own Allow to read", "yes", "An Allow set on the item itself beats a Deny that came from above.")]

permissions = lesson("file-permissions", "File Permissions", "Decide who may read, change or control a folder.",
    learn("Who may do what?", "<p>On a Windows drive, each file and folder has a list of who may do what. These are its <strong>permissions"
          "</strong>.</p><!--term-->"
          + table(["Permission", "What it allows"], ["Read", "Open and look"], ["Modify", "Read, change and delete"],
                  ["Full control", "All of that, plus changing permissions and ownership"])
          + "<p>There are also <strong>Write</strong>, <strong>Read &amp; execute</strong> and, for folders, <strong>List folder contents"
          "</strong>.</p>",
          terms=[term("Permissions", "The rules that say who may use a file or folder, and how.")]),
    learn("The Security tab", "<p>Right-click a file or folder, choose <strong>Properties</strong>, then open the <strong>Security</strong> "
          "tab. The top box lists people and groups. The lower box shows what the selected one may do.</p>"
          "<p>The <strong>owner</strong>, or anyone with Full control, can change the list. If a person belongs to several groups, the "
          "permissions add up. Read from one and Modify from another gives Modify.</p><!--term-->",
          terms=[term("Owner", "The account that a file or folder belongs to. It may change the permissions.")]),
    learn("Passed down from above", "<p>A new file normally takes the permissions of the folder around it. This is called <strong>inheritance"
          "</strong>. Change the folder, and the things inside usually change too.</p><!--term-->"
          "<p>Full control on a folder also lets a person delete the files inside, whatever each file says. Inheritance can be turned off, "
          "but that needs great care.</p>",
          terms=[term("Inheritance", "Permissions passing from a folder down to what is inside it.")],
          image=pic("inherited-permissions.svg", "A folder passes its permissions down to two files inside it.")),
    learn("Allow and Deny", "<p>A rule can <strong>Allow</strong> or <strong>Deny</strong>. When both are set on the item itself, Deny wins."
          "</p>"
          "<p>A rule that came down from a parent folder is weaker. An Allow set on the file itself beats a Deny that was inherited. So do "
          "not use Deny unless you need it. Taking away an Allow is often clearer and easier to undo.</p>"),
    task("Your turn: allowed or refused?", "<p>Each card shows what a person has and what they try. Click, or tap, a card, then a box.</p>",
         board([("yes", "Allowed"), ("no", "Refused")], RIGHT_CARDS),
         puts([("a", "yes"), ("b", "no"), ("c", "yes"), ("d", "no"), ("e", "no"), ("f", "yes")]),
         sorted_(),
         ["Put the open a file card in Allowed.", "Put the delete card in Refused.", "Put the edit card in Allowed.",
          "Put the change permissions card in Refused.", "Put the own Deny card in Refused.", "Put the inherited Deny card in Allowed."],
         "Check the table, and ask where each rule was set."),
    learn("Practise in a safe place", warn("Practise only on a new folder with a test file in it. Never change permissions or ownership on "
          "the C: drive itself, the Windows or Program Files folders, or another person's files. A mistake can lock you out.")
          + "<p>On a PC that is not yours, work with an adult, and back up first. Write down what the list showed before you change it, so "
          "that you can put it back.</p>"),
    task("Your turn: lock the test folder", "<p>Tess made a test folder. Ivan should read it, and Everyone should not have it. Press <strong>"
         "Edit</strong>, then <strong>Add</strong> and <strong>Ivan</strong>. Switch on <strong>Ivan: Read</strong>. Select <strong>Everyone"
         "</strong>, press <strong>Remove</strong>, then <strong>Apply</strong>.</p>",
         tool("Seed records Properties", {"main": folder_page("Seed records", "Tess", "Ivan"), "addp": add_page("Ivan")}, folder_vars(),
              icon="folder", buttons=folder_buttons("Tess", "Ivan")),
         [press("editb"), press("add"), press("addme"), on("fr"), pick("row", "all"), press("remove"), press("apply")],
         [is_("Ivan may read the folder", "Press Add, choose Ivan and switch on Ivan: Read.", "fr", True),
          is_("Everyone has been removed", "Select Everyone and press Remove.", "all", False),
          is_("The new permissions are saved", "Press Apply.", "done", True)],
         ["Press Edit.", "Press Add, then Ivan.", "Switch on Ivan: Read.", "Select Everyone.", "Press Remove.", "Press Apply."],
         "Give the smallest right that does the job."),
    quiz("Ivan has to read a folder but must not change it. Which permission fits?",
         ["Read, because it lets him look and no more", "Modify, because it includes reading the files", "Full control, so that nothing can go wrong",
          "Deny, so that the folder cannot be changed"],
         "Give only what the job needs."),
    quiz("A file has an inherited Deny and its own Allow for the same person. What happens?",
         ["The person is allowed, because the own rule wins", "The person is refused, because Deny always wins",
          "Windows deletes both rules and then asks again", "The file is locked for every account on the PC"],
         "A rule set on the item itself beats one passed down from above."),
    learn("What you know now", "<p>You can read the Security tab, choose a sensible permission and explain inheritance.</p>",
          remember=["Give the least that is needed.", "Folders pass permissions down.", "Own Allow beats an inherited Deny.",
                    "Never change system folders."]),
)

# ---------------------------------------------------------------- 5. Remote help
QA_PAGES = {
    "start": {"title": "Get help", "body": [
        {"note": "On the phone, Tess says: my code is 482 913."},
        {"input": "Code from assistant", "var": "code", "save": "Submit", "cases": [
            {"if": {"to": {"in": ["482913", "482 913", "482-913"]}}, "go": "share"},
            {"no": "That code does not match. Check the six numbers that Tess read out."}]}]},
    "share": {"title": "Screen sharing", "body": [
        {"p": "Your helper will be able to see your screen. Allow this?"}, button("see", "Allow", True)]},
    "watch": {"title": "Tess can see your screen", "body": [
        {"note": "Tess asks for full control, to fix your printer setting."}, button("full", "Allow", True), button("leave", "Leave")]},
    "control": {"title": "Tess has full control", "body": [
        {"note": "The printer works now. Take back control, then end the session."},
        button("back", "Cancel control", True), button("leave", "Leave")]},
    "after": {"title": "Tess can see your screen", "body": [
        {"note": "You have the control back. Tess can still see the screen."}, button("leave", "Leave", True)]},
    "end": {"title": "Session ended", "body": [{"facts": [["Your helper", "Can no longer see your screen"]]}]}}
QA_BUTTONS = {
    "see": [{"set": {"seen": True}, "go": "watch"}],
    "full": [{"set": {"helped": True}, "go": "control"}],
    "back": [{"go": "after"}],
    "leave": [{"if": {"helped": False}, "no": "Tess has not fixed the printer yet. Press Allow first."},
              {"set": {"ended": True}, "go": "end"}]}

CALL_CARDS = [
    ("a", "You phoned Tess and she gave a code", "go", "You chose the helper and you know who it is."),
    ("b", "A caller says your PC is infected", "no", "You did not ask for the call. Hang up."),
    ("c", "A pop-up gives a number to ring", "no", "Do not ring it. Close the page."),
    ("d", "You contacted Microsoft Support yourself", "go", "You started the contact through their real service."),
    ("e", "An email asks you to install a remote tool", "no", "An unexpected request to get in is a warning sign."),
    ("f", "A stranger wants your banking screen", "no", "Never show that to a caller. End the call.")]

remote = lesson("remote-help", "Something Went Wrong? Remote Help", "Get help across the internet, and keep strangers out.",
    learn("Quick Assist", "<p>Sometimes a helper needs to see your screen. <strong>Quick Assist</strong> is a Windows app for this. Open "
          "Start and type <strong>Quick Assist</strong>, or press <strong>Ctrl</strong> + <strong>Windows key</strong> + <strong>Q</strong>. "
          "If it is missing, get it from the Microsoft Store.</p><!--term-->"
          "<p>The helper chooses <strong>Help someone</strong> and gets a 6-digit code to give to you.</p>",
          terms=[term("Quick Assist", "A Windows app that lets a person you trust see, or control, your screen.")]),
    learn("What you say yes to", "<p>You type the code into <strong>Code from assistant</strong>, press <strong>Submit</strong> and then "
          "<strong>Allow</strong>. Now your helper can see your screen.</p>"
          "<p>Full control is a second, separate question. Choose <strong>Allow</strong> only if the helper needs to use your mouse and "
          "keyboard. <strong>Cancel control</strong> takes it back. <strong>Leave</strong> ends the session.</p>"),
    learn("Who started it?", warn("Never let in someone who contacted you. They could see everything on your screen and, if you allow it, "
          "control your PC.")
          + "<p>Get help only from people you trust, after you have contacted them yourself. For Microsoft, that means only if you contacted "
          "Microsoft Support. Before you start, close private windows such as email and banking.</p>",
          image=pic("who-called-whom.svg", "A call you made to a friend is safe, and a call from a stranger should be ended.")),
    task("Your turn: get help from Tess", "<p>Ivan's printer will not work, so Ivan has phoned Tess. You work the keyboard for Ivan. Type the code into <strong>Code from "
         "assistant</strong> and press <strong>Submit</strong>. Press <strong>Allow</strong> to share the screen, and <strong>Allow</strong> again for full "
         "control. When the printer works, press <strong>Cancel control</strong>, then <strong>Leave</strong>.</p>",
         tool("Quick Assist", QA_PAGES, {"code": "", "seen": False, "helped": False, "ended": False}, icon="screen", buttons=QA_BUTTONS),
         [("type", {"var": "code", "text": "482913"}), press("see"), press("full"), press("back"), press("leave")],
         [is_("Tess could fix the printer", "Type the code, then press Allow both times.", "helped", True),
          is_("The session has ended", "Press Leave when the job is done.", "ended", True)],
         ["Type 482913 and press Submit.", "Press Allow.", "Press Allow again.", "Press Cancel control.", "Press Leave."],
         "The code is on the screen, in the note about the phone call."),
    task("Your turn: let them in or not?", "<p>On the sorting board, click, or tap, a card, then a box.</p>",
         board([("go", "Go ahead"), ("no", "Refuse")], CALL_CARDS),
         puts([("a", "go"), ("b", "no"), ("c", "no"), ("d", "go"), ("e", "no"), ("f", "no")]),
         sorted_("Ask who started the contact."),
         ["Put the Tess card in Go ahead.", "Put the infected PC call in Refuse.", "Put the pop-up card in Refuse.",
          "Put the Microsoft Support card in Go ahead.", "Put the email card in Refuse.", "Put the banking card in Refuse."],
         "If they came to you, refuse."),
    learn("If a stranger got in", "<p>Stay calm and act at once. Press <strong>Leave</strong>, or disconnect from the internet. Uninstall "
          "anything they asked you to install. Then run a scan with Windows Security.</p>"
          "<p>Use a different, clean device to change your passwords. If you showed bank details or paid money, call your bank on a number "
          "that you know is real. Tell an adult. It is not your fault that someone tricked you.</p>"),
    learn("Remote Desktop", "<p><strong>Remote Desktop</strong> lets you use your own PC from another device. The PC being controlled needs "
          "Windows 11 Pro. The device you connect from can run Home.</p><!--term-->"
          "<p>Check your edition under <strong>Settings</strong>, <strong>System</strong>, <strong>About</strong>. On Pro, switch it on under "
          "<strong>Settings</strong>, <strong>System</strong>, <strong>Remote Desktop</strong>, then <strong>Confirm</strong>. Switch it off "
          "when you do not need it.</p>",
          terms=[term("Remote Desktop", "A way to use one of your PCs from another device.")]),
    quiz("Someone rings and says your computer has a virus. What should you do?",
         ["Hang up and do not let them into your PC", "Read them the code so that they can check it", "Let them in but watch the screen carefully",
          "Ask them to prove it by opening your files"],
         "A call that you did not ask for is a common trick."),
    quiz("Your helper has finished. How do you end the Quick Assist session?",
         ["Press Leave in the Quick Assist window", "Turn the screen brightness down to zero", "Minimise the window and carry on working",
          "Put the telephone down and wait a while"],
         "Leave ends the session. Hanging up the phone does not."),
    learn("What you know now", "<p>You can get help with Quick Assist, refuse strangers and act quickly if one gets in.</p>",
          remember=["Only let in people you contacted.", "Full control is a separate Allow.", "Press Leave when you finish.",
                    "Change passwords on a clean device."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
PROJECT_PAGES = {
    "main": {"title": "Other users", "nav": "Accounts", "body": [
        {"table": ["Account", "Type"], "pick": "row", "rows": [{"id": "ivan", "cells": ["Ivan", "{kindnow}"], "icon": "user"}]},
        button("change", "Change account type", True)]},
    "type": {"title": "Change account type", "body": [
        {"choice": "Account type", "var": "kind", "options": [["Administrator", "Administrator"], ["Standard User", "Standard User"]]},
        button("ok", "OK", True)]},
    "fw": {"title": "Firewall: Public network", "nav": "Firewall", "body": [
        {"switch": "Microsoft Defender Firewall", "var": "pub", "cases": [{"if": {"to": False}, "no": "Leave the firewall on."}, {}]}]},
    "bl": {**BL_PAGES["main"], "nav": "BitLocker"},
    "backup": BL_PAGES["backup"], "where": BL_PAGES["where"], "ready": BL_PAGES["ready"],
    "folder": {**folder_page("Garden accounts", "Ivan", "Tess", "p"), "nav": "Folder"},
    "addp": add_page("Tess", "p"),
    "phone": {"title": "Phone call", "nav": "Phone", "body": [
        {"note": "A caller you do not know says this laptop has a virus and asks you to open Quick Assist."},
        {"facts": [["Call", "{call}"]]},
        button("hang", "Hang up", True), button("qa", "Open Quick Assist")]}}

PROJECT_BUTTONS = {
    "change": [{"if": {"row": ""}, "no": "Select Ivan in the list first."}, {"set": {"kind": ""}, "go": "type"}],
    "ok": [{"if": {"kind": ""}, "no": "Choose an account type first."},
           {"if": {"kind": "Administrator"}, "no": "Ivan's daily account should be a standard one."},
           {"set": {"kindnow": "Standard User", "row": ""}, "go": "main", "say": "Ivan now has a standard account."}],
    **BL_BUTTONS,
    "start": [{"set": {"bl": True, "cstate": "On"}, "go": "bl", "say": "BitLocker is on."}],
    **folder_buttons("Ivan", "Tess", "p", "folder"),
    "hang": [{"set": {"call": "Ended"}, "say": "You hung up. That was the right choice."}],
    "qa": [{"no": "Do not let in someone who rang you. End the call."}]}

PROJECT_VARS = {"row": "", "kind": "", "kindnow": "Administrator", "pub": False, "saved": False, "bl": False, "cstate": "Off",
                **folder_vars("p"), "call": "Waiting"}

final = lesson("computer-3-section-3-quiz-and-project", "Section 3 Quiz and Project", "Test what you know, then lock down Ivan's laptop.",
    quiz("Which account is the better choice for everyday work?",
         ["A standard account, with an administrator spare", "An administrator account with no password set", "One shared administrator for everybody",
          "A guest account that was made by a stranger"],
         "A standard account has less power if something goes wrong."),
    quiz("What must you do before you switch on BitLocker?",
         ["Save the recovery key away from the drive", "Delete the old files to make more free space", "Switch the firewall off for a short time",
          "Change the account to the Public profile"],
         "Without the key, a locked drive cannot be opened."),
    quiz("An app that you do not know asks to get through the firewall. What do you choose?",
         ["Cancel, so that it stays blocked for now", "Allow it on private and public networks", "Allow it on public networks and nowhere else",
          "Turn the firewall off so it stops asking"],
         "Never allow an app that you do not recognise."),
    quiz("Which permission lets someone change who may use a folder?",
         ["Full control, which includes that right", "Read, because it shows the whole list", "Modify, because it allows deleting files",
          "Write, because it adds new items to it"],
         "Changing permissions needs Full control, or being the owner."),
    quiz("Who is it safe to let in with Quick Assist?",
         ["A person you trust and contacted yourself", "A caller who knows your name and address", "The sender of an urgent warning email",
          "The number shown on a flashing pop-up"],
         "You should be the one who starts the contact."),
    task("Project: lock down Ivan's laptop", "<p>You are signed in as <strong>Garden Admin</strong>, a spare administrator. Use the side list.</p>"
         + steps("<strong>Accounts</strong>: make Ivan a <strong>Standard User</strong>.",
                 "<strong>Firewall</strong>: switch it on.",
                 "<strong>BitLocker</strong>: save the recovery key to the USB stick, then encrypt C:.",
                 "<strong>Folder</strong>: remove Everyone, and let Tess <strong>Read</strong> only. Apply.",
                 "<strong>Phone</strong>: deal with the call."),
         tool("Ivan's laptop", PROJECT_PAGES, PROJECT_VARS, icon="lock", buttons=PROJECT_BUTTONS),
         [pick("row", "ivan"), press("change"), choose("kind", "Standard User"), press("ok"),
          go("fw"), on("pub"), go("bl"), press("turnon"), press("tofile"), press("ond"), press("next"), press("start"),
          go("folder"), press("peditb"), press("padd"), press("paddme"), on("pfr"), pick("prow", "all"), press("premove"), press("papply"),
          go("phone"), press("hang")],
         [is_("Ivan has a standard account", "On Accounts, change Ivan to Standard User.", "kindnow", "Standard User"),
          is_("The firewall is on", "Open Firewall and switch it on.", "pub", True),
          is_("The recovery key is saved", "On BitLocker, save the key to the USB stick.", "saved", True),
          is_("Drive C: is encrypted", "Press Next, then Start encrypting.", "bl", True),
          is_("Everyone is off the folder", "On Folder, select Everyone and press Remove.", "pall", False),
          is_("Tess may read the folder", "Add Tess and switch on Tess: Read.", "pfr", True),
          is_("The permissions are saved", "Press Apply on the Folder page.", "pdone", True),
          is_("The stranger's call is over", "On Phone, press Hang up.", "call", "Ended")],
         ["On Accounts, select Ivan, choose Change account type, Standard User, OK.", "On Firewall, switch it on.",
          "On BitLocker, press Turn on BitLocker.", "Choose Save to a file, then USB stick (D:).", "Press Next, then Start encrypting.",
          "On Folder, press Edit, Add, Tess, and switch on Tess: Read.", "Select Everyone, press Remove, then Apply.", "On Phone, press Hang up."],
         "Work down the list, one job at a time.", project=True),
    learn("What you know now", "<p>You can set up safer accounts, encrypt a drive, guard it with the firewall, set folder permissions and "
          "accept help only from the right people. To practise typing commands, try the <a href=\"../cmd-course/index.html\">Command Prompt "
          "Basic course</a>.</p>",
          remember=["Use the least power that does the job.", "Save the recovery key first.", "Keep the firewall on.",
                    "Let in only people you contacted."]),
)

L = [accounts, encrypt, firewall, permissions, remote, final]

if __name__ == "__main__":
    write(3, L)
