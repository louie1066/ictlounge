"""Draws the Section 8 (File Handling) SVG diagrams for Python Course 2 into images/python-course-2/.

Run:  python3 scripts/make_python2_diagrams_s8.py
Uses the shared helpers and look of scripts/make_python2_diagrams.py (kept in its own file so other sections can be added
to that script at the same time). Every diagram gets a <title>; the lesson JSON carries the longer alt text.
"""
from make_python2_diagrams import (AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, arrow, box, chip, code_panel, cross,
                                   lines2, save, text, tick)

G, R, A = "#15803d", "#b91c1c", "#b45309"


def doc(x, y, w, h, name, rows, size=20, col=WHITE, mark=None):
    """A text file drawn as a page with a folded corner: the file name on top, then one row per line (mono)."""
    f = 22
    out = [f'<path d="M{x} {y}H{x + w - f}L{x + w} {y + f}V{y + h}H{x}Z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
           f'<path d="M{x + w - f} {y}V{y + f}H{x + w}" fill="none" stroke="{col[1]}" stroke-width="3"/>',
           text(x + 12, y + 28, name, 19, anchor="start", bold=True, fill=LINE)]
    for k, r in enumerate(rows):
        ty = y + 62 + k * (size + 12)
        if mark and k in mark:
            out.append(f'<rect x="{x + 6}" y="{ty - size}" width="{w - 12}" height="{size + 10}" rx="4" fill="{mark[k]}" fill-opacity="0.35"/>')
        out.append(text(x + 14, ty, r, size, anchor="start", mono=True))
    return out


