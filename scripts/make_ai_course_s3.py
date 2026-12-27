"""AI course, Section 3: How Generative AI Works. See ai_course_lib.py."""
from ai_course_lib import *

STORY = ["the library cat sleeps on", "the chair. the library cat", "sits on the desk. the", "library dog sleeps on the mat."]
STORY_AI = {"mode": "next", "text": " ".join(STORY), "begin": "the"}
DICE = ["the cat sat. the cat ran.", "the cat slept. the dog ran.", "the dog sat. the mouse hid."]
DICE_AI = {"mode": "next", "text": " ".join(DICE), "begin": "the"}
WARM_AI = {**STORY_AI, "temp": 1}


def spot(title, prompt, *rows, **more):
    return {"mode": "spot", "title": title, "prompt": prompt,
            "sentences": [{"text": t, "bad": b, "why": w} for t, b, w in rows], **more}


def flags(ai):
    return [act("flag", i=i) for i, s in enumerate(ai["sentences"]) if s["bad"]]


BEES = spot("Find the three to distrust", "Tell me about honey bees.",
            ("A honey bee colony usually has one queen.", False, "The fact card agrees."),
            ("Honey bees sleep all summer and work only in winter.", True, "Invented. The fact card says they are busy in warm months."),
            ("Worker honey bees are female.", False, "The fact card agrees."),
            ("The book The Queen's Secret Diary by Dr B. Buzzwell proves this.", True, "Invented. The library catalogue has no such book or author."),
            ("Honey bees dance to show others where to find food.", False, "The fact card agrees."),
            ("Read more at www.bee-truths.example/summer.", True, "Invented. Imani tried the link and there is no such page."))

MOON = spot("Check the reply about the Moon", "Tell me about the Moon.",
            ("The Moon travels around the Earth.", False, "The fact card agrees."),
            ("It shines because it makes its own light.", True, "Wrong. It reflects light from the Sun."),
            ("People first walked on it in 1969.", False, "The fact card agrees."),
            ("It is larger than the Earth.", True, "Wrong. The Moon is much smaller than the Earth."),
            answer="Write one correct sentence about where the Moon's light comes from.")

SLEEP = spot("Check the reply about sleep", "How much sleep do teenagers need?",
             ("Sleep helps your brain and body to work well.", False, "The fact card agrees."),
             ("Teenagers need only 2 hours of sleep a night.", True, "Wrong. The fact card says 8 to 10 hours."),
             ("A regular bedtime can help you sleep.", False, "The fact card agrees."),
             ("Professor Nod of Pillow University says nobody needs sleep on Mondays.", True, "Invented. There is no reason to believe it, and no source to check."),
             ("Full proof is at www.no-more-sleep.example.", True, "Invented. The link does not open."),
             answer="Tell a visitor how many hours a teenager is advised to sleep.")

