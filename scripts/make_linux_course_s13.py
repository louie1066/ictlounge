"""Linux course, Section 13: Shell Scripts. See linux_course_lib.py."""
from linux_course_lib import *


def sh(name, lines, run=None, inputs=None, add=None):
    """A script example: its lines, and how the practice computer runs it."""
    cmd = {"edit": name, "run": run or [f"bash {name}"]}
    if inputs:
        cmd["inputs"] = inputs
    if add:
        cmd["add"] = add
    return {"code": lines, "cmd": cmd}


def edit(name, run, start=None, inputs=None, add=None):
    """The cmd of a task with the script editor."""
    cmd = {"edit": name, "file": start or [], "run": run}
    if inputs:
        cmd["inputs"] = inputs
    if add:
        cmd["add"] = add
    return cmd


def has(text, path=None):
    return {"type": "file_has", "path": path, "text": text} if path else {"type": "output_has", "text": text}


def lacks(text):
    return {"type": "output_lacks", "text": text}


def ends(status):
    return {"type": "exit", "is": status}


def runs(label, fail, command, checks, inputs=None, **more):
    return check("runs", label, fail, command=command, inputs=inputs or [], checks=checks, **more)


def code(label, fail, pattern, **more):
    return check("code_has", label, fail, pattern=pattern, **more)


HEAD = "date,bird,count,ranger\n"
CLEAN_BUG = ["#!/bin/bash", "set -u", "dir=${1:-}", "if [ ! -d $dir ]; then", '  echo "Give me a folder" >&2', "  exit 1",
             'rm $dir/* && echo "Emptied $dir"']

