"""Command Prompt course, Section 2: Find Your Way Around. See cmd_course_lib.py."""
from cmd_course_lib import *

MUSIC = COMET + "\\Music"
JINGLES = COMET + "\\Jingles"
SHOWS = COMET + "\\Shows"
BREAKFAST = SHOWS + "\\Breakfast"
OLD = COMET + "\\Old Stuff"
ARCHIVE = {"D:\\Archive\\first-show.mp3": {"size": 3100000}}
LOST = OLD + "\\from studio laptop"
THEME = {LOST + "\\comet-theme.wav": {"size": 702000}, LOST + "\\notes.txt": "Copied from the old laptop.\n"}

PICTURES = {
    "folder-tree.svg": "A tree of folders drawn from top to bottom with lines. Top box: C: (label it 'drive, the root'). Under it: Users, then Sam, then Comet. Comet has four child boxes: Jingles, Logs, Music, Shows. Under Jingles, one file icon labelled news.wav. Highlight the route from C: to news.wav in a second colour. Under the drawing, the text C:\\Users\\Sam\\Comet\\Jingles\\news.wav, with the same colour.",
    "up-and-down.svg": "Three folders stacked as steps: top Sam, middle Comet, bottom Music. An arrow going down from Sam to Comet labelled 'cd Comet', another from Comet to Music labelled 'cd Music'. An arrow going up from Music to Comet labelled 'cd ..'. A long arrow from Music to a top box labelled C:\\ with the label 'cd \\'. A small 'You are here' marker on Music.",
    "two-kinds-of-path.svg": "Two maps of the same small folder tree (Comet with child folders Music and Jingles). Left map titled 'Full path': an arrow starts at a drive box C: and goes down through Users, Sam, Comet to Jingles, labelled C:\\Users\\Sam\\Comet\\Jingles. Right map titled 'Short path': a 'You are here' marker on Music, an arrow goes up to Comet (labelled ..) and down to Jingles, labelled ..\\Jingles.",
}

