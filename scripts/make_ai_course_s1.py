"""AI course, Section 1: What Is AI? See ai_course_lib.py.
Age rules checked on 27 December 2026. Check them again before this course is published."""
from ai_course_lib import *

YEARS = table(["Year", "What happened"],
              ["1950", "Alan Turing asks in a paper whether machines can think."],
              ["1955", "Four scientists write a plan for a summer project and use the words \"artificial intelligence\"."],
              ["1956", "The summer project is held at Dartmouth College in the USA. AI becomes a subject that people study."],
              ["1997", "A chess computer called Deep Blue beats the world champion, Garry Kasparov."],
              ["2012", "A computer program gets far better than before at naming what is in photos. This is a big breakthrough."],
              ["2022", "Chat assistants that write whole answers become popular with the public."])

AGES = table(["AI app", "Age rule (checked December 2026)"],
             ["Claude", "18 or over."],
             ["Gemini", "13 or over. Younger children only with a Google account that a parent manages with Family Link, and the parent must switch Gemini on. Not offered this way in every country."],
             ["Meta AI", "13 or over."],
             ["Muse (a newer Meta app)", "18 or over."],
             ["Grok", "13 or over. Under 18 you need a parent's permission."],
             ["ChatGPT", "13 or over. Under 18 you need a parent's permission."])

SORT = {"mode": "sort", "title": "AI or just a program?", "boxes": ["AI", "Just a program"], "cards": [
    {"id": "calc", "text": "A calculator that adds two numbers", "box": "Just a program"},
    {"id": "face", "text": "A phone that unlocks when it sees your face", "box": "AI"},
    {"id": "lamp", "text": "A lamp timer that turns on at 7 o'clock", "box": "Just a program"},
    {"id": "spam", "text": "A spam filter that learns from emails people mark as junk", "box": "AI"},
    {"id": "door", "text": "A door that opens when something breaks a light beam", "box": "Just a program"},
    {"id": "chat", "text": "A chatbot that writes a new answer to almost any question", "box": "AI"},
    {"id": "login", "text": "A website that checks your password matches the saved one", "box": "Just a program"},
    {"id": "coins", "text": "A game that adds 10 points for each coin you collect", "box": "Just a program"},
    {"id": "voice", "text": "A voice assistant that understands spoken questions", "box": "AI"},
    {"id": "sign", "text": "An app that reads a photo of a sign and translates it", "box": "AI"}]}

SAFE = {"mode": "sort", "title": "Safe to type?", "boxes": ["Safe to type", "Keep private"], "cards": [
    {"id": "bees", "text": "A question about how bees live", "box": "Safe to type"},
    {"id": "home", "text": "Your home address", "box": "Keep private"},
    {"id": "ideas", "text": "A request for book club ideas", "box": "Safe to type"},
    {"id": "word", "text": "The password for your email", "box": "Keep private"},
    {"id": "friend", "text": "A friend's phone number", "box": "Keep private"},
    {"id": "moon", "text": "A request for a quiz about the Moon", "box": "Safe to type"}]}


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


