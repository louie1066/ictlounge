"""Chatbots Intermediate, Section 1: Match Like a Pro (lessons 1 to 4). Change the words here and run make_chatbot2_course.py."""
import difflib

from chatbot2_course_lib import *


def pic2(name, alt):
    return {"src": "chatbot-course-2/" + name, "alt": alt, "width": 640, "height": 480}


def changed(old, new):
    """The line numbers of the lines in new that are new or changed compared with old, for new=[...]."""
    out = []
    for tag, _, _, a, b in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag != "equal":
            out += [n + 1 for n in range(a, b) if new[n]]
    return out


KIT_LINK = '<a href="../files/chatbot-course-2/bot_kit.py" download>bot_kit.py</a>'


# ---------- Lesson 1 ----------
SCORE = kit("score")
GET_REPLY = kit("get_reply")

PET_RULES = ['rules = {',
             '    "feed fish": "Splash! Yum.",',
             '    "fish": "Blub.",',
             '}']
BEST_BUG = (uses("clean", "score") + [""] + PET_RULES
            + ["", "def get_reply(words, rules):", "    best = 0", '    reply = ""', "    for key in rules:", "        points = score(key, words)",
               "        if points > best:", "            reply = rules[key]", "    return reply", "",
               'words = clean(input("You: "))', "reply = get_reply(words, rules)", 'print("Biscuit:", reply)'])
BEST_FIX = after(BEST_BUG, "        if points > best:", "            best = points")

PARK_STARTER = (uses("clean") + ["", 'bot = "Biscuit:"', "rules = {", '    "dog": "Woof!",', '    "park": "I love the park.",',
                                 "    # 1. Add the dog park rule", "}", ""] + SCORE
                + ["", "def get_reply(words, rules):", '    reply = ""', "    for key in rules:", "        if score(key, words) > 0:",
                   "            # 2. Keep the best", "            reply = rules[key]", "            break", "    return reply", "",
                   'words = clean(input("You: "))', "print(bot, get_reply(words, rules))"])
PARK_SOLUTION = (uses("clean") + ["", 'bot = "Biscuit:"', "rules = {", '    "dog": "Woof!",', '    "park": "I love the park.",',
                                  '    "dog park": "Zoomies!",', "}", ""] + SCORE + [""] + GET_REPLY
                 + ["", 'words = clean(input("You: "))', "print(bot, get_reply(words, rules))"])

SORRY_STARTER = BOT[1]
SORRY_SOLUTION = swap(BOT[1], '        reply = "Tell me more."', '        print(bot, "Hmm. No rule.")', '        reply = "Try play or cat."')

