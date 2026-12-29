"""Computer Essentials Intermediate, Section 5: Hardware Care. See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section: drawn by computer_diagrams2_s5.py.
ADULT = "If the PC is not yours, work with an adult."


def tool(title, icon, variables, pages, buttons=None, **more):
    """A step's "win" for the tool activity. The first page is the start."""
    return {"lab": "tool", "title": title, "icon": icon, "vars": variables, "start": next(iter(pages)), "pages": pages, "buttons": buttons or {}, **more}


def button(id, label, primary=False, **more):
    return {"button": id, "label": label, **({"primary": True} if primary else {}), **more}


def press(*ids):
    return [("press", {"id": i}) for i in ids]


def done(what, value, label, fail):
    return check("is", label, fail, what="v." + what, is_=value)


# ---------------------------------------------------------------- 1. Heat, dust and fans
heat = lesson("heat-dust-and-fans", "Heat, Dust and Fans", "Spot an overheating PC and clear its vents safely.",
    learn("Safe before you start", warn("Shut down, unplug the charger and disconnect other devices before you clean. Take the battery out only "
          "if it is made to come out. " + ADULT)
          + "<p>Ivan's laptop has started to roar in the potting shed. Before anyone picks up a can of air, the power has to be off. A PC that "
          "is asleep is still on.</p>"),
    learn("Signs of too much heat", "<p>A PC that is too hot is <strong>overheating</strong>. Look for these signs:</p><!--term-->"
          + bullets("Fans that are loud or never stop.", "Programs that run slowly or crash.", "Shutdowns or restarts you did not ask for.",
                    "A case that feels hot.")
          + "<p>Other faults can cause some of these too. Check the air flow first, because that check is quick.</p>",
          terms=[term("Overheating", "Getting hotter than the parts can safely work at.")]),
    learn("Give it room to breathe", "<p>A fan pulls cool air in through <strong>intake</strong> vents and pushes warm air out through "
          "<strong>exhaust</strong> vents. Dust can block both.</p><!--term-->"
          "<p>A bed or a sofa can block them too, because soft cloth sinks into the gaps. Stand a laptop on a hard, flat surface, such as a "
          "table or a firm tray.</p>",
          terms=[term("Intake and exhaust", "The openings where air goes into a PC and where it comes out.")],
          image=pic("hard-surface.svg", "A laptop on a hard table with air flowing freely, beside a laptop sinking into a soft bed.")),
    learn("A better way with air", "<p>Hold the can of compressed air upright, so that no liquid comes out. Spray from about 15 to 20 cm "
          "away, in short bursts, into the intake and exhaust vents.</p>"
          "<p>A blast can spin a fan very fast. If you can safely reach the fan, hold it still. Never use a household vacuum cleaner or "
          "blower, and never put liquid into a vent.</p>",
          image=pic("air-distance.svg", "A can of air held upright, a short distance from the vents of a laptop.")),
    task("Your turn: clear Ivan's vents", "<p>Ivan's vents are full of fluff from the shed. On the cleaning bench, press <strong>Turn off"
         "</strong>, then <strong>Unplug</strong>. Choose the <strong>Can of compressed air</strong> and clean all four dusty places. Then "
         "press <strong>Plug in</strong> and <strong>Turn on</strong>. The bench holds the fan still for you.</p>",
         {"lab": "clean", "item": "vents"},
         [("off", {}), ("unplug", {}), ("tool", {"id": "air"}), ("use", {"spot": 1}), ("use", {"spot": 2}), ("use", {"spot": 3}),
          ("use", {"spot": 4}), ("plug", {}), ("start", {})],
         [check("did", "The can of air was used", "Start again if you like, and choose the can of compressed air.", act="tool", args={"id": "air"}),
          check("is", "All four places are clear and the PC is running", "Turn off, unplug, clean every dusty place, then plug in and turn on.",
                what="done", is_=True)],
         ["Press Turn off.", "Press Unplug.", "Choose Can of compressed air.", "Clean the top vent.", "Clean the fan.", "Clean the side vent.",
          "Clean the bottom vent.", "Press Plug in.", "Press Turn on."],
         "Off, then unplugged, then air."),
    learn("How often, and what next?", "<p>Many PCs benefit from a vent clean every three to six months. Clean more often if pets live "
          "nearby or the room is dusty, like Tess's shed.</p>"
          "<p>If the PC still overheats, do not open it straight away. Read the maker's manual and check the warranty first. A repair shop can "
          "look inside for you.</p>"),
    fill("Complete the cleaning rules.",
         ["Hold the can [[upright]] so that no liquid comes out.", "Spray in [[short]] bursts.", "Stand a laptop on a [[hard]] surface."],
         ["sideways", "long", "soft"],
         "An upright can, short bursts and a firm surface."),
    quiz("Ivan's laptop gets hot when it is used on a duvet. What is the best first step?",
         ["Move it to a table so that the vents are clear", "Wrap it in a towel so that the heat stays put",
          "Pour a little water near the vents to cool it", "Open the bottom cover and take the fan right out"],
         "Soft cloth blocks the vents. A hard surface lets air move."),
    learn("What you know now", "<p>You can spot the signs of overheating and clear the vents without harming the fan.</p>",
          remember=["Off and unplugged before cleaning.", "Short bursts from an upright can, with the fan kept still.",
                    "No vacuum cleaner, blower or liquid.", "Use a hard, flat surface."]),
)

