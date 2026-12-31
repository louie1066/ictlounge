"""Chatbots Basic, Section 3: Finish It Like a Pro (lessons 11 to 14). Change the words here, then run make_chatbot_course.py."""
from chatbot_course_lib import *


def numbers(code, *lines):
    """The line numbers (from 1) of these lines in a program, for new=[...]."""
    return [n for n, line in enumerate(code, 1) if line in lines]


def swap(code, old, *new):
    """A copy of a program with the line old replaced by the lines new."""
    at = code.index(old)
    return code[:at] + list(new) + code[at + 1:]


# ---- Lesson 11: the programs
GOODBYE_START = swap(BOT[11], 'bot = "Biscuit:"',
                     "# Write goodbye(name) here",
                     "",
                     'bot = "Biscuit:"')
GOODBYE_DONE = swap(swap(BOT[11], 'bot = "Biscuit:"',
                         "def goodbye(name):",
                         '    return "Bye " + name + ". Crumbs!"',
                         "",
                         'bot = "Biscuit:"'),
                    '        print(bot, "Bye", name)',
                    "        print(bot, goodbye(name))")

HELP_START = swap(BOT[11], 'bot = "Biscuit:"',
                  "# Write show_help() here",
                  "",
                  'bot = "Biscuit:"')
HELP_DONE = swap(swap(swap(BOT[11], 'bot = "Biscuit:"',
                           "def show_help():",
                           '    print(bot, "You can ask about:")',
                           '    print(bot, "cat, game, pizza")',
                           "",
                           'bot = "Biscuit:"'),
                      "    reply = get_reply(words, name)",
                      '    if "help" in words:',
                      "        show_help()",
                      "    else:",
                      "        reply = get_reply(words, name)",
                      "        print(bot, reply)"),
                 "    print(bot, reply)")

NO_RETURN = [
    'bot = "Biscuit:"',
    "",
    "def get_reply(word):",
    '    reply = "Tell me more."',
    '    if word == "snack":',
    '        reply = "Did you say snack?"',
    "",
    'word = input("You: ")',
    "print(bot, get_reply(word))",
]

