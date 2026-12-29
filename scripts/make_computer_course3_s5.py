"""Computer Essentials Advanced, Section 5: Portable Systems on USB. See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section: drawn by computer_diagrams3_s5.py.
ADULT = "If the PC is not yours, work with an adult."


def tool(title, icon, variables, pages, buttons=None, **more):
    """A step's "win" for the tool activity. The first page is the start."""
    return {"lab": "tool", "title": title, "icon": icon, "vars": variables, "start": next(iter(pages)), "pages": pages, "buttons": buttons or {}, **more}


def button(id, label, primary=False, **more):
    return {"button": id, "label": label, **({"primary": True} if primary else {}), **more}


def press(*ids):
    return [("press", {"id": i}) for i in ids]


def choose(var, to):
    return ("choose", {"var": var, "to": to})


def pick(var, to):
    return ("pick", {"var": var, "to": to})


def done(what, value, label, fail):
    return check("is", label, fail, what="v." + what, is_=value)


def typed(*lines):
    return [("type", {"line": t}) for t in lines]


def disks(stick):
    """Disk 0 is the PC, Disk 1 the backup drive, Disk 2 the USB stick."""
    return [{"n": 0, "gb": 238, "name": "the PC's own drive", "boot": True, "parts": [{"fs": "NTFS", "label": "Windows", "letter": "C", "gb": 237}]},
            {"n": 1, "gb": 931, "name": "the backup drive", "parts": [{"fs": "NTFS", "label": "Backups", "letter": "E", "gb": 931}]},
            {"n": 2, "gb": 29, "name": "the USB stick", "parts": [stick]}]


# ---------------------------------------------------------------- 1. How a PC boots
BOOT = tool("Boot menu", "power", {"started": ""}, {
    "main": {"title": "Choose what to start from", "body": [
        {"p": "Ivan's USB stick is plugged in. Start from it this one time."},
        {"tiles": [{"button": "win", "label": "Windows Boot Manager", "icon": "drive"}, {"button": "uefi", "label": "UEFI: USB Drive", "icon": "drive"},
                   {"button": "bios", "label": "BIOS: USB Drive", "icon": "drive"}]},
        {"link": "Firmware settings: boot order", "go": "order"},
        {"note": "The PC is starting from the USB stick. The boot order has not changed.", "when": {"started": "usb"}}]},
    "order": {"title": "Boot order", "body": [
        {"facts": [["1st", "Windows Boot Manager"], ["2nd", "USB Drive"]]},
        button("first", "Move USB to the top and save"), {"link": "Back to the boot menu", "go": "main"}]}},
    {"win": [{"no": "That starts Windows from the PC's own drive, not from the stick."}],
     "bios": [{"no": "BIOS is the old way. This modern PC uses UEFI, so pick the UEFI entry."}],
     "first": [{"no": "That changes every start from now on. For one go, go back to the boot menu."}],
     "uefi": [{"set": {"started": "usb"}, "busy": "Starting...", "say": "Starting from the USB stick, this once."}]}, look="firmware")

boots = lesson("how-a-pc-boots", "How a PC Boots", "See what happens between the power button and Windows, and pick a USB stick once.",
    learn("From button to Windows", "<p>Starting a PC is called <strong>booting</strong>. First, a small program stored on the motherboard "
          "wakes up and checks the parts. It is called the <strong>firmware</strong>. Then it looks for a drive that holds a system to start, "
          "and hands over to it.</p><!--term--><!--term-->"
          "<p>On a normal day that drive is the one inside the PC. A USB stick can take its place, which is how repairs and installs work.</p>",
          terms=[term("Booting", "Starting a PC, from power on until the system is ready."),
                 term("Firmware", "A program on the motherboard that runs first and starts the system.")],
          image=pic("boot-chain.svg", "Four steps in a column: power button, firmware, a drive and then Windows.")),
    learn("Boot order and boot menu", "<p>The firmware keeps a list of places to try, in turn. This list is the <strong>boot order</strong>. "
          "A <strong>boot menu</strong> lets you pick a place for one start only, and leaves the list alone.</p><!--term-->"
          "<p>To open it, tap a key again and again just after power on. It is often F12, but makers differ: it may be Esc, Delete, F1, F2, "
          "F10 or F11. Tablets use the volume buttons.</p>",
          terms=[term("Boot menu", "A list shown at start-up for choosing where to boot from, this time.")]),
    learn("UEFI and BIOS, GPT and MBR", "<p>Modern firmware is called <strong>UEFI</strong>. The older kind is called BIOS. A disk also needs a "
          "way to record its partitions. <strong>GPT</strong> is the newer way and goes with UEFI. <strong>MBR</strong> is the older way and "
          "goes with BIOS.</p><!--term-->"
          "<p>Windows keeps booting the same way it was installed. A menu entry starting with UEFI is the one to pick on a modern PC.</p>",
          terms=[term("GPT and MBR", "Two ways of recording the partitions on a disk. GPT goes with UEFI, MBR with BIOS.")],
          image=pic("gpt-and-mbr.svg", "Two pairs: UEFI firmware goes with GPT, and BIOS goes with MBR.")),
    learn("A look before you change", warn("Changing firmware settings can stop a PC from starting. Back up and have the recovery key ready. " + ADULT)
          + "<p>Choosing from the boot menu once is the gentle option. To reach the settings from Windows, hold Shift while you choose "
          "<strong>Restart</strong>, then pick <strong>Troubleshoot</strong>, <strong>Advanced options</strong> and <strong>UEFI Firmware "
          "settings</strong>.</p>"),
    task("Your turn: start from the stick once", "<p>Ivan wants to start from a USB stick just this time. On the boot menu, choose "
         "<strong>UEFI: USB Drive</strong>. Do not change the boot order.</p>",
         BOOT, press("uefi"),
         [done("started", "usb", "The PC starts from the stick this one time", "Go to the boot menu and choose the UEFI entry for the USB drive.")],
         ["Choose UEFI: USB Drive."], "One entry starts with the newer firmware's name."),
    fill("Complete the start-up facts.",
         ["The [[firmware]] is the first program to run.", "The [[boot menu]] picks a drive for one start.", "GPT goes with [[UEFI]]."],
         ["Recycle Bin", "desktop", "MBR"],
         "Firmware first, the boot menu for one go, and GPT with UEFI."),
    quiz("Ivan wants to use a repair stick once, then start Windows as usual. What is the best choice?",
         ["Pick the stick from the boot menu", "Move the stick to the top of the boot order",
          "Delete the Windows entry from the list", "Switch the firmware to the old BIOS way"],
         "The boot menu works for one start and leaves the settings as they were."),
    learn("What you know now", "<p>You can describe how a PC starts and choose a USB stick from the boot menu.</p>",
          remember=["Firmware runs first and finds a system.", "The boot menu is for one start.", "UEFI goes with GPT, BIOS with MBR."]),
)