# ---------------------------------------------------------------- 2. Battery care
BAT_CMD = "powercfg /batteryreport"
REPORT = tool("Battery report", "battery", {"verdict": ""}, {
    "main": {"title": "Battery report", "body": [
        {"h": "Installed batteries"},
        {"facts": [["Name", "Battery 1"], ["Design capacity", "50,000 mWh"], ["Full charge capacity", "31,000 mWh"]]},
        {"p": "Further down, a real report also lists recent usage and battery usage."},
        {"choice": "What does this tell Ivan?", "var": "verdict",
         "options": [["new", "The battery is as good as new"], ["worn", "The battery has worn and holds much less"],
                     ["empty", "The battery is only 62% charged today"]],
         "cases": [{"if": {"to": "new"}, "no": "Compare the two numbers. A full charge now holds far less than when it was new."},
                   {"if": {"to": "empty"}, "no": "Full charge capacity is what a full battery can hold, not the charge it has now."},
                   {"say": "Yes. It holds 31,000 of its first 50,000, which is 62%."}]}]}}, look="web", address="battery-report.html")

battery = lesson("battery-care", "Look After the Battery", "Treat a laptop battery well and check how worn it is.",
    learn("A swollen battery comes first", warn("If a battery looks swollen, stop using the laptop, stop charging, unplug it and switch it off. "
          "Never press, puncture, bend or remove it yourself. Get an adult.")
          + "<p>Signs include a bulging case, gaps in it, a raised or stiff touchpad or keyboard, a wobble on a flat table and a lid that will "
          "not close. Keep the laptop away from heat and anything that burns easily. Contact the maker or your local hazardous waste service. "
          "Do not post it.</p>",
          image=pic("swollen-battery.svg", "A side view of a laptop with a bulging base, a raised touchpad and a lid that will not close.")),
    learn("Batteries wear out", "<p>A laptop battery holds a little less as it gets older. Heat makes this worse, both in use and while "
          "charging, and the lost space does not come back.</p>"
          "<p>Keep the vents clear and do not leave the laptop in a hot car or in full sun. A warm shed in summer is worth thinking about "
          "too.</p>"),
    learn("Kinder charging", "<p>When you can, keep the charge between about 20% and 80%. Try not to run it right down again and again.</p>"
          "<p>Some laptops have <strong>smart charging</strong>, which manages charging to protect the battery. Use it if yours offers it. Makers "
          "often include a charge limit in their own app too.</p><!--term-->",
          terms=[term("Smart charging", "A feature that manages charging to help the battery last.")]),
    learn("Ask for a battery report", "<p>Windows can write a <strong>battery report</strong>, a page about the battery and how it has been "
          "used. Open <strong>Command Prompt</strong> as administrator and type <code>" + BAT_CMD + "</code>. Press Enter.</p><!--term-->"
          "<p>The window shows where the report was saved. It is an HTML file, so you open it in a web browser. An administrator window can "
          "change a lot, so type only what you understand.</p>",
          terms=[term("Battery report", "A page made by Windows about a laptop's battery and its use.")]),
    task("Your turn: make the report", "<p>This practice window is an administrator Command Prompt on Ivan's laptop. Type the command for a "
         "battery report, or click, or tap, the word pieces, and press Enter.</p>",
         {"lab": "term", "title": "Administrator: Command Prompt", "prompt": "C:\\Windows\\System32>",
          "words": ["powercfg", "/batteryreport", "/shutdown"], "intro": [], "vars": {"made": False},
          "commands": [{"like": "^powercfg ?[/-]batteryreport$",
                        "cases": [{"set": {"made": True}, "out": ["Battery report saved to battery-report.html"],
                                   "tip": "On a real PC the wording differs. Read the line to find where the file is."}]},
                       {"like": "^powercfg$", "cases": [{"out": ["(powercfg needs to be told what to do)"], "bad": True,
                                                         "tip": "Add a space and /batteryreport."}]}],
          "tips": [{"like": "battery ?report", "tip": "Type powercfg, a space, then /batteryreport as one word."},
                   {"like": "shutdown", "tip": "That would not make a report. You want /batteryreport."}]},
         [("type", {"line": BAT_CMD})],
         [check("is", "The battery report has been made", "Type powercfg /batteryreport and press Enter.", what="v.made", is_=True)],
         ["Type powercfg /batteryreport.", "Press Enter."],
         "Two parts, with one space between them."),
    learn("Two numbers to compare", "<p><strong>Design capacity</strong> is how much the battery could hold when it was new. <strong>Full "
          "charge capacity</strong> is how much it can hold now.</p><!--term--><!--term-->"
          "<p>If the second number is well below the first, the battery has worn. The unit is often mWh, a measure of stored energy. A worn "
          "battery runs out sooner, but it is not the same as a swollen one.</p>",
          terms=[term("Design capacity", "What a battery could hold when it was new."),
                 term("Full charge capacity", "What a battery can hold now when fully charged.")],
          image=pic("battery-capacity.svg", "Two batteries compared: a new one that fills completely and a worn one that holds less.")),
    task("Your turn: read Ivan's report", "<p>The report is open in a browser. Compare <strong>Design capacity</strong> with <strong>Full "
         "charge capacity</strong>. Then choose what it means under <strong>What does this tell Ivan?</strong></p>",
         REPORT, [("choose", {"var": "verdict", "to": "worn"})],
         [done("verdict", "worn", "You have read the battery's wear correctly", "Compare the two capacity numbers and choose again.")],
         ["Read Design capacity.", "Read Full charge capacity.", "Choose The battery has worn and holds much less."],
         "The first number is the new battery. The second is today's."),
    quiz("Ivan's touchpad has lifted and the laptop now rocks on the table. What should Ivan do?",
         ["Stop using it, unplug it and switch it off", "Press the touchpad down until it lies flat",
          "Run the battery flat and then charge it fully", "Keep it plugged in until a repair shop opens"],
         "These can be signs of a swollen battery. Stop, unplug, switch off and get help."),
    learn("What you know now", "<p>You can care for a battery, make a report and judge how worn the battery is. A desktop PC has no battery "
          "to report on.</p>",
          remember=["A swollen battery means stop and unplug.", "Avoid heat and deep discharge.", "powercfg /batteryreport makes the report.",
                    "Compare design capacity with full charge capacity."]),
)

