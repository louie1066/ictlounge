"""Computer Essentials Advanced, Section 7: Automate and Final Project (the last section of the series). See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section: drawn by computer_diagrams3_s7.py.


def tool(title, icon, variables, pages, buttons=None, **more):
    """A step's "win" for the tool activity. The first page is the start."""
    return {"lab": "tool", "title": title, "icon": icon, "vars": variables, "start": next(iter(pages)), "pages": pages, "buttons": buttons or {}, **more}


def button(id, label, primary=False, **more):
    return {"button": id, "label": label, **({"primary": True} if primary else {}), **more}


def press(i):
    return ("press", {"id": i})


def choose(var, to):
    return ("choose", {"var": var, "to": to})


def go(page):
    return ("go", {"page": page})


def turn(var, on):
    return ("turn", {"var": var, "on": on})


def done(what, value, label, fail):
    return check("is", label, fail, what="v." + what, is_=value)


# ---------------------------------------------------------------- 1. A backup script
LINE = "robocopy C:\\Practice E:\\Backup /E"
BAT = "Documents/garden-backup.bat"
BAT_TEXT = "@echo off\nrobocopy C:\\Practice E:\\Backup /E /R:2 /W:5 /LOG+:E:\\copy-log.txt\n"
PAIR = r'^robocopy "?c:\\practice\\?"? "?e:\\backup\\?"? '
NAMES = ["  New Dir    C:\\Practice\\photos\\", "  New File   seed list.txt", "  New File   watering rota.txt"]

