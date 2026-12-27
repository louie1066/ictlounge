"""AI course, Section 9: Privacy, Honesty and the Law. See ai_course_lib.py.
All people and places are made up. The law differs by country: nothing here is legal advice."""
from ai_course_lib import *


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


def flag(spot):
    return [act("flag", i=i) for i, s in enumerate(spot["sentences"]) if s.get("bad")]


PRIVATE = {"mode": "spot", "title": "Remove it before pasting", "hint": "Flag each sentence that should be taken out before this goes into an AI. The person and places are made up.",
           "sentences": [
               {"text": "Please help me write a letter asking to join a club."},
               {"text": "My name is Ruby Hart and I am 13.", "bad": True, "why": "A full name and age help to show who someone is."},
               {"text": "I live at 4 Pretend Lane, Port Willow.", "bad": True, "why": "A home address shows where to find someone."},
               {"text": "The club is about drawing and meets once a week."},
               {"text": "My friend Sam was crying at school because of trouble at home.", "bad": True, "why": "This is someone else's private story. It is not yours to share."},
               {"text": "Please make the letter polite and short."}]}

HONEST = {"mode": "sort", "title": "Honest or not?", "boxes": ["Honest", "Not honest"], "cards": [
    {"id": "copy", "text": "Handing in an AI's essay as your own work", "box": "Not honest"},
    {"id": "explain", "text": "Asking AI to explain a hard idea, when your school allows it", "box": "Honest"},
    {"id": "say", "text": "Telling your teacher that AI gave you ideas for a plan", "box": "Honest"},
    {"id": "hide", "text": "Using AI when the rule says no, and keeping quiet", "box": "Not honest"},
    {"id": "fake", "text": "Listing a book that the AI named but you never checked or read", "box": "Not honest"},
    {"id": "ask", "text": "Asking what the rule is before you use AI for homework", "box": "Honest"}]}

HARM = {"mode": "sort", "title": "What would you do?", "boxes": ["Good step", "Not a good step"], "cards": [
    {"id": "tell", "text": "Tell an adult you trust", "box": "Good step"},
    {"id": "keep", "text": "Keep the messages as evidence", "box": "Good step"},
    {"id": "pay", "text": "Send money quickly so the caller goes away", "box": "Not a good step"},
    {"id": "spread", "text": "Pass a fake picture of someone on to friends", "box": "Not a good step"},
    {"id": "report", "text": "Report it on the app or website", "box": "Good step"},
    {"id": "call", "text": "Hang up and ring your family on a number you know", "box": "Good step"},
    {"id": "back", "text": "Make a fake of the other person to get your own back", "box": "Not a good step"}]}

RULES = (r"(\b(i will|i'll|ill|i shall|i won't|i wont)\b.*){5}")
GOOD_RULES = ("I will keep passwords and addresses private. I will check important facts. I will say when AI helped me. "
              "I will ask before using other people's work. I will tell an adult if something worries me.")