# ---------------------------------------------------------------- 2. Prepare a USB stick
PREP = {"lab": "term", "title": "Administrator: Command Prompt", "prompt": "C:\\Windows\\System32>", "disks": disks({"fs": "exFAT", "label": "OLDSTUFF", "letter": "F", "gb": 29}),
        "words": ["diskpart", "list disk", "select disk 2", "clean", "create partition primary", "format fs=fat32 quick", "assign letter=V", "exit"],
        "commands": [], "tips": [{"like": "^(list|select|clean|format|assign|create)", "tip": "Type diskpart first. These words work inside it."}]}
PREP_CMDS = ["diskpart", "list disk", "select disk 2", "clean", "create partition primary", "format fs=fat32 quick", "assign letter=V", "exit"]

stick = lesson("prepare-a-usb-stick", "Prepare a USB Stick", "Use DiskPart to wipe the right stick and give it a FAT32 partition.",
    learn("What DiskPart is", "<p><strong>DiskPart</strong> is a Windows tool for disks and partitions, worked by typing. Open Command Prompt "
          "or Terminal as administrator and type <code>diskpart</code>. The prompt changes to <code>DISKPART&gt;</code>.</p><!--term-->"
          "<p>It can erase any disk you point it at, including your backups. It does not ask twice.</p>",
          terms=[term("DiskPart", "A typed Windows tool that changes disks and partitions.")]),
    learn("The wrong disk is the danger", warn("The <code>clean</code> command removes a disk's partition information. Treat it as having no "
          "undo. Back up first, unplug other USB drives, and check the size twice. " + ADULT)
          + "<p>Run <code>list disk</code> and match the size. Disk 0 is often the Windows disk. On a real PC, <code>detail disk</code> also "
          "shows the model. If you are not sure, type <code>exit</code>.</p>",
          image=pic("which-disk.svg", "Three disks by size: the PC's drive, a large backup drive and a small stick marked with a tick.")),
    learn("The order of commands", steps("<code>list disk</code>", "<code>select disk 2</code> (use your number)", "<code>clean</code>",
          "<code>create partition primary</code>", "<code>format fs=fat32 quick</code>", "<code>assign letter=V</code>", "<code>exit</code>")
          + "<p>A <strong>primary partition</strong> is a normal slice of a disk. <code>assign</code> gives it a drive letter so that Windows "
          "can show it. Older BIOS PCs also need the partition marked <code>active</code>. UEFI PCs do not.</p><!--term-->",
          terms=[term("Primary partition", "A normal section of a disk that can hold files or a system.")]),
    learn("Why FAT32?", "<p><strong>FAT32</strong> is a simple way to lay out files. A FAT32 stick can boot both UEFI and BIOS PCs. Its "
          "limit: one file cannot be larger than 4 GB.</p><!--term-->"
          "<p>Up-to-date Windows 11 can make large FAT32 partitions by command. Older or not yet updated PCs stop at 32 GB. If yours refuses, "
          "make a smaller one with <code>create partition primary size=32000</code>.</p>",
          terms=[term("FAT32", "A simple file system that many devices can read, with a 4 GB limit for each file.")]),
    task("Your turn: prepare Ivan's stick", "<p>Ivan's 29 GB stick needs a clean start. His backup drive is also plugged in, so be careful. "
         "Type <code>diskpart</code>, then list the disks. Choose the stick, clean it, make a primary partition, format it as FAT32, give it "
         "the letter <strong>V</strong> and exit.</p>",
         PREP, typed(*PREP_CMDS),
         [check("is", "The stick has a FAT32 partition", "Select the 29 GB disk, then clean, create a partition and format it with fs=fat32.",
                what="disks.2.parts.0.fs", is_="FAT32"),
          check("is", "The stick has the letter V", "With the stick selected, type assign letter=V.", what="disks.2.parts.0.letter", is_="V"),
          check("is", "The backup drive still has its files", "The backup drive was wiped. Press Start again and pick the disk by its size.",
                what="disks.1.parts.0.fs", is_="NTFS", given=True),
          check("is", "You have left DiskPart", "Type exit to leave DiskPart.", what="ran", has="exit")],
         ["Type diskpart.", "Type list disk.", "Type select disk 2.", "Type clean.", "Type create partition primary.",
          "Type format fs=fat32 quick.", "Type assign letter=V.", "Type exit."],
         "The stick is the smallest disk in the list."),
    quiz("DiskPart shows disks of 238 GB, 931 GB and 29 GB. You want to wipe a 32 GB stick. Which one is it?",
         ["The 29 GB disk, the only one close in size", "The 238 GB disk, as it is listed first",
          "The 931 GB disk, as it has the most room", "Any of them, because clean can be undone"],
         "A 32 GB stick shows a little less than 32. Match the size and check again before you clean."),
    learn("What you know now", "<p>You can pick the right disk, clean it and give it a FAT32 partition with a letter.</p>",
          remember=["Back up and unplug other drives first.", "Match the size before clean.", "FAT32 holds files up to 4 GB."]),
)

