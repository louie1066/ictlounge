#!/usr/bin/env python3
"""Lessons and notes for Electronics Basic, Section 6: writes content/electronics-course/section-6.json and notes-6.json.
Edit and re-run; never hand-edit the JSON.   python3 scripts/make_electronics_section6.py
Key words and Remember boxes were approved by Mark (1 Jan 2027): do not change them without asking."""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "content" / "electronics-course"


def h(x, y):                      # a hole: rows 16 and 17 are the bottom + and - lines, row 14 is row a
    return f"h:{x},{y}"


def W(i, a, b, color="blue"):
    return {"id": i, "a": a, "b": b, "color": color}


def P(i, kind, x, y, turn=0, **more):
    return dict(id=i, type=kind, x=x, y=y, turn=turn, **more)


BAT = P("B1", "battery", 2, 19)
RAILS = [W("W1", "p:B1:0", h(2, 16), "red"), W("W2", "p:B1:1", h(4, 17), "black")]


def plus(i, x):                   # + line to row a
    return W(i, h(x, 16), h(x, 14), "red")


def minus(i, x):                  # row a to - line
    return W(i, h(x, 14), h(x, 17), "black")


def task(title, html, hint, parts, wires, answer_wires, steps, checks, solution, done, answer_parts=None, board="breadboard", size=None, **more):
    elec = dict(board=board, **(size or ({"cols": 15} if board == "breadboard" else {})), parts=[],
                start={"parts": parts, "wires": wires}, answer={"parts": answer_parts or parts, "wires": answer_wires}, steps=steps)
    for k in ("meter", "modes", "numbers", "ask", "values"):
        if k in more:
            elec[k] = more[k]
    if "probes" in more:
        elec["answer"].update(probes=more["probes"], mode=more["mode"])
    return dict(type="code", title=title, html=f"<p>{html}</p>", hint=hint, elec=elec, checks=checks, solution=solution, done=done)


