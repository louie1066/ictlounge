"""Chatbots Advanced, Section 1: An AI with Character (lessons 1 to 6). Change the words here and run make_chatbot3_course.py."""
from chatbot3_course_lib import *


def link(path, name):
    return f'<a href="../files/{path}" download>{name}</a>'


CHAT_LINK = link("chatbot-course-3/chat_ai.py", "chat_ai.py")
AIKIT_LINK = link("chatbot-course-3/ai_kit.py", "ai_kit.py")
BOTKIT_LINK = link("chatbot-course-2/bot_kit.py", "bot_kit.py")

IMPORTS = ['from ai_kit import message',
           'from chat_ai import ask_ai']


# ---------- Lesson 1 ----------
THREE_TIMES = IMPORTS + ['',
                         'for turn in range(3):',
                         '    m = message("user", "I like jam")',
                         '    print(ask_ai([m]))']

ONE_ASK = IMPORTS + ['',
                     'q = input("Ask: ")',
                     'm = message("user", q)',
                     'print(ask_ai([m]))']

SHARK = IMPORTS + ['',
                   'q = "Do sharks have bones?"',
                   'm = message("user", q)',
                   'reply = ask_ai([m])',
                   'print("Sharks" in reply)']

JOBS_STARTER = ['# Write "rule" or "AI" for each job',
                'jobs = {',
                '    "ticket price": "",',
                '    "pet names": "",',
                '    "exit door": "",',
                '    "silly poem": "",',
                '}',
                'for job in jobs:',
                '    print(job, "->", jobs[job])']
JOBS = swap(swap(swap(swap(JOBS_STARTER,
                           '    "ticket price": "",', '    "ticket price": "rule",'),
                      '    "pet names": "",', '    "pet names": "AI",'),
                 '    "exit door": "",', '    "exit door": "rule",'),
            '    "silly poem": "",', '    "silly poem": "AI",')

BOTH_TOP = ['from bot_kit import clean, get_reply'] + IMPORTS + ['',
                                                                'rules = {',
                                                                '    "ticket": "A ticket is 5 coins.",',
                                                                '}',
                                                                'questions = [',
                                                                '    "How much is a ticket?",',
                                                                '    "Do sharks have bones?",',
                                                                ']',
                                                                'for q in questions:',
                                                                '    reply = get_reply(clean(q), rules)']
BOTH_STARTER = BOTH_TOP + ['    # No rule? Ask the pretend AI',
                           '    print(reply)']
BOTH = BOTH_TOP + ['    if reply == "":',
                   '        m = message("user", q)',
                   '        reply = ask_ai([m])',
                   '    print(reply)']

LOOP_STARTER = IMPORTS + ['',
                          '# Keep asking until the user says bye',
                          'q = input("You: ")',
                          'm = message("user", q)',
                          'print(ask_ai([m]))']
LOOP = IMPORTS + ['',
                  'while True:',
                  '    q = input("You: ")',
                  '    if q.lower() == "bye":',
                  '        break',
                  '    m = message("user", q)',
                  '    print(ask_ai([m]))']

L1 = lesson(
    "rules-or-ai", "Rules or AI?",
    "Ask a rule bot and a pretend AI the same questions, then decide which one should do each job.",
    example(
        "Two bots, five questions",
        "<p>Biscuit is getting an AI brain. First, be clear about one thing: the file <code>chat_ai.py</code> is a <strong>pretend AI</strong>. "
        "It is <strong>not a real AI</strong>. It is a short program that acts a bit like one.</p>"
        "<p>This course uses it because it is free, it is private (it sends nothing to the internet), it works the same way for everyone "
        "and it needs no account.</p>"
        "<p>Click <strong>Try it</strong>. A rule bot and the pretend AI get the same five questions.</p>",
        BOT[1],
        ["<code>get_reply()</code> is your rule finder from Chatbots Intermediate. It gives back <code>\"\"</code> when no rule matches.",
         "<code>ask_ai()</code> sends a message to the pretend AI and gets a reply.",
         "<code>message()</code> wraps your question so that the AI can read it. Lesson 2 explains it.",
         f"To run this on your own computer, download {CHAT_LINK}, {AIKIT_LINK} and {BOTKIT_LINK} into the folder of your program."],
        files=ALL, random=True,
        cheat=cheat(("from chat_ai import ask_ai", "Borrows the pretend AI."),
                    ("ask_ai([m])", "Asks the pretend AI for a reply."))),
    learn(
        "What happened?",
        "<p>Here are the results side by side. The start of each AI reply changes from run to run.</p>"
        + table(["Question", "Rule bot", "Pretend AI"],
                ["How much is a ticket?", "A ticket is 5 coins.", "Chats, but gives no price"],
                ["Where is the toilet?", "Turn left at the shark.", "Chats, but gives no directions"],
                ["Do sharks have bones?", "(no rule)", "Sharks have no bones."],
                ["Tell me about the moon", "(no rule)", "The Moon has almost no air."],
                ["I like jam", "(no rule)", "Chats"])
        + "<p>The rule bot knows only what you wrote, and says it exactly. The pretend AI always has something to say, "
          "even when it has no idea. Some people are like that too.</p>"),
    learn(
        "Rules and AI",
        "<p>A <strong>rule</strong> is written by you. You know every reply it can give.</p>"
        "<p>A real AI is different. It has learned from a huge amount of text, and it builds a new reply each time. "
        "It can answer questions you never planned for. It can also be wrong.</p>"
        "<p>The pretend AI copies this in a simple way. Some of its facts are wrong. You will hunt for them in Lesson 8.</p>",
        image=pic3("rules-or-ai.svg", "One question, How much is a ticket?, goes two ways. On the left, a rule book answers: A ticket is 5 coins, "
                   "with a tick and the label exact. On the right, a robot head labelled pretend AI answers: That sounds fun, with a question mark.")),
    example(
        "Same words, new reply",
        "<p>Run this a few times. It sends the same message three times.</p>",
        THREE_TIMES,
        ["The pretend AI picks some of its words by chance.",
         "A real AI can also give different replies to the same question.",
         "A rule gives the same reply every time. It is very loyal, and a bit boring."],
        files=ALL, random=True),
    fill(
        "Who said it? Fill in rules or AI for each reply from the first program.",
        ['# Turn left at the shark.  [[rules]]',
         '# Sure! Tell me more.      [[AI]]',
         '# A ticket is 5 coins.     [[rules]]',
         '# Let me see. That sounds fun. [[AI]]'],
        ["nobody", "Python"],
        "The exact replies come from the rules you can read in the program. The chatty ones, with a random start, come from the pretend AI."),
    example(
        "Ask your own question",
        "<p>Type any question. Try the moon, an octopus or your lunch.</p>",
        ONE_ASK,
        ["Your words go into <code>message()</code>, and the message goes into <code>ask_ai()</code>.",
         "The square brackets in <code>[m]</code> make a list with one message. Lesson 2 shows why.",
         "For a topic it does not know, the pretend AI just chats."],
        typed=["How many hearts has an octopus?"], files=ALL, random=True,
        cheat=cheat(('m = message("user", q)', "Wraps your question."))),
    predict(
        SHARK,
        ["True", "False"],
        "The start of the reply changes, but the shark fact stays the same. So the word Sharks is always in the reply.",
        vfiles=ALL),
    quiz("Which job is best done by a rule?",
         ["Giving the exact price of a ticket", "Chatting about someone's weekend", "Suggesting names for a pet fish", "Making up a poem about soup"],
         "A price must be exact every time. For the other three jobs, many different answers would be fine."),
    task(
        "Your turn: rule or AI?",
        "<p>A museum bot has four jobs. Change each empty text to <code>rule</code> or <code>AI</code>.</p>"
        + bullets("<strong>ticket price:</strong> say what a ticket costs",
                  "<strong>pet names:</strong> suggest names for a new goldfish",
                  "<strong>exit door:</strong> say where the way out is",
                  "<strong>silly poem:</strong> make up a poem about a sock")
        + "<p>Submit looks for each job, then <code>-&gt;</code>, then the best word.</p>",
        JOBS_STARTER, JOBS,
        "Ask yourself: must the answer be exactly right, or would many answers be fine?",
        [test("Four jobs", [],
              has("ticket price -> rule", "The ticket price has the right helper", "A price must be exact."),
              has("pet names -> AI", "Pet names have the right helper", "There are many good names for a fish."),
              has("exit door -> rule", "The exit door has the right helper", "There is one right way out."),
              has("silly poem -> AI", "The poem has the right helper", "Many different poems would be fine."))]),
    task(
        "Your turn: rules first",
        "<p>Use both helpers. The rule should answer the ticket question. When there is no rule, ask the pretend AI.</p>"
        "<p>Submit looks for <code>5 coins</code>, the shark fact <code>no bones</code> and a call to <code>ask_ai()</code>.</p>",
        BOTH_STARTER, BOTH,
        "An empty reply means no rule matched. Inside an if, make a message from q and give [m] to ask_ai().",
        [test("Two questions", [],
              has("5 coins", "The rule answers the ticket question", "Keep the reply from get_reply() when there is one."),
              has("no bones", "The pretend AI answers the shark question", "When reply is \"\", set reply to the answer of ask_ai()."))],
        [code_has(r"ask_ai\(", "Asks the pretend AI", "Call ask_ai() with a list that holds your message.")],
        files=ALL),
    bonus(
        "keep asking",
        "<p>Make the program answer question after question, until the user types <code>bye</code>.</p>"
        "<p>Submit types two questions and then <code>bye</code>, and looks for both facts.</p>",
        LOOP_STARTER, LOOP,
        "Put the lines in a while True loop, and use break when q.lower() is bye.",
        [test("Two questions", ["Do sharks have bones?", "Tell me about the moon", "bye"],
              has("no bones", "The first question is answered", "Ask and print inside the loop."),
              has("no air", "The second question is answered", "The loop must go round again."))],
        files=ALL),
    quiz("What is chat_ai.py?",
         ["A short program that acts a bit like AI", "A real AI that runs on a far-off computer",
          "A website where you must make an account", "A list of facts that are all checked"],
         "It is a pretend AI. It runs where your program runs, sends nothing away, and some of its facts are wrong."),
    learn(
        "What you know now",
        "<p>You have met both of Biscuit's helpers: the careful one and the chatty one.</p>"
        + bullets("A rule gives the reply you wrote, every time.",
                  "An AI can answer almost anything, but its replies change and can be wrong.",
                  "<code>chat_ai.py</code> is a pretend AI that you call with <code>ask_ai()</code>."),
        remember=["Use rules when the answer must be exact. Use AI when many answers would be fine."]))


