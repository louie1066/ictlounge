"""Computer Essentials Advanced, Section 2: Repair by Command. See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section: drawn by computer_diagrams3_s2.py.
ADMIN, NORMAL = "C:\\Windows\\System32>", "C:\\Users\\Tess>"


def term_win(title, prompt, variables, commands, words, intro=(), tips=()):
    """A step's "win" for the practice command window."""
    return {"lab": "term", "title": title, "prompt": prompt, "vars": variables, "words": words, "intro": list(intro),
            "commands": [{"like": like, "cases": cases} for like, cases in commands], "tips": [{"like": a, "tip": b} for a, b in tips]}


def typed(*lines):
    return [("type", {"line": line}) for line in lines]


def done(what, value, label, fail):
    return check("is", label, fail, what="v." + what, is_=value)


def dism(switch):
    """A pattern for DISM /Online /Cleanup-Image <switch>: any order, with or without .exe."""
    return f"^dism(\\.exe)?(?=.*/online)(?=.*/cleanup-image)(?=.*/{switch})( ?/(online|cleanup-image|{switch}))+$"


def dism_out(message):
    return ["Deployment Image Servicing and Management tool", "[==========================100.0%==========================]", message,
            "The operation completed successfully."]


SFC = "^sfc ?/scannow$"
SFC_START = ["Beginning system scan.", "Verification 100% complete."]
SFC_CLEAN = "Windows Resource Protection did not find any integrity violations."
SFC_FIXED = "Windows Resource Protection found corrupt files and successfully repaired them."
SFC_STUCK = "Windows Resource Protection found corrupt files but was unable to fix some of them."
SFC_NOADMIN = "You must be an administrator running a console session in order to use the sfc utility."

# ---------------------------------------------------------------- 1. Terminal as administrator
OPEN = {"lab": "tool", "title": "Tess's PC", "icon": "tools", "vars": {"opened": False}, "start": "main",
        "pages": {
            "main": {"title": "Desktop", "body": [{"p": "A Terminal window without administrator rights has refused a command."},
                                                   {"button": "start", "label": "Right-click Start", "primary": True}]},
            "menu": {"title": "Start button menu", "body": [{"button": "plain", "label": "Terminal"}, {"button": "admin", "label": "Terminal (Admin)"}]},
            "uac": {"title": "User Account Control", "body": [
                {"h": "Do you want to allow this app to make changes to your device?"},
                {"facts": [["App", "Terminal"], ["Who started it", "You, a moment before"]]},
                {"button": "yes", "label": "Yes", "primary": True}, {"button": "no", "label": "No"}]},
            "admin": {"title": "Administrator: Terminal", "body": [{"note": "This window has administrator rights. Repair commands will run here."}]}},
        "buttons": {
            "start": [{"go": "menu"}],
            "plain": [{"no": "That opens a normal window again. The command would be refused a second time."}],
            "admin": [{"go": "uac"}],
            "yes": [{"set": {"opened": True}, "go": "admin"}],
            "no": [{"no": "No stops the window from opening. You asked for it yourself, so this one is expected."}]}}

