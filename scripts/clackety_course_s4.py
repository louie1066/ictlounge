"""Code with Clackety, Section 4: the final project (Treasure Dive). See clackety_course_lib.py.
The learner builds alone: each numbered line of a task is a requirement, with two hints that stay closed. Work.steps holds the detailed steps:
they are the solution in the help ladder, and scripts/test_clackety_course.py builds the project with them."""
from clackety_course_lib import *
from clackety_course_s1 import did
from clackety_course_s2 import UNTIL, IF, ELSE, GO
from clackety_course_s3 import A7 as ALL, ZOOM, OUT, BACK, items

MINE["drop gem"] = "drop gem place … speed …"
ANSWER = ["Ada"]


class Work(Steps):
    """Detailed steps, put together in requirements: need(text, hint 1, hint 2) starts one."""
    def __init__(self):
        super().__init__()
        self.needs = []

    def need(self, text, first, second=""):
        self.needs.append((text, first, second, len(self.items)))

    def ask(self):
        """The task as the learner sees it: a Steps object with the requirements and all the actions."""
        out, ends = Steps(), [n[3] for n in self.needs[1:]] + [len(self.items)]
        for (text, first, second, at), end in zip(self.needs, ends):
            hints = "".join(f'<details class="pc-hint clk-hint"><summary>{name}</summary><p>{words}</p></details>' for name, words in (("Hint 1: where to look", first), ("Hint 2: how to build it", second)) if words)
            out.add(f'{text}<div class="clk-hints">{hints}</div>', *[a for group in self.actions[at:end] for a in group])
        return out


def lesson_link(number, ident, words):
    return f'<a href="{ident}.html">Lesson {number}: {words}</a>'


# ---------- 1. Plan ----------
w = Work()
w.need("Make two variables, <strong>air</strong> and <strong>lives</strong>, and two lists, <strong>treasure</strong> and <strong>kinds</strong>.", f"You did this in {lesson_link(10, 'keep-score', 'Variables')} and {lesson_link(17, 'lists', 'Lists')}.", f"Open {cat('data')}. Press Make a variable two times and Make a list two times. They are for all sprites.")
w.make("variable", "air")
w.make("variable", "lives")
w.make("list", "treasure")
w.make("list", "kinds")
w.need("Make two messages, <strong>dive</strong> and <strong>surface</strong>.", f"You did this in {lesson_link(15, 'send-messages', 'Send Messages')}.", f"Open {cat('events')} and press Make a message.")
w.make("message", "dive")
w.make("message", "surface")
w.need("When Go is pressed, Tock sets <strong>air</strong> to 900 and <strong>lives</strong> to 3.", f"You need {B(GO)} and {B('va_set')} two times.", "Under “when Go is pressed”: make air equal 900, make lives equal 3.")
w.sprite("Tock")
w.drag(GO, "new")
w.drag("va_set", "under", GO, name="s1")
w.choose("s1", "VAR", "air")
w.type("s1", {"VALUE": 900})
w.drag("va_set", "under", "s1", name="s2", at="under it")
w.choose("s2", "VAR", "lives", chip="the new block")
w.type("s2", {"VALUE": 3}, f"Type {typed(3)} in its white box.")
w.need("Then Tock empties both lists and puts four words into <strong>kinds</strong>: pearl, coin, shell and ruby.", f"You need {B('li_clear')} two times and {B('li_add')} four times.", "Empty treasure, empty kinds, then put pearl, coin, shell and ruby at the end of kinds. Build one put block and duplicate it.")
w.drag("li_clear", "under", "s2", name="c1")
w.choose("c1", "LIST", "treasure")
w.drag("li_clear", "under", "c1", name="c2", at="under it")
w.choose("c2", "LIST", "kinds", chip="the new block")
last = "c2"
for k, word in enumerate(("pearl", "coin", "shell", "ruby")):
    w.drag("li_add", "under", last, name=f"p{k}", at="to the end of the script")
    w.choose(f"p{k}", "LIST", "kinds", chip="the new block")
    w.type(f"p{k}", {"ITEM": word}, f"Type {typed(word)} in its white box.")
    last = f"p{k}"
w.need("Then Tock jumps to x 0 and y −60.", f"You need {B('mo_jump_xy')}. The minus sign is on your keyboard.")
w.drag("mo_jump_xy", "under", last, at="to the end of the script")
w.type("mo_jump_xy", {"X": 0, "Y": -60})
w.need("Press <strong>Go</strong> to test. Then press <strong>Submit</strong>.", "Look at the boxes on the stage. air is 900, lives is 3 and kinds has four items.")
w.add("Press <strong>Go</strong>.", ("press", "btn-go"), ("wait", 1), see="air is 900, lives is 3 and kinds has four items.")
REQUIRE = numbers(
    "<strong>Set-up:</strong> the game starts with 900 air, 3 lives, an empty list treasure and four words in the list kinds.",
    "<strong>Name:</strong> Tock asks for the diver's name. After the answer, Tock sends out dive and the game begins.",
    "<strong>Swim:</strong> while there is air and there are lives, the four arrow keys move Tock. Tock cannot leave the stage, and uses 1 air in each round.",
    "<strong>Gems:</strong> gems fall from the top, each at its own place and speed. You make the block drop gem for this.",
    "<strong>Collect:</strong> a gem that touches Tock disappears and plays Coin. One of the four kinds, chosen by chance, goes into the list treasure.",
    "<strong>Ink:</strong> ink blots drift from left to right. A blot that touches Tock takes one life and plays Zap.",
    "<strong>Hide:</strong> while the space key is down, Tock hides in its shell and the ink cannot take a life.",
    "<strong>End:</strong> when air or lives are used up, Tock sends out surface. All gems and all ink disappear.",
    "<strong>Result:</strong> Tock says the name and how many treasures were found. With more than 4, Tock says What a haul! With 4 or fewer, Tock says Press Go to dive again.")
