"""Code with Clackety, Section 1: Basic (the Meadow Show). See clackety_course_lib.py."""
from clackety_course_lib import *

SAY, JUMP, GO, FWD = "lo_say_for", "mo_jump_xy", "ev_go", "mo_forward"
DID = "did"


def did(text, fail, *press):
    return check(DID, text, fail, press=list(press))


# ---------- 1. What is a program? ----------
s = Steps()
s.go("Tock talks, moves to the right and talks again.", 7)
s.add("Press <strong>Go</strong> again.", ("press", "btn-go"), ("wait", 1), see="The program starts from the top.")
s.stop("Tock stops at once, in the middle of the program.")
s.add(f"Look at the blocks on the right. Find the first {B(SAY)} block and click its white box with the words <strong>Hello! I am Tock.</strong>", see="The words are now in a box that you can type in.")
s.add("Delete the words, type your own greeting and press the <kbd>Enter</kbd> key.", ("fill", SAY, "TEXT", "Good morning, everyone!"), see="The block shows your words.")
s.go("Tock says your words.", 6)
s.submit()
L1 = lesson("what-is-a-program", "What Is a Program?", "Find out what a program is and what blocks do, then run and change your first program.",
    learn("A program is a list of instructions", goal("You can say what a program is, and you can run one and stop it.")
          + "<p>A computer cannot guess what you want. It only follows instructions. A list of instructions for a computer is called a <strong>program</strong>. Games, apps and websites are all programs.</p><!--term-->"
          "<p>A recipe is a good example. It has steps, the steps are in order, and you do one step at a time.</p>",
          terms=[term("Program", "A list of instructions that a computer follows."), term("Code", "The instructions in a program. In Clackety, the code is made of blocks.")],
          cheat=cheat(("Program", "A list of instructions for a computer"))),
    learn("Blocks are instructions", "<p>In <strong>Clackety</strong> you do not type code. You snap <strong>blocks</strong> together. Each block is one instruction. Blocks that are joined together are called a <strong>script</strong>.</p><!--term-->"
          "<p>The computer starts at the top block and works down, one block at a time.</p>",
          image=pic("first-program.webp", "A Clackety program. On the right, four joined blocks: when Go is pressed, say Hello I am Tock and hold for 2 sec, go forward 150, and say I follow my blocks and hold for 2 sec. On the left, a blue floppy disk called Tock says Hello, I am Tock."),
          terms=[term("Script", "Blocks that are joined together. They run from top to bottom."), term("Sprite", "A character or object on the stage, such as Tock."), term("Stage", "The picture area where you watch your program.")],
          cheat=cheat(("Script", "Joined blocks. They run from top to bottom"), ("Sprite", "A character on the stage"), ("Stage", "The place where you watch your program"))),
    task("Run your first program", "<p>This is the real Clackety tool. There is a program in it already. Do the steps in order. The bar above the tool shows one step at a time.</p>", s,
         "first-program", "first-program-done",
         [did("Go was pressed", "Press the green Go button to run the program.", "go"), did("Stop was pressed while the program was running", "Press Go, then press Stop before Tock has finished.", "stopped"),
          check("own_words", "The greeting has your own words", "Click the white box in the first say block and type your own greeting.", sprite="Tock", **{"not": "Hello! I am Tock."})],
         "Stop only works while the program is running. Press Go, and then press Stop while Tock is still talking.", "You ran, stopped and changed a program.", sprite="Tock"),
    quiz("What is a program?", ["A list of instructions that a computer follows", "A picture of a character that is on the stage", "A button that makes the computer go faster", "A file that is full of photos and music"],
         "A program is a list of instructions. The computer follows them in order."),
    quiz("Tock says hello, then moves. Which block is higher up in the script?", ["The block that says hello", "The block that moves Tock", "Both blocks are in the same place", "The order of the blocks is not important"], "Scripts run from top to bottom, so the block that runs first is higher up."),
    fill("Tap the words to finish each sentence.", ["Blocks joined together are a [[script]].", "Tock is a [[sprite]].", "You watch your program on the [[stage]].", "To start the program, press [[Go]]."], ["photo", "Stop"], "A script is made of blocks, a sprite follows the script, and the stage shows what happens."),
    mistakes(["Nothing happens when you press Go.", f"The script must start with {B(GO)}. Loose blocks do not run."], ["Stop is grey and cannot be pressed.", "The program has already finished. Press Go first."],
             ["Your new words are not in the block.", "Press the Enter key after you type, or click an empty place."],
             remember=["A program is a list of instructions.", "A script runs from top to bottom.", "Go starts the program. Stop ends it."]))

# ---------- 2. Find your way round ----------
s = Steps()
s.go("Tock turns round and round. The program does not end by itself.", 1.5)
s.stop("Tock stands still.")
s.sprite("Moth", "Moth has a red frame. There are no blocks, because Moth has no script yet.")
s.add("Click <strong>Stage</strong>, next to the sprites.", ("press", "stage-tile"), see="The form changes. It now says which backdrop the stage is showing.")
s.sprite("Tock", "You see Tock's script again.")
s.add("Press the <strong>Zoom in</strong> button, the magnifying glass with a plus.", ("press", "btn-zoom-in"), see="The blocks get bigger. The middle button shows more than 100%.")
s.add("Press the button with the percentage, <strong>Reset zoom</strong>.", ("press", "btn-zoom-reset"), see="The blocks are back to 100%.")
s.add("Press the arrow at the bottom right, <strong>Open panel</strong>.", ("press", "btn-panel-close"), see="A panel opens under the blocks.")
s.add("Press <strong>Debugger</strong> in that panel.", ("press", "tab-debugger"), see="You see the Debugger. You will use it in Clackety Advanced.")
s.add("Press the arrow again, now called <strong>Close panel</strong>.", ("press", "btn-panel-close"), see="The panel closes, so you have more room for blocks.")
s.submit()
PARTS = table(["Number", "Part", "What it is for"], ["1", "<strong>Top bar</strong>", "The project name and the main buttons"], ["2", "<strong>Stage</strong>", "Shows your program"], ["3", "<strong>Go</strong> and <strong>Stop</strong>", "Start and end the program"],
              ["4", "<strong>Sprites</strong>", "Choose, add and change sprites"], ["5", "<strong>Categories</strong>", "Ten groups of blocks"], ["6", "<strong>Workspace</strong>", "Build your scripts here"], ["7", "<strong>Bottom panel</strong>", "Python, Debugger and Challenge"])