admin = lesson("terminal-as-administrator", "Terminal as Administrator", "Open a command window with full rights, and know when you need one.",
    learn("Two kinds of window", warn("An administrator window can change or remove almost anything. Run only commands that you understand. "
          "If the PC is not yours, work with an adult.")
          + "<p>Most of the time a command window has ordinary rights. An <strong>elevated</strong> window has administrator rights, so it may "
          "change Windows itself. Tess needs one to repair the garden's PCs.</p><!--term-->",
          terms=[term("Elevated", "Running with administrator rights.")]),
    learn("The question Windows asks", "<p><strong>User Account Control</strong>, or <strong>UAC</strong>, checks with you before an app gets "
          "those rights. It asks: <em>Do you want to allow this app to make changes to your device?</em> On some accounts it wants an "
          "administrator password.</p><!--term-->"
          "<p>Read the app name first. Choose <strong>No</strong> if a question appears that you did not expect.</p>",
          terms=[term("User Account Control", "The Windows question that guards administrator rights.")],
          image=pic("uac-question.svg", "A Windows question asking whether an app may make changes, with Yes and No buttons.")),
    learn("How to open one", "<p>Press <strong>Win+X</strong>, or right-click Start, and choose <strong>Terminal (Admin)</strong>. Terminal "
          "opens <strong>PowerShell</strong> unless someone has changed that setting.</p>"
          "<p>For <strong>Command Prompt</strong>, type <code>cmd</code> in Search, right-click <strong>Command Prompt</strong> and choose "
          "<strong>Run as administrator</strong>. The repair commands in this section work in both.</p>"),
    task("Your turn: meet a refusal", "<p>Tess opened an ordinary window by mistake. Type <code>sfc /scannow</code>, a command that checks "
         "Windows files, and press Enter. Read what comes back.</p>",
         term_win("Command Prompt", NORMAL, {"tried": False},
                  [(SFC, [{"set": {"tried": True}, "out": [SFC_NOADMIN], "tip": "The command is spelled correctly. The window lacks the rights to run it."}])],
                  ["sfc", "/scannow"], tips=[("sfc", "Type sfc, a space, then /scannow.")]),
         typed("sfc /scannow"),
         [done("tried", True, "You have seen the refusal", "Type sfc /scannow and press Enter.")],
         ["Type sfc /scannow.", "Press Enter."],
         "Two parts with one space between them."),
    learn("Which window is this?", "<p>Check before you type. An elevated window often has <strong>Administrator</strong> in its title. "
          "A Command Prompt opened this way often starts in <code>C:\\Windows\\System32</code>, while a normal one starts in your own user "
          "folder.</p>"
          "<p>A refusal that mentions administrator, elevated rights or <em>Access Denied</em> is another clue.</p>",
          image=pic("two-windows.svg", "A normal command window beside an administrator command window with different titles and folders.")),
    task("Your turn: open the right window", "<p>Press <strong>Right-click Start</strong> and choose <strong>Terminal (Admin)</strong>. "
         "Read the app name in the question, then press <strong>Yes</strong>.</p>",
         OPEN, [("press", {"id": "start"}), ("press", {"id": "admin"}), ("press", {"id": "yes"})],
         [done("opened", True, "An administrator Terminal is open", "Choose Terminal (Admin), then answer Yes.")],
         ["Press Right-click Start.", "Press Terminal (Admin).", "Press Yes."],
         "Look for the word Admin in the menu."),
    fill("Complete the sentences.",
         ["A window with administrator rights is called [[elevated]].", "Windows asks for approval with [[UAC]].",
          "Right-click Start and choose Terminal [[(Admin)]]."],
         ["hidden", "DNS", "(Safe)"],
         "Elevated, approved through UAC, opened from the Start button menu."),
    quiz("A UAC question appears, but you did not open anything. What should you do?",
         ["Choose No and find out what asked", "Choose Yes so that the box goes away", "Type your password and carry on",
          "Leave it and open more programs"],
         "Approve only what you started and recognise."),
    learn("A note about sudo", "<p>Windows 11 version 24H2 or later has a command called <strong>sudo</strong>, which raises the rights of one "
          "command from a normal window. It must first be switched on under <strong>Settings</strong>, <strong>System</strong>, "
          "<strong>Advanced</strong>.</p>"
          "<p>Microsoft warns that some ways of setting it up can be abused. Leave it off unless you have a clear need. An administrator "
          "window does the job.</p>"),
    learn("What you know now", "<p>You can tell the two kinds of window apart, open an elevated one and answer the Windows question with "
          "care. Before you type a repair command, look at the window and check that it has the rights the job needs. If you did not expect "
          "a question from Windows, say no and find out why it appeared.</p>",
          remember=["Elevated means administrator rights.", "Win+X, then Terminal (Admin).", "Say No to questions you did not expect."]),
)

# ---------------------------------------------------------------- 2. Check a drive
FS_HEAD = ["The type of the file system is NTFS."]
READ_OUT = FS_HEAD + ["WARNING!  /F parameter not specified.", "Running CHKDSK in read-only mode.",
                      "Stage 1: Examining basic file system structure ...", "File verification completed.", "...",
                      "Windows has scanned the file system and found no problems.", "No further action is required."]
LOCKED = ["Chkdsk cannot run because the volume is in use by another process.",
          "Would you like to schedule this volume to be checked the next time the system restarts? (Y/N)"]

READ = term_win("Administrator: Command Prompt", ADMIN, {"read": False},
                [("^chkdsk( c:)?$", [{"set": {"read": True}, "out": READ_OUT, "tip": "Nothing was changed. This was a report only."}]),
                 ("^chkdsk( c:)? ?/[frx]( .*)?$", [{"bad": True, "out": ["(Stopped by the course)"],
                                                    "tip": "That switch repairs. Start by looking only, with no switch."}])],
                ["chkdsk C:", "chkdsk C: /f", "chkdsk C: /r"])

FIX = term_win("Administrator: Command Prompt", ADMIN, {"asking": False, "booked": False},
               [("^chkdsk c: ?/f$", [{"set": {"asking": True}, "out": FS_HEAD + LOCKED, "prompt": "(Y/N)"}]),
                ("^y(es)?$", [{"if": {"asking": True}, "set": {"asking": False, "booked": True}, "prompt": ADMIN,
                               "out": ["(The check is now booked for the next restart)"],
                               "tip": "Save your work before you restart. Do not interrupt the check once it starts."},
                              {"bad": True, "out": ["Nothing is waiting for an answer."]}]),
                ("^no?$", [{"if": {"asking": True}, "set": {"asking": False}, "prompt": ADMIN, "out": ["(No check is booked)"],
                            "tip": "The drive still has its errors. Run chkdsk C: /f again and answer Y."},
                           {"bad": True, "out": ["Nothing is waiting for an answer."]}]),
                ("^chkdsk c: ?/r$", [{"bad": True, "out": ["(Stopped by the course)"],
                                      "tip": "/r also searches for bad sectors and takes much longer. Tess only needs /f here."}]),
                ("^chkdsk( c:)?$", [{"out": FS_HEAD + ["Running CHKDSK in read-only mode.", "..."],
                                     "tip": "A look only. To repair, add /f."}])],
               ["chkdsk C:", "chkdsk C: /f", "chkdsk C: /r", "yes"],
               intro=["(Practice: the files are backed up. An earlier check of C: found errors.)"])

