"""AI course, Section 7: AI in the Wider World. See ai_course_lib.py."""
from ai_course_lib import *


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


HEALTH = {"mode": "sort", "title": "Who does what?", "boxes": ["AI can help", "A person decides"], "cards": [
    {"id": "scan", "text": "Mark parts of an X-ray for a doctor to look at", "box": "AI can help"},
    {"id": "notes", "text": "Write a first draft of notes from a visit", "box": "AI can help"},
    {"id": "treat", "text": "Choose a patient's treatment with them", "box": "A person decides"},
    {"id": "sign", "text": "Check the draft notes and sign them off", "box": "A person decides"},
    {"id": "news", "text": "Tell a family serious news with care", "box": "A person decides"},
    {"id": "remind", "text": "Guess which patients may need a reminder", "box": "AI can help"}]}

TOMATO = {"mode": "train", "features": ["Redness", "Softness"], "labels": ["Pick now", "Leave it"],
          "items": [{"id": "a", "text": "Deep red and a little soft", "features": [0.9, 0.7]},
                    {"id": "b", "text": "Green and very hard", "features": [0.1, 0.1]},
                    {"id": "c", "text": "Red and slightly soft", "features": [0.8, 0.6]},
                    {"id": "d", "text": "Yellow green and firm", "features": [0.3, 0.2]},
                    {"id": "e", "text": "Bright red and soft", "features": [0.95, 0.8]},
                    {"id": "f", "text": "Pale orange and hard", "features": [0.4, 0.2]}],
          "tests": [{"id": "t1", "text": "Dark red and soft", "features": [0.85, 0.75], "label": "Pick now"},
                    {"id": "t2", "text": "Light green and hard", "features": [0.2, 0.1], "label": "Leave it"},
                    {"id": "t3", "text": "Red and fairly soft", "features": [0.75, 0.65], "label": "Pick now"},
                    {"id": "t4", "text": "Greenish and firm", "features": [0.25, 0.25], "label": "Leave it"}]}
TOMATO_TAGS = [act("tag", id=i, label="Pick now" if i in "ace" else "Leave it") for i in "abcdef"]

ENERGY = {"mode": "sort", "title": "Worth it, or a waste?", "boxes": ["A sensible use", "Think again"], "cards": [
    {"id": "sum", "text": "Asking a large AI to add 2 and 2, when a calculator is at hand", "box": "Think again"},
    {"id": "fifty", "text": "Making 50 pictures for fun and keeping none of them", "box": "Think again"},
    {"id": "trans", "text": "Translating a safety notice, then asking a speaker to check it", "box": "A sensible use"},
    {"id": "plan", "text": "Asking one clear question to plan your revision", "box": "A sensible use"},
    {"id": "again", "text": "Pressing try again 20 times without changing the prompt", "box": "Think again"},
    {"id": "alt", "text": "Drafting picture descriptions for blind readers, then checking them", "box": "A sensible use"}]}

IDEAS = {"mode": "sort", "title": "Judge Theo's three ideas", "boxes": ["Try it, with checks", "Needs a big rethink"],
         "answer": "Pick one idea. Write one benefit and one risk. Use the words benefit and risk.", "cards": [
             {"id": "books", "text": "AI suggests books from past loans. Each reader still chooses.", "box": "Try it, with checks"},
             {"id": "ban", "text": "A camera AI bans visitors who look suspicious. No person checks.", "box": "Needs a big rethink"},
             {"id": "caps", "text": "AI adds live captions to talks. A volunteer fixes names afterwards.", "box": "Try it, with checks"}]}

