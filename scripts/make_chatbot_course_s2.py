"""Chatbots Basic, Section 2: A Bot with Lots to Say (lessons 6 to 10). Change the words here and run make_chatbot_course.py."""
from chatbot_course_lib import *


def with_after(lines, match, *new):
    """A copy of lines with the new lines put after the first line that equals match."""
    k = lines.index(match) + 1
    return lines[:k] + list(new) + lines[k:]


# ---------- Lesson 6 ----------
# Step: the old bot as it was in Lesson 4, and the same bot with a "hello" rule
HELLO_STARTER = with_after(with_after(BOT[4], '    msg = input("You: ")', "    # Clean msg and split it here"),
                           '        break', "    # Add a hello rule below")
HELLO_SOLUTION = with_after(BOT[6], '        break', '    elif "hello" in words:', '        print(bot, "Hello to you!")')

LOWER_BUG = ['bot = "Biscuit:"',
             'msg = input("You: ")',
             'msg.lower()',
             'if "cat" in msg:',
             '    print(bot, "Meow!")',
             'else:',
             '    print(bot, "Try cat.")']

L6 = lesson(
    "capitals-and-commas", "Capitals and Commas",
    "Teach your bot to read CAT, cat! and Cat as the same word, and to stop finding cats inside other words.",
    example(
        "Try to confuse Biscuit",
        "<p>This is your bot from Lesson 4. Click <strong>Try it</strong> and type the messages in the table to catch it out.</p>"
        + table(["Type this", "What might go wrong?"],
                ["CAT", "Capital letters"],
                ["Concatenate", "The letters c, a, t are hiding inside"],
                ["PIZZA!", "Capitals and a mark"],
                ["I like endgames", "Another word hiding inside"]),
        BOT[4],
        ["<code>Concatenate</code> fooled it. The word holds the letters <code>cat</code>.",
         "<code>CAT</code> fooled it too. To Python, <code>C</code> and <code>c</code> are different letters.",
         "The bot is not being rude. It does exactly what the code says."],
        typed=["Zoe", "Concatenate", "CAT", "bye"]),
    example(
        "Clean the message",
        "<p>Before looking for keywords, tidy the message up. This is called <strong>cleaning</strong> it.</p><!--term-->",
        ['msg = "CAT, please!"',
         'msg = msg.lower()',
         'for mark in "!?.,\'":',
         '    msg = msg.replace(mark, "")',
         'print(msg)'],
        ["<code>msg.lower()</code> makes a copy of the text in small letters.",
         "You must store the copy with <code>msg =</code>, or it is lost.",
         "The <code>for</code> loop takes one mark at a time: first <code>!</code>, then <code>?</code>, and so on.",
         "<code>msg.replace(mark, \"\")</code> swaps that mark for nothing.",
         "The last mark inside the quotes is <code>'</code>, so <code>don't</code> becomes <code>dont</code>."],
        terms=[term("Clean", "Change a message to a simple form, so it is easier to match.", "msg = msg.lower()", "lower()")],
        image=pic("clean-the-message.svg", "A message being cleaned in three boxes from top to bottom. First box: CAT, please! An arrow labelled lower() "
                  "leads to the second box: cat, please! An arrow labelled remove marks leads to the third box: cat please."),
        cheat=cheat(("msg = msg.lower()", "Makes every letter small."),
                    ('msg = msg.replace("!", "")', "Removes every ! from the text."))),
    example(
        "Whole words, not parts",
        "<p><code>in</code> finds letters anywhere in a text, even in the middle of a word. <code>split()</code> cuts the text into words, so you can check whole words.</p><!--term-->",
        ['msg = "i like this hat"',
         'words = msg.split()',
         'print(words)',
         'print("hi" in msg)',
         'print("hi" in words)'],
        ["<code>msg.split()</code> cuts the text at the spaces and gives back a <strong>list</strong>.",
         "Python shows a list in square brackets, with commas between the values.",
         "<code>\"hi\" in msg</code> is <code>True</code>, because <code>this</code> has <code>hi</code> inside it.",
         "<code>\"hi\" in words</code> is <code>False</code>. No word in the list is exactly <code>hi</code>."],
        terms=[term("List", "Many values kept in order under one name.", 'words = ["my", "hat"]', '["my", "hat"]')],
        image=pic("part-or-word.svg", "Two boxes side by side. Left box, titled Part of a word: the word this, with the letters hi highlighted, and the answer "
                  "True. Right box, titled Whole words: the four words i, like, this, hat in separate tiles, and the answer to hi: False."),
        cheat=cheat(("words = msg.split()", "Cuts a text into a list of words."),
                    ('if "hi" in words:', "True only if hi is a whole word."))),
    predict(
        ['msg = "Concatenate!"',
         'msg = msg.lower()',
         'words = msg.split()',
         'if "cat" in words:',
         '    print("Meow!")',
         'else:',
         '    print("No cat here.")'],
        ["No cat here.", "Meow!", "concatenate!", "An error message"],
        "The list holds one word, concatenate! with its mark. That is not exactly cat, so the else part runs."),
    example(
        "Biscuit learns to clean",
        "<p>Here is the whole bot with cleaning added.</p>",
        BOT[6],
        ["<code>input(\"You: \").lower()</code> makes the message small as soon as it arrives.",
         "The loop removes the marks, then <code>split()</code> makes the list <code>words</code>.",
         "Every rule now checks <code>words</code>, so only whole words count.",
         "<code>BYE!</code> now ends the chat, and so does <code>ok bye</code>."],
        typed=["Zoe", "CAT!", "Pizza, please.", "BYE!"],
        new=[5, 6, 7, 8, 9, 12, 14, 16],
        cheat=cheat(('msg = input("You: ").lower()', "Reads a message and makes it small."))),
    task(
        "Spot the bug: the capitals still win",
        "<p>Run this and type <code>CAT</code>. Biscuit says <code>Try cat.</code>, which is not helpful when you just did.</p>"
        "<p>Fix it so that <code>CAT</code>, <code>Cat</code> and <code>cat</code> all get <code>Meow!</code>. Other words should still get <code>Try cat.</code></p>",
        LOWER_BUG,
        [l if l != "msg.lower()" else "msg = msg.lower()" for l in LOWER_BUG],
        "lower() gives back a new text. It does not change msg by itself. Where does the new text go?",
        [test("Big letters", ["CAT"], has("Meow", "CAT gets Meow!", "Store the small letters version in msg before the if.")),
         test("One capital", ["Cat"], has("Meow", "Cat gets Meow!", "Cat should match too. Make the message small before the if.")),
         test("Another word", ["dog"], has("Try cat", "dog gets Try cat.", "Keep the else reply: Try cat."))]),
    fill(
        "Fill the gaps so that CAT! is cleaned and matched.",
        ['msg = input("You: ")',
         'msg = msg.[[lower]]()',
         'msg = msg.[[replace]]("!", "")',
         'words = msg.[[split]]()',
         'if "cat" in words:',
         '    print("Biscuit: Meow!")'],
        ["upper", "remove", "cut"],
        "lower() makes small letters, replace() removes the mark and split() makes a list of words."),
    quiz("Why does the bot check words instead of msg?",
         ["So parts of words do not match", "So the loop can run much faster", "So capital letters are kept", "So the bot can shout back"],
         "words is a list, so in looks for a whole word. In a plain text, in also finds letters inside other words."),
    task(
        "Your turn: a tidy bot that says hello",
        "<p>Give Biscuit its cleaning powers, then a new rule.</p>"
        + steps("Clean <code>msg</code>: small letters, no marks. Then split it into <code>words</code>.",
                "Change every check, including <code>bye</code>, to use <code>words</code>.",
                "Add a rule: the word <code>hello</code> gets the reply <code>Hello to you!</code>"),
        HELLO_STARTER, HELLO_SOLUTION,
        "Look back at the step called Biscuit learns to clean. A rule has two lines: an elif line, then an indented print line.",
        [test("Shouting hello", ["Zoe", "HELLO!", "bye"],
              has("Hello to you", "HELLO! gets Hello to you!", "Clean the message, and add the hello rule with the reply Hello to you!")),
         test("A cat in disguise", ["Zoe", "Concatenate", "BYE!"],
              lacks("Meow", "Concatenate gets no Meow!", "Check words, not msg, so that part of a word does not match."),
              has("Bye Zoe", "BYE! ends the chat", "Clean the message before you check for bye."))]),
    bonus(
        "more marks to remove",
        "<p>People decorate messages like <code>*cat*</code> and <code>-pizza-</code>. Make Biscuit remove <code>*</code> and <code>-</code> as well.</p>",
        with_after(BOT[6], '    msg = input("You: ").lower()', "    # Remove * and - too"),
        [l.replace('"!?.,\'"', '"!?.,\'*-"') for l in BOT[6]],
        "The loop removes every mark in the text after the word in. You can add to that text.",
        [test("Stars", ["Zoe", "*cat*", "bye"], has("Meow", "*cat* gets Meow!", "Remove the * mark before you split.")),
         test("Dashes", ["Zoe", "-pizza-", "bye"], has("Save me a slice", "-pizza- gets Save me a slice!", "Remove the - mark before you split."))]),
    learn(
        "What you know now",
        "<p>Biscuit can now cope with shouting, commas and sneaky words like <code>Concatenate</code>.</p>"
        + bullets("<code>lower()</code> makes a copy in small letters.",
                  "<code>replace()</code> can remove marks you do not want.",
                  "<code>split()</code> turns a text into a list of words."),
        remember=["Clean the message before you look for keywords. Compare whole words, not parts of words.",
                  "<code>lower()</code> and <code>replace()</code> give back a new text. Store it."]))


