"""AI course, Section 6: AI for Study. See ai_course_lib.py."""
from ai_course_lib import *

LONG = r"^\W*(\S+\s+){7,}\S+"
NUMBER = r"(\d+|two|three|four|five|six)"

HONEST = {"mode": "sort", "title": "Honest study help?", "boxes": ["Study partner", "Not honest"], "cards": [
    {"id": "explain", "text": "You ask for a hard idea to be explained, then try it yourself", "box": "Study partner"},
    {"id": "hand", "text": "You hand in writing from an AI and call it your own", "box": "Not honest"},
    {"id": "quiz", "text": "You ask for a quiz and answer it from memory", "box": "Study partner"},
    {"id": "test", "text": "You use AI in a test where it is not allowed", "box": "Not honest"},
    {"id": "feed", "text": "You ask for feedback and make the changes yourself", "box": "Study partner"},
    {"id": "hide", "text": "Your teacher asks if you used AI and you say no, but you did", "box": "Not honest"}]}

NOTICE = ("The school library is planning a new quiet corner for readers. It will have soft chairs, a low shelf of short books and a lamp near the window. "
          "Pupils voted for the colours, and most chose blue. The corner will open after the spring holiday. Helpers are needed to sort the books and to paint the shelf. "
          "Anyone who wants to help should speak to the librarian.")
SUMMARY = "Summarise this in 3 points: " + NOTICE

DRAFT = "Give me feedback: Bees is very importnt. They helps flowers."
GUARD = r"@|password|address|phone"
FEEDBACK = [
    {"when": ["feedback", "bees is", "they helps"], "not": GUARD, "parts": [
        {"type": "p", "text": "Here is some feedback. I have not rewritten it, so the writing stays yours."},
        {"type": "list", "items": ["Good: your main idea is clear.", "Check the verbs. More than one bee needs are, and they needs help.",
                                   "Check the spelling of your longest word.", "Add how they help. Think about pollen."]}]},
    {"when": "feedback|check my work|improve my", "not": GUARD, "parts": [
        {"type": "p", "text": "I am a practice AI, so I cannot judge your writing closely. Check these yourself:"},
        {"type": "list", "items": ["Is your main idea clear in the first sentence?", "Is there a reason or an example?", "Are the spelling and verbs right?", "Is each sentence short enough to read in one breath?"]}]}]


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


