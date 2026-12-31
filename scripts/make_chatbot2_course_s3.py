"""Chatbots Intermediate, Section 3: Memory, Teaching and AI (lessons 9 to 12). Change the words here and run make_chatbot2_course.py."""
from chatbot2_course_lib import *

KITAI = {**KIT, **AI}


def pic2(name, alt):
    return {"src": "chatbot-course-2/" + name, "alt": alt, "width": 640, "height": 480}


def has_file(files, name, *lines):
    """The starting files of a run, with one data file added."""
    return {**files, name: list(lines)}


SAY = ['def say(text):',
       '    print("Biscuit:", text)']


# ---------- Lesson 9 ----------
FORGET = SAY + ['',
                'memory = {}',
                'name = input("Your name? ")',
                'if name in memory:',
                '    say("Welcome back!")',
                'else:',
                '    memory[name] = "met"',
                '    say("Nice to meet you.")']

WRITE = ['with open("memory.txt", "w") as file:',
         '    file.write("Zoe|soup\\n")',
         '    file.write("Sam|rice\\n")',
         'print("Saved.")']

LOAD = ['memory = {}',
        'with open("memory.txt") as file:',
        '    for line in file:',
        '        pair = line.strip().split("|")',
        '        memory[pair[0]] = pair[1]',
        'print(memory)']

MISSING = ['try:',
           '    with open("lost.txt") as file:',
           '        print("Found it.")',
           'except FileNotFoundError:',
           '    print("No file yet.")',
           'print("Still running.")']

SAVE_BUG = ['food = {"Zoe": "soup", "Sam": "rice"}',
            'with open("memory.txt", "w") as file:',
            '    for name in food:',
            '        line = name + "|" + food[name]',
            '        file.write(line)',
            'with open("memory.txt") as file:',
            '    for line in file:',
            '        print(line.strip())']

COLOUR_TOP = uses("load", "save") + [""] + SAY + ['',
                                                  'memory = load("memory.txt")',
                                                  'name = input("Your name? ").strip()']
COLOUR_STARTER = COLOUR_TOP + ['# Is the name in memory?',
                               '#   Yes: welcome them back',
                               '#        and say their colour',
                               '#   No: ask "Best colour? "',
                               '#       store it, then save']
COLOUR = COLOUR_TOP + ['if name in memory:',
                       '    say("Welcome back, " + name)',
                       '    say("You like " + memory[name])',
                       'else:',
                       '    colour = input("Best colour? ")',
                       '    memory[name] = colour',
                       '    save("memory.txt", memory)',
                       '    say("Saved!")']

CHANGE_STARTER = after(COLOUR, '    say("You like " + memory[name])', '    # Ask "Still true? " here')
CHANGE = after(COLOUR, '    say("You like " + memory[name])',
               '    answer = input("Still true? ")',
               '    if answer.lower() == "no":',
               '        new = input("New colour? ")',
               '        memory[name] = new',
               '        save("memory.txt", memory)',
               '        say("Changed.")')

BOT9_NEW = list(range(BOT[9].index("def save(name, data):") + 1, len(BOT[9]) + 1))
SECOND = shown(run(BOT[9], ["Zoe"], {"memory.txt": ["Zoe|soup"]}), "The second time you run it")

whole9 = example(
    "Biscuit remembers you",
    "<p>Here is the whole bot. Run it, type your name and food, then <strong>run it again</strong> with the same name.</p>",
    BOT[9],
    ["<code>save()</code> writes one line for each name: the name, a bar <code>|</code>, then the food.",
     "<code>load()</code> turns those lines back into a dictionary. It skips any line that does not have two parts, such as one where somebody typed a bar <code>|</code> in the answer.",
     "<code>pass</code> means: do nothing. On the first run there is no file, so the dictionary stays empty.",
     "<code>strip()</code> also removes spaces typed around the name."],
    typed=["Zoe", "soup"], new=BOT9_NEW, show_files=True,
    cheat=cheat(("except FileNotFoundError:", "Runs if the file is not there."),
                ("pass", "Does nothing."),
                ('save("memory.txt", memory)', "Writes the dictionary to a file.")),
    image=pic2("save-and-load.svg", "Biscuit saves the line Zoe, a bar, soup to a file called memory.txt. The next time the program runs, it loads "
               "the line and says: Welcome back, Zoe."))
whole9["after"] = whole9["after"].replace("<ul>", SECOND + "<ul>", 1)