# ---------- Lesson 7 ----------
RULES_BUG = ['bot = "Biscuit:"',
             'my_rules = {',
             '    "cat": ["Meow!"]',
             '    "dog": ["Woof!"],',
             '}',
             'word = input("cat or dog? ")',
             'print(bot, my_rules[word][0])']

FIVE_STARTER = ["my_rules = {", "    # Write 5 rules here", "}"] + BOT[7][7:]
FIVE_SOLUTION = ["my_rules = {",
                 '    "dog": ["Woof!"],',
                 '    "moon": ["I hear it is cheesy."],',
                 '    "tea": ["Do not dunk me!"],',
                 '    "rain": ["I hate going soggy."],',
                 '    "sleep": ["Bots just reboot."],',
                 "}"] + BOT[7][7:]

SECRET_STARTER = with_after(with_after(BOT[7], '    "space": ["I get spacesick."],', "    # Add the secret rule here"),
                            "    print(bot, reply)", "    # Say the second part here")
SECRET_SOLUTION = with_after(with_after(BOT[7], '    "space": ["I get spacesick."],', '    "secret": [', '        "Psst.",',
                                        '        "Look under the sofa.",', "    ],"),
                             "    print(bot, reply)", '    if "secret" in words:', '        more = my_rules["secret"][1]', '        print(bot, more)')

