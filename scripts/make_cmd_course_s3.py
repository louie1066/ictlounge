"""Command Prompt course, Section 3: Make and Read Files. See cmd_course_lib.py."""
from cmd_course_lib import *

SHOWS = COMET + "\\Shows"
BREAKFAST = SHOWS + "\\Breakfast"
LOGS = COMET + "\\Logs"
NAMES = ["Mia", "Omar", "Chen", "Ava", "Luca", "Priya", "Noah", "Zara"]
ROTA = "Studio rota\n" + "".join(f"Week {n}: {NAMES[n % 8]}\n" for n in range(1, 31))
LONG = {COMET + "\\rota.txt": ROTA}

PICTURES = {
    "nested-folders.svg": "One command at the top in a dark box: mkdir Shows\\Drama\\Scripts. Below it, three folders drawn one inside the next: Shows (label 'was already there'), inside it Drama (label 'new'), inside that Scripts (label 'new'). The two new folders are in a second colour.",
    "write-or-add.svg": "Two columns, each starting with a paper file that has the lines 'Mia' and 'Omar'. Left column, arrow labelled '> writes new' leading to a file with only the line 'Chen'; the old lines are crossed out, with a warning triangle. Right column, arrow labelled '>> adds' leading to a file with the lines 'Mia', 'Omar', 'Chen'.",
    "file-extensions.svg": "Five file icons in a row, each with a name and a short label under it: notes.txt 'plain text', monday.log 'plain text', rocket-ride.mp3 'sound', studio.jpg 'picture', player.exe 'program'. In each name the part after the dot is in a second colour, with one bracket over them all labelled 'extension'.",
}

