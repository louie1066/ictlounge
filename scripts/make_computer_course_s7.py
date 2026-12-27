"""Computer Basics (Beginner), Section 7: Apps. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-7" is the brief for the 480x340 section picture.
PICTURES = {
    "three-apps-three-jobs.svg": "Three equal cards in a row, each with our own simple app symbol, a name and one short line: a keypad symbol "
        "'Calculator' 'Does sums', a small landscape picture 'Photos' 'Shows pictures', a lined page 'Notepad' 'Holds words'.",
    "look-before-you-install.svg": "A large made-up app page for an app called 'Seed Diary' with a button 'Install'. Four numbered round markers sit "
        "beside (not on) four parts of the page, with a short label for each: '1 Who made it' (maker line), '2 Reviews' (stars), "
        "'3 Permissions' (a padlock row), '4 Adverts or payments' (a coin row).",
    "pushy-download-page.svg": "A made-up web page crowded with three huge bright buttons reading 'DOWNLOAD NOW', a flashing style warning "
        "triangle and a countdown clock '00:59'. A calm speech label beside the page reads 'Close the page'.",
    "apps-get-updates.svg": "An app tile with a small circular arrow badge on the left, then a plain forward arrow, then the same tile with a "
        "green tick on the right. Labels under each: 'Update waiting' and 'Up to date'.",
    "removing-an-app.svg": "Two panels side by side. Left: an app tile going out through an open door, labelled 'App removed'. Right: a folder "
        "with a document and a photo staying safe, labelled 'Your files stay'. Under both, small text 'Check first'.",
    "frozen-app-steps.svg": "Three numbered steps in a row: '1 Wait' (hourglass), '2 Close it' (window with a cross), '3 End task' (a list with "
        "one row highlighted). A small red note under step 3 reads 'Unsaved work lost'.",
    "which-app-opens-it.svg": "A picture file in the middle with a question mark, and two app cards beside it: 'Paint' (brush) and 'Photos' "
        "(landscape). The Photos card has a green tick and the label 'Your choice'.",
    "section-7": "Section picture, 480x340: a laptop on a potting bench in a garden shed, its screen showing a tidy grid of plain made-up app "
        "tiles (a calculator, a picture, a notebook, a leaf, a bird), with seed pots and a trowel beside it. No words needed.",
}


def stuck_run(name, app):
    """The running programs of a PC on which one app has frozen."""
    def r(n, a, cpu, mem, stuck=False):
        return {"name": n, "app": a, "cpu": cpu, "mem": mem, "stuck": stuck}
    return [r("System", None, 1, 900), r("Antimalware Service", None, 2, 260), r("OneDrive", None, 1, 140), r(name, app, 0, 90, True)]


def apps_on(*ids, **more):
    return {"apps": {i: {"on": True} for i in ids}, **more}


L = [
    lesson("what-is-an-app", "What Is an App?", "Meet apps, then open, use and close Calculator, Photos and Notepad.",
        learn("A tool for one job", "<p>Tess has a shed full of tools: one for digging, one for watering. A computer has tools too. "
              "They are called <strong>apps</strong>.</p><!--term-->"
              "<p>An app is a set of instructions that lets the PC do a job for you. You may also hear the word <strong>program</strong>. "
              "In this course, they mean the same thing.</p>",
              terms=[term("App", "Software that does a job for you. Also called a program.", "Calculator")],
              image=pic("three-apps-three-jobs.svg", "Three apps and their jobs: Calculator does sums, Photos shows pictures and Notepad holds words.")),
        learn("Apps that come with Windows", "<p>Windows arrives with some apps already there. They are often called <strong>built-in apps</strong>.</p><!--term-->"
              + table(["App", "What you use it for"], ["Calculator", "Adding up, taking away and other sums"],
                      ["Photos", "Looking at your pictures"], ["Notepad", "Writing plain notes and lists"])
              + "<p>You can add more apps later. The next lesson shows how to do that with care.</p>",
              terms=[term("Built-in app", "An app that comes with Windows.", "Notepad")]),
        learn("Try it: open and close", "<p>Apps live in <strong>Start</strong>. You can also find one by typing its name in the search box "
              "at the top of Start.</p>"
              + steps("Click, or tap, <strong>Start</strong> on the practice PC.", "Choose <strong>Calculator</strong>.",
                      "Try a sum.", "Close it with the <strong>X</strong> at the top right of its window.")
              + "<p>Save your work before you close an app you have typed in.</p>",
              win={}),
        task("Your turn: which app?", "<p>Tess has a list of jobs. In this matching game, click, or tap, a card and then the app that does that job.</p>",
             {"lab": "match",
              "boxes": [{"id": "calc", "label": "Calculator"}, {"id": "photos", "label": "Photos"}, {"id": "notepad", "label": "Notepad"}],
              "cards": [{"id": "seeds", "label": "Add up the seed money", "box": "calc", "why": "Calculator is for sums."},
                        {"id": "share", "label": "Share 30 pots between 5", "box": "calc", "why": "Sharing out is a sum, so use Calculator."},
                        {"id": "gate", "label": "Look at a picture of the gate", "box": "photos", "why": "Photos shows your pictures."},
                        {"id": "flowers", "label": "Show Ivan the sunflowers", "box": "photos", "why": "The sunflower picture opens in Photos."},
                        {"id": "list", "label": "Write a shopping list", "box": "notepad", "why": "Notepad holds words and lists."},
                        {"id": "note", "label": "Leave a note about watering", "box": "notepad", "why": "A short written note belongs in Notepad."}]},
             [("put", {"card": c, "box": b}) for c, b in [("seeds", "calc"), ("share", "calc"), ("gate", "photos"), ("flowers", "photos"),
                                                         ("list", "notepad"), ("note", "notepad")]],
             [check("is", "Every job has the right app", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put the seed money in Calculator.", "Put the pots in Calculator.", "Put the gate picture in Photos.",
              "Put the sunflowers in Photos.", "Put the shopping list in Notepad.", "Put the watering note in Notepad."],
             "Is the job about numbers, pictures or words?"),
        task("Your turn: count the seed pots", "<p>Tess has 4 trays with 12 pots in each. On the practice PC, click, or tap, "
             "<strong>Start</strong> and open <strong>Calculator</strong>. Work out 4 times 12. The times button looks like <strong>×</strong>.</p>"
             "<p>Choose <strong>Copy</strong> above the answer. Then open <strong>Notepad</strong> from Start. In its <strong>Edit</strong> menu, "
             "choose <strong>Paste</strong>, which puts the copied answer in.</p>",
             {},
             [("open", {"app": "calc"}), ("copy_text", {"text": "48"}), ("open", {"app": "notepad"}), ("paste_text", {})],
             [check("did", "You copied the answer from Calculator", "Work out 4 × 12, press =, then choose Copy.", act="copy_text", args={"text": "48"}),
              check("is", "The answer is in a note", "Open Notepad and paste, so that the note holds only the answer.",
                    what="wins[app=notepad].data.text", is_="48")],
             ["Open Start, then Calculator.", "Press 4, ×, 1, 2 and =.", "Choose Copy.", "Open Start, then Notepad.", "Choose Edit, then Paste."],
             "The answer is 48. Copy it first, then paste it into the empty note."),
        task("Your turn: show the garden gate", "<p>Ivan wants to see the mended gate. On the practice PC, click, or tap, "
             "<strong>File Explorer</strong> on the taskbar. It is the app that shows your files. Open <strong>Pictures</strong>, "
             "then open <strong>Garden gate</strong> (choose it twice).</p>"
             "<p>The picture opens in the Photos app. When you have looked, close the File Explorer window with its <strong>X</strong>.</p>",
             {},
             [("open", {"app": "explorer"}), ("go", {"path": "Pictures"}), ("open", {"app": "photos", "path": "Pictures/Garden gate.jpg"}),
              ("close", {"app": "explorer"})],
             [check("window", "The gate picture is open in Photos", "Open Garden gate from the Pictures folder.", app="photos",
                    path="Pictures/Garden gate.jpg"),
              check("did", "File Explorer is closed again", "Bring File Explorer to the front and use its X button.", act="close",
                    args={"app": "explorer"})],
             ["Open File Explorer.", "Open Pictures.", "Open Garden gate.", "Choose File Explorer on the taskbar.", "Close it with the X."],
             "Photos may sit in front. Choose the File Explorer button on the taskbar to get back to it."),
        quiz("What is an app?",
             ["Software that does a particular job for you", "A cable that joins the screen to the computer",
              "A folder where all your pictures are kept", "A button that turns the whole computer off"],
             "An app, or program, is software for a job, such as sums, pictures or notes."),
        learn("What you know now", "<p>You can open an app, use it and close it. That is how most work on a PC begins and ends.</p>",
              remember=["An app, or program, does a job for you.", "Find apps in Start, or search for the name.", "Save your work, then close with the X."]),
    ),
    lesson("get-an-app-safely", "Get an App Safely", "Use the Microsoft Store, check an app first and avoid pushy download pages.",
        learn("The app shop", "<p>The <strong>Microsoft Store</strong> is an app shop built into Windows. You search for an app, open its page, "
              "then choose <strong>Get</strong> or <strong>Install</strong>.</p><!--term--><!--term-->"
              "<p>Some apps cost money, and many are free. You can also get apps from the maker's own official website. "
              "Stay away from other places that offer downloads.</p>",
              terms=[term("Microsoft Store", "The app shop that is part of Windows."),
                     term("Install", "To add an app to your PC so that you can use it.", "Install Bird Quiz")]),
        learn("Look before you install", "<p>Read the app's page first. Ask these questions.</p>"
              + bullets("Who made it? Is that a name you expect?", "What do the reviews say? Some can be fake, so they are only one clue.",
                        "Which <strong>permissions</strong> does it want?", "Does it have adverts, or things to pay for inside it?")
              + "<!--term--><p>A simple notes app has no reason to want your camera. If you do not like what it asks for, do not install it.</p>",
              terms=[term("Permission", "Your yes for an app to use something, such as the camera.")],
              image=pic("look-before-you-install.svg", "An app page with four things to check: who made it, reviews, permissions, and adverts or payments.")),
        learn("Free is not always free", "<p>A free app may earn money by showing <strong>adverts</strong>. It may also sell extras inside the app, "
              "called <strong>in-app purchases</strong>.</p><!--term-->"
              "<p>Read the screen before you press a button inside an app. If a price appears and you did not mean to buy, close or cancel. "
              "Children should ask an adult first. If money has been taken by mistake, ask the shop or your bank for help.</p>",
              terms=[term("In-app purchase", "Something you pay for inside an app.", "Extra levels in a game")]),
        task("Your turn: good sign or stop?", "<p>Ivan has been reading about some apps. In this matching game, click, or tap, a card and then the box where it belongs.</p>",
             {"lab": "match",
              "boxes": [{"id": "good", "label": "Good sign"}, {"id": "stop", "label": "Stop and think"}],
              "cards": [{"id": "maker", "label": "The maker's name is one you expect", "box": "good", "why": "Knowing who made an app helps you to trust it."},
                        {"id": "needs", "label": "Asks only for what its job needs", "box": "good", "why": "Few, sensible permissions are a good sign."},
                        {"id": "official", "label": "Comes from the maker's own website", "box": "good", "why": "The official site is a safer place to get an app."},
                        {"id": "camera", "label": "A sums app wants your microphone", "box": "stop", "why": "Sums do not need sound, so ask why."},
                        {"id": "popup", "label": "A web page says: install this now!", "box": "stop", "why": "Hurrying you is a common trick."},
                        {"id": "off", "label": "Says to turn off PC protection first", "box": "stop", "why": "Never switch off protection to install something."}]},
             [("put", {"card": c, "box": b}) for c, b in [("maker", "good"), ("needs", "good"), ("official", "good"), ("camera", "stop"),
                                                         ("popup", "stop"), ("off", "stop")]],
             [check("is", "Every card is sorted", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put the expected maker in Good sign.", "Put only what it needs in Good sign.", "Put the official website in Good sign.",
              "Put the sums app in Stop and think.", "Put the web page in Stop and think.", "Put turning off protection in Stop and think."],
             "Anything that rushes you or asks for too much goes in Stop and think."),
        learn("Pushy download pages", warn("Do not press a download button just because a web page tells you to hurry. Never turn off PC protection to install anything.")
              + "<p>Some web pages show big <strong>Download</strong> buttons that are really adverts, or push programs you never wanted. "
              "Windows may stop a download and warn you. Do not go past the warning. Close the page and ask someone you trust.</p>"
              "<p>If something did install, remove it (the next lesson shows how) and run a check with <strong>Windows Security</strong>.</p>",
              image=pic("pushy-download-page.svg", "A crowded web page with huge Download Now buttons and a countdown. The calm advice is to close the page.")),
        task("Your turn: spot the pushy page", "<p>Tess wants her PC to run faster and has found this page. Click, or tap, each warning sign "
             "in the activity below. Then choose whether it is a scam. Nothing gets downloaded.</p>",
             {"lab": "spot", "kind": "page", "from": "Speedy PC Helper", "address": "speedy-pc-helper.example",
              "from_why": "A name alone tells you little. Read on.",
              "address_why": "This address matches the site name. That does not prove it is safe, so read the page.",
              "lines": [{"id": "scare", "text": "YOUR PC IS IN DANGER!", "clue": True, "look": "heading",
                         "why": "A web page shouting about danger wants you to panic."},
                        {"id": "hurry", "text": "Download in the next 60 seconds or lose your files!", "clue": True,
                         "why": "A countdown is there to stop you thinking."},
                        {"id": "off", "text": "Turn off your PC protection before you start.", "clue": True,
                         "why": "No trusted app asks you to switch protection off."},
                        {"id": "button", "text": "DOWNLOAD NOW", "clue": True, "look": "button",
                         "why": "A huge button on a page that scares you is a trap."},
                        {"id": "about", "text": "A program for Windows computers.", "clue": False,
                         "why": "This line only says what kind of computer it is for."}],
              "verdict": "scam", "after": "Close the page. Do not download anything. Ask someone you trust if you are unsure."},
             [("tap", {"id": "scare"}), ("tap", {"id": "hurry"}), ("tap", {"id": "off"}), ("tap", {"id": "button"}), ("verdict", {"is": "scam"})],
             [check("is", "All the warning signs are found", "Look for scaring, hurrying and risky instructions.", what="left", is_=0),
              check("is", "You decided what the page is", "When the signs are found, choose your answer.", what="done", is_=True)],
             ["Tap the danger heading.", "Tap the countdown line.", "Tap the line about protection.", "Tap Download Now.", "Choose scam."],
             "There are four signs. One line is ordinary."),
        task("Your turn: a quiz app for the open day", "<p>Tess wants a bird quiz for children at the open day. On the practice PC, click, or tap, "
             "<strong>Microsoft Store</strong> on the taskbar. Open the page for <strong>Bird Quiz</strong> and read it.</p>"
             "<p>Choose <strong>Install</strong>, wait a moment, then choose <strong>Open</strong>.</p>",
             {},
             [("open", {"app": "store"}), ("install", {"app": "bird-quiz", "from": "store"}), ("open", {"app": "bird-quiz"})],
             [check("is", "Bird Quiz is installed", "Find Bird Quiz in the Store and choose Install.", what="apps.bird-quiz.on", is_=True),
              check("window", "Bird Quiz is open", "Choose Open on its Store page, or find it in Start.", app="bird-quiz")],
             ["Open Microsoft Store.", "Choose Bird Quiz.", "Choose Install.", "Choose Open."],
             "If you cannot see the app, use the search box at the top of the Store."),
        quiz("A web page says you must download its cleaner at once. What is the best thing to do?",
             ["Close the page without downloading anything", "Press the biggest button before time runs out",
              "Switch off protection so that it can install", "Type your password to check if it is genuine"],
             "Rushing and scaring are warning signs. Close the page. You lose nothing by leaving."),
        learn("What you know now", "<p>You know where to get apps and what to check before you say yes.</p>",
              remember=["Use the Store or the maker's official site.", "Check the maker, reviews, permissions and costs.",
                        "Pushed to hurry? Close the page."]),
    ),
    lesson("update-and-remove-apps", "Update and Remove Apps", "Keep your apps up to date and take off the ones you no longer need.",
        learn("Why updates matter", "<p>Makers keep working on their apps. An <strong>update</strong> is a newer version. It can fix faults, "
              "including safety holes that criminals might use.</p><!--term-->"
              "<p>Apps from the Store usually update by themselves. An app from a maker's website is updated by that maker, "
              "so follow the steps inside that app.</p>",
              terms=[term("Update", "A newer version that fixes or improves something.")],
              image=pic("apps-get-updates.svg", "An app with an update waiting, and then the same app marked up to date.")),
        learn("Try it: check by hand", "<p>You can ask the Store to look for updates at any time. You need the internet.</p>"
              + steps("Click, or tap, <strong>Microsoft Store</strong> on the practice PC.", "Choose <strong>Downloads</strong>.",
                      "Choose <strong>Check for updates</strong>.", "Choose <strong>Update</strong> beside an app, or <strong>Update all</strong>.")
              + "<p>If an app is open, save your work before you update it.</p>",
              win={}),
        task("Your turn: bring everything up to date", "<p>Some of Tess's apps are waiting for updates. On the practice PC, click, or tap, "
             "<strong>Microsoft Store</strong>, then go to <strong>Downloads</strong>. Update every app that is waiting.</p>",
             {},
             [("open", {"app": "store"}), ("update_app", {"app": "all"})],
             [check("is", "Photos is up to date", "In the Store, open Downloads and update Photos.", what="apps.photos.update", is_=False),
              check("is", "Notepad is up to date", "Notepad is waiting too. Update it, or use Update all.", what="apps.notepad.update", is_=False)],
             ["Open Microsoft Store.", "Choose Downloads.", "Choose Update all."], "One button can update them all."),
        learn("Removing an app", "<p>To remove an app is to <strong>uninstall</strong> it. Two ways work on Windows 11.</p><!--term-->"
              + bullets("Open <strong>Start</strong>, then <strong>Settings</strong>, <strong>Apps</strong>, <strong>Installed apps</strong>. Choose the <strong>More</strong> button (three dots) beside the app.",
                        "Or, in Start, right click the app, or press and hold it.")
              + "<p>Then choose <strong>Uninstall</strong>. Some built-in apps cannot be removed. Deleting a shortcut picture on the desktop does not remove the app.</p>",
              terms=[term("Uninstall", "To remove an app from your PC.")],
              image=pic("removing-an-app.svg", "An app being removed while the folder of your own documents and photos stays.")),
        task("Your turn: the quiz is over", warn("Check first that you do not need anything inside the app. Uninstalling removes the app and its information. Saved files in your folders usually stay.")
             + "<p>The open day has finished, so Tess does not need Bird Quiz. On the practice PC, click, or tap, <strong>Start</strong> "
             "and remove Bird Quiz, using either of the two ways.</p>",
             {"state": apps_on("bird-quiz")},
             [("uninstall", {"app": "bird-quiz"})],
             [check("is", "Bird Quiz has been removed", "Find Bird Quiz and choose Uninstall, then confirm.", what="apps.bird-quiz.on", is_=False)],
             ["Open Start.", "Right click, or press and hold, Bird Quiz.", "Choose Uninstall.", "Choose Uninstall again to confirm."],
             "Look for Bird Quiz under All in Start, or in Settings under Installed apps."),
        fill("Choose the right word for each gap.",
             ["A newer version that fixes faults is an [[update]].", "To remove an app you no longer want, [[uninstall]] it.",
              "The app shop built into Windows is the Microsoft [[Store]]."],
             ["print", "password"], "Updates fix, uninstalling removes and the Store is where many apps come from."),
        quiz("Why is it a good idea to keep apps updated?",
             ["Updates can fix faults and close safety holes", "Updates always make the computer screen larger",
              "Updates save all of your files to a memory stick", "Updates stop you from ever needing a password"],
             "Makers use updates to mend problems, some of which affect your safety."),
        learn("What you know now", "<p>You can look after the apps on a PC, keeping the useful ones fresh and removing the rest.</p>",
              remember=["Store apps usually update themselves. You can also check in Downloads.", "Uninstall apps you no longer need.",
                        "Check inside an app before you remove it."]),
    ),
    lesson("app-trouble", "Something Went Wrong?", "Fix a frozen app, a failed install, a missing app and a file that opens in the wrong app.",
        learn("Start with the gentle steps", "<p>App trouble is common, and you have probably not broken anything. Try these in order.</p>"
              + steps("Wait a minute. A busy app may catch up.", "Close the app and open it again.", "Restart the PC, after saving your other work.",
                      "Check for app updates and Windows updates.")
              + "<p>For some apps, Settings also offers <strong>Repair</strong> or <strong>Reset</strong>. Reset can delete what is stored in the app, so ask for help first.</p>"),
        learn("An app that will not close", warn("Ending a task throws away work that was not saved in that app. Wait a minute first.")
              + "<p>An app is <strong>frozen</strong> when nothing in it answers, not even the X. <strong>Task Manager</strong> is a built-in app "
              "that lists what is running. You can find it by searching in Start.</p><!--term-->"
              "<p>Choose the frozen app in the list, then <strong>End task</strong>. End only the app you know is stuck.</p>",
              terms=[term("Task Manager", "An app that shows what is running and can close a stuck app.")],
              image=pic("frozen-app-steps.svg", "Three steps for a frozen app: wait, try to close it, then End task, which loses unsaved work.")),
        task("Fix 1: Notepad is frozen", "<p>Tess was reading her plant list, and Notepad has stopped answering. She has waited, and nothing needs saving. "
             "On the practice PC, click, or tap, <strong>Start</strong>, search for <strong>Task Manager</strong> and end the Notepad task.</p>"
             "<p>Then open <strong>Notepad</strong> again from Start.</p>",
             {"state": {"run": stuck_run("Notepad", "notepad")}, "open": [["notepad", {"path": "Documents/Garden/Plant list.txt"}]]},
             [("open", {"app": "taskmgr"}), ("end_task", {"name": "Notepad"}), ("open", {"app": "notepad"})],
             [check("did", "The frozen Notepad was ended", "In Task Manager, choose Notepad and then End task.", act="end_task", args={"name": "Notepad"}),
              check("did", "Notepad is open again", "After ending the task, open Notepad from Start.", act="open", args={"app": "notepad"})],
             ["Open Start.", "Type Task Manager and open it.", "Choose Notepad in the list.", "Choose End task.", "Open Start, then Notepad."],
             "Look for the words Not responding in the list."),
        learn("When an install fails", "<p>Two causes are common.</p>"
              + bullets("<strong>No internet.</strong> Check Wi-Fi, and that <strong>airplane mode</strong> (all wireless off) is not on. Then try again.",
                        "<strong>Not enough space.</strong> Go to Settings, <strong>System</strong>, <strong>Storage</strong>, then <strong>Cleanup recommendations</strong>.")
              + "<p>Read each item before you remove it. Your Downloads folder may hold things you still want.</p>"),
        task("Fix 2: the Store will not install", "<p>Tess wants <strong>Garden Planner</strong>, but the Store says there is no internet. "
             "On the practice PC, click, or tap, the small icons at the <strong>bottom right</strong> of the taskbar and look for the cause.</p>"
             "<p>Fix it, then install Garden Planner from the Store.</p>",
             {"set": {"airplane": True}, "open": ["store"]},
             [("set", {"key": "airplane", "value": False}), ("install", {"app": "garden-planner", "from": "store"})],
             [check("is", "Airplane mode is off", "Open the quick settings at the bottom right and turn Airplane mode off.", what="set.airplane", is_=False),
              check("is", "Garden Planner is installed", "When the internet is back, install Garden Planner in the Store.", what="apps.garden-planner.on", is_=True)],
             ["Open the icons at the bottom right.", "Turn Airplane mode off.", "Go to the Store.", "Choose Garden Planner.", "Choose Install."],
             "A little aeroplane is a clue."),
        learn("A missing app", "<p>An app may be on your PC but not among the first ones you see in Start. Type its name in the "
              "<strong>search box</strong> at the top of Start.</p>"
              "<p>To keep it handy, right click it, or press and hold, then choose <strong>Pin to Start</strong>. To <strong>pin</strong> "
              "is to fix it in a place where you can find it quickly. If search finds nothing, the app may not be installed.</p>"),
        task("Fix 3: where is Plant Diary?", "<p>Ivan installed <strong>Plant Diary</strong>, but Tess cannot see it under Pinned. "
             "On the practice PC, click, or tap, <strong>Start</strong> and search for it. Pin it to Start, then open it.</p>",
             {"state": apps_on("plant-diary")},
             [("pin", {"app": "plant-diary", "to": "start"}), ("open", {"app": "plant-diary"})],
             [check("is", "Plant Diary is pinned to Start", "Right click, or press and hold, Plant Diary and choose Pin to Start.",
                    what="start", has="plant-diary"),
              check("did", "You opened Plant Diary", "Choose Plant Diary to open it.", act="open", args={"app": "plant-diary"})],
             ["Open Start.", "Type Plant in the search box.", "Right click, or press and hold, Plant Diary.", "Choose Pin to Start.", "Open Plant Diary."],
             "Pin it before you open it, or open Start again afterwards."),
        learn("A file opens in the wrong app", "<p>Each kind of file has a <strong>default app</strong>, the one that opens it unless you choose "
              "another. The end of a file name shows its kind. <strong>jpg</strong> is a common kind of picture.</p><!--term-->"
              "<p>To change it, open Settings, <strong>Apps</strong>, <strong>Default apps</strong>. On your own PC, you can also right click "
              "a file, or press and hold it, and choose <strong>Open with</strong>.</p>",
              terms=[term("Default app", "The app that opens a kind of file unless you choose another.")],
              image=pic("which-app-opens-it.svg", "A picture file that could open in Paint or in Photos, with Photos chosen.")),
        task("Fix 4: pictures open in Paint", "<p>Tess only wants to look at her pictures, but they open in Paint, a drawing app. "
             "On the practice PC, click, or tap, <strong>Settings</strong> in Start. Make <strong>Photos</strong> the default app for "
             "<strong>.jpg</strong> files.</p><p>Then use File Explorer to open <strong>Sunflowers</strong> in Pictures.</p>",
             {"state": apps_on("paint"), "set": {"default_jpg": "paint"}},
             [("default_app", {"ext": "jpg", "app": "photos"}), ("open", {"app": "photos", "path": "Pictures/Sunflowers.jpg"})],
             [check("is", "Photos now opens jpg pictures", "In Settings, Apps, Default apps, choose Photos for .jpg files.",
                    what="set.default_jpg", is_="photos"),
              check("window", "Sunflowers is open in Photos", "Open Sunflowers from the Pictures folder.", app="photos", path="Pictures/Sunflowers.jpg")],
             ["Open Start, then Settings.", "Choose Apps, then Default apps.", "Choose Photos for .jpg files.", "Open File Explorer, then Pictures.", "Open Sunflowers."],
             "Default apps is inside the Apps part of Settings."),
        quiz("An app is frozen and will not close. You have waited. What should you try next?",
             ["End that app's task using Task Manager", "Pull the plug out of the wall socket",
              "Uninstall every app that you do not use", "Delete the folder that holds your files"],
             "Task Manager can close one stuck app and leave the others running. Unsaved work in that app may be lost."),
        learn("What you know now", "<p>You can calmly fix the most usual app problems. If a fix does not work, note what the screen says and ask for help.</p>",
              remember=["Wait, close, reopen, restart, update.", "End task loses unsaved work.",
                        "Search Start for a missing app. Change default apps in Settings."]),
    ),
    lesson("computer-section-7-quiz-and-project", "Section 7 Quiz and Project", "Check what you know, then get Tess's apps ready.",
        quiz("Which app would you use to add up what Tess spent on seeds?",
             ["Calculator, which is made for doing sums", "Photos, which is made for showing pictures",
              "Notepad, which is made for writing notes", "Task Manager, which lists running apps"],
             "Calculator does the sums for you."),
        quiz("Which of these is a safe place to get a new app?",
             ["The Microsoft Store or the maker's official site", "A flashing advert that offers a free download",
              "A link in a message from someone you do not know", "A page that asks you to switch off protection"],
             "The Store and official sites are the safer choices. Still read about the app before you install it."),
        quiz("A notes app asks to use your camera and location. What is sensible?",
             ["Ask why it needs them, and do not install if unsure", "Agree to everything so that it installs quickly",
              "Restart the PC, which removes the permissions", "Type your PIN into the app to keep it safe"],
             "An app should ask only for what its job needs."),
        quiz("What usually happens to saved files in your folders when you uninstall an app?",
             ["They stay in your folders where you left them", "They are all wiped from the PC straight away",
              "They are sent to the maker of the app by email", "They turn into pictures that you cannot edit"],
             "Uninstalling usually leaves your saved files. Check first if you are not sure."),
        quiz("An app you know is installed does not show under Pinned. What should you do?",
             ["Type its name in the search box in Start", "Buy the same app again from another website",
              "Hold the power button until the PC is off", "Remove other apps until it comes back again"],
             "Search finds installed apps, and you can then pin the one you want."),
        task("Project: tidy the apps", "<p>Tess is getting ready for spring. On the practice PC, click, or tap, the apps you need and do all three jobs.</p>"
             + steps("Install <strong>Paint</strong> from the Microsoft Store, for drawing plant labels.",
                     "Remove <strong>Bird Quiz</strong>. Nothing in it needs keeping.", "Update all the apps that are waiting."),
             {"state": apps_on("bird-quiz")},
             [("install", {"app": "paint", "from": "store"}), ("uninstall", {"app": "bird-quiz"}), ("update_app", {"app": "all"})],
             [check("is", "Paint is installed", "Find Paint in the Store and choose Install.", what="apps.paint.on", is_=True),
              check("is", "Bird Quiz is removed", "Uninstall Bird Quiz from Start or from Settings.", what="apps.bird-quiz.on", is_=False),
              check("is", "Photos is up to date", "Open Downloads in the Store and update the waiting apps.", what="apps.photos.update", is_=False),
              check("is", "Notepad is up to date", "Notepad still has an update waiting.", what="apps.notepad.update", is_=False)],
             ["Open Microsoft Store and install Paint.", "In Start, right click, or press and hold, Bird Quiz and choose Uninstall.",
              "In the Store, choose Downloads, then Update all."],
             "The Store does two of the jobs. Start or Settings does the other.", project=True),
        task("Project: the plant sale", "<p>Calculator froze while Tess was pricing plants, and nothing in it needs keeping. "
             "On the practice PC, click, or tap, <strong>Start</strong> and do these.</p>"
             + steps("End the Calculator task in <strong>Task Manager</strong>.", "Open Calculator again and work out 25 plus 17.",
                     "Choose <strong>Copy</strong>, open <strong>Notepad</strong> and paste the answer."),
             {"state": {"run": stuck_run("Calculator", "calc")}, "open": ["calc"]},
             [("end_task", {"name": "Calculator"}), ("open", {"app": "calc"}), ("copy_text", {"text": "42"}), ("open", {"app": "notepad"}),
              ("paste_text", {})],
             [check("did", "The frozen Calculator was ended", "Search Start for Task Manager, choose Calculator, then End task.",
                    act="end_task", args={"name": "Calculator"}),
              check("did", "You copied the new total", "Work out 25 + 17, press =, then choose Copy.", act="copy_text", args={"text": "42"}),
              check("is", "The total is in a note", "Paste the total into an empty note.", what="wins[app=notepad].data.text", is_="42")],
             ["Open Start and search for Task Manager.", "Choose Calculator, then End task.", "Open Calculator.", "Press 25 + 17 and =.",
              "Choose Copy.", "Open Notepad.", "Choose Edit, then Paste."],
             "Deal with the stuck app first. The total is 42.", project=True),
        learn("What you know now", "<p>You can use apps, add them with care, keep them fresh, remove them and deal with trouble. Tess's PC is ready for work.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with adding, removing and stopping apps.</p>",
              remember=["Get apps from trusted places and check them first.", "Update what you keep, uninstall what you do not need.",
                        "Save work often, so a frozen app costs you less."]),
    ),
]

if __name__ == "__main__":
    write(7, L)