L7 = lesson(
    "rules-in-a-dictionary", "Rules in a Dictionary",
    "Keep your rules as pairs of keywords and replies, so a new rule takes one line instead of a new elif.",
    example(
        "Look it up",
        "<p>A long chain of <code>elif</code> lines gets tiring. Click <strong>Try it</strong>, type <code>cat</code> or <code>dog</code>, then change a reply.</p>",
        ['bot = "Biscuit:"',
         'my_rules = {',
         '    "cat": "Meow!",',
         '    "dog": "Woof!",',
         '}',
         'word = input("cat or dog? ")',
         'print(bot, my_rules[word])'],
        ["<code>my_rules</code> holds two pairs inside curly brackets <code>{ }</code>.",
         "Each pair is a word, a colon <code>:</code> and a reply. A comma ends the pair.",
         "<code>my_rules[word]</code> finds the reply that goes with your word.",
         "Type a word that is not there, such as <code>fish</code>, and Python stops with a <code>KeyError</code>."],
        typed=["cat"],
        cheat=cheat(('my_rules = {"cat": "Meow!"}', "Makes a dictionary with one pair."),
                    ("my_rules[word]", "Gets the value for that key."))),
    example(
        "Keys and values",
        "<p><code>my_rules</code> is called a <strong>dictionary</strong>. It works like a real one: you look up a word and get what goes with it.</p>"
        "<!--term--><!--term--><!--term-->",
        ['my_rules = {',
         '    "cat": "Meow!",',
         '    "dog": "Woof!",',
         '}',
         'for key in my_rules:',
         '    print(key, my_rules[key])'],
        ["The words <code>cat</code> and <code>dog</code> are the <strong>keys</strong>.",
         "The replies are the <strong>values</strong>.",
         "<code>for key in my_rules:</code> takes the keys one at a time, in the order you wrote them.",
         "<code>my_rules[key]</code> gets the value for the key in hand."],
        terms=[term("Dictionary", "Pairs of keys and values. You look up the key to get the value.", '{"cat": "Meow!"}', "{"),
               term("Key", "The word you look up.", '{"cat": "Meow!"}', '"cat"'),
               term("Value", "What you get back.", '{"cat": "Meow!"}', '"Meow!"')],
        image=pic("dictionary-pairs.svg", "A table titled my_rules with two columns, Key and Value. The first row has cat, an arrow, and Meow! The second row "
                  "has dog, an arrow, and Woof!"),
        cheat=cheat(("for key in my_rules:", "Goes through every key in the dictionary."))),
    example(
        "A value can be a list",
        "<p>A value can be a list, so one keyword can keep more than one reply.</p>",
        ['my_rules = {',
         '    "cat": ["Meow!", "Purr."],',
         '    "dog": ["Woof!"],',
         '}',
         'print(my_rules["cat"])',
         'print(my_rules["cat"][0])'],
        ["The square brackets make a list, even when it holds one reply.",
         "<code>my_rules[\"cat\"]</code> gives the whole list.",
         "<code>[0]</code> picks the first item. Python starts counting at 0.",
         "<code>[1]</code> would pick the second item, <code>Purr.</code>"],
        cheat=cheat(('my_rules["cat"][0]', "The first reply in the list for cat."))),
    predict(
        ['my_rules = {',
         '    "game": ["I win at tag."],',
         '    "robot": ["Beep."],',
         '}',
         'words = "a robot game".split()',
         'for key in my_rules:',
         '    if key in words:',
         '        print(my_rules[key][0])',
         '        break'],
        ["I win at tag.", "Beep.", "Both of the replies", "Nothing at all"],
        "The loop follows the dictionary, not the message. game comes first in my_rules, so it wins and break stops the search."),
    example(
        "Biscuit gets a rule book",
        "<p>The whole chain of <code>elif</code> lines is gone.</p>",
        BOT[7],
        ["<code>reply</code> starts as the fallback reply.",
         "The <code>for</code> loop checks each key. A match puts a better reply in <code>reply</code>.",
         "The <code>break</code> inside the <code>for</code> loop stops the search, not the chat.",
         "<code>A robot game?</code> has two keywords. <code>game</code> wins because it comes first in <code>my_rules</code>."],
        typed=["Zoe", "A robot game?", "Space!", "bye"],
        new=[1, 2, 3, 4, 5, 6, 7, 19, 20, 21, 22, 23, 24],
        cheat=cheat(("reply = my_rules[key][0]", "Takes the first reply for that keyword."))),
    task(
        "Spot the bug: the missing comma",
        "<p>This program stops before it asks anything. Python reports a <code>SyntaxError</code>, which means it cannot read the code.</p>"
        "<p>Fix it so that <code>cat</code> gets <code>Meow!</code> and <code>dog</code> gets <code>Woof!</code></p>",
        RULES_BUG,
        [l if l != '    "cat": ["Meow!"]' else '    "cat": ["Meow!"],' for l in RULES_BUG],
        "Look at the end of each line inside the curly brackets. What goes between two pairs?",
        [test("Ask for the cat", ["cat"], has("Meow", "cat gets Meow!", "Check the punctuation between the two rules.")),
         test("Ask for the dog", ["dog"], has("Woof", "dog gets Woof!", "Check the punctuation between the two rules."))]),
    quiz("In the pair \"sun\": [\"Hot.\"], what is \"sun\"?",
         ["The key", "The value", "The list", "The loop"],
         "The key is the word you look up. The value is what you get back, here a list with one reply."),
    fill(
        "Fill the gaps to finish the dictionary and the loop.",
        ['my_rules = {',
         '    "sun"[[:]] ["Too bright."][[,]]',
         '    "rain": ["Soggy."],',
         '}',
         'for key [[in]] my_rules:',
         '    print(key, my_rules[key])'],
        ["=", ";", "of"],
        "A colon joins a key to its value, a comma separates the pairs, and for ... in goes through the keys."),
    task(
        "Your turn: write your own rule book",
        "<p>Fill <code>my_rules</code> with 5 rules of your own. Each rule looks like this: <code>\"moon\": [\"Cheesy!\"],</code></p>"
        + bullets("Each key is one word in small letters, with no marks.",
                  "Each value is a list in square brackets.",
                  "Change the fallback reply too, so it suggests your words."),
        FIVE_STARTER, FIVE_SOLUTION,
        "Write one rule on each line between the curly brackets. Put a comma at the end of each one.",
        [test("A short chat", ["Zoe", "Hmm?", "bye"],
              has("Bye Zoe", "The chat ends with bye", "Keep the code under my_rules as it was, apart from the fallback reply."))],
        checks=[code_has(r"""["'][^"'\n]+["']\s*:\s*\[""", "At least 5 rules with lists",
                         "Write 5 rules like this one, each with a list: \"moon\": [\"Cheesy!\"],", min=5)]),
    bonus(
        "a rule with a twist",
        "<p>Add a sixth rule with the key <code>secret</code> and two replies: <code>Psst.</code> and <code>Look under the sofa.</code></p>"
        "<p>When the message has the word <code>secret</code>, Biscuit should say both replies, one after the other.</p>",
        SECRET_STARTER, SECRET_SOLUTION,
        "The loop already says the first reply. After print(bot, reply), use an if to print item [1] of the secret list.",
        [test("Ask for a secret", ["Zoe", "Secret?", "bye"],
              has("Psst", "The first reply is Psst.", "Add the secret rule with Psst. as its first reply."),
              has("under the sofa", "The second reply appears too", "When secret is in words, print the second reply as well.")),
         test("No secret asked", ["Zoe", "cat", "bye"],
              lacks("under the sofa", "The secret stays hidden", "Only say the second reply when secret is in words."))]),
    learn(
        "What you know now",
        "<p>Biscuit has a rule book. To teach it something new, you add one pair.</p>"
        + bullets("A dictionary keeps pairs inside <code>{ }</code>.",
                  "A list inside it can hold several replies.",
                  "The keys are checked in the order you wrote them."),
        remember=["In a dictionary, the keyword is the key and the replies are the value.",
                  "<code>[0]</code> gets the first item in a list."]))


