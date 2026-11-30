"""Bike diagrams, round 2. Run from the project root: python3 -I scripts/make_bike_diagrams2.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}


def save(name, title, desc, w, h, body):
    slug = name.replace(".svg", "")
    (OUT / name).write_text(doc(slug, title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def hung_bike(ox, floor_y, s, wall_x):
    """Bike hanging vertically by the front wheel on a wall hook. Returns elements."""
    cy = floor_y - 58 * s                      # rear axle height
    top = cy - (260 + 58) * s                  # top of the front tyre
    p = [R(wall_x - 14, top - 40, 14, floor_y - top + 40, "#e2e8f0", INK, 2)]
    hook_y = top - 4
    p.append(P(f"M{wall_x} {hook_y} L{ox} {hook_y} Q{ox+12} {hook_y} {ox+12} {hook_y+16}", stroke="#92400e", sw=7))
    p += bike(ox, cy, s, rot=-90, mirror=True)
    return p, top


def store_main():
    p = [T(320, 28, "Store it dry, off the walkway, and locked", 17, bold=True)]
    p.append(L(40, 400, 600, 400, "#94a3b8", 4))
    hp, top = hung_bike(300, 400, 0.85, 90)
    p += hp
    p += [T(300, 430, "Rear wheel on the floor, front wheel on the hook", 13)]
    p += [R(440, 60, 160, 96, "#dcfce7", GREEN, 2, 8),
          T(520, 86, "Check before you hang it", 12, bold=True, fill=GREEN),
          T(520, 106, "Hook rated for the", 12), T(520, 122, "bike's weight, fixed", 12), T(520, 138, "into a solid wall", 12)]
    p += [arrow(440, 108, 320, 108, TEAL, 3)]
    p += [R(440, 200, 160, 78, "#fee2e2", RED, 2, 8),
          T(520, 226, "Keep it away from", 12, bold=True, fill=RED), T(520, 246, "doors, stairs and", 12), T(520, 262, "walkways", 12)]
    return p


def store_step2():
    p = [T(260, 24, "Choose a spot out of the way", 16, bold=True)]
    p.append(R(30, 40, 460, 220, "#f8fafc", INK, 3))
    p.append(R(30, 40, 150, 90, "#dcfce7", GREEN, 2, 6))
    # bike seen from above
    p += [L(55, 95, 150, 95, TEAL, 5), P("M118 84 L118 106", stroke=INK, sw=3),
          '<ellipse cx="52" cy="95" rx="5" ry="16" fill="#334155"/>', '<ellipse cx="152" cy="95" rx="5" ry="16" fill="#334155"/>']
    p += [T(105, 62, "Good spot", 13, bold=True, fill=GREEN), T(105, 124, "dry corner", 12)]
    # door
    p += [R(70, 255, 70, 10, "#ffffff", "#ffffff", 0), P("M70 260 L70 200 A60 60 0 0 1 130 260", stroke="#64748b", sw=2),
          T(100, 290, "Door", 12)]
    p.append(f'<path d="M70 260 L70 200 A60 60 0 0 1 130 260 Z" fill="#fee2e2" opacity="0.7"/>')
    # stairs
    p.append(R(400, 40, 90, 120, "#f1f5f9", "#64748b", 2))
    for y in range(52, 160, 12):
        p.append(L(400, y, 490, y, "#94a3b8", 2))
    p += [T(445, 178, "Stairs", 12)]
    # walkway
    p += [L(100, 235, 100, 200, RED, 3, "7 6"), P("M100 200 L100 175 L360 175", stroke=RED, sw=3), arrow(330, 175, 392, 175, RED, 3)]
    p += [T(240, 160, "Walkway", 12, fill=RED, bold=True)]
    p += [T(300, 230, "Keep clear: door swing,", 12, fill=RED, bold=True), T(300, 248, "stairs and walkways", 12, fill=RED, bold=True)]
    return p


def store_step3():
    p = [T(260, 22, "Two ways to store it", 16, bold=True)]
    p.append(L(14, 262, 506, 262, "#94a3b8", 3))
    hp, top = hung_bike(150, 262, 0.5, 40)
    p += hp
    p += [T(150, 288, "On a wall hook", 13, bold=True)]
    s = 0.5
    ox = 300
    p += bike(ox, 262 - 58 * s, s)
    fx = ox + 260 * s
    p += [R(fx - 22, 244, 6, 20, "#cbd5e1", "#64748b", 1), R(fx + 16, 244, 6, 20, "#cbd5e1", "#64748b", 1), R(fx - 26, 258, 52, 6, "#94a3b8", "#64748b", 1)]
    p += [T(400, 288, "On a floor stand", 13, bold=True)]
    p += [L(262, 40, 262, 252, "#cbd5e1", 2, "5 5")]
    return p


def store_step4():
    p = [T(260, 22, "Lift with your legs, not your back", 16, bold=True)]
    p.append(L(10, 262, 510, 262, "#94a3b8", 3))
    # good
    p += bike(190, 262 - 21, 0.36)
    good = dict(foot=(150, 256), knee=(182, 214), hip=(150, 184), shoulder=(160, 128), hand=(216, 196))
    p += person(good, (164, 108), GREEN)
    p += [tick(40, 60), T(60, 90, "Good", 14, "start", True, GREEN), T(40, 288, "Knees bent, back straight,", 12, "start"), T(40, 303, "bike close to your body", 12, "start")]
    # bad
    dx = 232
    p += bike(190 + dx - 20, 262 - 21, 0.36)
    bad = dict(foot=(150 + dx - 20, 256), knee=(156 + dx - 20, 206), hip=(162 + dx - 20, 160), shoulder=(205 + dx - 20, 150), hand=(215 + dx - 20, 196))
    p += person(bad, (226 + dx - 20, 144), RED)
    p += [cross(262, 60), T(282, 66, "Bad", 14, "start", True, RED), T(250, 288, "Legs straight, back bent", 12, "start"), T(250, 303, "forward: risks a sore back", 12, "start")]
    return p


def lock_closeup(anchor_label, stand_x=400):
    """Close-up of the rear triangle: lock through frame, back wheel and a fixed object."""
    p = []
    cx, cy = 190, 255
    p += wheel(cx, cy, 140)
    p += [L(cx, cy, 335, 62, TEAL, 14)]
    p += [R(stand_x - 11, 20, 22, 270, "#cbd5e1", "#64748b", 3, 6), R(stand_x - 26, 282, 52, 12, "#94a3b8", "#64748b", 2, 3)]
    p += [f'<rect x="262" y="96" width="{stand_x + 28 - 262}" height="96" rx="26" fill="none" stroke="{RED}" stroke-width="12"/>']
    p += [R(240, 86, 18, 22, "#7f1d1d", "#7f1d1d", 1, 4)]
    p += [T(80, 36, "Back wheel", 13, "middle", True), L(110, 44, 232, 124, INK, 1.5),
          T(335, 40, "Frame", 13, "start", True), L(345, 46, 322, 78, INK, 1.5),
          T(stand_x + 24, 214, anchor_label, 12, "start", True)]
    return p


def lock_main():
    p = [T(320, 28, "Lock the frame and back wheel to a fixed stand", 17, bold=True)]
    p.append(L(40, 380, 600, 380, "#94a3b8", 4))
    ox, oy = 170, 380 - 58
    stand_x = ox + 52
    p += [R(stand_x - 9, 250, 18, 130, "#cbd5e1", "#64748b", 3, 5), R(stand_x - 24, 372, 48, 8, "#94a3b8", "#64748b", 2, 3)]
    p += bike(ox, oy, 1.0)
    p += [f'<rect x="{stand_x-34}" y="{oy-66}" width="84" height="84" rx="24" fill="none" stroke="{RED}" stroke-width="10"/>']
    p += [T(330, 120, "D-lock through the frame,", 13, "start", True), T(330, 138, "the back wheel and the stand", 13, "start", True),
          arrow(326, 146, stand_x + 52, oy - 52, INK, 2)]
    p += [T(70, 424, "Back wheel", 13, "start", True), L(120, 410, ox - 20, oy + 40, INK, 1.5),
          T(stand_x + 20, 424, "Fixed stand", 13, "start", True), L(stand_x + 40, 410, stand_x + 4, 384, INK, 1.5),
          R(440, 300, 180, 68, "#fee2e2", RED, 2, 8), T(530, 326, "A thin cable lock is", 12), T(530, 344, "easy to cut: use a", 12), T(530, 362, "D-lock or heavy chain", 12)]
    return p


def lock_step6():
    p = [T(260, 22, "Protect the front wheel too", 16, bold=True)]
    p.append(L(10, 292, 510, 292, "#94a3b8", 3))
    # option 1: second lock
    p += wheel(110, 205, 70)
    p += [L(110, 205, 140, 60, TEAL, 12), R(194, 78, 20, 214, "#cbd5e1", "#64748b", 3, 6)]
    p += [f'<rect x="132" y="92" width="86" height="60" rx="18" fill="none" stroke="{RED}" stroke-width="9"/>']
    p += [T(110, 54, "Option 1", 13, bold=True), T(140, 308, "A second lock through", 12), T(140, 324, "the front wheel and frame", 12)]
    # option 2: wheel removed
    p += wheel(370, 205, 70) + wheel(400, 180, 70, spokes=False, tyre="#94a3b8", rim="#cbd5e1")
    p += [L(370, 205, 450, 70, TEAL, 12), R(476, 78, 20, 214, "#cbd5e1", "#64748b", 3, 6)]
    p += [f'<rect x="410" y="100" width="94" height="66" rx="20" fill="none" stroke="{RED}" stroke-width="9"/>']
    p += [T(395, 54, "Option 2", 13, bold=True), T(380, 308, "Take the front wheel off and", 12), T(380, 324, "lock it with the frame", 12)]
    return p


def main():
    save("store-bike-indoors.svg", "Storing a bike indoors",
         "A bike hangs vertically from a wall hook by its front wheel, with the rear wheel resting on the floor, in a dry spot. A green note says to check the hook is rated for the bike's weight and fixed into a solid wall. A red note says to keep the bike away from doors, stairs and walkways.",
         640, 440, store_main())
    save("store-bike-indoors-step2.svg", "Choose a spot out of the way",
         "A plan view of a room. A bike lies in a green dry corner marked as a good spot. A red door swing area, a red walkway to the stairs and the stairs are marked as places to keep clear.",
         520, 310, store_step2())
    save("store-bike-indoors-step3.svg", "Two ways to store a bike",
         "Two options side by side. Left: a bike hangs by its front wheel on a wall hook with its rear wheel on the floor. Right: a bike stands upright with its front wheel in a floor stand.",
         520, 300, store_step3())
    save("store-bike-indoors-step4.svg", "Lift with your legs, not your back",
         "Two pictures of a person lifting a bike. Good, in green: knees bent, back straight, bike close to the body. Bad, in red: legs straight and back bent forward, which risks a sore back.",
         520, 310, store_step4())
    save("store-bike-indoors-step5.svg", "Lock the bike to a fixed point",
         "A close-up of a red D-lock passing around three things: the frame, the back wheel and a fixed post bolted to the floor. A label says the post is a fixed point.",
         520, 300, lock_closeup("Fixed point"))
    save("lock-bike-securely.svg", "Lock the frame and back wheel to a fixed stand",
         "A bike next to a fixed stand bolted to the floor. A red D-lock passes through the frame and the back wheel and around the stand. A note says a thin cable lock is easy to cut, so use a D-lock or heavy chain.",
         640, 440, lock_main())
    save("lock-bike-securely-step5.svg", "Lock the frame and back wheel",
         "A close-up of a red D-lock passing around three things: the frame, the back wheel and a fixed stand bolted to the floor.",
         520, 300, lock_closeup("Fixed stand"))
    save("lock-bike-securely-step6.svg", "Protect the front wheel too",
         "Two options. Option 1: a second lock through the front wheel and frame, and around a fixed stand. Option 2: take the front wheel off and lock it together with the frame and back wheel.",
         520, 330, lock_step6())
    import json
    (Path(__file__).resolve().parent / "bike_alts.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
