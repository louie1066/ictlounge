#!/usr/bin/env python3
"""Lessons and notes for Electronics Basic, Section 3: writes content/electronics-course/section-3.json and notes-3.json.
Edit and re-run; never hand-edit the JSON.   python3 scripts/make_electronics_section3.py
Key words and Remember boxes were approved by Mark (1 Jan 2027): do not change them without asking."""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "content" / "electronics-course"


def h(x, y):                      # a hole: rows 16 and 17 are the bottom + and - lines, row 14 is row a, row 12 is row c
    return f"h:{x},{y}"


def W(i, a, b, color="blue"):
    return {"id": i, "a": a, "b": b, "color": color}


def P(i, kind, x, y, turn=0, **more):
    return dict(id=i, type=kind, x=x, y=y, turn=turn, **more)


BAT = P("B1", "battery", 2, 19)
RAILS = [W("W1", "p:B1:0", h(2, 16), "red"), W("W2", "p:B1:1", h(4, 17), "black")]
IN = W("W3", h(3, 16), h(3, 14), "red")       # + line to a3
OUTW = W("W4", h(8, 14), h(8, 17), "black")   # a8 to - line


def RES(v=470, x=3):
    return P("R1", "resistor", x, 12, value=v)


def LEDP(x=7, turn=0):
    return P("D1", "led", x, 13, turn, value="red")


def task(title, html, hint, parts, wires, answer_parts, answer_wires, steps, checks, solution, done, **more):
    elec = dict(board="breadboard", cols=15, parts=[], start={"parts": parts, "wires": wires},
                answer={"parts": answer_parts, "wires": answer_wires}, steps=steps)
    for k in ("meter", "modes", "numbers"):
        if k in more:
            elec[k] = more[k]
    if "probes" in more:
        elec["answer"].update(probes=more["probes"], mode=more["mode"])
    if "ask" in more:
        elec["ask"] = more["ask"]
    return dict(type="code", title=title, html=f"<p>{html}</p>", hint=hint, elec=elec, checks=checks,
                solution=solution, done=done)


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


def works(label, fail, on="led", **more):
    return dict(type="works", on=[on], label=label, fail=fail, **more)


SAFE = {"type": "safe", "label": "Is safe", "fail": ""}

T = {
    "bb": term("Breadboard", "A board full of holes that joins parts with no glue or solder.", "A 400-hole board"),
    "rail": term("Rail", "A long line of joined holes for + or −.", "The red + line"),
    "jump": term("Jumper wire", "A short wire with a pin at each end.", "Rail to hole a5"),
    "led": term("LED", "A small light that lets current through one way only.", "The power light on a charger"),
    "ledv": term("LED voltage", "The voltage an LED uses while it is lit.", "About 2 V for our red LED"),
    "std": term("Standard value", "A resistor value that shops sell.", "470 Ω, not 467 Ω"),
    "fault": term("Fault", "Something wrong that stops a circuit working properly.", "A leg in the wrong hole"),
    "push": term("Push button", "A switch that is on only while you hold it.", "A doorbell"),
    "morse": term("Morse code", "A code that sends letters as short and long signals.", "SOS is ··· −−− ···"),
}
REMEMBER = [
    ["Five holes in a column are joined: a to e, or f to j.", "The gap in the middle keeps the two groups apart.",
     "A rail is joined along its length. The + and − rails are separate.", "Never put both legs of a part in the same group of five."],
    ["The long leg is +. The short leg is −.", "An LED needs a resistor in its loop.",
     "Switches, push buttons and resistors work either way round. LEDs and buzzers do not."],
    ["First, take away the LED voltage: 9 V − 2 V = 7 V.", "Then divide by the resistance: 7 V ÷ 470 Ω = about 15 mA.",
     "Keep the LED current at 20 mA or less.", "More ohms means a dimmer LED."],
    ["Check the battery and the rails first.", "Follow the loop from + to −, one part at a time.",
     "Look for a gap, a part the wrong way round, or two legs in one group.", "Fix one thing, then test again."],
    ["A push button closes the loop only while you press it.", "A dot is a short flash. A dash is three times as long.",
     "SOS is three dots, three dashes, three dots."],
]
END = ["On a breadboard, know which holes are joined.", "An LED needs to be the right way round, with a resistor."]

