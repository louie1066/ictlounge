"""Writes Chatbots Advanced (content/chatbot-course-3): course.json, and each section from make_chatbot3_course_s1.py and _s2.py.
Run this after a change of words, then make_chatbot3_diagrams.py (pictures), then generate.py, then test_chatbot_course.py --course3.
Never edit the JSON. "make_chatbot3_course.py 2" writes Section 2 only."""
import importlib
import json
import sys

from chatbot3_course_lib import CONTENT, write

SECTIONS = [
    ("An AI with Character", "Send messages to a pretend AI, give it a character and help it remember the chat."),
    ("Safe, Honest and Tested", "Choose who answers, check facts, block tricks, protect privacy and test replies that keep changing."),
]
# The section pictures: (file name, alt text), one for each section.
PICTURES = [
    ("section-1-an-ai-with-character.svg", "Biscuit gets an AI brain, a character and a memory for the chat"),
    ("section-2-safe-honest-and-tested.svg", "Biscuit checks a reply for safety before showing it"),
]
COURSE = {
    "title": "Chatbots Advanced: Give Your Bot an AI Brain",
    "page_title": "Python AI Chatbot Course: Prompts and Safety, Free",
    "intro": "Give your chatbot a pretend AI brain. You will write its instructions, give it a memory for the chat and decide when rules or the AI should answer. You will also check facts, block tricks, protect private details and test your bot.",
    "description": "A free Python AI chatbot course for ages 12 and up. Write prompts, add chat memory, check facts, block tricks, protect privacy and test replies.",
    "level": "Advanced",
    "teaches": "Building a chatbot in Python that uses a simulated AI: instructions and prompts, chat history, choosing between rules and AI replies, checking facts, blocking prompt tricks, protecting private details and testing replies that change",
    "before": "Finish <a href=\"../chatbot-course-2/index.html\">Chatbots Intermediate</a> first. The <a href=\"../ai-course/index.html\">Artificial Intelligence</a> course helps, but you do not need it. For ages 12 and up, and for adults.",
    "device_note": "Works on a computer, tablet or phone. A keyboard makes the typing easier.",
    "how": [
        "<strong>One bot:</strong> Biscuit is back, and this time it gets an AI brain.",
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run and change the example.",
        "<strong>Practise:</strong> in a task, you write the code. <strong>Submit</strong> chats with your bot, checks its replies and tells you what to fix.",
        "<strong>Pretend AI:</strong> <code>chat_ai.py</code> is a short program that acts like an AI. It is not a real AI, and it sends nothing anywhere.",
        "<strong>Your AI kit:</strong> functions you build are kept in <code>ai_kit.py</code>, so later programs stay short.",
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
            write(n, importlib.import_module(f"make_chatbot3_course_s{n}").L)
        name, alt = PICTURES[n - 1]
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json",
                                   "picture": {"src": f"chatbot-course-3/{name}", "width": 480, "height": 340, "alt": alt}})
    if not only:
        path = CONTENT / "course.json"
        old = {s["number"]: s["picture"] for s in json.loads(path.read_text(encoding="utf-8"))["sections"] if s.get("picture")} if path.exists() else {}
        for s in COURSE["sections"]:   # a picture already in course.json (a diagrams script puts it there) is kept
            if s["number"] in old:
                s["picture"] = old[s["number"]]
        path.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
