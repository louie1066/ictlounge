"""Computer Essentials Advanced, Section 4: Virtual Machines and a Clean Install. See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section (drawn by computer_diagrams3_s4.py): file name in images/computer-course-3/ -> what it shows.
PICTURES = {
    "pc-inside-a-pc.svg": "A real PC with a second, pretend PC in a window on its screen.",
    "sharing-the-memory.svg": "16 GB of memory shared between host and guest.",
    "guest-smallest-size.svg": "The smallest size of a Windows 11 guest.",
    "snapshot-go-back.svg": "Snapshot, broken guest, back to the snapshot.",
    "doors-out-of-the-guest.svg": "Three doors between guest and host.",
    "check-the-backup.svg": "Opening files on the backup drive to check them.",
    "right-drive.svg": "The drive to install on and the backup drive to leave alone.",
    "section-4": "Section picture, 480x340.",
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


def typed(var, text):
    return ("type", {"var": var, "text": text})


def board(boxes, cards):
    """A sorting board. boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]}


def puts(cards):
    return [("put", {"card": c, "box": b}) for c, b in cards]


def sorted_(fail="Place the cards that are left. A wrong box tells you why."):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


# ---------------------------------------------------------------- 1. What is a virtual machine?
what = lesson("what-a-virtual-machine-is", "What Is a Virtual Machine?", "Meet the host and the guest, and see what a PC inside a PC can and cannot do.",
    learn("A PC inside a PC", "<p>Ivan wants to try things on a Windows PC without spoiling the one he uses. A <strong>virtual machine</strong>, "
          "or <strong>VM</strong>, can help. It is a pretend computer made by a program. It has its own pretend memory, disk and screen, and it "
          "shows up in a window.</p><!--term-->",
          terms=[term("Virtual machine (VM)", "A pretend computer that a program runs inside a real one.")],
          image=pic("pc-inside-a-pc.svg", "A monitor showing a window that holds a second, pretend PC with its own desktop.")),
    learn("Host and guest", "<p>The real PC and its Windows are called the <strong>host</strong>. The system that runs inside the virtual machine "
          "is called the <strong>guest</strong>.</p><!--term--><!--term-->"
          "<p>The guest thinks it has a PC to itself. You can install apps in it, change its settings and shut it down, while the host carries "
          "on working.</p>",
          terms=[term("Host", "The real PC, and the Windows that runs on it."), term("Guest", "The system running inside a virtual machine.")]),
    learn("Everything is shared", "<p>A virtual machine has no parts of its own. It borrows the host's processor, memory and disk space. "
          "Memory given to a running guest cannot be used by the host.</p>"
          "<p>So a guest is usually slower than the real PC, and a PC with little memory may struggle to run one at all.</p>",
          image=pic("sharing-the-memory.svg", "A bar of 16 GB of memory, with 4 GB lent to the guest and 12 GB kept by the host.")),
    task("Your turn: host or guest?", "<p>Tess is running a virtual machine. On the sorting board, click, or tap, a card, then the box where "
         "it belongs.</p>",
         board([("host", "Host"), ("guest", "Guest")], [
             ("a", "The PC that sits on Tess's desk", "host", "It is real, so it is the host."),
             ("b", "Windows shown inside a window", "guest", "It runs inside the virtual machine."),
             ("c", "The real memory chips", "host", "The chips belong to the real PC."),
             ("d", "A disk that is really a big file", "guest", "The guest sees it as its disk. On the host it is a file."),
             ("e", "The program that runs the VM", "host", "It runs on the real Windows.")]),
         puts([("a", "host"), ("b", "guest"), ("c", "host"), ("d", "guest"), ("e", "host")]),
         sorted_(),
         ["Put the desk PC card in Host.", "Put the window card in Guest.", "Put the memory chips card in Host.", "Put the big file card in Guest.",
          "Put the program card in Host."],
         "Ask: is it real, or is it pretend and inside the window?"),
    learn("The guest needs a licence", "<p>A <strong>licence</strong> is your right to use a program. Windows counts a virtual machine as a "
          "device of its own. A Windows guest needs its own licence, and the one that came with the host does not cover it.</p><!--term-->"
          "<p>A guest may run before it is activated, but using it like that breaks the licence terms. It is not a free copy.</p>",
          terms=[term("Licence", "Your right to use a program, with rules that come with it.")]),
    quiz("Ivan gives a guest 8 GB of the host's 16 GB. What happens while the guest runs?",
         ["The host has less memory for its own work", "The host is given 8 GB of extra new memory", "The guest stores that memory on a USB stick",
          "The host and guest can both use all 16 GB"],
         "Memory lent to a running guest is not available to the host."),
    quiz("The host came with Windows already on it. What does a Windows guest need?",
         ["A licence of its own for the guest", "Nothing, as the host licence covers it", "A second monitor to show the guest",
          "A spare drive inside the PC case"],
         "A virtual machine counts as its own device, so it needs its own licence."),
    learn("What you know now", "<p>You know what a virtual machine is, which part is the host and which is the guest, and what they share.</p>",
          remember=["A VM is a pretend PC inside a real one.", "The host is real. The guest runs inside.", "They share processor, memory and disk.",
                    "A Windows guest needs its own licence."]),
)

# ---------------------------------------------------------------- 2. Make a virtual machine
ISO_OPTIONS = [["ms", "Win11.iso, from Microsoft"], ["site", "Win11-activated.iso, from a download site"]]