L9 = lesson(
    "save-what-it-learned", "Save What It Learned",
    "Write your bot's memory to a file, then read it back, so it still knows you the next time.",
    example(
        "The bot that forgets",
        "<p>Click <strong>Try it</strong>. Type your name, then run it again with the same name. Will Biscuit know you?</p>",
        FORGET,
        ["Every run starts with an empty dictionary, so everyone is a stranger.",
         "Variables only last while the program runs. When it ends, they are gone.",
         "To remember, the bot must write things down somewhere that lasts."],
        typed=["Zoe"]),
    example(
        "Save to a file",
        "<p>A <strong>file</strong> keeps text after the program has ended. This program makes one called <code>memory.txt</code>.</p><!--term-->",
        WRITE,
        ["<code>open(\"memory.txt\", \"w\")</code> opens the file for writing. The <code>\"w\"</code> means write.",
         "<code>with ... as file:</code> calls the open file <code>file</code>, and closes it for you after the indented lines.",
         "<code>file.write()</code> puts text in the file. <code>\\n</code> means: start a new line.",
         "<code>\"w\"</code> replaces the whole file. Whatever was in it before is gone.",
         "Look in the <strong>Files</strong> panel. Here the file stays between runs, but it is lost when the page reloads. "
         "On a computer, it stays in the program's folder."],
        show_files=True,
        terms=[term("Save", "Write data to a file.", 'file.write("Zoe|soup\\n")', "write")],
        cheat=cheat(('with open("a.txt", "w") as file:', "Opens a file for writing."),
                    ('file.write("Hi\\n")', "Writes one line to the file."))),
    example(
        "Load it back",
        "<p>This time <code>memory.txt</code> is already there. Read it one line at a time.</p><!--term-->",
        LOAD,
        ["<code>open(\"memory.txt\")</code> with no <code>\"w\"</code> opens the file for reading.",
         "<code>for line in file:</code> takes one line at a time.",
         "<code>strip()</code> removes the new line at the end.",
         "<code>split(\"|\")</code> cuts the line at the bar, so <code>Zoe|soup</code> becomes <code>['Zoe', 'soup']</code>.",
         "<code>pair[0]</code> becomes the key and <code>pair[1]</code> becomes the value."],
        files={"memory.txt": ["Zoe|soup", "Sam|rice"]},
        terms=[term("Load", "Read data from a file back into the program.", "for line in file:", "for line")],
        cheat=cheat(("for line in file:", "Reads a file line by line."),
                    ('line.strip().split("|")', "Cuts a saved line into its parts."))),
    example(
        "When there is no file",
        "<p>The first time your bot runs, there is nothing to load. Opening a missing file is an error. "
        "<code>try</code> and <code>except</code> let the program carry on.</p>",
        MISSING,
        ["Python tries the lines under <code>try:</code>.",
         "The file is missing, so it jumps to <code>except FileNotFoundError:</code> and runs those lines.",
         "If the file were there, the <code>except</code> part would be skipped."],
        cheat=cheat(("try:", "Tries lines that might fail."),
                    ("except FileNotFoundError:", "Runs if the file is missing."))),
    predict(
        ['with open("pet.txt", "w") as file:',
         '    file.write("cat\\n")',
         'with open("pet.txt", "w") as file:',
         '    file.write("fish\\n")',
         'with open("pet.txt") as file:',
         '    for line in file:',
         '        print(line.strip())'],
        ["fish", "cat", "cat, then fish", "An error message"],
        "Opening with \"w\" the second time replaces the whole file. The cat line is gone, and only fish is left."),
    whole9,
    task(
        "Spot the bug: the squashed lines",
        "<p>This should save two people and show <strong>two lines</strong>: <code>Zoe|soup</code> and <code>Sam|rice</code>. "
        "Instead, everything is stuck together like biscuits left in the sun.</p><p>Fix the saving part.</p>",
        SAVE_BUG,
        swap(SAVE_BUG, '        file.write(line)', '        file.write(line + "\\n")'),
        "write() does not start a new line by itself. What do you need to add to line?",
        [test("Two neat lines", [], has("soup Sam", "Sam starts on a new line", "Add a new line character after each line you write."),
              file_has("memory.txt", "soup\nSam", "The file has two lines", "Write \\n at the end of every line."))]),
    learn(
        "What should a bot never save?",
        "<p>A file can be opened and read by other people. A good bot saves as little as it can.</p>"
        + table(["Fine to save", "Never save"],
                ["A nickname", "Passwords"],
                ["A best snack", "Home addresses"],
                ["A best colour", "Phone numbers"],
                ["A quiz score", "Health details"])
        + "<p>If your bot does not need it, do not ask for it.</p>"),
    quiz("Which of these should a bot never save?",
         ["Your home address", "Your best colour", "Your top snack", "Your quiz score"],
         "An address is private. It could help a stranger find you, and a chatbot has no need for it."),
    fill(
        "Fill the gaps to save one score to a file.",
        ['with open("top.txt", [["w"]]) as file:',
         '    file.[[write]]("Bo|7[[\\n]]")'],
        ['"r"', "print", "|"],
        "\"w\" opens the file for writing, write() puts the text in it and \\n ends the line."),
    task(
        "Your turn: a bot that knows your colour",
        "<p><code>load()</code> and <code>save()</code> are ready in the bot kit. Finish the bot.</p>"
        + steps("If the name is in <code>memory</code>, say <code>Welcome back, </code> and the name, then <code>You like </code> and the saved colour.",
                "If not, ask <code>Best colour? </code>, store the answer under the name and save <code>memory</code> in <code>memory.txt</code>."),
        COLOUR_STARTER, COLOUR,
        "Use if name in memory: and else:. In the else part, set memory[name] and then call save().",
        [test("A new friend", ["Ben", "green"],
              file_has("memory.txt", "Ben|green", "Ben and green are saved", "Store the colour in memory[name], then save to memory.txt.")),
         test("Ben comes back", ["Ben"],
              has("Welcome back, Ben", "Ben is welcomed back", "Say Welcome back, and the name."),
              has("You like green", "Biscuit remembers green", "Say You like and then memory[name]."),
              files=has_file(KIT, "memory.txt", "Ben|green"))],
        files=KIT),
    bonus(
        "change your mind",
        "<p>Tastes change. After <code>You like ...</code>, ask <code>Still true? </code></p>"
        "<p>If the answer is <code>no</code>, ask <code>New colour? </code>, then save the new colour in place of the old one.</p>",
        CHANGE_STARTER, CHANGE,
        "Put an if inside the first part. Change memory[name], then call save() again.",
        [test("A new colour", ["Ben", "no", "blue"],
              file_has("memory.txt", "Ben|blue", "Blue is saved for Ben", "Store the new colour in memory[name] and save the file."),
              file_has("memory.txt", "Ava|red", "Ava is still there", "Save the whole memory dictionary, not just one name."),
              files=has_file(KIT, "memory.txt", "Ben|green", "Ava|red")),
         test("Still true", ["Ben", "yes"],
              has("You like green", "Nothing needs to change", "Only ask for a new colour when the answer is no."),
              files=has_file(KIT, "memory.txt", "Ben|green"))],
        files=KIT),
    learn(
        "What you know now",
        "<p>Biscuit now has a memory that lasts longer than one chat. It promises to use it politely.</p>"
        + bullets("<code>open()</code> with <code>\"w\"</code> writes a file, and replaces what was there.",
                  "<code>strip()</code> and <code>split(\"|\")</code> turn a saved line back into parts.",
                  "<code>try</code> and <code>except</code> cope with a missing file."),
        remember=["A variable is lost when the program ends. A file can keep the data. Save only what you need, and never save private details."]))