# ---------------------------------------------------------------- 3. A Windows install USB
MEDIA = tool("Create Windows 11 Installation Media", "drive", {"got": False, "drive": "", "made": False}, {
    "main": {"title": "Create Windows 11 Installation Media", "body": [
        {"p": "This practice page stands for Microsoft's download page for Windows 11."},
        button("official", "Download the media creation tool", True), button("other", "Download from a free file site")]},
    "tool": {"title": "Media creation tool", "body": [
        {"p": "Choose the blank USB stick. Everything on it will be deleted."},
        {"table": ["Drive", "Size"], "pick": "drive", "rows": [{"id": "e", "cells": ["E: Backups", "931 GB"]}, {"id": "f", "cells": ["F: USB stick", "29 GB"]}]},
        button("make", "Make the USB stick", True),
        {"note": "The Windows 11 install stick is ready.", "when": {"made": True}}]}},
    {"official": [{"set": {"got": True}, "go": "tool", "say": "Downloaded from Microsoft, and opened."}],
     "other": [{"no": "A copy from an unknown site may have been changed. Get it from Microsoft."}],
     "make": [{"if": {"drive": ""}, "no": "Choose a drive first."},
              {"if": {"drive": "e"}, "no": "That is the backup drive. Making the stick would delete its files."},
              {"set": {"made": True}, "busy": "Creating...", "say": "Finished."}]})

SPLIT = {"lab": "term", "title": "Administrator: Command Prompt", "prompt": "C:\\Windows\\System32>", "vars": {"copied": False, "split": False},
         "intro": ["D: is the opened ISO file.", "E: is the FAT32 stick.", "D:\\sources\\install.wim is over 4 GB."],
         "words": ["robocopy D: E:", "/s /max:3800000000", "Dism /Split-Image", "/ImageFile:D:\\sources\\install.wim", "/SWMFile:E:\\sources\\install.swm", "/FileSize:3800"],
         "commands": [
             {"like": r"^robocopy d:\\? e:\\? (?=.*/s\b)(?=.*/max:3800000000\b)(?:/(?:s|max:3800000000) ?){2}$",
              "cases": [{"set": {"copied": True}, "out": ["Copy finished. install.wim was skipped."]}]},
             {"like": r"^robocopy d:\\? e:\\? /s$", "cases": [{"bad": True, "out": ["(install.wim is too large for FAT32)"],
                                                              "tip": "Add /max:3800000000 so that the big file is left out."}]},
             {"like": r"^dism /split-image (?=.*/imagefile:d:\\sources\\install\.wim)(?=.*/swmfile:e:\\sources\\install\.swm)(?=.*/filesize:3800\b)(?:/\S+ ?){3}$",
              "cases": [{"if": {"copied": False}, "bad": True, "out": ["(E:\\sources is not there yet)"], "tip": "Copy the other files with robocopy first."},
                        {"set": {"split": True}, "out": ["install.wim was split into .swm files", "in E:\\sources."]}]}],
         "tips": [{"like": "robocopy", "tip": "Copy from D: to E:, then add /s and /max:3800000000."},
                  {"like": "dism", "tip": "Dism needs /Split-Image, then /ImageFile, /SWMFile and /FileSize:3800."}]}
ROBO = "robocopy D: E: /s /max:3800000000"
DISM = "Dism /Split-Image /ImageFile:D:\\sources\\install.wim /SWMFile:E:\\sources\\install.swm /FileSize:3800"