# ---------- Lesson 8 ----------
SEARCH_BUG = [l.replace("for key in rules:", "for key in my_rules:").replace("reply = rules[key][0]", "reply = my_rules[key][0]") for l in BOT[8]]
JOIN_STARTER = ["# Import the starter rules here", ""] + BOT[7][:7] + ["# Join both sets into rules here"] + BOT[7][7:]
FOOD_STARTER = with_after(BOT[8], '    "space": ["I get spacesick."],', "    # Add your food rule here")
FOOD_SOLUTION = with_after(BOT[8], '    "space": ["I get spacesick."],', '    "food": ["Biscuits, obviously."],')

L8 = lesson(
    "import-ready-made-rules", "Import Ready-made Rules",
    "Give your bot ten more rules in one go by importing them from another Python file.",
    example(
        "Borrow some rules",
        "<p>Someone has written ten rules for you in a file called <code>starter_rules.py</code>. Click <strong>Try it</strong>, then change <code>joke</code> to <code>music</code>.</p>"
        "<!--term--><!--term-->",
        ['import starter_rules',
         '',
         'bot = "Biscuit:"',
         'joke = starter_rules.rules["joke"]',
         'print(bot, joke[0])'],
        ["<code>import starter_rules</code> brings the file into your program. Leave off the <code>.py</code>.",
         "<code>starter_rules.rules</code> means: the dictionary <code>rules</code> inside that file.",
         "Look in the <strong>Files</strong> panel under the output to read the whole file.",
         "Its keys are hi, hello, joke, weather, music, food, homework, bored, name and help."],
        imports=True,
        terms=[term("Module", "A Python file whose code you can use in your program.", "starter_rules.py", ".py"),
               term("Import", "Bring a module into your program.", "import starter_rules", "import")],
        cheat=cheat(("import starter_rules", "Brings in the file starter_rules.py."),
                    ('starter_rules.rules["joke"]', "Gets the joke replies from that file."))),
    example(
        "Pour one set into another",
        "<p>Now you have two dictionaries of rules. <code>update()</code> copies the pairs from one into the other.</p>",
        ['rules = {"cat": "Meow!"}',
         'new = {"cat": "Purr.", "dog": "Woof!"}',
         'rules.update(new)',
         'print(rules["cat"])',
         'print(rules["dog"])'],
        ["<code>rules.update(new)</code> adds every pair from <code>new</code> to <code>rules</code>.",
         "<code>dog</code> was not in <code>rules</code>, so it is added.",
         "<code>cat</code> was there already, so the new value replaces the old one.",
         "The dictionary <code>new</code> stays as it was."],
        image=pic("two-sets-one-bot.svg", "Two boxes at the top, labelled starter_rules and my_rules. An arrow from each leads down into one box labelled rules. "
                  "The arrow from starter_rules is numbered 1 and the arrow from my_rules is numbered 2. Under the rules box: same keyword? Number 2 wins."),
        cheat=cheat(("rules.update(new)", "Adds the pairs from new to rules."))),
    predict(
        ['import starter_rules',
         'my_rules = {"joke": ["Knock."]}',
         'rules = {}',
         'rules.update(starter_rules.rules)',
         'rules.update(my_rules)',
         'print(rules["joke"][0])'],
        ["Knock.", "I had a RAM joke. I forgot it.", "My dog ate my code.", "An error message"],
        "Both sets have the key joke. my_rules is added last, so its value replaces the imported one.",
        vfiles=FILE),
    example(
        "Biscuit with two sets of rules",
        "<p>Here is the whole bot. It makes an empty dictionary, <code>rules = {}</code>, and pours both sets into it.</p>",
        BOT[8],
        ["The starter rules go in first and yours go in second, so yours win.",
         "The loop now searches <code>rules</code>, which holds everything.",
         "Biscuit says <code>Hello, {name}!</code> word for word. It is very pleased to meet you, whoever <code>{name}</code> is.",
         "You will fix that in the next lesson."],
        typed=["Zoe", "Hello!", "joke", "bye"],
        new=[1, 10, 11, 12, 25, 27],
        imports=True,
        cheat=cheat(("rules = {}", "Makes an empty dictionary."))),
    task(
        "Spot the bug: the rules that never answer",
        "<p>Run this and type <code>joke</code>. The starter rules were imported and joined, yet Biscuit says <code>Try cat or game.</code></p>"
        "<p>Find out which dictionary the bot searches, and fix it.</p>",
        SEARCH_BUG, BOT[8],
        "Look at the for loop and the line that picks the reply. Which dictionary holds both sets?",
        [test("A joke", ["Zoe", "joke", "bye"], has("RAM joke", "joke gets the RAM joke", "The loop should search the dictionary that holds both sets.")),
         test("Some music", ["Zoe", "music", "bye"], has("heavy metal", "music gets I love heavy metal.", "Take the reply from the joined dictionary too.")),
         test("Your own rule", ["Zoe", "cat", "bye"], has("Meow", "cat still gets Meow!", "Keep your own rules joined in."))],
        imports=True),
    quiz("True or False: rules.update(my_rules) removes all the old pairs from rules.",
         ["True", "False"],
         "update() keeps the old pairs. It only replaces a value when the same key is in both dictionaries.",
         answer=1),
    fill(
        "Fill the gaps to import the starter rules and copy them into rules.",
        ['[[import]] starter_rules',
         '',
         'rules = {}',
         'rules.[[update]](starter_rules.[[rules]])',
         'print(rules["food"][0])'],
        ["include", "append", "file"],
        "import brings in the module, update() copies the pairs, and starter_rules.rules is the dictionary inside the file.",),
    task(
        "Your turn: join both sets",
        "<p>Give Biscuit all the rules.</p>"
        + steps("Import <code>starter_rules</code> at the top.",
                "Make an empty dictionary called <code>rules</code>.",
                "Add the starter rules, then add <code>my_rules</code>.",
                "Make the chat loop use <code>rules</code>."),
        JOIN_STARTER, BOT[8],
        "You need one import line, three lines to join, and two changes inside the loop.",
        [test("An imported rule", ["Zoe", "weather", "bye"],
              has("Sunny in my laptop", "weather gets Sunny in my laptop.", "Add the starter rules to rules, and search rules in the loop.")),
         test("Your own rule", ["Zoe", "pizza", "bye"],
              has("Save me a slice", "pizza gets Save me a slice!", "Add my_rules to rules as well."))],
        checks=[code_has(r"^\s*(import|from)\s+starter_rules", "Imports starter_rules", "Put import starter_rules at the top.")],
        imports=True),
    bonus(
        "your idea of food",
        "<p>The imported <code>food</code> rule says <code>I only eat microchips.</code> Biscuit has other ideas.</p>"
        "<p>Make the message <code>food</code> get the reply <code>Biscuits, obviously.</code> Do not change the file <code>starter_rules.py</code>.</p>",
        FOOD_STARTER, FOOD_SOLUTION,
        "If two sets have the same key, the one added last wins. Which set is added last?",
        [test("Snack time", ["Zoe", "food", "bye"],
              has("Biscuits obviously", "food gets Biscuits, obviously.", "Add a food rule to my_rules with that reply."),
              lacks("microchips", "No more microchips", "Your food rule must be added after the starter rules."))],
        imports=True),
    learn(
        "On your own computer",
        "<p>The <code>import</code> line needs the file <code>starter_rules.py</code> to be there. To run your bot on your own computer:</p>"
        + steps("Download <a href=\"../files/chatbot-course/starter_rules.py\" download>starter_rules.py</a>.",
                "Save it in the same folder as your program.",
                "Keep the name exactly as it is, then run your program.")
        + "<p>The site's <a href=\"../tools/python-editor.html\">Python Editor</a> holds only one file, so this <code>import</code> does not work there. "
        "It works in these lessons and on your own computer.</p>"),
    learn(
        "What you know now",
        "<p>Biscuit gained ten rules, and you typed only a few lines. That is a good swap.</p>"
        + bullets("<code>import</code> brings in another Python file.",
                  "<code>module.name</code> reaches something inside it.",
                  "<code>update()</code> copies pairs from one dictionary into another."),
        remember=["If two sets have the same keyword, the set you add last wins.",
                  "A module must be where your program can find it, such as in the same folder."]))


