# Source of content/logo-course/course.json and section-1.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/course.json and section-1.json (Logo Course, Section 1: Meet the Turtle)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course"
ROOT.mkdir(parents=True, exist_ok=True)


def img(name, alt):
    return {"src": f"logo-course/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the same line as the dotted outline", fail="Your drawing does not match the dotted outline yet. Check your numbers."):
    return {"type": "shape", "label": label, "fail": fail}


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


course = {
    "title": "Logo Basic: Draw with Logo",
    "page_title": "Learn Logo: Free Turtle Drawing Course for Kids and Beginners",
    "intro": "Learn to code by drawing. In Logo you type simple commands, and a turtle walks across the screen and draws lines as it goes. "
             "Each lesson teaches one new idea in short steps, with quick quizzes and small drawing tasks. Start with straight lines, "
             "and finish with stars, spirals and patterns of your own.",
    "description": "A free Logo turtle course for beginners of all ages, from young children to adults. Learn FD, BK, RT, LT, pen colours, "
                   "REPEAT and procedures, then draw stars, spirals and patterns. Includes a drawing editor, quizzes and tasks.",
    "level": "Beginner",
    "teaches": "Logo turtle graphics: moving and turning the turtle, the pen, colours, REPEAT, procedures, coordinates, variables and patterns",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps. Click <strong>Try it</strong> to open an example and watch the turtle draw it.",
        "<strong>Check:</strong> answer quick quiz questions, guess what a drawing will look like before you run it, and fill in the gaps in code.",
        "<strong>Draw:</strong> write your own code in the editor and press <strong>▶ Run</strong> to watch the turtle draw. In early tasks, "
        "dotted lines show the drawing to make. <strong>Submit</strong> checks your drawing, and the yellow <strong>Fix this</strong> box explains any mistake and its line.",
        "<strong>Save:</strong> your progress and your code are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). "
        "<strong>Save</strong> downloads your code as a text file, <strong>Upload</strong> opens it again, and <strong>Save picture</strong> keeps your drawing as an image."
    ],
    "sections": [
        {"number": 1, "title": "Meet the Turtle", "file": "section-1.json",
         "summary": "Meet the turtle and the drawing area. Move the turtle forward and back with FD and BK, start again with CS, go home with HOME, and run commands one after another."},
        {"number": 2, "title": "Turning", "file": "section-2.json",
         "summary": "Turn the turtle with RT and LT. Learn about degrees and full, half and quarter turns, then draw squares, rectangles, triangles and a house."},
        {"number": 3, "title": "The Pen",
         "summary": "Lift the pen to move without drawing, choose pen colours and sizes, hide the turtle, and fill shapes with colour."},
        {"number": 4, "title": "REPEAT",
         "summary": "Save typing with REPEAT. Draw any shape with the same sides, make circles, and put one REPEAT inside another to make patterns."},
        {"number": 5, "title": "Procedures",
         "summary": "Teach the turtle new words with TO and END. Use your own commands again and again, and give them inputs to change their size."},
        {"number": 6, "title": "Moving Around the Screen",
         "summary": "Use x and y to jump to any place on the screen, point the turtle any way you like, write words, and colour the background."},
        {"number": 7, "title": "Numbers, Variables and Random",
         "summary": "Do maths in your commands, keep numbers in variables, count with REPCOUNT, and let RANDOM choose colours and places for you."},
        {"number": 8, "title": "Fancy Shapes Studio",
         "summary": "Use everything you have learned to draw stars, flowers, spirals, spirograph patterns, snowflakes and a fractal tree, then make your own art."},
    ],
}