L2 = lesson("find-your-way-round", "Find Your Way Round Clackety", "Learn the name and the job of every panel and button in Clackety.",
    learn("The seven parts of the screen", goal("You can name each part of Clackety and say what it is for.") + "<p>Clackety has seven main parts. Find each number in the picture.</p>" + PARTS,
          image=pic("screen-parts.webp", "The whole Clackety screen with seven numbers. 1, the top bar. 2, the stage. 3, the Go and Stop buttons. 4, the sprites. 5, the block categories. 6, the workspace with a script. 7, the bottom panel."),
          terms=[], cheat=cheat(("Workspace", "The place where you build scripts"), ("Categories", "The ten groups of blocks"))),
    learn("The top bar", table(["Number", "Button", "What it does"], ["1", "<strong>Project name</strong>", "Click it to give your project a name"], ["2", "<strong>Saved</strong>", "Tells you that your work is kept in this browser"], ["3", "<strong>Project</strong>", "New, open, save and export"],
          ["4", "<strong>Learn</strong>", "Clackety's own challenges and Bug Hunt puzzles"], ["5", "<strong>Teacher</strong>", "Tools for making your own challenges"], ["6", "<strong>Help</strong>", "How to start, and keyboard shortcuts"], ["7", "<strong>Dark mode</strong>", "Dark or light colours"]),
          image=pic("top-bar.webp", "The top bar with seven numbers. 1, the project name. 2, the word Saved. 3, the Project button. 4, the Learn button. 5, the Teacher button. 6, the Help button. 7, the Dark mode button.")),
    learn("The stage", table(["Number", "Part", "What it does"], ["1", "<strong>Stage</strong>", "The sprites move here"], ["2", "<strong>Go</strong>", "Starts every script that begins with “when Go is pressed”"], ["3", "<strong>Stop</strong>", "Ends the program"], ["4", "<strong>Keys</strong>", "Shows keys on the screen, for touchscreens. You see it only when a program uses keys"],
          ["5", "<strong>Full screen</strong>", "Makes the stage fill the screen"], ["6", "<strong>x</strong> and <strong>y</strong>", "Where the mouse pointer is on the stage"]),
          image=pic("stage-parts.webp", "The stage with six numbers. 1, the stage with a meadow. 2, the green Go button. 3, the Stop button. 4, the Keys button. 5, the Full screen button. 6, the position of the pointer, x and y.")),
    learn("The sprites", "<p>Every sprite has its own scripts. Click a sprite to see its scripts and its form. If the lower buttons are out of sight, scroll this part of the tool.</p>" + table(["Number", "Part", "What it does"], ["1", "<strong>Sprites</strong>", "Click one to choose it. The red frame shows which one you chose"], ["2", "<strong>Stage</strong>", "Choose the stage, to change its backdrop"], ["3", "<strong>Add sprite</strong>", "Choose, draw or upload a new sprite"],
          ["4", "<strong>Name</strong>", "The name of the sprite"], ["5", "<strong>x</strong> and <strong>y</strong>", "Where the sprite is on the stage"], ["6", "<strong>Heading</strong>", "The direction it faces. 0 is right and 90 is up"], ["7", "<strong>Size %</strong>", "100 is the normal size"],
          ["8", "<strong>When turning</strong>", "Spin round, flip left and right, or stay upright"], ["9", "<strong>Show on stage</strong>", "Take away the tick to hide the sprite"], ["10", "<strong>Costumes</strong>", "See, draw and change its pictures"], ["11", "<strong>Duplicate</strong>", "Makes a copy of the sprite, with its scripts"], ["12", "<strong>Delete</strong>", "Removes the sprite"]),
          image=pic("sprite-parts.webp", "The sprite area with twelve numbers. 1, the list of sprites. 2, the Stage tile. 3, Add sprite. 4, Name. 5, x and y. 6, Heading. 7, Size. 8, When turning. 9, Show on stage. 10, Costumes. 11, Duplicate. 12, Delete.")),
    learn("The blocks", table(["Number", "Part", "What it does"], ["1", "<strong>Categories</strong>", "Press one to see its blocks"], ["2", "<strong>Block list</strong>", "Drag blocks out of here"], ["3", "<strong>Workspace</strong>", "Build scripts here"], ["4", "<strong>Undo</strong>", "Takes back your last change"], ["5", "<strong>Redo</strong>", "Brings it back again"],
          ["6", "<strong>Zoom out</strong>, <strong>Reset zoom</strong> and <strong>Zoom in</strong>", "Smaller blocks, 100% and bigger blocks"], ["7", "<strong>Tidy blocks</strong>", "Puts your scripts in neat rows"], ["8", "<strong>Add a comment</strong>", "A note for people. The computer does not read it"], ["9", "<strong>Clear all blocks</strong>", "Removes every block of this sprite. It asks first"], ["10", "<strong>Bin</strong>", "Drop a block here to delete it"]),
          image=pic("block-parts.webp", "The block area with ten numbers. 1, the row of categories. 2, the list of blocks. 3, the workspace. 4, Undo. 5, Redo. 6, the three zoom buttons. 7, Tidy blocks. 8, Add a comment. 9, Clear all blocks. 10, the bin.")),
    learn("The bottom panel", "<p>The panel under the blocks has three tabs. Press the arrow on its right to open or close it. Drag its top edge to change its height.</p>" + bullets("<strong>Python:</strong> shows your blocks as Python, a language that people type. It is for reading.", "<strong>Debugger:</strong> runs your blocks one at a time. It helps you find mistakes.", "<strong>Challenge:</strong> shows the goal when you do one of Clackety's own challenges.")
          + shots(shot("panel-python.webp", "The Python tab. It shows the script of Tock as lines of Python, with the buttons Copy and Save as .py.", "Python"), shot("panel-debugger.webp", "The Debugger tab with the buttons Step, Run slowly, Pause and Stop, and a table of variables and lists.", "Debugger"), shot("panel-challenge.webp", "The Challenge tab. It says that no challenge is open and has a button, Choose a challenge.", "Challenge"))),
    task("Take the tour", "<p>Now try the buttons yourself. You cannot break anything.</p>", s, "tour", "tour",
         [did("The program ran and was stopped", "Press Go, then Stop.", "go", "stopped"), did("You looked at Moth, the Stage and Tock", "Click Moth, then Stage, then Tock, under the stage.", "sprite:Moth", "stage-tile", "sprite:Tock"),
          did("You zoomed in and back to 100%", "Use Zoom in and then Reset zoom, above the blocks.", "btn-zoom-in", "btn-zoom-reset"), did("You opened the Debugger", "Open the bottom panel with the arrow, then press Debugger.", "btn-panel-close", "tab-debugger")],
         "Hold the mouse still on a button and its name appears.", "You know your way round Clackety.", sprite="Tock"),
    quiz("You want to see Moth's blocks. What do you click?", ["Moth, in the list of sprites", "Moth, in the Project menu", "The Looks category", "The Full screen button"], "Every sprite has its own scripts. Click a sprite in the list to see them."),
    quiz("Which button takes back your last change?", ["Undo", "Stop", "Tidy blocks", "Zoom out"], "Undo takes back one change each time you press it. Redo brings the change back."),
    fill("Tap the words to finish each sentence.", ["You build scripts in the [[workspace]].", "[[Tidy blocks]] puts scripts in neat rows.", "The picture behind the sprites is on the [[Stage]].", "The [[Debugger]] runs one block at a time."], ["Costumes", "Teacher"], "These are the names of the parts of Clackety."),
    mistakes(["Your blocks have disappeared.", "You have probably chosen another sprite. Click the sprite that has the blocks."], ["The blocks are very small or very big.", "Press Reset zoom, the button with the percentage."], ["You cannot find Costumes or Delete.", "Scroll down in the sprite area, under the stage."],
             remember=["Every sprite has its own scripts.", "The red frame shows which sprite you have chosen.", "Undo takes back a change."]))

# ---------- 3. Ten kinds of blocks ----------
KINDS = [("events", "Start scripts, for example when Go is pressed or when a key goes down. They also send messages."), ("motion", "Move and turn a sprite."), ("looks", "Speech, costumes, size and backdrops."), ("sound", "Play sounds and musical notes."),
         ("control", "Wait, repeat and decide."), ("sensing", "Find out things: is a key down? Am I touching another sprite?"), ("operators", "Do maths, compare things and join words."), ("data", "Variables and lists, which remember things. This one looks nearly empty until you make a variable."),
         ("myblocks", "Make your own blocks. It is empty until you make one."), ("pen", "Draw lines on the stage.")]