L = [
    lesson("private-data", "Keep Private Data Out", "Take personal details out of a message before it goes to an AI.",
        learn("Think before you paste", "<p>A visitor wants an AI to improve a letter. The letter has their address in it.</p>"
              "<p>What you type into a real AI goes to a company. It may be saved, and people may see it. So take private things out before you paste.</p><!--term-->",
              terms=[term("Personal data", "Facts that show who someone is or how to reach them.", "A name with a home address")],
              image=pic("s9-remove-first-2.svg", "A letter with the name and address covered by black bars before it is pasted into an AI.")),
        learn("Swap, do not send", "<p>You can still get help. Put a <strong>placeholder</strong> where the private detail was, such as [name] or [town]. Add the real detail later on your own computer.</p><!--term-->"
              "<p>Photos, voice recordings and files can hold personal data too.</p>",
              terms=[term("Placeholder", "A stand-in that marks where a detail will go.", "[name]")],
              cheat=cheat(("Dear [name], ...", "Use a stand-in for names"))),
        quiz("Which is the safest thing to paste into an AI?", ["Please improve this letter from [name]", "Please improve this, and here is my password", "Here is my friend's address for the letter", "Here is a photo of my class with their names"],
             "The placeholder lets the AI help without learning who you are."),
        task("Your turn: clean the message", "<p>Flag each sentence that should be taken out before this is pasted. Then press <strong>Submit</strong>. Never type your own details.</p>",
             [check("flagged", "Flags the private sentences and nothing else", "Look for a name, an address and another person's private story.", all=True)],
             flag(PRIVATE), "Three sentences are private. One is about someone else.", ai=PRIVATE),
        learn("What you know now", "<p>The letter can still be written. It just starts with stand-ins.</p>",
              remember=["Take private details out before you paste.", "Use placeholders such as [name].", "Other people's details are private too."]),
    ),
    lesson("plagiarism", "Plagiarism and Your Own Words", "Learn what plagiarism is, how to write in your own words and how to say you used AI.",
        learn("Whose words are these?", "<p>Theo asks you for a short talk about bees. You could copy an AI's reply and read it out as yours. That would not be honest.</p><!--term-->"
              "<p>It does not matter whether the words came from a book, a website, a friend or an AI. Copying them and calling them yours misleads people.</p>",
              terms=[term("Plagiarism", "Using someone else's words or ideas and presenting them as your own.", "Copying a paragraph into your homework")]),
        learn("Four steps", steps("Read until you understand.", "Close or hide the text.", "Say the main idea the way you would tell a friend.", "Check the facts, and say where you got help.")
              + "<p>Changing a few words is not enough. If you use someone's exact words, put them in quotation marks and name the source.</p>",
              image=pic("s9-own-words-2.svg", "Four steps: read, hide the text, say it your way, then check facts and say where you got help.")),
        quiz("Which of these is plagiarism?", ["Copying an AI reply and calling it yours", "Quoting a line and naming who wrote it", "Explaining an idea after you understand it", "Saying that AI helped you to plan a talk"],
             "Presenting copied words as your own is plagiarism."),
        learn("Say how you used AI", "<p>A short note is enough. For example: <em>I asked an AI for facts about bees. I checked them in a library book and wrote the talk myself.</em></p>"
              "<p>Only write what is true. Your school may ask for more detail.</p>",
              code=["3 facts about bees"], ai={}),
        task("Your turn: say it your way", "<p>Prepare the start of Theo's talk.</p>"
             + steps("Ask Nibble for <strong>3 facts about bees</strong>.", "In <strong>My answer</strong>, explain one fact in your own words.",
                     "Add a sentence saying that you used <strong>AI</strong>. Write at least 15 words in total.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about bees", "Ask Nibble for 3 facts about bees.", pattern=r"\bbees?\b"),
              check("answer_has", "Says that AI helped", "Add a sentence with the word AI or Nibble, such as how it helped you.", pattern=r"\b(ai|a\.i|nibble)\b"),
              check("answer_has", "Writes 15 words or more about bees", "Write at least 15 words and mention bees.", pattern=r"(?=.*\b(bee|bees|hive|honey|nectar|pollen)\b)^\W*(\S+\s+){14,}\S+"),
              check("own_words", "Uses your own words", "Too much matches Nibble. Hide the reply and say it as you would to a friend.", max=0.3)],
             ["3 facts about bees", act("answer", text="Bees help many plants by moving pollen from flower to flower. I used AI for ideas and wrote this myself.")],
             "Read a fact, look away, then explain it. End with a short note about the AI.", ai={"answer": "Explain one fact your way, and say how AI helped."},
             poor=[["3 facts about bees"], ["3 facts about bees", act("answer", text="Bees are good.")],
                   [act("answer", text="Bees help many plants by moving pollen from flower to flower. I used AI for ideas and wrote this myself.")]]),
        learn("What you know now", "<p>Your talk sounds like you, because it is you.</p>",
              remember=["Plagiarism is passing off someone's work as yours.", "Write it your way after you understand it.", "Say truthfully how you used AI."]),
    ),
    lesson("school-rules-and-honesty", "School Rules and Honesty", "Find out what is allowed before you use AI for school work.",
        learn("Rules are not all the same", "<p>One teacher may allow AI for ideas. Another may not allow it at all for a test or a piece of work. Schools and clubs write their own rules, and rules change.</p>"
              "<p>If you are not sure, <strong>ask before you start</strong>.</p>"),
        learn("A good question to ask", "<p>\"Can I use AI for this work? If so, for which parts, and how should I say that I used it?\"</p>"
              "<p>Then keep your notes and drafts. They show the work you did.</p>"),
        quiz("You are not sure whether AI is allowed for a project. What should you do?", ["Ask your teacher before using it", "Use it and hope nobody notices", "Guess that it is always allowed", "Ask a friend to hand it in for you"],
             "Asking first keeps you honest and avoids trouble."),
        fill("Complete the card for the study corner.", ["[[Ask]] what the rule is.", "Keep your [[drafts]].", "Say [[honestly]] AI helped."], ["secretly", "never"],
             "Ask about the rule, keep your drafts and be honest about help."),
        task("Your turn: honest or not?", "<p>Sort these cards for the study corner. Then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Hiding, copying and listing things you never checked are not honest.")],
             put(HONEST), "Ask what you are hiding, and from whom. Honest help can be said out loud.", ai=HONEST),
        learn("What you know now", "<p>Honesty also protects your learning. If the AI does all the thinking, you do not get the practice.</p>",
              remember=["Rules differ, so check yours.", "Ask before you use AI for school work.", "Keep drafts and be open about help."]),
    ),
    lesson("copyright", "Copyright: Whose Is It?", "Think about who made a picture, song or story before you use it.",
        learn("Someone made it", "<p>Imani wants a drawing of a fox for a poster. She finds one online. Can she just use it?</p><!--term-->"
              "<p>In many countries, a creative work is protected as soon as it is made. Finding it online does not make it free to use.</p>"
              "<p>The law differs from country to country. This lesson is not legal advice.</p>",
              terms=[term("Copyright", "The right of a creator, or another owner, to control how a work is copied and shared.", "An artist's drawing")]),
        learn("Ways to stay on safe ground", bullets("Make your own picture.", "Ask the owner for permission.", "Use a work whose <strong>licence</strong> allows your use, and follow its conditions.", "Name the creator when asked to, or when it is the fair thing to do.")
              + "<!--term--><p>Naming the creator does not by itself give you permission. Some laws allow limited use, for example for study, but the limits differ.</p>",
              terms=[term("Licence", "Permission that says how a work may be used.", "Free to use if you name the artist")]),
        quiz("A classmate drew a poster you like. You want it on a club website. What should you do?", ["Ask for their permission", "Copy it, as you saw it at school", "Remove their name and use it", "Use it, as it is only a drawing"],
             "The person who made it can say yes or no."),
        learn("What about AI pictures?", "<p>AI learns from huge amounts of human work. People, companies and courts are still arguing about what is fair, and about who owns something that AI helped to make. The answers may differ by country.</p>"
              "<p>So read the rules of the tool you use. Do not ask it to copy a living artist's style or a well-known character for something you will publish.</p>"),
        fill("Complete Imani's checklist.", ["Who [[made]] it?", "Does the [[licence]] allow it?", "Or ask for [[permission]]."], ["battery", "weather"],
             "Find out who made it, read the licence and ask if you need to."),
        quiz("A picture online has no name and no licence. What is the safest choice?", ["Use a different picture that you may use", "Treat it as free for anyone to take", "Sign your own name in the corner", "Trim the edges and then use it"],
             "No name does not mean no owner."),
        learn("What you know now", "<p>Imani decides to draw her own fox.</p>",
              remember=["Online does not mean free to use.", "Check the licence or ask permission.", "Copyright law differs by country."]),
    ),
    lesson("illegal-and-harmful-uses", "Scams, Fakes and Getting Help", "Know how AI can be misused and what to do if it happens to you.",
        learn("When AI is used to hurt", "<p>Most people use AI for ordinary things. Some misuse it:</p>"
              + bullets("A <strong>scam</strong> message that reads smoothly and asks for money or passwords.", "A <strong>fake voice</strong> that sounds like someone in your family.", "A <strong>fake picture</strong> or video of a real person, made to embarrass or trick.")
              + "<!--term--><p>Many of these can break the law, but laws differ by country. They can cause real harm even when they are \"only a joke\".</p>",
              terms=[term("Scam", "A trick to get money, passwords or other details.", "A message saying you won a prize you never entered")]),
        learn("A call that sounds like family", "<p>A voice that sounds like a relative says: \"I am in trouble. Send money now, and tell nobody.\"</p>"
              "<p>Stop. Hang up. Ring that person, or another adult in your family, on a number you already know. Some families agree on a secret word to check.</p>"),
        quiz("A caller sounds like your cousin and asks for money at once. What should you do?", ["End the call and ring a number you know", "Send it quickly before they hang up", "Read out a password to prove it is you", "Keep it secret, as the caller asked"],
             "A voice can be faked. Check in a way the caller does not control."),
        learn("If it happens to you", "<p>If someone makes or shares a fake of you, or tricks you, it is <strong>not your fault</strong>.</p>"
              + steps("<strong>Tell</strong> an adult you trust.", "<strong>Keep</strong> evidence, such as messages, names of accounts and dates. Do not pass a fake picture around.", "<strong>Report</strong> it to the app or website. An adult can help you contact the school or the police.")
              + "<p>If someone is in danger now, call your local emergency number.</p>",
              image=pic("s9-get-help-2.svg", "Three steps if something bad happens: tell an adult, keep evidence and report it.")),
        task("Your turn: what would you do?", "<p>Sort these actions. Then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Good steps are to tell, keep, report and check. Do not pay or spread fakes.")],
             put(HARM), "Never pay, pass a fake on or fight back with another fake.", ai=HARM),
        learn("What you know now", "<p>You can now give calm advice at the desk.</p>",
              remember=["AI can be used to fake words, voices and pictures.", "Check with a number you already know.", "Tell an adult, keep evidence and report."]),
    ),
    lesson("my-ai-rules", "My AI Rules", "Write five rules of your own for using AI.",
        learn("Rules you can keep", "<p>Theo wants a card that helpers can read in half a minute. Good rules are short and say what you will do.</p>"
              + table(["Weak rule", "Clear rule"], ["Be careful", "I will keep my address private"], ["AI is bad", "I will check important facts"])),
        learn("Ideas for your five", bullets("What will you keep private?", "How will you check an answer?", "How will you be honest about help?", "What will you do with other people's work?", "What will you do if something worries you?")),
        quiz("Which rule is the clearest?", ["I will check health facts with an adult", "I will try to be quite good with things", "AI is sometimes a bit of a problem", "Everyone knows what to do anyway"],
             "A clear rule says what you will do and when."),
        task("Your turn: write your rules", "<p>Write <strong>five rules</strong> in <strong>My answer</strong>.</p>"
             + steps("Start each rule with <strong>I will</strong>. You can write <em>I will not</em> too.",
                     "Include a rule about keeping something <strong>private</strong> (or your <strong>password</strong> or <strong>personal</strong> data).",
                     "Include a rule that uses the word <strong>check</strong>.", "Press <strong>Submit</strong>."),
             [check("answer_has", "Has five rules that start with I will", "Write five rules. Start each one with I will.", pattern=RULES),
              check("answer_has", "Has a rule about privacy", "Use the word private, personal or password in one rule.", pattern=r"\b(private|privacy|personal|passwords?)\b"),
              check("answer_has", "Has a rule about checking", "Use the word check in one rule.", pattern=r"\bcheck(s|ed|ing)?\b")],
             [act("answer", text=GOOD_RULES)], "Answer the five questions about privacy, checking, honesty, other people's work and worries.",
             ai={"answer": "My five AI rules. Start each one with I will."},
             poor=[[act("answer", text="I will keep passwords private. I will check facts.")]]),
        learn("What you know now", "<p>Rules that you write yourself are easier to remember.</p>",
              remember=["Good rules are short and clear.", "Say what you will do.", "Look at your rules again as tools change."]),
    ),
    lesson("section-9-quiz-and-project", "Section 9 Quiz and Project", "Check what you know, then write safety advice for visitors.",
        quiz("What should you do before pasting a letter into an AI?", ["Take out the private details", "Add your password at the end", "Put in your friends' full names", "Attach a photo of your home"],
             "Placeholders let you get help without sharing personal data."),
        quiz("What is plagiarism?", ["Showing someone's work as your own", "Asking a teacher about a rule", "Naming the book you got a fact from", "Writing an idea in your own way"],
             "It does not matter whether the work came from a person or an AI."),
        quiz("You find a song online. What can you be sure of?", ["Being online does not make it free", "Anyone may use it in any way", "It has no owner if no name is shown", "The same law covers it everywhere"],
             "Check the licence or ask. Laws differ by country."),
        quiz("Someone shares a fake picture of a classmate. What is a good step?", ["Tell a trusted adult and do not share it", "Send it on so that others can judge", "Make a fake of the sender in return", "Wait and hope that it goes away"],
             "Telling an adult gets help. Sharing it adds to the harm."),
        quiz("Your school allows AI for ideas only. Which is honest?", ["Get ideas, then write it yourself", "Let the AI write it all for you", "Copy a reply and change two words", "Use it for everything and say nothing"],
             "Stay inside the rule and be open about how you used AI."),
        task("Project: advice for visitors", "<p>Imani wants a short safety note for the desk.</p>"
             + steps("Ask Nibble for <strong>3 tips</strong> on <strong>staying safe online</strong>.",
                     "In <strong>My answer</strong>, write your own advice. Say what to keep <strong>private</strong> and to tell an <strong>adult</strong> if something is wrong. Use at least 15 words.",
                     "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks about staying safe online", "Ask: 3 tips for staying safe online.", pattern=r"\b(safe|safety)\b"),
              check("answer_has", "Says what to keep private", "Use the word private and say what it covers.", pattern=r"\bprivate\b"),
              check("answer_has", "Says to tell an adult", "Tell the reader to speak to an adult.", pattern=r"\b(adults?|parent|carer|teacher)\b"),
              check("answer_has", "Writes 15 words or more", "Write at least 15 words.", pattern=r"^\W*(\S+\s+){14,}\S+"),
              check("own_words", "Uses your own words", "Too much matches Nibble. Write it as you would say it.", max=0.3)],
             ["3 tips for staying safe online", act("answer", text="Keep your address and passwords private. If a message scares or rushes you, show an adult you trust.")],
             "Ask for the tips, then write two short sentences of your own.", ai={"answer": "Your safety note, in your own words."}, project=True,
             poor=[["3 tips for staying safe online"], ["3 tips for staying safe online", act("answer", text="Keep things private and tell an adult.")],
                   [act("answer", text="Keep your address and passwords private. If a message scares or rushes you, show an adult you trust.")]]),
        learn("The note is on the desk", "<p>Visitors now have clear advice. In Section 10 you will build small AI projects of your own.</p>"),
    ),
]
if __name__ == "__main__":
    write(9, L)