drive = lesson("check-a-drive", "Check a Drive with chkdsk", "Look for errors first, then repair them with care.",
    learn("What chkdsk checks", "<p>Windows keeps an index of every file and folder on a drive. That organisation is the <strong>file system"
          "</strong>, and <code>chkdsk</code> checks it from an administrator window. You name the drive by its letter, as in <code>chkdsk C:"
          "</code>.</p><!--term-->"
          "<p>If a drive may be failing, copy your files before you try any repair. A long check works the drive hard.</p>",
          terms=[term("File system", "The way a drive keeps track of its files and folders.")]),
    learn("Look before you fix", "<p>With no <strong>switch</strong>, an extra code such as <code>/f</code>, chkdsk only reads. It reports and "
          "fixes nothing.</p>"
          "<p>On a drive that is busy, this quick look may report errors that are not really there. Read the last lines of the report to see "
          "what it decided.</p>"),
    task("Your turn: look only", "<p>Tess wants a report on drive C: with no changes. Type the command and press Enter.</p>",
         READ, typed("chkdsk C:"),
         [done("read", True, "A read-only check of C: has run", "Type chkdsk C: with no switch and press Enter.")],
         ["Type chkdsk C:", "Press Enter."],
         "The command, a space, then the drive letter with a colon."),
    learn("Three switches", table(["Command", "What it does"],
                                  ["<code>chkdsk C: /scan</code>", "Checks while Windows runs (NTFS drives)"],
                                  ["<code>chkdsk C: /f</code>", "Fixes file system errors"],
                                  ["<code>chkdsk C: /r</code>", "Fixes errors and searches for bad sectors"])
          + "<p>A <strong>bad sector</strong> is a damaged spot that may not read properly. <code>/r</code> includes <code>/f</code> and can "
          "take a long time, especially on a large drive. On the older FAT type of drive, a repair can lose data.</p><!--term-->",
          terms=[term("Bad sector", "A small damaged area of a drive that may not read properly.")],
          image=pic("chkdsk-switches.svg", "Four chkdsk commands with what each does: look only, scan, fix and search for bad sectors.")),
    learn("Windows is using the drive", warn("A repair changes the drive. Back up your files first.")
          + "<p><code>/f</code> and <code>/r</code> need the drive to themselves. Windows is always using C:, so chkdsk asks to run at the next "
          "restart and waits for <strong>Y</strong> or <strong>N</strong>.</p>"
          "<p>Type <strong>Y</strong> to book it. After the check of the Windows drive, the PC restarts once more.</p>"),
    task("Your turn: book a repair", "<p>The files are backed up and drive C: has errors. Type <code>chkdsk C: /f</code> and press Enter. "
         "When Windows asks its question, type <code>Y</code> (or tap <strong>yes</strong>) and press Enter.</p>",
         FIX, typed("chkdsk C: /f", "Y"),
         [done("booked", True, "A repair of C: is booked for the next restart", "Run chkdsk C: /f, then answer Y to the question.")],
         ["Type chkdsk C: /f and press Enter.", "Type Y and press Enter."],
         "Read the question to the end before you answer."),
    learn("Let it finish", "<p>A check booked for the restart runs before Windows opens, and a large drive can take a long time. Do not switch off "
          "in the middle, and keep a laptop plugged in.</p>"
          "<p>If it is stopped, the drive should not be any worse, and running chkdsk again should finish the job. Waiting is still the safer "
          "choice.</p>"),
    fill("Complete the commands.",
         ["To look only, type chkdsk [[C:]] on its own.", "To fix errors, add [[/f]].", "To search for bad sectors too, add [[/r]]."],
         ["/y", "/q", "D"],
         "No switch looks, /f fixes, /r also searches for bad sectors."),
    quiz("Ivan runs chkdsk C: with no switch. What happens to the drive?",
         ["It is read and reported, with nothing changed", "All its errors are fixed while Windows runs",
          "It is wiped and then set up again from new", "Its bad sectors are searched for and repaired"],
         "Without a switch, chkdsk only reads."),
    learn("What you know now", "<p>You can check a drive without changing it, choose a switch and answer the question about restarting. A repair "
          "can take a long time, so start it when the PC is not needed, and keep your own copy of anything that matters.</p>",
          remember=["Back up before any repair.", "No switch means look only.", "/f fixes, /r takes much longer.", "Y books the check for a restart."]),
)

# ---------------------------------------------------------------- 3. Repair Windows files
REPAIR = term_win("Administrator: Command Prompt", ADMIN, {"checked": False, "restored": False, "fixed": False},
                  [(dism("checkhealth"), [{"if": {"restored": False}, "set": {"checked": True}, "out": dism_out("The component store is repairable.")},
                                          {"out": dism_out("No component store corruption detected.")}]),
                   (dism("restorehealth"), [{"set": {"restored": True}, "out": dism_out("The restore operation completed successfully.")}]),
                   (SFC, [{"if": {"restored": False}, "out": SFC_START + [SFC_STUCK],
                           "tip": "sfc needs good copies to work from. Repair the store with DISM, then run sfc again."},
                          {"set": {"fixed": True}, "out": SFC_START + [SFC_FIXED]}])],
                  ["DISM", "/Online", "/Cleanup-Image", "/CheckHealth", "/RestoreHealth", "sfc", "/scannow"],
                  tips=[("dism", "DISM needs /Online, /Cleanup-Image and then what to do, with spaces between.")])