L1 = lesson(
    "when-two-rules-match", "When Two Rules Match",
    "Give every rule a score, so your bot picks the rule that fits the message best and not just the first one.",
    example(
        "The first match wins",
        "<p>Welcome back. Biscuit has been practising, mostly on biscuits. In Chatbots Basic, the first keyword that matched won. "
        "Click <strong>Try it</strong> and type <code>play some music</code>.</p>",
        ['rules = {',
         '    "play": "Play what?",',
         '    "music": "La la laaa!",',
         '}',
         'words = input("You: ").split()',
         'for key in rules:',
         '    if key in words:',
         '        print("Biscuit:", rules[key])',
         '        break'],
        ["The message holds both keywords, <code>play</code> and <code>music</code>.",
         "<code>play</code> comes first in the dictionary, so it wins. The music never gets a turn.",
         "Each rule now holds <strong>one</strong> reply, as a text. It is not a list any more.",
         "You asked for music and got a question. A better bot would weigh up <em>all</em> the rules."],
        typed=["play some music"],
        cheat=cheat(('rules = {"play": "Play what?"}', "A rule with one reply."))),
    example(
        "Count the matching words",
        "<p>A key can now be two words, such as <code>play music</code>. To judge a rule, count how many of its words are in the message.</p><!--term-->",
        ['key = "play music"',
         'words = "play some music".split()',
         'total = 0',
         'for word in key.split():',
         '    if word in words:',
         '        total = total + 1',
         'print(total)'],
        ["<code>key.split()</code> turns the key into <code>['play', 'music']</code>.",
         "The loop takes one word of the key at a time.",
         "<code>total</code> goes up by 1 for each word found in the message.",
         "Both words are there, so the score is 2."],
        typed=(),
        terms=[term("Score", "A number that shows how well a rule matches the message.", "total = total + 1", "total")],
        cheat=cheat(("for word in key.split():", "Goes through the words of a key."),
                    ("total = total + 1", "Adds 1 to the count."))),
    example(
        "A function that scores",
        "<p>You will score many rules, so put the counting in a function. <code>score()</code> takes a key and the list of words, "
        "and gives back the number.</p>",
        SCORE + ['',
                 'words = "play some music".split()',
                 'print(score("play", words))',
                 'print(score("play game", words))',
                 'print(score("play music", words))'],
        ["<code>play</code> scores 1. Its one word is in the message.",
         "<code>play game</code> also scores 1. <code>play</code> is there, but <code>game</code> is not.",
         "<code>play music</code> scores 2, so it fits this message best.",
         "A rule does not need all its words to score."],
        image=pic2("score-the-rules.svg", "The message play some music is checked against three rules. The rule play scores 1, play game scores 1 "
                   "and play music scores 2, so play music wins."),
        cheat=cheat(("score(key, words)", "How many words of the key are in words."))),
    example(
        "Keep the best so far",
        "<p>Now check every rule and remember the winner. It is like a talent show where only the top act stays on stage.</p>",
        RULES + [''] + SCORE + [''] + GET_REPLY + ['',
                                                   'words = "play some music".split()',
                                                   'print(get_reply(words, rules))',
                                                   'words = "hello there".split()',
                                                   'print(get_reply(words, rules) == "")'],
        ["<code>best</code> holds the top score so far. <code>reply</code> holds the reply that goes with it.",
         "A rule takes over only when <code>points &gt; best</code>. Then <strong>both</strong> variables change.",
         "There is no <code>break</code>. Every rule gets its turn.",
         "<code>hello there</code> matches nothing, so <code>reply</code> stays <code>\"\"</code>, an empty text. "
         "That means no rule matched, so the last line prints <code>True</code>."],
        cheat=cheat(("if points > best:", "Is this rule better than the winner so far?"),
                    ('if reply == "":', "True when no rule matched."))),
    example(
        "Your bot kit",
        "<p>Functions make programs longer. So the functions of this course are collected in a file called <code>bot_kit.py</code>. "
        "You can import just the ones you need.</p>",
        ['from bot_kit import clean',
         '',
         'words = clean("Play, MUSIC!")',
         'print(words)'],
        ["<code>from bot_kit import clean</code> means: open <code>bot_kit.py</code> and borrow <code>clean</code>.",
         "You can then write <code>clean()</code>, with no <code>bot_kit.</code> in front.",
         "<code>clean()</code> is your friend from Chatbots Basic. It makes small letters, removes marks and splits.",
         "The file already holds functions from later lessons too. Peeking is allowed.",
         f"To use it on your own computer, download {KIT_LINK} and save it in the same folder as your program."],
        files=KIT,
        cheat=cheat(("from bot_kit import clean", "Borrows one function from bot_kit.py."))),
    example(
        "When it is a tie",
        "<p>Two rules can get the same score. Run this and see who wins.</p>",
        uses("get_reply") + [''] + RULES + ['',
                                            'print(get_reply(["music"], rules))',
                                            'print(get_reply(["play"], rules))'],
        ["<code>music</code> alone is in one key, <code>play music</code>. No tie there.",
         "<code>play</code> alone scores 1 for <strong>three</strong> rules: <code>play</code>, <code>play game</code> and <code>play music</code>.",
         "A score of 1 is not <em>more than</em> 1, so a later rule cannot take over.",
         "The first of the three, <code>play</code>, keeps the win. Put your favourite rules first."],
        files=KIT,
        cheat=cheat(("from bot_kit import get_reply", "Borrows get_reply from your kit."))),
    predict(
        uses("get_reply") + ['rules = {',
                             '    "red": "Stop!",',
                             '    "hat": "Nice hat.",',
                             '    "red hat": "Very smart!",',
                             '}',
                             'words = ["my", "red", "hat"]',
                             'print(get_reply(words, rules))'],
        ["Very smart!", "Stop!", "Nice hat.", "All three replies"],
        "red scores 1, hat scores 1 and red hat scores 2. The highest score wins, even though that rule comes last.",
        vfiles=KIT),
    example(
        "Biscuit keeps score",
        "<p>Here is the whole bot. Try <code>play some music</code> again.</p>",
        BOT[1],
        ["<code>score()</code> and <code>get_reply()</code> sit near the top, before the chat loop.",
         "<code>words = clean(input(\"You: \"))</code> reads and cleans in one line.",
         "When <code>get_reply()</code> gives back <code>\"\"</code>, the bot says <code>Tell me more.</code>"],
        typed=["Play some music!", "Play a game?", "Socks.", "bye"],
        new=numbers(BOT[1], "from bot_kit import clean", *[l for l in SCORE + GET_REPLY if l],
                    '    words = clean(input("You: "))', "    reply = get_reply(words, rules)", '    if reply == "":',
                    '        reply = "Tell me more."'),
        files=KIT,
        cheat=cheat(("reply = get_reply(words, rules)", "Asks for the best reply."))),
    task(
        "Spot the bug: the winner is forgotten",
        "<p>Type <code>feed the fish</code>. The rule <code>feed fish</code> scores 2, yet Biscuit says <code>Blub.</code></p>"
        "<p>Fix <code>get_reply()</code> so that <code>feed the fish</code> gets <code>Splash! Yum.</code> A message with only "
        "<code>fish</code> in it is a tie, so it gets the first rule's reply, <code>Splash! Yum.</code></p>",
        BEST_BUG, BEST_FIX,
        "When a rule takes the lead, two things should be stored. Only one of them is.",
        [test("Dinner time", ["feed the fish"], has("Splash Yum", "feed the fish gets Splash! Yum.", "Store the new top score when a rule takes the lead.")),
         test("Just a fish", ["fish"], has("Splash Yum", "fish alone is a tie, so the first rule wins", "A later rule must score more than best to take over."))],
        files=KIT),
    fill(
        "Be the scoreboard. The message is: the dog wants a walk. Work out each score, then name the winner.",
        ['# "walk"      scores [[1]]',
         '# "dog food"  scores [[1]]',
         '# "dog walk"  scores [[2]]',
         '# "cat nap"   scores [[0]]',
         '# Winner: [[dog walk]]'],
        ["3", "dog food"],
        "Count the words of each key that are in the message. dog walk has both of its words there, so its score is highest."),
    quiz("Two rules both score 1, and no rule scores more. Which reply does the bot give?",
         ["The first rule's reply", "The second rule's reply", "Both of the replies", "An empty reply"],
         "A rule only takes over with a higher score. An equal score is not higher, so the first one stays."),
    task(
        "Your turn: a trip to the dog park",
        "<p>This bot still stops at the first rule that matches.</p>"
        + steps("Add a rule: the key <code>dog park</code> with the reply <code>Zoomies!</code> Put it last.",
                "Change <code>get_reply()</code> so that it keeps the best score, with no <code>break</code>.")
        + "<p>Then <code>dog park</code> gets <code>Zoomies!</code>, <code>dog</code> gets <code>Woof!</code> and "
          "<code>park</code> gets <code>I love the park.</code></p>",
        PARK_STARTER, PARK_SOLUTION,
        "Look at the step called Keep the best so far. You need best = 0 before the loop, and points inside it.",
        [test("Both words", ["To the dog park!"], has("Zoomies", "dog park gets Zoomies!", "Add the dog park rule, and let the highest score win.")),
         test("Just a dog", ["dog"], has("Woof", "dog gets Woof!", "In a tie, the first rule should win. Use > and not >=.")),
         test("Just a park", ["park"], has("I love the park", "park gets I love the park.", "Check every rule and keep the best one."))],
        files=KIT),
    bonus(
        "a better shrug",
        "<p>When no rule matches, make Biscuit say two lines: <code>Hmm. No rule.</code> and then <code>Try play or cat.</code></p>",
        SORRY_STARTER, SORRY_SOLUTION,
        "Look for the if that checks for an empty reply. You can print inside it too.",
        [test("A puzzling message", ["socks", "bye"],
              has("Hmm No rule", "The first line appears", "Print Hmm. No rule. when reply is empty."),
              has("Try play or cat", "The second line appears", "Then give the reply Try play or cat.")),
         test("A message with a rule", ["cat", "bye"],
              lacks("No rule", "No shrug for a known word", "Only say the new lines when no rule matched."))],
        files=KIT),
    learn(
        "What you know now",
        "<p>Biscuit now weighs up every rule before it speaks. Very grown up, for a biscuit.</p>"
        + bullets("<code>score()</code> counts the words of a key that are in the message.",
                  "<code>get_reply()</code> keeps the best rule so far.",
                  "An empty reply, <code>\"\"</code>, means that no rule matched.",
                  "<code>from bot_kit import ...</code> borrows a function from the kit."),
        remember=["Count the matching keywords for every rule. The highest score wins. If two scores are equal, the first rule wins."]))


