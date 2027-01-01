#!/usr/bin/env python3
"""Lessons and notes for Electronics Basic, Section 4: writes content/electronics-course/section-4.json and notes-4.json.
Edit and re-run; never hand-edit the JSON.   python3 scripts/make_electronics_section4.py
Key words and Remember boxes were approved by Mark (1 Jan 2027): do not change them without asking."""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "content" / "electronics-course"


def h(x, y):                      # a hole: rows 16 and 17 are the bottom + and - lines, row 14 is row a
    return f"h:{x},{y}"


def W(i, a, b, color="blue"):
    return {"id": i, "a": a, "b": b, "color": color}


def P(i, kind, x, y, **more):
    return dict(id=i, type=kind, x=x, y=y, turn=0, **more)


BAT = P("B1", "battery", 2, 19)
RAILS = [W("W1", "p:B1:0", h(2, 16), "red"), W("W2", "p:B1:1", h(4, 17), "black")]


def plus(i, x):                   # + line to row a
    return W(i, h(x, 16), h(x, 14), "red")


def minus(i, x):                  # row a to - line
    return W(i, h(x, 14), h(x, 17), "black")


def task(title, html, hint, parts, wires, answer_wires, steps, checks, solution, done, answer_parts=None, board="breadboard", size=None, **more):
    elec = dict(board=board, **(size or ({"cols": 15} if board == "breadboard" else {})), parts=[],
                start={"parts": parts, "wires": wires}, answer={"parts": answer_parts or parts, "wires": answer_wires}, steps=steps)
    for k in ("meter", "modes", "numbers", "ask"):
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
    "series": term("Series", "Parts joined one after another on one path.", "Two 1 kΩ resistors in a row"),
    "across": term("Voltage across a part", "The voltage between its two ends.", "4.5 V across one resistor"),
    "parallel": term("Parallel", "Parts joined side by side, each on its own path.", "Two lamps in different rooms"),
    "branch": term("Branch", "One of the paths in a parallel circuit.", "One LED and its resistor"),
    "and": term("AND", "Both must be on.", "Two switches in series"),
    "or": term("OR", "One or the other, or both, must be on.", "Two switches in parallel"),
    "indep": term("Independent", "Working on its own, without changing the others.", "Each button lights only its own LED"),
}
REMEMBER = [
    ["A series circuit has only one path for current.", "The current is the same all the way round.",
     "Add the resistances: 1 kΩ + 1 kΩ = 2 kΩ.", "A gap anywhere stops everything."],
    ["Parts in series share the battery voltage.", "The shares add up to the battery voltage.",
     "Two equal resistors get half each: 4.5 V and 4.5 V.", "Two LEDs in series are dimmer than one with the same resistor."],
    ["Each branch gets the full battery voltage.", "The branch currents add up: 9 mA + 9 mA = 18 mA.",
     "If one branch has a gap, the others still work.", "Give each LED its own resistor."],
    ["Switches in series work like AND.", "Switches in parallel work like OR.", "Logic gates use the same two ideas."],
    ["Give each light its own branch.", "Each branch needs a push button, a resistor and an LED.",
     "More lit LEDs use more current from the battery."],
]
END = ["Series: one path, same current, shared voltage.", "Parallel: separate paths, same voltage, currents add up."]

