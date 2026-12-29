"""Computer Essentials Intermediate, Section 8: Find and Fix (the last section). See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section: file name in images/computer-course-2/ -> drawing brief. Own drawings only, 640x480, text 20px or more.
PICTURES = {
    "change-one-thing.svg": "Four steps in a loop: read the message, change one thing, test it, keep or undo.",
    "driver-in-the-middle.svg": "A driver sits between Windows and a printer and passes messages between them.",
    "safe-mode-few-parts.svg": "Two PCs: a normal start with many apps and drivers, and Safe Mode with only a few.",
    "key-before-trouble.svg": "A 48-digit recovery key on paper, with a phone and a lock.",
    "smallest-repair-first.svg": "A staircase of repairs from the gentlest at the bottom to the strongest at the top.",
    "restore-point-timeline.svg": "A line of days with a flag at a restore point and a curved arrow back to it.",
    "ivans-two-problems.svg": "Ivan's PC with a slow clock and a crossed-out speaker.",
    "section-8": "Section picture, 480x340: a laptop with a magnifying glass, a spanner and a notepad on a garden bench.",
}


def tool(title, pages, vars, buttons=None, icon="tools", **more):
    """A step's "win" for the tool activity."""
    return {"lab": "tool", "title": title, "icon": icon, "vars": vars, "pages": pages, "buttons": buttons or {}, **more}


def press(i):
    return ("press", {"id": i})


def go(p):
    return ("go", {"page": p})


def pick(var, to):
    return ("pick", {"var": var, "to": to})


def choose(var, to):
    return ("choose", {"var": var, "to": to})


def typed(var, text):
    return ("type", {"var": var, "text": text})


def turn(var, on=True):
    return ("turn", {"var": var, "on": on})


def v(name, label, fail, **more):
    return check("is", label, fail, what="v." + name, **more)


KEY_WARN = ("Find your BitLocker recovery key before you try Safe Mode or any recovery tool. Back up your files first. "
            "If the PC is not yours, work with an adult.")

# ---------------------------------------------------------------- 1. A method that works
PRINTER = tool("Printer help", {
    "message": {"title": "A message on the screen", "nav": "Message", "body": [
        {"warn": "Printer is offline."},
        {"p": "Copy the message first, then look at the printer."},
        {"input": "Copy the exact message here", "var": "note", "cases": [
            {"if": {"to": {"has": "printer is offline"}}, "say": "Saved. Now you have the exact words."},
            {"no": "Copy all three words of the message: Printer is offline."}]},
    ]},
    "printer": {"title": "The printer", "nav": "Printer", "body": [
        {"facts": [["Power light", "On"], ["Paper tray", "Paper inside"], ["USB cable at the PC", "{plug}"]]},
        {"switch": "USB cable pushed in", "var": "cable", "cases": [
            {"if": {"to": True}, "set": {"plug": "Pushed in firmly"}, "say": "You pushed the cable in. Now test it."},
            {"set": {"plug": "Hanging loose"}}]},
        {"button": "test", "label": "Print a test page", "primary": True, "icon": "printer"},
        {"p": "Result: {result}"},
    ]},
    "ideas": {"title": "Other ideas", "nav": "Other ideas", "body": [
        {"button": "three", "label": "Change three settings at once"},
        {"button": "updater", "label": "Get a driver updater app"},
        {"button": "new", "label": "Buy a new printer"},
    ]},
}, {"note": "", "cable": False, "plug": "Hanging loose", "result": "Not tested yet", "printed": False}, {
    "test": [{"if": {"note": ""}, "no": "Copy the exact message on the Message page first. A test can change what you see."},
             {"if": {"cable": True}, "set": {"printed": True, "result": "The test page printed"}, "say": "The page came out. The loose cable was the cause."},
             {"set": {"result": "Nothing printed. Printer is offline."}, "say": "Still offline. Look at the facts and change one thing."}],
    "three": [{"no": "Then you would not know which change helped. Change one thing, then test."}],
    "updater": [{"no": "Do not use driver updater apps. Get drivers from Windows Update or the maker."}],
    "new": [{"no": "Too soon. Check the cheap, simple causes first, such as cables."}],
}, icon="printer")

method = lesson("a-method-that-works", "A Method That Works", "Track down a fault calmly, one change at a time.",
    learn("A fault is a clue", "<p>A <strong>fault</strong> is something that has stopped working as it should. Ivan's printer printed on "
          "Monday and will not print today. Before you touch anything, ask one question: <strong>what changed?</strong></p><!--term-->"
          "<p>A new app, an update, a moved cable or a new password can all be the answer. Ask when it last worked, and what happened "
          "since then.</p>",
          terms=[term("Fault", "Something that has stopped working as it should.")]),
    learn("Read and copy the message", "<p>Many faults come with an <strong>error message</strong>, which is the PC's own note about what "
          "is wrong. Copy it exactly, with any code of letters and numbers. A photo of the screen works well.</p><!--term-->"
          "<p>The exact words help you search for help, and help someone else understand the problem without seeing it.</p>",
          terms=[term("Error message", "Words or a code on the screen that tell you what went wrong.")]),
    learn("Check the simple things", "<p>Look for simple causes first:</p>"
          + bullets("Is it switched on and charged?", "Are the power and other cables pushed in?", "Is Wi-Fi on?",
                    "Is the sound turned up, and not muted?")
          + "<p>Then save your work and restart. A restart often clears a temporary error. If Windows offers <strong>Update and "
          "restart</strong>, it also finishes waiting updates.</p>"),
    learn("Change one thing, then test", "<p>Make <strong>one</strong> change. Try the job again. If the fault is still there, undo that "
          "change if it did not help, and try the next idea.</p>"
          "<p>If you change three things and the fault goes, you will not know which one fixed it. You might also have added a new problem "
          "without noticing.</p>",
          image=pic("change-one-thing.svg", "A loop of four steps: read the message, change one thing, test, then keep or undo.")),
    task("Your turn: the printer is offline", "<p>Ivan's printer will not print. On <strong>Message</strong>, copy the message into the box "
         "and click, or tap, <strong>Save</strong>. Then open <strong>Printer</strong> and choose <strong>Print a test page</strong>. Read "
         "the facts, change one thing with <strong>USB cable pushed in</strong>, and choose <strong>Print a test page</strong> again.</p>",
         PRINTER,
         [typed("note", "Printer is offline"), go("printer"), press("test"), turn("cable"), press("test")],
         [v("note", "The exact message is written down", "On the Message page, type Printer is offline and choose Save.", has="printer is offline"),
          v("cable", "The cause is put right", "Look at the facts about the printer. One of them is not as it should be.", is_=True),
          v("printed", "A test page has printed", "After your change, choose Print a test page.", is_=True)],
         ["Type Printer is offline in the box and choose Save.", "Open Printer.", "Choose Print a test page.", "Switch on USB cable pushed in.",
          "Choose Print a test page again."],
         "The power light is on and there is paper. What is left?"),
    quiz("You change one setting and the fault is still there. What should you do next?",
         ["Undo it if it did not help, then try one more idea", "Change several more settings all at the same time", "Keep the change and delete the printer driver",
          "Stop testing and assume that the printer is broken"],
         "One change at a time shows what works, and undoing useless changes keeps new problems away."),
    learn("Built-in help", "<p>Windows has <strong>troubleshooters</strong>, small tools that check for common problems. Find them in "
          "<strong>Settings</strong>, <strong>System</strong>, <strong>Troubleshoot</strong>, <strong>Other troubleshooters</strong>.</p><!--term-->"
          "<p>Try gentle fixes before strong ones. On a work or school PC, ask the IT department. They may have rules, and they may already "
          "know about the fault.</p>",
          terms=[term("Troubleshooter", "A Windows tool that looks for a common problem and tries to fix it.")]),
    fill("Complete Tess's fault-finding card.",
         ["Ask what [[changed]].", "Copy the [[exact]] error message.", "Change [[one]] thing, then test."],
         ["every", "shortest", "broke"],
         "Find the change, keep the message, and alter one thing at a time."),
    learn("What you know now", "<p>You have a method you can use on almost any fault. It works for sound, printers, Wi-Fi and apps. When you "
          "are stuck, write down what you tried and what happened. Your notes help the next person, and they help you too.</p>",
          remember=["Ask what changed.", "Copy the exact message.", "Check the simple things and restart.", "Change one thing, then test."]),
)