SKILLS = table(["What you need", "Learned in"],
               ["Start with Go, jump to a place, play a sound", lesson_link(6, "set-the-scene", "Set the Scene") + ", " + lesson_link(8, "add-a-moth", "Add a Moth and Sound")],
               ["Variables for air and lives", lesson_link(10, "keep-score", "Variables")],
               ["Steer with keys, stay on the stage", lesson_link(11, "steer-the-rocket", "Steer with the Arrow Keys")],
               ["Touching, random numbers", lesson_link(12, "collect-gems", "Collect Gems")],
               ["Loops that end, &lt; and &gt;", lesson_link(13, "run-out-of-fuel", "Run Out of Fuel")],
               ["If … otherwise", lesson_link(14, "murk-the-chaser", "Murk the Chaser")],
               ["Messages, hide and show", lesson_link(15, "send-messages", "Send Messages")],
               ["Ask for a name, join words", lesson_link(16, "name-and-final-score", "Name and Final Score")],
               ["Lists", lesson_link(17, "lists", "Lists")],
               ["Clones", lesson_link(18, "clones", "Clones")],
               ["A random item, or", lesson_link(19, "lantern", "The Lantern")],
               ["Your own block with parameters", lesson_link(20, "your-own-block", "Your Own Block")],
               ["And, not", lesson_link(21, "and-not", "And, Not")],
               ["Find mistakes", lesson_link(22, "find-the-bug", "Find the Bug")],
               ["Stop all the clones at the end", lesson_link(23, "win-or-lose", "Win or Lose")])


def var(name, op, value, fail):
    return {"type": "variable", "name": name, "op": op, "value": value, "tol": 0, "fail": fail}


L1 = lesson("plan-treasure-dive", "Treasure Dive 1: Plan", "Read what the game must do, find the skills that you need, and build the set-up on your own.",
    learn("Your final project", goal("You can read a list of requirements and plan a program.") + "<p>This time you are the programmer, and nobody tells you which block comes next. The game is called <strong>Treasure Dive</strong>. Tock dives to the sea bed and collects gems, but there is not much air, and ink blots drift through the water.</p><!--term--><p>There are different ways to build it. Yours can look different from ours, as long as it does everything on the list.</p>",
          image=pic("dive-finished.webp", "The finished game Treasure Dive. Tock swims over the sea bed. Two gold gems fall from above and two purple ink blots drift through the water. Boxes at the top show air and lives."),
          terms=[term("Requirement", "Something that a program must do.")], cheat=cheat(("Requirement", "Something that a program must do"))),
    learn("The requirements", "<p>Your game is finished when all nine lines are true:</p>" + REQUIRE),
    learn("You know all of this already", "<p>Nothing in this project is new. If you forget something, go back to the lesson and look at it again.</p>" + SKILLS),
    learn("Who does what?", "<p>Programmers plan before they build. A good first question is: which sprite does which job?</p>" + table(["Sprite", "Jobs", "Messages"], ["Tock", "Set-up, question, swimming, result", "Sends dive and surface"], ["Gem", "Makes clones that fall and can be collected", "Hears dive and surface"], ["Murk", "Makes clones that drift and take lives", "Hears dive and surface"])
          + "<p>Then build one part, test it, and go on with the next. Do not build everything at once.</p>"),
    task("Build the set-up", "<p>The three sprites and the sea bed are ready. Each number is something that your program must do. If you are stuck, open Hint 1, and after that Hint 2.</p>", w.ask(), "dive-0", "dive-1",
         [check("names", "The variables are there", "Open Data and press Make a variable.", kind="variable", names=["air", "lives"]), check("names", "The lists are there", "Open Data and press Make a list.", kind="list", names=["treasure", "kinds"]),
          check("names", "The messages are there", "Open Events and press Make a message.", kind="message", names=["dive", "surface"]),
          check("runs", "air is 900 and lives is 3 at the start", "Set both variables under “when Go is pressed”.", runs=[run(var("air", "=", 900, "After Go, air should be 900, but it is {got}."), var("lives", "=", 3, "After Go, lives should be 3, but it is {got}."), seconds=0.5)]),
          check("runs", "The list kinds has four items", "Empty the list first, then put four words into it.", runs=[run(items("kinds", "=", 4, "The list kinds should have 4 items. Now it has: {got}."), seconds=0.5), run(items("kinds", "=", 4, "After a second Go the list kinds has: {got}. Empty it at the start."), seconds=1, inputs=[{"at": 0.4, "go": True}])])],
         "Everything goes into one script under “when Go is pressed”, on Tock.", "The set-up works. Now the fun part!", sprite="Tock", allowed=ALL, solution=w.plain()),
    quiz("Which one is a good requirement?", ["Ink that touches Tock takes one life", "The game should be nice to play", "Use a lot of purple blocks", "Work until it is finished"], "You can test it: either a life is gone or not. “Nice” cannot be tested."),
    quiz("Why do you build and test one part at a time?", ["Because a mistake is easier to find in a small new part", "Because Clackety can only save small programs", "Because sprites cannot run at the same time", "Because the computer needs a rest"], "If something goes wrong, you know that it is in the part that you just added."),
    fill("Tap the sprite that does each job.", ["Says the result: [[Tock]]", "Falls from the top: [[Gem]]", "Takes lives: [[Murk]]"], ["Juno", "Moth"], "Each sprite has its own jobs, and messages connect them."),
    mistakes(["You start with the most difficult part.", "Begin with the set-up. Then you can test all the other parts."], ["The list gets longer with every Go.", "Empty it first, then fill it."], ["The boxes of the lists cover the stage.", "They do not change the game. You can look at the list treasure and enjoy it!"],
             remember=["A requirement is something that you can test.", "Decide which sprite does which job.", "Build one part, test it, go on."]))