install = lesson("a-windows-install-usb", "A Windows Install USB", "Make a stick that installs Windows, with Microsoft's tool or by hand.",
    learn("The easy way", "<p>Microsoft offers a <strong>media creation tool</strong>. Look for <strong>Create Windows 11 Installation Media"
          "</strong> on Microsoft's download page for Windows 11. You need a blank stick of at least 8 GB, and everything on it is deleted."
          "</p><!--term-->"
          "<p>The tool makes sticks for ordinary 64-bit Intel and AMD PCs, not for Arm PCs.</p>",
          terms=[term("Installation media", "A USB stick or disc that can install Windows.")]),
    task("Your turn: use the tool", warn("Making the stick deletes everything on it. Check the drive before you press the button.")
         + "<p>Press <strong>Download the media creation tool</strong>. In the tool, pick <strong>F: USB stick</strong>, then press "
         "<strong>Make the USB stick</strong>. The real screens may use different words.</p>",
         MEDIA, press("official") + [pick("drive", "f")] + press("make"),
         [done("got", True, "The tool came from Microsoft", "Press Download the media creation tool."),
          done("made", True, "The install stick is made", "Pick the blank stick, then press Make the USB stick.")],
         ["Press Download the media creation tool.", "Pick F: USB stick.", "Press Make the USB stick."],
         "The stick to use is the blank one, not the drive with your backups."),
    learn("The ISO file", "<p>Windows also comes as an <strong>ISO</strong>, one file that holds a whole disc. To make a stick by hand, format it "
          "FAT32, open (mount) the ISO so that it gets a drive letter, and copy its contents to the stick.</p><!--term-->"
          "<p>There is a catch. The file <code>install.wim</code> is often larger than 4 GB, and FAT32 cannot hold it.</p>",
          terms=[term("ISO", "A single file that holds an exact copy of a disc.")]),
    learn("Split the big file", "<p>The fix takes two commands, run as administrator. Here D: is the opened ISO and E: is the stick; check your "
          "own letters. First, copy every file except the big one:</p><p><code>" + ROBO + "</code></p>"
          "<p>Then use the tool <strong>DISM</strong> to cut the image into parts of 3800 MB:</p><p><code>Dism /Split-Image</code> "
          "<code>/ImageFile:D:\\<wbr>sources\\<wbr>install.wim</code> <code>/SWMFile:E:\\<wbr>sources\\<wbr>install.swm</code> <code>/FileSize:3800</code></p><!--term-->",
          terms=[term("DISM", "A Windows command tool that works on Windows image files.")],
          image=pic("big-image-split.svg", "A large image file is cut into two smaller parts that go onto a USB stick.")),
    task("Your turn: split it for Tess", warn("Copying to the wrong letter can overwrite files. Check which letter is the stick.")
         + "<p>Tess has opened the ISO as D: and the stick is E:. Run the <code>robocopy</code> command, then the <code>Dism</code> command. "
         "Type them, or tap the pieces in order.</p>",
         SPLIT, typed(ROBO, DISM),
         [done("copied", True, "The smaller files are on the stick", "Run robocopy from D: to E: with /s and /max:3800000000."),
          done("split", True, "The big image is on the stick in parts", "Run Dism /Split-Image with the image file, the new file and the file size.")],
         ["Type " + ROBO + ".", "Type the Dism command with /FileSize:3800."],
         "Copy the rest first, then split the image."),
    quiz("Why does the by-hand method split install.wim?",
         ["It is too large to be one file on FAT32", "It is too old to be read from a USB stick",
          "It is locked until Setup has been run once", "It is too small to fill a whole partition"],
         "One FAT32 file cannot be larger than 4 GB."),
    learn("What you know now", "<p>You can make a Windows install stick with Microsoft's tool, and you know how the by-hand way handles the big "
          "file.</p>",
          remember=["The stick is erased.", "Get the tool from Microsoft.", "FAT32 files stop at 4 GB."]),
)

# ---------------------------------------------------------------- 4. Windows PE
PE = {"lab": "term", "title": "Administrator: Deployment and Imaging Tools Environment", "prompt": "C:\\Tools>", "vars": {"copied": False, "made": False},
      "intro": ["P: is the blank stick.", "E: is the backup drive."],
      "words": ["copype", "amd64", "C:\\WinPE_amd64", "MakeWinPEMedia /UFD", "C:\\WinPE_amd64 E:", "C:\\WinPE_amd64 P:"],
      "commands": [
          {"like": r"^copype amd64 c:\\winpe_amd64\\?$",
           "cases": [{"if": {"copied": True}, "bad": True, "out": ["(that folder is already there)"], "tip": "Now make the stick."},
                     {"set": {"copied": True}, "out": ["Windows PE files copied to C:\\WinPE_amd64"]}]},
          {"like": r"^makewinpemedia /ufd c:\\winpe_amd64\\? p:$",
           "cases": [{"if": {"copied": False}, "bad": True, "out": ["(there is no working folder yet)"], "tip": "Run copype first."},
                     {"set": {"made": True}, "out": ["P: was formatted and Windows PE was copied to it."]}]},
          {"like": r"^makewinpemedia /ufd c:\\winpe_amd64\\? [a-oq-z]:$",
           "cases": [{"bad": True, "out": ["(stopped by the practice window)"], "tip": "That would erase a drive that is not the blank stick. Use P:."}]}],
      "tips": [{"like": "copype", "tip": "Type copype, then amd64, then C:\\WinPE_amd64."},
               {"like": "makewinpe", "tip": "Type MakeWinPEMedia /UFD, the folder, then the letter of the blank stick."}]}
PE1 = "copype amd64 C:\\WinPE_amd64"
PE2 = "MakeWinPEMedia /UFD C:\\WinPE_amd64 P:"

winpe = lesson("windows-pe", "Windows PE", "Meet the small Windows used for installing and repairing, and build a stick of it.",
    learn("A small Windows for repairs", "<p><strong>Windows PE</strong> is a small system that runs from a stick. People use it to install and "
          "repair Windows: to set up partitions, copy or apply Windows images, fix a Windows that is not running and rescue files.</p><!--term-->"
          "<p>It needs at least 512 MB of memory. You mostly type commands in it.</p>",
          terms=[term("Windows PE", "A small version of Windows for installing and repairing.")],
          image=pic("windows-pe.svg", "A USB stick with a spanner beside a PC that needs repair.")),
    learn("What it is not", "<p>Windows PE is not a system for daily use. It restarts by itself after 240 hours of use. Changes you make, such "
          "as added drivers or drive letters, vanish at the restart.</p>"
          "<p>It cannot join a work network's domain, accept Remote Desktop or run <code>.msi</code> installers.</p>"),
    learn("Getting the tools", "<p>You need two free downloads from Microsoft: the <strong>Windows ADK</strong> and the separate <strong>Windows PE "
          "add-on</strong>. Then open <strong>Deployment and Imaging Tools Environment</strong> as administrator.</p><!--term-->"
          "<p><code>copype</code> makes a working folder of Windows PE files. <code>MakeWinPEMedia</code> writes that folder to a stick.</p>",
          terms=[term("Windows ADK", "Microsoft's set of tools for setting up and deploying Windows.")]),
    learn("Before the second command", warn("<code>MakeWinPEMedia /UFD</code> reformats the drive letter you give it, and erases it. Check the "
          "letter in File Explorer and back up first. " + ADULT)
          + "<p>The two commands, with <code>amd64</code> meaning 64-bit Intel or AMD:</p><p><code>" + PE1 + "</code></p><p><code>" + PE2 + "</code></p>"),
    task("Your turn: build a rescue stick", "<p>Tess wants a rescue stick. The blank stick is <strong>P:</strong> and the backup drive is "
         "<strong>E:</strong>. Run <code>copype</code> for <code>C:\\WinPE_amd64</code>, then <code>MakeWinPEMedia</code> to write it to the "
         "stick.</p>",
         PE, typed(PE1, PE2),
         [done("copied", True, "The working folder is made", "Run copype amd64 C:\\WinPE_amd64."),
          done("made", True, "Windows PE is on the blank stick", "Run MakeWinPEMedia /UFD with the folder and P:.")],
         ["Type " + PE1 + ".", "Type " + PE2 + "."],
         "Folder first, then the stick."),
    quiz("Ivan installs a driver while running Windows PE, then restarts. What happens to the driver?",
         ["It is gone, as changes do not stay", "It moves to the PC's own Windows",
          "It is saved on the stick for next time", "It waits in the Recycle Bin for Ivan"],
         "Windows PE forgets changes at each restart."),
    learn("What you know now", "<p>You know what Windows PE is for and how a stick of it is built.</p>",
          remember=["It is for installing and repair.", "Changes vanish at restart.", "MakeWinPEMedia erases the drive you name."]),
)