# ---------------------------------------------------------------- 2. Drivers
DEV_HEAD = ["Devices on this PC"]


def dm_rows(cam_bad=True):
    cam = [{"id": "cam", "cells": ["Garden webcam"], "indent": 1, "icon": "warn", "when": {"cam": "bad"}},
           {"id": "cam", "cells": ["Garden webcam"], "indent": 1, "icon": "chip", "when": {"cam": "ok"}}]
    return [{"id": "h1", "cells": ["Cameras"]}, *cam,
            {"id": "h2", "cells": ["Keyboards"]}, {"id": "key", "cells": ["Standard keyboard"], "indent": 1, "icon": "chip"},
            {"id": "h3", "cells": ["Network adapters"]}, {"id": "net", "cells": ["Wi-Fi adapter"], "indent": 1, "icon": "wifi"}]


UPDATE = tool("Device Manager", {
    "main": {"title": "Device Manager", "body": [
        {"p": "Choose a device, then an action."},
        {"table": DEV_HEAD, "rows": dm_rows(), "pick": "dev"},
        {"button": "update", "label": "Update driver", "primary": True},
        {"button": "remove", "label": "Uninstall device"},
    ]},
    "search": {"title": "Update drivers: Garden webcam", "body": [
        {"tiles": [{"button": "auto", "label": "Search automatically for drivers", "icon": "globe"},
                   {"button": "browse", "label": "Browse my computer for drivers", "icon": "folder"},
                   {"button": "site", "label": "Free driver download website", "icon": "warn"}]},
    ]},
}, {"dev": "", "cam": "bad"}, {
    "update": [{"if": {"dev": ""}, "no": "Choose a device in the list first."},
               {"if": {"dev": "cam", "cam": "bad"}, "go": "search"},
               {"if": {"dev": "cam"}, "no": "The camera is fine now."},
               {"no": "That device has no warning mark. Work on the one that does."}],
    "remove": [{"no": "Try Update driver first. It is the gentler step."}],
    "auto": [{"set": {"cam": "ok"}, "go": "main", "say": "Windows installed a driver. The yellow mark has gone.", "busy": "Searching..."}],
    "browse": [{"no": "Use this when you have a driver from the maker. You have not got one here."}],
    "site": [{"no": "Get drivers only from Windows Update or the maker's official site."}],
}, icon="chip")

ROLL = tool("Device Manager", {
    "main": {"title": "Device Manager", "body": [
        {"p": "Choose a device, then open its properties."},
        {"table": DEV_HEAD, "rows": [{"id": "h1", "cells": ["Keyboards"]}, {"id": "key", "cells": ["Standard keyboard"], "indent": 1, "icon": "chip"},
                                     {"id": "h2", "cells": ["Sound, video and game controllers"]}, {"id": "spk", "cells": ["Speakers"], "indent": 1, "icon": "chip"}], "pick": "dev"},
        {"button": "props", "label": "Properties", "primary": True},
    ]},
    "props": {"title": "{name} Properties", "body": [
        {"p": "General tab. This device says it is working."},
        {"link": "Driver tab", "go": "driver"},
    ]},
    "driver": {"title": "{name}: Driver tab", "body": [
        {"facts": [["Driver version", "{version}"], ["Installed", "{when}"]]},
        {"button": "update", "label": "Update Driver"},
        {"button": "back", "label": "Roll Back Driver", "primary": True},
    ]},
    "reason": {"title": "Driver Package rollback", "body": [
        {"choice": "Why are you rolling back?", "var": "why", "options": [["better", "The earlier driver worked better"], ["other", "For another reason"]]},
        {"button": "yes", "label": "Yes", "primary": True},
    ]},
    "restart": {"title": "Restart needed?", "body": [
        {"p": "Windows asks you to restart to finish.", "when": {"restarted": False}},
        {"button": "restart", "label": "Restart now", "primary": True, "icon": "power", "when": {"restarted": False}},
        {"p": "The PC has restarted. Speakers driver version: {version}.", "when": {"restarted": True}},
        {"button": "sound", "label": "Play a test sound", "when": {"restarted": True}},
    ]},
}, {"dev": "", "name": "", "version": "", "when": "", "why": "", "back": False, "restarted": False}, {
    "props": [{"if": {"dev": "spk"}, "set": {"name": "Speakers", "version": "8.0", "when": "Yesterday"}, "go": "props"},
              {"if": {"dev": "key"}, "set": {"name": "Standard keyboard", "version": "2.1", "when": "Last year"}, "go": "props"},
              {"no": "Choose a device in the list first."}],
    "update": [{"no": "A newer driver is what caused the crackle. Go back to the earlier one."}],
    "back": [{"if": {"name": "Speakers", "back": False}, "go": "reason"},
             {"no": "No earlier driver is kept for this device, so this button is greyed out."}],
    "yes": [{"if": {"why": ""}, "no": "Choose a reason first."},
            {"set": {"back": True, "version": "7.4"}, "go": "restart", "busy": "Rolling back..."}],
    "restart": [{"set": {"restarted": True}, "busy": "Restarting..."}],
    "sound": [{"say": "The sound is clear again. The crackle has gone."}],
}, icon="chip")