L = [
    # ------------------------------------------------------------------ 13.1
    lesson("your-first-script", "Your First Script", "Put commands in a file, allow it to run, and start it with one line.",
        learn("A list of jobs in a file", "<p>Every morning at Puffin Point you type the same commands. You can write them in a text file instead, and run them all at once.</p>"
              "<p>Such a file is a <strong>script</strong>. Bash reads it from the top, one line after the other, and does what each line says.</p><!--term-->",
              terms=[term("Script", "A text file with commands in it. The shell runs them in order.", "hello.sh")],
              image=pic("script-file-run.svg", "A file called hello.sh has three lines: the line #!/bin/bash, an echo command and the command date. An arrow goes to a terminal that shows the greeting and then the date."),
              after="<p>Many script names end in <code>.sh</code>. Linux does not need the ending, but it tells people what the file is.</p>"),
        learn("Read it, then run it", danger("Read a script before you run it",
                  "A script can do everything that you can do, and that includes deleting your files. Before you run a script that you did not write, read it with <code>cat</code>. If you do not understand a line, do not run it.")
              + "<p>The first line below, <code>cat</code>, shows what is in the script. The second line gives the name of the script to <code>bash</code>, which runs it. You see the greeting, and then the date and time.</p>",
              **sh("hello.sh", ['echo "Hello from a script"', "date"], run=["cat hello.sh", "bash hello.sh"]),
              cheat=cheat(("bash hello.sh", "Runs the script hello.sh"), ("cat hello.sh", "Reads a script before you run it"))),
        learn("The first line: #!/bin/bash", "<p>Start each script with <code>#!/bin/bash</code>. It tells Linux which program must read the file when you run the script by its name. The signs <code>#!</code> are often called a <strong>shebang</strong>.</p><!--term-->"
              "<p>It must be the very first line, with nothing above it.</p>",
              terms=[term("Shebang", "The first line of a script. It starts with #! and names the program that reads the file.", "#!/bin/bash")],
              **sh("hello.sh", ["#!/bin/bash", 'echo "Bash is reading this"']),
              cheat=cheat(("#!/bin/bash", "First line: Bash reads this script"))),
        learn("Comments say why", "<p>A <strong>comment</strong> starts with <code>#</code>. Bash ignores the rest of that line. Write comments to say why a line is there.</p><!--term-->"
              "<p>The shebang also starts with <code>#</code>. Linux uses it to choose the program, and Bash then treats it as a comment.</p>",
              terms=[term("Comment", "A note in a script for people to read. Bash does not run it.", "# Check the cameras")],
              **sh("note.sh", ["#!/bin/bash", "# Mei reads this every morning", 'echo "Cameras first, then birds"']),
              after="<p>Only the text of <code>echo</code> is shown. The comment stays inside the file.</p>",
              cheat=cheat(("# a note", "A comment. Bash ignores it"))),
        quiz("What does the line #!/bin/bash do at the top of a script?", ["It says that Bash must read the file", "It runs the script as soon as you save it", "It is a comment that nobody reads", "It gives you the right to run the file"],
             "The shebang names the program that reads the script. The right to run the file comes from chmod."),
        learn("Make it a program", "<p>A new file is not allowed to run. <code>chmod u+x</code> gives you that right, and you do it only once for each file. Then start the script with <code>./</code> before its name.</p>"
              "<p><code>./</code> means \"in this folder\". Without it, Bash looks only in the folders of PATH, and your folder is usually not one of them.</p>",
              code=["ls -l hello.sh", "chmod u+x hello.sh", "ls -l hello.sh", "./hello.sh"], cmd={"add": {"hello.sh": "#!/bin/bash\necho \"It works\"\n"}},
              cheat=cheat(("chmod u+x hello.sh", "Allows you to run the script. Once is enough"), ("./hello.sh", "Runs the script in this folder"))),
        quiz("You type the two lines below. What do you see after the second one?", ["Permission denied", "Puffins are early", "command not found", "Nothing at all"],
             "The file has no x yet, so you may not run it as a program. Use chmod u+x owls.sh once.", predict=True,
             code=["ls -l owls.sh", "./owls.sh"], cmd={"add": {"owls.sh": "#!/bin/bash\necho \"Puffins are early\"\n"}}, error_ok=True),
        quiz("Why do you type ./hello.sh and not only hello.sh?", ["Bash does not look in this folder for commands", "The dot makes the script run faster", "The dot gives you the right to run it", "Every file name starts with a dot and a slash"],
             "Bash searches the folders in PATH. ./ tells it exactly where your script is."),
        fill("Complete the lines: allow the script to run, run it, then read it once more.", ["chmod [[u+x]] hello.sh", "[[./]]hello.sh", "[[cat]] hello.sh"], ["u+r", "../"],
             "u+x gives you, the owner, the right to run the file. ./ means in this folder, and cat shows what is in the script."),
        task("Your turn: a greeting", "<p>Write a script with <code>nano</code> in your home folder. It greets the person who is signed in.</p>"
             + steps("Open <code>hello.sh</code> with <code>nano</code>.", "Line 1: <code>#!/bin/bash</code>. Then add a comment that says what the script does.",
                     "Show <strong>Hello,</strong> followed by a space and the user name. Take the name from the variable <code>USER</code>.", "Show the date.",
                     "Save and leave. Allow the script to run, and run it with <code>./</code>"),
             [check("exists", "Has the script hello.sh", "Open it with nano hello.sh, write the lines and save.", path="hello.sh"),
              code("Starts with #!/bin/bash", "The very first line must be #!/bin/bash", r"(?<![\s\S])#!/bin/bash", path="hello.sh"),
              code("Has a comment", "Add a line that starts with # and a space, and says what the script does.", r"^\s*#(?!!)", path="hello.sh"),
              code("Takes the name from a variable", "Write $USER where the name belongs, inside double quotes.", r"\$\{?USER\b", path="hello.sh"),
              check("mode", "You may run it", "Use chmod u+x hello.sh", path="hello.sh", has="u+x"),
              runs("Greets you and shows the date", "Use echo with Hello, and $USER in double quotes, and then the command date.", "./hello.sh", [has(["Hello, robin", "2027"])])],
             ["nano hello.sh", "» #!/bin/bash", "» # Greets the person who is signed in", '» echo "Hello, $USER"', "» date", "chmod u+x hello.sh", "./hello.sh"],
             "In nano, Ctrl + O then Enter saves, and Ctrl + X leaves. After that, use chmod and then ./hello.sh"),
        learn("What you know now", "<p>You wrote your first script. Next, your scripts will ask questions and take words from the command line.</p>",
              remember=["A script is a text file of commands. Its first line is <code>#!/bin/bash</code>.", "Use <code>chmod u+x</code> once, then run it with <code>./name</code>. <code>bash name</code> works without it.", "Read a script with <code>cat</code> before you run it."]),
    ),
    # ------------------------------------------------------------------ 13.2
    lesson("questions-and-arguments", "Questions and Arguments", "Make a script ask a question, and use the words typed after its name.",
        learn("Ask with read", "<p>The command <code>read</code> waits for you to type a line, and stores it in a variable. With <code>-p</code> it shows a question first.</p>"
              "<p>Add <code>-r</code> too. It keeps a backslash as an ordinary character.</p>",
              **sh("ask.sh", ["#!/bin/bash", 'read -r -p "Your name? " name', 'echo "Welcome, $name"'], inputs=["Robin"]),
              after="<p>The variable name comes last, without <code>$</code>. Press Run, type a name in the terminal and press Enter.</p>",
              cheat=cheat(("read name", "Stores one typed line in the variable name"), ("read -r", "Keeps backslashes as they are"), ('read -p "Name? " name', "Shows a question, then reads the answer"))),
        learn("Words after the name", "<p>You can also give a script information on the command line, as you do with <code>cp</code> or <code>mkdir</code>. These words are its <strong>arguments</strong>.</p>"
              "<p>Inside the script, <code>$1</code> is the first one, <code>$2</code> the second one, and so on.</p><!--term-->",
              terms=[term("Positional argument", "A word after the name of a script, known by its place: first, second and so on.", "$1, $2")],
              image=pic("script-arguments.svg", "The line ./seen.sh puffin 12. The word puffin is the first argument, known as $1. The number 12 is the second, $2. $# holds the number of arguments, which is 2."),
              **sh("two.sh", ["#!/bin/bash", 'echo "Bird: $1"', 'echo "Count: $2"'], run=["bash two.sh puffin 12"]),
              cheat=cheat(("$1", "The first argument of the script"), ("$2", "The second argument"))),
        quiz("You run the script below with: bash order.sh gull tern seal. What does it show?", ["tern", "gull", "seal", "gull tern"],
             "$1 is gull, $2 is tern and $3 is seal. The script shows only $2.", predict=True, **sh("order.sh", ["#!/bin/bash", 'echo "$2"'], run=["bash order.sh gull tern seal"])),
        learn("How many, and all of them", "<p><code>$#</code> is the number of arguments. <code>\"$@\"</code> means all of them, each one as its own word.</p>"
              "<p>Keep the double quotes. Then a name with a space stays one name.</p>",
              **sh("make.sh", ["#!/bin/bash", 'echo "You gave $# names"', 'mkdir -v "$@"'], run=['bash make.sh "nest photos" maps']),
              after="<p>The quotes round <code>\"nest photos\"</code> on the command line also matter: they make two words into one argument. So this run has two arguments, and <code>mkdir</code> makes two folders. The option <code>-v</code> makes it say what it does.</p>",
              cheat=cheat(("$#", "How many arguments there are"), ('"$@"', "All arguments, each kept whole"))),
        quiz("You run: bash make.sh \"old maps\" notes. What is the value of $#?", ["2", "3", "1", "4"],
             "The quotes make old maps one argument. With notes, that gives two."),
        quiz("A script must work at night, when nobody is at the keyboard. How should it get the folder name?", ["As an argument, such as $1", "With read -p and a question", "With a comment at the top", "With the shebang line"],
             "read waits for a person to type. An argument is written on the command line, so nobody needs to be there."),
        fill("Complete the script: it asks a question, then shows the first argument and the number of arguments.", ['read -r [[-p]] "Bird? " bird', 'echo "[[$1]]"', 'echo "[[$#]]"'], ["-q", "$0"],
             "-p shows the question. $1 is the first argument and $# is how many there are."),
        task("Your turn: note a sighting", "<p>Write <code>seen.sh</code> in the editor. It adds one sighting to the file <code>my-birds.csv</code>.</p>"
             + steps("Start with <code>#!/bin/bash</code>.", "Take the bird from the first argument and store it in <code>bird</code>.",
                     "Ask <strong>How many?</strong> and store the answer in <code>count</code>.",
                     "Add a line such as <code>puffin,12</code> to <code>my-birds.csv</code>. Do not replace the file.", "Show a line such as <strong>Saved: puffin, 12</strong>")
             + "<p>Run it with <code>bash seen.sh puffin</code> and answer 12.</p>",
             [code("Asks with read", "Use read -r -p with the question How many? and the variable count.", r"^\s*read\s+.*-\w*p"),
              runs("Saves puffin,12", "Use echo \"$bird,$count\" and add it to my-birds.csv with >>", "bash seen.sh puffin", [{"type": "file_is", "path": "my-birds.csv", "text": "puffin,12"}, has("Saved: puffin, 12")], inputs=["12"], remove=["my-birds.csv"]),
              runs("Works with another bird and keeps old lines", "Use >> so that old lines stay, and put quotes round \"$1\".", 'bash seen.sh "grey seal"', [has(["gull,2", "grey seal,3"], "my-birds.csv"), has("Saved: grey seal, 3")], inputs=["3"], add={"my-birds.csv": "gull,2\n"})],
             ["#!/bin/bash", 'bird="$1"', 'read -r -p "How many? " count', 'echo "$bird,$count" >> my-birds.csv', 'echo "Saved: $bird, $count"'],
             "You need five lines. >> adds to the end of a file.", cmd=edit("seen.sh", ["bash seen.sh puffin"], inputs=["12"])),
        learn("What you know now", "<p>Your scripts can now get information in two ways. Next, they will decide what to do with it.</p>",
              remember=["<code>read -r -p \"Question? \" name</code> asks and stores the answer.", "<code>$1</code> is the first argument and <code>$#</code> is how many there are.", "Write <code>\"$1\"</code> and <code>\"$@\"</code> with double quotes, so that spaces stay inside a word."]),
    ),
    # ------------------------------------------------------------------ 13.3
    lesson("make-a-decision", "Make a Decision", "Test a file or a text with if, and make the script act on the answer.",
        learn("if, then, fi", "<p>A script can choose. After <code>if</code> comes a <strong>condition</strong>: a test that works or fails. If it works, the lines after <code>then</code> run.</p><!--term-->"
              "<p><code>fi</code> closes the block. It is <code>if</code> written backwards.</p>",
              terms=[term("Condition", "A test that is true or false. The script uses it to choose what to do.", '[ -f "notes.txt" ]')],
              **sh("check.sh", ["#!/bin/bash", 'if [ -f "notes.txt" ]; then', '  echo "The notes are here"', "fi"]),
              after="<p><code>[ -f \"notes.txt\" ]</code> is true when <code>notes.txt</code> is a file. The semicolon lets <code>then</code> stand on the same line.</p>",
              cheat=cheat(("if [ test ]; then", "Starts a decision"), ("fi", "Ends the decision"), ('[ -f "name" ]', "True when name is a file"))),
        learn("The spaces matter", "<p><code>[</code> is a command, so it needs a space after it. The <code>]</code> needs a space before it. Without them, Bash sees a strange word.</p>",
              **sh("check.sh", ["#!/bin/bash", 'if [-f "notes.txt"]; then', '  echo "The notes are here"', "fi"]), error_ok=True,
              after="<p>Read the error. The repair is to add the two spaces: <code>[ -f \"notes.txt\" ]</code>. Bash also has a test with double brackets, <code>[[ ]]</code>, which you will meet in other people's scripts.</p>"),
        quiz("Which line is written correctly?", ['if [ -d "photos" ]; then', 'if [-d "photos"]; then', 'if [ -d"photos" ]; then', 'if[ -d "photos" ]; then'],
             "There is a space after if, after [, after -d and before ]."),
        learn("else and elif", "<p><code>else</code> holds the lines for when the test fails. <code>elif</code> means \"else if\": it tries one more test.</p>"
              "<p>Bash takes the first branch that fits and skips the others. <code>-d</code> is true for a folder.</p>",
              image=pic("script-if-paths.svg", "A flow of three branches. If the argument is empty the script says Give me a file. Otherwise, if it is not a file it says No such file. Otherwise it counts the lines."),
              **sh("what.sh", ["#!/bin/bash", 'if [ -f "$1" ]; then', '  echo "a file"', 'elif [ -d "$1" ]; then', '  echo "a folder"', "else", '  echo "nothing"', "fi"], run=["bash what.sh notes.txt", "bash what.sh station", "bash what.sh owl"]),
              cheat=cheat(("else", "Runs when the tests before it failed"), ("elif [ test ]; then", "Tries another test"), ('[ -d "name" ]', "True when name is a folder"))),
        quiz("What does the script below show with: bash pick.sh station", ["folder", "file", "file folder", "nothing"],
             "station is a folder, so the first test fails and the elif test works.", predict=True,
             **sh("pick.sh", ["#!/bin/bash", 'if [ -f "$1" ]; then', '  echo "file"', 'elif [ -d "$1" ]; then', '  echo "folder"', "else", '  echo "nothing"', "fi"], run=["bash pick.sh station"])),
        learn("Empty, equal and not", bullets("<code>[ -z \"$1\" ]</code> is true when the text is empty.", "<code>[ \"$1\" = \"puffin\" ]</code> is true when both texts are the same. Put spaces round <code>=</code>.", "<code>!</code> turns a test round: <code>[ ! -f \"$1\" ]</code> means \"not a file\".")
              + "<p>Always put double quotes round <code>$1</code>. Without them, an empty value disappears, and a value with spaces breaks into pieces.</p>",
              **sh("bird.sh", ["#!/bin/bash", 'if [ -z "$1" ]; then', '  echo "Name a bird"', 'elif [ "$1" = "puffin" ]; then', '  echo "Our favourite"', "else", '  echo "Also welcome"', "fi"], run=["bash bird.sh", "bash bird.sh puffin", "bash bird.sh gull"]),
              cheat=cheat(('[ -z "$1" ]', "True when the text is empty"), ('[ "$a" = "$b" ]', "True when two texts are the same"), ('[ ! -f "$1" ]', "True when it is not a file"))),
        learn("Say that it failed: exit 1", "<p><code>exit</code> ends the script at once. The number is the exit status that you met in Section 12: 0 means it worked, and other numbers mean that it failed.</p>"
              "<p>When your script cannot do its job, use <code>exit 1</code>.</p>",
              **sh("need.sh", ["#!/bin/bash", 'if [ -z "$1" ]; then', '  echo "Give me a file"', "  exit 1", "fi", 'echo "Working on $1"'], run=["bash need.sh", "echo $?"]), error_ok=True,
              cheat=cheat(("exit 1", "Ends the script and reports a failure"))),
        quiz("You want to know if the value in $1 is a folder. Which test do you use?", ['[ -d "$1" ]', '[ -f "$1" ]', '[ -z "$1" ]', '[ ! -d "$1" ]'],
             "-d asks for a folder (a directory) and -f asks for a file. The ! would turn the answer round."),
        fill("Complete the test: is the first argument a file?", ['if [ [[-f]] "$1" ]; [[then]]', '  echo "a file"', "[[fi]]"], ["-d", "do"],
             "-f is the test for a file, then starts the lines to run, and fi closes the decision."),
        task("Your turn: count the lines", "<p>Write <code>lines.sh</code> in the editor. It takes a file name as its argument.</p>"
             + steps("With no argument, show <strong>Give me a file</strong> and end with status 1.", "If the file does not exist, show <strong>No such file:</strong> and the name, and end with status 1.",
                     "Otherwise show the name and the number of lines, such as <strong>station/readme.txt has 4 lines</strong>.")
             + "<p>Count with <code>$(wc -l &lt; \"$1\")</code>. It gives the number only.</p>",
             [runs("Asks for a file when none is given", "With an empty $1, show Give me a file and use exit 1.", "bash lines.sh", [has("Give me a file"), ends(1)]),
              runs("Reports a missing file", "Test with [ ! -f \"$1\" ], show No such file: and the name, then exit 1.", "bash lines.sh nothing.txt", [has("No such file: nothing.txt"), ends(1)]),
              runs("Counts the lines of a file", "Show: the name, the word has, $(wc -l < \"$1\") and the word lines.", "bash lines.sh station/readme.txt", [has("station/readme.txt has 4 lines"), lacks("Give me"), ends(0)]),
              runs("Works for another file", "Use \"$1\", not one fixed name.", "bash lines.sh notes.txt", [has("notes.txt has 2 lines")])],
             ["#!/bin/bash", 'if [ -z "$1" ]; then', '  echo "Give me a file"', "  exit 1", 'elif [ ! -f "$1" ]; then', '  echo "No such file: $1"', "  exit 1", "else", '  echo "$1 has $(wc -l < "$1") lines"', "fi"],
             "Use if, elif and else. Test for empty first, then for a missing file.", cmd=edit("lines.sh", ["bash lines.sh station/readme.txt"])),
        learn("What you know now", "<p>Your scripts can check before they act. Next, you will compare numbers and build a menu.</p>",
              remember=["<code>[ ]</code> needs a space inside each bracket.", "<code>-f</code> file, <code>-d</code> folder, <code>-z</code> empty, <code>=</code> same text, <code>!</code> not.", "<code>exit 1</code> tells others that the script failed."]),
    ),
    # ------------------------------------------------------------------ 13.4
    lesson("numbers-and-menus", "Numbers and Menus", "Compare numbers, and choose between many cases with case.",
        learn("Comparing numbers", "<p>The sign <code>=</code> compares texts. For whole numbers, Bash has its own words.</p>"
              + "<p>Each one stands between two values, inside <code>[ ]</code>, with spaces round it. Read <code>[ \"$1\" -gt 10 ]</code> as \"the first argument is greater than 10\".</p>"
              + table(["Test", "Means"], ["<code>-eq</code>", "equal"], ["<code>-ne</code>", "not equal"], ["<code>-gt</code>", "greater than"], ["<code>-lt</code>", "less than"], ["<code>-ge</code>", "greater than or equal"]),
              **sh("count.sh", ["#!/bin/bash", 'if [ "$1" -gt 10 ]; then', '  echo "A busy day"', "else", '  echo "A quiet day"', "fi"], run=["bash count.sh 31", "bash count.sh 8"]),
              cheat=cheat(("-eq, -ne", "Numbers are equal, or not equal"), ("-gt, -lt", "Greater than, less than"), ("-ge", "Greater than or equal"))),
        quiz("Why is -gt used, and not >, in [ \"$count\" -gt 10 ]?", ["Inside [ ] the sign > sends output to a file", "The sign > only works for text files in nano", "The sign > means less than in Bash", "The sign > needs root rights"],
             "> is a redirect, also inside [ ]. The line [ \"$count\" > 10 ] makes a file called 10 and does not compare anything."),
        learn("Text or number?", "<p>Compare the two tests. As texts, <code>05</code> and <code>5</code> are different. As numbers, they are the same.</p>",
              **sh("same.sh", ["#!/bin/bash", 'if [ "05" = "5" ]; then echo "same text"; fi', 'if [ "05" -eq "5" ]; then echo "same number"; fi']),
              after="<p>A short <code>if</code> can stand on one line, with semicolons between the parts. A number test with a word, such as <code>owl</code>, gives an error that asks for an integer. An integer is a whole number.</p>"),
        learn("Many choices: case", "<p><code>case</code> compares one value with a list of <strong>patterns</strong>. Each pattern ends with <code>)</code>, and <code>;;</code> ends its lines.</p><!--term-->"
              "<p>Bash runs the lines of the first pattern that fits. <code>*)</code> fits anything, so put it last. <code>esac</code> is <code>case</code> backwards, and it closes the block.</p>",
              terms=[term("Pattern", "A text to compare with. In it, * stands for any characters.", "*)")],
              **sh("menu.sh", ["#!/bin/bash", 'case "$1" in', "  puffin)", '    echo "Nests in a burrow"', "    ;;", "  gull)", '    echo "Nests on rocks"', "    ;;", "  *)", '    echo "Not in my book"', "    ;;", "esac"], run=["bash menu.sh puffin", "bash menu.sh owl"]),
              cheat=cheat(('case "$1" in', "Starts a choice between cases"), ("puffin)", "The lines for this value"), ("*)", "Catches every other value"), (";;", "Ends one case"), ("esac", "Ends the case block"))),
        quiz("What is the pattern *) for in a case block?", ["It catches every value that no other pattern fits", "It repeats the block for every file", "It multiplies the value by itself", "It ends the script with a failure"],
             "The star fits any text. As the last pattern, it takes whatever is left."),
        quiz("Spot the bug. The lines of the case puffin end without something. What is missing before gull)?", ["The two semicolons ;;", "The word fi", "A second bracket", "The word done"],
             "Each case ends with ;; so that Bash knows where the next pattern starts. Without it, Bash reports a syntax error.",
             **sh("bug.sh", ["#!/bin/bash", 'case "$1" in', "  puffin)", '    echo "burrow"', "  gull)", '    echo "rocks"', "    ;;", "esac"], run=["bash bug.sh gull"]), error_ok=True),
        fill("Complete the test and the case block.", ['if [ "$count" [[-gt]] 10 ]; then echo "many"; fi', 'case "$1" in', "  [[*)]] echo other ;;", "[[esac]]"], [">", "fi"],
             "-gt compares numbers, *) catches the rest and esac closes the case block."),
        task("Your turn: the station menu", "<p>Write <code>info.sh</code> in the editor. Its first argument chooses the job.</p>"
             + steps("<code>photos</code>: show <strong>Photos:</strong> and the number of files in <code>~/station/photos</code>. If there are more than 4, also show <strong>Time to tidy up</strong>.",
                     "<code>errors</code>: show only the number of lines with <strong>ERROR</strong> in all <code>.log</code> files of <code>~/station/logs</code>.",
                     "Anything else: show <strong>Use: ./info.sh photos or ./info.sh errors</strong>"),
             [code("Chooses with case", "Use case \"$1\" in ... esac.", r"^\s*case\s"),
              runs("photos shows 5 and the tidy message", "Count with $(ls ~/station/photos | wc -l) and test it with -gt 4.", "bash info.sh photos", [has(["Photos: 5", "Time to tidy up"])]),
              runs("With 4 photos there is no tidy message", "Show the message only if the number is greater than 4.", "bash info.sh photos", [has("Photos: 4"), lacks("tidy")], remove=["~/station/photos/seal-01.jpg"]),
              runs("errors shows the number of ERROR lines", "Join the logs with cat, then count with grep -c ERROR.", "bash info.sh errors", [{"type": "output_has", "text": "5"}, lacks("ERROR")], add={"station/logs/extra.log": "07:00 ERROR Test\n"}),
              runs("Another word shows how to use it", "The last case is *) and shows the line that starts with Use:", "bash info.sh hello", [has("Use: ./info.sh photos or ./info.sh errors")])],
             ["#!/bin/bash", 'case "$1" in', "  photos)", "    n=$(ls ~/station/photos | wc -l)", '    echo "Photos: $n"', '    if [ "$n" -gt 4 ]; then echo "Time to tidy up"; fi', "    ;;",
              "  errors)", "    cat ~/station/logs/*.log | grep -c ERROR", "    ;;", "  *)", '    echo "Use: ./info.sh photos or ./info.sh errors"', "    ;;", "esac"],
             "Three cases: photos), errors) and *). Each one ends with ;;", cmd=edit("info.sh", ["bash info.sh photos"])),
        learn("What you know now", "<p>Your script can now offer a choice of jobs. Next, you will make it repeat a job many times.</p>",
              remember=["<code>=</code> compares text. <code>-eq</code>, <code>-gt</code> and <code>-lt</code> compare numbers.", "<code>case</code> is easier to read than many <code>elif</code> lines.", "<code>;;</code> ends each case, <code>*)</code> catches the rest and <code>esac</code> closes the block."]),
    ),
    # ------------------------------------------------------------------ 13.5
    lesson("repeat-for-each", "Repeat for Each", "Do the same job for many files or numbers with a for loop.",
        learn("One block, many times", "<p>A <strong>loop</strong> repeats lines. A <code>for</code> loop runs once for each word in a list. Each round, the variable holds the next word.</p><!--term-->"
              "<p>The repeated lines stand between <code>do</code> and <code>done</code>. This loop has three words in its list, so it runs three times.</p>",
              terms=[term("Loop", "Lines of a script that run again and again.", "for ... do ... done")],
              **sh("round.sh", ["#!/bin/bash", "for bird in puffin gull tern; do", '  echo "Look for a $bird"', "done"]),
              cheat=cheat(("for x in a b c; do", "Starts a loop over a list of words"), ("do ... done", "Holds the lines that repeat"))),
        learn("A loop over files", "<p>A pattern such as <code>*.jpg</code> becomes the list of matching names. Here each photo name goes into <code>f</code>, one per round.</p>"
              "<p>Write <code>\"$f\"</code> with quotes, because a file name can hold spaces.</p>",
              image=pic("script-for-loop.svg", "Three photo names go one at a time into the variable f. The lines between do and done run once for each name, so there are three rounds."),
              **sh("list.sh", ["#!/bin/bash", "cd ~/station/photos || exit 1", "for f in *.jpg; do", '  echo "Photo: $f"', "done"]),
              after="<p><code>cd ... || exit 1</code> stops the script if the folder is not there. If no name matches, <code>f</code> holds the text <code>*.jpg</code> itself.</p>"),
        quiz("How many times does the line inside this loop run?", ["3 times", "1 time", "2 times", "4 times"],
             "The list has three words: north, south and west.", predict=True,
             **sh("sides.sh", ["#!/bin/bash", "for side in north south west; do", '  echo "Check the $side camera"', "done"])),
        learn("Cut a name with basename", "<p><code>basename</code> removes the folders from a path. Give it an ending as a second word, and it removes that too.</p>",
              code=["basename station/photos/puffin-01.jpg", "basename station/photos/puffin-01.jpg .jpg"],
              after="<p>The first command keeps the ending, and the second one removes it. This helps when you build a new name. In a script, store the result: <code>name=$(basename \"$f\" .jpg)</code>.</p>",
              cheat=cheat(("basename path", "The file name without its folders"), ("basename file .jpg", "Also cuts the ending .jpg"))),
        quiz("Spot the bug: rm $f inside a loop. A file is called old map.txt. What is wrong?", ["Without quotes, rm gets two names: old and map.txt", "rm cannot delete files that a loop gives to it", "The dollar sign must stand after the name", "A loop cannot read names with the ending .txt"],
             "An unquoted variable is split at spaces. Write rm \"$f\". The wrong version could even delete another file called old."),
        learn("Try with echo first", danger("A loop repeats a mistake many times",
                  "A wrong <code>mv</code> or <code>rm</code> in a loop can rename, overwrite or delete every file in the list. There is no undo. Write <code>echo</code> in front of the command first. Take <code>echo</code> away only when the printed lines are right.")
              + "<p>With <code>echo</code>, the script shows what it would do, and changes nothing. Read each printed line: is the old name right, and is the new name right? The quotes are not shown in the output.</p>",
              **sh("test.sh", ["#!/bin/bash", "for f in ~/station/logs/*.log; do", '  echo mv "$f" "$f.old"', "done"]),
              cheat=cheat(("echo mv a b", "Shows the command and does not run it"))),
        quiz("Why do you write echo in front of mv in a new loop?", ["To see what would happen, without changing anything", "To make the loop run much faster than before", "To save a copy of each file before it is moved", "To give the script the right to move the files"],
             "echo only prints the line. When the printed lines are right, take echo away."),
        fill("Complete the loop over all photos.", ["[[for]] f in *.jpg; do", '  echo "[[$f]]"', "[[done]]"], ["fi", "while"],
             "for starts the loop, \"$f\" is the current name and done closes it."),
        task("Your turn: put the year in front", "<p>Write <code>rename.sh</code>. It puts <strong>2027-</strong> in front of the name of every photo in <code>~/station/photos</code>, so <code>puffin-01.jpg</code> becomes <code>2027-puffin-01.jpg</code>.</p>"
             + steps("Loop over <code>~/station/photos/*.jpg</code>.", "Get the name without folders with <code>basename</code>.", "First put <code>echo</code> in front of <code>mv</code>, run the script and read the list.",
                     "Then take <code>echo</code> away and run it <strong>once</strong>.")
             + "<p>If the names begin with 2027-2027-, press <strong>Start again</strong>: the script ran twice.</p>",
             [code("Uses a for loop", "Write for f in ~/station/photos/*.jpg; do", r"^\s*for\s+\w+\s+in\s"),
              check("exists", "puffin-01.jpg has its new name", "Move each file to ~/station/photos/2027- followed by its name.", path="station/photos/2027-puffin-01.jpg"),
              check("exists", "The other photos have new names too", "The loop must go through every .jpg file.", path="station/photos/2027-seal-01.jpg"),
              check("exists", "The third puffin is renamed", "Run the script without echo in front of mv.", path="station/photos/2027-puffin-03.jpg"),
              check("gone", "No old name is left", "Use mv, not cp.", path="station/photos/gull-01.jpg")],
             ["#!/bin/bash", "for f in ~/station/photos/*.jpg; do", '  name=$(basename "$f")', '  mv "$f" ~/station/photos/"2027-$name"', "done", "ls ~/station/photos"],
             "Inside the loop: name=$(basename \"$f\"), then mv \"$f\" to the folder with 2027-$name.", cmd=edit("rename.sh", ["bash rename.sh"])),
        learn("What you know now", "<p>One loop can do the work of a hundred typed commands. Next, you will repeat for as long as a test is true.</p>",
              remember=["<code>for f in *.jpg; do ... done</code> runs once for each name.", "Keep quotes round <code>\"$f\"</code>.", "Put <code>echo</code> in front of <code>mv</code> or <code>rm</code> until the list is right."]),
    ),
    # ------------------------------------------------------------------ 13.6
    lesson("repeat-while", "Repeat While", "Repeat as long as a test is true, and read a file line by line.",
        learn("while", "<p>A <code>while</code> loop tests first. As long as the test is true, the lines between <code>do</code> and <code>done</code> run again.</p>"
              "<p>Here <code>n</code> is a <strong>counter</strong>. The sum <code>$((n + 1))</code> adds one to it in each round.</p><!--term-->",
              terms=[term("Counter", "A variable that counts the rounds of a loop.", "n=$((n + 1))")],
              **sh("three.sh", ["#!/bin/bash", "n=1", 'while [ "$n" -lt 4 ]; do', '  echo "Round $n"', "  n=$((n + 1))", "done"]),
              cheat=cheat(("while [ test ]; do", "Repeats as long as the test is true"))),
        learn("A loop must end", "<p>Something in the loop must change the test. Without the line <code>n=$((n + 1))</code>, <code>n</code> stays 1 and the loop never stops.</p><!--term-->"
              "<p>Before you run a loop, find the line that changes the counter. If a script of yours does not stop, press <strong>Ctrl + C</strong>.</p>",
              terms=[term("Endless loop", "A loop whose test never becomes false. Ctrl + C stops it.")],
              cheat=cheat(("Ctrl + C", "Stops a script that does not end"))),
        quiz("Will this loop stop? It starts with n=5, tests [ \"$n\" -gt 0 ], and each round does n=$((n + 1)).", ["No, because n only grows and stays above 0", "Yes, after five rounds of the loop", "Yes, after one round of the loop", "No, because -gt cannot compare with 0"],
             "n becomes 6, 7, 8 and so on. It is always greater than 0. To count down, use n=$((n - 1))."),
        learn("break and continue", "<p><code>break</code> leaves the loop at once. <code>continue</code> skips the rest of this round and goes to the next one.</p>",
              **sh("skip.sh", ["#!/bin/bash", "for n in 1 2 3 4 5; do", '  if [ "$n" -eq 2 ]; then continue; fi', '  if [ "$n" -eq 4 ]; then break; fi', '  echo "Nest $n"', "done", 'echo "Done"']),
              after="<p>Nest 2 is skipped. At 4 the loop ends, and the script goes on after <code>done</code>. Both words also work in <code>while</code> loops.</p>",
              cheat=cheat(("break", "Leaves the loop"), ("continue", "Goes to the next round"))),
        learn("Read a file line by line", "<p><code>done &lt; file</code> gives the file to the loop as its input. Each round, <code>read</code> takes the next line. When no line is left, <code>read</code> fails and the loop ends.</p>",
              **sh("lines.sh", ["#!/bin/bash", "while read -r line; do", '  echo "> $line"', "done < ~/station/readme.txt"]),
              after="<p>The redirect stands after <code>done</code>, not after <code>read</code>. Otherwise each round would start at the first line again.</p><p>If the last line of a file does not end with Enter, this loop skips it. Files that you save in nano are fine, because nano adds the line end.</p>",
              cheat=cheat(("done < file", "Feeds a file to the loop"), ("while read -r line; do", "Takes one line in each round"))),
        learn("Split a CSV line", "<p>In a CSV file, commas separate the values. <code>IFS=,</code> in front of <code>read</code> tells it to split the line at commas. Give <code>read</code> one name for each column.</p><!--term-->",
              terms=[term("IFS", "Short for internal field separator: the characters where read cuts a line.", "IFS=,")],
              **sh("csv.sh", ["#!/bin/bash", "while IFS=, read -r date bird count ranger; do", '  echo "$ranger saw $count x $bird"', "done < ~/station/sightings/march.csv"]),
              after="<p>The first line of the file is the heading, so the first line of output looks odd. You can skip it with <code>continue</code>.</p>",
              cheat=cheat(("IFS=, read -r a b c", "Splits a line at the commas"))),
        quiz("What does done < january.csv do?", ["It sends the file into the loop, for read to take", "It writes the result of the loop into the file", "It stops the loop when the file is very small", "It runs the loop once for each file with that name"],
             "< means input from a file. The sign > would write to the file and empty it first."),
        quiz("A line says 2027-03-02,puffin,40,Mei. The script uses IFS=, read -r day kind number who. Which variable gets puffin?", ["kind", "day", "number", "who"],
             "The names get the values in order: day gets the date, kind gets puffin, number gets 40 and who gets Mei.", predict=True,
             **sh("one.sh", ["#!/bin/bash", "while IFS=, read -r day kind number who; do", '  echo "$kind"', "done < one.csv"], add={"one.csv": "2027-03-02,puffin,40,Mei\n"})),
        fill("Complete the loop that reads the January file.", ["while IFS=, [[read]] -r day bird count ranger; do", '  echo "$bird"', "[[done]] [[<]] january.csv"], [">", "fi"],
             "read takes one line in each round, done closes the loop, and < sends the file into it. The sign > would empty the file."),
        task("Your turn: the big counts", "<p>Write <code>big.sh</code>. It reads <code>~/station/sightings/january.csv</code> line by line.</p>"
             + steps("Skip the heading line, whose first value is <code>date</code>.", "For each count of 10 or more, show the bird and the count, such as <strong>puffin: 12</strong>."),
             [code("Reads line by line", "Use while IFS=, read -r ... ; do and put the file after done.", r"\bwhile\b"),
              runs("Shows the counts of 10 or more", "Test the third value with [ \"$count\" -ge 10 ].", "bash big.sh", [has(["puffin: 12", "gull: 31", "tern: 10"]), lacks("puffin: 8"), lacks("seal"), lacks("bird")]),
              runs("Works when the file changes", "Do not type the birds yourself. Read them from the file.", "bash big.sh", [has(["seal: 50", "owl: 10"]), lacks("gull")], add={"station/sightings/january.csv": HEAD + "2027-01-05,seal,50,Tom\n2027-01-06,tern,9,Ana\n2027-01-07,owl,10,Mei\n"})],
             ["#!/bin/bash", "while IFS=, read -r day bird count ranger; do", '  if [ "$day" = "date" ]; then continue; fi', '  if [ "$count" -ge 10 ]; then echo "$bird: $count"; fi', "done < ~/station/sightings/january.csv"],
             "Two tests inside the loop: one with continue for the heading, one with -ge 10.", cmd=edit("big.sh", ["bash big.sh"])),
        learn("What you know now", "<p>You can now repeat by list or by test. Next, you will give a group of lines its own name.</p>",
              remember=["<code>while</code> repeats as long as its test is true, so something must change.", "<code>break</code> leaves a loop and <code>continue</code> starts the next round.", "<code>while IFS=, read -r ... ; do ... done &lt; file</code> reads a CSV file."]),
    ),
    # ------------------------------------------------------------------ 13.7
    lesson("functions", "Functions", "Give a job a name, and use it as many times as you like.",
        learn("A job with a name", "<p>A <strong>function</strong> is a group of lines with a name. Write the name, <code>()</code> and the lines between <code>{</code> and <code>}</code>. This only defines it.</p><!--term-->"
              "<p>To run it, write the name alone, without <code>()</code>.</p>",
              terms=[term("Function", "A named group of lines in a script. You run it by writing its name.", "greet() { ... }")],
              **sh("greet.sh", ["#!/bin/bash", "greet() {", '  echo "Welcome to Puffin Point"', "}", "greet", "greet"]),
              after="<p>Write functions near the top. Bash must read a function before it can run it.</p>",
              cheat=cheat(("name() { ... }", "Defines a function"))),
        learn("Arguments of a function", "<p>A function gets arguments like a script. Inside it, <code>$1</code> is the first word after the function's name, not the first argument of the script.</p>",
              after="<p>This script is run with <code>puffin</code>. Outside the function, <code>$1</code> is puffin. Inside, it is gull.</p>",
              **sh("say.sh", ["#!/bin/bash", "say() {", '  echo "Inside: $1"', "}", 'echo "Outside: $1"', 'say "gull"'], run=["bash say.sh puffin"])),
        quiz("What does this script show with: bash who.sh seal", ["Hello tern", "Hello seal", "Hello", "Hello who.sh"],
             "Inside the function, $1 is the word given to the function: tern.", predict=True,
             **sh("who.sh", ["#!/bin/bash", "hello() {", '  echo "Hello $1"', "}", "hello tern"], run=["bash who.sh seal"])),
        learn("local keeps it inside", "<p>A variable that a function sets is normally seen by the whole script. <code>local</code> keeps it inside the function, so it cannot overwrite another one.</p><p>Use it for every variable that only the function needs.</p><!--term-->",
              terms=[term("Local variable", "A variable that exists only inside its function.", "local name")],
              **sh("keep.sh", ["#!/bin/bash", 'bird="puffin"', "change() {", '  local bird="gull"', '  echo "Inside: $bird"', "}", "change", 'echo "Outside: $bird"']),
              cheat=cheat(("local x=1", "A variable only for this function"))),
        quiz("In the script keep.sh you remove the word local. What does the last line show?", ["Outside: gull", "Outside: puffin", "Outside: bird", "An error message"],
             "Without local, the function changes the bird variable of the whole script."),
        learn("echo gives text, return gives a result", "<p><code>echo</code> sends out a text, which you can catch with <code>$( )</code>. <code>return</code> sets the exit status: 0 for yes or success, another number for no. It does not send text.</p>",
              **sh("big.sh", ["#!/bin/bash", "is_big() {", '  if [ "$1" -gt 10 ]; then return 0; fi', "  return 1", "}", "double() {", "  echo $(($1 * 2))", "}", 'if is_big 31; then echo "big"; fi', 'echo "Twice: $(double 31)"']),
              after="<p><code>if</code> can test a function, as it tests any command. <code>return</code> takes only the numbers 0 to 255.</p>",
              cheat=cheat(("return 1", "Leaves the function with a status"), ("$(name arg)", "Catches the text that a function shows"))),
        quiz("A function must give back the text puffin to the rest of the script. What should it use?", ["echo, and the script catches it with $( )", "return puffin, as the last line", "exit puffin, as the last line", "local puffin, as the first line"],
             "return takes only a number. exit would end the whole script."),
        fill("Complete the function and use it.", ["say [[()]] {", '  [[local]] text="$1"', '  echo "$text"', "}", '[[say]] "Start"'], ["return", "[]"],
             "() after the name makes a function, local keeps text inside, and the name alone runs it."),
        task("Your turn: a station log", "<p>Write <code>log.sh</code> in the editor. It keeps a log in the file <code>station.log</code>.</p>"
             + steps("Write a function called <code>log</code>. It adds one line to <code>station.log</code>: today's date, a space and its first argument.",
                     "Get the date as 2027-06-14 with <code>date +%F</code>.", "Use the function for <strong>Start</strong> and for <strong>End</strong>.", "Show the log with <code>cat</code>."),
             [code("Has a function called log", "Write log() { on its own line.", r"^\s*log\s*\(\s*\)"),
              code("Uses log for Start and End", "Call the function by its name: log \"Start\" and later log \"End\".", r"^\s*log\s+\W?End"),
              runs("Writes the two dated lines", "The line inside log is echo with $(date +%F) and $1, added to station.log with >>", "bash log.sh", [{"type": "file_is", "path": "station.log", "text": "2027-06-14 Start\n2027-06-14 End"}, has(["Start", "End"])], remove=["station.log"]),
              runs("Keeps older lines", "Use >> so that the log grows.", "bash log.sh", [has(["Old line", "Start", "End"], "station.log")], add={"station.log": "Old line\n"})],
             ["#!/bin/bash", "log() {", '  local text="$1"', '  echo "$(date +%F) $text" >> station.log', "}", 'log "Start"', 'log "End"', "cat station.log"],
             "The function comes first, then the two calls, then cat station.log.", cmd=edit("log.sh", ["bash log.sh"])),
        learn("What you know now", "<p>Functions make long scripts short and clear. Next, you will make a script stop when something goes wrong.</p>",
              remember=["<code>name() { ... }</code> defines a function, and the name alone runs it.", "Inside, <code>$1</code> is the function's own argument, and <code>local</code> keeps a variable inside.", "<code>return</code> gives a status number. <code>echo</code> gives text."]),
    ),
    # ------------------------------------------------------------------ 13.8
    lesson("scripts-you-can-trust", "Scripts You Can Trust", "Make a script stop at a mistake, and find the mistake before it does harm.",
        learn("set -e: stop at a failure", "<p>Normally a script goes on after a command fails, and the next lines may then do harm. With <code>set -e</code> at the top, it stops there. In this script the folder does not exist, so <code>cd</code> fails.</p>",
              **sh("stop.sh", ["#!/bin/bash", "set -e", 'echo "Start"', "cd no-such-folder", 'echo "This line does not run"']), error_ok=True,
              after="<p>Without <code>set -e</code>, the last line would run, in the wrong folder.</p>",
              cheat=cheat(("set -e", "Stops the script when a command fails"))),
        learn("set -u: catch a wrong name", "<p>With <code>set -u</code>, using a variable that was never set is an error. It catches typing mistakes.</p>"
              "<p>A missing argument is not set either. <code>${1:-}</code> means \"the first argument, or empty if there is none\", so the script does not stop there.</p>",
              **sh("typo.sh", ["#!/bin/bash", "set -u", 'first="${1:-}"', 'echo "Argument: [$first]"', 'name="puffin"', 'echo "I saw a $nmae"']), error_ok=True,
              cheat=cheat(("set -u", "Stops at a variable that was never set"), ("${1:-}", "The first argument, or empty text"))),
        quiz("Which mistake does set -u catch?", ["A variable name that you typed wrongly", "A variable that holds an empty text", "A command name that you typed wrongly", "A folder name that does not exist"],
             "set -u reacts to a variable that has never been set. A variable set to empty text passes."),
        learn("pipefail, and the limits", "<p>A <strong>pipeline</strong> is a line of commands joined with <code>|</code>. Its status is normally that of its last command. <code>set -o pipefail</code> makes it fail if any part fails. Many scripts start with <code>set -euo pipefail</code>.</p>"
              "<p>It does not catch everything. <code>set -e</code> ignores a test after <code>if</code>, and most commands before <code>&amp;&amp;</code> or <code>||</code>. Some commands fail in a normal way, such as <code>grep</code> when it finds nothing.</p>",
              **sh("pipe.sh", ["#!/bin/bash", "cat missing.txt | sort", 'echo "Status: $?"', "set -o pipefail", "cat missing.txt | sort", 'echo "Status: $?"']), error_ok=True,
              cheat=cheat(("set -o pipefail", "A pipeline fails if any part fails"), ("set -euo pipefail", "All three safety settings"))),
        learn("Send errors to >&2", "<p>Linux has one stream for results and one for errors. <code>&gt;&amp;2</code> sends a message to the error stream.</p>"
              "<p>Then the message stays on the screen, even when the results go into a file. Here the result goes into <code>out.txt</code>, and the error is still shown.</p>",
              **sh("err.sh", ["#!/bin/bash", 'echo "A result"', 'echo "Something is wrong" >&2'], run=["bash err.sh > out.txt", "cat out.txt"]),
              cheat=cheat(("echo text >&2", "Writes an error message"))),
        learn("Check and watch", "<p><code>bash -n</code> reads a script and checks its grammar, without running it. <code>bash -x</code> runs it and shows each command first, after a <code>+</code> sign, with the variables filled in.</p>",
              **sh("watch.sh", ["#!/bin/bash", 'bird="puffin"', 'echo "I saw a $bird"'], run=["bash -n watch.sh", "bash -x watch.sh"]),
              after="<p><code>bash -n</code> shows nothing when the grammar is right. It does not find a misspelt command. <strong>ShellCheck</strong> is a free checker that finds many more mistakes, such as missing quotes.</p>",
              cheat=cheat(("bash -n name.sh", "Checks the grammar, runs nothing"), ("bash -x name.sh", "Runs and shows every step"))),
        quiz("You want to see the value that a variable has when a line runs. What do you use?", ["bash -x", "bash -n", "set -e", "cat -n"],
             "bash -x prints each command after the variables are filled in. bash -n runs nothing."),
        learn("The most dangerous empty variable", danger("An empty variable can delete everything",
                  "In <code>rm -r \"$dir\"/*</code>, an empty <code>dir</code> leaves <code>rm -r /*</code>. That deletes every file that you are allowed to delete, including your whole home folder. With <code>sudo</code>, it destroys the system.",
                  "Use <code>set -u</code> and also test that the variable is not empty, before any <code>rm</code>. Never try this line on a real computer.")
              + "<p>Safe scripts check first: <code>[ -z \"$dir\" ]</code> for empty, and <code>[ ! -d \"$dir\" ]</code> for not a folder. The sign <code>||</code> joins them: if either is true, stop.</p>",
              image=pic("script-empty-variable.svg", "With dir set to old, rm -r dir slash star removes only what is in the folder old. With dir empty, it becomes rm -r slash star, which hits the whole computer."),
              **sh("guard.sh", ["#!/bin/bash", "set -u", 'dir="${1:-}"', 'if [ -z "$dir" ] || [ ! -d "$dir" ]; then', '  echo "Give me a folder" >&2', "  exit 1", "fi", 'echo "Would empty $dir"'], run=["bash guard.sh", "bash guard.sh station"]), error_ok=True),
        quiz("A script runs dir=\"\" and later rm -r \"$dir\"/*. It has set -u. What happens?", ["set -u lets it pass, and rm gets /*", "set -u stops the script at the rm line", "rm gets no name at all and does nothing", "Bash fills in the current folder"],
             "dir is set, only empty, so set -u does not react. You also need a test for empty.", predict=True),
        fill("Complete the safety lines.", ["set [[-u]]", 'dir="[[${1:-}]]"', 'echo "Give me a folder" [[>&2]]'], ["-x", "$#"],
             "set -u catches names that were never set, ${1:-} gives empty text instead of an error, and >&2 sends the message as an error."),
        task("Spot the bug: repair clean.sh", "<p><code>clean.sh</code> should remove the files in the folder that you give it, and nothing else. It has three mistakes:</p>"
             + bullets("The variables have no quotes.", "There is no test for an empty argument.", "A <code>fi</code> is missing.")
             + danger("This script deletes files", "Repair all three before you run it. With an empty <code>dir</code>, the last lines can reach <code>/*</code>. The files that it removes are gone for good.")
             + "<p>Repair it, then run <code>bash clean.sh station/reports</code>. <code>*</code> does not include hidden files.</p><p><code>rm</code> deletes files only. If the folder is empty or holds another folder, <code>rm</code> shows an error. <code>&amp;&amp;</code> in the last line shows <strong>Emptied</strong> only if <code>rm</code> worked.</p>",
             [code("Tests for an empty argument", "Add [ -z \"$dir\" ] || in front of the folder test, inside the if line.", r"-z\s+\"\$|\$#\"?\s+-(eq|lt|ne)|=\s*\"\"|-n\s+\"\$"),
              runs("Empties the folder that you give it", "Keep the rm line, with quotes: \"$dir\"/*", "bash clean.sh station/reports",
                   [{"type": "gone", "path": "station/reports/a.txt"}, {"type": "gone", "path": "station/reports/b.txt"}, {"type": "exists", "path": "station/readme.txt"}, {"type": "exists", "path": "station/reports", "is": "dir"}], add={"station/reports/a.txt": "a", "station/reports/b.txt": "b"}),
              runs("Works with a space in the folder name", "Put double quotes round $dir in the test and in the rm line.", 'bash clean.sh "station/old notes"',
                   [{"type": "gone", "path": "station/old notes/ideas.txt"}, {"type": "exists", "path": "station/readme.txt"}], add={"station/old notes/ideas.txt": "x"}),
              runs("Refuses an empty argument", "With no argument, show Give me a folder and use exit 1. Check that the fi is there.", "bash clean.sh", [has("Give me a folder"), lacks("Emptied"), ends(1)])],
             ["#!/bin/bash", "set -u", 'dir="${1:-}"', 'if [ -z "$dir" ] || [ ! -d "$dir" ]; then', '  echo "Give me a folder" >&2', "  exit 1", "fi", 'rm "$dir"/* && echo "Emptied $dir"'],
             "The fi goes after exit 1. The test is [ -z \"$dir\" ] || [ ! -d \"$dir\" ], and the last line is rm \"$dir\"/* && echo \"Emptied $dir\"",
             cmd=edit("clean.sh", ["bash clean.sh station/reports"], start=CLEAN_BUG)),
        learn("What you know now", "<p>You can now write scripts that stop before they do harm. Next, you put the whole section together.</p>",
              remember=["<code>set -euo pipefail</code> stops at many mistakes, but not at all of them.", "<code>bash -n</code> checks the grammar and <code>bash -x</code> shows each step.", "Before <code>rm</code> with a variable, test that it is not empty."]),
    ),
    # ------------------------------------------------------------------ 13.9
    lesson("section-13-quiz-and-project", "Section 13 Quiz and Project", "Check what you know, then write a complete small tool that counts the birds.",
        learn("A skeleton to copy", "<p>Most good scripts have the same parts, in this order. Copy this shape when you start a new one.</p>"
              + script("#!/bin/bash", "# What this script does", "set -euo pipefail", "", "usage() {", '  echo "Use: tool.sh folder" >&2', "}", "",
                       'dir="${1:-}"', 'if [ ! -d "$dir" ]; then', "  usage", "  exit 1", "fi", "", 'for f in "$dir"/*; do', '  echo "Working on $f"', "done"),
              after=bullets("The shebang, and a comment that says what the script does.", "The safety settings.", "Functions, such as one that shows how to use the script.", "Checks of the arguments, with <code>exit 1</code> if they are wrong.", "The real work.")),
        quiz("What is $# in a script?", ["The number of arguments", "The first argument", "The name of the script", "The last exit status"],
             "$# counts the arguments. $1 is the first one and $? is the last exit status."),
        quiz("Which test is true when the text in $name is empty?", ['[ -z "$name" ]', '[ -f "$name" ]', '[ -d "$name" ]', '[ "$name" -eq 1 ]'],
             "-z means zero length."),
        quiz("The sign % gives what is left after a division. What does this script show?", ["2 and 4", "1, 2, 3 and 4", "1 and 3", "4 only"],
             "Each time n is odd, n % 2 is 1, so continue skips the echo. % gives the rest after a division.", predict=True,
             **sh("even.sh", ["#!/bin/bash", "for n in 1 2 3 4; do", '  if [ $((n % 2)) -eq 1 ]; then continue; fi', '  echo "$n"', "done"])),
        quiz("What does $1 mean inside a function?", ["The first argument given to the function", "The first argument of the script, always", "The name of the function itself", "The number of the round"],
             "A function has its own arguments."),
        quiz("A loop will rename 200 photos. What do you do first?", ["Put echo in front of mv and read the list", "Run it twice to see the difference", "Add sudo in front of the mv command", "Remove the quotes round the variable"],
             "With echo, the script shows the commands and changes nothing."),
        quiz("Why is rm -r \"$dir\"/* risky in a script without checks?", ["If dir is empty, the command becomes rm -r /*", "The star deletes the script before it ends", "rm cannot be used inside a script", "The quotes stop the star from working"],
             "An empty variable leaves the path /*, which is the top of the computer. Test for empty first."),
        fill("Complete the loop that reads a file line by line.", ["while read -r line; [[do]]", '  echo "$line"', "[[done]] < notes.txt"], ["then", "fi"],
             "A loop starts with do and ends with done."),
        fill("Complete the decision about the first argument.", ['if [ [[-z]] "$1" ]; then', '  echo "Give me a name" >&2', "  [[exit]] 1", "fi"], ["-f", "stop"],
             "-z is true for empty text, and exit 1 ends the script with a failure."),
        task("Project: Count the birds", "<p>Mei wants one report of all sightings. Write <code>birds.sh</code> in the editor. The CSV files are in <code>~/station/sightings</code>.</p>"
             + steps("Go through every <code>.csv</code> file there with a loop.", "For each file, show its name without <code>.csv</code>, then a colon and the total of the third column, such as <strong>january: 64</strong>. Skip the heading line.",
                     "At the end, show the total of all files as <strong>All:</strong> and the number.")
             + "<p>New files may arrive later, so do not type the file names yourself.</p>",
             [code("Uses a loop", "Use for f in ~/station/sightings/*.csv; do", r"^\s*(for|while)\s"),
              runs("Shows each month and the total", "Skip the heading with tail -n +2, add column 3 with awk, and keep a running total with $((all + sum)).", "bash birds.sh",
                   [has("february: 65"), has("january: 64"), has("march: 85"), has("All: 214")]),
              runs("Counts a new file too", "Use the pattern *.csv, so that a new file is counted.", "bash birds.sh", [has("april: 7"), has("All: 221")], add={"station/sightings/april.csv": HEAD + "2027-04-01,puffin,7,Mei\n"})],
             ["#!/bin/bash", "set -u", "all=0", "for f in ~/station/sightings/*.csv; do", '  sum=$(tail -n +2 "$f" |', "    awk -F, '{s += $3} END {print s + 0}')",
              '  echo "$(basename "$f" .csv): $sum"', "  all=$((all + sum))", "done", 'echo "All: $all"'],
             "Start with all=0. In the loop, get sum for one file, show it, and add it to all. In awk, print s + 0 shows 0 for a file with no sightings. A line that ends with | goes on in the next line.", cmd=edit("birds.sh", ["bash birds.sh"]), project=True),
        learn("Well done, Robin", "<p>You wrote a real tool. But you still start it by hand. In Section 14 the computer will run your scripts by itself at set times, and you will face the final challenges.</p>",
              image=pic("script-for-loop.svg", "Three photo names go one at a time into the variable f. The lines between do and done run once for each name.")),
    ),
]
if __name__ == "__main__":
    write(13, L)