script = lesson("a-backup-script", "A Backup Script", "Copy a folder with robocopy, try it safely and keep a log.",
    learn("Let the PC do the copying", "<p>Tess backs up the garden records by hand, when she remembers. A <strong>script</strong> is a list of "
          "commands saved in a file, so the PC can run them for you. A Windows <strong>batch file</strong> is a script whose name ends in "
          "<code>.bat</code>.</p><!--term-->"
          "<p>If you took the Command Prompt course, you have met these. This lesson builds one that backs up a folder.</p>",
          terms=[term("Script", "A list of commands saved in a file, which the PC runs in order.", "garden-backup.bat")]),
    learn("Meet robocopy", "<p><strong>robocopy</strong> is a copying command built into Windows. Give it the <strong>source</strong> (where "
          "the files are) and then the <strong>destination</strong> (where the copy goes).</p>"
          "<p><code>" + LINE + "</code></p>"
          "<p><code>/E</code> copies the folders inside too, even empty ones. The drive letter <strong>E:</strong> is only an example. Yours "
          "may be different, so check it first.</p>",
          image=pic("copy-folder.svg", "A practice folder on the PC copied to a backup folder on a USB drive, source first.")),
    learn("Mirror can delete", warn("<code>/MIR</code> deletes files and folders in the destination that are not in the source. With the wrong "
          "destination you can lose files, and you should not expect to get them back.")
          + "<p><code>/MIR</code> means mirror. It makes the destination match the source. That includes removing things. For a first backup "
          "script, use <code>/E</code> and leave <code>/MIR</code> out.</p>",
          image=pic("mirror-deletes.svg", "Mirror copying removes an extra file from the destination because the source does not have it.")),
    learn("Try it first with /L", "<p>Add <code>/L</code> to make a <strong>trial run</strong>. robocopy only lists what it would do. Nothing is "
          "copied or deleted.</p><!--term-->"
          "<p>Practise on a folder of copies. Run it with <code>/L</code>, read the list, and only then remove <code>/L</code>. After the real "
          "run, open a few copied files to check them.</p>",
          terms=[term("Trial run", "A practice run that shows what would happen and changes nothing.")]),
    task("Your turn: list first, then copy", "<p>Copy <strong>C:\\Practice</strong> to <strong>E:\\Backup</strong> in the practice window. First "
         "type the trial run with <code>/E /L</code> and read the list. Then type it again with <code>/E</code> only. You can also click, or "
         "tap, the word pieces.</p>",
         {"lab": "term", "title": "Command Prompt", "prompt": "C:\\Users\\Tess>",
          "words": ["robocopy", "C:\\Practice", "E:\\Backup", "/E /L", "E:\\Backup /E", "/E /MIR"], "intro": [], "vars": {"listed": False, "copied": False},
          "commands": [
              {"like": PAIR + r"(/e /l|/l /e)$",
               "cases": [{"set": {"listed": True}, "out": ["List only. Nothing is copied."] + NAMES,
                          "tip": "Read the list. If it looks right, run it again without /L."}]},
              {"like": PAIR + r"/e$",
               "cases": [{"if": {"listed": False}, "bad": True, "out": ["(Held back by the course)"],
                          "tip": "Try it with /L first, so you can see what would be copied."},
                         {"set": {"copied": True}, "out": NAMES + ["Copy finished. No failures."],
                          "tip": "On a real PC, now open a few of the copied files."}]}],
          "tips": [{"like": "/mir", "tip": "Stop. /MIR can delete files in the destination. Use /E here."},
                   {"like": r'e:\\backup\\?"? "?c:\\practice', "tip": "The order is source first: C:\\Practice, then E:\\Backup."},
                   {"like": r'e:\\backup\\?"?( /l)?$', "tip": "Add /E, so that the folders inside are copied too."}]},
         [("type", {"line": LINE + " /L"}), ("type", {"line": LINE})],
         [check("is", "You made a trial run first", "Type the command with /E /L and press Enter.", what="v.listed", is_=True),
          check("is", "The folder has been copied", "After the trial run, type the command with /E and without /L.", what="v.copied", is_=True)],
         ["Type robocopy C:\\Practice E:\\Backup /E /L.", "Press Enter and read the list.", "Type robocopy C:\\Practice E:\\Backup /E.",
          "Press Enter."],
         "The trial run has one extra switch, /L."),
    task("Your turn: write the script", "<p>In Notepad on the practice PC, type these two lines. Then use <strong>Save as</strong> to save the "
         "file in <strong>Documents</strong> as <strong>garden-backup.bat</strong>.</p>"
         "<p><code>@echo off</code><br><code>robocopy C:\\Practice E:\\Backup /E /R:2 /W:5 /LOG+:E:\\copy-log.txt</code></p>"
         "<p>On a real PC, you often need to set <strong>Save as type</strong> to <strong>All files</strong>, or Notepad may add "
         "<code>.txt</code>.</p>",
         {"open": ["notepad"]},
         [("note_type", {"text": BAT_TEXT}), ("note_save_as", {"path": BAT})],
         [check("file", "The script copies the practice folder to the backup folder",
                "Check robocopy, then C:\\Practice, then E:\\Backup, with /E. No /MIR or /L. Save as garden-backup.bat in Documents.",
                path=BAT, has=["robocopy", "c:\\practice", "e:\\backup", "/e"], lacks=["/mir", "/purge", "e:\\backup c:\\practice", "/e /l "]),
          check("file", "The script tries only a few times and keeps a log", "Add /R:2 /W:5 and /LOG+:E:\\copy-log.txt, then save again.",
                path=BAT, has=["/r:2", "/w:5", "/log+:e:\\copy-log.txt"])],
         ["Type @echo off and press Enter.", "Type the robocopy line exactly.", "Choose Save as.", "Choose Documents and type garden-backup.bat.",
          "Save the file."],
         "Check the spaces between the switches."),
    learn("Retries and the log", "<p>By default robocopy retries a locked file a million times, waiting 30 seconds each time, so it can seem "
          "stuck. <code>/R:2 /W:5</code> means two retries, five seconds apart.</p>"
          "<p>A <strong>log file</strong> is a written record of a run. <code>/LOG+:</code> adds to the end of it, while <code>/LOG:</code> "
          "writes over it. Keep dates out of the name, because a date often contains <code>/</code>, which file names cannot have.</p><!--term-->",
          terms=[term("Log file", "A file that records what happened each time something ran.", "copy-log.txt")]),
    learn("Exit codes", "<p>When robocopy ends, it hands back a number called an <strong>exit code</strong>.</p><!--term-->"
          + table(["Code", "What it tells you"], ["0", "Nothing needed copying"], ["1", "Files copied well"],
                  ["2 to 7", "No copy failed, but look at the log for extra or mismatched files"], ["8 or more", "At least one copy failed"]),
          terms=[term("Exit code", "A number a command gives back when it ends, to say how it went.")],
          image=pic("exit-codes.svg", "Robocopy exit codes: 0 to 7 mean no copy failed, and 8 or more means a failure.")),
    quiz("Tess's backup script ends with exit code 1. What does this mean?",
         ["The files were copied and nothing failed", "One file failed, so run the whole job again", "Nothing was found, so nothing was copied",
          "The script is broken and must be rewritten"],
         "For robocopy, 1 is a good result. Failures start at 8."),
    fill("Complete the safe backup rules.",
         ["Add [[/L]] to list what would happen without copying.", "[[/MIR]] can delete files in the destination.",
          "An exit code of [[8]] or more means a copy failed."],
         ["/E", "/TEE", "1"],
         "List first, be wary of mirror, and read the exit code."),
    learn("What you know now", "<p>You can write a small backup script, try it without risk and read its result.</p>",
          remember=["Source first, then destination.", "Try with /L before the real run.", "/MIR deletes, so leave it out unless you are sure.",
                    "Exit codes 0 to 7 mean no copy failed."]),
)

# ---------------------------------------------------------------- 2. Task Scheduler
SCRIPT_PATH = "C:\\Users\\Tess\\Documents\\garden-backup.bat"