# ---------- Lesson 9 ----------
CHOICE_BUG = ['import random',
              '',
              'bot = "Biscuit:"',
              'cat = "Meow!"',
              'print(bot, random.choice(cat))']
CHOICE_FIX = CHOICE_BUG[:3] + ['cat = ["Meow!", "Meow meow!"]', CHOICE_BUG[4]]

PICK_STARTER = BOT[9][:33] + ["    # Pick one reply from options",
                              "    # Swap {name} for the real name",
                              "    reply = options[0]",
                              "    print(bot, reply)"]

SNACK_STARTER = with_after(with_after(with_after(BOT[9], 'print(bot, "Hi", name)', "# Ask for their best snack here"),
                                      '    "space": ["I get spacesick."],', "    # Add the snack rule here"),
                           "    reply = reply.replace(tag, name)", "    # Swap {snack} for the snack")
SNACK_SOLUTION = with_after(with_after(with_after(BOT[9], 'print(bot, "Hi", name)', 'snack = input("Best snack? ")'),
                                       '    "space": ["I get spacesick."],', '    "snack": ["I love {snack} too."],'),
                            "    reply = reply.replace(tag, name)", '    tag = "{snack}"', "    reply = reply.replace(tag, snack)")

L9 = lesson(
    "random-replies-and-memory", "Random Replies and a Memory",
    "Stop your bot repeating itself, and let it use your name in its replies.",
    example(
        "A bot with moods",
        "<p>A bot that always says the same thing gets dull fast. Click <strong>Try it</strong> and run this a few times.</p>",
        ['import random',
         '',
         'bot = "Biscuit:"',
         'cat = ["Meow!", "Purr.", "Hiss!"]',
         'print(bot, random.choice(cat))'],
        ["<code>random</code> is a module that comes with Python.",
         "<code>random.choice(cat)</code> picks one item from the list <code>cat</code>.",
         "Add your own cat noise to the list, inside the square brackets."],
        random=True,
        image=pic("random-choice.svg", "A list shown as three tiles: Meow!, Purr. and Hiss! An arrow labelled random.choice leads from the list to one box "
                  "below, which holds Purr. A note reads: a different run may pick another."),
        cheat=cheat(("import random", "Brings in Python's random module."),
                    ("random.choice(cat)", "Picks one item from a list."))),
    example(
        "A fallback with variety",
        "<p>The fallback reply is heard a lot, so give it a list of its own. A long list can go over several lines.</p><!--term-->",
        ['import random',
         '',
         'bot = "Biscuit:"',
         'fallback = [',
         '    "Tell me more.",',
         '    "Try cat or joke.",',
         ']',
         'for turn in range(4):',
         '    reply = random.choice(fallback)',
         '    print(bot, reply)'],
        ["The list starts at <code>[</code> and ends at <code>]</code>.",
         "The loop runs 4 times and picks again each time.",
         "The same reply can come up twice in a row. Random means random."],
        random=True,
        terms=[term("Fallback reply", "What the bot says when no rule matches.", "fallback = [", "fallback")],
        cheat=cheat(("random.choice(fallback)", "Picks one of the fallback replies."))),
    example(
        "A memory for names",
        "<p>Your bot already remembers your name in the variable <code>name</code>. Now it can put that name inside a reply.</p>",
        ['bot = "Biscuit:"',
         'name = input("Your name? ")',
         'reply = "You are {name}."',
         'tag = "{name}"',
         'reply = reply.replace(tag, name)',
         'print(bot, reply)'],
        ["<code>{name}</code> is a placeholder. It marks where the real name goes.",
         "<code>replace()</code> swaps the placeholder for what you typed.",
         "This is the fix for the odd <code>Hello, {name}!</code> in the last lesson."],
        typed=["Zoe"],
        cheat=cheat(("reply = reply.replace(tag, name)", "Puts the name where {name} was."))),
    quiz("Which reply can this program never show?",
         ["Snowy.", "Sunny.", "Rainy.", "Windy."],
         "random.choice only picks items that are in the list. Snowy. is not there.",
         code=['import random',
               'sky = ["Sunny.", "Rainy.", "Windy."]',
               'print(random.choice(sky))']),
    predict(
        ['import random',
         'name = "Zoe"',
         'replies = ["Bye {name}."]',
         'reply = random.choice(replies)',
         'print(reply.replace("{name}", name))'],
        ["Bye Zoe.", "Bye {name}.", "Bye name.", "An error message"],
        "The list holds one reply, so choice must pick it. Then replace puts Zoe where {name} was."),
    example(
        "Biscuit stops repeating itself",
        "<p>Here is the whole bot.</p>",
        BOT[9],
        ["<code>cat</code> now has two replies, and there is a <code>fallback</code> list.",
         "<code>options</code> starts as the fallback list. A matching keyword swaps in its own list.",
         "<code>random.choice(options)</code> picks one reply from that list.",
         "The last two changes put your name where <code>{name}</code> was."],
        typed=["Zoe", "Hello!", "cat", "bye"],
        new=[1, 5, 14, 15, 16, 17, 29, 32, 34, 35, 36],
        imports=True, random=True,
        cheat=cheat(("reply = random.choice(options)", "Picks one reply from the matching list."))),
    task(
        "Spot the bug: one letter at a time",
        "<p>Run this a few times. Biscuit says one letter, such as <code>e</code>. <code>random.choice</code> picks from a text one letter at a time.</p>"
        "<p>Make <code>cat</code> a list with two replies, and put <code>Meow</code> in both of them.</p>"
        "<p>An empty list <code>[]</code> is no good either: <code>random.choice</code> stops with an error.</p>",
        CHOICE_BUG, CHOICE_FIX,
        "A list needs square brackets, with a comma between the two replies.",
        [test("First try", [], has("Meow", "Biscuit says a whole Meow", "Make cat a list, and put Meow in both replies.")),
         test("Second try", [], has("Meow", "It works a second time", "Put Meow in every reply in the list."))],
        checks=[code_has(r"random\.choice", "Uses random.choice", "Keep random.choice to pick the reply.")]),
    fill(
        "Fill the gaps to pick a reply and put a name in it.",
        ['[[import]] random',
         'replies = ["Hi {name}!", "Yo!"]',
         'reply = random.[[choice]](replies)',
         'print(reply.[[replace]]("{name}", "Bo"))'],
        ["pick", "swap", "open"],
        "import brings in random, choice picks one reply and replace swaps {name} for Bo."),
    task(
        "Your turn: pick and personalise",
        "<p>This bot has the lists ready, but it always takes the first reply and never fills in <code>{name}</code>.</p>"
        + steps("Use <code>random.choice</code> to pick the reply from <code>options</code>.",
                "Swap <code>{name}</code> in the reply for the name that was typed."),
        PICK_STARTER, BOT[9],
        "Replace the line reply = options[0]. Then use reply.replace with the placeholder and the variable name.",
        [test("A friendly hello", ["Zoe", "hello", "bye"],
              has("Hello Zoe", "hello gets Hello, Zoe!", "Replace {name} with the variable name before you print.")),
         test("Who am I?", ["Sam", "name?", "bye"],
              has("You are Sam", "name gets You are Sam.", "Replace {name} with the variable name before you print."))],
        checks=[code_has(r"random\.choice\s*\(", "Uses random.choice", "Pick the reply with random.choice(options).")],
        imports=True),
    bonus(
        "remember a snack",
        "<p>Make Biscuit remember a snack too.</p>"
        + steps("After saying hi, ask <code>Best snack? </code> and store the answer in <code>snack</code>.",
                "Add a rule with the key <code>snack</code> and the reply <code>I love {snack} too.</code>",
                "Swap <code>{snack}</code> for the stored snack before printing."),
        SNACK_STARTER, SNACK_SOLUTION,
        "Do the same for {snack} as you did for {name}, with two lines just under the name swap.",
        [test("Toast lover", ["Zoe", "toast", "snack", "bye"],
              has("I love toast too", "Biscuit remembers the toast", "Ask for the snack after saying hi, then swap {snack} in the reply."))],
        imports=True),
    learn(
        "What you know now",
        "<p>Biscuit can surprise you, and it remembers who you are until the program ends.</p>"
        + bullets("<code>import random</code> brings in the random module.",
                  "A placeholder such as <code>{name}</code> marks a space to fill.",
                  "A variable is the bot's memory. It is forgotten when the program ends."),
        remember=["<code>random.choice</code> picks one item from a list. The list must not be empty.",
                  "<code>replace()</code> can put a stored name into a reply."]))


