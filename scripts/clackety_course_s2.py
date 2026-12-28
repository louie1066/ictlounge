"""Code with Clackety, Section 2: Intermediate (Star Post). See clackety_course_lib.py."""
from clackety_course_lib import *

GO, UNTIL, IF, ELSE, FOREVER = "ev_go", "ct_until", "ct_if", "ct_if_else", "ct_forever"
BASIC = ["ev_go", "mo_jump_xy", "lo_say_for", "lo_costume", "mo_forward", "ct_wait", "ct_repeat", "mo_slide_xy", "sn_play", "lo_next_costume", "ev_click", "ev_key", "lo_set_size", "lo_add_size", "sn_play_wait"]
SCORE, FUEL = "va_set:score", "va_set:fuel"


def var(name, op, value, fail, tol=0):
    return {"type": "variable", "name": name, "op": op, "value": value, "tol": tol, "fail": fail}


# ---------- 1. Variables ----------
A1 = BASIC + ["va_set", "va_add", "va_get"]
s = Steps()
s.make("variable", "score", see="A box called score is on the stage.")
s.make("variable", "fuel", see="Now there are two boxes on the stage.")
s.drag(GO, "new")
s.drag("va_set", "under", GO, name="set1", at=f"under {B(GO)}")
s.choose("set1", "VAR", "score", chip="the new block", see="The block says make score equal 0.")
s.drag("va_set", "under", "set1", name="set2", at="under the first make block")
s.choose("set2", "VAR", "fuel", chip="the second make block")
s.type("set2", {"VALUE": 900}, f"Type {typed(900)} in its white box.")
s.drag("mo_jump_xy", "under", "set2", at="under the last block", see="It snaps on. Leave both numbers at 0, the middle of the stage.")
s.drag("ev_key", "new", see="It starts a new script for the space key.")
s.drag("mo_forward", "under", "ev_key")
s.type("mo_forward", {"DISTANCE": 60})
s.drag("va_add", "under", "mo_forward", name="add")
s.choose("add", "VAR", "fuel", chip="the new block")
s.type("add", {"AMOUNT": -50}, f"Type {typed(-50)} in its white box.", see="A minus number takes away.")
s.add("Press <strong>Go</strong>, then press the space key three times.", ("press", "btn-go"), ("wait", 0.5), ("hold", " ", 0.1), ("wait", 0.2), ("hold", " ", 0.1), ("wait", 0.2), ("hold", " ", 0.1), ("wait", 0.3), see="Comet shoots forward each time, and fuel goes from 900 to 750.")
s.submit()
L1 = lesson("keep-score", "Star Post 1: Variables", "Start a rocket game and use variables to remember the score and the fuel.",
    learn("A game must remember things", goal("You can make a variable, set it and change it.") + "<p>In this section you build <strong>Star Post</strong>. You fly a rocket called Comet, collect gems and stay away from Murk, a bad-tempered ink blot. But watch your fuel!</p><p>The game must remember two numbers: the score and the fuel. For that, it needs <strong>variables</strong>.</p><!--term-->",
          image=pic("post-finished.webp", "The game Star Post. A rocket flies through the night sky near a gold gem. A purple ink blot follows it. Two boxes at the top show score and fuel."),
          terms=[term("Variable", "A box with a name that holds one value. The value can change while the program runs.")], cheat=cheat(("Variable", "A box with a name that holds one value"))),
    learn("Set it, or add to it", "<p>You can do two things with a variable:</p>" + bullets("<strong>Set it:</strong> put a new value in the box. The old value is gone.", "<strong>Add to it:</strong> keep the old value and add a number. Add a minus number to take away.")
          + table(["Block that runs", "score before", "score after"], ["make score equal 0", "7", "0"], ["add 1 onto score", "0", "1"], ["add 1 onto score", "1", "2"], ["add −5 onto score", "2", "−3"])),
    learn("New blocks", new_blocks((SCORE, "Puts this value in the variable. The old value is gone."), ("va_add:score", "Adds this number to the variable."), ("va_get:score", "The value of the variable. You can put it in any white box.")) + "<p>These blocks are in <strong>Data</strong>. You only see them after you make your first variable.</p>",
          image=pic("make-variable.webp", "The window Make a variable. It has a box for the name, and two choices: All sprites, or This sprite only. Below are the buttons Cancel and OK."), cheat=cheat((SCORE, "Puts a value in the variable"), ("va_add:score", "Adds a number to the variable"))),
    task("Give Comet a score and fuel", "<p>Your new project has three sprites and no blocks. Start with Comet.</p>", s, "post-0", "post-1",
         [check("names", "There are two variables, score and fuel", "Open Data and press Make a variable.", kind="variable", names=["score", "fuel"]),
          check("runs", "Go sets the score to 0 and the fuel to 900", "Use two “make … equal …” blocks under “when Go is pressed”.", runs=[run(var("score", "=", 0, "After Go the score should be 0, but it is {got}."), var("fuel", ">=", 800, "After Go the fuel should be 900, but it is {got}."), seconds=0.1)]),
          check("runs", "The space key moves Comet and uses 50 fuel", "Build the script for the space key.", runs=[run(var("fuel", "<=", 850, "After one press of space the fuel should be 50 lower, but it is {got}."), {"type": "sprite", "sprite": "Comet", "prop": "x", "op": ">", "value": 40, "fail": "Comet should shoot forward 60 when space goes down."}, seconds=0.6, inputs=[{"at": 0.3, "key": "space"}])])],
         "Look at the small list in each Data block. It says which variable the block changes.", "Your game can remember.", sprite="Comet", allowed=A1),
    learn("What your scripts look like now", "<p>The first script sets everything up. The second one is a boost: it is quick, but it costs fuel.</p>", image=pic("script-post-1.webp", "Comet's two scripts. The first: when Go is pressed, make score equal 0, make fuel equal 900, jump to x 0 y 0. The second: when the space key goes down, go forward 60, add minus 50 onto fuel.")),
    quiz("The score is 5. Then “make score equal 1” runs. What is the score now?", ["1", "6", "5", "51"], "“make … equal” puts in a new value. The 5 is gone."),
    quiz("The score is 5. Then “add 1 onto score” runs. What is the score now?", ["6", "1", "5", "51"], "“add … onto” keeps the old value and adds to it. 5 + 1 = 6."),
    fill("Tap the words to finish each sentence.", ["A [[variable]] is a box with a name.", "To start at zero, use [[make]] score equal 0.", "To count one more, use [[add]] 1 onto score.", "To take away, add a [[minus]] number."], ["repeat", "jump"], "Use make … equal at the start, and add … onto during the game."),
    mistakes(["The score carries on from the last game.", "Set it to 0 under “when Go is pressed”."], ["The score is always 1.", "You used “make score equal 1”. Use “add 1 onto score”."], ["The wrong number changes.", "Open the list in the block and choose the right variable."],
             remember=["A variable holds one value.", "“make … equal” puts in a new value. “add … onto” changes the old one."]))