lesson11 = lesson(
    "tidy-up-with-functions", "Tidy Up with Functions",
    "Your bot is getting long. Split it into named blocks of code, so that each part does one job and is easy to find.",

    example(
        "A piece of code with a name",
        "<p>A <strong>function</strong> is a block of code with a name. Click <strong>Try it</strong>, then add a line that greets you.</p><!--term-->",
        ['bot = "Biscuit:"',
         "",
         "def greet(name):",
         '    print(bot, "Hi", name)',
         "",
         'greet("Zoe")',
         'greet("Sam")'],
        ["<code>def</code> means define. It teaches Python a new function.",
         "The indented line is the job that the function does.",
         "<code>name</code> is a <strong>parameter</strong>: a variable that gets its value from the brackets.",
         "<code>greet(\"Zoe\")</code> <strong>calls</strong> the function. Calling means running it.",
         "Write the function once, then call it as often as you like."],
        terms=[term("Function", "A named block of code that does a job and can send a value back.", "def greet(name):", "def")],
        cheat=cheat(("def greet(name):", "Makes a function called greet with one parameter."),
                    ('greet("Zoe")', "Calls the function and sends it the word Zoe."))),

    example(
        "Send an answer back",
        "<p>Some functions work something out and hand it back to you. The word for that is <code>return</code>.</p>",
        ["def double(n):",
         "    return n * 2",
         "",
         "crumbs = double(3)",
         'print("Crumbs:", crumbs)'],
        ["<code>return</code> sends a value back to the line that called the function.",
         "<code>double(3)</code> turns into 6, and 6 is stored in <code>crumbs</code>.",
         "<code>return</code> does not show anything on the screen. <code>print()</code> does that.",
         "The function stops as soon as it reaches <code>return</code>."],
        cheat=cheat(("return n * 2", "Sends the answer back and ends the function.")),
        image=pic("return-a-value.svg", "A box labelled double(n) with the line return n * 2 inside. An arrow labelled 3 goes into the box. An arrow labelled 6 comes out of the box into a variable called crumbs.")),

    predict(
        ["def add_crumbs(food):",
         '    return food + " with crumbs"',
         "",
         'snack = add_crumbs("Toast")',
         "print(snack)"],
        ["Toast with crumbs", "food with crumbs", "Toast", "add_crumbs"],
        "The word Toast goes into the parameter food. The function returns Toast with crumbs, which is stored in snack and then printed."),

    example(
        "A function that cleans",
        "<p>Your bot cleans every message. That is one clear job, so it makes a good function.</p>",
        ["def clean(msg):",
         "    msg = msg.lower()",
         "    for mark in \"!?.,'\":",
         '        msg = msg.replace(mark, "")',
         "    return msg.split()",
         "",
         'words = clean("HI, Bo!")',
         "print(words)"],
        ["<code>clean()</code> takes a message in and sends a list of words back.",
         "The lines inside are the cleaning lines you already know.",
         "Now one short line, <code>clean(...)</code>, does all of that work."],
        cheat=cheat(("words = clean(msg)", "Stores the list that clean() sends back."))),

    example(
        "Biscuit, tidied up",
        "<p>Here is the whole bot with two functions. The chat at the bottom is now short and easy to read.</p>",
        BOT[11],
        ["<code>clean()</code> turns a message into a list of words.",
         "<code>get_reply()</code> takes the words and the name, and returns one reply.",
         "It has two parameters, with a comma between them.",
         "A function can read variables made outside it, such as <code>rules</code> and <code>fallback</code>.",
         "<code>def</code> lines must come above the line that calls the function."],
        typed=["Zoe", "WEATHER!", "bye"], imports=True,
        new=numbers(BOT[11], *[l for l in BOT[11][BOT[11].index("def clean(msg):"):BOT[11].index("    return reply.replace(tag, name)") + 1] if l],
                    '    words = clean(input("You: "))', "    reply = get_reply(words, name)"),
        cheat=cheat(("get_reply(words, name)", "Calls a function that has two parameters.")),
        image=pic("two-functions.svg", "Three boxes from top to bottom, joined by arrows. The first says My CAT! The arrow to the second is labelled clean() and the second box says ['my', 'cat']. The arrow to the third is labelled get_reply() and the third box says Meow!")),

    fill(
        "Follow one message through the two functions. Fill in what each one sends back.",
        ['words = clean("My CAT!")',
         "# words: '[[my]]' and '[[cat]]'",
         'reply = get_reply(words, "Zoe")',
         "# reply: Meow! or [[Purr.]]"],
        ["CAT!", "My", "None"],
        "clean() makes the letters small, removes the ! and splits the message into my and cat. get_reply() finds the key cat, so it picks Meow! or Purr."),

    task(
        "Spot the bug: the reply that vanished",
        "<p>This bot says <code>None</code> instead of a reply. <code>None</code> is Python's word for nothing.</p>"
        "<p>The function works out a reply, but it never sends it back. Fix the function.</p>",
        NO_RETURN,
        swap(NO_RETURN, '        reply = "Did you say snack?"', '        reply = "Did you say snack?"', "    return reply"),
        "Add a return line at the end of the function. It must line up with the if, not sit inside it.",
        [test("Asking about snacks", ["snack"],
              has("Did you say snack", "Biscuit replies about snacks", "When the message is snack, the bot should say: Did you say snack?"),
              lacks("None", "No None on the screen", "The function still sends nothing back.")),
         test("Anything else", ["hat"],
              has("Tell me more", "Biscuit still has a reply", "For other words, the bot should say: Tell me more. Check that return is not inside the if."))]),

    quiz(
        "Biscuit's rules list game before robot. The message is: A ROBOT game! What does get_reply() send back?",
        ["I win at tag.", "Beep. I mean, hello.", "Tell me more.", "A ROBOT game!"],
        "clean() gives the words a, robot and game. get_reply() checks the keys in order and stops at the first match, which is game."),

    task(
        "Your turn: a goodbye function",
        "<p>Give Biscuit a function of its own for saying goodbye.</p>"
        + steps("Write a function called <code>goodbye</code> with one parameter, <code>name</code>.",
                "It must <strong>return</strong> <code>Bye</code>, the name, then <code>. Crumbs!</code> For the name Bo that is exactly <code>Bye Bo. Crumbs!</code>",
                "Use it in the loop, where Biscuit says bye."),
        GOODBYE_START,
        GOODBYE_DONE,
        'Inside the function: return "Bye " + name + ". Crumbs!" In the loop: print(bot, goodbye(name))',
        [test("Saying goodbye", ["Zoe", "bye"],
              has("Bye Zoe. Crumbs!", "Biscuit uses the new goodbye", "Print what goodbye(name) returns when the user types bye."),
              call("goodbye", ["Bo"], "Bye Bo. Crumbs!", "goodbye() returns the sentence", "Return the sentence, with the same capitals, spaces and marks."))],
        imports=True),

    bonus(
        "a help menu",
        "<p>Write a function called <code>show_help()</code> that prints the topics. It has no parameter and no <code>return</code>.</p>"
        + bullets("The first line it prints must have the words <code>You can ask about</code>.",
                  "When the user types <code>help</code>, call <code>show_help()</code>.",
                  "Use <code>else</code>, so that Biscuit does not give a second reply to <code>help</code>."),
        HELP_START,
        HELP_DONE,
        'In the loop: if "help" in words: call show_help(). Put the two reply lines under else:',
        [test("Asking for help", ["Zoe", "HELP!", "bye"],
              has("You can ask about", "The help menu appears", "Print a line with the words: You can ask about"),
              lacks("Try joke, food", "No second reply to help", "Biscuit also used the imported help rule. Put get_reply() under else.")),
         test("A normal message", ["Zoe", "cat", "bye"],
              lacks("You can ask about", "The menu appears only for help", "Call show_help() only when help is one of the words."),
              has("Bye Zoe", "The chat still ends", "Keep the bye lines as they were."))],
        [code_has(r"^\s*def\s+show_help\s*\(\s*\)", "You made show_help()", "Write a function that starts with def show_help():")],
        imports=True),

    learn(
        "What you know now",
        "<p>Your bot does the same things as before, but now you can find each job at a glance.</p>"
        + bullets("<code>def</code> makes a function.",
                  "A parameter carries a value in.",
                  "<code>return</code> carries an answer out."),
        remember=["One function, one job. <code>return</code> sends the answer back.",
                  "A function runs only when you call it.",
                  "Without <code>return</code>, a function sends back <code>None</code>."]))