drivers = lesson("drivers", "Drivers", "Check, update and roll back the software that runs your devices.",
    learn("What is a driver?", "<p>A <strong>driver</strong> is a small piece of software that lets Windows talk to a device, such as a "
          "printer, webcam or sound chip. It passes messages both ways.</p><!--term-->"
          "<p>A missing or faulty driver can stop a device working, even when the device itself is fine. A new driver can also bring a new "
          "fault.</p>",
          terms=[term("Driver", "Software that lets Windows control a device.")],
          image=pic("driver-in-the-middle.svg", "A driver standing between Windows and a printer, passing messages both ways.")),
    learn("Device Manager", "<p><strong>Device Manager</strong> lists the devices in your PC, in groups. Open Start and type "
          "<strong>device manager</strong>, or press <strong>Win + X</strong> and choose it from the list.</p><!--term-->"
          "<p>A small yellow mark on a device means Windows has found a problem with it. Open the group, then right click the device, or "
          "press and hold it, to see what you can do.</p>",
          terms=[term("Device Manager", "The Windows tool that lists your devices and their drivers.")]),
    learn("Get drivers safely", warn("Get drivers only from Windows Update or the maker's official website. Other download sites can give you harmful files.")
          + "<p><strong>Windows Update</strong> is the recommended place. Extra drivers may sit under <strong>Settings</strong>, "
          "<strong>Windows Update</strong>, <strong>Advanced options</strong>, <strong>Optional updates</strong>. You do not need a driver "
          "updater app.</p><p>A maker's download must match your Windows version and processor type.</p>"),
    task("Your turn: a yellow mark", "<p>Ivan's webcam has stopped working. Click, or tap, <strong>Garden webcam</strong> in the list, then "
         "<strong>Update driver</strong>, then <strong>Search automatically for drivers</strong>.</p>",
         UPDATE,
         [pick("dev", "cam"), press("update"), press("auto")],
         [v("cam", "The webcam has a working driver", "Choose the device with the yellow mark, then update its driver from Windows.", is_="ok")],
         ["Choose Garden webcam.", "Choose Update driver.", "Choose Search automatically for drivers."],
         "Look for the yellow mark."),
    learn("When a new driver goes wrong", "<p>If a fault starts after a driver update, you can <strong>roll back</strong>, which means "
          "returning to the earlier driver. In Device Manager open the device's <strong>Properties</strong>, then the <strong>Driver</strong> "
          "tab, then <strong>Roll Back Driver</strong>. Pick a reason and choose <strong>Yes</strong>.</p><!--term-->"
          "<p>It needs an administrator, and the button is sometimes greyed out. <strong>Uninstall device</strong> then restart can also "
          "help, though some devices, such as printers, may need installing again by hand.</p>",
          terms=[term("Roll back", "To return to the driver you had before an update.")]),
    task("Your turn: the crackling speakers", warn("On a real PC that is not yours, ask an adult before you change a driver.")
         + "<p>Since yesterday's update the sound crackles. Choose <strong>Speakers</strong>, then <strong>Properties</strong>, "
         "<strong>Driver tab</strong>, <strong>Roll Back Driver</strong>. Choose <strong>The earlier driver worked better</strong>, then "
         "<strong>Yes</strong> and <strong>Restart now</strong>. Last, choose <strong>Play a test sound</strong>.</p>",
         ROLL,
         [pick("dev", "spk"), press("props"), go("driver"), press("back"), choose("why", "better"), press("yes"), press("restart"), press("sound")],
         [v("back", "The speaker driver is rolled back", "Open the Speakers properties, go to the Driver tab and choose Roll Back Driver.", is_=True),
          v("restarted", "The PC has restarted", "Choose Restart now after the roll back.", is_=True),
          check("did", "The sound has been tested", "After the restart, choose Play a test sound.", act="press", args={"id": "sound"})],
         ["Choose Speakers.", "Choose Properties.", "Choose Driver tab.", "Choose Roll Back Driver.", "Choose The earlier driver worked better.",
          "Choose Yes.", "Choose Restart now.", "Choose Play a test sound."],
         "The device that changed yesterday is the one to roll back."),
    quiz("A printer worked until a driver update this morning. What is a sensible first step?",
         ["Roll back the driver if the button is there", "Install a driver updater from a pop-up", "Reset Windows and remove every file",
          "Download a driver from any site that has it"],
         "Going back to the driver that worked is small and targeted. The other choices are risky."),
    learn("What you know now", "<p>You can find a device with a problem, update its driver and go back if an update causes trouble. Always "
          "test the device after a change, so you know whether it helped. Write down the old version first if you can.</p>",
          remember=["A driver lets Windows use a device.", "A yellow mark means a problem.", "Get drivers from Windows Update or the maker.",
                    "Roll back if a new driver causes a fault."]),
)

# ---------------------------------------------------------------- 3. Safe Mode
APPS = [{"id": "photos", "cells": ["Garden Photos", "Last year"]}, {"id": "clip", "cells": ["Clip Capture", "Yesterday"], "when": {"removed": False}},
        {"id": "notes", "cells": ["Seed Notes", "In spring"]}]