# ---------- 2. Steering ----------
A2 = A1 + [FOREVER, IF, "se_key", "mo_set_heading", "mo_bounce"]
OUT, BACK = "Press <strong>Zoom out</strong> three times.", "Press <strong>Reset zoom</strong>."
s = Steps()
s.drag(FOREVER, "under", "mo_jump_xy", see="It snaps on. Its bottom is flat, because nothing can come after forever.")
s.drag(IF, "in", FOREVER, name="if1", slot="DO", see="There is a gap with pointed ends after “if”.")
s.add("Press <strong>Tidy blocks</strong>.", ("press", "btn-tidy"), see="Your growing script no longer lies on top of the script for the space key. Do this again when blocks cover each other.")
s.drag("se_key", "slot", "if1", name="k1", slot="COND")
s.choose("k1", "KEY", "up arrow")
s.drag("mo_set_heading", "in", "if1", name="h1", slot="DO", at=f"inside {B(IF)}", see="It fits inside the if block.")
s.type("h1", {"ANGLE": 90}, see="90 is up.")
s.drag("mo_forward", "under", "h1", name="f1")
s.type("f1", {"DISTANCE": 5})
s.add("Press <strong>Go</strong> and hold down the up arrow key.", ("press", "btn-go"), ("wait", 0.5), ("hold", "ArrowUp", 0.8), see="Comet turns up and flies. Let go, and it stops.")
s.add(f"Click the word <strong>if</strong> with the right mouse button and choose <strong>Duplicate</strong>.", ("menu", "if1", "Duplicate", "if2"), see="You get a copy with everything inside it.")
s.add("Drag the copy under the first if block, inside the forever loop.", ("move", "if2", "under", "if1"), see="There are two if blocks in the loop.")
s.choose("se_key#2", "KEY", "down arrow", chip="the second if block")
s.type("mo_set_heading#2", {"ANGLE": 270}, f"Type {typed(270)} as its heading.", see="270 is down.")
s.add("Duplicate the first if block again and drag the copy under the second one.", ("menu", "if1", "Duplicate", "if3"), ("move", "if3", "under", "if2"), see="Now there are three.")
s.choose("se_key#3", "KEY", "left arrow", chip="the third if block")
s.type("mo_set_heading#3", {"ANGLE": 180}, f"Type {typed(180)} as its heading.", see="180 is left.")
s.add("Make one more copy and drag it to the end of the loop.", ("menu", "if1", "Duplicate", "if4"), ("move", "if4", "under", "if3"), see="Now there are four, one for each arrow key.")
s.choose("se_key#4", "KEY", "right arrow", chip="the last if block")
s.type("mo_set_heading#4", {"ANGLE": 0}, f"Type {typed(0)} as its heading.", see="0 is right.")
s.drag("mo_bounce", "under", "if4", at="under the last if block, inside the loop", see="Now Comet cannot leave the stage.")
s.add("Press <strong>Tidy blocks</strong> again.", ("press", "btn-tidy"), see="You can read both scripts.")
s.add("Press <strong>Go</strong> and fly round with the four arrow keys.", ("press", "btn-go"), ("wait", 0.4), ("hold", "ArrowLeft", 0.5), ("hold", "ArrowDown", 0.4), ("hold", "ArrowRight", 0.6), see="Comet turns and flies the way you want. On a touchscreen, use the Keys button under the stage.")
s.submit()
L2 = lesson("steer-the-rocket", "Star Post 2: Steer with the Arrow Keys", "Use if blocks inside a forever loop so that the player can fly Comet.",
    learn("If this is true, do that", goal("You can use an if block to make a decision.") + "<p>You make decisions all day: <em>if</em> it rains, take an umbrella. A program can do the same.</p>" + f"<p>{B(IF)} asks a question. If the answer is <strong>true</strong>, the blocks inside run. If it is <strong>false</strong>, they are skipped. The question is called a <strong>condition</strong>.</p><!--term-->",
          terms=[term("Condition", "A question with the answer true or false. It decides what the program does.")], cheat=cheat(("Condition", "A question that is true or false"))),
    learn("Ask again and again", f"<p>An if block asks its question <strong>once</strong>. That takes less than a blink of an eye. A game must keep asking: is the key down now? And now? And now?</p><p>So the if blocks go inside {B(FOREVER)}. This loop has no number of times. It goes on until somebody presses Stop.</p>",
          image=pic("headings.webp", "Four pictures of Comet. Heading 0 points right, heading 90 points up, heading 180 points left and heading 270 points down."), cheat=cheat(("Heading", "0 is right, 90 up, 180 left, 270 down"))),
    learn("New blocks", new_blocks((FOREVER, "Runs the blocks inside it again and again, until the program is stopped."), (IF, "Runs the blocks inside it only if the condition is true."), ("se_key", "True while that key is down."), ("mo_set_heading", "Points the sprite in a direction. 0 is right, 90 is up, 180 is left and 270 is down."), ("mo_bounce", "If the sprite has reached an edge, turns it round so that it stays on the stage.")),
          cheat=cheat((FOREVER, "Runs the blocks inside again and again"), (IF, "Runs the blocks inside only if it is true"), ("se_key", "True while that key is down"), ("mo_set_heading", "Points me: 0 right, 90 up, 180 left, 270 down"), ("mo_bounce", "Keeps me on the stage"))),
    task("Fly Comet", "<p>Build one if block, test it, and then copy it for the other keys. That is quicker than building four.</p>", s, "post-1", "post-2",
         [check("runs", f"The {k} arrow key flies Comet {k}", f"Check the if block for the {k} arrow.", runs=[run({"type": "sprite", "sprite": "Comet", "prop": prop, "op": op, "value": val, "fail": f"Hold the {k} arrow key: Comet should fly {k}, but {prop} is {{got}}. Check the key and the heading of that if block."}, seconds=1.3, inputs=[{"at": 0.2, "key": k, "hold": 1}])])
          for k, prop, op, val in (("up", "y", ">", 60), ("down", "y", "<", -60), ("left", "x", "<", -60), ("right", "x", ">", 60))],
         "Each if block needs its own key and its own heading: up 90, down 270, left 180, right 0.", "You are the pilot now.", sprite="Comet", allowed=A2),
    learn("What your script looks like now", "<p>Read the loop aloud: if the up arrow key is down, point up and go forward 5. If the down arrow key is down … and so on. At the end, bounce if you are at an edge. Then it starts again.</p>", image=pic("script-post-2.webp", "Comet's long script. Under jump to x 0 y 0 is a forever loop with four if blocks, one for each arrow key. Each one sets the heading and goes forward 5. The last block in the loop is bounce off the edges.")),
    quiz("The blocks inside an if block do not run. Why?", ["The condition is false", "The condition is true", "The loop runs too fast", "The heading is 90"], "The blocks inside run only when the condition is true."),
    quiz("You take the if blocks out of the forever loop. What happens?", ["Each key is checked only once, at the start", "Comet flies twice as fast as before", "Comet flies in all four directions", "Nothing changes in the game"], "Without the loop, the program asks once and is finished before you can press a key."),
    fill("Tap the heading for each direction.", ["Right is [[0]]", "Up is [[90]]", "Left is [[180]]", "Down is [[270]]"], ["100", "360"], "The numbers go up as you turn to the left: right, up, left, down."),
    mistakes(["Comet does not move at all.", "Click the stage once, so that it hears the keys. Then check that the if blocks are inside the loop."], ["Comet flies the wrong way.", "Check the number in each “set heading to”: 0 is right, 90 is up, 180 is left and 270 is down."], ["The question does not fit in the if block.", "Drag it so that its left end touches the gap with pointed ends."],
             remember=["An if block runs its blocks only when the condition is true.", "To keep checking, put the if block in a loop."]))