s = Steps()
for key, _ in KINDS:
    see = {"events": "The Events blocks are orange-brown.", "data": "You see two buttons: Make a variable and Make a list.", "myblocks": "You see one button: Make a block."}.get(key)
    s.tab(key, see or f"The {CATS[key]} blocks appear.")
s.tab("looks", "You are back at the Looks blocks.")
s.add(f"Point at the {B('lo_hide')} block and wait. Do not click. On a touchscreen, go to the next step.", ("hover", "lo_hide"), see="A small note tells you what the block does.")
s.submit()
CAT_ALT = {"events": "blocks with a round top, such as when Go is pressed and when someone clicks me", "motion": "blocks such as go forward, turn left and jump to x y", "looks": "blocks such as say in a bubble, wear costume and make my size", "sound": "blocks such as play Key clack and play note",
           "control": "blocks such as wait for 1 sec, repeat 10 times and keep going forever", "sensing": "blocks such as am I touching the pointer and is the space key down", "operators": "blocks for plus, minus, times, random number and more than", "data": "the buttons Make a variable and Make a list", "myblocks": "the button Make a block", "pen": "yellow blocks such as put the pen down and draw in a colour"}
L3 = lesson("ten-kinds-of-blocks", "Ten Kinds of Blocks", "Meet the ten block categories and learn what the shape of a block tells you.",
    learn("Ten categories, ten colours", goal("You can find a block by its category and tell how it fits by its shape.") + "<p>Clackety has more than 130 blocks. You do not need to learn them all! They are in ten groups, called <strong>categories</strong>. Each category has its own colour.</p>"
          + table(["Category", "What its blocks do"], *[[f'<span class="clk-b clk-b--{k}">{CATS[k]}</span>', say] for k, say in KINDS]), cheat=cheat(("Category", "A group of blocks with the same colour"))),
    learn("The first five categories", "<p>These are pictures of the real block lists. Scroll inside a box to see all of its blocks.</p>" + shots(*[listbox(f"cat-{k}.webp", f"The {CATS[k]} category in Clackety: {CAT_ALT[k]}.", CATS[k]) for k, _ in KINDS[:5]])),
    learn("The other five categories", shots(*[listbox(f"cat-{k}.webp", f"The {CATS[k]} category in Clackety: {CAT_ALT[k]}.", CATS[k]) for k, _ in KINDS[5:]])),
    learn("The shape tells you how a block fits", table(["Number", "Kind of block", "How it fits"], ["1", "<strong>Starting block</strong>", "It has a round top. It begins a script, so nothing goes above it"], ["2", "<strong>Step</strong>", "It has a notch at the top and a bump at the bottom. It snaps under another block"], ["3", "<strong>Open block</strong>, such as a loop", "It is open in the middle. Other blocks go inside it"],
          ["4", "<strong>End block</strong>", "It has a flat bottom. Nothing goes below it"], ["5", "<strong>Value</strong>", "It has a small tab on its left. It holds a number or words and goes in a white box"], ["6", "<strong>Question</strong>", "It has pointed ends. The answer is true or false, and it goes in a gap with pointed ends"]),
          image=pic("block-shapes.webp", "Six blocks with numbers. 1, when Go is pressed, with a round top. 2, go forward 50, a step. 3, repeat 10 times, open in the middle. 4, stop running everything, with a flat bottom. 5, my x, a value. 6, am I touching the edge, with pointed ends."),
          cheat=cheat(("Starting block", "Round top. It begins a script"), ("Value", "Goes in a white box"), ("Question", "Pointed ends. True or false"))),
    task("Open all ten categories", "<p>Press each category once and look at its blocks. If you cannot see them all, scroll the row of categories.</p>", s, "blank", "blank",
         [did("Events, Motion, Looks, Sound and Control are open once", "Press the first five categories, one after another.", "tab:events", "tab:motion", "tab:looks", "tab:sound", "tab:control"),
          did("Sensing, Operators, Data, My Blocks and Pen are open once", "Press the last five categories. You may have to scroll the row to see Pen.", "tab:sensing", "tab:operators", "tab:data", "tab:myblocks", "tab:pen")],
         "The categories are in a row above the blocks. The last one is Pen, and it is yellow.", "You have seen every kind of block.", sprite="Tock"),
    quiz("You want a sprite to say something. Which category do you open?", ["Looks", "Sound", "Motion", "Sensing"], "Speech bubbles are pictures on the stage, so they are in Looks. Sound is for noises."),
    quiz("A block has a round top. What does that tell you?", ["It begins a script", "It ends a script", "It goes inside a white box", "It only works at night"], "Nothing can snap on above a round top, so the block is always the first one."),
    fill("Tap the category for each job.", ["Wait or repeat: [[Control]]", "Move or turn: [[Motion]]", "Start a script: [[Events]]", "Draw a line: [[Pen]]"], ["Looks", "Data"], "Think about what the block does, then look in that category."),
    mistakes(["The list of blocks is gone.", "On a tablet, a second press on the open category hides its blocks. Press the category once more."], ["You cannot find a block.", "Think about what it does. Does it move, show, play or start something? Then open that category. Scroll the list too."], ["A block does not snap on.", "Look at its shape. A value goes in a white box, and a question goes in a gap with pointed ends."], ["The Motion list says “The stage cannot move”.", "You have chosen the Stage. Click a sprite."],
             remember=["The colour shows the category.", "The shape shows where a block fits."]))

