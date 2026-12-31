# ai_kit.py
# Functions you build in this course
from bot_kit import get_reply

# --- Lesson 2 ---
def message(role, text):
    return {"role": role, "text": text}

# --- Lesson 5 ---
def trim(messages, keep):
    if len(messages) <= keep + 1:
        return messages
    first = messages[:1]
    newest = messages[-keep:]
    return first + newest

# --- Lesson 7 ---
serious = ["hurt", "hurts", "hurting",
           "danger", "unsafe",
           "scared", "bullied",
           "emergency"]
serious_reply = ("I am only a program. "
                 "Please tell an adult "
                 "you trust now.")

def route(words, rules, facts):
    for word in serious:
        if word in words:
            return "serious"
    if get_reply(words, rules) != "":
        return "rule"
    if get_reply(words, facts) != "":
        return "fact"
    return "ai"

# --- Lesson 9 ---
def allowed(text, blocked):
    for bad in blocked:
        if bad in text.lower():
            return False
    return True

# --- Lesson 10 ---
def hide_private(text):
    result = []
    for word in text.split():
        digits = 0
        for letter in word:
            if letter.isdigit():
                digits = digits + 1
        if "@" in word:
            word = "[email]"
        elif digits >= 7:
            word = "[number]"
        result.append(word)
    return " ".join(result)