def vm_pages(extra=None):
    """The simple virtual machine program: a list page and a New page. extra: more parts for the main page."""
    return {
        "main": {"title": "Virtual machines", "body": [
            {"note": "This host PC has 16 GB of memory, 8 processor threads and 300 GB of free disk space."},
            {"button": "new", "label": "New", "primary": True, "when": {"made": False}},
            {"facts": [["VM Name", "{name}"], ["State", "{state}"]], "when": {"made": True}},
            {"button": "start", "label": "Start", "primary": True, "when": {"made": True, "state": "Powered off"}}] + (extra or [])},
        "new": {"title": "New virtual machine", "body": [
            {"input": "VM Name", "var": "name"},
            {"choice": "ISO Image", "var": "iso", "options": ISO_OPTIONS, "cases": [
                {"if": {"to": "site"}, "no": "A changed copy from a download site may carry malware. Take the ISO from Microsoft only."}, {}]},
            {"choice": "Base Memory", "var": "mem", "options": [[2, "2 GB"], [4, "4 GB"], [8, "8 GB"], [15, "15 GB"]], "cases": [
                {"if": {"to": {"max": 3}}, "no": "Windows 11 needs at least 4 GB."},
                {"if": {"to": {"min": 12}}, "no": "That is nearly all of the host's 16 GB. The host would have too little to keep running."}, {}]},
            {"choice": "Processors", "var": "procs", "options": [[1, "1"], [2, "2"], [4, "4"], [8, "8"]], "cases": [
                {"if": {"to": {"max": 1}}, "no": "Windows 11 needs at least 2 virtual processors."},
                {"if": {"to": {"min": 5}}, "no": "Give no more than half of the host's 8 threads."}, {}]},
            {"choice": "Disk Size", "var": "disk", "options": [[32, "32 GB"], [64, "64 GB"], [80, "80 GB"]], "cases": [
                {"if": {"to": {"max": 63}}, "no": "Windows 11 needs a disk of at least 64 GB."}, {}]},
            {"switch": "Use EFI", "var": "efi", "sub": "Starts the guest the UEFI way"},
            {"button": "finish", "label": "Finish", "primary": True}]}}


VM_BUTTONS = {
    "new": [{"go": "new"}],
    "finish": [{"if": {"name": ""}, "no": "Type a VM Name, then press Save."},
               {"if": {"iso": ""}, "no": "Choose an ISO Image."},
               {"if": {"mem": 0}, "no": "Choose the Base Memory."},
               {"if": {"procs": 0}, "no": "Choose how many Processors."},
               {"if": {"disk": 0}, "no": "Choose a Disk Size."},
               {"if": {"efi": False}, "no": "Windows 11 needs UEFI. Switch Use EFI on."},
               {"set": {"made": True}, "go": "main", "say": "The virtual machine is ready."}],
    "start": [{"busy": "Starting...", "set": {"state": "Running"}, "say": "The guest has started from the ISO. Windows Setup is on its screen."}]}

VM_VARS = {"name": "", "iso": "", "mem": 0, "procs": 0, "disk": 0, "efi": False, "made": False, "state": "Powered off"}


def vm_do(name):
    return [press("new"), typed("name", name), choose("iso", "ms"), choose("mem", 4), choose("procs", 2), choose("disk", 64), on("efi"),
            press("finish"), press("start")]


make = lesson("make-a-virtual-machine", "Make a Virtual Machine", "Pick a program, get an ISO from Microsoft and give the guest a sensible size.",
    learn("Pick a program", "<p><strong>Hyper-V</strong> is built into Windows 11 Pro, Enterprise and Education, but not Home. To turn it on, search "
          "for <strong>Turn Windows features on or off</strong>, tick <strong>Hyper-V</strong>, choose <strong>OK</strong> and restart.</p>"
          "<p><strong>VirtualBox</strong> is a free, open source program that also runs on Home. It has an add-on called the Extension Pack, "
          "with a different licence. You do not need it here.</p>"),
    learn("Check virtualisation", "<p>Running a VM usually needs <strong>virtualisation</strong>: a feature of the processor that helps one PC "
          "act as two.</p><!--term-->"
          "<p>Open <strong>Task Manager</strong>, choose <strong>Performance</strong>, then <strong>CPU</strong>. Look for "
          "<strong>Virtualization: Enabled</strong>. Many PCs already have it on. If yours says it is off, the last lesson before the quiz "
          "shows what to do.</p>",
          terms=[term("Virtualisation", "A processor feature that helps one PC run a virtual machine.")]),
    learn("Get the ISO file", "<p>An <strong>ISO</strong> is one file that holds a copy of an install disc. Get it from Microsoft's Windows 11 "
          "download page, and nowhere else. Under <strong>Download Windows 11 Disk Image (ISO)</strong>, choose the multi-edition ISO, your "
          "language and then the 64-bit download.</p><!--term-->",
          terms=[term("ISO file", "A single file holding everything that was on an install disc.")]),
    learn("Big enough, not too big", "<p>A Windows 11 guest needs at least <strong>2</strong> virtual processors, <strong>4 GB</strong> of memory "
          "and a <strong>64 GB</strong> disk. It also needs UEFI with Secure Boot, and a security feature called TPM 2.0.</p>"
          "<p>The host needs room of its own on top. In VirtualBox, give no more than half of the host's processor threads, and keep the "
          "values it suggests for Windows 11. In Hyper-V, choose <strong>Generation 2</strong>.</p>",
          image=pic("guest-smallest-size.svg", "The smallest Windows 11 guest: 2 processors, 4 GB of memory and a 64 GB disk.")),
    fill("Complete the notes.",
         ["The install file that Ivan downloads is an [[ISO]].", "Hyper-V is not part of Windows 11 [[Home]].",
          "A Windows 11 guest needs at least [[4]] GB of memory."],
         ["ZIP", "Pro", "1"],
         "ISO from Microsoft, no Hyper-V on Home, and 4 GB as the smallest amount."),
    task("Your turn: build Ivan's guest", "<p>Make a VM for Ivan. Press <strong>New</strong>. Type a <strong>VM Name</strong> and press "
         "<strong>Save</strong>. Choose an <strong>ISO Image</strong>, <strong>Base Memory</strong>, <strong>Processors</strong> and "
         "<strong>Disk Size</strong>. Switch on <strong>Use EFI</strong>, press <strong>Finish</strong>, then <strong>Start</strong>.</p>",
         tool("VM program", vm_pages(), dict(VM_VARS), icon="screen", buttons=VM_BUTTONS),
         vm_do("Ivan test"),
         [is_("The virtual machine has been made", "Fill in every setting on the New page, then press Finish.", "made", True),
          is_("The guest is running", "Press Start.", "state", "Running")],
         ["Press New.", "Type a VM Name and press Save.", "Choose the ISO Image from Microsoft.", "Choose 4 GB or 8 GB of Base Memory.",
          "Choose 2 or 4 Processors.", "Choose a Disk Size of 64 GB or 80 GB.", "Switch on Use EFI.", "Press Finish.", "Press Start."],
         "Meet the smallest size, and leave plenty for the host."),
    quiz("A host has 8 GB of memory. Why is giving 7 GB to the guest a bad idea?",
         ["The host is left with too little to run well", "The guest cannot count higher than 4 GB", "The ISO file will be deleted from the host",
          "The guest licence stops working above 6 GB"],
         "The host needs memory of its own while the guest is running."),
    quiz("Where should the Windows 11 ISO come from?",
         ["The Windows 11 download page at Microsoft", "A forum post that offers a smaller version", "A download site with an activated copy",
          "An email from someone offering a fast link"],
         "A changed copy can hide malware. Microsoft's own page is the safe source."),
    learn("What you know now", "<p>You can choose a virtual machine program, check virtualisation and set up a guest with a sensible size. A real "
          "program may ask a few more things, such as a user name and password that you type yourself.</p>",
          remember=["Hyper-V needs Pro or higher. VirtualBox also runs on Home.", "Get the ISO from Microsoft.",
                    "Windows 11 needs 2 processors, 4 GB and 64 GB.", "Leave enough for the host."]),
)

