"""Computer Basics (Beginner), Section 3: Mouse, Touchpad and Keyboard. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-3" is the brief for the 480x340 section picture.
PICTURES = {
    "mouse-in-a-hand.svg": "A right hand resting loosely on a mouse on a desk mat, seen from above. The palm rests on the back of the mouse, the "
        "first finger lies on the left button, the middle finger on the right button, and the thumb and last fingers hold the sides. Three short "
        "labels beside the hand, joined by thin lines: 'Left button', 'Right button', 'Wheel'.",
    "lift-and-move.svg": "Three small scenes in a row, numbered 1 to 3, showing a mouse on a mat: 1 the mouse slid to the right edge of the mat, "
        "2 the mouse lifted a little above the mat and carried back to the left, 3 the mouse set down again. A small pointer above each scene "
        "shows that it does not move in scene 2. Labels: '1 Slide', '2 Lift back', '3 Set down'.",
    "pointer-shapes.svg": "Four large pointer shapes in a 2x2 grid, each with a short label below: a slanted arrow 'Point', a pointing hand 'A link', "
        "a tall thin I-shaped line 'Text', a turning ring 'Wait'.",
    "touchpad-finger-moves.svg": "Four touchpads in a 2x2 grid with simple fingertips on them: one fingertip with a small ring 'One-finger tap'; "
        "two fingertips with small rings 'Two-finger tap'; two fingertips with an up and down arrow beside them 'Two-finger scroll'; two fingertips "
        "moving apart with arrows 'Zoom in'.",
    "touch-screen-moves.svg": "Three tablet screens in a row with one hand on each: a fingertip touching once 'Tap'; a fingertip resting with a "
        "filling ring and a small menu beside it 'Press and hold'; a finger sliding upwards over a page 'Swipe'.",
    "keyboard-key-map.svg": "A plain laptop keyboard seen from above with coloured groups and labels placed clear of the keys: the letters "
        "'Letters', the top row 'Numbers', the long bar 'Space', the 'Enter', 'Backspace', 'Shift', 'Caps Lock', 'Tab', 'Esc' and 'Ctrl' keys, "
        "a key with a four-square symbol drawn in our own style 'Windows key', and the arrow keys 'Arrows'. Key names are written on the keys.",
    "cursor-in-a-note.svg": "A simple text window with the words 'Seeds to buy' typed in it and a thick upright cursor right after the last letter. "
        "One label beside the cursor: 'Cursor'. A second label below the window: 'Typing appears here'.",
    "dead-mouse-checks.svg": "Four equal cards in a 2x2 grid, each with a simple symbol and a short label: a USB plug 'Check the plug', two USB "
        "sockets 'Try another port', a battery 'Change battery', the underside of a mouse with a small switch 'Switch it on'.",
    "section-3": "Section picture, 480x340: a garden office desk with a keyboard, a mouse with a short trail showing it has moved, and a laptop "
        "touchpad with two fingertips on it. A few seed packets and a small plant pot sit at the edge. No words needed.",
}


def text_is(label, fail, words):
    return check("is", label, fail, what="wins[app=notepad].data.text", is_=words)


def note_open(path):
    return {"open": [["notepad", {"path": path}]]}


def typing(*lines):
    return [a for line in lines for a in (("type", {"text": line}), ("enter", {}))]


def drill(name):
    return ("finish", {"drill": name})


L = [
    lesson("use-a-mouse", "Use a Mouse", "Move, click, double click, drag and scroll.",
        learn("Hold it gently", "<p>Tess is ready to use her new PC. A <strong>mouse</strong> is a small device that you move on the desk. "
              "An arrow on the screen, called the <strong>pointer</strong>, moves with it.</p><!--term-->"
              "<p>Rest your hand on the mouse, with the cable or front end pointing away from you. Your first finger sits on the left button. "
              "Your next finger sits on the right button. Many mice have a wheel between them. No mouse? The next lesson covers touch.</p>",
              terms=[term("Pointer", "The arrow or other shape on the screen that you move to choose things.")],
              image=pic("mouse-in-a-hand.svg", "A right hand resting on a mouse, with labels for the left button, right button and wheel.")),
        learn("Move, and lift back", "<p>Slide the mouse on a flat surface. Push it away from you and the pointer goes up. Pull it towards "
              "you and the pointer goes down.</p>"
              "<p>Running out of space on the desk? Lift the mouse, put it back in the middle and carry on. On most mice the pointer "
              "stays still while the mouse is in the air.</p>"
              "<p>Move from your wrist and arm, and hold the mouse lightly.</p>",
              image=pic("lift-and-move.svg", "Slide the mouse, lift it back to the middle, then set it down again.")),
        learn("Pointer shapes", "<p>The pointer changes shape to tell you what you can do.</p>"
              + bullets("An <strong>arrow</strong> points at things.", "A <strong>hand</strong> means you are over a link. A link is words or a picture that takes you somewhere.",
                        "A thin <strong>upright line</strong> means you can type or select text there.",
                        "A <strong>turning circle</strong> means the PC is busy. Wait a moment before you try again."),
              image=pic("pointer-shapes.svg", "Four pointer shapes: arrow, hand, text line and turning circle.")),
        learn("Left, right and double", "<p>To <strong>click</strong> is to press a button once and let go. A <strong>left click</strong> chooses something. "
              "A <strong>right click</strong> (or press and hold on a touch screen) opens a short list of extra actions, called a <strong>menu</strong>.</p><!--term-->"
              "<p>A <strong>double click</strong> is two quick left clicks while the mouse stays still. It opens things such as the small pictures, "
              "called icons, on the desktop. The desktop is the main screen.</p><!--term-->",
              terms=[term("Menu", "A list of choices that opens on the screen."),
                     term("Double click", "Two quick clicks of the left button, often used to open something.")]),
        learn("Drag and scroll", "<p>To <strong>drag</strong>, point at something, hold the left button down, move the mouse, then let go. "
              "You use this to move things about.</p><!--term-->"
              "<p>To <strong>scroll</strong> is to move up or down a page that is too long to fit on the screen. Roll the wheel with one finger. "
              "If your mouse has no wheel, drag the bar at the side of the page.</p>",
              terms=[term("Drag", "Hold the button, move the pointer, then let go.")]),
        learn("Left-handed?", "<p>A mouse can sit on the left of the keyboard. You can also swap its buttons, so your first finger still "
              "does the choosing.</p>"
              + steps("Open <strong>Start</strong>, then <strong>Settings</strong>.", "Choose <strong>Bluetooth &amp; devices</strong>, then <strong>Mouse</strong>.",
                      "Change <strong>Primary mouse button</strong> to <strong>Right</strong>.")
              + "<p>After that, where these lessons say left click, you use the right button.</p>"),
        task("Your turn: point, click, open", "<p>Practise in Tess's pretend garden. Click, or tap, each thing the game asks for. There are three "
             "short games: point, click once, then open each seed box with two quick clicks or taps.</p>",
             {"lab": "mouse", "drills": ["move", "click", "double"]},
             [drill("move"), drill("click"), drill("double")],
             [check("did", "You have moved the pointer onto the garden things", "Rest the pointer on each of the three things, or tap each one.", act="finish", args={"drill": "move"}),
              check("did", "You have clicked the three watering cans", "Choose each can once.", act="finish", args={"drill": "click"}),
              check("is", "All three seed boxes are open", "Make your two clicks or taps quicker, and keep still between them.", what="done", is_=True)],
             ["Point at each of the three things, or tap each one.", "Click or tap each watering can once.", "Double click each seed box, or tap it twice."],
             "For a double click, keep the mouse still and press twice, close together."),
        task("Your turn: water, plant, scroll", "<p>Now try three harder moves. Click, tap or press as the words above each game tell you. "
             "Water each plant from its menu: right click, or press and hold. Then drag the pots to the flower bed, and scroll down the path to find three flowers.</p>",
             {"lab": "mouse", "drills": ["right", "drag", "scroll"]},
             [drill("right"), drill("drag"), drill("scroll")],
             [check("did", "The three plants are watered", "Open a plant's menu with a right click, or press and hold, then choose Water.", act="finish", args={"drill": "right"}),
              check("did", "The three pots are planted", "Keep holding a pot until it is over the flower bed, then let go.", act="finish", args={"drill": "drag"}),
              check("is", "All three flowers are found", "Move further down the path and choose each flower.", what="done", is_=True)],
             ["Right click each plant, or press and hold it, and choose Water.", "Drag each pot to the flower bed.", "Scroll down and choose each flower."],
             "Read the line above the game. It says which move to use."),
        quiz("Tess wants to open a small picture on the desktop with a mouse. What should Tess do?",
             ["Click the left button twice, quickly", "Click the right button twice, slowly", "Roll the wheel up and down over it", "Hold the left button and move it away"],
             "A double click of the left button opens desktop icons. Two slow clicks are read as two separate clicks."),
        fill("Choose the right word for each gap.",
             ["To choose something, [[left]] click it, or tap it.", "To see extra actions, [[right]] click it, or press and hold.",
              "To open a desktop icon, [[double]] click it, or tap it twice."],
             ["slow", "scroll"], "Left chooses, right opens a menu of extra actions and two quick clicks open an icon."),
        learn("What you know now", "<p>You can point, click, open, drag and scroll. These moves work all over the PC, in almost every app you will use. "
              "At first your hand may feel slow or unsure. That is normal. Each time you practise, it takes less thought.</p>",
              remember=["Left click chooses. Right click, or press and hold, shows a menu.", "Double click opens desktop icons.",
                        "Lift the mouse to get more room."]),
    ),
    lesson("use-a-touchpad", "Use a Touchpad or Touch Screen", "Tap, scroll and zoom with your fingers.",
        learn("The touchpad", "<p>Most laptops have a <strong>touchpad</strong>, a flat panel below the keyboard. It does the job of a mouse.</p><!--term-->"
              "<p>Slide <strong>one finger</strong> across it and the pointer moves the same way. If you run out of room, lift your finger, "
              "put it down again and keep going.</p>"
              "<p>Use a dry finger and a light touch. You can plug in a mouse as well if you find it more comfortable.</p>",
              terms=[term("Touchpad", "A flat panel on a laptop that you slide your finger on to move the pointer.")]),
        learn("Tap and two-finger tap", "<p>A <strong>tap</strong> is a quick, light touch.</p><!--term-->"
              + bullets("Tap with <strong>one finger</strong> to choose, like a left click.",
                        "Tap with <strong>two fingers</strong> to open the menu, like a right click (or press and hold on a touch screen).",
                        "Tap twice with one finger to open an icon.")
              + "<p>On many touchpads you can also press the lower right corner to open the menu.</p>",
              terms=[term("Tap", "A quick, light touch with a finger.")],
              image=pic("touchpad-finger-moves.svg", "Touchpad moves: one-finger tap, two-finger tap, two-finger scroll and zoom.")),
        learn("Scroll and zoom", "<p>On most laptops, slide <strong>two fingers</strong> together up or down the touchpad to scroll. "
              "Which way the page goes is a setting, so try a small slide first.</p>"
              "<p>To <strong>zoom</strong> is to make what you see bigger or smaller. Move two fingers apart to make it bigger. "
              "Bring them together, called a <strong>pinch</strong>, to make it smaller.</p><!--term-->",
              terms=[term("Pinch", "Bring two fingers together on a screen or touchpad to make things smaller.")]),
        learn("The touch screen", "<p>A <strong>touch screen</strong> is a screen that you work by touching it. Phones and tablets have one, "
              "and so do some laptops.</p>"
              + bullets("<strong>Tap</strong> to choose something.",
                        "<strong>Press and hold</strong> (keep your finger still) to see more actions, like a right click.",
                        "<strong>Swipe</strong>, which means slide a finger across the screen, to scroll.",
                        "Use two fingers to pinch or spread and zoom.")
              + "<p>A clean, dry finger works best. Do not press hard.</p>",
              image=pic("touch-screen-moves.svg", "Touch screen moves: tap, press and hold, and swipe.")),
        learn("Which one should you use?", "<p>A mouse, a touchpad and a touch screen can all do the same main jobs. Use whichever feels "
              "comfortable. Many people change between them.</p>"
              + table(["Job", "Mouse", "Touchpad", "Touch screen"],
                      ["Choose", "Left click", "One-finger tap", "Tap"],
                      ["Extra actions", "Right click, or press and hold", "Two-finger tap", "Press and hold"],
                      ["Move down a page", "Wheel", "Two-finger slide", "Swipe"])),
        task("Your turn: two new moves", "<p>Use your touchpad or touch screen if you have one, and a mouse if you do not. "
             "First water three plants from their menus: two-finger tap, press and hold, or right click. Then scroll down the garden path for three flowers.</p>",
             {"lab": "mouse", "drills": ["right", "scroll"]},
             [drill("right"), drill("scroll")],
             [check("did", "The plants are watered using their menus", "Open each plant's menu, then choose Water.", act="finish", args={"drill": "right"}),
              check("is", "The flowers further down the path are found", "Slide two fingers, swipe or roll the wheel until you see them all.", what="done", is_=True)],
             ["Two-finger tap each plant, or press and hold, and choose Water.", "Scroll down and tap each flower."],
             "A menu opens with two fingers on a touchpad, or by holding on a touch screen."),
        task("Your turn: which finger move?", "<p>Ivan has mixed up the cards. Click, or tap, a card, then choose the box that says what the move does.</p>",
             {"lab": "match",
              "boxes": [{"id": "pick", "label": "Choose something"}, {"id": "menu", "label": "Show more actions"},
                        {"id": "scroll", "label": "Move down a page"}, {"id": "zoom", "label": "Make it bigger or smaller"}],
              "cards": [{"id": "tap1", "label": "One-finger tap on a touchpad", "box": "pick", "why": "One finger, one tap chooses something."},
                        {"id": "tapscreen", "label": "Tap on a touch screen", "box": "pick", "why": "A tap chooses, like a left click."},
                        {"id": "tap2", "label": "Two-finger tap on a touchpad", "box": "menu", "why": "Two fingers open the menu of extra actions."},
                        {"id": "hold", "label": "Press and hold on a screen", "box": "menu", "why": "Holding a finger still shows more actions."},
                        {"id": "slide2", "label": "Two-finger slide on a touchpad", "box": "scroll", "why": "Two fingers sliding together move the page."},
                        {"id": "swipe", "label": "Swipe on a touch screen", "box": "scroll", "why": "Swiping moves you along the page."},
                        {"id": "pinch", "label": "Pinch two fingers together", "box": "zoom", "why": "A pinch makes things smaller."},
                        {"id": "spread", "label": "Move two fingers apart", "box": "zoom", "why": "Moving fingers apart makes things bigger."}]},
             [("put", {"card": c, "box": b}) for c, b in [("tap1", "pick"), ("tapscreen", "pick"), ("tap2", "menu"), ("hold", "menu"),
                                                         ("slide2", "scroll"), ("swipe", "scroll"), ("pinch", "zoom"), ("spread", "zoom")]],
             [check("is", "Every finger move is with its job", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put the one-finger tap and the screen tap in Choose something.", "Put the two-finger tap and press and hold in Show more actions.",
              "Put the two-finger slide and swipe in Move down a page.", "Put both two-finger zoom moves in Make it bigger or smaller."],
             "Each box takes two cards."),
        quiz("On a laptop touchpad, how do you usually open the menu of extra actions?",
             ["Tap once with two fingers together", "Tap once with one finger in the middle", "Slide two fingers from top to bottom", "Move two fingers apart from each other"],
             "A two-finger tap on a touchpad does the job of a right click, or a press and hold on a screen."),
        learn("What you know now", "<p>You can use your fingers instead of a mouse, on a touchpad or a touch screen. "
              "If a move does not work, lift your fingers, rest a moment and try again, a little more slowly. Later lessons say click, "
              "and a tap does the same job.</p>",
              remember=["One-finger tap chooses. Two-finger tap, or press and hold, shows more.", "Two fingers scroll on a touchpad.",
                        "Pinch to make smaller, spread to make bigger."]),
    ),
    lesson("meet-the-keyboard", "Meet the Keyboard", "Find the main keys and learn what each one does.",
        learn("Letters, numbers and Space", "<p>The <strong>keyboard</strong> is the set of keys you press to type. A <strong>key</strong> is one "
              "button on it.</p><!--term-->"
              "<p>Letter keys are in the middle. Number keys run along the top. The long bar at the bottom is the <strong>Space bar</strong>. "
              "It puts a gap between words.</p>"
              "<p>Press a key and let go at once. If you hold it down, the same letter can repeat many times.</p>",
              terms=[term("Key", "One button on a keyboard.")],
              image=pic("keyboard-key-map.svg", "A laptop keyboard with letters, numbers, Space, Enter and other main keys labelled.")),
        learn("Enter, Backspace and Delete", "<p><strong>Enter</strong> starts a new line, or says yes to a box on the screen.</p>"
              "<p>The <strong>cursor</strong> is a blinking upright line that shows where your typing will go. Two keys rub things out, "
              "one on each side of it:</p><!--term-->"
              + bullets("<strong>Backspace</strong> removes the letter to the <strong>left</strong> of the cursor.",
                        "<strong>Delete</strong> removes the letter to the <strong>right</strong>."),
              terms=[term("Cursor", "The blinking line that shows where typed letters will appear.")]),
        learn("Capital letters", "<p>Hold <strong>Shift</strong> and press a letter to get a capital. Let go of Shift and you get small letters again. "
              "Shift also gives the top symbol on a key, such as ! above 1.</p>"
              "<p><strong>Caps Lock</strong> is different. Press it once and every letter is a capital until you press it again. "
              "On many keyboards a small light shows that it is on.</p>"
              "<p>A touch keyboard has an arrow key that works as Shift.</p>"),
        learn("Helper keys", table(["Key", "What it does"],
                    ["Tab", "Jumps to the next box on a form"],
                    ["Esc", "Often closes a menu or leaves something"],
                    ["Ctrl", "Works with another key for a quick command, called a <strong>shortcut</strong>"],
                    ["Windows key", "Opens Start, the menu of apps (programs)"],
                    ["Arrow keys", "Move the cursor one step"])
              + "<p>Many laptops have an <strong>Fn</strong> key. It changes what some other keys do, and this differs between makes.</p><!--term-->",
              terms=[term("Shortcut", "Keys pressed together to do a job quickly.")]),
        task("Your turn: capitals and spaces", "<p>Click, or tap, the typing box. Copy each line, then press Enter. Capitals and spaces must match. "
             "On a real keyboard, hold Shift for each capital. The drawn keyboard shows where the keys are.</p>",
             {"lab": "keys", "lines": ["beans and peas", "Tess and Ivan"], "keyboard": True},
             typing("beans and peas", "Tess and Ivan"),
             [check("is", "Both lines are typed exactly as shown", "Copy each line with the same capitals and gaps, then press Enter.", what="done", is_=True)],
             ["Type beans and peas, then press Enter.", "Type Tess and Ivan, then press Enter."],
             "Only the two names start with a capital."),
        task("Your turn: what does each key do?", "<p>Tess wants a key guide to pin above the desk. Click, or tap, a card, then choose its box.</p>",
             {"lab": "match",
              "boxes": [{"id": "rub", "label": "Rubs out"}, {"id": "caps", "label": "Makes capitals"},
                        {"id": "move", "label": "Moves you along"}, {"id": "command", "label": "Menus and shortcuts"}],
              "cards": [{"id": "back", "label": "Backspace", "box": "rub", "why": "Backspace removes the letter to the left of the cursor."},
                        {"id": "del", "label": "Delete", "box": "rub", "why": "Delete removes the letter to the right of the cursor."},
                        {"id": "shift", "label": "Shift", "box": "caps", "why": "Holding Shift gives a capital letter."},
                        {"id": "capslock", "label": "Caps Lock", "box": "caps", "why": "Caps Lock keeps capitals on until you press it again."},
                        {"id": "tab", "label": "Tab", "box": "move", "why": "Tab jumps to the next box."},
                        {"id": "arrows", "label": "Arrow keys", "box": "move", "why": "The arrows move the cursor."},
                        {"id": "ctrl", "label": "Ctrl", "box": "command", "why": "Ctrl works with another key for a shortcut."},
                        {"id": "win", "label": "Windows key", "box": "command", "why": "The Windows key opens the Start menu."},
                        {"id": "esc", "label": "Esc", "box": "command", "why": "Esc often closes a menu."}]},
             [("put", {"card": c, "box": b}) for c, b in [("back", "rub"), ("del", "rub"), ("shift", "caps"), ("capslock", "caps"), ("tab", "move"),
                                                         ("arrows", "move"), ("ctrl", "command"), ("win", "command"), ("esc", "command")]],
             [check("is", "Every key is in the right box", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put Backspace and Delete in Rubs out.", "Put Shift and Caps Lock in Makes capitals.", "Put Tab and Arrow keys in Moves you along.",
              "Put Ctrl, Windows key and Esc in Menus and shortcuts."],
             "Three cards go in the last box."),
        quiz("The cursor is in the middle of a word. Which key removes the letter to its left?",
             ["The Backspace key", "The Delete key", "The Caps Lock key", "The Enter key"],
             "Backspace removes what is before the cursor. Delete removes what comes after it."),
        learn("What you know now", "<p>You know where the main keys are and what they do. Speed comes later, so take your time and look at the keys. "
              "You do not need to remember all of them today. Come back to this lesson whenever a key puzzles you.</p>",
              remember=["Space makes a gap. Enter starts a new line.", "Shift for one capital. Caps Lock stays on.",
                        "Backspace removes left, Delete removes right."]),
    ),
    lesson("type-your-first-note", "Type Your First Note", "Write in Notepad, start new lines and fix mistakes.",
        learn("Open Notepad", "<p><strong>Notepad</strong> is a simple app for writing plain text. An <strong>app</strong> is a program that does a job.</p><!--term-->"
              + steps("Click, or tap, <strong>Start</strong>. On the practice PC it is the four round dots at the bottom.",
                      "Choose <strong>Notepad</strong>. If you cannot see it, type its name in the search box.",
                      "Click, or tap, in the white space and begin typing.")
              + "<p>The blinking <strong>cursor</strong> shows where the letters will go.</p>",
              terms=[term("Notepad", "A simple Windows app for typing plain text.")],
              image=pic("cursor-in-a-note.svg", "A note with a cursor after the last letter, showing where typing appears.")),
        learn("The touch keyboard", "<p>On a Windows touch screen, a <strong>touch keyboard</strong> can open when you tap where text goes. "
              "It is a picture of a keyboard that you type on.</p><!--term-->"
              "<p>You can add its button near the clock. Press and hold the <strong>taskbar</strong> (the bar along the bottom), or right click it. "
              "Choose Taskbar settings and turn on the touch keyboard icon.</p>"
              "<p>Phone keyboards are similar. A separate key shows numbers and symbols.</p>",
              terms=[term("Touch keyboard", "A keyboard drawn on a screen that you type on by tapping.")]),
        learn("Capitals and punctuation", "<p>A sentence starts with a capital letter. So does a name, such as Ivan or Monday.</p>"
              "<p><strong>Punctuation</strong> means marks such as the full stop, comma and question mark. Type the mark straight after the word, "
              "then press Space once.</p><!--term-->"
              "<p>You do not need to press Enter at the end of each line. A long line carries on by itself or runs across the window. "
              "Press Enter when you want a new line.</p>",
              terms=[term("Punctuation", "Marks such as . , ? and ! that make writing clear.")]),
        learn("Fix a mistake, or undo", "<p>To change one word, click, or tap, straight after the wrong letter. Press <strong>Backspace</strong>, "
              "then type the right one. The arrow keys can also move the cursor.</p>"
              "<p><strong>Undo</strong> takes back your last change. In Notepad, open the <strong>Edit</strong> menu and choose Undo. "
              "On a keyboard you can hold <strong>Ctrl</strong> and press <strong>Z</strong>.</p><!--term-->",
              terms=[term("Undo", "Take back the last change you made.", "Ctrl+Z")]),
        task("Your turn: type two sentences", "<p>Click, or tap, the typing box. Copy each sentence exactly and press Enter at the end of each one.</p>",
             {"lab": "keys", "lines": ["The beans need water.", "Can you help on Monday?"], "keyboard": True},
             typing("The beans need water.", "Can you help on Monday?"),
             [check("is", "Both sentences are typed with the right capitals and marks", "Check the capital at the start, the name of the day and the mark at the end.", what="done", is_=True)],
             ["Type The beans need water. and press Enter.", "Type Can you help on Monday? and press Enter."],
             "The question mark needs Shift on most keyboards."),
        task("Your turn: a list for the shed", "<p>Tess needs a list of things to sow. Click, or tap, Start and open Notepad. "
             "Type these three words, each on its own line. Press Enter after the first and the second.</p>"
             "<p><strong>Beans<br>Peas<br>Carrots</strong></p>",
             {}, [("open", {"app": "notepad"}), ("note_type", {"text": "Beans\nPeas\nCarrots"})],
             [check("window", "Notepad is open", "Open Start and choose Notepad.", app="notepad"),
              text_is("The three things to sow are typed", "Type Beans, Peas and Carrots, with nothing else in the note.", "Beans\nPeas\nCarrots")],
             ["Open Start.", "Choose Notepad.", "Type Beans and press Enter.", "Type Peas and press Enter.", "Type Carrots."],
             "One word on each line."),
        task("Your turn: fix Ivan's reminder", "<p>Ivan typed this note in a hurry and it has three spelling mistakes. Click, or tap, in the note "
             "and fix them so that it reads: <strong>Water the beans on Monday.</strong></p>",
             {**note_open("Documents/Reminder.txt"), "files": {"Documents/Reminder.txt": "Waterr the beens on Munday."}},
             [("note_type", {"text": "Water the beans on Monday."})],
             [text_is("The reminder is spelt correctly", "Compare each word with the sentence in the task. Fix one mistake at a time.", "Water the beans on Monday.")],
             ["Remove the extra r in the first word.", "Change beens to beans.", "Change Munday to Monday."],
             "One word has a letter too many. Two have a wrong letter."),
        task("Your turn: bring it back", "<p>Tess's open day note is on the screen. Click, or tap, in it, remove some of the words on purpose, "
             "then get them back with <strong>Undo</strong> from the Edit menu.</p>",
             note_open("Documents/Garden/Open day.txt"),
             [("note_type", {"text": "Open day\n"}), ("undo", {})],
             [check("did", "You changed the note", "Click in the note and rub out a word with Backspace.", act="note_type"),
              check("did", "You used Undo", "Open the Edit menu at the top of Notepad and choose Undo.", act="undo"),
              text_is("All the words of the note are back", "Choose Undo again until the note looks as it did at first.", "Open day\nSunday at 2 pm\nTea, cake and seeds\n")
              | {"given": True}],
             ["Click at the end of the note.", "Press Backspace several times.", "Open Edit and choose Undo until the words return."],
             "If some letters are still missing, use Undo again."),
        quiz("You have rubbed out a whole line by mistake. What is the quickest way to get it back?",
             ["Use Undo, or hold Ctrl and press Z", "Press the Enter key two or three times", "Press Caps Lock and type the line again", "Close Notepad and then open it once more"],
             "Undo takes back your last change. Closing Notepad could lose your writing."),
        learn("What you know now", "<p>You can write a short note and put mistakes right. Saving a note, so that it is kept, comes in Section 5. "
              "Until then, try writing a few lines of your own about something you like. Do not use private details.</p>",
              remember=["The cursor shows where typing goes.", "Capital at the start, mark at the end.", "Undo, or Ctrl+Z, takes back a change."]),
    ),
    lesson("mouse-or-keyboard-trouble", "Something Went Wrong?", "Fix common mouse, touchpad and keyboard problems.",
        learn("The mouse does nothing", "<p>If the pointer will not move, check these, one at a time.</p>"
              + bullets("Is the cable or USB plug pushed fully in? Use dry hands.", "Try a different USB port.",
                        "For a wireless mouse (one with no cable), change or charge the battery.", "Look under the mouse for an on and off switch.")
              + "<p>A laptop touchpad can still work while you sort out the mouse.</p>",
              image=pic("dead-mouse-checks.svg", "Checks for a mouse that does nothing: plug, another port, battery and switch.")),
        learn("The touchpad does nothing", "<p>A touchpad can be turned off by accident. Plug in a mouse, then open <strong>Start</strong>, "
              "<strong>Settings</strong>, <strong>Bluetooth &amp; devices</strong> and <strong>Touchpad</strong>. Check that it is on.</p>"
              "<p>If your laptop has a touch screen, you can tap your way there instead.</p>"
              "<p>Many laptops also turn the touchpad off with <strong>Fn</strong> and another key. Look for a small touchpad symbol.</p>"),
        learn("Typing goes wrong", wrong("<strong>Every letter is a capital:</strong> press Caps Lock once.",
                                         "<strong>Nothing appears, or it goes elsewhere:</strong> click, or tap, inside the box where you want to type.",
                                         "<strong>Number pad keys do not type numbers:</strong> press Num Lock. The number pad is the block of numbers at the right. Not every keyboard has one.",
                                         "<strong>Wrong letters or symbols:</strong> hold the Windows key and press Space to change the keyboard layout (which letter each key types). "
                                         "If nothing happens, only one layout is installed.")),
        learn("A Sticky Keys box", "<p>A box may appear about <strong>Sticky Keys</strong>. This helper lets you press shortcut keys one at a time, "
              "not all together. Some people need it.</p><!--term-->"
              "<p>Pressing <strong>Shift five times</strong> turns it on or off. If you do not want it, choose <strong>No</strong> in the box. "
              "You can also switch it off in Settings, under <strong>Accessibility</strong> and then <strong>Keyboard</strong>. "
              "Accessibility means features that make a PC easier for people to use.</p>",
              terms=[term("Sticky Keys", "A helper that lets you press shortcut keys one after another.")]),
        task("Fault 1: what should Tess try?", "<p>Friends at the garden have all sorts of trouble. Click, or tap, a card, then choose the first thing to try.</p>",
             {"lab": "match",
              "boxes": [{"id": "plug", "label": "Check the plug or battery"}, {"id": "key", "label": "Press one key once"},
                        {"id": "inside", "label": "Click or tap in the box"}, {"id": "settings", "label": "Look in Settings"}],
              "cards": [{"id": "usb", "label": "A USB mouse has stopped", "box": "plug", "why": "A loose plug is a common cause."},
                        {"id": "wireless", "label": "A wireless mouse has stopped", "box": "plug", "why": "Its battery may be flat or its switch off."},
                        {"id": "caps", "label": "EVERY LETTER IS A CAPITAL", "box": "key", "why": "Press Caps Lock once."},
                        {"id": "num", "label": "The number pad types no numbers", "box": "key", "why": "Press Num Lock once."},
                        {"id": "nowhere", "label": "Typing does not appear", "box": "inside", "why": "Choose the box first, so the cursor is in it."},
                        {"id": "pad", "label": "The touchpad was turned off", "box": "settings", "why": "Turn it on again under Bluetooth and devices."}]},
             [("put", {"card": c, "box": b}) for c, b in [("usb", "plug"), ("wireless", "plug"), ("caps", "key"), ("num", "key"),
                                                         ("nowhere", "inside"), ("pad", "settings")]],
             [check("is", "Each problem has a first thing to try", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put both stopped mice in Check the plug or battery.", "Put the capitals and number pad cards in Press one key once.",
              "Put Typing does not appear in Click or tap in the box.", "Put the touchpad card in Look in Settings."],
             "Think about whether it is power, one key, the cursor or a setting."),
        task("Fault 2: stuck in capitals", "<p>Tess's message came out as BEANS NEED WATER. Click, or tap, the typing box and type it properly, with one capital "
             "at the start and a full stop. On a real keyboard, press Caps Lock once first. On a touch keyboard, check that the Shift arrow is not locked on.</p>",
             {"lab": "keys", "lines": ["Beans need water."], "keyboard": True},
             typing("Beans need water."),
             [check("is", "The message has one capital at the start, not all capitals", "Turn Caps Lock off, then use Shift for the first letter only.", what="done", is_=True)],
             ["Press Caps Lock if it is on.", "Type Beans need water.", "Press Enter."],
             "If small letters come out as capitals, press Caps Lock."),
        task("Fault 3: the buttons are swapped", "<p>Ivan borrowed the PC and left the mouse set for left-handed use. Now Tess, who is right-handed, "
             "gets a menu with every click. Click, or tap, <strong>Start</strong> and open Settings. Choose Bluetooth &amp; devices, then Mouse, and set "
             "the primary button back to <strong>Left</strong>.</p><p>On a real PC in this state, the other button does the choosing until you fix it.</p>",
             {"set": {"mouse_main": "right"}},
             [("open", {"app": "settings", "page": "bluetooth/mouse"}), ("set", {"key": "mouse_main", "value": "left"})],
             [check("is", "The left button is the main one again", "Look for Primary mouse button on the Mouse page and choose Left.", what="set.mouse_main", is_="left")],
             ["Open Start.", "Choose Settings.", "Choose Bluetooth & devices.", "Choose Mouse.", "Set Primary mouse button to Left."],
             "The setting is on the Mouse page."),
        task("Fault 4: Sticky Keys is on", "<p>Tess pressed Shift many times and said yes to a box by mistake. Click, or tap, <strong>Start</strong> "
             "and open Settings. Choose Accessibility, then Keyboard, and turn Sticky Keys off.</p>",
             {"set": {"sticky": True}},
             [("open", {"app": "settings", "page": "accessibility/keyboard"}), ("set", {"key": "sticky", "value": False})],
             [check("is", "Sticky Keys is off", "Find the Sticky keys switch on the Keyboard page under Accessibility.", what="set.sticky", is_=False)],
             ["Open Start.", "Choose Settings.", "Choose Accessibility.", "Choose Keyboard.", "Turn Sticky keys off."],
             "Look under Accessibility, not under Bluetooth & devices."),
        quiz("Tess presses the number pad keys but no numbers appear. What should Tess try first?",
             ["Press the Num Lock key once", "Press the Caps Lock key once", "Hold down the Shift key hard", "Plug in a second keyboard"],
             "Num Lock turns the number pad's numbers on and off. Some keyboards have no number pad."),
        learn("What you know now", "<p>Most mouse and keyboard problems have a small cause. Check one thing, then try again. If it still fails, ask someone for help. "
              "Tell them what happened, what you were doing and what you have already tried. That saves time.</p>",
              remember=["Dead mouse: plug, port, battery, switch.", "All capitals: Caps Lock. No numbers: Num Lock.",
                        "Click or tap in the box before you type."]),
    ),
    lesson("computer-section-3-quiz-and-project", "Section 3 Quiz and Project", "Check what you know, then type a notice for the garden.",
        quiz("What does a right click, or a press and hold, usually do?",
             ["It opens a menu of extra actions", "It opens the item straight away", "It moves the page further down", "It removes the item from the PC"],
             "The menu lists things you can do with the item. Nothing happens until you choose one."),
        quiz("On a laptop, how do you usually scroll with the touchpad?",
             ["Slide two fingers up or down", "Tap once with three fingers", "Press hard with your thumb", "Draw a circle with one finger"],
             "Two fingers sliding together move the page on most laptops."),
        quiz("What does the turning circle pointer mean?",
             ["The PC is busy, so wait a moment", "You can type some text at that spot", "You are pointing at a link to follow", "The mouse needs a new battery soon"],
             "Give the PC time to finish. Clicking again and again can make things slower."),
        quiz("What is the difference between Shift and Caps Lock?",
             ["Shift works while held, Caps Lock stays on", "Shift stays on, Caps Lock works while held", "Shift makes gaps, Caps Lock makes new lines", "Shift removes left, Caps Lock removes right"],
             "Use Shift for one capital. Caps Lock keeps capitals on until you press it again."),
        quiz("You start to type but no words appear in your note. What should you check first?",
             ["That you clicked or tapped inside the note", "That the speakers are turned up loud enough", "That the printer has some paper in its tray", "That the screen has been wiped with a cloth"],
             "Typing goes to the place with the cursor, so choose the note first."),
        task("Project: seed labels", "<p>Tess is labelling seed trays. Click, or tap, the typing box, copy each label exactly, and press Enter after each.</p>",
             {"lab": "keys", "lines": ["Tray 1: Peas", "Tray 2: Basil", "Sow on Friday!"], "keyboard": True},
             typing("Tray 1: Peas", "Tray 2: Basil", "Sow on Friday!"),
             [check("is", "All three labels are typed", "Copy the capitals, numbers and marks, and press Enter after each label.", what="done", is_=True)],
             ["Type Tray 1: Peas and press Enter.", "Type Tray 2: Basil and press Enter.", "Type Sow on Friday! and press Enter."],
             "The colon and the exclamation mark both need Shift on most keyboards.", project=True),
        task("Project: the open day notice", "<p>Tess needs a notice for the gate. Click, or tap, <strong>Start</strong> and open Notepad. "
             "Type these three lines, pressing Enter after the first and the second. Fix any mistakes before you finish.</p>"
             "<p><strong>Seed swap<br>Saturday at 10 am<br>Everyone is welcome.</strong></p>",
             {}, [("open", {"app": "notepad"}), ("note_type", {"text": "Seed swap\nSaturday at 10 am\nEveryone is welcome."})],
             [check("window", "Notepad is open", "Open Start and choose Notepad.", app="notepad"),
              text_is("The notice is typed correctly", "Compare your words, numbers and full stop with the notice in the task.",
                      "Seed swap\nSaturday at 10 am\nEveryone is welcome.")],
             ["Open Start and choose Notepad.", "Type Seed swap and press Enter.", "Type Saturday at 10 am and press Enter.", "Type Everyone is welcome."],
             "Check the spaces around 10 and the full stop at the end.", project=True),
        learn("What you know now", "<p>You can point, tap, scroll and type, and you know what to try when something stops working. Well done. "
              "Practise a little each day and your hands will learn where things are. "
              "Short, regular practice works better than one long session.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with keyboard shortcuts and mouse settings.</p>",
              remember=["Click to choose, right click or press and hold for a menu.", "Tap and two-finger moves work on touchpads.",
                        "Shift for capitals, Backspace to fix, Undo to take back."]),
    ),
]

if __name__ == "__main__":
    write(3, L)
