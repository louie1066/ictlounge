"""Writes content/python-course-2/section-8.json: Python Course 2, Section 8 "File Handling".

Run:  python3 scripts/make_python2_section8.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams_s8.py.
Virtual files (engine item A): "vfiles" on a step gives its starting files, {"name.txt": [lines]}; a test can have its own "vfiles"
({} = no files). "file_has" checks look inside a file the program wrote.
IGCSE pseudocode has OPENFILE ... FOR READ / FOR WRITE, READFILE, WRITEFILE and CLOSEFILE; append ("a") is a Python extra.
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines of 31 characters or fewer.
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-8.json"
AR = "\u2190"   # pseudocode arrow
MAX = 31


def img(name, alt, h):
    return {"src": f"python-course-2/{name}.svg", "alt": alt, "width": 640, "height": h}


def has(text):
    return {"type": "output_has", "text": text, "label": f"Shows {text}", "fail": f"The program should show {text}."}


def lacks(text):
    return {"type": "output_lacks", "text": text, "label": f"Does not show {text}", "fail": f"The program should not show {text} here."}


def fhas(name, text, label=None):
    return {"type": "file_has", "name": name, "text": text, "label": label or f"{name} holds {text}",
            "fail": f"{name} should hold {text}. Look at the Files panel after you run your program."}


def code_has(pattern, label, fail, n=1):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n > 1:
        c["min"] = n
    return c


def code_lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def tf(ask, true, explain):
    return {"type": "quiz", "ask": "True or False: " + ask, "options": ["True", "False"], "answer": 0 if true else 1, "explain": explain}


def quiz(ask, options, explain):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain}


def predict(code, options, explain, pseudo=None, vfiles=None):
    s = {"type": "quiz", "predict": True, "ask": "Predict what this program shows. Choose your answer, then run it to check.", "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    if vfiles:
        s["vfiles"] = vfiles
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def fill(ask, code, extra, explain, pseudo=None):
    s = {"type": "fill", "ask": ask, "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"extra": extra, "explain": explain})
    return s


def task(title, html, starter, hint, solution, checks=None, tests=None, inputs=None, image=None, project=False, vfiles=None):
    s = {"type": "code", "title": title, "html": html}
    if project:
        s["project"] = True
    if image:
        s["image"] = image
    if vfiles:
        s["vfiles"] = vfiles
    s["starter"] = starter
    s["hint"] = hint
    if inputs is not None:
        s["inputs"] = inputs
    if checks is not None:
        s["checks"] = checks
    if tests is not None:
        s["tests"] = tests
    s["solution"] = solution
    return s


def learn(title, html, code=None, pseudo=None, after=None, cheat=None, image=None, terms=None, remember=None, vfiles=None):
    s = {"type": "learn", "title": title, "html": html}
    if terms:
        s["terms"] = terms
    if remember:
        s["remember"] = remember
    if vfiles:
        s["vfiles"] = vfiles
    if code:
        s["code"] = code
    if pseudo:
        s["pseudo"] = pseudo
    if after:
        s["after"] = after
    if cheat:
        s["cheat"] = cheat
    if image:
        s["image"] = image
    return s


def term(word, say, eg=None, mark=None):
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
    if mark:
        t["mark"] = mark
    return t


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cheat(code, say):
    return {"code": code, "say": say}


T = "<!--term-->"
PETS = {"pets.txt": ["cat", "dog", "fish"]}
NAMES = {"names.txt": ["Ana", "Raj", "Lee"]}
ZOO = {"zoo.txt": ["lion", "zebra", "panda"]}
TEMPS = {"temps.txt": ["18", "21", "19", "24", "16"]}

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "why-use-files",
    "title": "Why Use Files?",
    "summary": "Keep data after a program ends by storing it in a text file. Open a file, read it and close it.",
    "steps": [
        learn("Data that disappears",
              "<p>A game stores your best score in a variable. When the program ends, the variable is gone, and so is your score.</p>"
              f"<p>To keep data for next time, a program saves it in a <strong>file</strong>.</p>{T}<p>In this course the files are <strong>text files</strong>.</p>{T}"
              "<p>When you click <strong>Try it</strong>, a <strong>Files</strong> panel under the output shows the files the program can use.</p>",
              code=["f = open(\"pets.txt\", \"r\")", "text = f.read()", "f.close()", "print(text)"],
              after=ul("The program shows the three lines of <code>pets.txt</code>: cat, dog and fish.",
                       "The file is still there after the program ends. Run it again and it shows the same lines."),
              cheat=[cheat("text = f.read()", "Read the whole file into one string.")],
              image=img("file-keeps-data", "When a program ends, its variables in memory, such as best = 42 and name = Ana, are gone. A file called best.txt in storage still holds 42 and Ana. A file keeps data after the program ends, so it can be loaded the next time", 450),
              terms=[term("File", "A named store of data, kept in storage, that is still there after the program ends.", eg="pets.txt", mark=".txt"),
                     term("Text file", "A file that holds lines of text, one after another.", eg="cat", mark="cat")],
              vfiles=PETS),
        quiz("Why do programs store data in a file?",
             ["So the data is still there after the program ends", "So the program runs faster", "Because variables cannot hold text", "So the program does not need input"],
             "Variables are lost when a program ends. A file is saved in storage, so the data can be loaded again next time."),
        learn("Open, use, close",
              f"<p>To use a file, a program first opens it.</p>{T}<p>The second value in <code>open</code> is the <strong>mode</strong>.</p>{T}"
              f"<p><code>\"r\"</code> means read. When the program has finished with the file, it closes it.</p>{T}",
              code=["f = open(\"pets.txt\", \"r\")", "text = f.read()", "f.close()", "print(\"Pets:\")", "print(text)"],
              after=ul("<code>f</code> is the name the program uses for the open file.", "<code>f.read()</code> gives every line of the file as one string.",
                       "<code>f.close()</code> comes after the last time the file is used."),
              cheat=[cheat("f = open(\"pets.txt\", \"r\")", "Open a file to read it (\"r\")."), cheat("f.close()", "Close the file when you have finished with it.")],
              image=img("file-open-close", "Every file job has three steps. 1 Open: f = open(name, \"r\"). 2 Use: text = f.read(). 3 Close: f.close(). Closing tells Python you have finished with the file", 460),
              terms=[term("open()", "Opens a file so the program can use it. It needs the file name and a mode.", eg="open(\"pets.txt\", \"r\")", mark="open"),
                     term("Mode", "How the file is opened: \"r\" to read, \"w\" to write or \"a\" to add to the end.", eg="open(\"pets.txt\", \"r\")", mark="\"r\""),
                     term("close()", "Closes a file when the program has finished with it.", eg="f.close()", mark="close")],
              vfiles=PETS),
        predict(["f = open(\"colours.txt\", \"r\")", "print(f.read())", "f.close()"],
                ["red, then blue", "red", "colours.txt", "blue, then red"],
                "f.read() gives the whole file, so both lines are shown, in the order they are stored.",
                vfiles={"colours.txt": ["red", "blue"]}),
        learn("Files in pseudocode",
              f"<p>Exam questions use pseudocode for files. The words are different, but the steps are the same: open, use, close.</p>{T}"
              "<p>In pseudocode the file name goes after every command. In Python, the open file has a name of its own, like <code>f</code>.</p>",
              code=["f = open(\"pets.txt\", \"r\")", "pet = f.readline()", "print(pet)", "f.close()"],
              pseudo=["OPENFILE \"pets.txt\" FOR READ", "READFILE \"pets.txt\", Pet", "OUTPUT Pet", "CLOSEFILE \"pets.txt\""],
              after=ul("Both versions show the first line, <code>cat</code>.", "<code>readline()</code> reads one line. You will use it a lot in the next lesson."),
              cheat=[cheat("OPENFILE \"a.txt\" FOR READ", "Pseudocode: open a file to read it.")],
              image=img("file-pseudo-python", "A table of pseudocode beside Python. OPENFILE \"a.txt\" FOR READ is f = open(\"a.txt\", \"r\"). READFILE \"a.txt\", Line is line = f.readline(). OPENFILE \"a.txt\" FOR WRITE is f = open(\"a.txt\", \"w\"). WRITEFILE \"a.txt\", Line is f.write(line + \"\\n\"). CLOSEFILE \"a.txt\" is f.close(). WRITEFILE adds the new line by itself", 450),
              terms=[term("OPENFILE", "Pseudocode for opening a file, FOR READ or FOR WRITE. CLOSEFILE closes it.", eg="OPENFILE \"pets.txt\" FOR READ", mark="FOR READ")],
              remember=["A file keeps data after the program ends.", "Open a file, use it, then close it.", "<code>\"r\"</code> opens a file to read it."],
              vfiles=PETS),
        tf("a program should close a file when it has finished using it.", True,
           "Closing the file tells Python you have finished with it. It is a good habit, and exam answers expect it."),
        fill("Complete the program so it shows everything in pets.txt.",
             ["f = [[open]](\"pets.txt\", [[\"r\"]])", "text = f.[[read]]()", "f.[[close]]()", "print(text)"],
             ["\"w\"", "write", "input"],
             "open with \"r\" opens the file to read. f.read() gives all of it. f.close() closes it."),
        task("Spot the bug: the missing pets",
             "<p>This program should show the pets in <code>pets.txt</code>. Instead it stops with an error. Find the bug and fix it.</p>",
             ["f = open(\"pets\", \"r\")", "text = f.read()", "f.close()", "print(text)"],
             "Look at the Files panel. What is the file's full name?",
             ["f = open(\"pets.txt\", \"r\")", "text = f.read()", "f.close()", "print(text)"],
             checks=[has("cat"), has("fish")], vfiles=PETS),
        task("Your turn: today's menu",
             "<p>The canteen keeps its menu in <code>menu.txt</code>. Write a program that:</p>"
             + ul("shows <code>Today's menu:</code>", "opens <code>menu.txt</code> to read it", "shows everything in the file", "closes the file"),
             ["# Show the menu file", ""],
             "Start with print(\"Today's menu:\"). Then open, read, close and print, as in the example.",
             ["print(\"Today's menu:\")", "f = open(\"menu.txt\", \"r\")", "text = f.read()", "f.close()", "print(text)"],
             checks=[has("Today's menu"), has("Pasta 3.80"), has("Salad 2.90"),
                     code_has(r"\.close\(\)", "Closes the file", "Close the file with f.close().")],
             vfiles={"menu.txt": ["Pizza 4.50", "Pasta 3.80", "Salad 2.90"]}),
    ]}

# ---------------------------------------------------------------- Lesson 2
L2 = {
    "id": "reading-line-by-line",
    "title": "Reading Line by Line",
    "summary": "Read a file one line at a time with readline() and a for loop, and remove the hidden new line with strip().",
    "steps": [
        learn("One line at a time",
              f"<p><code>read()</code> gives the whole file. Often a program needs one line at a time.</p>{T}"
              f"<p>Every line in a text file ends with a hidden <strong>new line</strong> character.</p>{T}",
              code=["f = open(\"names.txt\", \"r\")", "first = f.readline()", "second = f.readline()", "f.close()", "print(first)", "print(second)"],
              pseudo=["OPENFILE \"names.txt\" FOR READ", "READFILE \"names.txt\", First", "READFILE \"names.txt\", Second", "CLOSEFILE \"names.txt\"",
                      "OUTPUT First", "OUTPUT Second"],
              after=ul("The program shows <code>Ana</code> and <code>Raj</code>, with a blank line after each.", "The blank lines come from the hidden <code>\\n</code> at the end of each line."),
              cheat=[cheat("line = f.readline()", "Read the next line of the file.")],
              image=img("file-newline", "A file called names.txt holds the lines Ana, Raj and Lee. Each line really ends with a hidden new line character, written \\n, so the first line is Ana\\n. f.readline() gives Ana\\n, and print shows it with an extra blank line", 450),
              terms=[term("readline()", "Reads the next line of a file. After the last line, it gives an empty string.", eg="line = f.readline()", mark="readline"),
                     term("Newline", "The hidden character at the end of a line, written \\n. It starts the next line.", eg="\"Ana\\n\"", mark="\\n")],
              vfiles=NAMES),
        predict(["f = open(\"names.txt\", \"r\")", "a = f.readline()", "b = f.readline()", "f.close()", "print(b.strip())"],
                ["Raj", "Ana", "Lee", "Ana, then Raj"],
                "Each readline() reads the next line, so a is Ana and b is Raj. Only b is printed.",
                vfiles=NAMES),
        learn("strip() removes the new line",
              f"<p>The hidden <code>\\n</code> causes trouble. <code>\"Ana\\n\"</code> is not equal to <code>\"Ana\"</code>, so a comparison fails.</p>{T}",
              code=["f = open(\"names.txt\", \"r\")", "name = f.readline().strip()", "f.close()", "if name == \"Ana\":", "    print(\"Hello, Ana!\")"],
              after=ul("The program shows <code>Hello, Ana!</code>.", "Take out <code>.strip()</code> and nothing is shown: <code>\"Ana\\n\"</code> does not match."),
              cheat=[cheat("name = f.readline().strip()", "Read a line and remove its \\n.")],
              image=img("file-strip", "The line Raj followed by a hidden new line goes through line.strip() and comes out as just Raj. Raj with \\n == Raj is False, so without strip() a match is missed. int of 25\\n after strip() is 25. Strip first, then compare or convert", 440),
              terms=[term("strip()", "Removes spaces and the new line from both ends of a string.", eg="line.strip()", mark="strip")],
              vfiles=NAMES),
        quiz("readline() has already read every line of the file. What does the next readline() give?",
             ["An empty string \"\"", "The first line again", "An error", "The last line again"],
             "After the last line there is nothing left, so readline() gives an empty string. A program can use that to know the file has ended."),
        learn("Loop through every line",
              "<p>A <code>for</code> loop can read a file line by line, from the first line to the last. Python stops the loop at the end of the file.</p>"
              "<p>Exam pseudocode uses READFILE inside a loop that runs once for each line.</p>",
              code=["f = open(\"names.txt\", \"r\")", "for line in f:", "    print(line.strip())", "f.close()"],
              pseudo=["OPENFILE \"names.txt\" FOR READ", f"FOR I {AR} 1 TO 3", "  READFILE \"names.txt\", Name", "  OUTPUT Name", "NEXT I", "CLOSEFILE \"names.txt\""],
              after=ul("The program shows Ana, Raj and Lee, with no blank lines.", "<code>line</code> holds one line each time round the loop."),
              cheat=[cheat("for line in f:", "Loop through every line of the file.")],
              image=img("file-readline", "readline() reads the next line of names.txt each time it is called: the 1st call gives Ana\\n, the 2nd gives Raj\\n, the 3rd gives Lee\\n, and the 4th gives an empty string. An empty string means there are no more lines", 450),
              remember=["Each line ends with a hidden <code>\\n</code>.", "Use <code>strip()</code> before you compare or convert a line.", "<code>for line in f:</code> reads every line."],
              vfiles=NAMES),
        tf("f.readline() reads the whole file at once.", False, "readline() reads one line. read() reads the whole file."),
        fill("Complete the program so it shows every line of zoo.txt without blank lines.",
             ["f = open(\"zoo.txt\", \"r\")", "for [[line]] in f:", "    print(line.[[strip]]())", "f.close()"],
             ["readline", "close", "f"],
             "for line in f: gives one line each time. strip() removes the \\n so there are no blank lines."),
        task("Spot the bug: the answer that is never right",
             "<p>This quiz keeps the answer in <code>answer.txt</code>. When you type <code>Paris</code> it should show <code>Correct!</code>, but it shows <code>Try again</code>. Find the bug and fix it.</p>"
             "<p>Submit types <code>Paris</code> for you.</p>",
             ["f = open(\"answer.txt\", \"r\")", "right = f.readline()", "f.close()", "guess = input(\"Answer: \")", "if guess == right:", "    print(\"Correct!\")",
              "else:", "    print(\"Try again\")"],
             "What is hidden at the end of the line that was read? How do you remove it?",
             ["f = open(\"answer.txt\", \"r\")", "right = f.readline().strip()", "f.close()", "guess = input(\"Answer: \")", "if guess == right:",
              "    print(\"Correct!\")", "else:", "    print(\"Try again\")"],
             inputs=["Paris"], checks=[has("Correct!"), lacks("Try again")], vfiles={"answer.txt": ["Paris"]}),
        task("Your turn: add up the scores",
             "<p><code>scores.txt</code> holds one score on each line. Write a program that reads every line, adds the scores up and shows <code>Total: </code> and the total.</p>",
             ["total = 0", ""],
             "Loop with for line in f:. Turn each line into a number with int(line.strip()) before you add it.",
             ["total = 0", "f = open(\"scores.txt\", \"r\")", "for line in f:", "    n = int(line.strip())", "    total = total + n", "f.close()", "print(\"Total:\", total)"],
             checks=[has("Total: 44"), code_has(r"open\(", "Opens the file", "Open scores.txt with open()."),
                     code_lacks(r"\b44\b", "Works the total out", "Add the numbers from the file; do not type 44.")],
             vfiles={"scores.txt": ["12", "7", "20", "5"]}),
    ]}

# ---------------------------------------------------------------- Lesson 3
TODO = ["f = open(\"todo.txt\", \"w\")", "f.write(\"Shop\\n\")", "f.write(\"Swim\\n\")", "f.close()", "print(\"Saved\")"]
L3 = {
    "id": "writing-to-a-file",
    "title": "Writing to a File",
    "summary": "Open a file with \"w\" to write to it. Turn numbers into text and add the new line yourself.",
    "steps": [
        learn("Write a new file",
              f"<p>To save data, open a file in <strong>write mode</strong>.</p>{T}<p>If the file does not exist yet, Python makes it.</p>"
              f"<p>In pseudocode, READFILE reads a line and WRITEFILE writes one.</p>{T}",
              code=TODO,
              pseudo=["OPENFILE \"todo.txt\" FOR WRITE", "WRITEFILE \"todo.txt\", \"Shop\"", "WRITEFILE \"todo.txt\", \"Swim\"", "CLOSEFILE \"todo.txt\""],
              after=ul("Look at the Files panel: <code>todo.txt</code> now holds two lines.", "Python's <code>write()</code> does not add a new line, so each line ends with <code>\\n</code>.",
                       "Pseudocode's WRITEFILE starts a new line by itself."),
              cheat=[cheat("f = open(\"todo.txt\", \"w\")", "Open a file to write it (\"w\")."), cheat("f.write(\"Swim\\n\")", "Write a line. Add \\n yourself.")],
              image=img("file-modes", "Choose the mode when you open a file. \"r\" reads, and the file must exist. \"w\" writes, and wipes the file first. \"a\" appends, adding to the end. In pseudocode, OPENFILE uses FOR READ or FOR WRITE; \"a\" is a Python extra", 450),
              terms=[term("Write mode", "Opening a file with \"w\" so the program can write to it.", eg="open(\"todo.txt\", \"w\")", mark="\"w\""),
                     term("READFILE / WRITEFILE", "Pseudocode for reading one line from a file, or writing one line to it.", eg="WRITEFILE \"todo.txt\", Job", mark="WRITEFILE")]),
        learn("\"w\" wipes the file first",
              f"<p>Be careful. Opening an existing file with <code>\"w\"</code> deletes everything in it before you write.</p>{T}",
              code=["f = open(\"todo.txt\", \"w\")", "f.write(\"Swim\\n\")", "f.close()"],
              after=ul("Before the program runs, the Files panel shows three jobs.", "Afterwards, <code>todo.txt</code> holds only <code>Swim</code>.",
                       "Click <strong>Reset files</strong> to bring the three jobs back."),
              cheat=[cheat("open(name, \"w\")", "Write mode wipes the file first.")],
              image=img("file-write-wipes", "Before: a file holds Shop, Swim and Read. Opening it with \"w\" makes it empty. After f.write(\"Swim\\n\") it holds only Swim. Opening with \"w\" deletes what was there; use \"a\" to keep the old lines", 430),
              terms=[term("Overwrite", "Replace what was in a file. Opening with \"w\" overwrites the file.", eg="open(\"todo.txt\", \"w\")", mark="\"w\"")],
              vfiles={"todo.txt": ["Shop", "Swim", "Read"]}),
        predict(["f = open(\"log.txt\", \"w\")", "f.write(\"new\\n\")", "f.close()", "f = open(\"log.txt\", \"r\")", "print(f.read().strip())", "f.close()"],
                ["new", "old, then new", "old", "new, then old"],
                "\"w\" wipes log.txt before writing, so old is gone. The file only holds new.",
                vfiles={"log.txt": ["old"]}),
        learn("Numbers and new lines",
              "<p><code>write()</code> only takes text (a string). To save a number, turn it into text with <code>str()</code>.</p>"
              "<p>Then add <code>\"\\n\"</code>, so the next value starts on a new line.</p>",
              code=["scores = [25, 18, 30]", "f = open(\"scores.txt\", \"w\")", "for s in scores:", "    f.write(str(s) + \"\\n\")", "f.close()"],
              pseudo=["OPENFILE \"scores.txt\" FOR WRITE", f"FOR I {AR} 1 TO 3", "  WRITEFILE \"scores.txt\", S[I]", "NEXT I", "CLOSEFILE \"scores.txt\""],
              after=ul("<code>scores.txt</code> holds 25, 18 and 30, one on each line.", "<code>f.write(s)</code> on its own would give a TypeError.",
                       "Without <code>\"\\n\"</code>, the file would hold <code>251830</code>."),
              cheat=[cheat("f.write(str(n) + \"\\n\")", "Write a number as one line.")],
              image=img("file-write-line", "To write the number 25 as one line, str() turns it into the text \"25\", and + \"\\n\" adds the new line: f.write(str(score) + \"\\n\"). f.write(25) gives a TypeError because write needs a string. Without \"\\n\" the lines run together, such as 251830", 440),
              remember=["<code>\"w\"</code> wipes the file first.", "<code>write()</code> only takes strings: use <code>str()</code> for numbers.",
                        "Add <code>\"\\n\"</code> yourself to end each line."]),
        quiz("A program runs f.write(\"A\") and then f.write(\"B\"). What does the file hold?",
             ["One line: AB", "Two lines: A and B", "Only B", "An error"],
             "write() adds exactly the text it is given. With no \"\\n\", B goes straight after A on the same line."),
        tf("opening a file with \"w\" deletes what was in it before.", True, "Write mode starts the file again. Use \"a\" if you want to keep the old lines."),
        fill("Complete the program so pet.txt holds the line Rex.",
             ["f = open(\"pet.txt\", [[\"w\"]])", "f.[[write]](\"Rex\" + [[\"\\n\"]])", "f.close()"],
             ["\"r\"", "read", "print"],
             "\"w\" opens the file to write. write() puts the text in the file, and \"\\n\" ends the line."),
        task("Spot the bug: the times that run together",
             "<p>This program should save each lap time on its own line in <code>times.txt</code>. But the file holds <code>12159</code>. Find the bug and fix it.</p>",
             ["times = [12, 15, 9]", "f = open(\"times.txt\", \"w\")", "for t in times:", "    f.write(str(t))", "f.close()"],
             "What does write() need at the end of each line?",
             ["times = [12, 15, 9]", "f = open(\"times.txt\", \"w\")", "for t in times:", "    f.write(str(t) + \"\\n\")", "f.close()"],
             checks=[fhas("times.txt", "12\n15\n9", "times.txt holds 12, 15 and 9 on separate lines")]),
        task("Your turn: the shopping list",
             "<p>Write a program that:</p>"
             + ul("asks <code>Item: </code> three times", "writes each item on its own line in <code>shopping.txt</code>", "shows <code>Saved 3 items</code> at the end")
             + "<p>Submit types <code>milk</code>, <code>eggs</code> and <code>bread</code>.</p>",
             ["# Ask for 3 items, save them", ""],
             "Open shopping.txt with \"w\" before the loop. Inside a for loop that runs 3 times, use input() and f.write(item + \"\\n\").",
             ["f = open(\"shopping.txt\", \"w\")", "for i in range(3):", "    item = input(\"Item: \")", "    f.write(item + \"\\n\")", "f.close()", "print(\"Saved 3 items\")"],
             inputs=["milk", "eggs", "bread"],
             checks=[fhas("shopping.txt", "milk\neggs\nbread", "shopping.txt holds milk, eggs and bread, one per line"), has("Saved 3 items")]),
    ]}

# ---------------------------------------------------------------- Lesson 4
L4 = {
    "id": "adding-to-a-file",
    "title": "Adding to a File",
    "summary": "Open a file with \"a\" to add new lines to the end and keep the old ones.",
    "steps": [
        learn("Add to the end",
              f"<p>A visitor log should keep every name. Writing with <code>\"w\"</code> would lose the old ones.</p>{T}"
              "<p>IGCSE pseudocode only uses READ and WRITE. Append is a useful Python extra (A Level pseudocode has FOR APPEND).</p>",
              code=["f = open(\"visitors.txt\", \"a\")", "f.write(\"Lee\\n\")", "f.close()", "print(\"Added Lee\")"],
              after=ul("Look at the Files panel: Ana and Raj are still there, and Lee is added at the end.",
                       "Opening a file that does not exist with <code>\"a\"</code> makes a new, empty file first."),
              cheat=[cheat("f = open(\"log.txt\", \"a\")", "Open a file to add to the end (\"a\").")],
              image=img("file-append", "visitors.txt holds Ana and Raj. After opening it with \"a\" and running f.write(\"Lee\\n\"), it holds Ana, Raj and Lee. The old lines stay and the new line goes last", 420),
              terms=[term("Append mode", "Opening a file with \"a\" so new lines are added to the end. The old lines stay.", eg="open(\"log.txt\", \"a\")", mark="\"a\"")],
              vfiles={"visitors.txt": ["Ana", "Raj"]}),
        quiz("Which mode adds new lines to the end of a file and keeps the old ones?",
             ["\"a\"", "\"w\"", "\"r\"", "\"e\""],
             "\"a\" means append: add to the end. \"w\" wipes the file first, and \"r\" only reads."),
        predict(["f = open(\"days.txt\", \"a\")", "f.write(\"Tue\\n\")", "f.close()", "f = open(\"days.txt\", \"r\")", "for line in f:", "    print(line.strip())", "f.close()"],
                ["Mon, then Tue", "Tue", "Mon", "Tue, then Mon"],
                "Append keeps Mon and adds Tue after it, so the loop shows both, in that order.",
                vfiles={"days.txt": ["Mon"]}),
        learn("Run it more than once",
              "<p>A real file keeps its changes between runs. The Files panel does too.</p>"
              "<p>Run this program twice with two different names. Every name is kept. Click <strong>Reset files</strong> to start again.</p>",
              code=["name = input(\"Name: \")", "f = open(\"visitors.txt\", \"a\")", "f.write(name + \"\\n\")", "f.close()", "print(\"Welcome,\", name)"],
              after=ul("Each run adds one line to the end.", "Change <code>\"a\"</code> to <code>\"w\"</code> and run it twice: only the last name is kept."),
              cheat=[cheat("f.write(name + \"\\n\")", "Add the text and a new line.")],
              vfiles={"visitors.txt": ["Ana", "Raj"]}),
        learn("\"w\" or \"a\"?",
              "<p>Choose the mode by asking: do I want to keep what is already in the file?</p>"
              "<table class=\"lesson-table\"><thead><tr><th scope=\"col\">Job</th><th scope=\"col\">Mode</th></tr></thead><tbody>"
              "<tr><td>Save a new high score table</td><td><code>\"w\"</code></td></tr><tr><td>Add a line to a log or diary</td><td><code>\"a\"</code></td></tr>"
              "<tr><td>Load saved data</td><td><code>\"r\"</code></td></tr></tbody></table>",
              code=["f = open(\"diary.txt\", \"a\")", "f.write(\"Tue: sun\\n\")", "f.close()"],
              after=ul("The diary keeps Monday and adds Tuesday."),
              cheat=[cheat("\"w\" new  \"a\" add  \"r\" read", "Choose the mode for the job.")],
              remember=["<code>\"a\"</code> adds to the end and keeps the old lines.", "<code>\"w\"</code> starts the file again.",
                        "Each run of an append program adds more lines."],
              vfiles={"diary.txt": ["Mon: rain"]}),
        tf("opening a file that does not exist with \"a\" makes a new, empty file.", True,
           "Both \"a\" and \"w\" make the file if it is missing. Only \"r\" needs the file to exist already."),
        fill("Complete the program so it adds a message to the end of log.txt.",
             ["msg = \"Door opened\"", "f = open(\"log.txt\", [[\"a\"]])", "f.write(msg + [[\"\\n\"]])", "f.[[close]]()"],
             ["\"w\"", "\"r\"", "read"],
             "\"a\" adds to the end. \"\\n\" ends the line. close() closes the file."),
        task("Spot the bug: the diary that forgets",
             "<p>This diary should keep every day. After you add Tuesday, <code>diary.txt</code> should hold Monday and Tuesday. But Monday is lost. Find the bug and fix it.</p>"
             "<p>Submit types <code>Tue: sun</code>.</p>",
             ["entry = input(\"Today: \")", "f = open(\"diary.txt\", \"w\")", "f.write(entry + \"\\n\")", "f.close()"],
             "Which mode keeps the old lines?",
             ["entry = input(\"Today: \")", "f = open(\"diary.txt\", \"a\")", "f.write(entry + \"\\n\")", "f.close()"],
             inputs=["Tue: sun"],
             checks=[fhas("diary.txt", "Mon: rain", "diary.txt still holds Mon: rain"), fhas("diary.txt", "Tue: sun", "diary.txt holds Tue: sun")],
             vfiles={"diary.txt": ["Mon: rain"]}),
        task("Your turn: save a new score",
             "<p><code>scores.txt</code> holds a name and a score on each line. Write a program that:</p>"
             + ul("asks <code>Name: </code> and <code>Score: </code>", "adds a new line to the end of <code>scores.txt</code>, such as <code>Zoe 42</code>",
                  "shows <code>Saved</code>")
             + "<p>Submit types <code>Zoe</code> and <code>42</code>.</p>",
             ["# Ask, then add a line", ""],
             "Open with \"a\". Join the parts: name + \" \" + score + \"\\n\". The score from input() is already text.",
             ["name = input(\"Name: \")", "score = input(\"Score: \")", "f = open(\"scores.txt\", \"a\")", "rec = name + \" \" + score", "f.write(rec + \"\\n\")", "f.close()",
              "print(\"Saved\")"],
             inputs=["Zoe", "42"],
             checks=[fhas("scores.txt", "Ana 30", "scores.txt still holds Ana 30"), fhas("scores.txt", "Zoe 42"), has("Saved")],
             vfiles={"scores.txt": ["Ana 30", "Raj 25"]}),
    ]}

# ---------------------------------------------------------------- Lesson 5
READ_TEMPS = ["temps = []", "f = open(\"temps.txt\", \"r\")", "for line in f:", "    t = int(line.strip())", "    temps.append(t)", "f.close()"]
L5 = {
    "id": "files-and-arrays",
    "title": "Files and Arrays",
    "summary": "Read a file into a list, use the standard methods on it, and write a list back to a file.",
    "steps": [
        learn("Read a file into a list",
              "<p>A file of numbers is most useful in a list. Then you can total it, find the highest, or sort it.</p>"
              "<p>Read each line, strip it, turn it into a number and append it to the list.</p>",
              code=READ_TEMPS + ["print(temps)"],
              pseudo=["OPENFILE \"temps.txt\" FOR READ", f"FOR I {AR} 1 TO 5", "  READFILE \"temps.txt\", T[I]", "NEXT I", "CLOSEFILE \"temps.txt\""],
              after=ul("The program shows <code>[18, 21, 19, 24, 16]</code>.", "<code>int()</code> turns each line into a number, so the list holds numbers, not text."),
              cheat=[cheat("temps.append(t)", "Add each value from the file to a list.")],
              image=img("file-to-list", "temps.txt holds 18, 21, 19 and 24 on separate lines. The code temps = [], then for line in f, t = int(line.strip()) and temps.append(t), builds the list 18, 21, 19, 24 with indexes 0 to 3. Now the standard methods such as total, max, min and average can be used on the list", 440),
              vfiles=TEMPS),
        predict(READ_TEMPS + ["print(len(temps), max(temps))"],
                ["5 24", "5 16", "4 24", "24 5"],
                "The file has 5 lines, so the list has 5 numbers. The highest is 24.",
                vfiles=TEMPS),
        learn("Use the standard methods",
              "<p>Once the data is in a list, everything from Section 5 works: totals, counts, the highest and the average.</p>",
              code=READ_TEMPS + ["total = 0", "for t in temps:", "    total = total + t", "avg = total / len(temps)", "print(\"Average:\", avg)"],
              after=ul("The program shows <code>Average: 19.6</code>.", "Reading the file is one job. Working out the average is another. Keep them as separate parts."),
              cheat=[cheat("avg = total / len(temps)", "Average of the values read from the file.")],
              vfiles=TEMPS),
        quiz("Each line read from a file is text such as \"21\\n\". What must happen before it is added to a list of numbers?",
             ["Strip it, then turn it into a number with int()", "Nothing: Python does it for you", "Turn it into a number with str()", "Add \"\\n\" to the end"],
             "The line is text and ends with \\n. strip() removes the \\n, and int() turns \"21\" into the number 21."),
        learn("Write a list to a file",
              "<p>To save a list, loop through it and write each element on its own line.</p>",
              code=["names = [\"Ana\", \"Raj\", \"Lee\"]", "f = open(\"class.txt\", \"w\")", "for n in names:", "    f.write(n + \"\\n\")", "f.close()", "print(\"Saved\", len(names))"],
              pseudo=["OPENFILE \"class.txt\" FOR WRITE", f"FOR I {AR} 1 TO 3", "  WRITEFILE \"class.txt\", N[I]", "NEXT I", "CLOSEFILE \"class.txt\""],
              after=ul("<code>class.txt</code> holds Ana, Raj and Lee, one on each line.", "Read the file back into a list later and you get the same three names."),
              cheat=[cheat("for n in names:", "Loop through the list to write each element.")],
              image=img("list-to-file", "The list names holds Ana, Raj and Lee. The loop for n in names: f.write(n + \"\\n\") writes them to class.txt, one element per line. The \\n starts the next line", 430),
              remember=["Read the lines into a list, work on the list, then write it back.", "Strip and convert each line as you read it.",
                        "Write each element with <code>\"\\n\"</code>."]),
        tf("a program can read a file into a list, change the list, and then write the list back to the file.", True,
           "That is how most programs update a file: load, change, save."),
        fill("Complete the program so marks holds the numbers from marks.txt.",
             ["marks = []", "f = open(\"marks.txt\", \"r\")", "for line in f:", "    m = int(line.[[strip]]())", "    marks.[[append]](m)", "f.close()"],
             ["split", "write", "close"],
             "strip() removes the \\n so int() works. append() adds each mark to the end of the list."),
        task("Spot the bug: the wrong highest",
             "<p>This program should show <code>Highest: 30</code>. It shows <code>Highest: 9</code>. Find the bug and fix it.</p>",
             ["nums = []", "f = open(\"nums.txt\", \"r\")", "for line in f:", "    nums.append(line.strip())", "f.close()", "print(\"Highest:\", max(nums))"],
             "The list holds text such as \"9\" and \"30\". Text is compared letter by letter, so \"9\" comes after \"3\". What turns text into a number?",
             ["nums = []", "f = open(\"nums.txt\", \"r\")", "for line in f:", "    n = int(line.strip())", "    nums.append(n)", "f.close()", "print(\"Highest:\", max(nums))"],
             checks=[has("Highest: 30")], vfiles={"nums.txt": ["9", "12", "30", "7"]}),
        task("Your turn: the weather report",
             "<p><code>temps.txt</code> holds one temperature on each line. Write a program that reads them into a list, then shows:</p>"
             + ul("<code>Average: </code> and the average", "<code>Highest: </code> and the highest temperature"),
             ["temps = []", ""],
             "Read the file into the list first, as in the example. Then work out the total, the average and the highest.",
             READ_TEMPS + ["total = 0", "high = temps[0]", "for t in temps:", "    total = total + t", "    if t > high:", "        high = t",
                           "avg = total / len(temps)", "print(\"Average:\", avg)", "print(\"Highest:\", high)"],
             checks=[has("Average: 19.6"), has("Highest: 24"), code_has(r"open\(", "Reads the file", "Read the temperatures from temps.txt.")],
             vfiles=TEMPS),
    ]}

# ---------------------------------------------------------------- Lesson 6
L6 = {
    "id": "safer-file-code",
    "title": "Safer File Code",
    "summary": "Use with to close files for you, and try with except FileNotFoundError when a file might be missing.",
    "steps": [
        learn("with closes the file for you",
              f"<p>It is easy to forget <code>close()</code>. Python has a safer way.</p>{T}"
              "<p>The indented lines can use the file. When they end, the file is closed.</p><p>Keeping the file name in a constant, <code>ZOO</code>, keeps the line short.</p>",
              code=["ZOO = \"zoo.txt\"", "with open(ZOO, \"r\") as f:", "    for line in f:", "        print(line.strip())", "print(\"File closed\")"],
              after=ul("The program shows lion, zebra and panda, then <code>File closed</code>.", "There is no <code>f.close()</code>: the end of the block closes the file."),
              cheat=[cheat("with open(name, \"r\") as f:", "Open a file; it closes when the block ends.")],
              image=img("file-with", "The code with open(\"zoo.txt\", \"r\") as f: is followed by indented lines that loop over the file and print each line, then an unindented print(\"Done\"). In the indented lines the file is open. After the block the file is closed, so no close() is needed", 430),
              terms=[term("with", "Opens a file for the indented lines under it, then closes it for you.", eg="with open(ZOO, \"r\") as f:", mark="with")],
              vfiles=ZOO),
        quiz("When does a with block close its file?",
             ["When the indented lines under it end", "Never: you still need close()", "As soon as the file is opened", "When the computer is turned off"],
             "Everything indented under with can use the file. The first line that is not indented comes after the file has been closed."),
        learn("When the file is missing",
              f"<p>Opening a missing file with <code>\"r\"</code> stops the program with an error.</p>{T}"
              "<p>You met <code>try</code> and <code>except</code> in Section 3. They can catch this error too, so the program carries on.</p>",
              code=["try:", "    f = open(\"save.txt\", \"r\")", "    print(f.read())", "    f.close()", "except FileNotFoundError:", "    print(\"No saved game yet\")"],
              after=ul("There is no <code>save.txt</code>, so the program shows <code>No saved game yet</code>.", "Without try and except, it would stop with an error."),
              cheat=[cheat("except FileNotFoundError:", "Runs if the file to read does not exist.")],
              image=img("file-not-found", "try: opens save.txt for reading and prints it; except FileNotFoundError: prints No saved game. If save.txt exists, the try part runs and the file is shown. If save.txt is missing, the except part runs and shows No saved game instead of crashing", 440),
              terms=[term("FileNotFoundError", "The error when a program opens a file to read it, but the file does not exist.", eg="except FileNotFoundError:", mark="FileNotFoundError")]),
        predict(["ZOO = \"zoo.txt\"", "with open(ZOO, \"r\") as f:", "    lines = f.readlines()", "print(len(lines))"],
                ["3", "1", "0", "an error"],
                "readlines() gives a list of every line. zoo.txt has 3 lines. len(lines) works after the block, because the list was made while the file was open.",
                vfiles=ZOO),
        learn("Save, then load",
              "<p>A game saves the player's level, then loads it again. Putting the file name in a constant keeps the lines short and the name the same every time.</p>",
              code=["FILE = \"save.txt\"", "level = 4", "with open(FILE, \"w\") as f:", "    f.write(str(level) + \"\\n\")", "with open(FILE, \"r\") as f:",
                    "    saved = int(f.readline())", "print(\"Level\", saved)"],
              after=ul("The program shows <code>Level 4</code>.", "The first block saves, the second loads. Each closes its file by itself."),
              cheat=[cheat("FILE = \"save.txt\"", "Keep the file name in a constant.")],
              remember=["<code>with open(...) as f:</code> closes the file for you.", "Use the file only in the indented lines.",
                        "Catch FileNotFoundError when a file might be missing."]),
        tf("with open(ZOO, \"r\") as f: closes the file for you.", True, "When the indented block ends, the file is closed, even if you forget."),
        fill("Complete the program so it shows every animal in zoo.txt.",
             ["ZOO = \"zoo.txt\"", "[[with]] open(ZOO, \"r\") [[as]] f:", "    for line in [[f]]:", "        print(line.strip())"],
             ["try", "close", "zoo"],
             "with ... as f: opens the file and names it f. The loop reads f line by line."),
        task("Spot the bug: the closed file",
             "<p>This program should show <code>lion zebra</code>. It stops with an error about a closed file. Find the bug and fix it.</p>",
             ["ZOO = \"zoo.txt\"", "with open(ZOO, \"r\") as f:", "    a = f.readline()", "b = f.readline()", "print(a.strip(), b.strip())"],
             "Which lines are inside the with block? The file is closed after the block.",
             ["ZOO = \"zoo.txt\"", "with open(ZOO, \"r\") as f:", "    a = f.readline()", "    b = f.readline()", "print(a.strip(), b.strip())"],
             checks=[has("lion zebra")], vfiles=ZOO),
        task("Your turn: load the best score",
             "<p>A game keeps its best score in <code>best.txt</code>. Write a program that:</p>"
             + ul("reads the best score from <code>best.txt</code> and shows <code>Best: </code> and the score",
                  "shows <code>Best: 0</code> if the file does not exist")
             + "<p>Submit runs it twice: once with <code>best.txt</code>, and once with no files at all.</p>",
             ["# Load the best score safely", ""],
             "Put the open and read inside try:. In except FileNotFoundError:, set best to 0. Show best after both.",
             ["FILE = \"best.txt\"", "try:", "    with open(FILE, \"r\") as f:", "        txt = f.readline()", "        best = int(txt)", "except FileNotFoundError:", "    best = 0", "print(\"Best:\", best)"],
             checks=[code_has(r"except\s+FileNotFoundError", "Catches FileNotFoundError", "Use except FileNotFoundError: for the missing file.")],
             tests=[{"name": "best.txt holds 42", "kind": "normal", "inputs": [], "checks": [has("Best: 42")]},
                    {"name": "No best.txt yet", "kind": "abnormal", "inputs": [], "vfiles": {}, "checks": [has("Best: 0"), lacks("Best: 42")]}],
             vfiles={"best.txt": ["42"]}),
    ]}

# ---------------------------------------------------------------- Lesson 7
HISC = {"hiscores.txt": ["Mia,90", "Oli,75", "Ava,60", "Sam,55", "Zed,40"]}
LOAD = ["names = []", "pts = []", "f = open(\"hiscores.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    names.append(p[0])",
        "    pts.append(int(p[1]))", "f.close()"]
ADD = ["nm = input(\"Name: \")", "sc = int(input(\"Score: \"))", "names.append(nm)", "pts.append(sc)"]
SORT = ["n = len(pts) - 1", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n):", "        j = i + 1",
        "        if pts[i] < pts[j]:", "            t = pts[i]", "            pts[i] = pts[j]", "            pts[j] = t", "            t = names[i]",
        "            names[i] = names[j]", "            names[j] = t", "            swapped = True"]
SAVE = ["f = open(\"hiscores.txt\", \"w\")", "for i in range(5):", "    rec = names[i] + \",\"", "    rec = rec + str(pts[i])", "    f.write(rec + \"\\n\")",
        "    who = names[i]", "    print(i + 1, who, pts[i])", "f.close()"]
SAVE_BUG = ["f = open(\"hiscores.txt\", \"w\")", "for i in range(5):", "    rec = names[i] + \",\"", "    rec = rec + str(pts[i])", "    f.write(rec)",
            "    who = names[i]", "    print(i + 1, who, pts[i])", "f.close()"]
L7 = {
    "id": "files-quiz-and-project",
    "title": "Section 8 Quiz and Project",
    "summary": "Check what you know about files. Then build the high score file: load it, add a score, sort it and save the top 5.",
    "steps": [
        learn("Section 8 check",
              "<p>Time to check what you have learned in Section 8.</p><ol><li>Learn how a line can hold a whole record.</li><li>Answer some quiz questions.</li>"
              "<li>Complete a program with gaps.</li><li>See how the high score file fits together.</li><li>Find a bug.</li>"
              "<li>Build the section project: the high score file.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>",
              cheat=[cheat("open  read  write  close", "The four file skills from Section 8.")]),
        learn("Records in a file",
              f"<p>A high score file needs a name and a score on each line. One line can hold a whole <strong>record</strong>.</p>{T}"
              "<p>The fields are split by a comma. <code>split(\",\")</code> from Section 2 separates them again.</p>",
              code=["f = open(\"scores.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    print(p[0], \"scored\", p[1])", "f.close()"],
              after=ul("The program shows <code>Ana scored 30</code> and <code>Raj scored 25</code>.", "<code>p[0]</code> is the name and <code>p[1]</code> is the score, as text.",
                       "Use <code>int(p[1])</code> to work with the score as a number."),
              cheat=[cheat("p = rec.split(\",\")", "Split a record into its fields.")],
              image=img("file-record-split", "scores.txt holds the records Ana,30 and Raj,25, one per line. split(\",\") turns the line Ana,30 into the fields \"Ana\" (p[0]) and \"30\" (p[1]). score = int(p[1]) makes the score a number. Each line holds the fields of one record, split by a comma", 430),
              terms=[term("Record", "All the data about one thing, such as a name and a score, kept together on one line.", eg="Ana,30", mark=",")],
              vfiles={"scores.txt": ["Ana,30", "Raj,25"]}),
        quiz("A file opened with \"w\" already holds 10 lines. The program writes 2 lines. How many lines does the file hold now?",
             ["2", "12", "10", "8"],
             "\"w\" wipes the file first, so only the 2 new lines are left. With \"a\" it would hold 12."),
        quiz("A line read from a file is \"Raj,25\\n\". Which code gives the number 25?",
             ["int(line.strip().split(\",\")[1])", "int(line)", "line.split(\",\")[0]", "str(line[4:])"],
             "strip() removes the \\n, split(\",\") makes [\"Raj\", \"25\"], [1] picks \"25\", and int() makes it a number."),
        tf("f.write(score) works when score holds the number 25.", False, "write() only takes strings. Use f.write(str(score) + \"\\n\")."),
        predict(["f = open(\"scores.txt\", \"r\")", "best = 0", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    if int(p[1]) > best:", "        best = int(p[1])",
                 "f.close()", "print(best)"],
                ["30", "25", "55", "Ana"],
                "The loop finds the highest score in the file. 30 is more than 25, so best ends as 30.",
                vfiles={"scores.txt": ["Ana,30", "Raj,25"]}),
        fill("Complete the program so it saves a record such as Kai,80 on its own line.",
             ["name = \"Kai\"", "score = 80", "f = open(\"hiscores.txt\", [[\"a\"]])", "rec = name + [[\",\"]] + [[str]](score)", "f.write(rec + \"\\n\")", "f.close()"],
             ["\"r\"", "int", "\" \""],
             "\"a\" adds to the end. A comma separates the fields, and str() turns the score into text."),
        learn("How the high score file fits together",
              "<p>The project keeps the top 5 scores in <code>hiscores.txt</code>. Each line is a record: <code>name,score</code>.</p>"
              "<p>The program has four parts. Load the file into two parallel lists. Add the new score. Sort, most points first. Then save the top 5 with <code>\"w\"</code>.</p>",
              code=["rec = \"Kai,80\"", "p = rec.split(\",\")", "names = [p[0]]", "scores = [int(p[1])]", "print(names, scores)"],
              after=ul("The program shows <code>['Kai'] [80]</code>.", "Loading the whole file is the same, with a loop and <code>append</code>."),
              cheat=[cheat("load  add  sort  save", "The four parts of the high score program.")],
              image=img("highscore-plan", "A structure diagram for the high score file. It splits into four parts: load (the file into two lists), add (the new score), sort (most points first) and save (the top 5, with \"w\"). Each line of the file is a record: name,score. Read, change the lists, then write it all back", 450),
              remember=["One line is one record. Use <code>split(\",\")</code> to get its fields.", "Load the file into lists, change the lists, then save.",
                        "Plan the parts, then build and test one at a time."]),
        task("Spot the bug: the scores on one line",
             "<p>This program saves the top 5 scores, but <code>hiscores.txt</code> ends up as one long line. Find the bug and fix it.</p>",
             LOAD + SAVE_BUG,
             "Look at the f.write line. What ends each line in a text file?",
             LOAD + SAVE,
             checks=[fhas("hiscores.txt", "Mia,90\nOli,75", "hiscores.txt holds Mia,90 and Oli,75 on separate lines")],
             vfiles=HISC),
        task("Project: the high score file",
             "<p>Build the high score table for a game. <code>hiscores.txt</code> holds the top 5 scores, one record per line, such as <code>Mia,90</code>. Your program must:</p>"
             + ul("load the file into two parallel lists, <code>names</code> and <code>pts</code>", "ask <code>Name: </code> and <code>Score: </code> and add them to the lists",
                  "sort with a bubble sort, most points first, swapping the names too", "save the top 5 back to the file, one record per line",
                  "show each place, such as <code>1 Mia 90</code>")
             + "<p>The tests type a name and a score, then check what you show and what is in the file.</p>",
             ["# Load the high scores", "# Add the new score", "# Sort: most points first", "# Save and show the top 5", ""],
             "Work in order. Load with a loop and split(\",\"). Append the new name and score. Copy the bubble sort from Section 6 with <. Save with \"w\" and a for loop over range(5).",
             LOAD + ADD + SORT + SAVE, project=True,
             image=img("highscore-plan", "A structure diagram for the high score file. It splits into four parts: load (the file into two lists), add (the new score), sort (most points first) and save (the top 5, with \"w\"). Each line of the file is a record: name,score. Read, change the lists, then write it all back", 450),
             checks=[code_lacks(r"\bsort", "Does not use sort()", "Write the bubble sort yourself, without sort() or sorted()."),
                     code_has(r"split\(", "Splits each record", "Use split(\",\") to get the name and the score from each line.")],
             tests=[{"name": "A score in the middle", "kind": "normal", "inputs": ["Kai", "80"],
                     "checks": [has("1 Mia 90"), has("2 Kai 80"), has("5 Sam 55"), lacks("Zed"), fhas("hiscores.txt", "Kai,80"), fhas("hiscores.txt", "Sam,55")]},
                    {"name": "A new top score", "kind": "extreme", "inputs": ["Ivy", "100"],
                     "checks": [has("1 Ivy 100"), has("2 Mia 90"), fhas("hiscores.txt", "Ivy,100")]},
                    {"name": "A score too low for the table", "kind": "boundary", "inputs": ["Leo", "30"],
                     "checks": [has("5 Zed 40"), lacks("Leo"), fhas("hiscores.txt", "Zed,40")]}],
             vfiles=HISC),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}


def all_lines(step):
    for k in ("code", "pseudo", "starter", "solution"):
        yield from step.get(k, [])


if __name__ == "__main__":
    long = [(l["id"], line) for l in SECTION["lessons"] for st in l["steps"] for line in all_lines(st) if len(line.replace("[[", "").replace("]]", "")) > MAX]
    for lid, line in long:
        print(f"Too long ({len(line)}) in {lid}: {line}")
    terms_ok = [(l["id"], st["title"]) for l in SECTION["lessons"] for st in l["steps"] if st["type"] == "learn" and
                (st.get("html", "") + st.get("after", "")).count(T) != len(st.get("terms", []))]
    for lid, title in terms_ok:
        print(f"Key word markers do not match the cards in {lid}: {title}")
    if long or terms_ok:
        sys.exit("section-8.json not written")
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    k = sum(len(st.get("terms", [])) for l in SECTION["lessons"] for st in l["steps"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps,", k, "key word cards")