# ---------- 2. Build ----------
OVER = "air &lt; 1 or lives &lt; 1"


def over(w, loop, tag):
    """The condition air < 1 or lives < 1 in the gap of a loop."""
    w.drag("op_or", "slot", loop, name=tag + "o", slot="COND")
    for side, name, words in (("A", "air", "first"), ("B", "lives", "second")):
        w.drag("op_less", "slot", tag + "o", name=tag + side, slot=side, at=f"into the {words} gap of the or block")
        w.drag(f"va_get:{name}", "slot", tag + side, slot="A", name=f"{tag}{side}v", at="into the first box of the &lt; block")
        w.type(tag + side, {"B": 1}, f"Type {typed(1)} in its second box.")


t = Work()
t.need("After the set-up, Tock asks for the diver's name and then sends out <strong>dive</strong>.", f"Look at {lesson_link(16, 'name-and-final-score', 'Name and Final Score')}.", f"At the end of the script: {B('se_ask')}, then {B('ev_send')} with dive.")
t.drag("se_ask", "under", "mo_jump_xy", at="to the end of Tock's script")
t.type("se_ask", {"QUESTION": "What is your name, diver?"}, f"Type {typed('What is your name, diver?')} in its white box.")
t.drag("ev_send", "under", "se_ask", name="sd")
t.choose("sd", "MESSAGE", "dive")
t.need("When Tock hears <strong>dive</strong>, a loop begins. It ends when air or lives are used up.", f"You need {B('ev_message')} and {B(UNTIL)} with {B('op_or')}.", f"The condition is: {OVER}.")
t.drag("ev_message", "new", name="hd")
t.choose("hd", "MESSAGE", "dive")
t.drag(UNTIL, "under", "hd")
over(t, UNTIL, "o")
t.need("In the loop, the four arrow keys move Tock, and Tock cannot leave the stage.", f"Look at {lesson_link(11, 'steer-the-rocket', 'Steer with the Arrow Keys')}.", "Four if blocks: if the key is down, set heading to 180 (left), 0 (right), 90 (up) or 270 (down), and go forward 6. Then bounce off the edges.")
t.drag(IF, "in", UNTIL, name="i1", slot="DO")
t.drag("se_key", "slot", "i1", name="k1", slot="COND")
t.choose("k1", "KEY", "left arrow")
t.drag("mo_set_heading", "in", "i1", name="h1", slot="DO")
t.type("h1", {"ANGLE": 180})
t.drag("mo_forward", "under", "h1", name="f1")
t.type("f1", {"DISTANCE": 6})
last = "i1"
for k, (word, angle) in enumerate((("right arrow", 0), ("up arrow", 90), ("down arrow", 270)), 2):
    t.add(f"Duplicate the first if block and drag the copy to the end of the loop.", ("menu", "i1", "Duplicate", f"i{k}"), ("move", f"i{k}", "under", last))
    t.choose(f"se_key#{k}", "KEY", word, chip="the copy")
    t.type(f"mo_set_heading#{k}", {"ANGLE": angle}, f"Type {typed(angle)} as its heading.")
    last = f"i{k}"
t.drag("mo_bounce", "under", last, at="under the last if block, inside the loop")
t.need("Each round of the loop uses 1 air.", f"You need {B('va_add')} with a minus number.", "At the end of the loop: add −1 onto air.")
t.drag("va_add", "under", "mo_bounce")
t.choose("va_add", "VAR", "air")
t.type("va_add", {"AMOUNT": -1}, f"Type {typed(-1)} in its white box.")
t.need("After the loop, Tock sends out <strong>surface</strong>.", "The block goes under the whole loop, not inside it.")
t.drag("ev_send", "under", UNTIL, name="ssf", at="under the whole loop")
t.choose("ssf", "MESSAGE", "surface")
t.need("When Tock hears <strong>surface</strong>, Tock says the name and the number of treasures for 3 seconds, for example <strong>Ada found: 3</strong>.", f"You need {B('lo_say_for')} with two join blocks. {B('li_length')} counts the treasure.", "Say: join “the answer” with (join “ found: ” with “number of items in treasure”).")
t.drag("ev_message", "new", name="hs")
t.choose("hs", "MESSAGE", "surface")
t.drag("lo_say_for", "under", "hs")
t.type("lo_say_for", {"SECS": 3}, f"Type {typed(3)} for the seconds.")
t.drag("op_join", "slot", "lo_say_for", name="j1", slot="TEXT", at="into its first white box")
t.drag("se_answer", "slot", "j1", slot="A", at="into the first box of the join block")
t.drag("op_join", "slot", "j1", name="j2", slot="B", at="into the second box of the join block")
t.type("j2", {"A": " found: "}, f"Type {typed(' found: ')} in the first box of the inner join block, with a space before and after.")
t.drag("li_length", "slot", "j2", name="n1", slot="B", at="into its second box")
t.choose("n1", "LIST", "treasure")
t.need("Then, with more than 4 treasures, Tock says <strong>What a haul!</strong> Otherwise Tock says <strong>Press Go to dive again.</strong>", f"You need {B(ELSE)} and {B('op_greater')}.", "If number of items in treasure > 4: say What a haul! in a bubble. Otherwise: say Press Go to dive again. in a bubble.")
t.drag(ELSE, "under", "lo_say_for")
t.drag("op_greater", "slot", ELSE, slot="COND")
t.drag("li_length", "slot", "op_greater", name="n2", slot="A", at="into the first box of the &gt; block")
t.choose("n2", "LIST", "treasure", chip="the new block")
t.type("op_greater", {"B": 4}, f"Type {typed(4)} in its second box.")
t.drag("lo_say", "in", ELSE, name="w1", slot="DO", at="into the first open part")
t.type("w1", {"TEXT": "What a haul!"}, f"Type {typed('What a haul!')} in its white box.")
t.drag("lo_say", "in", ELSE, name="w2", slot="ELSE", at="into the second open part")
t.type("w2", {"TEXT": "Press Go to dive again."}, f"Type {typed('Press Go to dive again.')} in its white box.")
t.need("Test it: press <strong>Go</strong>, type your name and swim. Then press <strong>Submit</strong>.", "To wait less, type a small number for air, test the end, and then type 900 again.")
t.add("Press <strong>Go</strong>, type a name, press the <kbd>Enter</kbd> key and swim.", ("press", "btn-go"), ("wait", 0.5), ("answer", "Ada"), ("wait", 0.5), ("hold", "ArrowLeft", 0.5), ("hold", "ArrowUp", 0.4))

