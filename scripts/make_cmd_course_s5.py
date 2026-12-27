"""Command Prompt course, Section 5: Many Files at Once. See cmd_course_lib.py."""
from cmd_course_lib import *

C = {"start": COMET}


def at(add=None, **more):
    """A PC that starts in the Comet folder, with extra files."""
    return {"start": COMET, **({"add": add} if add else {}), **more}


def wav(size=90000):
    return {"size": size}


BEEPS = {COMET + "\\Jingles\\beep1.wav": wav(), COMET + "\\Jingles\\beep2.wav": wav(), COMET + "\\Jingles\\beep10.wav": wav()}
MIXED = {COMET + "\\Inbox\\" + n: v for n, v in (("ideas.txt", "Ideas\n"), ("rota.txt", "Rota\n"), ("cover.jpg", wav()), ("intro.wav", wav()), ("outro.wav", wav()))}
OLDTYPE = {COMET + "\\Shows\\Sports\\monday.text": "Sports Hour, Monday\n", COMET + "\\Shows\\Sports\\tuesday.text": "Sports Hour, Tuesday\n"}
TMPS = {COMET + "\\Music\\edit1.tmp": "a\n", COMET + "\\Music\\edit2.tmp": "b\n"}
EXTRA = {"D:\\Comet-backup\\team-photo.jpg": wav(812000)}
HALF = {"D:\\Comet-backup\\readme.txt": "An old copy.\n"}
FRIDAY = {COMET + "\\Music\\mix1.tmp": "a\n", COMET + "\\Music\\mix2.tmp": "b\n"}