# ---------------------------------------------------------------- 3. Printer care
GAPS = [{"id": "k", "cells": ["Black", "All lines printed"]}, {"id": "c", "cells": ["Cyan (blue)", "All lines printed"]},
        {"id": "m", "cells": ["Magenta (pink)", "Lines missing"]}, {"id": "y", "cells": ["Yellow", "All lines printed"]}]
GOOD = [{"id": r["id"], "cells": [r["cells"][0], "All lines printed"]} for r in GAPS]

NOZZLE = tool("Printer maintenance", "printer", {"sheet": "none", "cleaned": False, "after": False}, {
    "main": {"title": "Maintenance", "body": [
        {"p": "Seed packet labels are coming out with odd colours."},
        button("check", "Nozzle Check", True), button("clean", "Head Cleaning"), button("off", "Power off"),
        {"h": "Printed test sheet", "when": {"sheet": {"not": "none"}}},
        {"table": ["Colour", "Pattern"], "rows": GAPS, "when": {"sheet": "gaps"}},
        {"table": ["Colour", "Pattern"], "rows": GOOD, "when": {"sheet": "good"}}]}},
    {"check": [{"if": {"cleaned": False}, "set": {"sheet": "gaps"}, "busy": "Printing...", "say": "The test sheet shows a gap."},
               {"set": {"sheet": "good", "after": True}, "busy": "Printing...", "say": "Every line printed. The head is clear."}],
     "clean": [{"if": {"sheet": "none"}, "no": "Cleaning uses ink. Run a Nozzle Check first to see whether it is needed."},
               {"if": {"sheet": "good"}, "no": "The pattern is complete, so cleaning would only waste ink."},
               {"if": {"cleaned": True}, "no": "You have cleaned once. Run a Nozzle Check to see the result."},
               {"set": {"cleaned": True, "sheet": "none"}, "busy": "Cleaning...", "say": "Cleaning finished. Now check the result."}],
     "off": [{"no": "Leave the printer on. It must never be switched off during a cleaning cycle, and you still need it for the check."}]})

JAM = tool("Paper jam: inkjet printer", "printer", {"step": 0}, {
    "main": {"title": "Clear the jam", "body": [
        {"warn": "Paper is stuck. The maker's guide says to take it out from the back."},
        {"facts": [["Steps done", "{step} of 4"]]},
        button("scraps", "Check for torn scraps"), button("pull", "Pull gently with both hands"), button("tweezers", "Dig it out with pliers"),
        button("on", "Plug in and switch on"), button("off", "Switch off and unplug")]}},
    {"off": [{"if": {"step": 0}, "set": {"step": 1}, "say": "Off and unplugged. Now it is safe to reach in."}, {"no": "That is done."}],
     "pull": [{"if": {"step": 0}, "no": "Switch off and unplug before you reach inside."},
              {"if": {"step": 1}, "set": {"step": 2}, "say": "The sheet slides out, but a corner has torn."}, {"no": "The sheet is already out."}],
     "tweezers": [{"no": "Tools can damage the parts inside. Use your hands."}],
     "scraps": [{"if": {"step": {"max": 1}}, "no": "Take the sheet out first."},
                {"if": {"step": 2}, "set": {"step": 3}, "say": "You find the torn corner and take it out."}, {"no": "No scraps are left."}],
     "on": [{"if": {"step": {"max": 2}}, "no": "Not yet. A scrap or a sheet left inside would jam it again."},
            {"if": {"step": 3}, "set": {"step": 4}, "say": "The printer starts with no jam."}, {"no": "It is already on."}]})