g = Work()
g.need("The first Gem hides when Go is pressed. When it hears <strong>dive</strong>, a loop begins that ends when the game is over.", "The end condition is the same as Tock's. You can copy it with Ctrl C and Ctrl V.", f"Two scripts. When Go is pressed: disappear. When I hear dive: keep going until {OVER}.")
g.sprite("Gem")
g.drag(GO, "new")
g.drag("lo_hide", "under", GO)
g.drag("ev_message", "new", name="hd")
g.choose("hd", "MESSAGE", "dive")
g.drag(UNTIL, "under", "hd", name="u1")
over(g, "u1", "o")
g.need("Make your own block <strong>drop gem</strong> with the parameters <strong>place</strong> and <strong>speed</strong>, and a variable <strong>fall</strong> for Gem only.", f"Look at {lesson_link(20, 'your-own-block', 'Your Own Block')}.", f"{cat('myblocks')}, Make a block. {cat('data')}, Make a variable, This sprite only (Gem).")
g.make("variable", "fall", only="Gem")
g.add(f"Open {cat('myblocks')} and press <strong>Make a block</strong>.", ("tab", "myblocks"), ("button", "Make a block"))
g.add(f"Type {typed('drop gem')} as the name.", ("input", "#mb-name", "drop gem"))
g.add(f"Press <strong>Add a parameter</strong> and type {typed('place')}. Press it again and type {typed('speed')}.", ("text", "Add a parameter"), ("input", ".mb-param:nth-child(1) input", "place"), ("text", "Add a parameter"), ("input", ".mb-param:nth-child(2) input", "speed"))
g.add("Press <strong>OK</strong>, then <strong>Tidy blocks</strong>.", ("text", "OK"), ("wait", 0.4), ("press", "btn-tidy"))
g.need("The block drop gem jumps to the top at <strong>place</strong>, remembers the <strong>speed</strong> in fall, and makes a clone.", "It has three steps, like send moth in Moth Rescue.", "Jump to x place y 215, make fall equal speed, make a clone of myself.")
g.drag("mo_jump_xy", "under", "my_define", at="under the define block")
g.type("mo_jump_xy", {"Y": 215}, f"Type {typed(215)} for y.")
g.drag("my_arg:place", "slot", "mo_jump_xy", name="a1", slot="X", at="into the white box for x")
g.drag("va_set", "under", "mo_jump_xy", name="ms")
g.choose("ms", "VAR", "fall", chip="the new block")
g.drag("my_arg:speed", "slot", "ms", name="a2", slot="VALUE", at="into its white box")
g.drag("ct_clone", "under", "ms", at="to the end of this script")
g.need("In the loop, drop a gem at a random place with a random speed every 2 seconds.", "You need your own block, two random numbers and a wait block.", "Place: random between −280 and 280. Speed: random between −5 and −2. A minus number moves the gem down. Then wait 2 sec.")
g.drag("my_call:drop gem", "in", "u1", name="call", slot="DO")
g.drag("op_random", "slot", "call", name="r1", slot="P1", at="into the box for place")
g.type("r1", {"A": -280, "B": 280}, f"Type {typed(-280)} and {typed(280)} in its two boxes.")
g.drag("op_random", "slot", "call", name="r2", slot="P2", at="into the box for speed")
g.type("r2", {"A": -5, "B": -2}, f"Type {typed(-5)} and {typed(-2)} in its two boxes.")
g.drag("ct_wait", "under", "call")
g.type("ct_wait", {"SECS": 2})
g.need("Each clone appears and falls by <strong>fall</strong> until it touches Tock or reaches the ground (y −180).", f"You need {B('ct_clone_start')} and {B(UNTIL)}.", "Keep going until am I touching Tock? or my y < −180: add fall to y.")
g.drag("ct_clone_start", "new")
g.drag("lo_show", "under", "ct_clone_start")
g.drag(UNTIL, "under", "lo_show", name="u2")
g.drag("op_or", "slot", "u2", name="o2", slot="COND")
g.drag("se_touch_sprite", "slot", "o2", name="t1", slot="A", at="into the first gap of the or block")
g.choose("t1", "TARGET", "Tock")
g.drag("op_less", "slot", "o2", name="l2", slot="B", at="into the second gap of the or block")
g.drag("mo_y", "slot", "l2", slot="A", at="into the first box of the &lt; block")
g.type("l2", {"B": -180}, f"Type {typed(-180)} in its second box.")
g.drag("mo_add_y", "in", "u2", slot="DO")
g.drag("va_get:fall", "slot", "mo_add_y", slot="DY", at="into its white box")
g.need("If it touches Tock, a random item of kinds goes into treasure and Coin plays. After that, the clone is removed.", f"Look at {lesson_link(19, 'lantern', 'The Lantern')}.", "If am I touching Tock?: put (item number (random between 1 and number of items in kinds) from kinds) at the end of treasure, play Coin. Under the if block: remove this clone.")
g.drag(IF, "under", "u2", at="under the whole loop")
g.drag("se_touch_sprite", "slot", IF, name="t2", slot="COND")
g.choose("t2", "TARGET", "Tock", chip="the new block")
g.drag("li_add", "in", IF, slot="DO")
g.choose("li_add", "LIST", "treasure")
g.drag("li_item", "slot", "li_add", slot="ITEM", at="into its white box")
g.choose("li_item", "LIST", "kinds")
g.drag("op_random", "slot", "li_item", name="r3", slot="N", at="into the box for the number")
g.type("r3", {"A": 1}, f"Type {typed(1)} in the first box of the new random block.")
g.drag("li_length", "slot", "r3", slot="B", at="into its second box")
g.choose("li_length", "LIST", "kinds")
g.drag("sn_play", "under", "li_add")
g.choose("sn_play", "SOUND", "Coin")
g.drag("ct_clone_remove", "under", IF, name="x1", at="under the whole if block")
g.need("When the clones hear <strong>surface</strong>, they are removed.", "One more script with two blocks.", f"{B('ev_message:surface')}, {B('ct_clone_remove')}.")
g.drag("ev_message", "beside", name="hs", at="to an empty place beside the other scripts")
g.choose("hs", "MESSAGE", "surface")
g.drag("ct_clone_remove", "under", "hs", name="x2")
g.need("Test it: catch some gems. Then press <strong>Submit</strong>.", "Watch the list treasure on the stage. It grows by one for each gem.")
g.add("Press <strong>Go</strong>, type a name and catch a gem.", ("press", "btn-go"), ("wait", 0.5), ("answer", "Ada"), ("wait", 4))