# ---- Lesson 12: the programs
THREE_BUGS = [
    'bot = "Biscuit:"',
    "",
    "def clean(msg):",
    "    return msg.split()",
    "",
    'name = input("Your name? ").strip()',
    'if name == " ":',
    '    name = "friend"',
    'print(bot, "Hi", name)',
    "while True:",
    '    words = clean(input("You: "))',
    "    if words == []:",
    '        print(bot, "Say something!")',
    '    if "bye" in words:',
    '        print(bot, "Bye", name)',
    "        break",
    '    print(bot, "Tell me more.")',
]
THREE_FIXED = swap(swap(swap(THREE_BUGS, "    return msg.split()", "    return msg.lower().split()"),
                        'if name == " ":', 'if name == "":'),
                   '        print(bot, "Say something!")', '        print(bot, "Say something!")', "        continue")

EMPTY_START = swap(swap(BOT[11], 'name = input("Your name? ")',
                        'name = input("Your name? ")',
                        "# No name? Call them friend"),
                   '    words = clean(input("You: "))',
                   '    words = clean(input("You: "))',
                   "    # No words? Say something!")

SIX_START = swap(BOT[12], '    "space": ["I get spacesick."],',
                 '    "space": ["I get spacesick."],',
                 "    # your friend's word goes here")
SIX_DONE = swap(BOT[12], '    "space": ["I get spacesick."],',
                '    "space": ["I get spacesick."],',
                '    "sock": ["I lost one too."],')