printer = lesson("printer-care", "Look After a Printer", "Fix faint printing and clear a paper jam without damage.",
    learn("Check the nozzles", "<p>An inkjet printer sprays ink through tiny holes called <strong>nozzles</strong>. Dried ink can block them, "
          "which leaves gaps or faint lines.</p><!--term-->"
          "<p>A <strong>nozzle check</strong> prints a test pattern. Find it in the printer's menu, often under <strong>Maintenance</strong>, "
          "or in the maker's app on the PC.</p><!--term-->",
          terms=[term("Nozzles", "The tiny holes that an inkjet printer sprays ink through."),
                 term("Nozzle check", "A printed test pattern that shows whether nozzles are blocked.")],
          image=pic("nozzle-check.svg", "Two printed test patterns: one with missing lines and one with every line complete.")),
    learn("Clean only when needed", "<p>Head cleaning pushes ink through the nozzles to clear them, so it uses ink. Do it only when the check "
          "shows a problem.</p>"
          "<p>Never switch the printer off while it is cleaning. When it has finished, print the nozzle check again to see whether the gaps "
          "have gone.</p>"),
    task("Your turn: missing pink", "<p>Tess's seed labels look strange. Press <strong>Nozzle Check</strong>. If the sheet shows a gap, press "
         "<strong>Head Cleaning</strong>. Then press <strong>Nozzle Check</strong> once more.</p>",
         NOZZLE, press("check", "clean", "check"),
         [done("cleaned", True, "The head has been cleaned", "Run a Nozzle Check, then press Head Cleaning."),
          done("after", True, "A second check shows a complete pattern", "After cleaning, press Nozzle Check again.")],
         ["Press Nozzle Check.", "Press Head Cleaning.", "Press Nozzle Check again."],
         "Check, clean, check."),
    learn("Paper jam order", warn("Switch off before you touch a jam, and unplug an inkjet. Inside a laser printer the <strong>fuser</strong>, the "
          "part that melts powder onto paper, is very hot. Some makers say wait at least 10 minutes.")
          + "<p>Use the opening that the maker shows, as pulling the wrong way can cause harm. Pull the paper gently with both hands, with no "
          "tweezers or pliers. Then look for every torn scrap.</p><!--term-->",
          terms=[term("Fuser", "The hot part of a laser printer that fixes powder to the paper.")]),
    task("Your turn: free the paper", "<p>A label sheet is stuck in the inkjet. Press <strong>Switch off and unplug</strong>, <strong>Pull "
         "gently with both hands</strong>, <strong>Check for torn scraps</strong> and then <strong>Plug in and switch on</strong>.</p>",
         JAM, press("off", "pull", "scraps", "on"),
         [done("step", 4, "The jam is cleared and the printer is on again", "Follow the four steps in order. The count shows how far you are.")],
         ["Press Switch off and unplug.", "Press Pull gently with both hands.", "Press Check for torn scraps.", "Press Plug in and switch on."],
         "Power off before fingers go in."),
    learn("Laser powder", warn("Never use a vacuum cleaner on spilt <strong>toner</strong>, the fine powder in a laser printer, as the dust can "
          "catch fire. Never put a toner cartridge in a fire.")
          + "<p>Wipe it up with a dry cloth that does not shed, try not to breathe it in, and throw it away as your local rules say. On skin, "
          "wash with cold water and soap. On clothes, use cold water. Keep sprays, alcohol and solvents away from the printer.</p><!--term-->",
          terms=[term("Toner", "The very fine powder that a laser printer uses in place of ink.")]),
    quiz("The nozzle check prints every line clearly. What should you do about head cleaning?",
         ["Leave it, because cleaning would waste ink", "Run it twice, so that the head stays clear",
          "Run it once, then switch off straight away", "Run it before every page that has colour in it"],
         "Clean only when the pattern shows gaps or faint lines."),
    learn("What you know now", "<p>You can test a printer, clean it only when needed and clear a jam in a safe order.</p>",
          remember=["Check, clean, then check again.", "Switch off before touching a jam.", "Pull gently and collect every scrap.",
                    "Never vacuum spilt toner."]),
)

# ---------------------------------------------------------------- 4. A failing drive
FAIL = tool("Settings", "drive", {"backed": False, "helped": False}, {
    "main": {"title": "Critical warning", "body": [
        {"warn": "Windows has found a problem with a storage device in this PC."},
        {"p": "Tess has also noticed slowness, freezing and a much longer start."},
        {"link": "Storage", "go": "storage"}]},
    "storage": {"title": "System > Storage", "body": [{"link": "Advanced storage settings", "go": "advanced"}]},
    "advanced": {"title": "Advanced storage settings", "body": [{"link": "Disks & volumes", "go": "disks"}]},
    "disks": {"title": "Disks & volumes", "body": [{"p": "Disk 0, NVMe SSD, 238 GB"}, {"link": "Properties", "go": "health"}]},
    "health": {"title": "Drive health", "body": [
        {"warn": "Reliability is degraded"},
        {"facts": [["Estimated remaining life", "4%"], ["Available spare", "7%"], ["Temperature", "41 °C"]]},
        {"h": "What will you do now?"},
        button("carry", "Carry on as normal"), button("game", "Install a big game"), button("help", "Get help from the maker"),
        button("backup", "Back up my files", True),
        {"note": "Your files are copied to another drive.", "when": {"backed": True}}]}},
    {"carry": [{"no": "The drive has warned you. Waiting could cost you the files."}],
     "game": [{"if": {"backed": False}, "no": "Back up first. A weak drive could stop at any moment."},
              {"no": "Do not add more to a failing drive. Get help."}],
     "help": [{"if": {"backed": False}, "no": "Back up your files first, while the drive can still be read."},
              {"set": {"helped": True}, "say": "Good. The maker or Microsoft support can advise on a new drive."}],
     "backup": [{"if": {"backed": True}, "no": "The copy is already made."},
                {"set": {"backed": True}, "busy": "Copying...", "say": "Files copied to the other drive."}]})