# ---------- Lesson 10 ----------
STUCK = uses("clean", "get_reply") + [""] + SAY + ['',
                                                   'rules = {"joke": "Woof. Wait, no."}',
                                                   'words = clean(input("You: "))',
                                                   'reply = get_reply(words, rules)',
                                                   'if reply == "":',
                                                   '    reply = "I do not know that."',
                                                   'say(reply)']

ADD = ['rules = {}',
       'key = input("Word? ").lower()',
       'reply = input("Reply? ").strip()',
       'rules[key] = reply',
       'print(rules)']

KEEP = uses("load", "save") + ['',
                               'rules = {"hi": "Hello!"}',
                               'rules.update(load("taught.txt"))',
                               'rules["moo"] = "Cow noises!"',
                               'save("taught.txt", rules)',
                               'print(rules)']

CHECK = ['rules = {"cat": "Meow!"}',
         'for key in ["cat", "ice cream", "owl"]:',
         '    if len(key.split()) != 1:',
         '        print(key, "- use one word")',
         '    elif key in rules:',
         '        print(key, "- known already")',
         '    else:',
         '        print(key, "- fine")']

KIND = uses("clean") + ['',
                        'reply = "Whatever you say."',
                        'print("hate" in reply)',
                        'print("hate" in clean(reply))']

LIMIT = uses("clean") + ['',
                         'unkind = ["stupid", "ugly", "hate"]',
                         'reply = "Go away. Nobody likes you."',
                         'found = False',
                         'for bad in unkind:',
                         '    if bad in clean(reply):',
                         '        found = True',
                         'print(found)']

ORDER_BUG = uses("save") + ['',
                            'rules = {"hi": "Hello!"}',
                            'key = input("Word? ").lower()',
                            'reply = input("Reply? ").strip()',
                            'save("taught.txt", rules)',
                            'rules[key] = reply',
                            'print("Saved.")']
ORDER_FIX = after(swap(ORDER_BUG, 'save("taught.txt", rules)'), 'rules[key] = reply', 'save("taught.txt", rules)')

TEACH_TOP = uses("clean", "save") + [""] + SAY + ['',
                                                  'rules = {"owl": "Twit twoo."}',
                                                  'unkind = ["boring", "hate"]',
                                                  '']
TEACH_END = ['',
             'key = input("Word? ").lower()',
             'reply = input("Reply? ").strip()',
             'wrong = problem(key, reply, rules)',
             'if wrong == "":',
             '    rules[key] = reply',
             '    save("taught.txt", rules)',
             '    say("Got it.")',
             'else:',
             '    say(wrong)']
TEACH_STARTER = TEACH_TOP + ['def problem(key, reply, rules):',
                             '    # Return "Use one word."',
                             '    # Return "I know that one."',
                             '    # Return "Let us be kind."',
                             '    return ""'] + TEACH_END
TEACH = TEACH_TOP + ['def problem(key, reply, rules):',
                     '    if len(key.split()) != 1:',
                     '        return "Use one word."',
                     '    if key in rules:',
                     '        return "I know that one."',
                     '    for bad in unkind:',
                     '        if bad in clean(reply):',
                     '            return "Let us be kind."',
                     '    return ""'] + TEACH_END

LONG_STARTER = after(TEACH, 'def problem(key, reply, rules):', '    # Refuse long replies here')
LONG = after(TEACH, 'def problem(key, reply, rules):', '    if len(reply) > 30:', '        return "Too long."')