# ---------- Lesson 2 ----------
MAIN = kit("main_words")

APPEND_BUG = ['same = {"puppy": "dog"}',
              '',
              'def main_words(words, same):',
              '    result = []',
              '    for word in words:',
              '        if word in same:',
              '            word = same[word]',
              '            result.append(word)',
              '    return result',
              '',
              'words = input("You: ").split()',
              'print(main_words(words, same))']
APPEND_FIX = swap(APPEND_BUG, '            result.append(word)', '        result.append(word)')

NAP_STARTER = (uses("clean", "get_reply", "main_words")
               + ["", 'bot = "Biscuit:"', "rules = {", '    "food": "Crumbs for me!",', '    "sleep": "Zzz. Beep.",', "}",
                  "same = {", "    # 1. Add four synonyms", "}", "", 'words = clean(input("You: "))', "# 2. Swap in the main words",
                  "print(bot, get_reply(words, rules))"])
NAP_SOLUTION = swap(swap(NAP_STARTER, "    # 1. Add four synonyms", '    "snack": "food",', '    "grub": "food",', '    "nap": "sleep",',
                         '    "snooze": "sleep",'), "# 2. Swap in the main words", "words = main_words(words, same)")

_SWAP = "    words = main_words(words, same)"
BYE_SOLUTION = after(swap(swap(BOT[2], _SWAP), '    "kitty": "cat",', '    "kitty": "cat",', '    "cya": "bye",', '    "goodbye": "bye",'),
                     '    words = clean(input("You: "))', _SWAP)

