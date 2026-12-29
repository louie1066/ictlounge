"""Computer Essentials Intermediate, Section 2: Upgrade Safely. See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section: file name in images/computer-course-2/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-2" is the brief for the 480x340 section picture.
PICTURES = {
    "slow-part-first.svg": "A desktop PC in the middle with a large magnifying glass over it. Three cards round it, each with a simple symbol: "
        "'Memory' (a green memory stick), 'Drive' (a flat drive), 'Too many apps' (several overlapping windows). Words under the glass: 'Look first'.",
    "memory-shapes.svg": "Two memory sticks drawn flat, one above the other, to scale: a long one labelled 'DIMM' with the words 'Desktop PC' and "
        "a much shorter one labelled 'SO-DIMM' with the words 'Laptop'. Gold contacts along the bottom edge of each.",
    "memory-notches.svg": "Three memory sticks of the same length stacked in a column, labelled 'DDR3', 'DDR4' and 'DDR5', each with its notch in "
        "a clearly different place on the gold edge. A small circle highlights each notch. Words at the bottom: 'They do not mix'.",
    "sata-and-m2-drives.svg": "Three drives side by side: a flat box labelled '2.5-inch SATA', a thin stick with two notches labelled 'M.2 SATA', and a "
        "thin stick with one notch labelled 'M.2 NVMe'.",
    "power-off-order.svg": "Four numbered panels in a 2x2 grid: '1 Shut down' (a screen with a power symbol), '2 Unplug' (a plug out of a wall "
        "socket), '3 Hold the button' (a finger on a power button with a small clock showing 15), '4 Touch metal' (a hand on the bare metal of an open case).",
    "power-supply-never.svg": "An open desktop case seen from the side. The metal power supply box at the bottom has a red border, a lightning "
        "warning triangle and a red cross over a screwdriver. Words beside it: 'Never open this'.",
    "memory-click.svg": "A side view of a memory slot with a clip at each end. A memory stick is held level above it, its notch lined up with the "
        "bump in the slot. Two hands press on the two ends. Words: 'Line up the notch', 'Press both ends', 'Click'.",
    "m2-screw.svg": "Two side views of a motherboard. First: a thin M.2 drive pushed into its slot, sticking up at a slant, words 'Slide in'. "
        "Second: the same drive lying flat with a tiny screw at its far end, words 'Press flat' and 'Screw'.",
    "section-2": "Section picture, 480x340: a garden shed workbench with an open desktop PC lying on its side, a memory stick and a flat SSD on a "
        "cloth, a small screwdriver, a pot of screws and a plant. No words needed.",
}


def lab(parts=None, **more):
    """A step's "win" for the upgrade activity."""
    w = {"lab": "upgrade", **more}
    if parts is not None:
        w["parts"] = parts
    return w


SAFE = [("off", {}), ("unplug", {}), ("drain", {}), ("open", {}), ("ground", {})]
END = [("close", {}), ("plug", {}), ("start", {})]
SAFE_WORDS = ["Press Shut down.", "Press Unplug.", "Press Hold power button.", "Press Take cover off.", "Press Touch bare metal."]
END_WORDS = ["Press Put cover on.", "Press Plug in.", "Press Start the PC."]
BACK = [("backup", {})]
BACK_WORDS = ["Press Back up files."]
ADULT = "For a real PC, work with an adult."


def safely(fail="Follow the safe order: shut down, unplug, hold the power button, then open."):
    return check("did", "The power left inside was used up", fail, act="drain")


# ---------------------------------------------------------------- 1. Is an upgrade worth it?
MEMO = "Documents/Ivan check.txt"
MEMO_TEXT = "Ivan's PC\nDrive: HDD, 97% active time\n"

