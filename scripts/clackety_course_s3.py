"""Code with Clackety, Section 3: Advanced (Moth Rescue). See clackety_course_lib.py."""
from clackety_course_lib import *
from clackety_course_s2 import A7 as MIDDLE, OUT, BACK, UNTIL, IF, ELSE, FOREVER, GO

MINE["send moth"] = "send moth height … speed …"
NAMES = ["Luna", "Dusty", "Fern", "Olive"]
ZOOM = [("press", "btn-zoom-out")] * 3


def items(name, op, length, fail):
    return {"type": "list", "name": name, "op": op, "length": length, "fail": fail}


# ---------- 1. Lists ----------
A1 = MIDDLE + ["li_clear", "li_add", "li_item", "li_length", "li_get", "ct_count"]
s = Steps()
s.make("list", "names", see="A new box called names is on the stage.")
s.make("variable", "n", see="You will use n to count.")
s.drag(GO, "new")
s.drag("li_clear", "under", GO, see="It says empty names.")
s.drag("li_add", "under", "li_clear", name="a1")
s.type("a1", {"ITEM": "Luna"}, f"Type {typed('Luna')} in its white box.")
s.add(f"Duplicate {B('li_add:names')} and drag the copy under it.", ("menu", "a1", "Duplicate", "a2"), ("move", "a2", "under", "a1"))
s.type("a2", {"ITEM": "Dusty"}, f"Type {typed('Dusty')} in the copy.")
s.add("Make another copy and drag it to the end.", ("menu", "a1", "Duplicate", "a3"), ("move", "a3", "under", "a2"))
s.type("a3", {"ITEM": "Fern"}, f"Type {typed('Fern')} in it.")
s.add("Make one more copy and drag it to the end.", ("menu", "a1", "Duplicate", "a4"), ("move", "a4", "under", "a3"))
s.type("a4", {"ITEM": "Olive"}, f"Type {typed('Olive')} in it.")
s.go("The box on the stage shows four numbered names.", 1)
s.drag("ct_count", "under", "a4", at="under the last block", see="It says count with n from 1 to 10.")
s.drag("li_length", "slot", "ct_count", slot="TO", at="into its second white box, in place of the 10")
s.drag("lo_say_for", "in", "ct_count", slot="DO")
s.drag("li_item", "slot", "lo_say_for", slot="TEXT", at="into the first white box of the say block")
s.drag("va_get:n", "slot", "li_item", slot="N", at="into the box for the item number")
s.type("lo_say_for", {"SECS": 1}, f"Type {typed(1)} for the seconds of the say block.")
s.go("Juno calls out all four names, one after another.", 5)
s.submit()
L1 = lesson("lists", "Moth Rescue 1: Lists", "Start a rescue game and keep many names in one list.",
    learn("The moths are lost", goal("You can make a list, fill it and go through it with a loop.") + "<p>In this section you build <strong>Moth Rescue</strong>. Moths fly over the city at night. You carry a shining lantern. Guide the moths with it, but keep it away from the falling ink!</p><p>Every moth has a name. You could make a variable for each name, but with 100 moths you would need 100 variables. A <strong>list</strong> is better.</p><!--term-->",
          image=pic("rescue-finished.webp", "The game Moth Rescue. Purple moths fly over the roofs of a city towards a shining gem. An ink blot falls from above. Juno stands on the left. A box shows the names of the rescued moths and another box shows the lives."),
          terms=[term("List", "One name for many values, in order. Each value has a number."), term("Item", "One value in a list. Item 1 is the first.")], cheat=cheat(("List", "Many values under one name"), ("Item", "One value in a list. Item 1 is the first"))),
    learn("Items have numbers", table(["Item number", "Value"], ["1", "Luna"], ["2", "Dusty"], ["3", "Fern"], ["4", "Olive"]) + f"<p>The list <strong>names</strong> has 4 items. {B('li_item:names', N=3)} is Fern.</p>",
          image=pic("list-on-stage.webp", "The stage with a box called names. It shows four items: 1 Luna, 2 Dusty, 3 Fern, 4 Olive.")),
    learn("New blocks", new_blocks(("li_clear:names", "Removes every item from the list."), ("li_add:names", "Adds one more item at the end."), ("li_item:names", "Gives you one item. The number says which one."), ("li_length:names", "How many items there are."), ("ct_count:n", "A loop that counts. The variable is 1 in the first round, 2 in the second round, and so on.")),
          cheat=cheat(("li_clear:names", "Removes every item"), ("li_add:names", "Adds an item at the end"), ("li_item:names", "Gives one item"), ("li_length:names", "How many items there are"), ("ct_count:n", "A loop that counts with a variable"))),
    learn("Go through a list", f"<p>To do something with every item, count from 1 to the number of items. Use the counting variable as the item number:</p>" + table(["Round", "n", "item number n"], ["1", "1", "Luna"], ["2", "2", "Dusty"], ["3", "3", "Fern"], ["4", "4", "Olive"]) + f"<p>If you add a fifth name later, the loop still works. That is why the end is {B('li_length:names')} and not 4.</p>"),
    task("Call the roll", "<p>The project has four sprites: Juno, Moth, Murk and Lantern. Start with Juno.</p>", s, "rescue-0", "rescue-1",
         [check("names", "There is a list called names", "Open Data and press Make a list.", kind="list", names=["names"]),
          check("runs", "The list has at least four names", "Add four names with “put … at the end of names”.", runs=[run(items("names", ">=", 4, "The list names has only these items: {got}."), seconds=1)]),
          check("runs", "A second Go does not make the list longer", "Start with “empty names”.", runs=[run(items("names", "<", 9, "Without “empty names” the list grows each time: {got}."), seconds=1, set={"names": ["a", "b", "c", "d", "e"]})]),
          check("runs", "Juno says every name", "Use “count with n” and say item number n.", runs=[run({"type": "ran", "block": "lo_say_for", "op": ">=", "value": 4, "fail": "Juno should speak once for each name, but it was only {got} times."}, {"type": "ran", "block": "li_item", "op": ">=", "value": 4, "fail": "Say the items of the list, with “item number … from names”."}, seconds=8)])],
         "The say block needs “item number … from names”, and the block n goes into the box for the number.", "Juno knows every moth.", sprite="Juno", allowed=A1),
    learn("What Juno's script looks like now", "<p>First fill the list, then go through it.</p>", image=pic("script-rescue-1.webp", "Juno's script: when Go is pressed, empty names, put Luna, Dusty, Fern and Olive at the end of names, count with n from 1 to number of items in names. Inside the loop: say item number n from names and hold for 1 sec.")),
    quiz("A list has the items cat, dog, fish. What is item number 2?", ["dog", "cat", "fish", "2"], "Item 1 is cat, item 2 is dog and item 3 is fish."),
    quiz("Why does the script begin with “empty names”?", ["Without it, each Go adds the names again", "Without it, the list has no name yet", "Without it, Juno cannot speak at all", "Without it, the loop counts backwards"], "A list keeps its items. After three times Go, you would have twelve names."),
    fill("Tap the words to finish each sentence.", ["A list keeps many [[values]].", "The first value is [[item 1]].", "To add one, use [[put … at the end]].", "To count them, use [[number of items]]."], ["item 0", "random"], "In Clackety, the first item always has the number 1."),
    mistakes(["Juno says “n” or a number, not a name.", "The say block must hold “item number … from names”, with the block n inside it."], ["Some names come two or three times.", "“empty names” is missing at the start."], ["Juno says nothing after the last name for a while.", "The loop counts to 10. Put “number of items in names” in its second box."],
             remember=["A list keeps many values in order.", "Count from 1 to the number of items to use them all."]))