NEXT = {"lab": "match",
        "boxes": [{"id": "restore", "label": "Run RestoreHealth"}, {"id": "sfc", "label": "Run sfc"}, {"id": "stop", "label": "Stop: all done"},
                  {"id": "log", "label": "Read the log"}, {"id": "safe", "label": "Try Safe Mode"}],
        "cards": [{"id": "able", "label": "The component store is repairable", "box": "restore", "why": "Damage was found and it can be repaired."},
                  {"id": "rest", "label": "The restore operation completed successfully", "box": "sfc", "why": "The good copies are ready, so sfc comes next."},
                  {"id": "none", "label": "sfc: did not find any integrity violations", "box": "stop", "why": "Nothing is wrong with the protected files."},
                  {"id": "fixed", "label": "sfc: successfully repaired them", "box": "stop", "why": "The damaged files have been repaired."},
                  {"id": "some", "label": "sfc: unable to fix some of them", "box": "log", "why": "The log names the files that are still damaged."},
                  {"id": "cant", "label": "sfc: could not perform the operation", "box": "safe", "why": "Run sfc again in Safe Mode."}]}

repair = lesson("repair-windows-files", "Repair Windows Files", "Use DISM and sfc in the right order and act on what they say.",
    learn("Damaged system files", "<p><strong>System files</strong> are the files that Windows itself runs on. A crash or a faulty drive can "
          "damage them, and then odd errors may appear.</p><!--term-->"
          "<p>Two commands can help: <code>DISM</code> and <code>sfc</code>. Both need an administrator window. Back up your files and have a "
          "restore point before repairs, in case the trouble is bigger than it looks.</p>",
          terms=[term("System files", "The files that Windows needs in order to work.")]),
    learn("DISM first, then sfc", "<p><code>sfc</code> replaces damaged system files with good copies. It takes them from a store that Windows "
          "keeps, called the <strong>component store</strong>.</p><!--term-->"
          "<p>If the store is damaged, sfc has nothing good to copy. <code>DISM</code> repairs the store, so it goes first. Then "
          "<code>sfc /scannow</code> repairs the files.</p>",
          terms=[term("Component store", "Windows' own supply of files used for repairs.")],
          image=pic("repair-order.svg", "Two steps in order: DISM repairs the store of good copies, then sfc repairs the system files.")),
    learn("Three DISM checks", "<p>Each starts with <code>DISM /Online /Cleanup-Image</code>, and <code>/Online</code> means the Windows that "
          "is running now. Then add one of these:</p>"
          + table(["Ending", "What it does"],
                  ["<code>/CheckHealth</code>", "Asks whether damage is already noted"],
                  ["<code>/ScanHealth</code>", "Searches the store for damage"],
                  ["<code>/RestoreHealth</code>", "Repairs the store"])
          + "<p>RestoreHealth gets files from Windows Update, so connect to the internet. It may take several minutes.</p>"),
    learn("Read the message", table(["DISM says", "Meaning"],
                                    ["No component store corruption detected.", "Nothing to repair"],
                                    ["The component store is repairable.", "Run RestoreHealth"],
                                    ["The restore operation completed successfully.", "Repaired: run sfc"])
          + "<p>Each report ends with <em>The operation completed successfully</em>. That line alone only means the command ran. Look at the "
          "line above it.</p>"),
    task("Your turn: repair in order", "<p>The potting shed PC shows odd errors. Run <code>DISM /Online /Cleanup-Image /CheckHealth</code>. "
         "Read the message. Then run the same command ending in <code>/RestoreHealth</code>, and finish with <code>sfc /scannow</code>.</p>",
         REPAIR, typed("DISM /Online /Cleanup-Image /CheckHealth", "DISM /Online /Cleanup-Image /RestoreHealth", "sfc /scannow"),
         [done("checked", True, "The store has been checked", "Run DISM with /CheckHealth first."),
          done("restored", True, "The store has been repaired", "Run DISM with /RestoreHealth."),
          done("fixed", True, "sfc has repaired the files", "After RestoreHealth, run sfc /scannow.")],
         ["Run DISM /Online /Cleanup-Image /CheckHealth.", "Run DISM /Online /Cleanup-Image /RestoreHealth.", "Run sfc /scannow."],
         "Check, restore, then scan."),
    learn("What sfc says", "<p>Keep the window open until it shows <em>Verification 100% complete</em>. Each result begins with <em>Windows "
          "Resource Protection</em>:</p>"
          + bullets("<em>did not find any integrity violations</em>: nothing was wrong.",
                    "<em>found corrupt files and successfully repaired them</em>: fixed.",
                    "<em>found corrupt files but was unable to fix some of them</em>: read the log.",
                    "<em>could not perform the requested operation</em>: run it in Safe Mode.")),
    task("Your turn: what comes next?", "<p>Sort each message by the step that follows it. Click, or tap, a card, then a box.</p>",
         NEXT, [("put", {"card": c["id"], "box": c["box"]}) for c in NEXT["cards"]],
         [check("is", "Every message has the right next step", "A wrong box tells you why. Place the cards that are left.", what="done", is_=True)],
         ["Put repairable in Run RestoreHealth.", "Put restore completed in Run sfc.", "Put no violations in Stop: all done.",
          "Put successfully repaired in Stop: all done.", "Put unable to fix in Read the log.", "Put could not perform in Try Safe Mode."],
         "Think about what each message says is still wrong."),
    fill("Put the repair in order.",
         ["First, [[DISM]] repairs the store of good files.", "Then [[sfc]] repairs the system files.", "RestoreHealth needs the [[internet]] for new copies."],
         ["chkdsk", "winget", "printer"],
         "DISM supplies the copies that sfc uses."),
    quiz("Why is DISM RestoreHealth run before sfc?",
         ["It repairs the copies that sfc works from", "It makes the drive faster before the scan",
          "It backs up your photos before any repair", "It removes apps that might slow sfc down"],
         "sfc can only copy good files if the store is healthy."),
    learn("What you know now", "<p>You can repair Windows files in a sensible order and pick the next step from the message. These commands mend "
          "Windows itself. They are not a way to get back your own photos or documents, so keep backing those up.</p>",
          remember=["DISM first, then sfc.", "Read the line above 'completed successfully'.", "Wait for Verification 100% complete."]),
)