SAFE = tool("Windows recovery", {
    "choose": {"title": "Choose an option", "body": [
        {"tiles": [{"button": "cont", "label": "Continue", "sub": "Exit and start Windows", "icon": "power"},
                   {"button": "trouble", "label": "Troubleshoot", "sub": "Repair or reset your PC", "icon": "tools"},
                   {"button": "off", "label": "Turn off your PC", "icon": "power"}]}]},
    "trouble": {"title": "Troubleshoot", "body": [
        {"tiles": [{"button": "reset", "label": "Reset this PC", "icon": "undo"},
                   {"button": "adv", "label": "Advanced options", "icon": "gear"}]}]},
    "adv": {"title": "Advanced options", "body": [
        {"tiles": [{"button": "startrep", "label": "Startup Repair", "icon": "tools"},
                   {"button": "startset", "label": "Startup Settings", "icon": "gear"},
                   {"button": "restore", "label": "System Restore", "icon": "undo"}]}]},
    "startset": {"title": "Startup Settings", "body": [
        {"p": "Restart to change how Windows starts."},
        {"button": "restart", "label": "Restart", "primary": True, "icon": "power"}]},
    "list": {"title": "Startup Settings", "body": [
        {"p": "Press a number key, or F4 to F6."},
        {"tiles": [{"button": "four", "label": "4: Enable Safe Mode", "icon": "shield"},
                   {"button": "five", "label": "5: Safe Mode with Networking", "icon": "globe"},
                   {"button": "six", "label": "6: Safe Mode with Command Prompt", "icon": "terminal"}]}]},
    "signin": {"title": "Sign in (Safe Mode)", "body": [
        {"choice": "How will you sign in?", "var": "way", "options": [["pin", "PIN"], ["face", "Face"], ["password", "Account password"]], "cases": [
            {"if": {"to": "password"}, "go": "desk"},
            {"no": "PIN and face sign-in do not work in Safe Mode. Use the account password."}]}]},
    "desk": {"title": "Safe Mode: Installed apps", "body": [
        {"p": "Choose the app to remove."},
        {"table": ["App", "Installed"], "rows": APPS, "pick": "app"},
        {"button": "uninstall", "label": "Uninstall", "primary": True},
        {"button": "leave", "label": "Restart", "icon": "power"},
    ]},
    "normal": {"title": "Windows started normally", "body": [
        {"note": "You have left Safe Mode. The PC has not frozen since."}]},
}, {"way": "", "app": "", "safe": False, "removed": False, "normal": False}, {
    "cont": [{"no": "Windows would start in the usual way and freeze again. Choose Troubleshoot."}],
    "off": [{"no": "Turning it off fixes nothing. Choose Troubleshoot."}],
    "trouble": [{"go": "trouble"}],
    "reset": [{"no": "Reset removes apps and settings. That is far too big a step for one bad app."}],
    "adv": [{"go": "adv"}],
    "startrep": [{"no": "Startup Repair mends start-up problems. Here a new app is the suspect, so choose Startup Settings."}],
    "restore": [{"no": "Try the smaller step first: remove the new app in Safe Mode."}],
    "startset": [{"go": "startset"}],
    "restart": [{"go": "list", "busy": "Restarting..."}],
    "four": [{"set": {"safe": True}, "go": "signin", "busy": "Starting Safe Mode..."}],
    "five": [{"no": "You do not need the internet for this job. Choose 4."}],
    "six": [{"no": "That is for typed commands. Choose 4."}],
    "uninstall": [{"if": {"app": ""}, "no": "Choose an app first."},
                  {"if": {"app": "clip", "removed": False}, "set": {"removed": True, "app": ""}, "say": "Clip Capture has been removed."},
                  {"no": "That app was there long before the freezing began. Think about what changed."}],
    "leave": [{"if": {"removed": False}, "no": "The likely cause is still installed. Remove it before you restart."},
              {"set": {"normal": True}, "go": "normal", "busy": "Restarting..."}],
}, icon="shield", look="recovery")

safe = lesson("safe-mode", "Something Went Wrong? Safe Mode", "Start Windows with the basics only, remove the cause and get back to normal.",
    learn("What Safe Mode is", "<p><strong>Safe Mode</strong> starts Windows with only the essential drivers and services, which are "
          "background helpers. It helps when the PC freezes or misbehaves during normal use.</p><!--term-->"
          "<p>If the problem disappears in Safe Mode, the basic drivers and settings are unlikely to be the cause. Something added on top, "
          "such as a new driver or app, is more likely.</p>",
          terms=[term("Safe Mode", "A start of Windows with only the essential drivers and services.")],
          image=pic("safe-mode-few-parts.svg", "A normal start with many extra parts, beside Safe Mode with only the basic ones.")),
    learn("Find your key first", warn(KEY_WARN)
          + "<p>An encrypted PC may ask for a 48-digit <strong>BitLocker recovery key</strong>. On another device, sign in at "
          "aka.ms/myrecoverykey. Match the first 8 digits of the key ID on the screen. Microsoft Support cannot find or remake a lost "
          "key.</p><!--term-->"
          "<p>In Safe Mode you also need your account <strong>password</strong>. Your PIN, face and fingerprint will not work.</p>",
          terms=[term("BitLocker recovery key", "A 48-digit number that unlocks an encrypted drive.")],
          image=pic("key-before-trouble.svg", "A long recovery key written on paper, beside a phone and a padlock.")),
    learn("Ways in", "<p>These ways open the <strong>Windows Recovery Environment</strong>, a blue menu that works outside normal Windows:</p><!--term-->"
          + bullets("Hold <strong>Shift</strong> and choose <strong>Power</strong>, then <strong>Restart</strong>. This works from the sign-in screen too.",
                    "Open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>, and next to <strong>Advanced startup</strong> choose <strong>Restart now</strong>.")
          + "<p>If Windows fails to start several times, it may open this menu by itself. Ask for help before trying to force it.</p>",
          terms=[term("Recovery Environment", "A blue repair menu that runs outside normal Windows.")]),
    learn("The path to Safe Mode", "<p>In the blue menu choose <strong>Troubleshoot</strong>, <strong>Advanced options</strong>, "
          "<strong>Startup Settings</strong>, then <strong>Restart</strong>. A numbered list appears.</p>"
          + table(["Key", "What you get"], ["4 or F4", "Safe Mode"], ["5 or F5", "Safe Mode with Networking, which adds the network"],
                  ["6 or F6", "Safe Mode with Command Prompt"])
          + "<p>Choose 4 unless you truly need something more.</p>"),
    task("Your turn: a PC that freezes", "<p>Ivan's PC has frozen several times since <strong>Clip Capture</strong> was installed yesterday. "
         "His key and password are ready. Click, or tap, <strong>Troubleshoot</strong>, <strong>Advanced options</strong>, <strong>Startup "
         "Settings</strong>, <strong>Restart</strong>, then <strong>4: Enable Safe Mode</strong>. Sign in with <strong>Account password</strong>, "
         "choose <strong>Clip Capture</strong>, then <strong>Uninstall</strong> and <strong>Restart</strong>.</p>",
         SAFE,
         [press("trouble"), press("adv"), press("startset"), press("restart"), press("four"), choose("way", "password"), pick("app", "clip"),
          press("uninstall"), press("leave")],
         [v("safe", "Windows started in Safe Mode", "Go through Troubleshoot and Startup Settings, then choose 4.", is_=True),
          v("removed", "The new app is removed", "In Safe Mode, choose the app installed yesterday and uninstall it.", is_=True),
          v("normal", "Windows is back to a normal start", "After removing the app, choose Restart.", is_=True)],
         ["Choose Troubleshoot.", "Choose Advanced options.", "Choose Startup Settings.", "Choose Restart.", "Choose 4: Enable Safe Mode.",
          "Choose Account password.", "Choose Clip Capture, then Uninstall.", "Choose Restart."],
         "The app that arrived right before the trouble is the suspect."),
    learn("Leaving Safe Mode", "<p>To leave, restart as normal. If the PC keeps returning to Safe Mode, a setting is holding it there. "
          "Press <strong>Win + R</strong>, type <code>msconfig</code> and choose <strong>OK</strong>. Open the <strong>Boot</strong> tab, "
          "clear the <strong>Safe boot</strong> box, choose <strong>OK</strong> and restart.</p>"
          + wrong("The PIN will not work? Safe Mode needs your account password.",
                  "Asked for a long key? Find your BitLocker key on another device.")),
    quiz("Ivan's PC freezes, but it runs well in Safe Mode. What does this suggest?",
         ["Something added, like a driver or app, may be the cause", "The keyboard and the mouse both need replacing",
          "The hard drive has certainly failed beyond repair", "Windows must be removed and installed again"],
         "Safe Mode leaves the extras out, so one of those extras is a likely suspect."),
    learn("What you know now", "<p>You can start Windows in Safe Mode, remove a new cause and go back to normal. Find your recovery key and "
          "password while the PC still works, not on the day it breaks. Keep the key somewhere safe that is not on that PC.</p>",
          remember=["Find your recovery key before trouble.", "Troubleshoot, Advanced options, Startup Settings, Restart, 4.",
                    "Remove what changed, then restart."]),
)