# ---------- 2. Clones ----------
A2 = A1 + ["ct_clone", "ct_clone_start", "ct_clone_remove", "mo_x"]
s = Steps()
s.sprite("Moth")
s.drag(GO, "new")
s.drag("lo_hide", "under", GO, see="The first Moth hides. It only makes copies.")
s.drag("ct_repeat", "under", "lo_hide")
s.type("ct_repeat", {"TIMES": 12})
s.drag("ct_clone", "in", "ct_repeat", slot="DO")
s.drag("ct_wait", "under", "ct_clone", name="gap")
s.type("gap", {"SECS": 1.5})
s.drag("ct_clone_start", "new", see="This script runs in every new clone.")
s.drag("mo_jump_xy", "under", "ct_clone_start")
s.type("mo_jump_xy", {"X": -340}, f"Type {typed(-340)} for x.", see="That is just outside the stage, on the left.")
s.drag("op_random", "slot", "mo_jump_xy", slot="Y", at="into the white box for y")
s.type("op_random", {"A": -60, "B": 150}, f"Type {typed(-60)} and {typed(150)} in its two boxes.")
s.drag("lo_show", "under", "mo_jump_xy")
s.drag(UNTIL, "under", "lo_show")
s.drag("op_greater", "slot", UNTIL, slot="COND")
s.drag("mo_x", "slot", "op_greater", slot="A", at="into the first box of the &gt; block")
s.type("op_greater", {"B": 330}, f"Type {typed(330)} in the second box of the &gt; block.", see="It is true when the moth has left the stage on the right.")
s.drag("mo_forward", "in", UNTIL, slot="DO")
s.type("mo_forward", {"DISTANCE": 8})
s.drag("lo_next_costume", "under", "mo_forward")
s.drag("ct_wait", "under", "lo_next_costume", name="flap")
s.type("flap", {"SECS": 0.05})
s.drag("ct_clone_remove", "under", UNTIL, at="under the whole loop", see="It is an end block. The clone is gone after it.")
s.go("One moth after another flies across the sky.", 6)
s.submit()
L2 = lesson("clones", "Moth Rescue 2: Clones", "Turn one moth into a whole swarm with clones.",
    learn("One sprite, many copies", goal("You can make clones and give each one its own life.") + "<p>You want twelve moths. You could add twelve sprites and build the same script twelve times. Or you let <strong>one</strong> sprite make copies of itself while the program runs. These copies are called <strong>clones</strong>.</p><!--term-->" + bullets("A clone looks like its sprite and starts in the same place.", "It has its own place, size, costume and scripts.", "Clones are only there while the program runs."),
          terms=[term("Clone", "A copy of a sprite that the program makes while it runs.")], cheat=cheat(("Clone", "A copy made while the program runs"))),
    learn("The life of a clone", numbers(f"It is born: {B('ct_clone')} makes it.", f"It lives: its script starts with {B('ct_clone_start')}.", f"It ends: {B('ct_clone_remove')} takes it away.") + "<p>Do not forget the third part. Clones that never end pile up at the edge. Clackety stops at 300 clones.</p><p>The first Moth is like a factory. It hides, waits and makes clones. The clones appear and fly.</p>"),
    learn("New blocks", new_blocks(("ct_clone", "Makes a copy of this sprite or of another one."), ("ct_clone_start", "Starts this script in each new clone. Clones do not start with Go."), ("ct_clone_remove", "Takes this clone away. Nothing can go below it."), ("mo_x", "How far across the stage the sprite is now.")), cheat=cheat(("ct_clone", "Makes a copy"), ("ct_clone_start", "Starts in each new clone"), ("ct_clone_remove", "Takes this clone away"), ("mo_x", "Where I am across the stage"))),
    task("Make a swarm", "<p>Moth needs two scripts: one for the factory and one for the clones.</p>", s, "rescue-1", "rescue-2",
         [check("runs", "Moths are made again and again", "Put “make a clone of myself” and a wait inside a loop.", runs=[run({"type": "clones", "op": ">=", "value": 3, "fail": "In 6 seconds there were {got} clones. Put “make a clone of myself” in the loop."}, seconds=6)]),
          check("uses", "Clones have their own script and end at the right side", "The script “when I begin as a clone” needs “remove this clone” at the end.", sprite="Moth", blocks=["ct_clone_remove"]),
          check("uses", "Each moth flies at its own height", "Put a random number in the box for y.", sprite="Moth", blocks=["op_random"]),
          check("runs", "The first Moth hides", "Put “disappear” under “when Go is pressed”.", runs=[run({"type": "sprite", "sprite": "Moth", "prop": "visible", "op": "=", "value": False, "fail": "The first Moth is still on the stage. Put “disappear” under “when Go is pressed”."}, {"type": "ran", "block": "lo_show", "op": ">=", "value": 1, "fail": "The clones are hidden too. Put “appear” in their script."}, {"type": "ran", "block": "ct_clone_remove", "op": ">=", "value": 1, "fail": "After 14 seconds no clone has been removed. Do the clones fly to the right?"}, seconds=14)])],
         "Do you see no moths at all? Clones of a hidden sprite are hidden too, so their script needs “appear”.", "A whole swarm from one sprite!", sprite="Juno", allowed=A2),
    learn("What Moth's scripts look like now", "<p>On the left is the factory. On the right is the life of one clone.</p>", image=pic("script-rescue-2.webp", "Moth's two scripts. The first: when Go is pressed, disappear, repeat 12 times make a clone of myself and wait for 1.5 sec. The second: when I begin as a clone, jump to x minus 340 and a random y, appear, keep going until my x is more than 330, with go forward 8, wear my next costume and wait 0.05 inside, then remove this clone.")),
    quiz("Which script does a new clone run?", ["The one under “when I begin as a clone”", "The one under “when Go is pressed”", "All the scripts of its sprite at once", "None, clones cannot run scripts"], "Go was pressed before the clone was made, so the clone has its own starting block."),
    quiz("Why must the clones end with “remove this clone”?", ["If not, they pile up and slow the program down", "If not, they all change into Juno", "If not, the first Moth cannot hide", "If not, they turn round and fly back"], "Every clone costs the computer some work. There can be no more than 300."),
    fill("Tap the words to finish the life of a clone.", ["The sprite [[makes]] a clone.", "The clone [[appears]].", "It [[flies]] across the stage.", "The clone is [[removed]]."], ["saved", "joined"], "Born, seen, busy, gone."),
    mistakes(["You see no moths.", "“appear” is missing in the clone's script."], ["All moths fly in one line.", "Put a random number in the box for y."], ["Hundreds of moths hang at the right edge.", "“remove this clone” is missing, or it is not under the loop."],
             remember=["A clone is born, lives and must be removed.", "Clones of a hidden sprite are hidden. Let them appear."]))