L1 = {
    "id": "meet-the-turtle",
    "title": "Meet the Turtle",
    "summary": "Find out what Logo is, meet the turtle that draws, and give your first command with FD.",
    "steps": [
        {"type": "learn", "title": "What is Logo?",
         "html": "<p>Logo is a way to talk to a computer. You type short words, and a turtle on the screen does what they say.</p>"
                 "<!--term--><p>As the turtle walks, it draws a line behind it, like a pen on paper.</p><!--term-->"
                 + grownup("<p>Logo was made in the late 1960s by Wally Feurzeig, Seymour Papert and Cynthia Solomon, as a programming language "
                           "for children. A few years later, the first turtle was a small robot that rolled across the floor and drew with a real pen. "
                           "The commands in this course work in most versions of Logo, such as UCBLogo and FMSLogo.</p>"),
         "image": img("logo-screen-parts.svg", "How Logo works in three steps. 1: type commands in the code box, such as FD 100 and BK 50. "
                      "2: press the Run button. 3: the turtle draws on the drawing area, which is like a sheet of paper."),
         "code": ["FD 100"],
         "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>▶ Run</strong>.</li><li>Watch the turtle walk up and draw a line.</li></ul>",
         "terms": [
             {"word": "Logo", "say": "A coding language where you give a turtle commands, and it draws.", "eg": "FD 100", "mark": "FD 100"},
             {"word": "Command", "say": "One word that tells the turtle what to do. Most commands need a number too.", "eg": "FD 100", "mark": "FD"},
         ],
         "cheat": [{"code": "FD 100", "say": "Moves the turtle forward 100 steps and draws a line."}]},
        {"type": "learn", "title": "Where the turtle starts",
         "html": "<p>The turtle always starts in the <strong>middle</strong> of the drawing area.</p><p>It starts facing <strong>up</strong>, to the top of the screen. "
                 "Look at its head to see which way it faces.</p><!--term--><p>The dot on its shell shows the pen. When the dot is filled in, the pen is down, so the turtle draws.</p>",
         "image": img("logo-turtle-start.svg", "The turtle in the middle of the drawing area, facing up. This place is called HOME. The pen is down, so the turtle draws as it moves."),
         "code": ["FD 150"],
         "after": "<ul><li>Try it. The line goes up, because the turtle faces up.</li></ul>",
         "terms": [
             {"word": "Home", "say": "The middle of the drawing area, where the turtle starts.", "eg": "HOME", "mark": "HOME"},
         ]},
        {"type": "quiz", "ask": "Where does the turtle start?",
         "options": ["In the middle, facing up", "In the top left corner, facing right", "At the bottom, facing up", "In the middle, facing down"],
         "answer": 0, "explain": "The turtle always starts in the middle of the drawing area, facing up to the top of the screen."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 80"],
         "options": ["A line going up from the middle", "A line going down from the middle", "A line going to the right", "Nothing at all"],
         "answer": 0, "explain": "The turtle faces up, so FD 80 moves it 80 steps up and draws a line."},
        {"type": "learn", "title": "Run your code",
         "html": "<p>Your code does nothing until you press <strong>▶ Run</strong>. Then the turtle follows your commands.</p>"
                 "<ul><li>Use <strong>Speed</strong> under the drawing to make the turtle slower or faster.</li>"
                 "<li><strong>Slow</strong> is good for watching every step.</li>"
                 "<li>Every time you press Run, the turtle starts again on clean paper.</li></ul>",
         "code": ["FD 200"],
         "after": "<ul><li>Try it. Set Speed to Slow, then press ▶ Run again.</li></ul>",
         "remember": ["Commands tell the turtle what to do.", "The turtle starts in the middle, facing up.", "Press <strong>▶ Run</strong> to see the turtle draw."]},
        {"type": "fill", "ask": "Make the turtle draw a line 100 steps long.", "code": ["[[FD]] [[100]]"], "extra": ["BK", "10"],
         "explain": "FD moves the turtle forward, and 100 is how many steps."},
        {"type": "code", "title": "Spot the bug: a spelling mistake",
         "html": "<p>This code should draw a line up, but the turtle does not move. Press ▶ Run, read the yellow box, then fix the mistake.</p>",
         "starter": ["FORWAD 120"], "trace": ["FD 120"],
         "hint": "Check the spelling of FORWARD. You can also use the short name, FD.",
         "checks": [VALID, shape()],
         "solution": ["FORWARD 120"]},
        {"type": "code", "title": "Your turn: a tall line",
         "html": "<p>Make the turtle draw a line <strong>150 steps</strong> long, going up. Draw over the dotted line.</p>",
         "starter": [""], "trace": ["FD 150"],
         "hint": "Type FD, a space, then the number of steps.",
         "checks": [VALID, shape("Draws a line 150 steps long, going up", "Your line is not the same as the dotted line. Use FD with the number 150.")],
         "solution": ["FD 150"]},
    ],
}