# ---------------------------------------------------------------- 3. Snapshots and safe tests
SNAP_PAGE = {"title": "Ivan test", "body": [
    {"facts": [["Snapshot", "{snapword}"], ["Files on the guest desktop", "{files}"]]},
    {"warn": "The guest is broken. Error boxes fill the screen and the Start menu will not open.", "when": {"broken": True}},
    {"button": "snap", "label": "Take snapshot", "primary": True},
    {"button": "install", "label": "Install trial app"},
    {"button": "restore", "label": "Restore snapshot"},
    {"button": "delete", "label": "Delete virtual machine"}]}

SNAP_BUTTONS = {
    "snap": [{"if": {"broken": True}, "no": "A snapshot now would save the broken state. Restore the earlier one."},
             {"if": {"snap": True}, "no": "You already have a snapshot from before the test."},
             {"set": {"snap": True, "snapword": "Before the test"}, "say": "Snapshot taken."}],
    "install": [{"if": {"snap": False}, "no": "Stop. Take a snapshot first, so that you have a way back."},
                {"if": {"broken": True}, "no": "The guest is already broken."},
                {"if": {"restored": True}, "no": "The guest is clean again. You have seen what this app does."},
                {"busy": "Installing...", "set": {"broken": True, "files": "Garden list, Test notes"},
                 "say": "You saved some Test notes, then the app broke the guest."}],
    "restore": [{"if": {"snap": False}, "no": "There is no snapshot to go back to yet."},
                {"if": {"broken": False}, "no": "Nothing to undo yet. Try the trial app first."},
                {"busy": "Restoring...", "set": {"broken": False, "restored": True, "files": "Garden list"},
                 "say": "The guest works again. The app and the Test notes have gone."}],
    "delete": [{"no": "That would remove the whole guest and its snapshots. Restoring a snapshot is enough."}]}

SNAP_VARS = {"snap": False, "snapword": "None", "broken": False, "restored": False, "files": "Garden list"}