# ---------- 3. Collect gems ----------
A3 = A2 + ["se_touch_sprite", "op_random"]
s = Steps()
s.sprite("Gem", "The workspace is empty. You will build Gem's script.")
s.drag(GO, "new")
s.drag(FOREVER, "under", GO)
s.drag(IF, "in", FOREVER, slot="DO")
s.drag("se_touch_sprite", "slot", IF, slot="COND")
s.choose("se_touch_sprite", "TARGET", "Comet")
s.drag("va_add", "in", IF, slot="DO")
s.choose("va_add", "VAR", "score", see="The block says add 1 onto score.")
s.drag("sn_play", "under", "va_add")
s.choose("sn_play", "SOUND", "Coin")
s.drag("mo_jump_xy", "under", "sn_play")
s.drag("op_random", "slot", "mo_jump_xy", name="r1", slot="X", at="into the white box for x", see="The number changes into a block.")
s.type("r1", {"A": -280, "B": 280}, f"Type {typed(-280)} and {typed(280)} in its two boxes.")
s.drag("op_random", "slot", "mo_jump_xy", name="r2", slot="Y", at="into the white box for y")
s.type("r2", {"A": -160, "B": 160}, f"Type {typed(-160)} and {typed(160)} in the boxes of the new block.")
s.add("Press <strong>Go</strong> and fly Comet to the gem.", ("press", "btn-go"), ("wait", 0.4), ("hold", "ArrowUp", 0.5), ("hold", "ArrowRight", 1.1), ("wait", 0.3), see="A coin sound! The score goes up, and the gem jumps to a new place.")
s.submit()
L3 = lesson("collect-gems", "Star Post 3: Collect Gems", "Let Gem find out when Comet touches it, add a point and jump to a surprise place.",
    learn("Sprites can feel each other", goal("You can check if two sprites touch, and use random numbers.") + f"<p>Gem needs to know when the rocket has arrived. The {cat('sensing')} category has questions for that, such as {B('se_touch_sprite', TARGET='Comet')}.</p><p>Who should do the work? The gem! It feels the touch, adds a point and jumps away. Give each job to the sprite that knows about it.</p>"),
    learn("Surprise!", f"<p>If the gem always jumped to the same place, the game would be boring. A <strong>random</strong> number is a number that nobody knows before. {B('op_random')} picks one for you, like a dice.</p><!--term-->" + bullets("For x: between −280 and 280, so that the gem stays on the stage.", "For y: between −160 and 160.") + "<p>A block with a tab on its left goes <strong>inside</strong> a white box, in place of the number.</p>",
          terms=[term("Random", "By chance, like the number on a dice.")], cheat=cheat(("Random", "By chance, like a dice"))),
    learn("New blocks", new_blocks(("se_touch_sprite", "True if this sprite touches the pointer or the sprite in the list. Both must be showing."), ("op_random", "Picks a number between these two. The two numbers can be picked too.")), cheat=cheat(("se_touch_sprite", "True if we touch"), ("op_random", "Picks a number by chance"))),
    task("Make the gem worth a point", "<p>Watch the red frame: this script is for Gem.</p>", s, "post-2", "post-3",
         [check("runs", "Touching the gem gives 1 point", "Gem needs an if block with “am I touching Comet?” inside a forever loop.", runs=[run(var("score", ">=", 1, "Comet flew over the gem, but the score is {got}."), seconds=3, inputs=[{"at": 0.2, "key": "up", "hold": 0.5}, {"at": 1, "key": "right", "hold": 1.8}])]),
          check("runs", "The gem jumps to a new place", "Put a jump block inside Gem's if block.", runs=[run({"type": "sprite", "sprite": "Gem", "prop": "x", "op": "!=", "value": 150, "tol": 1, "fail": "The gem is still in its old place after Comet touched it."}, seconds=3, seed=3, inputs=[{"at": 0.2, "key": "up", "hold": 0.5}, {"at": 1, "key": "right", "hold": 1.8}])]),
          check("uses", "The new place is random", "Use two “random number” blocks in the jump, one for x and one for y.", sprite="Gem", blocks=["op_random"], min=2),
          check("runs", "You hear a sound", "Add “play Coin”.", runs=[run({"type": "sound", "op": ">=", "value": 1}, seconds=3, inputs=[{"at": 0.2, "key": "up", "hold": 0.5}, {"at": 1, "key": "right", "hold": 1.8}])])],
         "All the blocks for the touch go inside the if block: add 1 onto score, play Coin, and the jump.", "You can score points.", sprite="Gem", allowed=A3),
    learn("What Gem's script looks like now", "<p>The loop keeps asking: am I touching Comet? Most of the time the answer is false. When it is true, three things happen.</p>", image=pic("script-post-3.webp", "Gem's script: when Go is pressed, keep going forever. Inside: if am I touching Comet, add 1 onto score, play Coin, jump to x random number between minus 280 and 280, y random number between minus 160 and 160.")),
    quiz("Which numbers can “random number between 1 and 3” give?", ["1, 2 or 3", "Only 2", "1 or 3", "Any number up to 13"], "It picks a whole number between the two. The first and the last number can be picked too."),
    quiz("Why must the gem jump away when it is touched?", ["If it stays, one touch gives many points", "If it stays, the coin sound is too quiet", "If it stays, Comet cannot fly any more", "If it stays, the fuel goes up again"], "The loop asks many times a second. While the two touch, each time gives another point."),
    fill("Tap the words to finish each sentence.", ["“Am I touching Comet?” is in [[Sensing]].", "A random number is picked by [[chance]].", "A block with a tab goes in a [[white box]].", "The gem adds a point inside the [[if]] block."], ["loop number", "Pen"], "Sensing asks, if decides, and the random number surprises you."),
    mistakes(["The score goes up very fast.", "The jump is missing, or it is under the if block. Put it inside."], ["The gem jumps before you touch it.", "The jump is outside the if block, so it happens all the time."], ["The gem never notices Comet.", "Open the list in the touching block and choose Comet, not pointer."],
             remember=["Let each sprite do its own job.", "Random numbers make every game different."]))

