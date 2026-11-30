"""lock-bike-securely diagrams (v121). Writes images/lock-bike-securely*.svg and scripts/lock_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("lock-bike-securely")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
GY = 252   # ground line
_TID = [0]
def thread(cx, top, w, inner):
    """Redraw `inner` (the pole, wheel, frame...) over the lock's top bar only, so it looks as if they pass through the lock:
    the top bar goes behind them and the keyhole bar stays in front."""
    _TID[0] += 1
    cid = f"thr{_TID[0]}"
    return (f'<clipPath id="{cid}"><rect x="{cx - w / 2 - 12}" y="{top - 9}" width="{w + 24}" height="19"/></clipPath>'
            f'<g clip-path="url(#{cid})">{inner}</g>')

# 0 main: bike locked to a stand
ox, oy = 100, 192
b = [ground(GY), post(ox + 40, oy - 70, GY, 10), bike_side(ox, oy, 1.0), d_lock(ox + 40, oy - 42, 36, 40),
     thread(ox + 40, oy - 62, 36, post(ox + 40, oy - 70, GY, 10) + bike_side(ox, oy, 1.0)),
     lab(ox + 40, oy - 62, 340, 40, ["D-lock through the", "wheel, frame and stand"], "start"), lab(ox + 40, GY - 14, 172, 272, ["Fixed stand"], "start"),
     lab(ox + 40, oy - 100 + 12, 300, 40, [""], "start") if False else "",
     lab(ox + 40, GY - 20, 300, 270, ["Fixed stand"], "start") if False else "",
     CAP("Lock the frame and back wheel to something fixed")]
res[0] = W(0, "Lock a bike securely", "A bike seen from the side standing beside a metal bike stand fixed in the ground. An orange D-lock passes through the back wheel and the frame and around the stand.", b)

# 3 what to lock to
def stand(cx):  # welded stand set in the ground
    return (P(f"M{cx - 34} {GY} L{cx - 34} 140 Q{cx - 34} 110 {cx} 110 Q{cx + 34} 110 {cx + 34} 140 L{cx + 34} {GY}", "none", "#475569", 12) +
            P(f"M{cx - 34} {GY} L{cx - 34} 140 Q{cx - 34} 110 {cx} 110 Q{cx + 34} 110 {cx + 34} 140 L{cx + 34} {GY}", "none", "#cbd5e1", 7) +
            R(cx - 44, GY - 4, 20, 8, "#78716c", "none", 0) + R(cx + 24, GY - 4, 20, 8, "#78716c", "none", 0))
def cap_pole(cx):   # pole with a removable top
    return post(cx, 120, GY, 14) + R(cx - 11, 100, 22, 20, "#cbd5e1", "#475569", 2, 4) + arrow(cx + 20, 100, cx + 20, 66, RED, 3)
def low_post(cx):   # short post the bike can be lifted over
    return post(cx, 196, GY, 14) + arrow(cx - 26, 170, cx + 20, 140, RED, 3) if False else post(cx, 196, GY, 14) + P(f"M{cx - 30} 150 Q{cx} 110 {cx + 30} 150", "none", RED, 3) + f'<polygon points="{cx + 34},{154} {cx + 22},{146} {cx + 30},{138}" fill="{RED}"/>'
b = [ground(GY), stand(95), cap_pole(260), low_post(430),
     tick(95, 78), cross(260, 66) if False else cross(250, 62), cross(430, 78),
     T(95, 282, "Welded stand set", 14, "middle", True, GREEN) if False else "",
     T(95, 272, "Fixed stand: good", 14, "middle", True, GREEN) if False else "",
     T(260, 290, "", 1)]
b += [T(95, 278, "Fixed stand", 14, "middle", True, GREEN), T(260, 278, "Pole with a loose top", 14, "middle", True, RED), T(430, 278, "Short post", 14, "middle", True, RED)]
b = [x for x in b if x]
res[3] = W(3, "What to lock the bike to", "Three things you could lock a bike to. A welded metal stand set firmly in the ground is good and has a green tick. A pole with a removable top is bad because the lock can be slid off the top. A short low post is bad because the bike can be lifted over it.", b)

# 5 close-up: how the lock threads through (rear wheel, frame and stand, side view)
AX, AY, R_ = 140, 165, 85          # rear axle and wheel radius (wheel touches the ground at y=250)
SX = 262                            # the stand
FR = lambda d, w: P(d, "none", FRAME, w)
wheel5 = wheel_side(AX, AY, R_, 28)
frame5 = (FR(f"M{AX} {AY} L300 62", 9) + FR(f"M{AX} {AY} L330 172", 9) + FR("M300 62 L330 172", 9)
          + L(300, 62, 296, 40, "#64748b", 6) + R(272, 30, 50, 10, "#1f2937", "#0f172a", 1, 4))
stand5 = post(SX, 70, 250, 14) + R(SX - 26, 246, 52, 8, "#78716c", "none", 0)
lock5 = d_lock(240, 110, 44, 100, 90)
# The wheel rim, the seat stay and the stand pass in front of the lower lock leg and behind the upper one, so the lock looks threaded through.
front = ('<clipPath id="lk5"><rect x="150" y="116" width="170" height="30"/></clipPath><g clip-path="url(#lk5)">'
         + wheel5 + frame5 + stand5 + "</g>")
scene = ground(250, 0, 420) + stand5 + wheel5 + frame5 + lock5 + front
b = ['<g transform="translate(-24 -23) scale(1.1)">' + scene + "</g>",
     lab(266, 74, 372, 66, ["Fixed stand"], "start"),
     lab(196, 222, 372, 226, ["Back wheel"], "start"),
     lab(304, 160, 372, 150, ["Frame", "(rear triangle)"], "start"),
     CAP("One lock through the wheel, the frame and the stand")]
res[5] = W(5, "Thread the lock through", "A side view of the back of a bike next to an upright bike stand. A D-lock lies sideways: it passes between the spokes of the back wheel, through the rear triangle of the frame, and around the stand, so all three are locked together.", b)

# 6 lock position: close, off the ground, keyhole down
b = [divider(), ground(GY), post(135, 70, GY, 12), d_lock(135, 140, 56, 80), thread(135, 100, 56, post(135, 70, GY, 12)),
     post(390, 70, GY, 12), d_lock(390, GY - 58, 56, 80), thread(390, GY - 98, 56, post(390, 70, GY, 12)),
     T(135, 272, "Keyhole down, lock close", 13, "middle", True, GREEN), T(135, 289, "and off the ground", 13, "middle", True, GREEN),
     T(390, 272, "Lock resting on the ground:", 13, "middle", True, RED), T(390, 289, "easier to smash", 13, "middle", True, RED)]
res[6] = W(6, "Position the lock", "Two bike locks on stands. On the left the D-lock is held off the ground with its keyhole facing down, which is harder to attack. On the right the lock lies on the ground, which makes it easier to smash.", b)

# 7 protect the front wheel
ox, oy = 90, 190
b = [ground(GY), post(ox + 56, oy - 92, GY, 10), bike_side(ox, oy, 1.0), d_lock(ox + 40, oy - 42, 46, 46), d_lock(ox + 240, oy - 46, 34, 38),
     thread(ox + 40, oy - 65, 46, post(ox + 56, oy - 92, GY, 10) + bike_side(ox, oy, 1.0)), thread(ox + 240, oy - 65, 34, bike_side(ox, oy, 1.0)),
     circ(ox + 260, oy - 22, 4, "none") if False else "",
     
     lab(ox + 40, oy - 64, 100, 60, ["Lock 1: back wheel, frame", "and a fixed stand"], "start") if False else lab(ox + 40, oy - 62, 20, 62, ["Lock 1: back wheel, frame and stand"], "start"),
     lab(ox + 276, oy - 84, 330, 70, ["Lock 2: front wheel", "and the frame"], "start") if False else lab(ox + 240, oy - 66, 424, 126, ["Lock 2:", "front wheel", "and fork"], "start"),
     CAP("A second lock stops the front wheel being taken")]
res[7] = W(7, "Protect the front wheel", "A bike seen from the side. One orange lock secures the back wheel, the frame and a stand. A second orange lock loops through the front wheel and the fork so the front wheel cannot be taken.", b)

# 9 frame number under the pedals
ox, oy = 62, 150
b = [bike_side(ox, oy, 0.78), L(ox + 86, oy + 5, 330, 140, "#94a3b8", 1.8, "5 4"),
     zoom_ring(410, 140, 80, R(325, 120, 170, 42, "#cbd5e1", "#475569", 2.5, 4) + T(410, 148, "WTU 123456", 22, "middle", True, "#334155")),
     T(410, 244, "Frame number", 14, "middle", True, TEAL),
     lab(ox + 86, oy + 5, 30, 232, ["Usually stamped on the", "underside, under the pedals"], "start"),
     CAP("Write down the frame number and take a photo of the bike")]
res[9] = W(9, "Find the frame number", "A bike seen from the side with a dashed line from the place where the pedals meet the frame to a magnifier circle showing a stamped frame number. The number is usually on the underside of the frame there.", b)

save_alts("lock_alts.json", res)