# ---------- 4. Add, snap, move, copy, delete ----------
s = Steps()
s.tab("events")
s.drag(GO, "new", see="It is the start of your script.")
s.tab("looks")
s.drag(SAY, "under", GO, name="say1", see="A grey shape shows where it will go. Let go, and it snaps on.")
s.type("say1", {"TEXT": "One", "SECS": 1}, f"Type {typed('One')} in its first white box and {typed(1)} in the second one.")
s.add(f"Click the word <strong>say</strong> on the block with the <strong>right</strong> mouse button. On a touchscreen, press and hold it. Then choose <strong>Duplicate</strong>.", ("menu", "say1", "Duplicate", "say2"), see="You have a second say block. It is loose.")
s.add("Drag the new block under the first say block.", ("move", "say2", "under", "say1"), see="They snap together.")
s.type("say2", {"TEXT": "Two"}, f"Type {typed('Two')} in the first white box of the new block.")
s.tab("motion")
s.drag(FWD, "under", "say2", name="fwd", at="under the last say block")
s.add(f"Drag {B(FWD)} away to an empty place.", ("move", "fwd", "new"), see="It comes off the script. If other blocks were under it, they would come too.")
s.add("Drag it back under the last say block.", ("move", "fwd", "under", "say2"), see="It snaps on again.")
s.drag("mo_left", "new", see="This one is a mistake, and you will delete it.")
s.add(f"Drag {B('mo_left')} to the <strong>bin</strong> at the bottom right.", ("bin", "mo_left"), see="The block is gone.")
s.add("Press <strong>Undo</strong>.", ("press", "btn-undo"), see="The block is back!")
s.add(f"Click {B('mo_left')} once and press the <kbd>Delete</kbd> key. Without a keyboard, drag it to the bin again.", ("delete", "mo_left"), see="It is gone again.")
s.add("Press <strong>Tidy blocks</strong>.", ("press", "btn-tidy"), see="Your script moves to the top left corner.")
s.go("Tock says One, says Two and moves forward.", 3)
s.submit()
L4 = lesson("work-with-blocks", "Add, Snap, Move, Copy and Delete", "Practise everything that you do with blocks, and build a script from nothing.",
    learn("Five things to do with a block", goal("You can add, snap, move, duplicate and delete blocks.") + table(["To do this", "How"], ["<strong>Add</strong>", "Drag a block out of the list onto the workspace"], ["<strong>Snap</strong>", "Drag it close under another block. Let go when you see the grey shape"], ["<strong>Move</strong>", "Drag a block. The blocks under it come along"],
          ["<strong>Duplicate</strong>", "Click the block with the right mouse button (or press and hold), then choose Duplicate"], ["<strong>Delete</strong>", "Drag it to the bin, or choose it and press the Delete key"]), cheat=cheat(("Duplicate", "Right click a block, then Duplicate"), ("Delete", "Drag the block to the bin"))),
    learn("The block menu", "<p>Click a block with the right mouse button, or press and hold it on a touchscreen. A menu opens.</p>" + bullets("<strong>Duplicate</strong> makes a copy.", "<strong>Add a comment</strong> puts a note on the block.", "<strong>Delete block</strong> removes it.") + "<p>If a block has other blocks inside it, the menu says how many it will delete.</p>",
          image=pic("block-menu.webp", "The menu of a say block, with the choices Duplicate, Add a comment and Delete block.")),
    learn("Take a script apart", "<p>Drag the <strong>second</strong> block of a script and everything from there on comes with it. Drag the <strong>top</strong> block to move the whole script.</p><p>To take out one block from the middle, drag it away. Then pull the blocks under it off, and snap them back on the script.</p><p>Is a script too long for your screen? Press <strong>Zoom out</strong> until you see both places, then drag. <strong>Reset zoom</strong> brings back 100%.</p>",
          image=pic("pull-apart.webp", "Two pictures of one script. First all blocks are joined. Then the say Two block has been dragged away, and the go forward block under it has come along."), cheat=cheat(("Move part of a script", "Drag a block. The blocks under it come too"))),
    task("Build, move, copy and delete", f"<p>Build this script from nothing: Tock says two things and then moves. The first block is {B(GO)}.</p>", s, "blank", "practice-done",
         [check("runs", "Tock says two different things, then the program ends", "Put two say blocks under “when Go is pressed”.", runs=[run({"type": "says-order", "sprite": "Tock", "texts": ["One", "Two"], "fail": "Tock should say One and then Two. Tock said {got}."}, seconds=6)]),
          check("uses", "The last block moves Tock forward", "Snap “go forward” under the last say block.", sprite="Tock", blocks=[FWD]),
          did("You used Undo and Tidy blocks", "Press Undo and Tidy blocks, above the workspace.", "btn-undo", "btn-tidy")],
         "Let go of a block only when you see the grey shape. That shape shows where it will snap on.", "You can build a script on your own.", sprite="Tock"),
    quiz("You drag the third block of a five-block script. What moves?", ["Blocks three, four and five", "Only block three", "Blocks one, two and three", "The whole script"], "The blocks under the one you drag come along. The blocks above it stay."),
    quiz("How do you make a copy of a block?", ["Right click it and choose Duplicate", "Double click it and choose Copy", "Right click it and choose Delete", "Drag it out while holding Go"], "Duplicate is in the menu of the block. On a touchscreen, press and hold the block to open it."),
    fill("Tap the words to finish each sentence.", ["To delete a block, drag it to the [[bin]].", "To get it back, press [[Undo]].", "For a copy, choose [[Duplicate]].", "Let go when you see the [[grey]] shape."], ["Stop", "stage"], "These four actions are all you need to build any script."),
    mistakes(["The blocks touch, but they do not run.", "They are close but not joined. Drag the lower block away and back until you see the grey shape."], ["A loose block looks finished but does nothing.", f"Only blocks under a starting block, such as {B(GO)}, will run."], ["You deleted too much.", "Press Undo as many times as you need."],
             remember=["Blocks under the one you drag come along.", "Undo brings back a deleted block."]))

# ---------- 5. Save, open and get help ----------
s = Steps()
s.add("Click the project name, <strong>My project</strong>, at the top.", see="You can type in it now.")
s.add(f"Type {typed('Postcard')} and press the <kbd>Enter</kbd> key.", ("input", "#project-title", "Postcard"), ("key", "Enter"), see="The project has a new name.")
s.add("Press <strong>Project</strong>, the folder at the top.", ("press", "btn-project"), see="The menu opens.")
s.add("Choose <strong>Save to a file</strong>.", ("download", "Save to a file"), see="Your browser downloads a file called postcard.clackety.json.")
s.add("Press <strong>Project</strong> again and choose <strong>New</strong>.", ("press", "btn-project"), ("text", "New"), ("confirm",), see="The blocks are gone. If Clackety asks first, press New project. You have the file, so nothing is lost.")
s.add("Press <strong>Project</strong> and choose <strong>Open…</strong>", ("press", "btn-project"), ("upload", "Open…"), see="Your computer asks you to choose a file. Look in Downloads for postcard.clackety.json and open it.")
s.go("Tock and the message are back.", 2.5)
s.submit()
L5 = lesson("save-open-and-help", "Save, Open and Get Help", "Keep your work safe, open it again, and find out where to get help.",
    learn("Two ways your work is saved", goal("You can save a project to a file and open it again.") + bullets("<strong>By itself:</strong> Clackety keeps your work in this browser as you go. The word <strong>Saved</strong> at the top tells you so. In this course, each lesson also keeps your project for you.", "<strong>In a file:</strong> choose <strong>Save to a file</strong>. A file is safer. You can move it to another computer, send it to someone or hand it in.")
          + "<p>Clearing the data of your browser removes the copy in the browser. It does not remove your file.</p>", terms=[term("Project", "Everything you make in Clackety together: sprites, backdrops and scripts.")], cheat=cheat(("Project, Save to a file", "Keeps your work safe in a file"))),
    learn("The Project menu", table(["Number", "Choice", "What it does"], ["1", "<strong>New</strong>", "Starts an empty project"], ["2", "<strong>Open…</strong>", "Opens a file that you saved"], ["3", "<strong>Save to a file</strong>", "Downloads your project"], ["4", "<strong>Export as web page</strong>", "Makes a page that plays your program, without the blocks. You will use it at the end of this course"], ["5", "<strong>Example</strong>", "Opens a finished project to look at"]),
          image=pic("project-menu.webp", "The open Project menu with five numbers. 1, New. 2, Open. 3, Save to a file. 4, Export as web page. 5, three examples.")),
    learn("Learn, Teacher, Help and Dark mode", bullets("<strong>Learn</strong> has challenges and Bug Hunt puzzles. Try them after this course.", "<strong>Teacher</strong> turns your project into a challenge for other people.", "<strong>Help</strong> shows how to start and lists keyboard shortcuts.", "<strong>Dark mode</strong> changes the colours. Press it again for light colours.")
          + shots(shot("learn-window.webp", "The Learn window, with the tabs Challenges and Bug Hunt and a list of challenges from easy to hard.", "Learn"), shot("teacher-window.webp", "The Teacher tools window, a form for making a challenge with a title and a goal.", "Teacher"), shot("help-window.webp", "The Help window. It shows four steps to start, and the first keyboard shortcuts.", "Help"), shot("dark-mode.webp", "Clackety in dark mode, with a dark background and light words.", "Dark mode"))),
    task("Save a postcard and open it again", "<p>Give the project a name, save it, start a new project, then open your file.</p>", s, "postcard", "postcard-done",
         [check("title", "The project has a new name", "Click My project at the top and type a new name.", **{"not": "My project"}), did("You saved it to a file", "Press Project, then Save to a file.", "Save to a file"), did("You started a new project", "Press Project, then New.", "new"),
          did("You opened your file again", "Press Project, then Open… and choose the file in your Downloads.", "opened"), check("uses", "The blocks are back", "The project is empty. Open your file with Project, then Open…", sprite="Tock", blocks=[SAY])],
         "The file is in the Downloads folder of your computer. Its name ends in .clackety.json.", "Your work is safe, and you know how to get it back.", sprite="Tock"),
    quiz("Which way of saving still works after you clear the data of your browser?", ["Save to a file", "The word Saved at the top", "Tidy blocks", "Full screen"], "The file is in your own folders. The copy in the browser goes away when you clear its data."),
    quiz("You want to work on your project on another computer. What do you do?", ["Save it to a file and open the file there", "Press Go on both computers", "Open Clackety there and wait", "Take a photo of the blocks"], "Clackety does not send your work anywhere, so you take the file with you."),
    fill("Tap the words to finish each sentence.", ["To start again with nothing, choose [[New]].", "To get your file back, choose [[Open…]]", "For keyboard shortcuts, press [[Help]].", "For puzzles to solve, press [[Learn]]."], ["Stop", "Delete"], "New, Open and Save are in the Project menu. Learn and Help have their own buttons."),
    mistakes(["You cannot find the file.", "Look in the Downloads folder. The file has the name of your project and ends in .clackety.json."], ["The file opens as strange text.", "Do not double-click it. Open it from inside Clackety: Project, then Open…"], ["Clackety asks “Start a new project?”", "Your work is not in a file yet. Press Cancel, save it to a file, then try again."],
             remember=["Save to a file before you start something new.", "Open your file from inside Clackety."]))