L2 = {
    "id": "forward-and-back",
    "title": "Forward and Back",
    "summary": "Move the turtle forward with FD and back with BK, use the number to choose how far it goes, and learn the long and short names.",
    "steps": [
        {"type": "learn", "title": "FORWARD",
         "html": "<p><code>FORWARD</code> moves the turtle forward, the way its head points.</p><!--term--><p>The number after it says how far to go. "
                 "A bigger number makes a longer line.</p><!--term-->",
         "image": img("logo-steps.svg", "FD 25, FD 50, FD 100 and FD 200 draw longer and longer lines. Bigger number, longer line."),
         "code": ["FORWARD 100"],
         "after": "<ul><li>Try it, then change 100 to 50 and run it again.</li><li>Which line is longer?</li></ul>",
         "terms": [
             {"word": "FORWARD (FD)", "say": "Moves the turtle forward the way it faces.", "eg": "FD 100", "mark": "FD"},
             {"word": "Step", "say": "How the turtle measures. FD 10 is a short walk, FD 200 is a long one.", "eg": "FD 50", "mark": "50"},
         ],
         "cheat": [{"code": "FORWARD 100", "say": "The long name of FD. Moves forward 100 steps."}]},
        {"type": "learn", "title": "BACK",
         "html": "<p><code>BACK</code> moves the turtle backwards, like walking back without turning round.</p><!--term-->"
                 "<p>The turtle still faces the same way. It draws as it goes back too.</p>",
         "image": img("logo-forward-back.svg", "Left: FD 100 moves the turtle 100 steps forward and draws a line. Right: BK 50 moves the turtle 50 steps back, still facing up."),
         "code": ["FD 100", "BK 40"],
         "after": "<ul><li>Try it. The turtle goes up 100, then back down 40.</li><li>It ends 60 steps above the middle.</li></ul>",
         "terms": [{"word": "BACK (BK)", "say": "Moves the turtle backwards. It does not turn round.", "eg": "BK 40", "mark": "BK"}],
         "cheat": [{"code": "BK 40", "say": "Moves the turtle back 40 steps. BACK is the long name."}]},
        {"type": "learn", "title": "Long names and short names",
         "html": "<p>Most Logo commands have a long name and a short name. They do the same thing.</p>"
                 "<ul><li><code>FORWARD</code> or <code>FD</code></li><li><code>BACK</code> or <code>BK</code></li></ul>"
                 "<p>You can use small letters or capital letters. <code>fd 50</code> works the same as <code>FD 50</code>.</p>",
         "image": img("logo-names.svg", "Long and short names: FORWARD is FD, BACK is BK, CLEARSCREEN is CS. HOME has no short name. Small or capital letters both work."),
         "code": ["forward 60", "BK 30", "fd 90"]},
        {"type": "learn", "title": "Spaces matter",
         "html": "<p>Always put a space between the command and its number.</p><p>Without the space, Logo reads them as one long word that it does not know.</p>",
         "image": img("logo-spaces.svg", "Right: FD 50, with a space between the command and the number. Wrong: FD50, which Logo reads as one word."),
         "code": ["FD 70", "BK 70"],
         "remember": ["<strong>FD</strong> moves forward. <strong>BK</strong> moves back.", "The number is how many steps.",
                      "Put a space before the number: <code>FD 50</code>, not <code>FD50</code>."]},
        {"type": "quiz", "ask": "Which command moves the turtle back 30 steps?",
         "options": ["BK 30", "FD 30", "BACK30", "BK"], "answer": 0,
         "explain": "BK 30 moves the turtle back 30 steps. BACK30 has no space, and BK on its own has no number."},
        {"type": "quiz", "predict": True, "ask": "Predict what happens. Choose your answer, then run it to check.", "code": ["FD 100", "BK 100"],
         "options": ["One line, and the turtle ends back in the middle", "Two lines side by side", "One line 200 steps long", "Nothing is drawn"],
         "answer": 0, "explain": "The turtle goes up 100 steps, then back 100 steps on the same line. It ends where it started."},
        {"type": "quiz", "ask": "BK turns the turtle round so it faces down.", "options": ["True", "False"], "answer": 1,
         "explain": "False. BK moves the turtle backwards, but it keeps facing the same way."},
        {"type": "fill", "ask": "Move the turtle back 50 steps.", "code": ["FD 120", "[[BK]] 50"], "extra": ["FD", "HOME"],
         "explain": "BK moves the turtle backwards."},
        {"type": "code", "title": "Spot the bug: a missing space",
         "html": "<p>This code should draw a line up 120 steps, then move back 60. Press ▶ Run, read the yellow box, then fix line 2.</p>",
         "starter": ["FD 120", "BK60"], "trace": ["FD 120"],
         "hint": "Put a space between BK and 60.",
         "checks": [VALID, shape(),
                    {"type": "ends_at", "x": 0, "y": 60, "label": "The turtle stops 60 steps up", "fail": "The turtle should end 60 steps above the middle. Use BK 60 after FD 120."}],
         "solution": ["FD 120", "BK 60"]},
        {"type": "code", "title": "Your turn: up and back",
         "html": "<p>Draw a line <strong>200 steps</strong> long, going up. Then move the turtle back so it stops <strong>half way</strong>, 100 steps up.</p>",
         "starter": [""], "trace": ["FD 200"],
         "hint": "Use FD 200 first. Half of 200 is 100, so go back 100 steps.",
         "checks": [VALID, shape("Draws a line 200 steps long", "Your line is not the same as the dotted line. Start with FD 200."),
                    {"type": "code_has", "pattern": "\\b(BK|BACK)\\b", "label": "Uses BK", "fail": "Use BK to move the turtle back."},
                    {"type": "ends_at", "x": 0, "y": 100, "label": "The turtle stops half way, 100 steps up", "fail": "The turtle should stop half way up the line. How far back is half of 200?"}],
         "solution": ["FD 200", "BK 100"]},
    ],
}

