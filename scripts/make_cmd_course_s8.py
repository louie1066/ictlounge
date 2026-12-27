"""Command Prompt course, Section 8: Batch Files. See cmd_course_lib.py."""
from cmd_course_lib import *

IN_COMET = {"start": COMET}


def bat(name, lines, run=None, inputs=None, add=None):
    """The cmd object of an example: a batch file in the Comet folder, and the command that runs it."""
    cmd = {"start": COMET, "edit": name, "run": [run or name]}
    if inputs:
        cmd["inputs"] = inputs
    if add:
        cmd["add"] = add
    return {"code": lines, "cmd": cmd}


def filecmd(name, start_lines, run=None, inputs=None, add=None):
    cmd = {"start": COMET, "edit": name, "file": start_lines, "run": [run or name]}
    if inputs:
        cmd["inputs"] = inputs
    if add:
        cmd["add"] = add
    return cmd


def has(text):
    return {"type": "output_has", "text": text}


def lacks(text):
    return {"type": "output_lacks", "text": text}


def runs(label, fail, command, checks, inputs=None, **more):
    return check("runs", label, fail, command=command, inputs=inputs or [], checks=checks, **more)


def code(label, fail, pattern, **more):
    return check("code_has", label, fail, pattern=pattern, **more)


QUIET = r"^\s*@echo off\s*$"