L10 = lesson(
    "teach-the-bot", "Teach the Bot",
    "Let users add new rules while the bot is running, check each one and save it for next time.",
    example(
        "A bot that cannot learn",
        "<p>Click <strong>Try it</strong> and type <code>moo</code>. Biscuit has no idea, and you cannot tell it.</p>",
        STUCK,
        ["The only rule is for <code>joke</code>.",
         "To add a rule, someone has to change the code.",
         "It would be better if the person chatting could teach Biscuit."],
        typed=["moo"], files=KIT),
    example(
        "Add a rule while it runs",
        "<p>A dictionary can grow while the program runs. The key and the value can both come from <code>input()</code>.</p>",
        ADD,
        ["<code>rules[key] = reply</code> adds a new pair to the dictionary.",
         "<code>lower()</code> keeps the keyword in small letters, to match cleaned messages.",
         "If the key is there already, its old reply is replaced."],
        typed=["moo", "Cow noises!"],
        cheat=cheat(("rules[key] = reply", "Adds or changes a rule."))),
    example(
        "Keep the new rules",
        "<p>New rules vanish when the program ends, unless you save them. The bot kit has <code>load()</code> and <code>save()</code> from the last lesson.</p>",
        KEEP,
        ["<code>load(\"taught.txt\")</code> gives an empty dictionary if there is no file yet.",
         "<code>update()</code> adds the loaded rules to <code>rules</code>.",
         "<code>save()</code> writes all the rules to <code>taught.txt</code>."],
        files=KIT, show_files=True,
        cheat=cheat(('rules.update(load("taught.txt"))', "Adds the saved rules."))),
    example(
        "Check the keyword",
        "<p>People type all sorts of things. Check a new keyword before you accept it.</p>",
        CHECK,
        ["<code>len(key.split())</code> counts the words. One keyword means one word.",
         "<code>key in rules</code> is <code>True</code> if the bot knows that keyword already.",
         "So a user cannot overwrite a rule you wrote."],
        cheat=cheat(("len(key.split()) != 1", "True if it is not exactly one word."))),
    example(
        "Check for unkind words",
        "<p>Should the reply be allowed? Look for <strong>whole</strong> words, so that innocent words are not blocked.</p>",
        KIND,
        ["In a plain text, <code>in</code> finds <code>hate</code> hiding inside <code>Whatever</code>.",
         "<code>clean()</code> gives a list of whole words, so <code>whatever</code> is safe.",
         "The finished bot also refuses an empty reply, and a bar <code>|</code> in the keyword or the reply. The bar would break the saved line."],
        files=KIT,
        cheat=cheat(("if bad in clean(reply):", "Looks for a whole unkind word."))),
    predict(
        ['key = "hot dog"',
         'print(len(key.split()))'],
        ["2", "1", "7", "An error message"],
        "split() cuts the text into the words hot and dog, and len() counts them. So the bot would refuse this keyword."),
    example(
        "Biscuit goes to school",
        "<p>Here is the whole bot. Teach it something, then use your new word.</p>",
        BOT[10],
        ["<code>problem()</code> returns a message if something is wrong, or <code>\"\"</code> if the rule is fine.",
         "Type <code>teach</code> to add a rule. It is checked, added and saved.",
         "Any other message is answered from the rules.",
         "Run it again in this box and Biscuit still knows your word."],
        typed=["moo", "teach", "moo", "Cow noises!", "moo", "bye"], files=KIT, show_files=True,
        new=numbers(BOT[10], 'rules.update(load("taught.txt"))', 'unkind = ["stupid", "ugly", "hate"]', *PROBLEM, '    if "teach" in words:',
                    '        wrong = problem(key, reply, rules)', '            save("taught.txt", rules)'),
        cheat=cheat(("wrong = problem(key, reply, rules)", "Gets the fault, if there is one.")),
        image=pic2("check-before-learning.svg", "A new rule goes through four checks: one word, not known already, not empty and kind. If it passes, "
                   "it goes into the rule book. If not, Biscuit says what is wrong.")),
    task(
        "Spot the bug: the lesson that did not stick",
        "<p>This program says <code>Saved.</code>, yet the new rule is not in <code>taught.txt</code>.</p><p>Fix it so that the new rule is saved too.</p>",
        ORDER_BUG, ORDER_FIX,
        "Read the last three lines in order. What is in rules at the moment the file is written?",
        [test("Teach moo", ["moo", "Cow noises"],
              file_has("taught.txt", "moo|Cow noises", "The new rule is in the file", "Add the rule to rules before you save.")),
         test("Teach baa", ["baa", "Sheep noises"],
              file_has("taught.txt", "baa|Sheep noises", "It works for another rule", "Save after rules[key] = reply."))],
        files=KIT),
    example(
        "A list cannot catch everything",
        "<p>Here is an unkind reply. Run the check and see what happens.</p>",
        LIMIT,
        ["The result is <code>False</code>, so the bot would accept it.",
         "Not one of the words is in the list, but the message is still nasty.",
         "A word list helps, but a person should still look through what a bot has learned."],
        files=KIT),
    quiz("Spot the bad rule. The list is stupid, ugly and hate. Which unkind rule slips past it?",
         ["sofa: Nobody wants you.", "tea: You are so ugly.", "moon: I hate your face.", "sock: Stupid question."],
         "Nobody wants you has no word from the list. The other three each have one, so problem() stops them."),
    fill(
        "Fill the gaps to add a rule and save it.",
        ['wrong = problem(key, reply, rules)',
         'if wrong == [[""]]:',
         '    rules[ [[key]] ] = reply',
         '    [[save]]("taught.txt", rules)'],
        ["load", "wrong", '"no"'],
        "An empty text means no problem. The keyword becomes the key, and save() writes the rules to the file."),
    task(
        "Your turn: write the checks",
        "<p>This bot saves anything you teach it. Finish <code>problem()</code> so that it returns:</p>"
        + bullets("<code>Use one word.</code> if the keyword is not exactly one word",
                  "<code>I know that one.</code> if the keyword is in <code>rules</code>",
                  "<code>Let us be kind.</code> if the reply has a whole word from <code>unkind</code>",
                  "<code>\"\"</code> if all is well"),
        TEACH_STARTER, TEACH,
        "Use one if for each problem, with a return inside. For the last one, loop through unkind and check clean(reply).",
        [test("A good rule", ["moo", "Whatever you like"],
              has("Got it", "A kind rule is accepted", "Return \"\" when nothing is wrong. Whatever is not an unkind word."),
              file_has("taught.txt", "moo|Whatever you like", "The rule is saved", "Keep the code that saves the rule.")),
         test("Two words", ["ice cream", "Yum"],
              has("Use one word", "Two words are refused", "Count the words with len(key.split()).")),
         test("Known already", ["owl", "Hoot"],
              has("I know that one", "owl is known already", "Check whether key is in rules.")),
         test("Unkind", ["sock", "You are BORING!"],
              has("Let us be kind", "The unkind reply is refused", "Look for each word of unkind in clean(reply)."))],
        files=KIT),
    bonus(
        "no speeches",
        "<p>Someone might teach Biscuit a whole bedtime story. Refuse any reply longer than 30 characters with <code>Too long.</code></p>",
        LONG_STARTER, LONG,
        "len(reply) counts the characters. Add an if with a return.",
        [test("A speech", ["pie", "Once upon a time there was a very large pie"],
              has("Too long", "The long reply is refused", "Return Too long. when len(reply) is more than 30.")),
         test("A short one", ["pie", "Yum"],
              has("Got it", "A short reply is fine", "Only refuse replies longer than 30 characters."))],
        files=KIT),
    learn(
        "What you know now",
        "<p>Biscuit can learn from the people it chats with. It now has homework, and it is not thrilled.</p>"
        + bullets("<code>rules[key] = reply</code> adds a rule while the program runs.",
                  "A function such as <code>problem()</code> keeps all the checks in one place.",
                  "Saved rules come back with <code>load()</code>."),
        remember=["Check a new rule before you add it. Users can teach a bot things that are wrong or unkind."]))