L3 = {
    "id": "clear-and-home",
    "title": "Clear the Screen and Go Home",
    "summary": "Wipe the drawing and start again with CS, and send the turtle back to the middle with HOME.",
    "steps": [
        {"type": "learn", "title": "Start again with CS",
         "html": "<p><code>CLEARSCREEN</code> wipes the paper clean. The turtle goes back to the middle and faces up.</p><!--term-->"
                 "<p>It needs no number. Anything drawn before <code>CS</code> is gone.</p>",
         "image": img("logo-clear-home.svg", "Left: CS wipes the drawing and sends the turtle home. Right: HOME sends the turtle home and keeps the drawing."),
         "code": ["FD 100", "CS", "FD 50"],
         "after": "<ul><li>Try it on Slow speed.</li><li>The first line disappears. Only the short line is left.</li></ul>",
         "terms": [{"word": "CLEARSCREEN (CS)", "say": "Wipes the drawing and sends the turtle home, facing up.", "eg": "CS", "mark": "CS"}],
         "cheat": [{"code": "CS", "say": "Wipes the drawing. The turtle goes back to the middle, facing up."}]},
        {"type": "learn", "title": "Go home with HOME",
         "html": "<p><code>HOME</code> sends the turtle back to the middle, facing up. It does <strong>not</strong> wipe the drawing.</p><!--term-->"
                 "<p>The pen is still down, so the turtle draws a line on its way home.</p>",
         "code": ["FD 150", "HOME"],
         "after": "<ul><li>Try it. The turtle walks up, then goes straight back to the middle.</li><li>The line stays.</li></ul>",
         "terms": [{"word": "HOME", "say": "Sends the turtle back to the middle, facing up. The drawing stays.", "eg": "HOME", "mark": "HOME"}],
         "cheat": [{"code": "HOME", "say": "Sends the turtle back to the middle, facing up. Keeps the drawing."}],
         "remember": ["<strong>CS</strong> wipes the drawing and sends the turtle home.", "<strong>HOME</strong> sends the turtle home and keeps the drawing.",
                      "CS and HOME need no number."]},
        {"type": "quiz", "ask": "What is the difference between CS and HOME?",
         "options": ["CS wipes the drawing, but HOME keeps it", "HOME wipes the drawing, but CS keeps it", "They both wipe the drawing", "CS needs a number, but HOME does not"],
         "answer": 0, "explain": "Both send the turtle back to the middle. Only CS wipes the drawing."},
        {"type": "quiz", "predict": True, "ask": "Predict what is left on the screen. Choose your answer, then run it to check.", "code": ["FD 100", "CS", "FD 40"],
         "options": ["One line 40 steps long", "One line 140 steps long", "Two lines, 100 and 40 steps long", "Nothing at all"],
         "answer": 0, "explain": "CS wipes away the line of 100. Then FD 40 draws a new, short line."},
        {"type": "quiz", "ask": "Which command takes the turtle home and keeps the drawing?",
         "options": ["HOME", "CS", "BK", "FD 0"], "answer": 0, "explain": "HOME sends the turtle to the middle and the drawing stays. CS would wipe it."},
        {"type": "fill", "ask": "Send the turtle back to the middle and keep the line.", "code": ["FD 90", "[[HOME]]"], "extra": ["CS", "BK"],
         "explain": "HOME takes the turtle back to the middle and keeps the line."},
        {"type": "code", "title": "Spot the bug: HOME needs no number",
         "html": "<p>This code should draw a line, then send the turtle home. Press ▶ Run, read the yellow box, then fix line 2.</p>",
         "starter": ["FD 140", "HOME 0"], "trace": ["FD 140"],
         "hint": "HOME needs no number after it. Take the 0 away.",
         "checks": [VALID, shape(),
                    {"type": "ends_at", "x": 0, "y": 0, "heading": 0, "label": "The turtle is back home", "fail": "End the code with HOME, so the turtle goes back to the middle."}],
         "solution": ["FD 140", "HOME"]},
        {"type": "code", "title": "Your turn: try again",
         "html": "<p>Draw a line <strong>60 steps</strong> long. Then wipe it away with <code>CS</code>, and draw a line <strong>180 steps</strong> long instead.</p>",
         "starter": [""], "trace": ["FD 180"],
         "hint": "Three lines: FD 60, then CS, then FD 180.",
         "checks": [VALID,
                    {"type": "code_has", "pattern": "\\b(FD|FORWARD)\\s+60\\b", "label": "Draws a line 60 steps long first", "fail": "Start with FD 60."},
                    {"type": "code_has", "pattern": "\\b(CS|CLEARSCREEN)\\b", "label": "Uses CS to wipe the drawing", "fail": "Use CS to wipe away the first line."},
                    shape("Only the line of 180 steps is left", "At the end, only a line 180 steps long should be left. Use CS, then FD 180.")],
         "solution": ["FD 60", "CS", "FD 180"]},
    ],
}

