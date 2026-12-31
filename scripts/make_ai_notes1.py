"""Writes content/ai-course/notes-1.json (the section notes of Section 1, What Is AI?). Change the words here and run it again,
then run make_ai_course.py (it adds "notes" to course.json). Never edit the JSON.
The pictures, the table, the key word cards and the Remember points come from the lessons in make_ai_course_s1.py."""
import json
import re

from ai_course_lib import OUT
from make_ai_course_s1 import L

LESSONS = {l["id"]: l for l in L}


def from_lesson(lid, key):
    """Everything the lesson's screens hold under this key, in order."""
    found = []
    for step in LESSONS[lid]["steps"]:
        value = step.get(key)
        if value:
            found += value if isinstance(value, list) else [value]
    return found


def terms(lid, *new):
    """The lesson's key word cards, word for word, then any new (term, say) cards."""
    cards = [{"term": t["word"], "say": t["say"], **({"eg": t["eg"]} if t.get("eg") else {})} for t in from_lesson(lid, "terms")]
    return cards + [{"term": a, "say": b} for a, b in new]


def lesson_table(lid):
    return next(re.search(r'<div class="table-wrap">.*?</div>', s["html"]).group(0) for s in LESSONS[lid]["steps"] if "table-wrap" in s.get("html", ""))


def mistake(wrong, why, right):
    return {"wrong": wrong, "why": why, "right": right}


def practice(level, title, question, answer):
    return {"level": level, "title": title, "task": f"<p>{question}</p>", "solution": answer}


def concept(lid, title, intro, steps, example, mistakes, tasks, new_terms=()):
    name, about, explain = example
    return {"id": lid, "lesson": lid, "title": title, "intro": intro, "terms": terms(lid, *new_terms), "steps": steps,
            "images": from_lesson(lid, "image"), "example": {"title": name, "intro": f"<p>{about}</p>", "explain": explain},
            "mistakes": mistakes, "practice": tasks, "remember": from_lesson(lid, "remember")}


