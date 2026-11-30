"""Diagrams for two more Cars guides: refuel a car safely, connect an iPhone to Apple CarPlay.

Run from the project folder:  python3 -I scripts/make_car_diagrams3.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/car_alts3.json.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa
from make_car_diagrams import num, lines, grp, good, bad  # noqa
from make_car_diagrams2 import car_side  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}
GREEN_N = "#16a34a"   # petrol handle colour in the drawings (colours differ by country)
BLACK_N = "#1f2937"   # diesel handle colour in the drawings


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def nozzle(x, y, color):
    """Fuel nozzle: handle at (x, y) top-left, spout going right."""
    return [R(x, y, 70, 26, color, INK, 3, 8), R(x + 14, y + 26, 14, 30, color, INK, 3, 5), L(x + 70, y + 8, x + 110, y + 8, INK, 8), L(x + 70, y + 8, x + 110, y + 8, "#cbd5e1", 4)]


# ------------------------------------------------------------------ refuel
def refuel_main():
    body = [R(30, 60, 80, 170, "#e2e8f0", INK, 3, 8), R(42, 76, 56, 34, "#bbf7d0", INK, 2, 4), T(70, 98, "FUEL", 12, bold=True, fill=GREEN),
            R(44, 130, 52, 8, "#94a3b8", INK, 1), T(70, 252, "Fuel pump", 13, bold=True)]
    body += [P("M110 150 C150 150 130 190 176 170", stroke=INK, sw=7), P("M110 150 C150 150 130 190 176 170", stroke="#475569", sw=3)]
    body += car_side(340, 190, 0.9)
    body += [C(176, 168, 9, fill="#fbbf24", stroke=INK, sw=2), T(150, 216, "Fuel flap", 12, bold=True), L(160, 204, 172, 178, GREY, 2)]
    body += [T(345, 252, "Your car", 13, bold=True)]
    body += [T(260, 22, "Engine off. Right fuel. Stop when the nozzle clicks off.", 14, bold=True, fill=TEAL)]
    save("refuel-a-car-safely.svg", "Refuelling a car at a pump",
         "A fuel pump on the left with a hose running to the fuel flap on the back of a car, shown from the side. Labels say fuel pump, fuel flap and your car. Text at the top says engine off, right fuel, stop when the nozzle clicks off.",
         520, 270, body)


def refuel_step1():
    body = nozzle(40, 70, GREEN_N) + nozzle(300, 70, BLACK_N)
    body += [R(30, 150, 150, 40, "#f0fdf4", GREEN_N, 3, 8), T(105, 176, "PETROL (UNLEADED)", 13, bold=True, fill=GREEN),
             R(290, 150, 150, 40, "#f1f5f9", INK, 3, 8), T(365, 176, "DIESEL", 13, bold=True)]
    body += [T(260, 24, "Two different fuels. Read the words on the handle.", 14, bold=True)]
    body += lines(260, 225, ["Handle colours differ between countries, so go by the words.", "Your fuel type is on a label inside the fuel flap and in the handbook."], 13, 18, fill="#475569")
    body += [T(260, 268, "Wrong fuel can seriously damage the engine.", 13, bold=True, fill=RED)]
    save("refuel-a-car-safely-step1.svg", "Petrol or diesel",
         "Two fuel nozzles side by side. The left one has a green handle and the label petrol, unleaded. The right one has a black handle and the label diesel. Text says to read the words on the handle because handle colours differ between countries, that the fuel type is on a label inside the fuel flap and in the handbook, and in red that the wrong fuel can seriously damage the engine.",
         520, 285, body)


def refuel_step2():
    body = [T(130, 26, "On the dashboard", 14, bold=True), T(390, 26, "Park with that side at the pump", 14, bold=True)]
    body += [C(130, 120, 70, fill="#f8fafc", stroke=INK, sw=4), P("M80 150 A60 60 0 0 1 180 150", stroke=GREY, sw=3), L(130, 120, 100, 92, RED, 4), C(130, 120, 6, fill=INK, stroke=INK, sw=1)]
    body += [R(116, 148, 22, 26, "#e2e8f0", INK, 2, 3), L(138, 156, 150, 152, INK, 3), L(150, 152, 150, 166, INK, 3)]
    body += [f'<polygon points="94,160 108,152 108,168" fill="{TEAL}"/>']
    body += [T(130, 205, "The arrow next to the pump", 12), T(130, 221, "symbol points to the flap side", 12)]
    body += [R(330, 50, 120, 170, "#f1f5f9", GREY, 3, 30), R(342, 100, 96, 28, "#bfdbfe", GREY, 2, 6), C(330, 150, 9, fill="#fbbf24", stroke=INK, sw=2)]
    body += [arrow(290, 150, 318, 150, TEAL, 4), T(285, 138, "Flap", 12, bold=True), T(390, 245, "Top view of the car", 12, fill="#475569")]
    save("refuel-a-car-safely-step2.svg", "Which side is the fuel flap",
         "On the left, a dashboard fuel gauge with a small pump symbol and an arrow beside it pointing left. Text says the arrow next to the pump symbol points to the flap side. On the right, a top view of a car with the fuel flap on its left side and an arrow pointing at it, with the heading park with that side at the pump.",
         520, 260, body)


def refuel_step5():
    body = [T(130, 24, "Take the cap off", 14, bold=True), T(390, 24, "Put it somewhere safe", 14, bold=True)]
    body += [C(130, 110, 40, fill="#cbd5e1", stroke=INK, sw=4), C(130, 110, 22, fill="none", stroke=GREY, sw=3), curve_arrow(130, 110, 62, 300, 200, TEAL, 5)]
    body += [T(130, 190, "Turn anticlockwise", 13, bold=True), T(130, 208, "until it comes off", 12)]
    body += [R(300, 70, 90, 70, "#f1f5f9", GREY, 3, 8), C(345, 105, 14, fill="#cbd5e1", stroke=INK, sw=3), P("M345 119 C345 150 380 150 380 175", stroke=INK, sw=3)]
    body += good(320, 52)
    body += [T(345, 195, "On its tether or in", 12), T(345, 210, "the holder on the flap", 12)]
    body += [R(410, 100, 80, 38, "#e2e8f0", GREY, 3, 8), C(450, 94, 10, fill="#cbd5e1", stroke=INK, sw=3)]
    body += bad(430, 62)
    body += [T(450, 160, "Not on the roof,", 12, fill=RED, bold=True), T(450, 175, "it will fall off", 12, fill=RED, bold=True)]
    save("refuel-a-car-safely-step5.svg", "Taking off and storing the fuel cap",
         "On the left, a round fuel cap with a curved arrow turning anticlockwise and the text turn anticlockwise until it comes off. In the middle, marked as correct, a cap hanging on its tether or sitting in the holder on the fuel flap. On the right, marked as wrong, a cap sitting on the roof of a car, with red text saying not on the roof, it will fall off.",
         520, 240, body)


# ------------------------------------------------------------------ CarPlay
def phone(x, y, w=80, h=150, screen="#0f172a"):
    return [R(x, y, w, h, "#e2e8f0", INK, 4, 14), R(x + 6, y + 14, w - 12, h - 34, screen, INK, 2, 6), C(x + w / 2, y + h - 10, 4, fill=INK, stroke=INK, sw=1)]


def app_grid(x, y, w, h, names=("Maps", "Phone", "Music", "Messages", "Podcasts", "Calendar")):
    cols = ["#22c55e", "#16a34a", "#f43f5e", "#38bdf8", "#a855f7", "#f59e0b"]
    p = []
    cw, ch = (w - 20) / 3, (h - 20) / 2
    for i, n in enumerate(names):
        cx, cy = x + 10 + (i % 3) * cw, y + 10 + (i // 3) * ch
        p += [R(cx + 4, cy + 4, cw - 8, ch - 22, cols[i], "#ffffff", 1, 6), T(cx + cw / 2, cy + ch - 6, n, 9, fill="#e2e8f0")]
    return p


def carplay_main():
    body = phone(30, 50, 90, 170)
    body += [R(160, 60, 330, 160, "#e2e8f0", INK, 4, 16), R(176, 72, 298, 126, "#0f172a", INK, 2, 8)] + app_grid(176, 72, 298, 126)
    body += [P("M120 150 C140 150 140 205 190 215 L200 215", stroke=INK, sw=6), P("M120 150 C140 150 140 205 190 215 L200 215", stroke=TEAL, sw=3)]
    body += [T(75, 250, "iPhone", 13, bold=True), T(325, 250, "Car screen", 13, bold=True)]
    body += [T(260, 28, "CarPlay shows your iPhone's driving apps on the car screen", 14, bold=True, fill=TEAL)]
    save("connect-iphone-to-apple-carplay.svg", "iPhone connected to a car screen with CarPlay",
         "An iPhone on the left joined by a cable to a car screen on the right. The car screen shows a grid of six large app icons: Maps, Phone, Music, Messages, Podcasts and Calendar. Text at the top says CarPlay shows your iPhone's driving apps on the car screen.",
         520, 270, body)


def carplay_step4():
    body = [R(60, 40, 400, 130, "#e2e8f0", INK, 4, 18), T(260, 30, "Centre console, or under the dashboard", 13, bold=True)]
    body += [R(120, 80, 54, 30, "#0f172a", INK, 3, 5), T(147, 100, "USB", 11, bold=True, fill="#ffffff")]
    body += [R(210, 80, 54, 30, "#94a3b8", INK, 3, 5), T(237, 100, "AUX", 11, bold=True, fill="#ffffff")]
    body += [R(300, 80, 120, 40, "#cbd5e1", GREY, 2, 6), T(360, 105, "Other buttons", 11, fill="#64748b")]
    body += [arrow(147, 150, 147, 116, TEAL, 5)]
    body += lines(260, 205, ["Use the USB port with a phone or CarPlay symbol beside it.", "Some cars have more than one USB port, and only one works with CarPlay."], 13, 18, fill=INK)
    body += [T(260, 252, "Your handbook shows which port to use.", 13, bold=True)]
    save("connect-iphone-to-apple-carplay-step4.svg", "Finding the right USB port",
         "A car's centre console with a row of ports and buttons. A USB port on the left has an arrow pointing at it from below. Text says to use the USB port with a phone or CarPlay symbol beside it, that some cars have more than one USB port and only one works with CarPlay, and that the handbook shows which port to use.",
         520, 265, body)


def carplay_step6():
    body = [T(260, 26, "Cars that only connect wirelessly: on your iPhone, go to", 14, bold=True)]
    steps = [("Settings", 80), ("General", 80), ("CarPlay", 80), ("Available Cars", 104), ("Your car", 80)]
    x = 16
    for i, (s_, w) in enumerate(steps):
        body += [R(x, 60, w, 44, "#f1f5f9", INK, 3, 10), T(x + w / 2, 87, s_, 12, bold=True)]
        if i < len(steps) - 1:
            body += [arrow(x + w + 1, 82, x + w + 15, 82, TEAL, 3)]
        x += w + 16
    body += lines(260, 150, ["First, press and hold the voice button on the steering wheel,", "or put the car's stereo into wireless or Bluetooth pairing mode."], 13, 18)
    body += [T(260, 210, "If your car also has a USB port, plug in once.", 13, bold=True), T(260, 228, "The iPhone may offer wireless CarPlay for your next drives.", 12, fill="#475569")]
    save("connect-iphone-to-apple-carplay-step6.svg", "The wireless set-up path on the iPhone",
         "A row of five boxes joined by arrows reading Settings, General, CarPlay, Available Cars and Your car, with the heading for cars that only connect wirelessly. Text says to first press and hold the voice button on the steering wheel or put the car's stereo into wireless or Bluetooth pairing mode. A note says that if the car also has a USB port, plug in once and the iPhone may offer wireless CarPlay for the next drives.",
         520, 250, body)


def carplay_step7():
    body = [R(30, 40, 280, 170, "#e2e8f0", INK, 4, 16), R(44, 54, 252, 142, "#0f172a", INK, 2, 8)] + app_grid(44, 54, 252, 142)
    body += [C(410, 120, 60, fill="none", stroke=INK, sw=8), L(350, 120, 470, 120, INK, 8), L(410, 120, 410, 180, INK, 8), R(386, 98, 48, 18, "#cbd5e1", INK, 2, 5)]
    body += [arrow(480, 56, 440, 100, TEAL, 4), T(500, 46, "Voice button", 12, anchor="end", bold=True)]
    body += [T(170, 232, "Tap an app on the screen", 13, bold=True), T(400, 232, "or hold the voice button and speak", 12, bold=True)]
    body += [T(260, 26, "Set it up and choose your route while parked", 14, bold=True, fill=RED)]
    save("connect-iphone-to-apple-carplay-step7.svg", "Using CarPlay",
         "On the left, a car screen showing app icons with the text tap an app on the screen. On the right, a steering wheel with a voice button marked and the text or hold the voice button and speak. Red text at the top says to set it up and choose your route while parked.",
         520, 250, body)


def main():
    refuel_main(); refuel_step1(); refuel_step2(); refuel_step5()
    carplay_main(); carplay_step4(); carplay_step6(); carplay_step7()
    (Path(__file__).resolve().parent / "car_alts3.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")
    print(len(ALTS), "diagrams written")


if __name__ == "__main__":
    main()