CREATE = tool("Task Scheduler", "clock",
    {"name": "", "trig": "", "day": "", "action": "", "program": "", "made": False},
    {"main": {"title": "Task Scheduler Library", "body": [
        {"p": "There are no backup tasks yet.", "when": {"made": False}},
        {"facts": [["Name", "{name}"], ["Trigger", "Weekly, on Friday"], ["Action", "Start a program"]], "when": {"made": True}},
        {"h": "Actions"},
        button("basic", "Create Basic Task", True, when={"made": False})]},
     "w1": {"title": "Create a Basic Task", "body": [
         {"input": "Name", "var": "name", "cases": [{"if": {"to": {"len": 4}}}, {"no": "Give the task a name that says what it does."}]},
         button("n1", "Next", True)]},
     "w2": {"title": "Task Trigger", "body": [
         {"choice": "When do you want the task to start?", "var": "trig",
          "options": [["daily", "Daily"], ["weekly", "Weekly"], ["monthly", "Monthly"], ["logon", "When I log on"]]},
         {"choice": "Day of the week", "var": "day", "options": [["mon", "Monday"], ["fri", "Friday"], ["sun", "Sunday"]], "when": {"trig": "weekly"}},
         button("n2", "Next", True)]},
     "w3": {"title": "Action", "body": [
         {"choice": "What action do you want the task to perform?", "var": "action",
          "options": [["program", "Start a program"], ["message", "Display a message"]]},
         button("n3", "Next", True)]},
     "w4": {"title": "Start a Program", "body": [
         {"choice": "Program/script", "var": "program",
          "options": [["log", "E:\\copy-log.txt"], ["bat", SCRIPT_PATH], ["folder", "C:\\Practice"]]},
         button("n4", "Next", True)]},
     "w5": {"title": "Summary", "body": [
         {"facts": [["Name", "{name}"], ["Trigger", "Weekly, on Friday"], ["Action", "Start a program"], ["Program", SCRIPT_PATH]]},
         button("finish", "Finish", True)]}},
    {"basic": [{"go": "w1"}],
     "n1": [{"if": {"name": ""}, "no": "Type a name, then press Save beside it."}, {"go": "w2"}],
     "n2": [{"if": {"trig": {"not": "weekly"}}, "no": "Tess wants the backup once a week. Choose Weekly."},
            {"if": {"day": {"not": "fri"}}, "no": "Tess asked for Friday. Choose the day."}, {"go": "w3"}],
     "n3": [{"if": {"action": "program"}, "go": "w4"}, {"no": "A message would not copy anything. Choose Start a program."}],
     "n4": [{"if": {"program": "bat"}, "go": "w5"}, {"if": {"program": "log"}, "no": "That is the log the script writes. It is not the script."},
            {"no": "Choose the script file, which ends in .bat."}],
     "finish": [{"set": {"made": True}, "go": "main"}]})

RUN = tool("Task Scheduler", "clock",
    {"ac": True, "missed": False, "result": "0x41303 (not yet run)", "ran": False, "looked": False},
    {"main": {"title": "Garden backup", "nav": "Task", "body": [
        {"facts": [["Trigger", "Weekly, Friday"], ["Last Run Result", "{result}"]]},
        button("run", "Run", True), button("refresh", "Refresh"), button("open", "Open E:\\Backup")]},
     "cond": {"title": "Conditions", "nav": "Conditions", "body": [
         {"switch": "Start the task only if the computer is on AC power", "var": "ac", "sub": "AC power means plugged into the wall"}]},
     "sett": {"title": "Settings", "nav": "Settings", "body": [
         {"switch": "Run task as soon as possible after a scheduled start is missed", "var": "missed"}]},
     "drive": {"title": "E:\\Backup", "body": [
         {"table": ["Name"], "rows": [{"id": "p", "cells": ["photos"], "icon": "folder"}, {"id": "s", "cells": ["seed list.txt"]},
                                      {"id": "w", "cells": ["watering rota.txt"]}]},
         {"link": "Back to the task", "go": "main"}]}},
    {"run": [{"set": {"ran": True, "result": "0x41301 (running now)"}, "say": "The task has started. Refresh to see how it ended."}],
     "refresh": [{"if": {"ran": True}, "set": {"result": "0x0 (completed successfully)"}},
                 {"no": "Nothing has run yet. Press Run first."}],
     "open": [{"if": {"ran": False}, "no": "Run the task first, then check what arrived."}, {"set": {"looked": True}, "go": "drive"}]})