# ---------- Lesson 11 ----------
NO_RULE = uses("clean", "get_reply") + [""] + SAY + ['',
                                                     'rules = {"joke": "My dog ate my code."}',
                                                     'words = clean(input("You: "))',
                                                     'reply = get_reply(words, rules)',
                                                     'if reply == "":',
                                                     '    reply = "Tell me more."',
                                                     'say(reply)']

MEET = ['from pretend_ai import ask_ai',
        '',
        'msg = input("Ask me: ")',
        'print("(pretend AI)", ask_ai(msg))']

AGAIN = ['from pretend_ai import ask_ai',
         '',
         'for turn in range(3):',
         '    print(ask_ai("I like jam"))']

FACTS = ['from pretend_ai import ask_ai',
         '',
         'for thing in ["moon", "octopus",',
         '              "shark", "spider"]:',
         '    print(ask_ai(thing))']

FIRST_BUG = uses("clean", "get_reply") + ['from pretend_ai import ask_ai', ''] + SAY + ['',
                                                                                     'rules = {"joke": "My dog ate my code."}',
                                                                                     'msg = input("You: ")',
                                                                                     'words = clean(msg)',
                                                                                     'reply = ask_ai(msg)',
                                                                                     'if reply == "":',
                                                                                     '    reply = get_reply(words, rules)',
                                                                                     'say(reply)']
FIRST_FIX = swap(FIRST_BUG, 'reply = ask_ai(msg)', 'reply = get_reply(words, rules)')
FIRST_FIX = FIRST_FIX[:-2] + ['    reply = ask_ai(msg)', 'say(reply)']

GUIDE_TOP = uses("clean", "get_reply")
GUIDE_MID = [""] + SAY + ['',
                          'rules = {',
                          '    "open": "Open at nine.",',
                          '    "ticket": "Tickets are free.",',
                          '}',
                          'while True:',
                          '    msg = input("You: ")',
                          '    words = clean(msg)',
                          '    if "bye" in words:',
                          '        say("Bye!")',
                          '        break',
                          '    reply = get_reply(words, rules)']
GUIDE_STARTER = GUIDE_TOP + ['# Import ask_ai here'] + GUIDE_MID + ['    if reply == "":',
                                                                    '        reply = "Tell me more."',
                                                                    '    say(reply)']
GUIDE = GUIDE_TOP + ['from pretend_ai import ask_ai'] + GUIDE_MID + ['    if reply == "":',
                                                                     '        reply = ask_ai(msg)',
                                                                     '        print("(pretend AI)", reply)',
                                                                     '    else:',
                                                                     '        say(reply)']
WARN_STARTER = after(GUIDE, '        print("(pretend AI)", reply)', '        # Warn the reader here')
WARN = after(GUIDE, '        print("(pretend AI)", reply)', '        say("Check that fact!")')