L = [
    lesson("meet-ai", "Meet AI", "Spot AI in daily life, learn what the words mean and say hello to Nibble.",
        learn("AI is already around you", "<p>You are the new helper at the <strong>AI Help Desk</strong> of Harbour Library. On your first day, Imani the librarian asks: \"Where have you met AI today?\"</p>"
              "<p>Perhaps more often than you think:</p>" + bullets("A phone unlocks when it sees your face.", "An email app moves junk mail out of the way.", "A video app suggests what to watch next.", "A map app guesses how long your trip will take."),
              image=pic("ai-around-you-2.svg", "Four everyday uses of AI: face unlock on a phone, a junk mail filter, video suggestions and a map that guesses travel time.")),
        learn("What does AI mean?", "<p><strong>AI</strong> is short for <strong>artificial intelligence</strong>. Artificial means made by people.</p><!--term-->"
              "<p>Think of jobs such as knowing a face, understanding speech or writing a reply. People once needed their own minds for these. Now software can do some of them.</p>"
              "<p><strong>Software</strong> means the programs that run on a computer or phone.</p>",
              terms=[term("Artificial intelligence (AI)", "Software that does jobs which normally need human thinking.", "Knowing a face in a photo")]),
        quiz("Which job normally needs human thinking?", ["Knowing who is in a photo", "Keeping the time", "Staying switched on", "Adding 2 and 2 on a button press"],
             "Knowing a face is something people do with their minds. Software that does it is called AI."),
        learn("Say hello to Nibble", "<p>At the Help Desk you will practise with <strong>Nibble</strong>. Nibble is a <strong>practice AI</strong>, not a real one. It is made of rules and ready-written facts, so it knows only the topics in this course.</p>"
              "<p>A message that you type to an AI is called a <strong>prompt</strong>.</p><!--term--><p>Pick a message below or type your own, then press <strong>Send</strong> (the arrow).</p>",
              terms=[term("Prompt", "What you type to an AI to ask for something.", "Tell me about bees")],
              code=["Hello", "Who are you?", "What is AI?"], ai={},
              cheat=cheat(("What is AI?", "A short question gets a short answer"))),
        task("Your turn: meet your new helper", "<p>Imani wants you to get to know Nibble.</p>" + steps("Say hello.", "Ask what AI is.", "Ask about <strong>bees</strong> or <strong>the Moon</strong>.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Says hello", "Start with a greeting, such as Hello.", pattern=r"^\W*(hi|hiya|hello|hey|good (morning|afternoon|evening))\b"),
              check("prompt_has", "Asks what AI is", "Ask: What is AI?", pattern=r"\b(what is|whats|what does|explain|define|tell me about)\b.*\b(ai|a\.i|artificial intelligence)\b"),
              check("prompt_has", "Asks about bees or the Moon", "Ask about bees or the Moon.", pattern=r"\b(bees?|moon)\b")],
             ["Hello", "What is AI?", "Tell me about bees"], "Send three messages, one at a time: a greeting, a question about AI and a question about bees.",
             poor=[["Hello"], ["Hello", "What is AI?"]]),
        learn("What you know now", "<p>You have met your practice AI. Next, you will learn to tell AI apart from an ordinary program.</p>",
              remember=["AI is software that does jobs which normally need human thinking.", "A prompt is what you type to an AI.", "Nibble is a practice AI, not a real one."]),
    ),
    lesson("ai-or-not", "AI or Just a Program?", "Learn the difference between following fixed steps and learning from examples.",
        learn("A program follows steps", "<p>Every app on a computer is a <strong>program</strong>. A program is a list of instructions that the computer follows.</p>"
              "<p>A lamp timer is a good example. Its rule is: <em>at 7 o'clock, turn the lamp on</em>. A person wrote that rule. The timer does it in the same way every day.</p>"
              "<p>That is useful, but nobody would call it thinking.</p>"),
        learn("Many AI programs learn from examples", "<p>How would you write rules for knowing a face? Faces change with light, glasses and haircuts. The rules would never end.</p>"
              "<p>So people use another way. They give the computer many <strong>examples</strong>. The software finds patterns in them and uses the patterns on new things. This is called <strong>machine learning</strong>.</p><!--term-->"
              "<p>Some AI works from rules that people write. You will build one of those in Section 2.</p>",
              terms=[term("Machine learning", "A way of making software that finds patterns in examples.", "A junk mail filter")],
              image=pic("program-or-ai-2.svg", "On the left, a person writes a rule for a lamp timer. On the right, software studies many photos of cats and dogs and finds a pattern.")),
        learn("Two questions to ask", "<p>A clever-looking machine is not always AI. Ask:</p>" + steps("Could I write every step as a short, simple rule? If so, it is probably <strong>just a program</strong>.",
              "Does it cope with things that are different every time, such as faces, speech or new questions? If so, it is probably <strong>AI</strong>.")
              + "<p>Here are some more examples:</p>"
              + table(["Ordinary program (fixed rules)", "AI (learned from examples)"],
                      ["An alarm clock rings at the set time", "A phone keyboard guesses your next word"],
                      ["A till adds up a shopping bill", "A photo app finds pictures of dogs"],
                      ["A vending machine drops a drink when you have paid enough", "A video app suggests what to watch"],
                      ["A website checks that your password matches", "A voice assistant understands a spoken question"])
              + "<p>In ordinary programming, a person writes each rule. For example: <strong>IF the score is 100, THEN show a gold star</strong>.</p>"
              + "<p>The line is not always sharp. People sometimes argue about where it goes.</p>"),
        quiz("A junk mail filter gets better as people mark more emails as junk. What is it doing?", ["Learning from examples", "Following one timer", "Adding numbers", "Waiting for a button press"],
             "Each marked email is an example. The filter finds patterns in them."),
        task("Your turn: sort the cards", "<p>Theo has a list of gadgets for a poster. Which ones use AI? Put each card in a box, then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Some cards are in the wrong box or have no box. Ask: could a short, simple rule do this job?")],
             put(SORT), "A timer, a calculator and a light beam door each follow one simple rule.", ai=SORT),
        learn("What you know now", "<p>Theo's poster is ready. Next, you will find out what today's AI cannot do.</p>",
              remember=["A program follows instructions.", "Machine learning finds patterns in many examples.", "A machine can be useful without being AI."]),
    ),
    lesson("what-ai-can-and-cannot-do", "What AI Can and Cannot Do", "See that today's AI is good at set jobs, has no feelings and does not know everything.",
        learn("Good at some jobs", "<p>Today's AI can be very good at a job it was built and trained for. This is called <strong>narrow AI</strong>.</p><!--term-->"
              + table(["AI can often", "AI cannot be trusted to"], ["Find patterns in huge numbers of photos", "Always be right"], ["Write a first draft in seconds", "Know what happened in your day"], ["Translate between many languages", "Care about how you feel"]),
              terms=[term("Narrow AI", "AI that does certain kinds of job, not everything a person can do.", "A chess program")]),
        learn("Outside what it knows", "<p>A visitor asks Nibble about a football match. Look what happens:</p>" + chat("Who won the match today?")
              + "<p>Nibble says that it does not know. A real AI knows far more than Nibble, but it can still be wrong. Worse, it may sound sure when it is wrong.</p>"),
        quiz("A chess AI is world class at chess. What can you be sure of?", ["It is good at chess", "It can also cook a meal", "It enjoys winning", "It knows today's news"],
             "Being good at one job does not make a program good at other jobs. It does not enjoy anything either."),
        learn("No feelings", "<p>An AI can write \"I am happy to help\". That does not show that it feels happy. It produces words that fit, but it does not understand them in the way you do.</p><p>Try asking Nibble.</p>",
              code=["Do you have feelings?", "Are you a real person?"], ai={}),
        task("Your turn: test the limits", "<p>Imani wants to know what to tell visitors about Nibble's limits.</p>" + steps("Ask Nibble something it cannot know, such as what you had for breakfast.", "Ask Nibble whether it has feelings.", "Press <strong>Submit</strong>."),
             [check("reply_has", "Finds something Nibble does not know", "Ask about something from your own day, or about a sport.", text="I do not know about"),
              check("reply_has", "Asks about feelings", "Ask: Do you have feelings?", text="I do not have feelings")],
             ["What did I eat today?", "Do you have feelings?"], "Nibble cannot see your breakfast. After that, ask: Do you have feelings?",
             poor=[["Do you have feelings?"], ["What did I eat today?"]]),
        learn("What about an AI that can do anything?", "<p>Films often show a machine that can do every job a person can. This idea is called <strong>general AI</strong>.</p>"
              "<p>People do not agree that any such AI exists. Experts also disagree about when, or whether, it will. When you read a big claim, ask what the AI was really tested on.</p>"),
        learn("What you know now", "<p>You can now tell a visitor what not to expect.</p>",
              remember=["Today's AI is good at some jobs, not at everything.", "AI has no feelings and does not understand as you do.", "A sure-sounding answer can still be wrong."]),
    ),
    lesson("a-very-short-history", "A Very Short History of AI", "Five moments from 1950 to 2022.",
        learn("Can machines think?", "<p>In <strong>1950</strong>, the British mathematician <strong>Alan Turing</strong> wrote about this question. He suggested a game. A judge chats by typing with a person and with a machine, without seeing them. If the judge cannot reliably tell which is which, the machine has done well.</p>"
              "<p>This is now called the <strong>Turing test</strong>. Passing it does not prove that a machine thinks or feels.</p>"),
        learn("A name, then three big steps", "<p>Theo wants a timeline for the library wall.</p>" + YEARS,
              image=pic("ai-timeline-2.svg", "A timeline of AI: 1950 Turing's question, 1956 the Dartmouth summer project, 1997 the chess win, 2012 better photo naming, 2022 popular chat assistants.")),
        quiz("In which year was the Dartmouth summer project held?", ["1956", "1950", "1997", "2022"], "The plan was written in 1955, and the project was held in the summer of 1956."),
        fill("Complete Theo's labels.", ["1950: [[Turing]]'s question", "1997: a [[chess]] win", "2012: naming [[photos]]", "2022: [[chat]] assistants"], ["maths", "radio"],
             "Turing asked his question in 1950. A computer beat the chess champion in 1997, photo naming leapt forward in 2012 and chat assistants became popular in 2022.", title="Label the timeline"),
        quiz("What happened in 1997?", ["A computer beat the world chess champion", "The words artificial intelligence were first used", "Chat assistants became popular", "Turing wrote his paper"],
             "Deep Blue, built by the company IBM, won a match against Garry Kasparov."),
        learn("What you know now", "<p>AI is not brand new. People have worked on it for more than 70 years.</p>",
              remember=["1950: Turing asks whether machines can think.", "1956: the Dartmouth project starts AI as a subject.", "1997 chess, 2012 photos, 2022 chat assistants."]),
    ),
    lesson("using-real-ai-safely", "Using Real AI Safely", "Check the age rules, keep private things private and check the answers.",
        learn("Real AI is optional", "<p>Some companies offer a free version of their AI in a web page or an app. You do not need one for this course.</p>"
              "<p>If you want to try one:</p>" + steps("Read its age rule below.", "Ask a parent or teacher first.", "Use the company's own website or app. Copies with similar names may not be safe.", "Follow your school's rules.")),
        learn("Age rules", "<p>Each app has its own minimum age:</p>" + AGES
              + "<p><strong>Rules change.</strong> Some countries set a higher age. For any other app, such as Copilot, read its own rule. Ask a parent or teacher if you are not sure. Never give a false age.</p>"),
        quiz("You are 14. Which of these can you use with a parent's permission?", ["ChatGPT", "Claude", "Muse", "None of them, ever"],
             "ChatGPT allows ages 13 and up, with a parent's permission under 18. Claude and Muse are for adults. Your country or school may set stricter rules."),
        learn("Keep private things private", "<p>What you type into a real AI is sent to a company. It may be saved, and people may review it. So never type <strong>personal data</strong>.</p><!--term-->"
              "<p>That includes full names, addresses, phone numbers, passwords, photos of people and private stories, yours or anyone else's.</p>",
              terms=[term("Personal data", "Facts that show who someone is or how to reach them.", "A home address")],
              image=pic("keep-private-2.svg", "A shield. Keep private: passwords, addresses, phone numbers and photos of people. Safe to ask: questions about topics such as bees and the Moon.")),
        task("Your turn: safe or private?", "<p>A visitor is about to use an AI. Help them: sort each card, then press <strong>Submit</strong>. Do not type any real details of your own.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Anything that could find a person or open their account must stay private.")],
             put(SAFE), "Addresses, passwords and phone numbers are private. Questions about topics are safe.", ai=SAFE),
        learn("Check, then try", "<p>A real AI can make things up and sound sure about them. Check important facts in a book or on a trusted website. For health, money or safety, ask an adult or an expert.</p>"
              + real("Explain what AI means in 3 short points, for a 12 year old.", "Are there 3 points? Is each one clear? Can you check one of them in a second place?")),
        learn("What you know now", "<p>You are ready to give safety advice at the desk.</p>",
              remember=["Check the age rule and ask an adult first.", "Never type personal data into an AI.", "Check important answers in a second place."]),
    ),
    lesson("section-1-quiz-and-project", "Section 1 Quiz and Project", "Check what you know, then help three visitors at the desk.",
        quiz("What is AI?", ["Software that does jobs which normally need human thinking", "Any machine that uses electricity", "A robot with a face", "A very fast calculator"],
             "AI is software. It does not need a robot body."),
        quiz("Which of these is most likely to be just a program?", ["A timer that turns on a light at 7 o'clock", "A phone that knows your face", "An app that names birds from photos", "A chatbot that answers new questions"],
             "The timer follows one simple rule that a person wrote."),
        quiz("Nibble writes: \"You are welcome!\" What do you know?", ["It produced words that fit, without feeling anything", "It is pleased", "It will remember you as a friend", "A person typed the reply just now"],
             "AI has no feelings. Nibble chooses its words by rules."),
        quiz("Which is safe to type into a real AI?", ["How do volcanoes work?", "My address and when I am at home", "My friend's password", "A classmate's full name and secret"],
             "A question about a topic holds no personal data."),
        quiz("Who asked in 1950 whether machines can think?", ["Alan Turing", "Garry Kasparov", "Imani the librarian", "The maker of a lamp timer"], "Alan Turing wrote about it in 1950."),
        task("Project: help three visitors", "<p>Three visitors are waiting at the desk. Use Nibble to help them.</p>"
             + steps("Ravi asks: \"What is AI?\" Ask Nibble.", "June wants <strong>3 facts about bees</strong>. Ask for them.", "Theo asks: \"Does Nibble have feelings?\" Ask Nibble.",
                     "In <strong>My answer</strong>, tell Ravi what AI is. Use your own words, at least 8 of them.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks what AI is", "Ask Nibble: What is AI?", pattern=r"\b(what is|whats|what does|explain|define|tell me about)\b.*\b(ai|a\.i|artificial intelligence)\b"),
              check("prompt_has", "Asks for 3 facts about bees", "Ask for 3 facts about bees. Say the number.", pattern=r"\b(3|three)\b.*\bbees?\b|\bbees?\b.*\b(3|three)\b"),
              check("reply_kind", "Nibble gives June a list", "Ask for the facts as a list, such as: 3 facts about bees.", part="list"),
              check("prompt_has", "Asks about feelings", "Ask: Do you have feelings?", pattern=r"\bfeel(ing|ings)?\b"),
              check("answer_has", "Writes an answer of 8 words or more about AI", "Write at least 8 words in My answer. Use the word AI, software or computer.",
                    pattern=r"(?=.*\b(ai|software|computer|computers|program|programs|machine|machines)\b)^\W*(\S+\s+){7,}\S+"),
              check("own_words", "Uses your own words", "Do not copy Nibble. Say it in the way you would say it to a friend.", max=0.5)],
             ["What is AI?", "3 facts about bees", "Do you have feelings?",
              act("answer", text="AI means computer programs that can manage tasks we used to need a person's brain for.")],
             "Send three questions. Then write one or two sentences for Ravi in the My answer box.", ai={"answer": "Tell Ravi what AI is, in your own words."}, project=True,
             poor=[["What is AI?", "3 facts about bees", "Do you have feelings?"],
                   ["What is AI?", "3 facts about bees", "Do you have feelings?", act("answer", text="Artificial intelligence, or AI, is software that does jobs which normally need human thinking.")],
                   ["What is AI?", "3 facts about bees", "Do you have feelings?", act("answer", text="AI is good.")]]),
        learn("Your first shift is done", "<p>Imani is pleased: three visitors, three answers. In Section 2 you will look at the different types of AI, and build a bot of your own.</p>"),
    ),
]
if __name__ == "__main__":
    write(1, L)