schedule = lesson("task-scheduler", "Run It on a Schedule", "Make a weekly task in Task Scheduler, set its conditions and read the result.",
    learn("A helper with a calendar", "<p><strong>Task Scheduler</strong> is a Windows tool that starts things for you. A <strong>trigger</strong> "
          "says when, such as every Friday. An <strong>action</strong> says what, such as running a script.</p><!--term--><!--term-->"
          "<p>You can often find it by searching Start for <strong>Task Scheduler</strong>. In the list on the right, called the "
          "<strong>Actions</strong> pane, choose <strong>Create Basic Task</strong>. A <strong>wizard</strong>, a set of question screens, "
          "then guides you.</p>",
          terms=[term("Trigger", "What makes a task start, such as a day and time."), term("Action", "What a task does when it starts.")],
          image=pic("trigger-action.svg", "A trigger, shown as a calendar, leads to an action, shown as a script window.")),
    task("Your turn: make a weekly task", warn("Schedule only a script that you have read and tried yourself.")
         + "<p>Tess wants her script to run every Friday. Press <strong>Create Basic Task</strong>. Type a name, press <strong>Save</strong>, then "
         "<strong>Next</strong>. Choose <strong>Weekly</strong>, <strong>Friday</strong>, then <strong>Start a program</strong>, then the script. "
         "Press <strong>Finish</strong> at the end.</p>",
         CREATE, [press("basic"), ("type", {"var": "name", "text": "Garden backup"}), press("n1"), choose("trig", "weekly"), choose("day", "fri"),
                  press("n2"), choose("action", "program"), press("n3"), choose("program", "bat"), press("n4"), press("finish")],
         [done("made", True, "A weekly Friday task runs the backup script", "Work through every screen of the wizard and press Finish.")],
         ["Press Create Basic Task.", "Type Garden backup, press Save, then Next.", "Choose Weekly and Friday, then Next.",
          "Choose Start a program, then Next.", "Choose the file that ends in .bat, then Next.", "Press Finish."],
         "The program to start is the .bat file."),
    learn("Power can stop a task", "<p>A task also has <strong>conditions</strong>, which must be true before it starts. One is "
          "<strong>Start the task only if the computer is on AC power</strong>. It is often ticked already, so a laptop on battery may skip the "
          "backup.</p><!--term-->"
          "<p>Under <strong>Settings</strong>, you can ask it to run soon after a missed start. That helps if the PC was off on Friday. Back under "
          "<strong>Conditions</strong>, another choice can wake a sleeping PC.</p>",
          terms=[term("Condition", "Something that must be true before a task is allowed to start.")],
          image=pic("power-conditions.svg", "A laptop on battery, a sleeping PC and a calendar with a missed day.")),
    learn("Who is signed in?", "<p>A task can be set to <strong>Run only when user is logged on</strong>, so you can watch it. The other "
          "choice is <strong>Run whether user is logged on or not</strong>. For that, Windows asks for the account password, not the PIN.</p>"
          "<p>Type a password only into the Windows box that asks for it. Never write it in a script or a log.</p>"),
    learn("Tell the scheduler the truth", "<p>A script can pass robocopy's number on, so a good copy, code 1, may show as <code>0x1</code>. "
          "<code>0x</code> is a way of writing numbers. These two lines, straight after the robocopy line, turn it into a plain yes or no:</p>"
          "<p><code>if %ERRORLEVEL% GEQ 8 exit /b 1</code><br><code>exit /b 0</code></p>"
          "<p><code>GEQ 8</code> means 8 or more. Now <code>0x0</code> means no copy failed, and <code>0x1</code> means one did.</p>"),
    task("Your turn: set it up and test it", "<p>Ivan's laptop is often on battery and sometimes off on Fridays. Under "
         "<strong>Conditions</strong>, switch off the AC power rule. Under <strong>Settings</strong>, switch on running a missed start. Under "
         "<strong>Task</strong>, press <strong>Run</strong>, then <strong>Refresh</strong>, then <strong>Open E:\\Backup</strong>. The script "
         "has the two extra lines.</p>",
         RUN, [go("cond"), turn("ac", False), go("sett"), turn("missed", True), go("main"), press("run"), press("refresh"), press("open")],
         [done("ac", False, "Running on battery will not block the backup", "Under Conditions, switch off the AC power rule."),
          done("missed", True, "A missed start will run later", "Under Settings, switch on the missed start choice."),
          done("result", "0x0 (completed successfully)", "The test run ended well", "Press Run, then Refresh to see the latest result."),
          done("looked", True, "You checked that the files arrived", "Press Open E:\\Backup and look at what is there.")],
         ["Choose Conditions and switch off the AC power rule.", "Choose Settings and switch on the missed start rule.", "Choose Task.",
          "Press Run.", "Press Refresh.", "Press Open E:\\Backup."],
         "Test by hand today, rather than waiting until Friday."),
    quiz("The task shows 0x0. What should Tess still do?",
         ["Open some backed up files and check them", "Delete the originals to save some space", "Run the task again until the number changes",
          "Turn the trigger off so it cannot run twice"],
         "A good code does not prove the right files were copied. Look at them."),
    learn("What you know now", "<p>You can make a scheduled task, set its conditions and test it. After a run, <strong>F5</strong> or "
          "<strong>Refresh</strong> shows the newest result.</p>",
          remember=["A trigger says when, an action says what.", "Battery and sleep settings can stop a task.", "Run it once and read the result.",
                    "Check the files, not only the code."]),
)

# ---------------------------------------------------------------- 3. Something went wrong
BAD_LINE = "robocopy C:\\Garden Records E:\\Backup /E"
GOOD_LINE = "robocopy \"C:\\Garden Records\" E:\\Backup /E"