snaps = lesson("snapshots-and-safe-tests", "Snapshots and Safe Tests", "Save a moment, try something risky, go back, and know what a snapshot cannot do.",
    learn("A moment you can return to", "<p>A <strong>snapshot</strong> saves the state of a virtual machine at one moment. If a test goes badly, "
          "you return to it. In VirtualBox, a running VM has the choice in its <strong>Machine</strong> menu. A powered off VM uses the "
          "<strong>Snapshots</strong> tab.</p><!--term-->",
          terms=[term("Snapshot", "A saved moment of a virtual machine that you can go back to.")],
          image=pic("snapshot-go-back.svg", "Three steps: take a snapshot, the guest breaks, then go back to the snapshot.")),
    learn("Going back loses later work", warn("Restoring a snapshot rolls the guest's disk back. Files made in the guest since then are lost. Copy "
          "out anything that you need first.")
          + "<p>The host is not rolled back, so files on the real PC stay as they are. The snapshot belongs to the virtual machine alone.</p>"),
    task("Your turn: try it, break it, go back", "<p>Ivan wants to try a trial app in the guest. Press <strong>Take snapshot</strong>, then "
         "<strong>Install trial app</strong>. When the guest breaks, press <strong>Restore snapshot</strong> and see what happens to the files.</p>",
         tool("VM program", {"main": SNAP_PAGE}, dict(SNAP_VARS), icon="screen", buttons=SNAP_BUTTONS),
         [press("snap"), press("install"), press("restore")],
         [is_("A snapshot was taken before the test", "Press Take snapshot first.", "snap", True),
          is_("The guest has been rolled back and works", "Install the trial app, then press Restore snapshot.", "restored", True)],
         ["Press Take snapshot.", "Press Install trial app.", "Press Restore snapshot."],
         "Save the way back before you take the risk."),
    learn("A snapshot is not a backup", "<p>A snapshot depends on the virtual machine's files, which sit on the same drive. If that drive fails, or "
          "someone deletes the VM, the guest and its snapshots are both lost. Snapshots also use up disk space.</p>"
          "<p>For files that matter, keep a real backup somewhere else.</p>"),
    learn("Doors out of the guest", "<p>A guest is not a sealed box. A <strong>shared folder</strong> lets guest and host use the same files. "
          "Shared clipboard, drag and drop, and the network connect them too.</p><!--term-->"
          "<p>For a risky test, switch these off.</p>"
          + warn("Never use a virtual machine to open something you know is malware. It may still get out."),
          terms=[term("Shared folder", "A folder that both the host and the guest can open.")],
          image=pic("doors-out-of-the-guest.svg", "Three open doors lead from the guest to the host: shared folder, clipboard and network.")),
    task("Your turn: will a snapshot save you?", "<p>Sort each mishap. Click, or tap, a card, then a box.</p>",
         board([("yes", "A snapshot can undo it"), ("no", "A snapshot will not help")], [
             ("a", "A new app spoils the guest", "yes", "The guest's disk goes back to how it was."),
             ("b", "A wrong setting in the guest", "yes", "The setting is part of the guest, so it rolls back."),
             ("c", "The host's drive stops working", "no", "The snapshot was on that drive."),
             ("d", "Someone deletes the whole VM", "no", "Its snapshots go with it."),
             ("e", "The guest wipes a shared host folder", "no", "That folder is on the host, outside the guest's disk.")]),
         puts([("a", "yes"), ("b", "yes"), ("c", "no"), ("d", "no"), ("e", "no")]),
         sorted_(),
         ["Put the new app card in A snapshot can undo it.", "Put the wrong setting card in A snapshot can undo it.",
          "Put the drive card in A snapshot will not help.", "Put the deleted VM card in A snapshot will not help.",
          "Put the shared folder card in A snapshot will not help."],
         "A snapshot covers the guest, and needs the host's drive to be healthy."),
    learn("Windows Sandbox", "<p><strong>Windows Sandbox</strong> is a temporary desktop for a quick try. It is in Pro, Enterprise and Education, "
          "not Home. It needs virtualisation on and at least 4 GB of memory. Turn it on under <strong>Turn Windows features on or off</strong>.</p>"
          "<p>When you close it, what was inside is thrown away. Changes to a shared host folder that it may write to are kept.</p><!--term-->",
          terms=[term("Windows Sandbox", "A throwaway Windows desktop for trying something out.")]),
    quiz("Why is a snapshot not enough to protect Ivan's garden records?",
         ["It can be lost with the drive that holds the VM", "It only saves pictures of the guest's screen", "It is removed each time the host restarts",
          "It copies the records onto the internet for all"],
         "A backup is a separate copy in a different place. A snapshot is not."),
    learn("What you know now", "<p>You can take a snapshot before a test, roll back afterwards and close the doors that lead to the host.</p>",
          remember=["Take a snapshot before a risky change.", "Restoring loses later work in the guest.", "A snapshot is not a backup.",
                    "Shared folders and networks link guest and host."]),
)

# ---------------------------------------------------------------- 4. A clean install
OLD = ["p1", "p2", "p3", "p4"]
EMPTY = {p: False for p in OLD}

