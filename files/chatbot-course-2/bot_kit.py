# bot_kit.py
# Functions you build in this course

# --- From Chatbots Basic ---
def clean(msg):
    msg = msg.lower()
    for mark in "!?.,'":
        msg = msg.replace(mark, "")
    return msg.split()

# --- Lesson 1 ---
def score(key, words):
    total = 0
    for word in key.split():
        if word in words:
            total = total + 1
    return total

def get_reply(words, rules):
    best = 0
    reply = ""
    for key in rules:
        points = score(key, words)
        if points > best:
            best = points
            reply = rules[key]
    return reply

# --- Lesson 2 ---
def main_words(words, same):
    result = []
    for word in words:
        if word in same:
            word = same[word]
        result.append(word)
    return result

# --- Lesson 3 ---
def alike(a, b):
    if a[0] != b[0]:
        return 0
    left = list(b)
    shared = 0
    for letter in a:
        if letter in left:
            left.remove(letter)
            shared = shared + 1
    longest = max(len(a), len(b))
    return shared / longest

def fix_words(words, known):
    result = []
    for word in words:
        for good in known:
            near = alike(word, good)
            if near >= 0.8:
                word = good
                break
        result.append(word)
    return result

# --- Lesson 6 ---
def pick(words, choices):
    for word in words:
        if word in choices:
            return word
    return ""

# --- Lesson 9 ---
def save(name, data):
    with open(name, "w") as file:
        for key in data:
            line = key + "|" + data[key]
            file.write(line + "\n")

def load(name):
    data = {}
    try:
        with open(name) as file:
            for line in file:
                pair = line.strip().split("|")
                if len(pair) == 2:
                    data[pair[0]] = pair[1]
    except FileNotFoundError:
        pass
    return data