NOTES = {
    "title": "Section 1 Notes: What Is AI?",
    "summary": "Easy notes on what AI is, how it differs from a simple program, what it cannot do, its history and safe use, with examples and questions.",
    "concepts": [
        concept("meet-ai", "Meet AI",
                "<p><strong>AI</strong> is short for <strong>artificial intelligence</strong>. Artificial means made by people. AI is a kind of <strong>software</strong>, which means the programs on a computer or phone.</p>"
                "<p>Some jobs seem easy to us but are hard for a computer. You know a friend's face at once, even in a new hat. A computer sees only a grid of coloured dots, so finding the face takes clever software. Jobs like this once needed a human mind. When software does one, we call it AI.</p>"
                "<p>With some AI, such as a chatbot, you type a message called a <strong>prompt</strong>. The AI cannot see what you are thinking. It has only your words to work with, so a clear prompt usually gets a more useful reply.</p>",
                ["Type a short, clear prompt.", "Read the reply.", "If it is not what you need, add more detail."],
                ("asking for quiz ideas", "You want help with a class quiz about rivers.",
                 ["The prompt <strong>Rivers</strong> makes the AI guess what you want.",
                  "<strong>Write 3 easy quiz questions about rivers</strong> says what to make, how many and how hard."]),
                [mistake("AI is always a robot with a body.", "AI is software. It can work inside a phone or a website.", "Some robots use AI, but AI does not need a robot.")],
                [practice("Easy", "Spot the job", "A phone turns your speech into text. Why might this use AI?",
                          ["Understanding speech normally needs human thinking."]),
                 practice("Medium", "Better prompt", "Improve this prompt: <strong>Animals</strong>.",
                          ["For example: Tell me 3 facts about how owls hunt."])]),
        concept("ai-or-not", "AI or just a program?",
                "<p>In an ordinary program, a person writes every rule. A kitchen timer has one: when the time reaches zero, beep. It works in the same way every time. That makes it easy to test and to trust.</p>"
                "<p>Rules like this do not work well for every job. Try to write rules for spotting a chair. Four legs? Some chairs have one. A back? So does a sofa. You would never finish the list.</p>"
                "<p><strong>Machine learning</strong> solves this in another way. People give the software many <strong>examples</strong>, such as photos of chairs. It finds patterns in them and uses the patterns on photos it has never seen.</p>"
                "<p>The line between the two is not always sharp. Some AI also works from rules that people write, so say <strong>probably</strong> when you are not sure.</p>",
                ["Could one short, simple rule do the job? Then it is probably just a program.",
                 "Does it cope with things that are different every time? Then it is probably AI."],
                ("a bird table camera", "One camera takes a photo every hour. Another names the kind of bird in each photo.",
                 ["A photo every hour follows one simple rule, so that is probably just a program.",
                  "Birds look different in every photo, so naming them is probably AI."]),
                [mistake("It has a screen and buttons, so it must be AI.", "Looks do not tell you how it works.", "Ask how it decides what to do.")],
                [practice("Easy", "The barrier", "A car park barrier lifts when you press a button. AI or just a program?",
                          ["Probably just a program.", "One simple rule can do it: if the button is pressed, lift."]),
                 practice("Medium", "Leaf app", "An app studied many named photos of leaves. Now it names new ones. What is this way of making software called?",
                          ["Machine learning."])],
                [("Program", "A list of instructions that a computer follows.")]),
        concept("what-ai-can-and-cannot-do", "What AI can and cannot do",
                "<p>Today's AI can be very good at a job it was built and trained for. This is called <strong>narrow AI</strong>. An AI that plays chess very well may not be able to do anything else.</p>"
                "<p>A chatbot seems different, because it can talk about many subjects. It still makes mistakes. It builds a reply from words that fit together well, and words can fit well without being true. That is why a wrong answer can sound just as sure as a right one.</p>"
                "<p>The same idea explains kind messages. An AI can write that it is happy to help, because those words fit. It does not feel happy.</p>"
                "<p>In films, one machine can often do every job a person can. This idea is called <strong>general AI</strong>. People do not agree that any such AI exists today.</p>"
                + lesson_table("what-ai-can-and-cannot-do"),
                ["Ask if your question fits the job the AI was built for.", "Check important facts somewhere else."],
                ("the flower app", "An app was trained to name garden flowers. You show it a photo of a shoe.",
                 ["A shoe is outside the job the app was trained for.", "The app may still give a flower name, and sound sure. Do not trust it."]),
                [mistake("The chatbot wrote sorry, so it feels bad.", "It produced words that fit. It has no feelings.", "A kind word from AI does not show a feeling.")],
                [practice("Easy", "Which kind?", "An AI makes pictures from words. Is it narrow AI or general AI?",
                          ["Narrow AI.", "It does certain kinds of job, not everything a person can do."]),
                 practice("Medium", "Snow day", "A chatbot says firmly that your school is closed tomorrow. What should you do?",
                          ["Check the school's own message or ask a parent.", "A sure-sounding answer can still be wrong."])],
                [("General AI", "The idea of an AI that could do every job a person can.")]),
        concept("a-very-short-history", "A very short history of AI",
                "<p>AI may feel new, but people have worked on it for more than 70 years. In 1950, the British mathematician Alan Turing asked whether machines can think. That is hard to answer, so he suggested a game that people could test. It is now called the <strong>Turing test</strong>.</p>"
                "<p>In 1955, four scientists planned a summer project and used the words <strong>artificial intelligence</strong>. The project took place in 1956 at Dartmouth College in the USA, and AI became a subject that people study.</p>"
                "<p>The later dates show AI doing new kinds of job. In 1997 a computer beat the world chess champion. In 2012 software became much better at naming what is in photos. In 2022 chat assistants became popular, and many people began to type to an AI themselves.</p>",
                ["1950: Turing asks if machines can think.", "1956: the Dartmouth summer project is held.", "1997: Deep Blue beats the chess champion Garry Kasparov.",
                 "2012: software gets far better at naming things in photos.", "2022: chat assistants become popular."],
                ("counting the years", "How long did it take to get from Turing's question to popular chat assistants?",
                 ["The question was asked in 1950. Chat assistants became popular in 2022.", "2022 - 1950 = 72 years."]),
                [mistake("AI began in 2022.", "Chat assistants became popular then, but the work is much older.", "AI became a subject that people study in 1956.")],
                [practice("Easy", "Which first?", "Which came first, the chess win or popular chat assistants? By how many years?",
                          ["The chess win, by 25 years (1997 and 2022)."]),
                 practice("Medium", "The judge", "A machine does well in a Turing test. Does this prove that it has feelings?",
                          ["No. Passing does not prove that a machine thinks or feels."])],
                [("Turing test", "A game where a judge chats by typing and tries to tell a machine from a person.")]),
        concept("using-real-ai-safely", "Using real AI safely",
                "<p>Nibble runs on the page and sends nothing anywhere. A real AI is different. What you type is sent to a company. It may be saved, and people may review it. Once you have sent something, you may not be able to take it back. So keep <strong>personal data</strong> out of every prompt, your own and other people's.</p>"
                "<p>A real AI can also make things up. Check any fact that matters in a book or on a trusted website. For health, money or safety, ask an adult or an expert.</p>"
                "<p>You do not need a real AI for this course. If you want to try one, use the company's own website or app, because copies with similar names may not be safe. "
                'Each app has its own age rule, and the rules can change. See the lesson <a href="using-real-ai-safely.html">Using Real AI Safely</a>.</p>',
                ["Check the age rule and follow your school's rules.", "Ask a parent or teacher first.", "Take personal data out of your prompt."],
                ("an invitation", "You want help to invite a friend to study with you.",
                 ["Your draft prompt has your friend's full name and your address. Delete them.",
                  "Send: <strong>Write a short, friendly invitation to a study session.</strong>", "Add the name later, without the AI."]),
                [mistake("I only want a caption, so I can upload a photo of my class.", "A photo of people is personal data, whatever you ask for.",
                         "Describe the scene in words, without names.")],
                [practice("Easy", "Leave it out", "You want help with a letter about a broken school bench. Name two things to leave out of your prompt.",
                          ["Any two: your full name, your address, your phone number or a classmate's name."]),
                 practice("Medium", "A date to check", "An AI gives you a date for a history project. What do you do before you use it?",
                          ["Check it in a book or on a trusted website."])]),
    ],
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "notes-1.json").write_text(json.dumps(NOTES, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"notes-1.json: {len(NOTES['concepts'])} parts")