SETUP_PAGES = {
    "ready": {"title": "Before Setup starts", "body": [
        {"facts": [["Edition on this PC", "Windows 11 Home"], ["Licence", "{licence}"], ["Backup on the USB drive BACKUP", "{backup}"]]},
        {"button": "check", "label": "Open files from the backup"},
        {"button": "link", "label": "Link licence to Microsoft account"},
        {"button": "begin", "label": "Start Setup", "primary": True}]},
    "lang": {"title": "Language settings", "body": [{"p": "Language: English"}, {"button": "lang_next", "label": "Next", "primary": True}]},
    "keys": {"title": "Keyboard settings", "body": [{"p": "Keyboard: the one that matches this PC"},
                                                    {"button": "keys_next", "label": "Next", "primary": True}]},
    "option": {"title": "Select setup option", "body": [
        {"p": "Install Windows 11"},
        {"switch": "I agree everything will be deleted including files, apps, and settings", "var": "agree"},
        {"button": "option_next", "label": "Next", "primary": True}]},
    "key": {"title": "Product key", "body": [
        {"p": "This PC has a digital licence, so there is no key to type."},
        {"button": "no_key", "label": "I don't have a product key", "primary": True}]},
    "image": {"title": "Select Image", "body": [
        {"choice": "Edition", "var": "edition", "options": [["pro", "Windows 11 Pro"], ["home", "Windows 11 Home"]], "cases": [
            {"if": {"to": "pro"}, "no": "This PC's licence is for Home. A digital licence only fits the same edition."}, {}]},
        {"button": "image_next", "label": "Next", "primary": True}]},
    "terms": {"title": "Applicable notices and license terms", "body": [
        {"p": "Read the terms. On a real PC, the person who owns it accepts them."},
        {"button": "accept", "label": "Accept", "primary": True}]},
    "where": {"title": "Select location to install Windows 11", "body": [
        {"warn": "Deleting a partition destroys everything on it. It cannot be undone."},
        {"disk": "Disk 0", "sub": "238 GB, inside the PC", "pick": "sel", "parts": [
            {"id": "p1", "label": "System", "sub": "100 MB", "tone": "grey", "when": {"p1": True}},
            {"id": "p2", "label": "Reserved", "sub": "16 MB", "tone": "grey", "when": {"p2": True}},
            {"id": "p3", "label": "Primary", "sub": "237 GB", "grow": 3, "when": {"p3": True}},
            {"id": "p4", "label": "Recovery", "sub": "700 MB", "tone": "orange", "when": {"p4": True}},
            {"id": "free", "label": "Unallocated Space", "sub": "238 GB", "tone": "black", "when": EMPTY}]},
        {"disk": "Disk 1", "sub": "932 GB, USB", "pick": "sel", "parts": [
            {"id": "bk", "label": "BACKUP", "sub": "Tess's files", "tone": "green"}]},
        {"button": "delete", "label": "Delete Partition"},
        {"button": "where_next", "label": "Next", "primary": True}]},
    "install": {"title": "Ready to install", "body": [{"p": "Windows 11 Home will be installed on Disk 0."},
                                                      {"button": "install", "label": "Install", "primary": True}]},
    "after": {"title": "Windows is installed", "body": [
        {"facts": [["Activation", "{active}"], ["Updates", "{updates}"], ["Network and graphics drivers", "{drivers}"], ["Your files", "{restored}"]]},
        {"button": "signin", "label": "Sign in with Microsoft account"},
        {"button": "update", "label": "Run Windows Update"},
        {"button": "site", "label": "Get drivers from a driver website"},
        {"button": "maker", "label": "Get drivers from the PC maker"},
        {"button": "restore", "label": "Copy files back from BACKUP"}]}}

SETUP_BUTTONS = {
    "check": [{"set": {"checked": True, "backup": "Checked: files open"}, "say": "Three photos and two documents open correctly."}],
    "link": [{"set": {"linked": True, "licence": "Digital, linked to account"}, "say": "The licence is linked."}],
    "begin": [{"if": {"checked": False}, "no": "Do not start yet. A backup that nobody has opened may be empty or broken."},
              {"if": {"linked": False}, "no": "Link the licence first, so that Windows can activate again afterwards."},
              {"go": "lang"}],
    "lang_next": [{"go": "keys"}],
    "keys_next": [{"go": "option"}],
    "option_next": [{"if": {"agree": False}, "no": "Read the line about deleting, then switch it on if you accept it."}, {"go": "key"}],
    "no_key": [{"go": "image"}],
    "image_next": [{"if": {"edition": ""}, "no": "Choose an edition first."}, {"go": "terms"}],
    "accept": [{"go": "where"}],
    "delete": [{"if": {"sel": ""}, "no": "Select a partition first."},
               {"if": {"sel": "bk"}, "no": "Stop! That is Disk 1, the USB drive that holds the backup. Delete partitions on Disk 0 only."},
               {"if": {"sel": "free"}, "no": "That space is already empty."}]
              + [{"if": {"sel": p}, "set": {p: False, "sel": ""}, "say": "Partition deleted."} for p in OLD],
    "where_next": [{"if": {"sel": "bk"}, "no": "Stop! That is the backup drive. Windows belongs on Disk 0."},
                   *[{"if": {p: True}, "no": "Delete every partition on Disk 0 first. Disk 1 stays as it is."} for p in OLD],
                   {"if": {"sel": "free"}, "go": "install"},
                   {"no": "Select Unallocated Space on Disk 0, then press Next."}],
    "install": [{"busy": "Installing...", "go": "after", "say": "Windows restarted several times and is ready."}],
    "signin": [{"set": {"active": "Active"}, "say": "Signed in. The digital licence has been applied."}],
    "update": [{"if": {"active": "Not yet"}, "no": "Sign in first, so that your licence applies."},
               {"busy": "Updating...", "set": {"updates": "Installed"}, "say": "Updates are installed."}],
    "site": [{"no": "Unknown driver sites can give you the wrong file or malware. Use the PC maker's site."}],
    "maker": [{"if": {"updates": "Not yet"}, "no": "Run Windows Update first. It may find some drivers for you."},
              {"set": {"drivers": "Installed"}, "say": "The missing drivers are installed."}],
    "restore": [{"if": {"drivers": "Missing some"}, "no": "Get the PC working fully first: sign in, update and add the drivers."},
                {"busy": "Copying...", "set": {"restored": "Copied back"}, "say": "Tess's files are back. The BACKUP drive still has them."}]}

SETUP_VARS = {"licence": "Digital, not linked", "linked": False, "backup": "Not checked", "checked": False, "agree": False, "edition": "",
              "sel": "", "p1": True, "p2": True, "p3": True, "p4": True, "active": "Not yet", "updates": "Not yet", "drivers": "Missing some",
              "restored": "Not copied"}

SETUP_DO = ([press("check"), press("link"), press("begin"), press("lang_next"), press("keys_next"), on("agree"), press("option_next"),
             press("no_key"), choose("edition", "home"), press("image_next"), press("accept")]
            + [a for p in OLD for a in (pick("sel", p), press("delete"))]
            + [pick("sel", "free"), press("where_next"), press("install"), press("signin"), press("update"), press("maker"), press("restore")])

