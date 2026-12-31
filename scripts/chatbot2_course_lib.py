"""Shared helpers for Chatbots Intermediate (/chatbot-course-2/). The step helpers (quiz, fill, term, pic, bullets ...) come from
chatbot_course_lib.py; this file changes only what differs: a program can use several files (files=...), read them and write them.
Each make_chatbot2_course_sN.py holds the lessons of one section; change the words there and run make_chatbot2_course.py. Never edit
the JSON. BOT holds Biscuit as it stands at the end of each lesson. "test_chatbot_course.py --course2" runs everything in the site's tool."""
import contextlib
import io
import os
import tempfile

import chatbot_course_lib as basic
from chatbot_course_lib import *

basic.CONTENT = CONTENT = ROOT / "content" / "chatbot-course-2"
_FILES = ROOT / "files" / "chatbot-course-2"


def _read(name):
    return (_FILES / name).read_text(encoding="utf-8").rstrip("\n").split("\n")


KIT = {"bot_kit.py": _read("bot_kit.py")}        # files=KIT for a program that imports from bot_kit
AI = {"pretend_ai.py": _read("pretend_ai.py")}   # files={**KIT, **AI} for one that also uses the pretend AI
RUNS = basic.RUNS


def run(lines, typed=(), files=None, after=None):
    """The output of a program in normal Python, with the typed answers shown as on screen. files: {name: lines}, really written to a
    temporary folder. after: a dict that is filled with the text files as they are when the program has ended."""
    out, answers, home = io.StringIO(), list(typed), os.getcwd()

    def ask(prompt=""):
        if not answers:
            raise SystemExit("the program asked for more answers than typed=[...] holds:\n" + out.getvalue())
        a = answers.pop(0)
        out.write(f"{prompt}{a}\n")
        return a
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in (files or {}).items():
            with open(os.path.join(tmp, name), "w", encoding="utf-8") as f:
                f.write("\n".join(text) + ("\n" if text else ""))
            sys.modules.pop(name[:-3], None)
        sys.path.insert(0, tmp)
        os.chdir(tmp)
        try:
            with contextlib.redirect_stdout(out):
                exec(compile("\n".join(lines), "<example>", "exec"), {"__name__": "__main__", "input": ask})
        finally:
            sys.path.remove(tmp)
            if after is not None:
                after.update({n: open(n, encoding="utf-8").read().rstrip("\n") for n in sorted(os.listdir(".")) if n.endswith(".txt")})
            os.chdir(home)
    if answers:
        raise SystemExit(f"typed answers never used: {answers}")
    return out.getvalue().rstrip("\n")


def example(title, html_text, code, points, typed=(), new=None, files=None, random=False, fails=None, show_files=False, **more):
    """A learn step with a program (see chatbot_course_lib.example). files: {name: lines} the program can import or open: KIT, AI,
    or {"memory.txt": ["Zoe|soup"]}; join them with {**KIT, ...}. show_files: also show the text files after the run."""
    after = {}
    out = None if fails else run(code, typed, files, after)
    RUNS.append({"title": title, "code": code, "typed": list(typed), "files": files, "out": out, "random": random, "fails": fails})
    text = "" if out is None else shown(out, "One possible chat" if random else "What you see")
    if show_files:
        text += "".join(shown(t, f"{name} after the run") for name, t in after.items())
    return {"type": "learn", "title": title, "html": html_text, "code": code, "after": text + bullets(*points),
            **({"new": new} if new else {}), **({"vfiles": files} if files else {}), **more}


def file_has(name, text, label, fail):
    return {"type": "file_has", "name": name, "text": text, "label": label, "fail": fail}


def test(name, inputs, *checks, files=None):
    """files: this run starts with these files instead of the task's own. Give ALL of them, KIT too."""
    return {"name": name, "inputs": inputs, "checks": list(checks), **({"vfiles": files} if files else {})}


def task(title, html_text, starter, solution, hint, tests, checks=(), files=None, **more):
    """A code step. files: {name: lines}, as in example()."""
    return basic.task(title, html_text, starter, solution, hint, tests, checks, **({"vfiles": files} if files else {}), **more)


def bonus(title, html_text, *args, **more):
    return task("Bonus challenge (optional): " + title, "<p>This task is extra. You can go on without it.</p>" + html_text, *args, optional=True, **more)


def numbers(code, *lines):
    """The line numbers (from 1) of these lines in a program, for new=[...]."""
    missing = [l for l in lines if l not in code]
    if missing:
        raise SystemExit(f"numbers(): not in the program: {missing}")
    return [n for n, line in enumerate(code, 1) if line in lines]


def swap(code, old, *new):
    """A copy of a program with the first line old replaced by the lines new (none: the line is removed)."""
    at = code.index(old)
    return code[:at] + list(new) + code[at + 1:]