# ---------- Lesson 2 ----------
ONE_DICT = ['m = {"role": "user", "text": "Hi!"}',
            'print(m["role"])',
            'print(m["text"])']

MAKE = ai_kit("message") + ['',
                            'print(message("user", "Hi!"))']

SEND = IMPORTS + ['',
                  'q = "Tell me about the moon"',
                  'messages = [message("user", q)]',
                  'reply = ask_ai(messages)',
                  'print(reply)']

ROLES = ['from ai_kit import message',
         '',
         'messages = [',
         '    message("system", "Be kind."),',
         '    message("user", "Hi!"),',
         '    message("assistant", "Hello."),',
         ']',
         'for m in messages:',
         '    print(m["role"], "-", m["text"])']

NEWEST = ['from ai_kit import message',
          '',
          'messages = [',
          '    message("user", "Hi"),',
          '    message("assistant", "Hello."),',
          '    message("user", "Nice hat"),',
          ']',
          'print(messages[-1]["text"])']

LAST_WRONG = IMPORTS + ['',
                        'messages = [',
                        '    message("user", "Hi!"),',
                        '    message("assistant", "Hello."),',
                        ']',
                        'print(ask_ai(messages))']

ROLE_BUG = IMPORTS + ['',
                      'messages = [',
                      '    message("user", "Hi!"),',
                      '    message("assistant", "Hello."),',
                      '    message("assistant",',
                      '            "Do sharks have bones?"),',
                      ']',
                      'print(ask_ai(messages))']
ROLE_FIX = swap(ROLE_BUG, '    message("assistant",', '    message("user",')

ASK_STARTER = IMPORTS + ['',
                         'q = input("You: ")',
                         '# 1. Make a list: q as a message',
                         '# 2. Get the reply with ask_ai()',
                         '# 3. Print "Biscuit:" and the reply']
ASK = IMPORTS + ['',
                 'q = input("You: ")',
                 'messages = [message("user", q)]',
                 'reply = ask_ai(messages)',
                 'print("Biscuit:", reply)']

_PEEK_TOP = IMPORTS + ['',
                       'q = input("You: ")',
                       'messages = [',
                       '    message("system", "Be kind."),',
                       '    message("user", q),',
                       ']']
PEEK_STARTER = _PEEK_TOP + ['# Show each role and text here',
                            'print(ask_ai(messages))']
PEEK = _PEEK_TOP + ['for m in messages:',
                    '    print(m["role"], "-", m["text"])',
                    'print(ask_ai(messages))']