install = lesson("a-clean-install", "A Clean Install", "Prepare carefully, choose the right drive and set up Windows from new.",
    learn("What it wipes", "<p>A <strong>clean install</strong> puts a new copy of Windows on a PC. It suits a PC that will not start, a new drive "
          "or a true fresh start.</p><!--term-->"
          + warn("A clean install erases personal files, apps, settings and the extras from the PC maker.")
          + "<p>Microsoft suggests trying <strong>Reset this PC</strong> first. It may solve the problem with less work.</p>",
          terms=[term("Clean install", "Setting up Windows from new, after wiping what was on the drive.")]),
    learn("Before you wipe anything", warn("Back up to an external drive or the cloud, then open some of the copies to check them. Work with an "
          "adult if the PC is not yours.")
          + "<p>Note your edition under <strong>Settings</strong>, <strong>System</strong>, <strong>About</strong>, and install the same one. "
          "Link your licence to your Microsoft account, and look under <strong>System</strong>, <strong>Activation</strong> to check it. If "
          "the drive is encrypted, have the recovery key ready.</p>",
          image=pic("check-the-backup.svg", "A backup drive with a magnifying glass over its files and a tick, showing they open.")),
    learn("Make the USB stick", "<p>On a working PC, Microsoft's <strong>Media Creation Tool</strong> can turn a USB stick of 8 GB or more into "
          "Windows install media. Everything on the stick is erased, so use an empty one.</p><!--term-->"
          "<p>Put your network driver on a second stick too, from the PC maker's site. Then start the PC from the install stick. The key for "
          "this differs between makers.</p>",
          terms=[term("Install media", "A USB stick or disc that a PC can start from to set up Windows.")]),
    learn("The wrong drive", warn("Deleting a partition destroys what is on it. It cannot be undone.")
          + "<p>A <strong>partition</strong> is a section of a drive. In Setup you delete the old ones on <strong>Disk 0</strong> only. "
          "Unplug other drives first if you can. Check the sizes. If Disk 0 is not the drive you expect, stop and ask.</p>",
          image=pic("right-drive.svg", "Disk 0 inside the PC is marked for installing, and the USB backup drive is marked to leave alone.")),
    task("Your turn: set up Tess's old laptop", "<p>This is a practice screen. Press <strong>Open files from the backup</strong>, <strong>Link "
         "licence to Microsoft account</strong>, then <strong>Start Setup</strong>. Work through the screens. On the drive screen, clear Disk 0 "
         "only, then press <strong>Next</strong> and <strong>Install</strong>. After that, sign in, update, add the maker's drivers and copy the "
         "files back.</p>",
         tool("Windows Setup", SETUP_PAGES, dict(SETUP_VARS), icon="usb", buttons=SETUP_BUTTONS, look="recovery"),
         SETUP_DO,
         [is_("The backup was checked before Setup", "Open files from the backup before you press Start Setup.", "checked", True),
          is_("Windows is installed and activated", "Finish Setup, then sign in with the Microsoft account.", "active", "Active"),
          is_("The maker's drivers are installed", "Run Windows Update, then get drivers from the PC maker.", "drivers", "Installed"),
          is_("The files are back", "Press Copy files back from BACKUP.", "restored", "Copied back")],
         ["Press Open files from the backup.", "Press Link licence to Microsoft account.", "Press Start Setup.", "Press Next on both settings screens.",
          "Switch on the agree line and press Next.", "Press I don't have a product key.", "Choose Windows 11 Home and press Next.", "Press Accept.",
          "Select each partition on Disk 0 and press Delete Partition.", "Select Unallocated Space and press Next.", "Press Install.",
          "Press Sign in with Microsoft account.", "Press Run Windows Update.", "Press Get drivers from the PC maker.",
          "Press Copy files back from BACKUP."],
         "Disk 1 is the backup. Leave it alone."),
    learn("After Setup", "<p>Sign in with your Microsoft account so that the licence applies. Run <strong>Windows Update</strong>, then get any "
          "missing network, graphics or chipset drivers from the PC maker. Copy your files back and install your apps again.</p>"
          "<p>If you have no product key and your licence is not linked to the account, cancel before anything is deleted.</p>"),
    quiz("In Setup you see Disk 0 and a much larger Disk 1 labelled BACKUP. What is safe?",
         ["Change Disk 0 only and leave Disk 1 alone", "Delete both disks so that Windows has room", "Install on Disk 1 because it is larger",
          "Delete Disk 1 first, then install on Disk 0"],
         "Disk 1 holds the backup. Deleting its partitions would destroy it."),
    quiz("What must happen before Setup is started on a PC with files that matter?",
         ["A backup is made and its files are opened", "The Recycle Bin is emptied to make space", "All the apps are pinned to the Start menu",
          "The screen brightness is turned right up"],
         "Setup wipes the drive, so you need a backup that you know works."),
    learn("What you know now", "<p>You can prepare for a clean install, pick the right drive and finish the jobs that follow.</p>",
          remember=["A clean install erases the drive.", "Check the backup before Setup.", "Delete partitions on Disk 0 only.",
                    "Afterwards: update, drivers, files."]),
)