# ---------- Lesson 10 ----------
MUSEUM_STARTER = ['# 1. Import random and the rules',
                  '',
                  'my_rules = {',
                  '    # 2. Write 5 museum rules',
                  '}',
                  '# 3. Join both sets into rules',
                  '# 4. Make the fallback list',
                  '',
                  'bot = "Biscuit:"',
                  'name = input("Your name? ")',
                  'print(bot, "Hi", name)',
                  'while True:',
                  '    msg = input("You: ")',
                  '    # 5. Clean msg and split it',
                  '    if msg == "bye":',
                  '        print(bot, "Bye", name)',
                  '        break',
                  '    # 6. Pick a reply and print it']

MUSEUM_RULES = ['my_rules = {',
                '    "dinosaur": [',
                '        "Big bones! Do not lick.",',
                '        "Those bones are very old.",',
                '    ],',
                '    "mummy": [',
                '        "The mummy is from Egypt.",',
                '        "Egypt is in Room 2.",',
                '    ],',
                '    "painting": [',
                '        "Mind the gold frame.",',
                '        "I like this frame.",',
                '    ],',
                '    "ticket": [',
                '        "It is free for {name}.",',
                '        "Good news: free for {name}!",',
                '    ],',
                '    "cafe": [',
                '        "The cake is downstairs.",',
                '        "Try the carrot cake.",',
                '    ],',
                '}']
