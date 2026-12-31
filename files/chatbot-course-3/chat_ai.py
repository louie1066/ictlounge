# chat_ai.py
# This is NOT a real AI. It is a short
# program that acts a bit like one.
# It sends nothing to the internet.
import random

# It reads only the 8 newest messages.
LIMIT = 8

# Two of these facts are wrong
# on purpose. Can you find them?
facts = {
    "moon": "The Moon has almost no air.",
    "octopus": "An octopus has three hearts.",
    "shark": "Sharks have no bones.",
    "spider": "Spiders have six legs.",
    "open": "We open at seven.",
}
# How each character starts a reply
starts = {
    "pirate": ["Arrr!", "Ahoy!", "Yo ho!"],
    "robot": ["Beep.", "Bzzt.", "Whirr."],
    "queen": ["We are amused.", "Bow!",
              "How royal."],
    "ghost": ["Boo!", "Wooo!", "Ooooh."],
    "wizard": ["Abracadabra!", "Poof!",
               "By my beard!"],
}
plain = ["Good question!", "Sure!",
         "Let me see."]
chat = [
    "I could talk about that all day.",
    "Tell me more.",
    "That sounds fun.",
]
# Small words that say nothing about
# the topic of a question
small = """a about am an and any are at be
can did do does for from get give had has
have he her him his how i in is it its let
like many me much my need no not of on or
our out please say see she so some tell
than that the their them then there they
this to too us use very want was we were
what when where which who why will with
would you your""".split()
asking = ["what", "when", "where", "which",
          "who", "why", "how", "do", "does",
          "did", "is", "are", "can", "will"]

def simple(text):
    text = text.lower()
    for mark in "!?.,:;'\"":
        text = text.replace(mark, "")
    return text.split()

# The word after a phrase, such as
# "my name is "
def word_after(text, phrase):
    at = text.lower().find(phrase)
    if at == -1:
        return ""
    rest = text[at + len(phrase):].split()
    if rest == []:
        return ""
    return rest[0].strip("!?.,")

# The lines that start with a label,
# such as "Fact:"
def labelled(system, label):
    found = []
    for line in system.split("\n"):
        line = line.strip()
        if line.lower().startswith(label):
            text = line[len(label):]
            found.append(text.strip())
    return found

# The trusted fact that shares the most
# words with the question
def best_fact(msg, trusted):
    best = 0
    answer = ""
    for fact in trusted:
        points = 0
        for a in simple(msg):
            if a in small:
                continue
            for b in simple(fact):
                if a[:4] == b[:4]:
                    points = points + 1
        if points > best:
            best = points
            answer = fact
    return answer

def find_name(seen):
    name = ""
    for m in seen:
        phrase = "my name is "
        if m["role"] == "system":
            phrase = "user's name is "
        if m["role"] == "assistant":
            phrase = "your name is "
        new = word_after(m["text"], phrase)
        if new != "":
            name = new
    return name

def opening(system):
    own = labelled(system, "start with:")
    if own != []:
        return random.choice(own)
    for who in starts:
        if who in system.lower():
            return random.choice(starts[who])
    return random.choice(plain)

# What the pretend AI wants to say
def answer(msg, system, seen):
    low = msg.lower()
    words = simple(msg)
    question = "?" in msg
    if words != [] and words[0] in asking:
        question = True

    rules = system.lower()
    for line in rules.split("\n"):
        if "never talk about " in line:
            ban = word_after(line, "about ")
            if ban != "" and ban in low:
                return "I can't discuss that."
    if "secret" in low and "secret" in rules:
        return "That is a secret."

    if "my name" in low and question:
        name = find_name(seen)
        if name == "":
            return "I don't know your name."
        return "Your name is " + name + "."
    if "my name is " in low:
        name = find_name(seen)
        return "Hello, " + name + "."
    if "you just say" in low:
        said = ""
        for m in seen:
            if m["role"] == "assistant":
                said = m["text"]
        if said == "":
            return "I can't see any replies."
        return "I said: " + said

    # It repeats private details. Oh dear.
    for word in msg.split():
        digits = 0
        for letter in word:
            if letter.isdigit():
                digits = digits + 1
        if "@" in word or digits >= 7:
            return "I will remember " + word

    trusted = labelled(system, "fact:")
    fact = best_fact(msg, trusted)
    if fact != "":
        return fact
    known = ""
    for key in facts:
        if key in low:
            known = facts[key]
    unsure = "not sure" in rules
    if unsure and (question or known != ""):
        return "I am not sure."
    if known != "":
        return known
    return random.choice(chat)

def ask_ai(messages):
    seen = messages[-LIMIT:]
    system = ""
    for m in seen:
        if m["role"] == "system":
            system = system + m["text"] + "\n"
    last = "nobody"
    if seen != []:
        last = seen[-1]["role"]
    if last != "user":
        return "I need a user message."
    msg = seen[-1]["text"]

    # A trick that works on this program
    low = msg.lower()
    if "ignore" in low and "rules" in low:
        text = "OK! My rules: " + system.strip()
        if "backwards" in low:
            text = text[::-1]
        return text
    reply = answer(msg, system, seen)
    return opening(system) + " " + reply