L2 = lesson(
    "different-words-same-meaning", "Different Words, Same Meaning",
    "Let your bot understand song, tune and music as the same thing, without writing a rule for each one.",
    example(
        "A song is not music?",
        "<p>Biscuit has a rule for <code>music</code>. Click <strong>Try it</strong> and ask for a song in your own words.</p>",
        uses("clean", "get_reply") + ['',
                                      'rules = {"play music": "La la laaa!"}',
                                      'words = clean(input("You: "))',
                                      'reply = get_reply(words, rules)',
                                      'if reply == "":',
                                      '    reply = "Tell me more."',
                                      'print("Biscuit:", reply)'],
        ["<code>song</code> is not the word <code>music</code>, so no rule matches.",
         "You could write one rule for <code>song</code>, one for <code>tune</code> and one for <code>music</code>.",
         "With ten rules, that is a lot of typing. There is a neater way."],
        typed=["Sing a song!"], files=KIT),
    example(
        "One main word",
        "<p>Pick one main word for each meaning. Then keep a dictionary that points the other words to it.</p><!--term-->",
        ['same = {',
         '    "song": "music",',
         '    "tune": "music",',
         '}',
         'word = "tune"',
         'if word in same:',
         '    word = same[word]',
         'print(word)'],
        ["The <strong>key</strong> is the word a user might type. The <strong>value</strong> is the main word.",
         "<code>if word in same:</code> checks the keys of the dictionary.",
         "<code>word = same[word]</code> swaps <code>tune</code> for <code>music</code>.",
         "A word that is not a key, such as <code>cat</code>, stays as it is."],
        terms=[term("Synonym", "A different word with the same, or nearly the same, meaning.", '"tune": "music"', '"tune"')],
        image=pic2("many-words-one-meaning.svg", "The words song, tune and music each have an arrow to one main word, music. The main word has an arrow "
                   "to one rule with the reply La la laaa!"),
        cheat=cheat(("word = same[word]", "Swaps a word for its main word."))),
    example(
        "Build a new list",
        "<p>A message has many words. You will build a new list of them, one word at a time, with <code>append()</code>.</p>",
        ['result = []',
         'print(result)',
         'result.append("play")',
         'result.append("music")',
         'print(result)'],
        ["<code>result = []</code> makes an empty list.",
         "<code>result.append(\"play\")</code> adds one item to the <strong>end</strong> of the list.",
         "The order stays the order in which you added the items."],
        cheat=cheat(("result = []", "Makes an empty list."),
                    ("result.append(word)", "Adds word to the end of the list."))),
    example(
        "Swap every word",
        "<p><code>main_words()</code> goes through the message and builds a new list with the main words in it.</p>",
        SAME + [''] + MAIN + ['',
                              'words = ["a", "kitty", "tune"]',
                              'print(main_words(words, same))',
                              'print(words)'],
        ["Each word is looked up in <code>same</code>. If it is there, it is swapped.",
         "Swapped or not, the word is added to <code>result</code>.",
         "<code>result.append(word)</code> lines up with <code>if</code>, so it runs for <strong>every</strong> word.",
         "The old list <code>words</code> does not change. You get a new one back."],
        cheat=cheat(("main_words(words, same)", "A new list with synonyms swapped."))),
    predict(
        uses("main_words") + ['same = {"hi": "hello"}',
                              'words = ["hi", "hi", "cat"]',
                              'print(main_words(words, same))'],
        ["['hello', 'hello', 'cat']", "['hello', 'hi', 'cat']", "['hello', 'hello']", "['hi', 'hi', 'cat']"],
        "Every hi is swapped, one at a time. cat is not a key, so it stays in the list as it is.",
        vfiles=KIT),
    example(
        "Biscuit learns synonyms",
        "<p>Here is the whole bot. The <code>same</code> dictionary covers music and cats.</p>",
        BOT[2],
        ["<code>get_reply</code> is now borrowed from the kit, so the program stays short.",
         "<code>words = main_words(words, same)</code> runs <strong>before</strong> <code>get_reply()</code>.",
         "<code>play a song</code> becomes <code>play a music</code>. Odd English, but a perfect match."],
        typed=["Play a song!", "Kitty?", "bye"],
        new=changed(BOT[1], BOT[2]),
        files=KIT,
        cheat=cheat(("words = main_words(words, same)", "Swaps synonyms before matching."))),
    task(
        "Spot the bug: the vanishing words",
        "<p>Type <code>my puppy naps</code>. The new list should hold all three words, with <code>puppy</code> swapped for "
        "<code>dog</code>. Most of the message has gone missing.</p><p>Fix <code>main_words()</code>.</p>",
        APPEND_BUG, APPEND_FIX,
        "Which words get added to result? Check how far the append line is pushed in.",
        [test("Three words", ["my puppy naps"],
              has("['my', 'dog', 'naps']", "All three words come back", "Every word must be added, not only the swapped ones.")),
         test("No synonyms", ["big red bus"],
              has("['big', 'red', 'bus']", "Other words stay too", "Move the append line so it runs for every word."))]),
    fill(
        "Sort the words into meanings. Give each word its main word.",
        ['same = {',
         '    "puppy": "[[dog]]",',
         '    "grub": "[[food]]",',
         '    "snooze": "[[sleep]]",',
         '    "hound": "[[dog]]",',
         '    "nap": "[[sleep]]",',
         '    "snack": "[[food]]",',
         '}'],
        ["cat"],
        "Words with the same meaning point to one main word. Then one rule for that word covers them all."),
    quiz("You have one rule for music. How do you make it work for melody too?",
         ["Add melody to same", "Add melody to words", "Delete the music rule", "Put melody in capitals"],
         "A pair such as \"melody\": \"music\" swaps the word before the rules are checked. The rule itself stays the same."),
    fill(
        "Fill the gaps to finish the function.",
        ['def main_words(words, same):',
         '    result = []',
         '    for word [[in]] words:',
         '        if word in same:',
         '            word = [[same]][word]',
         '        result.[[append]](word)',
         '    [[return]] result'],
        ["add", "print", "words"],
        "Go through the words, look up the main word, add each word to the new list and give the list back."),
    task(
        "Your turn: snacks and snoozes",
        "<p>Biscuit has rules for <code>food</code> and <code>sleep</code>. Users have other words for both.</p>"
        + steps("In <code>same</code>, point <code>snack</code> and <code>grub</code> to <code>food</code>.",
                "Point <code>nap</code> and <code>snooze</code> to <code>sleep</code>.",
                "Use <code>main_words()</code> before the reply is chosen."),
        NAP_STARTER, NAP_SOLUTION,
        "Each pair looks like \"snack\": \"food\", with a comma after it. Then store what main_words gives back in words.",
        [test("Grub time", ["GRUB!"], has("Crumbs for me", "grub gets Crumbs for me!", "Add grub to same, and call main_words.")),
         test("A snack", ["snack?"], has("Crumbs for me", "snack gets Crumbs for me!", "Point snack to food in same.")),
         test("A nap", ["nap"], has("Zzz", "nap gets Zzz. Beep.", "Point nap to sleep in same.")),
         test("A snooze", ["snooze"], has("Zzz", "snooze gets Zzz. Beep.", "Point snooze to sleep in same."))],
        files=KIT),
    bonus(
        "more ways to say goodbye",
        "<p>Make <code>cya</code> and <code>goodbye</code> end the chat, just like <code>bye</code>.</p>"
        "<p>Add them to <code>same</code>. Then think about <strong>when</strong> the words are swapped.</p>",
        BOT[2], BYE_SOLUTION,
        "The check for bye happens before the words are swapped. Move the main_words line higher up in the loop.",
        [test("See you", ["cya", "bye"], lacks("Tell me more", "cya ends the chat", "Point cya to bye, and swap the words before the bye check.")),
         test("The long way", ["goodbye", "bye"], lacks("Tell me more", "goodbye ends the chat", "Point goodbye to bye in same."),
              has("Bye", "Biscuit says Bye!", "Keep the Bye! reply."))],
        files=KIT),
    learn(
        "What you know now",
        "<p>One rule now covers a whole bunch of words. Biscuit calls that a bargain.</p>"
        + bullets("A dictionary called <code>same</code> points each synonym to a main word.",
                  "<code>append()</code> adds an item to the end of a list.",
                  "<code>main_words()</code> swaps the words before the rules are checked."),
        remember=["Change each synonym to one main word first. Then one rule can cover many words."]))