lesson12 = lesson(
    "test-it-break-it-fix-it", "Test It, Break It, Fix It",
    "People type strange things, or nothing at all. Try to break your bot before they do, then mend what you find.",

    example(
        "Say nothing at all",
        "<p>Testers try odd things on purpose. Click <strong>Try it</strong>, then press Enter without typing a name.</p>",
        ['bot = "Biscuit:"',
         'name = input("Your name? ")',
         'print(bot, "Hi", name)'],
        ["The name is empty, so Biscuit greets nobody.",
         "Python does not mind. The person chatting might find it odd.",
         "An <strong>empty string</strong> is text with nothing in it. It is written <code>\"\"</code>."],
        typed=[""],
        cheat=cheat(('""', "An empty string: two quotes with nothing between them."))),

    example(
        "Normal, odd and empty",
        "<p>A <strong>test case</strong> is one thing to try, with the result you expect. Good testers try three kinds.</p><!--term-->"
        + table(["Kind", "You type", "Biscuit should"],
                ["Normal", "<code>cat</code>", "reply about cats"],
                ["Odd", "<code>CAT!!!</code>", "still reply about cats"],
                ["Empty", "just Enter", "ask you to say something"])
        + "<p>This program handles an empty name. Run it and type only spaces.</p>",
        ['bot = "Biscuit:"',
         'name = input("Your name? ").strip()',
         'if name == "":',
         '    name = "friend"',
         'print(bot, "Hi", name)'],
        ["<code>strip()</code> removes the spaces at the start and end of text.",
         "A name made only of spaces becomes an empty string.",
         "If the name is empty, the bot uses <code>friend</code> instead."],
        typed=["   "],
        terms=[term("Test case", "A message you try, with the reply you expect.", 'CAT!!! gives "Meow!"', "CAT!!!")],
        cheat=cheat(("input().strip()", "Reads an answer and trims the spaces off both ends."),
                    ('if name == "":', "Checks for an empty answer.")),
        image=pic("test-cases.svg", "A table with three rows. Normal: cat gets the reply Meow! Odd: CAT!!! gets the reply Meow! Empty: an empty box gets the reply Say something! Each row ends with a green tick.")),

    example(
        "Skip to the next turn",
        "<p>An empty message needs no rules. <code>continue</code> jumps straight back to the top of the loop.</p>",
        ['bot = "Biscuit:"',
         "while True:",
         '    msg = input("You: ")',
         '    if msg == "":',
         '        print(bot, "Say something!")',
         "        continue",
         '    if msg == "bye":',
         "        break",
         '    print(bot, "You said", msg)',
         'print(bot, "Bye!")'],
        ["<code>continue</code> skips the rest of this turn. The loop keeps going.",
         "<code>break</code> is different: it leaves the loop for good.",
         "For the empty message, Biscuit does not reach the <code>You said</code> line."],
        typed=["", "toast", "bye"],
        cheat=cheat(("continue", "Go back to the top of the loop now."))),

    predict(
        ["count = 0",
         'for word in ["tea", "", "jam"]:',
         '    if word == "":',
         "        continue",
         "    count = count + 1",
         "print(count)"],
        ["2", "3", "1", "0"],
        "The empty string is skipped by continue, so count goes up only for tea and jam."),

    example(
        "A tougher Biscuit",
        "<p>Now the whole bot can cope with silence. Run it and try to catch it out.</p>",
        BOT[12],
        ["<code>.strip()</code> and the <code>if</code> under it look after an empty name.",
         "<code>words == []</code> is True when the list is empty: <code>[]</code> is a list with nothing in it.",
         "A message of only spaces or only <code>!!!</code> also gives an empty list.",
         "<code>continue</code> then asks for the next message."],
        typed=["", "", "WEATHER!!!", "bye"], imports=True,
        new=numbers(BOT[12], 'name = input("Your name? ").strip()', 'if name == "":', '    name = "friend"',
                    "    if words == []:", '        print(bot, "Say something!")', "        continue"),
        cheat=cheat(("if words == []:", "Checks for an empty list."))),

    task(
        "Spot the bug: three bugs in one bot",
        "<p>This bot has three bugs. Each one shows up in its own way.</p>"
        + steps("Press Enter for your name. The greeting has no name, but it should say <code>friend</code>.",
                "Send an empty message. Biscuit says <code>Say something!</code> and then <code>Tell me more.</code> It should say only the first.",
                "Type <code>BYE</code> in capitals. The chat does not end.")
        + "<p>Fix all three.</p>",
        THREE_BUGS,
        THREE_FIXED,
        'Look at what goes between the quotes in the name check. Think about which word skips the rest of a turn. Make the letters small in clean().',
        [test("No name, shouting goodbye", ["", "BYE"],
              has("Hi friend", "An empty name becomes friend", "Compare the name with an empty string, with no space between the quotes."),
              has("Bye friend", "BYE ends the chat", "Make the message small letters inside clean().")),
         test("An empty message", ["Zoe", "", "bye"],
              has("Say something", "Biscuit asks for words", "Keep the Say something! line."),
              lacks("Tell me more", "Only one reply to silence", "After Say something!, jump back to the top of the loop."),
              has("Bye Zoe", "The chat ends", "Keep the bye lines."))]),

    quiz(
        "What does continue do inside a while loop?",
        ["Jumps to the next turn", "Leaves the loop for good", "Ends the whole program", "Waits for a few seconds"],
        "continue skips the rest of this turn and goes back to the top of the loop. break is the one that leaves."),

    task(
        "Your turn: no more silence",
        "<p>Teach your own bot to cope with nothing. The comments show where the new code goes.</p>"
        + steps("Trim the name with <code>strip()</code>. If it is empty, use <code>friend</code>.",
                "If a message has no words, say <code>Say something!</code> and go straight to the next turn."),
        EMPTY_START,
        BOT[12],
        "Add .strip() after the input() for the name. In the loop, check words == [] and finish that block with continue.",
        [test("Silence", ["", "", "bye"],
              has("Hi friend", "An empty name becomes friend", "When there is no name, set name to friend."),
              has("Say something", "Biscuit asks for words", "Print Say something! when the list of words is empty."),
              lacks("Tell me more", "No fallback after silence", "Use continue after Say something!"),
              lacks("Try cat or joke", "No second reply", "Use continue after Say something!")),
         test("Only spaces for a name", ["   ", "bye"],
              has("Hi friend", "Spaces are not a name", "Use strip() on the name.")),
         test("A normal chat", ["Zoe", "cat", "bye"],
              has("Hi Zoe", "A real name is kept", "Use friend only when the name is empty."),
              lacks("Say something", "Real words get a normal reply", "Say something! is only for an empty list."))],
        imports=True),

    fill(
        "Complete the loop so that an empty message is skipped.",
        ["while True:",
         '    msg = input("You: ").[[strip]]()',
         '    if msg == [[""]]:',
         '        print("Say something!")',
         "        [[continue]]",
         '    if msg == "bye":',
         "        break"],
        ["break", "split", '" "'],
        "strip() trims the spaces, so an empty message is an empty string. continue then goes back to the top of the loop."),

    bonus(
        "swap testers",
        "<p>Swap test messages with a friend. You write three odd messages for their bot, and they write three for yours.</p>"
        "<p>Try theirs on your bot. Pick one word of theirs that your bot did not know. Add it as a sixth rule inside <code>my_rules</code>, on a line of its own. "
        "No friend nearby? Invent the word yourself.</p>",
        SIX_START,
        SIX_DONE,
        'Copy the shape of the line above: "word": ["Your reply."],',
        [test("The bot still works", ["Zoe", "bye"],
              has("Bye Zoe", "The chat starts and ends", "Check the commas and quotes in your new rule."))],
        [code_has(r"""^\s+["'][^"'\n]+["']\s*:\s*\[""", "At least 6 rules of your own", "Add one more rule inside my_rules, on its own line.", min=6)],
        imports=True),

    learn(
        "What you know now",
        "<p>Your bot is much harder to break. That is what testing is for: you find the trouble first.</p>",
        remember=["Test what people really type: capitals, commas, nonsense and nothing at all.",
                  "<code>strip()</code> trims spaces from both ends of text.",
                  "<code>continue</code> starts the next turn of a loop."]))