def after(code, match, *new):
    """A copy of a program with new lines put after the first line that equals match."""
    at = code.index(match) + 1
    return code[:at] + list(new) + code[at:]


def kit(*names):
    """The lines of these functions, exactly as in bot_kit.py, with a blank line between them."""
    lines, out = KIT["bot_kit.py"], []
    for name in names:
        a = next(i for i, l in enumerate(lines) if l.startswith(f"def {name}("))
        b = next((i for i in range(a + 1, len(lines)) if lines[i] and not lines[i].startswith(" ")), len(lines))
        block = lines[a:b]
        while not block[-1]:
            block = block[:-1]
        out += ([""] if out else []) + block
    return out


def uses(*names):
    return [f"from bot_kit import {n}" for n in names]


# ---- Biscuit at the end of each lesson. A function that a lesson builds is written out in that lesson and imported later.
BOT = {}
RULES = '''rules = {
    "play": "Play what?",
    "play game": "Tag! You're it.",
    "play music": "La la laaa!",
    "cat": "Meow!",
}'''.split("\n")
SAME = '''same = {
    "song": "music",
    "tune": "music",
    "kitten": "cat",
    "kitty": "cat",
}'''.split("\n")
_END = '''    if "bye" in words:
        print(bot, "Bye!")
        break'''.split("\n")
BOT[1] = uses("clean") + ["", 'bot = "Biscuit:"'] + RULES + [""] + kit("score", "get_reply") + ["", "while True:", '    words = clean(input("You: "))'] + _END + [
    "    reply = get_reply(words, rules)", '    if reply == "":', '        reply = "Tell me more."', "    print(bot, reply)"]
BOT[2] = uses("clean", "get_reply") + ["", 'bot = "Biscuit:"'] + RULES + SAME + [""] + kit("main_words") + ["", "while True:", '    words = clean(input("You: "))'] + _END + [
    "    words = main_words(words, same)", "    reply = get_reply(words, rules)", '    if reply == "":', '        reply = "Tell me more."', "    print(bot, reply)"]
KNOWN = ['known = ["play", "game", "music",', '         "song", "tune", "kitten",', '         "kitty"]']
BOT[3] = uses("clean", "get_reply", "main_words") + ["", 'bot = "Biscuit:"'] + RULES + SAME + KNOWN + [""] + kit("alike", "fix_words") + ["", "while True:", '    words = clean(input("You: "))'] + _END + [
    "    words = fix_words(words, known)", "    words = main_words(words, same)", "    reply = get_reply(words, rules)", '    if reply == "":', '        reply = "Tell me more."', "    print(bot, reply)"]
BOT[5] = uses("clean") + '''
def say(text):
    print("Biscuit:", text)

step = "chat"
order = {}
say("Say pizza to order.")
while True:
    words = clean(input("You: "))
    if "bye" in words:
        say("Bye!")
        break
    if step == "chat":
        if "pizza" in words:
            say("Small or large?")
            step = "size"
        else:
            say("Say pizza to order.")
    elif step == "size":
        order["size"] = words[0]
        say("Which topping?")
        step = "topping"
    elif step == "topping":
        order["topping"] = words[0]
        say("One pizza coming up!")
        print(order["size"],
              order["topping"])
        step = "chat"'''.split("\n")
BOT[6] = uses("clean") + '''
def say(text):
    print("Biscuit:", text)

sizes = ["small", "large"]
toppings = ["ham", "corn"]
step = "chat"
order = {}
'''.split("\n") + kit("pick") + '''
say("Say pizza to order.")
while True:
    words = clean(input("You: "))
    if "bye" in words:
        say("Bye!")
        break
    if step == "chat":
        if "pizza" in words:
            say("Small or large?")
            step = "size"
        else:
            say("Say pizza to order.")
    elif step == "size":
        size = pick(words, sizes)
        if size == "":
            say("Say small or large.")
        else:
            order["size"] = size
            say("Ham or corn?")
            step = "topping"
    elif step == "topping":
        topping = pick(words, toppings)
        if topping == "":
            say("Ham or corn?")
        else:
            order["topping"] = topping
            say("One pizza coming up!")
            print(order["size"],
                  topping)
            step = "chat"'''.split("\n")