# ---------- 3.1 The Breadboard ----------
BUZ = [BAT, P("Z1", "buzzer", 5, 12)]
BUZ_W = RAILS + [W("W3", h(5, 16), h(5, 14), "red"), W("W4", h(8, 14), h(8, 17), "black")]
l1 = [
    learn("Holes joined in groups",
          "<p>A <strong>breadboard</strong> lets you build a circuit by pushing legs into holes.</p><!--term--><p>Under the plastic are strips of metal. They join the holes for you.</p><ul><li>The five holes a, b, c, d and e in one column are joined.</li><li>The five holes f, g, h, i and j in one column are joined.</li><li>The gap in the middle keeps the two groups apart.</li><li>One column is <strong>not</strong> joined to the next.</li></ul>",
          image=pic("s3-inside-v2", "Inside a breadboard: holes a to e in a column are joined by a metal strip, and so are holes f to j. The gap keeps them apart"),
          terms=[T["bb"]], cheat=cheat(("a to e", "One column, joined"), ("f to j", "One column, joined"))),
    quiz("Which hole is joined to hole a3?", ["c3", "a4", "f3", "c4"], "Holes a to e in column 3 are joined. f3 is on the other side of the gap."),
    learn("Rails and jumper wires",
          "<p>The long lines at the top and bottom are the <strong>rails</strong>. Join the battery to them, and you can take + and − from anywhere along the board.</p><!--term--><p>A <strong>jumper wire</strong> joins one group of holes to another.</p><!--term--><p>On the Circuit Bench, tap one hole and then another to add a jumper wire.</p>",
          image=pic("s3-rails", "A breadboard with a red plus rail and a blue minus rail. The battery is joined to them, and jumper wires take power into the columns"),
          terms=[T["rail"], T["jump"]], cheat=cheat(("+ rail", "Joined along its length"), ("− rail", "Separate from +"))),
    learn("Do not skip a part",
          "<p>Put the two legs of a part in <strong>different</strong> columns.</p><p>If both legs are in one group, the metal strip joins them. The current goes along the strip and misses the part.</p>",
          image=pic("s3-skip", "Wrong: both legs of a resistor are in one column, so the current goes past it. Right: the legs are in different columns"),
          remember=REMEMBER[0]),
    fill("Tap the words to finish the sentences.", ["Five holes in one [[column]] are joined.", "The long lines for + and − are the [[rails]].", "Two legs of one part go in [[different]] columns."],
         ["row", "same"], "Columns of five are joined, and rails run along the board."),
    task("Make the buzzer sound", "The buzzer is already on the board. Give it power with four wires.",
         "Battery to rails first. Then + rail to the buzzer's + leg, and the buzzer's − leg to the − rail.",
         BUZ, [], BUZ, BUZ_W,
         [tap("Tap the <b>+ dot</b> on the battery. Then tap hole 2 in the <b>red + line</b>.", "p:B1:0", h(2, 16), word=["rail", "A long line of joined holes."]),
          tap("Tap the <b>− dot</b> on the battery. Then tap hole 4 in the <b>blue − line</b>.", "p:B1:1", h(4, 17)),
          tap("Tap hole 5 in the <b>red + line</b>. Then tap hole <b>a5</b>, below the buzzer's + leg.", h(5, 16), h(5, 14), word=["jumper wire", "A short wire with a pin at each end."]),
          tap("Tap hole <b>a8</b>. Then tap hole 8 in the <b>blue − line</b>.", h(8, 14), h(8, 17)),
          tap("Tap the <b>Sound</b> button under the board to hear it.", "do:sound")],
         [works("Makes the buzzer sound", "The buzzer is silent. Check all four wires.", on="buzzer"), SAFE],
         ["Join battery + to the + rail and battery − to the − rail.", "Join the + rail to a5.", "Join a8 to the − rail."],
         "The buzzer's legs are in different columns, so the current goes through it."),
    learn("Use a real breadboard (optional)",
          "<p>If you have the parts, build it for real. Take the battery off while you push parts in.</p><ul><li>Push each leg straight down.</li><li>Clip the battery snap on last.</li><li>Red goes to +. Black goes to −.</li></ul>"),
]