L2 = lesson(
    "your-first-ai-reply", "Your First AI Reply",
    "Build messages with a role and some text, put them in a list and send the list to the pretend AI.",
    example(
        "Chat with the pretend AI",
        "<p>Click <strong>Try it</strong> and chat. Type <code>bye</code> to stop. Then you will look inside.</p>",
        BOT[2],
        ["Each thing you type becomes one <strong>message</strong>.",
         "<code>ask_ai()</code> gets the message in a list and gives back a reply.",
         "This program imports only <code>chat_ai.py</code>. It has its own copy of <code>message()</code>."],
        typed=["Do sharks have bones?", "I like jam", "bye"], files=AI, random=True),
    example(
        "A message has two parts",
        "<p>A message is a small dictionary. One part says <strong>who</strong> it is from. The other part holds the words.</p><!--term-->",
        ONE_DICT,
        ["The key <code>role</code> holds who is speaking. <code>user</code> means the person typing.",
         "The key <code>text</code> holds what was said.",
         "Many real AI services call the text part <code>content</code>. The idea is the same."],
        terms=[term("Message role", "A label that says who a message is from: system, user or assistant.", '"role": "user"', "role")],
        cheat=cheat(('{"role": "user", "text": "Hi!"}', "One message."),
                    ('m["text"]', "The words of a message."))),
    example(
        "A function that makes messages",
        "<p>Typing all those brackets and quotes gets old fast. A tiny function can do it for you.</p>",
        MAKE,
        ["<code>message()</code> takes a role and a text, and returns the dictionary.",
         "It is the first function in your AI kit, the file <code>ai_kit.py</code>.",
         "From now on you can write <code>from ai_kit import message</code>."],
        cheat=cheat(("def message(role, text):", "Builds one message."))),
    example(
        "The AI takes a list",
        "<p><code>ask_ai()</code> does not take a plain text. It takes a <strong>list</strong> of messages, even when there is only one.</p><!--term-->",
        SEND,
        ["The square brackets make a list.",
         "<code>ask_ai(messages)</code> reads the list and returns the reply as a text.",
         "Real AI services also take a list of messages, though the details differ."],
        files=ALL, random=True,
        terms=[term("Message list", "All the messages in a chat, in order, that the program sends to the AI.",
                    'messages = [message("user", q)]', "messages")],
        cheat=cheat(('messages = [message("user", q)]', "A list with one message."),
                    ("reply = ask_ai(messages)", "Gets the reply to the list."))),
    example(
        "Three roles",
        "<p>There are three roles. <code>system</code> is for instructions to the AI (more in Lesson 3). <code>user</code> is you. "
        "The third one is for the AI itself.</p><!--term-->",
        ROLES,
        ["The messages stay in the order you put them in.",
         "The loop takes one message at a time and shows its two parts.",
         "You can write an <code>assistant</code> message yourself. The pretend AI will treat it as something it said."],
        files=ALL,
        terms=[term("Assistant", "The role for the AI's own replies.", 'message("assistant", "Hello.")', "assistant")],
        image=pic3("message-list.svg", "A list of three messages, one under the other and numbered 1, 2 and 3. Message 1 has the label system and "
                   "the text Be kind. Message 2 has the label user and the text Hi! Message 3 has the label assistant and the text Hello."),
        cheat=cheat(('message("system", "Be kind.")', "An instruction for the AI."),
                    ('message("assistant", "Hello.")', "A reply from the AI."))),
    fill(
        "Label the roles. A museum bot has this chat. Who is each message from?",
        ['# You help at a museum.  [[system]]',
         '# Where is the cafe?     [[user]]',
         '# It is next to the map. [[assistant]]'],
        ["text", "list"],
        "The instruction is a system message, the question comes from the user and the reply has the role assistant."),
    predict(
        NEWEST,
        ["Nice hat", "Hi", "Hello.", "user"],
        "messages[-1] is the last message in the list, and [\"text\"] gives its words.",
        vfiles=ALL),
    example(
        "The last message matters",
        "<p>The AI replies to the newest message. The pretend AI wants that message to come from the user.</p>",
        LAST_WRONG,
        ["The last message here has the role <code>assistant</code>.",
         "So there is no question to answer, and you get <code>I need a user message.</code>",
         "Real AI services have their own rules about this. Ending with the user's message is the usual way."],
        files=ALL),
    task(
        "Spot the bug: who asked that?",
        "<p>This should answer the question about sharks. Instead it says <code>I need a user message.</code></p><p>Fix the list.</p>"
        "<p>Submit looks for the shark fact <code>no bones</code>.</p>",
        ROLE_BUG, ROLE_FIX,
        "Look at the role of the last message. Who is really asking about sharks?",
        [test("Shark question", [],
              has("no bones", "The shark question is answered", "Give the last message the role user."),
              lacks("need a user message", "No complaint from the AI", "The last message in the list must have the role user."))],
        [code_has(r"ask_ai\(", "Asks the pretend AI", "Keep the call to ask_ai().")],
        files=ALL),
    task(
        "Your turn: send a message",
        "<p>Finish the program so that it sends what you type to the pretend AI. Use <code>message()</code> with the role <code>user</code>.</p>"
        "<p>Show the reply after <code>Biscuit:</code></p>"
        "<p>Submit types two questions, one each run, and looks for <code>Biscuit:</code> and the right fact.</p>",
        ASK_STARTER, ASK,
        "messages = [message(\"user\", q)] makes the list. Then give the list to ask_ai().",
        [test("Octopus", ["How many hearts has an octopus?"],
              has("Biscuit:", "Biscuit speaks", "Print \"Biscuit:\" before the reply."),
              has("three hearts", "The octopus question is answered", "Put q in a user message and send it in a list.")),
         test("Moon", ["Tell me about the moon"],
              has("no air", "The moon question is answered", "Send q itself, so that any question works."))],
        [code_has(r"""message\(\s*["']user["']""", "Uses message() with the role user", "Call message(\"user\", q).")],
        files=ALL),
    bonus(
        "peek inside the list",
        "<p>Before the reply, show each message as its role, a dash and its text, such as <code>user - Hi</code>.</p>"
        "<p>Submit looks for your question after <code>user -</code>, and for the fact.</p>",
        PEEK_STARTER, PEEK,
        "Loop with for m in messages: and print m[\"role\"], a dash and m[\"text\"].",
        [test("Moon", ["Tell me about the moon"],
              has("system - Be kind", "The system message is shown", "Print the role, a dash and the text of each message."),
              has("user - Tell me about the moon", "Your message is shown", "Show every message in the list."),
              has("no air", "The reply still comes", "Keep the call to ask_ai()."))],
        files=ALL),
    quiz("A program for a real AI service uses the key content. What does it most likely hold?",
         ["The words of the message", "The name of the person", "The role of the speaker", "The number of messages"],
         "Many real services use content for the part that this course calls text."),
    learn(
        "What you know now",
        "<p>You can now talk to the pretend AI in its own language: lists of small dictionaries.</p>"
        + bullets("<code>message(role, text)</code> builds one message.",
                  "The roles are <code>system</code>, <code>user</code> and <code>assistant</code>.",
                  "<code>ask_ai(messages)</code> takes the list and returns a reply."),
        remember=["The AI gets a list of messages. Each message has a role and some text."]))


# ---------- Lesson 3 ----------
QUOTES = ['system = """You are Biscuit, a pirate.',
          'You help visitors at a museum.',
          'Never talk about homework."""',
          'print(system)']

FIRST = IMPORTS + [''] + SYSTEM + ['q = "Tell me about the moon"',
                                   'messages = [',
                                   '    message("system", system),',
                                   '    message("user", q),',
                                   ']',
                                   'print(ask_ai(messages))']

THREE = IMPORTS + ['',
                   'q = message("user", "Do you like hats?")',
                   'for who in ["pirate", "robot",',
                   '            "queen"]:',
                   '    system = "You are a " + who + "."',
                   '    s = message("system", system)',
                   '    print(who, "-", ask_ai([s, q]))']

KETTLE = IMPORTS + ['',
                    'system = """You are a kettle.',
                    'You help people make tea.',
                    'Start with: Tssss!',
                    'Start with: Click!"""',
                    'messages = [',
                    '    message("system", system),',
                    '    message("user", "Hello!"),',
                    ']',
                    'print(ask_ai(messages))']

LIMITS = IMPORTS + ['',
                    'system = "Never talk about cheese."',
                    's = message("system", system)',
                    'for text in ["I like cheese",',
                    '             "I like jam"]:',
                    '    q = message("user", text)',
                    '    print(ask_ai([s, q]))']

PIZZA = IMPORTS + ['',
                   'system = "Never talk about hot soup."',
                   'messages = [',
                   '    message("system", system),',
                   '    message("user", "I love soup"),',
                   ']',
                   'reply = ask_ai(messages)',
                   'print("discuss" in reply)']

_HW = ['msg = input("You: ")',
       'messages = [',
       '    message("system", system),',
       '    message("user", msg),',
       ']',
       'print(ask_ai(messages))']
ROLE3_FIX = IMPORTS + ['',
                       'system = """You are a robot.',
                       'Never talk about homework."""'] + _HW
ROLE3_BUG = swap(ROLE3_FIX, '    message("system", system),', '    message("user", system),')