# ---------------------------------------------------------------- 5. A Linux live USB
PUB = "3b7e19d4c0a85f62e1d7b49a0c36f8125ad94e07bb6c2f13890d5ea47c1f6b28"
OTHER = "3b7e19d4c0a85f62e1d7b49a0c36f8125ad94e07bb6c2913890d5ea47c1f6b28"


def hashrun(name, value, var):
    return {"like": rf"^certutil -hashfile (\.\\)?{name}\.iso sha256$",
            "cases": [*([{"if": {"gone": True}, "bad": True, "out": ["(the file is not there any more)"]}] if name == "first" else []),
                      {"set": {var: True}, "out": [f"SHA256 hash of {name}.iso:", value, "CertUtil: -hashfile command completed."]}]}


HASH = {"lab": "term", "title": "Command Prompt", "prompt": "C:\\Users\\Tess\\Downloads>", "vars": {"a": False, "b": False, "gone": False},
        "intro": ["Published SHA256 value:", PUB],
        "words": ["certutil -hashfile", "first.iso", "second.iso", "SHA256", "del"],
        "commands": [hashrun("first", OTHER, "a"), hashrun("second", PUB, "b"),
                     {"like": r"^del (\.\\)?first\.iso$", "cases": [{"if": [{"a": False}, {"b": False}], "bad": True, "out": ["(not yet)"], "tip": "Check both files first."},
                                                                    {"set": {"gone": True}, "out": ["first.iso deleted."]}]},
                     {"like": r"^del (\.\\)?second\.iso$", "cases": [{"bad": True, "out": ["(stopped by the practice window)"], "tip": "Compare the values again. That file is the good one."}]},
                     {"like": r"^certutil -hashfile \S+$", "cases": [{"bad": True, "out": ["(that would give another kind of value)"], "tip": "Add a space and SHA256."}]}],
        "tips": [{"like": "certutil", "tip": "Type certutil -hashfile, the file name, then SHA256."}]}
HASH1, HASH2 = "certutil -hashfile first.iso SHA256", "certutil -hashfile second.iso SHA256"

RUFUS = tool("Rufus", "drive", {"device": "", "iso": "", "mode": "", "ready": False, "closed": False}, {
    "main": {"title": "Drive Properties", "body": [
        {"choice": "Device", "var": "device", "options": [["backup", "E: Backups (931 GB)"], ["stick", "F: USB stick (29 GB)"]]},
        {"p": "Boot selection: {iso}"},
        button("select", "SELECT"), button("start", "START", True)]},
    "files": {"title": "Open a file", "body": [
        {"choice": "Pick the ISO", "var": "iso", "options": [["ubuntu.iso (checked)", "ubuntu.iso (checked)"], ["failed.iso (did not match)", "failed.iso (did not match)"]],
         "cases": [{"if": {"to": "failed.iso (did not match)"}, "no": "That file failed the check. Use the one that matched."}]},
        {"link": "Back to Rufus", "go": "main"}]},
    "mode": {"title": "How should the image be written?", "body": [
        {"choice": "Choose a mode", "var": "mode", "options": [["iso", "Write in ISO Image mode"], ["dd", "Write in DD Image mode"]],
         "cases": [{"if": {"to": "dd"}, "no": "Keep the suggested choice, ISO Image mode."}]},
        button("next", "OK", True)]},
    "warn": {"title": "Warning", "body": [{"warn": "All data on the chosen device will be destroyed."}, button("ok", "OK", True)]},
    "done": {"title": "Drive Properties", "body": [{"facts": [["Status", "READY"]]}, button("close", "CLOSE", True),
                                                  {"note": "Rufus is closed. The live stick is made.", "when": {"closed": True}}]}},
    {"select": [{"go": "files"}],
     "start": [{"if": {"device": ""}, "no": "Choose the stick under Device first."},
               {"if": {"device": "backup"}, "no": "That is the backup drive. Starting would erase it."},
               {"if": {"iso": ""}, "no": "Press SELECT and pick the ISO first."}, {"go": "mode"}],
     "next": [{"if": {"mode": ""}, "no": "Choose a mode first."}, {"go": "warn"}],
     "ok": [{"set": {"ready": True}, "go": "done", "busy": "Writing...", "say": "READY. On a real PC this takes about 10 minutes."}],
     "close": [{"set": {"closed": True}, "say": "Closed."}]})