# ---------- 3.2 Light an LED ----------
LED_P = [BAT, RES(), LEDP()]
# Backwards: the resistor is on the right of an LED that has its + leg on the left. One tap of Turn flips it in its own holes (only from turn 0)
BACK_P, FLIP_P = [BAT, RES(x=8), LEDP(7)], [BAT, RES(x=8), LEDP(8, 2)]
BACK_W = RAILS + [W("W3", h(12, 16), h(12, 14), "red"), W("W4", h(7, 14), h(7, 17), "black")]
l2 = [
    learn("Meet the LED",
          "<p><strong>LED</strong> stands for light-emitting diode. That means a part that gives out light and lets current through one way.</p><!--term--><p>Look at its two legs. The <strong>long</strong> leg is +. The <strong>short</strong> leg is −.</p>",
          image=pic("s3-led-legs", "A red LED. The long leg is plus and the short leg is minus"),
          terms=[T["led"]], cheat=cheat(("Long leg", "+"), ("Short leg", "−"))),
    learn("It needs a resistor",
          "<p>An LED joined straight to a 9 V battery gets far too much current. It burns out.</p><p>A resistor in the same loop keeps the current small. It can go before the LED or after it.</p>",
          image=pic("s3-led-loop", "Circuit diagram: a 9 volt battery, a 470 ohm resistor and an LED in one loop")),
    quiz("What does an LED need in its loop?", ["A resistor", "A second battery", "A buzzer", "Nothing else"], "The resistor keeps the current small, so the LED is safe."),
    task("Light the LED", "The resistor and the LED are in place. Add two jumper wires.", "One wire brings + to the resistor. One takes the LED's short leg to −.",
         LED_P, RAILS, LED_P, RAILS + [IN, OUTW],
         [tap("Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>, below the resistor.", h(3, 16), h(3, 14)),
          tap("Tap hole <b>a8</b>, below the LED's short leg. Then tap hole 8 in the <b>blue − line</b>.", h(8, 14), h(8, 17))],
         [works("Lights the LED", "The LED is off. Check both wires."), SAFE],
         ["Join the + rail to a3.", "Join a8 to the − rail."], "The current goes through the resistor, then the LED."),
    task("Turn it round", "This LED stays off. It is the wrong way round.", "The + leg of the LED must be on the resistor's side. That is on the right.",
         BACK_P, BACK_W, FLIP_P, BACK_W,
         [tap("Tap the <b>LED</b>. Then tap <b>Turn</b> under the board, once.", "D1", "do:turn", done={"type": "works", "on": ["led"], "fail": ""})],
         [works("Lights the LED", "The LED is still off. Its + leg must be on the right."), SAFE],
         ["Tap the LED.", "Tap Turn."], "An LED only lights the right way round."),
    quiz("Which leg of an LED is +?", ["The long leg", "The short leg", "Either leg", "The leg with a stripe"], "Long is +, short is −.", remember=REMEMBER[1]),
]