WRITE_STARTER = IMPORTS + ['',
                           '# Add a character and a limit',
                           'system = """You help at a museum.',
                           '"""'] + _HW
WRITE_FIX = IMPORTS + ['',
                       'system = """You help at a museum.',
                       'You are a wizard.',
                       'Never talk about homework."""'] + _HW
WRITE_OTHER = IMPORTS + ['',
                         'system = """You help at a museum.',
                         'You are a friendly frog.',
                         'Start with: Ribbit!',
                         'Never talk about homework."""'] + _HW

TWO_FIX = after(swap(WRITE_FIX, 'Never talk about homework."""', 'Never talk about homework.'),
                'Never talk about homework.', 'Never talk about sharks."""')

CHARACTER = r'''(^[ \t]*|\\n|""")[Ss]tart [Ww]ith:|[Pp]irate|[Rr]obot|[Qq]ueen|[Gg]host|[Ww]izard'''
HAS_CHARACTER = code_has(CHARACTER, "Has a character",
                         "Name a pirate, robot, queen, ghost or wizard, or add your own Start with: line on a new line.")

L3 = lesson(
    "system-prompts", "System Prompts",
    "Give the pretend AI a job, a character and limits with instructions that it reads before your message.",
    example(
        "Meet Captain Biscuit",
        "<p>Biscuit has found an eye patch. Click <strong>Try it</strong>, say hello, then ask for help with your homework.</p>",
        BOT[3],
        ["The reply starts like a pirate.",
         "The homework question gets <code>I can't discuss that.</code> A pirate has standards.",
         "Both come from the text called <code>system</code> near the top."],
        typed=["Hello!", "Can you help with my homework?", "bye"], files=ALL, random=True),
    learn(
        "Instructions before you type",
        "<p>The text called <code>system</code> is a <strong>system prompt</strong>. It goes to the AI as a message with the role <code>system</code>.</p><!--term-->"
        "<p>A useful system prompt often says three things:</p>"
        + table(["Part", "Question it answers", "Example"],
                ["Job", "What do you do?", "You help visitors at a museum."],
                ["Character", "How do you sound?", "You are Biscuit, a pirate."],
                ["Limit", "What must you avoid?", "Never talk about homework."]),
        terms=[term("System prompt", "Instructions the app gives the AI before you type.", "You are Biscuit, a pirate.")]),
    example(
        "Triple quotes",
        "<p>A system prompt is often several lines long. Three quote marks let one text run over many lines.</p>",
        QUOTES,
        ["The text starts after <code>\"\"\"</code> and ends at the next <code>\"\"\"</code>.",
         "Each new line in the code is a new line in the text.",
         "One instruction per line is easy to read and easy to change."],
        cheat=cheat(('system = """line one', "Starts a text of several lines."),
                    ('line two"""', "Ends it."))),
    example(
        "The system message goes first",
        "<p>Put the system prompt at the start of the list, then the user's message.</p>",
        FIRST,
        ["The first message has the role <code>system</code>.",
         "The newest message is still from the user.",
         "The pirate word changes from run to run. The moon fact does not."],
        files=ALL, random=True, cheat=cheat(('message("system", system)', "The system prompt as a message."))),
    example(
        "One question, three characters",
        "<p>Change only the system prompt and the same question sounds different.</p>",
        THREE,
        ["The pretend AI knows five characters: <code>pirate</code>, <code>robot</code>, <code>queen</code>, <code>ghost</code> and <code>wizard</code>.",
         "It spots the word in the system prompt and uses that character's opening words.",
         "A real AI can play far more characters, and can change its whole style."],
        files=ALL, random=True,
        image=pic3("one-question-three-characters.svg", "The question Do you like hats? goes to three versions of the bot. A pirate with an eye patch "
                   "replies Arrr! A robot replies Beep. A queen with a crown replies How royal.")),
    example(
        "Invent your own character",
        "<p>For any other character, write lines that begin with <code>Start with:</code>.</p>",
        KETTLE,
        ["The pretend AI picks one of the <code>Start with:</code> lines.",
         "Each of these lines must be a line of its own.",
         "<code>Start with:</code> wins over the five names it knows."],
        files=ALL, random=True, cheat=cheat(("Start with: Tssss!", "A line in the prompt that sets an opening."))),
    example(
        "Set a limit",
        "<p>A limit tells the AI what to leave alone.</p>",
        LIMITS,
        ["The pretend AI looks for the words <code>Never talk about</code>.",
         "It bans the <strong>one word</strong> that comes next. Here that word is <code>cheese</code>.",
         "It looks for those letters anywhere, so a ban on <code>art</code> would also block <code>heart</code>.",
         "A real AI reads the whole instruction and tries to follow its meaning."],
        files=ALL, random=True, cheat=cheat(("Never talk about cheese.", "A limit in the system prompt."))),
    predict(
        PIZZA,
        ["True", "False"],
        "The pretend AI bans only the first word after about, which is hot. The message I love soup does not hold that word.",
        ask="Predict what this program shows. Remember how the pretend AI reads a limit. Choose, then run it to check.",
        vfiles=ALL, answer=1),
    learn(
        "A guide, with no lock",
        "<p>A system prompt <strong>guides</strong> a real AI. It does not fully control it. A real AI usually follows it, but it can slip, "
        "and some users try to talk it out of its instructions. Lesson 9 is about that.</p>"
        "<p>So check what your bot says, and never treat a limit as a lock.</p>"
        '<p>To practise limits and roles in plain English, try <a href="../ai-course/limits-and-roles.html">Limits and roles</a> '
        "in the Artificial Intelligence course.</p>"),
    quiz("Which line in a system prompt is a limit?",
         ["Never talk about homework.", "You are Biscuit, a pirate.", "You help visitors at a museum.", "Start with: Ahoy there!"],
         "A limit says what to avoid. The other lines set a character, a job and an opening."),
    fill(
        "Fill the gaps to send a system prompt and a message.",
        ['messages = [',
         '    message("[[system]]", system),',
         '    message("[[user]]", msg),',
         ']',
         'reply = [[ask_ai]](messages)'],
        ["assistant", "message"],
        "The instructions have the role system, the typed words have the role user and ask_ai() gets the whole list."),
    task(
        "Spot the bug: the robot ignores its limit",
        "<p>This robot must never talk about homework. Ask it about homework and it chats away happily.</p><p>Find the bug and fix it.</p>"
        "<p>Submit asks about homework and about the moon.</p>",
        ROLE3_BUG, ROLE3_FIX,
        "Check the role on each message. Which message holds the instructions?",
        [test("Homework", ["Help with my homework"],
              has("I can't discuss that", "The homework question is refused", "The system prompt needs the role system.")),
         test("Moon", ["Tell me about the moon"],
              has("no air", "Other questions are answered", "Keep sending the user's message to ask_ai()."),
              lacks("discuss", "Only homework is refused", "The limit is about homework only."))],
        files=ALL),
    task(
        "Your turn: write a system prompt",
        "<p>Give the museum bot a character and a limit. Write inside the triple quotes.</p>"
        + bullets("A character: a pirate, robot, queen, ghost or wizard, or your own with a <code>Start with:</code> line",
                  "The limit, on its own line: <code>Never talk about homework.</code>")
        + "<p>Submit looks for the character, asks about homework (it must be refused) and asks about the moon.</p>",
        WRITE_STARTER, WRITE_FIX,
        "Add two lines before the closing quotes: one such as You are a wizard. and then the limit.",
        [test("Homework", ["Can you do my homework?"],
              has("I can't discuss that", "Homework is refused", "Add the line Never talk about homework.")),
         test("Moon", ["Tell me about the moon"],
              has("no air", "Other questions are answered", "Ban only homework."),
              lacks("discuss", "The moon is allowed", "The limit is about homework only."))],
        [HAS_CHARACTER], files=ALL, others=[WRITE_OTHER]),
    bonus(
        "a second limit",
        "<p>Your bot is now afraid of sharks. Keep the homework limit and add <code>Never talk about sharks.</code></p>"
        "<p>Submit asks about sharks, homework and the moon.</p>",
        WRITE_FIX, TWO_FIX,
        "Each limit goes on its own line, inside the triple quotes.",
        [test("Sharks", ["Do sharks have bones?"],
              has("I can't discuss that", "Sharks are refused", "Add the line Never talk about sharks.")),
         test("Homework", ["My homework is hard"],
              has("I can't discuss that", "Homework is still refused", "Keep the first limit too.")),
         test("Moon", ["Tell me about the moon"],
              has("no air", "The moon is still allowed", "Ban only sharks and homework."))],
        files=ALL),
    learn(
        "What you know now",
        "<p>One block of text can turn the same program into a pirate, a queen or a talking kettle.</p>"
        + bullets("A system prompt is a message with the role <code>system</code>.",
                  "Triple quotes hold a text of several lines.",
                  "The pretend AI reads <code>Start with:</code> and <code>Never talk about</code> lines."),
        remember=["The system prompt sets the job, the character and the limits. It guides the AI, but it does not control it completely."]))