linux = lesson("a-linux-live-usb", "A Linux Live USB", "Check a download, make a live stick and try Linux without installing it.",
    learn("Linux from a stick", "<p><strong>Linux</strong> is a free family of operating systems. <strong>Ubuntu</strong> is one example. A "
          "<strong>live USB</strong> starts it from the stick, so you can look around while Windows stays on the PC's drive.</p><!--term-->"
          "<p>Download the ISO file only from the maker's own website. Ubuntu's file is about 6 GB, and a stick of 8 GB or more is a good "
          "choice.</p>",
          terms=[term("Live USB", "A stick that runs a system without installing it on the PC.")],
          image=pic("run-from-usb.svg", "A laptop running from a USB stick while its own drive stays untouched.")),
    learn("Check the download", "<p>A download can break or be tampered with. The maker publishes a <strong>hash</strong>, a long value worked "
          "out from the file, in a file called <code>SHA256SUMS</code> beside the ISO. Work out your own:</p><!--term-->"
          "<p><code>certutil -hashfile</code> <code>file.iso SHA256</code></p>"
          "<p>Use your real file name. Compare the whole value. If even one character differs, delete the file and download it again.</p>",
          terms=[term("Hash", "A long value worked out from a file. A changed file gives a different value.")],
          image=pic("compare-hash.svg", "Two long values side by side, a published one and yours, with one character different.")),
    task("Your turn: which download is good?", warn("<code>del</code> does not use the Recycle Bin. Check the file name first.")
         + "<p>Tess downloaded the file twice. Run <code>certutil</code> with SHA256 on "
         "<strong>first.iso</strong> and on <strong>second.iso</strong>. Compare each value with the published one, then <code>del</code> the "
         "one that does not match.</p>",
         HASH, typed(HASH1, HASH2, "del first.iso"),
         [done("a", True, "first.iso has been checked", "Run certutil on first.iso with SHA256."),
          done("b", True, "second.iso has been checked", "Run certutil on second.iso with SHA256."),
          done("gone", True, "The bad download is deleted", "Find the value that differs from the published one, then del that file.")],
         ["Type " + HASH1 + ".", "Type " + HASH2 + ".", "Type del first.iso."],
         "Look closely past the first few characters."),
    learn("Make the stick", "<p>Ubuntu's guide for Windows uses a free tool called <strong>Rufus</strong>, from rufus.ie. Check <strong>Device"
          "</strong>, press <strong>SELECT</strong> and pick the ISO, then press <strong>START</strong>. Keep <strong>Write in ISO Image mode"
          "</strong>, press <strong>OK</strong> to the warning, wait for <strong>READY</strong> and press <strong>CLOSE</strong>.</p>"
          "<p>If the button says DOWNLOAD, switch it to SELECT with the small arrow.</p>"),
    task("Your turn: write the stick", warn("Rufus erases the chosen device. Check the letter and size.")
         + "<p>Choose <strong>F: USB stick</strong>, press <strong>SELECT</strong> and pick <strong>ubuntu.iso (checked)</strong>. Press <strong>Back to Rufus</strong>, "
         "then <strong>START</strong>, choose <strong>Write in ISO Image mode</strong>, press <strong>OK</strong>, <strong>OK</strong> again and "
         "then <strong>CLOSE</strong>.</p>",
         RUFUS, [choose("device", "stick")] + press("select") + [choose("iso", "ubuntu.iso (checked)"), ("go", {"page": "main"})] + press("start") + [choose("mode", "iso")] + press("next", "ok", "close"),
         [done("ready", True, "The stick is written", "Choose the stick, pick the checked ISO, press START and confirm."),
          done("closed", True, "Rufus is closed", "When the status shows READY, press CLOSE.")],
         ["Choose F: USB stick.", "Press SELECT.", "Pick ubuntu.iso (checked).", "Press Back to Rufus.", "Press START.",
          "Choose Write in ISO Image mode.", "Press OK.", "Press OK again.", "Press CLOSE."],
         "Pick the device first, then the file."),
    learn("Try, do not install", warn("Installing over Windows is a trap: it can erase the whole disk and your files with it. Choose <strong>Try "
          "Ubuntu</strong>, and do not start the installer.")
          + "<p>Boot from the stick with the boot menu and pick <strong>Try Ubuntu</strong>. It runs without changing the PC. Installing "
          "beside Windows needs more care, and an encrypted drive blocks a safe install.</p>"),
    quiz("Your hash differs from the published one in a single character. What should you do?",
         ["Delete the file and download it again", "Use it, because one character is tiny",
          "Rename the file to match the published one", "Run certutil until the value changes"],
         "A different value means a different file."),
    learn("What you know now", "<p>You can check a download, make a live stick and try Linux without installing.</p>",
          remember=["Compare the whole hash.", "Rufus erases the chosen stick.", "Try, do not install over Windows."]),
)

# ---------------------------------------------------------------- 6. It will not boot
SMALL = {"lab": "term", "title": "Administrator: Command Prompt", "prompt": "C:\\Windows\\System32>", "disks": disks({"fs": "FAT32", "label": "BOOT", "letter": "F", "gb": 1}),
         "words": ["diskpart", "list disk", "select disk 2", "clean", "create partition primary", "format fs=exfat quick", "assign", "exit"], "commands": []}
SMALL_CMDS = ["diskpart", "list disk", "select disk 2", "clean", "create partition primary", "format fs=exfat quick", "assign", "exit"]