# ---- Lesson 13: the programs
GARDEN_BAD = [
    'bot = "Biscuit:"',
    "my_rules = {",
    '    "water": ["Water them. Now."],',
    '    "slug": ["Slugs are so cute!"],',
    "}",
    'fallback = ["Huh?"]',
    "while True:",
    '    words = input("You: ").split()',
    '    if "bye" in words:',
    '        print(bot, "Dismissed!")',
    "        break",
    "    reply = fallback[0]",
    "    for key in my_rules:",
    "        if key in words:",
    "            reply = my_rules[key][0]",
    "    print(bot, reply)",
]
GARDEN_GOOD = swap(swap(GARDEN_BAD, '    "slug": ["Slugs are so cute!"],', '    "slug": ["Slugs! Go away!"],'),
                   'fallback = ["Huh?"]', 'fallback = ["Say water or slugs!"]')

VOICE_START = swap(BOT[12], "import random",
                   "# New name below, and new replies",
                   "# for game, pizza and robot",
                   "import random")
VOICE_DONE = swap(swap(swap(swap(BOT[12], 'bot = "Biscuit:"', 'bot = "Sergeant Sprout:"'),
                            '    "game": ["I win at tag."],', '    "game": ["No games. Dig!"],'),
                       '    "pizza": ["Save me a slice!"],', '    "pizza": ["Eat a carrot first."],'),
                  '    "robot": ["Beep. I mean, hello."],', '    "robot": ["Robots weed. Go."],')

SECRET_START = swap(BOT[12], '    "space": ["I get spacesick."],',
                    '    "space": ["I get spacesick."],',
                    "    # your secret rule goes here")
SECRET_DONE = swap(BOT[12], '    "space": ["I get spacesick."],',
                   '    "space": ["I get spacesick."],',
                   '    "banana": ["You found my secret"],')