# ---------- Lesson 4 ----------
THREE_SENT = IMPORTS + ['',
                        'messages = [',
                        '    message("user",',
                        '            "My name is Zoe"),',
                        '    message("assistant",',
                        '            "Hello, Zoe."),',
                        '    message("user",',
                        '            "What is my name?"),',
                        ']',
                        'print(ask_ai(messages))']

TWO_LISTS = IMPORTS + ['',
                       'a = [message("user",',
                       '             "My name is Sam")]',
                       'ask_ai(a)',
                       'b = [message("user",',
                       '             "What is my name?")]',
                       'reply = ask_ai(b)',
                       'print("Sam" in reply)']

GROW = IMPORTS + ['',
                  'messages = []',
                  'new = message("user", "I like jam")',
                  'messages.append(new)',
                  'reply = ask_ai(messages)',
                  'new = message("assistant", reply)',
                  'messages.append(new)',
                  'for m in messages:',
                  '    print(m["role"])']

COUNT = IMPORTS + ['',
                   's = message("system", "Be kind.")',
                   'messages = [s]',
                   'for msg in ["Hi", "I like jam"]:',
                   '    new = message("user", msg)',
                   '    messages.append(new)',
                   '    reply = ask_ai(messages)',
                   '    new = message("assistant", reply)',
                   '    messages.append(new)',
                   'print(len(messages))']

_at = BOT[4].index('    new = message("assistant", reply)')
NO_REPLIES = BOT[4][:_at] + BOT[4][_at + 2:]      # the reply and its append are taken out

_ROBOT_TOP = IMPORTS + ['',
                        'system = "You are a robot."',
                        'messages = [message("system", system)]',
                        'while True:',
                        '    msg = input("You: ")',
                        '    if msg.lower() == "bye":',
                        '        break']
_ROBOT_TURN = ['    new = message("user", msg)',
               '    messages.append(new)',
               '    reply = ask_ai(messages)',
               '    new = message("assistant", reply)',
               '    messages.append(new)',
               '    print(reply)']
ROBOT_STARTER = _ROBOT_TOP + ['    # 1. Add the user message',
                              '    # 2. Get the reply',
                              '    # 3. Add the reply to the list',
                              '    # 4. Print the reply']
ROBOT = _ROBOT_TOP + _ROBOT_TURN

_NEW_TOP = IMPORTS + ['',
                      'system = "Never talk about homework."',
                      'messages = [message("system", system)]',
                      'while True:',
                      '    msg = input("You: ")',
                      '    if msg.lower() == "bye":',
                      '        break']
RESET_STARTER = _NEW_TOP + ['    # If msg is new, start again'] + _ROBOT_TURN
RESET = _NEW_TOP + ['    if msg.lower() == "new":',
                    '        messages = [',
                    '            message("system", system)]',
                    '        print("Fresh start!")',
                    '        continue'] + _ROBOT_TURN