# ---------- 3. The lantern: or ----------
A3 = A2 + ["mo_jump_to", "op_or"]
s = Steps()
s.make("list", "rescued", see="It is empty, because no moth is safe yet.")
s.add(f"From {cat('data')}, drag {B('li_clear')} under Juno's first block and choose <strong>rescued</strong> in its list.", ("drag", "li_clear", "under", GO, None, "cl"), ("choose", "cl", "LIST", "rescued"), see="Both lists are now emptied at the start.")
s.sprite("Lantern", "Lantern is the shining gem.")
s.drag(GO, "new")
s.drag(FOREVER, "under", GO)
s.drag("mo_jump_to", "in", FOREVER, slot="DO")
s.choose("mo_jump_to", "TARGET", "pointer")
s.add("Press <strong>Go</strong> and move the mouse over the stage.", ("press", "btn-go"), ("wait", 0.5), ("point-stage", 100, 50), ("wait", 0.4), see="The lantern follows the mouse. On a touchscreen, drag your finger.")
s.sprite("Moth")
s.drag("op_or", "new", see="It has two gaps with pointed ends.")
s.add(f"Drag the {B('op_greater')} block out of the loop and into the <strong>second</strong> gap of the or block.", ("move", "op_greater", "slot", "op_or", "B"), see="The loop has an empty gap again.")
s.drag("se_touch_sprite", "slot", "op_or", name="t1", slot="A", at="into the first gap of the or block")
s.choose("t1", "TARGET", "Lantern")
s.add(f"Drag the whole or block into the gap of {B(UNTIL)}.", ("move", "op_or", "slot", UNTIL, "COND"), see="The moth flies until it touches the lantern or leaves the stage.")
s.drag(IF, "under", UNTIL, at=f"between the loop and {B('ct_clone_remove')}")
s.drag("se_touch_sprite", "slot", IF, name="t2", slot="COND")
s.choose("t2", "TARGET", "Lantern", chip="the new block")
s.drag("li_add", "in", IF, slot="DO")
s.choose("li_add", "LIST", "rescued", see="It puts something at the end of rescued.")
s.drag("li_item", "slot", "li_add", slot="ITEM", at="into its white box")
s.choose("li_item", "LIST", "names")
s.drag("op_random", "slot", "li_item", name="r", slot="N", at="into the box for the item number")
s.type("r", {"A": 1}, f"Type {typed(1)} in its first box, if it is not there already.")
s.drag("li_length", "slot", "r", slot="B", at="into its second box, in place of the 10")
s.choose("li_length", "LIST", "names", see="Now it picks one name by chance, however long the list is.")
s.drag("sn_play", "under", "li_add")
s.choose("sn_play", "SOUND", "Coin")
s.add("Press <strong>Go</strong> and hold the lantern in the way of the moths.", ("press", "btn-go"), ("point-stage", -120, 60), ("wait", 5), see="Each moth that you touch disappears with a coin sound, and a name joins the list rescued.")
s.submit()
L3 = lesson("lantern", "Moth Rescue 3: The Lantern", "Guide the moths with your lantern and join two conditions with or.",
    learn("Two reasons to stop", goal("You can join two conditions with or.") + "<p>When does a moth stop flying? There are two possible reasons:</p>" + bullets("It touches your lantern, <strong>or</strong>", "it has left the stage on the right.") + f"<p>One of them is enough. {B('op_or')} joins two conditions into one. It is true if one side is true, or both.</p>"
          + table(["Touches the lantern?", "Has left the stage?", "… or …"], ["false", "false", "false: fly on"], ["true", "false", "true: stop"], ["false", "true", "true: stop"], ["true", "true", "true: stop"]), cheat=cheat(("op_or", "True if one side is true, or both"))),
    learn("After the loop: which reason was it?", "<p>The loop ends for two reasons, so the next block must find out which one it was. If the moth touches the lantern, it is safe: its name goes into a second list, <strong>rescued</strong>. If not, it is just gone.</p>" + f"<p>To pick a name by chance, put a random number in the place of the item number. The number is between 1 and {B('li_length:names')}.</p>",
          image=pic("random-item.webp", "One long block: put item number, random number between 1 and number of items in names, from names, at the end of rescued.")),
    learn("New blocks", new_blocks(("mo_jump_to", "Puts the sprite at a random place, at the pointer or at another sprite."), ("op_or", "True if one of the two conditions is true, or both.")), cheat=cheat(("mo_jump_to", "Puts me at the pointer or a sprite"))),
    task("Light the lantern", "<p>Three jobs: a new list for Juno, a script for Lantern, and a better loop for Moth.</p>", s, "rescue-2", "rescue-3",
         [check("names", "There is a list called rescued", "Open Data and press Make a list.", kind="list", names=["rescued"]),
          check("runs", "Lantern follows the pointer", "Lantern needs “jump to pointer” in a forever loop.", runs=[run({"type": "sprite", "sprite": "Lantern", "prop": "x", "op": "=", "value": 100, "fail": "The pointer is at x 100, but Lantern is at {got}."}, seconds=2, inputs=[{"at": 1, "pointer": [100, 50]}])]),
          check("runs", "Moths that touch the lantern go into the list rescued", "After the loop, use an if block with “am I touching Lantern?”.", any=True, runs=[run(items("rescued", ">=", 1, "The lantern was in the way of the moths, but the list rescued has {got} in it."), seconds=12, seed=k, inputs=[{"at": 0, "pointer": [-100, 40]}]) for k in (1, 2, 3, 4)]),
          check("uses", "Moth's loop has two reasons to stop", "Join two conditions with “or”.", sprite="Moth", blocks=["op_or"])],
         "The or block goes in the gap of the loop. Its two gaps hold “am I touching Lantern?” and “my x > 330”.", "The first moths are safe.", sprite="Juno", allowed=A3),
    learn("What Moth's clone script looks like now", "<p>Fly, and then check: was it the lantern?</p>", image=pic("script-rescue-3.webp", "Moth's clone script. The loop says keep going until am I touching Lantern or my x is more than 330. Under it: if am I touching Lantern do put item number random from names at the end of rescued, and play Coin. The last block is remove this clone.")),
    quiz("“It is raining or it is cold.” When is this false?", ["When it is dry and warm", "When it rains and is warm", "When it is dry and cold", "When it rains and is cold"], "Or is false only when both sides are false."),
    quiz("Why is there an if block after the loop?", ["To find out why the loop has stopped", "To start the loop one more time", "To make the moths fly a bit faster", "To hide the lantern from the moths"], "The loop stops for two reasons, but only one of them means that the moth is safe."),
    fill("Tap true or false for each one.", ["true or false is [[true]]", "false or false is [[false]]", "true or true is [[true]]", "3 > 5 or 5 > 3 is [[true]]"], ["false"], "One true side is enough."),
    mistakes(["The or block does not go into the gap.", "Hold it at its left end and drop that end on the gap."], ["The same name comes more than once.", "That is fine. The name is picked by chance each time."], ["Moths disappear, but the list stays empty.", "The if block is under “remove this clone” or not joined. It must be between the loop and the end block."],
             remember=["Or is true if at least one side is true.", "After a loop with two reasons, check which one it was."]))