m = Work()
m.need("The first Murk hides when Go is pressed. When it hears <strong>dive</strong>, it makes a clone every 3 seconds until the game is over.", "Use the same two scripts as for Gem, with a clone block in the loop.", f"When Go is pressed: disappear. When I hear dive: keep going until {OVER}: make a clone of myself, wait 3 sec.")
m.sprite("Murk")
m.drag(GO, "new")
m.drag("lo_hide", "under", GO)
m.drag("ev_message", "new", name="hd")
m.choose("hd", "MESSAGE", "dive")
m.drag(UNTIL, "under", "hd", name="u1")
over(m, "u1", "o")
m.drag("ct_clone", "in", "u1", slot="DO")
m.drag("ct_wait", "under", "ct_clone")
m.type("ct_wait", {"SECS": 3})
m.need("Each clone starts at the left side (x −340) at a random height, appears and drifts to the right side (x 330).", f"Look at the moths in {lesson_link(18, 'clones', 'Clones')}.", "When I begin as a clone: jump to x −340 y (random between −150 and 150), appear, keep going until my x > 330: go forward 5. Under the loop: remove this clone.")
m.drag("ct_clone_start", "new")
m.drag("mo_jump_xy", "under", "ct_clone_start")
m.type("mo_jump_xy", {"X": -340}, f"Type {typed(-340)} for x.")
m.drag("op_random", "slot", "mo_jump_xy", slot="Y", at="into the white box for y")
m.type("op_random", {"A": -150, "B": 150}, f"Type {typed(-150)} and {typed(150)} in its two boxes.")
m.drag("lo_show", "under", "mo_jump_xy")
m.drag(UNTIL, "under", "lo_show", name="u2")
m.drag("op_greater", "slot", "u2", slot="COND")
m.drag("mo_x", "slot", "op_greater", slot="A", at="into the first box of the &gt; block")
m.type("op_greater", {"B": 330}, f"Type {typed(330)} in its second box.")
m.drag("mo_forward", "in", "u2", slot="DO")
m.type("mo_forward", {"DISTANCE": 5})
m.drag("ct_clone_remove", "under", "u2", name="x1", at="under the whole loop")
m.need("If a clone touches Tock and the space key is <strong>not</strong> down, one life is gone, Zap plays and the clone is removed.", f"Look at {lesson_link(21, 'and-not', 'And, Not')}.", "In the loop, under the forward block: if (am I touching Tock? and not is the space key down?): add −1 onto lives, play Zap, remove this clone.")
m.drag(IF, "under", "mo_forward")
m.drag("op_and", "slot", IF, slot="COND")
m.drag("se_touch_sprite", "slot", "op_and", slot="A", at="into the first gap of the and block")
m.choose("se_touch_sprite", "TARGET", "Tock")
m.drag("op_not", "slot", "op_and", slot="B", at="into the second gap of the and block")
m.drag("se_key", "slot", "op_not", slot="A")
m.choose("se_key", "KEY", "space")
m.drag("va_add", "in", IF, slot="DO")
m.choose("va_add", "VAR", "lives")
m.type("va_add", {"AMOUNT": -1}, f"Type {typed(-1)} in its white box.")
m.drag("sn_play", "under", "va_add")
m.choose("sn_play", "SOUND", "Zap")
m.drag("ct_clone_remove", "under", "sn_play", name="x2")
m.need("When the clones hear <strong>surface</strong>, they are removed.", "It is the same script as for Gem.")
m.drag("ev_message", "beside", name="hs", at="to an empty place beside the other scripts")
m.choose("hs", "MESSAGE", "surface")
m.drag("ct_clone_remove", "under", "hs", name="x3")
m.need("Play the whole game. Then press <strong>Submit</strong>.", "If something is wrong, use the Debugger and look at one sprite at a time.")
m.add("Press <strong>Go</strong>, type a name and play.", ("press", "btn-go"), ("wait", 0.5), ("answer", "Ada"), ("wait", 6), ("hold", " ", 0.5))