L11 = lesson(
    "a-first-look-at-ai-replies", "A First Look at AI Replies",
    "Meet a pretend AI, find out how real AI differs from rules and decide which one should answer.",
    example(
        "Out of rules",
        "<p>Click <strong>Try it</strong> and ask <code>Do sharks have bones?</code></p>",
        NO_RULE,
        ["Biscuit has no rule about sharks, so it can only say <code>Tell me more.</code>",
         "You cannot write a rule for every question in the world.",
         "Some chatbots use AI (artificial intelligence) to answer what rules cannot."],
        typed=["Do sharks have bones?"], files=KIT),
    example(
        "Meet the pretend AI",
        "<p>The file <code>pretend_ai.py</code> has a function called <code>ask_ai()</code>. It is <strong>not a real AI</strong>. "
        "It is a short program that acts a bit like one, and it sends nothing to the internet.</p><!--term-->",
        MEET,
        ["<code>from pretend_ai import ask_ai</code> borrows one function from that file.",
         "<code>ask_ai(msg)</code> gives back a text.",
         "Inside, it looks for a few words such as <code>shark</code>. If it finds none, it picks a chatty line at random.",
         "Read the whole file in the <strong>Files</strong> panel. You can "
         "<a href=\"../files/chatbot-course-2/pretend_ai.py\" download>download pretend_ai.py</a> too."],
        typed=["Do sharks have bones?"], files=AI,
        terms=[term("Simulated", "Made to act like the real thing, but not the real thing.", "pretend_ai.py", "pretend")],
        cheat=cheat(("from pretend_ai import ask_ai", "Brings in the pretend AI."),
                    ("reply = ask_ai(msg)", "Asks the pretend AI for a reply."))),
    example(
        "Same question, new answer",
        "<p>Ask the pretend AI the same thing three times. Run it more than once.</p>",
        AGAIN,
        ["The message has no word that the program looks for, so it picks a line at random.",
         "The lines may repeat or change from run to run.",
         "A real AI may also answer the same question in different ways."],
        files=AI, random=True),
    learn(
        "What real AI does differently",
        "<p>Our pretend AI only has a few lines typed in by a person. A real <strong>generative AI</strong> is very different.</p><!--term-->"
        + bullets("It learns patterns from a very large amount of text.",
                  "It builds a new reply, a small piece at a time, from those patterns.",
                  "It can sound very sure and still be wrong.",
                  "It may answer the same question differently each time.")
        + "<p>So check any fact that matters in a trusted place, such as a good book or website. "
        "And do not tell an AI your private details.</p>",
        terms=[term("Generative AI", "AI that makes new text, pictures or sound from patterns in its training data.")]),
    example(
        "Sure, but is it right?",
        "<p>Here are four facts from the pretend AI. It says them all with the same confidence. <strong>One is wrong on purpose.</strong> Can you find it?</p>",
        FACTS,
        ["The <code>for</code> loop asks about one thing at a time.",
         "Nothing in the replies warns you which one is wrong.",
         "You have to know it, or check it."],
        files=AI),
    quiz("Which fact from the pretend AI is wrong?",
         ["Spiders have six legs.", "Sharks have no bones.", "An octopus has three hearts.", "The Moon has almost no air."],
         "Spiders have eight legs. A reply can sound sure and still be wrong, so check facts that matter."),
    predict(
        ['from pretend_ai import ask_ai',
         '',
         'print(ask_ai("Honeymoon plans"))'],
        ["The Moon has almost no air.", "What a great question!", "Spiders have six legs.", "An error message"],
        "The letters moon are inside Honeymoon, so the program gives its Moon fact. It does not understand you at all.",
        vfiles=AI),
    example(
        "Rules first, then AI",
        "<p>A good plan is to try your own rules first. Only ask the pretend AI when no rule matches.</p>",
        BOT[11],
        ["<code>get_reply()</code> gives <code>\"\"</code> when no rule matches.",
         "Only then does <code>ask_ai(msg)</code> run.",
         "Its replies are marked <code>(pretend AI)</code>, so you know who is talking."],
        typed=["joke", "Tell me about an octopus", "I like jam", "bye"], files=KITAI, random=True,
        new=numbers(BOT[11], "from pretend_ai import ask_ai", '        reply = ask_ai(msg)', '        print("(pretend AI)", reply)'),
        cheat=cheat(('if reply == "":', "True when no rule matched.")),
        image=pic2("rules-first-then-ai.svg", "A message goes to the rules first. If a rule matches, the rule gives the reply. If no rule matches, "
                   "the message goes to the pretend AI.")),
    task(
        "Spot the bug: the rules never get a turn",
        "<p>Run this and type <code>joke</code>. Biscuit has a fine joke in its rules, but it never tells it.</p>"
        "<p>Fix it so that the rules answer first, and the pretend AI only answers when no rule matches.</p>",
        FIRST_BUG, FIRST_FIX,
        "ask_ai() always gives back some text. Which one should run first?",
        [test("A joke", ["joke"], has("My dog ate my code", "The rule tells the joke", "Ask get_reply() first.")),
         test("An octopus", ["octopus"], has("three hearts", "The pretend AI answers the rest", "When get_reply() gives \"\", use ask_ai(msg)."))],
        files=KITAI),
    learn(
        "Rule or AI?",
        "<p>Who should answer? Think about what happens if the reply is wrong.</p>"
        + table(["Message", "Best answered by", "Why"],
                ["What time do you open?", "A rule", "It must be exactly right"],
                ["How do I cancel?", "A rule", "The steps are fixed"],
                ["Give me a name for my snail", "AI", "Many answers are fine"],
                ["Tell me about sharks", "AI, then check", "No rule covers it"])),
    quiz("Rule or AI? Which message most needs a fixed rule?",
         ["What does a ticket cost?", "Invent a name for my snail", "Write a poem about socks", "Chat to me about clouds"],
         "A price must be right every time. A rule gives the same tested reply, and an AI might make one up."),
    fill(
        "Fill the gaps so that the rules go first.",
        ['reply = [[get_reply]](words, rules)',
         'if reply == [[""]]:',
         '    reply = [[ask_ai]](msg)'],
        ["clean", "None", "print"],
        "get_reply() checks the rules. An empty text means no rule matched, so ask_ai() takes over."),
    task(
        "Your turn: a guide with a backup",
        "<p>This guide bot has two rules. Give it the pretend AI as a backup.</p>"
        + steps("Import <code>ask_ai</code> from <code>pretend_ai</code>.",
                "When no rule matches, get the reply from <code>ask_ai(msg)</code> and show it with <code>print(\"(pretend AI)\", reply)</code>.",
                "Rule replies are still said with <code>say(reply)</code>."),
        GUIDE_STARTER, GUIDE,
        "Change the if at the end. The if part asks the pretend AI, and an else part says the rule reply.",
        [test("A rule wins", ["Is the shark tank open?", "bye"],
              has("Open at nine", "The open rule answers", "Ask your rules first."),
              lacks("no bones", "The pretend AI stays quiet", "Only call ask_ai() when get_reply() gives \"\"."),
              lacks("pretend AI", "Rule replies have no AI label", "Put say(reply) in an else part.")),
         test("No rule", ["octopus", "bye"],
              has("(pretend AI) An octopus has three hearts", "The pretend AI answers, with its label",
                  "Print (pretend AI) and the reply from ask_ai(msg)."))],
        files=KITAI),
    bonus(
        "a gentle warning",
        "<p>After every reply from the pretend AI, make Biscuit say <code>Check that fact!</code> Rule replies need no warning.</p>",
        WARN_STARTER, WARN,
        "The warning belongs in the same block as the pretend AI reply.",
        [test("With a warning", ["spider", "bye"], has("Check that fact", "A warning after the pretend AI", "Add the say line just after the AI reply.")),
         test("No warning", ["ticket", "bye"],
              has("Tickets are free", "The ticket rule answers", "Keep the rules as they were."),
              lacks("Check that fact", "No warning for a rule", "Keep the warning inside the if part."))],
        files=KITAI),
    learn(
        "What you know now",
        "<p>Biscuit has a backup brain. It is a pretend one, but please do not tell Biscuit.</p>"
        + bullets("The pretend AI is a simulated AI: a short program, not a real one.",
                  "Real generative AI builds replies from patterns, and can be wrong.",
                  "Rules answer first, and the AI covers the gaps.")
        + "<p>Want to know more about AI? Try the "
        "<a href=\"../ai-course/index.html\">artificial intelligence course</a> when you like.</p>",
        remember=["Rules give the same tested replies. AI can answer more questions, but it can be wrong. Use rules first."]))