failing = lesson("a-failing-drive", "Something Went Wrong? A Failing Drive", "Read a drive warning and save your files before anything else.",
    learn("Warning signs", warn("If Windows warns you about a drive, back up your important files before you try anything else.")
          + "<p>A failing drive may show as slowness, freezing, a longer start or trouble updating. Windows may also pop up a <strong>critical "
          "warning</strong>. Other faults can cause the same signs, so look at the drive's health before you decide.</p><!--term-->",
          terms=[term("Critical warning", "A Windows message saying that something needs action now.")]),
    learn("Where drive health lives", "<p>Choose Start, <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>, "
          "<strong>Advanced storage settings</strong>, <strong>Disks &amp; volumes</strong>. Then open the <strong>Properties</strong> of the "
          "disk.</p>"
          "<p><strong>Drive health</strong> shows the estimated remaining life, the available spare and the temperature. <strong>Available "
          "spare</strong> is the reserve space kept to replace worn parts.</p><!--term-->",
          terms=[term("Available spare", "Reserve space on a drive that can replace worn parts.")]),
    learn("Three messages", table(["Message", "What it tells you"],
                                  ["Spare capacity is low", "The reserve space is running out."],
                                  ["Reliability is degraded", "The drive can no longer be trusted as before."],
                                  ["Drive is set to read-only", "Files can be read, but nothing new can be saved."])
          + "<p>For any of these, back up first and then get help from Microsoft support or the maker of the PC or drive.</p>"),
    task("Your turn: Tess's drive warns", "<p>Follow the warning. Choose <strong>Storage</strong>, <strong>Advanced storage settings</strong>, "
         "<strong>Disks &amp; volumes</strong> and <strong>Properties</strong>. Read the health page. Then press <strong>Back up my files"
         "</strong> and, after that, <strong>Get help from the maker</strong>.</p>",
         FAIL, [("go", {"page": p}) for p in ("storage", "advanced", "disks", "health")] + press("backup", "help"),
         [done("backed", True, "Tess's files are safely copied", "Open Drive health and press Back up my files."),
          done("helped", True, "Help has been asked for", "After the backup, press Get help from the maker.")],
         ["Choose Storage.", "Choose Advanced storage settings.", "Choose Disks & volumes.", "Choose Properties.", "Press Back up my files.",
          "Press Get help from the maker."],
         "Files first, then everything else."),
    learn("No warning is not a promise", "<p>Windows watches the health of <strong>NVMe</strong> SSDs only. It does not watch SATA SSDs or "
          "hard disks in this way.</p>"
          "<p>So a quiet screen does not prove that a drive is well. Keep a backup of anything you would hate to lose, whatever kind of drive "
          "you have and however healthy it seems.</p>",
          image=pic("backup-first.svg", "Files being copied from a PC drive with a warning sign to a second, separate drive.")),
    quiz("Windows says that Ivan's drive is set to read-only. What can Ivan still do?",
         ["Read the files and copy them to another drive", "Save new seed lists straight onto that drive",
          "Install updates there to repair the warning", "Format it at once so that it can be written to"],
         "Read-only means the files can be read, so copy them off now."),
    quiz("A PC has a hard disk and Windows has shown no drive warning. What does that tell you?",
         ["Very little, as hard disks are not watched", "The disk is certain to last for some years",
          "A backup is not needed for that disk yet", "The disk has been tested and passed fully"],
         "Drive health warnings cover NVMe SSDs, not hard disks or SATA SSDs."),
    learn("What you know now", "<p>You can read the signs, find the drive health page and put your files first.</p>",
          remember=["Back up before you do anything else.", "Drive health is under Disks & volumes, Properties.",
                    "Only NVMe SSDs are watched.", "No warning does not prove a drive is fine."]),
)

# ---------------------------------------------------------------- 5. Sell or pass on a PC
RESET = tool("Settings", "undo", {"backed": False, "checked": False, "clean": False, "how": "", "reset": False}, {
    "main": {"title": "Before the reset", "body": [
        {"p": "This desktop is going to a new owner."},
        button("backup", "Back up my files"), button("look", "Open the copy and check it"),
        {"note": "A copy is on the other drive.", "when": {"backed": True}},
        {"note": "The files in the copy open properly.", "when": {"checked": True}},
        {"h": "System > Recovery"}, {"p": "Recovery options: Reset this PC"}, button("reset", "Reset PC", True)]},
    "choose": {"title": "Reset this PC", "body": [
        {"tiles": [{"button": "keep", "label": "Keep my files", "icon": "folder"}, {"button": "all", "label": "Remove everything", "icon": "warn"}]}]},
    "extra": {"title": "Reset settings", "body": [
        {"switch": "Clean data", "var": "clean", "sub": "Slower, and makes old files much harder to get back"},
        {"choice": "Put Windows back using", "var": "how", "options": [["cloud", "Cloud download"], ["local", "Local reinstall"]]},
        button("go", "Reset", True)]},
    "after": {"title": "Resetting", "body": [{"p": "The PC is resetting. The screen may stay black for over 15 minutes. Leave it alone."},
                                            button("restart", "Restart it by hand"), button("wait", "Wait for it to finish", True),
                                            {"note": "The reset has finished.", "when": {"reset": True}}]}},
    {"backup": [{"set": {"backed": True}, "busy": "Copying...", "say": "Files copied."}],
     "look": [{"if": {"backed": False}, "no": "There is no copy to check yet."}, {"set": {"checked": True}, "say": "The copied files open."}],
     "reset": [{"if": {"backed": False}, "no": "Back up first. A reset that removes everything cannot be taken back."},
               {"if": {"checked": False}, "no": "Open the copy first. You need to know that it works."}, {"go": "choose"}],
     "keep": [{"no": "Your files would stay on the PC for the new owner."}],
     "all": [{"go": "extra"}],
     "go": [{"if": {"clean": False}, "no": "Turn on Clean data before a PC leaves you, so that old files are much harder to recover."},
            {"if": {"how": ""}, "no": "Choose Cloud download or Local reinstall."}, {"go": "after"}],
     "restart": [{"no": "Do not restart it. A black screen for a long time can be normal."}],
     "wait": [{"set": {"reset": True}, "busy": "Resetting...", "say": "Windows is ready for its new owner."}]})