L4 = {
    "id": "commands-in-a-row",
    "title": "Commands in a Row",
    "summary": "Write programs with several commands, see how Logo runs them in order, and put more than one command on a line.",
    "steps": [
        {"type": "learn", "title": "One at a time, in order",
         "html": "<p>A program can have lots of commands. Logo runs them one at a time, from the top line to the bottom line.</p><!--term-->",
         "image": img("logo-in-order.svg", "Logo runs FD 100, then BK 40, then FD 80, one at a time from the top line. The turtle goes up, back a little, then up again."),
         "code": ["FD 100", "BK 40", "FD 80"],
         "after": "<ul><li>Try it on Slow speed and follow each line.</li><li>The turtle ends 140 steps up: 100 take away 40, add 80.</li></ul>",
         "terms": [{"word": "Program", "say": "A list of commands that the computer follows in order.", "eg": "FD 100 BK 40", "mark": "FD 100 BK 40"}]},
        {"type": "learn", "title": "More than one command on a line",
         "html": "<p>You can put several commands on one line. Put a space between them.</p>"
                 "<p>These two programs do exactly the same thing. One command on each line is easier to read.</p>",
         "code": ["FD 100 BK 40 FD 80"],
         "after": "<ul><li>Try it. The drawing is the same as before.</li></ul>",
         "cheat": [{"code": "FD 100 BK 40", "say": "Two commands on one line, with a space between them."}]},
        {"type": "learn", "title": "Lines join up",
         "html": "<p>When the turtle keeps going the same way, the lines join up.</p><p><code>FD 50</code> then <code>FD 50</code> makes one line 100 steps long.</p>",
         "code": ["FD 50", "FD 50"],
         "remember": ["Logo runs commands in order, from the top.", "You can put more than one command on a line, with spaces between.",
                      "<code>FD 50</code> twice makes one line 100 steps long."]},
        {"type": "quiz", "ask": "How far up is the turtle after FD 50 FD 50 BK 30?",
         "options": ["70 steps", "130 steps", "50 steps", "30 steps"], "answer": 0,
         "explain": "50 add 50 is 100, then back 30 is 70."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["FD 60 FD 60 FD 60"],
         "options": ["One line 180 steps long", "Three lines side by side", "One line 60 steps long", "Nothing, because it is all on one line"],
         "answer": 0, "explain": "The three lines join up. 60 add 60 add 60 is 180 steps."},
        {"type": "quiz", "ask": "FD 100 BK 40 on one line does the same as FD 100 and BK 40 on two lines.",
         "options": ["True", "False"], "answer": 0, "explain": "True. Logo runs the commands in the same order either way."},
        {"type": "fill", "ask": "Use FD 50 three times to make a line 150 steps long.", "code": ["FD 50 [[FD]] 50 [[FD]] 50"], "extra": ["BK", "HOME"],
         "explain": "Three lines of 50 join up to make 150 steps."},
        {"type": "code", "title": "Spot the bug: a missing number",
         "html": "<p>This code should draw a line 150 steps long. Press ▶ Run, read the yellow box, then fix line 1.</p>",
         "starter": ["FD 50 FD", "FD 50"], "trace": ["FD 150"],
         "hint": "Every FD needs a number. Add 50 after the second FD on line 1.",
         "checks": [VALID, shape()],
         "solution": ["FD 50 FD 50", "FD 50"]},
        {"type": "code", "title": "Your turn: build a tower",
         "html": "<p>Build a tower <strong>200 steps</strong> tall from blocks. Each block is <code>FD 50</code>. Use <code>FD 50</code> at least four times.</p>",
         "starter": [""], "trace": ["FD 200"],
         "hint": "How many blocks of 50 make 200? Write FD 50 that many times.",
         "checks": [VALID,
                    {"type": "code_has", "pattern": "\\b(FD|FORWARD)\\s+50\\b", "min": 4, "label": "Uses FD 50 at least four times", "fail": "Build the tower from blocks: write FD 50 at least four times."},
                    shape("The tower is 200 steps tall", "Your tower is not the same as the dotted line. It should be 200 steps tall.")],
         "solution": ["FD 50", "FD 50", "FD 50", "FD 50"]},
    ],
}

