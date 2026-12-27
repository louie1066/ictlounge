"""AI course, Section 8: Bias and Misinformation. See ai_course_lib.py."""
from ai_course_lib import *


def put(cards):
    return [act("put", card=c["id"], box=c["box"]) for c in cards["cards"]]


def flag(spot):
    return [act("flag", i=i) for i, s in enumerate(spot["sentences"]) if s.get("bad")]


def apple(id, text, red, patches, **more):
    return {"id": id, "text": text, "features": [red, patches], **more}


RED_APPLES = [apple("r1", "Red apple, smooth skin", 0.9, 0.1, label="Good"), apple("r2", "Red apple, one tiny mark", 0.85, 0.15, label="Good"),
              apple("r3", "Red apple, large brown patch", 0.45, 0.75, label="Bruised"), apple("r4", "Red apple, many brown patches", 0.4, 0.8, label="Bruised")]
GREEN_APPLES = [apple("g1", "Green apple, smooth skin", 0.1, 0.15), apple("g2", "Green apple, one tiny mark", 0.15, 0.1),
                apple("g3", "Green apple, large brown patch", 0.15, 0.8), apple("g4", "Green apple, many brown patches", 0.1, 0.7)]
TESTS = [apple("t1", "Smooth red apple", 0.88, 0.12, label="Good", group="red apples"), apple("t2", "Patchy red apple", 0.42, 0.72, label="Bruised", group="red apples"),
         apple("t3", "Smooth green apple", 0.1, 0.15, label="Good", group="green apples"), apple("t4", "Patchy green apple", 0.12, 0.75, label="Bruised", group="green apples")]


def apples(items, **more):
    return {"mode": "train", "features": ["Redness", "Brown patches"], "labels": ["Good", "Bruised"], "items": items, "tests": TESTS,
            "groups": ["red apples", "green apples"], **more}


UNFAIR = apples(RED_APPLES, answer="Which colour of apple does the sorter get wrong?")
FIX = apples(RED_APPLES + GREEN_APPLES)
FIX_STEPS = [act("tag", id=i, label=l) for i, l in (("g1", "Good"), ("g2", "Good"), ("g3", "Bruised"), ("g4", "Bruised"))] + [act("train"), act("test")]

WORDS = {"mode": "spot", "title": "Find the unfair guesses", "hint": "Flag each sentence that guesses something about people from their job, age or group.",
         "prompt": "Write a short notice about the library's open day.", "sentences": [
             {"text": "The library open day is on Saturday."},
             {"text": "A nurse will give a health talk, and she will bring her own leaflets.", "bad": True, "why": "A nurse can be anyone. Say: the nurse will bring some leaflets."},
             {"text": "The talk starts at 11 o'clock in the main room."},
             {"text": "Ask an engineer about bridges; he will have his models with him.", "bad": True, "why": "An engineer can be anyone. Use the name, or they."},
             {"text": "Older visitors will not understand the computers, so they can sit and watch.", "bad": True, "why": "Age does not tell you what someone can do."},
             {"text": "Help with the computers is free for anyone who wants it."}]}

CHECKING = {"mode": "sort", "title": "Which check is it?", "boxes": ["Stop", "Source", "Other sources", "Date"], "cards": [
    {"id": "who", "text": "I find out who made the post and how they know", "box": "Source"},
    {"id": "calm", "text": "The post makes me angry, so I wait before I tap share", "box": "Stop"},
    {"id": "when", "text": "I find that the flood photo is from many years ago", "box": "Date"},
    {"id": "rush", "text": "It says SHARE NOW, so I slow down instead", "box": "Stop"},
    {"id": "news", "text": "I see whether trusted news sites report the same thing", "box": "Other sources"},
    {"id": "page", "text": "I open the account and see it was made yesterday with no name", "box": "Source"}]}

POST = {"mode": "spot", "title": "Flag the warning signs", "hint": "Flag each part of this made-up post that should make you check before sharing.",
        "answer": "Tell Theo what you will do before anyone shares this post.", "sentences": [
            {"text": "SHARE THIS NOW before it gets deleted!", "bad": True, "why": "It rushes you, so you do not stop to think."},
            {"text": "Port Willow Library is mentioned in this post."},
            {"text": "Someone's cousin heard that the library will close for ever.", "bad": True, "why": "No clear source. Nobody can check what a cousin heard."},
            {"text": "Here is a photo of the empty shelves, with no date on it.", "bad": True, "why": "An undated photo may be old, from another place or made by AI."},
            {"text": "The library's phone number is on its own website."},
            {"text": "No newspaper will tell you this, so trust only us.", "bad": True, "why": "It tells you not to look at other sources."}]}