lesson13 = lesson(
    "plan-your-own-bot", "Plan Your Own Bot",
    "Pick a topic and a personality, plan the rules and the tests, then give your bot a new name and a voice of its own.",

    example(
        "Same hello, two voices",
        "<p>Click <strong>Try it</strong> and say hi. Then change <code>\"shy\"</code> to <code>\"bossy\"</code> and run it again.</p>",
        ['bot = "Biscuit:"',
         'voice = "shy"',
         'msg = input("Say hi: ")',
         'if voice == "shy":',
         '    print(bot, "Oh. Um. Hello.")',
         "else:",
         '    print(bot, "Finally! Sit down.")'],
        ["The message is the same, but the bot feels like someone else.",
         "Only the words in the reply changed. The code works the same way."],
        typed=["hi"],
        cheat=cheat(('voice = "shy"', "One variable picks which way the bot talks."))),

    learn(
        "Give your bot a personality",
        "<p>A <strong>personality</strong> is the way your bot talks. Choose it before you write any replies.</p><!--term-->"
        + table(["Someone says", "A shy bot", "A bossy bot"],
                ["hi", "Oh. Hello.", "Stand up straight. Hi."],
                ["joke", "I only know a small one.", "Laugh when I finish."],
                ["bye", "Bye. I liked this.", "Fine. Dismissed!"]),
        terms=[term("Personality", "The way a bot talks, such as cheerful, shy or bossy.", '"Fine. Dismissed!"', "Dismissed!")]),

    learn(
        "A plan on one page",
        "<p>Before you code, answer four questions on paper. Here is a plan for a gardening bot.</p>"
        + table(["Question", "The plan"],
                ["Topic: what does it talk about?", "Gardening"],
                ["Personality: how does it talk?", "Bossy, with short orders"],
                ["Rules: which keywords?", "water, slug, seed, sun, mud"],
                ["Tests: what will you try?", "SLUG!!!, an empty message, a word it does not know"])
        + bullets("A small topic is easier than a huge one.",
                  "A good fallback says what the bot <em>can</em> talk about."),
        image=pic("bot-plan.svg", "A notepad page headed Bot plan with four numbered lines: 1 Topic: gardening. 2 Personality: bossy. 3 Rules: water, slug. 4 Tests: SLUG!!!, empty.")),

    example(
        "From plan to code",
        "<p>Here are two rules from the plan, written in the bossy voice. Run it and mention a slug.</p>",
        ['bot = "Biscuit:"',
         "my_rules = {",
         '    "water": ["Water them. Now."],',
         '    "slug": ["Slugs! To arms!"],',
         "}",
         'fallback = ["Talk about plants!"]',
         'words = input("You: ").split()',
         "reply = fallback[0]",
         "for key in my_rules:",
         "    if key in words:",
         "        reply = my_rules[key][0]",
         "print(bot, reply)"],
        ["The keywords come from the topic.",
         "The replies, and the fallback, come from the personality.",
         "This short test has no cleaning, so type in small letters."],
        typed=["I saw a slug"]),

    quiz(
        "Your plan says the bot is bossy. Which reply to \"I am tired\" fits best?",
        ["Sleep later. Dig now!", "Um, sorry to hear that.", "Yay, naps are lovely!", "I am not sure, maybe?"],
        "A bossy bot gives orders. The other replies sound sorry, cheerful or unsure."),

    task(
        "Spot the bug: the bot that forgot the plan",
        "<p>The plan says: a bossy gardening bot that cannot stand slugs. Two lines do not follow the plan.</p>"
        + steps("The slug reply says slugs are cute. Rewrite it so that the bot is cross about slugs. Do not use the word <code>cute</code>.",
                "The fallback <code>Huh?</code> is no help. Make it tell people to ask about <code>water</code> or <code>slugs</code>. Use both words."),
        GARDEN_BAD,
        GARDEN_GOOD,
        "Change only the text inside the quotes for the slug reply and the fallback.",
        [test("A word it does not know", ["carrot", "bye"],
              has("water", "The fallback mentions water", "Put the word water in the fallback."),
              has("slugs", "The fallback mentions slugs", "Put the word slugs in the fallback.")),
         test("Mentioning a slug", ["slug", "bye"],
              lacks("cute", "No kind words for slugs", "Rewrite the slug reply without the word cute."),
              lacks("Huh", "The slug rule still works", "Keep the key slug, and give it a new reply."))],
        [code_has(r"""["']slug["']\s*:""", "The slug rule is still there", "Keep a rule with the key slug.")]),

    predict(
        ['voice = "bossy"',
         'if voice == "shy":',
         '    print("Um, hello.")',
         "else:",
         '    print("Sit. Report.")'],
        ["Sit. Report.", "Um, hello.", "bossy", "Nothing at all"],
        "voice is not equal to shy, so Python runs the else part."),

    task(
        "Your turn: a new name and a new voice",
        "<p>Biscuit is ready to become someone else.</p>"
        + steps("Pick a personality.",
                "Change the name in <code>bot = \"Biscuit:\"</code>.",
                "Rewrite the replies for <code>game</code>, <code>pizza</code> and <code>robot</code> in your bot's voice. Keep those three keys."),
        VOICE_START,
        VOICE_DONE,
        'Change only text inside quotes: the line that starts bot = and the three replies in my_rules.',
        [test("Meet the new bot", ["Zoe", "game", "pizza", "robot", "bye"],
              lacks("Biscuit", "The bot has a new name", "Change the name in the line that starts bot =."),
              lacks("I win at tag", "A new game reply", "Rewrite the reply for game."),
              lacks("Save me a slice", "A new pizza reply", "Rewrite the reply for pizza."),
              lacks("Beep. I mean", "A new robot reply", "Rewrite the reply for robot."))],
        [code_has(r"""^bot\s*=\s*["']""", "The name is still stored in bot", "Keep a line that starts bot = and put the new name in quotes."),
         code_has(r"""["']game["']\s*:""", "The game rule is there", "Keep the key game."),
         code_has(r"""["']pizza["']\s*:""", "The pizza rule is there", "Keep the key pizza."),
         code_has(r"""["']robot["']\s*:""", "The robot rule is there", "Keep the key robot.")],
        imports=True),

    fill(
        "Complete the lines that find the right reply for your plan.",
        ["reply = fallback[0]",
         "[[for]] key in my_rules:",
         "    if key [[in]] words:",
         "        reply = my_rules[key][0]",
         "print(bot, [[reply]])"],
        ["if", "==", "key"],
        "The loop looks at each key. If the key is one of the words, its first reply replaces the fallback."),

    bonus(
        "a secret rule",
        "<p>Good bots hide a surprise. Add a rule with the key <code>banana</code> inside <code>my_rules</code>. "
        "Its reply must have the words <code>found my secret</code>.</p>",
        SECRET_START,
        SECRET_DONE,
        'Add this shape on a new line inside my_rules: "banana": ["..."],',
        [test("Finding the secret", ["Zoe", "banana", "bye"],
              has("found my secret", "The secret reply appears", "The reply for banana needs the words: found my secret"))],
        [code_has(r"""["']banana["']\s*:\s*\[""", "A rule for banana", "Add the key banana with its reply in square brackets.")],
        imports=True),

    learn(
        "What you know now",
        "<p>You can plan a bot before you build it. That saves a lot of rewriting.</p>",
        remember=["Plan the personality first, then write every reply in that voice.",
                  "A good fallback says what the bot can talk about.",
                  "Write your test cases as part of the plan."]))


# ---- Lesson 14: the programs
PROJECT_START = [
    "import random",
    "# 1. Import starter_rules",
    "",
    "# 2. Give your bot a new name",
    "# 3. my_rules: 5 rules or more",
    "# 4. Join the two sets of rules",
    "# 5. Your fallback list",
    "",
    "def clean(msg):",
    "    msg = msg.lower()",
    "    for mark in \"!?.,'\":",
    '        msg = msg.replace(mark, "")',
    "    return msg.split()",
    "",
    "# 6. A function that gets a reply",
    "# 7. Ask the name, then say Hi",
    "# 8. The chat loop, ending on bye",
]
PROJECT_SOLUTION = swap(swap(swap(BOT[12], 'bot = "Biscuit:"', 'bot = "Crumpet:"'),
                             '    "cat": ["Meow!", "Purr."],', '    "cat": ["Purr-fect.", "Meow!"],'),
                        '    "robot": ["Beep. I mean, hello."],', '    "robot": ["Beep boop."],')