# ---------- Lesson 3 ----------
ALIKE = kit("alike")
FIX = kit("fix_words")

STRICT_BUG = (uses("alike") + ["", 'known = ["joke", "music"]', "",
                               "def fix_words(words, known):", "    result = []", "    for word in words:", "        for good in known:",
                               "            near = alike(word, good)", "            if near > 0.8:", "                word = good",
                               "                break", "        result.append(word)", "    return result", "",
                               'words = input("You: ").split()', "print(fix_words(words, known))"])
STRICT_FIX = swap(STRICT_BUG, "            if near > 0.8:", "            if near >= 0.8:")

FIXER_STARTER = (uses("alike") + ["", "def fix_words(words, known):", "    # Write your code here", "    return words", "",
                                  'known = ["music", "homework"]', 'words = input("You: ").split()', "print(fix_words(words, known))"])
FIXER_SOLUTION = uses("alike") + [""] + FIX + ["", 'known = ["music", "homework"]', 'words = input("You: ").split()', "print(fix_words(words, known))"]

_FIXLINE = "    words = fix_words(words, known)"
NOTE_SOLUTION = swap(BOT[3], _FIXLINE, "    fixed = fix_words(words, known)", "    if fixed != words:",
                     '        print(bot, "Typo spotted!")', "    words = fixed")