# ---------------------------------------------------------------- 4. Recovery tools
PROTECT = tool("System Protection", {
    "main": {"title": "Protection settings", "body": [
        {"table": ["Available drives", "Protection"], "rows": [{"id": "c", "cells": ["Local Disk (C:) (System)", "{prot}"], "icon": "drive"}], "pick": "drive"},
        {"button": "config", "label": "Configure..."},
        {"button": "create", "label": "Create...", "primary": True},
        {"p": "Latest restore point: {latest}"},
    ]},
    "config": {"title": "System Protection for Local Disk (C:)", "body": [
        {"choice": "Restore settings", "var": "mode", "options": [["on", "Turn on system protection"], ["off", "Disable system protection"]]},
        {"choice": "Disk space usage (Max Usage)", "var": "space", "options": [["0", "0%"], ["5", "5%"]]},
        {"button": "apply", "label": "Apply", "primary": True},
    ]},
    "create": {"title": "Create a restore point", "body": [
        {"input": "Description", "var": "desc", "save": "Create", "cases": [
            {"if": {"to": {"len": 4}}, "set": {"made": True, "latest": "Created today"}, "go": "main", "say": "The restore point was created."},
            {"no": "Give it a description you will understand later, such as Before the update."}]},
    ]},
}, {"drive": "", "prot": "Off", "mode": "off", "space": "0", "desc": "", "made": False, "latest": "none"}, {
    "config": [{"if": {"drive": "c"}, "go": "config"}, {"no": "Choose the drive in the list first."}],
    "apply": [{"if": {"mode": "off"}, "no": "That leaves protection off. Choose Turn on system protection."},
              {"if": {"space": "0"}, "no": "With no disk space there is nowhere to keep restore points."},
              {"set": {"prot": "On"}, "go": "main", "say": "Protection is now on."}],
    "create": [{"if": {"prot": "Off"}, "no": "Protection is off for this drive. Use Configure first."}, {"go": "create"}],
}, icon="shield")

