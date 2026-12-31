"""Shared helpers for Chatbots Basic (/chatbot-course/). Each make_chatbot_course_sN.py holds the lessons of one section; change the
words there and run make_chatbot_course.py. Never edit the JSON.
example() runs its program in normal Python with the typed answers and shows the real result, so a lesson never shows invented
output. BOT holds the learner's bot ("Biscuit") as it stands at the end of each lesson. scripts/test_chatbot_course.py then runs every
example, starter and solution in the site's own Python tool."""
import contextlib
import html
import io
import json
import pathlib
import sys

sys.dont_write_bytecode = True   # no __pycache__ next to starter_rules.py
ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "chatbot-course"
RULES = (ROOT / "files" / "chatbot-course" / "starter_rules.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
FILE = {"starter_rules.py": RULES}      # vfiles for a step whose program imports the starter rules
POS = [2, 0, 3, 1]                      # where the right answer of each quiz goes, so no letter is favoured
count = {"quiz": 0}
RUNS = []                               # every example with its typed answers and output, for test_chatbot_course.py


def esc(text):
    return html.escape(text, quote=False)


def run(lines, typed=(), files=None):
    """The output of a program in normal Python, with the typed answers shown as on screen."""
    out, answers = io.StringIO(), list(typed)

    def ask(prompt=""):
        if not answers:
            raise SystemExit("the program asked for more answers than typed=[...] holds")
        a = answers.pop(0)
        out.write(f"{prompt}{a}\n")
        return a
    sys.modules.pop("starter_rules", None)
    folder = str(ROOT / "files" / "chatbot-course")
    if files:
        sys.path.insert(0, folder)
    try:
        with contextlib.redirect_stdout(out):
            exec(compile("\n".join(lines), "<example>", "exec"), {"__name__": "__main__", "input": ask})
    finally:
        if files:
            sys.path.remove(folder)
    if answers:
        raise SystemExit(f"typed answers never used: {answers}")
    return out.getvalue().rstrip("\n")


def shown(text, label="What you see"):
    return f'<p class="pc-new-note pc-new-note--out">{label}</p><pre class="pc-code pc-vfile-text" tabindex="0" role="region" aria-label="{label}"><code>{esc(text)}</code></pre>'


def example(title, html_text, code, points, typed=(), new=None, imports=False, random=False, fails=None, **more):
    """A learn step with a program. typed: the answers typed in the shown run. points: a list of short HTML sentences (the bullets).
    new: numbers of the new or changed lines. imports: the program uses starter_rules. random: the output changes, so it is labelled
    "One possible chat". fails: the error type when the program is meant to crash (the output is then not shown)."""
    files = FILE if imports else None
    out = None if fails else run(code, typed, files)
    RUNS.append({"title": title, "code": code, "typed": list(typed), "files": imports, "out": out, "random": random, "fails": fails})
    after = ("" if out is None else shown(out, "One possible chat" if random else "What you see")) + bullets(*points)
    return {"type": "learn", "title": title, "html": html_text, "code": code, "after": after,
            **({"new": new} if new else {}), **({"vfiles": files} if files else {}), **more}


def learn(title, html_text, **more):
    return {"type": "learn", "title": title, "html": html_text, **more}


def term(word, say, eg="", mark=""):
    return {"word": word, "say": say, **({"eg": eg} if eg else {}), **({"mark": mark} if mark else {})}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def pic(name, alt, w=640, h=480):
    return {"src": f"chatbot-course/{name}", "alt": alt, "width": w, "height": h}


def quiz(ask, options, explain, **more):
    """The right answer is the first option, except True/False (True is always first): give answer=1 when False is right. Plain text only."""
    count["quiz"] += 1
    return {"type": "quiz", "ask": ask, "options": options, "answer": more.pop("answer", 0), "explain": explain,
            **({"pos": POS[count["quiz"] % 4]} if len(options) == 4 else {}), **more}


def predict(code, options, explain, ask="Predict what this program shows. Choose your answer, then run it to check.", **more):
    return quiz(ask, options, explain, code=code, predict=True, **more)


def fill(ask, lines, extra, explain):
    """Gaps are written [[answer]]. extra: wrong tiles."""
    return {"type": "fill", "ask": ask, "code": lines, "extra": extra, "explain": explain}


def has(text, label, fail):
    return {"type": "output_has", "text": text, "label": label, "fail": fail}


def lacks(text, label, fail):
    return {"type": "output_lacks", "text": text, "label": label, "fail": fail}


def code_has(pattern, label, fail, min=1):
    return {"type": "code_has", "pattern": pattern, "min": min, "label": label, "fail": fail}


def code_lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def call(fn, args, expect, label, fail):
    return {"type": "call", "fn": fn, "args": args, "expect": expect, "label": label, "fail": fail}


def test(name, inputs, *checks):
    return {"name": name, "inputs": inputs, "checks": list(checks)}


def task(title, html_text, starter, solution, hint, tests, checks=(), imports=False, **more):
    """A code step. tests: runs with typed answers, each with output or call checks. checks: code_has and code_lacks only."""
    return {"type": "code", "title": title, "html": html_text, "starter": starter, "hint": hint, "tests": tests,
            **({"checks": list(checks)} if checks else {}), "solution": solution, **({"vfiles": FILE} if imports else {}), **more}


def bonus(title, html_text, *args, **more):
    return task("Bonus challenge (optional): " + title, "<p>This task is extra. You can go on without it.</p>" + html_text, *args, optional=True, **more)


def bullets(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def steps(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(head, *rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def lesson(id, title, summary, *parts, **more):
    return {"id": id, "title": title, "summary": summary, **more, "steps": list(parts)}


def write(number, lessons):
    CONTENT.mkdir(parents=True, exist_ok=True)
    (CONTENT / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    kinds = [s["type"] for l in lessons for s in l["steps"]]
    print(f"section-{number}.json: {len(lessons)} lessons, {len(kinds)} steps, {kinds.count('code')} tasks, {kinds.count('quiz')} quizzes")
    for l in lessons:
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > 34:
                        print(f"  long line ({len(line)}) in {l['id']}: {line}")


# ---- The bot at the end of each lesson
BOT = {}      # Every program starts with bot = "Biscuit:", so renaming the bot is one change
BOT[2] = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
snack = input("Best snack? ")
print(bot, "I love", snack)'''.split("\n")
BOT[3] = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    msg = input("You: ")
    if msg == "bye":
        print(bot, "Bye", name)
        break
    print(bot, "Tell me more.")'''.split("\n")
BOT[4] = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    msg = input("You: ")
    if msg == "bye":
        print(bot, "Bye", name)
        break
    elif "cat" in msg:
        print(bot, "Meow!")
    elif "game" in msg:
        print(bot, "I win at tag.")
    elif "pizza" in msg:
        print(bot, "Save me a slice!")
    else:
        print(bot, "Try cat or game.")'''.split("\n")
BOT[6] = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    msg = input("You: ").lower()
    for mark in "!?.,'":
        msg = msg.replace(mark, "")
    words = msg.split()
    if "bye" in words:
        print(bot, "Bye", name)
        break
    elif "cat" in words:
        print(bot, "Meow!")
    elif "game" in words:
        print(bot, "I win at tag.")
    elif "pizza" in words:
        print(bot, "Save me a slice!")
    else:
        print(bot, "Try cat or game.")'''.split("\n")
MY_RULES = '''my_rules = {
    "cat": ["Meow!"],
    "game": ["I win at tag."],
    "pizza": ["Save me a slice!"],
    "robot": ["Beep. I mean, hello."],
    "space": ["I get spacesick."],
}'''.split("\n")
_CHAT7 = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    msg = input("You: ").lower()
    for mark in "!?.,'":
        msg = msg.replace(mark, "")
    words = msg.split()
    if "bye" in words:
        print(bot, "Bye", name)
        break
    reply = "Try cat or game."
    for key in my_rules:
        if key in words:
            reply = my_rules[key][0]
            break
    print(bot, reply)'''.split("\n")
BOT[7] = MY_RULES + _CHAT7
_JOIN = ["rules = {}", "rules.update(starter_rules.rules)", "rules.update(my_rules)"]
_CHAT8 = [l.replace("in my_rules", "in rules").replace("my_rules[key]", "rules[key]") for l in _CHAT7]
BOT[8] = ["import starter_rules", ""] + MY_RULES + _JOIN + _CHAT8
MY_RULES9 = [l.replace('["Meow!"]', '["Meow!", "Purr."]') for l in MY_RULES]
FALLBACK = ["fallback = [", '    "Tell me more.",', '    "Try cat or joke.",', "]"]
_CHAT9 = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    msg = input("You: ").lower()
    for mark in "!?.,'":
        msg = msg.replace(mark, "")
    words = msg.split()
    if "bye" in words:
        print(bot, "Bye", name)
        break
    options = fallback
    for key in rules:
        if key in words:
            options = rules[key]
            break
    reply = random.choice(options)
    tag = "{name}"
    reply = reply.replace(tag, name)
    print(bot, reply)'''.split("\n")
BOT[9] = ["import random", "import starter_rules", ""] + MY_RULES9 + _JOIN + FALLBACK + _CHAT9
FUNCTIONS = '''def clean(msg):
    msg = msg.lower()
    for mark in "!?.,'":
        msg = msg.replace(mark, "")
    return msg.split()

def get_reply(words, name):
    options = fallback
    for key in rules:
        if key in words:
            options = rules[key]
            break
    reply = random.choice(options)
    tag = "{name}"
    return reply.replace(tag, name)'''.split("\n")
_CHAT11 = '''bot = "Biscuit:"
name = input("Your name? ")
print(bot, "Hi", name)
while True:
    words = clean(input("You: "))
    if "bye" in words:
        print(bot, "Bye", name)
        break
    reply = get_reply(words, name)
    print(bot, reply)'''.split("\n")
_TOP = ["import random", "import starter_rules", ""] + MY_RULES9 + _JOIN + FALLBACK
BOT[11] = _TOP + [""] + FUNCTIONS + [""] + _CHAT11
_CHAT12 = '''bot = "Biscuit:"
name = input("Your name? ").strip()
if name == "":
    name = "friend"
print(bot, "Hi", name)
while True:
    words = clean(input("You: "))
    if words == []:
        print(bot, "Say something!")
        continue
    if "bye" in words:
        print(bot, "Bye", name)
        break
    reply = get_reply(words, name)
    print(bot, reply)'''.split("\n")
BOT[12] = _TOP + [""] + FUNCTIONS + [""] + _CHAT12