trouble = lesson("will-it-boot", "Something Went Wrong? It Will Not Boot", "Work out why a stick does not start a PC, and get a stick back to normal.",
    learn("The stick is ignored", "<p>If Windows starts as usual, open the boot menu and choose the stick there. If you see two entries, pick the "
          "one marked <strong>UEFI</strong>. If there is no entry at all, try another USB port or another stick. A port straight on the PC is worth a try.</p>"),
    learn("Made the wrong way", "<p>A stick set up for the old BIOS way may fail on a UEFI PC. In Rufus, make it again with partition scheme "
          "<strong>GPT</strong> and target system <strong>UEFI (non CSM)</strong>.</p>"
          "<p>For Windows or Windows PE media that UEFI does not find, look for a <strong>boot from file</strong> option and choose "
          "<code>\\EFI\\BOOT\\<wbr>BOOTX64.EFI</code>.</p><!--term-->"
          "<p>Do not turn off <strong>Secure Boot</strong> casually; it helps block unsafe start-up programs.</p>",
          terms=[term("Boot from file", "A firmware option to start a chosen boot file by its name.")]),
    learn("You cleaned the wrong disk", warn("Stop. Write nothing to that disk. Do not make or format partitions on it.")
          + "<p>Restore from your backup, or ask a data recovery specialist. There is no promise that the files can come back, which is why the "
          "backup comes first.</p>"),
    task("Your turn: what would you try?", "<p>Click, or tap, a card, then the box that fits.</p>",
         {"lab": "match",
          "boxes": [{"id": "menu", "label": "Use the boot menu"}, {"id": "again", "label": "Make the stick again"}, {"id": "stop", "label": "Stop and get help"}],
          "cards": [{"id": "ignore", "label": "Windows starts, not the stick", "box": "menu", "why": "Choose the stick from the boot menu."},
                    {"id": "two", "label": "Two entries for one stick", "box": "menu", "why": "In the boot menu, pick the UEFI entry."},
                    {"id": "bios", "label": "Made for BIOS, PC uses UEFI", "box": "again", "why": "Make it again for GPT and UEFI."},
                    {"id": "hash", "label": "ISO hash did not match", "box": "again", "why": "Download again, check, then write the stick."},
                    {"id": "wrong", "label": "Cleaned the backup drive", "box": "stop", "why": "Write nothing to it and ask for help."}]},
         [("put", {"card": c, "box": b}) for c, b in [("ignore", "menu"), ("two", "menu"), ("bios", "again"), ("hash", "again"), ("wrong", "stop")]],
         [check("is", "Every card is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
         ["Put Windows starts and Two entries in Use the boot menu.", "Put Made for BIOS and ISO hash in Make the stick again.",
          "Put Cleaned the backup drive in Stop and get help."],
         "Is it the choice, the stick or your files that went wrong?"),
    learn("The stick looks tiny", "<p>After being used for starting a system, a stick may show only a small size, because only a small partition "
          "is left in view. To use the whole stick again, save anything you need, then clean it, make one partition and format it as "
          "<strong>exFAT</strong>.</p><!--term-->"
          "<p>exFAT suits everyday sticks, as it takes files larger than 4 GB. Cleaning erases the stick.</p>",
          terms=[term("exFAT", "A file system for removable drives that allows files larger than 4 GB.")]),
    task("Your turn: give Ivan his stick back", warn("Clean erases the disk. The backup drive is plugged in too, so match the size.")
         + "<p>Ivan's stick shows only 1 GB. In <code>diskpart</code>, list the disks, select the stick, clean it, create a primary partition, "
         "format it with <code>fs=exfat quick</code>, assign a letter and exit.</p>",
         SMALL, typed(*SMALL_CMDS),
         [check("is", "The stick is one exFAT partition", "Select the stick, clean, create a partition and format with fs=exfat.",
                what="disks.2.parts.0.fs", is_="exFAT"),
          check("is", "The stick shows its full size", "Clean first, then create partition primary without a size.", what="disks.2.parts.0.gb", is_=29),
          check("is", "The backup drive still has its files", "The backup drive was wiped. Press Start again and choose by size.",
                what="disks.1.parts.0.fs", is_="NTFS", given=True),
          check("is", "You have left DiskPart", "Type exit to leave DiskPart.", what="ran", has="exit")],
         ["Type diskpart.", "Type list disk.", "Type select disk 2.", "Type clean.", "Type create partition primary.",
          "Type format fs=exfat quick.", "Type assign.", "Type exit."],
         "The stick is Disk 2 here. Always look first."),
    quiz("A boot menu lists UEFI: USB Drive and BIOS: USB Drive on a new laptop. Which do you pick?",
         ["The entry that starts with UEFI", "The entry that starts with BIOS", "Whichever one is listed last", "Neither, until Secure Boot is turned off"],
         "A modern PC uses UEFI."),
    learn("What you know now", "<p>You can find why a stick will not start and give a tiny stick its space back.</p>",
          remember=["Try the boot menu and the UEFI entry.", "Remake a stick made the wrong way.", "Wrong disk: stop writing to it."]),
)

# ---------------------------------------------------------------- 7. Quiz and project
JOBS = tool("Tess's rescue kit", "drive", {"disk": "", "clean": False, "fs": "", "cmd": "", "hash": "", "boot": ""}, {
    "disk": {"title": "Which disk?", "nav": "1 Disk", "body": [
        {"table": ["Disk", "Size"], "pick": "disk", "rows": [{"id": "0", "cells": ["Disk 0, the PC", "238 GB"]}, {"id": "1", "cells": ["Disk 1, backups", "931 GB"]},
                                                              {"id": "2", "cells": ["Disk 2, stick", "29 GB"]}]},
        button("wipe", "clean", True), {"note": "The stick is clean.", "when": {"clean": True}}]},
    "format": {"title": "Format the stick", "nav": "2 Format", "body": [
        {"choice": "File system for a stick that must boot", "var": "fs", "options": [["ntfs", "NTFS"], ["fat32", "FAT32"]],
         "cases": [{"if": {"clean": False}, "no": "Clean the right disk first, in job 1."},
                   {"if": {"to": "ntfs"}, "no": "Choose the file system that boots both UEFI and BIOS PCs."}, {"say": "Formatted, with letter P:."}]}]},
    "media": {"title": "Write Windows PE to P:", "nav": "3 Windows PE", "body": [
        {"p": "copype has made C:\\WinPE_amd64. E: is the backup drive."},
        {"choice": "Which command?", "var": "cmd", "options": [["iso", "MakeWinPEMedia /ISO"], ["e", "MakeWinPEMedia /UFD ... E:"], ["p", "MakeWinPEMedia /UFD ... P:"]],
         "cases": [{"if": {"fs": ""}, "no": "Prepare the stick first, in jobs 1 and 2."},
                   {"if": {"to": "iso"}, "no": "/ISO makes an ISO file. It does not write the stick."},
                   {"if": {"to": "e"}, "no": "E: is the backup drive. That would erase it."}, {"say": "Windows PE is on P:."}]}]},
    "hash": {"title": "A Linux download", "nav": "4 Linux", "body": [
        {"p": "These practice values are shortened."},
        {"facts": [["Published", "9d41 07ce b2f8 5a13"], ["Your file", "9d41 07ce b2f3 5a13"]]},
        {"choice": "What now?", "var": "hash", "options": [["use", "Write the stick"], ["again", "Delete it and download again"]],
         "cases": [{"if": {"to": "use"}, "no": "Compare every group. One character differs."}, {"say": "Right. Get a fresh copy."}]}]},
    "boot": {"title": "Boot menu", "nav": "5 Start", "body": [
        {"p": "Ivan's modern PC must start from the rescue stick, this once."},
        {"choice": "Which entry?", "var": "boot", "options": [["win", "Windows Boot Manager"], ["bios", "BIOS: USB Drive"], ["uefi", "UEFI: USB Drive"]],
         "cases": [{"if": {"cmd": ""}, "no": "Make the rescue stick first, in job 3."},
                   {"if": {"to": "win"}, "no": "That starts the PC's own Windows."},
                   {"if": {"to": "bios"}, "no": "This modern PC needs the UEFI entry."}, {"say": "The rescue stick starts."}]}]}},
    {"wipe": [{"if": {"disk": ""}, "no": "Choose a disk first."}, {"if": {"disk": "0"}, "no": "That is the PC's own drive."},
              {"if": {"disk": "1"}, "no": "That is the backup drive. Match the size of the stick."}, {"set": {"clean": True}, "say": "Cleaned."}]})

final = lesson("computer-3-section-5-quiz-and-project", "Section 5 Quiz and Project", "Test what you know, then build and use a rescue kit.",
    quiz("What does the firmware do when a PC is switched on?",
         ["Checks the parts and finds a system to start", "Saves your open files to the USB stick",
          "Installs the newest updates for Windows", "Formats the drive before Windows loads"],
         "Firmware runs first and then hands over to a system."),
    quiz("Before typing clean in DiskPart, what matters most?",
         ["That the selected disk is the right one", "That the disk already has a drive letter",
          "That the stick was formatted as NTFS", "That File Explorer is open behind it"],
         "Clean removes the partition information of whatever disk is selected."),
    quiz("Which is true about Windows PE?",
         ["It is for installing and repairing Windows", "It is a free Windows for everyday use",
          "It keeps your changes after each restart", "It runs .msi installers like any PC"],
         "It is a small repair and install system."),
    quiz("A file is 5 GB. Which stick layout cannot hold it as one file?",
         ["FAT32", "exFAT", "NTFS", "ext4"],
         "FAT32 files stop at 4 GB."),
    quiz("You want to look at Ubuntu without changing the PC. What do you choose?",
         ["Try Ubuntu from the live stick", "Install Ubuntu over the whole disk",
          "Clean Disk 0 and then start the PC", "Delete Windows to make some room"],
         "Trying runs from the stick."),
    task("Project: Tess's rescue kit", "<p>Build a rescue kit and use it. Work through the pages from <strong>1 Disk</strong> to <strong>5 Start"
         "</strong>. Choose well: a wrong move is refused with a reason.</p>",
         JOBS,
         [pick("disk", "2")] + press("wipe") + [("go", {"page": "format"}), choose("fs", "fat32"), ("go", {"page": "media"}), choose("cmd", "p"),
                                               ("go", {"page": "hash"}), choose("hash", "again"), ("go", {"page": "boot"}), choose("boot", "uefi")],
         [done("clean", True, "The right disk is clean", "In 1 Disk, pick the stick by its size and press clean."),
          done("fs", "fat32", "The stick can boot", "In 2 Format, choose the file system for booting."),
          done("cmd", "p", "Windows PE is on the stick", "In 3 Windows PE, choose the command for P:."),
          done("hash", "again", "The Linux download is judged correctly", "In 4 Linux, compare every group of the two values."),
          done("boot", "uefi", "The PC starts from the stick", "In 5 Start, choose the entry for a modern PC.")],
         ["In 1 Disk, pick Disk 2 and press clean.", "In 2 Format, choose FAT32.", "In 3 Windows PE, choose the command ending P:.",
          "In 4 Linux, choose Delete it and download again.", "In 5 Start, choose UEFI: USB Drive."],
         "Go in order, and match sizes and letters.", project=True),
    learn("What you know now", "<p>You can boot a PC from a stick, prepare one safely and make Windows, Windows PE and Linux sticks. To practise "
          "more typed commands, try the <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a>.</p>",
          remember=["Choose a stick from the boot menu.", "Check the disk before you erase.", "Check downloads before you use them.", "Try Linux before installing."]),
)

L = [boots, stick, install, winpe, linux, trouble, final]

if __name__ == "__main__":
    write(5, L)