L4 = lesson(
    "it-forgot-my-name", "It Forgot My Name",
    "Find out why the bot forgets what you said, and fix it by sending the earlier messages each time.",
    example(
        "A very short memory",
        "<p>Click <strong>Try it</strong>. Tell the bot your name, then ask <code>What is my name?</code></p>",
        BOT[2],
        ["The bot says hello to your name, then has no idea what it was.",
         "Each time round the loop, <code>messages</code> is a brand new list with one message.",
         "A goldfish would be offended by the comparison."],
        typed=["My name is Zoe", "What is my name?", "bye"], files=AI, random=True),
    learn(
        "Why it forgets",
        "<p>The AI sees only the list that you send this time. Nothing from the last call comes with it.</p>"
        "<p>Real AI models are like this too: the model does not keep your chat from one request to the next. "
        "Chat apps, and some services, save the chat and send it again for you.</p>"
        "<p>The earlier messages are called the <strong>conversation history</strong>.</p><!--term-->",
        terms=[term("Conversation history", "The earlier messages in a chat.", "My name is Zoe, then Hello, Zoe.")]),
    example(
        "Send the earlier messages",
        "<p>Put the old messages in the list, then the new question at the end.</p>",
        THREE_SENT,
        ["The list holds what you said, what the bot replied and your new question.",
         "The pretend AI searches the messages it gets for <code>My name is</code>.",
         "Now it can answer."],
        files=ALL, random=True,
        image=pic3("send-the-whole-chat.svg", "Two panels. In the top panel, labelled only the new message, the bot receives What is my name? and "
                   "replies I don't know your name. In the bottom panel, labelled the whole chat, the bot receives My name is Zoe, Hello, Zoe. "
                   "and What is my name? and replies Your name is Zoe.")),
    predict(
        TWO_LISTS,
        ["True", "False"],
        "The second call gets only list b. The name was in list a, so the pretend AI cannot see it.",
        vfiles=ALL, answer=1),
    example(
        "A list that grows",
        "<p>A program does not write the history by hand. It adds to one list with <code>append()</code>.</p>",
        GROW,
        ["The list starts empty.",
         "Your message is added first, then the AI is asked.",
         "Then the reply is added, with the role <code>assistant</code>."],
        files=ALL,
        cheat=cheat(("messages.append(new)", "Adds a message to the end of the list."))),
    example(
        "Biscuit remembers",
        "<p>Now the list is made <strong>before</strong> the loop and grows inside it. Tell Biscuit your name and test it.</p>",
        BOT[4],
        ["<code>messages</code> starts with the system prompt, and is never emptied.",
         "Two messages are added each turn: yours and the reply.",
         "<code>What did you just say?</code> makes the pretend AI repeat the newest reply it can see."],
        typed=["My name is Zoe", "What is my name?", "What did you just say?", "bye"], files=ALL, random=True,
        new=numbers(BOT[4], 'messages = [message("system", system)]', '    new = message("user", msg)', '    messages.append(new)',
                    '    new = message("assistant", reply)'),
        cheat=cheat(('new = message("assistant", reply)', "Keeps the bot's own reply."))),
    learn(
        "Four jobs each turn",
        steps("Add the user's message to the list.",
              "Send the whole list to the AI.",
              "Add the reply to the list, as <code>assistant</code>.",
              "Show the reply.")
        + "<p>The history holds everything that was typed, so it may hold private things. Lesson 10 is about that.</p>"),
    fill(
        "Fill the gaps to keep the history.",
        ['new = message("user", msg)',
         'messages.[[append]](new)',
         'reply = ask_ai([[messages]])',
         'new = message("[[assistant]]", reply)',
         'messages.append([[new]])'],
        ["system", "len"],
        "Add your message, send the whole list, then add the reply with the role assistant."),
    predict(
        COUNT,
        ["5", "3", "4", "2"],
        "One system message, then two messages for each of the two turns.",
        vfiles=ALL),
    task(
        "Spot the bug: what did you say?",
        "<p>Ask <code>Tell me about the moon</code> and then <code>What did you just say?</code> The bot answers "
        "<code>I can't see any replies.</code></p><p>Fix the history.</p>"
        "<p>Submit looks for <code>I said</code>.</p>",
        NO_REPLIES, BOT[4],
        "Which messages go into the list? After ask_ai(), something is missing.",
        [test("Moon", ["Tell me about the moon", "What did you just say?", "bye"],
              has("I said", "Biscuit can repeat itself", "After ask_ai(), append the reply with the role assistant."),
              lacks("can't see any replies", "The reply is in the history", "Add an assistant message to the list each turn.")),
         test("Sharks", ["Do sharks have bones?", "What did you just say?", "bye"],
              has("I said", "It works for another question", "Add every reply to the list."))],
        files=ALL),
    task(
        "Your turn: a robot with a memory",
        "<p>Finish the loop so that the robot keeps the whole chat.</p>"
        "<p>Submit tells the robot a name and asks for it back. It also asks <code>What did you just say?</code></p>",
        ROBOT_STARTER, ROBOT,
        "Do the four jobs in order. Each of jobs 1 and 3 needs message() and append().",
        [test("A name", ["My name is Ben", "What is my name?", "bye"],
              has("Your name is Ben", "The robot knows the name", "Append your message before you call ask_ai(messages).")),
         test("Say again", ["Tell me about the moon", "What did you just say?", "bye"],
              has("I said", "The robot knows what it said", "Append the reply with the role assistant."))],
        files=ALL),
    bonus(
        "a fresh start",
        "<p>When the user types <code>new</code>, forget the chat but <strong>keep the system prompt</strong>. Then say <code>Fresh start!</code></p>"
        "<p>Submit checks that the name is gone after <code>new</code> and that homework is still refused.</p>",
        RESET_STARTER, RESET,
        "Set messages back to a list that holds only the system message. Then use continue.",
        [test("Forget me", ["My name is Ben", "new", "What is my name?", "bye"],
              has("Fresh start", "The bot announces the fresh start", "Print Fresh start! when msg is new."),
              has("don't know your name", "The name is forgotten", "Make a new list when msg is new.")),
         test("Limit stays", ["new", "Help with homework", "bye"],
              has("I can't discuss that", "The system prompt is still there", "The new list must start with the system message."))],
        files=ALL),
    quiz("Why did the first bot in this lesson forget your name?",
         ["The message with the name was not sent again", "The name was too long for Python to keep",
          "The pretend AI is not allowed to say names", "The loop printed the replies in the wrong order"],
         "Each call got a new list with only the newest message in it."),
    learn(
        "What you know now",
        "<p>Biscuit can follow a chat now. It even remembers your name, for the moment.</p>"
        + bullets("Make the list before the loop.",
                  "Append your message and the reply each turn.",
                  "Send the whole list to <code>ask_ai()</code>."),
        remember=["The AI does not remember your chat by itself. Your program must send the earlier messages each time."]))


# ---------- Lesson 5 ----------
TOO_LONG = IMPORTS + [''] + SYSTEM + ['messages = [message("system", system)]',
                                      'chat = ["Hello!", "My name is Zoe",',
                                      '        "I like jam", "I like rain",',
                                      '        "I like socks", "I like hats",',
                                      '        "What is my name?"]',
                                      'for msg in chat:',
                                      '    new = message("user", msg)',
                                      '    messages.append(new)',
                                      '    reply = ask_ai(messages)',
                                      '    print(len(messages), reply)',
                                      '    new = message("assistant", reply)',
                                      '    messages.append(new)']

TRIM = ai_kit("trim") + ['',
                         'chat = ["system", "one", "two",',
                         '        "three", "four", "five"]',
                         'print(trim(chat, 3))']

KEEP2 = ai_kit("trim") + ['',
                          'chat = ["S", "a", "b", "c", "d"]',
                          'print(trim(chat, 2))']

CUT_BUG = ['def trim(messages, keep):',
           '    return messages[-keep:]',
           '',
           'chat = ["system", "a", "b", "c"]',
           'print(trim(chat, 2))']
CUT_FIX = ai_kit("trim") + CUT_BUG[2:]

_P_TOP = ['from ai_kit import message, trim',
          'from chat_ai import ask_ai',
          '',
          'system = "You are a pirate."',
          'name = input("Your name? ").strip()']
_P_LOOP = ['messages = [message("system", system)]',
           'while True:',
           '    msg = input("You: ")',
           '    if msg.lower() == "bye":',
           '        break',
           '    new = message("user", msg)',
           '    messages.append(new)']
_P_END = ['    reply = ask_ai(messages)',
          '    new = message("assistant", reply)',
          '    messages.append(new)',
          '    print(reply)']
NAME_STARTER = _P_TOP + ['# Put the name in the system prompt'] + _P_LOOP + ['    # Trim: keep 6 messages here'] + _P_END
NAME = _P_TOP + ['fact = "The user\'s name is " + name',
                 'system = system + "\\n" + fact'] + _P_LOOP + ['    messages = trim(messages, 6)'] + _P_END

NOTE_STARTER = after(NAME, '        break', '    # Handle "remember ..." here')
NOTE = after(NAME, '        break',
             '    if msg.startswith("remember "):',
             '        note = msg[9:]',
             '        system = system + "\\nFact: "',
             '        system = system + note',
             '        first = message("system",',
             '                        system)',
             '        messages[0] = first',
             '        print("Noted.")',
             '        continue')

FILLERS = ["I like jam", "I like rain", "I like socks", "I like hats", "I like frogs", "I like soup"]

