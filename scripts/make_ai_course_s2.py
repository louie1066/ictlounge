"""AI course, Section 2: Types of AI. See ai_course_lib.py."""
from ai_course_lib import *


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


def cards(title, boxes, *rows):
    return {"mode": "sort", "title": title, "boxes": boxes, "cards": [{"id": i, "text": t, "box": b} for i, t, b in rows]}


def add_rule(when, say):
    return act("addRule", when=when, say=say)


def tag(i, label):
    return act("tag", id=i, label=label)


def item(i, text, a, b, label=None):
    return {"id": i, "text": text, "features": [a, b], **({"label": label} if label else {})}


HOURS = {"mode": "rules", "rules": [{"when": "open, hours", "say": "We open at 9."}], "else": "Please ask at the desk."}
ONE = {"mode": "rules", "rules": [{"when": "open", "say": "We open at 9."}], "else": "Please ask at the desk."}

RETURNS = {"mode": "train", "labels": ["Book", "DVD"], "features": ["pages", "shine"],
           "items": [item("a", "A story book", 0.9, 0.2), item("b", "A film on disc", 0.0, 0.9), item("c", "A cookery book", 0.8, 0.4),
                     item("d", "A music disc", 0.0, 0.8), item("e", "A picture book", 0.6, 0.3), item("f", "A nature film disc", 0.0, 1.0)],
           "tests": [item("t1", "An atlas", 0.9, 0.3, "Book"), item("t2", "A cartoon disc", 0.0, 0.8, "DVD"),
                     item("t3", "A poem book", 0.7, 0.2, "Book"), item("t4", "A dance film disc", 0.0, 0.9, "DVD")]}
RETURN_LABELS = [("a", "Book"), ("b", "DVD"), ("c", "Book"), ("d", "DVD"), ("e", "Book"), ("f", "DVD")]

DAMAGE = {"mode": "train", "labels": ["Fine", "Damaged"], "features": ["torn pages", "stains"],
          "items": [item("a", "Clean, no tears", 0.0, 0.0, "Fine"), item("b", "Many stains, no tears", 0.0, 0.9, "Damaged"),
                    item("c", "Many torn pages, no stains", 0.9, 0.0, "Fine"), item("d", "Torn and stained", 0.8, 0.8),
                    item("e", "One tiny mark", 0.0, 0.1), item("f", "Half the pages torn", 0.7, 0.1),
                    item("g", "Almost like new", 0.1, 0.0, "Damaged")],
          "tests": [item("t1", "Like new", 0.0, 0.05, "Fine"), item("t2", "Ripped pages", 0.8, 0.0, "Damaged"),
                    item("t3", "Covered in juice", 0.1, 0.9, "Damaged"), item("t4", "A small crease", 0.15, 0.05, "Fine"),
                    item("t5", "Several torn pages", 0.6, 0.1, "Damaged")]}

WAYS = cards("Which way of learning?", ["Labelled examples", "No labels", "Reward"],
             ("spam", "Emails marked junk or not junk teach a filter", "Labelled examples"),
             ("group", "Software puts similar readers into groups that nobody named", "No labels"),
             ("maze", "A game robot gets points when it gets out of a maze", "Reward"),
             ("birds", "Photos with the bird's name on each one", "Labelled examples"),
             ("songs", "Software finds songs that sound alike, with no names given", "No labels"),
             ("walk", "A program learns a game by trying moves and winning points", "Reward"))

KINDS = cards("Makes new things, or sorts and predicts?", ["Makes something new", "Sorts or predicts"],
              ("story", "Writes a new story from a few words", "Makes something new"),
              ("junk", "Decides whether an email is junk", "Sorts or predicts"),
              ("art", "Draws a picture from your description", "Makes something new"),
              ("late", "Guesses how many minutes late a bus will be", "Sorts or predicts"),
              ("tune", "Composes a short new tune", "Makes something new"),
              ("leaf", "Names the plant in a photo of a leaf", "Sorts or predicts"))