# ---------- 6. Meadow Show 1: set the scene ----------
A6 = [GO, JUMP, SAY]
s = Steps()
s.add("Click <strong>Stage</strong>, next to the sprites.", ("press", "stage-tile"), see="The form says: The stage is showing Plain paper.")
s.add("Press <strong>Backdrops</strong>.", ("press", "btn-backdrops"), see="A window opens. This is where you draw or choose backdrops.")
s.add("Press <strong>From library</strong>.", ("text", "From library"), see="You see seven backdrops.")
s.add("Click <strong>Meadow</strong>.", ("text", "Meadow"), see="The meadow is in the window.")
s.add("Press <strong>Done</strong>.", ("text", "Done"), see="The meadow is on the stage.")
s.sprite("Tock", "The workspace is empty. You will build Tock's script here.")
s.drag(GO, "new")
s.drag(JUMP, "under", GO)
s.type(JUMP, {"X": -220, "Y": -95}, f"Type {typed(-220)} in the white box for x and {typed(-95)} in the box for y.")
s.drag(SAY, "under", JUMP, name="say1")
s.type("say1", {"TEXT": "Welcome to the Meadow Show!"}, f"Type {typed('Welcome to the Meadow Show!')} in its first white box.")
s.drag(SAY, "under", "say1", name="say2", at="under the first say block")
s.type("say2", {"TEXT": "Watch me walk."}, f"Type {typed('Watch me walk.')} in the first white box of the new block.")
s.go("Tock jumps to the left, on the grass, and says both sentences.", 5)
s.submit()
L6 = lesson("set-the-scene", "Meadow Show 1: Set the Scene", "Start your first project: choose a backdrop, put Tock in place and welcome the audience.",
    learn("Your first big project", goal("You can choose a backdrop and put a sprite in an exact place.") + "<p>In the next four lessons you will make the <strong>Meadow Show</strong>. Tock walks across a meadow, a moth flies past, and your friends can click the animals. Each lesson adds a part. Clackety keeps your project from lesson to lesson.</p>",
          image=pic("meadow-finished.webp", "The finished Meadow Show on the stage. Tock stands on the grass at the right and says Click my friends, press space. A purple moth flies in the sky, and a hedgehog sits in the grass.")),
    learn("Where is Tock? x and y", "<p>The stage has two numbers for every place:</p>" + bullets("<strong>x</strong> goes across, from −320 on the left to 320 on the right.", "<strong>y</strong> goes up, from −200 at the bottom to 200 at the top.", "The middle is x 0, y 0.") + "<p>So x −220, y −95 is on the left and below the middle. A minus sign means left or down.</p>",
          image=pic("number-grid.webp", "The stage with a number grid. Tock stands at x minus 220, y minus 95, on the left and below the middle. A label shows the middle, x 0 y 0."), terms=[term("Backdrop", "The picture behind all the sprites.")], cheat=cheat(("x", "Across the stage: −320 left, 0 middle, 320 right"), ("y", "Up the stage: −200 bottom, 0 middle, 200 top"))),
    learn("New blocks", new_blocks((GO, "Starts the script when somebody presses Go."), (JUMP, "Puts the sprite at that place at once."), (SAY, "Shows a speech bubble for that many seconds. <strong>sec</strong> is short for seconds.")), cheat=cheat((GO, "Starts the script"), (JUMP, "Puts me at that place"), (SAY, "Speech bubble for some seconds"))),
    task("Build the opening", "<p>You start with Tock on plain paper.</p>", s, "meadow-0", "meadow-1",
         [check("backdrop", "The stage shows the Meadow", "Click Stage, press Backdrops, then From library, and choose Meadow.", is_="Meadow"),
          check("runs", "Tock jumps to x −220, y −95", "Tock should end at x −220, y −95.", runs=[run({"type": "sprite", "sprite": "Tock", "prop": "x", "op": "=", "value": -220, "fail": "Tock should be at x -220, but x is {got}. Is there a minus sign?"}, {"type": "sprite", "sprite": "Tock", "prop": "y", "op": "=", "value": -95, "fail": "Tock should be at y -95, but y is {got}. Is there a minus sign?"}, seconds=8)]),
          check("runs", "Tock says two things", "Tock should say two sentences after the jump.", runs=[run({"type": "ran", "block": SAY, "op": ">=", "value": 2}, seconds=8)])],
         "Is Tock in the wrong place? Look for the minus signs: x −220 and y −95.", "The scene is set.", sprite="Tock", allowed=A6),
    learn("What your script looks like now", f"<p>Read it from top to bottom. First Tock jumps, then Tock speaks two times.</p>", image=pic("script-meadow-1.webp", "Tock's script: when Go is pressed, jump to x minus 220 y minus 95, say Welcome to the Meadow Show and hold for 2 sec, say Watch me walk and hold for 2 sec.")),
    quiz("Where is x 200, y −150?", ["Right and low", "Left and low", "Right and high", "Left and high"], "x 200 is to the right of the middle. y −150 is below the middle."),
    quiz("Why does the script begin with a jump?", ["So that Tock starts in the same place every time", "So that Tock starts to talk louder", "Because every script must have a jump", "Because it makes the backdrop change"], "Sprites stay where they were when a program ended. The jump puts Tock back at the start."),
    fill("Tap the words to finish each sentence.", ["The picture behind the sprites is the [[backdrop]].", "Across the stage is [[x]].", "Up the stage is [[y]].", "The middle of the stage is x [[0]], y 0."], ["100", "z"], "x goes across and y goes up. Both are 0 in the middle."),
    mistakes(["Tock is in the sky, not on the grass.", "The minus sign of y is missing. Type −95, not 95."], ["Only the last sentence shows.", f"You used {B('lo_say')}, which does not wait. Use {B(SAY)}."], ["The meadow is not on the stage.", "Press Done in the Backdrops window, not Cancel."],
             remember=["x goes across and y goes up.", "Begin with a jump, so that every show starts in the same place."]))