L = [
    lesson("what-is-generative", "What Is Generative AI?", "See the kinds of thing AI can make, and try some with Nibble.",
        learn("AI that makes things", "<p>Theo needs a story, a drawing and a short tune for story time. <strong>Generative AI</strong> can help, because it makes new content.</p><!--term-->"
              + table(["It can make", "For example"], ["Text", "A story or a summary"], ["Pictures", "A poster drawing"], ["Sound and video", "A tune or a short clip"], ["Code", "Steps for a computer to follow"]),
              terms=[term("Generative AI", "AI that creates new content.", "A story written from one request")]),
        learn("Ask and it makes", "<p>Here is a request and Nibble's reply.</p>" + chat("Write a story about the Moon")
              + "<p>Nibble builds its reply from rules and ready-written pieces. A real generative AI learned patterns from a huge amount of examples. Both make something from your request.</p>"),
        learn("Models and training", "<p>The part of an AI that does the work is called a <strong>model</strong>.</p><!--term-->"
              "<p>A model is made by <strong>training</strong>. A computer goes through many examples and adjusts the model until it gets better.</p><!--term-->"
              "<p>An app is not the same as a model. The app is the screen you type into. The model behind it writes the reply.</p>",
              terms=[term("Model", "The part of an AI that turns input into output.", "A chat app sends your words to a model"),
                     term("Training", "Teaching a model with many examples.", "Showing it huge amounts of text")]),
        quiz("Which of these is generative AI doing?", ["Drawing a new picture from your words", "Counting the books on a shelf", "Unlocking a door with a key", "Showing a photo you took"],
             "It makes something new. Counting or showing does not."),
        learn("Try three kinds", "<p>Ask for words, a picture and a tune.</p>",
              code=["Write a story about bees", "Draw a cat on a beach", "Play a happy tune"], ai={},
              cheat=cheat(("Write a story about bees", "Ask for new text"), ("Draw a cat on a beach", "Ask for a picture"), ("Play a happy tune", "Ask for sound"))),
        task("Your turn: story time pack", "<p>Make two things for Theo.</p>" + steps("Ask Nibble to <strong>draw</strong> something, such as a dog in a forest.", "Ask Nibble to <strong>play</strong> a tune.", "Press <strong>Submit</strong>."),
             [check("reply_kind", "Gets a picture", "Ask: Draw a dog in a forest.", part="image"),
              check("reply_kind", "Gets a tune", "Ask: Play a happy tune.", part="sound")],
             ["Draw a dog in a forest", "Play a calm tune"], "Start one message with Draw and another with Play.",
             poor=[["Draw a dog in a forest"], ["Play a happy tune"]]),
        learn("Chatbots and agents", "<p>A <strong>chatbot</strong> replies to your messages.</p><!--term-->"
              "<p>An <strong>AI agent</strong> goes further. You give it a goal. It plans the steps, uses tools such as search or a calendar, and checks how it is getting on.</p><!--term-->"
              "<p>An agent can make mistakes while it acts. Give it only what it needs. A person should approve anything that sends, buys or deletes. Nibble is a chatbot, not an agent.</p>",
              terms=[term("Chatbot", "A program you talk to by sending messages.", "You ask, it answers"),
                     term("AI agent", "AI that takes several steps and uses tools to reach a goal.", "Find free dates, then draft an invite")]),
        quiz("Which job needs an agent, not just a chatbot?", ["Checking a calendar, then booking a room", "Explaining what a tide is", "Writing a short poem about rain", "Suggesting a title for a story"],
             "Booking means using tools and taking steps. The others are single replies."),
        learn("What you know now", "<p>Theo has a start. Next, you will see how text gets written, one piece at a time.</p>",
              remember=["Generative AI makes new content.", "It can make text, pictures, sound, video and code.", "An agent takes steps, not just replies.", "Its work still needs checking."]),
    ),
    lesson("next-word", "Guess the Next Word", "Build sentences one word at a time with a tiny word model.",
        learn("What comes next?", "<p>Finish this: <em>Once upon a ...</em> You probably thought \"time\". You have seen that pattern many times.</p>"
              "<p>A <strong>language model</strong> does something like this. It works out which words are likely to come next, adds one and repeats.</p><!--term-->"
              "<p>A very big one is called a <strong>large language model</strong>. Many chat apps use one.</p><!--term-->",
              terms=[term("Language model", "Software that has learned which words tend to follow others.", "Suggests the next word as you type"),
                     term("Large language model (LLM)", "A very big language model trained on huge amounts of text.", "The model behind a chat app")]),
        learn("A tiny model", "<p>Our <strong>next-word maker</strong> learned from only the few words below. It simply counts which word followed which.</p>"
              "<p>A real model is far bigger and looks at much more than the last word. Click <strong>Try it</strong>, then press <strong>Add next word</strong> a few times.</p>",
              code=STORY, ai=STORY_AI, unknown_ok=True,
              cheat=cheat(("Add next word", "The model chooses a word"), ("Tap a word", "You choose the word"))),
        quiz("Our tiny model only saw \"sleeps on\" in its text. What is likely after \"sleeps\"?", ["on", "under", "banana", "Tuesday"],
             "It can only use what it counted. In its text, on always followed sleeps."),
        fill("Complete the idea.", ["It adds one [[word]],", "then [[repeats]] the step.", "It learned from [[text]]."], ["picture", "stops"],
             "A language model predicts a piece, adds it and does the same again."),
        task("Your turn: write a sentence", "<p>Build your own sentence with the next-word maker.</p>"
             + steps("Tap a word in the list to add it. Do this at least twice.", "Press <strong>Add next word</strong> or <strong>Write 10 words</strong> until the sentence is at least 6 words longer.", "Press <strong>Submit</strong>."),
             [check("used", "Chooses 2 words yourself", "Tap two words in the list of chances.", act="pick", min=2),
              check("wrote", "Adds at least 6 words", "Add more words with the buttons.", min=6)],
             [act("pick", word="library"), act("pick", word="cat"), act("write", n=10)], "The words with bars are the ones you can tap.", ai=STORY_AI,
             poor=[[act("write", n=10)]]),
        learn("What you know now", "<p>Writing word by word can make smooth sentences. Smooth does not mean true.</p>",
              remember=["A language model predicts what comes next.", "It adds a piece, then repeats.", "Our tiny model only counts pairs of words."]),
    ),
    lesson("probability", "Chances and Probability", "Read the chance bars and compare them with rolling a dice.",
        learn("A chance for each word", "<p>The model gives each possible next word a <strong>probability</strong>. This says how likely it is, often as a percentage.</p><!--term-->"
              "<p>Look at this short text: <em>the cat sat. the cat ran. the cat slept. the dog ran. the dog sat. the mouse hid.</em></p>"
              "<p>After <strong>the</strong> comes cat 3 times, dog 2 times and mouse once.</p>",
              terms=[term("Probability", "How likely something is to happen.", "A coin landing heads: 50%")]),
        learn("Like a dice", "<p>Picture a dice with 3 faces marked cat, 2 marked dog and 1 marked mouse. Roll it to choose the next word.</p>"
              + table(["Word", "Faces", "Chance"], ["cat", "3 of 6", "50%"], ["dog", "2 of 6", "33%"], ["mouse", "1 of 6", "17%"])
              + "<p>Cat is the <strong>most likely</strong>, but dog and mouse can still come up.</p>",
              image=pic("s3-dice.svg", "After the word the: cat has a 50% chance, dog 33% and mouse 17%, like a dice with three cat faces, two dog faces and one mouse face.")),
        quiz("A word has a 50% chance. What does that mean?", ["It should come up about half the time", "It will come up every single time", "It can never be chosen", "It is half spelled correctly"],
             "50% means half. Over many tries you would expect about half, though not exactly."),
        learn("See the bars", "<p>Click <strong>Try it</strong>. Compare the bars with the table.</p>",
              code=DICE, ai=DICE_AI, unknown_ok=True, cheat=cheat(("Longest bar", "The most likely next word"))),
        task("Your turn: likely and unlikely", "<p>Choose two different endings.</p>"
             + steps("Tap the <strong>most likely</strong> word after \"the\".", "Press <strong>Clear sentence</strong>.", "Tap the <strong>least likely</strong> word after \"the\".", "Press <strong>Submit</strong>."),
             [check("used", "Picks the most likely word", "Tap the word with the longest bar after the.", act="pick", data={"word": "cat"}),
              check("used", "Picks the least likely word", "Clear the sentence, then tap the word with the shortest bar.", act="pick", data={"word": "mouse"})],
             [act("pick", word="cat"), act("reset"), act("pick", word="mouse")], "Look at the percentages beside each word.", ai=DICE_AI,
             poor=[[act("pick", word="cat")], [act("pick", word="dog")]]),
        learn("What you know now", "<p>The same start can lead to different sentences.</p>",
              remember=["Each next word has a probability.", "The most likely word is not always chosen.", "That is one reason replies can differ."]),
    ),
    lesson("temperature", "Temperature: Safe or Surprising", "Turn the temperature down and up and see how the writing changes.",
        learn("A dial for surprise", "<p>Many language models have a setting called <strong>temperature</strong>. It changes how boldly the next word is picked.</p><!--term-->"
              + table(["Temperature", "What you get", "Good for"], ["Low", "Likely words, much the same each time", "Facts, instructions"], ["High", "More surprising words", "Story ideas, silly names"])
              + "<p>Low temperature does not make an answer true. It only makes it more predictable.</p>",
              terms=[term("Temperature", "A setting that controls how surprising a model's word choices are.", "0 always picks the top word here")],
              image=pic("s3-temperature.svg", "A temperature scale: low is like a thermometer near zero with the same answer each time, high gives many different words.")),
        learn("Hidden in many apps", "<p>Many chat apps do not show this setting. The people who build the app choose it. You can still ask for \"a plain answer\" or \"surprising ideas\".</p>"
              "<p>Click <strong>Try it</strong> and move the slider. Watch the bars change.</p>",
              code=STORY, ai=WARM_AI, unknown_ok=True, cheat=cheat(("Temperature 0", "Safe and the same"), ("Temperature 2", "More surprising"))),
        quiz("Which job suits a low temperature best?", ["Giving the library opening hours", "Inventing silly monster names", "Finding odd ideas for a story", "Writing many different slogans"],
             "Opening hours should not change from one reply to the next."),
        task("Your turn: cold, then hot", "<p>Compare the two ends of the slider.</p>"
             + steps("Slide the temperature all the way down to <strong>0</strong>.", "Press <strong>Write 10 words</strong>.", "Slide it all the way up to <strong>2</strong>.", "Press <strong>Write 10 words</strong> again.", "Press <strong>Submit</strong>."),
             [check("used", "Sets the temperature to 0", "Move the slider to the far left.", act="temp", data={"value": 0}),
              check("used", "Sets the temperature to 2", "Move the slider to the far right.", act="temp", data={"value": 2}),
              check("used", "Writes at each setting", "Press Write 10 words twice.", act="write", min=2)],
             [act("temp", value=0), act("write", n=10), act("temp", value=2), act("write", n=10)], "0 is the left end of the slider. 2 is the right end.", ai=STORY_AI,
             poor=[[act("write", n=10), act("write", n=10)], [act("temp", value=0), act("write", n=10)]]),
        learn("What you know now", "<p>You can explain why one reply is plain and another is odd.</p>",
              remember=["Low temperature: safe and much the same.", "High temperature: more surprising.", "Temperature does not check facts."]),
    ),
    lesson("tokens-and-memory", "Tokens and Memory", "Find out how text is cut into pieces and why a long chat can be forgotten.",
        learn("Words in pieces", "<p>Language models do not always work with whole words. They cut text into <strong>tokens</strong>.</p><!--term-->"
              "<p>A token can be a short word, part of a long word or a punctuation mark. For example, <em>unhelpful</em> might be cut into <em>un</em>, <em>help</em> and <em>ful</em>. Different models cut in different ways.</p>",
              terms=[term("Token", "A small piece of text that a model reads or writes.", "help, ful, or a full stop")]),
        learn("The context window", "<p>A model can only work with so much text at once. That space is its <strong>context window</strong>.</p><!--term-->"
              "<p>Your messages and its replies all fill it. In a very long chat, early parts may be left out. So the AI may seem to forget.</p>"
              "<p>Some apps also save notes between chats. Check the settings, and do not rely on either kind of memory.</p>",
              terms=[term("Context window", "The amount of text a model can use at one time.", "Your chat so far")],
              image=pic("s3-window.svg", "A long chat in a column. A frame around the newest messages is the context window, and older messages fall outside it.")),
        quiz("In a very long chat, the AI forgets something you said at the start. What is a likely reason?", ["It no longer fits in the context window", "It was upset by one of your messages", "Your keyboard deleted the words", "Old words turn into pictures"],
             "Only so much text can be used at once."),
        fill("Complete the desk note.", ["Text is cut into [[tokens]].", "The model has a [[window]].", "Repeat in [[long]] chats."], ["doors", "silent"],
             "Tokens are the pieces, the context window is the space, and repeating key facts helps."),
        learn("Nibble keeps a little", "<p>Nibble remembers only the last thing you asked about. That is enough to follow \"Make it shorter\". Press <strong>New chat</strong> and it forgets.</p>",
              code=["Tell me about bees in 4 points", "Make it shorter"], ai={}, cheat=cheat(("Make it shorter", "Builds on the last reply"))),
        task("Your turn: use the memory", "<p>Get an answer, then change it without naming the topic again.</p>"
             + steps("Ask for <strong>4 points about the Moon</strong>.", "Send <strong>Make it shorter</strong>.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about the Moon", "First ask for 4 points about the Moon.", pattern=r"\bmoon\b"),
              check("prompt_has", "Asks for a shorter reply", "Then send: Make it shorter", pattern=r"\b(shorter|shorten|less)\b"),
              check("turns", "Sends 2 messages", "Send the two messages one after the other.", min=2)],
             ["Tell me about the Moon in 4 points", "Make it shorter"], "Do not press New chat between the two messages.",
             poor=[["Tell me about the Moon in 4 points"], ["Tell me about the Moon", "Thanks"]]),
        learn("What you know now", "<p>If an AI seems to forget, remind it of the facts that matter.</p>",
              remember=["Text is handled as tokens.", "The context window limits what is used at once.", "Restate key facts in a long chat."]),
    ),
    lesson("pictures-from-noise", "Pictures From Noise", "A simple look at how many AI picture makers work.",
        learn("Start with speckles", "<p>Many AI picture makers use a method called <strong>diffusion</strong>. They begin with <strong>noise</strong>: random coloured dots.</p><!--term-->"
              "<p>Then they clear a little noise away, again and again, until a picture appears. Your words guide which picture.</p>",
              terms=[term("Diffusion", "Making a picture by removing noise step by step.", "Speckles slowly becoming a cat")],
              image=pic("s3-noise.svg", "Four squares in order: random dots, a faint shape, a clearer house and a finished picture of a house with a sun.")),
        learn("How it learned", "<p>In training, noise is added to many real pictures, a bit at a time. The model learns to work backwards and take noise away.</p>"
              "<p>It does not normally paste together pieces of saved photos. It builds a new picture from patterns it learned. It can still make mistakes, such as a hand with too many fingers.</p>"),
        quiz("What does a diffusion model usually start with when it makes a picture?", ["Random noise", "A finished photo", "A blank sheet of lined paper", "A list of prices"],
             "It starts with noise and removes it step by step."),
        fill("Put the idea in order.", ["Start with [[noise]].", "Remove it in [[steps]].", "Your [[words]] guide it."], ["glue", "scissors"],
             "Noise, then many small steps, guided by your request."),
        learn("Try Nibble's pictures", "<p>Nibble does <strong>not</strong> use diffusion. It draws from ready-made shapes. Still, clear words help with any picture maker.</p>",
              code=["Draw a robot in space", "Draw an owl in a library"], ai={}, cheat=cheat(("Draw an owl in a library", "Name the subject and place"))),
        task("Your turn: guide the picture", "<p>Theo wants a picture for a poster. Say what, where and when in <strong>one message</strong>.</p>"
             + steps("Choose a subject: cat, dog, owl or robot.", "Choose a place: beach, forest, city or library.", "Choose a time: day, sunset or night.", "Send your request, such as <em>Draw a ... in a ... at ...</em>, then press <strong>Submit</strong>."),
             [check("reply_kind", "Gets a picture", "Start your message with Draw.", part="image"),
              check("prompt_has", "Names subject, place and time", "Put a subject, a place and a time in the same message.", pattern=r"(?=.*\b(cat|dog|owl|robot)\b)(?=.*\b(beach|forest|city|library)\b).*\b(day|daytime|sunset|night)\b")],
             ["Draw an owl in a forest at night"], "For example: Draw a dog on a beach at sunset.",
             poor=[["Draw a cat"], ["Draw a cat on a beach"]]),
        learn("What you know now", "<p>You can give a simple picture of how words can lead to images.</p>",
              remember=["Many picture AIs start from noise.", "They remove noise step by step.", "Check pictures for odd details."]),
    ),
    lesson("hallucinations", "When AI Makes Things Up", "Learn why AI can sound sure and be wrong, then catch it.",
        learn("Smooth is not true", "<p>An AI can write a clear, confident sentence that is completely false. This is often called a <strong>hallucination</strong>.</p><!--term-->"
              "<p>It can invent facts, quotes, books, people and web links. They can look just like real ones.</p>",
              terms=[term("Hallucination", "Something false that an AI states as if it were true.", "A book that does not exist")]),
        learn("Why it happens", "<p>A language model is built to produce likely words. A likely sentence is often true, but not always.</p>"
              "<p>If it has little to go on, it may still produce something that fits the pattern. It may not tell you that it is unsure.</p>"
              "<p>Training also stops on a certain date. This is the <strong>knowledge cutoff</strong>. Unless the app can search, the model may not know about newer events.</p><!--term-->",
              terms=[term("Knowledge cutoff", "The date after which a model has learned nothing new.", "It misses last week's news")]),
        quiz("An AI names a book you cannot find anywhere. What should you think?", ["It may have invented the book", "The book must be very secret", "The AI cannot be wrong about books", "Your library has hidden it"],
             "Invented titles happen. Check a catalogue before you trust one."),
        quiz("Why can a made-up fact sound so believable?", ["The model writes smooth, likely sentences", "Every sentence is checked by a teacher", "False facts are written in bold", "The model only copies from dictionaries"],
             "Good grammar and a sure tone say nothing about truth."),
        task("Your turn: catch the inventions", "<p>Nibble did not write this reply. It is a made-up example for practice. Use the library's notes to check it.</p>"
             "<p><strong>Fact card (checked by Imani):</strong></p>" + bullets("A colony usually has one queen.", "Workers are female.", "Honey bees are busy in warm months.", "They dance to show where food is.")
             + "<p><strong>Catalogue:</strong> no author called Buzzwell. <strong>Link:</strong> Imani tried it and no page opens.</p>"
             "<p>Tap the <strong>three</strong> sentences you should not trust, then press <strong>Submit</strong>.</p>",
             [check("flagged", "Flags the three untrustworthy sentences only", "Compare each sentence with the fact card, the catalogue and the link note. Flag exactly three.", all=True)],
             flags(BEES), "Look for a wrong fact, a book and a link.", ai=BEES,
             poor=[[act("flag", i=1)], [act("flag", i=i) for i in range(6)]]),
        learn("What you know now", "<p>A sure voice is not proof. Next, you will use a set way of checking.</p>",
              remember=["AI can state false things confidently.", "It can invent books, quotes and links.", "Check before you pass it on."]),
    ),
    lesson("check-an-answer", "Check an Answer in Three Steps", "Find the claims, check them somewhere else and fix what is wrong.",
        learn("The three steps", steps("<strong>Find the claims:</strong> names, numbers, dates and \"facts\".", "<strong>Check</strong> each one in a second place you trust, such as a library book or an expert website.", "<strong>Fix or remove</strong> anything wrong or unproven.")
              + "<p>Asking the same AI \"Are you sure?\" is not a second place.</p>",
              image=pic("s3-check.svg", "Three steps in order: find the claims, check them in a second place, then fix or remove.")),
        quiz("Which is the best way to check a date an AI gave you?", ["Look it up in a trusted book or website", "Ask the same AI whether it is sure", "Read the reply again more slowly", "See whether the date looks neat"],
             "A separate, trusted source is the real check."),
        learn("For important things", "<p>For health, money, safety or the law, do not act on an AI answer alone. Ask an adult or an expert.</p>"
              + real("Give me 3 facts about the Moon and say how I could check each one.", "Can you actually find each fact in a second place? Do the suggested sources exist?")),
        task("Your turn: check and fix", "<p>This reply is a made-up practice example. Check it with the fact card.</p>"
             "<p><strong>Fact card:</strong></p>" + bullets("The Moon travels around the Earth.", "It reflects light from the Sun.", "People first walked on it in 1969.", "It is much smaller than the Earth.")
             + steps("Flag the <strong>two</strong> wrong sentences.", "In <strong>My answer</strong>, write a correct sentence about the Moon's light. Use the words <strong>Sun</strong> and <strong>light</strong>.", "Press <strong>Submit</strong>."),
             [check("flagged", "Flags the two wrong sentences only", "Compare each sentence with the fact card. Flag exactly two.", all=True),
              check("answer_has", "Corrects the sentence about light", "In My answer, say where the light comes from. Use the words Sun and light.", pattern=r"^(?!.*(?<!not )(?<!nt )\bmakes? its own\b)(?=.*\bsun)(?=.*\blight)")],
             flags(MOON) + [act("answer", text="The Moon shines because it reflects light from the Sun.")], "The second and last sentences need a closer look.", ai=MOON,
             poor=[flags(MOON), flags(MOON) + [act("answer", text="The Moon makes its own light like the Sun.")]]),
        learn("What you know now", "<p>This three-step check works for any source, not only AI.</p>",
              remember=["Find the claims.", "Check them in a second place.", "Fix or remove what you cannot confirm."]),
    ),
    lesson("section-3-quiz-and-project", "Section 3 Quiz and Project", "Check what you know, then repair a reply before a visitor sees it.",
        quiz("How does a language model write a reply?", ["It predicts one piece after another", "It finds one saved reply for every question", "A librarian types it very quickly", "It copies your message backwards"],
             "It keeps choosing a likely next piece."),
        quiz("What does a high temperature tend to do?", ["Gives more surprising word choices", "Makes every fact correct", "Makes the screen brighter", "Gives the same reply each time"],
             "A high temperature lets less likely words be chosen more often."),
        quiz("What is a token?", ["A small piece of text", "A prize for good prompts", "A type of password", "A picture made of dots"],
             "Models read and write text in small pieces called tokens."),
        quiz("What is a hallucination in AI?", ["A false statement given as if true", "A picture that is very colourful", "A reply that is too short", "A message that fails to send"],
             "The reply may sound sure, but it is not true."),
        quiz("A picture AI that uses diffusion begins with what?", ["Random noise", "A finished drawing", "A printed map", "An empty sentence"],
             "It removes noise step by step."),
        task("Project: fix the sleep reply", "<p>A visitor wants to know about sleep. This practice reply has mistakes.</p>"
             "<p><strong>Fact card:</strong></p>" + bullets("Sleep helps the brain and body.", "Teenagers aged 13 to 18 are advised to sleep 8 to 10 hours.", "A regular bedtime can help.")
             + "<p>No other source for the reply's claims could be found, and its link does not open.</p>"
             + steps("Flag every sentence you should not trust.", "In <strong>My answer</strong>, tell the visitor how many hours a teenager needs. Write at least 8 words.", "Press <strong>Submit</strong>."),
             [check("flagged", "Flags the untrustworthy sentences only", "Compare each sentence with the fact card. Flag the wrong number, the invented claim and the link.", all=True),
              check("answer_has", "Gives the advised hours in a full sentence", "Write at least 8 words, with the numbers 8 and 10.", pattern=r"(?=.*\b(8|eight)\b)(?=.*\b(10|ten)\b)^\W*(\S+\s+){7,}\S+")],
             flags(SLEEP) + [act("answer", text="Teenagers are advised to sleep for 8 to 10 hours each night.")],
             "Three sentences are not safe to pass on.", ai=SLEEP, project=True,
             poor=[flags(SLEEP), flags(SLEEP) + [act("answer", text="8 to 10")]]),
        learn("Basic level complete", "<p>You know what AI is, the main types and how generative AI writes. In Section 4 you will learn to write good prompts.</p>"),
    ),
]
if __name__ == "__main__":
    write(3, L)