JOBS = cards("Choose the type for each job", ["Written rules", "Learns from examples", "Generative AI"],
             ("fine", "Charge the same set fee for each day a book is late", "Written rules"),
             ("hand", "Read messy handwriting on request slips", "Learns from examples"),
             ("poster", "Draft a new poster message for story time", "Generative AI"),
             ("door", "Lock the book drop at 6 o'clock every day", "Written rules"),
             ("cover", "Spot a damaged book cover in a photo", "Learns from examples"),
             ("ideas", "Suggest new names for a reading club", "Generative AI"))

BOT = {"mode": "rules", "rules": [], "else": "Sorry, I do not understand."}

L = [
    lesson("rule-based", "Rule-Based AI", "Build a bot that follows IF and THEN rules to answer library questions.",
        learn("If this, then that", "<p>Theo gets the same question all day: \"When do you open?\" A simple bot could answer it.</p>"
              "<p>The bot follows a <strong>rule</strong>: <em>IF the message has the word open, THEN say \"We open at 9.\"</em></p>"
              "<p>A system that works from rules like this is called <strong>rule-based AI</strong>. People write every rule. The bot does not learn.</p><!--term-->",
              terms=[term("Rule-based AI", "AI that follows IF and THEN rules written by people.", "A phone menu that says press 1 for opening times")],
              image=pic("s2-rules-2.svg", "A rule bot checks a message. If it has the word open, the bot says it opens at 9. If not, it says please ask at the desk.")),
        learn("What the ELSE line does", "<p>What if no rule fits? The bot needs a spare answer. This is the <strong>ELSE</strong> answer.</p>"
              "<p>The bot checks its rules from the top. The first rule that fits answers. A comma in a rule means \"or\", so <em>open, hours</em> matches either word.</p>"
              "<p>Tap a message to pick it, then send it. Try them all.</p>",
              code=["When do you open?", "What are your hours?", "Can I bring my dog?"], ai=HOURS,
              cheat=cheat(("IF: open, hours", "Either word sets off the rule"), ("ELSE", "Used when no rule fits"))),
        quiz("A rule says: IF the message has the word card, THEN say Ask Imani. What does the bot do with \"Where is the toilet?\"",
             ["It uses the ELSE answer", "It says Ask Imani", "It writes a new rule", "It guesses where the toilet is"],
             "The word card is not there, so no rule fits. The bot uses its ELSE answer."),
        fill("Finish the sentences about rule bots.", ["IF a rule [[fits]],", "THEN use its [[answer]].", "[[ELSE]] use the spare one."], ["learns", "photo"],
             "A rule has an IF part and a THEN part. ELSE covers everything else."),
        task("Your turn: build the opening bot", "<p>Make a bot for the Help Desk. Type each rule in the two boxes and press <strong>Add rule</strong>.</p>"
             + steps("Add a rule. IF: <strong>open, hours</strong>. THEN: <strong>We open at 9.</strong>", "Add a rule. IF: <strong>card</strong>. THEN: <strong>Ask Imani for a new card.</strong>",
                     "Set the ELSE answer to <strong>Please ask at the desk.</strong> and press <strong>Save</strong>.", "Send your bot a message, then press <strong>Submit</strong>."),
             [check("used", "Has at least 2 rules added", "Add both rules with the Add rule button.", act="addRule", min=2),
              check("rules", "Answers opening questions with 9", "Add the rule for open, hours. Its answer needs the number 9.", tests=[{"in": "When do you open?", "has": "9"}, {"in": "What are your hours?", "has": "9"}]),
              check("rules", "Helps with a lost card", "Add the rule for card. Its answer needs the name Imani.", tests=[{"in": "I lost my card", "has": "Imani"}]),
              check("rules", "Sends other questions to the desk", "Set the ELSE answer to: Please ask at the desk.", tests=[{"in": "xyz", "has": "desk"}]),
              check("turns", "Is tested with a message", "Send your bot at least one message.", min=1)],
             [add_rule("open, hours", "We open at 9."), add_rule("card", "Ask Imani for a new card."), act("setElse", say="Please ask at the desk."), "When do you open?"],
             "Put open, hours in the IF box, with the comma. Then send: When do you open?", ai=BOT,
             poor=[[add_rule("open", "We open at 9."), "When do you open?"],
                   [act("setElse", say="9 Imani desk"), "hello"]]),
        learn("What you know now", "<p>Your bot is working at the desk. Next, visitors will try to puzzle it.</p>",
              remember=["Rule-based AI follows IF and THEN rules.", "People write the rules; the bot does not learn.", "The ELSE answer covers what no rule fits."]),
    ),
    lesson("rule-based-pros-cons", "Where Rules Work and Where They Break", "See why rule bots are clear and predictable, and why new words trip them up.",
        learn("The good side", "<p>Rule bots have real strengths:</p>" + bullets("<strong>Clear:</strong> you can read every rule and see why it answered.", "<strong>Predictable:</strong> the same message gets the same answer every time.", "<strong>Cheap to run:</strong> they need no huge set of examples.")),
        learn("The weak side", "<p>A rule bot only spots the words in its rules. This bot has one rule, for the word <strong>open</strong>.</p>"
              + chat("Are you open today?", "What are your hours?", **ONE)
              + "<p>The second visitor meant the same thing, but used another word. The bot missed it.</p>"),
        quiz("Why did the bot miss \"What are your hours?\"", ["No rule has the word hours", "The bot was feeling tired", "Questions always break bots", "The message was too polite"],
             "The bot matches words. It does not understand what you mean."),
        learn("Test with odd messages", "<p>Good builders try to break their own bots. Try words the rule does not have.</p>",
              code=["Are you open?", "Are you opening today?", "Can I come at 10?"], ai=ONE,
              cheat=cheat(("Are you opening today?", "Test a different form of a word"))),
        task("Your turn: fix the gaps", "<p>Visitors use more words than one. This bot already answers <strong>open</strong>. Add two new rules.</p>"
             + steps("IF: <strong>hours, opening</strong>. THEN: <strong>We open at 9.</strong>", "IF: <strong>close</strong>. THEN: <strong>We close at 5.</strong>",
                     "Test with two messages of your own.", "Press <strong>Submit</strong>."),
             [check("rules", "Answers hours and opening", "Add a rule for hours, opening. Its answer needs the number 9.", tests=[{"in": "What are your hours?", "has": "9"}, {"in": "Opening time please", "has": "9"}]),
              check("rules", "Answers when you close", "Add a rule for close. Its answer needs the number 5.", tests=[{"in": "When do you close?", "has": "5"}]),
              check("turns", "Is tested with 2 messages", "Send your bot two messages.", min=2)],
             [add_rule("hours, opening", "We open at 9."), add_rule("close", "We close at 5."), "What are your hours?", "When do you close?"],
             "Use a comma between hours and opening. Then send two questions.", ai=ONE,
             poor=[[add_rule("hours", "We open at 9."), "What are your hours?", "When do you close?"]]),
        learn("What you know now", "<p>Rules are great for a few set questions. For messy things, such as photos or new wording, we need another way.</p>",
              remember=["Rule bots are clear and predictable.", "They break when people use words the rules do not have.", "Test a bot with messages you did not plan for."]),
    ),
    lesson("data-driven", "AI That Learns From Examples", "Label examples, train a sorter and test it on new items.",
        learn("Show, do not tell", "<p>Returned items pile up on the desk: books and DVDs. Writing a rule for every one would take ages.</p>"
              "<p>Instead, we show the software <strong>examples</strong> and tell it what each one is. The word we give an example is its <strong>label</strong>.</p><!--term-->"
              "<p>Software that learns like this is <strong>data-driven AI</strong>. <strong>Data</strong> means facts that a computer can use.</p><!--term-->",
              terms=[term("Label", "The name you give an example so software can learn from it.", "Book"),
                     term("Data-driven AI", "AI that learns patterns from examples.", "A junk mail filter")]),
        learn("Train, then test", "<p>There are three steps.</p>" + steps("<strong>Label</strong> the examples.", "<strong>Train:</strong> the software looks for what each group has in common.", "<strong>Test:</strong> give it items it has not seen, and count how many it gets right.")
              + "<p>Our sorter looks at two clues for each item, on a scale from 0 to 10: how many <strong>pages</strong> it has and how much it <strong>shines</strong>.</p>"),
        quiz("Why do we test with items the sorter has not seen?", ["To check it works on new things", "To make the sorter run much faster", "To give every item a second label", "To delete the examples it learned"],
             "Real items will be new to it. A test on new items shows whether it learned a useful pattern."),
        task("Your turn: train the sorter", "<p>Teach the sorter to tell a <strong>Book</strong> from a <strong>DVD</strong>.</p>"
             + steps("Give all 6 examples a label.", "Press <strong>Train</strong>.", "Press <strong>Test</strong> and read the results.", "Press <strong>Submit</strong>."),
             [check("used", "Labels all 6 examples", "Choose Book or DVD for every example.", act="tag", min=6),
              check("used", "Trains the sorter", "Press Train.", act="train"),
              check("used", "Tests the sorter", "Press Test.", act="test"),
              check("accuracy", "Gets every test item right", "Some test items were wrong. Check your labels, then Train and Test again.", min=100)],
             [tag(i, l) for i, l in RETURN_LABELS] + [act("train"), act("test")],
             "Discs shine a lot and have no pages. Books have many pages.", ai=RETURNS,
             poor=[[tag(i, "Book" if l == "DVD" else "DVD") for i, l in RETURN_LABELS] + [act("train"), act("test")]]),
        learn("What you know now", "<p>You did not write a single rule. The sorter found the pattern in your examples.</p>",
              remember=["Data-driven AI learns from labelled examples.", "Train first, then test on new items.", "The results depend on the examples."]),
    ),
    lesson("training-data", "Good and Bad Training Data", "Find wrong labels, add missing kinds of example and raise the score.",
        learn("The examples are everything", "<p>The examples a sorter learns from are its <strong>training data</strong>. It cannot know what you meant. It only copies the pattern in the data.</p><!--term-->"
              + table(["Problem in the data", "What happens"], ["Too few examples", "The pattern is weak."], ["Wrong labels", "It learns the wrong thing."], ["A kind of item is missing", "It fails on that kind."]),
              terms=[term("Training data", "The examples that software learns from.", "Photos with labels")]),
        learn("Accuracy", "<p>How good is a sorter? Count the test items it got right. The share that is right is its <strong>accuracy</strong>.</p><!--term-->"
              "<p>If it gets 4 out of 5 right, the accuracy is 80%. A high score on a small test is a good sign, but not proof.</p>",
              terms=[term("Accuracy", "How often the answers are right, often shown as a percentage.", "4 right out of 5 is 80%")]),
        quiz("A sorter only saw damaged books with stains. What will it probably miss?", ["Books with torn pages", "Books with many stains", "Books covered in juice", "Books it was trained on"],
             "It never saw a torn book marked as damaged, so it has no pattern for tears."),
        fill("Complete Imani's note.", ["It learns from [[data]].", "Bad [[labels]] mislead it.", "[[Accuracy]] is the score."], ["rules", "speed"],
             "Good data with correct labels gives a better sorter. Accuracy is how you measure it."),
        task("Your turn: repair the data", "<p>Someone trained a sorter to spot damaged books, but labelled some badly. Fix it.</p>"
             + steps("Press <strong>Train</strong> and <strong>Test</strong> to see how it does now.", "Read every example. Change the wrong labels.", "Label the examples that have no label.",
                     "Train and test again. Reach <strong>100%</strong>.", "Press <strong>Submit</strong>."),
             [check("used", "Changes or adds labels", "Fix the two wrong labels and label the three empty ones.", act="tag", min=5),
              check("used", "Tests the sorter", "Press Train, then Test.", act="test"),
              check("accuracy", "Reaches 100%", "Not 100% yet. A book with many torn pages is Damaged. An almost new book is Fine. Train and Test again.", min=100)],
             [tag("c", "Damaged"), tag("g", "Fine"), tag("d", "Damaged"), tag("e", "Fine"), tag("f", "Damaged"), act("train"), act("test")],
             "Two labels are wrong. Look at the books with torn pages and the one that is almost new.", ai=DAMAGE,
             poor=[[act("train"), act("test")]]),
        learn("What you know now", "<p>The sorter is now far more useful. The software did not change. The data did.</p>",
              remember=["Training data needs correct labels.", "Include every kind of case you care about.", "Accuracy is the share of answers that are right."]),
    ),
    lesson("ways-to-learn", "Three Ways to Learn", "Compare learning with labels, without labels and by reward.",
        learn("With labels", "<p>You labelled books and DVDs. Learning from labelled examples is called <strong>supervised learning</strong>.</p><!--term-->"
              "<p>It is like practising with an answer sheet beside you.</p>",
              terms=[term("Supervised learning", "Learning from examples that have the right answer on them.", "Photos labelled cat or dog")],
              image=pic("s2-three-ways-2.svg", "Three ways to learn: from labelled examples, by finding groups without labels and by earning rewards for good moves.")),
        learn("Without labels", "<p>Sometimes nobody has labelled anything. The software looks for things that are alike and puts them into groups. This is <strong>unsupervised learning</strong>.</p><!--term-->",
              terms=[term("Unsupervised learning", "Finding groups or patterns in data that has no labels.", "Grouping readers with similar tastes")]),
        learn("By reward", "<p>A program can also try something, see what happens and get a <strong>reward</strong>, such as points. It then does more of what earned points. This is <strong>reinforcement learning</strong>.</p><!--term-->",
              terms=[term("Reinforcement learning", "Learning by trying actions and getting rewards.", "A program learning a game")]),
        quiz("A program plays a game many times and keeps the moves that earn points. Which way of learning is this?", ["Reinforcement learning", "Supervised learning", "Unsupervised learning", "Rule writing"],
             "The points are the reward. Nobody labels each move in advance."),
        quiz("Theo gives software a list of loans with no labels and asks it to find groups. Which way is this?", ["Unsupervised learning", "Supervised learning", "Reinforcement learning", "Rule writing"],
             "There are no right answers in the data. The software looks for things that are alike."),
        task("Your turn: match the way", "<p>Put each card in the right box, then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Ask: are there labels? Are there points to earn?")],
             put(WAYS), "Names on examples mean labels. Points mean reward. No names given means no labels.", ai=WAYS),
        learn("What you know now", "<p>Some real products mix these ways.</p>",
              remember=["Supervised learning uses labelled examples.", "Unsupervised learning finds groups without labels.", "Reinforcement learning uses rewards."]),
    ),
    lesson("neural-networks", "Neural Networks", "Get a simple picture of the layers inside much of today's AI.",
        learn("Many small steps", "<p>Much of today's AI is built from a <strong>neural network</strong>. It is made of lots of tiny parts that each do a small sum.</p><!--term-->"
              "<p>The parts are joined in <strong>layers</strong>. Information goes in at one end, passes through the layers and comes out as an answer.</p>"
              "<p>The idea was loosely inspired by brain cells, but a neural network is not a brain.</p>",
              terms=[term("Neural network", "Software made of many linked sums, arranged in layers.", "Used to recognise faces")],
              image=pic("s2-network-2.svg", "A neural network with an input layer, two middle layers and an output layer that says whether the picture is a cat or a dog.")),
        learn("How it learns", "<p>Each link has a number that says how strongly one part affects the next.</p>"
              "<p>At first the numbers are poor, so the answers are poor. Training shows many examples. After mistakes, the numbers are nudged a little. After a great many nudges, the answers get much better.</p>"),
        quiz("What changes while a neural network is trained?", ["The numbers on its links", "The size of the computer screen", "The words on your keyboard", "The colour of the examples"],
             "Training adjusts the numbers, a little at a time, so the answers improve."),
        learn("Deep learning", "<p>A network with many layers is called <strong>deep</strong>. Training such a network is <strong>deep learning</strong>.</p><!--term-->"
              "<p>Deep learning helps with speech, photos and writing. It often needs a lot of data and computer power. It can also be hard to say exactly why it gave an answer.</p>",
              terms=[term("Deep learning", "Machine learning that uses neural networks with many layers.", "Turning speech into text")]),
        fill("Label Theo's poster.", ["It is built in [[layers]].", "Training tunes [[numbers]].", "Many layers: [[deep]]."], ["wheels", "flat"],
             "Layers pass information along, training changes numbers and many layers make it deep."),
        quiz("Which is a fair thing to say about a neural network?", ["It is loosely inspired by the brain", "It is an exact copy of a human brain", "It thinks and feels just as you do", "It never needs any examples"],
             "It borrows one idea from the brain. It is not a brain."),
        learn("What you know now", "<p>You do not need the maths to understand the main idea.</p>",
              remember=["A neural network is layers of linked sums.", "Training nudges numbers after mistakes.", "Deep learning uses many layers."]),
    ),
    lesson("generative-or-not", "Generative or Not?", "Tell AI that makes new things apart from AI that sorts and predicts.",
        learn("Sort and predict", "<p>Some AI chooses between answers or guesses a number. It might say <em>junk</em> or <em>not junk</em>, or guess that a bus will be 6 minutes late.</p>"),
        learn("Make something new", "<p><strong>Generative AI</strong> makes new content, such as text, pictures or sound.</p><!--term-->"
              + chat("Tell me about the moon in 2 points")
              + "<p>Nibble is only a practice AI, but its reply shows the idea: you ask, and something new is put together.</p>",
              terms=[term("Generative AI", "AI that creates new text, pictures, sound or other content.", "Drawing a picture from words")],
              image=pic("s2-sort-or-make-2.svg", "One kind of AI takes an email and sorts it as junk or not junk. Generative AI takes a short request and makes a new story.")),
        learn("Often mixed", "<p>Many products join several kinds of AI, and ordinary rules too. These are sometimes called <strong>hybrid systems</strong>.</p><!--term-->"
              "<p>A voice helper might use one part to turn your speech into text, another to work out what you want, and simple rules to set an alarm.</p>",
              terms=[term("Hybrid system", "A system that joins more than one kind of AI or rules.", "A voice helper")]),
        quiz("A chat app checks each message with safety rules and then writes a reply. What is this?", ["A hybrid system", "A plain lamp timer", "A pair of scissors", "A paper form"],
             "It joins rules with a part that writes. That makes it hybrid."),
        task("Your turn: sort the jobs", "<p>Which jobs make something new? Put each card in a box, then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Is a new story, picture or tune being made, or is something being named or guessed?")],
             put(KINDS), "Writing, drawing and composing make new things. Deciding, naming and guessing do not.", ai=KINDS),
        learn("Real AI box", "<p>You can ask a real AI about this too.</p>" + real("Give 3 examples of AI that sorts and 3 of AI that creates.", "Is each example in the right group? Do you agree with all of them?")),
        learn("What you know now", "<p>You can now say what kind of job an AI is doing.</p>",
              remember=["Some AI sorts or predicts.", "Generative AI makes new content.", "Many products mix types."]),
    ),
    lesson("choose-the-type", "Choose the Right Type", "Weigh the good and bad points of each kind and pick one for each job.",
        learn("Good points and bad points", "<p>No kind of AI is best for everything.</p>"
              + table(["Type", "Good point", "Weak point"],
                      ["Written rules", "Clear and predictable", "Misses anything not planned"],
                      ["Learns from examples", "Copes with messy things", "Needs good data"],
                      ["Generative AI", "Makes new drafts and ideas", "Can make things up"])),
        learn("Three questions", "<p>Before choosing, ask:</p>" + steps("Can I write the steps as short rules? Then use rules.", "Do I have many examples of a messy job? Then learn from examples.", "Do I need a new draft or idea? Then try generative AI, and check it.")),
        quiz("A job must give the same answer every time, and everyone must see why. What suits it?", ["Written rules", "Generative AI", "Learning by reward", "A lucky guess"],
             "Rules can be read and checked, and they behave the same way every time."),
        quiz("What is one risk of using generative AI for library facts?", ["It can make things up", "It can only count to ten", "It never writes sentences", "It cannot use any words"],
             "Its writing can sound sure and still be wrong, so a person should check it."),
        task("Your turn: pick for the job", "<p>Imani has six jobs. Choose the best type for each one, then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Set times and fees suit rules. Messy pictures suit examples. New wording suits generative AI.")],
             put(JOBS), "Ask the three questions from the lesson for each card.", ai=JOBS),
        learn("What you know now", "<p>You can now give Imani good advice.</p>",
              remember=["Pick the type that fits the job.", "Simple jobs may need only simple rules.", "Check what any AI produces."]),
    ),
    lesson("section-2-quiz-and-project", "Section 2 Quiz and Project", "Check what you know, then build a three-topic help bot.",
        quiz("Who writes the rules in rule-based AI?", ["People write them", "The bot invents them", "The rules grow from photos", "The visitor's phone does"],
             "A rule bot does not learn. People type in every rule."),
        quiz("What is a label?", ["The name given to an example", "A sticker on the computer", "The speed of the program", "A rule with no THEN part"],
             "Labels tell the software what each example is."),
        quiz("A sorter learned from labelled examples. What is that called?", ["Supervised learning", "Unsupervised learning", "Reinforcement learning", "Rule-based AI"],
             "The labels act as the right answers."),
        quiz("What is deep learning?", ["Learning with many layers in a network", "Learning from one very long rule", "Reading a book very carefully", "Saving files deep in a folder"],
             "Deep means the neural network has many layers."),
        quiz("Which of these is generative AI doing?", ["Writing a new poster message", "Marking an email as junk", "Guessing a bus delay", "Naming a bird in a photo"],
             "Writing something new is generative. The others sort or predict."),
        task("Project: the three-topic bot", "<p>Imani and Theo want a bot for the front door. Build it from nothing.</p>"
             + steps("IF: <strong>open, hours</strong>. THEN say when you open: <strong>9</strong>.",
                     "IF: <strong>story</strong>. THEN say story time is on <strong>Saturday</strong>.",
                     "IF: <strong>card</strong>. THEN say to ask <strong>Imani</strong>.",
                     "Set the ELSE answer. Use the word <strong>desk</strong>.",
                     "Test it with 3 messages, then press <strong>Submit</strong>."),
             [check("used", "Has at least 3 rules added", "Add all three rules.", act="addRule", min=3),
              check("rules", "Answers about opening", "The open, hours rule needs the number 9 in its answer.", tests=[{"in": "When do you open?", "has": "9"}, {"in": "Your hours please", "has": "9"}]),
              check("rules", "Answers about story time", "The story rule needs the word Saturday in its answer.", tests=[{"in": "Is there a story time?", "has": "Saturday"}]),
              check("rules", "Answers about cards", "The card rule needs the name Imani in its answer.", tests=[{"in": "I need a card", "has": "Imani"}]),
              check("rules", "Has a useful ELSE answer", "The ELSE answer needs the word desk.", tests=[{"in": "xyz", "has": "desk"}]),
              check("turns", "Is tested with 3 messages", "Send three messages to your bot.", min=3)],
             [add_rule("open, hours", "We open at 9."), add_rule("story", "Story time is on Saturday."), add_rule("card", "Please ask Imani."),
              act("setElse", say="Please ask at the desk."), "When do you open?", "Is there a story time?", "Can I park here?"],
             "Add the three rules one at a time. Remember to press Save after typing the ELSE answer.", ai=BOT, project=True,
             poor=[[add_rule("open, hours", "We open at 9."), "When do you open?", "hello", "bye"]]),
        learn("A good day at the desk", "<p>Your bot answers the front door. In Section 3 you will find out how generative AI puts words together.</p>"),
    ),
]
if __name__ == "__main__":
    write(2, L)