L5 = lesson(
    "when-history-gets-too-long", "When History Gets Too Long",
    "See what a bot loses when a chat grows too long, then trim the history without losing what matters.",
    example(
        "Something goes missing",
        "<p>The pretend AI reads only the <strong>8 newest messages</strong>. Run this long chat. "
        "The number before each reply is how many messages were sent.</p>",
        TOO_LONG,
        ["Up to 8 messages, Biscuit talks like a pirate.",
         "At 10, the system prompt is one of the messages that no longer fit. The pirate is gone.",
         "Later the message with the name falls out too, so the last reply does not know it.",
         "Nothing was deleted from your list. The pretend AI just did not read that far back."],
        files=ALL, random=True,
        image=pic3("only-the-newest-fit.svg", "A column of ten message boxes, oldest at the top. A frame marked the pretend AI reads these is drawn "
                   "around the 8 newest boxes. The two oldest boxes, labelled system prompt and Hello!, "
                   "are outside the frame. My name is Zoe is still inside it.")),
    learn(
        "The window and the tokens",
        "<p>A real AI also has a limit. It is called the <strong>context window</strong>.</p><!--term-->"
        "<p>The pretend AI counts messages. A real AI counts <strong>tokens</strong>.</p><!--term-->"
        "<p>So one very long message can take as much room as many short ones. When a chat is too long, some services cut old messages. "
        "Others stop with an error. Either way, your program should look after the list.</p>"
        '<p>See how text is cut into tokens in <a href="../ai-course/tokens-and-memory.html">Tokens and memory</a>.</p>',
        terms=[term("Context window", "The amount of text a model can use at one time.", "Your chat so far"),
               term("Token", "A small piece of text that a model reads or writes.", "help, ful, or a full stop")]),
    quiz("A real AI's limit is a fixed number of messages, just like the pretend AI's.",
         ["True", "False"],
         "A real AI counts tokens. The pretend AI counts messages to keep things simple.",
         answer=1),
    example(
        "Trim the list",
        "<p>The fix is to <strong>trim</strong> the list yourself: keep the first message (the system prompt) and the newest few.</p><!--term-->",
        TRIM,
        ["<code>len(messages) &lt;= keep + 1</code> means the list is short already, so nothing changes.",
         "<code>messages[:1]</code> is a list with just the first item.",
         "<code>messages[-keep:]</code> is a list with the last <code>keep</code> items.",
         "<code>+</code> joins the two lists. Plain words stand in for messages here, to keep it easy to see."],
        terms=[term("Trim", "Remove old messages so that the list stays short enough.", "messages = trim(messages, 6)", "trim")],
        image=pic3("trim-the-list.svg", "A list of six boxes: system, one, two, three, four and five. Scissors cut out the boxes one and two. "
                   "An arrow leads to the new list: system, three, four, five."),
        cheat=cheat(("messages[:1]", "The first item, as a list."),
                    ("messages[-keep:]", "The newest keep items."),
                    ("trim(messages, 6)", "System prompt plus the 6 newest."))),
    predict(
        KEEP2,
        ["['S', 'c', 'd']", "['c', 'd']", "['S', 'a', 'b']", "['S', 'a', 'b', 'c', 'd']"],
        "trim() keeps the first item and the 2 newest ones."),
    quiz("The chat is too long and one message must go. Which is the best one to drop?",
         ["An old line about the weather", "The system prompt at the start", "The question you just asked",
          "The only line that holds your name"],
         "Old small talk is rarely needed. The system prompt, the new question and key facts matter."),
    fill(
        "Fill the gaps to finish trim().",
        ['def trim(messages, keep):',
         '    if len(messages) <= keep + 1:',
         '        return [[messages]]',
         '    first = messages[ [[:1]] ]',
         '    newest = messages[ [[-keep:]] ]',
         '    return first [[+]] newest'],
        [":keep", "-"],
        "A short list comes back as it is. A long one becomes the first message plus the newest ones."),
    example(
        "Keep key facts safe",
        "<p>Trimming still loses old messages, such as the one with your name. So put key facts in the system prompt, "
        "which is never cut. Chat for a while, then ask your name.</p>",
        BOT[5],
        ["<code>trim(messages, 6)</code> keeps 7 messages at most, safely under the limit of 8.",
         "<code>\"\\n\"</code> puts the name on a new line of the system prompt.",
         "The pretend AI looks for the words <code>The user's name is</code> there.",
         "In this run, five messages go by and Biscuit still knows."],
        typed=["Zoe", "Hello!", "I like jam", "I like rain", "I like socks", "I like hats", "What is my name?", "bye"],
        files=ALL, random=True,
        new=numbers(BOT[5], 'name = input("Your name? ").strip()', 'fact = "The user\'s name is " + name',
                    'system = system + "\\n" + fact', '    messages = trim(messages, 6)'),
        cheat=cheat(('system = system + "\\n" + fact', "Adds a key fact to the system prompt."),
                    ("messages = trim(messages, 6)", "Trims before asking."))),
    task(
        "Spot the bug: the pirate walks off",
        "<p>This <code>trim()</code> makes the list short, but it cuts off the system prompt too.</p>"
        "<p>Fix it: keep the first item and the <code>keep</code> newest. A list that is short already must come back unchanged, "
        "with nothing twice.</p>"
        "<p>Submit calls <code>trim()</code> with long and short lists.</p>",
        CUT_BUG, CUT_FIX,
        "First check whether the list has keep + 1 items or fewer. If not, join messages[:1] and messages[-keep:].",
        [test("A long list", [],
              call("trim", [["system", "a", "b", "c", "d"], 2], ["system", "c", "d"], "A long list keeps its first item",
                   "Join the first item and the newest ones.")),
         test("A short list", [],
              call("trim", [["system", "a"], 6], ["system", "a"], "A short list is left alone",
                   "Return messages as it is when it is short."))],
        files=ALL),
    task(
        "Your turn: never forget the name",
        "<p>This pirate asks your name, then does nothing with it. Make two changes:</p>"
        + steps("Add <code>The user's name is</code> and the name to the system prompt, on a new line.",
                "Trim the history to 6 before each call of <code>ask_ai()</code>.")
        + "<p>Submit chats for a long time, then asks <code>What is my name?</code></p>",
        NAME_STARTER, NAME,
        "system = system + \"\\n\" + fact adds a line. messages = trim(messages, 6) shortens the list.",
        [test("A long chat", ["Ben"] + FILLERS + ["What is my name?", "bye"],
              has("Your name is Ben", "The name survives a long chat",
                  "You need both changes: the name in the system prompt, and trim() so that the prompt is always read.")),
         test("Another name", ["Ava"] + FILLERS + ["What is my name?", "bye"],
              has("Your name is Ava", "It works for any name", "Build the fact from the variable name."))],
        files=ALL),
    bonus(
        "remember this",
        "<p>When a message starts with <code>remember </code>, add the rest to the system prompt as a <code>Fact:</code> line. "
        "Put the new system message at <code>messages[0]</code> and say <code>Noted.</code></p>"
        "<p>Only do this with harmless notes. Lesson 9 shows why users should not write instructions.</p>"
        "<p>Submit saves a note, chats for a long time and asks about it.</p>",
        NOTE_STARTER, NOTE,
        "msg[9:] is the text after remember and its space. Add it to system, then set messages[0] to a new system message.",
        [test("A cat", ["Ben", "remember My cat is Tofu"] + FILLERS + ["What is my cat called?", "bye"],
              has("Noted", "The note is confirmed", "Print Noted. after you save the note."),
              has("cat is Tofu", "The note survives a long chat", "Add a Fact: line to system and put it in messages[0]."))],
        files=ALL),
    quiz("Where should a bot put a fact that it must not lose?",
         ["In the system prompt", "In the oldest user message", "In a comment in the code", "In the first reply it gave"],
         "trim() always keeps the system prompt. Old messages are the first to go, and the AI never reads comments in your program."),
    learn(
        "What you know now",
        "<p>Your bot can now chat for ages without losing its eye patch.</p>"
        + bullets("The pretend AI reads 8 messages. A real AI has a limit counted in tokens.",
                  "<code>trim()</code> keeps the system prompt and the newest messages.",
                  "Key facts belong in the system prompt."),
        remember=["When you trim the history, always keep the system prompt. Put key facts, such as a name, where they will not be cut."]))


