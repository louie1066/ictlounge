"""Bike diagrams, round 3 (step diagrams). Run: python3 -I scripts/make_bike_diagrams3.py"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def smallest_sprocket():
    p = [T(260, 24, "Rear sprockets, seen from the side of the bike", 15, bold=True)]
    p += [R(120, 44, 280, 12, "#fee2e2", RED, 1, 3), T(260, 54, "frame side", 10, fill=RED)]
    p += cassette(260, 76, 5, 0, 30, 14, 20)
    p += [L(215, 83, 305, 83, TEAL, 6, "10 6")]
    p += [arrow(110, 83, 205, 83, TEAL, 3), T(100, 80, "Chain goes", 12, "end", True, TEAL), T(100, 96, "here", 12, "end", True, TEAL)]
    p += [T(260, 62, "", 1)]
    p += [T(420, 76, "Smallest", 12, "start", True), T(420, 190, "Biggest", 12, "start", True)]
    p += [T(260, 238, "Shift until the chain sits on the smallest sprocket", 13, bold=True)]
    return p


def brake_release():
    p = [T(260, 22, "Open the brake so the tyre can pass", 16, bold=True)]
    for i, (cx, gap, lab, col) in enumerate([(130, 13, "Closed: tyre is too wide to pass", INK), (390, 44, "Open: release lever flipped", GREEN)]):
        p += [R(cx - 7, 60, 14, 70, "#cbd5e1", INK, 2), R(cx - 22, 130, 44, 60, "#334155", "#334155", 1, 14)]
        for sgn in (-1, 1):
            px = cx + sgn * (7 + gap)
            p += [R(px - (6 if sgn < 0 else 0) - (0 if sgn < 0 else 0), 74, 6, 40, "#1e293b", "#1e293b", 1, 2),
                  P(f"M{px+sgn*2} 94 L{cx+sgn*42} 62 L{cx+sgn*8} 40", stroke=TEAL, sw=5)]
        p += [T(cx, 218, lab, 13, bold=True, fill=col)]
    p += [P("M390 40 L420 22", stroke=AMBER, sw=6), T(446, 22, "Lever", 12, "start", True, AMBER)]
    p += [T(260, 252, "Disc brakes have nothing to open: do not squeeze the lever while the wheel is out", 11)]
    return p


def wheel_out():
    p = [T(260, 22, "Take the wheel out", 16, bold=True)]
    p += [R(70, 40, 18, 130, "#cbd5e1", "#64748b", 2, 4), P("M60 170 L60 205 Q79 215 98 205 L98 170", stroke="#64748b", sw=3, cap="butt")]
    p += wheel(79, 280, 70, True)
    p += [arrow(28, 190, 28, 250, TEAL, 4)]
    p += [P("M150 60 L150 130", stroke="#64748b", sw=2)]
    p += [T(150, 74, "1  Open the quick-release lever", 13, "start", True),
          T(150, 98, "2  Unscrew the nut on the other", 13, "start", True), T(170, 116, "side a few turns", 13, "start", True),
          T(150, 150, "3  Lower the wheel out of the slot", 13, "start", True),
          R(150, 184, 340, 70, "#fef3c7", AMBER, 2, 8),
          T(320, 208, "Rear wheel: lift the chain off the sprocket", 12, bold=True), T(320, 228, "as the wheel comes out.", 12),
          T(320, 246, "Disc brakes: do not squeeze the brake lever.", 12)]
    p[-5:] = p[-5:]
    p.pop(p.index(P("M150 60 L150 130", stroke="#64748b", sw=2)))
    return p


def hole_line_up():
    p = [T(260, 22, "Line the hole up with the tyre", 16, bold=True)]
    p += [P("M60 250 A200 200 0 0 1 460 250", stroke="#334155", sw=26, cap="butt")]
    p += [P("M60 250 A200 200 0 0 1 460 250", stroke="#93c5fd", sw=12, cap="butt")]
    p += [L(300, 66, 310, 40, INK, 3)]  # thorn
    p += [L(310, 40, 312, 60, "#78350f", 4), T(330, 36, "Thorn or glass", 12, "start", True, AMBER)]
    p += [cross(304, 74), T(300, 150, "Hole in the tube", 12, "start", True, RED)]
    p += [L(312, 82, 322, 138, RED, 1.5)]
    p += [T(260, 200, "Tyre", 13, bold=True), T(260, 225, "Check the inside and the outside of the tyre at this spot", 12),
          T(260, 245, "and remove anything sharp before fitting a tube", 12)]
    p += [T(150, 175, "Tube", 12, "middle", True, "#1d4ed8"), L(146, 164, 126, 112, "#1d4ed8", 1.5)]
    p += [P("M44 250 L60 250", stroke="#334155", sw=1)]
    return p


def tube_tuck():
    p = [T(260, 22, "Valve first, then tuck the tube inside the tyre", 15, bold=True)]
    p += [P("M200 150 L200 200 L320 200 L320 150", stroke="#475569", sw=8, cap="butt"), P("M190 150 L210 150 M310 150 L330 150", stroke="#475569", sw=8)]
    p += ['<ellipse cx="260" cy="108" rx="52" ry="40" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="3"/>']
    p += [P("M192 150 C150 40 370 40 328 150", stroke="#334155", sw=12, cap="butt")]
    p += [L(260, 148, 260, 238, "#475569", 6), R(251, 148, 18, 10, GREY, "#475569", 1)]
    p += [T(260, 262, "Valve", 12, bold=True), T(350, 112, "Tube", 12, "start", True, "#1d4ed8"), T(380, 70, "Tyre", 13, "start", True),
          T(120, 205, "Rim", 13, "end", True), L(124, 205, 196, 190, INK, 1.5),
          arrow(120, 120, 170, 135, TEAL, 3), T(108, 108, "Thumbs push", 12, "end", True, TEAL), T(108, 124, "the edge on", 12, "end", True, TEAL)]
    return p


def sidewall():
    p = [T(260, 22, "The pressure range is printed on the tyre side", 15, bold=True)]
    p += [P("M30 200 Q260 20 490 200", stroke="#334155", sw=52, cap="butt")]
    p += [R(150, 110, 220, 56, "#e2e8f0", "#64748b", 1, 6)]
    p += [T(260, 132, "700 x 25c", 14, bold=True), T(260, 156, "Min 80 – Max 110 PSI  (5.5 – 7.5 bar)", 11)]
    p += [T(260, 230, "Example only: read the numbers on your own tyre", 12), T(260, 250, "Light rider or rough ground: lower end. Heavier or smooth road: higher end", 11)]
    return p


def presta():
    p = [T(260, 22, "Presta valve: nut open and closed", 16, bold=True)]
    for cx, up, lab in [(130, 34, "To pump: unscrew the nut"), (390, 0, "After pumping: nut closed")]:
        p += [R(cx - 14, 120, 28, 110, "#cbd5e1", INK, 2, 4), R(cx - 4, 70 - up, 8, 60 + up, "#94a3b8", INK, 1.5),
              R(cx - 9, 72 - up - 10, 18, 12, AMBER, "#7c2d12", 1.5, 3)]
        p += [T(cx, 254, lab, 13, bold=True)]
    p += [arrow(160, 70, 160, 40, TEAL, 3), T(176, 60, "Unscrew", 12, "start", True, TEAL), T(176, 76, "until it stops", 12, "start", True, TEAL)]
    p += [T(410, 64, "Hand-tight only", 12, "start", True, GREEN)]
    p += [T(130, 272, "then press it briefly", 11)]
    return p


def lube_zones():
    p = [T(260, 22, "Lubricate the chain only", 16, bold=True)]
    p += [R(20, 44, 150, 190, "#dcfce7", GREEN, 2, 8), T(95, 66, "Yes: chain rollers", 12, bold=True, fill=GREEN)]
    for i in range(4):
        p += [R(36 + i * 32, 120, 30, 16, "#94a3b8", INK, 2, 8), C(51 + i * 32, 128, 3, fill="#fde68a", stroke="#92400e", sw=1)]
    p += [P("M52 106 L52 118", stroke=AMBER, sw=4), '<polygon points="52,120 47,110 57,110" fill="#92400e"/>']
    p += [T(95, 168, "One drop on", 11), T(95, 183, "each roller", 11)]
    p += [R(180, 44, 320, 190, "#fee2e2", RED, 2, 8), T(340, 66, "No: keep oil away from", 12, bold=True, fill=RED)]
    p += [P("M200 190 A55 55 0 0 1 290 110", stroke="#334155", sw=14, cap="butt"), P("M214 190 A41 41 0 0 1 288 126", stroke=GREY, sw=5, cap="butt"),
          R(276, 120, 8, 36, "#1e293b", "#1e293b", 1, 2), T(250, 215, "Rim, pads, tyre", 11)]
    p += [C(420, 150, 38, fill="#e2e8f0", stroke="#64748b", sw=3), C(420, 150, 8, fill="#94a3b8"), R(448, 120, 20, 40, "#334155", "#334155", 1, 4),
          T(420, 215, "Disc rotor", 11)]
    p += [cross(200, 100)]
    return p


def clean_order():
    p = [T(260, 22, "Wash from the top down", 16, bold=True)]
    p += bike(100, 190, 1.0)
    for n, x, y, lab in [(1, 185, 60, "Handlebars + saddle"), (2, 235, 130, "Frame + fork"), (3, 100, 250, "Wheels + chain")]:
        pass
    p += [C(190, 72, 15, fill=TEAL, stroke=TEAL), T(190, 77, "1", 15, bold=True, fill="#ffffff"),
          C(250, 118, 15, fill=TEAL, stroke=TEAL), T(250, 123, "2", 15, bold=True, fill="#ffffff"),
          C(340, 170, 15, fill=TEAL, stroke=TEAL), T(340, 175, "3", 15, bold=True, fill="#ffffff")]
    p += [T(20, 262, "1  Handlebars and saddle", 12, "start", True), T(20, 280, "2  Frame and fork", 12, "start", True),
          T(20, 298, "3  Wheels and chain: use a separate brush", 12, "start", True)]
    return p


def twist_rock():
    p = [T(260, 22, "Two quick tests for the handlebars", 16, bold=True)]
    p += [T(130, 50, "Twist test", 14, bold=True)]
    p += [L(70, 90, 190, 90, TEAL, 8), R(122, 90, 16, 40, "#64748b", "#64748b", 1, 3), '<ellipse cx="130" cy="180" rx="9" ry="46" fill="#334155"/>']
    p += [C(110, 180, 14, fill="#fde68a", stroke=AMBER, sw=3), C(150, 180, 14, fill="#fde68a", stroke=AMBER, sw=3)]
    p += [curve_arrow(130, 94, 32, 190, 350, RED, 3)]
    p += [T(130, 262, "Hold the wheel between your knees.", 11), T(130, 278, "The bars must not turn.", 11)]
    p += [T(390, 50, "Rock test", 14, bold=True)]
    p += bike(320, 200, 0.5)
    p += [C(420, 140, 14, fill="none", stroke=RED, sw=3), arrow(440, 190, 400, 190, RED, 3), arrow(350, 175, 390, 175, RED, 3)]
    p += [T(390, 262, "Front brake on, rock the bike back and forth.", 11), T(390, 278, "Feel for a knock at the circled joint.", 11)]
    return p


def pad_wear():
    p = [T(260, 22, "Check the wear grooves on each pad", 16, bold=True)]
    for cx, lab, col, ok in [(130, "Grooves visible: OK", GREEN, True), (390, "Grooves gone: replace the pads", RED, False)]:
        p += [R(cx - 60, 60, 120, 50, "#1e293b", "#1e293b", 1, 6)]
        if ok:
            for i in range(-2, 3):
                p += [L(cx + i * 22, 66, cx + i * 22, 104, "#94a3b8", 3)]
        p += [T(cx, 150, lab, 13, bold=True, fill=col)]
        p += [tick(cx, 190) if ok else cross(cx, 190)]
    p += [T(260, 250, "Also replace pads that are hard, cracked or have grit in them", 12)]
    return p


def barrel():
    p = [T(260, 22, "Barrel adjuster: take up the slack", 16, bold=True)]
    p += [R(60, 100, 160, 34, "#94a3b8", INK, 2, 8), R(220, 94, 70, 46, "#e2e8f0", INK, 2, 6)]
    for i in range(5):
        p += [L(228 + i * 12, 96, 228 + i * 12, 138, "#94a3b8", 2)]
    p += [L(290, 117, 460, 117, "#475569", 3, "8 5"), L(20, 117, 60, 117, "#475569", 3, "8 5")]
    p += [curve_arrow(255, 117, 42, 200, 340, TEAL, 4)]
    p += [T(255, 40, "Anticlockwise (seen from the end)", 12, bold=True, fill=TEAL), T(255, 58, "= a quarter turn at a time", 12, fill=TEAL)]
    p += [T(120, 170, "Lever / brake body", 11), T(255, 170, "Adjuster", 11), T(400, 140, "Cable", 11)]
    p += [T(260, 230, "Test the lever after each turn", 13, bold=True)]
    return p


def centring():
    p = [T(260, 22, "Pads should sit evenly either side of the rim", 15, bold=True)]
    for cx, g1, g2, lab, col, ok in [(130, 6, 6, "Even gaps: OK", GREEN, True), (390, 0, 22, "One pad rubs: adjust", RED, False)]:
        p += [R(cx - 7, 60, 14, 120, "#cbd5e1", INK, 2)]
        p += [R(cx - 7 - g1 - 12, 90, 12, 60, "#1e293b", "#1e293b", 1, 2), R(cx + 7 + g2, 90, 12, 60, "#1e293b", "#1e293b", 1, 2)]
        p += [T(cx, 210, lab, 13, bold=True, fill=col)]
        p += [tick(cx, 240) if ok else cross(cx, 240)]
    p += [T(260, 280, "Turn the centring screw a quarter turn at a time", 12)]
    return p


def limits():
    p = [T(260, 22, "Limit screws stop the chain falling off", 16, bold=True)]
    p += [R(60, 40, 260, 14, "#fee2e2", RED, 1, 3), T(190, 51, "Frame", 11, fill=RED, bold=True)]
    p += cassette(190, 60, 5, None, 30, 12, 18)
    p += [R(60, 190, 260, 14, "#fee2e2", RED, 1, 3), T(190, 201, "Spokes", 11, fill=RED, bold=True)]
    p += [arrow(330, 70, 390, 70, RED, 3), T(335, 52, "Chain falls off here:", 11, "start", True, RED), T(335, 100, "set the H screw", 12, "start", True),
          arrow(330, 180, 390, 180, RED, 3), T(335, 162, "Chain falls off here:", 11, "start", True, RED), T(335, 218, "set the L screw", 12, "start", True)]
    p += [T(260, 250, "H = smallest sprocket    L = biggest sprocket", 12, bold=True)]
    p += [T(260, 270, "Quarter turn clockwise at a time, then test", 12)]
    return p


def main():
    specs = [
        ("bike-smallest-sprocket.svg", "Chain on the smallest sprocket", "The rear sprockets seen from the side of the bike, stacked from the smallest at the top to the biggest at the bottom. The chain sits on the smallest top sprocket, nearest the frame.", 520, 260, smallest_sprocket()),
        ("bike-brake-release.svg", "Open the brake so the tyre can pass", "Two front views of a rim brake. Closed: the pads are close to the rim and the tyre is too wide to pass. Open: the release lever is flipped, the arms swing apart and the tyre can pass between the pads.", 520, 270, brake_release()),
        ("bike-wheel-out.svg", "Take the wheel out", "A fork with a downward slot and a wheel being lowered out of it. Steps: open the quick-release lever, unscrew the nut on the other side a few turns, lower the wheel out. A note says to lift the chain off the sprocket on the rear wheel and not to squeeze the lever on disc brakes.", 520, 360, wheel_out()),
        ("bike-hole-line-up.svg", "Line the hole up with the tyre", "A tyre arc with the tube inside it. A red cross marks the hole in the tube, and directly outside it a thorn pokes through the tyre. A note says to check the tyre inside and out at that spot and remove anything sharp.", 520, 270, hole_line_up()),
        ("bike-tube-tuck.svg", "Valve first, then tuck the tube inside the tyre", "A cross-section of a wheel rim with the valve passing through the hole in the rim, the tube tucked inside the tyre, and thumbs pushing the tyre edge onto the rim.", 520, 275, tube_tuck()),
        ("bike-tyre-sidewall.svg", "The pressure range is printed on the tyre side", "A tyre seen from the side with a printed label showing the tyre size and an example pressure range in PSI and bar. A note says the numbers are an example and the reader should use the numbers on their own tyre.", 520, 260, sidewall()),
        ("bike-presta-nut.svg", "Presta valve nut open and closed", "Two Presta valves. Left: the small nut at the tip is unscrewed until it stops, then pressed briefly, ready for the pump. Right: the nut is closed by hand after pumping, hand-tight only.", 520, 285, presta()),
        ("bike-lube-zones.svg", "Lubricate the chain only", "A green box shows one drop of lubricant on each chain roller. A red box shows places to keep lubricant off: the rim, brake pads, tyre and disc rotor.", 520, 250, lube_zones()),
        ("bike-clean-order.svg", "Wash from the top down", "A bike with numbered markers: 1 handlebars and saddle, 2 frame and fork, 3 wheels and chain, which need a separate brush.", 520, 310, clean_order()),
        ("bike-twist-rock-test.svg", "Two quick tests for the handlebars", "Left: a top view of the handlebars with the front wheel held between the knees and a red arrow showing the bars must not twist. Right: a bike with the front brake on and arrows showing it rocked back and forth, with the headset circled to feel for a knock.", 520, 290, twist_rock()),
        ("bike-pad-wear.svg", "Check the wear grooves on each pad", "Two brake pads. Left, in green: grooves are still visible, so the pad is OK. Right, in red: the grooves are gone, so replace the pads. A note says to replace pads that are hard, cracked or gritty.", 520, 265, pad_wear()),
        ("bike-barrel-adjuster.svg", "Barrel adjuster", "A brake cable passing through a barrel adjuster with a curved arrow showing it turned anticlockwise a quarter turn at a time to take up slack.", 520, 245, barrel()),
        ("bike-pad-centring.svg", "Pads sit evenly either side of the rim", "Two views of a brake from the front. Left: both pads sit evenly either side of the rim, which is OK. Right: one pad touches the rim and the other is far away, so turn the centring screw a quarter turn at a time.", 520, 290, centring()),
    ]
    for s in specs:
        save(*s)
    (Path(__file__).resolve().parent / "bike_alts3.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