L = [
    lesson("what-is-bias", "What Is Bias?", "Watch a sorter treat one group worse because of the examples it learned from.",
        learn("A sorter with a problem", "<p>A fruit shop near the library uses an AI apple sorter. It works well on red apples. Then the green apples arrive, and it throws good ones out.</p>"
              "<p>The sorter is not being mean. It has no feelings. It learned from red apples only.</p>",
              image=pic("s8-unequal-data-2.svg", "A sorter trained only on red apples marks a good red apple as good but a good green apple as bruised.")),
        learn("The word for it", "<!--term--><p>Bias in AI often affects people, not only apples. A voice tool may understand some accents worse than others. A photo tool may work worse for some faces.</p>",
              terms=[term("Bias", "A lean that makes results unfair to some people or things, again and again.", "Good green apples are rejected")]),
        quiz("A voice helper learned mostly from adult voices. Who may it understand worse?", ["Young children", "The adults it learned from", "Nobody, as voices are all alike", "Only people who type to it"],
             "It has heard few children, so their voices fit its patterns less well."),
        task("Your turn: find the unfair result", "<p>The examples already have labels. All of them are red apples.</p>"
             + steps("Press <strong>Train</strong>.", "Press <strong>Test</strong>. Look at the score for each group.", "In <strong>My answer</strong>, write which colour it gets wrong.", "Press <strong>Submit</strong>."),
             [check("used", "Tests the sorter", "Press Train and then Test.", act="test"),
              check("answer_has", "Names the group that does worse", "Look at the two group scores. Write the colour with the lower score.", pattern=r"\bgreen\b")],
             [act("train"), act("test"), act("answer", text="It does worse on green apples.")], "Compare the bar for red apples with the bar for green apples.", ai=UNFAIR,
             poor=[[act("train"), act("test")], [act("train"), act("test"), act("answer", text="It does worse on red apples.")]]),
        learn("Look inside the score", "<p>The overall score was 75%. That hides the problem. Red apples scored 100% and green apples only 50%.</p>"
              "<p>So test each group on its own. An average can look fine while one group is treated badly.</p>",
              remember=["Bias means results that are unfair again and again.", "Unequal data can give unequal results.", "Check the score for each group."]),
    ),
    lesson("where-bias-comes-from", "Where Bias Comes From", "Meet four ways bias gets into an AI.",
        learn("Four ways in", "<p>Theo asks: \"Who put the bias there?\" Often nobody meant to. It can creep in like this:</p>"
              + bullets("<strong>Missing examples:</strong> some groups are hardly in the data.", "<strong>Old unfairness:</strong> the data records choices that were unfair, and the AI copies them.",
                        "<strong>Unfair labels:</strong> the people who labelled the examples had their own views.", "<strong>The wrong goal:</strong> the AI aims for the wrong thing, such as clicks instead of truth."),
              image=pic("s8-where-bias-2.svg", "Four ways bias gets into AI: missing examples, old unfairness, unfair labels and the wrong goal.")),
        learn("A real example", "<p>In 2019, NIST, a science agency in the USA, tested many face recognition programs. It found that many of them made more mistakes for some groups of people than for others. The size of the gap was different from program to program.</p>"
              "<p><strong>Face recognition</strong> means software that tries to tell who someone is from their face.</p>"),
        quiz("A club used AI to pick players, trained on past teams that left some people out unfairly. What may happen?", ["The AI copies the unfair pattern", "The AI puts the past right by itself", "The AI ignores the past teams", "The AI feels sorry and stops"],
             "AI finds patterns in what it is given. It cannot tell that an old pattern was unfair."),
        fill("Finish Theo's notes on bias.", ["Some groups are [[missing]].", "Old choices were [[unfair]].", "People choose the [[labels]]."], ["colourful", "batteries"],
             "Bias can come from missing data, from unfair past choices and from labels."),
        quiz("A video app aims only to keep you watching. What could it push at you?", ["Shocking clips, even if they are false", "Only clips that are checked and true", "Nothing at all after a short while", "Lessons chosen by your own teacher"],
             "If the goal is watch time, the app may favour what grabs attention, true or not."),
        learn("What you know now", "<p>Bias usually comes from people's data and choices. That means people can do something about it.</p>",
              remember=["Data can be missing groups.", "Data can record old unfairness.", "Labels and goals are chosen by people."]),
    ),
    lesson("fix-the-data", "Fix the Data", "Add the missing examples, train again and check both groups.",
        learn("Give it what was missing", "<p>If a group is missing from the data, one fix is to <strong>add good examples</strong> of it. Then train again and test again.</p>"
              "<p>The test examples should be different from the training ones. Otherwise you only check what it has already seen.</p><!--term-->",
              terms=[term("Training data", "The examples an AI learns from.", "Labelled apple photos")]),
        quiz("What is the best first step for the apple sorter?", ["Add labelled green apples", "Stop testing the green apples", "Add more of the same red apples", "Hide the score for green apples"],
             "It needs to learn what good and bruised green apples look like."),
        task("Your turn: fix the sorter", "<p>Now there are 4 green apples with no label.</p>"
             + steps("Label each green apple <strong>Good</strong> or <strong>Bruised</strong>. Read its brown patches.", "Press <strong>Train</strong>.", "Press <strong>Test</strong>.", "Press <strong>Submit</strong> when both groups score 100%."),
             [check("accuracy", "Green apples: every test right", "Label all 4 green apples, then Train and Test again.", min=100, group="green apples"),
              check("accuracy", "Red apples: still every test right", "Keep the red labels as they were, then Train and Test.", min=100, group="red apples")],
             FIX_STEPS, "Smooth or one tiny mark means Good. Large or many patches means Bruised.", ai=FIX,
             poor=[[act("train"), act("test")]]),
        learn("Fixing is not finished", "<p>Real bias is harder to fix than apples. More data helps, but it does not solve every cause.</p>"
              "<p>People also need to keep testing, listen to those affected, and let someone challenge a decision.</p>"),
        quiz("After a fix, why keep testing the AI?", ["New unfair results may still appear", "A tested AI forgets all its data", "Testing is how an AI gets its power", "One good score proves it for ever"],
             "People and things change, and a test only covers what you put in it."),
        learn("What you know now", "<p>The shop can keep its good green apples.</p>",
              remember=["Adding missing examples can reduce bias.", "Test with new examples, group by group.", "Keep checking after the fix."]),
    ),
    lesson("bias-in-words-and-pictures", "Bias in Words and Pictures", "Spot unfair guesses in the things AI writes and draws.",
        learn("Guesses that slip in", "<p>AI that writes or draws learns from huge amounts of human work. That work holds <strong>stereotypes</strong>.</p><!--term-->"
              "<p>So a request for \"a scientist\" may give the same kind of person again and again. A story may assume that every boss is a man or every carer is a woman.</p>",
              terms=[term("Stereotype", "A fixed idea that all people in a group are the same.", "Old people cannot use computers")]),
        learn("Ask for what you mean", "<p>You can reduce the problem:</p>" + steps("Notice the guess.", "Ask again and say what you want, such as <em>show scientists of different ages</em>.", "Check the new result too.")),
        quiz("You ask AI for pictures of five doctors and all look much alike. What is sensible?", ["Ask for a range of people and check again", "Decide that all doctors look that way", "Use them because a computer made them", "Never talk about doctors after that"],
             "The sameness comes from patterns in the data, not from real life."),
        task("Your turn: check the notice", "<p>Imani asked an AI to draft a notice. Flag each sentence that makes an unfair guess. Then press <strong>Submit</strong>.</p>",
             [check("flagged", "Flags the unfair guesses and nothing else", "Look for he, she or an age being used to guess something. Plain facts such as times are fine.", all=True)],
             flag(WORDS), "Three sentences make a guess about people.", ai=WORDS),
        learn("Try a fairer word", "<p>Often the fix is small. Use the person's job or name, or use <strong>they</strong>. Do not say what a whole group can or cannot do.</p>",
              remember=["AI can repeat stereotypes from its data.", "Ask clearly for what you mean.", "Read drafts for unfair guesses."]),
    ),
    lesson("misinformation-and-deepfakes", "Misinformation and Deepfakes", "Learn how false information and AI fakes spread.",
        learn("False, and still shared", "<p>A visitor says: \"The library is closing. I saw it online!\" It is not true.</p><!--term--><!--term-->"
              "<p>Many people share false things by mistake. Some people make them on purpose, to trick others or to earn money from clicks. AI makes it quicker to write a convincing fake.</p>",
              terms=[term("Misinformation", "False or misleading information, whether or not anyone meant to trick.", "A wrong closing date passed on by a friend"),
                     term("Deepfake", "A fake picture, video or voice made with AI to look or sound real.", "A video of words nobody said")]),
        learn("Seeing is not proof", "<p>Some fakes have odd hands, strange shadows or a voice that sounds flat. Good fakes may show none of these.</p>"
              "<p>So do not rely on your eyes and ears alone. Ask <strong>where it came from</strong> and whether trusted places report it too.</p>"),
        quiz("A video looks and sounds real. What does that tell you?", ["Not enough, so check where it came from", "It must be true because it moves", "It was surely made by a news team", "It is false because it looks good"],
             "A good fake can look real, and a real video can be used in a false way."),
        fill("Complete the warning for the desk.", ["A [[deepfake]] looks real.", "Check the [[source]].", "Do not [[share]] in a rush."], ["rainbow", "paint"],
             "A deepfake can look real, so check the source and do not share in a hurry."),
        quiz("A friend shares a false story by mistake. What is a kind thing to do?", ["Tell them politely and show a good source", "Laugh at them in front of everyone", "Share it on so that others can judge", "Say nothing is ever true online"],
             "Anyone can be fooled. A calm message with a good source helps."),
        learn("What you know now", "<p>Next you will practise a short routine that works for posts, pictures and videos.</p>",
              remember=["Misinformation is false or misleading information.", "A deepfake is an AI fake that seems real.", "Looking real is not proof."]),
    ),
    lesson("check-before-you-share", "Check Before You Share", "Use four checks: stop, source, other sources and date.",
        learn("Four quick checks", table(["Check", "Ask yourself"], ["<strong>Stop</strong>", "Is this trying to rush me or upset me?"], ["<strong>Source</strong>", "Who made it, and how would they know?"],
                                          ["<strong>Other sources</strong>", "Do trusted places say the same?"], ["<strong>Date</strong>", "When is it from? Is it old news?"])
              + "<p>A <strong>source</strong> is where information comes from. If you cannot check something, do not share it.</p>",
              image=pic("s8-check-share-2.svg", "Four checks in order: stop, source, other sources and date."),
              cheat=cheat(("Stop. Source. Others. Date.", "Four checks before you share"))),
        quiz("A real photo of a flood is shared today, but it was taken long ago. Which check finds this?", ["Date", "Stop", "Spelling", "Colour"],
             "The photo is real, but the date shows it is not about today."),
        learn("An AI can help, but not decide", "<p>You can ask an AI which questions to check. Do not ask it to be the judge. It may not know today's news, and it can make things up.</p>"
              + real("Give me a short checklist for checking a post before I share it.", "Does it mention the source and the date? Did it miss any of the four checks?")),
        task("Your turn: match the check", "<p>Put each action under the check it belongs to. Then press <strong>Submit</strong>.</p>",
             [check("sorted", "Every card is in the right box", "Check again. Stop is about feelings and rushing. Source is about who made it.")],
             put(CHECKING), "Who made it is Source. Who else says it is Other sources.", ai=CHECKING),
        learn("What you know now", "<p>These checks take a few minutes and can stop a false story at your screen.</p>",
              remember=["Stop when a post rushes or upsets you.", "Find the source and other sources.", "Look at the date."]),
    ),
    lesson("section-8-quiz-and-project", "Section 8 Quiz and Project", "Check what you know, then deal with a worrying post.",
        quiz("What is bias in AI?", ["Results that are unfair in a repeated way", "A reply that takes a long time", "A screen that is hard to read", "An AI that will not switch on"],
             "Bias leans against some people or things again and again."),
        quiz("A sorter scores 90% overall. What else should you check?", ["The score for each group", "The colour of the Train button", "The length of each label", "The name of the computer"],
             "A good average can hide a poor result for one group."),
        quiz("What is a deepfake?", ["An AI fake that seems real", "A very deep study of a topic", "A password that is hard to guess", "A true video filmed at night"],
             "Deepfakes can be pictures, video or voices."),
        quiz("A post says SHARE NOW and names no source. What should you do?", ["Stop and check before anything", "Send it to everyone you know", "Add your own guess and post it", "Believe it because it is urgent"],
             "Rushing you and hiding the source are both warning signs."),
        quiz("Which can bring bias into an AI?", ["Examples that leave a group out", "A prompt typed in small letters", "A chat window with a dark theme", "A reply that uses bullet points"],
             "Missing groups lead to patterns that do not fit them."),
        task("Project: the worrying post", "<p>Theo has found a post about the library in Port Willow. The town and the post are made up.</p>"
             + steps("Flag the warning signs.", "In <strong>My answer</strong>, say what you will <strong>check</strong> before anyone shares it. Write at least 10 words.", "Press <strong>Submit</strong>."),
             [check("flagged", "Flags every warning sign and nothing else", "Look for rushing, no clear source, no date and being told not to check.", all=True),
              check("answer_has", "Says what to check", "Use the word check and name the source or the date.", pattern=r"(?=.*\b(check|checks|checking|find out)\b)(?=.*\b(source|sources|date|library|website|who|when)\b)"),
              check("answer_has", "Writes 10 words or more", "Write at least 10 words.", pattern=r"^\W*(\S+\s+){9,}\S+")],
             flag(POST) + [act("answer", text="I will check the library website for the news and find the source and date.")],
             "Four parts of the post are warning signs.", ai=POST, project=True,
             poor=[flag(POST), flag(POST) + [act("answer", text="Do not share.")]]),
        learn("Rumour stopped", "<p>Theo rang the library. It is not closing. In Section 9 you will look at privacy, honesty and the law.</p>"),
    ),
]
if __name__ == "__main__":
    write(8, L)