recovery = lesson("recovery-tools", "Recovery Tools", "Make a restore point and pick the smallest repair that can fix the problem.",
    learn("Smallest repair first", "<p>Windows has several repair tools. Some change very little. Others remove apps or files. Start with "
          "the gentlest one that fits the problem, and go up only if it fails.</p>"
          + warn("Back up your files and find your BitLocker key before any recovery tool. On a work or school PC, ask the IT department."),
          image=pic("smallest-repair-first.svg", "A staircase of repairs, from a restart at the bottom up to a full reset at the top.")),
    learn("Restore points", "<p>A <strong>restore point</strong> is a saved record of system files, settings and installed programs. "
          "<strong>System Protection</strong> makes them, and it is <strong>not</strong> on by default.</p><!--term-->"
          "<p>To turn it on, open the System Protection settings, choose the drive, then <strong>Configure</strong>, <strong>Turn on system "
          "protection</strong>, set the disk space and choose <strong>Apply</strong>. Then you can make a point by hand before a big change.</p>",
          terms=[term("Restore point", "A saved record of Windows settings and programs that you can go back to.")]),
    task("Your turn: make a restore point", "<p>Tess is about to try new software. Click, or tap, <strong>Local Disk (C:) (System)</strong>, "
         "then <strong>Configure...</strong>. Choose <strong>Turn on system protection</strong> and <strong>5%</strong>, then "
         "<strong>Apply</strong>. Choose <strong>Create...</strong>, type a short description and choose <strong>Create</strong>.</p>",
         PROTECT,
         [pick("drive", "c"), press("config"), choose("mode", "on"), choose("space", "5"), press("apply"), press("create"), typed("desc", "Before new app")],
         [v("prot", "System Protection is on", "Choose the drive, then Configure, turn protection on, give it space and choose Apply.", is_="On"),
          v("made", "A restore point has been made", "Choose Create, type a description and choose Create.", is_=True)],
         ["Choose Local Disk (C:) (System).", "Choose Configure...", "Choose Turn on system protection.", "Choose 5%.", "Choose Apply.",
          "Choose Create...", "Type Before new app and choose Create."],
         "Turn protection on before you try to create a point."),
    learn("Go back with System Restore", "<p><strong>System Restore</strong> returns system files, settings and programs to a restore point. "
          "Your personal files are not affected, but programs installed after the point can disappear. Press <strong>Win + R</strong> and "
          "type <code>rstrui.exe</code>.</p>"
          "<p>Newer Windows 11 may also have <strong>Point-in-time restore</strong>. It takes the <strong>whole</strong> PC back, personal "
          "files included, so later changes are lost. It keeps only about 3 days of points.</p>",
          image=pic("restore-point-timeline.svg", "A line of days with a flag at a restore point and an arrow going back to it.")),
    learn("What each tool keeps", table(["Tool", "What happens"],
                                        ["Startup Repair", "Tries to fix start-up problems"],
                                        ["Uninstall an update", "Keeps files and apps"],
                                        ["System Restore", "Keeps personal files. Newer apps may go"],
                                        ["Fix problems using Windows Update", "Reinstalls Windows. Keeps files, apps and settings"],
                                        ["Reset, Keep my files", "Keeps personal files. Removes apps and settings"],
                                        ["Reset, Remove everything", "Removes files, apps and settings"])
          + "<p>For Fix problems using Windows Update, open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong> and "
          "choose <strong>Reinstall now</strong>. Keep the PC powered and online.</p>"
          "<p>To remove an update, go to <strong>Windows Update</strong>, <strong>Update history</strong>, <strong>Uninstall updates</strong>. "
          "Some cannot be removed, and removing a security update leaves a risk.</p>"),
    learn("The last resort", warn("A reset removes apps, and can remove all your files. Back up first, have your BitLocker key, keep the PC plugged in, "
                                  "and treat it as something you cannot undo.")
          + "<p>You can prepare a <strong>recovery drive</strong>, a USB stick that can reinstall Windows. Search Start for "
          "<strong>Recovery Drive</strong>. Making one <strong>erases</strong> the stick, and it holds no personal files. Using it to recover "
          "removes your files and apps too.</p><!--term-->",
          terms=[term("Recovery drive", "A USB stick that can help reinstall Windows when the PC cannot start.")]),
    task("Your turn: pick the smallest repair", "<p>Match each problem to a tool. Choose a card, then choose a box.</p>",
         {"lab": "match",
          "boxes": [{"id": "start", "label": "Startup Repair"}, {"id": "upd", "label": "Uninstall an update"},
                    {"id": "restore", "label": "System Restore"}, {"id": "fix", "label": "Reinstall now"}],
          "cards": [{"id": "boot", "label": "Windows will not start properly", "box": "start", "why": "This tool is made for start-up problems."},
                    {"id": "after", "label": "Trouble began right after an update", "box": "upd", "why": "Removing that one update is the small step."},
                    {"id": "set", "label": "A new program broke settings; a restore point exists", "box": "restore", "why": "It takes settings and programs back and keeps files."},
                    {"id": "odd", "label": "Damaged Windows; no restore point; apps must stay", "box": "fix", "why": "It reinstalls Windows but keeps apps and files."}]},
         [("put", {"card": c, "box": b}) for c, b in [("boot", "start"), ("after", "upd"), ("set", "restore"), ("odd", "fix")]],
         [check("is", "Every problem has the right tool", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the start problem in Startup Repair.", "Put the update problem in Uninstall an update.",
          "Put the broken settings card in System Restore.", "Put the damaged Windows card in Reinstall now."],
         "Match the tool to what changed."),
    quiz("Which choice keeps your apps as well as your files?",
         ["Fix problems using Windows Update", "Reset this PC with Keep my files", "Reset this PC with Remove everything",
          "Recover from a recovery drive"],
         "It reinstalls the same version of Windows and keeps apps, files and settings."),
    learn("What you know now", "<p>You can turn on protection, make a restore point and choose a repair that fits. Some PCs also offer newer "
          "options, so read each screen before you agree. If a choice is unclear, stop and ask someone you trust before going on.</p>",
          remember=["Back up and find your key first.", "System Protection must be turned on.", "Smallest repair first.",
                    "A reset is the last resort."]),
)

# ---------------------------------------------------------------- 5. Final project
STARTUP = [{"id": "player", "cells": ["Media Player", "{player}"]}, {"id": "games", "cells": ["Game Launcher", "{games}"]},
           {"id": "sync", "cells": ["Photo Backup (Ivan uses it)", "{sync}"]}]

IVAN = tool("Ivan's PC", {
    "job": {"title": "Job sheet", "nav": "Job sheet", "body": [
        {"note": "Ivan says: it is slow to start, and the sound has crackled since yesterday's audio driver update."},
        {"facts": [["Ivan needs", "His files and Photo Backup"], ["Ivan never uses", "Media Player, Game Launcher"]]},
    ]},
    "tasks": {"title": "Task Manager", "nav": "Task Manager", "body": [
        {"facts": [["Memory", "8 GB, 41% in use"], ["Disk 0", "SSD, 4% active time"]]},
        {"choice": "Does Ivan need more memory?", "var": "memory", "options": [["yes", "Yes, buy some"], ["no", "No, not now"]], "cases": [
            {"if": {"to": "yes"}, "no": "Less than half of the memory is in use. Buying more would not help."}, {}]},
        {"h": "Startup apps"},
        {"table": ["Name", "Status"], "rows": STARTUP, "pick": "app"},
        {"button": "disable", "label": "Disable"},
    ]},
    "backup": {"title": "Backup", "nav": "Backup", "body": [
        {"p": "Documents and Pictures: {backup}"},
        {"button": "backup", "label": "Back up files", "primary": True},
    ]},
    "storage": {"title": "Storage", "nav": "Storage", "body": [
        {"meter": "Used space", "var": "used", "max": 238, "unit": "GB"},
        {"button": "temp", "label": "Remove temporary files"},
        {"button": "downloads", "label": "Delete the Downloads folder"},
        {"button": "reset", "label": "Reset this PC"},
    ]},
    "security": {"title": "Windows Security", "nav": "Windows Security", "body": [
        {"p": "Last scan: {scan}"},
        {"button": "scan", "label": "Quick scan", "primary": True, "icon": "shield"},
    ]},
    "protect": {"title": "System Protection", "nav": "System Protection", "body": [
        {"facts": [["Protection for C:", "On"], ["Latest restore point", "{point}"]]},
        {"button": "point", "label": "Create a restore point", "primary": True},
    ]},
    "devices": {"title": "Device Manager", "nav": "Device Manager", "body": [
        {"facts": [["Speakers driver", "{version}"], ["Installed", "{when}"]]},
        {"button": "back", "label": "Roll Back Driver", "primary": True},
        {"button": "updater", "label": "Get a driver updater app"},
    ]},
    "test": {"title": "Test and hand back", "nav": "Test", "body": [
        {"button": "restart", "label": "Restart the PC", "icon": "power"},
        {"button": "sound", "label": "Play a test sound"},
        {"p": "Sound: {sound}"},
    ]},
}, {"memory": "", "app": "", "player": "Enabled", "games": "Enabled", "sync": "Enabled", "backup": "not backed up", "used": 182, "temp": True,
    "scan": "3 weeks ago", "point": "none", "version": "8.0", "when": "Yesterday", "restarted": False, "sound": "not tested"}, {
    "disable": [{"if": {"app": "player", "player": "Enabled"}, "set": {"player": "Disabled"}, "say": "Media Player will not start by itself."},
                {"if": {"app": "games", "games": "Enabled"}, "set": {"games": "Disabled"}, "say": "Game Launcher will not start by itself."},
                {"if": {"app": "sync"}, "no": "Ivan uses Photo Backup. Leave it on."},
                {"if": {"app": ""}, "no": "Choose a startup app in the list first."},
                {"no": "That one is already disabled."}],
    "backup": [{"set": {"backup": "backed up today"}, "busy": "Backing up..."}],
    "temp": [{"if": {"backup": "not backed up"}, "no": "Back up his files before you remove anything."},
             {"if": {"temp": True}, "set": {"temp": False, "used": 171}, "say": "Temporary files removed."},
             {"no": "The temporary files have already gone."}],
    "downloads": [{"no": "Ivan's seed orders are in Downloads. Never delete files without asking."}],
    "reset": [{"no": "A reset removes apps and settings. These two faults need much smaller steps."}],
    "scan": [{"set": {"scan": "today, no threats"}, "say": "No threats found.", "busy": "Scanning..."}],
    "point": [{"if": {"backup": "not backed up"}, "no": "Back up his files first."},
              {"set": {"point": "Created today"}, "say": "Restore point made."}],
    "back": [{"if": {"point": "none"}, "no": "Make a restore point before you change a driver."},
             {"if": {"version": "8.0"}, "set": {"version": "7.4", "when": "Earlier driver"}, "say": "Rolled back. Now restart."},
             {"no": "The earlier driver is already back."}],
    "updater": [{"no": "Do not use driver updater apps. The fault started with an update, so roll it back."}],
    "restart": [{"if": {"version": "7.4"}, "set": {"restarted": True}, "say": "The PC started quickly.", "busy": "Restarting..."},
                {"no": "Fix the sound driver first, then restart."}],
    "sound": [{"if": {"restarted": True}, "set": {"sound": "clear"}, "say": "The sound is clear."},
              {"if": {"version": "8.0"}, "set": {"sound": "crackling"}, "say": "It still crackles. Find what changed."},
              {"no": "Restart the PC to finish the roll back, then test."}],
}, icon="screen", start="job")

project = lesson("final-project-intermediate", "Final Project: Ivan's PC", "Use your skills from the whole course to make a slow, faulty PC well again.",
    learn("The job", "<p>Ivan has brought over an older PC. It is slow to start, and since an audio driver update yesterday the speakers "
          "crackle. Tess asks you to sort it out.</p>"
          "<p>You will use skills from across the course: reading specs, startup apps, backup, storage, a security scan, a restore point "
          "and drivers. Ask what changed, and change one thing at a time.</p>",
          image=pic("ivans-two-problems.svg", "Ivan's PC with two problems: it is slow to start and its sound is faulty.")),
    learn("Plan before you touch", "<p>A good <strong>diagnosis</strong> comes first. It means working out the cause from the clues. "
          "Then work in a safe order:</p><!--term-->"
          + steps("Look at the facts.", "Back up the files.", "Make safe, small changes.", "Test each fix.", "Tell the owner what you did.")
          + "<p>Never delete someone's files or add software without asking them.</p>",
          terms=[term("Diagnosis", "Working out the cause of a fault from the clues.")]),
    quiz("Before you change a driver on Ivan's PC, what should you have done?",
         ["Backed up his files and made a restore point", "Deleted his Downloads folder to free up space", "Installed a driver updater to choose for you",
          "Reset the PC so that you start with a clean one"],
         "A backup protects his files, and a restore point gives you a way back."),
    task("Final project: fix Ivan's PC", "<p>Read the <strong>Job sheet</strong>. Use the list of pages. Click, or tap, the page name, then:</p>"
         + steps("<strong>Task Manager</strong>: answer the memory question. Then choose each app Ivan never uses and choose <strong>Disable</strong>.",
                 "<strong>Backup</strong>: choose <strong>Back up files</strong>.",
                 "<strong>Storage</strong>: choose <strong>Remove temporary files</strong>.",
                 "<strong>Windows Security</strong>: choose <strong>Quick scan</strong>.",
                 "<strong>System Protection</strong>: choose <strong>Create a restore point</strong>.",
                 "<strong>Device Manager</strong>: choose <strong>Roll Back Driver</strong>.",
                 "<strong>Test</strong>: choose <strong>Restart the PC</strong>, then <strong>Play a test sound</strong>."),
         IVAN,
         [go("tasks"), choose("memory", "no"), pick("app", "player"), press("disable"), pick("app", "games"), press("disable"), go("backup"), press("backup"),
          go("storage"), press("temp"), go("security"), press("scan"), go("protect"), press("point"), go("devices"), press("back"), go("test"),
          press("restart"), press("sound")],
         [v("memory", "You judged the memory from the facts", "Read how much memory is in use, then answer the question.", is_="no"),
          v("player", "Media Player no longer starts by itself", "In Task Manager, choose Media Player and Disable.", is_="Disabled"),
          v("games", "Game Launcher no longer starts by itself", "In Task Manager, choose Game Launcher and Disable.", is_="Disabled"),
          v("backup", "Ivan's files are backed up", "Open Backup and choose Back up files.", is_="backed up today"),
          v("temp", "The temporary files are removed", "In Storage, choose Remove temporary files.", is_=False),
          v("scan", "A security scan has run", "In Windows Security, choose Quick scan.", is_="today, no threats"),
          v("point", "There is a restore point", "In System Protection, create a restore point.", is_="Created today"),
          v("version", "The earlier sound driver is back", "In Device Manager, choose Roll Back Driver.", is_="7.4"),
          v("sound", "The sound has been tested and is clear", "Restart the PC, then play a test sound.", is_="clear")],
         ["Open Task Manager and choose No, not now.", "Disable Media Player, then Game Launcher.", "Open Backup and choose Back up files.",
          "Open Storage and choose Remove temporary files.", "Open Windows Security and choose Quick scan.",
          "Open System Protection and choose Create a restore point.", "Open Device Manager and choose Roll Back Driver.",
          "Open Test, choose Restart the PC, then Play a test sound."],
         "Look first, back up, then make small changes and test.", project=True),
    quiz("Ivan asks what you did to his PC. What is the most helpful answer?",
         ["A short list of each change and why you made it", "That computers are too hard to explain to people", "That you changed many settings and it now works",
          "That he should not ask, because it is fixed now"],
         "A clear record helps Ivan, and helps the next person if the fault returns."),
    learn("What you know now", "<p>You have fixed two faults in one visit without losing a single file. That is the whole course working "
          "together: looking, backing up, making small changes and testing. One more lesson remains, with a short quiz and then your certificate.</p>",
          remember=["Look and ask before you change anything.", "Back up first.", "Fix one thing, then test it."]),
)

# ---------------------------------------------------------------- 6. Final quiz and certificate
quiz_lesson = lesson("final-quiz-intermediate", "Final Quiz and Certificate", "Eight questions about the whole course, your certificate and what to learn next.",
    learn("The last stretch", "<p>You have looked inside a PC, planned upgrades, cared for files and hardware, made a home network safer and "
          "dealt with harmful software and faults.</p>"
          "<p>Answer the questions from across the course, sort the tools, and then claim your certificate. Regular <strong>maintenance</strong>, "
          "the small jobs that head off problems, keeps a PC healthy from now on.</p><!--term-->",
          terms=[term("Maintenance", "Regular small jobs that stop problems before they start.")]),
    quiz("Where can you see how much memory your apps are using now?",
         ["On the Performance page of Task Manager", "On the Driver tab of Device Manager", "In the list inside the Recycle Bin", "On the lock screen before you sign in"],
         "Task Manager shows the memory in use while the PC works."),
    quiz("What should happen before anyone takes the cover off a desktop PC?",
         ["Back up, shut down and pull out the power plug", "Put the PC to sleep and leave it plugged in", "Open the power supply to let it cool down",
          "Restart the PC twice with the cables attached"],
         "A backup protects the files, and an unplugged PC is far safer to work on."),
    quiz("Which of these gives the best protection for your photos?",
         ["Several copies, with one kept somewhere else", "A second folder on the same drive as the first", "A desktop shortcut pointing at the folder",
          "One copy that stays plugged in all the time"],
         "Copies kept apart survive a failed drive, a theft or harmful software."),
    quiz("Which job suits an SSD, the kind of drive with no moving parts?",
         ["Let Windows run TRIM when it optimises the drive", "Defragment it by hand every single day", "Fill it completely so that it works harder",
          "Wipe it every week to keep it running quickly"],
         "TRIM tells an SSD which space it can clean up. It does not need the defragmenting used on hard disks."),
    quiz("Ivan's laptop battery is swollen. What should Ivan do?",
         ["Stop using it, unplug it and get help", "Press the case flat and carry on using it", "Pierce the battery to let the gas come out",
          "Charge it to full before turning it off"],
         "A swollen battery can catch fire. Do not press or pierce it."),
    quiz("Which is the safer choice for a home Wi-Fi network?",
         ["WPA3, or WPA2 if WPA3 is not there", "WEP with a short and simple password", "No password so that visitors can join",
          "The router's first admin password kept"],
         "WPA3 and WPA2 are the current protections. WEP is outdated."),
    quiz("Files are suddenly locked and a message demands money. What is a good first action?",
         ["Disconnect the PC from all networks", "Pay quickly before the price goes up", "Plug in the backup drive to check it",
          "Send the message on to all your friends"],
         "Cutting the network can stop harm spreading. Keep backup drives away from the PC."),
    quiz("A fault appeared after an update. What is the best way to tackle it?",
         ["Undo that change first, then test again", "Reset the PC and remove all your files", "Change many settings and hope one works",
          "Ignore the message until the PC stops"],
         "The change that came right before the fault is the first thing to check."),
    task("Last practice: which tool?", "<p>Sort Ivan's last four requests. Click, or tap, a card, then tap a box.</p>",
         {"lab": "match",
          "boxes": [{"id": "tm", "label": "Task Manager"}, {"id": "dm", "label": "Device Manager"}, {"id": "ws", "label": "Windows Security"},
                    {"id": "wb", "label": "Windows Backup"}],
          "cards": [{"id": "mem", "label": "See what is using memory", "box": "tm", "why": "It shows what is running and what it uses."},
                    {"id": "drv", "label": "Roll back a driver", "box": "dm", "why": "Drivers are managed here."},
                    {"id": "scan", "label": "Scan for harmful software", "box": "ws", "why": "This is where scans are started."},
                    {"id": "copy", "label": "Keep a copy of documents online", "box": "wb", "why": "It copies folders to OneDrive."}]},
         [("put", {"card": c, "box": b}) for c, b in [("mem", "tm"), ("drv", "dm"), ("scan", "ws"), ("copy", "wb")]],
         [check("is", "Every request has the right tool", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the memory card in Task Manager.", "Put the driver card in Device Manager.", "Put the scan card in Windows Security.",
          "Put the copy card in Windows Backup."],
         "Think about where you did each job before."),
    learn("What you know now", "<p>Well done. You can now look after a PC and help others with theirs. Claim your certificate below.</p>"
          "<p><strong>What next?</strong> Carry on with <a href=\"../computer-course-3/index.html\">Computer Essentials Advanced</a>, or learn "
          "more about everyday Windows in the <a href=\"../windows-course/index.html\">Windows 11 course</a>. Practise on your own PC a "
          "little at a time, with a backup ready.</p>",
          remember=["Back up before big changes.", "Small steps, then test.", "Asking for help is a good skill."]),
    certificate=True, certificate_text="and can upgrade, look after, protect and fix a Windows PC.",
    certificate_note="This is a certificate of Compute Lounge. It is not an exam certificate, and it is not from Microsoft.",
)

L = [method, drivers, safe, recovery, project, quiz_lesson]

if __name__ == "__main__":
    write(8, L)