L = [
    lesson("ai-in-health", "AI in Health", "See how AI can help doctors and nurses, and why people still decide.",
        learn("A second pair of eyes", "<p>Imani is making a display called <strong>AI in the Wider World</strong>. She starts with health.</p>"
              "<p>A doctor looks at many X-rays in a day. AI that has learned from thousands of labelled pictures can mark places that need a closer look. This is <strong>machine learning</strong>: software that finds patterns in examples.</p>"
              "<p>The <strong>benefit</strong> is that it can help people spot problems sooner. The <strong>risk</strong> is that it can miss a problem, or mark one that is not there.</p>",
              image=pic("s7-wider-world-2.svg", "Four places AI is used: a hospital X-ray, a car on a road, a video with captions and a field of crops.")),
        learn("Benefit and risk", "<p>In every lesson of this section you will ask two questions.</p><!--term--><!--term-->"
              "<p>A tool can have a large benefit and still have a real risk. A fair judge looks at both.</p>",
              terms=[term("Benefit", "A good thing that something brings.", "Problems are found sooner"),
                     term("Risk", "Something that could go wrong.", "A problem is missed")]),
        quiz("An AI marks a spot on an X-ray. What should happen next?", ["A trained person checks it", "The patient is treated at once", "The mark is taken as certain", "The picture is thrown away"],
             "The mark is a suggestion. A trained person looks at the picture and the patient before deciding."),
        task("Your turn: who does what?", "<p>Sort the jobs for the display. Some are suitable for AI to help with. Others need a person to decide. Then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Choosing, signing off and caring for people are jobs for a person.")],
             put(HEALTH), "AI can mark, draft and guess. A person checks, chooses and cares.", ai=HEALTH),
        learn("What you know now", "<p>AI in health is a helper, not the person in charge. For your own health, talk to an adult or a health worker, not only to a chatbot.</p>",
              remember=["AI can help spot patterns in medical pictures.", "A trained person checks and decides.", "Ask about the benefit and the risk."]),
    ),
    lesson("ai-on-the-move", "AI in Transport", "Find out how maps, cars and buses use AI.",
        learn("How long will it take?", "<p>A map app guesses your journey time. It can learn from how fast traffic moved on the same roads before, and how fast it is moving now. This kind of AI <strong>predicts</strong>: it makes a sensible guess about what comes next.</p><!--term-->"
              "<p>The <strong>benefit</strong> is better planning. The <strong>risk</strong> is that a sudden crash or flood can make the guess wrong.</p>",
              terms=[term("Prediction", "A guess about what will happen, based on patterns.", "Your bus will be 5 minutes late")]),
        learn("Cars that watch the road", "<p>Many newer cars have cameras and sensors that can warn the driver, or brake in an emergency. Some of this uses machine learning to recognise people, bikes and other cars.</p>"
              "<p>By 2026, taxis with no driver at the wheel were carrying passengers in some cities, for example in the USA and China. Most cars still need a driver who pays attention all the time.</p>"
              "<p><strong>Benefit:</strong> a warning may prevent a crash. <strong>Risk:</strong> a driver may trust the car too much.</p>"),
        quiz("A car can brake by itself in an emergency. What should the driver still do?", ["Watch the road the whole time", "Read messages on long roads", "Close their eyes for a moment", "Turn off all the warnings"],
             "These features are there to help. The driver stays responsible."),
        fill("Complete Imani's card about transport.", ["A map [[predicts]] the time.", "A camera can [[warn]] us.", "A [[driver]] pays attention."], ["paints", "sleeps"],
             "A map predicts, a camera can warn and the driver still pays attention."),
        quiz("Why can a journey time guess be wrong?", ["Something new and unusual can happen", "Maps never use any information", "Traffic moves the same speed every day", "The phone decides how fast you drive"],
             "A prediction is based on patterns. A sudden event may not fit them."),
        learn("What you know now", "<p>Transport AI mostly spots things and makes predictions.</p>",
              remember=["A prediction is a guess from patterns.", "Car features help the driver, and can fail."]),
    ),
    lesson("shops-and-streaming", "Shops and Streaming", "Learn how apps suggest what to watch or buy, and build a tiny suggester.",
        learn("You might also like", "<p>A video app suggests another video. A shop suggests another item. These are <strong>recommendations</strong>.</p><!--term-->"
              "<p>Large apps often use machine learning. It looks for patterns: people who watched what you watched also enjoyed these other things.</p>",
              terms=[term("Recommendation", "A suggestion of something you might like.", "Because you watched a film about bees")],
              image=pic("s7-recommend-2.svg", "What you watched goes into software that finds patterns from many people, and a suggestion comes out.")),
        learn("Good and not so good", "<p><strong>Benefit:</strong> you find things you like without searching for hours.</p>"
              "<p><strong>Risk:</strong> you may see more and more of the same thing. The app may also be built to keep you watching longer, or to sell you more. It learns from what you do, so it holds information about you.</p>"),
        quiz("An app only shows you videos like the ones you watched. What is a risk?", ["You may miss other ideas and views", "You will find videos you enjoy", "The videos will play without sound", "The app will forget what you watched"],
             "If you only see more of the same, you can miss other things. Search for something new now and then."),
        task("Your turn: a tiny book suggester", "<p>Theo wants a suggester for the library. You will build it with <strong>rules</strong> that you write. Real apps learn their patterns from data instead.</p>"
             + steps("Add a rule. In the word box type <strong>bees</strong>. In the reply box type <strong>Try The Busy Hive</strong>.",
                     "Add a rule. Word: <strong>volcanoes</strong>. Reply: <strong>Try Fire Mountain</strong>.",
                     "Type <em>I like bees</em> in the message box to test it.", "Press <strong>Submit</strong>.")
             + "<p>Both book titles are made up.</p>",
             [check("rules", "Suggests The Busy Hive for bees", "Add a rule with the word bees and the reply Try The Busy Hive.", tests=[{"in": "I like bees", "has": "Busy Hive"}]),
              check("rules", "Suggests Fire Mountain for volcanoes", "Add a rule with the word volcanoes and the reply Try Fire Mountain.", tests=[{"in": "I like volcanoes", "has": "Fire Mountain"}])],
             [act("addRule", when="bees", say="Try The Busy Hive."), act("addRule", when="volcanoes", say="Try Fire Mountain.")],
             "Each rule needs one word to look for and one reply. Type the titles as shown.", ai={"mode": "rules", "else": "Tell me a topic you like."},
             poor=[[act("addRule", when="bees", say="Try The Busy Hive.")]]),
        learn("What you know now", "<p>Your suggester knows two rules. A real one finds its patterns in the choices of huge numbers of people.</p>",
              remember=["A recommendation is a suggestion made for you.", "It often learns from what people watch or buy.", "You can choose something else."]),
    ),
    lesson("language-and-access", "Language and Access", "See how captions, translation and screen readers help people join in.",
        learn("Joining in", "<p>A visitor at Imani's talk cannot hear well. <strong>Captions</strong> show the words on a screen. AI can write them while the speaker talks.</p><!--term-->"
              "<p>Another visitor is learning English. AI can <strong>translate</strong>: it turns words from one language into another.</p>"
              "<p><strong>Benefit:</strong> more people can take part. <strong>Risk:</strong> names, unusual words and some accents may come out wrong.</p>",
              terms=[term("Captions", "Words on a screen that show what is being said.", "Text under a video")]),
        learn("Reading aloud", "<p>A <strong>screen reader</strong> is software that reads out what is on a screen. Many blind people use one. It is not always AI.</p><!--term-->"
              "<p>A picture needs a short written description, so the screen reader has something to say. AI can suggest one. A person should check that it is right.</p>",
              terms=[term("Screen reader", "Software that reads the screen aloud or sends it to a braille display.", "It reads a web page to you")]),
        quiz("AI writes live captions for a talk about a town called Port Willow. What is wise?", ["Check names and fix any mistakes", "Trust every word without looking", "Turn the captions off for everyone", "Ask the speaker to stop talking"],
             "Captions help a lot, but names are easy to get wrong."),
        learn("Ask for easier words", "<p>You can also ask an AI to say something in a simpler way. Try it with Nibble.</p>",
              code=["Explain the water cycle", "Explain it in simple words"], ai={},
              cheat=cheat(("Explain it in simple words", "Asks for easier language"))),
        task("Your turn: make it easy to read", "<p>A visitor wants to understand the water cycle. They find long words hard.</p>"
             + steps("Ask Nibble to explain <strong>the water cycle</strong> in <strong>simple words</strong>.", "Ask for it as <strong>3 bullet points</strong>.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about the water cycle", "Name the topic: the water cycle.", pattern=r"\bwater cycle\b"),
              check("prompt_has", "Asks for simple words", "Ask for it in simple words.", pattern=r"\b(simple|simply|simpler|easy|easier|plain)\b"),
              check("reply_kind", "Gets a list", "Ask for 3 bullet points.", part="list")],
             ["Explain the water cycle in simple words", "Make that 3 bullet points"], "Try: Explain the water cycle in simple words. Then ask for 3 bullet points.",
             poor=[["Explain the water cycle"], ["Explain the water cycle in simple words"]]),
        learn("What you know now", "<p>AI can remove some barriers, if someone checks the result.</p>"
              + real("Explain how captions help people, in 3 short points and simple words.", "Are the words easy? Is anything missing that you can think of?"),
              remember=["Captions show speech as text.", "Translation changes one language into another.", "People should check important text."]),
    ),
    lesson("farming-and-nature", "Farming and Nature", "Train a sorter like the ones that help growers, and see how AI helps count wildlife.",
        learn("Cameras in the field", "<p>Some farms use cameras with AI. They can help tell weeds from crops, or find fruit that is ready to pick.</p>"
              "<p>People who study wildlife use AI too. It can sort thousands of photos from cameras left in the woods, and suggest which animal is in each one.</p>"
              "<p><strong>Benefit:</strong> it saves a lot of time. <strong>Risk:</strong> it can make mistakes in fog, shade or with something it has not seen before.</p>"),
        learn("It learns from labels", "<p>To build a sorter, people give it examples with the right answer attached. Each answer is called a <strong>label</strong>.</p><!--term-->"
              "<p>The sorter compares a new item with what it learned for each label. Then it picks the closest one.</p>",
              terms=[term("Label", "The right answer attached to an example.", "Pick now")]),
        quiz("A wildlife sorter was trained only on daytime photos. When is it most likely to fail?", ["On photos taken at night", "On photos taken at noon", "On copies of its examples", "On bright, clear photos"],
             "Night photos look very different from what it learned."),
        task("Your turn: is the tomato ready?", "<p>A community garden wants a tomato sorter.</p>"
             + steps("Label each of the 6 examples <strong>Pick now</strong> or <strong>Leave it</strong>. Ripe tomatoes are red and a bit soft.", "Press <strong>Train</strong>.", "Press <strong>Test</strong>.", "Press <strong>Submit</strong>."),
             [check("accuracy", "The sorter gets every test right", "Label the red, soft tomatoes Pick now and the hard or green ones Leave it. Then press Train and Test.", min=100)],
             TOMATO_TAGS + [act("train"), act("test")], "Three of the examples are ripe and three are not.", ai=TOMATO),
        learn("What you know now", "<p>Your sorter worked on these tests. A real farm would test with many more, in all kinds of light.</p>",
              remember=["AI can sort pictures of plants and animals.", "It learns from labelled examples.", "It may fail on things it has not seen."]),
    ),
    lesson("jobs-and-creativity", "Jobs and Creativity", "Think about how AI changes work, and use it to start ideas that you then shape.",
        learn("Tasks change", "<p>A job is made of many <strong>tasks</strong>. AI may do some of them, such as sorting emails or writing a first draft. People may then spend more time on other tasks.</p>"
              "<p>Some work may shrink and new work may appear. Nobody knows exactly how much, so be careful with big claims.</p>"
              "<p><strong>Benefit:</strong> less time on dull tasks. <strong>Risk:</strong> some people may lose work or need to learn new skills.</p>"),
        quiz("A headline says every job will be gone by next year. What is a fair reply?", ["Nobody can know that, so ask for evidence", "It is certain because it is a headline", "It is true because AI can write emails", "No task anywhere will ever change"],
             "AI is changing some tasks. A claim about every job by a set date needs strong evidence."),
        learn("Ideas are a starting point", "<p>Artists, writers and planners can ask AI for ideas. This is <strong>generative AI</strong>: AI that makes new text, pictures or sound.</p>"
              "<p>A useful habit is to take one idea and change it, using what you know about the people it is for.</p>",
              code=["6 ideas for a book club"], ai={},
              cheat=cheat(("6 ideas for a book club", "Asks for a set number of ideas"))),
        task("Your turn: make an idea your own", "<p>Theo needs one activity for the library.</p>"
             + steps("Ask Nibble for <strong>6 ideas</strong> for a <strong>book club</strong> or a <strong>farm trip</strong>.",
                     "Pick one idea. In <strong>My answer</strong>, say how you would change it and why. Use the word <strong>because</strong> and at least 12 words.",
                     "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for ideas", "Ask for ideas for a book club or a farm trip.", pattern=r"(?=.*\bideas?\b)(?=.*\b(book club|farm)\b)"),
              check("reply_kind", "Gets a list of ideas", "Ask like this: 6 ideas for a book club.", part="list"),
              check("answer_has", "Gives a reason in 12 words or more", "Write at least 12 words and use the word because.", pattern=r"(?=.*\bbecause\b)^\W*(\S+\s+){11,}\S+"),
              check("own_words", "Uses your own words", "Do not copy the idea. Say your change in your own way.", max=0.5)],
             ["6 ideas for a book club", act("answer", text="I would let each table pick its own story, because people join in more when they have a say.")],
             "Describe one change, then give your reason after the word because.", ai={"answer": "How would you change one idea, and why?"},
             poor=[["6 ideas for a book club"], ["6 ideas for a book club", act("answer", text="Because it is good.")],
                   [act("answer", text="I would let each table pick its own story, because people join in more when they have a say.")]]),
        learn("What you know now", "<p>The idea came from Nibble, but the choice and the change were yours.</p>",
              remember=["AI changes some tasks within jobs.", "Big claims about the future need evidence.", "Shape AI ideas with what you know."]),
    ),
    lesson("energy-and-cost", "Energy and Cost", "Take a fair look at what it takes to run AI.",
        learn("Behind the screen", "<p>Your question to an online AI travels to large computers in a building called a <strong>data centre</strong>. Those computers use electricity. Many data centres also use water to stay cool.</p><!--term-->"
              "<p>Training a large AI takes a lot of energy. Using it takes some too, each time. Making pictures or video usually takes more than a short line of text.</p>",
              terms=[term("Data centre", "A building full of computers that store data and do work for people far away.", "Where an online AI runs")]),
        learn("A fair view", "<p>One person's question is small. Millions of people asking all day adds up.</p>"
              "<p>AI may also help to save energy, for example by helping to plan when a building needs heating. So the fair question is: <strong>is this use worth it?</strong></p>",
              image=pic("s7-benefit-risk-2.svg", "A balance scale with benefits on one side, such as time saved and wider access, and costs on the other, such as electricity, water and mistakes.")),
        quiz("Which usually takes the most computer work?", ["Making a video with AI", "Asking a short question", "Reading a saved reply", "Closing the chat window"],
             "A video has many pictures to make. A short text reply is much less work."),
        fill("Complete the display card.", ["A data [[centre]] runs AI.", "It uses [[electricity]].", "Is the use [[worth]] it?"], ["paper", "farm"],
             "AI runs in data centres, which use electricity. Ask whether each use is worth it."),
        task("Your turn: worth it?", "<p>Sort these uses of AI for the display. Then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Does the use help someone, or could a simpler tool or one good prompt do it?")],
             put(ENERGY), "A use that helps someone and is checked is sensible. Repeats that nobody needs are waste.", ai=ENERGY),
        learn("What you know now", "<p>You do not have to stop using AI to use it with care.</p>",
              remember=["Online AI runs in data centres that use energy.", "A clear prompt can save many tries.", "Use a simpler tool when it will do."]),
    ),
    lesson("section-7-quiz-and-project", "Section 7 Quiz and Project", "Check what you know, then judge three ideas for the library.",
        quiz("Which sentence about AI in health is fair?", ["It can help, and a trained person checks", "It is always right, so no checks are needed", "It has no use of any kind in hospitals", "It cares about patients as a nurse does"],
             "AI can support health workers. It does not replace their checks or their care."),
        quiz("What is a recommendation?", ["A suggestion of something you may like", "A list of every item in a shop", "A rule that nobody can ignore", "A bill for what you have watched"],
             "Recommendations are suggestions. You can always choose something else."),
        quiz("Who is helped most directly by live captions?", ["A person who cannot hear well", "A person who has no screen", "A car that is being parked", "A tomato that is not yet ripe"],
             "Captions put spoken words on a screen."),
        quiz("A garden sorter learned only from red tomatoes. A yellow kind arrives. What may happen?", ["It may sort them wrongly", "It will learn them at once", "It will turn them red", "It is sure to be correct"],
             "It has no examples of yellow tomatoes, so its pattern may not fit."),
        quiz("What is a sensible way to use less energy with AI?", ["Write one clear prompt and check it", "Ask the same thing many times over", "Make lots of pictures and delete them", "Use a large AI for every tiny sum"],
             "A clear prompt means fewer tries."),
        task("Project: judge three ideas", "<p>Theo has three ideas. Help the library choose.</p>"
             + steps("Put each idea in a box.", "In <strong>My answer</strong>, pick one idea. Write one <strong>benefit</strong> and one <strong>risk</strong> of it. Use both of those words and at least 12 words.", "Press <strong>Submit</strong>."),
             [check("sorted", "Every idea is judged well", "An idea that punishes people with no human check needs a big rethink."),
              check("answer_has", "Names a benefit", "Use the word benefit and say what it is.", pattern=r"\bbenefits?\b"),
              check("answer_has", "Names a risk", "Use the word risk and say what could go wrong.", pattern=r"\brisks?\b"),
              check("answer_has", "Writes 12 words or more", "Write at least 12 words.", pattern=r"^\W*(\S+\s+){11,}\S+")],
             put(IDEAS) + [act("answer", text="One benefit of captions is that more people can follow. One risk is that names come out wrong.")],
             "Ask of each idea: who does it help, what could go wrong and does a person check?", ai=IDEAS, project=True,
             poor=[put(IDEAS), put(IDEAS) + [act("answer", text="benefit risk")]]),
        learn("The display is ready", "<p>Imani pins up your work. Next, in Section 8, you will find out how AI can be unfair, and how false information spreads.</p>"),
    ),
]
if __name__ == "__main__":
    write(7, L)