# ---------- 4. Your own block ----------
A4 = A3 + ["my_define", "my_call", "my_arg"]
CALL = "my_call:send moth"
s = Steps()
s.sprite("Moth")
s.make("variable", "my speed", only="Moth", see="Every clone of Moth gets its own my speed.")
s.add(f"Open {cat('myblocks')} and press <strong>Make a block</strong>.", ("tab", "myblocks"), ("button", "Make a block"), see="A window opens.")
s.add(f"Type {typed('send moth')} as the name.", ("input", "#mb-name", "send moth"))
s.add(f"Press <strong>Add a parameter</strong> and type {typed('height')}.", ("text", "Add a parameter"), ("input", ".mb-param:nth-child(1) input", "height"))
s.add(f"Press <strong>Add a parameter</strong> again and type {typed('speed')}.", ("text", "Add a parameter"), ("input", ".mb-param:nth-child(2) input", "speed"))
s.add("Press <strong>OK</strong>.", ("text", "OK"), ("wait", 0.4), ("press", "btn-tidy"), see="There is a new starting block, define send moth (height) (speed). Press Tidy blocks if it lies on top of another script.")
s.drag("mo_jump_xy", "under", "my_define", name="j", at="under the define block")
s.type("j", {"X": -340}, f"Type {typed(-340)} for x.")
s.drag("my_arg:height", "slot", "j", name="ph", slot="Y", at="into the white box for y", see="The y is now the height that you give the block.")
s.drag("va_set", "under", "j", name="ms", at="under this jump block")
s.choose("ms", "VAR", "my speed", chip="the new block")
s.drag("my_arg:speed", "slot", "ms", name="ps", slot="VALUE", at="into its white box")
s.drag("ct_clone", "under", "ms", name="nc", at="to the end of this script", see="Your block has three steps: jump, remember the speed, make a clone.")
s.add(f"In the script for Go, click {B('ct_clone')} with the right mouse button and choose <strong>Delete block</strong>.", ("menu", "ct_clone", "Delete block"), see="Only this block goes. The wait block stays in the loop.")
s.drag(CALL, "in", "ct_repeat", name="call", slot="DO", at="into the loop, above the wait block", see="It has two white boxes, one for each parameter.")
s.drag("op_random", "slot", "call", name="r1", slot="P1", at="into the box for height")
s.type("r1", {"A": -60, "B": 150}, f"Type {typed(-60)} and {typed(150)} in its two boxes.")
s.drag("op_random", "slot", "call", name="r2", slot="P2", at="into the box for speed")
s.type("r2", {"A": 4, "B": 12}, f"Type {typed(4)} and {typed(12)} in its two boxes.")
s.add(f"In the clone's script, click the word <strong>jump</strong> with the right mouse button and choose <strong>Delete 2 blocks</strong>.", ("menu", "mo_jump_xy@ct_clone_start", "Delete 2 blocks"), see="The clone is already in the right place, so it needs no jump.")
s.drag("va_get:my speed", "slot", "mo_forward", name="sp", slot="DISTANCE", at=f"into the white box of {B('mo_forward')}")
s.go("Now some moths are slow and some are fast.", 5)
s.submit()
L4 = lesson("your-own-block", "Moth Rescue 4: Your Own Block", "Make a new block with two parameters, so that every moth has its own height and speed.",
    learn("Teach Clackety a new word", goal("You can make your own block with parameters and use it.") + "<p>In a recipe book, “make a white sauce” is one line. The steps are on another page. In Clackety you can do the same: give a name to some steps, and use the name as a block.</p><!--term-->" + bullets("Your scripts get shorter and easier to read.", "You can use the block many times.", "If you change the steps, every place that uses the block changes too."),
          terms=[term("Custom block", "A block that you make yourself. It runs the steps under its define block. Programmers call it a function or a procedure.")], cheat=cheat(("Custom block", "Your own block, with its own steps"))),
    learn("Parameters: the same job with other numbers", "<p>“Make tea” is a job. “Make tea with <em>2</em> sugars” is the same job with a number. That number is a <strong>parameter</strong>.</p><!--term--><p>Your block will be <strong>send moth</strong>, with two parameters:</p>" + table(["Parameter", "What it changes"], ["height", "How high the moth flies"], ["speed", "How far it goes in each round"]),
          image=pic("make-block.webp", "The window Make a block. The name is send moth. Below are two parameters, height and speed, both of the type Number, and the button Add a parameter."), terms=[term("Parameter", "A value that you give to a block when you use it.")], cheat=cheat(("Parameter", "A value that you give to a block"))),
    learn("A variable for each clone", "<p>If all moths shared one variable for the speed, a new fast moth would make the old ones fast too. So choose <strong>This sprite only</strong> when you make <strong>my speed</strong>. Then each clone gets its own copy when it is made, and keeps it.</p>" + table(["Choice", "Who can use it"], ["All sprites", "Everybody shares one value. Good for a score"], ["This sprite only", "Only this sprite. Each clone has its own value. Good for a speed"]), cheat=cheat(("This sprite only", "Each clone has its own value"))),
    learn("New blocks", new_blocks(("my_define:send moth", "The steps of your own block go under this one."), (CALL, "Runs the steps with the values that you give it."), ("my_arg:height", "The value of the parameter. It only works under the define block.")), cheat=cheat(("my_define:send moth", "The steps of your block"), (CALL, "Runs your block"))),
    task("Build the block “send moth”", "<p>You move the job of placing a moth out of the clone's script and into your own block.</p>", s, "rescue-3", "rescue-4",
         [check("names", "my speed belongs to Moth only", "Delete my speed and make it again with This sprite only.", kind="variable", names=["my speed"], own="Moth"),
          check("uses", "You made a block and you use it", "Make a block in My Blocks and put it in the loop.", sprite="Moth", blocks=["my_call"]),
          check("uses", "Its parameters are used inside it", "Put height and speed into the boxes under the define block.", sprite="Moth", blocks=["my_arg"], min=2),
          check("runs", "It makes moths", "“make a clone of myself” must be the last step under define.", runs=[run({"type": "clones", "op": ">=", "value": 3, "fail": "In 6 seconds there were {got} moths."}, {"type": "sprite", "sprite": "Moth", "prop": "x", "op": "=", "value": -340, "fail": "Your block should jump to x −340 first, but Moth is at x {got}."}, seconds=6)]),
          check("runs", "The moths reach the other side or the lantern", "In the clone's script, go forward by my speed.", runs=[run({"type": "ran", "block": "ct_clone_remove", "op": ">=", "value": 1, "fail": "No moth has arrived after 20 seconds. Do they go forward by my speed?"}, seconds=20)])],
         "Under define send moth there are three steps: jump to x −340 y height, make my speed equal speed, make a clone of myself.", "Clackety has learned a new word from you.", sprite="Juno", allowed=A4),
    learn("What Moth's scripts look like now", "<p>Read the loop: send moth, wait. The details are in the define block, where they do not disturb you.</p>", image=pic("script-rescue-4.webp", "Moth's three scripts. When Go is pressed: disappear, repeat 12 times send moth with a random height and a random speed, wait 1.5. Define send moth height speed: jump to x minus 340 y height, make my speed equal speed, make a clone of myself. When I begin as a clone: appear, fly by my speed, check the lantern and remove this clone.")),
    quiz("“draw star with size 50”. What is the parameter?", ["size", "star", "draw", "with"], "The parameter is the value that you can change each time: the size."),
    quiz("Why is “my speed” for this sprite only?", ["So that each clone keeps its own speed", "So that the speed can never change", "So that Juno can read it aloud", "So that it does not show on the stage"], "A variable for all sprites has only one value. All moths would fly at the speed of the last one."),
    fill("Tap the words to finish each sentence.", ["The steps go under the [[define]] block.", "A value that you give is a [[parameter]].", "Each clone keeps a variable for [[this sprite only]].", "Your own blocks are in [[My Blocks]]."], ["Events", "all sprites"], "Define it once, and use it as often as you like."),
    mistakes(["All moths have the same speed.", "The clone still goes forward 8. Put the block my speed in the box."], ["The parameter gives 0.", "It is outside the define script. It only works under “define”."], ["Too much was deleted.", "You dragged the block to the bin with everything under it. Undo, and use Delete block in the menu."],
             remember=["A custom block gives a name to some steps.", "Parameters let the same block do different things.", "“This sprite only” gives each clone its own value."]))