# ---------- 4. Fuel ----------
A4 = A3 + [UNTIL, "op_less", "op_equals", "op_greater"]
s = Steps()
s.sprite("Comet")
s.add(OUT, *[("press", "btn-zoom-out")] * 3, see="Now you see the whole script, with room for more.")
s.drag(UNTIL, "beside", see="The new loop has a gap with pointed ends and an open part.")
s.drag("op_less", "slot", UNTIL, slot="COND")
s.drag("va_get:fuel", "slot", "op_less", slot="A", at="into the first white box of the &lt; block")
s.type("op_less", {"B": 1}, f"Type {typed(1)} in the second box of the &lt; block.", see="It says: fuel &lt; 1. That means: fuel is less than 1.")
s.add(f"Go to the old loop. Drag its <strong>first</strong> if block into {B(UNTIL)}.", ("move", IF, "in", UNTIL), see="The four if blocks and the bounce block come along, because they hang under the first one.")
s.add(f"Drag the empty {B(FOREVER)} to the bin.", ("bin", FOREVER), see="You do not need it any more.")
s.add(f"Drag {B(UNTIL)} under {B('mo_jump_xy')}.", ("move", UNTIL, "under", "mo_jump_xy"), see="The script is whole again.")
s.add(BACK, ("press", "btn-zoom-reset"), see="The blocks are back to 100%.")
s.drag("va_add", "under", "mo_bounce", name="burn", at=f"under {B('mo_bounce')}, inside the loop")
s.choose("burn", "VAR", "fuel", chip="the new block")
s.type("burn", {"AMOUNT": -1}, f"Type {typed(-1)} in its white box.")
s.drag("lo_say_for", "under", UNTIL, at="under the whole loop", see="It is not in the loop. It comes after it.")
s.type("lo_say_for", {"TEXT": "Out of fuel!"}, f"Type {typed('Out of fuel!')} in its first white box.")
s.add("Press <strong>Go</strong> and fly. Press space a few times to use fuel faster.", ("press", "btn-go"), ("wait", 1), ("hold", " ", 0.1), ("wait", 0.5), see="The fuel goes down all the time. At 0, Comet says Out of fuel! and you cannot steer any more.")
s.submit()
L4 = lesson("run-out-of-fuel", "Star Post 4: Run Out of Fuel", "Change the endless loop into one that stops when the fuel is gone.",
    learn("A loop with an end", goal("You can use a loop that stops when a condition is true.") + f"<p>So far you know two loops. {B('ct_repeat')} knows how many times. {B(FOREVER)} never ends. But a game should end when something happens.</p><p>{B(UNTIL)} looks at its condition before each round. If it is <strong>false</strong>, the loop does one more round. As soon as it is <strong>true</strong>, the loop stops and the script goes on below it.</p>", cheat=cheat(("Conditional loop", "A loop that stops when something is true"))),
    learn("Compare two things", "<p>The condition here compares two numbers. <strong>Operators</strong> has three blocks for that:</p><!--term-->" + table(["Block", "Read it as", "True when", "Example"], [B("op_less"), "is less than", "the first is smaller", "3 &lt; 5 is true"], [B("op_greater"), "is more than", "the first is bigger", "3 &gt; 5 is false"], [B("op_equals"), "is equal to", "both are the same", "5 = 5 is true"])
          + "<p><strong>Tip:</strong> the narrow end of &lt; and &gt; points at the smaller number.</p>", terms=[term("Operator", "A block that works something out, such as + or &lt;.")], cheat=cheat(("op_less", "True if the first is smaller"), ("op_greater", "True if the first is bigger"), ("op_equals", "True if both are the same"))),
    learn("New blocks", new_blocks((UNTIL, "Runs the blocks inside it again and again, until the condition is true."), ("op_less", "True if the first is smaller than the second."), ("op_greater", "True if the first is bigger than the second."), ("op_equals", "True if both sides are the same. It works for words too.")) + "<p>Why test for less than 1 and not for equal to 0? The boost takes away 50 at once, so the fuel can jump past 0 to a minus number. Less than 1 catches that too.</p>", cheat=cheat((UNTIL, "Repeats until the condition is true"))),
    task("Swap the loop", "<p>You will move your blocks into a new loop. Programmers often improve code that works already.</p>", s, "post-3", "post-4",
         [check("runs", "The fuel goes down while you fly", "Add −1 onto fuel inside the loop.", runs=[run(var("fuel", "<", 880, "After 2 seconds the fuel is still {got}. Put “add −1 onto fuel” inside the loop."), var("fuel", ">", 700, "The fuel is {got} after 2 seconds. It should go down by 1 each time."), seconds=2)]),
          check("runs", "The loop stops when the fuel is less than 1", "The condition of the loop should be fuel < 1.", runs=[run(var("fuel", ">", -2, "The fuel is {got}. The loop does not stop when the fuel is gone."), var("fuel", "<", 1, "After 35 seconds the fuel is {got}. It should be gone."), seconds=35)]),
          check("runs", "Comet says something at the end", "Put a say block under the whole loop.", runs=[run({"type": "ran", "block": "lo_say_for", "op": ">=", "value": 1}, seconds=35)]),
          check("runs", "You can still steer", "The four if blocks must be inside the new loop.", runs=[run({"type": "sprite", "sprite": "Comet", "prop": "y", "op": ">", "value": 60, "fail": "The up arrow key does not work any more. Are the if blocks inside the new loop?"}, seconds=1.4, inputs=[{"at": 0.2, "key": "up", "hold": 1}])])],
         "Is the last part never reached? Check the condition: the block fuel on the left, then <, then 1.", "Your game has an end.", sprite="Comet", allowed=A4),
    learn("What your script looks like now", "<p>One round of the loop: check four keys, bounce if needed, then burn 1 fuel. The program does about 30 rounds in a second, so 900 fuel lasts about 30 seconds.</p>", image=pic("script-post-4.webp", "Comet's long script. The loop now says keep going until fuel is less than 1. Inside are the four if blocks, bounce off the edges and add minus 1 onto fuel. Under the loop is say Out of fuel and hold for 2 sec.")),
    quiz("“keep going until score > 9” stops when the score is …", ["10", "9", "8", "0"], "10 is the first whole number that is more than 9."),
    quiz("What does a “keep going until” loop do when its condition is true at the very start?", ["It does not run at all", "It runs one time", "It runs forever", "It runs ten times"], "It looks at the condition before each round, also before the first one."),
    fill("Tap true or false for each one.", ["7 < 10 is [[true]]", "7 > 10 is [[false]]", "10 = 10 is [[true]]", "10 < 10 is [[false]]"], [], "10 is not less than 10. They are equal."),
    mistakes(["The game stops at once.", "Is the fuel set to 900 before the loop? Is the sign < and not >?"], ["The fuel goes down, but the game never ends.", "Is 1 in the second box? Did you put the block fuel in the first box, not the word fuel?"], ["Comet says Out of fuel! all the time.", "The say block is inside the loop. Drag it under the loop."],
             remember=["“keep going until” stops when its condition is true.", "< means less than. > means more than."]))