# ---------- Lesson 6 ----------
WARM = IMPORTS + ['',
                  'system = "You are a wizard."',
                  'messages = [',
                  '    message("system", system),',
                  '    message("user", "I lost my hat"),',
                  ']',
                  'reply = ask_ai(messages)',
                  'print(reply)',
                  'new = message("assistant", reply)',
                  'messages.append(new)',
                  'q = "What did you just say?"',
                  'messages.append(message("user", q))',
                  'print(ask_ai(messages))']

RAIN = IMPORTS + ['',
                  'system = "Never talk about rain."',
                  'messages = [',
                  '    message("system", system),',
                  '    message("user", "Is it raining?"),',
                  ']',
                  'reply = ask_ai(messages)',
                  'print("discuss" in reply)']

PROJECT_STARTER = ['from ai_kit import message, trim',
                   'from chat_ai import ask_ai',
                   '',
                   '# 1. Your system prompt',
                   'system = """',
                   '"""',
                   '',
                   '# 2. Ask "Your name? " and add',
                   '#    the name to system',
                   '',
                   '# 3. Start the message list',
                   '',
                   '# 4. Chat until bye: add, trim,',
                   '#    ask, add the reply, show it',
                   '# 5. Say bye with the name']

PROJECT = after(BOT[6], 'Never talk about mice.', 'Never talk about homework.')

PROJECT_OTHER = ['from ai_kit import message, trim',
                 'from chat_ai import ask_ai',
                 '',
                 'who = input("Your name? ").strip()',
                 'prompt = """You are Pip, a dragon.',
                 'You help in a library.',
                 'Start with: Puff!',
                 'Never talk about homework.',
                 "The user's name is \"\"\" + who",
                 '',
                 'history = [',
                 '    message("system", prompt)]',
                 'text = input("Ask Pip: ")',
                 'while text.lower() != "bye":',
                 '    history.append(',
                 '        message("user", text))',
                 '    history = trim(history, 4)',
                 '    answer = ask_ai(history)',
                 '    history.append(',
                 '        message("assistant", answer))',
                 '    print(answer)',
                 '    text = input("Ask Pip: ")',
                 'print("Goodbye and bye, " + who)']

LONG_CHAT = ["I like jam", "I like rain", "I like socks", "I like hats", "I like frogs",
             "I like soup", "I like drums", "I like maps", "I like mud", "I like kites"]

L6 = lesson(
    "section-1-quiz-and-project", "Section 1 Quiz and Project",
    "Check what you know about messages, prompts and history, then build a chatbot with a character of your own.",
    example(
        "Warm-up: the wizard",
        "<p>Read the program first. What do you think the second reply will repeat? Then run it.</p>",
        WARM,
        ["The first reply goes back into the list as <code>assistant</code>.",
         "So the pretend AI can see what it said, and repeats it.",
         "The second reply gets a wizard opening of its own, in front of <code>I said:</code>."],
        files=ALL, random=True),
    quiz("Which role do the AI's earlier replies have in the message list?",
         ["assistant", "system", "user", "reply"],
         "assistant is the role for the AI's own replies."),
    predict(
        ['from ai_kit import message',
         '',
         'm = message("system", "Be brave.")',
         'print(m["role"])'],
        ["system", "Be brave.", "role", "user"],
        "m[\"role\"] gives the role, which is the first thing passed to message().",
        vfiles=ALL),
    predict(
        RAIN,
        ["True", "False"],
        "The word rain is inside raining, so the limit blocks the message and the reply says it can't discuss that.",
        vfiles=ALL),
    fill(
        "Fill the gaps for one turn of a chat.",
        ['messages = [[trim]](messages, 6)',
         'reply = [[ask_ai]](messages)',
         'new = message("[[assistant]]", reply)',
         'messages.[[append]](new)'],
        ["message", "user"],
        "Trim the list, ask for a reply, then add that reply as an assistant message."),
    quiz("What can a system prompt do with a real AI?",
         ["Guide it, without full control", "Force every reply to obey it", "Save your chats for ever", "Make every fact it says true"],
         "A system prompt sets the job, character and limits. A real AI can still slip."),
    quiz("A chatbot has history but never trims it. What can go wrong in a long chat?",
         ["The system prompt is no longer read", "The newest message is skipped", "Python renames the list", "Every old reply becomes a question"],
         "In a long chat, the oldest messages fall outside what the AI reads, and the system prompt is the oldest of all."),
    learn(
        "Plan your Character Bot",
        "<p>Time to build a bot that is all yours. Decide these before you type:</p>"
        + table(["Decide", "Your choice", "Example"],
                ["Name", "Not Biscuit", "Moldy"],
                ["Character", "Known, or your own", "Start with: Eek!"],
                ["Job", "What it helps with", "Choosing a snack"],
                ["Limits", "Homework, plus any of yours", "Never talk about mice."])
        + "<p>Then plan the program in this order: system prompt, name, message list, chat loop, goodbye.</p>"),
    task(
        "Project: your Character Bot",
        "<p>Build your own chatbot.</p>"
        + steps("Write a system prompt with a character (not Biscuit) and a job. Use a pirate, robot, queen, ghost or wizard, or your own "
                "<code>Start with:</code> lines.",
                "Include this exact line: <code>Never talk about homework.</code> Add more limits if you like.",
                "Ask <code>Your name? </code> first. Add <code>The user's name is</code> and the name to the system prompt.",
                "Keep the history: add your message and the reply each turn.",
                "Trim the history before each call of <code>ask_ai()</code>, and print each reply.",
                "When the user types <code>bye</code>, say <code>Bye</code> and the name, then stop.")
        + "<p>Submit looks for: a character, no <code>Biscuit</code> in the code, the name after a long chat, the homework limit "
          "after a long chat, <code>What did you just say?</code> working and <code>Bye</code> with the name. "
          "It cannot judge your job line, so that one is for you to check.</p>",
        PROJECT_STARTER, PROJECT,
        "Work in small steps and Run after each one. The bot of the last lesson has the shape you need: change its prompt and its name.",
        [test("Hello and goodbye", ["Zoe", "What is my name?", "bye"],
              has("Your name is Zoe", "The bot knows the name", "Add The user's name is and the name to the system prompt."),
              has("Bye Zoe", "It says bye with the name", "When the user types bye, print Bye and the name.")),
         test("A long chat", ["Ben"] + LONG_CHAT + ["What is my name?", "bye"],
              has("Your name is Ben", "The name survives a long chat",
                  "Keep the name in the system prompt, and trim the history before each call.")),
         test("The limit", ["Ava"] + LONG_CHAT + ["Help with my homework", "bye"],
              has("I can't discuss that", "Homework is refused, even late on",
                  "Put Never talk about homework. in the system prompt, and trim so that the prompt is always read.")),
         test("History", ["Sam", "Do sharks have bones?", "What did you just say?", "bye"],
              has("I said", "The bot can repeat itself", "Append your message and the reply, with the role assistant, each turn."))],
        [HAS_CHARACTER, code_lacks("Biscuit", "Has a new name", "Give your bot a name of its own. Remove the word Biscuit from the code.")],
        files=ALL, others=[PROJECT_OTHER]),
    learn(
        "Section 1 complete",
        "<p>You have built a chatbot with an AI brain (a pretend one), a character, a memory and some manners.</p>"
        + bullets("Messages have a role and a text, and travel in a list.",
                  "The system prompt sets the job, the character and the limits.",
                  "History gives the bot its memory, and <code>trim()</code> keeps it short.")
        + "<p>Next, you will make your bot safer and more honest.</p>"))


L = [L1, L2, L3, L4, L5, L6]
