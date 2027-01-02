"""The words and the code changes of the guide "Five Python Games" (Python Editor). Every step is data: its sentence, and what it changes.
shots.py types the same changes in the real tool, plays the games and takes the pictures; build.py makes the web pages and the PDF. So the code in
the text, the code in the tool and the pictures are always the same. The method is the one of scripts/html_guide/.

end(text, code)            types code at the end              after(text, line, code)   types code under that line (the line must be there once)
swap(text, old, new)       changes old (must be there once)   run(text, ...)            presses Run, does the actions in do=[...] and takes pictures
Actions (shots.py): ("answers", [...]), ("click", x, y), ("keys", [...]), ("wait", ms), ("bot", name, {...}), ("snap", part, what the picture shows)"""

import difflib

TOOL = "../tools/python-editor.html"
COURSE = "../python-course/"

GUIDE = {
    "id": "five-python-games", "title": "Five Python Games", "pdf": "Five_Python_Games.pdf", "level": "Beginner",
    "doc_title": "Five Python Games: a step-by-step coding guide for beginners", "cover": "Type, test and play five games, from a dice duel to a brick breaker",
    "for": "For beginners who know a little Python, or who are ready to move on from blocks", "page_title": "Five Python Games to Code: Free Guide", "category": "coding",
    "menu_blurb": "Beginner: five games to type and play",
    "intro": "Code five games in our free Python Editor: a dice duel, a balloon pop, a treasure maze, a hungry snail and a brick breaker. You type a few lines at a time and test the game after every part.",
    "summary": "Code a dice duel, a balloon pop, a treasure maze, a hungry snail and a brick breaker. Every line is explained, with real screenshots. Read it online or download the PDF.",
    "related": "New to coding? Start with blocks in [Five Seriously Silly Programs](five-silly-programs.html), or learn each idea step by step in our free course, [Python Basic](../python-course/index.html). "
               "Ready to build? Open the [Python Editor](../tools/python-editor.html). Want to make web pages next? Try [Build Your First Website](build-your-first-website.html).",
    "contents_note": "The games get harder, and each one uses ideas from the one before. Work in order if you are new to Python.",
    "terms": "You may print it and share it with your students or family. Please do not sell it or publish it as your own work.",
    "edition": "First edition, January 2027",
}


def end(text, code, note=None):
    return {"text": text, "note": note, "end": code}


def after(text, line, code, note=None):
    return {"text": text, "note": note, "after": (line, code)}


def swap(text, old, new, note=None):
    return {"text": text, "note": note, "swap": (old, new)}


def run(text, do, note=None):
    return {"text": text, "note": note, "run": True, "do": do}


def clear(first=False):
    return {"text": f"Open the [Python Editor]({TOOL}). Click in the code box, press `Ctrl` and `A` together, then press `Delete`." if first else
            "Click in the code box, press `Ctrl` and `A` together, then press `Delete`.",
            "note": "On a Mac, press `Cmd` and `A`. The box is now empty." if first else "Do you want to keep your last game? Press **Download .py** first.", "clear": True}


START = [
    ("p", "**Python** is a popular programming language that is easy to read. In this guide you will type five games yourself, a few lines at a time. You will use our free **Python Editor**. It runs in your web browser, so there is nothing to install."),
    ("p", "It helps if you have tried a little Python before. Never typed code? Do the first lessons of [Python Basic](../python-course/index.html), then come back."),
    ("wide", "tool-parts", "The Python Editor with seven numbered parts: the Run and Stop buttons, the code box, the Output box, the turtle drawing, the file buttons, the text size buttons and the message line."),
    ("labels", ["**Run** and **Stop**: start your program, or end one that is stuck", "**Code box**: type your code here. Each line has a number", "**Output**: what your program prints. You type your answers here too",
                "**Turtle drawing**: games 2 to 5 appear here", "**Download .py** and **Open .py file**: save a game and open it again", "**A−** and **A+**: smaller and larger text", "**Message line**: tells you what the editor is doing"]),
    ("h2", "How to use this guide"),
    ("ul", [f"Open the [editor]({TOOL}) on a laptop or desktop computer. Games 3, 4 and 5 need a keyboard with arrow keys.",
            "Do one numbered step at a time. Type the **highlighted** lines. The other lines are there to show you the right place.",
            "To add a line under another one, click at the end of that line and press `Enter`.",
            "Type the code exactly as you see it. Capital letters, colons, brackets and quotation marks all matter. Line numbers are not part of the code.",
            "The **spaces at the start of a line** matter too. The editor adds four spaces for you after a line that ends with a colon. To add four spaces yourself, press `Tab`. To take four away, hold `Shift` and press `Tab`.",
            "Leave an empty line where the guide shows one. Empty lines do not change what the program does, but they keep the functions apart, so the code is easier to read.",
            "Your pictures will not look exactly like ours, because the games use random numbers."]),
    ("h2", "How the turtle games work"),
    ("ul", ["The drawing is 400 steps wide and 400 steps high. The middle is `x = 0, y = 0`. Right and up are plus numbers. Left and down are minus numbers.",
            "The editor says **Program finished** while your game is still running. That is correct. Python has read all your code, and the game now waits for a click, a key or a timer.",
            "**Click the drawing first** in a game with arrow keys. Until you do, the keys do nothing in the game.",
            "**Tap** the arrow keys. If you hold the up or down key, the whole page may scroll.",
            "Balloon Pop needs the drawing at its **full size**, or your clicks land in the wrong place. In a small window, drag the bar between the code and the output to the left until the drawing stops growing. Do not use **Full screen** for this game."]),
    ("h2", "When your code does not work"),
    ("p", "Most mistakes show a red message with a line number, and a yellow box explains it. But there is one kind of mistake that shows **no message**. If a click, a key or a timer starts a function with a mistake in it, the game just stops."),
    ("tip", "**Find a hidden mistake.** Type the name of the function and its brackets on a new last line, such as `next_balloon()`, and press **Run**. Python now shows the message and the line number. Some functions need numbers in the brackets, such as `click(0, 0)`. Delete the extra line when you have fixed the mistake."),
    ("tip", "**Keep your work.** The editor remembers only the code that is in the box. Before you start the next game, change the file name above the code box, for example to `dice_duel.py`, and press **Download .py**."),
]

