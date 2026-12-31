"""Writes content/ai-course: course.json, and every section that has its own script make_ai_course_s1.py to _s10.py.
Run this after a change of words, then make_ai_diagrams.py (it adds the section pictures to course.json), then
node scripts/test_ai_course.js, then generate.py. Never edit the JSON."""
import importlib
import json
import pathlib

from ai_course_lib import OUT, write

SECTIONS = [
    ("What Is AI?", "Basic. Spot AI around you, meet Nibble, learn a little history and use real AI safely."),
    ("Types of AI", "Basic. Build a rule bot, train a sorter and compare the main kinds of AI."),
    ("How Generative AI Works", "Basic. See how AI picks the next word, why it can make things up and how to check it."),
    ("Good Prompts", "Intermediate. Turn a weak prompt into a clear one and improve answers step by step."),
    ("Prompts for Pictures, Pages, Sound and More", "Intermediate. Ask for pictures, documents, web pages, tunes and quizzes."),
    ("AI for Study", "Intermediate. Use AI as a study partner, not as a ghostwriter."),
    ("AI in the Wider World", "Intermediate. See how AI is used in health, transport, shops, farming and jobs."),
    ("Bias and Misinformation", "Advanced. Find unfair results, fix the data and check before you share."),
    ("Privacy, Honesty and the Law", "Advanced. Keep private data safe, use your own words and write your own AI rules."),
    ("Build with AI", "Advanced. Plan a project, write a little Python and build a library help bot."),
]
COURSE = {
    "title": "Artificial Intelligence: Think, Prompt, Check",
    "page_title": "Free AI Course for Beginners: Think, Prompt, Check",
    "intro": "Learn what AI is, how to ask it for what you need and how to check what it tells you. You practise with Nibble, a pretend AI that runs on the page. You are the new helper at the AI Help Desk of Harbour Library.",
    "description": "A free AI course for ages 12 and up. Learn how AI works, write clear prompts, check answers and stay safe, with a practice AI in your browser.",
    "level": "Beginner",
    "teaches": "What artificial intelligence is, types of AI, how generative AI works, writing prompts, checking answers, bias, misinformation, privacy, honesty and simple AI projects",
    "before": "You do not need to know anything first. If you can type, you can start. For ages 12 and up, and for adults.",
    "device_note": "Works on a computer, tablet or phone.",
    "how": [
        "<strong>Three levels in one course:</strong> Sections 1 to 3 are Basic, 4 to 7 are Intermediate, and 8 to 10 are Advanced. You can stop after any level.",
        "<strong>Nibble is a practice AI:</strong> it is made of rules and ready-written facts. It is not a real AI, and it sends nothing anywhere.",
        "<strong>Learn:</strong> each lesson explains one idea, often with a practice window where you can test it yourself.",
        "<strong>Practise:</strong> in a task, you talk to Nibble or use a small lab. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>One story:</strong> you are the new helper at the AI Help Desk of Harbour Library, a made-up library. Imani the librarian and Theo, who runs events, bring you jobs.",
        "<strong>Real AI is optional:</strong> you never need it to finish a lesson. If you want to try one, check its age rules first.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "trademark": "Claude, Gemini, Meta AI, Muse, Grok, ChatGPT and Copilot are names or trademarks of their owners. This course is not made or endorsed by any of them.",
    "sections": [],
}

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    OUT.mkdir(parents=True, exist_ok=True)
    for n, (title, summary) in enumerate(SECTIONS, 1):
        entry = {"number": n, "title": title, "summary": summary}
        if (here / f"make_ai_course_s{n}.py").exists():
            write(n, importlib.import_module(f"make_ai_course_s{n}").L)
            entry["file"] = f"section-{n}.json"
        if (OUT / f"notes-{n}.json").exists():   # the section notes, written by make_ai_notesN.py
            entry["notes"] = f"notes-{n}.json"
        COURSE["sections"].append(entry)
    COURSE["bonus"] = [{"href": "../guides/make-it-with-ai.html", "title": "Make It with AI",
                       "text": "Ready to make things? Eight projects with a free AI chatbot: an article, a document, a summary, a web page, pictures, a spreadsheet, slides and a quiz.",
                       "label": "Start the free guide", "image": "../images/guides/make-it-with-ai/cover-800.webp"},
                      {"href": "../guides/ai-step-by-step.html", "title": "Artificial Intelligence, Step by Step",
                       "text": "Want to go further? 23 hands-on lessons take you from your first message to your own AI workflow.",
                       "label": "Start the free guide", "image": "../images/guides/ai-step-by-step/cover-800.webp"}]
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that make_ai_diagrams.py added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