L5 = {
    "id": "section-1-quiz-and-project",
    "title": "Section 1 Quiz and Project",
    "summary": "Check what you know about FD, BK, CS and HOME, then use them all in the rocket launch project.",
    "steps": [
        {"type": "learn", "title": "Section 1 review",
         "html": "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project: a rocket launch.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "What does FD stand for?", "options": ["FORWARD", "FAST DRAW", "FIND", "FRONT DOOR"], "answer": 0,
         "explain": "FD is the short name for FORWARD."},
        {"type": "quiz", "ask": "Which command is written correctly?", "options": ["FD 50", "FD50", "F D 50", "FD, 50"], "answer": 0,
         "explain": "A command, then a space, then the number. Logo does not use commas."},
        {"type": "quiz", "ask": "After FD 100 BK 100, where is the turtle?",
         "options": ["Back in the middle", "100 steps up", "200 steps up", "100 steps down"], "answer": 0,
         "explain": "It goes up 100 and back 100, so it ends where it started."},
        {"type": "quiz", "ask": "Which command wipes the drawing?", "options": ["CS", "HOME", "BK", "FD 0"], "answer": 0,
         "explain": "CS (CLEARSCREEN) wipes the drawing. HOME keeps it."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": ["FD 120", "HOME", "FD 40"],
         "options": ["One line 120 steps long, with the turtle 40 steps up", "One line 160 steps long", "Two lines side by side", "Only a line 40 steps long"],
         "answer": 0, "explain": "HOME keeps the line of 120. The turtle goes home, then walks 40 steps up the same line."},
        {"type": "quiz", "ask": "Small and capital letters both work: fd 50 is the same as FD 50.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Logo does not mind small or capital letters in commands."},
        {"type": "fill", "ask": "Wipe the paper, then draw a line 70 steps long.", "code": ["[[CS]]", "FD 70"], "extra": ["HOME", "BK"],
         "explain": "CS wipes the paper first."},
        {"type": "fill", "ask": "Draw a line, then walk back to the middle without using HOME.", "code": ["FD 100", "[[BK]] [[100]]"], "extra": ["FD", "50"],
         "explain": "Going back the same number of steps takes the turtle back to the middle."},
        {"type": "code", "title": "Project: rocket launch", "project": True,
         "html": "<p>The turtle is a rocket. Write a program for its flight:</p><ol><li>The rocket flies up <strong>180 steps</strong>.</li>"
                 "<li>It drops back <strong>60 steps</strong> to fill up with fuel.</li><li>It flies up <strong>40 steps</strong> more.</li>"
                 "<li>It lands back at home with <code>HOME</code>.</li></ol>"
                 "<p><strong>Extra challenge:</strong> write it again with the long names FORWARD and BACK.</p>",
         "starter": [""], "trace": ["FD 180"],
         "hint": "Four lines: FD 180, BK 60, FD 40, HOME. The rocket's path stays on one line.",
         "checks": [VALID,
                    {"type": "code_has", "pattern": "\\b(FD|FORWARD)\\b", "min": 2, "label": "Flies up twice with FD", "fail": "Use FD twice: once for 180 steps and once for 40 steps."},
                    {"type": "code_has", "pattern": "\\b(BK|BACK)\\b", "label": "Drops back with BK", "fail": "Use BK 60 to drop back for fuel."},
                    {"type": "code_has", "pattern": "\\bHOME\\b", "label": "Lands with HOME", "fail": "End with HOME so the rocket lands."},
                    shape("The flight path is 180 steps tall", "The path should be one line 180 steps tall. Check that the first FD is 180."),
                    {"type": "ends_at", "x": 0, "y": 0, "heading": 0, "label": "The rocket ends back at home", "fail": "The rocket should finish in the middle. Is HOME the last command?"}],
         "solution": ["FD 180", "BK 60", "FD 40", "HOME"]},
    ],
}

(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
(ROOT / "section-1.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