# ---------- 5. Murk ----------
A5 = A4 + [ELSE, "mo_look_at"]
s = Steps()
s.sprite("Murk")
s.add("In Murk's form, open the list <strong>When turning</strong> and choose <strong>Flip left and right</strong>.", ("select", "sd-turn", "Flip left and right"), see="Murk will never hang upside down.")
s.drag(GO, "new")
s.drag("mo_jump_xy", "under", GO)
s.type("mo_jump_xy", {"X": -250, "Y": -130}, f"Type {typed(-250)} for x and {typed(-130)} for y.")
s.drag("ct_wait", "under", "mo_jump_xy")
s.type("ct_wait", {"SECS": 0.1}, see="Murk waits until Comet has filled the tank.")
s.drag(UNTIL, "under", "ct_wait")
s.drag("op_less", "slot", UNTIL, slot="COND")
s.drag("va_get:fuel", "slot", "op_less", slot="A", at="into the first white box of the &lt; block")
s.type("op_less", {"B": 1}, f"Type {typed(1)} in the second box of the &lt; block.")
s.drag("mo_look_at", "in", UNTIL, slot="DO")
s.choose("mo_look_at", "TARGET", "Comet")
s.drag("mo_forward", "under", "mo_look_at")
s.type("mo_forward", {"DISTANCE": 2})
s.go("Murk slides after you, wherever you fly.", 2)
s.drag(ELSE, "under", "mo_forward", see="This block has two open parts.")
s.drag("se_touch_sprite", "slot", ELSE, slot="COND")
s.choose("se_touch_sprite", "TARGET", "Comet")
s.drag("lo_costume", "in", ELSE, name="c1", slot="DO", at="into the first open part, under “do”")
s.choose("c1", "COSTUME", "grab")
s.drag("va_add", "under", "c1", at="under the costume block")
s.choose("va_add", "VAR", "fuel")
s.type("va_add", {"AMOUNT": -5}, f"Type {typed(-5)} in its white box.")
s.drag("lo_costume", "in", ELSE, name="c2", slot="ELSE", at="into the second open part, under “otherwise”")
s.choose("c2", "COSTUME", "drip", chip="the new costume block", see="Murk goes back to this costume when it lets go.")
s.go("Let Murk catch you. It grabs, and your fuel goes down fast.", 5)
s.submit()
L5 = lesson("murk-the-chaser", "Star Post 5: Murk the Chaser", "Add an enemy that follows the rocket and use if and otherwise to give it two ways to act.",
    learn("Two ways to go", goal("You can use if and otherwise to choose between two things.") + f"<p>An if block does something, or nothing. Sometimes you need one thing <em>or</em> another: if it is raining, take the bus, <strong>otherwise</strong> walk.</p><p>{B(ELSE)} has two open parts. When the condition is true, the first part runs. When it is false, the second part runs. It is always one of the two, never both.</p>",
          image=pic("murk-two-costumes.webp", "Two pictures of Murk on the stage. On the left Murk drips and looks angry, away from the rocket. On the right it grabs the rocket with two hands and shows its teeth."), cheat=cheat((ELSE, "Runs the first part if it is true, the second part if not"))),
    learn("How to chase somebody", numbers("Turn to look at the rocket.", "Go forward a little.", "Do it again.") + "<p>That is all! The rocket moves, but Murk looks at it again in every round. With 2 steps in each round, Murk is slower than Comet, which does 5. A good enemy is dangerous, but you can get away.</p>"
          "<p>One more thing: when you press Go, the fuel is still 0 for a tiny moment, until Comet's script fills the tank. If Murk looks at the fuel too early, it thinks that the game is over. So Murk waits 0.1 seconds first.</p>"),
    learn("New blocks", new_blocks(("mo_look_at", "Turns the sprite to face the pointer or another sprite."), (ELSE, "If the condition is true, runs the first part. If not, runs the second part.")), cheat=cheat(("mo_look_at", "Turns me to face something"))),
    task("Wake up Murk", "<p>Murk needs its own loop. It uses the same condition as Comet, so both stop together.</p>", s, "post-4", "post-5",
         [check("setting", "Murk only flips left and right", "Choose Flip left and right in Murk's form, under When turning.", sprite="Murk", key="turnStyle", **{"is": "flip"}),
          check("runs", "Murk chases Comet", "Murk should turn to look at Comet and go forward, again and again.", runs=[run({"type": "sprite", "sprite": "Murk", "prop": "x", "op": ">", "value": -110, "fail": "After 4 seconds Murk is still at x {got}. It should be on its way to Comet."}, seconds=4)]),
          check("runs", "Murk grabs when it touches Comet, and the fuel goes down faster", "In the first part of “if … otherwise”, wear grab and add −5 onto fuel.", runs=[run({"type": "sprite", "sprite": "Murk", "prop": "costume", "op": "=", "value": "grab", "fail": "Murk touches Comet but wears {got}. It should wear grab."}, var("fuel", "<", 620, "Murk holds Comet, but the fuel is still {got}. Take away 5 more in each round."), seconds=7)]),
          check("runs", "Murk drips again when it lets go", "In the second part, under “otherwise”, wear drip.", runs=[run({"type": "sprite", "sprite": "Murk", "prop": "costume", "op": "=", "value": "drip", "fail": "Comet flew away, but Murk still wears {got}. Put “wear costume drip” under “otherwise”."}, seconds=8.5, inputs=[{"at": 6, "key": "right", "hold": 2.4}])])],
         "Both open parts need a costume block: grab in the first one and drip in the second one.", "Star Post has an enemy.", sprite="Murk", allowed=A5),
    learn("What Murk's script looks like now", "<p>Turn, move, check. The check always changes the costume: grab when they touch, and drip when they do not.</p>", image=pic("script-post-5.webp", "Murk's script: when Go is pressed, jump to x minus 250 y minus 130, wait for 0.1 sec, keep going until fuel is less than 1. Inside: turn to look at Comet, go forward 2, and if am I touching Comet do wear costume grab and add minus 5 onto fuel, otherwise wear costume drip.")),
    quiz("In “if … otherwise”, when does the second part run?", ["When the condition is false", "When the condition is true", "Always, after the first part", "Only when the game is over"], "“otherwise” means: if not. One of the two parts runs, never both."),
    quiz("Murk is too fast and always catches you. What do you change?", ["Make the number in Murk's “go forward” smaller", "Make the number in Comet's “go forward” smaller", "Take away the block “turn to look at Comet”", "Put Murk's loop inside a second loop"], "The number in “go forward” is the distance for each round, so it is the speed."),
    fill("Tap the words to finish the program in words.", ["If I touch Comet, wear [[grab]].", "[[Otherwise]], wear drip.", "Before each move, turn to [[look at]] Comet.", "A bigger number in go forward means more [[speed]]."], ["bounce", "volume"], "Look, move, then decide between two costumes."),
    mistakes(["Murk grabs once and never lets go.", "The drip costume is missing. Put it under “otherwise”."], ["Murk flies in a straight line and leaves the stage.", "“turn to look at” is outside the loop, so Murk looks only once. Put it inside."], ["Murk does not move at all.", "Is the wait block above the loop? Without it, Murk sees 0 fuel and stops."], ["Murk is upside down.", "Choose Flip left and right under When turning."],
             remember=["“if … otherwise” always runs one of its two parts.", "The number in “go forward” inside a loop is the speed."]))

