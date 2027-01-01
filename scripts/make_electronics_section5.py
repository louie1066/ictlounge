#!/usr/bin/env python3
"""Lessons and notes for Electronics Basic, Section 5: writes content/electronics-course/section-5.json and notes-5.json.
Edit and re-run; never hand-edit the JSON.   python3 scripts/make_electronics_section5.py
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
    "diode": term("Diode", "A part that lets current through one way only.", "1N4001"),
    "cap": term("Capacitor", "A part that stores a little electricity and gives it back quickly.", "It keeps an LED lit for a moment"),
    "charge": term("Charge", "To fill a capacitor with electricity.", "Hold the button to charge it"),
    "discharge": term("Discharge", "To let the stored electricity out.", "The LED fades out"),
    "uf": term("Microfarad (µF)", "The unit that shows how much a capacitor can store.", "1000 µF stores more than 100 µF"),
    "npn": term("Transistor", "A part that uses a small current to control a bigger one.", "2N3904"),
    "base": term("Base", "The leg that takes the small control current.", "The middle leg of a 2N3904"),
    "coll": term("Collector", "The leg where the bigger current goes in.", "Joined to the LED"),
    "emit": term("Emitter", "The leg where both currents come out.", "Joined to −"),
    "pad": term("Touch pad", "Two metal strips with a gap that your finger closes.", "Two strips of foil"),
}
REMEMBER = [
    ["A diode lets current through one way only.", "The end with the stripe faces −.", "A diode uses about 0.7 V: 9 V − 0.7 V = 8.3 V.",
     "A diode can protect a circuit if the battery is the wrong way round."],
    ["A capacitor charges when it is joined to the battery.", "It discharges through the LED, so the light fades out.",
     "Our capacitors have a + leg and a − leg. The stripe marks −.", "Never put one in the wrong way round. It can get hot and burst."],
    ["More microfarads means the light lasts longer.", "With 470 Ω, the LED goes out after about 0.2 s (100 µF), 0.8 s (470 µF) or 1.7 s (1000 µF).",
     "More ohms also makes it last longer, but the LED is dimmer.", "Use a capacitor marked 16 V or more with a 9 V battery."],
    ["A small current into the base lets a bigger current flow from collector to emitter.", "No base current means the LED is off.",
     "Put a resistor before the base to protect the transistor.", "Check the leg order for your transistor. A BC547 is the other way round from a 2N3904."],
    ["Your finger lets only a tiny current through, too small to light an LED.", "The transistor uses that tiny current to switch on the LED.",
     "A firmer touch makes the LED brighter.", "Use only a battery of 9 V or less. Never touch mains electricity."],
]
END = ["Diode: one way only.", "Capacitor: stores electricity, then gives it back.", "Transistor: a small current controls a bigger one."]

# ---------- 5.1 Diodes ----------
DIO = [BAT, P("P1", "diode", 3, 13), P("R1", "resistor", 6, 12, value=470), P("D1", "led", 10, 13, value="red")]
DIO_BACK = [BAT, P("P1", "diode", 6, 13, 2)] + DIO[2:]
DIO_W = RAILS + [plus("W3", 3), minus("W4", 11)]
l1 = [
    learn("A one-way part",
          "<p>A <strong>diode</strong> is like a one-way street for current.</p><!--term--><p>It is a small black tube with a stripe at one end. Current goes in at the plain end and comes out at the end with the stripe. So the stripe faces −.</p>",
          image=pic("s5-diode", "A diode is a small black part. Its plain end faces plus and its stripe end faces minus. Its symbol is a triangle that points at a line"),
          terms=[T["diode"]], cheat=cheat(("Diode", "One way only"), ("Stripe", "Faces −"))),
    quiz("Which way should the stripe on a diode face?", ["Towards −", "Towards +", "It does not matter", "Up"], "Current comes out at the stripe, on its way to −."),
    task("Light an LED through a diode", "A diode, a resistor and an LED are in series. Add two wires to finish the loop.",
         "One wire comes from the + line. The other goes to the − line.", DIO, RAILS, DIO_W,
         [join(h(3, 16), h(3, 14), "Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>.", word=["diode", "A part that lets current through one way only."]),
          join(h(11, 14), h(11, 17), "Tap hole <b>a11</b>. Then tap hole 11 in the <b>blue − line</b>.")],
         [works("Lights the LED", "Check both wires.", ["led"]), {"type": "series", "of": ["diode", "led"], "label": "Sends the current through the diode", "fail": "The diode must be in the loop."}, SAFE],
         ["Join the + rail to a3.", "Join a11 to the − rail."], "The stripe faces −, so the current gets through."),
    task("Turn the diode round", "The LED is lit. Turn the diode round and see what changes.", "Tap the diode, then tap Turn.", DIO, DIO_W, DIO_W,
         [tap("Tap the <b>diode</b>, the black part. Then tap <b>Turn</b> under the board.", "P1", "do:turn"),
          nxt("Look at the LED. It is off. The stripe now faces +, so no current flows. Then tap <b>Next</b>.")],
         [works("Turns the LED off", "Turn the diode round.", [], off=["led"]), {"type": "volts", "of": "diode", "min": 5, "label": "Uses the diode to block the current", "fail": "Turn the diode, and leave the wires alone."}, SAFE],
         ["Tap the diode.", "Tap Turn."], "Turned round, the diode blocks the current.", answer_parts=DIO_BACK),
    learn("A small cost",
          "<p>A diode uses about 0.7 V while current flows. The rest of the circuit gets what is left: 9 V − 0.7 V = 8.3 V.</p><p>In the picture, the same diode is in two loops. Only one of them lets current through.</p>",
          image=pic("s5-one-way", "Two loops, each with a battery, a diode, a resistor and an LED. With the stripe facing minus, current flows and the LED is lit. With the diode turned round, no current flows and the LED is off"),
          cheat=cheat(("9 V − 0.7 V", "8.3 V after the diode"))),
    task("Measure the diode", "How many volts does the diode use? Measure across it.", "Put one probe at each end of the diode. Red goes on the + side.", DIO, DIO_W, DIO_W,
         [tap("Tap the <b>red probe</b>. Then tap hole <b>d3</b>, above the left end of the diode.", "probe0", h(3, 11)),
          tap("Tap the <b>black probe</b>. Then tap hole <b>d6</b>, above its right end.", "probe1", h(6, 11)),
          nxt("Read the meter: about 0.7 V. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "V", "of": "diode", "min": 0.6, "max": 0.8, "label": "Measures the volts across the diode", "fail": "It should show about 0.7 V."}, SAFE],
         ["Put the red probe in d3.", "Put the black probe in d6."], "The diode uses about 0.7 V.", meter=True, modes=["V"], probes=[h(3, 11), h(6, 11)], mode="V"),
    learn("A guard for your circuit",
          "<p>It is easy to join a battery the wrong way round. Some parts break when that happens.</p><p>Put a diode first, just after the battery's + side. If the battery is the wrong way round, the diode blocks the current. Nothing works, but nothing breaks.</p><p>You will use this trick in your final project.</p>",
          remember=REMEMBER[0]),
    quiz("A circuit has a diode as its guard. The battery is the wrong way round. What happens?", ["No current flows", "The diode melts", "The circuit works as normal", "The battery charges up"], "The diode blocks current that tries to go the wrong way."),
]

# ---------- 5.2 and 5.3 Capacitors: + line > button > capacitor, and from there > resistor > LED > - line ----------
def fade(uf, ohms=470, back=False):       # the + leg of the capacitor belongs in column 6, its - leg in column 5
    return [BAT, P("K1", "button", 6, 7), P("C1", "capacitor", 5, 13, value=uf) if back else P("C1", "capacitor", 6, 13, 2, value=uf),
            P("R1", "resistor", 6, 11, value=ohms), P("D1", "led", 10, 13, value="red")]


FADE_0 = RAILS + [plus("W3", 8), minus("W4", 11)]
FADE_W = FADE_0 + [minus("W5", 5)]


def lasts(sec, label, fail):
    return {"type": "stays_on", "of": "led", "hold": "button", "seconds": 2, "bright": 0, "fade": sec, "out": 20, "label": label, "fail": fail}


def hold(say):
    return tap(say, "K1", once=True)


l2 = [
    learn("A tiny store",
          "<p>A <strong>capacitor</strong> stores a little electricity. It fills in a moment and empties in a moment.</p><!--term--><p>A battery also stores energy, but it lasts for hours. A capacitor works for a much shorter time.</p>",
          image=pic("s5-capacitor", "A capacitor has a long plus leg and a short minus leg. A pale stripe marks the minus side. Its symbol is two lines with a gap, and a plus sign"),
          terms=[T["cap"]], cheat=cheat(("Capacitor", "A tiny store"), ("Its stripe", "Marks the − leg"))),
    learn("Fill it, then empty it",
          "<p>Hold the button, and the battery fills the capacitor. We say that it <strong>charges</strong>.</p><!--term--><p>Let go, and the battery is cut off. Now the capacitor pushes current through the LED until it is almost empty. We say that it <strong>discharges</strong>.</p><!--term-->",
          image=pic("s5-charge", "Hold the button and the capacitor charges from the battery while the LED is lit. Let go and the capacitor discharges through the LED, which fades out"),
          terms=[T["charge"], T["discharge"]], cheat=cheat(("Charge", "Fill it"), ("Discharge", "Empty it"))),
    quiz("You let go of the button. What lights the LED for a moment longer?", ["The capacitor", "The battery", "The resistor", "The button"], "The battery is cut off, but the capacitor still has some electricity stored."),
    task("Make an LED fade out", "The button lights the LED. The capacitor is on the board, but one leg is not joined yet. Join it, and see what changes.",
         "The − leg of the capacitor is in column 5. It needs a wire to the − line.", fade(1000), FADE_0, FADE_W,
         [hold("Hold the <b>red push button</b> on the board. The LED lights."),
          nxt("Let go. The LED goes out at once. Then tap <b>Next</b>."),
          join(h(5, 14), h(5, 17), "Join the capacitor. Tap hole <b>a5</b>. Then tap hole 5 in the <b>blue − line</b>.", word=["capacitor", "A part that stores a little electricity."]),
          hold("Hold the <b>red push button</b> again, for 2 seconds."),
          nxt("Let go and watch. The LED fades out slowly. Then tap <b>Next</b>.")],
         [lasts(1.2, "Fades out after you let go", "Check the wire from a5 to the − line."), SAFE],
         ["Join a5 to the − rail.", "Hold the button, then let go."], "The capacitor keeps the LED lit for a moment."),
    learn("The right way round",
          "<p>The capacitors in this course have a + leg and a − leg. The long leg is +. The stripe is on the − side.</p><p><strong>Be careful:</strong> if a real one is the wrong way round, it can get hot and burst. Always check the stripe before you join the battery.</p>"),
    task("Fix the capacitor", "Someone put this capacitor in the wrong way round. On our bench it is safe to look. With real parts, take the battery out first.",
         "Turn the capacitor, so that its stripe is on the − side.", fade(1000, back=True), FADE_W, FADE_W,
         [hold("Hold the <b>red push button</b>, then let go. Read the warning over the board."),
          tap("Tap the <b>capacitor</b>, the blue part with a stripe. Then tap <b>Turn</b> under the board.", "C1", "do:turn"),
          hold("Hold the <b>red push button</b> again, for 2 seconds."),
          nxt("Let go. There is no warning now, and the LED fades out. Then tap <b>Next</b>.")],
         [SAFE, lasts(1.2, "Fades out after you let go", "The + leg must be on the button's side.")],
         ["Tap the capacitor.", "Tap Turn."], "The stripe is on the − side, so the capacitor is safe.", answer_parts=fade(1000)),
    fill("Tap the words to finish the sentences.", ["Hold the button, and the capacitor [[charges]].", "Let go, and it [[discharges]].", "The stripe marks the [[−]] leg."], ["+", "melts"],
         "Fill it, empty it, and mind the stripe.", remember=REMEMBER[1]),
]

l3 = [
    learn("Microfarads",
          "<p>Some capacitors store more than others. The number on the side tells you how much, in <strong>microfarads</strong>. We write this as µF.</p><!--term--><p>Think of cups: a bigger cup holds more, so it takes longer to empty.</p>",
          terms=[T["uf"]], cheat=cheat(("µF", "How much it can store"))),
    quiz("Which capacitor can store the most, if they all start at 9 V?", ["1000 µF", "470 µF", "100 µF", "They store the same"], "More microfarads means more stored electricity."),
    task("Try three capacitors", "Which one keeps the LED lit the longest? Start with 100 µF, then try 470 µF and 1000 µF.",
         "Tap the capacitor. Then choose a value under the board.", fade(100), FADE_W, FADE_W,
         [hold("This one is 100 µF. Hold the <b>red push button</b> for 2 seconds."),
          nxt("Let go. The LED goes out almost at once. Then tap <b>Next</b>."),
          tap("Tap the <b>capacitor</b>, the blue part with a stripe.", "C1"),
          {"say": "Tap <b>470 µF</b> under the board.", "tap": ["C1", "value:470"], "done": {"type": "part", "kind": "capacitor:470", "fail": ""}, "once": True},
          hold("Hold the <b>red push button</b> for 2 seconds."),
          nxt("Let go. The light lasts a little longer. Then tap <b>Next</b>."),
          tap("Tap the <b>capacitor</b> again.", "C1"),
          {"say": "Tap <b>1000 µF</b> under the board.", "tap": ["C1", "value:1000"], "done": {"type": "part", "kind": "capacitor:1000", "fail": ""}, "once": True},
          hold("Hold the <b>red push button</b> for 2 seconds."),
          nxt("Let go and watch. Answer the question under the board. Then tap <b>Next</b>.")],
         [{"type": "part", "kind": "capacitor:1000", "label": "Uses the 1000 µF capacitor", "fail": "Choose 1000 µF."}, lasts(1.5, "Takes 1.5 seconds or more to go out", "Choose a capacitor with more µF."), ASKS, SAFE],
         ["Tap the capacitor.", "Choose 1000 µF.", "It lasts the longest."], "1000 µF lasts about ten times as long as 100 µF would.", answer_parts=fade(1000), values={"capacitor": [100, 470, 1000]},
         ask=[{"say": "Which capacitor kept the LED lit the longest?", "options": ["100 µF", "470 µF", "1000 µF"], "answer": 2, "fail": "Try each one again."}]),
    learn("Compare the times",
          "<p>These are the times on our bench with a 470 Ω resistor. Real parts can be quite different, so your own times may not match.</p>",
          image=pic("s5-times", "How long the LED takes to go out with a 470 ohm resistor: 100 microfarads about 0.2 seconds, 470 microfarads about 0.8 seconds, 1000 microfarads about 1.7 seconds"),
          cheat=cheat(("More µF", "Lasts longer"))),
    task("Use more ohms", "There is another way to make the light last longer. Change the resistor to 1 kΩ.", "Tap the resistor. Then choose 1 kΩ under the board.",
         fade(1000), FADE_W, FADE_W,
         [hold("Hold the <b>red push button</b> for 2 seconds. See how bright the LED is."),
          nxt("Let go and see how long it takes to fade. Then tap <b>Next</b>."),
          tap("Tap the <b>resistor</b>, the part with coloured bands.", "R1"),
          {"say": "Tap <b>1 kΩ</b> under the board.", "tap": ["R1", "value:1000"], "done": {"type": "part", "kind": "resistor:1000", "fail": ""}, "once": True},
          hold("Hold the <b>red push button</b> again. The LED is dimmer."),
          nxt("Let go. The light lasts longer. Then tap <b>Next</b>.")],
         [{"type": "part", "kind": "resistor:1000", "label": "Uses a 1 kΩ resistor", "fail": "Choose 1 kΩ."}, lasts(2.3, "Takes 2.3 seconds or more to go out", "Use 1 kΩ and 1000 µF."), SAFE],
         ["Tap the resistor.", "Choose 1 kΩ."], "Less current flows, so the capacitor empties more slowly.", answer_parts=fade(1000, 1000), values={"resistor": [470, 1000], "capacitor": [100, 470, 1000]}),
    quiz("You change 470 Ω to 1 kΩ. What happens to the light?", ["It is dimmer and lasts longer", "It is brighter and lasts longer", "It is dimmer and goes out sooner", "Nothing changes"], "More ohms means less current, so the capacitor empties more slowly."),
    learn("Volts on the side",
          "<p>A capacitor also has a number of volts on its side. That is the most it can take. For a 9 V battery, use one marked <strong>16 V or more</strong>.</p>", remember=REMEMBER[2]),
]

# ---------- 5.4 Transistors: 10 k (row d) into the base, LED and 470 on the collector ----------
NPN = [P("R2", "resistor", 5, 11, value=10000), P("T1", "npn", 8, 13), P("D1", "led", 11, 13, 2, value="red"), P("R1", "resistor", 11, 10, value=470)]
BTN = [BAT, P("K1", "button", 3, 7)] + NPN
BTN_W = RAILS + [plus("W3", 3), plus("W4", 15), minus("W5", 8)]
ALW = [BAT] + NPN
ALW_W = RAILS + [plus("W3", 5), plus("W4", 15), minus("W5", 8)]
l4 = [
    learn("A small current in charge",
          "<p>A <strong>transistor</strong> has three legs. A small current into one leg controls a much bigger current through the other two.</p><!--term--><p>It is like a tap. It takes a small turn of your hand to let a lot of water flow.</p>",
          image=pic("s5-two-currents", "A small current goes into the base of a transistor. It lets a much bigger current flow from the collector to the emitter"),
          terms=[T["npn"]], cheat=cheat(("Transistor", "Small controls big"))),
    learn("The three legs",
          "<p>Hold a 2N3904 with its flat side facing you and its legs down. From left to right, the legs are emitter, base and collector.</p><!--term--><!--term--><!--term--><p><strong>Be careful:</strong> other transistors can have a different order. On a BC547, the collector is on the left and the emitter is on the right.</p>",
          image=pic("s5-transistor", "A 2N3904 transistor with its flat side facing you. From left to right the legs are emitter, base and collector"),
          terms=[T["base"], T["coll"], T["emit"]], cheat=cheat(("E B C", "2N3904, flat side facing you"))),
    quiz("Which leg takes the small control current?", ["The base", "The collector", "The emitter", "Any leg"], "The base is the control leg."),
    task("Switch an LED with a transistor", "The button feeds only the base. The LED has its own path through the transistor. Add three wires.",
         "The + line feeds the button and the LED's resistor. The emitter goes to the − line.", BTN, RAILS, BTN_W,
         [join(h(3, 16), h(3, 14), "Feed the button. Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>."),
          join(h(15, 16), h(15, 14), "Feed the LED's resistor. Tap hole 15 in the <b>red + line</b>. Then tap hole <b>a15</b>."),
          join(h(8, 14), h(8, 17), "Join the emitter, the left leg. Tap hole <b>a8</b>. Then tap hole 8 in the <b>blue − line</b>.", word=["emitter", "The leg where both currents come out."]),
          hold("Hold the <b>red push button</b>. The LED lights."),
          nxt("Let go. No current goes into the base, so the LED is off. Then tap <b>Next</b>.")],
         [works("Lights the LED when you press", "Check all three wires.", ["led"], when={"button": True}), works("Is off when you let go", "The button must feed the base.", [], off=["led"], when={"button": False}), SAFE],
         ["Join the + rail to a3.", "Join the + rail to a15.", "Join a8 to the − rail."], "A small current into the base switches on the LED."),
    task("Measure the base current", "This time the base is fed all the time, so the LED stays on. How small is the base current?", "On mA, the meter takes the place of a wire.",
         ALW, ALW_W, RAILS + ALW_W[3:],
         [tap("Tap <b>mA</b> under the board.", "do:mA"),
          tap("Tap the wire from the <b>+ line</b> to <b>a5</b>. Then tap <b>Delete</b>.", "W3", "do:delete"),
          tap("Tap the <b>red probe</b>. Then tap hole 5 in the <b>red + line</b>.", "probe0", h(5, 16)),
          tap("Tap the <b>black probe</b>. Then tap hole <b>a5</b>.", "probe1", h(5, 14)),
          nxt("Read the meter. Answer the question under the board. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "mA", "min": 0.75, "max": 0.9, "label": "Measures the base current", "fail": "It should show about 0.82 mA."}, ASKS, SAFE],
         ["Set the meter to mA.", "Delete the wire from the + rail to a5.", "Put the red probe in the + rail and the black probe in a5.", "It shows 0.82 mA."], "Less than 1 mA controls the LED.",
         meter=True, modes=["V", "mA"], probes=[h(5, 16), h(5, 14)], mode="mA",
         ask=[{"say": "How many milliamps go into the base?", "unit": "mA", "answer": 0.82, "tol": 3, "fail": "that is not right. Read the meter again."}]),
    task("Measure the LED current", "Now measure the current that goes through the LED.", "Put the meter in place of the wire to the LED's resistor.",
         ALW, ALW_W, RAILS + [ALW_W[2], ALW_W[4]],
         [tap("Tap <b>mA</b> under the board.", "do:mA"),
          tap("Tap the wire from the <b>+ line</b> to <b>a15</b>. Then tap <b>Delete</b>.", "W4", "do:delete"),
          tap("Tap the <b>red probe</b>. Then tap hole 15 in the <b>red + line</b>.", "probe0", h(15, 16)),
          tap("Tap the <b>black probe</b>. Then tap hole <b>a15</b>.", "probe1", h(15, 14)),
          nxt("Read the meter: about 14.7 mA. That is about 18 times the base current. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "mA", "min": 14, "max": 15.5, "label": "Measures the LED current", "fail": "It should show about 14.7 mA."}, SAFE],
         ["Set the meter to mA.", "Delete the wire from the + rail to a15.", "Put the red probe in the + rail and the black probe in a15."], "0.82 mA controls about 14.7 mA.",
         meter=True, modes=["V", "mA"], probes=[h(15, 16), h(15, 14)], mode="mA"),
    quiz("Why is there a 10 kΩ resistor before the base?", ["To keep the base current small", "To make the LED brighter", "To store electricity", "To make the button louder"], "Too much current into the base can break the transistor.", remember=REMEMBER[3]),
]

# ---------- 5.5 Quiz and Project: Touch Light ----------
ONLY = [BAT, P("F1", "touch", 3, 12), P("R1", "resistor", 6, 11, value=470), P("D1", "led", 10, 13, value="red")]
ONLY_0 = RAILS + [minus("W4", 11)]
# on a phone, the pad and the LED must both fit on the screen: about 12 columns
LIGHT = [BAT, P("F1", "touch", 1, 12), P("R2", "resistor", 5, 11, value=10000), P("T1", "npn", 8, 13), P("D1", "led", 12, 13, 2, value="green"), P("R1", "resistor", 12, 10, value=470)]
LIGHT_W = RAILS + [plus("W3", 1), W("W4", h(4, 14), h(5, 14)), minus("W5", 8), W("W6", h(10, 14), h(11, 14)), plus("W7", 16)]
QUIZ = [
    ("What does a diode do?", ["It lets current through one way only", "It stores electricity", "It makes a sound", "It measures volts"], "One way only."),
    ("Which way does the stripe on a diode face?", ["Towards −", "Towards +", "Either way", "Away from the board"], "Current comes out at the stripe, on its way to −."),
    ("About how many volts does a 1N4001 diode use?", ["0.7 V", "9 V", "4.5 V", "0 V"], "So 9 V − 0.7 V = 8.3 V is left."),
    ("What does a capacitor do?", ["It stores a little electricity", "It lets current through one way only", "It turns the battery round", "It makes an LED change colour"], "It charges, then it discharges."),
    ("A capacitor with a + leg is in the wrong way round. What can happen?", ["It can get hot and burst", "It stores twice as much", "Nothing at all", "It turns into a battery"], "Always check the stripe."),
    ("Which one keeps an LED lit the longest?", ["1000 µF", "470 µF", "100 µF", "10 µF"], "More microfarads means more stored electricity."),
    ("Which leg of a transistor takes the small control current?", ["The base", "The collector", "The emitter", "The long leg"], "The base controls the bigger current."),
    ("There is no current into the base. What does the LED on the collector do?", ["It stays off", "It lights", "It flashes", "It burns out"], "No base current means no bigger current."),
]
l5 = [
    learn("Quiz time", "<p>Here are 10 questions about this section. After them, you build a light that you switch on with a finger.</p>"),
    *[quiz(a, o, e, title=f"Question {n} of 10") for n, (a, o, e) in enumerate(QUIZ, 1)],
    fill("Fill in the blanks.", ["9 V − [[0.7]] V = 8.3 V after a diode.", "We measure capacitors in [[µF]]."], ["2", "mA"],
         "A diode uses about 0.7 V, and µF stands for microfarads.", title="Question 9 of 10: fill in the blanks"),
    fill("Fill in the blanks.", ["A small current goes into the [[base]].", "Both currents come out of the [[emitter]]."], ["collector", "stripe"],
         "The bigger current goes in at the collector.", title="Question 10 of 10: fill in the blanks"),
    learn("Your finger as a switch",
          "<p>A <strong>touch pad</strong> is two metal strips with a gap. When your finger covers the gap, a tiny current goes through your skin.</p><!--term--><p>With a 9 V battery, this current is so small that you do not feel it. But never do this with mains electricity. It can kill.</p>",
          terms=[T["pad"]], cheat=cheat(("Touch pad", "A gap for your finger"))),
    task("Is a finger enough?", "First, try it with no transistor. The touch pad, the resistor and the LED are in one loop.", "Join the + line to the touch pad. Then hold the pad.",
         ONLY, ONLY_0, ONLY_0 + [plus("W3", 3)],
         [join(h(3, 16), h(3, 14), "Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>."),
          tap("Hold your finger on the <b>touch pad</b>.", "F1", once=True),
          nxt("Look at the LED. Answer the question under the board. Then tap <b>Next</b>.")],
         [{"type": "amps", "of": "led", "min": 0.05, "max": 0.1, "when": {"touch": True}, "label": "Joins the touch pad to the + line", "fail": "Check the wire to a3."}, ASKS, SAFE],
         ["Join the + rail to a3.", "Hold the touch pad. The LED does not light."], "Less than 0.1 mA gets through. That is too little to light the LED.",
         ask=[{"say": "Does the LED light when you touch the pad?", "options": ["Yes", "No"], "answer": 1, "fail": "Hold the pad and look again."}]),
    learn("Project: Touch Light",
          "<p>The tiny current from your finger can do one job: it can feed the base of a transistor. Then the transistor switches on the LED.</p><p>In the circuit diagram, follow the two paths from +. One goes through your finger to the base. The other goes through the LED to the collector.</p>",
          image=pic("s5-touch-light", "Touch light circuit: plus goes through a touch pad and a 10 kilohm resistor to the base. Plus also goes through a 470 ohm resistor and an LED to the collector. The emitter goes to minus"),
          cheat=cheat(("Touch Light", "Finger, base, LED"))),
    task("Build the Touch Light", "All the parts are on the board. Add five wires, then switch the light on with your finger.",
         "Finger path: + line, pad, 10 kΩ, base. LED path: + line, 470 Ω, LED, collector. The emitter goes to the − line.", LIGHT, RAILS, LIGHT_W,
         [join(h(1, 16), h(1, 14), "Feed the touch pad. Tap hole 1 in the <b>red + line</b>. Then tap hole <b>a1</b>.", word=["touch pad", "Two metal strips with a gap that your finger closes."]),
          join(h(4, 14), h(5, 14), "Join the pad to the 10 kΩ resistor. Tap hole <b>a4</b>, then <b>a5</b>."),
          join(h(8, 14), h(8, 17), "Join the emitter, the left leg. Tap hole <b>a8</b>. Then tap hole 8 in the <b>blue − line</b>."),
          join(h(10, 14), h(11, 14), "Join the collector, the right leg, to the LED. Tap hole <b>a10</b>, then <b>a11</b>."),
          join(h(16, 16), h(16, 14), "Feed the LED's resistor. Tap hole 16 in the <b>red + line</b>. Then tap hole <b>a16</b>."),
          tap("Hold your finger on the <b>touch pad</b>. The LED lights.", "F1", once=True),
          tap("Move the <b>finger slider</b> under the board. A firmer touch makes the LED brighter.", "do:touch", once=True)],
         [works("Lights the LED when you touch the pad", "Check all five wires.", ["led"], when={"touch": True}), works("Is off when you let go", "The current must go through the touch pad.", [], off=["led"], when={"touch": False}),
          {"type": "amps", "of": "led", "min": 5, "max": 20, "when": {"touch": True}, "label": "Keeps the LED current under 20 mA", "fail": "It should be between 5 and 20 mA."}, SAFE],
         ["Join the + rail to a1.", "Join a4 to a5.", "Join a8 to the − rail.", "Join a10 to a11.", "Join the + rail to a16."], "A tiny current through your finger switches on the light.", size={"cols": 17}),
    quiz("A firm touch sends about 0.075 mA into the base. About 14.5 mA goes through the LED. What does this show?", ["A tiny current can control a much bigger one", "Your finger is a battery", "The LED needs no resistor", "The base makes electricity"],
         "The bigger current comes from the battery. The transistor only controls it.", remember=REMEMBER[4]),
    learn("Section 5 complete", "<p>You can now use a diode, a capacitor and a transistor, and you have built a light that works by touch. In Section 6 you put all three together in one project: the Goodnight Light.</p>", remember=END),
]

LESSONS = [
    ("diodes", "Diodes", "Let current through one way only, and protect a circuit.", l1),
    ("capacitors", "Capacitors", "Store a little electricity and make an LED fade out.", l2),
    ("make-it-last-longer", "Make It Last Longer", "Try three capacitors and two resistors, and compare the times.", l3),
    ("transistors", "Transistors", "Use a small current to control a bigger one.", l4),
    ("touch-light", "Quiz and Project: Touch Light", "Check what you know, then build a light that you switch on with a finger.", l5),
]
section = {"lessons": [dict(id=i, title=t, summary=s, steps=steps) for i, t, s, steps in LESSONS]}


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
    "title": "Section 5 Notes: Parts That Do More",
    "summary": "Notes for Section 5 of Electronics Basic: diodes, capacitors, transistors and a touch light, with diagrams, worked examples and practice tasks.",
    "concepts": [
        concept("diodes", "Diodes", "A diode is a one-way part for current.", ["diode"],
                ["Find the stripe on the diode.", "Put the plain end on the + side.", "Put the stripe end on the − side.", "Take 0.7 V away from the battery voltage."],
                img(0), ("an LED behind a diode", "A diode, a 470 Ω resistor and a red LED are in series on 9 V.", ["The diode uses 0.7 V and the LED uses 2 V.", "9 − 0.7 − 2 = 6.3 V for the resistor.", "6.3 ÷ 470 = about 0.013 A, or 13 mA."]),
                [("The stripe faces +.", "The diode then blocks the current.", "Turn it, so that the stripe faces −.")],
                [("After the diode", "A diode is in series with a 6 V battery. How many volts are left?", ["6 − 0.7 = 5.3 V."], "A diode uses about 0.7 V."),
                 ("Nothing works", "An LED circuit with a diode is dark. Every wire is right. What do you check?", ["Check which way round the diode and the LED are."], "Both let current through one way only."),
                 ("A guard", "Where do you put a diode to protect a whole circuit?", ["In series, just after the + side of the battery."], "All the current must go through it.")],
                REMEMBER[0]),
        concept("capacitors", "Capacitors", "A capacitor fills with electricity, then gives it back.", ["cap", "charge", "discharge"],
                ["Find the stripe. It marks the − leg.", "Join the + leg to the + side of the circuit.", "Hold the button to charge it.", "Let go, and it discharges through the LED."],
                img(1), ("why the LED fades", "A capacitor lights an LED after the button is let go.", ["The capacitor starts at almost 9 V.", "As it empties, its voltage drops.", "So the current gets smaller, and the LED gets dimmer.", "Near 2 V, the LED goes out."]),
                [("The stripe is on the + side.", "The capacitor can get hot and burst.", "Take the battery out. Then turn the capacitor round.")],
                [("Name it", "What is the word for filling a capacitor?", ["Charging."], "Emptying it is discharging."),
                 ("Which leg?", "A capacitor has one long leg and one short leg. Which is +?", ["The long leg."], "The stripe is beside the short leg."),
                 ("No fade", "The LED goes out at once when you let go. What may be wrong?", ["The capacitor may not be joined. Check both of its legs."], "Without it, nothing stores electricity.")],
                REMEMBER[1]),
        concept("make-it-last-longer", "Make it last longer", "More microfarads or more ohms both make the light last longer.", ["uf"],
                ["Read the µF number on the capacitor.", "Check that it is marked 16 V or more.", "Choose more µF for a longer light.", "Or choose more ohms, for a longer but dimmer light."],
                img(2), ("compare two capacitors", "With 470 Ω, 100 µF lasts about 0.2 s. How long does 1000 µF last?", ["1000 µF is 10 times 100 µF.", "So it lasts about 10 times as long.", "10 × 0.2 = about 2 s. The bench shows about 1.7 s, because 0.2 s is a rounded number."]),
                [("More ohms makes the light brighter and longer.", "More ohms means less current.", "The light is longer, but dimmer.")],
                [("Put in order", "Put these in order, shortest light first: 1000 µF, 100 µF, 470 µF.", ["100 µF, 470 µF, 1000 µF."], "More µF lasts longer."),
                 ("Safe choice", "You have a 9 V battery. Is a capacitor marked 6.3 V safe to use?", ["No."], "Use one marked 16 V or more."),
                 ("Two changes", "How can you make a light last longer without a new capacitor?", ["Use a resistor with more ohms."], "The light is dimmer, because less current flows.")],
                REMEMBER[2]),
        concept("transistors", "Transistors", "A transistor lets a small current control a bigger one.", ["npn", "base", "coll", "emit"],
                ["Hold the 2N3904 with its flat side facing you.", "The legs are emitter, base, collector, from left to right.", "Feed the base through a 10 kΩ resistor.", "Join the LED and its resistor to the collector.", "Join the emitter to −."],
                img(3), ("how big is the base current?", "The base is fed from 9 V through 10 kΩ. The base and emitter use about 0.7 V.", ["9 − 0.7 = 8.3 V across the resistor.", "8.3 ÷ 10 000 = 0.00083 A, or about 0.83 mA.", "The LED gets about 14.7 mA, which is about 18 times as much."]),
                [("The base is joined straight to +.", "Far too much current goes into the base.", "Put a resistor before the base.")],
                [("Off", "The base gets no current. Is the LED on or off?", ["Off."], "The base current switches the transistor on."),
                 ("New part", "You swap a 2N3904 for a BC547 and the circuit stops working properly. Why?", ["Its collector and emitter are the other way round."], "Check the leg order for your transistor."),
                 ("Where from?", "Where does the bigger current come from?", ["From the battery."], "The transistor controls current. It does not make it.")],
                REMEMBER[3]),
        concept("touch-light", "Touch Light", "Your finger feeds the base, and the transistor lights the LED.", ["pad"],
                ["Finger path: + line, touch pad, 10 kΩ resistor, base.", "LED path: + line, 470 Ω resistor, LED, collector.", "Join the emitter to the − line.", "Touch the pad to test it."],
                img(4), ("a firm touch", "On our bench, a firm finger is about 100 kΩ.", ["With the 10 kΩ resistor, that is 110 kΩ.", "8.3 ÷ 110 000 = about 0.000075 A, or 0.075 mA.", "The LED gets about 14.5 mA, which is almost 200 times as much."]),
                [("The touch pad is in series with the LED.", "Your finger lets too little current through to light it.", "Let your finger feed the base.")],
                [("Too dim", "The LED is dim when you touch the pad. What can you try?", ["Press more firmly."], "A firmer touch lets more current through."),
                 ("Always on", "The light is on with no finger on the pad. Where do you look?", ["Look for something that joins the two sides of the pad."], "The pad must have a gap."),
                 ("Trace it", "Name the parts on the LED's path, from + to −.", ["470 Ω resistor, LED, collector, emitter."], "The finger path is a different one.")],
                REMEMBER[4]),
    ],
}
for name, data in (("section-5.json", section), ("notes-5.json", notes)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