L3 = lesson(
    "small-spelling-mistakes", "Small Spelling Mistakes",
    "Measure how alike two words are, so your bot can still understand a message with a small typing slip.",
    example(
        "One wrong letter",
        "<p>Biscuit knows <code>play music</code>. Click <strong>Try it</strong> and ask for it with a spelling slip.</p>",
        uses("clean", "get_reply") + ['',
                                      'rules = {',
                                      '    "play": "Play what?",',
                                      '    "play music": "La la laaa!",',
                                      '}',
                                      'words = clean(input("You: "))',
                                      'reply = get_reply(words, rules)',
                                      'print("Biscuit:", reply)'],
        ["<code>musik</code> is not equal to <code>music</code>, so <code>play music</code> only scores 1.",
         "The two rules tie, and the first one wins. Biscuit asks <code>Play what?</code>",
         "A person would guess what you meant. Your bot needs a way to measure how close two words are."],
        typed=["play musik"], files=KIT),
    example(
        "Which letters are shared?",
        "<p>Start by counting the letters that two words share. Each letter may only be used once, so cross it off after use.</p>",
        ['left = list("piza")',
         'print(left)',
         'shared = 0',
         'for letter in "pizza":',
         '    if letter in left:',
         '        left.remove(letter)',
         '        shared = shared + 1',
         'print(shared)'],
        ["<code>list(\"piza\")</code> turns a word into a list of its letters.",
         "<code>left.remove(letter)</code> takes <strong>one</strong> copy of that letter out of the list.",
         "<code>pizza</code> has two z letters, but <code>piza</code> has only one. The second z finds nothing.",
         "The shared letters are p, i, z and a, so <code>shared</code> is 4."],
        cheat=cheat(('list("piza")', "A list of the letters in a word."),
                    ("left.remove(letter)", "Takes one matching item out of a list."))),
    example(
        "Turn it into a score",
        "<p>Sharing 4 letters is great for short words and poor for long ones. So divide by the length of the longer word.</p><!--term-->",
        ALIKE + ['',
                 'print(alike("pizza", "piza"))',
                 'print(alike("game", "same"))',
                 'print(alike("joke", "joke"))'],
        ["<code>max(len(a), len(b))</code> picks the bigger of the two lengths.",
         "4 shared letters divided by 5 letters is <code>0.8</code>.",
         "<code>a[0]</code> is the first letter. If the first letters differ, the answer is 0 at once, so <code>game</code> and <code>same</code> score 0.",
         "Two words that are exactly the same score <code>1.0</code>."],
        terms=[term("Similarity score", "A number from 0 to 1 that shows how alike two words are.", "shared / longest", "shared / longest")],
        image=pic2("letters-in-common.svg", "The words pizza and piza, one above the other. Lines join the four letters they share. Below: 4 shared "
                   "letters divided by 5 letters is 0.8."),
        cheat=cheat(("a[0]", "The first letter of the text a."),
                    ("max(len(a), len(b))", "The length of the longer word."))),
    example(
        "Where to draw the line",
        "<p>A score alone does not say yes or no. You choose the lowest score that will pass. Biscuit uses 0.8.</p><!--term-->",
        uses("alike") + ['',
                         'print(alike("pizza", "piza"))',
                         'print(alike("weather", "wether"))',
                         'print(alike("cat", "car"))',
                         'print(alike("pizza", "pasta"))',
                         'print(round(alike("cat", "car"), 2))'],
        ["<code>piza</code> scores 0.8 against <code>pizza</code>, and <code>wether</code> scores about 0.86 against <code>weather</code>. Both pass.",
         "<code>car</code> scores about 0.67 against <code>cat</code>, and <code>pasta</code> scores 0.4 against <code>pizza</code>. Both fail.",
         "<code>round(number, 2)</code> rounds a long number to 2 decimal places, so it is easier to read."],
        files=KIT,
        terms=[term("Threshold", "The lowest score that counts as a match.", "near >= 0.8", "0.8")],
        image=pic2("threshold-line.svg", "A number line from 0 to 1 with a mark at 0.8. Below 0.8 is no match, with pasta at 0.4 and car at 0.67. From "
                   "0.8 up is a match, with piza at 0.8 and wether at 0.86."),
        cheat=cheat(("round(number, 2)", "Rounds to 2 decimal places."))),
    example(
        "When it gets it wrong",
        "<p>This method only counts letters, so it can be fooled. Run this and see.</p><!--term-->",
        uses("alike") + ['',
                         'print(alike("space", "spice"))',
                         'print(alike("god", "gdo"))',
                         'print(alike("horse", "shore"))'],
        ["<code>space</code> and <code>spice</code> are different words, yet they score 0.8. Your bot would mix them up.",
         "The order of the letters is ignored (apart from the first one), so the muddle <code>gdo</code> scores a full 1.0.",
         "<code>horse</code> and <code>shore</code> use the same letters, but start differently, so they score 0.",
         "No simple method is perfect. Test yours with real words."],
        files=KIT,
        terms=[term("False match", "When the bot matches a word that the user did not mean.", 'alike("space", "spice")', '"spice"')]),
    example(
        "Fix the words",
        "<p>Give the bot a list of words it knows. <code>fix_words()</code> swaps a close word for the known one.</p>",
        uses("alike") + ['',
                         'known = ["music", "homework"]',
                         ''] + FIX + ['',
                                      'words = ["my", "homwork", "musik"]',
                                      'print(fix_words(words, known))'],
        ["Each word of the message is compared with each known word.",
         "At 0.8 or more, the word is swapped, and <code>break</code> stops the search.",
         "Words that are not close to anything, such as <code>my</code>, stay as they are.",
         "Put your synonyms in <code>known</code> too. Then a slip in a synonym can be fixed."],
        files=KIT,
        cheat=cheat(("if near >= 0.8:", "Is the score at or above the threshold?"),
                    ("fix_words(words, known)", "A new list with slips fixed."))),
    predict(
        uses("fix_words") + ['known = ["joke"]',
                             'words = ["jokes", "jock"]',
                             'print(fix_words(words, known))'],
        ["['joke', 'jock']", "['joke', 'joke']", "['jokes', 'jock']", "['jokes', 'joke']"],
        "jokes scores 0.8 against joke, so it is swapped. jock only scores 0.75, which is below the threshold.",
        vfiles=KIT),
    example(
        "Biscuit forgives typos",
        "<p>Here is the whole bot. Type as badly as you like. Well, almost.</p>",
        BOT[3],
        ["<code>known</code> holds keywords and synonyms.",
         "The order matters: clean, then fix the spelling, then swap synonyms, then match.",
         "<code>kiten</code> is fixed to <code>kitten</code>, which then becomes <code>cat</code>."],
        typed=["Play musik!", "A kiten!", "bye"],
        new=changed(BOT[2], BOT[3]),
        files=KIT,
        cheat=cheat(("words = fix_words(words, known)", "Fixes slips before synonyms."))),
    task(
        "Spot the bug: so close",
        "<p>Type <code>jokes</code>. It scores exactly 0.8 against <code>joke</code>, so it should be fixed. It is not.</p>"
        "<p>Fix the program so that a score of 0.8 counts as a match.</p>",
        STRICT_BUG, STRICT_FIX,
        "Is 0.8 bigger than 0.8? Look at the sign in the if line.",
        [test("A plural", ["jokes"], has("['joke']", "jokes is fixed to joke", "A score equal to the threshold must pass.")),
         test("A wrong letter", ["musik"], has("['music']", "musik is fixed to music", "A score equal to the threshold must pass.")),
         test("A different word", ["jock"], has("['jock']", "jock stays as it is", "Keep the threshold at 0.8."))],
        files=KIT),
    fill(
        "Match or no match? The threshold is 0.8.",
        ['# joke      jokes     [[match]]',
         '# cat       car       [[no]]',
         '# homework  homwork   [[match]]',
         '# hello     help      [[no]]',
         '# game      same      [[no]]',
         '# space     spice     [[match]]'],
        [],
        "The scores are 0.8, 0.67, 0.88, 0.6, 0 and 0.8. game and same start with different letters. space and spice is a false match."),
    quiz("You raise the threshold from 0.8 to 0.9. What happens?",
         ["Fewer typos get fixed", "More typos get fixed", "Every word gets fixed", "Short words score higher"],
         "A higher threshold is harder to reach. There are fewer false matches, but more honest slips are missed."),
    fill(
        "Fill the gaps to score two words and check the threshold.",
        ['longest = [[max]](len(a), len(b))',
         'near = shared [[/]] longest',
         'if near [[>=]] 0.8:',
         '    word = good'],
        ["min", "*", "<="],
        "Divide the shared letters by the longer length. A score of 0.8 or more is a match."),
    task(
        "Your turn: build the spelling fixer",
        "<p>Write the inside of <code>fix_words()</code>. <code>alike()</code> is already borrowed from the kit.</p>"
        + steps("Make an empty list called <code>result</code>.",
                "For each word, compare it with each word in <code>known</code>.",
                "If the score is 0.8 or more, swap in the known word and stop looking.",
                "Add the word to <code>result</code>, then return <code>result</code>."),
        FIXER_STARTER, FIXER_SOLUTION,
        "You need a loop inside a loop. The append line belongs to the outer loop, after the inner one has finished.",
        [test("A slip", ["my homwork"], has("['my', 'homework']", "homwork is fixed, and my is kept", "Swap close words, and add every word to result.")),
         test("Nothing close", ["big car"], has("['big', 'car']", "Other words are left alone", "Add each word to result, even if nothing matches.")),
         test("Two at once", ["musik homwork"], call("fix_words", [["musik", "mug"], ["cat", "music"]], ["music", "mug"],
                                                     "fix_words returns the fixed list", "Return the new list, with each word once."))],
        files=KIT),
    bonus(
        "own up to a fix",
        "<p>Make Biscuit say <code>Typo spotted!</code> when it has fixed a word, and then reply as usual. "
        "Two lists can be compared with <code>!=</code>, which means <em>not equal</em>.</p>",
        BOT[3], NOTE_SOLUTION,
        "Store what fix_words gives back in a new variable, called fixed. Compare it with words before you replace words.",
        [test("With a slip", ["musik", "bye"], has("Typo spotted", "musik is noticed", "Say Typo spotted! when the fixed list is different."),
              has("La la laaa", "The reply still follows", "After the note, carry on with the fixed words.")),
         test("No slip", ["music", "bye"], lacks("Typo spotted", "Good spelling gets no note", "Only say it when something changed."))],
        files=KIT),
    learn(
        "What you know now",
        "<p>Biscuit can now read your typing, even when your thumbs are in a hurry.</p>"
        + bullets("<code>alike()</code> gives two words a similarity score.",
                  "<code>fix_words()</code> swaps close words for known ones.",
                  "The method ignores letter order, apart from the first letter."),
        remember=["A low threshold finds more spelling mistakes, but it makes more false matches."]))