L = [
    lesson("drives-folders-paths", "Drives, Folders and Paths", "See how files are kept on a PC, and how to write the exact place of a file.",
        learn("Boxes inside boxes", "<p>A PC keeps everything in <strong>files</strong>. A song is a file. A letter is a file. Files are kept in <strong>folders</strong>, and a folder can hold more folders.</p>"
              "<p>Each disk in a PC has a letter and a colon. This is called a <strong>drive</strong>. Windows is usually on drive <code>C:</code>. A second disk or a USB stick gets another letter, such as <code>D:</code>.</p><!--term--><!--term-->",
              terms=[term("Folder", "A place that holds files and other folders. In commands it is also called a directory.", "Music"), term("Drive", "A disk in the PC. It has a letter and a colon.", "C:")],
              cheat=cheat(("C:", "The name of a drive"))),
        learn("The folder tree", "<p>If you draw the folders, they look like a tree that grows downwards. It starts at one point, and then it branches.</p>"
              "<p>The start of a drive is called the <strong>root</strong>. It is written <code>C:\\</code>. All other folders are inside it.</p><!--term-->",
              terms=[term("Root", "The top folder of a drive. Every other folder on the drive is inside it.", "C:\\")],
              image=pic("folder-tree.svg", "A folder tree. Drive C: is at the top. Below it are Users, Sam and Comet. Comet holds Jingles, Logs, Music and Shows. The way to the file news.wav is marked.")),
        learn("A path is an address", "<p>A <strong>path</strong> says exactly where a file or folder is. It lists the drive, then each folder on the way, with a <code>\\</code> (backslash) between them.</p><!--term-->"
              "<p><code>C:\\Users\\Sam\\Comet\\Jingles\\news.wav</code></p><p>Read it like this: on drive C:, open Users, then Sam, then Comet, then Jingles. There is the file news.wav.</p>",
              terms=[term("Path", "The address of a file or a folder.", "C:\\Users\\Sam\\Comet")],
              cheat=cheat(("\\", "Separates the parts of a path"))),
        quiz("What does this path point to: C:\\Users\\Sam\\Comet\\Music", ["The folder Music, inside Comet", "The folder Comet, inside Music", "A drive called Music", "A command called Music"], "You read a path from left to right. Each part is inside the part before it, so Music is inside Comet."),
        learn("Where am I?", "<p>The prompt already shows a path: the folder you are in now. This is called the <strong>current folder</strong>. The command <code>cd</code>, typed alone, shows it too.</p>",
              code=["cd"], cmd={"start": COMET}, after="<p>Commands work in the current folder, unless you tell them another place.</p>",
              cheat=cheat(("cd", "Shows the current folder"))),
        fill("Complete the path of the file monday.txt, which is in Comet, then Shows, then Breakfast.", ["C:\\Users\\Sam\\Comet[[\\]]Shows\\[[Breakfast]]\\monday.txt"], ["/", "Sports"], "A path uses the backslash \\ between its parts. The folders are written in order, from the outside to the inside."),
        task("Your turn: write the address", "<p>The station manager asks where the news jingle is. The file is called <code>news.wav</code>. It is in the folder <code>Jingles</code>, which is in <code>Comet</code>. Comet is in <code>Sam</code>, Sam is in <code>Users</code>, and Users is on drive <code>C:</code>.</p>"
             + steps("Type <code>echo</code>, a space, and then the full path of the file.", "Press Enter, then press <strong>Submit</strong>."),
             [check("typed", "Shows the full path of news.wav", "Start with C:\\ and put a \\ between the parts. The order is Users, Sam, Comet, Jingles, news.wav.", pattern=r'^echo "?c:\\users\\sam\\comet\\jingles\\news\.wav"?$')],
             ["echo C:\\Users\\Sam\\Comet\\Jingles\\news.wav"], "Start with echo C:\\Users and go on, one folder at a time. End with the name of the file."),
        learn("What you know now", "<p>Every file has an address. Next you will look inside a folder.</p>",
              remember=["A drive has a letter, such as <code>C:</code>. Its top folder is the root, <code>C:\\</code>.", "A path is an address: drive, folders, then the file, with <code>\\</code> between them.", "The prompt shows the folder you are in."]),
    ),
    lesson("list-with-dir", "Look Inside with dir", "List the files in a folder, and read the date, size and name of each one.",
        learn("The dir command", "<p><code>dir</code> is short for directory. It lists what is in the current folder.</p>", code=["dir"], cmd={"start": MUSIC},
              after="<p>Each line in the middle is one file or folder. At the end, dir counts them and shows the free space on the drive.</p>", cheat=cheat(("dir", "Lists the files and folders"))),
        learn("Read one line", "<p>Look at the list for the Comet folder:</p>" + screen("dir", start=COMET)
              + table(["Part", "What it tells you"], ["Date and time", "When it was last changed."], ["&lt;DIR&gt;", "This is a folder, not a file."], ["A number", "The size of a file, in bytes."], ["The last part", "The name."])
              + "<p>The lines <code>.</code> and <code>..</code> are not real folders that you made. <code>.</code> means this folder, and <code>..</code> means the folder above.</p><p>Your own PC may write the date and time in another style.</p><!--term-->",
              terms=[term("Byte", "A small unit of file size. One letter of plain text needs about one byte.", "1,000 bytes is about 1 KB")],
              cheat=cheat(("<DIR>", "Marks a folder in the list"))),
        quiz("A line in a dir list has <DIR> before the name Jingles. What is Jingles?", ["A folder", "A music file", "A drive", "A command"], "<DIR> marks a folder. A file has its size there instead."),
        learn("Names only: dir /b", "<p>Sometimes you only need the names. The switch <code>/b</code> (bare) leaves out everything else.</p>", code=["dir /b"], cmd={"start": COMET},
              cheat=cheat(("dir /b", "Lists only the names"))),
        learn("Wide list: dir /w", "<p>The switch <code>/w</code> (wide) puts several names on each line. Folders are shown in square brackets.</p>", code=["dir /w"], cmd={"start": COMET},
              cheat=cheat(("dir /w", "Lists names side by side"))),
        quiz("What will this show?", ["good-morning.wav, news.wav and weather.wav, one per line", "The three names with their dates and sizes", "Only the number of files", "The path of the Jingles folder"], "The switch /b shows only the names, one on each line.", predict=True, code=["dir /b"], cmd={"start": JINGLES}),
        task("Your turn: the biggest song", "<p>You are in the Music folder. The station manager wants to know which song file is the biggest.</p>"
             + steps("List the folder with <code>dir</code> and compare the sizes.", "Type <code>echo</code> and the name of the biggest file.", "Then list the folder again with <strong>names only</strong>."),
             [check("typed", "Lists the folder with sizes", "Type dir with no switch, so you can see the sizes.", pattern=r"^dir( \.)?$"),
              check("typed", "Names the biggest file with echo", "Compare the numbers in front of the names. Then type echo and that name.", pattern=r'^echo "?slow-tide(\.mp3)?"?$'),
              check("typed", "Lists only the names", "Add the switch /b to dir.", pattern=r"^dir\s*/b( \.)?$")],
             ["dir", "echo slow-tide.mp3", "dir /b"], "The size is the number just before each name. Look for the largest number.", cmd={"start": MUSIC}),
        learn("What you know now", "<p>You can now see what is in the current folder. Next you will move to other folders.</p>",
              remember=["<code>dir</code> lists files and folders. <code>&lt;DIR&gt;</code> marks a folder.", "<code>dir /b</code> shows only names. <code>dir /w</code> shows them side by side."]),
    ),
    lesson("move-with-cd", "Move Around with cd", "Go into folders and back out again, use the Tab key and handle names with spaces.",
        learn("Go into a folder", "<p><code>cd</code> means change directory. Type it, a space, and the name of a folder that is in the current folder.</p>", code=["cd Comet", "cd Music", "dir /b"],
              after="<p>Watch the prompt. It grows each time you go deeper.</p>", cheat=cheat(("cd Music", "Goes into the folder Music"))),
        learn("Go back up", "<p><code>cd ..</code> goes up one folder. <code>cd \\</code> goes straight to the root of the drive.</p>", code=["cd ..", "cd \\", "cd"], cmd={"start": MUSIC},
              image=pic("up-and-down.svg", "Arrows show cd with a folder name going down one folder, cd and two dots going up one folder, and cd and a backslash going to the root."),
              cheat=cheat(("cd ..", "Goes up one folder"), ("cd \\", "Goes to the root of the drive"))),
        quiz("What will this show?", ["C:\\Users\\Sam", "C:\\Users\\Sam\\Comet\\Music", "C:\\Users", "C:\\"], "Each cd .. goes up one folder: from Music to Comet, then from Comet to Sam. cd alone shows the current folder.", predict=True, code=["cd ..", "cd ..", "cd"], cmd={"start": MUSIC}),
        learn("Names with spaces need quotes", "<p>One folder is called <code>Old Stuff</code>. A space usually separates the parts of a command, so <code>dir</code> thinks these are two names:</p>"
              + screen("dir Old Stuff", start=COMET) + "<p>Put <strong>quote marks</strong> round the whole name. Then it is one name.</p>", code=['dir "Old Stuff"'], cmd={"start": COMET},
              after="<p><code>cd</code> is kinder: it also works without the quotes. Most commands do not, so use quotes every time.</p>", cheat=cheat(('"Old Stuff"', "Quotes keep a name with spaces together"))),
        learn("Let the Tab key type for you", "<p>Type the start of a name, then press <strong>Tab</strong>. The PC finishes the name. Press Tab again for the next name that fits.</p>"
              + steps("Type <code>cd Ol</code>", "Press Tab. You see <code>cd \"Old Stuff\"</code>", "Press Enter.")
              + "<p>Tab also adds the quote marks, and it saves you from spelling mistakes. On a phone, use the Tab button under the window.</p>", cheat=cheat(("Tab", "Finishes a file or folder name"))),
        task("Your turn: go to Old Stuff", "<p>You start in the Music folder. Go to the folder <code>Old Stuff</code>, which is in Comet, next to Music. First go up, then go in. Then list the files there.</p>",
             [check("cwd", "Ends in the folder Old Stuff", "Go up with cd .. and then use cd with the name Old Stuff.", path=OLD),
              check("output_has", "Lists the files in Old Stuff", "When the prompt shows Old Stuff, type dir.", text="song-list-2024.txt")],
             ["cd ..", 'cd "Old Stuff"', "dir"], "Music and Old Stuff are side by side. To get from one to the other, you go up one folder first.", cmd={"start": MUSIC}),
        task("Spot the bug: the helper's note", "<p>You start in Comet. An old note says: \"To see the Breakfast files, type <code>cd Breakfast</code> and then <code>dir</code>.\" It fails, because Breakfast is not directly in Comet. It is inside <code>Shows</code>.</p>"
             "<p>Get to the Breakfast folder, one step at a time, and list it.</p>",
             [check("cwd", "Ends in the folder Breakfast", "First go into Shows, then into Breakfast.", path=BREAKFAST),
              check("output_has", "Lists the Breakfast files", "When the prompt shows Breakfast, type dir.", text="guests.txt")],
             ["cd Shows", "cd Breakfast", "dir"], "cd can only see a folder by its name when it is in the current folder.", cmd={"start": COMET}),
        learn("What you know now", "<p>You can walk through the whole folder tree. Next you will take shortcuts.</p>",
              remember=["<code>cd name</code> goes in, <code>cd ..</code> goes up, <code>cd \\</code> goes to the root.", "Put quote marks round names with spaces.", "Press Tab to finish a long name."]),
    ),
    lesson("full-and-short-paths", "Short Paths, Full Paths and Drives", "Jump straight to a deep folder, and move to another drive.",
        learn("Two kinds of path", "<p>A <strong>full path</strong> starts with the drive and the root, such as <code>C:\\Users\\Sam\\Comet\\Jingles</code>. It works from any folder.</p>"
              "<p>A <strong>short path</strong> starts at the current folder, such as <code>Shows\\Sports</code>. It is shorter, but it only works from the right place. Books also call these <strong>absolute</strong> and <strong>relative</strong> paths.</p><!--term--><!--term-->",
              terms=[term("Full path", "A path that starts at the drive. Also called an absolute path.", "C:\\Users\\Sam\\Comet"), term("Short path", "A path that starts where you are. Also called a relative path.", "Shows\\Sports")],
              image=pic("two-kinds-of-path.svg", "A full path starts at drive C: and goes down to Jingles. A short path starts in Music, goes up to Comet and down to Jingles.")),
        learn("Jump more than one folder", "<p>Give <code>cd</code> a whole path, and it goes there in one step.</p>", code=["cd Shows\\Sports", "cd C:\\Users\\Sam\\Comet\\Logs"], cmd={"start": COMET},
              after="<p>The first line uses a short path. The second uses a full path.</p>", cheat=cheat(("cd Shows\\Sports", "Goes two folders down"))),
        learn("Dots inside a path", "<p>You can use <code>..</code> in a path too. <code>..\\Jingles</code> means: go up one folder, then into Jingles. <code>.</code> means the folder you are in.</p>",
              code=["cd ..\\Jingles", "dir /b ."], cmd={"start": MUSIC}, cheat=cheat(("..\\Jingles", "Up one folder, then into Jingles"), (".", "The current folder"))),
        quiz("You are in C:\\Users\\Sam\\Comet\\Shows\\Sports. Where does cd ..\\Breakfast take you?", ["C:\\Users\\Sam\\Comet\\Shows\\Breakfast", "C:\\Users\\Sam\\Comet\\Breakfast", "C:\\Users\\Sam\\Comet\\Shows\\Sports\\Breakfast", "C:\\Breakfast"], "The two dots go up from Sports to Shows. Then the path goes into Breakfast."),
        learn("Change to another drive", "<p>To move to another drive, type only its letter and a colon. This PC also has a drive <code>D:</code>, with a folder called Archive.</p>", code=["D:", "dir", "C:"], cmd={"add": ARCHIVE},
              after="<p>Each drive remembers its own current folder. A real PC may not have a drive D:.</p>", cheat=cheat(("D:", "Changes to drive D:"), ("C:", "Changes back to drive C:"))),
        learn("Drive and folder together: cd /d", "<p>Look what happens with <code>cd</code> alone:</p>" + screen("cd D:\\Archive", "cd", add=ARCHIVE)
              + "<p>The prompt did not change. <code>cd</code> set the folder on D:, but you are still on C:. Add the switch <code>/d</code> (drive) to change both.</p>", code=["cd /d D:\\Archive"], cmd={"add": ARCHIVE},
              cheat=cheat(("cd /d D:\\Archive", "Goes to a folder on another drive"))),
        task("Your turn: two jumps", "<p>You start in the Breakfast folder.</p>" + steps("Go to the <code>Logs</code> folder of Comet with <strong>one</strong> command, and list it.", "Then go to <code>D:\\Archive</code> with <strong>one</strong> command."),
             [check("output_has", "Lists the files in Logs", "Go to Logs, then type dir. Logs is two folders up from Breakfast, then down.", text="wednesday.log"),
              check("typed", "Reaches Logs with one command", "Use one cd command, with a full path or with .. twice.", pattern=r'^cd(\s*/d)?\s*"?(\.\.\\\.\.\\logs|(c:)?\\users\\sam\\comet\\logs)\\?"?$'),
              check("cwd", "Ends in D:\\Archive", "Add /d to cd, so that the drive changes too.", path="D:\\Archive")],
             ["cd ..\\..\\Logs", "dir", "cd /d D:\\Archive"], "From Breakfast, go up twice to reach Comet. For the other drive, use cd /d.", cmd={"start": BREAKFAST, "add": ARCHIVE}),
        learn("What you know now", "<p>You can now go anywhere in one step.</p>",
              remember=["A full path starts at the drive. A short path starts where you are.", "<code>..</code> is the folder above, and <code>.</code> is this folder.", "Use <code>cd /d</code> to change drive and folder together."]),
    ),
    lesson("look-without-going", "Look Around Without Moving", "Draw the folder tree, look into other folders and find a lost file.",
        learn("Draw the folders: tree", "<p>The command <code>tree</code> draws the folders inside the current folder.</p>", code=["tree"], cmd={"start": COMET},
              after="<p>Lines show which folder is inside which.</p>", cheat=cheat(("tree", "Draws the folders"))),
        learn("Show the files too: tree /f", "<p>Add <code>/f</code> (files) to see the files in each folder.</p>", code=["tree /f"], cmd={"start": SHOWS},
              after="<p>On a big folder the list can be very long. Press <strong>Ctrl + C</strong> to stop it on a real PC.</p>", cheat=cheat(("tree /f", "Draws folders and files"))),
        learn("dir for another folder", "<p>You do not have to go to a folder to look inside. Give <code>dir</code> the path.</p>", code=["dir Jingles", "dir /b Shows\\Breakfast"], cmd={"start": COMET},
              after="<p>The prompt stays the same: you did not move.</p>", cheat=cheat(("dir Jingles", "Lists another folder"))),
        quiz("You are in Comet and you type dir Logs. Where are you afterwards?", ["Still in Comet", "In the Logs folder", "In the root of C:", "In Sam"], "dir only looks. Only cd moves you."),
        learn("Find a lost file: dir /s", "<p>The switch <code>/s</code> (subfolders) searches the current folder and every folder inside it. Give the name of the file you want.</p>", code=["dir /s friday.txt"], cmd={"start": COMET},
              after="<p>The line <code>Directory of</code> above the file tells you where it is.</p><p>Add <code>/b</code> too, and you get just the full path:</p>" + screen("dir /s /b friday.txt", start=COMET),
              cheat=cheat(("dir /s name", "Searches this folder and all inside it"), ("dir /s /b name", "Shows the full path of what it finds"))),
        quiz("What will this show?", ["The full path of news.wav", "Only the word news.wav", "All the files in Comet", "An error, because news.wav is not in Comet"], "/s looks in every folder inside Comet, and /b with /s shows the full path.", predict=True, code=["dir /s /b news.wav"], cmd={"start": COMET}),
        task("Your turn: find the guest list", "<p>You are in Comet. Somewhere inside it is the file <code>guests.txt</code>.</p>" + steps("Search for it with <code>dir</code>.", "Then list the folder where it is, <strong>without</strong> moving there."),
             [check("typed", "Searches all the folders", "Use dir with /s and the name guests.txt.", pattern=r'^dir\b.*/s'),
              check("output_has", "Lists the folder that holds guests.txt", "Read the line Directory of. Then type dir and the path to that folder, or dir with its full path.", text=["monday.txt", "tuesday.txt"]),
              check("cwd", "You are still in Comet", "Do not use cd here. Go back with cd \\Users\\Sam\\Comet", path=COMET, given=True)],
             ["dir /s guests.txt", "dir Shows\\Breakfast"], "The switch for searching is /s. After that, give dir the short path of the folder you found.", cmd={"start": COMET}),
        learn("What you know now", "<p>You can see the shape of the folders and find a file that is lost.</p>",
              remember=["<code>tree</code> draws folders, and <code>tree /f</code> adds the files.", "<code>dir path</code> looks without moving.", "<code>dir /s name</code> finds a lost file."]),
    ),
    lesson("section-2-quiz-and-project", "Section 2 Quiz and Project", "Check what you know, then find the missing jingle at Comet FM.",
        quiz("Which of these is a full path?", ["C:\\Users\\Sam\\Comet", "Comet\\Music", "..\\Jingles", "Music"], "A full path starts with the drive and the root."),
        quiz("Which command takes you up one folder?", ["cd ..", "cd \\", "cd .", "dir .."], "cd .. goes up one folder. cd \\ goes all the way to the root."),
        quiz("You want to search every folder inside Comet for a file. Which switch does dir need?", ["/s", "/b", "/w", "/d"], "/s means that the folders inside are searched too."),
        quiz("Why does dir Old Stuff fail?", ["The space splits it into two names, so it needs quotes", "dir cannot list a folder with old files", "The name must be all in capitals", "Folders can only be listed with tree"], "Quote marks keep a name with spaces together."),
        task("Project: the missing jingle", "<p>The show starts soon, and the jingle <code>comet-theme.wav</code> is not in the Jingles folder. Somebody put it somewhere else in Comet. You start in your own folder, <code>C:\\Users\\Sam</code>.</p>"
             + steps("Go to the Comet folder.", "Search all its folders for <code>comet-theme.wav</code>.", "Go to the folder where the file is.", "Prove that it is there: list that folder."),
             [check("typed", "Searches all the folders", "Use dir with /s and the name of the file, from the Comet folder.", pattern=r'^dir\b.*/s'),
              check("cwd", "Ends in the folder with the jingle", "Read the line Directory of. Use cd to go there, with quotes or the Tab key.", path=LOST),
              check("output_has", "Lists that folder", "When the prompt shows that folder, type dir with no name after it.", text="notes.txt")],
             ["cd Comet", "dir /s comet-theme.wav", 'cd "Old Stuff\\from studio laptop"', "dir"], "First cd, then dir /s. The folder names have spaces, so the Tab key helps.", cmd={"add": THEME}, project=True),
        learn("Found it", "<p>You found the jingle without opening a single window. In Section 4 you will move files like this one to the right place.</p><p>Next, Section 3: make your own folders and files.</p>"),
    ),
]
if __name__ == "__main__":
    write(2, L)