FIX = tool("Task Scheduler", "clock",
    {"result": "0x1 (failed)", "line": "none", "plugged": False},
    {"main": {"title": "Garden backup", "nav": "Task", "body": [
        {"facts": [["Trigger", "Weekly, Friday"], ["Last Run Result", "{result}"]]},
        button("run", "Run", True)]},
     "log": {"title": "copy-log.txt", "nav": "Log", "body": [
         {"facts": [["Source", "C:\\Garden\\"], ["Destination", "a folder called Records"], ["Result", "Failed"]]},
         {"p": "Tess's folder is called Garden Records."}]},
     "script": {"title": "garden-backup.bat", "nav": "Script", "body": [
         {"choice": "Choose the copy line to save", "var": "line",
          "options": [["none", BAD_LINE], ["all", "\"" + BAD_LINE + "\""], ["good", GOOD_LINE]],
          "cases": [{"if": {"to": "all"}, "no": "Quotes round the whole line turn it into one long name. Put them round the path only."}]}]},
     "pc": {"title": "This PC", "nav": "This PC", "body": [
         {"facts": [["Local Disk (C:)", "Ready"]]},
         {"switch": "Backup drive (E:) plugged in", "var": "plugged"}]}},
    {"run": [{"if": {"line": {"not": "good"}}, "set": {"result": "0x1 (failed)"}, "say": "It failed again. Read the log."},
             {"if": {"plugged": False}, "set": {"result": "0x1 (failed)"}, "say": "The script line is right now. Is the drive there?"},
             {"set": {"result": "0x0 (completed successfully)"}, "say": "The backup ran."}]})

