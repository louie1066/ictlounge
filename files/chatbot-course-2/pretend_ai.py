# pretend_ai.py
# This is NOT a real AI. It is a short
# program that acts a bit like one.
# It sends nothing to the internet.
import random

# One of these facts is wrong on purpose.
facts = {
    "moon": "The Moon has almost no air.",
    "octopus": "An octopus has three hearts.",
    "shark": "Sharks have no bones.",
    "spider": "Spiders have six legs.",
}
chat = [
    "What a great question!",
    "I could talk about that all day.",
    "Interesting! Tell me more.",
]

def ask_ai(msg):
    for key in facts:
        if key in msg.lower():
            return facts[key]
    return random.choice(chat)