# ---------------------------------------------------------------- 4. winget
APP = "Microsoft.PowerToys"
INSTALL_LIKE = "^winget install(?=.* --id[ =]microsoft\\.powertoys\\b)( (--id[ =]microsoft\\.powertoys|-e|--exact|--source[ =]winget))+$"

INSTALL = term_win("Command Prompt", NORMAL, {"found": False, "asking": False, "installed": False},
                   [("^winget search (\")?power ?toys(\")?$", [{"set": {"found": True}, "out": ["Name        Id                    Source",
                                                                                           "PowerToys   " + APP + "   winget"],
                                                            "tip": "A real table looks a little different. Copy the Id exactly."}]),
                    (INSTALL_LIKE, [{"if": {"installed": True}, "out": ["(PowerToys is already installed)"]},
                                    {"if": {"found": True}, "set": {"asking": True}, "prompt": "(Y/N)",
                                     "out": ["This app comes with a licence.", "Do you agree to its terms? (Y/N)"],
                                     "tip": "A real question is worded differently. Read the terms before you answer."},
                                    {"bad": True, "out": ["(Stopped by the course)"], "tip": "Search first, so that you know the Id is right."}]),
                    ("^winget install .*--accept", [{"bad": True, "out": ["(Stopped by the course)"],
                                                     "tip": "That switch agrees to terms for you. Leave it off and read the question."}]),
                    ("^winget install \"?power ?toys\"?$", [{"bad": True, "out": ["(Stopped by the course)"],
                                                             "tip": "A name can match the wrong thing. Use --id and the Id from the search, then -e."}]),
                    ("^y(es)?$", [{"if": {"asking": True}, "set": {"asking": False, "installed": True}, "prompt": NORMAL,
                                   "out": ["(PowerToys is installed)"]}, {"bad": True, "out": ["Nothing is waiting for an answer."]}]),
                    ("^no?$", [{"if": {"asking": True}, "set": {"asking": False}, "prompt": NORMAL, "out": ["(Not installed)"],
                                "tip": "Saying no to the terms means no app. Tess has read them and is happy, so run the install again."},
                               {"bad": True, "out": ["Nothing is waiting for an answer."]}])],
                   ["winget", "search", "powertoys", "install", "--id", APP + " -e", "yes"])

UPGRADE = term_win("Command Prompt", NORMAL, {"listed": False, "updated": False},
                   [("^winget upgrade$", [{"if": {"updated": False}, "set": {"listed": True},
                                           "out": ["Updates are available:", APP, "Git.Git", "(a list only: nothing has changed)"]},
                                          {"set": {"listed": True}, "out": ["Updates are available:", "Git.Git"]}]),
                    ("^winget upgrade --id[ =]microsoft\\.powertoys( -e| --exact)?$", [
                        {"if": {"listed": False}, "bad": True, "out": ["(Stopped by the course)"], "tip": "Look at the list first, with winget upgrade."},
                        {"set": {"updated": True}, "out": ["(PowerToys is updated)"]}]),
                    ("^winget upgrade --all$", [{"bad": True, "out": ["(Stopped by the course)"],
                                                 "tip": "That updates everything listed. Ivan is in the middle of a job that uses Git, so update only PowerToys."}])],
                   ["winget", "upgrade", "--all", "--id", APP])