trouble = lesson("task-trouble", "Something Went Wrong? The Task Did Not Run", "Find out why a scheduled backup failed and put it right.",
    learn("Look before you change", "<p>Do not rebuild the task at once. Look at <strong>Last Run Result</strong> first. "
          "<code>0x41303</code> means the task has not run yet. <code>0x41302</code> means it is disabled, which means switched off.</p>"
          "<p>For more detail, choose <strong>Enable All Tasks History</strong> in the Actions pane. Later runs then appear on the task's "
          "<strong>History</strong> tab. Your log file tells you about the copy itself.</p><!--term-->",
          terms=[term("History", "A list of events that shows when a task started and ended.")]),
    learn("Spaces need quotation marks", "<p>A <strong>path</strong> is the address of a file or folder. Commands often split at spaces, so "
          "<code>C:\\Garden Records</code> looks like two things. Put quotation marks round a path with spaces:</p><!--term-->"
          "<p><code>\"C:\\Garden Records\"</code></p>"
          "<p>The same care helps in Task Scheduler. The <strong>Start in</strong> box names the folder to work in, and it often works best "
          "without quotes.</p>",
          terms=[term("Path", "The address of a file or folder on a drive.", "C:\\Practice")],
          image=pic("path-quotes.svg", "A path with a space splits in two without quotation marks and stays whole with them.")),
    task("Your turn: two faults, one at a time", "<p>Friday's backup failed. Choose <strong>Log</strong> and read it. Under "
         "<strong>Script</strong>, choose the right copy line. Under <strong>Task</strong>, press <strong>Run</strong>. If it still fails, look "
         "under <strong>This PC</strong>, then run it again.</p>",
         FIX, [go("log"), go("script"), choose("line", "good"), go("main"), press("run"), go("pc"), turn("plugged", True), go("main"),
               press("run")],
         [done("line", "good", "The path with a space is kept whole", "Under Script, put quotes round the folder path only."),
          done("plugged", True, "The backup drive is connected", "Look under This PC for the backup drive."),
          done("result", "0x0 (completed successfully)", "The task now ends well", "After both fixes, press Run again.")],
         ["Choose Log and read it.", "Choose Script and pick the line with quotes round the path.", "Choose Task and press Run.",
          "Choose This PC and switch on the backup drive.", "Choose Task and press Run."],
         "The log shows where robocopy thought the folder was."),
    learn("Works by hand, not on time?", "<p>Check the simple things. Was the PC asleep or switched off? Was a laptop on battery? Was the "
          "drive plugged in? Is the account right?</p>"
          "<p>Use <strong>full paths</strong>, starting with the drive letter. A network drive letter, such as one for a shared folder, can fail "
          "in a task. Try the address that starts with <code>\\\\</code>, the server's name and the share. Add <code>echo</code> lines that write "
          "to a log, to see how far a script gets.</p>"),
    task("Your turn: match the clue to the check", "<p>Ivan has four reports from the garden PCs. Click, or tap, a card, then tap the box "
         "where you would look first.</p>",
         {"lab": "match",
          "boxes": [{"id": "power", "label": "Power and timing"}, {"id": "path", "label": "The script's paths"}, {"id": "dev", "label": "The drive"}],
          "cards": [{"id": "batt", "label": "Skipped while the laptop was on battery", "box": "power", "why": "Look at the AC power condition."},
                    {"id": "off", "label": "PC was off at the set time", "box": "power", "why": "Allow it to run after a missed start."},
                    {"id": "space", "label": "Log stops the folder name at a space", "box": "path", "why": "Put quotes round the path."},
                    {"id": "drawer", "label": "Backup stick was left in a drawer", "box": "dev", "why": "Nothing can be copied to a stick that is not there."}]},
         [("put", {"card": c, "box": b}) for c, b in [("batt", "power"), ("off", "power"), ("space", "path"), ("drawer", "dev")]],
         [check("is", "Every report is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the battery card in Power and timing.", "Put the PC was off card in Power and timing.", "Put the space card in The script's paths.",
          "Put the drawer card in The drive."],
         "Read what stopped: the start, the copy or the drive."),
    quiz("A script works when Tess double clicks it, but fails as a task. What is a wise check?",
         ["Use full paths and check the account and drive", "Add /MIR so the copy becomes much stronger", "Delete the log so the task starts clean",
          "Rename the script so it has a space in it"],
         "A task may run from a different folder or account, so be exact."),
    learn("What you know now", "<p>You can find why a task failed. Read the result, the history and the log, then change one thing and run it "
          "again.</p>",
          remember=["Read the result and the log first.", "Quote paths that have spaces.", "Check power, sleep and the drive.",
                    "Change one thing, then run it again."]),
)

# ---------------------------------------------------------------- 4. Final project
VISIT = tool("Ivan's maintenance visit", "shield",
    {"entry": "", "noted": False, "app": "", "video": "", "rescue": "", "backed": False, "repaired": False, "fw": False,
     "acct": "admin", "key": "", "program": "", "made": False, "result": "Not run"},
    {"check": {"title": "Check", "nav": "1 Check", "body": [
        {"h": "Event Viewer"},
        {"table": ["Level", "What it says"], "pick": "entry", "rows": [
            {"id": "info", "cells": ["Information", "An update was installed"]},
            {"id": "disk", "cells": ["Warning", "A problem with drive C:, seen 9 times"]},
            {"id": "app", "cells": ["Error", "A game closed once, last month"]}]},
        button("note", "Note this problem", True),
        {"choice": "A stranger's free cleaner app: where could it be tried?", "var": "app",
         "options": [["main", "On Ivan's everyday Windows"], ["vm", "In a virtual machine, or not at all"], ["all", "On every garden PC"]],
         "cases": [{"if": {"to": {"not": "vm"}}, "no": "An unknown app could harm a real PC. Keep it away from your files."}]}]},
     "back": {"title": "Back up", "nav": "2 Back up", "body": [
         {"facts": [["Open day video", "8 GB"], ["Free on backup drive", "5 GB"]]},
         {"choice": "What about the video?", "var": "video",
          "options": [["del", "Delete it to make room"], ["small", "Back up a smaller FFmpeg copy and keep the original"],
                      ["name", "Rename it so it takes less space"]],
          "cases": [{"if": {"to": "del"}, "no": "That would lose the video."}, {"if": {"to": "name"}, "no": "A new name does not change the size."}]},
         button("backup", "Back up files", True),
         {"choice": "What to make ready for a PC that will not start?", "var": "rescue",
          "options": [["short", "A desktop shortcut"], ["usb", "A bootable USB stick, tested"], ["shot", "A photo of the desktop"]],
          "cases": [{"if": {"to": {"not": "usb"}}, "no": "You cannot reach that when Windows will not start."}]}]},
     "fix": {"title": "Repair", "nav": "3 Repair", "body": [
         button("scan", "Run chkdsk C: /scan", True), button("deep", "Run chkdsk C: /r"), button("reset", "Reset this PC"),
         {"note": "chkdsk finished. Read its report before doing anything more.", "when": {"repaired": True}}]},
     "safe": {"title": "Secure", "nav": "4 Secure", "body": [
         {"switch": "Private network firewall", "var": "fw"},
         {"choice": "Ivan's everyday account", "var": "acct", "options": [["admin", "Administrator"], ["std", "Standard User"]]},
         {"p": "Tess has her own working administrator account."},
         {"choice": "Where will the recovery key be kept?", "var": "key",
          "options": [["desk", "In a file on this PC"], ["paper", "On paper, locked away from the PC"], ["label", "On a sticker on the laptop"]],
          "cases": [{"if": {"to": "desk"}, "no": "If the drive is locked, you cannot open a file on it."},
                    {"if": {"to": "label"}, "no": "A thief would get the laptop and the key together."}]}]},
     "auto": {"title": "Automate", "nav": "5 Automate", "body": [
         {"choice": "Program/script", "var": "program", "options": [["log", "copy-log.txt"], ["bat", "garden-backup.bat"]]},
         button("make", "Create weekly task", True), button("test", "Run the task"),
         {"facts": [["Last Run Result", "{result}"]]}]}},
    {"note": [{"if": {"entry": "disk"}, "set": {"noted": True}, "say": "Noted: a drive warning that keeps coming back."},
              {"no": "Pick the entry that could put files at risk and keeps coming back."}],
     "backup": [{"if": {"video": {"not": "small"}}, "no": "First decide what to do about the large video."},
                {"set": {"backed": True}, "say": "Files copied to the backup drive and checked."}],
     "scan": [{"if": {"backed": False}, "no": "Back up first. A drive warning means files are at risk."},
              {"set": {"repaired": True}}],
     "deep": [{"no": "That is a bigger job that needs the drive locked. Back up and start with /scan."}],
     "reset": [{"no": "A reset is far too big a step for a warning. Choose the smallest safe check."}],
     "make": [{"if": {"program": {"not": "bat"}}, "no": "Choose the script, not its log."}, {"set": {"made": True}, "say": "Weekly task created."}],
     "test": [{"if": {"made": False}, "no": "Create the task first."}, {"set": {"result": "0x0 (completed successfully)"}}]})

project = lesson("final-project-advanced", "Final Project: One Safe Visit", "Check, back up, repair, secure and automate a PC in safe steps.",
    learn("One visit, five verbs", "<p>Ivan's laptop needs care. Work in this order: <strong>check, back up, repair, secure, automate</strong>. "
          "Each time, take the <strong>smallest safe step</strong>, which is the one that does the job while risking the least.</p><!--term-->"
          "<p>Looking changes nothing, so it comes first. A backup comes before any repair. Automating comes last, after things work by hand.</p>",
          terms=[term("Smallest safe step", "The least risky change that moves the job forward.")],
          image=pic("visit-order.svg", "Five steps in order: check, back up, repair, secure, automate.")),
    learn("Before you start", warn("On a real PC, back up first, and work with an adult if the PC is not yours.")
          + "<p>Write down what you find and what you change. Note old settings too, so you can put them back. If something looks beyond you, "
          "such as a drive making odd noises, stop using it and get help.</p>"),
    task("Final project: Ivan's laptop", "<p>Use the side list in order. Choices save as you make them. Pick and note the worrying event, "
         "and keep the unknown app away from real files. Sort out the video, back up and plan for a PC that will not start. Run the smallest "
         "disk check. Turn on the firewall, make Ivan's account standard and store the key safely. Last, create the task with the script "
         "and run it.</p>",
         VISIT, [("pick", {"var": "entry", "to": "disk"}), press("note"), choose("app", "vm"), go("back"), choose("video", "small"),
                 press("backup"), choose("rescue", "usb"), go("fix"), press("scan"), go("safe"), turn("fw", True), choose("acct", "std"),
                 choose("key", "paper"), go("auto"), choose("program", "bat"), press("make"), press("test")],
         [done("noted", True, "The drive warning is noted", "Under Check, pick the warning that keeps coming back and note it."),
          done("app", "vm", "The unknown app is kept away from real files", "Under Check, decide where the app could be tried."),
          done("backed", True, "The files are backed up", "Under Back up, sort out the video and press Back up files."),
          done("rescue", "usb", "There is a way in if Windows will not start", "Under Back up, choose what to make ready."),
          done("repaired", True, "The smallest disk check has run", "Under Repair, run the check that only scans."),
          done("fw", True, "The firewall is on", "Under Secure, switch the firewall on."),
          done("acct", "std", "Ivan's everyday account is standard", "Under Secure, change the account type."),
          done("key", "paper", "The recovery key is stored safely", "Under Secure, choose a place away from the PC."),
          done("result", "0x0 (completed successfully)", "The weekly backup task works", "Under Automate, create the task and run it.")],
         ["Choose 1 Check, pick the warning and press Note this problem.", "Choose the virtual machine answer.",
          "Choose 2 Back up, keep the original video and press Back up files.", "Choose the bootable USB stick.",
          "Choose 3 Repair and press Run chkdsk C: /scan.", "Choose 4 Secure and switch on the firewall.",
          "Choose Standard User and the paper key.", "Choose 5 Automate and garden-backup.bat.", "Press Create weekly task, then Run the task."],
         "Go down the side list from 1 to 5.", project=True),
    learn("A plan for the group", "<p>A visit is one day. A <strong>maintenance plan</strong> says who does what, and when:</p><!--term-->"
          + bullets("Keep 3 copies of important data, on 2 devices, with 1 somewhere else.", "Name who plugs in the backup drive and who reads the log.",
                    "Unplug the drive when it is not backing up.", "Test a restore regularly.", "Keep automatic updates on.")
          + "<p>An unplugged drive makes a timed backup fail, so the plan must say when it goes in.</p>",
          terms=[term("Maintenance plan", "A short written list of regular jobs and who does each one.")]),
    quiz("The backup drive stays unplugged for safety. What must the maintenance plan say?",
         ["Who connects it before the backup is due", "That the task should use /MIR from now on", "That the log can be deleted every Friday",
          "That the drive should stay in all week"],
         "A task cannot copy to a drive that is not there, so a person needs that job."),
    learn("What you know now", "<p>You can plan a whole visit and leave behind a backup that runs on time and a list of who checks it.</p>",
          remember=["Check, back up, repair, secure, automate.", "Take the smallest safe step.", "Write down what you change.",
                    "A plan needs names and dates."]),
)

# ---------------------------------------------------------------- 5. Final quiz and certificate
quiz_lesson = lesson("final-quiz-advanced", "Final Quiz and Certificate", "Questions about all seven sections, your certificate and what to learn next.",
    learn("The last stretch", "<p>You have used system tools, repair commands and security settings. You have met virtual machines, USB "
          "systems, video re-encoding and automation.</p>"
          "<p>Answer eight questions, sort four jobs, and then claim your certificate. A <strong>power user</strong> is someone who knows "
          "the deeper tools, and also when to leave them alone.</p><!--term-->",
          terms=[term("Power user", "A person who uses a computer's deeper tools with skill and care.")]),
    quiz("A caller shows Ivan errors in Event Viewer and asks for money to fix them. What should Ivan do?",
         ["Hang up and give no remote access", "Pay a small sum to see if it helps", "Clear the logs while the caller watches",
          "Read out his password so they can check"],
         "Errors in the logs are common, and scammers use them to frighten people."),
    quiz("What does chkdsk C: do when you add no switch?",
         ["It reports problems and fixes nothing", "It erases the drive and formats it again", "It repairs every fault without asking",
          "It copies the drive to a second disk"],
         "With no switch, chkdsk only reads and reports."),
    quiz("Why keep the recovery key somewhere away from an encrypted PC?",
         ["You may need it when the drive is locked", "It makes the drive run much more quickly", "Windows deletes it after every restart",
          "It lets strangers borrow the PC safely"],
         "Without the key you may not get back into the drive."),
    quiz("What is a virtual machine useful for?",
         ["Trying things apart from your everyday system", "Giving the real PC more memory than it has", "Making a broken screen work properly again",
          "Charging the battery while the PC is off"],
         "It runs a PC inside your PC, so experiments stay apart."),
    quiz("Before using clean in diskpart on a USB stick, what matters most?",
         ["Check you selected the right disk", "Fill the stick with spare photos", "Plug in every USB drive you own",
          "Turn off the screen to save power"],
         "clean wipes the selected disk, so the number and size must be checked."),
    quiz("Tess shrinks a video with FFmpeg. What is the safest habit?",
         ["Save a new file and keep the original", "Delete the original before you start", "Change only the file ending by hand",
          "Unplug the PC as soon as it begins"],
         "You can compare the new copy and try again if it is not good enough."),
    quiz("Which robocopy choice can delete files in the destination?",
         ["/MIR", "/L", "/E", "/LOG+"],
         "/MIR mirrors the source, so extra files in the destination are removed."),
    quiz("A robocopy job ends with exit code 8. What has happened?",
         ["At least one copy has failed", "Every file was copied well", "Nothing needed to be copied", "It was a list-only trial"],
         "Codes of 8 or more mean a failure. Read the log."),
    task("Last practice: pick the tool", "<p>Sort Ivan's last four requests. Click, or tap, a card, then tap a box.</p>",
         {"lab": "match",
          "boxes": [{"id": "ev", "label": "Event Viewer"}, {"id": "ts", "label": "Task Scheduler"}, {"id": "ff", "label": "FFmpeg"},
                    {"id": "vm", "label": "Virtual machine"}],
          "cards": [{"id": "why", "label": "Read what went wrong last night", "box": "ev", "why": "It keeps a record of events."},
                    {"id": "fri", "label": "Run a script every Friday", "box": "ts", "why": "It starts things on a trigger."},
                    {"id": "vid", "label": "Make a video file smaller", "box": "ff", "why": "It re-encodes video."},
                    {"id": "try", "label": "Try another system safely", "box": "vm", "why": "It runs a PC inside your PC."}]},
         [("put", {"card": c, "box": b}) for c, b in [("why", "ev"), ("fri", "ts"), ("vid", "ff"), ("try", "vm")]],
         [check("is", "Every request has the right tool", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the last night card in Event Viewer.", "Put the Friday card in Task Scheduler.", "Put the video card in FFmpeg.",
          "Put the other system card in Virtual machine."],
         "Think about where you did each job."),
    learn("What you know now", "<p>Well done. You have finished the whole Computer Essentials series, from the first click to scripts that run "
          "by themselves. Claim your certificate below.</p>"
          "<p><strong>What next?</strong> Go further with commands in the <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a>, or "
          "explore everyday Windows in the <a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
          remember=["Look first, back up, then change.", "Test on copies before real files.", "Ask for help when a risk is too big."]),
    certificate=True, certificate_text="and can use advanced Windows tools to repair, protect and automate a PC with care.",
    certificate_note="This is a certificate of Compute Lounge. It is not an exam certificate, and it is not from Microsoft.",
)

L = [script, schedule, trouble, project, quiz_lesson]

if __name__ == "__main__":
    write(7, L)