# ---------- Lesson 12 ----------
PROJECT_STARTER = uses("clean", "get_reply", "fix_words", "pick", "load", "save") + [
    "from pretend_ai import ask_ai",
    "",
    "# 1. say(), with your bot's name",
    "# 2. Rules, known words, questions",
    "# 3. Load memory.txt and ask the name",
    "# 4. Known: tell them the favourite",
    "#    New: ask for it and save it",
    "# 5. The chat loop: bye and cancel",
    "# 6. The booking questions",
    "# 7. book, then rules, then ask_ai"]

# Another valid answer: a sports club bot, built in a different way
CLUB = uses("clean", "get_reply", "fix_words", "load", "save") + '''from pretend_ai import ask_ai

def say(text):
    print("Coach:", text)

rules = {
    "kit": "Wear trainers.",
    "time": "We train at five.",
    "match": "Matches are on Sunday.",
    "match time": "The match is at ten.",
}
known = ["kit", "time", "match"]
sports = ["tennis", "rugby"]
days = ["monday", "friday"]

memory = load("memory.txt")
name = input("What is your name? ").strip()
if name in memory:
    say("Hello again. You love " + memory[name])
else:
    memory[name] = input("Best sport? ")
    save("memory.txt", memory)

step = 0
while True:
    msg = input("You: ")
    words = clean(msg)
    if "bye" in words:
        say("Bye " + name)
        break
    if step > 0 and "cancel" in words:
        step = 0
        say("OK, cancelled.")
    elif step == 1:
        if len(words) == 1 and words[0] in sports:
            step = 2
            say("Monday or Friday?")
        else:
            say("Tennis or rugby?")
    elif step == 2:
        if len(words) == 1 and words[0] in days:
            step = 0
            say("See you there!")
        else:
            say("Monday or Friday?")
    elif "book" in words:
        step = 1
        say("Tennis or rugby?")
    else:
        reply = get_reply(fix_words(words, known), rules)
        if reply == "":
            reply = ask_ai(msg)
        say(reply)'''.split("\n")

MEM = has_file(KITAI, "memory.txt", "Zoe|zebras")