GEMS = [check("names", "The variable fall belongs to Gem only", "Make fall with This sprite only (Gem).", kind="variable", names=["fall"], own="Gem"),
        check("uses", "Your own block is used", "Make the block drop gem and put it in the loop.", sprite="Gem", blocks=["my_call"]),
        check("uses", "Both parameters are used", "Put place and speed into the boxes under the define block.", sprite="Gem", blocks=["my_arg"], min=2),
        check("runs", "Gems fall after the name is typed", "Under “when I hear dive”, a loop drops gems.", runs=[run({"type": "clones", "op": ">=", "value": 1, "fail": "Three seconds after the answer there were {got} gems in the water."}, seconds=3, answers=ANSWER)]),
        check("runs", "Tock can collect a gem", "If a gem touches Tock, put an item of kinds at the end of treasure.", any=True, runs=[run(items("treasure", ">=", 1, "Tock swam for 20 seconds, but the list treasure has: {got}."), seconds=20, seed=k, answers=ANSWER, inputs=[{"at": 0.5 + 2 * i, "key": ("left", "right")[(i + k) % 2], "hold": 1.6} for i in range(9)]) for k in range(1, 7)]),
        check("runs", "No new gems come after the dive", "Gem's loop must end when air < 1 or lives < 1.", runs=[run({"type": "clones", "op": "<", "value": 24, "fail": "The dive was over after half a minute, but Gem went on and made {got} gems in one minute."}, seconds=60, answers=ANSWER)]),
        check("uses", "The gems hear dive and surface", "Give Gem “when I hear surface” with “remove this clone”.", sprite="Gem", blocks=["ev_message"], min=2),
        check("uses", "Every gem is removed", "Use “remove this clone” at the end of a gem's life, and under “when I hear surface”.", sprite="Gem", blocks=["ct_clone_remove"], min=2)]
FILES = lambda ident, name, words: f'<a href="../files/clackety-course/{ident}.clackety.json" download="{name}.clackety.json">{words}</a>'
EXAMPLE = ('<details class="pc-hint clk-hint"><summary>Show the finished example</summary><div class="clk-example"><p>Look at it when you have finished, or when you are really stuck. Your scripts may be different and still be right.</p>'
           + shots(shot("script-dive-4-tock.webp", "Tock's three finished scripts. When Go is pressed: the set-up, the question and send out dive. When I hear dive: the swimming loop, then send out surface. When I hear surface: say the result.", "Tock"),
                   shot("script-dive-4-gem.webp", "Gem's five finished scripts: disappear, the loop that drops gems, define drop gem, the life of a clone, and remove this clone when I hear surface.", "Gem"),
                   shot("script-dive-4-murk.webp", "Murk's four finished scripts: disappear, the loop that makes clones, the life of an ink clone, and remove this clone when I hear surface.", "Murk"))
           + f'<p>{FILES("dive-4", "treasure-dive", "Download the finished Treasure Dive")} and open it in <a href="../clackety/">Clackety</a>.</p></div></details>')