# ---------------------------------------------------------------- 5. Something went wrong?
UEFI_PAGES = {
    "main": {"title": "UEFI Settings", "body": [
        {"note": "Task Manager said: Virtualization: Disabled. Change only the setting for virtualisation."},
        {"switch": "Intel Virtualization Technology", "var": "virt"},
        {"switch": "Secure Boot", "var": "secure", "cases": [{"no": "Leave Secure Boot as it is. Windows 11 expects it, and it was not the problem."}]},
        {"choice": "First boot device", "var": "boot", "options": [["win", "Windows Boot Manager"], ["usb", "USB drive"]], "cases": [
            {"if": {"to": "usb"}, "no": "Changing the start order is not needed. The wrong change could stop Windows from starting."}, {}]},
        {"button": "save", "label": "Save and exit", "primary": True}]},
    "done": {"title": "Back in Windows", "body": [{"facts": [["Virtualization", "Enabled"]]},
                                                 {"p": "The virtual machine program can now start guests."}]}}

trouble = lesson("setup-trouble", "Something Went Wrong?", "Fix a VM that will not start or runs slowly, a missing drive and a Windows that is not activated.",
    learn("Virtualisation is off", "<p>If a VM will not start, check <strong>Task Manager</strong>. To turn virtualisation on, open "
          "<strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>. By <strong>Advanced startup</strong> press "
          "<strong>Restart now</strong>, then choose <strong>Troubleshoot</strong>, <strong>Advanced options</strong>, <strong>UEFI "
          "Settings</strong>, <strong>Restart</strong>.</p>"
          + warn("Save your work, have any recovery key ready, and change only the virtualisation setting. Other changes may stop Windows "
                 "starting. Work with an adult if the PC is not yours.")
          + "<p>The setting's name differs. It is often <strong>Intel Virtualization Technology</strong> or <strong>SVM Mode</strong>.</p>"),
    task("Your turn: switch it on", "<p>Tess has restarted into UEFI. Switch on <strong>Intel Virtualization Technology</strong>, leave the rest "
         "alone, and press <strong>Save and exit</strong>.</p>",
         tool("UEFI", UEFI_PAGES, {"virt": False, "secure": True, "boot": "win"}, icon="chip", look="firmware",
              buttons={"save": [{"if": {"virt": False}, "no": "Virtualisation is still off. Switch it on first."},
                                {"busy": "Restarting...", "go": "done", "say": "Settings saved."}]}),
         [on("virt"), press("save")],
         [is_("Virtualisation is on", "Switch on Intel Virtualization Technology.", "virt", True),
          check("did", "The setting has been saved", "Press Save and exit.", act="press", args={"id": "save"})],
         ["Switch on Intel Virtualization Technology.", "Press Save and exit."],
         "One switch, then save."),
    learn("The guest is slow", "<p>Close apps on the host that you do not need. Then shut down the guest and give it a little more memory or "
          "another processor, while leaving enough for the host.</p>"
          "<p>A green turtle icon in VirtualBox means that Windows' own virtual machine system, such as Hyper-V, is running underneath. That "
          "can slow guests. Do not switch off Windows security features to get rid of it.</p>"),
    learn("Setup finds no drive", "<p>Sometimes the list of drives in Setup is empty. The install stick may lack the <strong>storage driver</strong> "
          "for this PC. It is common with Intel processors from the 11th generation on.</p><!--term-->"
          "<p>Download the driver from the PC maker, unzip it onto a USB stick, then choose <strong>Load driver</strong> and "
          "<strong>Browse</strong>.</p>",
          terms=[term("Storage driver", "The software that lets Windows Setup see the drive.")]),
    learn("Windows is not activated", "<p><strong>Activation</strong> is Windows checking your licence. Open <strong>Settings</strong>, "
          "<strong>System</strong>, <strong>Activation</strong>. With a digital licence, after new hardware, choose <strong>Troubleshoot</strong>, "
          "then <strong>I changed hardware on this device recently</strong> and follow the steps. The edition must match the licence.</p><!--term-->",
          terms=[term("Activation", "Windows checking that your copy has a proper licence.")]),
    learn("The guest cannot run Windows 11", "<p>You may see a message that this PC can't run Windows 11, although it is a virtual one. Check the "
          "guest's settings. It needs at least 2 processors, 4 GB of memory and a 64 GB disk, with UEFI, Secure Boot and TPM 2.0. In Hyper-V, "
          "use Generation 2 and switch on <strong>Enable Trusted Platform Module</strong> under its security settings.</p>"),
    task("Your turn: match the fix", "<p>Sort each problem. Click, or tap, a card, then a box.</p>",
         board([("uefi", "UEFI setting"), ("size", "VM settings"), ("driver", "Load driver"), ("act", "Activation page")], [
             ("a", "Task Manager says Virtualization: Disabled", "uefi", "It is switched on in the UEFI settings."),
             ("b", "Guest has a 40 GB disk and Setup objects", "size", "Windows 11 needs at least 64 GB."),
             ("c", "Setup shows no drive at all", "driver", "A storage driver lets Setup see it."),
             ("d", "Windows says it is not activated", "act", "The licence is checked on that page."),
             ("e", "Guest crawls with only 4 GB", "size", "Give it more, if the host can spare it.")]),
         puts([("a", "uefi"), ("b", "size"), ("c", "driver"), ("d", "act"), ("e", "size")]),
         sorted_(),
         ["Put the Disabled card in UEFI setting.", "Put the 40 GB card in VM settings.", "Put the no drive card in Load driver.",
          "Put the not activated card in Activation page.", "Put the crawling card in VM settings."],
         "Think about where each thing is set."),
    quiz("Hyper-V is missing from the list of Windows features on Tess's PC. What is a likely reason?",
         ["The PC runs the Home edition of Windows", "The PC has too many photos saved on it", "The monitor is too small to show the list",
          "The PC has not been restarted this week"],
         "Hyper-V comes with Pro, Enterprise and Education. VirtualBox can be used on Home."),
    learn("What you know now", "<p>You have a first step for the common problems with guests and with Setup.</p>",
          remember=["Task Manager shows whether virtualisation is on.", "In UEFI, change only that one setting.",
                    "No drive in Setup often means a driver is needed.", "Check activation under Settings, System."]),
)