def file_diagrams():
    # 1 Variables are lost, files are kept
    b = [text(320, 38, "When the program ends\u2026", 28, bold=True)]
    b += [box(30, 66, 270, 230, BLUE), text(165, 102, "Variables (memory)", 22, bold=True)]
    b += [text(165, 150, "best = 42", 22, mono=True), text(165, 186, "name = \"Ana\"", 22, mono=True)]
    b += [cross(165, 236, 18), text(165, 280, "gone", 22, bold=True, fill=R)]
    b += doc(340, 66, 270, 230, "best.txt (storage)", ["42", "Ana"], 22, GREEN)
    b += [tick(475, 236, 18), text(475, 280, "still there", 22, bold=True, fill=G)]
    b += [box(20, 326, 600, 100, GREY), text(320, 366, "A file keeps data after the program ends,", 22, bold=True),
          text(320, 400, "so it can be loaded the next time", 22, bold=True)]
    save("file-keeps-data.svg", "When a program ends, its variables in memory, such as best = 42 and name = Ana, are gone. A file called best.txt in storage still holds 42 and Ana. A file keeps data after the program ends, so it can be loaded the next time", b, h=450)

    # 2 Open, use, close
    b = [text(320, 38, "Every file job has three steps", 27, bold=True)]
    steps = [("1 Open", "f = open(name, \"r\")", BLUE), ("2 Use", "text = f.read()", GREEN), ("3 Close", "f.close()", AMBER)]
    for k, (title, code, col) in enumerate(steps):
        y = 66 + k * 116
        b += [box(40, y, 560, 92, col), text(70, y + 38, title, 24, anchor="start", bold=True), text(70, y + 74, code, 22, anchor="start", mono=True)]
        if k < 2:
            b.append(arrow(f"M320 {y + 94}V{y + 114}"))
    b += [text(320, 436, "Closing tells Python you have finished with the file", 21, fill=LINE)]
    save("file-open-close.svg", "Every file job has three steps. 1 Open: f = open(name, \"r\"). 2 Use: text = f.read(). 3 Close: f.close(). Closing tells Python you have finished with the file", b, h=460)

    # 3 Each line ends with a hidden new line
    b = [text(320, 38, "Each line ends with a hidden \\n", 27, bold=True)]
    b += doc(40, 64, 250, 190, "names.txt", ["Ana", "Raj", "Lee"], 24)
    rows = ["Ana", "Raj", "Lee"]
    for k, r in enumerate(rows):
        y = 104 + k * 50
        b += chip(340, y, 110, 40, r, WHITE, size=22, mono=True)
        b += chip(456, y, 70, 40, "\\n", AMBER, size=22, mono=True)
    b += [text(490, 280, "new line", 20, bold=True, fill=A)]
    b += [box(20, 306, 600, 120, GREY), text(320, 346, "f.readline() gives \"Ana\\n\"", 22, mono=True, bold=True),
          text(320, 388, "print shows it with an extra blank line", 21, fill=LINE)]
    save("file-newline.svg", "A file called names.txt holds the lines Ana, Raj and Lee. Each line really ends with a hidden new line character, written \\n, so the first line is Ana\\n. f.readline() gives Ana\\n, and print shows it with an extra blank line", b, h=450)

    # 4 readline moves down one line each time
    b = [text(320, 38, "readline() reads the next line", 27, bold=True)]
    b += doc(30, 64, 220, 200, "names.txt", ["Ana", "Raj", "Lee"], 24, mark={1: "#fcd34d"})
    calls = [("1st call", "\"Ana\\n\""), ("2nd call", "\"Raj\\n\""), ("3rd call", "\"Lee\\n\""), ("4th call", "\"\" (end)")]
    for k, (c, v) in enumerate(calls):
        y = 70 + k * 62
        b += [text(290, y + 30, c, 21, anchor="start", bold=True, fill=LINE), box(400, y, 210, 46, RED if k == 3 else GREEN, rx=8),
              text(505, y + 31, v, 21, mono=True, bold=True)]
    b += [box(20, 340, 600, 90, GREY), text(320, 376, "An empty string \"\" means", 22, bold=True), text(320, 410, "there are no more lines", 22, bold=True)]
    save("file-readline.svg", "readline() reads the next line of names.txt each time it is called: the 1st call gives Ana\\n, the 2nd gives Raj\\n, the 3rd gives Lee\\n, and the 4th gives an empty string. An empty string means there are no more lines", b, h=450)

    # 5 strip removes the new line
    b = [text(320, 38, "strip() removes the hidden \\n", 27, bold=True)]
    b += chip(70, 80, 120, 56, "Raj", WHITE, size=26, mono=True) + chip(190, 80, 76, 56, "\\n", AMBER, size=24, mono=True)
    b += [arrow("M280 108H360"), text(320, 160, "line.strip()", 21, mono=True, bold=True)]
    b += chip(380, 80, 150, 56, "Raj", GREEN, size=26, mono=True)
    b += [box(20, 196, 600, 100, RED), text(320, 236, "\"Raj\\n\" == \"Raj\" is False", 23, mono=True, bold=True), text(320, 274, "without strip(), a match is missed", 20)]
    b += [box(20, 316, 600, 100, GREEN), text(320, 356, "int(\"25\\n\".strip()) is 25", 23, mono=True, bold=True), text(320, 394, "strip first, then compare or convert", 20)]
    save("file-strip.svg", "The line Raj followed by a hidden new line goes through line.strip() and comes out as just Raj. Raj with \\n == Raj is False, so without strip() a match is missed. int of 25\\n after strip() is 25. Strip first, then compare or convert", b, h=440)

    # 6 The three modes
    b = [text(320, 38, "Choose the mode when you open", 27, bold=True)]
    modes = [("\"r\"", "Read", "the file must exist", BLUE), ("\"w\"", "Write", "wipes the file first", RED), ("\"a\"", "Append", "adds to the end", GREEN)]
    for k, (m, name, what, col) in enumerate(modes):
        x = 20 + k * 206
        b += [box(x, 70, 190, 230, col), text(x + 95, 130, m, 40, mono=True, bold=True), text(x + 95, 190, name, 26, bold=True)]
        b += lines2(x + 95, 240, *what.split(" ", 1) if k else ("the file", "must exist"), size=19)
    b += [box(20, 326, 600, 100, GREY), text(320, 366, "Pseudocode: OPENFILE \u2026 FOR READ", 21, mono=True, bold=True),
          text(320, 404, "or FOR WRITE (\"a\" is a Python extra)", 21, mono=True)]
    save("file-modes.svg", "Choose the mode when you open a file. \"r\" reads, and the file must exist. \"w\" writes, and wipes the file first. \"a\" appends, adding to the end. In pseudocode, OPENFILE uses FOR READ or FOR WRITE; \"a\" is a Python extra", b, h=450)

    # 7 w wipes the file
    b = [text(320, 38, "\"w\" starts the file again", 27, bold=True)]
    b += doc(20, 66, 180, 180, "Before", ["Shop", "Swim", "Read"], 22)
    b += [arrow("M206 150H236"), text(318, 128, "open(\u2026, \"w\")", 18, mono=True, bold=True)]
    b += doc(244, 66, 150, 180, "Opened", [], 22, RED)
    b += [text(319, 170, "empty", 22, bold=True, fill=R), arrow("M400 150H430")]
    b += doc(438, 66, 180, 180, "After", ["Swim"], 22, GREEN)
    b += [text(528, 270, "f.write(\"Swim\\n\")", 18, mono=True, bold=True)]
    b += [box(20, 300, 600, 110, AMBER), text(320, 342, "Opening with \"w\" deletes what was there.", 22, bold=True),
          text(320, 380, "Use \"a\" to keep the old lines.", 22, bold=True)]
    save("file-write-wipes.svg", "Before: a file holds Shop, Swim and Read. Opening it with \"w\" makes it empty. After f.write(\"Swim\\n\") it holds only Swim. Opening with \"w\" deletes what was there; use \"a\" to keep the old lines", b, h=430)

    # 8 write needs a string and a new line
    b = [text(320, 38, "write() needs text and a \\n", 27, bold=True)]
    b += chip(40, 70, 120, 56, "25", BLUE, size=26, mono=True) + [text(100, 150, "a number", 19, fill=LINE)]
    b += [arrow("M166 98H206"), text(250, 150, "str()", 20, mono=True, bold=True)]
    b += chip(212, 70, 120, 56, "\"25\"", GREEN, size=26, mono=True) + [text(338, 106, "+", 30, bold=True)]
    b += chip(360, 70, 90, 56, "\"\\n\"", AMBER, size=24, mono=True) + [arrow("M456 98H490")]
    b += chip(496, 70, 120, 56, "25\u21b5", GREEN, size=26, mono=True) + [text(556, 150, "one line", 19, fill=LINE)]
    b += code_panel(20, 186, 600, 56, ["f.write(str(score) + \"\\n\")"], size=24)
    b += [box(20, 266, 290, 150, RED), text(165, 304, "f.write(25)", 22, mono=True, bold=True), text(165, 344, "TypeError:", 20, bold=True, fill=R), text(165, 374, "write needs a string", 19)]
    b += [box(330, 266, 290, 150, RED), text(475, 304, "no \"\\n\"", 22, mono=True, bold=True), text(475, 344, "lines run together:", 20, bold=True, fill=R), text(475, 374, "251830", 22, mono=True)]
    save("file-write-line.svg", "To write the number 25 as one line, str() turns it into the text \"25\", and + \"\\n\" adds the new line: f.write(str(score) + \"\\n\"). f.write(25) gives a TypeError because write needs a string. Without \"\\n\" the lines run together, such as 251830", b, h=440)

    # 9 a adds to the end
    b = [text(320, 38, "\"a\" adds to the end", 28, bold=True)]
    b += doc(30, 66, 230, 200, "visitors.txt", ["Ana", "Raj"], 24)
    b += [arrow("M268 166H360"), text(314, 150, "\"a\"", 22, mono=True, bold=True)]
    b += doc(370, 66, 240, 200, "visitors.txt", ["Ana", "Raj", "Lee"], 24, mark={2: "#86efac"})
    b += code_panel(20, 290, 600, 56, ["f.write(\"Lee\\n\")"], size=24)
    b += [text(320, 392, "The old lines stay. The new line goes last.", 22, bold=True, fill=G)]
    save("file-append.svg", "visitors.txt holds Ana and Raj. After opening it with \"a\" and running f.write(\"Lee\\n\"), it holds Ana, Raj and Lee. The old lines stay and the new line goes last", b, h=420)

    # 10 file to list
    b = [text(320, 38, "Read a file into a list", 28, bold=True)]
    b += doc(20, 64, 180, 220, "temps.txt", ["18", "21", "19", "24"], 22)
    b += code_panel(220, 64, 400, 150, ["temps = []", "for line in f:", "    t = int(line.strip())", "    temps.append(t)"], size=19)
    b += [arrow("M420 216V250")]
    for k, v in enumerate([18, 21, 19, 24]):
        b += chip(240 + k * 92, 256, 86, 50, str(v), GREEN, size=24)
        b += [text(283 + k * 92, 330, str(k), 19, bold=True, fill=G)]
    b += [box(20, 356, 600, 70, GREY), text(320, 400, "Now use total, max, min and average on the list", 21, bold=True)]
    save("file-to-list.svg", "temps.txt holds 18, 21, 19 and 24 on separate lines. The code temps = [], then for line in f, t = int(line.strip()) and temps.append(t), builds the list 18, 21, 19, 24 with indexes 0 to 3. Now the standard methods such as total, max, min and average can be used on the list", b, h=440)

    # 11 list to file
    b = [text(320, 38, "Write a list to a file", 28, bold=True)]
    for k, v in enumerate(["Ana", "Raj", "Lee"]):
        b += chip(30 + k * 100, 70, 94, 50, v, BLUE, size=22)
    b += code_panel(20, 146, 340, 110, ["for n in names:", "    f.write(n + \"\\n\")"], size=20)
    b += [arrow("M366 200H404")]
    b += doc(410, 70, 210, 200, "class.txt", ["Ana", "Raj", "Lee"], 24)
    b += [box(20, 300, 600, 110, GREY), text(320, 340, "One element becomes one line.", 22, bold=True), text(320, 378, "The \\n starts the next line.", 22, bold=True)]
    save("list-to-file.svg", "The list names holds Ana, Raj and Lee. The loop for n in names: f.write(n + \"\\n\") writes them to class.txt, one element per line. The \\n starts the next line", b, h=430)

    # 12 with closes the file
    b = [text(320, 38, "with closes the file for you", 27, bold=True)]
    b += code_panel(20, 66, 600, 150, ["with open(\"zoo.txt\", \"r\") as f:", "    for line in f:", "        print(line.strip())", "print(\"Done\")"], size=21,
                    bands={0: "#60a5fa", 1: "#60a5fa", 2: "#60a5fa"})
    b += [box(20, 240, 290, 170, GREEN), text(165, 280, "Indented lines:", 21, bold=True), text(165, 316, "the file is open", 21), tick(165, 364, 16)]
    b += [box(330, 240, 290, 170, AMBER), text(475, 280, "After the block:", 21, bold=True), text(475, 316, "the file is closed,", 21), text(475, 348, "no close() needed", 21)]
    save("file-with.svg", "The code with open(\"zoo.txt\", \"r\") as f: is followed by indented lines that loop over the file and print each line, then an unindented print(\"Done\"). In the indented lines the file is open. After the block the file is closed, so no close() is needed", b, h=430)

    # 13 file not found
    b = [text(320, 38, "When the file might be missing", 27, bold=True)]
    b += code_panel(20, 62, 600, 164, ["try:", "    f = open(\"save.txt\", \"r\")", "    print(f.read())", "except FileNotFoundError:", "    print(\"No saved game\")"], size=20)
    b += [box(20, 250, 290, 170, GREEN), text(165, 290, "save.txt exists", 21, bold=True), text(165, 330, "try runs:", 20), text(165, 362, "the file is shown", 20)]
    b += [box(330, 250, 290, 170, AMBER), text(475, 290, "save.txt is missing", 21, bold=True), text(475, 330, "except runs:", 20), text(475, 362, "\u201cNo saved game\u201d", 20)]
    save("file-not-found.svg", "try: opens save.txt for reading and prints it; except FileNotFoundError: prints No saved game. If save.txt exists, the try part runs and the file is shown. If save.txt is missing, the except part runs and shows No saved game instead of crashing", b, h=440)

    # 14 records and split
    b = [text(320, 38, "One line is one record", 28, bold=True)]
    b += doc(20, 62, 210, 170, "scores.txt", ["Ana,30", "Raj,25"], 22, mark={0: "#fcd34d"})
    b += [arrow("M236 116H270"), text(320, 98, "split(\",\")", 19, mono=True, bold=True)]
    b += chip(280, 110, 120, 50, "\"Ana\"", GREEN, size=22, mono=True) + chip(410, 110, 100, 50, "\"30\"", GREEN, size=22, mono=True)
    b += [text(340, 186, "p[0]", 19, mono=True, bold=True, fill=G), text(460, 186, "p[1]", 19, mono=True, bold=True, fill=G)]
    b += [box(250, 210, 370, 70, BLUE), text(435, 254, "score = int(p[1])", 21, mono=True, bold=True)]
    b += [box(20, 306, 600, 110, GREY), text(320, 346, "Each line holds the fields of one record,", 21, bold=True), text(320, 382, "split by a comma", 21, bold=True)]
    save("file-record-split.svg", "scores.txt holds the records Ana,30 and Raj,25, one per line. split(\",\") turns the line Ana,30 into the fields \"Ana\" (p[0]) and \"30\" (p[1]). score = int(p[1]) makes the score a number. Each line holds the fields of one record, split by a comma", b, h=430)

    # 15 high score plan
    b = [text(320, 36, "High score file plan", 28, bold=True), box(200, 56, 240, 56, BLUE), text(320, 92, "High scores", 24, bold=True)]
    parts = [("Load", "file to", "two lists"), ("Add", "the new", "score"), ("Sort", "most points", "first"), ("Save", "top 5", "with \"w\"")]
    for k, (top, c1, c2) in enumerate(parts):
        x = 10 + k * 158
        cx = x + 74
        b.append(arrow(f"M320 114V140H{cx}V164"))
        b += [box(x, 166, 148, 60, PURPLE), text(cx, 204, top, 23, bold=True)]
        b += [arrow(f"M{cx} 228V254"), box(x + 4, 256, 140, 84, WHITE), *lines2(cx, 292, c1, c2, 19)]
    b += [text(320, 388, "Records: name,score on each line", 22, bold=True, fill=LINE)]
    b += [text(320, 428, "Read, change the lists, write it all back", 22, bold=True, fill=G)]
    save("highscore-plan.svg", "A structure diagram for the high score file. It splits into four parts: load (the file into two lists), add (the new score), sort (most points first) and save (the top 5, with \"w\"). Each line of the file is a record: name,score. Read, change the lists, then write it all back", b, h=450)

    # 16 pseudocode beside Python
    b = [text(320, 38, "Pseudocode and Python", 28, bold=True)]
    rows = [("OPENFILE \"a.txt\" FOR READ", "f = open(\"a.txt\", \"r\")"), ("READFILE \"a.txt\", Line", "line = f.readline()"),
            ("OPENFILE \"a.txt\" FOR WRITE", "f = open(\"a.txt\", \"w\")"), ("WRITEFILE \"a.txt\", Line", "f.write(line + \"\\n\")"),
            ("CLOSEFILE \"a.txt\"", "f.close()")]
    b += [box(20, 60, 300, 44, PURPLE, rx=0, sw=2), text(170, 90, "Pseudocode", 21, bold=True), box(320, 60, 300, 44, GREEN, rx=0, sw=2), text(470, 90, "Python", 21, bold=True)]
    for k, (ps, py) in enumerate(rows):
        y = 104 + k * 60
        b += [box(20, y, 300, 60, WHITE, rx=0, sw=2), text(30, y + 37, ps, 16, anchor="start", mono=True, bold=True),
              box(320, y, 300, 60, WHITE, rx=0, sw=2), text(330, y + 37, py, 16, anchor="start", mono=True, bold=True)]
    b += [text(320, 432, "WRITEFILE adds the new line by itself", 20, fill=LINE)]
    save("file-pseudo-python.svg", "A table of pseudocode beside Python. OPENFILE \"a.txt\" FOR READ is f = open(\"a.txt\", \"r\"). READFILE \"a.txt\", Line is line = f.readline(). OPENFILE \"a.txt\" FOR WRITE is f = open(\"a.txt\", \"w\"). WRITEFILE \"a.txt\", Line is f.write(line + \"\\n\"). CLOSEFILE \"a.txt\" is f.close(). WRITEFILE adds the new line by itself", b, h=450)


if __name__ == "__main__":
    file_diagrams()
    print("drew the Section 8 diagrams")