L = [
    lesson("make-folders", "Make Folders with mkdir", "Make one folder, several folders, or a whole chain of folders with one line.",
        learn("A new folder", "<p><code>mkdir</code> means make directory. Type it, a space, and the name for the new folder. The short name <code>md</code> does the same.</p>", code=["mkdir Interviews", "dir /b"], cmd={"start": COMET},
              after="<p>No message means that it worked. <code>dir</code> shows the new folder.</p>", cheat=cheat(("mkdir Interviews", "Makes a folder"), ("md Interviews", "The same, shorter"))),
        learn("Several folders, or a chain", "<p>Give several names, and you get several folders. Give a path, and the PC makes every folder on the way that is missing.</p>",
              code=["mkdir Posters Photos", "mkdir Shows\\Drama\\Scripts", "tree"], cmd={"start": COMET},
              image=pic("nested-folders.svg", "The command mkdir with the path Shows, Drama, Scripts makes the two folders that are missing, one inside the other."),
              cheat=cheat(("mkdir Posters Photos", "Makes two folders"), ("mkdir A\\B\\C", "Makes a chain of folders"))),
        quiz("What will dir /b show?", ["Blue and Sky, as two folders", "One folder called Blue Sky", "Only Blue", "An error message"], "A space separates names. Without quote marks, mkdir makes two folders.", predict=True, code=["mkdir Blue Sky", "dir /b"], cmd={"start": HOME + "\\Downloads"}),
        learn("Names with spaces", "<p>For one folder with a space in its name, use quote marks, as you did with <code>dir</code> and <code>cd</code>.</p>", code=['mkdir "Night Music"', "dir /b"], cmd={"start": COMET},
              cheat=cheat(('mkdir "Night Music"', "One folder with a space in its name"))),
        learn("Names that are not allowed", "<p>A file or folder name cannot contain any of these signs:</p><p><code>\\ / : * ? \" &lt; &gt; |</code></p><p>Each of them has another job. You get an error if you try:</p>"
              + screen('mkdir "Why?"', start=COMET) + "<p>You also get an error if the name is already used:</p>" + screen("mkdir Music", start=COMET)
              + "<p>Windows keeps a few names for itself, such as <code>CON</code> and <code>NUL</code>. Do not use them. The practice PC does not check every one of these rules. A real PC does.</p>",
              cheat=cheat(("already exists", "The name is taken. Choose another"))),
        quiz("Which of these names can a folder have?", ["Show 2 plans", "Show: plans", "Show? plans", "Show * plans"], "Letters, numbers and spaces are fine. The signs : ? and * are not allowed."),
        task("Your turn: folders for the drama club", "<p>You start in Comet. The drama club gets a place for its show. With <strong>one</strong> command, make the folder <code>Drama</code> inside <code>Shows</code>, and a folder <code>Scripts</code> inside Drama.</p>",
             [check("exists", "There is a folder Shows\\Drama", "Use mkdir with the path, starting with Shows.", path="Shows\\Drama", **{"is": "dir"}),
              check("exists", "It holds a folder Scripts", "Add \\Scripts to the end of the path.", path="Shows\\Drama\\Scripts", **{"is": "dir"})],
             ["mkdir Shows\\Drama\\Scripts"], "A path with backslashes makes all the missing folders in one go.", cmd={"start": COMET}),
        task("Spot the bug: the radio plays", "<p>A note says: <code>mkdir Radio Plays</code>. The writer wanted <strong>one</strong> folder called <code>Radio Plays</code> inside Shows, but that line makes two.</p><p>You start in the Shows folder. Make the folder correctly.</p>",
             [check("exists", "There is one folder called Radio Plays", "Put quote marks round the whole name.", path="Radio Plays", **{"is": "dir"})],
             ['mkdir "Radio Plays"'], "The space splits the name. What keeps a name together?", cmd={"start": SHOWS}),
        learn("What you know now", "<p>You can build folders much faster than by clicking. Next, you will put files in them.</p>",
              remember=["<code>mkdir</code> makes folders. A path makes a whole chain.", "Use quote marks for one name with spaces.", "These signs are not allowed in names: <code>\\ / : * ? \" &lt; &gt; |</code>"]),
    ),
    lesson("write-files-with-echo", "Write Files with echo", "Make a text file from the command line, and add lines to it without losing the old ones.",
        learn("Send the words to a file", "<p><code>echo</code> shows words on the screen. The sign <code>&gt;</code> sends them into a file instead. Put a space before it.</p><p>To check the file, use <code>type</code>. It shows the text in a file.</p><!--term-->",
              terms=[term("Redirect", "To send what a command shows to another place, such as a file.", "echo Hi > hello.txt")],
              code=["echo Welcome to the show > welcome.txt", "type welcome.txt"], cmd={"start": COMET},
              cheat=cheat(("echo Hi > a.txt", "Writes a new file"), ("type a.txt", "Shows the text of a file"))),
        learn("Warning: > replaces everything", "<p>If the file is already there, <code>&gt;</code> removes all the old text and writes the new text. It does <strong>not</strong> ask. You cannot undo it.</p>"
              + screen("echo Mia > list.txt", "echo Omar > list.txt", "type list.txt", start=COMET)
              + "<p>Mia is gone. A safe habit: before you use <code>&gt;</code> with a name, run <code>dir</code> to see if that file is there already.</p>"),
        learn("Add a line with >>", "<p>Two signs, <code>&gt;&gt;</code>, <strong>add</strong> the text to the end of the file. The old lines stay. If the file is not there, it is made.</p>",
              code=["echo Mia > list.txt", "echo Omar >> list.txt", "type list.txt"], cmd={"start": COMET},
              image=pic("write-or-add.svg", "One sign > replaces the old text of a file. Two signs >> keep the old text and add a line."),
              cheat=cheat(("echo Hi >> a.txt", "Adds a line to the end of a file"))),
        quiz("What will the file show?", ["Two lines: Tea and Juice", "Three lines: Water, Tea and Juice", "One line: Juice", "One line: Water"], "The second line uses >, so it replaces Water with Tea. The third line uses >>, so it adds Juice.", predict=True,
             code=["echo Water > drinks.txt", "echo Tea > drinks.txt", "echo Juice >> drinks.txt", "type drinks.txt"], cmd={"start": COMET}),
        fill("Make a new file with a first line, then add a second line.", ["echo Monday [[>]] days.txt", "echo Tuesday [[>>]] days.txt"], ["<", "&&"], "> writes a new file. >> adds to the end."),
        task("Your turn: add a guest", "<p>You are in the Breakfast folder. The file <code>guests.txt</code> holds the guest list. A new guest, <code>Sam</code>, is coming.</p>"
             "<p>Add <code>Sam</code> to the end of the list. <strong>Keep the other names.</strong> Then show the file.</p>",
             [check("file_has", "Sam is added, and the old names are still there", "Use two signs, >>. If names are missing, start the task again and do not use a single >.", path="guests.txt", text=["Mia", "Omar", "Chen", "Ava", "Sam"]),
              check("output_has", "Shows the list", "Use type with the name of the file.", text=["Mia", "Sam"])],
             ["echo Sam >> guests.txt", "type guests.txt"], "Which sign adds, and which sign replaces?", cmd={"start": BREAKFAST}),
        task("Your turn: a sign for the studio door", "<p>You are in Comet. Make a new file <code>door.txt</code> with two lines:</p><p><code>On air<br>Please be quiet</code></p><p>Then show the file.</p>",
             [check("file_is", "door.txt has exactly the two lines", "Write the first line with > and the second with >>. Check the spelling.", path="door.txt", text=["On air", "Please be quiet"]),
              check("output_has", "Shows the file", "Use type door.txt", text=["On air", "Please be quiet"])],
             ["echo On air > door.txt", "echo Please be quiet >> door.txt", "type door.txt"], "One echo for each line. The first makes the file, the second adds to it.", cmd={"start": COMET}),
        learn("What you know now", "<p>You can write files without opening a program. Next, you will read files of all kinds.</p>",
              remember=["<code>&gt;</code> makes a file or replaces all its text, without asking.", "<code>&gt;&gt;</code> adds a line at the end.", "<code>type</code> shows the text in a file."]),
    ),
    lesson("read-files", "Read Files with type and more", "Read one file or several, page through a long one, and learn what a file extension tells you.",
        learn("Read one file, or two", "<p><code>type</code> shows a text file in the window. It does not change the file. Give two names, and you see both, each with its name above.</p>",
              code=["type monday.txt", "type monday.txt tuesday.txt"], cmd={"start": BREAKFAST}, cheat=cheat(("type a.txt b.txt", "Shows two files, one after the other"))),
        learn("Long files: more", "<p><code>type</code> shows everything at once, so a long file runs off the top of the window. <code>more</code> shows one screen, then waits.</p>"
              + screen("more rota.txt", start=COMET, add=LONG) + "<p>Press the <strong>Space bar</strong> for the next page. Press <strong>Ctrl + C</strong> to stop. A real PC fits each page to the size of the window.</p>",
              cheat=cheat(("more a.txt", "Shows a long file page by page"), ("Space bar", "Next page"))),
        learn("Extensions", "<p>Most file names end with a dot and a few letters, such as <code>.txt</code>. This is the <strong>extension</strong>. It tells Windows what kind of file it is.</p><!--term-->"
              + table(["Extension", "Kind of file"], [".txt and .log", "Plain text"], [".mp3 and .wav", "Sound"], [".jpg", "Picture"], [".exe", "Program"])
              + "<p>File Explorer often hides extensions. <code>dir</code> always shows them. Changing the extension does not change what is inside the file.</p>",
              terms=[term("Extension", "The letters after the last dot of a file name.", "txt in notes.txt")],
              image=pic("file-extensions.svg", "Five files with their extensions: txt and log are plain text, mp3 is sound, jpg is a picture and exe is a program."),
              cheat=cheat((".txt", "A plain text file"))),
        quiz("You use type on the file rocket-ride.mp3. What do you see?", ["Strange signs, because it is not a text file", "The words of the song", "The song starts to play", "Nothing, and the file is deleted"], "type shows what is stored in a file. A sound file does not hold readable text. Your file is not harmed."),
        learn("Text files only", "<p>Use <code>type</code> and <code>more</code> for plain text. A log file is plain text too: a diary that a program writes about its work.</p>", code=["type monday.log"], cmd={"start": LOGS},
              after="<p>Comet Player writes these logs. You will search them in Section 6.</p>"),
        quiz("Which file can you read with type?", ["wednesday.log", "weather.wav", "studio.jpg", "player.exe"], "A log file is plain text. The others hold sound, a picture and a program."),
        task("Your turn: what went wrong on Wednesday?", "<p>You are in the Logs folder. Read the file <code>wednesday.log</code>. Find the <strong>first</strong> line with <code>ERROR</code>.</p>"
             "<p>Then write the time of that error into a new file called <code>answer.txt</code>, such as <code>06:15</code>.</p>",
             [check("output_has", "Reads the Wednesday log", "Use type wednesday.log", text="slow-tide.mp3"),
              check("file_is", "answer.txt holds the time of the first error", "Look for the first line with ERROR and write only its time with echo and >.", path="answer.txt", text=["07:30"])],
             ["type wednesday.log", "echo 07:30 > answer.txt"], "Each line starts with the time. Read from the top until you see ERROR.", cmd={"start": LOGS}),
        task("Your turn: the last week of the rota", "<p>You are in Comet. The file <code>rota.txt</code> is long. Read it with <code>more</code> and press Space until the end.</p>"
             "<p>Who works in <strong>Week 30</strong>? Write the name into a new file called <code>week30.txt</code>.</p>",
             [check("typed", "Reads the file page by page", "Use more rota.txt and press the Space bar until the prompt is back.", pattern=r'^more "?(\.\\)?rota\.txt"?$'),
              check("file_is", "week30.txt holds the right name", "Read to the last line, then use echo, the name, and > week30.txt", path="week30.txt", text=["Noah"])],
             ["more rota.txt", " ", "echo Noah > week30.txt"], "The last line of the file is Week 30.", cmd={"start": COMET, "add": LONG}),
        learn("What you know now", "<p>You can read any plain text file. Next, you will write longer texts in Notepad.</p>",
              remember=["<code>type</code> shows a text file, and <code>more</code> shows it page by page.", "The extension, such as <code>.txt</code>, tells you the kind of file.", "Sound, picture and program files show only strange signs."]),
    ),
    lesson("write-with-notepad", "Longer Texts in Notepad", "Open Notepad from the Command Prompt, save your text and add empty lines.",
        learn("Open Notepad with a file name", "<p>Writing ten lines with <code>echo</code> is slow. <strong>Notepad</strong> is a simple program for plain text. Open it with the name of your file.</p><!--term-->"
              "<p>Type the line below. On the practice PC, a Notepad box opens on this page. On a real PC, the Notepad window opens, and it may ask you to create the file. Say yes.</p>",
              terms=[term("Text editor", "A program for writing and changing plain text.", "Notepad")],
              code=["notepad welcome.txt"], cmd={"start": COMET}, cheat=cheat(("notepad a.txt", "Opens a text file in Notepad"))),
        learn("Save, then check", "<p>Text in Notepad is not in the file until you <strong>save</strong> it. Press the Save button on the practice PC, or <strong>Ctrl + S</strong> on a real PC. Then go back to the window and use <code>type</code>.</p>"
              "<p>These are the lines of a file. Try them:</p>", code=["Breakfast Show ideas", "Ask a teacher to read the weather", "Play a song from each class"], cmd={"start": COMET, "edit": "ideas.txt", "run": ["type ideas.txt"]},
              cheat=cheat(("Ctrl + S", "Saves the file in Notepad"))),
        quiz("You wrote in Notepad, but type shows the old text. What is the most likely reason?", ["You did not save the file", "type can only read new files", "Notepad files cannot be read", "The PC must restart first"], "Notepad changes the file only when you save."),
        learn("An empty line: echo.", "<p><code>echo</code> alone does not print an empty line. It tells you a setting instead. Type <code>echo.</code> with a dot and no space.</p>", code=["echo News", "echo.", "echo Weather"],
              after="<p>You can send it to a file too, to leave a gap between two parts.</p>" + screen("echo News > plan.txt", "echo.>> plan.txt", "echo Weather >> plan.txt", "type plan.txt", start=COMET),
              cheat=cheat(("echo.", "Shows an empty line"), ("echo.>> a.txt", "Adds an empty line to a file"))),
        quiz("What will the screen show?", ["Hello, an empty line, then Goodbye", "Hello, a dot, then Goodbye", "Hello, ECHO is on, then Goodbye", "Hello and Goodbye on one line"], "echo. with a dot prints an empty line.", predict=True, code=["echo Hello", "echo.", "echo Goodbye"]),
        task("Your turn: a welcome note", "<p>A new helper starts soon. Write a note in <code>welcome.txt</code> with Notepad. It has exactly three lines:</p><p><code>Welcome to Comet FM<br>The studio opens at 7<br>Ask Sam for help</code></p>"
             "<p>Save it, type <code>type welcome.txt</code> in the window to check it, then press <strong>Submit</strong>.</p>",
             [check("file_is", "welcome.txt has exactly the three lines", "Compare your lines with the task, letter by letter. Then save the file.", path="welcome.txt", text=["Welcome to Comet FM", "The studio opens at 7", "Ask Sam for help"])],
             ["Welcome to Comet FM", "The studio opens at 7", "Ask Sam for help"], "Press Enter in Notepad to start a new line.", cmd={"start": COMET, "edit": "welcome.txt", "file": [], "run": ["type welcome.txt"]}),
        task("Your turn: a gap in the running order", "<p>You are in Comet. Make the file <code>order.txt</code> with <code>echo</code>. It has three lines: the word <code>Music</code>, then an <strong>empty line</strong>, then the word <code>Sport</code>.</p>",
             [check("file_is", "Music, an empty line, then Sport", "Use > for Music, echo.>> for the empty line, and >> for Sport.", path="order.txt", text=["Music", "", "Sport"])],
             ["echo Music > order.txt", "echo.>> order.txt", "echo Sport >> order.txt"], "Three commands, one for each line. The middle one is echo with a dot.", cmd={"start": COMET}),
        learn("What you know now", "<p>Use <code>echo</code> for a line or two, and Notepad for longer texts.</p>",
              remember=["<code>notepad name.txt</code> opens or makes a text file.", "Save in Notepad before you check the file.", "<code>echo.</code> makes an empty line."]),
    ),
    lesson("section-3-quiz-and-project", "Section 3 Quiz and Project", "Check what you know, then build a home for the new show.",
        quiz("Which command makes one folder called Quiz Night?", ["mkdir \"Quiz Night\"", "mkdir Quiz Night", "mkdir Quiz\\Night", "echo Quiz Night"], "Quote marks keep the two words together. A backslash would make a folder inside a folder."),
        quiz("A file has five lines. You type echo Bye > on that file name. How many lines are there now?", ["One", "Six", "Five", "None"], "One > replaces all the old text with the new line."),
        quiz("Which command is the better way to read a very long text file?", ["more", "mkdir", "echo", "tree"], "more stops after each screen, so you have time to read."),
        quiz("echo. with a dot shows an empty line.", ["True", "False"], "True. echo alone tells you whether echo is on. With a dot it shows an empty line."),
        task("Project: a home for the new show", "<p>Comet FM starts a new evening show called <strong>Night Owls</strong>. You start in the Shows folder. Build its home:</p>"
             + steps("Make a folder <code>Night Owls</code>.", "Inside it, make the folders <code>Scripts</code> and <code>Sounds</code>.", "In Night Owls, make <code>about.txt</code> with two lines: <code>Night Owls</code> and <code>Fridays at 6</code>.",
                     "In Scripts, make <code>week1.txt</code> with the line <code>Good evening, Night Owls</code>.", "Show the whole tree with the files."),
             [check("exists", "The folder Scripts is in Night Owls", "Use mkdir with quote marks round Night Owls\\Scripts, and again for Sounds.", path="Night Owls\\Scripts", **{"is": "dir"}),
              check("exists", "The folder Sounds is there", "Make the folder Sounds inside Night Owls.", path="Night Owls\\Sounds", **{"is": "dir"}),
              check("file_is", "about.txt has the two lines", "Write it with > and then >> in the folder Night Owls.", path="Night Owls\\about.txt", text=["Night Owls", "Fridays at 6"]),
              check("file_is", "week1.txt has its line", "Put week1.txt inside the Scripts folder, with exactly the text in the task.", path="Night Owls\\Scripts\\week1.txt", text=["Good evening, Night Owls"]),
              check("output_has", "Shows the tree with the files", "Type tree /f at the end.", text=["about.txt", "week1.txt"])],
             ['mkdir "Night Owls\\Scripts" "Night Owls\\Sounds"', 'cd "Night Owls"', "echo Night Owls > about.txt", "echo Fridays at 6 >> about.txt", "echo Good evening, Night Owls > Scripts\\week1.txt", "tree /f"],
             "Start with mkdir and a path in quotes. Then cd into Night Owls, so that your paths are short.", cmd={"start": SHOWS}, project=True),
        learn("The show has a home", "<p>You made folders and files with a few lines. Next, Section 4: copy, move, rename and delete them.</p>"),
    ),
]
if __name__ == "__main__":
    write(3, L)