L2 = lesson("build-treasure-dive", "Treasure Dive 2: Build", "Build the diver, the gems and the ink on your own, and test each part.",
    learn("Three parts", goal("You can build a whole game from requirements.") + "<p>You build the game in three tasks: first the diver, then the gems, then the ink. You can take a break after each part. Your work is saved in this browser.</p>" + bullets("Try it on your own first.", "Then open Hint 1. It tells you where to look.", "Then open Hint 2. It tells you how to build it.", "<strong>Submit</strong> tells you which requirement is not met yet.", "Under the tool you can ask for more help, step by step.")),
    task("Part 1: the diver", "<p>After this part, Tock can swim, runs out of air and says the result.</p>", t.ask(), "dive-1", "dive-2",
         [check("runs", "Tock asks for the name", "Put an ask block at the end of the set-up.", runs=[run({"type": "ran", "block": "se_ask", "op": ">=", "value": 1}, seconds=1, answers=ANSWER)]),
          check("runs", "The dive begins after the answer", "After the question, send out dive. Tock's loop waits under “when I hear dive”.", runs=[run({"type": "message", "name": "dive", "fail": "The message dive was not sent after the answer."}, var("air", "<", 890, "The air does not go down after the answer. It is {got}."), seconds=2, answers=ANSWER)]),
          *[check("runs", f"The {word} arrow key works", "Look at the key, the heading and the forward block of each if.", runs=[run({"type": "sprite", "sprite": "Tock", "prop": prop, "op": op, "value": value, "fail": f"The {word} arrow key was down, but Tock is at {prop} {{got}}."}, seconds=2, answers=ANSWER, inputs=[{"at": 0.6, "key": word, "hold": 0.8}])])
            for word, prop, op, value in (("left", "x", "<", -40), ("right", "x", ">", 40), ("up", "y", ">", -30), ("down", "y", "<", -90))],
          check("runs", "The dive ends when the air is used up", "Under the loop, send out surface.", runs=[run({"type": "message", "name": "surface", "fail": "The air was used up, but surface was not sent."}, seconds=40, answers=ANSWER)]),
          check("runs", "Tock says the name and the right words", "Look at the script under “when I hear surface”.", runs=[run({"type": "says", "sprite": "Tock", "text": "Ada", "fail": "The diver's name is Ada, but Tock said {got}."}, {"type": "says", "sprite": "Tock", "text": "again", "fail": "With no treasure, Tock should say Press Go to dive again. Tock said {got}."}, seconds=45, answers=ANSWER)])],
         "Tock needs three scripts: when Go is pressed, when I hear dive, and when I hear surface.", "Tock is a real diver now. Next: the gems.", sprite="Tock", allowed=ALL, solution=t.plain()),
    task("Part 2: the gems", "<p>After this part, gems fall and Tock can collect them.</p>", g.ask(), "dive-2", "dive-3", GEMS,
         "Gem needs five scripts: when Go is pressed, when I hear dive, define drop gem, when I begin as a clone, and when I hear surface.", "Treasure! Next: the ink.", sprite="Gem", allowed=ALL, solution=g.plain()),
    task("Part 3: the ink", "<p>After this part, your game meets all nine requirements.</p>" + EXAMPLE, m.ask(), "dive-3", "dive-4",
         [check("runs", "Ink takes a life", "If ink touches Tock, add −1 onto lives.", any=True, runs=[run(var("lives", "<", 3, "Ink drifted for 25 seconds, but there are still {got} lives."), seconds=25, seed=k, answers=ANSWER, inputs=[{"at": 0.6 + 1.6 * i, "key": ("up", "down")[(i + k) % 2], "hold": 1.2} for i in range(14)]) for k in range(1, 9)]),
          check("runs", "The space key protects Tock", "The condition needs “and not is the space key down?”.", runs=[run(var("lives", "=", 3, "The space key was down all the time, but only {got} lives are left."), seconds=25, seed=k, answers=ANSWER, inputs=[{"at": 0.1, "key": "space", "hold": 24.8}, *[{"at": 0.6 + 1.6 * i, "key": ("up", "down")[(i + k) % 2], "hold": 1.2} for i in range(14)]]) for k in (1, 2, 3)]),
          check("uses", "Ink disappears at the end", "Give Murk “when I hear surface” with “remove this clone”.", sprite="Murk", blocks=["ct_clone_remove"], min=3),
          check("uses", "Murk hears dive and surface", "Murk needs two scripts that begin with “when I hear”.", sprite="Murk", blocks=["ev_message"], min=2),
          check("runs", "The dive ends as it should", "Murk's loop must end when air < 1 or lives < 1.", runs=[run({"type": "message", "name": "surface", "fail": "The message surface was not sent."}, {"type": "clones", "op": "<", "value": 34, "fail": "The dive was over, but new clones still came: {got} in one minute."}, {"type": "says", "sprite": "Tock", "text": "Ada", "fail": "Tock should say the name Ada at the end. Tock said {got}."}, seconds=60, answers=ANSWER)]),
          check("runs", "Gems can still be collected", "Did something change in Gem's scripts?", any=True, runs=GEMS[4]["runs"])],
         "Murk needs four scripts: when Go is pressed, when I hear dive, when I begin as a clone, and when I hear surface.", "All nine requirements are met. You built a whole game on your own!", sprite="Murk", allowed=ALL, solution=m.plain()),
    quiz("Why does drop gem need a variable for this sprite only?", ["So that each gem falls at its own speed", "So that Murk can change the speed", "So that the score is shown", "So that the first gem hides"], "Each clone keeps its own copy of fall."),
    quiz("What happens if the loops of Gem and Murk are “keep going forever”?", ["New clones still appear after the dive", "The game cannot start", "Tock swims faster", "The list treasure becomes empty"], "The message removes the clones that are there, but a forever loop makes new ones."),
    fill("Tap the words to finish the life of an ink clone.", ["[[Jump]] to the left side.", "[[Appear]].", "[[Go forward]] to the right side.", "[[Remove]] this clone."], ["Ask", "Empty"], "Every clone has a beginning, a job and an end."),
    mistakes(["One ink blot takes all three lives.", "“remove this clone” is missing inside the if block."], ["Gems hang at the top.", "fall is 0. Is “make fall equal speed” in the define script, above the clone block?"], ["Gems fly up.", "The speed must be a minus number."], ["The space key does nothing.", "Click the stage once, so that Clackety gets your keys."],
             remember=["Build one part, then test it.", "Use the hints one at a time.", "Every clone needs an end."]))