SECTIONS = [
    {"slug": "dice-duel", "title": "Dice Duel", "kind": "Words and numbers", "minutes": 25, "colour": "#0b6570", "file": "dice_duel.py",
     "summary": "Race a robot to 20 points. Roll one die to play safe, or two to go faster. But a double takes you back to 0!",
     "description": "Code a dice game in Python, step by step: print, input, random numbers, a while loop and if. Free beginner guide with real screenshots.",
     "finished": "The code of Dice Duel beside its output. The player has won.",
     "learn": ["Show words with `print` and ask questions with `input`", "Roll dice with `random`", "Repeat with `while` and choose with `if` and `else`"],
     "lessons": [("Asking for Input", "asking-for-input"), ("Random numbers", "random-numbers"), ("Repeating with while", "repeating-with-while")],
     "steps": [
         ("h2", "Say hello"),
         clear(True),
         end("Type these two lines.", 'print("DICE DUEL")\nprint("First to 20 points wins.")', "`print` shows words in the **Output** box. The words go inside quotation marks."),
         end("Ask for the player's name.", 'name = input("What is your name? ")', "`input` asks a question and waits. The answer is kept in a **variable** called `name`. A variable is a named place to keep a value."),
         run("Press **Run**. Click the box in the output, type your name and press `Enter`.", [("answers", ["Ana"]), ("snap", "output", "")]),
         ("h2", "Roll one die"),
         swap("Above the first line, type `import random` and leave an empty line under it.", 'print("DICE DUEL")', 'import random\n\nprint("DICE DUEL")', "`random` is a set of tools for choosing things by chance. `import` brings it into your program."),
         end("At the end, make two scores.", "you = 0\nrobot = 0"),
         end("Leave an empty line. Then type the main loop.",
             '\nwhile you < 20 and robot < 20:\n    print()\n    dice = input("Roll 1 or 2 dice? ")\n    first = random.randint(1, 6)\n    print("First die:", first)\n    you = you + first\n    print(name + ":", you, " Robot:", robot)',
             "The lines with four spaces are **inside** the loop. They repeat while both scores are less than 20."),
         run("Press **Run** and play until you reach 20.", [("answers", ["Ana", "1", "1", "1"]), ("snap", "output", "")], "You always roll one die for now, and the robot does not play yet."),
         ("h2", "Add the second die"),
         after("Under the line that rolls `first`, type this line. Keep the four spaces.", "    first = random.randint(1, 6)", "    second = 0", "0 means that there is no second die."),
         after("Under the line that prints the first die, type these three lines.", '    print("First die:", first)', '    if dice == "2":\n        second = random.randint(1, 6)\n        print("Second die:", second)',
               "Use two equals signs to **compare**. Use one to **store**. The lines inside the `if` have eight spaces."),
         swap("Now add the risky rule. Replace the line `you = you + first` with these five lines.", "    you = you + first\n",
              '    if first == second:\n        print("A double! You go back to 0.")\n        you = 0\n    else:\n        you = you + first + second\n', "To take away four spaces before `else`, hold `Shift` and press `Tab`."),
         run("Press **Run**. Type `2` each time, until you roll a double.", [("until", "double", ["Ana"] + ["2"] * 12, 1), ("snap", "output", "")], "Did you reach 20 first? Press **Run** and try again."),
         ("h2", "The robot's turn"),
         after("Under the line `you = you + first + second`, leave an empty line and type the robot's dice.", "        you = you + first + second",
               '\n    if you < 20:\n        first = random.randint(1, 6)\n        second = 0\n        if robot < 14:\n            second = random.randint(1, 6)\n        print("Robot rolled", first, "and", second)',
               "Press `Shift` and `Tab` before you type `if you < 20:`, because it has only four spaces. The robot plays only if you have not won yet. It rolls two dice while it has fewer than 14 points. After that it plays safe."),
         after("Under that, type the same rule for the robot.", '        print("Robot rolled", first, "and", second)',
               '        if first == second:\n            print("A double! Robot goes back to 0.")\n            robot = 0\n        else:\n            robot = robot + first + second'),
         ("h2", "Who won?"),
         end("At the very end, leave an empty line and type the last part. These lines start with **no** spaces, because they are not in the loop.",
             '\nprint()\nif you >= 20:\n    print("You win,", name + "!")\nelse:\n    print("Robot wins. Play again!")', "`>=` means “more than or equal to”."),
         run("Press **Run** and play the whole game.", [("until", "You win", ["Ana"] + ["2", "2", "1"] * 12, 0), ("snap", "output", "")], "Think before you type. Is it worth rolling two dice when you have 18 points?")],
     "explain": ["`random.randint(1, 6)` gives a whole number from 1 to 6, just like a real die.", "`while` repeats its lines as long as its condition is true. `and` means that **both** parts must be true.",
                 "`input` always gives you text. That is why the code compares `dice` with `\"2\"`, in quotation marks, and not with the number 2.",
                 "`you = you + first + second` means “take the old score, add the dice, and store the result as the new score”.",
                 "`name + \":\"` joins two pieces of text without a space between them. A comma in `print` puts a space there."],
     "wrong": [["**IndentationError**", "The spaces at the start of a line are wrong. Compare that line with the lines around it in the guide."], ["The second die never rolls", "Type only `2` and press `Enter`. Check that the code says `\"2\"` with quotation marks."],
               ["The game never ends", "The lines that change the scores must be inside the loop, with at least four spaces. Press **Stop** to end the program."], ["**NameError**", "A name is spelled in two different ways. `Robot` and `robot` are not the same."]],
     "try": ["Make a longer game: change every `20` in the program to `30`.", "Change `robot < 14` to `robot < 18`. Does the robot win more often, or less?", "Use `random.randint(1, 8)` for dice with eight sides."]},

    {"slug": "balloon-pop", "title": "Balloon Pop", "kind": "Mouse clicks", "minutes": 35, "colour": "#7a3e9d", "file": "balloon_pop.py",
     "summary": "Click each balloon before it moves. It gets faster every time. How many of the 20 can you pop?",
     "description": "Code a clicking game with Python turtle graphics, step by step: draw a balloon, move it with a timer and check mouse clicks. Free beginner guide.",
     "finished": "The code of Balloon Pop beside the game: a balloon in a blue sky, with the score above it.",
     "learn": ["Draw with the turtle", "Write your own functions", "Use a timer and mouse clicks"],
     "lessons": [("Writing your own procedures", "writing-procedures"), ("Local and global variables", "local-and-global-variables"), ("Combining Conditions", "combining-conditions")],
     "steps": [
         ("h2", "Make the sky"),
         clear(),
         end("Type the lines that make the game screen.", 'import turtle\nimport random\n\nscreen = turtle.Screen()\nscreen.bgcolor("skyblue")\nscreen.tracer(0)',
             "`bgcolor` sets the background colour. `tracer(0)` tells Python to wait, and to show new drawings only when you say `screen.update()`. This stops the picture from flickering."),
         end("Leave an empty line. Then make a pen.", "\npen = turtle.Turtle()\npen.hideturtle()\npen.penup()", "The pen is a turtle that you cannot see. `penup` lifts it, so it moves without drawing a line."),
         ("h2", "Draw a balloon"),
         end("Leave an empty line. Then type the place of the balloon.", "\nx = 0\ny = 0", "`x` is how far right. `y` is how far up."),
         end("Now write a function that draws the balloon, and use it in the last line.",
             '\ndef draw_balloon():\n    pen.clear()\n    pen.goto(x, y)\n    pen.pendown()\n    pen.goto(x, y - 70)\n    pen.penup()\n    pen.goto(x, y)\n    pen.dot(70, "red")\n    screen.update()\n\ndraw_balloon()',
             "`def` makes a **function**: a group of lines with a name. They run only when you use the name with brackets, as in the last line. That last line has no spaces in front."),
         run("Press **Run**.", [("wait", 500), ("snap", "drawing", "A red balloon with a black string in the middle of a blue sky.")]),
         ("h2", "Make it jump"),
         swap("Replace the last line, `draw_balloon()`, with a new function and a new last line.", "\n\ndraw_balloon()",
              '\n\ndef next_balloon():\n    global x, y\n    x = random.randint(-150, 150)\n    y = random.randint(-110, 130)\n    draw_balloon()\n    screen.ontimer(next_balloon, 1500)\n\nnext_balloon()',
              "`ontimer` waits 1500 milliseconds (one and a half seconds) and then runs `next_balloon` again. There are no brackets after the name here."),
         run("Press **Run** and watch the balloon jump.", [("wait", 700), ("snap", "drawing", "The red balloon in a random place in the sky."), ("wait", 1600), ("snap", "drawing", "The same balloon a moment later, in a different place.")]),
         ("h2", "Pop it"),
         after("Under `y = 0`, make a score.", "y = 0", "score = 0"),
         after("In `draw_balloon`, type two lines under the `dot` line to show the score.", '    pen.dot(70, "red")', '    pen.goto(-190, 170)\n    pen.write("Score: " + str(score), font=("Arial", 16, "bold"))', "`str` turns the number into text, so that it can be joined to other text."),
         swap("Above the last line, type the function for a click. Then tell the screen to use it.", "\n\nnext_balloon()",
              '\n\ndef click(click_x, click_y):\n    global score\n    pen.goto(x, y)\n    if pen.distance(click_x, click_y) < 35:\n        score = score + 1\n        pen.clear()\n        pen.write("POP!", align="center", font=("Arial", 30, "bold"))\n        screen.update()\n\nscreen.onclick(click)\nnext_balloon()',
              "Python gives your function the place of the click. The balloon is 70 wide, so a click less than 35 from the middle is a hit."),
         run("Press **Run** and click the balloon.", [("wait", 700), ("bot", "pop", {}), ("snap", "drawing", "The balloon is gone. The word POP! is in its place.")], "The score changes when the next balloon appears. Do your clicks miss? Drag the bar between the code and the output to the left, to make the drawing larger."),
         ("h2", "Fix a bug"),
         run("Press **Run** again. This time, click the balloon **three times** in the same place, quickly.", [("wait", 700), ("bot", "pop", {"times": 3, "then": 1}), ("snap", "drawing", "A new balloon. The score is 3 after only one balloon.")], "You get three points for one balloon! The program must remember that the balloon has already popped."),
         after("Under `score = 0`, type this line.", "score = 0", "popped = False", "`True` and `False` start with a capital letter."),
         swap("In `next_balloon`, add `popped` to the `global` line and make it `False` again for each new balloon.", "    global x, y\n", "    global x, y, popped\n    popped = False\n"),
         swap("In `click`, change the `global` line and the `if` line, and add a line under the `if`.", "    global score\n    pen.goto(x, y)\n    if pen.distance(click_x, click_y) < 35:\n",
              "    global score, popped\n    pen.goto(x, y)\n    if pen.distance(click_x, click_y) < 35 and not popped:\n        popped = True\n"),
         run("Press **Run** and try to cheat again.", [("wait", 700), ("bot", "pop", {"times": 3, "then": 1}), ("snap", "drawing", "A new balloon. The score is 1 after one balloon.")], "Now you get only one point."),
         ("h2", "End the game"),
         after("Under `popped = False` near the top, count the balloons and set the waiting time.", "\npopped = False", "balloons = 20\nwait = 1500"),
         swap("Change `next_balloon` so that it counts down and gets faster. Add two names to the `global` line and type the `if` under it. Move the old lines four spaces to the right, and change `1500` to `wait`. Then add the other new lines.",
              '    global x, y, popped\n    popped = False\n    x = random.randint(-150, 150)\n    y = random.randint(-110, 130)\n    draw_balloon()\n    screen.ontimer(next_balloon, 1500)\n',
              '    global x, y, popped, balloons, wait\n    if balloons > 0:\n        popped = False\n        x = random.randint(-150, 150)\n        y = random.randint(-110, 130)\n        draw_balloon()\n        balloons = balloons - 1\n        wait = wait - 40\n        screen.ontimer(next_balloon, wait)\n    else:\n        game_over()\n',
              "To move many lines, press `Tab` at the start of each one."),
         swap("Above `screen.onclick(click)`, type the last function.", "\nscreen.onclick(click)",
              '\ndef game_over():\n    global popped\n    popped = True\n    pen.clear()\n    pen.goto(0, 0)\n    pen.write("You popped " + str(score) + " of 20", align="center", font=("Arial", 22, "bold"))\n    screen.update()\n\nscreen.onclick(click)',
              "`popped = True` means that clicks no longer count."),
         ("h2", "Add colours"),
         after("Under `pen.penup()` near the top, leave an empty line and type a list of colours.", "\npen.penup()", '\ncolours = ["red", "orange", "purple", "deeppink", "blue"]', "A **list** keeps many values in one variable. It has square brackets, with commas between the values."),
         swap("In the `dot` line, change `\"red\"` to a random colour.", 'pen.dot(70, "red")', "pen.dot(70, random.choice(colours))"),
         run("Press **Run** and play the whole game.", [("wait", 600), ("bot", "balloons", {"stop": 12}), ("snap", "drawing", "The game in play: a coloured balloon and the score in the corner."), ("bot", "balloons", {}), ("snap", "drawing", "The end of the game. The screen says how many of the 20 balloons were popped.")])],
     "explain": ["A **function** is a job with a name. `draw_balloon()` draws one balloon, wherever `x` and `y` say.", "A function can read the variables at the top of the program. To **change** one, it must name it in a `global` line first.",
                 "`screen.ontimer(next_balloon, wait)` sets an alarm. When the time is up, `next_balloon` runs, and it sets the next alarm itself.", "`screen.onclick(click)` tells Python which function to run after a click in the drawing.",
                 "`pen.distance(click_x, click_y)` measures how far the click is from the pen.", "`not popped` is true when `popped` is `False`."],
     "wrong": [["The balloon never moves", "Look for a mistake in `next_balloon`. Check that the `ontimer` line is there, and that the `global` line has every name."], ["Clicks do nothing", "Check that the line `screen.onclick(click)` is there. Make the drawing full size: drag the bar between the code and the output to the left, and do not use **Full screen**."],
               ["The drawing stays blue", "Is `screen.update()` the last line inside `draw_balloon`? Without it, nothing appears."], ["**UnboundLocalError**", "Every variable that a function changes must be in its `global` line, including `balloons` and `wait`."]],
     "try": ["Make the balloon smaller. Change the `70` in the `dot` line to `50`, and the `35` in the `click` function to `25`.", "Change `wait - 40` to `wait - 60`. Can you still hit the last balloons?", "Add more colours to the list, such as `\"green\"` or `\"gold\"`."]},

    {"slug": "treasure-maze", "title": "Treasure Maze", "kind": "Arrow keys and a map", "minutes": 45, "colour": "#3b6b2a", "file": "treasure_maze.py",
     "summary": "Steer a turtle through a garden maze. Collect three red gems, then find the treasure in as few steps as you can.",
     "description": "Code a maze game in Python with turtle graphics, step by step: draw a map from a list, steer with the arrow keys and stop at walls. Free guide.",
     "finished": "The code of Treasure Maze beside the game: a maze of green bushes with a blue turtle, red gems and a gold treasure.",
     "learn": ["Store a map in a list", "Draw it with a loop inside a loop", "Steer with the arrow keys and stop at walls"],
     "lessons": [("What is a list?", "what-is-a-list"), ("Grids with the turtle", "grids-with-the-turtle"), ("Parameters: giving a procedure information", "parameters")],
     "steps": [
         ("h2", "Draw the map"),
         clear(),
         end("Type the lines that make the screen.", 'import turtle\n\nscreen = turtle.Screen()\nscreen.bgcolor("palegreen")\nscreen.tracer(0)'),
         end("Leave an empty line and type the maze. `#` is a bush, a space is a path and `T` is the treasure.",
             '\nmaze = [\n    "##########",\n    "#   #    #",\n    "# # # ## #",\n    "# #   #  #",\n    "# ##### ##",\n    "#     #  #",\n    "##### ## #",\n    "#   #    #",\n    "# #   ##T#",\n    "##########"\n]',
             "Every row must have exactly 10 characters. There is a comma after every row except the last one."),
         end("Leave an empty line and make a pen.", "\npen = turtle.Turtle()\npen.hideturtle()\npen.penup()"),
         end("Type a function that sends a turtle to one square of the map.", "\ndef go_to_square(t, c, r):\n    t.goto(c * 40 - 180, 180 - r * 40)", "`t` is the turtle, `c` is the column and `r` is the row. Each square is 40 wide. Square 0, 0 is at the top left."),
         end("Type a function that draws the maze. Then use it.",
             '\ndef draw_maze():\n    pen.clear()\n    for r in range(10):\n        for c in range(10):\n            go_to_square(pen, c, r)\n            if maze[r][c] == "#":\n                pen.dot(44, "darkgreen")\n            if maze[r][c] == "T":\n                pen.dot(32, "gold")\n\ndraw_maze()\nscreen.update()',
             "`range(10)` counts from 0 to 9. The loop inside the loop visits all 100 squares."),
         run("Press **Run**.", [("wait", 600), ("snap", "drawing", "A maze of round dark green bushes on a light green background, with a gold treasure near the bottom right.")]),
         ("h2", "Add the hero"),
         after("Under `pen.penup()`, leave an empty line and make a second turtle.", "pen.penup()", '\nhero = turtle.Turtle()\nhero.shape("turtle")\nhero.color("blue")\nhero.penup()'),
         after("Under the `]` that ends the maze, type where the hero starts.", "]", "col = 1\nrow = 1", "`col` is short for column. Column 1, row 1 is the first path square."),
         swap("Near the end, above `draw_maze()`, put the hero in its square.", "\n\ndraw_maze()\nscreen.update()", "\n\ngo_to_square(hero, col, row)\ndraw_maze()\nscreen.update()"),
         ("h2", "Move with the keys"),
         swap("Above those last three lines, type the function that moves the hero.", "\n\ngo_to_square(hero, col, row)\n",
              '\n\ndef move(across, down):\n    global col, row\n    if maze[row + down][col + across] != "#":\n        col = col + across\n        row = row + down\n        go_to_square(hero, col, row)\n        screen.update()\n\ngo_to_square(hero, col, row)\n',
              "`!=` means “is not equal to”. The code looks at the next square **before** the hero moves. If there is a bush, nothing happens."),
         swap("Under it, type one function for left and one for right.", "        screen.update()\n\n", "        screen.update()\n\ndef left():\n    hero.setheading(180)\n    move(-1, 0)\n\ndef right():\n    hero.setheading(0)\n    move(1, 0)\n\n", "`setheading` turns the turtle: 0 is right, 90 is up, 180 is left and 270 is down."),
         swap("Then type the functions for up and down.", "    move(1, 0)\n", "    move(1, 0)\n\ndef up():\n    hero.setheading(90)\n    move(0, -1)\n\ndef down():\n    hero.setheading(270)\n    move(0, 1)\n", "Row 0 is at the top, so going up makes the row number **smaller**."),
         end("At the very end, connect the functions to the keys.", 'screen.onkey(left, "Left")\nscreen.onkey(right, "Right")\nscreen.onkey(up, "Up")\nscreen.onkey(down, "Down")\nscreen.listen()', "`listen` tells the screen to wait for keys."),
         run("Press **Run**. **Click the drawing**, then tap the arrow keys.", [("wait", 600), ("click", 0, 0), ("bot", "maze", {"to": [[3, 3]]}), ("snap", "drawing", "The blue turtle has walked a few squares into the maze.")], "Try to walk into a bush. The hero stays where it is."),
         ("h2", "Count the steps"),
         after("Under `row = 1`, make a step counter.", "row = 1", "steps = 0"),
         swap("Above `def move`, type a function that shows a message at the top.", "\n\ndef move(", '\n\ndef show(message):\n    pen.goto(0, 172)\n    pen.color("white")\n    pen.write(message, align="center", font=("Arial", 14, "bold"))\n    screen.update()\n\ndef move('),
         swap("In `move`, add `steps` to the `global` line.", "    global col, row\n", "    global col, row, steps\n"),
         swap("Replace the line `screen.update()` at the end of `move` with these three lines.", "        go_to_square(hero, col, row)\n        screen.update()\n", '        go_to_square(hero, col, row)\n        steps = steps + 1\n        draw_maze()\n        show("Steps: " + str(steps))\n',
              "They count the step, draw the maze again to wipe out the old message, and show the new one."),
         swap("Near the end, replace the last `screen.update()` with a message for the player.", "draw_maze()\nscreen.update()\n", 'draw_maze()\nshow("Click the drawing, then use the arrow keys")\n', "The `show` function already updates the screen."),
         run("Press **Run**, click the drawing and take a few steps.", [("wait", 600), ("snap", "drawing", "The maze with a message at the top: Click the drawing, then use the arrow keys."), ("click", 0, 0), ("bot", "maze", {"to": [[3, 3]]}), ("snap", "drawing", "The hero has moved and the message at the top counts the steps.")]),
         ("h2", "Collect the gems"),
         after("Under the `]` that ends the maze, type the places of three gems.", "]", "gems = [[1, 7], [4, 3], [8, 3]]", "This is a list of lists. Each gem has a column and a row."),
         after("In `draw_maze`, draw the gems. The `for` line has only four spaces, because it comes after both loops.", '                pen.dot(32, "gold")', '    for gem in gems:\n        go_to_square(pen, gem[0], gem[1])\n        pen.dot(16, "red")', "`gem[0]` is the first number, the column. `gem[1]` is the second number, the row."),
         after("In `move`, type two lines under `steps = steps + 1`.", "        steps = steps + 1", "        if [col, row] in gems:\n            gems.remove([col, row])", "If there is a gem in this square, take it out of the list."),
         ("h2", "Win the game"),
         after("Under `steps = 0`, type this line.", "steps = 0", "playing = True"),
         swap("In `move`, add `playing` to the `global` line and to the `if` line.", '    global col, row, steps\n    if maze[row + down][col + across] != "#":\n', '    global col, row, steps, playing\n    if playing and maze[row + down][col + across] != "#":\n'),
         swap("Replace the `show` line in `move` with these five lines.", '        show("Steps: " + str(steps))\n',
              '        if maze[row][col] == "T" and len(gems) == 0:\n            playing = False\n            show("You found the treasure in " + str(steps) + " steps!")\n        else:\n            show("Steps: " + str(steps) + "   Gems left: " + str(len(gems)))\n',
              "`len(gems)` is the number of gems left in the list. The treasure counts only when it is 0."),
         run("Press **Run** and play the whole game.", [("wait", 600), ("click", 0, 0), ("bot", "maze", {"to": [[4, 3]]}), ("snap", "drawing", "The hero has one gem. The message shows the steps and says that two gems are left."), ("bot", "maze", {"to": [[1, 7], [8, 3], [8, 8]]}), ("snap", "drawing", "The hero is on the treasure. The message says how many steps it took.")], "The shortest way with all three gems is 38 steps. Can you find it?")],
     "explain": ["`maze` is a list of 10 rows. `maze[r][c]` is one character: row `r` first, then column `c`. Counting starts at 0.", "A **parameter** is a value that you give to a function. `move(-1, 0)` means one square to the left. `move(0, 1)` means one square down.",
                 "All four key functions use `move`, so the rule about the bushes is written only once.", "Turtles are drawn on top of pen marks. That is why the hero is never hidden behind a bush.",
                 "The bushes are 44 wide, a little wider than the squares, so that they touch each other."],
     "wrong": [["The arrow keys do nothing", "Click the drawing first. Then check that the last line is `screen.listen()`."], ["**IndexError**", "One row of the maze is too short. Count the characters: each row needs 10."],
               ["The hero walks through the bushes", "Check the `if` line in `move`. It needs `row + down` in the first brackets and `col + across` in the second."], ["Up and down are the wrong way round", "`up` needs `move(0, -1)` and `down` needs `move(0, 1)`."],
               ["The maze looks broken", "Compare each row with the guide, also the spaces."]],
     "try": ["Design your own maze. Keep the bushes all the way round the edge, or the game can stop working.", "Add a fourth gem. Choose a path square, not a bush.", "Change the hero's colour, or its shape: `\"arrow\"`, `\"circle\"` or `\"square\"`."]},

    {"slug": "hungry-snail", "title": "Hungry Snail", "kind": "Timers and growing lists", "minutes": 50, "colour": "#a8481c", "file": "hungry_snail.py",
     "summary": "Guide a snail to the leaves. Each leaf makes its slime trail longer and the snail faster. Do not touch the trail or the edge!",
     "description": "Code a growing trail game in Python with turtle graphics, step by step: timers, arrow keys, lists that grow and game over. Free beginner guide.",
     "finished": "The code of Hungry Snail beside the game: an orange snail with a long grey trail and a bright green leaf.",
     "learn": ["Keep a game moving with a timer", "Add to a list and take away from it", "Find out when the game is over"],
     "lessons": [("List tools", "list-tools"), ("Looping through lists", "looping-through-lists"), ("True or False?", "true-or-false")],
     "steps": [
         ("h2", "Draw the snail"),
         clear(),
         end("Type the lines that make the screen and the pen.", 'import turtle\nimport random\n\nscreen = turtle.Screen()\nscreen.bgcolor("darkolivegreen")\nscreen.tracer(0)\n\npen = turtle.Turtle()\npen.hideturtle()\npen.penup()'),
         end("Leave an empty line. Type the trail and the place of the snail.", "\ntrail = [[-40, 0], [-20, 0], [0, 0]]\nx = 0\ny = 0", "The trail is a list of places. The last one is the snail itself. The snail moves 20 steps at a time."),
         end("Type a function that draws everything. Then use it.",
             '\ndef draw():\n    pen.clear()\n    for spot in trail:\n        pen.goto(spot[0], spot[1])\n        pen.dot(16, "lightgray")\n    pen.goto(x, y)\n    pen.dot(22, "orange")\n    pen.dot(10, "saddlebrown")\n    screen.update()\n\ndraw()'),
         run("Press **Run**.", [("wait", 500), ("snap", "drawing", "An orange snail with a brown centre in the middle of a dark green garden. Two grey dots of slime are behind it.")]),
         ("h2", "Make it crawl"),
         after("Under `y = 0`, type how far the snail goes each time, and the size of its trail.", "y = 0", "step_x = 20\nstep_y = 0\nsize = 3\nwait = 250", "20 across and 0 up means that it crawls to the right."),
         swap("Above the last line, type the `crawl` function.", "\n\ndraw()",
              "\n\ndef crawl():\n    global x, y\n    x = x + step_x\n    y = y + step_y\n    trail.append([x, y])\n    if len(trail) > size:\n        trail.pop(0)\n    draw()\n    screen.ontimer(crawl, wait)\n\ndraw()",
              "`append` adds the new place to the end of the list. `pop(0)` takes away the first one, which is the oldest. So the trail moves, but it stays the same size."),
         end("At the end, start the game with a click.", "\ndef start(click_x, click_y):\n    global started\n    if not started:\n        started = True\n        crawl()\n\nscreen.onclick(start)", "You have to click the drawing for the arrow keys, so the same click can start the game."),
         after("Under `wait = 250`, type this line.", "wait = 250", "started = False", "The program uses it to remember that the game has begun. So a second click cannot start a second timer."),
         run("Press **Run** and click the drawing.", [("wait", 500), ("click", 0, 100), ("wait", 1100), ("snap", "drawing", "The snail has crawled to the right. Its trail is still three places long.")], "The snail crawls off the screen. Next you will steer it."),
         ("h2", "Steer it"),
         swap("Above `def start`, type the function that turns the snail.", "\n\ndef start(", "\n\ndef turn(new_x, new_y):\n    global step_x, step_y\n    if [x + new_x, y + new_y] != trail[-2]:\n        step_x = new_x\n        step_y = new_y\n\ndef start(",
              "`trail[-2]` is the last item but one: the place that the snail has just left. The `if` stops it from turning back into its own trail."),
         swap("Under it, type the four key functions.", "        step_y = new_y\n", "        step_y = new_y\n\ndef left():\n    turn(-20, 0)\n\ndef right():\n    turn(20, 0)\n\ndef up():\n    turn(0, 20)\n\ndef down():\n    turn(0, -20)\n"),
         end("At the end, connect the keys.", 'screen.onkey(left, "Left")\nscreen.onkey(right, "Right")\nscreen.onkey(up, "Up")\nscreen.onkey(down, "Down")\nscreen.listen()'),
         run("Press **Run**, click the drawing and steer with the arrow keys.", [("wait", 500), ("click", 0, 100), ("wait", 600), ("keys", ["ArrowUp"]), ("wait", 600), ("snap", "drawing", "The snail has turned and is crawling up.")]),
         ("h2", "Feed it"),
         after("Under `started = False`, type the place of the first leaf.", "\nstarted = False", "leaf = [100, 60]"),
         after("In `draw`, type two lines above `screen.update()` to draw the leaf.", '    pen.dot(10, "saddlebrown")', '    pen.goto(leaf[0], leaf[1])\n    pen.dot(18, "lime")'),
         swap("Above `def crawl`, type a function that finds a new place for the leaf.", "\n\ndef crawl(", "\n\ndef new_leaf():\n    global leaf\n    while leaf in trail:\n        leaf = [random.randint(-9, 9) * 20, random.randint(-9, 8) * 20]\n\ndef crawl(",
              "The snail moves in steps of 20, so the leaf must be at a multiple of 20 too. The `while` loop tries again if the new place is on the trail."),
         swap("In `crawl`, add `size` and `wait` to the `global` line.", "    global x, y\n", "    global x, y, size, wait\n"),
         after("Under the `append` line, type what happens when the snail eats.", "    trail.append([x, y])", "    if [x, y] == leaf:\n        size = size + 1\n        wait = max(100, wait - 10)\n        new_leaf()", "`max` gives the larger of two numbers, so the waiting time never goes below 100."),
         run("Press **Run** and eat a few leaves.", [("wait", 500), ("click", 0, 100), ("bot", "snail", {"leaves": 4}), ("snap", "drawing", "The snail has eaten four leaves, and its trail is longer. A new leaf is waiting.")], "The trail grows by one place for each leaf."),
         ("h2", "Score and game over"),
         swap("Above `def new_leaf`, type a function that shows a message.", "\n\ndef new_leaf(", '\n\ndef show(message, height):\n    pen.goto(0, height)\n    pen.color("white")\n    pen.write(message, align="center", font=("Arial", 14, "bold"))\n    screen.update()\n\ndef new_leaf('),
         swap("In `draw`, replace the line `screen.update()` with the score.", '    pen.dot(18, "lime")\n    screen.update()\n', '    pen.dot(18, "lime")\n    show("Leaves: " + str(size - 3), 175)\n', "The trail starts with 3 places, so `size - 3` is the number of leaves."),
         swap("In `crawl`, type the test for game over under the line that changes `y`. Move the other lines four spaces to the right, so that they are inside `else`.",
              "    trail.append([x, y])\n    if [x, y] == leaf:\n        size = size + 1\n        wait = max(100, wait - 10)\n        new_leaf()\n    if len(trail) > size:\n        trail.pop(0)\n    draw()\n    screen.ontimer(crawl, wait)\n",
              '    if abs(x) > 190 or abs(y) > 190 or [x, y] in trail:\n        show("Game over! Press Run to play again.", 0)\n    else:\n        trail.append([x, y])\n        if [x, y] == leaf:\n            size = size + 1\n            wait = max(100, wait - 10)\n            new_leaf()\n        if len(trail) > size:\n            trail.pop(0)\n        draw()\n        screen.ontimer(crawl, wait)\n',
              "`abs` takes away the minus sign, so one test works for the left and the right edge. After game over there is no new timer, so the snail stops."),
         swap("Under the line `draw()` near the end, tell the player how to start.", "\ndraw()\n", '\ndraw()\nshow("Click the drawing to start", 30)\n'),
         run("Press **Run** and play the whole game.", [("wait", 500), ("click", 0, 100), ("bot", "snail", {"leaves": 9}), ("snap", "drawing", "The game in play. The score at the top says Leaves: 9 and the grey trail is long."), ("bot", "crash", {}), ("snap", "drawing", "The snail has hit the edge. The message says: Game over! Press Run to play again.")])],
     "explain": ["The snail does not really move. The program changes the list and draws everything again, a few times each second.", "`append` adds to the **end** of a list. `pop(0)` takes away the item at the **start**. When `size` goes up, nothing is taken away once, so the trail grows.",
                 "`or` means that **one** true part is enough to end the game.", "`[x, y] in trail` is true when the new place is already in the list: the snail has hit its own trail.",
                 "You can count from the end of a list with minus numbers. `trail[-1]` is the last item and `trail[-2]` is the one before it."],
     "wrong": [["The snail stops and there is no message", "There is a mistake inside `crawl`. Type `crawl()` on a new last line and press **Run** to see it."], ["The snail never eats the leaf", "Both must be at multiples of 20. Check `* 20` in `new_leaf` and the numbers in the key functions."],
               ["It is game over straight away", "The test with `[x, y] in trail` must come **before** the `append` line."], ["The trail grows and never stops", "Check the line `if len(trail) > size:` and the `pop(0)` under it."]],
     "try": ["Change `wait = 250` to `wait = 150` for a fast snail.", "Make each leaf add two places to the trail. What do you have to change in the score?", "Add a stone that the snail must not touch. Draw it in `draw`, and add another `or` to the game over test."]},

    {"slug": "brick-breaker", "title": "Brick Breaker", "kind": "Everything together", "minutes": 60, "colour": "#4a4aa8", "file": "brick_breaker.py",
     "summary": "Bounce a ball off your bat and break every brick. You have three lives and three levels, and the ball gets faster.",
     "description": "Code a brick breaker game in Python with turtle graphics, step by step: a bat, a bouncing ball, bricks, lives and levels. Free beginner guide.",
     "finished": "The code of Brick Breaker beside the game: rows of coloured bricks, a yellow ball and a white bat on a dark blue background.",
     "learn": ["Bounce a ball off walls, a bat and bricks", "Use one function for many jobs", "Add lives and levels"],
     "lessons": [("Building a program in stages", "build-it-in-stages"), ("Planning a bigger program", "planning-a-bigger-program"), ("Testing and debugging", "testing-and-debugging")],
     "before": "This is the longest game. It uses everything from the first four games, so take a break when you need one. Every **Run** is a good place to stop.",
     "steps": [
         ("h2", "Make the bat"),
         clear(),
         end("Type the screen and two pens.", 'import turtle\n\nscreen = turtle.Screen()\nscreen.bgcolor("midnightblue")\nscreen.tracer(0)\n\nbrick_pen = turtle.Turtle()\nbrick_pen.hideturtle()\nbrick_pen.penup()\npen = turtle.Turtle()\npen.hideturtle()\npen.penup()',
             "`brick_pen` draws the bricks. `pen` draws the things that move. The bricks are drawn again only when one breaks, which keeps the game fast."),
         end("Leave an empty line. Type the place of the bat.", "\nbat_x = 0"),
         end("Type a function that draws a thick bar. You will use it for the bat **and** the bricks.", "\ndef bar(t, x, y, size, colour):\n    t.pensize(16)\n    t.color(colour)\n    t.goto(x - size / 2, y)\n    t.pendown()\n    t.goto(x + size / 2, y)\n    t.penup()",
             "A bar is just a very thick line with round ends. The ends add 8 on each side."),
         end("Type a function that draws the bat.", '\ndef draw():\n    pen.clear()\n    bar(pen, bat_x, -170, 64, "white")'),
         end("Type the functions for the left and right keys.", "\ndef left():\n    global bat_x\n    bat_x = max(-160, bat_x - 30)\n\ndef right():\n    global bat_x\n    bat_x = min(160, bat_x + 30)", "`max` and `min` stop the bat at the edges."),
         end("Type the function that plays the game. Then connect the keys and start it.", '\ndef play():\n    draw()\n    screen.update()\n    screen.ontimer(play, 20)\n\nscreen.onkey(left, "Left")\nscreen.onkey(right, "Right")\nscreen.listen()\nplay()', "`play` runs again every 20 milliseconds. Each time, it draws the next picture, like a cartoon."),
         run("Press **Run**. Click the drawing, then move the bat with the left and right arrow keys.", [("wait", 500), ("click", 0, 0), ("keys", ["ArrowRight", "ArrowRight"]), ("wait", 200), ("snap", "drawing", "A white bat near the bottom of a dark blue screen, a little to the right of the middle.")]),
         ("h2", "Launch the ball"),
         after("Under `bat_x = 0`, type the place of the ball and how it moves.", "bat_x = 0", "ball_x = 0\nball_y = -150\nmove_x = 2\nmove_y = 5\nflying = False", "Each time, the ball moves 2 to the right and 5 up."),
         after("In `draw`, draw the ball.", '    bar(pen, bat_x, -170, 64, "white")', '    pen.goto(ball_x, ball_y)\n    pen.dot(14, "yellow")'),
         swap("Above `def play`, type a function that launches the ball.", "\n\ndef play(", "\n\ndef launch():\n    global flying\n    flying = True\n\ndef play("),
         swap("Under it, type a function that moves the ball and bounces it off the walls.", "    flying = True\n", "    flying = True\n\ndef move_ball():\n    global ball_x, ball_y, move_x, move_y\n    ball_x = ball_x + move_x\n    ball_y = ball_y + move_y\n    if ball_x > 190:\n        move_x = -abs(move_x)\n    if ball_x < -190:\n        move_x = abs(move_x)\n    if ball_y > 190:\n        move_y = -abs(move_y)\n",
              "`-abs(move_x)` is always a minus number, so the ball turns left at the right wall. `abs(move_x)` is never a minus number, so it turns right at the left wall."),
         swap("Change the start of `play`.", "def play():\n", "def play():\n    global ball_x\n    if flying:\n        move_ball()\n    else:\n        ball_x = bat_x\n", "Before you launch it, the ball sits on the bat and moves with it."),
         after("Near the end, under the line for the right key, connect the space bar.", 'screen.onkey(right, "Right")', 'screen.onkey(launch, "space")', "The word `space` has a small `s`."),
         run("Press **Run**, click the drawing and press the space bar.", [("wait", 500), ("click", 0, 0), ("keys", ["Space"]), ("wait", 1100), ("snap", "drawing", "The yellow ball is flying above the bat.")], "The ball bounces off the top and the sides. Then it falls past the bat and is gone. You will fix that next."),
         ("h2", "Bounce off the bat"),
         after("At the end of `move_ball`, type three lines.", "        move_y = -abs(move_y)", "    if ball_y < -155 and abs(ball_x - bat_x) < 48:\n        move_y = abs(move_y)\n        move_x = (ball_x - bat_x) / 8",
               "`ball_x - bat_x` says where the ball hits the bat. Hit it with the right end of the bat and the ball goes right. Hit it with the left end and it goes left. Now you can aim!"),
         run("Press **Run** and keep the ball in the air.", [("wait", 500), ("click", 0, 0), ("keys", ["Space"]), ("bot", "rally", {"ms": 4500}), ("snap", "drawing", "The ball has bounced off the bat and is flying again.")]),
         ("h2", "Build the wall"),
         after("Under the last `pen.penup()` near the top, leave an empty line. Type a list of colours, an empty list for the bricks and the level.", "\npen.hideturtle()\npen.penup()", '\ncolours = ["tomato", "orange", "gold", "limegreen", "deepskyblue"]\nbricks = []\nlevel = 1'),
         swap("Above `def draw()`, type two functions. One draws the bricks and the other makes them.", "\n\ndef draw():",
              "\n\ndef draw_bricks():\n    brick_pen.clear()\n    for brick in bricks:\n        bar(brick_pen, brick[0], brick[1], 32, brick[2])\n\ndef build_wall():\n    for r in range(level + 2):\n        for c in range(7):\n            bricks.append([c * 54 - 162, 150 - r * 22, colours[r]])\n    draw_bricks()\n\ndef draw():",
              "Each brick is a small list: its `x`, its `y` and its colour. Level 1 has 3 rows, because `level + 2` is 3."),
         swap("At the end, build the wall before the game starts.", "screen.listen()\nplay()", "screen.listen()\nbuild_wall()\nplay()"),
         run("Press **Run**.", [("wait", 600), ("snap", "drawing", "Three rows of seven bricks at the top: red, orange and yellow. The bat and the ball are at the bottom.")]),
         ("h2", "Break the bricks"),
         swap("Above `def play`, type a function that looks for a hit.", "\n\ndef play(", "\n\ndef hit_bricks():\n    global move_y\n    for brick in bricks:\n        if abs(ball_x - brick[0]) < 30 and abs(ball_y - brick[1]) < 15:\n            bricks.remove(brick)\n            move_y = -move_y\n            draw_bricks()\n            break\n\ndef play(",
              "If the ball is close to a brick, the brick goes and the ball turns round. `break` ends the loop, so the ball breaks only one brick at a time."),
         after("In `play`, use it under `move_ball()`.", "        move_ball()", "        hit_bricks()"),
         run("Press **Run** and break some bricks.", [("wait", 600), ("click", 0, 0), ("keys", ["Space"]), ("bot", "rally", {"bricks": 14}), ("snap", "drawing", "Some bricks are gone and the ball is flying.")]),
         ("h2", "Lives"),
         after("Under `level = 1`, type the number of lives.", "level = 1", "lives = 3"),
         after("In `draw`, show the level and the lives.", '    pen.dot(14, "yellow")', '    pen.goto(-190, 175)\n    pen.write("Level " + str(level) + "   Lives " + str(lives), font=("Arial", 14, "bold"))'),
         swap("Above `def left`, type a function for messages.", "\n\ndef left(", '\n\ndef show(message):\n    pen.goto(0, -60)\n    pen.write(message, align="center", font=("Arial", 16, "bold"))\n    screen.update()\n\ndef left('),
         swap("Above `def play`, type a function that puts the ball back on the bat.", "\n\ndef play(", "\n\ndef new_ball():\n    global ball_y, move_x, move_y, flying\n    flying = False\n    ball_y = -150\n    move_x = 2\n    move_y = 4 + level\n\ndef play(", "`4 + level` makes the ball faster on each level."),
         swap("In `play`, change the `global` line.", "    global ball_x\n", "    global ball_x, level, lives\n"),
         after("In `play`, type three lines under `ball_x = bat_x`.", "        ball_x = bat_x", "    if ball_y < -200:\n        lives = lives - 1\n        new_ball()", "The `if` has only four spaces. It is not part of the `else`."),
         swap("Replace the last two lines of `play` with these five.", "    screen.update()\n    screen.ontimer(play, 20)\n", '    if lives == 0:\n        show("Game over! Press Run to play again.")\n    else:\n        screen.update()\n        screen.ontimer(play, 20)\n'),
         run("Press **Run**. Lose all three lives to test the end of the game.", [("wait", 600), ("click", 0, 0), ("bot", "lose", {}), ("snap", "drawing", "The screen says Level 1, Lives 0, and the message: Game over! Press Run to play again.")]),
         ("h2", "Levels"),
         swap("In `play`, build a new wall when all the bricks are gone. Type these lines above `draw()`.", "        new_ball()\n    draw()\n", "        new_ball()\n    if len(bricks) == 0 and level < 3:\n        level = level + 1\n        build_wall()\n        new_ball()\n    draw()\n"),
         after("Under the game over message, type the message for a win.", '        show("Game over! Press Run to play again.")', '    elif len(bricks) == 0:\n        show("You win! Every brick is gone.")', "`elif` is short for “else if”. Python tests it only when the first `if` is not true."),
         run("Press **Run** and play the whole game.", [("wait", 600), ("click", 0, 0), ("bot", "rally", {"level": 2, "bricks": 20}), ("snap", "drawing", "Level 2. There are four rows of bricks, and some are gone."), ("bot", "rally", {"level": 4}), ("snap", "drawing", "All the bricks of Level 3 are gone. The message says: You win! Every brick is gone.")], "Aim with the ends of the bat to reach the last bricks.")],
     "explain": ["`play` is the **game loop**. It does four jobs again and again: move, test, draw, wait.", "`move_x` and `move_y` are the speed of the ball. Changing plus to minus makes it bounce.",
                 "One function can do many jobs. `bar` draws the bat and every brick. Only the numbers and the colour change.", "To find a hit, the code tests two distances: one across and one up and down. Both must be small.",
                 "`bricks` starts as an empty list. `build_wall` fills it, and `hit_bricks` empties it again."],
     "wrong": [["The ball never leaves the bat", "Click the drawing first, then press the space bar. Check the spelling of `\"space\"`."], ["The game freezes when the ball hits a brick", "There is a mistake in `hit_bricks`. Compare it with the guide, line by line."],
               ["The ball falls through the bat", "Check `-155` and `48` in `move_ball`, and the minus sign."], ["You lose all three lives at once", "`new_ball()` must come after `lives = lives - 1`, with the same spaces. It must set `ball_y` to `-150`."], ["The game freezes on a new level", "`colours` needs at least five colours, because Level 3 has five rows."]],
     "try": ["Make the bat wider: change `64` in `draw` to `100`, and `48` in `move_ball` to `66`. In `left` and `right`, change `160` to `140`, so that the bat stays on the screen.", "Add a score: 10 points for every brick. You need a new variable, a `global` line and a place to show it.", "Add Level 4. It has six rows, so put one more colour in the list. Then change `level < 3` to `level < 4`."],
     "after": [("h2", "Where to go next"),
               ("ul", [f"Learn every idea in this guide step by step in our free course, [Python Basic]({COURSE}index.html).", "Mix your games. Could the snail crawl through the maze? Could the balloons fall, like the ball?",
                       "Run your games in Python on your own computer. Turtle games need one more line at the very end: `turtle.done()`. It keeps the window open."])]},
]