# ---------- 7. Meadow Show 2: walk ----------
A7 = A6 + ["lo_costume", FWD, "ct_wait", "ct_repeat"]
REP = "ct_repeat"
s = Steps()
s.drag(REP, "under", "lo_say_for#2", name="loop", at="under the last say block", see="A loop snaps on. It is open in the middle.")
s.drag("lo_costume", "in", "loop", name="w1", slot="DO")
s.choose("w1", "COSTUME", "step", see="This is the picture of Tock with one foot up.")
s.drag(FWD, "under", "w1", name="f1")
s.type("f1", {"DISTANCE": 20})
s.drag("ct_wait", "under", "f1", name="p1")
s.type("p1", {"SECS": 0.1})
s.go("Tock slides to the right on one leg. You need a second picture!", 7)
s.add(f"Click {B('lo_costume')} with the right mouse button and choose <strong>Duplicate</strong>.", ("menu", "w1", "Duplicate", "w2"), see="You get a second wear costume block.")
s.add("Drag it under the wait block, inside the loop.", ("move", "w2", "under", "p1"), see="The loop grows.")
s.choose("w2", "COSTUME", "idle", see="This is Tock standing.", chip="the new block")
s.add(f"Duplicate {B(FWD)} and drag the copy under the last block in the loop.", ("menu", "f1", "Duplicate", "f2"), ("move", "f2", "under", "w2"), see="Both forward blocks have the number 20.")
s.add(f"Duplicate {B('ct_wait')} and drag the copy to the end of the loop.", ("menu", "p1", "Duplicate", "p2"), ("move", "p2", "under", "f2"), see="There are six blocks in the loop.")
s.go("Tock walks across the meadow, one step after another.", 8)
s.submit()
L7 = lesson("make-tock-walk", "Meadow Show 2: Make Tock Walk", "Use a loop and two costumes to make Tock walk across the meadow.",
    learn("How an animation works", goal("You can animate a sprite with a loop and costumes.") + "<p>A cartoon is a row of pictures that change quickly. In Clackety, the pictures of a sprite are called <strong>costumes</strong>. Tock has three: idle, step and cheer.</p><!--term--><p>Show <em>step</em>, move a little, wait a moment, show <em>idle</em>, move a little, wait. Do that again and again, and Tock walks.</p>",
          image=pic("costumes-window.webp", "The Costumes window of Tock with a list of three costumes: idle, step and cheer. On the right, the drawing area and its tools."), terms=[term("Costume", "One picture of a sprite. A sprite can have many costumes.")], cheat=cheat(("Costume", "One picture of a sprite"))),
    learn("Loops do things again", f"<p>One walk needs 20 small steps. You could use 60 blocks. A <strong>loop</strong> does the job with only seven!</p><!--term--><p>The blocks inside {B(REP)} run from top to bottom, and then again, until the number of times is done. After that, the script goes on below the loop.</p>", terms=[term("Loop", "Blocks that run again and again.")], cheat=cheat(("Loop", "Blocks that run again and again"))),
    learn("New blocks", new_blocks((REP, "Runs the blocks inside it that many times."), ("lo_costume", "Changes the picture of the sprite."), (FWD, "Moves the sprite the way it faces. Tock faces right."), ("ct_wait", "Waits before the next block. 0.1 is a tenth of a second.")), cheat=cheat((REP, "Runs the blocks inside it that many times"), ("lo_costume", "Changes my picture"), (FWD, "Moves me the way I face"), ("ct_wait", "Waits before the next block"))),
    task("Build the walk", "<p>This is your project from the last lesson.</p>", s, "meadow-1", "meadow-2",
         [check("uses", "There is a repeat loop in Tock's script", "Add “repeat … times” under the last say block.", sprite="Tock", blocks=[REP]),
          check("runs", "Tock changes costume at least 10 times", "Put two “wear costume” blocks inside the loop: step and idle.", runs=[run({"type": "costume-changes", "sprite": "Tock", "op": ">=", "value": 10, "fail": "Tock changed costume {got} times. Put the costume blocks inside the loop."}, seconds=12)]),
          check("runs", "Tock walks to the right side of the meadow", "Tock should end at about x 180.", runs=[run({"type": "sprite", "sprite": "Tock", "prop": "x", "op": "=", "value": 180, "tol": 45, "fail": "Tock ends at x {got}. It should be about 180. Check both numbers in “go forward” (20) and the number of times (10)."}, seconds=12)])],
         "The loop needs six blocks: wear step, go forward 20, wait 0.1, wear idle, go forward 20, wait 0.1.", "Tock can walk!", sprite="Tock", allowed=A7),
    learn("What your script looks like now", "<p>The loop runs 10 times. Each time, Tock moves 20 and 20. That is 40 × 10 = 400 in all. Tock starts at x −220 and ends at x 180.</p>", image=pic("script-meadow-2.webp", "Tock's script. Under the two say blocks is a repeat 10 times loop with six blocks: wear costume step, go forward 20, wait 0.1 sec, wear costume idle, go forward 20, wait 0.1 sec.")),
    quiz("A loop repeats 5 times and has “go forward 10” inside. How far does the sprite go?", ["50", "10", "15", "5"], "It goes forward 10, five times. 5 × 10 = 50."),
    quiz("What happens if you take the wait blocks out of the loop?", ["The walk is so fast that you hardly see it", "Tock walks more slowly than before", "Tock does not move at all", "Tock says the sentence again"], "The computer is very fast. The wait gives your eyes time to see each picture."),
    fill("Tap the words to finish the steps of an animation.", ["Change the [[costume]].", "Move [[forward]] a little.", "[[Wait]] a moment.", "Do it again with a [[loop]]."], ["backdrop", "Stop"], "Change, move, wait, and again. Every walking animation works like this."),
    mistakes(["Tock walks only one step.", "The blocks are under the loop, not inside it. Drag them into the open part."], ["Tock moves but the legs do not.", "Both costume blocks have the same costume. Choose step in one and idle in the other."], ["Tock walks off the stage.", "Check the numbers: go forward 20, and repeat 10 times."],
             remember=["Blocks inside a loop run again and again.", "An animation needs a wait."]))

