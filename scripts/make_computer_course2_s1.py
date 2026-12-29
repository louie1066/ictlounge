"""Computer Essentials (Intermediate), Section 1: Know Your PC. See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section: file name in images/computer-course-2/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-1" is the brief for the 480x340 section picture.
PICTURES = {
    "what-specs-are.svg": "A desktop PC on the left and a simple list card on the right with four rows, each with a small symbol: "
        "'Processor' (square chip), 'Memory' (long module), 'Storage' (flat drive), 'Windows' (four-pane window, plain, not a logo). "
        "Above the card the words 'My PC specs'.",
    "processor-cores.svg": "A large square chip seen from above, with four equal smaller squares inside it, each labelled 'Core'. Under the chip "
        "the words 'One chip, 4 cores'.",
    "desk-and-cupboard.svg": "Two scenes side by side. Left: a person with red hair and a blue top working at a desk with open papers, labelled "
        "'Memory'. Right: a tall cupboard with shelves of closed folders, labelled 'Storage'.",
    "hdd-and-ssd.svg": "Two drives side by side, seen open. Left, labelled 'Hard disk': a round shiny disc and a thin moving arm. Right, labelled "
        "'SSD': a flat circuit board with a few square chips. Under the right one the words 'No moving parts'.",
    "drive-shapes.svg": "Two drive shapes at the same scale: a flat rectangular box labelled '2.5-inch' and a thin narrow stick-shaped board "
        "with a gold edge labelled 'M.2'. A ruler runs along the bottom without numbers.",
    "minimum-and-recommended.svg": "Two steps like a podium. The lower step is labelled 'Minimum' with a slow tortoise on it. The higher step is "
        "labelled 'Recommended' with a person walking briskly on it.",
    "reading-an-advert.svg": "A made-up shop advert card with a drawing of a desktop PC and five short rows: 'Processor', 'Memory', 'SSD', "
        "'Windows', 'Used or new'. A magnifying glass lies over the corner of the card. No prices.",
    "section-1": "Section picture, 480x340: a garden shed desk with a desktop PC whose side panel shows a simple chip, a memory module and a "
        "drive as icons beside it, a notebook and pencil, and a plant pot. No words needed.",
}

SPECS_FILE = "Documents/PC specs.txt"
NOTE = "wins[app=notepad].data.text"


def note(label, fail, *has):
    return check("is", label, fail, what=NOTE, has=list(has))


def proc(name, app, cpu, mem):
    return {"name": name, "app": app, "cpu": cpu, "mem": mem, "stuck": False}


def match(boxes, cards):
    """A match activity from (id, label) boxes and (id, label, box, why) cards, and the acts that solve it."""
    win = {"lab": "match", "boxes": [{"id": i, "label": l} for i, l in boxes],
           "cards": [{"id": i, "label": l, "box": b, "why": w} for i, l, b, w in cards]}
    return win, [("put", {"card": c[0], "box": c[2]}) for c in cards]


DONE = [check("is", "Every card is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)]

# ---------- 1. Find your PC's specs ----------

specs_lesson = lesson("find-your-specs", "Find Your PC's Specs", "Find out what is inside a PC and write it down.",
    learn("What are specs?", "<p>Tess's garden PC is now a year old and feels slower. Before anyone can help, one question comes up: what is "
          "in it? The answer is its <strong>specs</strong>, short for specifications. They are a list of what is inside a PC, such as the "
          "processor, the memory, the storage and the Windows edition.</p><!--term-->",
          terms=[term("Specs", "Short for specifications: the list of what is inside a PC.")],
          image=pic("what-specs-are.svg", "A desktop PC beside a list of its specs: processor, memory, storage and Windows.")),
    learn("Why they matter", "<p>You need specs in three common moments.</p>"
          + bullets("<strong>Asking for help.</strong> A helper can give better advice when they know the PC.",
                    "<strong>Upgrading</strong>, which means adding or changing a part. A new part has to fit what is already there.",
                    "<strong>Buying or installing.</strong> Programs and new PCs are described by their specs.")
          + "<p>Ivan has an older PC and has asked you for help, so his specs will be useful too.</p>"),
    learn("The About page", "<p>On most PCs, open <strong>Start</strong>, then <strong>Settings</strong>, then <strong>System</strong>, then "
          "<strong>About</strong>. It shows the device name, the processor, the <strong>installed RAM</strong> (the memory fitted), the "
          "<strong>system type</strong> (such as 64-bit, the kind of Windows and processor) and the Windows edition and version.</p>"
          "<p>PCs can look a little different. Newer updates may add summary boxes at the top, and a work or school PC may show less.</p>"),
    task("Your turn: save Tess's specs", "<p>Use the practice PC, which has Tess's parts. Click, or tap, <strong>Start</strong>, then open "
         "<strong>Settings</strong>, <strong>System</strong> and <strong>About</strong>. Notepad is already open. Write the device name, "
         "the processor and the installed RAM in Notepad. Save the note in <strong>Documents</strong> with the name "
         "<strong>PC specs</strong>.</p>",
         {"specs": "tess", "open": ["notepad"]},
         [("open", {"app": "settings", "page": "system/about"}),
          ("note_type", {"text": "GARDEN-PC\nPractice Core 6400\n8 GB RAM\n"}), ("note_save_as", {"path": SPECS_FILE})],
         [check("file", "A note called PC specs is in Documents, with the device name", "Save the note as PC specs in Documents. "
                "Copy the device name exactly.", path=SPECS_FILE, has="GARDEN-PC"),
          check("file", "The note names the processor", "Add the processor's name and number from the About page, then save again.",
                path=SPECS_FILE, has="6400"),
          check("file", "The note gives the installed RAM", "Add the installed RAM from the About page, then save again.",
                path=SPECS_FILE, has="8")],
         ["Open Start, then Settings.", "Choose System, then About.", "Go to Notepad from the taskbar.",
          "Type the device name, processor and installed RAM.", "Choose File, then Save as.", "Name it PC specs in Documents and save."],
         "The taskbar at the bottom takes you between Settings and Notepad."),
    learn("Task Manager has more", "<p><strong>Task Manager</strong> has a <strong>Performance</strong> page with a part for each piece of "
          "hardware. <strong>CPU</strong> is the processor. <strong>Memory</strong> shows how much there is and how many slots are used. "
          "<strong>Disk</strong> shows the drive and whether it is an SSD or a hard disk (two kinds of drive, explained later). Disk 0 means the first drive. <strong>GPU</strong> is the graphics.</p>"
          "<p>Open it by searching for Task Manager in Start. With a keyboard, <strong>Ctrl+Shift+Esc</strong> works too.</p><!--term-->",
          terms=[term("Task Manager", "A Windows app that shows what is running and how busy the parts of the PC are.")]),
    task("Your turn: look inside Ivan's PC", "<p>This practice PC is Ivan's older one. Click, or tap, <strong>Start</strong>, search for "
         "<strong>Task Manager</strong> and open <strong>Performance</strong>. In the Notepad window, write the <strong>processor name</strong> "
         "from CPU, and the <strong>type</strong> of drive from Disk 0.</p>",
         {"specs": "ivan", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": "Practice Core 4200\nDisk 0: HDD\n"})],
         [note("The note names Ivan's processor", "In Performance, choose CPU and copy the name, with its number.", "4200"),
          note("The note gives the type of drive", "In Performance, choose Disk 0 and look for Type. Write the letters shown.", "HDD")],
         ["Open Start and search for Task Manager.", "Open Performance.", "Choose CPU and read the name.", "Choose Disk 0 and read the type.",
          "Go to Notepad from the taskbar and type both."],
         "The buttons at the top of Performance switch between the parts."),
    learn("Keep a record", "<p>Keep your PC's specs somewhere you can reach even if the PC will not start, such as on paper or on your phone. "
          "Note the model, processor, memory, drive type and size, graphics and Windows edition.</p>"
          "<p>On a laptop, the model is often on a label underneath. Do not post serial numbers or ID numbers where strangers can see them.</p>"),
    quiz("Tess wants to check how much memory her PC has fitted. Where can she look?",
         ["The About page under System in Settings", "The list of files in her Downloads folder",
          "The wallpaper choices in Personalisation", "The history of pages in her web browser"],
         "The About page lists the installed RAM. Task Manager's Memory part shows it too."),
    fill("Complete the note that Tess pinned by her desk.",
         ["The list of what is inside a PC is called its [[specs]].", "Settings shows them under System, then [[About]].",
          "Task Manager shows live details on its [[Performance]] page."],
         ["Backup", "Display", "Games"],
         "About gives the summary. Performance gives more detail about each part."),
    learn("What you know now", "<p>You can find the specs of a PC in two places and keep a record of them. Next you will find out what each main "
          "part does and why it matters, starting with the processor, the part that does the work.</p>",
          remember=["Specs are the list of what is inside a PC.", "Look in Settings, System, About, and in Task Manager, Performance.",
                    "Keep a copy that you can read when the PC is off."]),
)

# ---------- 2. The processor ----------

claims_win, claims_do = match(
    [("fair", "Fair to say"), ("not", "Not fair to say")],
    [("speed", "GHz is only one clue to speed", "fair", "Cores, age and design matter too."),
     ("ghz", "More GHz always means faster", "not", "A newer chip with lower GHz can beat an older one."),
     ("cores", "Some programs gain from more cores", "fair", "Others mostly lean on one fast core."),
     ("double", "8 cores is always twice as fast as 4", "not", "Many programs cannot share their work that well."),
     ("test", "Speed tests help compare chips", "fair", "These tests are called benchmarks."),
     ("name", "A bigger model number always wins", "not", "Names differ between makers and years. Look at speed tests instead.")])

processor_lesson = lesson("the-processor", "The Processor", "See what the processor does and how to judge it fairly.",
    learn("The part that does the work", "<p>The <strong>processor</strong>, also called the <strong>CPU</strong>, carries out the instructions "
          "of programs. Every time you open an app, type a letter or play a video, it is working through instructions, one tiny step after "
          "another, very fast.</p><!--term-->"
          "<p>In a desktop it sits on the main circuit board, the <strong>motherboard</strong>, usually under a fan or a metal cooler.</p>",
          terms=[term("Processor (CPU)", "The chip that carries out the instructions of programs.")]),
    learn("Cores", "<p>A <strong>core</strong> is a separate processing unit inside the chip. A processor with 4 cores has four of them, so it "
          "can work on several jobs side by side.</p><!--term-->"
          "<p>Task Manager also lists <strong>logical processors</strong>. This number can be higher than the number of cores, because some "
          "cores can handle two streams of work at once. Some newer chips also mix fast cores with power-saving ones.</p>",
          terms=[term("Core", "A separate processing unit inside the processor.")],
          image=pic("processor-cores.svg", "A processor chip drawn with four cores inside it.")),
    learn("Speed in GHz", "<p>Processor speed is measured in <strong>GHz</strong>, short for gigahertz. One GHz means a billion cycles, or "
          "beats, each second.</p><!--term-->"
          "<p>Task Manager shows a <strong>base speed</strong>, the chip's normal rated speed. On a real PC you may also see the current speed, "
          "which goes up and down as the work changes.</p>",
          terms=[term("GHz", "Gigahertz: billions of cycles a second, used to measure processor speed.")]),
    task("Your turn: Tess's processor", "<p>On the practice PC with Tess's parts, click, or tap, <strong>Start</strong>, open "
         "<strong>Task Manager</strong> and choose <strong>Performance</strong>, then <strong>CPU</strong>. Write three things in Notepad: the "
         "<strong>name</strong>, the <strong>base speed</strong> and the number of <strong>logical processors</strong>.</p>",
         {"specs": "tess", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": "Practice Core 6400\n2.50 GHz\n12 logical processors\n"})],
         [note("The note has the processor's name", "Copy the name and number from the CPU part.", "6400"),
          note("The note has the base speed", "Find Base speed and write the number.", "2.5"),
          note("The note has the logical processors", "Find Logical processors, lower down, and write the number.", "12")],
         ["Open Task Manager from Start.", "Choose Performance, then CPU.", "Read the name, base speed and logical processors.",
          "Type all three in Notepad."],
         "All three are listed under the graph."),
    learn("GHz cannot tell you everything", "<p>Processors come in <strong>generations</strong>, newer families that the maker releases over "
          "time. A newer design can do more work in each beat.</p><!--term-->"
          "<p>Higher GHz usually means faster only between chips of the same maker and generation. To compare others, look for "
          "<strong>benchmarks</strong>, which are speed tests. The model name often hints at the generation, so search for it on the maker's "
          "website.</p>",
          terms=[term("Generation", "A family of processors from one period. Newer ones use newer designs.")]),
    task("Your turn: fair or not?", "<p>Ivan has heard many things about processors. On the sorting board, tap a card, then tap the box where "
         "it belongs.</p>", claims_win, claims_do, DONE,
         ["Put the one clue, more cores and speed tests cards in Fair to say.",
          "Put the more GHz, twice as fast and model number cards in Not fair to say."],
         "Be careful with any card that says always."),
    learn("Busy and hot", "<p>The CPU graph shows how busy the processor is, as a percentage. Short jumps to 100% are normal. If it stays very "
          "high while you are doing little, open <strong>Processes</strong> to see which app is responsible.</p>"
          "<p>A processor that gets too hot slows itself down to protect itself. This is called <strong>throttling</strong>. Blocked air vents "
          "are one thing to check.</p><!--term-->",
          terms=[term("Throttling", "A hot processor slowing itself down to protect itself.")]),
    task("Your turn: what is keeping it busy?", warn("Ending a task throws away unsaved work in that app. End only an app you know you can lose.")
         + "<p>Tess's fan is loud although she is only reading a web page. Media Player was left open and has gone wrong. Click, or tap, "
         "<strong>Start</strong> and open <strong>Task Manager</strong>. On <strong>Processes</strong>, choose <strong>CPU</strong> to sort the "
         "list, then end the app that is using the most. Leave the Browser open.</p>",
         {"specs": "tess", "state": {"run": [proc("System", None, 1, 900), proc("Antimalware Service", None, 2, 260),
                                             proc("OneDrive", None, 1, 140), proc("Media Player", "player", 82, 120)]},
          "open": ["player", "browser"]},
         [("open", {"app": "taskmgr"}), ("end_task", {"name": "Media Player"})],
         [check("closed", "The busy Media Player has been ended", "In Processes, choose Media Player, then End task.", app="player"),
          check("window", "The Browser is still open", "The Browser was closed. Start again and end only the busy app.", app="browser", given=True)],
         ["Open Task Manager from Start.", "Choose CPU to sort the list.", "Choose Media Player.", "Choose End task."],
         "Look for the biggest number in the CPU column."),
    learn("Can it be changed?", "<p>The processor is usually <strong>not upgraded</strong>. In many laptops it is fixed in place. In a desktop, "
          "a different one has to match the motherboard, so only some chips will work.</p>"
          "<p>When a PC feels slow, people often get more from looking at the memory and the drive. Those are the next two lessons.</p>"),
    quiz("Ivan says his 3.6 GHz chip must beat any 2.5 GHz chip. What is a good reply?",
         ["Not always, because age and design matter too", "Yes, because the bigger number always wins",
          "Yes, because GHz counts how many cores it has", "Not ever, because GHz only measures the storage"],
         "GHz compares fairly only between chips of the same maker and generation. Speed tests give a better picture."),
    learn("What you know now", "<p>You know what the processor does, how to read its details and why one number on its own cannot rank two chips. You can "
          "also find an app that is keeping it busy. Next comes memory, which works closely with the processor.</p>",
          remember=["The processor carries out instructions.", "Cores and GHz are clues, not the whole answer.",
                    "If it stays busy for no reason, check Processes."]),
)

# ---------- 3. Memory ----------

amount_win, amount_do = match(
    [("g8", "8 GB"), ("g16", "16 GB"), ("g32", "32 GB or more")],
    [("letters", "Letters, email and web pages", "g8", "8 GB is a sensible minimum for basic use."),
     ("forms", "Online forms and a few photos", "g8", "This is light, basic use."),
     ("games", "Bigger games", "g16", "16 GB suits bigger apps and games."),
     ("apps", "Several large apps at once", "g16", "16 GB gives bigger apps more room."),
     ("video", "Editing long videos", "g32", "Video editing is demanding work."),
     ("heavy", "Very heavy gaming and streaming", "g32", "Heavy gaming is in the top group.")])

memory_lesson = lesson("memory", "Memory (RAM)", "Find out what memory does, how full it is and how much is enough.",
    learn("The working space", "<p><strong>RAM</strong>, or memory, is fast, short-term working space. Windows and your open programs sit there "
          "while you use them. It is measured in <strong>GB</strong>, short for gigabytes.</p><!--term-->"
          "<p>Think of a desk. A bigger desk lets you spread out more papers at once. A cupboard, which is like storage, keeps things for "
          "later.</p>",
          terms=[term("RAM", "Fast, short-term working space for Windows and open programs.")],
          image=pic("desk-and-cupboard.svg", "A desk with open papers stands for memory, and a cupboard of folders stands for storage.")),
    learn("Gone when the power goes", "<p>Memory is <strong>emptied when the power goes off</strong>. That is why work you have not saved can be "
          "lost in a power cut. Saving puts a copy on the drive, where it stays.</p>"
          "<p>So memory does not hold your photos and letters for keeps. It holds what is being worked on now.</p>"),
    learn("How full is it?", "<p>Open <strong>Task Manager</strong>, then <strong>Performance</strong>, then <strong>Memory</strong>. You can see "
          "the total, how much is <strong>in use</strong> and <strong>available</strong>, the speed, the slots used and the "
          "<strong>form factor</strong>, which is the shape of each memory stick, also called a module.</p>"
          "<p><strong>DIMM</strong> is the desktop size and <strong>SODIMM</strong> is the smaller laptop size. Speed may be shown in MT/s or "
          "MHz, two units for how fast it works.</p><!--term-->",
          terms=[term("Slot", "A socket on the motherboard that holds a memory module.")]),
    task("Your turn: Ivan's memory", "<p>Ivan wonders what memory he has. On the practice PC with his parts, click, or tap, "
         "<strong>Start</strong>, open <strong>Task Manager</strong>, then <strong>Performance</strong> and <strong>Memory</strong>. Write the "
         "<strong>speed</strong> and the <strong>form factor</strong> in Notepad.</p>",
         {"specs": "ivan", "open": ["notepad"]},
         [("open", {"app": "taskmgr"}), ("note_type", {"text": "2400 MT/s\nDIMM\n"})],
         [note("The note has the memory speed", "Look for Speed in the Memory part and write the number.", "2400"),
          note("The note has the form factor", "Look for Form factor, under the other facts, and copy the word.", "DIMM")],
         ["Open Task Manager from Start.", "Choose Performance, then Memory.", "Read the speed and the form factor.", "Type both in Notepad."],
         "Scroll down the Memory page if you cannot see both."),
    learn("When memory runs short", "<p>If open programs need more memory than there is, Windows moves less-used data onto the drive, into a "
          "<strong>page file</strong>. The drive is much slower than memory, so the PC feels sluggish, most of all when you switch "
          "between apps.</p><!--term-->"
          "<p>The first thing to try costs nothing: close the apps and browser tabs that you do not need.</p>",
          terms=[term("Page file", "A space on the drive that Windows uses when memory runs short.")]),
    task("Your turn: make some room", "<p>Tess is writing a list, but the Browser, Photos and Media Player are open too. Click, or tap, "
         "<strong>X</strong> to close those three. Each icon on the taskbar brings its window to the front. Keep <strong>Notepad</strong> open.</p>",
         {"specs": "tess", "open": [["notepad", {"path": "Documents/Shopping list.txt"}], "browser", "photos", "player"]},
         [("close", {"app": "browser"}), ("close", {"app": "photos"}), ("close", {"app": "player"})],
         [check("closed", "The Browser is closed", "Bring the Browser to the front and choose its X.", app="browser"),
          check("closed", "Photos is closed", "Bring Photos to the front and choose its X.", app="photos"),
          check("closed", "Media Player is closed", "Bring Media Player to the front and choose its X.", app="player"),
          check("window", "Notepad is still open", "Notepad was closed. Start again and leave it open.", app="notepad", given=True)],
         ["Close Media Player with its X.", "Close Photos.", "Close the Browser."],
         "The X is at the top right of each window."),
    learn("How much is enough?", "<p>The right amount depends on what you do.</p>"
          + table(["Memory", "Suits"], ["4 GB", "Only the Windows 11 minimum, tight for several apps"],
                  ["8 GB", "A sensible minimum for basic use"], ["16 GB", "Bigger apps and games"],
                  ["32 GB or more", "Heavy gaming, video editing and demanding work"])
          + "<p>More memory helps when a PC is running short. It does not speed up every job.</p>"),
    task("Your turn: who needs how much?", "<p>Some people from the garden want advice. On the sorting board, tap a card, then tap the amount "
         "of memory that suits it.</p>", amount_win, amount_do, DONE,
         ["Put letters and online forms in 8 GB.", "Put bigger games and several large apps in 16 GB.",
          "Put video editing and very heavy gaming in 32 GB or more."],
         "Light jobs, bigger jobs, heavy jobs: two of each."),
    quiz("A PC is short of memory and feels slow. What is a sensible first step?",
         ["Close the apps and browser tabs not in use", "Delete old photos so that memory is emptied",
          "Install a RAM cleaner app from an advert", "Turn down the brightness of the whole screen"],
         "Closing what you do not need frees memory at once. Photos live on the drive, not in memory."),
    learn("What you know now", "<p>You know what memory is for, where to see how full it is and why a full memory slows a PC down. Next comes storage, which is where your files stay for the long term, even with the power off.</p>",
          remember=["Memory is short-term working space, measured in GB.", "It is emptied when the power goes off.",
                    "Close what you do not need before thinking about more."]),
)

# ---------- 4. Storage ----------

drive_win, drive_do = match(
    [("hdd", "Hard disk (HDD)"), ("ssd", "SSD")],
    [("spin", "Has spinning discs inside", "hdd", "A hard disk reads spinning discs with moving heads."),
     ("noise", "Can be heard whirring and clicking", "hdd", "Its moving parts can make noise."),
     ("silent", "Silent, with no moving parts", "ssd", "An SSD has nothing that spins."),
     ("fast", "Starts programs much faster", "ssd", "An SSD is much quicker than a hard disk."),
     ("knock", "Stands knocks better", "ssd", "With no moving parts, a bump does less harm."),
     ("heads", "Moves a tiny arm to find data", "hdd", "The arm carries the reading heads.")])

storage_lesson = lesson("storage-hdd-or-ssd", "Storage: Hard Disk or SSD", "Tell the two kinds of drive apart and read their sizes.",
    learn("Storage is not memory", "<p><strong>Storage</strong> keeps your files and programs even with the power off. Memory forgets them. The "
          "part that does the keeping is the <strong>drive</strong>.</p>"
          "<p>Storage is measured in GB and <strong>TB</strong>, short for terabytes. On the box, 1 TB means 1,000 GB.</p><!--term-->",
          terms=[term("TB", "Terabyte: a large unit of storage, 1,000 GB on the box.")]),
    learn("Two kinds of drive", "<p>A <strong>hard disk</strong>, or <strong>HDD</strong>, has spinning discs and moving parts that read them. "
          "It can be noisy.</p><!--term--><p>An <strong>SSD</strong>, or solid-state drive, stores data on chips. It has no moving parts, so it "
          "is silent, stands knocks better and is much faster. Changing from a hard disk to an SSD is often a very big jump in speed.</p><!--term-->",
          terms=[term("HDD", "Hard disk drive: stores data on spinning discs."),
                 term("SSD", "Solid-state drive: stores data on chips, with no moving parts.")],
          image=pic("hdd-and-ssd.svg", "A hard disk with a spinning disc and arm beside an SSD with chips and no moving parts.")),
    task("Your turn: clue cards", "<p>On the sorting board, tap a clue, then tap the kind of drive it describes.</p>",
         drive_win, drive_do, DONE,
         ["Put spinning discs, noise and the tiny arm in Hard disk.", "Put silent, faster and stands knocks in SSD."],
         "Ask yourself whether the clue needs something to move."),
    learn("SATA, NVMe and M.2", "<p>These words appear in specs and adverts. <strong>SATA</strong> is the older connection, used by hard disks "
          "and many SSDs. <strong>NVMe</strong> drives use a faster route called PCIe.</p><!--term-->"
          "<p><strong>M.2</strong> is a shape, a small thin board. An M.2 drive can be either SATA or NVMe, so the shape alone does not tell you "
          "its speed. In everyday use, NVMe feels less far ahead of SATA than the numbers suggest.</p>",
          terms=[term("NVMe", "A fast kind of SSD connection.")],
          image=pic("drive-shapes.svg", "A flat 2.5-inch drive beside a small thin M.2 drive.")),
    learn("Which one have I got?", "<p>Open <strong>Task Manager</strong>, <strong>Performance</strong>, then <strong>Disk 0</strong>. Look for "
          "SSD or HDD. If SATA or NVMe is not stated, search for the drive's model name on the maker's website.</p>"
          "<p>A PC can have more than one drive. The practice PC here is Ivan's after an upgrade you will meet later. Try this:</p>"
          + steps("Choose Disk 0 and read its type.", "Choose Disk 1 and read its type."),
          win={"specs": "ivan-new", "open": ["taskmgr"]}),
    task("Your turn: full, or slow?", "<p>Ivan says, \"My PC crawls. My drive must be full!\" Check on his practice PC. Click, or tap, "
         "<strong>Start</strong>. In <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>, find the free space. In "
         "<strong>Task Manager</strong>, <strong>Performance</strong>, <strong>Disk 0</strong>, find the <strong>active time</strong>, which shows "
         "how busy the drive is. Write both numbers in Notepad.</p>",
         {"specs": "ivan", "open": ["notepad"]},
         [("open", {"app": "settings", "page": "system/storage"}), ("open", {"app": "taskmgr"}),
          ("note_type", {"text": "Free space: 702 GB\nActive time: 97%\n"})],
         [note("The note has the free space", "Open Storage in Settings and write the number of GB that are free.", "702"),
          note("The note has the active time", "In Task Manager, choose Disk 0 and write the percentage of active time.", "97")],
         ["Open Settings, System, Storage and read the free space.", "Open Task Manager, Performance, Disk 0.",
          "Read the active time above the graph.", "Type both numbers in Notepad."],
         "The drive has plenty of room. Look at how hard it is working."),
    learn("Where did the space go?", "<p>A drive sold as 1 TB shows about <strong>931 GB</strong> in Windows. Nothing is missing. The maker counts "
          "1 TB as 1,000,000,000,000 bytes, while Windows counts each GB as 1,073,741,824 bytes. In the same way, 500 GB shows as about "
          "465 GB.</p><p>Windows and its recovery areas also take some of the room.</p>"),
    learn("Leave some room", "<p>Keep some space free. A nearly full drive can slow a PC and can stop updates from installing. One SSD maker "
          "suggests leaving at least 10% of an SSD empty.</p>"
          "<p>To see the free space, open <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>. You can clear out files "
          "you are sure you no longer need.</p>"),
    fill("Complete the label Ivan wants to stick on his PC.",
         ["Files stay in [[storage]] when the power is off.", "A drive with spinning discs is a [[hard]] disk.",
          "An SSD has no [[moving]] parts."],
         ["memory", "printing", "folding"],
         "Storage keeps files. A hard disk spins, while an SSD uses chips."),
    quiz("Tess's new 500 GB drive shows about 465 GB in Windows. Why?",
         ["The maker and Windows count in different ways", "Some of the chips broke while it was posted",
          "The memory has borrowed the missing space", "An SSD hides half of each file for safety"],
         "The two count a GB differently, so the number looks smaller. Nothing is missing."),
    learn("What you know now", "<p>You can tell a hard disk from an SSD, find out which one a PC has and explain its size. You also saw that "
          "a drive with lots of room can still be very busy. Next you will put all these specs to use.</p>",
          remember=["Storage keeps files with the power off. Memory does not.", "An SSD is much faster than a hard disk.",
                    "Keep some space free."]),
)

# ---------- 5. Will it run? ----------

run_win, run_do = match(
    [("no", "Below minimum"), ("min", "Meets minimum only"), ("rec", "Meets recommended")],
    [("a", "PC A: 2 GB RAM, 2 cores, SSD", "no", "It has less than the 4 GB minimum."),
     ("b", "PC B: 8 GB RAM, 4 cores, SSD", "rec", "It meets every recommended line."),
     ("c", "PC C: 4 GB RAM, 2 cores, hard disk", "min", "It reaches the minimum, not the recommended."),
     ("d", "PC D: 16 GB RAM, 6 cores, SSD", "rec", "It is above every recommended line."),
     ("e", "PC E: 8 GB RAM, 4 cores, hard disk", "min", "The hard disk misses the recommended SSD."),
     ("f", "PC F: 8 GB RAM, 1 core, SSD", "no", "It has fewer than the 2 cores needed.")])

advert_win, advert_do = match(
    [("good", "Clear information"), ("ask", "Ask before buying")],
    [("full", "Processor model and generation named", "good", "You can look it up and compare."),
     ("vague", "\"Super fast processor\"", "ask", "It does not say which processor."),
     ("ssd", "\"512 GB SSD\"", "good", "It gives the size and the kind of drive."),
     ("big", "\"Huge 1 TB drive\"", "ask", "It does not say whether it is an SSD or a hard disk."),
     ("ram", "\"16 GB RAM\"", "good", "It states the amount of memory."),
     ("state", "No word on new or refurbished", "ask", "You should know whether it has been used before.")])

run_lesson = lesson("will-it-run", "Will It Run on My PC?", "Compare a PC's specs with what a program or a job needs.",
    learn("Minimum and recommended", "<p>Programs often list two sets of <strong>requirements</strong>, the specs they need. The "
          "<strong>minimum</strong> is only enough to run. The <strong>recommended</strong> set is what the maker suggests to run well.</p><!--term-->"
          "<p>Meeting only the minimum does not promise a smooth ride. Check every line, because one missing item can be enough to stop it.</p>",
          terms=[term("Requirements", "The specs that a program says it needs.", "4 GB RAM at least")],
          image=pic("minimum-and-recommended.svg", "A low step marked Minimum and a higher, more comfortable step marked Recommended.")),
    learn("Windows 11 as an example", "<p>Windows 11 asks for at least:</p>"
          + bullets("a 64-bit processor on Microsoft's approved list, 1 GHz or faster, with 2 or more cores", "4 GB of RAM and 64 GB of storage",
                    "UEFI firmware (the PC's start-up software) with Secure Boot, and TPM 2.0", "DirectX 12 graphics with a WDDM 2.0 driver (the software that lets Windows use the graphics)",
                    "a screen over 9 inches, at least 720p (720 rows of dots)")
          + "<p><strong>TPM</strong> is a security chip or feature. The <strong>PC Health Check</strong> app tells you whether a PC qualifies. "
          "Home also needs internet and a Microsoft account at first set-up, as does Pro for personal use.</p><!--term-->",
          terms=[term("TPM", "A security chip or feature that Windows 11 requires.")]),
    learn("Graphics", "<p>The graphics part creates the picture on the screen. It may be <strong>built in</strong> to the processor, where it "
          "shares the RAM, or on a separate <strong>graphics card</strong> with its own memory.</p><!--term-->"
          "<p>Built-in graphics suits everyday work. Demanding games and some creative programs may ask for a card. Task Manager's GPU part shows "
          "dedicated and shared memory.</p>",
          terms=[term("Graphics card", "A separate part with its own memory that creates the picture.")]),
    learn("Screen and ports", "<p>Requirements and adverts may mention the <strong>screen</strong>: its size and its <strong>resolution</strong>, "
          "the number of dots across and down.</p>"
          "<p><strong>Ports</strong> are the sockets on a PC, such as USB-A, USB-C, HDMI, headphone and network. Before you buy, check that the "
          "things you plug in have somewhere to go.</p><!--term-->",
          terms=[term("Port", "A socket on a PC where something plugs in.")]),
    task("Your turn: two lines for a form", "<p>A plant-planning program's form asks for Tess's graphics and system type. On the practice PC, "
         "click, or tap, <strong>Start</strong>, then open <strong>Settings</strong>, <strong>System</strong>, <strong>About</strong>. Write the "
         "graphics and the system type in Notepad.</p>",
         {"specs": "tess", "open": ["notepad"]},
         [("open", {"app": "settings", "page": "system/about"}),
          ("note_type", {"text": "Graphics: built in\nSystem type: 64-bit\n"})],
         [note("The note says what kind of graphics it is", "Find Graphics card on the About page. The words in brackets tell you the kind.", "built"),
          note("The note gives the system type", "Find System type and write how many bits it is.", "64")],
         ["Open Settings, System, About.", "Read Graphics card and System type.", "Go to Notepad and type both."],
         "Both are under the device information."),
    task("Your turn: can these PCs run it?", "<p>Garden Planner 3D is a made-up program. Compare each PC with its list, then tap a card and tap "
         "a box.</p>" + table(["", "Minimum", "Recommended"], ["RAM", "4 GB", "8 GB"], ["Processor", "2 cores", "4 cores"],
                             ["Drive", "any", "SSD"]),
         run_win, run_do, DONE,
         ["Put PC A and PC F in Below minimum.", "Put PC C and PC E in Meets minimum only.", "Put PC B and PC D in Meets recommended."],
         "Check the minimum first. Then check all three recommended lines."),
    learn("Reading a shop advert", "<p>Look for these before you believe the big words:</p>"
          + bullets("processor model and generation", "amount of RAM", "an SSD, and its size", "graphics, screen and ports",
                    "Windows edition", "new or <strong>refurbished</strong>, which means used, then checked and sold again")
          + "<p>If something is missing, ask the seller.</p><!--term-->",
          terms=[term("Refurbished", "Used before, then checked and sold again.")],
          image=pic("reading-an-advert.svg", "A magnifying glass over a PC advert that lists processor, memory, SSD, Windows and condition.")),
    task("Your turn: check an advert", "<p>Ivan found some adverts online. On the sorting board, tap each line, then tap <strong>Clear information</strong> or "
         "<strong>Ask before buying</strong>.</p>", advert_win, advert_do, DONE,
         ["Put the processor model, 512 GB SSD and 16 GB RAM in Clear information.",
          "Put the super fast, huge drive and no word on condition cards in Ask before buying."],
         "A clear line tells you exactly what you would get."),
    quiz("A PC meets a game's minimum requirements. What can you expect?",
         ["It should start, but it may not run well", "It will run as smoothly as any other PC",
          "It will run well after a new wallpaper", "It cannot start the game under any conditions"],
         "Minimum means only enough to run. The recommended set is the better guide to a comfortable game."),
    learn("What you know now", "<p>You can read a list of requirements, compare it with a PC's specs and question an advert that leaves important things out. These skills help before you install a program, buy a new PC or choose a part to add.</p>",
          remember=["Minimum is only enough to run. Recommended is better.", "Check every line of the list against the specs.",
                    "Ask about anything an advert does not say."]),
)

# ---------- 6. Quiz and project ----------

quiz_lesson = lesson("computer-2-section-1-quiz-and-project", "Section 1 Quiz and Project", "Check what you know, then make a PC report for Ivan.",
    learn("Check your knowledge", "<p>Here are six questions about this section, then a project for Ivan. If a question catches you out, read the "
          "explanation and go back to that lesson if you like. For the project, use the practice PC and take your time.</p>"),
    quiz("Which part of a PC carries out the instructions of programs?",
         ["The processor, which is also called the CPU", "The drive, which is where your files are kept",
          "The port, which is where cables are plugged in", "The page file, which helps out the memory"],
         "The processor does the work of running programs."),
    quiz("What happens to the contents of RAM when the PC is switched off?",
         ["They are cleared, so unsaved work is lost", "They are moved into the processor's cores",
          "They stay there until the PC is next used", "They turn into files in the Documents folder"],
         "Memory needs power. Saved files are safe on the drive."),
    quiz("Which statement about an M.2 drive is true?",
         ["It may use SATA or NVMe, so check which", "It is always a hard disk with a spinning disc",
          "It is a type of memory that forgets files", "It is always NVMe because of its thin shape"],
         "M.2 describes the shape. The connection can be either kind."),
    quiz("Where can you see whether your drive is an SSD or a hard disk?",
         ["The Disk part of Task Manager's Performance page", "The Startup apps page in Task Manager's window",
          "The list of recent files shown in the Start menu", "The Recycle Bin window on the Windows desktop"],
         "Performance has a Disk part that shows the type."),
    quiz("What does a program's recommended requirement tell you?",
         ["The specs the maker suggests to run it well", "The least a PC needs before it starts at all",
          "The one PC model that the program works on", "The amount of money you should pay for a PC"],
         "Recommended is the comfortable level. Minimum is the least."),
    quiz("Which is the sensible way to compare two very different processors?",
         ["Look up speed tests for both of the chips", "Choose whichever one has the higher GHz",
          "Choose whichever one has the longer name", "Look at the size of the drive beside each"],
         "Benchmarks compare real work, which GHz alone cannot do."),
    task("Project: a report on Ivan's PC", "<p>Ivan wants one page he can show to anyone who helps him. Use his practice PC. The Browser is open "
         "in front. First click, or tap, its X to close it, as he does not need it. Then use <strong>Settings</strong> and <strong>Task Manager</strong> to "
         "write a report in Notepad with:</p>"
         + bullets("the processor", "the installed RAM", "the type of drive and its free space", "the system type")
         + "<p>Save it in <strong>Documents</strong> with the name <strong>PC report</strong>.</p>",
         {"specs": "ivan", "open": ["notepad", "browser"]},
         [("close", {"app": "browser"}), ("open", {"app": "settings", "page": "system/about"}), ("open", {"app": "taskmgr"}),
          ("open", {"app": "settings", "page": "system/storage"}),
          ("note_type", {"text": "Processor: Practice Core 4200\nMemory: 8 GB RAM\nDrive: HDD, 702 GB free\nSystem type: 64-bit\n"}),
          ("note_save_as", {"path": "Documents/PC report.txt"})],
         [check("closed", "The Browser is closed", "Close the Browser with its X.", app="browser"),
          check("file", "PC report is saved in Documents with the processor", "Save as PC report in Documents, with the processor's number.",
                path="Documents/PC report.txt", has="4200"),
          check("file", "The report has the memory", "Add the installed RAM in GB, then save again.", path="Documents/PC report.txt", has="8"),
          check("file", "The report has the drive type and free space", "Add HDD or SSD, and the free GB from Storage, then save again.",
                path="Documents/PC report.txt", has=["HDD", "702"]),
          check("file", "The report has the system type", "Add the number of bits from the About page, then save again.",
                path="Documents/PC report.txt", has="64")],
         ["Close the Browser.", "Open Settings, System, About for the processor, RAM and system type.",
          "Open Task Manager, Performance, Disk 0 for the drive type.", "Open Settings, System, Storage for the free space.",
          "Type the report in Notepad.", "Save it in Documents as PC report."],
         "You have found each of these before in this section.", project=True),
    learn("What you know now", "<p>You can describe a PC by its specs, explain what the processor, memory and drive do, and judge whether a "
          "program or a new PC fits the job. In the next section you will learn how to upgrade a PC safely.</p>",
          remember=["Find the specs before you ask for help or buy anything.", "Processor, memory and storage do different jobs.",
                    "One number never tells the whole story."]),
)

L = [specs_lesson, processor_lesson, memory_lesson, storage_lesson, run_lesson, quiz_lesson]

if __name__ == "__main__":
    write(1, L)