worth = lesson("is-an-upgrade-worth-it", "Is an Upgrade Worth It?", "Find the slow part, try free fixes, then decide what is worth changing.",
    learn("What an upgrade is", "<p>An <strong>upgrade</strong> means adding a part to a PC, or swapping one for a better one. Ivan's PC is old "
          "and slow. Tess's is a year old and has started to feel slow too. Before anyone buys anything, you need to know why.</p><!--term-->"
          "<p>In this section you will practise on a pretend PC. You do not have to open a real one, now or ever. A repair shop can do the "
          "work for you.</p>",
          terms=[term("Upgrade", "Adding a part to a PC, or swapping one for a better one.")]),
    learn("Find the slow part first", "<p>A PC is often held back by one part. That part is called the <strong>bottleneck</strong>, like the "
          "narrow neck of a bottle. Open <strong>Task Manager</strong> and look at <strong>Performance</strong> while the PC is doing your "
          "normal jobs.</p><!--term-->"
          "<p>If <strong>Memory</strong> stays nearly full, more memory may help. If an old hard disk stays very busy, the drive may be the "
          "problem. One quick look can mislead you, so look more than once.</p>",
          terms=[term("Bottleneck", "The one part that holds the rest of the PC back.")],
          image=pic("slow-part-first.svg", "A magnifying glass over a PC, with cards for memory, drive and too many open apps.")),
    task("Your turn: what is holding Ivan back?", "<p>This practice PC is Ivan's old one. Click, or tap, Start, search for <strong>Task Manager"
         "</strong> and open it. Choose <strong>Performance</strong>, then <strong>Disk 0</strong>. In Notepad, which is open, write the "
         "type of drive and its active time. Save it in <strong>Documents</strong> as <strong>Ivan check</strong>.</p>",
         {"specs": "ivan", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": MEMO_TEXT}), ("note_save_as", {"path": MEMO})],
         [check("file", "Your note names the type of drive", "Look for Type on the Disk 0 page. Write its letters in the note, then save it as Ivan check.",
                path=MEMO, has="HDD"),
          check("file", "Your note gives the active time", "Add the active time number from the Disk 0 page, then save again.", path=MEMO, has="97")],
         ["Open Start and search for Task Manager.", "Choose Performance.", "Choose Disk 0.", "In Notepad, write HDD and 97% active time.",
          "Save it in Documents as Ivan check."],
         "Disk 0 is the main drive. Its type and active time are both on that page."),
    learn("Free fixes come first", "<p>Some slow PCs need no new parts. Try these first, because they cost nothing:</p>"
          + bullets("Save your work and restart.", "Close apps and web page tabs you are not using.", "Stop apps you do not need from starting by themselves.",
                    "Free some space on the drive.", "Install updates.")
          + "<p>Then use the PC for a few days. If it is fine now, you have saved your money.</p>"),
    task("Your turn: free fixes for Ivan", "<p>Ivan's PC has a web browser open that nobody is using. Click, or tap, its close button. In "
         "<strong>Settings</strong>, go to <strong>Apps</strong>, then <strong>Startup</strong>, and switch off <strong>Media Player</strong>. "
         "Then go back and open <strong>System</strong>, <strong>Storage</strong>, <strong>Temporary files</strong>. Two boxes are already ticked: "
         "temporary files and thumbnails. Remove those, and leave <strong>Downloads</strong> without a tick.</p>",
         {"specs": "ivan", "open": ["browser"]},
         [("close", {"app": "browser"}), ("startup", {"app": "player", "on": False}), ("cleanup", {"items": ["temp", "thumbs"]})],
         [check("closed", "The unused browser is closed", "Close the browser window with its X button.", app="browser"),
          check("is", "Media Player no longer starts by itself", "In Settings, choose Apps, then Startup, and switch Media Player off.",
                what="apps.player.startup", is_=False),
          check("is", "The temporary files are gone", "In Storage, open Temporary files, keep that box ticked and remove the files.",
                what="store.temp.temp", is_=0),
          check("is", "The thumbnails are gone", "Keep Thumbnails ticked too, then remove the files.", what="store.temp.thumbs", is_=0)],
         ["Close the browser.", "Open Settings, then Apps, then Startup.", "Switch off Media Player.", "Open System, Storage, Temporary files.",
          "Leave the ticks on Temporary files and Thumbnails.", "Choose Remove files, then Continue."],
         "Three jobs: close, stop at startup, clean up."),
    learn("Which upgrade gives the most?", "<p>On many older PCs, two upgrades make the biggest difference.</p>"
          + table(["If you notice this", "Think about"],
                  ["Memory nearly full with your usual apps open", "More memory"],
                  ["A hard disk, slow to start and to open files", "An SSD"])
          + "<p>A new SSD can give an old PC more life. No single upgrade cures every slow PC. A virus or a failing part needs a different "
          "fix.</p>"),
    task("Your turn: what should each one try?", "<p>On the sorting board, click, or tap, a card, then tap the box where it belongs.</p>",
         {"lab": "match",
          "boxes": [{"id": "free", "label": "A free fix"}, {"id": "ram", "label": "More memory"}, {"id": "ssd", "label": "An SSD"}],
          "cards": [{"id": "boot", "label": "Old hard disk, always busy", "box": "ssd", "why": "A busy hard disk is slow. An SSD is much quicker."},
                    {"id": "full", "label": "Memory full, all apps needed", "box": "ram", "why": "The apps are needed, so more room would help."},
                    {"id": "tabs", "label": "40 old web tabs left open", "box": "free", "why": "Close the tabs you do not need."},
                    {"id": "start", "label": "Unwanted apps start by themselves", "box": "free", "why": "Switch them off under Startup."},
                    {"id": "files", "label": "Files open slowly from a hard disk", "box": "ssd", "why": "An SSD finds and opens files much faster."}]},
         [("put", {"card": c, "box": b}) for c, b in [("boot", "ssd"), ("full", "ram"), ("tabs", "free"), ("start", "free"), ("files", "ssd")]],
         [check("is", "Every card is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the busy hard disk card in An SSD.", "Put the memory full card in More memory.", "Put the web tabs card in A free fix.",
          "Put the apps starting card in A free fix.", "Put the slow files card in An SSD."],
         "Ask first: can this be fixed without buying anything?"),
    learn("Warranty, new PC or help?", "<p>A <strong>warranty</strong> is the maker's promise to mend faults for a set time. Read yours before "
          "you open anything, because the rules differ. Damage you cause while fitting a part is not usually covered.</p><!--term-->"
          "<p>A new PC may be the better choice if this one cannot run a supported Windows, cannot take new parts, or has several faults. "
          "For an upgrade, you can use a repair shop or ask an adult who has done it before.</p>",
          terms=[term("Warranty", "The maker's promise to mend faults for a set time.")]),
    quiz("Ivan's PC is slow. What is the best thing to do first?",
         ["Look for the slow part and try the free fixes", "Buy the largest memory sticks you can find", "Open the case and look for a broken part",
          "Order a new PC before the old one gets worse"],
         "Find out why before you spend money. A free fix may be enough."),
    learn("What you know now", "<p>You can look for the slow part, try the free fixes and judge whether an upgrade makes sense. You also know "
          "that a new PC or a repair shop can be the right answer.</p>",
          remember=["Find the slow part before buying.", "Try free fixes first.", "Memory and an SSD often help an old PC most.",
                    "Check the warranty before opening anything."]),
)

# ---------------------------------------------------------------- 2. Find parts that fit
MEMF = "Documents/Ivan memory.txt"
IVAN_MANUAL = table(["Part", "What this PC takes"], ["Memory", "DDR4 DIMM, 2 slots, 32 GB at most"], ["Spare drive space", "One bay for a 2.5-inch SATA drive"])
MEMF_TEXT = "Ivan's memory\nDIMM, 8 GB now, 1 of 2 slots used\n"

fit = lesson("find-parts-that-fit", "Find Parts That Fit", "Check memory and drive types so that a new part fits your PC.",
    learn("A part must match", "<p>A part that is good in one PC may be useless in another. Before buying, find the exact <strong>model</strong> "
          "of the PC, as you did in Section 1. Then read its manual, or the maker's support page on the web.</p>"
          "<p>Look for three things about memory: which type it takes, how many <strong>slots</strong> (places for a part) it has, and the "
          "most memory it can use.</p>"),
    learn("Long and short memory", "<p>Desktop PCs usually take long memory sticks called <strong>DIMMs</strong>. Laptops usually take shorter "
          "ones called <strong>SO-DIMMs</strong>. One will not fit where the other belongs.</p><!--term-->"
          "<p>Some laptops have memory that is <strong>soldered</strong>, which means fixed to the board for good. It cannot be taken out, and "
          "some of these laptops have no free slot at all. Not every PC can have more memory.</p><!--term-->",
          terms=[term("DIMM and SO-DIMM", "Long memory for desktops, and short memory for laptops."),
                 term("Soldered", "Fixed to the board with metal, so it cannot be unplugged.")],
          image=pic("memory-shapes.svg", "A long desktop memory stick beside a much shorter laptop memory stick.")),
    learn("The DDR number", "<p>Memory also has a family name, such as <strong>DDR3</strong>, <strong>DDR4</strong> or <strong>DDR5</strong>. "
          "These do not mix. Each has its <strong>notch</strong>, the small gap in its gold edge, in a different place.</p><!--term-->"
          "<p>The slot has a matching bump, so the wrong kind will not go in. Never force it. Buy the family that your PC's manual names.</p>",
          terms=[term("Notch", "The small gap in a part's edge that stops it going in the wrong way.")],
          image=pic("memory-notches.svg", "DDR3, DDR4 and DDR5 memory with the notch in a different place on each.")),
    task("Your turn: what memory has Ivan got?", "<p>On Ivan's practice PC, click, or tap, Start and open <strong>Task Manager</strong>. Choose "
         "<strong>Performance</strong>, then <strong>Memory</strong>. In Notepad, write the <strong>Form factor</strong>, how much memory there is "
         "and how many slots are used. Save it in <strong>Documents</strong> as <strong>Ivan memory</strong>.</p>",
         {"specs": "ivan", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": MEMF_TEXT}), ("note_save_as", {"path": MEMF})],
         [check("file", "Your note names the form factor", "Find Form factor on the Memory page, type the word and save as Ivan memory.", path=MEMF, has="DIMM"),
          check("file", "Your note says how much memory there is", "Add the amount of memory in GB and save again.", path=MEMF, has="8")],
         ["Open Task Manager.", "Choose Performance, then Memory.", "In Notepad, write DIMM, 8 GB and 1 of 2 slots.", "Save it in Documents as Ivan memory."],
         "This page does not say DDR4 or DDR5. You would check the manual for that."),
    learn("Three drive shapes", "<p>A <strong>2.5-inch SATA</strong> drive is a flat box. <strong>M.2</strong> drives are small thin boards that "
          "fit a slot. SATA and NVMe are two ways for a drive to talk to the PC, and NVMe is much faster.</p><!--term-->"
          "<p>M.2 is a shape, not a speed. An M.2 drive may be SATA or NVMe. Some M.2 slots take only one kind, and the drive's length must "
          "fit too, for example a size called 2280. The manual tells you what the slot takes.</p>",
          terms=[term("M.2", "A small, thin shape of drive that fits a slot on the motherboard.")],
          image=pic("sata-and-m2-drives.svg", "A flat 2.5-inch drive and two thin M.2 drives, one SATA and one NVMe.")),
    learn("Where to check", "<p>Here is the kind of line you might find in a manual. This one is made up for Ivan's desktop.</p>"
          + IVAN_MANUAL
          + "<p>Some memory makers offer a free look-up or scanning tool on their websites. It lists parts for your model. Treat it as a helper, "
          "and check the answer against the manual.</p>"),
    task("Your turn: will it fit Ivan's PC?", "<p>Here are the lines from the manual of Ivan's desktop. Click, or tap, a card, then tap a box.</p>" + IVAN_MANUAL,
         {"lab": "match",
          "boxes": [{"id": "yes", "label": "Fits"}, {"id": "no", "label": "Does not fit"}],
          "cards": [{"id": "d4", "label": "8 GB DDR4 DIMM", "box": "yes", "why": "Right family, right length and well under the limit."},
                    {"id": "so", "label": "8 GB DDR4 SO-DIMM", "box": "no", "why": "SO-DIMM is the short laptop size."},
                    {"id": "d5", "label": "16 GB DDR5 DIMM", "box": "no", "why": "The PC takes DDR4. The notch will not match."},
                    {"id": "sata", "label": "2.5-inch SATA SSD", "box": "yes", "why": "There is one spare bay for this shape."},
                    {"id": "d3", "label": "8 GB DDR3 DIMM", "box": "no", "why": "DDR3 and DDR4 do not mix."}]},
         [("put", {"card": c, "box": b}) for c, b in [("d4", "yes"), ("so", "no"), ("d5", "no"), ("sata", "yes"), ("d3", "no")]],
         [check("is", "Every part is in the right box", "Read the manual table again, then place the cards that are left.", what="done", is_=True)],
         ["Put the DDR4 DIMM in Fits.", "Put the SO-DIMM in Does not fit.", "Put the DDR5 card in Does not fit.", "Put the 2.5-inch SATA SSD in Fits.",
          "Put the DDR3 card in Does not fit."],
         "Check the family and the length on every memory card."),
    fill("Complete the shopping rules.",
         ["Laptops usually take the short [[SO-DIMM]] memory.", "The [[notch]] is in a different place on DDR4 and DDR5.", "Read the PC's [[manual]] before you buy."],
         ["monitor", "advert", "Recycle Bin"],
         "Length, family and the manual: check all three."),
    quiz("Ivan's PC takes DDR4. A friend offers Ivan some DDR5 memory. What should Ivan do?",
         ["Say no, because DDR5 will not work in that PC", "Push it in firmly until the clips close tightly", "Fit it beside the old memory to make more room",
          "Cut a new notch in it so that it matches the slot"],
         "The families do not mix. Forcing it could damage the memory and the PC."),
    learn("What you know now", "<p>You can find out what a PC accepts before anyone spends money: the memory's length and family, the free space "
          "and the drive shape.</p>",
          remember=["Check the manual for your exact model.", "DIMM is for desktops, SO-DIMM for laptops.", "DDR generations do not mix.",
                    "Some laptops cannot be upgraded."]),
)

# ---------------------------------------------------------------- 3. Power and static
power = lesson("power-and-static-first", "Power and Static First", "Make a PC safe before anyone touches the parts inside.",
    learn("Who should do this?", "<p>Nobody has to open a PC. If you are young, do it only with an adult. If you are unsure, if the PC is "
          "sealed or still under warranty, a repair shop is a good choice.</p>"
          "<p>If you do go ahead, clear a dry, firm table. Keep drinks away. Have a small pot ready for screws, and take a photo of the cables "
          "before you move anything.</p>"),
    learn("Back up and find your key", warn("Back up your files and find your recovery key before you change any hardware.")
          + "<p>Many PCs lock the drive with <strong>encryption</strong>, which scrambles the files so that strangers cannot read them. After a "
          "hardware change, Windows may ask for a 48-digit <strong>recovery key</strong>. It may be in your Microsoft account (sign in at aka.ms/myrecoverykey), on a printout or "
          "on a USB stick. If it is lost, your files can be lost with it.</p><!--term-->",
          terms=[term("Recovery key", "A long number that unlocks an encrypted drive if Windows asks for it.")]),
    learn("Power off properly", warn("Never open a PC that is plugged in. Sleep is not off.")
          + steps("Save your work and close your apps.", "Choose Start, Power, <strong>Shut down</strong>.", "Wait for lights and fans to stop.",
                  "Unplug the power cable, then the other cables.", "Hold the power button for about 15 seconds.")
          + "<p>A PC that is shut down but plugged in can still have power in some parts. Holding the button uses up what is left.</p>",
          image=pic("power-off-order.svg", "Four safety steps: shut down, unplug, hold the power button, then touch bare metal.")),
    learn("Static", "<p>Your body can collect <strong>static</strong> electricity. A spark too small to feel can harm a part. With the PC "
          "<strong>unplugged</strong> and open, touch the bare, unpainted metal of its case. Touch it again from time to time.</p><!--term-->"
          "<p>Work off carpet and avoid fleece clothes. Hold parts by their edges, not by the chips or gold contacts. Some people also wear an "
          "anti-static wrist strap, clipped to bare metal on the case.</p>",
          terms=[term("Static", "A charge that builds up on you and can harm computer parts.")]),
    learn("The power supply stays shut", warn("NEVER open the power supply, or any box with a hazard label. It can hold dangerous electricity, even "
          "when unplugged.")
          + "<p>The <strong>power supply</strong> is the metal box that the power cable plugs into. It turns mains electricity into the kind the "
          "parts use. There is nothing inside it for you to mend. If it smells of burning or has stopped working, get expert help.</p><!--term-->",
          terms=[term("Power supply", "The metal box that turns mains electricity into power for the PC's parts.")],
          image=pic("power-supply-never.svg", "An open PC with a warning on the power supply box: never open it.")),
    task("Your turn: make Tess's PC safe", "<p>Tess wants to look inside. The activity shows a practice desktop PC. Click, or tap, the buttons "
         "under <strong>Before you touch anything inside</strong> in the right order. A wrong order is refused and tells you why. " + ADULT + "</p>",
         lab(goal="safe"), BACK + SAFE,
         [check("is", "Tess's files were backed up first", "Back up while the PC is still on and working.", what="backup", is_=True),
          check("is", "The PC is open, unplugged and safe to work on", "Keep going until the cover is off and you have touched bare metal.",
                what="done", is_=True)],
         BACK_WORDS + SAFE_WORDS,
         "Protect the files first. The cover only comes off when no power is left."),
    learn("Laptops and batteries", warn("A swollen battery is a danger. Stop using the laptop and unplug the charger. Do not press it, pierce it "
          "or prise it out. Contact the maker or a repair shop.")
          + "<p>Signs include a bulging case, a raised touchpad or keyboard, a lid that will not close, or a laptop that rocks on a flat table.</p>"
          "<p>If a battery can be taken out, take it out after unplugging. Many laptops have a battery inside that stays connected after you unplug. Follow the maker's guide, which explains how to switch "
          "it off or disconnect it, or use a repair shop.</p>"),
    task("Your turn: carry on or stop?", "<p>Ivan describes some moments. Click, or tap, a card, then tap a box.</p>",
         {"lab": "match",
          "boxes": [{"id": "go", "label": "Safe to carry on"}, {"id": "stop", "label": "Stop"}],
          "cards": [{"id": "pot", "label": "Screws are in a small pot", "box": "go", "why": "Nothing gets lost or falls into the PC."},
                    {"id": "edge", "label": "Holding memory by its edges", "box": "go", "why": "This keeps your fingers off the chips and contacts."},
                    {"id": "sleep", "label": "PC asleep, about to open it", "box": "stop", "why": "Sleep is not off. Shut down and unplug first."},
                    {"id": "swell", "label": "Laptop touchpad is bulging up", "box": "stop", "why": "This can be a swollen battery. Get expert help."},
                    {"id": "psu", "label": "About to unscrew the power supply", "box": "stop", "why": "Never open a power supply."},
                    {"id": "drink", "label": "A full mug beside the open PC", "box": "stop", "why": "Move the drink well away first."}]},
         [("put", {"card": c, "box": b}) for c, b in [("pot", "go"), ("edge", "go"), ("sleep", "stop"), ("swell", "stop"), ("psu", "stop"), ("drink", "stop")]],
         [check("is", "Every moment is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put the screws card in Safe to carry on.", "Put the edges card in Safe to carry on.", "Put the asleep card in Stop.",
          "Put the bulging touchpad card in Stop.", "Put the power supply card in Stop.", "Put the mug card in Stop."],
         "If something could shock, spill or burst, stop."),
    quiz("The PC has been shut down. What must happen before the cover comes off?",
         ["Unplug it and hold the power button for a while", "Leave it plugged in so that the case is grounded", "Open the power supply to let the charge out",
          "Put it to sleep so that the parts stay cool"],
         "Unplugging cuts the power. Holding the button uses up what is left inside."),
    quiz("How can you get rid of static before picking up a part?",
         ["Touch bare metal on the case of the unplugged PC", "Rub your hands on a fleece jumper or a carpet", "Touch a gold contact on the new memory stick",
          "Plug the PC in again and hold the metal case"],
         "Bare metal on the unplugged case takes the charge away safely."),
    learn("What you know now", "<p>You know how to make a desktop PC safe, when to stop, and which box must stay shut.</p>",
          remember=["Back up and find the recovery key first.", "Shut down, unplug, hold the power button, then open.",
                    "Touch bare metal with the plug out.", "Never open a power supply. A swollen battery means stop."]),
)

# ---------------------------------------------------------------- 4. Add memory
INST = "Documents/Ivan after.txt"

memory = lesson("add-memory", "Add More Memory", "Fit a memory stick the right way and check that the PC sees it.",
    learn("Ready to fit", warn("Back up, find the recovery key, shut down, unplug, hold the power button for about 15 seconds, open, then touch bare "
          "metal. Do this with an adult.")
          + "<p>Ivan's desktop has 8 GB of memory in one slot, and one slot is free. The manual says it takes DDR4 DIMMs. A second 8 GB stick "
          "would make 16 GB.</p>"),
    learn("Line up, press, click", "<p>Open the small <strong>clips</strong> at the ends of the free slot. Hold the stick by its edges and line up "
          "its notch with the bump in the slot. Press straight down on both ends until the clips snap shut.</p><!--term-->"
          "<p>It can take a firm push. If the notch does not line up, stop. Turn the stick around or check that it is the right type. "
          "Never force it.</p>",
          terms=[term("Clips", "Small catches at the ends of a memory slot that hold the stick in.")],
          image=pic("memory-click.svg", "Pressing a memory stick into its slot: line up the notch and press both ends until it clicks.")),
    task("Your turn: give Ivan 16 GB", "<p>On the practice PC, click, or tap, the safety buttons in order. Then choose a part on the table and "
         "choose its place in the PC. Not every part fits, and one may be the wrong way round. Press the new memory down, close up and start. " + ADULT + "</p>",
         lab(["ddr5-16", "laptop-8", "ddr4-8"], turned=["ddr4-8"], want={"memory": 16}),
         BACK + SAFE + [("turn", {"part": "ddr4-8"}), ("fit", {"part": "ddr4-8", "to": "b"}), ("push", {"slot": "b"})] + END,
         [safely(), check("is", "The PC starts and sees 16 GB", "Fit the matching stick in the empty slot, press it until it clicks, then start the PC.",
                          what="memory", is_=16)],
         BACK_WORDS + SAFE_WORDS + ["Choose the 8 GB memory, DDR4.", "Press Turn the memory around.", "Choose memory slot 2.",
                                    "Press down until it clicks."] + END_WORDS,
         "Look for DDR4, and the longer stick."),
    learn("Pairs", "<p>Many PCs work faster with two matching sticks, one in each of the right slots. This is called <strong>dual channel</strong>: "
          "the processor has two paths to the memory instead of one.</p><!--term-->"
          "<p>On a board with four slots, a pair often goes in the second and fourth, but sometimes the first and third. Do not guess. "
          "The manual shows which slots to fill.</p>",
          terms=[term("Dual channel", "Two memory sticks working together, with two paths to the processor.")]),
    learn("Laptops are different", "<p>If a laptop can take more memory, the short SO-DIMM goes in at a slant. Then you press it flat until the "
          "side latches click. To take one out, you ease the latches apart and it tips up.</p>"
          "<p>Follow the maker's guide for that exact model, including what it says about the battery. A repair shop can do it if the case is "
          "hard to open.</p>"),
    task("Your turn: swap a small stick", "<p>The seed club has a desktop with two 8 GB sticks, so both slots are full. Its manual allows two "
         "different sizes. Files are already backed up. Click, or tap, the safety buttons. Take out the memory in slot 1, "
         "put the 16 GB stick there, and start the PC with 24 GB.</p>",
         lab(["ddr4-16"], slots={"a": "ddr4-8", "b": "ddr4-8"}, want={"memory": 24}, backup=True),
         SAFE + [("remove", {"from": "a"}), ("fit", {"part": "ddr4-16", "to": "a"}), ("push", {"slot": "a"})] + END,
         [safely(), check("is", "The PC starts and sees 24 GB", "Keep the stick in slot 2. Swap slot 1 for the 16 GB stick and press it in.",
                          what="memory", is_=24)],
         SAFE_WORDS + ["Choose memory slot 1.", "Press Take it out.", "Choose the 16 GB memory on the table.", "Choose memory slot 1.",
                       "Press down until it clicks."] + END_WORDS,
         "A full slot must be emptied before a new stick goes in."),
    learn("The first start", "<p>When the memory has changed, a PC may show a message about it and ask you to press a key. Read it and follow it.</p>"
          "<p>With new DDR5 memory, the screen can stay dark for a while because the PC is testing how to use it. This is called "
          "<strong>memory training</strong>. Leave the power on and wait. It often takes a few minutes, and can sometimes take up to about "
          "15.</p><!--term-->",
          terms=[term("Memory training", "The PC testing new memory at start-up, to find settings that work.")]),
    task("Your turn: did it work?", "<p>Ivan's PC has been upgraded and started. Click, or tap, Start, open <strong>Settings</strong>, then "
         "<strong>System</strong>, then <strong>About</strong>. Find <strong>Installed RAM</strong>. In Notepad, write the amount and save it in "
         "<strong>Documents</strong> as <strong>Ivan after</strong>.</p>",
         {"specs": "ivan-new", "open": ["notepad"]},
         [("open", {"app": "settings", "page": "system/about"}), ("note_type", {"text": "Installed RAM: 16 GB\n"}), ("note_save_as", {"path": INST})],
         [check("file", "Your note shows the new amount of memory", "Read Installed RAM on the About page, write the number and save as Ivan after.",
                path=INST, has="16")],
         ["Open Settings.", "Choose System, then About.", "Read Installed RAM.", "Write it in Notepad.", "Save it in Documents as Ivan after."],
         "About shows what the PC can really see."),
    quiz("A memory stick will not go into the slot. The notch does not line up. What should you do?",
         ["Stop, and check which way round and which type", "Press much harder on one end until it goes in", "Trim the edge of the stick so that it fits",
          "Close the clips by hand to pull the stick down"],
         "A notch that does not line up means the wrong way round or the wrong type."),
    learn("What you know now", "<p>You have fitted memory on a practice PC, swapped a stick and checked the result in Settings.</p>",
          remember=["Safe first, then open.", "Line up the notch and press both ends until the clips close.", "Follow the manual for which slots to use.",
                    "Check the total in Settings, System, About."]),
)

# ---------------------------------------------------------------- 5. Change the drive
NOTE5 = "Documents/Drive check.txt"

drive = lesson("change-the-drive", "Change to an SSD", "Plan the move to an SSD, fit it and keep your old files safe.",
    learn("Back up, then choose a way", warn("Copy important files to another drive or online before you start. Find the recovery key too.")
          + "<p>There are two ways to move to an SSD.</p>"
          + table(["Way", "What happens"],
                  ["Clone", "Software copies the whole old drive, Windows included, to the SSD."],
                  ["Clean install", "Windows is put fresh on the SSD. You add your apps and files again."])
          + "<p>Some SSD makers give cloning software free. A clean install uses a USB stick made with Microsoft's tool.</p><!--term-->",
          terms=[term("Clone", "To make an exact copy of a whole drive on another drive.")]),
    learn("Add or replace?", "<p>In many desktops there is room for a second drive. You can <strong>add</strong> the SSD and keep the old hard "
          "disk inside. Many laptops have room for only one, so the SSD <strong>replaces</strong> it. It may be copied first, with the SSD "
          "joined by a USB adapter.</p>"
          "<p>Either way, leave the old drive unchanged until the new one has worked well for a while. It is your way back if something goes "
          "wrong. A clone is not a backup.</p>"),
    learn("A 2.5-inch SSD", "<p>In a desktop, this flat drive is fixed in a <strong>bay</strong>, a space made to hold a drive. It needs two "
          "cables. The thin <strong>data cable</strong> goes to the motherboard. The wider <strong>power cable</strong> comes from the power "
          "supply. The supply itself stays closed.</p><!--term-->"
          "<p>In many laptops, the drive plugs straight into a socket or bracket, with no loose cables.</p>",
          terms=[term("Bay", "A space inside the case made to hold a drive.")]),
    task("Your turn: move Ivan to an SSD", "<p>Ivan's manual shows one spare bay. On the practice PC, click, or tap, the safety buttons. Put "
         "the 2.5-inch SSD in the empty bay, connect both cables, close up and start. Then copy the old drive to the new one. " + ADULT + "</p>",
         lab(["ssd25"], want={"drive": "ssd25", "copied": True}),
         BACK + SAFE + [("fit", {"part": "ssd25", "to": "bay2"}), ("cable", {"which": "data"}), ("cable", {"which": "power"})] + END + [("copy", {})],
         [safely(), check("is", "The PC sees the new SSD", "Fit it in bay 2 and connect both the data and the power cable.", what="seen", has="ssd25"),
          check("is", "The old drive has been copied to the SSD", "Start the PC, then press Copy old drive to new.", what="copied", is_=True)],
         BACK_WORDS + SAFE_WORDS + ["Choose the 2.5-inch SSD, then drive bay 2.", "Press Connect data cable.", "Press Connect power cable."]
         + END_WORDS + ["Press Copy old drive to new."],
         "A SATA drive in a desktop needs two cables."),
    learn("An M.2 SSD", "<p>An M.2 drive plugs straight into the motherboard, with no cables. Line up the notch and slide it in at a slant, without "
          "force. It will stick up a little. Press it flat and fix it with its tiny screw. Do not overtighten.</p>"
          "<p>Some boards have a <strong>heatsink</strong>, a metal cover that carries heat away. If yours does, remove it first, then put it back. "
          "If it has a soft pad with a plastic film, peel the film off.</p><!--term-->",
          terms=[term("Heatsink", "A piece of metal that carries heat away from a part.")],
          image=pic("m2-screw.svg", "Fitting an M.2 drive: slide it in at a slant, press it flat and fit the small screw.")),
    task("Your turn: a tiny drive", "<p>The garden office PC has an empty M.2 slot that takes this drive. Tess has already backed up its files. "
         "Click, or tap, the safety buttons, fit the M.2 SSD and screw it down. Then close up and start the PC.</p>",
         lab(["m2"], want={"drive": "m2"}, backup=True),
         SAFE + [("fit", {"part": "m2", "to": "m2"}), ("screw", {})] + END,
         [safely(), check("is", "The PC sees the M.2 SSD", "Put the drive in the M.2 slot, press it flat with its screw and start the PC.",
                          what="seen", has="m2")],
         SAFE_WORDS + ["Choose the M.2 SSD, then the M.2 slot.", "Press flat and fit screw."] + END_WORDS,
         "The cover will not go on while the drive sticks up."),
    learn("Is it seen?", "<p>Start the PC and look in Task Manager, under Performance, for the new disk. After cloning, you may need to tell the "
          "PC to start from the SSD. This is set in the <strong>BIOS</strong> or <strong>UEFI</strong>, the set-up screens that run before "
          "Windows. Follow the maker's guide, or ask for help.</p><!--term-->"
          "<p>A brand new, empty drive does not show in File Explorer until it has been set up in <strong>Disk Management</strong>, a Windows "
          "tool.</p>",
          terms=[term("BIOS or UEFI", "Set-up screens built into the PC that run before Windows starts.")]),
    task("Your turn: two drives to tell apart", "<p>Ivan's upgraded PC has two drives. Click, or tap, Start and open <strong>Task Manager</strong>. "
         "Under <strong>Performance</strong>, open <strong>Disk 0</strong> and then <strong>Disk 1</strong>. In Notepad, write which type each "
         "one is. Save it in <strong>Documents</strong> as <strong>Drive check</strong>.</p>",
         {"specs": "ivan-new", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": "Disk 0 is an SSD\nDisk 1 is an HDD\n"}), ("note_save_as", {"path": NOTE5})],
         [check("file", "Your note names the new drive's type", "Read Type on the Disk 0 page, write it down and save as Drive check.", path=NOTE5, has="SSD"),
          check("file", "Your note names the old drive's type", "Read Type on the Disk 1 page too, add it and save again.", path=NOTE5, has="HDD")],
         ["Open Task Manager.", "Choose Performance, then Disk 0.", "Choose Disk 1.", "In Notepad, write SSD for Disk 0 and HDD for Disk 1.",
          "Save it in Documents as Drive check."],
         "Each disk page has a line called Type."),
    learn("What about the old drive?", warn("Formatting or setting up a drive can erase it. Only do this to a new, empty drive, and check its size first.")
          + "<p>Keep the old drive until you are sure. Before you give it or the PC away, wipe it. Deleting files is not wiping, and neither is "
          "a quick format.</p>"
          "<p>For a whole PC, use <strong>Reset this PC</strong>, <strong>Remove everything</strong>, with <strong>Clean data</strong> on. A "
          "loose drive needs a maker's wiping tool or a shop.</p>"),
    quiz("Ivan's new SSD works. When is it wise to wipe the old hard disk?",
         ["After the SSD has worked well and files are checked", "Before the copy is made, to give Ivan more space", "As soon as the new SSD appears in Task Manager",
          "While the old drive is still being copied across"],
         "The old drive is the way back. Keep it until you are sure the new one is right."),
    learn("What you know now", "<p>You can plan the move to an SSD, fit both common shapes on a practice PC and check that they are seen.</p>",
          remember=["Back up first.", "Clone the drive, or do a clean install.", "A 2.5-inch drive in a desktop needs data and power cables.",
                    "Keep the old drive until you are sure."]),
)

# ---------------------------------------------------------------- 6. Something went wrong
trouble = lesson("upgrade-trouble", "Something Went Wrong?", "Put right a dark screen, missing memory or a drive that is not seen.",
    learn("Stay calm and work in order", warn("For smoke, a burning smell, sparks or a swollen battery, stop. Switch off at the wall only if it is safe, "
          "and get an adult.")
          + "<p>Most upgrade problems have a small cause, such as a part that is not fully in. Change one thing at a time, so you know what "
          "helped. Every time you open the PC, make it safe again in the same order.</p>"),
    learn("Dark screen after new memory", "<p>The fans turn but there is no picture. With new DDR5, wait first, because the PC may be in memory "
          "training. If it is still dark, the stick is often not pushed all the way in.</p>"
          "<p>Make the PC safe, then press the stick down until both clips close. Still dark? Check the type and the slot in the manual, and "
          "try one stick at a time.</p>"),
    task("Your turn: fans but no picture", "<p>Ivan fitted a second stick of DDR4, and now the screen stays dark. On the practice PC, click, or "
         "tap, Shut down. With no picture, this means holding the button until it goes off. Make the PC safe, choose memory slot 2 and press "
         "it in. Then close up and start.</p>",
         lab(slots={"a": "ddr4-8", "b": "ddr4-8"}, fault="loose-b", want={"memory": 16}),
         SAFE + [("push", {"slot": "b"})] + END,
         [safely(), check("is", "The screen is back and 16 GB is seen", "Choose memory slot 2, press down until it clicks, then close and start.",
                          what="memory", is_=16)],
         SAFE_WORDS + ["Choose memory slot 2.", "Press down until it clicks."] + END_WORDS,
         "Look for a clip that is still open."),
    task("Your turn: go back to the old part", "<p>A new stick still gave no picture after Ivan checked it and tried again. Ivan has taken it out "
         "to return it, so both slots are empty. The files are backed up. Click, or tap, the safety buttons, then put the old 8 GB stick back "
         "in slot 1 and start the PC.</p>",
         lab(["ddr4-8"], slots={"a": None, "b": None}, want={"memory": 8}, backup=True),
         SAFE + [("fit", {"part": "ddr4-8", "to": "a"}), ("push", {"slot": "a"})] + END,
         [safely(), check("is", "The PC works again with its old memory", "Fit the 8 GB stick in slot 1, press it in, close up and start.",
                          what="memory", is_=8)],
         SAFE_WORDS + ["Choose the 8 GB memory, then memory slot 1.", "Press down until it clicks."] + END_WORDS,
         "A PC needs at least one stick to start."),
    learn("Less memory than you fitted", "<p>Check the total in Settings, System, About. If a whole stick is missing, check that both are fully in "
          "the right slots. The PC or your Windows edition may also have a limit.</p>"
          "<p>A small gap is normal. <strong>Usable</strong> memory can be a little lower than fitted, because built-in graphics keeps some for "
          "drawing the screen.</p><!--term-->",
          terms=[term("Usable memory", "The memory left for Windows and apps after some is set aside.")]),
    learn("A new drive is missing", "<p>Make the PC safe. For a 2.5-inch drive, check both cables at both ends. For M.2, check that the drive is "
          "fully in and screwed down.</p>"
          "<p>If the cables are right, remember that a new empty drive must be set up in <strong>Disk Management</strong> before it shows in "
          "File Explorer. Only set up the new, empty one. The BIOS or UEFI screens may also show whether the port is switched on.</p>"),
    task("Your turn: where is the SSD?", "<p>The club PC starts, but its new 2.5-inch SSD is not seen. The files are backed up. Click, or tap, "
         "the safety buttons, choose drive bay 2 and find the cable that is off. Then close up and start.</p>",
         lab(drives={"bay1": "hdd", "bay2": "ssd25", "m2": None}, fault="data", want={"drive": "ssd25"}, backup=True),
         SAFE + [("cable", {"which": "data"})] + END,
         [safely(), check("is", "The PC sees the SSD", "Choose drive bay 2, connect the missing cable, then close up and start.", what="seen", has="ssd25")],
         SAFE_WORDS + ["Choose drive bay 2.", "Press Connect data cable."] + END_WORDS,
         "A drive needs both of its cables."),
    learn("Nothing happens at all", "<p>No lights and no fans usually points to power. With the cover on, check the plug, the wall switch and the "
          "switch on the back of the power supply, if it has one. For a dark screen, check the monitor's power and its cable.</p>"
          "<p>On a laptop that will not start after its cover is refitted, unplug the charger and plug it in again. If nothing helps, put the "
          "old part back or ask a repair shop.</p>"),
    quiz("About shows a little less usable memory than you fitted. The PC has built-in graphics. What does this mean?",
         ["It is normal, as graphics keeps some memory", "A stick is broken and must be thrown away", "Windows has deleted part of the new memory",
          "The power supply must be opened and checked"],
         "Built-in graphics shares the memory, so a small gap is expected."),
    learn("What you know now", "<p>You can deal with a dark screen, missing memory and a drive that hides, and you know when to stop.</p>",
          remember=["Make the PC safe each time you open it.", "A dark screen often means memory is not fully in.", "Check cables, screws and switches.",
                    "Go back to the old part if the fault stays."]),
)

# ---------------------------------------------------------------- 7. Quiz and project
final = lesson("computer-2-section-2-quiz-and-project", "Section 2 Quiz and Project", "Test what you know, then upgrade Ivan's PC safely.",
    quiz("Which sign suggests that more memory could help a PC?",
         ["Memory stays nearly full with the usual apps open", "The clock on the taskbar shows the wrong time", "The keyboard has crumbs between some keys",
          "The monitor looks too bright in the morning"],
         "Task Manager shows when memory is the bottleneck."),
    quiz("Which memory is usually made for a desktop PC?",
         ["The longer kind, which is called DIMM", "The shorter kind, which is called SO-DIMM", "The soldered kind, fixed to a laptop board",
          "Any kind, because every slot is the same"],
         "Desktops usually take DIMMs. Laptops usually take SO-DIMMs."),
    quiz("What is true about an M.2 drive?",
         ["It may be SATA or NVMe, so check the manual", "It is always NVMe, so it fits every M.2 slot", "It needs a data cable and a power cable",
          "It is a flat box that sits in a large drive bay"],
         "M.2 describes the shape. The slot must accept that kind and length."),
    quiz("Which is the safe order before opening a desktop PC?",
         ["Shut down, unplug, then hold the power button", "Unplug, shut down, then put the PC to sleep", "Sleep, open the case, then unplug the cable",
          "Hold the power button, then leave it plugged in"],
         "Shut down properly, cut the power, then use up what is left."),
    quiz("Which part of a desktop PC must you never open?",
         ["The metal box called the power supply", "The outer side cover of the computer case", "The two clips at the ends of a memory slot",
          "The empty bay that can hold a second drive"],
         "A power supply can hold dangerous electricity, even when unplugged."),
    quiz("A laptop's keyboard is bulging and the lid will not close. What is the right step?",
         ["Stop using it, unplug it and get expert help", "Press the case flat until the lid closes again", "Keep charging it until the bulge goes down",
          "Open it at once and pull out the battery"],
         "These can be signs of a swollen battery, which needs care."),
    task("Project: Ivan's full upgrade", "<p>Ivan's desktop takes DDR4 DIMMs and has one free memory slot and one spare drive bay. Plan first, "
         "then work on the practice PC. Click, or tap, your way through the safety steps. Add memory to make 16 GB, add the SSD, close up, start "
         "and copy the old drive. Not every part on the table fits. " + ADULT + "</p>",
         lab(["ssd25", "laptop-8", "ddr5-16", "ddr4-8"], turned=["ddr4-8"], want={"memory": 16, "drive": "ssd25", "copied": True}),
         BACK + SAFE + [("turn", {"part": "ddr4-8"}), ("fit", {"part": "ddr4-8", "to": "b"}), ("push", {"slot": "b"}), ("fit", {"part": "ssd25", "to": "bay2"}),
                        ("cable", {"which": "data"}), ("cable", {"which": "power"})] + END + [("copy", {})],
         [safely(), check("is", "Ivan's files were backed up", "Back up while the old PC still works.", what="backup", is_=True),
          check("is", "The PC sees 16 GB of memory", "Fit the DDR4 desktop stick in slot 2 and press it until it clicks.", what="memory", is_=16),
          check("is", "The PC sees the new SSD", "Fit it in bay 2 with both cables.", what="seen", has="ssd25"),
          check("is", "The old drive has been copied", "After starting, press Copy old drive to new.", what="copied", is_=True)],
         BACK_WORDS + SAFE_WORDS + ["Choose the 8 GB memory, DDR4, then press Turn the memory around.", "Put it in memory slot 2.", "Press down until it clicks.",
                                    "Put the 2.5-inch SSD in drive bay 2.", "Connect the data cable and the power cable."] + END_WORDS
         + ["Press Copy old drive to new."],
         "Files first, safety second, parts third.", project=True),
    learn("What you know now", "<p>You can judge whether an upgrade is worth it, pick parts that fit, work safely, add memory and an SSD, and track "
          "down common faults. On a real PC, take your time and ask for help when you need it.</p>",
          remember=["Find the problem before buying.", "Match the part to the exact model.", "Back up, then make the PC safe.",
                    "A repair shop is always a good choice."]),
)

L = [worth, fit, power, memory, drive, trouble, final]

if __name__ == "__main__":
    write(2, L)