# ---------- 8. Meadow Show 3: moth and sound ----------
A8 = A7 + ["mo_slide_xy", "sn_play", "lo_next_costume"]
s = Steps()
s.add("Press <strong>Add sprite</strong>.", ("press", "btn-add-sprite"), see="A small menu opens.")
s.add("Choose <strong>Choose a sprite</strong>.", ("text", "Choose a sprite"), see="You see ten sprites.")
s.add("Click <strong>Moth</strong>.", ("text", "Moth"), see="Moth is on the stage and has the red frame.")
s.add(f"Click the box <strong>Size %</strong>, type {typed(70)} and press the <kbd>Enter</kbd> key.", ("field", "sd-size", "70"), see="Moth is smaller, because it is far away.")
s.drag(GO, "new", name="go1")
s.drag(JUMP, "under", "go1")
s.type(JUMP, {"X": -250, "Y": 120}, f"Type {typed(-250)} for x and {typed(120)} for y.")
s.drag("sn_play", "under", JUMP)
s.choose("sn_play", "SOUND", "Whoosh")
s.drag("mo_slide_xy", "under", "sn_play")
s.type("mo_slide_xy", {"X": 230, "Y": 120, "SECS": 3}, f"Type {typed(230)} for x, {typed(120)} for y and {typed(3)} for the seconds.")
s.go("You hear a whoosh, and Moth slides across the sky. Its wings do not move yet.", 4)
s.drag(GO, "new", name="go2", see="This starts a second script for Moth.")
s.drag(REP, "under", "go2", name="flap", at="under the new starting block")
s.type("flap", {"TIMES": 20})
s.drag("lo_next_costume", "in", "flap", slot="DO")
s.drag("ct_wait", "under", "lo_next_costume")
s.type("ct_wait", {"SECS": 0.2})
s.go("Moth flaps its wings while it flies, and Tock talks at the same time.", 5)
s.submit()
L8 = lesson("add-a-moth", "Meadow Show 3: Add a Moth and Sound", "Add a second sprite that flies, flaps its wings and makes a sound, all at the same time.",
    learn("Two scripts at the same time", goal("You can add a sprite and run two scripts at the same time.") + f"<p>You can walk and wave at the same time. A sprite can do that too, if it has <strong>two scripts</strong>. When you press Go, every script that starts with {B(GO)} runs. It does not matter which sprite it belongs to.</p>" + bullets("Moth's first script flies across the sky.", "Moth's second script flaps the wings.", "Tock's script goes on as before."),
          cheat=cheat(("Two scripts", "All scripts with “when Go is pressed” start together"))),
    learn("Add a sprite", numbers("Press <strong>Add sprite</strong>.", "Choose <strong>Choose a sprite</strong>.", "Click the sprite you want.") + "<p>You can also draw your own sprite or upload a picture. Look at the red frame before you add blocks. The blocks belong to the sprite with the red frame.</p>"
          + shots(shot("add-sprite-menu.webp", "The menu of Add sprite, with the choices Choose a sprite, Draw a sprite and Upload a picture.", "The menu"), shot("sprite-library.webp", "The window Choose a sprite with ten sprites: Tock, Fennel, Bramble, Comet, Moth, Juno, Murk, Gem, Ball and Paddle.", "The ten sprites"))),
    learn("New blocks", new_blocks(("mo_slide_xy", "Moves the sprite smoothly to a place in that many seconds. A jump is at once, a slide takes time."), ("sn_play", "Starts a sound and goes straight on to the next block."), ("lo_next_costume", "Changes to the next picture. After the last one comes the first one again.")), cheat=cheat(("mo_slide_xy", "Moves me smoothly to that place"), ("sn_play", "Starts a sound"), ("lo_next_costume", "Changes to my next picture"))),
    task("Make Moth fly", "<p>Turn on the sound of your device.</p>", s, "meadow-2", "meadow-3",
         [check("sprite", "There is a sprite called Moth", "Press Add sprite, then Choose a sprite, then Moth.", name="Moth"),
          check("runs", "Moth flies to the right side of the sky", "Moth should slide to x 230, y 120.", runs=[run({"type": "sprite", "sprite": "Moth", "prop": "x", "op": "=", "value": 230, "tol": 5, "fail": "Moth should end at x 230, but x is {got}."}, {"type": "sprite", "sprite": "Moth", "prop": "y", "op": "=", "value": 120, "tol": 5, "fail": "Moth should fly at y 120, but y is {got}."}, seconds=6)]),
          check("runs", "Moth flaps its wings while it flies", "Give Moth a second script with a loop and “wear my next costume”.", runs=[run({"type": "costume-changes", "sprite": "Moth", "op": ">=", "value": 8, "fail": "In the first 3 seconds Moth changed costume {got} times. The loop needs its own “when Go is pressed”."}, seconds=3)]),
          check("runs", "There is a sound", "Add “play Whoosh” to Moth's script.", runs=[run({"type": "sound", "op": ">=", "value": 1}, seconds=6)])],
         "Moth needs two scripts, and both start with “when Go is pressed”. One has the slide and the other one has the loop.", "Moth flies, flaps and whooshes.", sprite="Tock", allowed=A8),
    learn("What Moth's scripts look like now", "<p>Two scripts, side by side. They start together when you press Go.</p>", image=pic("script-meadow-3.webp", "Moth's two scripts. The first: when Go is pressed, jump to x minus 250 y 120, play Whoosh, slide to x 230 y 120 over 3 sec. The second: when Go is pressed, repeat 20 times, wear my next costume and wait for 0.2 sec.")),
    quiz("What is the difference between a jump and a slide?", ["A jump is at once and a slide takes time", "A jump goes up and a slide goes down", "A slide is only for Moth", "There is no difference"], "Jump puts the sprite there at once. Slide moves it smoothly in the seconds that you type."),
    quiz("Why is the flapping in a second script?", ["So that it runs at the same time as the flying", "Because a script can only have four blocks", "Because loops do not work in Motion scripts", "So that Tock can use it too"], "In one script, the flapping would start only after the slide was finished."),
    fill("Tap the words to finish each sentence.", ["The [[red]] frame shows the chosen sprite.", "A [[slide]] moves a sprite smoothly.", "[[play Whoosh]] starts a sound.", "Two scripts can run at the [[same]] time."], ["jump", "green"], "Look at the frame first, so that your blocks go to the right sprite."),
    mistakes(["Tock flies across the sky.", "You built the script for Tock. Undo, click Moth, and build it there."], ["Moth flaps only after it has landed.", f"The loop is under the slide. Give it its own {B(GO)}."], ["You hear nothing.", "Is the sound of your device on? Is “play” joined to the script?"],
             remember=["Blocks belong to the sprite with the red frame.", "Scripts with the same starting block run at the same time."]))

