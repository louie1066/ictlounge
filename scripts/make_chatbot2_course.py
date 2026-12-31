"""Writes Chatbots Intermediate (content/chatbot-course-2): course.json, and each section from make_chatbot2_course_s1.py to _s3.py.
Run this after a change of words, then make_chatbot2_diagrams.py (pictures), then generate.py, then test_chatbot_course.py --course2.
Never edit the JSON. "make_chatbot2_course.py 2" writes Section 2 only."""
import importlib
import json
import sys

from chatbot2_course_lib import CONTENT, write

SECTIONS = [
    ("Match Like a Pro", "Score your rules, understand different words for the same thing and forgive small spelling mistakes."),
    ("Conversations with Steps", "Ask questions in order, check the answers and cope when people change the subject."),
    ("Memory, Teaching and AI", "Save what your bot learns, let users teach it new rules and see how AI replies differ from rules."),
]
COURSE = {
    "title": "Chatbots Intermediate: A Smarter Bot",
    "page_title": "Python Chatbot Course: Build a Smarter Bot, Free",
    "intro": "Take your rule-based chatbot further. It will choose the best rule, forgive spelling mistakes, take a pizza order step by step and remember people in a file. You finish with a smart bot on a topic you choose.",
    "description": "A free intermediate Python chatbot course for ages 12 and up. Add scoring, synonyms, spelling checks, conversations with steps and saved data.",
    "level": "Intermediate",
    "teaches": "Improving a rule-based chatbot in Python: scoring matches, synonyms, spelling similarity, conversation steps, checking answers, saving to a file, teaching new rules and using simulated AI replies",
    "before": "Finish <a href=\"../chatbot-course/index.html\">Chatbots Basic</a> first, or know Python loops, lists, dictionaries and functions. Working with files is taught here. For ages 12 and up, and for adults.",
    "device_note": "Works on a computer, tablet or phone. A keyboard makes the typing easier.",
    "how": [
        "<strong>One bot:</strong> Biscuit is back. Every lesson fixes one thing that makes a simple bot look silly.",
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run and change the example.",
        "<strong>Practise:</strong> in a task, you write the code. <strong>Submit</strong> chats with your bot, checks its replies and tells you what to fix.",
        "<strong>Your bot kit:</strong> functions you build are kept in a file called <code>bot_kit.py</code>, so later programs stay short.",
        "<strong>Pretend AI:</strong> the AI in Section 3 is a short program that acts like one. It is not a real AI, and it sends nothing anywhere.",
        "<strong>Bonus challenges:</strong> these are extra. You can skip them.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
        "<strong>Certificate:</strong> finish the last lesson to claim it.",
    ],
    "sections": [],
}

if __name__ == "__main__":
    only = [int(a) for a in sys.argv[1:]]
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if not only or n in only:
            write(n, importlib.import_module(f"make_chatbot2_course_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    if not only:
        path = CONTENT / "course.json"
        old = {s["number"]: s["picture"] for s in json.loads(path.read_text(encoding="utf-8"))["sections"] if s.get("picture")} if path.exists() else {}
        for s in COURSE["sections"]:   # keeps the section pictures that make_chatbot2_diagrams.py added
            if s["number"] in old:
                s["picture"] = old[s["number"]]
        path.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