BOT[7] = uses("clean", "pick", "get_reply") + '''
def say(text):
    print("Biscuit:", text)

rules = {
    "joke": "My dog ate my code.",
    "open": "We never close.",
    "pizza": "Say order to buy one.",
}
choices = {
    "size": ["small", "large"],
    "topping": ["ham", "corn"],
}
questions = {
    "size": "Small or large?",
    "topping": "Ham or corn?",
}
after = {
    "size": "topping",
    "topping": "chat",
}
step = "chat"
order = {}

say("Say order to start.")
while True:
    words = clean(input("You: "))
    if "bye" in words:
        say("Bye!")
        break
    if "cancel" in words:
        step = "chat"
        say("Order cancelled.")
        continue
    if "order" in words:
        step = "size"
        say(questions[step])
        continue
    answer = ""
    if step != "chat":
        answer = pick(words, choices[step])
    if answer == "":
        reply = get_reply(words, rules)
        if reply == "":
            reply = "Sorry, what?"
        say(reply)
    else:
        order[step] = answer
        step = after[step]
        if step == "chat":
            say("One pizza coming up!")
            print(order["size"],
                  order["topping"])
    if step != "chat":
        say(questions[step])'''.split("\n")
BOT[9] = '''def say(text):
    print("Biscuit:", text)
'''.split("\n") + kit("save", "load") + '''
memory = load("memory.txt")
name = input("Your name? ").strip()
if name in memory:
    say("Welcome back, " + name)
    say("Still love " + memory[name])
else:
    say("Nice to meet you, " + name)
    food = input("Best food? ").strip()
    memory[name] = food
    save("memory.txt", memory)
    say("I'll remember that.")'''.split("\n")
PROBLEM = '''def problem(key, reply, rules):
    if len(key.split()) != 1:
        return "Use one word."
    if key in rules:
        return "I know that one."
    if reply == "" or "|" in key + reply:
        return "I can't use that."
    for bad in unkind:
        if bad in clean(reply):
            return "Let us be kind."
    return ""'''.split("\n")
BOT[10] = uses("clean", "get_reply", "load", "save") + '''
def say(text):
    print("Biscuit:", text)

rules = {"joke": "Woof. Wait, no."}
rules.update(load("taught.txt"))
unkind = ["stupid", "ugly", "hate"]
'''.split("\n") + PROBLEM + '''
while True:
    words = clean(input("You: "))
    if "bye" in words:
        say("Bye!")
        break
    if "teach" in words:
        key = input("Word? ").lower()
        reply = input("Reply? ").strip()
        wrong = problem(key, reply, rules)
        if wrong == "":
            rules[key] = reply
            save("taught.txt", rules)
            say("Got it. Try me!")
        else:
            say(wrong)
    else:
        reply = get_reply(words, rules)
        if reply == "":
            reply = "Try typing teach."
        say(reply)'''.split("\n")
BOT[11] = uses("clean", "get_reply") + ["from pretend_ai import ask_ai"] + '''
def say(text):
    print("Biscuit:", text)

rules = {
    "joke": "My dog ate my code.",
    "help": "Ask me about animals.",
}
while True:
    msg = input("You: ")
    words = clean(msg)
    if "bye" in words:
        say("Bye!")
        break
    reply = get_reply(words, rules)
    if reply == "":
        reply = ask_ai(msg)
        print("(pretend AI)", reply)
    else:
        say(reply)'''.split("\n")
# The final project: one possible answer. The bot has a topic (a cinema), a spelling check, one conversation with two questions, a memory and the pretend AI.
BOT[12] = uses("clean", "get_reply", "fix_words", "pick", "load", "save") + ["from pretend_ai import ask_ai"] + '''
def say(text):
    print("Popcorn:", text)

rules = {
    "film": "Robots 9 starts at six.",
    "snack": "Popcorn, of course!",
    "film snack": "Eat it quietly.",
    "help": "Say book to get a ticket.",
}
known = ["film", "snack", "ticket"]
choices = {
    "seat": ["front", "back"],
    "day": ["friday", "saturday"],
}
questions = {
    "seat": "Front or back?",
    "day": "Friday or Saturday?",
}
after = {"seat": "day", "day": "chat"}
step = "chat"
ticket = {}

memory = load("memory.txt")
name = input("Your name? ").strip()
if name in memory:
    say("Welcome back, " + name)
    say("You like " + memory[name])
else:
    film = input("Best film? ")
    memory[name] = film.replace("|", "")
    save("memory.txt", memory)
    say("Hi " + name)

while True:
    msg = input("You: ")
    words = clean(msg)
    if "bye" in words:
        say("Bye " + name)
        break
    if "cancel" in words:
        step = "chat"
        say("Booking cancelled.")
        continue
    if step != "chat":
        answer = pick(words, choices[step])
        if answer == "":
            say("Sorry?")
            say(questions[step])
            continue
        ticket[step] = answer
        step = after[step]
        if step == "chat":
            say("Ticket booked!")
            print(ticket["seat"],
                  ticket["day"])
        else:
            say(questions[step])
    elif "book" in words:
        step = "seat"
        say(questions[step])
    else:
        words = fix_words(words, known)
        reply = get_reply(words, rules)
        if reply == "":
            reply = ask_ai(msg)
        say(reply)'''.split("\n")