# ---------- 9. Meadow Show 4: click it, press it ----------
A9 = A8 + ["ev_click", "ev_key", "lo_set_size", "lo_add_size", "sn_play_wait"]
s = Steps()
s.sprite("Moth")
s.drag("ev_click", "new")
s.drag("sn_play", "under", "ev_click", name="boing")
s.choose("boing", "SOUND", "Boing", chip="the new play block")
s.drag("lo_add_size", "under", "boing", at="under the new play block")
s.type("lo_add_size", {"SIZE": 20})
s.add(f"From {cat('looks')}, drag {B('lo_set_size')} between {B(GO)} and {B(JUMP)} in the first script.", ("drag", "lo_set_size", "above", JUMP, None, "lo_set_size"), see="The script opens up to let it in.")
s.type("lo_set_size", {"SIZE": 70})
s.add("Press <strong>Go</strong>, then click Moth on the stage a few times.", ("press", "btn-go"), ("wait", 3.5), ("click-stage", 230, 120), ("click-stage", 230, 120), ("wait", 0.5), see="Moth says boing and grows each time. Press Go again, and it is small again.")
s.sprite("Tock")
s.drag("ev_key", "new", see="It starts a new script for the space key.")
s.drag("lo_costume", "under", "ev_key", name="c1")
s.choose("c1", "COSTUME", "cheer", chip="the new costume block")
s.drag("sn_play_wait", "under", "c1", at="under the new costume block")
s.choose("sn_play_wait", "SOUND", "Bell ding")
s.drag("lo_costume", "under", "sn_play_wait", name="c2")
s.choose("c2", "COSTUME", "idle", chip="the last block")
s.drag(SAY, "under", REP, name="tell", at="under the loop in the long script")
s.type("tell", {"TEXT": "Click my friends! Press space!", "SECS": 3}, f"Type {typed('Click my friends! Press space!')} in its first white box and {typed(3)} in the second one.")
s.add("Press <strong>Add sprite</strong>, then <strong>Choose a sprite</strong>, then <strong>Bramble</strong>.", ("press", "btn-add-sprite"), ("text", "Choose a sprite"), ("text", "Bramble"), see="A hedgehog is on the stage.")
s.add(f"In Bramble's form, type {typed(-60)} for x, {typed(-150)} for y and {typed(60)} for the size. Press the <kbd>Enter</kbd> key after each number.", ("field", "sd-x", "-60"), ("field", "sd-y", "-150"), ("field", "sd-size", "60"), see="Bramble sits in the grass.")
s.drag("ev_click", "new", name="ev2")
s.drag("lo_costume", "under", "ev2", name="b1")
s.choose("b1", "COSTUME", "curled")
s.drag("ct_wait", "under", "b1", name="bw")
s.drag("lo_costume", "under", "bw", name="b2")
s.choose("b2", "COSTUME", "walk", chip="the last block")
s.add("Press <strong>Go</strong>. Click Bramble and press the space key.", ("press", "btn-go"), ("wait", 1), ("click-stage", -60, -150), ("wait", 0.4), ("hold", " ", 0.1), ("wait", 1), see="Bramble curls up into a ball for one second. Tock cheers and a bell rings.")
s.submit()
L9 = lesson("click-it-press-it", "Meadow Show 4: Click It! Press It!", "Finish the show: let people click the animals and press a key to make things happen.",
    learn("Events: when something happens", goal("You can start a script with a click or a key.") + "<p>So far, your scripts start with Go. A script can also wait for something to happen, such as a click. This is called an <strong>event</strong>.</p><!--term--><p>With events, the audience can join in. That is what makes a program a game.</p>", terms=[term("Event", "Something that happens and starts a script, such as a click or a key.")], cheat=cheat(("Event", "Something that starts a script"))),
    learn("New blocks", new_blocks(("ev_click", "Starts the script each time somebody clicks or taps this sprite."), ("ev_key", "Starts the script each time that key goes down. Open the list to choose another key."), ("lo_add_size", "Makes the sprite bigger. A number with a minus makes it smaller."), ("lo_set_size", "Sets the size. 100 is the normal size."), ("sn_play_wait", "Plays a sound and waits until it has finished.")),
          cheat=cheat(("ev_click", "Starts when I am clicked"), ("ev_key", "Starts when that key goes down"), ("lo_add_size", "Makes me bigger"), ("lo_set_size", "Sets my size"), ("sn_play_wait", "Plays a sound and waits"))),
    learn("Change it, and change it back", f"<p>When you click Moth, it grows. Click ten times and it is huge! So the script for Go must set the size back with {B('lo_set_size')}.</p><p>This is a good habit: when a program starts, put everything back to how it was. Place, size and costume all count.</p>"),
    task("Add the clicks and keys", "<p>This is the last part of the Meadow Show. It has three small jobs: Moth, Tock and Bramble.</p>", s, "meadow-3", "meadow-4",
         [check("runs", "Moth grows when it is clicked, and is small again after Go", "Give Moth a script with “when someone clicks me” and “grow by 20 %”. Set the size back to 70 at the start.", runs=[run({"type": "sprite", "sprite": "Moth", "prop": "size", "op": "=", "value": 110, "tol": 2, "fail": "After Go and two clicks Moth should be 110 %, but it is {got} %. Set the size to 70 at the start and grow by 20."}, {"type": "sound", "op": ">=", "value": 3, "fail": "Moth needs a sound when it is clicked."}, seconds=7, inputs=[{"at": 4, "click": "Moth"}, {"at": 5, "click": "Moth"}])]),
          check("runs", "Tock cheers when the space key goes down", "Give Tock a script with “when the space key goes down”.", runs=[run({"type": "costume-changes", "sprite": "Tock", "op": ">=", "value": 2, "fail": "Tock should change to cheer and back to idle when space goes down."}, seconds=3, inputs=[{"at": 1, "key": "space"}])]),
          check("sprite", "Bramble is in the show", "Press Add sprite, then Choose a sprite, then Bramble.", name="Bramble"),
          check("runs", "Bramble curls up when it is clicked, and uncurls again", "Give Bramble a script: when clicked, wear curled, wait, wear walk.", runs=[run({"type": "costume-changes", "sprite": "Bramble", "op": "=", "value": 2, "fail": "Bramble should change costume 2 times after one click, but it was {got}."}, {"type": "sprite", "sprite": "Bramble", "prop": "costume", "op": "=", "value": "walk", "fail": "At the end Bramble should wear walk again."}, seconds=4, inputs=[{"at": 1, "click": "Bramble"}])])],
         "Before you drag a block, check which sprite has the red frame. Moth, Tock and Bramble each get their own script.", "The Meadow Show is finished. Take a bow!", sprite="Moth", allowed=A9),
    learn("Your finished show", "<p>You used events, motion, looks, sound and a loop. That is a complete program! Save it: press <strong>Project</strong>, then <strong>Save to a file</strong>.</p>" + shots(shot("script-meadow-4-moth.webp", "Moth's three scripts: one flies, one flaps, and one plays Boing and grows by 20 percent when someone clicks Moth.", "Moth"), shot("script-meadow-4-tock.webp", "Tock's two scripts: the long one with the walk and a last sentence, and one for the space key with the cheer costume and the bell.", "Tock"), shot("script-meadow-4-bramble.webp", "Bramble's script: when someone clicks me, wear costume curled, wait for 1 sec, wear costume walk.", "Bramble"))
          + '<p>Compare your work with ours: <a href="../files/clackety-course/meadow-4.clackety.json" download="meadow-show.clackety.json">download our finished Meadow Show</a> and open it in <a href="../clackety/">Clackety</a>.</p>', image=pic("meadow-finished.webp", "The finished Meadow Show on the stage. Tock stands on the grass at the right and says Click my friends, press space. A purple moth flies in the sky, and a hedgehog sits in the grass.")),
    quiz("Which block starts a script when you tap a sprite?", [label("ev_click"), label(GO), label("ev_key"), label("lo_next_costume")], "“when someone clicks me” starts for a click with the mouse and for a tap with a finger."),
    quiz("Moth is still huge when you press Go again. What is missing?", ["A block that sets the size at the start", "A block that plays a sound at the end", "A second sprite on the stage", "A longer slide across the sky"], "The size stays as it was. The script for Go must set it back to 70."),
    fill("Tap the words to finish each sentence.", ["A click is an [[event]].", "[[grow by]] 20 % makes a sprite bigger.", "[[make my size]] 70 % sets the size.", "Space, A and Enter are [[keys]]."], ["loops", "backdrop"], "An event starts a script. Then the blocks under it do the work."),
    mistakes(["Clicking Moth does nothing.", "Press Go first. Clicks only count while the program is running."], ["The space key does nothing.", "Click the stage once, then press the key. On a touchscreen, use the Keys button under the stage."], ["Bramble stays curled up.", "The last block should be “wear costume walk”."],
             remember=["An event starts a script.", "At the start, put size, place and costume back.", "Clicks and keys work only while the program runs."]))

SECTION = {"number": 1, "title": "Basic: the Meadow Show", "lessons": [L1, L2, L3, L4, L5, L6, L7, L8, L9]}
for _l in SECTION["lessons"]:      # "is" is a word of Python, so the lessons write is_
    for _s in _l["steps"]:
        for _c in _s.get("checks", []):
            if "is_" in _c:
                _c["is"] = _c.pop("is_")