def changed(before, after_):
    """Numbers of the lines in after_ that are new or different. Only the part between the first and the last difference is compared."""
    old, new = before.split("\n") if before else [], after_.split("\n")
    k = 0
    while k < min(len(old), len(new)) and old[k] == new[k]:
        k += 1
    e = 0
    while e < min(len(old), len(new)) - k and old[-1 - e] == new[-1 - e]:
        e += 1
    ops = difflib.SequenceMatcher(None, old[k:len(old) - e], new[k:len(new) - e], autojunk=False).get_opcodes()
    return [k + j + 1 for tag, _, _, j1, j2 in ops if tag in ("replace", "insert") for j in range(j1, j2)]


def states():
    """Plays every step on the code. Adds to each step its number (n), the code after it (code) and its new lines (new); and to each section its final code."""
    for s in SECTIONS:
        code, n = "", 0
        for st in s["steps"]:
            if isinstance(st, tuple):
                continue
            n += 1
            before = code
            where = (s["slug"], n)
            if "end" in st:
                code = code + ("\n" if code else "") + st["end"]
            elif "after" in st:
                line, text = st["after"]
                hay = "\n" + code + "\n"
                needle = "\n" + line.lstrip("\n") + "\n"
                found = hay.count(needle)
                assert found == 1, (where, found, line)
                code = hay.replace(needle, needle + text + "\n")[1:-1]
            elif "swap" in st:
                old, new = st["swap"]
                assert code.count(old) == 1, (where, code.count(old), old)
                code = code.replace(old, new)
            st.update(n=n, before=before, code=code, new=[] if st.get("run") or st.get("clear") else changed(before, code))
        s["code"] = code
    return SECTIONS


if __name__ == "__main__":
    for s in states():
        print(s["slug"], s["code"].count("\n") + 1, "lines,", sum(isinstance(x, dict) for x in s["steps"]), "steps")