L = [
    lesson("your-first-batch-file", "Your First Batch File", "Put commands in a file, and run them all with one word.",
        learn("One word for many commands", "<p>In Section 1 you typed eight commands for the morning check. Tomorrow you would type them again.</p>"
              "<p>You can write the commands in a text file instead. The file name ends in <code>.bat</code>. When you run the file, the PC does the commands, one line after the other.</p><!--term-->",
              terms=[term("Batch file", "A text file with commands in it. The name ends in .bat", "hello.bat")],
              image=pic("batch-file.svg", "A text file called hello.bat with two commands. An arrow goes to a Command Prompt window that runs the two commands in order.")),
        learn("A file with two lines", "<p>Here is a file called <code>hello.bat</code>. Press <strong>Try it</strong> to run it.</p>",
              **bat("hello.bat", ["echo Hello", "echo Goodbye"]),
              after=bullets("<code>echo Hello</code> is line 1. The PC does it first.", "<code>echo Goodbye</code> is line 2. The PC does it next.", "Typing <code>hello.bat</code> in the window runs the file.")
              + "<p>Look at the result. The window also shows each command before it runs it. That is a bit untidy.</p>",
              cheat=cheat(("hello.bat", "Runs the batch file hello.bat"))),
        learn("Hide the commands: @echo off", "<p>Add one line at the top of the file. It tells the PC to show only the results.</p>",
              **bat("hello.bat", ["@echo off", "echo Hello", "echo Goodbye"]),
              after=bullets("<code>echo off</code> means: do not show the commands from now on.", "The <code>@</code> sign hides this first line too.", "<code>echo Hello</code> and <code>echo Goodbye</code> are the same as before.")
              + "<p>Start your batch files with this line.</p>",
              cheat=cheat(("@echo off", "Hides the commands. Only the results show"))),
        quiz("What will this show?", ["Only the words Tick and Tock", "Only the word off, then Tick", "Every command line, then Tick and Tock", "Nothing, because echo is off"],
             "@echo off hides the command lines. It does not hide the results of echo.", predict=True, **bat("clock.bat", ["@echo off", "echo Tick", "echo Tock"])),
        learn("An empty line", "<p>Text that is packed together is hard to read. You already know <code>echo.</code> with a dot. It prints an empty line.</p>",
              **bat("hello.bat", ["@echo off", "echo COMET FM", "echo.", "echo The show starts soon"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>echo COMET FM</code> shows the title.", "<code>echo.</code> leaves one empty line.", "<code>echo The show starts soon</code> shows the last line."),
              cheat=cheat(("echo.", "Shows an empty line"))),
        learn("Running your file", "<p>Go to the folder of the file. Then type its name. You can leave out <code>.bat</code>.</p>"
              + screen("hello", edit="hello.bat", file=["@echo off", "echo Hello"], start=COMET)
              + "<p><strong>On a real PC:</strong> type <code>notepad hello.bat</code>, say yes to make a new file, type your lines and save with Ctrl + S. A double click on the file runs it too.</p>"
              "<p><strong>Name your files with care.</strong> Do not call a file <code>echo.bat</code> or <code>ping.bat</code>. Do not use the name of any command, because the PC can mix them up.</p>"),
        fill("Complete the file so that it hides the commands and leaves an empty line.", ["[[@echo]] off", "echo News", "[[echo.]]", "echo Weather"], ["echo", "rem", "line"],
             "@echo off hides the commands. echo. prints an empty line."),
        task("Your turn: a welcome file", "<p>Write <code>welcome.bat</code> in Notepad. Then run it in the window.</p>"
             + steps("Hide the commands with <code>@echo off</code>.", "Show <strong>COMET FM</strong>.", "Show an empty line.", "Show <strong>Good morning!</strong>") + "<p>Press <strong>Submit</strong>.</p>",
             [code("Hides the commands", "Make the first line @echo off", QUIET),
              runs("Shows COMET FM, then Good morning!", "Use two echo lines: COMET FM first, then Good morning!", "welcome.bat", [has(["COMET FM", "Good morning!"]), lacks("echo Good")]),
              code("Leaves an empty line", "Add a line with echo. between the two texts.", r"^\s*echo\.\s*$")],
             ["@echo off", "echo COMET FM", "echo.", "echo Good morning!"], "You need four lines. The third one is echo with a dot.", cmd=filecmd("welcome.bat", [])),
        learn("What you know now", "<p>You can now save commands and run them again whenever you like.</p>",
              remember=["A batch file is a text file of commands. Its name ends in .bat", "Start it with <code>@echo off</code> to hide the commands.", "Run it by typing its name."]),
    ),
    lesson("notes-pause-and-titles", "Notes, Pause and Titles", "Leave notes in your file, stop it for a moment, and read files before you run them.",
        learn("Notes for people: rem", "<p>A line that starts with <code>rem</code> is a note. The PC does nothing with it. It helps the next person, and it helps you next month.</p><!--term-->",
              terms=[term("Comment", "A note inside a file for people to read. The PC ignores it.", "rem Morning check")],
              **bat("note.bat", ["@echo off", "rem This file greets the team", "echo Hello team"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>rem This file greets the team</code> is a note. You do not see it when the file runs.", "<code>echo Hello team</code> shows the greeting."),
              cheat=cheat(("rem note", "A note. The PC ignores it"))),
        learn("Stop and wait: pause", "<p>When you double click a batch file on a real PC, the window closes at the end. You cannot read anything. <code>pause</code> makes the file wait for a key.</p>",
              **bat("wait.bat", ["@echo off", "echo Read this first", "pause", "echo Thank you"], inputs=["x"]),
              after=bullets("<code>echo Read this first</code> shows the text.", "<code>pause</code> shows <em>Press any key to continue . . .</em> and waits.", "After you press a key, <code>echo Thank you</code> runs."),
              cheat=cheat(("pause", "Waits until you press a key"))),
        learn("A clean window with a title", "<p><code>cls</code> clears the screen. <code>title</code> changes the words at the top of the window.</p>",
              **bat("show.bat", ["@echo off", "title Comet FM Check", "cls", "echo Ready for the show"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>title Comet FM Check</code> names the window. The practice PC does not show window titles. A real PC does.", "<code>cls</code> clears old text away.", "<code>echo Ready for the show</code> is all that you see."),
              cheat=cheat(("title text", "Changes the title of the window"))),
        learn("Read before you run", "<p>A batch file can do harm. It can delete files faster than you can stop it. Never run a file that you got from a stranger or a website.</p>"
              "<p>You can read a file without running it. Use <code>type</code>:</p>", code=["type mystery.bat"],
              cmd={"start": COMET, "add": {COMET + "\\mystery.bat": "@echo off\ndel /q Music\\*.mp3\necho Surprise!\n"}},
              after="<p>Do <strong>not</strong> run this one. The line <code>del /q Music\\*.mp3</code> deletes every song, with no question. There is no Recycle Bin.</p>"
              "<p><strong>Safe habit:</strong> read every line. If you do not understand a line, do not run the file. Ask someone first.</p>"),
        quiz("A friend sends you a file called game.bat. What do you do first?", ["Read it with type, without running it", "Run it once to see what happens", "Rename it and then run it", "Run it with pause at the end"],
             "type shows the lines and runs nothing. A renamed or paused file can still do harm."),
        fill("Complete the file.", ["@echo off", "[[rem]] Checks the studio", "[[title]] Studio", "echo Done", "[[pause]]"], ["note", "wait", "name"],
             "rem starts a note, title names the window and pause waits for a key."),
        task("Your turn: make the station notice", "<p>The file <code>notice.bat</code> shows one line. Make it better.</p>"
             + steps("Under <code>@echo off</code>, add a note that starts with <code>rem</code>.", "Then give the window the title <strong>Comet FM</strong>.", "At the end of the file, make it wait for a key."),
             [code("Has a note", "Add a line that starts with rem, then your own words.", r"^\s*rem\s+\S"), code("Has the title Comet FM", "Add the line title Comet FM", r"^\s*title\s+Comet FM\s*$"),
              runs("Shows the notice, then waits", "Keep the echo line, and put pause after it.", "notice.bat", [has(["The studio is open", "Press any key"])], inputs=["x"])],
             ["@echo off", "rem The notice for the studio", "title Comet FM", "echo The studio is open", "pause"], "Three new lines: rem, title and pause. pause goes last.",
             cmd=filecmd("notice.bat", ["@echo off", "echo The studio is open"], inputs=["x"])),
        task("Spot the bug: the note that shows up", "<p><code>sign.bat</code> should show only <strong>On air</strong>. It shows too much. Fix the file.</p>",
             [runs("Shows On air, and no command lines or notes", "The first line needs echo off. The note needs rem in front of it.", "sign.bat", [has("On air"), lacks("sign for the door"), lacks("echo On air")])],
             ["@echo off", "rem sign for the door", "echo On air"], "Look at both of the first two lines. One should hide the commands. One should be a note.",
             cmd=filecmd("sign.bat", ["echo off", "echo sign for the door", "echo On air"])),
        learn("What you know now", "<p>Your files can now explain themselves and wait for you.</p>",
              remember=["<code>rem</code> writes a note. <code>pause</code> waits for a key.", "<code>title</code> names the window, and <code>cls</code> clears it.", "Read a batch file with <code>type</code> before you run it."]),
    ),
    lesson("boxes-for-words", "Variables", "Keep a word or a number under a name, and use it again.",
        learn("A box with a name", "<p>Sometimes you use the same word many times. You can keep it in a <strong>variable</strong>. Think of a box with a label.</p><!--term-->",
              terms=[term("Variable", "A name that holds a value, such as a word or a number.", "set host=Mia")]),
        learn("Put it in, take it out", "<p><code>set</code> puts a value in the box. <code>%</code> signs around the name take it out.</p>",
              **bat("host.bat", ["@echo off", "set host=Mia", "echo Your host is %host%"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>set host=Mia</code> makes a variable called <code>host</code> and puts <code>Mia</code> in it.", "<code>%host%</code> is swapped for <code>Mia</code> before <code>echo</code> runs."),
              cheat=cheat(("set name=value", "Makes or changes a variable"), ("%name%", "Is swapped for the value"))),
        quiz("What will this show?", ["Song: Neon Rain", "Song: song", "Song: %song%", "Neon Rain: song"], "%song% is swapped for the value, which is Neon Rain.", predict=True,
             **bat("song.bat", ["@echo off", "set song=Neon Rain", "echo Song: %song%"])),
        learn("No spaces round the = sign", "<p>With <code>set</code>, spaces are not decoration. They become part of the name or the value.</p>",
              **bat("trap.bat", ["@echo off", "set host = Mia", "echo Host: %host%"]),
              after=bullets("<code>set host = Mia</code> makes a variable whose name is <code>host</code> <strong>with a space after it</strong>.", "<code>%host%</code> has no space, so the PC finds nothing and shows nothing.")
              + "<p>Write <code>set host=Mia</code>.</p><p>A space at the <strong>end</strong> of a line is hard to see, and it is saved too. Quote marks stop that: <code>set \"host=Mia\"</code>. The quote marks are not part of the value.</p>",
              cheat=cheat(("set \"name=value\"", "Safe way: no hidden spaces at the end"))),
        learn("Variables that are ready for you", "<p>Windows fills some variables itself.</p>",
              **bat("facts.bat", ["@echo off", "echo User: %username%", "echo Date: %date%", "echo Time: %time%", "echo Folder: %cd%"]),
              after=bullets("<code>%username%</code> is the name of the person signed in.", "<code>%date%</code> is today's date.", "<code>%time%</code> is the time, with seconds and parts of a second.", "<code>%cd%</code> is the folder that you are in.")
              + "<p>A real PC shows the date and time in the style of your country.</p>",
              cheat=cheat(("%username%", "Who is signed in"), ("%date% %time%", "Date and time now"), ("%cd%", "The current folder"))),
        fill("Complete the file.", ["@echo off", "[[set]] show=Breakfast", "echo Today: [[%show%]]"], ["show", "%set%", "put"], "set stores the value. %show% takes it out."),
        task("Your turn: a studio card", "<p>Write <code>card.bat</code>. It must:</p>" + steps("Put <strong>Studio One</strong> in a variable called <code>room</code>.", "Show <code>Room: Studio One</code>, using the variable.", "Show <code>Helper: Sam</code>, using the ready-made variable for the user."),
             [code("Makes the variable room", "Add the line set room=Studio One", r"^\s*set\s+\"?room=Studio One\"?\s*$"), code("Uses %room% in an echo", "Show the room with %room%, not by typing the words again.", r"^\s*echo\b.*%room%"),
              code("Uses %username%", "Use %username% for the helper.", r"%username%"),
              runs("Shows both lines", "The lines must read Room: Studio One and then Helper: Sam", "card.bat", [has(["Room: Studio One", "Helper: Sam"])])],
             ["@echo off", "set room=Studio One", "echo Room: %room%", "echo Helper: %username%"], "First set, then echo with % signs round the name.", cmd=filecmd("card.bat", [])),
        task("Spot the bug: the missing name", "<p><code>dj.bat</code> should show <strong>DJ: Omar</strong>. The name is missing. Fix it.</p>",
             [runs("Shows DJ: Omar", "Remove the spaces round the = sign.", "dj.bat", [has("DJ: Omar")]), code("Still uses the variable", "Keep %dj% in the echo line.", r"%dj%", given=True)],
             ["@echo off", "set dj=Omar", "echo DJ: %dj%"], "Look closely at the set line.", cmd=filecmd("dj.bat", ["@echo off", "set dj = Omar", "echo DJ: %dj%"])),
        learn("What you know now", "<p>One name can now stand for any word or number.</p>",
              remember=["<code>set name=value</code> stores. <code>%name%</code> reads.", "Do not put spaces round the <code>=</code> sign.", "Windows has ready variables such as <code>%username%</code> and <code>%date%</code>."]),
    ),
    lesson("questions-and-sums", "Questions and Sums", "Ask the person a question, and let the PC do a sum.",
        learn("Ask a question: set /p", "<p>With <code>set /p</code>, the file asks a question and waits. What you type goes into the variable.</p>",
              **bat("ask.bat", ["@echo off", "set /p \"name=Your name? \"", "echo Hello, %name%"], inputs=["Ava"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>set /p \"name=Your name? \"</code> shows <em>Your name?</em> and waits. The answer goes into <code>name</code>. The quote marks keep the space after the question mark.", "<code>echo Hello, %name%</code> uses the answer.")
              + "<p>Here the answer Ava is typed for you.</p>",
              cheat=cheat(("set /p \"v=Ask? \"", "Asks a question. Keeps the answer in v"))),
        quiz("In the line set /p \"show=Which show? \", where does the answer go?", ["Into the variable show", "Into a file called show", "Into the title of the window", "Into the command set"],
             "The word before the = sign is the name of the variable."),
        learn("Sums: set /a", "<p>With <code>set /a</code>, the PC does arithmetic. Use <code>+</code>, <code>-</code>, <code>*</code> (times) and <code>/</code> (divide).</p>",
              **bat("count.bat", ["@echo off", "set songs=4", "set jingles=3", "set /a total=songs+jingles", "echo Sounds: %total%"]),
              after=bullets("<code>set songs=4</code> stores the number 4.", "<code>set jingles=3</code> stores the number 3.", "<code>set /a total=songs+jingles</code> adds them and stores the answer in <code>total</code>. After <code>/a</code> you do not need <code>%</code> signs.", "<code>echo Sounds: %total%</code> shows 7."),
              cheat=cheat(("set /a x=a+b", "Works out a sum"), ("* and /", "Times and divide"))),
        quiz("What will this show?", ["3", "3.5", "4", "7/2"], "set /a works only with whole numbers. It drops the part after the decimal point.", predict=True,
             **bat("half.bat", ["@echo off", "set /a half=7/2", "echo %half%"])),
        learn("Ask, then count", "<p>You can use both together.</p>",
              **bat("time-left.bat", ["@echo off", "set /p \"songs=How many songs? \"", "set /a mins=songs*3", "echo About %mins% minutes"], inputs=["5"]),
              after=bullets("<code>set /p</code> asks for the number of songs.", "<code>set /a mins=songs*3</code> counts 3 minutes for each song.", "<code>echo</code> shows the answer.")
              + "<p>If the answer is not a number, <code>set /a</code> counts it as 0.</p>"),
        fill("Complete the file.", ["@echo off", "set [[/p]] \"age=Your age? \"", "set [[/a]] next=age+1", "echo Next year: [[%next%]]"], ["/s", "next", "%age%"],
             "/p asks, /a does the sum, and % signs read the result."),
        task("Your turn: greet the guest", "<p>Write <code>guest.bat</code>. It asks <strong>Guest name?</strong> and then shows <code>Welcome, </code> and the name. For example: <code>Welcome, Chen</code>.</p>",
             [code("Asks with set /p", "Use set /p to ask the question.", r"^\s*set\s+/p\s"),
              runs("Welcomes Chen", "Ask with set /p, then show Welcome, and the variable.", "guest.bat", [has("Welcome, Chen")], inputs=["Chen"]),
              runs("Welcomes Mia too", "Use the variable, not a name that you typed into the file.", "guest.bat", [has("Welcome, Mia")], inputs=["Mia"])],
             ["@echo off", "set /p \"guest=Guest name? \"", "echo Welcome, %guest%"], "Three lines: @echo off, set /p with a question, and echo with the variable.",
             cmd=filecmd("guest.bat", [], inputs=["Chen"])),
        task("Your turn: listeners in two days", "<p>Write <code>total.bat</code>. It asks for the listeners on Monday, then on Tuesday. It adds them and shows <code>Total: </code> and the sum.</p>",
             [code("Does a sum with set /a", "Use set /a to add the two numbers.", r"^\s*set\s+/a\s"),
              runs("12 and 30 make 42", "Ask two questions, add them, and show Total: and the sum.", "total.bat", [has("Total: 42")], inputs=["12", "30"]),
              runs("5 and 6 make 11", "Add the two answers. Do not type the total yourself.", "total.bat", [has("Total: 11")], inputs=["5", "6"])],
             ["@echo off", "set /p \"mon=Monday? \"", "set /p \"tue=Tuesday? \"", "set /a sum=mon+tue", "echo Total: %sum%"], "Two set /p lines, one set /a line, one echo line.",
             cmd=filecmd("total.bat", [], inputs=["12", "30"])),
        learn("What you know now", "<p>Your batch files can now talk with the person who runs them.</p>",
              remember=["<code>set /p</code> asks a question and keeps the answer.", "<code>set /a</code> does sums with whole numbers."]),
    ),
    lesson("words-after-the-name", "Words After the File Name", "Give a batch file information when you start it.",
        learn("Arguments for your own file", "<p>You can write words after the name of a batch file, like the arguments of a command. Inside the file, <code>%1</code> is the first word.</p>",
              image=pic("bat-arguments.svg", "The line greet.bat Mia Chen. Mia has an arrow to percent 1 and Chen has an arrow to percent 2.")),
        learn("%1, the first word", "<p>This file greets the person that you name.</p>",
              **bat("greet.bat", ["@echo off", "echo Hello, %1"], run="greet.bat Mia"),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>echo Hello, %1</code> shows Hello and the first word after the file name. Here you typed <code>greet.bat Mia</code>, so <code>%1</code> is <code>Mia</code>."),
              cheat=cheat(("%1", "The first word after the file name"))),
        learn("%2, the second word", "<p>A space separates the words. The second one is <code>%2</code>.</p>",
              **bat("show.bat", ["@echo off", "echo Host: %1", "echo Guest: %2"], run="show.bat Omar Ava"),
              after=bullets("<code>echo Host: %1</code> uses the first word, <code>Omar</code>.", "<code>echo Guest: %2</code> uses the second word, <code>Ava</code>.")
              + "<p>If you give no word, <code>%1</code> is empty and nothing is shown in its place.</p>",
              cheat=cheat(("%2", "The second word after the file name"))),
        quiz("You type talk.bat red blue green. What is %2?", ["blue", "red", "green", "talk.bat"], "%1 is red, %2 is blue and %3 is green."),
        learn("Names with spaces: %~1", "<p>Use quote marks to keep two words together. <code>%1</code> then keeps the quote marks. <code>%~1</code> takes them away.</p>",
              **bat("song.bat", ["@echo off", "echo With quotes: %1", "echo Without: %~1"], run="song.bat \"Paper Moon\""),
              after=bullets("<code>echo With quotes: %1</code> shows the quote marks too.", "<code>echo Without: %~1</code> shows only the words."),
              cheat=cheat(("%~1", "The first word, without quote marks"))),
        fill("Complete the file that shows two words.", ["@echo off", "echo First: [[%1]]", "echo Second: [[%2]]"], ["%0", "%3", "%first%"], "%1 is the first word and %2 is the second."),
        task("Your turn: a sign for any show", "<p>Write <code>onair.bat</code>. When you type <code>onair.bat Breakfast</code>, it shows <code>Now on air: Breakfast</code>.</p>",
             [code("Uses %1", "Use %1 (or %~1) for the name of the show.", r"%~?1"),
              runs("Works for Breakfast", "The line should show Now on air: and then the first word.", "onair.bat Breakfast", [has("Now on air: Breakfast")]),
              runs("Works for Sports", "Do not type the show name into the file. Use %1.", "onair.bat Sports", [has("Now on air: Sports")])],
             ["@echo off", "echo Now on air: %1"], "Two lines are enough. %1 goes where the show name should be.", cmd=filecmd("onair.bat", [], run="onair.bat Breakfast")),
        learn("What you know now", "<p>One batch file can now do the same job for many names.</p>",
              remember=["<code>%1</code> and <code>%2</code> are the words after the file name.", "<code>%~1</code> removes quote marks."]),
    ),
    lesson("if-it-is-there", "If It Is There", "Let your file decide what to do with IF and ELSE.",
        learn("A choice for the PC", "<p>So far, every line runs. With <code>if</code>, a line runs only when something is true.</p><p><code>if exist</code> asks: is this file or folder there?</p>",
              **bat("look.bat", ["@echo off", "if exist Music\\slow-tide.mp3 echo Found it"]),
              after=bullets("<code>@echo off</code> hides the commands.", "<code>if exist Music\\slow-tide.mp3</code> checks for the song.", "<code>echo Found it</code> runs only when the song is there.")
              + "<p>Use quote marks around a path with spaces.</p>",
              cheat=cheat(("if exist f command", "Runs the command only if f is there"))),
        learn("If not: make what is missing", "<p>Add <code>not</code> to turn the question round.</p>",
              **bat("make.bat", ["@echo off", "if not exist Spare mkdir Spare", "dir /b /ad"]),
              after=bullets("<code>if not exist Spare mkdir Spare</code> makes the folder only when it is missing. You can run the file twice with no error.", "<code>dir /b /ad</code> shows the folders. <code>/ad</code> means only folders, as in <code>/a:d</code>."),
              cheat=cheat(("if not exist f command", "Runs the command only if f is missing"))),
        learn("Otherwise: else", "<p>Use brackets to give two paths: one for yes and one for no.</p>",
              image=pic("if-else.svg", "A question, is the file there, splits into two paths. Yes goes to News jingle ready. No goes to News jingle missing. Both then go on."),
              **bat("check.bat", ["@echo off", "if exist Jingles\\news.wav (", "    echo News jingle ready", ") else (", "    echo News jingle missing", ")"]),
              after=bullets("<code>if exist Jingles\\news.wav (</code> asks the question and opens the yes part.", "<code>echo News jingle ready</code> runs if the answer is yes.", "<code>) else (</code> closes the yes part and opens the no part. These three must be on <strong>one</strong> line.", "<code>echo News jingle missing</code> runs if the answer is no.", "<code>)</code> closes the no part."),
              cheat=cheat((") else (", "Starts the part for no. Keep it on one line"))),
        quiz("Where must the word else be?", ["On the same line as the closing bracket", "On a line of its own", "At the start of the file", "Before the word if"],
             "The PC only finds else when it follows the closing bracket on the same line: ) else ("),
        fill("Complete the file.", ["if [[exist]] Music\\neon-rain.mp3 (", "    echo Ready", ") [[else]] (", "    echo Missing", ")"], ["there", "or", "then"],
             "if exist asks the question. else starts the part for no."),
        task("Your turn: the guest list", "<p>Write <code>guests.bat</code> in the Comet folder. If <code>Shows\\Breakfast\\guests.txt</code> exists, show <strong>List ready</strong>. If not, show <strong>No list</strong>.</p>",
             [code("Uses if exist and else", "Use if exist with ) else ( on one line.", r"\)\s*else\s*\("),
              code("Hides the commands", "Start the file with @echo off.", QUIET),
              runs("Says List ready when the file is there", "When the file exists, show only List ready.", "guests.bat", [has("List ready"), lacks("No list")]),
              runs("Says No list when the file is gone", "Put No list in the else part. Check the path of the file.", "guests.bat", [has("No list"), lacks("List ready")], remove=[COMET + "\\Shows\\Breakfast\\guests.txt"])],
             ["@echo off", "if exist Shows\\Breakfast\\guests.txt (", "    echo List ready", ") else (", "    echo No list", ")"], "Copy the shape of check.bat: if, yes part, ) else (, no part, ).",
             cmd=filecmd("guests.bat", [])),
        task("Spot the bug: else in the wrong place", "<p><code>door.bat</code> gives an error. Fix the brackets so that it shows one message only.</p>",
             [runs("Shows Jingle found", "Put ) else ( together on one line.", "door.bat", [has("Jingle found"), lacks("No jingle"), lacks("unexpected")]),
              runs("Shows No jingle when it is missing", "The else part must show No jingle.", "door.bat", [has("No jingle"), lacks("Jingle found")], remove=[COMET + "\\Jingles\\weather.wav"], given=True)],
             ["@echo off", "if exist Jingles\\weather.wav (", "    echo Jingle found", ") else (", "    echo No jingle", ")"], "else must be on the same line as the ) before it.",
             cmd=filecmd("door.bat", ["@echo off", "if exist Jingles\\weather.wav (", "    echo Jingle found", ")", "else (", "    echo No jingle", ")"])),
        learn("What you know now", "<p>Your file can now look first, and then act.</p>",
              remember=["<code>if exist</code> and <code>if not exist</code> check for a file or folder.", "Write <code>) else (</code> on one line."]),
    ),
    lesson("compare-and-check", "Compare and Check", "Compare words and numbers, and check if the last command worked.",
        learn("Are these two the same?", "<p>Two equals signs <code>==</code> compare two pieces of text.</p>",
              **bat("yes.bat", ["@echo off", "set /p \"go=Start the show? (y/n) \"", "if \"%go%\"==\"y\" echo Starting"], inputs=["y"]),
              after=bullets("<code>set /p</code> asks the question and keeps the answer in <code>go</code>.", "<code>if \"%go%\"==\"y\"</code> compares the answer with y. The quote marks on both sides stop an error when the answer is empty.", "<code>echo Starting</code> runs only when they match."),
              cheat=cheat(("if \"%a%\"==\"b\"", "True when both texts are the same"))),
        learn("Capitals: /i", "<p>A plain <code>==</code> treats <code>Y</code> and <code>y</code> as different. Add <code>/i</code> to ignore capitals.</p>",
              **bat("yes.bat", ["@echo off", "set /p \"go=Start the show? (y/n) \"", "if /i \"%go%\"==\"y\" (", "    echo Starting", ") else (", "    echo Waiting", ")"], inputs=["Y"]),
              after=bullets("<code>set /p</code> asks the question.", "<code>if /i</code> compares and does not care about capitals.", "<code>echo Starting</code> is the yes part.", "<code>echo Waiting</code> is the no part."),
              cheat=cheat(("if /i", "Compare, ignoring capitals"))),
        learn("Compare numbers", "<p>For numbers, use these short words.</p>"
              + table(["Word", "Meaning"], ["equ", "equal to"], ["neq", "not equal to"], ["gtr", "greater than"], ["geq", "greater than or equal to"], ["lss", "less than"], ["leq", "less than or equal to"]),
              **bat("full.bat", ["@echo off", "set guests=6", "if %guests% gtr 4 echo The studio is full"]),
              after=bullets("<code>set guests=6</code> stores the number.", "<code>if %guests% gtr 4</code> asks: is 6 greater than 4?", "Yes, so <code>echo</code> runs. Write numbers without quote marks.")
              + "<p>You cannot use <code>&gt;</code> here, because <code>&gt;</code> sends text into a file.</p>",
              cheat=cheat(("gtr lss equ", "Greater, less, equal"), ("geq leq neq", "At least, at most, not equal"))),
        quiz("What will this show?", ["Short show", "Long show", "Both lines", "Nothing at all"], "25 is not greater than 30, so the else part runs.", predict=True,
             **bat("len.bat", ["@echo off", "set mins=25", "if %mins% gtr 30 (echo Long show) else (echo Short show)"])),
        learn("Did the last command work?", "<p>Many commands leave a number behind. It is called <code>%errorlevel%</code>. For <code>find</code>, 0 means found and 1 means not found.</p><!--term-->",
              terms=[term("Error level", "A number that a command leaves to say how it went. 0 often means all was well.", "%errorlevel%")],
              **bat("logs.bat", ["@echo off", "find \"ERROR\" Logs\\tuesday.log >nul", "if %errorlevel% equ 0 (", "    echo Errors found", ") else (", "    echo All clear", ")"]),
              after=bullets("<code>find \"ERROR\" Logs\\tuesday.log &gt;nul</code> looks for the word. <code>&gt;nul</code> hides what it prints.", "<code>if %errorlevel% equ 0</code> asks: did find succeed?", "<code>echo Errors found</code> runs when the word was there.", "<code>echo All clear</code> runs when it was not.")
              + "<p>Check straight after the command. The next command can change the number. Not every program uses numbers in the same way.</p>",
              cheat=cheat(("%errorlevel%", "The number left by the last command"))),
        fill("Complete the check.", ["find \"ERROR\" Logs\\monday.log >nul", "if [[%errorlevel%]] [[equ]] 0 echo Errors found"], ["==y", "gtr", "%find%"], "find leaves 0 when it finds the text. equ means equal to."),
        task("Your turn: the password of the day", "<p>This is a game, not real security. Anyone can read a batch file, so never put a real password in one.</p><p>Write <code>word.bat</code>. Ask <strong>Word of the day?</strong> If the answer is <code>comet</code>, in capitals or not, show <strong>Come in</strong>. If not, show <strong>Try again</strong>.</p>",
             [code("Ignores capitals", "Use if /i for the comparison.", r"^\s*if\s+/i\s"), code("Hides the commands", "Start with @echo off.", QUIET),
              runs("comet gets Come in", "When the answer is comet, show only Come in.", "word.bat", [has("Come in"), lacks("Try again")], inputs=["comet"]),
              runs("COMET gets Come in too", "Capitals must not matter. Add /i.", "word.bat", [has("Come in")], inputs=["COMET"]),
              runs("Another word gets Try again", "Put Try again in the else part.", "word.bat", [has("Try again"), lacks("Come in")], inputs=["moon"])],
             ["@echo off", "set /p \"word=Word of the day? \"", "if /i \"%word%\"==\"comet\" (", "    echo Come in", ") else (", "    echo Try again", ")"], "Use the shape of yes.bat, with /i and quote marks on both sides.",
             cmd=filecmd("word.bat", [], inputs=["comet"])),
        task("Your turn: any log", "<p>Write <code>scan.bat</code>. It takes the name of a log as <code>%1</code>, for example <code>scan.bat Logs\\monday.log</code>. It shows <strong>Problem</strong> if the log has <code>ERROR</code> in it, or <strong>OK</strong> if not.</p>",
             [code("Tests the result of the search", "Search the file %1, then test %errorlevel%.", r"errorlevel|&&|\|\|"), code("Hides the commands", "Start with @echo off.", QUIET),
              runs("monday.log shows Problem", "find \"ERROR\" %1 >nul, then test %errorlevel% equ 0.", "scan.bat Logs\\monday.log", [has("Problem"), lacks("OK")]),
              runs("tuesday.log shows OK", "Use %1 for the file, and put OK in the else part.", "scan.bat Logs\\tuesday.log", [has("OK"), lacks("Problem")])],
             ["@echo off", "find \"ERROR\" %1 >nul", "if %errorlevel% equ 0 (", "    echo Problem", ") else (", "    echo OK", ")"], "Copy logs.bat, and put %1 where the file name is.",
             cmd=filecmd("scan.bat", [], run="scan.bat Logs\\monday.log")),
        learn("What you know now", "<p>Your files can now judge words, numbers and results.</p>",
              remember=["<code>==</code> compares text. Add <code>/i</code> to ignore capitals.", "Numbers use <code>equ</code>, <code>gtr</code>, <code>lss</code> and friends.", "<code>%errorlevel%</code> tells how the last command went."]),
    ),
    lesson("section-8-quiz-and-project", "Section 8 Quiz and Project", "Check what you know, then turn the morning check into one word.",
        quiz("Which line hides the command lines when a batch file runs?", ["@echo off", "echo.", "rem off", "cls off"], "@echo off hides the commands, including this line."),
        quiz("Which line stores Ava in a variable called host?", ["set host=Ava", "set host = Ava", "host=Ava", "echo host=Ava"], "set, the name, = and the value, with no spaces round the = sign."),
        quiz("You type pick.bat tea cake. What does echo %1 show in that file?", ["tea", "cake", "pick.bat", "tea cake"], "%1 is the first word after the file name."),
        quiz("if not exist Spare mkdir Spare. What does this line do?", ["Makes Spare only if it is missing", "Makes Spare even if it is there", "Removes Spare if it is missing", "Makes Spare only if it exists"], "not turns the question round, so mkdir runs only when Spare is missing."),
        task("Project: morning check, one word", "<p>Build <code>check.bat</code> in the Comet folder.</p>"
             + steps("Hide the commands.", "Show <strong>MORNING CHECK</strong>.", "Show the date and time with <code>date /t</code> and <code>time /t</code>.", "Run <code>hostname</code>, <code>whoami</code> and <code>ver</code>.",
                     "Ask <strong>Microphone on? (y/n)</strong>.", "If the answer is y (capitals or not), show <strong>All ready</strong>. If not, show <strong>Turn it on</strong>.") + "<p>Test it twice, with y and with n.</p>",
             [code("Hides the commands", "Start with @echo off.", QUIET), code("Shows the date", "Add the line date /t.", r"^\s*date\s*/t\s*$"), code("Shows the time", "Add the line time /t.", r"^\s*time\s*/t\s*$"),
              code("Asks a question", "Ask with set /p.", r"^\s*set\s+/p\s"),
              runs("With y: full check, then All ready", "Order: MORNING CHECK, the PC name, the user, then All ready for y.", "check.bat", [has(["MORNING CHECK", "Comet-PC", "comet-pc\\sam", "Microsoft Windows", "All ready"]), lacks("Turn it on")], inputs=["y"]),
              runs("With Y: All ready too", "Use if /i so that capitals do not matter.", "check.bat", [has("All ready")], inputs=["Y"]),
              runs("With n: Turn it on", "Put Turn it on in the else part.", "check.bat", [has("Turn it on"), lacks("All ready")], inputs=["n"])],
             ["@echo off", "echo MORNING CHECK", "date /t", "time /t", "hostname", "whoami", "ver", "set /p \"mic=Microphone on? (y/n) \"", "if /i \"%mic%\"==\"y\" (", "    echo All ready", ") else (", "    echo Turn it on", ")"],
             "Write the commands first. Then add the question and the IF with its ) else ( line.", cmd=filecmd("check.bat", [], inputs=["y"]), project=True),
        learn("What you know now", "<p>Eight commands have become one word: <code>check</code>. In Section 9 your files will repeat jobs and show a menu.</p>",
              remember=["Batch files keep commands, ask questions and make choices.", "Test a file with more than one answer."]),
    ),
]

PICTURES = {
    "batch-file.svg": "Left: a Notepad sheet with the file name tab 'hello.bat' and two lines 'echo Hello' and 'echo Goodbye', numbered 1 and 2. A large arrow labelled 'run' points right to a dark Command Prompt window showing 'Hello' then 'Goodbye' on two lines, numbered 1 and 2 to match.",
    "bat-arguments.svg": "A dark command line reading 'greet.bat  Mia  Chen'. Three coloured boxes around the parts: 'greet.bat' labelled 'the file', 'Mia' with an arrow down to a box '%1', 'Chen' with an arrow down to a box '%2'.",
    "if-else.svg": "Flow chart from top: a diamond 'Is the file there?'. Arrow labelled 'yes' to the left goes to a box 'News jingle ready'. Arrow labelled 'no' (else) to the right goes to a box 'News jingle missing'. Both boxes have arrows that join at a box 'Go on' at the bottom.",
}

if __name__ == "__main__":
    write(8, L)
