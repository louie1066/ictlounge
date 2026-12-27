"""Command Prompt course, Section 1: Meet the Command Prompt. See cmd_course_lib.py."""
from cmd_course_lib import *

L = [
    lesson("talk-to-your-computer", "Talk to Your Computer", "Find out what the Command Prompt is, why people still use it, and type your first command.",
        learn("Clicks or words?", "<p>You usually tell a computer what to do with clicks and taps. You open a window, press a button or drag a picture. This is called a <strong>graphical user interface</strong>, or GUI.</p>"
              "<p>There is another way. You can <strong>type</strong> what you want. In Windows, you do this in the <strong>Command Prompt</strong>. You type a command, press Enter, and the computer answers with text.</p><!--term--><!--term-->",
              terms=[term("Command", "A word that tells the computer to do one job.", "dir"), term("Command Prompt", "A Windows program where you type commands. Its short name is cmd.", "C:\\>")],
              image=pic("clicks-or-words.svg", "Two ways to do the same job. On the left, a window with folders and a mouse pointer: click. On the right, a dark window with the command dir: type."),
              cheat=cheat(("cmd", "The short name of the Command Prompt"))),
        learn("Why type when you can click?", "<p>Clicking is easy to learn. So why do people still type commands?</p>"
              + table(["Reason", "Example"], ["It is fast", "Rename 200 photos with one line."], ["It shows more", "See why your internet does not work."], ["It can repeat a job", "Save your commands in a file. Run them all again tomorrow."], ["It works from far away", "Look after a computer in another city that has no screen."])
              + "<p>IT helpers, game makers and website builders use commands every day.</p>"),
        quiz("You must change the names of 200 files. Why could the Command Prompt be the better tool?", ["One command can change all the names", "It has bigger buttons", "It makes the files smaller", "It needs no keyboard"], "In a window you often change names one by one. A single command can do them all. You will do this in Section 5."),
        learn("Your job at Comet FM", "<p>In this course you are <strong>Sam</strong>, the new computer helper at <strong>Comet FM</strong>, a school radio station. The station's PC is a mess. Files are in the wrong places, there is no backup, and something keeps going wrong during the show.</p>"
              "<p>You will fix it all with commands.</p><p><strong>It is safe to try things.</strong> The black windows in these lessons are a <strong>practice PC</strong>. It lives only on this page. It cannot see or change anything on your own computer.</p>",
              image=pic("comet-fm.svg", "A small radio studio with a microphone, a computer and a sign that says Comet FM, on air.")),
        learn("Your first command", "<p>The command <code>echo</code> says your words back to you, like an echo in the mountains.</p>",
              code=["echo Hello, Comet FM!", "echo I am the new helper"],
              after="<ul><li>First comes the command: <code>echo</code>.</li><li>Then a space.</li><li>Then the words to show.</li></ul><p>Nothing happens until you press <strong>Enter</strong>.</p>",
              cheat=cheat(("echo Hello", "Shows the word Hello"), ("Enter", "Sends your command"))),
        task("Your turn: say good morning", steps("Click in the black window, or tap the typing box.", "Type <code>echo Good morning, Comet FM</code> and press Enter.", "Then use <code>echo</code> once more, with words of your own.", "Press <strong>Submit</strong>."),
             [check("output_has", "Shows Good morning, Comet FM", "Type echo, a space, and then Good morning, Comet FM", text="Good morning, Comet FM"),
              check("typed", "Uses echo again with your own words", "Use echo a second time, with different words.", pattern=r"^echo\s+(?!good morning,? comet fm\W*$)\S")],
             ["echo Good morning, Comet FM", "echo The show starts soon"], "Type the word echo first, then one space, then the words. Press Enter after each command."),
        learn("What you know now", "<p>You can now give a computer an order with words. Next, you will find out what the parts of a command are called.</p>",
              remember=["In the Command Prompt, you type a command and press Enter.", "<code>echo</code> shows your words on the screen.", "The practice PC is safe. It never touches your own computer."]),
    ),
    lesson("parts-of-a-command", "The Parts of a Command", "Read the prompt, and learn what goes after the command: names and switches.",
        learn("The prompt is waiting for you", "<p>Look at the start of each line in the window:</p>" + screen("hostname")
              + "<p><code>C:\\Users\\Sam&gt;</code> is the <strong>prompt</strong>. It means \"I am ready. What shall I do?\" It also shows the folder that you are in.</p><!--term--><p>You do not type the prompt. You type after the <code>&gt;</code> sign.</p>",
              terms=[term("Prompt", "The text that shows the PC is ready for a command.", "C:\\Users\\Sam>")]),
        learn("Commands that tell you about the PC", "<p>These commands are only one word. They change nothing. They only tell you something.</p>",
              code=["whoami", "hostname", "ver"],
              after="<ul><li><code>whoami</code> (who am I) shows the computer and the person who is signed in.</li><li><code>hostname</code> shows the name of the computer.</li><li><code>ver</code> shows the version of Windows.</li></ul>",
              cheat=cheat(("whoami", "Shows who is signed in"), ("hostname", "Shows the name of the PC"), ("ver", "Shows the version of Windows"))),
        learn("Switches change how a command works", "<p>Type only <code>date</code>, and the PC shows the date and then asks you for a new one. Press Enter to keep the old date. Add <code>/t</code>, and it only shows the date.</p>"
              "<p>The part that starts with <code>/</code> is called a <strong>switch</strong>. It turns something on or off, like a light switch.</p><!--term--><!--term-->",
              terms=[term("Switch", "A letter or word after / that changes how a command works.", "/t"), term("Argument", "What the command works with, such as a name or a text.", "echo Hello")],
              code=["date /t", "time /t"], image=pic("command-parts.svg", "The command dir /b Music in three coloured parts: dir is the command, /b is the switch and Music is the argument."),
              cheat=cheat(("date /t", "Shows the date"), ("time /t", "Shows the time"), ("/", "Starts a switch"))),
        quiz("Look at this command: echo Hello Mia. Which part is the argument?", ["Hello Mia", "echo", "The space", "There is no argument"], "echo is the command. Hello Mia is what it works with, so that is the argument."),
        learn("Capitals and spaces", "<p>Capital letters do not matter in commands. <code>HOSTNAME</code>, <code>Hostname</code> and <code>hostname</code> are the same.</p><p>Spaces do matter. Put a space between the command and the next part.</p>"
              + screen("ECHO Hello", "echoHello"), cheat=cheat(("ECHO = echo", "Capitals do not matter in commands"))),
        learn("Ask for help with /?", "<p>Nobody knows every switch. Add <code>/?</code> to a command, and it explains itself.</p>", code=["cls /?", "date /?"],
              after="<p>The practice PC gives short help. A real PC gives you more.</p><p>The command <code>help</code> shows a list of many commands.</p>", cheat=cheat(("date /?", "Explains the command date"), ("help", "Lists many commands"))),
        fill("Complete the commands.", ["[[hostname]]", "date [[/t]]", "ver [[/?]]"], ["\\t", "?/"], "hostname shows the name of the PC. /t only shows the date. /? asks for help. A switch starts with the / sign."),
        task("Your turn: fill in the station card", "<p>The station manager needs a card with facts about this PC. Find them with commands.</p>" + steps("Show the name of the PC.", "Show who is signed in.", "Show the date, without the question for a new date.", "Ask the command <code>time</code> for help."),
             [check("typed", "Shows the name of the PC", "Use the command hostname.", pattern=r"^hostname$"), check("typed", "Shows who is signed in", "Use the command whoami. It has no spaces.", pattern=r"^whoami$"),
              check("typed", "Shows only the date", "Type date, a space, and the switch /t", pattern=r"^date\s*/t$"), check("typed", "Asks for help about time", "Type time, a space, and /?", pattern=r"^time\s*/\?$|^help time$")],
             ["hostname", "whoami", "date /t", "time /?"], "The first two commands are one word each. For the date, add /t. For help, add /?"),
        learn("What you know now", "<p>Every command in this course has the same shape: the command first, then switches and arguments.</p>",
              remember=["The prompt shows where you are. You type after the <code>&gt;</code> sign.", "A switch starts with <code>/</code> and changes how the command works.", "Add <code>/?</code> to a command to see its help."]),
    ),
    lesson("when-it-goes-wrong", "When Something Goes Wrong", "Read error messages without fear, and fix a mistake with a few keys.",
        learn("The most famous error message", "<p>Everybody makes typing mistakes. This is what happens:</p>" + screen("hostnmae")
              + "<p>In simple words: \"I looked for <code>hostnmae</code>, but there is no command or program with that name.\"</p><p>Nothing is broken. Check the spelling and try again.</p>",
              cheat=cheat(("not recognized", "The first word is not a command. Check its spelling"))),
        learn("Three questions to ask", "<p>When you see an error, ask yourself:</p>" + steps("Is the <strong>first word</strong> spelled correctly?", "Is there a <strong>space</strong> after it?", "Does the message name a part of my line? Look at that part.")
              + "<p>In our practice window, a yellow <strong>Fix this</strong> box also helps you. A real PC does not have this box, so read the message first.</p>"),
        quiz("You type who ami and you see an error. What is the problem?", ["There is a space in the middle of the command", "Capitals are missing", "The PC is locked", "The switch is missing"], "whoami is one word. With a space, the PC looks for a command called who, and there is none."),
        learn("Keys that save you time", "<p>Good users do not type everything twice.</p>"
              + table(["Key", "What it does"], ["Up arrow", "Brings back the last command. Press it again to go further back."], ["Down arrow", "Goes forward again."], ["Left and right arrows", "Move through the line, so you can fix one letter."], ["Esc", "Clears the line that you are typing."], ["Ctrl + C", "Stops a command that is still working."])
              + "<p>On a phone, use the small buttons under the window.</p>", cheat=cheat(("Up arrow", "Brings back the last command"), ("Esc", "Clears the line"), ("Ctrl + C", "Stops a command that is still working"))),
        learn("Clean the window", "<p>After many commands the window is full. The command <code>cls</code> (clear screen) makes it empty.</p>", code=["ver", "cls"],
              after="<p><code>cls</code> only clears the text. It does not delete any files.</p>", cheat=cheat(("cls", "Clears the screen"))),
        quiz("cls deletes your files.", ["False", "True"], "False. cls only clears the text in the window. Your files stay where they are."),
        task("Spot the bug: three bad commands", "<p>The last helper left a note with three commands. Each one has a mistake:</p>" + bullets("<code>hostnane</code>", "<code>who ami</code>", "<code>time \\t</code>")
             + "<p>Type the three commands <strong>correctly</strong>, so that the PC shows its name, the user and the time. Then clear the screen.</p>",
             [check("typed", "Shows the name of the PC", "The first word should be hostname, with an m.", pattern=r"^hostname$"), check("typed", "Shows the user", "whoami is one word, with no space.", pattern=r"^whoami$"),
              check("typed", "Shows only the time", "A switch starts with /, not with \\. Type time /t", pattern=r"^time\s*/t$"), check("typed", "Clears the screen", "Use the command cls.", pattern=r"^cls$")],
             ["hostname", "whoami", "time /t", "cls"], "Look at the letters, the spaces and the signs. There are two signs that look alike: / and \\."),
        learn("What you know now", "<p>Errors are messages, not punishments. Read them, fix one thing and try again.</p>",
              remember=["\"Not recognized\" means that the first word is not a command. Check its spelling.", "Press the up arrow to bring back a command and fix it.", "<code>cls</code> clears the screen, not your files."]),
    ),
    lesson("on-your-own-pc", "Open It on Your Own PC", "Open the real Command Prompt in Windows, and learn the rules that keep you safe.",
        learn("Open the Command Prompt", "<p>You need a computer with Windows for this step. No Windows? Use the practice PC in these lessons for everything.</p>"
              + steps("Press the <strong>Windows key</strong>.", "Type <strong>cmd</strong>.", "Click <strong>Command Prompt</strong>.") + "<p>In Windows 11, it usually opens inside an app called <strong>Terminal</strong>. The commands are the same.</p><p>To close it, type <code>exit</code> and press Enter.</p><p><strong>At school,</strong> the Command Prompt may be switched off. Ask your teacher. Do not try to get round it.</p>",
              image=pic("open-cmd.svg", "Three steps: press the Windows key, type cmd, click Command Prompt."), cheat=cheat(("exit", "Closes the Command Prompt"))),
        learn("Command Prompt, PowerShell or Terminal?", table(["Name", "What it is"], ["Command Prompt", "The program in this course. Its prompt looks like <code>C:\\Users\\Sam&gt;</code>"], ["PowerShell", "A newer program with more powerful commands. Its prompt starts with <code>PS</code>."], ["Terminal", "The window around them. It can show both, each in its own tab."])
              + "<p>If your prompt starts with <code>PS</code>, you are in PowerShell. Some commands work differently there. Type <code>cmd</code> and press Enter to change to the Command Prompt.</p><p>Mac and Linux computers have their own terminal, with other commands.</p>",
              cheat=cheat(("PS C:\\>", "This is PowerShell. Type cmd to change"))),
        quiz("Your prompt says PS C:\\Users\\Mia>. What does this tell you?", ["You are in PowerShell", "You are in the Command Prompt", "The PC has an error", "The PC is asking for a password"], "A prompt that starts with PS belongs to PowerShell. Type cmd to go to the Command Prompt."),
        learn("Stay safe: four rules", steps("<strong>Never run a command that you do not understand.</strong> Look it up first with <code>/?</code>.", "<strong>Never paste a command because a website, a message or a caller tells you to.</strong> Some fake web pages say \"Prove that you are human: paste this\". It is a trick to put harmful software on your PC.",
                                                    "<strong>Deleted means gone.</strong> The command to delete files does not use the Recycle Bin.", "<strong>Only work on computers that are yours,</strong> or when the owner says yes."),
              image=pic("paste-trick.svg", "A fake web page says: Prove you are human, copy this and paste it. A red warning sign says stop.")),
        quiz("A web page says: \"Press the Windows key and R, then paste this text to prove that you are human.\" What do you do?", ["Close the page and do not paste anything", "Paste it, because it is only text", "Paste it, but only once", "Send it to a friend to try"], "Real websites never ask for this. The text is a command that can harm your PC. Close the page, and tell an adult or your IT helper."),
        learn("Try it on a real PC (optional)", "<p>These commands only show things. They are safe on your own computer:</p>" + bullets("<code>ver</code>", "<code>whoami</code>", "<code>hostname</code>", "<code>date /t</code>") + "<p>The date can look different. Your PC uses the date style of your country.</p>",
              remember=["Open it: Windows key, type cmd, press Enter.", "A prompt that starts with PS is PowerShell, not the Command Prompt.", "Never paste a command that a stranger or a web page gives you."]),
    ),
    lesson("section-1-quiz-and-project", "Section 1 Quiz and Project", "Check what you know, then do the morning check at Comet FM.",
        quiz("What does the prompt show?", ["That the PC is ready, and the folder you are in", "That the PC has an error", "The name of the last command", "How much power is left"], "The prompt, such as C:\\Users\\Sam>, shows that the PC is ready and which folder you are in."),
        quiz("Which command shows only the time, with no question after it?", ["time /t", "time", "time \\t", "/t time"], "The switch /t comes after the command. It starts with /, not with \\."),
        quiz("You see: 'eco' is not recognized as an internal or external command. What do you do?", ["Check the spelling: it should be echo", "Restart the PC", "Type it again in capitals", "Delete a file"], "The first word has a spelling mistake. Capitals make no difference."),
        quiz("What is /? for?", ["It shows the help of a command", "It asks the PC a question about you", "It finds a lost file", "It deletes a mistake"], "Add /? to a command to see what it does and which switches it has."),
        quiz("Which key brings back your last command?", ["The up arrow", "Esc", "The space bar", "The left arrow"], "The up arrow brings back the last command. Then you can change it or run it again."),
        task("Project: the morning check", "<p>Every morning, the helper checks the station's PC before the show. Do the check now:</p>" + steps("Clear the screen.", "Show the text <strong>MORNING CHECK</strong>.", "Show the date and the time, without questions.", "Show the name of the PC, and who is signed in.", "Show the version of Windows.", "Show the text <strong>All ready</strong>."),
             [check("typed", "Clears the screen", "Start with cls.", pattern=r"^cls$"), check("output_has", "Shows MORNING CHECK, and later All ready", "Use echo for both texts: MORNING CHECK first, All ready at the end.", text=["MORNING CHECK", "All ready"]),
              check("typed", "Shows the date", "Use date /t", pattern=r"^date\s*/t$"), check("typed", "Shows the time", "Use time /t", pattern=r"^time\s*/t$"), check("typed", "Shows the name of the PC", "Use hostname.", pattern=r"^hostname$"),
              check("typed", "Shows who is signed in", "Use whoami.", pattern=r"^whoami$"), check("typed", "Shows the version of Windows", "Use ver.", pattern=r"^ver$")],
             ["cls", "echo MORNING CHECK", "date /t", "time /t", "hostname", "whoami", "ver", "echo All ready"], "You know all these commands: cls, echo, date, time, hostname, whoami and ver. Two of them need /t.", project=True),
        learn("Eight commands every morning?", "<p>You typed eight commands. Tomorrow you would have to type them all again. In Section 8, you will put them in one file and run them with <strong>one</strong> word.</p><p>First, you need to find your way around the folders. That is Section 2.</p>"),
    ),
]
if __name__ == "__main__":
    write(1, L)
