"""AI course, Section 10: Build with AI. See ai_course_lib.py. Python starters have small gaps (___); no Python knowledge is needed."""
from ai_course_lib import *


def code(*lines):
    return "\n".join(lines)


def ran(lines):
    return act("ran", code=code(*lines))


def tag(i, label):
    return act("tag", id=i, label=label)


def item(i, text, a, b, label=None):
    return {"id": i, "text": text, "features": [a, b], **({"label": label} if label else {})}


def py(start):
    return {"mode": "python", "start": code(*start)}


NO_GAPS = check("code_lacks", "Fills every gap", "Change every ___ and press Run or Submit again.", pattern="___")

IF_EXAMPLE = ['msg = "When do you open?"', "msg = msg.lower()", "", 'if "open" in msg:', '    print("We open at 9.")', "else:", '    print("Ask at the desk.")']

DESK_START = ["def reply(msg):", "    msg = msg.lower()", '    if "___" in msg:', '        return "We open at 9."', '    elif "___" in msg:', '        return "Ask Imani."',
              "    else:", '        return "Try the desk."', "", 'print(reply("Open when?"))', 'print(reply("Lost card"))']
DESK_DONE = [l.replace('if "___"', 'if "open"', 1) if l.startswith("    if") else l.replace("___", "card") for l in DESK_START]

RANDOM_EXAMPLE = ["import random", "", 'jokes = ["Ha!", "Hee!", "Ho!"]', "print(random.choice(jokes))"]
RANDOM_START = ["import random", "", 'replies = ["Hello!",', '           "Hi there!",', '           "___"]', "", "pick = random.___(replies)",
                'print("Bot:", pick)']
RANDOM_DONE = ["import random", "", 'replies = ["Hello!",', '           "Hi there!",', '           "Welcome!",', '           "Good day!"]', "", "pick = random.choice(replies)",
               'print("Bot:", pick)']

NEXT_EXAMPLE = ["import random", "", "after = {", '    "the": ["cat", "dog"],', '    "cat": ["sat.", "ran."],', '    "dog": ["ran."]', "}", 'first = after["the"]', "print(random.choice(first))"]
NEXT_START = ["import random", "", "after = {", '    "the": ["cat", "___"],', '    "cat": ["sat", "___"],', '    "sat": ["down."],', '    "ran": ["off."],', "}",
              'word = "the"', "line = word", "while word in after:", "    w = after[word]", "    word = random.choice(w)", '    line = line + " " + word', "print(line)"]
NEXT_DONE = [l.replace('["cat", "___"]', '["cat", "fox"]').replace('["sat", "___"]', '["sat", "ran"]') for l in NEXT_START]
NEXT_DONE.insert(NEXT_DONE.index("}"), '    "fox": ["ran"],')

QUEUE = {"mode": "train", "labels": ["Books desk", "Events desk"], "features": ["about books", "about events"],
         "items": [item("a", "Can I renew my loan?", 0.9, 0.1), item("b", "When is story time?", 0.1, 0.9), item("c", "Do you have owl books?", 1.0, 0.0),
                   item("d", "Is there a craft day?", 0.0, 0.8), item("e", "My book is late.", 0.8, 0.2), item("f", "Can I join the club night?", 0.2, 1.0)],
         "tests": [item("t1", "Where are the atlases?", 0.9, 0.0, "Books desk"), item("t2", "What is on this Saturday?", 0.1, 0.9, "Events desk"),
                   item("t3", "Can I reserve a novel?", 0.8, 0.1, "Books desk"), item("t4", "Are film nights free to join?", 0.0, 0.9, "Events desk")]}
QUEUE_LABELS = [("a", "Books desk"), ("b", "Events desk"), ("c", "Books desk"), ("d", "Events desk"), ("e", "Books desk"), ("f", "Events desk")]

BUG = ['books = ["Owl", "Bee", "Map"]', "for n in range(2):", "    print(books[n])"]
FIXED = ['books = ["Owl", "Bee", "Map"]', "for n in range(3):", "    print(books[n])"]
CODE_AI = {"replies": [{"when": [r"\b(python|code|program)\b", r"\bbooks?\b"],
                        "parts": [{"type": "p", "text": "Here is code to print three book names."}, {"type": "code", "lang": "python", "text": code(*BUG)},
                                  {"type": "p", "text": "Please run it and check the result."}]}]}