# ---------- 6. Messages ----------
A6 = A5 + ["ev_send", "ev_message", "lo_say", "lo_show", "lo_hide"]
s = Steps()
s.sprite("Comet")
s.make("message", "game over", see="All sprites can use this message now.")
s.drag("ev_send", "under", "lo_say_for", at="to the very end of the long script")
s.choose("ev_send", "MESSAGE", "game over")
s.drag("ev_message", "new")
s.choose("ev_message", "MESSAGE", "game over", see="This script waits for the message.")
s.drag(ELSE, "under", "ev_message")
s.drag("op_greater", "slot", ELSE, slot="COND")
s.drag("va_get:score", "slot", "op_greater", slot="A", at="into the first white box of the &gt; block")
s.type("op_greater", {"B": 9}, f"Type {typed(9)} in the second box of the &gt; block.")
s.drag("lo_say", "in", ELSE, name="w1", slot="DO", at="into the first open part")
s.type("w1", {"TEXT": "You are a star pilot!"}, f"Type {typed('You are a star pilot!')} in its white box.")
s.drag("lo_say", "in", ELSE, name="w2", slot="ELSE", at="into the second open part, under “otherwise”")
s.type("w2", {"TEXT": "Press Go to try again."}, f"Type {typed('Press Go to try again.')} in the white box of the new block.")
s.sprite("Gem")
s.drag("ev_message", "new", name="gm")
s.choose("gm", "MESSAGE", "game over")
s.drag("lo_hide", "under", "gm")
s.add(f"From {cat('looks')}, drag {B('lo_show')} between {B(GO)} and the loop.", ("drag", "lo_show", "under", GO, None, "lo_show"), see="Gem appears again when a new game starts.")
s.sprite("Murk")
s.drag("ev_message", "new", name="mm")
s.choose("mm", "MESSAGE", "game over")
s.drag("lo_hide", "under", "mm", name="mh")
s.drag("lo_show", "under", GO, name="ms", at=f"straight under {B(GO)}")
s.add("Press <strong>Go</strong> and press space many times, until the fuel is gone.", ("press", "btn-go"), ("wait", 0.4), *[x for _ in range(18) for x in (("hold", " ", 0.05), ("wait", 0.08))], ("wait", 3.2), see="Comet says Out of fuel! Then Gem and Murk disappear at the same moment, and Comet says one of the two sentences.")
s.submit()
L6 = lesson("send-messages", "Star Post 6: Send Messages", "Let one sprite tell all the others that the game is over.",
    learn("Sprites can talk to each other", goal("You can send a message and start scripts in other sprites with it.") + "<p>Comet knows when the fuel is gone. Gem and Murk do not. How can Comet tell them? It sends out a <strong>message</strong>.</p><!--term--><p>It works like a school bell. The bell rings once. Everybody who is waiting for it hears it, and each one knows what to do: pack a bag, open a door, go to lunch.</p>",
          terms=[term("Message", "A word that one sprite sends to all sprites and the stage. Scripts can wait for it.")], cheat=cheat(("Message", "A word sent to all the sprites"))),
    learn("New blocks", new_blocks(("ev_send:game over", "Sends the message to everybody, then goes on at once."), ("ev_message:game over", "Starts this script when the message is sent. It does not matter who sent it."), ("lo_say", "Shows a speech bubble that stays. It does not wait."), ("lo_hide", "Hides the sprite. Nobody can touch or click it."), ("lo_show", "Shows the sprite again.")),
          cheat=cheat(("ev_send:game over", "Sends the message to everybody"), ("ev_message:game over", "Starts when that message is sent"), ("lo_say", "Speech bubble that stays"), ("lo_hide", "Hides me"), ("lo_show", "Shows me again"))),
    learn("Hide at the end, show at the start", "<p>When the game is over, Gem and Murk disappear. But then they would still be hidden in the next game! It is the same rule as in the Meadow Show: at the start, put everything back. So both get an <strong>appear</strong> block under “when Go is pressed”.</p>", image=pic("message-idea.webp", "The end of the game on the stage. Comet says Press Go to try again. Gem and Murk are gone.")),
    task("Ring the bell: game over", "<p>This task has three parts: Comet sends the message, and then all three sprites get a script that waits for it.</p>", s, "post-5", "post-6",
         [check("names", "There is a message called game over", "Open Events and press Make a message.", kind="message", names=["game over"]),
          check("runs", "Comet sends it when the fuel is gone", "Put “send out game over” at the end of Comet's long script.", runs=[run({"type": "message", "name": "game over", "fail": "The fuel is gone, but the message game over was not sent."}, seconds=36)]),
          check("runs", "Gem and Murk disappear at the end", "Gem and Murk each need “when I hear game over” with “disappear” under it.", runs=[run({"type": "sprite", "sprite": "Gem", "prop": "visible", "op": "=", "value": False, "fail": "The game is over, but Gem is still there."}, {"type": "sprite", "sprite": "Murk", "prop": "visible", "op": "=", "value": False, "fail": "The game is over, but Murk is still there."}, seconds=36)]),
          check("uses", "Gem appears again in a new game", "Put “appear” under Gem's “when Go is pressed”.", sprite="Gem", blocks=["lo_show"]), check("uses", "Murk appears again in a new game", "Put “appear” under Murk's “when Go is pressed”.", sprite="Murk", blocks=["lo_show"]),
          check("runs", "The last words depend on the score", "Use “if score > 9 … otherwise” with a different say block in each part.", runs=[run({"type": "ran", "block": "lo_say", "op": "=", "value": 1, "fail": "After game over Comet should say one sentence."}, {"type": "ran", "block": "op_greater", "op": ">=", "value": 1, "fail": "Compare the score with 9: score > 9."}, seconds=36)])],
         "Check the list in every message block. Each one should say “game over”, not “go”.", "One message, and everybody listens.", sprite="Comet", allowed=A6),
    learn("What the new scripts look like", shots(shot("script-post-6-comet.webp", "Comet's new script: when I hear game over, if score is more than 9 do say You are a star pilot in a bubble, otherwise say Press Go to try again in a bubble.", "Comet"), shot("script-post-6-gem.webp", "Gem's two scripts. The first one now has appear under when Go is pressed. The new one: when I hear game over, disappear.", "Gem"))),
    quiz("Comet sends out “game over”. Who hears it?", ["Every sprite and the stage", "Only the nearest sprite", "Only Comet itself", "Only the sprite in front"], "A message goes to everybody. Only scripts that wait for this message start."),
    quiz("Gem disappeared at the end. You press Go and it is still gone. What is missing?", ["“appear” under Gem's “when Go is pressed”", "“send out” at the end of Gem's script", "A second message with the name Gem", "A bigger number in Gem's jump"], "A hidden sprite stays hidden until an “appear” block runs."),
    fill("Tap the words to finish each sentence.", ["To tell everybody, use [[send out]].", "To wait for it, use [[when I hear]].", "To hide a sprite, use [[disappear]].", "To bring it back, use [[appear]]."], ["repeat", "stop"], "One sprite sends, and many sprites can listen."),
    mistakes(["Nothing happens at the end.", "The two blocks have different messages in their lists. Choose game over in both."], ["The last words disappear after a few seconds.", f"Use {B('lo_say')}. The other one takes the bubble away after some seconds."], ["Gem is hidden during the whole game.", "“disappear” is under “when Go is pressed”. It belongs under “when I hear game over”."],
             remember=["A message goes to every sprite.", "What you hide at the end, show again at the start."]))

