"""Computer Basics (Beginner), Section 11: Look After Your PC. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-11" is the brief for the 480x340 section picture.
PICTURES = {
    "cleaning-kit.svg": "Four items in a 2x2 grid, each with its name below: 'Soft cloth' (a folded microfibre cloth), 'Soft brush' (a small brush), "
        "'Air can' (a can held upright with a thin nozzle and a short puff of air), 'Unplug first' (a power plug pulled out of a wall socket, "
        "with a red border round the card).",
    "keep-or-remove.svg": "A sorting table with a tray of mixed file shapes at the top and two boxes below. The left box is labelled 'Keep' and holds "
        "a photo of a sunflower and a list page. The right box is labelled 'Remove' and holds a crumpled old leaflet and a used installer "
        "shown as a small parcel. A magnifying glass lies beside the tray with the label 'Look first'.",
    "three-copies.svg": "Three copies of the same folder with a sunflower on it, in a row: on a laptop labelled 'Your PC', on a USB stick in a "
        "drawer labelled 'USB stick', and inside a cloud shape labelled 'Online'. A small line under them: 'Three copies'.",
    "slow-pc-steps.svg": "Five numbered steps as a staircase from bottom left to top right, each with a simple symbol and one or two words: "
        "'1 Save work' (disk), '2 Close apps' (window with a cross), '3 Restart' (circle arrow), '4 Update' (arrow into a tray), "
        "'5 Free space' (box with room in it). The words sit beside each step.",
    "old-pc-choices.svg": "An old desktop monitor in the middle with four separate cards round it, each with a simple symbol: 'Repair' (spanner), "
        "'Give away' (two hands passing a box), 'Recycle point' (bin with three curved arrows), and 'Not the rubbish' (a household bin with a "
        "red cross over it).",
    "before-you-give-away.svg": "A checklist on a clipboard with four ticked rows, each with a small symbol: '1 Back up' (folder), "
        "'2 Sign out' (door), '3 Wipe' (clean sparkle), '4 Pass it on' (box). A laptop plugged into a wall socket sits beside the clipboard.",
    "section-11": "Section picture, 480x340: a garden shed office desk with a laptop, a folded soft cloth, a small brush and a USB stick, a plant "
        "and a watering can on a shelf, and soft daylight from a window. No words needed.",
}


def kit(name, alt):
    return pic(name, alt)


OCT = "upd.list[name=Security update, October 2026].state"
VIRUS = "upd.list[name=Virus protection update].state"
PLANTS = "Documents/Garden/Plant list.txt"
NEW_PLANTS = "Planted this year\nTomatoes\nBeans\nSunflowers\nCarrots\n"

clean_lesson = lesson("clean-your-pc", "Clean Your PC", "Clear dust and dirt from a keyboard, mouse and vents without harm.",
    learn("Dust builds up", "<p>Tess keeps her PC in a garden shed, so dust and crumbs soon find it. A computer lets out heat through its "
          "<strong>vents</strong>, the slots you met in Section 2. When dust blocks them, air cannot flow and the PC can get too hot.</p>"
          "<p>A little cleaning now and then helps the PC and keeps the keys and mouse pleasant to use.</p>"),
    learn("Before you touch anything", warn("Shut the PC down and unplug the power cable before you clean. Unplug the keyboard and mouse too. "
                                            "For wireless ones, switch them off or take out the batteries. Do not open the case.")
          + "<p>Liquid and electricity do not mix. If you need some water, put a very small amount on a cloth, never straight onto the PC. "
          "Let everything dry before you plug it in again.</p>"),
    learn("The right tools", "<p>You need very little. A soft <strong>microfibre cloth</strong> wipes surfaces. A soft brush lifts dust from gaps. "
          "A can of <strong>compressed air</strong>, which is air squeezed into a can, blows dust out. Hold the can upright and use short "
          "bursts.</p><!--term-->"
          "<p>Do not use a vacuum cleaner or a blower. They can make <strong>static electricity</strong>, a tiny spark that can harm the parts "
          "inside.</p><!--term-->",
          terms=[term("Compressed air", "Air squeezed into a can, used to blow dust out of gaps."),
                 term("Static electricity", "A small charge that builds up on things and can harm computer parts.")],
          image=kit("cleaning-kit.svg", "Cleaning tools: a soft cloth, a soft brush, a can of air held upright and an unplugged power plug.")),
    task("Your turn: crumbs in the keyboard", "<p>Ivan ate a biscuit over Tess's keyboard. The cleaning bench below works with a click or a tap. Make "
         "it safe first. Then choose a good tool, clean all four spots and get the PC working again.</p>",
         {"lab": "clean", "item": "keyboard"},
         [("off", {}), ("unplug", {}), ("tool", {"id": "air"}), ("use", {"spot": 1}), ("use", {"spot": 2}), ("use", {"spot": 3}),
          ("use", {"spot": 4}), ("plug", {}), ("start", {})],
         [check("did", "The PC was shut down first", "Shut the PC down before anything touches the keys.", act="off"),
          check("did", "The power was unplugged", "With the PC off, take the plug out.", act="unplug"),
          check("is", "The keyboard is clean and the PC works again", "Clean every spot, let anything wet dry, then plug in and turn on.",
                what="done", is_=True)],
         ["Shut down the PC.", "Unplug it.", "Choose the can of compressed air.", "Clean the first spot.", "Clean the second spot.",
          "Clean the third spot.", "Clean the fourth spot.", "Plug the PC in.", "Turn it on."],
         "Two steps come before any tool: off, then unplugged."),
    learn("Vents and fans", warn("Clean only the outside openings you can reach. Keep the case closed.")
          + "<p>Many PCs have a <strong>fan</strong>, a small spinning part that moves air. A burst of air can spin it very fast. If you can safely "
          "reach a fan from outside, hold it still with a cotton bud while you blow.</p>"
          "<p>Keep the vents clear afterwards. A PC on a hard desk, with space round it, collects less fluff than one on a carpet.</p>"),
    task("Your turn: dusty vents", "<p>Tess's computer case is humming loudly and its vents are grey with fluff. On the cleaning bench, "
         "make the PC safe, clean the four dusty places and start it again. Nothing wet may go near the vents.</p>",
         {"lab": "clean", "item": "vents"},
         [("off", {}), ("unplug", {}), ("tool", {"id": "brush"}), ("use", {"spot": 1}), ("use", {"spot": 2}), ("use", {"spot": 3}),
          ("use", {"spot": 4}), ("plug", {}), ("start", {})],
         [check("did", "The PC was off before cleaning", "Shut the PC down before you touch the vents.", act="off"),
          check("did", "The plug was out", "Unplug the PC once it is off.", act="unplug"),
          check("is", "All four places are clear and the PC is running", "Use a dry tool on every dusty place, then plug in and turn on.",
                what="done", is_=True)],
         ["Shut down the PC.", "Unplug it.", "Choose the soft brush.", "Clean the top vent.", "Clean the fan.", "Clean the side vent.",
          "Clean the bottom vent.", "Plug the PC in.", "Turn it on."],
         "Air or a soft brush will do. Anything damp stays away."),
    learn("Screen and mouse", "<p>You cleaned a screen in Section 2: dry cloth first, then a very slightly damp one for a stubborn mark. A mouse "
          "is cleaned the same way. Wipe the buttons, the sides and the underneath, with the mouse switched off or unplugged.</p>"
          + wrong("Sprayed cleaner straight onto the keys or screen? Shut down, unplug, wipe it and leave it to dry fully before use.",
                  "Spilled a drink? Turn off and unplug if it is safe to touch, do not switch on again, and ask for help.")),
    quiz("What must you do before you start cleaning a PC?",
         ["Shut it down and take out the power plug", "Spray some water on it to loosen the dust", "Open the case so that dust can fall out", "Run a vacuum cleaner gently over the top"],
         "With the PC off and unplugged, nothing can switch on or give a shock while you clean."),
    learn("What you know now", "<p>You can now clean the outside of a computer, its keyboard, its mouse and its vents with care. Make it safe first, choose a gentle dry tool, and let anything damp dry before you plug in again.</p>",
          remember=["Shut down and unplug before you clean.", "Soft cloth, soft brush or short bursts of air. No vacuum cleaner.",
                    "Never put liquid straight onto the PC, and do not open the case."]),
)

tidy_lesson = lesson("tidy-your-files", "Tidy Your Files", "Sort downloads, empty the Recycle Bin and free up space safely.",
    learn("Why tidy?", "<p>Files pile up. A crowded PC makes things hard to find, and it can run short of <strong>storage</strong>, the space "
          "where files and apps are kept. Updates and new photos need room too.</p><!--term-->"
          "<p>Tidying is not throwing everything away. The aim is to keep what matters and remove what you are sure you do not need.</p>",
          terms=[term("Storage", "The space inside a PC where your files and apps are kept.")]),
    learn("Start with Downloads", warn("Look at each file before you delete it. A downloaded form, ticket or photo may be your only copy.")
          + "<p>The <strong>Downloads</strong> folder collects things you saved from the internet and email. Open it now and then. "
          "For each file, ask: Do I still need it? Do I have it somewhere else?</p>"
          "<p>Move the keepers to a proper home, such as Documents or Pictures. Delete the rest. To move a file, right click it, or press and "
          "hold, then choose <strong>Move to</strong>.</p>",
          image=kit("keep-or-remove.svg", "Files being sorted into two boxes, one to keep and one to remove, after a careful look.")),
    task("Your turn: sort the Downloads folder", "<p>File Explorer on the practice PC is open at Tess's Downloads. Click, or tap, a file to choose it. Tess needs "
         "<strong>Seed order.txt</strong>, so move it to <strong>Documents</strong>, then the <strong>Garden</strong> folder. "
         "<strong>Last year's leaflet.txt</strong> is out of date, so delete it.</p>",
         {"files": {"Downloads/Seed order.txt": "Seed order\nBeans\nCarrots\nSunflowers\n",
                    "Downloads/Last year's leaflet.txt": "Open day leaflet from last year.\n"},
          "open": [["explorer", {"path": "Downloads"}]]},
         [("move", {"path": "Downloads/Seed order.txt", "to": "Documents/Garden"}), ("delete", {"path": "Downloads/Last year's leaflet.txt"})],
         [check("file", "The seed order is in the Garden folder", "Move Seed order.txt into Documents, then Garden.", path="Documents/Garden/Seed order.txt"),
          check("gone", "The seed order has left Downloads", "Use Move to, so no second copy stays behind.", path="Downloads/Seed order.txt"),
          check("in_bin", "The old leaflet is in the Recycle Bin", "Delete last year's leaflet from Downloads.", name="Last year's leaflet.txt")],
         ["Right click Seed order.txt, or press and hold it.", "Choose Move to.", "Pick Documents, then Garden.", "Select Last year's leaflet.txt.", "Choose Delete."],
         "One file is kept in a new home. The other goes to the bin."),
    learn("The bin still takes space", warn("Emptying the Recycle Bin is final. Look inside first.")
          + "<p>A deleted file waits in the <strong>Recycle Bin</strong>, as you saw in Section 5. It still takes up space until the bin is "
          "emptied. Open the bin, check the names, put back anything you want, and only then empty it.</p>"),
    task("Your turn: check the bin, then empty it", "<p>Open the Recycle Bin on the practice desktop by double clicking it, or tapping it twice. "
         "<strong>Seed list.txt</strong> was deleted by mistake, so restore it first. Then empty the bin.</p>",
         {"files": {"Documents/Garden/Seed list.txt": "Seeds in the tin\nBeans\nPeas\n", "Downloads/Old flyer.txt": "An old flyer.\n"},
          "before": [["delete", {"paths": ["Documents/Garden/Seed list.txt", "Downloads/Old flyer.txt"]}]]},
         [("bin_restore", {"path": "Documents/Garden/Seed list.txt"}), ("bin_empty", {})],
         [check("file", "The seed list is back in the Garden folder", "Restore Seed list.txt before you empty the bin. Start again if it has gone.",
                path="Documents/Garden/Seed list.txt"),
          check("is", "The Recycle Bin is empty", "Once the list is safe, empty the Recycle Bin.", what="bin", len=0)],
         ["Open the Recycle Bin.", "Select Seed list.txt.", "Choose Restore.", "Choose Empty Recycle Bin.", "Say yes."],
         "Restore comes first. Emptying comes second."),
    learn("Storage clean-up", "<p>Windows can show what is using space. Open <strong>Settings</strong>, then <strong>System</strong>, then "
          "<strong>Storage</strong>. <strong>Cleanup recommendations</strong> lists things you might remove, such as temporary files and unused "
          "apps. <strong>Temporary files</strong> are left over from apps and Windows. You choose what goes.</p><!--term-->"
          "<p><strong>Storage Sense</strong> can clear some of these by itself. It is off unless someone turns it on.</p>",
          terms=[term("Temporary files", "Left-over files that apps and Windows made while working.")]),
    task("Your turn: clear the left-overs", warn("Do not tick the Downloads folder. Ticking it would remove every file inside.")
         + "<p>Tess's PC is nearly full. Settings is open at Storage on the practice PC. Click, or tap, "
         "<strong>Temporary files</strong>. Remove the temporary files and the thumbnails, which are small preview pictures.</p>",
         {"open": [["settings", {"page": "system/storage"}]]},
         [("cleanup", {"items": ["temp", "thumbs"]})],
         [check("is", "The temporary files are gone", "Keep Temporary files ticked, then remove the ticked files.", what="store.temp.temp", is_=0),
          check("is", "The thumbnails are gone", "Keep Thumbnails ticked too, then remove the ticked files.", what="store.temp.thumbs", is_=0),
          check("file", "Tess's downloaded photo is still there", "The Downloads folder was cleared. Select Start again and leave it unticked.",
                path="Downloads/IMG_2041.jpg", given=True)],
         ["Open Temporary files.", "Check Temporary files and Thumbnails are ticked.", "Leave Downloads folder unticked.", "Choose Remove files.", "Choose Continue."],
         "Two boxes should be ticked. Downloads is not one of them."),
    quiz("Before you empty the Recycle Bin, what is the wisest thing to do?",
         ["Look inside and restore anything you need", "Restart the PC so that the bin can rest", "Move every file on the PC into the bin", "Turn off the internet until it is empty"],
         "Emptying cannot be undone, so a last look protects your files."),
    learn("What you know now", "<p>You can tidy a PC without losing what matters. Do a little now and then, so the job stays small. "
          "Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further.</p>",
          remember=["Look before you delete.", "Files in the Recycle Bin still take space.", "Leave Downloads unticked unless you have checked it."]),
)

backup_lesson = lesson("back-up-your-files", "Back Up Your Files", "Keep a second copy of your files and check that it works.",
    learn("What is a backup?", "<p>A PC can break, be stolen or be harmed by a virus. A <strong>backup</strong> is a second copy of your files "
          "kept <strong>somewhere else</strong>. Then one accident does not take everything.</p><!--term-->"
          "<p>A copy in another folder on the same drive is not a backup. If the drive fails, both copies are lost together.</p>",
          terms=[term("Backup", "A second copy of your files, kept somewhere else.", "a copy on a USB stick")]),
    learn("Where can it go?", "<p>Two common places are an <strong>external drive</strong> or USB stick, and <strong>online</strong> storage, "
          "often called the cloud. A free Microsoft account includes a limited amount of space, 5 GB on OneDrive.</p>"
          "<p>A handy rule is <strong>3-2-1</strong>: keep at least 3 copies, on 2 kinds of device, with 1 kept somewhere else.</p><!--term-->",
          terms=[term("3-2-1 rule", "Three copies, on two devices, with one kept somewhere else.")],
          image=kit("three-copies.svg", "The same folder kept three times: on a PC, on a USB stick in a drawer and online in the cloud.")),
    learn("Windows tools", "<p><strong>Windows Backup</strong> copies your Desktop, Documents, Pictures, Videos and Music folders to OneDrive, "
          "and many of your settings. It needs a personal Microsoft account. It does not copy everything, such as whole programs. "
          "Find it by searching from Start for <strong>backup</strong>.</p>"
          "<p><strong>File History</strong> is another Windows tool that copies your files to an external drive.</p>"),
    task("Your turn: back up online", "<p>Tess wants her garden records safe. On the practice PC, click, or tap, Start and open "
         "<strong>Windows Backup</strong>. Back up at least the <strong>Documents</strong> and <strong>Pictures</strong> folders.</p>",
         {}, [("open", {"app": "backup"}), ("backup_run", {"folders": ["Documents", "Pictures"]})],
         [check("is", "Documents and Pictures are backed up", "Make sure both folders are switched on, then choose the blue Back up button below them.",
                what="backup.folders", has=["Documents", "Pictures"])],
         ["Open Start.", "Search for backup.", "Open Windows Backup.", "Check Documents and Pictures are on.", "Choose the blue Back up button below the folders."],
         "Windows Backup is found with the search box in Start."),
    learn("Look after a backup drive", "<p>Plug your backup drive in, copy your files, then <strong>eject</strong> it and put it away. "
          "Some harmful software can spoil any drive that is connected, but it cannot reach one in a drawer.</p>"
          "<p>Some cloud folders <strong>sync</strong>, which means they stay the same everywhere. Delete a file on one device and it can vanish "
          "on the others too. Syncing alone is not enough.</p><!--term-->",
          terms=[term("Sync", "Keeping the same files matching on more than one device.")]),
    task("Your turn: a copy on a USB stick", "<p>A USB stick is already in the practice PC. Open <strong>Windows Backup</strong> from Start, "
         "and choose <strong>Back up to USB drive</strong>. Then eject the stick with the USB button at the bottom of the screen, "
         "ready to put away.</p>",
         {"state": {"dev": {"usb": True}}},
         [("open", {"app": "backup"}), ("backup_drive", {}), ("usb_eject", {})],
         [check("did", "The files were copied to the USB drive", "In Windows Backup, choose Back up to USB drive.", act="backup_drive"),
          check("did", "The stick was ejected safely", "Choose the USB button on the taskbar, then Eject USB stick.", act="usb_eject")],
         ["Open Windows Backup.", "Choose Back up to USB drive.", "Choose the USB button on the taskbar.", "Choose Eject USB stick."],
         "Copy first, then eject."),
    learn("Test your backup", "<p>A backup you have never opened may not work. Now and then, <strong>restore</strong> one file, which means "
          "bringing it back from the copy. Open it and check that it reads properly. Choose a file that does not matter much, and do not "
          "replace newer work with an older copy.</p><!--term-->",
          terms=[term("Restore", "To bring a file back from a copy.")]),
    task("Your turn: bring a lost file back", "<p>Tess's <strong>Plant list.txt</strong> was backed up, then deleted for good. Open "
         "<strong>Windows Backup</strong> on the practice PC, choose <strong>Restore files</strong> and bring the list back.</p>",
         {"before": [["backup_run", {"folders": ["Documents"]}], ["delete_forever", {"path": PLANTS}]]},
         [("open", {"app": "backup"}), ("restore_file", {"path": PLANTS, "from": "cloud"})],
         [check("file", "The plant list is back in the Garden folder", "In Restore files, choose Restore beside Plant list.txt.", path=PLANTS)],
         ["Open Windows Backup.", "Choose Restore files.", "Find Plant list.txt.", "Choose Restore."],
         "Look for the Restore files tab inside Windows Backup."),
    fill("Complete Ivan's note about backups.",
         ["A backup is a second [[copy]] kept somewhere else.", "Unplug the backup [[drive]] after you use it.", "[[Test]] it by bringing a file back."],
         ["folder", "screen", "delete"],
         "A second copy, kept apart and checked, is what saves your files."),
    quiz("Which of these is a real backup of Tess's photos?",
         ["A copy on a USB stick kept in a drawer", "A copy in a second folder on the same drive", "A shortcut to the photos on the desktop", "The same photos left in the Recycle Bin"],
         "The copy has to live somewhere else. If the PC fails, the stick in the drawer is still fine."),
    learn("What you know now", "<p>You can make a backup, keep it safe and bring a file back. Back up again whenever you add files that you would hate to lose. "
          "To learn more, see the <a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
          remember=["A backup is a second copy kept somewhere else.", "Use a drive, the cloud, or both.", "Test it by restoring a file."]),
)

slow_lesson = lesson("updates-and-slow-pc", "Something Went Wrong? Updates and a Slow PC",
    "Get updates working, speed up a slow PC and know when to ask for help.",
    learn("Updates keep a PC healthy", "<p>An <strong>update</strong> is a fix or improvement to Windows or an app. Many fix weak spots that "
          "harmful software could use. To look for them, open <strong>Start</strong>, then <strong>Settings</strong>, then "
          "<strong>Windows Update</strong>, and choose <strong>Check for updates</strong>.</p><!--term-->",
          terms=[term("Update", "A fix or improvement for Windows or an app.")]),
    learn("Restarting to finish", warn("Save your work first. Keep a laptop plugged in, and do not switch off while updates are being installed.")
          + "<p>Some updates finish only after a <strong>restart</strong>, which turns the PC off and on again. If Windows asks, restart when "
          "it suits you. If the check fails, look at your internet connection first.</p>"),
    task("Your turn: updates will not arrive", "<p>Tess says, \"The PC cannot check for updates.\" Something is switched off. On the practice "
         "PC, click, or tap, the small icons near the clock, find the problem and fix it. Then use Windows Update to check, install and restart. Sign in with PIN "
         "<strong>2580</strong>.</p>",
         {"set": {"wifi": False}},
         [("set", {"key": "wifi", "value": True}), ("open", {"app": "settings", "page": "update"}), ("update_check", {}), ("update_install", {}),
          ("restart", {}), ("signin", {"pin": "2580"})],
         [check("is", "The security update is installed", "Connect Wi-Fi, check for updates, install them and restart.", what=OCT, is_="installed"),
          check("is", "The virus protection update is installed", "Choose Download and install in Windows Update.", what=VIRUS, is_="installed"),
          check("did", "You signed in again after the restart", "After the restart, sign in with PIN 2580.", act="signin")],
         ["Turn Wi-Fi on.", "Open Settings, then Windows Update.", "Choose Check for updates.", "Choose Download & install.", "Choose Restart now.",
          "Sign in with 2580."],
         "Look at the network icon near the clock."),
    learn("Why is it slow?", "<p>A slow PC often has too much to do. Save your work, close the apps and web page tabs you do not need, then "
          "choose <strong>Start</strong>, <strong>Power</strong>, <strong>Restart</strong>. This is a good first step for many odd problems.</p>"
          "<p>Some apps open by themselves when the PC starts. In <strong>Settings</strong>, <strong>Apps</strong>, <strong>Startup</strong>, "
          "switch off the ones you know you do not need.</p><!--term-->",
          terms=[term("Startup app", "An app that opens by itself when the PC starts.")],
          image=kit("slow-pc-steps.svg", "Steps for a slow PC: save work, close apps, restart, update and free up space.")),
    task("Your turn: a sluggish morning", "<p>Tess typed <strong>Carrots</strong> into her plant list but has not saved it. Click, or tap, <strong>File</strong> "
         "in Notepad and save the list. In Settings, stop <strong>Media Player</strong> from opening at startup. Then restart the PC.</p>",
         {"open": [["notepad", {"path": PLANTS}], "photos", "player", "browser"], "before": [["note_type", {"text": NEW_PLANTS}]]},
         [("note_save", {}), ("startup", {"app": "player", "on": False}), ("restart", {})],
         [check("file", "The plant list was saved with Carrots", "Save in Notepad before you restart. Start again if the word is lost.",
                path=PLANTS, has="Carrots"),
          check("is", "Media Player no longer starts by itself", "Open Settings, Apps, Startup and switch Media Player off.", what="apps.player.startup", is_=False),
          check("did", "The PC was restarted", "Choose Start, then Power, then Restart.", act="restart")],
         ["Save the list in Notepad.", "Open Settings.", "Choose Apps, then Startup.", "Switch off Media Player.", "Choose Start, Power, Restart."],
         "Save before anything else."),
    learn("Other things to try", "<p>If it is still slow, install updates, free up space as in the last lesson, remove apps you never use and run "
          "a quick scan in <strong>Windows Security</strong>. An old PC may stay slow even after all of this.</p>"
          + wrong("A \"booster\" or \"cleaner\" pop-up offers to speed up your PC? Close it. You do not need one.",
                  "Do not turn off updates or virus protection to gain speed.")),
    task("Your turn: try it or ask for help?", "<p>Ivan has a list of problems. On the sorting board, tap a card, then tap the box where it belongs.</p>",
         {"lab": "match",
          "boxes": [{"id": "self", "label": "Try this yourself"}, {"id": "help", "label": "Ask for help"}],
          "cards": [{"id": "tabs", "label": "Slow with lots of tabs open", "box": "self", "why": "Close what you do not need and restart."},
                    {"id": "waiting", "label": "An update says restart needed", "box": "self", "why": "Save your work, then restart."},
                    {"id": "full", "label": "The drive is nearly full", "box": "self", "why": "Tidy your files and use the storage clean-up."},
                    {"id": "hot", "label": "Still very hot after cleaning vents", "box": "help", "why": "Heat that stays can point to a fault."},
                    {"id": "noise", "label": "A new grinding noise", "box": "help", "why": "A strange noise can mean a part is failing."},
                    {"id": "crash", "label": "It keeps crashing again and again", "box": "help", "why": "Repeated crashes need someone to look."}]},
         [("put", {"card": c, "box": b}) for c, b in [("tabs", "self"), ("waiting", "self"), ("full", "self"), ("hot", "help"),
                                                      ("noise", "help"), ("crash", "help")]],
         [check("is", "Every problem is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the lots of tabs card in Try this yourself.", "Put the restart needed card in Try this yourself.",
          "Put the nearly full card in Try this yourself.", "Put the very hot card in Ask for help.", "Put the grinding noise card in Ask for help.",
          "Put the crashing card in Ask for help."],
         "Three are everyday jobs. Three could be a broken part."),
    quiz("Tess's PC is slow and many apps are open. What should she try first?",
         ["Save her work, close extra apps and restart", "Turn off virus protection so it runs faster", "Buy a cleaner app from the first pop-up", "Unplug it at the wall while it is busy"],
         "Closing what is not needed and restarting is safe, free and often enough."),
    learn("What you know now", "<p>You have a calm plan for updates and a slow PC. Try the safe steps one at a time, and see whether each one helps. If something still "
          "seems wrong, a person you trust or a repair shop can look.</p>",
          remember=["Save first, then close apps and restart.", "Keep updates and protection on.",
                    "Ask for help if it stays slow, very hot, noisy or keeps crashing."]),
)

recycle_lesson = lesson("recycle-an-old-pc", "Recycle an Old PC", "Wipe an old PC, pass it on or recycle it safely.",
    learn("Old does not mean rubbish", "<p>A working PC may still help someone. A broken one may be repaired. Think in this order: repair it, "
          "give it away or pass it on, and recycle it if it cannot be used.</p>"
          "<p>Old electronics are called <strong>e-waste</strong>. They can hold harmful materials, such as lead and mercury. Poor handling "
          "can hurt people, especially children.</p><!--term-->",
          terms=[term("E-waste", "Old electrical and electronic items that are thrown out.", "a broken laptop")],
          image=kit("old-pc-choices.svg", "Choices for an old PC: repair, give away or take to a recycling point, but never the household rubbish.")),
    learn("Batteries need care", warn("Do not crush, pierce or wet a battery. A damaged one can catch fire. If a battery is swollen, stop using "
                                      "the device and ask a recycling centre for advice. Do not take a battery out of a sealed laptop yourself.")
          + "<p>Never put computers or batteries in the household rubbish. Use a collection point, a recycling centre or a shop that takes old "
          "items back. Rules differ, so check what is offered in your country.</p>"),
    learn("Before it leaves you", "<p>Make these checks first:</p>"
          + steps("Back up the files you want to keep.", "If codes or sign-ins use this device, set up another one first.",
                  "Sign out of your accounts.", "Wipe the PC.")
          + "<p>Deleting files, or emptying the Recycle Bin, does <strong>not</strong> wipe a PC. Only wipe a PC that is yours.</p>",
          image=kit("before-you-give-away.svg", "A checklist before passing on a PC: back up, sign out, wipe and pass it on.")),
    learn("Resetting Windows 11", warn("A reset that removes everything cannot be undone. Back up first, and keep the PC plugged in.")
          + "<p>Open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>, then <strong>Reset this PC</strong>. "
          "To give it away, choose <strong>Remove everything</strong>, not keep my files.</p><!--term-->"
          "<p>On a real PC, choose <strong>Change settings</strong> and turn on <strong>Clean data</strong>. It takes longer, and it makes old "
          "files much harder to get back. The practice PC does not show this switch.</p>",
          terms=[term("Reset", "Putting Windows back to a fresh start. It can also remove your files.")]),
    task("Your turn: where should each one go?", "<p>Tess is clearing a cupboard at the garden. On the sorting board, tap a card, then tap the "
         "box that suits it best.</p>",
         {"lab": "match",
          "boxes": [{"id": "use", "label": "Repair or pass on"}, {"id": "point", "label": "Take to a recycling point"},
                    {"id": "advice", "label": "Get advice first"}],
          "cards": [{"id": "laptop", "label": "A working laptop, not needed", "box": "use", "why": "Someone else can use it, once it is wiped."},
                    {"id": "key", "label": "A screen with one loose cable", "box": "use", "why": "A new cable may be all it needs."},
                    {"id": "mouse", "label": "A mouse that is snapped in two", "box": "point", "why": "It is electrical, so it goes to a collection point."},
                    {"id": "cells", "label": "Used-up mouse batteries", "box": "point", "why": "Batteries never go in household rubbish."},
                    {"id": "swollen", "label": "A swollen laptop battery", "box": "advice", "why": "It could catch fire. Ask a recycling centre."},
                    {"id": "wet", "label": "A crushed, damp battery pack", "box": "advice", "why": "A damaged battery is a fire risk. Ask first."}]},
         [("put", {"card": c, "box": b}) for c, b in [("laptop", "use"), ("key", "use"), ("mouse", "point"), ("cells", "point"),
                                                      ("swollen", "advice"), ("wet", "advice")]],
         [check("is", "Every item has a safe place to go", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the working laptop in Repair or pass on.", "Put the screen in Repair or pass on.", "Put the snapped mouse in the recycling box.",
          "Put the used batteries in the recycling box.", "Put the swollen battery in Get advice first.", "Put the damp battery pack in Get advice first."],
         "Damaged batteries are special. They need advice."),
    task("Your turn: ready to give away", warn("On the practice PC only. A real reset removes your files for good.")
         + "<p>This practice PC is going to a local youth club. First open <strong>Windows Backup</strong> and back up "
         "Documents and Pictures. Then open Settings, System, Recovery and reset it, choosing <strong>Remove everything</strong>.</p>",
         {}, [("open", {"app": "backup"}), ("backup_run", {"folders": ["Documents", "Pictures"]}),
              ("open", {"app": "settings", "page": "system/recovery"}), ("reset_pc", {"keep": False})],
         [check("did", "The files were backed up", "Back up Documents and Pictures before the reset.", act="backup_run"),
          check("is", "The PC was reset with everything removed", "In Recovery, choose Reset this PC and Remove everything.", what="reset.keep", is_=False)],
         ["Open Windows Backup.", "Choose the blue Back up button below the folders.", "Open Settings, System, Recovery.", "Choose Reset PC.",
          "Choose Remove everything, then Next.", "Confirm the reset."],
         "Back up first. The reset comes last."),
    fill("Finish the safe order for an old PC.",
         ["[[Back]] up the files you want.", "Sign [[out]] of your accounts.", "Choose [[Remove]] everything when you reset."],
         ["Keep", "over", "Print"],
         "Save your files, leave your accounts, then wipe."),
    quiz("Which step must come before you reset a PC and remove everything?",
         ["Copy the files you want to keep elsewhere", "Empty the Recycle Bin and nothing more", "Take the battery out of the sealed case", "Choose the option that keeps your files"],
         "A full reset removes your files, so your own copy must be safe somewhere else first."),
    learn("What you know now", "<p>You can give an old computer a safe next step, without giving away your files. A working machine may help someone else, and a broken "
          "one can be recycled properly. Check the choices near you.</p>",
          remember=["Repair or pass on before recycling.", "Never put electricals or batteries in household rubbish.",
                    "Back up, sign out, then wipe."]),
)

final_lesson = lesson("computer-final-project", "Final Project and Quiz", "Check what you know and use your new skills to help Tess.",
    learn("You have come a long way", "<p>You began with the parts of a computer. Since then you have set one up, worked with files, gone online, "
          "stayed safe, printed and looked after a PC.</p>"
          "<p>First come six questions from across the course. Then you help Tess get ready for the garden open day, in three jobs on the "
          "practice PC. Take your time. You can start any job again.</p><!--term-->",
          terms=[term("Project", "A bigger job with several steps that uses many skills together.")]),
    quiz("A plug will not go into a port. What is the right move?",
         ["Stop and check the shape and way round", "Push harder until you hear it click in", "File the plug down until it fits inside", "Twist it quickly from one side to another"],
         "A correct plug fits without force. Forcing it can bend pins."),
    quiz("You copy a file into another folder. What happens to the first one?",
         ["It stays where it was, and a copy appears", "It leaves its folder and moves to the new one", "It goes to the Recycle Bin to be checked", "It changes its name to show it is old"],
         "Copy makes a second one. Move takes the file away from where it was."),
    quiz("A web page has no author or date and promises a magic plant cure. What should you do?",
         ["Check the claim on a second trusted page", "Believe it because the page looks bright", "Send it to all your friends straight away", "Buy the cure before the offer runs out"],
         "Who wrote it, when and why matter. A second reliable source helps you decide."),
    quiz("A caller asks for the sign-in code that has reached your phone. What do you do?",
         ["Refuse to share it and end the call", "Read it out slowly so they can note it", "Send it to them in a text message instead", "Give only the first half of the numbers"],
         "A code is for you alone. Anyone asking for it could be trying to get into your account."),
    quiz("Before you pay an online shop, what should you check about the price?",
         ["The total, with delivery costs included", "Only the price of the first item listed", "The size of the discount shown in red", "How fast the countdown clock is moving"],
         "The total is what you will really pay. Delivery can add to it."),
    quiz("Why is it wise to use print preview?",
         ["It shows the pages before any paper is used", "It makes the printer work twice as quickly", "It fills the printer with fresh coloured ink", "It saves the file to your online storage"],
         "Preview lets you spot wrong pages or odd layouts first, so paper is not wasted."),
    task("Project 1: Tess's post", "<p>In the <strong>Mail</strong> app on the practice PC, click, or tap, each email to read it. One is a "
         "scam, so report it. Ivan asked about watering the beans. Reply and say <strong>Yes, I can</strong>.</p>",
         {"open": ["mail"]},
         [("mail_report", {"id": "m2"}), ("mail_reply", {"id": "m1", "body": "Yes, I can water the beans on Monday."})],
         [check("did", "The scam email was reported", "Find the email that rushes you to pay, and choose Report phishing.", act="mail_report", args={"id": "m2"}),
          check("did", "Ivan has a reply", "Open Ivan's email, choose Reply, type your answer and send it.", act="mail_reply", args={"id": "m1"})],
         ["Open the Parcel Office email.", "Choose Report phishing.", "Open Ivan's email.", "Choose Reply.", "Type Yes, I can.", "Choose Send."],
         "Pressure and a fee to pay are warning signs.", project=True),
    task("Project 2: the open day notice", "<p>Open <strong>Notepad</strong> on the practice PC and type a short notice. Click, or tap, in "
         "the page first. Include the words <strong>Open day</strong> and <strong>Sunday</strong>. Save it in Documents, Garden as "
         "<strong>Notice</strong>. Then print <strong>2</strong> copies.</p>",
         {},
         [("open", {"app": "notepad"}), ("note_type", {"text": "Open day\nSunday at 2 pm\nTea, cake and seeds\n"}),
          ("note_save_as", {"path": "Documents/Garden/Notice.txt"}), ("print", {"file": "Documents/Garden/Notice.txt", "copies": 2})],
         [check("file", "Notice is saved in the Garden folder with the right words", "Type Open day and Sunday, then use Save as with the name Notice.",
                path="Documents/Garden/Notice.txt", has=["Open day", "Sunday"]),
          check("did", "Two copies were printed", "Open Print, set the copies to 2 and print.", act="print",
                args={"file": "Documents/Garden/Notice.txt", "copies": 2})],
         ["Open Notepad.", "Type your notice.", "Choose Save as.", "Pick Documents, Garden and name it Notice.", "Choose Print.", "Set 2 copies and print."],
         "Save first, then print.", project=True),
    task("Project 3: send it and keep it safe", "<p>In the <strong>Browser</strong>, click, or tap, "
         "the address bar and visit <strong>openpics.example</strong>. Download the sunflower field picture, which is free to use with credit to Ana Reyes. In <strong>Mail</strong>, email "
         "<strong>ivan@greenlane.example</strong>, attach the <strong>sunflower-field</strong> picture and credit Ana Reyes in your message. Last, back up "
         "Documents in <strong>Windows Backup</strong>.</p>",
         {},
         [("open", {"app": "browser", "page": "openpics.example"}), ("web_download", {"file": "sunflower-field"}),
          ("open", {"app": "mail"}),
          ("mail_send", {"to": "ivan@greenlane.example", "subject": "Open day", "body": "Here is a picture for the poster. Photo by Ana Reyes.", "attach": "Downloads/sunflower-field.jpg"}),
          ("open", {"app": "backup"}), ("backup_run", {"folders": ["Documents"]})],
         [check("file", "The sunflower picture is in Downloads", "Visit openpics.example and download the sunflower field picture.",
                path="Downloads/sunflower-field.jpg"),
          check("did", "Ivan was sent the picture", "Write to ivan@greenlane.example, attach sunflower-field from Downloads and send it.",
                act="mail_send", args={"to": "ivan@greenlane.example", "attach": "Downloads/sunflower-field.jpg"}),
          check("is", "The maker of the picture is credited", "Name Ana Reyes in your message to Ivan.",
                what="sent[to=ivan@greenlane.example].body", has="Ana Reyes"),
          check("is", "Documents is backed up", "Open Windows Backup and back up the Documents folder.", what="backup.folders", has="Documents")],
         ["Open the Browser.", "Go to openpics.example.", "Download the sunflower field picture.", "Open Mail and choose New email.",
          "Type Ivan's address, a subject and a message naming Ana Reyes.", "Attach sunflower-field.jpg and send.", "Open Windows Backup.",
          "Check Documents is on, then choose the blue Back up button."],
         "Three apps: the browser, then mail, then backup.", project=True),
    learn("What you know now", "<p>You can now use a computer with confidence: set it up, find your files, go online, stay safe and care for it. "
          "Keep practising on your own PC, a little at a time.</p>"
          "<p>Ready for more? Try the <a href=\"../windows-course/index.html\">Windows 11 course</a>, "
          "the <a href=\"../word-course/index.html\">Word course</a> or the <a href=\"../excel-course/index.html\">Excel course</a>.</p>",
          remember=["Save, back up and check before you delete.", "Stop and think before you click, pay or share.",
                    "Asking for help is a good skill."]),
)

L = [clean_lesson, tidy_lesson, backup_lesson, slow_lesson, recycle_lesson, final_lesson]

if __name__ == "__main__":
    write(11, L)