def pic(name, alt):
    return {"src": f"electronics-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def learn(title, html, **more):
    return dict(type="learn", title=title, html=html, **more)


def quiz(ask, options, explain, **more):      # the right answer is first; the site shuffles the options
    return dict(type="quiz", ask=ask, options=options, answer=0, explain=explain, **more)


def fill(ask, code, extra, explain, **more):
    return dict(type="fill", ask=ask, code=code, extra=extra, explain=explain, **more)


def term(word, say, eg):
    return {"word": word, "say": say, "eg": eg}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def tap(say, *what, **more):
    return dict(say=say, tap=list(what), **more)


def nxt(say):
    return {"say": say, "done": "next"}


def join(a, b, say, **more):
    return tap(say, a, b, **more)


def works(label, fail, on, **more):
    return dict(type="works", on=on, label=label, fail=fail, **more)


SAFE = {"type": "safe", "label": "Is safe", "fail": ""}
ASKS = {"type": "asks", "label": "Has the right answer", "fail": ""}

T = {
    "checklist": term("Success checklist", "A list of what the finished project must do.", "“Stays bright for 15 seconds”"),
    "slide": term("Slide switch", "A switch that stays where you slide it.", "The on/off switch on a toy"),
    "stage": term("Stage", "A small part of a build that you test before you go on.", "Stage 1: switch and diode"),
    "fair": term("Fair test", "A test where you change one thing and keep the rest the same.", "Change only the capacitor"),
}
REMEMBER = [
    ["Plan first: say what it must do, then choose the parts.", "The diode guards the circuit. The capacitor stores electricity. The transistor switches the LED.",
     "The capacitor feeds only the base. That tiny current makes it last much longer.", "The battery lights the LED. The transistor controls it."],
    ["Build in stages, and test each one.", "With real parts, take the battery out before you change anything.",
     "Check three parts for direction: the stripe on the diode, the stripe on the capacitor, and the long leg of the LED.",
     "Check the transistor's legs: emitter, base, collector (2N3904, flat side facing you)."],
    ["Test every point on your success checklist.", "On our bench, the light stays bright for about 24 seconds. It goes out after just over a minute. Real parts can be different.",
     "Change one thing at a time, then test again.", "A second LED needs its own 470 Ω resistor. The light is then bright for a shorter time."],
]
END = ["Current needs a complete loop.", "Give every LED a resistor.", "Plan, build in stages, test, then improve.", "Use only a battery of 9 V or less. Never use mains electricity."]

# ---------- The Goodnight Light board ----------
# The top + line is the guarded supply: battery + > slide switch (columns 1 to 3) > diode (column 3, upright) > top + line.
# Top + line > button (4 to 6) > 470 > capacitor (+ in column 10). Capacitor + > 10 k (column 10, upright) > base. Emitter > top - line.
# Top + line > 470 (column 12, upright) > LED > collector (column 11). The button and the LED are both in columns 1 to 12, so a phone shows them together.
SIZE = {"cols": 16}


def board(uf=1000, on=True, stage=3, two=False):
    parts = [BAT, P("L1", "slide", 1, 13, on=on), P("P1", "diode", 3, 10, 3), P("D1", "led", 12, 7, 2, value="red"), P("R3", "resistor", 12, 0, 1, value=470)]
    if stage > 1:
        parts += [P("K1", "button", 4, 7), P("R1", "resistor", 6, 12, value=470), P("R2", "resistor", 10, 6, 1, value=10000), P("T1", "npn", 9, 4)]
    if stage > 2:
        parts += [P("C1", "capacitor", 10, 13, value=uf)]
    if two:
        parts += [P("D2", "led", 14, 7, 2, value="red"), P("R4", "resistor", 14, 0, 1, value=470)]
    return parts


SUPPLY = [W("W1", "p:B1:0", h(2, 14), "red"), W("W2", "p:B1:1", h(4, 17), "black")]      # battery + to the middle leg of the slide switch, battery - to the bottom - line
LINK = [W("W3", h(16, 17), h(16, 1), "black")]                                            # the two - lines
GUARD = [W("W4", h(3, 3), h(3, 0), "red")]                                                # the stripe end of the diode to the top + line
LED_MINUS = [W("W5", h(11, 3), h(11, 1), "black")]                                         # stage 1 only: the LED straight to -
EMIT, FEED, CAP = [W("W6", h(9, 3), h(9, 1), "black")], [W("W7", h(4, 0), h(4, 3), "red")], [W("W8", h(11, 14), h(11, 17), "black")]
BASE = SUPPLY + LINK + GUARD
FULL = BASE + EMIT + FEED + CAP
TWO = [W("W9", h(13, 3), h(11, 3), "green")]
BACK = [W("W1", "p:B1:1", h(2, 14), "red"), W("W2", "p:B1:0", h(4, 17), "black")] + FULL[2:]     # the battery the wrong way round


def glows(sec, label, fail):
    return {"type": "stays_on", "of": "led", "hold": "button", "seconds": 2, "bright": sec, "out": 120, "label": label, "fail": fail}


def hold(say):
    return tap(say, "K1", once=True)


OFF_FIRST = works("Is off before you press", "Nothing should join the base to + before you press.", [], off=["led"], when={"slide": True, "button": False})   # name the slide switch: the marker accepts either way when it is not named
SAFE_FLIP = {"type": "safe", "flip": True, "label": "Is safe, even with the battery the wrong way round", "fail": "The diode must guard the whole circuit."}

# 6.1: the slide switch on its own
SLIDE = [BAT, P("L1", "slide", 2, 13, on=False), P("R1", "resistor", 4, 11, value=470), P("D1", "led", 8, 13, value="red")]
SLIDE_W = RAILS + [plus("W3", 3), minus("W4", 9)]
TASK_SLIDE = task("Try a slide switch", "A slide switch has three legs. The middle leg is always used. Add two wires, then slide the switch.",
    "The + line goes to the middle leg of the switch, in column 3.", SLIDE, RAILS, SLIDE_W,
    [join(h(3, 16), h(3, 14), "Feed the middle leg. Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>.", word=["slide switch", "A switch that stays where you slide it."]),
     join(h(9, 14), h(9, 17), "Tap hole <b>a9</b>. Then tap hole 9 in the <b>blue − line</b>."),
     tap("Tap the <b>slide switch</b>. It slides to the right, and the LED lights.", "L1", once=True),
     nxt("Look: the switch stays on when you take your finger away. A push button does not. Then tap <b>Next</b>.")],
    [works("Lights the LED when the switch is on", "Check both wires.", ["led"], when={"slide": True}), works("Turns off with the switch", "The + line must go to the middle leg.", [], off=["led"], when={"slide": False}), SAFE],
    ["Join the + rail to a3.", "Join a9 to the − rail.", "Slide the switch."], "A slide switch stays where you leave it, so it is a good main switch.")

# 6.2: three stages
TASK_STAGE1 = task("Stage 1: switch, diode and LED", "The battery, the slide switch and the diode feed the <strong>top + line</strong>. The LED and its resistor are in place. Add three wires.",
    "The stripe end of the diode goes to the top + line. The LED goes to the top − line.", board(on=False, stage=1), SUPPLY, BASE + LED_MINUS,
    [join(h(3, 3), h(3, 0), "Join the diode to the top + line. Tap hole <b>j3</b>. Then tap hole 3 in the <b>top red + line</b>."),
     join(h(11, 3), h(11, 1), "Join the LED to −. Tap hole <b>j11</b>. Then tap hole 11 in the <b>top blue − line</b>."),
     join(h(16, 17), h(16, 1), "Join the two − lines. Tap hole 16 in the <b>bottom blue − line</b>. Then tap hole 16 in the <b>top blue − line</b>."),
     tap("Test it. Tap the <b>slide switch</b>. The LED lights.", "L1", once=True)],
    [works("Lights the LED when the switch is on", "Check all three wires.", ["led"], when={"slide": True}), works("Turns off with the switch", "The current must go through the switch.", [], off=["led"], when={"slide": False}),
     {"type": "series", "of": ["diode", "led"], "label": "Sends the current through the diode", "fail": "The diode must feed the top + line."}, SAFE_FLIP],
    ["Join j3 to the top + rail.", "Join j11 to the top − rail.", "Join the two − rails in column 16.", "Turn on the slide switch."], "Stage 1 works. The supply is guarded, and the LED is good.", size=SIZE)
TASK_STAGE2 = task("Stage 2: transistor and button", "Now the transistor takes over. Take out the LED's wire to −, so that its current must go through the transistor. Then add two wires.",
    "The emitter is the left leg, in column 9. The button is fed from the top + line.", board(stage=2), BASE + LED_MINUS, BASE + EMIT + FEED,
    [tap("Tap the black wire from <b>j11</b> to the <b>top − line</b>. Then tap <b>Delete</b>.", "W5", "do:delete"),
     join(h(9, 3), h(9, 1), "Join the emitter to −. Tap hole <b>j9</b>. Then tap hole 9 in the <b>top blue − line</b>.", word=["emitter", "The leg where both currents come out."]),
     join(h(4, 0), h(4, 3), "Feed the button. Tap hole 4 in the <b>top red + line</b>. Then tap hole <b>j4</b>."),
     hold("Test it. Hold the <b>red push button</b>. The LED lights."),
     nxt("Let go. The LED goes out at once. Nothing stores electricity yet. Then tap <b>Next</b>.")],
    [works("Lights the LED when you press", "Check the emitter and the button.", ["led"], when={"slide": True, "button": True}), OFF_FIRST, SAFE_FLIP],
    ["Delete the wire from j11 to the top − rail.", "Join j9 to the top − rail.", "Join the top + rail to j4."], "Stage 2 works. The button switches the transistor, and the transistor switches the LED.", size=SIZE)
TASK_STAGE3 = task("Stage 3: the capacitor", "The capacitor is on the board, but its − leg is not joined yet. One wire finishes the Goodnight Light.",
    "The − leg of the capacitor is in column 11, in the bottom half.", board(), BASE + EMIT + FEED, FULL,
    [join(h(11, 14), h(11, 17), "Join the capacitor's − leg. Tap hole <b>a11</b>. Then tap hole 11 in the <b>bottom blue − line</b>."),
     hold("Hold the <b>red push button</b> for 2 seconds. The capacitor charges."),
     nxt("Let go and watch. The LED stays bright for about 24 seconds, then it fades. Then tap <b>Next</b>.")],
    [OFF_FIRST, glows(15, "Stays bright for 15 seconds or more", "Check the wire from a11 to the − line."), SAFE_FLIP],
    ["Join a11 to the bottom − rail.", "Hold the button for 2 seconds, then let go."], "You have built the Goodnight Light.", size=SIZE)

# 6.3: test and improve
TASK_MEASURE = task("Test 1: is the current safe?", "Your checklist says 20 mA or less. Turn on the main switch, light the LED and read its current.",
    "Tap the LED while it is bright. Its current shows under the board.", board(on=False), FULL, FULL,
    [tap("Tap the <b>slide switch</b> to turn it on. The LED is still off. That is right.", "L1", once=True),
     hold("Hold the <b>red push button</b> for 2 seconds, then let go."),
     tap("Tap the <b>LED</b> while it is bright.", "D1", once=True),
     nxt("Read its mA under the board. Answer the question. Then tap <b>Next</b>.")],
    [ASKS, {"type": "amps", "of": "led", "min": 10, "max": 20, "when": {"button": True, "slide": True}, "label": "Keeps the LED current under 20 mA", "fail": "It should be about 13 mA."}, OFF_FIRST, SAFE],
    ["Turn on the slide switch.", "Hold the button for 2 seconds.", "Tap the LED. It shows about 13.2 mA."], "About 13 mA is under 20 mA, so the LED is safe.", size=SIZE, numbers=True,
    ask=[{"say": "How many milliamps go through the LED while it is bright?", "unit": "mA", "answer": 13.2, "tol": 5, "fail": "that is not right. Hold the button again, then tap the LED while it is bright."}])
TASK_FLIP = task("Test 2: the battery the wrong way round", "Someone joined this battery the wrong way round. See what the diode does. Then put it right.",
    "Battery + goes to a2, the middle leg of the slide switch. Battery − goes to the bottom − line.", board(), BACK, FULL,
    [hold("Hold the <b>red push button</b>. Nothing lights, and there is no warning. The diode blocks the current."),
     tap("Now put it right. Tap the <b>red wire</b> at the battery. Then tap <b>Delete</b>.", "W1", "do:delete"),
     tap("Tap the <b>black wire</b> at the battery. Then tap <b>Delete</b>.", "W2", "do:delete"),
     join("p:B1:0", h(2, 14), "Tap the <b>+ dot</b> on the battery. Then tap hole <b>a2</b>."),
     join("p:B1:1", h(4, 17), "Tap the <b>− dot</b> on the battery. Then tap hole 4 in the <b>bottom blue − line</b>."),
     hold("Hold the <b>red push button</b> again. The LED lights. Nothing was broken.")],
    [works("Lights the LED when you press", "Battery + must go to the slide switch.", ["led"], when={"slide": True, "button": True}), SAFE_FLIP],
    ["Delete both battery wires.", "Join battery + to a2.", "Join battery − to the bottom − rail."], "The diode kept every part safe.", size=SIZE)
TASK_FAIR = task("Test 3: a fair test", "Does the capacitor set the time? Change only the capacitor, and keep the rest the same. Start with 100 µF.",
    "Tap the capacitor. Then choose 1000 µF under the board.", board(100), FULL, FULL,
    [hold("This one is 100 µF. Hold the <b>red push button</b> for 2 seconds."),
     nxt("Let go. The light is bright for only about 2 or 3 seconds. Then tap <b>Next</b>."),
     tap("Tap the <b>capacitor</b>, the blue part with a stripe.", "C1"),
     {"say": "Tap <b>1000 µF</b> under the board.", "tap": ["C1", "value:1000"], "done": {"type": "part", "kind": "capacitor:1000", "fail": ""}, "once": True},
     hold("Hold the <b>red push button</b> for 2 seconds."),
     nxt("Let go and watch. Answer the question under the board. Then tap <b>Next</b>.")],
    [{"type": "part", "kind": "capacitor:1000", "label": "Uses the 1000 µF capacitor", "fail": "Choose 1000 µF."}, glows(15, "Stays bright for 15 seconds or more", "Choose a capacitor with more µF."), ASKS, SAFE],
    ["Tap the capacitor.", "Choose 1000 µF."], "Only the capacitor changed, so the capacitor made the difference.", size=SIZE, answer_parts=board(1000), values={"capacitor": [100, 470, 1000]},
    ask=[{"say": "1000 µF is 10 times 100 µF. About how many times as long is the light bright?", "options": ["Twice as long", "10 times as long", "100 times as long"], "answer": 1, "fail": "Try both again, and count the seconds."}])
TASK_TWO = task("Improve it: add a second LED", "A second LED and its own 470 Ω resistor are on the board. Join it to the collector, so that the transistor switches both.",
    "The short leg of the new LED is in column 13. The collector is in column 11.", board(two=True), FULL, FULL + TWO,
    [join(h(13, 3), h(11, 3), "Tap hole <b>j13</b>. Then tap hole <b>j11</b>."),
     hold("Hold the <b>red push button</b> for 2 seconds. Both LEDs light. On a phone, slide the board to see them both."),
     nxt("Let go and watch. The light is bright for a shorter time than before. Then tap <b>Next</b>.")],
    [works("Lights both LEDs when you press", "Check the wire from j13 to j11.", ["D1", "D2"], when={"slide": True, "button": True}), {"type": "parallel", "of": ["D1", "D2"], "label": "Gives each LED its own path", "fail": "Each LED needs its own resistor and path."},
     glows(10, "Stays bright for 10 seconds or more", "Use the 1000 µF capacitor."), SAFE_FLIP],
    ["Join j13 to j11."], "Two LEDs give more light, but for a shorter time.", size=SIZE)

# ---------- LESSON TEXT ----------

# ---------- 6.1 Plan It ----------
l1 = [
    learn("The Goodnight Light",
          "<p>Your final project is a night light.</p><ol><li>Hold the button for 2 seconds.</li><li>Let go. The light stays bright.</li><li>Later, it fades out by itself.</li></ol><p>It uses a diode, a capacitor and a transistor together.</p>",
          cheat=cheat(("Goodnight Light", "Hold, let go, it fades"))),
    learn("What must it do?",
          "<p>Before you build, write a <strong>success checklist</strong>.</p><!--term--><ul><li>It is off before you press.</li><li>It stays bright for 15 s or more, then fades.</li><li>The LED gets 20 mA or less.</li><li>It is safe if the battery is the wrong way round.</li><li>You can explain each part.</li></ul>",
          terms=[T["checklist"]], cheat=cheat(("Checklist", "What it must do"))),
    quiz("Which one belongs on the success checklist?", ["The LED gets 20 mA or less", "The board is a nice colour", "The wires are all very long", "The button is the best part"],
         "A checklist says what the project must do, so that you can test it."),
    learn("A job for each part",
          "<p>The 9 V battery gives the power. Each part then has one main job.</p><p>The resistors help too. The 470 Ω resistors limit current. The 10 kΩ resistor keeps the base current small.</p>",
          image=pic("s6-plan", "Six boxes in a chain, each with a part and its job: slide switch, on or off. Diode, guard. Push button, start. Capacitor, store. Transistor, switch. LED, light"),
          cheat=cheat(("Diode", "Guard"), ("Capacitor", "Store"), ("Transistor", "Switch"))),
    quiz("Which part keeps the light on after you let go of the button?", ["The capacitor", "The diode", "The push button", "The slide switch"],
         "The capacitor stores electricity and gives it back after you let go."),
    learn("A switch that stays",
          "<p>The main on/off switch is a <strong>slide switch</strong>.</p><!--term--><p>It has three legs. The middle leg is always used, with one outside leg.</p>",
          terms=[T["slide"]], cheat=cheat(("Slide switch", "Stays where you slide it"))),
    TASK_SLIDE,
    learn("Three paths",
          "<p>Follow each path in the circuit diagram with your finger.</p><ol><li><strong>Supply:</strong> battery +, slide switch, diode, + line.</li><li><strong>Charging:</strong> + line, button, 470 Ω, capacitor, −.</li><li><strong>LED:</strong> + line, 470 Ω, LED, transistor, −.</li></ol><p>The capacitor also feeds the base through 10&nbsp;kΩ, from point A.</p>",
          image=pic("s6-diagram", "Circuit diagram of the Goodnight Light. Battery plus goes through a slide switch and a diode to the plus line. One path goes through a push button and 470 ohms to point A. A 1000 microfarad capacitor joins point A to minus, and 10 kilohms joins point A to the base. Another path goes through 470 ohms and an LED to the collector. The emitter goes to minus"),
          cheat=cheat(("Supply", "Switch, diode, + line"), ("Charging", "Button, 470 Ω, capacitor"), ("LED", "470 Ω, LED, transistor"))),
    quiz("Which path fills the capacitor when you hold the button?", ["The charging path", "The LED path", "The path through 10 kΩ", "No path, it is always full"],
         "Current goes from the + line through the button and 470 Ω into the capacitor."),
    learn("Why it lasts so long",
          "<p>In Section 5, a 1000 µF capacitor fed an LED directly. The LED was out after about 1.7 s.</p><p>Now the capacitor feeds only the base, through 10 kΩ. That takes under 1 mA, so the capacitor empties much more slowly.</p><p>The battery still lights the LED.</p>",
          cheat=cheat(("Base only", "Tiny current, longer light"))),
    quiz("Why does the capacitor last so much longer now?", ["It feeds only a tiny current into the base", "It is filled again by the light from the LED", "The diode makes more electricity for it", "The slide switch holds the light on"],
         "A smaller current empties the capacitor more slowly."),
    fill("Work out the LED current. The diode uses 0.7 V and the LED uses 2 V.", ["9 − 0.7 − 2 = [[6.3]] V for the resistor.", "6.3 ÷ 470 = about [[13]] mA."], ["8.3", "26"],
         "About 13 mA is under 20 mA, so the LED is safe.", remember=REMEMBER[0]),
]

# ---------- 6.2 Build It ----------
l2 = [
    learn("Build in stages",
          "<p>Do not build everything at once. Build one <strong>stage</strong>, test it, then add the next.</p><!--term--><p>If something is wrong, you know where to look: in the newest stage.</p>",
          image=pic("s6-stages", "Three stages. Stage 1: slide switch, diode and LED, and the LED lights. Stage 2: add the button and transistor, and the LED lights while you hold. Stage 3: add the capacitor, and the light stays on, then fades"),
          terms=[T["stage"]], cheat=cheat(("Stage", "Build a bit, then test"))),
    quiz("Why do you test after each stage?", ["So that you find a fault early", "So that the battery gets fuller", "So that the LED gets brighter", "So that you can skip the checklist"],
         "A small test is easier to fix than a whole build."),
    learn("Stage 1 adds power and light",
          "<p>First you join the guarded supply and the LED. The slide switch turns it on. The diode guards it.</p>",
          cheat=cheat(("Stage 1", "Switch, diode, LED"))),
    TASK_STAGE1,
    quiz("In Stage 1, what turns the LED on and off?", ["The slide switch", "The diode", "The resistor", "The capacitor"],
         "The slide switch makes or closes the gap in the supply path."),
    learn("Stage 2 adds control",
          "<p>Next, the transistor goes into the LED's path. The push button feeds current towards its base.</p>",
          cheat=cheat(("Stage 2", "Button and transistor"))),
    TASK_STAGE2,
    quiz("In Stage 2 the light works, but it goes out at once when you let go. Why?", ["Nothing stores electricity yet", "The diode is blocking the button", "The LED needs no resistor", "The slide switch has turned itself off"],
         "The capacitor is not joined yet, so the base gets no current after you let go."),
    learn("Stage 3 adds time",
          "<p>Last, join the capacitor. It fills while you hold the button. After you let go, it keeps feeding the base.</p>",
          cheat=cheat(("Stage 3", "Capacitor"))),
    TASK_STAGE3,
    quiz("While the light stays on, what feeds the base?", ["The capacitor", "The push button", "The LED", "The diode"],
         "The button is open, so only the capacitor feeds the base."),
    learn("Real parts (optional)",
          "<p>Build a real one only with an adult. Take the battery out before you build or change anything.</p><ul><li>The capacitor must be marked 16 V or more.</li><li>The slide switch has three legs. Use the middle leg and one outside leg.</li></ul><p>Check every direction and leg before the battery goes in.</p>",
          cheat=cheat(("Real build", "With an adult, battery out")), remember=REMEMBER[1]),
]

# ---------- 6.3 Test and Improve It ----------
l3 = [
    learn("Test your checklist",
          "<p>A build is not finished until you test it. Go through your success checklist, one point at a time.</p><p>Start with the current, then the wrong-way battery, then the time. The final quiz checks that you can explain each part.</p>",
          cheat=cheat(("Test", "One point at a time"))),
    TASK_MEASURE,
    quiz("The LED gets about 13 mA. Does it pass the checklist?", ["Yes, it is 20 mA or less", "No, it must be exactly 20 mA", "No, it must be over 20 mA", "No, it must be under 10 mA"],
         "13 mA is under the limit of 20 mA."),
    TASK_FLIP,
    learn("Change one thing",
          "<p>Which part sets the time? To find out, do a <strong>fair test</strong>.</p><!--term--><p>If you change two things, you cannot tell which one made the difference.</p>",
          terms=[T["fair"]], cheat=cheat(("Fair test", "Change one thing only"))),
    TASK_FAIR,
    learn("Bright times",
          "<p>These are the times on our bench. Real transistors and capacitors vary, so your times may not match.</p>",
          image=pic("s6-times", "Bright time on our bench: 100 microfarads about 2.5 seconds, 470 microfarads about 12 seconds, 1000 microfarads about 24 seconds"),
          cheat=cheat(("More µF", "Bright for longer"))),
    learn("An improvement",
          "<p>You could add a second LED, with its own 470 Ω resistor. The transistor then switches both.</p><p>More light, but what happens to the time? Try it.</p>",
          cheat=cheat(("Second LED", "Its own 470 Ω resistor"))),
    TASK_TWO,
    learn("Why a shorter time?",
          "<p>With two LEDs, the transistor must pass twice the current: about 26 mA. So it needs about twice the base current.</p><p>The capacitor's current falls as it empties. It becomes too small sooner: after about 18 s on our bench, not 24 s.</p>",
          cheat=cheat(("2 LEDs", "About 26 mA, shorter time"))),
    quiz("Why is the light bright for a shorter time with two LEDs?", ["The transistor needs more base current", "The second LED stores no electricity", "The diode uses up twice as much", "The battery is the wrong way round"],
         "The falling base current becomes too small sooner."),
    learn("Find the fault",
          "<ul><li><strong>Never on:</strong> check the slide switch, the battery, and which way round the diode and LED are.</li><li><strong>Always on:</strong> look for a wire that joins + to the base.</li><li><strong>Goes out at once:</strong> check both legs of the capacitor.</li></ul>",
          cheat=cheat(("Never on", "Switch, battery, directions"), ("Out at once", "Check the capacitor"))),
    quiz("The light works while you hold the button, but goes out at once. What do you check?", ["The capacitor and its wires", "The slide switch and battery", "The colour of the LED", "The length of the red wire"],
         "Without the capacitor, nothing feeds the base after you let go.", remember=REMEMBER[2]),
]

# ---------- 6.4 Final Quiz and Certificate ----------
QUIZ = [
    ("Which power source may you use for your circuits?", ["A battery of 9 V or less", "A mains wall socket", "A 12 V car battery", "Any plug with a switch"], "Never use mains electricity."),
    ("What does a circuit need so that current can flow?", ["A complete loop", "A single wire", "A gap in the middle", "Two batteries"], "A gap anywhere stops the current."),
    ("Which of these is a conductor?", ["A steel paper clip", "A plastic ruler", "A glass marble", "A rubber band"], "Metals are conductors."),
    ("Where does the meter go to measure current?", ["In a gap in the loop", "Straight across the battery", "One probe on each side of a part", "On the plastic of a wire"], "The current must go through the meter."),
    ("A 9 V battery is joined to a 1 kΩ resistor. What is the current?", ["9 mA", "90 mA", "1 mA", "900 mA"], "9 V ÷ 1000 Ω = 0.009 A, which is 9 mA."),
    ("On a breadboard, which holes are joined?", ["a7, b7 and c7", "a7, a8 and a9", "e7 and f7 only", "Every hole on the board"], "Five holes in a column are joined."),
    ("Why does an LED need a resistor?", ["To keep its current small enough", "To turn it round the right way", "To store electricity for later", "To make the battery stronger"], "Keep the LED current at 20 mA or less."),
    ("Two branches are in parallel. One has a gap. What happens to the other?", ["It still works", "It stops too", "It gets no voltage", "It becomes a switch"], "Each branch has its own path."),
    ("What does a diode do?", ["Lets current through one way only", "Stores electricity for later use", "Controls a bigger current", "Measures the volts in a loop"], "The end with the stripe faces −."),
    ("What does a capacitor do?", ["Stores a little electricity", "Lets current go one way only", "Measures how much current flows", "Makes a gap when you slide it"], "It charges, then it discharges."),
    ("Which leg of a transistor takes the small control current?", ["The base", "The collector", "The emitter", "The long leg"], "The base controls the bigger current."),
    ("What does the diode protect the Goodnight Light from?", ["A battery the wrong way round", "A button held for too long", "A light that fades too slowly", "A capacitor with more µF"], "The diode blocks current that tries to go the wrong way."),
    ("You want the Goodnight Light to be bright for longer. What helps?", ["A capacitor with more µF", "A capacitor with fewer µF", "A second LED on the transistor", "Taking out the capacitor"], "More microfarads means more stored electricity."),
]
l4 = [
    learn("The last quiz", "<p>Here are 15 questions about the whole course. Take your time.</p>", cheat=cheat(("Final quiz", "Sections 1 to 6"))),
    *[quiz(a, o, e, title=f"Question {n} of 15") for n, (a, o, e) in enumerate(QUIZ, 1)],
    fill("Fill in the blanks.", ["V = I × [[R]].", "Current needs a complete [[loop]]."], ["µF", "gap"],
         "Volts equal amps times ohms, and current needs a loop.", title="Question 14 of 15: fill in the blanks"),
    fill("Fill in the blanks.", ["In the Goodnight Light, the [[capacitor]] feeds the base.", "The [[transistor]] switches the LED."], ["diode", "battery"],
         "The capacitor feeds the base, and the transistor controls the LED.", title="Question 15 of 15: fill in the blanks"),
    learn("Course complete",
          "<p>Well done. You can now:</p><ul><li>stay safe and make a complete loop</li><li>measure circuits and use Ohm's law</li><li>build on a breadboard and find faults</li><li>use diodes, capacitors and transistors</li><li>plan, build, test and improve a project</li></ul>"
          "<p>Tap <strong>Finish lesson</strong>. Your certificate then appears at the bottom of this page. Type your name and print it.</p>"
          "<p>A good next step is our <a href=\"../logic-course/index.html\">Logic Gates Basic</a> course.</p>",
          cheat=cheat(("Next", "Logic Gates Basic")), remember=END),
]

LESSONS = [
    ("plan-it", "Plan It", "Decide what your night light must do, and what each part is for.", l1),
    ("build-it", "Build It", "Build the Goodnight Light in three stages, testing each one.", l2),
    ("test-and-improve", "Test and Improve It", "Test your checklist, run a fair test and try a second LED.", l3),
    ("final-quiz", "Final Quiz and Certificate", "Answer 15 questions about the whole course, then print your certificate.", l4),
]
section = {"lessons": [dict(id=i, title=t, summary=s, steps=steps) for i, t, s, steps in LESSONS]}
section["lessons"][-1].update(certificate=True, certificate_text="and can plan, build, test and improve a battery circuit.",
                              certificate_note="This is a Compute Lounge course certificate. It does not train you to work on mains electricity.")


# ---------- notes ----------
def concept(i, title, intro, terms, steps, images, example, mistakes, practice, remember):
    return dict(id=i, lesson=i, title=title, intro=f"<p>{intro}</p>",
                terms=[{"term": T[k]["word"], "say": T[k]["say"]} for k in terms], steps=steps, images=[pic(*x) for x in images],
                example={"title": example[0], "intro": f"<p>{example[1]}</p>", "explain": example[2]},
                mistakes=[dict(wrong=a, why=b, right=c) for a, b, c in mistakes],
                practice=[dict(level=l, title=t, task=f"<p>{q}</p>", solution=s, explain=f'<ul class="pc-points"><li>{e}</li></ul>')
                          for l, (t, q, s, e) in zip(("Easy", "Medium", "Challenge"), practice)],
                remember=remember)


def img(lesson):
    return [(s["image"]["src"].split("/")[1][:-4], s["image"]["alt"]) for s in LESSONS[lesson][3] if "image" in s]


notes = {
    "title": "Section 6 Notes: The Goodnight Light",
    "summary": "Notes for Section 6 of Electronics Basic: plan, build, test and improve the Goodnight Light, with diagrams, worked examples and practice tasks.",
    "concepts": [
        concept("plan-it", "Plan It", "The Goodnight Light stays bright after you let go of the button, then fades out.", ["checklist", "slide"],
                ["Write what the light must do.", "Give each part one job.", "Trace the supply path: battery, slide switch, diode, + line.", "Trace the charging path: button, 470 Ω, capacitor.", "Trace the LED path: 470 Ω, LED, transistor."],
                img(0), ("the LED current", "The LED path has a 9 V battery, a diode, a 470 Ω resistor and an LED.", ["The diode uses 0.7 V and the LED uses 2 V.", "9 − 0.7 − 2 = 6.3 V for the resistor.", "6.3 ÷ 470 = about 0.013 A, or 13 mA.", "That is under 20 mA."]),
                [("The capacitor should feed the LED directly.", "It empties in about 1.7 s.", "Let it feed the base through 10 kΩ.")],
                [("Name it", "What is a list of what the project must do called?", ["A success checklist."], "You test each point on it."),
                 ("Which part?", "Which part guards the circuit if the battery is the wrong way round?", ["The diode."], "It lets current through one way only."),
                 ("Explain it", "Why does the light last longer when the capacitor feeds the base?", ["The base takes under 1 mA, so the capacitor empties much more slowly."], "The battery still lights the LED.")],
                REMEMBER[0]),
        concept("build-it", "Build It", "Build the light in three stages and test each one before you go on.", ["stage"],
                ["Stage 1: slide switch, diode and LED.", "Turn it on. The LED should light.", "Stage 2: add the transistor and the button, and remove the LED's wire to −.", "Hold the button. The LED should light.", "Stage 3: join the capacitor. The light should stay on, then fade."],
                img(1), ("a light that goes out at once", "After Stage 2, the LED goes out as soon as you let go.", ["That is correct for Stage 2.", "Nothing stores electricity yet.", "Stage 3 adds the capacitor."]),
                [("Build everything, then test once.", "A fault could be anywhere.", "Test after each stage.")],
                [("First stage", "Which parts are tested in Stage 1?", ["The slide switch, the diode and the LED."], "They make the guarded supply and the light."),
                 ("Nothing lights", "In Stage 1 the LED stays off. Name two things to check.", ["Check that the slide switch is on, and which way round the diode is."], "The diode lets current through one way only."),
                 ("New stage", "Your light worked in Stage 1, but not in Stage 2. Where do you look first?", ["At the parts and wires added in Stage 2."], "Stage 1 has already passed its test.")],
                REMEMBER[1]),
        concept("test-and-improve", "Test and Improve It", "Test every point, then change one thing at a time.", ["fair"],
                ["Measure the LED current. It is about 13 mA.", "Check that the battery the wrong way round does no harm.", "Change only the capacitor, and time the light.", "Try a second LED with its own 470 Ω resistor."],
                img(2), ("two LEDs", "A second LED is added, with its own resistor.", ["The transistor now passes about 26 mA.", "It needs about twice the base current.", "The light is bright for about 18 s, not 24 s, on our bench."]),
                [("Change the capacitor and the LEDs together.", "You cannot tell which one changed the time.", "Change one thing, then test again.")],
                [("Fair or not?", "You change only the capacitor. Is this a fair test?", ["Yes."], "Everything else stays the same."),
                 ("Longer light", "Which gives a longer light: 470 µF or 1000 µF?", ["1000 µF."], "It stores more electricity."),
                 ("Always on", "The LED never goes out, even after a long wait. What do you look for?", ["A wire that joins + to the base."], "The base should get current only from the button or the capacitor.")],
                REMEMBER[2]),
    ],
}
for name, data in (("section-6.json", section), ("notes-6.json", notes)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