ACCOUNT = tool("Microsoft account", "user", {"pc": "", "sure": False, "gone": ""}, {
    "main": {"title": "Devices", "body": [
        {"table": ["Device", "Who uses it"], "pick": "pc",
         "rows": [{"id": "old", "cells": ["GARDEN-DESKTOP", "Reset and given away"], "icon": "screen", "when": {"gone": ""}},
                  {"id": "ivan", "cells": ["IVAN-LAPTOP", "Ivan, every week"], "icon": "screen"}]},
        button("details", "Show details", True)]},
    "details": {"title": "Device details", "body": [{"facts": [["Chosen", "{pc}"]]}, button("more", "More actions"), {"link": "Back to devices", "go": "main"}]},
    "more": {"title": "More actions", "body": [button("remove", "Remove"), {"link": "Back to devices", "go": "main"}]},
    "confirm": {"title": "Remove device", "body": [{"switch": "I am ready to remove this device", "var": "sure"}, button("final", "Remove", True),
                                                   {"link": "Back to devices", "go": "main"}]},
    "end": {"title": "Devices", "body": [{"note": "GARDEN-DESKTOP has been removed from the account."}]}},
    {"details": [{"if": {"pc": ""}, "no": "Choose a device in the list first."}, {"go": "details"}],
     "more": [{"go": "more"}],
     "remove": [{"if": {"pc": "ivan"}, "no": "That is Ivan's laptop, which is still in use. Go back and choose the desktop."}, {"go": "confirm"}],
     "final": [{"if": {"sure": False}, "no": "Tick the box to confirm first."}, {"set": {"gone": "old"}, "go": "end"}]},
    look="web", address="account.microsoft.com/devices")