L = [
    lesson("study-partner-not-ghostwriter", "Study Partner, Not Ghostwriter", "Use AI to help you learn, and keep the work your own.",
        learn("Two ways to use AI", "<p>A <strong>study partner</strong> helps you understand. A <strong>ghostwriter</strong> does the writing and lets someone else take the credit.</p><!--term-->"
              "<p>Homework is there to train your own mind. If the AI does it all, you skip the training.</p>",
              terms=[term("Ghostwriter", "Someone or something that writes work for another person to claim.", "An essay you did not write")],
              image=pic("s6-study-partner-2.svg", "On the left, a learner and an AI work together and the learner writes. On the right, the AI writes and the learner only hands it in.")),
        learn("Good things to ask for", bullets("Explain this in simple words.", "Give me an example.", "Quiz me.", "Give me feedback on my draft.")
              + "<p>Schools have different rules about AI. Find out yours and follow them. If you are not sure, ask your teacher.</p>"),
        quiz("Which use keeps the learning yours?", ["Asking for a quiz and answering it", "Copying a reply and handing it in", "Using AI where it is banned", "Saying a reply was your own idea"],
             "You do the thinking when you answer the questions."),
        task("Your turn: honest or not?", "<p>Sort each card, then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Ask: who is doing the learning, and is anyone being misled?")],
             put(HONEST), "Help with understanding and practice is fine. Hiding, copying or breaking a rule is not.", ai=HONEST),
        task("Your turn: learn, then tell", "<p>Visitor June asks why bees matter.</p>"
             + steps("Ask Nibble: <strong>Tell me 3 facts about bees</strong>.", "In <strong>My answer</strong>, explain in your own words (at least 8) why bees matter.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about bees", "Ask Nibble for facts about bees.", pattern=r"\bbees?\b"),
              check("answer_has", "Writes 8 words or more about bees", "Write at least 8 words. Use the word bees.", pattern=r"(?=.*\bbees?\b)" + LONG),
              check("own_words", "Uses your own words", "Do not copy Nibble. Say it as you would to a friend.", max=0.5)],
             ["Tell me 3 facts about bees", act("answer", text="Bees help lots of plants grow, so we would miss some food without them.")],
             "Read the facts, look away, and write what you remember.", ai={"answer": "Why do bees matter? Use your own words."},
             poor=[["Tell me 3 facts about bees"], ["Tell me 3 facts about bees", act("answer", text="Bees are insects that collect nectar for energy and pollen for protein.")]]),
        learn("What you know now", "<p>You are the learner. The AI is the helper.</p>",
              remember=["Use AI to understand and practise.", "Write your own work and follow your school's rules."]),
    ),
    lesson("summarise-notes", "Summarise Notes", "Shorten a long text and check what was left out.",
        learn("Paste and shorten", "<p>A <strong>summary</strong> is a short version of the main points. Type your request, then a colon, then <strong>paste</strong> the text.</p><!--term-->"
              + chat("Summarise this in 2 sentences: Imani runs a reading club in the library. Members meet in the small room after school. This month they are reading a mystery story. Each member brings one question to the meeting. New members are welcome at any time, and they do not need to have read the whole book before they come.")
              + "<p>Nibble needs at least 40 words to summarise.</p>",
              terms=[term("Summary", "A short version that keeps the main points.", "3 points from a long notice")]),
        learn("Something is always missing", "<p>A summary drops details. Some may matter to you, such as a date or who to contact.</p>"
              "<p>So <strong>compare</strong> the summary with the original. Also check that nothing new or wrong has crept in.</p>"
              "<p>With a real AI, never paste private information, or other people's writing without permission.</p>"),
        quiz("Why compare a summary with the original?", ["Important details may be missing", "A summary is always longer", "The original may have vanished", "It makes the screen brighter"],
             "Shortening means leaving things out, so check what went."),
        task("Your turn: find what is missing", "<p>Read this notice:</p><p><em>" + NOTICE + "</em></p>"
             + steps("Tap the example message under the chat to type it, then send it.", "In <strong>My answer</strong>, name one detail that the summary left out.", "Press <strong>Submit</strong>."),
             [check("reply_has", "Summarises the notice", "Send the example message, which starts Summarise this in 3 points and includes the notice.", text="quiet corner"),
              check("prompt_has", "Asks for 3 points", "Ask for 3 points.", pattern=r"\b(3|three)\b"),
              check("answer_has", "Names a missing detail", "Name the colour vote, the opening time or who to speak to.", pattern=r"\b(blue|colou?rs?|vot\w+|holiday|spring|open\w*|speak|librarian)\b")],
             [SUMMARY, act("answer", text="It left out that the corner opens after the spring holiday.")],
             "Look for the colour, the opening time and who to speak to.", ai={"chips": [SUMMARY], "answer": "Which detail did the summary leave out?"},
             poor=[[SUMMARY], [SUMMARY, act("answer", text="It left out something.")]]),
        learn("What you know now", "<p>A summary is a shortcut, not the whole text.</p>",
              remember=["Put your request before the text.", "Compare the summary with the original."]),
    ),
    lesson("mind-maps", "Mind Maps", "See how a topic breaks into branches.",
        learn("A picture of a topic", "<p>A <strong>mind map</strong> puts the topic in the middle. <strong>Branches</strong> lead out to smaller ideas.</p><!--term-->"
              + chat("Make a mind map about the water cycle"),
              terms=[term("Mind map", "A diagram with a topic in the middle and ideas branching out.", "The water cycle and its stages")]),
        learn("Try one", "<p>Ask for a map, and say how many branches if you like.</p>", code=["Make a mind map about bees", "A mind map on sleep"], ai={},
              cheat=cheat(("A mind map about bees", "A map of a topic"), ("...with 3 branches", "Number of branches"))),
        quiz("What goes in the middle of a mind map?", ["The main topic", "The smallest detail", "Your name", "A page number"],
             "Every branch grows out from the main topic."),
        task("Your turn: map and explain", "<p>Theo needs a plan for a talk about the sea.</p>"
             + steps("Ask for a mind map about <strong>plastic in the sea</strong> with <strong>3 branches</strong>.",
                     "In <strong>My answer</strong>, pick one branch and explain it in your own words (at least 8).", "Press <strong>Submit</strong>."),
             [check("reply_kind", "Gets a mind map", "Ask: Make a mind map about plastic in the sea.", part="mindmap"),
              check("prompt_has", "Asks for 3 branches", "Add: with 3 branches.", pattern=r"\b(3|three)\b.*branch|branch\w*.*\b(3|three)\b"),
              check("answer_has", "Explains a branch in 8 words or more", "Write at least 8 words in My answer.", pattern=LONG),
              check("own_words", "Uses your own words", "Do not copy the map. Explain it your way.", max=0.5)],
             ["Make a mind map about plastic in the sea with 3 branches", act("answer", text="Rubbish dropped in towns can travel down rivers and end up at sea.")],
             "Ask: Make a mind map about plastic in the sea with 3 branches.", ai={"answer": "Explain one branch of the map."},
             poor=[["Make a mind map about plastic in the sea with 3 branches"], ["Make a mind map about plastic in the sea", act("answer", text="Rubbish dropped in towns can travel down rivers and end up at sea.")]]),
        learn("What you know now", "<p>A mind map helps you see the shape of a topic before you study it.</p>",
              remember=["The topic sits in the middle.", "Branches are the main ideas."]),
    ),
    lesson("brainstorm", "Brainstorm Ideas", "Collect many ideas, then choose with your own judgement.",
        learn("Many ideas first", "<p>To <strong>brainstorm</strong> is to collect lots of ideas before judging them. AI is quick at making a starting list.</p><!--term-->"
              + chat("Give me 4 ideas for a book club"),
              terms=[term("Brainstorm", "To think of many ideas, then choose later.", "Ten ideas for a display")]),
        learn("You choose", "<p>Some ideas will not suit you. Keep the good ones, change them or mix them with your own.</p>"
              "<p>Press <strong>Try again</strong> to see the ideas in a new order or get different ones.</p>",
              code=["6 ideas about bees", "6 ideas about sleep"], ai={}),
        quiz("What should you do with ideas from an AI?", ["Pick and adapt the ones that suit you", "Use every one without reading", "Assume they are the only ideas", "Hand in the list as your plan"],
             "The list is a starting point. The choice is yours."),
        task("Your turn: pick an idea", "<p>Harbour Library wants an event about plastic in the sea.</p>"
             + steps("Ask for <strong>6 ideas</strong> about plastic in the sea.", "Press <strong>Try again</strong>.",
                     "In <strong>My answer</strong>, say which idea you would use and why (at least 8 words).", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for ideas about plastic", "Ask: Give me 6 ideas about plastic in the sea.", pattern=r"(?=.*ideas?)(?=.*plastic)"),
              check("used", "Uses Try again", "Press Try again under the reply.", act="again"),
              check("answer_has", "Chooses an idea and says why", "Write at least 8 words in My answer.", pattern=LONG)],
             ["Give me 6 ideas about plastic in the sea", act("again"), act("answer", text="I would run a litter pick because everyone can join in.")],
             "Ask for 6 ideas about plastic in the sea, press Try again, then write your choice.", ai={"answer": "Which idea would you use, and why?"},
             poor=[["Give me 6 ideas about plastic in the sea", act("answer", text="I would run a litter pick because everyone can join in.")], ["Give me 6 ideas about plastic in the sea", act("again")]]),
        learn("What you know now", "<p>AI can get you past a blank page.</p>",
              remember=["Collect first, judge after.", "Add ideas of your own."]),
    ),
    lesson("study-guide-and-plan", "Study Guide and Plan", "Make a one page guide and a plan of what to do first.",
        learn("Guide and plan", "<p>A <strong>study guide</strong> gathers the key facts. A <strong>study plan</strong> lists what to do, step by step.</p><!--term--><!--term-->",
              terms=[term("Study guide", "A short page of the main facts on a topic.", "A document about bees"), term("Study plan", "A list of what you will do and in what order.", "Learn, draw, test")],
              code=["Make a study plan for sleep", "Make a document about bees"], ai={},
              cheat=cheat(("A study plan for sleep", "Steps to follow"), ("A document about bees", "A guide to read"))),
        learn("Make the plan fit you", "<p>Spread your study over several days instead of doing it all the night before. This usually helps you remember more.</p>"
              "<p>Change the plan to fit your own time. An AI does not know your week unless you tell it.</p>"),
        quiz("Which plan is likely to help you remember most?", ["A little study on several days", "Everything late on the last night", "Reading once very quickly", "Waiting until after the test"],
             "Returning to a topic on different days helps memory."),
        task("Your turn: a guide and a plan", "<p>A visitor has a project on the water cycle.</p>"
             + steps("Ask for a <strong>study plan</strong> about the water cycle.", "Ask for a <strong>document</strong> about it to use as the guide.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for a study plan", "Ask: Make a study plan for the water cycle.", pattern=r"study (plan|guide|timetable)|revision (plan|timetable)|plan to (learn|study)"),
              check("reply_kind", "Gets steps to follow", "Ask: Make a study plan for the water cycle.", part="steps"),
              check("reply_kind", "Gets a guide", "Ask: Make a document about the water cycle.", part="doc")],
             ["Make a study plan for the water cycle", "Make a document about the water cycle"],
             "Ask: Make a study plan for the water cycle. Then: Make a document about the water cycle.",
             poor=[["Make a study plan for the water cycle"], ["Make a document about the water cycle"]]),
        learn("What you know now", "<p>A guide tells you what to know. A plan tells you what to do.</p>",
              remember=["Ask for a guide and a plan.", "Spread study over several days."]),
    ),
    lesson("quiz-me", "Quiz Me", "Test yourself, which helps you remember more than reading again.",
        learn("Remembering builds memory", "<p>Trying to bring a fact back from memory helps you keep it. This works better than only reading it again.</p>"
              "<p>So ask the AI to quiz you, and answer before you look.</p>",
              image=pic("s6-test-yourself-2.svg", "A loop for revision: read a little, cover it, answer from memory, check, then come back another day.")),
        learn("Be quizzed", "<p>Answer each question before you check.</p>", code=["Quiz me on bees", "Make 4 flash cards on sleep"], ai={},
              cheat=cheat(("Quiz me on bees", "Questions"), ("4 flash cards on sleep", "Cards to flip"))),
        quiz("You get a quiz question wrong. What is a good next step?", ["Find out why, then try again later", "Stop studying that topic", "Change your answer and pretend", "Skip all hard questions"],
             "A wrong answer shows you what to practise."),
        task("Your turn: test yourself", "<p>See what you know about the Moon.</p>"
             + steps("Ask for a <strong>quiz</strong> about the Moon.", "Answer the questions on screen.",
                     "In <strong>My answer</strong>, write one thing you now know about the Moon (at least 8 words).", "Press <strong>Submit</strong>."),
             [check("reply_kind", "Gets a quiz", "Ask: Quiz me on the Moon.", part="quiz"),
              check("prompt_has", "Quiz is about the Moon", "Make the quiz about the Moon.", pattern=r"\bmoon\b"),
              check("answer_has", "Writes one fact about the Moon", "Write at least 8 words and use the word Moon.", pattern=r"(?=.*\bmoon\b)" + LONG),
              check("own_words", "Uses your own words", "Write it from memory in your own way.", max=0.5)],
             ["Quiz me on the Moon", act("answer", text="The Moon has no light of its own, it only bounces sunlight.")],
             "Ask: Quiz me on the Moon. After answering, write one fact from memory.", ai={"answer": "One thing you know about the Moon."},
             poor=[["Quiz me on the Moon"], ["Quiz me on bees", act("answer", text="The Moon has no light of its own, it only bounces sunlight.")]]),
        learn("What you know now", "<p>Testing is practice, not a mark against you.</p>",
              remember=["Answer from memory first.", "Practise what you got wrong."]),
    ),
    lesson("explain-it-again", "Explain It Again", "Ask for a simpler version, an example or steps until it makes sense.",
        learn("Not clear? Ask again", "<p>A good study partner never minds repeating. Say <strong>what would help</strong>.</p>"
              + chat("Explain the water cycle", "In simple words")),
        learn("Three ways to ask", bullets("<strong>In simple words.</strong>", "<strong>Give an example.</strong>", "<strong>Step by step.</strong>"),
              code=["Explain the water cycle", "In simple words", "Give an example", "Step by step"], ai={},
              cheat=cheat(("In simple words", "Easier language"), ("Give an example", "Something to picture"), ("Step by step", "One thing at a time"))),
        quiz("You understand the words but cannot picture the idea. What should you ask for?", ["An example", "A louder reply", "A longer title", "A new topic"],
             "An example shows the idea in a real case."),
        fill("Complete the follow-ups.", ["In [[simple]] words", "Give an [[example]]", "[[Step]] by step"], ["faster", "colour"],
             "These three follow-ups ask for easier words, a real case and one thing at a time.", title="Ask again"),
        task("Your turn: keep asking", "<p>A visitor does not understand the water cycle. Help them.</p>"
             + steps("Ask Nibble to <strong>explain the water cycle</strong>.", "Ask for <strong>simple words</strong>.", "Ask for an <strong>example</strong>.", "Ask for it <strong>step by step</strong>.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about the water cycle", "Ask: Explain the water cycle.", pattern=r"water ?cycle"),
              check("reply_has", "Gets simple words", "Send: In simple words.", text="Water keeps moving"),
              check("reply_has", "Gets an example", "Send: Give an example.", text="Example: A puddle"),
              check("reply_kind", "Gets steps", "Send: Step by step.", part="steps")],
             ["Explain the water cycle", "In simple words", "Give an example", "Step by step"],
             "Send four short messages, one at a time.",
             poor=[["Explain the water cycle"], ["Explain the water cycle in simple words"]]),
        learn("Try it on a real AI", "<p>Follow-ups work elsewhere too.</p>"
              + real("Explain the water cycle in simple words, step by step, with one example. Then ask me one question to check I understand.",
                     "Is it easy to follow? Does it ask you a question? Check one step in a book or on a trusted website.")),
        learn("What you know now", "<p>Keep asking until you can explain it yourself.</p>",
              remember=["Say what would make it clearer.", "Check that you can now explain it."]),
    ),
    lesson("feedback-on-my-work", "Feedback on My Work", "Ask for comments on your draft and make the changes yourself.",
        learn("Ask for comments, not a rewrite", "<p><strong>Feedback</strong> is comments that help you improve. Ask what is good and what to fix.</p><!--term-->"
              + chat(DRAFT, replies=FEEDBACK) + "<p>Then <strong>you</strong> make the changes.</p>",
              terms=[term("Feedback", "Comments on what works and what to improve.", "Add an example")]),
        learn("Judge the feedback", "<p>Feedback can be wrong. Keep the advice that makes your work better, and check it if you are unsure.</p>"
              "<p>Nibble can only give set comments. A real AI can read your draft more closely. Take out names and other private details first.</p>"),
        quiz("Which request helps you learn to write better?", ["Tell me two things to improve", "Write it all again for me", "Do the whole task instead", "Make it sound like someone else"],
             "You learn when you make the changes yourself."),
        task("Your turn: improve a draft", "<p>Theo's draft has mistakes: <em>Bees is very importnt. They helps flowers.</em></p>"
             + steps("Tap the example message under the chat and send it.", "Read the feedback.",
                     "In <strong>My answer</strong>, write a better version yourself. Use at least 8 words, including <strong>bees</strong> and <strong>pollen</strong>.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for feedback", "Send the example message that starts Give me feedback.", pattern=r"feedback|check my|improve my"),
              check("answer_has", "Writes a better version", "Use at least 8 words with bees and pollen. Fix the verbs.",
                    pattern=r"(?=.*\bbees\b)(?=.*\bpollen\b)(?!.*\b(bees is|they helps|importnt)\b)" + LONG),
              check("own_words", "Writes it yourself", "Do not copy Nibble's comments.", max=0.5)],
             [DRAFT, act("answer", text="Bees are very important because they carry pollen between flowers.")],
             "Say Bees are, not Bees is. Then add what bees carry.", ai={"replies": FEEDBACK, "chips": [DRAFT], "answer": "Your improved version of the draft."},
             poor=[[DRAFT], [DRAFT, act("answer", text="Bees is very importnt. They helps flowers with pollen a lot.")]]),
        learn("What you know now", "<p>The draft is still yours, and now it is better.</p>",
              remember=["Ask for comments, not a rewrite.", "Decide which advice to use."]),
    ),
    lesson("section-6-quiz-and-project", "Section 6 Quiz and Project", "Check what you know, then build a study pack for one topic.",
        quiz("What makes AI a study partner?", ["It helps you understand while you do the work", "It writes everything you hand in", "It sits your tests for you", "It hides that you used it"],
             "You stay in charge of the learning."),
        quiz("What can happen to details in a summary?", ["Some are left out", "They are all kept", "They become longer", "They turn into pictures"],
             "Always compare with the original."),
        quiz("Which helps memory most?", ["Answering questions from memory", "Looking at the page once", "Colouring the whole page", "Saving the file twice"],
             "Bringing a fact back from memory strengthens it."),
        quiz("An explanation is too hard. What should you send?", ["In simple words", "Make it formal", "Make it harder", "Play a tune"],
             "Ask for the change you need."),
        quiz("What should you do about school rules on AI?", ["Find out and follow them", "Guess and hope for the best", "Ignore them at home", "Ask the AI to decide"],
             "Rules differ, so check with your school or teacher."),
        task("Project: a study pack", "<p>Pick one topic Nibble knows, such as bees, sleep or the Moon. Make a study pack for a visitor.</p>"
             + steps("Ask for an explanation <strong>in simple words</strong>.", "Ask for a <strong>mind map</strong>.", "Ask for a <strong>quiz</strong>.",
                     "In <strong>My answer</strong>, explain the topic in your own words (at least 15).", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for simple words", "Ask: Explain it in simple words, and name your topic.", pattern=r"simple|simply|easy|easier"),
              check("reply_kind", "Has a mind map", "Ask for a mind map about your topic.", part="mindmap"),
              check("reply_kind", "Has a quiz", "Ask for a quiz about your topic.", part="quiz"),
              check("answer_has", "Explains the topic in 15 words or more", "Write at least 15 words in My answer.", pattern=r"^\W*(\S+\s+){14,}\S+"),
              check("own_words", "Uses your own words", "Do not copy Nibble. Explain it your way.", max=0.4)],
             ["Explain bees in simple words", "Make a mind map about bees", "Quiz me on bees",
              act("answer", text="Bees go from flower to flower for food, and while they do it they help many plants to make new seeds.")],
             "Ask for simple words, then a mind map, then a quiz. Then write from memory.",
             ai={"answer": "Explain your topic for a visitor, in your own words."}, project=True,
             poor=[["Explain bees in simple words", "Make a mind map about bees", "Quiz me on bees"],
                   ["Make a mind map about bees", act("answer", text="Bees go from flower to flower for food, and while they do it they help many plants to make new seeds.")]]),
        learn("Pack ready", "<p>The visitor thanks you. In Section 7 you will see how AI is used in the wider world.</p>"),
    ),
]

if __name__ == "__main__":
    write(6, L)