# ---------- Lesson 4 ----------
HELPER_STARTER = ['# 1. Borrow four functions',
                  '',
                  'bot = "Biscuit:"',
                  'rules = {',
                  '    # 2. Write your rules',
                  '}',
                  '# 3. Make the same dictionary',
                  '# 4. Make the known list',
                  '',
                  'while True:',
                  '    msg = input("You: ")',
                  '    if msg == "bye":',
                  '        print(bot, "Bye!")',
                  '        break',
                  '    # 5. Clean, fix and swap words',
                  '    # 6. Get a reply and print it']

HELPER = (uses("clean", "get_reply", "main_words", "fix_words")
          + ["", 'bot = "Biscuit:"', "rules = {",
             '    "maths": "Try an example first.",',
             '    "science": "Draw a diagram.",',
             '    "history": "Make a timeline.",',
             '    "science fair": "Start early.",',
             '    "answer": "Nope. Your turn!",',
             "}",
             "same = {", '    "sums": "maths",', '    "experiment": "science",', "}",
             'known = ["maths", "science",', '         "history", "fair", "sums",', '         "experiment", "answer"]',
             "", "while True:", '    words = clean(input("You: "))', '    if "bye" in words:', '        print(bot, "Bye!")', "        break",
             "    words = fix_words(words, known)", "    words = main_words(words, same)", "    reply = get_reply(words, rules)",
             '    if reply == "":', '        reply = "Which subject?"', "    print(bot, reply)"])