winget = lesson("winget", "Install Apps with winget", "Find, install and update apps by typing a command.",
    learn("Apps by command", "<p><code>winget</code> is the Windows <strong>package manager</strong>: a tool that finds, installs and updates "
          "apps from known lists. Windows 11 gets it with an app called <strong>App Installer</strong>.</p><!--term-->"
          "<p>If winget is missing soon after a first sign-in, Windows may still be setting it up. App Installer is updated through Microsoft "
          "Store.</p>",
          terms=[term("Package manager", "A tool that installs, updates and removes apps for you.")]),
    learn("Use a normal window", warn("Installing an app lets its maker's code run on the PC. Install only apps that you know and trust.")
          + "<p>Run winget in a <strong>normal</strong> window. If an app needs more rights, UAC asks you, and saying No stops the install. In "
          "an administrator window no question appears, so one safety check is lost.</p>"),
    learn("Search, then read the ID", "<p>Start with <code>winget search</code> and a name. The list shows each app's <strong>ID</strong>, "
          "a more exact label than its name.</p><!--term-->"
          "<p>winget looks in two sources: <code>winget</code>, the community list, and <code>msstore</code>, the Microsoft Store. If an app "
          "shows up twice, add <code>--source winget</code> or <code>--source msstore</code> to choose.</p>",
          terms=[term("Package ID", "The exact label that winget uses for one app.")],
          image=pic("winget-steps.svg", "Three steps with winget: search by name, check the ID, then install by ID.")),
    learn("Install by ID", "<p>Install with <code>winget install --id</code>, the ID, then <code>-e</code> for an exact match. Capital letters "
          "matter with <code>-e</code>.</p>"
          "<p>You may be asked to accept a licence. If you say no, the app is not installed. There are switches that accept for you, but read "
          "and answer yourself.</p>"),
    task("Your turn: add PowerToys", "<p>Tess wants PowerToys, a set of extra tools from Microsoft. Type <code>winget search powertoys</code>. "
         "Then install it with <code>--id " + APP + "</code> and <code>-e</code>. Answer the licence question with <code>Y</code> (or tap <strong>yes</strong>).</p>",
         INSTALL, typed("winget search powertoys", "winget install --id " + APP + " -e", "Y"),
         [done("found", True, "The app has been searched for", "Run winget search powertoys first."),
          done("installed", True, "PowerToys is installed by its ID", "Install with --id and the Id, then -e, and answer Y.")],
         ["Type winget search powertoys.", "Type winget install --id " + APP + " -e.", "Type Y."],
         "Search, copy the Id, install, read, answer."),
    learn("List and update", "<p><code>winget list</code> shows the apps on the PC, and <code>winget uninstall</code> removes one.</p>"
          "<p><code>winget upgrade</code> alone only <em>lists</em> the updates. Look at it first. Then update one app with "
          "<code>--id</code>, or all with <code>--all</code>. Apps with an unknown version, and apps that have been pinned (held back), are "
          "skipped.</p>"),
    task("Your turn: update one app", "<p>Ivan is in the middle of a job that uses Git, a tool that programmers use, so leave it alone. Type <code>winget upgrade</code> "
         "to see the list. Then update only PowerToys, using <code>--id " + APP + "</code>.</p>",
         UPGRADE, typed("winget upgrade", "winget upgrade --id " + APP),
         [done("listed", True, "The list of updates has been read", "Run winget upgrade on its own."),
          done("updated", True, "Only PowerToys has been updated", "Run winget upgrade with --id and the PowerToys Id.")],
         ["Type winget upgrade.", "Type winget upgrade --id " + APP + "."],
         "The first command looks. The second changes one app."),
    fill("Complete the winget commands.",
         ["winget [[search]] finds an app by name.", "winget install --id picks the app by its [[ID]].",
          "winget [[upgrade]] on its own lists the updates."],
         ["delete", "colour", "format"],
         "Search, install by ID, and look at updates before you take them."),
    quiz("Which window suits an everyday winget install?",
         ["A normal window, so that UAC can ask you", "An administrator window, so that nothing asks",
          "A recovery window, before Windows has started", "A window with the internet connection turned off"],
         "A normal window keeps the Windows question as a safety check."),
    learn("What you know now", "<p>You can find an app, install it by its ID and choose which updates to take. A command is quick, so slow down "
          "at the two points that matter: checking the ID and reading what you are asked to agree to.</p>",
          remember=["Use a normal window.", "Search, then install by ID.", "Read the licence yourself.", "List updates before installing them."]),
)

# ---------------------------------------------------------------- 5. Something went wrong
STUCK = term_win("Administrator: Command Prompt", ADMIN, {"restored": False, "fixed": False},
                 [(dism("restorehealth"), [{"set": {"restored": True}, "out": dism_out("The restore operation completed successfully.")}]),
                  (SFC, [{"if": {"restored": False}, "out": SFC_START + [SFC_STUCK]},
                         {"set": {"fixed": True}, "out": SFC_START + [SFC_FIXED]}])],
                 ["DISM", "/Online", "/Cleanup-Image", "/RestoreHealth", "sfc", "/scannow"],
                 intro=SFC_START + [SFC_STUCK],
                 tips=[("^dsim", "Look at the first word. The letters are in the wrong order."), ("dism", "Check the spaces and the three parts after DISM.")])

FIXES = {"lab": "match",
         "boxes": [{"id": "admin", "label": "Use an admin window"}, {"id": "spell", "label": "Check the typing"},
                   {"id": "restart", "label": "Answer Y, restart"}, {"id": "safe", "label": "Try Safe Mode"}],
         "cards": [{"id": "sfc", "label": "You must be an administrator", "box": "admin", "why": "sfc needs administrator rights."},
                   {"id": "dism", "label": "Error: 740 Elevated permissions are required", "box": "admin", "why": "Elevated means administrator."},
                   {"id": "typo", "label": "'chkdks' is not recognized", "box": "spell", "why": "Two letters have changed places."},
                   {"id": "vol", "label": "The volume is in use by another process", "box": "restart", "why": "The check can run at the next restart."},
                   {"id": "perf", "label": "sfc could not perform the operation", "box": "safe", "why": "Run sfc again in Safe Mode."}]}