ONE_FILE = [
    'bot = "Biscuit:"',
    "ready_rules = {",
    '    "joke": ["My dog ate my code."],',
    '    "music": ["I love heavy metal."],',
    "}",
    "my_rules = {",
    '    "cat": ["Meow!", "Purr."],',
    "}",
    "rules = {}",
    "rules.update(ready_rules)",
    "rules.update(my_rules)",
    'print(bot, rules["joke"][0])',
    'print(bot, rules["cat"][0])',
]

lesson14 = lesson(
    "final-quiz-and-project", "Final Quiz and Project",
    "Check what you know across the whole course, then build a chatbot that is yours from the first line to the last.",

    example(
        "One warm-up",
        "<p>Biscuit is nervous about the quiz. Click <strong>Try it</strong> a few times, then add a reply of your own to the list.</p><!--term-->",
        ["import random",
         'bot = "Biscuit:"',
         "replies = [",
         '    "Quiz time!",',
         '    "I practised. A bit.",',
         '    "Is that a crumb?",',
         "]",
         "print(bot, random.choice(replies))"],
        ["<code>random.choice</code> picks one of the replies each time you run it.",
         "Ten quick questions come next, then the big project."],
        random=True,
        terms=[term("Chatbot", "A program you talk to by sending messages.", 'input("You: ")', "input")]),

    quiz(
        "How does your rule-based bot choose a reply?",
        ["It looks for keywords", "It understands the meaning", "It searches the internet", "It remembers old chats"],
        "A rule-based bot does not understand you. It looks for keywords and gives the reply that goes with them."),

    quiz(
        "Which line stores what the user types, so that you can use it later?",
        ['name = input("Name? ")', 'input("Name? ")', 'print("Name? ")', 'name = "Name? "'],
        "input() gives back what the user typed. The name = part stores it in a variable."),

    quiz(
        "True or False: a while True loop in a chatbot needs a way to break out.",
        ["True", "False"],
        "Without break, the loop repeats for ever. An exit word such as bye gives the user a way out."),

    predict(
        ['msg = "my cat likes a game"',
         'if "game" in msg:',
         '    print("I win at tag.")',
         'elif "cat" in msg:',
         '    print("Meow!")',
         "else:",
         '    print("Tell me more.")'],
        ["I win at tag.", "Meow!", "Tell me more.", "I win at tag. Meow!"],
        "Python uses the first rule that matches. The game rule is checked first, so the cat rule is never reached."),

    predict(
        ['words = "this is fine".split()',
         'if "hi" in words:',
         '    print("Hello!")',
         "else:",
         '    print("Tell me more.")'],
        ["Tell me more.", "Hello!", "hi", "this is fine"],
        "split() makes whole words: this, is, fine. The letters hi are inside this, but hi is not one of the words."),

    quiz(
        "In the rule \"cat\": [\"Meow!\"] inside a dictionary, what is cat?",
        ["The key", "The value", "The list", "The module"],
        "The keyword is the key. The list of replies is the value."),

    predict(
        ['rules = {"tea": ["Milk?"]}',
         'mine = {"tea": ["Juice!"]}',
         "rules.update(mine)",
         'print(rules["tea"][0])'],
        ["Juice!", "Milk?", "tea", "Milk? Juice!"],
        "Both dictionaries have the key tea. The set you add last wins."),

    quiz(
        "What can random.choice(\"Meow!\") give you?",
        ["One letter, such as e", "The whole word Meow!", "A new list of words", "The number of letters"],
        "random.choice picks one item. In a piece of text, each item is one character. Put the word in a list to get the whole word."),

    quiz(
        "A function works out a reply but has no return line. What does it send back?",
        ["None", "The reply", "Zero", "The name"],
        "Without return, a function sends back None, which is Python's word for nothing."),

    quiz(
        "Which set of tests would find the most bugs?",
        ["CAT!!!, spaces and nonsense", "cat, cat and cat again", "Only the word bye", "Only your own name"],
        "Odd, empty and unknown messages reach the parts of a program that friendly messages never touch."),

    fill(
        "Complete the function that picks Biscuit's reply.",
        ["def get_reply(words):",
         "    options = fallback",
         "    for key in rules:",
         "        if key [[in]] words:",
         "            options = rules[key]",
         "            [[break]]",
         "    [[return]] random.choice(options)"],
        ["print", "continue", "on"],
        "in checks whether the key is one of the words. break stops at the first match, and return sends the reply back."),

    learn(
        "Before you build",
        "<p>Time to make a bot of your own. Plan it on paper first, then use this list.</p>"
        + bullets("A new name, a topic and a personality.",
                  "<code>import starter_rules</code>, joined with your own rules.",
                  "At least 5 rules of your own, one rule to a line.",
                  "At least one rule with two replies.",
                  "A fallback list and <code>random.choice</code>.",
                  "At least two functions.",
                  "A greeting that says <code>Hi</code> and the name, and a goodbye that says <code>Bye</code> and the name.")),

    task(
        "Your own chatbot",
        "<p>Build your bot. The comments are a map, and <code>clean()</code> is already written. Look back at earlier lessons whenever you like.</p>"
        "<p><strong>Submit</strong> looks for these things:</p>"
        + steps("A new name. Do not call it Biscuit.",
                "After the user types a name, say <code>Hi</code> and then the name, such as <code>Hi Zoe</code>.",
                "<code>import starter_rules</code>. Keep its <code>weather</code> reply, which has the word <code>laptop</code>.",
                "At least 5 rules of your own, each starting on a new line, like <code>\"moon\": [</code>",
                "At least one of your rules has two replies or more.",
                "Replies picked with <code>random.choice</code>.",
                "At least two functions made with <code>def</code>. <code>clean()</code> counts as one.",
                "Clean each message, so that <code>WEATHER!!!</code> still matches.",
                "Reply to unknown words with a fallback, and carry on chatting.",
                "When the user types <code>Bye!</code>, say <code>Bye</code> and the name, such as <code>Bye Zoe</code>, then stop."),
        PROJECT_START,
        PROJECT_SOLUTION,
        "Build it in the order of the comments and click Run after each step. Your bot from the last lesson shows the shape of every part.",
        [test("Hello and goodbye", ["Zoe", "bye"],
              has("Hi Zoe", "A greeting with the name", "After asking the name, say Hi and then the name."),
              has("Bye Zoe", "A goodbye with the name", "When the message is bye, say Bye and then the name.")),
         test("Shouting about the weather", ["Zoe", "WEATHER!!!", "Bye!"],
              has("laptop", "The imported weather rule answers", "Join starter_rules.rules to your rules, keep the weather reply and clean each message."),
              has("Bye Zoe", "Bye! ends the chat", "Clean the message before you look for bye.")),
         test("A word it does not know", ["Zoe", "qzxv", "weather", "bye"],
              {"type": "output_lines", "min": 4, "label": "A reply to unknown words", "fail": "Give a fallback reply when no rule matches."},
              has("laptop", "The chat goes on", "After the fallback, ask for the next message."),
              has("Bye Zoe", "The chat still ends", "Keep checking for bye on every turn."))],
        [code_has(r"^\s*import\s+starter_rules", "You import starter_rules", "Add the line: import starter_rules"),
         code_has(r"""^\s*(\w+\s*=\s*\{\s*)?["'][^"'\n]+["']\s*:\s*\[""", "At least 5 rules of your own", "Write 5 rules or more in your own dictionary, each starting on a new line.", min=5),
         code_has(r"""["'][^"'\n]+["']\s*:\s*\[\s*("[^"\n]*"|'[^'\n]*')\s*,\s*["']""", "A rule with two replies", "Give one of your rules a list with two replies, with a comma between them."),
         code_has(r"random\.choice|from\s+random\s+import\s+choice", "Random replies", "Pick each reply with random.choice(...)."),
         code_has(r"^\s*def\s+\w+\s*\(", "At least two functions", "Add one more function with def, such as one that gets the reply.", min=2),
         code_lacks(r"""^\s*bot\s*=\s*["']Biscuit""", "A name of your own", "Choose a new name for your bot.")],
        imports=True, project=True),

    example(
        "Take your bot with you",
        "<p>The site's <a href=\"../tools/python-editor.html\">Python Editor</a> holds one file, so it cannot import your rules file. "
        "You can put everything into one program instead. This short example shows how.</p>",
        ONE_FILE,
        ["Open <a href=\"../files/chatbot-course/starter_rules.py\" download>starter_rules.py</a> and copy the whole <code>rules = {...}</code> dictionary.",
         "Paste it into your program, above <code>my_rules</code>.",
         "Change its name from <code>rules</code> to <code>ready_rules</code>.",
         "Delete the line <code>import starter_rules</code>.",
         "Change <code>rules.update(starter_rules.rules)</code> to <code>rules.update(ready_rules)</code>.",
         "If your program uses <code>starter_rules.rules</code> in any other way, use <code>ready_rules</code> there too.",
         "Copy your program into the Python Editor, run it and save it."],
        cheat=cheat(("rules.update(ready_rules)", "Joins a dictionary that is in the same file.")),
        image=pic("one-file-bot.svg", "Two files on the left, labelled my_bot.py and starter_rules.py. An arrow points to one file on the right, labelled one_file_bot.py.")),

    learn(
        "What you know now",
        "<p>You started with a bot that said a few lines. Now you can plan, build and test one of your own. Biscuit is proud, and a little hungry.</p>",
        remember=["A rule-based bot does not understand you. It looks for keywords.",
                  "Plan, build, test, then mend what you find.",
                  "Small functions make a long program easier to read."]),

    certificate=True, certificate_text="and built a complete rule-based chatbot in Python.")

L = [lesson11, lesson12, lesson13, lesson14]