# ---------- 5. Ink: and, not ----------
A5 = A4 + ["op_and", "op_not", "se_mouse_down", "mo_y", "mo_add_y"]
s = Steps()
s.make("variable", "lives")
s.add(f"From {cat('data')}, drag {B('va_set')} straight under Juno's {B(GO)} and choose <strong>lives</strong> in its list.", ("drag", "va_set", "under", GO, None, "sl"), ("choose", "sl", "VAR", "lives"))
s.type("sl", {"VALUE": 3}, f"Type {typed(3)} in its white box.")
s.sprite("Lantern")
s.drag(ELSE, "under", "mo_jump_to", at=f"under {B('mo_jump_to', TARGET='pointer')}, inside the loop")
s.drag("se_mouse_down", "slot", ELSE, slot="COND")
s.drag("lo_costume", "in", ELSE, name="c1", slot="DO", at="into the first open part")
s.choose("c1", "COSTUME", "bright", see="It is the picture without sparkles. In your game this is the covered lantern.")
s.drag("lo_costume", "in", ELSE, name="c2", slot="ELSE", at="into the second open part")
s.choose("c2", "COSTUME", "glint", chip="the new costume block", see="It is the picture with sparkles: the shining lantern.")
s.sprite("Moth")
s.drag("op_and", "new", see="It has two gaps with pointed ends.")
s.add("Drag the question <strong>am I touching Lantern?</strong> out of the <strong>if</strong> block into the first gap of the and block.", ("move", "se_touch_sprite@ct_if", "slot", "op_and", "A"), see="Take the one in the if block, not the one in the loop.")
s.drag("op_not", "slot", "op_and", slot="B", at="into the second gap of the and block")
s.drag("se_mouse_down", "slot", "op_not", slot="A")
s.add("Drag the whole and block into the gap of the if block.", ("move", "op_and", "slot", IF, "COND"), see="Now a moth is only saved by a lantern that shines.")
s.sprite("Murk")
s.drag(GO, "new")
s.drag("lo_hide", "under", GO)
s.drag("ct_repeat", "under", "lo_hide")
s.type("ct_repeat", {"TIMES": 12})
s.drag("ct_clone", "in", "ct_repeat", slot="DO")
s.drag("ct_wait", "under", "ct_clone")
s.type("ct_wait", {"SECS": 3})
s.drag("ct_clone_start", "new")
s.drag("mo_jump_xy", "under", "ct_clone_start")
s.type("mo_jump_xy", {"Y": 215}, f"Type {typed(215)} for y.", see="That is just above the stage.")
s.drag("op_random", "slot", "mo_jump_xy", slot="X", at="into the white box for x")
s.type("op_random", {"A": -280, "B": 280}, f"Type {typed(-280)} and {typed(280)} in its two boxes.")
s.drag("lo_show", "under", "mo_jump_xy")
s.drag(UNTIL, "under", "lo_show")
s.drag("op_less", "slot", UNTIL, slot="COND")
s.drag("mo_y", "slot", "op_less", slot="A", at="into the first box of the &lt; block")
s.type("op_less", {"B": -190}, f"Type {typed(-190)} in the second box of the &lt; block.")
s.drag("mo_add_y", "in", UNTIL, slot="DO")
s.type("mo_add_y", {"DY": -5}, see="The ink falls 5 in each round.")
s.drag(IF, "under", "mo_add_y")
s.drag("op_and", "slot", IF, slot="COND")
s.drag("se_touch_sprite", "slot", "op_and", slot="A", at="into the first gap of the and block")
s.choose("se_touch_sprite", "TARGET", "Lantern")
s.drag("op_not", "slot", "op_and", slot="B", at="into the second gap of the and block")
s.drag("se_mouse_down", "slot", "op_not", slot="A")
s.drag("va_add", "in", IF, slot="DO")
s.choose("va_add", "VAR", "lives")
s.type("va_add", {"AMOUNT": -1}, f"Type {typed(-1)} in its white box.")
s.drag("sn_play", "under", "va_add")
s.choose("sn_play", "SOUND", "Zap")
s.drag("ct_clone_remove", "under", "sn_play", name="g1", see="This drop is used up.")
s.drag("ct_clone_remove", "under", UNTIL, name="g2", at="under the whole loop", see="This one is for drops that have reached the ground.")
s.add("Press <strong>Go</strong>. Let an ink blot hit the shining lantern, then hold down the mouse button when the next one comes.", ("press", "btn-go"), ("point-stage", 0, 0), ("wait", 4), ("mouse", "down"), ("wait", 1), ("mouse", "up"), see="A shining lantern loses a life. A covered one does not.")
s.submit()
L5 = lesson("and-not", "Moth Rescue 5: And, Not", "Add falling ink and let the player cover the lantern. For this you need and and not.",
    learn("Cover the lantern!", goal("You can use and and not to make exact conditions.") + "<p>Ink blots fall from the sky. If one hits the shining lantern, you lose a life. To protect it, hold down the mouse button: the lantern is covered. But a covered lantern does not save moths. So you must choose the right moment.</p>"
          + bullets("Shining: good for moths, bad when ink falls.", "Covered: safe from ink, but moths fly past.")),
    learn("And: both must be true", f"<p>When does ink take a life? When it touches the lantern <strong>and</strong> the lantern is <strong>not</strong> covered. Both must be true.</p>"
          + table(["Touching?", "Button down?", "not button down", "touching and not button down"], ["true", "false", "true", "<strong>true</strong>: lose a life"], ["true", "true", "false", "false: safe"], ["false", "false", "true", "false: safe"], ["false", "true", "false", "false: safe"])
          + bullets(f"{B('op_and')} is true only if both sides are true.", f"{B('op_not')} turns true into false, and false into true."),
          image=pic("and-not.webp", "An if block with the condition: am I touching Lantern, and, not is the mouse button down."), cheat=cheat(("op_and", "True only if both sides are true"), ("op_not", "Turns true into false and false into true"))),
    learn("New blocks", new_blocks(("op_and", "True only if both conditions are true."), ("op_not", "Turns the answer round."), ("se_mouse_down", "True while the mouse button is down or a finger is on the stage."), ("mo_y", "How high the sprite is now."), ("mo_add_y", "Moves the sprite up. A minus number moves it down.")), cheat=cheat(("se_mouse_down", "True while the button is down"), ("mo_add_y", "Moves me up, or down with a minus"))),
    task("Let it rain ink", "<p>This is the longest task so far. It has four parts: Juno gets lives, Lantern a cover, Moth a better condition, and Murk two scripts. You have built scripts like Murk's before.</p>", s, "rescue-4", "rescue-5",
         [check("runs", "The game starts with 3 lives", "Make a variable lives and set it to 3 in Juno's script.", runs=[run({"type": "variable", "name": "lives", "op": "=", "value": 3, "tol": 0, "fail": "After Go there should be 3 lives, but there are {got}."}, seconds=0.5, inputs=[{"at": 0, "pointer": [-300, 190]}])]),
          check("runs", "The lantern is covered while the mouse button is down", "Lantern needs “if is the mouse button down? do … otherwise …” in its loop.", runs=[run({"type": "sprite", "sprite": "Lantern", "prop": "costume", "op": "=", "value": "bright", "fail": "The button is down, but Lantern wears {got}. It should wear bright."}, seconds=2, inputs=[{"at": 0, "pointer": [-300, 190]}, {"at": 1, "down": True}]), run({"type": "sprite", "sprite": "Lantern", "prop": "costume", "op": "=", "value": "glint", "fail": "The button is up, but Lantern wears {got}. It should wear glint."}, seconds=2, inputs=[{"at": 0, "pointer": [-300, 190]}, {"at": 0.5, "down": True}, {"at": 1, "down": False}])]),
          check("runs", "Ink takes a life when it hits the shining lantern", "In Murk's clone script, add −1 onto lives inside the if block.", any=True, runs=[run({"type": "variable", "name": "lives", "op": "<", "value": 3, "fail": "Ink fell for 30 seconds, but there are still {got} lives."}, seconds=30, seed=k, inputs=[{"at": 0, "pointer": [x, 0]}]) for k, x in ((1, 0), (2, 100), (3, -100), (4, 200), (5, -200), (6, 50))]),
          check("runs", "A covered lantern is safe", "Join the two conditions with “and”, and put “not” in front of the mouse button.", runs=[run({"type": "variable", "name": "lives", "op": "=", "value": 3, "tol": 0, "fail": "The lantern was covered all the time, but only {got} lives are left."}, seconds=30, seed=k, inputs=[{"at": 0, "pointer": [x, 0]}, {"at": 0, "down": True}]) for k, x in ((1, 0), (2, 100), (3, -100))]),
          check("uses", "Moths are only saved by a shining lantern", "In Moth's if block, use “and” and “not” too.", sprite="Moth", blocks=["op_and"])],
         "The condition is: am I touching Lantern? and not is the mouse button down? The block “not” goes inside the second gap of “and”.", "Danger from above!", sprite="Juno", allowed=A5),
    learn("What Murk's scripts look like now", "<p>Compare them with Moth's scripts. The plan is the same: a factory that hides, and clones that live and end.</p>", image=pic("script-rescue-5.webp", "Murk's two scripts. The first: when Go is pressed, disappear, repeat 12 times make a clone of myself and wait 3 sec. The second: when I begin as a clone, jump to a random x and y 215, appear, keep going until my y is less than minus 190: add minus 5 to y, and if touching Lantern and not mouse button down, add minus 1 onto lives, play Zap, remove this clone. At the end, remove this clone.")),
    quiz("“It is Saturday and it is sunny.” When is this true?", ["Only on a sunny Saturday", "On every Saturday", "On every sunny day", "On a rainy Saturday"], "And needs both sides to be true at the same time."),
    quiz("The mouse button is up. What is “not is the mouse button down?”", ["true", "false", "up", "It has no value"], "The button is not down, so the question gives false. Not turns false into true."),
    fill("Tap true or false for each one.", ["true and false is [[false]]", "true and true is [[true]]", "not false is [[true]]", "true or false is [[true]]"], ["false"], "And needs both, or needs one, and not turns the answer round."),
    mistakes(["You lose all lives at once.", "“remove this clone” is missing in the if block. The same drop hits you again and again."], ["The cover works the wrong way round.", "“not” is missing, or it is around the wrong question."], ["Ink never falls.", "Is the number in “add … to y” −5 and not 5? Does the clone appear?"],
             remember=["And: both must be true. Or: one is enough.", "Not turns true into false and false into true."]))