# ---------- 4.1 One Path: Series ----------
R2K = [BAT, P("R1", "resistor", 3, 12, value=1000), P("R2", "resistor", 8, 12, value=1000)]
SER_W = [plus("W3", 3), W("W4", h(7, 14), h(8, 14)), minus("W5", 12)]
l1 = [
    learn("One after another",
          "<p>Parts can be joined one after another, like beads on a string. This is called <strong>series</strong>.</p><!--term--><p>The current has only one way to go. It goes through the first resistor, then the second.</p>",
          image=pic("s4-series", "Series circuit diagram: a 9 volt battery and two 1 kilohm resistors on one path"),
          terms=[T["series"]], cheat=cheat(("Series", "One path"))),
    quiz("Two parts are in series. How many paths can the current take?", ["One", "Two", "Three", "None"], "In series there is only one path."),
    learn("Add the resistors",
          "<p>In series, the current has to get through every resistor. So you <strong>add</strong> the resistances.</p><ul><li>1 kΩ + 1 kΩ = 2 kΩ, which is 2000 Ω.</li><li>9 V ÷ 2000 Ω = 0.0045 A, which is 4.5 mA.</li></ul>",
          image=pic("s4-add", "Two 1 kilohm resistors in series add up to 2 kilohms, so 9 volts drives 4.5 milliamps"),
          cheat=cheat(("R1 + R2", "Total in series")), remember=REMEMBER[0]),
    task("Join two resistors in series", "Two 1 kΩ resistors are on the board. Add three wires to make one path.",
         "Go from the + line to one resistor, on to the other, then to the − line.",
         R2K, RAILS, RAILS + SER_W,
         [join(h(3, 16), h(3, 14), "Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>.", word=["series", "Parts joined one after another on one path."]),
          join(h(7, 14), h(8, 14), "Join the two resistors. Tap hole <b>a7</b>, then <b>a8</b>."),
          join(h(12, 14), h(12, 17), "Tap hole <b>a12</b>. Then tap hole 12 in the <b>blue − line</b>.")],
         [{"type": "series", "of": "resistor", "label": "Has both resistors on one path", "fail": "Join them one after the other."},
          {"type": "amps", "of": "resistor", "min": 4, "max": 5, "label": "Has 4.5 mA going round", "fail": "Check all three wires."}, SAFE],
         ["Join the + rail to a3.", "Join a7 to a8.", "Join a12 to the − rail."], "One path: the current goes through both resistors."),
    task("Measure the series current", "Put the meter in the loop. Is it 4.5 mA?", "On mA, the meter takes the place of a wire.",
         R2K, RAILS + SER_W, RAILS + SER_W[:2],
         [tap("Tap <b>mA</b> under the board.", "do:mA"),
          tap("Tap the wire from <b>a12</b> to the <b>− line</b>. Then tap <b>Delete</b>.", "W5", "do:delete"),
          tap("Tap the <b>red probe</b>. Then tap hole <b>a12</b>.", "probe0", h(12, 14)),
          tap("Tap the <b>black probe</b>. Then tap hole 12 in the <b>blue − line</b>.", "probe1", h(12, 17)),
          nxt("Read the meter: 4.50 mA. That matches the sum. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "mA", "min": 4, "max": 5, "label": "Measures the series current", "fail": "It should show 4.50 mA."}, SAFE],
         ["Set the meter to mA.", "Delete the wire from a12 to the − rail.", "Put the red probe in a12 and the black probe in the − rail."],
         "9 V through 2 kΩ gives 4.5 mA.", meter=True, modes=["V", "mA"], probes=[h(12, 14), h(12, 17)], mode="mA"),
    fill("Tap the words to finish the sentences.", ["A series circuit has [[one]] path.", "The current is the [[same]] all the way round.", "A gap [[stops]] everything."],
         ["two", "different"], "One path, one current. Break it anywhere and it stops."),
]

# ---------- 4.2 Sharing the Voltage ----------
LEDS = [BAT, P("R1", "resistor", 3, 12, value=470), P("D1", "led", 7, 13, value="red"), P("D2", "led", 10, 13, value="red")]
LED_W = [plus("W3", 3), W("W4", h(8, 14), h(10, 14)), minus("W5", 11)]
l2 = [
    learn("Each part takes a share",
          "<p>The battery gives 9 V. In series, the parts share it. Each one has some of the <strong>voltage across</strong> it.</p><!--term--><p>Two equal resistors take half each: 4.5 V and 4.5 V.</p>",
          image=pic("s4-share", "A 9 volt bar split into two equal halves: 4.5 volts across each 1 kilohm resistor"),
          terms=[T["across"]], cheat=cheat(("4.5 V + 4.5 V", "9 V, the battery"))),
    task("Measure one share", "Measure the voltage across the first resistor.", "Put one probe at each end of the resistor.",
         R2K, RAILS + SER_W, RAILS + SER_W,
         [tap("Tap the <b>red probe</b>. Then tap hole <b>b3</b>, at the left end of the first resistor.", "probe0", h(3, 13)),
          tap("Tap the <b>black probe</b>. Then tap hole <b>b7</b>, at its right end.", "probe1", h(7, 13)),
          nxt("Read the meter. Answer the question under the board. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "V", "of": "resistor:1000", "min": 4.4, "max": 4.6, "label": "Measures the first resistor", "fail": "It should show 4.50 V."}, ASKS, SAFE],
         ["Put the red probe in b3.", "Put the black probe in b7.", "It shows 4.50 V."], "Each 1 kΩ resistor has half of the 9 V.",
         meter=True, modes=["V"], probes=[h(3, 13), h(7, 13)], mode="V",
         ask=[{"say": "How many volts are across this resistor?", "unit": "V", "answer": 4.5, "tol": 3, "fail": "that is not right. Read the meter again."}]),
    quiz("Two equal resistors are in series on a 9 V battery. What is across each one?", ["4.5 V", "9 V", "18 V", "0 V"], "Equal resistors share equally."),
    learn("Two LEDs in one path",
          "<p>Each red LED uses about 2 V. The resistor gets the rest: 9 V − 2 V − 2 V = 5 V.</p><ul><li>5 V ÷ 470 Ω = about 11 mA.</li><li>One LED with the same resistor gets about 15 mA.</li></ul><p>Less current means less light.</p>",
          image=pic("s4-two-leds", "A 9 volt bar split between two LEDs of 2 volts each and a resistor with the other 5 volts"),
          cheat=cheat(("9 V − 2 V − 2 V", "5 V for the resistor"))),
    task("Light two LEDs in series", "Add three wires, so that one current goes through both LEDs.",
         "The long leg of each LED must face the + side.",
         LEDS, RAILS, RAILS + LED_W,
         [join(h(3, 16), h(3, 14), "Tap hole 3 in the <b>red + line</b>. Then tap hole <b>a3</b>."),
          join(h(8, 14), h(10, 14), "Join the two LEDs. Tap hole <b>a8</b>, then <b>a10</b>."),
          join(h(11, 14), h(11, 17), "Tap hole <b>a11</b>. Then tap hole 11 in the <b>blue − line</b>.")],
         [works("Lights both LEDs", "Both LEDs must light. Check all three wires.", ["led"]),
          {"type": "series", "of": "led", "label": "Has both LEDs on one path", "fail": "Join one LED to the next."}, SAFE],
         ["Join the + rail to a3.", "Join a8 to a10.", "Join a11 to the − rail."], "Both LEDs light with about 11 mA."),
    quiz("You add a second LED in series and keep the same resistor. What happens?", ["Both are dimmer than one alone was", "Both are brighter", "Only one lights", "The current doubles"],
         "Less voltage is left for the resistor, so there is less current.", remember=REMEMBER[1]),
]

# ---------- 4.3 Two Paths: Parallel ----------
BR = [BAT, P("R1", "resistor", 1, 12, value=470), P("D1", "led", 5, 13, value="red"), P("R2", "resistor", 7, 12, value=470), P("D2", "led", 11, 13, value="red")]
ONE = [plus("W3", 1), minus("W4", 6)]
TWO = ONE + [plus("W5", 7), minus("W6", 12)]
PR = [BAT, P("R1", "resistor", 3, 12, value=1000), P("R2", "resistor", 3, 13, value=1000)]
PR_W = [plus("W3", 3), minus("W4", 7)]
l3 = [
    learn("Side by side",
          "<p>Parts can also be joined side by side. This is called <strong>parallel</strong>.</p><!--term--><p>Each path is a <strong>branch</strong>. Each branch goes from + to − by itself.</p><!--term-->",
          image=pic("s4-parallel", "Parallel circuit diagram: two branches side by side, each with a 1 kilohm resistor, joined to one 9 volt battery"),
          terms=[T["parallel"], T["branch"]], cheat=cheat(("Parallel", "A path each"), ("Branch", "One of the paths"))),
    quiz("What voltage does each branch get from a 9 V battery?", ["The full 9 V", "4.5 V", "2 V", "0 V"], "Each branch is joined straight to both rails."),
    task("Add a second branch", "One LED already works. Give the second resistor and LED their own path.",
         "The new branch needs a wire from + and a wire to −.",
         BR, RAILS + ONE, RAILS + TWO,
         [join(h(7, 16), h(7, 14), "Tap hole 7 in the <b>red + line</b>. Then tap hole <b>a7</b>.", word=["branch", "One of the paths in a parallel circuit."]),
          join(h(12, 14), h(12, 17), "Tap hole <b>a12</b>. Then tap hole 12 in the <b>blue − line</b>.")],
         [works("Lights both LEDs", "Both LEDs must light. Check the two new wires.", ["led"]),
          {"type": "parallel", "of": "led", "label": "Gives each LED its own path", "fail": "Each branch needs + and −."}, SAFE],
         ["Join the + rail to a7.", "Join a12 to the − rail."], "Two branches, and both LEDs are bright."),
    task("Break one branch", "Both LEDs are lit. Make a gap in the first branch. What happens to the second?", "Delete the wire from a6 to the − line.",
         BR, RAILS + TWO, RAILS + [TWO[0]] + TWO[2:],
         [tap("Tap the wire from <b>a6</b> to the <b>− line</b>. Then tap <b>Delete</b>.", "W4", "do:delete"),
          nxt("Look at both LEDs. The second one is still lit. Then tap <b>Next</b>.")],
         [works("Keeps the second LED lit", "The second LED should stay lit. Only delete the wire at a6.", ["D2"], off=["D1"]), SAFE],
         ["Delete the wire from a6 to the − rail."], "A gap in one branch does not stop the other."),
    task("Add up the currents", "Each 1 kΩ branch takes about 9 mA. Measure what the two take together.",
         "Put the meter in place of the wire that carries both currents.",
         PR, RAILS + PR_W, RAILS + PR_W[:1],
         [tap("Tap <b>mA</b> under the board.", "do:mA"),
          tap("Both resistors end in column 7. Tap the wire from <b>a7</b> to the <b>− line</b>. Then tap <b>Delete</b>.", "W4", "do:delete"),
          tap("Tap the <b>red probe</b>. Then tap hole <b>a7</b>.", "probe0", h(7, 14)),
          tap("Tap the <b>black probe</b>. Then tap hole 7 in the <b>blue − line</b>.", "probe1", h(7, 17)),
          nxt("Read the meter: about 18 mA. That is 9 mA + 9 mA. Then tap <b>Next</b>.")],
         [{"type": "meter", "mode": "mA", "min": 17, "max": 19, "label": "Measures both currents together", "fail": "It should show about 18 mA."}, SAFE],
         ["Set the meter to mA.", "Delete the wire from a7 to the − rail.", "Put the red probe in a7 and the black probe in the − rail."],
         "The branch currents add up to about 18 mA.", meter=True, modes=["V", "mA"], probes=[h(7, 14), h(7, 17)], mode="mA"),
    learn("Your own resistor",
          "<p>In a parallel circuit, give <strong>each LED its own resistor</strong>. Then each LED gets its own safe current.</p>",
          image=pic("s4-branch-gap", "Two LED branches. One branch has a gap and its LED is off. The other LED stays lit"),
          remember=REMEMBER[2]),
]

# ---------- 4.4 Two Switches (loose board) ----------
AB = [P("B1", "battery", 2, 9), P("S1", "switch", 2, 3), P("S2", "switch", 7, 3), dict(P("Z1", "buzzer", 12, 3), turn=1)]
AND_W = [W("W1", "p:B1:0", "p:S1:0", "red"), W("W2", "p:S1:1", "p:S2:0"), W("W3", "p:S2:1", "p:Z1:0"), W("W4", "p:Z1:1", "p:B1:1", "black")]
OB = [P("B1", "battery", 2, 9), P("S1", "switch", 5, 2), P("S2", "switch", 5, 5), dict(P("Z1", "buzzer", 11, 2), turn=1)]
OR_1 = [W("W1", "p:B1:0", "p:S1:0", "red"), W("W2", "p:S1:1", "p:Z1:0"), W("W3", "p:Z1:1", "p:B1:1", "black")]
OR_W = OR_1 + [W("W4", "p:S1:0", "p:S2:0"), W("W5", "p:S1:1", "p:S2:1")]
l4 = [
    learn("Both switches",
          "<p>Put two switches in series. The buzzer sounds only when the first <strong>AND</strong> the second are on.</p><!--term--><p>A washing machine can work like this: it starts only if the door is shut and you press Start.</p>",
          image=pic("s4-and-or", "Two switches in series make AND. Two switches side by side in parallel make OR"),
          terms=[T["and"]], cheat=cheat(("Series switches", "AND"))),
    task("Build AND", "Make a buzzer that needs both switches. Then try them.", "One path: battery, switch, switch, buzzer, battery.",
         AB, [], AND_W,
         [join("p:B1:0", "p:S1:0", "Tap the <b>+ dot</b> on the battery. Then tap the <b>left dot</b> of the first switch."),
          join("p:S1:1", "p:S2:0", "Tap the <b>right dot</b> of the first switch. Then tap the <b>left dot</b> of the second switch."),
          join("p:S2:1", "p:Z1:0", "Tap the <b>right dot</b> of the second switch. Then tap the <b>+ dot</b> on the buzzer."),
          join("p:Z1:1", "p:B1:1", "Tap the <b>− dot</b> on the buzzer. Then tap the <b>− dot</b> on the battery."),
          tap("Tap the <b>first switch</b> to close it. The buzzer stays silent.", "S1", once=True),
          tap("Now tap the <b>second switch</b>. The buzzer sounds.", "S2", once=True)],
         [{"type": "rule", "press": "switch", "light": "buzzer", "is": "AND", "label": "Works like AND", "fail": "Put the switches one after the other."}, SAFE],
         ["Join battery + to the first switch.", "Join the first switch to the second.", "Join the second switch to the buzzer's +.", "Join the buzzer's − to battery −."],
         "You need both switches: that is AND.", board="loose"),
    learn("Either switch",
          "<p>Now put the switches in parallel. The buzzer sounds when the first <strong>OR</strong> the second is on. It also sounds when both are on.</p><!--term--><p>A car light can work like this: it comes on if one door or another is open.</p>",
          terms=[T["or"]], cheat=cheat(("Parallel switches", "OR"))),
    task("Build OR", "One switch works the buzzer. Add the second switch side by side with it.", "Join left to left, and right to right.",
         OB, OR_1, OR_W,
         [join("p:S1:0", "p:S2:0", "Tap the <b>left dot</b> of the top switch. Then tap the <b>left dot</b> of the lower switch."),
          join("p:S1:1", "p:S2:1", "Tap the <b>right dot</b> of the top switch. Then tap the <b>right dot</b> of the lower switch."),
          tap("Tap the <b>lower switch</b> to close it. The buzzer sounds.", "S2", once=True)],
         [{"type": "rule", "press": "switch", "light": "buzzer", "is": "OR", "label": "Works like OR", "fail": "Give each switch its own path."}, SAFE],
         ["Join the left dots of the two switches.", "Join the right dots of the two switches."], "Either switch will do: that is OR.", board="loose"),
    quiz("A buzzer has two switches in series. One is on and one is off. Does it sound?", ["No", "Yes", "Only quietly", "Only for a second"], "Series is AND: both must be on."),
    learn("Logic gates",
          "<p>Computers use tiny switches to make AND and OR decisions. The parts that do this are called <strong>logic gates</strong>.</p><p>Want to know more? Try our <a href=\"../logic-course/index.html\">Logic Gates Basic</a> course.</p>",
          remember=REMEMBER[3]),
]

# ---------- 4.5 Quiz and Project: Traffic Lights (loose board) ----------
LIGHTS = [P("B1", "battery", 5, 2)]
for n, (colour, y) in enumerate((("red", 5), ("yellow", 8), ("green", 11)), 1):
    LIGHTS += [P(f"K{n}", "button", 1, y), P(f"R{n}", "resistor", 5, y, value=470), P(f"D{n}", "led", 10, y, value=colour)]


def path(n):                      # button to resistor to LED
    return [W(f"W{n}a", f"p:K{n}:1", f"p:R{n}:0"), W(f"W{n}b", f"p:R{n}:1", f"p:D{n}:0")]


def feed(n, a, b):                # + down the left side, - back up the right side
    return [W(f"W{n}c", a, f"p:K{n}:0", "red"), W(f"W{n}d", f"p:D{n}:1", b, "black")]


RED_PATH = path(1) + feed(1, "p:B1:0", "p:B1:1")
TRAFFIC = RED_PATH + path(2) + feed(2, "p:K1:0", "p:D1:1") + path(3) + feed(3, "p:K2:0", "p:D2:1")


def build(n, colour, above):
    return [join(f"p:K{n}:0", f"p:K{above}:0", f"{colour}: tap the <b>left dot</b> of its button. Then tap the <b>left dot</b> of the button above."),
            join(f"p:K{n}:1", f"p:R{n}:0", f"{colour}: join the <b>right dot</b> of the button to the <b>left dot</b> of the resistor."),
            join(f"p:R{n}:1", f"p:D{n}:0", f"{colour}: join the <b>right dot</b> of the resistor to the <b>long leg</b> of the LED."),
            join(f"p:D{n}:1", f"p:D{above}:1", f"{colour}: join the <b>short leg</b> of the LED to the <b>short leg</b> of the LED above.")]


QUIZ = [
    ("How many paths does a series circuit have?", ["One", "Two", "As many as its parts", "None"], "Series means one path."),
    ("What is 470 Ω + 470 Ω in series?", ["940 Ω", "470 Ω", "235 Ω", "0 Ω"], "In series you add the resistances."),
    ("Two equal resistors are in series on 9 V. What is across each?", ["4.5 V", "9 V", "3 V", "18 V"], "They share the voltage equally."),
    ("What does each branch of a parallel circuit get?", ["The full battery voltage", "Half the current of one LED", "No voltage", "A share of one resistor"], "Each branch is joined across the battery."),
    ("Two branches take 9 mA each. How much comes from the battery?", ["18 mA", "9 mA", "4.5 mA", "81 mA"], "Branch currents add up."),
    ("One branch has a gap. What happens to the others?", ["They still work", "They all stop", "They burn out", "They get no voltage"], "Each branch has its own path."),
    ("Two switches in series work like which word?", ["AND", "OR", "NOT", "MAYBE"], "Both must be on."),
    ("Two switches in parallel work like which word?", ["OR", "AND", "NOT", "NEVER"], "Either one, or both."),
]
l5 = [
    learn("Quiz time", "<p>Here are 10 questions about this section. After them, you build a set of traffic lights.</p>"),
    *[quiz(a, o, e, title=f"Question {n} of 10") for n, (a, o, e) in enumerate(QUIZ, 1)],
    fill("Fill in the blanks.", ["In series, the [[current]] is the same everywhere.", "In parallel, each branch gets the full [[voltage]]."], ["resistance", "colour"],
         "Series shares voltage. Parallel shares nothing but the battery.", title="Question 9 of 10: fill in the blanks"),
    fill("Fill in the blanks.", ["9 V − 2 V − 2 V = [[5]] V for the resistor.", "9 mA + 9 mA = [[18]] mA."], ["7", "9"],
         "Two LEDs take 4 V, and branch currents add up.", title="Question 10 of 10: fill in the blanks"),
    learn("Project: Traffic Lights",
          "<p>You will build three lights: red, yellow and green. Each one is <strong>independent</strong>.</p><!--term--><p>That means three branches. Each has its own push button, resistor and LED.</p>",
          image=pic("s4-traffic", "Traffic lights circuit: three branches, each with a push button, a resistor and an LED, red, yellow and green"),
          terms=[T["indep"]], cheat=cheat(("Traffic lights", "Three branches")), remember=REMEMBER[4]),
    task("Build the traffic lights", "The red branch is built. Build the yellow and green branches, then run your lights.",
         "Copy the red branch. + goes down the left side. − goes down the right side.",
         LIGHTS, RED_PATH, TRAFFIC,
         build(2, "Yellow", 1) + build(3, "Green", 2) + [
             tap("Hold the <b>red</b> branch's button. Only the red LED lights.", "K1", once=True),
             tap("Hold the <b>yellow</b> branch's button. Only the yellow LED lights.", "K2", once=True),
             tap("Hold the <b>green</b> branch's button. Only the green LED lights.", "K3", once=True)],
         [works("Lights all three LEDs", "All three must light when their buttons are pressed. Check each branch.", ["led"], when={"button": True}),
          {"type": "each", "press": "button", "light": "led", "label": "Gives each button its own LED", "fail": "Each light needs its own branch."}, SAFE],
         ["Copy the red branch for yellow.", "Copy it again for green.", "Each button lights one LED."],
         "Your traffic lights work.", size={"cols": 14, "rows": 13}, board="loose"),
    learn("Section 4 complete", "<p>You can now join parts in series and in parallel, make AND and OR with switches, and build traffic lights. In Section 5 you meet diodes, capacitors and transistors.</p>", remember=END),
]

LESSONS = [
    ("series", "One Path: Series", "Join resistors on one path, add them and measure the current.", l1),
    ("sharing-the-voltage", "Sharing the Voltage", "See how parts in series share the battery voltage.", l2),
    ("parallel", "Two Paths: Parallel", "Give each part its own branch and add up the currents.", l3),
    ("two-switches", "Two Switches", "Make AND and OR with two switches.", l4),
    ("traffic-lights", "Quiz and Project: Traffic Lights", "Check what you know, then build three lights with a button each.", l5),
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
    "title": "Section 4 Notes: Series and Parallel",
    "summary": "Detailed notes for Section 4 of Electronics Basic: series and parallel circuits, how voltage and current behave, AND and OR with two switches, and a traffic lights project, with diagrams, worked examples and practice tasks.",
    "concepts": [
        concept("series", "Series circuits", "In series, parts sit one after another on a single path.", ["series"],
                ["Join the parts end to end.", "Add the resistances.", "Divide the battery voltage by the total to get the current."],
                img(0), ("two resistors", "A 9 V battery with two 1 kΩ resistors in series.", ["1 kΩ + 1 kΩ = 2 kΩ.", "9 ÷ 2000 = 0.0045 A.", "That is 4.5 mA, through both."]),
                [("The first resistor gets more current than the second.", "There is only one path, so the current cannot change.", "Both have 4.5 mA.")],
                [("Add them", "What is 1 kΩ + 4.7 kΩ in series?", ["5.7 kΩ."], "In series you add."),
                 ("Find the current", "Two 470 Ω resistors are in series on 9 V. What is the current?", ["470 + 470 = 940 Ω.", "9 ÷ 940 = about 0.0096 A, or 9.6 mA."], "Add first, then divide."),
                 ("Find the gap", "One of three series resistors is taken out. What happens to the current?", ["It stops."], "The only path is broken.")],
                REMEMBER[0]),
        concept("sharing-the-voltage", "Sharing the voltage", "Parts in series split the battery voltage between them.", ["across"],
                ["Find the voltage of the battery.", "Take away what each LED uses.", "The resistor gets the rest."],
                img(1), ("two LEDs", "Two red LEDs and a 470 Ω resistor in series on 9 V.", ["9 − 2 − 2 = 5 V for the resistor.", "5 ÷ 470 = about 0.011 A, or 11 mA."]),
                [("Each part in series gets the full 9 V.", "The parts share the voltage.", "The shares add up to 9 V.")],
                [("Equal shares", "Two equal resistors are on 6 V in series. What is across each?", ["3 V."], "Half each."),
                 ("The rest", "One resistor in a series pair has 6 V across it, on a 9 V battery. What is across the other?", ["3 V."], "The shares add up to 9 V."),
                 ("Three LEDs", "Three red LEDs and a 470 Ω resistor are in series on 9 V. What is the current?", ["9 − 6 = 3 V.", "3 ÷ 470 = about 0.0064 A, or 6.4 mA."], "Each LED takes about 2 V.")],
                REMEMBER[1]),
        concept("parallel", "Parallel circuits", "In parallel, every branch has its own path from + to −.", ["parallel", "branch"],
                ["Join one end of every branch to +.", "Join the other ends to −.", "Give each LED its own resistor.", "Add the branch currents to find the total."],
                img(2), ("two branches", "Two 1 kΩ resistors in parallel on 9 V.", ["Each has 9 V across it.", "Each takes 9 mA.", "The battery gives 9 + 9 = 18 mA."]),
                [("Two LEDs sharing one resistor.", "One LED can take more of the current than the other.", "Give each LED its own resistor.")],
                [("Voltage", "Three branches are on a 9 V battery. What voltage does each get?", ["9 V."], "Each is joined across the battery."),
                 ("Total current", "Three branches take 15 mA each. How much comes from the battery?", ["45 mA."], "Add the branch currents."),
                 ("A broken branch", "Two lamps are in parallel and one breaks. Does the other go out?", ["No."], "It still has its own path.")],
                REMEMBER[2]),
        concept("two-switches", "Two switches: AND and OR", "How you join two switches decides what they do.", ["and", "or"],
                ["For AND, put the switches in series.", "For OR, put them in parallel.", "Try every setting to check."],
                [("s4-and-or", "Two switches in series make AND. Two switches side by side in parallel make OR")],
                ("a safe machine", "A machine must run only when its guard is shut and its button is on.", ["Both must be on, so use AND.", "Join the two switches in series."]),
                [("Using series when either switch should work.", "Series needs both switches.", "Join them in parallel for OR.")],
                [("Name it", "Which word fits two switches in parallel?", ["OR."], "Either one closes a path."),
                 ("One on", "Two switches are in series and only one is on. Is there current?", ["No."], "There is still a gap."),
                 ("A doorbell", "A bell must ring from the front door or the back door. How do you join the two buttons?", ["In parallel."], "Either button makes a path.")],
                REMEMBER[3]),
        concept("traffic-lights", "Traffic lights", "Three branches give three lights that you can work one at a time.", ["indep"],
                ["Build one branch: button, resistor, LED.", "Copy it for each other light.", "Join every branch to + and −.", "Test each button by itself."],
                img(4), ("real light order", "Many traffic lights go in this order.", ["Red means stop.", "Green means go.", "Yellow (amber) means get ready to stop."]),
                [("One button that lights two LEDs.", "The two lights are not in separate branches.", "Give each light its own button and resistor.")],
                [("Count", "How many resistors do three independent lights need?", ["Three."], "One for each branch."),
                 ("Two at once", "Two buttons are held. Each LED takes 15 mA. What is the total?", ["30 mA."], "Branch currents add up."),
                 ("Dead light", "Only the green light does not work. Where do you look first?", ["In the green branch."], "The other branches show that the battery works.")],
                REMEMBER[4] + END),
    ],
}
for name, data in (("section-4.json", section), ("notes-4.json", notes)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