# ---------- 3. Test, improve, share ----------
s = Steps()
s.add("Click the project name, <strong>Treasure Dive</strong>, at the top and give your game its own name.", ("input", "#project-title", "Ada's Treasure Dive"), ("key", "Enter"), see="For example: Ada's Treasure Dive.")
s.add("Go through the test table from the first step and check every line.", ("press", "btn-go"), ("wait", 0.5), ("answer", "Ada"), ("wait", 2), ("press", "btn-stop"), see="If something does not work, fix it now.")
s.add("Press <strong>Project</strong> and choose <strong>Save to a file</strong>.", ("press", "btn-project"), ("download", "Save to a file"), see="This is your copy. You can open it again on any computer.")
s.add("Press <strong>Project</strong> again and choose <strong>Export as web page</strong>.", ("press", "btn-project"), ("download", "Export as web page"), see="Your browser downloads a page with your game. Send it to a friend: it works without Clackety and without the internet.")
s.submit()
L3 = lesson("test-improve-share", "Treasure Dive 3: Test, Improve and Share", "Test your game with a checklist, make it better, and share it.",
    learn("Test like a professional", goal("You can test your program, make it better and share it.") + "<p>A tester does not only play. A tester tries to break the game. Read each line, do it, and compare.</p>"
          + table(["Do this", "This should happen"], ["Press Go two times", "air is 900 and lives is 3 again, treasure is empty"], ["Wait before you type the name", "Nothing moves"], ["Hold each arrow key", "Tock swims and stays on the stage"], ["Touch a gem", "It disappears, Coin plays, treasure gets one more item"], ["Touch ink", "One life is gone, not two or three"], ["Hold the space key and touch ink", "No life is gone"], ["Wait until the air is used up", "Everything disappears and Tock says the result"], ["Lose three lives", "The game ends at once, and Tock says the result"], ["Collect 5 or more", "Tock says What a haul!"])),
    learn("Success checklist", "<p>You can say yes to all of these?</p>" + bullets("My game meets all nine requirements.", "I tested it, and I also tried to break it.", "Somebody else played it without my help.", "Each sprite has only the scripts that it needs. I tidied up the blocks.", "I can explain what each script does.")
          + "<p>Let another person play. Watch, and do not help. What do they not understand? That is what you improve.</p>"),
    task("Name it, test it, share it", "<p>Take your finished game and get it ready for other people. Use the table in the first step of this lesson as your checklist.</p>", s, "dive-4", "dive-5",
         [check("title", "The game has its own name", "Click Treasure Dive at the top and type a new name.", **{"not": "Treasure Dive"}), did("You saved it to a file", "Press Project, then Save to a file.", "Save to a file"), did("You exported it as a web page", "Press Project, then Export as web page.", "Export as web page"),
          check("runs", "The dive still works", "Something in the game has changed. Test it with the table.", runs=[run({"type": "message", "name": "surface", "fail": "The dive does not end any more."}, {"type": "says", "sprite": "Tock", "text": "Ada", "fail": "Tock should still say the diver's name at the end."}, seconds=60, answers=ANSWER)])],
         "All three things are at the top of Clackety: the name of the project and the folder Project.", "Your game is ready for the world.", sprite="Tock", allowed=ALL),
    learn("Extra tasks, if you like", "<p>You do not have to do these. Choose one, or invent your own.</p>" + table(["Task", "Idea"], ["★ Bigger treasure", "Put more words into the list kinds."], ["★ Air bubbles", "A gem also gives 50 air."], ["★★ Faster and faster", "Make a variable for the waiting time of Murk and let it get smaller."], ["★★ Hide with style", "While the space key is down, Tock wears another costume."], ["★★ Three endings", "Add a special sentence for more than 10 treasures."], ["★★★ Rare ruby", "Only 1 of 10 gems is a ruby. Use a random number and if … otherwise."], ["★★★ Your own game", "New sprites, a new backdrop and a new story, with the same plan."])
          + '<p>Open your saved file in <a href="../clackety/">Clackety</a>. There you have all the blocks, also the ones that this course did not use.</p>'),
    quiz("What does a good tester do?", ["Tries to break the game", "Plays only the easy parts", "Changes ten things at once", "Tests only on the first day"], "If you find the mistake first, your players will not."),
    quiz("A friend does not have Clackety. What do you send?", ["The exported web page", "The .clackety.json file", "A picture of the blocks", "The Python tab"], "The web page plays the game by itself. The file is for people who want to open the blocks in Clackety."),
    fill("Tap the words to finish each sentence.", ["To keep the blocks, use [[Save to a file]].", "To share the game, use [[Export as web page]].", "To find a bug, use the [[Debugger]]."], ["Bin", "Stop"], "Save for you, export for your friends, and debug for both."),
    learn("What you can do now", "<p>You started with one block. Now you can plan, build, test and share a game. In every programming language you will meet the same ideas again: variables, conditions, loops, lists, functions and messages.</p>" + bullets('Clackety shows every project as Python too. Press the tab <strong>Python</strong> and compare it with your blocks.', 'Go on with our <a href="../python-course/">Python course</a> and type your programs.', 'Or build something new in <a href="../clackety/">Clackety</a>.')),
    mistakes(["The game works for you, but not for your friend.", "Your friend does not know the keys. Let Tock explain them at the start."], ["You changed something and now nothing works.", "Press Undo, or open the file that you saved before."], ["Clackety does not open the web page that you exported.", "Clackety opens .clackety.json files. Keep that file too."],
             remember=["Test every requirement.", "Watch another person play.", "Save a file before you change a lot."]),
    certificate=True, certificate_text="and built Treasure Dive, a complete game with variables, loops, messages, lists, clones and custom blocks.")

SECTION = {"number": 4, "title": "Final Project: Treasure Dive", "lessons": [L1, L2, L3]}