# ---------- 6. Find the bug ----------
s = Steps()
s.go("Juno stays silent for a second, says the four names, and then says Moths: 1. But there are four moths!", 8)
s.add("Press the arrow at the bottom right, <strong>Open panel</strong>.", ("press", "btn-panel-close"))
s.add("Press <strong>Debugger</strong>.", ("press", "tab-debugger"), see="You see the buttons Step, Run slowly, Pause and Stop.")
s.add("Press <strong>Step</strong> three times.", ("press", "dbg-step"), ("press", "dbg-step"), ("press", "dbg-step"), see="Each time, one block runs. The panel tells you which block just ran, and which one is next.")
s.add("Press <strong>Run slowly</strong> and watch the table with n and total. When you see a warning, press <strong>Stop</strong> in the panel.", ("press", "dbg-slow"), ("wait", 6), ("press", "dbg-stop"), see="The warning says: names has no item 0. The first bug is found!")
s.type("ct_count", {"FROM": 1}, f"Lists begin with item 1. Type {typed(1)} in the first white box of {B('ct_count:n')}.")
s.add("Press <strong>Run slowly</strong> again. This time, look only at total.", ("press", "dbg-slow"), ("wait", 11), ("press", "dbg-stop"), see="It becomes 1, and then it stays 1. It should grow. The second bug!")
s.drag("va_add", "under", "va_set#2", at="under the last block in the loop")
s.choose("va_add", "VAR", "total")
s.add(f"Click the block <strong>make total equal 1</strong> with the right mouse button and choose <strong>Delete block</strong>.", ("menu", "va_set#2", "Delete block"), see="Only add 1 onto total is left.")
s.go("Juno says all four names, and then Moths: 4.", 7.5)
s.submit()
L6 = lesson("find-the-bug", "Moth Rescue 6: Find the Bug", "Use the Debugger to find two mistakes in a program and fix them.",
    learn("Every programmer makes mistakes", goal("You can use the Debugger to find a mistake and fix it.") + "<p>A mistake in a program is called a <strong>bug</strong>. To find and fix it is called <strong>debugging</strong>. Even the best programmers do it every day, so here is a plan:</p><!--term-->" + numbers("What <strong>should</strong> happen?", "What <strong>does</strong> happen?", "Where is the first block that does something else than you expect?", "Change <strong>one</strong> thing and test again."),
          terms=[term("Bug", "A mistake in a program."), term("Debugging", "Finding and fixing bugs.")], cheat=cheat(("Bug", "A mistake in a program"), ("Debugging", "Finding and fixing mistakes"))),
    learn("The Debugger", "<p>A program runs too fast to watch. The Debugger makes it slow.</p>" + table(["Number", "Part", "What it does"], ["1", "<strong>Step</strong>", "Runs one block (or press the F8 key)"], ["2", "<strong>Run slowly</strong>", "Runs block after block by itself"], ["3", "<strong>Pause</strong>", "Stops for a moment. Then it is called Carry on"], ["4", "<strong>Stop</strong>", "Ends the program"], ["5", "<strong>Time per block</strong>", "How slowly it runs"], ["6", "<strong>Block report</strong>", "Which block just ran, and which one is next"], ["7", "<strong>Warnings</strong>", "Things that look wrong"], ["8", "<strong>Variables and lists</strong>", "Every value, right now"]),
          image=pic("debugger-parts.webp", "The Debugger with eight numbers. 1, Step. 2, Run slowly. 3, Pause. 4, Stop. 5, the slider Time per block. 6, the report about the block that just ran. 7, a warning: names has no item 0. 8, the table with the variables n and total and the list names."), cheat=cheat(("Step (F8)", "Runs one block"), ("Run slowly", "Runs block after block"), ("Warnings", "Things that look wrong"))),
    learn("More ways to find a bug", bullets("<strong>Say it:</strong> put a say block in the script and let it show a variable.", "<strong>Take it apart:</strong> pull off the lower half of a script. Does the upper half work?", "<strong>Read it aloud:</strong> explain each block to somebody, or to a rubber duck. Many bugs show up while you talk.", "<strong>Add a comment:</strong> right click a block and choose Add a comment, to write down what it should do.", "<strong>Read the Python:</strong> the Python tab shows the same program as text. Sometimes that makes a mistake easy to see.")),
    task("Two bugs in the roll call", "<p>This is a small practice project, not your game. Juno should say four names and then <strong>Moths: 4</strong>. It has two bugs. The steps help you to find them.</p>", s, "roll-call-bugs", "roll-call-fixed",
         [check("did", "You used Step and Run slowly", "Open the Debugger and press Step, then Run slowly.", press=["dbg-step", "dbg-slow"]),
          check("runs", "The loop starts with item 1", "The loop asks for item 0. Count from 1.", runs=[run({"type": "ran", "block": "li_item", "op": "=", "value": 4, "fail": "The loop runs {got} times. It should run 4 times, once for each name."}, {"type": "says-order", "sprite": "Juno", "texts": NAMES, "fail": "Juno should say all four names. Juno said {got}."}, seconds=12)]),
          check("runs", "At the end Juno says Moths: 4", "In the loop, add 1 onto total. Do not make it equal 1.", runs=[run({"type": "says", "sprite": "Juno", "text": "Moths: 4", "fail": "At the end Juno should say Moths: 4. Juno said {got}."}, seconds=12)])],
         "“make total equal 1” puts a 1 in the box each time. To count, you need a block that adds.", "You are a bug hunter now.", sprite="Juno", allowed=A5),
    learn("The fixed program", "<p>Two small changes: from 0 to 1, and from make to add. Most bugs are small like that. The hard part is to find them.</p>", image=pic("script-roll-call.webp", "Juno's fixed script. The loop says count with n from 1 to number of items in names. Inside it are the say block and add 1 onto total. At the end Juno says join Moths with total.")),
    quiz("What does Step do?", ["It runs one block", "It runs the whole program", "It deletes one block", "It adds a new sprite"], "Step runs one block and then waits, so you can look at every value."),
    quiz("You found a possible mistake. What is the best next step?", ["Change that one thing and test again", "Change five things and test again", "Delete the script and begin again", "Press Go until it works by itself"], "If you change one thing at a time, you know what helped."),
    fill("Tap the words to finish each sentence.", ["A mistake in a program is a [[bug]].", "To run one block, press [[Step]].", "Things that look wrong are under [[Warnings]].", "The table shows every [[variable]]."], ["costume", "backdrop"], "Look, think, change one thing, test."),
    mistakes(["The Debugger shows nothing.", "Press Step or Run slowly. It shows the program only while it runs."], ["Run slowly is too slow.", "Move the slider Time per block to the left."], ["You fixed one bug, but the result is still wrong.", "There may be a second one. Begin again with the first question: what should happen?"],
             remember=["What should happen, and what does happen?", "Change one thing at a time.", "Read the warnings in the Debugger."]))