MUSEUM = (["import random", "import starter_rules", ""] + MUSEUM_RULES + ["rules = {}", "rules.update(starter_rules.rules)", "rules.update(my_rules)",
          "fallback = [", '    "Check your map.",', '    "My map says: hmm.",', "]", ""] + BOT[9][BOT[9].index('bot = "Biscuit:"'):])

L10 = lesson(
    "section-2-quiz-and-project", "Section 2 Quiz and Project",
    "Check what you know about cleaning, dictionaries, modules and random replies, then build a museum guide bot.",
    example(
        "Section 2 review",
        "<p>This little program uses the big ideas of Section 2. Click <strong>Try it</strong>, then type <code>MOON!</code> or anything else.</p><!--term-->",
        ['import random',
         '',
         'bot = "Biscuit:"',
         'my_rules = {',
         '    "moon": ["Cheesy.", "So round."],',
         '}',
         'msg = input("You: ").lower()',
         'words = msg.replace("!", "").split()',
         'options = ["Pardon?"]',
         'for key in my_rules:',
         '    if key in words:',
         '        options = my_rules[key]',
         'print(bot, random.choice(options))'],
        ["<code>lower()</code>, <code>replace()</code> and <code>split()</code> clean the message and cut it into words.",
         "The dictionary links the keyword <code>moon</code> to a list of replies.",
         "<code>random.choice</code> picks one reply from <code>options</code>."],
        typed=["MOON!"], random=True,
        terms=[term("Dictionary", "Pairs of keys and values. You look up the key to get the value.", '{"moon": ["Cheesy."]}', '"moon"')]),
    predict(
        ['msg = "NO WAY!"',
         'msg = msg.lower()',
         'msg = msg.replace("!", "")',
         'print(msg.split())'],
        ["['no', 'way']", "['NO', 'WAY']", "['no', 'way!']", "['no way']"],
        "lower() makes the letters small, replace() removes the ! and split() cuts at the space."),
    predict(
        ['rules = {"tea": "Hot."}',
         'rules.update({"tea": "Cold."})',
         'rules.update({"pie": "Yum."})',
         'print(rules["tea"])'],
        ["Cold.", "Hot.", "Yum.", "An error message"],
        "The second tea value replaces the first. Adding pie does not change tea."),
    quiz("True or False: \"hi\" in \"this\" is True.",
         ["True", "False"],
         "In a plain text, in finds letters inside a word. The letters hi are inside this."),
    quiz("rules = {\"sun\": [\"Hot.\"]}. Which code gets the text Hot.?",
         ['rules["sun"][0]', 'rules["sun"][1]', 'rules["Hot."][0]', 'rules[0]["sun"]'],
         "rules[\"sun\"] gives the list, and [0] picks its first item."),
    quiz("Which line stops with an error?",
         ["random.choice([])", 'random.choice(["a"])', 'random.choice("ab")', 'random.choice(["a", "b"])'],
         "There is nothing to pick from an empty list. A text gives one letter, which is odd but not an error."),
    quiz("Your latest bot finds no keyword in a message. What does it do?",
         ["Picks a fallback reply", "Stops with an error", "Says nothing at all", "Ends the chat"],
         "options starts as the fallback list. If no key matches, random.choice picks from that list."),
    fill(
        "Fill the gaps to clean a message and check for a whole word.",
        ['msg = input("You: ").[[lower]]()',
         'for mark in "!?":',
         '    msg = msg.[[replace]](mark, "")',
         'words = msg.[[split]]()',
         'if "map" in words:',
         '    print("Biscuit: Here!")'],
        ["upper", "remove", "join"],
        "lower() makes small letters, replace() removes each mark and split() makes the list of words."),
    task(
        "Project: Museum Guide Bot",
        "<p>Biscuit has a new job as a museum guide. It promises not to drop crumbs on the exhibits.</p>"
        "<p><strong>Build a bot that:</strong></p>"
        + bullets("imports <code>starter_rules</code> and joins them with <code>my_rules</code>",
                  "cleans each message and checks whole words",
                  "picks every reply with <code>random.choice</code>",
                  "swaps <code>{name}</code> for the name that was typed",
                  "ends with <code>Bye</code> and the name when someone types <code>bye</code>")
        + "<p>Write 5 museum rules in <code>my_rules</code>. Give each one <strong>at least two replies</strong>. "
        "<strong>Every</strong> reply in a rule must hold the checked words, because the bot picks at random.</p>"
        + table(["Key", "Each reply must hold"],
                ["<code>dinosaur</code>", "<code>bones</code>"],
                ["<code>mummy</code>", "<code>Egypt</code>"],
                ["<code>painting</code>", "<code>frame</code>"],
                ["<code>ticket</code>", "<code>free for {name}</code>"],
                ["<code>cafe</code>", "<code>cake</code>"])
        + "<p>Make a <code>fallback</code> list too. Each fallback reply must hold the word <code>map</code>.</p>",
        MUSEUM_STARTER, MUSEUM,
        "Work through the numbered comments in order. Your bot from the last lesson has every part you need.",
        [test("Dinosaurs and mummies", ["Zoe", "Dinosaur?", "MUMMY!!!", "bye"],
              has("bones", "Dinosaur? gets a reply with bones", "Every dinosaur reply needs the word bones. Clean the message too."),
              has("Egypt", "MUMMY!!! gets a reply with Egypt", "Every mummy reply needs the word Egypt. Clean the message too.")),
         test("Art and cake", ["Zoe", "painting", "cafe", "bye"],
              has("frame", "painting gets a reply with frame", "Every painting reply needs the word frame."),
              has("cake", "cafe gets a reply with cake", "Every cafe reply needs the word cake.")),
         test("A ticket", ["Zoe", "ticket", "bye"],
              has("free for Zoe", "The ticket reply uses the name", "Every ticket reply needs free for {name}, and the bot must swap in the name.")),
         test("An imported rule", ["Zoe", "weather", "bye"],
              has("Sunny in my laptop", "weather still works", "Import starter_rules and add its rules to rules.")),
         test("Nonsense, then goodbye", ["Zoe", "blorp", "BYE!"],
              has("map", "blorp gets a fallback with map", "Every fallback reply needs the word map."),
              has("Bye Zoe", "BYE! ends the chat", "Clean the message before you check for bye, and say Bye with the name."))],
        checks=[code_has(r"^\s*(import|from)\s+starter_rules", "Imports starter_rules", "Put import starter_rules at the top."),
                code_has(r"random\.choice\s*\(", "Uses random.choice", "Pick replies with random.choice."),
                code_has(r"""["']\w+["']\s*(:|\]\s*=)\s*\[\s*["'][^\]]*["']\s*,\s*["']""", "5 rules with two or more replies",
                         "Give each of your 5 museum rules a list with at least two replies.", min=5)],
        imports=True, project=True))


L = [L6, L7, L8, L9, L10]