# ---------- 7. Name and final score ----------
A7 = A6 + ["se_ask", "se_answer", "op_join"]
s = Steps()
s.sprite("Comet")
s.make("message", "start")
s.add(OUT, *[("press", "btn-zoom-out")] * 3, see="Now you see the whole long script, with room beside it.")
s.drag("ev_message", "beside", name="st")
s.choose("st", "MESSAGE", "start", chip="the new block")
s.add(f"Drag the big loop {B(UNTIL)} from the long script and snap it under the new starting block.", ("move", UNTIL, "under", "st"), see="The loop and everything below it now wait for the message start.")
s.add(BACK, ("press", "btn-zoom-reset"))
s.drag("se_ask", "under", "mo_jump_xy", at=f"under {B('mo_jump_xy')}, where the loop was")
s.type("se_ask", {"QUESTION": "What is your name, pilot?"}, f"Type {typed('What is your name, pilot?')} in its white box.")
s.drag("ev_send", "under", "se_ask", name="ss")
s.choose("ss", "MESSAGE", "start", chip="the new send block")
s.add(f"From {cat('looks')}, drag {B('lo_say_for')} between {B('ev_message:game over')} and the if block.", ("drag", "lo_say_for", "above", ELSE, None, "final"), see="You will change the words and the seconds.")
s.drag("op_join", "slot", "final", name="j1", slot="TEXT", at="into the first white box of the new say block")
s.drag("se_answer", "slot", "j1", slot="A", at="into the first box of the join block")
s.drag("op_join", "slot", "j1", name="j2", slot="B", at="into the second box of the join block", see="Now one join block is inside the other.")
s.type("j2", {"A": " got gems: "}, f"In the inner join block, type {typed(' got gems: ')} in the first box. Put a space before got and a space after the colon.", see="Without the spaces, the words stick together.")
s.drag("va_get:score", "slot", "j2", slot="B", at="into the last box")
s.type("final", {"SECS": 3}, f"Type {typed(3)} for the seconds.")
s.sprite("Gem")
s.add(OUT, *[("press", "btn-zoom-out")] * 3, see="Now you see all of Gem's scripts, with room under them.")
s.drag("ev_message", "new", name="g2")
s.choose("g2", "MESSAGE", "start", chip="the new block")
s.add(f"Drag Gem's {B(FOREVER)} loop under it.", ("move", FOREVER, "under", "g2"), see="Only “appear” is left under “when Go is pressed”.")
s.sprite("Murk")
s.drag("ev_message", "new", name="m2")
s.choose("m2", "MESSAGE", "start", chip="the new block")
s.add(f"Drag Murk's {B(UNTIL)} loop under it.", ("move", UNTIL, "under", "m2"), see="Murk now waits until you have typed your name.")
s.add(BACK, ("press", "btn-zoom-reset"))
s.add("Press <strong>Go</strong>, type your name and press the <kbd>Enter</kbd> key.", ("press", "btn-go"), ("wait", 0.6), ("answer", "Ada"), ("wait", 0.8), see="The game starts only after you answer.")
s.add("Fly until the fuel is gone.", *[x for _ in range(18) for x in (("hold", " ", 0.05), ("wait", 0.08))], ("wait", 3), see="Comet says your name and how many gems you got.")
s.submit()
L7 = lesson("name-and-final-score", "Star Post 7: Name and Final Score", "Ask the player's name, start everything at the right time and show the result.",
    learn("Ask and answer", goal("You can ask a question and build a sentence from the answer.") + f"<p>{B('se_ask')} shows a question and a box to type in. The script waits. When the player presses Enter, the words are in {B('se_answer')}.</p><p>But there is a problem: Gem and Murk do not wait! They start when Go is pressed, and Murk would attack while you type. The solution is a second message, <strong>start</strong>. Everybody waits for it.</p>",
          image=pic("ask-name.webp", "The stage with the question What is your name, pilot? and a box with the word Ada in it.")),
    learn("Put words together", f"<p>{B('op_join')} makes one text from two. To get three parts, put one join block inside another:</p>" + table(["Part", "Block", "Example"], ["1", B("se_answer"), "Ada"], ["2", "words that you type", "&nbsp;got gems:&nbsp;"], ["3", B("va_get:score"), "12"]) + "<p>The result is: <strong>Ada got gems: 12</strong>. Remember to type the spaces. The computer does not add them.</p>",
          image=pic("join-blocks.webp", "A say block with two join blocks inside each other: join the answer with join got gems with score.")),
    learn("New blocks", new_blocks(("se_ask", "Shows a question and waits until somebody types an answer."), ("se_answer", "What was typed for the last question."), ("op_join", "Puts two pieces of text together.")), cheat=cheat(("se_ask", "Asks a question and waits"), ("se_answer", "What the player typed"), ("op_join", "Makes one text from two"))),
    task("Finish Star Post", "<p>First Comet, then Gem, then Murk.</p>", s, "post-6", "post-7",
         [check("runs", "Comet asks a question", "Put an ask block under the jump.", runs=[run({"type": "ran", "block": "se_ask", "op": ">=", "value": 1}, seconds=1, answers=["Ada"])]),
          check("names", "There is a message called start", "Open Events and press Make a message.", kind="message", names=["start"]),
          check("runs", "The game begins after the answer", "After the question, send out start. The loops wait under “when I hear start”.", runs=[run({"type": "message", "name": "start", "fail": "The message start is not sent after the answer."}, var("fuel", "<", 890, "The game does not begin after the answer. Is Comet's loop under “when I hear start”?"), {"type": "sprite", "sprite": "Murk", "prop": "x", "op": ">", "value": -240, "fail": "Murk does not move after the answer. Is Murk's loop under “when I hear start”?"}, seconds=2, answers=["Ada"])]),
          check("runs", "At the end Comet says the name and the score", "Join “the answer”, some words and the score in a say block.", runs=[run({"type": "says", "sprite": "Comet", "text": "Ada", "fail": "The player typed Ada, but Comet never said that name. It said {got}."}, {"type": "ran", "block": "op_join", "op": ">=", "value": 2, "fail": "Use two join blocks: the answer, some words, and the score."}, seconds=36, answers=["Ada"])]),
          check("runs", "Gems still give points", "Gem's loop must be under “when I hear start”.", any=True, runs=[run(var("score", ">=", 1, "Comet flew over the gem, but the score is {got}. Is Gem's loop under “when I hear start”?"), seconds=3.5, answers=["Ada"], inputs=[{"at": 0.4, "key": "up", "hold": 0.5}, {"at": 1.2, "key": "right", "hold": 1.8}])])],
         "Murk and Gem each need two scripts now: “when Go is pressed” for the set-up, and “when I hear start” for the loop.", "Star Post is finished. Challenge a friend!", sprite="Comet", allowed=A7),
    learn("Your finished game", "<p>You used variables, decisions, loops with a condition, sensing, operators and messages. Save it with <strong>Project</strong>, then <strong>Save to a file</strong>.</p>" + shots(shot("script-post-7-comet.webp", "Comet's four scripts in the finished game: the set-up with the question, the flying loop under when I hear start, the boost for the space key, and the end under when I hear game over.", "Comet"), shot("script-post-7-gem.webp", "Gem's three scripts: appear when Go is pressed, the collecting loop when I hear start, and disappear when I hear game over.", "Gem"), shot("script-post-7-murk.webp", "Murk's three scripts: appear and jump when Go is pressed, the chasing loop when I hear start, and disappear when I hear game over.", "Murk"))
          + '<p>Compare your work with ours: <a href="../files/clackety-course/post-7.clackety.json" download="star-post.clackety.json">download our finished Star Post</a> and open it in <a href="../clackety/">Clackety</a>.</p>', image=pic("post-finished.webp", "The finished game Star Post. The rocket flies through the night sky near a gold gem. A purple ink blot follows it. Two boxes at the top show score and fuel.")),
    quiz("What does “join sun with flower” give?", ["sunflower", "sun flower", "sun + flower", "flowersun"], "Join adds nothing between the two parts, not even a space."),
    quiz("Why do Gem and Murk wait for “start”?", ["So that the game begins after the name is typed", "So that they move faster than the rocket", "Because loops only work under a message", "Because Go works for one sprite only"], "“when Go is pressed” starts all sprites at once. The message lets them wait for the answer."),
    fill("Tap the words to finish the start of the game.", ["Set the [[score]] and the fuel.", "[[Ask]] for the name.", "[[Send out]] start.", "All the [[loops]] begin."], ["costumes", "Stop"], "Set up, ask, tell everybody, play."),
    mistakes(["Comet says “the answer” as words.", "You typed the words. Drag the block “the answer” from Sensing into the box."], ["The words stick together: Adagot gems:12.", "Type a space at the start and at the end of the words in the middle."], ["Murk moves while you type.", "Murk's loop is still under “when Go is pressed”. Move it under “when I hear start”."],
             remember=["“ask” waits. “the answer” keeps what was typed.", "Join does not add spaces.", "Use a message to start everybody at the right time."]))

SECTION = {"number": 2, "title": "Intermediate: Star Post", "lessons": [L1, L2, L3, L4, L5, L6, L7]}