# ---------- 7. Win or lose ----------
A7 = A5 + ["ct_wait_until"]
s = Steps()
s.make("message", "finish")
s.add(OUT, *ZOOM, see="You see Juno's whole script.")
s.drag("ct_wait_until", "under", "ct_count", at="under the counting loop, at the end of the script")
s.add(BACK, ("press", "btn-zoom-reset"))
s.drag("op_or", "slot", "ct_wait_until", name="or1", slot="COND")
s.drag("op_less", "slot", "or1", name="l1", slot="A", at="into the first gap of the or block")
s.drag("va_get:lives", "slot", "l1", slot="A", at="into the first box of the &lt; block")
s.type("l1", {"B": 1}, f"Type {typed(1)} in its second box.")
s.drag("op_greater", "slot", "or1", name="g1", slot="B", at="into the second gap of the or block")
s.drag("li_length", "slot", "g1", name="n1", slot="A", at="into the first box of the &gt; block")
s.choose("n1", "LIST", "rescued", chip="the new block")
s.type("g1", {"B": 4}, f"Type {typed(4)} in its second box.", see="Read it: hold on until lives &lt; 1 or number of items in rescued &gt; 4.")
s.drag("ev_send", "under", "ct_wait_until", name="sf")
s.choose("sf", "MESSAGE", "finish")
s.drag(ELSE, "under", "sf")
s.drag("op_less", "slot", ELSE, name="l2", slot="COND")
s.drag("va_get:lives", "slot", "l2", slot="A", at="into the first box of the new &lt; block")
s.type("l2", {"B": 1}, f"Type {typed(1)} in its second box.")
s.drag("lo_say", "in", ELSE, name="w1", slot="DO", at="into the first open part")
s.type("w1", {"TEXT": "The ink won. Press Go to try again."}, f"Type {typed('The ink won. Press Go to try again.')} in its white box.")
s.drag("lo_say", "in", ELSE, name="w2", slot="ELSE", at="into the second open part")
s.drag("op_join", "slot", "w2", name="j", slot="TEXT", at="into the white box of the new say block")
s.type("j", {"A": "You rescued "}, f"Type {typed('You rescued ')} in its first box, with a space at the end.")
s.drag("li_get:rescued", "slot", "j", slot="B", at="into its second box", see="A list block gives all its items, with commas between them.")
s.add(f"Click the word <strong>or</strong> in Juno's script. Press <kbd>Ctrl</kbd> and <kbd>C</kbd> together (<kbd>⌘</kbd> and <kbd>C</kbd> on a Mac).", ("copy", "or1"), see="You have copied the whole condition. No keyboard? Skip the steps with Ctrl. Build the condition again for Moth and for Murk instead: lives &lt; 1 or number of items in rescued &gt; 4.")
s.sprite("Moth")
s.add("Click an empty place in the workspace, then press <kbd>Ctrl</kbd> and <kbd>V</kbd> together.", ("paste", "or2"), see="The condition is in Moth's workspace.")
s.drag(UNTIL, "under", "lo_hide", name="u1", at=f"between {B('lo_hide')} and {B('ct_repeat')}")
s.add("Drag the copied condition into the gap of the new loop.", ("move", "or2", "slot", "u1", "COND"), see="Moth makes moths until the game is over.")
s.add(f"Drag {B(CALL)} from the old loop into the new one.", ("move", "my_call", "in", "u1"), see="The wait block comes along.")
s.add(f"Click the word <strong>repeat</strong> with the right mouse button and choose <strong>Delete block</strong>.", ("menu", "ct_repeat", "Delete"), see="The empty loop is gone.")
s.drag("ev_message", "beside", name="mm", at="to an empty place beside the other scripts")
s.choose("mm", "MESSAGE", "finish")
s.drag("ct_clone_remove", "under", "mm", name="mg", see="Clones hear messages too! They all disappear.")
s.sprite("Murk")
s.add("Click an empty place in the workspace, then press <kbd>Ctrl</kbd> and <kbd>V</kbd> again.", ("paste", "or3"), see="The same condition for Murk.")
s.drag(UNTIL, "under", "lo_hide", name="u2", at=f"between {B('lo_hide')} and {B('ct_repeat')}")
s.add("Drag the copied condition into the gap of the new loop.", ("move", "or3", "slot", "u2", "COND"))
s.add(f"Drag {B('ct_clone')} from the old loop into the new one.", ("move", "ct_clone", "in", "u2"))
s.add(f"Delete the empty {B('ct_repeat')} with its menu.", ("menu", "ct_repeat", "Delete"))
s.drag("ev_message", "beside", name="km", at="to an empty place beside the other scripts")
s.choose("km", "MESSAGE", "finish")
s.drag("ct_clone_remove", "under", "km", name="kg")
s.add("Press <strong>Go</strong> and play until you win or lose.", ("press", "btn-go"), ("point-stage", -150, 40), ("wait", 20), see="With 5 names in the list, Juno tells you who is safe. With 0 lives, the ink wins.")
s.submit()
L7 = lesson("win-or-lose", "Moth Rescue 7: Win or Lose", "Finish the game with an ending for winners and one for losers.",
    learn("Wait for the end", goal("You can end a game in two ways and stop all the clones.") + f"<p>The game is over when there are no lives left, <strong>or</strong> when 5 moths are safe. Juno is the referee. After the roll call, Juno waits with {B('ct_wait_until')}. As soon as the condition is true, Juno sends out <strong>finish</strong> and says the result.</p>",
          image=pic("rescue-won.webp", "The end of the game. The sky is empty. Juno says You rescued, and then the names of the moths.")),
    learn("Stop the clones", "<p>Two things must stop when the game is over:</p>" + bullets("The <strong>factories</strong>. Moth and Murk must not make new clones. Their loops get the same condition as Juno.", "The <strong>clones</strong> that are on the stage. A message reaches clones too, so “when I hear finish” can remove them all.") + f"<p>The condition is long. You build it once and copy it to the other sprites with the keyboard.</p>"),
    learn("New block", new_blocks(("ct_wait_until", "Waits until the condition is true, then goes on. It is like an empty loop."), ("li_get:rescued", "Everything in the list, with commas between the items.")), cheat=cheat(("ct_wait_until", "Waits until it is true"), ("li_get:rescued", "All the items of the list"))),
    task("Finish the game", "<p>This is your Moth Rescue again, not the practice project.</p>", s, "rescue-5", "rescue-6",
         [check("names", "There is a message called finish", "Open Events and press Make a message.", kind="message", names=["finish"]),
          check("runs", "The game ends when 5 moths are safe", "Juno should hold on until lives < 1 or number of items in rescued > 4, then send out finish.", any=True, runs=[run({"type": "message", "name": "finish", "fail": "5 moths are safe, but the message finish was not sent."}, {"type": "says", "sprite": "Juno", "text": "rescued", "fail": "When you win, Juno should say who is rescued. Juno said {got}."}, seconds=70, seed=k, inputs=[{"at": t, "pointer": [-250, y]} for t in range(0, 70, 2) for y in ((-40, 0, 40, 80, 120)[(t // 2 + k) % 5],)]) for k in (1, 2, 3, 4, 5, 6)]),
          check("runs", "The game ends when there are no lives", "The first part of Juno's “if … otherwise” is for lives < 1.", any=True, runs=[run({"type": "message", "name": "finish", "fail": "All lives are gone, but the message finish was not sent."}, {"type": "variable", "name": "lives", "op": "<", "value": 1, "fail": "The lives are {got}."}, {"type": "never-says", "text": "rescued", "fail": "The player lost, but Juno said the words for winners."}, seconds=110, seed=k, inputs=[{"at": 0, "pointer": [x, 170]}]) for k, x in ((1, 0), (2, 100), (3, -100), (4, 50), (5, -50), (6, 150), (7, 20), (8, -20))]),
          check("uses", "The moths stop at the end", "Give Moth “when I hear finish” with “remove this clone”.", sprite="Moth", blocks=["ev_message"]), check("uses", "The ink stops at the end", "Give Murk “when I hear finish” with “remove this clone”.", sprite="Murk", blocks=["ev_message"]),
          check("uses", "New clones stop too", "Moth's first loop should be “keep going until”, with the same condition as Juno.", sprite="Moth", blocks=["ct_until"], min=2)],
         "The condition is the same in three places: lives < 1 or number of items in rescued > 4.", "Moth Rescue is finished. You are an advanced Clackety programmer!", sprite="Juno", allowed=A7),
    learn("Your finished game", "<p>You used lists, clones, your own block with parameters, and, or, not and the Debugger. Save it with <strong>Project</strong>, then <strong>Save to a file</strong>.</p>" + shots(shot("script-rescue-6-juno.webp", "Juno's finished script: set lives, empty both lists, fill names, call the roll, hold on until the game is over, send out finish, and say who won.", "Juno"), shot("script-rescue-6-moth.webp", "Moth's four finished scripts: the factory with keep going until, define send moth, the life of a clone, and when I hear finish remove this clone.", "Moth"), shot("script-rescue-6-murk.webp", "Murk's three finished scripts: the factory, the life of an ink clone, and when I hear finish remove this clone.", "Murk"), shot("script-rescue-6-lantern.webp", "Lantern's script: keep going forever, jump to pointer, and wear bright if the mouse button is down, otherwise glint.", "Lantern"))
          + '<p>Compare your work with ours: <a href="../files/clackety-course/rescue-6.clackety.json" download="moth-rescue.clackety.json">download our finished Moth Rescue</a> and open it in <a href="../clackety/">Clackety</a>.</p>', image=pic("rescue-finished.webp", "The finished game Moth Rescue. Purple moths fly over the roofs of a city towards a shining gem. An ink blot falls from above. Juno stands on the left. A box shows the names of the rescued moths and another box shows the lives.")),
    quiz("Which sprites and clones hear a message?", ["All sprites and all clones", "All sprites, but no clones", "Only the clones of one sprite", "Only hidden sprites"], "A message reaches everybody, also clones."),
    quiz("lives is 2 and rescued has 5 items. What is “lives < 1 or number of items in rescued > 4”?", ["true", "false", "5", "2"], "The left side is false, but 5 > 4 is true. One true side is enough for or."),
    fill("Tap the words to finish each sentence.", ["To wait for a condition, use [[hold on until]].", "To tell everybody, use [[send out]].", "Clones end with [[remove this clone]].", "To copy a block, press Ctrl and [[C]]."], ["Z", "appear"], "One referee, one message, and everybody stops."),
    mistakes(["The game is over at once.", "Is “make lives equal 3” at the very top of Juno's script? Moth and Murk look at lives as soon as they start."], ["Moths still appear after the end.", "Moth's factory loop still says “repeat 12 times”."], ["Ctrl and V does nothing.", "Click an empty place in the workspace first, then press the keys."],
             remember=["Let one sprite be the referee.", "Stop the factory and remove the clones.", "Copy a block to another sprite with Ctrl C and Ctrl V."]))

SECTION = {"number": 3, "title": "Advanced: Moth Rescue", "lessons": [L1, L2, L3, L4, L5, L6, L7]}
