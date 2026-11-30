"""Top-view car and street helpers for the v120 parallel-parking diagrams. Cars face +x (right); the kerb is along the top."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

KERB_Y = 78
PARK_Y = 101      # centre line of the parked cars
OUT_Y = 155       # centre line of a car waiting one metre out
REAR_X, FRONT_X = 150, 360   # centres of the two parked cars (each 80 long, 38 wide)


def car(cx, cy, ang=0, color="#facc15", ghost=False, label=None):
    """Top view: body, roof, windscreen, rear window, wheels, lights. Length 80, width 38, front to the right."""
    dark = "#334155"
    g = ""
    for wx in (-30, 18):
        for wy in (-22, 16):
            g += R(wx, wy, 14, 6, "#1e293b", "#0f172a", 1, 2)
    g += R(-40, -19, 80, 38, color, dark, 2.2, 12)
    g += R(-18, -15, 40, 30, "#ffffffaa", dark, 1.4, 6)
    g += poly([(22, -15), (31, -11), (31, 11), (22, 15)], "#bae6fd", dark, 1.4)
    g += poly([(-18, -15), (-26, -11), (-26, 11), (-18, 15)], "#bae6fd", dark, 1.4)
    g += R(37, -15, 3, 7, "#fef08a", dark, 1, 1) + R(37, 8, 3, 7, "#fef08a", dark, 1, 1)
    g += R(-40, -15, 3, 7, "#ef4444", dark, 1, 1) + R(-40, 8, 3, 7, "#ef4444", dark, 1, 1)
    op = ' opacity=".4"' if ghost else ""
    return f'<g transform="translate({cx} {cy}) rotate({ang})"{op}>{g}</g>'


def street(parked=True, rear=True, front=True):
    o = R(0, 40, 520, KERB_Y - 40, "#d4d4d8", "none", 0) + R(0, KERB_Y, 520, 160, "#f1f5f9", "none", 0)
    o += L(0, KERB_Y, 520, KERB_Y, "#334155", 4)
    o += T(500, 66, "Pavement", 13, "end", False, "#52525b")
    if rear:
        o += car(REAR_X, PARK_Y, 0, "#94a3b8")
    if front:
        o += car(FRONT_X, PARK_Y, 0, "#94a3b8")
    return o


def steering(cx, cy, turn="left"):
    """A small steering wheel icon. turn: left, right or straight. A red mark shows the top of the wheel."""
    rot = {"left": -90, "right": 90, "straight": 0}[turn]
    g = (f'<circle cx="0" cy="0" r="22" fill="#f8fafc" stroke="#334155" stroke-width="4"/>' + L(-22, 0, 22, 0, "#334155", 4) + L(0, 0, 0, 22, "#334155", 4)
         + f'<circle cx="0" cy="0" r="5" fill="#334155"/>' + R(-3, -26, 6, 10, "#ef4444", "#7f1d1d", 1, 1))
    o = f'<g transform="translate({cx} {cy}) rotate({rot})">{g}</g>'
    if turn == "left":
        o += curve_arrow(cx, cy, 34, -90, -200, TEAL, 3)
    elif turn == "right":
        o += curve_arrow(cx, cy, 34, -90, 20, TEAL, 3)
    return o