passon = lesson("sell-or-pass-on-a-pc", "Sell or Pass On a PC", "Keep your files, wipe the PC and take it off your account.",
    learn("Why deleting is not enough", warn("Removing everything cannot be undone in practice. Back up first, check the copy, and reset only a PC "
          "that you are allowed to wipe.")
          + "<p>Before the garden sells its old desktop, Tess must clear it. Deleting files or formatting a drive on its own can leave the data "
          "behind, ready for someone with the right software. A full <strong>reset</strong> does a much better job.</p><!--term-->",
          terms=[term("Reset", "Putting Windows back to a fresh state, with a choice to remove your files.")]),
    learn("Get ready", "<p>Copy what you need with Windows Backup or to another drive. Then open some of the copied files.</p>"
          "<p>If the drive is encrypted, have the <strong>recovery key</strong> ready before you start. You can look for yours at "
          "aka.ms/myrecoverykey. Plugging in a laptop's charger is wise too, so that it cannot run out halfway.</p>"),
    learn("The reset path", "<p>Choose <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>, then <strong>Reset PC"
          "</strong>. Pick <strong>Remove everything</strong> and turn on <strong>Clean data</strong>.</p><!--term-->"
          "<p>Clean data is slower, and it makes old files much harder to recover. It is meant for selling, giving away or recycling. It is not "
          "an official erasing standard for governments or industry.</p>",
          terms=[term("Clean data", "A reset choice that wipes more thoroughly, so old files are hard to recover.")]),
    task("Your turn: wipe the garden desktop", "<p>Press <strong>Back up my files</strong>, <strong>Open the copy and check it</strong> and "
         "<strong>Reset PC</strong>. Choose <strong>Remove everything</strong>. Turn on <strong>Clean data</strong>, pick <strong>Local "
         "reinstall</strong> and press <strong>Reset</strong>. Then press <strong>Wait for it to finish</strong>.</p>",
         RESET, press("backup", "look", "reset", "all") + [("turn", {"var": "clean", "on": True}), ("choose", {"var": "how", "to": "local"})]
         + press("go", "wait"),
         [done("checked", True, "The backup has been made and checked", "Press Back up my files, then open the copy."),
          done("clean", True, "Clean data was turned on", "Turn on Clean data in the reset settings."),
          done("reset", True, "The reset has finished", "Press Reset, then wait for it to finish.")],
         ["Press Back up my files.", "Press Open the copy and check it.", "Press Reset PC.", "Press Remove everything.", "Turn on Clean data.",
          "Choose Local reinstall.", "Press Reset.", "Press Wait for it to finish."],
         "Copy, check, then wipe."),
    learn("Take it off your account", "<p>A reset PC can still be listed in your Microsoft account. On another device, sign in at "
          "account.microsoft.com/devices and find the PC. Choose <strong>Show details</strong>, <strong>More actions</strong>, then <strong>"
          "Remove</strong>. Tick the box to confirm and choose <strong>Remove</strong>.</p>"),
    task("Your turn: remove the right PC", "<p>The desktop is reset. In the list, choose <strong>GARDEN-DESKTOP</strong>. Press <strong>Show "
         "details</strong>, <strong>More actions</strong> and <strong>Remove</strong>. Tick <strong>I am ready to remove this device</strong>, "
         "then press <strong>Remove</strong>.</p>",
         ACCOUNT, [("pick", {"var": "pc", "to": "old"})] + press("details", "more", "remove") + [("turn", {"var": "sure", "on": True})] + press("final"),
         [done("gone", "old", "Only the old desktop has left the account", "Choose GARDEN-DESKTOP and follow the buttons to the last Remove.")],
         ["Choose GARDEN-DESKTOP.", "Press Show details.", "Press More actions.", "Press Remove.", "Tick the confirmation box.", "Press Remove."],
         "Read the name before you remove anything."),
    learn("Keeping the drive instead", "<p>Another safe choice is to take out the drive or memory card and keep it, and reset the PC as well "
          "where you can. The steps differ, so follow the maker's manual or ask a repair shop.</p>"
          "<p>If a PC cannot be sold, do not put it in the household bin. Councils and makers often run recycling schemes.</p>"),
    quiz("Tess has dragged every file to the Recycle Bin and emptied it. Is the PC ready to sell?",
         ["No, reset it and remove everything with Clean data", "Yes, an emptied bin means the files are gone",
          "Yes, as long as the desktop picture is changed", "No, but renaming the user account will finish it"],
         "Deleting can leave data behind. A reset with Clean data goes much further."),
    learn("What you know now", "<p>You can hand a PC on without handing over your files or leaving it on your account.</p>",
          remember=["Back up and check the copy.", "Reset PC, Remove everything, Clean data on.", "Leave a black screen alone for a while.",
                    "Remove the PC from your account afterwards."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
BACK_TO = {"link": "Back to the job list", "go": "main"}
JOBS = tool("Laptop hand-over", "tools", {"off": False, "vents": False, "verdict": "", "ink": "none", "cleaned": False, "drive": "",
                                          "backed": False, "checked": False, "clean": False, "reset": False, "removed": False}, {
    "main": {"title": "Job list", "body": [
        {"link": "1 Vents", "go": "vents"}, {"link": "2 Battery", "go": "battery"}, {"link": "3 Printer", "go": "printer"},
        {"link": "4 Drive", "go": "drive"}, {"link": "5 Hand over", "go": "hand"}]},
    "vents": {"title": "Fluffy vents", "body": [
        button("air", "Spray short bursts of air"), button("off", "Shut down and unplug"), button("vacuum", "Use the house vacuum"),
        {"note": "The vents are clear.", "when": {"vents": True}}, BACK_TO]},
    "battery": {"title": "Battery report", "body": [
        {"facts": [["Design capacity", "45,000 mWh"], ["Full charge capacity", "29,000 mWh"]]},
        {"choice": "What will you tell the new owner?", "var": "verdict",
         "options": [["new", "The battery is like new"], ["worn", "The battery has worn"], ["swollen", "The battery is swollen"]],
         "cases": [{"if": {"to": "new"}, "no": "A full charge now holds much less than the design figure."},
                   {"if": {"to": "swollen"}, "no": "These numbers show wear. They cannot show swelling."}, {"say": "Yes, it holds less than when new."}]},
        BACK_TO]},
    "printer": {"title": "Label printer", "body": [
        {"p": "The hand-over label must print clearly."},
        button("check", "Nozzle Check"), button("head", "Head Cleaning"),
        {"warn": "The test pattern has gaps.", "when": {"ink": "gaps"}}, {"note": "The test pattern is complete.", "when": {"ink": "good"}}, BACK_TO]},
    "drive": {"title": "Drive health", "body": [
        {"p": "The laptop has a SATA SSD. Windows shows no warning."},
        {"choice": "What does that mean?", "var": "drive",
         "options": [["safe", "The drive is proven healthy"], ["unknown", "It proves little, so back up"]],
         "cases": [{"if": {"to": "safe"}, "no": "Windows does not watch SATA drives in this way."}, {"say": "Yes. Back up anyway."}]},
        button("backup", "Back up the files"), {"note": "The backup is made.", "when": {"backed": True}}, BACK_TO]},
    "hand": {"title": "Hand over", "body": [
        button("look", "Open the copy and check it"), {"switch": "Clean data", "var": "clean"},
        button("wipe", "Reset PC and remove everything"), button("remove", "Remove device from account"),
        {"note": "The laptop has been reset.", "when": {"reset": True}},
        {"note": "The laptop is off the account.", "when": {"removed": True}}, BACK_TO]}},
    {"off": [{"set": {"off": True}, "say": "Off and unplugged."}],
     "air": [{"if": {"off": False}, "no": "Shut down and unplug first."}, {"set": {"vents": True}, "say": "You hold the fan still and use short bursts."}],
     "vacuum": [{"no": "A household vacuum can harm the fan or make static."}],
     "check": [{"if": {"cleaned": False}, "set": {"ink": "gaps"}}, {"set": {"ink": "good"}}],
     "head": [{"if": {"ink": "gaps"}, "set": {"cleaned": True, "ink": "none"}, "say": "Cleaned. Now check again."},
              {"no": "Only clean when a Nozzle Check shows gaps."}],
     "backup": [{"set": {"backed": True}, "say": "Files copied."}],
     "look": [{"if": {"backed": False}, "no": "There is no copy yet. Look at the Drive job."}, {"set": {"checked": True}, "say": "The files open."}],
     "wipe": [{"if": {"checked": False}, "no": "Back up and check the copy first."}, {"if": {"clean": False}, "no": "Turn on Clean data first."},
              {"set": {"reset": True}, "busy": "Resetting..."}],
     "remove": [{"if": {"reset": False}, "no": "Reset the laptop before you remove it from the account."}, {"set": {"removed": True}}]})


def job(page, *acts):
    return [("go", {"page": page})] + list(acts) + [("go", {"page": "main"})]


final = lesson("computer-2-section-5-quiz-and-project", "Section 5 Quiz and Project", "Test what you know, then get a laptop ready for a new owner.",
    quiz("How should you spray compressed air into the vents of a laptop?",
         ["In short bursts, with the can held upright", "In one long blast, with the can upside down",
          "From very close, with the laptop switched on", "In slow circles, with the can lying on its side"],
         "Short bursts from an upright can, with the PC off."),
    quiz("Which pair of numbers in a battery report shows how worn a battery is?",
         ["Design capacity and full charge capacity", "Screen size and the number of fan speeds",
          "Processor speed and installed memory size", "Drive temperature and remaining free space"],
         "Compare what it could hold when new with what it holds now."),
    quiz("What should you do after a printer head cleaning?",
         ["Print a nozzle check to see the result", "Switch off before the cycle has finished",
          "Run several more cleanings straight away", "Take the ink out and leave the lid open"],
         "A second check shows whether the gaps have gone."),
    quiz("A drive warning appears. Which job comes before all the others?",
         ["Copy your important files somewhere else", "Install the newest games to test the drive",
          "Restart again and again until it clears", "Wipe the drive so that it can start fresh"],
         "The files may not be readable later, so save them now."),
    quiz("Which reset choices suit a PC that you are giving away?",
         ["Remove everything, with Clean data turned on", "Keep my files, with Clean data turned off",
          "Keep my files, then delete the photos by hand", "Remove only apps and leave the documents"],
         "The new owner should get a PC without your files."),
    quiz("A laptop's lid will not close and its base bulges. What is the right step?",
         ["Stop, unplug, switch off and get expert help", "Charge it fully before anyone looks at it",
          "Squeeze the base until the lid closes again", "Post it to the maker in an ordinary parcel"],
         "These can be signs of a swollen battery."),
    task("Project: the seed club laptop", "<p>Ivan's old laptop is going to the seed club. Its vents are fluffy, and you must finish five jobs "
         "from the list. Work through <strong>1 Vents</strong>, <strong>2 Battery</strong>, <strong>3 Printer</strong>, <strong>4 Drive"
         "</strong> and <strong>5 Hand over</strong>. Each page has its own buttons. A wrong move is refused with a reason.</p>",
         JOBS,
         job("vents", *press("off", "air")) + job("battery", ("choose", {"var": "verdict", "to": "worn"}))
         + job("printer", *press("check", "head", "check")) + job("drive", ("choose", {"var": "drive", "to": "unknown"}), *press("backup"))
         + job("hand", *press("look"), ("turn", {"var": "clean", "on": True}), *press("wipe", "remove")),
         [done("vents", True, "The vents are clean", "In 1 Vents, make the laptop safe, then use air."),
          done("verdict", "worn", "The battery's state is reported correctly", "In 2 Battery, compare the two numbers."),
          done("ink", "good", "The printer prints a complete pattern", "In 3 Printer, check, clean, then check again."),
          done("drive", "unknown", "The quiet drive is judged correctly", "In 4 Drive, say what no warning means."),
          done("removed", True, "The laptop is wiped and off the account", "In 5 Hand over, check the copy, turn on Clean data, reset, then remove.")],
         ["In 1 Vents, press Shut down and unplug, then Spray short bursts of air.", "In 2 Battery, choose The battery has worn.",
          "In 3 Printer, press Nozzle Check, Head Cleaning, then Nozzle Check.", "In 4 Drive, choose It proves little, so back up.",
          "Press Back up the files.", "In 5 Hand over, press Open the copy and check it.", "Turn on Clean data.",
          "Press Reset PC and remove everything.", "Press Remove device from account."],
         "Go down the list in order. The last job needs the backup from job 4.", project=True),
    learn("What you know now", "<p>You can keep a PC cool, care for its battery and printer, act on a drive warning and pass a PC on safely. "
          "If you would like to learn more about Windows itself, try the <a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
          remember=["Make things safe before you clean or reach in.", "Read what the report or the test shows before you act.",
                    "Back up before anything risky.", "Wipe a PC before it leaves you."]),
)

L = [heat, battery, printer, failing, passon, final]

if __name__ == "__main__":
    write(5, L)