HELP_START = ["import random", "", 'hi = ["Hello!", "Hi there!"]', "", "def reply(msg):", "    msg = msg.lower()", '    if "open" in msg:', '        return "We open at 9."',
              '    elif "___" in msg:', '        return "___"', "    else:", '        return "___"', "", "print(random.___(hi))",
              'print(reply("Open when?"))', 'print(reply("A club?"))', 'print(reply("Can I park?"))']
HELP_DONE = ["import random", "", 'hi = ["Hello!", "Hi there!"]', "", "def reply(msg):", "    msg = msg.lower()", '    if "open" in msg:', '        return "We open at 9."',
             '    elif "club" in msg:', '        return "On Friday."', '    elif "card" in msg:', '        return "Ask Imani."', "    else:", '        return "Try the desk."', "",
             "print(random.choice(hi))", 'print(reply("Open when?"))', 'print(reply("A club?"))', 'print(reply("Can I park?"))', 'print(reply("Lost card"))']

L = [
    lesson("plan-an-ai-project", "Plan an AI Project", "Decide who it helps, what data it needs, how to test it and what could go wrong.",
        learn("Start with a problem", "<p>Imani says: \"Visitors queue just to ask simple things.\" A good project starts with a <strong>problem</strong>, not with a tool.</p>"
              "<p>Ask: who has the problem, and what would help them? A <strong>user</strong> is a person who uses what you build.</p><!--term-->",
              terms=[term("User", "A person who uses the thing you build.", "A visitor at the desk")],
              image=pic("s10-plan.svg", "A project plan in a circle: find the problem, plan, build, test and improve, then start again.")),
        learn("Four planning questions", table(["Question", "For a help bot"], ["Who does it help?", "Visitors with quick questions"], ["What does it need?", "Correct opening hours and club days"],
              ["How will we test it?", "Try odd questions and check answers"], ["What could go wrong?", "A wrong time, or a question it misses"])
              + "<p>Also plan a way for people to reach a human. And do not collect personal data you do not need.</p>"),
        quiz("What should come first in a project?", ["Knowing the problem and who has it", "Choosing the brightest colours", "Writing as much code as possible", "Telling everyone it is finished"],
             "If you do not know the problem, you cannot tell whether you solved it."),
        fill("Complete the plan.", ["Who is the [[user]]?", "What [[data]] is needed?", "How will we [[test]] it?"], ["hide", "paint"],
             "A plan names the user, the data and the test."),
        task("Your turn: write a plan", "<p>Write a short plan for a library help bot in <strong>My answer</strong>. Use these three starts, with a few words after each:</p>"
             + bullets("<strong>Helps:</strong> who it is for", "<strong>Test:</strong> how you will check it", "<strong>Risk:</strong> what could go wrong") + "<p>Then press <strong>Submit</strong>.</p>",
             [check("answer_has", "Says who it helps", "Write Helps: and then at least two words.", pattern=r"\bhelps?\b\W+\w+\W+\w+"),
              check("answer_has", "Says how to test it", "Write Test: and then at least two words.", pattern=r"\btest\w*\b\W+\w+\W+\w+"),
              check("answer_has", "Names a risk", "Write Risk: and then at least two words.", pattern=r"\brisks?\b\W+\w+\W+\w+")],
             [act("answer", text="Helps: visitors with quick questions. Test: ask it odd questions. Risk: it may give a wrong time.")],
             "For example, a risk could be that it gives an old opening time.", ai={"answer": "Write your three lines: Helps, Test and Risk."},
             poor=[[act("answer", text="Helps test risk")]]),
        learn("What you know now", "<p>With a plan, you are ready to build.</p>",
              remember=["Start with the problem and the user.", "Plan the data and the test early.", "Think about what could go wrong."]),
    ),
    lesson("rule-bot-with-python", "A Rule Bot in Python", "Fill small gaps in Python code to make a bot answer questions.",
        learn("What is Python?", "<p><strong>Python</strong> is a language for giving a computer instructions. The instructions are called <strong>code</strong>.</p><!--term-->"
              "<p>You will not write it from nothing. You will change small parts and press <strong>Run</strong> to see what happens.</p>",
              terms=[term("Code", "Instructions written for a computer.", 'print("Hello")')],
              image=pic("s10-if.svg", "Python checks whether the word open is in the message. If yes it prints the opening time, otherwise it says ask at the desk.")),
        learn("if and in", "<p>Read this example line by line.</p>" + bullets("<strong>msg</strong> is a name that holds the message.", "<strong>lower()</strong> makes all letters small.",
              "<strong>if \"open\" in msg</strong> asks: is open inside the message?", "<strong>else</strong> runs when it is not.", "The spaces at the start of a line matter.")
              + "<p>Click <strong>Try it</strong>, press <strong>Run</strong>, then change the message.</p>",
              code=IF_EXAMPLE, ai={"mode": "python"}, cheat=cheat(('if "open" in msg:', "Do this if the word is there"), ("else:", "Otherwise do this"))),
        quiz("What does lower() help with?", ["Matching words typed in capitals", "Making the reply much shorter", "Turning numbers into pictures", "Stopping the program at once"],
             "OPEN becomes open, so the rule can still find it."),
        task("Your turn: two gaps", "<p>This bot has two gaps, shown as <strong>___</strong>. <strong>def reply(msg):</strong> makes a helper that you can use more than once. <strong>return</strong> gives back its answer. <strong>elif</strong> means \"or else, if\".</p>"
             + steps("In the first gap, type the word that the message <em>Open when?</em> needs: <strong>open</strong>.", "In the second gap, type <strong>card</strong>.", "Keep the quote marks. Press <strong>Run</strong>, then <strong>Submit</strong>."),
             [NO_GAPS,
              check("code_has", "Uses if and elif to look in the message", "Keep the if and elif lines that end with in msg:", pattern=r"^\s*if .+ in msg\s*:[\s\S]*^\s*elif .+ in msg\s*:"),
              check("output_has", "Answers both questions", "The output should show We open at 9. and Ask Imani.", text=["We open at 9", "Ask Imani"])],
             [ran(DESK_DONE)], "Type small letters inside the quote marks.", ai=py(DESK_START), cheat=cheat(('elif "card" in msg:', "Check a second word")),
             poor=[[ran(DESK_START)]]),
        learn("What you know now", "<p>You have written a rule bot in real code.</p>",
              remember=["Code is instructions for a computer.", "if and in check for a word.", "Run your code to test it."]),
    ),
    lesson("random-replies", "Random Replies", "Use random.choice so a bot does not always say the same thing.",
        learn("A list of replies", "<p>A bot that always says the same hello is dull. Put several replies in a <strong>list</strong>. A list holds items in order, inside square brackets.</p><!--term-->",
              terms=[term("List", "Several items kept together in order.", '["Ha!", "Ho!"]')]),
        learn("Pick one by chance", "<p><strong>import random</strong> gets Python's tools for chance. <strong>random.choice(jokes)</strong> picks one item from the list.</p>"
              "<p>Click <strong>Try it</strong> and press <strong>Run</strong> a few times.</p>",
              code=RANDOM_EXAMPLE, ai={"mode": "python"}, cheat=cheat(("random.choice(jokes)", "Pick one item from a list"))),
        quiz("You press Run twice and get the same reply both times. Is the code broken?", ["No, chance can pick the same item twice", "Yes, random never repeats anything", "Yes, the list has been deleted", "No, Python always picks the first"],
             "With three items, a repeat is quite likely."),
        task("Your turn: more greetings", "<p>Fill the gaps and grow the list.</p>"
             + steps("Replace <strong>___</strong> in the list with a greeting of your own.", "Add a <strong>fourth</strong> greeting. Put it in quote marks, with a comma before it.", "In the line that starts <strong>pick</strong>, replace <strong>___</strong> with <strong>choice</strong>.", "Press <strong>Run</strong>, then <strong>Submit</strong>."),
             [NO_GAPS,
              check("code_has", "Has at least 4 greetings in the list", "Put four greetings in quote marks between the square brackets, with commas between them.", pattern=r"replies\s*=\s*\[(\s*([\"'])[^\n]*?\2\s*,){3}\s*([\"'])[^\n]*?\3\s*,?\s*\]"),
              check("code_has", "Picks one with random.choice", "The pick line needs random.choice(replies).", pattern=r"random\.choice\(\s*replies\s*\)"),
              check("output_has", "Runs without errors", "Press Run and read the message under Output.", text="Bot")],
             [ran(RANDOM_DONE)], 'Each new greeting looks like "Welcome!" with a comma between items.', ai=py(RANDOM_START),
             poor=[[ran([l.replace('"___"', '"Yo!"').replace("___", "choice") for l in RANDOM_START])]]),
        learn("What you know now", "<p>Chance makes a bot feel less fixed. The bot still does not understand.</p>",
              remember=["A list holds several items.", "random.choice picks one by chance.", "Different runs can give different results."]),
    ),
    lesson("next-word-in-python", "A Next-Word Maker in Python", "Build a tiny version of the next-word idea with a dictionary.",
        learn("A dictionary of followers", "<p>Remember the next-word maker? We can build a tiny one. A Python <strong>dictionary</strong> stores pairs: something to look up, and what belongs to it.</p><!--term-->"
              "<p>Here each word is stored with the words that may follow it.</p>",
              terms=[term("Dictionary", "A store where you look up one thing to get another.", '"the": ["cat", "dog"]')],
              image=pic("s10-dictionary.svg", "A table of words and followers: the leads to cat or dog, cat leads to sat or ran, and dog leads to ran.")),
        learn("Look up, then pick", "<p><strong>after[\"the\"]</strong> gets the list for \"the\". Then <strong>random.choice</strong> picks from it.</p>",
              code=NEXT_EXAMPLE, ai={"mode": "python"}, cheat=cheat(('after["the"]', "Look up the list for the"))),
        quiz("In this dictionary, what does the entry for \"the\" hold?", ["Words that may follow it", "The meaning of the word", "How to spell the word", "Every sentence ever written"],
             "Our tiny maker only needs to know what can come next."),
        fill("Complete the recipe.", ["[[Look]] up the last word.", "[[Pick]] one follower.", "[[Repeat]] until none."], ["Print", "Delete"],
             "The program looks up, picks, adds the word and goes round again."),
        task("Your turn: teach it new words", "<p>The <strong>while</strong> line repeats the lines under it as long as the word is in the dictionary.</p>"
             + steps("In the list for \"the\", replace <strong>___</strong> with <strong>fox</strong>.", "In the list for \"cat\", replace <strong>___</strong> with <strong>ran</strong>.",
                     "Add a new line inside the curly brackets: <strong>\"fox\": [\"ran\"],</strong>", "Press <strong>Run</strong> a few times, then <strong>Submit</strong>."),
             [NO_GAPS,
              check("code_has", "Lets fox follow the", 'Put fox in quote marks in the list on the line that starts "the":', pattern=r"[\"']the[\"']\s*:\s*\[[^\]]*[\"']fox[\"']"),
              check("code_has", "Says what follows fox", 'Add the line "fox": ["ran"], inside the curly brackets.', pattern=r"[\"']fox[\"']\s*:\s*\["),
              check("output_has", "Prints a sentence", "Press Run. Check the commas and brackets if you see an error.", text="the")],
             [ran(NEXT_DONE)], "Each line in the dictionary ends with a comma.", ai=py(NEXT_START),
             poor=[[ran([l.replace('["cat", "___"]', '["cat", "fox"]').replace("___", "ran") for l in NEXT_START])]]),
        learn("What you know now", "<p>Real language models do much more, but they also predict what comes next.</p>",
              remember=["A dictionary looks one thing up from another.", "Pick a follower, add it and repeat.", "The maker does not know what words mean."]),
    ),
    lesson("train-a-helper", "Train a Helper", "Train a sorter that sends questions to the right desk.",
        learn("Which desk?", "<p>The library has two desks: <strong>Books</strong> for loans and titles, and <strong>Events</strong> for story time and clubs. A sorter could send each question to the right one.</p>"
              "<p>Our sorter sees two clues for each question: how much it is about books and how much it is about events. Here the clues are already worked out for you.</p>"),
        learn("Plan the test first", "<p>Keep some questions aside for testing. The sorter must not learn from them. Then the score tells you how it may cope with new questions.</p>"),
        quiz("Why keep the test questions out of training?", ["So the test is a fair check on new cases", "So the sorter has nothing to learn from", "So visitors cannot read the labels", "So the training takes a whole week"],
             "Testing on examples it already saw would make the score look too good."),
        task("Your turn: train the desk sorter", steps("Label all 6 questions.", "Press <strong>Train</strong>, then <strong>Test</strong>.", "Reach <strong>100%</strong>.", "Press <strong>Submit</strong>."),
             [check("used", "Labels all 6 questions", "Choose a desk for every question.", act="tag", min=6),
              check("used", "Trains and tests", "Press Train and then Test.", act="test"),
              check("accuracy", "Sends every test question to the right desk", "Check your labels, then Train and Test again.", min=100)],
             [tag(i, l) for i, l in QUEUE_LABELS] + [act("train"), act("test")], "Loans and titles go to Books. Clubs and story time go to Events.", ai=QUEUE,
             poor=[[tag(i, "Books desk" if l == "Events desk" else "Events desk") for i, l in QUEUE_LABELS] + [act("train"), act("test")]]),
        learn("A way out", "<p>Even a good sorter will sometimes be wrong. A good design lets a visitor say \"wrong desk\" and reach a person quickly.</p>",
              remember=["Train on labelled questions.", "Test with questions kept aside.", "Give people a way to reach a human."]),
    ),
    lesson("build-a-page-with-prompts", "Build a Page With Prompts", "Make a web page for the book club and improve it in three turns.",
        learn("Pages from words", "<p>A <strong>web page</strong> is what you see in a browser. Generative AI can write the code for a simple one from your request.</p>"
              "<p>Start simple. Then ask for one change at a time, and look at the result after each.</p>"),
        learn("One change at a time", "<p>Try these three turns. The page appears beside the chat or below it.</p>",
              code=["Make a web page about bees", "Make the background green", "Add a button that says Go"], ai={},
              cheat=cheat(("Make a web page about bees", "Start the page"), ("Make the background green", "Change one thing"))),
        quiz("Why ask for one change at a time?", ["It is easier to see what each change did", "A page can never have two changes", "The first change deletes the page", "Longer messages cannot be sent"],
             "If something goes wrong, you know which request caused it."),
        task("Your turn: the book club page", "<p>Theo needs a page for the book club.</p>"
             + steps("Ask for a <strong>web page about a library book club</strong>.", "Ask for a <strong>colour</strong> change.", "Ask for a <strong>button that says Join us</strong>.", "Press <strong>Submit</strong>."),
             [check("reply_kind", "Makes a web page", "Ask: Make a web page about a library book club.", part="page"),
              check("prompt_has", "Asks about the book club", "Name the book club in your first message.", pattern=r"\bbook club\b"),
              check("prompt_has", "Chooses a colour", "Ask for a colour, such as: Make the background green.", pattern=r"\b(red|orange|yellow|green|blue|purple|pink|black|white|grey|teal|navy)\b"),
              check("prompt_has", "Adds a button", "Ask: Add a button that says Join us.", pattern=r"\bbutton\b.*\bjoin\b"),
              check("turns", "Improves it over 3 messages", "Send one message for each step.", min=3)],
             ["Make a web page about a library book club", "Make the background green", "Add a button that says Join us"],
             "Send three short messages in the same chat.",
             poor=[["Make a web page about a library book club"], ["Make a web page about a library book club with a green background and a button that says Join us"]]),
        learn("Check before you share", "<p>A page can look finished and still have wrong facts or a button that does nothing. Read every word and test it. In this practice page, the button does not yet do anything.</p>"
              + real("Write a simple web page for a school book club, with a heading, three points and a button.", "Open it and read it all. Are any facts made up? Does it work on a small screen?")),
        learn("What you know now", "<p>You can guide a page towards what you want.</p>",
              remember=["Start simple, then change one thing.", "Look at the result after each turn.", "Read and test before you share."]),
    ),
    lesson("code-with-ai", "Code With AI: Ask, Read, Test, Fix", "Ask for code, then find and fix the bug in it.",
        learn("Four steps", "<p>AI can write code, but the code may have a <strong>bug</strong>, which is a mistake that makes it go wrong.</p><!--term-->"
              + steps("<strong>Ask</strong> for what you need.", "<strong>Read</strong> the code.", "<strong>Test</strong> it by running it.", "<strong>Fix</strong> it, then test again."),
              terms=[term("Bug", "A mistake in code.", "A list that loses its last item")],
              image=pic("s10-code-loop.svg", "Four steps in a loop: ask, read, test and fix.")),
        learn("Ask for code", "<p>This lesson gives Nibble a ready-written answer. Click <strong>Try it</strong> and send the request. Read the code before you move on.</p>",
              code=["Write Python code for 3 books"], ai=CODE_AI, cheat=cheat(("Write Python code for 3 books", "Say the language and the job"))),
        quiz("Code runs with no error message. What do you know?", ["It ran, but it may still do the wrong thing", "It is certainly correct in every way", "Nobody ever needs to test it again", "The computer has understood your aim"],
             "Compare the output with what you wanted."),
        task("Your turn: find the bug", "<p>This is the code Nibble gave. It should print <strong>three</strong> book names.</p>"
             + steps("Press <strong>Run</strong> and count the names.", "Read the <strong>for</strong> line. <strong>range(2)</strong> counts two numbers: 0 and 1.", "Change the number so that all three print.", "Run it again, then press <strong>Submit</strong>."),
             [check("code_has", "Still uses a loop", "Keep the for loop and fix it.", pattern=r"^\s*for .+:"),
              check("output_has", "Prints all three books", "The output should show Owl, Bee and Map. Look at the number inside range.", text=["Owl", "Bee", "Map"])],
             [ran(FIXED)], "How many names are in the list?", ai=py(BUG),
             poor=[[ran(BUG)]]),
        learn("What you know now", "<p>You are the checker, even when AI writes the code. Only run code you understand or an adult has checked.</p>",
              remember=["Ask, read, test, fix.", "No error does not mean correct.", "You are responsible for the code you use."]),
    ),
    lesson("section-10-quiz-and-project", "Section 10 Quiz and Project", "Check what you know, then build the library help bot.",
        quiz("What is a good first step for an AI project?", ["Name the problem and the user", "Buy the newest computer", "Collect everyone's addresses", "Skip the testing to save time"],
             "Start with who needs help and why."),
        quiz("What does if \"card\" in msg check?", ["Whether card appears in the message", "Whether the visitor owns a card", "Whether the message is very long", "Whether Python is switched on"],
             "It looks for those letters inside the text."),
        quiz("Which tool picks one item from a list by chance?", ["random.choice", "lower", "print", "else"],
             "random.choice picks one item."),
        quiz("AI gives you code. What should you do next?", ["Read it and test it", "Share it straight away", "Trust it if it is long", "Delete your own checks"],
             "Reading and testing find bugs."),
        quiz("A help bot cannot answer a question. What is the best design?", ["Point the visitor to a person", "Make up a likely answer", "Ask for the visitor's password", "Repeat the question forever"],
             "An honest way to reach a human is better than a guess."),
        task("Project: the library help bot", "<p>Finish the bot that will greet visitors. Fill the gaps, then add one rule of your own.</p>"
             + steps("In the <strong>elif</strong> line, look for the word <strong>club</strong>.", "Make its answer say the club is on <strong>Friday</strong>.", "Make the <strong>else</strong> answer send people to the <strong>desk</strong>.",
                     "In <strong>random.___</strong>, type <strong>choice</strong>.",
                     "Add another <strong>elif</strong> above else for <strong>card</strong>. Its answer needs the name <strong>Imani</strong>.",
                     "Add a last line: <strong>print(reply(\"Lost card\"))</strong>", "Press <strong>Run</strong>, then <strong>Submit</strong>."),
             [NO_GAPS,
              check("code_has", "Picks a greeting with random.choice", "Use random.choice(hi) to greet.", pattern=r"random\.choice\(\s*hi\s*\)"),
              check("code_has", "Has two elif rules", "Keep the club rule and add a card rule, both before else.", pattern=r"^\s*elif [\s\S]*^\s*elif "),
              check("output_has", "Answers opening and club questions", "The output needs We open at 9 and the word Friday.", text=["We open at 9", "Friday"]),
              check("output_has", "Sends other questions to the desk", "Put the word desk in the else answer.", text="desk"),
              check("output_has", "Helps with a lost card", "Add the card rule and the line that prints reply(\"Lost card\").", text="Imani")],
             [ran(HELP_DONE)], "Copy the two lines of an elif rule and change the word and the answer.", ai=py(HELP_START), project=True,
             poor=[[ran(HELP_START)], [ran([l.replace('elif "___"', 'elif "club"').replace('return "___"', 'return "Friday, desk"').replace("___", "choice") for l in HELP_START])]]),
        learn("You built it", "<p>The help bot is ready for the desk. Imani and Theo thank you.</p>"
              "<p>You can now explain AI, prompt it, check it and build with it. Finish the lesson to print your certificate.</p>"),
        certificate=True, certificate_text="and built a library help bot.",
    ),
]
if __name__ == "__main__":
    write(10, L)