L = [
    lesson("wildcards", "Wildcards: * and ?", "Use two special signs to name many files at once, and test them safely with dir.",
        learn("One name for many files", "<p>Imagine 200 songs. You do not want to type 200 names. A <strong>wildcard</strong> is a sign that stands for other letters.</p><!--term--><p>The star <code>*</code> stands for <strong>any number</strong> of letters and numbers, even none. So <code>*.mp3</code> means: every name that ends in <code>.mp3</code>.</p>",
              terms=[term("Wildcard", "A sign in a name that stands for other letters.", "*.mp3")],
              image=pic("wildcard-star.svg", "The pattern *.wav points to news.wav and weather.wav, which match, and not to readme.txt, which does not match."),
              cheat=cheat(("*.mp3", "Every name that ends in .mp3"))),
        learn("Try the star with dir", "<p><code>dir</code> only looks. It changes nothing, so it is the safe place to test a pattern.</p>",
              code=["dir /b Logs\\*.log", "dir /b Music\\p*", "dir /b Shows\\Breakfast\\*day.txt"], cmd=C,
              after="<ul><li><code>*.log</code>: every name ending in <code>.log</code>.</li><li><code>p*</code>: every name starting with p.</li><li><code>*day.txt</code>: every name ending in <code>day.txt</code>.</li></ul><p>Add <code>/s</code> to look in all the folders below as well.</p>",
              cheat=cheat(("p*", "Every name that starts with p"), ("dir /s /b *.log", "Finds all .log files here and below"))),
        quiz("Which pattern means every file that starts with the letters news?", ["news*", "*news", "news?", "*.news"], "The star comes after news, so anything can follow those four letters."),
        learn("The question mark", "<p>The sign <code>?</code> stands for <strong>one</strong> letter or number in that place.</p>", code=["dir /b Jingles\\beep?.wav", "dir /b Jingles\\beep*.wav"], cmd=at(BEEPS),
              after="<p><code>beep?.wav</code> finds beep1 and beep2, but not beep10, which has two numbers. The star finds all three.</p><p>One more fact: just before the dot, <code>?</code> can also stand for nothing, so <code>beep?.wav</code> would find <code>beep.wav</code> too.</p>",
              cheat=cheat(("beep?.wav", "beep, then one letter or number, then .wav"))),
        quiz("What will this show?", ["monday.log", "monday.log and tuesday.log", "All three log files", "File Not Found"], "The pattern needs a name that starts with m, then anything, then .log. Only monday.log fits.", predict=True, code=["dir /b Logs\\m*.log"], cmd=C),
        fill("Complete the patterns: every .txt file, and every name that starts with w.", ["dir [[*]].txt", "dir w[[*]]"], ["?", "/"], "The star stands for any number of letters, so it fits names of every length."),
        task("Your turn: find all the logs", "<p>You are in <code>Comet</code>. Find every file that ends in <code>.log</code>, in Comet and in all the folders below it, with names only.</p>",
             [check("typed", "Searches for *.log in all folders", "Use dir with /s and /b, then the pattern *.log", pattern=r"^dir(?=.*\s\"?\*\.log\"?(\s|/|$))(?=.*/s)(?=.*/b)")],
             ["dir /s /b *.log"], "You need two switches: one for the folders below, one for names only.", cmd=C),
        learn("What you know now", "<p>You can describe a whole group of files with a few signs.</p>",
              remember=["<code>*</code> stands for any number of letters and numbers.", "<code>?</code> stands for one letter or number.", "Test a pattern with <code>dir</code> before you use it to change anything."]),
    ),
    lesson("copy-and-move-many", "Copy and Move Many Files", "Copy and move whole groups of files with one command, and avoid the joining trap.",
        learn("One command, many files", "<p><code>copy</code> and <code>move</code> understand wildcards. The names of the files are listed as the PC works.</p>",
              code=["mkdir D:\\Logs", "copy Logs\\*.log D:\\Logs", "dir /b D:\\Logs"], cmd=C, cheat=cheat(("copy *.log D:\\Logs", "Copies every .log file into the folder D:\\Logs"))),
        learn("The trap: a folder that is not there", "<p>The destination folder must <strong>already exist</strong>. If it does not, <code>copy</code> thinks that you gave a <strong>file</strong> name. Then it joins all the text into <strong>one</strong> file:</p>"
              + screen("copy Logs\\*.log Backup", "dir /b", start=COMET)
              + "<p><code>Backup</code> is now one file, not a folder with three logs. Songs joined like this would be useless. So make the folder first with <code>mkdir</code>.</p>"),
        quiz("You type copy *.mp3 Party, and there is no folder called Party. What do you get?", ["One file called Party with the songs joined", "A new folder called Party with every song", "An empty folder called Party and no songs", "A list of questions about every single song"], "copy does not make folders. Make the folder with mkdir before you copy many files into it."),
        learn("Move a group", "<p>First look, then move. Use the <strong>same pattern</strong> in both commands.</p>", code=["dir /b Inbox\\*.txt", "move Inbox\\*.txt Shows", "dir /b Inbox"], cmd=at(MIXED),
              after="<p>Only the <code>.txt</code> files moved. The other files stayed in Inbox.</p>", cheat=cheat(("move *.txt Shows", "Moves every .txt file into the folder Shows"))),
        fill("Make a folder, then copy all the .wav files into it.", ["[[mkdir]] D:\\Sounds", "copy Jingles\\[[*.wav]] D:\\Sounds"], ["ren", "?.wav"], "The folder is made first. *.wav stands for every name that ends in .wav."),
        task("Your turn: move the new jingles", "<p>Two new jingles wait in <code>Inbox</code>.</p>" + steps("Look in Inbox for files ending in <code>.wav</code>.", "Move them all to <code>Jingles</code> with one command.", "Leave the other files in Inbox."),
             [check("exists", "intro.wav is in Jingles", "Move Inbox\\*.wav into the folder Jingles.", path="Jingles\\intro.wav"),
              check("exists", "outro.wav is in Jingles", "Use the star, so that both files move.", path="Jingles\\outro.wav"),
              check("gone", "No jingle is left in Inbox", "Use move, not copy.", path="Inbox\\intro.wav"),
              check("exists", "The other files stayed in Inbox", "Too much moved. Press Start again and move only the .wav files.", path="Inbox\\cover.jpg", given=True)],
             ["dir /b Inbox\\*.wav", "move Inbox\\*.wav Jingles"], "The pattern for the files is Inbox\\*.wav.", cmd=at(MIXED)),
        task("Your turn: copy the Breakfast scripts", steps("Make a folder <code>D:\\Breakfast</code>.", "Copy every <code>.txt</code> file from <code>Shows\\Breakfast</code> into it."),
             [check("exists", "D:\\Breakfast is a folder", "Make it first: mkdir D:\\Breakfast. If a file with that name is there now, press Start again.", path="D:\\Breakfast", **{"is": "dir"}),
              check("exists", "monday.txt was copied", "Copy Shows\\Breakfast\\*.txt into D:\\Breakfast.", path="D:\\Breakfast\\monday.txt"),
              check("exists", "guests.txt was copied", "Use *.txt, so that every text file is copied.", path="D:\\Breakfast\\guests.txt")],
             ["mkdir D:\\Breakfast", "copy Shows\\Breakfast\\*.txt D:\\Breakfast"], "Two commands: first the folder, then the copy.", cmd=C),
        learn("What you know now", "<p>One line can now do the work of many.</p>",
              remember=["<code>copy</code> and <code>move</code> work with <code>*</code> and <code>?</code>.", "Make the destination folder first, or copy may join the files into one.", "Look with <code>dir</code> and the same pattern first."]),
    ),
    lesson("rename-and-delete-many", "Rename and Delete Many Files", "Change the endings of many files at once, and delete a group with great care.",
        learn("Change many endings", "<p><code>ren</code> can use a star in both names. This gives every <code>.txt</code> file the ending <code>.bak</code>, which people use for a spare copy (backup).</p><p>The part that the star stands for stays the same.</p>",
              code=["ren Shows\\Breakfast\\*.txt *.bak", "dir /b Shows\\Breakfast"], cmd=C,
              after="<p>Only the names changed. The text inside each file is the same. Changing an ending does not turn a file into another kind of file.</p>",
              cheat=cheat(("ren *.txt *.bak", "Changes the ending of every .txt file to .bak"))),
        quiz("Which command changes every .jpeg ending to .jpg?", ["ren *.jpeg *.jpg", "ren *.jpg *.jpeg", "ren .jpeg .jpg", "ren *jpeg jpg"], "The old pattern comes first, then the new one. The star keeps each name."),
        learn("del with a star: be very careful", "<p><strong>Danger:</strong> one short <code>del</code> line can remove hundreds of files. They do not go to the Recycle Bin. A pattern such as <code>*.txt</code> does <strong>not</strong> ask you first.</p>" + steps("Type <code>dir</code> with the pattern.", "Read every name in the list.", "Press the up arrow, change <code>dir</code> to <code>del</code>, and press Enter."),
              code=["dir /b \"Old Stuff\\*.txt\"", "del \"Old Stuff\\*.txt\"", "dir \"Old Stuff\""], cmd=C,
              cheat=cheat(("del *.tmp", "Deletes every .tmp file here, without asking"))),
        learn("Spaces and questions", "<p>A space in the wrong place changes the meaning. <code>del *.tmp</code> is one pattern. <code>del * .tmp</code> is <strong>two</strong> names, and the first one is <code>*</code>: everything.</p><p>For <code>*</code> or <code>*.*</code>, the PC asks <code>Are you sure (Y/N)?</code>. If you see this and did not expect it, type <code>n</code>.</p><p>The switch <code>/p</code> asks about each file. It is slow, but safe:</p>",
              code=["del /p Logs\\*.log", "n", "n", "n", "dir /b Logs"], cmd=C, after="<p>Here the answer was <code>n</code> three times, so all three logs are still there.</p>",
              cheat=cheat(("del /p *.log", "Asks before it deletes each file"))),
        quiz("The PC shows: C:\\Users\\Sam\\Comet\\Music\\*, Are you sure (Y/N)? You wanted to delete only .tmp files. What do you type?", ["n", "y", "/y", "*.tmp"], "The path ends in a single star, which means every file. Answer n and check your line."),
        task("Your turn: fix the endings", "<p>Two sports scripts in <code>Shows\\Sports</code> end in <code>.text</code>.</p>" + steps("Change both endings to <code>.txt</code> with <strong>one</strong> command."),
             [check("typed", "Renames with a star", "Use ren with *.text and *.txt", pattern=r"^ren(ame)?\s.*\*\.text\"?\s+\"?\*\.txt"),
              check("exists", "monday.txt is there", "The old pattern is Shows\\Sports\\*.text and the new one is *.txt", path="Shows\\Sports\\monday.txt"),
              check("exists", "tuesday.txt is there", "Use the star, so that both files change.", path="Shows\\Sports\\tuesday.txt")],
             ["ren Shows\\Sports\\*.text *.txt"], "Only the old pattern needs the folder path.", cmd=at(OLDTYPE)),
        task("Your turn: clear out the .tmp files", "<p>Some old <code>.tmp</code> (temporary) files are in <code>Music</code>.</p>" + steps("List them with <code>dir</code> and a pattern.", "Delete them with the same pattern. Keep the songs."),
             [check("typed", "Looks with dir and the pattern first", "Run dir Music\\*.tmp before you delete.", pattern=r"^dir\b.*\*\.tmp"),
              check("gone", "edit1.tmp is deleted", "Use del with Music\\*.tmp", path="Music\\edit1.tmp"),
              check("gone", "edit2.tmp is deleted", "Use the star, so that both files go.", path="Music\\edit2.tmp"),
              check("exists", "The songs are still there", "A song is missing. Press Start again and delete only the .tmp files.", path="Music\\neon-rain.mp3", given=True)],
             ["dir /b Music\\*.tmp", "del Music\\*.tmp"], "Type the dir line, read it, then use the same pattern after del.", cmd=at(TMPS)),
        learn("What you know now", "<p>Wildcards are powerful. Your habit of looking first keeps you safe.</p>",
              remember=["<code>ren *.old *.new</code> changes many endings.", "Run <code>dir</code> with the same pattern before every <code>del</code>.", "A stray space can turn a small job into deleting everything."]),
    ),
    lesson("sort-and-hide", "Sort Lists and Hidden Files", "Sort a list by size, date or name, and find, hide and lock files.",
        learn("Put the list in order", "<p>The switch <code>/o</code> (order) sorts the list of <code>dir</code>.</p>" + table(["Switch", "Order"], ["<code>/o:n</code>", "By name, A to Z"], ["<code>/o:s</code>", "By size, smallest first"], ["<code>/o:d</code>", "By date, oldest first"])
              + "<p>A minus sign turns the order round: <code>/o:-s</code> puts the biggest first.</p>", code=["dir /o:s Music", "dir /o:-d Logs"], cmd=C,
              cheat=cheat(("dir /o:n", "Sorts by name"), ("dir /o:s", "Sorts by size, smallest first"), ("dir /o:d", "Sorts by date, oldest first"), ("dir /o:-s", "A minus turns the order round"))),
        quiz("Which command puts the biggest file at the top of the list?", ["dir /o:-s", "dir /o:s", "dir /o:-n", "dir /o:d"], "s means size, smallest first. The minus sign turns it round."),
        learn("Hidden files", "<p>A file can be marked as <strong>hidden</strong>. A plain <code>dir</code> does not show it. The command <code>attrib</code> changes such marks, which are called <strong>attributes</strong>.</p><!--term--><p><code>+h</code> hides a file and <code>-h</code> shows it again. <code>dir /a:h</code> lists only hidden files.</p><p>Hidden does not mean secret. Anyone can find these files.</p>",
              terms=[term("Attribute", "A mark on a file, such as hidden or read-only.", "H, R")],
              code=["attrib +h Shows\\Breakfast\\guests.txt", "dir /b Shows\\Breakfast", "dir /a:h /b Shows\\Breakfast", "attrib -h Shows\\Breakfast\\guests.txt"], cmd=C,
              cheat=cheat(("attrib +h file", "Hides a file"), ("attrib -h file", "Shows it again"), ("dir /a:h", "Lists hidden files"), ("dir /a", "Lists all files, hidden ones too"))),
        learn("Read-only files", "<p>A <strong>read-only</strong> file can be opened and read, but not changed by mistake. <code>+r</code> sets the mark and <code>-r</code> takes it away. <code>attrib</code> with only a name shows the marks.</p>",
              code=["attrib +r readme.txt", "attrib readme.txt"], cmd=C,
              after="<p>Now <code>del</code> refuses:</p>" + screen("attrib +r readme.txt", "del readme.txt", start=COMET) + "<p>This is a safety catch, not strong protection.</p>",
              cheat=cheat(("attrib +r file", "Makes a file read-only"), ("attrib -r file", "Lets you change it again"), ("attrib file", "Shows the marks of a file"))),
        quiz("After attrib +h notes.txt, a plain dir does not list notes.txt. Is the file deleted?", ["No, it is only hidden", "Yes, it is gone for good", "Yes, it is in the Recycle Bin", "No, it moved to another drive"], "The hidden mark only changes what dir shows. attrib -h brings it back into the list."),
        task("Your turn: protect two files", steps("Hide the guest list, <code>Shows\\Breakfast\\guests.txt</code>.", "Make <code>readme.txt</code> read-only."),
             [check("attr", "guests.txt is hidden", "Use attrib +h and the path of guests.txt.", path="Shows\\Breakfast\\guests.txt", has="H"),
              check("attr", "readme.txt is read-only", "Use attrib +r readme.txt", path="readme.txt", has="R")],
             ["attrib +h Shows\\Breakfast\\guests.txt", "attrib +r readme.txt"], "One attrib command for each file: +h for hidden, +r for read-only.", cmd=C),
        learn("What you know now", "<p>You can now ask better questions about a folder, and see what a plain <code>dir</code> leaves out.</p>",
              remember=["<code>/o:n</code>, <code>/o:s</code>, <code>/o:d</code> sort by name, size and date. A minus turns it round.", "<code>dir /a:h</code> shows hidden files.", "<code>attrib</code> sets <code>+h</code> and <code>+r</code>, and removes them with a minus."]),
    ),
    lesson("make-a-backup", "Make a Backup", "Copy whole folders with robocopy, check before you run it, and know the danger of /mir.",
        learn("Why back up?", "<p>A <strong>backup</strong> is a spare copy that you keep in case the first one is lost or broken.</p><!--term--><p>A good rule is called <strong>3-2-1</strong>:</p>" + bullets("Keep <strong>3</strong> copies of important files: the one you use and two spares.", "Keep them on <strong>2</strong> different things, such as the PC and a USB drive.", "Keep <strong>1</strong> of them in another place, or online.")
              + "<p>A copy on the same disk does not help if the disk breaks.</p>",
              terms=[term("Backup", "A spare copy of your files, kept somewhere else.", "D:\\Comet-backup")],
              image=pic("backup-3-2-1.svg", "Three copies of the station files: one on the PC, one on a USB drive, and one in another building or online. Labels: 3 copies, 2 kinds of storage, 1 in another place.")),
        learn("robocopy copies whole folders", "<p><code>robocopy</code> (robust file copy) takes two <strong>folders</strong>: from, then to. The switch <code>/e</code> takes all the folders inside as well, even empty ones. It makes the destination folder if it is not there.</p>"
              "<p>In our lessons, drive <code>D:</code> is the spare drive. On your own PC, check which letter your USB drive has. It may not be D:.</p>",
              code=["robocopy Comet D:\\Comet-backup /e"],
              after="<p>Read the table at the end. <strong>Total</strong> is what it found, <strong>Copied</strong> is what it copied, <strong>Skipped</strong> was already there, and <strong>FAILED</strong> should be 0. <strong>Extras</strong> are in the destination only.</p><p>A real PC shows more lines, such as bytes and times. There is also an older command, <code>xcopy</code>, but use robocopy for backups.</p>",
              cheat=cheat(("robocopy from to /e", "Copies a folder and everything inside it"))),
        quiz("You ran robocopy with /e to make a backup. You run the same line again, and nothing has changed. What happens?", ["The files are skipped, not copied again", "Every file is copied a second time", "A second backup folder is made", "The first backup is deleted"], "robocopy compares the files and copies only new or changed ones. A second backup is quick."),
        learn("Only the changes, and a preview", "<p>Run the same line again tomorrow, and only new and changed files are copied. A changed file replaces the old copy in the backup, without a question.</p><p>Add <code>/l</code> (list only) to see what <strong>would</strong> happen. Nothing is copied.</p>",
              code=["robocopy Comet D:\\Comet-backup /e", "echo New jingle idea > Comet\\idea.txt", "robocopy Comet D:\\Comet-backup /e /l"],
              after="<p>In the last table, one file is listed to be copied and the others are skipped.</p>",
              cheat=cheat(("robocopy from to /e /l", "Only lists what it would do"))),
        learn("Danger: /mir", "<p>The switch <code>/mir</code> (mirror) makes the destination look <strong>exactly</strong> like the source. That means it <strong>deletes</strong> files and folders in the destination that are not in the source. No question, no Recycle Bin.</p><p>If you type the wrong destination, or swap the two folders, you can lose many files. Always run it with <code>/l</code> first and look for <code>*EXTRA</code>:</p>"
              + screen("robocopy Comet D:\\Comet-backup /mir /l", add=EXTRA)
              + "<p>The line <code>*EXTRA File</code> shows that <code>team-photo.jpg</code> would be deleted. While you are learning, use <code>/e</code>. It never deletes.</p>",
              image=pic("mirror-danger.svg", "A mirror copy from the folder Comet to the backup folder. The file team-photo.jpg, which is only in the backup, is crossed out and marked deleted."),
              cheat=cheat(("/mir", "Mirror: also DELETES extra files in the destination"))),
        quiz("What does robocopy /mir do with a file that is only in the destination folder?", ["It deletes the file", "It keeps the file as it is", "It copies it back to the source", "It asks you what to do"], "A mirror matches the source. Anything extra in the destination is removed."),
        task("Your turn: back up the shows", "<p>Back up the folder <code>Shows</code>, with its folders inside, to <code>D:\\Shows-backup</code>.</p>",
             [check("exists", "The Breakfast scripts are in the backup", "Use robocopy Shows D:\\Shows-backup with /e", path="D:\\Shows-backup\\Breakfast\\monday.txt"),
              check("exists", "The Sports script is in the backup", "Add /e, so that the folders inside are copied too.", path="D:\\Shows-backup\\Sports\\friday.txt")],
             ["robocopy Shows D:\\Shows-backup /e"], "robocopy needs the folder to copy, then the backup folder, then a switch.", cmd=C),
        task("Your turn: preview, then copy", "<p>There is an old, small backup in <code>D:\\Comet-backup</code>. You are in <code>Comet</code>. The dot <code>.</code> means this folder.</p>" + steps("First list what a backup with <code>/e</code> would copy from <code>.</code> to <code>D:\\Comet-backup</code>.", "Then run the backup for real."),
             [check("typed", "Previews with /l first", "Run robocopy . D:\\Comet-backup /e /l before the real copy.", pattern=r"^robocopy\b.*\s/l\b"),
              check("exists", "The logs are in the backup", "Run the same robocopy line again without /l.", path="D:\\Comet-backup\\Logs\\monday.log")],
             ["robocopy . D:\\Comet-backup /e /l", "robocopy . D:\\Comet-backup /e"], "Both lines are the same, except that the first one ends with /l.", cmd=at(HALF)),
        learn("What you know now", "<p>You can protect the station's work with one line.</p>",
              remember=["<code>robocopy from to /e</code> backs up a whole folder, and next time copies only what changed.", "<code>/l</code> shows what would happen, without doing it.", "<code>/mir</code> deletes extra files. Preview it first."]),
    ),
    lesson("section-5-quiz-and-project", "Section 5 Quiz and Project", "Check what you know, then run the Friday backup at Comet FM.",
        quiz("Which pattern fits show1.txt and show2.txt, but not show10.txt?", ["show?.txt", "show*.txt", "*show.txt", "show.*"], "The question mark stands for one letter or number. 10 has two."),
        quiz("What should you do before del *.bak?", ["Run dir *.bak and read the list", "Run cls to clear the screen", "Run ver to check Windows", "Run tree to see the folders"], "dir with the same pattern shows exactly which files would be deleted."),
        quiz("Which switch lets you see what robocopy would do, without doing it?", ["/l", "/e", "/mir", "/b"], "/l means list only."),
        quiz("Which command lists hidden files only?", ["dir /a:h", "dir /o:n", "attrib +h", "dir /b"], "/a chooses files by attribute, and h means hidden."),
        task("Project: the Friday backup", "<p>It is Friday. Clean up, then back up Comet to drive D:. You are in <code>Comet</code>.</p>" + steps(
                "Look for <code>.tmp</code> files in <code>Music</code>, then delete them. Keep the songs.",
                "List what a backup with <code>/e</code> from <code>.</code> to <code>D:\\Friday</code> would copy.",
                "Run the backup for real.",
                "Check it: list the backup with names only, with all folders inside."),
             [check("typed", "Looks for .tmp files with dir first", "Run dir Music\\*.tmp before you delete.", pattern=r"^dir\b.*\*\.tmp"),
              check("gone", "The .tmp files are deleted", "Use del Music\\*.tmp", path="Music\\mix1.tmp"),
              check("exists", "The songs are still there", "A song is missing. Press Start again and delete only the .tmp files.", path="Music\\rocket-ride.mp3", given=True),
              check("typed", "Previews the backup with /l", "Run robocopy . D:\\Friday /e /l before the real copy.", pattern=r"^robocopy\b.*\s/l\b"),
              check("exists", "The songs are in the backup", "Run robocopy . D:\\Friday /e without /l.", path="D:\\Friday\\Music\\rocket-ride.mp3"),
              check("exists", "The scripts are in the backup", "Use /e, so that all the folders inside are copied.", path="D:\\Friday\\Shows\\Breakfast\\monday.txt"),
              check("gone", "No .tmp file went into the backup", "Delete the .tmp files before you run the backup. Press Start again and try again.", path="D:\\Friday\\Music\\mix1.tmp", given=True),
              check("typed", "Lists the backup with all its folders", "Use dir with /s and /b on D:\\Friday", pattern=r"^dir(?=.*d:\\friday)(?=.*/s)(?=.*/b)")],
             ["dir /b Music\\*.tmp", "del Music\\*.tmp", "robocopy . D:\\Friday /e /l", "robocopy . D:\\Friday /e", "dir /s /b D:\\Friday"],
             "Work in this order: dir, del, robocopy with /l, robocopy without it, then dir /s /b.", cmd=at(FRIDAY), project=True),
        learn("The station is safe", "<p>You tidied Comet FM and made a backup. These are real skills that IT helpers use.</p><p>Remember the 3-2-1 rule: one spare on D: is a good start, not the whole job.</p><p>Next, you will search inside files and join commands together. That is Section 6.</p>"),
    ),
]
PICTURES = {
    "wildcard-star.svg": "A box at the top labelled '*.wav'. Below it three file icons: 'news.wav' and 'weather.wav' with solid arrows from the box and a tick, and 'readme.txt' with no arrow and a cross.",
    "backup-3-2-1.svg": "Three labelled drawings in a row: a PC labelled 'copy 1: the PC', a USB drive labelled 'copy 2: USB drive', and a cloud or second building labelled 'copy 3: another place'. Under them three labels: '3 copies', '2 kinds of storage', '1 in another place'.",
    "mirror-danger.svg": "Two folders. Left 'Source: Comet' holds 'readme.txt' and 'news.txt'. Right 'Destination: backup' holds 'readme.txt', 'news.txt' and 'team-photo.jpg'. An arrow from left to right labelled '/mir'. team-photo.jpg is crossed out in red with the label 'deleted'.",
}
if __name__ == "__main__":
    write(5, L)