wrongly = lesson("when-commands-fail", "Something Went Wrong?", "Read an error message and choose a safe fix.",
    learn("Read it before you retype", "<p>An error is a clue. Read the whole message, including any number, before you try again.</p>"
          "<p>Ask three things. Did I type it correctly? Does this window have the rights? Is something else using what I want to change? Most "
          "trouble with the commands in this section comes from one of these.</p>",
          image=pic("read-the-message.svg", "A magnifying glass over an error message, with three questions about typing, rights and use.")),
    learn("Not enough rights", "<p>Each tool says it differently:</p>"
          + bullets("sfc: <em>You must be an administrator</em>", "DISM: <em>Error: 740 Elevated permissions are required</em>",
                    "chkdsk: <em>Access Denied</em> as you do not have sufficient privileges")
          + "<p>Close the window, open an administrator one and run the command again. The chkdsk message also says the disk may be locked by "
          "another process.</p>"),
    learn("Not recognised", "<p>If Windows says a command is <em>not recognized</em>, it could not find anything by that name. A typing slip "
          "is the usual cause, so check the letters and spaces.</p>"
          "<p>If it is <code>winget</code> that is not found, App Installer may be missing or not ready yet. Check it in Microsoft Store.</p>"),
    task("Your turn: match the fix", "<p>Put each message with its first fix. Click, or tap, a card, then a box.</p>",
         FIXES, [("put", {"card": c["id"], "box": c["box"]}) for c in FIXES["cards"]],
         [check("is", "Every message has the right fix", "A wrong box tells you why. Place the cards that are left.", what="done", is_=True)],
         ["Put administrator in Use an admin window.", "Put Error: 740 in Use an admin window.", "Put chkdks in Check the typing.",
          "Put volume in use in Answer Y, restart.", "Put could not perform in Try Safe Mode."],
         "Rights, typing, or something in use?"),
    learn("Volume in use", "<p>A <strong>volume</strong> is a drive as Windows sees it, such as C:. It cannot be repaired while something is "
          "using it.</p>"
          "<p>When chkdsk offers to run at the next restart, type <strong>Y</strong>. Then save your work and restart when it suits you.</p>"),
    learn("sfc could not fix some files", "<p>Run DISM with <code>/RestoreHealth</code>, then <code>sfc /scannow</code> again. A <strong>log"
          "</strong> is a record that a tool writes as it works. The one for sfc is <code>C:\\Windows\\Logs\\CBS\\CBS.log</code>.</p><!--term-->"
          "<p>If files are still damaged, do not swap them by hand. Back up, then use the Windows recovery options, or ask someone with more "
          "experience.</p>",
          terms=[term("Log", "A file where a tool records what it did and what went wrong.")]),
    task("Your turn: try again properly", "<p>sfc reports that it could not fix some files. Run <code>DISM /Online /Cleanup-Image "
         "/RestoreHealth</code>, then run <code>sfc /scannow</code> once more.</p>",
         STUCK, typed("DISM /Online /Cleanup-Image /RestoreHealth", "sfc /scannow"),
         [done("restored", True, "The store of good files is repaired", "Run DISM with /RestoreHealth."),
          done("fixed", True, "A second sfc scan has repaired the files", "After DISM, run sfc /scannow again.")],
         ["Run DISM /Online /Cleanup-Image /RestoreHealth.", "Run sfc /scannow."],
         "Repair the supply of copies first."),
    fill("Complete the fixes.",
         ["An [[Access Denied]] message often means you need an admin window.", "A command that is not [[recognized]] may be typed wrongly.",
          "A record that a tool writes is called a [[log]]."],
         ["Verification", "upgraded", "switch"],
         "Rights, typing and the record of what happened."),
    quiz("DISM shows Error: 740 about elevated permissions. What is the fix?",
         ["Run it again in an administrator window", "Run it again with the network turned off",
          "Delete the DISM log and then restart", "Format drive C: and install Windows again"],
         "DISM needs administrator rights."),
    learn("What you know now", "<p>You can read an error, work out the likely cause and pick a safe next step. If the same message keeps coming "
          "back, stop and make a note of its exact words. That note helps whoever you ask for help.</p>",
          remember=["Read the whole message.", "Check typing, rights and use.", "Volume in use: Y, then restart.",
                    "Do not replace Windows files by hand."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
OUT_ADMIN = ["(You need an administrator window for this)"]
HEALTH = term_win("Practice window", ADMIN, {"admin": True, "scanned": False, "checked": False, "restored": False, "fixed": False, "listed": False},
                  [("^chkdsk c: ?/scan$", [{"if": {"admin": False}, "bad": True, "out": OUT_ADMIN},
                                           {"set": {"scanned": True}, "out": FS_HEAD + ["...", "Windows has scanned the file system and found no problems."]}]),
                   ("^chkdsk( c:)? ?/[frx]$", [{"bad": True, "out": ["(Stopped by the course)"], "tip": "A health check starts gently. Use /scan."}]),
                   (dism("checkhealth"), [{"if": {"admin": False}, "bad": True, "out": OUT_ADMIN},
                                          {"if": {"scanned": False}, "bad": True, "out": ["(Not yet)"], "tip": "Check the drive first."},
                                          {"if": {"restored": False}, "set": {"checked": True}, "out": dism_out("The component store is repairable.")},
                                          {"out": dism_out("No component store corruption detected.")}]),
                   (dism("restorehealth"), [{"if": {"admin": False}, "bad": True, "out": OUT_ADMIN},
                                            {"if": {"checked": False}, "bad": True, "out": ["(Not yet)"], "tip": "Find out first, with CheckHealth."},
                                            {"set": {"restored": True}, "out": dism_out("The restore operation completed successfully.")}]),
                   (SFC, [{"if": {"admin": False}, "bad": True, "out": [SFC_NOADMIN]},
                          {"if": {"restored": False}, "out": SFC_START + [SFC_STUCK], "tip": "sfc needs a healthy store. Deal with DISM first."},
                          {"set": {"fixed": True}, "out": SFC_START + [SFC_FIXED]}]),
                   ("^exit$", [{"if": {"admin": True}, "set": {"admin": False}, "prompt": NORMAL, "out": ["(Now in a normal window)"]},
                               {"bad": True, "out": ["(You are already in the normal window)"]}]),
                   ("^winget upgrade$", [{"if": {"admin": True}, "bad": True, "out": ["(Stopped by the course)"],
                                          "tip": "Use a normal window for winget. Type exit to leave this one."},
                                         {"if": {"fixed": False}, "bad": True, "out": ["(Not yet)"], "tip": "Repair Windows before you look at apps."},
                                         {"set": {"listed": True}, "out": ["Updates are available:", APP]}]),
                   ("^winget upgrade .+", [{"bad": True, "out": ["(Stopped by the course)"], "tip": "Only list the updates today. Install nothing."}])],
                  ["chkdsk C: /scan", "DISM /Online /Cleanup-Image", "/CheckHealth", "/RestoreHealth", "sfc /scannow", "exit", "winget upgrade"])

final = lesson("computer-3-section-2-quiz-and-project", "Section 2 Quiz and Project", "Test what you know, then give a PC a health check.",
    quiz("Which command checks drive C: without changing anything?",
         ["chkdsk C: with no switch added", "chkdsk C: with /f added to it", "chkdsk C: with /r added to it", "sfc /scannow with C: added"],
         "With no switch, chkdsk only reads and reports."),
    quiz("chkdsk says the volume is in use and asks (Y/N). What does Y do?",
         ["Books the check for the next restart", "Stops the program that uses the drive",
          "Runs the check at once, without a lock", "Cancels the check and closes the window"],
         "The drive can be locked before Windows is fully running."),
    quiz("What is the sensible order for repairing Windows files?",
         ["DISM RestoreHealth, then sfc /scannow", "sfc /scannow, then chkdsk with /r on C:",
          "winget upgrade, then DISM CheckHealth", "chkdsk with /f, then winget install"],
         "DISM repairs the copies that sfc uses."),
    quiz("Which window should Ivan use for winget install?",
         ["A normal one, so that UAC can ask", "An elevated one, so that UAC stays quiet", "A Safe Mode one, with no network",
          "A recovery one, before sign-in"],
         "The UAC question is a useful check before an app changes the PC."),
    quiz("What does winget upgrade do when typed on its own?",
         ["Lists the apps that have updates", "Installs every update at once", "Removes apps that are out of date",
          "Updates Windows to a new version"],
         "It lists. Installing needs --id or --all."),
    task("Project: the office PC health check",
         "<p>Tess's office PC needs a check. Your window has administrator rights and the files are backed up.</p>"
         + steps("Scan drive C: while Windows runs.", "Ask DISM with <code>/CheckHealth</code>.", "Repair what it finds with "
                 "<code>/RestoreHealth</code>.", "Repair files with <code>sfc</code>.",
                 "Type <code>exit</code> to reach a normal window.", "List app updates, but install none."),
         HEALTH,
         typed("chkdsk C: /scan", "DISM /Online /Cleanup-Image /CheckHealth", "DISM /Online /Cleanup-Image /RestoreHealth", "sfc /scannow",
               "exit", "winget upgrade"),
         [done("scanned", True, "Drive C: has been scanned", "Run chkdsk C: /scan."),
          done("restored", True, "The component store is repaired", "Run CheckHealth, read it, then RestoreHealth."),
          done("fixed", True, "Windows files are repaired", "Run sfc /scannow after DISM."),
          done("listed", True, "Updates were listed in a normal window", "Type exit, then winget upgrade.")],
         ["Run chkdsk C: /scan.", "Run DISM /Online /Cleanup-Image /CheckHealth.", "Run DISM /Online /Cleanup-Image /RestoreHealth.",
          "Run sfc /scannow.", "Type exit.", "Run winget upgrade."],
         "Drive first, then Windows files, then apps.", project=True),
    learn("What you know now", "<p>You can check a drive, repair Windows, handle apps and deal with errors. For more about typing commands, "
          "try the <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a>.</p>",
          remember=["Back up before repairs.", "Look before you fix.", "DISM, then sfc.", "Admin for repairs, normal for winget."]),
)

L = [admin, drive, repair, winget, wrongly, final]

if __name__ == "__main__":
    write(2, L)