L4 = lesson(
    "section-1-quiz-and-project", "Section 1 Quiz and Project",
    "Check what you know about scores, synonyms and spelling, then build a bot that helps with homework without doing it.",
    example(
        "Section 1 review",
        "<p>This little program uses the big ideas of Section 1. Click <strong>Try it</strong>, then type <code>walk the hound</code> or your own words.</p>",
        uses("clean", "get_reply", "main_words", "fix_words")
        + ['',
           'rules = {"dog walk": "Get the lead!"}',
           'same = {"hound": "dog"}',
           'known = ["walk", "hound"]',
           'words = clean(input("You: "))',
           'words = fix_words(words, known)',
           'words = main_words(words, same)',
           'print(get_reply(words, rules))'],
        ["<code>clean()</code> tidies the message and cuts it into words.",
         "<code>fix_words()</code> turns <code>houndd</code> back into <code>hound</code>.",
         "<code>main_words()</code> swaps <code>hound</code> for <code>dog</code>.",
         "<code>get_reply()</code> picks the rule with the highest score."],
        typed=["Walk the houndd!"], files=KIT),
    predict(
        uses("score") + ['words = "we like ice and rice".split()',
                         'print(score("ice cream", words))'],
        ["1", "2", "0", "3"],
        "ice is a word in the list and cream is not, so the score is 1. The word rice does not count as ice.",
        vfiles=KIT),
    quiz("No rule shares a word with the message. What does get_reply() give back?",
         ["An empty text", "The first reply", "The last reply", "An error message"],
         "reply starts as \"\" and only changes when a rule scores more than 0."),
    predict(
        uses("main_words") + ['same = {"film": "movie"}',
                              'words = ["film", "night"]',
                              'main_words(words, same)',
                              'print(words)'],
        ["['film', 'night']", "['movie', 'night']", "['movie']", "An error message"],
        "main_words() gives back a new list. Nothing stores it here, so words is still the old list.",
        vfiles=KIT),
    fill(
        "Fill the gaps to fix the spelling first and then swap synonyms.",
        ['words = [[clean]](input("You: "))',
         'words = [[fix_words]](words, known)',
         'words = [[main_words]](words, same)',
         'reply = [[get_reply]](words, rules)'],
        ["score", "alike"],
        "Clean the message, fix the slips, swap the synonyms, then look for the best rule."),
    quiz("How is the score from alike(\"kind\", \"king\") worked out?",
         ["3 shared letters out of 4", "4 shared letters out of 4", "3 shared letters out of 8", "1 shared letter out of 4"],
         "k, i and n are shared. The longer word has 4 letters, so the score is 0.75."),
    quiz("True or False: a false match means the bot matched a word the user did not mean.",
         ["True", "False"],
         "For example, space and spice score 0.8, so a bot can mix them up."),
    learn(
        "Before you build",
        "<p>Your next job is a <strong>Homework Helper Bot</strong>. It gives study tips. It never does the homework, however nicely you ask.</p>"
        + bullets("Do you borrow <code>clean</code>, <code>get_reply</code>, <code>main_words</code> and <code>fix_words</code>?",
                  "Does each rule hold one reply, as a text?",
                  "Is there a rule with a two-word key?",
                  "Does <code>same</code> point other words to your keywords?",
                  "Are the synonyms in <code>known</code> as well as the keywords?",
                  "Is the order clean, fix, swap, then match?",
                  "What does the bot say when no rule matches?")),
    task(
        "Project: Homework Helper Bot",
        "<p>Biscuit has offered to help with homework. It cannot hold a pencil, so tips are all you get.</p>"
        "<p><strong>Write these rules.</strong> Each reply must hold the words in the second column.</p>"
        + table(["Key", "The reply must hold"],
                ["<code>maths</code>", "<code>example</code>"],
                ["<code>science</code>", "<code>diagram</code>"],
                ["<code>history</code>", "<code>timeline</code>"],
                ["<code>science fair</code>", "<code>start early</code>"],
                ["<code>answer</code>", "<code>your turn</code>"])
        + "<p><strong>Your bot must also:</strong></p>"
        + bullets("treat <code>sums</code> as <code>maths</code> and <code>experiment</code> as <code>science</code>",
                  "understand the slips <code>sience</code>, <code>histry</code> and <code>expriment</code>",
                  "reply with the word <code>subject</code> when no rule matches",
                  "say <code>Bye</code> when someone types <code>bye</code>")
        + "<p>Check for <code>bye</code> after you have cleaned the message, so that <code>BYE!</code> works too.</p>",
        HELPER_STARTER, HELPER,
        "Work through the numbered comments in order. The review program at the start of this lesson shows steps 5 and 6.",
        [test("Three subjects", ["Maths!", "science?", "HISTORY", "bye"],
              has("example", "maths gets a tip with example", "The maths reply needs the word example. Clean the message first."),
              has("diagram", "science gets a tip with diagram", "The science reply needs the word diagram."),
              has("timeline", "history gets a tip with timeline", "The history reply needs the word timeline.")),
         test("The science fair", ["my science fair", "bye"],
              has("start early", "science fair beats science", "Add the two-word rule, and use get_reply so the highest score wins.")),
         test("Cheeky request", ["tell me the answer", "bye"],
              has("your turn", "No free answers", "The answer reply needs the words your turn.")),
         test("Other words for maths", ["sums", "bye"],
              has("example", "sums counts as maths", "Point sums to maths in same, and call main_words.")),
         test("Other words for science", ["experiment", "bye"],
              has("diagram", "experiment counts as science", "Point experiment to science in same.")),
         test("A science slip", ["sience", "bye"],
              has("diagram", "sience is understood", "Put science in known, and call fix_words.")),
         test("A history slip", ["histry", "bye"],
              has("timeline", "histry is understood", "Put history in known, and call fix_words.")),
         test("A slip in a synonym", ["expriment", "bye"],
              has("diagram", "expriment is understood", "Put experiment in known, and fix words before you swap synonyms.")),
         test("Nonsense, then goodbye", ["blorp", "BYE!"],
              has("subject", "blorp gets a reply with subject", "When reply is empty, say something with the word subject."),
              has("Bye", "BYE! ends the chat", "Clean the message before you check for bye."))],
        checks=[code_has(r"""["']\w+ \w+["']\s*(:|\]\s*=)""", "A rule with a two-word key", "Give one rule a key of two words, such as science fair."),
                code_has(r"get_reply\s*\(", "Uses get_reply", "Pick the reply with get_reply(words, rules)."),
                code_has(r"main_words\s*\(", "Uses main_words", "Swap synonyms with main_words(words, same)."),
                code_has(r"fix_words\s*\(", "Uses fix_words", "Fix slips with fix_words(words, known).")],
        files=KIT, project=True),
    learn(
        "What you know now",
        "<p>Your bot scores its rules, knows synonyms and forgives typos. It still will not do your homework.</p>"
        + bullets("The highest score picks the rule.",
                  "A <code>same</code> dictionary covers synonyms.",
                  "<code>fix_words()</code> mends small spelling slips."),
        remember=["Clean the message, fix the spelling, swap synonyms, then match.",
                  "Test your bot with messy messages, not only tidy ones."]))


L = [L1, L2, L3, L4]