# ---------- 3.3 Choose the Resistor ----------
DIM = [BAT, RES(4700), LEDP()]
MEASURE_W = RAILS + [IN, OUTW]
l3 = [
    learn("The voltage is shared",
          "<p>The battery gives 9 V. While it is lit, our red LED uses about 2 V. This is its <strong>LED voltage</strong>.</p><!--term--><p>The resistor gets the rest: 9 V − 2 V = 7 V.</p>",
          image=pic("s3-share", "A bar of 9 volts split into 2 volts for the LED and 7 volts for the resistor"),
          terms=[T["ledv"]], cheat=cheat(("9 V − 2 V", "7 V for the resistor"))),
    learn("Work out the current",
          "<p>Use Ohm's law on the resistor: current = voltage ÷ resistance.</p><ul><li>7 ÷ 470 = 0.015 A (to three decimal places).</li><li>That is about 15 mA.</li></ul><p>To choose a resistor, work the other way round. For 15 mA: 7 ÷ 0.015 = about 467 Ω. Shops do not sell 467 Ω, so use 470 Ω. This is a <strong>standard value</strong>.</p><!--term-->",
          image=pic("s3-calc", "Three steps: 9 minus 2 is 7 volts, 7 divided by 470 is 0.015 amps, which is about 15 milliamps"),
          terms=[T["std"]], cheat=cheat(("I = (9 − 2) ÷ R", "LED current"))),
    fill("Work out the current with a 1000 Ω resistor.", ["9 V − 2 V = [[7]] V", "7 V ÷ 1000 Ω = [[0.007]] A", "That is [[7]] mA."], ["9", "70"],
         "7 ÷ 1000 = 0.007 A, which is 7 mA."),
    task("Brighten the LED", "This LED is very dim. Its resistor is 4.7 kΩ. Choose a better one.", "You want about 15 mA.",
         DIM, MEASURE_W, [BAT, RES(), LEDP()], MEASURE_W,
         [tap("Tap the <b>resistor</b> to pick it.", "R1"),
          {"say": "Tap <b>470 Ω</b> under the board.", "tap": ["R1", "value:470"], "done": {"type": "amps", "of": "led", "min": 10, "max": 20, "fail": ""}},
          nxt("Now tap the <b>LED</b>. Read its mA under the board, and answer the question. Then tap <b>Next</b>.")],
         [{"type": "amps", "of": "led", "min": 10, "max": 20, "label": "Gives the LED between 10 and 20 mA", "fail": "Choose 470 Ω."},
          {"type": "asks", "label": "Has the right answer", "fail": ""}, SAFE],
         ["Tap the resistor and choose 470 Ω.", "The LED gets about 15 mA."], "470 Ω gives the LED about 15 mA.", numbers=True,
         ask=[{"say": "How many mA go through the LED now?", "unit": "mA", "answer": 14.8, "tol": 3, "fail": "that is not right. Tap the LED and read the mA."}]),
    task("Measure the current", "Check your sum with the meter. Put the meter in the place of one wire.",
         "On mA, the meter must be part of the loop.",
         LED_P, MEASURE_W, LED_P, RAILS + [IN],
         [tap("Tap <b>mA</b> under the board.", "do:mA"),
          tap("Tap the wire from <b>a8</b> to the <b>− line</b>. Then tap <b>Delete</b>.", "W4", "do:delete"),
          tap("Tap the <b>red probe</b>. Then tap hole <b>a8</b>.", "probe0", h(8, 14)),
          tap("Tap the <b>black probe</b>. Then tap hole 8 in the <b>blue − line</b>.", "probe1", h(8, 17)),
          nxt("Read the meter. Compare it with your sum: about 15 mA. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "mA", "min": 14, "max": 16, "label": "Measures the LED current", "fail": "It should show about 15 mA."}, SAFE],
         ["Set the meter to mA.", "Delete the wire from a8 to the − rail.", "Put the red probe in a8 and the black probe in the − rail."],
         "The meter agrees with the sum.", meter=True, modes=["V", "mA"], probes=[h(8, 14), h(8, 17)], mode="mA"),
    quiz("You change the resistor from 470 Ω to 1000 Ω. What happens to the LED?", ["It gets dimmer", "It gets brighter", "It burns out", "Nothing changes"],
         "More ohms means less current, so less light.", remember=REMEMBER[2]),
]

# ---------- 3.4 Find the Fault ----------
GLITCH = ('<div class="lb-glitch"><img src="../images/logic-course/glitch-loose.svg" width="84" height="84" '
          'alt="Glitch, a small purple gremlin with three eyes and a plug for a tail. He holds a spanner and grins."><p>')


def fault(title, html, parts, wires, fixed_parts, fixed_wires, steps, options, right, solution, on="led"):
    first = nxt("Find the fault. Start at the <b>+ line</b> and follow the loop with your eyes. Then tap <b>Next</b>.")
    return task(title, html, "Check the rails first. Then go through each part and wire in turn.", parts, wires, fixed_parts, fixed_wires,
                [first] + steps,
                [works("Works again", "It still does not work. Follow the loop again.", on=on),
                 {"type": "asks", "label": "Names the fault", "fail": ""}, SAFE],
                solution, "Fault found and fixed.",
                ask=[{"say": "What was wrong?", "options": options, "answer": right, "fail": "Look again at what you changed."}])


BAD_IN = W("W3", h(3, 17), h(3, 14), "red")
GAP_P, GAP_OUT = [BAT, RES(), LEDP(8)], W("W4", h(9, 14), h(9, 17), "black")
BUZ_BACK_W = RAILS + [W("W3", h(8, 16), h(8, 14), "red"), W("W4", h(5, 14), h(5, 17), "black")]
BUZ_FLIP = [BAT, P("Z1", "buzzer", 8, 12, 2)]
BAD_OUT = W("W4", h(7, 14), h(7, 17), "black")
l4 = [
    learn("Glitch has been busy",
          GLITCH + "I broke four circuits. One <strong>fault</strong> in each. Bet you can't find them!</p></div><!--term--><p>Do not guess. Check in the same order every time:</p><ol><li>The battery and the rails.</li><li>Each part and wire, from + to −.</li><li>Which way round each part is.</li></ol>",
          image=pic("s3-check", "A loop to check in order: battery, plus rail, resistor, LED, minus rail"),
          terms=[T["fault"]], cheat=cheat(("Fault finding", "Rails first, then follow the loop"))),
    fault("Circuit 1", "The LED should be on. It is dark.", LED_P, RAILS + [BAD_IN, OUTW], LED_P, RAILS + [IN, OUTW],
          [tap("The first wire starts in the blue line. Tap that <b>wire</b> by a3, then <b>Delete</b>.", "W3", "do:delete"),
           tap("Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>.", h(3, 16), h(3, 14))],
          ["A wire went to the wrong rail", "The LED was the wrong way round", "The resistor was too big"], 0,
          ["Delete the wire from the − rail to a3.", "Join the + rail to a3."]),
    fault("Circuit 2", "The LED should be on. It is dark.", GAP_P, RAILS + [IN, GAP_OUT], GAP_P, RAILS + [IN, GAP_OUT, W("W5", h(7, 14), h(8, 14))],
          [tap("The resistor ends in column 7. The LED starts in column 8. Tap hole <b>a7</b>, then <b>a8</b>.", h(7, 14), h(8, 14))],
          ["A wire went to the wrong rail", "There was a gap in the loop", "The battery was flat"], 1,
          ["Join a7 to a8."]),
    fault("Circuit 3", "The buzzer should sound. It is silent.", BUZ, BUZ_BACK_W, BUZ_FLIP, BUZ_BACK_W,
          [tap("The buzzer's + sign faces the − side. Tap the <b>buzzer</b>, then <b>Turn</b>, once.", "Z1", "do:turn", done={"type": "works", "on": ["buzzer"], "fail": ""})],
          ["There was a gap in the loop", "A wire went to the wrong rail", "The buzzer was the wrong way round"], 2,
          ["Tap the buzzer and tap Turn."], on="buzzer"),
    fault("Circuit 4", "The LED should be on. It is dark.", LED_P, RAILS + [IN, BAD_OUT], LED_P, RAILS + [IN, OUTW],
          [tap("The last wire is in column 7, so the current misses the LED. Tap that <b>wire</b>, then <b>Delete</b>.", "W4", "do:delete"),
           tap("Tap hole <b>a8</b>. Then tap hole 8 in the <b>blue − line</b>.", h(8, 14), h(8, 17))],
          ["The resistor was too small", "A wire was in the wrong column", "The LED was broken"], 1,
          ["Delete the wire from a7 to the − rail.", "Join a8 to the − rail."]),
    learn("All fixed",
          GLITCH + "All four? Hmph. You checked in order. I hate that.</p></div>", remember=REMEMBER[3]),
]

# ---------- 3.5 Quiz and Project: Morse Signaller ----------
MORSE = [BAT, P("K1", "button", 3, 7), RES(470, 5), LEDP(9)]
MORSE_W = RAILS + [W("W3", h(3, 16), h(3, 14), "red"), W("W4", h(10, 14), h(10, 17), "black")]
QUIZ = [
    ("Which holes are joined?", ["a7, b7 and c7", "a7, a8 and a9", "e7 and f7", "The whole of row a"], "Holes a to e in one column are joined."),
    ("What is a rail?", ["A long line of joined holes for + or −", "A wire with two pins", "The gap in the middle", "A kind of resistor"], "Rails carry + and − along the board."),
    ("Both legs of a resistor are in one group of five. What happens?", ["The current misses the resistor", "The resistor works twice as well", "The battery voltage doubles", "Nothing is different"], "The metal strip joins the two legs."),
    ("Which leg of an LED goes towards +?", ["The long leg", "The short leg", "Either one", "Neither"], "The long leg is +."),
    ("About how much voltage does our red LED use?", ["2 V", "9 V", "7 V", "0 V"], "It uses about 2 V. The resistor gets the other 7 V."),
    ("A 9 V battery, a red LED and a 470 Ω resistor. What is the current?", ["About 15 mA", "About 2 mA", "About 150 mA", "About 470 mA"], "7 ÷ 470 is about 0.015 A."),
    ("Your circuit does not work. What do you check first?", ["The battery and the rails", "The colour of the wires", "The biggest resistor", "Nothing: build it all again"], "No power means nothing else can work."),
    ("When does a push button close the loop?", ["Only while you press it", "After you let go", "All the time", "Only once"], "Let go, and there is a gap again."),
]
l5 = [
    learn("Quiz time", "<p>Here are 10 questions about this section. After them, you build a Morse signaller.</p>"),
    *[quiz(a, o, e, title=f"Question {n} of 10") for n, (a, o, e) in enumerate(QUIZ, 1)],
    fill("Fill in the blanks.", ["The [[long]] leg of an LED is +.", "An LED needs a [[resistor]] in its loop."], ["short", "buzzer"], "Long leg to +, with a resistor in the loop.", title="Question 9 of 10: fill in the blanks"),
    fill("Fill in the blanks.", ["9 V − 2 V = [[7]] V for the resistor.", "More ohms means [[less]] current."], ["11", "more"], "The resistor gets 7 V, and more ohms lets less current through.", title="Question 10 of 10: fill in the blanks"),
    learn("Project: Morse Signaller",
          "<p>Before the telephone, people sent messages along wires as clicks. They used <strong>Morse code</strong>. You can send it as flashes or beeps too.</p><!--term--><p>You will send it with a light and a <strong>push button</strong>.</p><!--term--><ul><li>A dot is a short flash.</li><li>A dash is a long flash, three times as long.</li></ul><p>With real parts: a push button has four legs. Push it in across the gap in the middle of the breadboard.</p>",
          image=pic("s3-morse", "SOS in Morse code: three short flashes for S, three long flashes for O, three short flashes for S"),
          terms=[T["morse"], T["push"]], cheat=cheat(("S", "···"), ("O", "−−−")), remember=REMEMBER[4]),
    task("Build and send SOS", "The button, resistor and LED are in place. Add two wires, then send <strong>SOS</strong>, the call for help.",
         "+ goes to the button's left side. The LED's short leg goes to −.",
         MORSE, RAILS, MORSE, MORSE_W,
         [tap("Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>, below the button.", h(3, 16), h(3, 14)),
          tap("Tap hole <b>a10</b>, below the LED's short leg. Then tap hole 10 in the <b>blue − line</b>.", h(10, 14), h(10, 17)),
          tap("Hold the <b>red button</b> on the board. The LED lights.", "K1"),
          nxt("Send <b>S</b>: tap the button three times, quickly. Then tap <b>Next</b>."),
          nxt("Send <b>O</b>: hold the button three times, for about 1 second each. Then tap <b>Next</b>."),
          nxt("Send <b>S</b> again: three quick taps. Then tap <b>Next</b>.")],
         [works("Lights the LED while you press", "The LED is off. Check both wires.", when={"button": True}),
          {"type": "works", "off": ["led"], "when": {"button": False}, "label": "Is off when you let go", "fail": "The current must go through the button."}, SAFE],
         ["Join the + rail to a3.", "Join a10 to the − rail.", "Press: short, short, short, long, long, long, short, short, short."],
         "You built a signaller and sent SOS."),
    learn("Section 3 complete", "<p>You can now build on a breadboard, light an LED safely, find faults and send Morse code. In Section 4 you join parts on one path or on two.</p>", remember=END),
]

LESSONS = [
    ("the-breadboard", "The Breadboard", "Learn which holes are joined, use the rails and power a buzzer.", l1),
    ("light-an-led", "Light an LED", "Meet the LED and light it safely with a resistor.", l2),
    ("choose-the-resistor", "Choose the Resistor", "Work out the LED current with Ohm's law and check it with the meter.", l3),
    ("find-the-fault", "Find the Fault", "Glitch has broken four circuits. Check them in order and fix them.", l4),
    ("morse-signaller", "Quiz and Project: Morse Signaller", "Check what you know, then build a push-button light and send SOS.", l5),
]
section = {"lessons": [dict(id=i, title=t, summary=s, steps=steps) for i, t, s, steps in LESSONS]}


# ---------- notes ----------
def concept(i, lesson, title, intro, terms, steps, images, example, mistakes, practice, remember):
    return dict(id=i, lesson=lesson, title=title, intro=f"<p>{intro}</p>",
                terms=[{"term": T[k]["word"], "say": T[k]["say"]} for k in terms], steps=steps, images=[pic(*x) for x in images],
                example={"title": example[0], "intro": f"<p>{example[1]}</p>", "explain": example[2]},
                mistakes=[dict(wrong=a, why=b, right=c) for a, b, c in mistakes],
                practice=[dict(level=l, title=t, task=f"<p>{q}</p>", solution=s, explain=f'<ul class="pc-points"><li>{e}</li></ul>')
                          for l, (t, q, s, e) in zip(("Easy", "Medium", "Challenge"), practice)],
                remember=remember)


def img(lesson, n):
    i = [s for s in LESSONS[lesson][3] if "image" in s][n]["image"]
    return (i["src"].split("/")[1][:-4], i["alt"])


notes = {
    "title": "Section 3 Notes: Breadboards and LEDs",
    "summary": "Notes for Section 3 of Electronics Basic: how a breadboard joins holes, LEDs and their resistors, finding faults and Morse code, with practice tasks.",
    "concepts": [
        concept("the-breadboard", "the-breadboard", "The breadboard", "Metal strips under the holes join your parts for you.", ["bb", "rail", "jump"],
                ["Join the battery to the rails: red to +, black to −.", "Put each part's legs in different columns.", "Use jumper wires to join the columns and rails.", "Connect the battery last."],
                [img(0, 0), img(0, 1)],
                ("power a buzzer", "The buzzer's legs are in columns 5 and 8.", ["Join the + rail to a5.", "Join a8 to the − rail.", "The current goes through the buzzer, and it sounds."]),
                [("Both legs of a part in column 5.", "The strip joins them, so the current misses the part.", "Put one leg in column 5 and one in column 9.")],
                [("Joined or not?", "Are holes b4 and e4 joined?", ["Yes. Both are in column 4, between a and e."], "Same column, same side of the gap."),
                 ("Across the gap", "Are holes e4 and f4 joined?", ["No. The gap is between them."], "The gap splits the column."),
                 ("Add a wire", "A leg is in b6. Another is in h12. Name one jumper wire that joins them.", ["For example a6 to j12."], "Use any free hole in each group.")],
                REMEMBER[0]),
        concept("light-an-led", "light-an-led", "Lighting an LED", "An LED gives light, but only the right way round and with a small current.", ["led"],
                ["Find the long leg. It is +.", "Put a resistor in the same loop.", "Point the long leg towards the + side of the battery.", "If it stays dark, turn it round."],
                [img(1, 0), img(1, 1)],
                ("one red LED", "A 470 Ω resistor and a red LED on a breadboard.", ["Join the + rail to the resistor.", "Put the LED's long leg in the resistor's other column.", "Join the short leg's column to the − rail."]),
                [("An LED straight across the 9 V battery.", "Far too much current goes through, and it burns out.", "Add a resistor, such as 470 Ω.")],
                [("Which leg?", "Which leg of the LED goes towards −?", ["The short leg."], "Long is +, short is −."),
                 ("Dark LED", "The loop is complete, but the LED is dark. What do you try?", ["Turn the LED round."], "An LED lets current through one way only."),
                 ("Resistor place", "Can the resistor go after the LED?", ["Yes. It only has to be in the same loop."], "The current is the same all round one loop.")],
                REMEMBER[1]),
        concept("choose-the-resistor", "choose-the-resistor", "Choosing the resistor", "Work out the resistor before you switch on.", ["ledv", "std"],
                ["Take the LED voltage away from the battery voltage.", "Choose the current you want, in amps.", "Divide the voltage by the current.", "Pick the nearest standard value that keeps the current safe."],
                [img(2, 0), img(2, 1)],
                ("a dimmer light", "You want about 7 mA from a 9 V battery and a red LED.", ["9 − 2 = 7 V.", "7 ÷ 0.007 = 1000 Ω.", "1000 Ω is a standard value."]),
                [("9 V ÷ 470 Ω = the LED current.", "The LED uses about 2 V first.", "(9 V − 2 V) ÷ 470 Ω = about 15 mA.")],
                [("Find the current", "A red LED has a 1000 Ω resistor and a 9 V battery. What is the current?", ["7 ÷ 1000 = 0.007 A, which is 7 mA."], "Use 7 V, not 9 V."),
                 ("Find the resistor", "You want 10 mA. What resistance do you need?", ["7 ÷ 0.01 = 700 Ω."], "Change mA to A first."),
                 ("New battery", "The battery is 6 V and you want 12 mA or less. Is 470 Ω enough?", ["6 − 2 = 4 V.", "4 ÷ 470 = about 0.0085 A, or 8.5 mA. Yes."], "Less voltage gives less current.")],
                REMEMBER[2]),
        concept("find-the-fault", "find-the-fault", "Finding faults", "Check in the same order every time, and change one thing at a time.", ["fault"],
                ["Check the battery is connected and the right way round.", "Check that the + and − rails get power.", "Follow the loop through each part and wire.", "Check which way round LEDs and buzzers are.", "Fix one thing and test again."],
                [img(3, 0)],
                ("a dark LED", "The LED in a new circuit does not light.", ["The battery is on the rails.", "The resistor ends in column 7, but the LED starts in column 8.", "Add a wire from a7 to a8."]),
                [("Changing three things at once.", "You do not know which change helped, or what broke.", "Change one thing, then test.")],
                [("First check", "Nothing on the board works. Where do you look first?", ["At the battery and the rails."], "They feed every part."),
                 ("Wrong rail", "Both ends of a loop go to the − rail. What happens?", ["Nothing. There is no push from +."], "A loop must go from + to −."),
                 ("Hidden skip", "One leg of an LED is in column 7, and so is the wire to −. The resistor also ends in column 7. Why is the LED dark?", ["The current goes straight from column 7 to −, so it misses the LED."], "Move the wire to the column of the other LED leg.")],
                REMEMBER[3]),
        concept("morse-signaller", "morse-signaller", "Push buttons and Morse code", "A push button and a light can send a message.", ["push", "morse"],
                ["Build one loop: battery, button, resistor, LED.", "Press for a short time to send a dot.", "Press three times as long to send a dash.", "Leave a longer gap between letters."],
                [img(4, 0)],
                ("send SOS", "SOS is the best-known call for help.", ["S is three dots.", "O is three dashes.", "Send S, then O, then S."]),
                [("Dots and dashes that are nearly the same length.", "The reader cannot tell them apart.", "Make each dash three times as long as a dot.")],
                [("A letter", "How do you send S?", ["Three short presses."], "S is three dots."),
                 ("Timing", "A dot lasts half a second. How long is a dash?", ["1.5 seconds."], "A dash is three dots long."),
                 ("No light", "The LED stays on even when you let go. What is wrong?", ["The current does not go through the button."], "The button must be part of the loop.")],
                REMEMBER[4] + END),
    ],
}
for name, data in (("section-3.json", section), ("notes-3.json", notes)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