# ---------------------------------------------------------------- 6. Quiz and project
PROJECT_PAGES = vm_pages([
    {"h": "Testing tools", "when": {"state": "Running"}},
    {"switch": "Shared folder", "var": "share", "when": {"state": "Running"}},
    {"switch": "Shared clipboard", "var": "clip", "when": {"state": "Running"}},
    {"switch": "Network", "var": "net", "when": {"state": "Running"}},
    {"facts": [["Snapshot", "{snapword}"], ["Files on the guest desktop", "{files}"]], "when": {"state": "Running"}},
    {"warn": "The guest is broken. It shows error after error.", "when": {"broken": True}},
    {"button": "snap", "label": "Take snapshot", "when": {"state": "Running"}},
    {"button": "install", "label": "Install trial app", "when": {"state": "Running"}},
    {"button": "restore", "label": "Restore snapshot", "when": {"state": "Running"}}])
PROJECT_INSTALL = ([{"if": {d: True}, "no": "Close the doors first: switch off the shared folder, shared clipboard and network."}
                    for d in ("share", "clip", "net")] + SNAP_BUTTONS["install"])
PROJECT_START = [{"busy": "Starting...", "set": {"state": "Running"},
                  "say": "Windows was set up from the ISO. The guest now shows its desktop."}]

final = lesson("computer-3-section-4-quiz-and-project", "Section 4 Quiz and Project", "Test what you know, then run a safe test in a virtual machine.",
    quiz("Which word names the system that runs inside a virtual machine?",
         ["The guest, which lives in a window", "The host, which lives on the real PC", "The snapshot, which saves one moment",
          "The licence, which gives permission"],
         "The guest runs inside the VM. The host is the real PC."),
    quiz("Which guest size meets the smallest needs of Windows 11?",
         ["2 processors, 4 GB and a 64 GB disk", "1 processor, 4 GB and a 64 GB disk", "2 processors, 2 GB and a 64 GB disk",
          "2 processors, 4 GB and a 32 GB disk"],
         "All three must be met: 2 processors, 4 GB of memory and 64 GB of disk."),
    quiz("Tess restores a snapshot. What happens to a file made in the guest afterwards?",
         ["It is lost, as the guest's disk rolls back", "It moves to the desktop of the real host", "It is kept safe inside the snapshot",
          "It is copied into the host's Recycle Bin"],
         "Restoring returns the disk to the saved moment."),
    quiz("Ivan is about to start a clean install. What protects the files?",
         ["A backup elsewhere that has been checked", "A snapshot taken inside the old Windows", "A second partition on that same drive",
          "A list of the file names written on paper"],
         "Setup can wipe the whole drive, so the copy must be somewhere else and must open."),
    quiz("Setup shows no drive. What is a sensible thing to try?",
         ["Load the storage driver from the PC maker", "Delete the files on the install USB stick", "Change the keyboard language and go back",
          "Give the screen a higher resolution first"],
         "Setup may need the storage driver before it can see the drive."),
    task("Project: a safe test for Ivan", "<p>Ivan wants to try an unknown seed catalogue app. Build a safe place for it.</p>"
         + steps("Press <strong>New</strong>, fill in every setting and press <strong>Finish</strong>.",
                 "Press <strong>Start</strong>.",
                 "Switch off <strong>Shared folder</strong>, <strong>Shared clipboard</strong> and <strong>Network</strong>.",
                 "Press <strong>Take snapshot</strong>.",
                 "Press <strong>Install trial app</strong>, then <strong>Restore snapshot</strong>."),
         tool("VM program", PROJECT_PAGES, {**VM_VARS, **SNAP_VARS, "share": True, "clip": True, "net": True}, icon="screen",
              buttons={**VM_BUTTONS, "start": PROJECT_START, "snap": SNAP_BUTTONS["snap"], "install": PROJECT_INSTALL, "restore": SNAP_BUTTONS["restore"]}),
         vm_do("Seed test") + [on("share", False), on("clip", False), on("net", False), press("snap"), press("install"), press("restore")],
         [is_("The guest is made and running", "Press New, fill in the settings, then Finish and Start.", "state", "Running"),
          is_("The shared folder is off", "Switch off Shared folder.", "share", False),
          is_("The shared clipboard is off", "Switch off Shared clipboard.", "clip", False),
          is_("The guest's network is off", "Switch off Network.", "net", False),
          is_("A snapshot was taken before the test", "Press Take snapshot.", "snap", True),
          is_("The guest has been rolled back", "Install the trial app, then press Restore snapshot.", "restored", True)],
         ["Press New.", "Type a VM Name and press Save.", "Choose the Microsoft ISO, 4 GB, 2 processors and 64 GB.",
          "Switch on Use EFI, press Finish, then Start.", "Switch off Shared folder, Shared clipboard and Network.", "Press Take snapshot.",
          "Press Install trial app.", "Press Restore snapshot."],
         "Build, close the doors, save the moment, then test.", project=True),
    learn("What you know now", "<p>You can build a guest, test inside it with care and plan a clean install. To go further with Windows tools, try "
          "the <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a>.</p>",
          remember=["A VM is a place to practise.", "Snapshot first, and keep real backups.", "Close the doors for risky tests.",
                    "Check the backup and the drive before Setup."]),
)

L = [what, make, snaps, install, trouble, final]

if __name__ == "__main__":
    write(4, L)
