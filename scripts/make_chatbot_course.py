"""Writes Chatbots Basic (content/chatbot-course): course.json, and each section from make_chatbot_course_s1.py to _s3.py.
Run this after a change of words, then make_chatbot_diagrams.py (pictures), then generate.py, then test_chatbot_course.py. Never edit the JSON."""
import importlib
import json
import sys

from chatbot_course_lib import CONTENT, write

SECTIONS = [
    ("Your First Chatbot", "Plan a short chat, reply to what people type, keep the chat going and write your first rules."),
    ("A Bot with Lots to Say", "Tidy up messages, keep rules in a dictionary, import ten more and make replies random."),
    ("Finish It Like a Pro", "Split the bot into functions, test it with strange messages, then design a bot of your own."),
]
COURSE = {
    "title": "Chatbots Basic: Build a Bot That Talks Back",
    "page_title": "Build a Chatbot in Python: Free Beginner Course",
    "intro": "Build a chatbot in Python, one new skill at a time. You start with a bot that says two lines and finish with one that has its own topic, jokes and personality. Everything runs on the page.",
    "description": "A free Python chatbot course for ages 12 and up. Build a rule-based bot with keywords, random replies and memory, and run it in your browser.",
    "level": "Beginner",
    "teaches": "Building a rule-based chatbot in Python: input and replies, loops, keywords, dictionaries, lists, importing a file, random replies, functions and testing",
    "before": "You need a little Python: variables, input and print, if statements and loops. New to Python? Do Sections 1 to 6 of <a href=\"../python-course/index.html\">Python Basic</a> first. For ages 12 and up, and for adults.",
    "device_note": "Works on a computer, tablet or phone. A keyboard makes the typing easier.",
    "how": [
        "<strong>One bot:</strong> you build a cheerful bot called Biscuit. Every lesson gives it one new ability.",
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run and change the example.",
        "<strong>Practise:</strong> in a task, you write the code. <strong>Submit</strong> chats with your bot, checks its replies and tells you what to fix.",
        "<strong>Rules, not AI:</strong> your bot follows rules that you write. It is not a real AI, and it sends nothing anywhere.",
        "<strong>Bonus challenges:</strong> these are extra. You can skip them.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
        "<strong>Certificate:</strong> finish the last lesson to claim it.",
    ],
    "next_course": {
        "href": "../chatbot-course-2/index.html",
        "label": "Next: Chatbots Intermediate",
    },
    "sections": [],
}

if __name__ == "__main__":
    only = [int(a) for a in sys.argv[1:]]   # "make_chatbot_course.py 2" writes Section 2 only and leaves course.json alone
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if not only or n in only:
            write(n, importlib.import_module(f"make_chatbot_course_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    if not only:
        path = CONTENT / "course.json"
        old = {s["number"]: s["picture"] for s in json.loads(path.read_text(encoding="utf-8"))["sections"] if s.get("picture")} if path.exists() else {}
        for s in COURSE["sections"]:   # keeps the section pictures that make_chatbot_diagrams.py added
            if s["number"] in old:
                s["picture"] = old[s["number"]]
        path.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