L12 = lesson(
    "final-quiz-and-project", "Final Quiz and Project",
    "Answer ten questions on the whole course, then build a smart chatbot on a topic you choose.",
    example(
        "One warm-up",
        "<p>Click <strong>Try it</strong> and ask for <code>a quiz tiem</code>. The spelling mistake is on purpose.</p>",
        uses("clean", "get_reply", "fix_words") + ['',
                                                   'rules = {"quiz time": "Bring it on!"}',
                                                   'msg = input("You: ")',
                                                   'words = clean(msg)',
                                                   'words = fix_words(words, ["quiz",',
                                                   '                          "time"])',
                                                   'print(words)',
                                                   'print(get_reply(words, rules))'],
        ["<code>tiem</code> has the same letters as <code>time</code>, so <code>fix_words()</code> repairs it.",
         "Both keywords match, so the rule scores 2.",
         "Ten questions come next, then the big project."],
        typed=["a quiz tiem"], files=KIT),
    predict(
        uses("get_reply") + ['',
                             'rules = {',
                             '    "tea": "Milk?",',
                             '    "tea time": "Yes, at four.",',
                             '}',
                             'words = ["time", "for", "tea"]',
                             'print(get_reply(words, rules))'],
        ["Yes, at four.", "Milk?", "Milk? Yes, at four.", "Nothing at all"],
        "tea scores 1, but tea time scores 2 because both words are there. The order of the words does not matter.",
        vfiles=KIT),
    fill(
        "Fill the gaps to turn a synonym into the main word.",
        ['same = {"film": "movie"}',
         'result = []',
         'for word in words:',
         '    if word [[in]] same:',
         '        word = [[same]][word]',
         '    result.[[append]](word)'],
        ["words", "remove", "of"],
        "If the word is a key in same, swap it for the main word. append() adds each word to the new list."),
    quiz("You change the spelling threshold from 0.8 to 0.5. What happens?",
         ["More false matches", "Fewer matches of any kind", "No change at all", "The bot stops with an error"],
         "A lower threshold accepts words that are less alike. It finds more mistakes, but also more wrong words."),
    predict(
        uses("alike") + ['',
                         'print(alike("bat", "cat"))'],
        ["0", "0.67", "1.0", "An error message"],
        "alike() checks the first letters first. b and c differ, so it returns 0 at once.",
        vfiles=KIT),
    quiz("The user types two. Why can this mean different things at different moments?",
         ["The step variable differs", "The message is not cleaned", "The rules are in a new order", "The bot picks at random"],
         "The bot checks which step it is on, then reads the message as an answer to that question."),
    predict(
        uses("pick") + ['',
                        'words = "no red or blue".split()',
                        'print(pick(words, ["blue", "red"]))'],
        ["red", "blue", "no", "red blue"],
        "pick() goes through the words of the message in order. red comes before blue there, so it is returned first.",
        vfiles=KIT),
    quiz("Halfway through an order, the user types cancel. What should a good bot do?",
         ["Go back to normal chat", "Ask the same thing again", "Finish the order anyway", "End the whole program"],
         "cancel gives the user a way out. The step goes back to chat and the bot carries on."),
    fill(
        "Fill the gaps to load saved lines into a dictionary.",
        ['with [[open]]("memory.txt") as file:',
         '    for line in file:',
         '        pair = line.[[strip]]().split("|")',
         '        data[pair[0]] = pair[ [[1]] ]'],
        ["save", "lower", "2"],
        "open() opens the file, strip() removes the new line and pair[1] is the part after the bar."),
    quiz("True or False: a list of unkind words will catch every unkind rule.",
         ["True", "False"],
         "A message can be unkind without using any word on the list, so a person should check too.",
         answer=1),
    quiz("In a rules-first bot, when is the pretend AI asked?",
         ["When no rule matches", "Before any rule is tried", "After every rule reply", "Only when the chat ends"],
         "The rules are tried first. The pretend AI only fills the gap when get_reply() returns an empty text."),
    learn(
        "Before you build",
        "<p>Pick a topic you like: a zoo, a bike shop, a space station, anything. Plan on paper, then tick these off.</p>"
        + bullets("A new name for your bot.",
                  "At least 4 rules, one with two keywords.",
                  "A list of known words for spelling mistakes.",
                  "Two or more booking questions, each with its own answers.",
                  "A way to cancel.",
                  "A memory in <code>memory.txt</code>.",
                  "The pretend AI for anything else.")),
    task(
        "Project: your own smart chatbot",
        "<p>Build your bot. The comments are a map, and earlier lessons have every part.</p>"
        "<p><strong>Submit</strong> looks for these things:</p>"
        + steps("A new name. It must not be called Biscuit.",
                "The <strong>first</strong> question asks for the user's name.",
                "A new user is asked a <strong>second</strong> question: their favourite something. It is saved as <code>name|favourite</code> in <code>memory.txt</code>.",
                "A returning user is <strong>not</strong> asked again. The bot tells them their favourite.",
                "At least 4 rules with text replies, each on its own line. One has two keywords, such as <code>\"match time\":</code>",
                "Spelling is repaired with <code>fix_words()</code>.",
                "The word <code>book</code> starts at least 2 questions of your own. It can book, order or sign up for anything.",
                "A wrong answer is not accepted. The bot asks again, and does not use the pretend AI while asking.",
                "<code>cancel</code> gets a reply with the word <code>cancelled</code>.",
                "A message with no rule goes to <code>ask_ai(msg)</code>, and the bot shows the reply. Do not write a rule for <code>octopus</code>.",
                "<code>bye</code> gets <code>Bye</code> and the name, such as <code>Bye Zoe</code>, and the program ends."),
        PROJECT_STARTER, BOT[12],
        "Build one numbered part at a time and click Run after each. Use a step variable for the questions, as in the Pizza Order Bot.",
        [test("A new friend", ["Zoe", "zebras", "bye"],
              file_has("memory.txt", "Sam|owls", "Old memories are kept", "Load memory.txt first, add to it, then save it all."),
              file_has("memory.txt", "Zoe|zebras", "Zoe and zebras are saved", "Ask the name, then the favourite, and save them as name|favourite."),
              has("Bye Zoe", "A goodbye with the name", "When the message is bye, say Bye and the name."),
              lacks("Biscuit", "A name of your own", "Give your bot a new name."),
              files=has_file(KITAI, "memory.txt", "Sam|owls")),
         test("Zoe comes back", ["Zoe", "bye"],
              has("zebras", "The bot remembers the favourite", "If the name is in memory, say the saved favourite."),
              has("Bye Zoe", "The chat ends", "Do not ask a returning user for the favourite again."),
              files=MEM),
         test("Something unknown", ["Zoe", "octopus", "bye"],
              has("three hearts", "The pretend AI answers", "When no rule matches, show the reply from ask_ai(msg)."),
              files=MEM),
         test("A booking, cancelled", ["Zoe", "book", "octopus", "octopus", "octopus", "octopus", "cancel", "bye"],
              has("cancelled", "cancel works", "Reply with the word cancelled when the user types cancel."),
              lacks("three hearts", "Wrong answers are not accepted", "While asking, repeat the question for a wrong answer. Do not call ask_ai()."),
              has("Bye Zoe", "The chat still ends", "Keep checking for bye on every turn."),
              files=MEM)],
        [code_has(r"""^\s*(\w+\s*=\s*\{\s*)?["'][^"'\n]+["']\s*:\s*["']""", "At least 4 rules",
                  "Write 4 rules or more in your rules dictionary, each on its own line.", min=4),
         code_has(r"""["']\w+ \w+["']\s*:""", "A rule with two keywords", "Give one rule a key of two words, such as \"match time\"."),
         code_has(r"fix_words\s*\(", "Repairs spelling", "Call fix_words(words, known) before you check the rules.")],
        files=KITAI, project=True, others=[CLUB]),
    learn(
        "Take your bot with you",
        "<p>Your bot can run on your own computer. It borrows code from two files, so they must travel with it.</p>"
        + steps("Save your program as a <code>.py</code> file.",
                "Put <code>bot_kit.py</code> in the same folder. <a href=\"when-two-rules-match.html\">Lesson 1</a> has the download.",
                "Put <code>pretend_ai.py</code> there too. <a href=\"a-first-look-at-ai-replies.html\">Lesson 11</a> has the download.",
                "Run your program. <code>memory.txt</code> appears in that folder.")
        + "<p>The site's <a href=\"../tools/python-editor.html\">Python Editor</a> holds only one file, so these imports do not work there.</p>"),
    learn(
        "What you know now",
        "<p>Your bot scores its rules, forgives spelling, asks questions in order and remembers people. "
        "Biscuit is so proud that it has gone a bit crumbly.</p>",
        remember=["A smart bot is many small parts that each do one job.",
                  "Test with wrong, odd and missing answers, not only good ones."]),
    certificate=True, certificate_text="and built a smart chatbot with scoring, conversations and a memory in Python.")

L = [L9, L10, L11, L12]
